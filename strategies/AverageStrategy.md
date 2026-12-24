# AverageStrategy: Freqtrade strategy, tested forward

**$1,000 of paper money became $799** after 46 days and 46 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/AverageStrategy.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$799** |
| After order costs, without orders that may not have filled | $796 |
| Days on record | 46 |
| Trades | 46 |
| Worst drop from a peak | 22.2% |
| Money in coins, on average | 41.2% |
| Candles | 4h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -18.3% |

## Skill or luck?

- **Against random entries:** it beat 23% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $844. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $828. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/AverageStrategy.py), by its author. Their license applies.
- SHA-256 of the version we run: `63606866fdf1cb3d71dc39a951ed0784a31686690b1c4014c12d2481c8dbf094`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/averagestrategy/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
