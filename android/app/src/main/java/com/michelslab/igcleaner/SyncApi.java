package com.michelslab.igcleaner;

import android.content.Context;
import android.content.SharedPreferences;
import android.util.Base64;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;
import java.util.Set;
import java.util.Locale;

public final class SyncApi {
    private static final String BASE_URL = "https://ilmztedebwdzgnlrvwxy.supabase.co";
    private static final String PUBLISHABLE_KEY = "sb_publishable_lR4d9UhSczfs4h90iK21DA_BfnqiBc1";

    private final SharedPreferences prefs;
    private final AccountSessionVault accounts;
    private String accessToken;
    private String refreshToken;
    private long expiresAt;
    private String email;
    private String activeInstagramProfile = "legacy";
    private long requestScopeEpoch;
    @FunctionalInterface interface ConnectionFactory {
        HttpURLConnection open(URL url) throws IOException;
    }
    private final ConnectionFactory connections;
    private static final Set<String> SCOPED_IG_TABLES = Set.of(
            "audit_events", "focus_batches", "focus_batch_items", "profile_state",
            "list_snapshots", "workspace_state");

    private final boolean developerReadOnly;

    public SyncApi(Context context) {
        this(context, url -> (HttpURLConnection) url.openConnection());
    }

    // Package-local injection only for offline transport instrumentation.
    SyncApi(Context context, ConnectionFactory connections) {
        this(context, connections, new AccountSessionVault(context));
    }

    // Offline test injection; production still owns the same encrypted vault.
    SyncApi(Context context, ConnectionFactory connections, AccountSessionVault accounts) {
        this.connections = java.util.Objects.requireNonNull(connections);
        developerReadOnly = context.getPackageName().endsWith(".developer");
        prefs = context.getSharedPreferences("igc_sync", Context.MODE_PRIVATE);
        this.accounts = java.util.Objects.requireNonNull(accounts);
        load();
    }

    public java.util.List<String> rememberedAccounts() {
        java.util.List<String> result = accounts.accounts();
        if (hasSession() && !result.contains(getEmail().toLowerCase(Locale.ROOT)))
            result.add(getEmail().toLowerCase(Locale.ROOT));
        java.util.Collections.sort(result);
        return result;
    }

    private boolean rememberCurrentSession() {
        if (!hasSession()) return true;
        if (getEmail().isBlank() || getRefreshToken().isBlank()) return false;
        try {
            accounts.store(getEmail(), webSession());
            return true;
        } catch (Exception ignored) {
            // Authentication can still work, but account transitions must
            // not discard the active pair when the encrypted save failed.
            return false;
        }
    }

    public synchronized void activateRememberedAccount(String target) throws Exception {
        String selected = target == null ? "" : target.trim().toLowerCase(Locale.ROOT);
        if (hasSession() && !selected.equalsIgnoreCase(getEmail()) && !rememberCurrentSession())
            throw new IOException("Could not remember the active account. It remains signed in; retry before switching.");
        JSONObject saved = accounts.read(selected);
        if (saved == null) throw new IllegalArgumentException("Esta cuenta no tiene una sesión recordada.");
        JSONObject user = saved.optJSONObject("user");
        if (user == null || !selected.equalsIgnoreCase(user.optString("email", "")))
            throw new IllegalArgumentException("La sesión recordada pertenece a otra cuenta.");
        if (tokenExpiry(saved) <= System.currentTimeMillis()/1000L + 90) {
            String savedRefresh = saved.optString("refresh_token", "");
            if (savedRefresh.isBlank()) throw new IllegalStateException("La sesión expiró. Inicia sesión nuevamente.");
            JSONObject updated = requestObject("POST", "/auth/v1/token?grant_type=refresh_token",
                    new JSONObject().put("refresh_token", savedRefresh), false, null);
            JSONObject confirmed = updated.optJSONObject("user");
            if (!updated.has("access_token") || confirmed == null ||
                    !selected.equalsIgnoreCase(confirmed.optString("email", "")))
                throw new IllegalStateException("No se pudo comprobar el usuario de la sesión. Inicia sesión.");
            saved = updated;
        }
        saveSession(saved, selected, true);
    }

