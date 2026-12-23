# Comparative Literature Analytics, Popularity Audit & Recalculated Reality (`N = 155`)

> **Comprehensive empirical and structural meta-analysis of 155 curated academic papers and open-source frameworks across Quantitative Finance, Cryptocurrency / Perpetual Futures, Limit Order Book (LOB) Microstructure, Time-Series Foundation Models (TSFMs), Multi-Agent LLMs, Convex Portfolio Control, and Quantum Finance.**
>
> **Methodology & Non-Comparability Disclosure:** Every numerical Sharpe ratio, return, drawdown, citation count, GitHub star count, and fee assumption below was **extracted verbatim from archived academic PDFs** (135 full-text manuscripts + 20 open-source repositories/online working papers). Because papers evaluate different asset universes, sample periods, holding frequencies, Sharpe definitions, and fee models, **author-reported metrics are NOT directly apples-to-apples comparable** — this audit explicitly quantifies both **Hype vs. Rigor** and **Paper Claims vs. Our Real-Friction Recalculated Reality** on `2020–2026` Binance USDT-M data.

---

## Executive Summary & Key Quantitative Findings

- **Total Curated Knowledge Base:** **`155`** works (`83` Paper-Only · `53` Paper + Open-Source Repo · `19` Repo-Only; **`72`** GitHub links, **`137`** public paper links).
- **Verified Empirical Trading Claims:** **`47`** trading/portfolio backtest papers, yielding **`30`** verified proposed-model Sharpe claims (**`27`** standard annualized + **`3`** non-standard/daily/trajectory), **`40`** percentage return claims, and **`25`** maximum drawdown (`MDD`) claims.
- **The Fee Illusion Across Academic Literature:** Among the **`59`** trading and hedging studies in the catalog, **`29` (`49%`)** assume **zero or unspecified transaction costs**, **`6` (`10%`)** assume low/optimistic fees (`<5 bps`), and only **`24` (`41%`)** enforce realistic/explicit fees (`>=5 bps` or explicit impact/spread modeling). Net-of-fee annualized Sharpe ratios (`n = 13`) cluster around a median of **`1.22`** (max `3.39`), while zero/unspecified-fee headlines reach **`8.21`**.
- **Hype vs. Rigor (Stars & Citations vs. Claims):** GitHub Stars show **no monotonic edge in claimed Sharpe (`Spearman ρ = +0.129`)** and are **negatively correlated with realistic fee disclosure (`ρ = -0.229`)** — high-star repos (`>=1k Stars`) enforce realistic fees only **`29%`** of the time vs **`49%`** for pure zero-star academic papers. Conversely, academic citations strongly correlate with **larger, more honest drawdowns (*The Realism Law*: `Pearson r = +0.862`, `Spearman ρ = +0.471`)** (`High-Citation >=500` median MDD = **`31.6%`** vs **`8.1%–9.5%`** in starred repos).
- **The Execution Inversion (Paper Claim vs. Recalculated VIP0 Reality):** Across **`9`** paired paradigms directly adapted and recalculated on real `2020–2026` Binance USDT-M perpetual data under `BINANCE_VIP0_REALISTIC` fees and zero look-ahead ([`crypto-mesoscale-alpha`](https://github.com/heardahe/crypto-mesoscale-alpha)), **paper-claimed Sharpe correlates negatively with real-friction recalculated Sharpe (`Spearman ρ = -0.586`, mean Sharpe gap `-1.25`)**. High-headline zero-fee / high-turnover paradigms collapsed, whereas modest cost-aware convex control and online Jump Model papers (`SR 0.54–1.09`) generalized best (`MesoSig-MPC SR 1.68`, `XS-CarryMom-MN SR 1.08`, `OrthoCrypto-50/50 SR 1.96`, `MDD 15.8%`).

---

## 1. Popularity (Stars & Citations) vs. Claimed Performance & Fee Rigor

Does community hype (GitHub Stars) or academic prestige (Citations) predict higher reported Sharpe ratios, lower drawdowns, or stricter transaction-cost modeling? Our statistical audit across all 155 works uncovers three structural laws:

![Four-panel Hype vs Rigor audit: GitHub Stars vs Claimed Sharpe, Academic Citations vs Claimed Sharpe, Citations vs Reported MDD Realism Law (r=+0.86), and Fee Rigor across 6 Popularity Cohorts](figures/06_popularity_vs_claims_and_rigor.png)

### 1.1 Statistical Correlation Matrix (`Popularity × Claimed Metrics × Fee Rigor`)

| Metric Pair | Sample (`n`) | Spearman `ρ` | Pearson `r` | Empirical Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| **`log10(GitHub Stars)` vs. Claimed Annualized Sharpe** *(Stars > 0)* | `13` | `+0.129` | `+0.502` | No monotonic edge (`ρ = +0.13`); Pearson `+0.50` is driven by viral zero-fee outlier `TradingAgents` (`122k Stars`, `SR 8.21`). |
| **`log10(Citations)` vs. Claimed Annualized Sharpe** *(Cit. > 0)* | `13` | `+0.030` | `-0.226` | Zero positive correlation — heavily cited classics (`Gârleanu-Pedersen 0.54`, `Gu-Kelly-Xiu 1.35`) report conservative Sharpes. |
| **`log10(Citations)` vs. Claimed Maximum Drawdown (`MDD %`)** | `9` | **`+0.471`** | **`+0.862`** | **The Realism Law (`p = 0.003`):** Peer-reviewed landmark studies test multi-decade regimes and report honest `20%–52%` MDDs. |
| **`log10(GitHub Stars + 1)` vs. Realistic Fee Disclosure** *(Trading)* | `59` | **`-0.229`** | `-0.216` | **Hype-Friction Inversion:** Higher-starred repos are *less* likely to include realistic explicit trading fees (`>= 5 bps`). |
| **Claimed `MDD %` vs. Claimed Annualized Sharpe** | `21` | **`-0.518`** | `-0.373` | Short/calm evaluation windows simultaneously inflate reported Sharpe and artificially compress reported drawdowns (`p = 0.016`). |

### 1.2 Popularity Cohort Comparison (Fee Rigor, Median Claimed Sharpe & MDD)

| Popularity Cohort | Trading Studies (`n`) | Realistic Fee Rate (`>= 5 bps`) | Median Claimed Sharpe | Median Claimed MDD |
| :--- | :---: | :---: | :---: | :---: |
| **High-Star Repos (>= 1,000 Stars)** | `7` | **`28.6%`** | `1.74` | `9.5%` |
| **Mid-Star Repos (1–999 Stars)** | `15` | **`26.7%`** | `1.53` | `8.1%` |
| **Zero-Star Pure Academic Papers** | `37` | **`48.6%`** | `1.56` | `10.1%` |
| **High-Citation (>= 500 Cit.)** | `7` | **`42.9%`** | `1.35` | `31.6%` |
| **Mid-Citation (50–499 Cit.)** | `18` | **`44.4%`** | `2.65` | `10.8%` |
| **Recent / Frontier (<50 / Unlisted)** | `34` | **`38.2%`** | `1.65` | `9.7%` |

---

## 2. Paper Claims vs. Real-Friction Recalculated Reality (`2020–2026` Binance USDT-M)

To test how literature mechanisms behave outside stylized equity/zero-fee benchmarks, we adapted and recalculated **`11` core paradigms** from this catalog on real `2020–2026` Binance USDT-M perpetual data under bit-exact Point-in-Time causality (`prefix diff = 0.0`), `BINANCE_VIP0_REALISTIC` fees, `1m` liquidation physics, and `S=16` Purged CSCV (`PBO`). Across `9` paired Sharpe benchmarks, **claimed Sharpe vs. recalculated VIP0 Sharpe shows `Spearman ρ = -0.586` (mean Sharpe haircut `-1.25`)**.

![Three-panel Claimed vs Recalculated Reality audit: Dumbbell Sharpe gap plot showing Spearman rho = -0.59, Claimed vs Recalculated VIP0 CAGR bar chart, and Claimed vs Recalculated MDD bar chart](figures/07_claimed_vs_recalculated_reality.png)

| Paradigm & Catalog Reference | Popularity (`Stars` / `Cit.`) | Paper Claimed (`SR` / `Ret` / `MDD`) | Recalculated VIP0 Reality (`Model` · `Window`) | Recalc. `SR` / `CAGR` / `MDD` | Sharpe Gap | Verdict |
| :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| **Perp Funding Carry — Fast 1h Naive (He et al. / BIS)** | `0★` / `100c` | SR `3.27` · `12.55% Ann.` · MDD `2.6%` *(Realistic / Explicit Fees)* | `XS_B3_FUND_CARRY_1X (14-Coin 1h Fast Carry)` (5.57Y (2021-04 to 2026-10)) | **`-1.35`** / `-27.9%` / `87.3%` | **`-4.62`** | **Falsified (Turnover Collapse)** |
| **Perp Carry + Mom — Smoothed 4h Swing (XS-CarryMom-MN)** | `0★` / `100c` | SR `3.27` · `12.55% Ann.` · MDD `2.6%` *(Realistic / Explicit Fees)* | `XS-CarryMom-MN (14-Coin Beta-Neutral 4h Swing, 1x)` (5.57Y (2021-04 to 2026-10)) | **`+1.08`** / `+17.2%` / `20.6%` | **`-2.19`** | **Confirmed (Realistic Haircut)** |
| **Deep Momentum / Mom. Transformer / CPD Turning Points** | `645★` / `400c` | SR `2.62` · `31.5% Ann. (Wood'22)` · MDD `9.9%` *(Gross Headline (0 bps))* | `LMM Phase 3 Turning-Point Trader (AUROC 0.84, 30m DriftHold)` (2.00Y (2024-11 to 2026-10)) | **`+0.39`** / `+1.6%` / `4.9%` | **`-2.23`** | **Falsified (Win-Rate & Cost Paradox)** |
| **Financial TSFM & iTransformer Dual-Core (Kronos / iTrans.)** | `47,610★` / `800c` | SR `1.65` · `+20.84% AER` *(Realistic / Explicit Fees)* | `QuantBTC-PiT v3 (12h Dual-Core GBDT + Kronos-iTrans-MPO, Centered)` (2.00Y (2024-11 to 2026-10)) | **`-0.81`** / `-9.0%` / `20.3%` | **`-2.46`** | **Falsified (Uncentered Bull Beta)** |
| **Tabular Cross-Sectional GBDT / ML (Gu-Kelly-Xiu / LightGBM)** | `18,966★` / `4,000c` | SR `1.35` · `27.1% Ann. VW` · MDD `51.8%` *(Zero / Unspecified Fees)* | `XS_SW_LGBM_BNEUT_1X (14-Coin Walk-Forward LightGBM)` (5.57Y (2021-04 to 2026-10)) | **`-0.04`** / `-0.7%` / `22.1%` | **`-1.39`** | **Falsified (Overfits Small Crypto Panel)** |
| **Sub-Hourly L2 OFI / Microstructure (Cont'14 / Bieganowski'26)** | `0★` / `1,500c` | No SR · `125% ARC Blended (293% Maker / 13% Taker)` · MDD `29.0%` *(Realistic / Explicit Fees)* | `QuantBTC-3Clock-HC (1m+5m+30s L2, H3 1x) & 10m Scalper` (2.00Y (2024-11 to 2026-10)) | **`+0.92`** / `+10.5%` / `11.0%` | — | **Confirmed (Severe Maker-to-Live Haircut)** |
| **Minute-Level Crypto Scalping / HFT (MacroHFT / EarnHFT)** | `139★` / `0c` | SR `0.61` · `+3.03% (115d BTC)` · MDD `5.4%` *(Low / Optimistic Fees (<5 bps))* | `QuantBTC 10m Adaptive Scalper (M10_ADAPTIVE_2H_12H_VIP)` (2.00Y (2024-11 to 2026-10)) | **`+0.54`** / `+2.0%` / `3.4%` | **`-0.07`** | **Confirmed (Sub-Hourly Cost Wall)** |
| **Hourly BTC ML + Cost Execution Filter (Bysik & Ślepaczuk'26)** | `0★` / `0c` | SR `1.09` · `65.4% Ann. LO` · MDD `67.4%` *(Realistic / Explicit Fees)* | `M7_UNIFIED_GBDT__E1_BYSIK_4H (Cost-Threshold Filter, 1x)` (2.00Y (2024-11 to 2026-10)) | **`+0.86`** / `+19.1%` / `29.7%` | **`-0.23`** | **Confirmed / Replicated** |
| **Online Statistical Jump Model Regime Filter (Shu & Mulvey'24)** | `0★` / `0c` | SR `0.68` · `11.2% Ann.` · MDD `26.6%` *(Realistic / Explicit Fees)* | `MesoSig-MPC-BearGuard (CausalJumpModel λ=5 + Asymmetric Bear Guard)` (5.57Y (2021-04 to 2026-10)) | **`+1.47`** / `+43.9%` / `26.7%` | **`+0.79`** | **Confirmed / Outperformed** |
| **Convex Multi-Period MPC & Path Signatures (Gârleanu'13 / Boyd'17 / Futter'23)** | `0★` / `1,600c` | SR `0.54` · `N/A (Excess SR Focus)` *(Realistic / Explicit Fees)* | `MesoSig-MPC (Zero-Drift Path Signature + 3-Period Convex Boyd MPC)` (5.57Y (2021-04 to 2026-10)) | **`+1.68`** / `+60.8%` / `25.3%` | **`+1.14`** | **Confirmed / Outperformed** |
| **Orthogonal Breadth + CSCV/DSR Governance (Grinold / Bailey-LdP)** | `0★` / `1,500c` | No SR · `Audit Standard` *(Realistic / Explicit Fees)* | `OrthoCrypto-50/50 (50% MesoSig-MPC + 50% 14-Coin XS-CarryMom-MN, 1x)` (5.57Y (2021-04 to 2026-10)) | **`+1.96`** / `+39.4%` / `15.8%` | — | **Confirmed (Breadth & Orthogonality)** |

### Key Mechanisms Behind the Claimed-to-Recalculated Gap

1. **Perp Funding Carry — Fast 1h Naive (He et al. / BIS) (`Falsified (Turnover Collapse)`):** Rebalancing cross-sectional perpetual funding on a fast 1h clock earned +146.9% gross+carry but burned 315.6% in VIP0 fees (2.76x/day turnover), turning net Sharpe deeply negative (-1.35).
2. **Perp Carry + Mom — Smoothed 4h Swing (XS-CarryMom-MN) (`Confirmed (Realistic Haircut)`):** Smoothing carry over 72h/168h on a 4h clock with convex L1 turnover control slashed fees from 315.6% to 25.7%, recovering SR 1.08 (+23.2% net funding carry, 2Y PBO 24.7%), though far below the 3.27 arbitrage headline.
3. **Deep Momentum / Mom. Transformer / CPD Turning Points (`Falsified (Win-Rate & Cost Paradox)`):** Despite 0.84 turning-point AUROC and 64% trade win rate, breakout tails and realistic fees compressed net Sharpe to 0.39 (Hostile -1.01%), mirroring Momentum Transformer's collapse at 2–3 bps.
4. **Financial TSFM & iTransformer Dual-Core (Kronos / iTrans.) (`Falsified (Uncentered Bull Beta)`):** Pre-audit v3 Dual-Core returned +0.27% (SR +0.07) over 2Y VIP0; once uncentered post-2023 bull-market drift in L2/ETF features was centered, 2Y VIP0 fell to -17.26% (SR -0.81).
5. **Tabular Cross-Sectional GBDT / ML (Gu-Kelly-Xiu / LightGBM) (`Falsified (Overfits Small Crypto Panel)`):** Non-linear tree splits that thrive on 30,000 US stocks overfit a 14-coin crypto panel (-3.82%, SR -0.04), whereas zero-ML structural factors (XS-CarryMom-MN) delivered +143.1% (SR 1.08).
6. **Sub-Hourly L2 OFI / Microstructure (Cont'14 / Bieganowski'26) (`Confirmed (Severe Maker-to-Live Haircut)`):** L2 OFI + 1m/5m flow produced +10.5% CAGR (SR 0.92, MDD 11.0%) over 2Y VIP—less than 1/10th of optimistic maker-fill claims—and dropped -10.3% in the blind Nov-Dec 2026 crash.
7. **Minute-Level Crypto Scalping / HFT (MacroHFT / EarnHFT) (`Confirmed (Sub-Hourly Cost Wall)`):** Confirms the sqrt(dt) vs fixed VIP0 fee wall: 1m–10m BTC directional models plateau around SR 0.54–0.61 (+2% CAGR) and turn negative (-0.43% CAGR) under hostile taker execution.
8. **Hourly BTC ML + Cost Execution Filter (Bysik & Ślepaczuk'26) (`Confirmed / Replicated`):** Exact mechanism replicated on Binance 1m replay: naive fixed 4h execution lost -32.9% (SR -0.45), whereas adding Bysik's cost-threshold filter turned it to +41.8% (SR 0.86 VIP / 1.38 Retail) with half the MDD.
9. **Online Statistical Jump Model Regime Filter (Shu & Mulvey'24) (`Confirmed / Outperformed`):** Forward-only online Statistical Jump Model regime gating preserved capital across both the -64% 2022 bear (+0.4%) and -48.6% 2026 bear (+42.3%), holding MDD to 26.7% with SR 1.47.
10. **Convex Multi-Period MPC & Path Signatures (Gârleanu'13 / Boyd'17 / Futter'23) (`Confirmed / Outperformed`):** Replacing naive fixed-horizon trading (SR -0.45) with a 3-period convex Boyd MPC L1 no-trade band on zero-drift path signatures unlocked SR 1.68 (+60.8% CAGR) that survives +1h delay (SR 1.30).
11. **Orthogonal Breadth + CSCV/DSR Governance (Grinold / Bailey-LdP) (`Confirmed (Breadth & Orthogonality)`):** S=16 Purged CSCV exposed single-asset 2Y PBO of 86.4%, while adding 14-coin cross-sectional breadth cut 2Y PBO to 24.7% and lifted orthogonal portfolio Sharpe to 1.96 with MDD cut to 15.8%.

---

## 3. Full Corpus Visual Analytics Suite (`N = 155`)

### 3.1 Author-Reported Performance Landscape & Fee Transparency Audit
![Comparative empirical audit of 27 annualized author-reported Sharpe ratios color-coded by fee transparency, friction audit distribution, and claimed return vs maximum drawdown scatter plot](figures/05_claimed_performance_landscape.png)

### 3.2 Weighted Concept & Methodology Cloud
![Document-frequency weighted technical concept cloud across 155 quantitative finance and crypto AI research papers](figures/01_keytext_wordcloud.png)

### 3.3 Primary Model Families & Multi-Label Algorithm Frequency
![Distribution of 11 primary architectural model families and 17 multi-label granular algorithm tags across 155 curated works](figures/02_model_families_and_algorithms.png)

### 3.4 Reputation Tiers & Top 18 Open-Source GitHub Leaders
![Four reputation tiers stacked by source modality alongside the top 18 most-starred open-source quant and crypto repositories on a log scale](figures/03_reputation_tiers_and_github_leaders.png)

### 3.5 Temporal Paradigm Shift (`2007–2026`) & Model Family × Target Market Matrix
![Temporal evolution of quantitative AI paradigms from 2007 to 2026 and concentration heatmap of 11 model families across 4 target markets](figures/04_temporal_evolution_and_market_heatmap.png)

---

## 4. The Gross-to-Net Friction Collapse Audit (Within-Paper Evidence)

Papers that report performance *both* before and after transaction costs provide direct within-paper proof of why zero-fee Sharpe ratios fail to translate into live execution:

| Study (Year) | Asset Universe & Clock | Gross / 0 bps Sharpe | Net After-Cost Sharpe | Cost Assumption Tested | Empirical Lesson |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Fundamentals of Perpetual Futures** (He et al., 2024) | BTC/ETH/BNB/DOGE/ADA Spot–Perp Arbitrage | `11.65` (BTC) | **`3.27`** (BTC High Fee + Spread) | 4 Binance fee tiers + effective spread | Spread and exchange fees absorb >70% of naive perpetual basis Sharpe, though net carry remains strong. |
| **Deep Momentum Networks** (Lim et al., 2019) | 88 Continuous Futures (Daily) | `2.91` (`0 bps`) | **`0.91`** (`10 bps`) | `0 bps` vs `10 bps` turnover regularization | Turnover-penalized LSTM loses ~69% of gross Sharpe at `10 bps` realistic futures friction. |
| **Momentum Transformer** (Wood et al., 2021) | 50 Futures Contracts (Daily, 2015–2020) | `2.00` (`0 bps`, `2.62` full 1995–2020) | **`1.22`** (`1 bps`) · **`0.44`** (`2 bps`) · **`-0.35`** (`3 bps`) | Sensitivity sweep `0–3 bps` | High-turnover neural trend-reversal models turn negative at just `3 bps` without an explicit no-trade band. |
| **ML-Based Bitcoin Trading Under TC** (Bysik & Ślepaczuk, 2026) | BTC/USDT (`1h`, 27-fold walk-forward) | Positive gross sign | **`1.09`** (Filtered LO) vs Negative (Naive Sign) | `10 bps` proportional cost per trade | Naive hourly direction signals fail at `10 bps`; an execution threshold filter is mandatory to convert IC into net profit. |
| **Dynamic Trading with Predictable Returns** (Gârleanu & Pedersen, JoF 2013) | 15 Commodity Futures (Daily) | `0.63` (`0 bps`) | **`0.54`** (Low TC) · **`0.45`** (2x High TC) | Quadratic market impact matrix | Optimal partial trading toward an aim portfolio preserves >85% of gross Sharpe; zero-TC policies collapse to `-18` SR. |
| **Explainable Crypto Microstructure** (Bieganowski & Ślepaczuk, 2026) | Binance BTC Perpetual (`3s` L2 CatBoost) | `293%` ARC (Maker `0` fee) | **`13%`** ARC (Taker) · `125%` (50/50) | Maker vs Taker fee tiers | Assumed `100%` passive maker fills inflate annualized returns by >20x compared to aggressive taker execution. |
| *Companion Engine: **`MesoSig-MPC` / `OrthoCrypto-50/50`*** ([`crypto-mesoscale-alpha`](https://github.com/heardahe/crypto-mesoscale-alpha)) | BTC + 14 Binance Perps (`1h/4h`, `5.57Y`) | — | **`1.68`** (`MesoSig`) · **`1.08`** (`XS 14-Coin`) · **`1.96`** (`50/50`) | `BINANCE_VIP0_REALISTIC` + `100% Taker` & `+1h/+4h` delay | Convex Boyd MPC `L1` no-trade band keeps turnover low (`0.37` trades/day) so alpha survives real VIP0 costs and delays. |

---

## 5. Head-to-Head Author-Reported Trading Benchmarks

### 5.1 Bitcoin & Cryptocurrency Empirical Trading Studies

| Study (Year) | Popularity (`Stars` / `Cit.`) | Assets & Frequency | Test Window | Claimed Sharpe *(Scale)* | Claimed Return | Claimed MDD | Fee Regime & Detail | Links |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Bayesian Regression and Bitcoin (Devavrat Shah & Kang Zhang — MIT, 2014)** | `0★` / `550c` | Bitcoin (BTC/CNY on OkCoin order book) (`Tick / L2 LOB`) | 2014-05-06 to 2014-06-24 (50 d | `4.10` *(Per-Trade Non-Standard (Eq. 10, 50d))* | `+89.00%` *(Cumulative)* | — | **Zero / Unspecified Fees** — Explicitly assumes frictionless trading with zero exchange transa | [Paper](https://arxiv.org/abs/1410.1231) |
| **Fundamentals of Perpetual Futures (He, Manela, Ross & von Wachter, 2024)** | `0★` / `100c` | 5 Binance crypto perpetual/spot pairs: B (`1h`) | 2020-01-08 to 2024-03-11 (BTC/ | `3.27` *(Annualized)* | `+12.55%` *(Annualized (ARR/CAGR))* | `2.63%` | **Realistic / Explicit Fees** — Tests four Binance spot/futures fee tiers (up to 6.75 bps spot /  | [Paper](https://arxiv.org/abs/2212.06888) |
| **Quantum and Classical Machine Learning in Decentralized Finance: Multi-Asset Backtesting of AMMs (2025)** | `0★` / `0c` | BTCUSDC, ETHUSDC, USDCUSDT (`Daily`) | Jan 1, 2024 - Jan 1, 2025 (las | `1.76` *(Annualized)* | `+13.99%` *(Cumulative)* | `10.10%` | **Zero / Unspecified Fees** — Backtesting equations evaluate portfolio total return and Sharpe  | [Paper](https://arxiv.org/abs/2510.15903) |
| **Forecasting Bitcoin Volatility Spikes from Whale Transactions and CryptoQuant Data Using Synthesizer Transformer (2022)** | `29★` / `0c` | Bitcoin (BTC) with CryptoQuant on-chain/ (`Daily`) | Nov 12, 2020 - Sep 21, 2021 (3 | `1.56` *(Annualized)* | `+9.60%` *(Cumulative)* | `2.64%` | **Realistic / Explicit Fees** — 0.1% (10 bps) trading cost per transaction in Backtrader | [Paper](https://arxiv.org/abs/2211.08281) · [GitHub](https://github.com/dorienh/bitcoin_synthesizer) |
| **LLM-Powered Multi-Agent System for Autonomous Crypto Portfolio Management (cryptoMAS)** (2026) | `8★` / `0c` | Top 15 L1 native cryptocurrencies by mar (`Weekly`) | Jan 2025 - Dec 2025 (52 ISO we | `1.50` *(Annualized)* | `+133.52%` *(Cumulative)* | `39.33%` | **Realistic / Explicit Fees** — 0.1% (10 bps) transaction cost per trade side on executed orders; | [Paper](https://arxiv.org/abs/2501.00826) · [GitHub](https://github.com/lyc0603/multi-agent) |
| **EarnHFT: Efficient Hierarchical Reinforcement Learning for High Frequency Trading (AAAI 2024)** | `150★` / `0c` | 4 Binance cryptocurrency pairs: BTC/USDT (`Tick / L2 LOB`) | Last 9 days of each ~45-day da | `1.22` *(Annualized)* | `+0.72%` *(Cumulative)* | `3.07%` | **Low / Optimistic Fees (<5 bps)** — Level-by-level LOB spread slippage plus Binance commission fee of | [Paper](https://arxiv.org/abs/2309.12891) · [GitHub](https://github.com/TradeMaster-NTU/EarnHFT) |
| **FinAgent: A Multimodal Foundation Agent for Financial Trading (KDD 2024)** | `78★` / `120c` | ETHUSD (cryptocurrency) and 5 US stocks  (`Daily`) | 2023-06-01 to 2024-01-01 (trai | `1.18` *(Annualized)* | `+43.08%` *(Annualized (ARR/CAGR))* | `12.72%` | **Zero / Unspecified Fees** — Mentions commission fee consideration in reward design (p.3) and  | [Paper](https://arxiv.org/abs/2402.18485) · [GitHub](https://github.com/DVampire/FinAgent) |
| **Machine Learning-Based Bitcoin Trading Under Transaction Costs: Evidence From Walk-Forward Forecasting (Bysik & Ślepaczuk, 2026)** | `0★` / `0c` | BTC/USDT USD-margined perpetual futures  (`1h`) | 2019-04-01 to 2025-12-31 (27 q | `1.09` *(Annualized)* | `+65.40%` *(Annualized (ARR/CAGR))* | `67.42%` | **Realistic / Explicit Fees** — Explicit 10 bps (0.1%) proportional cost per unit turnover (plus  | [Paper](https://arxiv.org/abs/2606.00060) |
| **MacroHFT: Memory Augmented Context-aware Reinforcement Learning On High Frequency Trading (KDD 2024)** | `139★` / `0c` | BTC/USDT, ETH/USDT, DOT/USDT, LTC/USDT ( (`1m`) | 2023-06-22 to 2023-10-15 (BTC) | `0.61` *(Annualized)* | `+3.03%` *(Cumulative)* | `5.41%` | **Low / Optimistic Fees (<5 bps)** — Explicit 0.02% (2 bps) Binance commission fee rate applied across | [Paper](https://arxiv.org/abs/2406.14537) · [GitHub](https://github.com/ZONG0004/MacroHFT) |
| **CryptoTrade: A Reflective LLM-based Agent to Guide Zero-shot Cryptocurrency Trading (EMNLP 2024)** | `166★` / `0c` | BTC, ETH, SOL (spot USD prices with on-c (`Daily`) | 2023-04-12 to 2023-06-16 (Bear | `0.23` *(Daily Non-Annualized)* | `+26.35%` *(Cumulative)* | — | **Zero / Unspecified Fees** — Section 2.3 states a proportional transaction fee is charged per  | [Paper](https://arxiv.org/abs/2407.09546) · [GitHub](https://github.com/Xtra-Computing/CryptoTrade) |
| **CryptoRLPM: A Scalable Reinforcement Learning System Using On-Chain Data for Cryptocurrency Portfolio Management (2023)** | `0★` / `0c` | BTC, STORJ, BLZ, LINK (3 multi-crypto po (`6h`) | Mar 2022 - Sep 2022 | — | `+79.87%` *(Cumulative)* | — | **Zero / Unspecified Fees** — Backtest performance reported without explicit transaction fees o | [Paper](https://arxiv.org/abs/2307.01599) |
| **Kronos: A Foundation Model for the Language of Financial Markets (2025)** | `47,610★` / `0c` | Global Equities (45 exchanges), Crypto ( (`Multi-Frequency (1m to Weekly; Daily for Backtest)`) | 2024-07 to 2025-06 (Investment | — | `+20.84%` *(Excess / Relative)* | — | **Realistic / Explicit Fees** — 0.15% (15 bps) transaction cost per trade (Qlib top-k/drop-n) | [Paper](https://arxiv.org/abs/2508.02739) · [GitHub](https://github.com/shiyu-coder/Kronos) |
| **Explainable Patterns in Cryptocurrency Microstructure (Bieganowski & Ślepaczuk, 2026)** | `0★` / `0c` | BTC, LTC, ETC, ENJ, ROSE (Binance Future (`1s`) | Jan 1, 2022 - Oct 12, 2025 (wa | — | `+13.00%` *(Annualized (ARR/CAGR))* | `29.00%` | **Realistic / Explicit Fees** — Taker backtest crosses best bid/ask with pessimistic inventory ma | [Paper](https://arxiv.org/abs/2602.00776) |
| **Leveraging Time Series Categorization and Temporal Fusion Transformers to Improve Cryptocurrency Price Forecasting (2024)** | `0★` / `0c` | LTC-USDT tested (13 Binance crypto pairs (`Multi-Frequency`) | Aug 22, 2023 - Sep 5, 2023 (2  | — | `+4.08%` *(Cumulative)* | — | **Zero / Unspecified Fees** — Paper explicitly sets exchange trading fee to 0 in the 2-week 100 | [Paper](https://arxiv.org/abs/2412.14529) |
| **AI-Trader: Benchmarking Autonomous Agents in Real-Time Financial Markets (2025)** | `23,230★` / `0c` | Cryptocurrencies (CD5 Index), US Equitie (`Multi-Frequency (Hourly US; Daily Crypto & A-Shares)`) | 2025-11-01 to 2025-11-14 (Cryp | — | `-12.18%` *(Cumulative)* | `14.02%` | **Zero / Unspecified Fees** — Transaction fees and slippage not specified in live benchmark | [Paper](https://arxiv.org/abs/2512.10971) · [GitHub](https://github.com/HKUDS/AI-Trader) |
| ***Companion Reference: `OrthoCrypto-50/50` (1x)*** | Open-Source Engine | BTC + 14 Binance USDT-M Perps (`1h/4h`) | `2021-04 to 2026-12` (`5.57Y`) | **`1.96`** *(Annualized Net)* | **`+540.2%`** *(CAGR `+39.4%`)* | **`15.8%`** | **Realistic / Explicit Fees** — `BINANCE_VIP0_REALISTIC` + 8h funding | [GitHub](https://github.com/heardahe/crypto-mesoscale-alpha) |

### 5.2 Multi-Asset, Equities & Futures Empirical Trading / Alpha Studies

| Study (Year) | Popularity (`Stars` / `Cit.`) | Assets & Frequency | Test Window | Claimed Sharpe *(Scale)* | Claimed Return | Claimed MDD | Fee Regime & Detail | Links |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **Dynamic Portfolio Optimization with Real Datasets Using Quantum Processors and Tensor Networks (Mugel et al., 2022)** | `0★` / `250c` | 52 real institutional assets (government (`Daily`) | 8-year daily dataset across XS | `15.83` *(Multi-Period Trajectory (Eq. 8))* | `+39.70%` *(Cumulative)* | — | **Realistic / Explicit Fees** — Includes quadratic transaction cost penalty lambda=1 (motivated b | [Paper](https://arxiv.org/abs/2007.00017) |
| **TradingAgents: Multi-Agents LLM Financial Trading Framework (2024)** | `121,978★` / `0c` | US Equities (AAPL, GOOGL, AMZN; dataset  (`Daily`) | 2024-01-01 to 2024-03-29 | `8.21` *(Annualized)* | `+26.62%` *(Cumulative)* | `0.91%` | **Zero / Unspecified Fees** — Transaction costs and slippage not specified in backtest | [Paper](https://arxiv.org/abs/2412.20138) · [GitHub](https://github.com/TauricResearch/TradingAgents) |
| **Alpha-GPT: Human-AI Interactive Alpha Mining for Quantitative Investment (2023)** | `0★` / `120c` | Chinese and US equities (JoinQuant HFT c (`Multi-Frequency`) | 2024 WorldQuant IQC Stage 2 (t | `5.47` *(Annualized)* | `+14.00%` *(Cumulative)* | `2.36%` | **Zero / Unspecified Fees** — Evaluated via external competition platforms (JoinQuant and World | [Paper](https://arxiv.org/abs/2308.00016) |
| **AutoAlpha: An Efficient Hierarchical Evolutionary Algorithm for Mining Alpha Factors (2020)** | `29★` / `180c` | Chinese A-shares (CSI 800 / zz800 and CS (`Daily`) | 2017-09-01 to 2019-07-31 (Trai | `3.39` *(Annualized)* | `+90.00%` *(Annualized (ARR/CAGR))* | — | **Realistic / Explicit Fees** — Explicit 0.3% (30 bps) transaction cost per rebalance deducted in | [Paper](https://arxiv.org/abs/2002.08245) · [GitHub](https://github.com/szy1900/autoAlpha) |
| **FinCon: A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement (NeurIPS 2024)** | `72★` / `0c` | 8 US stocks including crypto-proxy equit (`Daily`) | 2022-10-05 to 2023-06-10 (plus | `3.27` *(Annualized)* | `+113.84%` *(Cumulative)* | `16.16%` | **Zero / Unspecified Fees** — Cumulative returns computed from daily log/simple price returns w | [Paper](https://arxiv.org/abs/2407.06567) · [GitHub](https://github.com/The-FinAI/FinCon) |
| **Deep Momentum Networks: Enhancing Time Series Momentum Strategies Using Deep Neural Networks (2019)** | `0★` / `400c` | 88 continuous futures contracts (Commodi (`Daily`) | 1995-2015 (expanding 5-yr OOS  | `2.91` *(Annualized)* | `+45.10%` *(Annualized (ARR/CAGR))* | `20.90%` | **Realistic / Explicit Fees** — Headline Exhibits 2-3 report 0 bps gross performance; Section VI  | [Paper](https://arxiv.org/abs/1904.04912) |
| **FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design (2023)** | `972★` / `150c` | 5 US stocks including crypto-proxy equit (`Daily`) | 2022-10-06 to 2023-04-10 (trai | `2.68` *(Annualized)* | `+61.78%` *(Cumulative)* | `10.80%` | **Zero / Unspecified Fees** — Cumulative return calculated as sum of daily log returns multipli | [Paper](https://arxiv.org/abs/2311.13743) · [GitHub](https://github.com/pipiku915/FinMem-LLM-StockTrading) |
| **Trading with the Momentum Transformer: An Intelligent and Interpretable Architecture (Oxford-Man, 2021)** | `645★` / `180c` | 50 continuous futures contracts (25 Comm (`Daily`) | 1995-2020 (5-yr expanding OOS  | `2.62` *(Annualized)* | `+3.70%` *(Annualized (ARR/CAGR))* | `1.29%` | **Low / Optimistic Fees (<5 bps)** — Headline Exhibits 3-4 report 0 bps gross returns; Section 6 / Exh | [Paper](https://arxiv.org/abs/2112.08534) · [GitHub](https://github.com/kieranjwood/trading-momentum-transformer) |
| **Pretrained LLM Adapted with LoRA as a Decision Transformer for Offline RL in Quantitative Trading (2024)** | `0★` / `0c` | Dow Jones Industrial Average (DJIA) cons (`Daily`) | Jul 1, 2020 - Oct 29, 2021 (~3 | `2.22` *(Annualized)* | `+47.98%` *(Cumulative)* | `9.47%` | **Zero / Unspecified Fees** — Evaluated in the FinRL DJIA trading environment; explicit transac | [Paper](https://arxiv.org/abs/2411.17900) |
| **Slow Momentum with Fast Reversion: A Trading Strategy Using Deep Learning and Changepoint Detection (Wood, Roberts & Zohren, JFDS 2022)** | `0★` / `0c` | 50 continuous futures contracts (Commodi (`Daily`) | 1995-2020 (expanding 5-yr OOS  | `2.16` *(Annualized)* | `+31.52%` *(Annualized (ARR/CAGR))* | `9.88%` | **Low / Optimistic Fees (<5 bps)** — Headline Exhibits 3-4 assume 0 bps; Appendix C / Exhibit 8 tests  | [Paper](https://arxiv.org/abs/2105.13727) |
| **R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization (2025)** | `15,333★` / `0c` | Chinese A-Shares (CSI 300, CSI 500) & US (`Daily`) | 2017-01-01 to 2020-08-01 (CSI  | `1.74` *(Annualized)* | `+14.21%` *(Annualized (ARR/CAGR))* | `7.42%` | **Realistic / Explicit Fees** — 0.05% buy, 0.15% sell, min 5 CNY (CSI 300/500); 0.10% per trade ( | [Paper](https://arxiv.org/abs/2505.15155) · [GitHub](https://github.com/microsoft/RD-Agent) |
| **FinRL: A Deep Reinforcement Learning Library for Automated Trading in Quantitative Finance (2020)** | `17,044★` / `500c` | US Equities & ETFs (SPY, QQQ, GOOGL, AMZ (`Daily`) | 2019-01-01 to 2020-09-23 | `1.38` *(Annualized)* | `+21.40%` *(Annualized (ARR/CAGR))* | `11.52%` | **Zero / Unspecified Fees** — Environment supports 10-20 bps per-share fees and bid-ask spread; | [Paper](https://arxiv.org/abs/2011.09607) · [GitHub](https://github.com/AI4Finance-Foundation/FinRL) |
| **Empirical Asset Pricing via Machine Learning (Gu, Kelly & Xiu, RFS 2020)** | `0★` / `4,000c` | US Equities (CRSP NYSE/AMEX/NASDAQ, ~30, (`Monthly`) | 1987 to 2016 (30-year out-of-s | `1.35` *(Annualized)* | `+27.10%` *(Annualized (ARR/CAGR))* | `51.78%` | **Zero / Unspecified Fees** — Gross returns before transaction costs; monthly turnover 114.17%- | [Paper](https://academic.oup.com/rfs/article/33/5/2223/5758276) |
| **TRA: Learning Multiple Stock Trading Patterns with Temporal Routing Adaptor and Optimal Transport (KDD 2021)** | `0★` / `150c` | CSI 800 China A-share equities (800 larg (`Daily`) | Sep 21, 2018 - Jun 30, 2020 | `1.13` *(Annualized)* | `+16.10%` *(Annualized (ARR/CAGR))* | `23.10%` | **Zero / Unspecified Fees** — Daily top-minus-bottom decile long-short portfolio return defined | [Paper](https://arxiv.org/abs/2106.12950) |
| **Integrating Prediction in Mean-Variance Portfolio Optimization (Butler & Kwon, QF 2023)** | `0★` / `0c` | 24 global commodity futures (Commodity S (`Daily`) | Jan 1, 2000 - Dec 31, 2020 | `0.76` *(Annualized)* | `+10.26%` *(Annualized (ARR/CAGR))* | — | **Zero / Unspecified Fees** — Explicitly evaluated in excess of the risk-free rate and gross of | [Paper](https://arxiv.org/abs/2102.09287) |
| **StockFormer: Learning Hybrid Trading Machines with Predictive Coding (IJCAI 2023)** | `358★` / `60c` | 27 cryptocurrencies; CSI-300 (88 stocks) (`Daily`) | Crypto: 258 test days (within  | `0.75` *(Annualized)* | `+24.00%` *(Cumulative)* | — | **Zero / Unspecified Fees** — Paper states transaction costs are included in buying and selling | [Paper](https://www.ijcai.org/proceedings/2023/0530) · [GitHub](https://github.com/gsyyysg/StockFormer) |
| **Downside Risk Reduction Using Regime-Switching Signals: A Statistical Jump Model Approach (Shu, Yu & Mulvey, 2024)** | `0★` / `0c` | S&P 500, DAX, Nikkei 225 equity indices (`Daily`) | 1990-2023 (rolling out-of-samp | `0.68` *(Annualized)* | `+11.20%` *(Annualized (ARR/CAGR))* | `26.60%` | **Realistic / Explicit Fees** — Explicitly includes 10 bps one-way transaction cost and a 1-day e | [Paper](https://arxiv.org/abs/2402.05272) |
| **Dynamic Trading with Predictable Returns and Transaction Costs (Gârleanu & Pedersen, JoF 2013)** | `0★` / `1,600c` | 15 liquid commodity futures (LME metals, (`Daily`) | 1996-01-01 to 2009-01-23 | `0.54` *(Annualized)* | — | — | **Realistic / Explicit Fees** — Quadratic market-impact/transaction cost matrix Lambda = lambda * | [Paper](https://onlinelibrary.wiley.com/doi/10.1111/jofi.12080) |
| **MASTER: Market-Guided Stock Transformer for Stock Price Forecasting (AAAI 2024)** | `555★` / `0c` | China A-shares: CSI 300 and CSI 800 cons (`Daily`) | Q3 2020 to Q4 2022 (train Q1 2 | — | `+27.00%` *(Excess / Relative)* | — | **Zero / Unspecified Fees** — Daily top-30 portfolio simulation in Qlib with no explicit transa | [Paper](https://arxiv.org/abs/2312.15235) · [GitHub](https://github.com/SJTU-DMTai/MASTER) |
| **AlphaForge: A Framework to Mine and Dynamically Combine Formulaic Alpha Factors (AAAI 2025)** | `0★` / `0c` | CSI 300 and CSI 500 China A-share equiti (`Daily`) | Jan 1, 2018 - Dec 31, 2022 (5- | — | `+21.68%` *(Excess / Relative)* | — | **Zero / Unspecified Fees** — Qlib simulation holds top-50 equal-weighted stocks with a daily m | [Paper](https://arxiv.org/abs/2406.18394) |
| **Dynamic Mode Decomposition for Financial Trading Strategies (Mann & Kutz, 2016)** | `0★` / `200c` | US sector equity baskets (Home Construct (`Daily`) | Not specified (10-year and 8-y | — | `+21.48%` *(Annualized (ARR/CAGR))* | — | **Low / Optimistic Fees (<5 bps)** — Assumes $1M initial capital with fixed $8 commission per position | [Paper](https://arxiv.org/abs/1508.04487) |
| **FactorGCL: A Hypergraph-Based Factor Model with Temporal Residual Contrastive Learning (AAAI 2025)** | `0★` / `0c` | 5,028 China A-share stocks (investment s (`Daily`) | Jan 1, 2020 - Jun 30, 2023 | — | `+16.90%` *(Excess / Relative)* | — | **Realistic / Explicit Fees** — 0.3% (30 bps) transaction cost applied in TopK=30 (Δt=10) investm | [Paper](https://arxiv.org/abs/2502.05218) |
| **Quantum-Enhanced Forecasting for Deep Reinforcement Learning in Algorithmic Trading (2025)** | `0★` / `0c` | USD/TWD foreign exchange rate (benchmark (`Daily`) | 2020 - Apr 30, 2025 (final 20% | — | `+11.87%` *(Cumulative)* | `0.92%` | **Zero / Unspecified Fees** — Paper explicitly states no transaction cost modeling is included  | [Paper](https://arxiv.org/abs/2509.09176) |
| **Navigating the Alpha Jungle: An LLM-Powered MCTS Framework for Formulaic Factor Mining (2025)** | `0★` / `0c` | CSI 300, CSI 1000 (China A-shares), and  (`Daily`) | Jan 1, 2021 - Nov 30, 2024 | — | `+11.07%` *(Excess / Relative)* | — | **Realistic / Explicit Fees** — 0.15% (15 bps) conservative transaction cost per trade in Qlib to | [Paper](https://arxiv.org/abs/2505.11122) |
| **AlphaAgent: LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay (KDD 2025)** | `0★` / `0c` | CSI 500 (China A-shares) and S&P 500 (U. (`Daily`) | Jan 1, 2021 - Dec 31, 2024 | — | `+11.00%` *(Excess / Relative)* | `9.36%` | **Realistic / Explicit Fees** — CSI 500: 5 bps (0.0005) buy and 15 bps (0.0015) sell; S&P 500: 5  | [Paper](https://arxiv.org/abs/2502.16789) |
| **The Cross-Sectional Stock Return Predictions via Quantum Neural Network and Tensor Network (2023)** | `0★` / `0c` | TOPIX500 Japanese equities (`Monthly`) | Jun 2011 - May 2021 (rolling 1 | — | `+3.71%` *(Excess / Relative)* | — | **Zero / Unspecified Fees** — Monthly top-quintile equal-weighted long-only portfolios evaluate | [Paper](https://arxiv.org/abs/2304.12501) |

### 5.3 Landmark Forecasting, LOB Microstructure & Volatility Surface Benchmarks

| Study (Year) | Model Family | Primary Benchmark & Frequency | Author-Reported Headline Metric(s) | Links |
| :--- | :--- | :--- | :--- | :--- |
| **Kronos: A Foundation Model for the Language of Financial Markets (2025)** | Transformers & Time-Series Foundation Models (TSFM) | Global Equities (45 exchanges), Crypto (Binanc (`Multi-Frequency (1m to Weekly; Daily for Backtest)`) | IR 1.6491 avg (1.4177 CSI 300, 1.8805 CSI 800); Price RankIC +93% vs TSFM (0.0267 avg; Crypto IC 0.0247 small); Return IC 0.0702 / Rank | [Paper](https://arxiv.org/abs/2508.02739) · [GitHub](https://github.com/shiyu-coder/Kronos) |
| **TimesFM: A Decoder-Only Foundation Model for Time-Series Forecasting (ICML 2024)** | Transformers & Time-Series Foundation Models (TSFM) | Multi-Domain Time Series (Monash 18 datasets i (`Multi-Frequency (Minutes to Yearly)`) | Monash zero-shot GM scaled MAE 0.6846 (best overall; Bitcoin MAE 1.3e18 vs ARIMA 3.62e18); Darts GM scaled MAE 0.5767; ETT 10% fine-tun | [Paper](https://arxiv.org/abs/2310.10688) · [GitHub](https://github.com/google-research/timesfm) |
| **Chronos: Learning the Language of Time Series (Amazon Science, 2024)** | Transformers & Time-Series Foundation Models (TSFM) | Multi-Domain Time Series (42 datasets: 15 in-d (`Multi-Frequency (5m to Yearly)`) | Benchmark I (15 datasets): Agg. Rel. WQL 0.564 (Chronos-T5-Large); Benchmark II (27 zero-shot datasets): Agg. Rel. WQL 0.645 (Avg Rank  | [Paper](https://arxiv.org/abs/2403.07815) · [GitHub](https://github.com/amazon-science/chronos-forecasting) |
| **MOIRAI / uni2ts: Unified Training of Universal Time Series Forecasting Transformers (ICML 2024)** | Transformers & Time-Series Foundation Models (TSFM) | Cross-domain time series benchmarks (LOTSA 27B (`Multi-Frequency`) | Zero-shot probabilistic CRPS: 0.050 Electricity, 0.406 Solar, 0.036 Turkey Power (MOIRAI_Large); 0.041 Weather (MOIRAI_Base); Long-sequ | [Paper](https://arxiv.org/abs/2402.02592) · [GitHub](https://github.com/SalesforceAIResearch/uni2ts) |
| **PatchTST: A Time Series is Worth 64 Words — Long-Term Forecasting with Transformers (ICLR 2023)** | Transformers & Time-Series Foundation Models (TSFM) | Multi-Domain Long-Term Time Series (Weather, T (`Multi-Frequency (10m, 15m, Hourly, Weekly)`) | PatchTST/64 Weather MSE 0.149/0.194/0.245/0.314 (MAE 0.198-0.334); Electricity MSE 0.129-0.197; Traffic MSE 0.360-0.432; ETTh1 MSE 0.37 | [Paper](https://arxiv.org/abs/2211.14730) · [GitHub](https://github.com/yuqinie98/PatchTST) |
| **iTransformer: Inverted Transformers Are Effective for Time Series Forecasting (ICLR 2024 Spotlight)** | Transformers & Time-Series Foundation Models (TSFM) | Multi-Domain Time Series (Exchange Rate FX, EC (`Multi-Frequency (1m, 5m, 10m, 15m, Hourly, Daily)`) | Exchange avg MSE 0.360 / MAE 0.403; ECL avg MSE 0.178 / MAE 0.270; Weather avg MSE 0.258 / MAE 0.278; Traffic avg MSE 0.428 / MAE 0.282 | [Paper](https://arxiv.org/abs/2310.06625) · [GitHub](https://github.com/thuml/iTransformer) |
| **TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis (ICLR 2023)** | Transformers & Time-Series Foundation Models (TSFM) | Multi-Domain Time Series (Exchange Rate FX, ET (`Multi-Frequency (15m to Yearly; Daily for Exchange)`) | Exchange MSE 0.416 / MAE 0.443; M4 short-term SMAPE 11.829 / MASE 1.585 / OWA 0.851; UEA classification avg Acc 73.6%; Anomaly detectio | [Paper](https://arxiv.org/abs/2210.02186) · [GitHub](https://github.com/thuml/Time-Series-Library) |
| **TimeMixer++: A General Time Series Pattern Machine for Universal Predictive Analysis (ICLR 2025)** | Transformers & Time-Series Foundation Models (TSFM) | 30 time-series benchmarks including Exchange ( (`Multi-Frequency`) | Exchange long-term forecasting avg MSE 0.357 / MAE 0.391 (horizons 96-720); Electricity MSE 0.165 / MAE 0.253; M4 univariate avg SMAPE  | [Paper](https://arxiv.org/abs/2410.16032) · [GitHub](https://github.com/kwuking/TimeMixer) |
| **Temporal Fusion Transformers (TFT) for Interpretable Multi-Horizon Forecasting & PyTorch Forecasting** (2021) | Transformers & Time-Series Foundation Models (TSFM) | 31 Stock Indices Daily Realized Volatility (OM (`Daily (Volatility, Retail) & Hourly (Electricity, Traffic)`) | Volatility q-Risk: P50 0.039 (+7% to +28% better than baselines), P90 0.020; Electricity P50 0.055 / P90 0.027; Traffic P50 0.095 / P90 | [Paper](https://arxiv.org/abs/1912.09363) · [GitHub](https://github.com/sktime/pytorch-forecasting) |
| **DeepLOB: Deep Convolutional Neural Networks for Limit Order Books (IEEE TSP)** (2019) | LOB Microstructure & High-Frequency Deep Learning | Nordic Equities LOB (FI-2010) & UK Equities LO (`Tick / L2 LOB (10 levels; avg 0.192s interval on LSE)`) | FI-2010 (Setup 2, k=10): Acc 84.47%, F1 83.40%; LSE 3-mo test (k=20): Acc 70.17%, F1 70.15% (5 trained stocks) & Acc 68.62%, F1 68.48%  | [Paper](https://arxiv.org/abs/1808.03668) · [GitHub](https://github.com/zcakhaa/DeepLOB-Deep-Convolutional-Neural-Networks-for-Limit-Order-Books) |
| **TLOB: A Novel Transformer Model with Dual Attention for Price Trend Prediction with Limit Order Book Data (2025)** | LOB Microstructure & High-Frequency Deep Learning | Bitcoin perpetuals (BTCUSDT.P), NASDAQ equitie (`Tick / L2 LOB`) | BTC F1-score (%): 74.7 (h=10), 61.74 (h=20), 48.54 (h=50), 41.49 (h=100) beating DeepLOB/BiNCTABL across all horizons; FI-2010 F1 (%):  | [Paper](https://arxiv.org/abs/2502.15757) · [GitHub](https://github.com/LeonardoBerti00/TLOB) |
| **Predicting the Price of Bitcoin Using Machine Learning (McNally, Roche & Caton, IEEE 2018)** | GBDT | Bitcoin (BTC/USD CoinDesk Bitcoin Price Index  (`Daily`) | Directional classification accuracy and RMSE (Table 1): LSTM 52.78% acc, 6.87% RMSE (validation error 8.07%); RNN 50.25% acc, 5.45% RMS | [Paper](https://ieeexplore.ieee.org/document/8374483) |
| **Deep Hedging: Hedging Derivatives Under Market Frictions Using Deep RL (Bühler et al. & pfhedge)** (2019) | Implied Volatility Surfaces (IVS) | Synthetic European call options, call spreads, (`Daily`) | Recurrent deep hedge vs simpler non-recurrent under 1% proportional transaction costs (99%-CVaR): mean loss 0.0018 vs 0.0022, indiffere | [Paper](https://arxiv.org/abs/1802.03042) · [GitHub](https://github.com/pfnet-research/pfhedge) |
| **Deep Learning Volatility: Fast Calibration of Rough & Stochastic Volatility Surfaces (Horvath, Muguruza & Tomas)** (2021) | Implied Volatility Surfaces (IVS) | S&P 500 (SPX) implied volatility smiles and sy (`Daily`) | Full volatility surface pricing in 30.9 us (gradient 113 us) vs MC 300,000-500,000 us (9,000-16,000x speedup); rBergomi avg relative er | [Paper](https://arxiv.org/abs/1901.09647) · [GitHub](https://github.com/amuguruza/NN-StochVol-Calibrations) |
| **Deep Smoothing of the Implied Volatility Surface (NeurIPS 2020)** | Implied Volatility Surfaces (IVS) | S&P 500 index options (OptionMetrics) and synt (`Daily`) | S&P 500 SSVI-prior (λ=10) interpolation test median RMSE: 0.5% (Jan-Apr 2018) / 3.3% (Sep-Dec 2008), median MAPE: 0.8% / 2.4%; extrapol | [Paper](https://arxiv.org/abs/1906.05065) |
| **Quantum Reservoir Computing for Realized Volatility Forecasting (Physical Review Research, 2025)** | Quantum Finance | S&P 500 index realized volatility with macroec (`Monthly`) | 1-step ahead (S=1) QR2 achieves lowest MSE (0.103, MCS p=1.0000) and QLIKE (1.4004, MCS p=1.0000) vs. HAR (0.1476/2.0431), AR3 (0.1178/ | [Paper](https://arxiv.org/abs/2505.13933) |
| **Data-Efficient Realized Volatility Forecasting with Vision Transformers on Implied Volatility Surfaces (2025)** | Implied Volatility Surfaces (IVS) | US optionable equities (CRSP + OptionMetrics I (`Daily`) | 30-day forward realized volatility OOS R² on 2022: ViT_1.7M (10-year train 2012-2021) achieves R² = 0.41 (0.38 without seasonality); 4- | [Paper](https://arxiv.org/abs/2511.03046) |
| **Quantum Deep Hedging (Cherrat, Kerenidis et al. — JPMorgan Chase & QC Ware, 2023)** | Quantum Finance | Simulated GBM short European call option (S0=K (`Daily`) | 30d utility (Table 1): quantum LSTM Butterfly -2.879 (no cost) / -4.787 (with cost, 217 params) vs classical -2.845 / -4.743 (569 param | [Paper](https://arxiv.org/abs/2303.16585) |

---

## 6. Corpus Taxonomy & Structural Breakdown (`N = 155`)

| Dimension | Category | Count | Share |
| :--- | :--- | :---: | :---: |
| **Evaluation Scope** | Trading / Portfolio Backtest | `47` | `30.3%` |
|  | Theoretical / Mathematical / Methodology | `35` | `22.6%` |
|  | Forecasting / Predictive Signal | `30` | `19.4%` |
|  | Infrastructure / Software / Survey | `28` | `18.1%` |
|  | Derivatives Pricing / Hedging / Risk | `15` | `9.7%` |
| **Target Market** | Multi-Asset (Crypto + Equities + Futures) | `57` | `36.8%` |
|  | Equities & General Financial / RL | `55` | `35.5%` |
|  | Bitcoin & Crypto-Focused | `31` | `20.0%` |
|  | Options & Volatility Derivatives | `12` | `7.7%` |
| **Data Modality** | OHLCV / Multivariate Time Series | `95` | `61.3%` |
|  | L2/L3 Limit Order Book (LOB) | `20` | `12.9%` |
|  | Cross-Sectional Alpha Factors & Tabular Data | `16` | `10.3%` |
|  | Multimodal (Text / News / Tabular + Price) | `12` | `7.7%` |
|  | On-Chain + Market / News (Crypto Multimodal) | `6` | `3.9%` |
|  | Implied Volatility Surface (IVS) & Options | `6` | `3.9%` |

### Top 15 Weighted Technical Concepts (Keytexts Across `N = 155`)

| Rank | Technical Concept | Document Frequency (`N = 155`) | Total Mentions | Composite Weight |
| :-: | :--- | :---: | :---: | :---: |
| 1 | **Bitcoin & Crypto Markets** | `73` (`47.1%`) | `234` | `126.08` |
| 2 | **Volatility & Regime Shifts** | `66` (`42.6%`) | `163` | `112.08` |
| 3 | **Time-Series Forecasting** | `48` (`31.0%`) | `141` | `86.17` |
| 4 | **Deep RL (PPO / SAC / DQN)** | `48` (`31.0%`) | `128` | `85.16` |
| 5 | **Portfolio & Risk Control** | `45` (`29.0%`) | `100` | `78.75` |
| 6 | **Limit Order Book (LOB)** | `34` (`21.9%`) | `114` | `65.12` |
| 7 | **Backtesting & Live Execution** | `36` (`23.2%`) | `77` | `64.39` |
| 8 | **Transformers & Attention** | `32` (`20.6%`) | `118` | `62.75` |
| 9 | **Stochastic SDE / Bayesian / GAN** | `33` (`21.3%`) | `85` | `61.15` |
| 10 | **Sharpe & Risk-Adjusted Alpha** | `30` (`19.4%`) | `38` | `51.60` |
| 11 | **Quantum Finance & QML/QRL** | `20` (`12.9%`) | `161` | `49.84` |
| 12 | **Alpha Factor Mining** | `23` (`14.8%`) | `102` | `49.23` |
| 13 | **Funding Rate & Crypto Carry** | `23` (`14.8%`) | `92` | `48.31` |
| 14 | **Financial News & Sentiment** | `25` (`16.1%`) | `48` | `46.22` |
| 15 | **Multi-Agent & FinLLM** | `21` (`13.5%`) | `81` | `44.55` |

---

## 7. Reproducibility & Machine-Readable Exports

- **Full Catalog:** [`data/catalog.csv`](../data/catalog.csv) · [`data/catalog.json`](../data/catalog.json)
- **Verified Author-Reported Benchmark Claims (`155` rows, with Citations & Stars):** [`data/claimed_benchmarks.csv`](../data/claimed_benchmarks.csv) · [`data/claimed_benchmarks.json`](../data/claimed_benchmarks.json)
- **Paper Claims vs. Recalculated VIP0 Reality (`11` paradigms):** [`data/claimed_vs_recalculated.csv`](../data/claimed_vs_recalculated.csv) · [`data/claimed_vs_recalculated.json`](../data/claimed_vs_recalculated.json)
- **Aggregated Summary & Correlation Statistics:** [`data/analytics_summary.json`](../data/analytics_summary.json)
- **Interactive Zero-Backend Explorer:** [`docs/index.html`](index.html)
- **Regenerate All 7 Figures & Explorer:**
  ```bash
  python scripts/validate_and_summarize.py --check
  python scripts/build_analytics.py
  ```
