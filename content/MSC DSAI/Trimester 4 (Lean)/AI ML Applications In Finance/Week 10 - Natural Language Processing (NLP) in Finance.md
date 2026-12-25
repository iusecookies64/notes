> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How can we teach a computer to read messy financial text (earnings calls, filings, and news) without stripping out numbers or misreading accounting words like "liability," and turn that text into reliable company-and-theme signals?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 10 - Natural Language Processing (NLP) in Finance.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Reading Markets Before the Numbers Catch Up

Weeks 6–9 only looked at neat numbers (tables and daily prices). Yet in real markets, price-moving news arrives **in words first**—inside quarterly earnings calls, annual reports, central bank speeches, and breaking headlines—weeks before quarterly accounting tables catch up!

```mermaid
flowchart LR
    A["10.1 Finance-Aware Tokenization & Embeddings"] --> B["10.2 Financial Sentiment & Granularity"]
    B --> C["10.3 NER, Entity Linking, Coreference & Topics"]
    C --> D["10.4 Meridian Securities Lab (Company + Theme Query)"]
```

---

# 10.1 Turning Financial Text into Numbers Without Destroying Meaning

Financial NLP reads **five main document streams**:
1. **Earnings call transcripts:** Quarterly calls where a company's CEO/CFO read scripted *prepared remarks* and then face unscripted *analyst Q&A*.
2. **Regulatory filings (Annual Reports, 10-K / 10-Q):** Legal disclosures filed with regulators (**SEBI** in India, **SEC** in the US) covering audited numbers, risks, and legal warnings.
3. **Analyst equity research reports:** Brokerage notes forecasting profits and giving buy/hold/sell ratings.
4. **Central bank statements (RBI, US Fed):** Announcements on interest rates and inflation, watched for **hawkish** tone (favoring higher rates to fight inflation) vs. **dovish** tone (favoring steady/lower rates to support growth).
5. **News, press releases & customer complaints:** Fast real-time clues to problems weeks before quarterly reports.

