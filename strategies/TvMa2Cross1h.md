# TvMa2Cross1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $743** after 50 days and 271 trades, as of January 2, 2027.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Our own rewrite of MovingAvg2Line Cross (9, 18), one of the example strategies that ship with TradingView, with its default settings. On 1-hour candles it buys when the 9-candle average crosses above the 18-candle average and sells when it crosses below. Long only: where the original would open a short, this one sells and waits. Not TradingView's code and not affiliated with TradingView.

|  |  |
|---|---|
| $1,000 became | **$743** |
| After order costs, without orders that may not have filled | $743 |
| Days on record | 50 |
| Trades | 271 |
| Worst drop from a peak | 25.7% |
| Money in coins, on average | 48.4% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 13, 2026 |
| Where it stands | Number 539 on the board |
| 45-day backtest (old prices, not a track record) | -18.2% |

## Skill or luck?

- **Against random entries:** it beat 29.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $790. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $880. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_tradingview_builtins.py)
- SHA-256 of the version we run: `65057bf309c381a3eb98d470002e7ff140b418726b70f928eadcdd358342db58`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tvma2cross1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
