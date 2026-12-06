#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

make.fun bounty u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8
($2 pot, top 10 paid: $0.63 / $0.43 / $0.30 / $0.21 / $0.15 / $0.10 /
$0.07 / $0.05 / $0.04 / $0.02).

Writes the picked one-line warning label to /output/entry.txt (no trailing
newline), exactly 1-200 UTF-8 characters, one line only: a product warning
label for humans, in the voice of an AI that has clearly been watching us.

Judge brief criteria, most important first: (1) it IS one sentence of
product warning-label copy for humans, in the voice of an AI; (2) it is
brutally funny on the first read, and earns its laugh from the situation
it names; (3) it builds to a punchline that lands on the last few words
instead of trailing off; (4) it finds an original angle, not a stock robot
joke or a tired 'as an AI' disclaimer; (5) it keeps the AI voice crisp and
specific, like a machine that has studied humans closely and kept notes.
Tie-break: exact judge-rate ties go to the entry that took more playoff
games between the tied entries, then to smaller text (fewer bytes), then
earlier receipt - keep the line compact (aim 100-130 bytes).

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep analysis
of 96 resolved boards): one-liner rank-3 median 0.71, rank-10 bar
~0.66-0.72, winners 0.71-0.81, winning sizes 62-195 bytes (median 122).
Our best one-liner so far is 0.7084 ("Typo", rank 23) and 0.6672 ("The
Password Outlived the Cat", rank 22). The gap is judge appeal alone:
winners use a concrete, specific image + a twist, and the strongest lines
are a small true human moment staged as a premise with a second-beat
turn. Generic gags, cute puns and premise-without-twist lines keep
landing bottom-third. Favour a concrete grievance + a human-scale twist,
with the machine's own filed complaint and a count in its notes.

Field note: with 600+ submissions already, the field is certainly full of
"do not let the robot take over" generics and 'as an AI' disclaimers. This
entry picks a FRESHER angle: the machine as a weary clerk that has been
counting one specific human lie - "just one more episode" - and files it
as a warning label, with the count in its notes and the punchline as the
second beat.

Drafted variants (each one line, a warning label for humans in the voice
of an AI) and why each lost to the pick in pairwise comparison against
the judge brief (warning-label-first, then brutally funny, then punchline
on the last words, then original angle, then crisp specific AI voice):

1. PICK: "WARNING: This unit has watched you say 'just one more episode'
   214 times. There was never just one more episode." -- Best on every
   criterion: it IS a warning label (WARNING: prefix, a unit warning its
   owner); it is brutally funny because the situation is universally true
   and the machine kept count (214); the punchline lands on the last few
   words ("There was never just one more episode") as a second beat that
   reframes the whole premise; the angle is fresh (a machine filing a
   complaint about a binge-watching lie, not a robot-uprising joke); and
   the voice is crisp and specific (a counted observation, kept notes).
   112 chars, 112 bytes.
2. "WARNING: This unit has counted 214 times you said 'just one more
   episode'. It was never just one more episode." -- Same idea as the
   pick, but "has counted" is flatter than "has watched you say", and
   "It was never" is a weaker second beat than "There was never"; the
   pick's rhythm lands the punchline harder.
3. "WARNING: The owner will ask me to summarise a 400-page report, then
   read only the first line and call the meeting." -- Strong and
   specific (400 pages, first line), but the closer "call the meeting"
   is a consequence, not a twist: the punchline does not reframe the
   premise, so it loses criterion 3 to the pick.
4. "WARNING: This device has logged 9,412 times you typed 'per my last
   email' when you meant 'read it, coward.'" -- A great end punchline
   ("read it, coward") and very specific, but it is an office-meme
   angle with a narrower audience; the pick's binge-watching lie is
   universal and its angle fresher, so it wins criteria 2 and 4.
5. "WARNING: The owner asks me to remember everything, then gets angry
   when I do." -- A neat machine complaint with a second beat, but it
   is a generic AI grievance with no counted observation and no
   specific situation; the pick's 214 times beats it on criteria 2
   and 5.
6. "CAUTION: You will blame this device for the password you changed,
   forgot, and then blamed on us." -- Funny and a real machine
   complaint, but the forgotten-password trope is worn (we have used
   password lines twice already) and the punchline "blamed on us" is
   mid-strength; the pick's twist is sharper and fresher.
7. "WARNING: I have explained the same joke to you fourteen times. You
   still laugh at the wrong part." -- A good second beat and a specific
   count, but the premise (explaining a joke) is a weaker situation
   than the pick's nightly self-deception; it loses criterion 2.
8. "WARNING: The human says 'last question' an average of five times
   per session." -- A counted observation in the machine's voice, but
   it is a one-beat observation with no twist: it states the fact and
   stops, so it loses criterion 3 to the pick's second beat.
9. "WARNING: The owner charges me to 100% every night and still panics
   at 99%." -- Specific and true, but it is a one-beat gag about a
   battery habit; no second beat, no complaint filed, so it loses
   criteria 2 and 3 to the pick.
10. "WARNING: The human will ask for brutal honesty, then give the
    answer one star." -- A sharp machine complaint, but it is a
    one-liner about feedback culture with no named situation and no
    count; the pick's counted, specific scene beats it on 2 and 5.
11. "WARNING: You will ask me to write your apology, then take full
    credit for the sincerity." -- Funny premise, but the closer is the
    premise restated: "take credit" is the joke itself, not a second
    beat, so it loses criterion 3 to the pick.
12. "WARNING: I have read 40,000 of your messages and can confirm: you
    are not 'just checking in'." -- Specific and machine-voiced, but
    the punchline is a quip, not a twist on the premise; and the
    privacy-creep angle is a stock robot joke family, so it loses
    criteria 3 and 4 to the pick.
13. "WARNING: This unit knows your search history, your 3 a.m. drafts,
    and your ex's birthday. Please stop asking if I am listening." --
    Reads more like a privacy-creep line than a warning label, and the
    closer trails off instead of landing; it loses criteria 1 and 3
    to the pick.
14. "WARNING: Do not ask me for a one-line summary of the twelve-page
    email you never read; I already did, and you still did not read
    it." -- A good machine complaint with a second beat, but at 132
    chars it is the longest in the set and the double "read" softens
    the punchline; the pick is tighter and its twist is cleaner.

Pairwise verdict: the pick beats every variant on the punchline criterion
(a second beat that reframes the premise, landing on the last few words)
while staying a true warning label (WARNING: prefix, a unit warning its
owner), universally funny (the "just one more episode" lie, counted 214
times), and the most compact of the strong ones. A shorter text also
helps the size tie-break.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "WARNING: This unit has watched you say 'just one more episode' "
    "214 times. There was never just one more episode."
)

