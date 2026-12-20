# Chapter 14: Coding, Representability, and Arithmetization of Syntax

Pause and take stock of the two vast territories we have mapped out in the preceding chapters. In Chapter 12, we met formal first-order arithmetic in the austere language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$: we built the remarkably weak, finitely axiomatized base theory **Robinson Arithmetic ($\mathsf{Q}$)** and the vastly stronger **Peano Arithmetic ($\mathsf{PA}$)**, and we discovered that even $\mathsf{Q}$ is already strong enough to verify every true $\Delta_0$ and $\Sigma_1$ sentence about numerals. In Chapter 13, working entirely outside formal theories, we developed the mathematical theory of **computability**: primitive recursive functions, general partial and total recursive functions, Turing machines, recursively enumerable sets, and the fundamental undecidability of the Halting Set $K$.

At first glance, these two subjects look like separate worlds. On one side sits a formal deductive system whose symbols talk only about adding, multiplying, and ordering natural numbers. On the other side sit algorithms, finite sequences of instructions, logical formulas, and formal proofs. How could a theory as bare-bones as $\mathsf{Q}$ ever reason about Turing machines, syntax trees, or its own proofs?

This chapter builds the three-span bridge that unites these worlds—a construction invented in its essentials by Kurt Gödel in 1931 and refined over the subsequent decades into one of the sharpest instruments in mathematical logic. Each span solves a concrete obstacle:

1. **Span 1 — Coding Finite Sequences Inside $\mathcal{L}_A$ (Section 14.1):** The language $\mathcal{L}_A$ has addition and multiplication, *not* exponentiation. To talk about computations or recursion inside $\mathcal{L}_A$, we need to quantify over arbitrary finite sequences of natural numbers without presupposing prime powers. **Gödel's $\beta$-function** shatters this apparent vicious circle using nothing more than elementary modular arithmetic and the **Chinese Remainder Theorem** from Chapter 8.4.
2. **Span 2 — Representability of Computation in $\mathsf{Q}$ (Section 14.2):** Once finite sequences can be expressed inside $\mathcal{L}_A$, we prove the **Representability Theorem**: every total recursive function and every recursive relation can be faithfully mirrored inside $\mathsf{Q}$ (and therefore inside $\mathsf{PA}$ and every stronger arithmetic theory) by a $\Sigma_1$ formula, while every recursively enumerable relation is $\Sigma_1$-definable in $\mathfrak{N}$ and weakly representable in $\mathsf{Q}$. Remarkably, we achieve full uniqueness of function values in $\mathsf{Q}$ *without a single ounce of mathematical induction*.
3. **Span 3 — Arithmetization of Syntax and Proofs (Sections 14.3–14.4):** Returning to the prime-power sequence coding of Chapter 13, we assign every term, formula, and derivation of $\mathcal{L}_A$ a unique natural number—its **Gödel number** $\ulcorner e \urcorner$—and prove that every syntactic operation of our Hilbert calculus $\mathcal{H}_1$ (substitution, substitutability, the diagonal function $d$, logical axioms, Modus Ponens, and Generalization) is **primitive recursive**. Putting Spans 2 and 3 together yields a $\Sigma_1$ proof predicate $\mathrm{Proof}_T(p, x)$, a $\Sigma_1$ provability predicate $\mathrm{Prov}_T(x)$, and a $\Pi_1$ consistency sentence $\mathrm{Con}(T)$ for any effectively axiomatized theory $T$, culminating in the **Basic Provability Theorem** (including **Derivability Condition D1**) and **Craig's Theorem**.

By the end of this chapter, arithmetic will have acquired a mirror: formal theories extending $\mathsf{Q}$ will be able to encode syntax, simulate every mechanical computation, and formulate statements about their own provability and consistency. In Chapter 15, we will hold that mirror up to $\mathsf{Q}$ and $\mathsf{PA}$—and watch Gödel's Incompleteness Theorems, Rosser's Theorem, Tarski's Undefinability of Truth, and Löb's Theorem emerge with crystalline inevitability.

---

# 14.1 Coding Finite Sequences — Gödel's $\beta$-Function

## The Apparent Vicious Circle of $\mathcal{L}_A$

Suppose we ask a deceptively simple question: can we define the exponential function $y = x^z$ in the standard model $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ using a formula of $\mathcal{L}_A = \{0, S, +, \cdot, <\}$?

Wait—think about how we normally define $x^z$. We say that $y = x^z$ if and only if there exists a finite sequence of natural numbers $(a_0, a_1, \dots, a_z)$ of length $z + 1$ such that
$$
a_0 = 1, \qquad a_{i+1} = a_i \cdot x \quad \text{for every } i < z, \qquad \text{and} \qquad a_z = y.
$$
In Chapter 13, we knew exactly how to compress an arbitrary finite sequence $(a_0, a_1, \dots, a_z)$ into a single natural number: take the prime-power product $\langle a_0, a_1, \dots, a_z \rangle = \prod_{i \le z} p_i^{a_i + 1}$. If we could write down that prime-power coding in $\mathcal{L}_A$, we could quantify over finite sequences using a single first-order variable $s$, and defining $y = x^z$—and indeed every primitive recursive function—would be effortless!

Here is the catch: prime-power coding uses **exponentiation** $p_i^{a_i + 1}$, and $\mathcal{L}_A$ does *not* have an exponentiation symbol! We seem trapped in a vicious circle:

- To define exponentiation in $\mathcal{L}_A$, we want to quantify over finite sequences of arbitrary length.
- To encode finite sequences of arbitrary length as natural numbers via prime powers, we seem to need exponentiation first.

How do we break out of this circle? Notice that in $\mathcal{L}_A$, we *do* have addition, multiplication, and order—which means we have **Euclidean division with remainder**! Instead of storing a sequence $(a_0, \dots, a_{k-1})$ as the *exponents* of distinct primes in a single number $s$, Gödel's stroke of genius was to store the sequence as the *remainders* of a single number $c$ modulo a clever arithmetic progression of pairwise coprime moduli controlled by a second number $d$.

## Defining Gödel's $\beta$-Function

Let us write down the function explicitly and check immediately that its graph needs only $+$, $\cdot$, $S$, and $<$.

> [!abstract] Definition: Gödel's $\beta$-Function and Its $\Delta_0$ Formula
> For all $c, d, i \in \mathbb{N}$, **Gödel's $\beta$-function** $\beta: \mathbb{N}^3 \to \mathbb{N}$ is defined by
> $$
> \beta(c, d, i) := \mathrm{rem}\bigl(c, \, 1 + (i + 1)d\bigr),
> $$
> where $\mathrm{rem}(c, m)$ denotes the unique remainder $y \in \mathbb{N}$ satisfying $0 \le y < m$ and $c = q \cdot m + y$ for some $q \in \mathbb{N}$.
>
> In the language $\mathcal{L}_A$, we associate to $\beta$ the $\Delta_0$ formula $B(c, d, i, y)$ given by
> $$
> B(c, d, i, y) :\equiv y < S\bigl(S(i) \cdot d\bigr) \land \exists q \le c \, \Bigl(q \cdot S\bigl(S(i) \cdot d\bigr) + y = c\Bigr),
> $$
> where $\exists q \le c \, \theta$ abbreviates $\exists q < S(c) \, \theta$ (equivalently $\exists q \, ((q < c \lor q = c) \land \theta)$).

Take a close look at that modulus $m_i := 1 + (i + 1)d$. Why is $1 + (i + 1)d$ so well-behaved? First, since $i, d \in \mathbb{N}$, we always have $m_i \ge 1$, so we never risk dividing by zero—not even when $d = 0$! Second, because $m_i \ge 1$, whenever $c = q \cdot m_i + y$ in $\mathbb{N}$ we automatically have $q \le q \cdot m_i \le q \cdot m_i + y = c$. That guarantees the existential quantifier on the quotient $q$ can be safely bounded by $c$, keeping $B(c, d, i, y)$ strictly inside the class $\Delta_0$.

Before we prove that $\beta$ can encode *every* finite sequence of natural numbers, let us verify that $B(c, d, i, y)$ behaves properly both semantically in $\mathfrak{N}$ and deductively inside Robinson Arithmetic $\mathsf{Q}$.

> [!theorem] Proposition 14.1.1 (Graph of $\beta$ Is $\Delta_0$ and Numeral-Functional in $\mathsf{Q}$)
> The formula $B(c, d, i, y)$ is $\Delta_0$, and for all $c, d, i, y \in \mathbb{N}$:
> 1. **Semantic Adequacy:** $\mathfrak{N} \models B[\,c, d, i, y\,]$ if and only if $y = \beta(c, d, i)$.
> 2. **Numeral-Functionality in $\mathsf{Q}$:**
>    $$
>    \mathsf{Q} \vdash \forall y \, \Bigl(B(\overline{c}, \overline{d}, \overline{i}, y) \leftrightarrow y = \overline{\beta(c, d, i)}\Bigr).
>    $$

**Proof:**
That $B(c, d, i, y)$ is $\Delta_0$ is immediate from its syntax: it is a conjunction of an atomic inequality and a bounded existential quantification of an atomic equality.

For (1), set $m := 1 + (i + 1)d \ge 1$. In $\mathfrak{N}$, the term $S(S(i) \cdot d)$ evaluates to $m$. If $y = \beta(c, d, i) = \mathrm{rem}(c, m)$, then by the Division Algorithm there exists $q \in \mathbb{N}$ with $c = q m + y$ and $0 \le y < m$. Since $m \ge 1$, we have $q \le q m \le q m + y = c$, so $\mathfrak{N} \models B[\,c, d, i, y\,]$. Conversely, if $\mathfrak{N} \models B[\,c, d, i, y\,]$, then $0 \le y < m$ and $c = q m + y$ for some $q \le c$; by uniqueness of Euclidean remainders in $\mathbb{N}$, $y = \mathrm{rem}(c, m) = \beta(c, d, i)$.

For (2), fix $c, d, i \in \mathbb{N}$, and abbreviate $m := 1 + (i + 1)d \ge 1$ and $r := \beta(c, d, i) < m$. We prove both directions of the biconditional in $\mathsf{Q}$ for a free variable $y$, and then apply Generalization.

For the backward direction ($\leftarrow$), part (1) tells us that $B(\overline{c}, \overline{d}, \overline{i}, \overline{r})$ is a true $\Delta_0$ sentence in $\mathfrak{N}$. By **$\Delta_0$-Completeness of $\mathsf{Q}$** (Chapter 12), we have $\mathsf{Q} \vdash B(\overline{c}, \overline{d}, \overline{i}, \overline{r})$. By equality congruence (E4), it follows immediately that
$$
\mathsf{Q} \vdash y = \overline{r} \to B(\overline{c}, \overline{d}, \overline{i}, y).
$$

For the forward direction ($\rightarrow$), work inside $\mathsf{Q}$ and assume $B(\overline{c}, \overline{d}, \overline{i}, y)$. The first conjunct gives $y < S(S(\overline{i}) \cdot \overline{d})$. By the **Numeral Correctness Theorem** (Chapter 12), $\mathsf{Q} \vdash S(S(\overline{i}) \cdot \overline{d}) = \overline{m}$, so equality congruence yields $y < \overline{m}$. Applying the **Bounded Quantifier Lemma** (Chapter 12), we derive the finite disjunction
$$
y = \overline{0} \lor y = \overline{1} \lor \dots \lor y = \overline{m-1}.
$$
We now argue by finite case analysis over $k \in \{0, 1, \dots, m - 1\}$:
- In the case $k = r$, the disjunct $y = \overline{k}$ is already $y = \overline{r}$.
- In every case $k \neq r$, part (1) guarantees that $\mathfrak{N} \models \neg B(\overline{c}, \overline{d}, \overline{i}, \overline{k})$. Because $\neg B(\overline{c}, \overline{d}, \overline{i}, \overline{k})$ is a true $\Delta_0$ sentence, $\Delta_0$-Completeness of $\mathsf{Q}$ yields $\mathsf{Q} \vdash \neg B(\overline{c}, \overline{d}, \overline{i}, \overline{k})$. Combining $y = \overline{k}$ with our assumption $B(\overline{c}, \overline{d}, \overline{i}, y)$ via (E4) yields $B(\overline{c}, \overline{d}, \overline{i}, \overline{k})$, a contradiction, from which $y = \overline{r}$ follows propositionally.

Since every disjunct implies $y = \overline{r}$, we obtain $\mathsf{Q} \vdash B(\overline{c}, \overline{d}, \overline{i}, y) \to y = \overline{r}$. Combining both directions and applying Generalization on $y$ completes the proof. $\blacksquare$

> [!warning] Numeral-Functionality vs. General Uniqueness in $\mathsf{Q}$
> Look closely at *why* the proof of Proposition 14.1.1(2) worked in $\mathsf{Q}$ without induction! Because $c$, $d$, and $i$ were instantiated by concrete **standard numerals** $\overline{c}, \overline{d}, \overline{i}$, the modulus evaluated to a standard numeral $\overline{m}$, allowing the Bounded Quantifier Lemma to trap the variable $y$ inside the finite set $\{\overline{0}, \dots, \overline{m-1}\}$.
>
> By contrast, $\mathsf{Q}$ does **not** prove the general, universally quantified uniqueness statement
> $$
> \forall c \, \forall d \, \forall i \, \forall y_1 \, \forall y_2 \, \Bigl(\bigl(B(c, d, i, y_1) \land B(c, d, i, y_2)\bigr) \to y_1 = y_2\Bigr).
> $$
> In nonstandard models of $\mathsf{Q}$ (Chapter 12), basic algebraic laws such as commutativity and cancellation of addition and multiplication can fail on infinite elements, breaking Euclidean division for arbitrary variables. Proving universal uniqueness of remainders requires mathematical induction (and hence holds in $\mathsf{PA}$), whereas **numeral-functionality** holds already in $\mathsf{Q}$—and numeral-functionality is all we will ever need for representability!

## Gödel's $\beta$-Function Lemma

Now comes the heart of Gödel's trick: why can *any* finite sequence $(a_0, a_1, \dots, a_{k-1})$ of natural numbers be recovered as the consecutive values $\beta(c, d, 0), \beta(c, d, 1), \dots, \beta(c, d, k-1)$ for a single suitable pair $(c, d)$?

To apply the **Chinese Remainder Theorem** (Chapter 8.4) to the system of congruences $c \equiv a_i \pmod{m_i}$ ($0 \le i < k$), we need two ingredients simultaneously:
1. The moduli $m_0, m_1, \dots, m_{k-1}$ must be **pairwise coprime** ($\gcd(m_i, m_j) = 1$ for $i \neq j$).
2. Each modulus must be strictly larger than the entry it stores ($a_i < m_i$), so that $a_i$ is actually the *least nonnegative remainder* of $c$ modulo $m_i$.

Remarkably, choosing $d$ to be a single sufficiently large factorial satisfies both requirements in one stroke! Let us isolate the coprimality fact first.

> [!theorem] Lemma 14.1.2 (Pairwise Coprimality of Moduli)
> Let $k \ge 1$, and let $d \in \mathbb{N}^+$ be any positive integer divisible by every integer $t$ with $1 \le t < k$ (for instance, $d = s!$ for any $s \ge k - 1$). Then the moduli
> $$
> m_i := 1 + (i + 1)d \qquad (0 \le i < k)
> $$
> are pairwise coprime: $\gcd(m_i, m_j) = 1$ whenever $0 \le i < j < k$.

**Proof:**
Suppose for contradiction that $0 \le i < j < k$ and $\gcd(m_i, m_j) > 1$. Then some prime $p$ divides both $m_i$ and $m_j$. Consequently, $p$ divides their positive difference:
$$
m_j - m_i = \bigl(1 + (j + 1)d\bigr) - \bigl(1 + (i + 1)d\bigr) = (j - i)d.
$$
By Euclid's Lemma (Chapter 5.4), $p$ must divide either $j - i$ or $d$. However, $1 \le j - i < k$, so by hypothesis $(j - i) \mid d$. Thus in *either* case we conclude that $p \mid d$.

From $p \mid d$, it follows that $p \mid (i + 1)d$. Since we also assumed $p \mid m_i = 1 + (i + 1)d$, the prime $p$ must divide their difference $m_i - (i + 1)d = 1$, which is impossible because $p \ge 2$. Therefore $\gcd(m_i, m_j) = 1$. $\blacksquare$

Pause for a moment to appreciate the sheer elegance of that five-line proof. Every prime dividing $m_i = 1 + (i + 1)d$ is automatically coprime to $d$, so making $d$ divisible by all possible differences $j - i$ guarantees that no prime can ever bridge the gap between two distinct moduli $m_i$ and $m_j$. Putting Lemma 14.1.2 together with the Chinese Remainder Theorem gives our first major export to Chapter 15.

