# Every strategy with leverage

As of December 23, 2026. Binance USDT perpetuals with shorts, funding fees and liquidations by the exchange's own rules. Never compared with the spot strategies: leverage makes both the wins and the losses bigger.

[Back to the summary](README.md)

## On the board (31)

Has traded.

| Strategy | Code from | Candles | Leverage | Liquidations | $1,000 became | After order costs | Trades | Worst drop | Days |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| TASLevTrend4h5x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 4h | 5x | 0 | $1,954 | $1,953 | 34 | 48.2% | 43 |
| TASLevTrend4h3x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 4h | 3x | 0 | $1,600 | $1,599 | 34 | 33.9% | 43 |
| TASLevTrend4h1x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 4h | 1x | 0 | $1,196 | $1,196 | 34 | 13.8% | 43 |
| VolatilitySystem | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/VolatilitySystem.py) | 1h | 2x | 0 | $1,175 | $1,175 | 15 | 21.3% | 43 |
| TASSessionEthLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_session_eth_ls.py) | 1h | 1x | 0 | $1,111 | $1,111 | 13 | 11.9% | 14 |
| TASUtBotLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_ut_bot_ls.py) | 1h | 1x | 0 | $1,106 | $1,069 | 326 | 9.8% | 25 |
| ConsensusShort | [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/ConsensusShort.py) | 5m | 1x | 0 | $1,067 | $1,057 | 211 | 17.9% | 21 |
| TASRsiUpsideLS4h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_rsi_upside_ls.py) | 4h | 1x | 0 | $1,038 | $1,038 | 3 | 13.3% | 25 |
| TASFundingCarry1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_funding_carry.py) | 1h | 1x | 0 | $1,035 | $1,033 | 12 | 3.1% | 25 |
| TASEmaMacdRsiLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASEmaMacdRsiLS1h.py) | 1h | 1x | 0 | $1,024 | $1,012 | 9 | 1.2% | 1 |
| FAdxSmaStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/FAdxSmaStrategy.py) | 1h | 1x | 0 | $1,013 | $1,009 | 13 | 2.0% | 43 |
| TASNegFundingLong1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_neg_funding.py) | 1h | 1x | 0 | $1,005 | $1,000 | 42 | 14.5% | 25 |
| TASSupertrendRegimeTp4h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASSupertrendRegimeTp4h.py) | 4h | 1x | 0 | $988 | $988 | 1 | 1.2% | 1 |
| TASSessionBtcReversalLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASSessionBtcReversalLS1h.py) | 1h | 1x | 0 | $964 | $964 | 2 | 5.4% | 1 |
| TASFlowFadeDynamic1m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_flow_fade.py) | 1m | 1x | 0 | $961 | $951 | 209 | 3.9% | 25 |
| TRIX | [djienne/YOUTUBE\_STRATEGIES\_FREQTRADE](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE/blob/31ba6ef01a27d119a00b3544125d0cc73d711a13/Strategies/TRIX_LS/user_data/strategies/TRIX.py) | 1h | 1x | 0 | $931 | $931 | 25 | 7.8% | 1 |
| TASFlowFadeRegime1m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_flow_fade.py) | 1m | 1x | 0 | $911 | $902 | 462 | 8.9% | 25 |
| TASBtcEvening1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_btc_evening.py) | 1h | 1x | 0 | $907 | $904 | 25 | 14.8% | 25 |
| TASBtcEveningHighVol1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_btc_evening.py) | 1h | 1x | 0 | $907 | $904 | 25 | 14.8% | 25 |
| TASCrossMomLS1d | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_cross_momentum_ls.py) | 1d | 1x | 0 | $882 | $882 | 14 | 14.2% | 25 |
| TASFlowFade1m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_flow_fade.py) | 1m | 1x | 0 | $868 | $849 | 655 | 13.3% | 25 |
| TWAPStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/TWAPStrategy.py) | 15m | 1x | 0 | $810 | $797 | 346 | 24.7% | 21 |
| AlmgrenChrissStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/AlmgrenChrissStrategy.py) | 15m | 1x | 0 | $771 | $752 | 130 | 27.8% | 21 |
| TASLevRsiDip1h1x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 1x | 0 | $770 | $770 | 63 | 32.8% | 43 |
| TASLevHoldBTC1x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 1x | 0 | $637 | $637 | 1 | 43.9% | 43 |
| TASLevRsiDip1h3x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 3x | 0 | $358 | $358 | 63 | 81.1% | 43 |
| TASLevHoldBTC2x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 2x | 0 | $273 | $273 | 1 | 87.7% | 43 |
| TASLevHoldBTC10x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 10x | 1 | $103 | $103 | 2 | 94.2% | 43 |
| TASLevHoldBTC5x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 5x | 1 | $86 | $86 | 2 | 93.5% | 43 |
| TASLevHoldBTC3x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 3x | 1 | $75 | $75 | 2 | 93.6% | 43 |
| TASLevRsiDip1h5x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 5x | 6 | $36 | $36 | 69 | 98.3% | 43 |

