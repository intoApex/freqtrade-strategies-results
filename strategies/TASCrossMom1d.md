# TASCrossMom1d: Freqtrade strategy, tested forward

**$1,000 of paper money became $822** after 30 days and 13 trades, as of December 29, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Every Monday, holds the four of the 20 coins with the highest 14-day return.

|  |  |
|---|---|
| $1,000 became | **$822** |
| After order costs, without orders that may not have filled | $821 |
| Days on record | 30 |
| Trades | 13 |
| Worst drop from a peak | 23.4% |
| Money in coins, on average | 81.3% |
| Candles | 1d |
| Type | Trend following |
| Joined | November 28, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -22% |

## Skill or luck?

- **Against random entries:** it beat 9.1% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $916. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $878. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_cross_momentum.py)
- SHA-256 of the version we run: `05e74aefb3ec2f14e6e81c3291166653311d4b9dcf8331f4d0624ba5dd9dee46`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tascrossmom1d/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
