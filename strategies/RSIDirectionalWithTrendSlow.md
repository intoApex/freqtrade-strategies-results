# RSIDirectionalWithTrendSlow: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,002** after 45 days and 1 trade, as of December 25, 2026.

An open-source Freqtrade strategy from [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/RSIDirectionalWithTrendSlow.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when RSI (10 candles) climbs back above 25, but only while price is above its 600-candle average. Sell when it falls below 20 or price drops under the average; the stop trails 20% behind. One-hour candles.

|  |  |
|---|---|
| $1,000 became | **$1,002** |
| After order costs, without orders that may not have filled | $1,002 |
| Days on record | 45 |
| Trades | 1 |
| Worst drop from a peak | 1% |
| Money in coins, on average | 1.5% |
| Candles | 1h |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 38 on the board |
| 45-day backtest (old prices, not a track record) | -0.3% |

## Skill or luck?

- **Against holding:** the same coins, with the same average amount invested, ended with $1,009. The strategy did worse.
- **Without its best day:** $1,000. Without its best week: $1,000.

## The code

- [The strategy file](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/RSIDirectionalWithTrendSlow.py), by its author. Their license applies.
- SHA-256 of the version we run: `2660268fb9e3207fcdacb9e2f2d58676bc0fdcc91acf72977f0c86dc147389cf`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/rsidirectionalwithtrendslow/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
