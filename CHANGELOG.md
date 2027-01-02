# Changelog

## 0.7.13 — 2027-01-02
- Built on the newest Morphe versions (automatic): patcher 2.10.0, smali 3f70846653, plugin 2.4.0 (Morphe CLI 2.10.0).
  Before: patcher 2.9.2, smali a68ae1212f, plugin 2.3.1. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.12 — 2026-12-28
- Built on the newest Morphe versions (automatic): patcher 2.9.2, smali a68ae1212f, plugin 2.3.1 (Morphe CLI 2.9.0).
  Before: patcher 2.9.1, smali a68ae1212f, plugin 2.3.1. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.11 — 2026-12-21
- Built on the newest Morphe versions (automatic): patcher 2.9.1, smali a68ae1212f, plugin 2.3.1 (Morphe CLI 2.8.0).
  Before: patcher 2.9.0, smali a68ae1212f, plugin 2.3.1. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.10 — 2026-12-14
- Built on the newest Morphe versions (automatic): patcher 2.9.0, smali a68ae1212f, plugin 2.3.1 (Morphe CLI 2.7.0).
  Before: patcher 2.9.0, smali a68ae1212f, plugin 2.3.0. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.9 — 2026-12-12
- Built on the newest Morphe versions (automatic): patcher 2.9.0, smali a68ae1212f, plugin 2.3.0 (Morphe CLI 2.7.0).
  Before: patcher 2.8.2, smali a68ae1212f, plugin 2.2.0. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.8 — 2026-12-05
- Built on the newest Morphe versions (automatic): patcher 2.8.2, smali a68ae1212f, plugin 2.2.0 (Morphe CLI 2.6.3).
  Before: patcher 2.8.2, smali a68ae1212f, plugin 2.1.2. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.7 — 2026-12-04
- Built on the newest Morphe versions (automatic): patcher 2.8.2, smali a68ae1212f, plugin 2.1.2 (Morphe CLI 2.6.3).
  Before: patcher 2.8.1, smali aee934e659, plugin 2.1.2. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.6 — 2026-12-03
- Built on the newest Morphe versions (automatic): patcher 2.8.1, smali aee934e659, plugin 2.1.2 (Morphe CLI 2.6.2).
  Before: patcher 2.7.0, smali aee934e659, plugin 2.1.2. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.5 — 2026-11-30
- Built on the newest Morphe versions (automatic): patcher 2.7.0, smali aee934e659, plugin 2.1.2 (Morphe CLI 2.5.0).
  Before: patcher 2.6.0, smali 5a5249e22f, plugin 2.1.2. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.4 — 2026-11-26
- Built on the newest Morphe versions (automatic): patcher 2.6.0, smali 5a5249e22f, plugin 2.1.2 (Morphe CLI 2.4.0).
  Before: patcher 2.5.0, smali 5eaff5a2c9, plugin 2.1.2. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.3 — 2026-11-25
- Built on the newest Morphe versions (automatic): patcher 2.5.0, smali 5eaff5a2c9, plugin 2.1.2 (Morphe CLI 2.3.0).
  Before: patcher 1.11.0, smali d856bad65f, plugin 1.3.4. No change to the patches themselves.
- Tested before release on the current Stremio apps, patched as morphe-builder does: every patch applied,
  with no warning about an older Morphe Patcher.

## 0.7.2
- Nothing runs in the background any more. Stremio keeps its player (paused) when the viewer goes to another app, so a
  play's session went on behind the other app: questions held at the addon, new versions downloaded and swapped in, and
  the drawing, delay and watchdog timers on the main thread, for as long as Stremio stayed in memory. Now the session
  waits while the player's screen is stopped: no new question is sent and no timer runs (a question already on its way
  may still finish; what it brings is drawn, with its notice, when the screen comes back). A delay adjustment not sent yet is sent
  once when the screen goes away. When the viewer comes back the session goes on where it was: the time away does not
  count against a question's limits, the subtitle on screen is asked about at once, and the drawing starts again. A
  player screen closed for good ends the session.
- A search for Stremio's subtitle delay that found nothing is not run again for 10 s (it walks the player's objects).
- Tested on a phone with Stremio for Android TV 1.12.1 (the Clone and the Replacement) and Stremio for phones 2.5.1:
  every earlier check, plus leaving for another app for 70 s mid-play (no question sent while away; on return the
  version made meanwhile is fetched at once).

## 0.7.1
- The viewer's own timing on Stremio for phones: its subtitle menu is a bottom sheet in a window of its own, so neither the
  remote's BACK nor a change of views reached the patch, and the delay was sent only when the viewer left the player. The
  player's window getting the focus back now counts as the menu closing too (BACK, a tap outside the sheet or a swipe
  down all give it back): the delay is sent once, right then. Nothing else changes; on Android TV the menus stay inside
  the player's window and BACK works as in 0.7.0.
- Tested on a phone with Stremio for Android TV 1.12.1 (the Clone and the Replacement) and Stremio for phones 2.5.1.

