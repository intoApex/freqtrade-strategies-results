# TASTrendEnsemble1d: Freqtrade strategy, tested forward

**$1,000 of paper money became $994** after 33 days and 15 trades, as of December 31, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** Nine breakout models, from 5 to 360 days, on BTC, ETH, SOL, BNB and XRP, each with a stop that only rises. It holds the share of models that are long, scaled to 25% yearly volatility.

|  |  |
|---|---|
| $1,000 became | **$994** |
| After order costs, without orders that may not have filled | $994 |
| Days on record | 33 |
| Trades | 15 |
| Worst drop from a peak | 0.7% |
| Money in coins, on average | 3.7% |
| Candles | 1d |
| Type | Trend following |
| Joined | November 28, 2026 |
| Where it stands | Number 254 on the board |
| 45-day backtest (old prices, not a track record) | -0.7% |

## Skill or luck?

- **Against random entries:** it beat 39.3% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $995. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $993. The strategy did about the same.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_concretum_trend.py)
- SHA-256 of the version we run: `de7edfb771c7b5ecb1050c22c46fa64e512a09235c9e96ccfe1ae6c077bf07cb`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tastrendensemble1d/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
