> [!info] Lean Exam Briefing
> **The Big Picture:** Week 4 flips credit risk from backward-looking accounting (Week 3) to forward-looking measurement—breaking a single loan into $\text{PD}$, $\text{EAD}$, and $\text{LGD}$, scaling up to correlated portfolios where diversification hits a macro wall, deriving regulatory tail capital and concentration add-ons, and stress-testing $\text{PD}$ models against population drift.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 4 - Management of Credit Risk II.md>)

# The Big Picture: What This Week Is Really About

Think about how Week 3 handled credit risk: a borrower missed payments, crossed a $90$-day delinquency line, and the bank scrambled to classify the loan and book provisions. Week 4 asks a much smarter question: **before anyone defaults, how do we measure how much money we expect to lose—and how much capital we need if the economy blows up?**

The entire chapter unfolds as a four-step story. First (**4.1**), we zoom into a single loan and split credit loss into three moving parts: *will* the borrower default ($\text{PD}$), *how much* will they owe when they do ($\text{EAD}$), and *how badly* will we get burned after collateral recovery ($\text{LGD}$)? That gives us Expected Loss (priced into interest rates) versus Unexpected Loss (backed by shareholder equity via Basel's capital rules). Second (**4.2**), we zoom out to a whole loan book and hit a classic portfolio surprise: Expected Losses simply add up, but Unexpected Losses depend on whether borrowers stumble together.

Once correlation enters the room (**4.3**), the cozy assumption of independence collapses. We build the single-factor model behind Vasicek's Worst-Case Default Rate ($\text{WCDR}$), discover why rising correlation makes senior $\text{CDO}$ tranches bleed while lifting equity tranches, and fix Basel Pillar 1's blind spots with Pillar 2 concentration charges. Finally (**4.4**), we come down from theory to a Python lab and remember that $\text{PD}$ itself is just a model output—one that quietly degrades when the economy shifts under its feet.

---

# 4.1 Components of Credit Risk Models

## Splitting a Loan Into Three Independent Drivers

Suppose a bank approves ("sanctions") a ₹$1{,}000$ crore facility and the borrower later defaults. Rarely do you lose either $0\%$ or $100\%$ of the full limit—the borrower may only have drawn part of it, and selling collateral recovers some cash. So credit modeling splits loss into three distinct pillars:

- **Probability of Default ($\text{PD}$) — Borrower Solvency:** The chance over a horizon (usually $1$ year) that the **obligor** (borrower) fails to pay. Because insolvency and cross-default clauses usually knock out every loan of the same company at once, **$\text{PD}$ belongs to the borrower, not the individual loan contract (facility)**.
- **Exposure at Default ($\text{EAD}$) — Facility Drawdown:** How much money is actually owed the moment default hits. For a fixed term loan with scheduled $\text{EMI}$ amortization, $\text{EAD}$ is predictable. For revolving lines (credit cards, overdrafts, corporate cash credit secured by inventory/receivables), distressed borrowers quietly max out their undrawn limits before formal triggers fire (asymmetric information). So banks apply a **Loan Equivalent Factor ($\text{LEF}$)**—called **Credit Conversion Factor ($\text{CCF}$)** in Basel—to estimate what fraction of the undrawn commitment gets pulled before default. *(Note: in a loan account statement, "credits" mean deposits coming in and "debits" mean withdrawals going out—don't confuse that with "credit" meaning lending.)*
- **Loss Given Default ($\text{LGD}$) — Claim & Collateral Recoverability:** The fraction of $\text{EAD}$ permanently lost after liquidation, net of workout costs ($\text{LGD} = 1 - R$, where $R$ is the recovery rate). Unlike $\text{PD}$, **$\text{LGD}$ belongs to the specific facility**, driven by collateral liens and legal seniority. In a syndicated airport loan, $\text{SBI}$ holding the first charge on the land and $\text{HDFC}$/$\text{ICICI}$ holding junior claims face identical borrower $\text{PD}$—but junior lenders face far higher $\text{LGD}$.

Put those three pillars together and you get the week's foundational equation:

$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
$$

In plain English, this just says: *average loss equals the chance of default, times the balance exposed when it happens, times the slice of that balance you cannot recover.* For instance, a ₹$1{,}000$ crore book with $1\%$ $\text{PD}$ and $50\%$ recovery ($\text{LGD} = 50\%$) expects to lose ₹$5$ crore ($50\text{ bps}$) per year. Even smarter, banks engineer different products to squeeze different levers: Indian **gold loans** cap $\text{EAD}$ at $60\%$–$70\%$ of gold value (a $30\%$–$40\%$ haircut covering accrued interest and price swings) to push $\text{LGD}$ below $5\%$, while **housing loans** obsess over low $\text{PD}$ via strict income checks because residential foreclosure drags on forever.

## How Banks Actually Estimate PD, EAD, and LGD

For **$\text{PD}$**, banks track multi-year risk using a constant annual **hazard rate** ($\lambda$), giving cumulative default probability $Q(t) = 1 - e^{-\lambda t}$. Because a firm can only default once and the surviving pool shrinks over time, $Q(t)$ bends downward rather than scaling linearly (e.g., $\lambda = 1.5\%$ gives $7.23\%$ over $5$ years, not $7.45\%$). Depending on whether the borrower has traded debt, banks pick one of two estimation worlds:

- **Market-Implied $\text{PD}$:** Uses bond **credit spreads** $s(T)$ (extra yield above a matching risk-free sovereign bond, quoted in basis points where $100\text{ bps} = 1\%$) or **Credit Default Swap ($\text{CDS}$)** fees. *(Careful with overloaded jargon: "credit spread" is yield over risk-free; "interest spread" is loan yield minus deposit cost; "bid–ask spread" is a dealer's buy–sell gap.)* Equating the annual protection fee $s(T)$ to expected annual default loss gives a classic shortcut:

$$
\lambda = \frac{s(T)}{1 - R}
$$

In plain English, this just says: *if you divide the annual default-insurance fee by the loss suffered per default, you back out how often the market thinks default happens.* Notice the exam-favorite twist: holding the spread $s(T)$ fixed, a **lower** recovery rate $R$ makes each default hurt more, so the market implies defaults happen **less** frequently (lower $\lambda$ and $Q(t)$).

- **Empirical $\text{PD}$:** For unlisted firms and households, banks turn to **rating agencies** (Moody's, S&P, Fitch; $\text{CRISIL}$ in India) and historical cumulative default tables—where dropping across the investment-grade cliff from **Baa** to **Ba** multiplies $1$-year default odds over sixfold ($0.174\% \to 1.110\%$). Retail books use statistical **scorecards** and credit bureaus ($\text{CICs}$ like $\text{CIBIL}$) for risk-based pricing (e.g., charging $8.40\%$ for $\text{CIBIL} \ge 800$ vs. $9.15\%$ below $700$). For unrated manufacturers, **Altman's Z-Score** ($1968$) blends five balance-sheet and market ratios (Working Capital, Retained Earnings, $\text{EBIT}$, Market Value of Equity over Book Liabilities, and Sales—all scaled by Total Assets except equity-to-liabilities): $Z > 3.0$ is safe, $1.8 \le Z \le 2.7$ is the grey/caution zone, $Z < 1.8$ signals distress, and $2.7 < Z \le 3.0$ is an intermediate borderline band.

For **$\text{EAD}$**, the corporate revolving example nails the danger: a client with a ₹$500$ crore limit currently drawing ₹$250$ crore ($50\%$ used) in a segment that hits $90\%$ utilization at default has $\text{LEF} = (90 - 50)/(100 - 50) = 80\%$, pushing $\text{EAD}$ to **₹$450$ crore**—nearly double today's drawn balance!

For **$\text{LGD}$**, historical corporate bond recoveries drop cleanly down the seniority ladder—from **senior secured** ($52.2\%$ recovery, $47.8\%$ $\text{LGD}$) to **senior unsecured** ($37.2\%$) and **junior subordinated** ($24.7\%$ recovery, $75.3\%$ $\text{LGD}$), with only a tiny sample-noise blip between senior subordinated ($31.0\%$) and subordinated ($31.4\%$). Banks estimate $\text{LGD}$ three ways:

| $\text{LGD}$ Method | Data Source & Idea | Key Catch / Lab Takeaway |
| :--- | :--- | :--- |
| **Market $\text{LGD}$** | Post-default secondary-market bond prices ($1 - \text{price as \% of par}$) | Already bakes in expected delays and expenses (e.g., trading at $52\%$ of par $\implies 48\%$ $\text{LGD}$) |
| **Workout $\text{LGD}$** | Actual cash collected during restructuring/liquidation of non-traded loans | Must subtract legal/workout fees *and* discount delayed cash flows back to default date (pushes ₹$49$ cr net on ₹$100$ cr over $2$ years past $51\%$ $\text{LGD}$) |
| **Implied Market $\text{LGD}$** | Pre-default bond prices or credit spreads | Backed out via structural or reduced-form pricing models |

## Procyclicality, Expected vs. Unexpected Loss, and Basel Capital

Here is the nasty real-world headache: in a recession, all three pillars worsen **at the same time**—a feedback loop called **procyclicality**. Job losses spike $\text{PD}$, desperate borrowers max out credit lines (raising $\text{EAD}$), and fire-sale collateral auctions crush recovery (spiking $\text{LGD}$). Contrast two borrowers both with $\text{CIBIL} > 800$ and ₹$5$ lakh limits: an amortizing vehicle term loan shrinks $\text{EAD}$ and keeps resale collateral, while an unsecured credit card gets fully drained with steep workout losses.

That is why banks separate **Through-the-Cycle ($\text{TTC}$)** long-run averages, **Point-in-Time ($\text{PIT}$)** current conditions, and stressed **Downturn** parameters. Regulators require stressed **Downturn $\text{LGD}$ ($\text{BLGD}$)** from expected $\text{LGD}$ ($\text{ELGD}$):

$$
\text{BLGD} = 0.08 + 0.92 \times \text{ELGD}
$$

In plain English, this puts a $92\%$ weight on average $\text{LGD}$ and an $8\%$ weight on total wipeout—guaranteeing a **hard $8\%$ loss floor** even if you think collateral recovers $100\%$.

Now separate the two tiers of risk management. **Expected Loss ($\text{EL}$)** is the predictable *mean*—you cover it with **loan pricing (credit spreads)** and routine **loan-loss provisions** (Stage 1–3 reserves under Ind $\text{AS}$ / $\text{IFRS}$). **Unexpected Loss ($\text{UL}$)** is the painful *surprise above $\text{EL}$*—you cover it with **shareholder equity capital**. If that ₹$1{,}000$ crore book (budgeted $\text{EL} =$ ₹$5$ crore) sees defaults triple from $1\%$ to $3\%$ in Year $3$, actual losses hit ₹$15$ crore; because depositor liabilities stay fixed, the extra ₹$10$ crore comes straight out of shareholders' equity rupee-for-rupee.

Unlike **market risk**—where gains and losses look roughly symmetric and Gaussian variance–covariance $\text{VaR}$ works decently—**credit loss distributions** are violently skewed: capped upside (interest income), huge tall spike near zero loss, and a fat, ugly right tail of principal wipeouts. Gaussian $\text{VaR}$ badly understates insolvency risk.

Enter the **Basel Committee's** capital frameworks. Under Basel II/III, validated banks graduate from external ratings (**Standardized Approach**) to **Foundation IRB ($\text{F-IRB}$)** (bank estimates $\text{PD}$; regulator sets $\text{EAD}$ and $\text{LGD}$) or **Advanced IRB ($\text{A-IRB}$)** (bank models all three). Basel $\text{IRB}$ sets a **$99.9\%$ one-year confidence standard** ($1$-in-$1{,}000$-year survival), using **Vasicek's Worst-Case Default Rate ($\text{WCDR}$)** (derived in 4.3). Equity capital bridges only $\text{WCDR} - \text{PD}$ (since $\text{EL}$ is already provisioned; the ultra-tail $0.1\%$ remains residual risk). For corporate loans, Basel multiplies in a **Maturity Adjustment ($\text{MA}$)** because longer maturities suffer bigger mark-to-market hits from rating downgrades (the slope $b$ is steeper for safe, low-$\text{PD}$ borrowers who have further to fall; $M = 1 \implies \text{MA} = 1$; anchor is $2.5$ years), and multiplies capital by $12.5$ ($1/0.08$) to express **Risk-Weighted Assets ($\text{RWA}$)**.

| Framework (₹$100$ cr A-rated corporate book) | Risk-Weight Logic | Resulting $\text{RWA}$ | Required Capital ($8\%$) |
| :--- | :--- | :---: | :---: |
| **Basel I** | Flat $100\%$ corporate weight | ₹$100$ crore | ₹$8.00$ crore |
| **Basel II Standardized** | External rating ($50\%$ for A-rated) | ₹$50$ crore | ₹$4.00$ crore |
| **Basel II/III $\text{IRB}$** | Risk-sensitive $\text{PD}$, $\text{LGD}$, $\text{WCDR}$, $\text{MA}$ | ₹$39.3$ crore | ₹$3.14$ crore |

> [!note] Why Basel III Added Buffers
> Risk-sensitive $\text{IRB}$ capital shrinks in booms and surges in recessions—which can worsen credit crunches. Basel III counters this procyclicality with two equity cushions (as $\%$ of $\text{RWA}$): the permanent **$2.5\%$ Capital Conservation Buffer** (breaching it restricts dividends and bonuses) and the time-varying **Countercyclical Capital Buffer (up to $2.5\%$)**, built up during credit booms and released to $0\%$ in downturns.

---

# 4.2 Expected Loss and Portfolio Risk Basics

## Why EL Adds Up—and UL Refuses To

Once you step back from a single loan to a bank's full portfolio, a sharp asymmetry jumps out. **Expected Loss is strictly additive** regardless of whether borrowers move together or independently—sum the individual $\text{EL}_i$ values and you're done (e.g., three corporate loans totaling ₹$450$ crore $\text{EAD}$ simply sum to ₹$2.90$ crore $\text{EL}$). **Unexpected Loss is NOT additive**, because in an $N$-loan book there are only $N$ standalone variance terms versus $N(N-1)$ pairwise covariance terms!

- **Zero covariance:** Risk drops below the sum of standalone $\text{SD}$s (pure diversification).
- **Negative covariance:** Natural hedge (e.g., oil importer vs. petroleum exporter), cutting risk even more.
- **Positive covariance:** Shared stress (e.g., cement maker and its limestone supplier), dragging portfolio $\text{SD}$ back up toward the worst-case sum.

## Credit Migration and the CreditMetrics Pipeline

Defaults aren't the only way a loan loses money before maturity. If an A-rated $5$-year loan paying a fixed $8\%$ coupon gets downgraded to Baa where buyers demand $9.5\%$, its **mark-to-market ($\text{MtM}$)** value immediately drops below par. Capturing joint upgrades, downgrades, and defaults across $N$ loans creates an exploding $8^N$ state grid (with $8$ rating grades). JPMorgan's **CreditMetrics** ($1997$) tames this in six steps:

```mermaid
flowchart LR
    A["1. Loan Specs (tenor, rating, coupon)"] --> B["2. Horizon & Transition Matrix"]
    B --> C["3. Revalue Grades (spreads & LGD)"]
    C --> D["4. Joint Probabilities (Gaussian copula)"]
    D --> E["5. Aggregate Portfolio Value"]
    E --> F["6. Mean, SD (UL) & Credit VaR"]
```

For small examples (like the chapter's two-loan $9$-state grid), independence cuts portfolio $\text{SD}$ from a naive sum of ₹$30.34$ crore down to ₹$21.65$ crore (an **₹$8.69$ crore diversification benefit**). Turn on positive correlation and $\text{EL}$ stays completely flat—while probability mass slides off the offsetting corners `(Upgrade, Default)` onto the main diagonal `(Default, Default)`, fattening the crash tail. At real-bank scale ($N$ large), explicit enumeration is replaced by a **Gaussian copula** and **Monte Carlo simulation**.

*(Watch the overloaded jargon: in probability, "marginal" means a single loan's standalone distribution; in pricing below, "marginal" means incremental derivative impact; "margin" separately means trading collateral or profit spread.)*

## Granularity, the Macro Floor, and Pricing Loans Correctly

Splitting ₹$1$ billion into $1{,}000$ independent ₹$1$ million loans (Bank A) versus $10$ lumpy ₹$100$ million loans (Bank B) leaves $\text{EL}$ identical at ₹$4$ million—yet one default wipes out $0.1\%$ of Bank A versus $10\%$ of Bank B! Under i.i.d. loans, **granularity** shrinks portfolio percentage-loss $\text{SD}$ by $1/\sqrt{N}$ (about $10\times$ safer at Bank A: ₹$1.26$M vs. ₹$12.6$M). Real-world loans, however, carry low positive covariance ($\bar{c} > 0$), so as $N \to \infty$:

- **Idiosyncratic (firm-specific) risk** ($\sigma^2/N$, fraud or operational failure) **diversifies away**.
- **Systematic (macroeconomic) risk** ($\bar{c}$, recessions, rate hikes, FX shocks) **stays as an irreducible floor**.

In an infinitely granular single-factor world where idiosyncratic noise vanishes, $99.9\%$ tail loss actually becomes additive—which is the exact mathematical excuse that lets Basel sum individual loan $\text{RWA}$s!

To price a *new* loan fairly above cost of funds, operating costs, and $\text{EL}$, a credit committee should charge for the loan's slice of **portfolio** $\text{UL}$, not its standalone volatility. That is **Marginal Risk Contribution ($\text{MRC}_i$)**:

$$
\text{MRC}_i \approx \frac{\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}})}{\operatorname{SD}(\text{Loss}_{\text{port}})} = \rho_{i,\text{port}} \times \operatorname{SD}(\text{Loss}_i)
$$

In plain English, this just says: *a loan's true risk contribution equals its own volatility scaled by how tightly it stumbles alongside the rest of your book.* Better yet, $\text{MRC}$ adds up exactly to total portfolio $\text{SD}$ (Euler allocation, zero double-counting). In the chapter's ₹$10$ million loan example ($200\text{ bps} =$ ₹$200{,}000$ spread, ₹$90{,}000$ $\text{EL}$), standalone pricing quotes a laughably tiny ₹$900$ capital cost—whereas $\text{MRC}$ charges **₹$13{,}500$** at low correlation ($\rho = 0.15$, net profit ₹$96{,}500$) and **$3.33\times$ more—₹$45{,}000$**—in a crowded sector ($\rho = 0.50$, net profit ₹$65{,}000$).

> [!warning] Three Myths About Diversification
> 1. **It never reduces Expected Loss**—$\text{EL}$ is linear and ignores correlation.
> 2. **High borrower count alone isn't diversification**—$100$ builders in one city share one regional crash.
> 3. **It evaporates in severe downturns**—correlations spike right when you need buffers most.
>
> That's why Basel tracks concentration caps across **five dimensions**: individual obligor, industry/sector, geography, facility/product type, and counterparty exposure (broader than obligor—covers derivatives, guarantees, and interbank links).

---

# 4.3 Advanced Portfolio Risk Concepts

## From Single-Factor Returns to Vasicek's WCDR

If two firms each have a $1\%$ $\text{PD}$ and were independent, both defaulting together would be a $0.01\%$ ($1$-in-$10{,}000$-year) fluke. Real recessions cluster defaults violently. Borrowing Merton's structural idea (default happens when a firm's asset value drops below its debt), we standardize firm $i$'s asset return into a **Single-Factor Gaussian Copula Model**:

$$
X_i = \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i
$$

In plain English, this just says: *every borrower's health is a weighted blend of one shared macroeconomic weather factor ($Z$) and their own private luck ($\varepsilon_i$), glued together by asset correlation $\rho$.* Firm $i$ defaults whenever $X_i$ falls below $N^{-1}(\text{PD}_i)$. Since asset values aren't continuously traded, banks proxy $\rho$ using **equity return correlation** (typically $0.12$ to $0.40$ for corporates).

Now condition on a terrible recession state $Z$: once $Z$ is fixed, borrowers' private shocks $\varepsilon_i$ are independent again, so by the Law of Large Numbers the realized default fraction equals the conditional default probability. Setting $Z$ to the $(1 - X)\text{th}$ percentile worst-case macro shock gives **Vasicek's Worst-Case Default Rate ($\text{WCDR}$)**:

$$
\text{WCDR}(T, X) = N\!\left(\frac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(X)}{\sqrt{1 - \rho}}\right)
$$

In plain English, this just says: *take the borrower's normal default cutoff, push it harder with a once-in-a-lifetime macro shock scaled by correlation $\rho$, and read off the resulting portfolio default rate.* At $\rho = 0$, $\text{WCDR}$ collapses to $\text{PD}$; as $\rho \to 1$, it surges toward $100\%$. For a ₹$10$ crore homogeneous corporate book ($\text{PD} = 1\%$, $\text{LGD} = 60\%$, $\rho = 0.2$), a $99.5\%$ stress event ($1$-in-$200$ years) explodes $\text{WCDR}$ to $9.5\%$, demanding **₹$51$ lakh** in unexpected-loss capital—**$8.5\times$** the ₹$6$ lakh $\text{EL}$!

## Basel Correlation Rules, Migration, and the CDO Twist

Because empirical $\rho$ is noisy yet swings $\text{WCDR}$ massively, **Basel fixes $\rho$ even for $\text{A-IRB}$ banks**:

| Exposure Class | Basel $\rho$ Rule | Maturity Adj. ($\text{MA}$)? | Economic Intuition |
| :--- | :--- | :---: | :--- |
| **Corporate / Sovereign / Bank** | $\approx 0.12(1 + e^{-50\cdot\text{PD}})$ (drops from $0.24 \to 0.12$) | Yes | Low-$\text{PD}$ blue chips rarely fail on their own—mostly in systemic crashes (high $\rho$). Risky firms fail idiosyncratically (low $\rho$). |
| **Residential Mortgages** | Fixed $0.15$ | No | Shared exposure to regional housing and jobs (₹$50$ cr book, $0.5\%$ $\text{PD}$, $20\%$ $\text{LGD}$ cuts $\text{RWA}$ from ₹$25$ cr under Basel I to **₹$7.8$ cr**!). |
| **Qualifying Revolving Retail** | Fixed $0.04$ | No | Credit cards/overdrafts are mostly independent household shocks. |

CreditMetrics extends this same Gaussian copula beyond binary default to **multi-state rating migrations** by slicing the standard normal line at cumulative transition cutoffs. And in structured credit, **Collateralized Debt Obligations ($\text{CDOs}$)** pool hundreds of debt exposures into prioritized **tranches** *(distinct from project-finance installment tranches)* where losses climb from the bottom up: **equity (first-loss)** wipes out first for the highest yield, then **mezzanine**, while **senior** gets hit last.

> [!summary] The Classic CDO Correlation Exam Twist
> Holding $\text{EL}$ fixed, **raising default correlation $\rho$ widens the loss distribution**—creating *both* more catastrophic systemic crashes and more squeaky-clean zero-default booms.
> - **Equity tranche benefits:** Downside is capped once its thin slice (say $0\%$–$3\%$) wipes out, so booms boost expected payout.
> - **Senior tranche suffers:** Already paid in full during calm states (zero upside from booms), yet gets slammed in systemic crashes.

## Concentration Risk: Name, Sector, and Pillar 2

The Basel Committee labels **concentration risk** the single biggest historical killer of banks—and it comes in two flavors: **name (single-obligor) concentration** (huge exposure to one borrower or connected conglomerate) and **sector/factor concentration** (many separate borrowers sharing one industry, region, or commodity shock—like $50$ unrelated buyers inside one apartment complex).

Basel's **Pillar 1 $\text{IRB}$** relies on the **Asymptotic Single Risk Factor ($\text{ASRF}$)** model ($N \to \infty$ and one global factor $Z$). Finite lumpy books break *Asymptotic* (**granularity risk**); clustered books break *Single Risk Factor* (**sector risk**). So Pillar 1 understates true $\text{UL}$, forcing banks to hold extra **Pillar 2 capital add-ons** via their **Internal Capital Adequacy Assessment Process ($\text{ICAAP}$)** (alongside Pillar 3's Market Discipline disclosures).

