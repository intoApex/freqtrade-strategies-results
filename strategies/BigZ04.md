# BigZ04: Freqtrade strategy, tested forward

**$1,000 of paper money became $988** after 43 days and 84 trades, as of December 23, 2026.

An open-source Freqtrade strategy from [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/BigZ04/BigZ04.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$988** |
| After order costs, without orders that may not have filled | $980 |
| Days on record | 43 |
| Trades | 84 |
| Worst drop from a peak | 4.6% |
| Money in coins, on average | 11.1% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 49 on the board |
| 45-day backtest (old prices, not a track record) | -1.2% |

## Skill or luck?

- **Against random entries:** it beat 95.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $952. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,007. The strategy did worse.

## The code

- [The strategy file](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/BigZ04/BigZ04.py), by its author. Their license applies.
- SHA-256 of the version we run: `03ec618496acb3c9cbfd8e2e748f7f6b68709d9c5a623e91b1cab970d7b67c7d`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bigz04/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
