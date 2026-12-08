# mini-solana-research

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/irawananis3-pixel/mini-solana-research/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/irawananis3-pixel/mini-solana-research/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research
and alerting — an entry for the
[make.fun](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
mini bounty *"The Daily Solana Research Formula"*.

## What it does

Running `main.py` writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`): UTF-8, 583 characters, no trailing newline. The formula
names its data sources (Birdeye, Helius, DefiLlama, LunarCrush), scores
tokens on momentum, on-chain activity and sentiment, alerts on Telegram with
dedupe, and fails safely with retries, rate-limit respect and loud logging.

> 06:00 UTC cron runs research.py. 1) Pull Birdeye price/volume, Helius webhooks (on-chain transfers), DefiLlama TVL, LunarCrush sentiment. 2) Score tokens 0-100: 40% momentum (24h volume >2x 7d avg), 30% on-chain (holders +5%), 30% sentiment spike. 3) Alert if score >=70 and 24h volume >$500k: Telegram #solana-alerts, dedupe token+signal, max 1 per 6h. 4) Retry failed fetches 3x exponential backoff; respect Birdeye 100 req/min, cache prices 60s; missing feed skips token and logs loudly; 2 consecutive failures page on-call. 5) Nightly: archive scores to SQLite, prune alerts >7d.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