    /** Add a login without invalidating remembered sessions. Only Sign out forgets one. */
    public synchronized void prepareAnotherAccount() {
        // Migrate the currently active pre-v120.43 session before leaving it.
        if (!rememberCurrentSession())
            throw new IllegalStateException("Could not remember the active account. It remains signed in; retry before adding another.");
        clearActiveSession();
    }

    private void clearActiveSession() {
        requestScopeEpoch++;
        accessToken = "";
        refreshToken = "";
        expiresAt = 0;
        prefs.edit().remove("access").remove("refresh").remove("expires_at")
                .remove("native_newer").apply();
        setEmail("");
    }

    public String getInstagramProfile() { return activeInstagramProfile; }

    private String profileOwnerKey() {
        return NativeAccountScope.storageOwnerKey(getEmail());
    }

    /** Old hash-keyed preferences have no owner provenance. Keep them intact;
     * require a deliberate selection instead of attributing them to this login. */
    public boolean needsInstagramProfileSelection() {
        if (getEmail().isBlank()) return false;
        String currentKey = "instagram_profile_" + profileOwnerKey();
        if (prefs.contains(currentKey)) {
            try {
                String stored = prefs.getString(currentKey, "");
                return stored == null || !stored.matches("(legacy|ig_[a-z0-9_-]{8,64})");
            } catch (ClassCastException invalid) { return true; }
        }
        String legacyKey = Integer.toHexString(getEmail().trim().toLowerCase(Locale.ROOT).hashCode());
        return prefs.contains("instagram_profile_" + legacyKey);
    }

    private void restoreInstagramProfile() {
        activeInstagramProfile = "legacy";
        if (getEmail().isBlank() || needsInstagramProfileSelection()) return;
        String stored = prefs.getString("instagram_profile_" + profileOwnerKey(), "legacy");
        if (stored != null && stored.matches("(legacy|ig_[a-z0-9_-]{8,64})"))
            activeInstagramProfile = stored;
    }

    public String getInstagramProfileLabel() {
        if (needsInstagramProfileSelection()) return "Select Instagram profile";
        String label = "";
        if (!getEmail().isBlank()) {
            try { label = prefs.getString("instagram_profile_label_" + profileOwnerKey(), ""); }
            catch (ClassCastException invalid) { /* Preserve malformed historical bytes; use a neutral label. */ }
        }
        return label == null || label.isBlank() ? ("legacy".equals(activeInstagramProfile) ? "Datos anteriores" : "Instagram") : label;
    }

    public synchronized void setInstagramProfile(String key, String label) {
        String normalized = key == null ? "legacy" : key.trim().toLowerCase(Locale.ROOT);
        if (!normalized.matches("(legacy|ig_[a-z0-9_-]{8,64})"))
            throw new IllegalArgumentException("Invalid Instagram profile key");
        String ownerKey = profileOwnerKey();
        // Selection and label form one preference transaction.
        prefs.edit().putString("instagram_profile_" + ownerKey, normalized)
                .putString("instagram_profile_label_" + ownerKey,
                        label == null || label.isBlank() ? "Instagram" : label).apply();
        if (!activeInstagramProfile.equals(normalized)) requestScopeEpoch++;
        activeInstagramProfile = normalized;
    }

    public void setInstagramProfile(String key) {
        setInstagramProfile(key, "legacy".equals(key) ? "Datos anteriores" : "Instagram");
    }

    private void requireConfirmedProfile(String tableQuery) {
        String table = tableQuery.split("\\?", 2)[0];
        if (SCOPED_IG_TABLES.contains(table) && needsInstagramProfileSelection())
            throw new IllegalStateException("Select your Instagram profile before restoring or changing its workspace.");
    }

    public String getEmail() { return email == null ? "" : email; }
    public String getAccessToken() { return accessToken == null ? "" : accessToken; }
    public String getRefreshToken() { return refreshToken == null ? "" : refreshToken; }
    public boolean hasSession() { return accessToken != null && !accessToken.isBlank(); }
    public boolean nativeSessionIsNewer() { return prefs.getBoolean("native_newer", false); }
    public void markSessionBridgedToWeb() { prefs.edit().putBoolean("native_newer", false).apply(); }

