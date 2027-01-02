# TASMtfMacd1h: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,014** after 24 days and 14 trades, as of January 2, 2027.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys Bitcoin when the hourly MACD crosses up while the daily MACD is up, and sells at the first hourly candle that closes red.

|  |  |
|---|---|
| $1,000 became | **$1,014** |
| After order costs, without orders that may not have filled | $992 |
| Days on record | 24 |
| Trades | 14 |
| Worst drop from a peak | 4.6% |
| Money in coins, on average | 5% |
| Candles | 1h |
| Type | Trend following |
| Joined | December 9, 2026 |
| Where it stands | Number 41 on the board |
| 45-day backtest (old prices, not a track record) | +1.4% |

## Skill or luck?

- **Against random entries:** it beat 89.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $971. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,047. The strategy did worse.
- **Without its best day:** $992. Without its best week: $991.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_mtf_macd.py)
- SHA-256 of the version we run: `a222c12767c31d599ed9a99e5c3bd56a3c340fcc8ab8c3647afe66313a12decb`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasmtfmacd1h/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
