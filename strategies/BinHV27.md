# BinHV27: Freqtrade strategy, tested forward

**$1,000 of paper money became $833** after 48 days and 386 trades, as of December 25, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/BinHV27.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$833** |
| After order costs, without orders that may not have filled | $836 |
| Days on record | 48 |
| Trades | 386 |
| Worst drop from a peak | 19.7% |
| Money in coins, on average | 35.4% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Number 129 on the board |
| 45-day backtest (old prices, not a track record) | -17.8% |

## Skill or luck?

- **Against random entries:** it beat 84.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $759. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $989. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/BinHV27.py), by its author. Their license applies.
- SHA-256 of the version we run: `e94ea092f9d277f29ce593f5adc1d9efffb846c27f1c1abfa51c57f1c53257b5`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/binhv27/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
