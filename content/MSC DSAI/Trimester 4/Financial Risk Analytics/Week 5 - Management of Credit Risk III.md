# 5.1 Approaches to Credit Risk Modelling

In earlier weeks, our credit risk toolkit leaned heavily on backward-looking accounting information—financial ratios, historical scorecards, and static snapshots of a borrower's probability of default ($PD$). While accounting statements tell us how a borrower performed in the past, financial markets never wait for the next quarterly report. In Week 5, we shift toward **forward-looking, dynamic, and market-driven credit risk modelling**, drawing primarily from John C. Hull (*Risk Management and Financial Institutions*, Chapters 19 and 21) and Padmalatha Suresh & Justin Paul (*Management of Banking and Financial Services*, Chapter 9).

Our overarching goal remains estimating Expected Loss ($EL = EAD \times PD \times LGD$) and managing credit risk proactively across portfolios. To get there, we first explore the two foundational philosophies for modelling default—**structural** and **reduced-form** models—and see how real-time market prices translate investor consensus into actionable early-warning signals.

## Structural vs. Reduced-Form Models

Suppose you are a credit analyst at Apex Credit Partners holding a $\$100\text{ million}$ corporate bond issued by Vanguard Logistics, which suddenly faces a sharp market sell-off. How do you estimate the likelihood that Vanguard will fail to repay over the next five years? You face a fundamental methodological choice: do you dig into the physical reality of Vanguard's fleet, assets, and debt obligations to see whether its balance sheet can hold up, or do you treat its sudden distress as an unpredictable statistical event calibrated directly from market prices?

Think of it like assessing whether a dam will fail. A **structural** engineer inspects the physical cracks in the concrete and measures the water pressure pushing against the wall. A **reduced-form** statistician ignores the physical dam altogether and instead models collapse as a random arrival event based on historical failure rates and market-priced risk indicators. Both philosophies answer the same core credit question, yet they approach it from completely different angles.

### Structural Models: Asking *Why* a Firm Defaults

In a structural framework, default is never a random bolt from the blue—it is a rational, endogenous economic outcome driven by the mechanics of the firm's balance sheet.

> [!abstract] Definition: Structural Credit Risk Model
> A **structural model** treats default as an economic event tied directly to a firm's financial condition: default occurs when the market value of the firm's assets ($V$) falls below its debt obligations ($D$). Rooted in corporate finance and option pricing theory, it explains both *why* and *when* default is triggered.

Why does falling below debt trigger default? Recall the balance sheet identity: assets equal liabilities plus equity. Equity acts as a shock-absorbing buffer owned by shareholders. As long as asset value exceeds debt, the firm is solvent—creditors can be repaid in full, and shareholders keep the residual surplus. When asset value drops below total debt obligations, that equity buffer is completely wiped out; the firm owes more than it is worth. Because shareholders enjoy **limited liability**, they cannot be forced to cover the shortfall out of pocket. Their rational economic move is to hand the keys of the company over to creditors and default.

This insight connects directly to option pricing theory: a firm's equity behaves like a **call option** on its underlying assets, with the face value of debt serving as the strike price (which we unpack formally in Section 5.3 via the Merton model). Prominent structural frameworks in practice include the **Merton model** and **Moody's KMV model**, both of which quantify creditworthiness through a firm's *Distance to Default*—how far its asset value sits above the default barrier.

Structural models offer clear economic intuition and link observable equity prices and volatility directly to balance sheet solvency. That makes them invaluable for long-term risk management, regulatory capital analysis, stress testing, and evaluating how corporate actions (such as taking on extra leverage) shift solvency. Yet they carry a major practical hurdle: while stock prices are visible every second, a firm's true total **market value of assets** and its **asset volatility** are *unobservable*. Analysts must infer these hidden parameters using mathematical models under simplified capital-structure assumptions, making structural outputs sensitive to volatility assumptions and often less precise at matching real-time bond or derivative prices.

### Reduced-Form Models: Asking *When* a Firm Defaults

If structural models peer inside the balance sheet to ask *why* a firm defaults, reduced-form models step outside the balance sheet and ask *when*.

> [!abstract] Definition: Reduced-Form (Intensity) Model
> A **reduced-form model** does not model the economic cause of default directly. Instead, it treats default as an exogenous, unpredictable random arrival event governed by a statistical process called the **hazard rate** (or **default intensity**), denoted by $\lambda$, calibrated directly from observed market prices such as corporate bond spreads or CDS spreads.

Classic examples of reduced-form frameworks include the **Jarrow–Turnbull model** and the **Duffie–Singleton model**. Because they bypass unobservable asset values and calibrate straight to traded credit spreads, reduced-form models are flexible, mathematically tractable, and remarkably accurate at fitting observed market prices. For this reason, trading desks and quants rely heavily on them for pricing and hedging liquid credit-sensitive instruments like corporate bonds and credit default swaps.

How do we translate an instantaneous default intensity $\lambda$ into a survival or default probability over a multi-year horizon $t$? Assuming a constant hazard rate $\lambda$, the probability that a borrower survives without defaulting up to time $t$ decays exponentially.

> [!theorem] Constant Hazard Rate Survival and Default Probability
> Under a constant annual hazard rate (default intensity) $\lambda > 0$, the survival probability $S(t)$ over a horizon of $t$ years and the corresponding cumulative probability of default $PD(t)$ are given by:
> $$
> S(t) = e^{-\lambda t}
> $$
> $$
> PD(t) = 1 - S(t) = 1 - e^{-\lambda t}
> $$

Here, $\lambda$ represents the instantaneous conditional likelihood of default—the probability of defaulting in the next tiny slice of time given that the borrower has survived so far. A higher $\lambda$ causes survival $S(t)$ to decay faster, meaning default is expected sooner on average.

> [!warning] Misconceptions: Accuracy and Non-Linear Accumulation
> Two common mistakes trip up analysts when working with these frameworks:
> 1. **Assuming structural models are automatically more accurate:** Because structural models rely on unobservable asset values and simplified capital structures, they are frequently *less* accurate at matching observed market prices than reduced-form models.
> 2. **Multiplying $\lambda$ linearly by $t$:** A constant annual hazard rate does *not* imply that cumulative default probability equals $\lambda \cdot t$. Because a borrower must survive every preceding year in order to be at risk in the next year, cumulative default probability rises **non-linearly**—specifically, it increases with $t$, but at a *decreasing rate* as the surviving cohort thins out (reflecting the survivability effect over longer horizons).

Let us see this non-linear accumulation in action with a concrete calculation.

> [!example] Example: Multi-Horizon Default Probabilities under a Constant Hazard Rate
> Assume a corporate borrower has a constant annual hazard rate $\lambda = 0.02$ per year (a $2\%$ annualized default intensity). Calculate the borrower's survival probability and cumulative probability of default over:
> 1. A $1$-year horizon ($t = 1$).
> 2. A $5$-year horizon ($t = 5$).

**Solution:**
We apply $S(t) = e^{-\lambda t}$ and $PD(t) = 1 - S(t)$ for each horizon.

For the $1$-year horizon ($t = 1$):
$$
\begin{aligned}
S(1) &= e^{-0.02 \times 1} = e^{-0.02} \approx 0.9802 \\
PD(1) &= 1 - S(1) = 1 - 0.9802 = 0.0198 \approx 1.98\%
\end{aligned}
$$

For the $5$-year horizon ($t = 5$):
$$
\begin{aligned}
S(5) &= e^{-0.02 \times 5} = e^{-0.10} \approx 0.9048 \\
PD(5) &= 1 - S(5) = 1 - 0.9048 = 0.0952 \approx 9.52\%
\end{aligned}
$$

Notice how clearly the non-linearity shows up: even though the annual hazard rate remains fixed at $2\%$, the $5$-year cumulative default probability is $9.52\%$ rather than a naive linear sum of $5 \times 2\% = 10\%$, because surviving each year is a prerequisite to defaulting in the next. $\blacksquare$

### Comparing and Combining Both Approaches

Sophisticated credit desks do not view structural and reduced-form models as rivals; they use them in tandem—structural models for strategic economic insight, and reduced-form models for tactical market-consistent pricing.

| Dimension | Structural Models | Reduced-Form Models |
| :--- | :--- | :--- |
| **Core Question** | *Why* does a firm default? | *When* will a firm default? |
| **Default Mechanism** | Endogenous economic event: asset value $V$ falls below debt $D$ | Exogenous statistical arrival event driven by hazard rate $\lambda$ |
| **Primary Inputs** | Asset value $V_0$, asset volatility $\sigma$ (inferred from equity), debt $D$, maturity $T$, risk-free rate $r$ | Observed market prices: corporate bond spreads, CDS spreads, recovery rate $R$ |
| **Flagship Frameworks** | Merton model, Moody's KMV model | Jarrow–Turnbull model, Duffie–Singleton model |
| **Key Strengths** | Grounded in economic causality; links equity markets to solvency; strong intuition | Easy to calibrate to live market data; fits observed credit spreads tightly |
| **Key Limitations** | Unobservable asset value/volatility; simplified capital structure; sensitive to $\sigma$ | Does not explain the fundamental balance-sheet cause of default |
| **Primary Applications** | Long-term risk management, regulatory capital, stress testing, corporate actions | Pricing, hedging, and trading credit derivatives (e.g., CDS) and corporate bonds |

## Market-Based Measures of Credit Risk

Why can't risk managers simply rely on formal credit ratings from external agencies? Imagine monitoring a major corporate borrower that has held a stable $\text{BBB}$ agency rating for over a year. On paper, everything looks calm. Yet over a two-week stretch, the company's corporate bonds drop $8\%$ in price while its stock plunges $15\%$ and equity volatility spikes—all while the official rating sits unchanged.

