# AwesomeMacd: Freqtrade strategy, tested forward

**$1,000 of paper money became $707** after 44 days and 72 trades, as of December 25, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/AwesomeMacd.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when MACD is above zero and the Awesome Oscillator turns positive. Sell at a 10% profit; stop at a 25% loss.

|  |  |
|---|---|
| $1,000 became | **$707** |
| After order costs, without orders that may not have filled | $728 |
| Days on record | 44 |
| Trades | 72 |
| Worst drop from a peak | 33.5% |
| Money in coins, on average | 51.9% |
| Candles | 1h |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -23.7% |

## Skill or luck?

- **Against random entries:** it beat 12.4% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $790. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $775. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/AwesomeMacd.py), by its author. Their license applies.
- SHA-256 of the version we run: `8872b23514791b1e81a67e9d486e4efdd20fc08732ee5c0bf87312a82ff8a4c7`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/awesomemacd/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
