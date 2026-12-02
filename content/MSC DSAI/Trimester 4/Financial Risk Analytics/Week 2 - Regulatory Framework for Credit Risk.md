# 2.1 Overview and Historical Evolution of the Basel Framework

## Why Banks Need Capital Regulation

Think for a moment about what makes banking unlike almost any other industry in the world. When an ordinary manufacturing or technology company operates, a substantial share of its assets is funded by its own shareholders' equity. A commercial bank, by contrast, routinely runs on roughly $10\%$ of its own money and $90\%$ of other people's money—primarily customer deposits and wholesale borrowings. That extreme leverage is not an accident; it is the very essence of financial intermediation. Banks collect deposits from savers and channel them into productive loans across the economy, enabling specialization and economic growth. Yet this business model creates a sharp structural tension: if banks lend only to the safest possible borrowers, they earn minimal interest and starve productive enterprises of credit; if they chase high-yield, speculative borrowers unchecked, a wave of defaults can wipe out the bank's thin equity cushion, leaving depositors exposed and threatening a **bank run** that can paralyze the broader financial system.

Traditional reserve rules—such as India's **Cash Reserve Ratio (CRR)** (holding a fraction of deposits as cash) and **Statutory Liquidity Ratio (SLR)** (holding a fraction in government securities)—help restrain how much of every ₹100 of deposits can be lent out. Even so, reserves only govern how *other people's money* is allocated; they do not force the bank to put enough of its *own* money on the line. That is where **capital adequacy** enters the picture. By mandating that a bank back its lending with a minimum share of its own funds (share capital and retained profits), regulators create "skin in the game," introducing healthy friction that encourages prudent underwriting and cushions depositors against unexpected shocks.

Before 1988, however, there was no shared international standard for measuring how much capital a bank needed. Relying on raw balance sheet size created two severe blind spots. The first is the **Parity Paradox**: imagine two banks operating in different countries, each holding ₹1,000 crore in total assets. On an unweighted balance sheet they look identically safe—yet Bank A holds its entire ₹1,000 crore in ultra-safe domestic government bonds, while Bank B has lent its entire ₹1,000 crore in unsecured loans to financially weak corporations. Measuring raw asset size alone hides this chasm in risk, especially as cross-border lending and derivatives markets expanded rapidly.

The second blind spot was a dangerous race to the bottom driven by **regulatory arbitrage**.

> [!abstract] Definition: Regulatory Arbitrage
> Regulatory arbitrage occurs when financial institutions exploit differences or loopholes across regulatory regimes—such as migrating risky lending to jurisdictions with weaker capital standards, or shifting exposures off balance sheet into unregulated shadow banking entities—to hold less capital and gain a competitive cost advantage without reducing true economic risk.

When loosely regulated countries allowed their banks to hold very little capital against risky loans, those banks could undercut better-regulated rivals with cheaper credit and expand aggressively, building hidden pockets of systemic risk across global financial networks. The breaking point arrived in **1974**, when a series of high-profile cross-border bank failures—including the sudden collapse of a bank in Germany—triggered immediate liquidity freezes across international borders and proved that no national supervisor could contain global contagion alone. In response, the central bank governors of the major industrial economies convened at the **Bank for International Settlements (BIS)** in Basel, Switzerland, and established the **Basel Committee on Banking Supervision (BCBS)**. Its founding mission was straightforward: establish common minimum capital standards so that no bank could gain an unfair competitive edge by operating from a weak regulatory haven.

## Basel I (1988 Accord): The First Global Floor

Fourteen years after the Committee's formation, it published its landmark **1988 Basel Accord**, known as **Basel I**. Rather than judging a bank's safety by raw total assets, Basel I introduced two foundational ideas that still anchor banking regulation today: **Risk-Weighted Assets (RWA)** and the **Cooke Ratio**.

> [!abstract] Definition: Risk-Weighted Assets (RWA) and the Cooke Ratio
> Under Basel I, every balance sheet exposure is scaled by a regulator-prescribed risk weight reflecting its broad risk category:
> $$
> \text{RWA} = \sum_{i} \left(\text{Risk Weight}_i \times \text{Exposure Amount}_i\right)
> $$
> The **Cooke Ratio** requires a bank's total regulatory capital to equal at least $8\%$ of its total risk-weighted assets:
> $$
> \frac{\text{Total Capital}}{\text{RWA}} \ge 8\%
> $$

In plain terms, Basel I stopped treating a rupee of government bonds the same as a rupee of corporate debt. It sorted bank exposures into four simple, fixed risk-weight buckets:

| Asset Category (Basel I) | Fixed Risk Weight |
| :--- | :---: |
| Domestic / OECD sovereign government bonds | $0\%$ |
| Claims on stable OECD banks | $20\%$ |
| Residential mortgages | $50\%$ |
| Standard corporate loans | $100\%$ |

Let us trace how this calculation works on a concrete portfolio.

> [!example] Example: Computing RWA and Capital Under Basel I
> A bank holds a portfolio consisting of three assets: ₹100 crore in standard corporate loans, ₹10 crore in government bonds, and ₹50 crore in residential mortgages. Using the Basel I fixed risk weights and the $8\%$ Cooke Ratio, calculate the bank's total Risk-Weighted Assets ($\text{RWA}$) and its minimum required capital.

**Solution:**
We multiply each asset's face value by its prescribed Basel I risk weight ($100\%$ for corporate loans, $0\%$ for government bonds, and $50\%$ for residential mortgages) and sum the results:
$$
\begin{aligned}
\text{RWA} &= (1.00 \times 100) + (0.00 \times 10) + (0.50 \times 50) \\
           &= 100 + 0 + 25 = 125\text{ crore}
\end{aligned}
$$
Although the bank's raw asset base is ₹160 crore, its risk-weighted asset base is ₹125 crore because government bonds carry zero risk weight and mortgages are weighted at half value. Applying the $8\%$ Cooke Ratio gives the minimum required regulatory capital:
$$
\text{Capital Required} = 8\% \times 125 = 10\text{ crore}
$$
Thus, the bank must hold at least ₹10 crore in capital against this portfolio. $\blacksquare$

While Basel I succeeded in creating the first global capital floor, its greatest strength—simplicity—quickly became its fatal flaw. Because all corporate exposures carried an identical $100\%$ risk weight regardless of borrower quality, a loan to a rock-solid $\text{AAA}$-rated multinational corporation required the exact same capital charge as a loan to a highly speculative $\text{B}$-rated startup. Basel I also ignored portfolio diversification and borrower concentration. Think about the perverse incentive this created: if two loans consume the exact same ₹8 crore of capital per ₹100 crore lent, why settle for the low interest margin of a safe $\text{AAA}$ borrower? Banks responded by unloading safe, low-yielding corporate loans and loading up on high-yield, high-risk borrowers inside the same $100\%$ weight bucket—a classic form of within-bucket regulatory arbitrage that exposed the banking system to severe credit risk.

## Basel II (2004): Risk Sensitivity and the Three Pillars

Published in **2004**, **Basel II** sought to repair Basel I's crudeness by aligning required capital directly with actual credit quality and expanding oversight beyond a single ratio. It replaced the one-dimensional capital rule with a comprehensive **Three-Pillar Architecture**:

