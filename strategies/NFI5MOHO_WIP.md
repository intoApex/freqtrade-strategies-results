# NFI5MOHO\_WIP: Freqtrade strategy, tested forward

**$1,000 of paper money became $992** after 47 days and 10 trades, as of December 27, 2026.

An open-source Freqtrade strategy from [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/NFI5MOHO_WIP.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$992** |
| After order costs, without orders that may not have filled | $990 |
| Days on record | 47 |
| Trades | 10 |
| Worst drop from a peak | 3.3% |
| Money in coins, on average | 1.2% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 147 on the board |
| 45-day backtest (old prices, not a track record) | -0.8% |

## Skill or luck?

- **Against random entries:** it beat 48.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $992. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,012. The strategy did worse.

## The code

- [The strategy file](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/NFI5MOHO_WIP.py), by its author. Their license applies.
- SHA-256 of the version we run: `245f4ab9c80fda0f44ae0425cf8c5f5ca67ba9f7ec6979a7d9b9647f3b0e4048`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/nfi5moho-wip/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
