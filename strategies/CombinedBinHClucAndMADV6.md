# CombinedBinHClucAndMADV6: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,023** after 52 days and 35 trades, as of January 1, 2027.

An open-source Freqtrade strategy from [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV6/CombinedBinHClucAndMADV6.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,023** |
| After order costs, without orders that may not have filled | $999 |
| Days on record | 52 |
| Trades | 35 |
| Worst drop from a peak | 2.1% |
| Money in coins, on average | 2.3% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 30 on the board |
| 45-day backtest (old prices, not a track record) | +2.2% |

## Skill or luck?

- **Against random entries:** it beat 99.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $982. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $977. The strategy did better.
- **Without its best day:** $993. Without its best week: $1,003.

## The code

- [The strategy file](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV6/CombinedBinHClucAndMADV6.py), by its author. Their license applies.
- SHA-256 of the version we run: `5a2e13597c2efd601245592fae584697b5d9338f69dea4135a99de832a4b8b08`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv6/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
