# TASBreakout4h: Freqtrade strategy, tested forward

**$1,000 of paper money became $722** after 52 days and 40 trades, as of January 2, 2027. We stopped running it on January 1, 2027, because it fell more than 30% from its own peak. Its record stays here.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys when the price closes above the highest high of the last 20 four-hour candles, sells below the lowest low of the last 10.

|  |  |
|---|---|
| $1,000 became | **$722** |
| After order costs, without orders that may not have filled | $716 |
| Days on record | 52 |
| Trades | 40 |
| Worst drop from a peak | 30.6% |
| Money in coins, on average | 38% |
| Candles | 4h |
| Type | Breakout |
| Joined | November 10, 2026 |
| Where it stands | Our reference bots |
| 45-day backtest (old prices, not a track record) | -25.5% |

## Skill or luck?

- **Against random entries:** it beat 0.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $882. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $761. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_baselines.py)
- SHA-256 of the version we run: `5a014cdd6f922981c4939e10f20a067c5f8ed7a960c11bc3ce68ced16dd5e8c7`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasbreakout4h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
