[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/eagizoku-netizen/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/eagizoku-netizen/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Day — Thursday 26 November 2026

One image summing up the world news of Thursday 26 November 2026: six
stories from trade, war, energy, and culture, drawn entirely in code
with Python and PIL — no AI-generated imagery.

![The World in One Day — Thursday 26 November 2026](news.png)

## The six stories

1. **US tariffs on 14 partners** — The US Trade Representative proposes
   new tariffs on 14 trade partners, including China, the EU and Japan,
   after a probe into overcapacity. China faces up to 20%; a hearing is
   set for 25 January.
2. **Missiles hit Kyiv** — A Russian overnight missile and drone attack
   hits a shopping centre in Kyiv's Desnianskyi district, injuring
   seven. Russia fired 112 drones; Ukraine says it shot down 88.
3. **Tankers hit near Hormuz** — Iran's Revolutionary Guard says two oil
   tankers struck mines near Khasab, Oman, by the Strait of Hormuz. One
   is a supertanker carrying over 2 million barrels. Britain also
   reported a blast near a tanker west of Dubai.
4. **Gaza strikes kill nine** — Israeli air strikes on Gaza kill nine
   people, including Hamas-appointed deputy education minister Khaled
   Abu Nada. Strikes continued for a third straight night despite a
   ceasefire.
5. **Cairo tanker fire kills 31** — A fuel tanker overturns and explodes
   on Cairo's ring road, killing 31 people and burning 27 vehicles.
6. **Parade postponed by storm** — The Macy's Thanksgiving Day Parade is
   postponed by a storm — the first delay in its 100-year history. It
   moves to Saturday 28 November.

## How to run

```sh
python3 make_image.py   # redraw news.png (1024x1024 PNG)
python3 main.py         # validate news.png and copy it to ./out/entry.png
```

`main.py` uses only the standard library, needs
no network, and resolves `news.png` from the script's own directory, so
it works when run from any working directory. Set `MAKEFUN_OUTPUT_DIR`
to change the output directory (default `./out`).

## License

Released under the MIT License — see [LICENSE](LICENSE).
