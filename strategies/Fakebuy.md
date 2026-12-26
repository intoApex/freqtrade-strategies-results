# Fakebuy: Freqtrade strategy, tested forward

**$1,000 of paper money became $966** after 46 days and 12 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Fakebuy.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$966** |
| After order costs, without orders that may not have filled | $966 |
| Days on record | 46 |
| Trades | 12 |
| Worst drop from a peak | 3.8% |
| Money in coins, on average | 0.5% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 123 on the board |
| 45-day backtest (old prices, not a track record) | -3.6% |

## Skill or luck?

- **Against random entries:** it beat 0.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $995. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $959. The strategy did better.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Fakebuy.py), by its author. Their license applies.
- SHA-256 of the version we run: `5e07dd92c40c78d793d6556a8526f801d54ba5cc4d4014fbe752c06b9f5e0452`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/fakebuy/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
