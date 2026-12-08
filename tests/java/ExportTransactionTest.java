package com.michelslab.igcleaner;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.OutputStream;
import java.util.Arrays;

/** Executes the same transaction used by both Android download destinations, without Android dependencies. */
public final class ExportTransactionTest {
    private static final byte[] PAYLOAD = {0, 1, -1, 7};
    private static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }

    private static final class Destination implements ExportTransaction.Destination {
        final ByteArrayOutputStream captured = new ByteArrayOutputStream();
        final String failAt;
        boolean closed, published, aborted;
        boolean cleanupFailure;
        Destination(String failAt) { this.failAt = failAt; }
        @Override public OutputStream open() throws IOException {
            if ("open".equals(failAt)) throw new IOException("open");
            if ("null".equals(failAt)) return null;
            return new OutputStream() {
                @Override public void write(int b) throws IOException {
                    captured.write(b);
                    if ("write".equals(failAt)) throw new IOException("write");
                }
                @Override public void flush() throws IOException {
                    if ("flush".equals(failAt)) throw new IOException("flush");
                }
                @Override public void close() throws IOException {
                    closed = true;
                    if ("close".equals(failAt)) throw new IOException("close");
                }
            };
        }
        @Override public void publish() throws IOException {
            check(closed, "publication before close");
            if ("publish".equals(failAt)) throw new IOException("publish");
            if ("runtime".equals(failAt)) throw new SecurityException("runtime");
            published = true;
        }
        @Override public void abort() throws IOException {
            aborted = true;
            if (cleanupFailure) throw new IOException("cleanup");
        }
    }

    public static void main(String[] args) throws IOException {
        Destination ok = new Destination("");
        ExportTransaction.write(PAYLOAD, ok);
        check(ok.published && ok.closed && !ok.aborted, "successful export not committed");
        check(Arrays.equals(PAYLOAD, ok.captured.toByteArray()), "payload changed");
        for (String phase : new String[]{"open", "null", "write", "flush", "close", "publish", "runtime"}) {
            Destination broken = new Destination(phase);
            try {
                ExportTransaction.write(PAYLOAD, broken);
                throw new AssertionError("failure reported as success: " + phase);
            } catch (IOException | SecurityException expected) {
                check(broken.aborted && !broken.published, "failure not quarantined: " + phase);
            }
        }
        Destination broken = new Destination("write");
        broken.cleanupFailure = true;
        try {
            ExportTransaction.write(PAYLOAD, broken);
            throw new AssertionError("cleanup failure hidden");
        } catch (IOException expected) {
            check("write".equals(expected.getMessage()) && expected.getSuppressed().length == 1,
                    "cleanup replaced original error");
        }
        System.out.println("ExportTransaction: 9 scenarios passed");
    }
}
