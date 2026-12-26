# TASSmaCross4h: Freqtrade strategy, tested forward

**$1,000 of paper money became $823** after 46 days and 38 trades, as of December 26, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys when the 20-period average rises above the 50-period average on 4-hour candles, sells when it falls back below.

|  |  |
|---|---|
| $1,000 became | **$823** |
| After order costs, without orders that may not have filled | $857 |
| Days on record | 46 |
| Trades | 38 |
| Worst drop from a peak | 24.1% |
| Money in coins, on average | 45.1% |
| Candles | 4h |
| Type | Trend following |
| Joined | November 10, 2026 |
| Where it stands | Our reference bots |
| 45-day backtest (old prices, not a track record) | -19.2% |

## Skill or luck?

- **Against random entries:** it beat 23.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $869. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $881. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_baselines.py)
- SHA-256 of the version we run: `5a014cdd6f922981c4939e10f20a067c5f8ed7a960c11bc3ce68ced16dd5e8c7`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tassmacross4h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