> [!theorem] Theorem 14.1.3 (Gödel's $\beta$-Function Lemma)
> For every $k \in \mathbb{N}$ and every finite sequence $(a_0, a_1, \dots, a_{k-1}) \in \mathbb{N}^k$, there exist natural numbers $c, d \in \mathbb{N}$ such that
> $$
> \beta(c, d, i) = a_i \qquad \text{for every } i \in \{0, 1, \dots, k - 1\}.
> $$

**Proof:**
If $k = 0$ (the empty sequence), the conclusion holds vacuously for any pair $(c, d)$, say $(0, 0)$.

Now suppose $k \ge 1$. Set
$$
s := \max(k, a_0, a_1, \dots, a_{k-1}) \ge 1 \qquad \text{and} \qquad d := s!.
$$
For each $i \in \{0, 1, \dots, k - 1\}$, define $m_i := 1 + (i + 1)d$. Because $s \ge k$, every integer $t$ with $1 \le t < k$ satisfies $t \le s$ and therefore $t \mid s! = d$. By Lemma 14.1.2, the positive integers $m_0, m_1, \dots, m_{k-1}$ are pairwise coprime.

Consider the simultaneous system of $k$ linear congruences
$$
c \equiv a_i \pmod{m_i} \qquad (0 \le i < k).
$$
By the **Chinese Remainder Theorem** (Chapter 8.4), there exists a natural number $c \in \mathbb{N}$ (indeed, a unique $c$ with $0 \le c < \prod_{i=0}^{k-1} m_i$) solving all $k$ congruences simultaneously.

Finally, check the size of each entry $a_i$ against its modulus $m_i$. Since $s \ge 1$ and $i + 1 \ge 1$, we have
$$
0 \le a_i \le s \le s! = d \le (i + 1)d < 1 + (i + 1)d = m_i.
$$
Because $c \equiv a_i \pmod{m_i}$ and $0 \le a_i < m_i$, the number $a_i$ is precisely the unique Euclidean remainder of $c$ upon division by $m_i$. That is, $\beta(c, d, i) = \mathrm{rem}(c, m_i) = a_i$ for all $0 \le i < k$. $\blacksquare$

What a breathtaking result! An arbitrarily long finite list of natural numbers—of length ten, a million, or $10^{100}$—can be packed into *two* natural numbers $(c, d)$ and decoded entry by entry using only a $\Delta_0$ formula of $\mathcal{L}_A$.

## $\beta$-Sequence Numbers via Cantor Pairing

Can we pack those two numbers $(c, d)$ into a *single* natural number $u$ while keeping the decoding relation $\Delta_0$? Easily! Recall from Chapter 6.3 the **Cantor pairing bijection** $\pi: \mathbb{N}^2 \to \mathbb{N}$ defined by
$$
\pi(c, d) := \frac{(c + d)(c + d + 1)}{2} + c.
$$
To express $u = \pi(c, d)$ inside $\mathcal{L}_A$ without division, we simply clear the denominator $2$ (writing $\overline{2}$ for $S(S(0))$):
$$
\mathrm{Pair}(c, d, u) :\equiv \overline{2} \cdot u = (c + d) \cdot S(c + d) + \overline{2} \cdot c.
$$
Notice that $\mathrm{Pair}(c, d, u)$ is quantifier-free (hence $\Delta_0$), and because $(c + d)(c + d + 1)$ is always even in $\mathbb{N}$, we have $\mathfrak{N} \models \mathrm{Pair}[\,c, d, u\,]$ if and only if $u = \pi(c, d)$. Even better, Cantor pairing satisfies the crucial monotonicity inequalities
$$
c \le \pi(c, d) \qquad \text{and} \qquad d \le \pi(c, d) \qquad \text{for all } c, d \in \mathbb{N}.
$$
Let us double-check that second inequality: if $d = 0$, then $d = 0 \le \pi(c, 0)$; if $d \ge 1$, then $c + d \ge d \ge 1$ and $c + d + 1 \ge 2$, so $\frac{(c+d)(c+d+1)}{2} \ge c + d \ge d$, whence $d \le \pi(c, d)$.

Why are the bounds $c \le u$ and $d \le u$ so valuable? Because they let us recover $(c, d)$ from $u = \pi(c, d)$ using **bounded** existential quantifiers! Thus, if we encode a sequence $(a_0, \dots, a_{k-1})$ of length $k$ by the single **$\beta$-sequence number** $u = \pi(c, d)$, the four-place decoding relation $\mathrm{Seq}_\beta(u, k, i, a)$—meaning "$i < k$ and the $i$-th entry decoded from $u$ is $a$"—is defined by
$$
\mathrm{Seq}_\beta(u, k, i, a) :\equiv i < k \land \exists c \le u \, \exists d \le u \, \bigl(\mathrm{Pair}(c, d, u) \land B(c, d, i, a)\bigr).
$$
Look at its quantifier structure: every single quantifier in $\mathrm{Seq}_\beta(u, k, i, a)$ is bounded ($\exists c \le u$, $\exists d \le u$, and the internal $\exists q \le c$ inside $B$). Therefore, **$\mathrm{Seq}_\beta(u, k, i, a)$ is $\Delta_0$**!

> [!note] Self-Delimiting $\beta$-Sequence Codes
> In $\mathrm{Seq}_\beta(u, k, i, a)$, the length $k$ is supplied as an external parameter, which is ideal when the length is already known (as in primitive recursion up to step $t$). If we instead want a *single* number $v$ to carry both the length $k$ and all entries $(a_0, \dots, a_{k-1})$, we simply apply Cantor pairing once more and set $v := \pi(k, \pi(c, d))$. Because $k \le v$ and $u = \pi(c, d) \le v$, both the length relation $\mathrm{Len}_\beta(v, k) :\equiv \exists u \le v \, \mathrm{Pair}(k, u, v)$ and the entry relation $\mathrm{Entry}_\beta(v, i, a) :\equiv \exists k \le v \, \exists u \le v \, (\mathrm{Pair}(k, u, v) \land \mathrm{Seq}_\beta(u, k, i, a))$ remain strictly $\Delta_0$!

## $\Sigma_1$ Closure Properties in $\mathfrak{N}$

As we prepare to translate recursive definitions into $\mathcal{L}_A$-formulas in Section 14.2, we will constantly combine $\Sigma_1$ formulas using conjunctions, disjunctions, existential quantifiers, and *bounded* universal quantifiers. Recall from Chapter 12 that a formula is **$\Sigma_1$** (in strict single-quantifier form) if it has the shape $\exists w \, \theta(\vec{x}, w)$ with $\theta \in \Delta_0$. The next lemma assures us that all of those operations keep us safely inside $\Sigma_1$ (up to equivalence in $\mathfrak{N}$).

> [!theorem] Lemma 14.1.4 ($\Sigma_1$ Closure in $\mathfrak{N}$)
> The class of $\mathcal{L}_A$-formulas equivalent in $\mathfrak{N}$ to a single-quantifier $\Sigma_1$ formula $\exists w \, \theta(\vec{x}, w)$ ($\theta \in \Delta_0$) contains every $\Delta_0$ formula and is closed under:
> 1. **Conjunction ($\land$) and Disjunction ($\lor$);**
> 2. **Existential quantification ($\exists z$) and bounded existential quantification ($\exists z < t$);**
> 3. **Substitution of $\mathcal{L}_A$-terms for free variables;**
> 4. **Bounded universal quantification ($\forall z < t$, where $z$ does not occur in $t$).**

**Proof:**
Every $\Delta_0$ formula $\theta(\vec{x})$ is trivially equivalent in $\mathfrak{N}$ to $\exists w \, \theta(\vec{x})$ for a fresh variable $w$. Now let $\varphi_1(\vec{x}) \equiv \exists w_1 \, \theta_1(\vec{x}, w_1)$ and $\varphi_2(\vec{x}) \equiv \exists w_2 \, \theta_2(\vec{x}, w_2)$ be $\Sigma_1$ formulas with $\theta_1, \theta_2 \in \Delta_0$. By renaming bound variables if necessary, we may assume all newly introduced existential variables are fresh.

First, we establish **quantifier contraction**: for any $\Delta_0$ formula $\theta(\vec{x}, y_1, y_2)$, we have
$$
\mathfrak{N} \models \exists y_1 \, \exists y_2 \, \theta(\vec{x}, y_1, y_2) \leftrightarrow \exists w \, \exists y_1 \le w \, \exists y_2 \le w \, \theta(\vec{x}, y_1, y_2).
$$
Indeed, if $(y_1, y_2)$ witnesses the left-hand side in $\mathfrak{N}$, setting $w := y_1 + y_2$ (or $\max(y_1, y_2)$) yields $y_1 \le w$ and $y_2 \le w$, witnessing the right-hand side; the converse is immediate. Because $\exists y_1 \le w \, \exists y_2 \le w \, \theta$ is $\Delta_0$, any two adjacent existential quantifiers contract into one.

1. **Disjunction and Conjunction:** For disjunction, $\exists w \, \theta_1(\vec{x}, w) \lor \exists w \, \theta_2(\vec{x}, w)$ is logically equivalent to $\exists w \, (\theta_1(\vec{x}, w) \lor \theta_2(\vec{x}, w))$, whose matrix is $\Delta_0$. For conjunction, $\exists w_1 \, \theta_1(\vec{x}, w_1) \land \exists w_2 \, \theta_2(\vec{x}, w_2)$ is logically equivalent (with $w_1 \neq w_2$) to $\exists w_1 \, \exists w_2 \, (\theta_1(\vec{x}, w_1) \land \theta_2(\vec{x}, w_2))$, which contracts by the observation above to a single-quantifier $\Sigma_1$ formula.
2. **Existential and Bounded Existential Quantification:** Applying $\exists z$ to $\exists w \, \theta(\vec{x}, z, w)$ produces $\exists z \, \exists w \, \theta(\vec{x}, z, w)$, which contracts to a single-quantifier $\Sigma_1$ formula. Similarly, $\exists z < t \, \exists w \, \theta(\vec{x}, z, w)$ (with $w$ not occurring in $t$) is logically equivalent to $\exists w \, \exists z < t \, \theta(\vec{x}, z, w)$, whose matrix $\exists z < t \, \theta$ is $\Delta_0$.
3. **Term Substitution:** Substituting $\mathcal{L}_A$-terms $\vec{s}$ for free variables in $\exists w \, \theta(\vec{x}, w)$ (first renaming bound variables away from the variables of $\vec{s}$) produces $\exists w \, \theta(\vec{s}, w)$, and $\Delta_0$ formulas are closed under capture-avoiding term substitution.
4. **Bounded Universal Quantification ($\Sigma_1$ Collection in $\mathfrak{N}$):** Consider $\forall z < t \, \exists w \, \theta(\vec{x}, z, w)$, where $\theta \in \Delta_0$ and $w$ does not occur in $t$. We claim that for a fresh variable $W$,
   $$
   \mathfrak{N} \models \Bigl(\forall z < t \, \exists w \, \theta(\vec{x}, z, w)\Bigr) \leftrightarrow \exists W \, \forall z < t \, \exists w \le W \, \theta(\vec{x}, z, w).
   $$
   The backward implication ($\Leftarrow$) holds purely logically. For the forward implication ($\Rightarrow$), fix any assignment to $\vec{x}$ in $\mathfrak{N}$, and let $n \in \mathbb{N}$ be the value of the term $t$ under that assignment. Suppose that for every $z < n$, there exists at least one witness $w_z \in \mathbb{N}$ such that $\mathfrak{N} \models \theta[\,\vec{x}, z, w_z\,]$. Because $\{0, 1, \dots, n - 1\}$ is a *finite* set, the set $\{w_z \mid z < n\}$ has a finite maximum $W \in \mathbb{N}$ (taking $W := 0$ when $n = 0$). Then for every $z < n$, the witness $w_z$ satisfies $w_z \le W$ and $\mathfrak{N} \models \theta[\,\vec{x}, z, w_z\,]$, establishing the right-hand side. Finally, the matrix $\forall z < t \, \exists w \le W \, \theta(\vec{x}, z, w)$ is $\Delta_0$, so the right-hand side is a single-quantifier $\Sigma_1$ formula. $\blacksquare$

Notice the striking contrast in Clause 4: $\Sigma_1$ formulas are closed under *bounded* universal quantification precisely because a finite family of natural numbers always admits a common upper bound $W$, whereas *unbounded* universal quantification jumps strictly out of $\Sigma_1$ (into $\Pi_2$).

## Worked Examples

Let us test Gödel's $\beta$-function on two concrete tasks: first, actually encoding a numerical sequence by hand via the Chinese Remainder Theorem; second, returning to the puzzle that opened this section and breaking the exponentiation circle once and for all.

> [!example] Example: Explicitly Encoding the Sequence $(5, 2, 9)$ via the $\beta$-Function
> Find natural numbers $c, d \in \mathbb{N}$ such that $\beta(c, d, 0) = 5$, $\beta(c, d, 1) = 2$, and $\beta(c, d, 2) = 9$, and verify the decoding explicitly. Explain how your choice of $d$ relates to the general bound in Theorem 14.1.3.

**Solution:**
We are encoding the sequence $(a_0, a_1, a_2) = (5, 2, 9)$ of length $k = 3$. If we blindly applied the uniform formula from the proof of Theorem 14.1.3, we would set $s = \max(3, 5, 2, 9) = 9$ and $d = 9! = 362{,}880$, which certainly works—but produces gigantic moduli! Let us instead look at the *actual* hypotheses required by Lemma 14.1.2 and the remainder inequality:
1. For pairwise coprimality of $m_0, m_1, m_2$, Lemma 14.1.2 only requires $d$ to be divisible by every difference $j - i$ for $0 \le i < j < 3$, i.e., $1 \mid d$ and $2 \mid d$, so any even $d \ge 2$ works.
2. For each $a_i$ to be strictly smaller than $m_i = 1 + (i + 1)d$, we need
   $$
   5 < 1 + d, \qquad 2 < 1 + 2d, \qquad 9 < 1 + 3d.
   $$
   The first inequality requires $d > 4$ (so $d \ge 5$), the second requires $d \ge 1$, and the third requires $d \ge 3$.

The smallest even integer satisfying $d \ge 5$ is $d = 6$! Let us compute the three moduli for $d = 6$:
$$
m_0 = 1 + 1 \cdot 6 = 7, \qquad m_1 = 1 + 2 \cdot 6 = 13, \qquad m_2 = 1 + 3 \cdot 6 = 19.
$$
All three are prime (hence pairwise coprime!), and indeed $5 < 7$, $2 < 13$, and $9 < 19$. We now solve the Chinese Remainder Theorem system
$$
c \equiv 5 \pmod{7}, \qquad c \equiv 2 \pmod{13}, \qquad c \equiv 9 \pmod{19}.
$$
From the first congruence, write $c = 7t + 5$ for $t \in \mathbb{N}$. Substituting into the second congruence gives
$$
7t + 5 \equiv 2 \pmod{13} \implies 7t \equiv -3 \equiv 10 \pmod{13}.
$$
Since $7 \cdot 2 = 14 \equiv 1 \pmod{13}$, multiplying both sides by $2$ yields $t \equiv 20 \equiv 7 \pmod{13}$. Write $t = 13u + 7$, so
$$
c = 7(13u + 7) + 5 = 91u + 54.
$$
Now substitute into the third congruence:
$$
91u + 54 \equiv 9 \pmod{19}.
$$
Reducing modulo $19$, we have $91 = 19 \cdot 4 + 15 \equiv -4 \pmod{19}$ and $9 - 54 = -45 = -57 + 12 \equiv 12 \pmod{19}$, so
$$
-4u \equiv 12 \pmod{19}.
$$
Because $\gcd(4, 19) = 1$, dividing both sides by $-4$ gives $u \equiv -3 \equiv 16 \pmod{19}$. Taking the smallest nonnegative solution $u = 16$, we obtain
$$
c = 91 \cdot 16 + 54 = 1456 + 54 = 1510.
$$
Let us check all three remainders for $(c, d) = (1510, 6)$ directly:
- $\beta(1510, 6, 0) = \mathrm{rem}(1510, 7) = 5$, since $1510 = 215 \cdot 7 + 5$;
- $\beta(1510, 6, 1) = \mathrm{rem}(1510, 13) = 2$, since $1510 = 116 \cdot 13 + 2$;
- $\beta(1510, 6, 2) = \mathrm{rem}(1510, 19) = 9$, since $1510 = 79 \cdot 19 + 9$.

Thus $(c, d) = (1510, 6)$ encodes $(5, 2, 9)$ (and if we wish to compress the pair into a single $\beta$-sequence number via Cantor pairing, we get $u = \pi(1510, 6) = \frac{1516 \cdot 1517}{2} + 1510 = 1{,}151{,}396$). Theorem 14.1.3 uses $d = s!$ simply to provide a one-size-fits-all guarantee that avoids optimizing $d$ for each individual sequence. $\blacksquare$

> [!figure] Figure Placeholder: Figure 14.1 - Decoding a Sequence with Gödel's $\beta$-Function
> *Three residue wheels show how the same number $c = 1510$ yields $5$, $2$, and $9$ when the step $d = 6$ sets their moduli to $7$, $13$, and $19$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch14 - Coding, Representability, and Arithmetization of Syntax/fig_14_1_beta_wheels/fig_14_1_beta_wheels.webp`

> [!example] Example: Breaking the Circle — A $\Sigma_1$ Formula for Exponentiation
> Construct an explicit $\Sigma_1$ formula $\mathrm{Exp}(x, z, y)$ in $\mathcal{L}_A$ that defines the graph of exponentiation $y = x^z$ in $\mathfrak{N}$ (with the standard convention $0^0 = 1$), and prove its correctness.

**Solution:**
We know that $y = x^z$ holds in $\mathfrak{N}$ if and only if there is a finite sequence $(a_0, a_1, \dots, a_z)$ of length $z + 1$ starting at $a_0 = 1$, satisfying $a_{i+1} = a_i \cdot x$ for every $i < z$, and ending at $a_z = y$. Translating "there exists a finite sequence" via Gödel's $\beta$-function, we write
$$
\begin{aligned}
\mathrm{Exp}_0(x, z, y) :\equiv \exists c \, \exists d \, \Bigl(
  &B(c, d, 0, \overline{1}) \land B(c, d, z, y) \\
  &\land \forall i < z \, \exists u \le c \, \exists v \le c \, \bigl(B(c, d, i, u) \land B(c, d, S(i), v) \land v = u \cdot x\bigr)
\Bigr).
\end{aligned}
$$
Before checking correctness, notice a small but crucial trick in the second line: why were we allowed to bound the existential quantifiers on $u$ and $v$ by $c$? Because in $\mathfrak{N}$, for *any* $c, d, j \in \mathbb{N}$, the remainder $\beta(c, d, j) = \mathrm{rem}(c, 1 + (j + 1)d)$ satisfies $c = q m_j + \beta(c, d, j)$, and therefore $\beta(c, d, j) \le c$ automatically! Bounding $u \le c$ and $v \le c$ keeps the entire matrix inside $\exists c \, \exists d$ strictly **$\Delta_0$**. Contracting $\exists c \, \exists d$ into a single existential quantifier via Lemma 14.1.4 gives the strict $\Sigma_1$ formula
$$
\begin{aligned}
\mathrm{Exp}(x, z, y) :\equiv \exists w \, \exists c \le w \, \exists d \le w \, \Bigl(
  &B(c, d, 0, \overline{1}) \land B(c, d, z, y) \\
  &\land \forall i < z \, \exists u \le c \, \exists v \le c \, \bigl(B(c, d, i, u) \land B(c, d, S(i), v) \land v = u \cdot x\bigr)
\Bigr).
\end{aligned}
$$

Now we prove that for all $x, z, y \in \mathbb{N}$, $\mathfrak{N} \models \mathrm{Exp}[\,x, z, y\,]$ if and only if $y = x^z$:

- **($\Leftarrow$):** Suppose $y = x^z$. Consider the sequence $(a_0, a_1, \dots, a_z)$ of length $z + 1$ defined by $a_i := x^i$ for $0 \le i \le z$ (so $a_0 = 1$ even if $x = 0$). By Gödel's $\beta$-Function Lemma (Theorem 14.1.3), there exist $c, d \in \mathbb{N}$ such that $\beta(c, d, i) = x^i$ for all $0 \le i \le z$. Choose $w := c + d$, so $c \le w$ and $d \le w$. By Proposition 14.1.1(1), $\mathfrak{N} \models B[\,c, d, 0, 1\,]$ and $\mathfrak{N} \models B[\,c, d, z, y\,]$. For every $i < z$, setting $u := a_i = \beta(c, d, i) \le c$ and $v := a_{i+1} = \beta(c, d, i + 1) \le c$ satisfies $B[\,c, d, i, u\,]$, $B[\,c, d, i + 1, v\,]$, and $v = u \cdot x$. Thus $\mathfrak{N} \models \mathrm{Exp}[\,x, z, y\,]$.
- **($\Rightarrow$):** Suppose $\mathfrak{N} \models \mathrm{Exp}[\,x, z, y\,]$, witnessed by $w \in \mathbb{N}$ and $c, d \le w$. We prove by mathematical induction on $i \in \{0, 1, \dots, z\}$ that $\beta(c, d, i) = x^i$:
  - *Base case ($i = 0$):* From $\mathfrak{N} \models B[\,c, d, 0, 1\,]$ and Proposition 14.1.1(1), $\beta(c, d, 0) = 1 = x^0$.
  - *Inductive step ($i < z$):* Assume $\beta(c, d, i) = x^i$. The bounded universal clause at $i$ supplies $u, v \le c$ such that $B[\,c, d, i, u\,]$, $B[\,c, d, i + 1, v\,]$, and $v = u \cdot x$ hold in $\mathfrak{N}$. By Proposition 14.1.1(1), $u = \beta(c, d, i) = x^i$ and $v = \beta(c, d, i + 1)$, so $\beta(c, d, i + 1) = x^i \cdot x = x^{i+1}$.

  Applying this conclusion at $i = z$ together with $\mathfrak{N} \models B[\,c, d, z, y\,]$ yields $y = \beta(c, d, z) = x^z$.

The vicious circle is broken: $\mathcal{L}_A$ can express exponentiation—and, as we are about to see, *every* recursive computation—using nothing beyond $+$, $\cdot$, $S$, and $<$. $\blacksquare$

## 14.1 Exercises

### Problem 14.1.1: $\Sigma_1$ Formulas for Factorial and Fibonacci

> [!abstract] Problem Statement
> Construct explicit single-quantifier $\Sigma_1$ formulas in $\mathcal{L}_A$ defining the graphs in $\mathfrak{N}$ of:
> 1. The factorial function $f(n) = n!$ ($0! = 1$, $(n + 1)! = (n + 1) \cdot n!$);
> 2. The Fibonacci sequence $F_0 = 0$, $F_1 = 1$, $F_{n+2} = F_{n+1} + F_n$.
>
> Prove rigorously that your formulas define the intended graphs in $\mathfrak{N}$.

### Problem 14.1.2: Tightening the Step $d$ and Failure Without Small Primes

> [!abstract] Problem Statement
> 1. Show that in Theorem 14.1.3, for any sequence $(a_0, \dots, a_{k-1}) \in \mathbb{N}^k$ ($k \ge 1$), the choice $d = s!$ can be replaced by $d = m \cdot \mathrm{lcm}(1, 2, \dots, k - 1)$ (taking $\mathrm{lcm}(\emptyset) = 1$ when $k = 1$), where $m \ge 1$ is any positive integer large enough that $a_i < 1 + (i + 1)d$ for all $0 \le i < k$.
> 2. Give an explicit sequence $(a_0, \dots, a_{k-1})$ and a positive integer $d$ that satisfies $a_i < 1 + (i + 1)d$ for every $0 \le i < k$ yet fails to be divisible by some prime $p < k$, and prove that there is **no** $c \in \mathbb{N}$ satisfying $\beta(c, d, i) = a_i$ for all $0 \le i < k$.

### Problem 14.1.3: No Fixed Step $d$ Codes All Binary Sequences

> [!abstract] Problem Statement
> Prove that there does **not** exist a single fixed $d \in \mathbb{N}$ with the property that for every $k \in \mathbb{N}$ and every binary sequence $(a_0, \dots, a_{k-1}) \in \{0, 1\}^k$, there is some $c \in \mathbb{N}$ satisfying $\beta(c, d, i) = a_i$ for all $0 \le i < k$.

### Problem 14.1.4: $\Delta_0$-Definability of $k$-Tuple Pairing and Projections

> [!abstract] Problem Statement
> Define the $k$-tuple Cantor pairing function $\pi_k: \mathbb{N}^k \to \mathbb{N}$ ($k \ge 1$) recursively by $\pi_1(x) := x$ and $\pi_{k+1}(x_1, \dots, x_{k+1}) := \pi\bigl(\pi_k(x_1, \dots, x_k), x_{k+1}\bigr)$, and let $\pi_1^{-1}, \pi_2^{-1}: \mathbb{N} \to \mathbb{N}$ be the coordinate inverse functions satisfying $\pi(\pi_1^{-1}(u), \pi_2^{-1}(u)) = u$ for all $u \in \mathbb{N}$.
> 1. Prove that the graphs of $\pi_1^{-1}$ and $\pi_2^{-1}$ are $\Delta_0$-definable in $\mathfrak{N}$.
> 2. Prove by induction on $k \ge 1$ that the graph of $\pi_k$ is $\Delta_0$-definable in $\mathfrak{N}$.

### Problem 14.1.5: Bounded $\Sigma_1$ Collection Inside $\mathsf{PA}$

> [!abstract] Problem Statement
> 1. Prove that for every $\Delta_0$ formula $\theta(\vec{x}, z, w)$ (with $W$ fresh), Peano Arithmetic $\mathsf{PA}$ proves the **$\Sigma_1$-Collection Schema**:
>    $$
>    \mathsf{PA} \vdash \forall t \, \Bigl(\forall z < t \, \exists w \, \theta(\vec{x}, z, w) \to \exists W \, \forall z < t \, \exists w \le W \, \theta(\vec{x}, z, w)\Bigr).
>    $$
>    State explicitly any basic order properties of $\mathsf{PA}$ (such as transitivity of $<$ and existence of pairwise maxima) that your induction uses.
> 2. Deduce that every formula built from $\Delta_0$ formulas using $\land$, $\lor$, $\exists$, and bounded $\forall z < t$ is $\mathsf{PA}$-provably equivalent to a single-quantifier $\Sigma_1$ formula.

### Problem 14.1.6: Appending to a Self-Delimiting $\beta$-Sequence

> [!abstract] Problem Statement
> Using the self-delimiting $\beta$-sequence codes $v = \pi(k, \pi(c, d))$ (representing the sequence $(\beta(c, d, 0), \dots, \beta(c, d, k - 1))$ of length $k$), define the ternary append relation $\mathrm{App}(v, a, v')$ to hold iff $v'$ encodes the sequence of length $k + 1$ whose first $k$ entries agree with those of $v$ and whose $k$-th entry is $a$.
> 1. Prove that $\mathrm{App}(v, a, v')$ is **$\Delta_0$-definable** (and hence $\Sigma_1$-definable) in $\mathfrak{N}$.
> 2. Prove that for every $v, a \in \mathbb{N}$, there exists $v' \in \mathbb{N}$ such that $\mathrm{App}(v, a, v')$ holds.

---

# 14.2 The Representability Theorem

## Semantic Definability vs. Deductive Representability

In Section 14.1, we proved that exponentiation is $\Sigma_1$-*definable* in the standard model $\mathfrak{N}$. That is a purely *semantic* fact about truth in $\mathfrak{N}$. For Gödel's theorems, however, truth in $\mathfrak{N}$ is not enough: we need a formal theory $T$—in fact, a theory as weak as Robinson Arithmetic $\mathsf{Q}$—to actually **prove** (and **refute**) the relevant arithmetical instances about numerals!

This brings us to the three core notions of representability in a formal $\mathcal{L}_A$-theory $T$.

> [!abstract] Definition: Strong Representability, Weak Representability, and Function Representability
> Let $T$ be an $\mathcal{L}_A$-theory, let $R \subseteq \mathbb{N}^k$ be a $k$-ary relation, and let $f: \mathbb{N}^k \to \mathbb{N}$ be a total $k$-ary function.
> 1. An $\mathcal{L}_A$-formula $\varphi(x_1, \dots, x_k)$ **strongly represents** (or simply **represents**) $R$ in $T$ if for every $\vec{n} = (n_1, \dots, n_k) \in \mathbb{N}^k$:
>    $$
>    \begin{aligned}
>    R(n_1, \dots, n_k) &\implies T \vdash \varphi(\overline{n_1}, \dots, \overline{n_k}), \\
>    \neg R(n_1, \dots, n_k) &\implies T \vdash \neg\varphi(\overline{n_1}, \dots, \overline{n_k}).
>    \end{aligned}
>    $$
> 2. An $\mathcal{L}_A$-formula $\varphi(x_1, \dots, x_k)$ **weakly represents** $R$ in $T$ if for every $\vec{n} = (n_1, \dots, n_k) \in \mathbb{N}^k$:
>    $$
>    R(n_1, \dots, n_k) \iff T \vdash \varphi(\overline{n_1}, \dots, \overline{n_k}).
>    $$
> 3. An $\mathcal{L}_A$-formula $\varphi(x_1, \dots, x_k, y)$ **represents** (or **functionally represents**) the total function $f$ in $T$ if for every $\vec{n} = (n_1, \dots, n_k) \in \mathbb{N}^k$:
>    $$
>    T \vdash \forall y \, \Bigl(\varphi(\overline{n_1}, \dots, \overline{n_k}, y) \leftrightarrow y = \overline{f(n_1, \dots, n_k)}\Bigr).
>    $$

Let us pause and unpack the subtle relationships among these three concepts, because conflating them is a classic source of confusion:

- **Monotonicity:** If $T_1 \subseteq T_2$ (or more generally every theorem of $T_1$ is provable in $T_2$), then every relation strongly represented in $T_1$ by $\varphi$ is *automatically* strongly represented in $T_2$ by the exact same $\varphi$, and every function represented in $T_1$ by $\psi$ is automatically represented in $T_2$ by the exact same $\psi$. This is why proving representability in $\mathsf{Q}$ is such a massive payoff: it works simultaneously for $\mathsf{Q}$, $\mathsf{PA}$, and every stronger arithmetical theory! By contrast, *weak* representability is *not* automatically inherited by arbitrary extensions $T_2 \supseteq T_1$, because $T_2$ might prove $\varphi(\overline{\vec{n}})$ for some $\vec{n} \notin R$. (However, if $T_2$ is $\Sigma_1$-sound and $\varphi$ is $\Sigma_1$ defining $R$ in $\mathfrak{N}$, weak representability *is* preserved.)
- **Strong vs. Weak Representability:** Whenever $T$ is **consistent**, strong representability immediately implies weak representability (via the same formula $\varphi$): if $\neg R(\vec{n})$, then $T \vdash \neg\varphi(\overline{\vec{n}})$, which by consistency forces $T \nvdash \varphi(\overline{\vec{n}})$. If $T$ is *inconsistent*, however, every sentence is provable in $T$, so every relation is vacuously strongly represented by $0 = 0$, whereas the only weakly representable relation is $\mathbb{N}^k$ itself!
- **Equivalent formulation of function representability:** Notice that $T \vdash \forall y \, (\varphi(\overline{\vec{n}}, y) \leftrightarrow y = \overline{m})$ is equivalent in $\mathcal{H}_1$ to the conjunction of two conditions: (i) *existence* $T \vdash \varphi(\overline{\vec{n}}, \overline{m})$, and (ii) *uniqueness* $T \vdash \forall y \, (\varphi(\overline{\vec{n}}, y) \to y = \overline{m})$. Indeed, (i) and equality congruence (E4) immediately yield $y = \overline{m} \to \varphi(\overline{\vec{n}}, y)$; conversely, instantiating the biconditional at $y := \overline{m}$ via (Q1-logic) and (E1) yields (i).

How do function representability and relation representability interact inside extensions of $\mathsf{Q}$? Exactly as you would hope, via the **graph** $G_f := \{(\vec{n}, m) \in \mathbb{N}^{k+1} \mid f(\vec{n}) = m\}$ and the **characteristic function** $\chi_R: \mathbb{N}^k \to \{0, 1\}$ (defined by $\chi_R(\vec{n}) = 1$ if $R(\vec{n})$ holds, and $\chi_R(\vec{n}) = 0$ if $\neg R(\vec{n})$).

> [!theorem] Proposition 14.2.1 (Function vs. Relation Representability)
> Let $T$ be any $\mathcal{L}_A$-theory extending $\mathsf{Q}$.
> 1. If a total function $f: \mathbb{N}^k \to \mathbb{N}$ is represented in $T$ by $\varphi(\vec{x}, y)$, then its graph $G_f$ is strongly represented in $T$ by the same formula $\varphi(\vec{x}, y)$.
> 2. A relation $R \subseteq \mathbb{N}^k$ is strongly representable in $T$ if and only if its characteristic function $\chi_R$ is representable in $T$. Moreover, if $\chi_R$ is represented in $T$ by a $\Sigma_1$ formula $\psi(\vec{x}, y)$, then $R$ is strongly represented in $T$ by the $\Sigma_1$ formula $\psi(\vec{x}, \overline{1})$.

**Proof:**
For (1), fix $\vec{n} \in \mathbb{N}^k$ and $m \in \mathbb{N}$. Since $\varphi$ represents $f$ in $T$, we have $T \vdash \forall y \, (\varphi(\overline{\vec{n}}, y) \leftrightarrow y = \overline{f(\vec{n})})$. Instantiating $y := \overline{m}$ via (Q1-logic) gives
$$
T \vdash \varphi(\overline{\vec{n}}, \overline{m}) \leftrightarrow \overline{m} = \overline{f(\vec{n})}.
$$
If $(\vec{n}, m) \in G_f$, then $m = f(\vec{n})$, so $T \vdash \overline{m} = \overline{f(\vec{n})}$ by (E1), whence $T \vdash \varphi(\overline{\vec{n}}, \overline{m})$. If $(\vec{n}, m) \notin G_f$, then $m \neq f(\vec{n})$, so by the **Numeral Correctness Theorem** in $\mathsf{Q}$ (Chapter 12), $\mathsf{Q} \vdash \overline{m} \neq \overline{f(\vec{n})}$, whence $T \vdash \neg\varphi(\overline{\vec{n}}, \overline{m})$. Thus $\varphi$ strongly represents $G_f$ in $T$.

For (2), first suppose $\chi_R$ is represented in $T$ by $\psi(\vec{x}, y)$, and set $\varphi(\vec{x}) :\equiv \psi(\vec{x}, \overline{1})$. Clearly $\varphi$ is $\Sigma_1$ whenever $\psi$ is $\Sigma_1$. For any $\vec{n} \in \mathbb{N}^k$:
- If $R(\vec{n})$ holds, then $\chi_R(\vec{n}) = 1$, so $T \vdash \psi(\overline{\vec{n}}, \overline{1})$, i.e., $T \vdash \varphi(\overline{\vec{n}})$.
- If $R(\vec{n})$ fails, then $\chi_R(\vec{n}) = 0$, so instantiating $T \vdash \forall y \, (\psi(\overline{\vec{n}}, y) \leftrightarrow y = \overline{0})$ at $y := \overline{1}$ gives $T \vdash \psi(\overline{\vec{n}}, \overline{1}) \leftrightarrow \overline{1} = \overline{0}$. By Axiom (Q1) of $\mathsf{Q}$, $T \vdash \overline{1} \neq \overline{0}$, and therefore $T \vdash \neg\varphi(\overline{\vec{n}})$.

Conversely, suppose $R$ is strongly represented in $T$ by $\varphi(\vec{x})$, and define
$$
\psi(\vec{x}, y) :\equiv \bigl(\varphi(\vec{x}) \land y = \overline{1}\bigr) \lor \bigl(\neg\varphi(\vec{x}) \land y = \overline{0}\bigr).
$$
Fix $\vec{n} \in \mathbb{N}^k$. If $R(\vec{n})$ holds, then $T \vdash \varphi(\overline{\vec{n}})$, which refutes the second disjunct $\neg\varphi(\overline{\vec{n}}) \land y = \overline{0}$ and simplifies the first disjunct to $y = \overline{1}$, giving $T \vdash \forall y \, (\psi(\overline{\vec{n}}, y) \leftrightarrow y = \overline{1})$. Symmetrically, if $\neg R(\vec{n})$, then $T \vdash \neg\varphi(\overline{\vec{n}})$, which refutes the first disjunct and simplifies the second to $y = \overline{0}$, giving $T \vdash \forall y \, (\psi(\overline{\vec{n}}, y) \leftrightarrow y = \overline{0})$. Hence $\psi$ represents $\chi_R$ in $T$. $\blacksquare$

## Stage 1: $\Sigma_1$-Definability of Partial Recursive Functions

We will prove our main Representability Theorem in two cleanly separated stages—a strategy that reveals the exact division of labor between *semantics* ($\mathfrak{N}$) and *deduction* ($\mathsf{Q}$):

- **Stage 1 (Semantics in $\mathfrak{N}$):** Using Gödel's $\beta$-Function Lemma and $\Sigma_1$-closure (Section 14.1), we prove that *every* partial recursive function has a $\Sigma_1$-definable graph in $\mathfrak{N}$.
- **Stage 2 (Deduction in $\mathsf{Q}$):** Given any total recursive function $f$ and its $\Sigma_1$-defining formula from Stage 1, we apply a clever **least-witness modification** to force $\mathsf{Q}$ to prove uniqueness of outputs—using *only* $\Delta_0$-Completeness, the Bounded Quantifier Lemma, and trichotomy (Q10), without ever touching induction!

Let us execute Stage 1 right now.

> [!theorem] Theorem 14.2.2 ($\Sigma_1$-Definability of Partial Recursive Functions)
> Every partial recursive function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ has a $\Sigma_1$-definable graph in $\mathfrak{N}$: that is, there exists a single-quantifier $\Sigma_1$ formula $\varphi_f(x_1, \dots, x_k, y)$ such that for all $\vec{n} \in \mathbb{N}^k$ and $m \in \mathbb{N}$,
> $$
> \mathfrak{N} \models \varphi_f[\,\vec{n}, m\,] \iff f(\vec{n}) \downarrow \text{ and } f(\vec{n}) = m.
> $$

**Proof:**
We proceed by structural induction on the inductive definition of the class of partial recursive functions from Chapter 13 (initial functions, composition, primitive recursion, and unbounded $\mu$-minimization). Throughout, we use **Lemma 14.1.4** freely to convert combinations of $\Sigma_1$ formulas under $\land$, $\exists$, bounded $\exists$, and bounded $\forall$ back into single-quantifier $\Sigma_1$ formulas.

**Base Case (Initial Functions):**
- *Zero function* $Z(x) = 0$: defined by $\varphi_Z(x, y) :\equiv (y = 0 \land x = x)$ (or simply $y = 0$ for the $0$-ary constant $0$).
- *Successor function* $S(x) = x + 1$: defined by $\varphi_S(x, y) :\equiv (y = S(x))$.
- *Projection functions* $P_i^k(x_1, \dots, x_k) = x_i$ ($1 \le i \le k$): defined by $\varphi_{P_i^k}(x_1, \dots, x_k, y) :\equiv (y = x_i)$.

All three are quantifier-free (hence $\Delta_0$, and thus equivalent in $\mathfrak{N}$ to $\Sigma_1$ formulas).

**Inductive Step 1 (Composition):**
Suppose $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is defined by $f(\vec{x}) \simeq h\bigl(g_1(\vec{x}), \dots, g_r(\vec{x})\bigr)$, where $h: \mathbb{N}^r \rightharpoonup \mathbb{N}$ and $g_1, \dots, g_r: \mathbb{N}^k \rightharpoonup \mathbb{N}$ already have $\Sigma_1$ graph-defining formulas $\varphi_h(z_1, \dots, z_r, y)$ and $\varphi_{g_j}(\vec{x}, z_j)$ ($1 \le j \le r$). Under strict partial-function composition, $f(\vec{n}) \downarrow = m$ if and only if there exist intermediate outputs $b_1, \dots, b_r \in \mathbb{N}$ such that $g_j(\vec{n}) \downarrow = b_j$ for every $1 \le j \le r$ and $h(b_1, \dots, b_r) \downarrow = m$. Therefore, the graph of $f$ is defined in $\mathfrak{N}$ by
$$
\exists z_1 \dots \exists z_r \, \Bigl(\varphi_{g_1}(\vec{x}, z_1) \land \dots \land \varphi_{g_r}(\vec{x}, z_r) \land \varphi_h(z_1, \dots, z_r, y)\Bigr).
$$
By Lemma 14.1.4, this is equivalent in $\mathfrak{N}$ to a single-quantifier $\Sigma_1$ formula $\varphi_f(\vec{x}, y)$.

**Inductive Step 2 (Primitive Recursion):**
Suppose $f: \mathbb{N}^{k+1} \rightharpoonup \mathbb{N}$ is defined from $g: \mathbb{N}^k \rightharpoonup \mathbb{N}$ and $h: \mathbb{N}^{k+2} \rightharpoonup \mathbb{N}$ by
$$
f(\vec{x}, 0) \simeq g(\vec{x}), \qquad f(\vec{x}, t + 1) \simeq h\bigl(\vec{x}, t, f(\vec{x}, t)\bigr),
$$
where $G_g$ and $G_h$ are defined in $\mathfrak{N}$ by $\Sigma_1$ formulas $\varphi_g(\vec{x}, y)$ and $\varphi_h(\vec{x}, i, u, v)$.

By the definition of primitive recursion on partial functions, $f(\vec{n}, t) \downarrow = m$ if and only if there exists a finite sequence $(a_0, a_1, \dots, a_t) \in \mathbb{N}^{t+1}$ such that $g(\vec{n}) \downarrow = a_0$, $h(\vec{n}, i, a_i) \downarrow = a_{i+1}$ for every $i < t$, and $a_t = m$. Using Gödel's $\beta$-function and its $\Delta_0$ formula $B(c, d, i, u)$, consider the formula
$$
\begin{aligned}
\Phi(\vec{x}, t, y) :\equiv \exists c \, \exists d \, \Bigl(
  &\exists u_0 \le c \, \bigl(B(c, d, 0, u_0) \land \varphi_g(\vec{x}, u_0)\bigr) \\
  &\land \forall i < t \, \exists u \le c \, \exists v \le c \, \bigl(B(c, d, i, u) \land B(c, d, S(i), v) \land \varphi_h(\vec{x}, i, u, v)\bigr) \\
  &\land B(c, d, t, y)
\Bigr).
\end{aligned}
$$
Let us check carefully that $\Phi$ defines $G_f$ in $\mathfrak{N}$:
- If $f(\vec{n}, t) \downarrow = m$, then $f(\vec{n}, i) \downarrow$ for every $0 \le i \le t$; setting $a_i := f(\vec{n}, i)$ and invoking **Theorem 14.1.3 (Gödel's $\beta$-Function Lemma)** yields $(c, d) \in \mathbb{N}^2$ with $\beta(c, d, i) = a_i$ for all $0 \le i \le t$. Since $\beta(c, d, i) \le c$ for every $i$, taking $u_0 = a_0$, $u = a_i$, and $v = a_{i+1}$ shows that $\mathfrak{N} \models \Phi[\,\vec{n}, t, m\,]$.
- Conversely, suppose $(c, d)$ witnesses $\mathfrak{N} \models \Phi[\,\vec{n}, t, m\,]$. We prove by induction on $i \in \{0, 1, \dots, t\}$ that $f(\vec{n}, i) \downarrow = \beta(c, d, i)$. For $i = 0$, the first conjunct gives $u_0 = \beta(c, d, 0)$ with $\mathfrak{N} \models \varphi_g[\,\vec{n}, u_0\,]$, so $f(\vec{n}, 0) \simeq g(\vec{n}) \downarrow = \beta(c, d, 0)$. For the step $i < t$, assume $f(\vec{n}, i) \downarrow = \beta(c, d, i)$; the bounded universal clause at $i$ gives $u = \beta(c, d, i)$ and $v = \beta(c, d, i + 1)$ with $h(\vec{n}, i, u) \downarrow = v$, so $f(\vec{n}, i + 1) \simeq h(\vec{n}, i, f(\vec{n}, i)) \downarrow = v = \beta(c, d, i + 1)$. At $i = t$, the last conjunct $B(c, d, t, m)$ yields $m = \beta(c, d, t) = f(\vec{n}, t)$.

Because $B$ is $\Delta_0$, $\varphi_g$ and $\varphi_h$ are $\Sigma_1$, and $\Phi$ is built using $\land$, bounded $\exists$, bounded $\forall i < t$, and unbounded $\exists c \, \exists d$, **Lemma 14.1.4** guarantees that $\Phi$ is equivalent in $\mathfrak{N}$ to a single-quantifier $\Sigma_1$ formula $\varphi_f(\vec{x}, t, y)$.

**Inductive Step 3 (Unbounded $\mu$-Minimization):**
Suppose $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is defined from $g: \mathbb{N}^{k+1} \rightharpoonup \mathbb{N}$ by
$$
f(\vec{x}) \simeq \mu z \, \bigl[g(\vec{x}, z) = 0\bigr],
$$
where $G_g$ is defined in $\mathfrak{N}$ by the $\Sigma_1$ formula $\varphi_g(\vec{x}, z, u)$.

Pause here and watch a crucial subtlety! Under the semantics of partial $\mu$-minimization (Chapter 13), $f(\vec{n}) \downarrow = y$ holds if and only if:
1. $g(\vec{n}, y) \downarrow = 0$, **and**
2. for every $z < y$, the computation $g(\vec{n}, z)$ *halts* and returns a *nonzero* value—i.e., there exists $v \in \mathbb{N}$ such that $g(\vec{n}, z) \downarrow = v + 1$.

Notice how tempting—and doubly fatal!—it would be to write $\forall z < y \, \neg\varphi_g(\vec{x}, z, 0)$ for condition (2): first, negating $\varphi_g$ would destroy the $\Sigma_1$ form; second, for a partial function $g$, $\neg\varphi_g(\vec{n}, z, 0)$ holds even when $g(\vec{n}, z) \uparrow$ (diverges!), which violates the strict definition of $\mu$-minimization. Writing condition (2) *positively* as $\forall z < y \, \exists v \, \varphi_g(\vec{x}, z, S(v))$ fixes both problems at once! Thus $G_f$ is defined in $\mathfrak{N}$ by
$$
\varphi_g(\vec{x}, y, 0) \land \forall z < y \, \exists v \, \varphi_g(\vec{x}, z, S(v)).
$$
Since $\varphi_g$ is $\Sigma_1$ and we have applied only term substitution, $\exists v$, bounded $\forall z < y$, and $\land$, **Lemma 14.1.4** produces an equivalent single-quantifier $\Sigma_1$ formula $\varphi_f(\vec{x}, y)$. This completes the structural induction. $\blacksquare$

Two immediate consequences of Theorem 14.2.2 give us the exact normal form we need for Stage 2 and establish the semantic half of our characterization of recursively enumerable relations.

> [!theorem] Corollary 14.2.3 (Bounded-Output $\Sigma_1$ Normal Form and $\Sigma_1$-Definability of r.e. Relations)
> 1. **Bounded-Output Normal Form:** For every partial recursive function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$, there exists a $\Delta_0$ formula $\theta_f(\vec{x}, y, w)$ such that:
>    - $\theta_f(\vec{x}, y, w) \to y \le w$ is logically valid (in fact, $y \le w$ appears as an explicit conjunct of $\theta_f$), and
>    - the $\Sigma_1$ formula $\exists w \, \theta_f(\vec{x}, y, w)$ defines the graph $G_f$ in $\mathfrak{N}$.
> 2. **Every r.e. Relation Is $\Sigma_1$-Definable:** Every recursively enumerable relation $R \subseteq \mathbb{N}^k$ is defined in $\mathfrak{N}$ by a single-quantifier $\Sigma_1$ formula.

**Proof:**
For (1), Theorem 14.2.2 gives a $\Delta_0$ formula $\delta(\vec{x}, y, u)$ such that $\exists u \, \delta(\vec{x}, y, u)$ defines $G_f$ in $\mathfrak{N}$. Choose a fresh variable $w$ and set
$$
\theta_f(\vec{x}, y, w) :\equiv y \le w \land \exists u \le w \, \delta(\vec{x}, y, u).
$$
Clearly $\theta_f$ is $\Delta_0$ and contains $y \le w$ as a conjunct. For any $\vec{n} \in \mathbb{N}^k$ and $m \in \mathbb{N}$, if $\mathfrak{N} \models \exists u \, \delta[\,\vec{n}, m, u\,]$ with witness $u_0$, then $w := m + u_0$ satisfies $m \le w$ and $u_0 \le w$, so $\mathfrak{N} \models \theta_f[\,\vec{n}, m, w\,]$; conversely, $\mathfrak{N} \models \theta_f[\,\vec{n}, m, w\,]$ trivially implies $\mathfrak{N} \models \exists u \, \delta[\,\vec{n}, m, u\,]$.

For (2), let $R \subseteq \mathbb{N}^k$ be recursively enumerable. By the **Projection Characterization of r.e. Sets** (Chapter 13), there exists a primitive recursive relation $P \subseteq \mathbb{N}^{k+1}$ such that
$$
R(\vec{n}) \iff \exists z \in \mathbb{N} \, P(\vec{n}, z) \qquad \text{for all } \vec{n} \in \mathbb{N}^k.
$$
Since the characteristic function $\chi_P$ is primitive recursive (hence partial recursive), Theorem 14.2.2 furnishes a $\Sigma_1$ formula $\varphi_{\chi_P}(\vec{x}, z, y)$ defining $G_{\chi_P}$ in $\mathfrak{N}$. Then
$$
R(\vec{n}) \iff \exists z \in \mathbb{N} \, \bigl(\chi_P(\vec{n}, z) = 1\bigr) \iff \mathfrak{N} \models \exists z \, \varphi_{\chi_P}[\,\vec{n}, z, 1\,].
$$
By Lemma 14.1.4, $\exists z \, \varphi_{\chi_P}(\vec{x}, z, \overline{1})$ is equivalent in $\mathfrak{N}$ to a single-quantifier $\Sigma_1$ formula defining $R$. $\blacksquare$

## Stage 2: Taming Uniqueness Without Induction — The Representability Theorem

Pause and ask yourself: we already have a $\Sigma_1$ formula $\exists w \, \theta(\vec{x}, y, w)$ that defines the graph of a total recursive function $f$ in $\mathfrak{N}$. Why aren't we done?

Look at what **$\Sigma_1$-Completeness of $\mathsf{Q}$** (Chapter 12) gives us for free: if $f(\vec{n}) = m$, then $\exists w \, \theta(\overline{\vec{n}}, \overline{m}, w)$ is a true $\Sigma_1$ sentence, so $\mathsf{Q} \vdash \exists w \, \theta(\overline{\vec{n}}, \overline{m}, w)$ immediately! That gives us the *existence* half of representability.

What about the *uniqueness* half, $\mathsf{Q} \vdash \forall y \, (\varphi(\overline{\vec{n}}, y) \to y = \overline{m})$? Here is the rub: $\exists w \, \theta(\overline{\vec{n}}, y, w)$ can fail to be provably unique in $\mathsf{Q}$! Why? Because in a nonstandard model of $\mathsf{Q}$, there might be an *infinite* witness $w$ together with a bizarre nonstandard output $y \neq \overline{m}$ satisfying $\theta(\overline{\vec{n}}, y, w)$, and $\mathsf{Q}$ has no induction to rule out infinite witnesses!

Wait—how can we block *all* infinite witnesses $w$ larger than the true standard witness $w_0$, using nothing more than the trichotomy axiom (Q10) and bounded quantifiers?

**By insisting that $w$ be the LEAST witness!** Look at this surgical modification of $\exists w \, \theta(\vec{x}, y, w)$:
$$
\psi_f(\vec{x}, y) :\equiv \exists w \, \Bigl(\theta(\vec{x}, y, w) \land \forall w' < w \, \forall y' \le w' \, \neg\theta(\vec{x}, y', w')\Bigr).
$$
Read $\psi_f(\vec{x}, y)$ out loud: *"There exists a witness $w$ certifying output $y$, and no strictly smaller $w' < w$ certifies ANY output $y' \le w'$."*

Why does this defeat nonstandard witnesses $w$ in $\mathsf{Q}$? Fix $\vec{n}$ and let $w_0$ be the true *least* standard witness for $m = f(\vec{n})$. Now suppose $\mathsf{Q}$ is handed *any* candidate pair $(y, w)$—possibly nonstandard!—satisfying the matrix of $\psi_f(\overline{\vec{n}}, y)$. Compare $w$ against $\overline{w_0}$ via **Axiom (Q10)**:
- If $w < \overline{w_0}$, then $w$ violates the true $\Delta_0$ fact (provable in $\mathsf{Q}$!) that *nothing* below $\overline{w_0}$ works!
- If $\overline{w_0} < w$, then $w$'s own minimality clause $\forall w' < w \, \forall y' \le w' \, \neg\theta(\overline{\vec{n}}, y', w')$ gets instantiated at $w' := \overline{w_0}$ and $y' := \overline{m}$, contradicting the true $\Delta_0$ fact $\theta(\overline{\vec{n}}, \overline{m}, \overline{w_0})$!
- Thus $w$ is pinned down to $w = \overline{w_0}$! And because $\theta$ has the bounded-output conjunct $y \le w$, we get $y \le \overline{w_0}$, trapping $y$ inside the finite standard list $\{\overline{0}, \overline{1}, \dots, \overline{w_0}\}$, where $\Delta_0$-Completeness eliminates every wrong value $j \neq m$!

> [!figure] Figure Placeholder: Figure 14.2 - The Least Witness in Robinson Arithmetic
> *A grid of candidate pairs $(w,y)$ with $y \le w$ separates the failed checks below $w_0$, the unique output $m$ at $w_0$, and the later witnesses excluded by minimality.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch14 - Coding, Representability, and Arithmetization of Syntax/fig_14_2_least_witness/fig_14_2_least_witness.webp`

Let us write this down as a theorem and check every single deduction step with complete rigor.

> [!theorem] Theorem 14.2.4 (The Representability Theorem)
> 1. **Total Recursive Functions:** Every total recursive function $f: \mathbb{N}^k \to \mathbb{N}$ is represented in $\mathsf{Q}$ (and hence in every extension $T \supseteq \mathsf{Q}$) by a $\Sigma_1$ formula $\psi_f(x_1, \dots, x_k, y)$: for all $\vec{n} \in \mathbb{N}^k$,
>    $$
>    \mathsf{Q} \vdash \forall y \, \Bigl(\psi_f(\overline{n_1}, \dots, \overline{n_k}, y) \leftrightarrow y = \overline{f(n_1, \dots, n_k)}\Bigr).
>    $$
> 2. **Recursive Relations:** Every recursive relation $R \subseteq \mathbb{N}^k$ is strongly representable in $\mathsf{Q}$ (and hence in every extension $T \supseteq \mathsf{Q}$) by a $\Sigma_1$ formula.
> 3. **Recursively Enumerable Relations:** Every recursively enumerable relation $R \subseteq \mathbb{N}^k$ is $\Sigma_1$-definable in $\mathfrak{N}$ and weakly representable in $\mathsf{Q}$ (and in every $\Sigma_1$-sound extension $T \supseteq \mathsf{Q}$).

**Proof:**
**(1) Total Recursive Functions:** Let $f: \mathbb{N}^k \to \mathbb{N}$ be total recursive. By Corollary 14.2.3(1), there exists a $\Delta_0$ formula $\theta(\vec{x}, y, w)$ containing $y \le w$ as an explicit conjunct such that $\exists w \, \theta(\vec{x}, y, w)$ defines $G_f$ in $\mathfrak{N}$. Define the least-witness formula
$$
\psi_f(\vec{x}, y) :\equiv \exists w \, \Bigl(\theta(\vec{x}, y, w) \land \forall w' < w \, \forall y' \le w' \, \neg\theta(\vec{x}, y', w')\Bigr).
$$
Because $\theta \in \Delta_0$ and both quantifiers $\forall w' < w$ and $\forall y' \le w'$ are bounded, the matrix inside $\exists w$ is $\Delta_0$, so $\psi_f(\vec{x}, y)$ is a strict $\Sigma_1$ formula.

Now fix an arbitrary tuple $\vec{n} \in \mathbb{N}^k$, and let $m := f(\vec{n})$. Because $f$ is total, $\mathfrak{N} \models \exists w \, \theta(\overline{\vec{n}}, \overline{m}, w)$. By the Well-Ordering Principle on $\mathbb{N}$, let $w_0 \in \mathbb{N}$ be the **least** natural number such that $\mathfrak{N} \models \theta(\overline{\vec{n}}, \overline{m}, \overline{w_0})$.

First, observe that for every $w' < w_0$ and every $y' \le w'$, we must have $\mathfrak{N} \models \neg\theta(\overline{\vec{n}}, \overline{y'}, \overline{w'})$. Indeed, if $\mathfrak{N} \models \theta(\overline{\vec{n}}, \overline{y'}, \overline{w'})$ held, then $\mathfrak{N} \models \exists w \, \theta(\overline{\vec{n}}, \overline{y'}, w)$, which would force $y' = f(\vec{n}) = m$ (since $\exists w \, \theta$ defines the graph of the *function* $f$), yielding $\mathfrak{N} \models \theta(\overline{\vec{n}}, \overline{m}, \overline{w'})$ with $w' < w_0$—contradicting the minimality of $w_0$. Consequently, the following three $\Delta_0$ sentences are all true in $\mathfrak{N}$, and hence **provable in $\mathsf{Q}$** by **$\Delta_0$-Completeness of $\mathsf{Q}$** (Chapter 12):
$$
\begin{aligned}
\text{(A)} &\quad \mathsf{Q} \vdash \theta(\overline{\vec{n}}, \overline{m}, \overline{w_0}), \\
\text{(B)} &\quad \mathsf{Q} \vdash \overline{m} \le \overline{w_0}, \\
\text{(C)} &\quad \mathsf{Q} \vdash \forall w' < \overline{w_0} \, \forall y' \le w' \, \neg\theta(\overline{\vec{n}}, y', w').
\end{aligned}
$$
(Note that (B) holds because $y \le w$ is a conjunct of $\theta$, so $\mathfrak{N} \models \theta(\overline{\vec{n}}, \overline{m}, \overline{w_0})$ implies $m \le w_0$.)

