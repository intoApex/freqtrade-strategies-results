# Supertrend: Freqtrade strategy, tested forward

**$1,000 of paper money became $786** after 54 days and 130 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/Supertrend.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$786** |
| After order costs, without orders that may not have filled | $779 |
| Days on record | 54 |
| Trades | 130 |
| Worst drop from a peak | 27.5% |
| Money in coins, on average | 50.8% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Number 419 on the board |
| 45-day backtest (old prices, not a track record) | -21.1% |

## Skill or luck?

- **Against random entries:** it beat 48.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $789. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $798. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/Supertrend.py), by its author. Their license applies.
- SHA-256 of the version we run: `c73d2dc221e2a52274b20846bed0879212eaca72916948e8c6103f4d4dd8aeea`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/supertrend/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
