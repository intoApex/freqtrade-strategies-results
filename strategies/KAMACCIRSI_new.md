# KAMACCIRSI\_new: Freqtrade strategy, tested forward

**$1,000 of paper money became $958** after 53 days and 10 trades, as of January 2, 2027.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/KAMACCIRSI.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$958** |
| After order costs, without orders that may not have filled | $958 |
| Days on record | 53 |
| Trades | 10 |
| Worst drop from a peak | 4.2% |
| Money in coins, on average | 1.1% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 443 on the board |
| 45-day backtest (old prices, not a track record) | -3.2% |

## Skill or luck?

- **Against random entries:** it beat 0.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $994. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $959. The strategy did about the same.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/KAMACCIRSI.py), by its author. Their license applies.
- SHA-256 of the version we run: `025787aec25fcafe58d556d6bc7bf27821070db16f4c38ba3a2a386515e29852`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/kamaccirsi-new/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
