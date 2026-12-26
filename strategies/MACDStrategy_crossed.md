# MACDStrategy\_crossed: Freqtrade strategy, tested forward

**$1,000 of paper money became $736** after 44 days and 70 trades, as of December 26, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/MACDStrategy_crossed.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy the cross only when price has just dropped fast (CCI at -50 or lower). Sell at a profit of 5%, or less the longer it holds; stop at a 30% loss. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$736** |
| After order costs, without orders that may not have filled | $793 |
| Days on record | 44 |
| Trades | 70 |
| Worst drop from a peak | 34.6% |
| Money in coins, on average | 79.6% |
| Candles | 5m |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -35.8% |

## Skill or luck?

- **Against random entries:** it beat 68.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $704. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $709. The strategy did better.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/MACDStrategy_crossed.py), by its author. Their license applies.
- SHA-256 of the version we run: `af5aed1cbb9a9d3ed519ea8649363a2cfaa95cbffe443f073d9f96b2aa91b0f6`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/macdstrategy-crossed/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