## No trade yet (1)

Running, but its rules haven't bought anything.

| Strategy | Code from | Candles | Joined |
|---|---|---|---|
| TASKeltnerAdxTp4h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASKeltnerAdxTp4h.py) | 4h | 2026-12-22 |

## Joining now (64)

Waiting for its first daily result.

| Strategy | Code from | Candles | Joined |
|---|---|---|---|
| AdaptiveRegime | [Kureshi25/cryptobot](https://github.com/Kureshi25/cryptobot/blob/c8ffbaabee9f63630e179c698c53df4916b93f8e/user_data/strategies/AdaptiveRegime.py) | 1d | 2026-12-23 |
| AJ\_SMC\_FVG\_OB\_V44\_SWEEP\_BREAKDOWN\_VARIANT\_B | [afjabarin/ALGO\_BOT\_FREQTRADE](https://github.com/afjabarin/ALGO_BOT_FREQTRADE/blob/e4d34506ba5d02f5939c35d3f497175d44effb14/ALGO_BOT_FREQTRADE/strategies/AJ_SMC_FVG_OB_V44_SWEEP_BREAKDOWN_VARIANT_B.py) | 5m | 2026-12-23 |
| AlphaRegime\_Futures\_Strategy | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/AlphaRegime_Futures_Strategy.py) | 1h | 2026-12-23 |
| ApexDualAlpha\_15m\_Strategy | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_15m_Strategy.py) | 15m | 2026-12-23 |
| ApexDualAlpha\_HighVelocity | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_HighVelocity.py) | 1h | 2026-12-23 |
| ApexDualAlpha\_Omni\_Strategy | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_Omni_Strategy.py) | 1h | 2026-12-23 |
| ApexDualAlpha\_Omni\_V11\_Calibrated | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_Omni_V11_Calibrated.py) | 1h | 2026-12-23 |
| ApexDualAlpha\_Omni\_V11\_OptionB | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_Omni_V11_OptionB.py) | 1h | 2026-12-23 |
| ApexDualAlpha\_Omni\_V12\_Active | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_Omni_V12_Active.py) | 1h | 2026-12-23 |
| ApexDualAlpha\_Omni\_V13\_HighVelocity | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_Omni_V13_HighVelocity.py) | 1h | 2026-12-23 |
| ApexTriAlpha\_V2\_Strategy | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexTriAlpha_V2_Strategy.py) | 1h | 2026-12-23 |
| BandtasticFiboHyper\_opt102 | [0xkl/freqtrade-strategies-load](https://github.com/0xkl/freqtrade-strategies-load/blob/8c1ae59a721abf7cd693130980ba513b75e60d4b/BandtasticFiboHyper_v3/BandtasticFiboHyper_opt102.py) | 5m | 2026-12-23 |
| BandtasticFiboHyper\_opt314 | [0xkl/freqtrade-strategies-load](https://github.com/0xkl/freqtrade-strategies-load/blob/8c1ae59a721abf7cd693130980ba513b75e60d4b/BandtasticFiboHyper_v3/BandtasticFiboHyper_opt314.py) | 5m | 2026-12-23 |
| BandtasticFiboHyper\_opt490 | [0xkl/freqtrade-strategies-load](https://github.com/0xkl/freqtrade-strategies-load/blob/8c1ae59a721abf7cd693130980ba513b75e60d4b/BandtasticFiboHyper_v3/BandtasticFiboHyper_opt490.py) | 5m | 2026-12-23 |
| BaselineEMAADX | [jcd1991/market-behavior-lab](https://github.com/jcd1991/market-behavior-lab/blob/5611c3a8eef82439963d38c2c147ccc64e2d7e14/user_data/strategies/BaselineEMAADX.py) | 1h | 2026-12-23 |
| Best5m | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/Best5m.py) | 5m | 2026-12-23 |
| BoxBreakoutStrategy | [Moontaehyeon01/tradingAI](https://github.com/Moontaehyeon01/tradingAI/blob/a3b196c98d0f077249192b137f1ae4f7c852d6d4/freqtrade/strategies/BoxBreakoutStrategy.py) | 1h | 2026-12-23 |
| BoxBreakoutV2Strategy | [Moontaehyeon01/tradingAI](https://github.com/Moontaehyeon01/tradingAI/blob/a3b196c98d0f077249192b137f1ae4f7c852d6d4/freqtrade/strategies/BoxBreakoutV2Strategy.py) | 1h | 2026-12-23 |
| BtcBearRallyFadeV1 | [LoLoSenPai/freqtrade-hl-bot](https://github.com/LoLoSenPai/freqtrade-hl-bot/blob/11a5d3238922a0376470e2096cb27b52c83df4e6/user_data/strategies/BtcBearRallyFadeV1.py) | 15m | 2026-12-23 |
| Candidate01PullbackReclaim15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/01_pullback_reclaim.py) | 15m | 2026-12-23 |
| Candidate02AtrTrendBreakout15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/02_atr_trend_breakout.py) | 15m | 2026-12-23 |
| Candidate04VolumeRsiImpulse15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/04_volume_rsi_impulse.py) | 15m | 2026-12-23 |
| Candidate05FastEmaContinuation15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/05_fast_ema_continuation.py) | 15m | 2026-12-23 |
| Candidate07ParticipationMomentum15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/07_participation_momentum.py) | 15m | 2026-12-23 |
| Candidate09AtrVolumeMomentum15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/09_atr_volume_momentum.py) | 15m | 2026-12-23 |
| CausalDonchian | [frank-quant/ai-trading-videos](https://github.com/frank-quant/ai-trading-videos/blob/87da5d96c72a16ef7ff95513c308de13a4fb3bab/EP007_fourteen-llm-quant-benchmark/submissions/gpt-6-astra-ultra/strategies/CausalDonchian.py) | 4h | 2026-12-23 |
| DualTrend | [frank-quant/ai-trading-videos](https://github.com/frank-quant/ai-trading-videos/blob/87da5d96c72a16ef7ff95513c308de13a4fb3bab/EP013_sixteen-llm-quant-benchmark/submissions/gpt-6.1-terra/strategies/DualTrend.py) | 1d | 2026-12-23 |
| el\_extrema | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/dirty%20LA/from-AIRA/rsi-momentum/el_extrema.py) | 5m | 2026-12-23 |
| el\_extrema\_rsiqui | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/dirty%20LA/from-AIRA/rsi-momentum/el_extrema_rsiqui.py) | 5m | 2026-12-23 |
| EMACrossDetAlignTP15SL20 | [Germoso/freqtrade-strategy-research](https://github.com/Germoso/freqtrade-strategy-research/blob/9456a672c2a5da9132710f69a907424d7eaa537b/strategies/EMACrossDetAlignTP15SL20.py) | 5m | 2026-12-23 |
| EMACrossDetTrendFilterTP15SL20 | [Germoso/freqtrade-strategy-research](https://github.com/Germoso/freqtrade-strategy-research/blob/9456a672c2a5da9132710f69a907424d7eaa537b/strategies/EMACrossDetTrendFilterTP15SL20.py) | 5m | 2026-12-23 |
| FDonchianStrategy | [CatConnect/janostrader](https://github.com/CatConnect/janostrader/blob/2403058ad8f9faaf12e1cab030523b7a05890920/strategies/candidates/FDonchianStrategy.py) | 1h | 2026-12-23 |
| FDualMacdStrategy | [CatConnect/janostrader](https://github.com/CatConnect/janostrader/blob/2403058ad8f9faaf12e1cab030523b7a05890920/strategies/candidates/FDualMacdStrategy.py) | 1h | 2026-12-23 |
| FTPv5 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/dirty%20LA/from-AIRA/ichimoku/FTPv5_20250630_opt_btc_bnb.py) | 5m | 2026-12-23 |
| GnF | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/moving-average/GnF.py) | 1h | 2026-12-23 |
| gpt\_scalp\_hr | [Yodolescrypto/yodostrats](https://github.com/Yodolescrypto/yodostrats/blob/9d15234fe91b130d9723b5b1ceca51f9b48d01c1/momentum/gpt_scalp_hr.py) | 1m | 2026-12-23 |
| HurstCycleV5 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/dirty%20LA/from-repo/hurst-cycle/HurstCycleV5.py) | 1h | 2026-12-23 |
| IchiVwapAdx | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/dirty%20LA/from-repo/ichimoku/IchiVwapAdx.py) | 15m | 2026-12-23 |
| KimiK3StrategyV2 | [frank-quant/ai-trading-videos](https://github.com/frank-quant/ai-trading-videos/blob/87da5d96c72a16ef7ff95513c308de13a4fb3bab/EP003_kimi-k3-strategy/strategy/KimiK3StrategyV2.py) | 30m | 2026-12-23 |
| MCMC\_Markov\_V1 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/arima-statistical/MCMC.py) | 1h | 2026-12-23 |
| mk1 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/mk1.py) | 5m | 2026-12-23 |
| mk2 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/mk2.py) | 5m | 2026-12-23 |
| mk3 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/mk3.py) | 15m | 2026-12-23 |
| mk4 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/mk4.py) | 15m | 2026-12-23 |
| momentum | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/momentum/momentum.py) | 5m | 2026-12-23 |
| momentum\_rsi | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/momentum/momentum_rsi.py) | 5m | 2026-12-23 |
| momentum\_wick | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/momentum/momentum_wick.py) | 5m | 2026-12-23 |
| MultiChannelSwingV1 | [BigGift/freqtrade-bot](https://github.com/BigGift/freqtrade-bot/blob/1966af45322404870f4060e240da592e3a773341/user_data/strategies/MultiChannelSwingV1.py) | 1m | 2026-12-23 |
| RelativeStrengthRotation | [frank-quant/ai-trading-videos](https://github.com/frank-quant/ai-trading-videos/blob/87da5d96c72a16ef7ff95513c308de13a4fb3bab/EP013_sixteen-llm-quant-benchmark/submissions/gpt-6.2-sol/strategies/RelativeStrengthRotation.py) | 1d | 2026-12-23 |
| RSI\_Futures | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/RSI_Futures__3.py) | 4h | 2026-12-23 |
| ShortStrategy | [KhalilGibrotha/freqtrade-antigravity-bot](https://github.com/KhalilGibrotha/freqtrade-antigravity-bot/blob/2409486bd2544ec3c89445f2dbe19ab11b0a89d2/freqtrade/user_data/strategies/ShortStrategy.py) | 5m | 2026-12-23 |
| StarterStrategyLS | [NicolaeRotaru/Tradingbot](https://github.com/NicolaeRotaru/Tradingbot/blob/67ee37df9a9a6f53fca21b5598b34bb5003e4d68/user_data/strategies/StarterStrategyLS.py) | 1h | 2026-12-23 |
| TASFirstCandleFalseBreakLS5m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASFirstCandleFalseBreakLS5m.py) | 5m | 2026-12-23 |
| TASOpeningRangeBreakLS5m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASOpeningRangeBreakLS5m.py) | 5m | 2026-12-23 |
| TASRsiSupertrendLS15m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASRsiSupertrendLS15m.py) | 15m | 2026-12-23 |
| TASSupertrendEma200LS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASSupertrendEma200LS1h.py) | 1h | 2026-12-23 |
| TrendFutures | [Kureshi25/cryptobot](https://github.com/Kureshi25/cryptobot/blob/c8ffbaabee9f63630e179c698c53df4916b93f8e/user_data/strategies/TrendFutures.py) | 1d | 2026-12-23 |
| VolatilityTrend | [frank-quant/ai-trading-videos](https://github.com/frank-quant/ai-trading-videos/blob/87da5d96c72a16ef7ff95513c308de13a4fb3bab/EP013_sixteen-llm-quant-benchmark/submissions/gpt-6.1-sol/strategies/VolatilityTrend.py) | 4h | 2026-12-23 |
| XSTrendCarry | [frank-quant/ai-trading-videos](https://github.com/frank-quant/ai-trading-videos/blob/87da5d96c72a16ef7ff95513c308de13a4fb3bab/EP013_sixteen-llm-quant-benchmark/submissions/claude-fable-5.2/strategies/XSTrendCarry.py) | 1h | 2026-12-23 |
| ZaratustraV11 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/ZaratustraV11.py) | 5m | 2026-12-23 |
| ZaratustraV13 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/ZaratustraV13.py) | 5m | 2026-12-23 |
| ZaratustraV17 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/ZaratustraV17.py) | 5m | 2026-12-23 |
| ZaratustraV4 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/ZaratustraV4.py) | 5m | 2026-12-23 |
| ZaratustraV8 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/ZaratustraV8.py) | 5m | 2026-12-23 |

