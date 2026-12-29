package com.michelslab.igcleaner;

import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.ContentValues;
import android.database.Cursor;
import android.content.SharedPreferences;
import android.net.Uri;
import android.provider.MediaStore;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.Environment;
import android.text.format.DateFormat;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.HapticFeedbackConstants;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;
import android.widget.ProgressBar;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import androidx.annotation.NonNull;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.graphics.Insets;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;
import androidx.swiperefreshlayout.widget.SwipeRefreshLayout;

import com.google.android.material.appbar.MaterialToolbar;
import com.google.android.material.bottomnavigation.BottomNavigationView;
import com.google.android.material.button.MaterialButton;
import com.google.android.material.button.MaterialButtonToggleGroup;
import com.google.android.material.card.MaterialCardView;
import com.google.android.material.dialog.MaterialAlertDialogBuilder;
import com.google.android.material.progressindicator.LinearProgressIndicator;
import com.google.android.material.snackbar.Snackbar;
import com.google.android.material.textfield.TextInputEditText;
import com.google.android.material.textfield.TextInputLayout;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.io.IOException;
import java.nio.file.Files;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Date;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.atomic.AtomicReference;
import java.util.concurrent.atomic.AtomicLong;

public final class MainActivity extends AppCompatActivity {
    private final ExecutorService io = Executors.newSingleThreadExecutor();
    private final Handler mainHandler = new Handler(Looper.getMainLooper());

    private SyncApi api;
    private String deviceId;
    private String currentScreen = "workspace";
    private String workspaceTargetPage = "";
    // Each native sync gets a distinct generation. Returning A -> B -> A
    // must never accept the delayed response from the *first* A request.
    private volatile long workspaceSyncGeneration = 0L;
    // Separate identity epoch: ordinary workspace refresh must not invalidate a backup.
    private final AtomicLong nativeAccountEpoch = new AtomicLong();

    private MaterialToolbar toolbar;
    private BottomNavigationView bottomNav;
    private FrameLayout content;
    private TextView globalStatus;
    private TextView brandContext;

    private volatile WebView workspaceWebView;
    private ProgressBar workspaceLoading;
    private ValueCallback<Uri[]> filePathCallback;
    private static final int FILE_CHOOSER_REQUEST = 12035;
    private static final String[] SYNC_TABLES = new String[]{
            "devices",
            "audit_events",
            "focus_batches",
            "focus_batch_items",
            "profile_state",
            "list_snapshots",
            "workspace_state",
            "instagram_accounts",
            "instagram_audit_events",
            "instagram_focus_batches",
            "instagram_focus_batch_items",
            "instagram_profile_state",
            "instagram_list_snapshots",
            "instagram_workspace_state"
    };

    private View mobileWorkspaceView;
    private RecyclerView workspaceProfileList;
    private WorkspaceProfileAdapter workspaceAdapter;
    private TextView mobileWorkspaceTitle;
    private TextView mobileWorkspaceSubtitle;
    private TextView workspaceSectionTitle;
    private TextView workspaceSectionSubtitle;
    private TextView kpiMain;
    private TextView kpiMainLabel;
    private TextView kpiSecondary;
    private TextView kpiSecondaryLabel;
    private TextView homeReviewCount;
    private TextView homeReviewLabel;
    private TextView homeMutualCount;
    private TextView homeFollowerCount;
    private TextView homePendingCount;
    private TextView homePendingLabel;
    private View homeKpis;
    private View sectionKpis;
    private View reviewTabsScroll;
    private TextInputLayout workspaceSearchLayout;
    private LinearProgressIndicator workspaceSyncProgress;
    private SwipeRefreshLayout workspaceRefresh;
    private JSONArray syncedFollowing = new JSONArray();
    private JSONArray syncedFollowers = new JSONArray();
    private JSONArray syncedPending = new JSONArray();
    // Pending is an imported/synchronized export, never a live Instagram check.
    // Preserve provenance across cold launches to distinguish a stale cached 52
    // from an authoritative newer, explicitly imported empty list.
    private boolean pendingSnapshotPresent = false;
    private boolean pendingSnapshotCached = false;
    private long pendingSnapshotCapturedAt = 0L;
    private JSONObject syncedWorkspaceState = new JSONObject();
    private boolean syncedReviewStateAvailable = false;
    private String workspaceSection = "home";
    private static final String CACHE_PREFS = "igc_workspace_cache";

    private View focusView;
    private TextView focusTitle;
    private TextView focusSubtitle;
    private LinearProgressIndicator focusProgress;
    private TextView focusProgressLabel;
    private ScrollView batchScroll;
    private LinearLayout batchContainer;
    private RecyclerView profileList;
    private LinearLayout focusActions;
    private MaterialButton nextPending;
    private MaterialButton finishBatch;
    private MaterialButton refreshFocus;
    private ProfileAdapter focusAdapter;
    private TextView doubleCheckCycleStats;

    private JSONObject currentBatch;
    private JSONArray currentItems = new JSONArray();
    private final Map<String, JSONObject> itemByUsername = new HashMap<>();
    private final Set<String> opened = new HashSet<>();
    private final Set<String> remotelyReviewed = new HashSet<>();
    private final Map<String, String> reviewedDevice = new HashMap<>();

    private View auditView;
    private RecyclerView auditList;
    private MaterialButton finishAudit;
    private ProfileAdapter auditAdapter;
    private final Map<String, JSONObject> auditEventByUsername = new HashMap<>();
    private final Set<String> auditOpened = new HashSet<>();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        api = new SyncApi(this);
        deviceId = getSharedPreferences("igc_sync", MODE_PRIVATE)
                .getString("device_id", "");
        if (deviceId.isBlank()) {
            deviceId = "android_" + UUID.randomUUID();
            getSharedPreferences("igc_sync", MODE_PRIVATE)
                    .edit().putString("device_id", deviceId).apply();
        }

        View root = findViewById(R.id.mainRoot);
        toolbar = findViewById(R.id.toolbar);
        bottomNav = findViewById(R.id.bottomNav);
        content = findViewById(R.id.content);
        globalStatus = findViewById(R.id.globalStatus);
        brandContext = findViewById(R.id.brandContext);

        // Keep app content below the status bar, while the bottom navigation owns
        // the navigation-bar inset. This avoids double-insetting and clipped labels
        // on Samsung 3-button navigation as well as gesture navigation.
        final int navBaseHeight = dp(80);
        final int navBaseTop = dp(4);
        final int navBaseBottom = dp(8);
        ViewCompat.setOnApplyWindowInsetsListener(root, (v, insets) -> {
            Insets status = insets.getInsets(WindowInsetsCompat.Type.statusBars());
            Insets navigation = insets.getInsets(WindowInsetsCompat.Type.navigationBars());
            v.setPadding(0, status.top, 0, 0);

            ViewGroup.LayoutParams params = bottomNav.getLayoutParams();
            int targetHeight = navBaseHeight + navigation.bottom;
            if (params.height != targetHeight) {
                params.height = targetHeight;
                bottomNav.setLayoutParams(params);
            }
            bottomNav.setPadding(
                    bottomNav.getPaddingLeft(),
                    navBaseTop,
                    bottomNav.getPaddingRight(),
                    navBaseBottom + navigation.bottom);
            return insets;
        });
        ViewCompat.requestApplyInsets(root);

        // Explicit top-header controls: About never enters a three-dot overflow menu.
        View aboutAction = findViewById(R.id.headerAboutButton);
        View syncAction = findViewById(R.id.headerSyncButton);
        aboutAction.setOnClickListener(view -> showAbout());
        syncAction.setOnClickListener(view -> {
            if (isDeveloperEdition()) {
                Snackbar.make(content, "Developer Edition: automatic cloud writes are disabled.", Snackbar.LENGTH_LONG).show();
            } else syncNow();
        });
        // A visible Instagram identity is also a global switcher: changing
        // profiles should never require leaving a Focus/Review workflow just
        // to hunt for the Profile tab. About stays independent and visible.
        brandContext.setOnClickListener(view -> showInstagramProfileManager());

