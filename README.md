# Freqtrade strategies, tested forward every day

A backtest shows how a strategy would have done on prices its author could already see. This page shows what happened after that.

We take open-source [Freqtrade](https://github.com/freqtrade/freqtrade) strategies from public GitHub repos, freeze each one's code the day it joins, and run it on every new day of prices with $1,000 of paper money. The losers stay on the page. We also run test bots of our own, marked "ours".

**As of December 30, 2026: 80 of the 642 spot strategies with a running record are up.** Simply holding the same 20 coins since November 7, 2026 turned $1,000 into $651.

Updated daily by [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/). Click any strategy for its full record: every day, the costs, what its code does, and how to run it yourself.

## Top 20 today

| # | Strategy | From | $1,000 became | After order costs | Trades | Worst drop | Days |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) | [freqtrade](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ClucMay72018.py) | **$1,127** | $1,088 | 89 | 0.8% | 53 |
| 2 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/VWAP.py) | **$1,112** | $1,091 | 27 | 1.8% | 50 |
| 3 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) | [djienne](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE/blob/31ba6ef01a27d119a00b3544125d0cc73d711a13/Strategies/Market_Making/user_data/strategies/Market_Making.py) | **$1,073** | $974 | 161 | 0.2% | 8 |
| 4 | [KC\_BB](https://tradingagentstack.com/algo-strategies/kc-bb/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/KC_BB.py) | **$1,068** | $1,062 | 26 | 3.7% | 50 |
| 5 | [adaptive](https://tradingagentstack.com/algo-strategies/adaptive/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/adaptive.py) | **$1,065** | $1,061 | 16 | 0.9% | 50 |
| 6 | [TASSessionEth1h](https://tradingagentstack.com/algo-strategies/tassessioneth1h/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_session_eth.py) | **$1,064** | $1,065 | 11 | 10.6% | 21 |
| 7 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) | [werkkrew](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py) | **$1,058** | $1,049 | 22 | 12.1% | 50 |
| 8 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX8.py) | **$1,047** | $1,012 | 13 | 3.3% | 50 |
| 9 | [NostalgiaForInfinityX6](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx6/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX6.py) | **$1,044** | $1,009 | 16 | 5.3% | 50 |
| 10 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) | [hansen1015](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/HansenSmaOffsetV1.py) | **$1,043** | $1,043 | 5 | 7.2% | 50 |
| 11 | [TASRsi2Pedma1d](https://tradingagentstack.com/algo-strategies/tasrsi2pedma1d/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_pedma.py) | **$1,039** | $1,039 | 5 | 3.8% | 21 |
| 12 | [BB\_RTR](https://tradingagentstack.com/algo-strategies/bb-rtr/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py) | **$1,036** | $1,035 | 19 | 5.4% | 50 |
| 13 | [NostalgiaForInfinityX7](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx7/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX7.py) | **$1,032** | $1,004 | 13 | 3.3% | 50 |
| 14 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) | [i1ya](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV5/CombinedBinHClucAndMADV5.py) | **$1,031** | $1,011 | 38 | 2.1% | 50 |
| 15 | [CombinedBinHAndCluc](https://tradingagentstack.com/algo-strategies/combinedbinhandcluc/) | [freqtrade](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/CombinedBinHAndCluc.py) | **$1,026** | $998 | 55 | 2.3% | 53 |
| 16 | [ClucDCA](https://tradingagentstack.com/algo-strategies/clucdca/) | [ssssi](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/ClucHAnix/ClucHAnix.py) | **$1,024** | $1,024 | 26 | 1.8% | 50 |
| 17 | [CombinedBinHClucAndMADV6](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv6/) | [i1ya](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV6/CombinedBinHClucAndMADV6.py) | **$1,022** | $998 | 34 | 2.1% | 50 |
| 18 | [ClucHAnix\_hhll](https://tradingagentstack.com/algo-strategies/cluchanix-hhll/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/ClucHAnix_hhll.py) | **$1,021** | $1,016 | 45 | 2.2% | 50 |
| 19 | [CombinedBinHClucAndMADV3](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv3/) | [i1ya](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV3/CombinedBinHClucAndMADV3.py) | **$1,018** | $1,012 | 18 | 2.3% | 50 |
| 20 | [MarketCypherHyperStrategy](https://tradingagentstack.com/algo-strategies/marketcypherhyperstrategy/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/wavetrend/MarketCypherHyperStrategy.py) | **$1,017** | $1,014 | 7 | 1.7% | 2 |

None of these has passed our bar for proven on paper yet. Most records are still short, and a few good trades can put a strategy near the top. [See every strategy, including the ones that lost](SPOT.md).

## A portfolio that picks from these bots

**[One $1,000 paper wallet](portfolio/README.md)** follows up to ten of them by fixed rules and drops the ones that fail. It starts on January 1, 2027. The rules are fixed from its first picks on, the day before.

## Can you trust a backtest?

**[What a backtest tells you about a free trading bot](backtest-study/README.md)**: it tells you what to throw away, not what to pick. We compared the backtest 108 bots had on the day they joined with what they did afterwards. Of the 57 whose backtest lost more than 10%, 1 was up. Of the 21 whose backtest made money, 13 were. The data is in the folder.

## Does it work? Popular strategies, one at a time

- **[Does the MACD strategy work?](https://tradingagentstack.com/does-it-work/macd/)** Not so far. None of our eight MACD bots is up after 21 to 53 days on new prices, and four lost so much that we stopped them. The plain cross turned $1,000 into $770; buying the same 20 coins on the same day and doing nothing left $700.
- **[Does the RSI strategy work?](https://tradingagentstack.com/does-it-work/rsi/)** Mostly not, so far. 1 of our 8 RSI bots is up after 21 to 50 days on new prices, and five lost so much that we stopped them. The textbook rule turned $1,000 into $822; buying the same 20 coins on the same day and doing nothing left $700.
- **[Does the Bollinger Bands strategy work?](https://tradingagentstack.com/does-it-work/bollinger-bands/)** Mostly not, so far. 3 of our 13 Bollinger Band bots are up after 38 to 53 days on new prices, and four lost so much that we stopped them. The plain bounce turned $1,000 into $757; buying the same 20 coins on the same day and doing nothing left $669.

## Skill, luck or one good day?

- **Against random entries.** Each strategy with 5 or more trades is compared with 1,000 random versions of itself: the same coins, trade lengths, stakes and fees, but random entry times. 71 of 343 beat at least 95% of their random versions, where luck alone would give about 17. 59 landed in the bottom 5%. The middle random version lost money in 328 of the 343 cases.
- **Against holding, with the same money at work.** Sitting in cash beats a falling market for free, so each strategy is also compared with holding the same coins with the same average amount invested. 151 of 465 did better by at least a dollar.
- **Without the best day.** Take away each winner's best day, and 33 of 80 are still up by more than a dollar. Without its best week: 15 of 80. [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/), the best one, goes from $1,127 to $1,016.

Two cautions. Many of these files are versions of the same few ideas, so they aren't separate proofs. And real entries bunch up on the same days while the random ones are spread out, which makes random entries easier to beat. The numbers for every strategy are in [results/spot.csv](results/spot.csv).

## How each collection is doing

| Collection | Strategies that have traded | Up | Middle result | Best so far |
|---|---:|---:|---:|---|
| [Kelme108/quant-trading-lab](https://github.com/Kelme108/quant-trading-lab) | 64 | 11 | $988 | [SupertrendMTFIntraday\_H083\_v1](https://tradingagentstack.com/algo-strategies/supertrendmtfintraday-h083-v1/) $1,010 |
| [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies) | 39 | 2 | $695 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) $1,127 |
| [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies) | 30 | 4 | $810 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) $1,058 |
| [IvanLetteri/AITA---Strategies](https://github.com/IvanLetteri/AITA---Strategies) | 22 | 0 | $992 | [sma\_sl\_absoluteprice](https://tradingagentstack.com/algo-strategies/sma-sl-absoluteprice/) $999 |
| [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff) | 21 | 7 | $994 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) $1,112 |
| [PeetCrypto/freqtrade-stuff](https://github.com/PeetCrypto/freqtrade-stuff) | 20 | 2 | $983 | [Seb](https://tradingagentstack.com/algo-strategies/seb/) $1,005 |
| [davidzr/freqtrade-strategies](https://github.com/davidzr/freqtrade-strategies) | 18 | 11 | $1,001 | [CBPete9](https://tradingagentstack.com/algo-strategies/cbpete9/) $1,011 |
| [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies) | 15 | 3 | $984 | [MarketCypherHyperStrategy](https://tradingagentstack.com/algo-strategies/marketcypherhyperstrategy/) $1,017 |
| [OARR24/BTC-Strategy-Lab](https://github.com/OARR24/BTC-Strategy-Lab) | 9 | 0 | $987 | [MoneyFlowMomentum30m\_PublicV1](https://tradingagentstack.com/algo-strategies/moneyflowmomentum30m-publicv1/) $1,000 |
| [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs) | 9 | 2 | $986 | [ClucDCA](https://tradingagentstack.com/algo-strategies/clucdca/) $1,024 |
| [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies) | 7 | 3 | $996 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) $1,031 |
| [](https://github.com/) | 6 | 2 | $996 | [PRICEFOLLOWINGX](https://tradingagentstack.com/algo-strategies/pricefollowingx/) $1,010 |
| [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai) | 6 | 0 | $984 | [CanonicalR2VolatilityAdjustedBreakoutLong](https://tradingagentstack.com/algo-strategies/canonicalr2volatilityadjustedbreakoutlong/) $994 |
| [Nhebi23/halal-algo-trading-strategies](https://github.com/Nhebi23/halal-algo-trading-strategies) | 6 | 0 | $987 | [Strategy11\_Stochastic](https://tradingagentstack.com/algo-strategies/strategy11-stochastic/) $998 |
| [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy) | 6 | 1 | $990 | [CombinedBinHAndClucV8XH](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8xh/) $1,013 |
| [ASGDLO/stra](https://github.com/ASGDLO/stra) | 5 | 0 | $962 | [CustomADXStrategy](https://tradingagentstack.com/algo-strategies/customadxstrategy/) $993 |
| [SAOSurvivor/crypto-trading-bot](https://github.com/SAOSurvivor/crypto-trading-bot) | 5 | 2 | $1,000 | [EMAStrategy](https://tradingagentstack.com/algo-strategies/emastrategy/) $1,004 |
| [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff) | 5 | 0 | $457 | [ObeliskIM\_v1\_1](https://tradingagentstack.com/algo-strategies/obeliskim-v1-1/) $922 |
| [cesgur2002/trade-bot](https://github.com/cesgur2002/trade-bot) | 5 | 0 | $987 | [RSIMACDStrategy](https://tradingagentstack.com/algo-strategies/rsimacdstrategy/) $994 |
| [djienne/YOUTUBE\_STRATEGIES\_FREQTRADE](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE) | 5 | 1 | $986 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) $1,073 |
| [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work) | 5 | 0 | $928 | [RSIDirectionalWithTrendSlow](https://tradingagentstack.com/algo-strategies/rsidirectionalwithtrendslow/) $994 |
| [realm520/FreqBot](https://github.com/realm520/FreqBot) | 5 | 1 | $998 | [MeanReversionProfitStrategy](https://tradingagentstack.com/algo-strategies/meanreversionprofitstrategy/) $1,002 |
| [Jos-few43/money-printer](https://github.com/Jos-few43/money-printer) | 4 | 0 | $986 | [MTFStrategy](https://tradingagentstack.com/algo-strategies/mtfstrategy/) $996 |
| [doonstudio/freqtrade-lab](https://github.com/doonstudio/freqtrade-lab) | 4 | 1 | $990 | [MeanRevBb](https://tradingagentstack.com/algo-strategies/meanrevbb/) $1,001 |
| [emrebekar/freqtrade-skills](https://github.com/emrebekar/freqtrade-skills) | 4 | 1 | $989 | [GoalRange](https://tradingagentstack.com/algo-strategies/goalrange/) $1,002 |
| [mlsys-io/PortfolioBench](https://github.com/mlsys-io/PortfolioBench) | 4 | 0 | $994 | [StochasticCciStrategy](https://tradingagentstack.com/algo-strategies/stochasticccistrategy/) $999 |
| [Aslan-Arcana/freqtrade-dual-horizon-strategy](https://github.com/Aslan-Arcana/freqtrade-dual-horizon-strategy) | 3 | 0 | $989 | [ChandelierMomentumV2](https://tradingagentstack.com/algo-strategies/chandeliermomentumv2/) $989 |
| [Hy1an/ASTROLABE](https://github.com/Hy1an/ASTROLABE) | 3 | 1 | $987 | [EmaBreakoutVarConfirm2](https://tradingagentstack.com/algo-strategies/emabreakoutvarconfirm2/) $1,000 |
| [KhalilGibrotha/freqtrade-antigravity-bot](https://github.com/KhalilGibrotha/freqtrade-antigravity-bot) | 3 | 2 | $1,003 | [SniperStrategy](https://tradingagentstack.com/algo-strategies/sniperstrategy/) $1,005 |
| [XQuant42/ft\_pantheon](https://github.com/XQuant42/ft_pantheon) | 3 | 0 | $993 | [FrankenStrat](https://tradingagentstack.com/algo-strategies/frankenstrat/) $1,000 |
| [hansen1015/freqtrade\_strategy](https://github.com/hansen1015/freqtrade_strategy) | 3 | 1 | $730 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) $1,043 |
| [iterativv/NostalgiaForInfinity](https://github.com/iterativv/NostalgiaForInfinity) | 3 | 3 | $1,044 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) $1,047 |
| [mimzyflow/ai-trading-supervisor](https://github.com/mimzyflow/ai-trading-supervisor) | 3 | 0 | $981 | [MoussaTrendGuard](https://tradingagentstack.com/algo-strategies/moussatrendguard/) $995 |

"Middle result" is the median: half the collection's strategies did better, half did worse. Strategies joined on different days, so compare collections loosely. Our own 49 test bots have a middle result of $959.

## All the results

| File | What's in it |
|---|---|
| [SPOT.md](SPOT.md) | All 1818 spot strategies, grouped by how they're doing |
| [strategies/](strategies/README.md) | One page per strategy with at least 14 days on record, sorted by type |
| [LEVERAGE.md](LEVERAGE.md) | 456 futures strategies with leverage, shorts, funding fees and liquidations |
| [results/spot.csv](results/spot.csv), [results/leverage.csv](results/leverage.csv) | The same tables for a spreadsheet or pandas |
| [results/latest.json](results/latest.json) | Both boards in one file |
| [results/history.csv](results/history.csv) | How many strategies were up on each day |
| [backtest-study/](backtest-study/README.md) | The backtest study, with its data |
| [portfolio/](portfolio/README.md) | The paper portfolio: its rules, every pick and every day |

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
