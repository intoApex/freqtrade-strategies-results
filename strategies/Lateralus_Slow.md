# Lateralus\_Slow: Freqtrade strategy, tested forward

**$1,000 of paper money became $993** after 49 days and 75 trades, as of December 29, 2026.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Lateralus.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$993** |
| After order costs, without orders that may not have filled | $981 |
| Days on record | 49 |
| Trades | 75 |
| Worst drop from a peak | 4.5% |
| Money in coins, on average | 11.7% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 172 on the board |
| 45-day backtest (old prices, not a track record) | -1.6% |

## Skill or luck?

- **Against random entries:** it beat 92.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $930. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,002. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Lateralus.py), by its author. Their license applies.
- SHA-256 of the version we run: `77b0369ed0de8a7b22c2b5757b3862fa346e614fd00e274bcc65dbe0047c0330`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/lateralus-slow/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
