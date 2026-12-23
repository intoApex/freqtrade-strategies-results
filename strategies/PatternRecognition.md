# PatternRecognition: Freqtrade strategy, tested forward

**$1,000 of paper money became $665** after 46 days and 14 trades, as of December 23, 2026. We stopped running it on December 23, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/PatternRecognition.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$665** |
| After order costs, without orders that may not have filled | $665 |
| Days on record | 46 |
| Trades | 14 |
| Worst drop from a peak | 39.1% |
| Money in coins, on average | 70.9% |
| Candles | 1d |
| Type | Indicator mix |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -20.5% |

## Skill or luck?

- **Against random entries:** it beat 18.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $712. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $687. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/PatternRecognition.py), by its author. Their license applies.
- SHA-256 of the version we run: `cce61e4af8ed3cb8e78a5d9713aba7891ec08d1bdb1da9911c3f550424db795d`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/patternrecognition/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
