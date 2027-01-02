# The 73 trades of December 3 to 5

Between the close of December 3 and the close of December 5, 2026, Bitcoin fell 18.5%. The four bots of our [first paper portfolio](../portfolio/README.md) opened 73 trades on those three days. [fills.csv](fills.csv) has every one of them: coin, minute, price and size, for the buy and for the sell.

**Why they are here:** we charge every trade what Binance's order book said, but we read the book only every 15 minutes. On a day like December 4 that's a long time. Somebody with a closer record can tell whether these fills were too kind.

## What's in the file

- They bought for $13,393 in all and made $38.49 after the exchange fee. That is 0.29% of what they bought, so if the real fills were that much worse, nothing is left.
- 46 of the 73 were opened within two hours, from 22:00 to 24:00 UTC on December 4.
- 18 were bought and sold within the same minute. All 18 lost a little.
- 19 coins, about $200 a trade, or $100 when Cluc5mDCA bought only once. Everything was sold by the end of December 5.
- Five trades of Cluc5mDCA have a 2 under `buys`: the price is the average of two buys and the minute is the first of them.

Times are UTC, the start of the minute. Prices come from Binance's spot candles. The exchange fee of 0.1% a side is in `profit_usd_after_0.1pct_fees`, the cost of the order book isn't.

| Bot | Trades | Its page |
|---|---:|---|
| ClucHAnix_hhll | 32 | [every day of its record](https://tradingagentstack.com/algo-strategies/cluchanix-hhll/) |
| Cluc5mDCA | 17 | [every day of its record](https://tradingagentstack.com/algo-strategies/cluc5mdca/) |
| BB_RTR | 14 | [every day of its record](https://tradingagentstack.com/algo-strategies/bb-rtr/) |
| CombinedBinHClucAndMADV3 | 10 | [every day of its record](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv3/) |

## Do you have the book by the minute?

Tell us in an issue what each of these would have cost at that minute. We'll publish your numbers next to ours, whichever way they go.

Paper money, not real trades, and not financial advice. We aren't affiliated with Binance, Freqtrade or the authors of these bots. TradingAgentStack (tradingagentstack.com). [Back to today's results](../README.md)
