# TASHmmRegime1d: Freqtrade strategy, tested forward

**$1,000 of paper money became $989** after 31 days and 6 trades, as of December 31, 2026.

Our own test bot. We froze its code the day it joined and ran it on prices it had never seen, with exchange fees.

**What it does:** A three-state Hidden Markov Model of daily returns (calm, trending, panic), refitted every week on the last 365 days. It holds BTC, ETH, SOL, BNB and XRP while the model expects tomorrow to be up and the odds of panic are under half.

|  |  |
|---|---|
| $1,000 became | **$989** |
| After order costs, without orders that may not have filled | $989 |
| Days on record | 31 |
| Trades | 6 |
| Worst drop from a peak | 3.2% |
| Money in coins, on average | 5.8% |
| Candles | 1d |
| Type | Trend following |
| Joined | November 30, 2026 |
| Where it stands | Number 289 on the board |
| 45-day backtest (old prices, not a track record) | -0.4% |

## Skill or luck?

- **Against random entries:** it beat 43.9% of 1,000 random versions of itself, with the same coins, trade lengths, stakes and fees but random entry times. The middle one ended with $992. We look for 95% or more.
- **Against holding:** the same coins, with the same average amount invested, ended with $972. The strategy did better.

## The code

- [The strategy file](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_hmm_regime.py)
- SHA-256 of the version we run: `0fb448615d8b37e1444447dda9d882deb74ce23b3ddd1be2b25ae102dae76318`
- [Every day of its record, what its code does and how to run it yourself](https://tradingagentstack.com/algo-strategies/tashmmregime1d/)

[All tested strategies](README.md) · [The summary](../README.md)

Paper results from [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Not real money and not financial advice.