    public synchronized void adoptWebSession(String rawJson) {
        try {
            if (rawJson == null || rawJson.isBlank() || "null".equals(rawJson.trim())) {
                logout();
                return;
            }
            JSONObject session = new JSONObject(rawJson);
            String nextAccess = session.optString("access_token", "");
            String nextRefresh = session.optString("refresh_token", "");
            if (nextAccess.isBlank() || nextRefresh.isBlank()) return;
            String incomingOwner = session.optJSONObject("user") == null ? "" :
                    session.optJSONObject("user").optString("email", "").trim();
            long incomingExpiry = tokenExpiry(session);
            // Ignore stale WebView messages from another owner after a switch.
            // Account changes are only committed by verified native login or
            // explicit selection in Switch Account, never by a background frame.
            if (incomingOwner.isBlank() ||
                    (hasSession() && !incomingOwner.equalsIgnoreCase(getEmail()))) return;
            // The native client might already have rotated this token. A stale
            // WebView boot callback must not overwrite the newer native pair.
            if (nativeSessionIsNewer() && nextAccess.equals(getAccessToken()) == false
                    && (incomingOwner.isBlank() || incomingOwner.equalsIgnoreCase(getEmail()))
                    && (incomingExpiry == 0 || (expiresAt > 0 && incomingExpiry <= expiresAt))) return;
            saveSession(session, hasSession() ? getEmail() : incomingOwner, false);
        } catch (Exception ignored) {
            // Keep the last known-good native session if the WebView sends malformed data.
        }
    }

    public JSONObject webSession() {
        JSONObject out = new JSONObject();
        try {
            out.put("access_token", getAccessToken());
            out.put("refresh_token", getRefreshToken());
            if (expiresAt > 0) out.put("expires_at", expiresAt);
            out.put("token_type", "bearer");
            out.put("user", new JSONObject().put("email", getEmail()));
        } catch (Exception ignored) {}
        return out;
    }

    public synchronized void setEmail(String value) {
        String next = value == null ? "" : value.trim();
        if (hasSession() && !next.equalsIgnoreCase(getEmail()))
            throw new IllegalStateException("Cannot change the owner of an active session.");
        boolean changed = !getEmail().equalsIgnoreCase(next);
        String previousProfile = activeInstagramProfile;
        email = next;
        if (changed) activeInstagramProfile = "legacy";
        restoreInstagramProfile();
        if (changed || !previousProfile.equals(activeInstagramProfile)) requestScopeEpoch++;
        prefs.edit().putString("email", email).apply();
    }

    public void sendOtp(String value) throws Exception {
        String requestedEmail = value == null ? "" : value.trim();
        if (requestedEmail.isBlank()) throw new IllegalArgumentException("Escribe tu correo.");
        requestObject("POST", "/auth/v1/otp",
                new JSONObject().put("email", requestedEmail).put("create_user", true),
                false, null);
    }

    public void verifyOtp(String value, String code) throws Exception {
        String requestedEmail = value == null ? "" : value.trim();
        if (requestedEmail.isBlank()) throw new IllegalStateException("Escribe tu correo.");
        String token = code == null ? "" : code.replaceAll("\\s+", "");
        if (token.isBlank()) throw new IllegalArgumentException("Escribe el código del correo.");

        JSONObject result = requestObject("POST", "/auth/v1/verify",
                new JSONObject()
                        .put("type", "email")
                        .put("email", requestedEmail)
                        .put("token", token),
                false, null);
        saveSession(result, requestedEmail, true);
    }

    public void signInWithPassword(String value, String password) throws Exception {
        String requestedEmail = value == null ? "" : value.trim();
        if (requestedEmail.isBlank()) throw new IllegalArgumentException("Escribe tu correo.");
        String pass = password == null ? "" : password;
        if (pass.isBlank()) throw new IllegalArgumentException("Escribe tu contraseña.");

        // Never change owner namespace or retain another user's token after a
        // failed sign-in. Commit the identity only on a valid Auth response.
        JSONObject result = requestObject("POST", "/auth/v1/token?grant_type=password",
                new JSONObject()
                        .put("email", requestedEmail)
                        .put("password", pass),
                false, null);
        saveSession(result, requestedEmail, true);
    }

