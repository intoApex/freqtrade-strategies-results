# ClucHAwerk: Freqtrade strategy, tested forward

**$1,000 of paper money became $733** after 42 days and 228 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/ClucHAwerk.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$733** |
| After order costs, without orders that may not have filled | $737 |
| Days on record | 42 |
| Trades | 228 |
| Worst drop from a peak | 27.6% |
| Money in coins, on average | 4.5% |
| Candles | 1m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -26.5% |

## Skill or luck?

- **Against random entries:** it beat 0% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $919. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $886. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/ClucHAwerk.py), by its author. Their license applies.
- SHA-256 of the version we run: `57f7650eee2ec4041179843a55ffd4f3c20d55fdceb66146948b2e06455a9ef4`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluchawerk/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
