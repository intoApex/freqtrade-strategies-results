# EMAPriceCrossoverWithThreshold: Freqtrade strategy, tested forward

**$1,000 of paper money became $911** after 53 days and 24 trades, as of January 2, 2027.

An open-source Freqtrade strategy from [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/EMAPriceCrossoverWithThreshold.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$911** |
| After order costs, without orders that may not have filled | $910 |
| Days on record | 53 |
| Trades | 24 |
| Worst drop from a peak | 11.1% |
| Money in coins, on average | 7.4% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 507 on the board |
| 45-day backtest (old prices, not a track record) | -5.9% |

## Skill or luck?

- **Against random entries:** it beat 3.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $977. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $911. The strategy did about the same.

## The code

- [The strategy file](https://github.com/paulcpk/freqtrade-strategies-that-work/blob/1e154a2f6b9aeecbaacb7db5ed6b866603daee2c/EMAPriceCrossoverWithThreshold.py), by its author. Their license applies.
- SHA-256 of the version we run: `4bdf1cc26bb32bcae7b745c8d23482f39b73bcb0b1192a1b899f3362b0847df2`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/emapricecrossoverwiththreshold/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
