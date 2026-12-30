# TASFlowFadeLong1m: Freqtrade strategy, tested forward

**$1,000 of paper money became $988** after 32 days and 27 trades, as of December 30, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys a one-minute struggle at the lower Bollinger band (heavy volume, little progress, sellers giving way) in a choppy market, when the middle band is at least 0.5% away.

|  |  |
|---|---|
| $1,000 became | **$988** |
| After order costs, without orders that may not have filled | $988 |
| Days on record | 32 |
| Trades | 27 |
| Worst drop from a peak | 1.4% |
| Money in coins, on average | 0.7% |
| Candles | 1m |
| Type | Scalping |
| Joined | November 28, 2026 |
| Where it stands | Number 226 on the board |
| 45-day backtest (old prices, not a track record) | -1.6% |

## Skill or luck?

- **Against random entries:** it beat 28.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $989. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,004. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_flow_fade_spot.py)
- SHA-256 of the version we run: `6bc39bdc63ecd4fa0e26f103ab9d8a704ae4b2632371a4c717a743eedc74d435`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasflowfadelong1m/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
