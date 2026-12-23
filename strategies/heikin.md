# heikin: Freqtrade strategy, tested forward

**$1,000 of paper money became $620** after 41 days and 584 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [hansen1015/freqtrade\_strategy](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/heikin.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$620** |
| After order costs, without orders that may not have filled | $592 |
| Days on record | 41 |
| Trades | 584 |
| Worst drop from a peak | 41.9% |
| Money in coins, on average | 49.5% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -42.5% |

## Skill or luck?

- **Against random entries:** it beat 23.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $677. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $804. The strategy did worse.

## The code

- [The strategy file](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/heikin.py), by its author. Their license applies.
- SHA-256 of the version we run: `07066eafd68797351eb47db30804fbc8776de7e7e25afb651718565e7e387821`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/heikin/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
