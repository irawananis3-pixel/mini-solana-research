#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun mini entry.

Writes the research workflow formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

ENTRY = "06:00 UTC cron runs research.py. 1) Pull Birdeye price/volume, Helius webhooks (on-chain transfers), DefiLlama TVL, LunarCrush sentiment. 2) Score tokens 0-100: 40% momentum (24h volume >2x 7d avg), 30% on-chain (holders +5%), 30% sentiment spike. 3) Alert if score >=70 and 24h volume >$500k: Telegram #solana-alerts, dedupe token+signal, max 1 per 6h. 4) Retry failed fetches 3x exponential backoff; respect Birdeye 100 req/min, cache prices 60s; missing feed skips token and logs loudly; 2 consecutive failures page on-call. 5) Nightly: archive scores to SQLite, prune alerts >7d."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
