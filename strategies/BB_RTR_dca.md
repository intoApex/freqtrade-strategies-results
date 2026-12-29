# BB\_RTR\_dca: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,010** after 49 days and 19 trades, as of December 29, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** The 23-signal dip buyer with part of its money held back: it buys up to two more times if the price keeps falling, first at an 8% loss.

|  |  |
|---|---|
| $1,000 became | **$1,010** |
| After order costs, without orders that may not have filled | $1,010 |
| Days on record | 49 |
| Trades | 19 |
| Worst drop from a peak | 1.5% |
| Money in coins, on average | 0.3% |
| Candles | 5m |
| Type | Averaging in (DCA) |
| Joined | November 10, 2026 |
| Where it stands | Number 29 on the board |
| 45-day backtest (old prices, not a track record) | +0.7% |

## Skill or luck?

- **Against random entries:** it beat 99.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $997. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $997. The strategy did better.
- **Without its best day:** $1,003. Without its best week: $1,005.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py), by its author. Their license applies.
- SHA-256 of the version we run: `fe1ff0878fc9722ab510250ab0726057a326090bf4a40ce82e8c1d2bfde291fe`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bb-rtr-dca/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
