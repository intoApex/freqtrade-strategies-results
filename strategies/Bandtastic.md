# Bandtastic: Freqtrade strategy, tested forward

**$1,000 of paper money became $593** after 44 days and 427 trades, as of December 25, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/Bandtastic.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$593** |
| After order costs, without orders that may not have filled | $571 |
| Days on record | 44 |
| Trades | 427 |
| Worst drop from a peak | 43.2% |
| Money in coins, on average | 68.6% |
| Candles | 15m |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -42.6% |

## Skill or luck?

- **Against random entries:** it beat 23.2% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $655. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $725. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/Bandtastic.py), by its author. Their license applies.
- SHA-256 of the version we run: `15dcb60d49a3681241cd39645f0fe8e6dc247687bf878c2026f37bb1c5790b57`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bandtastic/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
