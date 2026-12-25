# HourBasedStrategy\_5m: Freqtrade strategy, tested forward

**$1,000 of paper money became $694** after 41 days and 106 trades, as of December 25, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/HourBasedStrategy.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$694** |
| After order costs, without orders that may not have filled | $692 |
| Days on record | 41 |
| Trades | 106 |
| Worst drop from a peak | 36.1% |
| Money in coins, on average | 78.3% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -33.7% |

## Skill or luck?

- **Against random entries:** it beat 47.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $699. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $716. The strategy did worse.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/HourBasedStrategy.py), by its author. Their license applies.
- SHA-256 of the version we run: `ecd70aa783a1e696c805c82f604c78c6ce77330584180a83a83439bcf7a27c62`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/hourbasedstrategy-5m/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
