# EMASkipPump: Freqtrade strategy, tested forward

**$1,000 of paper money became $386** after 44 days and 1242 trades, as of December 25, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/EMASkipPump.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$386** |
| After order costs, without orders that may not have filled | $404 |
| Days on record | 44 |
| Trades | 1242 |
| Worst drop from a peak | 61.8% |
| Money in coins, on average | 57.7% |
| Candles | 5m |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -64% |

## Skill or luck?

- **Against random entries:** it beat 1.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $538. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $689. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/EMASkipPump.py), by its author. Their license applies.
- SHA-256 of the version we run: `74117c68b3407a775d80fc4d4f1b27852689baad2255f19a7026a2b0c45b2085`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/emaskippump/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
