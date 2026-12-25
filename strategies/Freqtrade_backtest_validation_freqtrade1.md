# Freqtrade\_backtest\_validation\_freqtrade1: Freqtrade strategy, tested forward

**$1,000 of paper money became $695** after 44 days and 234 trades, as of December 25, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Freqtrade_backtest_validation_freqtrade1.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$695** |
| After order costs, without orders that may not have filled | $676 |
| Days on record | 44 |
| Trades | 234 |
| Worst drop from a peak | 33.4% |
| Money in coins, on average | 51.7% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -36.1% |

## Skill or luck?

- **Against random entries:** it beat 25.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $747. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $803. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Freqtrade_backtest_validation_freqtrade1.py), by its author. Their license applies.
- SHA-256 of the version we run: `758d3730e57c7337f988ac68420d8140a0bff72d99fa9182017cd1f8b160c869`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/freqtrade-backtest-validation-freqtrade1/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