Understanding *why* this lag exists starts with how ratings work. Unlike individual retail credit bureau scores (such as CIBIL, which refreshes automatically every $15\text{–}30\text{ days}$ from transaction feeds), corporate credit ratings—for instance, CRISIL's eight-grade Corporate Credit Rating (CCR) scale ($\text{AAA}, \text{AA}, \text{A}, \text{BBB}, \text{BB}, \text{B}, \text{C}, \text{D}$)—have no rigid automated refresh cycle. Agencies evaluate borrower financials, industry dynamics, macroeconomic conditions, management quality, and group structure, often holding discussions with management before publishing a rating. While agencies monitor firms internally and may issue short/special reviews, put ratings on hold, or withdraw ratings after major material events (such as a sudden CEO/CFO exit, tax raid, regulatory action, or fresh debt issuance), formal rating changes are inherently infrequent and costly to produce. Under Basel frameworks, those agency ratings directly drive capital charges—for example, investment-grade ratings ($\text{BBB}$ and above) attract progressively higher risk weights (such as $20\%$ for $\text{AAA}$, $50\%$ for $\text{AA}$, and $100\%$ for $\text{BBB}$), while sub-investment-grade (speculative) ratings below $\text{BBB}$ see default rates and risk weights jump sharply (e.g., $150\%$). Waiting for an agency downgrade to react leaves a bank dangerously exposed to timing gaps.

> [!abstract] Definition: Market-Based Credit Risk Measures
> **Market-based measures of credit risk** are forward-looking creditworthiness signals extracted continuously from traded financial instruments. They act as a live scorecard reflecting the collective, real-time consensus of market participants as new earnings, industry, and macroeconomic information arrives.

### The Three Primary Market Signals

Risk managers track three complementary market channels to capture emerging credit deterioration early:

1. **Corporate Bond Spreads:** The extra yield a corporate bond offers over a risk-free government benchmark of comparable maturity (e.g., if government bonds yield $7\%$ and a corporate bond yields $10\%$, the spread is $3\%$, or $300\text{ bps}$). A widening spread signals that investors perceive higher credit risk and demand greater compensation, though bond spreads are also affected by bond-market liquidity and investor sentiment.
2. **Credit Default Swap (CDS) Spreads:** The annual premium paid to purchase insurance-like protection against a reference entity's default. Because CDS contracts strip out funding and bond-specific quirks, rising CDS spreads isolate purer credit risk and serve as a premier real-time distress barometer.
3. **Equity Market Signals:** Shareholders hold the residual claim at the very bottom of the capital structure and absorb losses first. Consequently, falling share prices combined with rising equity or implied volatility frequently act as the earliest warning—often moving weeks or months ahead of bond spreads and formal agency downgrades—and feed directly into structural credit models.

### Extracting Implied Default Probabilities from Spreads

To turn an observed spread into a concrete risk metric, we use a quick risk-neutral approximation. In an efficient market, the credit spread compensates investors for expected annual loss, which equals the probability of default multiplied by the Loss Given Default ($LGD = 1 - R$, where $R$ is the expected recovery rate). Rearranging that equilibrium yields the market-implied annual default probability (or, equivalently, the implied annual hazard rate $\lambda$).

> [!theorem] Implied Default Probability from Credit Spreads
> Given an observed annual credit spread (expressed as a decimal, where $100\text{ bps} = 0.01$) and an assumed recovery rate $R$, the approximate market-implied annual probability of default (and implied hazard rate $\lambda$) is:
> $$
> \text{Implied } PD \approx \frac{\text{Spread}}{1 - R}
> $$

Intuitively, the wider the spread—or the lower the assumed recovery rate—the higher the market's implied default probability. Let us work through two examples: first a clean benchmark calculation, and then a live case study illustrating the stark gap between market-implied and agency-assigned PDs.

> [!example] Example: Computing Market-Implied PD from a Corporate Bond Spread
> A senior corporate bond trades at a credit spread of $200\text{ basis points}$ ($0.02$) over the risk-free benchmark. Assuming a standard recovery rate of $R = 40\%$ ($0.40$), estimate the bond's annual market-implied probability of default.

**Solution:**
First, compute the Loss Given Default ($1 - R$):
$$
LGD = 1 - R = 1 - 0.40 = 0.60
$$
Next, divide the spread (in decimal form) by the loss severity:
$$
\text{Implied } PD \approx \frac{0.02}{0.60} = 0.0333 \approx 3.33\% \text{ per year}
$$
An implied annual $PD$ of $3.33\%$ gives the analyst an immediate sanity check—signalling that the market prices this bond as considerably riskier than a typical stable $\text{BBB}$ corporate peer. $\blacksquare$

Now let us see how this formula uncovers hidden distress in a real-world monitoring scenario from our live review session.