## 0.7.0
- The viewer's own timing: while one of the addon's subtitles is selected, Stremio's subtitle delay is watched; when the
  viewer has finished adjusting it — the delay control closes (fewer views on screen than at the first press) or the play
  ends — the delay is sent ONCE to the addon (`POST <base>/patch/v1/delay`), never on every press. The addon's answer may
  bring a corrected version that already includes the delay (`includesDelayMs`): it is drawn net of Stremio's own delay
  where that delay is still set (no double shift, the screen does not move), and as it is on a device that starts at 0.
- The addon's notice in the addon's style: `toastStyle` (opacity, side, height at the subtitles or the top, appear / stay /
  fade times, text size, width, margins, corners, colours) is drawn as a small box over the player; a `stop` answer may
  carry the notice too (the addon says it has finished). Without a style the system toast is used as before.
- Caps `delay,toast2` announce both; an addon that does not know them answers as before.
- Stremio for Android TV draws its menus with Compose inside the player's one view, so closing the delay bar changes no
  Android view: the patch watches the remote's BACK (it closes only the bar) through a wrapper of the window's callback —
  every call passed on unchanged, nothing consumed. The "fewer views on screen" signal stays for apps with views of
  their own; the end of the play and another subtitle picked still send a change not yet sent.
- Stremio's delay is read rounded to the millisecond (it is kept in microseconds). Stremio itself holds +1.0 s from ten 0.1 s steps as 999 ms; that is what it applies, and what the patch reports.
- Tested on a phone running Stremio for Android TV 1.12.1: version swaps, notices, right-to-left lines and the delay as
  before; the notice in the addon's style; the delay sent once on BACK, the corrected version drawn with no double shift.

## 0.6.0
- Stremio for Android TV 1.12.0 is supported. 1.12.0 shrinks and renames Media3 with R8 (`Player`, `MediaItem`, `Cue`,
  `PlayerView`… get short names that change with every release), so the extension no longer names any Media3 class: it
  reaches Media3 through one bridge class (`M3`) whose stand-in methods the patch writes when patching, from the app's own
  members found by their structure, never their names. The rest is read by reflection on field types. The same patch
  still applies to Android TV 1.11.3 and the phone app 2.4.0.
- The subtitle-address hook moved from `SubtitleConfiguration.Builder(Uri)` (inlined away in 1.12.0) to the end of the
  `SubtitleConfiguration` constructor: only its Uri is set again (`&ssp=1` on the one improving entry).
- A picked subtitle is matched by its source number in the track id ("2:" = the second side-loaded subtitle) for every
  app; player events reach the patch through a proxy listener; the playback speed is measured from the player's clock.
  `bufferingAfterSwap` in the report is no longer measured (always 0).
- The subtitle delay is read from 1.12.0's renderer too (its one long field, µs).
- Stand-in addon: `TOAST="text"` sends a swap notice (default none).
- Tested on the A50 with Stremio TV 1.12.0 (temporary account, nothing spent): the stand-in's one entry processing →
  versions 1, 2, 3 drawn on the video clock; toast shown when the addon sends one and none when it sends `""`; right-to-left
  lines in Stremio's own drawing and in ours; a +2 s Stremio subtitle delay moved our drawn lines by 2 s (TV 1.12.0 and phone 2.4.0). End to end with the real addon's code offline (stored Toy
  Story 5 run, every outgoing connection refused): `ssp=1` → processing file in 4 ms → version ready → swapped 465 ms after
  ready, lines on time. Patched without errors: TV 1.12.0, TV 1.11.3, phone 2.4.0.

## 0.5.0
- The questions about the addon's own entries carry the address of the video that is playing (header
  `X-Subsense-Stream`, caps `link`): the addon reads the exact stream the viewer plays. Sent only to the addon whose
  subtitle asks, never in an address, never logged; read on the main thread from Media3's current media item.
- New Media3 hook, `MediaItem.SubtitleConfiguration.Builder(Uri)`: the one improving entry (`/1.srt?u=1`) is loaded
  with `&ssp=1`, so the addon answers Stremio's own fetch at once with its processing file and the app swaps it later.
  Every other subtitle address is left as it is.
- The processing line `تتم معالجة الترجمة الآن` is recognised.
- Tested on the A50 with Stremio TV 1.11.3 (temporary account, stand-in video, the addon's own code offline, nothing
  spent): the marked fetch got the processing file in 3 ms and the line showed; every question carried the exact video
  address played; version 1 replaced the line when it was ready and its Arabic lines showed.

## 0.4.1
- Stremio's phone app (2.4.0, same package `com.stremio.one`, same Media3 player as Android TV) is supported. The phone
  app adds addon subtitles with no id, so "Subtitle auto-refresh" could not tell which addon subtitle was picked and
  never asked the addon. A picked track is now also matched by its place: Media3 puts each side-loaded subtitle's source
  number in front of its track id ("2:" = the second subtitle). The TV app (which names its subtitles) is matched as
  before. A text track that matches nothing is logged.
