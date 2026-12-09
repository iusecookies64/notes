# Trimester 4 Exam Study Plan (Dec 8 – Dec 27, 2026)

All 52 weekly notes across the four Trimester 4 subjects (~36,187 substantive lines excluding `# Skeleton Index` sections) were analyzed to gauge mathematical rigor, conceptual/regulatory density, worked-example load, and cross-subject overlap.

**Exam Dates:** Saturday, December 26 & Sunday, December 27, 2026  
**Planning Horizon:** Tuesday, December 8 (~7:00 PM) through Friday, December 25 = **137.0 total study hours** (`2.5 h` tonight + `16 × 8.0 h` full days Dec 9–24 + `6.5 h` Exam Eve Dec 25), split into **108.5 h first-pass mastery** + **28.5 h closed-book active-recall revision**.

---

## 1. Subject Difficulty Ranking & Time Allocation

| Rank  | Subject                                   | Substantive Lines (Total) |  Difficulty  | First-Pass  |      Revision       | Total Allocated |   Share   | Why This Ranking                                                                                                                                                                                                                                                                                                                                                                                                                       |
| :---: | :---------------------------------------- | :-----------------------: | :----------: | :---------: | :-----------------: | :-------------: | :-------: | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1** | **Financial Risk Analytics (FRA)**        |      ~8,911 (10,472)      | **8.0 / 10** |   32.5 h    |        9.5 h        |   **42.0 h**    | **30.7%** | **Hardest overall.** Zero "light recap" weeks (even Week 13 adds RAROC, Economic Capital, Copula/Hybrid aggregation & Euler allocation), ~115+ worked numerical examples, graduate credit-risk math (Vasicek WCDR, Merton $d_1/d_2$, CreditMetrics, CreditRisk+ Gamma–Poisson, CVA/DVA, IFRS 9 ECL, Securitisation waterfalls), plus dense Basel I/II/III & RBI regulations.                                                           |
| **2** | **Deep Learning (DL)**                    |      ~9,723 (11,979)      | **7.5 / 10** |   29.5 h    | 8.0 h *(incl. W13)* |   **37.5 h**    | **27.4%** | **Steepest pure math derivations** in W4–W5 & W8–W11 (BPTT Jacobians, Attention/PE, VAE ELBO via Jensen's inequality, WGAN/Kantorovich–Rubinstein duality, DDPM/CFG, MDP/Bellman/PPO/RLHF) and 40+ architectures. Slightly below FRA because ~35% of line count is PyTorch lab code (skim for tensor shapes/bugs rather than re-coding) and Week 13 is a pure recap.                                                                   |
| **3** | **Applied Financial Analytics (AFA)**     |     ~10,606 (12,611)      | **6.5 / 10** |   27.0 h    | 6.5 h *(incl. W13)* |   **33.5 h**    | **24.5%** | Highest raw line count due to step-by-step NovaTech/Maruti financial tables & Excel walkthroughs; ~75–85 numerical examples with high sign/convention trap risk (indirect CFO, EV–Equity bridge, 3-statement circularity) and two sharp quant spikes (**W5** Monte Carlo/Decision Trees, **W6** CRR Binomial Real Options). Offset by algebraic core math, lighter W1/W3/W12, and W13 being a pure integrative Maruti Suzuki capstone. |
| **4** | **AI ML Applications In Finance (AIMLF)** |      ~6,947 (8,596)       | **5.5 / 10** |   19.5 h    |        4.5 h        |   **24.0 h**    | **17.5%** | **Easiest & shortest** (~2,000–3,600 fewer substantive lines). W1–W5 & W12–W13 are largely conceptual/regulatory/capstone-guide. Heavy overlap with FRA (**W7** Scorecards/WOE/IV/PDO/PSI $\leftrightarrow$ FRA W8) and DL (**W10–W11** Embeddings/LLMs/RAG $\leftrightarrow$ DL W5–W6, W12). Time is concentrated on its unique quant peaks: **W9** (ARIMA/GARCH), **W6**, **W8**, **W10**, and RBI/SEBI/DPDP/UPI facts.              |
|   —   | **Total**                                 |   **~36,187 (43,658)**    |      —       | **108.5 h** |     **28.5 h**      |   **137.0 h**   | **100%**  | —                                                                                                                                                                                                                                                                                                                                                                                                                                      |

### Key Strategic Sequencing Rules Built Into This Plan
1. **Exploit Overlaps in the Right Order:** Cover **FRA W8** (Retail Scorecards: WOE/IV/PDO) *before* **AIMLF W7**, and **DL W5–W6 & W12** (Transformers/LLMs/RAG/Agents) *before* **AIMLF W11**, cutting redundant study time dramatically.
2. **At Most One "Very Hard" Peak Per Day:** The 7 heaviest weeks across all courses — **FRA W4**, **AFA W6**, **AIMLF W9**, **FRA W10**, **DL W9**, **FRA W12**, and **DL W11** — are each placed on **separate days** in the morning high-focus block.
3. **100% First-Pass Done by Dec 22 Morning:** Leaving **3.5 full days (Dec 22–25)** purely for closed-book `# Skeleton Index` active recall, formula/derivation sheets, and capstone walkthroughs.

---

## 2. Day-by-Day Study Schedule (Dec 8 – Dec 27)

*Suggested daily rhythm on 8-hour days:*
- **Block 1 (3.5–4 h):** Morning deep work on the hardest quantitative/math topic
- **Block 2 (2.5–3 h):** Afternoon second subject
- **Block 3 (1.5–2 h):** Evening lighter or conceptual module

### Phase 1: Foundations & Early Quantitative Frameworks (Dec 8 – Dec 12)

| Date | Total | Study Blocks (Subject & Week $\to$ Hours $\to$ Focus) |
| :--- | :---: | :--- |
| **Tue, Dec 8** *(7 PM+)* | **2.5 h** | - **FRA W1** *(1.5 h)*: Banking model, credit products, 5 Cs, RBI IRAC/NPA/restructuring<br>- **AIMLF W1** *(1.0 h)*: Digital economy, eKYC/V-KYC, Aadhaar, UPI *(light evening kickoff)* |
| **Wed, Dec 9** | **8.0 h** | - **FRA W2** *(2.0 h)*: Basel I/II/III Stability Stack, SA vs. IRB, CAR stress tests, RBI PCA<br>- **DL W1** *(1.5 h)*: DL foundations, optimizers, losses, param counting, Roofline<br>- **DL W2** *(1.5 h)*: CNNs, output spatial arithmetic, pooling, transfer learning<br>- **AFA W1** *(1.5 h)*: 4 ratio families, DuPont, CCC, trends, peer funnel<br>- **AIMLF W2** *(1.5 h)*: Cloud (RBI localization), Big Data (Lakehouse/Spark), Blockchain/CBDC |
| **Thu, Dec 10** | **8.0 h** | - **AFA W2** *(2.5 h)*: Cash Flow Analysis — indirect WC sign rules, FCFF/FCFE, reporting anomalies *(longest AFA note)*<br>- **DL W3** *(2.5 h)*: CNN zoo (VGG/ResNet/DenseNet/EfficientNet), YOLO, IoU/mAP, U-Net<br>- **FRA W3** *(1.5 h)*: Credit Risk I — NPA staircase, provision vs. write-off tax shield, dual CAR squeeze, AE lab<br>- **AIMLF W3** *(1.5 h)*: Capital markets, $T+1/T+0$ settlement, custody, reconciliation, surveillance |
| **Fri, Dec 11** | **8.0 h** | - **FRA W4** *(4.0 h — **Very Hard Peak**)*: Hazard rates, IRB RWA + Maturity Adjustment, 2-loan CreditMetrics, Single-Factor Gaussian Copula & **Vasicek WCDR derivation**<br>- **AFA W3** *(1.5 h)*: Consolidation thresholds, annual report cleaning, dashboard rules<br>- **AIMLF W4** *(1.5 h)*: Investment Mgmt (MPT, TWR/MWR) & Insurance underwriting/claims<br>- **AIMLF W5** *(1.0 h)*: Financial data governance, DPDP, ULI, Medallion, PIT leakage |
| **Sat, Dec 12** | **8.0 h** | - **FRA W5** *(3.0 h — **Hard**)*: **Merton Black–Scholes** ($d_1, d_2, N(-d_2)$), Markov transition matrices, CDS pricing, behavioural leakage lab<br>- **DL W4** *(2.5 h — **Mod–Hard**)*: RNNs, BPTT Jacobians & spectral radius, LSTM, GRU, Bahdanau Attention<br>- **AFA W4** *(2.5 h — **Mod–Hard**)*: Capital budgeting, incremental CFs, NPV/IRR crossover rate, capital rationing |

---

### Phase 2: Core Valuation, Transformers & Credit Modeling (Dec 13 – Dec 17)

| Date | Total | Study Blocks (Subject & Week $\to$ Hours $\to$ Focus) |
| :--- | :---: | :--- |
| **Sun, Dec 13** | **8.0 h** | - **DL W5** *(3.0 h — **Hard Keystone**)*: Transformers — Q/K/V Scaled Dot-Product, Multi-Head Attention, Positional Encoding, Causal Masking<br>- **DL W6** *(2.5 h — **Mod–Hard**)*: BERT/GPT/T5, Chinchilla scaling, FlashAttention, MoE, tokenization & decoding<br>- **AFA W5** *(2.5 h — **Hard**)*: Risk Analysis — Monte Carlo inverse-CDF skewness, multi-stage Decision Tree rollback, break-even $p^*$ |
| **Mon, Dec 14** | **8.0 h** | - **AFA W6** *(3.5 h — **Very Hard Peak**)*: **Real Options Valuation** — CRR recombining binomial lattice, risk-neutral $p$, cash yield $y$, Expand/Abandon/American Deferral<br>- **DL W7** *(2.5 h — **Mod–Hard**)*: Vision Transformers (Patch Emb, $\mathcal{O}(N^2)\to\mathcal{O}(N)$ Swin, DeiT, MAE, 3 formal exercises)<br>- **AIMLF W6** *(2.0 h — **Hard**)*: Imbalanced ML, PR-AUC/KS, Bayes break-even $p^*$, SMOTE & `ImbPipeline` anti-leakage |
| **Tue, Dec 15** | **8.0 h** | - **FRA W6** *(1.5 h)*: Estimation of PD — PIT vs. TTC, Logistic/Bayesian PD, SR 11-7<br>- **FRA W7** *(2.5 h — **Hard**)*: Estimation of EAD & LGD — LEF, Downturn LGD, Basel MA, PSI & Exact Binomial backtest<br>- **FRA W8** *(2.0 h — **Mod–Hard**)*: Retail Credit Scorecards — Basel Retail $\rho$, **WOE/IV, PDO scaling**, Reject Inference parceling *(unlocks AIMLF W7)*<br>- **AFA W7** *(2.0 h)*: Valuation Fundamentals — EV Bridge, Matching Principle, ROIC, Fundamental Growth $g$ |
| **Wed, Dec 16** | **8.0 h** | - **AFA W8** *(2.5 h — **Hard**)*: **DCF Valuation** — 5-yr FCFF/FCFE, market-value WACC, Gordon Growth TV, EV-to-Equity bridge<br>- **FRA W9** *(2.0 h)*: Corporate Credit Ratings — Moody's conditional hazards, Z-Score, Risk-Based Pricing<br>- **AIMLF W7** *(1.5 h)*: Credit Risk & Scorecards *(rapid reinforcement after FRA W8; focus on loan amortization & RBI FREE-AI)*<br>- **AIMLF W8** *(2.0 h — **Hard**)*: Fraud Detection — causal velocity & graph features, 100 ms pipeline, 3-part operational cost optimization |
| **Thu, Dec 17** | **8.0 h** | - **AIMLF W9** *(3.0 h — **Very Hard Peak**)*: **Time Series & Volatility** — ADF/KPSS, ARIMA, $\text{GARCH}(1,1)$ persistence/half-life, Student-$t$ quantiles, QLIKE, vol-targeting backtest<br>- **AFA W9** *(3.0 h — **Hard**)*: Relative Valuation & DDM — 2-stage DDM, EV/Equity multiples, multi-peer CCA, Football Field<br>- **AIMLF W10** *(2.0 h — **Hard**)*: Financial NLP — finance preprocessing, embeddings, Loughran-McDonald, NER/coreference, LDA/NPMI |

---

### Phase 3: Advanced Generative Models, Credit VaR & Finishing First Pass (Dec 18 – Dec 22 AM)

| Date | Total | Study Blocks (Subject & Week $\to$ Hours $\to$ Focus) |
| :--- | :---: | :--- |
| **Fri, Dec 18** | **8.0 h** | - **FRA W10** *(3.5 h — **Very Hard Peak**)*: **Counterparty Credit Risk** — ISDA netting/NRR, **IFRS 9 ECL** (3-stage SICR), **CVA/DVA**, Basel III CVA VaR, Wrong-Way Risk<br>- **AFA W10** *(2.5 h — **Hard**)*: Linked 3-Statement Modeling — turnover CapEx, days NWC, opening-debt anti-circularity, 3-tier audit<br>- **AFA W11** *(2.0 h — **Mod–Hard**)*: Sensitivity/Tornado/2-way grids, MC DCF, **Brand Valuation (Relief from Royalty)** |
| **Sat, Dec 19** | **8.0 h** | - **FRA W11** *(3.0 h — **Hard**)*: Securitisation — SPV/true sale, CDS/TRS, Tranche Waterfalls & credit enhancement, Basel/RBI RWA relief<br>- **DL W8** *(2.5 h — **Hard**)*: Autoencoders & VAEs — Contractive AE Jacobian, Reparameterization Trick, **full ELBO derivation via Jensen's inequality**<br>- **DL W12** *(1.5 h)*: LoRA/QLoRA, RAG, Agentic RAG, AI Agents (MCP/A2A), Enterprise RAG governance *(unlocks AIMLF W11)*<br>- **AFA W12** *(1.0 h)*: Automated Valuation Workflows, Guardrails, Margin of Safety, 1-Page Memo *(AFA W1–12 complete!)* |
| **Sun, Dec 20** | **8.0 h** | - **DL W9** *(3.5 h — **Very Hard Peak**)*: **GANs** — Game Theory/Minimax/Nash, JS saturation, **WGAN (EMD, Kantorovich–Rubinstein duality, WGAN-GP)**, CycleGAN/InfoGAN/BiGAN<br>- **DL W10** *(2.5 h — **Hard**)*: Diffusion Models — Markov forward/$\bar{\alpha}_t$, DDPM $\mathcal{L}_{\text{simple}}$, Langevin sampling, LDM, CFG, ControlNet<br>- **AIMLF W11** *(1.0 h)*: GenAI/LLMs/RAG in Finance *(fast pass after DL W12; focus on Okapi BM25, Hit@k/MRR, NIST AI RMF)*<br>- **AIMLF W12** *(1.0 h)*: RegTech, AML alerted-only selection bias, Open Banking/AA, Embedded Finance |
| **Mon, Dec 21** | **8.0 h** | - **FRA W12** *(3.5 h — **Very Hard Peak**)*: **Credit VaR** — Real-World vs. Risk-Neutral, $P^n/P^{1/k}$, **CreditMetrics** (Gaussian copula/slicing), **CreditRisk+** (Gamma–Poisson Negative Binomial)<br>- **FRA W13** *(2.5 h — **Hard**)*: Risk Pricing, **RAROC**, Economic Capital, Hybrid/Copula aggregation, **Euler Incremental Allocation** *(FRA W1–13 complete!)*<br>- **AIMLF W13** *(0.5 h)*: Capstone evaluation helpers (`leakage_scan`, `bootstrap_ci`, `calibration_table`) *(AIMLF W1–13 complete!)*<br>- **AFA W13 [Revision Kickoff]** *(1.5 h)*: Maruti Suzuki Integrated Valuation Capstone walkthrough *(mock rehearsal of AFA W1–12)* |
| **Tue, Dec 22** | **8.0 h** | - **DL W11** *(3.5 h — **Very Hard Peak**)*: **Reinforcement Learning** — MDP, Bellman eqs, Q-Learning/DQN, REINFORCE, A2C, **PPO**, **3-stage RLHF** *(DL W1–12 complete!)*<br>- **DL W13 [Revision Kickoff]** *(1.0 h)*: Course Recap & Master Comparison Matrices (CNN/RNN/Transformer/ViT & AE/VAE/GAN/Diffusion)<br>- **FRA Rev 1** *(2.0 h)*: Closed-book Skeleton Index + formula drill on **FRA W1–W5** (Basel Stack, Vasicek WCDR, Merton $d_1/d_2$, Markov)<br>- **AIMLF Rev 1** *(1.5 h)*: Closed-book Skeleton Index drill on **AIMLF W1–W5 + W12** (Indian RBI/SEBI/DPDP/UPI/AA regulatory facts) |

---

### Phase 4: Closed-Book Active Recall & Numerical Drills (Dec 23 – Dec 25) + Exam Days (Dec 26 – Dec 27)

| Date | Total | Revision Blocks (Use Each File's `# Skeleton Index` Closed-Book) |
| :--- | :---: | :--- |
| **Wed, Dec 23** | **8.0 h** | - **FRA Rev 2** *(3.0 h)*: Re-solve key worked problems & Skeleton Index for **FRA W6–W10** (Downturn LGD, MA, WOE/IV/PDO, IFRS 9 ECL, CVA/WWR)<br>- **DL Rev 1** *(2.5 h)*: Closed-book derivation & architecture drill for **DL W1–W7** (CNN spatial math, BPTT Jacobians, Attention/PE, ViT $\mathcal{O}(N)$ proof, LLM decoding)<br>- **AFA Rev 1** *(2.5 h)*: High-trap numerical re-drills on **AFA W2, W4, W5, W6** (Indirect CFO signs, NPV crossover, MC inverse-CDF, Decision Trees, CRR Real Options) |
| **Thu, Dec 24** | **8.0 h** | - **DL Rev 2** *(2.5 h)*: Closed-book derivation drill on **DL W8–W12** (ELBO proof, WGAN-GP/KR duality, DDPM/CFG equations, Bellman/PPO/RLHF, LoRA param math)<br>- **FRA Rev 3** *(2.5 h)*: Re-solve worked examples & Skeleton Index for **FRA W11–W13** (Waterfall tranches, CreditMetrics vs. CreditRisk+, RAROC, Hybrid EC & Euler allocation)<br>- **AFA Rev 2** *(1.5 h)*: Numerical & sign-check drills on **AFA W7–W11** (EV Bridge, FCFF/WACC/TV, 2-Stage DDM, CCA, 3-statement links, Brand RfR)<br>- **AIMLF Rev 2** *(1.5 h)*: Quant & pipeline drill on **AIMLF W6–W10** (Bayes $p^*$, Fraud 3-part cost table, GARCH(1,1) half-life/Student-$t$/QLIKE, Loughran-McDonald/NPMI) |
| **Fri, Dec 25** *(Exam Eve)* | **6.5 h** | - **FRA Rev 4** *(2.0 h)*: Full formula sheet check + weakest Skeleton Index prompts<br>- **DL Rev 3** *(2.0 h)*: Master architecture comparison tables + weakest derivations<br>- **AIMLF Rev 3** *(1.5 h)*: Consolidated regulatory/metrics cheat-sheet + W9/W11 rapid recall<br>- **AFA Rev 3** *(1.0 h)*: Accounting sign-trap & valuation matching-rule checklist<br>*(Stop by ~7–8 PM for full sleep before Day 1 exams.)* |
| **Sat, Dec 26** | *Exam Day 1* | - Sit **Dec 26 exams**.<br>- *Afternoon/Evening (3–4 h light sprint):* Closed-book `# Skeleton Index` & formula-sheet review exclusively for the **Dec 27 exam subjects**. |
| **Sun, Dec 27** | *Exam Day 2* | - Sit **Dec 27 exams**. |

---

## 3. Execution Notes & Adjustments

- **Pacing Within Each Block:** Spend **75–80%** of each block on theory, definitions, formulas, and worked numerical examples, and **20–25%** skimming Experiential Learning (EL) labs for *exam-testable takeaways* (e.g., data leakage traps, negative $R^2$ / tree extrapolation failures, Excel `NPV()` / circularity bugs, PyTorch tensor-shape checks) rather than re-typing code.
- **Exam-Order Swap (Dec 25 & Dec 26):** Once the exact Dec 26 vs. Dec 27 subject split is known, dedicate all **6.5 h on Dec 25** strictly to the two **Dec 26** subjects, and shift the final recall of the two **Dec 27** subjects to **Dec 26 afternoon/evening**.
