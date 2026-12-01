# 10.1 Text Preparation and Representation: Tokenization and Word Embeddings

## The Shift from Structured Numbers to Unstructured Financial Text

Across earlier modules, our machine learning workflows operated strictly on structured, tabular numerical data—predicting credit scores, estimating fraud probabilities, and forecasting market volatility. Financial markets, however, are saturated with another massive source of information that arrives continuously as raw, unstructured text: earnings call transcripts, financial news articles, analyst research reports, formal regulatory filings, management statements, and customer complaints. Every day, thousands of these documents carry genuine signals about a firm's prospects, often surfacing well before hard accounting numbers are reported.

Why can we not feed an earnings headline such as *"the company's quarterly earnings beat expectations"* directly into a logistic regression model or a neural network? At its core, every machine learning algorithm evaluates a mathematical function over numerical inputs; raw strings of characters have no algebraic meaning to a model. Before we can perform sentiment classification, extract named companies and figures, or uncover latent themes across thousands of filings, we must transform raw text into clean, structured, numerical representations. That transformation begins with two foundational pillars: **tokenization** (breaking raw text into addressable pieces) and **word embeddings** (mapping those pieces into semantically meaningful numerical vectors).

## Tokenization and Financial Text Preprocessing

### What Is Tokenization?

Before a system can count frequencies, identify negation, or construct vectors, it must segment a continuous stream of characters into discrete building blocks.

> [!abstract] Definition: Tokenization
> **Tokenization** is the foundational text-processing step of decomposing a raw string of text into smaller, discrete, individually addressable units called **tokens**. Depending on the granularity of the tokenizer, tokens may correspond to:
> 1. **Words** (e.g., `"revenue grew 12 percent."` $\to$ `["revenue", "grew", "12", "percent", "."]`),
> 2. **Sub-word units** (breaking rare or compound words into smaller recurring character sequences), or
> 3. **Individual characters**.

While splitting a sentence into five tokens might appear almost trivially simple, every downstream natural language processing (NLP) operation depends on it. You cannot build a bag-of-words representation, look up a sentiment lexicon, or train embeddings without first defining what the atomic units of your text actually are.

Modern NLP architectures—including the transformer-based large language models (LLMs) examined in Module 11—rely heavily on **sub-word tokenization**. Rather than maintaining a rigid dictionary of whole words where any unfamiliar term is collapsed into a single unusable "unknown" (out-of-vocabulary, or OOV) token, a sub-word tokenizer breaks unfamiliar or rare words into smaller, meaningful pieces it *did* encounter during training. This gives the model a principled way to interpret novel compound terms, morphological variants, or newly coined financial expressions.

### Standard Text Preprocessing Steps

In classical text pipelines, tokenization is typically paired with several cleaning steps aimed at reducing noise and representational redundancy:

1. **Lowercasing:** Converts all characters to a consistent case so that `"Revenue"` at the beginning of a sentence and `"revenue"` in the middle are mapped to the exact same token rather than two distinct entries.
2. **Punctuation and Stop-Word Removal:** Strips out punctuation marks and high-frequency, low-information words such as `"the"`, `"is"`, and `"and"` that often add computational overhead without contributing substantive topic or sentiment signal.
3. **Stemming and Lemmatization:** Reduces inflected word forms to a shared base or root so that `"grew"`, `"growing"`, and `"grows"` are recognized as expressions of the same underlying concept rather than three unrelated tokens.

Not every preprocessing step belongs in every pipeline, however. Applying standard, off-the-shelf cleaning blindly to financial documents can silently destroy the very signal you are trying to extract.

### Why Financial Text Requires Special Care

Think carefully about what happens when a generic text-cleaning script encounters a quarterly earnings release. Standard pipelines built for everyday web pages or product reviews make assumptions that break down immediately in finance.

> [!warning] Pitfall: Destructive Generic Preprocessing on Financial Text
> Applying off-the-shelf general-purpose text preprocessing to financial documents routinely destroys critical directional, numerical, and domain signals:
> - **Stripping numbers and signs:** Many generic pipelines discard all digits and mathematical symbols. Doing so makes `"12 percent growth"` indistinguishable from `"50 percent growth"`, and collapses `"+5%"` and `"-5%"` into identical noise.
> - **Generic stop-word lists:** Standard stop-word dictionaries frequently remove negation and directional prepositions such as `"not"`, `"no"`, `"below"`, `"above"`, `"up"`, and `"down"`. Individually, words like `"below"` or `"not"` carry no standalone emotion, yet in financial sentences—such as *"earnings came in below expectations"*, *"our sales were below last quarter"*, or *"we did not meet our revenue projection"*—removing them strips away or completely inverts the true sentiment of the statement.

Beyond numbers and stop words, financial text is densely packed with **domain-specific vocabulary, abbreviations, and jargon**. Acronyms such as `EBITDA` (Earnings Before Interest, Taxes, Depreciation, and Amortization) or `YoY` (Year-over-Year), along with stock ticker symbols like `AAPL` or `TCS`, carry precise financial definitions. A general-purpose tokenizer trained on everyday web news may fragment these terms into meaningless sub-pieces or treat them as completely unknown tokens. Because tokenization sits at the very base of the NLP stack, errors introduced here propagate directly into sentiment analysis, entity recognition, and topic modelling. Consequently, serious financial NLP systems either build custom finance-aware preprocessing rules or fine-tune their tokenizers directly on large corpora of financial documents.

### N-Grams: Capturing Word Sequences

Treating tokens completely independently—as an unordered "bag of words"—misses an essential feature of human language: meaning frequently resides in the *sequence* of adjacent words rather than in isolated terms.

> [!abstract] Definition: N-Gram
> An **$n$-gram** is a contiguous sequence of $n$ adjacent tokens extracted from a piece of text:
> - A **unigram** ($n = 1$) consists of a single token (e.g., `"interest"`, `"rate"`).
> - A **bigram** ($n = 2$) groups pairs of consecutive tokens (e.g., `"interest rate"`, `"not profitable"`).
> - A **trigram** ($n = 3$) groups triples of consecutive tokens.

In finance, bigrams solve two pervasive problems simultaneously. First, they preserve multi-word technical concepts: `"interest rate"` as a bigram carries a precise macroeconomic meaning that `"interest"` and `"rate"` evaluated separately cannot capture. Second, they preserve local negation: `"not profitable"` correctly flips the positive polarity that `"profitable"` alone would falsely imply. Because enumerating all higher-order $n$-grams causes the feature space to explode computationally, practical financial text pipelines commonly combine unigrams with a curated or frequency-filtered set of bigrams, capturing key sequential meaning at a manageable computational cost.

## Word Embeddings: From Arbitrary Token IDs to Meaningful Vectors

### Why Vectors Instead of Arbitrary Token IDs?

Once raw text has been segmented into tokens, we still face a fundamental representational question: how do we convert a token like `"profit"` into numbers that a mathematical model can learn from meaningfully?

A naive approach would simply map every word in our vocabulary to an arbitrary integer ID—say, assigning `"profit"` $\to 4{,}521$, `"earnings"` $\to 1{,}082$, and `"umbrella"` $\to 4{,}522$. Notice why a single scalar ID fails completely: arithmetic proximity between arbitrary IDs is meaningless. Under this scheme, `"profit"` ($4{,}521$) appears mathematically adjacent to `"umbrella"` ($4{,}522$) and far away from `"earnings"` ($1{,}082$), telling the model nothing whatsoever about semantic relatedness. Worse still, treating each word as an orthogonal, unrelated category forces the model to treat every distinct pair of words as equally unrelated.

**Word embeddings** solve this problem by representing every token not as a single scalar ID, but as a dense, multi-dimensional numerical vector where each dimension encodes a learned semantic aspect of the word.

> [!abstract] Definition: Word Embedding
> A **word embedding** is a learned mapping that assigns each token $w$ in a vocabulary $V$ to a dense real-valued vector $\mathbf{v}_w \in \mathbb{R}^d$ (typically with dimensionality $d$ ranging from $50$ to several hundred), structured such that words with similar meanings or syntactic roles occupy nearby regions of the $d$-dimensional vector space.

In a well-trained financial embedding space, the vectors for `"profit"` and `"earnings"` sit close together, while the vector for `"umbrella"` sits far away. To quantify how closely two word vectors $\mathbf{u}, \mathbf{v} \in \mathbb{R}^d$ are related, models typically compute their **cosine similarity**, which measures the cosine of the angle between the two vectors:

$$
\text{cosine similarity}(\mathbf{u}, \mathbf{v}) = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \, \|\mathbf{v}\|}
$$

