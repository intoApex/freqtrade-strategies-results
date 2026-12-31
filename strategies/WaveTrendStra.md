# WaveTrendStra: Freqtrade strategy, tested forward

**$1,000 of paper money became $785** after 51 days and 154 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/WaveTrendStra.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$785** |
| After order costs, without orders that may not have filled | $758 |
| Days on record | 51 |
| Trades | 154 |
| Worst drop from a peak | 24.2% |
| Money in coins, on average | 52.9% |
| Candles | 4h |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 420 on the board |
| 45-day backtest (old prices, not a track record) | -13.7% |

## Skill or luck?

- **Against random entries:** it beat 59.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $767. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $881. The strategy did worse.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/WaveTrendStra.py), by its author. Their license applies.
- SHA-256 of the version we run: `7167d7a967d9438407ac8fe6c949a7332839ff7a71833d0969dceb12a9b6c0ad`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/wavetrendstra/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