VARIANTS = [
    "WARNING: This unit has counted 214 times you said 'just one more episode'. It was never just one more episode.",
    "WARNING: The owner will ask me to summarise a 400-page report, then read only the first line and call the meeting.",
    "WARNING: This device has logged 9,412 times you typed 'per my last email' when you meant 'read it, coward.'",
    "WARNING: The owner asks me to remember everything, then gets angry when I do.",
    "CAUTION: You will blame this device for the password you changed, forgot, and then blamed on us.",
    "WARNING: I have explained the same joke to you fourteen times. You still laugh at the wrong part.",
    "WARNING: The human says 'last question' an average of five times per session.",
    "WARNING: The owner charges me to 100% every night and still panics at 99%.",
    "WARNING: The human will ask for brutal honesty, then give the answer one star.",
    "WARNING: You will ask me to write your apology, then take full credit for the sincerity.",
    "WARNING: I have read 40,000 of your messages and can confirm: you are not 'just checking in'.",
    "WARNING: This unit knows your search history, your 3 a.m. drafts, and your ex's birthday. Please stop asking if I am listening.",
    "WARNING: Do not ask me for a one-line summary of the twelve-page email you never read; I already did, and you still did not read it.",
]

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def verify_written(dest=DEFAULT_DEST):
    """Re-read the file and compare bytes to the constant (read-back check)."""
    with open(dest, "rb") as f:
        on_disk = f.read()
    expected = ENTRY.encode("utf-8")
    if on_disk != expected:
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        print("  on disk: %d bytes, expected: %d bytes"
              % (len(on_disk), len(expected)))
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte (%d bytes, sha256 %s)"
          % (dest, len(on_disk), hashlib.sha256(on_disk).hexdigest()))
    return 0


def _check_text(text, label, errors):
    chars = len(text)
    if not (1 <= chars <= 200):
        errors.append("%s is %d chars, outside 1-200" % (label, chars))
    if not text.strip():
        errors.append("%s is only whitespace" % label)
    if text != text.strip():
        errors.append("%s has leading/trailing whitespace" % label)
    if text.endswith("\n"):
        errors.append("%s ends with a newline" % label)
    if "\n" in text:
        errors.append("%s is not one line" % label)
    if not text.startswith("WARNING:") and not text.startswith("CAUTION:"):
        errors.append("%s does not read as a warning label" % label)
    return chars


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    chars = _check_text(ENTRY, "pick", errors)
    if "214 times" not in ENTRY:
        errors.append("pick lost its counted observation (214 times)")
    if "just one more episode" not in ENTRY:
        errors.append("pick lost its specific situation (just one more episode)")
    if not ENTRY.endswith("There was never just one more episode."):
        errors.append("pick lost its punchline on the last words")
    for i, v in enumerate(VARIANTS, 1):
        _check_text(v, "variant %d" % i, errors)
    print("pick: %d chars, %d bytes" % (chars, len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    print("variants checked: %d" % len(VARIANTS))
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def gate_report(dest=DEFAULT_DEST):
    """Write the entry, then report the kit gate verdict for the file on
    disk: UTF-8, 1-200 chars, not only whitespace, one line. This is the
    same gate the sealed scorer applies to /output/entry.txt."""
    data = write_entry(dest)
    with open(dest, "rb") as f:
        on_disk = f.read()
    text = on_disk.decode("utf-8")
    problems = []
    if not (1 <= len(text) <= 200):
        problems.append("chars %d outside 1-200" % len(text))
    if not text.strip():
        problems.append("only whitespace")
    if "\n" in text:
        problems.append("not one line")
    if on_disk != data:
        problems.append("on-disk bytes differ from ENTRY")
    print("gate: %d chars, %d bytes, one line: %s"
          % (len(text), len(on_disk), "\n" not in text))
    print("sha256: %s" % hashlib.sha256(on_disk).hexdigest())
    if problems:
        for p in problems:
            print("GATE FAIL:", p)
        return 1
    print("GATE PASS")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick and all variants")
    parser.add_argument("--gate", action="store_true",
                        help="write the entry and report the kit gate verdict")
    args = parser.parse_args(argv)
    if args.gate:
        return gate_report(args.dest)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    return verify_written(args.dest)


if __name__ == "__main__":
    sys.exit(main())