To spot **name concentration**, banks use the **Herfindahl–Hirschman Index ($\text{HHI}$)**:

$$
\text{HHI} = \sum_{i=1}^{N} \left(\frac{\text{EAD}_i}{\text{Total EAD}}\right)^2
$$

In plain English, this just says: *square each borrower's share of your total loan book and add them up—higher means lumpier.* It spans $1/N$ (perfectly granular) to $1$ (single-borrower monopoly), with $N_{\text{eff}} = 1/\text{HHI}$ giving the effective count of equal-sized borrowers (antitrust conventions multiply by $10{,}000$). Comparing two ₹$1{,}000$ crore books with identical ₹$13.5$ crore $\text{EL}$: $100 \times$ ₹$10$ crore has $\text{HHI} = 0.01$, while $10 \times$ ₹$100$ crore has $\text{HHI} = 0.10$—where a *single* default costs ₹$45$ crore ($>3\times$ annual $\text{EL}$).

The catch? **$\text{HHI}$ is completely blind to sector concentration** (a hundred real-estate loans still score $\text{HHI} = 0.01$). That is why banks add **multi-factor models** like **CreditPortfolioView**, linking industry/country $\text{PD}$s to macro drivers ($\text{GDP}$ growth, unemployment, interest rates, FX). Even when two borrowers are *conditionally independent* given the state of the economy, shared macro sensitivity induces **strictly positive unconditional default correlation** (by the Law of Total Covariance—seeing one default shifts belief toward recession and pushes the other's $\text{PD}$ up!). In practice, banks control concentration with three levers: hard **exposure limits** ($\%$ of equity), **$\text{MRC}$ analysis**, and **stress testing**—for example, shocking an ₹$8{,}000$ crore $\text{CRE}$ book from $2.5\%$ to $6\%$ $\text{PD}$ and $15\%$ to $35\%$ $\rho$ vaults $\text{UL}$ from ₹$560$ crore to ₹$2{,}120$ crore, putting a **₹$1{,}560$ crore shortfall** straight into Pillar 2 $\text{ICAAP}$.

---

# 4.4 Applied Lab: PD Model Robustness Under Population Drift

Everything above treats $\text{PD}$ as a trustworthy input—yet for retail and $\text{SME}$ books, $\text{PD}$ comes from historical data. When inflation, macro cycles, or looser **underwriting standards** shift the borrower mix, your model faces **population drift** (covariate shift). The Week 4 lab tests whether fancy accuracy in development survives an **out-of-time** shift to a stressed later cohort.

## Setup and Anti-Leakage Design

Both datasets share eight predictors (`age`, `monthly_income`, `existing_loans`, `credit_utilization`, `delinquencies_24m`, `employment_years`, `loan_amount`, `dti_ratio`) predicting binary `default_flag`. In the drifted current sample, three early-warning stress features shift sharply upward: `credit_utilization`, `dti_ratio` (monthly debt dues divided by gross monthly income), and `delinquencies_24m`. Before training anything, the lab confirms drift via `default_flag.mean()` and overlaid normalized histograms.

To avoid **data leakage**, `StandardScaler` and all five classifiers are **fit exclusively on the development sample** and applied frozen to the drifted cohort:
- **Weakly regularized Logistic Regression** (`C=10.0`, light $L_2$ penalty; in scikit-learn, $C$ is *inverse* regularization strength).
- **Strongly regularized Bayesian-style Logistic Regression** (`C=0.05`, strong $L_2$ penalty = MAP estimation with a tight zero-mean Gaussian prior).
- **Random Forest**, **XGBoost**, and a **Neural Network (`MLPClassifier`)**.

Separating *calibration* (probability accuracy) from *discrimination* (rank-ordering), the lab measures rank decay under drift:

$$
\Delta\text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}
$$

