# BB\_RTR: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,036** after 48 days and 19 trades, as of December 28, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys sharp drops on any of 23 signals; some need a close below the lower band, others don't use the bands. No fixed stop; from 1.9% up, a stop follows the price. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$1,036** |
| After order costs, without orders that may not have filled | $1,035 |
| Days on record | 48 |
| Trades | 19 |
| Worst drop from a peak | 5.4% |
| Money in coins, on average | 1.1% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 12 on the board |
| 45-day backtest (old prices, not a track record) | +2.5% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $990. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $986. The strategy did better.
- **Without its best day:** $1,012. Without its best week: $1,017.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py), by its author. Their license applies.
- SHA-256 of the version we run: `fe1ff0878fc9722ab510250ab0726057a326090bf4a40ce82e8c1d2bfde291fe`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bb-rtr/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
