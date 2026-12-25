> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When a company asks a bank for a huge multi-crore loan, how does the bank grade its safety (combining numbers and human judgement), price the loan fairly, spot early danger signs, and decide whether fancy machine learning models are worth using?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 9 - Credit Risk Modelling - Corporate Credit Rating Models.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million; **USD** = US Dollars.)*

# The Big Picture: Grading One Big Company Instead of Millions of Retail Borrowers

In retail banking (Week 8), a bank lends small amounts to millions of people using automated scorecards—if a few fail to pay, the law of averages absorbs the hit. **Corporate lending** (lending huge sums to businesses) is completely different: a single loan can be hundreds or thousands of crores, every company has a unique business model, and there is no simple consumer credit report. One bad corporate failure can wipe out the bank's **equity capital** (the owners' safety cushion) and threaten its **solvency** (ability to pay back all depositors and lenders).

```mermaid
flowchart LR
    A["9.1 Rating Scale & PD Calibration"] --> B["9.2 Two-Pillar Rating (Numbers + Judgement)"]
    B --> C["9.3 Loan Pricing, EWS & Economic Capital"]
    C --> D["9.4 ML Governance (Accuracy vs Explainability)"]
```

Week 9 walks through the full corporate rating engine: why banks build **internal rating systems** and turn letter grades into exact default odds (`9.1`) → how analysts combine **financial ratios** with **management, governance, and deal terms** (`9.2`) → how ratings drive **loan interest rates, early warning alerts, and safety capital** (`9.3`) → and why **simple transparent models often beat black-box ML** in corporate credit governance (`9.4`).

---

# 9.1 Purpose of Internal Rating Systems & Turning Grades into Odds

## What a Credit Rating Actually Measures

A **credit rating** is a standard letter grade (like $\text{AAA}$, $\text{AA}$, $\text{BBB}$) estimating **PD** (**Probability of Default** — the chance a borrower fails to pay scheduled interest or **principal** [the original amount borrowed] on time). Two rules prevent classic beginner mistakes:

