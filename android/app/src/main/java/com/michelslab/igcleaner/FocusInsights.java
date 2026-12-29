package com.michelslab.igcleaner;

import android.content.Context;
import android.text.format.DateFormat;

import org.json.JSONObject;

import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * One source of truth for native Focus context, including frozen Desktop
 * context, the newest synchronized relationship snapshots and review history.
 * Unknown dates/relationships are never manufactured or treated as proof.
 */
final class FocusInsights {
    private FocusInsights() {}

    // -1 means no scoped confirmed review. 0 means confirmed, date unknown.
    // Opening or a review in Followers/Mutuals is not Following evidence.
    static long priorFollowingReviewAt(JSONObject state, String username) {
        if (state == null || username == null) return -1L;
        JSONObject rows = state.optJSONObject("reviewedMeta");
        JSONObject meta = rows == null ? null : rows.optJSONObject(username);
        long at = meta != null && "following".equals(meta.optString("mode"))
                && meta.optLong("reviewedAt", 0L) > 0L ? meta.optLong("reviewedAt") : -1L;
        JSONObject history = state.optJSONObject("profileHistory");
        JSONObject profile = history == null ? null : history.optJSONObject(username);
        org.json.JSONArray events = profile == null ? null : profile.optJSONArray("events");
        for (int i = 0; events != null && i < events.length(); i++) {
            JSONObject e = events.optJSONObject(i);
            if (e == null || !"review".equals(e.optString("event"))) continue;
            JSONObject details = e.optJSONObject("details");
            String kind = details == null ? "" : details.optString("kind", details.optString("section", ""));
            if ("main".equals(kind) || "following".equals(kind) || "manual".equals(kind))
                at = Math.max(at, Math.max(0L, e.optLong("ts", 0L)));
        }
        return at;
    }

    static boolean doubleCheckEligible(JSONObject state, String username, String own,
                                       Map<String, JSONObject> followers, java.util.Set<String> protectedUsers,
                                       long now) {
        if (username == null || !username.matches("[a-z0-9._]{1,30}") || username.equals(own)
                || followers.containsKey(username) || protectedUsers.contains(username)) return false;
        JSONObject evidence = state == null ? null : state.optJSONObject("followersEvidence");
        if (evidence != null && evidence.optBoolean("partial", false)) return false;
        JSONObject snooze = state == null ? null : state.optJSONObject("snooze");
        if (snooze != null && snooze.optLong(username, 0L) > now) return false;
        return priorFollowingReviewAt(state, username) >= 0L;
    }

    static int compareDoubleCheck(boolean aCurrent, long aAt, boolean bCurrent, long bAt) {
        if (aCurrent != bCurrent) return aCurrent ? 1 : -1;
        return Long.compare(aAt > 0 ? aAt : Long.MAX_VALUE, bAt > 0 ? bAt : Long.MAX_VALUE);
    }

    static long timestamp(JSONObject value) {
        return value == null ? 0L : validSeconds(value.optLong("timestamp", 0L));
    }

    static long validSeconds(long value) {
        if (value <= 0L) return 0L;
        if (value > 100000000000L) value /= 1000L;
        long now = System.currentTimeMillis() / 1000L;
        return value > now + 86400L ? 0L : value;
    }

    static String date(Context ctx, long seconds) {
        long ts = validSeconds(seconds);
        if (ts <= 0L) return "No date";
        long days = Math.max(0L, (System.currentTimeMillis() / 1000L - ts) / 86400L);
        String relative;
        if (days == 0L) relative = "today";
        else if (days == 1L) relative = "1 day ago";
        else if (days < 30L) relative = days + " days ago";
        else if (days < 365L) {
            long months = days / 30L;
            relative = months + (months == 1L ? " month ago" : " months ago");
        } else {
            long years = days / 365L;
            relative = years + (years == 1L ? " year ago" : " years ago");
        }
        return DateFormat.getMediumDateFormat(ctx).format(new Date(ts * 1000L)) +
                " · " + relative;
    }

    private static long isoMillis(String iso) {
        if (iso == null || iso.isBlank()) return 0L;
        try {
            long ms = java.time.Instant.parse(iso).toEpochMilli();
            return ms > 0L && ms <= System.currentTimeMillis() ? ms : 0L;
        } catch (Exception ignored) { return 0L; }
    }

    private static String formatMillis(Context ctx, long ms) {
        if (ms <= 0L) return "No date";
        Date value = new Date(ms);
        return DateFormat.getMediumDateFormat(ctx).format(value) +
                " · " + DateFormat.getTimeFormat(ctx).format(value);
    }

    private static String dateTime(Context ctx, String iso) {
        return formatMillis(ctx, isoMillis(iso));
    }

