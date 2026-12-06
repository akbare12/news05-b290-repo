# World Briefing — Saturday 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b290-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b290-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-page visual news edition for Saturday 5 December 2026: 24 numbered
stories, 13 pictured, with a KPI strip, pinned world map, status pills
(CONFIRMED / REPORTED / CLAIM / SCHEDULED), a DATE CHECK box separating
4 December finals from today's leads, and a sourced ALSO section.

Heroes: the Kyiv + Kaniv barrage, Gambia's marble-ballot election, and the
Fujian tunnel fire. Disputed items (Hormuz jet cause, Kaniv dam) are labelled
CLAIM; the Fort Hood execution is labelled scheduled, not carried out.

Layout: navy masthead, gold ticker, six-figure KPI strip, three large
heroes, pinned map at left-middle, ten pictured cards, dark ALSO panel at
bottom-right, DATE CHECK box and footer legend.

Build: `python3 gen.py` renders `entry.png` (1024x1024) with Pillow.
Run: `python3 main.py` copies `entry.png` into `MAKEFUN_OUTPUT_DIR`
(standard library only).
