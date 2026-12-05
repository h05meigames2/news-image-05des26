[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/h05meigames2/news-image-05des26/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/h05meigames2/news-image-05des26/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World in One Page — 5 December 2026

Entry for [make.fun's `news-image-20261205` bounty](https://make.fun/bounty/news-image-20261205) ($100): one 1024×1024
newspaper front page summing up Saturday 5 December 2026's world news.

## The day's stories

- **Lead — Strait of Hormuz:** three tankers hit by mines in the vital oil
  waterway, Iran says.
- **Papua:** unrest death toll rises to 62, Indonesian police report.
- **Sarov, Russia:** five dead in a fire at the main nuclear research centre;
  no radiation risk.
- **Kyiv:** Russian strikes kill 25; the German embassy is damaged and Berlin
  pledges more air-defence missiles.
- **Manila:** Vice-President Sara Duterte testifies at her impeachment trial.
- **Markets:** India's RBI lifts its repo rate to 6%; China's DeepSeek curbs
  open-source models as AI risk fears grow.
- **Briefs ticker:** Italy strike, Bolton jailed six months, Brazil weighs
  cutting Bolsonaro's term, Cuba protests a jet over Havana, Gukesh draws
  Game 7 of the chess title match.

## How it is built

`draw_frontpage.py` draws `entry.png` with Pillow (local build step only).
`main.py` is the entrypoint the grader runs: standard library only, no
network, it copies `entry.png` to `/output/entry.png` deterministically.

Run locally:

```sh
python3 draw_frontpage.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
