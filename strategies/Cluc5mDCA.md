# Cluc5mDCA: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,009** after 45 days and 37 trades, as of December 25, 2026.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix_5m.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,009** |
| After order costs, without orders that may not have filled | $1,007 |
| Days on record | 45 |
| Trades | 37 |
| Worst drop from a peak | 4.8% |
| Money in coins, on average | 2.3% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 31 on the board |
| 45-day backtest (old prices, not a track record) | +0.2% |

## Skill or luck?

- **Against random entries:** it beat 95.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $986. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,009. The strategy did about the same.
- **Without its best day:** $1,000. Without its best week: $998.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix_5m.py), by its author. Their license applies.
- SHA-256 of the version we run: `52510c076709d7895e950e34d275d1a55674d0595ed92119b88d15a5766a2699`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cluc5mdca/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
