# ClucHAnix\_5m1: Freqtrade strategy, tested forward

**$1,000 of paper money became $988** after 46 days and 79 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/ClucHAnix_5mTB1.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$988** |
| After order costs, without orders that may not have filled | $980 |
| Days on record | 46 |
| Trades | 79 |
| Worst drop from a peak | 11.3% |
| Money in coins, on average | 3.2% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 100 on the board |
| 45-day backtest (old prices, not a track record) | -1.2% |

## Skill or luck?

- **Against random entries:** it beat 92.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $964. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $896. The strategy did better.

## The code

- [The strategy file](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/ClucHAnix_5mTB1.py), by its author. Their license applies.
- SHA-256 of the version we run: `b360b019fc39aa4b21ec35e88f75d9db03536aa79aeae24f4c30976bd109492b`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluchanix-5m1/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
