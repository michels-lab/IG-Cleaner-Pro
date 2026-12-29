package com.michelslab.igcleaner;

import android.content.Context;

import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;

import org.json.JSONArray;
import org.json.JSONObject;
import org.junit.Test;
import org.junit.runner.RunWith;

import java.util.HashMap;
import java.util.Map;

import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

@RunWith(AndroidJUnit4.class)
public final class FocusInsightsTest {
    private final Context ctx = InstrumentationRegistry.getInstrumentation().getTargetContext();

    @Test
    public void followingAndFollowerDatesHaveCorrectDirectionAndHistory() throws Exception {
        JSONObject item = new JSONObject().put("username", "alpha")
                .put("context", new JSONObject().put("context", "Revisar relación"));
        Map<String, JSONObject> following = new HashMap<>();
        Map<String, JSONObject> followers = new HashMap<>();
        following.put("alpha", new JSONObject().put("timestamp", 1730000000L));
        followers.put("alpha", new JSONObject().put("timestamp", 1731000000L));
        JSONObject state = new JSONObject()
                .put("reviewedMeta", new JSONObject()
                        .put("alpha", new JSONObject()
                                .put("reviewedAt", 1735000000000L)
                                .put("reviewReason", "keep")))
                .put("profileHistory", new JSONObject()
                        .put("alpha", new JSONObject().put("opened", 2)
                                .put("reviewed", 1)));
        String detail = FocusInsights.detail(ctx, item, "main", following, followers,
                new HashMap<>(), state);
        assertTrue(detail.contains("You followed: "));
        assertTrue(detail.contains("Followed you: "));
        assertTrue(detail.contains("ago"));
        assertTrue(detail.contains("You followed first"));
        assertTrue(detail.contains("Last review:"));
        assertTrue(detail.contains("Decision: keep"));
        assertTrue(detail.contains("2 opens"));
        assertTrue(detail.contains("Revisar relación"));
    }

    @Test
    public void oldDesktopBatchDatesSurviveNewSnapshotAndUnknownsStayUnknown() throws Exception {
        JSONObject cx = new JSONObject().put("row",
                new JSONObject().put("dateMain", 1731000000L)
                        .put("dateOther", 1730000000L));
        JSONObject old = new JSONObject().put("username", "alpha")
                .put("context", cx);
        String date = FocusInsights.detail(ctx, old, "mutual",
                new HashMap<>(), new HashMap<>(), new HashMap<>(), new JSONObject());
        assertTrue(date.contains("You followed: "));
        assertTrue(date.contains("Followed you: "));
        assertTrue(date.contains("You followed first"));
        assertTrue(date.contains("(saved batch)"));

        Map<String, JSONObject> currentFollowing = new HashMap<>();
        currentFollowing.put("alpha", new JSONObject().put("timestamp", 1730000000L));
        String mixed = FocusInsights.detail(ctx, old, "mutual", currentFollowing,
                new HashMap<>(), new HashMap<>(), new JSONObject());
        assertTrue(mixed.contains("Follow order: unknown across different snapshots"));
        assertFalse(mixed.contains("You followed first"));
        assertTrue(mixed.contains("follower coverage unknown"));
        JSONObject malformedCoverage = new JSONObject().put("followersEvidence", new JSONObject());
        assertTrue(FocusInsights.detail(ctx, old, "mutual", currentFollowing,
                new HashMap<>(), new HashMap<>(), malformedCoverage).contains("follower coverage unknown"));
        JSONObject foreign = new JSONObject().put("username", "alpha").put("context",
                new JSONObject().put("row", new JSONObject().put("username", "other")
                        .put("dateMain", 1731000000L).put("dateOther", 1730000000L)));
        String foreignDetail = FocusInsights.detail(ctx, foreign, "mutual", new HashMap<>(),
                new HashMap<>(), new HashMap<>(), new JSONObject());
        assertTrue(foreignDetail.contains("You followed: No date"));
        assertFalse(foreignDetail.contains("(saved batch)"));

        JSONObject missing = new JSONObject().put("username", "beta");
        String unknown = FocusInsights.detail(ctx, missing, "main",
                new HashMap<>(), new HashMap<>(), new HashMap<>(), new JSONObject());
        assertTrue(unknown.contains("You followed: No date"));
        assertTrue(unknown.contains("Followed you: No date"));
        assertTrue(unknown.contains("not verified"));
        assertFalse(unknown.contains("1970"));
        assertFalse(unknown.contains("You followed first"));
        Map<String, JSONObject> partialFollowing = new HashMap<>();
        partialFollowing.put("beta", new JSONObject().put("timestamp", 1730000000L));
        JSONObject partialState = new JSONObject().put("followersEvidence",
                new JSONObject().put("partial", true));
        String partial = FocusInsights.detail(ctx, missing, "main", partialFollowing,
                new HashMap<>(), new HashMap<>(), partialState);
        assertTrue("Partial HTML absence is not verified no-follow-back",
                partial.contains("NOT VERIFIED"));
    }

