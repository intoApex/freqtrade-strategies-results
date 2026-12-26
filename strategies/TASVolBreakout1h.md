# TASVolBreakout1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $963** after 28 days and 50 trades, as of December 26, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys when price passes today's open plus half of yesterday's range and sells at the next 00:00 UTC open, on the five largest coins.

|  |  |
|---|---|
| $1,000 became | **$963** |
| After order costs, without orders that may not have filled | $961 |
| Days on record | 28 |
| Trades | 50 |
| Worst drop from a peak | 5.5% |
| Money in coins, on average | 18.3% |
| Candles | 1h |
| Type | Breakout |
| Joined | November 28, 2026 |
| Where it stands | Number 125 on the board |
| 45-day backtest (old prices, not a track record) | -9.6% |

## Skill or luck?

- **Against random entries:** it beat 49.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $963. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $963. The strategy did about the same.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_vol_breakout.py)
- SHA-256 of the version we run: `30df5342ca7c8900e00494d9753fecdee0fde57e56bd21d1af685b366afea890`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasvolbreakout1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