- morphe-builder publishes a third APK, a phone copy that installs beside the original Stremio
  (`com.stremio.one.subs.phone`, "Stremio Subs"). The patches work in the ExoPlayer player only (the phone app's default).
- Tested on an Android 11 phone (Stremio 2.4.0 phone app, temporary account, stand-in addon, nothing spent): one entry
  picked while processing → versions 1, 2 and 3 drawn on time with no buffering; a normal Arabic file shows its dash on
  the right and its "?" on the left.

## 0.4.0
- New patch "Right-to-left subtitle lines": Arabic and Hebrew subtitle lines are laid out right to left, so their
  punctuation shows on the right side. At the start of `SubtitleView.setCues` (Media3, the same hook as before)
  Stremio's left-to-right mark is dropped and every right-to-left line is wrapped in a right-to-left embedding, which
  Media3's own left-to-right wrapping at draw time keeps. Nothing of Stremio's own code is read.
- Tested on an Android 11 phone with Stremio TV 1.11.3: a normal Arabic file showed its dash and question mark on the
  left before and on the right after; files that already carry the embedding look the same with and without the patch.
- `tools/patch.sh` applies the new patch.

## 0.3.1
- Stand-in addon (test only, no app change): a question asked before Stremio's own fetch is answered waits for that
  fetch, like the addon (D77 fix), so Stremio's copy is never swapped for itself.
- The addon's `"toast": ""` now always means no notice, also for the first version drawn over the processing file (0.3.0
  still showed its own notice there). An addon that names no toast keeps the notice for that first swap.
- Tested on the A50 with the stand-in addon: a processing file with no visible text (only its tag), versions 1 → 2 → 3
  swapped with no notice; a subtitle already finished when played: one question, answered "nothing new", no swap.

## 0.3.0
- One subtitle that improves over time: an addon can offer one entry and replace it with each better version while the
  viewer watches — as many versions as the addon's answers say (`version` only goes up, `more`, `nextBy`, `plan`).
- Each upgrade is switched in at a gap between lines (`swap.gapMs`, or after `swap.maxWaitMs`), silently unless the
  addon names a notice; the first version over Stremio's own copy also waits for a gap.
- A promised version that never comes ends cleanly: the addon's `stop`, an expired promise, or an hour with no new
  version — what is drawn stays.
- Questions carry `caps`, `have`, `showing` and `pos` (where the viewer is), and the generic answer can name a
  question to follow (`ask`); older addons and older apps keep protocol 1.
- After a drawing failure, the newest version in memory is drawn again (a few times at most) instead of leaving
  Stremio's older copy; a passing failure of the generic question on one of the addon's own entries is retried.
- Reports: each swap with its version, counted when it is drawn; entries still upgrading; the addon's plan.
- Tested: a JVM harness for the versions protocol (N = 1, 2, 3, 5, 8 versions, stop, silent addon, follow, gaps,
  leave/reopen) and on the A50: 3 and 5 versions, a promised version that never came, and an addon gone silent.

## 0.2.1
- Leaving a video ends its questions at once: an open request is closed and nothing queued is sent any more, so quick
  leave/reopen never makes a new play wait behind an old one.
- One scheduled question per subtitle at a time (switching subtitles back and forth no longer starts extra ones).
- An addon is only ever asked about its own subtitles, and the play's report only goes to the addon that was asked.
- A finished subtitle that happens to contain the word "processing" is no longer mistaken for the processing file; an
  unusable file is retried with a growing pause instead of at the addon's pace; an unheld "wait" is never asked faster
  than every 3 s.
- The addon's "stop", an unknown job (404) and the 45-minute give-up now hold for the rest of the play.
- The drawing survives the device sleeping while paused; after a hand-back the downloaded file is drawn again (no new
  download, no second toast); no toast while Stremio is in the background.
- The report carries no addresses or paths in its error text, and its ready-to-screen time is measured from the
  addon's "ready". It only carries what concerns the addon that receives it.
- A 404 stops the questions only when it is the protocol's own `{"subsense":1, "op":"stop"}`; any other 404 (an addon
  without the question route) keeps the file fallback.
- Emptying an unrelated PlayerView no longer ends the play's session; an `<i>` opened at the end of a line carries on.
- Tested: a JVM harness (106 checks) and the A50: 20 quick leave/reopen plays no longer delay the next play (232 s
  before, 6 ms now), a held question closes ~1 s after leaving, nothing is left in memory after a play, and one real
  play swapped a real subtitle with no buffering.

## 0.2.0
- The addon drives the swap through one versioned question ("anything to draw instead?"): its processing file names
  the question in an invisible tag, so the patch needs no knowledge of the addon's addresses or wording.
- The "ready?" question is held open by the addon until the file is ready (no polling every few seconds).
- A generic question for any other selected subtitle lets the addon offer a better copy later, without a new patch.
- One small report per play goes back to the addon (versions, hooks seen, swaps, failures), so a broken release is noticed.
- Sturdier drawing: one owner of the screen per play, a watchdog, and on any problem Stremio's own lines come back at once.
- SRT italics kept. Any Stremio for Android TV release is accepted; a release whose hooks no longer match fails to patch.

## 0.1.0
- First version: the finished subtitle replaces a selected "processing" entry during playback, with no reload, and a toast.
