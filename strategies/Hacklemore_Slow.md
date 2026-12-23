# Hacklemore\_Slow: Freqtrade strategy, tested forward

**$1,000 of paper money became $671** after 41 days and 128 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Hacklemore.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$671** |
| After order costs, without orders that may not have filled | $646 |
| Days on record | 41 |
| Trades | 128 |
| Worst drop from a peak | 34.5% |
| Money in coins, on average | 47.2% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -33.4% |

## Skill or luck?

- **Against random entries:** it beat 2.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $811. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $813. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Hacklemore.py), by its author. Their license applies.
- SHA-256 of the version we run: `2ff3fd8468ffd3c91f0a97edb757c9630c2d965f804a5f3319914ca48737cd5c`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/hacklemore-slow/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
