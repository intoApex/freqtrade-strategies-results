# What a backtest tells you about a free trading bot

**It tells you what to throw away. It doesn't tell you what to pick.**

People share hundreds of free bots for [Freqtrade](https://github.com/freqtrade/freqtrade), often with a backtest that looks great. We wanted to know what that backtest is worth. So we took 108 bots other people published, saved a 45-day backtest of each one on the day it joined, froze its code, and ran it on new prices with $1,000 of paper money.

| Backtest before the test | Bots | Up afterwards | Middle result | Worst | Best |
|---|---:|---:|---:|---:|---:|
| Made money | 21 | 13 | +1.8% | -6.6% | +12.7% |
| Lost 0 to 10% | 30 | 7 | -1.4% | -31.6% | +5.8% |
| Lost more than 10% | 57 | 1 | -31.9% | -98.3% | +0.1% |

![108 dots, one per bot, in three rows by backtest result. Of the bots whose backtest lost more than 10%, one is up.](chart.png)

- **A bad backtest was a real warning.** Of the 57 bots that lost more than 10% in the backtest, one was up afterwards, by 0.1%. After order costs it was down too.
- **A good backtest promised little.** 13 of the 21 were up, and the middle one made 1.8%.
- **A better backtest among the good ones meant nothing.** Inside those 21, the order in the backtest and the order afterwards had almost no link (0.10, where 1 is a perfect match). The best backtest of all made 9.4%, and that bot then lost 6.6%. The bot that did best afterwards, with 12.7%, had only the tenth best backtest.

## Why the good ones did better

Mostly because they stayed out. The coins fell about 31% during the test. The middle bot with a good backtest had 1.6% of its money in the market on average and made 16 trades. The middle bot with a bad one had 55.7% in the market and made 142 trades, each with a fee.

That isn't the whole story. Across all 108 bots, the link between the backtest and the result afterwards is 0.85. When we take out how much money each bot kept in the market, 0.70 is left. When we also take out how often it traded, 0.55 is left.

## What happened when prices went up

From December 6 to 20 the coins rose about 7%. We looked at the trades each bot opened in those days.

- Only 6 of the 21 bots with a good backtest opened any trade. 3 of the 6 made money on them.
- 50 of the 57 with a bad backtest did. 13 made money on them.
- Nobody made 7%. The best made 5.4%.
- The link with the backtest dropped from 0.85 to 0.48.

So in a falling market, a good backtest mostly tells you that a bot knows how to stay out. We can't say yet that it knows when to get back in.

## What this can't tell you

- **It's short.** 45 days of backtest and 41 to 50 days of new prices.
- **It's one kind of market.** The coins fell about 25% during the backtests and about 31% afterwards. In a rising market the bots that were always in could look like the good ones. We'll repeat this when we have one.
- **Many bots are cousins.** Several are versions of the same few ideas. Taking one from each of 64 families gives the same picture: a link of 0.79, and about 7 of 11 good backtests up.
- **The fill rules got stricter in between.** The backtests were saved in November, candle by candle. The results afterwards use 1-minute prices inside each candle, so some fills in the backtests were a bit too kind.
- **45 bots were stopped early.** We stop running a bot once it falls more than 30% from its peak, and its result stays where it was that day.
- **We drew the 10% line ourselves.** The link of 0.85 doesn't depend on it, and the chart shows every bot.

## Doesn't this contradict the famous study?

Quantopian's researchers compared 888 strategies in [All That Glitters Is Not Gold](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2745220) and found that backtest numbers said very little about what came next. Our link is much stronger. We think there are two reasons: our group includes plenty of bots that were bad from the start, and our two periods were close together with prices falling in both. Among the bots that looked good, we found what they found.

## Which bots are in it

214 bots joined between November 7 and 13, 2026. We left out 32 of our own, 9 of Freqtrade's samples, 11 exact copies, 5 that used future prices, 6 that never traded, and 43 without a backtest from the day they joined. Of those 43, 14 never got a backtest and 29 got one later, when it already overlapped the test. 20 of the 29 have a result we could look at, and they show the same thing: 6 lost more than 10% and 1 of them is up, 3 made money and 2 of them are up.

Every bot ran on Binance spot prices for the same 20 coins, with at most 5 trades open, exchange fees included, no leverage and no shorts. "Up" means worth more than $1,000 on its last day, December 20 to 27, 2026. "Order costs" are what it costs to cross the order book.

## Check it yourself

- [backtest-vs-forward.csv](backtest-vs-forward.csv): all 108 bots with both results.
- [check_numbers.py](check_numbers.py): recounts the numbers above from that file. The 0.70, the 0.55, the families and the bots we left out need more than the file holds.
- Each bot has its own page with the full record. The link is in the last column.

Found a mistake, or want the same test for another set of bots? Open an issue.

## Use it

The study and the data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit: TradingAgentStack (tradingagentstack.com), "What a backtest tells you about a free trading bot", December 2026.

These are paper results, not real money, and not financial advice. We aren't affiliated with Freqtrade, Quantopian or the authors of these bots. [Back to today's results](../README.md)
