package com.michelslab.igcleaner;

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

    boolean matches(boolean signedIn, String currentOwner, String currentProfile, long currentEpoch) {
        return signedIn && !owner.isBlank() && !profile.isBlank()
                && owner.equalsIgnoreCase(currentOwner)
                && profile.equals(currentProfile)
                && epoch == currentEpoch;
    }
}
