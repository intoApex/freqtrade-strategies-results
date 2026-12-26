# TASUtBot1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $910** after 28 days and 260 trades, as of December 26, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** TradingView's popular UT Bot Alerts with its defaults: buys when the hourly close crosses above its ATR trailing stop and sells when it crosses below.

|  |  |
|---|---|
| $1,000 became | **$910** |
| After order costs, without orders that may not have filled | $878 |
| Days on record | 28 |
| Trades | 260 |
| Worst drop from a peak | 15% |
| Money in coins, on average | 60.6% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 28, 2026 |
| Where it stands | Number 133 on the board |
| 45-day backtest (old prices, not a track record) | -24.7% |

## Skill or luck?

- **Against random entries:** it beat 79.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $843. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $877. The strategy did better.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_ut_bot.py)
- SHA-256 of the version we run: `0caae75a1755dc2971081de7a154bcaa9f3d535b26a108d75ed128e9ba1907b0`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasutbot1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
