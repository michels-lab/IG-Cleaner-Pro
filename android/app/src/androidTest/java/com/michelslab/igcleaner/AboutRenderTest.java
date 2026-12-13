package com.michelslab.igcleaner;

import android.graphics.Bitmap;
import android.graphics.Rect;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import android.widget.TextView;

import androidx.test.core.app.ActivityScenario;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
import androidx.test.uiautomator.UiDevice;

import com.google.android.material.appbar.MaterialToolbar;

import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;

import java.io.File;
import java.io.FileOutputStream;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNotNull;
import static org.junit.Assert.assertTrue;

/**
 * Installed-APK layout acceptance. Read actual visible view rectangles from
 * the native window rather than UIAutomator By.text(), which can be blind to
 * the test Activity's focused window on some API 35 emulator instances.
 * Screenshots come from UiAutomation.takeScreenshot(), never XML mockups.
 */
@RunWith(AndroidJUnit4.class)
public class AboutRenderTest {
    @Before
    public void prepareInteractiveEmulator() throws Exception {
        UiDevice device = UiDevice.getInstance(InstrumentationRegistry.getInstrumentation());
        device.wakeUp();
        device.executeShellCommand("wm dismiss-keyguard");
        device.waitForIdle(5000);
        assertTrue("Visual QA requires an interactive display", device.isScreenOn());
    }

    private String focusedWindowDiagnostic() {
        try {
            UiDevice device = UiDevice.getInstance(InstrumentationRegistry.getInstrumentation());
            String state = device.executeShellCommand("dumpsys window");
            StringBuilder result = new StringBuilder("screenOn=" + device.isScreenOn());
            for (String line : state.split("\\r?\\n")) {
                String trimmed = line.trim();
                if (trimmed.startsWith("mCurrentFocus=") || trimmed.startsWith("mFocusedApp=")
                        || trimmed.contains("Application Not Responding:")
                        || trimmed.contains("Application Error:")) {
                    result.append("; ").append(trimmed);
                }
            }
            return result.toString();
        } catch (Exception e) {
            return "window diagnostics unavailable: " + e.getClass().getSimpleName();
        }
    }

    private Rect requireVisibleView(View view, String name, int minimumWidth, int minimumHeight) {
        assertNotNull(name + " missing from actual window", view);
        assertEquals(name + " marked hidden", View.VISIBLE, view.getVisibility());
        Rect rect = new Rect();
        assertTrue(name + " not visible in active window", view.getGlobalVisibleRect(rect));
        assertTrue(name + " too narrow: " + rect,
                rect.width() >= minimumWidth);
        assertTrue(name + " clipped vertically: " + rect,
                rect.height() >= minimumHeight);
        // UiDevice reports physical screen bounds, while app DisplayMetrics can
        // exclude status/navigation insets and falsely mark visible dialogs offscreen.
        UiDevice device = UiDevice.getInstance(InstrumentationRegistry.getInstrumentation());
        assertTrue(name + " outside physical screen: " + rect,
                rect.left >= 0 && rect.top >= 0 &&
                rect.right <= device.getDisplayWidth() &&
                rect.bottom <= device.getDisplayHeight());
        if (view instanceof ImageView)
            assertNotNull(name + " missing real drawable", ((ImageView)view).getDrawable());
        return rect;
    }

    private View findTextView(View root, String expected) {
        if (root instanceof TextView && expected.contentEquals(((TextView)root).getText()))
            return root;
        if (root instanceof ViewGroup) {
            ViewGroup group = (ViewGroup)root;
            for (int i=0; i<group.getChildCount(); i++) {
                View found = findTextView(group.getChildAt(i), expected);
                if (found != null) return found;
            }
        }
        return null;
    }

