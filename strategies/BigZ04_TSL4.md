# BigZ04\_TSL4: Freqtrade strategy, tested forward

**$1,000 of paper money became $958** after 45 days and 75 trades, as of December 25, 2026.

An open-source Freqtrade strategy from [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/BigZ04_TSL4.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$958** |
| After order costs, without orders that may not have filled | $951 |
| Days on record | 45 |
| Trades | 75 |
| Worst drop from a peak | 10.9% |
| Money in coins, on average | 23.8% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 114 on the board |
| 45-day backtest (old prices, not a track record) | -8.6% |

## Skill or luck?

- **Against random entries:** it beat 83.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $921. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $914. The strategy did better.

## The code

- [The strategy file](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/BigZ04_TSL4.py), by its author. Their license applies.
- SHA-256 of the version we run: `98169a55d041b30e0c9647999629f6cbaab01797947c51c9fdff32ecd3616c93`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bigz04-tsl4/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
