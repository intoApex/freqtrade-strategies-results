# TASWeeklyBuyBTC: Freqtrade strategy, tested forward

**$1,000 of paper money became $972** after 45 days and 1 trade, as of December 25, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Puts one 26th of the wallet into Bitcoin every 7 days and never sells. What most people mean by DCA.

|  |  |
|---|---|
| $1,000 became | **$972** |
| After order costs, without orders that may not have filled | $972 |
| Days on record | 45 |
| Trades | 1 |
| Worst drop from a peak | 5.7% |
| Money in coins, on average | 26.2% |
| Candles | 1h |
| Type | Averaging in (DCA) |
| Joined | November 10, 2026 |
| Where it stands | Our reference bots |
| 45-day backtest (old prices, not a track record) | -5.2% |

## Skill or luck?

- **Against holding:** the same coins, with the same average amount invested, ended with $920. The strategy did better.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_baselines_2.py)
- SHA-256 of the version we run: `3b3f1354ad4d30e8c6311c08828fb2485dd2ae43e221caec8e8c8863df420b5a`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasweeklybuybtc/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
