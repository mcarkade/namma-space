package org.nammaspace.capture;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import java.util.TreeSet;
import java.util.UUID;

/** A video and its logs share a stem, even if recording stopped before the MP4 opened. */
final class SavedTakes {
    private static final String[] SUFFIXES = {".mp4", "_poses.csv", "_marks.csv", "_meta.json",
            "_meta.json.bak", "_meta.json.new", "_sections.csv"};

    static String[] names(File dir) {
        Set<String> names = new TreeSet<>();
        File[] files = dir == null ? null : dir.listFiles();
        if (files != null) for (File file : files) {
            if (!file.isFile()) continue;
            String filename = file.getName();
            for (String suffix : SUFFIXES) {
                if (!filename.endsWith(suffix)) continue;
                String name = filename.substring(0, filename.length() - suffix.length());
                if (TakeName.valid(name)) names.add(name);
                break;
            }
        }
        return names.toArray(new String[0]);
    }

    static List<File> files(File dir, String name) {
        if (!TakeName.valid(name)) throw new IllegalArgumentException("Invalid take name");
        List<File> files = new ArrayList<>();
        for (String suffix : SUFFIXES) {
            File file = new File(dir, name + suffix);
            if (file.isFile()) files.add(file);
        }
        return files;
    }

    static File archive(File dir, String name) throws IOException {
        return moveTake(dir, name, new File(dir.getParentFile(), "archive"));
    }

    // The first build used owner-only temp folders. Rehouse those takes for USB backup.
    static void migrateTempArchives(File captures) throws IOException {
        File root = new File(captures.getParentFile(), "archive");
        File[] old = root.listFiles(f -> f.isDirectory() && f.getName().matches("R.+-[0-9]+"));
        if (old == null) return;
        for (File dir : old) {
            String[] names = names(dir);
            if (names.length != 1 || !dir.getName().startsWith(names[0] + "-")) continue;
            moveTake(dir, names[0], root);
            Files.delete(dir.toPath());
        }
    }

    private static File moveTake(File dir, String name, File root) throws IOException {
        List<File> files = files(dir, name);
        if (files.isEmpty()) throw new IOException("Take no longer exists");
        Files.createDirectories(root.toPath());
        File dest = Files.createDirectory(root.toPath().resolve(name + "-v" + UUID.randomUUID().toString().replace("-", ""))).toFile();
        List<File> moved = new ArrayList<>();
        try {
            for (File file : files) {
                Files.move(file.toPath(), dest.toPath().resolve(file.getName()));
                moved.add(file);
            }
        } catch (IOException e) {
            for (File file : moved) {
                try {
                    Files.move(dest.toPath().resolve(file.getName()), file.toPath());
                } catch (IOException rollback) {
                    throw new IOException("Check both captures and archive/" + dest.getName(), rollback);
                }
            }
            throw e;
        }
        return dest;
    }
}
