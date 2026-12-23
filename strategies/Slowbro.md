# Slowbro: Freqtrade strategy, tested forward

**$1,000 of paper money became $684** after 41 days and 5 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Slowbro.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$684** |
| After order costs, without orders that may not have filled | $684 |
| Days on record | 41 |
| Trades | 5 |
| Worst drop from a peak | 36.8% |
| Money in coins, on average | 98.2% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -34.5% |

## Skill or luck?

- **Against random entries:** it beat 0% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $692. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $704. The strategy did worse.

## The code

- [The strategy file](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Slowbro.py), by its author. Their license applies.
- SHA-256 of the version we run: `021729094e3a95a70ac5c52b23ffdf91243982106455f344f16f36847e92bbda`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/slowbro/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
