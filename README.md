# Freqtrade strategies, tested forward every day

A backtest shows how a strategy would have done on prices its author could already see. This page shows what happened after that.

We take open-source [Freqtrade](https://github.com/freqtrade/freqtrade) strategies from public GitHub repos, freeze each one's code the day it joins, and run it on every new day of prices with $1,000 of paper money. The losers stay on the page. We also run test bots of our own, marked "ours".

**As of December 24, 2026: 33 of the 243 spot strategies with a running record are up.** Simply holding the same 20 coins since November 7, 2026 turned $1,000 into $672.

Updated daily by [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/). Click any strategy for its full record: every day, the costs, what its code does, and how to run it yourself.

## Top 20 today

| # | Strategy | From | $1,000 became | After order costs | Trades | Worst drop | Days |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) | [freqtrade](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ClucMay72018.py) | **$1,127** | $1,088 | 89 | 0.8% | 47 |
| 2 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/VWAP.py) | **$1,112** | $1,091 | 27 | 1.8% | 44 |
| 3 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) | [hansen1015](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/HansenSmaOffsetV1.py) | **$1,090** | $1,090 | 5 | 7.2% | 44 |
| 4 | [TASSessionEth1h](https://tradingagentstack.com/algo-strategies/tassessioneth1h/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_session_eth.py) | **$1,086** | $1,086 | 7 | 10.6% | 15 |
| 5 | [KC\_BB](https://tradingagentstack.com/algo-strategies/kc-bb/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/KC_BB.py) | **$1,068** | $1,062 | 26 | 3.7% | 44 |
| 6 | [adaptive](https://tradingagentstack.com/algo-strategies/adaptive/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/adaptive.py) | **$1,065** | $1,061 | 16 | 0.9% | 44 |
| 7 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) | [werkkrew](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py) | **$1,058** | $1,049 | 22 | 12.1% | 44 |
| 8 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX8.py) | **$1,053** | $1,048 | 9 | 3.4% | 44 |
| 9 | [NostalgiaForInfinityX6](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx6/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX6.py) | **$1,041** | $1,035 | 13 | 2.2% | 44 |
| 10 | [TASRsi2Pedma1d](https://tradingagentstack.com/algo-strategies/tasrsi2pedma1d/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_pedma.py) | **$1,039** | $1,039 | 4 | 3.8% | 15 |
| 11 | [NostalgiaForInfinityX7](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx7/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX7.py) | **$1,038** | $1,031 | 9 | 3.1% | 44 |
| 12 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) | [djienne](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE/blob/31ba6ef01a27d119a00b3544125d0cc73d711a13/Strategies/Market_Making/user_data/strategies/Market_Making.py) | **$1,028** | $988 | 43 | 0.1% | 2 |
| 13 | [CombinedBinHAndCluc](https://tradingagentstack.com/algo-strategies/combinedbinhandcluc/) | [freqtrade](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CombinedBinHAndCluc.py) | **$1,026** | $998 | 55 | 2.3% | 47 |
| 14 | [BB\_RTR](https://tradingagentstack.com/algo-strategies/bb-rtr/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py) | **$1,025** | $1,020 | 26 | 4.6% | 44 |
| 15 | [ClucDCA](https://tradingagentstack.com/algo-strategies/clucdca/) | [ssssi](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix.py) | **$1,024** | $1,024 | 26 | 1.8% | 44 |
| 16 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) | [i1ya](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV5/CombinedBinHClucAndMADV5.py) | **$1,024** | $1,005 | 31 | 2.1% | 44 |
| 17 | [ClucHAnix\_hhll](https://tradingagentstack.com/algo-strategies/cluchanix-hhll/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/ClucHAnix_hhll.py) | **$1,021** | $1,016 | 45 | 2.2% | 44 |
| 18 | [BigZ06](https://tradingagentstack.com/algo-strategies/bigz06/) | [i1ya](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/BigZ06/BigZ06.py) | **$1,019** | $1,011 | 90 | 3.7% | 44 |
| 19 | [CombinedBinHClucAndMADV3](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv3/) | [i1ya](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV3/CombinedBinHClucAndMADV3.py) | **$1,018** | $1,012 | 18 | 2.3% | 44 |
| 20 | [Cluc5werk\_USD](https://tradingagentstack.com/algo-strategies/cluc5werk-usd/) | [werkkrew](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py) | **$1,016** | $1,012 | 7 | 7.1% | 44 |

None of these has passed our bar for proven on paper yet. Most records are still short, and a few good trades can put a strategy near the top. [See every strategy, including the ones that lost](SPOT.md).

## Does it work? Popular strategies, one at a time

- **[Does the MACD strategy work?](https://tradingagentstack.com/does-it-work/macd/)** Not so far. None of our eight MACD bots is up after 15 to 47 days on new prices, and five lost so much that we stopped them. The plain cross turned $1,000 into $783; buying the same 20 coins on the same day and doing nothing left $704.
- **[Does the RSI strategy work?](https://tradingagentstack.com/does-it-work/rsi/)** Not so far. None of our seven RSI bots is up after 39 to 44 days on new prices, and six lost so much that we stopped them. The textbook rule turned $1,000 into $826; buying the same 20 coins on the same day and doing nothing left $704.

## Skill, luck or one good day?

- **Against random entries.** Each strategy with 5 or more trades is compared with 1,000 random versions of itself: the same coins, trade lengths, stakes and fees, but random entry times. 33 of 153 beat at least 95% of their random versions, where luck alone would give about 8. 25 landed in the bottom 5%. The middle random version lost money in 150 of the 153 cases.
- **Against holding, with the same money at work.** Sitting in cash beats a falling market for free, so each strategy is also compared with holding the same coins with the same average amount invested. 49 of 177 did better by at least a dollar.
- **Without the best day.** Take away each winner's best day, and 20 of 33 are still up by more than a dollar. Without its best week: 12 of 33. [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/), the best one, goes from $1,127 to $1,016.

Two cautions. Many of these files are versions of the same few ideas, so they aren't separate proofs. And real entries bunch up on the same days while the random ones are spread out, which makes random entries easier to beat. The numbers for every strategy are in [results/spot.csv](results/spot.csv).

## How each collection is doing

| Collection | Strategies that have traded | Up | Middle result | Best so far |
|---|---:|---:|---:|---|
| [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies) | 39 | 2 | $695 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) $1,127 |
| [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies) | 30 | 4 | $813 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) $1,058 |
| [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff) | 21 | 9 | $994 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) $1,112 |
| [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs) | 9 | 2 | $986 | [ClucDCA](https://tradingagentstack.com/algo-strategies/clucdca/) $1,024 |
| [Kelme108/quant-trading-lab](https://github.com/Kelme108/quant-trading-lab) | 8 | 3 | $999 | [DailyRSI2Dip\_H091\_v1](https://tradingagentstack.com/algo-strategies/dailyrsi2dip-h091-v1/) $1,008 |
| [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies) | 7 | 4 | $1,015 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) $1,024 |
| [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy) | 6 | 1 | $985 | [CombinedBinHAndClucV8XH](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8xh/) $1,009 |
| [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff) | 5 | 0 | $457 | [ObeliskIM\_v1\_1](https://tradingagentstack.com/algo-strategies/obeliskim-v1-1/) $941 |
| [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work) | 5 | 0 | $951 | [RSIDirectionalWithTrendSlow](https://tradingagentstack.com/algo-strategies/rsidirectionalwithtrendslow/) $997 |
| [djienne/YOUTUBE\_STRATEGIES\_FREQTRADE](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE) | 4 | 1 | $997 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) $1,028 |
| [hansen1015/freqtrade\_strategy](https://github.com/hansen1015/freqtrade_strategy) | 3 | 1 | $730 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) $1,090 |
| [iterativv/NostalgiaForInfinity](https://github.com/iterativv/NostalgiaForInfinity) | 3 | 3 | $1,041 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) $1,053 |

"Middle result" is the median: half the collection's strategies did better, half did worse. Strategies joined on different days, so compare collections loosely. Our own 32 test bots have a middle result of $787.

## All the results

| File | What's in it |
|---|---|
| [SPOT.md](SPOT.md) | All 778 spot strategies, grouped by how they're doing |
| [strategies/](strategies/README.md) | One page per strategy with at least 14 days on record, sorted by type |
| [LEVERAGE.md](LEVERAGE.md) | 277 futures strategies with leverage, shorts, funding fees and liquidations |
| [results/spot.csv](results/spot.csv), [results/leverage.csv](results/leverage.csv) | The same tables for a spreadsheet or pandas |
| [results/latest.json](results/latest.json) | Both boards in one file |
| [results/history.csv](results/history.csv) | How many strategies were up on each day |

Some columns in the CSVs need a word. `beats_random_entries_pct`: the share of 1,000 random versions it beats. `middle_random_usd`: what the middle random version ended with. `holding_same_exposure_usd`: holding the same coins with the same average amount invested, which is `average_invested_pct`. `without_best_day_usd` and `without_best_week_usd`: the result without the best day, or the best 7 days in a row. `median_day_usd`: what the middle day made. An empty cell means too few trades or days to say.

Every update is a commit, so you can look up what this page said on any past day.

## How the test works

- **Frozen code.** The file is fixed the day it joins, and its SHA-256 is in the CSV. Nobody can tune it on the prices it's tested on.
- **New prices only.** The record starts the day a strategy joins. Freqtrade's own backtester replays it each day on Binance prices for 20 coins. No real orders are placed.
- **Real costs.** Exchange fees are always included. "After order costs" also counts what it costs to cross the order book, and drops limit orders the price only touched.
- **Code checks.** We test for strategies that use future prices, and for indicators that need more history than they ask for.
- **Nothing hidden.** A strategy that falls more than 30% from its peak goes to the graveyard: we stop running it, and its record stays where you can see it.

The [full rules](https://tradingagentstack.com/algo-strategies/) are on the site.

## Test your own strategy

- **You have the code:** [send it](https://tradingagentstack.com/submit-strategy/) and it runs here under the same rules. Free when there's room, $20 for 30 days in public, $39 if you want it kept private.
- **You only have the rules:** [describe them in plain words](https://tradingagentstack.com/custom-agents/#strategy). We write the bot, test it in private for 30 days, and the code is yours to keep. $99.

We never ask for exchange keys.

## Did you write one of these?

Thank you for publishing it. Every strategy here links to your file. Your strategy's page on our site has a "Claim the page" link if you want to show it's yours. If we got something wrong, open an issue here or write to hello@tradingagentstack.com.

## License

The results are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use them anywhere, and credit TradingAgentStack (tradingagentstack.com). The strategies belong to their authors. Their code isn't copied here, and each author's own license applies.

These are paper results, not real money, and not financial advice. We aren't affiliated with Freqtrade or with the authors of these strategies.
