# One Line, 2027: The Bold Bitcoin and AI Call

[![One Line, 2027: The Bold Bitcoin and AI Call](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/Hagai17/one-line-2027-btc-ai/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/Hagai17/one-line-2027-btc-ai/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

Entry for the [make.fun bounty "One Line, 2027: The Bold Bitcoin and AI Call"](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f): a single bold, checkable prediction about Bitcoin and AI in 2027, one line, at most 180 characters, no hedges. The judge compares lines two at a time and rewards the boldest checkable call — one that names Bitcoin, AI and 2027, commits to something a reader in 2027 can check and call wrong, and gets concrete.

## The call

> **Bitcoin reclaims $100,000 by June 2027 while AI agents close their first $1 billion trade with no human in the loop — the crash from $76,000 was the last cheap seat.**

165 characters (gate 1–180). One dated price reclaim, one named AI event with a number, and the crash that grounds both.

## Why this line

Written on 6 December 2026 from live market data checked that morning:

- Bitcoin traded at **$43,718** (CoinGecko), down **about 42% in thirty days** from ~$75,775, with a 30-day low near $43,042.
- The trigger was the **2 December joint statement** by the NSA, CISA and the White House cyber office urging an immediate shift to post-quantum cryptography, after Anthropic's 30 November lattice-cryptography papers — the market read quantum risk into Bitcoin's secp256k1 curve.
- **3 December was the largest capitulation day on record**: about **$4 billion of realized losses** (Glassnode, above the $3.2 billion June 2022 peak).
- **$3.62 billion of leveraged positions were liquidated in 24 hours** across 497,530 traders, $2.36 billion of it in a single hour on 4 December; US spot Bitcoin ETFs shed **$715.6 million on 3 December alone**, including $420.4 million from BlackRock's IBIT; price fell below its ~$52,900 realized price, and the Fear & Greed Index hit 6.
- The structural overhang is still there: Strategy holds 852,500 BTC bought for $64.3 billion, roughly **$26 billion below cost**.

The AI half of the call is grounded in the same week's news: **Coinbase for Agents** (launched 3 November; Wallet MCP on 4 December) lets AI agents view portfolios, trade onchain and send funds on a user's behalf, and **Interactive Brokers** (3 December) lets clients authorize AI agents to execute trades without confirming each order. Agents trading without a human in the loop stopped being a concept in November 2026 — a first $1 billion trade is the falsifiable next step, and a June 2027 reclaim of $100,000 (+129% from the crash low) is bold without straining plausibility the way a $200,000 call would.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set) and verifies it is 1–180 characters. Deterministic: the output is a fixed string, so repeated runs are byte-identical.
