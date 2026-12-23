# CombinedBinHClucAndMADV3: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,018** after 43 days and 18 trades, as of December 23, 2026.

An open-source Freqtrade strategy from [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV3/CombinedBinHClucAndMADV3.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,018** |
| After order costs, without orders that may not have filled | $1,012 |
| Days on record | 43 |
| Trades | 18 |
| Worst drop from a peak | 2.3% |
| Money in coins, on average | 1.1% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 17 on the board |
| 45-day backtest (old prices, not a track record) | +2% |

## Skill or luck?

- **Against random entries:** it beat 99.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $990. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $982. The strategy did better.
- **Without its best day:** $1,005. Without its best week: $997.

## The code

- [The strategy file](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV3/CombinedBinHClucAndMADV3.py), by its author. Their license applies.
- SHA-256 of the version we run: `4ca3200a239bf843a26cda39bdc4bd0a4cf67ed5d7de7ff8d196781d7a042840`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv3/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
