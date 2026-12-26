# Cluc5werk\_BTC: Freqtrade strategy, tested forward

**$1,000 of paper money became $986** after 46 days and 20 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$986** |
| After order costs, without orders that may not have filled | $985 |
| Days on record | 46 |
| Trades | 20 |
| Worst drop from a peak | 5.8% |
| Money in coins, on average | 6.5% |
| Candles | 1m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 106 on the board |
| 45-day backtest (old prices, not a track record) | -0.9% |

## Skill or luck?

- **Against random entries:** it beat 72.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $967. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,033. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py), by its author. Their license applies.
- SHA-256 of the version we run: `177d8129f4219afa755c5564398eae4385f679ef66a3627c31e22281ab1dd66d`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluc5werk-btc/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
