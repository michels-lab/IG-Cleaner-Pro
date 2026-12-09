package com.michelslab.igcleaner;

import static org.junit.Assert.*;

import android.content.Context;
import androidx.test.core.app.ApplicationProvider;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import org.json.JSONObject;
import org.junit.Test;
import org.junit.runner.RunWith;
import java.util.UUID;

/** Exercises encrypted login slots on a real Android Keystore/emulator.
 * No network, real credentials, or production accounts are used.
 */
@RunWith(AndroidJUnit4.class)
public class RememberedAccountSwitchTest {
    @Test public void switchingLoginsKeepsSeparateTokenAndOnlySignOutForgetsActive() throws Exception {
        Context context = ApplicationProvider.getApplicationContext();
        AccountSessionVault vault = new AccountSessionVault(context);
        SyncApi api = new SyncApi(context);
        String prefix = UUID.randomUUID().toString().replace("-", "");
        String one = "first." + prefix + "@example.test";
        String two = "second." + prefix + "@example.test";
        long expiry = System.currentTimeMillis()/1000L + 3600;
        JSONObject a = new JSONObject()
                .put("access_token", "access-first-" + prefix)
                .put("refresh_token", "refresh-first-" + prefix)
                .put("expires_at", expiry)
                .put("user", new JSONObject().put("email", one));
        JSONObject b = new JSONObject()
                .put("access_token", "access-second-" + prefix)
                .put("refresh_token", "refresh-second-" + prefix)
                .put("expires_at", expiry)
                .put("user", new JSONObject().put("email", two));
        vault.store(one, a);
        vault.store(two, b);
        try {
            assertTrue(vault.accounts().contains(one));
            assertTrue(vault.accounts().contains(two));
            assertFalse(context.getSharedPreferences("igc_account_sessions_v1",
                    Context.MODE_PRIVATE).getString("session:" + one, "")
                    .contains("refresh-first"));
            api.activateRememberedAccount(one);
            assertEquals(one, api.getEmail());
            assertEquals("access-first-" + prefix, api.getAccessToken());
            api.activateRememberedAccount(two);
            assertEquals(two, api.getEmail());
            assertEquals("access-second-" + prefix, api.getAccessToken());
            assertTrue(api.rememberedAccounts().contains(one));
            api.logout();
            assertFalse(api.hasSession());
            assertFalse(vault.accounts().contains(two));
            assertTrue(vault.accounts().contains(one));
            api.activateRememberedAccount(one);
            assertEquals(one, api.getEmail());
        } finally {
            vault.remove(one);
            vault.remove(two);
            api.prepareAnotherAccount();
        }
    }

    @Test public void collidingLegacyOwnerKeysCannotCrossNativePreferences() throws Exception {
        Context context = ApplicationProvider.getApplicationContext();
        android.content.SharedPreferences prefs = context.getSharedPreferences("igc_sync", Context.MODE_PRIVATE);
        android.content.SharedPreferences cache = context.getSharedPreferences("igc_workspace_cache", Context.MODE_PRIVATE);
        String suffix = UUID.randomUUID().toString() + "@example.test";
        String one = "a0" + suffix;
        String two = "_n" + suffix;
        assertEquals(one.hashCode(), two.hashCode()); // Real Java 32-bit collision.
        String old = Integer.toHexString(one.hashCode());
        String oldSelection = "instagram_profile_" + old;
        String oldLabel = "instagram_profile_label_" + old;
        String oldCache = "following_" + old;
        String keyA = NativeAccountScope.storageOwnerKey(one);
        String keyB = NativeAccountScope.storageOwnerKey(two);
        assertNotEquals(keyA, keyB);
        assertEquals(keyA, NativeAccountScope.storageOwnerKey(" " + one.toUpperCase(java.util.Locale.ROOT) + " "));
        String cacheA = NativeAccountScope.storageWorkspaceKey(one, "legacy");
        String cacheB = NativeAccountScope.storageWorkspaceKey(two, "legacy");
        assertNotEquals(cacheA, cacheB);
        assertNotEquals(cacheA, NativeAccountScope.storageWorkspaceKey(one, "ig_fixture_two"));
        prefs.edit().putString(oldSelection, "ig_unknown_owner").putString(oldLabel, "Unbound label").commit();
        cache.edit().putString(oldCache, "[\"unbound.fixture\"]").commit();
        SyncApi api = new SyncApi(context);
        api.prepareAnotherAccount();
        try {
            api.setEmail(one);
            assertTrue(api.needsInstagramProfileSelection());
            assertEquals("legacy", api.getInstagramProfile());
            assertEquals("Select Instagram profile", api.getInstagramProfileLabel());
            assertThrows(IllegalStateException.class, () -> api.get("list_snapshots?select=*"));
            api.setInstagramProfile("ig_fixture_one", "First fixture");
            assertFalse(api.needsInstagramProfileSelection());
            api.setEmail(two);
            assertTrue(api.needsInstagramProfileSelection());
            assertEquals("legacy", api.getInstagramProfile());
            api.setInstagramProfile("legacy", "Second fixture");
            assertEquals("Second fixture", api.getInstagramProfileLabel());
            api.setEmail(one);
            assertEquals("ig_fixture_one", api.getInstagramProfile());
            assertEquals("First fixture", api.getInstagramProfileLabel());
            api.setEmail(two);
            assertEquals("legacy", api.getInstagramProfile());
            assertEquals("Second fixture", api.getInstagramProfileLabel());
            assertEquals("ig_unknown_owner", prefs.getString(oldSelection, ""));
            assertEquals("Unbound label", prefs.getString(oldLabel, ""));
            assertEquals("[\"unbound.fixture\"]", cache.getString(oldCache, ""));
            assertFalse(cache.contains("following_" + cacheA));
            assertFalse(cache.contains("following_" + cacheB));
        } finally {
            api.prepareAnotherAccount();
            prefs.edit().remove(oldSelection).remove(oldLabel)
                    .remove("instagram_profile_" + keyA).remove("instagram_profile_label_" + keyA)
                    .remove("instagram_profile_" + keyB).remove("instagram_profile_label_" + keyB).commit();
            cache.edit().remove(oldCache).commit();
        }
    }

