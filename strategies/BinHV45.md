# BinHV45: Freqtrade strategy, tested forward

**$1,000 of paper money became $966** after 49 days and 12 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/BinHV45.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$966** |
| After order costs, without orders that may not have filled | $957 |
| Days on record | 49 |
| Trades | 12 |
| Worst drop from a peak | 3.8% |
| Money in coins, on average | 0.2% |
| Candles | 1m |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Number 124 on the board |
| 45-day backtest (old prices, not a track record) | -3.4% |

## Skill or luck?

- **Against random entries:** it beat 0% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $995. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $967. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/BinHV45.py), by its author. Their license applies.
- SHA-256 of the version we run: `ae76994b6fc8dd1937d84fc6d5ef0b9d7b702f01f61f5ccf5a2870278a3422a2`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/binhv45/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