1. **Debt vs. Equity Payoffs:** Buying **equity** (company shares) gives unlimited upside if the firm booms. Making a **debt** loan caps your best outcome at getting your principal + interest back, while your worst outcome is losing everything. So credit ratings do *not* reward exciting growth—a boring, steady utility company easily out-rates a flashy startup!
2. **Instrument-Specific & Repayment Waterfall:** A rating applies to a *specific loan or bond*, not just the company as a whole. One firm can have different ratings across its **capital structure** (stack of debt and equity funding) because bankruptcy follows a strict **repayment waterfall** based on **seniority** (who gets paid first by law) and **collateral** (pledged assets the lender can seize):
   - **Senior secured loans** (top priority + pledged assets) $\to$ highest rating.
   - **Unsecured bonds** (middle priority, no pledged asset) $\to$ middle rating.
   - **Subordinated debt** (bottom of debt stack, just above owners' equity) $\to$ lowest debt rating; takes losses first!
   - *Waterfall example:* A failing firm owes ₹60 cr senior secured, ₹40 cr unsecured, and ₹30 cr subordinated debt, and asset sales raise ₹75 cr. Senior secured gets **₹60 cr ($0\%$ loss)**, unsecured shares the remaining **₹15 cr ($62.5\%$ loss)**, and subordinated gets **₹0 ($100\%$ loss)** from the exact same default!

## External Agencies vs. Why Banks Still Build Internal Ratings

Without shared ratings, **information asymmetry** (company insiders know far more than outside lenders) forces every lender to audit the borrower from scratch: $\text{Total Cost} = (\text{One Audit Cost}) \times (\text{Number of Lenders})$, pushing up **funding spreads** (extra interest charged over a safe benchmark rate). External agencies—started by **John Moody in 1909** for US railroad bonds, now led globally by **S&P, Moody's, Fitch**, and **CRISIL** in India—cut this duplication to one shared check.

Yet banks still build **internal rating systems** for three reasons:
1. **Coverage Gap:** Agencies rate only ~10,000 large public bond issuers globally, leaving **over 300 million SMEs** (Small and Medium Enterprises) and private firms (>99% of borrowers) unrated.
2. **Relationship Banking Data:** By holding a firm's **operating accounts** (everyday business checking accounts), banks see live cash inflows/outflows (*note: in bank accounts, a **credit** is cash coming in and a **debit** is cash going out—different from "credit" meaning a loan!*), deposit balances, and **accounts receivable ledgers** (lists of unpaid customer bills).
3. **Basel II Capital Efficiency (Standardised vs. IRB):** Regulators require equity capital as a percentage of **RWA** (**Risk-Weighted Assets** — each loan multiplied by a risk weight). Under the **Standardised Approach** (used in India), external grades use fixed weights (e.g., $\text{AAA}=20\%$, $\text{AA}=30\%$, $\text{A}=50\%$, $\text{BBB}=100\%$). Under **IRB** (**Internal Ratings-Based**), approved banks use internal estimates of **PD**, **LGD** (**Loss Given Default** — share lost after recoveries, $1 - R$), **EAD** (**Exposure at Default** — balance at risk), and **$M$** (**Maturity** — remaining loan length):
   - **Foundation IRB (F-IRB):** Bank models $\text{PD}$ only; regulator sets $\text{LGD}, \text{EAD}, M$.
   - **Advanced IRB (A-IRB):** Bank models all four ($\text{PD}, \text{LGD}, \text{EAD}, M$).

> [!note] Deliberate Stability: Through-the-Cycle (TTC) vs. Point-in-Time (PIT)
> - **TTC (Through-the-Cycle):** Agencies look across a **3–5 year business cycle**, ignoring mild temporary dips. Why? Pension funds and insurers follow strict **investment mandates** (rules banning non-investment-grade bonds). Downgrading healthy firms from $\text{BBB}$ to $\text{BB}$ during every short dip would trigger panic forced selling!
> - **PIT (Point-in-Time):** Market prices and **credit spreads** (extra yield over safe government bonds) react *instantly* to today's news.
> - **How banks combine them:** Stable **TTC** internal grades anchor loan approvals and regulatory capital; fast **PIT** market signals and account alerts drive daily monitoring and **mark-to-market** (daily market-price revaluation) desk risk.

## The Rating Engine Workflow (MedTech Example)

An internal rating engine blends **quantitative numbers** (from the **balance sheet** [assets/liabilities snapshot], **income statement** [sales minus expenses], and **restated cash flow statement** [actual cash in/out]) with **qualitative judgement** (moving the grade up or down by **notches** — single steps like $\text{BBB} \to \text{BBB}-$).

- *MedTech Corp Example (4 Steps):* (1) Ratios (`Debt/EBITDA = 2.0x`, `ROA = 8%`, `Current Ratio = 1.5x`) set baseline = **$\text{BBB}$**. (2) Cash check: **FCF** (Free Cash Flow — cash left after working capital and long-term equipment spending) is USD 8M vs. USD 2M interest $\implies \text{FCF Interest Coverage} = 4.0\times$ (confirms $\text{BBB}$). (3) Qualitative check: strong cloud platform and leaders, *but* top 3 clients = $40\%$ of revenue (**customer concentration risk**) $\implies$ **$-1$ notch**. (4) Final grade **$\text{BBB}-$**, calibrated to **$1$-year $\text{PD} = 0.75\%$**, logged in an **audit trail** (permanent record for committees and regulators). *(Modern workflows add **NLP** [Natural Language Processing] to parse filings/news and automated **backtesting** to check predicted vs. actual defaults.)*

## Standardised Grades, Calibration & Multi-Year Hazard Rates

Regulators like **SEBI** (India's market regulator) mandate a standard **8-grade scale** (with $+$ and $-$ notches from $\text{AA}$ to $\text{C}$):
- **Investment Grade (safer):** $\text{AAA}$ ($\approx 0.00\%$–$0.01\%$ 1-yr PD), $\text{AA}$, $\text{A}$ ($\approx 0.06\%$), $\text{BBB}$ ($\approx 0.17\%$–$0.50\%$).
- **Speculative Grade (riskier — below the $\text{BBB}/\text{BB}$ cliff!):** $\text{BB}$ ($\approx 1.1\%$–$2.0\%$), $\text{B}$ ($\approx 3.9\%$–$5.0\%$), $\text{CCC}/\text{C}$ ($\approx 15.9\%$).
- **Default:** $\text{D}$ ($100\%$).

Notice risk grows **exponentially** down the ladder! Letter grades are only **ordinal** (a ranking), so banks use **calibration** (mapping grades to historical default tables like **Moody's 1970–2013** study) to get **cardinal** (exact numerical) $\text{PD}$s needed for **RAROC** (Risk-Adjusted Return on Capital — net profit divided by safety capital) and **Expected Loss**:

$$
\text{EL} = \text{EAD} \times \text{PD} \times \text{LGD} \qquad (\text{where } \text{LGD} = 1 - R)
$$

*(Example: A 5-year USD 10M loan to a $\text{BBB}/\text{Baa}$ borrower with 5-yr $\text{PD} = 1.862\%$ and $40\%$ recovery [$R=0.40, \text{LGD}=0.60$] gives $\text{EL} = 10\text{M} \times 0.01862 \times 0.60 = \mathbf{\text{USD }111{,}720}$.)*

**Two Opposite Multi-Year Curves (Moody's 1970–2013):**
- **Investment Grade = Convex (risk speeds up over time):** $\text{A}$-rated cumulative defaults grow from $0.062\%$ (Yr 1) to $2.759\%$ (Yr 10) — a **$44.5\times$ jump**! Strong firms rarely fail tomorrow, but businesses age over 10–20 years. *(Even $\text{Aaa}$ is $0.000\%$ in Yr 1 but $1.073\%$ by Yr 20 — which is why regulators force minimum $\text{PD}$ floors!)*
- **Speculative Grade = Concave (front-loaded risk):** $\text{Ba}$ grows from $1.110\%$ (Yr 1) to $19.323\%$ (Yr 10) — only **$17.4\times$**; $\text{Caa}$–$\text{C}$ hits $15.894\%$ in Yr 1 and $48.828\%$ by Yr 5, then slows because survivors have already restructured.

To find the chance a loan that **survived** through year $n-1$ defaults specifically in year $n$, compute the **conditional hazard rate $h(n)$**:

$$
h(n) = \frac{\text{CumPD}(n) - \text{CumPD}(n - 1)}{1 - \text{CumPD}(n - 1)} = \frac{\text{Unconditional PD in Year } n}{\text{Survival Probability through Year } n-1}
$$

- *Examples:* For $\text{Caa}$–$\text{C}$ ($\text{CumPD}_2 = 27.003\%$, $\text{CumPD}_3 = 35.800\%$): Year 3 unconditional PD $= 8.797\%$, survival $S(2) = 72.997\%$, so **$h(3) = 8.797\% / 72.997\% = 12.05\%$** (down from $15.894\%$ in Year 1!). For $\text{Ba}$ ($\text{CumPD}_2 = 3.071\%$, $\text{CumPD}_3 = 5.371\%$): $2.300\% / 96.929\% = \mathbf{2.373\%}$. *(ML survival models and anomaly detectors now track hazard rates and flag calibration drift—e.g., if a $\text{BB}$ pool suddenly defaults at $5.8\%$ vs. $2.1\%$ expected.)*

---

# 9.2 Corporate Rating System Architecture (The Two Pillars)

## Pillar 1: Financial Analysis, Cash Flow & Altman's Z-Score

Pillar 1 checks whether the company's finances can handle its debt: audited accounts, business plan stress tests, **promoter's equity stake** (the founding/controlling owners' own money — "skin in the game" that takes losses first!), **DSCR** (Debt Service Coverage Ratio), and—for standalone **project finance** (like power plants or highways repaid only from project cash)—**NPV** (Net Present Value $>0$) and **IRR** (Internal Rate of Return $>$ funding cost).

> [!warning] Profit Does NOT Pay Loans — Cash Does!
> Under accrual accounting, a firm can report **USD 2M in paper profit** yet default on a USD 500k loan if cash is trapped in unpaid customer bills (**accounts receivable**) and **unsold inventory**, leaving only USD 50k cash! Always separate **illiquidity** (out of cash today) from **insolvency** (total debts exceed total assets). That is why banks build **restated cash flow statements**.

**Four Core Financial Ratio Groups:**
1. **Liquidity (short-term survival):** **Current Ratio** ($\text{Current Assets} / \text{Current Liabilities} > 1.0\times$) and **Working Capital** ($\text{Current Assets} - \text{Current Liabilities}$; watch out for stale/unsellable inventory!).
2. **Leverage & Coverage (debt load):** **Debt-to-Equity** ($\text{Total Liabilities} / \text{Shareholder Equity}$), **Debt-to-EBITDA** (how many years of operating cash earnings—**EBITDA**, Earnings Before Interest, Taxes, Depreciation & Amortisation—to repay debt), **Interest Coverage** (covers interest only), and **DSCR** (covers *both* interest + scheduled principal; healthy benchmark **$> 1.25\times$**).
3. **Profitability:** **ROA** ($\text{Net Income}/\text{Total Assets}$), **EBITDA Margin** ($\text{EBITDA}/\text{Sales}$), and **EBIT / Total Assets** (**EBIT** = operating profit after depreciation).
4. **Asset Efficiency (Turnover):** $\text{Sales}/\text{Total Assets}$ (must compare within the same industry—supermarkets hit $3.0\times$, steel mills $0.7\times$).

### Altman's Z-Score (1968 — Public Manufacturers)

Edward Altman used **LDA** (Linear Discriminant Analysis) to blend five ratios into one bankruptcy predictor:

$$
Z = 1.2 X_1 + 1.4 X_2 + 3.3 X_3 + 0.6 X_4 + 0.999 X_5
$$

- $X_1 = \text{Working Capital}/\text{Total Assets}$ (liquidity)
- $X_2 = \text{Retained Earnings}/\text{Total Assets}$ (accumulated past profits reinvested — rewards mature profitable firms)
- $X_3 = \text{EBIT}/\text{Total Assets}$ (current operating productivity — **highest weight $3.3$!**)
- $X_4 = \text{Market Value of Equity}/\text{Book Value of Total Liabilities}$ (market leverage — uses share price $\times$ shares, limiting this formula to **publicly listed** firms; **lowest weight $0.6$** to curb stock-market noise!)
- $X_5 = \text{Sales}/\text{Total Assets}$ (asset turnover)

**Z-Score Zones:** **$Z > 3.0$** = **Safe (Green)** | **$2.7 \le Z \le 3.0$** = **On Alert (Upper Grey)** | **$1.8 \le Z < 2.7$** = **Likely Default (Lower Grey)** | **$Z < 1.8$** = **Distress / High 2-yr Bankruptcy Risk (Red)**. *(Some courses group $1.8$–$3.0$ together as the Yellow/Grey Zone.)*

- *Three Worked Examples:*
  1. **Ratio-Concentration Trap:** Firm scores **$Z = 5.46$** (looks Safe!), *but* $X_5$ (Sales/Assets) contributes **$3.281$ ($\approx 60\%$)** alone! Without $X_5$, the other four sum to **$2.18$** (Lower Grey / Likely Default)—one sales shock pushes it into distress. Never blindly trust the single total!
  2. **Healthy Manufacturer:** $X_1=0.278, X_2=0.344, X_3=0.106, X_4=0.840, X_5=2.000 \implies \mathbf{Z = 3.67}$ (Safe across all pillars).
  3. **Distressed Firm:** $X_1=0.05, X_2=0.10, X_3=0.03, X_4=0.40, X_5=0.90 \implies \mathbf{Z = 1.44 < 1.8}$ (Distress Zone).

## Pillar 2: Qualitative Judgement, Governance & Risk Modifiers

Financial ratios are **lagging** (looking backward). Pillar 2 evaluates forward-looking **endogenous risks** (inside the company: leadership, governance) and **exogenous risks** (outside: industry cycle, tech, tariffs):

1. **Management & Corporate Governance:** Leadership track record, **succession planning** (backup if CEO/CFO leaves), **independent board directors** (free from management ties), and promoter standing.
   > [!warning] Governance Red Flags Override Great Ratios Immediately!
   > Unchecked one-person control, a passive board, frequent executive resignations, refusal to share budgets/board minutes, or unexplained **off-balance-sheet items** (hidden guarantees or lawsuits tucked in footnotes) or sketchy **related-party transactions** (deals with entities owned by the promoters) are instant danger signs.
2. **Industry & Competitive Dynamics:** Legal **constitution** (sole proprietorship = unlimited personal liability; partnership = shared liability; limited liability company = capped loss), **pricing power** (ability to pass rising costs to buyers), **life-cycle maturity** (emerging/growing/mature/declining — *different from loan maturity!*), **barriers to entry**, technological obsolescence, and tariff/policy risks.
3. **Risk Modifiers (Deal Terms that Cut LGD, Not Borrower PD):**
   - **Facility structure:** **Amortising term loans** (balance steadily shrinks via instalments) are safer than **revolving credit lines** (struggling borrowers draw them to 100% right before failing!).
   - **Collateral:** **First-lien real estate** (first legal claim on buildings/land) recovers far more than **floating inventory** (shifting stock that can vanish or expire).
   - **Restrictive covenants:** Legal guardrails (e.g., `Debt/EBITDA <= 3.5x`) letting the bank step in *months before* a missed payment.
   - **Third-party guarantees:** Useful *only* if legally binding and the guarantor is independently solvent!

**How Banks Combine Pillars & Run Diligence:** Score four qualitative pillars equally ($25\%$ each: Management, Industry, Governance, Risk Modifiers) on a **$1$–$5$ scale** and blend with Pillar 1 (e.g., **$50\%$ financial / $50\%$ qualitative**) across a **4-week diligence workflow** (`Wk 1: docs` $\to$ `Wk 2: desk ratios & cash flows` $\to$ `Wk 3: CEO/CFO interviews` $\to$ `Wk 4: factory site visit & Credit Committee sanction`).

- *Case Study — Financial Twins (Company A vs. B):* Identical Pillar 1 ratios (`EBITDA USD 2M`, `Debt/EBITDA 2.5x`, `Interest Coverage 3.2x`), same sector ($3.0/5$). **Company A** (20-yr CEO, expert CFO, independent board, zero turnover $\to 4.5/5$ mgmt, $4.0/5$ overall) gets **$\text{LIBOR} + 175\text{ bps}$** (*Note: **LIBOR** = interbank benchmark rate; **$1\text{ bp} = 0.01\%$**, so $175\text{ bps} = 1.75\%$*). **Company B** (inexperienced CEO, family-relative CFO, 3 managers quit $\to 2.0/5$ mgmt, $2.5/5$ overall) pays **$\text{LIBOR} + 300\text{ bps}$** ($+125\text{ bps}$ more!), tighter covenants, and monthly reporting.
- *Other Pillar 2 Checks:* **Company X vs. Y** (high barriers & transparency beat executive exits, hidden budgets, and tech obsolescence). **Site-visit neglect** (peeling paint/deferred factory maintenance hints at a cash crunch—verify across other domains; **$\ge 2$ warning signs across categories** trigger an **out-of-cycle review**!). *(AI/NLP tools now scan filings, footnotes, and news for related-party deals and sudden executive exits to alert human officers.)*

---

# 9.3 Using Corporate Ratings: Pricing, Early Warnings & Economic Capital

## Risk-Based Loan Pricing (No Cross-Subsidising!)

Under the **Price Leadership Model**, a loan's interest rate stacks four layers: **(1) Cost of Funds** (what the bank pays depositors/lenders), **(2) Operating/Servicing Costs**, **(3) Capital Buffer Return** (for shareholders), and **(4) Credit Risk Premium** (covers expected default loss). Charging everyone one flat rate causes **cross-subsidisation** and **adverse selection** (safe borrowers leave for cheaper banks; risky borrowers stay and swamp the bank!).

**Two-Branch Expected Return Formula:** For contracted rate $r$, repayment chance $P(R)$, default chance $P(D) = 1 - P(R)$, and recovery fraction $R$ on total amount owed $P(1+r)$ (notice loan size $P$ cancels out!):

$$
E(r) = P(R)\cdot r + P(D)\big[R(1 + r) - 1\big], \qquad \text{Risk Premium} = r - E(r)
$$

**Breakeven Rule:** $r \ge \text{Cost of Funds} + \text{Servicing Costs} + \text{Risk Premium}$ (same as $E(r) \ge \text{Cost of Funds} + \text{Servicing Costs}$). *(Fun edge case: if $R(1+r) > 1$, even default gives a tiny positive net return on principal!)*

- *Worked Pricing Examples:*
  1. **Rate Check:** $P(R)=0.95$, $R=0.85$, $r=14\%$, funding $12\%$, servicing $0.25\%$. $E(r) = 0.95(0.14) + 0.05[0.85(1.14) - 1] = 13.30\% - 0.155\% = \mathbf{13.15\%}$. Risk premium $= \mathbf{0.85\%}$. Cost floor $= 12 + 0.25 + 0.85 = 13.10\% < 14\%$ $\implies$ **Profitable by $90\text{ bps}$!**
  2. **Net Margin Check:** $P(R)=0.92$, $R=0.80$, $r=13\%$, funding $10\%$, servicing $0.30\%$. $E(r) = 11.96\% - 0.768\% = \mathbf{11.19\%}$; Risk premium $= \mathbf{1.81\%}$; Net expected profit $= 11.19\% - 10.30\% = \mathbf{0.89\%}$ ($89\text{ bps}$).
  3. **Same $15\%$ Rate on Two Borrowers:** Safe Borrower A ($P(R)=0.98, R=0.90$) yields **$E(r_A) = 14.77\%$**; Risky Borrower B ($P(R)=0.90, R=0.60$) yields only **$10.40\%$** ($437\text{ bps}$ less!). To match A, B must be charged **$r_B^* = 19.55\%$**! *(ML pricing engines add **win-rate curves**—odds a client accepts a quote—under fair-lending guardrails.)*

## Continuous Monitoring, Early Warning Signals (EWS) & Rating Migration

A sanction-day rating is just a snapshot. Banks run a **4-layer monitoring dashboard** (financials, management/governance, industry, payment behaviour) so they can act early—**freezing undrawn credit lines**, demanding extra collateral, stepping up spreads, or tightening covenants.

| EWS Category | Concrete Examples to Watch |
| :--- | :--- |
| **Endogenous (Internal)** | Falling **plant capacity utilisation** (idle factory), cost overruns, executive resignations, passive board, slowing receivables collection, strange accounting entries. |
| **Exogenous (External)** | Tech disruption, aggressive new rivals, tariffs/laws, sector downturn. |
| **Behavioural (Account/Client)** | Covenant waiver requests, shifting supplier payments from 10th to 20th with odd lump-sum inflows on 19th, **diverting loan funds** to unapproved uses, paying big dividends while profits fall, physical factory neglect. |

**Multi-Signal Compounding Rule:** One isolated alert = verify. **Multiple alerts across different categories** = **immediate out-of-cycle rating review!** *(Example: Covenant renegotiation [behavioural] + 90-day receivables slowdown [financial] + 2 senior manager resignations [governance] $\implies$ immediate out-of-cycle review, downgrade $\text{BBB}\to\text{BB}$, freeze undrawn lines, step up spreads, move to watch list.)*

Changes in grades (**rating migration**, tracked in a **rating transition matrix** where rows sum to $100\%$ and the diagonal shows staying in the same grade) trigger a **double financial hit**:
1. **IFRS 9 Loan Loss Provisions** (income-statement reserve expense, detailed in Week 10): Downgrading from $\text{BBB}$ to $\text{BB}$ moves the loan from Stage 1 (12-month Expected Loss) to Stage 2 (**Lifetime Expected Loss**), slashing quarterly profit.
2. **Basel IRB Capital:** Higher $\text{PD}$ raises $\text{RWA}$, forcing the bank to hold more equity capital.

## Expected Loss vs. Unexpected Loss & Economic Capital

On a bank's balance sheet, **capital** is shareholders' equity ($\text{Assets} - \text{Liabilities}$)—a shock absorber, not idle cash. Credit losses are **heavily right-skewed**:
- **Expected Loss ($\text{EL}$):** Average yearly loss $\to$ covered by **loan spreads & loan loss provisions**.
- **Unexpected Loss ($\text{UL}$):** Rare extreme downturn spikes $\to$ absorbed by **Economic Capital (EC)** (the bank's internal equity estimate for a target safety level $\alpha$, e.g., $99.9\%$ = surviving a 1-in-1,000-year crash):

$$
\text{Economic Capital}(\alpha) = \text{Loss}_{\alpha}\text{ (VaR)} - \text{Expected Loss}
$$

*(We subtract $\text{EL}$ so we don't double-count losses already covered by pricing and provisions!)*

- *Example:* Portfolio $\text{EL} = \text{USD }50\text{M}$, $99\%$ loss $= \text{USD }180\text{M}$, $99.9\%$ loss $= \text{USD }230\text{M}$. $\text{EC}(99\%) = 180 - 50 = \mathbf{\text{USD }130\text{M}}$; $\text{EC}(99.9\%) = 230 - 50 = \mathbf{\text{USD }180\text{M}}$. Extra safety costs USD 50M more expensive equity (hurting return on equity) in exchange for safer solvency and cheaper bank funding! *(Downgrading a USD 100M loan $\text{BBB}\to\text{BB}$ can triple EC from USD 20M to USD 60M, collapsing a USD 3M profit from $15\%$ RAROC down to $5\%$!)*

---

# 9.4 Applied Modelling & Model Governance (Accuracy vs. Explainability)

Corporate datasets are small (hundreds of borrowers, very few $\text{AAA}$s) and face strict review by an internal **Model Risk Committee** (guards against **model risk** — losses from flawed/misused models).

## Live-Class Case Study ($700$ Firms) & Asymmetric Error Costs

Encoding ratings from $\text{AAA} = 0$ to $\text{D} = 7$ across 700 firms (only 14 $\text{AAA}$s) using six ratios (`ebitda_margin`, `debt_to_ebitda`, `interest_coverage`, `current_ratio`, `revenue_growth`, `promoter_holding`), **OLS Linear Regression** gets **$R^2 = 0.530$**, **$38.4\%$** exact accuracy, **$84\%$** within 1 notch, and **$68\%$ Spearman rank correlation** (higher leverage pushes notch *up* toward $\text{D}$; the other five push notch *down* toward $\text{AAA}$; asset-light **IT firms** showed slightly bigger notch errors).

> [!warning] Asymmetric Error Cost: Over-Rating Hurts Way More Than Under-Rating!
> Predicting a $\text{BBB}$ borrower as $\text{A}$ causes underpricing, too little capital, and huge uncompensated default losses! Conservatively predicting a $\text{AAA}$ firm as $\text{AA}$ simply gives a higher opening quote you can easily negotiate down. Never judge credit models by symmetric $R^2$ alone!

**Model Selection Priority Triad:** **`1. Stability`** (consistent over time via Population Stability metrics) $\to$ **`2. Predictive Power`** $\to$ **`3. Interpretability`**.

**Practical IRB Pipeline Extras:** Transition matrices + **regulatory PD floors** (so $\text{AAA}$ never gets $0\%$ capital) + **CCF** (**Credit Conversion Factor** — share of unused credit line drawn before default: e.g., ₹60 cr drawn + $50\%$ CCF $\times$ ₹40 cr undrawn = **₹80 cr EAD**) + realised LGD $\to$ check **CRAR** (**Capital to Risk-Weighted Assets Ratio**) against minimums like $9\%$ or $11.5\%$.

## Governance Lab: Linear Regression vs. Random Forest vs. XGBoost ($800$ Firms)

On $800$ simulated corporate borrowers ($560$ train / $240$ test), the committee ran a horse race using **MAE** (Mean Absolute Notch Error) and **Spearman $\rho$**:

| Model | Test MAE (lower = better) | Spearman $\rho$ | Change vs. Linear | Explainability & Governance Burden |
| :--- | :---: | :---: | :---: | :--- |
| **Linear Regression** | **$0.806$ (Best!)** | **$0.739$ (Best!)** | Baseline | **High explainability / Low burden:** Exact formula, easy audit! |
| **Random Forest** | $0.856$ | $0.706$ | **$-6.2\%$ worse** | **Medium / Medium:** Needs post-hoc tools & override pack. |
| **XGBoost** | $0.843$ | $0.705$ | **$-4.6\%$ worse** | **Medium-Low / Medium-High:** Many hyperparameters, hardest to govern. |

**Why did Linear Regression win?** With only $560$ training firms and mostly smooth relationships, decision trees overfit noise (**bias-variance trade-off**). Also watch out when reading feature importance: raw OLS slopes depend on unit scale (`ebitda_margin` is a decimal, giving slope $-3.215$, while `debt_to_ebitda` is a multiple, $+0.414$), whereas **permutation importance** (scrambling a feature on the test set) shows trees rely mainly on `debt_to_ebitda` ($0.380/0.397$), `current_ratio` ($0.225/0.301$), and `interest_coverage` ($0.179/0.203$)—*but* permutation importance loses the $+$ / $-$ sign and single-borrower breakdown (requiring **SHAP** for trees to answer *"Why was Firm X rated BB instead of BBB?"*).

> [!note] Golden Governance Rule
> Use complex ML in production corporate ratings **only** if it delivers a meaningful, stable out-of-sample gain that outweighs its validation and explainability cost. Otherwise, keep the **transparent linear model in production** and run trees as **challenger benchmarks**!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Credit Rating / Notch** | Standard letter grade for default chance ($\text{AAA}\to\text{D}$) / one single step up or down (e.g., $\text{BBB}\to\text{BBB}-$). |
| **Repayment Waterfall / Seniority** | Strict bankruptcy payout order: Senior Secured $\to$ Unsecured $\to$ Subordinated $\to$ Owners' Equity. |
| **TTC vs. PIT** | **Through-the-Cycle** (stable 3–5 yr view avoiding forced selling) vs. **Point-in-Time** (reacts instantly today). |
| **Standardised / F-IRB / A-IRB** | Basel RWA rules: external weights vs. bank models $\text{PD}$ only vs. bank models $\text{PD, LGD, EAD, }M$. |
| **Calibration / Hazard Rate $h(n)$** | Mapping letter grades to exact $\text{PD}\%$ / chance a *surviving* loan defaults specifically in Year $n$. |
| **Illiquidity vs. Insolvency** | Out of cash to pay bills *today* vs. total debts exceed total assets (net worth wiped out). |
| **DSCR / Altman Z-Score** | Cash coverage of *both* interest + principal ($>1.25\times$) / 5-ratio bankruptcy score ($>3.0$ Safe, $<1.8$ Distress). |
| **Endogenous / Exogenous / Risk Modifiers** | Internal firm risks / external sector risks / deal terms (collateral, covenants, guarantees) that cut **LGD**. |
| **Cross-Subsidisation / Adverse Selection** | Flat pricing makes safe borrowers pay for risky ones $\to$ safe firms leave, risky firms pile in! |
| **EWS / Multi-Signal Compounding** | Early Warning Signals (internal, external, behavioural); $\ge 2$ categories firing $\implies$ immediate out-of-cycle review. |
| **Rating Migration / Economic Capital** | Grade change (hits IFRS 9 provisions & IRB RWA) / internal equity for *unexpected* tail losses ($\text{VaR}_\alpha - \text{EL}$). |
| **CCF / CRAR / Model Risk** | Share of unused credit line drawn before default / Bank Capital $\div$ RWA / loss from flawed or misused models. |

## How to Answer Typical Subjective Exam Questions

1. **"Why do banks build internal rating systems when S&P, Moody's, and CRISIL already exist? Explain TTC vs. PIT."** — Give 3 reasons: **coverage gap** (>99% of 300M+ SMEs are unrated), **relationship-banking data** (live operating accounts & receivables), and **Basel II IRB capital efficiency** (F-IRB/A-IRB vs. fixed Standardised weights). Contrast **TTC** (3–5 yr stability preventing forced institutional selling on $\text{BBB}\to\text{BB}$ cliffs) with **PIT** (instant market/monitoring alerts), noting banks use both together.
2. **"Why aren't financial ratios alone enough to rate a company? Explain the two-pillar architecture."** — First show why **cash flow beats paper profit** (accrual profit trapped in receivables/inventory causes illiquidity default) and explain **Altman's Z-Score** (warning about single-ratio traps like $X_5$ hiding a $2.18$ score inside $Z=5.46$). Then add **Pillar 2**: governance red flags override ratios; industry barriers/obsolescence; **risk modifiers** cut LGD; cite the **Company A vs. B** financial twins ($125\text{ bps}$ spread gap despite identical EBITDA/leverage!).
3. **"How do ratings drive risk-based loan pricing, early warning monitoring, and economic capital?"** — Stack the **Price Leadership Model** layers; explain why flat pricing causes **cross-subsidisation & adverse selection** using $E(r) = P(R)r + P(D)[R(1+r)-1]$ (Borrower A $14.77\%$ vs. B $10.40\%$ at $15\%$ rate). Map the 3 **EWS** categories + **multi-signal compounding** $\to$ out-of-cycle downgrade $\to$ IFRS 9 Stage 2 jump & IRB RWA jump. Distinguish **EL** (priced/provisioned) from **UL** (Economic Capital $= \text{VaR}_\alpha - \text{EL}$).
4. **"Compare investment-grade vs. speculative-grade multi-year default trajectories and show how hazard rates work."** — Explain **convex** rising risk for investment grade ($\text{A}$ jumps $44.5\times$ from Yr 1 to Yr 10 as firms age) vs. **concave** front-loaded risk for speculative grade ($\text{Ba}$ $17.4\times$, $\text{Caa}$–$\text{C}$ survives early crunch then slows). Write $h(n) = [\text{CumPD}(n) - \text{CumPD}(n-1)] / [1 - \text{CumPD}(n-1)]$ and note $h(n) \ge \text{PD}_{\text{uncond}}(n)$ because earlier defaults shrink the surviving pool!
5. **"Should a bank replace a Linear Regression corporate rating model with Random Forest or XGBoost?"** — Cite the **Model Selection Triad** (`Stability > Predictive Power > Interpretability`) and **asymmetric error cost** (over-rating $\text{BBB}$ as $\text{A}$ is far costlier than under-rating $\text{AAA}$ as $\text{AA}$). Use the **800-firm governance lab**: Linear Regression beat RF ($-6.2\%$ worse MAE) and XGBoost ($-4.6\%$ worse MAE) due to small-sample overfitting, while offering direct auditability without SHAP/override-pack overhead. Keep linear in production; keep trees as **challenger benchmarks**.
