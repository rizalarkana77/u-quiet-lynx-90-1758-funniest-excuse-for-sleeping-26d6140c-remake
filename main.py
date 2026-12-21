#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm (remake entry).

Writes exactly one short line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, else /output, else local output/) and prints it.
The excuse is the whole entry: half-asleep, believable, specific.
"""

import os

# Why this excuse: everyone has lived the false-awakening morning.
# The alarm really did ring, the routine really did feel completed,
# and the coffee really did taste earned -- none of it happened.
# The punchline lands because dream-me, the only witness, is also
# the one who finally notices the clock. It is short enough to
# mutter half asleep, specific enough to picture, and honest in
# the one way that matters: the sleeper genuinely believed he
# was already up. No neighbor, no broken phone, no act of God --
# just a brain that clocked in early and forgot to tell the body.
EXCUSE = (
    "Sorry, I heard it, got up, made coffee in my dream, drank it, "
    "and only woke up when dream-me asked why I was still late."
)


def validate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError(f"excuse must be 1-140 chars, got {len(text)}")
    if text != text.strip() or "\n" in text:
        raise ValueError("excuse must be one line with no padding")
    text.encode("utf-8")
    return len(text)


def output_path():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    count = validate(EXCUSE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)
    print(f"excuse saved ({count} chars) -> {path}")


if __name__ == "__main__":
    main()
