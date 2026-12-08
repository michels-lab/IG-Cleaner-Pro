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

    private static String dateTime(Context ctx, String iso) {
        if (iso == null || iso.isBlank()) return "No date";
        try {
            Date value = Date.from(java.time.Instant.parse(iso));
            if (!validReviewTime(value.getTime())) return "No date";
            return DateFormat.getMediumDateFormat(ctx).format(value) +
                    " · " + DateFormat.getTimeFormat(ctx).format(value);
        } catch (Exception ignored) { return "No date"; }
    }

    private static boolean validReviewTime(long value) {
        return value > 0L && validSeconds(value) > 0L;
    }

    private static String dateTimeMillis(Context ctx, long milliseconds) {
        if (!validReviewTime(milliseconds)) return "No date";
        long ms = milliseconds < 100000000000L ? milliseconds * 1000L : milliseconds;
        Date value = new Date(ms);
        return DateFormat.getMediumDateFormat(ctx).format(value) +
                " · " + DateFormat.getTimeFormat(ctx).format(value);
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
                if (evidence == null)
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

        if (reviews != null && validReviewTime(reviews.optLong("reviewedAt", 0L))) {
            lines.add("Last review: " + dateTimeMillis(ctx, reviews.optLong("reviewedAt", 0L)));
            String decision = reviews.optString("decision", reviews.optString("reviewReason", ""));
            if (!decision.isBlank()) lines.add("Decision: " + decision);
        } else if (!item.optString("reviewed_at", "").isBlank()) {
            lines.add("Last review: " + dateTime(ctx, item.optString("reviewed_at", "")));
            if (!item.optString("decision", "").isBlank())
                lines.add("Decision: " + item.optString("decision"));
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
            if (reviews == null && validReviewTime(history.optLong("lastReviewed", 0L)))
                lines.add("Last recorded review: " +
                        dateTimeMillis(ctx, history.optLong("lastReviewed", 0L)));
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
