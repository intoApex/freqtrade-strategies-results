# BigZ03: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,017** after 43 days and 57 trades, as of December 23, 2026.

An open-source Freqtrade strategy from [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/BigZ03/BigZ03.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,017** |
| After order costs, without orders that may not have filled | $1,011 |
| Days on record | 43 |
| Trades | 57 |
| Worst drop from a peak | 3% |
| Money in coins, on average | 18.1% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 18 on the board |
| 45-day backtest (old prices, not a track record) | +0.5% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $948. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,021. The strategy did worse.
- **Without its best day:** $1,005. Without its best week: $1,001.

## The code

- [The strategy file](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/BigZ03/BigZ03.py), by its author. Their license applies.
- SHA-256 of the version we run: `cf4f30a01aa616728509d430d0b28a111d9e69de4a1c4cd0e2a00187e04057b9`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bigz03/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
