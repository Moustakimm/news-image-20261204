# THE WORLD TODAY — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Moustakimm/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Moustakimm/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One dense broadsheet image summing up the world's news of Friday 4 December 2026:
3 illustrated lead stories, 12 illustrated medium stories, a 32-line round-up,
a pinned world map with 18 labelled places, a DATE CHECK box and a sources line.

## Lead stories

- **Three tankers hit by mines in the Strait of Hormuz** — Iran's Revolutionary
  Guard Navy confirmed three tankers were hit by explosions and fires after
  striking naval mines since Thursday night.
- **America loses 6,000 jobs in November** — US employers cut 6,000 jobs, far
  short of the 90,000 expected; unemployment fell to 4.0%.
- **Five dead in fire at Russia's nuclear research centre** — five staff killed
  in a fire at the Russian Federal Nuclear Center in Sarov; radiation normal.

## How it is built

`render.py` draws `entry.png` (1024×1024, Python PIL, DejaVu fonts).
`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (default `output`) as `entry.png`. Deterministic:
running it twice produces byte-identical output.

## License

MIT — see `LICENSE`.
