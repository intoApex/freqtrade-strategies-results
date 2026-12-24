# SwingHighToSky: Freqtrade strategy, tested forward

**$1,000 of paper money became $732** after 45 days and 81 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/SwingHighToSky.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$732** |
| After order costs, without orders that may not have filled | $722 |
| Days on record | 45 |
| Trades | 81 |
| Worst drop from a peak | 29.4% |
| Money in coins, on average | 83.7% |
| Candles | 15m |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -25.2% |

## Skill or luck?

- **Against random entries:** it beat 77.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $688. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $685. The strategy did better.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/SwingHighToSky.py), by its author. Their license applies.
- SHA-256 of the version we run: `3778a09f02b88c1ca257e5346d6cc97ae8b7dd80a7559d003ab3a760ab1e5518`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/swinghightosky/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
