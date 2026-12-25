# TASFableOnePass1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $941** after 44 days and 47 trades, as of December 25, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Written by the AI model Claude Fable 5.2 in one pass, with no backtest and no tuning. Buys a pullback inside an uptrend on hourly candles and sells when the bounce is spent or the trend breaks.

|  |  |
|---|---|
| $1,000 became | **$941** |
| After order costs, without orders that may not have filled | $946 |
| Days on record | 44 |
| Trades | 47 |
| Worst drop from a peak | 7.9% |
| Money in coins, on average | 13.4% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 11, 2026 |
| Where it stands | Number 116 on the board |
| 45-day backtest (old prices, not a track record) | -7% |

## Skill or luck?

- **Against random entries:** it beat 41.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $951. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $925. The strategy did better.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_guest_fable.py)
- SHA-256 of the version we run: `9403c0cecd57c74c8562c4f76c8a05160fb07433c4b117f61798555e307c54a8`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasfableonepass1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
