# How to Make Madam Moiselle Perfume

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/arwin0204/madam-moiselle-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/arwin0204/madam-moiselle-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

**Prize:** $2 (1st place $0.64)

## Entry

`main.py` writes one short DIY recipe — an original "inspired by" recreation of the Madam Moiselle scent from its public notes — to `/output/entry.txt` (279 characters, within the 1–280 gate):

> Madam Moiselle: to 100ml ethanol add drops: top: orange 3, mandarin 2, bergamot 2, orange blossom 2; heart: Turkish rose 3, jasmine 2, ylang ylang 2, mimosa 1; base: patchouli 2, white musk 2, vanilla 1, vetiver 1, tonka 1, opoponax 1. Rest 4 weeks, shake daily. Patch-test skin.

The recipe covers all three scent layers (top, heart, base), gives drop proportions per note, a 4-week maceration with daily shaking, and a patch-test safety note. The ethanol is perfumer's alcohol (the carrier for the essential oils); use skin-safe, cosmetic-grade oils only, keep the blend away from eyes, and stop use if irritation appears. The commercial formula is proprietary; this is a home recreation only.

## Run

```sh
python3 main.py
```

Deterministic: a single constant string, no randomness, no time, no network, no external input. Two runs produce byte-identical `entry.txt` (verified by sha256).

---

Entered on [make.fun](https://make.fun/?ref=arwin0204)