> [!example] Example: Market vs. Agency Divergence — The Kaveri Steels Case
> Kaveri Steels carries a reaffirmed $\text{BBB-}$ (Stable) credit rating from CRISIL. Historical agency data places the $1$-year default rate for $\text{BBB}$-rated borrowers at $0.17\%$ (and $0.43\%$ in CRISIL's transition study). However, over the past quarter, Kaveri Steels' bond spread doubled from $150\text{ bps}$ to $300\text{ bps}$ ($0.03$) over the risk-free rate, and its share price fell by $35\%$. Assuming senior unsecured lenders expect a $40\%$ recovery rate ($R = 0.40$):
> 1. Compute the implied annual hazard rate $\lambda$.
> 2. Estimate the market-implied $1$-year and $5$-year cumulative default probabilities.
> 3. Compare the market-implied $1$-year $PD$ against the agency's historical $\text{BBB}$ default rate.

**Solution:**
1. **Implied Hazard Rate ($\lambda$):** With $\text{Spread} = 0.03$ and $LGD = 1 - 0.40 = 0.60$:
   $$
   \lambda \approx \frac{0.03}{1 - 0.40} = \frac{0.03}{0.60} = 0.05 \quad (5\% \text{ per year})
   $$
   Intuitively, investors face a $60\%$ loss upon default and demand a $3\%$ annual premium over the risk-free rate, implying a $5\%$ annual default intensity.

2. **Multi-Horizon Implied Default Probabilities:** Using $PD(t) = 1 - e^{-\lambda t}$:
   $$
   \begin{aligned}
   PD(1) &= 1 - e^{-0.05 \times 1} \approx 1 - 0.9512 = 0.0488 \approx 4.88\% \\
   PD(5) &= 1 - e^{-0.05 \times 5} = 1 - e^{-0.25} \approx 1 - 0.7788 = 0.2212 \approx 22.1\%
   \end{aligned}
   $$

3. **Comparison with Agency Ratings:** The market-implied $1$-year default probability of $4.88\%$ is roughly $28\times$ the $0.17\%$ benchmark historical $\text{BBB}$ default rate (and roughly $11\text{–}12\times$ CRISIL's $0.43\%$ empirical $\text{BBB}$ rate). Despite the agency reaffirming a "Stable" outlook, both bond and equity markets are signalling acute perceived credit deterioration. $\blacksquare$

### Why Market-Implied PDs Systematically Exceed Historical PDs

Seeing Kaveri Steels' market-implied $PD$ sit $11\times$ to $28\times$ above its agency rating rate raises a crucial question: is the rating agency completely blind, or are market prices measuring something *beyond* pure historical default frequency?

> [!note] Risk-Neutral vs. Physical Default Probabilities
> Market-implied default probabilities extracted from bond or CDS spreads are **risk-neutral** measures, which systematically overstate **physical (historical)** default probabilities. Why? Because the simple approximation $\text{Implied } PD \approx \text{Spread}/(1 - R)$ assumes the entire spread compensates only for expected default loss. In reality, real-world investors demand extra spread compensation for:
> - **Risk aversion and systematic risk:** extra premium for bearing correlated economic or sector-wide downturn risk.
> - **Liquidity risk:** the cost of exiting a bond under pressure when everyone wants to sell simultaneously and buyers demand deep fire-sale discounts.
> - **Volatility and fear of sudden losses:** short-term market sentiment and sudden downside shocks.

### Multi-Signal Triangulation and Practical Limitations

Because market prices contain non-credit noise (such as liquidity squeezes and short-term sentiment overreactions), professional risk managers never act on a single market indicator in isolation. Instead, they run a **multi-signal dashboard** looking for *convergence* across asset classes:

- **Converging Distress (High-Confidence Warning):** If a borrower's bond spread widens by $70\text{ bps}$, its CDS spread rises in lockstep, its equity drops $12\%$, and stock volatility spikes simultaneously, all three markets confirm genuine credit stress. The risk manager escalates the borrower to a **watchlist**, initiates a deep fundamental balance-sheet review, and begins contingency planning.
- **Diverging Signals (Likely Technical Noise):** If only the corporate bond spread widens while CDS spreads and equity prices remain calm, the move is likely driven by temporary bond-market illiquidity or technical selling rather than fundamental deterioration.

Think of market-based measures as a **real-time smoke detector**, while fundamental credit analysis and internal ratings confirm whether there is an actual fire. Finally, bear in mind one unavoidable boundary: market-based measures require traded securities, so they cannot be applied directly to private, unlisted, or small borrowers without publicly traded bonds, CDS, or equity.

> [!summary] Key Takeaways — Approaches & Market-Based Measures
> - Structural models tie default to balance-sheet solvency ($V < D$); reduced-form models treat default as a random arrival driven by hazard rate $\lambda$, where $S(t) = e^{-\lambda t}$ and cumulative $PD(t) = 1 - e^{-\lambda t}$ accumulates non-linearly.
> - Bond spreads, CDS spreads, and equity signals update continuously and lead lagging agency ratings, offering vital early warning.
> - $\text{Implied } PD \approx \text{Spread}/(1 - R)$ translates pricing into a quick risk-neutral default check, though it embeds liquidity and risk premiums and must be triangulated alongside fundamental analysis.

---

# 5.2 Credit Migration Models

Suppose you are a senior credit officer approving a $\$1\text{ million}$, three-year corporate loan to an $\text{A}$-rated borrower whose one-year default probability is $2\%$. How do you estimate the probability that this borrower defaults before the three-year loan matures? If you naively assume a flat $2\%$ risk per year and multiply $2\% \times 3 = 6\%$, you overlook the defining reality of corporate credit: **credit quality is dynamic, not static**.

Over three years, an $\text{A}$-rated borrower might enjoy a breakout year and upgrade to $\text{AA}$, or it might suffer a supply-chain shock and slide down to $\text{B}$, dramatically raising its chance of defaulting in subsequent years. Borrowers rarely leap directly from high investment grade straight into default; instead, they travel through intermediate rating categories. Credit migration models capture every one of those pathways systematically.

## Rating Transition Matrices

To track how credit quality evolves across an entire cohort of borrowers, rating agencies (such as CRISIL, S&P, or Moody's) and banks compile historical rating changes into a compact probabilistic table.

> [!abstract] Definition: Credit Migration and Rating Transition Matrix
> **Credit migration** is the movement of a borrower's credit quality from one rating grade to another over time. A **rating transition matrix** $P$ is a square table whose $(i, j)$-th entry, $p_{ij}$, gives the conditional probability that a borrower starting a period (typically one year) in rating $i$ (row) ends the period in rating $j$ (column).

Building one in practice is straightforward: if a bank tracks $10{,}000$ corporate loans across eight rating classes ($\text{AAA}$ through $\text{D}$), cross-tabulating Year 1 ratings against Year 2 ratings (for example, via a pivot table) and dividing each row's counts by the starting cohort size yields the empirical one-year transition probabilities.

### Anatomy and Structural Properties of a Transition Matrix

When you inspect an empirical rating transition matrix (ordered from highest credit quality at the top-left to default $\text{D}$ at the bottom-right), four core structural properties stand out:

1. **Row-Stochastic Property:** Because rating categories (including default) are mutually exclusive and exhaustive, every borrower must end the year in exactly one state. Therefore, every row must sum to $1$:
   $$
   \sum_{j} p_{ij} = 1 \quad \text{for every starting rating } i
   $$
2. **Diagonal Dominance (Rating Stability):** The largest probabilities sit along the main diagonal ($p_{ii}$), showing the likelihood of remaining in the same rating grade over one year. High diagonal entries confirm that credit quality is "sticky"—for instance, in CRISIL's empirical transition study, $\text{AA}$-rated borrowers stay $\text{AA}$ roughly $96.5\%$ of the time (with $2.28\%$ upgrading to $\text{AAA}$ and only $0.02\%$ defaulting), and only $0.97\%$ of $\text{AAA}$ borrowers slip to $\text{AA}$. However, this stickiness fades markedly as you move down the credit spectrum, especially below investment grade ($\text{BBB}$), where lower-rated borrowers exhibit much greater movement and sharper default spikes.
3. **Off-Diagonal Entries and Downside Asymmetry:** Off-diagonal entries capture **upgrades** (moving to a higher rating category) and **downgrades** (moving to a lower rating category), while the rightmost column reports direct one-year probabilities of default. Empirically, rating migration exhibits a crucial **structural asymmetry**: downgrades are typically more frequent and larger in magnitude than upgrades, especially among lower-rated tiers—making accurate migration tracking essential for downside risk management.
4. **Default as an Absorbing State:** The final row corresponds to Default ($\text{D}$) and takes the form $[0, 0, \dots, 0, 1]$, meaning $p_{DD} = 1$ and $p_{Dj} = 0$ for all $j \neq D$. Once a borrower enters default, it stays in default within the model's horizon. Although some defaulted companies eventually restructure and re-emerge in real life, treating $\text{D}$ as an absorbing state is a standard conservative assumption that cleanly simplifies multi-year default calculations.

### Extending to Multi-Year Horizons via Matrix Multiplication

How do we move from a one-year transition matrix $P$ to a two-year, five-year, or thirty-year horizon without drawing a sprawling probability tree? Suppose we want the probability that a borrower starting in state $i$ ends up in state $j$ after two years. Over Year 1, the borrower can pass through *any* intermediate rating state $k$ (with probability $p_{ik}$), and during Year 2 transition from $k$ to $j$ (with probability $p_{kj}$). Summing across all mutually exclusive intermediate paths gives:
$$
p_{ij}^{(2)} = \sum_{k} p_{ik} p_{kj}
$$
That sum of products is literally the mathematical definition of **matrix multiplication**! Thus, multiplying $P$ by itself automates path enumeration across every rating pair simultaneously.

> [!theorem] Multi-Year Transition Probabilities (Homogeneous Markov Chain)
> Under a homogeneous Markov chain, the $n$-year rating transition matrix $P^{(n)}$ is obtained by multiplying the one-year transition matrix $P$ by itself $n$ times:
> $$
> P^{(2)} = P \times P = P^2, \qquad P^{(n)} = \underbrace{P \times P \times \dots \times P}_{n \text{ times}} = P^n
> $$

Raising $P$ to the $n$-th power is remarkably scalable—whether you are pricing a $5$-year corporate bond or a $30$-year mortgage portfolio. Yet before trusting $P^n$ blindly, remember the two strong assumptions hidden beneath that clean algebra.

> [!warning] Homogeneous Markov Chain Assumptions and Real-World Breakdowns
> Computing $P^{(n)} = P^n$ assumes credit migration follows a **homogeneous Markov chain**, which requires:
> 1. **Stationarity (Time-Homogeneity):** The one-year transition matrix $P$ stays constant year after year regardless of economic conditions. In reality, transition probabilities shift dramatically across booms and recessions.
> 2. **Memorylessness (Markov Property):** Next year's migration probabilities depend *only* on today's rating, not on how the borrower got there. Empirically, this can fail because recent downgrades often exhibit **rating momentum**—a firm newly downgraded to $\text{B}$ is frequently riskier than a firm that has sat stably at $\text{B}$ for years.

Let us apply both path enumeration and matrix multiplication to calculate a two-year default probability, and then scale the matrix up to project a full loan book.

> [!example] Example: Two-Year Cumulative Default Probability via a Transition Matrix
> Consider a simplified credit system with three states: Rating $\text{A}$, Rating $\text{B}$, and Default ($\text{D}$). The historical one-year transition matrix $P$ is:
>
> | From \ To | $\text{A}$ | $\text{B}$ | $\text{D}$ |
> | :--- | :---: | :---: | :---: |
> | **$\text{A}$** | $0.90$ | $0.08$ | $0.02$ |
> | **$\text{B}$** | $0.05$ | $0.85$ | $0.10$ |
> | **$\text{D}$** | $0.00$ | $0.00$ | $1.00$ |
>
> Calculate the two-year cumulative probability that a borrower currently rated $\text{A}$ ends up in Default ($\text{D}$), i.e., $P^2(\text{A} \to \text{D})$.

**Solution:**
We trace every mutually exclusive two-step pathway starting at $\text{A}$ (Year 0) and ending at $\text{D}$ (Year 2), which matches taking the dot product of Row $\text{A}$ and Column $\text{D}$ in $P^2 = P \times P$:

1. **Path 1 ($\text{A} \to \text{A} \to \text{D}$):** Stay at $\text{A}$ in Year 1, then default in Year 2:
   $$
   0.90 \times 0.02 = 0.018
   $$
2. **Path 2 ($\text{A} \to \text{B} \to \text{D}$):** Downgrade to $\text{B}$ in Year 1, then face $\text{B}$'s higher $10\%$ default rate in Year 2:
   $$
   0.08 \times 0.10 = 0.008
   $$
3. **Path 3 ($\text{A} \to \text{D} \to \text{D}$):** Default directly in Year 1 and remain absorbed in $\text{D}$ in Year 2:
   $$
   0.02 \times 1.00 = 0.020
   $$

Summing the three mutually exclusive paths gives:
$$
\begin{aligned}
P^2(\text{A} \to \text{D}) &= (0.90 \times 0.02) + (0.08 \times 0.10) + (0.02 \times 1.00) \\
&= 0.018 + 0.008 + 0.020 = 0.046 = 4.6\%
\end{aligned}
$$
Thus, an $\text{A}$-rated borrower's two-year cumulative default probability is $4.6\%$—more than double its $2\%$ one-year rate, precisely because the intermediate downgrade path ($\text{A} \to \text{B} \to \text{D}$) contributes an extra $0.8\%$ of default risk on top of the direct and steady-state paths. $\blacksquare$

> [!example] Example: One-Year Portfolio Distribution Projection
> Using the same one-year transition matrix $P$ from the previous example, suppose a commercial bank currently holds $1{,}000$ borrowers rated $\text{A}$, $500$ borrowers rated $\text{B}$ ($1{,}500$ performing borrowers in total), and $100$ borrowers already in Default ($\text{D}$). Project the number of borrowers in each state after one year and compute the aggregate one-year default rate of the performing portfolio.

**Solution:**
Multiplying the initial portfolio count vector $[1{,}000, \, 500, \, 100]$ by $P$ tracks every outgoing flow:

- **From Rating $\text{A}$ ($1{,}000$ borrowers):** $900$ stay in $\text{A}$ ($0.90$), $80$ downgrade to $\text{B}$ ($0.08$), and $20$ default ($0.02$).
- **From Rating $\text{B}$ ($500$ borrowers):** $25$ upgrade to $\text{A}$ ($0.05$), $425$ stay in $\text{B}$ ($0.85$), and $50$ default ($0.10$).
- **From Default $\text{D}$ ($100$ borrowers):** all $100$ remain absorbed in $\text{D}$ ($1.00$).

Aggregating the incoming flows into each ending state at the end of Year 1:
$$
\begin{aligned}
\text{Ending } \text{A} &= 900 + 25 = 925 \\
\text{Ending } \text{B} &= 80 + 425 = 505 \\
\text{Ending } \text{D} &= 20 + 50 + 100 = 170
\end{aligned}
$$
Out of the $1{,}500$ initially performing borrowers, $20 + 50 = 70$ newly default during the year, giving an aggregate performing-portfolio default rate of:
$$
\frac{70}{1{,}500} \approx 0.0467 \approx 4.7\%
$$
This exact projection machinery powers Basel regulatory capital buffers (against unexpected losses) and IFRS 9 lifetime expected credit loss provisioning. $\blacksquare$

## Migration Probabilities and Portfolio Implications

A single borrower sliding one notch down the rating scale rarely threatens a healthy bank. What keeps Chief Risk Officers awake at night is **portfolio-level migration**—when downgrades accumulate across rating buckets or strike an entire industry simultaneously. Imagine managing $1{,}000$ investment-grade borrowers where just $10\%$ downgrade to speculative grade over the next year. Even if *not a single borrower has defaulted yet*, the portfolio's risk profile has fundamentally deteriorated.

### Why Portfolio Migration Matters Immediately

Credit migration shapes three vital pillars of institutional risk management right away—before any default materializes:

1. **Regulatory Capital (Basel Frameworks):** Under Basel risk-weighted asset rules, downgrades immediately push exposures into higher risk-weight buckets, forcing the bank to hold more regulatory capital (while upgrades free up capital). Forecasting migration trends is therefore central to capital planning.
2. **Accounting Provisions (IFRS 9 / ECL):** Under expected credit loss frameworks, a borrower downgrade raises its probability-weighted lifetime loss and requires the bank to book higher loan-loss provisions immediately.
3. **Commercial Loan Pricing:** Credit spreads on new loans and bonds must compensate not only for current default risk, but also for forward-looking downgrade probability—instruments more prone to downward migration require wider spreads to remain profitable.

### Quantifying Portfolio Expected Loss

To measure the exact financial impact of migration across a multi-bucket portfolio, we aggregate expected loss across every rating bucket $i$.

> [!theorem] Portfolio Expected Loss
> For a credit portfolio partitioned into rating buckets $i = 1, 2, \dots, m$, total Portfolio Expected Loss is the sum of each bucket's Exposure at Default ($EAD_i$), Probability of Default ($PD_i$), and Loss Given Default ($LGD_i$):
> $$
> EL_{\text{portfolio}} = \sum_{i} EAD_i \times PD_i \times LGD_i
> $$

Why does migration directly move this number? Because a downgrade shifts exposure out of a low-$PD$ bucket into a higher-$PD$ bucket, immediately raising its expected loss contribution.

> [!example] Example: Portfolio Expected Loss and the Cost of Credit Migration
> A loan portfolio is divided into three rating buckets—$\text{A}$, $\text{B}$, and $\text{C}$—each with an assumed Loss Given Default of $LGD = 45\%$ ($0.45$):
>
> | Bucket | Exposure ($EAD$) | One-Year $PD$ | $LGD$ |
> | :--- | :---: | :---: | :---: |
> | **$\text{A}$** | $500$ | $1\%$ | $45\%$ |
> | **$\text{B}$** | $300$ | $3\%$ | $45\%$ |
> | **$\text{C}$** | $200$ | $8\%$ | $45\%$ |
>
> 1. Compute the baseline Portfolio Expected Loss (in currency units).
> 2. Calculate the new Portfolio Expected Loss if $50$ units of exposure downgrade from Bucket $\text{A}$ to Bucket $\text{B}$.
> 3. What would Bucket $\text{A}$'s expected loss contribution become if the *entire* $500$ units of Bucket $\text{A}$ migrated to Bucket $\text{B}$'s $PD$?

**Solution:**
1. **Baseline Portfolio Expected Loss:**
   $$
   \begin{aligned}
   EL_A &= 500 \times 0.01 \times 0.45 = 2.25 \\
   EL_B &= 300 \times 0.03 \times 0.45 = 4.05 \\
   EL_C &= 200 \times 0.08 \times 0.45 = 7.20 \\
   EL_{\text{portfolio}} &= 2.25 + 4.05 + 7.20 = 13.50
   \end{aligned}
   $$

2. **Impact of $50$ Units Migrating from $\text{A}$ to $\text{B}$:**
   Bucket $\text{A}$ drops to $EAD_A = 450$ while Bucket $\text{B}$ rises to $EAD_B = 350$. For those $50$ migrated units, expected loss triples from $50 \times 0.01 \times 0.45 = 0.225$ to $50 \times 0.03 \times 0.45 = 0.675$, an increase of $+0.45$:
   $$
   \begin{aligned}
   EL'_A &= 450 \times 0.01 \times 0.45 = 2.025 \\
   EL'_B &= 350 \times 0.03 \times 0.45 = 4.725 \\
   EL'_C &= 200 \times 0.08 \times 0.45 = 7.200 \\
   EL'_{\text{portfolio}} &= 2.025 + 4.725 + 7.200 = 13.95
   \end{aligned}
   $$
   The $+0.45$ jump is the direct, quantifiable cost of migration—requiring higher provisions even though zero defaults have occurred.

3. **Full Bucket $\text{A}$ Downgrade to Bucket $\text{B}$'s $PD$ ($3\%$):**
   Bucket $\text{A}$'s expected loss contribution triples from $2.25$ to:
   $$
   EL''_A = 500 \times 0.03 \times 0.45 = 6.75
   $$
   raising total portfolio expected loss to $6.75 + 4.05 + 7.20 = 18.00$. $\blacksquare$

### Expected Rating Drift Over Multiple Periods

Applying a transition matrix repeatedly to a portfolio's starting exposure distribution reveals **expected rating drift**—the compounding erosion of average credit quality over multi-year horizons. For instance, starting from our baseline book ($500$ in $\text{A}$, $300$ in $\text{B}$, $200$ in $\text{C}$, and $0$ in $\text{D}$), if Bucket $\text{A}$ retains $80\%$ of its exposure while receiving $15\%$ upgrades from Bucket $\text{B}$, then after Year 1 Bucket $\text{A}$ shrinks to $0.80(500) + 0.15(300) = 445$ units (with $280$ in $\text{B}$, $175$ in $\text{C}$, and $60$ migrating into default $\text{D}$). Applying the matrix a second time shrinks Bucket $\text{A}$ further to $0.80(445) + 0.15(280) = 398$ units (with $275.5$ in $\text{B}$, $174$ in $\text{C}$, and cumulative defaults climbing to $112.5$ units). Small annual downward migrations compound relentlessly, underscoring why static single-period models underestimate long-run loss build-up and why banks must adjust reserves ahead of realized defaults.

### Concentration Risk, Correlated Migration, and Stress Testing

So far, our matrix multiplications implicitly assumed borrowers migrate independently. In practice, macroeconomic downturns or sector-specific shocks (such as a slump hitting all logistics borrowers simultaneously) trigger **correlated migration**—a cascading wave of simultaneous downgrades across many exposures. Portfolios heavily concentrated in a few sectors or lower rating grades are acutely vulnerable to correlated migration, which is why **diversification** across sectors and geographies is a first line of defense.

To prepare for systemic downturns where historical rating stability breaks down, risk teams perform **stress testing using stressed transition matrices**. In a stress scenario, analysts deliberately increase downgrade and default probabilities (for example, doubling normal downgrade rates) while reducing upgrade probabilities, then project the portfolio forward to see how rapidly capital buffers would deplete.

Because historical average matrices may not reflect current or future regimes—especially during crises—migration models cannot be "set and forgotten." They require **periodic recalibration** with recent data and integration into a four-step dynamic risk decision loop: (1) assess current portfolio composition and baseline expected loss, (2) forecast forward rating distributions, (3) apply stressed transition matrices to expose concentration vulnerabilities, and (4) proactively adjust loan pricing, provisions, and capital buffers.

> [!summary] Key Takeaways — Credit Migration Models
> - Rating transition matrices exhibit row-stochasticity ($\sum_j p_{ij} = 1$), diagonal dominance (rating stability that fades below $\text{BBB}$), downside asymmetry, and an absorbing default state ($p_{DD} = 1$).
> - Multi-year transition matrices ($P^n$) automate path enumeration under homogeneous Markov chain assumptions (stationarity and memorylessness).
> - Portfolio Expected Loss ($EL = \sum_i EAD_i \times PD_i \times LGD_i$) rises immediately upon downgrades—before any default occurs—driving Basel capital, IFRS 9 provisions, and loan pricing; stressed matrices and diversification guard against correlated sector migration.

---

# 5.3 Option Pricing and Credit Derivatives

Having seen how reduced-form hazard rates and transition matrices capture market pricing and rating dynamics, we now dive into the mathematical heart of structural credit modelling—**Robert Merton's option-theoretic framework**—and then examine **Credit Default Swaps (CDS)**, the premier derivative tool for isolating, pricing, and transferring credit risk.

## The Merton Structural Model: Firm Value as an Option

Historically, lenders leaned on backward-looking accounting ratios (leverage, liquidity, or the Altman Z-score) that update only quarterly—often revealing severe distress only when a firm is already on the brink of collapse. In 1973, Fischer Black and Myron Scholes published their landmark option pricing formula; just one year later, in 1974, **Robert Merton** realized that the exact same mathematical engine could revolutionize credit risk by turning live equity market signals into a dynamic, forward-looking default probability.

### Equity as a Call Option and Debt as a Short Put

Let us build the economic intuition from the ground up. Consider a firm financed by equity and a single zero-coupon debt issue with face value $D$ maturing at time $T$. At maturity, the firm's asset value $V_T$ is uncertain because its projects fluctuate in value.

What do **shareholders** receive at time $T$? Debt is a fixed legal claim, whereas equity is the residual claim:

- **Solvency ($V_T > D$):** Creditors are paid their fixed face value $D$, and shareholders keep the entire remaining surplus, $V_T - D$.
- **Default ($V_T \le D$):** Assets are insufficient to cover debt. Protected by **limited liability**, shareholders cannot be forced to pay out of pocket; they simply walk away, leaving the remaining assets to creditors and receiving $0$.

Putting both cases together, the equity payoff at maturity is:
$$
E_T = \max(V_T - D, \, 0)
$$
Compare that to a standard European call option with underlying asset $S_T$ and strike price $K$, whose payoff is $\max(S_T - K, \, 0)$. Structurally, they are identical!

> [!abstract] Definition: Merton Option-Theoretic View of the Firm
> In the **Merton model**:
> - **Equity holders** effectively hold a **long European call option** on the firm's assets $V$, with a strike price equal to the face value of debt $D$ and expiration equal to debt maturity $T$.
> - **Debt holders (bondholders)** effectively hold risk-free debt of face value $D$ combined with a **short European put option** on the firm's assets at strike $D$, receiving $\min(V_T, D) = D - \max(D - V_T, 0)$.

Pause and appreciate why the bondholders' perspective matters so much: because creditors have effectively *sold* shareholders the right to walk away (a put option on firm assets), creditors bear the downside tail if $V_T$ drops below $D$. The credit spread bondholders demand over the risk-free rate is economically the premium for that short put position!

### Model Inputs, Distance to Default, and Implied PD

To compute default probability under the Merton framework, we require five inputs:
1. $V_0$: current market value of the firm's assets.
2. $\sigma$: annual volatility of the firm's asset value.
3. $D$: face value of the firm's debt (the default point / strike price).
4. $T$: time to debt maturity (in years).
5. $r$: risk-free interest rate.

Assuming asset values follow a log-normal distribution as in Black–Scholes, we compute the familiar $d_1$ and $d_2$ quantities directly from these five inputs.

> [!theorem] Merton Model Formulas for Distance to Default and Probability of Default
> Given asset value $V_0$, debt face value $D$, asset volatility $\sigma$, risk-free rate $r$, and horizon $T$:
> $$
> d_1 = \frac{\ln(V_0 / D) + \left(r + \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}}
> $$
> $$
> d_2 = d_1 - \sigma\sqrt{T} = \frac{\ln(V_0 / D) + \left(r - \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}}
> $$
> $$
> PD = N(-d_2) = 1 - N(d_2)
> $$
> where $N(\cdot)$ is the cumulative standard normal distribution function.

In this setup, $d_1$ adjusts the log asset-to-debt cushion $\ln(V_0 / D)$ for expected asset drift, while $d_2$ subtracts the volatility accumulated over the horizon ($\sigma\sqrt{T}$) to isolate the firm's standardized safety margin. That quantity, $d_2$, has a vivid physical meaning: it is the **Distance to Default ($DD$)**—measuring exactly how many standard deviations the firm's expected asset value lies above the debt threshold $D$. A larger $d_2$ means a wider safety buffer and a smaller $PD$; as $d_2$ shrinks toward zero, the firm approaches the default barrier and $N(-d_2)$ climbs rapidly.

In practical commercial implementations (such as Moody's KMV) and option-based market monitoring, because $V_0$ and $\sigma$ cannot be read directly from a ticker screen, analysts leverage observable market equity values and equity/option implied volatilities—inverting the Black–Scholes call equations to infer asset value and asset volatility, and from there deriving $d_2$ and $PD$.

Let us walk through the canonical Merton calculation step by step.

> [!example] Example: Computing Distance to Default and PD in the Merton Model
> A firm has current asset value $V_0 = 100$ (e.g., $\$100\text{ million}$), debt face value $D = 80$ ($\$80\text{ million}$) maturing in $T = 1\text{ year}$, annual asset volatility $\sigma = 25\%$ ($0.25$), and a risk-free interest rate of $r = 5\%$ ($0.05$). Calculate $d_1$, the Distance to Default $d_2$, and the one-year implied probability of default $PD$.

**Solution:**
We evaluate $d_1$, $d_2$, and $N(-d_2)$ step by step:

1. **Log asset-to-debt ratio:**
   $$
   \ln\!\left(\frac{V_0}{D}\right) = \ln\!\left(\frac{100}{80}\right) = \ln(1.25) \approx 0.2231
   $$
2. **Drift term:**
   $$
   \left(r + \frac{1}{2}\sigma^2\right)T = \left(0.05 + 0.5 \times 0.25^2\right) \times 1 = 0.05 + 0.03125 = 0.08125
   $$
3. **Compute $d_1$:**
   $$
   d_1 = \frac{0.2231 + 0.08125}{0.25\sqrt{1}} = \frac{0.30435}{0.25} \approx 1.2174
   $$
4. **Compute Distance to Default ($d_2$):**
   $$
   d_2 = d_1 - \sigma\sqrt{T} = 1.2174 - 0.25 = 0.9674
   $$
5. **Convert to Probability of Default ($PD$):** Looking up the cumulative standard normal value $N(0.9674) \approx 0.8340$:
   $$
   PD = N(-d_2) = 1 - N(d_2) = 1 - 0.8340 = 0.1660 \approx 16.6\%
   $$

Even though the firm's assets currently sit $25\%$ above its debt ($100$ vs. $80$), a $25\%$ annual asset volatility is wide enough to generate a substantial $16.6\%$ one-year default probability. $\blacksquare$

### Sensitivity and Stress Testing in the Merton Model

One of the Merton model's greatest practical strengths is showing *how* shifts in market volatility, leverage, or asset values compress solvency. Let us stress-test the baseline firm above—and connect it to our live review sensitivity matrix.

> [!example] Example: Stress Testing Volatility and Leverage in the Merton Framework
> Starting from the baseline firm in the previous example ($V_0 = 100$, $D = 80$, $\sigma = 25\%$, $r = 5\%$, $T = 1$, where $d_2 \approx 0.9674$ and $PD \approx 16.6\%$):
> 1. **Volatility Shock:** Suppose competitive pressures double annual asset volatility from $\sigma = 25\%$ to $\sigma = 50\%$, holding all other parameters constant. Recompute $d_2$ and $PD$.
> 2. **Leverage Shock:** Returning to $\sigma = 25\%$, suppose the firm increases its debt from $D = 80$ to $D = 90$ (for example, to fund a share buyback), holding $V_0 = 100$ constant. Recompute $d_2$ and $PD$.

**Solution:**
1. **Volatility Shock ($\sigma = 0.50$, $V_0 = 100$, $D = 80$, $r = 0.05$, $T = 1$):**
   $$
   \begin{aligned}
   d_1 &= \frac{\ln(100/80) + (0.05 + 0.5 \times 0.50^2)(1)}{0.50\sqrt{1}} = \frac{0.2231 + 0.1750}{0.50} = 0.7962 \\
   d_2 &= 0.7962 - 0.50 = 0.2962 \\
   PD &= N(-0.2962) \approx 38.4\%
   \end{aligned}
   $$
   Doubling asset volatility dramatically widens the distribution of possible terminal asset values, collapsing the Distance to Default from $0.97$ to $0.30$ standard deviations and more than doubling default risk.

2. **Leverage Shock ($D = 90$, $V_0 = 100$, $\sigma = 0.25$, $r = 0.05$, $T = 1$):**
   $$
   \begin{aligned}
   \ln(100/90) &\approx 0.1054 \\
   d_1 &= \frac{0.1054 + (0.05 + 0.03125)}{0.25} = \frac{0.18665}{0.25} = 0.7466 \\
   d_2 &= 0.7466 - 0.25 = 0.4966 \\
   PD &= N(-0.4966) \approx 31.0\%
   \end{aligned}
   $$
   Raising debt from $80$ to $90$ cuts the equity cushion in half, shrinking $d_2$ nearly in half and pushing $PD$ past $30\%$.

The exact same directional pattern appears when asset value itself drops: in our live review sensitivity grid for Kaveri Steels (comparing $V_0 = 100$ vs. $90$ and $\sigma = 25\%$ vs. $35\%$, starting from a baseline $DD = 1.5$ with $PD = N(-1.5) \approx 6.7\%$), either rising volatility or falling asset value reduces Distance to Default and increases $PD$, while a simultaneous fall in $V_0$ and spike in $\sigma$ causes solvency to deteriorate sharply. $\blacksquare$

### Strengths and Limitations of the Merton Approach

The Merton model gives risk managers a transparent economic explanation of default, links live equity prices directly to credit risk, and serves as the foundation for commercial credit platforms used by banks, rating agencies, and regulators. At the same time, practitioners must respect its simplifying boundaries: it assumes a clean capital structure with a single zero-coupon debt maturity (ignoring multi-maturity debt, coupons, and early-default triggers prior to $T$), and it requires estimating unobservable asset values $V_0$ and asset volatilities $\sigma$. Real firms frequently deviate from these assumptions, so Merton PDs work best as dynamic market-implied risk indicators alongside fundamental analysis.

## Basics of Credit Derivatives: Credit Default Swaps (CDS)

Imagine you manage a $\$10\text{ million}$ exposure to corporate bonds (or a commercial loan to a long-standing corporate client like Vanguard Logistics). The position earns attractive coupons, and selling the loan would damage valuable client relationships—yet the borrower's debt is piling up, cash reserves are shrinking, and carrying the unhedged default risk threatens your capital adequacy ratio. Historically, credit risk was fused to bond ownership: you could not keep the coupon stream without bearing the default risk.

Think of buying a house: you face fire risk, but you do not sell the house to eliminate that hazard—you buy a separate fire insurance policy that transfers the risk to a third party for a fee while you retain ownership. **Credit derivatives** bring that exact separation to finance.

> [!abstract] Definition: Credit Derivative and Credit Default Swap (CDS)
> A **credit derivative** is a financial contract whose value depends on the credit risk of an underlying borrower, allowing credit risk to be isolated, priced, and transferred without selling the underlying asset.
>
> A **Credit Default Swap (CDS)** is the most widely used credit derivative: a bilateral contract between a **protection buyer** and a **protection seller** that functions like synthetic protection against the default of a specified **reference entity** (a bond, loan, or corporate/sovereign issuer).

Notice the three roles carefully: the *protection buyer* wants to hedge credit exposure (or speculate on deterioration); the *protection seller* underwrites the risk in exchange for a fee; and the **reference entity** is merely the borrower whose creditworthiness is referenced—it is *not* a party to the CDS, does not sign it, and receives no funding from it.

### Contract Mechanics, Cash Flows, and Credit Events

How do cash flows move over the life of a CDS?

- **No Credit Event Occurs:** Cash flows are unidirectional and predictable. The protection buyer pays a regular periodic premium—the **CDS spread**, quoted in basis points per year of the contract's **notional amount** (typically paid quarterly or semi-annually). If the reference entity survives to maturity without a credit event, the contract simply expires; the seller keeps all collected premiums as profit and no further obligations exist.
- **A Credit Event Occurs:** Regular premium payments cease immediately. The protection seller makes a one-time contingent payout to compensate the buyer for the loss on the reference debt, and the contract terminates:
  $$
  \text{CDS Payout} = (1 - R) \times \text{Notional}
  $$
  where $R$ is the recovery rate on the defaulted debt.

What legally triggers this payout? To prevent disputes, **credit events** are strictly defined by standardized market documentation established by the **International Swaps and Derivatives Association (ISDA)**. The three most common ISDA credit events are:

1. **Bankruptcy:** The reference entity enters legal insolvency proceedings.
2. **Failure to Pay:** The entity misses a scheduled interest or principal payment on its debt after any applicable grace period.
3. **Restructuring:** Debt terms are altered to the detriment of creditors (such as reducing principal or extending maturity) due to financial distress.

### Pricing the Approximate CDS Spread

In an efficient market, if we ignore time-value-of-money discounting and complex survival curves, the annual premium paid by the protection buyer must equal the expected annual default loss borne by the protection seller. This produces an intuitive pricing formula that directly mirrors our bond-spread relationship from Section 5.1.

> [!theorem] Approximate CDS Spread Formula
> Neglecting discounting, the fair annual CDS spread $s$ (as a decimal) is approximately the product of Loss Given Default ($1 - R$) and the annual hazard rate (default intensity) $\lambda$:
> $$
> s \approx (1 - R) \times \lambda
> $$

Let us translate this formula into real dollar cash flows on a $\$10\text{ million}$ portfolio.

> [!example] Example: Pricing a CDS Spread and Computing Contract Cash Flows
> A portfolio manager wants to hedge a $\$10\text{ million}$ corporate bond exposure using a Credit Default Swap with quarterly premium payments. Suppose the reference entity has an annual hazard rate $\lambda = 3\%$ ($0.03$) and an expected recovery rate $R = 40\%$ ($0.40$).
> 1. Calculate the approximate annual CDS spread (in decimal form and basis points).
> 2. Calculate the annual and quarterly premium payments made by the protection buyer.
> 3. Calculate the protection seller's contingent payout if a credit event occurs.

**Solution:**
1. **Approximate Annual CDS Spread:**
   $$
   \begin{aligned}
   LGD &= 1 - R = 1 - 0.40 = 0.60 \\
   s &\approx (1 - R) \times \lambda = 0.60 \times 0.03 = 0.018 = 1.80\% = 180\text{ bps per year}
   \end{aligned}
   $$
2. **Periodic Premium Payments:** On a $\$10\text{ million}$ notional:
   $$
   \begin{aligned}
   \text{Annual Premium} &= 0.018 \times \$10{,}000{,}000 = \$180{,}000\text{ per year} \\
   \text{Quarterly Premium} &= \frac{\$180{,}000}{4} = \$45{,}000\text{ every three months}
   \end{aligned}
   $$
3. **Contingent Default Payout:** If a credit event occurs with $40\%$ recovery, the loss severity is $60\%$:
   $$
   \text{CDS Payout} = (1 - 0.40) \times \$10{,}000{,}000 = \$6{,}000{,}000
   $$
   The protection seller pays $\$6\text{ million}$ and the CDS terminates, offsetting the manager's principal loss on the bond. Analysts also use this exact fair-value check in reverse when evaluating market quotes—for instance, comparing a market-maker's quote (such as $220\text{ bps}$) against their internal model spread to judge whether protection is richly or fairly priced. $\blacksquare$

### CDS–Bond Basis, Speculation, and Systemic Risks

Because a corporate bond spread and a CDS spread for the same issuer price the exact same underlying credit risk, they should be roughly equal in theory (e.g., both around $200\text{ bps}$). Any persistent gap between them is called the **CDS–bond basis**, which arbitrageurs trade to pull prices back into alignment.

While the fire-insurance analogy helps explain the intuition of a CDS, never mistake a CDS for legally regulated insurance.

> [!warning] Why a CDS Is Not Traditional Insurance
> Two fundamental legal and structural distinctions separate CDS contracts from traditional insurance:
> 1. **No Insurable Interest Required:** Traditional property insurance requires you to own the house. With a CDS, you do *not* need to own the underlying bond. Purchasing credit protection without holding the reference debt is known as a **naked CDS**, which enables pure speculation.
> 2. **Absence of Insurance Reserve Regulations:** Unlike heavily regulated insurers that must hold strict statutory reserves to guarantee claims, bilateral CDS sellers historically faced no equivalent insurance reserve rules—greatly magnifying **counterparty risk**.

Because of this flexibility, CDS contracts serve three main roles in modern markets: **hedging** existing loan or bond portfolios without disturbing client relationships, **speculating** on credit deterioration (e.g., buying a naked CDS at $100\text{ bps}$ and unwinding/selling protection at $300\text{ bps}$ once credit quality worsens to lock in a profit without ever owning the bond), and serving as a liquid, transparent **real-time barometer** of corporate and macroeconomic distress.

Yet that same bilateral structure introduces severe **counterparty risk**: protection is only as good as the seller's ability to pay when default hits. If the protection seller collapses at the exact same moment as the reference entities, buyers are left unhedged. This systemic vulnerability erupted during the **2008 Global Financial Crisis**, when institutions such as **American International Group (AIG)** sold billions of dollars of CDS protection on mortgage-backed securities without holding adequate reserves. When the housing market collapsed, AIG could not meet its massive contingent payout obligations, threatening the stability of the entire global financial system.

> [!summary] Key Takeaways — Merton Model & Credit Default Swaps
> - The Merton model treats equity as a call option on firm assets (strike $= D$) and bondholders as short a put option, yielding Distance to Default $d_2$ and $PD = N(-d_2)$; higher asset volatility or higher leverage compresses $d_2$ and raises $PD$.
> - Credit Default Swaps decouple default risk from bond ownership, transferring losses triggered by ISDA credit events (bankruptcy, failure to pay, restructuring) for an approximate annual spread $s \approx (1 - R)\lambda$ and contingent payout $(1 - R)\times \text{Notional}$.
> - CDS spreads closely track corporate bond spreads (with divergences forming the CDS–bond basis), support hedging and naked speculation, and expose participants to counterparty risk (exemplified by AIG in 2008).

---

# 5.4 Applied Credit Analytics Lab: Origination Scoring, Behavioural Lift, and Profit-Optimal Cut-Offs

To complement our corporate market-based and structural models, the Week 5 Experiential Learning Lab (*Hands-On Credit Analytics I and II*) shifts to retail/consumer lending—demonstrating how data scientists build leakage-free default classifiers at loan origination, quantify the dramatic predictive lift of post-disbursal repayment behaviour, and convert predicted default probabilities into a profit-maximizing approval policy.

### Dataset and Workflow Overview

The lab mirrors the classic German-Credit and Lending-Club analytics use cases using two linked extracts covering $6{,}000$ retail loan applicants:

- **Origination Extract (`loan_applicant_origination_data.csv`):** One row per applicant ($6{,}000$ rows, application-time bad rate $= 24.2\%$) containing $8$ numeric predictors (`age`, `employment_years`, `num_dependents`, `previous_defaults_count`, `monthly_income_inr`, `loan_amount_inr`, `loan_term_months`, `installment_to_income_ratio`), $4$ categorical predictors (`checking_account_status`, `savings_account_status`, `housing_status`, `loan_purpose`), and the binary historical outcome `default_flag`.
- **Servicing Repayment Trail (`loan_servicing_repayment_trail.csv`):** $72{,}000$ monthly rows ($12\text{ months} \times 6{,}000\text{ applicants}$) tracking each borrower's monthly `days_past_due` (DPD) after disbursal.

## Part I: Application-Level Default Classification

Real credit application data mixes continuous financial quantities with categorical banking statuses. A disciplined modelling pipeline starts by enforcing strict separation between training and test folds so zero test information leaks into scaling or encoding.

### Leakage-Free Preprocessing and Model Comparison

The dataset is partitioned using a stratified $70/30$ train–test split ($4{,}200$ train / $1{,}800$ test, preserving the $24.2\%$ bad rate in both subsets). Inside a `scikit-learn` `Pipeline`, a `ColumnTransformer` standardizes all numeric columns (`StandardScaler`) and one-hot encodes all categorical columns (`OneHotEncoder(handle_unknown="ignore")`). Fitting the entire pipeline only on the training fold prevents preprocessing leakage.

Four distinct model families are trained and benchmarked side by side using **ROC-AUC** on the held-out test set:

| Model Family | Configuration Summary | Test ROC-AUC |
| :--- | :--- | :---: |
| **Logistic Regression** | Interpretable linear baseline (`max_iter=1000`) | **$0.6470$** |
| **Random Forest** | Bagged trees (`n_estimators=400`, `max_depth=8`) | $0.6286$ |
| **XGBoost (Baseline)** | Gradient boosted trees (`n_estimators=300`, `max_depth=4`, `lr=0.05`) | $0.6186$ |
| **Neural Network (MLP)** | Two hidden layers `(64, 32)`, L2 $\alpha = 10^{-4}$ | $0.5486$ |

Notice the crucial empirical lesson: on moderately sized, noisy tabular origination data, more complex models—especially a multi-layer perceptron neural network—do **not** automatically outperform a clean logistic regression baseline. Practitioners must test complexity empirically rather than assuming deep or tree-based models will dominate.

### Hyperparameter Tuning and Permutation Feature Importance

Next, a compact hyperparameter search (`RandomizedSearchCV`, $6$ random draws, $3$-fold CV optimizing ROC-AUC) tunes XGBoost over `n_estimators` $\in \{150, 300, 450\}$, `max_depth` $\in \{3, 4, 5, 6\}$, and `learning_rate` $\in \{0.02, 0.05, 0.1\}$. The best configuration (`n_estimators=300`, `max_depth=4`, `learning_rate=0.02`) raises XGBoost's test AUC from $0.6186$ to **$0.6330$**—an improvement, though still slightly behind Logistic Regression ($0.6470$).

To interpret what actually drives default predictions, the lab runs **permutation importance** ($8$ repeats, ROC-AUC scoring) on the *original, pre-encoded* columns of the test set. Evaluating importance prior to one-hot encoding keeps each categorical variable intact rather than fracturing its credit signal across separate dummy columns. The ranking reveals a clear hierarchy:

1. **Dominant Liquidity & Deposit Signals:** `checking_account_status` ($0.0514$) and `savings_account_status` ($0.0322$) contribute the largest drop in AUC when permuted.
2. **Core Financial & Credit History Drivers:** `monthly_income_inr` ($0.0204$) and `previous_defaults_count` ($0.0188$), followed by `age` ($0.0108$), `loan_purpose` ($0.0071$), and `num_dependents` ($0.0063$).
3. **Minimal / Negligible Signals:** `loan_term_months` ($0.0028$), `loan_amount_inr` ($0.0004$), `employment_years` ($0.0004$), `housing_status` ($-0.00003$), and `installment_to_income_ratio` ($-0.0015$).

## Part II: Behavioural Risk Modelling and Preventing Leakage

Once a loan is disbursed, the lender no longer relies solely on static application fields—it observes real repayment behaviour every month. However, turning a monthly repayment trail into a machine learning problem introduces one of the most dangerous traps in credit analytics.

> [!warning] Circular Target Leakage in Behavioural Scorecards
> A tempting shortcut is to compute `max(days_past_due)` across all $12$ months, define "bad" as `max_dpd >= 90`, and then feed `max_dpd` as an input feature to predict that same label. This is **circular target leakage**: the predictor is a deterministic function of the target, yielding artificially inflated accuracy that collapses completely in live deployment.

### Observation Window vs. Performance Window Design

Real-world behavioural scorecards eliminate leakage through a strict temporal **observation window / performance window split**:

- **Observation Window (Months 1–6):** Construct behavioural features exclusively from information observable up through Month 6:
  - `max_dpd_obs`: worst days-past-due status recorded in Months 1–6.
  - `months_delinquent_obs`: count of months in Months 1–6 with $\text{DPD} > 0$.
  - `last_dpd_obs`: delinquency status in Month 6 (the most recent snapshot).
- **Performance Window (Months 7–12):** Define the forward-looking default label strictly from Months 7–12: `ever_90dpd_next6m` $= 1$ if $\max(\text{DPD}_{7\text{–}12}) \ge 90$, and $0$ otherwise. Across the $6{,}000$ accounts, the forward 90+ DPD bad rate is **$13.1\%$** ($0.131$).

### Measuring the Predictive Lift of Behavioural Data

To isolate the pure value of six months of repayment history, the lab fits the exact same XGBoost architecture (`n_estimators=300`, `max_depth=4`, `learning_rate=0.05`) on the exact same stratified $70/30$ train–test split predicting `ever_90dpd_next6m`:

- **Application features only:** Test ROC-AUC $= \mathbf{0.6777}$.
- **Application + 6-month behavioural features:** Test ROC-AUC $= \mathbf{0.8566}$.
- **Behavioural Predictive Lift:** **$+\mathbf{0.1789}$ ROC-AUC**.

Adding just three summary features from six months of repayment behaviour boosts discrimination by nearly $18$ AUC points! In commercial practice, this massive lift explains why lenders grant cautious starter limits at origination and rely on behavioural scorecards after $6$ months to authorize credit-limit increases, renewals, or early collection interventions.

## Part III: From Model Ranking to Profit-Optimal Approval Thresholds

A high ROC-AUC proves that a model ranks risky borrowers above safe ones, yet AUC alone never tells a credit committee *where to draw the approval cut-off*. Turning a score into a profitable lending policy requires combining predicted probabilities with the asymmetric economics of lending.

> [!example] Example: Expected-Profit Threshold Optimization
> Using the behavioural XGBoost model's predicted probabilities $p_{\text{bad}}$ on the test set (predicting `ever_90dpd_next6m`), suppose every approved good loan ($y = 0$) earns a net interest margin of $+6\%$ ($+0.06$ per unit of exposure), every approved bad loan ($y = 1$) suffers a default loss of $-55\%$ ($-0.55$ per unit of exposure), and rejected applications earn $0$.
> 1. Derive the theoretical break-even default probability $p^*$ for approving a marginal loan.
> 2. Describe how the lab sweeps approval thresholds $t$ (approving whenever $p_{\text{bad}} < t$) to find the empirical profit-maximizing operating point and state the lab's result.

**Solution:**
1. **Theoretical Break-Even Probability:** Approving a marginal borrower with true default probability $p$ yields zero expected profit when:
   $$
   \begin{aligned}
   (1 - p)(0.06) + p(-0.55) &= 0 \\
   0.06 - 0.61p &= 0 \\
   p^* &= \frac{0.06}{0.61} \approx 0.0984 \quad (\approx 9.84\%)
   \end{aligned}
   $$
   Because a single bad loan wipes out the interest profit of more than nine good loans ($0.55 / 0.06 \approx 9.17$), any account with default risk above roughly $9.8\%$ has negative expected value.

2. **Empirical Profit Sweep:** The lab sweeps $30$ candidate thresholds $t \in [0.02, 0.60]$ across the test set, summing $+0.06$ for every approved good account and $-0.55$ for every approved bad account. Total simulated profit peaks at a **profit-maximizing threshold of $t^* = 0.08$** (approve if $p_{\text{bad}} < 8\%$), delivering an **approval rate of $64.8\%$** and **total simulated test-set profit of $45.56$ units**. $\blacksquare$

### Strategic and Governance Takeaways

Two closing lessons from the lab tie directly into real-world credit committee decisions:

1. **Profit-Optimal vs. AUC-Optimal Cut-Offs:** Because credit payoffs are steeply asymmetric (small interest gains vs. large default losses), the profit-maximizing threshold ($t^* = 0.08$) is far stricter than a naive $0.50$ classifier cut-off and generally differs from symmetric ROC operating points. If default loss severity doubled (e.g., from $-55\%$ to $-110\%$ or under higher LGD), the optimal threshold would shift even lower, reducing approval volume to protect capital.
2. **Model Governance Trade-Off:** Even when a complex black-box model (such as XGBoost or an MLP) achieves a modest edge over Logistic Regression, deploying it in a regulated bank carries heavy interpretability, adverse-action explainability, and regulatory documentation burdens. A credit committee should demand clear, material, and stable out-of-sample profit lift—plus robust explainability controls—before displacing a transparent baseline scorecard.

> [!summary] Key Takeaways — Applied Credit Analytics Lab
> - Leakage-free `Pipeline` + `ColumnTransformer` preprocessing protects model evaluation; on noisy origination data, interpretable Logistic Regression ($0.6470$ AUC) outperformed untuned trees and MLP ($0.5486$), with deposit-account signals leading permutation importance.
> - Enforcing a strict observation-window (Months 1–6) vs. performance-window (Months 7–12) split prevents circular leakage and uncovers a massive $+0.1789$ AUC lift (from $0.6777$ to $0.8566$) from behavioural repayment features.
> - Asymmetric lending payoffs ($+6\%$ margin vs. $-55\%$ loss) push the profit-maximizing approval cut-off far down to $t^* = 0.08$ ($64.8\%$ approval rate), illustrating why business economics and governance—not AUC alone—must govern deployment.

---

# Skeleton Index

## 5.1 Approaches to Credit Risk Modelling

### Structural vs. Reduced-Form Models

**Structural Models**
- Define a structural credit risk model and explain its core balance-sheet trigger for default.
- Explain why limited liability turns default into a rational economic decision for shareholders and relate equity to an option payoff.
- Name two flagship structural credit risk frameworks and identify the core metric they measure.
- Evaluate the primary strengths, limitations, and ideal institutional use cases of structural models.

**Reduced-Form Models**
- Define a reduced-form (intensity) model and explain how it conceptualizes default differently from a structural model.
- Name two prominent reduced-form frameworks and explain why trading desks favor them.
- State the survival probability $S(t)$ and cumulative probability of default $PD(t)$ equations under a constant hazard rate $\lambda$, and interpret the role of $\lambda$.
- Refute two common misconceptions regarding structural vs. reduced-form accuracy and the multi-year scaling of a constant hazard rate.
- Compare structural and reduced-form models across core question, default mechanism, inputs, strengths, limitations, and applications, and explain how risk desks use them in tandem.
- **Worked Example:** Assume a corporate borrower has a constant annual hazard rate $\lambda = 0.02$ per year ($2\%$ annualized default intensity). Calculate the borrower's survival probability and cumulative probability of default over (1) a $1$-year horizon and (2) a $5$-year horizon, and interpret how default risk accumulates over time.

### Market-Based Measures of Credit Risk

**Ratings Lag vs. Market Signals**
- Contrast the refresh mechanics and governance of retail credit bureau scores (e.g., CIBIL) against corporate agency credit ratings (e.g., CRISIL's CCR scale), including how ratings map to investment vs. speculative grades and Basel risk weights.
- Define market-based measures of credit risk and explain why relying solely on formal agency ratings exposes risk managers to timing gaps.
- Explain how each of the three primary market signals—corporate bond spreads, CDS spreads, and equity market signals—conveys forward-looking credit risk.

**Market-Implied Default Probability & Triangulation**
- State and derive intuitively the approximate formula linking an observed credit spread and assumed recovery rate $R$ to the market-implied annual probability of default.
- **Worked Example:** A senior corporate bond trades at a credit spread of $200\text{ basis points}$ ($0.02$) over the risk-free benchmark. Assuming a standard recovery rate of $R = 40\%$ ($0.40$), estimate the bond's annual market-implied probability of default.
- **Worked Example:** Kaveri Steels carries a reaffirmed $\text{BBB-}$ (Stable) agency rating (historical $1$-year $\text{BBB}$ default rate of $0.17\%$ in benchmark tables and $0.43\%$ in CRISIL's study), while its bond spread widened from $150\text{ bps}$ to $300\text{ bps}$ ($0.03$) and its share price fell $35\%$ in one quarter. Assuming a $40\%$ recovery rate ($R = 0.40$), (1) compute the implied annual hazard rate $\lambda$, (2) estimate the market-implied $1$-year and $5$-year cumulative default probabilities, and (3) compare the market-implied $1$-year $PD$ against the agency's historical default rate.
- Explain why risk-neutral market-implied default probabilities systematically differ from physical (historical) default probabilities, identifying the non-default components embedded in credit spreads.
- Distinguish how a risk manager should respond to converging multi-market distress signals versus an isolated bond-spread widening, and state the practical limitations of market-based measures.

## 5.2 Credit Migration Models

### Rating Transition Matrices

**Anatomy and Properties**
- Define credit migration and a rating transition matrix $P$, and explain how empirical transition matrices are constructed from historical rating cohorts.
- State and interpret the four key structural properties of a rating transition matrix: row-stochasticity, diagonal dominance (and how stability behaves across the rating spectrum), off-diagonal upgrade/downgrade asymmetry, and default as an absorbing state.

**Multi-Year Transitions & Markov Assumptions**
- Show how two-year and $n$-year transition matrices are derived from a one-year matrix $P$, and relate matrix multiplication to path enumeration.
- State the two core homogeneous Markov chain assumptions underlying $P^n$ and explain how each can break down in real credit markets.
- **Worked Example:** Given the three-state ($\text{A}, \text{B}, \text{D}$) one-year transition matrix where Row $\text{A} = [0.90, 0.08, 0.02]$, Row $\text{B} = [0.05, 0.85, 0.10]$, and Row $\text{D} = [0.00, 0.00, 1.00]$, calculate the two-year cumulative probability that an $\text{A}$-rated borrower ends up in Default ($\text{D}$).
- **Worked Example:** Using the same one-year transition matrix $P$, suppose a commercial bank starts with $1{,}000$ borrowers rated $\text{A}$, $500$ rated $\text{B}$ ($1{,}500$ performing borrowers), and $100$ already in Default ($\text{D}$). Project the number of borrowers in each state after one year and compute the aggregate one-year default rate on the performing portfolio.

### Migration Probabilities and Portfolio Implications

**Portfolio Expected Loss and Institutional Drivers**
- Explain why downward credit migration impacts regulatory capital (Basel), accounting provisions (IFRS 9 / ECL), and loan pricing even before any borrower defaults.
- State the formula for Portfolio Expected Loss across rating buckets and explain how migration alters portfolio risk.
- **Worked Example:** A loan portfolio consists of three rating buckets, all with $LGD = 45\%$: Bucket $\text{A}$ ($EAD = 500$, $PD = 1\%$), Bucket $\text{B}$ ($EAD = 300$, $PD = 3\%$), and Bucket $\text{C}$ ($EAD = 200$, $PD = 8\%$). (1) Compute the baseline Portfolio Expected Loss. (2) Calculate the new Portfolio Expected Loss if $50$ units of exposure migrate from Bucket $\text{A}$ to Bucket $\text{B}$. (3) Compute Bucket $\text{A}$'s expected loss contribution if all $500$ units of Bucket $\text{A}$ migrated to Bucket $\text{B}$'s $PD$.

**Rating Drift, Concentration, and Stress Testing**
- Explain the concept of multi-period expected rating drift and why static single-period credit models are inadequate.
- Define correlated migration, explain its link to sector/rating concentration risk, and identify how diversification mitigates it.
- Describe how stressed transition matrices are constructed and used in stress testing, and outline the practical recalibration challenges and four-step dynamic portfolio decision framework.

## 5.3 Option Pricing and Credit Derivatives

### The Merton Structural Model: Firm Value as an Option

**Option-Theoretic Formulation**
- Explain the economic motivation behind the Merton (1974) model compared to traditional accounting-based credit metrics.
- Derive and justify why shareholders' terminal payoff mirrors a long European call option on the firm's assets and why bondholders' position mirrors risk-free debt plus a short European put option.
- List the five required inputs of the Merton model and state the formulas for $d_1$, Distance to Default ($d_2$), and implied Probability of Default ($PD$).
- Interpret Distance to Default ($d_2$) physically and explain how practitioners handle unobservable asset values and volatilities using equity/option market data.

**Calculations, Stress Testing, and Trade-Offs**
- **Worked Example:** A firm has current asset value $V_0 = 100$, debt face value $D = 80$ maturing in $T = 1\text{ year}$, annual asset volatility $\sigma = 25\%$, and risk-free interest rate $r = 5\%$. Calculate $d_1$, Distance to Default $d_2$, and the one-year implied probability of default $PD$.
- **Worked Example:** Starting from the baseline firm ($V_0 = 100$, $D = 80$, $\sigma = 25\%$, $r = 5\%$, $T = 1$), recompute $d_2$ and $PD$ under two separate stress scenarios: (1) competitive pressures double asset volatility to $\sigma = 50\%$ (all else constant), and (2) the firm increases debt to $D = 90$ with $\sigma = 25\%$ (all else constant). Analyze how asset value, leverage, and volatility shifts affect Distance to Default and $PD$.
- Evaluate the key strengths and structural limitations of the Merton approach.

### Basics of Credit Derivatives: Credit Default Swaps (CDS)

**Mechanics, Triggers, and Pricing**
- Define a credit derivative and a Credit Default Swap (CDS), identifying the three key roles (protection buyer, protection seller, and reference entity) and clarifying the reference entity's contractual standing.
- Trace the cash flows of a CDS under both a no-credit-event scenario and a credit-event scenario, including the formula for the contingent payout.
- Identify the standardizing body (ISDA) and define the three most common contractual credit events.
- State and justify the simplified undiscounted pricing formula linking the approximate CDS spread $s$ to recovery rate $R$ and hazard rate $\lambda$.
- **Worked Example:** A portfolio manager hedges a $\$10\text{ million}$ corporate bond exposure using a CDS with quarterly premium payments. Assume the reference entity has an annual hazard rate $\lambda = 3\%$ ($0.03$) and an expected recovery rate $R = 40\%$ ($0.40$). Calculate (1) the approximate annual CDS spread in decimal and basis points, (2) the annual and quarterly premium payments, and (3) the contingent payout upon a credit event.

**Market Linkages, Uses, and Systemic Risks**
- Explain the theoretical relationship between CDS spreads and corporate bond spreads, and define the CDS–bond basis.
- Contrast a CDS with traditional insurance across insurable interest (defining a naked CDS) and reserve regulations.
- Explain how CDS contracts are used for hedging, speculation, and real-time market monitoring.
- Analyze counterparty risk in bilateral CDS contracts and explain the systemic role played by AIG during the 2008 Global Financial Crisis.

## 5.4 Applied Credit Analytics Lab: Origination Scoring, Behavioural Lift, and Profit-Optimal Cut-Offs

### Part I: Application-Level Default Classification

**Pipeline Design, Benchmarking, and Interpretability**
- Describe the structure of the origination and servicing datasets used in the lab and explain why preprocessing (`StandardScaler` + `OneHotEncoder` via `ColumnTransformer`) must be wrapped inside a `Pipeline` fit only on training folds.
- Compare the empirical benchmarking outcomes of Logistic Regression, Random Forest, XGBoost (baseline and `RandomizedSearchCV`-tuned), and MLP on tabular origination data, and explain the takeaway regarding model complexity.
- Explain why permutation feature importance is computed on pre-encoded columns and summarize which feature categories dominated predictive power in the origination model.

### Part II: Behavioural Risk Modelling and Preventing Leakage

**Temporal Split and Behavioural Lift**
- Explain why computing `max_dpd` over all $12$ months to predict a `max_dpd >= 90` label constitutes circular target leakage.
- Describe the observation-window vs. performance-window split implemented on the $12$-month repayment trail, specifying the engineered behavioural features and the forward target label.
- Explain the controlled experimental setup used to measure behavioural predictive lift and interpret the business significance of adding six months of repayment behaviour over application features alone.

### Part III: Profit-Optimal Approval Thresholds and Governance

**Economic Cut-Off Optimization**
- Explain why ROC-AUC alone cannot determine an optimal lending approval threshold.
- **Worked Example:** Under a behavioural scorecard predicting forward 90+ DPD default probability $p_{\text{bad}}$, suppose an approved good loan earns a net interest margin of $+6\%$ ($+0.06$), an approved bad loan incurs a default loss of $-55\%$ ($-0.55$), and a rejected loan yields $0$. (1) Derive the theoretical break-even default probability $p^*$ for approving a marginal loan. (2) Explain how an empirical threshold sweep identifies the profit-maximizing approval cut-off, and analyze how doubling bad-loan loss severity would affect the cut-off.
- Evaluate the model governance trade-offs a credit committee must weigh when considering deploying a complex black-box model (XGBoost/MLP) over an interpretable Logistic Regression scorecard.
