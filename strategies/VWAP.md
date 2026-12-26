# VWAP: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,112** after 46 days and 27 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/VWAP.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,112** |
| After order costs, without orders that may not have filled | $1,091 |
| Days on record | 46 |
| Trades | 27 |
| Worst drop from a peak | 1.8% |
| Money in coins, on average | 1.6% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 3 on the board |
| 45-day backtest (old prices, not a track record) | +11.2% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $988. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $923. The strategy did better.
- **Without its best day:** $1,037. Without its best week: $1,012.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/VWAP.py), by its author. Their license applies.
- SHA-256 of the version we run: `22c03a360e06d99b62c661df17d785223604de4b1d4da40a567c540d5aad7614`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/vwap/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
