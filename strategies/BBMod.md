# BBMod: Freqtrade strategy, tested forward

**$1,000 of paper money became $974** after 51 days and 131 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BBMod.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Any of 14 buy signals. The one it uses most buys well under the middle line while the bands are wide and the longer averages point down. Sells when a fast Stochastic turns up. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$974** |
| After order costs, without orders that may not have filled | $962 |
| Days on record | 51 |
| Trades | 131 |
| Worst drop from a peak | 4.8% |
| Money in coins, on average | 3.9% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 362 on the board |
| 45-day backtest (old prices, not a track record) | -2.5% |

## Skill or luck?

- **Against random entries:** it beat 93.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $942. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,028. The strategy did worse.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BBMod.py), by its author. Their license applies.
- SHA-256 of the version we run: `d69349bd6c4a20beb5e2289b6d06b742cfd73de2b541973850f15892361ae577`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bbmod/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
