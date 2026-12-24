# CombinedBinHAndCluc: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,026** after 47 days and 55 trades, as of December 24, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CombinedBinHAndCluc.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,026** |
| After order costs, without orders that may not have filled | $998 |
| Days on record | 47 |
| Trades | 55 |
| Worst drop from a peak | 2.3% |
| Money in coins, on average | 2.6% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Number 13 on the board |
| 45-day backtest (old prices, not a track record) | +3.5% |

## Skill or luck?

- **Against random entries:** it beat 99.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $973. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $986. The strategy did better.
- **Without its best day:** $1,009. Without its best week: $996.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CombinedBinHAndCluc.py), by its author. Their license applies.
- SHA-256 of the version we run: `546256271db535f1e326130c6b2d9849dd9a5efb602eb92ed45dad282967f45d`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/combinedbinhandcluc/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
