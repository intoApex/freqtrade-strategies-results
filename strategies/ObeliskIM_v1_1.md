# ObeliskIM\_v1\_1: Freqtrade strategy, tested forward

**$1,000 of paper money became $933** after 47 days and 169 trades, as of December 27, 2026.

An open-source Freqtrade strategy from [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/archive/ObeliskIM_v1_1.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$933** |
| After order costs, without orders that may not have filled | $923 |
| Days on record | 47 |
| Trades | 169 |
| Worst drop from a peak | 8% |
| Money in coins, on average | 10.8% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 211 on the board |
| 45-day backtest (old prices, not a track record) | -7.5% |

## Skill or luck?

- **Against random entries:** it beat 72.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $913. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $992. The strategy did worse.

## The code

- [The strategy file](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/archive/ObeliskIM_v1_1.py), by its author. Their license applies.
- SHA-256 of the version we run: `ee1f7043913f1708026f403da0002fc142168e0f1208f6d75426259efe84396d`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/obeliskim-v1-1/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
