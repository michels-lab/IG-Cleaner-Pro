package com.michelslab.igcleaner;

public final class NativeAccountScopeTest {
    private static void check(boolean ok, String scenario) {
        if (!ok) throw new AssertionError(scenario);
    }

    public static void main(String[] args) {
        NativeAccountScope a = new NativeAccountScope("owner-a@example.invalid", "legacy", 8);
        check(a.matches(true, "OWNER-A@example.invalid", "legacy", 8), "case-insensitive same owner");
        check(!a.matches(true, "owner-b@example.invalid", "legacy", 8), "same legacy key different owner");
        check(!a.matches(true, "owner-a@example.invalid", "ig_other_123", 8), "same owner other profile");
        check(!a.matches(true, "owner-a@example.invalid", "legacy", 10), "A-B-A delayed dialog");
        check(!a.matches(false, "owner-a@example.invalid", "legacy", 8), "signed-out stale action");
        check(!new NativeAccountScope("", "legacy", 8).matches(true, "", "legacy", 8), "empty owner");
        check(!new NativeAccountScope("owner-a@example.invalid", "", 8).matches(true, "owner-a@example.invalid", "", 8), "empty profile");
        check(a.matches(true, "owner-a@example.invalid", "legacy", 8), "ordinary refresh does not invalidate identity epoch");
        System.out.println("NativeAccountScope: 8 scenarios passed");
    }
}