    private boolean hasRealAppPixels(Bitmap frame) {
        // Sample below the status bar and above gesture navigation, across
        // the actual app content. A transient fullscreen navy compositor
        // canvas is near-uniform; Home/About has brand marks, labels/cards
        // and multiple distinct pixel colors in the central content.
        int w = frame.getWidth();
        int h = frame.getHeight();
        int baseline = frame.getPixel(w / 2, h / 2);
        int varied = 0;
        int samples = 0;
        java.util.HashSet<Integer> colors = new java.util.HashSet<>();
        for (int gy = 0; gy < 24; gy++) {
            int y = (int) (h * (0.12 + 0.73 * (gy + 0.5) / 24.0));
            for (int gx = 0; gx < 16; gx++) {
                int x = (int) (w * (0.04 + 0.92 * (gx + 0.5) / 16.0));
                int color = frame.getPixel(x, y);
                colors.add(color);
                int delta = Math.abs(android.graphics.Color.red(color) - android.graphics.Color.red(baseline))
                        + Math.abs(android.graphics.Color.green(color) - android.graphics.Color.green(baseline))
                        + Math.abs(android.graphics.Color.blue(color) - android.graphics.Color.blue(baseline));
                if (delta >= 24) varied++;
                samples++;
            }
        }
        return colors.size() >= 18 && varied >= samples / 20;
    }

    private View focusedSurface(MainActivity activity, String surface) {
        boolean about = "about".equals(surface);
        boolean showing = activity.activeAboutDialog != null && activity.activeAboutDialog.isShowing();
        if (about != showing) return null;
        android.view.Window window = about ? activity.activeAboutDialog.getWindow() : activity.getWindow();
        if (window == null) return null;
        View root = window.getDecorView();
        return root.isShown() && root.hasWindowFocus() ? root : null;
    }

    private boolean surfaceStillFocused(ActivityScenario<MainActivity> scenario, String surface) {
        boolean[] focused = {false};
        scenario.onActivity(activity -> focused[0] = focusedSurface(activity, surface) != null);
        return focused[0];
    }

    // Keep the strict frame requirement; distinguish why it was not met.
    private String awaitSurfaceFrame(ActivityScenario<MainActivity> scenario, String surface)
            throws InterruptedException {
        CountDownLatch committed = new CountDownLatch(1);
        String[] readiness = {"focus-missing"};
        android.view.ViewTreeObserver[] observer = {null};
        Runnable callback = committed::countDown;
        scenario.onActivity(activity -> {
            View root = focusedSurface(activity, surface);
            if (root == null) return;
            if (!root.isHardwareAccelerated()) {
                readiness[0] = "not-hardware-accelerated";
                return;
            }
            // Visible hierarchy alone is not compositor evidence.
            observer[0] = root.getViewTreeObserver();
            observer[0].registerFrameCommitCallback(callback);
            readiness[0] = "registered";
            root.invalidate();
        });
        if (!"registered".equals(readiness[0])) return readiness[0];
        if (!committed.await(1200, TimeUnit.MILLISECONDS)) {
            // Do not accumulate abandoned one-shot callbacks on retries.
            scenario.onActivity(activity -> {
                if (observer[0] != null && observer[0].isAlive())
                    observer[0].unregisterFrameCommitCallback(callback);
            });
            return "frame-callback-timeout";
        }
        Thread.sleep(150L);
        return surfaceStillFocused(scenario, surface) ? "ready" : "focus-lost-after-frame";
    }

    private boolean differentContent(Bitmap left, Bitmap right) {
        if (left.getWidth() != right.getWidth() || left.getHeight() != right.getHeight())
            return false;
        int changed = 0;
        int samples = 0;
        for (int gy = 0; gy < 24; gy++) {
            int y = (int) (left.getHeight() * (0.12 + 0.73 * (gy + 0.5) / 24.0));
            for (int gx = 0; gx < 16; gx++) {
                int x = (int) (left.getWidth() * (0.04 + 0.92 * (gx + 0.5) / 16.0));
                int a = left.getPixel(x, y), b = right.getPixel(x, y);
                int delta = Math.abs(android.graphics.Color.red(a) - android.graphics.Color.red(b))
                        + Math.abs(android.graphics.Color.green(a) - android.graphics.Color.green(b))
                        + Math.abs(android.graphics.Color.blue(a) - android.graphics.Color.blue(b));
                if (delta >= 36) changed++;
                samples++;
            }
        }
        // Clock/status-bar changes or a handful of animated pixels do not
        // constitute a second app surface.
        return changed >= samples / 20;
    }

