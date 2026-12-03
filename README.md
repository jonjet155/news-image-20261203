# Thursday 3 December 2026 — The World in One Day

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jonjet155/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jonjet155/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

One image summing up the world's news of **Thursday 3 December 2026**:
35 stories, 15 illustrated panels + 20 also-on, a world map with numbered
pins, a UTC daypart strip, per-story sources with veracity tags
(OFFICIAL / CONFIRMED / REPORTED), and a DATE CHECK box listing the big
stories that broke before Thursday and were left out on purpose.

## The 15 panels

1. Kyiv toll rises to 25 — BBC
2. Kim heads home from China — Bloomberg
3. Trump urges $1.5T budget — Anadolu
4. Hasina won't return Dec 16 — ToI
5. JFK Terminal 6 opens — AeroTime
6. Clipper flies by Earth — ScienceDaily
7. US clears arms for Syria — Reuters
8. California sues Kalshi — LA Times
9. Dire-wolf pups unveiled — Colossal
10. Court clears Hasan execution — AP
11. France poverty at 30-yr high — INSEE
12. La Paz tear gas — Anadolu
13. Houthi launch pad destroyed — Al Arabiya
14. Senate passes Epstein bill — NPR
15. Missile debris hits Riyadh — Gulf News

## Date discipline

Every story was first reported on 3 December 2026 in some time zone
(first report at/after 2 Dec 17:00 UTC). Dec 3 developments of Dec 2
events (Kyiv toll, Kim day 2, Hasan clearance) are framed as the Dec 3
development only. The Hasan execution itself had not happened at build
time and is shown as a court clearance, never as a completed execution.
Michael Caine's death (1 Dec) and the other Dec 1–2 stories are listed
in the DATE CHECK box, not as Dec 3 news.

## How it was built

`draw.py` renders the whole front page in pure-stdlib Python (a stroke
vector font, flat 2D vector scenes, real-continent map polygons,
hand-written PNG encoder). Run it with `python3 draw.py` to regenerate
`entry.png` byte-identically. `main.py` (stdlib only) copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR`.

Scenes are original flat drawings, not photographs.

## Entry

- Competition: [news-image-20261203](https://make.fun/c/news-image-20261203)
- Image: `entry.png` (1024×1024, under 1 MiB)
- License: MIT