From (A) and (C), existential introduction (at witness $w = \overline{w_0}$) yields $\mathsf{Q} \vdash \psi_f(\overline{\vec{n}}, \overline{m})$. By equality congruence (E4), we immediately obtain the backward implication:
$$
\mathsf{Q} \vdash y = \overline{m} \to \psi_f(\overline{\vec{n}}, y).
$$

For the forward implication $\mathsf{Q} \vdash \psi_f(\overline{\vec{n}}, y) \to y = \overline{m}$, work inside $\mathsf{Q}$ (formally via the Deduction Theorem in $\mathcal{H}_1$) and assume the matrix of $\psi_f(\overline{\vec{n}}, y)$ for an arbitrary variable $w$:
$$
\text{(i) } \theta(\overline{\vec{n}}, y, w) \qquad \text{and} \qquad \text{(ii) } \forall w' < w \, \forall y' \le w' \, \neg\theta(\overline{\vec{n}}, y', w').
$$
By **Axiom (Q10)** (trichotomy of $<$), we have the three-way disjunction
$$
w < \overline{w_0} \quad \lor \quad \overline{w_0} < w \quad \lor \quad w = \overline{w_0}.
$$
We derive $y = \overline{m}$ in each of the three cases:

- **Case 1: $w < \overline{w_0}$.** Because $y \le w$ is a conjunct of $\theta(\overline{\vec{n}}, y, w)$, assumption (i) gives $y \le w$. Instantiating the $\mathsf{Q}$-theorem (C) at $w' := w$ (using $w < \overline{w_0}$) and $y' := y$ (using $y \le w$) via (Q1-logic) and Modus Ponens yields $\neg\theta(\overline{\vec{n}}, y, w)$, contradicting (i). Hence $y = \overline{m}$ follows in Case 1.
- **Case 2: $\overline{w_0} < w$.** Instantiating hypothesis (ii) at $w' := \overline{w_0}$ (using $\overline{w_0} < w$) and $y' := \overline{m}$ (using the $\mathsf{Q}$-theorem (B), $\overline{m} \le \overline{w_0}$) yields $\neg\theta(\overline{\vec{n}}, \overline{m}, \overline{w_0})$, contradicting the $\mathsf{Q}$-theorem (A). Hence $y = \overline{m}$ follows in Case 2.
- **Case 3: $w = \overline{w_0}$.** Substituting $w = \overline{w_0}$ into (i) via (E4) gives $\theta(\overline{\vec{n}}, y, \overline{w_0})$, whose first conjunct is $y \le \overline{w_0}$ (i.e., $y < \overline{w_0} \lor y = \overline{w_0}$). By **Axiom (Q9)**, $\mathsf{Q}$ derives $y < S(\overline{w_0})$, i.e., $y < \overline{w_0 + 1}$. Applying the **Bounded Quantifier Lemma** (Chapter 12) yields
  $$
  y = \overline{0} \lor y = \overline{1} \lor \dots \lor y = \overline{w_0}.
  $$
  We check each $j \in \{0, 1, \dots, w_0\}$:
  - If $j = m$, then $y = \overline{j}$ is directly $y = \overline{m}$.
  - If $j \neq m$, then since $f(\vec{n}) = m \neq j$ and $\exists w \, \theta$ defines $G_f$ in $\mathfrak{N}$, the $\Delta_0$ sentence $\neg\theta(\overline{\vec{n}}, \overline{j}, \overline{w_0})$ is true in $\mathfrak{N}$, hence provable in $\mathsf{Q}$ by $\Delta_0$-Completeness. Together with $y = \overline{j}$ and $\theta(\overline{\vec{n}}, y, \overline{w_0})$, equality congruence yields a contradiction, from which $y = \overline{m}$ follows.

  Thus $y = \overline{m}$ follows in Case 3 as well.

