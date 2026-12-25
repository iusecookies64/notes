> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How does a bank turn everyday public deposits into safe loans—from picking the right loan type and deciding who to trust, to spotting early trouble, handling 90-day bad loans under Reserve Bank of India (RBI) rules, and comparing whole banks?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 1 - Introduction to Banking, Credit Products and Legal Aspects.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: A Loan's Full Life Inside a Bank

Think of a bank as a middleman standing between people with spare cash (**depositors**) and people who need cash to build homes or run businesses (**borrowers**). A bank earns a thin slice of profit on every rupee it lends—which means even a few unpaid loans can wipe out profits from dozens of good ones.

Week 1 walks through the full life of a loan in four steps: how banking works and how to match the right loan product to the right borrower (`1.1`) → how banks judge applicants, lock in legal safeguards, and catch early warning signs (`1.2`) → what mandatory **RBI** (Reserve Bank of India) rules kick in when loans go unpaid past 90 days and how banks rescue struggling firms (`1.3`) → how analysts compare and group entire banks using risk ratios and machine learning (`1.4`).

```mermaid
flowchart LR
    A["1. Borrower Need"] --> B["2. Classify (Retail vs. Corporate)"]
    B --> C["3. Pick Loan Product"]
    C --> D["4. Credit Appraisal (5 Cs)"]
    D --> E["5. Loan Sanction & Legal Contract"]
    E --> F["6. Monitoring (SMA & EWS)"]
    F --> G["7. Repayment or Recovery / Restructuring"]
```

---

# 1.1 How Banking Works, Borrower Types & Matching the Right Loan

## The Banking Business Model

Commercial banking runs on **financial intermediation** (channeling money from savers to borrowers). Specifically, banks do **risk and maturity transformation**: they take small, short-term, easy-to-withdraw **deposits** (high **liquidity** — convertible to cash right away) and turn them into big, long-term, hard-to-reverse **loans** (such as 20-year home loans) that carry **repayment uncertainty**.

> [!note] Golden Accounting Rule: Always Think From the Bank's Side!
> - A **deposit** is a **liability** (debt owed *by* the bank, because the bank must give your cash back on demand).
> - A **loan** is an **asset** (something the bank *owns*, because it gives the bank the legal right to collect future **principal** [original amount lent] plus **interest** [fee for borrowing]).

A bank cannot lend out $100\%$ of the deposits it collects. Central-bank **statutory reserve requirements** (mandatory safety reserves held in cash or government bonds so depositors can withdraw anytime) mean collecting ₹100 in deposits might let the bank lend only ₹70—so funding a ₹1 crore loan can require gathering ₹1.2–1.5 crore in deposits! Because of this, every loan's interest rate must cover **three things**:
1. **Cost of funds** (interest paid to depositors).
2. **Operating overhead** (branches, staff salaries, and IT systems).
3. **Risk-adjusted margin** (expected losses from defaults plus fair profit for owners).

Because banks earn thin margins on huge borrowed funds, **credit risk**—the risk of **default** (a borrower failing to pay on time or in full)—is the #1 cause of bank **insolvency** (owing more than it owns) and **liquidation** (forced closure and fire-sale of assets). To earn sustainable **risk-adjusted returns** without hurting **portfolio quality** (overall health of all loans), a bank must tune **four levers** on every loan: **(1) Product Type**, **(2) Loan Amount (Quantum)**, **(3) Interest Rate (Pricing)**, and **(4) Repayment Tenure** (total lifespan of the loan).

## Retail vs. Corporate Borrowers

Before **underwriting** (evaluating risk, sizing, pricing, and approving a loan) and **sanctioning** (formally approving) credit, banks separate applicants into two worlds because their needs, repayment sources, risks, and checks are completely different:

| Feature | Retail Lending | Corporate Lending |
| :--- | :--- | :--- |
| **Who Borrows** | Individuals & households | Businesses & **conglomerates** (parent firms owning multiple companies) |
| **Loan Size** | Small **ticket sizes** (**granular** — millions of tiny loans) | Huge, concentrated **exposures** (big capital at risk per client) |
| **Repayment Source** | Personal salary / household income | Business **operating cash flows** (cash earned from core sales minus running costs) |
| **Product Setup** | Standardized, off-the-shelf templates | Customized, negotiated clause by clause |
| **How Evaluated** | Automated scorecards, pay slips, existing debts, **credit bureau** scores (e.g., **CIBIL** in India) | Human **due diligence** (deep fact-checking), **audited financial statements** (Income Statement, Balance Sheet, Cash Flow Statement), industry outlook, management quality, **collateral** (pledged assets) |
| **Monitoring** | Automated, portfolio-wide alerts | Dedicated analyst **high-touch** tracking |
| **Portfolio Effect** | High **diversification** (one default barely hurts) | Big per-deal revenue, but high **single-name concentration risk** (one giant corporate failure wipes out thousands of good retail loans!) |

