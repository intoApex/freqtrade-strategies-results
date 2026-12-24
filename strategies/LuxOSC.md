# LuxOSC: Freqtrade strategy, tested forward

**$1,000 of paper money became $624** after 41 days and 179 trades, as of December 24, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/LuxOSC.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$624** |
| After order costs, without orders that may not have filled | $676 |
| Days on record | 41 |
| Trades | 179 |
| Worst drop from a peak | 38.8% |
| Money in coins, on average | 62.9% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -38.9% |

## Skill or luck?

- **Against random entries:** it beat 7.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $756. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $719. The strategy did worse.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/LuxOSC.py), by its author. Their license applies.
- SHA-256 of the version we run: `4eb4f180d5a086b67fea053de007f8b462a0a6d3dc46f4f76d891a88869851b6`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/luxosc/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
