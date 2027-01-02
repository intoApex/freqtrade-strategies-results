# TASRsi2Pedma1d: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,049** after 24 days and 8 trades, as of January 2, 2027.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys BTC, ETH, XRP, LTC or BCH when the 2-day RSI closes under 10, and sells after a close above the previous day's high.

|  |  |
|---|---|
| $1,000 became | **$1,049** |
| After order costs, without orders that may not have filled | $1,049 |
| Days on record | 24 |
| Trades | 8 |
| Worst drop from a peak | 3.8% |
| Money in coins, on average | 14.9% |
| Candles | 1d |
| Type | Dip buying |
| Joined | December 9, 2026 |
| Where it stands | Number 10 on the board |
| 45-day backtest (old prices, not a track record) | -4.7% |

## Skill or luck?

- **Against random entries:** it beat 98.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $1,000. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,080. The strategy did worse.
- **Without its best day:** $1,028. Without its best week: $1,009.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_pedma.py)
- SHA-256 of the version we run: `a7b75c3a7185ffe3b6024c7dfbb7f23548bb114ee4ce9021e78758b2df2cdc57`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasrsi2pedma1d/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
