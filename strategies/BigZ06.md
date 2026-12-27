# BigZ06: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,013** after 47 days and 92 trades, as of December 27, 2026.

An open-source Freqtrade strategy from [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/BigZ06/BigZ06.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,013** |
| After order costs, without orders that may not have filled | $1,005 |
| Days on record | 47 |
| Trades | 92 |
| Worst drop from a peak | 3.7% |
| Money in coins, on average | 18.2% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 24 on the board |
| 45-day backtest (old prices, not a track record) | +1.9% |

## Skill or luck?

- **Against random entries:** it beat 99.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $925. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,026. The strategy did worse.
- **Without its best day:** $998. Without its best week: $990.

## The code

- [The strategy file](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/BigZ06/BigZ06.py), by its author. Their license applies.
- SHA-256 of the version we run: `ebe5bd7ec8902f8259a0c44c252e432cddfb3e5a4225210f1d8c51f8f209323e`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bigz06/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
