# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/clandestined/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/clandestined/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Sum up Friday 27 November 2026's world news in one image.

## The entry

`entry.png` (1024x1024 JPEG, ~290 KB) is a dense front page, **THE WORLD TODAY**,
dated **FRIDAY, 27 NOVEMBER 2026**, with 34 stories:

- **Hero:** drone strike kills two Italians in Kuwait as the Gulf war spreads;
  Iran denies blame, Brent crude nears $97, Abu Dhabi curbs tanker entry.
- **Spotlight:** Duterte faces his ICC trial on Monday; Zaporizhzhia dark for
  the 28th time as the IAEA seeks a ninth ceasefire; Trump says Putin is
  welcome at the G20 in Florida.
- **Grid (15):** EU split over the $49bn Ukraine loan; Zelensky warns of a new
  mass strike; New Zealand's ruling coalition loses its majority; UK net
  migration at a near 30-year low; storm hits Thanksgiving with 400 flights
  axed; Delhi police free 164 in a cyber-slavery raid; Altria eyes a $30bn
  Imperial takeover with Japan Tobacco; UK car output up 4.8%; leaked files
  list 349 Russians dead in Mali; Argentina bans central-bank money printing;
  Trump sends aid as Florida floods worsen; Trump's Thanksgiving attack on
  his foes; Trump backs Huang's Nvidia return; king tides flood the
  California coast; the Taliban erase women's names in Balkh.
- **Also today (15):** BBC appeals in the Trump Florida defamation case;
  Vietnam races to close a US trade deal; Europa League game halted after a
  fan clash; Singapore and CMA CGM test cleaner ship fuel; Steelers release
  Aaron Rodgers; Black Friday shoppers buy essentials first; India-NZ Test
  debutant strikes in Christchurch; world chess title game 3 drawn; UN sees
  zero growth in global maritime trade; Trump demands a probe of "fake" GDP
  data; Hasina's ex-aide arrested in Bangladesh; ex-Spain bank chief named
  next ECB head; F1 Qatar practice opens the title weekend; Trump admin drops
  248 "weaponised USAID" files; senators grill Hegseth over the Iran war.

Every story was verified against reporting published on 27 November 2026; see
`news-research.md` for sources and for the two items dropped (the Macy's
parade postponement and the second birthright ruling, both 26 November stories
already used in the previous day's entry).

## How it works

- `render.py` draws the front page with Pillow (fixed fonts, fixed text,
  fixed JPEG quality) and writes `entry.png`. It is fully deterministic:
  re-running it produces byte-identical output.
- `main.py` (Python 3.13, standard library only) is the entrypoint: it copies
  the bundled `entry.png` to the output directory.

## Run it

```
python3 render.py          # rebuild entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it to out/
```

## License

See LICENSE.
