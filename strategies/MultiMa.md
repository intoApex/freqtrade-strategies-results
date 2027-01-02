# MultiMa: Freqtrade strategy, tested forward

**$1,000 of paper money became $994** after 56 days and 3 trades, as of January 2, 2027.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/MultiMa.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$994** |
| After order costs, without orders that may not have filled | $994 |
| Days on record | 56 |
| Trades | 3 |
| Worst drop from a peak | 3.4% |
| Money in coins, on average | 1% |
| Candles | 4h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Number 216 on the board |
| 45-day backtest (old prices, not a track record) | +1% |

## Skill or luck?

- **Against holding:** the same coins, with the same average amount invested, ended with $998. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/MultiMa.py), by its author. Their license applies.
- SHA-256 of the version we run: `cae77a6c8f983377e392a2c66bfc541e7c1400fae03c3a413194902b2eda6626`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/multima/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
