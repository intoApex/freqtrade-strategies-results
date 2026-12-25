# CombinedBinHClucAndMADV9: Freqtrade strategy, tested forward

**$1,000 of paper money became $976** after 45 days and 107 trades, as of December 25, 2026.

An open-source Freqtrade strategy from [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV9/CombinedBinHClucAndMADV9.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$976** |
| After order costs, without orders that may not have filled | $967 |
| Days on record | 45 |
| Trades | 107 |
| Worst drop from a peak | 4.9% |
| Money in coins, on average | 8.4% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 105 on the board |
| 45-day backtest (old prices, not a track record) | -2.4% |

## Skill or luck?

- **Against random entries:** it beat 90.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $943. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,035. The strategy did worse.

## The code

- [The strategy file](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV9/CombinedBinHClucAndMADV9.py), by its author. Their license applies.
- SHA-256 of the version we run: `f7a3a773911e657ff86219c0a3cbead946597ca2c7304708e45aeb1bd566edd8`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv9/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
