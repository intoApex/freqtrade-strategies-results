# TvParabolicSar1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $754** after 42 days and 316 trades, as of December 25, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Our own rewrite of the Parabolic SAR Strategy (0.02, 0.02, 0.2), one of the example strategies that ship with TradingView, with its default settings. On 1-hour candles it buys when the SAR dots flip under the price and sells when they flip above it. Long only: where the original would open a short, this one sells and waits. Not TradingView's code and not affiliated with TradingView.

|  |  |
|---|---|
| $1,000 became | **$754** |
| After order costs, without orders that may not have filled | $718 |
| Days on record | 42 |
| Trades | 316 |
| Worst drop from a peak | 28.2% |
| Money in coins, on average | 51.8% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 13, 2026 |
| Where it stands | Number 146 on the board |
| 45-day backtest (old prices, not a track record) | -26.7% |

## Skill or luck?

- **Against random entries:** it beat 43.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $769. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $926. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_tradingview_builtins.py)
- SHA-256 of the version we run: `65057bf309c381a3eb98d470002e7ff140b418726b70f928eadcdd358342db58`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tvparabolicsar1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
