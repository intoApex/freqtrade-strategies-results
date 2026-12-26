# TrendRiderStrategy: Freqtrade strategy, tested forward

**$1,000 of paper money became $839** after 49 days and 212 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/TrendRiderStrategy.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$839** |
| After order costs, without orders that may not have filled | $772 |
| Days on record | 49 |
| Trades | 212 |
| Worst drop from a peak | 16.3% |
| Money in coins, on average | 15.6% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Number 139 on the board |
| 45-day backtest (old prices, not a track record) | -12.9% |

## Skill or luck?

- **Against random entries:** it beat 22.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $876. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $905. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/TrendRiderStrategy.py), by its author. Their license applies.
- SHA-256 of the version we run: `84ec4f1f00bbac46cf9a7ad6f38e1de6fe5ca83cfd9aa810c334b1a7e3c803ba`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/trendriderstrategy/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
