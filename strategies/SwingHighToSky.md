# SwingHighToSky: Freqtrade strategy, tested forward

**$1,000 of paper money became $782** after 55 days and 101 trades, as of January 1, 2027.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/SwingHighToSky.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$782** |
| After order costs, without orders that may not have filled | $759 |
| Days on record | 55 |
| Trades | 101 |
| Worst drop from a peak | 29.4% |
| Money in coins, on average | 81.4% |
| Candles | 15m |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Number 479 on the board |
| 45-day backtest (old prices, not a track record) | -16.5% |

## Skill or luck?

- **Against random entries:** it beat 90.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $684. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $712. The strategy did better.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/SwingHighToSky.py), by its author. Their license applies.
- SHA-256 of the version we run: `3778a09f02b88c1ca257e5346d6cc97ae8b7dd80a7559d003ab3a760ab1e5518`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/swinghightosky/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
