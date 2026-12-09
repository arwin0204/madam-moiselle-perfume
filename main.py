"""Madam Moiselle perfume: a short DIY recipe entry.

Writes one 'inspired by' recreation of the Madam Moiselle scent,
built from its public notes, to /output/entry.txt.
Deterministic: a single constant string, no randomness, no time,
no network, no external input.

Revision: "ethanol" names the carrier precisely (perfumer's alcohol),
"add drops:" reads cleaner than "add, drops", and "Patch-test skin."
states the safety step explicitly.
"""

import os

ENTRY = (
    "Madam Moiselle: to 100ml ethanol add drops: top: orange 3, "
    "mandarin 2, bergamot 2, orange blossom 2; heart: Turkish rose 3, "
    "jasmine 2, ylang ylang 2, mimosa 1; base: patchouli 2, white musk 2, "
    "vanilla 1, vetiver 1, tonka 1, opoponax 1. "
    "Rest 4 weeks, shake daily. Patch-test skin."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
