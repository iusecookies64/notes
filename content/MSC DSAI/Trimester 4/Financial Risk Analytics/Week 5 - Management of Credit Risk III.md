# 5.1 Approaches to Credit Risk Modelling

In Week 4, we unpacked the three building blocks of credit loss—**Probability of Default** ($PD$, how likely a borrower is to fail to repay), **Loss Given Default** ($LGD$, the fraction of exposure lost when default happens), and **Exposure at Default** ($EAD$, the total amount owed at the moment of default)—and saw how multiplying them gives **Expected Loss** ($EL = EAD \times PD \times LGD$), while correlation and concentration transform individual defaults into portfolio-wide **Unexpected Loss**. We also saw how static $PD$ models degrade when the underlying population drifts. Yet one major question remained open: *where do dynamic, forward-looking default probabilities come from when backward-looking quarterly accounts go stale?* Week 5 follows one continuous story across four acts—decoding real-time corporate **market signals** (Section 5.1), tracking multi-year **credit rating migrations** (Section 5.2), opening the mathematical engine of **Merton option pricing and Credit Default Swaps** (Section 5.3), and returning to retail borrowers without traded securities via **empirical origination and behavioural scoring** (Section 5.4)—drawing primarily from John C. Hull (*Risk Management and Financial Institutions*, Chapters 19 and 21) and Padmalatha Suresh & Justin Paul (*Management of Banking and Financial Services*, Chapter 9).

To appreciate the pivot we are making right now, think about the three broad families of credit risk models used in banking. On one side sit **accounting-based and empirical scoring models** (which estimate $PD$ statistically from historical borrower ratios, credit applications, and past defaults—the world we touched on in Week 4 and build in Python in Section 5.4). While indispensable for private firms and individual consumers, accounting statements are like driving by looking in the rear-view mirror: companies publish audited financial reports only every quarter or year. Financial markets, by contrast, reprice large corporations every second as news breaks. To tap into that continuous stream of information, credit risk analytics relies on two forward-looking corporate modelling philosophies—**structural** models and **reduced-form** models—which we compare first before learning how to extract early-warning default probabilities straight from live market prices.

## Structural vs. Reduced-Form Models

Before choosing between those two philosophies, let us make sure the financial contract at the center of corporate credit is crystal clear. When a large company wants to borrow a huge sum—say, $\$100\text{ million}$—rather than borrowing solely from one bank, it often issues a **corporate bond**: a standardized, tradable IOU sold to institutional investors. Every plain-vanilla bond specifies three core features: its **face value** (also called **par value**, the principal lump sum the borrower promises to return at the end), its **maturity** (the due date when that principal must be repaid, such as five years from today), and usually a periodic interest payment called a **coupon** (say, $\$7$ per year on a $\$100$ face-value bond, which is a $7\%$ coupon rate). Because bonds trade on financial markets *after* they are issued, their market price fluctuates every day depending on interest rates and investor fear. Crucially, a bond's **price** and its **yield** (the annualized percentage return earned by a buyer who purchases the bond at today's price and holds it to maturity) move in *opposite* directions. For a quick intuition check, imagine a one-year bond promising to pay a fixed $\$100$ at maturity with no coupons: if investors feel confident and pay $\$95$ for it today, their return (yield) is $(\$100 - \$95)/\$95 \approx 5.3\%$; if scary news hits and buyers refuse to pay more than $\$80$, that same fixed $\$100$ promise now offers a yield of $(\$100 - \$80)/\$80 = 25\%$ to compensate the buyer for taking the risk that the $\$100$ might never arrive.

Now put yourself in the seat of a credit analyst at Apex Credit Partners holding a $\$100\text{ million}$ corporate bond issued by Vanguard Logistics, which suddenly faces a sharp market sell-off. How do you estimate the likelihood that Vanguard will fail to repay over the next five years? You face a fundamental methodological choice: do you dig into the physical economics of Vanguard's ships, warehouses, cash flows, and debt obligations to see whether its balance sheet can hold up, or do you skip the internal mechanics and treat Vanguard's sudden distress as an unpredictable random arrival calibrated straight from traded market prices?

Think of it like judging whether a concrete dam will fail. A **structural** engineer inspects the physical cracks in the wall and measures the water pressure pushing against it—collapse happens for a concrete physical cause once pressure exceeds structural strength. A **reduced-form** statistician does not inspect the concrete at all; instead, they model collapse like a radioactive decay or earthquake arrival—a random event occurring at a statistical arrival rate inferred from historical failure data and market-priced risk indicators. Both philosophies estimate the exact same quantity ($PD$), yet they tackle it from opposite angles.

### Structural Models: Asking *Why* a Firm Defaults

In a structural framework, default is never a random bolt from the blue. It is a rational, **endogenous** economic outcome—meaning the event is generated *from inside* the economic mechanics of the company's own balance sheet rather than imposed from outside.

> [!abstract] Definition: Structural Credit Risk Model
> A **structural model** treats default as an economic event tied directly to a firm's financial condition: default occurs when the market value of the firm's assets ($V$) falls below its debt obligations ($D$). Rooted in corporate finance and option pricing theory, it explains both *why* and *when* default is triggered.

To see why $V < D$ triggers default, pause on the foundational accounting identity of every company:

$$
\text{Assets} = \text{Liabilities (Debt)} + \text{Equity}
$$

Here, **assets** are everything of economic value the firm owns (factories, trucks, cash, patents), **debt** represents fixed legal promises to lenders and bondholders, and **equity** is the owners' (shareholders') stake—whatever is left over after all debt promises are honored. Wait: notice an overloaded finance distinction right away—**book value versus market value**. A firm's *book value* of assets is the historical purchase cost logged on its quarterly accounting statement (minus depreciation), which changes slowly and can grow wildly outdated. A structural model deliberately uses the **market value** of assets ($V$)—what investors would actually pay for the entire operating business *today* given its future earning prospects.

Why does equity serve as a shock absorber? Imagine a shipping company whose fleet is worth $V =$ ₹$120$ crore today and which owes bondholders $D =$ ₹$100$ crore. Because creditors get paid strictly before owners, shareholders hold the remaining ₹$20$ crore equity cushion. If a shipping slump lowers the fleet's value to ₹$105$ crore, lenders are still fully covered and shareholders absorb the entire ₹$15$ crore hit (equity falls to ₹$5$ crore). Now suppose a severe crash sinks the fleet's value to $V =$ ₹$75$ crore, below the $D =$ ₹$100$ crore debt owed. The equity buffer is completely wiped out; the firm is **insolvent** because it owes ₹$25$ crore more than it is worth. Crucially, modern corporate law grants shareholders **limited liability**: creditors can seize every asset inside the company (the ₹$75$ crore fleet), but they *cannot* knock on shareholders' doors and raid their personal bank accounts for the missing ₹$25$ crore. Facing a choice between injecting ₹$25$ crore of personal cash just to break even on a ₹$100$ crore debt or walking away with ₹$0$, shareholders' rational economic move is to hand the keys of the company over to creditors and **default**.

That asymmetric payoff—"keep all the upside above $D$, lose nothing extra below $D$"—is the exact payoff of a financial contract called a **call option**: a contract granting its owner the right (but not the obligation) to *buy* an underlying asset at a fixed pre-agreed price (the **strike price**) by maturity. If the asset turns out to be worth more than the strike price, the owner exercises the right and pockets the difference; if it is worth less, the owner simply walks away. In exactly that way, a firm's shareholders effectively hold a call option to "buy back" the firm's underlying assets from lenders by paying off the debt's face value $D$ (so $D$ acts as the strike price). We will derive this option analogy rigorously—complete with payoff tables and standard normal formulas—in Section 5.3 using the Merton model.

Prominent structural frameworks deployed in industry include the **Merton model** and **Moody's KMV model** (an influential commercial adaptation built by Kealhofer, McQuown, and Vasicek). Both compress a firm's solvency into an intuitive metric called **Distance to Default**, which counts roughly how many standard deviations the firm's asset value currently sits above its debt default barrier.

Why do analysts love structural models? They deliver clean economic causality and wire observable stock prices and stock volatility straight into balance-sheet solvency. That makes them ideal for long-term risk management, regulatory capital analysis (measuring how much loss-absorbing buffer a bank must keep under banking rules), stress testing, and assessing how corporate actions—such as taking on extra **leverage** (borrowing more debt relative to assets)—erode safety margins. Yet they hit one stubborn real-world obstacle: while a listed company's *share price* flashes on screens every second, its total **market value of assets** ($V_0$) and the annual volatility (standard deviation of returns) of those assets ($\sigma$) are *unobservable*—whole companies and all their individual bank loans rarely trade on an open exchange every minute. Analysts must reverse-engineer these two hidden inputs using option-pricing equations under simplified assumptions about the firm's **capital structure** (its mix of different debt maturities, loans, and equity layers). As a result, structural outputs can be quite sensitive to volatility assumptions and often fail to match live corporate bond or credit derivative prices to the decimal point.

### Reduced-Form Models: Asking *When* a Firm Defaults

If structural models crawl inside the balance sheet to ask *why* a firm collapses, reduced-form models step outside the balance sheet and ask simply *when*. If you have ever encountered survival analysis or Poisson point processes in statistics and machine learning, you will recognize this machinery immediately.

> [!abstract] Definition: Reduced-Form (Intensity) Model
> A **reduced-form model** does not model the economic cause of default directly. Instead, it treats default as an exogenous, unpredictable random arrival event governed by a statistical process called the **hazard rate** (or **default intensity**), denoted by $\lambda$, calibrated directly from observed market prices such as corporate bond spreads or CDS spreads.