In plain terms, cosine similarity equals $1$ when two vectors point in the exact same direction (high semantic similarity), $0$ when they are orthogonal (unrelated), and $-1$ when they point in opposite directions. Rather than viewing every pair of distinct tokens as equally distant, a downstream model can now leverage continuous geometric relationships across the entire vocabulary.

### How Embeddings Are Learned

How does an algorithm discover that `"profit"` belongs near `"earnings"` without a human linguist manually encoding millions of pairwise relationships? The core principle is captured by a famous linguistic maxim:

> [!theorem] The Distributional Hypothesis
> *"A word is known by the company it keeps."* Words that frequently appear in similar surrounding contexts across a large corpus of naturally occurring text tend to share related meanings and are therefore mapped to proximate vectors in embedding space.

Embedding algorithms train automatically across massive text corpora by predicting a word from its neighboring context words (or vice versa). Because `"profit"` and `"earnings"` repeatedly appear alongside the same financial neighbors—terms like `"quarterly"`, `"beat"`, `"expectations"`, `"margin"`, and `"growth"`—the optimization procedure naturally pushes their vectors into the same neighborhood of $\mathbb{R}^d$. No manual semantic labelling is required; the geometric structure emerges directly from statistical co-occurrence patterns in real text.

### Pre-Trained General-Purpose vs. Domain-Specific Financial Embeddings

When building a financial NLP system, practitioners choose between two broad strategies for obtaining word embeddings:

| Criterion | Pre-Trained General-Purpose Embeddings | Domain-Specific Financial Embeddings |
| :--- | :--- | :--- |
| **Training Corpus** | Massive general web text, encyclopedias, everyday news | Financial filings, earnings call transcripts, analyst reports, financial news |
| **Availability & Cost** | Freely and widely available off the shelf | Trained from scratch or fine-tuned from general embeddings on financial text |
| **Everyday Relationships** | Captures broad common-language semantics well | Retains or refines general semantics within a business frame |
| **Finance-Specific Nuance** | Often weak; may fail to recognize that `"bullish"` and `"bearish"` are key financial opposites if rare in general text | Reliably captures domain relationships, financial jargon, and directional contrasts |
| **Best Use Case** | Rapid prototyping or general-domain text tasks | Serious production financial NLP applications (either trained or fine-tuned on domain corpora) |

### Why Embeddings Matter for Financial Analysis

The transformative practical advantage of word embeddings is **generalization beyond exact memorized phrasing**. Suppose a supervised sentiment classifier is trained on examples containing the phrase *"earnings exceeded expectations"*, and during deployment it encounters a headline reading *"profits surpassed forecasts"*—an exact wording it never saw during training. A simple word-matching system might fail completely. A model built on financial word embeddings, however, sees that $\mathbf{v}_{\text{profits}} \approx \mathbf{v}_{\text{earnings}}$, $\mathbf{v}_{\text{surpassed}} \approx \mathbf{v}_{\text{exceeded}}$, and $\mathbf{v}_{\text{forecasts}} \approx \mathbf{v}_{\text{expectations}}$. Because the input vectors lie in the same region of vector space, the classifier smoothly generalizes and correctly identifies the positive sentiment.

### Static vs. Contextual Embeddings

Traditional word embeddings (such as static lookup tables) assign **one single, fixed vector** to each unique word regardless of where or how it appears. While a huge leap over arbitrary token IDs, static embeddings cannot resolve **polysemy**—words whose meaning shifts completely depending on context. Consider the word `"bear"`: in *"bear market"*, it signals a prolonged decline in asset prices, whereas in *"bear in the forest"*, it refers to a literal animal. Likewise, as highlighted in financial text analysis, a single word or sentence changes meaning drastically depending on surrounding words and word order (for example, *"he is a good boy"* is a declarative assertion, whereas reordering the exact same tokens into *"is he a good boy?"* transforms it into an uncertain question).

> [!note] Preview of Contextual Embeddings (Module 11)
> Modern transformer-based architectures produce **contextual embeddings**: rather than retrieving one frozen vector per word type, the model dynamically computes a different vector for the exact same word depending on the specific surrounding tokens in that sentence. In finance—where terms like `"bear"`, `"short"`, `"call"`, `"default"`, or `"liquid"` shift meaning sharply across contexts—contextual embeddings represent a major leap in representational fidelity.

---

# 10.2 Financial Sentiment Analysis: Methods, Applications, and Real-World Limits

## Foundations of Sentiment Analysis

With text tokenized and represented numerically, we arrive at our first major financial NLP application: **sentiment analysis**. Every trading day, thousands of news headlines, analyst notes, regulatory filings, and social media posts discuss publicly listed firms. Human analysts cannot possibly read this entire stream manually. Sentiment analysis automates the screening of textual tone so analysts can focus their scarce attention on high-priority developments.

> [!abstract] Definition: Sentiment Analysis
> **Sentiment analysis** is the task of automatically classifying a unit of text according to the emotional or evaluative tone it expresses—most commonly into **positive**, **negative**, or **neutral** categories, or onto a continuous/finer-grained polarity scale.

Conceptually, sentiment analysis is a **classification problem** (the exact supervised paradigm explored in Module 6), applied to unstructured text inputs rather than tabular numerical features. What makes financial sentiment analysis uniquely demanding is that tone rarely sits inside isolated words alone: surrounding context, syntactic negation, word positioning, and specialized accounting terminology all interact to determine what a statement truly signals.

## Lexicon-Based Approaches and the Loughran-McDonald Financial Lexicon

### How Lexicon-Based Scoring Works

A **lexicon-based approach** is a rule-based text analysis method that relies on a predefined sentiment dictionary—called a **lexicon**—which maps individual words to sentiment polarity scores (e.g., $+1$ for positive words like `"growth"`, $-1$ for negative words like `"decline"`), and sometimes to emotional labels or thematic categories. To score a sentence or document, the system tokenizes the text, looks up each word in the dictionary, and aggregates (sums or averages) the matched scores to produce a composite sentiment value.

Why is this simple lookup approach so widely used as a starting point? First, it requires **zero labelled training data**—a major advantage given how expensive and difficult it is to manually annotate financial text when a single shifted word can alter an entire sentence's meaning. Second, it executes extremely fast with minimal CPU and memory overhead. Third, it offers **very high interpretability**: because every prediction comes directly from a transparent dictionary lookup, an analyst or compliance officer can inspect the exact words driving a document's score.

At the same time, naive lexicon scoring suffers from severe structural weaknesses:

- **Negation blindness:** A basic word-counting lexicon sees `"not bad"` as containing the negative word `"bad"` and mistakenly scores the phrase negatively, unless explicit negation-handling rules are engineered.
- **Insensitivity to word order, sarcasm, and idioms:** Because lookup treats sentences largely as bags of words, it struggles to distinguish declarative statements from questions (e.g., *"he is a good boy"* vs. *"is he a good boy?"*) and consistently misreads sarcastic remarks or idiomatic expressions.
- **Severe domain mismatch with general-purpose dictionaries:** Everyday sentiment dictionaries systematically misclassify standard, neutral financial and accounting vocabulary.

### The Loughran-McDonald Financial Lexicon

General-purpose dictionaries fail dramatically on corporate filings because everyday English assigns negative connotations to words that are completely neutral technical terms in accounting. Consider the words **`liability`**, **`tax`**, and **`cost`**. In ordinary conversation, calling something a "liability" is strongly negative; on a corporate balance sheet or income statement, however, liabilities, taxes, and costs are routine, neutral line items reported by every healthy company.

To quantify and resolve this systematic mismatch, researchers **Tim Loughran and Bill McDonald** conducted a landmark empirical study analyzing **$10{,}000$ corporate filings spanning the period $1994\text{–}2008$**. Their key finding exposed the hazard of off-the-shelf lexicons in finance: **nearly three-quarters ($\approx 75\%$) of the words tagged as negative by the widely used general-purpose Harvard Dictionary are not typically negative in a financial context.**

In response, they constructed the **Loughran-McDonald financial lexicon**, a specialized domain-specific word list tailored to corporate disclosures and financial reporting, and empirically linked these financial word categories to real market outcomes—including **stock returns, trading volume, and volatility**. Today, the Loughran-McDonald lexicon serves as a foundational benchmark across both academic financial NLP and institutional quantitative research.

## Machine Learning-Based and Aspect-Based Sentiment Analysis

### Machine Learning-Based Approaches

Rather than relying on static human-curated word lists, **machine learning-based sentiment analysis** trains a supervised classification model (ranging from regularized linear models over TF-IDF $n$-grams to deep neural networks such as RNNs or modern transformers) directly on **labelled examples** of financial text where the ground-truth sentiment is already known.

