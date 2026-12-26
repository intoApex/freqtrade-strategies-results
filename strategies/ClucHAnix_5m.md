# ClucHAnix\_5m: Freqtrade strategy, tested forward

**$1,000 of paper money became $975** after 46 days and 37 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix_5m.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$975** |
| After order costs, without orders that may not have filled | $973 |
| Days on record | 46 |
| Trades | 37 |
| Worst drop from a peak | 9.8% |
| Money in coins, on average | 3.7% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 117 on the board |
| 45-day backtest (old prices, not a track record) | -2.1% |

## Skill or luck?

- **Against random entries:** it beat 47.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $977. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,035. The strategy did worse.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix_5m.py), by its author. Their license applies.
- SHA-256 of the version we run: `52510c076709d7895e950e34d275d1a55674d0595ed92119b88d15a5766a2699`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluchanix-5m/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
