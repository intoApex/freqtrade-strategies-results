# ElliotV8\_original\_ichiv3: Freqtrade strategy, tested forward

**$1,000 of paper money became $994** after 48 days and 5 trades, as of December 28, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/ElliotV8_original_ichiv3.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$994** |
| After order costs, without orders that may not have filled | $994 |
| Days on record | 48 |
| Trades | 5 |
| Worst drop from a peak | 0.8% |
| Money in coins, on average | 0.3% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 169 on the board |
| 45-day backtest (old prices, not a track record) | -0.6% |

## Skill or luck?

- **Against random entries:** it beat 36.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $997. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,005. The strategy did worse.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/ElliotV8_original_ichiv3.py), by its author. Their license applies.
- SHA-256 of the version we run: `adbdf79718af32e886741f4edec26e1972362ac7e0b1741762334855e5ca93f7`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/elliotv8-original-ichiv3/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
