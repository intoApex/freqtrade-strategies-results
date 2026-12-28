# Combined\_NFIv7\_SMA: Freqtrade strategy, tested forward

**$1,000 of paper money became $991** after 48 days and 12 trades, as of December 28, 2026.

An open-source Freqtrade strategy from [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/Combined_NFIv7_SMA.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$991** |
| After order costs, without orders that may not have filled | $991 |
| Days on record | 48 |
| Trades | 12 |
| Worst drop from a peak | 3.6% |
| Money in coins, on average | 1.9% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 194 on the board |
| 45-day backtest (old prices, not a track record) | -1.7% |

## Skill or luck?

- **Against random entries:** it beat 52.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $990. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,005. The strategy did worse.

## The code

- [The strategy file](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/Combined_NFIv7_SMA.py), by its author. Their license applies.
- SHA-256 of the version we run: `062f3d84d7aa9c6dff790040c64c9a204ae66df779a40f292ff22245199ae47a`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/combined-nfiv7-sma/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
