# NostalgiaForInfinityX8: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,051** after 51 days and 13 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [iterativv/NostalgiaForInfinity](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX8.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,051** |
| After order costs, without orders that may not have filled | $1,016 |
| Days on record | 51 |
| Trades | 13 |
| Worst drop from a peak | 3.3% |
| Money in coins, on average | 11.1% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 14 on the board |
| 45-day backtest (old prices, not a track record) | +5.1% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $966. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,005. The strategy did better.
- **Without its best day:** $1,035. Without its best week: $1,006.

## The code

- [The strategy file](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX8.py), by its author. Their license applies.
- SHA-256 of the version we run: `5eb5aacb077c91eb87ba0287786b258e736315a5a41ae8b4188d25e7e40b6486`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
