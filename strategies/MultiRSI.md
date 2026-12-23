# MultiRSI: Freqtrade strategy, tested forward

**$1,000 of paper money became $675** after 44 days and 596 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/MultiRSI.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when the 5-minute RSI is 20 points below the 40-minute RSI and the short average is above the long one. Sell at a profit of 1%, or when the 5-minute RSI passes both slower ones; stop at a 5% loss.

|  |  |
|---|---|
| $1,000 became | **$675** |
| After order costs, without orders that may not have filled | $638 |
| Days on record | 44 |
| Trades | 596 |
| Worst drop from a peak | 32.7% |
| Money in coins, on average | 29.9% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -32.6% |

## Skill or luck?

- **Against random entries:** it beat 11.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $737. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $893. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/MultiRSI.py), by its author. Their license applies.
- SHA-256 of the version we run: `0bd453350bdf32db4355277d79a3c7268d166d043bab59e30403a1e97687aa06`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/multirsi/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
