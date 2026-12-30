# A portfolio of these bots that runs itself

One wallet with $1,000 of paper money. Fixed rules pick up to 10 bots from this repo, follow them and drop the ones that fail. Nobody chooses by hand.

It starts on January 1, 2027. The rules are fixed from its first picks on, the day before.

If it started on December 30, 2026, the rules would pick these. The real picks can differ.

| Bot | Board | Its record so far |
|---|---|---|
| ClucHAnix\_hhll | spot | +1.5% after costs in 50 days in the Lab. +134% in the 4.9 years since its code last changed, +80% on the coins that were big at the time |
| BB\_RTR | spot | +3.3% after costs in 50 days in the Lab. +151% in the 4.8 years since its code last changed, +64% on the coins that were big at the time |
| Cluc5mDCA | spot | +0.5% after costs in 50 days in the Lab. +52% in the 3.9 years since its code last changed, +64% on the coins that were big at the time |
| CombinedBinHClucAndMADV3 | spot | +1.0% after costs in 50 days in the Lab. +123% in the 4.9 years since its code last changed, +17% on the coins that were big at the time |

## The rules

- **What can be picked.** Any public bot that has run in the Strategy Lab for 30 days and has a long record: at least 2 years and 50 trades on prices that are newer than its code. Spot or leverage (up to 3x). Not the AI league bots, not the yardsticks and not anybody's private code.
- **What it has to pass.** Two tests, both run by us. The Lab: it is up since the day it joined, after fees and rough order costs, on prices nobody had seen. The years: it made money after fees and another 0.2% off every trade, settled minute by minute, both on today's 20 coins and on the 20 that were the most traded when each year began, coins that died included. It also passes the check for peeking at future prices and the warm-up check.
- **Who goes first.** Bots already in the portfolio keep their slot. Then the steadiest long record: its average day, measured against how much its days swing, and how many days there are. Having the best last few weeks doesn't put a bot first, because picking that way did worse in our test.
- **No copies of the same bet.** A bot whose daily results move with one already picked (correlation above 0.7, in the long record or in the Lab) is skipped.
- **How much.** 10 slots of 10% each, at most 3 of them for leverage-board bots. A bot that trades with 2x leverage gets half a slot. A slot with no bot good enough stays in cash.
- **When it changes.** On Mondays every bot has to pass all of this again, except being up in the Lab, and empty slots are filled. On any day, a bot is dropped if the Lab stops it or it fails a check. A weak spell alone is no reason: dropping bots for that did worse in our test.
- **When it cuts a loss.** A slot down 10% since it was filled is emptied, and that bot waits 30 days. If the whole portfolio falls 20% from its best value, everything is sold and this record ends. It stays public.
- **What it pays.** Every bot's result is after a 0.1% fee and order costs on each trade. Joining or leaving a bot costs another 0.15% of what is bought or sold.
- **No looking back.** Picks are written down and published the day before they take effect. A day that has been counted is never changed.

## Check it yourself

- [picks.csv](picks.csv): every bot that went in or out, with the reason. Each pick is committed here the day before it counts, so the commit date shows it wasn't picked afterwards.
- [days.csv](days.csv): what the portfolio was worth at 00:00 UTC each day, next to holding the 20 coins.
- [portfolio.py](portfolio.py): the code that applies the rules, exactly as it runs. And [the page](https://tradingagentstack.com/portfolio/) on TradingAgentStack (tradingagentstack.com).

Paper money, not financial advice.
