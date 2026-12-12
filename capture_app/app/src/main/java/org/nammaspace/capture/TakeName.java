package org.nammaspace.capture;

import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Use the same adjacent floors and staircase letters as pipeline/folders.py. */
final class TakeName {
    private static final String FLOOR = "(?:GF|FF|SF|TF|0*[1-9][0-9]*F|B0*[1-9][0-9]*)";
    private static final String LABEL = "[A-Za-z0-9]+(?:[_-][A-Za-z0-9]+)*";
    private static final Pattern NAME = Pattern.compile(
            "R[0-9]+_(?:Stairs[A-Z]?_(" + FLOOR + ")-(" + FLOOR + ")(?:_" + LABEL + ")?|"
                    + FLOOR + "_" + LABEL + ")", Pattern.CASE_INSENSITIVE);

    static boolean valid(String name) {
        Matcher m = NAME.matcher(name);
        if (name.length() > 100 || !m.matches()) return false;
        if (m.group(1) == null) return true;
        try {
            return Math.abs(level(m.group(1)) - level(m.group(2))) == 1;
        } catch (NumberFormatException e) {
            return false;
        }
    }

    private static long level(String code) {
        String c = code.toUpperCase(Locale.ROOT);
        switch (c) {
            case "GF": return 0;
            case "FF": return 1;
            case "SF": return 2;
            case "TF": return 3;
            default: return c.startsWith("B") ? -Integer.parseInt(c.substring(1))
                    : Integer.parseInt(c.substring(0, c.length() - 1));
        }
    }
}
