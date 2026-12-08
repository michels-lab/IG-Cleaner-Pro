package com.michelslab.igcleaner;

import java.io.IOException;
import java.io.OutputStream;
import java.util.Objects;

/** Shared fail-closed boundary for native exports. Never reports success before close and publish. */
final class ExportTransaction {
    interface Destination {
        OutputStream open() throws IOException;
        void publish() throws IOException;
        void abort() throws IOException;
    }

    private ExportTransaction() {}

    static void write(byte[] bytes, Destination destination) throws IOException {
        Objects.requireNonNull(destination, "destination");
        try {
            Objects.requireNonNull(bytes, "bytes");
            try (OutputStream stream = destination.open()) {
                if (stream == null) throw new IOException("Could not open the download.");
                stream.write(bytes);
                stream.flush();
            }
            destination.publish();
        } catch (IOException | RuntimeException failure) {
            try {
                destination.abort();
            } catch (IOException | RuntimeException cleanup) {
                if (cleanup != failure) failure.addSuppressed(cleanup);
            }
            throw failure;
        }
    }
}
