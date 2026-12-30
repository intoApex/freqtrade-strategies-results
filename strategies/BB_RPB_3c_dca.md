# BB\_RPB\_3c\_dca: Freqtrade strategy, tested forward

**$1,000 of paper money became $987** after 50 days and 25 trades, as of December 30, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RPB_3c_dca.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** The six-signal dip buyer without a stop, with part of its money held back: it buys up to five more times while the price falls.

|  |  |
|---|---|
| $1,000 became | **$987** |
| After order costs, without orders that may not have filled | $987 |
| Days on record | 50 |
| Trades | 25 |
| Worst drop from a peak | 1.7% |
| Money in coins, on average | 4.9% |
| Candles | 5m |
| Type | Averaging in (DCA) |
| Joined | November 10, 2026 |
| Where it stands | Number 233 on the board |
| 45-day backtest (old prices, not a track record) | -1% |

## Skill or luck?

- **Against random entries:** it beat 99.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $982. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $986. The strategy did about the same.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RPB_3c_dca.py), by its author. Their license applies.
- SHA-256 of the version we run: `df75e5a19c087160ef7eff595943ad7096de63ca79092b2959c0380c05004d32`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bb-rpb-3c-dca/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
