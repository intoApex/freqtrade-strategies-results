# BB\_RPB\_3c: Freqtrade strategy, tested forward

**$1,000 of paper money became $799** after 41 days and 25 trades, as of December 31, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RPB_3c_dca.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys sharp drops on any of six signals; two of them use the bands on the five-minute chart. No stop at all; from 1.4% up, a stop follows the price. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$799** |
| After order costs, without orders that may not have filled | $796 |
| Days on record | 41 |
| Trades | 25 |
| Worst drop from a peak | 32.8% |
| Money in coins, on average | 94.3% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -26.6% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $662. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $766. The strategy did better.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RPB_3c_dca.py), by its author. Their license applies.
- SHA-256 of the version we run: `df75e5a19c087160ef7eff595943ad7096de63ca79092b2959c0380c05004d32`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bb-rpb-3c/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
