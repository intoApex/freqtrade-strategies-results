# CombinedBinHClucAndMADV5: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,029** after 46 days and 37 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV5/CombinedBinHClucAndMADV5.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,029** |
| After order costs, without orders that may not have filled | $1,009 |
| Days on record | 46 |
| Trades | 37 |
| Worst drop from a peak | 2.1% |
| Money in coins, on average | 2.6% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 17 on the board |
| 45-day backtest (old prices, not a track record) | +2.4% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $981. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $953. The strategy did better.
- **Without its best day:** $990. Without its best week: $1,000.

## The code

- [The strategy file](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV5/CombinedBinHClucAndMADV5.py), by its author. Their license applies.
- SHA-256 of the version we run: `ec954f77cea1c12ec400a8678fdab881fd3f5ff05722f879f96ec61f25cd4414`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
