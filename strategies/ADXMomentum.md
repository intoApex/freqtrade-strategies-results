# ADXMomentum: Freqtrade strategy, tested forward

**$1,000 of paper money became $781** after 45 days and 166 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ADXMomentum.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$781** |
| After order costs, without orders that may not have filled | $746 |
| Days on record | 45 |
| Trades | 166 |
| Worst drop from a peak | 26.3% |
| Money in coins, on average | 49.9% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -30% |

## Skill or luck?

- **Against random entries:** it beat 51.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $778. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $856. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ADXMomentum.py), by its author. Their license applies.
- SHA-256 of the version we run: `7ed9c2306f337a1cc49cb2e11ddf6b66397853b9c4155faa13e5cf1ea61a651a`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/adxmomentum/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