    private Bitmap screenshot(ActivityScenario<MainActivity> scenario, String surface,
                              String label, Bitmap previousSurface) throws Exception {
        Bitmap frame = null;
        java.util.Map<String, Integer> rejected = new java.util.LinkedHashMap<>();
        int captures = 0;
        for (int attempt = 0; attempt < 12; attempt++) {
            InstrumentationRegistry.getInstrumentation().waitForIdleSync();
            String reason = awaitSurfaceFrame(scenario, surface);
            if (!"ready".equals(reason)) {
                rejected.merge(reason, 1, Integer::sum);
                Thread.sleep(350L);
                continue;
            }
            captures++;
            Bitmap candidate = InstrumentationRegistry.getInstrumentation()
                    .getUiAutomation().takeScreenshot();
            if (candidate == null) reason = "null-screenshot";
            else if (!hasRealAppPixels(candidate)) reason = "flat-or-insufficient-app-pixels";
            else if (!surfaceStillFocused(scenario, surface)) reason = "focus-lost-after-capture";
            else if (previousSurface != null && !differentContent(previousSurface, candidate))
                reason = "same-content-as-previous-surface";
            else {
                frame = candidate;
                break;
            }
            rejected.merge(reason, 1, Integer::sum);
            if (candidate != null) candidate.recycle();
            Thread.sleep(350L);
        }
        assertNotNull("Emulator never rendered distinct focused " + surface
                + " app pixels; attempts=12 actual-compositor-captures=" + captures
                + " rejection-reasons=" + rejected + (frame == null ? "; " + focusedWindowDiagnostic() : ""), frame);
        String viewport = InstrumentationRegistry.getArguments().getString("viewport", "unknown");
        File dir = new File(InstrumentationRegistry.getInstrumentation().getTargetContext()
                .getFilesDir(), "igc-ui-capture");
        assertTrue("Screenshot directory unavailable", dir.isDirectory() || dir.mkdirs());
        File target = new File(dir, surface + "-" + viewport + "-" + label + ".png");
        try(FileOutputStream out = new FileOutputStream(target)) {
            assertTrue("PNG compression failed", frame.compress(Bitmap.CompressFormat.PNG,100,out));
        }
        assertTrue("Screenshot contains no pixels", target.length()>3000);
        return frame;
    }

    private void assertHome(ActivityScenario<MainActivity> scenario) {
        InstrumentationRegistry.getInstrumentation().waitForIdleSync();
        scenario.onActivity(activity -> {
                MaterialToolbar bar = activity.findViewById(R.id.toolbar);
                requireVisibleView(bar,"Home toolbar",190,70);
                requireVisibleView(activity.findViewById(R.id.bottomNav),"Home nav",190,75);
                requireVisibleView(activity.findViewById(R.id.globalStatus),"Home status",150,20);
                requireVisibleView(activity.findViewById(R.id.content),"Home workspace",190,180);
                requireVisibleView(activity.findViewById(R.id.appBrandTitle),"App title",100,20);
                assertTrue("App title changed", "Instagram Cleaner Pro".contentEquals(
                        ((TextView) activity.findViewById(R.id.appBrandTitle)).getText()));
                View aboutButton = activity.findViewById(R.id.headerAboutButton);
                requireVisibleView(aboutButton,"About permanent top action",95,65);
                assertTrue("About control must be clickable",aboutButton.isClickable());
                requireVisibleView(activity.findViewById(R.id.headerSyncButton),"Sync global action",60,60);
        });
    }

    @Test
    public void realHomeRendersNavigationAndWorkspace() throws Exception {
        try(ActivityScenario<MainActivity> scenario = ActivityScenario.launch(MainActivity.class)) {
            assertHome(scenario);
            // A status/navigation-bar change is not another surface.
            Bitmap first = Bitmap.createBitmap(100, 200, Bitmap.Config.ARGB_8888);
            Bitmap second = first.copy(Bitmap.Config.ARGB_8888, true);
            second.setPixel(50, 3, android.graphics.Color.WHITE);
            assertTrue("Status-only pixels must not count as a distinct surface", !differentContent(first, second));
            second.eraseColor(android.graphics.Color.WHITE);
            assertTrue("Different app content must be detected", differentContent(first, second));
            first.recycle();
            second.recycle();
        }
    }

