# Today's News in One Image — Monday 7 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/janiyabautista613/news-image-20261207/rank.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/janiyabautista613/news-image-20261207/reward.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

A newspaper-style front page summing up the world news of **Monday 7 December 2026** in a single 1024×1024 PNG.

## The page

**Lead story** — Israel kills Hamas military chief Nafiz Sobaih in an overnight Gaza City airstrike (Associated Press / Reuters, 7 December 2026). Gaza medics reported six killed, including two children, and the ceasefire in force since October 2025 hangs in the balance.

**Also on the page** (every story dated 7 December 2026, source named on the page):

- Venezuela's Delcy Rodriguez calls for an end to violence (AFP)
- US admiral calls a Chinese space-weapon test "brazen" (Reuters)
- Marine Le Pen meets Giorgia Meloni in Rome (The Manila Times)
- Brazil's Lula undergoes surgery; Bolsonaro back under house arrest (The Manila Times)
- Sixteen killed in a Pakistan mine camp attack (AP)
- Sri Lanka arrests 120 in a scam crackdown (The Manila Times)

## How it runs

The front page is pre-rendered at build time (`render.py`, Pillow) and committed as `entry.png`. The graded entrypoint `main.py` uses **only the Python standard library** — it copies `entry.png` to the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`) and verifies it is a whole 1024×1024 PNG under 1 MiB. The grading sandbox has no Pillow, so no image library is imported at run time.

```sh
python3 -P -s main.py   # writes /output/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
