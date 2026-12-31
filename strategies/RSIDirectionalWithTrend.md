# RSIDirectionalWithTrend: Freqtrade strategy, tested forward

**$1,000 of paper money became $965** after 51 days and 31 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/RSIDirectionalWithTrend.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when a very fast RSI (4 candles) climbs back above 15, but only while price is above its 100-candle average. Sell when that RSI passes 85 or price drops under the average; the stop trails 10% behind. One-hour candles.

|  |  |
|---|---|
| $1,000 became | **$965** |
| After order costs, without orders that may not have filled | $959 |
| Days on record | 51 |
| Trades | 31 |
| Worst drop from a peak | 4.1% |
| Money in coins, on average | 5.3% |
| Candles | 1h |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 384 on the board |
| 45-day backtest (old prices, not a track record) | -2.9% |

## Skill or luck?

- **Against random entries:** it beat 41.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $972. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $992. The strategy did worse.

## The code

- [The strategy file](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/RSIDirectionalWithTrend.py), by its author. Their license applies.
- SHA-256 of the version we run: `d00924757cb9e4b7b67cf0221a4dee3ea043d53422df5ad7812e0526fa906b4a`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/rsidirectionalwithtrend/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
