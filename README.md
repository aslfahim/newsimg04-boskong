# Manifest of a Day — the world in cargo, 4 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261204-blue)](https://make.fun/c/news-image-20261204)

Entry for the [make.fun bounty "Sum up 4 December's world news in one image"](https://make.fun/c/news-image-20261204) (news-image-20261204, $100, 50 paid places).

## The image

A container port at dusk. Forty shipping containers — one story each,
labelled with a port code (the place) and a container number — sit under
gantry cranes, and a cargo-manifest table along the bottom lists the
day's cargo by continent. Header: **MANIFEST — FRIDAY 4 DECEMBER 2026**.

40 stories across 6 continents (Europe, Americas, Middle East, Asia,
Africa, Oceania / Global), every one reported on Friday 4 December 2026:
Kyiv's day of mourning, India's surprise rate hike to 6%, Nvidia's Huang
grilled in the Senate, González's return to Venezuela, the Hormuz mine
standoff, Nepal's flood toll, and 34 more.

## How it runs

`main.py` (standard library only) copies the pre-rendered `entry.png`
(1024×1024, under 1 MiB) into `$MAKEFUN_OUTPUT_DIR/entry.png`, verifying
the PNG magic, dimensions and size first. The image itself is drawn by
`gen_image.py` (Pillow, run at build time only — the grader never
executes it), so the two grader runs write byte-identical output.

```sh
python3 gen_image.py          # re-render entry.png (build time only)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).
