# TASGrid15m: Freqtrade strategy, tested forward

**$1,000 of paper money became $719** after 41 days and 5 trades, as of December 24, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys a slice each time the price falls 1.5% and sells one each time it rises 1.5%, on the five largest coins. No stop: if the price keeps falling it holds.

|  |  |
|---|---|
| $1,000 became | **$719** |
| After order costs, without orders that may not have filled | $719 |
| Days on record | 41 |
| Trades | 5 |
| Worst drop from a peak | 34.9% |
| Money in coins, on average | 136.7% |
| Candles | 15m |
| Type | Grid |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -33.6% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $553. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $600. The strategy did better.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_baselines_2.py)
- SHA-256 of the version we run: `3b3f1354ad4d30e8c6311c08828fb2485dd2ae43e221caec8e8c8863df420b5a`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasgrid15m/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
