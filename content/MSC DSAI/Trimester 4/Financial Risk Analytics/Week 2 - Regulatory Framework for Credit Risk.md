# 2.1 Overview and Historical Evolution of the Basel Framework

In Week 1, we stepped inside a single commercial bank and watched its core engine at work: transforming short-term customer deposits (the bank's liabilities) into longer-term loans (its assets), screening borrowers with the 5 Cs, tracking early distress, flagging overdue loans as Non-Performing Assets (NPAs) after $90$ days, and separating *expected* credit losses (cushioned by routine loan-loss provisions) from *unexpected* losses (absorbed by the bank's own regulatory capital). This week, we zoom out from the individual credit desk to the **global and domestic regulatory rulebook** that governs the entire banking system. Across five connected sections, we trace why banking crises forced nations to write the **Basel Accords**, open up the **Basel III Stability Stack** to inspect what truly counts as loss-absorbing capital and liquidity, compare how banks measure risk weights under the **Standardised** and **Internal Ratings-Based (IRB)** approaches, examine how the **Capital Adequacy Ratio ($\text{CAR}$)** steers real-world lending ceilings, pricing, and balance-sheet stress recovery, and finally translate those rules into a **Monte Carlo and logistic regression stress-testing model**.

## Why Banks Need Capital Regulation

