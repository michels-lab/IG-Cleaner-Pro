package com.michelslab.igcleaner;

import android.content.Context;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
import org.junit.Test;
import org.junit.runner.RunWith;
import static org.junit.Assert.*;

/** Public implementation only, no separate Developer APK or live cloud requests. */
@RunWith(AndroidJUnit4.class)
public class OfficialAndroidIdentityTest {
    @Test
    public void installedTargetIsTheOfficialImplementation() throws Exception {
        Context context = InstrumentationRegistry.getInstrumentation().getTargetContext();
        String id = context.getPackageName();
        assertTrue("Only the official implementation or its internal debug QA target is valid",
                id.equals("com.michelslab.igcleaner") || id.equals("com.michelslab.igcleaner.beta"));
        String version = context.getPackageManager().getPackageInfo(id, 0).versionName;
        assertNotNull(version);
        assertFalse("Retired edition must never be packaged", version.endsWith("-developer"));
    }

    @Test
    public void retainedLegacyCloudWriteGuardRemainsFailClosedWithoutNetwork() {
        assertTrue(SyncApi.blocksDeveloperMutation("POST", "/rest/v1/profile_state"));
        assertTrue(SyncApi.blocksDeveloperMutation("PATCH", "/rest/v1/instagram_accounts"));
        assertTrue(SyncApi.blocksDeveloperMutation("DELETE", "/rest/v1/rpc/igc_delete_instagram_profile"));
        assertTrue(SyncApi.blocksDeveloperMutation("PUT", "/auth/v1/user"));
        assertFalse(SyncApi.blocksDeveloperMutation("POST", "/auth/v1/otp"));
        assertFalse(SyncApi.blocksDeveloperMutation("POST", "/auth/v1/token?grant_type=password"));
        assertFalse(SyncApi.blocksDeveloperMutation("GET", "/rest/v1/instagram_accounts"));
    }
}
