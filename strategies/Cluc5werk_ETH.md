# Cluc5werk\_ETH: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,015** after 44 days and 7 trades, as of December 24, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,015** |
| After order costs, without orders that may not have filled | $1,012 |
| Days on record | 44 |
| Trades | 7 |
| Worst drop from a peak | 7.1% |
| Money in coins, on average | 2.8% |
| Candles | 1m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 21 on the board |
| 45-day backtest (old prices, not a track record) | -5.1% |

## Skill or luck?

- **Against random entries:** it beat 90.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $984. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,034. The strategy did worse.
- **Without its best day:** $1,003. Without its best week: $1,000.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py), by its author. Their license applies.
- SHA-256 of the version we run: `177d8129f4219afa755c5564398eae4385f679ef66a3627c31e22281ab1dd66d`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluc5werk-eth/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
