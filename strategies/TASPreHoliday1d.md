# TASPreHoliday1d: Freqtrade strategy, tested forward

**$1,000 of paper money became $999** after 17 days and 1 trade, as of December 26, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys Bitcoin around US market holidays (the day before, of and after) only on a close above the prior 5 closes, and sells a day later.

|  |  |
|---|---|
| $1,000 became | **$999** |
| After order costs, without orders that may not have filled | $999 |
| Days on record | 17 |
| Trades | 1 |
| Worst drop from a peak | 0.1% |
| Money in coins, on average | 0% |
| Candles | 1d |
| Type | Indicator mix |
| Joined | December 9, 2026 |
| Where it stands | Number 73 on the board |
| 45-day backtest (old prices, not a track record) | +0% |

## Skill or luck?

- **Against holding:** the same coins, with the same average amount invested, ended with $1,000. The strategy did worse.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_pre_holiday.py)
- SHA-256 of the version we run: `949b4fd07ce06831e80a177cff54141175f54d13eb0ec4522bbe29fc0332cc7e`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/taspreholiday1d/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
