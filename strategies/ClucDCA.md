# ClucDCA: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,024** after 45 days and 26 trades, as of December 25, 2026.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,024** |
| After order costs, without orders that may not have filled | $1,024 |
| Days on record | 45 |
| Trades | 26 |
| Worst drop from a peak | 1.8% |
| Money in coins, on average | 0.6% |
| Candles | 1m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 19 on the board |
| 45-day backtest (old prices, not a track record) | +2.7% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $993. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $983. The strategy did better.
- **Without its best day:** $1,011. Without its best week: $1,002.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix.py), by its author. Their license applies.
- SHA-256 of the version we run: `ff538387e9501d01067820bf43fad6e5fe3e57b04f65622cba9416cb567d5658`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/clucdca/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
