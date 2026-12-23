# BbandRsi: Freqtrade strategy, tested forward

**$1,000 of paper money became $758** after 44 days and 30 trades, as of December 23, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/BbandRsi.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when RSI is below 30 and price is also below the lower Bollinger Band. Sell when RSI is above 70 or at a profit of 10%; stop at a 25% loss. One-hour candles.

|  |  |
|---|---|
| $1,000 became | **$758** |
| After order costs, without orders that may not have filled | $805 |
| Days on record | 44 |
| Trades | 30 |
| Worst drop from a peak | 32.8% |
| Money in coins, on average | 68.2% |
| Candles | 1h |
| Type | Dip buying |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -24.5% |

## Skill or luck?

- **Against random entries:** it beat 62.7% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $737. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $768. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/BbandRsi.py), by its author. Their license applies.
- SHA-256 of the version we run: `65718e8d0c14094b67be82b66238ea60a4af4bbf6fd9a6e1879dad5c48125547`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bbandrsi/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
