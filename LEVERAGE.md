# Every strategy with leverage

As of December 22, 2026. Binance USDT perpetuals with shorts, funding fees and liquidations by the exchange's own rules. Never compared with the spot strategies: leverage makes both the wins and the losses bigger.

[Back to the summary](README.md)

## On the board (30)

Has traded.

| Strategy | Code from | Candles | Leverage | Liquidations | $1,000 became | After order costs | Trades | Worst drop | Days |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| TASLevTrend4h5x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 4h | 5x | 0 | $1,588 | $1,588 | 34 | 48.2% | 42 |
| TASLevTrend4h3x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 4h | 3x | 0 | $1,407 | $1,407 | 34 | 33.9% | 42 |
| TASLevTrend4h1x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 4h | 1x | 0 | $1,146 | $1,146 | 34 | 13.8% | 42 |
| TASUtBotLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_ut_bot_ls.py) | 1h | 1x | 0 | $1,110 | $1,085 | 303 | 9.4% | 24 |
| TASSessionEthLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_session_eth_ls.py) | 1h | 1x | 0 | $1,094 | $1,094 | 13 | 11.9% | 13 |
| ConsensusShort | [ssssi/freqtrade\_strs](https://github.com/ssssi/freqtrade_strs/blob/3ed699f6773bd3db4526eb31bd6d459b95fd2bc2/binance/Archive/ConsensusShort.py) | 5m | 1x | 0 | $1,087 | $1,077 | 213 | 17.9% | 20 |
| TASRsiUpsideLS4h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_rsi_upside_ls.py) | 4h | 1x | 0 | $1,044 | $1,044 | 3 | 13.0% | 24 |
| VolatilitySystem | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/VolatilitySystem.py) | 1h | 2x | 0 | $1,043 | $1,043 | 12 | 21.5% | 42 |
| TASFundingCarry1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_funding_carry.py) | 1h | 1x | 0 | $1,023 | $1,021 | 12 | 3.1% | 24 |
| FAdxSmaStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/FAdxSmaStrategy.py) | 1h | 1x | 0 | $1,021 | $1,017 | 7 | 1.2% | 42 |
| TASNegFundingLong1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_neg_funding.py) | 1h | 1x | 0 | $991 | $986 | 42 | 14.5% | 24 |
| TASFlowFadeDynamic1m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_flow_fade.py) | 1m | 1x | 0 | $964 | $954 | 200 | 3.6% | 24 |
| TASFlowFadeRegime1m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_flow_fade.py) | 1m | 1x | 0 | $915 | $906 | 448 | 8.6% | 24 |
| TASCrossMomLS1d | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_cross_momentum_ls.py) | 1d | 1x | 0 | $881 | $881 | 14 | 14.2% | 24 |
| TASBtcEvening1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_btc_evening.py) | 1h | 1x | 0 | $877 | $874 | 24 | 13.4% | 24 |
| TASBtcEveningHighVol1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_btc_evening.py) | 1h | 1x | 0 | $877 | $874 | 24 | 13.4% | 24 |
| TASFlowFade1m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_flow_fade.py) | 1m | 1x | 0 | $874 | $857 | 627 | 12.6% | 24 |
| FSupertrendStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/FSupertrendStrategy.py) | 1h | 1x | 0 | $863 | $846 | 117 | 20.1% | 42 |
| AlmgrenChrissStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/AlmgrenChrissStrategy.py) | 15m | 1x | 0 | $791 | $771 | 126 | 27.7% | 20 |
| TWAPStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/TWAPStrategy.py) | 15m | 1x | 0 | $768 | $756 | 329 | 24.6% | 20 |
| TASLevRsiDip1h1x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 1x | 0 | $746 | $746 | 61 | 32.8% | 42 |
| FSampleStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/FSampleStrategy.py) | 1h | 1x | 0 | $733 | $740 | 43 | 32.9% | 42 |
| TrendFollowingStrategy | [freqtrade/freqtrade-strategies](https://github.com/freqtrade/freqtrade-strategies/blob/main/user_data/strategies/futures/TrendFollowingStrategy.py) | 5m | 1x | 0 | $671 | $662 | 28 | 38.2% | 42 |
| TASLevHoldBTC1x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 1x | 0 | $611 | $611 | 1 | 43.9% | 42 |
| TASLevRsiDip1h3x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 3x | 0 | $326 | $325 | 61 | 81.1% | 42 |
| TASLevHoldBTC2x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 2x | 0 | $222 | $222 | 1 | 87.7% | 42 |
| TASLevHoldBTC5x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 5x | 1 | $71 | $71 | 2 | 93.5% | 42 |
| TASLevHoldBTC10x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 10x | 1 | $70 | $70 | 2 | 94.2% | 42 |
| TASLevHoldBTC3x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 3x | 1 | $67 | $67 | 2 | 93.6% | 42 |
| TASLevRsiDip1h5x | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/baselines-futures/tas_leverage.py) | 1h | 5x | 6 | $31 | $30 | 67 | 98.3% | 42 |

## Joining now (9)

Waiting for its first daily result.

| Strategy | Code from | Candles | Joined |
|---|---|---|---|
| NOTankAi\_15\_ali | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/notankai/NOTankAi_15_ali.py) | 15m | 2026-12-22 |
| RsiquiV2 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/rsiqui/RsiquiV2.py) | 5m | 2026-12-22 |
| RsiquiV2\_protections | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/rsiqui/RsiquiV2_protections.py) | 5m | 2026-12-22 |
| RsiquiV5 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/rsiqui/RsiquiV5.py) | 5m | 2026-12-22 |
| TASEmaMacdRsiLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASEmaMacdRsiLS1h.py) | 1h | 2026-12-22 |
| TASKeltnerAdxTp4h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASKeltnerAdxTp4h.py) | 4h | 2026-12-22 |
| TASSessionBtcReversalLS1h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASSessionBtcReversalLS1h.py) | 1h | 2026-12-22 |
| TASSupertrendRegimeTp4h | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASSupertrendRegimeTp4h.py) | 4h | 2026-12-22 |
| TRIX | [djienne/YOUTUBE\_STRATEGIES\_FREQTRADE](https://github.com/djienne/YOUTUBE_STRATEGIES_FREQTRADE/blob/31ba6ef01a27d119a00b3544125d0cc73d711a13/Strategies/TRIX_LS/user_data/strategies/TRIX.py) | 1h | 2026-12-22 |

## Parked (3)

Too weak or too quiet in its first 45-day backtest to start a forward record. Tested again later.

| Strategy | Code from | Candles | Joined |
|---|---|---|---|
| ECRV32 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/Alex/ECRV32.py) | 5m | 2026-12-22 |
| NOTankAi\_19\_2 | [TheoBrigitte/freqtrade](https://github.com/TheoBrigitte/freqtrade/blob/c9def379b1036064d592c3a0518a07811f5a9a76/strategies/Alex/NoTankAi_19_2.py) | 15m | 2026-12-22 |
| TASGrokBreakout5m | [ours](https://github.com/intoApex/tas-workers/blob/main/strategy-lab/scouted-futures/TASGrokBreakout5m.py) | 5m | 2026-12-21 |

## Teaching examples (1)

Freqtrade's own examples, not meant to make money. Never ranked.

| Strategy | Code from | Candles | Leverage | Liquidations | $1,000 became | After order costs | Trades | Worst drop | Days |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| SampleStrategy |  | 5m | 1x | 0 | $682 | $694 | 172 | 35.4% | 42 |