    @Test public void incompleteOrForeignSessionCannotReplaceKnownGoodOwner() throws Exception {
        Context context = ApplicationProvider.getApplicationContext();
        SyncApi api = new SyncApi(context);
        AccountSessionVault vault = new AccountSessionVault(context);
        String suffix = UUID.randomUUID() + "@example.test";
        String one = "first." + suffix, two = "second." + suffix;
        long expiry = System.currentTimeMillis()/1000L + 3600;
        JSONObject a = new JSONObject().put("access_token", "access-a")
                .put("refresh_token", "refresh-a").put("expires_at", expiry)
                .put("user", new JSONObject().put("email", one));
        JSONObject b = new JSONObject().put("access_token", "access-b")
                .put("refresh_token", "refresh-b").put("expires_at", expiry)
                .put("user", new JSONObject().put("email", two));
        api.prepareAnotherAccount();
        try {
            api.saveSession(a, one, true);
            String initial = api.webSession().toString();
            JSONObject incomplete = new JSONObject(b.toString());
            incomplete.remove("refresh_token");
            assertThrows(java.io.IOException.class, () -> api.saveSession(incomplete, two, true));
            assertThrows(java.io.IOException.class, () -> api.saveSession(b, one, true));
            JSONObject missingOwner = new JSONObject(a.toString());
            missingOwner.remove("user");
            JSONObject nullPair = new JSONObject(a.toString()).put("refresh_token", JSONObject.NULL);
            assertThrows(java.io.IOException.class, () -> api.saveSession(nullPair, one, true));
            api.adoptWebSession(missingOwner.toString());
            api.adoptWebSession(incomplete.toString());
            api.adoptWebSession(b.toString());
            assertThrows(IllegalStateException.class, () -> api.setEmail(two));
            assertEquals(initial, api.webSession().toString());
            SyncApi restored = new SyncApi(context);
            assertEquals(one, restored.getEmail());
            assertEquals("refresh-a", restored.getRefreshToken());
            assertFalse(vault.accounts().contains(two));
            api.saveSession(b, two, true);
            assertEquals(two, api.getEmail());
            assertEquals("refresh-b", api.getRefreshToken());
            api.activateRememberedAccount(one);
            assertEquals(one, api.getEmail());
            assertEquals("refresh-a", api.getRefreshToken());
        } finally {
            api.prepareAnotherAccount();
            vault.remove(one);
            vault.remove(two);
        }
    }

    private static JSONObject fixtureSession(String email, String token) throws Exception {
        return new JSONObject().put("access_token", "access-" + token)
                .put("refresh_token", "refresh-" + token)
                .put("expires_at", System.currentTimeMillis()/1000L + 3600)
                .put("user", new JSONObject().put("email", email));
    }

