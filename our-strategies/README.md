# Our own strategies on paper

We tested 50 trading ideas of our own on prices they had never seen, and 4 were good enough. 2 of them trade here together: twenty positions in crypto futures, ten coins up and ten down, changed once a week.

It starts on January 2, 2027 with $10,000 of paper money.

## Check that we don't change our picks

- [fingerprints.csv](fingerprints.csv): the SHA-256 of every list. Each one is committed before its list counts, so the commit date shows it wasn't written afterwards.
- [lists/](lists/README.md): every list opens 13 weeks after it started. The file is the exact text behind the fingerprint, so `sha256sum` gives the same code.
- [days.csv](days.csv): what it was worth at the end of every day (UTC), next to the same money in Bitcoin.

We don't publish the current list or the rules. [The page](https://tradingagentstack.com/our-strategies/) on TradingAgentStack (tradingagentstack.com) shows the same numbers.

## All 50 ideas

| Idea | Tries | In the exam | What happened |
|---|---:|---|---|
| Two for coins | 2 | Good enough: +25.5% and +26.5% | In 22 months, after costs. Their worst drops were 16% and 7%, and both stay up when costs double. How they work stays with us. |
| A calendar rule for US funds | 1 | Good enough: +10.1% a year | Over 152 months, January 2014 to August 2026, after costs, in the market about 96 days a year. Its worst drop was 11%, and it stays up when costs double. It is planned to start on paper on January 22, 2027. How it works stays with us. |
| Its first half alone | 1 | Dropped: +7.0% a year | It passed too, but the whole rule does better. |
| A second calendar rule for US funds | 1 | Good enough: +3.1% a year | From February 2007 to December 2026, after costs, in the market only about 24 days a year. Its worst drop was 10%, and it stays up when costs double. How it works stays with us. |
| World regions that drift apart within a month | 1 | Failed: +2.2% a year | The effect is there, but it is small. We had asked for 3% a year, and we don't loosen a mark after looking. |
| Stocks that leave the Nasdaq-100 | 1 | Failed: +1.7% a year | Buying them made 15% a year from 2007 to 2015, most of it after the 2008 crash. From 2016 on it made almost nothing and fell 49% on the way. |
| Other calendar rules for US funds | 3 | Failed: +3.9%, +5.0% and −3.1% a year | The first just missed our mark for luck. The second was no better than other days of the month. The third lost money. |
| A close relative of one of the two for coins | 1 | Failed: +28.0% | It fell 27% on the way and our limit is 25%. We don't loosen a rule after looking. |
| One of the two for coins, with a trend rule added | 1 | Dropped: +8.5% | Worse than without the trend rule. |
| Stock, metal and energy futures | 1 | Undecided: +8.5% in 196 days | Too short to tell skill from luck. It runs on paper for 26 weeks before we decide. |
| Buying sharp falls | 3 | Too thin: +2.8%, +11.6% and +8.7% | The first two didn't beat 95 of 100 random versions of themselves. The third did, but its profit is gone once costs double. |
| Sharp falls and the trend, half each | 1 | Failed: +6.6% | It beat 92 of 100 random versions. We ask for 95. |
| Following the trend | 2 | Failed: +8.4% and −9.2% | Bitcoin alone, and the 20 most traded coins in both directions. The first beat only 81 of 100 random versions. |
| Merged rules of public bots | 3 | Failed: +1.6%, −12.6% and −40.5% | We merged their rules in about 400,000 ways and took the best. The +1.6% fell 34% on the way. |
| The best 20 of 228,000 calendar rules | 20 | Failed: 0 of 20 | Hold one of 160 US funds for a few days around a holiday, a dividend, an expiry day and so on. We took the 20 that did best up to 2013. From 2014 to 2026, 6 of them made money after costs, and the best made 1.6% a year. |
| Weekends and option expiry days | 2 | Failed: −22.7% and −40.5% | On the older prices both had beaten at least 99% of their random versions. That proved nothing. |
| Two coins that drift apart | 1 | Failed: −4.9% | The bet was that the gap keeps growing. |
| Collecting funding payments | 2 | Failed: 0.0% and +3.0% a year | A trade that paid more than 20% in 2021. Now it earns less than idle dollars. |
| Betting against a coin after bad news | 2 | Failed: +5.5% and −3.0% a trade | After a delisting notice or a hack most coins kept falling. But a few shot up, and the worst trade lost almost twice its stake. |
| Betting against a coin right after it jumps | 1 | Failed: −37.7% a year | Half an hour after a coin shot up 10% or more by itself, bet that it falls back within three days. 62% of 696 bets won. But three coins were worth more than six times as much by then, and $1,000 became $415. |

Paper money, not financial advice.
