# BBMod: Freqtrade strategy, tested forward

**$1,000 of paper money became $977** after 43 days and 130 trades, as of December 23, 2026.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BBMod.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$977** |
| After order costs, without orders that may not have filled | $965 |
| Days on record | 43 |
| Trades | 130 |
| Worst drop from a peak | 4.8% |
| Money in coins, on average | 4.6% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 57 on the board |
| 45-day backtest (old prices, not a track record) | -3.1% |

## Skill or luck?

- **Against random entries:** it beat 94.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $941. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,026. The strategy did worse.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BBMod.py), by its author. Their license applies.
- SHA-256 of the version we run: `d69349bd6c4a20beb5e2289b6d06b742cfd73de2b541973850f15892361ae577`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bbmod/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
