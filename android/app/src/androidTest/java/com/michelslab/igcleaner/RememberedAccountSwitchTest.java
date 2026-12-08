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

    @Test public void mismatchCannotActivateDifferentAccount() throws Exception {
        Context context = ApplicationProvider.getApplicationContext();
        AccountSessionVault vault = new AccountSessionVault(context);
        String target = "mismatch." + UUID.randomUUID() + "@example.test";
        try {
            JSONObject fake = new JSONObject()
                    .put("access_token", "a")
                    .put("refresh_token", "r")
                    .put("expires_at", System.currentTimeMillis()/1000L + 3600)
                    .put("user", new JSONObject().put("email", "different@example.test"));
            vault.store(target, fake);
            assertThrows(IllegalArgumentException.class,
                    () -> new SyncApi(context).activateRememberedAccount(target));
        } finally {
            vault.remove(target);
        }
    }
}
