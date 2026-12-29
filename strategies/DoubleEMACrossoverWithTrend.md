# DoubleEMACrossoverWithTrend: Freqtrade strategy, tested forward

**$1,000 of paper money became $890** after 49 days and 72 trades, as of December 29, 2026.

An open-source Freqtrade strategy from [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/DoubleEMACrossoverWithTrend.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$890** |
| After order costs, without orders that may not have filled | $883 |
| Days on record | 49 |
| Trades | 72 |
| Worst drop from a peak | 11.2% |
| Money in coins, on average | 15.8% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 334 on the board |
| 45-day backtest (old prices, not a track record) | -10.9% |

## Skill or luck?

- **Against random entries:** it beat 21.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $926. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $926. The strategy did worse.

## The code

- [The strategy file](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/DoubleEMACrossoverWithTrend.py), by its author. Their license applies.
- SHA-256 of the version we run: `d21d384643620fcef42071a3db9e80d06621a3eccb37c09e082e5df45be2202d`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/doubleemacrossoverwithtrend/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
