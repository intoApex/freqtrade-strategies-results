# MACDStrategy: Freqtrade strategy, tested forward

**$1,000 of paper money became $659** after 44 days and 56 trades, as of December 25, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/MACDStrategy.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when MACD is above its signal line, with no cross needed, and price has just dropped fast (CCI at -50 or lower). Sell at a profit of 5%, or less the longer it holds; stop at a 30% loss. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$659** |
| After order costs, without orders that may not have filled | $728 |
| Days on record | 44 |
| Trades | 56 |
| Worst drop from a peak | 40% |
| Money in coins, on average | 83.3% |
| Candles | 5m |
| Type | Trend following |
| Joined | November 7, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -26.4% |

## Skill or luck?

- **Against random entries:** it beat 20% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $713. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $680. The strategy did worse.

## The code

- [The strategy file](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/MACDStrategy.py), by its author. Their license applies.
- SHA-256 of the version we run: `80ce71ddb59191921e6dcd08101418f11e0d76d7b61471479ee5617605d22d55`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/macdstrategy/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
