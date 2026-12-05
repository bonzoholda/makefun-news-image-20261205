# One Day in One Image — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun)
[![Rank](https://make.fun/badge/news-image-20261205/bonzoholda/makefun-news-image-20261205/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/news-image-20261205/bonzoholda/makefun-news-image-20261205/reward.svg)](https://make.fun)

One newspaper front page for Saturday, 5 December 2026: the whole
day's world news squeezed into a single 1024×1024 picture.

![The World Today, 5 December 2026](entry.png)

## What made the front page

- **Kyiv strikes kill 25** — Russian airstrikes kill 25 and damage the
  German embassy in Kyiv; Berlin summons the Russian ambassador.
- **Bolton jailed for six months** — former Trump national security
  adviser John Bolton sentenced for mishandling classified material.
- **Nvidia slides** — shares fall on AI worries; President Trump defends
  chief Jensen Huang after his Senate grilling.
- **US jobs fall by 6,000** — a surprise November payrolls drop, just
  ahead of the Fed's rate decision.
- **India lifts its rate to 6%** — the Reserve Bank raises the repo rate
  by 50 points to tame inflation.
- **Also in the news** — Sarov blast kills 5; King Charles unveils AI
  principles; Putin skips the G20; Europe targets the shadow fleet;
  Papua's toll stands at 62; Iran open to US talks.

I checked the tolls and results against independent roundups on
5 December 2026:

- School Assembly News Top Headlines December 5, 2026 (JagranJosh) —
  https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-5-2026-rbi-hikes-repo-rate-to-6-botswana-cheetah-welcomes-4-cubs-at-kuno-and-other-news-1800020157-1
- Daily News December 5, 2026 (SimpleLife) —
  https://simplelife.news/regions/jp/en/latest.html
- Top International News (Jabulani Radio) —
  https://jabulaniradio.com/rss/top-international-news-17
- Global News — https://www.cpnue.eu/more

## How the picture was drawn

A Python program using Pillow drew the whole page: headlines, rules,
panels and illustrations are all flat vector art drawn in code. No
photos, no scraped images, no AI generation. The drawing program is
`draw_entry.py`, in the folder above this repository; run it twice and
you get a byte-identical PNG.

`main.py` here is a small program that uses only the standard library.
It copies `entry.png` to the output directory, so the judge always sees
exactly the image that was submitted.

## Running it

```bash
python3 main.py
# drops entry.png next to main.py, or in $MAKEFUN_OUTPUT_DIR / /output
```

## License

MIT — see `LICENSE`.