Combining all three cases via (Q10), $\mathsf{Q}$ proves that the matrix of $\psi_f(\overline{\vec{n}}, y)$ implies $y = \overline{m}$. Since $w$ does not occur free in $y = \overline{m}$, existential elimination yields $\mathsf{Q} \vdash \psi_f(\overline{\vec{n}}, y) \to y = \overline{m}$. Putting both directions together and applying Generalization on $y$ yields
$$
\mathsf{Q} \vdash \forall y \, \bigl(\psi_f(\overline{\vec{n}}, y) \leftrightarrow y = \overline{m}\bigr).
$$
By monotonicity, the exact same $\Sigma_1$ formula $\psi_f$ represents $f$ in every extension $T \supseteq \mathsf{Q}$.

**(2) Recursive Relations:** Let $R \subseteq \mathbb{N}^k$ be a recursive relation. Then its characteristic function $\chi_R: \mathbb{N}^k \to \{0, 1\}$ is total recursive. By Part (1), $\chi_R$ is represented in $\mathsf{Q}$ by the $\Sigma_1$ formula $\psi_{\chi_R}(\vec{x}, y)$. By Proposition 14.2.1(2), the $\Sigma_1$ formula $\varphi_R(\vec{x}) :\equiv \psi_{\chi_R}(\vec{x}, \overline{1})$ strongly represents $R$ in $\mathsf{Q}$ (and hence in every extension $T \supseteq \mathsf{Q}$).

**(3) Recursively Enumerable Relations:** Let $R \subseteq \mathbb{N}^k$ be recursively enumerable. By Corollary 14.2.3(2), there exists a $\Sigma_1$ formula $\varphi(\vec{x})$ defining $R$ in $\mathfrak{N}$. Let $T \supseteq \mathsf{Q}$ be any $\Sigma_1$-sound theory (in particular, $T = \mathsf{Q}$ itself, since $\mathfrak{N} \models \mathsf{Q}$). For every $\vec{n} \in \mathbb{N}^k$:
- If $R(\vec{n})$ holds, then $\mathfrak{N} \models \varphi(\overline{\vec{n}})$. Since $\varphi(\overline{\vec{n}})$ is a true $\Sigma_1$ sentence, **$\Sigma_1$-Completeness of $\mathsf{Q}$** (Chapter 12) gives $\mathsf{Q} \vdash \varphi(\overline{\vec{n}})$, and thus $T \vdash \varphi(\overline{\vec{n}})$.
- Conversely, if $T \vdash \varphi(\overline{\vec{n}})$, then by $\Sigma_1$-soundness of $T$, $\mathfrak{N} \models \varphi(\overline{\vec{n}})$, and therefore $R(\vec{n})$ holds.

Hence $\varphi$ weakly represents $R$ in $\mathsf{Q}$ (and in every $\Sigma_1$-sound extension $T \supseteq \mathsf{Q}$). $\blacksquare$

Pause and let the power of Theorem 14.2.4 sink in! Robinson Arithmetic $\mathsf{Q}$ is so weak that it cannot even prove $\forall x \, (0 + x = x)$ or $\forall x \forall y \, (x + y = y + x)$—yet $\mathsf{Q}$ is already strong enough to **faithfully represent every computable function and every decidable predicate in all of mathematics**! Notice also how cleanly $\mathsf{Q}$ proves uniqueness in Part (1) without a single use of transitivity of $<$ or induction: Case 1 and Case 2 match the bounds $w < \overline{w_0}, y \le w$ and $\overline{w_0} < w, \overline{m} \le \overline{w_0}$ literally, while Case 3 uses only (Q9) and the Bounded Quantifier Lemma.

We record one immediate but constantly used consequence of strong representability.

> [!theorem] Corollary 14.2.5 (Faithfulness and $\Sigma_1$ Exactness)
> 1. If $T \supseteq \mathsf{Q}$ is **consistent** and $\varphi(\vec{x})$ strongly represents a relation $R \subseteq \mathbb{N}^k$ in $T$, then for every $\vec{n} \in \mathbb{N}^k$:
>    $$
>    R(\vec{n}) \iff T \vdash \varphi(\overline{\vec{n}}) \qquad \text{and} \qquad \neg R(\vec{n}) \iff T \vdash \neg\varphi(\overline{\vec{n}}).
>    $$
> 2. If $\varphi(\vec{x})$ strongly represents $R \subseteq \mathbb{N}^k$ in $\mathsf{Q}$ (in particular, if $\varphi$ is the $\Sigma_1$ strongly representing formula guaranteed by Theorem 14.2.4(2)), then $\varphi$ also **defines $R$ in $\mathfrak{N}$**:
>    $$
>    R(\vec{n}) \iff \mathsf{Q} \vdash \varphi(\overline{\vec{n}}) \iff \mathfrak{N} \models \varphi(\overline{\vec{n}}).
>    $$

**Proof:**
For (1), the forward implications ($\Rightarrow$) hold by the definition of strong representability. For the backward implications ($\Leftarrow$), if $T \vdash \varphi(\overline{\vec{n}})$ yet $\neg R(\vec{n})$ held, strong representability would also give $T \vdash \neg\varphi(\overline{\vec{n}})$, contradicting consistency of $T$; symmetrically, $T \vdash \neg\varphi(\overline{\vec{n}})$ forces $\neg R(\vec{n})$.

For (2), since $\mathfrak{N} \models \mathsf{Q}$, $\mathsf{Q}$ is consistent and sound with respect to $\mathfrak{N}$. Thus (1) gives $R(\vec{n}) \iff \mathsf{Q} \vdash \varphi(\overline{\vec{n}})$. Moreover, if $R(\vec{n})$ holds then $\mathsf{Q} \vdash \varphi(\overline{\vec{n}})$ implies $\mathfrak{N} \models \varphi(\overline{\vec{n}})$ by Soundness; if $\neg R(\vec{n})$ holds then $\mathsf{Q} \vdash \neg\varphi(\overline{\vec{n}})$ implies $\mathfrak{N} \models \neg\varphi(\overline{\vec{n}})$, so $\mathfrak{N} \not\models \varphi(\overline{\vec{n}})$. $\blacksquare$

## Worked Examples

Let us solidify representability with two hands-on examples: first, seeing why $\Delta_0$-definable relations need *no* least-witness machinery at all; second, watching the least-witness trichotomy of Theorem 14.2.4 operate line-by-line on the factorial function!

> [!example] Example: Strong Representability of $\Delta_0$-Definable Relations — Divisibility in $\mathsf{Q}$
> 1. Prove that every $\Delta_0$-definable relation $R \subseteq \mathbb{N}^k$ is strongly represented in $\mathsf{Q}$ directly by its $\Delta_0$ defining formula $\delta(\vec{x})$.
> 2. Apply this to the binary divisibility relation $x \mid y$ ($\exists q \in \mathbb{N} \, (x \cdot q = y)$), writing out a $\Delta_0$ formula $\mathrm{Div}(x, y)$ that strongly represents it in $\mathsf{Q}$ and explicitly tracing the $\mathsf{Q}$-proofs of $\mathrm{Div}(\overline{3}, \overline{6})$ and $\neg\mathrm{Div}(\overline{3}, \overline{7})$.

**Solution:**
For (1), suppose $\delta(\vec{x})$ is a $\Delta_0$ formula defining $R$ in $\mathfrak{N}$, and fix $\vec{n} \in \mathbb{N}^k$. Because $\Delta_0$ formulas are closed under negation, both $\delta(\overline{\vec{n}})$ and $\neg\delta(\overline{\vec{n}})$ are $\Delta_0$ sentences!
- If $R(\vec{n})$ holds, then $\mathfrak{N} \models \delta(\overline{\vec{n}})$, so **$\Delta_0$-Completeness of $\mathsf{Q}$** (Chapter 12) directly yields $\mathsf{Q} \vdash \delta(\overline{\vec{n}})$.
- If $\neg R(\vec{n})$ holds, then $\mathfrak{N} \models \neg\delta(\overline{\vec{n}})$, so $\Delta_0$-Completeness directly yields $\mathsf{Q} \vdash \neg\delta(\overline{\vec{n}})$.

Thus $\delta(\vec{x})$ strongly represents $R$ in $\mathsf{Q}$ without any modification!

For (2), define the $\Delta_0$ formula
$$
\mathrm{Div}(x, y) :\equiv \exists q \le y \, (x \cdot q = y).
$$
Let us check carefully that $\mathrm{Div}(x, y)$ defines $x \mid y$ in $\mathfrak{N}$—not forgetting the edge case $x = 0$!
- If $x = 0$ and $y = 0$, then $q = 0 \le 0$ satisfies $0 \cdot 0 = 0$, matching $0 \mid 0$.
- If $x = 0$ and $y > 0$, then $0 \cdot q = 0 \neq y$ for all $q$, matching $0 \nmid y$.
- If $x \ge 1$ and $x \cdot q = y$, then $q \le x \cdot q = y$, so any witness $q$ automatically satisfies $q \le y$.

Hence $\mathrm{Div}(x, y)$ defines divisibility in $\mathfrak{N}$, and by part (1) it strongly represents divisibility in $\mathsf{Q}$. Now trace the two concrete derivations inside $\mathsf{Q}$:
- **Proof of $\mathrm{Div}(\overline{3}, \overline{6})$:** By (Q4)–(Q7) (Numeral Correctness), $\mathsf{Q} \vdash \overline{3} \cdot \overline{2} = \overline{6}$. Repeated applications of (Q9) verify $\mathsf{Q} \vdash \overline{2} < \overline{7}$, i.e., $\mathsf{Q} \vdash \overline{2} \le \overline{6}$. Conjoining these gives $\mathsf{Q} \vdash \overline{2} \le \overline{6} \land \overline{3} \cdot \overline{2} = \overline{6}$, and existential introduction at witness $q = \overline{2}$ gives $\mathsf{Q} \vdash \mathrm{Div}(\overline{3}, \overline{6})$.
- **Proof of $\neg\mathrm{Div}(\overline{3}, \overline{7})$:** To prove $\neg\exists q \le \overline{7} \, (\overline{3} \cdot q = \overline{7})$, we prove $\forall q \, (q < \overline{8} \to \overline{3} \cdot q \neq \overline{7})$. Assume $q < \overline{8}$. By the **Bounded Quantifier Lemma** (Chapter 12), $\mathsf{Q}$ expands $q < \overline{8}$ into the eight-way disjunction $q = \overline{0} \lor q = \overline{1} \lor \dots \lor q = \overline{7}$. For each $j \in \{0, 1, \dots, 7\}$, Numeral Correctness computes $\mathsf{Q} \vdash \overline{3} \cdot \overline{j} = \overline{3j}$ and proves $\mathsf{Q} \vdash \overline{3j} \neq \overline{7}$ (since $3j \in \{0, 3, 6, 9, 12, 15, 18, 21\}$ never equals $7$). Thus $q = \overline{j} \to \overline{3} \cdot q \neq \overline{7}$ holds for all eight cases, giving $\mathsf{Q} \vdash \forall q \le \overline{7} \, (\overline{3} \cdot q \neq \overline{7})$, i.e., $\mathsf{Q} \vdash \neg\mathrm{Div}(\overline{3}, \overline{7})$. $\blacksquare$

> [!example] Example: Watching the Least-Witness Trichotomy Work on $\psi_{\mathrm{fact}}(\overline{3}, y)$
> For the factorial function $\mathrm{fact}(n) = n!$, construct its bounded-output $\Delta_0$ matrix $\theta_{\mathrm{fact}}(x, y, w)$ and least-witness $\Sigma_1$ formula $\psi_{\mathrm{fact}}(x, y)$, exhibit an explicit numerical witness for $\mathrm{fact}(3) = 6$, and walk step-by-step through how $\mathsf{Q}$ proves $\forall y \, (\psi_{\mathrm{fact}}(\overline{3}, y) \leftrightarrow y = \overline{6})$.

**Solution:**
Just as in Example 14.1.2 (for exponentiation), $y = x!$ holds in $\mathfrak{N}$ iff there exist $c, d \in \mathbb{N}$ such that $\beta(c, d, 0) = 1$, $\beta(c, d, i + 1) = \beta(c, d, i) \cdot (i + 1)$ for every $i < x$, and $\beta(c, d, x) = y$. Packaging the output bound $y \le w$ and the bounds $c \le w, d \le w$ together gives the $\Delta_0$ bounded-output matrix
$$
\begin{aligned}
\theta_{\mathrm{fact}}(x, y, w) :\equiv y \le w \land \exists c \le w \, \exists d \le w \, \Bigl(
  &B(c, d, 0, \overline{1}) \land B(c, d, x, y) \\
  &\land \forall i < x \, \exists u \le c \, \exists v \le c \, \bigl(B(c, d, i, u) \land B(c, d, S(i), v) \land v = u \cdot S(i)\bigr)
\Bigr).
\end{aligned}
$$
Clearly $\theta_{\mathrm{fact}}$ is $\Delta_0$, contains $y \le w$ as a conjunct, and $\exists w \, \theta_{\mathrm{fact}}(x, y, w)$ defines $y = x!$ in $\mathfrak{N}$. Its least-witness $\Sigma_1$ representing formula is
$$
\psi_{\mathrm{fact}}(x, y) :\equiv \exists w \, \Bigl(\theta_{\mathrm{fact}}(x, y, w) \land \forall w' < w \, \forall y' \le w' \, \neg\theta_{\mathrm{fact}}(x, y', w')\Bigr).
$$

Now specialize to $x = 3$, where $3! = 6$ and the factorial sequence is $(a_0, a_1, a_2, a_3) = (1, 1, 2, 6)$. Let us exhibit a concrete $(c, d)$ certifying that a witness exists! Try $d = 4$, whose moduli are $m_0 = 5$, $m_1 = 9$, $m_2 = 13$, $m_3 = 17$ (pairwise coprime, and all larger than their respective entries $1, 1, 2, 6$). Solving $c \equiv 1 \pmod{5}$, $c \equiv 1 \pmod{9}$, $c \equiv 2 \pmod{13}$, $c \equiv 6 \pmod{17}$ via CRT yields $c = 9271$! Let us verify directly:
$$
9271 = 1854 \cdot 5 + 1, \quad 9271 = 1030 \cdot 9 + 1, \quad 9271 = 713 \cdot 13 + 2, \quad 9271 = 545 \cdot 17 + 6.
$$
Hence $\mathfrak{N} \models \theta_{\mathrm{fact}}(\overline{3}, \overline{6}, \overline{9271})$, confirming that the set $\{w \in \mathbb{N} \mid \mathfrak{N} \models \theta_{\mathrm{fact}}(\overline{3}, \overline{6}, \overline{w})\}$ is nonempty! Let $w_0 \le 9271$ be its **least** element.

Now trace how $\mathsf{Q}$ proves $\forall y \, (\psi_{\mathrm{fact}}(\overline{3}, y) \leftrightarrow y = \overline{6})$:
1. **Existence ($y = \overline{6} \to \psi_{\mathrm{fact}}(\overline{3}, y)$):** By minimality of $w_0$, both $\theta_{\mathrm{fact}}(\overline{3}, \overline{6}, \overline{w_0})$ and $\forall w' < \overline{w_0} \, \forall y' \le w' \, \neg\theta_{\mathrm{fact}}(\overline{3}, y', w')$ are true $\Delta_0$ sentences (any $w' < w_0$ certifying some $y' \le w'$ would force $y' = 3! = 6$, contradicting the minimality of $w_0$). By $\Delta_0$-Completeness, $\mathsf{Q}$ proves both, hence proves $\psi_{\mathrm{fact}}(\overline{3}, \overline{6})$ by existential introduction at $w = \overline{w_0}$, and hence proves $y = \overline{6} \to \psi_{\mathrm{fact}}(\overline{3}, y)$ by (E4).
2. **Uniqueness ($\psi_{\mathrm{fact}}(\overline{3}, y) \to y = \overline{6}$):** Inside $\mathsf{Q}$, assume $w$ satisfies $\theta_{\mathrm{fact}}(\overline{3}, y, w)$ and $\forall w' < w \, \forall y' \le w' \, \neg\theta_{\mathrm{fact}}(\overline{3}, y', w')$, and split into three cases via Axiom (Q10):
   - *If $w < \overline{w_0}$:* Since $\theta_{\mathrm{fact}}(\overline{3}, y, w)$ has $y \le w$ as its first conjunct, instantiating the $\mathsf{Q}$-theorem $\forall w' < \overline{w_0} \, \forall y' \le w' \, \neg\theta_{\mathrm{fact}}(\overline{3}, y', w')$ at $w' := w, y' := y$ yields $\neg\theta_{\mathrm{fact}}(\overline{3}, y, w)$, a contradiction.
   - *If $\overline{w_0} < w$:* Instantiating our assumption $\forall w' < w \, \forall y' \le w' \, \neg\theta_{\mathrm{fact}}(\overline{3}, y', w')$ at $w' := \overline{w_0}, y' := \overline{6}$ (valid since $\mathsf{Q} \vdash \overline{6} \le \overline{w_0}$) yields $\neg\theta_{\mathrm{fact}}(\overline{3}, \overline{6}, \overline{w_0})$, contradicting $\mathsf{Q} \vdash \theta_{\mathrm{fact}}(\overline{3}, \overline{6}, \overline{w_0})$.
   - *If $w = \overline{w_0}$:* Then $\theta_{\mathrm{fact}}(\overline{3}, y, \overline{w_0})$ forces $y \le \overline{w_0}$, so (Q9) and the Bounded Quantifier Lemma expand $y < \overline{w_0 + 1}$ into $y = \overline{0} \lor y = \overline{1} \lor \dots \lor y = \overline{w_0}$. For every $j \in \{0, \dots, w_0\} \setminus \{6\}$, the true $\Delta_0$ sentence $\neg\theta_{\mathrm{fact}}(\overline{3}, \overline{j}, \overline{w_0})$ is provable in $\mathsf{Q}$ and eliminates the case $y = \overline{j}$, leaving only $y = \overline{6}$!

Every step is completely finite and mechanical—no induction needed anywhere! $\blacksquare$

## 14.2 Exercises

### Problem 14.2.1: Upgrading Strong Graph Representability to Function Representability

> [!abstract] Problem Statement
> Prove the converse of Proposition 14.2.1(1): if $T$ is an $\mathcal{L}_A$-theory extending $\mathsf{Q}$ and $f: \mathbb{N}^k \to \mathbb{N}$ is a total function whose graph $G_f$ is strongly represented in $T$ by an $\mathcal{L}_A$-formula $\varphi(\vec{x}, y)$, then the formula
> $$
> \psi(\vec{x}, y) :\equiv \varphi(\vec{x}, y) \land \forall z < y \, \neg\varphi(\vec{x}, z)
> $$
> functionally represents $f$ in $T$ (note that $\varphi$ is **not** assumed to be $\Sigma_1$).

### Problem 14.2.2: Exact Characterization of Representable Relations in Effective Theories

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{Q}$ be a **consistent** $\mathcal{L}_A$-theory whose set of theorem Gödel numbers $\ulcorner \mathrm{Thm}(T) \urcorner$ is recursively enumerable (a property proved for every effectively axiomatized theory in Section 14.4). Assuming that the substitution function sending $(\ulcorner \varphi(x_1, \dots, x_k) \urcorner, n_1, \dots, n_k)$ to $\ulcorner \varphi(\overline{n_1}, \dots, \overline{n_k}) \urcorner$ is total recursive (proved in Section 14.3), prove:
> 1. Every relation $R \subseteq \mathbb{N}^k$ weakly representable in $T$ is recursively enumerable.
> 2. A relation $R \subseteq \mathbb{N}^k$ is strongly representable in $T$ if and only if $R$ is **recursive**.

### Problem 14.2.3: Dropping Consistency or Effective Axiomatization

> [!abstract] Problem Statement
> 1. Let $T$ be an *inconsistent* $\mathcal{L}_A$-theory. Determine precisely which relations $R \subseteq \mathbb{N}^k$ are strongly representable in $T$, and which are weakly representable in $T$.
> 2. Let $\mathrm{Th}(\mathfrak{N}) := \{\sigma \mid \sigma \text{ is an } \mathcal{L}_A\text{-sentence and } \mathfrak{N} \models \sigma\}$ be true arithmetic. Prove that the non-recursive Halting Set $K \subseteq \mathbb{N}$ is **strongly representable** in $\mathrm{Th}(\mathfrak{N})$. Combined with Problem 14.2.2, what does this immediately imply about the set $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$?

### Problem 14.2.4: The Rosser Separation Lemma in $\mathsf{Q}$

> [!abstract] Problem Statement
> Let $A, B \subseteq \mathbb{N}$ be two **disjoint** recursively enumerable sets ($A \cap B = \emptyset$). By Corollary 14.2.3(2), there exist $\Delta_0$ formulas $\alpha(x, w)$ and $\beta(x, w)$ such that $\exists w \, \alpha(x, w)$ defines $A$ in $\mathfrak{N}$ and $\exists w \, \beta(x, w)$ defines $B$ in $\mathfrak{N}$. Consider the $\Sigma_1$ formula
> $$
> \rho(x) :\equiv \exists w \, \Bigl(\alpha(x, w) \land \forall w' \le w \, \neg\beta(x, w')\Bigr).
> $$
> Prove directly from the axioms of $\mathsf{Q}$ (and $\Delta_0$-Completeness) that for every $n \in \mathbb{N}$:
> 1. If $n \in A$, then $\mathsf{Q} \vdash \rho(\overline{n})$.
> 2. If $n \in B$, then $\mathsf{Q} \vdash \neg\rho(\overline{n})$.

### Problem 14.2.5: Converse of $\Sigma_1$-Definability ($\Delta_0 \subseteq \mathrm{PR}$ and Graph Characterization)

> [!abstract] Problem Statement
> 1. Prove by structural induction on $\Delta_0$ formulas that every $\Delta_0$-definable relation $R \subseteq \mathbb{N}^k$ is **primitive recursive**.
> 2. Deduce that:
>    - A relation $R \subseteq \mathbb{N}^k$ is recursively enumerable if and only if $R$ is $\Sigma_1$-definable in $\mathfrak{N}$.
>    - A total function $f: \mathbb{N}^k \to \mathbb{N}$ is recursive if and only if its graph $G_f$ is $\Sigma_1$-definable in $\mathfrak{N}$.

### Problem 14.2.6: Separating Weak and Strong Representability in $\mathsf{Q}$

> [!abstract] Problem Statement
> Assuming that $\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$ is recursively enumerable (proved in Section 14.4) and that the Halting Set $K \subseteq \mathbb{N}$ is recursively enumerable but not recursive (Chapter 13), prove that there exists a $\Sigma_1$ formula $\varphi(x)$ that **weakly represents** $K$ in $\mathsf{Q}$ (and in every $\Sigma_1$-sound extension $T \supseteq \mathsf{Q}$), yet **no** $\mathcal{L}_A$-formula $\psi(x)$ strongly represents $K$ in $\mathsf{Q}$.

---

# 14.3 Arithmetization of Syntax (Gödel Numbering)

## Returning to Prime-Power Sequence Coding

Pause and admire the division of labor we have achieved! In Sections 14.1–14.2, we needed Gödel's $\beta$-function so that we could translate computations *into* the austere language $\mathcal{L}_A$, proving the **Representability Theorem (Theorem 14.2.4)**. Once that theorem is in hand, *every* primitive recursive (and total recursive) function automatically gets represented in $\mathsf{Q}$ by a $\Sigma_1$ formula!

That means when we now turn to coding the syntax of $\mathcal{L}_A$—terms, formulas, substitutions, axioms, and derivations—we do **not** have to wrestle with modular arithmetic by hand! Instead, we can work freely in the comfortable world of **primitive recursive functions** using the **prime-power sequence coding** from Chapter 13: for any finite sequence $(a_0, \dots, a_{k-1}) \in \mathbb{N}^k$,
$$
\langle a_0, \dots, a_{k-1} \rangle := \prod_{i < k} p_i^{a_i + 1}, \qquad \langle \rangle := 1,
$$
where $p_0 = 2, p_1 = 3, p_2 = 5, \dots$ lists the primes in increasing order.

