#!/usr/bin/env python3
"""House Rules — entry for make.fun's "The Hundred-Play Pitch Jam".

One pitch for an original game idea, in exactly four lines:
Name, Hook, Core loop, Why replay. Plain text, within 120 words
and 800 characters. The program prints the pitch to stdout and
also writes it to pitch.txt, so the entry reads the same however
the grader collects it. No input, no network, no randomness, no
clock: two runs print byte-identical output.
"""

import os

PITCH = (
    "Name: House Rules\n"
    "Hook: Every run rewrites the rules of the game itself, so no two playthroughs ever feel the same.\n"
    "Core loop: In the first 30 seconds you grab a sword, read your three house rules \u2014 gravity flips when you jump, your shadow fights beside you \u2014 then charge the nearest goblin to learn what they really mean.\n"
    "Why replay: A deck of 100 house rules combines into thousands of runs, each victory unlocks new rules and crueller rule-sets, and a daily seed lets you race the same twisted rules as your friends.\n"
)


def main() -> None:
    print(PITCH, end="")
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "pitch.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "pitch.txt"), "w", encoding="utf-8") as f:
            f.write(PITCH)


if __name__ == "__main__":
    main()
