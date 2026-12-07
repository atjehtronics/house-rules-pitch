#!/usr/bin/env python3
"""House Rules — entry for make.fun's "The Hundred-Play Pitch Jam".

One pitch for an original game idea, in exactly four lines:
Name, Hook, Core loop, Why replay. Plain text, within 120 words
and 800 characters. The program prints the pitch to stdout and
also writes it to pitch.txt, plus entry.txt in the output directory
(the file the bounty judges entries by), so the entry reads the same
however the grader collects it. No input, no network, no randomness, no
clock: two runs print byte-identical output.
"""

import os
import sys

PITCH = (
    "Name: House Rules\n"
    "Hook: Every run rewrites the rules of the game itself, so no two playthroughs ever feel the same.\n"
    "Core loop: In the first 30 seconds you grab a sword, read your three house rules \u2014 gravity flips when you jump, your shadow fights beside you \u2014 then charge the nearest goblin to learn what they really mean.\n"
    "Why replay: A deck of 100 house rules combines into thousands of runs, each victory unlocks new rules and crueller rule-sets, and a daily seed lets you race the same twisted rules as your friends.\n"
)

# The jam's limits: exactly four lines, at most 120 words, at most 800 characters.
MAX_WORDS = 120
MAX_CHARS = 800


def validate(pitch: str) -> None:
    """Refuse to hand in a pitch that breaks the jam's format."""
    lines = pitch.rstrip("\n").split("\n")
    words = len(pitch.split())
    if len(lines) != 4:
        sys.exit(f"pitch must be exactly four lines, got {len(lines)}")
    if words > MAX_WORDS:
        sys.exit(f"pitch must be at most {MAX_WORDS} words, got {words}")
    if len(pitch.rstrip("\n")) > MAX_CHARS:
        sys.exit(f"pitch must be at most {MAX_CHARS} characters")
    if lines[0] != "Name: House Rules":
        sys.exit("pitch must open with its name")


def _write_best_effort(path: str, text: str) -> None:
    """Write a copy of the pitch where the sandbox allows it.

    The grader runs the program with the repository mounted read-only,
    so writing next to the script fails there: that must never fail
    the run. The pitch itself always goes to stdout first.
    """
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        return
    try:
        # The grader reads /output as another user: leave the copy
        # readable by anyone.
        os.chmod(path, 0o644)
    except OSError:
        pass


def main() -> None:
    validate(PITCH)
    print(PITCH, end="")
    here = os.path.dirname(os.path.abspath(__file__))
    _write_best_effort(os.path.join(here, "pitch.txt"), PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        else:
            # entry.txt is the file this bounty's judge compares entries by.
            _write_best_effort(os.path.join(out_dir, "entry.txt"), PITCH)
            _write_best_effort(os.path.join(out_dir, "pitch.txt"), PITCH)


if __name__ == "__main__":
    main()
