# Supertrend: Freqtrade strategy, tested forward

**$1,000 of paper money became $778** after 45 days and 103 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/Supertrend.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$778** |
| After order costs, without orders that may not have filled | $781 |
| Days on record | 45 |
| Trades | 103 |
| Worst drop from a peak | 26.2% |
| Money in coins, on average | 49.9% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -26.2% |

## Skill or luck?

- **Against random entries:** it beat 36.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $805. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $807. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/Supertrend.py), by its author. Their license applies.
- SHA-256 of the version we run: `c73d2dc221e2a52274b20846bed0879212eaca72916948e8c6103f4d4dd8aeea`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/supertrend/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
