# CustomStoplossWithPSAR: Freqtrade strategy, tested forward

**$1,000 of paper money became $599** after 44 days and 17 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/CustomStoplossWithPSAR.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$599** |
| After order costs, without orders that may not have filled | $679 |
| Days on record | 44 |
| Trades | 17 |
| Worst drop from a peak | 48.9% |
| Money in coins, on average | 75.4% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -40.9% |

## Skill or luck?

- **Against random entries:** it beat 1.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $692. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $704. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/CustomStoplossWithPSAR.py), by its author. Their license applies.
- SHA-256 of the version we run: `9d20f081adf0c95886afc4b5135ecac00e37c2c6fec7e9ddc64671076d71cd60`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/customstoplosswithpsar/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
