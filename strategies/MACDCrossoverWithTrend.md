# MACDCrossoverWithTrend: Freqtrade strategy, tested forward

**$1,000 of paper money became $924** after 46 days and 34 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/MACDCrossoverWithTrend.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy the cross only below the zero line, and only while price is above its 100-candle average. Many videos teach this with a 200-candle average.

|  |  |
|---|---|
| $1,000 became | **$924** |
| After order costs, without orders that may not have filled | $920 |
| Days on record | 46 |
| Trades | 34 |
| Worst drop from a peak | 7.6% |
| Money in coins, on average | 5.1% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 10, 2026 |
| Where it stands | Number 132 on the board |
| 45-day backtest (old prices, not a track record) | -7.5% |

## Skill or luck?

- **Against random entries:** it beat 3.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $977. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $962. The strategy did worse.

## The code

- [The strategy file](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/MACDCrossoverWithTrend.py), by its author. Their license applies.
- SHA-256 of the version we run: `ef1e56324f66bb9c2cdfc09ec07dbd2265e8d9ff2375b79afa21375637fb5ffb`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/macdcrossoverwithtrend/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