    public void updatePassword(String password) throws Exception {
        requireTransportAllowed("PUT", "/auth/v1/user");
        String pass = password == null ? "" : password;
        if (pass.length() < 8) throw new IllegalArgumentException("La contraseña debe tener al menos 8 caracteres.");
        NativeAccountScope scope = captureRequestScope(null);
        raw("PUT", "/auth/v1/user", new JSONObject().put("password", pass).toString(),
                true, null, scope, true);
    }

    public void verifyOtpAndSetPassword(String email, String code, String password) throws Exception {
        verifyOtp(email, code);
        // Developer must permit real OTP login, but must not modify the
        // user's production Auth password. Public app behavior is unchanged.
        if (!developerReadOnly) updatePassword(password);
    }

    public synchronized void logout() {
        // Sign out is explicitly different from Switch Account: forget this
        // login's remembered token, while other remembered accounts survive.
        String previous = getEmail();
        // Explicit sign-out is not a request to remember the active login.
        clearActiveSession();
        accounts.remove(previous);
    }

    public static String scopeQuery(String query, String profile) {
        String key = profile == null ? "legacy" : profile;
        if ("legacy".equals(key)) return query;
        if (!key.matches("ig_[a-z0-9_-]{8,64}"))
            throw new IllegalArgumentException("Invalid Instagram profile scope");
        int separator = query.indexOf('?');
        String table = separator < 0 ? query : query.substring(0, separator);
        if (!SCOPED_IG_TABLES.contains(table)) return query;
        String scoped = "instagram_" + table + (separator < 0 ? "" : query.substring(separator));
        return scoped + (scoped.contains("?") ? "&" : "?") +
                "account_key=eq." + URLEncoder.encode(key, StandardCharsets.UTF_8);
    }

    public JSONArray get(String tableQuery) throws Exception {
        NativeAccountScope scope = captureRequestScope(tableQuery);
        return getUnscoped(scopeQuery(tableQuery, scope.profile), scope);
    }

    public JSONArray getUnscoped(String tableQuery) throws Exception {
        return getUnscoped(tableQuery, captureRequestScope(null));
    }

    private JSONArray getUnscoped(String tableQuery, NativeAccountScope scope) throws Exception {
        String response = raw("GET", "/rest/v1/" + tableQuery, null, true, null, scope, true);
        return response.isBlank() ? new JSONArray() : new JSONArray(response);
    }

    public void upsert(String table, String conflict, JSONArray rows) throws Exception {
        requireTransportAllowed("POST", "/rest/v1/" + table);
        NativeAccountScope scope = captureRequestScope(table);
        // Do not rewrite the caller's rows if admission or transport fails.
        rows = new JSONArray(rows.toString());
        boolean scoped = !"legacy".equals(scope.profile) && SCOPED_IG_TABLES.contains(table);
        if (scoped) {
            table = "instagram_" + table;
            String[] keys = conflict.split(",");
            if (!conflict.contains("account_key")) {
                StringBuilder rebuilt = new StringBuilder();
                for (String key : keys) {
                    if (rebuilt.length() > 0) rebuilt.append(',');
                    rebuilt.append(key.trim());
                    if ("user_id".equals(key.trim())) rebuilt.append(",account_key");
                }
                conflict = rebuilt.toString();
            }
            for (int i = 0; i < rows.length(); i++) {
                JSONObject row = rows.optJSONObject(i);
                if (row != null) row.put("account_key", scope.profile);
            }
        }
        Map<String, String> headers = new HashMap<>();
        headers.put("Prefer", "resolution=merge-duplicates,return=minimal");
        raw("POST", "/rest/v1/" + table + "?on_conflict=" +
                URLEncoder.encode(conflict, StandardCharsets.UTF_8), rows.toString(), true, headers, scope, true);
    }

