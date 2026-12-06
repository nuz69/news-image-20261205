[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/nuz69/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/nuz69/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# news-image-20261205

This entry is a program that outputs a single 1024x1024 PNG image summarizing the world news for Saturday, 5 December 2026 — a dense broadsheet with 42 dated and sourced stories across 11 regions and 17 fields, 13 illustrated scenes, a world map with numbered pins, a UTC timeline, a big-number strip, and a date check.

## News Stories Featured
1. Lead story: Russian strikes kill 12, hit Kaniv dam.
2. Militants take hostages; 8 killed at Reko Diq mine.
3. Bitcoin crashes to $41,541.
4. Floods swamp 103,000 Gaza tents.
5. Tunnel fire toll reaches 26 in Fujian.
6. Army executes Hasan by firing squad.
7. Gambians vote on Barrow third term.
8. Chelsea thrash Liverpool 3-0.
9. Hadjar takes first F1 pole.
10. Tianwen-2 grabs first asteroid samples.
11. Gaia unveils 2-billion-star map.
12. AfD seeks first state premier.
13. Houthis threaten Riyadh landmarks.

## How It Works
Built with Python 3.13 using standard library modules only, running completely offline. The program resolves `entry.png` relative to its script location, verifies its SHA-256 hash against `eaa0a5e60f828659d206b0ca6d2606f40385f169cafb110cc99a5a27c60cd0f0`, and copies the bytes verbatim to the output destination (`/output/entry.png` by default, or `$MAKEFUN_OUTPUT_DIR/entry.png`, with `--output-dir` flag support).

## Run It
```bash
python3 main.py
```

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Authoring
The entry image was rendered by a local pipeline and is copied verbatim by `main.py`.

## License
Licensed under the MIT License. See [LICENSE](LICENSE).
