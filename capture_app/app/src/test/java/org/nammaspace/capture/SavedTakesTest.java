package org.nammaspace.capture;

import static org.junit.Assert.*;

import java.io.File;
import java.nio.file.Files;
import org.junit.Rule;
import org.junit.Test;
import org.junit.rules.TemporaryFolder;

public class SavedTakesTest {
    @Rule public TemporaryFolder root = new TemporaryFolder();

    @Test public void migratesOldArchiveOnceWithoutTouchingTheRetake() throws Exception {
        File dir = root.newFolder("captures");
        File old = root.newFolder("archive", "R01_FF_Corridor-1234");
        String name = "R01_FF_Corridor.mp4";
        Files.write(new File(old, name).toPath(), new byte[]{1});
        Files.write(new File(dir, name).toPath(), new byte[]{2});
        SavedTakes.migrateTempArchives(dir);
        assertFalse(old.exists());
        File migrated = old.getParentFile().listFiles()[0];
        SavedTakes.migrateTempArchives(dir);
        assertArrayEquals(new byte[]{1}, Files.readAllBytes(migrated.toPath().resolve(name)));
        assertArrayEquals(new byte[]{2}, Files.readAllBytes(dir.toPath().resolve(name)));
    }

    @Test public void archiveFreesOnlyTheSelectedNameAndKeepsEarlierVersions() throws Exception {
        File dir = root.newFolder("captures");
        String name = "R01_FF_Corridor";
        File other = new File(dir, name + "Back.mp4");
        assertTrue(other.createNewFile());
        File video = new File(dir, name + ".mp4");
        Files.write(video.toPath(), new byte[]{1, 2, 3});
        for (String suffix : new String[]{"_poses.csv", "_marks.csv", "_meta.json", "_sections.csv"}) {
            assertTrue(new File(dir, name + suffix).createNewFile());
        }
        assertArrayEquals(new String[]{name, name + "Back"}, SavedTakes.names(dir));
        File first = SavedTakes.archive(dir, name);
        assertEquals(5, SavedTakes.files(first, name).size());
        assertArrayEquals(new byte[]{1, 2, 3}, Files.readAllBytes(first.toPath().resolve(video.getName())));
        assertTrue(SavedTakes.files(dir, name).isEmpty());
        assertTrue(other.exists());
        assertTrue(new File(dir, name + "_meta.json.new").createNewFile());
        File second = SavedTakes.archive(dir, name);
        assertNotEquals(first, second);
        assertEquals(1, SavedTakes.files(second, name).size());
        assertArrayEquals(new String[]{name + "Back"}, SavedTakes.names(dir));
    }
}