## Matching the Right Functional Loan Product (Avoiding Structural Mismatch)

Banks report loans by **market segment** (housing, auto, gold, **SME** [Small & Medium Enterprises], agriculture — as seen in **investor presentations** by banks like SBI, which holds ~25% of India's banking system). For risk management, however, what matters is the **functional loan product**—how cash is **disbursed** (actually handed over, distinct from *sanction*, which is just approval), whether it is **secured** (backed by collateral) or **unsecured** (promise to pay only), and how it is repaid.

> [!warning] The Danger of Structural Mismatch
> A **structural mismatch** happens when a loan's timeline or repayment schedule clashes with how the borrower's asset actually earns cash!
> - Giving a shopkeeper a 10-year loan for 3-month seasonal **inventory** (goods to sell) wastes years of needless interest.
> - Giving a farmer a 3-month loan for a 10-year irrigation system forces repayment *before* crops grow—causing an avoidable default!

Banks use **four functional loan products** (ranging from lowest risk/long tenure/strong real-estate security in mortgages to highest risk/short tenure/unsecured consumer loans):

| Functional Product | What It Funds | Typical Tenure | Repayment & Legal Charge | Risk & Recourse Profile |
| :--- | :--- | :--- | :--- | :--- |
| **Term Loan** | **CapEx** (Capital Expenditure — long-lived assets like factories, machines, irrigation) | Medium–long ($3\text{–}10$ yrs; up to $20\text{–}30$ yrs for housing) | Fixed **amortizing** schedule (**EMIs** — Equated Monthly Installments slowly paying principal down to zero); released in milestone **disbursement tranches**; **fixed charge** (legal claim locked onto one specific asset) | Depends on **project viability**; missed EMI is an instant alarm |
| **Working Capital Loan** | **OpEx** (Operational Expenditure — wages, inventory, bridging unpaid supplier bills [**trade payables**] and unpaid customer bills [**trade receivables**]) | Short ($<1$ yr, renewed yearly) | **Revolving facility** (India: **Cash Credit [CC]** / **Overdraft [OD]**) — borrow up to a cap (**draw down**), pay interest only on what you use, repay from sales, re-borrow; **floating charge** (claim over shifting inventory/receivables that locks onto assets only upon default) | Depends on **business performance**; no fixed EMI, so analysts track stock & receivables cycles |
| **Mortgage Loan** | Buying property, or **collateral-led lending** (**Loan Against Property**, **Gold Loan**) | Long ($15\text{–}30$ yrs) | Amortizing EMIs | Backed by durable, **appreciating** (value-holding/rising) assets; **lowest risk & interest rate**; bank can seize & auction property |
| **Consumer Loan** | Personal spending (education, travel, vehicles, household needs) | Short–medium ($2\text{–}5$ yrs) | Fixed EMIs from personal salary | Often **unsecured**; **highest risk & rate**; weak **legal recourse** (slow court notices to garnish/attach salary) |

**The 5-Input Product Formula:**
$$
\text{Loan Product} = f(\text{Purpose},\ \text{Amount},\ \text{Cash-Flow Timing},\ \text{Repayment Tenure},\ \text{Available Collateral})
$$
Picking the right product automatically shapes **four downstream steps**: **(1) Appraisal** (checking **inventory turnover** [how fast stock sells] and **receivables ageing** [how old unpaid customer bills are] for working capital vs. **title deed verification** [confirming clean legal ownership] for mortgages), **(2) Risk-Based Pricing**, **(3) Fixed vs. Floating Collateral**, and **(4) Monitoring** (physical plant checks vs. monthly **stock statements** and **account turnover** checks showing real sales cash moving through the bank).

> [!warning] Classic Exam Myth: Loan Product $\neq$ Loan Size!
> Product type and loan amount are **independent (orthogonal)**. A ₹10 lakh truck loan and a ₹100 crore power-plant loan are *both* **Term Loans** (both fund long-lived CapEx). A ₹2 lakh shop line and a ₹50 crore factory line are *both* **Working Capital Loans** (both fund short-term OpEx).

**Two Practical Structuring Examples:**
1. **Commercial Farmer (₹30L drip irrigation, 10-yr economic life, ₹40L land, 2 harvests/yr):** CapEx need $\to$ **Term Loan**; set tenure conservatively at **7 years** (below 10-yr useful life); align repayments to **semi-annual post-harvest installments** (monthly EMIs would trigger false default between harvests!); take a **mortgage on the ₹40L land** (₹10L equity cushion lowers interest rate).
2. **Retail Store Expansion (₹10L split into ₹6L inventory + ₹4L 5-yr store renovations):** Putting all ₹10L into one product guarantees a mismatch! Use a **dual-product split**: a **₹6L revolving working capital loan** for stock + a **₹4L, 5-year term loan** for fixtures/renovations.

---

# 1.2 Credit Appraisal, Legal Safeguards & Early Warning Signals

## Why Screening Matters & The 5 Cs of Credit

Saying "yes" or "no" to a loan has wildly **asymmetric error costs**:
- **False Negative (rejecting a good borrower):** You only miss out on a thin ~2% profit.
- **False Positive (approving a bad borrower):** You can lose **100% of the principal** plus **accrued interest** (earned interest not yet paid in cash). At a $2\%$ net profit margin, **1 full default wipes out the profits of 50 good loans!**

Worse, banks face **information asymmetry** (borrowers know their hidden problems before the bank does) and **adverse selection** (the riskiest borrowers are the most desperate to borrow and accept high rates). Never rely blindly on collateral—a USD 5 million loan backed by over-appraised property and fake accounts can implode in six months!

Banks structure pre-loan judgment around the **5 Cs of Credit**:
1. **Character:** Integrity, honesty, **credit discipline** (past payment record), and *willingness* to repay.
2. **Capacity:** Cash flow or salary available to pay EMIs — **always the #1 (primary) repayment source!**
3. **Capital:** Owner's own **net worth / equity** put into the deal — a **loss-absorbing cushion**! *(Example: A ₹10 crore factory funded by ₹4 crore owner equity + ₹6 crore bank debt drops in value to ₹7 crore. The owner absorbs the ₹3 crore loss while the bank's ₹6 crore loan stays 100% protected!)*
4. **Collateral:** Pledged asset — strictly a **secondary (fallback)** safety net, never a replacement for Capacity or Character!
5. **Conditions:** The **macroeconomic** (economy, inflation, interest rates) and industry backdrop plus loan terms.

