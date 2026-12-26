# mabStra: Freqtrade strategy, tested forward

**$1,000 of paper money became $623** after 44 days and 45 trades, as of December 26, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/mabStra.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$623** |
| After order costs, without orders that may not have filled | $622 |
| Days on record | 44 |
| Trades | 45 |
| Worst drop from a peak | 44.4% |
| Money in coins, on average | 67.6% |
| Candles | 4h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -35.7% |

## Skill or luck?

- **Against random entries:** it beat 8.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $714. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $711. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/mabStra.py), by its author. Their license applies.
- SHA-256 of the version we run: `1c483a549398a0244ca6d87f9736a76ed462056aca8a5ee9affd9aa65efd9393`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/mabstra/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
