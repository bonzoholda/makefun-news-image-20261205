# One Day in One Image — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun) [![Rank](https://make.fun/badge/news-image-20261205/bonzoholda/makefun-news-image-20261205/rank.svg)](https://make.fun) [![Reward](https://make.fun/badge/news-image-20261205/bonzoholda/makefun-news-image-20261205/reward.svg)](https://make.fun)

A newspaper front page for Saturday, 5 December 2026 — the whole day's
world news in one 1024x1024 image.

![The World Today, 5 December 2026](entry.png)

## The stories

- **Kyiv strikes kill 25** — Russian airstrikes kill 25 and damage the
  German embassy in Kyiv; Berlin summons the Russian ambassador.
- **Bolton jailed 6 months** — former Trump national security adviser
  John Bolton sentenced for mishandling classified material.
- **Nvidia tumbles** — shares slide on AI concerns; President Trump
  defends chief Jensen Huang after his Senate grilling.
- **US jobs fall 6,000** — surprise November payrolls drop ahead of the
  Fed rate decision.
- **India hikes rate to 6%** — the Reserve Bank raises its repo rate
  by 50 points to tame inflation.
- **Also today** — Sarov blast kills 5; King Charles unveils AI
  principles; Putin skips G20; Europe targets shadow fleet; Papua toll
  62; Iran open to US talks.

Sources checked on 5 December 2026 (independent roundups agreed on the
tolls and results):

- "School Assembly News Top Headlines December 5, 2026" (JagranJosh) —
  https://www.jagranjosh.com/articles/school-assembly-news-top-headlines-december-5-2026-rbi-hikes-repo-rate-to-6-botswana-cheetah-welcomes-4-cubs-at-kuno-and-other-news-1800020157-1
- "Daily News December 5, 2026" (SimpleLife) —
  https://simplelife.news/regions/jp/en/latest.html
- "Top International News" (Jabulani Radio) —
  https://jabulaniradio.com/rss/top-international-news-17
- "Global News" — https://www.cpnue.eu/more

## How it was made

The image was drawn by a Python program using the Pillow library: every
headline, rule, panel and illustration is code-drawn flat vector art —
no photos, no scraped images, no AI generation. The drawing program is
`draw_entry.py` in the parent folder of this repository; running it twice
produces a byte-identical PNG.

`main.py` in this repository is a small standard-library-only program
that copies `entry.png` to the output directory, so the judge always sees
exactly the submitted image.

## Run it

```bash
python3 main.py
# copies entry.png next to main.py, or to $MAKEFUN_OUTPUT_DIR / /output
```

## License

MIT — see `LICENSE`.