    private static final class OfflineConnection extends java.net.HttpURLConnection {
        final java.util.Map<String, String> headers = new java.util.HashMap<>();
        final java.io.ByteArrayOutputStream sent = new java.io.ByteArrayOutputStream();
        final int code;
        final String response;
        Runnable beforeResponse;
        OfflineConnection(java.net.URL url, int code, String response) {
            super(url); this.code=code; this.response=response;
        }
        @Override public void setRequestProperty(String key, String value) { headers.put(key,value); }
        @Override public java.io.OutputStream getOutputStream() { return sent; }
        @Override public int getResponseCode() { if (beforeResponse!=null) beforeResponse.run(); return code; }
        @Override public java.io.InputStream getInputStream() {
            return new java.io.ByteArrayInputStream(response.getBytes(java.nio.charset.StandardCharsets.UTF_8));
        }
        @Override public java.io.InputStream getErrorStream() { return getInputStream(); }
        @Override public void connect() {}
        @Override public void disconnect() {}
        @Override public boolean usingProxy() { return false; }
    }

    @Test public void scopedTransportDiscardsLateSuccessAndNeverRefreshesDifferentOwner() throws Exception {
        Context context=ApplicationProvider.getApplicationContext();
        AccountSessionVault vault=new AccountSessionVault(context);
        String suffix=UUID.randomUUID()+"@example.test";
        String a="request-a."+suffix,b="request-b."+suffix;
        JSONObject sa=fixtureSession(a,"a"),sb=fixtureSession(b,"b");
        java.util.ArrayList<OfflineConnection> requests=new java.util.ArrayList<>();
        SyncApi[] holder=new SyncApi[1];
        int[] mode={0};
        SyncApi api=new SyncApi(context,url->{
            OfflineConnection c=new OfflineConnection(url,mode[0]==0?401:200,mode[0]==0?"{}":"[]");
            requests.add(c);
            c.beforeResponse=()->{
                try {
                    if(mode[0]==0) holder[0].saveSession(sb,b,true);
                    else {
                        holder[0].setInstagramProfile("ig_fixture_two");
                        holder[0].setInstagramProfile("ig_fixture_one");
                    }
                }catch(Exception e){throw new RuntimeException(e);}
            };
            return c;
        });
        holder[0]=api;
        api.prepareAnotherAccount();
        try {
            api.saveSession(sa,a,true);
            api.setInstagramProfile("ig_fixture_one");
            assertThrows(java.io.IOException.class,()->api.get("list_snapshots?select=*"));
            assertEquals(1,requests.size()); // Never refresh/retry with B's token.
            assertEquals("Bearer access-a",requests.get(0).headers.get("Authorization"));
            assertTrue(requests.get(0).getURL().toString().contains("account_key=eq.ig_fixture_one"));
            assertEquals(b,api.getEmail());assertEquals("access-b",api.getAccessToken());
            api.saveSession(sa,a,true);
            api.setInstagramProfile("ig_fixture_one");
            mode[0]=1;
            assertThrows(java.io.IOException.class,()->api.get("list_snapshots?select=*"));
            assertEquals(2,requests.size()); // A-profile1 -> profile2 -> profile1, not accepted.
            assertEquals("ig_fixture_one",api.getInstagramProfile());
            assertEquals(a,api.getEmail());
        } finally {
            api.prepareAnotherAccount(); vault.remove(a); vault.remove(b);
            android.content.SharedPreferences prefs=context.getSharedPreferences("igc_sync",Context.MODE_PRIVATE);
            prefs.edit().remove("instagram_profile_"+NativeAccountScope.storageOwnerKey(a))
                .remove("instagram_profile_label_"+NativeAccountScope.storageOwnerKey(a)).commit();
        }
    }

