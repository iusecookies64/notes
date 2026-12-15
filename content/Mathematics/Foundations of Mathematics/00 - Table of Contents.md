# Foundations of Mathematics: From Logic and Sets to Number Systems and Gödel's Theorems

Welcome to *Foundations of Mathematics*, a self-contained, rigorous journey from the bare syntax of formal logic to the construction of all classical number systems, transfinite set theory, computability, and Gödel's Incompleteness Theorems.

Every chapter builds strictly on what precedes it—with **zero circularity and zero forward dependencies**. We begin by designing the logical language of mathematics itself (Chapters 1–2), erect the axiomatic universe of sets inside that logic (Chapter 3), build the natural numbers out of $\emptyset$ and prove every one of their algebraic and prime-factorization laws (Chapters 4–5), ascend into transfinite ordinals and cardinals (Chapters 6–7), extend $\mathbb{N}$ step by step through $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, and $\mathbb{C}$ (Chapters 8–11), and finally turn formal arithmetic inward upon itself—via Turing machines, recursive functions, Gödel numbering, and self-reference—to uncover the inherent limits of formal axiomatic systems (Chapters 12–15).

---

# Architectural Dependency Map

```mermaid
flowchart TD
    Ch1["Ch 1: Propositional Logic"] --> Ch2["Ch 2: First-Order Logic"]
    Ch2 --> Ch3["Ch 3: Axiomatic Set Theory (ZFC)"]
    Ch3 --> Ch4["Ch 4: Constructing Natural Numbers"]
    Ch4 --> Ch5["Ch 5: Arithmetic & Order on N"]
    Ch3 --> Ch6["Ch 6: Orders, Cardinality & AC"]
    Ch5 --> Ch6
    Ch6 --> Ch7["Ch 7: Ordinal & Cardinal Arithmetic"]
    Ch3 --> Ch8["Ch 8: The Integers (Z)"]
    Ch5 --> Ch8
    Ch8 --> Ch9["Ch 9: The Rational Numbers (Q)"]
    Ch6 --> Ch10["Ch 10: The Real Numbers (R)"]
    Ch9 --> Ch10
    Ch6 --> Ch11["Ch 11: The Complex Numbers (C)"]
    Ch10 --> Ch11
    Ch2 --> Ch12["Ch 12: Formal Arithmetic & Non-Standard Models"]
    Ch5 --> Ch12
    Ch5 --> Ch13["Ch 13: Turing Machines & Recursive Functions"]
    Ch8 --> Ch14["Ch 14: Coding, Representability & Arithmetization"]
    Ch12 --> Ch14
    Ch13 --> Ch14
    Ch2 --> Ch15["Ch 15: Godel's Incompleteness Theorems"]
    Ch7 --> Ch15
    Ch14 --> Ch15
```

---

# Global Notation and Conventions

> [!note] Unified Conventions Across All 15 Chapters
> - **Natural Numbers:** We consistently include zero: $\mathbb{N} = \{0, 1, 2, \dots\} = \omega$. Positive natural numbers are denoted $\mathbb{N}^+ = \{1, 2, 3, \dots\}$ (or $\mathbb{Z}^+$).
> - **Number Hierarchy:** Canonical embeddings $\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{R} \hookrightarrow \mathbb{C}$.
> - **Formal Logic:** Primitive connectives $\neg, \to$ with standard abbreviations $\lor, \land, \leftrightarrow, \exists$; Hilbert axiom schemes (L1–L3, Q1–Q2, E1–E4) with Modus Ponens and Generalization; syntactic derivability $\Gamma \vdash \varphi$ vs. semantic entailment $\Gamma \models \varphi$.
> - **Set Theory:** First-order $\mathsf{ZFC}$ in $\mathcal{L}_\in = \{\in\}$; Kuratowski ordered pair $(a, b) := \{\{a\}, \{a, b\}\}$; set-theoretic successor $S(x) := x \cup \{x\}$.
> - **Formal Arithmetic & Metamathematics:** Language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$, standard structure $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$, numerals $\overline{n} = S^n(0)$, Robinson Arithmetic $\mathsf{Q}$ (axioms Q1–Q10), Peano Arithmetic $\mathsf{PA}$, Gödel number $\ulcorner e \urcorner$, Gödel's $\beta$-function $\beta(c, d, i) = \mathrm{rem}(c, 1 + (i+1)d)$, proof predicate $\mathrm{Proof}_T(p, x)$, provability predicate $\mathrm{Prov}_T(x) \equiv \exists p \, \mathrm{Proof}_T(p, x)$, and consistency sentence $\mathrm{Con}(T) \equiv \neg \mathrm{Prov}_T(\overline{\ulcorner 0 = S(0) \urcorner})$.