    private static long reviewMillis(long value) {
        if (value <= 0L) return 0L;
        long ms = value < 100000000000L ? value * 1000L : value;
        return ms <= System.currentTimeMillis() ? ms : 0L;
    }

    private static String order(long following, long follower) {
        if (following <= 0L || follower <= 0L) return "";
        if (following == follower) return "You followed each other at the same time";
        long days = Math.abs(following - follower) / 86400L;
        long hours = Math.abs(following - follower) / 3600L;
        String difference = days > 0L ? days + (days == 1L ? " day" : " days")
                : hours > 0L ? hours + (hours == 1L ? " hour" : " hours") : "less than an hour";
        return (following < follower ? "You followed first" : "They followed first") +
                " · difference: " + difference;
    }

    static String detail(Context ctx, JSONObject item, String module,
                         Map<String, JSONObject> following,
                         Map<String, JSONObject> followers,
                         Map<String, JSONObject> pending,
                         JSONObject workspaceState) {
        if (item == null) return "No profile data";
        String user = item.optString("username", "").toLowerCase(Locale.ROOT);
        JSONObject rawContext = item.optJSONObject("context");
        JSONObject row = rawContext == null ? null : rawContext.optJSONObject("row");
        // Legacy rows may omit the handle; explicit mismatches cannot supply dates or risk.
        if (row != null && row.has("username")
                && !user.equals(row.optString("username", "").toLowerCase(Locale.ROOT))) row = null;
        JSONObject followingRecord = following.get(user);
        JSONObject followerRecord = followers.get(user);
        JSONObject pendingRecord = pending.get(user);
        long followingAt = timestamp(followingRecord);
        long followerAt = timestamp(followerRecord);
        long requestAt = timestamp(pendingRecord);

        // Older frozen Desktop batches already embed relationship dates even if
        // a newer snapshot no longer contains the profile.
        boolean frozenFollowing = false, frozenFollower = false, frozenRequest = false;
        if (row != null) {
            if ("pending".equals(module)) {
                if (requestAt == 0L) {
                    // Desktop Pending rows store timestamp; native rows store dateMain.
                    requestAt = validSeconds(row.optLong("timestamp", 0L));
                    if (requestAt == 0L) requestAt = validSeconds(row.optLong("dateMain", 0L));
                    frozenRequest = requestAt > 0L;
                }
            } else if ("main".equals(module) || "review".equals(module)
                    || "followers".equals(module) || "mutual".equals(module)) {
                boolean main = "main".equals(module) || "review".equals(module);
                if (followingAt == 0L) {
                    followingAt = validSeconds(row.optLong(main ? "dateMain" : "dateOther", 0L));
                    frozenFollowing = followingAt > 0L;
                }
                if (followerAt == 0L) {
                    followerAt = validSeconds(row.optLong(main ? "dateOther" : "dateMain", 0L));
                    frozenFollower = followerAt > 0L;
                }
            }
        }
        List<String> lines = new ArrayList<>();
        if ("pending".equals(module)) {
            lines.add("Request sent: " + date(ctx, requestAt) + (frozenRequest ? " (saved batch)" : ""));
        } else {
            lines.add("You followed: " + date(ctx, followingAt) + (frozenFollowing ? " (saved batch)" : ""));
            lines.add("Followed you: " + date(ctx, followerAt) + (frozenFollower ? " (saved batch)" : ""));
            // Never imply a current sequence when one date belongs to another snapshot.
            if (frozenFollowing == frozenFollower) {
                String sequence = order(followingAt, followerAt);
                if (!sequence.isBlank()) lines.add(sequence + (frozenFollowing ? " (saved batch)" : ""));
            } else if (followingAt > 0L && followerAt > 0L) {
                lines.add("Follow order: unknown across different snapshots");
            }
            if (followingRecord != null && followerRecord != null) lines.add("Relationship: mutual (synchronized lists)");
            else if (followingRecord != null) {
                JSONObject evidence = workspaceState == null ? null : workspaceState.optJSONObject("followersEvidence");
                if (evidence == null || !(evidence.opt("partial") instanceof Boolean))
                    lines.add("Relationship: NOT VERIFIED · follower coverage unknown");
                else if (evidence.optBoolean("partial", false))
                    lines.add("Relationship: NOT VERIFIED · absent from partial HTML");
                else lines.add("Relationship: not found in synchronized followers");
            }
            else if (followerRecord != null) lines.add("Relationship: follower (synchronized lists)");
            else lines.add("Current relationship: not verified with available data");
        }

        JSONObject reviewedMeta = workspaceState == null ? null : workspaceState.optJSONObject("reviewedMeta");
        JSONObject pendingMeta = workspaceState == null ? null : workspaceState.optJSONObject("pendingReviewedMeta");
        JSONObject reviews = "pending".equals(module)
                ? (pendingMeta == null ? null : pendingMeta.optJSONObject(user))
                : (reviewedMeta == null ? null : reviewedMeta.optJSONObject(user));
        JSONObject historyMap = workspaceState == null ? null : workspaceState.optJSONObject("profileHistory");
        JSONObject history = historyMap == null ? null : historyMap.optJSONObject(user);

        long metadataReview = reviews == null ? 0L : reviewMillis(reviews.optLong("reviewedAt", 0L));
        String itemReview = item.optString("reviewed_at", "");
        long batchReview = isoMillis(itemReview);
        if (metadataReview > 0L || batchReview > 0L) {
            // Use the newest valid timestamp and its own decision, not a mixed pair.
            boolean metadataIsNewest = metadataReview >= batchReview;
            lines.add("Last review: " + formatMillis(ctx, Math.max(metadataReview, batchReview)));
            String decision = metadataIsNewest
                    ? reviews.optString("decision", reviews.optString("reviewReason", ""))
                    : item.optString("decision", "");
            if (!decision.isBlank()) lines.add("Decision: " + decision);
        } else if (reviews != null || !itemReview.isBlank()) {
            lines.add("Review: recorded timestamp not verified");
        } else {
            lines.add("Review: no confirmed review in available data");
        }

        if (history != null) {
            int opened = history.optInt("opened", 0);
            int reopened = history.optInt("reopened", 0);
            int reviewed = history.optInt("reviewed", 0);
            if (opened > 0 || reopened > 0 || reviewed > 0)
                lines.add("History: " + opened + " opens · " + reopened +
                        " reopens · " + reviewed + " reviews");
            long historicalReview = reviewMillis(history.optLong("lastReviewed", 0L));
            if (historicalReview > Math.max(metadataReview, batchReview))
                lines.add("Last recorded review: " + formatMillis(ctx, historicalReview));
        }
        if (row != null) {
            String riskLevel = switch (row.optString("riskLevel", "").toLowerCase(Locale.ROOT)) {
                case "alto", "alta", "high" -> "High";
                case "medio", "media", "medium" -> "Medium";
                case "bajo", "baja", "low" -> "Low";
                case "critica", "critical" -> "Critical";
                default -> row.optString("riskLevel", "");
            };
            int riskScore = row.optInt("riskScore", -1);
            if (!riskLevel.isBlank())
                lines.add("Calculated risk: " + riskLevel +
                        (riskScore >= 0 ? " · " + riskScore + " points" : ""));
        }
        JSONObject provenance = "pending".equals(module) ? pendingRecord :
                followingRecord != null ? followingRecord : followerRecord;
        if (provenance != null && !provenance.optString("source", "").isBlank())
            lines.add("Export source: " + provenance.optString("source"));
        if (rawContext != null) {
            String historical = rawContext.optString("change", rawContext.optString("history", ""));
            if (!historical.isBlank()) lines.add("Historical change: " + historical);
            String evidence = rawContext.optString("evidence", "");
            if (!evidence.isBlank()) lines.add("Evidence: " + evidence);
            String reason = rawContext.optString("context", rawContext.optString("reason", ""));
            if (!reason.isBlank()) lines.add("Batch reason: " + reason);
            if (rawContext.optBoolean("htmlUnknown", false)
                    || (row != null && row.optBoolean("htmlUnknown", false)))
                lines.add("WARNING: relationship not verified from partial HTML export");
        }
        String status = item.optString("status", "pending");
        if ("opened".equals(status)) lines.add("Focus: opened, awaiting confirmation");
        else if ("reviewed".equals(status)) lines.add("Focus: review confirmed");
        return String.join("\n", lines);
    }

    static String batchHistory(Context ctx, JSONObject batch) {
        if (batch == null) return "No recorded batches";
        String status = batch.optString("status", "");
        String state = switch (status) {
            case "completed" -> "Completed";
            case "active" -> "In progress";
            case "prepared" -> "Prepared";
            case "cancelled" -> "Cancelled";
            case "activity" -> "Activity recorded";
            default -> status;
        };
        String label = batch.optString("label", "");
        int size = batch.optInt("target_size", 0);
        return "Last batch: " + dateTime(ctx, batch.optString("created_at", "")) +
                (label.isBlank() ? "" : " · " + label) +
                (size > 0 ? " · " + size + " profiles" : "") +
                " · " + state +
                " · " + batch.optString("created_device", "unknown device") +
                ("completed".equals(status) ? "\nFinished: " +
                        dateTime(ctx, batch.optString("completed_at", "")) : "");
    }
}
