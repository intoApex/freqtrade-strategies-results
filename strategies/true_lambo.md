# true\_lambo: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,009** after 49 days and 18 trades, as of December 29, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/true_lambo/true_lambo.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,009** |
| After order costs, without orders that may not have filled | $1,003 |
| Days on record | 49 |
| Trades | 18 |
| Worst drop from a peak | 2.2% |
| Money in coins, on average | 0.8% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 31 on the board |
| 45-day backtest (old prices, not a track record) | +0.9% |

## Skill or luck?

- **Against random entries:** it beat 97.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $991. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $982. The strategy did better.
- **Without its best day:** $999. Without its best week: $991.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/true_lambo/true_lambo.py), by its author. Their license applies.
- SHA-256 of the version we run: `c8009a5ea73e3f6ac5ca03902c0115f827438403801167a84699cc5bdc313dd7`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/true-lambo/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