    @Test public void sameScopeRefreshRetainsFrozenPathAndUpsertDoesNotMutateInput() throws Exception {
        Context context=ApplicationProvider.getApplicationContext();
        AccountSessionVault vault=new AccountSessionVault(context);
        String owner="request-refresh."+UUID.randomUUID()+"@example.test";
        JSONObject first=fixtureSession(owner,"old"),renewed=fixtureSession(owner,"new");
        java.util.ArrayList<OfflineConnection> requests=new java.util.ArrayList<>();
        SyncApi api=new SyncApi(context,url->{
            int n=requests.size();
            OfflineConnection c=new OfflineConnection(url,n==0?401:200,n==1?renewed.toString():"[]");
            requests.add(c);return c;
        });
        api.prepareAnotherAccount();
        try {
            api.saveSession(first,owner,true);
            api.setInstagramProfile("ig_fixture_one");
            assertEquals(0,api.get("profile_state?select=*").length());
            assertEquals(3,requests.size());
            assertEquals("Bearer access-old",requests.get(0).headers.get("Authorization"));
            assertNull(requests.get(1).headers.get("Authorization"));
            assertEquals("Bearer access-new",requests.get(2).headers.get("Authorization"));
            assertEquals(requests.get(0).getURL().toExternalForm(),requests.get(2).getURL().toExternalForm());
            org.json.JSONArray rows=new org.json.JSONArray().put(new JSONObject().put("username","fixture"));
            api.upsert("profile_state","user_id,username",rows);
            assertFalse(rows.getJSONObject(0).has("account_key"));
            assertTrue(requests.get(3).sent.toString("UTF-8").contains("ig_fixture_one"));
            assertEquals("Bearer access-new",requests.get(3).headers.get("Authorization"));
        } finally {
            api.prepareAnotherAccount(); vault.remove(owner);
            android.content.SharedPreferences prefs=context.getSharedPreferences("igc_sync",Context.MODE_PRIVATE);
            prefs.edit().remove("instagram_profile_"+NativeAccountScope.storageOwnerKey(owner))
                .remove("instagram_profile_label_"+NativeAccountScope.storageOwnerKey(owner)).commit();
        }
    }

    @Test public void mismatchCannotActivateDifferentAccount() throws Exception {
        Context context = ApplicationProvider.getApplicationContext();
        AccountSessionVault vault = new AccountSessionVault(context);
        String target = "mismatch." + UUID.randomUUID() + "@example.test";
        String other = "other." + UUID.randomUUID() + "@example.test";
        android.content.SharedPreferences real = context.getSharedPreferences(
                "igc_account_sessions_v1", Context.MODE_PRIVATE);
        SyncApi api = new SyncApi(context);
        api.prepareAnotherAccount();
        try {
            JSONObject good = fixtureSession(target, "good");
            JSONObject foreign = fixtureSession(other, "foreign");
            api.saveSession(good, target, true);
            String key = "session:" + target;
            String before = real.getString(key, "");
            assertFalse(before.isBlank());
            assertThrows(IllegalArgumentException.class, () -> vault.store(target, foreign));
            JSONObject badPair = new JSONObject(good.toString()).put("refresh_token", JSONObject.NULL);
            assertThrows(IllegalArgumentException.class, () -> vault.store(target, badPair));
            assertEquals(before, real.getString(key, ""));
            assertEquals("refresh-good", vault.read(target).getString("refresh_token"));
            vault.store(other, foreign);

            // Real preferences + real Android keystore, but a deliberately
            // failed disk-commit acknowledgement. Never use a real provider.
            android.content.SharedPreferences failing =
                    (android.content.SharedPreferences) java.lang.reflect.Proxy.newProxyInstance(
                            getClass().getClassLoader(), new Class[]{android.content.SharedPreferences.class},
                            (proxy, method, args) -> {
                                if ("edit".equals(method.getName())) {
                                    return java.lang.reflect.Proxy.newProxyInstance(
                                            getClass().getClassLoader(),
                                            new Class[]{android.content.SharedPreferences.Editor.class},
                                            (editor, operation, values) -> {
                                                if ("commit".equals(operation.getName())) return false;
                                                if ("apply".equals(operation.getName())) return null;
                                                return editor;
                                            });
                                }
                                return method.invoke(real, args);
                            });
            SyncApi blocked = new SyncApi(context, url -> {
                throw new AssertionError("Storage failure must not contact the provider");
            }, new AccountSessionVault(failing));
            assertEquals(target, blocked.getEmail());
            assertThrows(IllegalStateException.class, blocked::prepareAnotherAccount);
            assertThrows(java.io.IOException.class, () -> blocked.activateRememberedAccount(other));
            assertThrows(java.io.IOException.class, () -> blocked.saveSession(foreign, other, true));
            assertEquals(target, blocked.getEmail());
            assertEquals("access-good", blocked.getAccessToken());
            assertEquals("refresh-good", blocked.getRefreshToken());
            assertEquals(before, real.getString(key, ""));
            assertEquals(target, new SyncApi(context).getEmail());
            // A healthy retry remains possible without losing either login.
            api.activateRememberedAccount(other);
            assertEquals(other, api.getEmail());
            api.activateRememberedAccount(target);
            assertEquals(target, api.getEmail());
        } finally {
            api.prepareAnotherAccount();
            vault.remove(target);
            vault.remove(other);
        }
    }
}
