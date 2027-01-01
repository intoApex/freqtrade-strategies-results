# CMCWinner: Freqtrade strategy, tested forward

**$1,000 of paper money became $816** after 55 days and 316 trades, as of January 1, 2027.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CMCWinner.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$816** |
| After order costs, without orders that may not have filled | $784 |
| Days on record | 55 |
| Trades | 316 |
| Worst drop from a peak | 20.3% |
| Money in coins, on average | 16.4% |
| Candles | 15m |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Number 471 on the board |
| 45-day backtest (old prices, not a track record) | -15% |

## Skill or luck?

- **Against random entries:** it beat 23% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $847. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $837. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CMCWinner.py), by its author. Their license applies.
- SHA-256 of the version we run: `0529996f7e895c3c15ee143f1f0c5ff75d78fd6522856ba0daa55b94437bfc3f`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cmcwinner/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
