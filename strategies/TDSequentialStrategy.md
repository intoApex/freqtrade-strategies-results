# TDSequentialStrategy: Freqtrade strategy, tested forward

**$1,000 of paper money became $680** after 44 days and 132 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/TDSequentialStrategy.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$680** |
| After order costs, without orders that may not have filled | $668 |
| Days on record | 44 |
| Trades | 132 |
| Worst drop from a peak | 37.6% |
| Money in coins, on average | 56.8% |
| Candles | 1h |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -32.9% |

## Skill or luck?

- **Against random entries:** it beat 11.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $766. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $741. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/TDSequentialStrategy.py), by its author. Their license applies.
- SHA-256 of the version we run: `c146c1fa3d5d8ad5f87dd32f921d036a0a5ca95acc3109afdbf4689faf44e5b5`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tdsequentialstrategy/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
