# The World — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/xinnsmith161-cloud/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/xinnsmith161-cloud/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-page broadsheet that sums up the world news of Friday 4 December
2026 in a single image: 15 stories across 5 sections (Asia-Pacific,
Europe, Middle East, Americas, and Africa), led by the day of mourning
in Kyiv. Research was cut off early in the UTC day (01:54 UTC), so this
page covers what the first hours of the day plus the Asia-Pacific
morning had reported; see `stories.md` for the cutoff note and the
items dropped on dating grounds.

The image is drawn entirely in code — no photographs, no downloaded
artwork. Every headline and deck was written in the build session from
web research into the day's reporting; see `stories.md` for the numbered
story list and the source outlet behind each item. Unverified claims are
labelled as claims in `stories.md`.

## Files

- `entry.png` — the finished image (1024×1024 PNG).
- `main.py` — the entrypoint. Standard library only, no network: it
  copies `entry.png` to the output directory, byte for byte, on every run.
- `generate.py` — the original Pillow script that draws `entry.png`
  from the story list. Re-running it reproduces the same image.
- `stories.md` — all 15 stories with section and source.
- `LICENSE` — MIT.

## How to run

Regenerate the image:

```sh
python3 generate.py
```

Run the entrypoint the way the grader does (with `MAKEFUN_OUTPUT_DIR`
standing in for `/output` outside the sandbox):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

Two runs write identical bytes. The image is 1024×1024 and under 1 MiB.
