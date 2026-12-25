# CombinedBinHAndClucV8XH: Freqtrade strategy, tested forward

**$1,000 of paper money became $1,011** after 45 days and 12 trades, as of December 25, 2026.

An open-source Freqtrade strategy from [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/CombinedBinHAndClucV8XH.py). We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

|  |  |
|---|---|
| $1,000 became | **$1,011** |
| After order costs, without orders that may not have filled | $1,004 |
| Days on record | 45 |
| Trades | 12 |
| Worst drop from a peak | 0.8% |
| Money in coins, on average | 1.1% |
| Candles | 5m |
| Type | Dip buying |
| Joined | November 10, 2026 |
| Where it stands | Number 27 on the board |
| 45-day backtest (old prices, not a track record) | +0.9% |

## Skill or luck?

- **Against random entries:** it beat 97.6% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $994. That clears our 95% mark. With this many strategies some do so by luck.
- **Against holding:** the same coins, with the same average amount invested, ended with $1,016. The strategy did worse.
- **Without its best day:** $1,000. Without its best week: $997.

## The code

- [The strategy file](https://github.com/phuchust/freqtrade_strategy/blob/4a0176ed284379a060262d5943394f2ca056d3d7/CombinedBinHAndClucV8XH.py), by its author. Their license applies.
- SHA-256 of the version we run: `c31f2e1a690ff03d2020b0755754bfe070fece8b44692fa02ed0cf7ce7b745cf`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8xh/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
