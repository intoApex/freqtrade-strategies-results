# Freqtrade strategies, tested forward every day

A backtest shows how a strategy would have done on prices its author could already see. This page shows what happened after that.

We take open-source [Freqtrade](https://github.com/freqtrade/freqtrade) strategies from public GitHub repos, freeze each one's code the day it joins, and run it on every new day of prices with $1,000 of paper money. The losers stay on the page. We also run test bots of our own, marked "ours".

**As of January 2, 2027: 140 of the 980 spot strategies with a running record are up.** Simply holding the same 20 coins since November 7, 2026 turned $1,000 into $643.

Updated daily by [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/). Click any strategy for its full record: every day, the costs, what its code does, and how to run it yourself.

Use Claude? [Add TradingAgentStack](https://claude.ai/directory/connectors/tradingagentstack) and ask it there, for example: "Is ClucMay72018 still up after costs?" Free, no sign-in.

Have an idea of your own? [Test it on five years of prices](https://tradingagentstack.com/test-my-idea/), after costs and next to random trades. Free, no sign-up.

## Top 20 today

| # | Strategy | From | $1,000 became | After order costs | Trades | Worst drop | Days |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) | [djienne](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE/blob/31ba6ef01a27d119a00b3544125d0cc73d711a13/Strategies/Market_Making/user_data/strategies/Market_Making.py) | **$1,138** | $937 | 265 | 0.2% | 11 |
| 2 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) | [freqtrade](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ClucMay72018.py) | **$1,127** | $1,088 | 89 | 0.8% | 56 |
| 3 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/VWAP.py) | **$1,112** | $1,091 | 27 | 1.8% | 53 |
| 4 | [TASSessionEth1h](https://tradingagentstack.com/algo-strategies/tassessioneth1h/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_session_eth.py) | **$1,098** | $1,099 | 12 | 10.6% | 24 |
| 5 | [KC\_BB](https://tradingagentstack.com/algo-strategies/kc-bb/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/KC_BB.py) | **$1,066** | $1,060 | 27 | 3.7% | 53 |
| 6 | [adaptive](https://tradingagentstack.com/algo-strategies/adaptive/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/adaptive.py) | **$1,065** | $1,061 | 16 | 0.9% | 53 |
| 7 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) | [werkkrew](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py) | **$1,058** | $1,049 | 22 | 12.1% | 53 |
| 8 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX8.py) | **$1,051** | $1,016 | 13 | 3.3% | 53 |
| 9 | [eltoro1\_4\_simple](https://tradingagentstack.com/algo-strategies/eltoro1-4-simple/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/pivot-supertrend/eltoro1_4_simple.py) | **$1,049** | $1,049 | 5 | 2.5% | 6 |
| 10 | [TASRsi2Pedma1d](https://tradingagentstack.com/algo-strategies/tasrsi2pedma1d/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_pedma.py) | **$1,049** | $1,049 | 8 | 3.8% | 24 |
| 11 | [hilo\_strat](https://tradingagentstack.com/algo-strategies/hilo-strat/) | [IvanLetteri](https://github.com/IvanLetteri/AITA---Strategies/blob/a4cb11d1d0822fbc7495938a5532bc5fa6251b84/hilo-macd/hilo_strat.py) | **$1,046** | $1,046 | 5 | 2.9% | 3 |
| 12 | [thetank4TV](https://tradingagentstack.com/algo-strategies/thetank4tv/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/strategies/battle-tank/thetank4TV.py) | **$1,045** | $1,018 | 13 | 3.1% | 7 |
| 13 | [NostalgiaForInfinityX6](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx6/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX6.py) | **$1,044** | $1,009 | 16 | 5.3% | 53 |
| 14 | [MarketCypherHyperStrategy](https://tradingagentstack.com/algo-strategies/marketcypherhyperstrategy/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/wavetrend/MarketCypherHyperStrategy.py) | **$1,043** | $1,040 | 7 | 1.5% | 5 |
| 15 | [BB\_RTR](https://tradingagentstack.com/algo-strategies/bb-rtr/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py) | **$1,036** | $1,035 | 19 | 5.4% | 53 |
| 16 | [NostalgiaForInfinityX7](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx7/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX7.py) | **$1,036** | $1,008 | 13 | 3.3% | 53 |
| 17 | [TASTsmomSevenDayLong1d](https://tradingagentstack.com/algo-strategies/tastsmomsevendaylong1d/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted/TASTsmomSevenDayLong1d.py) | **$1,035** | $1,035 | 5 | 1.0% | 4 |
| 18 | [USSessionOvernightHold\_H058\_v1](https://tradingagentstack.com/algo-strategies/ussessionovernighthold-h058-v1/) | [Kelme108](https://github.com/Kelme108/quant-trading-lab/blob/f63933da0a156e30872e15965128116066bac204/user_data/strategies/_archive/USSessionOvernightHold_H058_v1.py) | **$1,034** | $1,034 | 25 | 3.2% | 7 |
| 19 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) | [i1ya](https://github.com/i1ya/freqtrade-strategies/blob/4bf648ce0251225ba2237e343ba3f692b761f964/CombinedBinHClucAndMADV5/CombinedBinHClucAndMADV5.py) | **$1,033** | $1,011 | 39 | 2.1% | 53 |
| 20 | [RSIBullDivergence\_H097\_v1](https://tradingagentstack.com/algo-strategies/rsibulldivergence-h097-v1/) | [Kelme108](https://github.com/Kelme108/quant-trading-lab/blob/f63933da0a156e30872e15965128116066bac204/user_data/strategies/_archive/RSIBullDivergence_H097_v1.py) | **$1,027** | $1,021 | 29 | 1.5% | 7 |

None of these has passed our bar for proven on paper yet. Most records are still short, and a few good trades can put a strategy near the top. [See every strategy, including the ones that lost](SPOT.md).

## One portfolio, one slot for each kind of trade

**[One $1,000 paper wallet](portfolio-2/README.md)** holds the best public bots of each kind and our own strategies next to each other. It starts on January 3, 2027.

## The first portfolio that picks from these bots

**[One $1,000 paper wallet](portfolio/README.md)** follows up to ten of them by fixed rules and drops the ones that fail. It started on January 1, 2027. As of January 2, 2027 its $1,000 is **$1,000.00**; holding the same 20 coins would be $973.54.

## Our own strategies

**[We tested 50 ideas of our own, and 4 were good enough](our-strategies/README.md).** They go on paper, and every list of picks gets a public fingerprint before it counts. It starts on January 2, 2027 with $10,000 of paper money.

## How often should a bot trade?

**[Busy bots lose](busy-bots/README.md)**: we ran 622 free bots over years their authors hadn't seen. Of the 353 that trade once a day or more, 9 made money. Of the 269 that trade less, 78 did. The data is in the folder.

## Can you trust a backtest?

**[What a backtest tells you about a free trading bot](backtest-study/README.md)**: it tells you what to throw away, not what to pick. We compared the backtest 108 bots had on the day they joined with what they did afterwards. Of the 57 whose backtest lost more than 10%, 1 was up. Of the 21 whose backtest made money, 13 were. The data is in the folder.

## Does it work? Popular strategies, one at a time

- **[Does the MACD strategy work?](https://tradingagentstack.com/does-it-work/macd/)** Mostly not, so far. 1 of our 8 MACD bots is up after 24 to 56 days on new prices, and four lost so much that we stopped them. The plain cross turned $1,000 into $764; buying the same 20 coins on the same day and doing nothing left $690.
- **[Does the RSI strategy work?](https://tradingagentstack.com/does-it-work/rsi/)** Mostly not, so far. 1 of our 8 RSI bots is up after 24 to 53 days on new prices, and five lost so much that we stopped them. The textbook rule turned $1,000 into $820; buying the same 20 coins on the same day and doing nothing left $690.
- **[Does the Bollinger Bands strategy work?](https://tradingagentstack.com/does-it-work/bollinger-bands/)** Mostly not, so far. 3 of our 13 Bollinger Band bots are up after 38 to 56 days on new prices, and four lost so much that we stopped them. The plain bounce turned $1,000 into $749; buying the same 20 coins on the same day and doing nothing left $660.

## Skill, luck or one good day?

- **Against random entries.** Each strategy with 5 or more trades is compared with 1,000 random versions of itself: the same coins, trade lengths, stakes and fees, but random entry times. 55 of 436 beat at least 95% of their random versions, where luck alone would give about 22. 133 landed in the bottom 5%. The middle random version lost money in 360 of the 436 cases.
- **Against holding, with the same money at work.** Sitting in cash beats a falling market for free, so each strategy is also compared with holding the same coins with the same average amount invested. 247 of 600 did better by at least a dollar.
- **Without the best day.** Take away each winner's best day, and 49 of 140 are still up by more than a dollar. Without its best week: 19 of 140. [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/), the best one, goes from $1,138 to $1,091.

Two cautions. Many of these files are versions of the same few ideas, so they aren't separate proofs. And real entries bunch up on the same days while the random ones are spread out, which makes random entries easier to beat. The numbers for every strategy are in [results/spot.csv](results/spot.csv).

## How each collection is doing

| Collection | Strategies that have traded | Up | Middle result | Best so far |
|---|---:|---:|---:|---|
| [Kelme108/quant-trading-lab](https://github.com/Kelme108/quant-trading-lab) | 70 | 12 | $982 | [USSessionOvernightHold\_H058\_v1](https://tradingagentstack.com/algo-strategies/ussessionovernighthold-h058-v1/) $1,034 |
| [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies) | 40 | 2 | $700 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) $1,127 |
| [PeetCrypto/freqtrade-stuff](https://github.com/PeetCrypto/freqtrade-stuff) | 36 | 8 | $985 | [CombinedBinHAndClucV8](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8/) $1,005 |
| [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies) | 30 | 4 | $808 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) $1,058 |
| [IvanLetteri/AITA---Strategies](https://github.com/IvanLetteri/AITA---Strategies) | 27 | 5 | $984 | [hilo\_strat](https://tradingagentstack.com/algo-strategies/hilo-strat/) $1,046 |
| [davidzr/freqtrade-strategies](https://github.com/davidzr/freqtrade-strategies) | 24 | 13 | $1,001 | [CBPete9](https://tradingagentstack.com/algo-strategies/cbpete9/) $1,013 |
| [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff) | 21 | 9 | $998 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) $1,112 |
| [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies) | 20 | 7 | $978 | [eltoro1\_4\_simple](https://tradingagentstack.com/algo-strategies/eltoro1-4-simple/) $1,049 |
| [XQuant42/ft\_pantheon](https://github.com/XQuant42/ft_pantheon) | 18 | 9 | $999 | [BinClucMadV1\_by\_XQuant42](https://tradingagentstack.com/algo-strategies/binclucmadv1-by-xquant42/) $1,005 |
| [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade) | 15 | 6 | $995 | [CombinedBinHAndClucV8XH\_by\_TheoBrigitte](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8xh-by-theobrigitte/) $1,005 |
| [](https://github.com/) | 9 | 2 | $984 | [PRICEFOLLOWINGX](https://tradingagentstack.com/algo-strategies/pricefollowingx/) $1,023 |
| [OARR24/BTC-Strategy-Lab](https://github.com/OARR24/BTC-Strategy-Lab) | 9 | 2 | $985 | [MoneyFlowMomentum30m\_PublicV1](https://tradingagentstack.com/algo-strategies/moneyflowmomentum30m-publicv1/) $1,023 |
| [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs) | 9 | 2 | $986 | [ClucDCA](https://tradingagentstack.com/algo-strategies/clucdca/) $1,024 |
| [Nhebi23/halal-algo-trading-strategies](https://github.com/Nhebi23/halal-algo-trading-strategies) | 8 | 3 | $994 | [Strategy17\_DCA\_Bot](https://tradingagentstack.com/algo-strategies/strategy17-dca-bot/) $1,024 |
| [keepxc/freqtrade-wyckoff-strategy](https://github.com/keepxc/freqtrade-wyckoff-strategy) | 8 | 0 | $998 | [DonchianV1RSize](https://tradingagentstack.com/algo-strategies/donchianv1rsize/) $999 |
| [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies) | 7 | 3 | $990 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) $1,033 |
| [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai) | 6 | 0 | $966 | [CanonicalR2RegimeSwitchMomentumLong](https://tradingagentstack.com/algo-strategies/canonicalr2regimeswitchmomentumlong/) $984 |
| [Mounik/Sample\_Scalping](https://github.com/Mounik/Sample_Scalping) | 6 | 2 | $994 | [CombinedBinHAndClucV8\_by\_Mounik](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8-by-mounik/) $1,005 |
| [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy) | 6 | 1 | $991 | [CombinedBinHAndClucV8XH](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8xh/) $1,018 |
| [ASGDLO/stra](https://github.com/ASGDLO/stra) | 5 | 0 | $938 | [CustomADXStrategy](https://tradingagentstack.com/algo-strategies/customadxstrategy/) $970 |
| [SAOSurvivor/crypto-trading-bot](https://github.com/SAOSurvivor/crypto-trading-bot) | 5 | 1 | $979 | [StochasticRSIStrategy](https://tradingagentstack.com/algo-strategies/stochasticrsistrategy/) $1,002 |
| [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff) | 5 | 0 | $457 | [ObeliskIM\_v1\_1](https://tradingagentstack.com/algo-strategies/obeliskim-v1-1/) $913 |
| [cesgur2002/trade-bot](https://github.com/cesgur2002/trade-bot) | 5 | 0 | $984 | [RSIMACDStrategy](https://tradingagentstack.com/algo-strategies/rsimacdstrategy/) $994 |
| [djienne/YOUTUBE\_STRATEGIES\_FREQTRADE](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE) | 5 | 1 | $979 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) $1,138 |
| [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work) | 5 | 0 | $911 | [RSIDirectionalWithTrendSlow](https://tradingagentstack.com/algo-strategies/rsidirectionalwithtrendslow/) $994 |
| [realm520/FreqBot](https://github.com/realm520/FreqBot) | 5 | 1 | $997 | [TrendFollowProfitStrategy](https://tradingagentstack.com/algo-strategies/trendfollowprofitstrategy/) $1,006 |
| [Aslan-Arcana/freqtrade-dual-horizon-strategy](https://github.com/Aslan-Arcana/freqtrade-dual-horizon-strategy) | 4 | 0 | $992 | [TrendBreakoutV1](https://tradingagentstack.com/algo-strategies/trendbreakoutv1/) $999 |
| [Jos-few43/money-printer](https://github.com/Jos-few43/money-printer) | 4 | 0 | $962 | [MTFStrategy](https://tradingagentstack.com/algo-strategies/mtfstrategy/) $985 |
| [TraderAlice/Auto-Quant](https://github.com/TraderAlice/Auto-Quant) | 4 | 1 | $987 | [MeanRevBB](https://tradingagentstack.com/algo-strategies/meanrevbb-12922d/) $1,018 |
| [doonstudio/freqtrade-lab](https://github.com/doonstudio/freqtrade-lab) | 4 | 0 | $977 | [MeanRevBb](https://tradingagentstack.com/algo-strategies/meanrevbb/) $991 |
| [emrebekar/freqtrade-skills](https://github.com/emrebekar/freqtrade-skills) | 4 | 0 | $975 | [GoalRange](https://tradingagentstack.com/algo-strategies/goalrange/) $999 |
| [erdincyasar/freqtrade\_kanaxe](https://github.com/erdincyasar/freqtrade_kanaxe) | 4 | 4 | $1,003 | [BigZ04NextHO](https://tradingagentstack.com/algo-strategies/bigz04nextho/) $1,004 |
| [kristenmo20/freqtrade-strategies](https://github.com/kristenmo20/freqtrade-strategies) | 4 | 1 | $995 | [HeikinAshiStrategySMA](https://tradingagentstack.com/algo-strategies/heikinashistrategysma/) $1,004 |
| [mlsys-io/PortfolioBench](https://github.com/mlsys-io/PortfolioBench) | 4 | 3 | $1,002 | [StochasticCciStrategy](https://tradingagentstack.com/algo-strategies/stochasticccistrategy/) $1,013 |
| [AiBotCoder-dev/crypto-trader](https://github.com/AiBotCoder-dev/crypto-trader) | 3 | 0 | $991 | [RsiDipStrategy](https://tradingagentstack.com/algo-strategies/rsidipstrategy/) $994 |
| [Hy1an/ASTROLABE](https://github.com/Hy1an/ASTROLABE) | 3 | 0 | $973 | [EmaBreakoutVarConfirm2](https://tradingagentstack.com/algo-strategies/emabreakoutvarconfirm2/) $991 |
| [KhalilGibrotha/freqtrade-antigravity-bot](https://github.com/KhalilGibrotha/freqtrade-antigravity-bot) | 3 | 0 | $978 | [CombinedStrategy](https://tradingagentstack.com/algo-strategies/combinedstrategy/) $987 |
| [dcfran3/freqtrade\_strategies](https://github.com/dcfran3/freqtrade_strategies) | 3 | 2 | $1,002 | [S09](https://tradingagentstack.com/algo-strategies/s09/) $1,009 |
| [hansen1015/freqtrade\_strategy](https://github.com/hansen1015/freqtrade_strategy) | 3 | 1 | $730 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) $1,015 |
| [iterativv/NostalgiaForInfinity](https://github.com/iterativv/NostalgiaForInfinity) | 3 | 3 | $1,044 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) $1,051 |
| [mimzyflow/ai-trading-supervisor](https://github.com/mimzyflow/ai-trading-supervisor) | 3 | 0 | $986 | [MoussaTrendGuard](https://tradingagentstack.com/algo-strategies/moussatrendguard/) $999 |

"Middle result" is the median: half the collection's strategies did better, half did worse. Strategies joined on different days, so compare collections loosely. Our own 51 test bots have a middle result of $940.

## All the results

| File | What's in it |
|---|---|
| [SPOT.md](SPOT.md) | All 2174 spot strategies, grouped by how they're doing |
| [strategies/](strategies/README.md) | One page per strategy with at least 14 days on record, sorted by type |
| [LEVERAGE.md](LEVERAGE.md) | 465 futures strategies with leverage, shorts, funding fees and liquidations |
| [results/spot.csv](results/spot.csv), [results/leverage.csv](results/leverage.csv) | The same tables for a spreadsheet or pandas |
| [results/latest.json](results/latest.json) | Both boards in one file |
| [results/history.csv](results/history.csv) | How many strategies were up on each day |
| [busy-bots/](busy-bots/README.md) | The study of 622 bots by how often they trade, with its data |
| [crash-fills/](crash-fills/README.md) | The 73 trades of December 3 to 5, minute by minute |
| [backtest-study/](backtest-study/README.md) | The backtest study, with its data |
| [portfolio-2/](portfolio-2/README.md) | The second portfolio, one slot for each kind of trade: its rules, every change and every day |
| [portfolio/](portfolio/README.md) | The paper portfolio: its rules, every pick and every day |
| [our-strategies/](our-strategies/README.md) | Our own strategies: every day, every fingerprint, every idea that failed |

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
