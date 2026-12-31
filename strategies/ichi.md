# ichi: Freqtrade strategy, tested forward

**$1,000 of paper money became $852** after 51 days and 231 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Ichis.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$852** |
| After order costs, without orders that may not have filled | $840 |
| Days on record | 51 |
| Trades | 231 |
| Worst drop from a peak | 16.3% |
| Money in coins, on average | 24.4% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 405 on the board |
| 45-day backtest (old prices, not a track record) | -13.6% |

## Skill or luck?

- **Against random entries:** it beat 47.5% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $855. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $887. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Ichis.py), by its author. Their license applies.
- SHA-256 of the version we run: `dc51fc3f9eb9b61d50b65a31d6af3a52c0334032e48bcb347d1afd3f518d220b`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/ichi/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