1. **Pillar 1 — Minimum Capital Requirements:** Expanded the explicit capital charge beyond **credit risk** and **market risk** to include a new charge for **operational risk**. For credit risk, it replaced flat asset weights with two risk-sensitive methodologies: the **Standardised Approach (SA)**, which maps external credit ratings to granular risk weights (for instance, dropping an $\text{AAA}$-rated corporate's risk weight from $100\%$ down to $20\%$ and freeing up capital for productive lending), and the **Internal Ratings-Based (IRB) Approach**, which permits sophisticated, regulator-approved banks to use their own statistical risk models.
2. **Pillar 2 — Supervisory Review:** Empowered regulators to go beyond mechanical ratio checks, inspect a bank's internal risk-management governance and capital planning processes, and demand additional capital buffers where risks were not adequately captured under Pillar 1.
3. **Pillar 3 — Market Discipline:** Mandated structured public disclosures of risk exposures, capital adequacy, and modelling assumptions so that investors, counterparties, and depositors could independently evaluate a bank's soundness.

For a few years, Basel II looked like a major leap forward—until the **2007–2009 Global Financial Crisis** shattered that illusion. Banks that appeared comfortably well-capitalised on paper—reporting capital ratios well above $8\%$—collapsed or required massive public bailouts within months. Why? The crisis exposed four catastrophic blind spots in Basel II:

- **Flawed Risk Models and Ratings:** Complex, high-risk mortgage-backed securities (MBS) had been stamped with $\text{AAA}$ ratings, keeping their risk weights and capital charges deceptively low.
- **Poor Capital Quality:** Much of what counted as regulatory capital consisted of hybrid or debt-like instruments that could not actually absorb losses while a bank remained an active going concern.
- **Excessive Leverage:** By relying heavily on optimistic risk weights, banks built gigantic balance sheets atop razor-thin slices of genuine equity.
- **Absence of Liquidity Safeguards:** Banks depended heavily on short-term wholesale funding. When market panic struck, overnight funding evaporated, proving that even a bank that looks solvent on paper will fail instantly if it runs out of cash.

The overriding lesson of 2008 was unmistakable: **capital quantity is meaningless without capital quality and liquidity.**

## Basel III (2010 Onwards): Multi-Layered Micro- and Macroprudential Reforms

Finalised in **2010** and phased in across the 2010s (with subsequent post-crisis finalisation reforms), **Basel III** did not discard Basel II's Three Pillars; instead, it built a reinforced, multi-layered fortress around them. Crucially, Basel III strengthened **microprudential** regulation (making individual banks safer) while adding a **macroprudential** overlay (containing system-wide risk build-up and procyclicality across the entire financial network).

Let us unpack every major component of the Basel III reform package across its pillars and liquidity framework:

- **Pillar 1 — Capital Quality, Buffers, and Non-Viability:**
  - Raised minimum **Common Equity Tier 1 ($\text{CET1}$)** to $4.5\%$ of $\text{RWA}$ (after regulatory deductions), emphasizing loss-absorbing common equity.
  - Added a permanent **Capital Conservation Buffer (CCB)** of $2.5\%$ $\text{RWA}$ in common equity (bringing effective $\text{CET1}$ to $7\%$), with automatic restrictions on discretionary distributions if breached.
  - Added a macroprudential **Countercyclical Capital Buffer (CCyB)** of $0\%$–$2.5\%$ $\text{RWA}$ in common equity during periods of excessive credit growth.
  - Introduced **capital loss absorption at the Point of Non-Viability (PONV)**, requiring capital instruments to be written off or converted into common shares if a bank is judged non-viable—reducing moral hazard by forcing private investors rather than taxpayers to share in crisis resolution.
- **Pillar 1 — Enhanced Risk Coverage:**
  - Revised standardised approaches for **credit risk**, **market risk**, **credit valuation adjustment (CVA) risk**, and **operational risk** to achieve stronger risk-sensitivity and cross-bank comparability.
  - Imposed **constraints on internal models** to curb unwarranted variability in $\text{RWA}$ across banks holding similar portfolios.
  - Strengthened **Counterparty Credit Risk (CCR)** via tighter exposure measurement, capital incentives to clear derivatives through **Central Counterparties (CCPs)**, a new standardised approach, and higher capital charges for inter-financial sector exposures.
  - Reformed **securitisations** by reducing mechanical reliance on external credit ratings, simplifying and limiting the number of capital approaches, and raising capital charges on riskier tranches.
  - Established dedicated capital requirements for exposures to **CCPs** and **equity investments in funds**.
  - Introduced a **revised output floor**, tied to Basel III standardised approaches, capping the regulatory capital relief that an internal-model bank can obtain relative to standardised rules.
- **Pillar 1 — Containing Leverage:** Introduced a non-risk-based **Leverage Ratio** (covering both on- and off-balance-sheet exposures, global minimum $3\%$) as a simple, model-free backstop against balance sheet overexpansion.
- **Pillar 2 — Risk Management, Supervision, and IRRBB:** Expanded supervisory expectations around firm-wide governance, off-balance-sheet and securitisation risks, sound compensation practices, valuation practices, stress testing, corporate governance, and supervisory colleges. It also issued comprehensive guidance on **Interest Rate Risk in the Banking Book (IRRBB)**, featuring enhanced disclosures, a stricter outlier-bank threshold, and an updated standardised approach.
- **Pillar 3 — Revised Market Discipline:** Consolidated and enhanced disclosure standards across all Basel reforms and introduced a **standardised dashboard of key prudential metrics** to improve comparability.
- **Global Liquidity Standards and Supervisory Monitoring:** Established the **Liquidity Coverage Ratio (LCR)** for 30-day stress survival and the **Net Stable Funding Ratio (NSFR)** for long-term structural funding balance, anchored by the Committee's 2008 *Principles for Sound Liquidity Risk Management and Supervision* and a common set of intraday and longer-term supervisory monitoring metrics.
- **Systemically Important Banks (SIBs) and Large Exposures:** Established quantitative and qualitative methodologies to identify **Global Systemically Important Banks (G-SIBs)** and principles for **Domestic Systemically Important Banks (D-SIBs)**, requiring them to hold **Higher Loss Absorbency (HLA)** capital surcharges. Alongside this, a **Large Exposures regime** limits concentrated exposures and interlinkages across financial institutions.

| Feature | Basel I (1988) | Basel II (2004) | Basel III (2010 & Reforms) |
| :--- | :--- | :--- | :--- |
| **Core Focus** | First global credit capital floor | Risk-sensitive capital & 3 pillars | Capital quality, macroprudential buffers, leverage, liquidity, systemic risk |
| **Credit Risk Weights** | Crude fixed weights ($0\%, 20\%, 50\%, 100\%$) | External ratings (SA) or internal models (IRB) | Revised SA, constrained IRB, output floor, reformed securitisation/CCR |
| **Risks Covered** | Credit risk (later market risk) | Credit, market, and operational risk | Credit, market, operational, CVA, CCR, IRRBB, liquidity, systemic risk |
| **Capital Quality & Buffers** | $8\%$ total capital (Cooke Ratio) | $8\%$ total capital; weak equity definition | $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, Total $\ge 8\%$ + CCB ($2.5\%$) + CCyB ($0$–$2.5\%$) + PONV |
| **Non-Risk Backstop & Liquidity** | None | None | Leverage Ratio ($\ge 3\%$), LCR (30-day), NSFR (1-year) |
| **Systemic Oversight** | None | Microprudential focus | G-SIB / D-SIB surcharges & Large Exposures regime |

> [!warning] Regulation Is an Ongoing Game of Cat and Mouse
> A common misconception is that Basel III permanently solved banking risk. In reality, three structural limitations persist:
> 1. **Historical Lag:** Risk weights are not immutable laws of physics; they are regulatory judgements calibrated on past data that can lag rapid economic shifts.
> 2. **Shadow Banking Arbitrage:** Tightening rules on regulated banks incentivises risky lending to migrate off balance sheet into less-regulated shadow banking sectors.
> 3. **Non-Binding Global Enforcement:** The Basel Committee has no legal enforcement power—each nation must legislate Basel norms domestically. Developed economies often impose stricter rules and stress tests, while developing economies may phase in rules more slowly or exempt smaller regional banks, allowing cross-border regulatory divergence to persist.

> [!summary] Evolution of the Basel Framework
> Each Basel Accord emerged directly from vulnerabilities exposed by its predecessor. Basel I set the first global floor using flat weights; Basel II introduced risk-sensitive weighting and the Three-Pillar architecture; Basel III added high-quality equity requirements, capital buffers, leverage backstops, global liquidity standards, and systemic risk controls.

---

# 2.2 Financial Stability, Capital Quality, and the Basel III Stability Stack

## Capital Quality Tiers and Loss-Absorption Hierarchy

What does financial stability actually mean for a bank? It means the institution can absorb losses *and continue lending* through a severe economic downturn without requiring a taxpayer bailout. In 2008, many banks met the headline $8\%$ ratio yet collapsed because their capital could not absorb losses in real time. To prevent a repeat of that failure, Basel III stopped treating all capital dollars equally and arranged regulatory capital into a strict quality hierarchy based on permanence and loss-absorption order.

> [!abstract] Definition: Basel III Capital Tiers
> 1. **Common Equity Tier 1 ($\text{CET1}$):** Share capital and retained earnings. This is the highest-quality, **going-concern** capital—it takes the *first hit* immediately when a bank writes off losses, keeping the bank open and protecting depositors.
> 2. **Additional Tier 1 ($\text{AT1}$):** Going-concern instruments such as qualifying non-cumulative preferred shares or perpetual contingent instruments that absorb losses next, after $\text{CET1}$ is depleted. Together, $\text{CET1} + \text{AT1} = \text{Total Tier 1 Capital}$.
> 3. **Tier 2 Capital:** Supplementary, **gone-concern** capital such as qualifying subordinated debt. Tier 2 capital does not keep an operating bank afloat during normal stress; instead, it protects depositors and senior creditors primarily if the bank enters insolvency or liquidation (or at the Point of Non-Viability).

Why does this composition matter so dramatically when a crisis hits? Let us compare two banks with identical headline capital ratios.

> [!example] Example: Capital Quality vs. Capital Quantity Under Stress
> Bank A and Bank B each report an identical Total Capital Ratio of $8\%$ of $\text{RWA}$. However, Bank A holds $3\%$ in $\text{CET1}$ and $5\%$ in Tier 2 subordinated debt, whereas Bank B holds $7\%$ in $\text{CET1}$ and $1\%$ in Tier 2 debt. Both banks suffer a sudden loss equal to $4\%$ of their $\text{RWA}$. Determine the outcome for each bank and explain why capital composition is decisive.

**Solution:**
Because operating losses are written off directly against going-concern $\text{CET1}$ first, we compare the $4\%$ shock against each bank's $\text{CET1}$ layer:
- **Bank A:** Its $\text{CET1}$ drops from $3\%$ to $3\% - 4\% = -1\%$. Its entire going-concern equity is completely exhausted, triggering insolvency and regulatory closure—even though it held $5\%$ in Tier 2 debt on paper.
- **Bank B:** Its $\text{CET1}$ falls from $7\%$ to $7\% - 4\% = 3\%$. It absorbs the entire $4\%$ shock through its equity cushion, remains solvent as a going concern, and stays open to serve depositors.

Despite holding the exact same $8\%$ total capital before the shock, only Bank B survives. This is precisely why Basel III places its heaviest emphasis on $\text{CET1}$. $\blacksquare$

## Minimum Capital Requirements and the Cliff-Edge Problem

Under Basel III, banks must satisfy three non-negotiable base capital floors at all times, expressed as percentages of $\text{RWA}$ (before adding any buffers):

- **Minimum $\text{CET1}$ Ratio:** $\ge 4.5\%$ of $\text{RWA}$
- **Minimum Total Tier 1 Capital Ratio ($\text{CET1} + \text{AT1}$):** $\ge 6.0\%$ of $\text{RWA}$
- **Minimum Total Capital Ratio ($\text{Tier 1} + \text{Tier 2}$):** $\ge 8.0\%$ of $\text{RWA}$

National supervisors may impose stricter floors. In India, the **Reserve Bank of India (RBI)** mandates a more conservative minimum total **Capital to Risk-Weighted Assets Ratio (CRAR)** of $9\%$ (before buffers), reflecting a deliberately cautious domestic stance.

Now ask yourself a crucial design question: what happens if a regulator sets *only* a bare minimum floor like $4.5\%$ $\text{CET1}$? You run straight into the **cliff-edge problem**. If a bank operates right at $4.5\%$, even a tiny unexpected loss pushes it into an immediate breach of the statutory floor, forcing abrupt regulatory intervention, triggering market panic, and risking a sudden run. Rather than an abrupt cliff where a bank flips overnight from "compliant" to "failing," regulators needed a shock-absorbing cushion sitting *above* the floor so that losses generate **graduated consequences** and give the bank room to self-heal.

## Capital Buffers: Graduated Absorption and Macroprudential Control

Basel III solves the cliff-edge problem and combats economic boom-bust cycles through two distinct buffers, both funded entirely with top-quality $\text{CET1}$ capital:

> [!abstract] Definition: Capital Conservation Buffer (CCB)
> The **Capital Conservation Buffer (CCB)** is a permanent cushion equal to $2.5\%$ of $\text{RWA}$ held in $\text{CET1}$ on top of the base minimum. Globally, it lifts the effective normal-times $\text{CET1}$ requirement from $4.5\%$ to $7.0\%$ (and total capital from $8.0\%$ to $10.5\%$; under RBI rules, from $9.0\%$ to $11.5\%$).

Dipping into the CCB during a downturn does *not* constitute regulatory failure or shut the bank down. Instead, it triggers automatic, progressive restrictions on capital payouts—limiting **dividends, share buybacks, and executive bonuses**—so the bank retains profits and rebuilds its cushion organically. For example, if a bank's $\text{CET1}$ ratio drops from $7.0\%$ down to $5.5\%$, it enters the second quartile of the conservation buffer and is legally required to retain at least $80\%$ of its earnings until the buffer is restored.

While the CCB is permanent, the second buffer is dynamic and macroprudential:

> [!abstract] Definition: Countercyclical Capital Buffer (CCyB)
> The **Countercyclical Capital Buffer (CCyB)** is a variable common-equity buffer set by national regulators between $0\%$ and $2.5\%$ of $\text{RWA}$. Supervisors activate and raise it during periods of excessive, credit-fuelled economic booms to accumulate extra capital reserves, and release it back toward $0\%$ when a recession strikes.

Why is the CCyB so valuable for the broader economy? Releasing the buffer in a downturn instantly frees up regulatory capital, allowing banks to absorb rising defaults *without* abruptly choking off credit to households and businesses right when the economy needs lending the most.

## Non-Risk-Based Leverage Ratio and Global Liquidity Standards

Even with strong $\text{CET1}$ tiers and dual buffers, two vulnerabilities remained after 2008: banks could still understate $\text{RWA}$ through overly optimistic internal models, and solvent banks could still collapse in days if short-term wholesale funding froze. Basel III closes both gaps with a non-risk-weighted leverage backstop and two complementary liquidity ratios.

> [!abstract] Definition: Basel III Leverage Ratio
> The **Leverage Ratio** is a simple, non-modelled backstop that ignores risk weights entirely and compares Tier 1 capital against total on- and off-balance-sheet exposure:
> $$
> \text{Leverage Ratio} = \frac{\text{Tier 1 Capital}}{\text{Total Exposure (On- and Off-Balance Sheet)}} \ge 3\%
> $$

Because total exposure includes derivatives, guarantees, and other off-balance-sheet commitments without any risk-weight discounting, a bank cannot game the Leverage Ratio by tweaking its internal credit models.

To guard against cash runs and funding mismatches, Basel III introduced two global liquidity standards:

1. **Liquidity Coverage Ratio (LCR) — Short-Term Stress Survival:** Requires banks to hold enough **High-Quality Liquid Assets (HQLA)**—such as cash and unencumbered sovereign bonds—to survive a severe, supervisor-specified **30-day** funding freeze:
   $$
   \text{LCR} = \frac{\text{Stock of HQLA}}{\text{Total Net Cash Outflows over 30-Day Stress Period}} \ge 100\%
   $$
2. **Net Stable Funding Ratio (NSFR) — Long-Term Structural Stability:** Operates over a **1-year** horizon across the entire balance sheet, ensuring that illiquid long-term assets (such as multi-decade home mortgages) are financed with stable, long-term funding sources rather than volatile overnight wholesale borrowing:
   $$
   \text{NSFR} = \frac{\text{Available Amount of Stable Funding (ASF)}}{\text{Required Amount of Stable Funding (RSF)}} \ge 100\%
   $$

Putting every layer together reveals why Basel III is best understood as an integrated **Stability Stack** rather than a single capital number:

| Layer of the Basel III Stability Stack | Metric / Requirement | Primary Purpose |
| :--- | :--- | :--- |
| **1. Base Minimum Capital** | $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, Total $\ge 8\%$ (RBI: $9\%$) | Non-negotiable solvency floor with loss-absorbing equity priority |
| **2. Capital Conservation Buffer (CCB)** | $+2.5\%$ $\text{CET1}$ (effective $\text{CET1} = 7\%$; Total $= 10.5\%$, RBI $= 11.5\%$) | Eliminates cliff-edge failure via graduated payout restrictions |
| **3. Countercyclical Buffer (CCyB)** | $0\%$–$2.5\%$ $\text{CET1}$ (macroprudential) | Builds capital in credit booms; released in downturns to sustain lending |
| **4. Leverage Ratio Backstop** | $\text{Tier 1} / \text{Total Exposure} \ge 3\%$ | Model-free safeguard against $\text{RWA}$ gaming and excess balance sheet size |
| **5. Liquidity Standards** | $\text{LCR}$ (30-day stress) & $\text{NSFR}$ (1-year structural) | Prevents sudden funding-freeze collapses and maturity mismatches |
| **6. Systemic Surcharges & Limits** | G-SIB / D-SIB HLA surcharges & Large Exposures regime | Contains "too-big-to-fail" contagion and concentrated counterparty risk |

> [!summary] Basel III Financial Stability Stack
> Financial stability under Basel III relies on layered defences: tiered capital quality puts $\text{CET1}$ on the front line, conservation and countercyclical buffers prevent abrupt cliff-edge failures and credit crunches, the unweighted $3\%$ leverage ratio backstops internal models, and the $\text{LCR}$ and $\text{NSFR}$ ensure survival through both 30-day freezes and structural funding mismatches.

---

# 2.3 Credit Risk Measurement Approaches: Standardised Approach (SA) vs. IRB

Once we know that a bank must hold capital proportional to its Risk-Weighted Assets, the next operational question is: *how exactly do we assign risk weights to individual loans?* Under Basel II and Basel III, banks choose (subject to supervisory approval) between two broad frameworks: the **Standardised Approach (SA)** and the **Internal Ratings-Based (IRB) Approach**.

## The Standardised Approach (SA)

Not every bank has the decades of clean default history, quantitative infrastructure, and regulatory validation teams needed to build internal statistical risk models. The **Standardised Approach (SA)** provides a practical, transparent, and scalable alternative widely used by small and mid-sized banks globally—and in India, by most commercial banks outside the very largest institutions.

Under the Standardised Approach, computing credit risk capital follows a clean two-step sequence:
1. Multiply each loan's exposure amount by its regulator-prescribed risk weight to obtain $\text{RWA}$:
   $$
   \text{RWA} = \text{Risk Weight} \times \text{Exposure Amount}
   $$
2. Multiply total $\text{RWA}$ by the applicable minimum capital ratio ($8\%$ globally under Basel norms, or $9\%$ under RBI norms before buffers):
   $$
   \text{Required Capital} = \text{Minimum CAR} \times \text{RWA}
   $$

Where do those risk weights come from? For rated corporate borrowers, they are mapped directly from independent third-party **external credit rating agencies**—such as **CRISIL**, **ICRA**, **Fitch**, **S&P**, and **Moody's**—which act like a financial health report card for each company. Ratings run across eight broad letter grades from $\text{AAA}$ (lowest default risk) down to $\text{C}$ and $\text{D}$ (expected or actual default). Grades $\text{AAA}$ through $\text{BBB}$ are classified as **investment grade** (acceptable default risk), whereas grades below $\text{BBB}$ ($\text{BB}$, $\text{B}$, $\text{C}$, $\text{D}$) are **speculative / non-investment grade**, where historical default rates jump sharply.

The typical Standardised Approach risk-weight mapping for corporate exposures is:

| External Credit Rating (Corporate) | Typical SA Risk Weight |
| :--- | :---: |
| $\text{AAA}$ to $\text{AA}-$ | $20\%$ |
| $\text{A}+$ to $\text{A}-$ | $50\%$ |
| $\text{BBB}+$ to $\text{BB}-$ | $100\%$ |
| Below $\text{BB}-$ (and weak ratings below $\text{B}-$) | $150\%$ |
| Unrated corporate / SME | $100\%$ |

Risk weights also vary markedly across non-corporate asset classes to capture empirical loss volatility and collateral stability:

| Asset Class (Standardised Approach) | Typical SA Risk Weight | Rationale / Policy Note |
| :--- | :---: | :--- |
| Cash on hand | $0\%$ | Liquid asset already held; zero default risk |
| Domestic sovereign government bonds | $0\%$ | Domestic government can print local currency to honour domestic debt (note: *foreign* investors in sovereign bonds still face default risk, e.g., Sri Lanka's foreign-debt default) |
| Residential mortgage loans | $35\%$ | Stable residential collateral (reduced from $50\%$ under Basel I to support housing credit) |
| Retail loans to individuals | $75\%$ | Diversified small-ticket personal portfolios |
| Commercial real estate loans | $100\%$ | Higher historical loss volatility than residential property |
| Unrated SME loans | $100\%$ | Information gap in informal/semi-formal sector |
| Credit card receivables (RBI example) | $125\%$ | Unsecured high-risk retail credit; raised from $100\%$ to cool rapid unsecured growth |

Let us see how dramatically risk-sensitive weighting lowers capital requirements for a well-rated portfolio compared with Basel I.

> [!example] Example: Multi-Asset Portfolio Under the Standardised Approach vs. Basel I
> A bank holds three assets: ₹100 crore in loans to an $\text{A}$-rated corporate borrower, ₹10 crore in $\text{AAA}$-rated domestic government bonds, and ₹50 crore in residential mortgages.
> 1. Calculate the bank's total $\text{RWA}$ under the Standardised Approach and its required capital under RBI's $9\%$ minimum ratio.
> 2. Compare this with Basel I fixed risk weights (and with an unweighted flat $8\%$ charge on total nominal assets).

**Solution:**
1. Under the Standardised Approach, the $\text{A}$-rated corporate loan carries a $50\%$ risk weight, domestic government bonds carry $0\%$, and residential mortgages carry $35\%$:
   $$
   \begin{aligned}
   \text{RWA}_{\text{SA}} &= (0.50 \times 100) + (0.00 \times 10) + (0.35 \times 50) \\
                          &= 50 + 0 + 17.5 = 67.5\text{ crore}
   \end{aligned}
   $$
   Applying RBI's $9\%$ minimum capital requirement gives:
   $$
   \text{Capital Required}_{\text{RBI}} = 9\% \times 67.5 = 6.075\text{ crore}
   $$
   (Under the global $8\%$ Basel floor, this would be $8\% \times 67.5 = 5.4\text{ crore}$.)
2. Under **Basel I's fixed weights** ($100\%$ corporate, $0\%$ government bonds, $50\%$ mortgages), the exact same portfolio generated $\text{RWA}_{\text{Basel I}} = 125\text{ crore}$ and required $8\% \times 125 = 10\text{ crore}$ in capital. Compared against a crude flat $8\%$ charge on all ₹160 crore of raw assets ($0.08 \times 160 = 12.8\text{ crore}$), transitioning to the Standardised Approach cuts required capital by over ₹6.7 crore—rewarding the bank for lending to higher-rated borrowers and holding safer assets. $\blacksquare$

## Credit Risk Mitigation (CRM) and Collateral Offsets

What if a bank lends to a risky borrower, but protects itself by taking high-quality financial collateral or a strong guarantee? Under Basel **Credit Risk Mitigation (CRM)** rules, eligible collateral lowers the effective risk weight on the exposure. Regulators provide two methods:

- **Simple Approach:** For the portion of the loan covered by eligible collateral, the *collateral's risk weight* directly substitutes for the *borrower's risk weight*; any uncovered remainder keeps the borrower's original risk weight.
- **Comprehensive Approach:** Adjusts both the exposure amount and the collateral's market value using volatility haircuts to account for possible adverse price movements before liquidation.

> [!example] Example: Collateral-Mitigated RWA Under the Simple Approach
> A bank has an ₹80 crore loan exposure to a $\text{B}+$-rated corporate borrower carrying a $150\%$ risk weight. The loan is secured by ₹70 crore of $\text{A}$-rated corporate bonds, which carry a $50\%$ risk weight. Compute the loan's unmitigated $\text{RWA}$ and its collateral-mitigated $\text{RWA}$ under the Simple Approach.

**Solution:**
Without collateral, the entire ₹80 crore takes the borrower's $150\%$ risk weight:
$$
\text{RWA}_{\text{unmitigated}} = 1.50 \times 80 = 120\text{ crore}
$$
Under the **Simple Approach**, we split the ₹80 crore exposure into two parts: the ₹70 crore secured slice adopts the $\text{A}$-rated collateral's $50\%$ risk weight, while the ₹10 crore unsecured slice retains the borrower's $150\%$ risk weight:
$$
\begin{aligned}
\text{RWA}_{\text{mitigated}} &= (0.50 \times 70) + (1.50 \times 10) \\
                              &= 35 + 15 = 50\text{ crore}
\end{aligned}
$$
Holding ₹70 crore of quality collateral slashes the loan's $\text{RWA}$ from ₹120 crore down to ₹50 crore—a reduction of ₹70 crore in risk-weighted exposure. $\blacksquare$

> [!note] Practical Strategy: Gold Loans and Collateral Offsets (Deductibles)
> Not all physical collateral is equally easy to liquidate in a default. A specialised factory is difficult to sell; a residential house is easier; **gold** can be liquidated almost immediately in active markets. Under RBI and Basel mitigation mechanics, ultra-liquid eligible collateral and reserves—such as cash, foreign-exchange cash holdings, and qualifying **gold-backed loans** (e.g., a ₹10 lakh loan secured by ₹15 lakh of gold)—can be treated as **deductibles/offsets** against risk-weighted exposures, reducing their effective incremental risk weight to $0\%$. Consequently, a capital-constrained bank can grow its gold-loan portfolio to expand interest income and build future Tier 1 capital via retained profits *without* inflating its $\text{RWA}$ denominator.

## Strengths and Limitations of the Standardised Approach

The Standardised Approach shines in simplicity, low implementation cost, and cross-bank comparability. It rewards prudent lending, discourages reckless exposure to weak borrowers, and incentivises corporations to earn strong external ratings. Yet it carries four important structural limitations:

1. **The Unrated Borrower Puzzle:** An unrated corporate receives a default $100\%$ risk weight, whereas a poorly rated corporate (below $\text{BB}-$ or $\text{B}-$) receives $150\%$. Because *no rating* is treated more kindly than a *bad rating*, financially weak firms have a perverse incentive to skip getting rated altogether so their banks hold less capital and charge cheaper rates.
2. **Rating Band Heterogeneity:** Grouping borrowers into coarse rating buckets treats a rock-solid $\text{A}+$ firm identically to a fragile $\text{A}-$ firm on the verge of a downgrade—both sit at $50\%$ despite very different true default probabilities.
3. **Lagging Indicators:** External rating agencies often take months to issue downgrades, meaning SA capital requirements may fail to reflect deteriorating borrower health in real time.
4. **Incomplete Rating Coverage:** In developing economies, most small and mid-sized enterprises are unrated, limiting the granularity of external-rating-based weights.

## The Internal Ratings-Based (IRB) Approach

Consider two banks lending to unrated corporate borrowers: Bank A is ultra-conservative with rigorous underwriting and a $0.5\%$ historical default rate, while Bank B aggressively chases yield and suffers a $5\%$ default rate. Under the Standardised Approach, both banks face the exact same flat $100\%$ risk weight—penalising Bank A by trapping billions of rupees in idle capital that could fund productive loans.

To reward genuinely superior risk management and align capital closely with empirical loss distributions, Basel II introduced the **Internal Ratings-Based (IRB) Approach**, allowing sophisticated, regulator-approved banks to plug their own validated risk parameters—often enhanced using statistical and **AI/ML models**—into a regulatory capital formula.

Every IRB model rests on **four fundamental credit risk building blocks**:

> [!abstract] Definition: The Four IRB Credit Risk Parameters
> 1. **Probability of Default ($PD$):** The likelihood that a borrower fails to meet its debt obligations within a **one-year** horizon.
> 2. **Loss Given Default ($LGD$):** The proportion of exposure permanently lost if default occurs, net of collateral liquidation and recoveries ($LGD = 1 - \text{Recovery Rate}$).
> 3. **Exposure at Default ($EAD$):** The total currency amount owed to the bank at the exact moment the borrower defaults.
> 4. **Maturity ($M$):** The remaining effective life of the loan. Longer maturities carry greater uncertainty because borrower creditworthiness and macroeconomic conditions can deteriorate substantially over time.

How do these parameters combine? First, they define **Expected Loss ($EL$)**—the average annual loss a bank anticipates in a normal year:
$$
EL = EAD \times PD \times LGD
$$
You can picture Expected Loss as a three-dimensional box whose width is $EAD$ (money at risk), depth is $PD$ (frequency of default), and height is $LGD$ (severity of loss); the box's volume is the expected rupee loss. Expanding any one dimension enlarges the box.

Now comes one of the most important conceptual distinctions in all of credit risk regulation: **IRB regulatory capital does NOT cover Expected Loss.** Why? Because expected loss is predictable—like a steady, known minor leak in a bucket—and banks already price $EL$ directly into the interest rate charged to the borrower (and cover it through normal loan-loss provisions). Regulatory capital exists solely to absorb **Unexpected Loss ($UL$)**—the sudden, catastrophic surge in defaults during a severe economic downturn.

To quantify that extreme storm, Basel's IRB model computes a **Worst-Case Default Rate ($WCDR$)** at the **$99.9\%$ confidence level**—meaning regulators want the bank to hold enough capital to survive a severe downturn expected only once in a thousand years. Crucially, $WCDR$ depends on two drivers: the borrower's baseline $PD$ and **asset correlation** ($\rho$), which measures how tightly the borrower's financial health moves with the broader macroeconomy. Borrowers with high systemic correlation experience a much wider default distribution in recessions, driving up $WCDR$; riskier borrowers whose troubles are largely company-specific (idiosyncratic) have lower systemic correlation, yielding a narrower tail relative to their baseline $PD$.

> [!theorem] Basel IRB Capital and RWA Formulas
> Under the IRB framework, regulatory capital ($K$) isolates the unexpected-loss gap between the $99.9\%$ Worst-Case Default Rate and the expected Probability of Default, scaled by $EAD$, $LGD$, and a Maturity Adjustment ($MA$):
> $$
> K = EAD \times LGD \times (WCDR - PD) \times MA
> $$
> Because the global Basel minimum total capital ratio is $8\%$, converting the IRB capital requirement into Risk-Weighted Assets ($\text{RWA}$) multiplies $K$ by $\frac{1}{0.08} = 12.5$:
> $$
> \text{RWA}_{\text{IRB}} = 12.5 \times EAD \times LGD \times (WCDR - PD) \times MA
> $$

Let us apply this distinction between Expected Loss and Unexpected-Loss Capital to a worked example.

> [!example] Example: Expected Loss vs. IRB Unexpected-Loss Capital
> A bank extends a ₹10 crore loan to a manufacturing company ($EAD = ₹10\text{ crore}$). Its validated internal models estimate a one-year $PD = 1\%$ and $LGD = 70\%$. Under a severe $99.9\%$ downturn scenario, the model predicts a Worst-Case Default Rate of $WCDR = 5\%$ (assume a baseline maturity adjustment $MA = 1$). Calculate:
> 1. The loan's **Expected Loss ($EL$)** and explain how the bank covers it.
> 2. The **IRB Unexpected-Loss Capital Requirement** needed against this exposure.

**Solution:**
1. The Expected Loss in a normal year is:
   $$
   \begin{aligned}
   EL &= EAD \times LGD \times PD \\
      &= 10\text{ crore} \times 0.70 \times 0.01 = 0.07\text{ crore} = ₹7\text{ lakh}
   \end{aligned}
   $$
   This predictable ₹7 lakh is built directly into the interest rate spread charged to the borrower rather than held as regulatory capital.
2. To find the unexpected-loss capital, we isolate the unexpected default gap ($WCDR - PD = 5\% - 1\% = 4\%$) and scale by $EAD$ and $LGD$:
   $$
   \begin{aligned}
   K &= EAD \times LGD \times (WCDR - PD) \\
     &= 10\text{ crore} \times 0.70 \times (0.05 - 0.01) \\
     &= 10\text{ crore} \times 0.70 \times 0.04 = 0.28\text{ crore} = ₹28\text{ lakh}
   \end{aligned}
   $$
   The bank must hold ₹28 lakh in regulatory capital to protect against extreme, unexpected downturn losses beyond the ₹7 lakh already priced into the loan. $\blacksquare$

## Foundation IRB (F-IRB) vs. Advanced IRB (A-IRB) and Model Governance

Regulators split IRB into two tiers depending on how many of the four risk inputs the bank is trusted to estimate internally:

| Risk Parameter | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- |
| **Probability of Default ($PD$)** | Bank internal estimate | Bank internal estimate |
| **Loss Given Default ($LGD$)** | Regulator-prescribed (e.g., standard $45\%$) | Bank internal estimate |
| **Exposure at Default ($EAD$)** | Regulator-prescribed | Bank internal estimate |
| **Maturity ($M$)** | Regulator-prescribed | Bank internal estimate |

For instance, under F-IRB a bank might estimate a $0.5\%$ $PD$ on retail mortgages using its own history while applying a regulator-prescribed $45\%$ $LGD$. Under A-IRB, an approved bank estimates all four inputs itself, enabling it to capture the capital benefits of superior collateral and recovery performance—provided it possesses deep historical datasets, sophisticated modelling teams, and ongoing validation.

Giving banks modelling discretion, however, introduces a serious **moral hazard**: what stops a bank from tweaking assumptions optimistically to shrink its $\text{RWA}$ and hold less capital? Indeed, post-2008 reviews discovered troublingly wide variation in $\text{RWA}$ across banks holding nearly identical loan portfolios. Regulators counter this risk through three strict safeguards:

1. **Continuous Validation and Backtesting Loop:** IRB banks must regularly compare predicted default rates against actual realised defaults over time. Persistent underestimation triggers severe supervisory penalties, mandatory capital add-ons, or forced relegation back to F-IRB or the Standardised Approach.
2. **Basel III Output Floor and Model Constraints:** Caps how far internal models can push $\text{RWA}$ below standardised benchmarks.
3. **Unweighted $3\%$ Leverage Ratio Backstop:** Ensures a hard floor on capital relative to total exposure regardless of what internal models claim.

> [!warning] Three Common Misconceptions About IRB
> 1. *"IRB capital covers expected losses."* **False.** Expected losses ($EAD \times PD \times LGD$) are priced into loan interest rates; capital covers only *unexpected* losses ($WCDR - PD$).
> 2. *"A higher $PD$ always requires more capital."* **False.** Capital depends on the unexpected gap $(WCDR - PD)$, which is heavily driven by asset correlation. A moderate-$PD$ borrower tightly tied to the macroeconomy can demand *more* capital than a higher-$PD$ borrower whose risk is purely idiosyncratic.
> 3. *"IRB is a free pass to hold less capital."* **False.** IRB demands massive data infrastructure, regulatory approval, continuous backtesting, and strict accountability under the output floor and leverage ratio.

Comparing the two overarching credit-risk regimes highlights a clear strategic trade-off: the **Standardised Approach** offers simplicity, low cost, and high comparability—ideal for smaller and mid-sized banks—at the expense of coarse bands and lagging ratings; the **IRB Approach** delivers superior risk sensitivity and potential capital efficiency for well-underwritten portfolios, at the cost of heavy data, validation, and model-risk governance burdens.

---

# 2.4 Capital Adequacy Ratio (CAR), RWA, and Bank Lending Decisions

## Capital Adequacy Ratio (CAR / CRAR) Mechanics

Why can regulators never judge a bank's safety simply by dividing total capital by raw total assets? Suppose Bank A and Bank B both report ₹600 crore in total assets and ₹30 crore in capital—an identical $20\text{:}1$ asset-to-capital ratio ($5\%$ unweighted equity). Look inside their loan books, however: Bank A holds ₹400 crore in domestic government bonds and ₹200 crore in $\text{AAA}$ corporate loans, whereas Bank B lent its entire ₹600 crore to unrated early-stage startups. In an economic downturn, Bank A sleeps soundly while Bank B faces catastrophic defaults.

To align capital walls directly with portfolio risk, regulators rely on the **Capital Adequacy Ratio (CAR)**—also referred to in India as the **Capital to Risk-Weighted Assets Ratio (CRAR)**.

> [!abstract] Definition: Capital Adequacy Ratio (CAR / CRAR)
> The Capital Adequacy Ratio measures a bank's loss-absorbing regulatory capital as a percentage of its total Risk-Weighted Assets:
> $$
> \text{CAR} = \frac{\text{Total Capital}}{\text{Total Risk-Weighted Assets}} \times 100 = \frac{\text{Tier 1 Capital} + \text{Tier 2 Capital}}{\text{RWA}_{\text{Credit}} + \text{RWA}_{\text{Market}} + \text{RWA}_{\text{Operational}}} \times 100
> $$

Let us unpack both sides of this fraction carefully:
- **Numerator (Total Capital):** Combines going-concern **Tier 1 capital** (share capital and retained earnings, which absorb operating losses) with gone-concern **Tier 2 capital** (such as subordinated debt, which protects depositors in liquidation).
- **Denominator (Total $\text{RWA}$):** Includes risk-weighted on-balance-sheet loans, **credit equivalent amounts for off-balance-sheet items** (such as financial guarantees and letters of credit), plus explicit $\text{RWA}$-equivalent charges for **market risk** and **operational risk**.

Recall that global Basel III minimums (before buffers) require $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, and Total $\text{CAR} \ge 8\%$, while the **RBI** mandates a higher minimum total $\text{CRAR}$ of $9\%$ (plus its $2.5\%$ Capital Conservation Buffer, bringing the effective Indian threshold to $11.5\%$).

> [!example] Example: Calculating Portfolio RWA and CAR Against RBI Minimums
> A bank holds a ₹600 crore asset portfolio composed of:
> - ₹200 crore in loans to $\text{AAA}$-rated corporates ($20\%$ risk weight),
> - ₹300 crore in loans to unrated small businesses ($100\%$ risk weight), and
> - ₹100 crore in residential mortgages ($35\%$ risk weight).
>
> The bank holds ₹30 crore in Tier 1 capital and ₹4 crore in Tier 2 capital. Compute its total $\text{RWA}$ and $\text{CAR}$, and evaluate its compliance against RBI's $9\%$ minimum floor.

**Solution:**
First, we compute total Risk-Weighted Assets by scaling each asset class by its risk weight:
$$
\begin{aligned}
\text{RWA} &= (0.20 \times 200) + (1.00 \times 300) + (0.35 \times 100) \\
           &= 40 + 300 + 35 = 375\text{ crore}
\end{aligned}
$$
Next, we sum Tier 1 and Tier 2 capital to obtain total regulatory capital:
$$
\text{Total Capital} = 30 + 4 = 34\text{ crore}
$$
Dividing total capital by total $\text{RWA}$ yields the bank's $\text{CAR}$:
$$
\text{CAR} = \frac{34}{375} \times 100 = 9.07\%
$$
Compared to RBI's $9\%$ minimum statutory floor, the bank is technically compliant—but it sits on a razor-thin cushion of just $0.07\%$ ($7$ basis points). Even a minor wave of defaults or borrower downgrades would immediately push it below $9\%$, drawing intense supervisory scrutiny and corrective intervention. $\blacksquare$

## Capital as a Scarce Resource and Lending Capacity Ceiling

It is tempting to view $\text{CAR}$ as a passive compliance metric calculated once a quarter. In reality, it is a **hard, binding constraint** on a bank's growth. Deposits can flow in rapidly and loan demand can surge during an expansion, but a bank's capital base grows slowly—mostly through retained profits or costly, infrequent fresh equity issuances. Because every new rupee of $\text{RWA}$ consumes roughly $9\text{ paise}$ of capital under RBI norms (or $8\text{ paise}$ under global Basel minimums), every prospective loan actively competes with every other loan for the bank's scarce pool of capital, much like trips competing for a fixed tank of fuel.

Rearranging the $\text{CAR}$ floor makes this growth ceiling explicit:
$$
\text{CAR} = \frac{\text{Total Capital}}{\text{RWA}} \ge \text{CAR}_{\min} \implies \text{RWA}_{\max} = \frac{\text{Total Capital}}{\text{CAR}_{\min}}
$$
For example, under RBI's $9\%$ floor, a bank holding ₹1,000 crore of capital hits an absolute regulatory ceiling of $\frac{1000}{0.09} \approx ₹11,111\text{ crore}$ in total $\text{RWA}$. Extending a single rupee of $\text{RWA}$ past that wall without raising fresh capital triggers a regulatory breach.

> [!example] Example: Capital Consumption — AAA Corporate Loan vs. Unrated SME Loan
> An Indian bank has exactly ₹9 crore of spare capital above RBI's $9\%$ minimum requirement. It is evaluating two competing ₹100 crore loan requests:
> - **Loan A:** ₹100 crore to an $\text{AAA}$-rated corporate ($20\%$ risk weight).
> - **Loan B:** ₹100 crore to an unrated small business ($100\%$ risk weight).
>
> Compute the $\text{RWA}$ added and regulatory capital consumed by each loan, and determine how many loans of each type the bank can approve with its ₹9 crore of spare capital.

**Solution:**
For **Loan A ($\text{AAA}$ corporate)**:
$$
\begin{aligned}
\Delta \text{RWA}_A &= 0.20 \times 100 = 20\text{ crore} \\
\text{Capital Consumed}_A &= 9\% \times 20 = 1.8\text{ crore}
\end{aligned}
$$
For **Loan B (unrated SME)**:
$$
\begin{aligned}
\Delta \text{RWA}_B &= 1.00 \times 100 = 100\text{ crore} \\
\text{Capital Consumed}_B &= 9\% \times 100 = 9.0\text{ crore}
\end{aligned}
$$
With ₹9 crore of spare capital, the bank can approve $\frac{9}{1.8} = 5$ separate ₹100 crore $\text{AAA}$ corporate loans (extending ₹500 crore in total credit), or **only $1$** unrated SME loan of ₹100 crore! Because lower risk weights consume far less capital, safer lending lets the bank stretch its capital base up to five times further. $\blacksquare$

## Loan Pricing, RAROC, and Portfolio Steering

Because every loan ties up a different amount of scarce equity, risk weights shape not just *which* loans get approved, but *what interest rate* a bank must charge. Suppose shareholders demand the same **Target Return on Equity ($\text{ROE}$)** (say $15\%$) on every rupee of regulatory capital committed to a loan. A loan with a higher risk weight consumes more capital per rupee lent, so it must earn a larger interest margin to justify its capital commitment—an approach formalized in banking as **Risk-Adjusted Return on Capital ($\text{RAROC}$)** pricing.

Specifically, per rupee of loan exposure, the regulatory capital required is $\text{RW} \times \text{CAR}_{\min}$. To earn $\text{Target ROE}$ on that capital, the loan must generate an **extra capital-cost margin** of:
$$
\text{Extra Margin (Capital Cost Spread)} = \text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}
$$
At RBI's $9\%$ base $\text{CAR}$ and a $15\%$ target $\text{ROE}$:
- An **$\text{AAA}$ corporate loan** ($20\%$ RW) requires an extra margin of $0.20 \times 0.09 \times 0.15 = 0.27\%$.
- A **home loan** ($35\%$ RW) requires $0.35 \times 0.09 \times 0.15 = 0.4725\% \approx 0.47\%$.
- An **unrated SME loan** ($100\%$ RW) requires $1.00 \times 0.09 \times 0.15 = 1.35\%$.

This capital-pricing link explains a familiar everyday reality: secured home loans ($35\%$ RW) are consistently priced far more attractively than unsecured personal loans ($100\%$ RW) or credit cards ($125\%$ RW), even before accounting for expected defaults.

> [!warning] Clarifying a Formula Discrepancy in the Recorded Lecture Slides
> In the recorded Lesson 3 Video 2 narration, the margin formula was stated as $\text{Target ROE} \times \frac{\text{RW}}{\text{CAR}}$ (quoting $5.8\%$ for a $35\%$ RW home loan vs. $16.7\%$ for a $100\%$ RW unsecured personal loan at $15\%$ ROE). Economically, however, regulatory capital required per rupee of loan scales *multiplicatively* with $\text{CAR}_{\min}$ ($\text{RW} \times \text{CAR}_{\min}$), not inversely—which yields the live review session's exact capital-cost spreads ($0.27\%$, $0.47\%$, and $1.35\%$). Remember the live-session formula $\text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$ as the financially rigorous relationship, while recognising that both convey the same core principle: required lending spreads rise proportionally with risk weight.

Beyond individual loan pricing, regulatory risk weights act as a powerful **sectoral and macroeconomic steering wheel**. When a bank's capital is tight, it naturally tilts toward capital-efficient sovereign bonds and $\text{AAA}$ corporates while pulling back from capital-hungry SME and unsecured retail segments—even when demand from creditworthy SMEs is strong. Central banks actively harness this link as a policy lever: lowering housing-loan risk weights from $50\%$ to $35\%$ channels more credit into affordable housing for the same capital base, whereas raising credit-card risk weights from $100\%$ to $125\%$ raises the capital cost of unsecured consumer borrowing and cools overheating credit growth. Banks also deploy collateral and government guarantees to lower effective risk weights so they can serve moderate-risk borrowers who would otherwise be priced out.

## Balance Sheet Case Study: Capital Headroom, Stress Testing, and Recovery Levers

To see all of these gears turning together on a realistic bank balance sheet, let us walk through the complete end-to-end case study from the live review session.

> [!example] Example: Full Bank Balance Sheet — Headroom, Lending Choices, Stress Test, and Recovery
> Consider a commercial bank with a ₹1,000 crore balance sheet funded by ₹65 crore in regulatory capital (own funds, $6.5\%$ of assets) and ₹935 crore in deposits and borrowings. Its assets are deployed as follows:
> - Cash & Government Securities (mandatory $20\%$ liquidity): ₹200 crore ($0\%$ RW)
> - Home Loans: ₹200 crore ($35\%$ RW)
> - $\text{AAA}$ Corporate Loans: ₹200 crore ($20\%$ RW)
> - Unrated SME Loans: ₹300 crore ($100\%$ RW)
> - Other Assets (fixed assets, etc.): ₹100 crore ($100\%$ RW)
>
> RBI mandates a total capital threshold of $11.5\%$ ($9\%$ base $\text{CRAR} + 2.5\%$ CCB).
> 1. Compute baseline $\text{RWA}$, baseline $\text{CAR}$, and available **capital headroom** above $11.5\%$.
> 2. Evaluate the impact on $\text{RWA}$, $\text{CAR}$, remaining headroom, and required extra pricing margin (at $9\%$ base $\text{CAR}$ and $15\%$ target $\text{ROE}$) of extending a new ₹100 crore loan portfolio into: (a) $\text{AAA}$ corporates ($20\%$ RW), (b) Home loans ($35\%$ RW), or (c) Unrated SMEs ($100\%$ RW).
> 3. **Stress Test:** From the baseline balance sheet, suppose a downturn causes $5\%$ of the ₹300 crore SME book to go bad and be written off completely against Tier 1 capital, while the entire ₹200 crore $\text{AAA}$ corporate book is downgraded to $\text{A}$ ($50\%$ RW). Compute the post-stress capital, $\text{RWA}$, and $\text{CAR}$.
> 4. **Recovery Levers:** Starting from the stressed position in (3), evaluate the standalone impact on $\text{CAR}$ of: (i) retaining ₹5 crore in earnings instead of paying dividends, (ii) raising ₹10 crore in fresh equity via a rights issue, (iii) pooling and securitising SME loans, and (iv) backing ₹60 crore of SME loans with sovereign/CGTMSE guarantees.

**Solution:**

**1. Baseline $\text{RWA}$, $\text{CAR}$, and Capital Headroom:**
$$
\begin{aligned}
\text{RWA}_0 &= (0.00 \times 200) + (0.35 \times 200) + (0.20 \times 200) + (1.00 \times 300) + (1.00 \times 100) \\
             &= 0 + 70 + 40 + 300 + 100 = 510\text{ crore}
\end{aligned}
$$
$$
\text{CAR}_0 = \frac{65}{510} \times 100 = 12.75\%
$$
At RBI's $11.5\%$ threshold (including the $2.5\%$ CCB), minimum required capital is $0.115 \times 510 = 58.65\text{ crore}$, leaving capital headroom of:
$$
\text{Headroom}_0 = 65 - 58.65 = 6.35\text{ crore}
$$

**2. Evaluating Three Competing ₹100 Crore New-Lending Options:**

| New ₹100 cr Portfolio | RW | $\Delta \text{RWA}$ | New $\text{RWA}$ | New $\text{CAR}$ | Remaining Headroom vs. $11.5\%$ | Extra Margin ($9\% \times \text{RW} \times 15\%$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| (a) $\text{AAA}$ Corporates | $20\%$ | ₹20 cr | ₹530 cr | $\frac{65}{530} = 12.26\%$ | $65 - 0.115(530) = +₹4.05\text{ cr}$ | $0.27\%$ |
| (b) Home Loans | $35\%$ | ₹35 cr | ₹545 cr | $\frac{65}{545} = 11.93\%$ | $65 - 0.115(545) = +₹2.33\text{ cr}$ | $0.47\%$ |
| (c) Unrated SMEs | $100\%$ | ₹100 cr | ₹610 cr | $\frac{65}{610} = 10.66\%$ | $65 - 0.115(610) = -₹5.15\text{ cr}$ (Shortfall!) | $1.35\%$ |

Notice the dramatic contrast: lending ₹100 crore to $\text{AAA}$ corporates or home loans keeps the bank comfortably above $11.5\%$, whereas lending the same ₹100 crore to unrated SMEs immediately pushes $\text{CAR}$ down to $10.66\%$, creating a ₹5.15 crore shortfall below the $11.5\%$ buffer threshold.

**3. Combined Stress Test (Double Blow of Write-Offs + Downgrades):**
- **SME Write-Off ($5\%$ of ₹300 cr):** Loss $= 0.05 \times 300 = ₹15\text{ crore}$. Writing off this bad debt directly reduces Tier 1 capital to $65 - 15 = ₹50\text{ crore}$ and removes ₹15 crore of $100\%$-weighted SME assets from $\text{RWA}$.
- **Corporate Downgrade ($\text{AAA} \to \text{A}$ on ₹200 cr):** Risk weight rises from $20\%$ to $50\%$, lifting corporate $\text{RWA}$ from ₹40 crore to ₹100 crore (an increase of $+₹60\text{ crore}$).
- **Post-Stress Position:**
  $$
  \begin{aligned}
  \text{Capital}_{\text{stress}} &= 65 - 15 = 50\text{ crore} \\
  \text{RWA}_{\text{stress}} &= 510 - 15 + 60 = 555\text{ crore} \\
  \text{CAR}_{\text{stress}} &= \frac{50}{555} \times 100 = 9.01\%
  \end{aligned}
  $$
  In a single downturn, the bank's $\text{CAR}$ plunges by $3.74$ percentage points—from $12.75\%$ down to $9.01\%$, breaching the $11.5\%$ buffer and hovering barely $0.01\%$ above RBI's $9\%$ floor!

**4. Evaluating the Four Recovery Levers (From Capital = ₹50 cr, RWA = ₹555 cr, CAR = $9.01\%$):**
Because $\text{CAR} = \text{Capital} / \text{RWA}$, management can either raise the **numerator** or shrink the **denominator**:
- **(i) Retain Earnings (Numerator):** Retaining ₹5 crore of profits raises capital to ₹55 crore $\implies \text{CAR} = \frac{55}{555} = 9.91\%$.
- **(ii) Fresh Equity / Rights Issue (Numerator):** Raising ₹10 crore from shareholders increases capital to ₹60 crore $\implies \text{CAR} = \frac{60}{555} = 10.81\%$ (though raising equity in stressed markets can be difficult and dilutive).
- **(iii) Securitisation / Asset Sales (Denominator):** Pooling and selling high-risk-weight SME loans transfers credit risk off the balance sheet, shrinking $\text{RWA}$ directly.
- **(iv) Sovereign / Government Guarantees (Denominator):** Backing ₹60 crore of SME/Mudra loans under government guarantee schemes (such as **CGTMSE**) removes ₹60 crore from $\text{RWA}$, cutting $\text{RWA}$ from ₹555 crore to ₹495 crore (lifting $\text{CAR}$ to $\frac{50}{495} = 10.10\%$ even with ₹50 crore capital). Combining numerator and denominator actions—potentially alongside zero-RW gold-loan origination to generate fresh earnings—restores the bank cleanly above $11.5\%$. $\blacksquare$

## Procyclicality, Early Warning Signals, and Prompt Corrective Action (PCA)

Look back at Step 3 of the case study above—you just witnessed the **procyclicality problem** in action.

> [!abstract] Definition: Procyclicality in Bank Capital Regulation
> **Procyclicality** is the tendency of risk-sensitive capital rules to amplify economic cycles. During an economic downturn, borrower defaults erode bank capital while credit downgrades inflate $\text{RWA}$ on the *existing* loan book without any new lending. The resulting drop in $\text{CAR}$ forces banks to tighten underwriting and contract credit precisely when businesses and households need funding most, deepening the recession. Conversely, during booms, low default rates and rosy ratings encourage overly aggressive lending.

This feedback loop is the core reason Basel III added forward-looking macroprudential tools—namely the **Countercyclical Capital Buffer (CCyB)** (built in booms, released in recessions) and rigorous **stress testing** for extreme tail risks.

At the same time, $\text{CAR}$ serves as a vital **early warning signal** for supervisors. Long before a distressed bank actually runs out of physical cash, deteriorating asset quality shows up in rising risk weights and capital write-offs, causing its $\text{CAR}$ to slide. Supervisors watch not only the *level* of $\text{CAR}$ but also its *speed of decline*: a bank dropping sharply from $15\%$ to $13.5\%$ attracts tougher scrutiny over its internal controls than a stable bank moving gently from $14\%$ to $13.5\%$. Moreover, capital adequacy rules are strictly audited and digitally tracked—banks cannot waive or manipulate them to chase quarterly lending targets.

To turn these early warnings into timely action rather than a "wait-and-see" stance, the RBI enforces the **Prompt Corrective Action (PCA)** framework:

> [!abstract] Definition: RBI Prompt Corrective Action (PCA) Framework
> **Prompt Corrective Action (PCA)** is an enforceable regulatory intervention regime that imposes automatic, escalating operational restrictions on weak banks as their $\text{CAR}$ (and related health metrics) breaches progressive risk thresholds—starting with curbs on **dividend payouts**, escalating to freezes on **branch expansion**, and culminating in strict caps on **lending growth** to preserve capital and protect depositors.

> [!summary] Linking RWA, CAR, and Lending Strategy
> Risk-Weighted Assets directly govern capital consumption, maximum lending capacity ($\text{Capital}/\text{CAR}_{\min}$), loan pricing via $\text{RAROC}$, and sectoral credit allocation. Management actively balances growth against capital comfort using both numerator levers (retained earnings, fresh equity) and denominator levers (lower-RW lending, collateral/guarantees, securitisation, gold-loan offsets), while frameworks like CCyB and RBI's PCA contain procyclicality and enforce early intervention.

---

# 2.5 Applied Capital Stress Testing: Predicting CAR Breaches with Logistic Regression

In modern risk analytics, treasury and capital-planning desks do not stop at static spreadsheet checks—they simulate thousands of joint lending and macroeconomic scenarios and train machine learning models to anticipate capital breaches before approving large exposures. The Week 2 live-class notebook (`w2_Live_LendingRWA_CapitalAdequacy1.ipynb`) demonstrates this workflow using **Monte Carlo scenario data** and **logistic regression**.

## Scenario Simulation Setup and Exploratory Findings

The analysis uses `capital_stress_scenario_grid.csv`, consisting of $3{,}000$ simulated Monte Carlo draws. Each draw specifies:
- A bank's **starting balance-sheet state** (`starting_rwa_cr`, `tier1_ratio_start_pct`, `total_car_start_pct`),
- A **proposed new-lending decision** (`new_lending_cr` and `new_lending_risk_weight` across standard buckets: $0\%$ sovereign, $20\%$ $\text{AAA}$ corporate, $35\%$ home loans, $75\%$ retail, $100\%$ unrated SME, and $150\%$ sub-investment-grade), and
- The **macroeconomic backdrop** (`gdp_growth_pct`, `policy_rate_pct`),

along with the resulting post-lending $\text{CAR}$ and a binary target `car_breach_flag` equal to $1$ if the bank's resulting $\text{CAR}$ falls below RBI's $11.5\%$ total threshold ($9\%$ minimum $+ 2.5\%$ CCB) and $0$ otherwise.

Even before fitting a model, grouping `car_breach_flag` by `new_lending_risk_weight` reveals the exact mechanical link between risk weights and capital stability:
- At **$0\%$ risk weight** (sovereign bonds), the breach rate is **$0\%$**—because adding zero-RW assets leaves the $\text{RWA}$ denominator untouched.
- As new lending shifts into higher risk-weight buckets, the breach rate climbs monotonically—reaching roughly **$2.3\%$** at the $75\%$ retail bucket and jumping sharply to roughly **$13.8\%$** at the $150\%$ sub-investment-grade bucket.

For a bank whose starting $\text{CAR}$ is already hovering near $11.5\%$, this chart directly informs treasury risk appetite: approving high-RW exposures ($100\%$–$150\%$) rapidly pushes the bank into regulatory breach.

## Logistic Regression Pipeline and Economic Interpretation

To quantify how all seven features jointly drive breach probability, the workflow trains a **binary logistic regression classifier**:
1. **Stratified Split:** Partition the $3{,}000$ scenarios into $70\%$ training and $30\%$ test sets (`stratify=y`) to preserve the class balance of breaches.
2. **Feature Standardisation:** Apply `StandardScaler` (fit on training data only, then transform train and test) so that all seven predictors have mean $0$ and standard deviation $1$. Standardising is essential here because the features sit on vastly different scales (crores vs. percentages), and scaling makes the resulting **standardised log-odds coefficients** directly comparable in magnitude.
3. **Model Fitting & Evaluation:** Fit `LogisticRegression(max_iter=1000)` and evaluate discriminative performance on the test set using the **ROC curve** and **ROC-AUC** score.

Evaluating the signs of the standardised coefficients connects statistical output back to banking intuition:

| Feature | Expected Sign on Breach Probability | Economic Reasoning |
| :--- | :---: | :--- |
| `total_car_start_pct` / `tier1_ratio_start_pct` | **Negative ($-$)** | Strongest protective buffer: a bank starting at $20\%$ $\text{CAR}$ is far less likely to breach $11.5\%$ under stress than one starting at $13\%$. |
| `new_lending_cr` | **Positive ($+$)** | Larger new loan volumes add more $\text{RWA}$ to the denominator, diluting $\text{CAR}$ and raising breach likelihood. |
| `new_lending_risk_weight` | **Positive ($+$)** | Higher risk weights amplify the $\text{RWA}$ added per rupee of new lending, accelerating capital consumption. |
| `starting_rwa_cr` | **Negative ($-$)** | For a fixed rupee size of new lending, a larger starting $\text{RWA}$ base experiences smaller *proportional* $\text{CAR}$ dilution (a more stabilised denominator). |
| `policy_rate_pct` | **Positive ($+$)** | Higher policy rates signal tighter monetary conditions, inflationary stress, and slower growth, increasing default and breach risk. |
| `gdp_growth_pct` | **Mildly Positive ($+$)** | Rapid economic booms can foster bank exuberance and aggressive risk-taking, mildly elevating exposure to capital strain. |

> [!note] From Linear Breach Classification to Nonlinear RWA Density Modelling
> While the live-class exercise uses **logistic regression** on simulated single-decision scenarios to classify binary $\text{CAR}$ breaches, the companion lab extends this framework to a **multi-bank, multi-year panel dataset** with balance-sheet and macroeconomic variables—training a nonlinear regression model (**XGBoost**) to predict **RWA density** ($\text{RWA} / \text{Total Assets}$) directly. Comparing linear and nonlinear models allows risk analysts to capture complex interactions while still verifying that feature effects align with sound banking economics.

---

# Skeleton Index

## 2.1 Overview and Historical Evolution of the Basel Framework

### Why Banks Need Capital Regulation
- Explain how a bank's funding structure differs from that of ordinary firms and why that creates a tension between profitability and systemic safety.
- Contrast reserve requirements (such as CRR and SLR) with capital adequacy in terms of whose money is placed at risk and how bank behaviour is disciplined.
- Explain the **Parity Paradox** using the comparison of two banks with equal raw balance sheet size.
- Define **regulatory arbitrage** and explain how it produced a cross-border "race to the bottom" prior to the first Basel Accord.
- Describe the historical events that led to the formation of the **Basel Committee on Banking Supervision (BCBS)**, including where it was formed and its core objective.

### Basel I (1988 Accord): The First Global Floor
- Define **Risk-Weighted Assets (RWA)** and the **Cooke Ratio**, and state the formula linking regulatory capital to $\text{RWA}$.
- State the four fixed risk-weight asset categories introduced under Basel I.
- **Worked Example — Computing RWA and Capital Under Basel I:** A bank holds a portfolio consisting of three assets: ₹100 crore in standard corporate loans, ₹10 crore in government bonds, and ₹50 crore in residential mortgages. Using the Basel I fixed risk weights and the Cooke Ratio, calculate the bank's total Risk-Weighted Assets ($\text{RWA}$) and its minimum required capital.
- Identify the core structural weaknesses of Basel I and explain the perverse lending incentive they created.

### Basel II (2004): Risk Sensitivity and the Three Pillars
- State and explain each of the **Three Pillars** introduced by Basel II.
- Distinguish the two credit risk measurement approaches introduced under Basel II and explain how Basel II changed capital treatment for top-rated corporate borrowers.
- Explain the four major blind spots in Basel II exposed by the Global Financial Crisis.

### Basel III (2010 Onwards): Multi-Layered Micro- and Macroprudential Reforms
- Distinguish between the **microprudential** and **macroprudential** dimensions of Basel III.
- Outline the Basel III reforms under **Pillar 1** covering: (a) capital quality, buffers, and **Point of Non-Viability (PONV)** loss absorption, (b) expanded risk coverage (standardised revisions, internal model constraints, **Counterparty Credit Risk (CCR)**, **Central Counterparties (CCPs)**, securitisations, equity investments in funds, and the **revised output floor**), and (c) containing leverage.
- Outline the Basel III enhancements under **Pillar 2** (including **IRRBB**), **Pillar 3** (including the prudential dashboard), **Global Liquidity Standards** (including supervisory monitoring and liquidity principles), **G-SIBs / D-SIBs**, and the **Large Exposures regime**.
- Compare **Basel I**, **Basel II**, and **Basel III** across core focus, credit risk weights, risk coverage, capital quality/buffers, leverage/liquidity backstops, and systemic oversight.
- Analyze the three persistent limitations of the Basel framework (historical lag, shadow banking arbitrage, and national implementation divergence).

## 2.2 Financial Stability, Capital Quality, and the Basel III Stability Stack

### Capital Quality Tiers and Loss-Absorption Hierarchy
- Define what financial stability means for a bank during an economic downturn.
- Define **Common Equity Tier 1 ($\text{CET1}$)**, **Additional Tier 1 ($\text{AT1}$)**, and **Tier 2** capital, contrasting going-concern versus gone-concern loss absorption and specifying their exact loss-absorption order.
- **Worked Example — Capital Quality vs. Capital Quantity Under Stress:** Bank A and Bank B each report an identical Total Capital Ratio of $8\%$ of $\text{RWA}$. However, Bank A holds $3\%$ in $\text{CET1}$ and $5\%$ in Tier 2 subordinated debt, whereas Bank B holds $7\%$ in $\text{CET1}$ and $1\%$ in Tier 2 debt. Both banks suffer a sudden loss equal to $4\%$ of their $\text{RWA}$. Determine the outcome for each bank and explain why capital composition is decisive.

### Minimum Capital Requirements and the Cliff-Edge Problem
- State the Basel III global minimum capital ratios (before buffers) for $\text{CET1}$, Total Tier 1, and Total Capital, and compare the global Total Capital floor against RBI's domestic requirement.
- Explain the **cliff-edge problem** created by relying solely on a bare minimum capital floor.

### Capital Buffers: Graduated Absorption and Macroprudential Control
- Define the **Capital Conservation Buffer (CCB)**, state its size and capital tier requirement, and explain the graduated consequences triggered when a bank dips into the buffer.
- Define the **Countercyclical Capital Buffer (CCyB)**, state its range and activation mechanism, and explain how it supports lending across the economic cycle.

### Non-Risk-Based Leverage Ratio and Global Liquidity Standards
- Define the **Basel III Leverage Ratio**, state its formula and global floor, and explain why it ignores risk weights.
- Define the **Liquidity Coverage Ratio (LCR)** and the **Net Stable Funding Ratio (NSFR)**, stating their formulas, time horizons, and distinct funding-risk purposes.
- Synthesise all layers of the **Basel III Stability Stack** and explain how each layer complements the others.

## 2.3 Credit Risk Measurement Approaches: Standardised Approach (SA) vs. IRB

### The Standardised Approach (SA)
- Explain who typically uses the **Standardised Approach (SA)** and state the two-step calculation for $\text{RWA}$ and required capital under SA.
- Explain the role of external credit rating agencies, name key domestic and global agencies, and distinguish between **investment-grade** and **speculative-grade** rating tiers.
- State the typical Standardised Approach risk weights across corporate external credit rating bands (including unrated corporates) and across major non-corporate asset classes (cash, domestic sovereign bonds, residential mortgages, retail loans, commercial real estate, unrated SMEs, and credit cards).
- Analyze the difference in sovereign default risk faced by domestic investors versus foreign investors holding the same government's bonds.
- **Worked Example — Multi-Asset Portfolio Under the Standardised Approach vs. Basel I:** A bank holds three assets: ₹100 crore in loans to an $\text{A}$-rated corporate borrower, ₹10 crore in $\text{AAA}$-rated domestic government bonds, and ₹50 crore in residential mortgages. (1) Calculate the bank's total $\text{RWA}$ under the Standardised Approach and its required capital under RBI's $9\%$ minimum ratio. (2) Compare this with Basel I fixed risk weights (and with an unweighted flat $8\%$ charge on total nominal assets).

### Credit Risk Mitigation (CRM) and Collateral Offsets
- Contrast the **Simple Approach** and the **Comprehensive Approach** to collateral under Credit Risk Mitigation.
- **Worked Example — Collateral-Mitigated RWA Under the Simple Approach:** A bank has an ₹80 crore loan exposure to a $\text{B}+$-rated corporate borrower carrying a $150\%$ risk weight. The loan is secured by ₹70 crore of $\text{A}$-rated corporate bonds, which carry a $50\%$ risk weight. Compute the loan's unmitigated $\text{RWA}$ and its collateral-mitigated $\text{RWA}$ under the Simple Approach.
- Explain the regulatory treatment of ultra-liquid collateral such as **gold loans** and how capital-constrained banks use them strategically.

### Strengths and Limitations of the Standardised Approach
- Evaluate the advantages of the Standardised Approach alongside its four key limitations: the **Unrated Borrower Puzzle**, **rating band heterogeneity**, **lagging indicators**, and limited rating coverage.

### The Internal Ratings-Based (IRB) Approach
- Explain the economic motivation for the **IRB Approach** by contrasting a conservative low-default bank against an aggressive high-default bank under SA.
- Define the four IRB building blocks: **$PD$**, **$LGD$**, **$EAD$**, and **$M$**.
- State the formula for **Expected Loss ($EL$)**, explain its three-dimensional box intuition, and justify why regulatory capital covers **Unexpected Loss ($UL$)** rather than Expected Loss.
- Define the **Worst-Case Default Rate ($WCDR$)**, state its regulatory confidence level, and analyze how **asset correlation** affects $WCDR$ and capital requirements for borrowers with identical $PD$.
- State the **IRB Capital Requirement ($K$)** formula and derive how it converts into **$\text{RWA}_{\text{IRB}}$**.
- **Worked Example — Expected Loss vs. IRB Unexpected-Loss Capital:** A bank extends a ₹10 crore loan to a manufacturing company ($EAD = ₹10\text{ crore}$). Its validated internal models estimate a one-year $PD = 1\%$ and $LGD = 70\%$. Under a severe $99.9\%$ downturn scenario, the model predicts a Worst-Case Default Rate of $WCDR = 5\%$ (assume $MA = 1$). Calculate: (1) the loan's Expected Loss ($EL$) and explain how the bank covers it; and (2) the IRB Unexpected-Loss Capital Requirement needed against this exposure.

### Foundation IRB (F-IRB) vs. Advanced IRB (A-IRB) and Model Governance
- Compare **Foundation IRB (F-IRB)** and **Advanced IRB (A-IRB)** by specifying which parameters are bank-estimated versus regulator-prescribed in each.
- Explain the moral hazard and cross-bank $\text{RWA}$ variability risks of internal models, and detail the three regulatory safeguards used to control them (including the **continuous validation/backtesting loop**).
- Refute the three common misconceptions about IRB (concerning expected losses, monotonicity in $PD$, and capital-reduction discretion).
- Compare the **Standardised Approach** versus the **IRB Approach** in terms of simplicity, risk sensitivity, data requirements, and validation burden.

## 2.4 Capital Adequacy Ratio (CAR), RWA, and Bank Lending Decisions

### Capital Adequacy Ratio (CAR / CRAR) Mechanics
- Explain why $\text{RWA}$ is a more informative measure of bank stability than raw total assets.
- State the formula for **CAR / CRAR** and detail every element entering both its numerator and its denominator (including off-balance-sheet items and non-credit risks).
- **Worked Example — Calculating Portfolio RWA and CAR Against RBI Minimums:** A bank holds a ₹600 crore asset portfolio composed of ₹200 crore in loans to $\text{AAA}$-rated corporates ($20\%$ risk weight), ₹300 crore in loans to unrated small businesses ($100\%$ risk weight), and ₹100 crore in residential mortgages ($35\%$ risk weight). The bank holds ₹30 crore in Tier 1 capital and ₹4 crore in Tier 2 capital. Compute its total $\text{RWA}$ and $\text{CAR}$, and evaluate its compliance against RBI's $9\%$ minimum floor.

### Capital as a Scarce Resource and Lending Capacity Ceiling
- Explain why capital acts as a binding constraint on loan growth even when deposits are abundant, and derive the formula for a bank's maximum supportable $\text{RWA}$ ($\text{RWA}_{\max}$).
- **Worked Example — Capital Consumption (AAA Corporate Loan vs. Unrated SME Loan):** An Indian bank has exactly ₹9 crore of spare capital above RBI's $9\%$ minimum requirement. It is evaluating two competing ₹100 crore loan requests: Loan A to an $\text{AAA}$-rated corporate ($20\%$ risk weight) and Loan B to an unrated small business ($100\%$ risk weight). Compute the $\text{RWA}$ added and regulatory capital consumed by each loan, and determine how many loans of each type the bank can approve with its ₹9 crore of spare capital.

### Loan Pricing, RAROC, and Portfolio Steering
- Derive the formula for the **extra capital-cost margin** required on a loan given its risk weight, minimum $\text{CAR}$, and target $\text{ROE}$, and explain the role of **RAROC-based pricing**.
- Explain how regulatory risk weights steer bank lending across sectors and how central banks adjust risk weights (e.g., for housing loans or credit cards) to influence sectoral credit flow.

### Balance Sheet Case Study: Capital Headroom, Stress Testing, and Recovery Levers
- **Worked Example — Full Bank Balance Sheet (Headroom, Lending Choices, Stress Test, and Recovery):** Consider a commercial bank with a ₹1,000 crore balance sheet funded by ₹65 crore in regulatory capital and ₹935 crore in deposits and borrowings. Its assets are: Cash & Government Securities ₹200 crore ($0\%$ RW), Home Loans ₹200 crore ($35\%$ RW), $\text{AAA}$ Corporate Loans ₹200 crore ($20\%$ RW), Unrated SME Loans ₹300 crore ($100\%$ RW), and Other Assets ₹100 crore ($100\%$ RW). RBI mandates a total capital threshold of $11.5\%$ ($9\%$ base $\text{CRAR} + 2.5\%$ CCB).
  1. Compute baseline $\text{RWA}$, baseline $\text{CAR}$, and available capital headroom above $11.5\%$.
  2. Evaluate the impact on $\text{RWA}$, $\text{CAR}$, remaining headroom, and required extra pricing margin (at $9\%$ base $\text{CAR}$ and $15\%$ target $\text{ROE}$) of extending a new ₹100 crore loan portfolio into: (a) $\text{AAA}$ corporates ($20\%$ RW), (b) Home loans ($35\%$ RW), or (c) Unrated SMEs ($100\%$ RW).
  3. From the baseline balance sheet, suppose a downturn causes $5\%$ of the ₹300 crore SME book to go bad and be written off completely against Tier 1 capital, while the entire ₹200 crore $\text{AAA}$ corporate book is downgraded to $\text{A}$ ($50\%$ RW). Compute the post-stress capital, $\text{RWA}$, and $\text{CAR}$.
  4. Starting from the stressed position in (3), evaluate the standalone impact on $\text{CAR}$ of: (i) retaining ₹5 crore in earnings instead of paying dividends, (ii) raising ₹10 crore in fresh equity via a rights issue, (iii) pooling and securitising SME loans, and (iv) backing ₹60 crore of SME loans with sovereign/CGTMSE guarantees.

### Procyclicality, Early Warning Signals, and Prompt Corrective Action (PCA)
- Define **procyclicality** in banking regulation, trace its mechanism during an economic downturn, and explain how Basel III tools counteract it.
- Explain why a declining $\text{CAR}$ serves as an **early warning signal** prior to a cash crisis and why supervisors scrutinise the *rate* of capital decline as well as its level.
- Define RBI's **Prompt Corrective Action (PCA)** framework and list the escalating operational restrictions it imposes.

## 2.5 Applied Capital Stress Testing: Predicting CAR Breaches with Logistic Regression

### Scenario Simulation Setup and Exploratory Findings
- Describe the structure of the Monte Carlo capital-stress simulation dataset (`capital_stress_scenario_grid.csv`), including the feature groups and the definition of the binary breach target.
- Explain how the empirical breach rate behaves across increasing new-lending risk-weight buckets and how a treasury desk uses this insight.

### Logistic Regression Pipeline and Economic Interpretation
- Outline the end-to-end supervised classification pipeline (splitting, feature standardisation, model fitting, and evaluation metric) and explain why feature standardisation is necessary before comparing logistic regression coefficients.
- Analyze the expected sign and economic intuition of the standardised logistic regression coefficient for each of the seven predictors: starting total $\text{CAR}$ / Tier 1 ratio, new lending amount, new lending risk weight, starting $\text{RWA}$, policy rate, and GDP growth.
- Contrast the live-class logistic regression breach classifier with the companion lab's nonlinear regression setup (**XGBoost** predicting **RWA density** on a multi-bank, multi-year panel).
