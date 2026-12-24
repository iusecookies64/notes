> [!info] Lean Exam Briefing
> **The Big Picture:** Markets reprice on words—earnings calls, filings, central bank statements, and breaking news—long before quarterly spreadsheets update. Week 10 shows how to adapt standard NLP to financial language across five chained layers, while proving why naive off-the-shelf tools fail on accounting jargon, long documents, and multi-company news.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 10 - Natural Language Processing (NLP) in Finance.md>)

# The Big Picture: What This Week Is Really About

Up through Week 9, your models lived in a tidy numerical world: clean tables, ratios, and chronological price series. Live markets don't wait for quarterly accounting tables to update. Before a surprise hits an income statement, it leaks out in text—a CEO hedging during an analyst Q&A, a central banker sounding slightly more aggressive about inflation, or a news wire flagging a supply chain bottleneck. That is the core motivation of Week 10: turning messy, unstructured financial prose into disciplined, auditable signals.

If there is one storyline holding the entire week together, it is **why generic NLP breaks in finance—and how each layer repairs a specific failure**. First, you prepare and represent text without accidentally erasing minus signs, percentages, or negations (Section 10.1). Next, you measure evaluative tone without letting general English dictionaries punish ordinary words like *"liability"* and *"tax"*, and without letting upbeat prepared scripts drown out buried warnings (Section 10.2). Once you can score a sentence, you still need to know *which company* and *which theme* it is actually about—so you chain entity extraction, linking, coreference, and topic modelling into one queryable pipeline (Section 10.3). Finally, the *Meridian Securities* lab stress-tests every design choice end to end and reminds you where hype meets trading-desk reality (Section 10.4).

---

# 10.1 Text Preparation and Representation: Turning Market Prose into Numbers

Institutional finance runs on five main document streams, each with its own rhythm and hidden traps: **earnings call transcripts** (split into scripted *prepared remarks* and unscripted *analyst Q&A*), **regulatory filings** like annual reports, 10-K, and 10-Q disclosures (filed with **SEBI** in India or the **SEC** in the US, packed with legal disclaimers), **analyst equity research reports** (buy/hold/sell notes and forecasts), **central bank statements and minutes** (e.g., **RBI** or the US Federal Reserve, parsed for **hawkish** rate-hike tone vs. **dovish** growth-supportive tone), and **news wires, press releases, and customer complaints** that surface shocks earliest.

