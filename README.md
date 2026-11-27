[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/clandestined/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/clandestined/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# THE WORLD TODAY — Friday, 27 November 2026

A one-page newspaper front page that sums up Friday 27 November 2026 in
34 stories. The hero is the Gulf war spreading to Kuwait: a drone strike
killed two Italians, Iran denies blame, Brent crude nears $97. Below it,
three second-tier stories (Duterte's ICC trial opening Monday, Zaporizhzhia
losing offsite power for the 28th time, Trump saying Putin is welcome at
the Florida G20), a 15-story grid across regions and beats, and 15 more
headlines in the "Also today" footer. Every fact was verified against
reporting published on 27 November 2026; see `news-research.md`.

## How it is made

`render.py` draws the page with PIL (Python Imaging Library) from the
story list embedded in the file: masthead, dateline, hero with fact chips,
a row of three, a 3×5 story grid, and the footer. It is deterministic —
running it twice produces byte-identical output. `main.py` (standard
library only) copies `entry.png` into the grader's output directory.

```sh
python3 render.py entry.png
python3 render.py entry.png   # second run: identical SHA-256
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `render.py` — the page renderer (PIL, no network, no randomness)
- `main.py` — entrypoint: copies `entry.png` to the output directory
- `entry.png` — the finished front page, 1024×1024
- `news-research.md` — the verified 27 November 2026 story list + sources

## License

MIT — see `LICENSE`.
