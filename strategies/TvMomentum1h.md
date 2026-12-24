# TvMomentum1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $741** after 39 days and 162 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Our own rewrite of the Momentum Strategy (12), one of the example strategies that ship with TradingView, with its default settings. On 1-hour candles it buys when the price is above where it was 12 candles ago, the gap is growing and the next candle closes above that candle's high, and sells on the mirror image. Long only: where the original would open a short, this one sells and waits. Not TradingView's code and not affiliated with TradingView.

|  |  |
|---|---|
| $1,000 became | **$741** |
| After order costs, without orders that may not have filled | $724 |
| Days on record | 39 |
| Trades | 162 |
| Worst drop from a peak | 27.5% |
| Money in coins, on average | 51.9% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 13, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -29.2% |

## Skill or luck?

- **Against random entries:** it beat 22.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $804. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $861. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_tradingview_builtins.py)
- SHA-256 of the version we run: `65057bf309c381a3eb98d470002e7ff140b418726b70f928eadcdd358342db58`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tvmomentum1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
