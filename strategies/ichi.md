# ichi: Freqtrade strategy, tested forward

**$1,000 of paper money became $870** after 46 days and 210 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Ichis.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$870** |
| After order costs, without orders that may not have filled | $862 |
| Days on record | 46 |
| Trades | 210 |
| Worst drop from a peak | 13.9% |
| Money in coins, on average | 22.6% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 137 on the board |
| 45-day backtest (old prices, not a track record) | -13.5% |

## Skill or luck?

- **Against random entries:** it beat 49.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $870. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $906. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Ichis.py), by its author. Their license applies.
- SHA-256 of the version we run: `dc51fc3f9eb9b61d50b65a31d6af3a52c0334032e48bcb347d1afd3f518d220b`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/ichi/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
