# BBRSITV: Freqtrade strategy, tested forward

**$1,000 of paper money became $986** after 48 days and 3 trades, as of December 28, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BBRSITV.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** The bands go around RSI instead of price: buy when RSI drops below its lower band while a momentum gauge is high. Sell above the upper band or at a profit of 10%; stop at a 25% loss. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$986** |
| After order costs, without orders that may not have filled | $986 |
| Days on record | 48 |
| Trades | 3 |
| Worst drop from a peak | 1.9% |
| Money in coins, on average | 0.4% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 233 on the board |
| 45-day backtest (old prices, not a track record) | -1.4% |

## Skill or luck?

- **Against holding:** the same coins, with the same average amount invested, ended with $1,003. The strategy did worse.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BBRSITV.py), by its author. Their license applies.
- SHA-256 of the version we run: `e3c5b42156fe511215de4071aba9ab87c3e752c9332bcb925fde0807d94afa90`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/bbrsitv/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