    public void patch(String tableQuery, JSONObject body) throws Exception {
        requireTransportAllowed("PATCH", "/rest/v1/" + tableQuery);
        NativeAccountScope scope = captureRequestScope(tableQuery);
        Map<String, String> headers = new HashMap<>();
        headers.put("Prefer", "return=minimal");
        raw("PATCH", "/rest/v1/" + scopeQuery(tableQuery, scope.profile),
                body.toString(), true, headers, scope, true);
    }

    public void delete(String tableQuery) throws Exception {
        requireTransportAllowed("DELETE", "/rest/v1/" + tableQuery);
        NativeAccountScope scope = captureRequestScope(tableQuery);
        deleteUnscoped(scopeQuery(tableQuery, scope.profile), scope);
    }

    // One atomic, owner-RLS-protected server transaction; never accept a legacy key.
    /** Atomic metadata-only identity update; profile keys and historical rows never move. */
    public void setInstagramUsername(String key, String username, String expected, String transferFrom) throws Exception {
        requireTransportAllowed("POST", "/rest/v1/rpc/igc_set_instagram_username");
        NativeAccountScope scope = captureRequestScope(null);
        if (key == null || !key.matches("(legacy|ig_[a-z0-9_-]{8,64})"))
            throw new IllegalArgumentException("Perfil de Instagram inválido.");
        if (username == null || !username.matches("[a-z0-9._]{1,30}"))
            throw new IllegalArgumentException("@usuario inválido.");
        JSONObject input = new JSONObject().put("p_account_key", key)
                .put("p_new_username", username)
                .put("p_expected_username", expected == null || expected.isBlank() ? JSONObject.NULL : expected)
                .put("p_transfer_from_key", transferFrom == null ? JSONObject.NULL : transferFrom);
        String result = raw("POST", "/rest/v1/rpc/igc_set_instagram_username",
                input.toString(), true, null, scope, true);
        if (!"true".equals(result.trim()))
            throw new IOException("La base de datos no confirmó el cambio de usuario.");
    }

    public JSONArray getInstagramProfileSummaries() throws Exception {
        return getUnscoped("rpc/igc_instagram_profile_summaries");
    }

    public void deleteInstagramProfile(String key, String expectedUsername) throws Exception {
        requireTransportAllowed("POST", "/rest/v1/rpc/igc_delete_instagram_profile");
        NativeAccountScope scope = captureRequestScope(null);
        if (key == null || !key.matches("ig_[a-z0-9_-]{8,64}"))
            throw new IllegalArgumentException("No se puede borrar Datos anteriores.");
        if (expectedUsername != null && !expectedUsername.isBlank()
                && !expectedUsername.matches("[a-z0-9._]{1,30}"))
            throw new IllegalArgumentException("@usuario del perfil inválido.");
        JSONObject input = new JSONObject().put("p_account_key", key)
                .put("p_expected_username", expectedUsername == null || expectedUsername.isBlank()
                        ? JSONObject.NULL : expectedUsername);
        String result = raw("POST", "/rest/v1/rpc/igc_delete_instagram_profile",
                input.toString(), true, null, scope, true);
        if (!"true".equals(result.trim()))
            throw new IOException("No se pudo confirmar la eliminación del perfil.");
    }

    public void deleteUnscoped(String tableQuery) throws Exception {
        requireTransportAllowed("DELETE", "/rest/v1/" + tableQuery);
        deleteUnscoped(tableQuery, captureRequestScope(null));
    }

    private void deleteUnscoped(String tableQuery, NativeAccountScope scope) throws Exception {
        Map<String, String> headers = new HashMap<>();
        headers.put("Prefer", "return=minimal");
        raw("DELETE", "/rest/v1/" + tableQuery, null, true, headers, scope, true);
    }

    private void load() {
        email = prefs.getString("email", "");
        accessToken = prefs.getString("access", "");
        refreshToken = prefs.getString("refresh", "");
        expiresAt = prefs.getLong("expires_at", 0);
        restoreInstagramProfile();
        // Upgrade the existing signed-in account into encrypted multi-login
        // storage without requiring an extra password prompt.
        rememberCurrentSession();
    }

