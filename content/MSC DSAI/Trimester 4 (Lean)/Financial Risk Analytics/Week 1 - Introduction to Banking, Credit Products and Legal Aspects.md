> [!info] Lean Exam Briefing
> **The Big Picture:** Commercial banking turns short-term public deposits into longer-term, risky loans—so survival depends on matching loan design to cash flows, underwriting before lending, catching trouble early, accounting honestly for bad loans, and profiling whole banks with normalized risk ratios.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 1 - Introduction to Banking, Credit Products and Legal Aspects.md>)

# The Big Picture: What This Week Is Really About

Imagine running a business where customers can walk in at any moment and demand their money back—yet you have lent most of that money out to homeowners for $20$ years and factories for $10$ years. That is commercial banking in a nutshell. Because banks operate on thin margins and heavy leverage, a single string of bad loans can wipe out profits and tip the bank into insolvency.

Week 1 walks you through the entire life of credit from the ground up, like following a rupee from the moment it leaves a bank vault to the moment analysts judge whether the whole bank is healthy. We start with **how banks work and how to match the right loan to the right borrower** (Section 1.1). Once the loan type fits, the bank still has to decide *whether* to lend and *how* to protect itself after cash goes out the door (Section 1.2). When a borrower stops paying anyway, regulators step in to stop banks from pretending bad loans are still profitable and force structured turnarounds (Section 1.3). Finally, we zoom all the way out from single loans to compare entire banks side by side using ratios and machine learning clustering (Section 1.4).

```mermaid
flowchart LR
    A["Deposit & Loan Design (1.1)"] --> B["Appraisal & Loan Contract (1.2)"]
    B --> C["Monitoring, EWS & SMA (1.2)"]
    C -->|"Over 90 days"| D["IRAC, NPA & Provisions (1.3)"]
    D --> E["Workout, JLF & IBC (1.3)"]
    E --> F["Bank Ratios & K-Means (1.4)"]
```

---

# 1.1 Fundamentals of Credit in Banking

## The Banking Business Model: Risk and Maturity Transformation

At its core, a bank is a financial middleman performing **risk and maturity transformation**. It collects small, short-term, highly liquid **deposits** from savers and bundles them into larger, longer-term, illiquid **loans** that carry default risk. Always flip your personal intuition when reading bank accounting: **deposits are liabilities** (cash the bank owes back to savers), while **loans are assets** (legal claims to future repayments).

Banks cannot lend out every rupee they collect. Central-bank **statutory reserve requirements** force them to lock up a mandatory chunk in cash reserves or approved government securities to handle withdrawals. So lending ₹$1$ crore might require mobilizing ₹$1.2$ crore to ₹$1.5$ crore in deposits. Because deposits carry a **cost of funds** (interest paid out) and running branches/tech creates **operating overhead**, the loan interest rate has to recover three things: cost of funds, operating overhead, and a **risk-adjusted margin** (expected default loss compensation plus net return on capital).

To keep **portfolio quality** healthy and avoid **insolvency** and forced **liquidation**, every loan forces four core choices: **product type**, **loan amount (quantum)**, **interest rate (pricing)**, and **repayment tenure**.

## Retail vs. Corporate Borrowers

Before a bank says yes (**sanctions** credit), it classifies the borrower—because underwriting a salaried employee looks nothing like auditing a conglomerate. Across every segment, loans move through the same seven-stage **credit lifecycle**: Borrower Need → Classification → Loan Product → Credit Appraisal → Loan Sanction → Monitoring → Repayment / Recovery.

| Feature | Retail Lending | Corporate Lending |
| :--- | :--- | :--- |
| **Profile & Size** | Individuals/households; small, granular ticket sizes | Companies; large, concentrated exposures |
| **Repayment Source** | Salary or personal income | Business operating cash flows |
| **Structure** | Standardized, off-the-shelf templates | Customized, clause-by-clause financing |
| **Evaluation Inputs** | Pay slips, liabilities, credit bureau scores (e.g., CIBIL) | Audited financial statements (Income Statement, Balance Sheet, Cash Flow), industry outlook, management, collateral |
| **Monitoring & Risk** | Automated portfolio-level rules; high diversification | High-touch dedicated analyst tracking; high **single-name concentration risk** |