    @Test
    public void pendingAndLastBatchUseOwnDatesAndSourceDevice() throws Exception {
        Map<String, JSONObject> pending = new HashMap<>();
        pending.put("request", new JSONObject().put("timestamp", 1730000000L));
        String detail = FocusInsights.detail(ctx,
                new JSONObject().put("username", "request"), "pending",
                new HashMap<>(), new HashMap<>(), pending, new JSONObject());
        assertTrue(detail.contains("Request sent: "));
        assertFalse(detail.contains("You followed:"));
        JSONObject oldPending = new JSONObject().put("username", "request").put("context",
                new JSONObject().put("row", new JSONObject().put("timestamp", 1730000000L)
                        .put("dateMain", 0L)));
        String recovered = FocusInsights.detail(ctx, oldPending, "pending",
                new HashMap<>(), new HashMap<>(), new HashMap<>(), new JSONObject());
        assertTrue(recovered.contains("(saved batch)"));
        assertFalse(recovered.contains("No date"));
        JSONObject future = new JSONObject().put("username", "request").put("context",
                new JSONObject().put("row", new JSONObject().put("timestamp", Long.MAX_VALUE)));
        String invalid = FocusInsights.detail(ctx, future, "pending", new HashMap<>(),
                new HashMap<>(), new HashMap<>(), new JSONObject());
        assertTrue(invalid.contains("Request sent: No date"));
        assertFalse(invalid.contains("(saved batch)"));
        JSONObject futureReview = new JSONObject().put("pendingReviewedMeta",
                new JSONObject().put("request", new JSONObject().put("reviewedAt", Long.MAX_VALUE)));
        String invalidReview = FocusInsights.detail(ctx, oldPending, "pending", new HashMap<>(),
                new HashMap<>(), new HashMap<>(), futureReview);
        assertFalse(invalidReview.contains("Last review:"));
        assertTrue(invalidReview.contains("recorded timestamp not verified"));
        JSONObject invalidIso = new JSONObject().put("username", "request")
                .put("reviewed_at", "invalid").put("decision", "cancel");
        String invalidIsoDetail = FocusInsights.detail(ctx, invalidIso, "pending", new HashMap<>(),
                new HashMap<>(), new HashMap<>(), new JSONObject());
        assertTrue(invalidIsoDetail.contains("recorded timestamp not verified"));
        assertFalse(invalidIsoDetail.contains("Decision: cancel"));
        JSONObject newerBatch = new JSONObject().put("username", "request")
                .put("reviewed_at", "2026-10-08T14:30:00Z").put("decision", "keep");
        JSONObject olderReview = new JSONObject().put("pendingReviewedMeta",
                new JSONObject().put("request", new JSONObject().put("reviewedAt", 1735000000000L)
                        .put("decision", "cancel")));
        String newest = FocusInsights.detail(ctx, newerBatch, "pending", new HashMap<>(),
                new HashMap<>(), new HashMap<>(), olderReview);
        assertTrue(newest.contains("Decision: keep"));
        assertFalse(newest.contains("Decision: cancel"));

        JSONObject batch = new JSONObject().put("created_at", "2026-10-07T14:30:00Z")
                .put("completed_at", "2026-10-08T14:30:00Z")
                .put("status", "completed")
                .put("target_size", 30)
                .put("created_device", "desktop");
        String history = FocusInsights.batchHistory(ctx, batch);
        assertTrue(history.contains("Last batch:"));
        assertTrue(history.contains("30 profiles"));
        assertTrue(history.contains("Completed"));
        assertTrue(history.contains("desktop"));
        assertTrue(history.contains("Finished:"));
        String desktopEvent = FocusInsights.batchHistory(ctx,
                new JSONObject().put("status","activity")
                        .put("label","Double Check 30 · Review")
                        .put("created_device","desktop")
                        .put("created_at","2026-10-08T14:30:00Z"));
        assertTrue(desktopEvent.contains("Double Check 30"));
        assertTrue(desktopEvent.contains("Activity recorded"));
        assertFalse(desktopEvent.contains("0 profiles"));
    }
    @Test
    public void doubleCheckRequiresFollowingConfirmationAndPrioritizesStaleThenOldest() throws Exception {
        JSONObject state = new JSONObject().put("reviewedMeta", new JSONObject()
                .put("checked", new JSONObject().put("mode","following").put("reviewedAt",200L))
                .put("other", new JSONObject().put("mode","followers").put("reviewedAt",100L)))
                .put("profileHistory", new JSONObject()
                        .put("opened", new JSONObject().put("events", new JSONArray().put(
                                new JSONObject().put("event","open").put("details",new JSONObject().put("kind","main")))))
                        .put("stale", new JSONObject().put("events", new JSONArray().put(
                                new JSONObject().put("event","review").put("ts",300L).put("details",new JSONObject().put("kind","main"))))));
        Map<String, JSONObject> followers = new HashMap<>();
        java.util.Set<String> protectedUsers = new java.util.HashSet<>();
        assertTrue(FocusInsights.doubleCheckEligible(state,"checked","self",followers,protectedUsers,1000L));
        assertTrue(FocusInsights.doubleCheckEligible(state,"stale","self",followers,protectedUsers,1000L));
        for (String user : new String[]{"fresh","opened","other","self"})
            assertFalse(FocusInsights.doubleCheckEligible(state,user,"self",followers,protectedUsers,1000L));
        assertTrue(FocusInsights.compareDoubleCheck(false,300L,true,100L)<0);
        assertTrue(FocusInsights.compareDoubleCheck(true,100L,true,200L)<0);
        state.put("followersEvidence",new JSONObject().put("partial",true));
        assertFalse(FocusInsights.doubleCheckEligible(state,"checked","self",followers,protectedUsers,1000L));
    }
}