*(Quick market-headline check: **"Revenue"** = total top-line sales; **"earnings"** = bottom-line profit after expenses/interest/tax; **"consensus expectations"** = the average analyst forecast already baked into today's share price. Beating consensus pushes the stock up; missing it pulls it down!)*

## Tokenization, Preprocessing & N-Grams

ML models only eat numbers, so step 1 is **tokenization**—chopping raw text into pieces (**tokens**): whole words, **sub-word units** (reusable word chunks used by modern LLMs so rare financial words don't vanish as `OOV` [out-of-vocabulary]), or characters. Classical pipelines then lowercase text, strip punctuation/stop words (`"the"`, `"is"`), and apply stemming/lemmatization (`"grew"`/`"growing"` $\to$ root).

> [!warning] Never Use Generic Web Cleaning on Financial Text!
> Off-the-shelf text cleaners wreck financial meaning in two classic ways:
> - **Deleting numbers & signs:** Wipes out the difference between `"+5%"` and `"-5%"` or `"12%"` vs. `"50%"` growth!
> - **Generic stop-word lists:** Quietly delete **negators and directional words** (`"not"`, `"no"`, `"below"`, `"above"`, `"up"`, `"down"`). Turning *"earnings came in below expectations"* or *"did not meet revenue"* into *"earnings came expectations"* completely flips the meaning!

Finance also uses dense shorthand you must protect: **`EBITDA`** (*Earnings Before Interest, Taxes, Depreciation, and Amortization* — core operating cash profit before financing/tax and non-cash write-downs of physical gear [**depreciation**] or intangibles like patents [**amortization**]), **`YoY`** (*Year-over-Year* — comparing this Q4 to last year's Q4 to remove seasonal bias), and **stock tickers** (`AAPL`, `TCS` — careless lowercasing collides short tickers like `IT` or `ALL` with common words).

To keep multi-word phrases and negations intact (`"interest rate"`, `"margin compression"`, `"not profitable"`), pipelines add **bigrams** ($2$-word **$n$-grams**) alongside single **unigrams** (avoiding huge $n$ that explodes vocabulary size).

## Word Embeddings: Turning Words into Meaning Maps

Arbitrary word IDs (`"profit"` $= 4{,}521$, `"umbrella"` $= 4{,}522$) fake closeness, and one-hot vectors treat every word as unrelated. **Word embeddings** map each word to a dense vector $\mathbf{v}_w \in \mathbb{R}^d$ ($50\text{–}300+$ dimensions) so similar meanings sit close together—measured by **cosine similarity** $\in [-1, +1]$:

$$
\text{cosine similarity}(\mathbf{u}, \mathbf{v}) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|\,\|\mathbf{v}\|}
$$

They are learned automatically via the **Distributional Hypothesis**: *words that appear in similar neighborhoods share similar meanings*. Because `"profit"` and `"earnings"` both sit next to `"quarterly"`, `"beat"`, and **`"margin"`** (profit divided by sales—*"expanding margins"* = rising profitability; *"margin compression"* = rising costs squeezing profit), their vectors naturally cluster together. That lets a model trained on *"earnings exceeded expectations"* correctly read unseen phrasing like *"profits surpassed forecasts"*!

- **General vs. Domain Embeddings:** General web embeddings misplace finance jargon like **bullish** (optimistic) vs. **bearish** (pessimistic); production finance systems train or fine-tune on filings and transcripts.
- **Static vs. Contextual Embeddings:** Static embeddings (Word2Vec, GloVe) give each word *one frozen vector*, failing on **word order** (*"he is good"* vs. *"is he good?"*) and **financial polysemy** (words with special finance meanings): **`"short"`** (brief vs. betting a stock falls), **`"call"`** (phone call vs. earnings call, call option, or early bond redemption), **`"default"`** (software preset vs. failing to repay debt), and **`"liquid"`** (water vs. fast cash convertibility). **Transformers (Week 11)** solve this with **contextual embeddings** that change vector meaning based on surrounding words.

---

# 10.2 Financial Sentiment Analysis & Its Real-World Limits

**Sentiment analysis** labels text tone as **positive**, **negative**, or **neutral** (or a continuous score). Two main families exist:

## 1. Lexicon-Based Scoring & the Loughran-McDonald Breakthrough

A **lexicon** scores text by counting words in a preset dictionary ($+1$ positive, $-1$ negative). It needs **zero labeled training data**, runs **blazingly fast** on basic CPUs, and gives **100% interpretability** (auditors see the exact flagged words). Its weaknesses: blind to negation (`"not bad"`), sarcasm, word order, and idioms like **headwinds** (external drags like high fuel prices) vs. **tailwinds** (helpful boosts).

Worse, general English dictionaries horribly misread accounting words! Routine neutral nouns like **`liability`** (a normal balance-sheet obligation like customer deposits or bonds), **`tax`**, **`cost`**, **`depreciation`**, **`provision`** (bank reserves for expected loan losses), **`capital`** (equity cushion), **`vice`** (*"Vice President"*), and **`crude`** (*"crude oil"*) all get scored negative!
- **Loughran & McDonald's famous finding:** Analyzing **$10{,}000$ corporate filings (1994–2008)**, they proved **nearly $75\%$ of words marked negative by the general Harvard Dictionary are NOT negative in finance!** Their **Loughran-McDonald financial lexicon** fixes this and correlates with real stock returns, volume, and volatility.

## 2. Machine Learning & Aspect-Based Sentiment (ABSA)

| Feature | Lexicon-Based | Machine Learning (TF-IDF / Neural / LLM) |
| :--- | :--- | :--- |
| **Labeled Data Needed** | None (once dictionary exists) | Hundreds–thousands of labels (less with LLMs) |
| **Interpretability** | **Very high** (exact words visible) | Lower for deep nets (linear TF-IDF stays inspectable) |
| **Negation & Context** | Weak by default (needs manual rules) | Strong — learns context and word order |
| **Compute & OOV Risk** | Instant, tiny CPU; misses unlisted slang | Heavier compute; struggles on unseen wording (**OOV**) |

*(Compute note: Under strict latency or hardware limits, a finance lexicon or lightweight linear TF-IDF model can beat a heavy deep model.)*

**Aspect-Based Sentiment Analysis (ABSA):** One sentence often mixes good and bad news (*"Revenue jumped $18\%$, though cloud costs compressed margins"*). Averaging them to "neutral" hides the story! ABSA scores each aspect separately (*revenue* = positive, *margins* = negative, ***guidance*** [management's official future forecast] = watch closely!).

## Getting Real Signal Out of Long Corporate Documents

1. **Granularity (Sentence & Section vs. Whole Document):** An earnings call has three parts: (a) scripted, upbeat **prepared remarks**, (b) zero-signal **legal boilerplate**, and (c) unscripted **analyst Q&A** where analysts grill bosses on weak spots. Whole-call averaging lets upbeat prepared prose drown out Q&A red flags—score **per sentence/section** and track the **Q&A vs. prepared gap**!
2. **Forward-Looking vs. Historical:** Markets already price in last quarter's numbers; stocks jump on **forward-looking cues** (`"expect"`, `"anticipate"`, `"outlook"`, `"next quarter"`).
3. **News & Filings (MD&A):** Media tone drives temporary price moves and **higher two-way trading volume** (like panic selling in India's 2009 **Satyam** scandal). In annual reports' **MD&A** (*Management Discussion & Analysis*), lawyers polish bad news into bland prose—so track **year-over-year changes in wording**, not just raw scores!

> [!warning] Honest Limits of Sentiment Trading (and the ₹8,000 Crore SBI Desk Check)
> 1. **Tone $\neq$ truth:** CEOs sound confident even as trouble brews.
> 2. **Priced in & alpha decay:** Algorithms trade public headlines in milliseconds, so standalone sentiment loses edge (**alpha** = excess return above benchmark) rapidly and suffers rumor noise.
> 3. **Not a standalone oracle:** Pair sentiment with fundamentals under **human-in-the-loop** oversight.
>
> **Vendor Validation Checklist (SBI ₹8,000 cr trading desk example):** Before trusting a vendor's "next-day SBI sentiment model," enforce 5 checks: **(1) Timestamp / look-ahead audit** (did post-close articles leak into same-day predictions?), **(2) Strict chronological out-of-sample test**, **(3) Noise/whipsaw stress test** (like wild gold-narrative swings from $>₹2\text{ lakh}$ to $₹1.3\text{ lakh}$ per $10\text{ g}$), **(4) 30–45 days live shadow / paper trading**, and **(5) Human-in-the-loop** combination with SBI fundamentals (loan growth, credit quality).

---

# 10.3 NER, Entity Linking, Coreference, and Topic Modelling

Even perfect sentence sentiment is useless to a **portfolio manager** (investor managing funds across stocks) until we answer: *which company* and *which business theme*?

## Named Entity Recognition (NER), Linking & Coreference

**NER** finds and tags real-world entities—general ones (Person, Org, Location, Date) plus **finance-specific entities**: **money & ratios** (`"38,000 crore rupees"`, `"5%"`, `"10.5x"` ratio multiple), **tickers** (`TCS`, `SBIN`), **regulators** (`RBI`, `SEBI`), and **credit ratings** (`AAA` = safest, `BBB-` = lowest investment-grade tier above "junk" debt).

General news NER fails on corporate text for **three reasons**:
1. **Ambiguity:** `"Apple"` (company vs. fruit) or whether `10.5x` is a profit valuation or debt load.
2. **Multiple names & corporate structure:** Connecting `"State Bank of India"`, `"SBI"`, and `"SBIN"` to one company while separating **parent firms** from **subsidiaries**, mapping **M&A** (Mergers & Acquisitions) targets, summing total counterparty **exposure** (money at risk if they default), and checking **debt covenants** (contract rules whose breach triggers early repayment).
3. **Indirect references:** Following `"Reliance Industries"` when later sentences say `"RIL"`, `"the company"`, `"the conglomerate"`, or `"it"`.

Two layers fix this:
- **Entity Linking (Resolution):** Maps every spelling/ticker (`"SBI"`, `"SBIN"`) to **one canonical ID** in a master database.
- **Coreference Resolution:** Connects `"the company"` / `"it"` back to the firm named earlier. *(Skipping coreference misses the verdict whenever Sentence 1 names the firm and Sentence 2 says "the company missed profit targets"!)*

Chaining NER + Entity Linking + Coreference + Sentence Sentiment gives **entity-level sentiment**—keeping Company A's good news separate from Company B's bad news inside the same article and feeding daily analyst **watchlists**.

## Topic Modelling (Unsupervised Theme Discovery)

**Topic modelling** (e.g., **LDA** — *Latent Dirichlet Allocation*) automatically discovers hidden themes across unlabeled documents from word co-occurrence alone. It outputs:
1. **Topic–Word Distributions:** Top words per theme (e.g., `"rate"`, `"policy"`, `"inflation"` → human labels it *Interest Rate Policy*).
2. **Document–Topic Mixtures:** Each document's percentage blend summing to $100\%$ (e.g., $60\%$ quarterly results, $25\%$ supply chain, $15\%$ regulation).

**Choosing the number of topics ($k$):** Too small merges separate themes into soup; too large shatters one theme into tiny fragments. Pick $k$ by combining **topic coherence** (how tightly top words co-occur) with **human domain inspection**. *Uses:* spotting rising themes (e.g., `"supply chain"`) quarters before margins drop, organizing research archives, and scanning filings for emerging legal/liquidity risks.

## The Five-Layer End-to-End Financial NLP Pipeline

Chaining **(1) Finance-aware preprocessing** → **(2) Embeddings** → **(3) NER + Entity Linking + Coreference** → **(4) Entity-level & forward-looking sentiment** → **(5) Topic modelling** answers the **Head of Research's 3 questions**:
1. *Trusted sentiment?* Use Loughran-McDonald or a finance-preprocessed supervised classifier (never raw general dictionaries).
2. *Where do earnings-call warnings hide?* Sentence-level **analyst Q&A**, **forward-looking Q&A**, and **Q&A vs. prepared gap**—never whole-call averages.
3. *Track `(Company X, Theme Y)` over 30 days?* Chain Linker + Coreference → Entity Sentiment → LDA Topic filter!

---

# 10.4 Meridian Securities Lab: From Sentences to Signals

In `Week10_ELC_Starter.ipynb`, you test all five layers on synthetic data for six fictional firms (`sentences.csv` [$3{,}600$ sentences split into `train`, `test_same`, unseen-wording `test_new`], `earnings_calls.csv` [$500$ calls $\times$ $16$ sentences + `guidance_cut_next_quarter`], `articles.csv` [$500$ articles], `companies.csv` [**security master table** mapping full name/ticker/short name/descriptor], and evaluation-only `articles_gold.csv`).

- **Step 1 (Preprocessing Audit):** `generic_prep` strips numbers and negators (`not`, `below`, `down`), creating **94 label collisions** (identical cleaned text with opposite labels) and $0.898$ accuracy. `fin_prep` keeps signs/percentages (`+NUM%`, `-NUM%`), directional words, and negators—cutting collisions to **51** and lifting `test_same` accuracy to **$0.963$**!
- **Step 2 (Lexicons & VADER):** General lexicon and NLTK **VADER** wrongly flag neutral accounting notes (`liability`, `tax expense`, `pension`, `costs were allocated`) and even positive *"liability decreased and tax costs fell"* as negative! Finance lexicon + negation flipping fixes this and holds steady on `test_new`.
- **Step 3 (Supervised Classifier & OOV Shift):** `TfidfVectorizer` + `LogisticRegression` scores $\approx 0.956$ 5-fold CV macro-F1 on `train` and $\approx 0.963$ on `test_same` (unigrams vs. bigrams), yet **drops on `test_new`** when unseen wording raises **OOV** rates—proving why CV on similar templates hides wording-shift risk (motivating dense embeddings or LLMs).
- **Step 4 (Earnings Call Granularity):** Net sentence polarity $s = P(\text{pos}) - P(\text{neg}) \in [-1, +1]$ builds 6 features predicting `guidance_cut_next_quarter` via 5-fold CV AUC. **Whole-call average dilutes the signal**; Q&A tone, forward-looking Q&A (`expect`, `outlook`, `next quarter`), and Q&A–prepared gap carry the predictive power.
- **Step 5 (Progressive Entity Linking A → D):** Matching only full name/ticker (**Variant A**) gets $\approx 0.77$ entity-sentiment accuracy (article-level recall looks high only because Sentence 1 uses the full name while later verdict sentences say `"the bank"`!). Adding short names (**B**), descriptors (**C**), and **contextual coreference + disambiguation** (ignoring `G20 Summit` false hits, **Variant D**) reaches **$1.00$ precision, $1.00$ recall, and $\approx 1.00$ entity-sentiment accuracy**—even on mixed-company articles!
- **Step 6–8 (LDA, Query Integration & `spaCy`):** Sweep batch LDA across $k \in \{3,4,5,6,8,10,14\}$ using top-8-word **NPMI coherence** $\in [-1, +1]$, perplexity, NMI, and human word inspection (maximizing NPMI alone over-fragments topics!). Integrate into `query(ticker, theme, days)`—use **rank correlation** (not absolute difference, since continuous $s$ differs in scale from discrete $\{-1,0,+1\}$ gold labels) and beware tiny **$30$-day sample noise**. Pretrained `spaCy` finds unseen orgs without rules, but outputs messy unnormalized strings and misses tickers—a **security master + entity linker** is still required to map to investable tickers!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Tokenization / Sub-words** | Chopping text into model-ready units; sub-words break rare financial terms into known pieces instead of `OOV`. |
| **N-Grams (Bigrams)** | Consecutive word pairs (`"interest rate"`, `"not profitable"`) preserving multi-word terms and negations. |
| **Word Embedding / Cosine Similarity** | Dense meaning vector per word ($\mathbf{v}_w \in \mathbb{R}^d$) / directional closeness $\in [-1,+1]$. |
| **Distributional Hypothesis** | Words appearing in similar contexts share similar meanings (how embeddings learn synonyms automatically). |
| **Financial Polysemy** | Everyday words with special finance meanings (`short`, `call`, `default`, `liquid`, `margin`). |
| **Hawkish / Dovish** | Central bank leaning toward higher rates (fight inflation) vs. steady/lower rates (support growth). |
| **Loughran-McDonald Lexicon** | Finance-calibrated sentiment dictionary fixing the $\approx 75\%$ false-negative rate of general dictionaries on accounting terms (`liability`, `tax`, `cost`). |
| **ABSA (Aspect-Based Sentiment)** | Scoring separate business dimensions (*revenue*, *margins*, *guidance*) inside the same sentence. |
| **Guidance / Consensus** | Management's official future forecast / average analyst estimate already baked into today's stock price. |
| **NER / Entity Linking / Coreference** | Finding entity names / mapping aliases & tickers to one canonical ID / linking `"the company"` or `"it"` back to the named firm. |
| **LDA Topic Modelling / NPMI** | Unsupervised discovery of theme-word blends & document-theme mixes / normalized coherence score $\in [-1, +1]$ to help pick $k$. |
| **Security Master Table** | Canonical company registry mapping full legal name, ticker, short name, and descriptors. |
| **Alpha / Alpha Decay** | Excess investment return above benchmark / how fast public-news trading profits vanish once priced in. |

## How to Answer Typical Subjective Exam Questions

1. **"Why does generic text preprocessing fail on financial documents?"** — Standard pipelines delete numbers/signs (erasing `"+5%"` vs. `"-5%"`) and strip negators/directional stop words (`not`, `below`, `down`), inverting sentences like *"earnings came in below expectations."* They also mangle `EBITDA`, `YoY`, and short stock tickers (`IT`, `ALL`). In the lab, finance-aware preprocessing cut label collisions from **94 to 51** and lifted accuracy from **$0.898$ to $0.963$**.
2. **"Why do general sentiment dictionaries fail in finance, and how do lexicons compare to ML?"** — **Loughran & McDonald** showed $\approx 75\%$ of general negative words are neutral accounting nouns (`liability`, `tax`, `cost`, `depreciation`, `provision`). Finance lexicons need zero labels and offer 100% auditability/speed, while ML handles negation/context better—but sparse TF-IDF still degrades under **unseen phrasing (OOV shift)** unless paired with dense domain embeddings or LLMs.
3. **"Where do real warning signs hide in an earnings call or annual report?"** — Whole-document averaging lets upbeat scripted **prepared remarks** and legal boilerplate drown out warnings. Score at **sentence/section granularity**—focusing on **analyst Q&A**, **Q&A vs. prepared gap**, and **forward-looking statements** (`expect`, `outlook`, `next quarter`). In **MD&A** filings, track **period-over-period wording changes** because lawyers sanitize raw tone.
4. **"How do NER, entity linking, coreference, and topic modelling work together?"** — NER finds company mentions, money, regulators (`RBI`, `SEBI`), and ratings (`AAA`, `BBB-`); **entity linking** maps `"State Bank of India"`/`"SBI"`/`"SBIN"` to one security-master ID; **coreference** links `"the bank"`/`"it"` so verdict sentences aren't dropped (lifting lab entity-sentiment accuracy from $0.77$ to $1.00$); **LDA topic modelling** filters by latent theme to answer `(Company X, Theme Y)` queries.
5. **"What are the limits of news sentiment for trading, and how do you vet a vendor model?"** — Tone $\neq$ fact, public news is quickly **priced in** (**alpha decay**), and feeds carry rumor noise. Before deploying on a desk (e.g., ₹8,000 cr SBI earnings desk), audit **(1) exact timestamps (look-ahead bias)**, **(2) strict chronological OOS test**, **(3) noise/whipsaw robustness**, **(4) 30–45 day paper trading**, and **(5) human-in-the-loop** pairing with fundamentals.
