# bbandrsi: Freqtrade strategy, tested forward

**$1,000 of paper money became $709** after 41 days and 103 trades, as of December 26, 2026. We stopped running it on December 21, 2026, because it fell more than 30% from its own peak. Its record stays here.

An open-source Freqtrade strategy from [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/bbandrsi.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy when RSI is below 30 and price is also below the lower Bollinger Band. Sell when RSI is above 70 or at a profit of 10%; stop at a 25% loss. Fifteen-minute candles.

|  |  |
|---|---|
| $1,000 became | **$709** |
| After order costs, without orders that may not have filled | $780 |
| Days on record | 41 |
| Trades | 103 |
| Worst drop from a peak | 34.4% |
| Money in coins, on average | 65.9% |
| Candles | 15m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Graveyard |
| 45-day backtest (old prices, not a track record) | -35% |

## Skill or luck?

- **Against random entries:** it beat 33.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $749. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $749. The strategy did worse.

## The code

- [The strategy file](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/bbandrsi.py), by its author. Their license applies.
- SHA-256 of the version we run: `dee83a99addda204b4476684e883f82f2f5fbd9f9ef7353bd9cb1aa4c30557ed`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bbandrsi-dee83a/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
