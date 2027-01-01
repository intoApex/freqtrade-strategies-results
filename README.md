# Freqtrade strategies, tested forward every day

A backtest shows how a strategy would have done on prices its author could already see. This page shows what happened after that.

We take open-source [Freqtrade](https://github.com/freqtrade/freqtrade) strategies from public GitHub repos, freeze each one's code the day it joins, and run it on every new day of prices with $1,000 of paper money. The losers stay on the page. We also run test bots of our own, marked "ours".

**As of January 1, 2027: 137 of the 880 spot strategies with a running record are up.** Simply holding the same 20 coins since November 7, 2026 turned $1,000 into $661.

Updated daily by [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/). Click any strategy for its full record: every day, the costs, what its code does, and how to run it yourself.

## Top 20 today

| # | Strategy | From | $1,000 became | After order costs | Trades | Worst drop | Days |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | [TASSessionEth1h](https://tradingagentstack.com/algo-strategies/tassessioneth1h/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_session_eth.py) | **$1,140** | $1,142 | 12 | 10.6% | 23 |
| 2 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) | [freqtrade](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ClucMay72018.py) | **$1,127** | $1,088 | 89 | 0.8% | 55 |
| 3 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/VWAP.py) | **$1,112** | $1,091 | 27 | 1.8% | 52 |
| 4 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) | [djienne](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE/blob/31ba6ef01a27d119a00b3544125d0cc73d711a13/Strategies/Market_Making/user_data/strategies/Market_Making.py) | **$1,074** | $972 | 180 | 0.2% | 10 |
| 5 | [KC\_BB](https://tradingagentstack.com/algo-strategies/kc-bb/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/KC_BB.py) | **$1,068** | $1,062 | 26 | 3.7% | 52 |
| 6 | [adaptive](https://tradingagentstack.com/algo-strategies/adaptive/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/adaptive.py) | **$1,065** | $1,061 | 16 | 0.9% | 52 |
| 7 | [USSessionOvernightHold\_H058\_v1](https://tradingagentstack.com/algo-strategies/ussessionovernighthold-h058-v1/) | [Kelme108](https://github.com/Kelme108/quant-trading-lab/blob/f63933da0a156e30872e15965128116066bac204/user_data/strategies/_archive/USSessionOvernightHold_H058_v1.py) | **$1,060** | $1,060 | 20 | 2.3% | 6 |
| 8 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) | [werkkrew](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py) | **$1,058** | $1,049 | 22 | 12.1% | 52 |
| 9 | [TASRsi2Pedma1d](https://tradingagentstack.com/algo-strategies/tasrsi2pedma1d/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_pedma.py) | **$1,057** | $1,056 | 8 | 3.8% | 23 |
| 10 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX8.py) | **$1,050** | $1,015 | 13 | 3.3% | 52 |
| 11 | [eltoro1\_4\_simple](https://tradingagentstack.com/algo-strategies/eltoro1-4-simple/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/pivot-supertrend/eltoro1_4_simple.py) | **$1,049** | $1,049 | 5 | 2.5% | 5 |
| 12 | [TASTsmomSevenDayLong1d](https://tradingagentstack.com/algo-strategies/tastsmomsevendaylong1d/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted/TASTsmomSevenDayLong1d.py) | **$1,047** | $1,047 | 5 | 0.3% | 3 |
| 13 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) | [hansen1015](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/HansenSmaOffsetV1.py) | **$1,044** | $1,044 | 5 | 7.7% | 52 |
| 14 | [NostalgiaForInfinityX6](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx6/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX6.py) | **$1,044** | $1,010 | 16 | 5.3% | 52 |
| 15 | [MarketCypherHyperStrategy](https://tradingagentstack.com/algo-strategies/marketcypherhyperstrategy/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/wavetrend/MarketCypherHyperStrategy.py) | **$1,043** | $1,040 | 7 | 1.5% | 4 |
| 16 | [BB\_RTR](https://tradingagentstack.com/algo-strategies/bb-rtr/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/BB_RTR_dca.py) | **$1,036** | $1,035 | 19 | 5.4% | 52 |
| 17 | [MoneyFlowMomentum30m\_PublicV1](https://tradingagentstack.com/algo-strategies/moneyflowmomentum30m-publicv1/) | [OARR24](https://github.com/OARR24/BTC-Strategy-Lab/blob/e1a333b60f09f9cf0f97155cf3476b53ec61e90e/strategies/BTC/improvements/MoneyFlowMomentum30m_PublicV1.py) | **$1,036** | $1,037 | 30 | 2.6% | 6 |
| 18 | [NostalgiaForInfinityX7](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx7/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX7.py) | **$1,035** | $1,007 | 13 | 3.3% | 52 |
| 19 | [thetank4TV](https://tradingagentstack.com/algo-strategies/thetank4tv/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/strategies/battle-tank/thetank4TV.py) | **$1,035** | $1,008 | 13 | 3.1% | 6 |
| 20 | [MaRsiAdxStrategy](https://tradingagentstack.com/algo-strategies/marsiadxstrategy/) | [Moontaehyeon01](https://github.com/Moontaehyeon01/tradingAI/blob/a3b196c98d0f077249192b137f1ae4f7c852d6d4/freqtrade/strategies/MaRsiAdxStrategy.py) | **$1,033** | $1,033 | 7 | 2.0% | 5 |

None of these has passed our bar for proven on paper yet. Most records are still short, and a few good trades can put a strategy near the top. [See every strategy, including the ones that lost](SPOT.md).

## A portfolio that picks from these bots

**[One $1,000 paper wallet](portfolio/README.md)** follows up to ten of them by fixed rules and drops the ones that fail. It started on January 1, 2027. As of January 1, 2027 its $1,000 is **$1,000.00**; holding the same 20 coins would be $999.00.

## Our own strategies

**[We tested 30 ideas of our own, and 4 were good enough](our-strategies/README.md).** They go on paper, and every list of picks gets a public fingerprint before it counts. It starts on January 2, 2027 with $10,000 of paper money.

## Can you trust a backtest?

**[What a backtest tells you about a free trading bot](backtest-study/README.md)**: it tells you what to throw away, not what to pick. We compared the backtest 108 bots had on the day they joined with what they did afterwards. Of the 57 whose backtest lost more than 10%, 1 was up. Of the 21 whose backtest made money, 13 were. The data is in the folder.

## Does it work? Popular strategies, one at a time

- **[Does the MACD strategy work?](https://tradingagentstack.com/does-it-work/macd/)** Mostly not, so far. 1 of our 8 MACD bots is up after 23 to 55 days on new prices, and four lost so much that we stopped them. The plain cross turned $1,000 into $771; buying the same 20 coins on the same day and doing nothing left $710.
- **[Does the RSI strategy work?](https://tradingagentstack.com/does-it-work/rsi/)** Mostly not, so far. 1 of our 8 RSI bots is up after 23 to 52 days on new prices, and five lost so much that we stopped them. The textbook rule turned $1,000 into $846; buying the same 20 coins on the same day and doing nothing left $710.
- **[Does the Bollinger Bands strategy work?](https://tradingagentstack.com/does-it-work/bollinger-bands/)** Mostly not, so far. 3 of our 13 Bollinger Band bots are up after 38 to 55 days on new prices, and four lost so much that we stopped them. The plain bounce turned $1,000 into $766; buying the same 20 coins on the same day and doing nothing left $679.

## Skill, luck or one good day?

- **Against random entries.** Each strategy with 5 or more trades is compared with 1,000 random versions of itself: the same coins, trade lengths, stakes and fees, but random entry times. 53 of 417 beat at least 95% of their random versions, where luck alone would give about 21. 97 landed in the bottom 5%. The middle random version lost money in 342 of the 417 cases.
- **Against holding, with the same money at work.** Sitting in cash beats a falling market for free, so each strategy is also compared with holding the same coins with the same average amount invested. 181 of 546 did better by at least a dollar.
- **Without the best day.** Take away each winner's best day, and 49 of 136 are still up by more than a dollar. Without its best week: 19 of 136. [TASSessionEth1h](https://tradingagentstack.com/algo-strategies/tassessioneth1h/), the best one, goes from $1,140 to $1,056.

Two cautions. Many of these files are versions of the same few ideas, so they aren't separate proofs. And real entries bunch up on the same days while the random ones are spread out, which makes random entries easier to beat. The numbers for every strategy are in [results/spot.csv](results/spot.csv).

## How each collection is doing

| Collection | Strategies that have traded | Up | Middle result | Best so far |
|---|---:|---:|---:|---|
| [Kelme108/quant-trading-lab](https://github.com/Kelme108/quant-trading-lab) | 70 | 11 | $987 | [USSessionOvernightHold\_H058\_v1](https://tradingagentstack.com/algo-strategies/ussessionovernighthold-h058-v1/) $1,060 |
| [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies) | 40 | 2 | $700 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) $1,127 |
| [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies) | 30 | 4 | $807 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) $1,058 |
| [IvanLetteri/AITA---Strategies](https://github.com/IvanLetteri/AITA---Strategies) | 27 | 8 | $994 | [hilo\_strat](https://tradingagentstack.com/algo-strategies/hilo-strat/) $1,028 |
| [PeetCrypto/freqtrade-stuff](https://github.com/PeetCrypto/freqtrade-stuff) | 25 | 6 | $989 | [Seb](https://tradingagentstack.com/algo-strategies/seb/) $1,010 |
| [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff) | 21 | 9 | $998 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) $1,112 |
| [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies) | 20 | 6 | $995 | [eltoro1\_4\_simple](https://tradingagentstack.com/algo-strategies/eltoro1-4-simple/) $1,049 |
| [davidzr/freqtrade-strategies](https://github.com/davidzr/freqtrade-strategies) | 19 | 11 | $1,001 | [CBPete9](https://tradingagentstack.com/algo-strategies/cbpete9/) $1,011 |
| [OARR24/BTC-Strategy-Lab](https://github.com/OARR24/BTC-Strategy-Lab) | 9 | 3 | $993 | [MoneyFlowMomentum30m\_PublicV1](https://tradingagentstack.com/algo-strategies/moneyflowmomentum30m-publicv1/) $1,036 |
| [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs) | 9 | 2 | $986 | [ClucDCA](https://tradingagentstack.com/algo-strategies/clucdca/) $1,024 |
| [](https://github.com/) | 8 | 2 | $999 | [PRICEFOLLOWINGX](https://tradingagentstack.com/algo-strategies/pricefollowingx/) $1,031 |
| [XQuant42/ft\_pantheon](https://github.com/XQuant42/ft_pantheon) | 8 | 3 | $999 | [BinClucMadV1\_by\_XQuant42](https://tradingagentstack.com/algo-strategies/binclucmadv1-by-xquant42/) $1,003 |
| [keepxc/freqtrade-wyckoff-strategy](https://github.com/keepxc/freqtrade-wyckoff-strategy) | 8 | 0 | $1,000 | [DonchianV1RSize](https://tradingagentstack.com/algo-strategies/donchianv1rsize/) $1,000 |
| [Nhebi23/halal-algo-trading-strategies](https://github.com/Nhebi23/halal-algo-trading-strategies) | 7 | 3 | $992 | [Strategy17\_DCA\_Bot](https://tradingagentstack.com/algo-strategies/strategy17-dca-bot/) $1,018 |
| [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade) | 7 | 5 | $1,003 | [NFI3](https://tradingagentstack.com/algo-strategies/nfi3/) $1,005 |
| [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies) | 7 | 3 | $994 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) $1,032 |
| [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai) | 6 | 1 | $981 | [CanonicalR2VolatilityAdjustedBreakoutLong](https://tradingagentstack.com/algo-strategies/canonicalr2volatilityadjustedbreakoutlong/) $1,005 |
| [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy) | 6 | 1 | $990 | [CombinedBinHAndClucV8XH](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8xh/) $1,016 |
| [ASGDLO/stra](https://github.com/ASGDLO/stra) | 5 | 0 | $969 | [CustomADXStrategy](https://tradingagentstack.com/algo-strategies/customadxstrategy/) $998 |
| [SAOSurvivor/crypto-trading-bot](https://github.com/SAOSurvivor/crypto-trading-bot) | 5 | 1 | $987 | [StochasticRSIStrategy](https://tradingagentstack.com/algo-strategies/stochasticrsistrategy/) $1,002 |
| [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff) | 5 | 0 | $457 | [ObeliskIM\_v1\_1](https://tradingagentstack.com/algo-strategies/obeliskim-v1-1/) $917 |
| [cesgur2002/trade-bot](https://github.com/cesgur2002/trade-bot) | 5 | 0 | $981 | [RSIMACDStrategy](https://tradingagentstack.com/algo-strategies/rsimacdstrategy/) $994 |
| [djienne/YOUTUBE\_STRATEGIES\_FREQTRADE](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE) | 5 | 3 | $1,003 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) $1,074 |
| [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work) | 5 | 0 | $927 | [RSIDirectionalWithTrendSlow](https://tradingagentstack.com/algo-strategies/rsidirectionalwithtrendslow/) $994 |
| [realm520/FreqBot](https://github.com/realm520/FreqBot) | 5 | 1 | $998 | [TrendFollowProfitStrategy](https://tradingagentstack.com/algo-strategies/trendfollowprofitstrategy/) $1,006 |
| [Jos-few43/money-printer](https://github.com/Jos-few43/money-printer) | 4 | 0 | $984 | [RSIBBStrategy](https://tradingagentstack.com/algo-strategies/rsibbstrategy/) $987 |
| [TraderAlice/Auto-Quant](https://github.com/TraderAlice/Auto-Quant) | 4 | 1 | $990 | [MeanRevBB](https://tradingagentstack.com/algo-strategies/meanrevbb-12922d/) $1,013 |
| [doonstudio/freqtrade-lab](https://github.com/doonstudio/freqtrade-lab) | 4 | 0 | $978 | [MeanRevBb](https://tradingagentstack.com/algo-strategies/meanrevbb/) $1,000 |
| [emrebekar/freqtrade-skills](https://github.com/emrebekar/freqtrade-skills) | 4 | 2 | $994 | [GoalRange](https://tradingagentstack.com/algo-strategies/goalrange/) $1,005 |
| [kristenmo20/freqtrade-strategies](https://github.com/kristenmo20/freqtrade-strategies) | 4 | 0 | $999 | [keltnerhopt\_by\_kristenmo20](https://tradingagentstack.com/algo-strategies/keltnerhopt-by-kristenmo20/) $999 |
| [mlsys-io/PortfolioBench](https://github.com/mlsys-io/PortfolioBench) | 4 | 1 | $994 | [PolymarketPortfolio](https://tradingagentstack.com/algo-strategies/polymarketportfolio/) $1,000 |
| [AiBotCoder-dev/crypto-trader](https://github.com/AiBotCoder-dev/crypto-trader) | 3 | 0 | $995 | [RsiDipStrategy](https://tradingagentstack.com/algo-strategies/rsidipstrategy/) $999 |
| [Aslan-Arcana/freqtrade-dual-horizon-strategy](https://github.com/Aslan-Arcana/freqtrade-dual-horizon-strategy) | 3 | 2 | $1,001 | [RegimeMomentumV2](https://tradingagentstack.com/algo-strategies/regimemomentumv2/) $1,007 |
| [Hy1an/ASTROLABE](https://github.com/Hy1an/ASTROLABE) | 3 | 0 | $959 | [EmaBreakoutVarConfirm2](https://tradingagentstack.com/algo-strategies/emabreakoutvarconfirm2/) $993 |
| [KhalilGibrotha/freqtrade-antigravity-bot](https://github.com/KhalilGibrotha/freqtrade-antigravity-bot) | 3 | 2 | $1,000 | [CombinedStrategy](https://tradingagentstack.com/algo-strategies/combinedstrategy/) $1,002 |
| [dcfran3/freqtrade\_strategies](https://github.com/dcfran3/freqtrade_strategies) | 3 | 1 | $998 | [S09](https://tradingagentstack.com/algo-strategies/s09/) $1,006 |
| [erdincyasar/freqtrade\_kanaxe](https://github.com/erdincyasar/freqtrade_kanaxe) | 3 | 3 | $1,002 | [BigZ04NextHO](https://tradingagentstack.com/algo-strategies/bigz04nextho/) $1,004 |
| [hansen1015/freqtrade\_strategy](https://github.com/hansen1015/freqtrade_strategy) | 3 | 1 | $730 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) $1,044 |
| [iterativv/NostalgiaForInfinity](https://github.com/iterativv/NostalgiaForInfinity) | 3 | 3 | $1,044 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) $1,050 |
| [mimzyflow/ai-trading-supervisor](https://github.com/mimzyflow/ai-trading-supervisor) | 3 | 1 | $986 | [MoussaTrendGuard](https://tradingagentstack.com/algo-strategies/moussatrendguard/) $1,007 |

"Middle result" is the median: half the collection's strategies did better, half did worse. Strategies joined on different days, so compare collections loosely. Our own 51 test bots have a middle result of $951.

## All the results

| File | What's in it |
|---|---|
| [SPOT.md](SPOT.md) | All 2170 spot strategies, grouped by how they're doing |
| [strategies/](strategies/README.md) | One page per strategy with at least 14 days on record, sorted by type |
| [LEVERAGE.md](LEVERAGE.md) | 465 futures strategies with leverage, shorts, funding fees and liquidations |
| [results/spot.csv](results/spot.csv), [results/leverage.csv](results/leverage.csv) | The same tables for a spreadsheet or pandas |
| [results/latest.json](results/latest.json) | Both boards in one file |
| [results/history.csv](results/history.csv) | How many strategies were up on each day |
| [backtest-study/](backtest-study/README.md) | The backtest study, with its data |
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