    @Test
    public void realAboutHasVisibleAuthorStudioAndReachableSocials() throws Exception {
        try(ActivityScenario<MainActivity> scenario = ActivityScenario.launch(MainActivity.class)) {
            // Capture both surfaces in the SAME activity, in the actual
            // Home -> About transition, independent of JUnit method order.
            assertHome(scenario);
            Bitmap homeFrame = screenshot(scenario,"home","initial",null);
            try {
            scenario.onActivity(activity -> {
                View aboutButton = activity.findViewById(R.id.headerAboutButton);
                requireVisibleView(aboutButton,"About action before opening",95,65);
                assertTrue("Could not click real About button",aboutButton.performClick());
            });
            InstrumentationRegistry.getInstrumentation().waitForIdleSync();
            scenario.onActivity(activity -> {
                assertNotNull("No native About dialog",activity.activeAboutDialog);
                assertNotNull("Dialog has no window",activity.activeAboutDialog.getWindow());
                View dialog = activity.activeAboutDialog.getWindow().getDecorView();

                Rect app = requireVisibleView(dialog.findViewById(R.id.aboutProductImage),
                        "App logo",130,105);
                Rect studio = requireVisibleView(dialog.findViewById(R.id.aboutStudioImage),
                        "Michel's Lab logo",150,100);
                assertTrue("App/studio marks must be side by side",app.right < studio.left + 25);
                assertTrue("App/studio marks vertically misaligned",
                        Math.abs(app.centerY()-studio.centerY()) < 50);

                Rect dev = requireVisibleView(dialog.findViewById(R.id.aboutDeveloperName),
                        "Developer name",190,28);
                assertEquals("Michel Armando Duarte Flores",
                        ((TextView)dialog.findViewById(R.id.aboutDeveloperName)).getText().toString());
                assertTrue("Developer information must be below both brand marks",
                        dev.top > Math.min(app.bottom,studio.bottom)-4);
                requireVisibleView(dialog.findViewById(R.id.aboutStudioLabel),"Studio name",90,18);
                requireVisibleView(dialog.findViewById(R.id.aboutStudioSlogan),"Studio slogan",80,17);

                Rect portrait = requireVisibleView(dialog.findViewById(R.id.aboutPortraitImage),
                        "Full author portrait",190,320);
                assertTrue("Portrait must appear below developer name",
                        portrait.top >= dev.bottom-8);
                for(String id : new String[]{"aboutInstagram","aboutFacebook","aboutLinkedin","aboutGithub","aboutEmail"}) {
                    int res = activity.getResources().getIdentifier(id,"id",activity.getPackageName());
                    assertTrue("Missing canonical social resource: "+id,res!=0);
                    Rect social = requireVisibleView(dialog.findViewById(res),id,140,66);
                    assertTrue("Social links must be beside, not under a tiny portrait: "+id,
                            social.left >= portrait.right-10);
                }
                MaterialToolbar toolbar = activity.findViewById(R.id.toolbar);
                assertNotNull("Native toolbar missing", toolbar);
                assertEquals("Obsolete adaptive/Advanced tools menu must be absent", 0,
                        toolbar.getMenu().size());
                assertNotNull("About must remain in native chrome",
                        activity.findViewById(R.id.headerAboutButton));
                assertNotNull("Sync must remain in native chrome",
                        activity.findViewById(R.id.headerSyncButton));
            });
            // All three About sections have already been proven visible on
            // the same physical dialog. One real complete-dialog screenshot
            // captures the honest UI state; three consecutive duplicate
            // frames are not independent visual evidence.
            Bitmap aboutFrame = screenshot(scenario,"about","complete",homeFrame);
            aboutFrame.recycle();
            } finally {
                homeFrame.recycle();
            }
        }
    }
}
