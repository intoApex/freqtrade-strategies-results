# EMA\_Trailing\_Stoploss: Freqtrade strategy, tested forward

**$1,000 of paper money became $390** after 41 days and 1870 trades, as of December 26, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/examples/EMA_Trailing_Stoploss.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$390** |
| After order costs, without orders that may not have filled | $338 |
| Days on record | 41 |
| Trades | 1870 |
| Worst drop from a peak | 61.1% |
| Money in coins, on average | 31.1% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -63.7% |

## Skill or luck?

- **Against random entries:** it beat 0.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $494. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $807. The strategy did worse.

## The code

- [The strategy file](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/examples/EMA_Trailing_Stoploss.py), by its author. Their license applies.
- SHA-256 of the version we run: `48883f7444fd2fe8b62985eefe2ae7b698a733cb7ff925233f92e585c5aa6c49`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/ema-trailing-stoploss/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