Typically, hundreds to thousands of annotated examples are required to train a traditional supervised sentiment classifier effectively. By feeding word embeddings (or finance-aware TF-IDF unigrams and bigrams) as input features, the model learns nuanced, context-dependent decision boundaries directly from data. Provided it has seen sufficient representative training examples, an ML classifier handles negation, word order, complex phrasing, and subtle financial context far more accurately than a rigid dictionary. Looking ahead to Module 11, modern LLMs push this capability further by achieving strong zero-shot or few-shot sentiment classification with minimal task-specific labelling.

### Comparing Lexicon-Based vs. Machine Learning-Based Sentiment Analysis

Choosing between a lexicon and a machine learning classifier depends directly on data availability, interpretability requirements, and computational constraints:

| Dimension | Lexicon-Based Approach | Machine Learning-Based Approach |
| :--- | :--- | :--- |
| **Core Mechanism** | Predefined sentiment dictionary + rule-based word lookup and score aggregation | Supervised ML or deep learning model trained on labelled text examples (often using embeddings or TF-IDF features) |
| **Labelled Data Needed** | None (ready out of the box once a domain lexicon exists) | Substantial annotated data (typically hundreds to thousands of labelled examples; less for modern pretrained LLMs) |
| **Interpretability** | **Very high** — exact word scores driving the final result are immediately transparent | **Lower** (especially for deep neural models), though linear models over TF-IDF offer inspectable feature weights |
| **Context, Word Order & Negation** | Weak by default; struggles with negation, sarcasm, idioms, and word order changes | Strong — learns context, word order, and negation patterns from training data |
| **Domain Adaptation** | Requires a finance-specific lexicon (e.g., Loughran-McDonald) to avoid misreading accounting terms | Learns financial phrasing from labelled financial corpora, though vulnerable to unseen/out-of-vocabulary wording |
| **Compute & Latency** | Extremely fast; minimal CPU and memory requirements | Training (especially deep neural models) can be compute-intensive and slow on small/local hardware |

> [!note] Practical Deployment Trade-Off: Compute and Infrastructure Constraints
> Model selection in industry is rarely about raw benchmark accuracy alone. As illustrated in real enterprise prototyping (such as building an insurance text prototype on local hardware prior to cloud deployment), training deep neural NLP models on constrained machines can run for hours. When operating on lightweight servers or high-throughput systems already juggling heavy workloads, a fast, domain-tuned lexicon or lightweight linear classifier may be far more practical than a heavy deep learning stack.

### Aspect-Based Sentiment Analysis

Standard sentiment analysis compresses an entire sentence or passage into one aggregate polarity score. In finance, however, a single sentence routinely expresses opposing views about different parts of a business—for instance, management expressing strong optimism about **revenue growth** while simultaneously warning about **rising operating costs**. Averaging those two sentiments into a single blended score yields a muddy "neutral" number that hides both critical signals.

> [!abstract] Definition: Aspect-Based Sentiment Analysis (ABSA)
> **Aspect-based sentiment analysis** decomposes text into distinct target aspects or topics (such as *revenue*, *costs*, *margins*, or *guidance*) and assigns a separate, targeted sentiment score to each aspect independently, rather than producing one blended overall tone.

By disentangling what management is confident about from what management is concerned about, aspect-based methods give analysts a far more granular and actionable diagnostic view.

## Applying Sentiment Analysis to Real Financial Documents

Moving from clean textbook sentences to messy, multi-thousand-word financial documents introduces three crucial design decisions: **granularity**, **temporal orientation**, and **document-specific framing**.

### Granularity: Sentence-Level vs. Document-Level Scoring

An earnings call transcript frequently runs to thousands of words, combining three very different textual regimes: (1) carefully scripted, upbeat **prepared remarks** from the CEO and CFO summarizing the past quarter, (2) neutral, purely **procedural language** (disclaimers, operator introductions), and (3) unscripted, often hedged or cautious exchanges during the **analyst Q&A session**.

Computing a single average sentiment score across the entire transcript washes out this rich internal structure into an uninformative middle-ground number. A far stronger methodology scores the document at the **sentence (or paragraph) level** and then constructs **section-specific aggregations**—separately tracking prepared-remarks sentiment, Q&A sentiment, and the **divergence (gap)** between them. When executives sound polished and optimistic in their scripted opening remarks yet grow defensive, hedged, or negative under live analyst questioning, that gap itself becomes a powerful warning signal that whole-document averaging completely destroys.

### Forward-Looking vs. Historical Statements

In financial markets, *when* an event occurs matters just as much as its tone. Compare two positive sentences:

