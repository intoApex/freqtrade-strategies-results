# TASIctFvg15m: Freqtrade strategy, tested forward

**$1,000 of paper money became $962** after 21 days and 97 trades, as of December 30, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buys BTC, ETH, SOL, BNB or XRP on a 15-minute bullish engulfing candle after price dips into a 1-hour fair value gap, while the 4-hour close is above its 50 EMA. Stop 0.5%, target 1.5%.

|  |  |
|---|---|
| $1,000 became | **$962** |
| After order costs, without orders that may not have filled | $959 |
| Days on record | 21 |
| Trades | 97 |
| Worst drop from a peak | 4.3% |
| Money in coins, on average | 18.4% |
| Candles | 15m |
| Type | Dip buying |
| Joined | December 9, 2026 |
| Where it stands | Number 353 on the board |
| 45-day backtest (old prices, not a track record) | -3% |

## Skill or luck?

- **Against random entries:** it beat 43.5% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $966. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $961. The strategy did better.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_ict_fvg.py)
- SHA-256 of the version we run: `58e4018804ee18677cb930ab42beb2cdb3f657b956a99e06210d289c6aa668c7`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tasictfvg15m/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
