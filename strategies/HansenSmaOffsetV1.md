# HansenSmaOffsetV1: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,081** after 51 days and 5 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [hansen1015/freqtrade\_strategy](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/HansenSmaOffsetV1.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,081** |
| After order costs, without orders that may not have filled | $1,081 |
| Days on record | 51 |
| Trades | 5 |
| Worst drop from a peak | 7.7% |
| Money in coins, on average | 50.6% |
| Candles | 15m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 4 on the board |
| 45-day backtest (old prices, not a track record) | +7% |

## Skill or luck?

- **Against random entries:** it beat 100% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $839. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,081. The strategy did about the same.
- **Without its best day:** $1,000. Without its best week: $1,000.

## The code

- [The strategy file](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/HansenSmaOffsetV1.py), by its author. Their license applies.
- SHA-256 of the version we run: `dd5294ed0e16a064605bf95c4c7c871afab306d2a254ce09eda65f667b40ff04`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