Why does a simple headline like *"the company's quarterly earnings beat expectations"* move a stock? Because **consensus expectations** (analysts' average forecast) are already baked into the share price. Beating consensus triggers upward repricing; missing it triggers a sell-off. Here **revenue** is top-line sales and **earnings** is bottom-line profit after costs, interest, and taxes. To let a machine read headlines like this, you have to convert character strings into numbers via **tokenization** and **word embeddings**.

## Tokenization, Preprocessing, and Why Generic Cleaners Break Finance

**Tokenization** chops raw text into discrete pieces—either whole **words**, **sub-word units**, or **characters**. Modern transformer LLMs (coming in Week 11) favor **sub-word tokenization** because it splits rare or newly coined jargon into familiar chunks instead of dumping them into a useless out-of-vocabulary (`OOV`) bucket.

Classical pipelines then apply three cleanup habits: lowercasing, removing punctuation and stop-words (`"the"`, `"is"`, `"and"`), and stemming or lemmatization (`"growing"` and `"grows"` reduced to a shared root). On movie reviews or tweets, those habits are harmless. On financial text, blindly copying them sabotages your signal before modelling even starts.

> [!warning] Destructive Generic Preprocessing
> Standard cleaning scripts strip digits and symbols, collapsing `"+5%"` and `"-5%"` (or `"12 percent growth"` and `"50 percent growth"`) into identical mush. Worse, off-the-shelf stop-word lists delete negators and directional words like `"not"`, `"no"`, `"below"`, `"above"`, `"up"`, and `"down"`. Turn *"earnings came in below expectations"* into *"earnings came expectations"* and you have literally reversed the meaning of the trade.

Financial text also packs heavy shorthand that careless pipelines mangle: **`EBITDA`** (core operating cash-flow proxy before interest, taxes, non-cash equipment **depreciation**, and intangible **amortization**), **`YoY`** (same-quarter comparison a year prior to strip out seasonality), and **stock tickers** like `AAPL` or `TCS` (where lowercasing short tickers like `IT` or `ALL` collides them with everyday words).

And because single words miss multi-word phrases and local flips, pipelines add **$n$-grams**—contiguous slices of $n$ tokens: unigrams ($n=1$), bigrams ($n=2$), and trigrams ($n=3$). Adding bigrams preserves concepts like `"interest rate"`, `"margin compression"`, and `"not profitable"`. Higher-order $n$-grams explode the feature count, so in practice you keep unigrams plus curated or frequency-filtered bigrams.

## Word Embeddings: Giving Tokens Geometric Meaning

Arbitrary integer IDs (`"profit"` $\to 4{,}521$, `"umbrella"` $\to 4{,}522$) invent fake closeness, while one-hot vectors treat every word as equally unrelated. **Word embeddings** fix this by placing every token into a dense vector space ($\mathbf{v}_w \in \mathbb{R}^d$, typically $d \approx 50\text{–}300+$) where related words live near each other. To measure how closely two words point in the same direction, we use **cosine similarity**:

$$
\text{cosine similarity}(\mathbf{u}, \mathbf{v}) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \, \|\mathbf{v}\|} \in [-1, 1]
$$

In plain English, this just measures the angle between two word vectors: near $+1$ means they point the same way (near-synonyms like `"profit"` and `"earnings"`), $0$ means unrelated, and $-1$ means opposite directions.

How do models learn this map without anyone hand-typing a synonym dictionary? Through the **Distributional Hypothesis**: words that keep the same company in sentences tend to share similar meanings. Because `"profit"` and `"earnings"` both show up beside `"quarterly"`, `"beat"`, `"expectations"`, and `"margin"` (profit divided by revenue—not an SVM margin!), their vectors naturally drift together. That lets a classifier trained on *"earnings exceeded expectations"* generalize straight to an unseen headline like *"profits surpassed forecasts"*.

Still, *what* the model reads determines *what* geometry it learns:

| Criterion | General-Purpose Embeddings | Domain-Specific Financial Embeddings |
| :--- | :--- | :--- |
| **Training Corpus** | Web text, encyclopedias, everyday news | Filings, earnings calls, analyst notes, financial news |
| **Availability & Cost** | Ready off the shelf | Trained from scratch or fine-tuned on finance text |
| **Finance Nuance** | Weak on jargon and directional pairs (`"bullish"` vs. `"bearish"`) | Captures accounting terms and market polarity contrasts |
| **Best Use Case** | Fast prototypes or general text | Production financial NLP systems |

Once you solve *that* problem, another limitation pops up: **static embeddings** (like Word2Vec and GloVe) give each word one frozen vector regardless of sentence context. That breaks under **word-order changes** and **financial polysemy**—everyday words with completely different trading meanings: `"short"` (brief vs. selling borrowed shares), `"call"` (phone call vs. earnings call, call option, or calling a bond), `"default"` (preset vs. failing to pay debt), and `"liquid"` (fluid vs. easy to convert to cash). Resolving those requires **contextual embeddings** from transformers, which Week 11 covers.

---

# 10.2 Financial Sentiment Analysis: Reading Tone Without Getting Fooled

With text properly represented, the next task is **sentiment analysis**: classifying prose as positive, negative, neutral, or a continuous polarity score. Conceptually, it is supervised classification (from Week 6) pointed at language—except accounting prose, legal caution, and market idioms love tripping up naive scorers.

## Lexicons and the Loughran-McDonald Reality Check