Recall from Chapter 13 that the sequence-checking predicate $\mathrm{Seq}(s)$, the length function $\mathrm{lh}(s)$, the coordinate projection $(s)_i$ (returning $a_i$ when $s = \langle a_0, \dots, a_{k-1} \rangle$ and $i < k$, and $0$ otherwise), and concatenation $s \ast t$ are all **primitive recursive**. Two elementary properties of this coding will carry almost the entire weight of our syntactic proofs:

1. **Injectivity (Unique Decoding):** By the **Fundamental Theorem of Arithmetic** (Chapter 5.4), every positive integer factors uniquely into prime powers, so
   $$
   \langle a_0, \dots, a_{k-1} \rangle = \langle b_0, \dots, b_{m-1} \rangle \iff k = m \text{ and } a_i = b_i \text{ for all } i < k.
   $$
   (Adding $1$ to each exponent $a_i + 1 \ge 1$ guarantees that trailing zeros cannot disappear!)
2. **Strict Subcode Bound:** For every nonempty sequence $s = \langle a_0, \dots, a_{k-1} \rangle$ ($k \ge 1$) and every index $i < k$,
   $$
   a_i < 2^{a_i + 1} \le p_i^{a_i + 1} \le s \qquad \text{and} \qquad \mathrm{lh}(s) = k < 2^k \le \prod_{i < k} p_i^{a_i + 1} = s.
   $$
   Why is the strict inequality $a_i < s$ so vital? Because it means every immediate subexpression of a compound expression has a *strictly smaller* numerical code than the whole expression! That lets us define syntactic predicates and transformations cleanly by **Course-of-Values Recursion** (Chapter 13) and search over subexpressions using **bounded quantifiers** $\exists y < x$ and $\forall y < x$.

## Formation-Tree Gödel Numbers

Remember from Chapter 2 that the primitive vocabulary of $\mathcal{L}_A$ in our Hilbert system $\mathcal{H}_1$ consists of:
- Non-logical symbols: constant $0$, function symbols $S, +, \cdot$, and relation symbol $<$;
- Logical symbols: $=$, $\neg$, $\to$, and $\forall$;
- Countably many individual variables: $v_0, v_1, v_2, \dots$.

Every other symbol we use informally—$\lor$, $\land$, $\leftrightarrow$, $\exists$, $\le$, and bounded quantifiers $\forall x < t$, $\exists x < t$—is officially an abbreviation expanded into $\{\neg, \to, \forall\}$ according to our global conventions from Chapters 1–2:
$$
\begin{aligned}
\varphi \lor \psi &:\equiv (\neg\varphi) \to \psi, & \varphi \land \psi &:\equiv \neg(\varphi \to \neg\psi), \\
\varphi \leftrightarrow \psi &:\equiv (\varphi \to \psi) \land (\psi \to \varphi), & \exists x \, \varphi &:\equiv \neg\forall x \, \neg\varphi.
\end{aligned}
$$
Thus the Gödel number of an abbreviated formula is simply the Gödel number of its official primitive expansion.

Rather than coding expressions as flat character strings with parentheses (an alternative explored in Problems 14.3.1 and 14.3.4), it is cleaner and algebraically far more transparent to assign **formation-tree Gödel numbers**, where each constructor is tagged by a distinct leading integer!

> [!abstract] Definition: Gödel Numbering of $\mathcal{L}_A$ ($\ulcorner e \urcorner$)
> Assign distinct **tag numbers** to the syntactic constructors of $\mathcal{L}_A$ as follows:
>
> | Constructor | $v_i$ | $0$ | $S$ | $+$ | $\cdot$ | $<$ | $=$ | $\neg$ | $\to$ | $\forall$ |
> |---|---|---|---|---|---|---|---|---|---|---|
> | Tag | $0$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ | $13$ | $15$ | $17$ |
>
> We define the **Gödel number** $\ulcorner e \urcorner \in \mathbb{N}$ recursively on the structure of terms, formulas, and finite sequences of formulas:
> 1. **Terms:**
>    $$
>    \begin{aligned}
>    \ulcorner v_i \urcorner &:= \langle 0, i \rangle = 2^1 \cdot 3^{i+1}, & \ulcorner 0 \urcorner &:= \langle 1 \rangle = 2^2 = 4, \\
>    \ulcorner S(t) \urcorner &:= \langle 3, \ulcorner t \urcorner \rangle, & \ulcorner t_1 + t_2 \urcorner &:= \langle 5, \ulcorner t_1 \urcorner, \ulcorner t_2 \urcorner \rangle, \\
>    \ulcorner t_1 \cdot t_2 \urcorner &:= \langle 7, \ulcorner t_1 \urcorner, \ulcorner t_2 \urcorner \rangle. & &
>    \end{aligned}
>    $$
> 2. **Formulas:**
>    $$
>    \begin{aligned}
>    \ulcorner t_1 < t_2 \urcorner &:= \langle 9, \ulcorner t_1 \urcorner, \ulcorner t_2 \urcorner \rangle, & \ulcorner t_1 = t_2 \urcorner &:= \langle 11, \ulcorner t_1 \urcorner, \ulcorner t_2 \urcorner \rangle, \\
>    \ulcorner \neg\varphi \urcorner &:= \langle 13, \ulcorner \varphi \urcorner \rangle, & \ulcorner \varphi \to \psi \urcorner &:= \langle 15, \ulcorner \varphi \urcorner, \ulcorner \psi \urcorner \rangle, \\
>    \ulcorner \forall v_i \, \varphi \urcorner &:= \langle 17, \ulcorner v_i \urcorner, \ulcorner \varphi \urcorner \rangle. & &
>    \end{aligned}
>    $$
> 3. **Finite Sequences of Formulas** (used to code formal derivations):
>    $$
>    \ulcorner \varphi_0, \varphi_1, \dots, \varphi_{k-1} \urcorner := \langle \ulcorner \varphi_0 \urcorner, \ulcorner \varphi_1 \urcorner, \dots, \ulcorner \varphi_{k-1} \urcorner \rangle.
>    $$
>
> For any expression $e$, the $\mathcal{L}_A$-term $\overline{\ulcorner e \urcorner}$ denotes the numeral of its Gödel number—the **name** of $e$ inside the object language $\mathcal{L}_A$.

Look closely at the clause $\ulcorner \forall v_i \, \varphi \urcorner := \langle 17, \ulcorner v_i \urcorner, \ulcorner \varphi \urcorner \rangle$: we store the *variable's Gödel number* $\ulcorner v_i \urcorner$ rather than the raw index $i$, so that whenever we extract $(x)_1$ from a quantified formula $x$, it is already a valid variable code ready to pass straight into substitution and free-variable predicates!

First, let us verify that no two syntactic objects ever collide under this coding.

> [!theorem] Proposition 14.3.1 (Injectivity and Disjointness of Gödel Numbers)
> The Gödel numbering $\ulcorner \cdot \urcorner$ is **injective** on the set of all $\mathcal{L}_A$-terms, all $\mathcal{L}_A$-formulas, and all finite sequences of $\mathcal{L}_A$-formulas; moreover, the sets of Gödel numbers of terms, formulas, and finite sequences of formulas are **pairwise disjoint**.

**Proof:**
Observe first that every term code $x$ is a nonempty prime-power sequence with $(x)_0 \in \{0, 1, 3, 5, 7\}$, and every formula code $y$ is a nonempty prime-power sequence with $(y)_0 \in \{9, 11, 13, 15, 17\}$. Because these tag sets are disjoint, no term shares a Gödel number with any formula. Furthermore, the smallest possible formula code satisfies
$$
y \ge \langle 9, 4, 4 \rangle = 2^{10} \cdot 3^5 \cdot 5^5 > 17.
$$
Therefore, any *nonempty* sequence of formulas $p = \langle \ulcorner \varphi_0 \urcorner, \dots, \ulcorner \varphi_{k-1} \urcorner \rangle$ has $(p)_0 = \ulcorner \varphi_0 \urcorner > 17$, while the *empty* sequence $\langle \rangle = 1$ is strictly smaller than the smallest term code $\ulcorner 0 \urcorner = 4$. Thus the images of terms, formulas, and formula sequences are pairwise disjoint subsets of $\mathbb{N}$.

For injectivity on **terms**, we induct on the construction height of a term $t$: if $\ulcorner t \urcorner = \ulcorner t' \urcorner$, then by injectivity of $\langle \dots \rangle$, both sequences have the same leading tag $(\ulcorner t \urcorner)_0 = (\ulcorner t' \urcorner)_0$ and the same coordinates. If the tag is $1$, both are $0$; if the tag is $0$, then $i = (\ulcorner t \urcorner)_1 = (\ulcorner t' \urcorner)_1$, so both are $v_i$; if the tag is $3, 5,$ or $7$, the immediate subterms have equal Gödel numbers and are hence equal by the induction hypothesis, forcing $t = t'$.

For injectivity on **formulas**, we induct on the number of connectives and quantifiers in $\varphi$: if $\ulcorner \varphi \urcorner = \ulcorner \varphi' \urcorner$, then $(\ulcorner \varphi \urcorner)_0 = (\ulcorner \varphi' \urcorner)_0$ identifies the outermost constructor uniquely; injectivity of $\langle \dots \rangle$ equates the subterms (resolved by injectivity on terms) or immediate subformulas (resolved by the induction hypothesis), forcing $\varphi = \varphi'$.

Finally, for **finite sequences of formulas**, if $\ulcorner \varphi_0, \dots, \varphi_{k-1} \urcorner = \ulcorner \psi_0, \dots, \psi_{m-1} \urcorner$, then injectivity of $\langle \dots \rangle$ gives $k = m$ and $\ulcorner \varphi_i \urcorner = \ulcorner \psi_i \urcorner$ for all $i < k$, whence $\varphi_i = \psi_i$ for all $i < k$ by injectivity on formulas. $\blacksquare$

## Proving That Syntax Is Primitive Recursive

Now comes the central technical engine of arithmetization: we verify that *every* syntactic notion of first-order logic and our exact Hilbert calculus $\mathcal{H}_1$ from Chapter 2.3 is **primitive recursive**! Because this proof is our direct foundation for both the Diagonal Lemma and the proof predicate in Chapter 15, we will not skip a single quantifier bound or side condition—paying special attention to substitutability and the subtle term bound in Axiom (Q1-logic).

> [!theorem] Theorem 14.3.2 (Syntax Is Primitive Recursive)
> Under the Gödel numbering $\ulcorner \cdot \urcorner$ of $\mathcal{L}_A$, each of the following syntactic functions and relations is **primitive recursive**:
> 1. **Syntactic constructors:** $\mathrm{SuccT}(t) = \langle 3, t \rangle$, $\mathrm{AddT}(t_1, t_2) = \langle 5, t_1, t_2 \rangle$, $\mathrm{MulT}(t_1, t_2) = \langle 7, t_1, t_2 \rangle$, $\mathrm{Lt}(t_1, t_2) = \langle 9, t_1, t_2 \rangle$, $\mathrm{Eq}(t_1, t_2) = \langle 11, t_1, t_2 \rangle$, $\mathrm{Neg}(x) = \langle 13, x \rangle$, $\mathrm{Imp}(x, y) = \langle 15, x, y \rangle$, $\mathrm{All}(v, x) = \langle 17, v, x \rangle$, along with the abbreviated constructors $\mathrm{Or}$, $\mathrm{And}$, $\mathrm{Iff}$, and $\mathrm{Ex}$.
> 2. **Grammatical categories:** $\mathrm{Var}(x)$ ("$x = \ulcorner v_i \urcorner$ for some $i$"), $\mathrm{Term}(x)$ ("$x$ codes an $\mathcal{L}_A$-term"), $\mathrm{Form}(x)$ ("$x$ codes an $\mathcal{L}_A$-formula"), $\mathrm{OccInTerm}(v, t)$ ("variable $v$ occurs in term $t$"), $\mathrm{Free}(v, x)$ ("variable $v$ occurs free in formula $x$"), and $\mathrm{Sent}(x)$ ("$x$ codes a closed $\mathcal{L}_A$-sentence").
> 3. **Substitution and substitutability:** $\mathrm{SubstT}(t, v, s)$ (returning $\ulcorner t[s/v] \urcorner$ on valid inputs, $0$ otherwise), $\mathrm{Subst}(x, v, s)$ (returning $\ulcorner \varphi[s/v] \urcorner$ on valid inputs, $0$ otherwise), and $\mathrm{Sbl}(s, v, x)$ ("term $s$ is substitutable for variable $v$ in formula $x$").
> 4. **Numerals and diagonalization:** $\mathrm{Num}(n) = \ulcorner \overline{n} \urcorner$, the numeral-substitution function $\mathrm{Sub}(x, y) := \mathrm{Subst}(x, \ulcorner v_0 \urcorner, \mathrm{Num}(y))$, and the **diagonal function**
>    $$
>    d(x) := \mathrm{Sub}(x, x),
>    $$
>    which satisfies $d(\ulcorner \varphi(v_0) \urcorner) = \ulcorner \varphi(\overline{\ulcorner \varphi(v_0) \urcorner}) \urcorner$ for every $\mathcal{L}_A$-formula $\varphi(v_0)$.
> 5. **Rules of inference and logical axioms of $\mathcal{H}_1$:** $\mathrm{MP}(x, y, z)$ ("$z$ follows from $x$ and $y$ by Modus Ponens"), $\mathrm{Gen}(x, y)$ ("$y$ follows from $x$ by Generalization"), and $\mathrm{LogAx}(x)$ ("$x$ is the Gödel number of a logical axiom in Chapter 2.3's Hilbert system $\mathcal{H}_1$: schemes (L1)–(L3), (Q1-logic), (Q2-logic), and (E1)–(E4)").

**Proof:**
Recall from Chapter 13 that primitive recursive functions and relations are closed under composition, definition by cases, Boolean operations, bounded quantification, and **Course-of-Values Recursion** (defining $f(x, \vec{y})$ from values $f(u, \vec{y})$ at strictly smaller arguments $u < x$). We verify all five groups in turn.

**(1) Constructors:** Each primitive constructor is an explicit fixed-arity prime-power sequence $\langle c, \dots \rangle$, hence primitive recursive. The derived constructors are explicit compositions:
$$
\begin{aligned}
\mathrm{Or}(x, y) &:= \mathrm{Imp}(\mathrm{Neg}(x), y), & \mathrm{And}(x, y) &:= \mathrm{Neg}(\mathrm{Imp}(x, \mathrm{Neg}(y))), \\
\mathrm{Iff}(x, y) &:= \mathrm{And}(\mathrm{Imp}(x, y), \mathrm{Imp}(y, x)), & \mathrm{Ex}(v, x) &:= \mathrm{Neg}(\mathrm{All}(v, \mathrm{Neg}(x))).
\end{aligned}
$$

**(2) Grammatical Categories:**
- **Variables:** $\mathrm{Var}(x) \iff \mathrm{Seq}(x) \land \mathrm{lh}(x) = 2 \land (x)_0 = 0$. Clearly primitive recursive.
- **Terms:** By the strict subcode bound, whenever $\mathrm{Seq}(x)$ holds and $j < \mathrm{lh}(x)$, we have $(x)_j < x$. Thus we define $\mathrm{Term}(x)$ by Course-of-Values Recursion on $x$:
  $$
  \begin{aligned}
  \mathrm{Term}(x) \iff \mathrm{Seq}(x) \land \Bigl(
    &\bigl(\mathrm{lh}(x) = 1 \land (x)_0 = 1\bigr) \lor \mathrm{Var}(x) \\
    &\lor \bigl(\mathrm{lh}(x) = 2 \land (x)_0 = 3 \land \mathrm{Term}((x)_1)\bigr) \\
    &\lor \bigl(\mathrm{lh}(x) = 3 \land ((x)_0 = 5 \lor (x)_0 = 7) \land \mathrm{Term}((x)_1) \land \mathrm{Term}((x)_2)\bigr)
  \Bigr).
  \end{aligned}
  $$
- **Formulas:** Similarly, by Course-of-Values Recursion on $x$:
  $$
  \begin{aligned}
  \mathrm{Form}(x) \iff \mathrm{Seq}(x) \land \Bigl(
    &\bigl(\mathrm{lh}(x) = 3 \land ((x)_0 = 9 \lor (x)_0 = 11) \land \mathrm{Term}((x)_1) \land \mathrm{Term}((x)_2)\bigr) \\
    &\lor \bigl(\mathrm{lh}(x) = 2 \land (x)_0 = 13 \land \mathrm{Form}((x)_1)\bigr) \\
    &\lor \bigl(\mathrm{lh}(x) = 3 \land (x)_0 = 15 \land \mathrm{Form}((x)_1) \land \mathrm{Form}((x)_2)\bigr) \\
    &\lor \bigl(\mathrm{lh}(x) = 3 \land (x)_0 = 17 \land \mathrm{Var}((x)_1) \land \mathrm{Form}((x)_2)\bigr)
  \Bigr).
  \end{aligned}
  $$
- **Variable occurrence in terms:** By Course-of-Values Recursion on $t$ (with parameter $v$), $\mathrm{OccInTerm}(v, t)$ holds iff $\mathrm{Var}(v) \land \mathrm{Term}(t)$ and
  $$
  \begin{aligned}
  t = v &\lor \bigl((t)_0 = 3 \land \mathrm{OccInTerm}(v, (t)_1)\bigr) \\
  &\lor \bigl(((t)_0 = 5 \lor (t)_0 = 7) \land (\mathrm{OccInTerm}(v, (t)_1) \lor \mathrm{OccInTerm}(v, (t)_2))\bigr).
  \end{aligned}
  $$
- **Free occurrence in formulas:** By Course-of-Values Recursion on $x$ (with parameter $v$), $\mathrm{Free}(v, x)$ holds iff $\mathrm{Var}(v) \land \mathrm{Form}(x)$ and
  $$
  \begin{aligned}
  &\bigl(((x)_0 = 9 \lor (x)_0 = 11) \land (\mathrm{OccInTerm}(v, (x)_1) \lor \mathrm{OccInTerm}(v, (x)_2))\bigr) \\
  &\lor \bigl((x)_0 = 13 \land \mathrm{Free}(v, (x)_1)\bigr) \\
  &\lor \bigl((x)_0 = 15 \land (\mathrm{Free}(v, (x)_1) \lor \mathrm{Free}(v, (x)_2))\bigr) \\
  &\lor \bigl((x)_0 = 17 \land v \neq (x)_1 \land \mathrm{Free}(v, (x)_2)\bigr).
  \end{aligned}
  $$
- **Sentences:** Observe by a quick induction using the strict subcode bound that whenever $\mathrm{OccInTerm}(v, t)$ holds, $v \le t$, and whenever $\mathrm{Free}(v, x)$ holds, $v < x$ (even in an atomic formula $x = \langle 9, t_1, t_2 \rangle$, $v \le t_j < x$). Therefore,
  $$
  \mathrm{Sent}(x) \iff \mathrm{Form}(x) \land \forall v < x \, \neg\mathrm{Free}(v, x),
  $$
  which is primitive recursive by bounded universal quantification!

**(3) Substitution and Substitutability:**
- **Term substitution $\mathrm{SubstT}(t, v, s)$:** Defined by Course-of-Values Recursion on $t$ (with parameters $v, s$). If $\neg\mathrm{Term}(t) \lor \neg\mathrm{Var}(v) \lor \neg\mathrm{Term}(s)$, output $0$. Otherwise:
  $$
  \mathrm{SubstT}(t, v, s) :=
  \begin{cases}
  s & \text{if } t = v, \\
  t & \text{if } (t)_0 = 1 \text{ or } (\mathrm{Var}(t) \land t \neq v), \\
  \langle 3, \mathrm{SubstT}((t)_1, v, s) \rangle & \text{if } (t)_0 = 3, \\
  \langle (t)_0, \mathrm{SubstT}((t)_1, v, s), \mathrm{SubstT}((t)_2, v, s) \rangle & \text{if } (t)_0 \in \{5, 7\}.
  \end{cases}
  $$
- **Formula substitution $\mathrm{Subst}(x, v, s)$:** Defined by Course-of-Values Recursion on $x$ (with parameters $v, s$). If $\neg\mathrm{Form}(x) \lor \neg\mathrm{Var}(v) \lor \neg\mathrm{Term}(s)$, output $0$. Otherwise:
  $$
  \mathrm{Subst}(x, v, s) :=
  \begin{cases}
  \langle (x)_0, \mathrm{SubstT}((x)_1, v, s), \mathrm{SubstT}((x)_2, v, s) \rangle & \text{if } (x)_0 \in \{9, 11\}, \\
  \langle 13, \mathrm{Subst}((x)_1, v, s) \rangle & \text{if } (x)_0 = 13, \\
  \langle 15, \mathrm{Subst}((x)_1, v, s), \mathrm{Subst}((x)_2, v, s) \rangle & \text{if } (x)_0 = 15, \\
  x & \text{if } (x)_0 = 17 \land (x)_1 = v, \\
  \langle 17, (x)_1, \mathrm{Subst}((x)_2, v, s) \rangle & \text{if } (x)_0 = 17 \land (x)_1 \neq v.
  \end{cases}
  $$
- **Substitutability $\mathrm{Sbl}(s, v, x)$:** Recall from Chapter 2 that a term $s$ is substitutable for $v$ in $\varphi$ iff no free occurrence of $v$ in $\varphi$ lies within the scope of a quantifier $\forall u$ where $u$ occurs in $s$. We express this directly by Course-of-Values Recursion on $x$: $\mathrm{Sbl}(s, v, x)$ requires $\mathrm{Term}(s) \land \mathrm{Var}(v) \land \mathrm{Form}(x)$ and holds iff
  $$
  \begin{aligned}
  &\bigl((x)_0 = 9 \lor (x)_0 = 11\bigr) \\
  &\lor \bigl((x)_0 = 13 \land \mathrm{Sbl}(s, v, (x)_1)\bigr) \\
  &\lor \bigl((x)_0 = 15 \land \mathrm{Sbl}(s, v, (x)_1) \land \mathrm{Sbl}(s, v, (x)_2)\bigr) \\
  &\lor \Bigl((x)_0 = 17 \land \bigl(\neg\mathrm{Free}(v, x) \lor (\neg\mathrm{OccInTerm}((x)_1, s) \land \mathrm{Sbl}(s, v, (x)_2))\bigr)\Bigr).
  \end{aligned}
  $$
  Notice how exact that final clause is: if $v$ is not free in $\forall u \, \psi$ (either because $v = u$ or because $v$ is not free in $\psi$), substitution leaves $\forall u \, \psi$ untouched, so no capture occurs; if $v$ *is* free in $\forall u \, \psi$, then $u$ must not occur in $s$ and $s$ must be substitutable for $v$ inside $\psi$.

**(4) Numerals, Numeral Substitution, and the Diagonal Function:**
- $\mathrm{Num}(n)$ is defined by ordinary primitive recursion:
  $$
  \mathrm{Num}(0) := \langle 1 \rangle = 4, \qquad \mathrm{Num}(n + 1) := \mathrm{SuccT}(\mathrm{Num}(n)) = \langle 3, \mathrm{Num}(n) \rangle.
  $$
  By induction on $n$, $\mathrm{Num}(n) = \ulcorner \overline{n} \urcorner$ for every $n \in \mathbb{N}$.
- Since $\ulcorner v_0 \urcorner = \langle 0, 0 \rangle = 6$ is a constant, the functions
  $$
  \mathrm{Sub}(x, y) := \mathrm{Subst}\bigl(x, 6, \mathrm{Num}(y)\bigr) \qquad \text{and} \qquad d(x) := \mathrm{Sub}(x, x)
  $$
  are compositions of primitive recursive functions, hence primitive recursive. Whenever $x = \ulcorner \varphi(v_0) \urcorner$, because the numeral $\overline{x}$ is a closed term (contains no variables), it is automatically substitutable for $v_0$ in $\varphi$, and $d(x) = \ulcorner \varphi(\overline{x}) \urcorner = \ulcorner \varphi(\overline{\ulcorner \varphi(v_0) \urcorner}) \urcorner$.

