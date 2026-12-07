package app.subsense.stremio;

import android.util.Log;

import java.lang.reflect.Constructor;
import java.lang.reflect.Method;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * TEST ONLY ("Supporter test" patch, off by default, never in a published app). Makes Stremio's core see the logged-in
 * account as a supporter, so Stremio 1.14's automatic subtitle sync runs on a test account:
 * - the stored profile is read with the user's premium_expire set to 2100-01-01 (the core reads the profile once, at start);
 * - the action that pulls the real user from Stremio's API (which would put the real date back) is dropped.
 * Nothing is written to Stremio's servers by this class. Any failure leaves the value exactly as it came.
 */
public final class SupporterTest {
    private static final String TAG = "SubsSupporter";
    private static final String FAKE = "2100-01-01T00:00:00Z";
    private static final Pattern PREMIUM = Pattern.compile("(\"premium_expire\"\\s*:\\s*)(null|\"[^\"]*\")");

    private SupporterTest() {
    }

    /** Storage.get(key) result: for "profile", the same JSON with premium_expire in 2100. */
    public static Object onStorageGet(String key, Object result) {
        if (!"profile".equals(key) || result == null) return result;
        try {
            Method getValue = result.getClass().getMethod("getValue");
            Object value = getValue.invoke(result);
            if (!(value instanceof String)) return result;
            String json = (String) value;
            Matcher m = PREMIUM.matcher(json);
            if (!m.find()) {
                Log.i(TAG, "profile read: no premium_expire (not logged in?)");
                return result;
            }
            String was = m.group(2);
            String patched = m.replaceFirst(Matcher.quoteReplacement(m.group(1) + "\"" + FAKE + "\""));
            Constructor<?> ok = result.getClass().getConstructor(Object.class);
            Log.i(TAG, "profile read: premium_expire " + was + " -> \"" + FAKE + "\"");
            return ok.newInstance(patched);
        } catch (Throwable t) {
            Log.w(TAG, "profile read left as it was: " + t);
            return result;
        }
    }

    private static Method getCtx;
    private static Method getPull;

    /** The player actions the app sends (test diagnostics): video params (with or without a signature) and auto-sync. */
    private static void logPlayer(Object action) {
        try {
            Object type = action.getClass().getMethod("getType").invoke(action);
            if (type == null || !type.getClass().getName().endsWith("$Player")) return;
            Object player = type.getClass().getMethod("getValue").invoke(type);
            Object args = player.getClass().getMethod("getArgs").invoke(player);
            if (args == null) return;
            String name = args.getClass().getSimpleName();
            String s = String.valueOf(args);
            if (name.contains("VideoParams")) {
                Log.i(TAG, "player action " + name + ": signature " + (s.contains("embeddedSubtitleSignature=v1.") ? "present" : "absent"));
            } else if (name.contains("Supporter") || name.contains("StreamState") || name.contains("Load")) {
                Log.i(TAG, "player action " + name + ": " + (s.length() > 400 ? s.substring(0, 400) : s));
            }
        } catch (Throwable t) {
            Log.w(TAG, "player action log failed: " + t);
        }
    }

    /** Core.dispatch(action, field): null = drop the action (only PullUserFromApi). */
    public static Object onDispatch(Object action) {
        logPlayer(action);
        try {
            if (getCtx == null) getCtx = action.getClass().getMethod("getCtx");
            Object ctx = getCtx.invoke(action);
            if (ctx == null) return action;
            if (getPull == null) getPull = ctx.getClass().getMethod("getPullUserFromApi");
            if (getPull.invoke(ctx) != null) {
                Log.i(TAG, "dropped PullUserFromApi (keeps the supporter date for the test)");
                return null;
            }
        } catch (Throwable t) {
            Log.w(TAG, "dispatch check failed: " + t);
        }
        return action;
    }
}