The simplest approach is **lexicon-based scoring**: look up every token in a sentiment dictionary ($+1$ positive, $-1$ negative) and add them up. It needs **zero labelled training data**, runs almost instantaneously on basic CPUs, and offers **total interpretability**—a compliance officer can point to the exact words driving a score. Its blind spots are equally clear: negation (`"not bad"`), word order, sarcasm, idioms like **headwinds** (external drags) vs. **tailwinds** (helpful drivers), and—biggest of all—domain mismatch.

Think about what a general English dictionary does to a routine balance sheet or income statement. It flags **`liability`**, **`tax`**, **`cost`**, **`depreciation`**, **`provision`** (bank reserves for expected loan losses), **`capital`** (loss-absorbing equity), **`vice`** (*"Vice President"*), and **`crude`** (*"crude oil"*) as negative! So the genuinely good news *"the company's liability decreased and tax costs fell"* gets slammed with a bearish score.

That exact trap inspired **Tim Loughran and Bill McDonald**. Analyzing **$10{,}000$ corporate filings ($1994\text{–}2008$)**, they discovered that **nearly three-quarters ($\approx 75\%$) of words marked negative by the general Harvard Dictionary are not negative in finance**. Their calibrated **Loughran-McDonald financial lexicon** fixed this by validating financial wording directly against stock returns, trading volume, and volatility.

## Machine Learning and Aspect-Based Sentiment

When you need nuance—negation, word order, subtle phrasing—you step up to **machine learning-based sentiment**, training supervised models (from logistic regression on TF-IDF $n$-grams to RNNs and transformers) on labelled financial text.

| Dimension | Lexicon-Based Approach | Machine Learning-Based Approach |
| :--- | :--- | :--- |
| **How It Works** | Dictionary lookup + aggregation rules | Supervised model trained on labelled text |
| **Labelled Data** | None once a finance lexicon exists | Hundreds to thousands of labels (less for LLMs) |
| **Interpretability** | **Very high** — every flagged word is visible | **Lower** for deep models (linear TF-IDF stays readable) |
| **Context & Negation** | Weak by default without extra rules | Strong — learns context, order, and negation |
| **Domain Adaptation** | Needs finance lexicon (Loughran-McDonald) | Adapts well, though vulnerable to unseen `OOV` phrasing |
| **Compute & Latency** | Extremely fast, minimal hardware | Deep training can be heavy on tight hardware |

> [!note] Practical Hardware Trade-Off
> When local compute or latency budgets are tight, a finance-calibrated lexicon or lightweight linear TF-IDF classifier often beats a heavy deep model that takes hours to train.