**(5) Rules of Inference and Logical Axioms of $\mathcal{H}_1$:**
- **Modus Ponens:** $\mathrm{MP}(x, y, z) \iff \mathrm{Form}(x) \land \mathrm{Form}(z) \land y = \mathrm{Imp}(x, z)$ (which automatically forces $\mathrm{Form}(y)$).
- **Generalization:** $\mathrm{Gen}(x, y) \iff \mathrm{Form}(x) \land \exists v < y \, \bigl(\mathrm{Var}(v) \land y = \mathrm{All}(v, x)\bigr)$, since if $y = \langle 17, v, x \rangle$ then $v < y$ by the strict subcode bound.
- **Logical Axioms $\mathrm{LogAx}(x)$:** We check each axiom scheme of Chapter 2.3's Hilbert calculus $\mathcal{H}_1$ separately, verifying every single quantifier bound!
  - **(L1)** $\varphi \to (\psi \to \varphi)$:
    $$
    \mathrm{AxL1}(x) \iff \exists \varphi < x \, \exists \psi < x \, \Bigl(\mathrm{Form}(\varphi) \land \mathrm{Form}(\psi) \land x = \mathrm{Imp}\bigl(\varphi, \mathrm{Imp}(\psi, \varphi)\bigr)\Bigr).
    $$
    Here $\varphi < x$ and $\psi < \mathrm{Imp}(\psi, \varphi) < x$ by the strict subcode bound.
  - **(L2)** $(\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$:
    $$
    \begin{aligned}
    \mathrm{AxL2}(x) \iff \exists \varphi < x \, \exists \psi < x \, \exists \chi < x \, \Bigl(
      &\mathrm{Form}(\varphi) \land \mathrm{Form}(\psi) \land \mathrm{Form}(\chi) \\
      &\land x = \mathrm{Imp}\bigl(\mathrm{Imp}(\varphi, \mathrm{Imp}(\psi, \chi)), \, \mathrm{Imp}(\mathrm{Imp}(\varphi, \psi), \mathrm{Imp}(\varphi, \chi))\bigr)
    \Bigr).
    \end{aligned}
    $$
  - **(L3)** $(\neg\varphi \to \neg\psi) \to (\psi \to \varphi)$:
    $$
    \mathrm{AxL3}(x) \iff \exists \varphi < x \, \exists \psi < x \, \Bigl(\mathrm{Form}(\varphi) \land \mathrm{Form}(\psi) \land x = \mathrm{Imp}\bigl(\mathrm{Imp}(\mathrm{Neg}(\varphi), \mathrm{Neg}(\psi)), \, \mathrm{Imp}(\psi, \varphi)\bigr)\Bigr).
    $$
  - **(Q1-logic)** $(\forall v \, \varphi) \to \varphi[t/v]$ ($t$ substitutable for $v$ in $\varphi$):
    $$
    \begin{aligned}
    \mathrm{AxQ1}(x) \iff \exists v < x \, \exists \varphi < x \, \exists t < x \, \Bigl(
      &\mathrm{Var}(v) \land \mathrm{Form}(\varphi) \land \mathrm{Term}(t) \land \mathrm{Sbl}(t, v, \varphi) \\
      &\land x = \mathrm{Imp}\bigl(\mathrm{All}(v, \varphi), \, \mathrm{Subst}(\varphi, v, t)\bigr)
    \Bigr).
    \end{aligned}
    $$
    **Careful verification of the bound $t < x$!** Clearly $v < \mathrm{All}(v, \varphi) < x$ and $\varphi < \mathrm{All}(v, \varphi) < x$. Why is the bounded search $\exists t < x$ guaranteed to succeed for *every* instance $x = \ulcorner (\forall v \, \varphi) \to \varphi[t/v] \urcorner$? There are two cases:
    - *Case A: $\mathrm{Free}(v, \varphi)$ holds.* By a straightforward induction on term and formula structure using the strict subcode bound, if $\mathrm{OccInTerm}(v, s)$ then $\mathrm{SubstT}(s, v, t) \ge t$ (equal when $s = v$, strictly greater when $s$ is compound), and hence if $\mathrm{Free}(v, \varphi)$ then $t < \mathrm{Subst}(\varphi, v, t)$ (since every formula contains at least one enclosing relation/connective tag around its terms). Thus $t < \mathrm{Subst}(\varphi, v, t) < x$ holds for the actual witness $t$!
    - *Case B: $\neg\mathrm{Free}(v, \varphi)$ holds.* Here the original term $t$ might indeed be larger than $x$! However, because $v$ is not free in $\varphi$, we have $\mathrm{Subst}(\varphi, v, t) = \varphi = \mathrm{Subst}(\varphi, v, \ulcorner 0 \urcorner)$ and $\mathrm{Sbl}(\ulcorner 0 \urcorner, v, \varphi)$ holds trivially. Since $\ulcorner 0 \urcorner = 4 < x$ (every formula code exceeds $17$), the witness $t' := \ulcorner 0 \urcorner < x$ certifies $\mathrm{AxQ1}(x)$!

    In both cases, the bounded quantifier $\exists t < x$ is 100% exact!
  - **(Q2-logic)** $(\forall v \, (\varphi \to \psi)) \to (\varphi \to \forall v \, \psi)$ ($v \notin \mathrm{FV}(\varphi)$):
    $$
    \begin{aligned}
    \mathrm{AxQ2}(x) \iff \exists v < x \, \exists \varphi < x \, \exists \psi < x \, \Bigl(
      &\mathrm{Var}(v) \land \mathrm{Form}(\varphi) \land \mathrm{Form}(\psi) \land \neg\mathrm{Free}(v, \varphi) \\
      &\land x = \mathrm{Imp}\bigl(\mathrm{All}(v, \mathrm{Imp}(\varphi, \psi)), \, \mathrm{Imp}(\varphi, \mathrm{All}(v, \psi))\bigr)
    \Bigr).
    \end{aligned}
    $$
  - **(E1)–(E4)** Equality axioms for $\mathcal{L}_A = \{0, S, +, \cdot, <\}$:
    - **(E1)** $u = u$: $\exists u < x \, \bigl(\mathrm{Var}(u) \land x = \mathrm{Eq}(u, u)\bigr)$.
    - **(E2)** $u = v \to v = u$: $\exists u < x \, \exists v < x \, \bigl(\mathrm{Var}(u) \land \mathrm{Var}(v) \land x = \mathrm{Imp}(\mathrm{Eq}(u, v), \mathrm{Eq}(v, u))\bigr)$.
    - **(E3)** $(u = v \land v = w) \to u = w$:
      $$
      \exists u, v, w < x \, \Bigl(\mathrm{Var}(u) \land \mathrm{Var}(v) \land \mathrm{Var}(w) \land x = \mathrm{Imp}\bigl(\mathrm{And}(\mathrm{Eq}(u, v), \mathrm{Eq}(v, w)), \, \mathrm{Eq}(u, w)\bigr)\Bigr).
      $$
    - **(E4)** Congruence schemas for $S$, $+$, $\cdot$, and $<$:
      $$
      \begin{aligned}
      \mathrm{AxE4}_S(x) &\iff \exists u, v < x \, \Bigl(\mathrm{Var}(u) \land \mathrm{Var}(v) \land x = \mathrm{Imp}\bigl(\mathrm{Eq}(u, v), \, \mathrm{Eq}(\mathrm{SuccT}(u), \mathrm{SuccT}(v))\bigr)\Bigr), \\
      \mathrm{AxE4}_+(x) &\iff \exists u_1, u_2, v_1, v_2 < x \, \Bigl(\bigwedge_{j=1}^2 (\mathrm{Var}(u_j) \land \mathrm{Var}(v_j)) \\
        &\qquad\qquad\qquad \land x = \mathrm{Imp}\bigl(\mathrm{And}(\mathrm{Eq}(u_1, v_1), \mathrm{Eq}(u_2, v_2)), \, \mathrm{Eq}(\mathrm{AddT}(u_1, u_2), \mathrm{AddT}(v_1, v_2))\bigr)\Bigr), \\
      \mathrm{AxE4}_\cdot(x) &\iff \text{identical to } \mathrm{AxE4}_+(x) \text{ with } \mathrm{MulT} \text{ replacing } \mathrm{AddT}, \\
      \mathrm{AxE4}_<(x) &\iff \exists u_1, u_2, v_1, v_2 < x \, \Bigl(\bigwedge_{j=1}^2 (\mathrm{Var}(u_j) \land \mathrm{Var}(v_j)) \\
        &\qquad\qquad\qquad \land x = \mathrm{Imp}\bigl(\mathrm{And}(\mathrm{Eq}(u_1, v_1), \mathrm{Eq}(u_2, v_2)), \, \mathrm{Imp}(\mathrm{Lt}(u_1, u_2), \mathrm{Lt}(v_1, v_2))\bigr)\Bigr).
      \end{aligned}
      $$
      (Notice that if (E1)–(E4) are formulated with arbitrary terms rather than variables, replacing $\mathrm{Var}$ by $\mathrm{Term}$ still obeys the exact same strict subcode bound $< x$ and remains equally primitive recursive!)

  Taking the finite disjunction of $\mathrm{AxL1}$, $\mathrm{AxL2}$, $\mathrm{AxL3}$, $\mathrm{AxQ1}$, $\mathrm{AxQ2}$, and the equality axiom clauses shows that $\mathrm{LogAx}(x)$ is **primitive recursive**. $\blacksquare$

Combining **Theorem 14.3.2** with the **Representability Theorem (Theorem 14.2.4)** immediately delivers the syntactic representability export that will power the **Diagonal Lemma** in Chapter 15!

> [!theorem] Corollary 14.3.3 (Representability of Syntax and the Diagonal Function in $\mathsf{Q}$)
> Every syntactic function and relation in Theorem 14.3.2 is representable in $\mathsf{Q}$ (and in every extension $T \supseteq \mathsf{Q}$) by a $\Sigma_1$ formula. In particular:
> 1. There exists a $\Sigma_1$ formula $\mathrm{SubF}(x, y, z)$ representing $\mathrm{Sub}(x, y)$ in $\mathsf{Q}$.
> 2. There exists a $\Sigma_1$ formula $D(x, z)$ (also denoted $\mathrm{Diag}(x, z)$) representing the **diagonal function** $d(x)$ in $\mathsf{Q}$: for every $\mathcal{L}_A$-formula $\varphi(v_0)$ with Gödel number $e = \ulcorner \varphi(v_0) \urcorner$,
>    $$
>    \mathsf{Q} \vdash \forall z \, \Bigl(D(\overline{e}, z) \leftrightarrow z = \overline{\ulcorner \varphi(\overline{e}) \urcorner}\Bigr).
>    $$

**Proof:**
By Theorem 14.3.2(4), both $\mathrm{Sub}$ and $d$ are primitive recursive (hence total recursive). Applying Theorem 14.2.4(1) directly yields the $\Sigma_1$ representing formulas $\mathrm{SubF}(x, y, z)$ and $D(x, z)$, and for $e = \ulcorner \varphi(v_0) \urcorner$ we have $d(e) = \ulcorner \varphi(\overline{e}) \urcorner$. $\blacksquare$

## Worked Examples

To make Gödel numbering feel completely concrete—rather than an abstract black box—let us compute several exact Gödel numbers by hand and trace our primitive recursive syntax checker over an actual Hilbert derivation!

> [!example] Example: Computing $\ulcorner 0 = 0 \urcorner$, $\ulcorner \overline{2} \urcorner$, and Tracing $d(\ulcorner v_0 = 0 \urcorner)$
> Using the Gödel numbering of Section 14.3:
> 1. Compute the exact natural numbers $\ulcorner 0 = 0 \urcorner$, $\ulcorner \overline{1} \urcorner$, and $\ulcorner \overline{2} \urcorner$.
> 2. Compute $e := \ulcorner v_0 = 0 \urcorner$, and determine what sentence is coded by $d(e)$.

**Solution:**
1. First recall the base term code $\ulcorner 0 \urcorner = \langle 1 \rangle = 2^{1+1} = 4$.
   - For $0 = 0$, the equality tag is $11$, so
     $$
     \ulcorner 0 = 0 \urcorner = \langle 11, \ulcorner 0 \urcorner, \ulcorner 0 \urcorner \rangle = \langle 11, 4, 4 \rangle = 2^{12} \cdot 3^5 \cdot 5^5.
     $$
     Computing explicitly: $2^{12} \cdot 5^5 = 2^7 \cdot 10^5 = 12{,}800{,}000$, and multiplying by $3^5 = 243$ gives
     $$
     \ulcorner 0 = 0 \urcorner = 12{,}800{,}000 \times 243 = 3{,}110{,}400{,}000.
     $$
   - For $\overline{1} \equiv S(0)$, the successor tag is $3$, so
     $$
     \ulcorner \overline{1} \urcorner = \mathrm{Num}(1) = \langle 3, 4 \rangle = 2^4 \cdot 3^5 = 16 \cdot 243 = 3888.
     $$
   - For $\overline{2} \equiv S(S(0))$, we apply $\mathrm{SuccT}$ once more:
     $$
     \ulcorner \overline{2} \urcorner = \mathrm{Num}(2) = \langle 3, 3888 \rangle = 2^4 \cdot 3^{3889} = 16 \cdot 3^{3889},
     $$
     a perfectly concrete natural number with $1{,}857$ decimal digits! (This illustrates a vital lesson: Gödel numbers grow astronomically fast, which never troubles our theory at all—existence and primitive recursiveness depend only on finiteness, not on writing numbers down in base $10$.)

2. For the formula $v_0 = 0$, we first compute $\ulcorner v_0 \urcorner = \langle 0, 0 \rangle = 2^1 \cdot 3^1 = 6$. Then
   $$
   e = \ulcorner v_0 = 0 \urcorner = \langle 11, 6, 4 \rangle = 2^{12} \cdot 3^7 \cdot 5^5 = 12{,}800{,}000 \times 2187 = 27{,}993{,}600{,}000.
   $$
   Now apply the diagonal function $d$:
   $$
   d(e) = \mathrm{Sub}(e, e) = \mathrm{Subst}\bigl(\ulcorner v_0 = 0 \urcorner, \, \ulcorner v_0 \urcorner, \, \mathrm{Num}(e)\bigr) = \ulcorner \overline{e} = 0 \urcorner = \langle 11, \mathrm{Num}(e), 4 \rangle.
   $$
   Pause and read what $d(e)$ codes! It is the Gödel number of the closed $\mathcal{L}_A$-sentence
   $$
   \overline{27{,}993{,}600{,}000} = 0,
   $$
   which takes the open formula $\varphi(v_0) \equiv (v_0 = 0)$ and plugs the *numeral of its own Gödel number* into its free variable slot! That single mechanical operation—feeding a formula its own name—is the exact seed of self-reference in Chapter 15. $\blacksquare$

> [!figure] Figure Placeholder: Figure 14.3 - From a Formation Tree to Its Gödel Number
> *Two equality trees show how changing the left term from $0$ to $v_0$ changes the tuple $\langle 11,4,4\rangle$ to $\langle 11,6,4\rangle$ and the exponent of $3$ from $5$ to $7$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch14 - Coding, Representability, and Arithmetization of Syntax/fig_14_3_equality_trees/fig_14_3_equality_trees.webp`

> [!example] Example: Arithmetizing a 5-Line Hilbert Derivation of $(0 = 0) \to (0 = 0)$
> Let $\alpha :\equiv (0 = 0)$ and $a := \ulcorner \alpha \urcorner = 3{,}110{,}400{,}000$. Write down a 5-line formal derivation of $\alpha \to \alpha$ in the Hilbert system $\mathcal{H}_1$, encode it as a sequence number $p = \langle c_0, c_1, c_2, c_3, c_4 \rangle$, and verify explicitly that each line satisfies the primitive recursive checks $\mathrm{LogAx}$ or $\mathrm{MP}$ from Theorem 14.3.2.

**Solution:**
Recall from Chapter 1 that $\alpha \to \alpha$ is derivable purely from the propositional axiom schemes (L1) and (L2) and Modus Ponens in five lines:
1. $\varphi_0 :\equiv \alpha \to ((\alpha \to \alpha) \to \alpha)$ — instance of (L1)
2. $\varphi_1 :\equiv (\alpha \to ((\alpha \to \alpha) \to \alpha)) \to ((\alpha \to (\alpha \to \alpha)) \to (\alpha \to \alpha))$ — instance of (L2)
3. $\varphi_2 :\equiv (\alpha \to (\alpha \to \alpha)) \to (\alpha \to \alpha)$ — Modus Ponens from lines 1 and 2
4. $\varphi_3 :\equiv \alpha \to (\alpha \to \alpha)$ — instance of (L1)
5. $\varphi_4 :\equiv \alpha \to \alpha$ — Modus Ponens from lines 4 and 3

Now translate every line into its Gödel number using $a = \ulcorner 0 = 0 \urcorner$ and $\mathrm{Imp}(x, y) = \langle 15, x, y \rangle$, and watch the primitive recursive checkers verify each line:
- **Line 0:** $c_0 := \mathrm{Imp}\bigl(a, \mathrm{Imp}(\mathrm{Imp}(a, a), a)\bigr)$. Notice $\mathrm{Form}(a)$ and $\mathrm{Form}(\mathrm{Imp}(a, a))$ hold, and both $a < c_0$ and $\mathrm{Imp}(a, a) < c_0$. Thus $\mathrm{AxL1}(c_0)$ holds (witnessed by $\varphi = a$, $\psi = \mathrm{Imp}(a, a)$), so $\mathrm{LogAx}(c_0)$ is true!
- **Line 1:** $c_1 := \mathrm{Imp}\bigl(c_0, \mathrm{Imp}(\mathrm{Imp}(a, \mathrm{Imp}(a, a)), \mathrm{Imp}(a, a))\bigr)$. Choosing $\varphi = a$, $\psi = \mathrm{Imp}(a, a)$, and $\chi = a$ (all strictly less than $c_1$) verifies $\mathrm{AxL2}(c_1)$, so $\mathrm{LogAx}(c_1)$ is true!
- **Line 2:** $c_2 := \mathrm{Imp}\bigl(\mathrm{Imp}(a, \mathrm{Imp}(a, a)), \mathrm{Imp}(a, a)\bigr)$. Comparing against earlier lines $i = 0 < 2$ and $j = 1 < 2$, we see directly that $c_1 = \mathrm{Imp}(c_0, c_2)$ with $\mathrm{Form}(c_0)$ and $\mathrm{Form}(c_2)$, so $\mathrm{MP}(c_0, c_1, c_2)$ holds!
- **Line 3:** $c_3 := \mathrm{Imp}\bigl(a, \mathrm{Imp}(a, a)\bigr)$. Choosing $\varphi = a$ and $\psi = a$ (both $< c_3$) verifies $\mathrm{AxL1}(c_3)$, so $\mathrm{LogAx}(c_3)$ is true!
- **Line 4:** $c_4 := \mathrm{Imp}(a, a)$. Comparing against earlier lines $i = 3 < 4$ and $j = 2 < 4$ (notice the order $j < i$ is completely allowed!), we check directly that $c_2 = \mathrm{Imp}(c_3, c_4)$, so $\mathrm{MP}(c_3, c_2, c_4)$ holds!

Packaging the five codes into $p := \langle c_0, c_1, c_2, c_3, c_4 \rangle$ produces a single natural number $p$ whose coordinate checks verify mechanically that $(p)_4 = \ulcorner (0 = 0) \to (0 = 0) \urcorner$ is a theorem of $\mathcal{H}_1$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 14.4 - Checking a Five-Line Hilbert Proof
> *An animation checks the entries of $p = \langle c_0,c_1,c_2,c_3,c_4\rangle$ in order. Arrows trace how Modus Ponens uses $c_0$ and $c_1$ to obtain $c_2$, then $c_3$ and $c_2$ to obtain the code of $\alpha \to \alpha$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch14 - Coding, Representability, and Arithmetization of Syntax/fig_14_4_hilbert_check/fig_14_4_hilbert_check.webm`

## 14.3 Exercises

### Problem 14.3.1: String-Based Gödel Numbering and Unique Readability

> [!abstract] Problem Statement
> Consider an alternative **string-based Gödel numbering** $\ulcorner e \urcorner_{\mathrm{str}}$ that assigns distinct symbol numbers to the characters `(`, `)`, `0`, `S`, `+`, `\cdot`, `<`, `=`, `\neg`, `\to`, `\forall`, and $v_i$ ($i \in \mathbb{N}$) and encodes any fully parenthesized expression $s_0 s_1 \dots s_{m-1}$ as the flat sequence $\langle \mathrm{sn}(s_0), \dots, \mathrm{sn}(s_{m-1}) \rangle$. State precisely how to prove that the set of valid string-coded formulas $\mathrm{Form}_{\mathrm{str}} := \{\ulcorner \varphi \urcorner_{\mathrm{str}} \mid \varphi \text{ is an } \mathcal{L}_A\text{-formula}\}$ is **primitive recursive** (using the formation-sequence / unique-readability characterization of formulas from Chapter 2).

### Problem 14.3.2: Universal Closure and $\Delta_0$-Formulas Are Primitive Recursive

> [!abstract] Problem Statement
> Using the formation-tree Gödel numbering $\ulcorner \cdot \urcorner$ of Section 14.3, prove that:
> 1. The **universal closure** function $\mathrm{Cl}: \mathbb{N} \to \mathbb{N}$—which, given $x = \ulcorner \varphi \urcorner$, returns the Gödel number of $\forall v_{i_1} \dots \forall v_{i_r} \, \varphi$ where $v_{i_1}, \dots, v_{i_r}$ ($i_1 < \dots < i_r$) are the distinct free variables of $\varphi$ (and returns $0$ if $\neg\mathrm{Form}(x)$)—is primitive recursive.
> 2. The predicate $\mathrm{Delta0}(x)$, holding iff $x$ is the Gödel number of the primitive expansion of a $\Delta_0$ formula of $\mathcal{L}_A$, is primitive recursive.

### Problem 14.3.3: Propositional Tautologies Form a Primitive Recursive Set

> [!abstract] Problem Statement
> Call an $\mathcal{L}_A$-formula $\varphi$ a **tautology instance** if it is obtained from a propositional tautology in the connectives $\{\neg, \to\}$ (Chapter 1) by uniformly substituting $\mathcal{L}_A$-formulas for the propositional variables. Prove rigorously that the set
> $$
> \mathrm{Taut} := \{\ulcorner \varphi \urcorner \mid \varphi \text{ is a tautology instance of } \mathcal{L}_A\}
> $$
> is **primitive recursive**.

### Problem 14.3.4: Primitive Recursive Inter-Translatability of Gödel Numberings

> [!abstract] Problem Statement
> Prove that the formation-tree Gödel numbering $\ulcorner \cdot \urcorner$ of Section 14.3 and the string-based Gödel numbering $\ulcorner \cdot \urcorner_{\mathrm{str}}$ of Problem 14.3.1 are **primitively recursively inter-translatable**: there exist primitive recursive functions $F, G: \mathbb{N} \to \mathbb{N}$ such that $F(\ulcorner e \urcorner) = \ulcorner e \urcorner_{\mathrm{str}}$ and $G(\ulcorner e \urcorner_{\mathrm{str}}) = \ulcorner e \urcorner$ for every $\mathcal{L}_A$-term or $\mathcal{L}_A$-formula $e$.

### Problem 14.3.5: Recursive Enumerability of First-Order Validities and $\mathrm{Thm}(\mathsf{Q})$

> [!abstract] Problem Statement
> Using Theorem 14.3.2, Gödel's Completeness Theorem (Chapter 2), and the Projection Characterization of recursively enumerable sets (Chapter 13), prove directly (without citing Section 14.4) that:
> 1. The set of Gödel numbers of all logically valid $\mathcal{L}_A$-sentences, $\{\ulcorner \sigma \urcorner \mid \models \sigma\}$, is recursively enumerable.
> 2. The set of Gödel numbers of all theorems of Robinson Arithmetic, $\{\ulcorner \varphi \urcorner \mid \mathsf{Q} \vdash \varphi\}$, is recursively enumerable.

### Problem 14.3.6: Finite-Premise Derivability Is Primitive Recursive

> [!abstract] Problem Statement
> 1. Define the ternary relation $\mathrm{Der}(g, p, x)$ to hold iff $g = \langle \ulcorner \sigma_0 \urcorner, \dots, \ulcorner \sigma_{r-1} \urcorner \rangle$ codes a finite sequence of $\mathcal{L}_A$-sentences and $p$ codes a valid $\mathcal{H}_1$-derivation of the formula coded by $x$ from the premise set $\{\sigma_0, \dots, \sigma_{r-1}\}$. Prove that $\mathrm{Der}(g, p, x)$ is **primitive recursive**.
> 2. Explain precisely what changes if the premises in $g$ are allowed to be arbitrary formulas with *free variables*, and show how to modify your definition (tracking which lines depend on which premises, as in Chapter 2.3's Generalization restriction) so that the resulting relation remains primitive recursive.

---

# 14.4 Effectively Axiomatized Theories and the Proof Predicate

## Effectively Axiomatized Theories

We now assemble the final span of our bridge. In Section 14.3, we arithmetized *pure logic*—terms, formulas, substitutions, the logical axioms of $\mathcal{H}_1$, and the rules of inference $\mathrm{MP}$ and $\mathrm{Gen}$. What makes a mathematical theory $T$ (such as $\mathsf{Q}$, $\mathsf{PA}$, or $\mathsf{ZFC}$) a genuine **formal axiomatic system** rather than an arbitrary uncheckable set of sentences (such as true arithmetic $\mathrm{Th}(\mathfrak{N})$)?

Think back to Hilbert's program and our discussion of algorithms in Chapter 13: a formal proof is supposed to be *mechanically verifiable*! Given a candidate proof on a sheet of paper, a referee (or Turing machine) must be able to scan every line and decide in finitely many steps whether each line is a logical axiom, a non-logical axiom of $T$, or the result of an inference rule applied to earlier lines. That mechanical checkability hinges on one exact condition: we must be able to **decide algorithmically whether a given sentence is an axiom of $T$**. By the **Church–Turing Thesis** (Chapter 13), algorithmic decidability is captured mathematically by recursiveness!

> [!abstract] Definition: Effectively Axiomatized Theory
> Let $T$ be a set of closed $\mathcal{L}_A$-sentences (identifying a theory with its set of non-logical axioms). Define its set of axiom Gödel numbers by
> $$
> \mathrm{Ax}_T := \{\ulcorner \sigma \urcorner \mid \sigma \in T\} \subseteq \mathbb{N}.
> $$
> We say that $T$ is **effectively axiomatized** (or **recursively axiomatized**) if $\mathrm{Ax}_T$ is a **recursive** set. We say that a theory $T'$ (possibly presented by its deductive closure) is **effectively axiomatizable** if there exists an effectively axiomatized set of sentences $T$ with the same theorems as $T'$.

Note why we take axioms of $T$ to be closed **sentences** ($\mathrm{Sent}(x)$): as we saw in Chapter 2, replacing any open axiom by its universal closure yields a logically equivalent theory while eliminating any risk of free-variable clashes in Generalization.

Our two flagship theories of arithmetic are not merely effectively axiomatized—their axiom sets are **primitive recursive**!

> [!theorem] Proposition 14.4.1 ($\mathsf{Q}$ and $\mathsf{PA}$ Are Effectively Axiomatized)
> Both $\mathrm{Ax}_{\mathsf{Q}}$ and $\mathrm{Ax}_{\mathsf{PA}}$ are **primitive recursive** sets; in particular, both $\mathsf{Q}$ and $\mathsf{PA}$ are effectively axiomatized.

**Proof:**
For **Robinson Arithmetic $\mathsf{Q}$**, the axiom set $\mathrm{Ax}_{\mathsf{Q}} = \{\ulcorner \mathrm{Q1} \urcorner, \ulcorner \mathrm{Q2} \urcorner, \dots, \ulcorner \mathrm{Q10} \urcorner\}$ is a finite set of $10$ fixed natural numbers. Since every finite subset of $\mathbb{N}$ is primitive recursive (by a finite disjunction of equalities $x = \ulcorner \mathrm{Q}_i \urcorner$), $\mathrm{Ax}_{\mathsf{Q}}$ is primitive recursive.

For **Peano Arithmetic $\mathsf{PA}$**, recall that $\mathsf{PA}$ consists of (Q1)–(Q9) together with every closed sentence obtained by universally quantifying the parameters of an instance of the **first-order Induction Axiom Schema**:
$$
\forall y_1 \dots \forall y_r \, \Bigl(\bigl(\varphi(0, \vec{y}) \land \forall v \, (\varphi(v, \vec{y}) \to \varphi(S(v), \vec{y}))\bigr) \to \forall v \, \varphi(v, \vec{y})\Bigr),
$$
where $\varphi$ is any $\mathcal{L}_A$-formula and $v$ is any variable. (Notice that both $0$ and $S(v)$ are automatically substitutable for $v$ in *every* formula $\varphi$: $0$ has no variables at all, and the only variable occurring in $S(v)$ is $v$ itself, which can never be captured at a *free* occurrence of $v$!)

To show that the set $\mathrm{IndAx}$ of Gödel numbers of all closed induction axioms is primitive recursive, we factor the check into two clean steps:

1. **Unprefixed induction bodies:** Define $\mathrm{IndBody}(z)$ to hold iff $z$ codes the unprefixed body $\bigl(\varphi[0/v] \land \forall v \, (\varphi \to \varphi[S(v)/v])\bigr) \to \forall v \, \varphi$:
   $$
   \begin{aligned}
   \mathrm{IndBody}(z) \iff \exists \varphi < z \, \exists v < z \, \Bigl(
     &\mathrm{Form}(\varphi) \land \mathrm{Var}(v) \\
     &\land z = \mathrm{Imp}\Bigl(
       \mathrm{And}\bigl(
         \mathrm{Subst}(\varphi, v, \ulcorner 0 \urcorner), \,
         \mathrm{All}\bigl(v, \mathrm{Imp}(\varphi, \mathrm{Subst}(\varphi, v, \mathrm{SuccT}(v)))\bigr)
       \bigr), \,
       \mathrm{All}(v, \varphi)
     \Bigr)
   \Bigr).
   \end{aligned}
   $$
   Check the bounds $\varphi < z$ and $v < z$: the consequent of $z$ is $\mathrm{All}(v, \varphi) = \langle 17, v, \varphi \rangle < z$, so by the strict subcode bound both $v < \mathrm{All}(v, \varphi) < z$ and $\varphi < \mathrm{All}(v, \varphi) < z$ always hold! Since $\mathrm{Form}, \mathrm{Var}, \mathrm{Imp}, \mathrm{And}, \mathrm{Subst}, \mathrm{All}, \mathrm{SuccT}$ are all primitive recursive (Theorem 14.3.2), $\mathrm{IndBody}$ is primitive recursive.
2. **Prepending universal quantifiers:** Define $\mathrm{AllPrefix}(x)$ ("$x$ is obtained from some $z$ satisfying $\mathrm{IndBody}(z)$ by prepending $r \ge 0$ universal quantifiers") by Course-of-Values Recursion on $x$:
   $$
   \mathrm{AllPrefix}(x) \iff \mathrm{IndBody}(x) \lor \Bigl(\mathrm{Seq}(x) \land \mathrm{lh}(x) = 3 \land (x)_0 = 17 \land \mathrm{Var}((x)_1) \land \mathrm{AllPrefix}((x)_2)\Bigr).
   $$
   Since $(x)_2 < x$, $\mathrm{AllPrefix}$ is primitive recursive.

Finally, $\mathrm{IndAx}(x) \iff \mathrm{Sent}(x) \land \mathrm{AllPrefix}(x)$, and therefore
$$
\mathrm{Ax}_{\mathsf{PA}}(x) \iff x \in \{\ulcorner \mathrm{Q1} \urcorner, \dots, \ulcorner \mathrm{Q9} \urcorner\} \lor \mathrm{IndAx}(x)
$$
is **primitive recursive**. $\blacksquare$

## The Proof Relation, Provability Predicate, and Consistency Sentence

We can now write down the exact arithmetical relation asserting that $p$ is the Gödel number of a valid formal derivation of the formula coded by $x$ from the axioms of $T$.

> [!abstract] Definition: The Proof Relation $\mathrm{Prf}_T(p, x)$
> For any $\mathcal{L}_A$-theory $T$ (a set of closed sentences), define the binary relation $\mathrm{Prf}_T \subseteq \mathbb{N}^2$ by
> $$
> \begin{aligned}
> \mathrm{Prf}_T(p, x) \iff &\mathrm{Seq}(p) \land \mathrm{lh}(p) > 0 \land (p)_{\mathrm{lh}(p) - 1} = x \\
> &\land \forall k < \mathrm{lh}(p) \, \Bigl(
>   \mathrm{LogAx}((p)_k) \lor \mathrm{Ax}_T((p)_k) \\
>   &\qquad\qquad\qquad \lor \exists i < k \, \exists j < k \, \mathrm{MP}((p)_i, (p)_j, (p)_k) \\
>   &\qquad\qquad\qquad \lor \exists i < k \, \mathrm{Gen}((p)_i, (p)_k)
> \Bigr).
> \end{aligned}
> $$

Wait—let us verify a subtle point from Chapter 2.3 before moving on!

> [!note] Why Generalization Needs No Side-Condition Check in $\mathrm{Prf}_T(p, x)$
> Recall from Chapter 2.3 that in derivations from an arbitrary set of premises $\Gamma$, the rule of **Generalization** ($\varphi \vdash \forall v \, \varphi$) is restricted: you may not generalize on a variable $v$ that occurs free in any premise $\gamma \in \Gamma$ upon which $\varphi$ depends.
>
> Why did our formula for $\mathrm{Prf}_T(p, x)$ safely omit that premise-dependency check? Because every non-logical axiom $\sigma \in T$ is a **closed sentence** ($\mathrm{FV}(\sigma) = \emptyset$)! Consequently, *no* variable ever occurs free in any axiom of $T$, so Generalization is completely unrestricted in $T$-derivations! Moreover, an immediate induction on $k < \mathrm{lh}(p)$ confirms that every entry $(p)_k$ is a valid $\mathcal{L}_A$-formula (since $\mathrm{LogAx}$, $\mathrm{Ax}_T$, $\mathrm{MP}$, and $\mathrm{Gen}$ all enforce $\mathrm{Form}((p)_k)$). Thus, for every $\mathcal{L}_A$-formula $\varphi$:
> $$
> T \vdash \varphi \iff \exists p \in \mathbb{N} \, \mathrm{Prf}_T(p, \ulcorner \varphi \urcorner).
> $$

Now watch Spans 2 and 3 snap together!

> [!theorem] Theorem 14.4.2 (Recursiveness and Representability of Proof; Provability and Consistency Formulas)
> Let $T$ be an effectively axiomatized $\mathcal{L}_A$-theory.
> 1. **Recursiveness of Proof Checking:** The binary relation $\mathrm{Prf}_T(p, x)$ is **recursive** (and is **primitive recursive** whenever $\mathrm{Ax}_T$ is primitive recursive, in particular for $T = \mathsf{Q}$ and $T = \mathsf{PA}$).
> 2. **Representing Proof Inside $\mathsf{Q}$:** There exists a **$\Sigma_1$ formula** $\mathrm{Proof}_T(p, x)$ of $\mathcal{L}_A$ that strongly represents $\mathrm{Prf}_T$ in $\mathsf{Q}$ (and in every extension $T' \supseteq \mathsf{Q}$): for all $p, x \in \mathbb{N}$,
>    $$
>    \begin{aligned}
>    \mathrm{Prf}_T(p, x) &\implies \mathsf{Q} \vdash \mathrm{Proof}_T(\overline{p}, \overline{x}), \\
>    \neg\mathrm{Prf}_T(p, x) &\implies \mathsf{Q} \vdash \neg\mathrm{Proof}_T(\overline{p}, \overline{x}).
>    \end{aligned}
>    $$
>    Moreover, $\mathrm{Proof}_T(p, x)$ defines $\mathrm{Prf}_T$ in $\mathfrak{N}$.
> 3. **Provability and Consistency Formulas:** Define the **provability predicate** $\mathrm{Prov}_T(x)$ and the **consistency sentence** $\mathrm{Con}(T)$ by
>    $$
>    \mathrm{Prov}_T(x) :\equiv \exists p \, \mathrm{Proof}_T(p, x), \qquad \mathrm{Con}(T) :\equiv \neg\mathrm{Prov}_T\bigl(\overline{\ulcorner 0 = S(0) \urcorner}\bigr).
>    $$
>    Using the modal shorthand $\Box \varphi :\equiv \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ and $\bot :\equiv (0 = S(0))$, we write $\mathrm{Con}(T) \equiv \neg\Box\bot$. Then $\mathrm{Prov}_T(x)$ is equivalent in $\mathfrak{N}$ (and in $\mathsf{PA}$) to a single-quantifier **$\Sigma_1$ formula**, and $\mathrm{Con}(T)$ is equivalent to a **$\Pi_1$ sentence**.

**Proof:**
For (1), inspect the definition of $\mathrm{Prf}_T(p, x)$: it is built from $\mathrm{Seq}, \mathrm{lh}, (\cdot)_k, \mathrm{LogAx}, \mathrm{MP}, \mathrm{Gen}$ (all primitive recursive by Chapter 13 and Theorem 14.3.2) together with $\mathrm{Ax}_T$ (recursive by hypothesis, and primitive recursive when $\mathrm{Ax}_T \in \mathrm{PR}$) using only Boolean connectives and bounded quantifiers ($\forall k < \mathrm{lh}(p)$, $\exists i < k$, $\exists j < k$). Because both the class of recursive relations and the class of primitive recursive relations are closed under Boolean operations and bounded quantification (Chapter 13), $\mathrm{Prf}_T$ is recursive (and primitive recursive whenever $\mathrm{Ax}_T$ is).

For (2), apply **Theorem 14.2.4(2) (The Representability Theorem)** to the recursive relation $\mathrm{Prf}_T \subseteq \mathbb{N}^2$ to obtain the $\Sigma_1$ formula $\mathrm{Proof}_T(p, x)$ strongly representing $\mathrm{Prf}_T$ in $\mathsf{Q}$. By Corollary 14.2.5(2), $\mathrm{Proof}_T(p, x)$ also defines $\mathrm{Prf}_T$ in $\mathfrak{N}$.

For (3), since $\mathrm{Proof}_T(p, x)$ has the form $\exists w \, \delta(p, x, w)$ with $\delta \in \Delta_0$, the formula $\mathrm{Prov}_T(x) \equiv \exists p \, \exists w \, \delta(p, x, w)$ contracts by Lemma 14.1.4 into a single-quantifier $\Sigma_1$ formula, and pushing the negation of $\mathrm{Con}(T) \equiv \neg\exists p \, \exists w \, \delta(p, \overline{\ulcorner 0 = S(0) \urcorner}, w)$ inward produces a $\Pi_1$ sentence $\forall p \, \forall w \, \neg\delta(p, \overline{\ulcorner 0 = S(0) \urcorner}, w)$. $\blacksquare$

## The Basic Provability Theorem and Derivability Condition D1

We are now ready to prove the capstone theorem of Chapter 14—the exact interface exported to Chapter 15 that establishes the first of the three **Hilbert–Bernays–Löb Derivability Conditions (D1)** and characterizes how provability behaves both deductively inside $T$ and semantically in $\mathfrak{N}$!

> [!theorem] Theorem 14.4.3 (Basic Provability Theorem and Derivability Condition D1)
> Let $T$ be any effectively axiomatized $\mathcal{L}_A$-theory extending $\mathsf{Q}$, and let $\varphi$ be any $\mathcal{L}_A$-sentence (or indeed any $\mathcal{L}_A$-formula). Then:
> 1. **Derivability Condition (D1):** If $T \vdash \varphi$, then there exists $p \in \mathbb{N}$ such that $\mathsf{Q} \vdash \mathrm{Proof}_T(\overline{p}, \overline{\ulcorner \varphi \urcorner})$, and consequently
>    $$
>    \mathsf{Q} \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \qquad \text{and hence} \qquad T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \quad (\text{i.e., } T \vdash \Box\varphi).
>    $$
> 2. **Numeralwise Refutation of Non-Proofs:** If $T \nvdash \varphi$, then for **every** natural number $n \in \mathbb{N}$,
>    $$
>    \mathsf{Q} \vdash \neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \varphi \urcorner}) \qquad \text{and hence} \qquad T \vdash \neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \varphi \urcorner}).
>    $$
> 3. **Standard Truth Characterization:**
>    $$
>    \mathfrak{N} \models \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \iff T \vdash \varphi,
>    $$
>    and in particular,
>    $$
>    \mathfrak{N} \models \mathrm{Con}(T) \iff T \text{ is consistent}.
>    $$
> 4. **Enumerability of Theorems:** The set of theorem Gödel numbers $\ulcorner \mathrm{Thm}(T) \urcorner := \{\ulcorner \psi \urcorner \mid T \vdash \psi\}$ is **recursively enumerable**.

