# BB\_RPB\_TSL\_RNG: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,000** after 51 days and 12 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RPB_TSL_RNG.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys sharp drops on any of seven signals; two need a close below the lower band. Stop at a 17.8% loss; from 1.9% up, the stop follows the price. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$1,000** |
| After order costs, without orders that may not have filled | $1,000 |
| Days on record | 51 |
| Trades | 12 |
| Worst drop from a peak | 5.3% |
| Money in coins, on average | 0.5% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 174 on the board |
| 45-day backtest (old prices, not a track record) | -0% |

## Skill or luck?

- **Against random entries:** it beat 75.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $994. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $973. The strategy did better.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RPB_TSL_RNG.py), by its author. Their license applies.
- SHA-256 of the version we run: `841148b7f976afeebb82d91feb1428f1a8c9e26e9e74257ab658ef90e9f5104b`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bb-rpb-tsl-rng/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
