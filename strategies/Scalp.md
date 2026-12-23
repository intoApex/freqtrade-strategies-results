# Scalp: Freqtrade strategy, tested forward

**$1,000 of paper money became $66** after 44 days and 7195 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Scalp.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$66** |
| After order costs, without orders that may not have filled | $198 |
| Days on record | 44 |
| Trades | 7195 |
| Worst drop from a peak | 93.4% |
| Money in coins, on average | 47.6% |
| Candles | 1m |
| Type | Scalping |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -94.5% |

## Skill or luck?

- **Against random entries:** it beat 88.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $41. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $827. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Scalp.py), by its author. Their license applies.
- SHA-256 of the version we run: `3163f460f08db33b4aded14c00f880f6b5e5f2413489137e522c1f93a8954a65`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/scalp/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