    private long tokenExpiry(JSONObject result) {
        long at = result.optLong("expires_at", 0);
        if (at > 1_000_000_000L) return at;
        long seconds = result.optLong("expires_in", 0);
        if (seconds > 0) return System.currentTimeMillis() / 1000L + seconds;
        try {
            String[] parts = result.optString("access_token", "").split("\\.");
            if (parts.length < 2) return 0;
            String json = new String(Base64.decode(parts[1],
                    Base64.URL_SAFE | Base64.NO_WRAP | Base64.NO_PADDING), StandardCharsets.UTF_8);
            return new JSONObject(json).optLong("exp", 0);
        } catch (Exception ignored) { return 0; }
    }

    /** Commit a complete pair and its verified owner together, never borrow another
     * account's refresh token or change preferences on a malformed auth response. */
    synchronized void saveSession(JSONObject result, String expectedOwner, boolean nativeNewer) throws IOException {
        JSONObject user = result == null ? null : result.optJSONObject("user");
        Object rawOwner = user == null ? null : user.opt("email");
        Object rawAccess = result == null ? null : result.opt("access_token");
        Object rawRefresh = result == null ? null : result.opt("refresh_token");
        if (!(rawOwner instanceof String) || !(rawAccess instanceof String) || !(rawRefresh instanceof String))
            throw new IOException("Authentication response has no complete owner and token pair.");
        String owner = ((String) rawOwner).trim();
        String access = (String) rawAccess;
        String refresh = (String) rawRefresh;
        long expiry = tokenExpiry(result);
        if (expectedOwner == null || expectedOwner.isBlank() || owner.isBlank()
                || !owner.equalsIgnoreCase(expectedOwner.trim()) || access.isBlank()
                || refresh.isBlank() || expiry <= 0)
            throw new IOException("Authentication response does not match the requested account.");
        boolean changed = !hasSession() || !getEmail().equalsIgnoreCase(owner);
        String previousProfile = activeInstagramProfile;
        if (hasSession() && changed && !rememberCurrentSession())
            throw new IOException("Could not remember the active account. It remains signed in; retry before switching.");
        email = owner;
        restoreInstagramProfile();
        if (changed || !previousProfile.equals(activeInstagramProfile)) requestScopeEpoch++;
        accessToken = access;
        refreshToken = refresh;
        expiresAt = expiry;
        prefs.edit().putString("email", email)
                .putString("access", accessToken)
                .putString("refresh", refreshToken)
                .putLong("expires_at", expiresAt)
                .putBoolean("native_newer", nativeNewer)
                .apply();
        rememberCurrentSession();
    }

    private synchronized boolean refreshSession() {
        try {
            if (refreshToken == null || refreshToken.isBlank() || getEmail().isBlank()) return false;
            String expectedOwner = getEmail();
            JSONObject result = requestObject("POST", "/auth/v1/token?grant_type=refresh_token",
                    new JSONObject().put("refresh_token", refreshToken),
                    false, null);
            saveSession(result, expectedOwner, true);
            return hasSession();
        } catch (Exception ignored) {
            // Do not destroy the remembered session on a transient auth/network failure.
            // The Web workspace may still own a newer rotated refresh token and will bridge
            // it back into native storage as soon as it refreshes successfully.
            return false;
        }
    }

    private JSONObject requestObject(String method, String path, JSONObject body,
                                     boolean auth, Map<String, String> headers) throws Exception {
        String raw = raw(method, path, body == null ? null : body.toString(), auth, headers);
        return raw.isBlank() ? new JSONObject() : new JSONObject(raw);
    }

    private synchronized NativeAccountScope captureRequestScope(String tableQuery) {
        if (tableQuery != null) requireConfirmedProfile(tableQuery);
        if (!hasSession() || getEmail().isBlank())
            throw new IllegalStateException("Sign in before accessing synchronized data.");
        return new NativeAccountScope(getEmail(), activeInstagramProfile, requestScopeEpoch);
    }

    private synchronized void ensureRequestScope(NativeAccountScope scope) throws IOException {
        if (scope == null || !scope.matches(hasSession(), getEmail(), activeInstagramProfile, requestScopeEpoch))
            throw new IOException("Account or Instagram workspace changed during request; response discarded.");
    }

