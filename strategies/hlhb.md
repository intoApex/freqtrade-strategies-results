# hlhb: Freqtrade strategy, tested forward

**$1,000 of paper money became $931** after 47 days and 31 trades, as of December 24, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/hlhb.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$931** |
| After order costs, without orders that may not have filled | $930 |
| Days on record | 47 |
| Trades | 31 |
| Worst drop from a peak | 17.7% |
| Money in coins, on average | 39.5% |
| Candles | 4h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Number 90 on the board |
| 45-day backtest (old prices, not a track record) | -12.1% |

## Skill or luck?

- **Against random entries:** it beat 97.5% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $831. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $955. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/hlhb.py), by its author. Their license applies.
- SHA-256 of the version we run: `bd4523d134b686b012947896ffd7a5a299add87ac12aa0d18fac36c9e7ca3822`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/hlhb/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
