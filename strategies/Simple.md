# Simple: Freqtrade strategy, tested forward

**$1,000 of paper money became $652** after 44 days and 270 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Simple.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$652** |
| After order costs, without orders that may not have filled | $629 |
| Days on record | 44 |
| Trades | 270 |
| Worst drop from a peak | 44.4% |
| Money in coins, on average | 80.7% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -43.5% |

## Skill or luck?

- **Against random entries:** it beat 62.5% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $623. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $688. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Simple.py), by its author. Their license applies.
- SHA-256 of the version we run: `812a8d63b0e0ddff6b9bae582c4d573ab9a4ffec6dd0d1c5b8f8180f11db6d0b`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/simple/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
