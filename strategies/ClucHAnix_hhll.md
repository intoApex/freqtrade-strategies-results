# ClucHAnix\_hhll: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,021** after 46 days and 45 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/ClucHAnix_hhll.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,021** |
| After order costs, without orders that may not have filled | $1,017 |
| Days on record | 46 |
| Trades | 45 |
| Worst drop from a peak | 2.2% |
| Money in coins, on average | 1.6% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 20 on the board |
| 45-day backtest (old prices, not a track record) | +2.1% |

## Skill or luck?

- **Against random entries:** it beat 99.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $980. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $879. The strategy did better.
- **Without its best day:** $1,006. Without its best week: $1,002.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/ClucHAnix_hhll.py), by its author. Their license applies.
- SHA-256 of the version we run: `fc4bbf923d0a27d11ad305d0b8ff7ed4f916338a6b0fa760993819bcddcf264f`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluchanix-hhll/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