---

# Table of Contents

## Part I: Mathematical Logic

- **[[01 - Propositional Logic|Chapter 1: Propositional Logic]]**
  - 1.1 Formal Languages and Propositional Syntax
  - 1.2 Semantics, Truth Valuations, and Logical Consequence
  - 1.3 Hilbert Deduction Systems and the Deduction Theorem
  - 1.4 Soundness, Completeness, and Compactness
- **[[02 - First-Order Logic|Chapter 2: First-Order Logic]]**
  - 2.1 First-Order Languages, Terms, and Formulas
  - 2.2 Structures and Tarski's Definition of Truth
  - 2.3 First-Order Deduction and Soundness
  - 2.4 Gödel's Completeness Theorem
  - 2.5 Compactness, Löwenheim–Skolem, and Expressive Limits

## Part II: Axiomatic Set Theory and the Natural Numbers

- **[[03 - Axiomatic Set Theory (ZFC)|Chapter 3: Axiomatic Set Theory (ZFC)]]**
  - 3.1 Naive Set Theory and the Crisis of Paradoxes
  - 3.2 The Zermelo–Fraenkel Axioms
  - 3.3 Ordered Pairs, Cartesian Products, and Relations
  - 3.4 Equivalence Relations, Partitions, and Quotient Sets
  - 3.5 Functions, Images, and Bijections
- **[[04 - Constructing the Natural Numbers|Chapter 4: Constructing the Natural Numbers]]**
  - 4.1 Inductive Sets and the von Neumann Construction of $\mathbb{N}$
  - 4.2 The Peano Axioms and Mathematical Induction
  - 4.3 The Recursion Theorem
  - 4.4 Categoricity of Second-Order Peano Systems
- **[[05 - Arithmetic and Order on the Natural Numbers|Chapter 5: Arithmetic and Order on the Natural Numbers]]**
  - 5.1 Addition on $\mathbb{N}$ and Its Algebraic Laws
  - 5.2 Multiplication and Exponentiation on $\mathbb{N}$
  - 5.3 Order on $\mathbb{N}$, Strong Induction, and the Well-Ordering Principle
  - 5.4 Euclidean Division, Primes, and the Fundamental Theorem of Arithmetic

## Part III: Transfinite Set Theory — Orders, Ordinals, and Cardinals

- **[[06 - Orders, Cardinality, and the Axiom of Choice|Chapter 6: Orders, Cardinality, and the Axiom of Choice]]**
  - 6.1 Partial Orders, Total Orders, and Well-Orders
  - 6.2 Equinumerosity and the Cantor–Schröder–Bernstein Theorem
  - 6.3 Finite, Countable, and Uncountable Sets
  - 6.4 Cantor's Theorem and the Diagonal Argument
  - 6.5 The Axiom of Choice and Its Equivalents
- **[[07 - Ordinal and Cardinal Arithmetic|Chapter 7: Ordinal and Cardinal Arithmetic]]**
  - 7.1 Von Neumann Ordinals and the Well-Order Representation Theorem
  - 7.2 Transfinite Recursion and the Cumulative Hierarchy
  - 7.3 Ordinal Arithmetic and Cantor Normal Form
  - 7.4 Cardinal Numbers, Cardinal Arithmetic, and König's Theorem

