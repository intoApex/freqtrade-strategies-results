# ADXMomentum: Freqtrade strategy, tested forward

**$1,000 of paper money became $817** after 49 days and 203 trades, as of December 26, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ADXMomentum.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$817** |
| After order costs, without orders that may not have filled | $779 |
| Days on record | 49 |
| Trades | 203 |
| Worst drop from a peak | 26.3% |
| Money in coins, on average | 51.8% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Number 149 on the board |
| 45-day backtest (old prices, not a track record) | -13.1% |

## Skill or luck?

- **Against random entries:** it beat 73.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $768. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $870. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ADXMomentum.py), by its author. Their license applies.
- SHA-256 of the version we run: `7ed9c2306f337a1cc49cb2e11ddf6b66397853b9c4155faa13e5cf1ea61a651a`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/adxmomentum/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