## Flagged: uses future data (4)

The code reads prices it couldn't have known at the time, so its results can't be trusted. Never ranked.

| Strategy | Code from | Candles | Leverage | Liquidations | $1,000 became | After order costs | Trades | Worst drop | Days |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| NOTankAi\_15\_ali | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/notankai/NOTankAi_15_ali.py) | 15m | 5x | 0 | $1,857 | $1,836 | 24 | 5.4% | 1 |
| RsiquiV5 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/rsiqui/RsiquiV5.py) | 5m | 10x | 0 | $1,011 | $888 | 39 | 28.1% | 1 |
| RsiquiV2 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/rsiqui/RsiquiV2.py) | 5m | 10x | 0 | $739 | $439 | 249 | 49.6% | 1 |
| RsiquiV2\_protections | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/rsiqui/RsiquiV2_protections.py) | 5m | 10x | 0 | $739 | $439 | 249 | 49.6% | 1 |

## Parked (63)

At or below -15%, or too few trades, in its first 45-day backtest or later in its forward record. Stopped for now and tested again later.

| Strategy | Code from | Candles | Leverage | Liquidations | $1,000 became | After order costs | Trades | Worst drop | Days |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| FSupertrendStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/FSupertrendStrategy.py) | 1h | 1x | 0 | $838 | $820 | 126 | 20.2% | 43 |
| FSampleStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/FSampleStrategy.py) | 1h | 1x | 0 | $733 | $740 | 43 | 32.9% | 42 |
| TrendFollowingStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/TrendFollowingStrategy.py) | 5m | 1x | 0 | $671 | $662 | 28 | 38.2% | 42 |
| AdaptiveETH | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/AdaptiveETH.py) | 1h | 1x |  |  |  |  |  | 0 |
| AdaptiveETHv5 | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/AdaptiveETHv5.py) | 15m | 3x |  |  |  |  |  | 0 |
| AdaptiveETHv6 | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/AdaptiveETHv6.py) | 15m | 3x |  |  |  |  |  | 0 |
| AdaptiveETHv7 | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/AdaptiveETHv7.py) | 15m | 3x |  |  |  |  |  | 0 |
| AdvancedMultiIndicatorStrategy | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/.py) | 5m | 3x |  |  |  |  |  | 0 |
| ApexDualAlpha\_M15\_Institutional | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_M15_Institutional.py) | 15m | 7x |  |  |  |  |  | 0 |
| ApexDualAlpha\_Omni\_V12\_Ascend | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/ApexDualAlpha_Omni_V12_Ascend.py) | 1h | 3x |  |  |  |  |  | 0 |
| BandtasticFiboHyper\_opt312 | [0xkl/freqtrade-strategies-load](https://github.com/0xkl/freqtrade-strategies-load/blob/8c1ae59a721abf7cd693130980ba513b75e60d4b/BandtasticFiboHyper_v3/BandtasticFiboHyper_opt312.py) | 5m | 2.074x |  |  |  |  |  | 0 |
| BandtasticFiboHyper\_opt79 | [0xkl/freqtrade-strategies-load](https://github.com/0xkl/freqtrade-strategies-load/blob/8c1ae59a721abf7cd693130980ba513b75e60d4b/BandtasticFiboHyper_v3/BandtasticFiboHyper_opt79.py) | 5m | 1.357x |  |  |  |  |  | 0 |
| BandtasticFiboHyper\_opt79\_885 | [0xkl/freqtrade-strategies-load](https://github.com/0xkl/freqtrade-strategies-load/blob/8c1ae59a721abf7cd693130980ba513b75e60d4b/BandtasticFiboHyper_v3/BandtasticFiboHyper_opt79_885.py) | 5m | 3.67x |  |  |  |  |  | 0 |
| BandtasticFiboHyper\_v4\_opt319 | [0xkl/freqtrade-strategies-load](https://github.com/0xkl/freqtrade-strategies-load/blob/8c1ae59a721abf7cd693130980ba513b75e60d4b/BandtasticFiboHyper_v3/BandtasticFiboHyper_v4_opt319.py) | 5m | 2.062x |  |  |  |  |  | 0 |
| BaselineEMAADXSpot | [jcd1991/market-behavior-lab](https://github.com/jcd1991/market-behavior-lab/blob/5611c3a8eef82439963d38c2c147ccc64e2d7e14/user_data/strategies/BaselineEMAADX.py) | 1h | 1x |  |  |  |  |  | 0 |
| BearMarketShortV2 | [LoLoSenPai/freqtrade-hl-bot](https://github.com/LoLoSenPai/freqtrade-hl-bot/blob/11a5d3238922a0376470e2096cb27b52c83df4e6/user_data/strategies/BearMarketShortV2.py) | 15m | 1x |  |  |  |  |  | 0 |
| bigshort | [Yodolescrypto/yodostrats](https://github.com/Yodolescrypto/yodostrats/blob/9d15234fe91b130d9723b5b1ceca51f9b48d01c1/random_ideas/big_short.py) | 1m | 10x |  |  |  |  |  | 0 |
| BtcDonchianBreakoutV1 | [LoLoSenPai/freqtrade-hl-bot](https://github.com/LoLoSenPai/freqtrade-hl-bot/blob/11a5d3238922a0376470e2096cb27b52c83df4e6/user_data/strategies/BtcDonchianBreakoutV1.py) | 15m | 1x |  |  |  |  |  | 0 |
| Candidate03RsiMeanRecovery15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/03_rsi_mean_recovery.py) | 15m | 1x |  |  |  |  |  | 0 |
| Candidate06FastRsiExhaustion15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/06_fast_rsi_exhaustion.py) | 15m | 1x |  |  |  |  |  | 0 |
| Candidate10RangeLiquidityCross15M | [He1met/freqtrade-ai](https://github.com/He1met/freqtrade-ai/blob/70c23dcadf559e1b4a13097b9c50d29ceb557e00/research/strategy_candidates/15m/10_range_liquidity_cross.py) | 15m | 1x |  |  |  |  |  | 0 |
| ECRV2 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/ECRV2.py) | 5m | 1x |  |  |  |  |  | 0 |
| ECRV3 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/bollinger/ECRV3.py) | 5m | 1x |  |  |  |  |  | 0 |
| ECRV32 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/Alex/ECRV32.py) | 5m | 1x |  |  |  |  |  | 0 |
| el | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/cycle-oscillators/el.py) | 5m | 10x |  |  |  |  |  | 0 |
| EnsembleRegimeStrategy | [NicolaeRotaru/Tradingbot](https://github.com/NicolaeRotaru/Tradingbot/blob/67ee37df9a9a6f53fca21b5598b34bb5003e4d68/user_data/strategies/EnsembleRegimeStrategy.py) | 15m | 1x |  |  |  |  |  | 0 |
| FOBVTrendStrategy | [CatConnect/janostrader](https://github.com/CatConnect/janostrader/blob/2403058ad8f9faaf12e1cab030523b7a05890920/strategies/candidates/FOBVTrendStrategy.py) | 1h | 3x |  |  |  |  |  | 0 |
| FVGAdvancedStrategy | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/smart-money-concepts/FVGAdvancedStrategy.py) | 5m | 5x |  |  |  |  |  | 0 |
| FVGAdvancedStrategy\_V2 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/smart-money-concepts/FVGAdvancedStrategy_V2.py) | 5m | 4x |  |  |  |  |  | 0 |
| GEAR | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/cycle-oscillators/GEAR.py) | 15m | 3x |  |  |  |  |  | 0 |
| grid | [Yodolescrypto/yodostrats](https://github.com/Yodolescrypto/yodostrats/blob/9d15234fe91b130d9723b5b1ceca51f9b48d01c1/random_ideas/grid.py) | 1m | 1x |  |  |  |  |  | 0 |
| haGradient | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/dirty%20LA/from-repo/hurst-cycle/haGradient.py) | 15m | 1x |  |  |  |  |  | 0 |
| HighFreqDemo | [Kureshi25/cryptobot](https://github.com/Kureshi25/cryptobot/blob/c8ffbaabee9f63630e179c698c53df4916b93f8e/user_data/strategies/HighFreqDemo.py) | 1m | 3x |  |  |  |  |  | 0 |
| HyperliquidMomentumStrategy | [henrylin99/freqtrade-tutorials](https://github.com/henrylin99/freqtrade-tutorials/blob/63628561451d289d65da4975e38f028815b082ea/user_data/strategies/HyperliquidMomentumStrategy.py) | 15m | 1x |  |  |  |  |  | 0 |
| InnovativeReversalStrategy | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/InnovativeReversalStrategy.py) | 1h | 1x |  |  |  |  |  | 0 |
| keltner | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/channels/keltner.py) | 15m | 1x |  |  |  |  |  | 0 |
| mind | [Yodolescrypto/yodostrats](https://github.com/Yodolescrypto/yodostrats/blob/9d15234fe91b130d9723b5b1ceca51f9b48d01c1/mind_v1/mind.py) | 1d | 10x |  |  |  |  |  | 0 |
| MKV3 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/MKV3.py) | 15m | 5x |  |  |  |  |  | 0 |
| momentum\_tf\_divergence | [Yodolescrypto/yodostrats](https://github.com/Yodolescrypto/yodostrats/blob/9d15234fe91b130d9723b5b1ceca51f9b48d01c1/random_ideas/momentum_tf_divergence.py) | 1m | 20x |  |  |  |  |  | 0 |
| MoMy5 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/moving-average/MoMy5.py) | 5m | 5x |  |  |  |  |  | 0 |
| MoMy6 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/moving-average/MoMy6.py) | 5m | 3x |  |  |  |  |  | 0 |
| multi\_rsi\_degen | [Yodolescrypto/yodostrats](https://github.com/Yodolescrypto/yodostrats/blob/9d15234fe91b130d9723b5b1ceca51f9b48d01c1/momentum/multi_rsi_degen.py) | 1m | 10x |  |  |  |  |  | 0 |
| NOTankAi\_19\_2 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/Alex/NoTankAi_19_2.py) | 15m | 4.5x |  |  |  |  |  | 0 |
| POCStrategy | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/orderbook-volume/POC.py) | 15m | 8x |  |  |  |  |  | 0 |
| PrecisionDualAlpha\_Futures\_Strategy | [geovanybramanthya/AzuraAzureQuant](https://github.com/geovanybramanthya/AzuraAzureQuant/blob/e1bf89a38ad1433a75a774a60e5c5c3758aed812/user_data/strategies/PrecisionDualAlpha_Futures_Strategy.py) | 1h | 3x |  |  |  |  |  | 0 |
| QuantSOL | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/QuantSOL.py) | 5m | 3x |  |  |  |  |  | 0 |
| RSIBB\_V3 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/RSIBB_V3.py) | 15m | 1x |  |  |  |  |  | 0 |
| RSIBB\_V4 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/RSIBB_V4.py) | 15m | 3x |  |  |  |  |  | 0 |
| SlopeV2 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/uncategorized/SlopeV2.py) | 15m | 10x |  |  |  |  |  | 0 |
| SOL\_Breakout | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/SOL_Breakout.py) | 1h | 3x |  |  |  |  |  | 0 |
| SOL\_CCI\_BB | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/SOL_CCI_BB.py) | 5m | 3x |  |  |  |  |  | 0 |
| SOL\_MACD\_Divergence | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/SOL_MACD_Divergence.py) | 15m | 1x |  |  |  |  |  | 0 |
| SOL\_MFI\_VWAP | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/SOL_MFI_VWAP.py) | 15m | 3x |  |  |  |  |  | 0 |
| SOL\_QuantSOL\_15m | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/SOL_QuantSOL_15m.py) | 15m | 3x |  |  |  |  |  | 0 |
| SOL\_StochRSI | [Giuseppescaffid1/freqtrade-bot](https://github.com/Giuseppescaffid1/freqtrade-bot/blob/f3654c2cd479ef9ed7dff82134f7b9f862827522/user_data/strategies/SOL_StochRSI.py) | 15m | 3x |  |  |  |  |  | 0 |
| SolLongShortStrategy | [NicolaeRotaru/Tradingbot](https://github.com/NicolaeRotaru/Tradingbot/blob/67ee37df9a9a6f53fca21b5598b34bb5003e4d68/user_data/strategies/SolLongShortStrategy.py) | 1h | 1x |  |  |  |  |  | 0 |
| SuperTrade | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/wavetrend/SuperTrade.py) | 5m | 10x |  |  |  |  |  | 0 |
| TASFractalEmaStackLS1m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASFractalEmaStackLS1m.py) | 1m | 1x |  |  |  |  |  | 0 |
| TASGrokBreakout5m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASGrokBreakout5m.py) | 5m | 20x |  |  |  |  |  | 0 |
| TrendRegimeBtcCycleV1 | [LoLoSenPai/freqtrade-hl-bot](https://github.com/LoLoSenPai/freqtrade-hl-bot/blob/11a5d3238922a0376470e2096cb27b52c83df4e6/user_data/strategies/TrendRegimeBtcCycleV1.py) | 15m | 1x |  |  |  |  |  | 0 |
| williamr | [Yodolescrypto/yodostrats](https://github.com/Yodolescrypto/yodostrats/blob/9d15234fe91b130d9723b5b1ceca51f9b48d01c1/momentum/williamr.py) | 1m | 10x |  |  |  |  |  | 0 |
| WTX3 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/wtx3/scalpv3.py) | 5m | 10x |  |  |  |  |  | 0 |
| ZaratustraV30 | [RoboticAutomations/freqtradestrategies](https://github.com/RoboticAutomations/freqtradestrategies/blob/52c4bd40414645f079a980cf4486dc7af4061efb/AIRA%20-%20open%20code%20v2/strategies/rsi-momentum/ZaratustraV30.py) | 1m | 1x |  |  |  |  |  | 0 |

## Teaching examples (1)

Freqtrade's own examples, not meant to make money. Never ranked.

| Strategy | Code from | Candles | Leverage | Liquidations | $1,000 became | After order costs | Trades | Worst drop | Days |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| SampleStrategy |  | 5m | 1x | 0 | $682 | $694 | 172 | 35.4% | 42 |
