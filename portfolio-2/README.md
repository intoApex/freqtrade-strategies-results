# A portfolio with one slot for each kind of trade

One wallet with $1,000 of paper money. The [first portfolio](../portfolio/README.md) picked four bots from this repo, and readers on Reddit saw what its rules missed: the four buy the same crashes at the same moment. Here bots of one kind share one slot, and our own strategies have theirs.

It starts on January 3, 2027.

| Kind of trade | In it |
|---|---|
| Twenty coins, ten up and ten down | our own |
| Crash buyers | ClucHAnix\_hhll, BB\_RTR, Cluc5mDCA, CombinedBinHClucAndMADV3 |
| Dip buyers | nothing passes yet |
| A calendar rule for US funds | nothing passes yet |

## The rules

- **One slot per kind of trade.** Crash buyers, dip buyers and each of our own strategies are kinds of their own. Public bots are sorted by what the coin had done before they bought it, in all their trades since 2022, not by their names. However many bots of one kind pass, they share one slot.
- **What gets in.** Public bots: up in our Strategy Lab after at least 30 days, and up over at least 2 years and 50 trades on prices newer than their code, on today's coins and on the coins that were big at the time. Our own strategies: good enough in a test on years they had never seen, and running on paper by the day. What failed is public too.
- **How much.** Every kind gets an equal part of the wallet, at most 25%. Inside a kind up to 4 bots share it in equal parts, the steadiest first and no two versions of the same bot, at most 10% of the wallet each. What isn't filled stays in cash.
- **When it changes.** Every Monday all of this is checked again. When a kind or a bot joins or leaves, and on the first Monday of a month, every part is set back to its size. On any day, a bot goes if the Lab stops it or it fails a check.
- **When it cuts a loss.** A bot down 10% since it joined is dropped and waits 30 days. A kind 25% below its best since it joined is out for 60 days. If the whole portfolio falls 20% from its best value, everything is sold and this record ends. It stays public.
- **What it pays.** Every result is after exchange fees and order costs, and for our coin list after the payments between buyers and sellers of futures. Joining, leaving and resizing cost another 0.15% of what is bought or sold.
- **No looking back.** Changes are written down and published the day before they take effect. A day that has been counted is never changed.

## Check it yourself

- [changes.csv](changes.csv): everything that went in or out, with the reason. Each change is committed here the day before it counts.
- [days.csv](days.csv): what it was worth at 00:00 UTC each day, next to holding the 20 coins.
- [portfolio2.py](portfolio2.py): the code that applies the rules, exactly as it runs. And [the page](https://tradingagentstack.com/portfolio/) on TradingAgentStack (tradingagentstack.com).

Paper money, not financial advice.
