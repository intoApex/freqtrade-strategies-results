# TASRsiUpside4h: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,001** after 29 days and 1 trade, as of December 27, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys BTC or ETH when the 4-hour RSI rises above 70 and sells when it falls below 30: the textbook RSI trade turned around, on the view that crypto trends.

|  |  |
|---|---|
| $1,000 became | **$1,001** |
| After order costs, without orders that may not have filled | $1,001 |
| Days on record | 29 |
| Trades | 1 |
| Worst drop from a peak | 3.9% |
| Money in coins, on average | 12.9% |
| Candles | 4h |
| Type | Trend following |
| Joined | November 28, 2026 |
| Where it stands | Number 66 on the board |
| 45-day backtest (old prices, not a track record) | -1.4% |

## Skill or luck?

- **Against holding:** the same coins, with the same average amount invested, ended with $986. The strategy did better.
- **Without its best day:** $1,000. Without its best week: $1,000.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_rsi_upside.py)
- SHA-256 of the version we run: `c47c9d9b171ba926a60644bc5460d0e7b29907d998793a45b00d2b4ef0520cc0`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasrsiupside4h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
