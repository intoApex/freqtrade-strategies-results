# CofiBitStrategy: Freqtrade strategy, tested forward

**$1,000 of paper money became $508** after 44 days and 1664 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CofiBitStrategy.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$508** |
| After order costs, without orders that may not have filled | $417 |
| Days on record | 44 |
| Trades | 1664 |
| Worst drop from a peak | 49.1% |
| Money in coins, on average | 34.7% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -51.2% |

## Skill or luck?

- **Against random entries:** it beat 80.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $471. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $995. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CofiBitStrategy.py), by its author. Their license applies.
- SHA-256 of the version we run: `c565296f014ade283b684cae3ff375bd1b80c8696d7b8498b2b5915d2a6553ff`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/cofibitstrategy/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
