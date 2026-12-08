package com.michelslab.igcleaner;

import android.content.ContentResolver;
import android.content.ContentUris;
import android.database.Cursor;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import androidx.test.core.app.ActivityScenario;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
import org.junit.Test;
import org.junit.runner.RunWith;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.atomic.AtomicReference;
import static org.junit.Assert.*;

/** Uses only synthetic, uniquely named files in the installed debug app. */
@RunWith(AndroidJUnit4.class)
public final class NativeExportTest {
    private static final String RELATIVE_PATH = Environment.DIRECTORY_DOWNLOADS + "/IG Cleaner/";

    private static String export(MainActivity activity, String name, byte[] bytes) throws Exception {
        Method method = MainActivity.class.getDeclaredMethod("saveBytesToDownloads",
                String.class, String.class, byte[].class);
        method.setAccessible(true);
        try {
            return (String) method.invoke(activity, name, "application/octet-stream", bytes);
        } catch (InvocationTargetException error) {
            Throwable cause = error.getCause();
            if (cause instanceof Exception) throw (Exception) cause;
            throw error;
        }
    }

    private static List<Uri> rows(ContentResolver resolver, String prefix) {
        List<Uri> result = new ArrayList<>();
        // UUID-only fixture prefix avoids matching or touching any real export.
        String selection = MediaStore.Downloads.RELATIVE_PATH + "=? AND " + MediaStore.Downloads.DISPLAY_NAME + " LIKE ?";
        String[] args = {RELATIVE_PATH, prefix + "%"};
        String[] projection = {MediaStore.Downloads._ID};
        Cursor queried;
        if (Build.VERSION.SDK_INT >= 30) {
            Bundle query = new Bundle();
            query.putString(ContentResolver.QUERY_ARG_SQL_SELECTION, selection);
            query.putStringArray(ContentResolver.QUERY_ARG_SQL_SELECTION_ARGS, args);
            query.putInt(MediaStore.QUERY_ARG_MATCH_PENDING, MediaStore.MATCH_INCLUDE);
            queried = resolver.query(MediaStore.Downloads.EXTERNAL_CONTENT_URI, projection, query, null);
        } else {
            queried = resolver.query(MediaStore.setIncludePending(MediaStore.Downloads.EXTERNAL_CONTENT_URI),
                    projection, selection, args, null);
        }
        try (Cursor cursor = queried) {
            assertNotNull("Downloads query unavailable", cursor);
            while (cursor.moveToNext()) result.add(ContentUris.withAppendedId(
                    MediaStore.Downloads.EXTERNAL_CONTENT_URI, cursor.getLong(0)));
        }
        return result;
    }

    private static byte[] read(ContentResolver resolver, String name) throws Exception {
        try (Cursor cursor = resolver.query(MediaStore.Downloads.EXTERNAL_CONTENT_URI,
                new String[]{MediaStore.Downloads._ID, MediaStore.Downloads.IS_PENDING},
                MediaStore.Downloads.RELATIVE_PATH + "=? AND " + MediaStore.Downloads.DISPLAY_NAME + "=?",
                new String[]{RELATIVE_PATH, name}, null)) {
            assertNotNull(cursor);
            assertTrue("Published download missing", cursor.moveToFirst());
            assertEquals("Download still pending", 0, cursor.getInt(1));
            Uri uri = ContentUris.withAppendedId(MediaStore.Downloads.EXTERNAL_CONTENT_URI, cursor.getLong(0));
            assertFalse("Ambiguous published name", cursor.moveToNext());
            try (InputStream in = resolver.openInputStream(uri);
                 ByteArrayOutputStream out = new ByteArrayOutputStream()) {
                assertNotNull(in);
                byte[] buffer = new byte[128];
                for (int n; (n = in.read(buffer)) != -1;) out.write(buffer, 0, n);
                return out.toByteArray();
            }
        }
    }

    @Test public void nativeExportsPublishExactBytesWithoutOverwritingAndCleanFailedRows() throws Exception {
        // The installed CI emulator uses API 35; API 26–28 is covered by the JDK
        // transaction tests and remains a distinct device-validation requirement.
        assertTrue("MediaStore export acceptance requires API 29+", Build.VERSION.SDK_INT >= 29);
        ContentResolver resolver = InstrumentationRegistry.getInstrumentation()
                .getTargetContext().getContentResolver();
        String prefix = "igcqa" + UUID.randomUUID().toString().replace("-", "");
        String name = prefix + ".bin";
        byte[] first = {1, 2, -1};
        byte[] second = {4, 5, 6, 7};
        AtomicReference<String> a = new AtomicReference<>(), b = new AtomicReference<>();
        AtomicReference<Throwable> failure = new AtomicReference<>();
        try (ActivityScenario<MainActivity> scenario = ActivityScenario.launch(MainActivity.class)) {
            scenario.onActivity(activity -> {
                try {
                    a.set(export(activity, name, first));
                    b.set(export(activity, name, second));
                    try {
                        export(activity, prefix + "failure.bin", null);
                        throw new AssertionError("null payload was reported as success");
                    } catch (NullPointerException expected) {
                        // The production transaction must remove its pending row.
                    }
                } catch (Throwable error) {
                    failure.set(error);
                }
            });
            if (failure.get() != null) throw new AssertionError("Native export failed", failure.get());
            assertNotNull(a.get());
            assertNotNull(b.get());
            assertTrue(a.get().startsWith(RELATIVE_PATH));
            assertTrue(b.get().startsWith(RELATIVE_PATH));
            assertNotEquals("Duplicate name overwrote a previous export", a.get(), b.get());
            assertArrayEquals(first, read(resolver, a.get().substring(RELATIVE_PATH.length())));
            assertArrayEquals(second, read(resolver, b.get().substring(RELATIVE_PATH.length())));
            assertTrue("failed export left a row", rows(resolver, prefix + "failure").isEmpty());
            assertEquals("Exactly two published synthetic exports expected", 2, rows(resolver, prefix).size());
        } finally {
            for (Uri uri : rows(resolver, prefix)) resolver.delete(uri, null, null);
        }
        assertTrue("Synthetic fixture cleanup failed", rows(resolver, prefix).isEmpty());
    }
}