That portfolio contrast is crucial: retail spreads bets across millions of households, whereas one giant corporate default can erase the profit from thousands of healthy retail loans.

## Functional Loan Products and Structural Mismatch

Bank investor presentations (such as SBI's) group loans by **market segment** (housing, auto, gold, education, SME, agriculture). Risk managers care more about **functional loan products**—how money is **disbursed** (actually released, unlike *sanction*, which is just approval), whether it is **secured** or **unsecured**, and how repayments match cash flows.

Forcing one generic contract onto every activity causes a **structural mismatch**: the loan's maturity or repayment rhythm fights the borrower's cash generation. Picture a retailer needing $3$-month stock cash stuck with a $10$-year loan (paying years of pointless interest), or a farmer buying a $10$-year irrigation system forced to repay in $3$ months (guaranteed default before the harvest arrives).

Banks avoid this by choosing across four functional products mapped by **tenure** and **collateral strength**:

| Loan Product | Purpose | Typical Tenure | Repayment & Source | Collateral & Risk |
| :--- | :--- | :--- | :--- | :--- |
| **Term Loan** | **CapEx** (plant, machinery, expansion) | Medium–long ($3$–$10$ yrs; up to $20$–$30$ yrs for housing) | Fixed **amortizing EMIs**; incremental asset cash flows | **Fixed charge** on specific asset; risk is **project viability** |
| **Working Capital** | **OpEx** (inventory, wages, supplier/customer gaps) | Short ($< 1$ yr, renewed) | **Revolving facility** (Cash Credit / Overdraft); ongoing sales | **Floating charge** on changing stock/receivables; risk is business performance |
| **Mortgage Loan** | Real estate, or collateral-led (Loan Against Property, Gold Loan) | Long ($15$–$30$ yrs for housing) | Amortizing installments | Real estate / pledged asset; **lowest risk & rate** |
| **Consumer Loan** | Personal consumption (education, auto, travel) | Short–medium ($2$–$5$ yrs) | Fixed EMIs; personal salary | Often unsecured; **highest risk & rate**; weak legal recourse |

A **fixed charge** locks a specific machine or plot so it cannot be sold without bank permission; a **floating charge** glides over ever-changing inventory and receivables and crystallizes only on default. Risk modeling changes too: term loans release money in milestone-linked **disbursement tranches** with rigid EMI schedules, while working capital lines ebb and flow with **trade payables** and **trade receivables**. Post-default **legal recourse** is stark: seize and auction a mortgaged house, versus slow litigation to attach a borrower's salary on an unsecured loan.

Systematically, product selection is driven by five inputs:

$$
\text{Loan Product} = f(\text{Purpose},\ \text{Amount},\ \text{Cash-Flow Timing},\ \text{Repayment Tenure},\ \text{Available Collateral})
$$

In plain English, pick the contract based on *what* the money buys, *when* cash comes back, *how long* the asset lasts, and *what* backs it—never just ticket size. This single upfront choice cascades into appraisal (e.g., **inventory turnover** and **receivables ageing** for working capital vs. **title deed verification** for mortgages), pricing, collateral clauses, and monitoring (monthly **stock statements** and **account turnover** checks vs. site inspections).

> [!warning] Product and Amount Are Orthogonal
> A ₹$10$ lakh commercial truck loan and a ₹$100$ crore power-plant loan are both **term loans**; a ₹$2$ lakh shop line and a ₹$50$ crore factory line are both **working capital loans**. Scale changes risk size, not product mechanics.

**Worked Example Takeaways:**
- **Commercial farmer (₹$30$ lakh drip irrigation, $10$-yr useful life, ₹$40$ lakh land, two harvests/year):** Do not assign monthly EMIs. Structure a **$7$-year secured term loan** (below the $10$-year life) with **semi-annual harvest-aligned payments** backed by a land mortgage.
- **Retail expansion (₹$10$ lakh total: ₹$6$ lakh inventory + ₹$4$ lakh $5$-year fixtures):** Never lump both into one product. Use a **dual-product split**—a ₹$6$ lakh revolving working capital loan plus a ₹$4$ lakh, $5$-year amortizing term loan.

---

# 1.2 Credit Decisioning, Appraisal, and Lifecycle Monitoring

## Asymmetric Error Costs and the 5 Cs of Credit

Once you pick the right product, a nastier problem appears: lending errors are brutally lopsided. Rejecting a good borrower (**false negative**) only forfeits a thin profit margin. Approving a defaulter (**false positive**) puts the **entire principal plus accrued interest** at risk. At a $2\%$ net margin, **one total default wipes out the profits of roughly $50$ good loans**.

Making matters worse, borrowers always know more about their own weaknesses than the bank does (**information asymmetry**), which breeds **adverse selection**—the riskiest applicants are often the most eager to borrow at high rates. That is why collateral can *never* replace real due diligence.

Banks structure pre-loan vetting around the **5 Cs of Credit** (alongside global variants **CCC**—Capital, Character, Capability; **PARTS**—Purpose, Amount, Repayment, Terms, Security; and **CAMPARI**—adding Means and Insurance):

- **Character:** Willingness to repay, integrity, and track record (credit discipline).
- **Capacity:** Cash flow or income to service debt—always the **primary source of repayment**.
- **Capital:** Owner equity invested in the deal—a **loss-absorbing cushion** (if a ₹$10$ crore factory financed with ₹$4$ crore equity drops to ₹$7$ crore, the owner eats the ₹$3$ crore loss and the bank stays whole).
- **Collateral:** Pledged fallback assets—strictly a **secondary source of repayment**.
- **Conditions:** Macroeconomic, industry, and regulatory environment plus loan terms.

Modern underwriting keeps the 5 Cs but layers on financial ratios, worst-case **stress testing**, and automated retail rules—like requiring $10\%$–$15\%$ upfront **margin** (down payment—distinct from *profit margin*), CIBIL scores ($750$–$800$), and **Income Tax Returns (ITRs)** to cap debt multiples.

## The Six-Step Appraisal Workflow and Deal Structuring

Analysts evaluate corporate borrowers through six steps: **(1) Build the Credit File** (antecedents, bureau reports, historical and projected cash flows); **(2) Project & Financial Appraisal** (liquidity, **leverage** via Debt-to-Equity, sensitivity and worst-case tests); **(3) Qualitative Analysis** (management integrity and **governance quality**—the hardest factor to quantify yet most decisive for survival); **(4) Due Diligence** (site visits, market checks, hidden **off-balance-sheet contingent liabilities** in footnotes); **(5) Risk Assessment** (assigning an **internal risk rating**); and **(6) Recommendation** (a formal **credit memorandum**).

Crucially, appraisal is rarely a rigid yes/no stamp—analysts fix weak spots with deal structure:
- **Manufacturing working-capital loan ($\$2$ million, strong $20\%$ YoY growth, $1.5\times$ debt-to-equity, but owner defaulted personally $5$ years ago):** Strong Capacity, moderate Capital, weak Character. Instead of rejecting outright, mitigate with a **$70\%$ collateral cap** ($30\%$ haircut), a legally binding **personal guarantee**, and a **risk premium** in the interest rate.

## Governance Limits and Loan Agreements

Individual analysts cannot approve massive bets alone. Banks escalate decisions up **discretionary lending limits**: Junior Credit Officer → Senior Manager → **Credit Committee** → **Board of Directors**. Standardized retail deals flow through centralized underwriting hubs for rapid **in-principle approvals**, followed by a **sanction letter** and a binding **loan agreement**.

Every loan agreement converts appraisal insights into enforceable armor:
- **Commercial Terms & End-Use Stipulations:** Amount, rate, timetable, and restrictions on where funds can go.
- **Security Package:** **Prime security** (the asset funded directly) vs. **collateral security** (extra assets pledged on top), plus guarantees.
- **Conditions Precedent:** Pre-disbursement gates (e.g., upfront equity infusion, clean title deeds) cleared *before* money leaves.
- **Representations & Warranties:** Facts declared true at signing; lying is a legal breach even if payments are current.
- **Covenants, Events of Default & Penal Provisions:** Ongoing tripwires (e.g., Debt-to-Equity $< 1.5\times$). Breaching a covenant starts a disciplined sequence: **Notice of Default** → **cure period** (typically $30$ days) → corrective remedy or restructuring.

- **Retail chain expansion ($\$10$ million loan, $\$12$ million real estate collateral, severe e-commerce headwinds):** Escalates to the **Credit Committee**. Collateral alone cannot defeat **structural headwinds**, so the bank demands a **$\$5$ million upfront equity infusion** (condition precedent), splits claims into **senior and junior repayment-priority tranches** *(different from disbursement tranches—senior gets paid first, junior eats losses first)*, and adds an operational covenant barring **same-store sales** from falling more than $10\%$.

Remember the handoff: **credit appraisal** is *pre-sanction* design; **credit administration** is *post-disbursal* compliance and monitoring.

## Post-Sanction Monitoring, EWS, and the SMA Ladder

Waiting for missed payments is like checking your smoke detector after the house burns down. Early turnaround interventions recover roughly **$70\%$**, whereas waiting for forced judicial liquidation recovers only about **$35\%$**—a massive **$35$ percentage-point recovery differential**.

To catch distress inside the $90$-day window before formal default, RBI enforces the **Special Mention Account (SMA)** ladder:

| Bucket | Overdue Window | What Happens |
| :--- | :--- | :--- |
| **SMA-0** | $\le 30$ days overdue (or incipient stress) | Early alert of emerging strain |
| **SMA-1** | $31$–$60$ days overdue | Escalated delinquency; active borrower outreach |
| **SMA-2** | $61$–$90$ days overdue | Severe pre-NPA stress; triggers mandatory **CRILC** reporting and **Joint Lenders' Forum (JLF)** for large exposures |
| **NPA** | Beyond $90$ days overdue | Formal non-performing status; triggers provisioning and income reversal |

**CRILC** stops distressed borrowers from hiding arrears at one bank while borrowing from another, and the **JLF** coordinates co-lending **consortium** banks so they don't tear a firm apart fighting over collateral.

Because late payments are a *lagging* indicator, banks also watch leading **Early Warning Signals (EWS)**: repeated CC/OD limit breaches or stagnant accounts, bouncing cheques/bills, falling sales or plant utilization, **customer clawbacks**, ageing stock/receivables, **diversion of funds**, chronically delayed stock statements, unpaid **statutory liabilities** (GST, income tax, EPF), and AI/ML transaction alerts flagging pre-EMI balance drops.

## Quantitative Distress Prediction: Altman's Z-Score

To back up judgment with math, banks score public manufacturing firms using **Altman's Z-Score**, which predicts bankruptcy up to **$2$ years out** with roughly **$80\%$ accuracy**:

$$
Z = 1.2X_1 + 1.4X_2 + 3.3X_3 + 0.6X_4 + 1.0X_5
$$

In plain English, it blends five scale-free ratios (all divided by Total Assets except $X_4$): short-term liquidity ($X_1$ = Working Capital/Total Assets), cumulative profits ($X_2$ = Retained Earnings/Total Assets), core operating earning power ($X_3$ = EBIT/Total Assets), market solvency buffer ($X_4$ = Market Equity/Book Debt), and sales efficiency ($X_5$ = Sales/Total Assets). **$Z > 2.99$** is the **Safe (Green) Zone**, **$1.81 \le Z \le 2.99$** is the **Grey Zone**, and **$Z < 1.81$** is the **Distress Zone**.

Why does $X_3$ carry the biggest weight ($3.3$)? **Operating leverage.** Heavy fixed factory costs mean a tiny $10\%$ sales dip can slash EBIT by $40\%$, starving debt service. *(Worked example check: plugging in a listed manufacturer's ratios gives $Z = 3.096 > 2.99$, placing it safely in the Green Zone.)*

The catch: built on 1960s US listed manufacturers, the classic Z-Score stumbles on **private firms** (no stock price for $X_4$), **asset-light tech/service firms** (value sits in people/IP, not physical assets), and **emerging markets** (different capital structures and accounting). Modern fixes include **ZETA Score** (non-manufacturers, **$3$–$5$ year** lead time), **Emerging Market Scoring (EMS)**, and ML classifiers like **CART** and **Neural Networks**.

Finally, an **integrated monitoring dashboard** merges four streams—SMA payment behavior, operational EWS, Z-Score/ML trends, and covenant checks. When a loan is confirmed **impaired**, a specialized **Workout Function** maximizes **Net Present Value (NPV)**: **restructure** if distress is temporary and the core business works; push **recovery** if distress is structural (obsolescence, fraud).

---

# 1.3 Regulatory Accounting, Provisioning, and Loan Restructuring

## Why IRAC Exists and What Triggers an NPA

Normal corporate **accrual accounting** books interest income when it is due—even if the borrower pays zero cash. In banking, that creates **phantom profits**, causing banks to pay real taxes, bonuses, and dividends out of fake earnings until depositors pay the price. RBI stops this with **Income Recognition and Asset Classification (IRAC)** norms.

A **Non-Performing Asset (NPA)** is a facility that stops generating income, triggered four ways:
- **Term Loans:** Principal *or* interest overdue **$> 90$ days**.
- **Overdraft / Cash Credit (OD/CC):** Account **"out of order"** for $90$ days—meaning the balance stays above the **sanctioned limit** or live **drawing power (DP)** continuously for $90$ days (e.g., via interest capitalization or stock shrinkage), *or* has **no credits for $90$ days**, *or* credits over $90$ days fail to cover interest debited.
- **Bills Purchased / Discounted:** Overdue **$> 90$ days** past due date (covering **demand** and **usance** trade bills).
- **Agricultural Crop Loans:** Overdue **two crop seasons** (short-duration, $\le 1$ yr) or **one crop season** (long-duration, $> 1$ yr).

Once NPA, a loan marches down three tiers: **Sub-standard** ($\le 12$ months in NPA) → **Doubtful** ($> 12$ months in Sub-standard) → **Loss** (declared uncollectible by bank, auditors, or RBI inspectors).

> [!warning] Write-Off Is Not Debt Forgiveness
> **Writing off** a Loss asset cleans it off the active balance sheet against reserves/profits, but it does **not** waive the debt. The borrower remains legally liable, and recovery lawsuits continue.

To block **window-dressing**, RBI adds strict anti-manipulation locks:
- **Borrower-wise (not facility-wise) taint:** If *one* loan of a borrower turns NPA, *all* their loans drop to that worst tier.
- **Security erosion jump:** If realizable collateral drops **below $50\%$** of prior assessed value, jump straight to **Doubtful**; **below $10\%$**, jump straight to **Loss**.
- **Carve-outs:** Minor administrative delays and approved construction-phase **interest moratoriums** do not trigger NPA. **Government-guaranteed** loans become NPA for classification/provisioning only if the government **repudiates** an invoked claim—though cash-basis income recognition still kicks in immediately on default.

## Cash-Basis Accounting and RBI Provisioning

The instant a loan turns NPA, income shifts from **accrual** to **cash basis**—and any previously booked unpaid interest or fees must be **immediately reversed** out of current income. Next, banks charge **provisions** (loss reserves) against profit:

| Asset Category | Portion / Duration | Mandatory Provision |
| :--- | :--- | :--- |
| **Standard Assets** | General provision (sector-dependent) | **$0.25\%$–$1.0\%$** (lower for agri/SME; higher for commercial real estate) |
| **Sub-standard** | Secured / Unsecured | **$15\%$** secured; **$25\%$** unsecured ($20\%$ if infra with escrowed cash flows) |
| **Doubtful** | Unsecured portion | **$100\%$** |
| **Doubtful** | Secured: $\le 1$ yr / $1$–$3$ yrs / $> 3$ yrs | **$25\%$** / **$40\%$** / **$100\%$** |
| **Loss Assets** | Entire balance | **Written off**, or **$100\%$** provided |

**Worked Example Takeaway (₹$1$ crore Doubtful for $2$ years: ₹$60$ lakh secured, ₹$40$ lakh unsecured):** Unsecured gets $100\%$ (₹$40$ lakh); secured in the $1$–$3$ yr bracket gets $40\%$ (₹$24$ lakh); total mandatory reserve = **₹$64$ lakh**. Under-provisioning triggers harsh RBI catch-up charges that slash profits, weaken the **Capital Adequacy Ratio (CAR)**, and spook rating agencies. Conceptually, **provisions absorb Expected Losses (EL)** (predictable averages), while **capital absorbs Unexpected Losses (UL)** (rare tail shocks).

## Restructuring Viability and Multi-Lender Resolution

For viable firms hit by temporary shocks, **loan restructuring** grants an *individualized concession* (extended maturity, lower rate, softer payments)—distinct from routine market-wide rate cuts. To contain **moral hazard** (borrowers getting reckless expecting bailouts), **wilful defaulters** and **fraud cases** are barred.

Under illustrative RBI guidelines, a turnaround must clear **three mandatory viability tests**:

$$
\text{ROCE} > \text{5-Yr G-Sec Yield} + 2\%, \qquad \text{DSCR} = \frac{\text{Annual Operating Cash Flow}}{\text{Annual Debt Service}} > 1.25, \qquad \text{LLR} \ge 1.4
$$

In plain English: operating return on total capital must beat risk-free sovereign bonds by at least $2\%$, annual cash flow must cover debt payments (principal *and* interest) with at least a $25\%$ buffer, and loan tenure cannot outlive the underlying assets. Failing *even one* test disqualifies the plan *(in the worked example, a manufacturer passes ROCE at $11.43\%$ vs. $8\%$ and DSCR at $1.33 > 1.25$, but fails LLR—so restructuring is rejected unless promoters inject equity or shorten tenure)*.

For big consortium borrowers, India evolved from pre-$2008$ ad-hoc bilateral talks → $2008$–$2018$ RBI schemes (**JLF, CDR, SDR, S4A**) → the post-$2016$/$2018$ statutory **Insolvency and Bankruptcy Code (IBC)** regime. The enduring pillars remain collective creditor action, viability testing, and promoter-first loss-sharing.

Inside a **JLF** (triggered at SMA-2), lenders get $30$ days to pick a **Corrective Action Plan (CAP)**—**Rectification, Restructuring, or Recovery**—and $30$ more days to finalize execution. To defeat **holdout (free-rider) creditors**, a plan binds *every* bank via an **Inter-Creditor Agreement (ICA)** and a litigation-freezing **standstill clause** only when it passes the **double-threshold rule**:

$$
\ge 75\% \text{ of debt by value} \quad \text{AND} \quad \ge 60\% \text{ of lenders by count}
$$

In plain English, neither one giant bank nor a pack of tiny banks can bully the consortium alone *(in the 5-bank example, even when $4$ of $5$ banks—$80\%$ by count—vote yes, Bank B's $35\%$ value share blocks the $75\%$ threshold until Bank B joins)*.

Relief tools include **Funded Interest Term Loans (FITL)** (turning unpaid interest into a term loan) and **debt-to-equity conversion**—always obeying the **Loss-Sharing Principle**: **promoters absorb the first loss** (fresh equity or dilution) before lenders take a **haircut**. If milestones fail, instead of passive **roll-overs**, legacy escalation tools step in: **SDR** (lenders convert debt into **$> 51\%$ equity** to replace management) and **S4A** (split debt into a cash-flow-backed **sustainable** chunk and an **unsustainable** chunk converted to equity or **quasi-equity** hybrids). Finally, to crush **evergreening** (hiding bad debt with fresh loans that reset the $90$-day clock), RBI hits non-reporting banks with **accelerated provisioning and capital write-downs**, and non-cooperative borrowers with higher provisioning rates.

---

# 1.4 Applied Bank Risk Profiling and Portfolio Clustering

## Bridging Finance Domain Knowledge and ML

Zooming out to the whole banking sector exposes a classic divide: business teams care about growth, buffers, and RBI compliance, while data scientists chase predictive accuracy. In regulated banking, black-box scores fail audit and credit-committee scrutiny—models must stay **interpretable and explainable**, tied directly to economic drivers.

## Core Bank-Level Risk Ratios

Never compare banks by raw counts of bad loans! **Worked Example Takeaway:** Bank A has $5$ defaulted ₹$2$ crore corporate loans (₹$10$ crore impaired); Bank B has $10$ defaulted ₹$1$ lakh credit cards (₹$10$ lakh impaired). Raw counts make Bank B look twice as bad, yet **Bank A carries $100\times$ the distressed rupee exposure**. Always normalize by total loans using the **Gross NPA Ratio (GNPA)**:

$$
\text{GNPA} = \frac{\text{Total Non-Performing Assets}}{\text{Total Gross Advances}}
$$

In plain English, GNPA shows what fraction of a bank's total pre-provision loan book has gone bad. Pair it with seven partner ratios:

| Ratio | What It Measures (Plain English) | Risk / Business Signal |
| :--- | :--- | :--- |
| **NNPA** | Unprovisioned bad loans divided by net advances | Residual bad-debt threat still uncovered by reserves |
| **CAR** | Own equity capital divided by **Risk-Weighted Assets (RWA)** | Shock absorber against **Unexpected Losses** |
| **PCR** | Accumulated provisions divided by Gross NPAs | Share of expected bad-loan pain already paid upfront |
| **ROA** | Net profit divided by total assets | Core earnings power to rebuild reserves and capital |
| **ROE** | Net profit divided by shareholders' equity | Return generated for bank owners |
| **CASA Ratio** | Low-cost Current + Savings deposits share vs. Fixed Deposits | Higher CASA = cheaper **cost of funds** |
| **Credit Growth** | Annual % expansion in gross advances | Healthy demand vs. dangerously loose underwriting |

## Composite Risk Scoring and K-Means Clustering

To rank and segment peer banks across all those metrics at once, Week 1 uses two complementary tools:
1. **Weighted Composite Risk Score (Domain-Driven):** Aligns metric directions and blends four pillars totaling $100\%$: **$35\%$ GNPA**, **$25\%$ CAR**, **$20\%$ PCR**, and **$20\%$ ROA**—transparently ranking banks from safest to riskiest.
2. **Unsupervised K-Means Clustering (Data-Driven):** Groups peer banks into **$k = 3$ clusters** across seven **standardized** features (`GNPA Ratio`, `NNPA Ratio`, `CAR`, `ROA`, `ROE`, `CASA Ratio`, `Credit Growth`). Standardization is essential so wide-ranging numbers do not drown out tiny-scale ratios like ROA in Euclidean distance.

Plotting the clusters along **GNPA vs. CAR** makes the real-world story jump off the page: a bank with high GNPA *plus* strong CAR still has armor to absorb shocks, whereas a thinly capitalized bank sits dangerously close to insolvency.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Maturity / Risk Transformation** | Converting short-term liquid deposits (bank liabilities) into longer-term illiquid, risky loans (bank assets) |
| **Structural Mismatch** | Loan tenure, disbursement, or repayment rhythm fights the borrower's cash-flow cycle |
| **Fixed vs. Floating Charge** | Fixed locks one named asset; floating covers changing inventory/receivables until default |
| **Adverse Selection vs. Moral Hazard** | *Pre-lending:* riskiest borrowers flock to high rates. *Post-lending:* borrowers take reckless risks expecting leniency |
| **Prime vs. Collateral Security** | Prime is the directly funded asset; collateral is extra security pledged on top |
| **SMA-0 / SMA-1 / SMA-2** | Pre-NPA buckets: $\le 30$, $31$–$60$, and $61$–$90$ days overdue (SMA-2 triggers CRILC & JLF) |
| **CRILC & JLF** | RBI large-credit registry stopping hidden defaults; consortium committee resolving SMA-2 accounts |
| **IRAC Norms** | RBI rules shifting NPAs to cash-basis income and forcing time-bound provisioning |
| **FITL / SDR / S4A** | Turning unpaid interest into a loan / taking $> 51\%$ equity / splitting sustainable vs. unsustainable debt |
| **Evergreening** | Disguised fresh loans/extensions used purely to reset the $90$-day NPA clock |
| **IBC (2016)** | Unified statutory, time-bound, creditor-driven insolvency and resolution framework |
| **GNPA / NNPA / PCR / CAR / CASA** | Gross bad-loan share / unprovisioned share / reserve coverage / capital-to-RWA cushion / cheap deposit share |

## If Asked in the Exam

1. **"Explain the four functional loan products and structural mismatch."**
   Contrast market segments vs. functional products; tabulate Term, Working Capital, Mortgage, and Consumer loans; cite the 5-input function and orthogonality of product vs. amount; mention the farmer harvest mismatch or dual-product retail split.
2. **"How do banks appraise credit and manage agreements before/after sanction?"**
   Start with asymmetric error costs (one default $\approx 50$ performing loans at $2\%$ margin) and adverse selection; cover the 5 Cs (plus CCC/PARTS/CAMPARI), 6-step appraisal, discretionary limits, loan agreement clauses (conditions precedent, reps & warranties, covenants, cure period), and the $70\%$ vs. $35\%$ recovery advantage of early monitoring.
3. **"Analyze early warning systems and Altman's Z-Score."**
   Pair the SMA $0/1/2$ ladder (CRILC/JLF) with leading qualitative EWS; quote $Z$, explain operating leverage on $X_3$, state cutoffs ($> 2.99$, $1.81$–$2.99$, $< 1.81$), and note its 3 blind spots (private, asset-light, emerging markets) plus ZETA, EMS, and ML alternatives.
4. **"Explain RBI IRAC norms, NPA triggers, provisioning, and restructuring."**
   Anchor on phantom profits under accrual accounting; list all 4 NPA triggers (including the 3 "out of order" OD/CC tests); distinguish Sub-standard/Doubtful/Loss, borrower-wise taint, security erosion ($< 50\%$ / $< 10\%$), write-off vs. waiver, cash-basis reversal, provisioning rates (EL vs. UL), the 3 viability tests (ROCE, DSCR, LLR), JLF ($75\%$ value AND $60\%$ count), loss-sharing, SDR/S4A, and anti-evergreening penalties.
5. **"How would you compare and segment peer banks quantitatively?"**
   Debunk raw default counts with GNPA; define NNPA, CAR (with RWA), PCR, ROA, ROE, CASA, Credit Growth; contrast the weighted composite score ($35/25/20/20$) with standardized $k=3$ K-Means clustering and explain why GNPA vs. CAR matters most.

## Common Traps to Avoid

- **Calling deposits assets and loans liabilities:** That is the household view, not the bank's balance sheet.
- **Confusing disbursement tranches with debt tranching:** Disbursement tranches pace *when* loan cash leaves; senior/junior tranches rank *who gets paid first* in insolvency.
- **Equating write-off with waiver:** Writing off removes a Loss loan from active assets for honest accounting; the borrower still legally owes the money.
- **Forgetting *both* JLF thresholds or *all* viability tests:** Passing $60\%$ lender count alone fails JLF without $75\%$ debt value; passing ROCE and DSCR fails restructuring if LLR misses $1.4$.
