# NASOSv5: Freqtrade strategy, tested forward

**$1,000 of paper money became $992** after 47 days and 16 trades, as of December 27, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/NASOSv5.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$992** |
| After order costs, without orders that may not have filled | $989 |
| Days on record | 47 |
| Trades | 16 |
| Worst drop from a peak | 4% |
| Money in coins, on average | 1.5% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 143 on the board |
| 45-day backtest (old prices, not a track record) | -0.8% |

## Skill or luck?

- **Against random entries:** it beat 57.5% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $989. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $978. The strategy did better.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/NASOSv5.py), by its author. Their license applies.
- SHA-256 of the version we run: `f3fa98f6674e4302de66b98a7fe886314fcd95cffcbf9fe59d90908c00e1512c`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/nasosv5/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
