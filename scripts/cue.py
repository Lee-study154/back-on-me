"""Print an editable cut sheet for one style. All positions are on an absolute clock."""
import argparse
import csv
from fractions import Fraction
from pathlib import Path
import sys

# A new study, eight beats long. The locked film has its own cue points.
STUDIES = {
    "screen": [
        (0, "Read the entire input", "room tone"), (1, "Track the caret", "key attacks"),
        (3, "Return to the margin", "key release"), (4, "Hold on the button", "enter"),
        (5, "Match circle to iris", "scan starts"), (6.5, "Lock second eye", "short tick"),
        (7, "Move into one window", "next voice enters")],
    "cutout": [
        (0, "Find the action word", "word onset"), (.5, "Select the verb", "mouse down"),
        (1.5, "Hold selection", "mouse up"), (2, "Split into six cursors", "flick"),
        (3, "Grab the first of five clips", "tap"), (4.5, "First clip lands", "landing"),
        (5.5, "Release the last clip", "landing"), (6, "Adjust one slider", "soft drag"),
        (7, "Hold the new timeline", "release")],
    "gautam": [
        (0, "Hold the wide shot", "location sound"), (2, "Match action to a letter", "word onset"),
        (3, "Hold one word", "keep room tone"), (4, "Reveal scene in letter counter", "J-cut"),
        (5.5, "Open the counter", "voice comes forward"), (7, "Land on the live shot", "room tone")],
    "jordan": [
        (0, "Register a paper edge", "paper"), (1, "Wake the icon", "tick"),
        (2, "Turn one page", "page turn"), (3, "Change the action", "quiet tick"),
        (4, "Collect the pages", "thump"), (5.5, "Push towards title", "paper slide"),
        (7, "Keep one stroke", "air")],
    "industry": [
        (0, "Read the first mark", "downbeat"), (2, "Match axis", "kick"),
        (3, "Change scale", "bass"), (4, "Cut on motion", "kick"),
        (4.5, "Cut closer", "hat"), (5, "Reveal the next mark", "snare"),
        (6, "Let the shot breathe", "tail"), (7.5, "Carry a reflection", "record click")],
    "grid": [
        (0, "Hold one continuous shot", "original voice"), (1, "Push into glasses", "room tone"),
        (2, "Divide without shifting", "scan"), (3, "Reveal the first action", "noun"),
        (4, "Replace four cells", "quiet ticks"), (6, "Introduce the reply", "J-cut"),
        (6.5, "Clear eight cells", "short ratchet"), (7, "Enter the remaining cell", "second voice")],
    "ink": [
        (0, "Find the leading edge", "pickup"), (.5, "Press the first stroke", "first syllable"),
        (2, "Compress to a baseline", "breath"), (2.5, "Turn the line into a word", "next syllable"),
        (4, "Write the final word", "held note"), (6, "Lift the tip", "brush release"),
        (7, "Reveal dots under ink", "decay")],
    "ending": [
        (0, "Show the draft", "key taps"), (1, "Erase line by line", "backspace"),
        (2.5, "Keep the field empty", "silence"), (3, "Type a shorter wish", "key taps"),
        (5, "Hold unsent", "silence"), (5.25, "Blink once", "silence"),
        (6.25, "Blink twice", "silence"), (7, "Tear and recover", "static"),
        (7.5, "Close to a point", "power down")],
}


def nearest(value):
    """Round positive rational time to the nearest integer, with ties up."""
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def cues(style, bpm=128, fps=30, start=0, rate=48000, beats=8):
    for step, action, sound in STUDIES[style] + [(8, "Out (exclusive)", "")]:
        beat = Fraction(step) * beats / 8
        time = Fraction(start) + beat * 60 / bpm
        yield str(beat), nearest(time * fps), nearest(time * rate), f"{float(time):.6f}", action, sound


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("style", choices=STUDIES)
    parser.add_argument("--bpm", type=Fraction, default=128)
    parser.add_argument("--fps", type=Fraction, default=30, help="e.g. 30 or 30000/1001")
    parser.add_argument("--start", type=Fraction, default=0, help="first beat in seconds")
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--beats", type=int, default=8, help="scale this study to N beats")
    parser.add_argument("-o", "--output", type=Path, help="new CSV path, defaults to stdout")
    args = parser.parse_args()
    if args.start < 0 or min(args.bpm, args.fps, args.rate, args.beats) <= 0:
        parser.error("start must be nonnegative and the other time parameters must be positive")
    rows = list(cues(args.style, args.bpm, args.fps, args.start, args.rate, args.beats))
    if any(a[1] >= b[1] for a, b in zip(rows, rows[1:])):
        parser.error("two cues share a frame, increase --beats or --fps")
    stream = sys.stdout
    if args.output:
        try:
            stream = args.output.open('x', encoding='utf-8', newline='')
        except OSError as exc:
            parser.error(str(exc))
    try:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["beat", "frame", "sample", "seconds", "action", "sound"])
        writer.writerows(rows)
    finally:
        if args.output:
            stream.close()


if __name__ == "__main__":
    main()