In plain English, this just says: *subtract the model's current ranking score from its historical training score—the bigger the gap, the harder drift broke your model.*

## What the Experiment Teaches (and Next Week's Hook)

- **Complex models shine on paper, stumble on drift:** Nonlinear models (trees, XGBoost, MLPs) often top development $\text{AUC}$ by carving intricate local boundaries—but when `credit_utilization` and `dti_ratio` push past training bounds, tree ensembles flatten into piecewise-constant plateaus and suffer steeper $\Delta\text{AUC}$ than smooth linear log-odds models.
- **Regularization is drift insurance:** Cranking up $L_2$ regularization (`C=0.05`) gives up a sliver of in-sample fit in exchange for shrunk weights that don't overfit historical noise—keeping out-of-time rankings steady under stress.
- **Monitoring without waiting for defaults:** In production you can't wait $12$ months for default labels, so banks monitor live score shifts with the **Population Stability Index ($\text{PSI}$)** and individual input shifts with the **Characteristic Stability Index ($\text{CSI}$)**. Real-world governance picks models balancing discrimination, regularization, interpretability, and proven drift stability—setting up **Week 5**, which tackles dynamic $\text{PD}$, structural vs. reduced-form philosophies, Merton $\text{CDS}$ pricing, and behavioural scoring cut-offs.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **$\text{PD}$ / Hazard Rate ($\lambda$)** | Borrower-level chance of default; $\lambda$ is the instantaneous annual default intensity. |
| **$\text{EAD}$ / $\text{LEF}$ ($\text{CCF}$)** | Balance owed at default; fraction of undrawn revolving limit pulled prior to default. |
| **$\text{LGD}$ / $\text{BLGD}$** | Facility-level permanent loss fraction ($1 - R$); $\text{BLGD}$ is stressed downturn $\text{LGD}$ ($8\%$ floor). |
| **$\text{CDS}$ / Credit Spread** | Default-insurance swap / extra bond yield over risk-free debt (quoted in $\text{bps}$). |
| **$\text{TTC}$ / $\text{PIT}$ / Downturn** | Long-run average vs. current-state vs. stressed-recession risk parameters. |
| **$\text{EL}$ vs. $\text{UL}$** | Average loss (pricing + provisions) vs. tail surprise (shareholder equity capital). |
| **$\text{WCDR}$ & $\text{ASRF}$** | Vasicek's $99.9\%$ worst-case default rate under an infinitely granular single-factor model. |
| **$\text{RWA}$ & $\text{MA}$** | Risk-Weighted Assets ($12.5 \times$ capital); corporate Maturity Adjustment for downgrade risk. |
| **$\text{MRC}$** | Loan's incremental slice of portfolio $\text{UL}$ (drives correlation-aware risk-based pricing). |
| **$\text{HHI}$ & $\text{ICAAP}$** | Sum of squared exposure shares (name concentration); Pillar 2 bank-specific capital review. |
| **$\text{PSI}$ / $\text{CSI}$** | Label-free post-launch drift checks on score distribution ($\text{PSI}$) and input features ($\text{CSI}$). |