- **Historical statement:** *"Revenue grew 12 percent last quarter."* (Describes an already-realized, publicly reported fact.)
- **Forward-looking statement:** *"We expect continued growth next year."* (Embeds management's private expectations, judgement, and future uncertainty.)

Because historical results are quickly digested and priced into asset values, markets typically react much more sharply to shifts in **forward-looking sentiment**. Accordingly, production financial NLP systems explicitly flag and separately track forward-looking sentences using linguistic cues such as `"expect"`, `"anticipate"`, `"plan to"`, `"outlook"`, or `"next quarter"`, isolating the higher-value guidance signal from backward-looking recap language.

### Real-World Applications Across Document Types

1. **Financial News and Headlines:** Trading and investment research firms continuously score incoming news feeds to build daily or weekly company- and sector-level sentiment indices. A sudden spike in negative coverage around a firm's supply chain, for instance, can surface weeks before an official earnings miss. Research on **media tone and markets** shows that intense news sentiment exerts a direct—though frequently temporary—impact on asset prices, while driving **higher trading volume in both directions**: extreme pessimism accelerates heavy selling (as seen during sudden corporate scandals like Satyam, where relentless negative news coincided with a dramatic collapse in share price), whereas strong optimism drives surging buying volume.
2. **Analyst Reports and Regulatory Filings (e.g., MD&A):** Applying sentiment analysis to formal filings such as the Management Discussion and Analysis (MD&A) section of an annual report introduces an extra strategic wrinkle. Companies face strong legal, regulatory, and reputational incentives to couch bad news in cautious, heavily lawyered, superficially neutral prose. A standalone absolute sentiment score may therefore miss genuine distress entirely. Sophisticated financial NLP pipelines instead measure **period-over-period changes in language and framing** across successive filings: a subtle shift in how management describes a recurring risk—even while maintaining a broadly neutral surface tone—can serve as a potent early warning indicator.

## Honest Limitations and Trading-Desk Governance

Even with finance-adapted vocabularies and sentence-level granularity, it is essential to stay candid about what sentiment analysis can—and cannot—deliver as a trading signal.

> [!warning] Fundamental Limitations of Sentiment as a Financial Signal
> 1. **Tone Is Not Underlying Fact:** Sentiment measures *how management or media sounds*, not objective business reality. Executives have strong incentives to project confidence even as underlying fundamentals deteriorate—whether from genuine optimism or deliberate spin. While optimistic statements can trigger short-term price pops, those moves evaporate once hard financial numbers reveal weak fundamentals.
> 2. **Information Already Priced In:** By the time news sentiment is detected, aggregated, and measured, the underlying information is often partially or fully reflected in market prices. Standalone trading strategies built purely on sentiment routinely deliver far less real-world alpha than naive historical backtests suggest (echoing the backtesting pitfalls from Module 9).
> 3. **Not a Standalone Oracle:** In institutional practice, text sentiment works best as **one signal combined with fundamental and quantitative inputs**, reinforced by **human-in-the-loop analyst oversight** rather than blind automated execution.

To carry genuine decision value, a financial text signal must satisfy **three strict operational conditions**:

1. **Finance-specific vocabulary handling** (preventing accounting terms, numbers, and negation from being misread),
2. **Scoring at the right level** (sentence/section granularity and proper mapping to the exact company or sector), and
3. **Strict timing discipline** (ensuring text timestamps precede market return windows).

> [!example] Example: Validating a Vendor's News-Sentiment Trading Model
> Suppose you head a trading desk managing $₹8{,}000\text{ crore}$ with a team of five traders preparing positions ahead of State Bank of India's (SBI) upcoming quarterly earnings release. An external analytics vendor pitches a proprietary news-sentiment model claiming that it accurately predicts next-day stock returns for SBI in historical backtests (for instance, accurately calling price moves on historical dates such as 12 November and 16 November). Before deploying this vendor model into live production trading, what verification steps must you enforce?

**Solution:**
Strong historical backtest performance on text-based signals is notoriously easy to manufacture accidentally—or deceptively—so a trading desk head must run a rigorous five-part due-diligence protocol before committing live capital:

1. **Audit Information Timing (Look-Ahead Leakage Check):** Verify the exact timestamp of every text document used in the backtest relative to the return window. Confirm whether the news articles and statements feeding the prediction for a trading day (e.g., 16 November) were actually published *before* the trade execution window, or whether articles released *after* market close leaked into the historical feature set.
2. **Demand Strict Out-of-Sample Testing:** Evaluate the model on completely unseen holdout periods (separate from the training/tuning window) rather than trusting in-sample or heavily tuned backtest curves.
3. **Stress-Test Signal Against Market Noise:** Measure how large the true price signal is relative to everyday market hype and narrative whipsaws. For example, during volatile macro narratives (such as rapid swings in gold sentiment where consensus flips abruptly from expecting a surge above $₹2\text{ lakh}$ per $10\text{ g}$ to bracing for further drops near $₹1.3\text{ lakh}$), noisy media chatter can swamp weak sentiment models. Check how reliably the model behaves under high-noise regimes.
4. **Conduct Forward Shadow / Staging Testing:** Rather than going straight to live execution, run the vendor model in a live staging or paper-trading simulation for an upcoming window (e.g., $30\text{–}45\text{ days}$) to observe true real-time predictive accuracy, latency, and degradation under live market conditions.
5. **Maintain Human-in-the-Loop Governance:** Even if the model passes validation, integrate its output as one structured input alongside fundamental research and analyst judgement—never as an unchecked, standalone buy/sell switch—especially ahead of high-stakes earnings announcements where management tone can diverge sharply from actual numbers. $\blacksquare$

---

# 10.3 Information Extraction and Synthesis: Named Entity Recognition, Topic Modelling, and Integrated Pipelines

## Named Entity Recognition (NER) in Finance

### What Is Named Entity Recognition?

Knowing that a news article sounds strongly negative is useless to a portfolio manager unless the system also knows *which company*, *what dollar or rupee amount*, and *which regulatory body or rating* the article is discussing. Before you can ask *"what does this news stream say about Company X?"*, you need a mechanism that reliably spots Company X inside free-flowing prose and separates it from people, locations, or ordinary words sharing the same spelling.

> [!abstract] Definition: Named Entity Recognition (NER)
> **Named Entity Recognition (NER)** is the NLP task of automatically detecting spans of text that refer to specific real-world named entities and classifying each span into a predefined semantic category.

In general-purpose NLP, standard entity categories include **Person**, **Organization**, **Location**, and **Date**. In financial text, however, analysts depend on an expanded set of **finance-specific entity categories**:

- **Monetary amounts and financial figures:** e.g., `"38,000 crore rupees"`, `"500 crore rupees"`, `"5%"`, `"10.5x"`.
- **Financial instruments and stock ticker symbols:** e.g., `AAPL`, `TCS`, `SBIN`.
- **Regulatory bodies and rating agencies:** e.g., `RBI`, `SEBI`.
- **Credit ratings:** e.g., `AAA`, `BBB-`.

Given the sentence *"Infosys reported revenue of 38,000 crore rupees for the quarter"*, a financial NER model extracts `"Infosys"` as an **Organization** and `"38,000 crore rupees"` as a **Monetary Amount**, turning unstructured prose into structured database records ready for downstream quantitative analysis.

### Key Challenges in Financial NER

Applying a general-purpose NER model—trained primarily on everyday newspaper articles—directly to financial documents exposes three major challenges:

1. **Entity Ambiguity (Polysemy):** Company names frequently collide with everyday words. `"Apple"` may refer to the global technology corporation or to the literal fruit. Disambiguating `"Apple reported quarterly revenue growth"` from a grocery article requires deep sensitivity to surrounding financial context—just as interpreting figures like `10.5x` or `5%` depends on the metrics surrounding them.
2. **Multiple Surface Forms and Entity Linking:** Within a single report or across a news stream, the exact same institution is routinely referenced by its full legal name (`"State Bank of India"`), its common abbreviation (`"SBI"`), and its exchange ticker symbol (`"SBIN"`). Spotting each span is only half the battle; a usable financial system must map all variant surface mentions back to one canonical master record.
3. **Anaphoric and Descriptive References (Coreference):** After naming a firm once, writers naturally avoid repetition by using pronouns or generic descriptors in later sentences—referring to `"Reliance Industries"` as `"the company"`, `"it"`, or `"RIL"`.

These second and third challenges correspond to two indispensable companion tasks that sit immediately downstream of raw NER:

> [!abstract] Definition: Entity Linking (Entity Resolution)
> **Entity linking** (also called **entity resolution**) is the post-NER process of mapping every detected entity mention—whether a full legal name, short name, or ticker symbol—to a single, unique, canonical entity identifier in a master reference database.

> [!abstract] Definition: Coreference Resolution
> **Coreference resolution** is the task of determining when multiple linguistic expressions across a document—such as a company name, an abbreviation, a descriptor (`"the company"`, `"the bank"`), or a pronoun (`"it"`)—refer to the exact same underlying real-world entity.

If a pipeline lacks coreference resolution, information about `"Reliance Industries"` gets artificially fragmented across separate buckets (`"Reliance Industries"`, `"the company"`, `"RIL"`), diluting entity-level metrics and missing critical sentences where sentiment is expressed without repeating the firm's formal name.

### Domain Fine-Tuning and Pairing NER with Sentiment Analysis

Consistent with the central theme of Module 10—domain-adapted tokenizers, domain-trained embeddings, and financial lexicons—general-purpose NER tools serve only as a starting point. **Fine-tuning NER models directly on financial corpora** enables them to recognize domain-specific entities such as regulatory bodies (`RBI`, `SEBI`) and credit ratings (`AAA`, `BBB-`), while dramatically improving contextual disambiguation of ambiguous company names.

NER achieves its highest practical impact when paired directly with sentiment analysis to produce **entity-level sentiment attribution**. Consider a single news article reporting that Company X suffered severe supply disruptions while rival Company Y gained market share and beat forecasts. A whole-article sentiment score blends these opposing stories into meaningless neutrality. Combining NER, entity linking, coreference resolution, and sentence-level sentiment allows the system to attribute the negative tone specifically to Company X and the positive tone specifically to Company Y—powering the targeted company and sector watchlists used by institutional analysts.

## Topic Modelling: Discovering Latent Financial Themes

### What Is Topic Modelling?

Imagine you are handed $10{,}000$ analyst reports or regulatory filings and asked: *"What major themes are analysts discussing across this archive, and how have those themes shifted over the past four quarters?"* You have no pre-existing topic labels, and reading all $10{,}000$ reports manually is impossible.

> [!abstract] Definition: Topic Modelling
> **Topic modelling** is an **unsupervised** NLP technique that automatically discovers latent (hidden, unlabelled) thematic structures across a large collection of documents purely from statistical patterns of word co-occurrence within documents, without requiring pre-labelled training categories.

Notice the sharp methodological contrast with supervised classification (Modules 6–8 and supervised sentiment analysis): in supervised learning, you tell the model the exact target classes in advance; in topic modelling, the algorithm uncovers recurring themes—such as *interest rate policy*, *supply chain disruption*, or *merger and acquisition activity*—entirely on its own because words belonging to the same theme repeatedly co-occur inside the same documents.

### How Topic Model Outputs Are Structured

A fitted topic model (such as Latent Dirichlet Allocation, or LDA) produces two tightly coupled outputs:

1. **Topic–Word Distributions (Ranked Characteristic Words per Topic):** Each discovered topic is represented by a ranked list of words most strongly associated with it. For instance, a topic characterized by top words like `"rate"`, `"policy"`, `"central"`, and `"inflation"` has no built-in human name—an analyst inspects those words and interprets/labels the topic as **Interest Rate Policy**.
2. **Document–Topic Mixtures (Probabilistic Proportions per Document):** Rather than forcing every document into one rigid, mutually exclusive box, a topic model assigns each document a probability distribution across topics. A single earnings call transcript might be estimated as **$60\%$ quarterly performance, $25\%$ supply chain, and $15\%$ regulatory environment**.

This mixture structure mirrors real-world financial reporting accurately: an annual filing or earnings call rarely covers a single isolated theme, and tracking *proportions* lets analysts quantify subtle thematic emphasis.

### Choosing the Number of Topics ($k$)

A pivotal modelling choice when fitting a topic model is selecting the number of topics $k$:

- **Too few topics ($k$ too small):** Distinct real-world themes are forced together into overly broad, muddy catch-all buckets.
- **Too many topics ($k$ too large):** One coherent theme gets fractured into multiple redundant, overlapping sub-topics.

In practice, practitioners select $k$ by combining a quantitative metric—**topic coherence**, which statistically measures how frequently a topic's top words co-occur together and thus how semantically tight/interpretable the topic is—with **direct human domain judgement** (verifying whether the resulting word lists actually represent distinct, meaningful financial themes). Mirroring a recurring lesson across the course, statistical metrics narrow the candidate set, while domain experts make the final structural decision.

### Practical Financial Applications of Topic Modelling

Topic modelling supports three prominent institutional workflows:

1. **Tracking Thematic Shifts Over Time:** Measuring how the share of earnings call discussion devoted to specific themes evolves quarter by quarter—for example, spotting an industry-wide rise in `"supply chain"` discussion well before sector margins compress.
2. **Organizing Large Research Archives:** Structuring massive document repositories so analysts can immediately filter directly to reports focused on a theme of current interest instead of sifting through undifferentiated archives.
3. **Emerging Risk Surveillance in Regulatory Filings:** Systematically scanning filings across an entire portfolio of companies to surface nascent risk themes before they become consensus market concerns.

## Integrating Financial NLP into End-to-End Pipelines

No single NLP technique operating in isolation answers the rich questions investment teams actually care about. Real institutional financial NLP platforms chain every building block from this module into one unified pipeline:

1. **Tokenization & Finance-Aware Preprocessing** cleans incoming articles while preserving numbers, signs, negation, directional cues, and domain jargon.
2. **Embeddings / Vector Representations** convert tokens and $n$-grams into numerical feature spaces that capture semantic similarity.
3. **Named Entity Recognition, Entity Linking & Coreference Resolution** identify every company mentioned in each sentence and map variants (`"State Bank of India"`, `"SBI"`, `"SBIN"`, `"the bank"`) to canonical tickers.
4. **Granular Sentiment Analysis** scores each sentence and attributes tone specifically to the linked entities (and distinguishes forward-looking cues where relevant).
5. **Topic Modelling** assigns thematic mixtures (and dominant themes) to each article.

By combining all five layers, an analyst can automatically answer highly targeted operational queries such as:

> *"What is the current sentiment specifically toward Company X, specifically regarding supply chain themes, over the past 30 days?"*

> [!example] Example: Answering the Head of Research's Three NLP Design Questions
> As Head of Research at an investment firm, you are evaluating whether NLP can provide an early signal from incoming news, filings, and earnings calls. You pose three strategic design questions to your data science team:
> 1. Which sentiment method can we trust on financial wording?
> 2. Where in an earnings call does a warning sign actually show up?
> 3. How can we track how the market is talking specifically about Company X on Theme Y?
>
> Map each question to the appropriate financial NLP architecture and justify the design choice.

**Solution:**
1. **Trusted Sentiment Method for Financial Wording:** Do not use off-the-shelf general-purpose lexicons or libraries directly, because they systematically misclassify neutral accounting terms (`liability`, `tax`, `cost`) as negative. Use either a **finance-specific lexicon** such as the **Loughran-McDonald lexicon** (for fast, transparent, label-free baselines) or a **supervised ML sentiment classifier** trained on finance-aware preprocessed text (preserving negation, numbers, and directional words) and financial word embeddings/features—and rigorously validate its generalization on unseen wording.
2. **Locating Warning Signs in Earnings Calls:** Avoid computing a single whole-call average sentiment score, which blends scripted optimism and procedural text with candid disclosures. Score the transcript at the **sentence level** and decompose it by section—specifically tracking **analyst Q&A sentiment**, the **gap between Q&A and prepared remarks**, and **forward-looking Q&A statements**—while optionally pairing with topic modelling to see which themes trigger negative/hedged executive responses.
3. **Tracking Market Discussion of Company X on Theme Y:** Combine **three complementary NLP modules** in a single pipeline: (a) **Named Entity Recognition + Entity Linking + Coreference Resolution** to accurately tie every company mention (full name, short name, ticker, descriptor) to Company X, (b) **Entity-Level Sentiment Analysis** to score the tone specifically directed at Company X (preventing contamination from other firms mentioned in mixed articles), and (c) **Topic Modelling** to identify articles belonging to Theme Y, then aggregate sentiment by `(Company X, Theme Y)` over the desired time window. $\blacksquare$

> [!summary] Module 10 Synthesis: Core Principles of Financial NLP
> 1. **Domain Adaptation Is Non-Negotiable:** From tokenizers and stop words to word embeddings, sentiment lexicons (Loughran-McDonald), and NER models, general-purpose NLP defaults routinely misfire on financial jargon, numbers, negation, and accounting terms.
> 2. **Granularity Preserves Signal:** Sentence-level, section-level (Prepared vs. Q&A), aspect-level, forward-looking, and entity-level scoring prevent critical warning signs from being averaged away.
> 3. **Pipeline Composition Unlocks Actionable Intelligence:** Individual tools (tokenization, embeddings, sentiment, NER, topic modelling) become truly powerful only when chained together—and evaluated honestly alongside fundamental data, timing discipline, and human judgement.

---

# 10.4 Experiential Learning: Reading the Market's Language — From Sentences to Signals

## Scenario, Objectives, and Experimental Constraints

In the Week 10 Experiential Learning lab (`Week10_ELC_Starter.ipynb`), you step into the role of a **data scientist in the research technology team at *Meridian Securities***. The Head of Research wants to determine whether unstructured text arriving every week—news, filings, and earnings calls—can provide an early signal for the research desk. Specifically, your investigation must answer three practical questions:

1. **Automated Sentence Tone & Tool Trust:** Can we score sentence tone automatically, and which tool should we trust given analyst warnings that off-the-shelf libraries misread accounting language?
2. **Locating the Earnings Call Signal:** Does the tone of an entire earnings call predict a subsequent guidance cut, or does the predictive signal reside only in specific parts of the call?
3. **Company-by-Topic News Surveillance:** Can we transform a raw news stream into structured queries of the form *"how is the market talking about Company X on Topic Y?"* by combining entity linking, sentiment scoring, and topic discovery?

### Experimental Constraints and Synthetic Data Caveat

The lab enforces three strict methodological rules alongside an important transparency warning:

- **Strict Split Hygiene:** Train supervised models **exclusively** on the `train` split; reserve `test_same` (in-distribution wording) and `test_new` (unseen wording) strictly for evaluation.
- **Gold Annotations for Evaluation Only:** Never feed `articles_gold.csv` into any rule, linker, or topic model as an input feature—use it solely to measure downstream accuracy, precision, recall, and theme agreement.
- **Metrics and Model Selection:** Evaluate classifiers using both **accuracy** and **macro-F1**, using stratified cross-validation on `train` for model selection.

> [!warning] Synthetic Data Caveat
> All text datasets in the lab are synthetically generated from course templates covering six fictional companies. While deliberately engineered to reproduce real-world financial NLP phenomena—accounting vocabulary, negation, directional cues, ambiguous names, mixed-entity articles, and thematic mixtures—the text is significantly cleaner and more regular than live market prose. Empirical conclusions therefore validate pipeline mechanics and evaluation methodology, **not** live market profitability.

## Dataset Schema and Resources

The starter environment uses Python 3.10+ with `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `nltk` (VADER), and optionally `spaCy` (`en_core_web_sm` for Stretch Step 8), running in roughly one minute with `RANDOM_STATE = 42`. The lab integrates eight CSV files:

| File | Volume / Structure | Key Columns / Contents | Analytical Role |
| :--- | :--- | :--- | :--- |
| `sentences.csv` | $3{,}600$ labelled sentences | Text, sentiment label, split (`train`, `test_same`, `test_new`) | Preprocessing audit (Step 1), lexicon/VADER comparison (Step 2), supervised classifier training & OOV shift testing (Step 3) |
| `general_lexicon.csv` | Small teaching dictionary | `word`, `polarity` ($+1$ or $-1$) | Baseline general-purpose lexicon scorer (Step 2) |
| `finance_lexicon.csv` | Small teaching dictionary | `word`, `polarity` ($+1$ or $-1$) | Finance-adapted lexicon baseline (Step 2) |
| `earnings_calls.csv` | $500$ calls $\times$ $16$ sentences each | Call ID, section (prepared remarks vs. Q&A), sentence text | Sentence-level scoring and section/forward-looking feature engineering (Step 4) |
| `call_outcomes.csv` | $500$ call-level records | Call ID, binary target `guidance_cut_next_quarter` | Predicting next-quarter guidance cuts via cross-validated AUC (Step 4) |
| `articles.csv` | $500$ news articles | Article text, date | Entity linking (Step 5), LDA topic modelling (Step 6), integrated pipeline queries (Step 7), spaCy comparison (Step 8) |
| `companies.csv` | $6$ fictional companies | Full name, ticker, short name, descriptor (e.g., *Meridian Bank*, `MRDN`, *Meridian*, *the bank*) | Master entity reference table for progressive linking rules A–D (Step 5) and spaCy evaluation (Step 8) |
| `articles_gold.csv` | $500$ gold records | `entities`, `entity_sentiments`, `primary_theme` | **Evaluation only:** article/entity linking precision & recall, entity-sentiment accuracy, LDA NMI/theme match, pipeline correlation |

## Provided Helper Functions and Mathematical Foundations

The starter notebook provides two reusable utility functions whose mechanics are central to Steps 5 and 6:

1. **Sentence Splitting (`split_sentences`):** Segments multi-sentence article paragraphs cleanly at terminal punctuation followed by whitespace using a regex lookbehind:
   ```python
   re.split(r"(?<=[.!?])\s+", text)
   ```
2. **Normalized Pointwise Mutual Information Topic Coherence (`npmi_coherence`):** Evaluates how tightly the top $M$ words (here $M = 8$) of a discovered LDA topic co-occur across documents in a binary document-term matrix of $N$ documents. For every unordered pair of top-word indices $(i, j)$ with $a < b$, let $p_i = \text{freq}(i)/N$ and $p_j = \text{freq}(j)/N$ denote single-word document probabilities, let $p_{ij}$ denote the fraction of documents containing *both* words $i$ and $j$, and let $\epsilon = 10^{-12}$ prevent $\log(0)$. The pairwise NPMI score is:

   $$
   \text{NPMI}(i, j) =
   \begin{cases}
   \dfrac{\ln\!\left(\dfrac{p_{ij} + \epsilon}{p_i \, p_j}\right)}{-\ln(p_{ij} + \epsilon)}, & \text{if } p_{ij} > 0, \\[10pt]
   -1.0, & \text{if } p_{ij} = 0.
   \end{cases}
   $$

   The topic's coherence score is the arithmetic mean of $\text{NPMI}(i, j)$ across all $\binom{M}{2}$ pairs of top words; higher values indicate that the topic's defining words reliably appear together in the same documents.

## End-to-End Lab Workflow (Steps 1–9)

### Step 1: Generic vs. Finance-Aware Preprocessing and Label Collisions

You first contrast two preprocessing functions feeding an identical `TfidfVectorizer` + `LogisticRegression(max_iter=2000)` pipeline trained on `train` and evaluated on `test_same`:

- **Generic Preprocessing (`generic_prep`):** Retains letters only (`re.findall(r"[a-z]+", ...)`) and removes an aggressive stop-word list that strips articles/prepositions *and* critical financial direction/negation cues (`not`, `no`, `nor`, `below`, `above`, `up`, `down`, `under`, `over`).
- **Finance-Aware Preprocessing (`fin_prep`):** Lowercases text and maps numeric tokens to a placeholder `NUM` while preserving signs (`+NUM%`, `-NUM%`), directional prepositions (`up/down`, `above/below`), and negators (`not/no`), paired with `token_pattern=r"[+-]?NUM%?|[a-z']+"`.

**Key Diagnostic & Checkpoints:** By counting how many distinct training texts collide with a *differently labelled* text after preprocessing—and measuring accuracy specifically on **"cue-only" sentences** matching `r"\b(?:up|down|above|below)\b|[+-]\d"`—you observe directly how generic cleaning collapses opposite-polarity financial statements into identical strings. Expected checkpoints confirm the dramatic gap: **94 label collisions** under generic preprocessing versus **51** under finance-aware preprocessing, lifting `test_same` accuracy from **$0.898$** to **$0.963$**.

### Step 2: Lexicon Baselines and Off-the-Shelf Library Tour (VADER)

Next, you benchmark rule-based and library sentiment tools on both `test_same` and `test_new`:

1. **Custom Lexicon Scorer (`lexicon_predict`):** Sums word polarities ($\pm 1$) from `general_lexicon.csv` and `finance_lexicon.csv`, classifying total $> 0$ as `positive`, $< 0$ as `negative`, and $0$ as `neutral`. You then add an optional **negation rule** in which a trigger word (`not`, `no`, `failed`, `without`, `did`) flips the polarity of the next sentiment-bearing word.
2. **NLTK VADER (`SentimentIntensityAnalyzer`):** Applies standard compound-score thresholds (`compound` $\ge 0.05 \to$ `positive`, $\le -0.05 \to$ `negative`, otherwise `neutral`).
3. **Neutral Accounting Stress Test:** Evaluates every method specifically on neutral accounting statements mentioning `liability`, `Tax expense`, `Costs were allocated`, `Total debt`, or `pension`, and runs VADER explicitly on the diagnostic sentence `"The company's liability decreased and tax costs fell"`.

**Analytical Takeaway:** General-purpose lexicons and off-the-shelf libraries like VADER systematically mislabel routine, neutral accounting prose as negative (mirroring Loughran and McDonald's findings), whereas the finance-specific lexicon—especially when augmented with basic negation handling—avoids accounting false alarms and remains robust even on new wording in `test_new`.

### Step 3: Supervised Sentiment Classifier and Unseen-Wording Generalization

You construct a reusable `make_clf(ngram_range)` pipeline combining `TfidfVectorizer(preprocessor=fin_prep, token_pattern=..., ngram_range=...)` with `LogisticRegression(max_iter=2000)`, comparing **unigrams** `(1, 1)` against **unigrams + bigrams** `(1, 2)`:

- Evaluate via **5-fold stratified cross-validation (macro-F1)** on `train` (checkpoint: CV macro-F1 $\approx 0.956$ for both models).
- Compare accuracy and macro-F1 on `test_same` (checkpoint: accuracy $\approx 0.963$) versus `test_new`.
- Measure the **out-of-vocabulary (OOV) share** (fraction of test sentences containing at least one word absent from `train`) across both test splits, and inspect the `test_new` confusion matrix, strongest positive/negative model coefficients, and concrete misclassified examples.

**Analytical Takeaway:** Stratified cross-validation only resamples partitions drawn from the *same* training vocabulary and template distribution; consequently, it cannot warn you how sharply a bag-of-words TF-IDF classifier degrades when deployed on novel phrasing (`test_new`) with a high OOV rate. Comparing that drop against the finance lexicon's steadier performance on `test_new` highlights why dense domain embeddings, broader training corpora, or hybrid/LLM approaches are needed next.

### Step 4: Granularity in Earnings Calls (Sentence vs. Whole Document)

Using your best classifier from Step 3, you score every sentence across the $500$ earnings calls ($16$ sentences each) via a continuous polarity score:

$$
s = P(\text{positive}) - P(\text{negative})
$$

alongside the predicted categorical label. For each call, you engineer **six call-level features**:

1. **Whole-call mean** score,
2. **Prepared-remarks mean** score,
3. **Q&A mean** score,
4. **Section gap** ($\text{Q\&A mean} - \text{prepared-remarks mean}$),
5. **Share of Q&A sentences predicted negative**, and
6. **Mean score of forward-looking Q&A sentences**, where forward-looking sentences are flagged via the regex:
   ```python
   r"\b(?:expect|anticipate|plan to|outlook|will|next quarter|recover|near term|rule out)\b"
   ```

You then train `LogisticRegression` on each individual feature (and on prepared + Q&A jointly) using **5-fold stratified cross-validation AUC** to predict the binary target `guidance_cut_next_quarter`.

**Analytical Takeaway:** Averaging across the whole call dilutes the informative signal because upbeat prepared remarks drown out cautious Q&A responses. Isolating Q&A tone (and forward-looking Q&A language or the Q&A–prepared divergence) reveals where management hesitation genuinely predicts next-quarter guidance cuts—while also reminding you not to over-interpret tiny AUC differences among closely correlated Q&A metrics on $500$ calls.

### Step 5: Progressive Entity Linking and Entity-Level Sentiment Attribution

Using `companies.csv` (full name, ticker, short name, descriptor), you build `link_article(text, variant)` returning `(sentence, set_of_tickers)` across four progressively sophisticated rule variants:

- **Variant A:** Match full name or ticker only.
- **Variant B:** Variant A + short names (word-boundary, case-sensitive).
- **Variant C:** Variant B + descriptors (case-insensitive) anywhere they appear.
- **Variant D:** Variant C, refined with **contextual coreference and disambiguation rules**—a descriptor links *only* to a company already mentioned earlier in the article, and a short name is ignored when immediately preceded by `G20 ` (preventing false hits like *G20 Summit*).

You evaluate Variants A–D on **two levels** against `articles_gold.csv`:
1. **Article-level set precision and recall** against gold `entities`.
2. **Entity-level sentiment accuracy:** Average classifier sentence scores $s$ across all sentences linked to each company, threshold at $\pm 0.15$ to assign `positive`/`negative`/`neutral`, and compare against gold `entity_sentiments`.
3. **Mixed-article audit:** Restricting to articles mentioning one positive and one negative company, quantify how often a single whole-article sentiment label gets each company right.

**Checkpoints & Analytical Takeaway:** Variant D reaches **$1.00$ precision**, **$1.00$ recall**, and **$\approx 1.00$ entity-sentiment accuracy**, whereas Variant A achieves only **$\approx 0.77$ entity-sentiment accuracy**. Crucially, article-level recall hides Variant A's weakness: an article usually mentions a firm's full name once in the opening sentence (giving high article-level recall), yet subsequent sentences expressing the actual sentiment rely on short names or descriptors (`"the bank"`), which Variant A misses completely! Meanwhile, Variant C over-links unanchored descriptors (hurting precision), and in real financial news these hand-crafted rules would still break on pronouns, typos, ambiguous descriptors shared by two companies in the same article, or novel aliases.

### Step 6: Topic Modelling with LDA and Multi-Criterion Selection of $k$

You construct a document-term matrix from `articles.csv` using `CountVectorizer(stop_words="english", min_df=3, max_df=0.5, token_pattern=r"[A-Za-z]{3,}")` and fit `LatentDirichletAllocation(n_components=k, random_state=42, learning_method="batch", max_iter=60)` for $k \in \{3, 4, 5, 6, 8, 10, 14\}$. For each value of $k$, you compute and plot:

- **Mean NPMI coherence** across the top $8$ words of each topic (using the binary document-term matrix),
- **Perplexity** (held-in/model likelihood fit), and
- **Normalized Mutual Information (NMI)** between each article's dominant topic and gold `primary_theme` (evaluation only).

Finally, you choose $k$, inspect each topic's top words, assign human-interpretable theme names, and measure how frequently the dominant LDA topic matches the true primary theme.

**Analytical Takeaway:** Blindly selecting the $k$ that maximizes NPMI coherence (or minimizes perplexity) can be a mistake: as $k$ grows, coherence may favor overly fragmented sub-topics or fail to align with true underlying thematic boundaries, while too small a $k$ collapses distinct themes together. Combining coherence curves, NMI/structural diagnostics, and human inspection of top word lists identifies the right granularity.

### Step 7: End-to-End Integration — Sentiment Toward a Company on a Theme

Combining your best linker (**Variant D**), best **sentiment classifier**, and chosen **LDA topic model**, you assemble an integrated table of `(article, company, sentiment_score, date, predicted_theme)` and implement `query(ticker, theme, days=None)` to return article count and mean sentiment score for any company–theme pair (optionally filtered to the trailing `days` window).

You compare pipeline mean scores across all six companies on **`supply` (supply-chain)** articles against gold company averages (mapping gold labels `negative`/`neutral`/`positive` to $-1 / 0 / +1$) via correlation, both over the full corpus and restricted to the **last 30 days**.

**Analytical Takeaway:** Comparing **relative rankings / correlations** across companies is more meaningful than comparing raw absolute scores because continuous probability differences $P(\text{positive}) - P(\text{negative})$ sit on a different scale than discrete gold averages ($-1, 0, +1$). Furthermore, zooming into a **30-day window** dramatically shrinks per-company article counts, reducing statistical reliability and making the short-window estimate vulnerable to small-sample noise.

### Step 8 (Stretch): Generic NER (`spaCy`) vs. Custom Domain Linker

In the optional stretch step, you run `spaCy`'s pretrained `en_core_web_sm` model over `articles.csv`, extract all spans tagged `ORG`, measure recall when matching `ORG` strings exactly against the full names in `companies.csv`, and inspect the most frequent `ORG` strings that are *not* company full names.

**Analytical Takeaway:** A generic NER library provides out-of-the-box span discovery for unseen organizations without manual regexes, but it produces noisy, unnormalized strings (capturing regulators, short names, acronyms, or non-company entities as `ORG` while missing tickers or splitting names inconsistently). A curated **company master list** paired with an **entity-linking layer** therefore remains indispensable in financial pipelines to resolve mentions cleanly into investable tickers.

### Step 9 & Reflection: Executive Recommendation to the Head of Research

The lab culminates in a concise, jargon-free **$150\text{–}250$ word recommendation** addressed to the Head of Research synthesizing all findings:

1. Which sentiment approach to deploy and how cautiously to treat its performance on unseen phrasing,
2. Where inside an earnings call predictive warning signs actually live (Q&A vs. whole-call averages),
3. How to assemble company-by-theme news tracking (combining entity linking, sentence sentiment, and topic modelling) and how trustworthy each layer is (including small-sample limits on short lookback windows), and
4. At least **two candid limitations** (including the synthetic nature of the evaluation corpus and the reality that live trading signals require strict timestamp/look-ahead checks, out-of-sample real-market testing, and human analyst oversight).

---

# Skeleton Index

## 10.1 Text Preparation and Representation: Tokenization and Word Embeddings

### The Shift from Structured Numbers to Unstructured Financial Text
- Contrast the data modality of financial NLP with earlier quantitative finance modules, and list key unstructured financial text sources.
- Explain why raw text cannot be consumed directly by machine learning models and state the two foundational steps required to convert raw text into usable inputs.

### Tokenization and Financial Text Preprocessing
**[What Is Tokenization?]**
- Define tokenization and identify the three granularities of tokens.
- Explain how sub-word tokenization handles rare or unfamiliar words compared to rigid whole-word vocabularies.

**[Standard Text Preprocessing Steps]**
- Describe the role of lowercasing, punctuation/stop-word removal, and stemming/lemmatization in standard text preprocessing pipelines.

**[Why Financial Text Requires Special Care]**
- Analyze the effects of applying generic preprocessing pipelines—specifically number stripping and standard stop-word removal—to financial text, illustrating with concrete financial examples.
- Explain why general-purpose tokenizers struggle with financial vocabulary, abbreviations, and ticker symbols, and state the recommended domain-adaptation remedy.

**[N-Grams: Capturing Word Sequences]**
- Define an $n$-gram (including unigrams, bigrams, and trigrams).
- Explain why financial text pipelines often include bigrams alongside unigrams, detailing both the semantic benefits and the computational trade-off.

### Word Embeddings: From Arbitrary Token IDs to Meaningful Vectors
**[Why Vectors Instead of Arbitrary Token IDs?]**
- Explain why assigning arbitrary scalar token IDs fails to capture semantic relationships among financial terms.
- Define a word embedding and explain how vector geometry encodes semantic proximity.
- State the mathematical formula for cosine similarity between two word vectors $\mathbf{u}$ and $\mathbf{v}$, and interpret its values.

**[How Embeddings Are Learned]**
- State the distributional hypothesis underlying word embedding training and explain how embedding algorithms learn semantic relationships automatically from raw text corpora.

**[Pre-Trained General-Purpose vs. Domain-Specific Financial Embeddings]**
- Compare pre-trained general-purpose embeddings and domain-specific financial embeddings across training corpus, availability, handling of financial nuance, and appropriate use cases.

**[Why Embeddings Matter for Financial Analysis]**
- Explain how word embeddings enable a financial NLP model to generalize beyond exact memorized training phrases, giving an illustrative example.

**[Static vs. Contextual Embeddings]**
- Contrast static single-vector word embeddings with contextual embeddings, explaining the problem of polysemy and word-order sensitivity in financial text.

## 10.2 Financial Sentiment Analysis: Methods, Applications, and Real-World Limits

### Foundations of Sentiment Analysis
- Define sentiment analysis and explain how it maps onto the supervised classification paradigm.
- Identify the core linguistic factors that make financial sentiment classification challenging beyond isolated word counting.

### Lexicon-Based Approaches and the Loughran-McDonald Financial Lexicon
**[How Lexicon-Based Scoring Works]**
- Explain the mechanism of lexicon-based sentiment scoring, including its advantages (data requirements, speed, interpretability) and structural limitations (negation, word order, sarcasm/idioms, domain mismatch).

**[The Loughran-McDonald Financial Lexicon]**
- Describe the empirical motivation and historical study behind the Loughran-McDonald financial lexicon, contrasting how general-purpose dictionaries vs. financial lexicons treat routine accounting terms.
- Identify the market outcomes to which Loughran and McDonald linked their finance-specific word lists.

### Machine Learning-Based and Aspect-Based Sentiment Analysis
**[Machine Learning-Based Approaches]**
- Explain how machine learning-based sentiment analysis works, how word embeddings connect to it, and how modern LLMs alter the labelled-data requirement.

**[Comparing Lexicon-Based vs. Machine Learning-Based Sentiment Analysis]**
- Compare lexicon-based and machine learning-based sentiment analysis across mechanism, labelled data requirements, interpretability, handling of context/negation/sarcasm, domain adaptation, and computational/infrastructure constraints.

**[Aspect-Based Sentiment Analysis]**
- Define aspect-based sentiment analysis and explain why it improves upon single overall sentence scores in mixed financial statements.

### Applying Sentiment Analysis to Real Financial Documents
**[Granularity: Sentence-Level vs. Document-Level Scoring]**
- Evaluate the difference between whole-document sentiment scoring and sentence/section-level scoring on earnings call transcripts, focusing on prepared remarks vs. analyst Q&A.

**[Forward-Looking vs. Historical Statements]**
- Distinguish forward-looking financial statements from historical statements, explain how markets react differently to each, and describe how NLP systems isolate forward-looking text.

**[Real-World Applications Across Document Types]**
- Describe how financial news sentiment indices are constructed and analyze the relationship between media tone, asset prices, and trading volume.
- Explain the unique challenge of applying sentiment analysis to formal regulatory filings (such as MD&A sections) and compare tracking period-over-period language changes against relying on standalone absolute sentiment scores.

### Honest Limitations and Trading-Desk Governance
- State and explain the primary limitations of sentiment analysis as a standalone financial signal.
- State the three operational conditions required for financial text to carry a trustworthy trading or research signal.
- **Worked Example (Validating a Vendor's News-Sentiment Trading Model):** Suppose you head a trading desk managing $₹8{,}000\text{ crore}$ with a team of five traders preparing positions ahead of State Bank of India's (SBI) upcoming quarterly earnings release. An external analytics vendor pitches a proprietary news-sentiment model claiming that it accurately predicts next-day stock returns for SBI in historical backtests (for instance, accurately calling price moves on historical dates such as 12 November and 16 November). Determine and justify the mandatory verification and governance steps you must enforce before deploying this vendor model into live production trading.

## 10.3 Information Extraction and Synthesis: Named Entity Recognition, Topic Modelling, and Integrated Pipelines

### Named Entity Recognition (NER) in Finance
**[What Is Named Entity Recognition?]**
- Define Named Entity Recognition (NER) and contrast general-purpose entity categories with finance-specific entity categories.

**[Key Challenges in Financial NER]**
- Explain the specific challenges financial text poses to NER, including entity ambiguity, multiple surface forms, and cross-sentence references.
- Define entity linking (entity resolution) and explain why it is required after raw NER.
- Define coreference resolution and analyze the consequence of omitting it in entity-level financial analysis.

**[Domain Fine-Tuning and Pairing NER with Sentiment Analysis]**
- Analyze the impact of domain fine-tuning on financial NER performance and describe how combining NER with sentiment analysis enables entity-level sentiment attribution.

### Topic Modelling: Discovering Latent Financial Themes
**[What Is Topic Modelling?]**
- Define topic modelling and contrast it with supervised text classification.

**[How Topic Model Outputs Are Structured]**
- Describe the two complementary outputs produced by a fitted topic model and explain why a probabilistic mixture representation suits real financial documents.

**[Choosing the Number of Topics ($k$)]**
- Analyze the trade-off between choosing too few versus too many topics, and explain how topic coherence and human domain judgement are combined to select $k$.

**[Practical Financial Applications of Topic Modelling]**
- Identify and explain three institutional applications of topic modelling across earnings calls, research archives, and regulatory filings.

### Integrating Financial NLP into End-to-End Pipelines
- Trace the complete architecture of an integrated financial news monitoring pipeline combining tokenization, embeddings, NER/linking/coreference, sentiment analysis, and topic modelling, and illustrate the type of multi-dimensional query it enables.
- **Worked Example (Answering the Head of Research's Three NLP Design Questions):** As Head of Research at an investment firm, you are evaluating whether NLP can provide an early signal from incoming news, filings, and earnings calls. You pose three strategic design questions to your data science team: (1) Which sentiment method can we trust on financial wording? (2) Where in an earnings call does a warning sign actually show up? (3) How can we track how the market is talking specifically about Company X on Theme Y? Map each question to the appropriate financial NLP architecture and justify the design choice.

## 10.4 Experiential Learning: Reading the Market's Language — From Sentences to Signals

### Scenario, Objectives, and Experimental Constraints
- Summarize the business scenario at *Meridian Securities*, the three research questions, the data-split and gold-annotation constraints, and the limitations imposed by using synthetic course data.

### Dataset Schema and Resources
- Identify the structure and role of each of the eight lab datasets (`sentences.csv`, `general_lexicon.csv`, `finance_lexicon.csv`, `earnings_calls.csv`, `call_outcomes.csv`, `articles.csv`, `companies.csv`, `articles_gold.csv`).

### Provided Helper Functions and Mathematical Foundations
- Explain the purpose of the `split_sentences` helper and derive/state the mathematical formula for Normalized Pointwise Mutual Information (NPMI) topic coherence over a binary document-term matrix.

### End-to-End Lab Workflow (Steps 1–9)
- **EL Task 1 (Preprocessing Comparison & Label Collisions):** Compare a generic preprocessing pipeline (letters only + stop-word removal including negation and directional words) against a finance-aware pipeline (lowercasing + numeric `NUM` normalization preserving signs, percentages, direction words, and negators) using TF-IDF + Logistic Regression trained on `train` and evaluated on `test_same` and cue-only sentences. Analyze the effect of generic versus finance-aware preprocessing on label collisions and test accuracy, and explain why preprocessing choices matter specifically for financial text.
- **EL Task 2 (Lexicon Baselines & VADER Library Tour):** Implement a word-polarity summation scorer for general and finance lexicons (with and without a negation-flipping rule) alongside NLTK VADER. Evaluate all methods on `test_same`, `test_new`, and neutral accounting sentences (including `"The company's liability decreased and tax costs fell"`). Determine which method to trust for financial text and analyze what VADER's accounting performance demonstrates about off-the-shelf tools.
- **EL Task 3 (Supervised Sentiment Classifier & Unseen-Wording Generalization):** Build a TF-IDF + Logistic Regression pipeline comparing unigrams against unigrams + bigrams using 5-fold stratified CV (macro-F1) on `train`, and evaluate on `test_same` and `test_new` alongside out-of-vocabulary shares, confusion matrices, strongest weights, and misclassifications. Evaluate the limits of cross-validation on training text for estimating performance on new wording, and state what comparing the classifier against the finance lexicon suggests doing next.
- **EL Task 4 (Sentence vs. Whole-Document Earnings Call Analysis):** Score every sentence across $500$ earnings calls using the continuous classifier polarity score, engineer six call-level features (whole-call mean, prepared-remarks mean, Q&A mean, Q&A–prepared gap, negative Q&A share, and forward-looking Q&A mean), and evaluate each via 5-fold stratified CV AUC for predicting `guidance_cut_next_quarter`. Determine where the predictive signal resides, analyze the effect of whole-call averaging on predictive performance, and assess how much weight to place on small differences among Q&A features.
- **EL Task 5 (Progressive Entity Linking & Mixed-Article Sentiment):** Implement four progressive company-linking variants (A: full name/ticker; B: + case-sensitive short names; C: + case-insensitive descriptors; D: contextual prior-mention descriptors + `G20 ` exclusion) and evaluate both article-level set precision/recall and entity-level sentiment accuracy against gold annotations, plus whole-article vs. entity-level accuracy on mixed-sentiment articles. Analyze what each rule gains and costs, evaluate why article-level recall and entity-level sentiment accuracy can diverge across variants, and identify real-world text phenomena that would challenge these rules.
- **EL Task 6 (LDA Topic Modelling & Choosing $k$):** Fit batch LDA across a grid of topic counts $k$ on the articles corpus and evaluate mean top-word NPMI coherence, perplexity, and NMI against gold primary themes; select $k$, inspect top words, name the topics, and measure dominant-topic theme accuracy. Analyze how coherence and theme agreement evolve with $k$, evaluate a rule that selects $k$ solely by maximizing coherence, and justify your chosen $k$.
- **EL Task 7 (Integrated Company–Theme–Time Query Pipeline):** Combine Linker D, the sentiment classifier, and the chosen LDA model into a unified table and implement `query(ticker, theme, days=None)`. Compare all six companies on supply-chain articles against gold averages over both the full dataset and the last $30$ days. Evaluate how well the pipeline recovers the gold picture, compare ranking/correlation evaluation against raw absolute-value comparison, and assess the reliability of the $30$-day view.
- **EL Task 8 (Stretch — Generic NER vs. Custom Linker):** Run `spaCy`'s `en_core_web_sm` model to collect `ORG` entities per article, measure exact-match recall against company full names, and inspect frequent non-company `ORG` strings. Evaluate what a generic NER library provides versus what it misses, and assess the role of a company master list alongside generic NER.
- **EL Task 9 & Reflection (Executive Recommendation):** Draft a jargon-free $150\text{–}250$ word recommendation to the Head of Research specifying the recommended sentiment approach and its unseen-wording caveat, where earnings-call signal resides, how to construct and assess company-by-topic tracking, and at least two honest limitations; reflect on the hardest analytical decision and pre-production checks needed before influencing live trading decisions.
