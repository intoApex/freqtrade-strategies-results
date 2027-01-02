# Busy bots lose

**We ran 622 free trading bots over years their authors hadn't seen. Of the 353 that trade once a day or more, 9 made money. Of the 269 that trade less, 78 did.**

| How often it trades | Bots | Made money | The middle $1,000 became | Did better than holding the coins |
|---|---:|---:|---:|---:|
| 3 times a day or more | 217 | 0 | $0 | 0 |
| Once or twice a day | 136 | 9 | $119 | 24 |
| Every 1 to 3 days | 179 | 46 | $666 | 110 |
| Less often | 90 | 32 | $806 | 57 |

![622 dots, one per bot. Left of once a day many end above $1,000. To the right nearly all end at zero.](chart.png)

Just holding the same coins lost 62% in the middle case. These were bad years for most coins that aren't Bitcoin.

## The $11 million bot

One of the files makes about 52 trades a day. If trading were free, it would have turned $1,000 into $11,423,736.

With the exchange fee, it turned $1,000 into less than 5 cents.

Nothing is wrong with the arithmetic. Before costs it earned about 0.1% on each of its 49,050 trades. The exchange takes 0.2% for a buy and a sell. We don't believe the $11 million either: it only shows what a test without costs can print.

## Is it just the costs?

Partly. Above, a buy and a sell together cost 0.4%: the exchange fee, and something for fills that are never perfect. For 456 of the bots we counted every trade again with other costs:

| A buy and a sell cost | Once a day or more | Less often |
|---|---:|---:|
| 0.4% | 7 of 245 made money | 59 of 211 |
| 0.2%, only the exchange fee | 26 of 245 | 89 of 211 |
| nothing | 75 of 245 | 115 of 211 |

So even if trading were free, the busy ones would do worse.

## Is it the candle size?

It doesn't look like it. Among bots on 5-minute candles the gap is the same: 9 of 192 busy ones made money, and 59 of 164 slower ones. On daily candles it was 0 of 8 and 10 of 37.

## How we ran them

- Every bot is a public [Freqtrade](https://github.com/freqtrade/freqtrade) file from one of 73 GitHub projects. We changed nothing and tuned nothing.
- Each one starts when its author last changed the code, or on January 1, 2022 if that was earlier, and runs to November 7, 2026. So nobody could fit it to the prices it gets here.
- The coins are the 20 that were the most traded on Binance when each year began, including ones that died later. No leverage, no shorts, at most five trades open, a fifth of the account in each.
- 192 bots ran minute by minute inside each candle, the others candle by candle, which can flatter a bot with tight stops.
- At least two years of prices and 50 trades for each bot. Files that look into the future are out.
- October 10 and 11, 2025 are left out. One crash day made or broke too many bots.
- Together they made 5,425,095 trades.

## What this can't tell you

- **Prices mostly fell.** A bot that trades rarely also sits out more of a fall. In a long rise the busy ones may look better than they do here.
- **622 files aren't 622 ideas.** Many are versions of the same few.
- **It says nothing about market makers** or anyone with real speed. They earn the gap between buying and selling. These bots pay it.
- **Slow isn't enough.** 191 of the 269 slow ones lost money too.

## Check it yourself

- [busy-bots.csv](busy-bots.csv): all 622 bots with their source, trades and results.
- [check_numbers.py](check_numbers.py): recounts every number above from that file.
- Each bot has its own page with the full record. The link is in the last column.

Counted on January 2, 2027. The same table is counted again every day on [our site](https://tradingagentstack.com/algo-strategies/#how-often), where you can type in how often your own bot trades.

Do you run a bot that trades every day and makes money after costs? Open an issue and tell us what it does differently. We'd like to test it.

## Use it

The study and the data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit: TradingAgentStack (tradingagentstack.com), "Busy bots lose", January 2027.

These are results on old prices, not real money, and not financial advice. We aren't affiliated with Freqtrade or with the authors of these bots. [Back to today's results](../README.md)
