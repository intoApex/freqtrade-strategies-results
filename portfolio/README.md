# A portfolio of these bots that runs itself

One wallet with $1,000 of paper money. Fixed rules pick up to 10 bots from this repo, follow them and drop the ones that fail. Nobody chooses by hand.

It starts on January 1, 2027. The rules are fixed from its first picks on, the day before.

If it started on December 28, 2026, the rules would pick these. The real picks can differ.

| Bot | Board | Its record so far |
|---|---|---|
| ClucMay72018 | spot | Candidate, +8.1% after costs in 51 days and 89 trades |
| ClucHAnix\_hhll | spot | Candidate, +1.5% after costs in 48 days and 45 trades |
| KC\_BB | spot | +5.9% after costs in 48 days and 26 trades |
| ClucDCA | spot | +2.3% after costs in 48 days and 26 trades |
| CombinedBinHAndClucV8XH | spot | +0.6% after costs in 48 days and 13 trades |
| Cluc5mDCA | spot | +0.5% after costs in 48 days and 37 trades |
| Cluc5werk | spot | +4.6% after costs in 48 days and 22 trades |
| TASUtBotLS1h | leverage | Candidate, +7.3% after costs in 30 days and 386 trades |
| TASFundingCarry1h | leverage | +2.9% after costs in 30 days and 14 trades |

## The rules

- **What can be picked.** Any bot running in the Strategy Lab with 30 days and 10 trades of forward record, spot or leverage (up to 3x). Not the AI league bots, not the yardsticks and not anybody's private code.
- **What it has to pass.** The check for peeking at future prices and the warm-up check. It is up after fees and rough order costs, still up without its best day, and its timing beats 80% of 1,000 copies of its own trades moved to other hours.
- **Who goes first.** Bots already in the portfolio keep their slot while they still pass. Then Candidates, then bots that traded in the last 14 days, then the best result after costs.
- **No copies of the same bet.** A bot whose daily results move with one already picked (correlation above 0.7) is skipped.
- **How much.** 10 slots of 10% each, at most 3 of them for leverage-board bots. A bot that trades with 2x leverage gets half a slot. A slot with no bot good enough stays in cash.
- **When it changes.** On Mondays every bot has to pass all of this again, and empty slots are filled. On any day, a bot is dropped if the Lab stops it, it fails a check, or it is no longer up after costs.
- **When it cuts a loss.** A slot down 10% since it was filled is emptied, and that bot waits 30 days. If the whole portfolio falls 20% from its best value, everything is sold and this record ends. It stays public.
- **What it pays.** Every bot's result is after a 0.1% fee and order costs on each trade. Joining or leaving a bot costs another 0.15% of what is bought or sold.
- **No looking back.** Picks are written down and published the day before they take effect. A day that has been counted is never changed.

## Check it yourself

- [picks.csv](picks.csv): every bot that went in or out, with the reason. Each pick is committed here the day before it counts, so the commit date shows it wasn't picked afterwards.
- [days.csv](days.csv): what the portfolio was worth at 00:00 UTC each day, next to holding the 20 coins.
- [portfolio.py](portfolio.py): the code that applies the rules, exactly as it runs. And [the page](https://tradingagentstack.com/portfolio/) on TradingAgentStack (tradingagentstack.com).

Paper money, not financial advice.
