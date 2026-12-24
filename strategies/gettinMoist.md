# gettinMoist: Freqtrade strategy, tested forward

**$1,000 of paper money became $632** after 41 days and 386 trades, as of December 24, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/gettinMoist.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$632** |
| After order costs, without orders that may not have filled | $640 |
| Days on record | 41 |
| Trades | 386 |
| Worst drop from a peak | 40.2% |
| Money in coins, on average | 69.6% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -44.9% |

## Skill or luck?

- **Against random entries:** it beat 25.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $687. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $715. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/gettinMoist.py), by its author. Their license applies.
- SHA-256 of the version we run: `054a9e6aec20c18155f2159b6540c013fba01b08a4e1600095e0da6ce6738b82`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/gettinmoist/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
