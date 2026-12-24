# UniversalMACD: Freqtrade strategy, tested forward

**$1,000 of paper money became $990** after 47 days and 37 trades, as of December 24, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/UniversalMACD.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** No cross at all: buy when the fast average is 1.2% to 1.4% below the slow one. Sell for 3% after an hour, or for any profit after about three. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$990** |
| After order costs, without orders that may not have filled | $980 |
| Days on record | 47 |
| Trades | 37 |
| Worst drop from a peak | 7.9% |
| Money in coins, on average | 17.5% |
| Candles | 5m |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Number 58 on the board |
| 45-day backtest (old prices, not a track record) | -1.1% |

## Skill or luck?

- **Against random entries:** it beat 96.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $903. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $968. The strategy did better.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/UniversalMACD.py), by its author. Their license applies.
- SHA-256 of the version we run: `b3a62e0d8a26024e7ab5f3613d0964e3954373bc3735c1ffd0678d84ce1b1e32`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/universalmacd/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
