# Thursday 3 December 2026 — The World in One Day

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jonjet155/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jonjet155/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

One image summing up the world's news of **Thursday 3 December 2026**:
45 stories, 17 illustrated panels + 28 also-on, a world map with numbered
pins, a UTC daypart strip, per-story sources with veracity tags
(OFFICIAL / CONFIRMED / REPORTED), and a DATE CHECK box listing the big
stories that broke before Thursday and were left out on purpose.

## The 17 panels

1. Kyiv toll rises to 25 — BBC
2. Kim heads home — Bloomberg
3. Hasina won't return — ToI
4. JFK Terminal 6 opens — AeroTime
5. Earth flyby tonight — ScienceDaily
6. US arms for Syria — Reuters
7. California sues Kalshi — LA Times
8. Hasan appeals — Reuters
9. Poverty at 30-yr high — INSEE
10. Tear gas in La Paz — Anadolu
11. Houthi pad destroyed — Al Arabiya
12. Epstein bill passes — NPR
13. Debris hits Riyadh — Gulf News
14. Delimitation passes — Hindu BizLine
15. Nepal toll 5,366 — AFP
16. Eisenkot revived — Reuters
17. Keon Hee gets 9 years — Reuters

## Date discipline

Every story was first reported on 3 December 2026 in some time zone
(first report at/after 2 Dec 17:00 UTC). Dec 3 developments of Dec 2
events (Kyiv toll, Kim day 2, Hasan appeal) are framed as the Dec 3
development only. The Hasan execution itself had not happened at build
time and is shown as an appeal, never as a completed execution.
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
