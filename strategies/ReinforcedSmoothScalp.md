# ReinforcedSmoothScalp: Freqtrade strategy, tested forward

**$1,000 of paper money became $709** after 50 days and 731 trades, as of December 27, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ReinforcedSmoothScalp.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$709** |
| After order costs, without orders that may not have filled | $829 |
| Days on record | 50 |
| Trades | 731 |
| Worst drop from a peak | 29.2% |
| Money in coins, on average | 24.7% |
| Candles | 1m |
| Type | Scalping |
| Joined | November 7, 2026 |
| Where it stands | Number 242 on the board |
| 45-day backtest (old prices, not a track record) | -25.2% |

## Skill or luck?

- **Against random entries:** it beat 46.5% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $713. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $876. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ReinforcedSmoothScalp.py), by its author. Their license applies.
- SHA-256 of the version we run: `d510b70a62dfcde39697184f62b48e93cae8a6c87a67670e0fadb8bed51b73c5`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/reinforcedsmoothscalp/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
