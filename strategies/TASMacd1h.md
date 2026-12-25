# TASMacd1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $741** after 41 days and 288 trades, as of December 25, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys when the MACD line crosses above its signal line on hourly candles, sells on the cross back down.

|  |  |
|---|---|
| $1,000 became | **$741** |
| After order costs, without orders that may not have filled | $711 |
| Days on record | 41 |
| Trades | 288 |
| Worst drop from a peak | 33.6% |
| Money in coins, on average | 48.6% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 10, 2026 |
| Where it stands | Our reference bots |
| 45-day backtest (old prices, not a track record) | -32.8% |

## Skill or luck?

- **Against random entries:** it beat 40.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $760. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $800. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_baselines.py)
- SHA-256 of the version we run: `5a014cdd6f922981c4939e10f20a067c5f8ed7a960c11bc3ce68ced16dd5e8c7`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasmacd1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