    private synchronized String tokenForRequest(NativeAccountScope scope, boolean allowRefresh) throws IOException {
        ensureRequestScope(scope);
        if (allowRefresh && expiresAt > 0 && expiresAt <= System.currentTimeMillis() / 1000L + 90) {
            refreshSession(); // One bounded preflight; the 401 fallback remains intact.
        }
        ensureRequestScope(scope);
        return accessToken;
    }

    private synchronized boolean refreshForRequest(NativeAccountScope scope) throws IOException {
        ensureRequestScope(scope);
        boolean refreshed = refreshSession();
        ensureRequestScope(scope);
        return refreshed;
    }

    private String raw(String method, String path, String body, boolean auth,
                       Map<String, String> headers) throws Exception {
        return raw(method, path, body, auth, headers, auth ? captureRequestScope(null) : null, true);
    }

    static boolean blocksDeveloperMutation(String method, String path) {
        String verb = method == null ? "" : method.toUpperCase(Locale.ROOT);
        String route = path == null ? "" : path;
        // Real Auth sign-in/OTP/refresh/logout are allowed; all native
        // REST table mutations and Auth account modifications are denied.
        return (route.startsWith("/rest/v1/") && !"GET".equals(verb))
                || (route.startsWith("/auth/v1/user") && !"GET".equals(verb));
    }

    private void requireTransportAllowed(String method, String path) throws IOException {
        if (developerReadOnly && blocksDeveloperMutation(method, path))
            throw new IOException("Developer Edition: production cloud modifications are disabled.");
    }

    private String raw(String method, String path, String body, boolean auth,
                       Map<String, String> headers, NativeAccountScope scope,
                       boolean allowRefresh) throws Exception {
        requireTransportAllowed(method, path);
        // The URL, body, and token belong to one captured scope. Never borrow
        // another account's token after a switch, including A-B-A and 401.
        String requestToken = auth ? tokenForRequest(scope, allowRefresh) : "";
        HttpURLConnection connection = connections.open(new URL(BASE_URL + path));
        try {
            if (auth) ensureRequestScope(scope);
            connection.setRequestMethod(method);
            connection.setConnectTimeout(15_000);
            connection.setReadTimeout(20_000);
            connection.setRequestProperty("apikey", PUBLISHABLE_KEY);
            connection.setRequestProperty("Content-Type", "application/json");
            connection.setRequestProperty("Accept", "application/json");
            if (auth) connection.setRequestProperty("Authorization", "Bearer " + requestToken);
            if (headers != null) {
                for (Map.Entry<String, String> entry : headers.entrySet()) {
                    if (auth && "Authorization".equalsIgnoreCase(entry.getKey()))
                        throw new IOException("Authenticated request cannot override its captured token.");
                    connection.setRequestProperty(entry.getKey(), entry.getValue());
                }
            }

            if (auth) ensureRequestScope(scope);
            if (body != null) {
                connection.setDoOutput(true);
                try (OutputStream stream = connection.getOutputStream()) {
                    stream.write(body.getBytes(StandardCharsets.UTF_8));
                }
            }

            int status = connection.getResponseCode();
            InputStream input = status >= 200 && status < 300
                    ? connection.getInputStream()
                    : connection.getErrorStream();

            String response = "";
            if (input != null) {
                try (BufferedReader reader = new BufferedReader(new InputStreamReader(input, StandardCharsets.UTF_8))) {
                    StringBuilder builder = new StringBuilder();
                    String line;
                    while ((line = reader.readLine()) != null) builder.append(line);
                    response = builder.toString();
                }
            }

            if (auth) ensureRequestScope(scope);
            if ((status == 401 || status == 403) && auth && allowRefresh && refreshForRequest(scope)) {
                return raw(method, path, body, true, headers, scope, false);
            }

            if (status < 200 || status >= 300) {
                String message = response;
                try {
                    JSONObject error = new JSONObject(response);
                    message = error.optString("msg",
                            error.optString("message",
                                    error.optString("error_description", response)));
                } catch (Exception ignored) {}
                throw new IOException("HTTP " + status + (message.isBlank() ? "" : " · " + message));
            }

            return response;
        } finally {
            connection.disconnect();
        }
    }
}
