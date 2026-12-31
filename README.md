# Freqtrade strategies, tested forward every day

A backtest shows how a strategy would have done on prices its author could already see. This page shows what happened after that.

We take open-source [Freqtrade](https://github.com/freqtrade/freqtrade) strategies from public GitHub repos, freeze each one's code the day it joins, and run it on every new day of prices with $1,000 of paper money. The losers stay on the page. We also run test bots of our own, marked "ours".

**As of December 31, 2026: 165 of the 764 spot strategies with a running record are up.** Simply holding the same 20 coins since November 7, 2026 turned $1,000 into $684.

Updated daily by [TradingAgentStack (tradingagentstack.com)](https://tradingagentstack.com/algo-strategies/). Click any strategy for its full record: every day, the costs, what its code does, and how to run it yourself.

## Top 20 today

| # | Strategy | From | $1,000 became | After order costs | Trades | Worst drop | Days |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | [TASSessionEth1h](https://tradingagentstack.com/algo-strategies/tassessioneth1h/) | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines/tas_session_eth.py) | **$1,129** | $1,131 | 11 | 10.6% | 22 |
| 2 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) | [freqtrade](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/berlinguyinca/ClucMay72018.py) | **$1,127** | $1,088 | 89 | 0.8% | 54 |
| 3 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/VWAP.py) | **$1,112** | $1,091 | 27 | 1.8% | 51 |
| 4 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) | [hansen1015](https://github.com/hansen1015/freqtrade_strategy/blob/4b7d342c2a5c6664c00b6a1855e7354a2ffd8225/HansenSmaOffsetV1.py) | **$1,081** | $1,081 | 5 | 7.7% | 51 |
| 5 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) | [djienne](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE/blob/31ba6ef01a27d119a00b3544125d0cc73d711a13/Strategies/Market_Making/user_data/strategies/Market_Making.py) | **$1,075** | $973 | 171 | 0.2% | 9 |
| 6 | [KC\_BB](https://tradingagentstack.com/algo-strategies/kc-bb/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/KC_BB.py) | **$1,068** | $1,062 | 26 | 3.7% | 51 |
| 7 | [adaptive](https://tradingagentstack.com/algo-strategies/adaptive/) | [jilv220](https://github.com/jilv220/freqtrade-stuff/blob/786f1e7cdea930dc7bfc4fe926e8a9629514e27d/adaptive.py) | **$1,065** | $1,061 | 16 | 0.9% | 51 |
| 8 | [vulcan](https://tradingagentstack.com/algo-strategies/vulcan/) | [IvanLetteri](https://github.com/IvanLetteri/AITA---Strategies/blob/a4cb11d1d0822fbc7495938a5532bc5fa6251b84/vulcan/Vulcan.py) | **$1,062** | $1,061 | 10 | 3.5% | 4 |
| 9 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) | [werkkrew](https://github.com/werkkrew/freqtrade-strategies/blob/582e9649a88623b6f85f03a63bfa68410cd8ad8a/strategies/archived/Cluc5werk.py) | **$1,058** | $1,049 | 22 | 12.1% | 51 |
| 10 | [SupertrendMTFIntraday\_H083\_v1](https://tradingagentstack.com/algo-strategies/supertrendmtfintraday-h083-v1/) | [Kelme108](https://github.com/Kelme108/quant-trading-lab/blob/f63933da0a156e30872e15965128116066bac204/user_data/strategies/_archive/SupertrendMTFIntraday_H083_v1.py) | **$1,057** | $1,055 | 17 | 2.3% | 3 |
| 11 | [USSessionOvernightHold\_H058\_v1](https://tradingagentstack.com/algo-strategies/ussessionovernighthold-h058-v1/) | [Kelme108](https://github.com/Kelme108/quant-trading-lab/blob/f63933da0a156e30872e15965128116066bac204/user_data/strategies/_archive/USSessionOvernightHold_H058_v1.py) | **$1,056** | $1,056 | 15 | 2.3% | 5 |
| 12 | [Macd\_by\_thesmoothoperator](https://tradingagentstack.com/algo-strategies/macd-by-thesmoothoperator/) | [the-smooth-operator](https://github.com/the-smooth-operator/freqtrade-strategies/blob/b0645dffd859be18cf266bce916dc65425f704ef/Macd.py) | **$1,054** | $1,053 | 5 | 0.2% | 1 |
| 13 | [vulcanhopt](https://tradingagentstack.com/algo-strategies/vulcanhopt/) | [IvanLetteri](https://github.com/IvanLetteri/AITA---Strategies/blob/a4cb11d1d0822fbc7495938a5532bc5fa6251b84/vulcan/VulcanHopt.py) | **$1,052** | $1,052 | 11 | 4.0% | 4 |
| 14 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX8.py) | **$1,051** | $1,016 | 13 | 3.3% | 51 |
| 15 | [MoneyFlowMomentum30m\_PublicV1](https://tradingagentstack.com/algo-strategies/moneyflowmomentum30m-publicv1/) | [OARR24](https://github.com/OARR24/BTC-Strategy-Lab/blob/e1a333b60f09f9cf0f97155cf3476b53ec61e90e/strategies/BTC/improvements/MoneyFlowMomentum30m_PublicV1.py) | **$1,047** | $1,050 | 28 | 2.6% | 5 |
| 16 | [MoneyFlowMomentum30m](https://tradingagentstack.com/algo-strategies/moneyflowmomentum30m/) | [OARR24](https://github.com/OARR24/BTC-Strategy-Lab/blob/e1a333b60f09f9cf0f97155cf3476b53ec61e90e/strategies/BTC/originals/MoneyFlowMomentum30m.py) | **$1,046** | $1,057 | 24 | 3.8% | 4 |
| 17 | [MarketCypherHyperStrategy](https://tradingagentstack.com/algo-strategies/marketcypherhyperstrategy/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/wavetrend/MarketCypherHyperStrategy.py) | **$1,044** | $1,041 | 7 | 1.5% | 3 |
| 18 | [NostalgiaForInfinityX6](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx6/) | [iterativv](https://github.com/iterativv/NostalgiaForInfinity/blob/75790918caac247449993f37fca94b9eeea07235/NostalgiaForInfinityX6.py) | **$1,044** | $1,010 | 16 | 5.3% | 51 |
| 19 | [MaRsiAdxStrategy](https://tradingagentstack.com/algo-strategies/marsiadxstrategy/) | [Moontaehyeon01](https://github.com/Moontaehyeon01/tradingAI/blob/a3b196c98d0f077249192b137f1ae4f7c852d6d4/freqtrade/strategies/MaRsiAdxStrategy.py) | **$1,044** | $1,044 | 5 | 2.0% | 4 |
| 20 | [eltoro1\_4\_simple](https://tradingagentstack.com/algo-strategies/eltoro1-4-simple/) | [RoboticAutomations](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/pivot-supertrend/eltoro1_4_simple.py) | **$1,044** | $1,043 | 5 | 2.5% | 4 |

None of these has passed our bar for proven on paper yet. Most records are still short, and a few good trades can put a strategy near the top. [See every strategy, including the ones that lost](SPOT.md).

## A portfolio that picks from these bots

**[One $1,000 paper wallet](portfolio/README.md)** follows up to ten of them by fixed rules and drops the ones that fail. It starts on January 1, 2027. The rules are fixed from its first picks on, the day before.

## Can you trust a backtest?

**[What a backtest tells you about a free trading bot](backtest-study/README.md)**: it tells you what to throw away, not what to pick. We compared the backtest 108 bots had on the day they joined with what they did afterwards. Of the 57 whose backtest lost more than 10%, 1 was up. Of the 21 whose backtest made money, 13 were. The data is in the folder.

## Does it work? Popular strategies, one at a time

- **[Does the MACD strategy work?](https://tradingagentstack.com/does-it-work/macd/)** Mostly not, so far. 1 of our 8 MACD bots is up after 22 to 54 days on new prices, and four lost so much that we stopped them. The plain cross turned $1,000 into $777; buying the same 20 coins on the same day and doing nothing left $735.
- **[Does the RSI strategy work?](https://tradingagentstack.com/does-it-work/rsi/)** Mostly not, so far. 1 of our 8 RSI bots is up after 22 to 51 days on new prices, and five lost so much that we stopped them. The textbook rule turned $1,000 into $853; buying the same 20 coins on the same day and doing nothing left $735.
- **[Does the Bollinger Bands strategy work?](https://tradingagentstack.com/does-it-work/bollinger-bands/)** Mostly not, so far. 3 of our 13 Bollinger Band bots are up after 38 to 54 days on new prices, and four lost so much that we stopped them. The plain bounce turned $1,000 into $766; buying the same 20 coins on the same day and doing nothing left $703.

## Skill, luck or one good day?

- **Against random entries.** Each strategy with 5 or more trades is compared with 1,000 random versions of itself: the same coins, trade lengths, stakes and fees, but random entry times. 95 of 380 beat at least 95% of their random versions, where luck alone would give about 19. 51 landed in the bottom 5%. The middle random version lost money in 327 of the 380 cases.
- **Against holding, with the same money at work.** Sitting in cash beats a falling market for free, so each strategy is also compared with holding the same coins with the same average amount invested. 156 of 485 did better by at least a dollar.
- **Without the best day.** Take away each winner's best day, and 60 of 165 are still up by more than a dollar. Without its best week: 16 of 165. [TASSessionEth1h](https://tradingagentstack.com/algo-strategies/tassessioneth1h/), the best one, goes from $1,129 to $1,045.

Two cautions. Many of these files are versions of the same few ideas, so they aren't separate proofs. And real entries bunch up on the same days while the random ones are spread out, which makes random entries easier to beat. The numbers for every strategy are in [results/spot.csv](results/spot.csv).

## How each collection is doing

| Collection | Strategies that have traded | Up | Middle result | Best so far |
|---|---:|---:|---:|---|
| [Kelme108/quant-trading-lab](https://github.com/Kelme108/quant-trading-lab) | 68 | 27 | $997 | [SupertrendMTFIntraday\_H083\_v1](https://tradingagentstack.com/algo-strategies/supertrendmtfintraday-h083-v1/) $1,057 |
| [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies) | 39 | 2 | $695 | [ClucMay72018](https://tradingagentstack.com/algo-strategies/clucmay72018/) $1,127 |
| [werkkrew/freqtrade-strategies](https://github.com/werkkrew/freqtrade-strategies) | 30 | 4 | $807 | [Cluc5werk](https://tradingagentstack.com/algo-strategies/cluc5werk/) $1,058 |
| [IvanLetteri/AITA---Strategies](https://github.com/IvanLetteri/AITA---Strategies) | 24 | 9 | $994 | [vulcan](https://tradingagentstack.com/algo-strategies/vulcan/) $1,062 |
| [jilv220/freqtrade-stuff](https://github.com/jilv220/freqtrade-stuff) | 21 | 9 | $994 | [VWAP](https://tradingagentstack.com/algo-strategies/vwap/) $1,112 |
| [PeetCrypto/freqtrade-stuff](https://github.com/PeetCrypto/freqtrade-stuff) | 20 | 8 | $997 | [Seb](https://tradingagentstack.com/algo-strategies/seb/) $1,041 |
| [davidzr/freqtrade-strategies](https://github.com/davidzr/freqtrade-strategies) | 18 | 12 | $1,002 | [CBPete9](https://tradingagentstack.com/algo-strategies/cbpete9/) $1,011 |
| [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies) | 15 | 10 | $1,013 | [MarketCypherHyperStrategy](https://tradingagentstack.com/algo-strategies/marketcypherhyperstrategy/) $1,044 |
| [OARR24/BTC-Strategy-Lab](https://github.com/OARR24/BTC-Strategy-Lab) | 9 | 7 | $1,012 | [MoneyFlowMomentum30m\_PublicV1](https://tradingagentstack.com/algo-strategies/moneyflowmomentum30m-publicv1/) $1,047 |
| [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs) | 9 | 2 | $986 | [ClucDCA](https://tradingagentstack.com/algo-strategies/clucdca/) $1,024 |
| [Nhebi23/halal-algo-trading-strategies](https://github.com/Nhebi23/halal-algo-trading-strategies) | 7 | 0 | $991 | [Strategy11\_Stochastic](https://tradingagentstack.com/algo-strategies/strategy11-stochastic/) $1,000 |
| [i1ya/freqtrade-strategies](https://github.com/i1ya/freqtrade-strategies) | 7 | 4 | $1,001 | [CombinedBinHClucAndMADV5](https://tradingagentstack.com/algo-strategies/combinedbinhclucandmadv5/) $1,031 |
| [](https://github.com/) | 6 | 2 | $999 | [PRICEFOLLOWINGX](https://tradingagentstack.com/algo-strategies/pricefollowingx/) $1,031 |
| [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai) | 6 | 1 | $991 | [CanonicalR2VolatilityAdjustedBreakoutLong](https://tradingagentstack.com/algo-strategies/canonicalr2volatilityadjustedbreakoutlong/) $1,004 |
| [phuchust/freqtrade\_strategy](https://github.com/phuchust/freqtrade_strategy) | 6 | 1 | $990 | [CombinedBinHAndClucV8XH](https://tradingagentstack.com/algo-strategies/combinedbinhandclucv8xh/) $1,013 |
| [ASGDLO/stra](https://github.com/ASGDLO/stra) | 5 | 1 | $991 | [CustomADXStrategy](https://tradingagentstack.com/algo-strategies/customadxstrategy/) $1,029 |
| [SAOSurvivor/crypto-trading-bot](https://github.com/SAOSurvivor/crypto-trading-bot) | 5 | 1 | $993 | [StochasticRSIStrategy](https://tradingagentstack.com/algo-strategies/stochasticrsistrategy/) $1,002 |
| [brookmiles/freqtrade-stuff](https://github.com/brookmiles/freqtrade-stuff) | 5 | 0 | $457 | [ObeliskIM\_v1\_1](https://tradingagentstack.com/algo-strategies/obeliskim-v1-1/) $919 |
| [cesgur2002/trade-bot](https://github.com/cesgur2002/trade-bot) | 5 | 1 | $994 | [RSITrendRegime1hStrategy](https://tradingagentstack.com/algo-strategies/rsitrendregime1hstrategy/) $1,008 |
| [djienne/YOUTUBE\_STRATEGIES\_FREQTRADE](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE) | 5 | 4 | $1,014 | [Market\_Making](https://tradingagentstack.com/algo-strategies/market-making/) $1,075 |
| [paulcpk/freqtrade-strategies-that-work](https://github.com/paulcpk/freqtrade-strategies-that-work) | 5 | 0 | $949 | [RSIDirectionalWithTrendSlow](https://tradingagentstack.com/algo-strategies/rsidirectionalwithtrendslow/) $994 |
| [realm520/FreqBot](https://github.com/realm520/FreqBot) | 5 | 1 | $998 | [MeanReversionProfitStrategy](https://tradingagentstack.com/algo-strategies/meanreversionprofitstrategy/) $1,002 |
| [Jos-few43/money-printer](https://github.com/Jos-few43/money-printer) | 4 | 1 | $996 | [OnChainMomentumStrategy](https://tradingagentstack.com/algo-strategies/onchainmomentumstrategy/) $1,014 |
| [TraderAlice/Auto-Quant](https://github.com/TraderAlice/Auto-Quant) | 4 | 1 | $998 | [MeanRevBB](https://tradingagentstack.com/algo-strategies/meanrevbb-12922d/) $1,017 |
| [doonstudio/freqtrade-lab](https://github.com/doonstudio/freqtrade-lab) | 4 | 1 | $987 | [MeanRevBb](https://tradingagentstack.com/algo-strategies/meanrevbb/) $1,001 |
| [emrebekar/freqtrade-skills](https://github.com/emrebekar/freqtrade-skills) | 4 | 1 | $997 | [GoalRange](https://tradingagentstack.com/algo-strategies/goalrange/) $1,002 |
| [mlsys-io/PortfolioBench](https://github.com/mlsys-io/PortfolioBench) | 4 | 1 | $994 | [StochasticCciStrategy](https://tradingagentstack.com/algo-strategies/stochasticccistrategy/) $1,001 |
| [AiBotCoder-dev/crypto-trader](https://github.com/AiBotCoder-dev/crypto-trader) | 3 | 0 | $994 | [RsiDipStrategy](https://tradingagentstack.com/algo-strategies/rsidipstrategy/) $999 |
| [Aslan-Arcana/freqtrade-dual-horizon-strategy](https://github.com/Aslan-Arcana/freqtrade-dual-horizon-strategy) | 3 | 3 | $1,019 | [RegimeMomentumV2](https://tradingagentstack.com/algo-strategies/regimemomentumv2/) $1,030 |
| [Hy1an/ASTROLABE](https://github.com/Hy1an/ASTROLABE) | 3 | 0 | $987 | [EmaBreakoutVarConfirm2](https://tradingagentstack.com/algo-strategies/emabreakoutvarconfirm2/) $1,000 |
| [KhalilGibrotha/freqtrade-antigravity-bot](https://github.com/KhalilGibrotha/freqtrade-antigravity-bot) | 3 | 2 | $1,006 | [SniperStrategy](https://tradingagentstack.com/algo-strategies/sniperstrategy/) $1,013 |
| [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade) | 3 | 2 | $1,004 | [VolatilitySystem](https://tradingagentstack.com/algo-strategies/volatilitysystem/) $1,007 |
| [XQuant42/ft\_pantheon](https://github.com/XQuant42/ft_pantheon) | 3 | 0 | $998 | [FrankenStrat](https://tradingagentstack.com/algo-strategies/frankenstrat/) $1,000 |
| [hansen1015/freqtrade\_strategy](https://github.com/hansen1015/freqtrade_strategy) | 3 | 1 | $730 | [HansenSmaOffsetV1](https://tradingagentstack.com/algo-strategies/hansensmaoffsetv1/) $1,081 |
| [iterativv/NostalgiaForInfinity](https://github.com/iterativv/NostalgiaForInfinity) | 3 | 3 | $1,044 | [NostalgiaForInfinityX8](https://tradingagentstack.com/algo-strategies/nostalgiaforinfinityx8/) $1,051 |
| [mimzyflow/ai-trading-supervisor](https://github.com/mimzyflow/ai-trading-supervisor) | 3 | 1 | $994 | [MoussaTrendGuard](https://tradingagentstack.com/algo-strategies/moussatrendguard/) $1,007 |

"Middle result" is the median: half the collection's strategies did better, half did worse. Strategies joined on different days, so compare collections loosely. Our own 51 test bots have a middle result of $965.

## All the results

| File | What's in it |
|---|---|
| [SPOT.md](SPOT.md) | All 2082 spot strategies, grouped by how they're doing |
| [strategies/](strategies/README.md) | One page per strategy with at least 14 days on record, sorted by type |
| [LEVERAGE.md](LEVERAGE.md) | 460 futures strategies with leverage, shorts, funding fees and liquidations |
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
