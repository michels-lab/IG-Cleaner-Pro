package com.michelslab.igcleaner;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.Locale;

/** Immutable authorization context for a native account operation, not a credential. */
final class NativeAccountScope {
    final String owner;
    final String profile;
    private final long epoch;

    NativeAccountScope(String owner, String profile, long epoch) {
        this.owner = owner == null ? "" : owner;
        this.profile = profile == null ? "" : profile;
        this.epoch = epoch;
    }

    /** v2 local preference namespace. Never consume the old unbound 32-bit hash. */
    static String storageOwnerKey(String email) {
        String normalized = email == null ? "" : email.trim().toLowerCase(Locale.ROOT);
        if (normalized.isEmpty()) throw new IllegalArgumentException("Select an IG Cleaner account first.");
        try {
            byte[] digest = MessageDigest.getInstance("SHA-256").digest(normalized.getBytes(StandardCharsets.UTF_8));
            StringBuilder key = new StringBuilder("v2_");
            for (byte value : digest) {
                key.append(Character.forDigit((value & 0xff) >>> 4, 16));
                key.append(Character.forDigit(value & 0x0f, 16));
            }
            return key.toString();
        } catch (NoSuchAlgorithmException impossible) {
            throw new IllegalStateException("SHA-256 is unavailable", impossible);
        }
    }

    static String storageWorkspaceKey(String email, String profile) {
        if (profile == null || !profile.matches("(legacy|ig_[a-z0-9_-]{8,64})"))
            throw new IllegalArgumentException("Invalid Instagram profile scope");
        return storageOwnerKey(email) + "_" + profile;
    }

    boolean matches(boolean signedIn, String currentOwner, String currentProfile, long currentEpoch) {
        return signedIn && !owner.isBlank() && !profile.isBlank()
                && owner.equalsIgnoreCase(currentOwner)
                && profile.equals(currentProfile)
                && epoch == currentEpoch;
    }
}
