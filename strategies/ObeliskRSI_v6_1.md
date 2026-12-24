# ObeliskRSI\_v6\_1: Freqtrade strategy, tested forward

**$1,000 of paper money became $758** after 42 days and 494 trades, as of December 24, 2026. It is parked: its record fell below our bar (-15%, or what its coins did when they fell further), so we stopped running it for now. It gets another test later.

An open-source Freqtrade strategy from [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/archive/ObeliskRSI_v6_1.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when the 5-minute RSI drops below 21, or below 35 while the hourly RSI is above 60. Sell at 55, or 69 in that stronger market, or for a profit that shrinks over two hours. The stop starts at 30% and tightens to almost nothing.

|  |  |
|---|---|
| $1,000 became | **$758** |
| After order costs, without orders that may not have filled | $755 |
| Days on record | 42 |
| Trades | 494 |
| Worst drop from a peak | 24.9% |
| Money in coins, on average | 21.7% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Parked |
| 45-day backtest (old prices, not a track record) | -24% |

## Skill or luck?

- **Against random entries:** it beat 26.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $784. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $871. The strategy did worse.

## The code

- [The strategy file](https://github.com/brookmiles/freqtrade-stuff/blob/1f52e1feb037b0f1851ce85c8471e7b3e6969bd4/strategies/archive/ObeliskRSI_v6_1.py), by its author. Their license applies.
- SHA-256 of the version we run: `67657bd635589735f89bf2b0e11f871c84671312e5dc28e64985507b83aa3d6e`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/obeliskrsi-v6-1/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
