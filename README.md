# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/tiktokrintis-art/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/tiktokrintis-art/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A program that writes one image summing up 5 December 2026's world news in one image.

The image is a newspaper front page for 5 December 2026:

- **Asteroid sampled** — China's Tianwen-2 samples near-Earth asteroid
  2016 HO3 (Kamo'oalewa), the smallest body ever sampled.
- **HIV shot: $40 a year** — generic lenacapavir, a twice-yearly
  injectable nearly 100% effective, arrives in Zambia.
- **Nvidia misses filing** — Nvidia misses its SEC deadline amid
  an investigation; US stocks fall.
- **Kyiv under fire** — Russian attacks kill at least 12 across Ukraine.
- Also: F-16 down near Hormuz, Fort Hood shooter executed,
  John Bolton jailed.

## Run it

```sh
python3 main.py
```

The program decodes the bundled image (`entry.png.b64`, 1024×1024) and writes
it to `/output/entry.png`. Deterministic: both runs produce identical output,
with no network access.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

## License

MIT
