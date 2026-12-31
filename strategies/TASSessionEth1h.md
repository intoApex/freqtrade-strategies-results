# TASSessionEth1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,129** after 22 days and 11 trades, as of December 31, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Holds Ether every night from 17:00 to 05:00 UTC, and through the day as well when the previous day session (05:00 to 17:00) fell.

|  |  |
|---|---|
| $1,000 became | **$1,129** |
| After order costs, without orders that may not have filled | $1,131 |
| Days on record | 22 |
| Trades | 11 |
| Worst drop from a peak | 10.6% |
| Money in coins, on average | 80.3% |
| Candles | 1h |
| Type | Indicator mix |
| Joined | December 9, 2026 |
| Where it stands | Number 1 on the board |
| 45-day backtest (old prices, not a track record) | -13.7% |

## Skill or luck?

- **Against random entries:** it beat 71.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $1,053. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,123. The strategy did better.
- **Without its best day:** $1,045. Without its best week: $1,021.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_session_eth.py)
- SHA-256 of the version we run: `3c48c4621154aabce68a242964819998635bc13f78ce62ddeb0b9acb284b2bd9`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tassessioneth1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
