# BinHV27F: Freqtrade strategy, tested forward

**$1,000 of paper money became $759** after 53 days and 417 trades, as of January 2, 2027.

An open-source Freqtrade strategy from [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BinHV27F.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$759** |
| After order costs, without orders that may not have filled | $723 |
| Days on record | 53 |
| Trades | 417 |
| Worst drop from a peak | 24.3% |
| Money in coins, on average | 34.4% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 535 on the board |
| 45-day backtest (old prices, not a track record) | -18.5% |

## Skill or luck?

- **Against random entries:** it beat 53.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $754. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $918. The strategy did worse.

## The code

- [The strategy file](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/BinHV27F.py), by its author. Their license applies.
- SHA-256 of the version we run: `68f0bfeb6092c52b9dffbd6199025e6cb49a5d952127f387e3ad1bcf60563a85`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/binhv27f/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
