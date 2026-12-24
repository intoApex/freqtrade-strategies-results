# BinHV27F: Freqtrade strategy, tested forward

**$1,000 of paper money became $828** after 42 days and 334 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BinHV27F.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$828** |
| After order costs, without orders that may not have filled | $799 |
| Days on record | 42 |
| Trades | 334 |
| Worst drop from a peak | 18.3% |
| Money in coins, on average | 35.6% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -15.8% |

## Skill or luck?

- **Against random entries:** it beat 80.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $767. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $941. The strategy did worse.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BinHV27F.py), by its author. Their license applies.
- SHA-256 of the version we run: `68f0bfeb6092c52b9dffbd6199025e6cb49a5d952127f387e3ad1bcf60563a85`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/binhv27f/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
