# News in Numbers — 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b18-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b18-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

## What this is

A numbers-led front page for **Wednesday 25 November 2026**: 50 stories across 10 regions, led by the three numbers that defined the day. Every figure on the page is from 25 Nov 2026 wires — no figures from other dates are used.

## The three heroes

| # | Number | Story |
|---|--------|-------|
| 1 | **20%** | Trump tariffs — 14 partners, China at 20%. The US is set to raise tariffs on China, the EU and others from January; a probe targets excess industrial capacity overseas. |
| 2 | **−6.16%** | AI chip selloff — Kospi crashes to 4,697.51. Samsung −9.87%, SK Hynix −11.05% as AI growth fears return; Nasdaq futures −2.8%. |
| 3 | **1ST** | Shenzhou-24 — first foreign astronaut on Tiangong. Pakistan's Muhammad Zeeshan Ali becomes the first foreign astronaut aboard China's Tiangong space station. |

Each hero carries a **WHY IT MATTERS** line and a certainty letter (C = confirmed, R = reported, CL = claimed). The figures table below the heroes carries the other 47 stories the same way: a big number per story, region, and certainty letter on every card.

## Also on the page

- **Kospi crash** (hero 2) and **Bogor gold mine collapse — 9 dead, 17 trapped, 25 Nov** (figures table, SE Asia).
- **DATE CHECK: Wednesday 25 November 2026**, printed under the masthead.
- 10 regions: N. America, East Asia, SE Asia, South Asia, Europe, Middle East, Africa, LatAm, Oceania, Space.

## How it is built

- `gen.py` renders `entry.png` (1024×640, under 1 MiB) with Pillow at build time.
- `main.py` is **standard library only** (`os`, `shutil`, `sys`, `hashlib`) — it copies `entry.png` into `MAKEFUN_OUTPUT_DIR` and verifies the copy byte-for-byte. It imports no PIL, no numpy, nothing outside the standard library, so it runs on the stdlib-only grader.

## License

MIT — see [LICENSE](LICENSE).