Think for a moment about what makes banking unlike almost any other industry in the world. When an ordinary manufacturing or technology company builds a factory or writes software, a substantial share of its assets is funded by **shareholders' equity**—money invested directly by the company's owners plus past profits left inside the business. A commercial bank, by contrast, routinely runs on roughly **$10\%$ of its own money** (shareholders' equity) and **$90\%$ of other people's money**—primarily customer deposits and **wholesale borrowings** (large, typically short-term loans borrowed from other banks, mutual funds, and institutional investors). Using borrowed money to control a much larger pool of assets is called **leverage**, and extreme leverage is not an accident in banking; it is the very essence of financial intermediation. By pooling deposits from millions of savers and channelling them into productive loans across the economy, banks unlock investment and economic growth.

Yet running at roughly $90\%$ borrowed money leaves only a razor-thin cushion against mistakes. As a quick intuition check, recall the fundamental accounting identity $\text{Assets} = \text{Liabilities} + \text{Equity}$: suppose a bank holds ₹$100$ crore in loans funded by ₹$90$ crore of deposits (liabilities) and ₹$10$ crore of its owners' equity. If ₹$12$ crore of those loans go permanently bad and can never be collected, total assets fall to ₹$88$ crore, while depositors are *still legally owed* ₹$90$ crore. The owners' ₹$10$ crore equity is completely wiped out (falling to $-\text{₹}2$ crore), leaving the bank **insolvent**—unable to repay everyone it owes even if it sold everything. This fragility creates a sharp structural tension. If a bank lends only to the safest possible borrowers, it earns minimal interest and starves productive enterprises of credit. If it aggressively chases high-yield, speculative borrowers unchecked, a wave of defaults can erase that thin equity slice in short order. Worse still, because depositors can demand their cash today while the bank's loans are locked up for years (the maturity transformation we saw in Week 1), even the *rumour* that equity is wiped out triggers a **bank run**: depositors and skittish wholesale lenders race to withdraw first before the vault empties, and panic can paralyse even healthy banks connected through interbank loans, threatening the broader financial system.

Traditional central-bank reserve rules address part of this fragility, but not the heart of it. In India, for instance, the **Cash Reserve Ratio (CRR)** forces banks to park a mandated fraction of their deposits in cash with the central bank, and the **Statutory Liquidity Ratio (SLR)** requires holding another fraction in ultra-safe **government bonds** (tradable IOUs issued by the national government—also called **sovereign bonds**, since "sovereign" simply denotes a national government). Both rules limit how much of every ₹$100$ of deposits can be lent out, ensuring some ready liquidity stays on hand. Even so, reserves only govern how *other people's money* is allocated; they do not force the bank's owners to put enough of their *own* money on the line. That is the job of **capital adequacy**. By mandating that a bank back its lending with a minimum share of its own funds—specifically **share capital** (money shareholders contributed by purchasing the bank's shares) and **retained profits** (accumulated past earnings kept inside the bank instead of distributed to shareholders)—regulators create real "skin in the game." This requirement introduces healthy friction that encourages disciplined **underwriting** (the careful screening and structuring of loans before approval, covered in Week 1) and puts the owners' money squarely in front of depositors whenever unexpected shocks hit.

Before 1988, however, there was no shared international rulebook specifying how much capital a bank needed. Each country enforced its own standards, and relying on raw balance-sheet size produced two severe blind spots. The first is the **Parity Paradox**: imagine two banks operating in different countries, each reporting ₹$1{,}000$ crore in total assets. Judging solely by unweighted balance-sheet size, they look identically risky and would need the exact same amount of capital—yet Bank A holds its entire ₹$1{,}000$ crore in ultra-safe domestic government bonds, while Bank B has lent its entire ₹$1{,}000$ crore as **unsecured loans** (loans backed only by a borrower's promise to pay, with no pledged property or asset the bank can seize upon default) to financially weak corporations. Treating every rupee of assets as equally dangerous masked enormous differences in true risk, a problem compounded by the rapid expansion of cross-border lending and **derivatives** (financial contracts whose payoffs depend on an underlying variable such as an interest rate, exchange rate, or credit event, so the amount a bank is owed swings with market prices).

The second blind spot was an international race to the bottom driven by **regulatory arbitrage**.

> [!abstract] Definition: Regulatory Arbitrage
> Regulatory arbitrage occurs when financial institutions exploit differences or loopholes across regulatory regimes—such as migrating risky lending to jurisdictions with weaker capital standards, or shifting exposures off balance sheet into unregulated shadow banking entities—to hold less capital and gain a competitive cost advantage without reducing true economic risk.

Two mechanisms tucked inside that definition deserve a closer look right away. First, an **off-balance-sheet exposure** is a binding financial promise—such as a bank guarantee promising to pay a supplier if a client defaults, or a derivatives obligation—that does not appear as a standard loan inside total assets on a normal day, yet can suddenly force the bank to pay out real cash during a crisis. Second, **shadow banking** refers to non-bank financial intermediaries (such as lightly regulated finance companies, investment funds, or dedicated borrowing vehicles) that perform bank-like lending without accepting insured retail deposits or submitting to full banking capital rules. Prior to 1988, whenever a loosely regulated country allowed its banks to hold razor-thin equity against risky loans, those banks faced lower funding expenses from shareholders, could undercut better-regulated foreign rivals by offering cheaper interest rates, and expanded aggressively—planting hidden pockets of systemic risk across global financial networks.

The breaking point arrived in 1974, when a series of high-profile cross-border bank failures—including the sudden collapse of a bank in Germany—sent shockwaves through international markets. Because large banks borrow from and settle payments with one another across borders every single day, that sudden collapse left foreign counterparties holding unpaid obligations; distrust spread immediately, banks stopped lending cash to each other, and an international liquidity freeze set in. The episode proved beyond doubt that no national supervisor could contain global financial contagion alone. In response, the central bank governors of the major industrial economies convened at the **Bank for International Settlements (BIS)**—often described as the central bank for central banks—in Basel, Switzerland, and established the **Basel Committee on Banking Supervision (BCBS)**. Its founding mission was straightforward: write common minimum capital standards so that no bank could gain an unfair competitive edge by operating out of a lax regulatory haven.

## Basel I (1988 Accord): The First Global Floor

Fourteen years after the Committee's formation, it published its landmark 1988 Basel Accord, known as **Basel I**. To overcome the Parity Paradox directly, Basel I stopped counting raw total assets and instead introduced two foundational concepts that still anchor banking regulation today (briefly previewed in Week 1's bank-level ratios): **Risk-Weighted Assets ($\text{RWA}$)** and the **Cooke Ratio**.

> [!abstract] Definition: Risk-Weighted Assets (RWA) and the Cooke Ratio
> Under Basel I, every balance-sheet exposure is scaled by a regulator-prescribed risk weight reflecting its broad risk category:
> $$
> \text{RWA} = \sum_{i} \left(\text{Risk Weight}_i \times \text{Exposure Amount}_i\right)
> $$
> The **Cooke Ratio** requires a bank's total regulatory capital to equal at least $8\%$ of its total risk-weighted assets:
> $$
> \frac{\text{Total Capital}}{\text{RWA}} \ge 8\%
> $$

Unpacking the $\text{RWA}$ formula makes its purpose immediately clear: index $i$ runs over every asset or exposure on the bank's books, $\text{Exposure Amount}_i$ is the monetary amount at risk (such as the loan's **face value**, the stated principal sum owed), and $\text{Risk Weight}_i$ is a multiplier reflecting how prone that category is to loss. Summing the products converts a messy mix of bonds, mortgages, and corporate loans into a single standardized yardstick—effectively measuring assets in "standard-corporate-loan-equivalent rupees." The Cooke Ratio then forces the bank's owners to fund at least $8$ paise out of every ₹$1$ of those risk-weighted rupees with regulatory capital.

In practice, Basel I sorted bank exposures into just four simple, fixed risk-weight buckets (using membership in the **OECD**—the Organisation for Economic Co-operation and Development, a group of largely advanced industrial economies—as its rough marker for sovereign and banking safety):

| Asset Category (Basel I) | Fixed Risk Weight |
| :--- | :---: |
| Domestic / OECD sovereign government bonds | $0\%$ |
| Claims on stable OECD banks | $20\%$ |
| Residential mortgages | $50\%$ |
| Standard corporate loans | $100\%$ |

Let us trace how this calculation works on a concrete portfolio.

> [!example] Example: Computing RWA and Capital Under Basel I
> A bank holds a portfolio consisting of three assets: ₹$100$ crore in standard corporate loans, ₹$10$ crore in government bonds, and ₹$50$ crore in residential mortgages. Using the Basel I fixed risk weights and the $8\%$ Cooke Ratio, calculate the bank's total Risk-Weighted Assets ($\text{RWA}$) and its minimum required capital.

**Solution:**
We multiply each asset's face value by its prescribed Basel I risk weight ($100\% = 1.00$ for standard corporate loans, $0\% = 0.00$ for domestic government bonds, and $50\% = 0.50$ for residential mortgages) and sum the three contributions:
$$
\begin{aligned}
\text{RWA} &= (1.00 \times 100) + (0.00 \times 10) + (0.50 \times 50) \\
           &= 100 + 0 + 25 = \text{₹}125\text{ crore}
\end{aligned}
$$
Notice the effect of risk weighting: although the bank's raw asset base is ₹$160$ crore ($100 + 10 + 50$), its risk-weighted asset base is only ₹$125$ crore because government bonds carry zero weight and residential mortgages count at half their face value. Applying the $8\%$ Cooke Ratio gives the minimum required regulatory capital:
$$
\text{Capital Required} = 8\% \times \text{₹}125\text{ crore} = \text{₹}10\text{ crore}
$$
Thus, the bank's owners must supply at least ₹$10$ crore in regulatory capital to back this ₹$160$ crore portfolio. $\blacksquare$

While Basel I succeeded brilliantly in establishing the first global capital floor, its greatest virtue—simplicity—quickly turned into its fatal flaw. Because *every* corporate loan carried the exact same $100\%$ risk weight regardless of borrower quality, lending ₹$100$ crore to a rock-solid, $\text{AAA}$-rated multinational corporation required the exact same ₹$8$ crore of capital as lending ₹$100$ crore to a highly speculative, $\text{B}$-rated startup (here $\text{AAA}$ and $\text{B}$ are independent letter-grade credit ratings measuring likelihood of default, running from $\text{AAA}$ for the safest borrowers down to $\text{D}$ for default—a scale we will examine in full in Section 2.3). Basel I also ignored **portfolio diversification** (spreading ₹$100$ crore across $100$ unrelated companies reduces joint loss risk compared with lending all ₹$100$ crore to one firm) and **borrower concentration**, because its formula simply adds weighted exposures linearly.

Think about the perverse incentive this crude bucketing created. If two ₹$100$ crore loans both lock up ₹$8$ crore of scarce owner equity, why settle for the slim **interest margin** charged to a safe $\text{AAA}$ borrower? *(Watch out for the overloaded word **margin** in finance: here, interest margin means the markup or gap between the interest rate a bank earns on a loan and the rate it pays to fund it with deposits; elsewhere in finance, margin can mean a profit ratio or cash collateral posted on a trade.)* Predictably, banks responded by shedding safe, low-yielding corporate loans and loading up on high-yield, high-risk borrowers inside the exact same $100\%$ bucket—a textbook case of within-bucket regulatory arbitrage that quietly left the global banking system holding far riskier credit than its tidy $8\%$ ratios suggested.

## Basel II (2004): Risk Sensitivity and the Three Pillars

To fix Basel I's blunt buckets and stop banks from gaming flat corporate weights, the BCBS published **Basel II** in 2004. Its central ambition was to align required capital tightly with actual credit quality while widening regulation beyond a single accounting ratio. Rather than resting everything on one formula, Basel II introduced a comprehensive **Three-Pillar Architecture**:

1. **Pillar 1 — Minimum Capital Requirements:** Broadened the explicit capital charge beyond **credit risk** (the risk that a borrower fails to repay principal or interest) and **market risk** (added after 1988 to cover losses when prices of traded bonds, equities, currencies, or commodities move adversely) to include a dedicated charge for **operational risk** (the risk of losses from failed internal processes, IT outages, human error, fraud, or legal events). Crucially, for credit risk, Basel II replaced flat corporate weights with two risk-sensitive engines (both dissected mechanically in Section 2.3): the **Standardised Approach (SA)**, which maps external credit ratings into granular risk weights—for instance, dropping an $\text{AAA}$-rated corporate's risk weight from $100\%$ down to $20\%$ and freeing up capital for productive lending—and the **Internal Ratings-Based (IRB) Approach**, which permits sophisticated, regulator-approved banks to feed estimates from their own statistical default models into a regulatory capital formula.
2. **Pillar 2 — Supervisory Review:** Recognised that mechanical formulas never capture every danger. Pillar 2 empowered national regulators to look *inside* each bank, audit its risk-management governance and capital-planning processes, and impose extra, bank-specific capital add-ons wherever important risks fell outside Pillar 1.
3. **Pillar 3 — Market Discipline:** Enlisted the marketplace as a second pair of eyes by requiring banks to publish structured disclosures covering their risk exposures, capital composition, and modelling assumptions. With transparent data, outside investors, trading counterparties, and large depositors could evaluate a bank's soundness directly—rewarding conservative banks with cheaper funding and penalising reckless ones.

For a few quiet years, Basel II looked like a triumph of quantitative risk management—until the **2007–2009 Global Financial Crisis** shattered that illusion. Giant international banks that appeared comfortably well-capitalised on paper, proudly reporting capital ratios well above $8\%$, collapsed or needed emergency taxpayer **bailouts** (state injections of public funds to prevent a bank's failure from freezing the entire economy) within a matter of months. How could "well-capitalised" banks vanish overnight? The crisis exposed four catastrophic blind spots in Basel II:

- **Flawed Risk Models and Ratings:** In the run-up to 2008, banks routinely bundled thousands of home loans together and sliced their pooled repayments into tiered tradable bonds called **mortgage-backed securities (MBS)** (a process known as **securitisation**, where each risk-ordered slice is called a *tranche*). External rating agencies stamped even complex, high-risk mortgage-backed securities with pristine $\text{AAA}$ ratings—underestimating the chance that home prices could fall nationwide at once—keeping their Basel II risk weights and capital charges deceptively tiny.
- **Poor Capital Quality:** Much of what Basel II allowed banks to count in the numerator of their $8\%$ ratio was not true common equity, but **hybrid or debt-like instruments**—securities combining debt features (such as fixed or expected interest payments) with equity-like labels. Because failing to honour those instruments could trigger bankruptcy, they could not actually absorb losses while a bank remained open as an active **going concern** (a live, operating business, as opposed to a failed bank already being shut down).
- **Excessive Leverage:** By leaning heavily on optimistic internal risk weights and $\text{AAA}$-rated structured securities, banks constructed colossal balance sheets balancing atop razor-thin slices of genuine owner equity. Even a modest drop in total asset values wiped out that tiny real-equity sliver.
- **Absence of Liquidity Safeguards:** Basel II focused on long-run solvency (assets exceeding liabilities) and ignored immediate cash survival. Many banks funded multi-decade assets with overnight and short-term wholesale borrowing. When market panic struck in 2008, wholesale lenders simply refused to roll over those short-term loans, evaporating cash overnight and proving that a bank that looks *solvent* on paper can still die instantaneously if it becomes *illiquid* (runs out of ready cash).

The overriding lesson of 2008 was burned permanently into modern banking regulation: **capital quantity is meaningless without capital quality and liquidity.**

## Basel III (2010 Onwards): Multi-Layered Micro- and Macroprudential Reforms

Finalised in 2010 and phased in across the 2010s (followed by post-crisis finalisation reforms tightening model outputs and standardised rules), **Basel III** did not throw away Basel II's Three Pillars; instead, it built a reinforced, multi-layered fortress around them. Its philosophical shift was just as important as its new numbers. Earlier accords were almost exclusively **microprudential**—focused on inspecting and strengthening each *individual* bank in isolation, like checking the health of one tree at a time. Basel III strengthened those microprudential rules *and* bolted on a **macroprudential** overlay—protecting the *entire forest* (the interconnected financial system) against synchronised credit booms, fire sales, and **procyclicality** (the dangerous feedback loop in which capital rules encourage extra lending during rosy booms and force abrupt credit freezes during recessions, examined formally in Section 2.4).

Here is every major building block of the Basel III reform package across its three pillars, liquidity architecture, and systemic safeguards (we will unpack the exact mechanics and formulas of the core capital, leverage, and liquidity rules right away in Section 2.2):

- **Pillar 1 — Capital Quality, Buffers, and Non-Viability:**
  - Raised minimum **Common Equity Tier 1 ($\text{CET1}$)**—pure share capital and retained profits, measured *after regulatory deductions* (stripping out intangible accounting items like goodwill that vanish during a crisis and cannot genuinely absorb losses)—to $4.5\%$ of $\text{RWA}$, placing true loss-absorbing equity front and centre.
  - Added a permanent **Capital Conservation Buffer (CCB)** of $2.5\%$ of $\text{RWA}$, held entirely in common equity (lifting effective normal-times $\text{CET1}$ from $4.5\%$ to $7\%$). If losses push a bank into this cushion, it is not shut down; instead, it faces automatic restrictions on **discretionary distributions**—optional payouts of profit such as shareholder dividends, share buybacks, and executive bonuses—so retained profits rebuild the buffer.
  - Added a macroprudential **Countercyclical Capital Buffer (CCyB)** ranging from $0\%$ to $2.5\%$ of $\text{RWA}$ in common equity, switched on during periods of excessive credit growth to cool overheating booms and released during downturns to keep loans flowing.
  - Introduced **capital loss absorption at the Point of Non-Viability (PONV)**—the regulatory trigger moment when a failing bank can no longer survive without extraordinary intervention. Every qualifying non-common capital instrument must contain terms allowing it to be permanently written off or forcibly converted into common shares at the PONV. This directly curbs **moral hazard** (the perverse tendency to take reckless risks when profits go to private investors while catastrophic losses fall on someone else), ensuring private capital holders rather than taxpayers absorb the blow during crisis resolution.
- **Pillar 1 — Enhanced Risk Coverage:**
  - Revised the standardised approaches for **credit risk**, **market risk**, **credit valuation adjustment (CVA) risk** (the market-value loss a bank suffers on a derivatives contract *before* a counterparty actually defaults, simply because that counterparty's creditworthiness deteriorates and markets discount its promise to pay), and **operational risk**, improving both risk sensitivity and comparability across banks.
  - Imposed **constraints on internal models** to eliminate unwarranted gaps in reported $\text{RWA}$ between banks holding virtually identical loan portfolios.
  - Strengthened **Counterparty Credit Risk (CCR)**—the risk that the opposite side of a derivatives or securities-financing trade defaults before final settlement, forcing the bank to replace a profitable contract at worse market prices. Basel III tightened exposure measurement, added capital incentives to clear derivatives through **Central Counterparties (CCPs)** (specialised clearinghouses that step into the middle of every trade—becoming the buyer to every seller and seller to every buyer—and collect daily collateral so one member's failure does not trigger domino collapses), introduced a new standardised approach for CCR, and applied higher capital charges to exposures *between* financial institutions (which tend to collapse together).
  - Reformed **securitisations** by reducing mechanical dependence on external credit ratings (remember the flawed $\text{AAA}$-rated MBS of 2008), simplifying and reducing the menu of allowable capital formulas, and imposing steeper capital charges on riskier tranches.
  - Established dedicated capital requirements for a bank's exposures to **CCPs** and for its **equity investments in funds** (so banks could not hide risky assets inside an investment fund to dodge capital charges).
  - Introduced a **revised output floor**, pegged to the Basel III standardised approaches, which places a hard lower cap on how much capital relief an internal-model bank can claim relative to the simpler standardised calculation.
- **Pillar 1 — Containing Leverage:** Introduced a non-risk-based **Leverage Ratio** covering both on- and off-balance-sheet exposures, with a global minimum of $3\%$, acting as a simple, model-free backstop against runaway balance-sheet growth even when risk weights appear low.
- **Pillar 2 — Risk Management, Supervision, and IRRBB:** Raised supervisory expectations around firm-wide risk governance, off-balance-sheet and securitisation risks, sound executive compensation practices (discouraging short-term bonus chasing), asset valuation practices, forward-looking stress testing, corporate governance, and **supervisory colleges** (standing cross-border groups where regulators from every country hosting a multinational bank share intelligence). It also delivered comprehensive guidance on **Interest Rate Risk in the Banking Book (IRRBB)**—the danger that shifts in interest rates squeeze a bank's traditional deposit-and-loan business (for instance, having to pay suddenly higher rates on short-term deposits while stuck earning old, fixed rates on long-term loans)—backed by richer disclosures, a stricter threshold for flagging outlier banks, and an updated standardised approach.
- **Pillar 3 — Revised Market Discipline:** Consolidated and strengthened disclosure rules across every Basel reform and introduced a **standardised dashboard of key prudential metrics** so investors can compare banks side by side without decoding incompatible reporting templates.
- **Global Liquidity Standards and Supervisory Monitoring:** Created two binding ratios—the **Liquidity Coverage Ratio (LCR)** to survive an acute $30$-day funding freeze, and the **Net Stable Funding Ratio (NSFR)** to maintain a durable structural funding match over a $1$-year horizon—grounded in the Committee's 2008 *Principles for Sound Liquidity Risk Management and Supervision* and reinforced by common supervisory monitoring metrics covering both **intraday liquidity** (tracking cash inflows and outflows minute by minute inside a single business day as payment systems settle) and longer-term horizons.
- **Systemically Important Banks (SIBs) and Large Exposures:** Built quantitative and qualitative methodologies to designate **Global Systemically Important Banks (G-SIBs)** and principles for national regulators to identify **Domestic Systemically Important Banks (D-SIBs)**—institutions so massive, complex, and interconnected ("too big to fail") that their collapse would shatter the broader economy. These giants must hold **Higher Loss Absorbency (HLA)** capital surcharges on top of standard requirements. In parallel, a **Large Exposures regime** sets hard ceilings on how much a bank can expose itself to any single borrower or closely linked group of counterparties, reining in concentrated losses and inter-bank entanglement.

Stepping back, the table below maps how three decades of crisis-driven evolution reshaped every dimension of global banking regulation:

| Feature | Basel I (1988) | Basel II (2004) | Basel III (2010 & Reforms) |
| :--- | :--- | :--- | :--- |
| **Core Focus** | First global credit capital floor | Risk-sensitive capital & $3$ pillars | Capital quality, macroprudential buffers, leverage, liquidity, systemic risk |
| **Credit Risk Weights** | Crude fixed weights ($0\%, 20\%, 50\%, 100\%$) | External ratings (SA) or internal models (IRB) | Revised SA, constrained IRB, output floor, reformed securitisation/CCR |
| **Risks Covered** | Credit risk (later market risk) | Credit, market, and operational risk | Credit, market, operational, CVA, CCR, IRRBB, liquidity, systemic risk |
| **Capital Quality & Buffers** | $8\%$ total capital (Cooke Ratio) | $8\%$ total capital; weak equity definition | $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, Total $\ge 8\%$ + CCB ($2.5\%$) + CCyB ($0\%$–$2.5\%$) + PONV |
| **Non-Risk Backstop & Liquidity** | None | None | Leverage Ratio ($\ge 3\%$), LCR ($30$-day), NSFR ($1$-year) |
| **Systemic Oversight** | None | Microprudential focus | G-SIB / D-SIB surcharges & Large Exposures regime |

Even a framework this thorough, however, is not a permanent cure-all. Regulation evolves against profit-seeking markets that constantly adapt around every new rule.

> [!warning] Regulation Is an Ongoing Game of Cat and Mouse
> A common misconception is that Basel III permanently solved banking risk. In reality, three structural limitations persist:
> 1. **Historical Lag:** Risk weights are not immutable laws of physics; they are regulatory judgements calibrated on past crisis data that can lag rapid financial innovation and abrupt economic shifts.
> 2. **Shadow Banking Arbitrage:** Tightening capital rules on regulated banks makes bank lending costlier, incentivising risky credit activity to migrate off balance sheet into less-regulated shadow banking sectors where supervisors have dimmer visibility.
> 3. **Non-Binding Global Enforcement:** The Basel Committee holds *no* statutory legal power—its accords are international soft law that each nation must translate into domestic legislation. Developed economies often impose stricter rules and tougher stress tests, whereas developing economies may phase rules in more slowly or exempt smaller regional banks, allowing cross-border regulatory divergence to persist.

> [!summary] Evolution of the Basel Framework
> Each Basel Accord emerged directly from vulnerabilities exposed by its predecessor. Basel I set the first global floor using flat weights; Basel II introduced risk-sensitive weighting and the Three-Pillar architecture; Basel III added high-quality equity requirements, capital buffers, leverage backstops, global liquidity standards, and systemic risk controls.

---

# 2.2 Financial Stability, Capital Quality, and the Basel III Stability Stack

Section 2.1 ended with the hard-won lesson of 2008: headline capital ratios mean nothing without high-quality equity to absorb real-time losses and liquid cash to survive market panics. Now let us open up the hood of Basel III and inspect *how* its layers actually work—starting with a crucial piece of banking intuition that trips up almost every newcomer to finance.

When people hear that a bank must "hold $8\%$ capital," they often picture the bank locking $8\%$ of its depositors' cash inside a steel vault. That picture is **backwards**. **Cash** sits on the *left (Assets)* side of a bank's balance sheet—it is something the bank *owns* (and is governed by reserve and liquidity rules like CRR, SLR, and the liquidity ratios below). **Capital** sits on the *right (Liabilities & Equity)* side of the balance sheet—it describes *who funded* the bank's assets. Specifically, capital measures the share of assets financed by the bank's owners and long-term loss-absorbing investors rather than by depositors. It answers one fundamental question: *by how many rupees can our loans shrink before we no longer have enough assets left to pay back every depositor in full?*

## Capital Quality Tiers and Loss-Absorption Hierarchy

With that balance-sheet picture clear, ask what **financial stability** actually means for a bank. It does *not* mean the bank never suffers a loan default—defaults are an ordinary part of lending. Rather, it means the bank can absorb heavy losses *and continue lending* through a severe economic downturn without collapsing or demanding a taxpayer bailout.

To see *how* a loss gets absorbed in real time, return to the balance-sheet identity $\text{Assets} = \text{Liabilities} + \text{Equity}$. Suppose a bank writes off ₹$4$ crore of hopeless loans. Its Assets side immediately drops by ₹$4$ crore. Do depositors call up and politely volunteer to shrink their savings accounts by ₹$4$ crore? Of course not—depositors' claims on the Liabilities side remain completely unchanged. To keep the two sides balanced, the bank's **own common equity** must shrink rupee-for-rupee by ₹$4$ crore. In 2008, many banks met the headline $8\%$ ratio on paper yet failed precisely because too much of their counted "capital" consisted of debt-like instruments that *could not* shrink automatically like equity while the bank was still open.

Basel III ended that illusion by stopping regulators from treating every capital rupee equally. Instead, it arranges regulatory capital into a strict **three-tier quality hierarchy**, ranked by permanence (whether the bank ever has to repay it) and **loss-absorption order** (who stands first in line to take the financial hit):

> [!abstract] Definition: Basel III Capital Tiers
> 1. **Common Equity Tier 1 ($\text{CET1}$):** Share capital and retained earnings. This is the highest-quality, **going-concern** capital—it takes the *first hit* immediately when a bank writes off losses, keeping the bank open and protecting depositors.
> 2. **Additional Tier 1 ($\text{AT1}$):** Going-concern instruments such as qualifying non-cumulative preferred shares or perpetual contingent instruments that absorb losses next, after $\text{CET1}$ is depleted. Together, $\text{CET1} + \text{AT1} = \text{Total Tier 1 Capital}$.
> 3. **Tier 2 Capital:** Supplementary, **gone-concern** capital such as qualifying subordinated debt. Tier 2 capital does not keep an operating bank afloat during normal stress; instead, it protects depositors and senior creditors primarily if the bank enters insolvency or liquidation (or at the Point of Non-Viability).

Every adjective inside those three tiers carries a precise mechanical job:

- In **$\text{CET1}$**, common (ordinary) shares come with **no repayment date** (a shareholder who wants out can sell the share to another investor on the stock market, but cannot demand cash back from the bank itself) and **optional dividends** (if profits dry up, the bank can pay zero dividend without breaking any contract). Both share capital and retained earnings therefore stay permanently trapped inside the bank, absorbing day-to-day losses silently so the bank stays open as a **going concern**.
- In **$\text{AT1}$**, the instruments sit one rung below $\text{CET1}$ in quality yet still operate on a going-concern basis—and every word in their name guarantees they will not trip the bank into bankruptcy during stress:
  - *Preferred shares* pay their holders a dividend before common shareholders receive anything (typically without voting rights).
  - *Non-cumulative* means that if the bank skips an annual dividend or coupon during a crisis, that skipped payment is cancelled *forever*—it does not pile up as an overdue IOU that must be repaid next year.
  - *Perpetual* means the instrument has no fixed maturity date forcing the bank to come up with principal during a market crunch.
  - *Contingent* means the contract includes a built-in emergency trigger (often seen in contingent convertible bonds, or CoCos): if the bank's $\text{CET1}$ drops below a preset danger line—or hits the Point of Non-Viability—the $\text{AT1}$ instrument is automatically written down or converted into ordinary common shares, instantly wiping out the claim and replenishing common equity.
- In **Tier 2**, **subordinated debt** works like a standard long-term bond—it has a fixed repayment date and mandatory scheduled interest payments, so if a *living* bank stops paying interest on Tier 2 debt, bondholders can declare default. That is why it cannot save an active bank during ordinary stress. Instead, "subordinated" (meaning *junior*) defines its spot at the back of the **liquidation queue**: if the bank *does* fail and becomes a **gone concern** (or reaches the Point of Non-Viability), liquidators sell off the remaining loans and pay back depositors and senior bondholders *first*; subordinated Tier 2 bondholders receive only whatever scraps remain, acting as a second airbag that shields depositors and taxpayers during failure.

Why does this composition inside the $8\%$ numerator matter so dramatically when a crisis hits? Let us compare two banks reporting identical headline capital ratios.

> [!example] Example: Capital Quality vs. Capital Quantity Under Stress
> Bank A and Bank B each report an identical Total Capital Ratio of $8\%$ of $\text{RWA}$. However, Bank A holds $3\%$ in $\text{CET1}$ and $5\%$ in Tier 2 subordinated debt, whereas Bank B holds $7\%$ in $\text{CET1}$ and $1\%$ in Tier 2 debt. Both banks suffer a sudden loss equal to $4\%$ of their $\text{RWA}$. Determine the outcome for each bank and explain why capital composition is decisive.

**Solution:**
Because operating losses on a live bank's loan book are written off directly against going-concern $\text{CET1}$ *first*—Tier 2 subordinated debt cannot step in to cancel an operating loss while the bank continues running—we deduct the $4\%$ shock straight from each bank's $\text{CET1}$ layer:
- **Bank A:** Its $\text{CET1}$ drops from $3\%$ to
  $$
  3\% - 4\% = -1\%
  $$
  Its entire going-concern equity cushion is completely exhausted and turns negative, triggering insolvency and regulatory closure—even though it held $5\%$ in Tier 2 subordinated debt on paper (that Tier 2 layer will only absorb the remaining $1\%$ loss during liquidation to protect depositors).
- **Bank B:** Its $\text{CET1}$ falls from $7\%$ to
  $$
  7\% - 4\% = 3\%
  $$
  It absorbs the entire $4\%$ shock cleanly inside its common-equity layer, remains solvent as a going concern, and keeps its doors open to serve depositors.

Despite posting the exact same $8\%$ total capital before the shock, only Bank B survives. This is precisely why Basel III places its heaviest weight on $\text{CET1}$ rather than letting banks stuff their capital ratios with Tier 2 debt. $\blacksquare$

## Minimum Capital Requirements and the Cliff-Edge Problem

To make sure no bank ever repeats Bank A's hollow balance sheet, Basel III locks in three **nested**, non-negotiable base capital floors that every bank must satisfy at all times, each expressed as a percentage of $\text{RWA}$ (before adding any buffers):

- **Minimum $\text{CET1}$ Ratio:** $\ge 4.5\%$ of $\text{RWA}$
- **Minimum Total Tier 1 Capital Ratio ($\text{CET1} + \text{AT1}$):** $\ge 6.0\%$ of $\text{RWA}$
- **Minimum Total Capital Ratio ($\text{Tier 1} + \text{Tier 2}$):** $\ge 8.0\%$ of $\text{RWA}$

Notice how these nested ratios cap a bank's reliance on lower-quality tiers. Out of the $8.0\%$ global minimum, at least $4.5$ percentage points *must* be pure $\text{CET1}$. $\text{AT1}$ can fill at most $6.0\% - 4.5\% = 1.5$ percentage points toward the Tier 1 floor, and Tier 2 can fill at most $8.0\% - 6.0\% = 2.0$ percentage points toward the Total Capital floor—whereas extra $\text{CET1}$ is always welcome to substitute upward and satisfy every tier (a bank funded with $8.0\%$ pure $\text{CET1}$ satisfies all three rules effortlessly).

Remember from Section 2.1 that Basel rules act as a *global floor*; national supervisors are always free to set stricter domestic standards. In India, the **Reserve Bank of India (RBI)** mandates a more conservative minimum total **Capital to Risk-Weighted Assets Ratio ($\text{CRAR}$)**—India's domestic name for the Total Capital Adequacy Ratio—of **$9\%$** (before buffers), reflecting a deliberately cautious regulatory stance.

Now step into a regulator's shoes and ask a subtle design question: what happens if you draw *only* a bare minimum hard line, such as $4.5\%$ $\text{CET1}$, with severe sanctions the instant a bank touches $4.49\%$? You walk straight into the **cliff-edge problem**. If a bank operates right at $4.5\%$, even a tiny, routine bump in loan defaults throws it over the statutory cliff from "fully compliant" to "legally failing" overnight. That binary jump triggers abrupt regulatory intervention, terrifies depositors and wholesale lenders, fuels market panic, and can spark the very bank run regulation was built to prevent. Worse, banks become *afraid to actually use* their capital during a recession, hoarding it instead of absorbing losses. Rather than a sheer cliff, regulators needed a wide, compressible shock-absorbing strip sitting *above* the minimum floor—so losses inflict **graduated consequences** and nudge the bank to rebuild itself quietly.

## Capital Buffers: Graduated Absorption and Macroprudential Control

Basel III eliminates the cliff-edge problem *and* softens economy-wide boom-bust cycles through **two distinct capital buffers** stacked directly on top of the base minimums. Both buffers must be funded **$100\%$ with top-quality $\text{CET1}$ capital**, ensuring the shock absorber can absorb losses immediately on a going-concern basis.

The first buffer is **permanent** and always switched on to give every individual bank a self-healing runway:

> [!abstract] Definition: Capital Conservation Buffer (CCB)
> The **Capital Conservation Buffer (CCB)** is a permanent cushion equal to $2.5\%$ of $\text{RWA}$ held in $\text{CET1}$ on top of the base minimum. Globally, it lifts the effective normal-times $\text{CET1}$ requirement from $4.5\%$ to $7.0\%$ (and total capital from $8.0\%$ to $10.5\%$; under RBI rules, from $9.0\%$ to $11.5\%$).

How does the CCB avoid the cliff edge? Dipping into the CCB during a downturn does *not* constitute regulatory failure, revoke the bank's licence, or shut the bank down—that is literally what the buffer is there to absorb. Instead, crossing below $7.0\%$ $\text{CET1}$ turns on automatic, progressively tighter brakes on discretionary cash flowing *out* to owners and executives: **dividends** (cash profit shares paid to stockholders), **share buybacks** (when a bank uses its own cash to buy back its shares from investors, shrinking its equity base just like a dividend), and **executive bonuses**. By locking profits inside the bank, retained earnings naturally rebuild $\text{CET1}$. For example, the $2.5\%$-wide global CCB (spanning $\text{CET1}$ from $4.5\%$ to $7.0\%$) is divided into four equal quartiles; if a bank's $\text{CET1}$ ratio drops from $7.0\%$ down to $5.5\%$, it has only $5.5\% - 4.5\% = 1.0\%$ of the $2.5\%$ buffer remaining ($40\%$ of the buffer width), placing it inside the **second quartile** and legally requiring it to retain at least **$80\%$** of its earnings (paying out at most $20\%$) until the full buffer is restored.

While the CCB is permanent and microprudential (protecting each bank through its own shocks), the second buffer is **dynamic and macroprudential**—a central-bank dial turned up and down across the entire financial system:

> [!abstract] Definition: Countercyclical Capital Buffer (CCyB)
> The **Countercyclical Capital Buffer (CCyB)** is a variable common-equity buffer set by national regulators between $0\%$ and $2.5\%$ of $\text{RWA}$. Supervisors activate and raise it during periods of excessive, credit-fuelled economic booms to accumulate extra capital reserves, and release it back toward $0\%$ when a recession strikes.

Notice why the word *countercyclical* describes this mechanism so neatly: it pushes *against* the mood swings of the credit cycle. During an exuberant boom—when rapid lending is inflating property and asset bubbles and bank profits are overflowing—raising the CCyB makes reckless lending slightly more capital-expensive and banks away extra equity while raising capital is cheap. Then, when a recession inevitably hits and defaults climb, releasing the CCyB back toward $0\%$ instantly unlocks that stockpiled regulatory capital. Banks can absorb losses *without* slamming the brakes on loans to creditworthy households and factories precisely when the economy depends on credit most.

## Non-Risk-Based Leverage Ratio and Global Liquidity Standards

Suppose a bank proudly satisfies every $\text{CET1}$ floor, its full $2.5\%$ CCB, and any active CCyB. Could it *still* blow up like the banks of 2008? Yes—through either of two remaining loopholes. First, because every ratio above has **$\text{RWA}$** in its denominator, a bank with overly optimistic risk weights (or gigantic holdings of supposedly "low-risk" assets that suddenly turn toxic) can make a razor-thin equity base look comfortably large. Second, as 2008 proved, capital only measures *solvency*; a completely solvent bank can still collapse inside a week if short-term lenders flee and drain its cash. Basel III seals both exits with one **non-risk-weighted leverage backstop** and **two complementary liquidity ratios**.

First comes the raw, model-free backstop against $\text{RWA}$ compression:

> [!abstract] Definition: Basel III Leverage Ratio
> The **Leverage Ratio** is a simple, non-modelled backstop that ignores risk weights entirely and compares Tier 1 capital against total on- and off-balance-sheet exposure:
> $$
> \text{Leverage Ratio} = \frac{\text{Tier 1 Capital}}{\text{Total Exposure (On- and Off-Balance Sheet)}} \ge 3\%
> $$

Unpacking this fraction shows why regulators call it a backstop. The numerator allows only going-concern **Tier 1 capital** ($\text{CET1} + \text{AT1}$). The denominator counts **every rupee of total exposure without risk-weight discounting**—not only standard balance-sheet assets (loans and bonds), but also **off-balance-sheet commitments** such as derivatives, financial guarantees, and credit lines. Flipping the $3\%$ threshold gives quick intuition: $\frac{1}{0.03} \approx 33.3$, meaning a bank's total on- and off-balance-sheet footprint can never exceed roughly $33.3$ times its Tier 1 capital. Even if an internal model insists a ₹$1{,}000$ crore portfolio carries a minuscule risk weight, the bank cannot shrink the Leverage Ratio denominator by tweaking statistical parameters.

Second, to guard directly against both sudden bank runs and chronic maturity mismatches (the structural gap between overnight deposits and multi-decade loans introduced in Week 1), Basel III anchors funding safety on two complementary **global liquidity standards** operating over different time horizons:

1. **Liquidity Coverage Ratio ($\text{LCR}$) — Short-Term Stress Survival:** Forces a bank to maintain a war chest of **High-Quality Liquid Assets ($\text{HQLA}$)**—assets like cash and **unencumbered** sovereign bonds ("unencumbered" means completely free and clear, *not* already pledged as collateral to another lender, so they can be sold or converted into central-bank cash immediately with minimal loss of value)—large enough to survive an acute, supervisor-specified **$30$-day** funding freeze:
   $$
   \text{LCR} = \frac{\text{Stock of HQLA}}{\text{Total Net Cash Outflows over } 30\text{-Day Stress Period}} \ge 100\%
   $$
   Here, the denominator measures the bank's projected stressed cash drain over $30$ turbulent days—expected withdrawals by fleeing wholesale lenders, partial runs on retail deposits, and drawdowns on customer credit lines, *minus* expected contractual cash inflows from repaying borrowers (capped by supervisors so a bank cannot rely purely on promised inflows arriving on time). As a quick intuition check, if a severe $30$-day panic would drain a net ₹$100$ crore out the door, $\text{LCR} \ge 100\%$ requires at least ₹$100$ crore sitting ready in cash and unencumbered sovereign bonds—buying management and the central bank a crucial $30$-day window to stabilise the institution.

2. **Net Stable Funding Ratio ($\text{NSFR}$) — Long-Term Structural Stability:** While the $\text{LCR}$ asks *"can you survive next month's panic?"*, the $\text{NSFR}$ zooms out to a **$1$-year** horizon across the entire balance sheet to prevent the fragility from building up in the first place. It stops banks from financing illiquid, slow-maturing assets (such as $20$-year residential mortgages or long-term corporate factory loans) with flighty overnight wholesale borrowings:
   $$
   \text{NSFR} = \frac{\text{Available Amount of Stable Funding (ASF)}}{\text{Required Amount of Stable Funding (RSF)}} \ge 100\%
   $$
   Each funding source on the liabilities-and-equity side receives a regulatory stability factor reflecting how likely it is to stay put for at least a year—owners' equity, long-term bonds, and sticky household deposits earn high **$\text{ASF}$** weights, whereas volatile overnight wholesale debt earns very low weights. On the assets side, illiquid long-term loans carry high **$\text{RSF}$** weights (demanding patient funding), while cash and short-term sovereign bonds carry tiny weights. Requiring $\text{ASF} \ge \text{RSF}$ locks the bank's slow assets onto durable, long-term funding.

Putting every piece from Sections 2.1 and 2.2 side by side shows why modern regulators speak of Basel III not as a single capital hurdle, but as an interlocking **Stability Stack**—if one wall bends under an unexpected kind of crisis, the next wall catches the blow:

| Layer of the Basel III Stability Stack | Metric / Requirement | Primary Purpose |
| :--- | :--- | :--- |
| **1. Base Minimum Capital** | $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, Total $\ge 8\%$ (RBI: $9\%$) | Non-negotiable solvency floor with loss-absorbing equity priority |
| **2. Capital Conservation Buffer (CCB)** | $+2.5\%$ $\text{CET1}$ (effective $\text{CET1} = 7\%$; Total $= 10.5\%$, RBI $= 11.5\%$) | Eliminates cliff-edge failure via graduated payout restrictions |
| **3. Countercyclical Buffer (CCyB)** | $0\%$–$2.5\%$ $\text{CET1}$ (macroprudential) | Builds capital in credit booms; released in downturns to sustain lending |
| **4. Leverage Ratio Backstop** | $\text{Tier 1} / \text{Total Exposure} \ge 3\%$ | Model-free safeguard against $\text{RWA}$ gaming and excess balance-sheet size |
| **5. Liquidity Standards** | $\text{LCR}$ ($30$-day stress) & $\text{NSFR}$ ($1$-year structural) | Prevents sudden funding-freeze collapses and maturity mismatches |
| **6. Systemic Surcharges & Limits** | G-SIB / D-SIB HLA surcharges & Large Exposures regime | Contains "too-big-to-fail" contagion and concentrated counterparty risk |

> [!summary] Basel III Financial Stability Stack
> Financial stability under Basel III relies on layered defences: tiered capital quality puts $\text{CET1}$ on the front line, conservation and countercyclical buffers prevent abrupt cliff-edge failures and credit crunches, the unweighted $3\%$ leverage ratio backstops internal models, and the $\text{LCR}$ and $\text{NSFR}$ ensure survival through both $30$-day freezes and structural funding mismatches.

---

# 2.3 Credit Risk Measurement Approaches: Standardised Approach (SA) vs. IRB

In Section 2.2, we dissected the *numerator* of bank solvency—checking which tiers of capital genuinely absorb losses, stacking buffers above the minimum floor, and bolting on leverage and liquidity guardrails. Yet every single capital requirement in that stack—from the $4.5\%$ $\text{CET1}$ base floor up to the RBI's $11.5\%$ total threshold with the CCB—is stated as a percentage of **Risk-Weighted Assets ($\text{RWA}$)**, the *denominator*. That leaves a vital operational question: *when a loan lands on a credit officer's desk, how exactly does the bank assign its risk weight?* Under Basel II and Basel III, banks measure credit-risk $\text{RWA}$ through one of two frameworks (subject to supervisory approval): the **Standardised Approach (SA)** or the **Internal Ratings-Based (IRB) Approach**.

## The Standardised Approach (SA)

Not every bank possesses decades of clean historical default records, large quantitative modelling teams, or the governance budgets required to build and audit custom statistical risk engines. The **Standardised Approach (SA)** offers a practical, transparent, and scalable alternative used by small and mid-sized banks worldwide—and in India, by most commercial banks outside the very largest institutions. Instead of asking banks to estimate default probabilities themselves, regulators publish lookup tables that map borrower types and third-party credit grades directly to fixed risk weights.

Under the Standardised Approach, calculating regulatory capital for any loan follows a clean two-step sequence:

1. Multiply the loan's **exposure amount** (the total rupee balance at risk) by its regulator-prescribed **risk weight** to compute its $\text{RWA}$:
   $$
   \text{RWA} = \text{Risk Weight} \times \text{Exposure Amount}
   $$
2. Multiply total $\text{RWA}$ across the portfolio by the applicable **minimum Capital Adequacy Ratio** ($\text{Minimum CAR}$—equal to $8\%$ globally under Basel norms, or $9\%$ under RBI norms before adding buffers):
   $$
   \text{Required Capital} = \text{Minimum CAR} \times \text{RWA}
   $$

Where do the risk weights for corporate borrowers come from? Rather than letting each bank grade its own clients, SA plugs in assessments from independent third-party **external credit rating agencies**—including domestic Indian agencies such as **CRISIL** and **ICRA**, and global agencies such as **Fitch**, **S&P**, and **Moody's**. Think of a rating agency as an independent grader issuing a financial health report card: its analysts audit a company's balance sheet, earnings stability, cash flows, debt burden, and industry risks, and condense default likelihood into a letter grade. Ratings span **eight broad letter tiers**, descending from **$\text{AAA}$** (strongest capacity to repay, lowest default risk) down to **$\text{C}$** and **$\text{D}$** (imminent or actual default), with $+$ and $-$ signs—called *notches*—distinguishing finer steps inside each band (for example, $\text{A}+$, $\text{A}$, and $\text{A}-$; Moody's applies an equivalent scale from $\text{Aaa}$ down to $\text{C}$). Grades **$\text{AAA}$ through $\text{BBB}$** are designated **investment grade**, signalling acceptable default risk suitable for cautious institutional investors, whereas grades below $\text{BBB}$ (**$\text{BB}$, $\text{B}$, $\text{C}$, $\text{D}$**) are classified as **speculative / non-investment grade** (often called "high-yield" or informally "junk" debt), where historical default rates climb steeply.

For corporate exposures—including **Small and Medium-sized Enterprises (SMEs)**, which are smaller commercial businesses typically operating with thinner financial buffers and fewer formal disclosures—the typical Standardised Approach lookup table maps external ratings to risk weights as follows:

| External Credit Rating (Corporate) | Typical SA Risk Weight |
| :--- | :---: |
| $\text{AAA}$ to $\text{AA}-$ | $20\%$ |
| $\text{A}+$ to $\text{A}-$ | $50\%$ |
| $\text{BBB}+$ to $\text{BB}-$ | $100\%$ |
| Below $\text{BB}-$ (and weak ratings below $\text{B}-$) | $150\%$ |
| Unrated corporate / SME | $100\%$ |

Notice the massive leap in sensitivity compared with Basel I's blunt $100\%$ bucket for *every* company: a pristine $\text{AAA}$ multinational now consumes just one-fifth as much capital ($20\%$) as an average $\text{BBB}$ borrower ($100\%$), while a distressed firm rated below $\text{BB}-$ demands one-and-a-half times as much ($150\%$).

What about borrowers that do not carry corporate credit ratings, such as households, credit card users, or the national government? Non-corporate asset classes receive distinct SA risk weights calibrated to their empirical loss volatility, diversification, and collateral quality. One subtle distinction appears immediately in the sovereign row: a national government borrowing in its *own* currency controls both taxation and its central bank, meaning it can technically print local currency to honour domestic debt (exposing domestic lenders to inflation rather than outright legal default). By contrast, a government *cannot* print foreign currency such as US dollars, so if its foreign-exchange reserves run dry, *foreign* creditors lending in external currency face very real sovereign default risk—as illustrated starkly by Sri Lanka's foreign-debt default. Similarly, everyday retail loans earn a lower $75\%$ weight than single corporate loans because they are **small-ticket** (individually small amounts spread across thousands or millions of unrelated households, allowing individual defaults to average out cleanly by the Law of Large Numbers), while **commercial real estate** (office buildings, malls, hotels) stays at $100\%$ because tenant rents swing heavily with business cycles and loss severity is much higher than on family-occupied homes. At the high end, **credit card receivables** (the unpaid balances that cardholders currently owe the bank—an *asset* on the bank's books) carry an elevated $125\%$ weight under RBI rules because they have zero collateral backing and financially stressed consumers frequently draw cards to their maximum limit right before defaulting.

| Asset Class (Standardised Approach) | Typical SA Risk Weight | Rationale / Policy Note |
| :--- | :---: | :--- |
| Cash on hand | $0\%$ | Liquid asset already held; zero default risk |
| Domestic sovereign government bonds | $0\%$ | Domestic government can print local currency to honour domestic debt (note: *foreign* investors in sovereign bonds still face default risk, e.g., Sri Lanka's foreign-debt default) |
| Residential mortgage loans | $35\%$ | Stable residential collateral (reduced from $50\%$ under Basel I to support housing credit) |
| Retail loans to individuals | $75\%$ | Diversified small-ticket personal portfolios |
| Commercial real estate loans | $100\%$ | Higher historical loss volatility than residential property |
| Unrated SME loans | $100\%$ | Information gap in informal/semi-formal sector |
| Credit card receivables (RBI example) | $125\%$ | Unsecured high-risk retail credit; raised from $100\%$ to cool rapid unsecured growth |

Let us revisit the exact ₹$160$ crore portfolio from Section 2.1 (specifying now that the corporate borrower is $\text{A}$-rated) to see how sharply risk-sensitive weighting lowers required capital compared with Basel I—and compared with ignoring risk weights entirely on **nominal assets** (raw, unadjusted face values on the balance sheet).

> [!example] Example: Multi-Asset Portfolio Under the Standardised Approach vs. Basel I
> A bank holds three assets: ₹$100$ crore in loans to an $\text{A}$-rated corporate borrower, ₹$10$ crore in $\text{AAA}$-rated domestic government bonds, and ₹$50$ crore in residential mortgages.
> 1. Calculate the bank's total $\text{RWA}$ under the Standardised Approach and its required capital under RBI's $9\%$ minimum ratio.
> 2. Compare this with Basel I fixed risk weights (and with an unweighted flat $8\%$ charge on total nominal assets).

**Solution:**
1. Under the Standardised Approach, we pull each asset's weight from the tables above: the $\text{A}$-rated corporate loan takes $50\%$ ($0.50$), the $\text{AAA}$-rated domestic sovereign bonds take $0\%$ ($0.00$), and the residential mortgages take $35\%$ ($0.35$). Multiplying and summing yields:
   $$
   \begin{aligned}
   \text{RWA}_{\text{SA}} &= (0.50 \times 100) + (0.00 \times 10) + (0.35 \times 50) \\
                          &= 50 + 0 + 17.5 = \text{₹}67.5\text{ crore}
   \end{aligned}
   $$
   Applying RBI's $9\%$ minimum capital floor (before buffers) gives:
   $$
   \text{Capital Required}_{\text{RBI}} = 9\% \times \text{₹}67.5\text{ crore} = \text{₹}6.075\text{ crore}
   $$
   *(For comparison, under the global $8\%$ Basel floor, the bank would need only $8\% \times \text{₹}67.5\text{ crore} = \text{₹}5.4\text{ crore}$.)*
2. Under **Basel I's fixed weights** ($100\%$ corporate, $0\%$ government bonds, $50\%$ mortgages—computed in Section 2.1), the very same ₹$160$ crore portfolio produced $\text{RWA}_{\text{Basel I}} = \text{₹}125\text{ crore}$ and required $8\% \times \text{₹}125\text{ crore} = \text{₹}10\text{ crore}$ in capital—nearly ₹$4$ crore more than under SA, even though RBI's required ratio ($9\%$) is *stricter* than Basel I's ($8\%$). Measured against a crude unweighted flat $8\%$ charge on all ₹$160$ crore of raw nominal assets ($0.08 \times 160 = \text{₹}12.8\text{ crore}$), the Standardised Approach cuts required capital by over ₹$6.7$ crore ($12.8 - 6.075 = \text{₹}6.725\text{ crore}$)—directly rewarding the bank for lending to higher-rated borrowers and holding safer asset classes. $\blacksquare$

## Credit Risk Mitigation (CRM) and Collateral Offsets

Up to this point, we have priced each corporate loan solely on the standalone rating of the *borrower*. But suppose a bank lends to a risky $\text{B}+$-rated company and insists on security—taking high-quality financial **collateral** (assets pledged by the borrower that the bank can legally seize and sell if default happens) or a strong third-party **guarantee**. Clearly, the bank faces far less potential loss on a secured loan than on an unsecured one. Under Basel **Credit Risk Mitigation (CRM)** rules, eligible collateral and guarantees reduce the loan's effective risk weight through one of two approved methods:

- **Simple Approach:** Works by direct weight substitution. For the rupee portion of the loan covered by eligible collateral, the *collateral's risk weight* simply substitutes for the *borrower's risk weight*. Any leftover, uncovered portion keeps the borrower's original, higher risk weight.
- **Comprehensive Approach:** Takes a more market-sensitive step by adjusting both the exposure amount and the collateral's current market value using **volatility haircuts** to guard against unfavourable price moves before the bank can sell the collateral. *(Note the finance meaning of **haircut**: it is a percentage safety discount shaved off an asset's market value—and, if the exposure itself fluctuates, an upward buffer added to the exposure—reflecting how much its price could drop during liquidation. As a quick intuition check, if a borrower pledges ₹$100$ crore of corporate bonds carrying a $10\%$ volatility haircut, the bank can count only ₹$90$ crore of effective protection when computing residual exposure.)*

Let us watch the Simple Approach carve down a loan's $\text{RWA}$ on a concrete corporate facility.

> [!example] Example: Collateral-Mitigated RWA Under the Simple Approach
> A bank has an ₹$80$ crore loan exposure to a $\text{B}+$-rated corporate borrower carrying a $150\%$ risk weight. The loan is secured by ₹$70$ crore of $\text{A}$-rated corporate bonds, which carry a $50\%$ risk weight. Compute the loan's unmitigated $\text{RWA}$ and its collateral-mitigated $\text{RWA}$ under the Simple Approach.

**Solution:**
Without recognising collateral, the entire ₹$80$ crore exposure inherits the $\text{B}+$-rated borrower's steep $150\%$ risk weight:
$$
\text{RWA}_{\text{unmitigated}} = 1.50 \times 80 = \text{₹}120\text{ crore}
$$
Under the **Simple Approach**, we split the ₹$80$ crore loan into its secured and unsecured slices:
- The **₹$70$ crore secured slice** swaps out the borrower's $150\%$ weight and adopts the $\text{A}$-rated bond collateral's $50\%$ weight (if the borrower defaults, the bank seizes and sells the $\text{A}$-rated bonds, so its real credit risk sits with the $\text{A}$-rated bond issuer).
- The remaining **₹$10$ crore unsecured slice** ($80 - 70$) has no protection and retains the borrower's original $150\%$ weight.

Adding the two slices gives:
$$
\begin{aligned}
\text{RWA}_{\text{mitigated}} &= (0.50 \times 70) + (1.50 \times 10) \\
                              &= 35 + 15 = \text{₹}50\text{ crore}
\end{aligned}
$$
Securing the loan with ₹$70$ crore of strong bonds slashes its $\text{RWA}$ from ₹$120$ crore all the way down to ₹$50$ crore—eliminating ₹$70$ crore of risk-weighted exposure and dramatically cutting the regulatory capital tied up in the deal. $\blacksquare$

> [!note] Practical Strategy: Gold Loans and Collateral Offsets (Deductibles)
> Not all physical collateral is equally easy to convert into cash during a default. A specialised chemical factory can sit unsold for years; a residential house moves faster; **gold** trades continuously in deep, transparent markets and can be auctioned almost immediately. Under RBI and Basel mitigation mechanics, ultra-liquid eligible collateral and reserves—such as cash, foreign-exchange cash holdings, and qualifying **gold-backed loans** (for example, a ₹$10$ lakh loan secured by ₹$15$ lakh of pledged gold, giving a comfortable **overcollateralisation** margin where collateral exceeds the loan amount)—can be treated as **deductibles / offsets** against risk-weighted exposures, reducing their effective incremental risk weight to $0\%$. Consequently, a capital-constrained bank can grow its gold-loan portfolio to earn healthy interest income and organically build future Tier 1 capital via retained profits *without* adding a single rupee to its $\text{RWA}$ denominator.

## Strengths and Limitations of the Standardised Approach

The Standardised Approach succeeds because it is simple to compute, inexpensive to maintain, easy for regulators to audit, and directly comparable across every bank in a country. It rewards prudent lending to stronger borrowers, discourages reckless bets on distressed firms, and gives corporations a concrete financial incentive (cheaper bank loans) to pursue strong external ratings. Yet outsourcing risk measurement to external rating lookup tables leaves **four important structural limitations**:

1. **The Unrated Borrower Puzzle:** Glancing back at the corporate SA table reveals a glaring kink: an *unrated* corporate receives a default $100\%$ risk weight, whereas a *poorly rated* corporate (below $\text{BB}-$ or $\text{B}-$) suffers a $150\%$ risk weight. Because carrying *no rating* is treated more generously than carrying a *bad rating*, financially weak companies face a perverse incentive to stay unrated—so their banks can hold less capital and charge them lower interest rates than transparent rivals.
2. **Rating Band Heterogeneity:** Stuffing borrowers into wide letter buckets treats a rock-solid $\text{A}+$ firm on the doorstep of an upgrade identically to a fragile $\text{A}-$ firm teetering on a downgrade—both carry the exact same $50\%$ risk weight despite having materially different true default probabilities.
3. **Lagging Indicators:** External rating agencies prefer rating stability and often take months to issue formal downgrades after a company's cash flows begin deteriorating. As a result, SA capital requirements can react sluggishly instead of rising as risk builds in real time.
4. **Incomplete Rating Coverage:** In developing economies, the vast majority of small and mid-sized enterprises do not pay for external ratings, forcing banks to lump almost the entire SME sector into the single flat $100\%$ bucket and recreating a mini-version of Basel I's crudeness.

## The Internal Ratings-Based (IRB) Approach

To see why large, data-rich banks pushed for something sharper than the Standardised Approach, imagine two banks both lending ₹$1{,}000$ crore to *unrated* corporate borrowers. Bank A is fiercely conservative, runs rigorous underwriting models, and experiences only a $0.5\%$ historical annual default rate. Bank B aggressively chases yield among fragile borrowers and suffers a $5\%$ annual default rate—ten times worse. Under the Standardised Approach, regulators hand *both* banks the exact same flat $100\%$ risk weight! That punishes Bank A by trapping billions of rupees of unnecessary, idle capital that could otherwise finance productive investment, while letting Bank B stay dangerously under-capitalised relative to its true risk.

To reward genuinely superior underwriting and anchor capital directly to empirical loss distributions, Basel II introduced the **Internal Ratings-Based (IRB) Approach**. Under IRB, sophisticated banks that win formal supervisory approval estimate their own validated borrower-level risk parameters—frequently powered by statistical models and **AI/ML algorithms**—and plug those estimates into a regulator-specified capital formula.

Every IRB model rests on **four fundamental credit risk building blocks**:

> [!abstract] Definition: The Four IRB Credit Risk Parameters
> 1. **Probability of Default ($PD$):** The likelihood that a borrower fails to meet its debt obligations within a **one-year** horizon.
> 2. **Loss Given Default ($LGD$):** The proportion of exposure permanently lost if default occurs, net of collateral liquidation and recoveries ($LGD = 1 - \text{Recovery Rate}$).
> 3. **Exposure at Default ($EAD$):** The total currency amount owed to the bank at the exact moment the borrower defaults.
> 4. **Maturity ($M$):** The remaining effective life of the loan. Longer maturities carry greater uncertainty because borrower creditworthiness and macroeconomic conditions can deteriorate substantially over time.

Notice how naturally these four quantities behave in both finance and data science. First, $PD \in [0, 1]$ measures *default frequency* over the next $12$ months (naturally framed as binary classification given borrower features). Second, $LGD \in [0, 1]$ measures *loss severity* conditional on default: as a quick intuition check, if a borrower defaults owing ₹$100$ lakh and, after seizing collateral and paying legal fees, the bank recovers ₹$30$ lakh, the recovery rate is $30\%$ and $LGD = 1 - 0.30 = 70\%$. Third, $EAD$ measures *how many rupees are on the table when default strikes*: for a standard fixed term loan this is straightforwardly the remaining principal balance, whereas for a revolving facility—like the overdraft (OD), cash credit (CC), or credit card limits from Week 1—$EAD$ is trickier because cash-starved borrowers tend to draw down unused credit lines aggressively right before defaulting. Fourth, effective maturity $M$ (measured in years) captures the horizon risk that, over a $5$-year loan compared with a $1$-year loan, a healthy borrower has far more time to slip into distress or suffer a rating downgrade.

Multiplying the first three parameters produces **Expected Loss ($EL$)**—the average annual rupee loss a bank anticipates in a normal, routine year:
$$
EL = EAD \times PD \times LGD
$$
Picture Expected Loss as a three-dimensional box: its width is $EAD$ (money at risk), its depth is $PD$ (chance of default), and its height is $LGD$ (fraction lost if default occurs). The box's volume is the expected annual rupee loss—stretching any single edge inflates the volume proportionally.

Now recall one of the single most important principles in all of credit risk management (first glimpsed in Week 1's discussion of provisioning versus capital): **IRB regulatory capital does *not* cover Expected Loss.** Why not? Because expected loss is predictable—like a steady, known minor drip from a bucket that you already measure and plan for every morning. Banks cover $EL$ as a routine cost of doing business by building it straight into the **interest rate spread** charged to borrowers *(remember the overloaded finance term **spread**: here, it is the extra annual percentage rate added on top of the bank's base funding rate to cover operating expenses, expected default loss, and shareholder return)* and setting aside regular accounting loan-loss provisions. Regulatory capital exists strictly to survive **Unexpected Loss ($UL$)**—the rare, violent surge in defaults when a severe recession rips through the economy and losses explode far above their everyday average.

How do regulators translate "a severe economic storm" into math? Think of a large loan portfolio's *realised* annual default rate as a right-skewed random variable. In most ordinary years it hovers close to its mean, $PD$; in occasional nasty recessions it spikes violently into the right tail. Basel's IRB formula evaluates that right tail at the **$99.9\%$ confidence level**, defining the **Worst-Case Default Rate ($WCDR$)**—the extreme $99.9$-th percentile default rate that regulators expect to be breached only once in a thousand years. Crucially, how far $WCDR$ stretches above $PD$ depends on two inputs: the borrower's baseline $PD$ and **asset correlation ($\rho$)**, which measures how tightly the borrower's financial fortunes move together with the broader macroeconomy. To feel *why* $\rho$ drives tail risk, imagine lending to $1{,}000$ completely *independent* borrowers ($\rho = 0$): by the Law of Large Numbers, the realised default rate would hug $PD$ tightly every year, leaving $WCDR \approx PD$ and almost zero unexpected loss. When borrowers share heavy exposure to the same economic cycle (high systemic correlation $\rho$), however, they stumble *together* during a recession, fattening the right tail dramatically and driving $WCDR$ far above $PD$. Conversely, riskier borrowers whose troubles are mostly **idiosyncratic** (company-specific—like bad management or a failed product launch rather than a GDP crash) carry lower systemic correlation, yielding a narrower unexpected tail *relative* to their baseline $PD$.

Once $WCDR$ is computed, subtracting $PD$ strips out the *expected* portion already covered by loan pricing and provisions, leaving purely the *unexpected* default shock $(WCDR - PD)$.

> [!theorem] Basel IRB Capital and RWA Formulas
> Under the IRB framework, regulatory capital ($K$) isolates the unexpected-loss gap between the $99.9\%$ Worst-Case Default Rate and the expected Probability of Default, scaled by $EAD$, $LGD$, and a Maturity Adjustment ($MA$):
> $$
> K = EAD \times LGD \times (WCDR - PD) \times MA
> $$
> Because the global Basel minimum total capital ratio is $8\%$, converting the IRB capital requirement into Risk-Weighted Assets ($\text{RWA}$) multiplies $K$ by $\frac{1}{0.08} = 12.5$:
> $$
> \text{RWA}_{\text{IRB}} = 12.5 \times EAD \times LGD \times (WCDR - PD) \times MA
> $$

Unpacking every factor in those two equations keeps them grounded: $K$ is the exact rupee amount of regulatory capital required against the loan; $EAD$ puts the result into rupees; $LGD$ translates the defaulted rupees into *unrecovered* lost rupees; $(WCDR - PD)$ is the excess default rate during a $1$-in-$1{,}000$-year downturn beyond a normal year; and $MA$ (a function of remaining maturity $M$ and $PD$) scales capital slightly upward for longer-dated loans (and equals $1$ at the baseline one-year horizon). Where does the constant $12.5$ come from? Simple inversion! Under the global $8\%$ Cooke/Basel floor, $\text{Required Capital} = 0.08 \times \text{RWA}$, so reversing the equation gives $\text{RWA} = \frac{\text{Required Capital}}{0.08} = 12.5 \times K$. That conversion lets an IRB bank express its statistical capital number $K$ in the exact same "$\text{RWA}$ currency" as Standardised, market-risk, and operational-risk exposures when computing total $\text{CAR}$.

Let us watch the separation between Expected Loss and Unexpected-Loss Capital in action.

> [!example] Example: Expected Loss vs. IRB Unexpected-Loss Capital
> A bank extends a ₹$10$ crore loan to a manufacturing company ($EAD = \text{₹}10\text{ crore}$). Its validated internal models estimate a one-year $PD = 1\%$ and $LGD = 70\%$. Under a severe $99.9\%$ downturn scenario, the model predicts a Worst-Case Default Rate of $WCDR = 5\%$ (assume a baseline maturity adjustment $MA = 1$). Calculate:
> 1. The loan's **Expected Loss ($EL$)** and explain how the bank covers it.
> 2. The **IRB Unexpected-Loss Capital Requirement** needed against this exposure.

**Solution:**
1. The Expected Loss in a normal year multiplies exposure, loss severity, and average one-year default probability ($1\text{ crore} = 100\text{ lakh}$):
   $$
   \begin{aligned}
   EL &= EAD \times LGD \times PD \\
      &= 10\text{ crore} \times 0.70 \times 0.01 = \text{₹}0.07\text{ crore} = \text{₹}7\text{ lakh}
   \end{aligned}
   $$
   Because this ₹$7$ lakh loss is statistically expected in an average year ($0.70\%$ of the ₹$10$ crore loan), the bank builds it directly into the annual interest rate spread charged to the manufacturing company (and routine provisions) rather than locking up shareholder capital for it.
2. To compute the unexpected-loss regulatory capital $K$, we subtract the expected default rate from the $99.9\%$ worst-case default rate to isolate the unexpected downturn jump ($WCDR - PD = 5\% - 1\% = 4\%$), then scale by $EAD$, $LGD$, and $MA = 1$:
   $$
   \begin{aligned}
   K &= EAD \times LGD \times (WCDR - PD) \times MA \\
     &= 10\text{ crore} \times 0.70 \times (0.05 - 0.01) \times 1 \\
     &= 10\text{ crore} \times 0.70 \times 0.04 = \text{₹}0.28\text{ crore} = \text{₹}28\text{ lakh}
   \end{aligned}
   $$
   The bank must hold **₹$28$ lakh** in regulatory capital to absorb extreme, unexpected recession losses *above and beyond* the ₹$7$ lakh already priced into the interest rate. *(As a quick sanity check on the $\text{RWA}$ conversion, multiplying by $12.5$ gives $\text{RWA}_{\text{IRB}} = 12.5 \times 0.28 = \text{₹}3.5\text{ crore}$, equivalent to a $35\%$ risk weight on the ₹$10$ crore loan!)* $\blacksquare$

## Foundation IRB (F-IRB) vs. Advanced IRB (A-IRB) and Model Governance

Estimating $PD$ reliably is already demanding; estimating $LGD$, $EAD$, and $M$ accurately through deep economic downturns requires far richer historical workout and collateral-liquidation records. Consequently, Basel splits the IRB framework into **two progressive tiers** based on how many of the four inputs the supervisor trusts the bank to estimate internally:

| Risk Parameter | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- |
| **Probability of Default ($PD$)** | Bank internal estimate | Bank internal estimate |
| **Loss Given Default ($LGD$)** | Regulator-prescribed (e.g., standard $45\%$) | Bank internal estimate |
| **Exposure at Default ($EAD$)** | Regulator-prescribed | Bank internal estimate |
| **Maturity ($M$)** | Regulator-prescribed | Bank internal estimate |

Under **F-IRB**, a bank supplies only its own validated $PD$—for example, plugging in an internally estimated $0.5\%$ $PD$ on retail mortgages while pairing it with a regulator-prescribed $45\%$ $LGD$ (and regulator-set $EAD$ and $M$). Under **A-IRB**, the most sophisticated approved banks estimate all four parameters internally, letting them capture genuine capital savings from tighter collateral enforcement, faster recoveries, and careful credit-line management—provided they maintain deep historical datasets, skilled modelling teams, and rigorous independent validation.

Yet handing banks the keys to their own capital formulas triggers an obvious **moral hazard**: because lower $\text{RWA}$ means holding less expensive shareholder equity and boosting reported return on equity, what stops a bank from nudging its internal assumptions slightly downward to look safer than it really is? Indeed, post-2008 cross-bank studies uncovered troublingly wide dispersion in reported $\text{RWA}$ across different banks grading the *exact same* sample loan portfolios. To keep modelling discretion honest, regulators surround IRB with **three strict governance safeguards**:

1. **Continuous Validation and Backtesting Loop:** Just as any rigorous machine learning system undergoes ongoing out-of-sample monitoring, IRB banks must continually **backtest** their models—comparing previously predicted default rates ($PD$) against the actual realised default frequencies observed over time. Persistent underestimation (systematically predicting lower risk than materialises) triggers severe supervisory penalties, mandatory extra capital add-ons, or forced relegation back down to F-IRB or the Standardised Approach.
2. **Basel III Output Floor and Model Constraints:** As introduced in Section 2.1, Basel III restricts internal model inputs on certain hard-to-model portfolios and establishes a hard **output floor** pegged to the Standardised Approach, capping just how far an internal model can push a bank's $\text{RWA}$ below the standardised benchmark.
3. **Unweighted $3\%$ Leverage Ratio Backstop:** Even if every statistical parameter passes inspection, the non-risk-weighted Leverage Ratio from Section 2.2 ($\text{Tier 1} / \text{Total Exposure} \ge 3\%$) enforces a blind, model-free minimum capital cushion that cannot be engineered downward.

Before moving on, watch out for three pitfalls that routinely trip up students and practitioners studying IRB:

> [!warning] Three Common Misconceptions About IRB
> 1. *"IRB capital covers expected losses."* **False.** Expected losses ($EAD \times PD \times LGD$) are priced into loan interest rates (and provisioned for); regulatory capital covers only *unexpected* losses driven by the gap $(WCDR - PD)$.
> 2. *"A higher $PD$ always requires more capital."* **False.** Capital depends on the unexpected tail width $(WCDR - PD)$, which is heavily governed by **asset correlation ($\rho$)**. A moderate-$PD$ borrower tightly chained to the macroeconomy can demand *more* regulatory capital than a higher-$PD$ borrower whose default risk is mostly idiosyncratic.
> 3. *"IRB is a free pass to hold less capital."* **False.** IRB demands massive clean-data infrastructure, formal regulatory approval, continuous backtesting, and strict accountability beneath the output floor and the $3\%$ leverage ratio—and for weak portfolios, IRB can actually require *more* capital than the Standardised Approach.

Stepping back across the two regimes reveals a clean strategic trade-off. The **Standardised Approach** delivers simplicity, low cost, transparency, and cross-bank comparability—making it ideal for small and mid-sized banks—at the expense of coarse rating bands, lagging external downgrades, and the Unrated Borrower Puzzle. The **IRB Approach** achieves sharper risk sensitivity and potential capital efficiency for genuinely disciplined lenders, at the expense of heavy data, statistical validation, and model-risk governance burdens. Either way, once a bank computes its $\text{RWA}$ under SA or IRB, those risk-weighted rupees flow straight into its **Capital Adequacy Ratio**—and as we are about to discover in Section 2.4, that single fraction reshapes every strategic decision a bank makes.

---

# 2.4 Capital Adequacy Ratio (CAR), RWA, and Bank Lending Decisions

We now hold both halves of the regulatory puzzle in our hands: Section 2.2 built the **capital numerator** (tiered into $\text{CET1}$, $\text{AT1}$, and Tier 2), and Section 2.3 built the **risk-weighted denominator** ($\text{RWA}$, measured through SA or IRB). In this section, we snap them together inside the **Capital Adequacy Ratio ($\text{CAR}$)** and step out of the compliance office into the bank's executive boardroom. As you will see, $\text{CAR}$ is far more than a scorecard mailed to regulators once a quarter—it acts as a hard speed limit on loan growth, dictates the interest rate printed on every loan offer, steers credit toward or away from entire industries, amplifies recessions if left unchecked, and determines when the central bank steps in to take the steering wheel.

## Capital Adequacy Ratio (CAR / CRAR) Mechanics

First, reinforce why supervisors never judge a bank's solvency by dividing total capital by raw total assets. Imagine Bank A and Bank B, each carrying ₹$600$ crore in total assets and ₹$30$ crore in capital—an identical $20\text{:}1$ asset-to-capital ratio (meaning $5\%$ unweighted equity, since $\frac{30}{600} = 0.05$). Now open both loan books: Bank A holds ₹$400$ crore in domestic government bonds and ₹$200$ crore in $\text{AAA}$-rated corporate loans, whereas Bank B has lent its entire ₹$600$ crore to unrated early-stage startups. When a recession arrives, Bank A sleeps soundly while Bank B suffers catastrophic defaults. Dividing capital by **risk-weighted** assets rather than raw rupees exposes that hidden gulf instantly—which is the exact job of the **Capital Adequacy Ratio ($\text{CAR}$)**, called the **Capital to Risk-Weighted Assets Ratio ($\text{CRAR}$)** in India.

> [!abstract] Definition: Capital Adequacy Ratio (CAR / CRAR)
> The Capital Adequacy Ratio measures a bank's loss-absorbing regulatory capital as a percentage of its total Risk-Weighted Assets:
> $$
> \text{CAR} = \frac{\text{Total Capital}}{\text{Total Risk-Weighted Assets}} \times 100 = \frac{\text{Tier 1 Capital} + \text{Tier 2 Capital}}{\text{RWA}_{\text{Credit}} + \text{RWA}_{\text{Market}} + \text{RWA}_{\text{Operational}}} \times 100
> $$

Reading every piece of this expanded fraction prevents blind spots:
- **Numerator (Total Capital):** Adds going-concern **Tier 1 capital** ($\text{CET1}$ share capital and retained earnings, plus qualifying $\text{AT1}$, which absorb operating losses while the bank stays open) to gone-concern **Tier 2 capital** (such as subordinated debt, which cushions depositors and senior creditors in insolvency or liquidation).
- **Denominator (Total $\text{RWA}$):** Sums risk-weighted exposures across all three Pillar 1 risk domains. For **credit risk ($\text{RWA}_{\text{Credit}}$)**, it includes not only on-balance-sheet loans and bonds, but also **credit equivalent amounts for off-balance-sheet items**—such as **financial guarantees** (where the bank promises to repay a client's lender if the client defaults) and **letters of credit** (written bank pledges, ubiquitous in domestic and international trade, guaranteeing payment to a seller if the buyer fails to pay). To fold an off-balance-sheet promise into $\text{RWA}$, regulators scale its face value by a conversion factor reflecting the probability that the promise turns into a real funded loan, yielding its "credit equivalent amount," and then multiply by the counterparty's risk weight. Added onto credit $\text{RWA}$ are explicit $\text{RWA}$-equivalent capital charges for **market risk** ($\text{RWA}_{\text{Market}}$) and **operational risk** ($\text{RWA}_{\text{Operational}}$).

Recall from Section 2.2 that Basel III's global minimums (before buffers) require $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, and Total $\text{CAR} \ge 8\%$, while the **RBI** enforces a higher minimum base $\text{CRAR}$ of $9\%$ (plus the permanent $2.5\%$ Capital Conservation Buffer, raising India's effective normal-times total capital threshold to $11.5\%$). Let us calculate a bank's $\text{CAR}$ and assess its distance from the floor.

> [!example] Example: Calculating Portfolio RWA and CAR Against RBI Minimums
> A bank holds a ₹$600$ crore asset portfolio composed of:
> - ₹$200$ crore in loans to $\text{AAA}$-rated corporates ($20\%$ risk weight),
> - ₹$300$ crore in loans to unrated small businesses ($100\%$ risk weight), and
> - ₹$100$ crore in residential mortgages ($35\%$ risk weight).
>
> The bank holds ₹$30$ crore in Tier 1 capital and ₹$4$ crore in Tier 2 capital. Compute its total $\text{RWA}$ and $\text{CAR}$, and evaluate its compliance against RBI's $9\%$ minimum floor.

**Solution:**
First, we scale each on-balance-sheet asset class by its Standardised Approach risk weight and sum to find total Risk-Weighted Assets:
$$
\begin{aligned}
\text{RWA} &= (0.20 \times 200) + (1.00 \times 300) + (0.35 \times 100) \\
           &= 40 + 300 + 35 = \text{₹}375\text{ crore}
\end{aligned}
$$
Next, we add Tier 1 and Tier 2 capital to compute total regulatory capital:
$$
\text{Total Capital} = 30 + 4 = \text{₹}34\text{ crore}
$$
Dividing total capital by total $\text{RWA}$ and expressing the result as a percentage gives the bank's $\text{CAR}$:
$$
\text{CAR} = \frac{34}{375} \times 100 = 9.07\%
$$
Compared against RBI's $9\%$ minimum statutory floor, the bank is *technically* compliant—yet it balances on a razor-thin cushion of just $0.07\%$, or **$7$ basis points** *(in banking, $1$ **basis point**, abbreviated $\text{bp}$, equals one-hundredth of a percentage point: $1\text{ bp} = 0.01\%$, so $100\text{ bps} = 1$ percentage point; quoting thin margins in basis points eliminates confusion between relative percentage changes and absolute percentage-point shifts)*. Note also that at $9.07\%$ it already sits well below the $11.5\%$ CCB-inclusive mark. Even a minor cluster of defaults or borrower downgrades would immediately knock it under the $9\%$ floor, triggering intense supervisory scrutiny and corrective intervention. $\blacksquare$

## Capital as a Scarce Resource and Lending Capacity Ceiling

Notice the operational consequence of that $9\%$ floor: it is a **hard, binding ceiling** on how large a bank can grow. Customer deposits can flood in rapidly during an economic boom and eager borrowers may queue outside every branch, yet a bank's *capital base* grows very slowly. Why? Because adding top-quality capital happens in only two main ways: patiently accumulating **retained profits** year after year, or executing a **fresh equity issuance** (selling brand-new shares to investors)—which is slow, expensive in advisory fees, hard to execute in nervous markets, and causes **dilution** (dividing the bank's future profits and voting power across a larger pool of shares, which existing shareholders dislike).

Since $100\text{ paise} = \text{₹}1$, every new rupee of $\text{RWA}$ locks up $9\text{ paise}$ of scarce regulatory capital under RBI's $9\%$ minimum (or $8\text{ paise}$ under global Basel norms). Every loan proposal arriving at the credit committee therefore competes directly with every other proposal for the same finite pool of equity—much like road trips competing for a fixed tank of fuel.

Rearranging the minimum $\text{CAR}$ inequality displays that hard lending ceiling directly:
$$
\text{CAR} = \frac{\text{Total Capital}}{\text{RWA}} \ge \text{CAR}_{\min} \implies \text{RWA}_{\max} = \frac{\text{Total Capital}}{\text{CAR}_{\min}}
$$
Here $\text{CAR}_{\min}$ is the binding minimum ratio expressed as a decimal (e.g., $0.09$ under RBI's base rule), $\text{Total Capital}$ is the bank's fixed stock of qualifying capital, and $\text{RWA}_{\max}$ is the absolute ceiling on total risk-weighted assets it can legally carry. For instance, an Indian bank holding ₹$1{,}000$ crore of capital under RBI's $9\%$ floor hits a rigid brick wall at $\frac{1{,}000}{0.09} \approx \text{₹}11{,}111\text{ crore}$ in total $\text{RWA}$. Approving even one extra rupee of $\text{RWA}$ beyond that ceiling without raising fresh capital causes an immediate regulatory breach.

Crucially, however, that ceiling restricts **risk-weighted** rupees—not *raw* loan rupees! See how dramatically risk weights expand or shrink a bank's real-world lending volume.

> [!example] Example: Capital Consumption — AAA Corporate Loan vs. Unrated SME Loan
> An Indian bank has exactly ₹$9$ crore of spare capital above RBI's $9\%$ minimum requirement. It is evaluating two competing ₹$100$ crore loan requests:
> - **Loan A:** ₹$100$ crore to an $\text{AAA}$-rated corporate ($20\%$ risk weight).
> - **Loan B:** ₹$100$ crore to an unrated small business ($100\%$ risk weight).
>
> Compute the $\text{RWA}$ added and regulatory capital consumed by each loan, and determine how many loans of each type the bank can approve with its ₹$9$ crore of spare capital.

**Solution:**
We compute the incremental risk-weighted assets ($\Delta \text{RWA} = \text{RW} \times \text{Loan Size}$) and multiply by RBI's $9\%$ minimum requirement for each competing option:

For **Loan A ($\text{AAA}$ corporate, $20\%$ RW)**:
$$
\begin{aligned}
\Delta \text{RWA}_A &= 0.20 \times 100 = \text{₹}20\text{ crore} \\
\text{Capital Consumed}_A &= 9\% \times 20 = \text{₹}1.8\text{ crore}
\end{aligned}
$$
For **Loan B (unrated SME, $100\%$ RW)**:
$$
\begin{aligned}
\Delta \text{RWA}_B &= 1.00 \times 100 = \text{₹}100\text{ crore} \\
\text{Capital Consumed}_B &= 9\% \times 100 = \text{₹}9.0\text{ crore}
\end{aligned}
$$
Now divide the bank's ₹$9$ crore tank of spare capital by each loan's fuel consumption: the bank can approve $\frac{9}{1.8} = 5$ separate ₹$100$ crore $\text{AAA}$ corporate loans—disbursing **₹$500$ crore** in total real-economy credit—or **only $1$** unrated SME loan of **₹$100$ crore** ($\frac{9}{9.0} = 1$). Because lower risk weights consume only a fraction as much capital per rupee lent, safer borrowers let the bank stretch the exact same capital cushion **five times further**. $\blacksquare$

## Loan Pricing, RAROC, and Portfolio Steering

Example 7 immediately raises a pricing question: if one ₹$100$ crore SME loan eats *five times* more shareholder equity than one ₹$100$ crore $\text{AAA}$ corporate loan, can the bank possibly charge them the same interest rate? Never! Shareholders provide equity expecting a competitive **Return on Equity ($\text{ROE} = \text{Net Profit} / \text{Shareholders' Equity}$**, introduced in Week 1)—say a **$\text{Target ROE}$ of $15\%$** per year on every rupee of their money put at risk. Evaluating and pricing each loan so that its profit clears the target return *per rupee of scarce risk capital it locks up* (rather than per rupee of total loan volume) is formalized in modern banking as **Risk-Adjusted Return on Capital ($\text{RAROC}$)** pricing.

Deriving the interest-rate surcharge required to pay shareholders is wonderfully transparent. Think of lending ₹$1$ (or scale to ₹$100$ if you prefer):
1. At risk weight $\text{RW}$, each rupee of loan generates $\text{RW}$ rupees of $\text{RWA}$.
2. At minimum ratio $\text{CAR}_{\min}$, supporting that $\text{RWA}$ locks up $\text{RW} \times \text{CAR}_{\min}$ rupees of regulatory capital.
3. To deliver $\text{Target ROE}$ on that locked-up slice of capital, the loan must generate $\text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$ rupees of extra annual return *per rupee lent*—which directly equals the **extra capital-cost margin** (capital cost spread) added onto the loan's interest rate:

$$
\text{Extra Margin (Capital Cost Spread)} = \text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}
$$

Here, $\text{RW}$ is the exposure's regulatory risk weight, $\text{CAR}_{\min}$ is the applicable minimum capital ratio, and $\text{Target ROE}$ is the shareholders' required annual return on equity (all entered as decimals, then expressed as a percentage). Plugging in RBI's $9\%$ ($0.09$) base $\text{CAR}$ and a $15\%$ ($0.15$) target $\text{ROE}$ makes the pricing ladder jump off the page:

- **$\text{AAA}$ corporate loan ($20\%$ RW):** $0.20 \times 0.09 \times 0.15 = 0.0027 = 0.27\%$ ($27\text{ bps}$) extra margin. *(In rupee terms on a ₹$100$ crore loan: ₹$1.8$ crore capital $\times 15\% = \text{₹}0.27$ crore per year, which is $0.27\%$ of ₹$100$ crore!)*
- **Home loan ($35\%$ RW):** $0.35 \times 0.09 \times 0.15 = 0.004725 = 0.4725\% \approx 0.47\%$ extra margin.
- **Unrated SME loan ($100\%$ RW):** $1.00 \times 0.09 \times 0.15 = 0.0135 = 1.35\%$ extra margin. *(Five times the $\text{AAA}$ surcharge, matching its five-times-larger capital bill!)*

Remember that this capital-cost spread is just *one ingredient* inside a loan's full headline interest rate (which must also cover the bank's deposit funding cost, branch/operating expenses, and the expected-loss spread $PD \times LGD$ from Section 2.3). Yet it already explains a pattern every consumer notices in daily life: secured home loans ($35\%$ RW) always carry far lower interest rates than unsecured personal loans ($100\%$ RW) or credit cards ($125\%$ RW), *even before* factoring in higher expected defaults.

> [!warning] Clarifying a Formula Discrepancy in the Recorded Lecture Slides
> In the recorded Lesson 3 Video 2 narration, the margin formula was stated as $\text{Target ROE} \times \frac{\text{RW}}{\text{CAR}}$ (quoting $5.8\%$ for a $35\%$ RW home loan vs. $16.7\%$ for a $100\%$ RW unsecured personal loan at $15\%$ $\text{ROE}$). Economically, however, regulatory capital required per rupee of loan scales *multiplicatively* with $\text{CAR}_{\min}$ ($\text{RW} \times \text{CAR}_{\min}$), not inversely—which yields the live review session's exact capital-cost spreads ($0.27\%$, $0.47\%$, and $1.35\%$). Remember the live-session formula $\text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$ as the financially rigorous relationship, while recognising that both convey the same core principle: required lending spreads rise proportionally with risk weight.

Zooming out from a single loan to the whole economy reveals that regulatory risk weights double as a powerful **sectoral and macroeconomic steering wheel**. Whenever a bank's capital runs tight, profit-maximising executives naturally pivot toward capital-light sovereign bonds ($0\%$) and $\text{AAA}$ corporates ($20\%$) while rationing credit to capital-hungry SMEs ($100\%$) and unsecured retail borrowers—even when those smaller businesses are genuinely creditworthy and hungry to expand. Central banks intentionally twist this dial as a policy tool: trimming residential housing risk weights from $50\%$ to $35\%$ channels substantially more credit into affordable housing on the exact same capital base, whereas hiking credit-card risk weights from $100\%$ to $125\%$ lifts the capital-cost surcharge on unsecured consumer spending and cools overheating debt bubbles. On their side, banks actively assemble eligible **collateral** and **government guarantees** to bring down effective risk weights so they can still serve moderate-risk borrowers without pricing them out of the market.

## Balance Sheet Case Study: Capital Headroom, Stress Testing, and Recovery Levers

To watch every gear—$\text{RWA}$, $\text{CAR}$, lending allocation, $\text{RAROC}$ pricing, crisis shocks, and balance-sheet repair—turn simultaneously on a realistic bank, let us work straight through the complete end-to-end case study from the live review session. Three practical balance-sheet terms power the walkthrough:

- **Capital headroom** is the bank's spare cushion of actual capital sitting *above* its required regulatory rupee amount ($\text{Actual Capital} - \text{Threshold} \times \text{RWA}$)—telling managers exactly how many rupees of cushion remain to absorb unexpected losses or fund new loans before dipping into restricted territory.
- A **write-off** occurs when the bank judges a bad loan uncollectible and removes it completely from its Assets side, absorbing that full rupee loss straight out of Tier 1 capital *(we will unpack the accounting mechanics—and the crucial difference between a write-off and a loan waiver—in Week 3)*.
- A **credit downgrade** happens when an external rating agency cuts a live borrower to a lower rating tier (say from $\text{AAA}$ to $\text{A}$). Even if the borrower has *not missed a single interest payment*, its regulatory risk weight jumps instantaneously.

> [!example] Example: Full Bank Balance Sheet — Headroom, Lending Choices, Stress Test, and Recovery
> Consider a commercial bank with a ₹$1{,}000$ crore balance sheet funded by ₹$65$ crore in regulatory capital (own funds, $6.5\%$ of assets) and ₹$935$ crore in deposits and borrowings. Its assets are deployed as follows:
> - Cash & Government Securities (mandatory $20\%$ liquidity): ₹$200$ crore ($0\%$ RW)
> - Home Loans: ₹$200$ crore ($35\%$ RW)
> - $\text{AAA}$ Corporate Loans: ₹$200$ crore ($20\%$ RW)
> - Unrated SME Loans: ₹$300$ crore ($100\%$ RW)
> - Other Assets (fixed assets, etc.): ₹$100$ crore ($100\%$ RW)
>
> RBI mandates a total capital threshold of $11.5\%$ ($9\%$ base $\text{CRAR} + 2.5\%$ CCB).
> 1. Compute baseline $\text{RWA}$, baseline $\text{CAR}$, and available **capital headroom** above $11.5\%$.
> 2. Evaluate the impact on $\text{RWA}$, $\text{CAR}$, remaining headroom, and required extra pricing margin (at $9\%$ base $\text{CAR}$ and $15\%$ target $\text{ROE}$) of extending a new ₹$100$ crore loan portfolio into: (a) $\text{AAA}$ corporates ($20\%$ RW), (b) Home loans ($35\%$ RW), or (c) Unrated SMEs ($100\%$ RW).
> 3. **Stress Test:** From the baseline balance sheet, suppose a downturn causes $5\%$ of the ₹$300$ crore SME book to go bad and be written off completely against Tier 1 capital, while the entire ₹$200$ crore $\text{AAA}$ corporate book is downgraded to $\text{A}$ ($50\%$ RW). Compute the post-stress capital, $\text{RWA}$, and $\text{CAR}$.
> 4. **Recovery Levers:** Starting from the stressed position in (3), evaluate the standalone impact on $\text{CAR}$ of: (i) retaining ₹$5$ crore in earnings instead of paying dividends, (ii) raising ₹$10$ crore in fresh equity via a rights issue, (iii) pooling and securitising SME loans, and (iv) backing ₹$60$ crore of SME loans with sovereign/CGTMSE guarantees.

**Solution:**

Notice first that the bank's baseline raw assets sum cleanly to $200 + 200 + 200 + 300 + 100 = \text{₹}1{,}000\text{ crore}$, matching its funding ($65 + 935 = \text{₹}1{,}000\text{ crore}$). Now let us work through all four stages.

**1. Baseline $\text{RWA}$, $\text{CAR}$, and Capital Headroom:**
Multiply each asset line by its respective risk weight and add them up:
$$
\begin{aligned}
\text{RWA}_0 &= (0.00 \times 200) + (0.35 \times 200) + (0.20 \times 200) + (1.00 \times 300) + (1.00 \times 100) \\
             &= 0 + 70 + 40 + 300 + 100 = \text{₹}510\text{ crore}
\end{aligned}
$$
Even though the bank holds ₹$1{,}000$ crore of total assets, its risk-weighted base is roughly half that size—₹$510$ crore—thanks to zero-weight sovereigns, low-weight $\text{AAA}$ corporates, and residential mortgages. Dividing its ₹$65$ crore of regulatory capital by ₹$510$ crore yields:
$$
\text{CAR}_0 = \frac{65}{510} \times 100 = 12.75\%
$$
At RBI's $11.5\%$ CCB-inclusive threshold, the minimum required capital against ₹$510$ crore of $\text{RWA}$ is $0.115 \times 510 = \text{₹}58.65\text{ crore}$. Subtracting this requirement from the ₹$65$ crore actually on hand gives the bank's baseline capital headroom:
$$
\text{Headroom}_0 = 65 - 58.65 = \text{₹}6.35\text{ crore}
$$
The bank thus enters the period comfortably healthy, with ₹$6.35$ crore of deployable spare equity sitting above $11.5\%$.

**2. Evaluating Three Competing ₹$100$ Crore New-Lending Options:**
Assume the bank attracts ₹$100$ crore in new deposits to fund the new loans, so its regulatory capital remains fixed at ₹$65$ crore while $\text{RWA}$ increases by $\Delta \text{RWA} = \text{RW} \times \text{₹}100\text{ crore}$:

| New ₹$100$ cr Portfolio | RW | $\Delta \text{RWA}$ | New $\text{RWA}$ | New $\text{CAR}$ | Remaining Headroom vs. $11.5\%$ | Extra Margin ($9\% \times \text{RW} \times 15\%$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| (a) $\text{AAA}$ Corporates | $20\%$ | ₹$20$ cr | ₹$530$ cr | $\frac{65}{530} = 12.26\%$ | $65 - 0.115(530) = +\text{₹}4.05\text{ cr}$ | $0.27\%$ |
| (b) Home Loans | $35\%$ | ₹$35$ cr | ₹$545$ cr | $\frac{65}{545} = 11.93\%$ | $65 - 0.115(545) = +\text{₹}2.33\text{ cr}$ | $0.47\%$ |
| (c) Unrated SMEs | $100\%$ | ₹$100$ cr | ₹$610$ cr | $\frac{65}{610} = 10.66\%$ | $65 - 0.115(610) = -\text{₹}5.15\text{ cr}$ (Shortfall!) | $1.35\%$ |

*(In row (b), $0.115 \times 545 = 62.675$, leaving $65 - 62.675 = 2.325 \approx +\text{₹}2.33\text{ cr}$.)* Notice the stark strategic contrast across the exact same ₹$100$ crore of deposit growth: deploying into $\text{AAA}$ corporates or home loans keeps the bank safely above $11.5\%$ with spare headroom intact, whereas deploying into unrated SMEs immediately drags $\text{CAR}$ down to $10.66\%$—breaching the $11.5\%$ Conservation Buffer threshold with a ₹$5.15$ crore capital shortfall and triggering automatic payout restrictions!

**3. Combined Stress Test (Double Blow of Write-Offs + Downgrades):**
Returning to the baseline balance sheet ($\text{Capital}_0 = \text{₹}65\text{ cr}$, $\text{RWA}_0 = \text{₹}510\text{ cr}$), trace both recession shocks carefully:
- **SME Write-Off ($5\%$ of ₹$300$ cr):** Realised bad-debt loss $= 0.05 \times 300 = \text{₹}15\text{ crore}$. Writing off these ₹$15$ crore of uncollectible loans delivers a direct hit to the **numerator**, slicing Tier 1 capital from ₹$65$ crore down to $65 - 15 = \text{₹}50\text{ crore}$. Simultaneously, because those ₹$15$ crore of $100\%$-weighted SME loans have been permanently erased from the bank's asset side (you cannot lose the same written-off rupee a second time!), $\text{RWA}$ ticks *down* by $1.00 \times 15 = \text{₹}15\text{ crore}$.
- **Corporate Downgrade ($\text{AAA} \to \text{A}$ on ₹$200$ cr):** No corporate borrower has defaulted yet, so capital stays untouched—but the rating downgrade bumps their risk weight from $20\%$ to $50\%$. Corporate $\text{RWA}$ surges from $0.20 \times 200 = \text{₹}40\text{ crore}$ to $0.50 \times 200 = \text{₹}100\text{ crore}$, inflating the **denominator** by $+\text{₹}60\text{ crore}$ without a single rupee of new lending!
- **Post-Stress Position:**
  $$
  \begin{aligned}
  \text{Capital}_{\text{stress}} &= 65 - 15 = \text{₹}50\text{ crore} \\
  \text{RWA}_{\text{stress}} &= 510 - 15 + 60 = \text{₹}555\text{ crore} \\
  \text{CAR}_{\text{stress}} &= \frac{50}{555} \times 100 = 9.01\%
  \end{aligned}
  $$
  In a single macroeconomic downturn, the bank's $\text{CAR}$ plunges by **$3.74$ percentage points**—tumbling from a comfortable $12.75\%$ straight down to $9.01\%$. It smashes deep through the $11.5\%$ CCB ceiling and clings barely $0.01\%$ ($1$ basis point!) above RBI's hard $9\%$ statutory floor.

**4. Evaluating the Four Recovery Levers (Starting from Capital $= \text{₹}50\text{ cr}$, $\text{RWA} = \text{₹}555\text{ cr}$, $\text{CAR} = 9.01\%$):**
Because $\text{CAR} = \frac{\text{Capital}}{\text{RWA}}$ is simply a fraction, management can lift it back up in two ways: push the **numerator up** (add capital) or push the **denominator down** (shed risk weight). Examining each standalone lever:
- **(i) Retain Earnings (Numerator Lever):** Halting dividends and keeping ₹$5$ crore of current-year profits inside the bank raises capital to $50 + 5 = \text{₹}55\text{ crore}$ while leaving $\text{RWA}$ at ₹$555$ crore, boosting $\text{CAR}$ to $\frac{55}{555} \times 100 = 9.91\%$. This is cheap and non-dilutive, though bounded by how profitable the bank is during a downturn.
- **(ii) Fresh Equity / Rights Issue (Numerator Lever):** Launching a **rights issue**—an offering that invites existing shareholders to buy newly issued shares in proportion to their current ownership stake, usually at a modest discount—to raise ₹$10$ crore in fresh cash lifts capital to $50 + 10 = \text{₹}60\text{ crore}$, jumping $\text{CAR}$ to $\frac{60}{555} \times 100 = 10.81\%$. While powerful, raising equity during stressed markets can be difficult, expensive, and dilutive for shareholders who cannot participate.
- **(iii) Securitisation / Asset Sales (Denominator Lever):** As previewed in Section 2.1, **pooling and securitising** (bundling and selling off) high-risk-weight ($100\%$) SME loans to outside investors transfers the underlying credit risk off the bank's balance sheet, directly shrinking the $\text{RWA}$ denominator without forcing the bank to raise fresh shares.
- **(iv) Sovereign / Government Guarantees (Denominator Lever):** Enrolling ₹$60$ crore of eligible SME / Mudra loans under government-backed credit guarantee schemes—such as India's **CGTMSE** (*Credit Guarantee Fund Trust for Micro and Small Enterprises*, a sovereign-backed trust that pledges to repay the bank if a covered small business defaults)—substitutes a $0\%$ sovereign-backed risk weight for the SMEs' $100\%$ risk weight via Credit Risk Mitigation. That removes ₹$60$ crore straight from $\text{RWA}$, cutting it from ₹$555$ crore down to $555 - 60 = \text{₹}495\text{ crore}$ and lifting $\text{CAR}$ to $\frac{50}{495} \times 100 = 10.10\%$ *without adding a single rupee of new capital*!

In practice, management pairs numerator and denominator actions together—for example, retaining earnings while applying CGTMSE guarantees and (recalling Section 2.3) originating $0\%$-risk-weight gold loans to generate fresh fee and interest profits—to rebuild $\text{CAR}$ cleanly above $11.5\%$. $\blacksquare$

## Procyclicality, Early Warning Signals, and Prompt Corrective Action (PCA)

Pause and look back at **Step 3** of the case study you just solved—you witnessed a textbook macroeconomic trap spring shut right inside one fraction. During the downturn, $\text{CAR}$ did not merely dip because of loan defaults; it got crushed by a **pincer movement**: write-offs pushed the *numerator down* ($65 \to 50$) at the exact same moment rating downgrades on surviving loans pushed the *denominator up* ($510 \to 555$). Suddenly stuck at $9.01\%$, what is the bank's instinct? Freeze all new SME loans, shrink its loan book, and hoard capital! When *every* bank does that simultaneously, healthy businesses lose their working-capital lines, lay off workers, and default on *their* loans—making the recession far deeper. In regulatory economics, this self-reinforcing loop is called **procyclicality**.

> [!abstract] Definition: Procyclicality in Bank Capital Regulation
> **Procyclicality** is the tendency of risk-sensitive capital rules to amplify economic cycles. During an economic downturn, borrower defaults erode bank capital while credit downgrades inflate $\text{RWA}$ on the *existing* loan book without any new lending. The resulting drop in $\text{CAR}$ forces banks to tighten underwriting and contract credit precisely when businesses and households need funding most, deepening the recession. Conversely, during booms, low default rates and rosy ratings encourage overly aggressive lending.

That exact feedback loop explains why Basel III did not stop at Basel II's risk-sensitive weights and instead bolted on the forward-looking macroprudential defences from Section 2.2: the **Countercyclical Capital Buffer (CCyB)** (built up in booms to lean against euphoria, and released during downturns to neutralize the pincer effect) alongside rigorous **stress testing** designed to verify before a storm arrives that banks can survive extreme tail shocks like Step 3 without choking off lending.

At the same time, watching $\text{CAR}$ move gives supervisors an indispensable **bank-level early warning signal** (complementing the *borrower-level* Early Warning Signals like SMA buckets and Altman's Z-Score that we studied in Week 1). Long before a distressed bank actually runs out of physical cash at its ATM counters, worsening asset quality surfaces through higher risk weights and write-offs, steadily depressing $\text{CAR}$. Crucially, regulators examine not only the *level* of $\text{CAR}$, but also its *velocity* (speed of decline): a bank tumbling swiftly from $15\%$ to $13.5\%$ in a single quarter attracts far sharper investigation into its underwriting and internal controls than a steady bank drifting gently from $14\%$ to $13.5\%$. Moreover, regulatory capital metrics are strictly audited and tracked digitally—unlike flexible internal sales goals, banks cannot casually waive or manipulate $\text{CAR}$ rules just to hit quarterly lending targets.

To guarantee that those early warnings trigger decisive intervention—rather than a dangerous supervisory "wait-and-see" posture that lets small holes turn into taxpayer bailouts—India's RBI enforces the **Prompt Corrective Action (PCA)** framework:

> [!abstract] Definition: RBI Prompt Corrective Action (PCA) Framework
> **Prompt Corrective Action (PCA)** is an enforceable regulatory intervention regime that imposes automatic, escalating operational restrictions on weak banks as their $\text{CAR}$ (and related health metrics) breaches progressive risk thresholds—starting with curbs on **dividend payouts**, escalating to freezes on **branch expansion**, and culminating in strict caps on **lending growth** to preserve capital and protect depositors.

> [!summary] Linking RWA, CAR, and Lending Strategy
> Risk-Weighted Assets directly govern capital consumption, maximum lending capacity ($\text{Total Capital} / \text{CAR}_{\min}$), loan pricing via $\text{RAROC}$, and sectoral credit allocation. Management actively balances growth against capital comfort using both numerator levers (retained earnings, fresh equity) and denominator levers (lower-RW lending, collateral/guarantees, securitisation, gold-loan offsets), while frameworks like CCyB and RBI's PCA contain procyclicality and enforce early intervention.

---

# 2.5 Applied Capital Stress Testing: Predicting CAR Breaches with Logistic Regression

In Section 2.4, we ran *one* hand-calculated downturn scenario on *one* ₹$1{,}000$ crore bank balance sheet. Inside a modern bank, however, the **treasury and capital-planning desk**—the internal team charged with managing the bank's overall balance sheet, cash liquidity, interest-rate risk, and regulatory capital ratios—cannot rely on a single static spreadsheet check. Before approving major new lending allocations, analysts simulate thousands of joint lending and macroeconomic scenarios via **Monte Carlo simulation** and train supervised machine learning models to flag impending regulatory breaches in advance. The Week 2 live-class notebook (`w2_Live_LendingRWA_CapitalAdequacy1.ipynb`) translates the exact $\text{CAR}$ mechanics of Section 2.4 into a hands-on workflow combining **Monte Carlo scenario data** with **binary logistic regression**.

## Scenario Simulation Setup and Exploratory Findings

The notebook loads `capital_stress_scenario_grid.csv`, a synthetic dataset of $3{,}000$ simulated Monte Carlo draws. Each row represents one hypothetical "what-if" bank snapshot capturing three distinct groups of features ($7$ predictors in total):

- **Starting balance-sheet state:** `starting_rwa_cr` (the bank's existing $\text{RWA}$ denominator, in crores), `tier1_ratio_start_pct` (starting Tier 1 capital ratio, in $\%$), and `total_car_start_pct` (starting total $\text{CAR}$, in $\%$).
- **Proposed new-lending decision:** `new_lending_cr` (the rupee size of a proposed new loan bundle, in crores) and `new_lending_risk_weight` (drawn from the standard SA risk-weight buckets of Section 2.3: $0\%$ sovereign bonds, $20\%$ $\text{AAA}$ corporates, $35\%$ home loans, $75\%$ retail loans, $100\%$ unrated SMEs, and $150\%$ sub-investment-grade corporates).
- **Macroeconomic backdrop:** `gdp_growth_pct` (annual percentage expansion in Gross Domestic Product—the standard gauge of whether overall economic output is accelerating or slowing) and `policy_rate_pct` (the central bank's benchmark short-term interest rate—such as the RBI's repo rate—which ripples across the economy to set borrowing costs for banks, firms, and households).

From these inputs, the simulation records the bank's resulting post-lending $\text{CAR}$ and assigns a binary target label `car_breach_flag`: equal to $1$ if the resulting $\text{CAR}$ drops below RBI's $11.5\%$ CCB-inclusive threshold ($9\%$ base minimum $+ 2.5\%$ CCB), and $0$ otherwise.

Even before fitting a single classifier, simply grouping `car_breach_flag` by `new_lending_risk_weight` reproduces the exact mechanical law we derived by hand in Section 2.4:

- At **$0\%$ risk weight** (sovereign bonds), the empirical breach rate is exactly **$0\%$**—because adding zero-weight assets adds $\Delta \text{RWA} = 0$, leaving the $\text{CAR}$ denominator completely untouched.
- As new lending rotates into progressively heavier risk-weight buckets, the breach rate rises **monotonically**—reaching roughly **$2.3\%$** at the $75\%$ retail bucket and spiking sharply to roughly **$13.8\%$** at the $150\%$ sub-investment-grade bucket.

Translated to a treasury risk-committee meeting, that simple exploratory curve directly defines risk appetite: when a bank's starting $\text{CAR}$ is already hovering close to $11.5\%$, green-lighting high-risk-weight corporate or SME pools ($100\%$–$150\%$) rapidly pushes breach probability into the danger zone.

## Logistic Regression Pipeline and Economic Interpretation

To quantify how all $7$ balance-sheet, lending, and macroeconomic predictors *jointly* drive the probability of breaching $11.5\%$, the notebook runs a clean, leakage-free **binary logistic regression pipeline**:

1. **Stratified Split:** Split the $3{,}000$ simulated scenarios into $70\%$ training and $30\%$ test partitions using `stratify=y`, preserving the exact class proportion of relatively rare $\text{CAR}$ breaches across both sets.
2. **Feature Standardisation:** Apply `StandardScaler`—fit strictly on the training set before transforming both train and test—to rescale every predictor to mean $0$ and standard deviation $1$. Beyond aiding numerical convergence, scaling is essential here for *economic interpretation*: the raw inputs sit on completely different scales (crores vs. single-digit percentages), so standardisation places the estimated **standardised log-odds coefficients** on a common "$1$-standard-deviation increase" footing whose magnitudes can be compared directly.
3. **Model Fitting & Evaluation:** Fit `LogisticRegression(max_iter=1000)` on the scaled training set and evaluate out-of-sample discrimination on the test set using the **ROC curve** and **ROC-AUC** score.

In financial risk analytics, a high $\text{ROC-AUC}$ is never sufficient on its own—a model passes governance checks only if every coefficient's *sign* aligns with sound banking economics. Inspecting the signs of the standardised coefficients closes the loop between machine learning output and regulatory intuition:

| Feature | Expected Sign on Breach Probability | Economic Reasoning |
| :--- | :---: | :--- |
| `total_car_start_pct` / `tier1_ratio_start_pct` | **Negative ($-$)** | Strongest protective buffer: a bank starting at $20\%$ $\text{CAR}$ is far less likely to breach $11.5\%$ under stress than one starting at $13\%$. |
| `new_lending_cr` | **Positive ($+$)** | Larger new loan volumes add more $\text{RWA}$ to the denominator, diluting $\text{CAR}$ and raising breach likelihood. |
| `new_lending_risk_weight` | **Positive ($+$)** | Higher risk weights amplify the $\text{RWA}$ added per rupee of new lending, accelerating capital consumption. |
| `starting_rwa_cr` | **Negative ($-$)** | For a fixed rupee size of new lending, a larger starting $\text{RWA}$ base experiences smaller *proportional* $\text{CAR}$ dilution (a more stabilised denominator). |
| `policy_rate_pct` | **Positive ($+$)** | Higher policy rates signal tighter monetary conditions, inflationary stress, and slower growth, increasing default and breach risk. |
| `gdp_growth_pct` | **Mildly Positive ($+$)** | Rapid economic booms can foster bank exuberance and aggressive risk-taking, mildly elevating exposure to capital strain. |

Two signs in that table deserve a quick double-take because they occasionally surprise first-time readers. First, why is `starting_rwa_cr` **negative** (holding `total_car_start_pct` fixed)? Check the fraction! Adding ₹$50$ crore of new $\text{RWA}$ onto a small bank with `starting_rwa_cr` $= \text{₹}500\text{ crore}$ expands its denominator by $10\%$ (cutting $\text{CAR}$ proportionally by roughly one-eleventh), whereas adding the *exact same* ₹$50$ crore onto a giant bank with `starting_rwa_cr` $= \text{₹}5{,}000\text{ crore}$ swells its denominator by just $1\%$—barely nudging $\text{CAR}$ at all. Second, why is `gdp_growth_pct` **mildly positive** instead of negative? While steady growth helps borrowers repay, rapid, overheating economic booms routinely breed overconfidence and aggressive lending—echoing the very procyclicality dynamic that prompted Basel III to introduce the Countercyclical Capital Buffer (CCyB) in Section 2.2. Meanwhile, `policy_rate_pct` carries a clear **positive** sign because when a central bank raises interest rates to fight inflation, borrowing costs rise and economic activity slows, squeezing borrowers and heightening capital-breach risk.

> [!note] From Linear Breach Classification to Nonlinear RWA Density Modelling
> While the live-class exercise uses **logistic regression** on simulated single-decision scenarios to classify binary $\text{CAR}$ breaches, the companion lab extends this framework to a **multi-bank, multi-year panel dataset** containing balance-sheet and macroeconomic variables—training a nonlinear regression model (**XGBoost**) to predict **$\text{RWA}$ density** ($\text{RWA} / \text{Total Assets}$) directly. Intuitively, $\text{RWA}$ density captures the *weighted-average risk weight* of a bank's entire balance sheet (for instance, the baseline bank in Section 2.4's Example had an $\text{RWA}$ density of $\frac{510}{1{,}000} = 51\%$): a low density reflects a balance sheet tilted toward cash, sovereigns, and $\text{AAA}$ loans, whereas a high density reflects heavier exposure to unrated SMEs or unsecured retail credit. Comparing linear and nonlinear models lets risk analysts capture complex cross-variable interactions while still validating that feature effects obey sound banking economics.

With that, our macro-to-analytics tour of the Basel regulatory rulebook is complete: we know *why* capital rules exist, *how* Basel III's equity tiers, buffers, leverage backstop, and liquidity ratios fit together, *how* SA and IRB produce $\text{RWA}$, *how* $\text{CAR}$ constrains lending, pricing, and recession recovery, and *how* machine learning stress-tests future breaches. Along the way, though, we used one crucial shortcut—in Section 2.4's stress test, we wrote off ₹$15$ crore of bad SME loans with a single subtraction from Tier 1 capital. Inside an actual bank, troubled loans do not leap straight into a write-off overnight. In **Week 3 (Management of Credit Risk I)**, we step back *inside* the loan book to trace the exact mechanics of credit risk, formal **loan classification and impairment**, **provisioning norms, write-offs, and their line-by-line impact on a bank's financial statements**—and learn how analysts detect hidden stress buried inside a lender's balance sheet *before* a regulator arrives to conduct an **Asset Quality Review (AQR)**.

---

# Skeleton Index

## 2.1 Overview and Historical Evolution of the Basel Framework

### Why Banks Need Capital Regulation
**[Bank Leverage, Insolvency, and Reserve Rules]**
- Contrast a commercial bank's funding mix (shareholders' equity versus customer deposits and wholesale borrowings) with that of an ordinary non-financial firm, and use the fundamental balance-sheet identity to trace how extreme leverage can turn loan losses into insolvency and a bank run.
- Explain the mechanics of **wholesale borrowings** and **maturity transformation** in transmitting panic across the banking system.
- Contrast traditional reserve requirements (such as **CRR** and **SLR**, including what sovereign/government bonds are) with **capital adequacy** (share capital and retained profits) in terms of whose money is placed at risk and how underwriting discipline is enforced.

**[Pre-Basel Blind Spots and Origins of the BCBS]**
- Explain the **Parity Paradox** by comparing two banks with identical raw balance-sheet sizes holding different asset mixes (such as domestic sovereign bonds versus unsecured corporate loans), and describe how cross-border lending and **derivatives** deepened this blind spot.
- Define **regulatory arbitrage**, unpack the mechanisms of **off-balance-sheet exposures** and **shadow banking**, and explain how regulatory gaps triggered an international "race to the bottom" prior to the Basel Accords.
- Outline the cross-border bank-failure episode that prompted the creation of the **Basel Committee on Banking Supervision (BCBS)**, describe how interbank liquidity freezes propagate internationally, and identify the host institution (**BIS**), location, and founding mission of the BCBS.

### Basel I (1988 Accord): The First Global Floor
**[RWA, the Cooke Ratio, and Fixed Weight Buckets]**
- Define **Risk-Weighted Assets ($\text{RWA}$)** and the **Cooke Ratio**, state their formulas and minimum capital percentage, and explain how $\text{RWA}$ converts heterogeneous face values into a common risk yardstick.
- State the fixed asset categories (including the role of **OECD** classification) and corresponding prescribed risk weights introduced under Basel I.
- **Worked Example — Computing RWA and Capital Under Basel I:** A bank holds a portfolio consisting of three assets: ₹$100$ crore in standard corporate loans, ₹$10$ crore in government bonds, and ₹$50$ crore in residential mortgages. Using the Basel I fixed risk weights and the $8\%$ Cooke Ratio, calculate the bank's total Risk-Weighted Assets ($\text{RWA}$) and its minimum required capital.

**[Structural Weaknesses of Basel I]**
- Identify the core structural flaws of Basel I (flat corporate weighting, portfolio diversification, and borrower concentration) and explain the perverse lending incentive they created—clarifying the meaning of **interest margin** in lending relative to other finance meanings of *margin*.

### Basel II (2004): Risk Sensitivity and the Three Pillars
**[The Three-Pillar Architecture]**
- State and explain each of the **Three Pillars** introduced under Basel II (Pillar 1, Pillar 2, and Pillar 3), distinguishing **credit risk**, **market risk**, and **operational risk**.
- Distinguish the two risk-sensitive credit risk approaches introduced under Basel II (SA and IRB) and explain how Basel II altered capital treatment across corporate credit grades compared with Basel I.

**[Crisis-Exposed Blind Spots]**
- Explain the major blind spots in Basel II exposed by the Global Financial Crisis, including the mechanics of **mortgage-backed securities (MBS)** / **securitisation** (and tranches), **hybrid or debt-like capital instruments** versus **going-concern** loss absorption, excessive leverage, public **bailouts**, and the distinction between **solvency** and **liquidity**.

### Basel III (2010 Onwards): Multi-Layered Micro- and Macroprudential Reforms
**[Micro- vs. Macroprudential Shift and Reform Package]**
- Distinguish between **microprudential** and **macroprudential** banking regulation, and give a working definition of **procyclicality**.
- Outline the Basel III reforms under **Pillar 1** covering: (a) **$\text{CET1}$** (including **regulatory deductions**), **CCB** (including restrictions on **discretionary distributions**), **CCyB**, and loss absorption at the **Point of Non-Viability (PONV)** (and its effect on **moral hazard**); (b) enhanced risk coverage—revised standardised approaches, internal model constraints, **CVA risk**, **Counterparty Credit Risk (CCR)**, **Central Counterparties (CCPs)**, securitisation reforms, exposures to CCPs and equity investments in funds, and the **revised output floor**; and (c) the non-risk-based **Leverage Ratio**.
- Outline the Basel III enhancements under **Pillar 2** (including **supervisory colleges** and **IRRBB**), **Pillar 3** (including the standardised prudential dashboard), **Global Liquidity Standards** (including underlying liquidity principles and **intraday liquidity** monitoring), **G-SIBs / D-SIBs** (with **HLA** surcharges), and the **Large Exposures regime**.

**[Cross-Accord Synthesis and Persistent Limitations]**
- Compare **Basel I**, **Basel II**, and **Basel III** across core focus, credit risk weights, risks covered, capital quality and buffers, leverage and liquidity backstops, and systemic oversight.
- Evaluate the persistent structural limitations of the Basel framework: historical lag, shadow banking arbitrage, and non-binding international enforcement.

## 2.2 Financial Stability, Capital Quality, and the Basel III Stability Stack

### Capital Quality Tiers and Loss-Absorption Hierarchy
**[Capital vs. Cash and Going- vs. Gone-Concern Tiers]**
- Clarify the balance-sheet distinction between **cash** (reserves) and **regulatory capital**, and define what **financial stability** means for a bank during an economic downturn.
- Use the balance-sheet identity to explain the mechanism by which loan write-offs are absorbed in real time without altering depositors' claims.
- Define **Common Equity Tier 1 ($\text{CET1}$)**, **Additional Tier 1 ($\text{AT1}$)**, and **Tier 2** capital, specify their exact loss-absorption hierarchy, and contrast **going-concern** versus **gone-concern** loss absorption.
- Explain the specific functional role of each qualifying feature of **$\text{AT1}$** instruments (*preferred shares*, *non-cumulative*, *perpetual*, and *contingent*) and contrast them with **Tier 2 subordinated debt** (including fixed maturity, mandatory interest, and liquidation priority).
- **Worked Example — Capital Quality vs. Capital Quantity Under Stress:** Bank A and Bank B each report an identical Total Capital Ratio of $8\%$ of $\text{RWA}$. However, Bank A holds $3\%$ in $\text{CET1}$ and $5\%$ in Tier 2 subordinated debt, whereas Bank B holds $7\%$ in $\text{CET1}$ and $1\%$ in Tier 2 debt. Both banks suffer a sudden loss equal to $4\%$ of their $\text{RWA}$. Determine the outcome for each bank and explain why capital composition is decisive.

### Minimum Capital Requirements and the Cliff-Edge Problem
**[Nested Base Floors and RBI's Standard]**
- State the Basel III global minimum capital ratios (before buffers) for **$\text{CET1}$**, **Total Tier 1**, and **Total Capital**, explain how these nested ratios cap reliance on lower tiers while permitting upward substitution by higher-quality capital, and compare the global Total Capital floor with the RBI's domestic **$\text{CRAR}$** floor.
- Explain the **cliff-edge problem** created by relying solely on a single bare minimum statutory capital floor.

### Capital Buffers: Graduated Absorption and Macroprudential Control
**[CCB and CCyB Mechanics]**
- Define the **Capital Conservation Buffer (CCB)**, state its size, eligible capital tier, and resulting effective normal-times global and RBI thresholds, and explain the quartile-based earnings-retention mechanism affecting dividends, **share buybacks**, and executive bonuses when a bank dips into the CCB.
- Define the **Countercyclical Capital Buffer (CCyB)**, state its range, eligible capital tier, and dynamic activation/release mechanism, and contrast its macroprudential role with the permanent role of the CCB.

### Non-Risk-Based Leverage Ratio and Global Liquidity Standards
**[Leverage Backstop and Liquidity Ratios]**
- Define the **Basel III Leverage Ratio**, state its formula, numerator, denominator (including off-balance-sheet items), global minimum floor, and implied exposure-to-capital cap, and explain why it deliberately excludes risk weights.
- Define the **Liquidity Coverage Ratio ($\text{LCR}$)**, state its formula, minimum threshold, and stress horizon, and unpack **High-Quality Liquid Assets ($\text{HQLA}$)** (including what *unencumbered* means) and **total net cash outflows**.
- Define the **Net Stable Funding Ratio ($\text{NSFR}$)**, state its formula, minimum threshold, and structural horizon, and explain how **$\text{ASF}$** and **$\text{RSF}$** address long-term maturity mismatches across the balance sheet.
- Synthesise all layers of the **Basel III Stability Stack**, stating each layer's metric, requirement, and primary complementary purpose.

## 2.3 Credit Risk Measurement Approaches: Standardised Approach (SA) vs. IRB

### The Standardised Approach (SA)
**[SA Workflow and External Credit Ratings]**
- Identify which types of banks typically use the **Standardised Approach (SA)** and state its two-step calculation for $\text{RWA}$ and required capital under both global Basel and RBI base floors.
- Explain how **external credit rating agencies** assess borrowers, name key domestic (Indian) and global agencies, outline the broad letter-grade structure (including rating notches), and distinguish **investment-grade** from **speculative / non-investment-grade** tiers.

**[Corporate and Non-Corporate SA Risk Weights]**
- State the typical Standardised Approach risk weights across corporate external credit rating bands (including unrated corporates and **SMEs**) and across major non-corporate asset classes (cash on hand, domestic sovereign government bonds, residential mortgage loans, retail loans to individuals, commercial real estate loans, unrated SME loans, and credit card receivables).
- Explain the economic rationale behind each non-corporate risk weight—including the difference in sovereign default risk for domestic-currency versus foreign-currency/foreign bondholders, small-ticket retail diversification, commercial versus residential real estate volatility, and the mechanics of **credit card receivables**.
- **Worked Example — Multi-Asset Portfolio Under the Standardised Approach vs. Basel I:** A bank holds three assets: ₹$100$ crore in loans to an $\text{A}$-rated corporate borrower, ₹$10$ crore in $\text{AAA}$-rated domestic government bonds, and ₹$50$ crore in residential mortgages.
  1. Calculate the bank's total $\text{RWA}$ under the Standardised Approach and its required capital under RBI's $9\%$ minimum ratio.
  2. Compare this with Basel I fixed risk weights (and with an unweighted flat $8\%$ charge on total nominal assets).

### Credit Risk Mitigation (CRM) and Collateral Offsets
**[Simple vs. Comprehensive Approach]**
- Contrast the **Simple Approach** and the **Comprehensive Approach** to **Credit Risk Mitigation (CRM)** using eligible collateral, and explain the mechanism and purpose of **volatility haircuts** in finance.
- **Worked Example — Collateral-Mitigated RWA Under the Simple Approach:** A bank has an ₹$80$ crore loan exposure to a $\text{B}+$-rated corporate borrower carrying a $150\%$ risk weight. The loan is secured by ₹$70$ crore of $\text{A}$-rated corporate bonds, which carry a $50\%$ risk weight. Compute the loan's unmitigated $\text{RWA}$ and its collateral-mitigated $\text{RWA}$ under the Simple Approach.
- Explain the liquidity rationale and regulatory treatment of ultra-liquid collateral and reserves (such as cash, foreign-exchange cash holdings, and **gold-backed loans**, including overcollateralisation offsets/deductibles), and analyze how capital-constrained banks use them strategically.

### Strengths and Limitations of the Standardised Approach
**[Trade-Offs and Structural Gaps]**
- Evaluate the practical advantages of the Standardised Approach alongside its structural limitations: the **Unrated Borrower Puzzle**, **rating band heterogeneity**, **lagging indicators**, and **incomplete rating coverage**.

### The Internal Ratings-Based (IRB) Approach
**[Motivation, Core Risk Parameters, and Expected vs. Unexpected Loss]**
- Explain the economic motivation for introducing the **IRB Approach** by contrasting a conservative, low-default lender against an aggressive, high-default lender facing unrated corporate borrowers under the Standardised Approach.
- Define the four IRB credit risk parameters—**Probability of Default ($PD$)**, **Loss Given Default ($LGD$)** (and its relation to recovery rate), **Exposure at Default ($EAD$)** (contrasting fixed term loans with revolving facilities), and **Maturity ($M$)**.
- State the formula for **Expected Loss ($EL$)**, explain its three-dimensional box intuition, clarify the meaning of **interest rate spread**, and justify why IRB regulatory capital targets **Unexpected Loss ($UL$)** rather than Expected Loss.

**[WCDR, Asset Correlation, and IRB Capital / RWA Formulas]**
- Define the **Worst-Case Default Rate ($WCDR$)** in distributional terms, state its regulatory confidence level, and analyze how **asset correlation ($\rho$)** versus **idiosyncratic risk** governs the gap between $WCDR$ and baseline $PD$.
- State the **Basel IRB Capital Requirement ($K$)** formula (unpacking every variable including the **Maturity Adjustment ($MA$)**) and derive the scaling constant used to convert $K$ into **$\text{RWA}_{\text{IRB}}$**.
- **Worked Example — Expected Loss vs. IRB Unexpected-Loss Capital:** A bank extends a ₹$10$ crore loan to a manufacturing company ($EAD = \text{₹}10\text{ crore}$). Its validated internal models estimate a one-year $PD = 1\%$ and $LGD = 70\%$. Under a severe $99.9\%$ downturn scenario, the model predicts a Worst-Case Default Rate of $WCDR = 5\%$ (assume a baseline maturity adjustment $MA = 1$). Calculate:
  1. The loan's **Expected Loss ($EL$)** and explain how the bank covers it.
  2. The **IRB Unexpected-Loss Capital Requirement** needed against this exposure.

### Foundation IRB (F-IRB) vs. Advanced IRB (A-IRB) and Model Governance
**[F-IRB vs. A-IRB and Anti-Gaming Safeguards]**
- Compare **Foundation IRB (F-IRB)** and **Advanced IRB (A-IRB)** by specifying which risk parameters are bank-estimated versus regulator-prescribed in each tier.
- Explain the **moral hazard** and cross-bank $\text{RWA}$ variability concerns created by internal modelling discretion, and detail the three regulatory safeguards deployed to constrain them (including the **continuous validation and backtesting loop**, the **Basel III output floor**, and the **Leverage Ratio backstop**).
- Refute the three common misconceptions about IRB concerning: (a) coverage of expected losses, (b) monotonicity of required capital with respect to $PD$, and (c) unrestricted ability to reduce capital.
- Compare the **Standardised Approach** versus the **IRB Approach** across simplicity, cost, comparability, risk sensitivity, data requirements, and governance burden.

## 2.4 Capital Adequacy Ratio (CAR), RWA, and Bank Lending Decisions

### Capital Adequacy Ratio (CAR / CRAR) Mechanics
**[Formula, Off-Balance-Sheet Items, and Compliance Check]**
- Illustrate why $\text{RWA}$ is a more informative yardstick of solvency than raw total assets or an unweighted asset-to-capital ratio.
- State the expanded formula for **$\text{CAR}$ / $\text{CRAR}$** and explain every component of its numerator and denominator—including how **off-balance-sheet items** (such as **financial guarantees** and **letters of credit**) are translated into **credit equivalent amounts**, plus non-credit Pillar 1 risk charges.
- Define a **basis point ($\text{bp}$)** and explain why banks quote narrow capital cushions and rate changes in basis points rather than raw percentages.
- **Worked Example — Calculating Portfolio RWA and CAR Against RBI Minimums:** A bank holds a ₹$600$ crore asset portfolio composed of:
  - ₹$200$ crore in loans to $\text{AAA}$-rated corporates ($20\%$ risk weight),
  - ₹$300$ crore in loans to unrated small businesses ($100\%$ risk weight), and
  - ₹$100$ crore in residential mortgages ($35\%$ risk weight).

  The bank holds ₹$30$ crore in Tier 1 capital and ₹$4$ crore in Tier 2 capital. Compute its total $\text{RWA}$ and $\text{CAR}$, and evaluate its compliance against RBI's $9\%$ minimum floor.

### Capital as a Scarce Resource and Lending Capacity Ceiling
**[Why Capital Is Scarce and Maximum Lending Capacity]**
- Explain why regulatory capital grows far more slowly than deposits—referencing retained profits, **fresh equity issuances**, and **shareholder dilution**—and why it acts as a binding growth constraint.
- Rearrange the minimum $\text{CAR}$ constraint to derive the formula for a bank's maximum supportable risk-weighted assets (**$\text{RWA}_{\max}$**).
- **Worked Example — Capital Consumption — AAA Corporate Loan vs. Unrated SME Loan:** An Indian bank has exactly ₹$9$ crore of spare capital above RBI's $9\%$ minimum requirement. It is evaluating two competing ₹$100$ crore loan requests:
  - **Loan A:** ₹$100$ crore to an $\text{AAA}$-rated corporate ($20\%$ risk weight).
  - **Loan B:** ₹$100$ crore to an unrated small business ($100\%$ risk weight).

  Compute the $\text{RWA}$ added and regulatory capital consumed by each loan, and determine how many loans of each type the bank can approve with its ₹$9$ crore of spare capital.

### Loan Pricing, RAROC, and Portfolio Steering
**[RAROC Pricing and Capital-Cost Spread]**
- Explain the concept of **Risk-Adjusted Return on Capital ($\text{RAROC}$)** pricing in connection with shareholders' **Target Return on Equity ($\text{ROE}$)**, and derive the financially rigorous formula for a loan's **extra capital-cost margin** (identifying how it fits alongside funding cost, operating cost, and expected-loss spread inside a loan's full interest rate).
- Compare the financially rigorous extra-margin formula against the alternative variant cited in the recorded lecture slides and justify the correct economic scaling with respect to $\text{CAR}_{\min}$.
- Analyze how regulatory risk weights steer bank lending across asset classes and explain how central banks adjust risk weights (such as on residential mortgages and credit cards) as a sectoral macroeconomic policy lever.

### Balance Sheet Case Study: Capital Headroom, Stress Testing, and Recovery Levers
**[Balance-Sheet Terms and End-to-End Case Study]**
- Define **capital headroom**, **write-off**, **credit downgrade**, **rights issue**, and sovereign-backed SME guarantee schemes (such as **CGTMSE**), explaining how each affects the numerator and/or denominator of $\text{CAR}$.
- **Worked Example — Full Bank Balance Sheet — Headroom, Lending Choices, Stress Test, and Recovery:** Consider a commercial bank with a ₹$1{,}000$ crore balance sheet funded by ₹$65$ crore in regulatory capital (own funds, $6.5\%$ of assets) and ₹$935$ crore in deposits and borrowings. Its assets are deployed as follows:
  - Cash & Government Securities (mandatory $20\%$ liquidity): ₹$200$ crore ($0\%$ RW)
  - Home Loans: ₹$200$ crore ($35\%$ RW)
  - $\text{AAA}$ Corporate Loans: ₹$200$ crore ($20\%$ RW)
  - Unrated SME Loans: ₹$300$ crore ($100\%$ RW)
  - Other Assets (fixed assets, etc.): ₹$100$ crore ($100\%$ RW)

  RBI mandates a total capital threshold of $11.5\%$ ($9\%$ base $\text{CRAR} + 2.5\%$ CCB).
  1. Compute baseline $\text{RWA}$, baseline $\text{CAR}$, and available **capital headroom** above $11.5\%$.
  2. Evaluate the impact on $\text{RWA}$, $\text{CAR}$, remaining headroom, and required extra pricing margin (at $9\%$ base $\text{CAR}$ and $15\%$ target $\text{ROE}$) of extending a new ₹$100$ crore loan portfolio into: (a) $\text{AAA}$ corporates ($20\%$ RW), (b) Home loans ($35\%$ RW), or (c) Unrated SMEs ($100\%$ RW).
  3. **Stress Test:** From the baseline balance sheet, suppose a downturn causes $5\%$ of the ₹$300$ crore SME book to go bad and be written off completely against Tier 1 capital, while the entire ₹$200$ crore $\text{AAA}$ corporate book is downgraded to $\text{A}$ ($50\%$ RW). Compute the post-stress capital, $\text{RWA}$, and $\text{CAR}$.
  4. **Recovery Levers:** Starting from the stressed position in (3), evaluate the standalone impact on $\text{CAR}$ of: (i) retaining ₹$5$ crore in earnings instead of paying dividends, (ii) raising ₹$10$ crore in fresh equity via a rights issue, (iii) pooling and securitising SME loans, and (iv) backing ₹$60$ crore of SME loans with sovereign/CGTMSE guarantees.

### Procyclicality, Early Warning Signals, and Prompt Corrective Action (PCA)
**[Feedback Loops and Supervisory Intervention]**
- Define **procyclicality** in bank capital regulation, trace the simultaneous numerator-and-denominator mechanism through which a downturn depresses $\text{CAR}$ and deepens a recession, and explain which Basel III tools counteract this cycle.
- Contrast bank-level monitoring of $\text{CAR}$ with borrower-level early warning signals, explaining why $\text{CAR}$ deteriorates ahead of a physical cash crisis and why supervisors scrutinise its *rate of decline* alongside its *level*.
- Define India's **Prompt Corrective Action (PCA)** framework and outline the escalating operational restrictions imposed as a bank crosses successive risk thresholds.

## 2.5 Applied Capital Stress Testing: Predicting CAR Breaches with Logistic Regression

### Scenario Simulation Setup and Exploratory Findings
**[Monte Carlo Grid and Breach-Rate Patterns]**
- Describe the role of a bank's **treasury and capital-planning desk** and specify the structure, sample size, three feature groups (including the economic meaning of `gdp_growth_pct` and `policy_rate_pct`), and binary target definition (`car_breach_flag`) of `capital_stress_scenario_grid.csv`.
- Analyze how the empirical $\text{CAR}$ breach rate varies across the `new_lending_risk_weight` buckets and explain how a treasury risk committee translates this pattern into lending risk appetite.

### Logistic Regression Pipeline and Economic Interpretation
**[Classification Workflow and Coefficient Signs]**
- Outline the supervised binary logistic regression pipeline used in `w2_Live_LendingRWA_CapitalAdequacy1.ipynb` (splitting strategy and ratio, leakage-free standardisation, model estimator, and evaluation metric) and explain why feature standardisation is essential before comparing log-odds coefficients across balance-sheet and macroeconomic inputs.
- Determine and justify the expected sign of the standardised logistic regression coefficient on $\text{CAR}$ breach probability for each predictor: `total_car_start_pct` / `tier1_ratio_start_pct`, `new_lending_cr`, `new_lending_risk_weight`, `starting_rwa_cr`, `policy_rate_pct`, and `gdp_growth_pct`.
- Define **$\text{RWA}$ density**, interpret what it reveals about a bank's overall balance sheet, and contrast the live-class logistic regression breach classifier with the companion lab's nonlinear regression model (**XGBoost**) trained on a multi-bank, multi-year panel dataset.
