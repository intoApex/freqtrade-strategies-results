# StochRSITEMA: Freqtrade strategy, tested forward

**$1,000 of paper money became $818** after 46 days and 221 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/StochRSITEMA.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$818** |
| After order costs, without orders that may not have filled | $825 |
| Days on record | 46 |
| Trades | 221 |
| Worst drop from a peak | 19.1% |
| Money in coins, on average | 14.6% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 147 on the board |
| 45-day backtest (old prices, not a track record) | -18.3% |

## Skill or luck?

- **Against random entries:** it beat 1.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $896. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $910. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/StochRSITEMA.py), by its author. Their license applies.
- SHA-256 of the version we run: `fe2b7dde3da374b2cb305ccb389e177d7fed55ecaebf7aca11f5e0ee1f49b187`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/stochrsitema/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
