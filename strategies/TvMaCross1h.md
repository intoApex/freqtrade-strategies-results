# TvMaCross1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $676** after 38 days and 632 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Our own rewrite of MovingAvg Cross (9), one of the example strategies that ship with TradingView, with its default settings. On 1-hour candles it buys on the first close above the 9-candle average and sells on the first close below it. Long only: where the original would open a short, this one sells and waits. Not TradingView's code and not affiliated with TradingView.

|  |  |
|---|---|
| $1,000 became | **$676** |
| After order costs, without orders that may not have filled | $559 |
| Days on record | 38 |
| Trades | 632 |
| Worst drop from a peak | 36.8% |
| Money in coins, on average | 48.7% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 13, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -44.9% |

## Skill or luck?

- **Against random entries:** it beat 46.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $683. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $770. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_tradingview_builtins.py)
- SHA-256 of the version we run: `65057bf309c381a3eb98d470002e7ff140b418726b70f928eadcdd358342db58`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tvmacross1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
