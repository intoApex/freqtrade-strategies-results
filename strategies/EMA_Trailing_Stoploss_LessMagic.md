# EMA\_Trailing\_Stoploss\_LessMagic: Freqtrade strategy, tested forward

**$1,000 of paper money became $457** after 41 days and 1522 trades, as of December 26, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/examples/EMA_Trailing_Stoploss_LessMagic.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$457** |
| After order costs, without orders that may not have filled | $460 |
| Days on record | 41 |
| Trades | 1522 |
| Worst drop from a peak | 54.4% |
| Money in coins, on average | 26.9% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -56.3% |

## Skill or luck?

- **Against random entries:** it beat 0.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $554. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $824. The strategy did worse.

## The code

- [The strategy file](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/examples/EMA_Trailing_Stoploss_LessMagic.py), by its author. Their license applies.
- SHA-256 of the version we run: `06f0be19a68f0dcac36b1630341aba4b0edd9ec9840077f47450d5da4ff326e0`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/ema-trailing-stoploss-lessmagic/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