Here, **exogenous** means default arrives from *outside* any explicit balance-sheet inequality—like the first jump of a Poisson process—without asking whether $V$ just ticked below $D$. We will define **credit spreads** and **Credit Default Swaps (CDS)** in complete detail just below (for now, read *bond spread* as the extra annual interest yield a risky firm pays over a safe government bond, and *CDS spread* as the annual insurance-like fee investors pay to insure that firm's debt against default). Classic reduced-form frameworks include the **Jarrow–Turnbull model** and the **Duffie–Singleton model**. Because they skip unobservable asset values altogether and fit $\lambda$ directly to observable traded spreads, reduced-form models are flexible, mathematically tractable, and remarkably exact at reproducing live market prices. Consequently, investment-bank trading desks and quantitative analysts ("quants") rely heavily on them to price and **hedge** (offset the financial risk of) liquid credit-sensitive contracts like corporate bonds and CDS.

How do we turn an instantaneous default intensity $\lambda$ (measured per year) into a concrete survival probability or cumulative default probability over a multi-year horizon of $t$ years? Assuming the hazard rate $\lambda$ stays constant over time, the time to default $\tau$ follows an $\text{Exponential}(\lambda)$ distribution, so the probability of surviving without defaulting up to time $t$ decays exponentially.

> [!theorem] Constant Hazard Rate Survival and Default Probability
> Under a constant annual hazard rate (default intensity) $\lambda > 0$, the survival probability $S(t)$ over a horizon of $t$ years and the corresponding cumulative probability of default $PD(t)$ are given by:
> $$
> S(t) = e^{-\lambda t}
> $$
> $$
> PD(t) = 1 - S(t) = 1 - e^{-\lambda t}
> $$

Let us unpack every variable here: $t \ge 0$ is the length of the forecasting window in years, $e \approx 2.71828$ is Euler's number, $S(t) = \mathbb{P}(\tau > t)$ is the unconditional probability that the borrower makes it all the way to year $t$ intact, and $PD(t) = \mathbb{P}(\tau \le t)$ is the cumulative probability that default strikes *at any point* between today ($0$) and year $t$. The parameter $\lambda$ is the **instantaneous conditional default rate**: over a vanishingly thin slice of time $dt$, the conditional probability of defaulting during $[t, t + dt]$ *given* survival up to time $t$ is $\lambda \, dt$. A larger $\lambda$ pulls the exponential curve $S(t)$ downward faster, meaning the borrower is expected to fail sooner on average (indeed, the expected waiting time to default is $1/\lambda$ years). Notice also the Taylor expansion for very small $\lambda t$: $1 - e^{-\lambda t} \approx \lambda t$, which explains why over short horizons with tiny default rates $\lambda$ and $1$-year $PD$ look numerically close—yet diverge as $t$ grows.

> [!warning] Misconceptions: Accuracy and Non-Linear Accumulation
> Two common mistakes trip up analysts when working with these frameworks:
> 1. **Assuming structural models are automatically more accurate:** More economic realism does not guarantee better price accuracy. Because structural models rely on unobservable asset values and simplified capital structures, they are frequently *less* accurate at matching observed market prices than reduced-form models.
> 2. **Multiplying $\lambda$ linearly by $t$:** A constant annual hazard rate does *not* imply that cumulative default probability equals $\lambda \cdot t$ (if that were true, a firm with $\lambda = 0.25$ would hit a nonsensical $125\%$ default probability in $5$ years!). Because a borrower can default only once—and must survive every preceding year to remain at risk in the next year—cumulative default probability rises **non-linearly**: it increases with $t$, but at a *decreasing rate* (concavely) as the surviving cohort thins out, reflecting the survivability effect over longer horizons.

Let us verify this non-linear accumulation with a quick benchmark calculation.

> [!example] Example: Multi-Horizon Default Probabilities under a Constant Hazard Rate
> Assume a corporate borrower has a constant annual hazard rate $\lambda = 0.02$ per year (a $2\%$ annualized default intensity). Calculate the borrower's survival probability and cumulative probability of default over:
> 1. A $1$-year horizon ($t = 1$).
> 2. A $5$-year horizon ($t = 5$).

**Solution:**
We substitute $\lambda = 0.02$ directly into the survival formula $S(t) = e^{-\lambda t}$ and take its complement $PD(t) = 1 - S(t)$ for each horizon.

For the $1$-year horizon ($t = 1$), $\lambda t = 0.02 \times 1 = 0.02$:
$$
\begin{aligned}
S(1) &= e^{-0.02 \times 1} = e^{-0.02} \approx 0.9802 \\
PD(1) &= 1 - S(1) = 1 - 0.9802 = 0.0198 \approx 1.98\%
\end{aligned}
$$
Even over a single year, the exact $PD(1)$ ($1.98\%$) sits slightly below the continuous hazard intensity ($2.00\%$), because borrowers who default in the first half of the year are no longer around to default in the second half.

For the $5$-year horizon ($t = 5$), $\lambda t = 0.02 \times 5 = 0.10$:
$$
\begin{aligned}
S(5) &= e^{-0.02 \times 5} = e^{-0.10} \approx 0.9048 \\
PD(5) &= 1 - S(5) = 1 - 0.9048 = 0.0952 \approx 9.52\%
\end{aligned}
$$
Over five years, the non-linearity is unmistakable: even though the annual hazard rate stays fixed at $2\%$, the $5$-year cumulative default probability is $9.52\%$ rather than the naive linear sum $5 \times 2\% = 10\%$, because roughly $2\%$ of the initial cohort disappears each year and cannot default twice. $\blacksquare$

### Comparing and Combining Both Approaches

Experienced credit institutions never treat structural and reduced-form models as bitter rivals fighting for a single trophy. Instead, they pair them: structural models tell risk officers the *economic story* behind balance-sheet fragility, while reduced-form models let trading desks produce tight, market-consistent prices. The table below summarizes every dimension side by side (including the five structural inputs—asset value $V_0$, asset volatility $\sigma$, debt face value $D$, maturity $T$, and the risk-free interest rate $r$—that we put to work numerically in Section 5.3, alongside the recovery rate $R = 1 - LGD$ representing the fraction of face value lenders salvage after default).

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

Having seen that reduced-form models calibrate directly to live prices—and structural models draw on live stock prices—you might naturally ask: *why go to all that trouble when specialized credit rating agencies like CRISIL, S&P, and Moody's already hand us neat letter grades for major corporations?*

Picture monitoring a big corporate borrower that has carried a calm, stable $\text{BBB}$ agency rating for over a year. On paper, nothing looks amiss. Yet over a frantic two-week stretch, the company's corporate bonds plunge $8\%$ in price (sending its yield sharply upward), its share price tumbles $15\%$, and day-to-day stock volatility spikes—all while the published agency rating stays glued to $\text{BBB}$.

The reason for this timing lag lies in the plumbing of how corporate ratings are produced. If you have ever applied for a credit card or loan in India, you may know **retail credit bureau scores** such as **CIBIL**: those scores update automatically every $15\text{–}30\text{ days}$ via computerized data feeds summarizing your recent repayments, card balances, and loan inquiries. **Corporate credit ratings** work completely differently. Consider **CRISIL's eight-grade Corporate Credit Rating (CCR) scale**, ordered from safest to already-defaulted:

$$
\text{AAA}, \; \text{AA}, \; \text{A}, \; \text{BBB}, \; \text{BB}, \; \text{B}, \; \text{C}, \; \text{D}
$$

(Agencies often refine these broad letters with fine steps called **notches**, appending "$+$" or "$-$" signs—for instance, $\text{BBB-}$ sits one notch below $\text{BBB}$—plus an "outlook" such as *Stable* or *Negative* indicating expected direction.) Unlike automated bureau scores, corporate ratings have **no rigid automated refresh cycle**. Human analyst teams examine audited financial statements, industry dynamics, macroeconomic conditions, management quality, and parent–subsidiary group structure, frequently holding direct meetings with company executives before a rating committee votes to publish a grade. Agencies do monitor firms internally and can trigger short or special reviews, place ratings on hold, or withdraw them after major **material events**—such as a sudden CEO or CFO resignation, a tax raid, regulatory enforcement action, or a large new debt issuance—yet formal upgrades and downgrades remain inherently infrequent, deliberate, and costly to issue.

Why do those slow-moving letters carry such enormous weight for banks? First, institutional investors and regulators draw a bright line right beneath $\text{BBB}$. Ratings of $\text{BBB}$ and above ($\text{AAA}$ down to $\text{BBB-}$) are termed **investment grade** (relatively low historical default risk, eligible for conservative pension funds and insurers). Ratings *below* $\text{BBB}$ ($\text{BB}$ down to $\text{C}$) are termed **sub-investment grade** or **speculative grade** (often nicknamed "high-yield" or "junk"), where historical default frequencies leap dramatically; $\text{D}$ signifies active default. Second, under the global **Basel regulatory frameworks** (the international banking rules that dictate how much loss-absorbing equity capital a bank must hold against unexpected losses so depositors stay protected), external agency ratings map directly into **risk weights**. To recall the simple mechanism: a bank multiplies each loan amount by its risk weight to compute **risk-weighted assets (RWAs)**, and holds capital as a required fraction of RWAs. For example, illustrative risk weights step up from $20\%$ for $\text{AAA}$, to $50\%$ for $\text{AA}$, to $100\%$ for $\text{BBB}$, and then jump sharply to $150\%$ for sub-investment-grade ratings below $\text{BBB}$—meaning a ₹$100$ crore loan to a speculative-grade borrower counts as ₹$150$ crore of risk-adjusted exposure and consumes $7.5\times$ as much capital as the exact same loan to an $\text{AAA}$ borrower (₹$20$ crore)! Because agency ratings lag sudden crises, any bank that waits passively for an official downgrade gets hit by a painful timing gap. Market prices close that gap.

> [!abstract] Definition: Market-Based Credit Risk Measures
> **Market-based measures of credit risk** are forward-looking creditworthiness signals extracted continuously from traded financial instruments. They act as a live scorecard reflecting the collective, real-time consensus of market participants as new earnings, industry, and macroeconomic information arrives.

### The Three Primary Market Signals

Risk managers monitor three distinct but interconnected financial markets so that early warning signs cannot slip through unnoticed:

1. **Corporate Bond Spreads:** To isolate credit risk from general economy-wide interest rates, analysts compare a corporate bond's annual yield against a **risk-free benchmark**—the yield on a government (sovereign) bond of the *same* maturity, backed by a government's taxing power and treated as virtually free of default risk. The difference between the two is the **credit spread**:
   $$
   \text{Credit Spread} = \text{Corporate Bond Yield} - \text{Risk-Free Government Bond Yield}
   $$
   Finance expresses spreads in **basis points (bps)**, where $1\text{ bp} = 0.01\% = 0.0001$, and therefore $100\text{ bps} = 1\% = 0.01$. Why invent basis points instead of just saying percent? To prevent lethal ambiguity! If a yield rises from $4\%$ to $5\%$, saying it "rose $1\%$" could mean a *relative* jump to $4.04\%$ or an *additive* jump to $5.00\%$; saying it "widened by $100\text{ bps}$" is universally unambiguous. For example, if a $5$-year government bond yields $7\%$ and a $5$-year corporate bond yields $10\%$, the corporate bond spread is $10\% - 7\% = 3\%$, or $300\text{ bps}$. A **widening** (increasing) spread means bond prices fell and investors now demand extra annual compensation for bearing credit risk. Bear in mind, however, that *bond spreads are impure signals*: they can also widen if a bond simply becomes hard to sell quickly (poor bond-market liquidity) or if overall investor sentiment turns gloomy. *(Note also that the word **spread** is heavily overloaded in finance: here it means a **credit spread**—yield gap over a risk-free rate; in market microstructure, a **bid–ask spread** is the gap between a dealer's buying and selling prices; and right below, a **CDS spread** is an annual credit-protection fee rate.)*
2. **Credit Default Swap (CDS) Spreads:** Think of a CDS (unpacked rigorously in Section 5.3) as a tradable, insurance-like contract on a specific borrower—called the **reference entity**. One party pays a recurring annual fee, quoted in basis points per year of the insured amount, called the **CDS spread**; in exchange, the other party agrees to cover the principal loss if the reference entity defaults. Because entering a CDS does not require putting up cash to fund the underlying bond and strips out bond-specific quirks like odd coupon sizes or scarce bond inventory, rising CDS spreads isolate *purer* credit risk and serve as a premier real-time distress barometer.
3. **Equity Market Signals:** Remember our priority ladder from the balance sheet—also called **seniority** (who gets paid first in bankruptcy). Lenders sit near the top and get repaid first; shareholders hold the **residual claim** at the very bottom of the capital structure and absorb the *very first rupee or dollar of losses*. Because equity holders are wiped out long before senior bondholders lose principal—and stock markets trade with far higher volume and speed than corporate bonds—a falling share price paired with surging stock volatility (either historical realized volatility or **implied volatility**, the forward-looking volatility forecast baked into traded stock-option prices) frequently sounds the earliest alarm, moving weeks or months ahead of bond spreads and formal agency downgrades. These are the exact signals that feed into structural models like Merton's.

### Extracting Implied Default Probabilities from Spreads

Watching a spread jump from $150\text{ bps}$ to $300\text{ bps}$ qualitatively shouts "danger," yet risk managers want a concrete annual default probability to compare directly against historical agency rates. How do we convert a basis-point spread into an implied $PD$?

Use a simple "fair-bet" break-even thought experiment (what quants call a **risk-neutral approximation**, assuming for a moment that investors care only about expected return and ignore time-value discounting). Suppose you buy a corporate bond with face value $\$1$ earning an extra annual yield equal to $\text{Spread}$ above a risk-free government bond. If the firm defaults during the year (which happens with annual probability $\text{Implied } PD$), you salvage only the **recovery rate** $R$ (say, $40\%$ of face value, or $\$0.40$), so you lose the complementary fraction $LGD = 1 - R$ (say, $60\%$, or $\$0.60$). Your *expected annual loss* per dollar invested is therefore $\text{Implied } PD \times (1 - R)$. For the risky bond to offer the same expected return as the safe government bond, the extra spread collected every year must exactly balance that expected annual loss:

$$
\text{Spread} \approx \text{Implied } PD \times (1 - R)
$$

Solving for $\text{Implied } PD$ gives our workhorse back-of-the-envelope credit triangle formula (which equally approximates the continuous annual hazard rate $\lambda$, since $PD(1) = 1 - e^{-\lambda} \approx \lambda$ for small intensities):

> [!theorem] Implied Default Probability from Credit Spreads
> Given an observed annual credit spread (expressed as a decimal, where $100\text{ bps} = 0.01$) and an assumed recovery rate $R$, the approximate market-implied annual probability of default (and implied hazard rate $\lambda$) is:
> $$
> \text{Implied } PD \approx \frac{\text{Spread}}{1 - R}
> $$

Check the mechanics of the numerator and denominator. Holding recovery fixed, doubling the **numerator** ($\text{Spread}$) doubles the implied default probability—investors would not demand twice the compensation unless perceived risk doubled. Holding the spread fixed, *raising* the assumed recovery rate $R$ shrinks the **denominator** ($LGD = 1 - R$), which *raises* the implied default probability! Wait—pause and check why that makes complete sense: if investors demand a $2\%$ extra yield even though they expect to lose *very little* when default occurs (say $R = 80\%$, so $LGD = 20\%$), then default must be priced as remarkably frequent ($0.02 / 0.20 = 10\%$ per year) to justify that $2\%$ extra yield; conversely, if recovery is expected to be $0\%$ ($LGD = 100\%$), just a $2\%$ chance of default justifies the exact same spread. *(A subtle terminology check: in the two examples below we deal with **senior unsecured** corporate bonds—"senior" means these lenders rank ahead of junior/subordinated creditors and shareholders in bankruptcy; "unsecured" means no specific physical collateral like a factory building is pledged solely to them, so their historical average recovery rate is conventionally benchmarked around $R = 40\%$.)*

Let us work through two examples: first a clean benchmark calculation, and then a vivid corporate monitoring case from the live review session showing how dramatically market-implied $PD$s can break away from an agency rating.

> [!example] Example: Computing Market-Implied PD from a Corporate Bond Spread
> A senior corporate bond trades at a credit spread of $200\text{ basis points}$ ($0.02$) over the risk-free benchmark. Assuming a standard recovery rate of $R = 40\%$ ($0.40$), estimate the bond's annual market-implied probability of default.

**Solution:**
First, translate the $40\%$ recovery rate into Loss Given Default—the percentage of exposure wiped out if the borrower defaults:
$$
LGD = 1 - R = 1 - 0.40 = 0.60
$$
Next, convert the $200\text{ bps}$ spread to decimal form ($200 / 10{,}000 = 0.02$, or $2\%$ per year) and divide by the loss severity $LGD$:
$$
\text{Implied } PD \approx \frac{0.02}{0.60} = 0.0333 \approx 3.33\% \text{ per year}
$$
In plain English, an investor facing a $60\%$ hit upon default needs a $3.33\%$ annual chance of default to break even on a $2\%$ annual extra yield. That gives an analyst an instant sanity check: the bond market is pricing this issuer as far riskier than a typical stable $\text{BBB}$ corporate peer. $\blacksquare$

Now let us combine this spread-inversion formula directly with our exponential multi-year hazard-rate formula from earlier in a realistic Indian corporate monitoring case.

> [!example] Example: Market vs. Agency Divergence — The Kaveri Steels Case
> Kaveri Steels carries a reaffirmed $\text{BBB-}$ (Stable) credit rating from CRISIL. Historical agency data places the $1$-year default rate for $\text{BBB}$-rated borrowers at $0.17\%$ (and $0.43\%$ in CRISIL's transition study). However, over the past quarter, Kaveri Steels' bond spread doubled from $150\text{ bps}$ to $300\text{ bps}$ ($0.03$) over the risk-free rate, and its share price fell by $35\%$. Assuming senior unsecured lenders expect a $40\%$ recovery rate ($R = 0.40$):
> 1. Compute the implied annual hazard rate $\lambda$.
> 2. Estimate the market-implied $1$-year and $5$-year cumulative default probabilities.
> 3. Compare the market-implied $1$-year $PD$ against the agency's historical $\text{BBB}$ default rate.

**Solution:**
1. **Implied Hazard Rate ($\lambda$):** With a live bond spread of $300\text{ bps} = 0.03$ and Loss Given Default $LGD = 1 - 0.40 = 0.60$:
   $$
   \lambda \approx \frac{0.03}{1 - 0.40} = \frac{0.03}{0.60} = 0.05 \quad (5\% \text{ per year})
   $$
   Intuitively, senior unsecured bondholders stand to lose $60\%$ of face value upon default and are demanding a $3\%$ annual extra yield over government bonds, which translates into a $5\%$ annualized default intensity.

2. **Multi-Horizon Implied Default Probabilities:** Plugging $\lambda = 0.05$ into the constant-hazard cumulative default formula $PD(t) = 1 - e^{-\lambda t}$ properly accounts for non-linear survival across time:
   $$
   \begin{aligned}
   PD(1) &= 1 - e^{-0.05 \times 1} \approx 1 - 0.9512 = 0.0488 \approx 4.88\% \\
   PD(5) &= 1 - e^{-0.05 \times 5} = 1 - e^{-0.25} \approx 1 - 0.7788 = 0.2212 \approx 22.1\%
   \end{aligned}
   $$
   Notice again how compounding trims the $5$-year probability to $22.1\%$ rather than the naive linear product $5 \times 5\% = 25\%$.

3. **Comparison with Agency Ratings:** Dividing the market-implied $1$-year default probability ($4.88\%$) by the two historical benchmarks reveals a glaring chasm:
   - Against the $0.17\%$ benchmark historical $\text{BBB}$ default rate: $4.88 / 0.17 \approx 28.7$—roughly **$28\times$** the agency benchmark rate.
   - Against CRISIL's $0.43\%$ empirical $\text{BBB}$ default rate: $4.88 / 0.43 \approx 11.35$—roughly **$11\text{–}12\times$** CRISIL's historical rate.

   Even though CRISIL reaffirmed a "Stable" outlook right at the edge of investment grade ($\text{BBB-}$), both the bond market (spread doubled) and the equity market (share price dropped $35\%$) are flashing acute perceived credit deterioration. $\blacksquare$

### Why Market-Implied PDs Systematically Exceed Historical PDs

Wait a second—staring at Kaveri Steels' market-implied $PD$ sitting $11\times$ to $28\times$ higher than its agency default rate should make any careful data scientist suspicious. Is the rating agency completely asleep at the wheel, or did our break-even formula sweep something important under the rug? In reality, even for perfectly calm, healthy companies, market-implied $PD$s are *always* substantially larger than real-world historical default frequencies!

The culprit is the difference between two probability measures familiar across quantitative finance: **physical probabilities** (often labeled $\mathbb{P}$), which measure how often firms *actually* go bankrupt in the real world according to historical frequencies, and **risk-neutral probabilities** (often labeled $\mathbb{Q}$), which are artificial probabilities *backed out of market prices* as if investors were completely indifferent to risk. Because real humans and pension funds are *not* indifferent to losing money—especially during recessions—they charge extra spread *on top of* pure actuarial expected loss. When our simple formula divides the *entire* observed spread by $1 - R$, it lumps all of those extra investor risk premia into the numerator and mislabels them as "default probability."

> [!note] Risk-Neutral vs. Physical Default Probabilities
> Market-implied default probabilities extracted from bond or CDS spreads are **risk-neutral** measures, which systematically overstate **physical (historical)** default probabilities. Why? Because the simple approximation $\text{Implied } PD \approx \text{Spread}/(1 - R)$ assumes the entire spread compensates only for expected default loss. In reality, real-world investors demand extra spread compensation for:
> - **Risk aversion and systematic risk:** Corporate defaults are not independent coin flips—they cluster during recessions, precisely when investors' stock portfolios, jobs, and incomes are already crashing (a direct echo of the correlation dynamics from Week 4). Investors therefore charge an extra premium for bearing correlated economic or sector-wide downturn risk.
> - **Liquidity risk:** Unlike major government bonds that can be sold in seconds for a tiny fee, corporate bonds trade infrequently. Investors demand an extra yield cushion for the cost of exiting a bond under pressure when everyone rushes for the door simultaneously and scarce buyers demand deep fire-sale discounts.
> - **Volatility and fear of sudden losses:** Short-term market sentiment, headline scares, and the asymmetric pain of sudden downside price jumps push demanded spreads even wider than long-run averages alone warrant.

### Multi-Signal Triangulation and Practical Limitations

Because live market prices mix genuine credit deterioration together with non-credit noise—such as temporary liquidity squeezes, forced fund selling, or panicked sentiment overreactions—seasoned risk managers never hit the panic button after seeing a single indicator twitch. Instead, they watch a **multi-signal dashboard** searching for *convergence* across separate asset classes:

- **Converging Distress (High-Confidence Warning):** If a borrower's corporate bond spread widens by $70\text{ bps}$, its CDS spread rises in lockstep, its stock price drops $12\%$, and equity volatility spikes at the same time (just like Kaveri Steels' simultaneous spread doubling and $35\%$ share drop above), three different investor groups are independently telling the exact same story of genuine credit stress. In response, the risk manager escalates the borrower onto an internal **watchlist** (a list of flagged accounts subjected to heightened monitoring and tighter credit limits), launches a deep fundamental balance-sheet review, and begins contingency planning (such as trimming exposure or buying protection).
- **Diverging Signals (Likely Technical Noise):** Conversely, if *only* the corporate bond spread widens while CDS spreads and share prices sit calmly unchanged, the move is probably driven by temporary bond-market illiquidity or technical selling (for instance, a single large mutual fund liquidating its holdings to meet customer withdrawals) rather than a decaying business.

A helpful analogy is to treat market-based measures as a **real-time smoke detector**: fast, loud, and sensitive enough to wake you up before the house burns down, occasionally tripped by burnt toast—which is why fundamental credit analysis and internal ratings act as the firefighter who walks into the kitchen to confirm whether there is an actual fire. Finally, note one unavoidable boundary condition that will pull us straight into Section 5.4 later in this week: market-based measures only exist when a borrower has **publicly traded securities**. They cannot be read off a screen for private family businesses, unlisted mid-market firms, startups, or everyday retail borrowers who have no traded bonds, CDS, or stock.

> [!summary] Key Takeaways — Approaches & Market-Based Measures
> - Structural models tie default to balance-sheet solvency ($V < D$); reduced-form models treat default as a random arrival driven by hazard rate $\lambda$, where $S(t) = e^{-\lambda t}$ and cumulative $PD(t) = 1 - e^{-\lambda t}$ accumulates non-linearly.
> - Bond spreads, CDS spreads, and equity signals update continuously and lead lagging agency ratings (which drive investment- vs. speculative-grade buckets and Basel risk weights), offering vital early warning.
> - $\text{Implied } PD \approx \text{Spread}/(1 - R)$ translates pricing into a quick risk-neutral default check, though it systematically exceeds physical $PD$ by embedding risk aversion, liquidity, and volatility premiums, so it must be triangulated across markets alongside fundamental analysis.

---

# 5.2 Credit Migration Models

Look closely at a hidden simplification we made in Section 5.1. When we modeled survival with $S(t) = e^{-\lambda t}$ under a constant hazard rate, we treated a borrower's universe as strictly **binary**—either alive and paying, or suddenly dead in default—and froze its annual default intensity $\lambda$ forever. Real corporate credit almost never works like a light switch. Borrowers rarely leap overnight from pristine financial health straight into bankruptcy; instead, they drift *gradually* across intermediate levels of credit quality. Moreover, every step *down* that ladder damages a lender immediately—raising required capital and reserves—even if no default ever happens.

To see why ignoring those intermediate steps misstates multi-year risk, suppose you are a senior credit officer approving a $\$1\text{ million}$, three-year corporate loan to an $\text{A}$-rated borrower whose one-year default probability is $2\%$. How do you estimate the probability that this borrower defaults before the three-year loan matures? If you naively assume a flat $2\%$ risk per year and multiply $2\% \times 3 = 6\%$, you make *two* mistakes: first, you add probabilities linearly without accounting for survival (just like our warning in Section 5.1); second, and even more fundamentally, you pretend that an $\text{A}$-rated company will remain $\text{A}$-rated throughout the loan's life. In truth, **credit quality is dynamic, not static**. Over three years, our borrower might enjoy a breakout year and climb to $\text{AA}$ (slashing its risk of later default), or it might get hit by a supply-chain shock and slide down to $\text{B}$ (dramatically *increasing* its chance of defaulting in Years $2$ and $3$). **Credit migration models** map every single one of those upgrade, downgrade, and default pathways systematically.

## Rating Transition Matrices

To capture how credit quality moves across hundreds or thousands of borrowers at once, external rating agencies (such as CRISIL, S&P, or Moody's) and banks' internal rating desks compress decades of historical rating movements into a single mathematical object you already know well from probability and stochastic processes: a discrete-state transition matrix.

> [!abstract] Definition: Credit Migration and Rating Transition Matrix
> **Credit migration** is the movement of a borrower's credit quality from one rating grade to another over time. A **rating transition matrix** $P$ is a square table whose $(i, j)$-th entry, $p_{ij}$, gives the conditional probability that a borrower starting a period (typically one year) in rating $i$ (row) ends the period in rating $j$ (column).

Building an empirical transition matrix from raw bank records requires no exotic math—just tracking a **cohort** (a fixed group of borrowers grouped by their rating on the same starting date). Imagine a bank following $10{,}000$ corporate loans distributed across eight rating classes ($\text{AAA}$ through $\text{D}$). Analysts cross-tabulate each borrower's Year $1$ starting rating (rows) against its Year $2$ ending rating (columns)—literally a pivot table of transition counts—and then divide every cell in a row by that row's starting cohort size. For a quick intuition check, if $500$ loans began the year rated $\text{A}$, and by year-end $450$ were still $\text{A}$, $40$ had slipped to $\text{B}$, and $10$ had defaulted ($\text{D}$), then row $\text{A}$'s empirical transition probabilities are simply $450/500 = 0.90$, $40/500 = 0.08$, and $10/500 = 0.02$.

### Anatomy and Structural Properties of a Transition Matrix

Conventionally, we order the rows and columns of $P$ from highest credit quality at the top-left ($\text{AAA}$) down to Default ($\text{D}$) at the bottom-right. Inspecting any real-world agency or bank transition matrix immediately reveals four defining structural properties:

1. **Row-Stochastic Property:** Because the rating grades (together with default $\text{D}$) are mutually exclusive and exhaustive, every single borrower alive at the start of the year *must* land in exactly one bucket by year-end. Every row therefore defines a valid discrete probability distribution summing to $1$:
   $$
   \sum_{j} p_{ij} = 1 \quad \text{for every starting rating } i
   $$
   *(Careful: columns do **not** have to sum to $1$—only rows do!)*
2. **Diagonal Dominance (Rating Stability):** The single largest entry in every row sits on the main diagonal ($p_{ii}$), which measures the probability of staying put in the same rating grade over one year. High diagonal entries show that credit ratings are "sticky." In CRISIL's empirical transition study, for instance, $\text{AA}$-rated borrowers stay $\text{AA}$ roughly $96.5\%$ of the time (with $2.28\%$ upgrading to $\text{AAA}$ and only $0.02\%$ defaulting in a single year), and merely $0.97\%$ of $\text{AAA}$ borrowers slip down to $\text{AA}$. However, this stickiness weakens markedly as you walk down the credit ladder—especially once a firm drops below **investment grade** ($\text{BBB}$, the threshold introduced in Section 5.1)—where speculative-grade borrowers jump between grades far more erratically and one-year default rates spike steeply.
3. **Off-Diagonal Entries and Downside Asymmetry:** Every entry off the main diagonal captures credit movement: entries to the *left* (above the diagonal) represent **upgrades** (improving to a stronger rating with lower default risk), entries to the *right* (below the diagonal) represent **downgrades** (deteriorating to a weaker rating with higher default risk), and the rightmost column reports the direct one-year probabilities of default ($p_{i,D}$). Across empirical studies worldwide, rating migration exhibits pronounced **structural downside asymmetry**: downgrades tend to happen *more frequently* and span *more notches at once* than upgrades, especially among weaker rating tiers. Good corporate reputations take years of steady profits to earn, whereas a single liquidity crunch or industry crash can trigger a multi-notch collapse in months—making migration tracking vital for downside risk management.
4. **Default as an Absorbing State:** The very bottom row represents Default ($\text{D}$) and takes the form $[0, 0, \dots, 0, 1]$, meaning $p_{DD} = 1$ and $p_{Dj} = 0$ for every non-default rating $j \neq D$. Once a borrower falls into default, it cannot climb back out inside the model's horizon. In the real world, a subset of defaulted corporations eventually undergo **restructuring** (renegotiating debt terms or wiping out old shares in bankruptcy court) and re-emerge as restructured entities; nonetheless, modelling $\text{D}$ as an absorbing state is a standard, conservative convention because the *original* loan contract has failed and treating $\text{D}$ as permanent cleanly ensures cumulative default probabilities never shrink over longer horizons.

### Extending to Multi-Year Horizons via Matrix Multiplication

Suppose an empirical table gives us the *one-year* transition matrix $P$, and we need to evaluate a two-year, five-year, or thirty-year horizon—for instance, a $5$-year corporate bond or a $30$-year **mortgage** (a long-term loan secured against residential or commercial real estate). Drawing a branching probability tree across eight ratings over five years would explode into $8^5 = 32{,}768$ branches! Thankfully, linear algebra handles every single path in one stroke.

Consider a borrower starting in rating $i$ at Year $0$ and ending in rating $j$ at Year $2$. At the end of Year $1$, the borrower must pass through *some* intermediate state $k$ (which could be $i$ itself, an upgraded grade, a downgraded grade, or even $\text{D}$). Assuming Year $2$'s step probability depends only on the intermediate grade $k$ and uses the same transition table $P$, the joint probability of the specific two-year path $i \to k \to j$ is $p_{ik} p_{kj}$. Because the intermediate states $k$ are mutually exclusive, the law of total probability lets us sum across all $k$:
$$
p_{ij}^{(2)} = \sum_{k} p_{ik} p_{kj}
$$
If you recognize that sum-of-products formula immediately, you should: it is literally the $(i, j)$-th entry of the **matrix product** $P \times P = P^2$ (the discrete-time Chapman–Kolmogorov equation!). Repeating the exact same argument $n$ times collapses millions of multi-year migration paths into a single matrix power.

> [!theorem] Multi-Year Transition Probabilities (Homogeneous Markov Chain)
> Under a homogeneous Markov chain, the $n$-year rating transition matrix $P^{(n)}$ is obtained by multiplying the one-year transition matrix $P$ by itself $n$ times:
> $$
> P^{(2)} = P \times P = P^2, \qquad P^{(n)} = \underbrace{P \times P \times \dots \times P}_{n \text{ times}} = P^n
> $$

Here, the superscript $(n)$ denotes the $n$-year transition matrix whose $(i, j)$-th entry $p_{ij}^{(n)}$ is the cumulative probability that a borrower starting in grade $i$ at Year $0$ occupies grade $j$ at the end of Year $n$. Because $\text{D}$ is an absorbing state, the rightmost column of $P^n$ directly gives the **$n$-year cumulative probability of default** for every starting grade—automatically capturing both borrowers who defaulted straight away in Year $1$ and those who slid gradually down the ladder before defaulting in Year $n$.

Raising $P$ to the $n$-th power is effortlessly scalable in software, whether $n = 5$ or $n = 30$. Yet before trusting $P^n$ blindly in a risk committee meeting, every analyst must remember the two idealized assumptions baked into that neat formula—and recognize how real credit markets violate both of them.

> [!warning] Homogeneous Markov Chain Assumptions and Real-World Breakdowns
> Computing $P^{(n)} = P^n$ assumes credit migration follows a **homogeneous Markov chain**, which requires:
> 1. **Stationarity (Time-Homogeneity):** The exact same one-year transition matrix $P$ governs every future year regardless of economic conditions. In reality, transition probabilities shift dramatically across the business cycle: downgrade and default probabilities shrink during economic booms and surge sharply during recessions.
> 2. **Memorylessness (Markov Property):** Next year's transition probabilities depend *solely* on today's rating, completely ignoring the path the borrower took to get there. Empirically, credit markets frequently exhibit **rating momentum** (serial correlation in downgrades): a struggling firm that was *just downgraded* from $\text{BBB}$ to $\text{B}$ faces a noticeably higher chance of further downgrades or default next year than a steady firm that has sat comfortably at $\text{B}$ for five years.

Let us see how path enumeration and matrix multiplication mirror each other on a concrete three-state credit matrix, and then put that very same matrix to work projecting an entire bank loan book forward by one year.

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
First do a quick sanity check on $P$: every row sums to $1$ ($0.90 + 0.08 + 0.02 = 1.00$; $0.05 + 0.85 + 0.10 = 1.00$; $0 + 0 + 1 = 1.00$), the diagonal entries dominate ($0.90$, $0.85$, $1.00$), Rating $\text{B}$ is less sticky and five times more default-prone than Rating $\text{A}$ ($10\%$ vs. $2\%$), downgrades from $\text{A}$ ($8\%$) exceed upgrades from $\text{B}$ ($5\%$), and $\text{D}$ is absorbing.

Now we trace every mutually exclusive two-step pathway starting in Rating $\text{A}$ (Year $0$) and finishing in Default $\text{D}$ (Year $2$). Algebraically, this is the exact dot product of Row $\text{A}$ ($[0.90, \, 0.08, \, 0.02]$) and Column $\text{D}$ ($[0.02, \, 0.10, \, 1.00]^\top$) in $P^2 = P \times P$:

1. **Path $1$ ($\text{A} \to \text{A} \to \text{D}$):** Hold steady at $\text{A}$ through Year $1$, then default directly from $\text{A}$ during Year $2$:
   $$
   0.90 \times 0.02 = 0.018
   $$
2. **Path $2$ ($\text{A} \to \text{B} \to \text{D}$):** Suffer a downgrade to $\text{B}$ during Year $1$, exposing the lender to $\text{B}$'s much steeper $10\%$ default rate in Year $2$:
   $$
   0.08 \times 0.10 = 0.008
   $$
3. **Path $3$ ($\text{A} \to \text{D} \to \text{D}$):** Default directly in Year $1$ and remain permanently absorbed in $\text{D}$ through Year $2$:
   $$
   0.02 \times 1.00 = 0.020
   $$

Adding all three mutually exclusive paths yields:
$$
\begin{aligned}
P^2(\text{A} \to \text{D}) &= (0.90 \times 0.02) + (0.08 \times 0.10) + (0.02 \times 1.00) \\
&= 0.018 + 0.008 + 0.020 = 0.046 = 4.6\%
\end{aligned}
$$
Pause and compare this against a naive flat-rate calculation! Under a constant $2\%$ annual rate *without* migration, the two-year default probability would be $0.020 + 0.018 = 3.8\%$ (or $4.0\%$ if someone naively doubled $2\%$). Here, $P^2(\text{A} \to \text{D}) = 4.6\%$ is *more than double* the $2\%$ one-year rate, precisely because the indirect downgrade pathway ($\text{A} \to \text{B} \to \text{D}$) injects an extra $0.8\%$ of hidden default risk! $\blacksquare$

What works for a single borrower scales cleanly to an entire loan portfolio via vector–matrix multiplication. Note one bit of banking vocabulary before reading the next example: **performing borrowers** are active borrowers currently in good standing (not yet in default $\text{D}$), as opposed to borrowers already sitting in default.

> [!example] Example: One-Year Portfolio Distribution Projection
> Using the same one-year transition matrix $P$ from the previous example, suppose a commercial bank currently holds $1{,}000$ borrowers rated $\text{A}$, $500$ borrowers rated $\text{B}$ ($1{,}500$ performing borrowers in total), and $100$ borrowers already in Default ($\text{D}$). Project the number of borrowers in each state after one year and compute the aggregate one-year default rate of the performing portfolio.

**Solution:**
Because $P$ is **row-stochastic**, we represent the starting portfolio as a *row* vector $\mathbf{v}_0 = [1{,}000, \, 500, \, 100]$ and multiply on the *right* by $P$ ($\mathbf{v}_1 = \mathbf{v}_0 P$). Intuitively, each starting group splits along its corresponding row of $P$:

- **Outgoing from Rating $\text{A}$ ($1{,}000$ borrowers):** $900$ stay in $\text{A}$ ($1{,}000 \times 0.90$), $80$ downgrade to $\text{B}$ ($1{,}000 \times 0.08$), and $20$ default into $\text{D}$ ($1{,}000 \times 0.02$).
- **Outgoing from Rating $\text{B}$ ($500$ borrowers):** $25$ upgrade to $\text{A}$ ($500 \times 0.05$), $425$ stay in $\text{B}$ ($500 \times 0.85$), and $50$ default into $\text{D}$ ($500 \times 0.10$).
- **Outgoing from Default $\text{D}$ ($100$ borrowers):** all $100$ remain absorbed in $\text{D}$ ($100 \times 1.00$).

Now gather all incoming flows landing in each ending column at the close of Year $1$:
$$
\begin{aligned}
\text{Ending } \text{A} &= 900 + 25 = 925 \\
\text{Ending } \text{B} &= 80 + 425 = 505 \\
\text{Ending } \text{D} &= 20 + 50 + 100 = 170
\end{aligned}
$$
Quick conservation check: $925 + 505 + 170 = 1{,}600$, matching the starting total of $1{,}000 + 500 + 100 = 1{,}600$ borrowers.

Finally, watch the denominator carefully when computing the *one-year default rate of the performing portfolio*. The $100$ borrowers already in $\text{D}$ at Year $0$ cannot default "again." Out of the $1{,}500$ initially performing borrowers, $20$ (from $\text{A}$) $+ 50$ (from $\text{B}$) $= 70$ newly default during the year, giving:
$$
\frac{70}{1{,}500} \approx 0.0467 \approx 4.7\%
$$
This exact vector–matrix projection machinery sits underneath bank-wide forecasting for **Basel regulatory capital buffers** (absorbing unexpected losses) and **IFRS 9 lifetime expected credit loss provisioning** (reserving early for anticipated defaults). $\blacksquare$

## Migration Probabilities and Portfolio Implications

A single company sliding one notch down the rating scale rarely keeps a Chief Risk Officer awake at night. What threatens a bank's solvency is **portfolio-level migration**—when hundreds of downgrades accumulate across rating buckets or sweep across an entire industry simultaneously. Imagine managing $1{,}000$ investment-grade borrowers where just $10\%$ ($100$ companies) get downgraded into speculative grade over the coming year. Even if *not a single borrower misses an interest payment or defaults*, the financial health of the loan portfolio has fundamentally weakened—and the bank feels the monetary sting *immediately*.

### Why Portfolio Migration Matters Immediately

How can a mere letter-grade change hurt a bank *before* one dollar of cash goes unpaid? It pulls three powerful institutional levers right away:

1. **Regulatory Capital (Basel Frameworks):** Recall from Section 5.1 that under Basel **risk-weighted asset (RWA)** rules, every rating bucket carries a mandatory risk weight. When loans get downgraded, they jump immediately into heavier risk-weight buckets (say, from $100\%$ at $\text{BBB}$ to $150\%$ below $\text{BBB}$), inflating total RWAs overnight. Regulators then force the bank to lock up *more* expensive equity capital against unexpected losses (conversely, upgrades reduce RWAs and free up capital to make new profitable loans). Forecasting migration trends is therefore indispensable for multi-year capital planning.
2. **Accounting Provisions (IFRS 9 / ECL):** To avoid banks pretending risky loans are worth $100$ cents on the dollar until the exact day of bankruptcy, the international accounting rule **IFRS 9** enforces an **Expected Credit Loss (ECL)** framework. A **loan-loss provision** is an upfront expense deducted from the bank's *current* accounting profit and set aside in a balance-sheet reserve cushion to cover anticipated credit losses. Under IFRS 9, when a borrower suffers a meaningful downgrade, its expected credit risk jumps—often pushing it from a modest short-term reserve to a full probability-weighted **lifetime expected loss**—forcing the bank to book higher provisions and report lower profits *immediately*.
3. **Commercial Loan Pricing:** When a bank quotes an interest rate on a new five-year corporate loan or buys a new corporate bond, the credit spread cannot cover *only* the borrower's current one-year default probability. If the borrower is likely to migrate downward in Years $2$ or $3$, that future downgrade will force the bank to hold more regulatory capital, record larger provisions, and—for tradable bonds—suffer an immediate market-price drop as the market demands a wider yield spread. Consequently, instruments more exposed to downward migration must carry wider upfront spreads to stay genuinely profitable over their full life.

### Quantifying Portfolio Expected Loss

To put an exact currency tag on the pain of downgrades across a portfolio split into rating buckets $i = 1, 2, \dots, m$, we compute each bucket's Week 4 Expected Loss ($EL_i = EAD_i \times PD_i \times LGD_i$) and add them up. Thanks to the linearity of mathematical expectation, Expected Loss adds cleanly straight across buckets *even when borrowers are correlated* (unlike **Unexpected Loss** from Week 4, which depends critically on default correlations).

> [!theorem] Portfolio Expected Loss
> For a credit portfolio partitioned into rating buckets $i = 1, 2, \dots, m$, total Portfolio Expected Loss is the sum of each bucket's Exposure at Default ($EAD_i$), Probability of Default ($PD_i$), and Loss Given Default ($LGD_i$):
> $$
> EL_{\text{portfolio}} = \sum_{i} EAD_i \times PD_i \times LGD_i
> $$

Here, $EAD_i$ is the total currency exposure sitting in rating bucket $i$, $PD_i$ is that bucket's one-year probability of default (as a decimal), and $LGD_i$ is the expected fraction of exposure lost if a borrower in bucket $i$ defaults. The moment downward migration shifts exposure $\Delta EAD$ out of a low-$PD$ bucket into a high-$PD$ bucket, $EL_{\text{portfolio}}$ ticks upward immediately by $\Delta EAD \times (PD_{\text{new}} - PD_{\text{old}}) \times LGD$. Let us verify this directly with numbers.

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
1. **Baseline Portfolio Expected Loss:** Multiply $EAD_i \times PD_i \times LGD_i$ inside each rating bucket and sum across all three:
   $$
   \begin{aligned}
   EL_A &= 500 \times 0.01 \times 0.45 = 2.25 \\
   EL_B &= 300 \times 0.03 \times 0.45 = 4.05 \\
   EL_C &= 200 \times 0.08 \times 0.45 = 7.20 \\
   EL_{\text{portfolio}} &= 2.25 + 4.05 + 7.20 = 13.50
   \end{aligned}
   $$
   Notice how concentrated baseline losses already are: Bucket $\text{C}$ holds only $20\%$ of total exposure ($200$ out of $1{,}000$), yet drives more than half of total expected loss ($7.20$ out of $13.50$, or $53.3\%$).

2. **Impact of $50$ Units Migrating from $\text{A}$ to $\text{B}$:**
   Bucket $\text{A}$ shrinks to $EAD_A = 500 - 50 = 450$, while Bucket $\text{B}$ expands to $EAD_B = 300 + 50 = 350$. For those $50$ downgraded units alone, expected loss *triples* from $50 \times 0.01 \times 0.45 = 0.225$ to $50 \times 0.03 \times 0.45 = 0.675$—a net jump of $+0.45$ units (equivalently, $\Delta EAD \times \Delta PD \times LGD = 50 \times (0.03 - 0.01) \times 0.45 = 0.45$). Recalculating bucket by bucket confirms:
   $$
   \begin{aligned}
   EL'_A &= 450 \times 0.01 \times 0.45 = 2.025 \\
   EL'_B &= 350 \times 0.03 \times 0.45 = 4.725 \\
   EL'_C &= 200 \times 0.08 \times 0.45 = 7.200 \\
   EL'_{\text{portfolio}} &= 2.025 + 4.725 + 7.200 = 13.95
   \end{aligned}
   $$
   That $+0.45$ increase is the direct, quantifiable currency cost of migration—forcing the bank to book extra accounting provisions immediately even though zero borrowers have defaulted.

3. **Full Bucket $\text{A}$ Downgrade to Bucket $\text{B}$'s $PD$ ($3\%$):**
   If a systemic downgrade pushes the entire $500$-unit Bucket $\text{A}$ cohort from a $1\%$ to a $3\%$ $PD$, its expected loss contribution triples from $2.25$ to:
   $$
   EL''_A = 500 \times 0.03 \times 0.45 = 6.75
   $$
   lifting total portfolio expected loss by $+4.50$ units (a full one-third jump!) to $6.75 + 4.05 + 7.20 = 18.00$. $\blacksquare$

### Expected Rating Drift Over Multiple Periods

What happens when we apply a transition matrix to that starting portfolio *repeatedly*, year after year? Because default $\text{D}$ acts like a one-way drain at the bottom of the matrix—and downgrades empirically outweigh upgrades—a closed cohort of loans experiences **expected rating drift**: the steady, compounding erosion of average credit quality over multi-year horizons.

Consider an illustrative multi-year projection starting from our baseline book of $500$ units in $\text{A}$, $300$ in $\text{B}$, $200$ in $\text{C}$, and $0$ in $\text{D}$. Suppose Bucket $\text{A}$ retains $80\%$ of its exposure each year while receiving $15\%$ upgrades from Bucket $\text{B}$ (and zero direct upgrades from $\text{C}$ or $\text{D}$). After Year $1$, Bucket $\text{A}$ shrinks from $500$ to $0.80(500) + 0.15(300) = 445$ units, with $280$ units in $\text{B}$, $175$ in $\text{C}$, and $60$ units migrating into Default $\text{D}$. Applying the same transition matrix a second time erodes Bucket $\text{A}$ even further to $0.80(445) + 0.15(280) = 398$ units, with $275.5$ in $\text{B}$, $174$ in $\text{C}$, and cumulative defaults nearly doubling to $112.5$ units. Notice the big operational lesson: small, seemingly harmless annual downward migrations compound relentlessly over multi-year loans. A static single-period snapshot wildly underestimates long-run loss build-up, which is why banks must build loss reserves *ahead* of realized defaults rather than reacting afterward. *(Note for careful arithmetic checkers: in this illustrative source projection, the reported Year $1$ buckets sum to $445 + 280 + 175 + 60 = 960$ and the Year $2$ buckets likewise sum to $398 + 275.5 + 174 + 112.5 = 960$, rather than the starting $1{,}000$—reflecting a $40$-unit runoff/exit or arithmetic discrepancy between Year $0$ and Year $1$ in the lecture slide while remaining strictly conserved at $960$ from Year $1$ to Year $2$. The core mechanism of compounding drift from $\text{A}$ down into $\text{D}$ holds identically.)*

### Concentration Risk, Correlated Migration, and Stress Testing

There is one last layer connecting Section 5.2 directly back to Week 4's advanced portfolio risk lessons. Every matrix multiplication above computed *expected* (average) migrations, implicitly assuming borrowers flip their transition coins independently of one another. In a real economic storm—a nationwide recession, surging interest rates, or an industry-wide freight crash hammering every logistics company together—borrowers do *not* move independently. Instead, they experience **correlated migration**: a synchronized, cascading wave of simultaneous downgrades across dozens or hundreds of exposures.

A bank suffering from **concentration risk** (packing too much of its loan book into a single industry, geographic region, or cluster of already-weak rating grades) is acutely exposed to correlated migration: one adverse macro shock can replicate Part 3 of the example above overnight, downgrading an entire rating bucket at once. The bank's classic first line of defense is **diversification**—deliberately spreading lending across distinct sectors and regions whose economic fortunes do not collapse together, so downgrades in one struggling industry are offset by steady ratings or upgrades in healthier ones.

Because a calm, long-run historical average matrix hides what happens during those synchronized downturns, risk teams routinely run **stress testing using stressed transition matrices**. The idea is wonderfully concrete: analysts replace the normal one-year matrix $P$ with a deliberately harsh downturn matrix $P_{\text{stress}}$ in which downgrade and default probabilities are pushed sharply upward (for example, *doubling* normal downgrade rates) while upgrade and stay probabilities are pared back so every row still sums to $1$. Projecting $\mathbf{v}_0 P_{\text{stress}}^n$ lets the Chief Risk Officer watch how fast regulatory capital buffers would drain in a severe recession—while there is still time to act.

Finally, because economic regimes evolve and yesterday's average transition matrix may grow dangerously stale right before a crisis, migration models can never be "set and forgotten." They require **periodic recalibration** using fresh rating-transition data and must sit inside a continuous **four-step dynamic risk decision loop**:

1. **Assess** current portfolio rating composition and compute baseline Portfolio Expected Loss.
2. **Forecast** forward multi-period rating distributions (capturing expected rating drift).
3. **Stress-test** the portfolio with stressed transition matrices to expose hidden sector or grade concentration vulnerabilities.
4. **Act proactively** by adjusting commercial loan pricing (wider spreads), topping up accounting provisions, and strengthening capital buffers *before* defaults materialize.

> [!summary] Key Takeaways — Credit Migration Models
> - Rating transition matrices exhibit row-stochasticity ($\sum_j p_{ij} = 1$), diagonal dominance (rating stability that fades below $\text{BBB}$), downside asymmetry, and an absorbing default state ($p_{DD} = 1$).
> - Multi-year transition matrices ($P^n$) automate path enumeration under homogeneous Markov chain assumptions (stationarity and memorylessness, violated respectively by business cycles and rating momentum).
> - Portfolio Expected Loss ($EL_{\text{portfolio}} = \sum_i EAD_i \times PD_i \times LGD_i$) rises immediately upon downgrades—before any default occurs—driving Basel capital, IFRS 9 provisions, and loan pricing; stressed matrices, periodic recalibration, and diversification guard against correlated sector migration.

---

# 5.3 Option Pricing and Credit Derivatives

Pause for a moment to see how our story fits together. In Section 5.1, we introduced the broad difference between structural and reduced-form credit models and extracted rough hazard rates from corporate spreads. In Section 5.2, we tracked multi-year credit journeys using discrete agency transition matrices—yet as our Kaveri Steels case reminded us, external rating grades lag fast-moving crises. Now we open the mathematical hood of **both** market-based pillars. First, we develop **Robert Merton's structural option-pricing model**, translating live stock-market information into a continuous, forward-looking probability of default. Second, once a bank *measures* rising credit risk on a borrower, it needs a tool to *act* on it—so we examine **Credit Default Swaps (CDS)**, the flagship credit derivative designed to isolate, price, and transfer default risk without ever selling the underlying loan or bond.

## The Merton Structural Model: Firm Value as an Option

Before the 1970s, lenders judged corporate solvency almost entirely with backward-looking accounting ratios—such as leverage ratios (debt divided by assets or equity), liquidity ratios (short-term cash divided by bills coming due), or the **Altman Z-score** (a classic weighted combination of five quarterly balance-sheet and income-statement ratios built to flag bankruptcy risk). Because audited financial statements arrive only quarterly, those indicators often flash red only when a company is already tumbling over the cliff.

Then came one of the most elegant breakthroughs in all of mathematical finance. In 1973, **Fischer Black** and **Myron Scholes** published their Nobel-winning formula for pricing stock options. Just one year later, in 1974, **Robert Merton** realized that a leveraged corporation's balance sheet *is* an option contract in disguise—meaning the exact same Black–Scholes equation can transform real-time equity prices and volatility into a dynamic, forward-looking probability of default.

### Equity as a Call Option and Debt as a Short Put

If you have never worked with financial options before, take sixty seconds right here to build their exact payoff mechanics from scratch—every piece of Merton's model drops straight out of two elementary functions, $\max(x, 0)$ and $\min(x, y)$.

A **derivative** is simply a financial contract whose value is *derived* mathematically from the price of some underlying asset $S$ (such as a share of stock, a government bond, or—in a moment—an entire firm's operating assets). A **European option** is a specific derivative contract with two fixed numbers written on it: a pre-agreed **strike price** (or exercise price) $K$, and a future **expiration date** (maturity) $T$. *(Do not let the word "European" fool you—it has nothing to do with geography; it merely specifies that the option can be exercised **only** on expiration date $T$, rather than early.)* Before writing down the payoffs, note two overloaded finance labels: **long** and **short**. For ordinary stocks, going *long* means buying and owning shares (benefiting if the price rises), whereas in options trading, **long** means the *buyer/holder* who pays an upfront fee (called the **premium**) to acquire a *right without an obligation*, and **short** means the *seller/writer* who pockets that upfront premium today in return for bearing the *obligation* to obey the buyer's decision at maturity $T$.

Options come in exactly two flavors—**calls** and **puts**:

- **Call Option (Right to *Buy* at $K$):** Suppose you hold a *long* European call option giving you the right to buy a share at strike price $K = \$80$ on date $T$. If the share's market price lands at $S_T = \$110$, you happily exercise your right: buy the share for $\$80$, immediately worth $\$110$, collecting a terminal payoff of $\$110 - \$80 = \$30$. If instead the share falls to $S_T = \$60$, nobody would willingly pay $\$80$ for something available on the market for $\$60$, so you walk away and let the option expire worth $\$0$. Putting both cases together:
  $$
  \text{Long Call Payoff at } T = \max(S_T - K, \, 0)
  $$
- **Put Option (Right to *Sell* at $K$):** Now reverse the direction. Suppose you hold a *long* European put option giving you the right to *sell* a share at strike price $K = \$80$ on date $T$. If the share rises to $S_T = \$110$, you skip the option (why sell for $\$80$ when buyers pay $\$110$?) and receive $\$0$. If the share crashes to $S_T = \$60$, you exercise your right to sell a $\$60$ asset for $\$80$, pocketing $\$80 - \$60 = \$20$. Thus:
  $$
  \text{Long Put Payoff at } T = \max(K - S_T, \, 0)
  $$
  Now stand in the shoes of the person on the *opposite side* of that put contract—the **short put** holder (the seller who wrote that insurance-like right to sell). Whatever the buyer gains, the seller loses! So when $S_T = \$110$, the short put pays $\$0$; when $S_T = \$60$, the short put is forced to buy a $\$60$ share for $\$80$, suffering a payoff of $-\$20$:
  $$
  \text{Short Put Payoff at } T = -\max(K - S_T, \, 0)
  $$

Now watch Merton's magic trick. Strip a corporation down to its purest form: it is financed solely by **equity** (shareholders) and a single **zero-coupon debt** issue (a bond that makes *no* periodic coupon interest payments along the way—just one lump-sum **face value** $D$ due at maturity $T$). Between today ($t = 0$) and maturity ($t = T$), the market value of the firm's underlying operating assets fluctuates randomly, ending at some unknown value $V_T$.

First ask: **what do shareholders ($E_T$) walk away with at time $T$?** Remember that debt is a fixed legal claim paid strictly first, whereas equity is the residual claim at the bottom of the ladder:

- **Solvency ($V_T > D$):** Creditors receive their exact fixed face value $D$, and shareholders keep every remaining dollar of surplus, $V_T - D$.
- **Default ($V_T \le D$):** The firm's assets cannot cover its debt. Shielded by **limited liability** (as introduced in Section 5.1, creditors can seize company assets but cannot seize shareholders' personal homes or bank accounts), shareholders rationally hand over the keys and receive $0$.

Combine both branches into a single expression:
$$
E_T = \max(V_T - D, \, 0)
$$
Compare that line-by-line against $\max(S_T - K, \, 0)$ right above. It is **mathematically identical**! Shareholders effectively own a long European call option on the firm's assets $V$, with strike price $D$ and expiration $T$.

Next ask: **what do debt holders / bondholders ($B_T$) walk away with at time $T$?**

- **Solvency ($V_T > D$):** No matter how wildly successful the company becomes, bondholders' payout is strictly capped at their promised face value $D$.
- **Default ($V_T \le D$):** Shareholders walk away, and bondholders seize whatever the firm's remaining assets are worth, namely $V_T$—absorbing a loss equal to $D - V_T$.

Combine both branches: $B_T = \min(V_T, \, D)$. Now apply the neat algebraic identity $\min(V_T, \, D) = D - \max(D - V_T, \, 0)$. Read the two terms on the right side in plain English: $D$ is the guaranteed payoff of a **risk-free zero-coupon bond** paying $D$ in *every* state of the world, and $-\max(D - V_T, \, 0)$ is the payoff of a **short European put option** on the firm's assets with strike $D$!

Let us run a quick concrete numerical intuition check with debt face value $D = K = \$80$ across four possible terminal asset values $V_T$ to verify every single number—and check that the slices always sum back to the whole pie ($E_T + B_T = V_T$):

| Terminal Asset Value ($V_T$) | Outcome | Equity $E_T = \max(V_T - 80, \, 0)$ *(Long Call)* | Risk-Free Debt ($D = 80$) | Short Put $-\max(80 - V_T, \, 0)$ | Risky Debt $B_T = \min(V_T, \, 80)$ *(Risk-Free + Short Put)* | Check: $E_T + B_T$ |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| $\$50$ | Default ($V_T \le D$) | $\$0$ | $\$80$ | $-\$30$ | $\$50$ | $\$50$ |
| $\$80$ | At Barrier ($V_T = D$) | $\$0$ | $\$80$ | $\$0$ | $\$80$ | $\$80$ |
| $\$100$ | Solvent ($V_T > D$) | $\$20$ | $\$80$ | $\$0$ | $\$80$ | $\$100$ |
| $\$120$ | Solvent ($V_T > D$) | $\$40$ | $\$80$ | $\$0$ | $\$80$ | $\$120$ |

Every single row checks out identically (and if you have ever heard of **put–call parity** in finance, $V_T = E_T + B_T = \text{Call}_T + D - \text{Put}_T$ is literally put–call parity written on a corporate balance sheet!). We can now state Merton's core definition formally.

> [!abstract] Definition: Merton Option-Theoretic View of the Firm
> In the **Merton model**:
> - **Equity holders** effectively hold a **long European call option** on the firm's assets $V$, with a strike price equal to the face value of debt $D$ and expiration equal to debt maturity $T$.
> - **Debt holders (bondholders)** effectively hold risk-free debt of face value $D$ combined with a **short European put option** on the firm's assets at strike $D$, receiving $\min(V_T, D) = D - \max(D - V_T, 0)$.

Pause and savor the economic intuition hidden inside the bondholders' row. Because lending to a limited-liability corporation means creditors have effectively *sold* shareholders the right to walk away (a put option on the firm's assets), creditors inherit the entire downside tail whenever $V_T < D$. Naturally, bondholders refuse to give that valuable put option away for free: today's price of the risky bond equals the price of a safe government bond *minus* the upfront market premium of that put option. Because a lower bond price mechanically implies a higher yield (Section 5.1), the **credit spread** bondholders demand over the risk-free rate is economically nothing other than the fair premium for their short put position!

### Model Inputs, Distance to Default, and Implied PD

Once we know default occurs if and only if $V_T \le D$—equivalently, if and only if the shareholders' call option expires unexercised ("out of the money")—we only need five parameters to compute the probability of default using Black–Scholes machinery:

1. $V_0$: **current market value of the firm's assets** (total economic value of the entire business today—debt plus equity combined).
2. $\sigma$: **annual volatility of the firm's asset value** (annualized standard deviation of continuously compounded asset returns; higher $\sigma$ means wider random swings in business value).
3. $D$: **face value of the firm's debt** (the promised lump-sum repayment acting as both the *default point* and the option's *strike price*).
4. $T$: **time to debt maturity** (measured in years, e.g., $T = 1$ for a one-year obligation).
5. $r$: **risk-free interest rate** (annualized continuously compounded yield on a matching-maturity default-free government bond, capturing the baseline **time value of money**—the principle that $\$1$ today grows to $\$e^{rT}$ in $T$ years, or conversely, $\$1$ received at time $T$ is discounted back to a present value of $\$e^{-rT}$ today).

Following Black and Scholes, Merton assumes the firm's random asset value $V_T$ follows a **log-normal distribution** (meaning its natural logarithm $\ln V_T$ is normally distributed). Why log-normal rather than plain normal? Because asset values compound multiplicatively through percentage shocks and can never turn negative—a factory can drop to zero, not $-\$50\text{ million}$. Specifically, under the **risk-neutral pricing distribution** (where expected asset growth equals the risk-free rate $r$), log terminal asset value satisfies:
$$
\ln V_T \sim \mathcal{N}\!\left(\ln V_0 + \left(r - \frac{1}{2}\sigma^2\right)T, \; \sigma^2 T\right)
$$
*(If you wonder where the $-\frac{1}{2}\sigma^2$ subtraction comes from, it is the classic Itô's lemma / Jensen's inequality "volatility drag" linking arithmetic average returns to compounded median log returns: gaining $+50\%$ one year and losing $-50\%$ the next averages $0\%$ arithmetically, yet leaves you at $1.5 \times 0.5 = 0.75$—strictly down $25\%$!)* Because taking the natural logarithm is strictly increasing, the default probability $\mathbb{P}(V_T \le D)$ equals $\mathbb{P}(\ln V_T \le \ln D)$. Subtracting the mean $\ln V_0 + \left(r - \frac{1}{2}\sigma^2\right)T$ and dividing by the standard deviation $\sigma\sqrt{T}$ turns that inequality directly into a standard normal $z$-score! That produces the celebrated Black–Scholes–Merton formulas for $d_1$, $d_2$, and $PD$.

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

Unpack every piece of those three fractions so nothing feels like a black box:

- **$\ln(V_0 / D)$ (Initial Solvency Cushion):** The logarithmic distance separating current asset value $V_0$ from the debt wall $D$. Whenever $V_0 > D$, this ratio exceeds $1$ so its log is positive; as debt climbs closer to asset value, $\ln(V_0 / D)$ collapses toward $0$.
- **$\left(r + \frac{1}{2}\sigma^2\right)T$ and $\left(r - \frac{1}{2}\sigma^2\right)T$ (Horizon Drift Adjustment):** Adjusts the starting cushion for expected asset growth over $T$ years. In $d_1$ (whose standard normal value $N(d_1)$ represents the call option's hedge sensitivity, *delta*, inside the full Black–Scholes equity valuation formula), the sign is $+\frac{1}{2}\sigma^2$; subtracting the horizon uncertainty $\sigma\sqrt{T}$ flips the sign to $-\frac{1}{2}\sigma^2$ in $d_2$, yielding the exact centered mean of $\ln(V_T / D)$.
- **$\sigma\sqrt{T}$ (Cumulative Horizon Uncertainty):** Under a continuous random walk (Brownian motion), variance scales linearly with time ($\sigma^2 T$), so standard deviation scales with the square root of time ($\sigma\sqrt{T}$). Dividing the numerator by $\sigma\sqrt{T}$ converts currency-ratio distance into dimensionless **standard-deviation units**.
- **$d_2$ (Distance to Default, $DD$):** That $z$-score, $d_2$, carries a vivid physical meaning: it is the firm's **Distance to Default ($DD$)**—measuring exactly how many standard deviations the firm's expected log asset value at maturity sits *above* the default threshold $D$. Because $N(d_2)$ is the risk-neutral probability that $V_T > D$ (the call finishes profitably, meaning the firm *survives*), its complement $1 - N(d_2) = N(-d_2)$ (by symmetry of the bell curve) is the risk-neutral probability of default! A large positive $d_2$ means a wide safety buffer and a tiny tail probability $N(-d_2)$; if $d_2$ drops all the way to $0$, the expected asset value sits right on top of the debt cliff and $PD = N(0) = 50\%$. *(Keep in mind that because $r$ is used in the drift instead of the firm's higher real-world expected asset return $\mu$, Merton's raw $N(-d_2)$ is a risk-neutral $PD$, echoing our Section 5.1 distinction!)*

One practical question you might recall from Section 5.1: we can look up a company's debt $D$ in its filings and $r$ from government bond quotes, and pick our horizon $T$, *but $V_0$ and $\sigma$ do not print on any stock ticker!* How do real-world desks and commercial platforms (such as **Moody's KMV**) handle that? Using live equity and option markets! Analysts observe two quantities continuously—the firm's total **equity market value** $E_0$ (share price $\times$ total shares outstanding) and its **equity volatility** (historical or option-implied volatility)—and simultaneously invert the two nonlinear Black–Scholes call-option equations linking $(E_0, \sigma_E)$ to the two hidden unknowns $(V_0, \sigma)$. Once inferred, $V_0$ and $\sigma$ drop straight into $d_2$ and $PD$.

Let us walk through the canonical Merton computation step by step.

> [!example] Example: Computing Distance to Default and PD in the Merton Model
> A firm has current asset value $V_0 = 100$ (e.g., $\$100\text{ million}$), debt face value $D = 80$ ($\$80\text{ million}$) maturing in $T = 1\text{ year}$, annual asset volatility $\sigma = 25\%$ ($0.25$), and a risk-free interest rate of $r = 5\%$ ($0.05$). Calculate $d_1$, the Distance to Default $d_2$, and the one-year implied probability of default $PD$.

**Solution:**
We evaluate each ingredient of $d_1$, $d_2$, and $N(-d_2)$ in order:

1. **Log asset-to-debt ratio (starting solvency cushion):**
   $$
   \ln\!\left(\frac{V_0}{D}\right) = \ln\!\left(\frac{100}{80}\right) = \ln(1.25) \approx 0.2231
   $$
2. **Drift term (for $d_1$):**
   $$
   \left(r + \frac{1}{2}\sigma^2\right)T = \left(0.05 + 0.5 \times 0.25^2\right) \times 1 = 0.05 + 0.03125 = 0.08125
   $$
3. **Compute $d_1$:** Dividing the sum by $\sigma\sqrt{T} = 0.25\sqrt{1} = 0.25$:
   $$
   d_1 = \frac{0.2231 + 0.08125}{0.25\sqrt{1}} = \frac{0.30435}{0.25} \approx 1.2174
   $$
4. **Compute Distance to Default ($d_2$):** Subtracting $\sigma\sqrt{T} = 0.25$ (you can double-check this straight from the direct formula: $[0.2231 + (0.05 - 0.03125)] / 0.25 = 0.24185 / 0.25 = 0.9674$):
   $$
   d_2 = d_1 - \sigma\sqrt{T} = 1.2174 - 0.25 = 0.9674
   $$
5. **Convert to Probability of Default ($PD$):** Reading the standard normal cumulative probability table at $d_2 \approx 0.9674$ gives $N(0.9674) \approx 0.8340$ *(using a standard two-decimal $z$-table rounded to $0.97$; exact numerical software gives $N(0.9674) \approx 0.8333$, or $16.67\%$)*:
   $$
   PD = N(-d_2) = 1 - N(d_2) = 1 - 0.8340 = 0.1660 \approx 16.6\%
   $$

Stop and appreciate that lesson! At first glance, assets of $\$100\text{ million}$ versus debt of $\$80\text{ million}$ might *feel* comfy—a $25\%$ cushion above debt ($100/80 = 1.25$). Yet because the firm's assets swing by a huge $\sigma = 25\%$ per year, that cushion equals *less than one standard deviation* ($DD = 0.9674$), creating a hefty $16.6\%$ one-year implied probability of default. Cushion size means nothing until you measure it in units of volatility! $\blacksquare$

### Sensitivity and Stress Testing in the Merton Model

Because $d_2$ explicitly links asset value ($V_0$), debt ($D$), and volatility ($\sigma$) inside one closed-form expression, Merton's model shines during **sensitivity analysis and stress testing**: you can twist any economic dial and watch the default probability respond immediately. Let us shock our baseline firm twice—once by doubling business volatility, and once via a debt-funded **share buyback** (a corporate finance transaction where a company borrows extra debt and uses the cash to repurchase and cancel its own publicly traded shares; its total operating assets $V_0$ remain unchanged at $100$, while debt $D$ rises from $80$ to $90$ and the shock-absorbing equity cushion gets sliced in half from $20$ to $10$).

> [!example] Example: Stress Testing Volatility and Leverage in the Merton Framework
> Starting from the baseline firm in the previous example ($V_0 = 100$, $D = 80$, $\sigma = 25\%$, $r = 5\%$, $T = 1$, where $d_2 \approx 0.9674$ and $PD \approx 16.6\%$):
> 1. **Volatility Shock:** Suppose competitive pressures double annual asset volatility from $\sigma = 25\%$ to $\sigma = 50\%$, holding all other parameters constant. Recompute $d_2$ and $PD$.
> 2. **Leverage Shock:** Returning to $\sigma = 25\%$, suppose the firm increases its debt from $D = 80$ to $D = 90$ (for example, to fund a share buyback), holding $V_0 = 100$ constant. Recompute $d_2$ and $PD$.

**Solution:**
1. **Volatility Shock ($\sigma = 0.50$, $V_0 = 100$, $D = 80$, $r = 0.05$, $T = 1$):**
   Notice $\frac{1}{2}\sigma^2 = 0.5 \times 0.50^2 = 0.1250$, so $(r + \frac{1}{2}\sigma^2)T = 0.05 + 0.1250 = 0.1750$:
   $$
   \begin{aligned}
   d_1 &= \frac{\ln(100/80) + (0.05 + 0.5 \times 0.50^2)(1)}{0.50\sqrt{1}} = \frac{0.2231 + 0.1750}{0.50} = 0.7962 \\
   d_2 &= 0.7962 - 0.50 = 0.2962 \\
   PD &= N(-0.2962) \approx 38.4\%
   \end{aligned}
   $$
   Observe the double whammy inside the direct $d_2$ formula when $\sigma$ doubles: the volatility drag $-\frac{1}{2}\sigma^2$ drags the numerator *down* (from $0.24185$ to $0.1481$) while the denominator $\sigma\sqrt{T}$ *doubles* (from $0.25$ to $0.50$). Even though current assets ($100$) and debt ($80$) did not move by a single penny, doubling asset volatility dramatically fans out the bell curve of possible future asset values, collapsing Distance to Default from $0.97$ to just $0.30$ standard deviations and more than doubling default risk to $38.4\%$! *(This also reveals why shareholders and bondholders can have clashing incentives: an option's value rises with volatility, so wild high-risk gambles can enrich shareholders' call option while severely punishing bondholders' short put!)*

2. **Leverage Shock ($D = 90$, $V_0 = 100$, $\sigma = 0.25$, $r = 0.05$, $T = 1$):**
   Raising debt from $80$ to $90$ narrows the log solvency cushion $\ln(V_0 / D)$ by more than half:
   $$
   \begin{aligned}
   \ln(100/90) &\approx 0.1054 \\
   d_1 &= \frac{0.1054 + (0.05 + 0.03125)}{0.25} = \frac{0.18665}{0.25} = 0.7466 \\
   d_2 &= 0.7466 - 0.25 = 0.4966 \\
   PD &= N(-0.4966) \approx 31.0\%
   \end{aligned}
   $$
   Cutting the equity cushion in half (from $20$ to $10$) slices the Distance to Default nearly in half (from $0.97$ to $0.50$ standard deviations) and nearly doubles the one-year default probability from $16.6\%$ to $31.0\%$.

The exact same directional mechanics show up when asset value $V_0$ itself falls: in our live review sensitivity grid for **Kaveri Steels** (comparing $V_0 = 100$ vs. $90$ and $\sigma = 25\%$ vs. $35\%$, starting from a baseline $DD = 1.5$ with $PD = N(-1.5) \approx 6.7\%$), either rising volatility or falling asset value compresses Distance to Default and drives $PD$ upward—and when *both* strike together (as happens in real market sell-offs, where dropping share prices coincide with spiking volatility), solvency deteriorates sharply and non-linearly. $\blacksquare$

### Strengths and Limitations of the Merton Approach

Taking stock, the Merton model earns its legendary status because it supplies a transparent, cause-and-effect economic explanation of default, links high-frequency live equity prices straight into solvency measurement, and serves as the theoretical backbone for commercial credit platforms used worldwide by banks, rating agencies, and regulators. At the same time, no smart risk manager forgets its simplifying assumptions: the textbook model imagines an ultra-clean capital structure with just a **single zero-coupon debt maturity**—ignoring the reality of overlapping multi-maturity loans, periodic coupon payments, and **early-default triggers** (in real life, a company can default *before* $T$ if it misses an interim coupon or breaches a bank loan rule). It also requires statistically inverting unobservable asset values $V_0$ and asset volatilities $\sigma$. Real firms routinely depart from these neat ideals, so Merton $PD$s perform best as sharp, dynamic market-implied risk indicators paired with fundamental credit analysis.

## Basics of Credit Derivatives: Credit Default Swaps (CDS)

Suppose your multi-signal dashboard (Section 5.1) and Merton Distance to Default (just above) both sound loud alarms on a $\$10\text{ million}$ corporate bond—or a $\$10\text{ million}$ commercial loan to a long-standing corporate client like Vanguard Logistics. You face an uncomfortable dilemma. The loan pays attractive interest coupons, and dumping a valued client's debt onto the market (even if you can find a buyer) would burn a lucrative business relationship. Yet Vanguard's debt is climbing, its cash reserves are draining, and holding the unhedged default risk threatens your bank's **capital adequacy ratio** (the Basel regulatory ratio of loss-absorbing capital divided by risk-weighted assets, which every bank must hold above a mandatory floor). For centuries, credit risk was permanently welded to loan or bond ownership: you could *not* keep earning the bond's coupons without also stomaching the risk of default.

Think about owning a house. You worry about the risk of fire, yet you do *not* sell your house just to eliminate fire hazard. Instead, you keep living in the house and buy a separate **fire insurance policy**, paying a modest annual fee to transfer the catastrophic fire loss to a third party. **Credit derivatives** brought that exact unbundling revolution to finance.

> [!abstract] Definition: Credit Derivative and Credit Default Swap (CDS)
> A **credit derivative** is a financial contract whose value depends on the credit risk of an underlying borrower, allowing credit risk to be isolated, priced, and transferred without selling the underlying asset.
>
> A **Credit Default Swap (CDS)** is the most widely used credit derivative: a bilateral contract between a **protection buyer** and a **protection seller** that functions like synthetic protection against the default of a specified **reference entity** (a bond, loan, or corporate/sovereign issuer).

Notice two technical adjectives embedded inside that definition: **bilateral** means the CDS is negotiated directly between two private counterparties (an over-the-counter contract, rather than traded like ordinary shares on a stock exchange), and **synthetic** means the contract manufactures the financial payoff of default protection purely via contractual cash-flow promises without needing to buy, sell, or alter the physical bond itself. Keep the **three named roles** razor-sharp in your head:

1. **Protection Buyer:** The party *paying* the recurring fee to offload (hedge) credit exposure—or, as we will see shortly, to bet (speculate) that the borrower will deteriorate.
2. **Protection Seller:** The party *receiving* the recurring fee in exchange for promising to absorb default losses—effectively taking on the borrower's credit risk synthetically without ever lending it cash.
3. **Reference Entity:** The specific company (*corporate issuer*) or national government (*sovereign issuer*)—or a designated bond or loan—whose credit status the contract tracks. Crucially, the reference entity is **not a party** to the CDS: it does not sign the contract, does not even have to consent to or know about the trade, and receives zero funding from it!

### Contract Mechanics, Cash Flows, and Credit Events

How does money actually travel between the protection buyer and protection seller over the life of a CDS? First, both sides agree on the contract's **notional amount** (for example, $\$10\text{ million}$). Beginners often think $\$10\text{ million}$ changes hands on Day $1$—it does **not**! The notional amount is purely a bookkeeping reference principal used as a multiplier to size both the ongoing annual fees and any future payout if default hits. From Day $1$ until maturity, one of two mutually exclusive branches unfolds:

- **No Credit Event Occurs:** Money flows strictly in one direction—from protection buyer to protection seller. The buyer pays a periodic, predictable fee calculated from the **CDS spread**, quoted in basis points per year of the notional amount (typically sliced into **quarterly** or **semi-annual** installments). If the reference entity reaches the contract's maturity date without suffering a credit event, the CDS expires quietly; the seller pockets every collected premium as pure profit, and neither side owes another cent.
- **A Credit Event Occurs:** The moment a legally confirmed credit event strikes, the buyer's ongoing premium payments halt immediately. In return, the protection seller sends a single, one-time **contingent payout** (a payout triggered *only if* the specified event occurs) reimbursing the buyer for the principal loss on the reference debt, and the contract terminates:
  $$
  \text{CDS Payout} = (1 - R) \times \text{Notional}
  $$
  where $R$ is the post-default **recovery rate** on the reference debt (as a decimal) and therefore $1 - R = LGD$ is the fraction lost. *(Quick intuition check: if you own a $\$100$ face-value bond plus a $\$100$-notional CDS, and after default the bond recovers $R = 40\%$—worth $\$40$—the CDS seller pays you $(1 - 0.40) \times \$100 = \$60$, restoring you to $\$40 + \$60 = \$100$!)*

What legally counts as a default so that a protection seller facing a massive payout cannot stall in court arguing the borrower is "merely experiencing temporary cash hiccups"? Global markets rely on standardized legal definitions authored by the **International Swaps and Derivatives Association (ISDA)**—the international trade body whose Master Agreement and credit-event committees govern derivatives worldwide. The three most common ISDA **credit events** are:

1. **Bankruptcy:** The reference entity files for or enters formal legal insolvency proceedings.
2. **Failure to Pay:** The reference entity misses a scheduled coupon (interest) or principal payment on its debt and fails to cure it within any applicable **grace period** (a short contractual buffer window protecting against accidental administrative delays).
3. **Restructuring:** Due to financial distress, the reference entity's debt terms are altered in a way that harms creditors—for example, slashing the principal owed (taking a **haircut** on face value), lowering the interest rate, or forcing lenders to accept a delayed maturity date.

### Pricing the Approximate CDS Spread

How do the buyer and seller agree on a fair annual CDS spread $s$ on Day $1$? In an exact Wall Street pricing engine, a quant must handle two nuances: **discounting for the time value of money** (a quarterly fee paid four years from now is worth less in today's dollars than a fee paid tomorrow, so each future cash flow is discounted back to present value using risk-free/forward interest rates) and **multi-year survival curves** (because the buyer stops paying fees the instant default occurs, each year-$t$ fee is weighted by the probability $S(t)$ that the reference entity is still alive to reach year $t$).

If we neglect discounting and complex survival curves to grab an immediate, transparent approximation, fair pricing in an efficient market reduces to a single break-even condition per dollar of notional: the **annual premium** paid by the protection buyer ($s$) must equal the **expected annual default payout** borne by the protection seller (loss severity $1 - R$ multiplied by annual default intensity $\lambda$).

> [!theorem] Approximate CDS Spread Formula
> Neglecting discounting, the fair annual CDS spread $s$ (as a decimal) is approximately the product of Loss Given Default ($1 - R$) and the annual hazard rate (default intensity) $\lambda$:
> $$
> s \approx (1 - R) \times \lambda
> $$

Look back at Section 5.1—this is the exact algebraic inverse of $\text{Implied } PD \approx \text{Spread}/(1 - R)$! Every single variable plays its natural economic role: double the annual default intensity $\lambda$ and the fair protection fee $s$ doubles; raise the expected recovery rate $R$ (so the seller loses *less* when default strikes) and $1 - R$ shrinks, lowering the fair spread $s$. *(Notice again why we call $s$ a "spread": although no subtraction from a government bond occurs inside the contract itself, it economically equals the corporate credit spread over the risk-free rate and is quoted in the exact same bps-per-year units.)*

Let us convert this crisp equation into concrete dollar cash flows on a $\$10\text{ million}$ corporate bond hedge.

> [!example] Example: Pricing a CDS Spread and Computing Contract Cash Flows
> A portfolio manager wants to hedge a $\$10\text{ million}$ corporate bond exposure using a Credit Default Swap with quarterly premium payments. Suppose the reference entity has an annual hazard rate $\lambda = 3\%$ ($0.03$) and an expected recovery rate $R = 40\%$ ($0.40$).
> 1. Calculate the approximate annual CDS spread (in decimal form and basis points).
> 2. Calculate the annual and quarterly premium payments made by the protection buyer.
> 3. Calculate the protection seller's contingent payout if a credit event occurs.

**Solution:**
1. **Approximate Annual CDS Spread:** First compute the Loss Given Default ($LGD = 1 - R$), then multiply by the annual default intensity $\lambda$:
   $$
   \begin{aligned}
   LGD &= 1 - R = 1 - 0.40 = 0.60 \\
   s &\approx (1 - R) \times \lambda = 0.60 \times 0.03 = 0.018 = 1.80\% = 180\text{ bps per year}
   \end{aligned}
   $$
   *(Converting decimal to basis points: $0.018 \times 10{,}000 = 180\text{ bps}$.)*

2. **Periodic Premium Payments:** Apply the annual spread $s = 0.018$ to the $\$10\text{ million}$ notional amount, then divide by $4$ because payments occur quarterly (every three months):
   $$
   \begin{aligned}
   \text{Annual Premium} &= 0.018 \times \$10{,}000{,}000 = \$180{,}000\text{ per year} \\
   \text{Quarterly Premium} &= \frac{\$180{,}000}{4} = \$45{,}000\text{ every three months}
   \end{aligned}
   $$
   As long as no credit event occurs, the manager simply wires $\$45{,}000$ to the protection seller once per quarter—while continuing to hold the corporate bond and collect its coupons.

3. **Contingent Default Payout:** If an ISDA credit event strikes and the defaulted bond recovers $40\%$ ($\$4\text{ million}$), the loss severity is $60\%$, so the protection seller wires:
   $$
   \text{CDS Payout} = (1 - 0.40) \times \$10{,}000{,}000 = \$6{,}000{,}000
   $$
   Premium payments stop, the CDS terminates, and the $\$6\text{ million}$ payout offsets the manager's principal loss on the bond (leaving $\$4\text{ million}$ recovered $+ \$6\text{ million}$ payout $= \$10\text{ million}$). Practitioners also run this fair-value formula as a quick trading screen when shopping for quotes from a **market-maker** (a dealer bank that continuously quotes live buy and sell prices): if a dealer quotes $220\text{ bps}$ while your internal model implies $180\text{ bps}$, you immediately know protection is priced $40\text{ bps}$ "rich" (expensive) relative to your risk estimate—perhaps reflecting heightened market risk aversion or dealer demand. $\blacksquare$

### CDS–Bond Basis, Speculation, and Systemic Risks

Because a corporate bond's credit spread (Section 5.1) and a CDS spread on the exact same issuer and maturity are both pricing the exact same underlying risk of default, fundamental pricing logic dictates that they should trade roughly equal to one another (say, both sitting near $200\text{ bps}$). In real markets, technical frictions—such as bond illiquidity, funding costs, or sudden demand surges for hedging—often open a small, temporary gap between them called the **CDS–bond basis**. Whenever that basis drifts too wide, **arbitrageurs** (traders who profit from price discrepancies between economically equivalent assets by simultaneously buying the cheaper side and selling the more expensive side) step in to capture the gap, pushing the CDS spread and bond spread back toward alignment.

Before wrapping up CDS, let us retire our earlier fire-insurance analogy carefully. Comparing a CDS to home fire insurance gives fantastic Day-$1$ intuition, yet legally and structurally, **a CDS is *not* regulated insurance**—and forgetting those two differences led directly to one of the worst financial catastrophes in history.

> [!warning] Why a CDS Is Not Traditional Insurance
> Two fundamental legal and structural distinctions separate CDS contracts from traditional insurance:
> 1. **No Insurable Interest Required:** State insurance law refuses to let you buy fire insurance on your neighbor's house—you must own the house (have an *insurable interest*). With a CDS, you do *not* need to own the underlying corporate bond at all. Purchasing credit protection without holding the reference debt is known as a **naked CDS**, which transforms the contract into a pure tool for speculation.
> 2. **Absence of Insurance Reserve Regulations:** Heavily regulated traditional insurers must set aside strict **statutory reserves**—dedicated pools of safe, liquid assets legally required to guarantee they can pay policyholders' claims. Bilateral CDS sellers historically faced no equivalent insurance reserve rules, allowing them to write towering volumes of protection on thin capital and greatly magnifying **counterparty risk** (the danger that the other side of your contract fails to pay when you win your claim).

Because of this flexibility, market participants deploy CDS contracts for three core purposes: **hedging** existing loan or bond portfolios without disturbing delicate corporate client relationships; **speculating** on deteriorating credit quality without touching the bond market; and reading a liquid, transparent **real-time barometer** of corporate and macroeconomic distress. For a quick intuition check on how speculation via a naked CDS earns money *without even waiting for default*: suppose a hedge fund buys a naked CDS on $\$10\text{ million}$ notional at $100\text{ bps}$ (committing to pay $\$100{,}000$/year). Months later, the company hits trouble and its market CDS spread triples to $300\text{ bps}$. The hedge fund can now **unwind** (exit/offset) its bet by *selling* a matching CDS on the same $\$10\text{ million}$ notional at $300\text{ bps}$ (collecting $\$300{,}000$/year). Even if the company later defaults, the default payout the fund receives on Contract $1$ (say, $\$6\text{ million}$ at $40\%$ recovery) exactly cancels the default payout it owes on Contract $2$—locking in a clean positive net spread of $300 - 100 = 200\text{ bps}$ ($\$200{,}000$ per year until maturity or credit event, whose present value can be collected upfront) without ever owning a single bond!

Yet that exact bilateral freedom conceals a devastating flaw: **counterparty risk**. Credit protection is only as trustworthy as the protection seller's balance sheet on the worst day of a crisis. If the protection seller collapses at the exact same moment as the reference entities it insured (the nightmare case of correlated distress), every bank that thought it was "safely hedged" wakes up completely exposed. That systemic trap exploded during the **2008 Global Financial Crisis**. Financial giant **American International Group (AIG)** sold billions of dollars of CDS protection covering **mortgage-backed securities** (tradable bonds assembled by pooling thousands of individual home mortgages together and passing homeowners' monthly payments to investors)—and because CDS contracts bypassed traditional insurance rules, AIG held virtually inadequate reserves against a nationwide crash. When the US housing market plunged simultaneously from coast to coast, AIG was swamped by massive contingent payout obligations it could not fund, pushing the entire global financial system to the brink of collapse until emergency intervention stepped in.

> [!summary] Key Takeaways — Merton Model & Credit Default Swaps
> - The Merton model treats equity as a long European call option on firm assets (strike $= D$) and bondholders as holding risk-free debt plus a short European put option, yielding Distance to Default $d_2$ and $PD = N(-d_2)$; higher asset volatility $\sigma$, higher debt leverage $D$, or lower asset value $V_0$ compresses $d_2$ and raises $PD$.
> - Credit Default Swaps decouple default risk from bond ownership, transferring losses triggered by standardized ISDA credit events (bankruptcy, failure to pay, restructuring) for an approximate annual spread $s \approx (1 - R)\lambda$ and contingent payout $(1 - R) \times \text{Notional}$.
> - CDS spreads closely track corporate bond spreads (with divergences forming the CDS–bond basis), support hedging, naked speculation, and real-time distress monitoring, and expose participants to severe bilateral counterparty risk (exemplified by AIG in 2008).

---

# 5.4 Applied Credit Analytics Lab: Origination Scoring, Behavioural Lift, and Profit-Optimal Cut-Offs

Recall the unavoidable boundary we hit back in Section 5.1: bond spreads, CDS spreads, and Merton's equity-as-a-call-option formula work magnificently for large publicly listed corporations, yet **everyday retail borrowers do not have traded stocks, corporate bonds, or CDS contracts**. When a salaried engineer or small business owner applies for a personal loan, there is no live market ticker to read. To lend profitably to millions of individuals, banks return to the **third modelling pillar** of credit analytics—**empirical credit scoring**—estimating each applicant's probability of default statistically from historical lending records.

The Week 5 Experiential Learning Lab (*Hands-On Credit Analytics I and II*) walks through that complete retail lending pipeline end to end. To follow the workflow smoothly, keep the three sequential stages of a retail loan's life in mind: **origination** (also called *underwriting*, the front-door application stage where a bank screens a borrower and decides whether to lend *before* parting with cash), **disbursal** (paying the approved loan funds into the borrower's account), and **servicing** (managing the active loan month by month—collecting installments and tracking late payments). In this lab, we first build leakage-free default classifiers at **origination**, then quantify the dramatic predictive boost unlocked by post-disbursal **behavioural** repayment data during servicing, and finally translate predicted default probabilities into a **profit-maximizing approval policy**.

## Dataset and Workflow Overview

The lab mirrors two famous public credit-scoring benchmarks—the classic **German-Credit** dataset (small bank-application table) and **Lending-Club** loan performance records—using two linked CSV extracts covering the exact same $6{,}000$ retail loan applicants:

- **Origination Extract (`loan_applicant_origination_data.csv`):** One row per applicant ($6{,}000$ rows total), captured strictly at the time of application. Its application-time **bad rate** (banking shorthand for the fraction of accounts that default within the outcome horizon) is $24.2\%$, coded in the binary historical target `default_flag`. It contains $8$ numeric predictors—`age`, `employment_years`, `num_dependents`, `previous_defaults_count`, `monthly_income_inr`, `loan_amount_inr`, `loan_term_months`, and `installment_to_income_ratio` (the fraction of monthly income consumed by the scheduled monthly loan payment, measuring affordability strain)—alongside $4$ categorical predictors capturing banking and personal stability: `checking_account_status` (balance tier in the applicant's everyday transactional current account), `savings_account_status` (balance tier in their liquid cash-reserve deposit account), `housing_status` (such as owning versus renting a home), and `loan_purpose` (what the borrowed funds will finance).
- **Servicing Repayment Trail (`loan_servicing_repayment_trail.csv`):** A longitudinal panel of $72{,}000$ monthly rows ($12\text{ months} \times 6{,}000\text{ applicants}$) tracking each borrower's monthly `days_past_due` (**DPD**) after disbursal. In retail banking, DPD counts how many calendar days a scheduled monthly installment is overdue: $\text{DPD} = 0$ means paid on time, any $\text{DPD} > 0$ signals **delinquency** (a late or missed payment), and reaching $\text{DPD} \ge 90$ (roughly three consecutive missed monthly cycles) is the standard banking threshold for retail default.

## Part I: Application-Level Default Classification

Every real-world credit application table mixes continuous rupee and ratio variables with discrete categorical banking statuses. Before comparing candidate algorithms, a disciplined risk modelling workflow locks down the boundary between training and test data so that zero information from held-out future applicants leaks into scaling statistics or category encodings.

### Leakage-Free Preprocessing and Model Comparison

The dataset is partitioned with a **stratified $70/30$ train–test split** ($4{,}200$ training accounts and $1{,}800$ held-out test accounts), preserving the exact $24.2\%$ bad rate across both subsets. Inside a `scikit-learn` `Pipeline`, a `ColumnTransformer` standardizes every numeric feature via `StandardScaler` and converts every categorical feature into indicator columns via `OneHotEncoder(handle_unknown="ignore")` (gracefully avoiding crashes if a rare banking category appears only in live scoring). Fitting the entire pipeline exclusively on the training fold prevents **preprocessing leakage** (for example, using test-set means, standard deviations, or category inventories during training).

Four distinct classifier families are trained and benchmarked side by side on the held-out test set using **ROC-AUC**—which, in credit scoring, directly measures a scorecard's *rank-ordering discrimination* (the probability that a randomly selected defaulter receives a higher predicted risk score than a randomly selected repayer, spanning from $0.50$ for random coin-flipping to $1.00$ for flawless separation):

| Model Family | Configuration Summary | Test ROC-AUC |
| :--- | :--- | :---: |
| **Logistic Regression** | Interpretable linear baseline (`max_iter=1000`) | **$0.6470$** |
| **Random Forest** | Bagged trees (`n_estimators=400`, `max_depth=8`) | $0.6286$ |
| **XGBoost (Baseline)** | Gradient boosted trees (`n_estimators=300`, `max_depth=4`, `lr=0.05`) | $0.6186$ |
| **Neural Network (MLP)** | Two hidden layers `(64, 32)`, L2 $\alpha = 10^{-4}$ | $0.5486$ |

Pause on that striking empirical result: on moderately sized ($4{,}200$ training rows), noisy tabular origination data where most true risk relationships are roughly smooth and monotonic (more savings and higher income reduce risk), heavier nonlinear models—most dramatically the multi-layer perceptron neural network ($0.5486$)—do **not** automatically beat a clean, regularized **Logistic Regression** baseline ($0.6470$). High-capacity architectures simply memorize idiosyncratic noise in the application sheet. In applied credit analytics, complexity must *earn* its place empirically rather than winning by assumption.

### Hyperparameter Tuning and Permutation Feature Importance

Could XGBoost's lower baseline score ($0.6186$) simply reflect aggressive default learning rates causing mild overfitting? To test that hypothesis, the lab runs a compact hyperparameter search (`RandomizedSearchCV` with $6$ random draws and $3$-fold cross-validation optimizing ROC-AUC) over `n_estimators` $\in \{150, 300, 450\}$, `max_depth` $\in \{3, 4, 5, 6\}$, and `learning_rate` $\in \{0.02, 0.05, 0.1\}$. Slowing the learning rate helps: the winning configuration (`n_estimators=300`, `max_depth=4`, `learning_rate=0.02`) lifts XGBoost's test ROC-AUC from $0.6186$ to **$0.6330$**—a clear step up, yet *still* trailing the plain Logistic Regression baseline ($0.6470$).

Next, a credit committee will immediately ask *why* the model flags certain applicants as risky. To inspect the underlying economic drivers cleanly, the lab runs **permutation feature importance** ($8$ random shuffles per feature, measuring mean drop in test ROC-AUC) on the *original, pre-encoded* columns passed into the pipeline rather than on the expanded dummy matrix. Shuffling *before* one-hot encoding keeps each categorical variable whole instead of fracturing its credit signal across separate binary indicators (where permuting a single dummy level makes a strong multi-category predictor look artificially weak). The resulting ranking matches banking intuition closely:

1. **Dominant Liquidity & Deposit Signals:** `checking_account_status` ($0.0514$) and `savings_account_status` ($0.0322$) trigger by far the largest AUC drops when scrambled. Even in consumer lending, live cash-reserve buffers act just like the balance-sheet cushion in corporate finance—borrowers with healthy balances inside the bank absorb unexpected bills far better than borrowers living paycheck to paycheck.
2. **Core Financial & Credit History Drivers:** `monthly_income_inr` ($0.0204$) and `previous_defaults_count` ($0.0188$) form the strong second tier (earning capacity paired with past willingness/ability to repay), followed by `age` ($0.0108$), `loan_purpose` ($0.0071$), and `num_dependents` ($0.0063$).
3. **Minimal / Negligible Signals:** `loan_term_months` ($0.0028$), `loan_amount_inr` ($0.0004$), `employment_years` ($0.0004$), `housing_status` ($-0.00003$), and `installment_to_income_ratio` ($-0.0015$) carry essentially zero standalone out-of-sample permutation signal once the other variables are present *(tiny negative drops simply reflect finite-sample shuffling noise around zero)*.

## Part II: Behavioural Risk Modelling and Preventing Leakage

An origination AUC of $0.6470$ is actually quite realistic for consumer unsecured lending—at Day $0$, the lender sees only static, self-reported snapshots and thin deposit indicators. Once a loan is **disbursed**, however, the game changes completely: every single month, the borrower broadcasts an honest, hard-to-fake signal through actual repayment behaviour (playing the exact same dynamic early-warning role for retail borrowers that live spreads and equity drops played for corporations in Section 5.1!). Yet translating a monthly DPD table into a supervised machine learning dataset opens up one of the most notorious—and career-limiting—bugs in applied credit analytics.

> [!warning] Circular Target Leakage in Behavioural Scorecards
> A tempting shortcut is to compute `max(days_past_due)` across all $12$ months, define "bad" as `max_dpd >= 90`, and then feed `max_dpd` as an input feature to predict that same label. This is **circular target leakage**: the predictor is a deterministic function of the target (essentially peeking into the future), yielding artificially inflated accuracy near $1.00$ in the notebook that collapses completely the moment the model runs on live borrowers whose future payments have not happened yet.

### Observation Window vs. Performance Window Design

Real-world **behavioural scorecards** eliminate temporal leakage by freezing a strict "as-of" scoring date—here, the end of Month $6$—and cleaving the $12$-month timeline into two completely non-overlapping blocks: an **observation window** strictly in the past (to engineer features) and a **performance window** strictly in the future (to construct the target label).

- **Observation Window (Months $1\text{–}6$):** Summarize each borrower's early repayment history using *only* records observable up through the end of Month $6$:
  - `max_dpd_obs`: the worst (maximum) days-past-due delinquency status recorded during Months $1\text{–}6$.
  - `months_delinquent_obs`: the count of months during Months $1\text{–}6$ in which the borrower was late ($\text{DPD} > 0$).
  - `last_dpd_obs`: the borrower's delinquency status specifically in Month $6$ (the most recent snapshot right at the scoring date—capturing whether trouble is *improving* or *active right now*).
- **Performance Window (Months $7\text{–}12$):** Define the forward-looking default label strictly from future Months $7\text{–}12$: set `ever_90dpd_next6m` $= 1$ if $\max(\text{DPD}_{7\text{–}12}) \ge 90$, and $0$ otherwise. Across the $6{,}000$ retail accounts, this forward $90+$ DPD bad rate is **$13.1\%$** ($0.131$).

Notice how faithfully this mirrors real bank operations: standing at the close of Month $6$, a risk team can compute `max_dpd_obs`, `months_delinquent_obs`, and `last_dpd_obs` for every active customer in production today, and predict who is headed for serious $90+$ DPD default over the next six months.

### Measuring the Predictive Lift of Behavioural Data

To run a spotless controlled experiment isolating the pure marginal value of six months of repayment history—holding the algorithm, hyperparameters, train–test split, and target definition completely constant—the lab trains the exact same XGBoost configuration (`n_estimators=300`, `max_depth=4`, `learning_rate=0.05`) on the exact same stratified $70/30$ train–test split to predict `ever_90dpd_next6m`:

- **Application features only:** Test ROC-AUC $= \mathbf{0.6777}$.
- **Application + $6$-month behavioural features:** Test ROC-AUC $= \mathbf{0.8566}$.
- **Behavioural Predictive Lift:** **$+\mathbf{0.1789}$ ROC-AUC**.

Adding *just three* simple summary statistics from six months of payment history catapults test discrimination by nearly **$18$ AUC points**! If you have ever wondered why a bank hands a brand-new credit-card customer a cautious, tiny **starter credit limit** upon approval—and then generously offers to double or triple that limit six months later—you just saw the exact quantitative reason. What a borrower *promises* at origination carries modest signal ($\sim 0.65\text{–}0.68$ AUC); what a borrower *actually does* with real bills for six months ($\sim 0.86$ AUC) powers smart **credit-limit increases**, loan **renewals**, and **early collection interventions** (such as reminder messages, restructuring plans, or freezing unused credit lines at early delinquency *before* an account rolls all the way to $90+$ DPD default).

## Part III: From Model Ranking to Profit-Optimal Approval Thresholds

Suppose you walk into your bank's **credit committee** (the senior panel of executives responsible for approving lending policies and risk limits) proudly displaying that $0.8566$ ROC-AUC. Their very first question will be practical: *"Great—our model outputs a predicted default probability $p_{\text{bad}}$ between $0$ and $1$ for every customer. Exactly **where** do we draw the approval cut-off?"*

ROC-AUC alone can *never* answer that question because AUC is threshold-free—it evaluates pure rank ordering and ignores dollar-and-rupee payoffs. Turning predicted probabilities into a real lending rule demands confronting the **steeply asymmetric economics of lending**. When you approve a *good* loan ($y = 0$), you do *not* double your money: you earn only a slim **net interest margin**—the interest collected from the borrower *minus* the bank's own cost of borrowing depositor funds and operating the account *(watch that overloaded word **margin**: in banking P&L it means a profit-rate spread earned on loans, completely distinct from cash "margin" collateral posted on trading accounts)*. When you approve a *bad* loan ($y = 1$), by contrast, you lose a massive chunk of the unpaid principal—a high **default loss severity** (directly echoing $LGD$ from Week 4!). When you *reject* an application, you earn $0$ and lose $0$.

Let us work through the lab's exact break-even derivation and empirical threshold optimization.

> [!example] Example: Expected-Profit Threshold Optimization
> Using the behavioural XGBoost model's predicted probabilities $p_{\text{bad}}$ on the test set (predicting `ever_90dpd_next6m`), suppose every approved good loan ($y = 0$) earns a net interest margin of $+6\%$ ($+0.06$ per unit of exposure), every approved bad loan ($y = 1$) suffers a default loss of $-55\%$ ($-0.55$ per unit of exposure), and rejected applications earn $0$.
> 1. Derive the theoretical break-even default probability $p^*$ for approving a marginal loan.
> 2. Describe how the lab sweeps approval thresholds $t$ (approving whenever $p_{\text{bad}} < t$) to find the empirical profit-maximizing operating point and state the lab's result.

**Solution:**
1. **Theoretical Break-Even Probability:** Consider a single marginal applicant (the next account right on the decision boundary) whose true probability of defaulting is $p$, so their probability of repaying cleanly is $1 - p$. Approving $1$ unit of exposure generates an expected profit of $(1 - p)(+0.06) + p(-0.55)$, while rejecting yields $0$. Setting the expected profit of approval equal to $0$ identifies the break-even default probability $p^*$:
   $$
   \begin{aligned}
   (1 - p)(0.06) + p(-0.55) &= 0 \\
   0.06 - 0.06p - 0.55p &= 0 \\
   0.06 - 0.61p &= 0 \\
   p^* &= \frac{0.06}{0.61} \approx 0.0984 \quad (\approx 9.84\%)
   \end{aligned}
   $$
   *(In general notation, if a good loan earns margin $G$ and a bad loan loses $L$, the Bayes-optimal break-even threshold is $p^* = \frac{G}{G + L}$.)* Look at the stark lending asymmetry driving that low threshold: a **single** bad loan wipes out the net interest profit of more than **nine** good loans ($0.55 / 0.06 \approx 9.17$)! Therefore, approving any borrower whose true default probability sits above roughly $9.8\%$ destroys value in expectation—even though that borrower still has a greater than $90\%$ chance of repaying on time!

2. **Empirical Profit Sweep:** Rather than plugging $p^*$ in blindly, the lab evaluates $30$ candidate approval thresholds $t$ evenly spanning $[0.02, 0.60]$ directly on the held-out test set. For each candidate threshold $t$, the policy approves every account with $p_{\text{bad}} < t$ (rejecting the rest), adding $+0.06$ for every approved account that actually turned out good ($y = 0$) and $-0.55$ for every approved account that actually defaulted ($y = 1$). Plotting total simulated profit against $t$ reveals a clear peak at a **profit-maximizing threshold of $t^* = 0.08$** (approve if and only if $p_{\text{bad}} < 8\%$), delivering an **approval rate of $64.8\%$** and a **total simulated test-set profit of $45.56$ units**. *(Why does the empirical winner $t^* = 0.08$ sit slightly below the theoretical $p^* = 0.0984$? Two natural reasons: the $30$-point discrete search grid jumps in steps of $0.02$, and finite-sample test noise—plus any mild miscalibration in raw boosted-tree probabilities—can nudge the realized profit peak slightly away from the theoretical threshold.)* $\blacksquare$

### Strategic and Governance Takeaways

Two closing lessons from the lab extend far beyond Python syntax straight into the boardroom of every regulated lender:

1. **Profit-Optimal vs. AUC-Optimal Cut-Offs:** Because lending payoffs are steeply asymmetric (small $+6\%$ interest gains pitted against painful $-55\%$ default losses), the profit-maximizing threshold ($t^* = 0.08$) sits miles below a machine-learning default cut-off of $0.50$—if a bank naively rejected only borrowers with $p_{\text{bad}} \ge 50\%$, it would approve catastrophically unprofitable loans with $20\%$, $30\%$, and $45\%$ default rates and bankrupt itself rapidly! It also generally differs from symmetric ROC operating points that balance true-positive and false-positive rates equally. Moreover, the cut-off adapts directly to loss severity: if default loss severity doubled (for instance, from $-55\%$ to $-110\%$, or under a recessionary jump in $LGD$), the break-even threshold would fall even lower—roughly halving to $0.06 / (0.06 + 1.10) \approx 5.17\%$—tightening approval volume sharply to safeguard bank capital.
2. **Model Governance Trade-Off:** Even when a complex black-box model (such as XGBoost or an MLP) beats Logistic Regression by a modest margin in test AUC, pushing it into production inside a regulated bank incurs steep **model governance** costs: reduced transparency, heavier regulatory audit and documentation requirements, and **adverse-action explainability** obligations (in most jurisdictions, consumer-protection laws require a bank that rejects an applicant to provide clear, specific, actionable reasons—such as insufficient deposit balances or prior defaults—which are trivial to read off Logistic Regression coefficients but require careful post-hoc controls for complex ensembles or neural networks). A disciplined credit committee should therefore demand *clear, material, and stable out-of-sample profit lift*—paired with rigorous explainability and monitoring safeguards—before replacing a transparent linear baseline scorecard.

> [!summary] Key Takeaways — Applied Credit Analytics Lab
> - Leakage-free `Pipeline` + `ColumnTransformer` preprocessing protects model evaluation; on noisy origination data, interpretable Logistic Regression ($0.6470$ AUC) outperformed untuned trees and MLP ($0.5486$, with tuned XGBoost at $0.6330$), and liquidity/deposit-account signals led pre-encoded permutation importance.
> - Enforcing a strict observation-window (Months $1\text{–}6$) vs. performance-window (Months $7\text{–}12$) split eliminates circular target leakage and unlocks a massive $+0.1789$ ROC-AUC lift (from $0.6777$ to $0.8566$) from just three behavioural repayment features.
> - Steeply asymmetric lending payoffs ($+6\%$ net interest margin vs. $-55\%$ default loss, yielding theoretical break-even $p^* \approx 9.84\%$) drive the empirical profit-maximizing cut-off all the way down to $t^* = 0.08$ ($64.8\%$ approval rate, $45.56$ units total profit), underscoring why business economics and regulatory governance—not AUC alone—govern real deployment.

Stepping back across all of Week 5, every piece of the modern credit risk ecosystem has now clicked into one coherent map. For **large traded corporations**, we can read real-time warning lights from bond spreads, CDS spreads, and equities via **reduced-form** hazard rates and **structural** balance-sheet mechanics (Section 5.1), project multi-year portfolio erosion, capital charges, and IFRS 9 provisions with **credit migration matrices** (Section 5.2), quantify solvency rigorously through **Merton's option-pricing framework**, and isolate or hedge default losses using **Credit Default Swaps** (Section 5.3). For **unlisted and retail borrowers** lacking traded markets, we build disciplined, leakage-free **origination and behavioural scorecards** anchored to asymmetric profit cut-offs and strict governance (Section 5.4). That final discovery—that our profit threshold $p^* = G / (G + L)$ only hits true optimality when a model's predicted scores $p_{\text{bad}}$ are *genuinely well-calibrated probabilities*, not merely well-ranked numbers—hands the baton straight to **Week 6 (*Credit Risk Modelling — Estimation of $PD$*)**, where we move from this hands-on preview into the full foundations of $PD$ estimation, rigorous statistical methods, machine learning approaches and governance, **probability calibration**, and a comprehensive five-model comparison.

---

# Skeleton Index

## 5.1 Approaches to Credit Risk Modelling

### Structural vs. Reduced-Form Models

**Bond Mechanics and Modelling Philosophies**
- Contrast the core purpose and data orientation of the three broad credit risk modelling families: accounting/empirical scoring models, structural models, and reduced-form models.
- Define a corporate bond and its core contractual features: face (par) value, maturity, coupon, and yield.
- Explain the mechanical relationship between a bond's market price and its yield using a concrete intuition example.

**Structural Models**
- Define a structural credit risk model, explain what it means for default to be endogenous, and identify its balance-sheet trigger condition.
- Distinguish between book value and market value of assets, and explain the roles of assets, debt, equity, and leverage within the accounting identity.
- Explain how limited liability shapes shareholders' optimal decision under insolvency and outline the working intuition linking equity to a call option and strike price.
- Name flagship structural credit risk frameworks and identify the core solvency metric they produce.
- Evaluate the primary strengths, practical limitations (including unobservable parameters and capital-structure simplifications), and ideal institutional applications of structural models.

**Reduced-Form Models**
- Define a reduced-form (intensity) model, clarify what it means for default to be exogenous, and explain how it conceptualizes default differently from a structural model.
- Name prominent reduced-form frameworks and justify why trading desks favor them for pricing and hedging liquid credit instruments.
- State the survival probability $S(t)$ and cumulative probability of default $PD(t)$ formulas under a constant annual hazard rate $\lambda$, define every symbol, and interpret $\lambda$ probabilistically.
- Evaluate common misconceptions regarding the relative price-fitting accuracy of structural versus reduced-form models and how cumulative default probability scales with horizon length $t$ under a constant hazard rate.
- **Worked Example:** Assume a corporate borrower has a constant annual hazard rate $\lambda = 0.02$ per year ($2\%$ annualized default intensity). Calculate the borrower's survival probability and cumulative probability of default over: (1) a $1$-year horizon ($t = 1$), and (2) a $5$-year horizon ($t = 5$).

**Comparing and Combining Both Approaches**
- Compare structural and reduced-form models across core question, default mechanism, primary inputs (including recovery rate $R$), flagship frameworks, key strengths, key limitations, and primary applications, and explain how sophisticated credit desks combine both.

### Market-Based Measures of Credit Risk

**Ratings Lag vs. Market Signals**
- Contrast the refresh mechanics, analytical process, and material-event review triggers of retail credit bureau scores (e.g., CIBIL) against corporate credit agency ratings (e.g., CRISIL's Corporate Credit Rating scale).
- Define rating notches and outlooks, distinguish between investment-grade and sub-investment-grade (speculative) ratings, and explain how external ratings translate into risk-weighted assets and capital charges under Basel frameworks.
- Define market-based measures of credit risk and explain why relying exclusively on formal agency ratings exposes banks to timing gaps.
- Define a risk-free benchmark, credit spread, and basis points (explaining why basis points are preferred over percentage phrases), and distinguish among the overloaded meanings of the term *spread* in finance.
- Explain how each of the primary market signals—corporate bond spreads, Credit Default Swap (CDS) spreads, and equity market signals (incorporating seniority, residual claims, and implied volatility)—conveys forward-looking credit risk.

**Market-Implied Default Probability & Triangulation**
- State and intuitively derive the approximate formula linking an observed annual credit spread and assumed recovery rate $R$ to the market-implied annual probability of default (and implied hazard rate $\lambda$), analyzing how changes in the numerator and denominator affect the output.
- Clarify what makes a corporate bond *senior unsecured*.
- **Worked Example:** A senior corporate bond trades at a credit spread of $200\text{ basis points}$ ($0.02$) over the risk-free benchmark. Assuming a standard recovery rate of $R = 40\%$ ($0.40$), estimate the bond's annual market-implied probability of default.
- **Worked Example:** Kaveri Steels carries a reaffirmed $\text{BBB-}$ (Stable) credit rating from CRISIL. Historical agency data places the $1$-year default rate for $\text{BBB}$-rated borrowers at $0.17\%$ (and $0.43\%$ in CRISIL's transition study). However, over the past quarter, Kaveri Steels' bond spread doubled from $150\text{ bps}$ to $300\text{ bps}$ ($0.03$) over the risk-free rate, and its share price fell by $35\%$. Assuming senior unsecured lenders expect a $40\%$ recovery rate ($R = 0.40$): (1) compute the implied annual hazard rate $\lambda$; (2) estimate the market-implied $1$-year and $5$-year cumulative default probabilities; and (3) compare the market-implied $1$-year $PD$ against the agency's historical $\text{BBB}$ default rate.
- Distinguish between risk-neutral and physical (historical) default probabilities, compare their magnitudes, and explain the non-default spread components (risk aversion/systematic risk, liquidity risk, and volatility/fear of sudden losses) embedded in market spreads.
- Contrast how a risk manager should interpret and act upon converging multi-asset distress signals (including watchlist escalation) versus an isolated bond-spread move, and explain the main practical limitation of market-based credit measures.

## 5.2 Credit Migration Models

### Rating Transition Matrices

**Anatomy and Structural Properties**
- Explain the limitations of static, binary default models when evaluating multi-year corporate loans.
- Define credit migration and a rating transition matrix $P$, and explain how an empirical transition matrix is constructed from historical borrower cohorts.
- State and interpret the key structural properties of a rating transition matrix ordered from highest quality to default: row-stochasticity, diagonal dominance (and how stability varies across the credit spectrum), off-diagonal upgrade/downgrade patterns and the default column, and default as an absorbing state (contrasting this convention with real-world debt restructuring).

**Multi-Year Horizons & Markov Assumptions**
- Derive the expression for two-year transition probabilities from a one-year matrix $P$ by summing across intermediate paths, and state the general multi-year transition formula for an $n$-year horizon under a homogeneous Markov chain.
- Explain how multi-year transition matrices yield cumulative default probabilities for long-dated exposures (such as corporate bonds and mortgages).
- State the core assumptions underlying a homogeneous Markov chain (stationarity and memorylessness) and explain how real-world business cycles and rating momentum can violate them.
- **Worked Example:** Consider a simplified credit system with three states: Rating $\text{A}$, Rating $\text{B}$, and Default ($\text{D}$). The historical one-year transition matrix $P$ has Row $\text{A} = [0.90, \, 0.08, \, 0.02]$, Row $\text{B} = [0.05, \, 0.85, \, 0.10]$, and Row $\text{D} = [0.00, \, 0.00, \, 1.00]$. Calculate the two-year cumulative probability that a borrower currently rated $\text{A}$ ends up in Default ($\text{D}$), i.e., $P^2(\text{A} \to \text{D})$.
- Distinguish between performing and defaulted borrowers, and explain how a portfolio count vector is multiplied by a row-stochastic transition matrix $P$.
- **Worked Example:** Using the same one-year transition matrix $P$ from the previous example (Row $\text{A} = [0.90, \, 0.08, \, 0.02]$, Row $\text{B} = [0.05, \, 0.85, \, 0.10]$, Row $\text{D} = [0.00, \, 0.00, \, 1.00]$), suppose a commercial bank currently holds $1{,}000$ borrowers rated $\text{A}$, $500$ borrowers rated $\text{B}$ ($1{,}500$ performing borrowers in total), and $100$ borrowers already in Default ($\text{D}$). Project the number of borrowers in each state after one year and compute the aggregate one-year default rate of the performing portfolio.

### Migration Probabilities and Portfolio Implications

**Immediate Institutional Impact & Portfolio Expected Loss**
- Explain the mechanisms through which credit migration affects a bank immediately—even before any borrower defaults—across Basel regulatory capital (risk-weighted assets), IFRS 9 / ECL accounting loan-loss provisions, and commercial loan pricing.
- State the formula for Portfolio Expected Loss across rating buckets, define each variable, note how correlation affects its aggregation compared to Unexpected Loss, and explain how migration between buckets alters it.
- **Worked Example:** A loan portfolio is divided into three rating buckets—$\text{A}$, $\text{B}$, and $\text{C}$—each with an assumed Loss Given Default of $LGD = 45\%$ ($0.45$): Bucket $\text{A}$ has $EAD = 500$ and one-year $PD = 1\%$; Bucket $\text{B}$ has $EAD = 300$ and one-year $PD = 3\%$; Bucket $\text{C}$ has $EAD = 200$ and one-year $PD = 8\%$. (1) Compute the baseline Portfolio Expected Loss (in currency units). (2) Calculate the new Portfolio Expected Loss if $50$ units of exposure downgrade from Bucket $\text{A}$ to Bucket $\text{B}$. (3) What would Bucket $\text{A}$'s expected loss contribution become if the entire $500$ units of Bucket $\text{A}$ migrated to Bucket $\text{B}$'s $PD$?

**Expected Rating Drift, Correlated Migration, and Stress Testing**
- Define multi-period expected rating drift and explain why static single-period models misstate long-run portfolio loss build-up.
- Define correlated migration, explain how it interacts with sector, geographic, and rating concentration risk, and describe the mechanism by which diversification mitigates it.
- Describe how stressed transition matrices are built and applied in stress testing, explain why migration models require periodic recalibration, and outline the dynamic portfolio risk decision loop.

## 5.3 Option Pricing and Credit Derivatives

### The Merton Structural Model: Firm Value as an Option

**Option Payoff Foundations & Balance-Sheet Mapping**
- Contrast the motivation and timeliness of the Merton (1974) model (building on Black–Scholes, 1973) with traditional backward-looking accounting ratios such as the Altman Z-score.
- Define a derivative, a European option (clarifying the meaning of "European"), strike price, expiration date, and option premium, and contrast the meanings of *long* and *short* positions.
- State and illustrate with terminal payoff mechanics the payoff functions for a long European call option, a long European put option, and a short European put option.
- Define zero-coupon debt, derive the terminal payoffs at maturity $T$ to equity holders ($E_T$) and debt holders ($B_T$) of a leveraged limited-liability firm with asset value $V_T$ and debt face value $D$, and prove that equity mirrors a long European call option while risky debt mirrors risk-free debt combined with a short European put option.
- Explain economically how the bondholders' short put position gives rise to a corporate bond's credit spread.

**Model Inputs, Distance to Default, and Implied PD**
- List and define the five inputs required by the Merton model ($V_0$, $\sigma$, $D$, $T$, and $r$), including the role of the risk-free rate in capturing the time value of money and discounting.
- Explain why terminal firm asset value $V_T$ is assumed to follow a log-normal distribution rather than a normal distribution, and conceptually explain the volatility adjustment appearing in the log-return drift.
- State the Merton model formulas for $d_1$, Distance to Default ($d_2$), and implied Probability of Default ($PD$), interpreting every numerator term, denominator term, and the physical meaning of $d_2$.
- Distinguish whether raw Merton $PD$s using the risk-free rate $r$ are risk-neutral or physical, and explain how commercial frameworks (such as Moody's KMV) deal with the unobservability of $V_0$ and $\sigma$ using live equity and option market data.

**Calculations, Stress Testing, and Trade-Offs**
- **Worked Example:** A firm has current asset value $V_0 = 100$ (e.g., $\$100\text{ million}$), debt face value $D = 80$ ($\$80\text{ million}$) maturing in $T = 1\text{ year}$, annual asset volatility $\sigma = 25\%$ ($0.25$), and a risk-free interest rate of $r = 5\%$ ($0.05$). Calculate $d_1$, the Distance to Default $d_2$, and the one-year implied probability of default $PD$.
- Explain the balance-sheet mechanism of a debt-funded share buyback.
- **Worked Example:** Starting from the baseline firm ($V_0 = 100$, $D = 80$, $\sigma = 25\%$, $r = 5\%$, $T = 1$): (1) suppose competitive pressures double annual asset volatility from $\sigma = 25\%$ to $\sigma = 50\%$, holding all other parameters constant—recompute $d_2$ and $PD$; (2) returning to $\sigma = 25\%$, suppose the firm increases its debt from $D = 80$ to $D = 90$ (for example, to fund a share buyback), holding $V_0 = 100$ constant—recompute $d_2$ and $PD$.
- Analyze how individual and simultaneous shifts in asset value $V_0$, debt leverage $D$, and asset volatility $\sigma$ affect Distance to Default $d_2$ and $PD$ (including the resulting incentive tension between shareholders and bondholders).
- Evaluate the principal strengths and simplifying structural limitations of the Merton approach.

### Basics of Credit Derivatives: Credit Default Swaps (CDS)

**Mechanics, Triggers, and Approximate Pricing**
- Explain the portfolio management dilemma (including client relationships and capital adequacy ratios) that motivated decoupling credit risk from bond or loan ownership.
- Define a credit derivative and a Credit Default Swap (CDS), explain the terms *bilateral* and *synthetic*, and distinguish the three named roles—protection buyer, protection seller, and reference entity (clarifying corporate vs. sovereign issuers and the reference entity's contractual standing).
- Define a CDS's notional amount (clarifying whether it is exchanged initially), CDS spread, and contingent payout.
- Trace the complete cash flows between protection buyer and protection seller under both a no-credit-event scenario and a credit-event scenario, including the contingent payout equation.
- Identify the global standardizing body (ISDA) and define the three most common contractual credit events (including the roles of a grace period and principal haircut/restructuring).
- Explain the role of discounting and multi-year survival curves in exact CDS pricing, then state and intuitively justify the simplified undiscounted approximate CDS spread formula linking $s$, $R$, and $\lambda$.
- **Worked Example:** A portfolio manager wants to hedge a $\$10\text{ million}$ corporate bond exposure using a Credit Default Swap with quarterly premium payments. Suppose the reference entity has an annual hazard rate $\lambda = 3\%$ ($0.03$) and an expected recovery rate $R = 40\%$ ($0.40$). (1) Calculate the approximate annual CDS spread (in decimal form and basis points). (2) Calculate the annual and quarterly premium payments made by the protection buyer. (3) Calculate the protection seller's contingent payout if a credit event occurs.
- Explain how analysts use the approximate fair-spread formula to assess live quotes from a market-maker.

**CDS–Bond Basis, Uses, and Systemic Risks**
- State the theoretical relationship between an issuer's CDS spread and its corporate bond spread, define the CDS–bond basis, and explain how arbitrageurs respond when the basis widens.
- Contrast a CDS with traditional regulated insurance across insurable interest (defining a naked CDS) and statutory reserve regulations.
- Explain the three primary roles of CDS contracts in financial markets (hedging, speculating—including the mechanism of unwinding an open CDS position after spreads move—and real-time market monitoring).
- Define counterparty risk in bilateral CDS contracts, explain what mortgage-backed securities are, and analyze the systemic failure involving American International Group (AIG) during the 2008 Global Financial Crisis.

## 5.4 Applied Credit Analytics Lab: Origination Scoring, Behavioural Lift, and Profit-Optimal Cut-Offs

### Dataset and Workflow Overview

**Retail Lifecycle and Data Structure**
- Explain why retail and consumer lending requires empirical credit scoring rather than the market-based corporate models of earlier sections, and distinguish the three stages of a retail loan lifecycle: origination (underwriting), disbursal, and servicing.
- Define *bad rate*, *installment-to-income ratio*, *days past due (DPD)*, and *delinquency*, and describe the structure and predictor groups of the linked origination extract (mirroring German-Credit / Lending-Club datasets) and monthly servicing repayment trail used in the lab.

### Part I: Application-Level Default Classification

**Pipeline Design, Benchmarking, and Interpretability**
- Describe the train–test partitioning strategy and justify why numeric standardization (`StandardScaler`) and categorical encoding (`OneHotEncoder(handle_unknown="ignore")`) via `ColumnTransformer` must be wrapped inside a `scikit-learn` `Pipeline` fitted solely on the training fold.
- Explain what ROC-AUC measures in the context of credit scoring, compare the empirical benchmarking outcomes of Logistic Regression, Random Forest, XGBoost (baseline), and Neural Network (MLP) on the tabular origination data, and articulate the lesson regarding model complexity.
- Describe the hyperparameter tuning procedure (`RandomizedSearchCV` over `n_estimators`, `max_depth`, and `learning_rate`) applied to XGBoost and compare the tuned outcome against the untuned model and the linear baseline.
- Justify evaluating permutation feature importance on original, pre-encoded columns rather than expanded one-hot indicator columns, and rank the major feature categories by their predictive contribution (linking the top tier to liquidity intuition and explaining tiny negative permutation values).

### Part II: Behavioural Risk Modelling and Preventing Leakage

**Temporal Split and Behavioural Lift**
- Define circular target leakage in the context of longitudinal repayment data and explain why constructing a worst-DPD feature across the exact same full horizon used to label default fails in live deployment.
- Explain the temporal observation-window versus performance-window design anchored at an "as-of" scoring date, specifying the engineered behavioural features (`max_dpd_obs`, `months_delinquent_obs`, `last_dpd_obs`) and the forward-looking target label (`ever_90dpd_next6m`).
- Describe the controlled experimental design used to isolate the predictive impact of post-disbursal repayment features over application features alone, compare the test ROC-AUC outcomes, and explain the operational implications for starter credit limits, limit increases, renewals, and early collection interventions.

### Part III: From Model Ranking to Profit-Optimal Approval Thresholds

**Economic Cut-Off Optimization and Governance**
- Explain why ROC-AUC alone is insufficient to select a lending approval cut-off, distinguish the meaning of *net interest margin* from other overloaded uses of *margin*, and describe the payoff asymmetry between approved good loans, approved bad loans, and rejected applications.
- **Worked Example:** Using the behavioural XGBoost model's predicted probabilities $p_{\text{bad}}$ on the test set (predicting `ever_90dpd_next6m`), suppose every approved good loan ($y = 0$) earns a net interest margin of $+6\%$ ($+0.06$ per unit of exposure), every approved bad loan ($y = 1$) suffers a default loss of $-55\%$ ($-0.55$ per unit of exposure), and rejected applications earn $0$. (1) Derive the theoretical break-even default probability $p^*$ for approving a marginal loan. (2) Describe how the lab sweeps approval thresholds $t$ (approving whenever $p_{\text{bad}} < t$) to find the empirical profit-maximizing operating point and state the lab's result.
- Explain why an empirically optimal threshold found on a test-set sweep can differ slightly from the theoretical break-even threshold $p^*$ (including the connection to probability calibration).
- Compare a profit-optimal credit approval threshold against naive symmetric classifier cut-offs and analyze how a substantial change in default loss severity (higher $LGD$) affects the optimal threshold and approval volume.
- Define adverse-action explainability and evaluate the model governance trade-offs a credit committee must weigh before replacing a transparent Logistic Regression scorecard with a more complex black-box model (such as XGBoost or an MLP).
