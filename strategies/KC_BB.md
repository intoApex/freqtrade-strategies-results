# KC\_BB: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,068** after 51 days and 26 trades, as of December 31, 2026.

An open-source Freqtrade strategy from [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/KC_BB.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Buy a sharp drop when the lower band sits about 1% to 1.5% below the edge of a similar channel (Keltner) and price is near its recent low. Sell when the rebound fades above the middle line. No fixed stop; from 3% up, a stop follows the price. Five-minute candles.

|  |  |
|---|---|
| $1,000 became | **$1,068** |
| After order costs, without orders that may not have filled | $1,062 |
| Days on record | 51 |
| Trades | 26 |
| Worst drop from a peak | 3.7% |
| Money in coins, on average | 2.3% |
| Candles | 5m |
| Type | Indicator mix |
| Joined | November 10, 2026 |
| Where it stands | Number 6 on the board |
| 45-day backtest (old prices, not a track record) | +6.4% |

## Skill or luck?

- **Against random entries:** it beat 99.8% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $981. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,053. The strategy did better.
- **Without its best day:** $1,038. Without its best week: $1,025.

## The code

- [The strategy file](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/KC_BB.py), by its author. Their license applies.
- SHA-256 of the version we run: `06f2b539e7286d92cd9c636d268fad79ddeb591d2a4d73cc7b3af2b04f733ebe`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/kc-bb/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
