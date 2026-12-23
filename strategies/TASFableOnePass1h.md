# TASFableOnePass1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $934** after 42 days and 44 trades, as of December 23, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Written by the AI model Claude Fable 5.2 in one pass, with no backtest and no tuning. Buys a pullback inside an uptrend on hourly candles and sells when the bounce is spent or the trend breaks.

|  |  |
|---|---|
| $1,000 became | **$934** |
| After order costs, without orders that may not have filled | $939 |
| Days on record | 42 |
| Trades | 44 |
| Worst drop from a peak | 7.8% |
| Money in coins, on average | 12.8% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 11, 2026 |
| Where it stands | Number 72 on the board |
| 45-day backtest (old prices, not a track record) | -0.3% |

## Skill or luck?

- **Against random entries:** it beat 30.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $956. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $914. The strategy did better.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_guest_fable.py)
- SHA-256 of the version we run: `9403c0cecd57c74c8562c4f76c8a05160fb07433c4b117f61798555e307c54a8`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasfableonepass1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