*(Global shorthand variants: **CCC** = Capital, Character, Capability; **PARTS** = Purpose, Amount, Repayment, Terms, Security; **CAMPARI** = Character, Ability, Means, Purpose, Amount, Repayment, **Insurance** [protecting assets/income from shocks].)*

Modern retail underwriting turns the 5 Cs into data: **Capital** = $10\%\text{–}15\%$ upfront down-payment **margin** *(note: here margin = buyer's upfront buffer, NOT profit margin!)*, **Character** = CIBIL score ($750\text{–}800$), **Capacity** = verified **Income Tax Returns (ITRs)** (gross income, deductions, taxable income) plugged into statistical **loan multiples** plus **worst-case stress tests**.

## The Six-Step Credit Analysis Process

1. **Build the Credit File:** Gather **antecedents** (background/legal history), bureau scores, past financials, and future cash projections.
2. **Project & Financial Appraisal:** Check **liquidity** (near-term cash), **leverage** (reliance on debt, measured via $\text{Debt-to-Equity} = \text{Total Debt} / \text{Owner's Equity}$ — e.g., $1.5\times$ means ₹1.50 of debt per ₹1.00 of equity), plus **sensitivity** and **worst-case scenario tests**.
3. **Qualitative Analysis:** Judge management skill and **governance quality** (honest books, clean oversight) — *hardest to measure, yet the #1 predictor of survival!*
4. **Due Diligence:** Physical factory/store visits, supplier/competitor checks, and hunting for **off-balance-sheet contingent liabilities** (hidden risks in footnotes like pending lawsuits or guarantees given to others).
5. **Risk Assessment:** Combine numbers + qualitative checks into an **internal risk rating**.
6. **Credit Memorandum Recommendation:** Recommend approve/reject with exact size, pricing, security, and rules (**covenants**).

**Structuring Instead of Plain Yes/No (Manufacturing USD 2M Example):** A factory wants a USD 2M working capital loan. Sales grew $20\%$ year-over-year (strong **Capacity**), Debt-to-Equity is $1.5\times$ (moderate **Capital**), *but* the owner defaulted on a personal loan 5 years ago (**Character** red flag). Instead of flatly approving or rejecting, the officer adds **3 safeguards**: (1) cap loan at **$70\%$ of collateral value** ($30\%$ safety haircut), (2) demand a **personal guarantee** (putting the owner's personal wealth on the hook), and (3) charge a **risk premium** (higher interest rate).

## Approval Governance, Legal Contracts & Post-Sanction Monitoring

To stop individual bias, banks enforce **discretionary lending limits**: Junior Officer (e.g., up to USD 500,000) $\to$ Senior Manager $\to$ **Credit Committee** $\to$ **Board of Directors**. Standardized loans often get fast **in-principle approvals** (conditional okay pending legal checks) from a **centralized underwriting hub**, followed by a **sanction letter** and binding **loan agreement** signed by borrower and **guarantors**.

**Key Clauses Inside a Loan Agreement:**
- **Commercial Terms & End-Use:** Exact rate, fees, repayment schedule, and strict rule on what the money may be spent on.
- **Security Package:** **Prime security** (the asset bought with the loan) + **collateral security** (extra pledged assets) + guarantees.
- **Conditions Precedent:** Must-do gates *before* cash is released (e.g., owner puts in upfront cash, clean title deed).
- **Representations & Warranties:** Written promises that financials are honest and no hidden lawsuits exist — lying is a legal breach even if EMIs are paid!
- **Covenants, Events of Default & Penal Clauses:** **Covenants** are ongoing tripwires (e.g., keep Debt-to-Equity $<1.5\times$). Crossing them triggers **Events of Default** (letting the bank freeze credit, call back the loan, or charge penalty interest).

**Case Study — Retail Chain USD 10M Expansion (USD 12M Real Estate Collateral, E-Commerce Headwinds):** Too big for one officer $\to$ escalates to **Credit Committee**. Collateral alone can't fix **structural headwinds** (permanent shift to online shopping), so the committee adds: (1) **USD 5M upfront owner equity** (Condition Precedent), (2) **Senior vs. Junior debt tranches** *(priority order in bankruptcy — senior gets paid first, junior absorbs first loss; different from stage-wise disbursement tranches!)*, and (3) an operational covenant requiring **same-store sales** (sales at stores open $\ge 1$ year) **not to fall more than $10\%$**.

**Appraisal vs. Administration:** *Appraisal* happens **before** sanction; *Administration* happens **after** disbursal. If quarterly numbers show Debt-to-Equity breaching a $1.5\times$ covenant (hitting $2.0\times$), the bank acts *before* a missed EMI: issue a **Notice of Default** $\to$ give a **30-day cure period** $\to$ demand fresh equity or restructure.

**Why Monitoring Saves Huge Money (The 35-Point Recovery Edge):**
Monitoring checks covenant compliance, spots early trouble, tracks portfolio risk, and projects reserves/capital (watching for **collateral value dilution** on big loans). Catching trouble early delivers a massive **recovery differential**:
- **Early structured turnaround:** recovers **$\approx 70\%$** (business and customers are still alive!).
- **Late forced liquidation:** recovers only **$\approx 35\%$** (assets sold at distress prices in court).

**RBI's Special Mention Account (SMA) Ladder (The 90-Day Countdown Before NPA):**
An account paid on time is **current**; missing a due date makes it **overdue/delinquent**; early pre-default strain is **incipient stress**:

| Stage | Overdue Window | What Happens |
| :--- | :--- | :--- |
| **SMA-0** | $1\text{–}30$ days (or incipient stress) | First warning; call borrower and inspect |
| **SMA-1** | $31\text{–}60$ days | Escalated trouble; active cash-flow review |
| **SMA-2** | $61\text{–}90$ days | Severe pre-default alarm; mandatory **CRILC** reporting (RBI central database stopping borrowers from hiding defaults across banks) + **Joint Lenders' Forum (JLF)** (co-lending **consortium** banks coordinate one plan instead of racing to seize assets) |
| **NPA** | **$>90$ days** | Formal **Non-Performing Asset** (Section 1.3!) |

Because missed payments show up *late* (**lagging indicator**), banks also track **leading operational Early Warning Signals (EWS)**: repeated CC/OD limit breaches or stagnant balances, bounced cheques, falling sales/capacity utilization or **customer clawbacks** (quality rejections/refunds), piling/ageing inventory & unpaid bills, **diversion of funds** (spending loan money elsewhere), late monthly stock statements, unpaid **statutory dues** (GST, income tax, employee provident fund / EPF), and AI/ML checks on bank statements before EMI debit dates.

## Predicting Bankruptcy: Altman's Z-Score & Modern Tools

Built in the 1960s on **listed (publicly traded) manufacturing companies**, **Altman's Z-Score** predicts bankruptcy 2 years ahead with ~80% accuracy:
$$
Z = 1.2X_1 + 1.4X_2 + 3.3X_3 + 0.6X_4 + 1.0X_5
$$
- $X_1 = \text{Working Capital} / \text{Total Assets}$ (short-term cash cushion: current assets minus current liabilities).
- $X_2 = \text{Retained Earnings} / \text{Total Assets}$ (lifetime reinvested profits & maturity).
- $X_3 = \text{EBIT} / \text{Total Assets}$ (**operating profit** before interest & taxes — carries the **biggest weight, $3.3$**, because high fixed factory costs create **operating leverage**: e.g., with USD 100 sales, USD 40 variable cost, USD 45 fixed cost [EBIT = USD 15], just a $10\%$ sales drop slashes EBIT by **$40\%$** to USD 9!).
- $X_4 = \text{Market Value of Equity} / \text{Book Value of Debt}$ (stock-market solvency cushion).
- $X_5 = \text{Sales} / \text{Total Assets}$ (how efficiently assets generate revenue).

**Risk Zones:** **$Z > 2.99$** = Safe (Green) | **$1.81 \le Z \le 2.99$** = Grey (Watch Closely) | **$Z < 1.81$** = Distress (High Bankruptcy Risk).
*(Worked check: Assets USD 10M, WC 2M, RE 1.5M, EBIT 1.2M, Mkt Equity 5M, Debt 4M, Sales 15M $\to X_1=0.20, X_2=0.15, X_3=0.12, X_4=1.25, X_5=1.50 \to Z = 0.24 + 0.21 + 0.396 + 0.75 + 1.50 = \mathbf{3.096} > 2.99 \to$ **Safe Zone**!)*

**Limits & Modern Upgrades:** Original Z-Score fails on **(1) private firms** (no stock price for $X_4$), **(2) asset-light tech/service firms**, and **(3) emerging markets** (different debt norms). Upgrades include **ZETA Score** (non-manufacturers, 3–5 yr warning), **EMS** (Emerging Market Scoring), and ML models (**CART** decision trees, **Neural Networks**).

**Integrated Monitoring & Workout Triage:** Combine 4 streams (**SMA status + Operational EWS + Z-Score/ML trends + Covenant checks**) to catch silent decay even while EMIs are paid! Once a loan is confirmed **impaired**, a specialist **Workout Function** (lawyers, valuers, financial analysts) compares options by **NPV** (Net Present Value — translating future cash recoveries into today's rupees): choose **Restructuring** if distress is *temporary* and the business is viable, or **Recovery** if distress is *structural* (obsolete business or fraud).

---

# 1.3 RBI's IRAC Rules, Provisioning & Restructuring Bad Loans

## Non-Performing Assets (NPAs) & Why Accrual Rules Stop

Under ordinary **accrual accounting**, businesses count interest as "earned" on the calendar even if zero cash arrives. For a bank, booking ₹10 fake interest on a dead ₹100 loan creates **phantom profits**—causing the bank to pay real cash taxes, bonuses, and dividends out of thin air and draining depositor safety! RBI stops this with **IRAC Norms** (*Income Recognition and Asset Classification*).

**When Does a Loan Become an NPA?**
1. **Term Loans:** Interest or principal overdue **$>90$ days**.
2. **Bills Purchased / Discounted:** Unpaid **$>90$ days** past due date *(a **trade bill** is a formal written payment promise from a buyer—due right away [**demand bill** $\to$ purchased] or in 30–90 days [**usance bill** $\to$ discounted upfront by bank for a fee])*.
3. **Overdraft / Cash Credit (OD/CC):** **"Out of order" for 90 days** — meaning **(a)** balance stays above **sanctioned limit** or monthly **drawing power (DP)** (limit backed by verified stock) for 90 straight days (e.g., unpaid interest pushes ₹9.90L debt over ₹10L limit, or shrinking stock cuts DP), **OR (b)** zero repayments (**credits**) arrive for 90 days, **OR (c)** total credits over 90 days don't even cover interest charged (**debits**).
4. **Agricultural Crop Loans:** Overdue **2 crop seasons** (short-duration crops $\le 1$ yr, like rice/wheat) or **1 crop season** (long-duration crops $>1$ yr, like sugarcane).

**The Three NPA Tiers (Strict Escalation Ladder):**
1. **Sub-standard:** NPA for **$\le 12$ months** (clear credit weaknesses).
2. **Doubtful:** Stuck in Sub-standard for **$>12$ months** (full recovery highly unlikely).
3. **Loss:** Declared **uncollectible** by bank, auditors, or RBI inspectors (negligible scrap/**salvage value**).

> [!warning] Anti-Manipulation Rules & Crucial Distinctions
> - **Write-Off $\neq$ Debt Waiver!** Removing a Loss loan from the balance sheet is purely an accounting clean-up—the borrower is **still 100% legally liable**, and the bank keeps chasing recovery in court!
> - **Borrower-Wise (Not Loan-Wise):** If *one* loan of a borrower turns NPA, *all* their loans at that bank turn NPA!
> - **Accelerated Security Erosion:** If **realizable collateral value** (actual cash you could sell it for today) drops **$<50\%$**, the loan jumps straight to **Doubtful**; if **$<10\%$**, straight to **Loss**!
> - **Special Carve-Outs:** Minor admin delays (within RBI grace) and approved construction **interest moratoriums** (planned payment pauses before a factory opens) do *not* trigger NPA. **Government-guaranteed loans** turn NPA for classification/provisioning only if the government **repudiates** (rejects) the guarantee claim—though cash-basis income starts immediately upon default.

## Income Reversal & Mandatory Provisioning

Once NPA hits: **(1) Income flips from accrual to strict cash basis** (count interest ONLY when cash lands!), and **all past unpaid accrued interest & fees must be reversed** out of profit! **(2) Mandatory Provisions** (profit set aside as a safety reserve against expected losses) escalate sharply:

| Asset Tier | Sub-Category | RBI Minimum Provision |
| :--- | :--- | :---: |
| **Standard** | Healthy loans (sector-based: low for agri/SME, high for commercial real estate) | **$0.25\%\text{–}1.0\%$** *(general reserve)* |
| **Sub-standard** | Secured / Unsecured *(Escrow-backed infrastructure: $20\%$)* | **$15\%$** / **$25\%$** |
| **Doubtful** | Unsecured slice *(always!)* | **$100\%$** |
| **Doubtful** | Secured slice: $\le 1$ yr / $1\text{–}3$ yrs / $>3$ yrs in Doubtful | **$25\%$** / **$40\%$** / **$100\%$** |
| **Loss** | Entire balance | **$100\%$** or write off |

*(Note: **Escrow-backed infrastructure** means project revenue like highway tolls flows into a lender-locked **escrow account** paying the bank first.)*
**Worked Provisioning Example (₹1 crore Doubtful for 2 years; ₹60L secured, ₹40L unsecured):**
- Unsecured ₹40L $\times 100\% = \text{₹}40\text{L}$
- Secured ₹60L $\times 40\%$ *(1–3 yr bracket)* $= \text{₹}24\text{L}$
- **Total Mandatory Provision = ₹64 lakh!**

If RBI audits catch under-provisioning, instant catch-up charges crush profits, slash the **Capital Adequacy Ratio (CAR)**, and trigger rating downgrades that raise the bank's borrowing costs. *(Quant link: **Provisions** cover routine **Expected Losses [EL]**; bank **Capital** absorbs rare crisis **Unexpected Losses [UL]**!)*

## Loan Restructuring, Viability Tests & Multi-Lender Resolution

**Restructuring** means giving a *targeted individual concession* (longer tenure, smaller EMIs, lower rate) to a *distressed* borrower—distinct from routine economy-wide rate cuts. To stop **moral hazard** (borrowers slacking off expecting bailouts), **wilful defaulters** (those who *can* pay but refuse or siphon funds) and **fraudsters** are strictly banned!

**RBI's 3 Mandatory Viability Benchmarks (Must Pass ALL Three!):**
1. **$\text{ROCE} > \text{5-Year G-Sec Yield} + 2\%$** (Return on $\text{Debt} + \text{Equity}$ must beat risk-free government bond yield plus $2\%$ hurdle).
2. **$\text{DSCR} = \dfrac{\text{Annual Operating Cash Flow}}{\text{Annual Debt Service (Principal + Interest)}} > 1.25$** (at least a $25\%$ cash cushion).
3. **$\text{LLR}$ (Loan Life Ratio) $\ge 1.4$** (prevents stretching loan life past asset useful life).

**Worked Viability Example:** A firm has ₹85 cr debt + ₹20 cr equity (= ₹105 cr capital employed), projected ₹12 cr cash flow, ₹9 cr annual debt service, 12-yr extended loan vs. 15-yr remaining asset life, and $6\%$ G-Sec yield:
- $\text{ROCE} = 12/105 = 11.43\% > 8\%$ (**Pass**) | $\text{DSCR} = 12/9 = 1.33 > 1.25$ (**Pass**) | $\text{LLR} = 12/15 = 0.80 < 1.4$ *(even $15/12 = 1.25 < 1.4$)* (**FAIL!**).
- **Verdict:** Reject as structured! Demand fresh cash from **promoters** (founding owners), shorten tenure, or start recovery.

**Multi-Bank Resolution Evolution:** Pre-2008 messy one-on-one talks $\to$ 2008–2018 RBI schemes (**JLF**, **CDR**, **SDR**, **S4A**) $\to$ Post-2016/2018 **IBC 2016** (*Insolvency and Bankruptcy Code* — fast, creditor-led legal resolution). Enduring core principles: **collective action, strict viability checks, and promoters taking the first loss**.

- **JLF & Double-Threshold Rule:** Triggered at SMA-2; banks get **30 days** to pick a **Corrective Action Plan (CAP)** (**Rectification**, **Restructuring**, or **Recovery**) + **30 days** to finalize it. To beat the **holdout problem** (one small stubborn bank blocking everyone), a plan legally binds *all* lenders under an **Inter-Creditor Agreement (ICA)** + **standstill clause** (pausing unilateral lawsuits) ONLY if approved by:
  $$
  \ge 75\% \text{ of debt by value} \quad \text{AND} \quad \ge 60\% \text{ of lenders by count}
  $$
  *(5-Bank Example: Bank A 40%, B 35%, C 15%, D+E 10%. Round 1 [A+C]: 55% value, 40% count $\to$ fails. Round 2 [A+C+D+E]: 80% count passes, but 65% value fails because B holds a 35% veto! Round 3 [B gets asset security & joins]: 100% both $\to$ binding!)*
- **Relief Tools & Escalation:** **FITL** (Funded Interest Term Loan — turning unpaid interest into a new loan), **Debt-to-Equity conversion**, **Loss-Sharing Principle** (promoters lose first via cash infusion or **equity dilution** before banks take a **haircut** [permanent partial write-off]), **SDR** (banks convert debt into $>51\%$ equity to fire management), and **S4A** (splitting debt into a **sustainable** cash-serviced slice and an **unsustainable** equity/quasi-equity slice).
- **Anti-Evergreening:** **Evergreening** = secretly giving a borrower fresh loans to pay overdue interest and reset the 90-day clock. RBI hits hiding banks with **accelerated provisioning & capital write-downs**, and hits **non-cooperative borrowers** (stalling/hiding records) with mandatory higher provisioning!

---

# 1.4 Comparing Whole Banks: Risk Ratios & K-Means Clustering

In regulated banking, "black-box" machine learning fails audits—models must stay **interpretable** and tied to banking economics.

> [!warning] Never Compare Banks by Raw Count of Defaults!
> Suppose **Bank A** has 5 defaulted corporate loans of ₹2 crore each (**₹10 crore** bad), while **Bank B** has 10 defaulted credit cards of ₹1 lakh each (**₹10 lakh** bad). Raw counts make Bank B look twice as risky, even though Bank A has **$100\times$ more money at risk!** Always normalize by total loans (**advances**) using **Gross NPA Ratio** (`Gross NPAs / Gross Advances`).

**Eight Core Bank-Level Ratios:**

| Ratio | Plain-English Meaning | Healthy Direction |
| :--- | :--- | :---: |
| **GNPA** *(Gross NPA Ratio)* | Total bad loans $\div$ total gross loans (raw credit stress) | Lower is better |
| **NNPA** *(Net NPA Ratio)* | Bad loans *left unprovisioned* $\div$ net loans | Lower is better |
| **CAR** *(Capital Adequacy Ratio)* | Bank's own equity cushion $\div$ **Risk-Weighted Assets** (absorbs Unexpected Losses) | Higher is better |
| **PCR** *(Provision Coverage Ratio)* | Provisions $\div$ Gross NPAs (how much expected bad debt is already set aside) | Higher is better |
| **ROA** *(Return on Assets)* | Net profit $\div$ total assets (core earning power to build buffers) | Higher is better |
| **ROE** *(Return on Equity)* | Net profit $\div$ owners' equity (return for shareholders) | Higher is better |
| **CASA Ratio** | Cheap **Current** ($0\%$ interest) + **Savings** deposits $\div$ total deposits (lowers funding cost!) | Higher is better |
| **Credit Growth** | Yearly $\%$ growth in loans (steady = healthy; super-fast = reckless lending risk!) | Balanced is best |

**Two Ways to Rank & Group Peer Banks:**
1. **Weighted Composite Risk Score (Domain-Driven):** Aligns all directions and blends 4 pillars: **$35\%$ GNPA + $25\%$ CAR + $20\%$ PCR + $20\%$ ROA**.
2. **Unsupervised K-Means Clustering ($k = 3$, Data-Driven):** Groups banks using 7 **standardized** features (`GNPA, NNPA, CAR, ROA, ROE, CASA, Credit Growth`) so huge-scale numbers don't drown out small-scale ratios like ROA. Plotting clusters on **GNPA vs. CAR** instantly flags fragile banks (high bad loans + thin capital cushion) vs. resilient banks!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Maturity Transformation** | Turning short-term, withdrawable deposits (bank liabilities) into long-term loans (bank assets). |
| **Structural Mismatch** | Loan schedule clashes with asset cash-flow life (e.g., 3-month loan for a 10-yr machine). |
| **Fixed vs. Floating Charge** | Legal claim locked onto one specific asset (Term Loan) vs. shifting pool of stock/bills (Working Capital). |
| **5 Cs of Credit** | Character (honesty), Capacity (cash flow — #1!), Capital (owner cushion), Collateral (#2 backup!), Conditions. |
| **Adverse Selection / Moral Hazard** | Riskiest people apply *before* loan / borrowers slack off expecting leniency *after* loan. |
| **Conditions Precedent / Covenants** | Pre-cash release gates / ongoing financial rules acting as early tripwires after disbursal. |
| **SMA-0 / SMA-1 / SMA-2** | Pre-NPA warning zones: 1–30, 31–60, and 61–90 days overdue (SMA-2 triggers CRILC & JLF). |
| **Altman's Z-Score** | 5-ratio formula ($X_3$ EBIT/Assets weighted heaviest at 3.3) predicting listed-manufacturer bankruptcy. |
| **IRAC Norms & NPA** | RBI rules flipping >90-day bad loans (or OD/CC "out of order") from accrual to cash income + mandatory provisions. |
| **Write-Off vs. Waiver** | Accounting clean-up (legal claim stays 100% alive!) vs. legally forgiving the debt. |
| **JLF Binding Rule & ICA** | $\ge 75\%$ debt value AND $\ge 60\%$ lender count forces holdouts into one plan + pauses lawsuits (**standstill**). |
| **Evergreening / Haircut** | Giving sneaky fresh loans to pay old interest / lender permanently accepting less than 100% principal. |
| **GNPA / CAR / PCR / CASA** | Bad-loan % / owner safety cushion vs. risky assets / reserve % of bad loans / cheap deposit share. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain structural mismatch and how banks match functional loan products to borrower needs."** — Define mismatch (repayment calendar clashing with asset life), contrast the 4 products (**Term Loan** [CapEx, EMIs, fixed charge], **Working Capital** [OpEx, revolving CC/OD, floating charge], **Mortgage** [long-term appreciating collateral, lowest risk], **Consumer** [often unsecured, highest risk]), state the 5-input formula, emphasize **product $\neq$ size**, and cite the **farmer** (7-yr semi-annual harvest term loan) or **₹10L retail split** (₹6L WC + ₹4L term loan).
2. **"Why do banks use the 5 Cs, 6-step appraisal, and legal covenants instead of relying on collateral?"** — Cite **asymmetric error costs** (at 2% margin, 1 default wipes out 50 good loans) plus **adverse selection**. Stress **Capacity** (cash flow) = primary source, **Capital** = equity cushion, **Collateral** = secondary fallback. Walk through the 6 steps (highlight governance quality as most decisive) and show how covenants + conditions precedent + priority tranches structure deals safely (e.g., USD 10M retail chain under e-commerce headwinds).
3. **"How do post-sanction monitoring, SMA buckets, EWS, and Altman's Z-Score improve recovery?"** — Quote the **35-point recovery edge** (~70% early turnaround vs. ~35% late liquidation). Walk through **SMA-0/1/2** (with **CRILC** & **JLF** at SMA-2), leading operational **EWS** (bounced cheques, late stock statements, unpaid GST/EPF), and **Altman's Z-Score** ($>2.99$ Safe, $1.81\text{–}2.99$ Grey, $<1.81$ Distress; $X_3$ weighted 3.3 for operating leverage; limits for private/tech/emerging firms $\to$ ZETA/EMS/ML).
4. **"Explain RBI's IRAC NPA triggers, income reversal, provisioning ladder, and restructuring rules."** — List the 4 NPA triggers (Term/Bills >90d, OD/CC out of order 90d, Crop 2 short/1 long seasons), borrower-wise rule, accelerated security-erosion downgrades (<50% Doubtful, <10% Loss), accrual-to-cash switch + interest reversal, provisioning rates (15%/25% Sub-standard; 100% unsecured + 25/40/100% secured Doubtful), and **Write-off $\neq$ Waiver**. For restructuring: ban wilful defaulters, pass all 3 viability tests ($\text{ROCE} > \text{G-Sec}+2\%$, $\text{DSCR}>1.25$, $\text{LLR}\ge 1.4$), use JLF ($\ge 75\%$ value & $\ge 60\%$ count), promoter-first loss-sharing, and SDR/S4A.
5. **"Why are raw default counts misleading when comparing banks, and how do ratios + K-Means fix this?"** — Give the ₹10 cr (5 corporate defaults) vs. ₹10L (10 card defaults) proof favoring **GNPA**. Explain the 8 bank ratios (GNPA, NNPA, CAR, PCR, ROA, ROE, CASA, Credit Growth), the domain-driven **Weighted Composite Score** ($35\%$ GNPA, $25\%$ CAR, $20\%$ PCR, $20\%$ ROA), and **standardized K-Means ($k=3$)** plotted on GNPA vs. CAR to spot thinly capitalized vulnerable banks.