        bottomNav.setOnItemSelectedListener(item -> {
            bottomNav.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK);
            if (item.getItemId() == R.id.navHome) {
                showMobileWorkspaceScreen("home");
                return true;
            }
            if (item.getItemId() == R.id.navReview) {
                showMobileWorkspaceScreen("review");
                return true;
            }
            if (item.getItemId() == R.id.navFocus) {
                showFocusScreen();
                return true;
            }
            if (item.getItemId() == R.id.navActivity) {
                showAuditScreen();
                return true;
            }
            if (item.getItemId() == R.id.navProfile) {
                showNativeAccountScreen();
                return true;
            }
            return false;
        });

        bottomNav.setSelectedItemId(R.id.navHome);
        // Developer APK is independently installed and opens the same WebView
        // workspace with local diagnostics enabled, without changing production.
        if (isDeveloperEdition()) showWorkspaceScreen("", "DEVELOPER EDITION");
    }

    private boolean isDeveloperEdition() {
        return getPackageName().endsWith(".developer");
    }

    @Override
    protected void onDestroy() {
        disposeWorkspaceWebView();
        io.shutdownNow();
        super.onDestroy();
    }

    @Override
    public void onBackPressed() {
        if (("advanced".equals(currentScreen) || "account".equals(currentScreen)) && workspaceWebView != null && workspaceWebView.canGoBack()) {
            workspaceWebView.goBack();
            return;
        }
        if ("focus".equals(currentScreen) && currentBatch != null) {
            currentBatch = null;
            showFocusScreen();
            return;
        }
        super.onBackPressed();
    }


    private void showMobileWorkspaceScreen() {
        showMobileWorkspaceScreen("home");
    }

    private boolean requireConfirmedInstagramWorkspace() {
        if (!api.hasSession() || !api.needsInstagramProfileSelection()) return true;
        // Old preference/cache keys lack provenance; no guessed workspace is loaded.
        showNativeAccountScreen();
        setGlobalStatus("ATTENTION • select your Instagram profile to restore its data");
        mainHandler.post(() -> {
            if (api.hasSession() && api.needsInstagramProfileSelection()
                    && bottomNav.getSelectedItemId() != R.id.navProfile)
                bottomNav.setSelectedItemId(R.id.navProfile);
        });
        return false;
    }

    private void showMobileWorkspaceScreen(String initialSection) {
        if (!requireConfirmedInstagramWorkspace()) return;
        disposeWorkspaceWebView();
        currentScreen = "workspace";
        currentBatch = null;
        workspaceSection = initialSection == null || initialSection.isBlank() ? "home" : initialSection;
        setBrandContext("home".equals(workspaceSection) ? "HOME" : "REVIEW");

        mobileWorkspaceView = LayoutInflater.from(this).inflate(R.layout.screen_mobile_workspace, content, false);
        content.removeAllViews();
        content.addView(mobileWorkspaceView);

        workspaceProfileList = mobileWorkspaceView.findViewById(R.id.workspaceProfileList);
        mobileWorkspaceTitle = mobileWorkspaceView.findViewById(R.id.mobileWorkspaceTitle);
        mobileWorkspaceSubtitle = mobileWorkspaceView.findViewById(R.id.mobileWorkspaceSubtitle);
        workspaceSectionTitle = mobileWorkspaceView.findViewById(R.id.workspaceSectionTitle);
        workspaceSectionSubtitle = mobileWorkspaceView.findViewById(R.id.workspaceSectionSubtitle);
        kpiMain = mobileWorkspaceView.findViewById(R.id.kpiMain);
        kpiMainLabel = mobileWorkspaceView.findViewById(R.id.kpiMainLabel);
        kpiSecondary = mobileWorkspaceView.findViewById(R.id.kpiSecondary);
        kpiSecondaryLabel = mobileWorkspaceView.findViewById(R.id.kpiSecondaryLabel);
        homeReviewCount = mobileWorkspaceView.findViewById(R.id.homeReviewCount);
        homeReviewLabel = mobileWorkspaceView.findViewById(R.id.homeReviewLabel);
        homeMutualCount = mobileWorkspaceView.findViewById(R.id.homeMutualCount);
        homeFollowerCount = mobileWorkspaceView.findViewById(R.id.homeFollowerCount);
        homePendingCount = mobileWorkspaceView.findViewById(R.id.homePendingCount);
        homePendingLabel = mobileWorkspaceView.findViewById(R.id.homePendingLabel);
        homeKpis = mobileWorkspaceView.findViewById(R.id.homeKpis);
        sectionKpis = mobileWorkspaceView.findViewById(R.id.sectionKpis);
        reviewTabsScroll = mobileWorkspaceView.findViewById(R.id.reviewTabsScroll);
        workspaceSearchLayout = mobileWorkspaceView.findViewById(R.id.workspaceSearchLayout);
        workspaceSyncProgress = mobileWorkspaceView.findViewById(R.id.workspaceSyncProgress);
        workspaceRefresh = mobileWorkspaceView.findViewById(R.id.workspaceRefresh);

        workspaceAdapter = new WorkspaceProfileAdapter(row -> {
            mobileWorkspaceView.performHapticFeedback(HapticFeedbackConstants.KEYBOARD_TAP);
            openInstagram(row.username);
        });
        workspaceProfileList.setLayoutManager(new LinearLayoutManager(this));
        workspaceProfileList.setAdapter(workspaceAdapter);

        MaterialButtonToggleGroup tabs = mobileWorkspaceView.findViewById(R.id.workspaceTabs);
        int initialTab = switch (workspaceSection) {
            case "mutuals" -> R.id.tabMutuals;
            case "followers" -> R.id.tabFollowers;
            case "pending" -> R.id.tabPending;
            default -> R.id.tabReview;
        };
        tabs.check(initialTab);
        tabs.addOnButtonCheckedListener((group, checkedId, isChecked) -> {
            if (!isChecked) return;
            group.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK);
            if (checkedId == R.id.tabReview) workspaceSection = "review";
            else if (checkedId == R.id.tabMutuals) workspaceSection = "mutuals";
            else if (checkedId == R.id.tabFollowers) workspaceSection = "followers";
            else if (checkedId == R.id.tabPending) workspaceSection = "pending";
            renderMobileWorkspace();
        });

        TextInputEditText search = mobileWorkspaceView.findViewById(R.id.workspaceSearch);
        search.addTextChangedListener(new TextWatcher() {
            @Override public void beforeTextChanged(CharSequence value, int start, int count, int after) {}
            @Override public void onTextChanged(CharSequence value, int start, int before, int count) {
                if (workspaceAdapter != null) workspaceAdapter.filter(value == null ? "" : value.toString());
            }
            @Override public void afterTextChanged(Editable value) {}
        });

        workspaceRefresh.setColorSchemeResources(R.color.ig_cyan, R.color.ig_blue, R.color.ig_violet);
        workspaceRefresh.setProgressBackgroundColorSchemeResource(R.color.ig_surface_2);
        workspaceRefresh.setOnRefreshListener(this::loadMobileWorkspace);

        if (!api.hasSession()) {
            mobileWorkspaceTitle.setText("Sign in required");
            mobileWorkspaceSubtitle.setText("Open Profile to connect your account and restore your synced workspace.");
            workspaceSectionTitle.setText("Your lists stay private");
            workspaceSectionSubtitle.setText("Once connected, Home and Review restore automatically.");
            workspaceAdapter.submit(new ArrayList<>());
            homeKpis.setVisibility(View.GONE);
            sectionKpis.setVisibility(View.GONE);
            reviewTabsScroll.setVisibility(View.GONE);
            workspaceSearchLayout.setVisibility(View.GONE);
            return;
        }

        boolean restored = loadWorkspaceCache();
        if (restored) {
            renderMobileWorkspace();
            mobileWorkspaceSubtitle.setText("Cached workspace restored · checking for updates…");
        }
        workspaceSyncProgress.setVisibility(View.VISIBLE);
        loadMobileWorkspace();
    }

    private void loadMobileWorkspace() {
        if (!api.hasSession() || !requireConfirmedInstagramWorkspace()) return;
        setGlobalStatus("SYNCING • restoring latest state");
        if (workspaceSyncProgress != null) workspaceSyncProgress.setVisibility(View.VISIBLE);

        final String loadingInstagram = api.getInstagramProfile();
        final String loadingOwner = api.getEmail().trim().toLowerCase(Locale.ROOT);
        final long requestGeneration = ++workspaceSyncGeneration;
        runAsync(() -> {
            try {
                touchDevice();
                JSONArray snapshots = api.get("list_snapshots?select=list_name,payload,item_count,captured_at,source_device,updated_at");
                JSONArray stateRows = api.get("workspace_state?select=payload,updated_at&state_key=eq.primary&limit=1");
                JSONArray profileStates = loadCompleteProfileStates();

                JSONObject stateRow = stateRows.length() > 0 ? stateRows.optJSONObject(0) : null;
                boolean reviewAvailable = stateRow != null || profileStates.length() > 0;
                JSONObject state = stateRow == null ? null : stateRow.optJSONObject("payload");
                if (state == null) state = new JSONObject();
                long snapshotUpdatedAt = stateRow == null
                        ? 0L
                        : parseInstant(stateRow.optString("updated_at", "")).toEpochMilli();
                state.put("_snapshotUpdatedAt", snapshotUpdatedAt);
                mergeRemoteProfileState(state, profileStates);

                JSONArray following = new JSONArray();
                JSONArray followers = new JSONArray();
                JSONArray pending = new JSONArray();
                boolean pendingPresent = false;
                long pendingCapturedAt = 0L;

                for (int i = 0; i < snapshots.length(); i++) {
                    JSONObject snap = snapshots.optJSONObject(i);
                    if (snap == null) continue;
                    JSONArray payload = snap.optJSONArray("payload");
                    if (payload == null) payload = new JSONArray();
                    switch (snap.optString("list_name")) {
                        case "following" -> following = payload;
                        case "followers" -> followers = payload;
                        case "pending" -> {
                            pending = payload;
                            pendingPresent = true;
                            String captured = snap.optString("captured_at", "");
                            if (captured.isBlank()) captured = snap.optString("updated_at", "");
                            pendingCapturedAt = parseInstant(captured).toEpochMilli();
                        }
                    }
                }

                // Final handoff and cache writes happen together on the UI thread,
                // where profile switches also run. Never let an old request
                // overwrite the current Instagram/owner workspace, including A-B-A.
                final JSONArray readyFollowing = following;
                final JSONArray readyFollowers = followers;
                final JSONArray readyPending = pending;
                final boolean readyPendingPresent = pendingPresent;
                final long readyPendingCapturedAt = pendingCapturedAt;
                final JSONObject readyState = state;
                final boolean readyReviews = reviewAvailable;
                mainHandler.post(() -> {
                    if (requestGeneration != workspaceSyncGeneration ||
                            !loadingInstagram.equals(api.getInstagramProfile()) ||
                            !loadingOwner.equalsIgnoreCase(api.getEmail())) return;
                    syncedReviewStateAvailable = readyReviews;
                    syncedFollowing = readyFollowing;
                    syncedFollowers = readyFollowers;
                    syncedPending = readyPending;
                    pendingSnapshotPresent = readyPendingPresent;
                    pendingSnapshotCapturedAt = readyPendingCapturedAt;
                    pendingSnapshotCached = false;
                    syncedWorkspaceState = readyState;
                    saveWorkspaceCache();
                    if (!"workspace".equals(currentScreen) || mobileWorkspaceView == null) return;
                    renderMobileWorkspace();
                    setGlobalStatus("SYNCED • " + DateFormat.getTimeFormat(this).format(new Date()));
                });
            } finally {
                mainHandler.post(() -> {
                    if (requestGeneration != workspaceSyncGeneration) return;
                    if (workspaceSyncProgress != null) workspaceSyncProgress.setVisibility(View.GONE);
                    if (workspaceRefresh != null) workspaceRefresh.setRefreshing(false);
                });
            }
        }, true);
    }

    private JSONArray loadCompleteProfileStates() throws Exception {
        // Supabase/PostgREST can cap a requested 20,000-row response to 1,000.
        // A truncated page silently loses older Pending review decisions and
        // can make already-reviewed users look unresolved on Android.
        // The exact account-scoped query is serialized by the native IO lane.
        final int pageSize = 1000;
        final int maxRows = 250000;
        JSONArray complete = new JSONArray();
        Set<String> seen = new HashSet<>();
        int offset = 0;
        while (offset <= maxRows) {
            JSONArray page = api.get(
                    "profile_state?select=username,module,reviewed_at,reviewed_device,decision,protected,context" +
                    "&order=username.asc,module.asc&limit=" + pageSize + "&offset=" + offset);
            for (int i = 0; i < page.length(); i++) {
                JSONObject item = page.optJSONObject(i);
                if (item == null) throw new IllegalStateException("Invalid review history page");
                String username = item.optString("username", "").trim().toLowerCase(Locale.ROOT);
                String module = item.optString("module", "");
                if (username.isBlank() || module.isBlank() ||
                        !seen.add(username + "|" + module))
                    throw new IllegalStateException("Incomplete or duplicated review history; no cache changed");
                complete.put(item);
            }
            // Stop only on an empty page. A full 1,000-row provider response
            // is never proof that it was the final page.
            if (page.length() == 0) return complete;
            // A provider may cap each response below our requested pageSize.
            // Advance by ACTUALLY returned rows, not by the request limit.
            offset += page.length();
        }
        throw new IllegalStateException("Review history exceeds safe pagination limit; no cache changed");
    }

    private void mergeRemoteProfileState(JSONObject state, JSONArray profileStates) throws Exception {
        Set<String> done = jsonStringSet(state.optJSONArray("done"));
        Set<String> protectedUsers = jsonStringSet(state.optJSONArray("protected"));
        JSONObject reviewedMeta = state.optJSONObject("reviewedMeta");
        if (reviewedMeta == null) reviewedMeta = new JSONObject();
        JSONObject pendingReviewed = state.optJSONObject("pendingReviewedMeta");
        if (pendingReviewed == null) pendingReviewed = new JSONObject();

        // A workspace snapshot may be newer than a review yet contain stale
        // or incomplete review metadata from another device. Merge by each
        // profile's reviewedAt, never by the snapshot's upload time.
        for (int i = 0; i < profileStates.length(); i++) {
            JSONObject row = profileStates.optJSONObject(i);
            if (row == null) continue;
            String username = row.optString("username", "").toLowerCase(Locale.ROOT);
            if (username.isBlank()) continue;
            long reviewedAt = parseInstant(row.optString("reviewed_at")).toEpochMilli();
            if (reviewedAt <= 0) continue;

            String module = row.optString("module", "main");

            if (row.optBoolean("protected", false)) protectedUsers.add(username);

            if ("pending".equals(module)) {
                JSONObject old = pendingReviewed.optJSONObject(username);
                if (old == null || reviewedAt >= old.optLong("reviewedAt", 0)) {
                    pendingReviewed.put(username, new JSONObject()
                            .put("reviewedAt", reviewedAt)
                            .put("decision", row.optString("decision", ""))
                            .put("label", "Sync · " + row.optString("reviewed_device", "remote")));
                }
                continue;
            }

            JSONObject context = row.optJSONObject("context");
            JSONObject originalMeta = context == null ? null : context.optJSONObject("meta");
            JSONObject rowContext = originalMeta != null ? originalMeta
                    : (context == null ? null : context.optJSONObject("row"));
            JSONObject old = reviewedMeta.optJSONObject(username);
            if (old != null && old.optLong("reviewedAt", 0) >= reviewedAt) continue;

            String mode = ("followers".equals(module) || "mutual".equals(module)) ? "followers" : "following";
            JSONObject meta = new JSONObject()
                    .put("mode", mode)
                    .put("reviewedAt", reviewedAt)
                    .put("reviewReason", row.optString("decision", ""))
                    .put("reviewSource", "sync:" + row.optString("reviewed_device", "remote"));

            if (rowContext != null) {
                String relation = rowContext.optString("relation", "");
                if ("not_follow".equals(relation)) relation = "No me sigue";
                else if ("follower_only".equals(relation)) relation = "No lo sigo";
                else if ("mutual".equals(relation)) {
                    relation = "following".equals(mode) ? "Me sigue" : "Yo lo sigo";
                }
                meta.put("relation", relation);
                meta.put("relationGood", rowContext.optBoolean("relationGood", false));
                meta.put("followsBack", rowContext.optBoolean("followsBack", false));
                meta.put("isFollower", rowContext.optBoolean("isFollower", false));
                meta.put("iFollow", "following".equals(mode) || rowContext.optBoolean("iFollow", false));
                meta.put("dateMain", rowContext.optLong("dateMain", 0));
            }
            reviewedMeta.put(username, meta);
            done.add(username);
        }

        JSONArray doneArray = new JSONArray();
        for (String username : done) doneArray.put(username);
        JSONArray protectedArray = new JSONArray();
        for (String username : protectedUsers) protectedArray.put(username);
        state.put("done", doneArray);
        state.put("protected", protectedArray);
        state.put("reviewedMeta", reviewedMeta);
        state.put("pendingReviewedMeta", pendingReviewed);
    }

    private boolean loadWorkspaceCache() {
        try {
            SharedPreferences cache = getSharedPreferences(CACHE_PREFS, MODE_PRIVATE);
            if (!api.hasSession() || api.needsInstagramProfileSelection()) return false;
            String suffix = cacheSuffix();
            String following = cache.getString("following_" + suffix, "");
            String followers = cache.getString("followers_" + suffix, "");
            String pending = cache.getString("pending_" + suffix, "");
            String state = cache.getString("state_" + suffix, "");

            // Review/protection evidence is independent from list-cache completeness.
            // A partial cache-cleanup may remove only Following/Followers while leaving
            // a valid workspace_state ledger. Restore that ledger before deciding whether
            // the relationship lists are complete enough to render a full cache hit.
            JSONObject restoredState = state.isBlank() ? new JSONObject() : new JSONObject(state);
            boolean restoredReviews = cache.getBoolean("review_state_available_" + suffix, false);
            syncedWorkspaceState = restoredState;
            syncedReviewStateAvailable = restoredReviews;

            if (following.isBlank() || followers.isBlank()) return false;
            JSONArray restoredFollowing = new JSONArray(following);
            JSONArray restoredFollowers = new JSONArray(followers);
            JSONArray restoredPending = pending.isBlank() ? new JSONArray() : new JSONArray(pending);
            boolean restoredPresent = cache.getBoolean("pending_present_" + suffix, !pending.isBlank());
            long restoredCapturedAt = cache.getLong("pending_captured_at_" + suffix, 0L);
            // Commit list fields together only after both lists and Pending are parsed.
            syncedFollowing = restoredFollowing;
            syncedFollowers = restoredFollowers;
            syncedPending = restoredPending;
            pendingSnapshotPresent = restoredPresent;
            pendingSnapshotCapturedAt = restoredCapturedAt;
            pendingSnapshotCached = true;
            return true;
        } catch (Exception ignored) {
            return false;
        }
    }

    private void saveWorkspaceCache() {
        try {
            if (!api.hasSession() || api.needsInstagramProfileSelection()) return;
            String suffix = cacheSuffix();
            getSharedPreferences(CACHE_PREFS, MODE_PRIVATE).edit()
                    .putString("following_" + suffix, syncedFollowing.toString())
                    .putString("followers_" + suffix, syncedFollowers.toString())
                    .putString("pending_" + suffix, syncedPending.toString())
                    .putBoolean("pending_present_" + suffix, pendingSnapshotPresent)
                    .putLong("pending_captured_at_" + suffix, pendingSnapshotCapturedAt)
                    .putString("state_" + suffix, syncedWorkspaceState.toString())
                    .putBoolean("review_state_available_" + suffix, syncedReviewStateAvailable)
                    .putLong("updated_" + suffix, System.currentTimeMillis())
                    .apply();
        } catch (Exception ignored) {}
    }

    private void clearWorkspaceCache() {
        clearWorkspaceCacheForProfile(api.getInstagramProfile());
    }

    private void clearWorkspaceCacheForProfile(String profileKey) {
        SharedPreferences cache = getSharedPreferences(CACHE_PREFS, MODE_PRIVATE);
        if (api.getEmail().isBlank()) return;
        String suffix = NativeAccountScope.storageWorkspaceKey(api.getEmail(), profileKey);
        cache.edit()
                .remove("following_" + suffix)
                .remove("followers_" + suffix)
                .remove("pending_" + suffix)
                .remove("pending_present_" + suffix)
                .remove("pending_captured_at_" + suffix)
                .remove("state_" + suffix)
                .remove("review_state_available_" + suffix)
                .remove("updated_" + suffix)
                .apply();
    }

    private String cacheSuffix() {
        return NativeAccountScope.storageWorkspaceKey(api.getEmail(), api.getInstagramProfile());
    }

    private int countPendingUnresolved(Map<String, JSONObject> pendingRows,
                                       JSONObject pendingReviewed, JSONObject pendingSnooze) {
        int unresolved = 0;
        long now = System.currentTimeMillis();
        // A legacy cloud snapshot may contain repeated usernames. Never count
        // one relationship twice or reopen it twice during Pending Focus.
        for (String username : pendingRows.keySet()) {
            JSONObject meta = pendingReviewed == null ? null : pendingReviewed.optJSONObject(username);
            long snoozeUntil = pendingSnooze == null ? 0 : pendingSnooze.optLong(username, 0);
            boolean resolved = meta != null && meta.optLong("reviewedAt", 0) > 0;
            if (!resolved && snoozeUntil <= now) unresolved++;
        }
        return unresolved;
    }

    private void renderMobileWorkspace() {
        if (workspaceAdapter == null) return;

        Map<String, JSONObject> followingMapNative = jsonArrayByUsername(syncedFollowing);
        Map<String, JSONObject> followersMapNative = jsonArrayByUsername(syncedFollowers);
        Map<String, JSONObject> pendingMapNative = jsonArrayByUsername(syncedPending);
        Set<String> done = jsonStringSet(syncedWorkspaceState.optJSONArray("done"));
        Set<String> protectedUsers = jsonStringSet(syncedWorkspaceState.optJSONArray("protected"));
        JSONObject snooze = syncedWorkspaceState.optJSONObject("snooze");
        JSONObject reviewedMeta = syncedWorkspaceState.optJSONObject("reviewedMeta");
        JSONObject pendingReviewed = syncedWorkspaceState.optJSONObject("pendingReviewedMeta");
        JSONObject pendingSnooze = syncedWorkspaceState.optJSONObject("pendingSnooze");

        int mutuals = countMutuals(followingMapNative, followersMapNative);
        int unresolvedReview = 0;
        for (Map.Entry<String, JSONObject> entry : followingMapNative.entrySet()) {
            if (followersMapNative.containsKey(entry.getKey())) continue;
            if (!isNativeFollowingResolved(entry.getKey(), entry.getValue(), done, protectedUsers, snooze, reviewedMeta)) {
                unresolvedReview++;
            }
        }
        int unresolvedPending = countPendingUnresolved(pendingMapNative, pendingReviewed, pendingSnooze);

        boolean home = "home".equals(workspaceSection);
        homeKpis.setVisibility(home ? View.VISIBLE : View.GONE);
        reviewTabsScroll.setVisibility(home ? View.GONE : View.VISIBLE);
        sectionKpis.setVisibility(home ? View.GONE : View.VISIBLE);
        workspaceSearchLayout.setVisibility(home ? View.GONE : View.VISIBLE);
        mobileWorkspaceTitle.setText(home ? "Home" : "Review");

        homeReviewCount.setText(syncedReviewStateAvailable ? String.valueOf(unresolvedReview) : "—");
        homeReviewLabel.setText(syncedReviewStateAvailable ? "REVIEW PENDING" : "REVIEW STATE");
        homeMutualCount.setText(String.valueOf(mutuals));
        homeFollowerCount.setText(String.valueOf(followersMapNative.size()));
        homePendingCount.setText(pendingSnapshotPresent ? String.valueOf(unresolvedPending) : "—");
        if (homePendingLabel != null)
            homePendingLabel.setText(!pendingSnapshotPresent ? "NO REQUEST DATA" :
                    pendingSnapshotCached ? "CACHED REQUESTS" : "SAVED REQUESTS");

        List<WorkspaceProfileAdapter.Row> rows = new ArrayList<>();
        int main = 0;
        int total = 0;

        if (home) {
            for (Map.Entry<String, JSONObject> entry : followingMapNative.entrySet()) {
                String username = entry.getKey();
                if (followersMapNative.containsKey(username)) continue;
                if (!isNativeFollowingResolved(username, entry.getValue(), done, protectedUsers, snooze, reviewedMeta)) {
                    if (rows.size() < 30) rows.add(new WorkspaceProfileAdapter.Row(
                            username, nativeDateDetail(entry.getValue(), "Needs review"), "REVIEW"));
                }
            }
            workspaceSectionTitle.setText(syncedReviewStateAvailable ? "Continue review" : "Restore review history");
            workspaceSectionSubtitle.setText(!syncedReviewStateAvailable
                    ? "Your relationship lists are synced, but Desktop has not published its review history yet. Sync Desktop v120.35 once to restore the real pending count."
                    : (unresolvedReview == 0
                        ? "Your main cleanup queue is clear."
                        : unresolvedReview + " profiles still need a decision. Tap one to open Instagram."));
        } else if ("review".equals(workspaceSection)) {
            int rawNotBack = 0;
            for (Map.Entry<String, JSONObject> entry : followingMapNative.entrySet()) {
                String username = entry.getKey();
                if (followersMapNative.containsKey(username)) continue;
                rawNotBack++;
                if (!isNativeFollowingResolved(username, entry.getValue(), done, protectedUsers, snooze, reviewedMeta)) {
                    rows.add(new WorkspaceProfileAdapter.Row(
                            username, nativeDateDetail(entry.getValue(), "You follow"), "NOT BACK"));
                }
            }
            main = syncedReviewStateAvailable ? unresolvedReview : rawNotBack;
            total = rawNotBack;
            workspaceSectionTitle.setText("Not following back");
            workspaceSectionSubtitle.setText(syncedReviewStateAvailable
                    ? "Only unresolved accounts. Reviewed, protected and snoozed profiles stay out of this queue."
                    : "Review history has not been restored yet. These are raw relationship matches, not confirmed pending reviews.");
            kpiMainLabel.setText(syncedReviewStateAvailable ? "PENDING" : "RAW MATCHES");
            kpiSecondaryLabel.setText("RAW TOTAL");
        } else if ("mutuals".equals(workspaceSection)) {
            for (Map.Entry<String, JSONObject> entry : followingMapNative.entrySet()) {
                if (!followersMapNative.containsKey(entry.getKey())) continue;
                rows.add(new WorkspaceProfileAdapter.Row(
                        entry.getKey(), nativeDateDetail(entry.getValue(), "You follow each other"), "MUTUAL"));
            }
            main = rows.size();
            total = followingMapNative.size();
            workspaceSectionTitle.setText("Mutuals");
            workspaceSectionSubtitle.setText("People who follow you and you follow back.");
            kpiMainLabel.setText("MUTUALS");
            kpiSecondaryLabel.setText("FOLLOWING");
        } else if ("followers".equals(workspaceSection)) {
            for (Map.Entry<String, JSONObject> entry : followersMapNative.entrySet()) {
                boolean mutual = followingMapNative.containsKey(entry.getKey());
                rows.add(new WorkspaceProfileAdapter.Row(
                        entry.getKey(),
                        nativeDateDetail(entry.getValue(), mutual ? "You follow back" : "Follower only"),
                        mutual ? "MUTUAL" : "FOLLOWER"));
            }
            main = rows.size();
            total = Math.max(0, followersMapNative.size() - mutuals);
            workspaceSectionTitle.setText("Followers");
            workspaceSectionSubtitle.setText("Your synchronized followers list.");
            kpiMainLabel.setText("FOLLOWERS");
            kpiSecondaryLabel.setText("FOLLOWER ONLY");
        } else {
            long now = System.currentTimeMillis();
            for (Map.Entry<String, JSONObject> entry : pendingMapNative.entrySet()) {
                String username = entry.getKey();
                JSONObject p = entry.getValue();
                JSONObject meta = pendingReviewed == null ? null : pendingReviewed.optJSONObject(username);
                long snoozeUntil = pendingSnooze == null ? 0 : pendingSnooze.optLong(username, 0);
                boolean resolved = meta != null && meta.optLong("reviewedAt", 0) > 0;
                if (!resolved && snoozeUntil <= now) {
                    rows.add(new WorkspaceProfileAdapter.Row(
                            username, nativeDateDetail(p, "Request sent"), "PENDING"));
                }
            }
            main = unresolvedPending;
            total = pendingMapNative.size();
            workspaceSectionTitle.setText("Requests");
            workspaceSectionSubtitle.setText(pendingSourceExplanation());
            kpiMainLabel.setText("SAVED PENDING");
            kpiSecondaryLabel.setText("IMPORTED");
        }

        if (!home) {
            if ("pending".equals(workspaceSection) && !pendingSnapshotPresent) {
                // Missing Pending snapshot != verified zero Pending requests.
                kpiMain.setText("—");
                kpiSecondary.setText("—");
            } else {
                kpiMain.setText(String.valueOf(main));
                kpiSecondary.setText(String.valueOf(total));
            }
        }
        mobileWorkspaceSubtitle.setText(syncedFollowing.length() + " following · " +
                syncedFollowers.length() + " followers · " +
                (pendingSnapshotPresent ? pendingMapNative.size() + " saved requests" : "no Pending import") +
                (pendingSnapshotCached ? " · phone cache" : " · cloud snapshot"));
        workspaceAdapter.submit(rows);
    }

    private String pendingSourceExplanation() {
        if (!pendingSnapshotPresent)
            return "No Pending export was synchronized for this Instagram profile. This does not mean zero requests.";
        String origin = pendingSnapshotCached ? "Phone cache" : "Cloud snapshot";
        String date = pendingSnapshotCapturedAt > 0
                ? " · imported " + DateFormat.getMediumDateFormat(this)
                        .format(new Date(pendingSnapshotCapturedAt))
                : " · import date unknown";
        return origin + date + ". Saved sent-request records needing review, NOT a live Instagram count.";
    }

    private boolean isNativeFollowingResolved(String username, JSONObject source,
                                              Set<String> done, Set<String> protectedUsers,
                                              JSONObject snooze, JSONObject reviewedMeta) {
        if (protectedUsers.contains(username)) return true;
        if (snooze != null && snooze.optLong(username, 0) > System.currentTimeMillis()) return true;
        if (!done.contains(username) || reviewedMeta == null) return false;

        JSONObject meta = reviewedMeta.optJSONObject(username);
        if (meta == null) return false;
        if (!"following".equals(meta.optString("mode"))) return false;
        if (meta.optBoolean("relationGood", true)) return false;
        if (meta.optBoolean("followsBack", true)) return false;
        if (meta.optBoolean("isFollower", true)) return false;

        long reviewedAt = meta.optLong("reviewedAt", 0);
        long dateMain = source == null ? 0 : source.optLong("timestamp", 0);
        return reviewedAt > 0 && (dateMain <= 0 || dateMain * 1000L <= reviewedAt);
    }

    private Map<String, JSONObject> jsonArrayByUsername(JSONArray array) {
        LinkedHashMap<String, JSONObject> out = new LinkedHashMap<>();
        if (array == null) return out;
        for (int i = 0; i < array.length(); i++) {
            JSONObject row = array.optJSONObject(i);
            if (row == null) continue;
            String username = row.optString("username", "").toLowerCase(Locale.ROOT);
            if (!username.isBlank()) out.put(username, row);
        }
        return out;
    }

    private Set<String> jsonStringSet(JSONArray array) {
        Set<String> out = new HashSet<>();
        if (array == null) return out;
        for (int i = 0; i < array.length(); i++) {
            String value = array.optString(i, "").toLowerCase(Locale.ROOT);
            if (!value.isBlank()) out.add(value);
        }
        return out;
    }

    private int countMutuals(Map<String, JSONObject> following, Map<String, JSONObject> followers) {
        int count = 0;
        for (String username : following.keySet()) if (followers.containsKey(username)) count++;
        return count;
    }

    private String nativeDateDetail(JSONObject row, String prefix) {
        long ts = row == null ? 0 : row.optLong("timestamp", 0);
        if (ts <= 0) return prefix;
        try {
            Date date = new Date(ts * 1000L);
            return prefix + " · " + DateFormat.getMediumDateFormat(this).format(date);
        } catch (Exception ignored) {
            return prefix;
        }
    }

    private void showWorkspaceScreen() {
        showWorkspaceScreen("", "FULL WORKSPACE");
    }

    private void showWorkspaceAccountScreen() {
        showNativeAccountScreen();
    }

    // One Supabase login may own many separate Instagram datasets.
    private static String instagramUsername(JSONObject row) {
        if (row == null || row.isNull("username")) return "";
        return row.optString("username", "").trim();
    }

    private static JSONObject profileForKey(JSONArray rows, String key) {
        for (int i = 0; i < rows.length(); i++) {
            JSONObject row = rows.optJSONObject(i);
            if (row != null && key.equals(row.optString("account_key", ""))) return row;
        }
        return null;
    }

    private static String instagramProfileName(JSONObject row) {
        String key = row.optString("account_key", "legacy");
        String username = instagramUsername(row);
        if (!username.isBlank()) return "@" + username;
        return "legacy".equals(key)
                ? "Datos anteriores (sin asignar)"
                : row.optString("label", "Profile without @username");
    }

    // Translate only historical generated labels when presenting them; registry and
    // preference values remain unchanged, including owner-supplied labels.
    static String displayInstagramLabel(String label) {
        if ("Datos anteriores".equals(label)) return "Legacy data";
        if ("Datos anteriores (sin asignar)".equals(label)) return "Legacy data (unassigned)";
        if ("Sin asignar".equals(label)) return "Unassigned";
        return label;
    }

    private static String instagramProfileMetrics(JSONObject row) {
        if (row == null) return "No synced statistics available";
        String detail = "Following " + String.format(Locale.ROOT, "%,d", row.optLong("following_count", 0))
                + " · Followers " + String.format(Locale.ROOT, "%,d", row.optLong("followers_count", 0))
                + " · Pending " + String.format(Locale.ROOT, "%,d", row.optLong("pending_count", 0))
                + " · Reviews " + String.format(Locale.ROOT, "%,d", row.optLong("review_count", 0));
        String stamp = row.optString("last_sync_at", "");
        if (!stamp.isBlank() && !"null".equals(stamp))
            detail += "\nLatest snapshot: " + stamp.substring(0, Math.min(10, stamp.length()));
        return detail;
    }

    private void showInstagramProfileManager() {
        if (!api.hasSession()) {
            Snackbar.make(content, "Sign in to your IG Cleaner account first.", Snackbar.LENGTH_LONG).show();
            return;
        }
        final NativeAccountScope selectionScope = captureNativeAccountScope();
        runAsync(() -> {
            requireNativeScope(selectionScope);
            JSONArray rows = api.getUnscoped(
                    "instagram_accounts?select=account_key,username,label&order=created_at.asc");
            requireNativeScope(selectionScope);
            JSONArray slots = new JSONArray();
            JSONObject legacy = null;
            for (int i = 0; i < rows.length(); i++) {
                JSONObject item = rows.optJSONObject(i);
                if (item == null) continue;
                if ("legacy".equals(item.optString("account_key", ""))) legacy = item;
                else slots.put(item);
            }
            if (legacy == null) {
                api.upsert("instagram_accounts", "user_id,account_key",
                        new JSONArray().put(new JSONObject()
                                .put("account_key", "legacy")
                                .put("label", "Datos anteriores")));
                legacy = new JSONObject().put("account_key", "legacy")
                        .put("label", "Datos anteriores");
            }
            JSONArray all = new JSONArray().put(legacy);
            for (int i = 0; i < slots.length(); i++) all.put(slots.get(i));
            requireNativeScope(selectionScope);
            JSONArray summaries = api.getInstagramProfileSummaries();
            requireNativeScope(selectionScope);
            String[] labels = new String[all.length()];
            for (int i = 0; i < all.length(); i++) {
                JSONObject row = all.optJSONObject(i);
                String key = row.optString("account_key", "legacy");
                labels[i] = displayInstagramLabel(instagramProfileName(row))
                        + (!api.needsInstagramProfileSelection() && key.equals(api.getInstagramProfile()) ? "  ✓" : "")
                        + "\n" + instagramProfileMetrics(profileForKey(summaries, key));
            }
            mainHandler.post(() -> {
                if (!isCurrentNativeScope(selectionScope)) return;
                new MaterialAlertDialogBuilder(this)
                    .setTitle("Select Instagram profile")
                    // setMessage + setItems hides list rows in Material AlertDialog.
                    .setItems(labels, (dialog, which) -> {
                        if (!isCurrentNativeScope(selectionScope)) return;
                        JSONObject selected = all.optJSONObject(which);
                        if (selected == null) return;
                        String key = selected.optString("account_key", "legacy");
                        changeInstagramProfile(key, instagramProfileName(selected));
                    })
                    .setPositiveButton("Add Instagram profile", (dialog, which) -> {
                        if (isCurrentNativeScope(selectionScope)) addInstagramProfile();
                    })
                    .setNeutralButton("Assign legacy data", (dialog, which) -> {
                        if (isCurrentNativeScope(selectionScope)) labelLegacyInstagramProfile();
                    })
                    .setNegativeButton("Cancel", null)
                    .show();
            });
        }, true);
    }

    private void addInstagramProfile() {
        TextInputEditText field = new TextInputEditText(this);
        field.setHint("@username");
        field.setSingleLine(true);
        field.setPadding(dp(18), dp(12), dp(18), dp(12));
        new MaterialAlertDialogBuilder(this)
                .setTitle("Add Instagram profile")
                .setMessage("Choose whether this Instagram account belongs to your legacy data or needs a completely new workspace.")
                .setView(field)
                .setNegativeButton("Cancel", null)
                .setPositiveButton("Continue", (dialog, which) -> {
                    String username = rawTextOf(field).trim().replaceFirst("^@", "").toLowerCase(Locale.ROOT);
                    if (!username.matches("[a-z0-9._]{1,30}")) {
                        Snackbar.make(content, "Invalid Instagram @username.", Snackbar.LENGTH_LONG).show();
                        return;
                    }
                    runAsync(() -> {
                        JSONArray registry = api.getUnscoped(
                                "instagram_accounts?select=account_key,username,label");
                        JSONObject existing = null;
                        JSONObject legacy = profileForKey(registry, "legacy");
                        for (int i = 0; i < registry.length(); i++) {
                            JSONObject row = registry.optJSONObject(i);
                            if (row != null && username.equals(instagramUsername(row))) existing = row;
                        }
                        JSONObject matched = existing;
                        boolean legacyUnassigned = legacy == null || instagramUsername(legacy).isBlank();
                        mainHandler.post(() -> {
                            if (matched != null && "legacy".equals(matched.optString("account_key"))) {
                                new MaterialAlertDialogBuilder(this).setTitle("Instagram already registered")
                                        .setMessage("@" + username + " is already assigned to legacy data.")
                                        .setPositiveButton("Open legacy data",
                                                (d, w) -> changeInstagramProfile("legacy", "@" + username))
                                        .setNegativeButton("Cancel", null).show();
                            } else if (legacyUnassigned) {
                                String[] choices = matched == null ? new String[]{
                                    "Use legacy data (keep lists and reviews)",
                                    "Create a NEW empty profile"
                                } : new String[]{
                                    "Assign @" + username + " to legacy data (without deleting the existing profile)",
                                    "Open the existing new profile"
                                };
                                new MaterialAlertDialogBuilder(this)
                                        .setTitle("Which data belongs to @" + username + "?")
                                        .setItems(choices, (d, w) -> {
                                            if (w == 0) setInstagramUsernameWithConfirmation("legacy", username, true);
                                            else if (matched != null)
                                                changeInstagramProfile(matched.optString("account_key"),
                                                        "@" + username);
                                            else createNamedInstagramProfile(username);
                                        }).setNegativeButton("Cancel", null).show();
                            } else if (matched != null) {
                                new MaterialAlertDialogBuilder(this).setTitle("Already exists: @" + username)
                                        .setMessage("This Instagram already has a profile. No duplicate was created.")
                                        .setPositiveButton("Open",
                                                (d, w) -> changeInstagramProfile(
                                                        matched.optString("account_key"), "@" + username))
                                        .setNegativeButton("Cancel", null).show();
                            } else createNamedInstagramProfile(username);
                        });
                    }, true);
                }).show();
    }

    private void createNamedInstagramProfile(String handle) {
        runAsync(() -> {
            String key = "ig_" + UUID.randomUUID().toString().replace("-", "");
            api.upsert("instagram_accounts", "user_id,account_key",
                    new JSONArray().put(new JSONObject()
                            .put("account_key", key)
                            .put("username", handle)
                            .put("label", "@" + handle)));
            mainHandler.post(() -> changeInstagramProfile(key, "@" + handle));
        }, true);
    }

    private void labelLegacyInstagramProfile() {
        editInstagramUsername("legacy");
    }

    private void editSelectedInstagramUsername() {
        editInstagramUsername(api.getInstagramProfile());
    }

    private void editInstagramUsername(String key) {
        TextInputEditText field = new TextInputEditText(this);
        field.setHint("@current_username");
        field.setSingleLine(true);
        field.setPadding(dp(18), dp(12), dp(18), dp(12));
        new MaterialAlertDialogBuilder(this)
                .setTitle("Edit Instagram")
                .setMessage("Only change the @username; lists, reviews and batches stay in the same profile.")
                .setView(field)
                .setNegativeButton("Cancel", null)
                .setPositiveButton("Save", (dialog, which) -> {
                    String username = rawTextOf(field).trim().replaceFirst("^@", "").toLowerCase(Locale.ROOT);
                    if (!username.matches("[a-z0-9._]{1,30}")) {
                        Snackbar.make(content, "Invalid username.", Snackbar.LENGTH_LONG).show();
                        return;
                    }
                    setInstagramUsernameWithConfirmation(key, username, true);
                }).show();
    }

    private void setInstagramUsernameWithConfirmation(String key, String username, boolean allowTransfer) {
        runAsync(() -> {
            JSONArray rows = api.getUnscoped(
                    "instagram_accounts?select=account_key,username,label");
            JSONObject target = profileForKey(rows, key);
            if (target == null) throw new IllegalStateException("Profile not found. Refresh the list.");
            String expected = instagramUsername(target);
            JSONObject conflict = null;
            for (int i = 0; i < rows.length(); i++) {
                JSONObject row = rows.optJSONObject(i);
                if (row != null && username.equals(instagramUsername(row))
                        && !key.equals(row.optString("account_key", ""))) conflict = row;
            }
            JSONObject collision = conflict;
            if (collision != null && (!"legacy".equals(key) || !allowTransfer))
                throw new IllegalStateException("@" + username + " already belongs to another profile. Nothing was changed.");
            if (collision != null) {
                String otherKey = collision.optString("account_key");
                mainHandler.post(() -> new MaterialAlertDialogBuilder(this)
                        .setTitle("Recover @" + username + " in legacy data")
                        .setMessage("The @username belongs to another profile. You can assign it to legacy data without deleting or mixing lists. The previous profile stays accessible as 'Unassigned' with its independent history.\n\nReassign only the username?")
                        .setNegativeButton("Cancel", null)
                        .setPositiveButton("Reassign @username", (dialog, which) ->
                                persistInstagramUsername(key, username, expected, otherKey))
                        .show());
            } else persistInstagramUsername(key, username, expected, null);
        }, true);
    }

    private void persistInstagramUsername(String key, String username, String expected, String transferFrom) {
        runAsync(() -> {
            api.setInstagramUsername(key, username, expected, transferFrom);
            mainHandler.post(() -> {
                setGlobalStatus("INSTAGRAM • @" + username + " · history unchanged");
                if (!key.equals(api.getInstagramProfile()) && "legacy".equals(key)) {
                    // Switching source workspaces must clear all native in-memory lists,
                    // not only update the cached label from a different Instagram.
                    changeInstagramProfile("legacy", "@" + username);
                } else {
                    if (key.equals(api.getInstagramProfile()))
                        api.setInstagramProfile(key, "@" + username);
                    if ("account_native".equals(currentScreen)) showNativeAccountScreen();
                }
                Snackbar.make(content, "@" + username + " assigned without deleting data.", Snackbar.LENGTH_LONG).show();
            });
        }, true);
    }

    private NativeAccountScope captureNativeAccountScope() {
        return new NativeAccountScope(api.getEmail(), api.getInstagramProfile(), nativeAccountEpoch.get());
    }

    private boolean isCurrentNativeScope(NativeAccountScope scope) {
        return scope.matches(api.hasSession(), api.getEmail(), api.getInstagramProfile(), nativeAccountEpoch.get());
    }

    private void requireNativeScope(NativeAccountScope scope) {
        if (!isCurrentNativeScope(scope))
            throw new IllegalStateException("Account or profile changed. Start the operation again.");
    }

    private JSONArray fetchInstagramProfileCloudRows(String table, String key, NativeAccountScope scope) throws Exception {
        JSONArray out = new JSONArray();
        String scoped = "legacy".equals(key) ? table : "instagram_" + table;
        String accountFilter = "legacy".equals(key) ? "" : "&account_key=eq." + key;
        for (int offset = 0; ; offset += 1000) {
            requireNativeScope(scope);
            JSONArray rows = api.getUnscoped(scoped + "?select=*" + accountFilter
                    + "&limit=1000&offset=" + offset);
            for (int i = 0; i < rows.length(); i++) out.put(rows.get(i));
            if (rows.length() < 1000) break;
        }
        return out;
    }

    private void exportSelectedInstagramProfileBackup(String key, String label, Runnable onSaved) {
        exportSelectedInstagramProfileBackup(key, label, onSaved, captureNativeAccountScope());
    }

    private void exportSelectedInstagramProfileBackup(String key, String label, Runnable onSaved, NativeAccountScope scope) {
        if (!isCurrentNativeScope(scope) || !scope.profile.equals(key)) {
            Snackbar.make(content, "Account or profile changed. Start the backup again.", Snackbar.LENGTH_LONG).show();
            return;
        }
        setGlobalStatus("EXPORTING • backup of " + displayInstagramLabel(label));
        runAsync(() -> {
            requireNativeScope(scope);
            JSONArray accountRows = api.getUnscoped(
                    "instagram_accounts?select=*&account_key=eq." + key);
            if (accountRows.length() != 1) throw new IllegalStateException("Profile not found; nothing was exported.");
            JSONObject tables = new JSONObject();
            JSONObject counts = new JSONObject();
            for (String table : new String[]{
                    "list_snapshots", "profile_state", "audit_events",
                    "focus_batches", "focus_batch_items", "workspace_state"}) {
                JSONArray rows = fetchInstagramProfileCloudRows(table, key, scope);
                tables.put(table, rows);
                counts.put(table, rows.length());
            }
            JSONObject payload = new JSONObject()
                    .put("schema", "ig-cleaner-instagram-profile-cloud-export-v1")
                    .put("exportedAt", Instant.now().toString())
                    .put("owner", scope.owner)
                    .put("account_key", key)
                    .put("account", accountRows.getJSONObject(0))
                    .put("counts", counts).put("tables", tables)
                    .put("note", "Only synced cloud data is included. Unsynced local data and the original ZIP require a separate backup.");
            requireNativeScope(scope);
            String saved = saveBytesToDownloads(
                    "IG-Cleaner-Instagram-" + key + "-" + System.currentTimeMillis() + ".json",
                    "application/json",
                    payload.toString(2).getBytes(StandardCharsets.UTF_8));
            mainHandler.post(() -> {
                if (!isCurrentNativeScope(scope)) return;
                setGlobalStatus("BACKUP SAVED • " + saved);
                Snackbar.make(content, "Backup: " + saved, Snackbar.LENGTH_LONG).show();
                if (onSaved != null) onSaved.run();
            });
        }, true);
    }

    private void confirmDeleteInstagramProfile() {
        final NativeAccountScope scope = captureNativeAccountScope();
        final String key = scope.profile;
        if ("legacy".equals(key)) {
            Snackbar.make(content, "Legacy data is protected.", Snackbar.LENGTH_LONG).show();
            return;
        }
        if (!api.hasSession()) {
            Snackbar.make(content, "Sign in before deleting a profile.", Snackbar.LENGTH_LONG).show();
            return;
        }
        runAsync(() -> {
            requireNativeScope(scope);
            JSONArray rows = api.getUnscoped(
                    "instagram_accounts?select=account_key,username,label&account_key=eq." + key);
            if (rows.length() != 1) throw new IllegalStateException("Profile does not exist. Refresh your profiles.");
            JSONObject row = rows.getJSONObject(0);
            String username = instagramUsername(row);
            String label = instagramProfileName(row);
            mainHandler.post(() -> {
                if (!isCurrentNativeScope(scope)) return;
                new MaterialAlertDialogBuilder(this)
                    .setTitle("Back up before deleting " + displayInstagramLabel(label))
                    .setItems(new String[]{
                        "Save synced backup and continue",
                        "Continue without backup (synced history will be lost)"
                    }, (dialog, which) -> {
                        if (!isCurrentNativeScope(scope)) return;
                        if (which == 0) exportSelectedInstagramProfileBackup(key, label,
                                () -> showFinalInstagramDeleteConfirmation(key, username, label, scope), scope);
                        else showFinalInstagramDeleteConfirmation(key, username, label, scope);
                    })
                    .setNegativeButton("Cancel", null).show();
            });
        }, true);
    }

    private void showFinalInstagramDeleteConfirmation(String key, String username, String label, NativeAccountScope scope) {
        if (!isCurrentNativeScope(scope) || !scope.profile.equals(key)) return;
        String required = username.isBlank()
                ? "DELETE " + key.substring(Math.max(0, key.length() - 6))
                : "@" + username;
        TextInputEditText typed = new TextInputEditText(this);
        typed.setHint(required);
        typed.setSingleLine(true);
        typed.setPadding(dp(18), dp(12), dp(18), dp(12));
        new MaterialAlertDialogBuilder(this)
                .setTitle("Permanently delete " + displayInstagramLabel(label))
                .setMessage("Deletes synced lists, reviews, Focus batches and history ONLY for this profile. Legacy data and other accounts remain unchanged.\\n\\nType exactly " + required + " to confirm.")
                .setView(typed)
                .setNegativeButton("Cancel", null)
                .setPositiveButton("Delete profile", (dialog, which) -> {
                    if (!required.equals(rawTextOf(typed).trim())) {
                        Snackbar.make(content, "Confirmation did not match. Nothing was deleted.", Snackbar.LENGTH_LONG).show();
                        return;
                    }
                    runAsync(() -> {
                        requireNativeScope(scope);
                        api.deleteInstagramProfile(key, username);
                        clearWorkspaceCacheForProfile(key);
                        // A confirmed profile deletion changes active scope.
                        // Commit it on UI before any subsequent IO job can run.
                        postAccountTransitionAndWait(() -> {
                            applyInstagramProfileChange("legacy", "Datos anteriores");
                            Snackbar.make(content, displayInstagramLabel(label) + " deleted. Legacy data is intact.",
                                    Snackbar.LENGTH_LONG).show();
                        });
                    }, true);
                }).show();
    }

    private void changeInstagramProfile(String key, String label) {
        // The switch is not complete until the UI thread actually applies it.
        // A plain mainHandler.post() lets the next queued IO task start under A
        // before the UI callback switches to B (or back to A).
        final NativeAccountScope requestedScope = captureNativeAccountScope();
        io.execute(() -> {
            try {
                requireNativeScope(requestedScope);
                postAccountTransitionAndWait(() -> {
                    requireNativeScope(requestedScope);
                    applyInstagramProfileChange(key, label);
                });
            } catch (Exception error) {
                mainHandler.post(() -> setGlobalStatus("INSTAGRAM • switch failed safely"));
            }
        });
    }

    private void postAccountTransitionAndWait(Runnable transition) throws Exception {
        // All native Focus, sync and session changes use the same IO lane.
        // Wait only on the worker thread; the UI thread must remain responsive.
        CountDownLatch applied = new CountDownLatch(1);
        AtomicReference<RuntimeException> failure = new AtomicReference<>();
        if (!mainHandler.post(() -> {
            try { transition.run(); }
            catch (RuntimeException error) { failure.set(error); }
            finally { applied.countDown(); }
        })) throw new IllegalStateException("Account transition UI is unavailable");
        applied.await();
        if (failure.get() != null) throw failure.get();
    }

    private void applyInstagramProfileChange(String key, String label) {
        if (key.equals(api.getInstagramProfile()) && !api.needsInstagramProfileSelection()) {
            api.setInstagramProfile(key, label);
            setGlobalStatus("INSTAGRAM • " + displayInstagramLabel(label));
            if ("account_native".equals(currentScreen)) showNativeAccountScreen();
            return;
        }
        nativeAccountEpoch.incrementAndGet();
        ++workspaceSyncGeneration; // Cancel any in-flight result from the previous profile.
        api.setInstagramProfile(key, label);
        // Never display another Instagram profile's in-memory or cached rows.
        currentBatch = null;
        currentItems = new JSONArray();
        itemByUsername.clear();
        opened.clear();
        remotelyReviewed.clear();
        syncedFollowing = new JSONArray();
        syncedFollowers = new JSONArray();
        syncedPending = new JSONArray();
        pendingSnapshotPresent = false;
        pendingSnapshotCached = false;
        pendingSnapshotCapturedAt = 0L;
        syncedWorkspaceState = new JSONObject();
        syncedReviewStateAvailable = false;
        setGlobalStatus("INSTAGRAM • " + displayInstagramLabel(label) + " · loading independent data");
        if (bottomNav.getSelectedItemId() != R.id.navHome)
            bottomNav.setSelectedItemId(R.id.navHome);
        else showMobileWorkspaceScreen("home");
    }

    private void showNativeAccountScreen() {
        disposeWorkspaceWebView();
        currentScreen = "account_native";
        setBrandContext("PROFILE");

        View view = LayoutInflater.from(this).inflate(R.layout.screen_account, content, false);
        content.removeAllViews();
        content.addView(view);

        LinearLayout authGroup = view.findViewById(R.id.authGroup);
        LinearLayout otpGroup = view.findViewById(R.id.otpGroup);
        MaterialCardView connectedCard = view.findViewById(R.id.connectedCard);
        TextInputEditText emailInput = view.findViewById(R.id.emailInput);
        TextInputEditText passwordInput = view.findViewById(R.id.passwordInput);
        TextInputEditText codeInput = view.findViewById(R.id.codeInput);
        TextInputEditText newPasswordInput = view.findViewById(R.id.newPasswordInput);
        MaterialButton passwordSignIn = view.findViewById(R.id.passwordSignIn);
        MaterialButton useCode = view.findViewById(R.id.useCode);
        MaterialButton sendCode = view.findViewById(R.id.sendCode);
        MaterialButton verifyCode = view.findViewById(R.id.verifyCode);
        MaterialButton selectInstagramProfile = view.findViewById(R.id.selectInstagramProfile);
        MaterialButton editInstagramUsername = view.findViewById(R.id.editInstagramUsername);
        MaterialButton backupInstagramProfile = view.findViewById(R.id.backupInstagramProfile);
        MaterialButton deleteInstagramProfile = view.findViewById(R.id.deleteInstagramProfile);
        TextView activeInstagramProfileLabel = view.findViewById(R.id.activeInstagramProfile);
        MaterialButton sync = view.findViewById(R.id.syncNow);
        MaterialButton managePassword = view.findViewById(R.id.managePassword);
        MaterialButton exportCloudData = view.findViewById(R.id.exportCloudData);
        MaterialButton deleteCloudData = view.findViewById(R.id.deleteCloudData);
        MaterialButton savedAccountSignIn = view.findViewById(R.id.savedAccountSignIn);
        MaterialButton switchAccount = view.findViewById(R.id.switchAccount);
        MaterialButton logout = view.findViewById(R.id.logout);
        TextView accountEmail = view.findViewById(R.id.accountEmail);
        TextView label = view.findViewById(R.id.deviceLabel);

        emailInput.setText(api.getEmail());
        boolean connected = api.hasSession();
        authGroup.setVisibility(connected ? View.GONE : View.VISIBLE);
        connectedCard.setVisibility(connected ? View.VISIBLE : View.GONE);
        accountEmail.setText(api.getEmail());
        label.setText(deviceLabel() + " · session remembered on this device");
        String selectedProfile = api.getInstagramProfile();
        boolean selectionRequired = connected && api.needsInstagramProfileSelection();
        activeInstagramProfileLabel.setText(selectionRequired
                ? "Select Instagram profile\nYour saved data is preserved. Confirm the workspace to restore it."
                : displayInstagramLabel(api.getInstagramProfileLabel()) + "\nLoading statistics…");
        if (connected && !selectionRequired) {
            final NativeAccountScope summaryScope = captureNativeAccountScope();
            runAsync(() -> {
                requireNativeScope(summaryScope);
                JSONArray summaries = api.getInstagramProfileSummaries();
                JSONObject activeSummary = profileForKey(summaries, selectedProfile);
                mainHandler.post(() -> {
                    if (!"account_native".equals(currentScreen)
                            || !isCurrentNativeScope(summaryScope)
                            || api.needsInstagramProfileSelection()
                            || !selectedProfile.equals(api.getInstagramProfile())) return;
                    String name = activeSummary == null ? api.getInstagramProfileLabel()
                            : instagramProfileName(activeSummary);
                    api.setInstagramProfile(selectedProfile, name);
                    activeInstagramProfileLabel.setText(displayInstagramLabel(name) + "\n" + instagramProfileMetrics(activeSummary));
                    setBrandContext("PROFILE");
                });
            }, true);
        }
        selectInstagramProfile.setOnClickListener(v -> showInstagramProfileManager());
        editInstagramUsername.setEnabled(connected && !selectionRequired);
        editInstagramUsername.setOnClickListener(v -> editSelectedInstagramUsername());
        backupInstagramProfile.setEnabled(connected && !selectionRequired);
        backupInstagramProfile.setOnClickListener(v -> exportSelectedInstagramProfileBackup(
                api.getInstagramProfile(), api.getInstagramProfileLabel(), null));
        deleteInstagramProfile.setEnabled(connected && !selectionRequired && !"legacy".equals(api.getInstagramProfile()));
        deleteInstagramProfile.setOnClickListener(v -> confirmDeleteInstagramProfile());

        passwordSignIn.setOnClickListener(v -> {
            v.performHapticFeedback(HapticFeedbackConstants.CONFIRM);
            setGlobalStatus("SIGNING IN • password");
            runAsync(() -> {
                nativeAccountEpoch.incrementAndGet();
                api.signInWithPassword(textOf(emailInput), rawTextOf(passwordInput));
                touchDevice();
                mainHandler.post(() -> {
                    setGlobalStatus("CONNECTED • session restored");
                    showNativeAccountScreen();
                    Snackbar.make(content, "Signed in successfully", Snackbar.LENGTH_SHORT).show();
                });
            }, true);
        });

        useCode.setOnClickListener(v -> {
            boolean show = otpGroup.getVisibility() != View.VISIBLE;
            otpGroup.setVisibility(show ? View.VISIBLE : View.GONE);
            useCode.setText(show ? "Hide verification options" : "First time or forgot password?");
        });

        sendCode.setOnClickListener(v -> {
            setGlobalStatus("SENDING CODE • check your email");
            runAsync(() -> {
                api.sendOtp(textOf(emailInput));
                mainHandler.post(() -> {
                    setGlobalStatus("CODE SENT • waiting for verification");
                    Snackbar.make(content, "Verification code sent", Snackbar.LENGTH_LONG).show();
                });
            }, true);
        });

        verifyCode.setOnClickListener(v -> {
            setGlobalStatus("VERIFYING • securing account");
            runAsync(() -> {
                nativeAccountEpoch.incrementAndGet();
                api.verifyOtpAndSetPassword(textOf(emailInput), textOf(codeInput), rawTextOf(newPasswordInput));
                touchDevice();
                mainHandler.post(() -> {
                    setGlobalStatus(isDeveloperEdition()
                        ? "CONNECTED • Developer OTP login" : "CONNECTED • password saved");
                    showNativeAccountScreen();
                    Snackbar.make(content, isDeveloperEdition()
                        ? "Email verified. Developer did not modify your password."
                        : "Email verified and password saved", Snackbar.LENGTH_LONG).show();
                });
            }, true);
        });

        sync.setOnClickListener(v -> {
            if (isDeveloperEdition()) {
                Snackbar.make(content, "Developer Edition keeps your real login but does not write cloud sync data.",
                        Snackbar.LENGTH_LONG).show();
                return;
            }
            setGlobalStatus("SYNCING • account and device");
            runAsync(() -> {
                touchDevice();
                mainHandler.post(() -> {
                    setGlobalStatus("SYNCED • " + DateFormat.getTimeFormat(this).format(new Date()));
                    Snackbar.make(content, "Account synced", Snackbar.LENGTH_SHORT).show();
                });
            }, true);
        });

        managePassword.setOnClickListener(v -> {
            if (isDeveloperEdition()) {
                Snackbar.make(content, "Password changes are disabled in Developer Edition.",
                        Snackbar.LENGTH_LONG).show();
                return;
            }
            TextInputEditText passwordField = new TextInputEditText(this);
            passwordField.setHint("New password");
            passwordField.setInputType(android.text.InputType.TYPE_CLASS_TEXT |
                    android.text.InputType.TYPE_TEXT_VARIATION_PASSWORD);
            int pad = dp(20);
            passwordField.setPadding(pad, dp(10), pad, dp(10));

            new MaterialAlertDialogBuilder(this)
                    .setTitle("Set password")
                    .setMessage("Use at least 8 characters. This password will work for future sign-ins.")
                    .setView(passwordField)
                    .setNegativeButton("Cancel", null)
                    .setPositiveButton("Save", (dialog, which) -> {
                        setGlobalStatus("UPDATING • password");
                        runAsync(() -> {
                            api.updatePassword(rawTextOf(passwordField));
                            mainHandler.post(() -> {
                                setGlobalStatus("SECURE • password updated");
                                Snackbar.make(content, "Password updated", Snackbar.LENGTH_LONG).show();
                            });
                        }, true);
                    })
                    .show();
        });

        exportCloudData.setOnClickListener(v -> exportSyncedCloudData());
        deleteCloudData.setOnClickListener(v -> confirmDeleteSyncedCloudData());

        savedAccountSignIn.setVisibility(api.rememberedAccounts().isEmpty() ? View.GONE : View.VISIBLE);
        savedAccountSignIn.setOnClickListener(v -> switchAccount.performClick());

        switchAccount.setOnClickListener(v -> {
            java.util.List<String> saved = api.rememberedAccounts();
            String[] choices = new String[saved.size() + 1];
            for (int i = 0; i < saved.size(); i++) {
                String user = saved.get(i);
                choices[i] = user.equalsIgnoreCase(api.getEmail()) ?
                        "✓ " + user + " (current)" : user;
            }
            choices[saved.size()] = "＋ Add another account";
            new MaterialAlertDialogBuilder(this)
                    .setTitle("Switch account")
                    .setItems(choices, (dialog, choice) -> {
                        if (choice == saved.size()) {
                            // Keep encrypted sessions so returning is one tap;
                            // only Sign out removes the selected remembered login.
                            runAsync(() -> {
                                api.prepareAnotherAccount();
                                postAccountTransitionAndWait(() -> {
                                    resetAfterAccountChange();
                                    setGlobalStatus("SIGN IN • add another account");
                                    showNativeAccountScreen();
                                });
                            }, true);
                            return;
                        }
                        String selected = saved.get(choice);
                        if (selected.equalsIgnoreCase(api.getEmail())) return;
                        switchAccount.setEnabled(false);
                        setGlobalStatus("SWITCHING • checking saved session");
                        // Serialized by the app's single IO executor; a pending
                        // sync cannot finish under the newly selected owner.
                        runAsync(() -> {
                            try {
                                api.activateRememberedAccount(selected);
                                postAccountTransitionAndWait(() -> {
                                    resetAfterAccountChange();
                                    setGlobalStatus("CONNECTED • " + api.getEmail());
                                    showNativeAccountScreen();
                                });
                            } finally {
                                // A rejected or expired login must not leave
                                // the Switch account control permanently disabled.
                                mainHandler.post(() -> switchAccount.setEnabled(true));
                            }
                        }, true);
                    }).setNegativeButton("Cancel", null).show();
        });

        logout.setOnClickListener(v -> {
            // Logout must not invalidate the token while a native Focus write
            // is using it. Queue behind the IO lane, then finish UI handoff.
            logout.setEnabled(false);
            setGlobalStatus("SIGNING OUT • finishing current operation");
            runAsync(() -> {
                api.logout();
                postAccountTransitionAndWait(() -> {
                    resetAfterAccountChange();
                    setGlobalStatus("SIGNED OUT • remembered accounts preserved");
                    showNativeAccountScreen();
                });
            }, true);
        });
    }

    private void resetAfterAccountChange() {
        resetAfterAccountChange(false);
    }

    private void resetAfterAccountChange(boolean preserveActiveWebView) {
        nativeAccountEpoch.incrementAndGet();
        ++workspaceSyncGeneration; // Discard old-owner Home async completions.
        // A session adopted FROM the active embedded HTML must not destroy the
        // very WebView completing its login flow. Native account switching
        // still destroys the old WebView normally.
        if (!preserveActiveWebView) disposeWorkspaceWebView();
        // Invalidate in-memory values; owner-specific cached exports, review
        // history and cloud tables are never deleted by account switching.
        syncedFollowing = new JSONArray();
        syncedFollowers = new JSONArray();
        syncedPending = new JSONArray();
        pendingSnapshotPresent = false;
        pendingSnapshotCached = false;
        pendingSnapshotCapturedAt = 0L;
        syncedWorkspaceState = new JSONObject();
        syncedReviewStateAvailable = false;
        currentBatch = null;
        currentItems = new JSONArray();
        itemByUsername.clear();
        opened.clear();
        remotelyReviewed.clear();
        reviewedDevice.clear();
        auditEventByUsername.clear();
        auditOpened.clear();
    }

    private void showWorkspaceScreen(String targetPage, String subtitle) {
        if (!requireConfirmedInstagramWorkspace()) return;
        workspaceTargetPage = targetPage == null ? "" : targetPage;
        currentScreen = workspaceTargetPage.isBlank() ? "advanced" : "account";
        currentBatch = null;
        setBrandContext("ADVANCED TOOLS");
        disposeWorkspaceWebView();

        View view = LayoutInflater.from(this).inflate(R.layout.screen_workspace, content, false);
        content.removeAllViews();
        content.addView(view);

        workspaceWebView = view.findViewById(R.id.workspaceWebView);
        workspaceLoading = view.findViewById(R.id.workspaceLoading);

        WebSettings settings = workspaceWebView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(true);
        settings.setSupportMultipleWindows(false);
        settings.setJavaScriptCanOpenWindowsAutomatically(false);
        settings.setLoadWithOverviewMode(true);
        settings.setUseWideViewPort(true);
        settings.setUserAgentString(settings.getUserAgentString() + " IGCleanerAndroid/120.35");

        workspaceWebView.setBackgroundColor(getColor(R.color.ig_bg));
        workspaceWebView.addJavascriptInterface(new WorkspaceBridge(workspaceWebView), "AndroidBridge");

        workspaceWebView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView webView, ValueCallback<Uri[]> callback,
                                             FileChooserParams params) {
                if (filePathCallback != null) filePathCallback.onReceiveValue(null);
                filePathCallback = callback;
                try {
                    Intent intent = params.createIntent();
                    startActivityForResult(intent, FILE_CHOOSER_REQUEST);
                    return true;
                } catch (Exception error) {
                    filePathCallback = null;
                    Snackbar.make(content, "Could not open the file picker.", Snackbar.LENGTH_LONG).show();
                    return false;
                }
            }
        });

        workspaceWebView.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                String host = uri.getHost() == null ? "" : uri.getHost().toLowerCase(Locale.ROOT);
                if (host.contains("instagram.com")) {
                    openExternalUri(uri);
                    return true;
                }
                if ("http".equals(uri.getScheme()) || "https".equals(uri.getScheme())) {
                    openExternalUri(uri);
                    return true;
                }
                return false;
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                workspaceLoading.setVisibility(View.GONE);
                bootstrapWorkspace();
            }
        });

        workspaceWebView.loadUrl("file:///android_asset/ig_cleaner_pro_v120_27_synced_companion.html");
        setGlobalStatus("ADVANCED TOOLS • desktop engine");
    }

    private void bootstrapWorkspace() {
        if (workspaceWebView == null) return;
        try {
            JSONObject cfg = new JSONObject()
                    .put("email", api.getEmail())
                    .put("auto", !isDeveloperEdition());
            JSONObject device = new JSONObject()
                    .put("id", deviceId)
                    .put("type", "android")
                    .put("label", deviceLabel());

            String session = api.hasSession() ? api.webSession().toString() : "null";
            boolean nativeSessionNewer = api.hasSession() && api.nativeSessionIsNewer();
            String sessionBridge = "";
            if (api.hasSession()) {
                String quoted = JSONObject.quote(session);
                String owner = JSONObject.quote(api.getEmail().trim().toLowerCase(Locale.ROOT));
                sessionBridge = nativeSessionNewer
                        ? "localStorage.setItem('igc_v12027_supabase_session'," + quoted + ");"
                        : "try{var previous=JSON.parse(localStorage.getItem('igc_v12027_supabase_session')||'null');"
                        + "if(!previous||String(previous.user&&previous.user.email||'').trim().toLowerCase()!==" + owner + ")"
                        + "localStorage.setItem('igc_v12027_supabase_session'," + quoted + ");"
                        + "}catch(_){localStorage.setItem('igc_v12027_supabase_session'," + quoted + ");}";
            } else {
                sessionBridge = "localStorage.removeItem('igc_v12027_supabase_session');";
            }
            String targetPage = workspaceTargetPage == null ? "" : workspaceTargetPage;
            String js = "(function(){"
                    + "try{"
                    + "localStorage.setItem('igc_v12027_supabase_config'," + JSONObject.quote(cfg.toString()) + ");"
                    + sessionBridge
                    + "localStorage.setItem('igc_v12026_device_identity'," + JSONObject.quote(device.toString()) + ");"
                    + "if(!sessionStorage.getItem('igc_android_bootstrapped')){sessionStorage.setItem('igc_android_bootstrapped','1');location.reload();return;}"
                    + "var ws=localStorage.getItem('igc_v12027_supabase_session');if(ws){try{AndroidBridge.syncSession(ws);}catch(_){}}"
                    + "document.documentElement.classList.add('igc-android-host');"
                    + "if(!document.getElementById('igcAndroidHostStyle')){var s=document.createElement('style');s.id='igcAndroidHostStyle';"
                    + "s.textContent='.igc-commandbar{position:sticky;top:0}.igc-stage{min-width:0}.igc-workspace{padding-bottom:24px}.igc-rail{max-height:100vh}.igc-engine-badge:after{content:\" · Android\";}';document.head.appendChild(s);}"
                    + (!targetPage.isBlank()
                        ? "if(typeof window.showPage==='function')window.showPage(" + JSONObject.quote(targetPage) + ");"
                        : "")
                    + "var go=function(){AndroidBridge.openNativeFocus();};"
                    + "['focusMode20','focusMode30','focusMode40'].forEach(function(n){if(typeof window[n]==='function')window[n]=go;});"
                    + "if(typeof window.followersMutualFocusN==='function')window.followersMutualFocusN=function(){go();};"
                    + "if(typeof window.followersFocusN==='function')window.followersFocusN=function(){go();};"
                    + "if(typeof window.pendingFocusN==='function')window.pendingFocusN=function(){go();};"
                    + "if(typeof window.followersFocusRiskN==='function')window.followersFocusRiskN=function(){go();};"
                    + "if(typeof window.pendingFocusRiskN==='function')window.pendingFocusRiskN=function(){go();};"
                    + "var orig=window.open;var last=0;window.open=function(u,t,f){"
                    + "if(/instagram\\.com/i.test(String(u||''))){var now=Date.now();if(now-last<700){AndroidBridge.bulkOpenBlocked();return null;}last=now;AndroidBridge.openInstagramUrl(String(u));return null;}"
                    + "return orig?orig.call(window,u,t,f):null;};"
                    + "}catch(e){console.error('Android bootstrap',e);}"
                    + "})();";
            workspaceWebView.evaluateJavascript(js, null);
        } catch (Exception error) {
            setGlobalStatus("Workspace: session error");
        }
    }

    private void disposeWorkspaceWebView() {
        if (workspaceWebView == null) return;
        try {
            workspaceWebView.stopLoading();
            workspaceWebView.onPause();
            workspaceWebView.removeJavascriptInterface("AndroidBridge");
            workspaceWebView.destroy();
        } catch (Exception ignored) {}
        workspaceWebView = null;
        workspaceLoading = null;
    }

    private void openExternalUri(Uri uri) {
        try {
            Intent intent = new Intent(Intent.ACTION_VIEW, uri);
            startActivity(intent);
        } catch (Exception error) {
            Snackbar.make(content, "Could not open the link.", Snackbar.LENGTH_LONG).show();
        }
    }

    private String saveBytesToDownloads(String fileName, String mimeType, byte[] bytes) throws Exception {
        String safeName = (fileName == null || fileName.isBlank())
                ? "ig_cleaner_export_" + System.currentTimeMillis()
                : fileName.replaceAll("[\\\\/:*?\"<>|]", "_");

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            ContentValues values = new ContentValues();
            values.put(MediaStore.Downloads.DISPLAY_NAME, safeName);
            values.put(MediaStore.Downloads.MIME_TYPE,
                    mimeType == null || mimeType.isBlank() ? "application/octet-stream" : mimeType);
            values.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/IG Cleaner");
            // Never expose a half-written backup as a completed download.
            values.put(MediaStore.Downloads.IS_PENDING, 1);
            Uri outUri = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values);
            if (outUri == null) throw new IOException("Could not create the download.");
            final String[] actualName = {safeName};
            ExportTransaction.write(bytes, new ExportTransaction.Destination() {
                @Override public OutputStream open() throws IOException {
                    return getContentResolver().openOutputStream(outUri);
                }
                @Override public void publish() throws IOException {
                    ContentValues completed = new ContentValues();
                    completed.put(MediaStore.Downloads.IS_PENDING, 0);
                    if (getContentResolver().update(outUri, completed, null, null) != 1)
                        throw new IOException("Could not publish the completed download.");
                    // MediaStore can resolve a filename collision during publication,
                    // not insertion. Only the final published display name is valid.
                    try (Cursor cursor = getContentResolver().query(outUri,
                            new String[]{MediaStore.Downloads.DISPLAY_NAME, MediaStore.Downloads.IS_PENDING},
                            null, null, null)) {
                        if (cursor == null || !cursor.moveToFirst() || cursor.isNull(0)
                                || cursor.getString(0).isBlank() || cursor.getInt(1) != 0)
                            throw new IOException("Could not verify the published download name.");
                        actualName[0] = cursor.getString(0);
                    }
                }
                @Override public void abort() throws IOException {
                    if (getContentResolver().delete(outUri, null, null) != 1)
                        throw new IOException("Could not remove the incomplete download.");
                }
            });
            return Environment.DIRECTORY_DOWNLOADS + "/IG Cleaner/" + actualName[0];
        }

        File root = getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
        if (root == null) throw new IOException("Downloads storage is unavailable.");
        File dir = new File(root, "IG Cleaner");
        if (!dir.isDirectory() && !dir.mkdirs()) throw new IOException("Could not create the download folder.");
        File out = new File(dir, safeName);
        // Avoid replacing a previous successful export with an identically named file.
        if (out.exists()) out = new File(dir, UUID.randomUUID() + "_" + safeName);
        final File target = out;
        final File staged = File.createTempFile(".igc-export-", ".part", dir);
        ExportTransaction.write(bytes, new ExportTransaction.Destination() {
            @Override public OutputStream open() throws IOException {
                return new FileOutputStream(staged);
            }
            @Override public void publish() throws IOException {
                Files.move(staged.toPath(), target.toPath());
            }
            @Override public void abort() throws IOException {
                Files.deleteIfExists(staged.toPath());
            }
        });
        return target.getAbsolutePath();
    }

    private void saveWorkspaceExport(String fileName, String mimeType, String dataUrl) {
        runAsync(() -> {
            int comma = dataUrl.indexOf(',');
            String payload = comma >= 0 ? dataUrl.substring(comma + 1) : dataUrl;
            byte[] bytes = android.util.Base64.decode(payload, android.util.Base64.DEFAULT);
            String savedLabel = saveBytesToDownloads(
                    fileName == null || fileName.isBlank()
                            ? "ig_cleaner_export_" + System.currentTimeMillis() + ".html"
                            : fileName,
                    mimeType == null || mimeType.isBlank() ? "text/html" : mimeType,
                    bytes);

            mainHandler.post(() -> Snackbar.make(content,
                    "Exported: " + savedLabel, Snackbar.LENGTH_LONG).show());
        }, true);
    }

    private JSONArray fetchAllCloudRows(String table, NativeAccountScope scope) throws Exception {
        JSONArray all = new JSONArray();
        int offset = 0;
        while (true) {
            requireNativeScope(scope);
            JSONArray page = api.getUnscoped(table + "?select=*&limit=1000&offset=" + offset);
            for (int i = 0; i < page.length(); i++) all.put(page.get(i));
            if (page.length() < 1000) break;
            offset += page.length();
        }
        return all;
    }

    private void exportSyncedCloudData() {
        if (!api.hasSession()) {
            Snackbar.make(content, "Sign in first.", Snackbar.LENGTH_LONG).show();
            return;
        }
        final NativeAccountScope scope = captureNativeAccountScope();
        setGlobalStatus("EXPORTING • synchronized cloud data");
        runAsync(() -> {
            requireNativeScope(scope);
            JSONObject root = new JSONObject()
                    .put("schema", "ig-cleaner-cloud-export-v1")
                    .put("exportedAt", Instant.now().toString())
                    .put("account", scope.owner)
                    .put("device", new JSONObject()
                            .put("id", deviceId)
                            .put("type", "android")
                            .put("label", deviceLabel()))
                    .put("note", "Contains only synchronized IG Cleaner Pro data. It does not contain the original Instagram export.");

            JSONObject tables = new JSONObject();
            JSONObject counts = new JSONObject();
            int total = 0;
            for (String table : SYNC_TABLES) {
                JSONArray rows = fetchAllCloudRows(table, scope);
                tables.put(table, rows);
                counts.put(table, rows.length());
                total += rows.length();
            }
            root.put("counts", counts);
            root.put("tables", tables);

            requireNativeScope(scope);
            String fileName = "IG-Cleaner-Pro-cloud-export-" + System.currentTimeMillis() + ".json";
            String savedLabel = saveBytesToDownloads(
                    fileName,
                    "application/json",
                    root.toString(2).getBytes(StandardCharsets.UTF_8));
            int finalTotal = total;
            mainHandler.post(() -> {
                if (!isCurrentNativeScope(scope)) return;
                setGlobalStatus("EXPORTED • " + finalTotal + " synchronized rows");
                Snackbar.make(content, "Cloud export: " + savedLabel, Snackbar.LENGTH_LONG).show();
            });
        }, true);
    }

    private void confirmDeleteSyncedCloudData() {
        if (isDeveloperEdition()) {
            Snackbar.make(content, "Developer Edition cannot delete synchronized production data.",
                    Snackbar.LENGTH_LONG).show();
            return;
        }
        if (!api.hasSession()) {
            Snackbar.make(content, "Sign in first.", Snackbar.LENGTH_LONG).show();
            return;
        }

        final NativeAccountScope scope = captureNativeAccountScope();
        new MaterialAlertDialogBuilder(this)
                .setTitle("Delete synchronized cloud data?")
                .setMessage("This deletes the cloud copy for this IG Cleaner account. Your original Instagram export and independent local backups are not deleted.")
                .setNegativeButton("Cancel", null)
                .setPositiveButton("Continue", (firstDialog, firstWhich) -> {
                        if (!isCurrentNativeScope(scope)) return;
                        new MaterialAlertDialogBuilder(this)
                                .setTitle("Final confirmation")
                                .setMessage("Delete all synchronized lists, review state, Focus batches, audit events and device rows? The app will sign out afterward so auto-sync cannot immediately upload them again.")
                                .setNegativeButton("Cancel", null)
                                .setPositiveButton("Delete cloud", (secondDialog, secondWhich) ->
                                        deleteSyncedCloudData(scope))
                                .show();
                })
                .show();
    }

    private void deleteSyncedCloudData(NativeAccountScope scope) {
        if (!isCurrentNativeScope(scope)) return;
        setGlobalStatus("DELETING • synchronized cloud data");
        runAsync(() -> {
            requireNativeScope(scope);
            String[] deleteOrder = new String[]{
                    "instagram_focus_batch_items",
                    "instagram_focus_batches",
                    "instagram_profile_state",
                    "instagram_audit_events",
                    "instagram_list_snapshots",
                    "instagram_workspace_state",
                    "instagram_accounts",
                    "focus_batch_items",
                    "focus_batches",
                    "profile_state",
                    "audit_events",
                    "list_snapshots",
                    "workspace_state",
                    "devices"
            };
            for (String table : deleteOrder) {
                requireNativeScope(scope);
                api.deleteUnscoped(table + "?user_id=not.is.null");
            }

            requireNativeScope(scope);
            clearWorkspaceCache();
            syncedFollowing = new JSONArray();
            syncedFollowers = new JSONArray();
            syncedPending = new JSONArray();
            syncedWorkspaceState = new JSONObject();
            syncedReviewStateAvailable = false;
            api.logout();
            nativeAccountEpoch.incrementAndGet();

            postAccountTransitionAndWait(() -> {
                setGlobalStatus("CLOUD DATA DELETED • signed out");
                showNativeAccountScreen();
                Snackbar.make(content,
                        "Synchronized cloud data deleted. Local independent backups were not removed.",
                        Snackbar.LENGTH_LONG).show();
            });
        }, true);
    }

    private final class WorkspaceBridge {
        private final WebView origin;
        WorkspaceBridge(WebView origin) { this.origin = origin; }
        private boolean isCurrent(long epoch) {
            return origin == workspaceWebView && epoch == nativeAccountEpoch.get();
        }

        @JavascriptInterface
        public boolean isDeveloperMode() {
            return isDeveloperEdition();
        }

        @JavascriptInterface
        public String getInstagramOwnerEmail() {
            return api.getEmail();
        }

        @JavascriptInterface
        public String getDeviceId() {
            return deviceId;
        }

        @JavascriptInterface
        public String getInstagramProfile() {
            return api.getInstagramProfile();
        }

        @JavascriptInterface
        public void selectInstagramProfile(String key, String label) {
            long submittedEpoch = nativeAccountEpoch.get();
            mainHandler.post(() -> {
                if (!isCurrent(submittedEpoch)) return;
                try { changeInstagramProfile(key, label); }
                catch (Exception ignored) { setGlobalStatus("Invalid Instagram profile"); }
            });
        }

        @JavascriptInterface
        public void syncSession(String sessionJson) {
            // JavaScriptInterface runs off the UI thread; never rotate native
            // owner/session tokens in parallel with Focus's IO mutations.
            long submittedEpoch = nativeAccountEpoch.get();
            if (!isCurrent(submittedEpoch)) return;
            io.execute(() -> {
                if (!isCurrent(submittedEpoch)) return;
                String oldOwner = api.getEmail();
                boolean oldSession = api.hasSession();
                api.adoptWebSession(sessionJson);
                if (!oldOwner.equalsIgnoreCase(api.getEmail()) || oldSession != api.hasSession()) {
                    try {
                        postAccountTransitionAndWait(() -> {
                            resetAfterAccountChange(true);
                            setGlobalStatus(api.hasSession()
                                    ? "Account connected · shared session" : "Signed out");
                        });
                    } catch (Exception ignored) {
                        mainHandler.post(() -> setGlobalStatus("Session handoff failed safely"));
                    }
                } else {
                    mainHandler.post(() -> setGlobalStatus(api.hasSession()
                            ? "Account connected · shared session" : "Signed out"));
                }
            });
        }

        @JavascriptInterface
        public void openNativeFocus() {
            mainHandler.post(() -> bottomNav.setSelectedItemId(R.id.navFocus));
        }

        @JavascriptInterface
        public void openInstagramUrl(String url) {
            mainHandler.post(() -> {
                try {
                    Uri uri = Uri.parse(url);
                    String username = uri.getPathSegments().isEmpty() ? "" : uri.getPathSegments().get(0);
                    if (!username.isBlank()) openInstagram(username);
                    else openExternalUri(uri);
                } catch (Exception ignored) {}
            });
        }

        @JavascriptInterface
        public void bulkOpenBlocked() {
            mainHandler.post(() -> Toast.makeText(MainActivity.this,
                    "On Android, use Focus: one profile at a time.", Toast.LENGTH_SHORT).show());
        }

        @JavascriptInterface
        public void saveBase64(String fileName, String mimeType, String dataUrl) {
            saveWorkspaceExport(fileName, mimeType, dataUrl);
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        if (requestCode == FILE_CHOOSER_REQUEST) {
            if (filePathCallback != null) {
                Uri[] result = resultCode == RESULT_OK
                        ? WebChromeClient.FileChooserParams.parseResult(resultCode, data)
                        : null;
                filePathCallback.onReceiveValue(result);
                filePathCallback = null;
            }
            return;
        }
        super.onActivityResult(requestCode, resultCode, data);
    }

    private void showFocusScreen() {
        if (!requireConfirmedInstagramWorkspace()) return;
        disposeWorkspaceWebView();
        currentScreen = "focus";
        setBrandContext("FOCUS");
        currentBatch = null;
        clearFocusState();

        focusView = LayoutInflater.from(this).inflate(R.layout.screen_focus, content, false);
        content.removeAllViews();
        content.addView(focusView);

        focusTitle = focusView.findViewById(R.id.focusTitle);
        focusSubtitle = focusView.findViewById(R.id.focusSubtitle);
        focusProgress = focusView.findViewById(R.id.focusProgress);
        focusProgressLabel = focusView.findViewById(R.id.focusProgressLabel);
        batchScroll = focusView.findViewById(R.id.batchScroll);
        batchContainer = focusView.findViewById(R.id.batchContainer);
        profileList = focusView.findViewById(R.id.profileList);
        focusActions = focusView.findViewById(R.id.focusActions);
        nextPending = focusView.findViewById(R.id.nextPending);
        finishBatch = focusView.findViewById(R.id.finishBatch);
        refreshFocus = focusView.findViewById(R.id.refreshFocus);

        focusAdapter = new ProfileAdapter(this::openFocusProfile);
        profileList.setLayoutManager(new LinearLayoutManager(this));
        profileList.setAdapter(focusAdapter);

        nextPending.setOnClickListener(v -> openNextPending());
        finishBatch.setOnClickListener(v -> confirmFinishBatch());
        refreshFocus.setOnClickListener(v -> {
            if (currentBatch == null) loadBatches();
            else loadBatch(currentBatch);
        });

        if (!api.hasSession()) {
            focusSubtitle.setText("Sign in from Profile to receive Focus batches prepared on Desktop.");
            addEmptyCard(batchContainer, "Account required",
                    "Use your email and password. Verification code is only needed for first-time setup or recovery.");
            MaterialButton account = new MaterialButton(this);
            account.setText("Go to Profile");
            account.setOnClickListener(v -> bottomNav.setSelectedItemId(R.id.navProfile));
            batchContainer.addView(account);
            return;
        }

        focusSubtitle.setText("Open one profile at a time. The checklist tracks openings; you confirm reviews at the end.");
        loadBatches();
    }

    private void clearFocusState() {
        currentItems = new JSONArray();
        itemByUsername.clear();
        opened.clear();
        remotelyReviewed.clear();
        reviewedDevice.clear();
    }

    private void loadBatches() {
        setGlobalStatus("Buscando Focus…");
        runFocusScopedAsync(() -> {
            touchDevice();
            refreshFocusSourceData();
            JSONObject doubleCycle = fetchDoubleCheckCycle();
            // One history stream serves active batches plus last batch per module.
            JSONArray batches = api.get("focus_batches?select=*&order=created_at.desc&limit=300");
            JSONArray events = api.get("audit_events?select=*&action=in.(focus,batch_created,batch_completed)&order=event_at.desc&limit=300");
            mainHandler.post(() -> {
                if (!"focus".equals(currentScreen) || focusView == null) return;
                renderBatches(batches, events);
                renderDoubleCheckStats(doubleCycle);
                setGlobalStatus("Focus · synced history");
            });
        }, true);
    }

    private void renderBatches(JSONArray batches, JSONArray events) {
        currentBatch = null;
        clearFocusState();
        focusTitle.setText("Focus");
        focusSubtitle.setText("Create a batch here or continue one prepared on another device.");
        focusProgress.setVisibility(View.GONE);
        focusProgressLabel.setVisibility(View.GONE);
        profileList.setVisibility(View.GONE);
        focusActions.setVisibility(View.GONE);
        batchScroll.setVisibility(View.VISIBLE);
        batchContainer.removeAllViews();

        batchContainer.addView(createFocusBuilderCard());
        batchContainer.addView(createFocusHistoryCard(batches, events));

        JSONArray activeBatches = new JSONArray();
        for (int i = 0; i < batches.length(); i++) {
            JSONObject batch = batches.optJSONObject(i);
            if (batch != null && ("prepared".equals(batch.optString("status")) ||
                    "active".equals(batch.optString("status")))) activeBatches.put(batch);
        }
        if (activeBatches.length() == 0) {
            addEmptyCard(batchContainer, "No active batches",
                    "You can create Focus 20/30/40 directly on Android. It will sync to your account and Desktop.");
            return;
        }

        for (int i = 0; i < activeBatches.length(); i++) {
            JSONObject batch = activeBatches.optJSONObject(i);
            if (batch != null) batchContainer.addView(createBatchCard(batch));
        }
    }

    private View createFocusHistoryCard(JSONArray batches, JSONArray events) {
        MaterialCardView card = new MaterialCardView(this);
        card.setCardBackgroundColor(getColor(R.color.ig_surface_2));
        card.setStrokeColor(getColor(R.color.ig_border));
        card.setStrokeWidth(dp(1));
        card.setRadius(dp(16));
        LinearLayout inner = new LinearLayout(this);
        inner.setOrientation(LinearLayout.VERTICAL);
        inner.setPadding(dp(13), dp(10), dp(13), dp(10));
        inner.addView(text("LATEST BATCH BY SECTION", 11, R.color.ig_cyan, true));
        String[] modules = {"main", "mutual", "followers", "pending", "double"};
        String[] labels = {"REVIEW · no te siguen", "MUTUALS", "FOLLOWERS", "PENDING", "DOUBLE CHECK"};
        for (int j = 0; j < modules.length; j++) {
            JSONObject recent = null;
            for (int i = 0; i < batches.length(); i++) {
                JSONObject batch = batches.optJSONObject(i);
                if (batch == null) continue;
                boolean isDouble = batch.optString("source_signature", "").startsWith("double_check:")
                        || batch.optString("label", "").toLowerCase(Locale.ROOT).contains("double check");
                if ("double".equals(modules[j]) ? isDouble
                        : !isDouble && modules[j].equals(batch.optString("module", ""))) {
                    recent = batch;
                    break;
                }
            }
            // Desktop's unprepared Focus/Double Check operations may exist
            // only as synchronized audit events. Apply to EVERY module, not
            // just Double Check. Compare timestamps to avoid reporting an
            // older audit event over a newer native/remote batch.
            for (int k = 0; k < events.length(); k++) {
                JSONObject event = events.optJSONObject(k);
                if (event == null) continue;
                JSONObject meta = event.optJSONObject("meta");
                String source = meta == null ? "" : meta.optString("source", "");
                String label = event.optString("batch_label", "");
                String lower = label.toLowerCase(Locale.ROOT);
                String mod = event.optString("module", "").toLowerCase(Locale.ROOT);
                boolean doubleEvent = "double_check_not_following".equals(source)
                        || lower.contains("double check") || lower.contains("doublecheck");
                String eventSection;
                if (doubleEvent) eventSection = "double";
                else if (lower.contains("mutual") || mod.contains("mutual")) eventSection = "mutual";
                else if (lower.contains("pending") || lower.contains("request")
                        || mod.contains("pending")) eventSection = "pending";
                else if (lower.contains("followers") || mod.contains("follower")) eventSection = "followers";
                else if ("main".equals(mod) || "review".equals(mod) || "list".equals(mod)
                        || lower.contains("no me sigue") || lower.contains("foco"))
                    eventSection = "main";
                else continue;
                if (!modules[j].equals(eventSection)) continue;
                String when = event.optString("event_at", "");
                if (recent != null && parseInstant(recent.optString("created_at", ""))
                        .isAfter(parseInstant(when))) break;
                JSONObject legacy = new JSONObject();
                try {
                    boolean completed = "batch_completed".equals(event.optString("action", ""));
                    legacy.put("created_at", when)
                            .put("target_size", event.optInt("batch_size",
                                    meta == null ? 0 : meta.optInt("count", 0)))
                            .put("label", label)
                            .put("created_device", event.optString("device_type", "desktop"))
                            .put("status", completed ? "completed" : "activity");
                    if (completed) legacy.put("completed_at", when);
                } catch (Exception ignored) {}
                recent = legacy;
                break;
            }
            inner.addView(text(labels[j], 11, R.color.ig_text, true));
            inner.addView(text(FocusInsights.batchHistory(this, recent), 11, R.color.ig_muted, false));
        }
        card.addView(inner);
        LinearLayout.LayoutParams params = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        params.setMargins(0, 0, 0, dp(12));
        card.setLayoutParams(params);
        return card;
    }

    private View createFocusBuilderCard() {
        MaterialCardView card = new MaterialCardView(this);
        card.setCardBackgroundColor(getColor(R.color.ig_surface_2));
        card.setStrokeColor(getColor(R.color.ig_border_strong));
        card.setStrokeWidth(dp(1));
        card.setRadius(dp(20));

        LinearLayout inner = new LinearLayout(this);
        inner.setOrientation(LinearLayout.VERTICAL);
        inner.setPadding(dp(16), dp(16), dp(16), dp(16));

        TextView eyebrow = text("CREATE ON ANDROID", 10, R.color.ig_cyan, true);
        TextView title = text("New Focus", 20, R.color.ig_text, true);
        TextView body = text("Choose Review, Mutuals, Followers or Requests, then create a frozen Focus 20/30/40 from the same synced state used by Desktop.",
                12, R.color.ig_muted, false);

        MaterialButton create = new MaterialButton(this);
        create.setText("Create Focus");
        create.setAllCaps(false);
        create.setCornerRadius(dp(14));
        LinearLayout.LayoutParams buttonLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, dp(50));
        buttonLp.setMargins(0, dp(12), 0, 0);
        create.setLayoutParams(buttonLp);
        create.setOnClickListener(v -> showCreateFocusDialog());

        inner.addView(eyebrow);
        inner.addView(title);
        inner.addView(body);
        inner.addView(create);
        MaterialButton doubleCheck = new MaterialButton(this);
        doubleCheck.setText("Double Check 30 · Previously reviewed");
        doubleCheck.setAllCaps(false);
        doubleCheck.setCornerRadius(dp(14));
        LinearLayout.LayoutParams doubleLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, dp(50));
        doubleLp.setMargins(0, dp(7), 0, 0);
        doubleCheck.setLayoutParams(doubleLp);
        doubleCheck.setOnClickListener(v -> createDoubleCheckBatch(false));
        inner.addView(doubleCheck);
        doubleCheckCycleStats = text("Checking synced cycle…", 11, R.color.ig_cyan, false);
        inner.addView(doubleCheckCycleStats);
        inner.addView(text("Independent cycle · up to 30 unique profiles per batch · confirm reviews at the end.",
                11, R.color.ig_muted, false));
        card.addView(inner);

        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.setMargins(0, 0, 0, dp(14));
        card.setLayoutParams(lp);
        return card;
    }

    private String doubleCheckOwnHandle() {
        String label = api.getInstagramProfileLabel();
        if (label == null || !label.matches("@[A-Za-z0-9._]{1,30}")) return "";
        return label.substring(1).toLowerCase(Locale.ROOT);
    }

    private void renderDoubleCheckStats(JSONObject cycle) {
        if (doubleCheckCycleStats == null) return;
        JSONObject evidence = syncedWorkspaceState.optJSONObject("followersEvidence");
        if (!syncedReviewStateAvailable || cycle == null || (evidence != null && evidence.optBoolean("partial", false))) {
            doubleCheckCycleStats.setText("Double Check remaining: unavailable until verified lists and reviews sync.");
            return;
        }
        Set<String> seen = jsonStringSet(cycle.optJSONArray("seen"));
        Map<String, JSONObject> following = jsonArrayByUsername(syncedFollowing);
        Map<String, JSONObject> followers = jsonArrayByUsername(syncedFollowers);
        Set<String> protectedUsers = jsonStringSet(syncedWorkspaceState.optJSONArray("protected"));
        String own = doubleCheckOwnHandle();
        long now = System.currentTimeMillis();
        int total = 0, visited = 0;
        for (String username : following.keySet()) {
            if (!FocusInsights.doubleCheckEligible(syncedWorkspaceState, username, own, followers, protectedUsers, now)) continue;
            total++;
            if (seen.contains(username)) visited++;
        }
        doubleCheckCycleStats.setText("Synced cycle: Double Check remaining: " + Math.max(0, total - visited) +
                " · " + visited + " included in batches / " + total + " previously reviewed eligible");
    }

    private void showCreateFocusDialog() {
        if (!api.hasSession()) {
            bottomNav.setSelectedItemId(R.id.navProfile);
            return;
        }

        String[] labels = {
                "Review · no te siguen",
                "Mutuals · se siguen mutuamente",
                "Followers · you don't follow them",
                "Requests · pending"
        };
        String[] modules = {"main", "mutual", "followers", "pending"};
        final int[] selected = {0};

        new MaterialAlertDialogBuilder(this)
                .setTitle("Create Focus")
                .setSingleChoiceItems(labels, 0, (dialog, which) -> selected[0] = which)
                .setNegativeButton("Cancel", null)
                .setPositiveButton("Next", (dialog, which) ->
                        showFocusSizeDialog(modules[selected[0]]))
                .show();
    }

    private void showFocusSizeDialog(String module) {
        String[] sizes = {"Focus 20", "Focus 30", "Focus 40"};
        int[] values = {20, 30, 40};
        new MaterialAlertDialogBuilder(this)
                .setTitle(focusModuleLabel(module))
                .setItems(sizes, (dialog, which) -> createFocusBatch(module, values[which]))
                .setNegativeButton("Cancel", null)
                .show();
    }

    private void createFocusBatch(String module, int requestedSize) {
        setGlobalStatus("PREPARING • " + focusModuleLabel(module) + " " + requestedSize);
        runFocusScopedAsync(() -> {
            touchDevice();
            refreshFocusSourceData();

            if (!syncedReviewStateAvailable) {
                throw new IllegalStateException("Review history has not finished syncing. Sync Desktop once, then Android can create Focus independently.");
            }

            Set<String> alreadyInFocus = activeFocusUsernames();
            List<JSONObject> candidates = buildNativeFocusCandidates(module, alreadyInFocus);
            if (candidates.isEmpty()) {
                throw new IllegalStateException("No eligible profiles are available for " + focusModuleLabel(module) + ".");
            }

            int count = Math.min(requestedSize, candidates.size());
            List<JSONObject> selected = new ArrayList<>(candidates.subList(0, count));
            String batchId = "focus_android_" + System.currentTimeMillis() + "_" +
                    UUID.randomUUID().toString().replace("-", "").substring(0, 8);
            String now = Instant.now().toString();
            String label = "Android · " + focusModuleLabel(module) + " · Focus " + requestedSize;

            JSONObject batch = new JSONObject()
                    .put("id", batchId)
                    .put("module", module)
                    .put("label", label)
                    .put("target_size", count)
                    .put("status", "prepared")
                    .put("created_device", "android")
                    .put("created_at", now)
                    .put("source_signature", "android-v120.35:" + module + ":" + requestedSize)
                    .put("updated_at", now);
            api.upsert("focus_batches", "user_id,id", new JSONArray().put(batch));

            JSONArray items = new JSONArray();
            for (int i = 0; i < selected.size(); i++) {
                JSONObject candidate = selected.get(i);
                items.put(new JSONObject()
                        .put("batch_id", batchId)
                        .put("position", i + 1)
                        .put("username", candidate.optString("username"))
                        .put("status", "pending")
                        .put("context", candidate.optJSONObject("context") == null
                                ? new JSONObject()
                                : candidate.optJSONObject("context"))
                        .put("updated_at", now));
            }
            api.upsert("focus_batch_items", "user_id,batch_id,username", items);

            insertEvent("", "batch_created", module, batchId, label, count, "",
                    new JSONObject()
                            .put("requested_size", requestedSize)
                            .put("created_device", "android")
                            .put("usernames", usernames(items)));

            mainHandler.post(() -> {
                if (!"focus".equals(currentScreen)) return;
                Snackbar.make(content,
                        count == requestedSize
                                ? "Focus " + requestedSize + " creado en Android"
                                : "Only " + count + " eligible profiles were available; the batch was created with them",
                        Snackbar.LENGTH_LONG).show();
                loadBatch(batch);
            });
        }, true);
    }

    // One named cycle is shared by Android and Desktop. Keep it separate from
    // canonical 'primary' workspace state so an Android batch cannot replace
    // the saved review/protection history from Desktop.
    private JSONObject fetchDoubleCheckCycle() throws Exception {
        JSONArray rows = api.get("workspace_state?select=payload&state_key=eq.focus_double_check_cycle&limit=1");
        JSONObject row = rows.optJSONObject(0);
        JSONObject payload = row == null ? null : row.optJSONObject("payload");
        return payload == null ? new JSONObject()
                .put("epoch", 0L)
                .put("seen", new JSONArray()) : payload;
    }

    private void persistDoubleCheckCycle(JSONObject cycle) throws Exception {
        cycle.put("updatedAt", Instant.now().toString());
        api.upsert("workspace_state", "user_id,state_key",
                new JSONArray().put(new JSONObject()
                        .put("state_key", "focus_double_check_cycle")
                        .put("payload", cycle)
                        .put("source_device", "android")
                        .put("updated_at", Instant.now().toString())));
    }

    private void createDoubleCheckBatch(boolean restartCycle) {
        setGlobalStatus("Double Check · preparando siguiente tanda…");
        runFocusScopedAsync(() -> {
            touchDevice();
            refreshFocusSourceData();
            if (!syncedReviewStateAvailable)
                throw new IllegalStateException("Sync Desktop reviews before starting Double Check.");
            JSONObject followersEvidence = syncedWorkspaceState.optJSONObject("followersEvidence");
            if (followersEvidence != null && followersEvidence.optBoolean("partial", false))
                throw new IllegalStateException("Followers proviene de HTML parcial: las ausencias no demuestran que NO te siguen. Importa un export completo antes de Double Check.");

            JSONObject cycle = fetchDoubleCheckCycle();
            long epoch = cycle.optLong("epoch", 0L);
            Set<String> seen = restartCycle ? new HashSet<>() :
                    jsonStringSet(cycle.optJSONArray("seen"));
            if (restartCycle) epoch = System.currentTimeMillis();
            Map<String, JSONObject> following = jsonArrayByUsername(syncedFollowing);
            Map<String, JSONObject> followers = jsonArrayByUsername(syncedFollowers);
            Set<String> protectedUsers = jsonStringSet(syncedWorkspaceState.optJSONArray("protected"));
            JSONObject snoozed = syncedWorkspaceState.optJSONObject("snooze");
            Set<String> done = jsonStringSet(syncedWorkspaceState.optJSONArray("done"));
            Set<String> inActiveBatch = activeFocusUsernames();
            List<JSONObject> eligible = new ArrayList<>();
            long nowMs = System.currentTimeMillis();
            String own = doubleCheckOwnHandle();
            for (Map.Entry<String, JSONObject> entry : following.entrySet()) {
                String user = entry.getKey();
                if (!FocusInsights.doubleCheckEligible(syncedWorkspaceState, user, own, followers, protectedUsers, nowMs)
                        || inActiveBatch.contains(user)) continue;
                eligible.add(nativeFocusCandidate(user, entry.getValue(), "main",
                        "Double Check · previously reviewed non-followback", false, true, following, followers));
            }
            JSONObject reviewedMeta = syncedWorkspaceState.optJSONObject("reviewedMeta");
            eligible.sort((a, b) -> {
                String au = a.optString("username", ""), bu = b.optString("username", "");
                JSONObject as = a.optJSONObject("source"), bs = b.optJSONObject("source");
                boolean ac = isNativeFollowingResolved(au, as, done, protectedUsers, snoozed, reviewedMeta);
                boolean bc = isNativeFollowingResolved(bu, bs, done, protectedUsers, snoozed, reviewedMeta);
                int order = FocusInsights.compareDoubleCheck(ac, FocusInsights.priorFollowingReviewAt(syncedWorkspaceState, au),
                        bc, FocusInsights.priorFollowingReviewAt(syncedWorkspaceState, bu));
                return order != 0 ? order : compareFocusTimestamp(as, bs, au, bu);
            });
            List<JSONObject> candidates = new ArrayList<>();
            for (JSONObject candidate : eligible) {
                if (!seen.contains(candidate.optString("username", ""))) candidates.add(candidate);
            }
            if (candidates.isEmpty()) {
                boolean finished = !eligible.isEmpty() && !restartCycle;
                mainHandler.post(() -> {
                    if (finished) {
                        new MaterialAlertDialogBuilder(this)
                                .setTitle("Double Check cycle complete")
                                .setMessage("Every currently eligible profile has already completed this cycle. Reset and start over with batches of 30?")
                                .setNegativeButton("Keep cycle", null)
                                .setPositiveButton("Restart cycle", (dialog, which) ->
                                        createDoubleCheckBatch(true))
                                .show();
                    } else {
                        Snackbar.make(content, "No profiles are currently eligible for Double Check.", Snackbar.LENGTH_LONG).show();
                    }
                });
                return;
            }
            int count = Math.min(30, candidates.size());
            List<JSONObject> selected = candidates.subList(0, count);
            String now = Instant.now().toString();
            String batchId = "focus_double_android_" + System.currentTimeMillis() + "_" +
                    UUID.randomUUID().toString().substring(0, 8);
            String label = "Double Check 30 · No te siguen";
            JSONObject batch = new JSONObject()
                    .put("id", batchId)
                    .put("module", "main")
                    .put("label", label)
                    .put("target_size", count)
                    .put("status", "prepared")
                    .put("created_device", "android")
                    .put("created_at", now)
                    .put("source_signature", "double_check:" + epoch)
                    .put("updated_at", now);
            JSONArray items = new JSONArray();
            for (int i = 0; i < count; i++) {
                JSONObject candidate = selected.get(i);
                items.put(new JSONObject()
                        .put("batch_id", batchId)
                        .put("position", i + 1)
                        .put("username", candidate.optString("username", ""))
                        .put("status", "pending")
                        .put("context", candidate.optJSONObject("context"))
                        .put("updated_at", now));
            }
            api.upsert("focus_batches", "user_id,id", new JSONArray().put(batch));
            api.upsert("focus_batch_items", "user_id,batch_id,username", items);
            for (int i = 0; i < count; i++)
                seen.add(selected.get(i).optString("username", ""));
            JSONArray seenArray = new JSONArray();
            for (String username : seen) seenArray.put(username);
            persistDoubleCheckCycle(new JSONObject()
                    .put("epoch", epoch)
                    .put("seen", seenArray)
                    .put("lastBatchId", batchId)
                    .put("lastBatchAt", now));

            insertEvent("", "batch_created", "main", batchId, label, count, "",
                    new JSONObject().put("source", "double_check_not_following")
                            .put("usernames", usernames(items))
                            .put("cycle_epoch", epoch));

            mainHandler.post(() -> {
                if (!"focus".equals(currentScreen)) return;
                Snackbar.make(content,
                        "Double Check: " + count + " new profiles in this cycle",
                        Snackbar.LENGTH_LONG).show();
                loadBatch(batch);
            });
        }, true);
    }

    private void refreshFocusSourceData() throws Exception {
        JSONArray snapshots = api.get("list_snapshots?select=list_name,payload,item_count,captured_at,source_device,updated_at");
        JSONArray stateRows = api.get("workspace_state?select=payload,updated_at&state_key=eq.primary&limit=1");
        JSONArray profileStates = loadCompleteProfileStates();

        JSONObject stateRow = stateRows.length() > 0 ? stateRows.optJSONObject(0) : null;
        JSONObject state = stateRow == null ? null : stateRow.optJSONObject("payload");
        if (state == null) state = new JSONObject();
        long snapshotUpdatedAt = stateRow == null
                ? 0L
                : parseInstant(stateRow.optString("updated_at", "")).toEpochMilli();
        state.put("_snapshotUpdatedAt", snapshotUpdatedAt);
        syncedReviewStateAvailable = stateRow != null || profileStates.length() > 0;
        mergeRemoteProfileState(state, profileStates);

        JSONArray following = new JSONArray();
        JSONArray followers = new JSONArray();
        JSONArray pending = new JSONArray();
        boolean pendingPresent = false;
        long pendingCapturedAt = 0L;
        for (int i = 0; i < snapshots.length(); i++) {
            JSONObject snap = snapshots.optJSONObject(i);
            if (snap == null) continue;
            JSONArray payload = snap.optJSONArray("payload");
            if (payload == null) payload = new JSONArray();
            switch (snap.optString("list_name")) {
                case "following" -> following = payload;
                case "followers" -> followers = payload;
                case "pending" -> {
                    pending = payload;
                    pendingPresent = true;
                    String captured = snap.optString("captured_at", "");
                    if (captured.isBlank()) captured = snap.optString("updated_at", "");
                    pendingCapturedAt = parseInstant(captured).toEpochMilli();
                }
            }
        }

        syncedFollowing = following;
        syncedFollowers = followers;
        syncedPending = pending;
        pendingSnapshotPresent = pendingPresent;
        pendingSnapshotCapturedAt = pendingCapturedAt;
        pendingSnapshotCached = false;
        syncedWorkspaceState = state;
        saveWorkspaceCache();
    }

    private Set<String> activeFocusUsernames() throws Exception {
        Set<String> usernames = new HashSet<>();
        JSONArray batches = api.get("focus_batches?select=id&status=in.(prepared,active)&limit=50");
        for (int i = 0; i < batches.length(); i++) {
            JSONObject batch = batches.optJSONObject(i);
            if (batch == null) continue;
            String id = batch.optString("id", "");
            if (id.isBlank()) continue;
            JSONArray items = api.get("focus_batch_items?select=username,status&batch_id=eq." +
                    encode(id) + "&status=in.(pending,opened)");
            for (int j = 0; j < items.length(); j++) {
                String username = items.optJSONObject(j) == null
                        ? ""
                        : items.optJSONObject(j).optString("username", "").toLowerCase(Locale.ROOT);
                if (!username.isBlank()) usernames.add(username);
            }
        }
        return usernames;
    }

    private List<JSONObject> buildNativeFocusCandidates(String module, Set<String> excluded) throws Exception {
        Map<String, JSONObject> following = jsonArrayByUsername(syncedFollowing);
        Map<String, JSONObject> followers = jsonArrayByUsername(syncedFollowers);
        Set<String> done = jsonStringSet(syncedWorkspaceState.optJSONArray("done"));
        Set<String> protectedUsers = jsonStringSet(syncedWorkspaceState.optJSONArray("protected"));
        JSONObject snooze = syncedWorkspaceState.optJSONObject("snooze");
        JSONObject reviewedMeta = syncedWorkspaceState.optJSONObject("reviewedMeta");
        JSONObject pendingReviewed = syncedWorkspaceState.optJSONObject("pendingReviewedMeta");
        JSONObject pendingSnooze = syncedWorkspaceState.optJSONObject("pendingSnooze");

        List<JSONObject> out = new ArrayList<>();
        long now = System.currentTimeMillis();

        if ("main".equals(module)) {
            JSONObject evidence = syncedWorkspaceState.optJSONObject("followersEvidence");
            if (evidence != null && evidence.optBoolean("partial", false))
                throw new IllegalStateException("Review no puede inferir no-follow-back desde Followers HTML parcial. Importa una lista completa en Desktop.");
            for (Map.Entry<String, JSONObject> entry : following.entrySet()) {
                String username = entry.getKey();
                JSONObject source = entry.getValue();
                if (followers.containsKey(username) || excluded.contains(username) || username.equals(doubleCheckOwnHandle())) continue;
                if (FocusInsights.priorFollowingReviewAt(syncedWorkspaceState, username) >= 0L) continue;
                if (isNativeFollowingResolved(username, source, done, protectedUsers, snooze, reviewedMeta)) continue;
                out.add(nativeFocusCandidate(username, source, module,
                        "Doesn't follow you back", false, true, following, followers));
            }
        } else if ("mutual".equals(module)) {
            for (Map.Entry<String, JSONObject> entry : followers.entrySet()) {
                String username = entry.getKey();
                if (!following.containsKey(username) || excluded.contains(username)) continue;
                JSONObject source = entry.getValue();
                if (isNativeReviewedForMode(username, source, "followers",
                        done, protectedUsers, snooze, reviewedMeta)) continue;
                out.add(nativeFocusCandidate(username, source, module,
                        "You follow each other", true, true, following, followers));
            }
        } else if ("followers".equals(module)) {
            for (Map.Entry<String, JSONObject> entry : followers.entrySet()) {
                String username = entry.getKey();
                if (following.containsKey(username) || excluded.contains(username)) continue;
                JSONObject source = entry.getValue();
                if (isNativeReviewedForMode(username, source, "followers",
                        done, protectedUsers, snooze, reviewedMeta)) continue;
                out.add(nativeFocusCandidate(username, source, module,
                        "Follower you don't follow back", true, false, following, followers));
            }
        } else if ("pending".equals(module)) {
            for (Map.Entry<String, JSONObject> entry : jsonArrayByUsername(syncedPending).entrySet()) {
                String username = entry.getKey();
                JSONObject source = entry.getValue();
                if (excluded.contains(username)) continue;
                JSONObject meta = pendingReviewed == null ? null : pendingReviewed.optJSONObject(username);
                long snoozeUntil = pendingSnooze == null ? 0L : pendingSnooze.optLong(username, 0L);
                boolean reviewed = meta != null && meta.optLong("reviewedAt", 0L) > 0L;
                if (reviewed || snoozeUntil > now) continue;
                out.add(nativeFocusCandidate(username, source, module,
                        "Pending follow request", false, true, following, followers));
            }
        }

        out.sort((a, b) -> compareFocusTimestamp(
                a.optJSONObject("source"),
                b.optJSONObject("source"),
                a.optString("username"),
                b.optString("username")));
        return out;
    }

    private JSONObject nativeFocusCandidate(String username, JSONObject source, String module,
                                            String contextText, boolean isFollower, boolean iFollow,
                                            Map<String, JSONObject> following, Map<String, JSONObject> followers) throws Exception {
        JSONObject followerRecord = followers.get(username);
        JSONObject followingRecord = following.get(username);
        JSONObject row = new JSONObject()
                .put("relation", contextText)
                .put("relationGood", "mutual".equals(module))
                .put("followsBack", "mutual".equals(module))
                .put("isFollower", isFollower)
                .put("iFollow", iFollow)
                .put("dateMain", source == null ? 0 : source.optLong("timestamp", 0))
                .put("dateOther", ("mutual".equals(module) || "followers".equals(module))
                        ? (followingRecord == null ? 0 : followingRecord.optLong("timestamp", 0))
                        : (followerRecord == null ? 0 : followerRecord.optLong("timestamp", 0)));

        JSONObject context = new JSONObject()
                .put("context", contextText)
                .put("source", "android")
                .put("row", row);

        return new JSONObject()
                .put("username", username)
                .put("source", source == null ? new JSONObject() : source)
                .put("context", context);
    }

    private int compareFocusTimestamp(JSONObject a, JSONObject b, String usernameA, String usernameB) {
        long ta = a == null ? 0L : a.optLong("timestamp", 0L);
        long tb = b == null ? 0L : b.optLong("timestamp", 0L);
        if (ta > 0 && tb > 0 && ta != tb) return Long.compare(ta, tb);
        if (ta > 0 && tb <= 0) return -1;
        if (ta <= 0 && tb > 0) return 1;
        return usernameA.compareTo(usernameB);
    }

    private boolean isNativeReviewedForMode(String username, JSONObject source, String mode,
                                            Set<String> done, Set<String> protectedUsers,
                                            JSONObject snooze, JSONObject reviewedMeta) {
        if (protectedUsers.contains(username)) return true;
        if (snooze != null && snooze.optLong(username, 0L) > System.currentTimeMillis()) return true;
        if (!done.contains(username) || reviewedMeta == null) return false;

        JSONObject meta = reviewedMeta.optJSONObject(username);
        if (meta == null || !mode.equals(meta.optString("mode", ""))) return false;

        long reviewedAt = meta.optLong("reviewedAt", 0L);
        long sourceAt = source == null ? 0L : source.optLong("timestamp", 0L) * 1000L;
        return reviewedAt > 0L && (sourceAt <= 0L || sourceAt <= reviewedAt);
    }

    private String focusModuleLabel(String module) {
        return switch (module) {
            case "mutual" -> "Mutuals";
            case "followers" -> "Followers";
            case "pending" -> "Requests";
            default -> "Review";
        };
    }

    private View createBatchCard(JSONObject batch) {
        MaterialCardView card = new MaterialCardView(this);
        card.setCardBackgroundColor(getColor(R.color.ig_surface));
        card.setStrokeColor(getColor(R.color.ig_border));
        card.setStrokeWidth(dp(1));
        card.setRadius(dp(20));
        card.setClickable(true);
        card.setFocusable(true);

        LinearLayout inner = new LinearLayout(this);
        inner.setOrientation(LinearLayout.VERTICAL);
        inner.setPadding(dp(16), dp(14), dp(16), dp(14));

        TextView title = text(batch.optString("label", "Focus"),
                18, R.color.ig_text, true);
        int target = batch.optInt("target_size", 0);
        String module = batch.optString("module", "review");
        String status = batch.optString("status", "prepared");
        TextView meta = text(target + " profiles · " + module + " · " + status,
                12, R.color.ig_muted, false);

        inner.addView(title);
        inner.addView(meta);
        card.addView(inner);

        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.setMargins(0, 0, 0, dp(10));
        card.setLayoutParams(lp);
        card.setOnClickListener(v -> loadBatch(batch));
        return card;
    }

    private void loadBatch(JSONObject batch) {
        currentBatch = batch;
        clearFocusState();
        setGlobalStatus("Loading " + batch.optString("label", "Focus") + "…");

        runFocusScopedAsync(() -> {
            String currentStatus = batch.optString("status", "prepared");
            if ("prepared".equals(currentStatus)) {
                String now = Instant.now().toString();
                api.patch("focus_batches?id=eq." + encode(batch.optString("id")),
                        new JSONObject().put("status", "active").put("updated_at", now));
                batch.put("status", "active");
            }
            String batchId = encode(batch.optString("id"));
            // Refresh current relationship dates and review history for both
            // frozen Desktop batches and Android-created batches.
            refreshFocusSourceData();
            JSONArray items = api.get("focus_batch_items?select=*&batch_id=eq." + batchId + "&order=position.asc");
            currentItems = items;

            for (int i = 0; i < items.length(); i++) {
                JSONObject item = items.optJSONObject(i);
                if (item == null) continue;
                String username = item.optString("username");
                itemByUsername.put(username, item);
                String status = item.optString("status", "pending");
                if (!"pending".equals(status)) opened.add(username);
                if ("reviewed".equals(status)) {
                    remotelyReviewed.add(username);
                    reviewedDevice.put(username, item.optString("reviewed_device", "otro dispositivo"));
                }
            }

            String module = encode(batch.optString("module", "review"));
            JSONArray states = api.get("profile_state?select=username,reviewed_at,reviewed_device&module=eq." +
                    module + "&order=reviewed_at.desc&limit=20000");
            Instant created = parseInstant(batch.optString("created_at"));

            for (int i = 0; i < states.length(); i++) {
                JSONObject state = states.optJSONObject(i);
                if (state == null) continue;
                String username = state.optString("username");
                Instant reviewedAt = parseInstant(state.optString("reviewed_at"));
                if (reviewedAt.compareTo(created) >= 0 && itemByUsername.containsKey(username)) {
                    opened.add(username);
                    remotelyReviewed.add(username);
                    reviewedDevice.put(username, state.optString("reviewed_device", "otro dispositivo"));
                }
            }

            mainHandler.post(() -> {
                if (!"focus".equals(currentScreen) || currentBatch != batch) return;
                renderCurrentBatch();
                setGlobalStatus("Tanda lista · " + opened.size() + "/" + currentItems.length());
            });
        }, true);
    }

    private void renderCurrentBatch() {
        batchScroll.setVisibility(View.GONE);
        profileList.setVisibility(View.VISIBLE);
        focusActions.setVisibility(View.VISIBLE);
        focusProgress.setVisibility(View.VISIBLE);
        focusProgressLabel.setVisibility(View.VISIBLE);

        String label = currentBatch == null ? "Focus" : currentBatch.optString("label", "Focus");
        focusTitle.setText(label);
        focusSubtitle.setText("Tap a profile → Instagram opens → return here to continue.");

        // Index synchronized relationship snapshots once per batch, not once per row.
        Map<String, JSONObject> followingIndex = jsonArrayByUsername(syncedFollowing);
        Map<String, JSONObject> followerIndex = jsonArrayByUsername(syncedFollowers);
        Map<String, JSONObject> pendingIndex = jsonArrayByUsername(syncedPending);
        List<ProfileAdapter.ProfileRow> rows = new ArrayList<>();
        for (int i = 0; i < currentItems.length(); i++) {
            JSONObject item = currentItems.optJSONObject(i);
            if (item == null) continue;
            String username = item.optString("username");
            boolean checked = opened.contains(username);
            String module = currentBatch == null ? "main" : currentBatch.optString("module", "main");
            String detail = FocusInsights.detail(this, item, module,
                    followingIndex, followerIndex, pendingIndex, syncedWorkspaceState);
            String badge;
            if (remotelyReviewed.contains(username)) {
                badge = "REVIEWED " + cap(reviewedDevice.get(username));
            } else if (checked) {
                badge = "OPENED";
            } else {
                badge = "PENDIENTE";
            }
            rows.add(new ProfileAdapter.ProfileRow(username, detail, checked, badge, item));
        }
        focusAdapter.submit(rows);
        updateFocusProgress();
    }

    private void updateFocusProgress() {
        int total = currentItems.length();
        int done = opened.size();
        focusProgress.setMax(Math.max(total, 1));
        focusProgress.setProgressCompat(done, true);
        focusProgressLabel.setText(done + " / " + total + " profiles opened");
        finishBatch.setEnabled(total > 0 && done >= total);
        finishBatch.setText(done >= total ? "Finish review" : "Remaining: " + Math.max(0, total - done));
    }

    private void openNextPending() {
        for (ProfileAdapter.ProfileRow row : focusAdapter.rows()) {
            if (!row.checked) {
                openFocusProfile(row);
                return;
            }
        }
        Toast.makeText(this, "You have opened all profiles in this batch.", Toast.LENGTH_SHORT).show();
    }

    private void openFocusProfile(ProfileAdapter.ProfileRow row) {
        boolean wasChecked = row.checked;
        row.checked = true;
        opened.add(row.username);
        focusAdapter.notifyDataSetChanged();
        updateFocusProgress();
        openInstagram(row.username);

        JSONObject item = row.payload instanceof JSONObject ? (JSONObject) row.payload : itemByUsername.get(row.username);
        boolean preserveReviewed = remotelyReviewed.contains(row.username);

        runFocusScopedAsync(() -> {
            String now = Instant.now().toString();
            String batchId = encode(currentBatch.optString("id"));
            String username = encode(row.username);

            JSONObject patch = new JSONObject()
                    .put("opened_at", now)
                    .put("opened_device", "android")
                    .put("updated_at", now);
            if (!preserveReviewed) patch.put("status", "opened");

            api.patch("focus_batch_items?batch_id=eq." + batchId + "&username=eq." + username, patch);
            insertEvent(row.username,
                    wasChecked ? "reopened" : "opened",
                    currentBatch.optString("module", "review"),
                    currentBatch.optString("id"),
                    currentBatch.optString("label", "Focus"),
                    currentItems.length(),
                    "",
                    new JSONObject().put("via", "android_checklist"));
        }, false);
    }

    private void confirmFinishBatch() {
        if (currentItems.length() == 0 || opened.size() < currentItems.length()) return;
        boolean doubleCheck = currentBatch != null &&
                currentBatch.optString("source_signature", "").startsWith("double_check:");
        if (doubleCheck) {
            String[] decisions = {"Reviewed / verified", "Keep", "Suspicious, but keep"};
            String[] codes = {"reviewed", "keep", "suspicious_keep"};
            final int[] choice = {0};
            new MaterialAlertDialogBuilder(this)
                    .setTitle("Confirm Double Check")
                    .setMessage("Opening is not the same as reviewing. Choose a decision for the " +
                            currentItems.length() + " profiles in this batch.")
                    .setSingleChoiceItems(decisions, 0, (dialog, which) -> choice[0] = which)
                    .setNegativeButton("I couldn't review yet", null)
                    .setPositiveButton("Confirm review", (dialog, which) ->
                            finalizeBatch(codes[choice[0]]))
                    .show();
            return;
        }
        new MaterialAlertDialogBuilder(this)
                .setTitle("Finish review")
                .setMessage("Do you confirm you reviewed the " + currentItems.length() +
                        " profiles? Opening and reviewing are different events; this confirmation marks the batch as reviewed.")
                .setNegativeButton("Cancel", null)
                .setPositiveButton("Yes, reviewed", (dialog, which) -> finalizeBatch("reviewed"))
                .show();
    }

    private void finalizeBatch(String decision) {
        setGlobalStatus("Saving review…");
        runFocusScopedAsync(() -> {
            String now = Instant.now().toString();
            String batchId = currentBatch.optString("id");
            String module = currentBatch.optString("module", "review");
            JSONArray states = new JSONArray();

            for (int i = 0; i < currentItems.length(); i++) {
                JSONObject item = currentItems.optJSONObject(i);
                if (item == null) continue;
                String username = item.optString("username");

                api.patch("focus_batch_items?batch_id=eq." + encode(batchId) +
                                "&username=eq." + encode(username),
                        new JSONObject()
                                .put("status", "reviewed")
                                .put("reviewed_at", now)
                                .put("reviewed_device", "android")
                                .put("decision", decision)
                                .put("updated_at", now));

                JSONObject state = new JSONObject()
                        .put("username", username)
                        .put("module", module)
                        .put("reviewed_at", now)
                        .put("reviewed_device", "android")
                        .put("reviewed_device_id", deviceId)
                        .put("decision", decision)
                        .put("protected", "keep".equals(decision) || "suspicious_keep".equals(decision))
                        .put("context", item.optJSONObject("context") == null
                                ? new JSONObject()
                                : item.optJSONObject("context"))
                        .put("updated_at", now);
                states.put(state);

                insertEvent(username, "reviewed", module, batchId,
                        currentBatch.optString("label", "Focus"),
                        currentItems.length(), decision,
                        new JSONObject().put("via", "android_batch_finalize"));
            }

            api.upsert("profile_state", "user_id,username,module", states);
            api.patch("focus_batches?id=eq." + encode(batchId),
                    new JSONObject()
                            .put("status", "completed")
                            .put("completed_at", now)
                            .put("updated_at", now));

            insertEvent("", "batch_completed", module, batchId,
                    currentBatch.optString("label", "Focus"),
                    currentItems.length(), decision,
                    new JSONObject().put("usernames", usernames(currentItems)));

            mainHandler.post(() -> {
                setGlobalStatus("Tanda completada en Android");
                currentBatch = null;
                showFocusScreen();
                Snackbar.make(content, "Review synced with Desktop", Snackbar.LENGTH_LONG).show();
            });
        }, true);
    }

    private void showAuditScreen() {
        if (!requireConfirmedInstagramWorkspace()) return;
        disposeWorkspaceWebView();
        currentScreen = "audit";
        setBrandContext("ACTIVITY");
        currentBatch = null;
        auditOpened.clear();
        auditEventByUsername.clear();

        auditView = LayoutInflater.from(this).inflate(R.layout.screen_audit, content, false);
        content.removeAllViews();
        content.addView(auditView);

        auditList = auditView.findViewById(R.id.auditList);
        finishAudit = auditView.findViewById(R.id.finishAudit);
        auditAdapter = new ProfileAdapter(this::openAuditProfile);
        auditList.setLayoutManager(new LinearLayoutManager(this));
        auditList.setAdapter(auditAdapter);

        auditView.findViewById(R.id.auditAndroidReviewed).setOnClickListener(v -> loadAudit("android", "reviewed"));
        auditView.findViewById(R.id.auditDesktopReviewed).setOnClickListener(v -> loadAudit("desktop", "reviewed"));
        auditView.findViewById(R.id.auditAndroidOpened).setOnClickListener(v -> loadAudit("android", "opened"));
        auditView.findViewById(R.id.auditDesktopOpened).setOnClickListener(v -> loadAudit("desktop", "opened"));
        finishAudit.setOnClickListener(v -> finishAuditSession());

        if (!api.hasSession()) {
            addEmptyAudit("Sign in from Profile to load cross-device activity.");
        }
    }

    private void loadAudit(String device, String action) {
        if (!api.hasSession()) {
            bottomNav.setSelectedItemId(R.id.navProfile);
            return;
        }

        setGlobalStatus("LOADING • activity");
        runAsync(() -> {
            JSONArray events = api.get("audit_events?select=*&device_type=eq." + encode(device) +
                    "&action=eq." + encode(action) + "&order=event_at.desc&limit=200");

            LinkedHashMap<String, JSONObject> unique = new LinkedHashMap<>();
            for (int i = 0; i < events.length() && unique.size() < 20; i++) {
                JSONObject event = events.optJSONObject(i);
                if (event == null) continue;
                String username = event.optString("username");
                if (!username.isBlank()) unique.putIfAbsent(username, event);
            }

            List<ProfileAdapter.ProfileRow> rows = new ArrayList<>();
            auditEventByUsername.clear();
            auditOpened.clear();

            for (Map.Entry<String, JSONObject> entry : unique.entrySet()) {
                JSONObject event = entry.getValue();
                auditEventByUsername.put(entry.getKey(), event);
                String detail = prettyEventTime(event.optString("event_at")) +
                        " · " + cap(event.optString("device_type", device));
                rows.add(new ProfileAdapter.ProfileRow(
                        entry.getKey(), detail, false, action.toUpperCase(Locale.ROOT), event));
            }

            mainHandler.post(() -> {
                if (!"audit".equals(currentScreen)) return;
                auditAdapter.submit(rows);
                finishAudit.setVisibility(rows.isEmpty() ? View.GONE : View.VISIBLE);
                TextView subtitle = auditView.findViewById(R.id.auditSubtitle);
                subtitle.setText(rows.isEmpty()
                        ? "No profiles match this filter yet."
                        : rows.size() + " profiles · tap one to open and audit it.");
                setGlobalStatus("ACTIVITY READY • " + rows.size() + " profiles");
            });
        }, true);
    }

    private void addEmptyAudit(String message) {
        TextView subtitle = auditView.findViewById(R.id.auditSubtitle);
        subtitle.setText(message);
        finishAudit.setVisibility(View.GONE);
        auditAdapter.submit(new ArrayList<>());
    }

    private void openAuditProfile(ProfileAdapter.ProfileRow row) {
        row.checked = true;
        auditOpened.add(row.username);
        auditAdapter.notifyDataSetChanged();
        openInstagram(row.username);

        JSONObject origin = row.payload instanceof JSONObject
                ? (JSONObject) row.payload
                : auditEventByUsername.get(row.username);

        runAsync(() -> insertEvent(row.username, "audit_opened", "audit",
                origin == null ? "" : origin.optString("batch_id"),
                "Audit Android", auditAdapter.getItemCount(), "",
                new JSONObject()
                        .put("originDevice", origin == null ? "" : origin.optString("device_type"))
                        .put("originEventId", origin == null ? "" : origin.optString("id"))), false);
    }

    private void finishAuditSession() {
        if (auditOpened.isEmpty()) {
            Toast.makeText(this, "Open at least one profile before finishing the audit.", Toast.LENGTH_SHORT).show();
            return;
        }

        setGlobalStatus("Saving audit…");
        runAsync(() -> {
            for (String username : auditOpened) {
                JSONObject origin = auditEventByUsername.get(username);
                insertEvent(username, "audited", "audit",
                        origin == null ? "" : origin.optString("batch_id"),
                        "Audit Android", auditOpened.size(), "",
                        new JSONObject()
                                .put("originDevice", origin == null ? "" : origin.optString("device_type"))
                                .put("originEventId", origin == null ? "" : origin.optString("id")));
            }
            int count = auditOpened.size();
            mainHandler.post(() -> {
                setGlobalStatus("Audit recorded · " + count + " profile(s)");
                Snackbar.make(content, "Audit saved without changing the original review", Snackbar.LENGTH_LONG).show();
            });
        }, true);
    }

    private void syncNow() {
        if (!requireConfirmedInstagramWorkspace()) return;
        if (("advanced".equals(currentScreen) || "account".equals(currentScreen))
                && workspaceWebView != null) {
            setGlobalStatus("Syncing workspace…");
            workspaceWebView.evaluateJavascript(
                    "(function(){if(typeof window.igcSyncNow==='function'){window.igcSyncNow();return 'ok';}return 'missing';})()",
                    null);
            return;
        }

        if (!api.hasSession()) {
            bottomNav.setSelectedItemId(R.id.navProfile);
            Snackbar.make(content, "Sign in to sync", Snackbar.LENGTH_LONG).show();
            return;
        }

        if ("workspace".equals(currentScreen)) {
            loadMobileWorkspace();
            return;
        }

        setGlobalStatus("Syncing…");
        runAsync(() -> {
            touchDevice();
            mainHandler.post(() -> {
                setGlobalStatus("Synced · " + DateFormat.getTimeFormat(this).format(new Date()));
                if ("focus".equals(currentScreen)) {
                    // Sync must refresh real Focus dates/history even while a
                    // batch is open, not merely show a misleading status.
                    if (currentBatch == null) loadBatches();
                    else loadBatch(currentBatch);
                }
            });
        }, true);
    }

    // Keep the active native About window addressable for real-view geometry QA.
    // Clear it on dismiss to avoid retaining a closed dialog.
    androidx.appcompat.app.AlertDialog activeAboutDialog;

    private void showAbout() {
        View about = LayoutInflater.from(this).inflate(R.layout.dialog_about, null, false);
        // Brand logos stay side by side at every supported width; the large
        // developer portrait and five links share the body without nested cards.
        // No fold-hiding or 0dp weighted column changes on compact devices.
        TextView aboutVersion = about.findViewById(R.id.aboutVersion);
        try {
            String installedVersion = getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
            aboutVersion.setText("v" + installedVersion + " · SORT • DECLUTTER • FOCUS");
        } catch (android.content.pm.PackageManager.NameNotFoundException error) {
            aboutVersion.setText("SORT • DECLUTTER • FOCUS");
        }
        bindAboutLink(about, R.id.aboutInstagram, "https://www.instagram.com/realmichelduarte/");
        bindAboutLink(about, R.id.aboutFacebook, "https://www.facebook.com/realmichelduarte");
        bindAboutLink(about, R.id.aboutLinkedin, "https://www.linkedin.com/in/realmichelduart/");
        bindAboutLink(about, R.id.aboutGithub, "https://github.com/realmichelduarte");
        bindAboutLink(about, R.id.aboutEmail, "mailto:realmichelduarte@gmail.com");
        activeAboutDialog = new MaterialAlertDialogBuilder(this)
                .setView(about)
                .setPositiveButton("Close", null)
                .show();
        androidx.appcompat.app.AlertDialog aboutDialog = activeAboutDialog;
        aboutDialog.setOnDismissListener(d -> activeAboutDialog = null);
        // Keep the action footer inside the same navy gradient as the
        // product/author content instead of Material's disconnected grey bar.
        if (aboutDialog.getWindow() != null) {
            aboutDialog.getWindow().setBackgroundDrawableResource(R.drawable.bg_about_canvas);
        }
        android.widget.Button closeButton =
                aboutDialog.getButton(android.content.DialogInterface.BUTTON_POSITIVE);
        if (closeButton != null) {
            closeButton.setTextColor(
                    androidx.core.content.ContextCompat.getColor(this, R.color.ig_cyan));
        }
    }

    private void bindAboutLink(View about, int buttonId, String url) {
        View button = about.findViewById(buttonId);
        button.setOnClickListener(v -> {
            try {
                startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
            } catch (ActivityNotFoundException error) {
                Toast.makeText(this, "No app available to open link", Toast.LENGTH_SHORT).show();
            }
        });
    }

    private void touchDevice() throws Exception {
        // Registration is a Supabase production write. Developer remains a
        // real authenticated reader without mutating the public device list.
        if (isDeveloperEdition()) return;
        JSONObject device = new JSONObject()
                .put("device_id", deviceId)
                .put("device_type", "android")
                .put("label", deviceLabel())
                .put("last_seen", Instant.now().toString());
        api.upsert("devices", "user_id,device_id", new JSONArray().put(device));
    }

    private void insertEvent(String username, String action, String module,
                             String batchId, String batchLabel, int batchSize,
                             String decision, JSONObject meta) throws Exception {
        JSONObject event = new JSONObject()
                .put("id", "ev_android_" + UUID.randomUUID())
                .put("event_at", Instant.now().toString())
                .put("username", username == null || username.isBlank() ? JSONObject.NULL : username)
                .put("action", action)
                .put("device_id", deviceId)
                .put("device_type", "android")
                .put("device_label", deviceLabel())
                .put("module", module == null || module.isBlank() ? "unknown" : module)
                .put("batch_id", batchId == null || batchId.isBlank() ? JSONObject.NULL : batchId)
                .put("batch_label", batchLabel == null ? "" : batchLabel)
                .put("batch_size", batchSize)
                .put("decision", decision == null ? "" : decision)
                .put("meta", meta == null ? new JSONObject() : meta);

        api.upsert("audit_events", "user_id,id", new JSONArray().put(event));
    }

    private void openInstagram(String username) {
        Uri uri = Uri.parse("https://www.instagram.com/" + username + "/");
        Intent instagram = new Intent(Intent.ACTION_VIEW, uri);
        instagram.setPackage("com.instagram.android");

        try {
            startActivity(instagram);
        } catch (ActivityNotFoundException notInstalled) {
            try {
                startActivity(new Intent(Intent.ACTION_VIEW, uri));
            } catch (Exception error) {
                Snackbar.make(content, "Could not open @" + username, Snackbar.LENGTH_LONG).show();
            }
        }
    }

    private String contextText(JSONObject context) {
        if (context == null) return "Tap to open in Instagram";
        String[] keys = {"context", "reason", "evidence", "change", "history"};
        List<String> parts = new ArrayList<>();
        for (String key : keys) {
            String value = context.optString(key, "");
            if (!value.isBlank() && !parts.contains(value)) parts.add(value);
            if (parts.size() >= 2) break;
        }
        return parts.isEmpty() ? "Tap to open in Instagram" : String.join(" · ", parts);
    }

    private JSONArray usernames(JSONArray items) {
        JSONArray out = new JSONArray();
        for (int i = 0; i < items.length(); i++) {
            JSONObject item = items.optJSONObject(i);
            if (item != null) out.put(item.optString("username"));
        }
        return out;
    }

    private void addEmptyCard(LinearLayout parent, String titleValue, String bodyValue) {
        MaterialCardView card = new MaterialCardView(this);
        card.setCardBackgroundColor(getColor(R.color.ig_surface));
        card.setStrokeColor(getColor(R.color.ig_border));
        card.setStrokeWidth(dp(1));
        card.setRadius(dp(20));

        LinearLayout inner = new LinearLayout(this);
        inner.setOrientation(LinearLayout.VERTICAL);
        inner.setPadding(dp(18), dp(18), dp(18), dp(18));
        inner.addView(text(titleValue, 18, R.color.ig_text, true));
        inner.addView(text(bodyValue, 13, R.color.ig_muted, false));
        card.addView(inner);
        parent.addView(card);
    }

    private TextView text(String value, int sp, int colorRes, boolean bold) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextSize(sp);
        view.setTextColor(getColor(colorRes));
        if (bold) view.setTypeface(view.getTypeface(), android.graphics.Typeface.BOLD);
        view.setPadding(0, dp(3), 0, dp(3));
        return view;
    }

    private void setBrandContext(String value) {
        if (brandContext != null) {
            String section = (value == null || value.isBlank()) ? "MICHEL'S LAB" : value;
            brandContext.setText(section + " · " + displayInstagramLabel(api.getInstagramProfileLabel()) + "  ▾");
            brandContext.setContentDescription("Switch Instagram profile: "
                    + displayInstagramLabel(api.getInstagramProfileLabel()));
        }
    }

    private void setGlobalStatus(String value) {
        if (globalStatus != null) globalStatus.setText(value == null ? "" : value);
    }

    private String friendlyError(Exception error) {
        String raw = error.getMessage() == null ? error.getClass().getSimpleName() : error.getMessage();
        String lower = raw.toLowerCase(Locale.ROOT);
        if (lower.contains("invalid login credentials") || lower.contains("invalid credentials")) {
            return "Email or password is incorrect.";
        }
        if (lower.contains("token has expired") || lower.contains("jwt expired") || lower.contains("http 401") || lower.contains("http 403")) {
            return "Your session expired. Sign in again from Profile.";
        }
        if (lower.contains("network") || lower.contains("timed out") || lower.contains("timeout") || lower.contains("unable to resolve")) {
            return "Connection problem. Your cached lists are still available.";
        }
        return raw;
    }

    private void runFocusScopedAsync(Task task, boolean reportError) {
        final String owner = api.getEmail();
        final String instagram = api.getInstagramProfile();
        final long generation = workspaceSyncGeneration;
        runAsync(() -> {
            if (!api.hasSession() || generation != workspaceSyncGeneration
                    || !owner.equalsIgnoreCase(api.getEmail())
                    || !instagram.equals(api.getInstagramProfile()))
                throw new IllegalStateException("Account changed. Previous Focus cancelled without modifying another account.");
            task.run();
        }, reportError);
    }

    private void runAsync(Task task, boolean reportError) {
        io.submit(() -> {
            try {
                task.run();
            } catch (Exception error) {
                if (reportError) {
                    mainHandler.post(() -> {
                        String message = friendlyError(error);
                        setGlobalStatus("ATTENTION • " + message);
                        Snackbar.make(content, message, Snackbar.LENGTH_LONG).show();
                    });
                }
            }
        });
    }

    private String deviceLabel() {
        String manufacturer = Build.MANUFACTURER == null ? "" : Build.MANUFACTURER.trim();
        String model = Build.MODEL == null ? "Android" : Build.MODEL.trim();
        if (manufacturer.isBlank()) return model;
        if (model.toLowerCase(Locale.ROOT).startsWith(manufacturer.toLowerCase(Locale.ROOT))) return model;
        return manufacturer + " " + model;
    }

    private String cap(String value) {
        if (value == null || value.isBlank()) return "OTRO";
        return value.substring(0, 1).toUpperCase(Locale.ROOT) + value.substring(1);
    }

    private String prettyEventTime(String iso) {
        try {
            Date date = Date.from(Instant.parse(iso));
            return DateFormat.getMediumDateFormat(this).format(date) + " · " +
                    DateFormat.getTimeFormat(this).format(date);
        } catch (Exception ignored) {
            return iso == null ? "" : iso;
        }
    }

    private Instant parseInstant(String value) {
        try {
            return Instant.parse(value);
        } catch (Exception ignored) {
            return Instant.EPOCH;
        }
    }

    private String textOf(TextInputEditText input) {
        return input.getText() == null ? "" : input.getText().toString().trim();
    }

    private String rawTextOf(TextInputEditText input) {
        return input.getText() == null ? "" : input.getText().toString();
    }

    private String encode(String value) {
        return URLEncoder.encode(value == null ? "" : value, StandardCharsets.UTF_8);
    }

    private int dp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }

    private interface Task { void run() throws Exception; }
}