**Proof:**
**(1)** Suppose $T \vdash \varphi$. Then there is a formal $\mathcal{H}_1$-derivation of $\varphi$ from $T$, whose Gödel number $p \in \mathbb{N}$ satisfies $\mathrm{Prf}_T(p, \ulcorner \varphi \urcorner)$. By Theorem 14.4.2(2), $\mathsf{Q} \vdash \mathrm{Proof}_T(\overline{p}, \overline{\ulcorner \varphi \urcorner})$. By existential introduction in $\mathcal{H}_1$ (contraposing Axiom (Q1-logic) with $t = \overline{p}$), it follows that $\mathsf{Q} \vdash \exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner \varphi \urcorner})$, i.e., $\mathsf{Q} \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$. Since $T \supseteq \mathsf{Q}$, we immediately obtain $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$.

**(2)** Suppose $T \nvdash \varphi$. Then *no* natural number $n \in \mathbb{N}$ codes a $T$-derivation of $\varphi$, so $\neg\mathrm{Prf}_T(n, \ulcorner \varphi \urcorner)$ holds for every $n \in \mathbb{N}$. By strong representability of $\mathrm{Prf}_T$ in $\mathsf{Q}$ (Theorem 14.4.2(2)), we have $\mathsf{Q} \vdash \neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \varphi \urcorner})$, and hence $T \vdash \neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \varphi \urcorner})$, for every $n \in \mathbb{N}$.

**(3)** Because $\mathrm{Proof}_T(p, x)$ defines $\mathrm{Prf}_T$ in $\mathfrak{N}$ (Theorem 14.4.2(2)), we have the chain of equivalences
$$
\mathfrak{N} \models \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \iff \exists p \in \mathbb{N} \, \bigl(\mathfrak{N} \models \mathrm{Proof}_T[\,p, \ulcorner \varphi \urcorner\,]\bigr) \iff \exists p \in \mathbb{N} \, \mathrm{Prf}_T(p, \ulcorner \varphi \urcorner) \iff T \vdash \varphi.
$$
Now apply this equivalence to $\bot \equiv (0 = S(0))$. Because $T \supseteq \mathsf{Q}$, Axiom (Q1) ($\forall x \, (S(x) \neq 0)$) instantiated at $x := 0$ and Symmetry (E2) give $T \vdash \neg(0 = S(0))$. Therefore, $T$ is inconsistent if and only if $T \vdash (0 = S(0))$ (if $T$ is inconsistent, it proves every formula including $0 = S(0)$; conversely, if $T \vdash (0 = S(0))$, then $T$ proves both $0 = S(0)$ and $\neg(0 = S(0))$ and is hence inconsistent). Thus
$$
T \text{ is consistent} \iff T \nvdash (0 = S(0)) \iff \mathfrak{N} \not\models \mathrm{Prov}_T(\overline{\ulcorner 0 = S(0) \urcorner}) \iff \mathfrak{N} \models \mathrm{Con}(T).
$$

**(4)** Observe that $x \in \ulcorner \mathrm{Thm}(T) \urcorner \iff \exists p \in \mathbb{N} \, \mathrm{Prf}_T(p, x)$. Since $\mathrm{Prf}_T$ is recursive by Theorem 14.4.2(1), its characteristic function $\chi_{\mathrm{Prf}_T}$ is total recursive, so $\ulcorner \mathrm{Thm}(T) \urcorner$ is the domain of the partial recursive function $f(x) \simeq \mu p \, [\chi_{\mathrm{Prf}_T}(p, x) = 1]$ (equivalently, the existential projection of a recursive relation). By Chapter 13, $\ulcorner \mathrm{Thm}(T) \urcorner$ is recursively enumerable. $\blacksquare$

> [!warning] The Chasm Between Parts (1) and (2) — Where Incompleteness Enters!
> Look closely at the dramatic asymmetry between Part (1) and Part (2) of Theorem 14.4.3!
> - If $T \vdash \varphi$, then $T$ proves the single existential sentence $\exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner \varphi \urcorner})$, i.e., $T \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$.
> - If $T \nvdash \varphi$, Part (2) gives $T \vdash \neg\mathrm{Proof}_T(\overline{0}, \overline{\ulcorner \varphi \urcorner})$, $T \vdash \neg\mathrm{Proof}_T(\overline{1}, \overline{\ulcorner \varphi \urcorner})$, $T \vdash \neg\mathrm{Proof}_T(\overline{2}, \overline{\ulcorner \varphi \urcorner})$, and so on for *every* standard numeral $\overline{n}$—**but this does NOT give** $T \vdash \forall p \, \neg\mathrm{Proof}_T(p, \overline{\ulcorner \varphi \urcorner})$, i.e., $T \vdash \neg\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$!
>
> Proving $\neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \varphi \urcorner})$ one standard numeral at a time never rules out the possibility of a *nonstandard* element $p$ in a nonstandard model of $T$ that $T$ "thinks" is a proof of $\varphi$! In Chapter 15, this exact chasm between $\forall n \, (T \vdash \neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \varphi \urcorner}))$ and $T \vdash \forall p \, \neg\mathrm{Proof}_T(p, \overline{\ulcorner \varphi \urcorner})$ will blossom into Gödel's First and Second Incompleteness Theorems!

## Craig's Theorem (Craig's Trick)

Wait a second! In our definition of "effectively axiomatized," we required the axiom set $\mathrm{Ax}_T$ to be **recursive** (decidable), and Theorem 14.4.3(4) showed that the theorem set $\ulcorner \mathrm{Thm}(T) \urcorner$ is then **recursively enumerable**. What about the converse? Suppose a logician hands you a theory $T$ whose axiom set (or theorem set) is merely *recursively enumerable*—so you have a Turing machine that prints out axioms forever, without any algorithm that tells you when a given sentence will *never* appear on the list. Does that give a strictly wider class of theories?

In 1953, William Craig discovered a dazzlingly simple trick proving that the answer is **no**: every recursively enumerable theory can be re-axiomatized by a **primitive recursive** (and hence decidable!) set of axioms!

> [!theorem] Theorem 14.4.4 (Craig's Theorem / Craig's Trick, 1953)
> Let $T$ be any $\mathcal{L}_A$-theory whose set of axiom Gödel numbers $\mathrm{Ax}_T$ (or more generally, whose set of theorem Gödel numbers $\ulcorner \mathrm{Thm}(T) \urcorner$) is **recursively enumerable**. Then there exists an $\mathcal{L}_A$-theory $T^*$ with the **exact same theorems** as $T$ (i.e., $T^* \vdash \psi \iff T \vdash \psi$ for every formula $\psi$) such that $\mathrm{Ax}_{T^*}$ is **primitive recursive** (and in particular, $T^*$ is effectively axiomatized).

**Proof:**
If we are given that $\ulcorner \mathrm{Thm}(T) \urcorner$ is recursively enumerable, simply replace $T$ by the set of closed sentences in $\mathrm{Thm}(T)$, which has the exact same logical consequences and an r.e. axiom set. Thus without loss of generality, $\mathrm{Ax}_T$ is recursively enumerable.

By the **Projection Characterization of r.e. Sets** (Chapter 13), there exists a **primitive recursive** binary relation $R(x, y)$ such that for all $x \in \mathbb{N}$:
$$
x \in \mathrm{Ax}_T \iff \exists y \in \mathbb{N} \, R(x, y).
$$
Think of $y$ as a *computation trace* (or certificate) witnessing that sentence $x$ belongs to $T$. Why can't we directly test whether $x \in \mathrm{Ax}_T$? Because checking $\exists y \, R(x, y)$ requires an *unbounded* search for $y$! Craig's Trick solves this by **encoding the witness $y$ right into the syntactic length of the axiom itself** via redundant self-conjunction!

For every sentence $\varphi$ and every $y \in \mathbb{N}$, define the $(y + 1)$-fold right-associated conjunction $\varphi^{[y]}$ recursively by
$$
\varphi^{[0]} :\equiv \varphi, \qquad \varphi^{[y+1]} :\equiv \varphi \land \varphi^{[y]}.
$$
On Gödel numbers, define the corresponding primitive recursive function $\mathrm{Conj}(x, y)$ by primitive recursion on $y$:
$$
\mathrm{Conj}(x, 0) := x, \qquad \mathrm{Conj}(x, y + 1) := \mathrm{And}\bigl(x, \mathrm{Conj}(x, y)\bigr),
$$
so that $\mathrm{Conj}(\ulcorner \varphi \urcorner, y) = \ulcorner \varphi^{[y]} \urcorner$. Now define the new axiom set
$$
T^* := \Bigl\{\varphi^{[y]} \;\Big|\; \varphi \text{ is an } \mathcal{L}_A\text{-sentence and } R(\ulcorner \varphi \urcorner, y) \text{ holds}\Bigr\}.
$$

We verify the two required properties:

1. **Logical equivalence ($T^* \vdash \psi \iff T \vdash \psi$):** An easy induction on $y$ using propositional logic in $\mathcal{H}_1$ shows $\vdash \varphi^{[y]} \leftrightarrow \varphi$ for every sentence $\varphi$ and every $y \in \mathbb{N}$.
   - If $\varphi^{[y]} \in T^*$, then $R(\ulcorner \varphi \urcorner, y)$ holds, so $\ulcorner \varphi \urcorner \in \mathrm{Ax}_T$, i.e., $\varphi \in T$; hence $T \vdash \varphi$ and therefore $T \vdash \varphi^{[y]}$. Thus every axiom of $T^*$ is a theorem of $T$.
   - Conversely, if $\varphi \in T$, then $\ulcorner \varphi \urcorner \in \mathrm{Ax}_T$, so there exists at least one $y \in \mathbb{N}$ such that $R(\ulcorner \varphi \urcorner, y)$ holds. Then $\varphi^{[y]} \in T^*$, and since $\vdash \varphi^{[y]} \to \varphi$, we have $T^* \vdash \varphi$. Thus every axiom of $T$ is a theorem of $T^*$.

   Consequently, $T$ and $T^*$ prove the exact same formulas.

2. **$\mathrm{Ax}_{T^*}$ is primitive recursive:** Recall that $\mathrm{And}(u, v) = \mathrm{Neg}(\mathrm{Imp}(u, \mathrm{Neg}(v)))$, so by the strict subcode bound we always have $u < \mathrm{And}(u, v)$ and $v < \mathrm{And}(u, v)$. By induction on $y$, this immediately yields two growth inequalities for all $x, y \in \mathbb{N}$:
   $$
   x \le \mathrm{Conj}(x, y) \qquad \text{and} \qquad y \le \mathrm{Conj}(x, y).
   $$
   (Let us check the second inequality explicitly: at $y = 0$, $0 \le x = \mathrm{Conj}(x, 0)$; for the inductive step, $\mathrm{Conj}(x, y + 1) = \mathrm{And}(x, \mathrm{Conj}(x, y)) > \mathrm{Conj}(x, y) \ge y$, whence $\mathrm{Conj}(x, y + 1) \ge y + 1$!)

   Because both $x$ and $y$ are bounded above by $z = \mathrm{Conj}(x, y)$, we obtain the exact bounded characterization
   $$
   z \in \mathrm{Ax}_{T^*} \iff \exists x \le z \, \exists y \le z \, \Bigl(\mathrm{Sent}(x) \land R(x, y) \land z = \mathrm{Conj}(x, y)\Bigr).
   $$
   Since $\mathrm{Sent}$, $R$, and $\mathrm{Conj}$ are all primitive recursive and both quantifiers are bounded by $z$, the set $\mathrm{Ax}_{T^*}$ is **primitive recursive**! $\blacksquare$