Even a smart sentence scorer hits a snag on mixed news: *"Top-line revenue surged $18\%$ on strong enterprise demand, though surging cloud infrastructure costs compressed operating margins."* Collapsing that into one "neutral" score hides the whole story. **Aspect-Based Sentiment Analysis (ABSA)** solves this by breaking the text into target aspects—*revenue*, *costs*, *margins*, and **corporate guidance** (management's official forward-looking forecast)—and scoring each separately.

## Where the Signal Actually Hides in Long Documents

Scoring real corporate filings requires three structural instincts:
- **Granularity (Sentence vs. Document):** An earnings call blends three regimes: scripted, upbeat **prepared remarks**; zero-signal **procedural and legal boilerplate**; and unscripted **analyst Q&A**, where tough questions draw out hedged warnings. Averaging the whole transcript lets boilerplate and optimism bury the warning. Scoring at **sentence/section level** and tracking the **Q&A-minus-prepared gap** preserves it.
- **Forward-Looking vs. Historical Statements:** Markets price the future, so *"we expect continued growth next year"* moves prices far more than *"revenue grew 12 percent last quarter"*. Pipelines isolate forward-looking lines with cues like `"expect"`, `"anticipate"`, `"plan to"`, `"outlook"`, and `"next quarter"`.
- **Document-Specific Reality:** High-frequency news tone drives temporary price moves and **higher two-way trading volume**—amplifying panic during scandals (such as India's 2009 **Satyam** accounting fraud). Meanwhile, in annual report **MD&A** (*Management Discussion and Analysis*) sections, lawyers sanitize bad news into cautious prose, so **period-over-period shifts in wording** spot emerging trouble much better than standalone scores.

## Honest Limits and Trading-Desk Governance

> [!warning] Never Treat Sentiment as an Oracle
> 1. **Tone is not fact:** Executives try to sound confident even while fundamentals decay.
> 2. **Priced in & alpha decay:** Public news is rapidly digested by fast traders, eroding standalone excess returns (**alpha**—distinct from statistical Type I error $\alpha$). Live feeds also carry rumor and manipulation noise.
> 3. **Human-in-the-loop required:** Sentiment belongs alongside accounting fundamentals and quant signals, not on an autonomous trading switch.

The worked **SBI earnings-desk example** makes this concrete. Imagine running an $₹8{,}000\text{ crore}$ ($\approx \$1\text{B}$) desk of five traders pitched a vendor's news-sentiment model claiming accurate next-day calls ahead of State Bank of India's earnings. Before risking a rupee, enforce five checks: (1) **look-ahead leakage audit** (confirm articles published *after* market close didn't leak into same-day predictions), (2) **strict out-of-sample chronological testing**, (3) **noise and narrative-whipsaw stress-testing** (like gold commentary flipping wildly from $> ₹2\text{ lakh}$ to $\approx ₹1.3\text{ lakh}$ per $10\text{ g}$), (4) **$30\text{–}45\text{ days}$ of live shadow/paper trading**, and (5) **human-in-the-loop governance** pairing signals with SBI's loan growth and credit quality.

---

# 10.3 Entities, Topics, and End-to-End Pipelines

Once you have sharp sentence-level sentiment, a new headache shows up immediately: a portfolio manager cannot trade *"overall market positivity"*. They need to know *which company*, *which rupee amount*, *which regulator*, and *which economic theme* every line refers to.

## Named Entity Recognition, Entity Linking, and Coreference

**Named Entity Recognition (NER)** flags real-world spans in text and labels them. Beyond general tags (Person, Organization, Location, Date), financial NER adds **monetary amounts and multiples** (`"38,000 crore rupees"`, `"5%"`, `"10.5x"` where `x` marks a ratio like P/E or Debt/EBITDA), **tickers/instruments** (`AAPL`, `TCS`, `SBIN`), **regulators** (`RBI`, `SEBI`), and **credit ratings** (`AAA` safest down to `BBB-`, the lowest investment-grade tier).

General NER stumbles on finance for three reasons:
1. **Ambiguity:** Is `"Apple"` the tech firm or the fruit? Is `10.5x` valuation or debt leverage?
2. **Multiple surface forms & corporate structure:** `"State Bank of India"`, `"SBI"`, and `"SBIN"` are one firm—yet you still must separate **parents from subsidiaries**, connect **M&A targets** to acquirers, track **exposure** (capital at risk on default or drop), and watch **debt covenants**.
3. **Anaphoric & descriptive references:** Sentence 1 names `"Reliance Industries"`; Sentences 2–5 talk about `"RIL"`, `"the company"`, `"the conglomerate"`, or `"it"`.

Two downstream layers fix items 2 and 3. **Entity linking** maps every variant name, acronym, and ticker to a single canonical ID in a master database. **Coreference resolution** stitches later mentions (`"the company"`, `"it"`) back to the firm introduced earlier. Skip coreference and you silently throw away every earnings verdict that doesn't repeat the company's full legal name! Pair NER + linking + coreference with sentence-level sentiment, and you unlock **entity-level sentiment attribution**—essential for mixed-company news and daily analyst **watchlists**.

## Topic Modelling: Discovering Latent Themes

While sentiment and NER answer *tone* and *who*, **topic modelling** is an **unsupervised** method that discovers *what* a huge unlabelled pile of documents is talking about purely from word co-occurrence. Probabilistic models like **Latent Dirichlet Allocation (LDA)** return two clean outputs:
- **Topic–word distributions:** Ranked word lists per latent cluster (e.g., `"rate"`, `"policy"`, `"central"`, `"inflation"`—which a human analyst labels *Interest Rate Policy*).
- **Document–topic mixtures:** A probability breakdown summing to $1$ per document (e.g., $60\%$ quarterly performance, $25\%$ supply chain, $15\%$ regulatory environment).

Choosing the number of topics **$k$** is a balancing act: too small merges distinct themes into vague soup; too large shatters clean themes into repetitive micro-topics. Practitioners pick $k$ by combining **topic coherence** (how tightly top words co-occur) with **human domain inspection**. In finance, this lets you spot surging themes (like `"supply chain"` chatter quarters before margins squeeze), index massive broker-note archives, and scan filings for emerging litigation or liquidity risks.

## Chaining All Five Layers Together

Production financial NLP isn't five isolated tools—it is one assembly line built to answer structured research questions like: *"What is the sentiment specifically toward Company X, specifically on supply chain themes, over the past 30 days?"*

```mermaid
flowchart LR
    A["1. Finance-Aware Tokenization & Prep"] --> B["2. Embeddings / Vectorization"]
    B --> C["3. NER, Entity Linking & Coreference"]
    C --> D["4. Entity & Forward-Looking Sentiment"]
    D --> E["5. Topic Modelling (LDA)"]
    E --> F["Queryable Research Signal: (Company X, Theme Y)"]
```

In the **Head of Research worked example**, this exact pipeline maps cleanly onto three strategic questions: (1) *Which sentiment tool to trust?* Either Loughran-McDonald or a finance-aware supervised model—never a generic dictionary. (2) *Where do earnings-call warnings hide?* In sentence-level **Q&A**, **Q&A-minus-prepared divergence**, and **forward-looking Q&A statements**. (3) *How to track Company X on Theme Y?* Chain entity linking + coreference, entity-level sentence sentiment, and topic filtering.

---

# 10.4 Inside the Meridian Securities Lab: Testing the Full Stack

The Week 10 lab (`Week10_ELC_Starter.ipynb`) puts you in the seat of a data scientist at **Meridian Securities** to test those exact three questions empirically. The lab uses **synthetic data** built around six fictional firms (`companies.csv` as the **security master table**), strictly separates `train`, `test_same` (familiar templates), and `test_new` (unseen wording), and locks `articles_gold.csv` strictly for evaluation—never as a feature or rule. Because synthetic prose is cleaner than live markets, the lab validates *pipeline mechanics*, not live trading profits.

## What Each Lab Step Proved

To measure sentence polarity in earnings calls, Step 4 converts classifier probabilities into one net score:

$$
s = P(\text{positive}) - P(\text{negative}) \in [-1, +1]
$$

In plain English, this just subtracts bearish confidence from bullish confidence, putting every sentence on a clean scale from $-1$ (pure negative) to $+1$ (pure positive), with $0$ as neutral.

For evaluating topic quality in Step 6, the lab uses **Normalized Pointwise Mutual Information (`NPMI`)** over the top $M=8$ words per topic. In plain English, `NPMI` sits in $[-1, +1]$ and asks whether a topic's top words actually show up in the same articles ($+1$ = always together, $0$ = independent, $-1$ = never together).

| Lab Step | Experiment | Key Finding / Checkpoint |
| :--- | :--- | :--- |
| **Step 1: Preprocessing** | `generic_prep` vs. `fin_prep` (preserving `NUM`, `+/-`, `%`, negators, directional cues) | Label collisions drop from **94 → 51**; `test_same` accuracy jumps **$0.898 \to 0.963$** |
| **Step 2: Lexicons & VADER** | General lexicon, VADER, and finance lexicon (+ negation flip) on neutral accounting lines | General lexicon & VADER misread `liability`, `tax`, `cost`, `debt`, `pension` as negative; finance lexicon handles them cleanly and stays steady on `test_new` |
| **Step 3: Supervised Classifier** | `TF-IDF` + `LogisticRegression`, unigrams vs. bigrams | 5-fold CV macro-F1 $\approx 0.956$ and `test_same` $\approx 0.963$, yet **drops on `test_new`** as `OOV` grows—CV masks unseen-wording shift |
| **Step 4: Call Granularity** | 500 calls $\times$ 16 sentences predicting next-quarter `guidance_cut_next_quarter` | Whole-call averages dilute signal; **Q&A tone, forward-looking Q&A, and Q&A–prepared gap** carry it (don't over-read tiny AUC gaps on 500 calls) |
| **Step 5: Entity Linking** | Variants A (full name/ticker) $\to$ D (adds short names, descriptors, contextual coreference, `G20 ` disambiguation) | Variant A hits **$\approx 0.77$ entity-sentiment accuracy** (hidden by high article-level recall!); **Variant D reaches `1.00` P/R and $\approx 1.00$ entity-sentiment accuracy** |
| **Step 6: LDA Topics** | Sweep $k \in \{3, 4, 5, 6, 8, 10, 14\}$ using `NPMI`, perplexity, NMI, and word inspection | Maximizing `NPMI` alone over-fragments themes; combine metrics with human judgement |
| **Step 7: Integration** | `query(ticker, theme, days=None)` vs. gold `{-1, 0, +1}` means | Use **rank correlation** (continuous $s$ vs. discrete gold scale); 30-day windows suffer high small-sample noise |
| **Step 8: `spaCy` Stretch** | Generic `en_core_web_sm` `ORG` extractor vs. Linker D | Finds unseen orgs without rules, but outputs unnormalized spans and misses tickers—still needs a security master + linker |

> [!summary] The Final Step 9 Memo & Bridge to Week 11
> Step 9 wraps everything into a jargon-free $150\text{–}250$ word memo to the Head of Research: trust domain-adapted sentiment (watching for unseen wording), look in earnings-call Q&A rather than whole transcripts, pair entity linking with topics for `(Company, Theme)` tracking while respecting 30-day sample noise, and never skip synthetic-data caveats, look-ahead audits, out-of-sample testing, and human oversight. **Week 11** then leaps from extractive pipelines to **Generative AI, LLMs, RAG, and Responsible Governance**—bringing hallucination, confidentiality, and model-risk controls to center stage.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Tokenization / Sub-word** | Splitting text into addressable units (words, sub-word chunks, characters); sub-words avoid `OOV` failures |
| **`EBITDA` / `YoY`** | Operating cash-flow proxy (before interest, tax, depreciation, amortization) / year-over-year seasonal comparison |
| **Hawkish / Dovish** | Central bank tone favoring higher rates against inflation vs. steady/lower rates to support growth |
| **Consensus Expectations** | Average analyst forecast already priced into a stock; beating/missing drives repricing |
| **Distributional Hypothesis** | Words sharing similar surrounding contexts have related meanings and nearby vectors |
| **Cosine Similarity** | Vector alignment metric in $[-1, 1]$ measuring semantic closeness |
| **Loughran-McDonald Lexicon** | Finance-calibrated sentiment dictionary built from 10,000 filings ($1994\text{–}2008$); fixes Harvard's $\approx 75\%$ false-negative problem |
| **ABSA** | Aspect-Based Sentiment Analysis—separate polarity scores per topic (e.g., revenue vs. margins vs. guidance) |
| **Corporate Guidance** | Management's official forward-looking forecast; cutting it triggers sell-offs |
| **MD&A** | Management Discussion and Analysis filing section where period-over-period wording shifts reveal risk |
| **Alpha Decay** | Erosion of excess return (investing alpha, not Type I error $\alpha$) as markets quickly price in public news |
| **NER / Entity Linking / Coreference** | Find entity spans / map variants (`SBI`, `SBIN`) to one canonical ID / link pronouns & descriptors (`"the bank"`, `"it"`) |
| **Security Master Table** | Canonical registry mapping legal names, tickers, short names, and descriptors |
| **LDA & `NPMI`** | Unsupervised topic model producing topic–word and doc–topic distributions; `NPMI` in $[-1, +1]$ scores word co-occurrence coherence |
| **Headwinds / Tailwinds** | External drags hurting performance vs. favorable drivers lifting it |
| **`AAA` / `BBB-`** | Highest credit quality (lowest default risk) vs. lowest investment-grade credit tier |

## If Asked in the Exam

1. **"Why shouldn't we use off-the-shelf NLP tools on financial text?"**
   - Cite *two* failures: (a) generic preprocessing strips numbers, signs (`+5%`/`-5%`), negators (`not`), and directional cues (`above`/`below`)—creating label collisions (94 → 51 in the lab); (b) general dictionaries/VADER misread neutral accounting terms (`liability`, `tax`, `cost`, `depreciation`, `provision`)—citing Loughran-McDonald's $\approx 75\%$ finding across 10,000 filings.
2. **"How do you extract sentiment properly from long earnings calls or filings?"**
   - Contrast prepared remarks, legal boilerplate, and unscripted analyst Q&A. Recommend sentence/section-level scoring, Q&A-minus-prepared divergence, forward-looking cue filtering (`expect`, `outlook`, `next quarter`), ABSA for mixed sentences, and period-over-period wording shifts in MD&A.
3. **"Compare lexicon-based vs. ML-based sentiment (and static vs. contextual embeddings)."**
   - Lexicon: zero labels, fast, fully interpretable, weak on negation/context. ML: handles context/negation, needs labelled data and compute, vulnerable to unseen `OOV` wording (shown by `test_same` vs. `test_new`). Static embeddings (Word2Vec/GloVe) fail on polysemy (`short`, `call`, `default`, `liquid`)—preview contextual embeddings (Week 11).
4. **"How do you build a pipeline answering 'sentiment toward Company X on Theme Y'?"**
   - Lay out the 5-layer chain: finance-aware preprocessing → embeddings/vectors → NER + entity linking + coreference (citing Variant A's `0.77` vs. Variant D's `~1.00` entity-sentiment accuracy) → entity-level sentence sentiment → LDA topic modelling (`k` chosen by coherence + human inspection). Note `spaCy` still needs a security master + linker.
5. **"How would you validate a vendor's sentiment-based trading model before going live?"**
   - Give the 5-step governance checklist from the SBI case: look-ahead/timestamp leakage audit, strict out-of-sample chronological testing, noise/whipsaw stress test, $30\text{–}45$ days shadow/paper trading, and human-in-the-loop integration with fundamentals.

## Common Traps to Avoid

- **Confusing article-level recall with entity-sentiment accuracy:** A naive linker (Variant A) looks fine on article recall because opening lines use full names, yet misses follow-up sentences using `"the bank"` or short names—crashing entity-sentiment accuracy to $\approx 0.77$.
- **Trusting stratified CV to catch distribution shift:** In Step 3, 5-fold CV macro-F1 ($\approx 0.956$) looked great, yet sparse TF-IDF still dropped on unseen wording (`test_new`) due to `OOV` terms.
- **Picking LDA's $k$ blindly by maximizing `NPMI`:** Over-optimizing statistical coherence fragments coherent themes into noisy micro-topics; always inspect top words manually.
- **Treating finance `alpha` or `margin` like stats/ML terms, or trusting unverified short windows:** Investing *alpha* is excess return (not Type I error $\alpha$); corporate *margin* is profit/revenue (not SVM margin); and 30-day news slices suffer high small-sample variance.
