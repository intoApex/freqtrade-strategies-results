# FixedRiskRewardLoss: Freqtrade strategy, tested forward

**$1,000 of paper money became $650** after 44 days and 5 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/FixedRiskRewardLoss.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$650** |
| After order costs, without orders that may not have filled | $797 |
| Days on record | 44 |
| Trades | 5 |
| Worst drop from a peak | 41.4% |
| Money in coins, on average | 98.9% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -37.9% |

## Skill or luck?

- **Against random entries:** it beat 99.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $650. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $682. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/FixedRiskRewardLoss.py), by its author. Their license applies.
- SHA-256 of the version we run: `338fc39a8f236d0ddb79c0f7e6a1f593be721bdb2a598815347e0883cc7696fc`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/fixedriskrewardloss/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