> [!figure] Figure Placeholder: Figure 14.5 - Craig's Trick and the Search for a Witness
> *A chain of $y+1$ copies of $\varphi$ encodes the witness $y$. The padded code $z = \mathrm{Conj}(x,y)$ bounds both coordinates of the search for a valid pair $(x,y)$, while the original search for $y$ has no such bound.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch14 - Coding, Representability, and Arithmetization of Syntax/fig_14_5_craig_padding/fig_14_5_craig_padding.webp`

What a wonderfully crisp theorem! Together, Theorem 14.4.3(4) and Theorem 14.4.4 establish a fundamental equivalence: a deductively closed $\mathcal{L}_A$-theory is effectively axiomatizable **if and only if** its set of theorem Gödel numbers is recursively enumerable!

> [!summary] Handoff to Chapter 15 — The Bridge Is Complete
> Every piece of machinery needed for Chapter 15 is now rigorously constructed and exported:
> - **Gödel's $\beta$-Function Lemma** (Theorem 14.1.3) and **The Representability Theorem** (Theorem 14.2.4);
> - **Primitive Recursive Syntax** (Theorem 14.3.2) and the **$\Sigma_1$ diagonal formula $D(x, z)$** representing $d(\ulcorner \varphi(v_0) \urcorner) = \ulcorner \varphi(\overline{\ulcorner \varphi \urcorner}) \urcorner$ in $\mathsf{Q}$ (Corollary 14.3.3);
> - The **$\Sigma_1$ proof predicate $\mathrm{Proof}_T(p, x)$**, the **$\Sigma_1$ provability predicate $\mathrm{Prov}_T(x) \equiv \exists p \, \mathrm{Proof}_T(p, x)$**, the **$\Pi_1$ consistency sentence $\mathrm{Con}(T) \equiv \neg\mathrm{Prov}_T(\overline{\ulcorner 0 = S(0) \urcorner})$** (Theorem 14.4.2), **Derivability Condition D1** (Theorem 14.4.3), and **Craig's Theorem** (Theorem 14.4.4).
>
> In Chapter 15, we will combine $D(x, z)$ with $\mathrm{Prov}_T(x)$ to prove the **Diagonal Lemma**—and immediately harvest Gödel's First Incompleteness Theorem, Rosser's Theorem, Tarski's Theorem, the full Hilbert–Bernays–Löb conditions (D1–D3), Löb's Theorem, and Gödel's Second Incompleteness Theorem!

## Worked Examples

Let us close the chapter with two illuminating examples: unpacking the exact logical complexity of $\mathrm{Prov}_{\mathsf{PA}}(x)$ and $\mathrm{Con}(\mathsf{PA})$, and watching Craig's Trick turn a theory axiomatized by the undecidable Halting Set $K$ into a primitive recursively axiomatized theory without solving the Halting Problem!

> [!example] Example: Quantifier Structure of $\mathrm{Prov}_{\mathsf{PA}}(x)$ and $\mathrm{Con}(\mathsf{PA})$
> Analyze the exact quantifier complexity of $\mathrm{Prov}_{\mathsf{PA}}(x)$ and $\mathrm{Con}(\mathsf{PA})$ in the arithmetical hierarchy ($\Delta_0$, $\Sigma_1$, $\Pi_1$). What does this imply if $\mathsf{PA}$ were inconsistent?

**Solution:**
By Proposition 14.4.1 and Theorem 14.4.2(1), the proof-checking relation $\mathrm{Prf}_{\mathsf{PA}}(p, x)$ is **primitive recursive**. Applying the Representability Theorem (Theorem 14.2.4(2)) gives a single-quantifier $\Sigma_1$ formula
$$
\mathrm{Proof}_{\mathsf{PA}}(p, x) \equiv \exists w \, \delta(p, x, w)
$$
with $\delta(p, x, w) \in \Delta_0$ that strongly represents $\mathrm{Prf}_{\mathsf{PA}}$ in $\mathsf{Q}$ (and defines it in $\mathfrak{N}$).

Now inspect $\mathrm{Prov}_{\mathsf{PA}}(x)$:
$$
\mathrm{Prov}_{\mathsf{PA}}(x) \equiv \exists p \, \exists w \, \delta(p, x, w).
$$
By quantifier contraction (Lemma 14.1.4), this is equivalent in $\mathfrak{N}$ (and in $\mathsf{PA}$) to the single-quantifier **$\Sigma_1$ formula**
$$
\exists u \, \exists p \le u \, \exists w \le u \, \delta(p, x, w),
$$
where the matrix $\delta^*(u, x) :\equiv \exists p \le u \, \exists w \le u \, \delta(p, x, w)$ is strictly $\Delta_0$.

Consequently, the consistency sentence
$$
\mathrm{Con}(\mathsf{PA}) \equiv \neg\mathrm{Prov}_{\mathsf{PA}}\bigl(\overline{\ulcorner 0 = S(0) \urcorner}\bigr)
$$
is equivalent to
$$
\forall u \, \neg\delta^*\bigl(u, \overline{\ulcorner 0 = S(0) \urcorner}\bigr),
$$
which is a **$\Pi_1$ sentence** (a single universal quantifier over a $\Delta_0$ matrix)!

Pause and appreciate what this means mathematically! First, $\mathrm{Con}(\mathsf{PA})$ has the exact same logical form as Goldbach's Conjecture or Fermat's Last Theorem: it asserts that *no natural number $u$ satisfies a specific elementary, boundedly checkable arithmetic property*. Second, its negation $\neg\mathrm{Con}(\mathsf{PA})$ is equivalent to the $\Sigma_1$ sentence $\exists u \, \delta^*(u, \overline{\ulcorner 0 = S(0) \urcorner})$. Therefore, if $\mathsf{PA}$ were ever inconsistent, $\neg\mathrm{Con}(\mathsf{PA})$ would be a *true $\Sigma_1$ sentence*, and by $\Sigma_1$-Completeness (Chapter 12) even tiny Robinson Arithmetic $\mathsf{Q}$ would prove $\neg\mathrm{Con}(\mathsf{PA})$! (Wait: by contrast, if $\mathsf{PA}$ is *consistent*, then $\mathrm{Con}(\mathsf{PA})$ is a true $\Pi_1$ sentence—and $\mathsf{Q}$ and $\mathsf{PA}$ are **not** $\Pi_1$-complete! Indeed, Gödel's Second Incompleteness Theorem in Chapter 15 will show that $\mathsf{PA}$ cannot prove $\mathrm{Con}(\mathsf{PA})$!) $\blacksquare$

> [!example] Example: Applying Craig's Trick to an r.e., Non-Recursive Axiom Set
> Let $K \subseteq \mathbb{N}$ be the Halting Set from Chapter 13, characterized via Kleene's primitive recursive $T$-predicate by $n \in K \iff \exists y \in \mathbb{N} \, T_1(n, n, y)$. Consider the set of $\mathcal{L}_A$-sentences
> $$
> T_K := \{\overline{n} = \overline{n} \mid n \in K\}.
> $$
> 1. Prove that $\mathrm{Ax}_{T_K}$ is recursively enumerable but **not** recursive.
> 2. Apply Craig's Trick explicitly to construct a logically equivalent theory $T_K^*$ whose axiom set $\mathrm{Ax}_{T_K^*}$ is primitive recursive, and explain clearly why deciding membership in $\mathrm{Ax}_{T_K^*}$ does *not* solve the Halting Problem!

**Solution:**
1. Define the primitive recursive function $g(n) := \mathrm{Eq}(\mathrm{Num}(n), \mathrm{Num}(n)) = \ulcorner \overline{n} = \overline{n} \urcorner$. Notice that $\mathrm{Num}(0) = 4 > 0$ and $\mathrm{Num}(n + 1) = \langle 3, \mathrm{Num}(n) \rangle > \mathrm{Num}(n)$, so by induction $n < \mathrm{Num}(n) < g(n)$ for all $n \in \mathbb{N}$. Moreover, $g$ is injective by Proposition 14.3.1, so for every $n \in \mathbb{N}$:
   $$
   n \in K \iff g(n) \in \mathrm{Ax}_{T_K}.
   $$
   If $\mathrm{Ax}_{T_K}$ were recursive, then $\chi_K(n) = \chi_{\mathrm{Ax}_{T_K}}(g(n))$ would be a total recursive function, contradicting the undecidability of the Halting Set $K$ (Chapter 13)! On the other hand,
   $$
   x \in \mathrm{Ax}_{T_K} \iff \exists y \in \mathbb{N} \, \Bigl(\exists n < x \, \bigl(x = g(n) \land T_1(n, n, y)\bigr)\Bigr).
   $$
   Because the inner relation $R(x, y) :\equiv \exists n < x \, (x = g(n) \land T_1(n, n, y))$ is primitive recursive, $\mathrm{Ax}_{T_K}$ is recursively enumerable!

2. Applying the construction of Theorem 14.4.4 with this exact primitive recursive relation $R(x, y)$, we define
   $$
   T_K^* := \Bigl\{(\overline{n} = \overline{n})^{[y]} \;\Big|\; n, y \in \mathbb{N} \text{ and } T_1(n, n, y) \text{ holds}\Bigr\}.
   $$
   By Theorem 14.4.4, $T_K^*$ has the exact same logical consequences as $T_K$ (in fact, since every sentence $\overline{n} = \overline{n}$ is a logical theorem, both prove precisely the logical validities of $\mathcal{L}_A$—though Craig's Trick works identically if we replace $\overline{n} = \overline{n}$ by any nontrivial independent sentences!). And how does our primitive recursive algorithm decide whether a given number $z$ lies in $\mathrm{Ax}_{T_K^*}$?
   - Search over all $n < z$ and $y \le z$ (finitely many pairs!) to check whether $z = \mathrm{Conj}(g(n), y)$ and $T_1(n, n, y)$ holds.
   - Accept if such a pair $(n, y)$ exists, and reject otherwise!

   **Why doesn't this decide the Halting Problem?** Because to decide whether $n \in K$, you are given only the program index $n$—not a halting trace $y$! Checking whether *some* padded version $(\overline{n} = \overline{n})^{[y]}$ belongs to $T_K^*$ still requires an *unbounded* search over $y \in \mathbb{N}$. By contrast, the axiom checker for $T_K^*$ is handed the *entire padded formula* $(\overline{n} = \overline{n})^{[y]}$ as input, so the number of conjuncts $y + 1$ hands the halting trace $y$ straight to the checker on a silver platter! Checking a candidate trace takes finitely many primitive recursive steps; *finding* whether a trace exists remains undecidable. $\blacksquare$

## 14.4 Exercises

### Problem 14.4.1: Complete Effectively Axiomatized Theories Are Decidable

> [!abstract] Problem Statement
> Let $T$ be a **consistent**, **complete**, and **effectively axiomatized** $\mathcal{L}_A$-theory (where completeness means that for every $\mathcal{L}_A$-sentence $\sigma$, either $T \vdash \sigma$ or $T \vdash \neg\sigma$). Prove that the theorem set $\ulcorner \mathrm{Thm}(T) \urcorner \cap \mathrm{Sent}$ of all provable sentences of $T$ is **recursive** (i.e., $T$ is decidable).

### Problem 14.4.2: Invariance Under Choice of Gödel Numbering

> [!abstract] Problem Statement
> Suppose $\ulcorner \cdot \urcorner'$ is another injective numbering of $\mathcal{L}_A$-expressions that is **recursively inter-translatable** with $\ulcorner \cdot \urcorner$: there exist total recursive functions $F, G: \mathbb{N} \to \mathbb{N}$ such that $F(\ulcorner e \urcorner) = \ulcorner e \urcorner'$ and $G(\ulcorner e \urcorner') = \ulcorner e \urcorner$ for every expression $e$, and the sets of valid formula codes under both numberings are recursive. Prove that for any set of $\mathcal{L}_A$-sentences $T$:
> 1. $\mathrm{Ax}_T$ is recursive under $\ulcorner \cdot \urcorner$ if and only if $\mathrm{Ax}'_T := \{\ulcorner \sigma \urcorner' \mid \sigma \in T\}$ is recursive under $\ulcorner \cdot \urcorner'$.
> 2. $\ulcorner \mathrm{Thm}(T) \urcorner$ is recursively enumerable (respectively, recursive) under $\ulcorner \cdot \urcorner$ if and only if $\ulcorner \mathrm{Thm}(T) \urcorner'$ is recursively enumerable (respectively, recursive) under $\ulcorner \cdot \urcorner'$.

### Problem 14.4.3: Inconsistent Theories Refute Their Own Consistency in $\mathsf{Q}$

> [!abstract] Problem Statement
> Let $T$ be any effectively axiomatized $\mathcal{L}_A$-theory (not necessarily extending $\mathsf{Q}$).
> 1. Prove that $\mathrm{Con}(T)$ is equivalent in $\mathfrak{N}$ to a $\Pi_1$ sentence and $\neg\mathrm{Con}(T)$ is equivalent in $\mathfrak{N}$ to a $\Sigma_1$ sentence.
> 2. Prove that if $T$ is **inconsistent**, then $\mathsf{Q} \vdash \neg\mathrm{Con}(T)$ (and consequently $T \vdash \neg\mathrm{Con}(T)$ whenever $T \supseteq \mathsf{Q}$).

### Problem 14.4.4: Quantifier-Padding Variant of Craig's Trick

> [!abstract] Problem Statement
> Give an alternative proof of **Craig's Theorem (Theorem 14.4.4)** that avoids self-conjunctions $\varphi^{[y]}$ completely: instead, for a sentence $\varphi$ and witness $y \in \mathbb{N}$, define the padded sentence $\varphi^{\langle y \rangle}$ by prepending $y + 1$ dummy universal quantifiers $\forall v_0 \, \forall v_0 \dots \forall v_0 \, \varphi$ (or $\forall v_0 \dots \forall v_y \, \varphi$). Prove carefully that the resulting theory $T^\dagger$ has the exact same theorems as $T$ and that $\mathrm{Ax}_{T^\dagger}$ is primitive recursive.

### Problem 14.4.5: Closure Properties of Effectively Axiomatizable Theories

> [!abstract] Problem Statement
> Let $T_1$ and $T_2$ be effectively axiomatized $\mathcal{L}_A$-theories, and let $\sigma$ be any closed $\mathcal{L}_A$-sentence. Prove that each of the following theories is **effectively axiomatizable**:
> 1. The union $T_1 \cup T_2$;
> 2. The finite extension $T_1 \cup \{\sigma\}$;
> 3. The deductive intersection $\mathrm{Thm}(T_1) \cap \mathrm{Thm}(T_2)$ (i.e., the set of all $\mathcal{L}_A$-sentences provable in *both* $T_1$ and $T_2$).

### Problem 14.4.6: $\Sigma_1$-Soundness Implies $T \nvdash \neg\mathrm{Con}(T)$

> [!abstract] Problem Statement
> Recall that an $\mathcal{L}_A$-theory $T$ is **$\Sigma_1$-sound** if every $\Sigma_1$ sentence provable in $T$ is true in $\mathfrak{N}$. Let $T \supseteq \mathsf{Q}$ be an effectively axiomatized, $\Sigma_1$-sound theory. Without appealing to Gödel's Second Incompleteness Theorem, prove directly from Theorem 14.4.3 that:
> 1. $\mathfrak{N} \models \mathrm{Con}(T)$, and
> 2. $T \nvdash \neg\mathrm{Con}(T)$.
>
> Explain clearly where your proof of (2) uses $\Sigma_1$-soundness rather than mere consistency of $T$.

---

# Skeleton Index

## 14.1 Coding Finite Sequences — Gödel's $\beta$-Function

**The Apparent Vicious Circle of $\mathcal{L}_A$**
- Explain the apparent circularity between defining exponentiation in $\mathcal{L}_A$ and coding finite sequences via prime powers.

**Defining Gödel's $\beta$-Function**
- Define Gödel's $\beta$-function and write its associated $\Delta_0$ formula $B(c, d, i, y)$ in $\mathcal{L}_A$.
- Explain why the modulus is always strictly positive and why the existential quantifier on the quotient can be bounded inside $\Delta_0$.
- State and prove Proposition 14.1.1 (semantic adequacy and numeral-functionality of $B$ in $\mathsf{Q}$).
- Contrast numeral-functionality of $B$ in $\mathsf{Q}$ with general universally quantified uniqueness of remainders, explaining why $\mathsf{Q}$ proves one but not the other.

**Gödel's $\beta$-Function Lemma**
- State and prove Lemma 14.1.2 (pairwise coprimality of the arithmetic-progression moduli).
- State and prove Theorem 14.1.3 (Gödel's $\beta$-Function Lemma).

**$\beta$-Sequence Numbers via Cantor Pairing**
- Express the graph of the Cantor pairing function $\pi$ by a $\Delta_0$ formula in $\mathcal{L}_A$ and establish the coordinate bounds relative to $\pi(c, d)$.
- Define the $\beta$-sequence decoding relation $\mathrm{Seq}_\beta(u, k, i, a)$ and prove it is $\Delta_0$.
- Explain how to form self-delimiting $\beta$-sequence codes storing both length and entries while keeping length and entry decoding $\Delta_0$.

**$\Sigma_1$ Closure Properties in $\mathfrak{N}$**
- State and prove Lemma 14.1.4 (closure properties of single-quantifier $\Sigma_1$ formulas in $\mathfrak{N}$, including quantifier contraction and bounded universal quantification).

**Worked Examples**
- *Example:* Find natural numbers $c, d \in \mathbb{N}$ such that $\beta(c, d, 0) = 5$, $\beta(c, d, 1) = 2$, and $\beta(c, d, 2) = 9$, and verify the decoding explicitly. Explain how your choice of $d$ relates to the general bound in Theorem 14.1.3.
- *Example:* Construct an explicit $\Sigma_1$ formula $\mathrm{Exp}(x, z, y)$ in $\mathcal{L}_A$ that defines the graph of exponentiation $y = x^z$ in $\mathfrak{N}$ (with the standard convention $0^0 = 1$), and prove its correctness.
- Complete Problems 14.1.1–14.1.6 in Section 14.1 Exercises.

## 14.2 The Representability Theorem

**Semantic Definability vs. Deductive Representability**
- Define strong representability of a relation, weak representability of a relation, and functional representability of a total function in an $\mathcal{L}_A$-theory $T$.
- Compare monotonicity across theory extensions for strong, functional, and weak representability, and analyze how consistency governs the implication between strong and weak representability.
- State and prove Proposition 14.2.1 (relationship between function representability, strong representability of graphs, and strong representability via characteristic functions in $T \supseteq \mathsf{Q}$).

**Stage 1: $\Sigma_1$-Definability of Partial Recursive Functions**
- State and prove Theorem 14.2.2 ($\Sigma_1$-definability of the graphs of all partial recursive functions in $\mathfrak{N}$), checking all four inductive clauses and explaining the subtlety in partial $\mu$-minimization.
- State and prove Corollary 14.2.3 (bounded-output $\Sigma_1$ normal form for partial recursive functions and $\Sigma_1$-definability of all r.e. relations in $\mathfrak{N}$).

**Stage 2: Taming Uniqueness Without Induction — The Representability Theorem**
- Explain why $\Sigma_1$-definability and $\Sigma_1$-Completeness alone do not automatically yield functional uniqueness in $\mathsf{Q}$, and formulate the least-witness modification $\psi_f(\vec{x}, y)$.
- State and prove Theorem 14.2.4 (The Representability Theorem) for total recursive functions, recursive relations, and recursively enumerable relations.
- State and prove Corollary 14.2.5 (faithfulness of strong representation in consistent $T \supseteq \mathsf{Q}$ and definability in $\mathfrak{N}$ from strong representation in $\mathsf{Q}$).

**Worked Examples**
- *Example:* (1) Prove that every $\Delta_0$-definable relation $R \subseteq \mathbb{N}^k$ is strongly represented in $\mathsf{Q}$ directly by its $\Delta_0$ defining formula $\delta(\vec{x})$. (2) Apply this to the binary divisibility relation $x \mid y$, writing out a $\Delta_0$ formula $\mathrm{Div}(x, y)$ that strongly represents it in $\mathsf{Q}$ and explicitly tracing the $\mathsf{Q}$-proofs of $\mathrm{Div}(\overline{3}, \overline{6})$ and $\neg\mathrm{Div}(\overline{3}, \overline{7})$.
- *Example:* For the factorial function $\mathrm{fact}(n) = n!$, construct its bounded-output $\Delta_0$ matrix $\theta_{\mathrm{fact}}(x, y, w)$ and least-witness $\Sigma_1$ formula $\psi_{\mathrm{fact}}(x, y)$, exhibit an explicit numerical witness for $\mathrm{fact}(3) = 6$, and walk step-by-step through how $\mathsf{Q}$ proves $\forall y \, (\psi_{\mathrm{fact}}(\overline{3}, y) \leftrightarrow y = \overline{6})$.
- Complete Problems 14.2.1–14.2.6 in Section 14.2 Exercises.

## 14.3 Arithmetization of Syntax (Gödel Numbering)

**Returning to Prime-Power Sequence Coding**
- Recall prime-power sequence coding $\langle a_0, \dots, a_{k-1} \rangle$ and state the two key structural properties (injectivity and strict subcode bounds) enabling Course-of-Values Recursion on syntax codes.

**Formation-Tree Gödel Numbers**
- Define the formation-tree Gödel numbering $\ulcorner e \urcorner$ for terms, formulas (in primitive connectives $\{\neg, \to, \forall\}$), and finite sequences of formulas of $\mathcal{L}_A$.
- State and prove Proposition 14.3.1 (injectivity and pairwise disjointness of Gödel numbers across terms, formulas, and formula sequences).

**Proving That Syntax Is Primitive Recursive**
- State and prove Theorem 14.3.2 (primitive recursiveness of syntactic constructors, $\mathrm{Var}$, $\mathrm{Term}$, $\mathrm{Form}$, $\mathrm{OccInTerm}$, $\mathrm{Free}$, $\mathrm{Sent}$, $\mathrm{SubstT}$, $\mathrm{Subst}$, $\mathrm{Sbl}$, $\mathrm{Num}$, $\mathrm{Sub}$, the diagonal function $d$, $\mathrm{MP}$, $\mathrm{Gen}$, and $\mathrm{LogAx}$ for Chapter 2.3's Hilbert calculus $\mathcal{H}_1$).
- Verify carefully the boundedness of the existential search over the substituted term $t$ in the primitive recursive check for Axiom (Q1-logic), addressing both cases for whether the quantified variable occurs free.
- State and prove Corollary 14.3.3 (representability of $\mathrm{Sub}$ and the diagonal function $d$ by $\Sigma_1$ formulas $\mathrm{SubF}$ and $D$ in $\mathsf{Q}$).

**Worked Examples**
- *Example:* Using the Gödel numbering of Section 14.3: (1) Compute the exact natural numbers $\ulcorner 0 = 0 \urcorner$, $\ulcorner \overline{1} \urcorner$, and $\ulcorner \overline{2} \urcorner$. (2) Compute $e := \ulcorner v_0 = 0 \urcorner$, and determine what sentence is coded by $d(e)$.
- *Example:* Let $\alpha :\equiv (0 = 0)$ and $a := \ulcorner \alpha \urcorner$. Write down a 5-line formal derivation of $\alpha \to \alpha$ in the Hilbert system $\mathcal{H}_1$, encode it as a sequence number $p = \langle c_0, c_1, c_2, c_3, c_4 \rangle$, and verify explicitly that each line satisfies the primitive recursive checks $\mathrm{LogAx}$ or $\mathrm{MP}$ from Theorem 14.3.2.
- Complete Problems 14.3.1–14.3.6 in Section 14.3 Exercises.

## 14.4 Effectively Axiomatized Theories and the Proof Predicate

**Effectively Axiomatized Theories**
- Define effectively axiomatized and effectively axiomatizable $\mathcal{L}_A$-theories and connect this definition to the Church–Turing Thesis.
- State and prove Proposition 14.4.1 (primitive recursiveness of $\mathrm{Ax}_{\mathsf{Q}}$ and $\mathrm{Ax}_{\mathsf{PA}}$, including the Induction Axiom Schema).

**The Proof Relation, Provability Predicate, and Consistency Sentence**
- Define the formal proof relation $\mathrm{Prf}_T(p, x)$ and explain why Generalization requires no free-variable premise-dependency check for theories of closed sentences.
- State and prove Theorem 14.4.2 (recursiveness and strong $\Sigma_1$-representability of $\mathrm{Prf}_T$ in $\mathsf{Q}$, and the definitions and quantifier complexities of $\mathrm{Proof}_T(p, x)$, $\mathrm{Prov}_T(x)$, $\Box\varphi$, and $\mathrm{Con}(T)$).

**The Basic Provability Theorem and Derivability Condition D1**
- State and prove Theorem 14.4.3 (Derivability Condition D1, numeralwise refutation of non-proofs, standard truth characterization of $\mathrm{Prov}_T$ and $\mathrm{Con}(T)$ in $\mathfrak{N}$, and recursive enumerability of $\ulcorner \mathrm{Thm}(T) \urcorner$).
- Explain the conceptual gap between proving $\neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \varphi \urcorner})$ for every standard numeral $\overline{n}$ and proving $\neg\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$.

**Craig's Theorem (Craig's Trick)**
- State and prove Theorem 14.4.4 (Craig's Theorem / Craig's Trick).

**Worked Examples**
- *Example:* Analyze the exact quantifier complexity of $\mathrm{Prov}_{\mathsf{PA}}(x)$ and $\mathrm{Con}(\mathsf{PA})$ in the arithmetical hierarchy ($\Delta_0$, $\Sigma_1$, $\Pi_1$). What does this imply if $\mathsf{PA}$ were inconsistent?
- *Example:* Let $K \subseteq \mathbb{N}$ be the Halting Set characterized via Kleene's primitive recursive $T$-predicate by $n \in K \iff \exists y \in \mathbb{N} \, T_1(n, n, y)$, and consider $T_K := \{\overline{n} = \overline{n} \mid n \in K\}$. (1) Prove that $\mathrm{Ax}_{T_K}$ is recursively enumerable but not recursive. (2) Apply Craig's Trick explicitly to construct a logically equivalent theory $T_K^*$ whose axiom set $\mathrm{Ax}_{T_K^*}$ is primitive recursive, and explain clearly why deciding membership in $\mathrm{Ax}_{T_K^*}$ does not solve the Halting Problem.
- Complete Problems 14.4.1–14.4.6 in Section 14.4 Exercises.