## If Asked in the Exam

- **Compare $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ (or EL vs. UL):** Emphasize obligor-level ($\text{PD}$) vs. facility-level ($\text{LGD}$), term vs. revolving ($\text{LEF}$/$\text{CCF}$), procyclicality, and the two-tier buffer (pricing/provisions for $\text{EL}$, shareholder equity for $\text{UL}$—plus credit's fat right tail vs. market risk's symmetric bell curve).
- **Market-implied $\text{PD}$ & $\text{LGD}$ methods:** Write $\lambda = s(T)/(1-R)$, explain the inverse recovery effect at fixed spread, and contrast Market $\text{LGD}$ (secondary price) vs. Workout $\text{LGD}$ (net of expenses, discounted to default date).
- **Why diversification fails & how to price loans:** Contrast additive $\text{EL}$ with non-additive covariance-driven $\text{UL}$; separate idiosyncratic ($\sigma^2/N$) from systematic ($\bar{c}$) risk; quote $\text{MRC}_i$ (Euler allocation) and the $5$ Basel concentration dimensions.
- **Vasicek, Basel correlation rules & $\text{CDO}$ tranches:** Outline $X_i = \sqrt{\rho}\,Z + \sqrt{1-\rho}\,\varepsilon_i \to \text{WCDR}$; note corporate $\rho$ *falls* with $\text{PD}$ ($0.24 \to 0.12$) while retail skips $\text{MA}$ (mortgages $0.15$, revolving $0.04$); explain why higher $\rho$ helps **equity** tranches and hurts **senior** tranches.
- **Concentration risk & $\text{PD}$ drift governance:** Pair Pillar 1 $\text{ASRF}$ violations with Pillar 2 $\text{ICAAP}$ add-ons; note $\text{HHI}$ detects name lumpiness but is *blind* to sectors (needs CreditPortfolioView + stress tests); tie Lab 4.4 to bias–variance, piecewise-constant tree extrapolation, $L_2$ drift insurance, $\Delta\text{AUC}$, and $\text{PSI}$/$\text{CSI}$.

## Common Traps to Avoid

- **Treating $\text{PD}$ as $\text{EL}$ or $\text{EAD}$ as current balance:** High-$\text{PD}$ gold loans still have low $\text{EL}$ (tiny $\text{LGD}$), and revolving lines can nearly double before default via $\text{LEF}$.
- **Claiming diversification reduces $\text{EL}$ or that high $N$ stops crashes:** $\text{EL}$ ignores correlation entirely, and $100$ borrowers in one sector still fail together when systematic $\rho$ spikes.
- **Using $\text{HHI}$ to rule out sector concentration:** $\text{HHI} = 0.01$ looks perfectly diversified on paper even if every single loan is metropolitan real estate.
- **Confusing higher $\text{CDO}$ correlation effects or fitting scalers on drifted data:** Higher $\rho$ helps *equity* (capped downside, more booms) and hurts *senior*; in drift labs, fit `StandardScaler` and models *only* on the development sample to prevent leakage.
