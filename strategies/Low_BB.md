# Low\_BB: Freqtrade strategy, tested forward

**$1,000 of paper money became $991** after 51 days and 29 trades, as of December 28, 2026.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Low_BB.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when price is at least 2% below the lower band. Take a 4% to 5% profit if it comes within 15 minutes; stop at a 1.5% loss. One-minute candles.

|  |  |
|---|---|
| $1,000 became | **$991** |
| After order costs, without orders that may not have filled | $943 |
| Days on record | 51 |
| Trades | 29 |
| Worst drop from a peak | 1.8% |
| Money in coins, on average | 0.5% |
| Candles | 1m |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Number 195 on the board |
| 45-day backtest (old prices, not a track record) | -0.9% |

## Skill or luck?

- **Against random entries:** it beat 84.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $989. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $936. The strategy did better.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/Low_BB.py), by its author. Their license applies.
- SHA-256 of the version we run: `36e058d11b438beeab017d293558d06976e950542b6568b2207b7f42940ff63b`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/low-bb/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
