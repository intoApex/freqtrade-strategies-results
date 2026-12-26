# ClucHAwerk\_BTC: Freqtrade strategy, tested forward

**$1,000 of paper money became $934** after 46 days and 22 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/ClucHAwerk.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$934** |
| After order costs, without orders that may not have filled | $919 |
| Days on record | 46 |
| Trades | 22 |
| Worst drop from a peak | 9.7% |
| Money in coins, on average | 1.9% |
| Candles | 1m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 131 on the board |
| 45-day backtest (old prices, not a track record) | -6.6% |

## Skill or luck?

- **Against random entries:** it beat 0.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $986. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $967. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/ClucHAwerk.py), by its author. Their license applies.
- SHA-256 of the version we run: `57f7650eee2ec4041179843a55ffd4f3c20d55fdceb66146948b2e06455a9ef4`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluchawerk-btc/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