## Part IV: Extending the Number System ($\mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$)

- **[[08 - The Integers|Chapter 8: The Integers]]**
  - 8.1 Constructing $\mathbb{Z}$ via Equivalence Classes
  - 8.2 Ordered Integral Domain Structure and Embedding $\mathbb{N}$
  - 8.3 Divisibility, Greatest Common Divisors, and Bézout's Identity
  - 8.4 Congruence Arithmetic and the Chinese Remainder Theorem
- **[[09 - The Rational Numbers|Chapter 9: The Rational Numbers]]**
  - 9.1 Constructing $\mathbb{Q}$ as the Field of Fractions
  - 9.2 Ordered Field Structure, Density, and Countability
  - 9.3 The Incompleteness of $\mathbb{Q}$
- **[[10 - The Real Numbers|Chapter 10: The Real Numbers]]**
  - 10.1 Construction of $\mathbb{R}$ via Dedekind Cuts
  - 10.2 Construction of $\mathbb{R}$ via Cauchy Sequences
  - 10.3 Fundamental Properties of the Continuum
  - 10.4 Equivalent Formulations of Completeness
  - 10.5 Categoricity of $\mathbb{R}$ — Uniqueness of the Complete Ordered Field
- **[[11 - The Complex Numbers|Chapter 11: The Complex Numbers]]**
  - 11.1 Constructing $\mathbb{C}$ and the Loss of Order
  - 11.2 Geometry, Roots of Unity, and Metric Completeness
  - 11.3 The Fundamental Theorem of Algebra
  - 11.4 Algebraic vs. Transcendental Numbers and Beyond $\mathbb{C}$

## Part V: Formal Arithmetic, Computability, and Gödel's Theorems

- **[[12 - Formal Arithmetic and Non-Standard Models|Chapter 12: Formal Arithmetic and Non-Standard Models]]**
  - 12.1 The Language of Arithmetic and Robinson Arithmetic ($\mathsf{Q}$)
  - 12.2 First-Order Peano Arithmetic ($\mathsf{PA}$)
  - 12.3 The Arithmetical Hierarchy and $\Sigma_1$-Completeness of $\mathsf{Q}$
  - 12.4 Non-Standard Models of Arithmetic
- **[[13 - Turing Machines, Recursive Functions, and Computability|Chapter 13: Turing Machines, Recursive Functions, and Computability]]**
  - 13.1 Turing Machines and Mechanical Computation
  - 13.2 The Halting Problem, Diagonalization, and Rice's Theorem
  - 13.3 Primitive Recursive and General ($\mu$-)Recursive Functions
  - 13.4 Equivalence of Turing Computability and $\mu$-Recursiveness
- **[[14 - Coding, Representability, and Arithmetization of Syntax|Chapter 14: Coding, Representability, and Arithmetization of Syntax]]**
  - 14.1 Coding Finite Sequences — Gödel's $\beta$-Function
  - 14.2 The Representability Theorem
  - 14.3 Arithmetization of Syntax (Gödel Numbering)
  - 14.4 Effectively Axiomatized Theories and the Proof Predicate
- **[[15 - Godel's Incompleteness Theorems|Chapter 15: Gödel's Incompleteness Theorems]]**
  - 15.1 The Diagonal Lemma and Tarski's Undefinability of Truth
  - 15.2 Gödel's First Incompleteness Theorem and Rosser's Strengthening
  - 15.3 Undecidability: Church's Theorem and Essential Undecidability
  - 15.4 Hilbert–Bernays–Löb Conditions, Löb's Theorem, and Gödel's Second Incompleteness Theorem
  - 15.5 Epilogue: Completeness vs. Incompleteness and the Architecture of Mathematics
