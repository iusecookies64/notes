# Chapter 12: Formal Arithmetic and Non-Standard Models

Throughout Parts II and III of this book, we worked *inside* the set-theoretic universe $\mathsf{ZFC}$ to construct our number systems from scratch. Beginning with the von Neumann ordinals $\omega = \{0, 1, 2, \dots\}$ in Chapter 4, we verified the second-order Peano axioms, established Dedekind's Recursion and Categoricity Theorems, proved the Fundamental Theorem of Arithmetic in Chapter 5, and progressively erected the entire tower $\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{R} \hookrightarrow \mathbb{C}$. In all of that work, $\mathbb{N}$ was a concrete mathematical object living inside set theory, and we reasoned about it freely using every set-theoretic tool at our disposal.

In this chapter, we execute a decisive change of perspective that initiates the final act of our journey toward Gödel's Incompleteness Theorems. Rather than *building* $\mathbb{N}$ inside a vast ambient universe of sets, we ask: **how much of arithmetic can be captured purely as a first-order theory in the lean symbolic language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$?** That shift from *semantic construction* to *formal axiomatization* unlocks the full power of first-order logic from Chapter 2—Hilbert derivations, Soundness, Gödel's Completeness Theorem, Compactness, and the Löwenheim–Skolem Theorems—while simultaneously exposing the profound limitations of first-order expressiveness.

We begin in **Section 12.1** with **Robinson Arithmetic** ($\mathsf{Q}$), a remarkably tiny, finitely axiomatized theory with *no induction axioms at all*. Despite its inability to prove even elementary universal laws such as $x + y = y + x$ (which we prove rigorously by building an explicit non-standard countermodel), $\mathsf{Q}$ already computes every closed arithmetical term and decides every quantifier-free truth about numerals. In **Section 12.2**, we restore induction in the only way first-order logic permits—as a countable **Induction Axiom Schema**—yielding **first-order Peano Arithmetic** ($\mathsf{PA}$), and we rigorously re-derive the core algebra, order theory, Strong Induction, Least Number Principle, and Euclidean Division inside $\mathsf{PA}$. In **Section 12.3**, we stratify arithmetical statements into the **Arithmetical Hierarchy** ($\Delta_0, \Sigma_n, \Pi_n$) and prove the landmark **$\Sigma_1$-Completeness Theorem**: every true existential statement with bounded verification is already provable in $\mathsf{Q}$—a result that will serve as a cornerstone for the representability theorems of Chapter 14 and Gödel's Theorems in Chapter 15. Finally, in **Section 12.4**, we unleash the Compactness Theorem to prove that $\mathsf{PA}$—and even the complete theory $\mathrm{Th}(\mathfrak{N})$ of all true first-order sentences of arithmetic—admits **non-standard models** of every infinite cardinality, culminating in a complete structural classification showing that every countable non-standard model of $\mathsf{PA}$ has the breathtaking order type $\omega + \mathbb{Z} \cdot \mathbb{Q}$.

---

# 12.1 The Language of Arithmetic and Robinson Arithmetic ($\mathsf{Q}$)

If you want to formalize arithmetic inside first-order logic (Chapter 2), the first choice you face is the choice of non-logical symbols. Remarkably, we do not need symbols for subtraction, division, exponentiation, primes, or factorials; a tiny five-symbol signature already suffices to express a vast expanse of number theory—and, as we will discover in Chapter 14, even the syntax and provability relations of formal logic itself.

## The Language $\mathcal{L}_A$, Numerals, and the Standard Structure

Let us fix our formal language and its intended interpretation once and for all.

> [!abstract] Definition: The Language of Arithmetic and the Standard Structure
> The **language of first-order arithmetic** is the first-order language with equality whose non-logical signature is
> $$
> \mathcal{L}_A = \{0, S, +, \cdot, <\},
> $$
> where:
> - $0$ is a constant symbol;
> - $S$ is a unary function symbol (intended as the successor operation);
> - $+$ and $\cdot$ are binary function symbols (written in infix notation);
> - $<$ is a binary relation symbol (written in infix notation).
>
> The **standard structure** (or **standard model**) of arithmetic is the $\mathcal{L}_A$-structure
> $$
> \mathfrak{N} = (\mathbb{N}, 0^{\mathfrak{N}}, S^{\mathfrak{N}}, +^{\mathfrak{N}}, \cdot^{\mathfrak{N}}, <^{\mathfrak{N}}),
> $$
> whose domain is $\mathbb{N} = \{0, 1, 2, \dots\} = \omega$, with $0^{\mathfrak{N}} = 0$, $S^{\mathfrak{N}}(n) = n + 1$, and $+^{\mathfrak{N}}, \cdot^{\mathfrak{N}}, <^{\mathfrak{N}}$ given by the usual addition, multiplication, and strict linear order on $\mathbb{N}$ constructed in Chapters 4 and 5.

We work throughout in the first-order Hilbert deductive system $\mathcal{H}_1$ of Chapter 2 (with primitive connectives $\neg, \to$, propositional axiom schemes (L1)–(L3), quantifier axiom schemes (Q1-logic)–(Q2-logic), equality axioms (E1)–(E4), and inference rules Modus Ponens and Generalization). Alongside the standard logical abbreviations $\lor, \land, \leftrightarrow, \exists$, we adopt the following arithmetical abbreviations for any $\mathcal{L}_A$-terms $t_1, t_2$:
$$
\begin{aligned}
t_1 \neq t_2 &:\equiv \neg(t_1 = t_2), \\
t_1 \le t_2 &:\equiv (t_1 < t_2 \lor t_1 = t_2), \\
t_1 > t_2 &:\equiv t_2 < t_1, \\
t_1 \ge t_2 &:\equiv t_2 \le t_1, \\
\bot &:\equiv (0 = S(0)).
\end{aligned}
$$
We also follow the usual precedence convention that $\cdot$ binds tighter than $+$, and both bind tighter than $=, <, \le$, so $x \cdot y + z = w$ abbreviates $((x \cdot y) + z) = w$.

Notice an important syntactic distinction that will become vital throughout Chapters 12–15: the number $3 \in \mathbb{N}$ is a mathematical object (an element of the domain of $\mathfrak{N}$), whereas the formal language $\mathcal{L}_A$ has only *one* constant symbol, $0$. How, then, do we name an arbitrary natural number $n \in \mathbb{N}$ inside $\mathcal{L}_A$? We build its **canonical numeral** by applying the successor symbol $n$ times to $0$.

> [!abstract] Definition: Canonical Numerals
> For each natural number $n \in \mathbb{N}$, the **numeral** $\overline{n}$ is the closed $\mathcal{L}_A$-term defined recursively in the metalanguage by
> $$
> \overline{0} := 0, \qquad \overline{n+1} := S(\overline{n}).
> $$

Thus $\overline{0}$ is $0$, $\overline{1}$ is $S(0)$, $\overline{2}$ is $S(S(0))$, and in general $\overline{n}$ is $S(S(\cdots S(0)\cdots))$ with $n$ occurrences of $S$. A straightforward metalevel induction on $n \in \mathbb{N}$ verifies that the interpretation of $\overline{n}$ in the standard model is precisely $n$:
$$
\overline{n}^{\mathfrak{N}} = n \qquad \text{for every } n \in \mathbb{N}.
$$
In a non-standard structure $\mathcal{M}$, however, $\overline{n}^{\mathcal{M}}$ simply denotes the element obtained by starting at $0^{\mathcal{M}}$ and applying $S^{\mathcal{M}}$ exactly $n$ times—and, as we are about to see, there may be elements of $M$ that are not equal to $\overline{n}^{\mathcal{M}}$ for *any* $n \in \mathbb{N}$!

## The Axioms of Robinson Arithmetic ($\mathsf{Q}$)

Before introducing any form of mathematical induction, let us ask a minimalist question: *what is the bare minimum set of axioms needed to describe how $0, S, +, \cdot$, and $<$ behave on concrete numerals?* In 1950, Raphael M. Robinson isolated an astonishingly weak, finite list of axioms that omits induction altogether yet turns out to be strong enough to drive Gödel's Incompleteness Theorems and Church's Undecidability Theorem.

> [!abstract] Definition: Robinson Arithmetic ($\mathsf{Q}$)
> **Robinson Arithmetic**, denoted $\mathsf{Q}$, is the first-order $\mathcal{L}_A$-theory axiomatized by the following ten sentences:
> - **(Q1)** $\forall x \, (S(x) \neq 0)$
> - **(Q2)** $\forall x \forall y \, (S(x) = S(y) \to x = y)$
> - **(Q3)** $\forall x \, (x \neq 0 \to \exists y \, (x = S(y)))$
> - **(Q4)** $\forall x \, (x + 0 = x)$
> - **(Q5)** $\forall x \forall y \, (x + S(y) = S(x + y))$
> - **(Q6)** $\forall x \, (x \cdot 0 = 0)$
> - **(Q7)** $\forall x \forall y \, (x \cdot S(y) = (x \cdot y) + x)$
> - **(Q8)** $\forall x \, \neg(x < 0)$
> - **(Q9)** $\forall x \forall y \, (x < S(y) \leftrightarrow (x < y \lor x = y))$
> - **(Q10)** $\forall x \forall y \, (x < y \lor x = y \lor y < x)$

Let us unpack what each group of axioms says. Axioms (Q1) and (Q2) are the familiar first-order Peano postulates for successor: $0$ is not a successor, and $S$ is injective. Why is (Q3)—stating that every nonzero element has a predecessor—included here, when in Chapter 4 we *proved* it by induction? Precisely because $\mathsf{Q}$ has *no induction*! Without (Q3), we could take $\mathbb{N}$ together with a new disconnected copy of $\mathbb{N}$ whose bottom element is nonzero yet has no predecessor. Axioms (Q4)–(Q5) and (Q6)–(Q7) are the exact recursive defining equations for addition and multiplication from Chapter 5. Finally, (Q8)–(Q9) recursively characterize the strict order below every successor, while (Q10) asserts **trichotomy** (any two elements are comparable).

> [!warning] Distinguishing (Q1)–(Q2) from Chapter 2's Quantifier Axioms
> Do not confuse the arithmetic axioms **(Q1)–(Q10)** of Robinson Arithmetic $\mathsf{Q}$ with the first-order quantifier axiom schemes **(Q1-logic)** and **(Q2-logic)** of our Hilbert calculus $\mathcal{H}_1$ from Chapter 2. Whenever we invoke the logical quantifier axioms in a derivation, we refer to them explicitly as (Q1-logic) and (Q2-logic); the labels (Q1)–(Q10) always refer to the ten non-logical axioms of $\mathsf{Q}$.

Two immediate metamathematical properties of $\mathsf{Q}$ deserve emphasis. First, $\mathsf{Q}$ is **finitely axiomatized**: it consists of literally ten sentences (so we can even conjoin them into a single sentence $\bigwedge_{i=1}^{10} \text{(Q}i\text{)}$, a fact that will be decisive when we prove the undecidability of first-order logic in Chapter 15). Second, $\mathsf{Q}$ is **sound** with respect to the standard model: by the properties of $\mathbb{N}$ established in Chapters 4 and 5, every axiom (Q1)–(Q10) holds in $\mathfrak{N}$, so $\mathfrak{N} \models \mathsf{Q}$. By the Soundness Theorem for first-order logic (Chapter 2), $\mathsf{Q}$ is consistent and every $\mathcal{L}_A$-sentence provable in $\mathsf{Q}$ is true in $\mathfrak{N}$.

## Numeral Correctness in $\mathsf{Q}$

Despite lacking induction, $\mathsf{Q}$ is completely infallible whenever it deals with *concrete numerals*. Note carefully how the next proof works: we cannot use formal induction *inside* $\mathsf{Q}$, because $\mathsf{Q}$ has no induction axioms; instead, we use ordinary mathematical induction *in the metalanguage* on the natural numbers $m, n \in \mathbb{N}$ to show that for each fixed choice of $m$ and $n$, a finite $\mathsf{Q}$-derivation exists!

> [!theorem] Theorem 12.1.1 (Numeral Correctness Theorem)
> For all natural numbers $m, n \in \mathbb{N}$ and every closed $\mathcal{L}_A$-term $t$, the following hold:
> - **(a)** $\mathsf{Q} \vdash \overline{m} + \overline{n} = \overline{m+n}$.
> - **(b)** $\mathsf{Q} \vdash \overline{m} \cdot \overline{n} = \overline{mn}$.
> - **(c)** $\mathsf{Q} \vdash t = \overline{t^{\mathfrak{N}}}$.
> - **(d)** If $m \neq n$, then $\mathsf{Q} \vdash \overline{m} \neq \overline{n}$.
> - **(e) (Bounded Quantifier Lemma)** $\mathsf{Q} \vdash \forall x \, \neg(x < \overline{0})$, and for every $n \ge 1$,
>   $$
>   \mathsf{Q} \vdash \forall x \, \big(x < \overline{n} \leftrightarrow (x = \overline{0} \lor x = \overline{1} \lor \dots \lor x = \overline{n-1})\big).
>   $$
>   Consequently, for every $n \in \mathbb{N}$,
>   $$
>   \mathsf{Q} \vdash \forall x \, \big(x \le \overline{n} \leftrightarrow (x = \overline{0} \lor x = \overline{1} \lor \dots \lor x = \overline{n})\big).
>   $$
> - **(f)** If $m < n$, then $\mathsf{Q} \vdash \overline{m} < \overline{n}$; if $m \ge n$, then $\mathsf{Q} \vdash \neg(\overline{m} < \overline{n})$.

**Proof:**
We establish each part in turn by metalevel induction, invoking the axioms of $\mathsf{Q}$ together with the Hilbert calculus $\mathcal{H}_1$ and equality axioms (E1)–(E4) from Chapter 2.

**(a)** Fix an arbitrary $m \in \mathbb{N}$ and proceed by metalevel induction on $n \in \mathbb{N}$.
- *Base case ($n = 0$):* Instantiating (Q4) at the closed term $\overline{m}$ via (Q1-logic) yields $\mathsf{Q} \vdash \overline{m} + \overline{0} = \overline{m}$. Since $m + 0 = m$, the term $\overline{m}$ is syntactically identical to $\overline{m+0}$, so $\mathsf{Q} \vdash \overline{m} + \overline{0} = \overline{m+0}$.
- *Inductive step:* Assume $\mathsf{Q} \vdash \overline{m} + \overline{n} = \overline{m+n}$. Instantiating (Q5) at $\overline{m}$ and $\overline{n}$ yields
  $$
  \mathsf{Q} \vdash \overline{m} + S(\overline{n}) = S(\overline{m} + \overline{n}).
  $$
  By the inductive hypothesis and congruence (E4) for the unary function symbol $S$, we obtain
  $$
  \mathsf{Q} \vdash S(\overline{m} + \overline{n}) = S(\overline{m+n}).
  $$
  By transitivity of equality (E3), $\mathsf{Q} \vdash \overline{m} + S(\overline{n}) = S(\overline{m+n})$. Since $\overline{n+1} \equiv S(\overline{n})$ and $\overline{m+(n+1)} \equiv \overline{(m+n)+1} \equiv S(\overline{m+n})$, this says precisely $\mathsf{Q} \vdash \overline{m} + \overline{n+1} = \overline{m+(n+1)}$.

**(b)** Fix an arbitrary $m \in \mathbb{N}$ and proceed by metalevel induction on $n \in \mathbb{N}$.
- *Base case ($n = 0$):* Instantiating (Q6) at $\overline{m}$ gives $\mathsf{Q} \vdash \overline{m} \cdot \overline{0} = \overline{0} \equiv \overline{m \cdot 0}$.
- *Inductive step:* Assume $\mathsf{Q} \vdash \overline{m} \cdot \overline{n} = \overline{mn}$. Instantiating (Q7) at $\overline{m}$ and $\overline{n}$ yields
  $$
  \mathsf{Q} \vdash \overline{m} \cdot S(\overline{n}) = (\overline{m} \cdot \overline{n}) + \overline{m}.
  $$
  By the inductive hypothesis and congruence (E4) for $+$, we have
  $$
  \mathsf{Q} \vdash (\overline{m} \cdot \overline{n}) + \overline{m} = \overline{mn} + \overline{m}.
  $$
  Applying part (a) to the pair $(mn, m)$ gives $\mathsf{Q} \vdash \overline{mn} + \overline{m} = \overline{mn + m} \equiv \overline{m(n+1)}$. Chaining these equalities by (E3) yields $\mathsf{Q} \vdash \overline{m} \cdot \overline{n+1} = \overline{m(n+1)}$.

**(c)** We proceed by structural induction on closed $\mathcal{L}_A$-terms $t$.
- If $t \equiv 0$, then $t^{\mathfrak{N}} = 0$ and $\overline{0} \equiv 0$, so $\mathsf{Q} \vdash 0 = 0$ by (E1).
- If $t \equiv S(u)$ for a closed term $u$, then by the inductive hypothesis $\mathsf{Q} \vdash u = \overline{u^{\mathfrak{N}}}$. By (E4) for $S$, $\mathsf{Q} \vdash S(u) = S(\overline{u^{\mathfrak{N}}}) \equiv \overline{u^{\mathfrak{N}} + 1} \equiv \overline{t^{\mathfrak{N}}}$.
- If $t \equiv u + v$ for closed terms $u, v$, let $m = u^{\mathfrak{N}}$ and $n = v^{\mathfrak{N}}$. By the inductive hypothesis, $\mathsf{Q} \vdash u = \overline{m}$ and $\mathsf{Q} \vdash v = \overline{n}$. By (E4) for $+$, $\mathsf{Q} \vdash u + v = \overline{m} + \overline{n}$, and by part (a), $\mathsf{Q} \vdash \overline{m} + \overline{n} = \overline{m+n} \equiv \overline{t^{\mathfrak{N}}}$. Transitivity (E3) gives $\mathsf{Q} \vdash t = \overline{t^{\mathfrak{N}}}$.
- If $t \equiv u \cdot v$, the identical argument using part (b) in place of part (a) yields $\mathsf{Q} \vdash t = \overline{t^{\mathfrak{N}}}$.

**(d)** We proceed by metalevel induction on $m \in \mathbb{N}$ to prove the statement $\forall n \in \mathbb{N} \, (m \neq n \implies \mathsf{Q} \vdash \overline{m} \neq \overline{n})$.
- *Base case ($m = 0$):* If $n \neq 0$, write $n = k + 1$ with $k \in \mathbb{N}$. Instantiating (Q1) at $\overline{k}$ gives $\mathsf{Q} \vdash S(\overline{k}) \neq \overline{0}$, i.e., $\mathsf{Q} \vdash \overline{n} \neq \overline{0}$. By symmetry of equality (E2) and contraposition, $\mathsf{Q} \vdash \overline{0} \neq \overline{n}$.
- *Inductive step:* Assume the claim holds for $m$ (for all $n \in \mathbb{N}$), and let $n \in \mathbb{N}$ satisfy $m + 1 \neq n$. If $n = 0$, instantiating (Q1) at $\overline{m}$ directly gives $\mathsf{Q} \vdash S(\overline{m}) \neq \overline{0}$, i.e., $\mathsf{Q} \vdash \overline{m+1} \neq \overline{0}$. If $n = k + 1$, then $m \neq k$, so the inductive hypothesis yields $\mathsf{Q} \vdash \overline{m} \neq \overline{k}$. Instantiating (Q2) at $\overline{m}, \overline{k}$ gives $\mathsf{Q} \vdash S(\overline{m}) = S(\overline{k}) \to \overline{m} = \overline{k}$; taking the contrapositive and applying Modus Ponens yields $\mathsf{Q} \vdash S(\overline{m}) \neq S(\overline{k})$, i.e., $\mathsf{Q} \vdash \overline{m+1} \neq \overline{n}$.

**(e)** The assertion $\mathsf{Q} \vdash \forall x \, \neg(x < \overline{0})$ is literally axiom (Q8). For the strict inequality equivalence, we proceed by metalevel induction on $n \ge 1$.
- *Base case ($n = 1$):* Instantiating (Q9) at $y = \overline{0}$ yields
  $$
  \mathsf{Q} \vdash \forall x \, \big(x < \overline{1} \leftrightarrow (x < \overline{0} \lor x = \overline{0})\big).
  $$
  Since $\mathsf{Q} \vdash \forall x \, \neg(x < \overline{0})$ by (Q8), propositional reasoning inside $\mathcal{H}_1$ eliminates the false disjunct $x < \overline{0}$, giving $\mathsf{Q} \vdash \forall x \, (x < \overline{1} \leftrightarrow x = \overline{0})$.
- *Inductive step:* Assume the equivalence holds for $n \ge 1$. Instantiating (Q9) at $y = \overline{n}$ yields
  $$
  \mathsf{Q} \vdash \forall x \, \big(x < \overline{n+1} \leftrightarrow (x < \overline{n} \lor x = \overline{n})\big).
  $$
  Substituting the inductive hypothesis for $x < \overline{n}$ via propositional equivalence yields
  $$
  \mathsf{Q} \vdash \forall x \, \big(x < \overline{n+1} \leftrightarrow (x = \overline{0} \lor x = \overline{1} \lor \dots \lor x = \overline{n-1} \lor x = \overline{n})\big).
  $$

For the $\le$ corollary, recall that $x \le \overline{n}$ abbreviates $x < \overline{n} \lor x = \overline{n}$. When $n = 0$, axiom (Q8) eliminates $x < \overline{0}$ to give $\mathsf{Q} \vdash \forall x \, (x \le \overline{0} \leftrightarrow x = \overline{0})$. When $n \ge 1$, replacing $x < \overline{n}$ using the strict equivalence immediately yields $\mathsf{Q} \vdash \forall x \, (x \le \overline{n} \leftrightarrow (x = \overline{0} \lor \dots \lor x = \overline{n}))$.

**(f)** Suppose first that $m < n$. Then $n \ge 1$ and $m \in \{0, 1, \dots, n-1\}$. Instantiating part (e) at $x = \overline{m}$ gives
$$
\mathsf{Q} \vdash \overline{m} < \overline{n} \leftrightarrow (\overline{m} = \overline{0} \lor \dots \lor \overline{m} = \overline{m} \lor \dots \lor \overline{m} = \overline{n-1}).
$$
Since $\mathsf{Q} \vdash \overline{m} = \overline{m}$ by (E1), the right-hand disjunction is provable in $\mathsf{Q}$, whence $\mathsf{Q} \vdash \overline{m} < \overline{n}$.

Suppose now that $m \ge n$. If $n = 0$, instantiating (Q8) at $\overline{m}$ directly yields $\mathsf{Q} \vdash \neg(\overline{m} < \overline{0})$. If $n \ge 1$, then $m \neq k$ for every $k \in \{0, \dots, n-1\}$. By part (d), $\mathsf{Q} \vdash \overline{m} \neq \overline{k}$ for each such $k$, so propositional logic gives
$$
\mathsf{Q} \vdash \neg(\overline{m} = \overline{0} \lor \overline{m} = \overline{1} \lor \dots \lor \overline{m} = \overline{n-1}).
$$
Instantiating part (e) at $x = \overline{m}$ and taking the contrapositive yields $\mathsf{Q} \vdash \neg(\overline{m} < \overline{n})$. $\blacksquare$

Pause for a moment to admire part (e), the **Bounded Quantifier Lemma**: even though $\mathsf{Q}$ knows almost nothing about arbitrary elements $x$, it *does* know that the only elements strictly below a concrete numeral $\overline{n}$ are the numerals $\overline{0}, \overline{1}, \dots, \overline{n-1}$! This single lemma will be the decisive gear behind $\Delta_0$-Completeness in Section 12.3 and the Initial Segment Theorem in Section 12.4.

> [!example] Example: A Purely Induction-Free Derivation of $\overline{2} \cdot \overline{2} = \overline{4}$ in $\mathsf{Q}$
> Write out a complete, explicit derivation inside $\mathsf{Q}$ of the sentence $\overline{2} \cdot \overline{2} = \overline{4}$, justifying every line solely by axioms (Q4)–(Q7) and equality axioms (E1)–(E4) without using any form of induction.

**Solution:**
Recall that $\overline{0} \equiv 0$, $\overline{1} \equiv S(0)$, $\overline{2} \equiv S(S(0))$, $\overline{3} \equiv S(S(S(0)))$, and $\overline{4} \equiv S(S(S(S(0))))$. We first expand the multiplication $\overline{2} \cdot \overline{2}$ down to repeated additions using (Q7) and (Q6), and then evaluate each addition using (Q5) and (Q4):
$$
\begin{aligned}
\overline{2} \cdot \overline{2} &= \overline{2} \cdot S(\overline{1}) = (\overline{2} \cdot \overline{1}) + \overline{2} && \text{by (Q7) at } \overline{2}, \overline{1} \\
&= ((\overline{2} \cdot \overline{0}) + \overline{2}) + \overline{2} && \text{by (Q7) at } \overline{2}, \overline{0} \text{ and (E4)} \\
&= (\overline{0} + \overline{2}) + \overline{2} && \text{by (Q6) at } \overline{2} \text{ and (E4)}.
\end{aligned}
$$
Notice something revealing in that third line: we now face $\overline{0} + \overline{2}$, and we are *not* allowed to invoke $\forall x \, (0 + x = x)$ because $\mathsf{Q}$ does not have it! Instead, we unwind the *right* summand $\overline{2} \equiv S(S(0))$ step by step using (Q5) and (Q4):
$$
\begin{aligned}
\overline{0} + \overline{2} &= \overline{0} + S(\overline{1}) = S(\overline{0} + \overline{1}) && \text{by (Q5) at } \overline{0}, \overline{1} \\
&= S(\overline{0} + S(\overline{0})) = S(S(\overline{0} + \overline{0})) && \text{by (Q5) at } \overline{0}, \overline{0} \text{ and (E4)} \\
&= S(S(\overline{0})) \equiv \overline{2} && \text{by (Q4) at } \overline{0} \text{ and (E4)}.
\end{aligned}
$$
Substituting $\overline{0} + \overline{2} = \overline{2}$ back into our expression via (E4) gives $\overline{2} \cdot \overline{2} = \overline{2} + \overline{2}$. Unwinding the right summand once more yields:
$$
\begin{aligned}
\overline{2} + \overline{2} &= \overline{2} + S(\overline{1}) = S(\overline{2} + \overline{1}) && \text{by (Q5) at } \overline{2}, \overline{1} \\
&= S(\overline{2} + S(\overline{0})) = S(S(\overline{2} + \overline{0})) && \text{by (Q5) at } \overline{2}, \overline{0} \text{ and (E4)} \\
&= S(S(\overline{2})) \equiv \overline{4} && \text{by (Q4) at } \overline{2} \text{ and (E4)}.
\end{aligned}
$$
Chaining the equalities by transitivity (E3) produces a completely finite, induction-free proof of $\mathsf{Q} \vdash \overline{2} \cdot \overline{2} = \overline{4}$. $\blacksquare$

## The Dramatic Weakness of $\mathsf{Q}$: An Explicit Non-Standard Countermodel

In the worked example above, we proved $\overline{0} + \overline{2} = \overline{2}$ in $\mathsf{Q}$, and Theorem 12.1.1(a) guarantees that $\mathsf{Q} \vdash \overline{0} + \overline{n} = \overline{n}$ for *every* natural number $n \in \mathbb{N}$. Similarly, $\mathsf{Q} \vdash \overline{m} + \overline{n} = \overline{n} + \overline{m}$ for every pair $m, n \in \mathbb{N}$ (both equal $\overline{m+n}$). You might therefore wonder: can $\mathsf{Q}$ prove the universal generalizations $\forall x \, (0 + x = x)$ or $\forall x \forall y \, (x + y = y + x)$?

The answer is a resounding **no**, and by the Soundness Theorem of Chapter 2, the cleanest way to prove that a theory *cannot* derive a sentence $\sigma$ is to exhibit a model of the theory in which $\sigma$ is false. Let us construct a concrete, bizarre **non-standard model** $\mathfrak{M}$ of $\mathsf{Q}$ by adjoining two "infinite fixed points" $a$ and $b$ to $\mathbb{N}$.

> [!theorem] Theorem 12.1.2 (Non-Standard Countermodel of $\mathsf{Q}$)
> There exists an $\mathcal{L}_A$-structure $\mathfrak{M}$ with domain $M = \mathbb{N} \cup \{a, b\}$ (where $a, b$ are two distinct elements not in $\mathbb{N}$) such that $\mathfrak{M} \models \mathsf{Q}$, yet all of the following true sentences of $\mathfrak{N}$ fail in $\mathfrak{M}$:
> 1. $\forall x \, (x \neq S(x))$;
> 2. $\forall x \, (0 + x = x)$;
> 3. $\forall x \forall y \, (x + y = y + x)$;
> 4. $\forall x \, \neg(x < x)$.
>
> Consequently, none of these four sentences is provable in $\mathsf{Q}$.

**Proof:**
Let $M = \mathbb{N} \cup \{a, b\}$ with $a \neq b$ and $a, b \notin \mathbb{N}$. We define the interpretations of the five symbols of $\mathcal{L}_A$ on $M$ as follows (writing $0, S, +, \cdot, <$ for their interpretations in $\mathfrak{M}$ when context is clear, and reserving $n, m$ for elements of $\mathbb{N}$):

1. **Constant:** $0^{\mathfrak{M}} := 0$.
2. **Successor:** $S(n) := n + 1$ for $n \in \mathbb{N}$, while $S(a) := a$ and $S(b) := b$.
3. **Addition:**
   - $m + n$ is standard addition for $m, n \in \mathbb{N}$;
   - $a + n := a$ and $b + n := b$ for all $n \in \mathbb{N}$;
   - $x + a := b$ and $x + b := a$ for **all** $x \in M$.
4. **Multiplication:**
   - $m \cdot n$ is standard multiplication for $m, n \in \mathbb{N}$;
   - $0 \cdot a := 0$ and $0 \cdot b := 0$;
   - $m \cdot a := a$ and $m \cdot b := b$ for all $m \in \mathbb{N}^+$;
   - $a \cdot 0 := 0$, and $a \cdot y := b$ for all $y \in M \setminus \{0\}$;
   - $b \cdot 0 := 0$, and $b \cdot y := a$ for all $y \in M \setminus \{0\}$.
5. **Order:** $x <^{\mathfrak{M}} y$ holds if and only if one of the following four mutually exclusive conditions is met:
   - $x, y \in \mathbb{N}$ and $x <_{\mathbb{N}} y$;
   - $x \in \mathbb{N}$ and $y \in \{a, b\}$;
   - $x = a$ and $y \in \{a, b\}$;
   - $x = b$ and $y = b$.

(Intuitively, $<^{\mathfrak{M}}$ arranges $0 < 1 < 2 < \dots < a < b$, *together with* the two self-loops $a <^{\mathfrak{M}} a$ and $b <^{\mathfrak{M}} b$—which, as we will see in checking (Q9), are mathematically forced by $S(a) = a$ and $S(b) = b$!)

We now verify every single axiom (Q1)–(Q10) in $\mathfrak{M}$ with complete rigor:

- **(Q1) $\forall x \, (S(x) \neq 0)$:** For $n \in \mathbb{N}$, $S(n) = n + 1 \neq 0$; also $S(a) = a \neq 0$ and $S(b) = b \neq 0$.
- **(Q2) $\forall x \forall y \, (S(x) = S(y) \to x = y)$:** On $\mathbb{N}$, $S$ maps $\mathbb{N}$ injectively into $\mathbb{N}^+$. Meanwhile $S(a) = a$ and $S(b) = b$ are distinct elements outside $\mathbb{N}^+$. Hence $S$ is globally injective on $M$.
- **(Q3) $\forall x \, (x \neq 0 \to \exists y \, (x = S(y)))$:** If $x = n + 1 \in \mathbb{N}^+$, then $x = S(n)$. If $x = a$, then $x = S(a)$. If $x = b$, then $x = S(b)$.
- **(Q4) $\forall x \, (x + 0 = x)$:** For $n \in \mathbb{N}$, $n + 0 = n$; by definition, $a + 0 = a$ and $b + 0 = b$.
- **(Q5) $\forall x \forall y \, (x + S(y) = S(x + y))$:** We check all cases for $y \in M$:
  - If $y = n \in \mathbb{N}$: for $x = m \in \mathbb{N}$, $m + S(n) = m + (n + 1) = (m + n) + 1 = S(m + n)$; for $x = a$, $a + S(n) = a = S(a) = S(a + n)$; for $x = b$, $b + S(n) = b = S(b) = S(b + n)$.
  - If $y = a$: for *every* $x \in M$, $x + S(a) = x + a = b = S(b) = S(x + a)$.
  - If $y = b$: for *every* $x \in M$, $x + S(b) = x + b = a = S(a) = S(x + b)$.
- **(Q6) $\forall x \, (x \cdot 0 = 0)$:** For $n \in \mathbb{N}$, $n \cdot 0 = 0$; by definition, $a \cdot 0 = 0$ and $b \cdot 0 = 0$.
- **(Q7) $\forall x \forall y \, (x \cdot S(y) = (x \cdot y) + x)$:** We check all four cases for $x \in M$:
  - *Case $x = 0$:* For $y \in \mathbb{N}$, $0 \cdot S(y) = 0 = 0 + 0 = (0 \cdot y) + 0$. For $y \in \{a, b\}$, $0 \cdot S(y) = 0 \cdot y = 0 = 0 + 0 = (0 \cdot y) + 0$.
  - *Case $x = m \in \mathbb{N}^+$:* For $y = n \in \mathbb{N}$, $m \cdot S(n) = m(n + 1) = mn + m = (m \cdot n) + m$. For $y = a$, $m \cdot S(a) = m \cdot a = a = a + m = (m \cdot a) + m$. For $y = b$, $m \cdot S(b) = m \cdot b = b = b + m = (m \cdot b) + m$.
  - *Case $x = a$:* Notice that for *every* $y \in M$, we have $S(y) \neq 0$ by (Q1), so the left-hand side is $a \cdot S(y) = b$. On the right-hand side, regardless of what $a \cdot y$ equals, our addition rule gives $(a \cdot y) + a = b$! Thus both sides equal $b$.
  - *Case $x = b$:* Symmetrically, $S(y) \neq 0$ implies $b \cdot S(y) = a$, while $(b \cdot y) + b = a$ for all $y \in M$. Both sides equal $a$.
- **(Q8) $\forall x \, \neg(x < 0)$:** None of the four defining clauses of $<^{\mathfrak{M}}$ can hold when $y = 0$, because no $n \in \mathbb{N}$ satisfies $n <_{\mathbb{N}} 0$ and $0 \notin \{a, b\}$.
- **(Q9) $\forall x \forall y \, (x < S(y) \leftrightarrow (x < y \lor x = y))$:** We check all cases for $y \in M$:
  - If $y = n \in \mathbb{N}$ (so $S(y) = n + 1 \in \mathbb{N}$): for $x = m \in \mathbb{N}$, this is the standard equivalence $m <_{\mathbb{N}} n + 1 \iff (m <_{\mathbb{N}} n \lor m = n)$. For $x \in \{a, b\}$, both $x <^{\mathfrak{M}} n + 1$ and $(x <^{\mathfrak{M}} n \lor x = n)$ are false.
  - If $y = a$ (so $S(y) = a$): we must check $x <^{\mathfrak{M}} a \iff (x <^{\mathfrak{M}} a \lor x = a)$. If $x = a$, both sides are true because $a <^{\mathfrak{M}} a$ holds by clause 3. If $x \neq a$, the disjunct $x = a$ is false, so the equivalence reduces to the tautology $x <^{\mathfrak{M}} a \iff x <^{\mathfrak{M}} a$.
  - If $y = b$ (so $S(y) = b$): identically, for $x = b$ both sides are true since $b <^{\mathfrak{M}} b$ holds by clause 4, and for $x \neq b$ the equivalence is tautological.
- **(Q10) $\forall x \forall y \, (x < y \lor x = y \lor y < x)$:** For $x, y \in \mathbb{N}$, trichotomy holds in $\mathbb{N}$. If one element lies in $\mathbb{N}$ and the other in $\{a, b\}$, clause 2 ensures the standard element is $<^{\mathfrak{M}}$ the non-standard one. If $x = y$, the middle disjunct holds. Finally, if $\{x, y\} = \{a, b\}$, clause 3 gives $a <^{\mathfrak{M}} b$.

Thus $\mathfrak{M} \models \mathsf{Q}$. Yet inside $\mathfrak{M}$, we observe:
1. $S^{\mathfrak{M}}(a) = a$, refuting $\forall x \, (x \neq S(x))$;
2. $0 +^{\mathfrak{M}} a = b \neq a$, refuting $\forall x \, (0 + x = x)$;
3. $a +^{\mathfrak{M}} 0 = a \neq b = 0 +^{\mathfrak{M}} a$ (and also $a +^{\mathfrak{M}} b = a \neq b = b +^{\mathfrak{M}} a$), refuting $\forall x \forall y \, (x + y = y + x)$;
4. $a <^{\mathfrak{M}} a$, refuting $\forall x \, \neg(x < x)$.

By the Soundness Theorem of first-order logic, none of these four sentences is derivable from $\mathsf{Q}$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 12.1 - Two Fixed Points in a Model of $\mathsf{Q}$
> *Follow the successor arrows from $0$ and compare them with the loops at $a$ and $b$. On these two points, $x \mapsto x + 0$ fixes each point while $x \mapsto 0 + x$ swaps them.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch12 - Formal Arithmetic and Non-Standard Models/fig_12_1_fixed_points/fig_12_1_fixed_points.webp`

Notice why we needed *two* non-standard elements $a$ and $b$ in $\mathfrak{M}$: if you tried to add only a single element $\infty$ with $S(\infty) = \infty$, then (Q5) would force $x + \infty = \infty$ for all $x$, and (Q4)–(Q5) would force $\infty + n = \infty$ for all $n \in \mathbb{N}$, making addition *commutative*! Having two fixed points $a$ and $b$ gave us the elbow room to flip $x + a = b$ and $x + b = a$, shattering commutativity and $0 + x = x$ in a single stroke.

> [!example] Example: "Cheap Incompleteness" of $\mathsf{Q}$
> Recall from Chapter 2 that a consistent theory $T$ is **complete** if for every sentence $\sigma$ of its language, either $T \vdash \sigma$ or $T \vdash \neg\sigma$. Prove that $\mathsf{Q}$ is incomplete by exhibiting a sentence $\sigma$ such that $\mathsf{Q} \nvdash \sigma$ and $\mathsf{Q} \nvdash \neg\sigma$, and explain why this is *not* yet Gödel's Incompleteness Theorem.

**Solution:**
Take $\sigma$ to be the sentence $\forall x \forall y \, (x + y = y + x)$ asserting commutativity of addition.
- On the one hand, we have $\mathfrak{N} \models \mathsf{Q}$ and $\mathfrak{N} \models \sigma$. By the Soundness Theorem of Chapter 2, $\mathsf{Q} \nvdash \neg\sigma$ (otherwise $\mathfrak{N}$ would satisfy $\neg\sigma$, contradiction).
- On the other hand, by Theorem 12.1.2, the structure $\mathfrak{M}$ satisfies $\mathfrak{M} \models \mathsf{Q}$ and $\mathfrak{M} \models \neg\sigma$. By Soundness again, $\mathsf{Q} \nvdash \sigma$.

Therefore $\sigma$ is **independent** of $\mathsf{Q}$: $\mathsf{Q}$ neither proves nor refutes commutativity of addition, so $\mathsf{Q}$ is incomplete.

Why does this fall miles short of Gödel's First Incompleteness Theorem (Chapter 15)? Because the incompleteness of $\mathsf{Q}$ is *curable* for this sentence: we deliberately left out mathematical induction! As we are about to verify in Section 12.2, adding the Induction Schema to $\mathsf{Q}$ yields $\mathsf{PA}$, which effortlessly proves $\forall x \forall y \, (x + y = y + x)$ and all other standard algebraic laws. Gödel's astonishing theorem in Chapter 15 shows that incompleteness is *incurable*: **no** consistent, effectively axiomatized extension of $\mathsf{Q}$—no matter how many induction schemas, set-theoretic axioms, or new principles you throw at it—can ever be complete! $\blacksquare$

## 12.1 Exercises

### Problem 12.1.1: Zero-Divisors and Unique Predecessors in $\mathsf{Q}$

> [!abstract] Problem Statement
> Prove directly inside Robinson Arithmetic $\mathsf{Q}$ (using only axioms (Q1)–(Q10) and first-order logic with equality, with no induction) each of the following sentences:
> 1. $\forall x \forall y \, (x + y = 0 \to (x = 0 \land y = 0))$;
> 2. $\forall x \forall y \, (x \cdot y = 0 \to (x = 0 \lor y = 0))$;
> 3. $\forall x \, (x \neq 0 \to \exists! y \, (x = S(y)))$.

### Problem 12.1.2: Further Algebraic Failures in $\mathfrak{M}$

> [!abstract] Problem Statement
> Let $\mathfrak{M}$ be the non-standard model of $\mathsf{Q}$ on $M = \mathbb{N} \cup \{a, b\}$ constructed in Theorem 12.1.2. Determine which of the following sentences hold in $\mathfrak{M}$ and which fail in $\mathfrak{M}$ (justifying each answer with a proof or an explicit counterexample in $M$):
> 1. $\forall x \forall y \forall z \, ((x + y) + z = x + (y + z))$ (associativity of $+$);
> 2. $\forall x \, (x \cdot \overline{1} = x)$;
> 3. $\forall x \forall y \, (x \cdot y = y \cdot x)$ (commutativity of $\cdot$);
> 4. $\forall x \, (0 \cdot x = 0)$;
> 5. $\forall x \forall y \forall z \, ((x < y \land y < z) \to x < z)$ (transitivity of $<$).

### Problem 12.1.3: Refuting $\forall x \, (0 \cdot x = 0)$ in $\mathsf{Q}$

> [!abstract] Problem Statement
> Construct an $\mathcal{L}_A$-structure $\mathfrak{M}_\infty$ on the domain $M_\infty = \mathbb{N} \cup \{\infty\}$ (where $\infty \notin \mathbb{N}$) such that $\mathfrak{M}_\infty \models \mathsf{Q}$ and $\mathfrak{M}_\infty \models \forall x \forall y \, (x + y = y + x)$, yet $\mathfrak{M}_\infty \not\models \forall x \, (0 \cdot x = 0)$. Verify every axiom (Q1)–(Q10) in $\mathfrak{M}_\infty$ and conclude that $\mathsf{Q} \nvdash \forall x \, (0 \cdot x = 0)$.

### Problem 12.1.4: Independence of Trichotomy (Q10) from (Q1)–(Q9)

> [!abstract] Problem Statement
> Let $\mathsf{Q}^-$ denote the theory consisting of axioms (Q1)–(Q9) of $\mathsf{Q}$ (omitting (Q10)). Construct an explicit $\mathcal{L}_A$-structure satisfying all axioms of $\mathsf{Q}^-$ in which (Q10) fails, thereby proving that $\mathsf{Q}^- \nvdash \text{(Q10)}$.

### Problem 12.1.5: Uniform Numeral Identities in $\mathsf{Q}$

> [!abstract] Problem Statement
> Let $S^n(x)$ denote the $\mathcal{L}_A$-term obtained by applying $S$ to $x$ exactly $n$ times (so $S^0(x) \equiv x$ and $S^{n+1}(x) \equiv S(S^n(x))$).
> 1. Prove that for every $n \in \mathbb{N}$, $\mathsf{Q} \vdash \forall x \, (x + \overline{n} = S^n(x))$.
> 2. Prove that $\mathsf{Q} \vdash \forall x \, (x \cdot \overline{1} = 0 + x)$.
> 3. Deduce from part (2) and Theorem 12.1.2 that $\mathsf{Q} \nvdash \forall x \, (x \cdot \overline{1} = x)$, even though $\mathsf{Q} \vdash \overline{n} \cdot \overline{1} = \overline{n}$ for every $n \in \mathbb{N}$.

### Problem 12.1.6: $\omega$-Incompleteness of $\mathsf{Q}$

> [!abstract] Problem Statement
> An $\mathcal{L}_A$-theory $T$ is called **$\omega$-incomplete** if there exists an $\mathcal{L}_A$-formula $\varphi(x)$ with one free variable such that $T \vdash \varphi(\overline{n})$ for every $n \in \mathbb{N}$, yet $T \nvdash \forall x \, \varphi(x)$. Prove that $\mathsf{Q}$ is $\omega$-incomplete, and explain why the existence of a non-standard model $\mathcal{M} \models T$ does *not* by itself automatically guarantee that $T$ is $\omega$-incomplete.

---

# 12.2 First-Order Peano Arithmetic ($\mathsf{PA}$)

Section 12.1 revealed an instructive split in Robinson Arithmetic: $\mathsf{Q}$ proves every concrete identity $\overline{m} + \overline{n} = \overline{n} + \overline{m}$, yet it is helpless before the universal statement $\forall x \forall y \, (x + y = y + x)$. Why? Because the proof of commutativity on $\mathbb{N}$ in Chapter 5 relied essentially on mathematical induction. To recover the familiar algebraic and number-theoretic universe inside first-order logic, we must bring induction back—carefully.

## The First-Order Induction Axiom Schema and $\mathsf{PA}$

In Chapter 4, we formulated Peano's Induction Axiom in **second-order** form: for *every subset* $A \subseteq \mathbb{N}$, if $0 \in A$ and $A$ is closed under $S$, then $A = \mathbb{N}$. That single statement quantifies over the entire power set $\mathcal{P}(\mathbb{N})$—an uncountable collection of $2^{\aleph_0}$ subsets. First-order logic forbids quantifying over subsets of the domain; variables in $\mathcal{L}_A$ can range *only* over individual numbers.

How, then, do we approximate second-order induction inside first-order logic? Whenever we have a *property expressible by an $\mathcal{L}_A$-formula* $\varphi(x, y_1, \dots, y_k)$ (possibly containing extra **parameters** $y_1, \dots, y_k$), we postulate an individual first-order axiom asserting that induction holds for the subset defined by $\varphi(x, \vec{y})$. Because there are infinitely many $\mathcal{L}_A$-formulas, we obtain an infinite family—an **axiom schema**—of induction axioms.

> [!abstract] Definition: First-Order Peano Arithmetic ($\mathsf{PA}$)
> For every $\mathcal{L}_A$-formula $\varphi(x, y_1, \dots, y_k)$ (with free variables among $x, y_1, \dots, y_k$, where $k \ge 0$), the **induction axiom for $\varphi$** is the sentence
> $$
> \mathrm{Ind}_\varphi :\equiv \forall y_1 \dots \forall y_k \, \Big( \big(\varphi(0, \vec{y}) \land \forall x \, (\varphi(x, \vec{y}) \to \varphi(S(x), \vec{y}))\big) \to \forall x \, \varphi(x, \vec{y}) \Big),
> $$
> where $\vec{y}$ abbreviates $y_1, \dots, y_k$.
>
> **First-order Peano Arithmetic**, denoted $\mathsf{PA}$, is the first-order $\mathcal{L}_A$-theory whose axioms are axioms **(Q1)–(Q9)** of $\mathsf{Q}$ together with the **First-Order Induction Axiom Schema**: all sentences $\mathrm{Ind}_\varphi$ as $\varphi$ ranges over all $\mathcal{L}_A$-formulas.

Why do we insist on allowing arbitrary parameters $\vec{y}$ in $\mathrm{Ind}_\varphi$? Imagine trying to prove associativity $\forall y_1 \forall y_2 \forall x \, ((y_1 + y_2) + x = y_1 + (y_2 + x))$ by induction on $x$: the formula being inducted on is $\varphi(x, y_1, y_2) :\equiv ((y_1 + y_2) + x = y_1 + (y_2 + x))$, which holds $y_1$ and $y_2$ fixed as parameters while $x$ steps from $0$ to $S(x)$. Without parameters in the schema, you would have to universally quantify over $y_1$ and $y_2$ *inside* $\varphi$ (and while for universally quantified statements that sometimes suffices, for existential statements with free variables, parameters are indispensable!).

Notice also that we omitted (Q10) (trichotomy) from the defining axioms of $\mathsf{PA}$—not because $\mathsf{PA}$ lacks trichotomy, but because we will *prove* (Q10) from (Q1)–(Q9) plus induction in Theorem 12.2.2 below, establishing that $\mathsf{PA}$ extends $\mathsf{Q}$!

> [!note] First-Order $\mathsf{PA}$ vs. Second-Order Peano Arithmetic (Chapter 4)
> Pause and compare what changed when we stepped down from Chapter 4's second-order induction to $\mathsf{PA}$'s first-order Induction Schema:
> - **Expressive shrinkage:** The language $\mathcal{L}_A$ is countable, so there are only $\aleph_0$ formulas $\varphi(x, \vec{y})$. In any countable model $\mathcal{M} \models \mathsf{PA}$, only countably many subsets of $M$ are definable by $\mathcal{L}_A$-formulas with parameters, whereas $\mathcal{P}(M)$ has cardinality $2^{\aleph_0}$. Thus $\mathsf{PA}$ enforces induction only on *definable* subsets, leaving the vast majority of subsets unconstrained.
> - **What we gain:** Because $\mathsf{PA}$ is a first-order theory with an effectively recognizable list of axioms, it inherits the entire machinery of Chapter 2—Hilbert derivations, Soundness, Gödel's Completeness Theorem, and Compactness. Moreover, formal proofs in $\mathsf{PA}$ are finite syntactic objects that we can encode by natural numbers in Chapter 14.
> - **What we lose:** **Categoricity.** Dedekind's Categoricity Theorem (Chapter 4) showed that second-order Peano arithmetic pins down $\mathfrak{N}$ uniquely up to isomorphism. First-order $\mathsf{PA}$ cannot do this: as Section 12.4 will prove via Compactness, $\mathsf{PA}$ admits uncountably many mutually non-isomorphic models!

Since every instance of $\mathrm{Ind}_\varphi$ is a special case of Chapter 4's second-order induction principle, $\mathfrak{N} \models \mathsf{PA}$; hence $\mathsf{PA}$ is sound and consistent.

## Developing Algebra and Order Formally Inside $\mathsf{PA}$

Whenever we say "we prove $\sigma$ in $\mathsf{PA}$," we mean there exists a formal derivation $\mathsf{PA} \vdash \sigma$ in $\mathcal{H}_1$. By the Deduction Theorem and Completeness/Soundness (or simply translating natural-deduction steps into $\mathcal{H}_1$ as practiced in Chapter 2), we may present formal $\mathsf{PA}$-proofs in transparent mathematical prose, so long as every induction step explicitly identifies the $\mathcal{L}_A$-formula $\varphi$ and every logical step relies exclusively on (Q1)–(Q9), previously proved theorems of $\mathsf{PA}$, and first-order logic with equality.

Our first task is to recover the full commutative semiring structure of $(\mathbb{N}, 0, +, \cdot)$ inside $\mathsf{PA}$. Watch the dependency order closely: unlike in $\mathfrak{N}$, we cannot skip a single step!

> [!theorem] Theorem 12.2.1 (Algebraic Laws in $\mathsf{PA}$)
> Peano Arithmetic $\mathsf{PA}$ proves all of the following universal laws:
> 1. **Associativity of $+$:** $\forall x \forall y \forall z \, ((x + y) + z = x + (y + z))$.
> 2. **Left additive identity:** $\forall x \, (0 + x = x)$.
> 3. **Left successor in $+$:** $\forall x \forall y \, (S(x) + y = S(x + y))$.
> 4. **Commutativity of $+$:** $\forall x \forall y \, (x + y = y + x)$.
> 5. **Additive cancellation:** $\forall x \forall y \forall z \, (x + z = y + z \to x = y)$ and $\forall x \forall y \forall z \, (z + x = z + y \to x = y)$.
> 6. **Left multiplicative annihilator:** $\forall x \, (0 \cdot x = 0)$.
> 7. **Left successor in $\cdot$:** $\forall x \forall y \, (S(x) \cdot y = x \cdot y + y)$.
> 8. **Commutativity of $\cdot$:** $\forall x \forall y \, (x \cdot y = y \cdot x)$.
> 9. **Distributivity:** $\forall x \forall y \forall z \, (x \cdot (y + z) = x \cdot y + x \cdot z)$ and $\forall x \forall y \forall z \, ((y + z) \cdot x = y \cdot x + z \cdot x)$.
> 10. **Associativity of $\cdot$:** $\forall x \forall y \forall z \, ((x \cdot y) \cdot z = x \cdot (y \cdot z))$.
> 11. **Multiplicative identity:** $\forall x \, (x \cdot \overline{1} = x \land \overline{1} \cdot x = x)$.

**Proof:**
We prove each identity strictly in the listed order, relying only on (Q1)–(Q9) and earlier items.

1. Fix parameters $x, y$ and apply $\mathrm{Ind}_\varphi$ to $\varphi(z, x, y) :\equiv ((x + y) + z = x + (y + z))$.
   - *Base ($z = 0$):* $(x + y) + 0 = x + y = x + (y + 0)$ by two applications of (Q4).
   - *Step ($z \to S(z)$):* Assuming $(x + y) + z = x + (y + z)$, we compute
     $$
     (x + y) + S(z) = S((x + y) + z) = S(x + (y + z)) = x + S(y + z) = x + (y + S(z)),
     $$
     using (Q5), the inductive hypothesis, and (Q5) twice more.
2. Apply induction to $\varphi(x) :\equiv (0 + x = x)$.
   - *Base ($x = 0$):* $0 + 0 = 0$ by (Q4).
   - *Step:* Assuming $0 + x = x$, we have $0 + S(x) = S(0 + x) = S(x)$ by (Q5) and the inductive hypothesis.
3. Fix $x$ and induct on $y$ with $\varphi(y, x) :\equiv (S(x) + y = S(x + y))$.
   - *Base ($y = 0$):* $S(x) + 0 = S(x) = S(x + 0)$ by (Q4).
   - *Step:* Assuming $S(x) + y = S(x + y)$, we get $S(x) + S(y) = S(S(x) + y) = S(S(x + y)) = S(x + S(y))$ by (Q5), the inductive hypothesis, and (Q5).
4. Fix $x$ and induct on $y$ with $\varphi(y, x) :\equiv (x + y = y + x)$.
   - *Base ($y = 0$):* $x + 0 = x = 0 + x$ by (Q4) and part (2).
   - *Step:* Assuming $x + y = y + x$, we compute
     $$
     x + S(y) = S(x + y) = S(y + x) = S(y) + x,
     $$
     using (Q5), the inductive hypothesis, and part (3).
5. Fix $x, y$ and induct on $z$ with $\varphi(z, x, y) :\equiv (x + z = y + z \to x = y)$.
   - *Base ($z = 0$):* If $x + 0 = y + 0$, then $x = y$ by (Q4).
   - *Step:* Assume $x + z = y + z \to x = y$, and suppose $x + S(z) = y + S(z)$. By (Q5), $S(x + z) = S(y + z)$. By injectivity of successor (Q2), $x + z = y + z$, whence $x = y$ by the inductive hypothesis. Left cancellation ($z + x = z + y \to x = y$) follows immediately from commutativity (part (4)).
6. Induct on $x$ with $\varphi(x) :\equiv (0 \cdot x = 0)$.
   - *Base ($x = 0$):* $0 \cdot 0 = 0$ by (Q6).
   - *Step:* Assuming $0 \cdot x = 0$, we get $0 \cdot S(x) = (0 \cdot x) + 0 = 0 + 0 = 0$ by (Q7), the inductive hypothesis, and (Q4).
7. Fix $x$ and induct on $y$ with $\varphi(y, x) :\equiv (S(x) \cdot y = x \cdot y + y)$.
   - *Base ($y = 0$):* $S(x) \cdot 0 = 0 = 0 + 0 = x \cdot 0 + 0$ by (Q6) and (Q4).
   - *Step:* Assuming $S(x) \cdot y = x \cdot y + y$, we compute using (Q7), the inductive hypothesis, (Q5), and parts (1) and (4):
     $$
     \begin{aligned}
     S(x) \cdot S(y) &= S(x) \cdot y + S(x) = (x \cdot y + y) + S(x) \\
     &= S((x \cdot y + y) + x) = S(x \cdot y + (y + x)) \\
     &= S(x \cdot y + (x + y)) = S((x \cdot y + x) + y) \\
     &= (x \cdot y + x) + S(y) = x \cdot S(y) + S(y).
     \end{aligned}
     $$
8. Fix $x$ and induct on $y$ with $\varphi(y, x) :\equiv (x \cdot y = y \cdot x)$.
   - *Base ($y = 0$):* $x \cdot 0 = 0 = 0 \cdot x$ by (Q6) and part (6).
   - *Step:* Assuming $x \cdot y = y \cdot x$, we get $x \cdot S(y) = x \cdot y + x = y \cdot x + x = S(y) \cdot x$ by (Q7), the inductive hypothesis, and part (7).
9. Fix $x, y$ and induct on $z$ with $\varphi(z, x, y) :\equiv (x \cdot (y + z) = x \cdot y + x \cdot z)$.
   - *Base ($z = 0$):* $x \cdot (y + 0) = x \cdot y = x \cdot y + 0 = x \cdot y + x \cdot 0$ by (Q4) and (Q6).
   - *Step:* Assuming $x \cdot (y + z) = x \cdot y + x \cdot z$, we use (Q5), (Q7), the inductive hypothesis, and associativity of $+$ (part (1)):
     $$
     \begin{aligned}
     x \cdot (y + S(z)) &= x \cdot S(y + z) = x \cdot (y + z) + x \\
     &= (x \cdot y + x \cdot z) + x = x \cdot y + (x \cdot z + x) = x \cdot y + x \cdot S(z).
     \end{aligned}
     $$
   Right distributivity $(y + z) \cdot x = y \cdot x + z \cdot x$ follows immediately from commutativity of $\cdot$ (part (8)).
10. Fix $x, y$ and induct on $z$ with $\varphi(z, x, y) :\equiv ((x \cdot y) \cdot z = x \cdot (y \cdot z))$.
    - *Base ($z = 0$):* $(x \cdot y) \cdot 0 = 0 = x \cdot 0 = x \cdot (y \cdot 0)$ by (Q6).
    - *Step:* Assuming $(x \cdot y) \cdot z = x \cdot (y \cdot z)$, we use (Q7), the inductive hypothesis, and left distributivity (part (9)):
      $$
      (x \cdot y) \cdot S(z) = (x \cdot y) \cdot z + x \cdot y = x \cdot (y \cdot z) + x \cdot y = x \cdot (y \cdot z + y) = x \cdot (y \cdot S(z)).
      $$
11. By (Q7), (Q6), and part (2), $x \cdot \overline{1} = x \cdot S(0) = x \cdot 0 + x = 0 + x = x$; commutativity of $\cdot$ (part (8)) yields $\overline{1} \cdot x = x$. $\blacksquare$

With the algebraic laws secured, we turn to the order relation $<$ governed by (Q8) and (Q9). Watch how characterizing $<$ additively ($x < y \leftrightarrow \exists z \, (x + S(z) = y)$) turns irreflexivity, transitivity, discreteness, trichotomy (Q10), and order compatibility into remarkably clean deductions!

> [!theorem] Theorem 12.2.2 (Order Laws and Trichotomy in $\mathsf{PA}$)
> Peano Arithmetic $\mathsf{PA}$ proves all of the following order-theoretic laws:
> 1. **Additive characterization of $<$ and $\le$:**
>    $$
>    \forall x \forall y \, \big(x < y \leftrightarrow \exists z \, (x + S(z) = y)\big), \qquad \forall x \forall y \, \big(x \le y \leftrightarrow \exists z \, (x + z = y)\big).
>    $$
> 2. **Irreflexivity and transitivity:**
>    $$
>    \forall x \, \neg(x < x), \qquad \forall x \forall y \forall z \, \big((x < y \land y < z) \to x < z\big).
>    $$
> 3. **Least element and discreteness:**
>    $$
>    \forall x \, (0 \le x), \qquad \forall x \forall y \, \big(x < y \leftrightarrow S(x) \le y\big), \qquad \forall x \forall y \, \big(x < S(y) \leftrightarrow x \le y\big).
>    $$
> 4. **Trichotomy (Axiom (Q10)) and exclusivity:**
>    $$
>    \forall x \forall y \, (x < y \lor x = y \lor y < x),
>    $$
>    and no two of $x < y$, $x = y$, $y < x$ can hold simultaneously. In particular, $\mathsf{PA} \vdash \text{(Q10)}$, so $\mathsf{PA}$ proves every theorem of $\mathsf{Q}$.
> 5. **Order compatibility and multiplicative cancellation:**
>    $$
>    \forall x \forall y \forall z \, (x < y \leftrightarrow x + z < y + z),
>    $$
>    $$
>    \forall x \forall y \forall z \, \big(z \neq 0 \to (x < y \leftrightarrow x \cdot z < y \cdot z)\big),
>    $$
>    $$
>    \forall x \forall y \forall z \, \big((z \neq 0 \land x \cdot z = y \cdot z) \to x = y\big).
>    $$

**Proof:**
1. Fix $x$ and induct on $y$ with $\varphi(y, x) :\equiv (x < y \leftrightarrow \exists z \, (x + S(z) = y))$.
   - *Base ($y = 0$):* By (Q8), $\neg(x < 0)$. On the other hand, for any $z$, $x + S(z) = S(x + z) \neq 0$ by (Q5) and (Q1), so $\neg \exists z \, (x + S(z) = 0)$. Both sides are false, hence equivalent.
   - *Step ($y \to S(y)$):* Assume $x < y \leftrightarrow \exists z \, (x + S(z) = y)$.
     - *($\to$)* Suppose $x < S(y)$. By (Q9), either $x < y$ or $x = y$. If $x < y$, the inductive hypothesis supplies $z$ with $x + S(z) = y$, whence $x + S(S(z)) = S(x + S(z)) = S(y)$ by (Q5). If $x = y$, then $x + S(0) = S(x + 0) = S(x) = S(y)$ by (Q5) and (Q4). In both cases $\exists z \, (x + S(z) = S(y))$.
     - *($\leftarrow$)* Suppose $x + S(z) = S(y)$ for some $z$. By (Q5), $S(x + z) = S(y)$, so $x + z = y$ by (Q2). If $z = 0$, then $x = x + 0 = y$ by (Q4), so $x < S(y)$ by (Q9). If $z \neq 0$, then by (Q3) there exists $w$ with $z = S(w)$, giving $x + S(w) = y$; by the inductive hypothesis $x < y$, and hence $x < S(y)$ by (Q9).

   For $\le$: if $x \le y$, then either $x < y$ (giving $x + S(z) = y$) or $x = y$ (giving $x + 0 = y$). Conversely, if $x + z = y$, then either $z = 0$ (so $x = y$, hence $x \le y$) or $z \neq 0$ (so by (Q3) $z = S(w)$, giving $x < y$ and hence $x \le y$).

2. *Irreflexivity:* Suppose $x < x$. By part (1), there exists $z$ with $x + S(z) = x = x + 0$. By left additive cancellation (Theorem 12.2.1(5)), $S(z) = 0$, contradicting (Q1).
   *Transitivity:* Suppose $x < y$ and $y < z$. By part (1), there exist $u, v$ with $x + S(u) = y$ and $y + S(v) = z$. Then by associativity of $+$ and (Q5),
   $$
   z = (x + S(u)) + S(v) = x + (S(u) + S(v)) = x + S(S(u) + v),
   $$
   so $x < z$ by part (1).

3. Since $0 + x = x$ (Theorem 12.2.1(2)), part (1) immediately yields $0 \le x$. Next, using Theorem 12.2.1(3) and (Q5), $x + S(z) = S(x + z) = S(x) + z$ for all $x, z$; hence by part (1),
   $$
   x < y \leftrightarrow \exists z \, (x + S(z) = y) \leftrightarrow \exists z \, (S(x) + z = y) \leftrightarrow S(x) \le y.
   $$
   Finally, $x < S(y) \leftrightarrow x \le y$ is literally axiom (Q9) written using our abbreviation $\le$.

4. Fix $x$ and induct on $y$ with $\varphi(y, x) :\equiv (x < y \lor x = y \lor y < x)$.
   - *Base ($y = 0$):* Either $x = 0$, or $x \neq 0$, in which case (Q3) gives $x = S(z) = 0 + S(z)$, so $0 < x$ by part (1). Hence $x = 0 \lor 0 < x$.
   - *Step ($y \to S(y)$):* Assume $x < y \lor x = y \lor y < x$. If $x < y$ or $x = y$, then $x < S(y)$ by (Q9). If $y < x$, then $S(y) \le x$ by part (3), i.e., $S(y) < x \lor S(y) = x$. In all three cases, $x < S(y) \lor x = S(y) \lor S(y) < x$.

   Exclusivity follows immediately from part (2): $x < y \land x = y$ implies $x < x$, and $x < y \land y < x$ implies $x < x$, both contradicting irreflexivity. Since $\mathsf{PA}$ proves (Q10) and includes (Q1)–(Q9) as axioms, every theorem of $\mathsf{Q}$ is a theorem of $\mathsf{PA}$.

5. *Additive compatibility:* If $x < y$, write $x + S(u) = y$; then by associativity and commutativity of $+$, $(x + z) + S(u) = (x + S(u)) + z = y + z$, so $x + z < y + z$. Conversely, if $x + z < y + z$, write $(x + z) + S(u) = y + z$; rearranging to $(x + S(u)) + z = y + z$ and canceling $z$ (Theorem 12.2.1(5)) gives $x + S(u) = y$, so $x < y$.
   *Multiplicative compatibility:* Assume $z \neq 0$, so by (Q3) $z = S(w)$ for some $w$. If $x < y$, write $x + S(u) = y$. By right distributivity, Theorem 12.2.1(7), and (Q5),
   $$
   y \cdot z = (x + S(u)) \cdot z = x \cdot z + S(u) \cdot S(w) = x \cdot z + (u \cdot S(w) + S(w)) = x \cdot z + S(u \cdot S(w) + w),
   $$
   so $x \cdot z < y \cdot z$ by part (1). Conversely, suppose $x \cdot z < y \cdot z$ with $z \neq 0$. By trichotomy (part (4)), if $x = y$ then $x \cdot z = y \cdot z$ (contradicting irreflexivity), and if $y < x$ then by the forward direction $y \cdot z < x \cdot z$ (contradicting exclusivity). Hence $x < y$.
   *Multiplicative cancellation:* Suppose $z \neq 0$ and $x \cdot z = y \cdot z$. By trichotomy, if $x < y$ then $x \cdot z < y \cdot z$, and if $y < x$ then $y \cdot z < x \cdot z$; both contradict irreflexivity. Thus $x = y$. $\blacksquare$

## Strong Induction, the Least Number Principle, and Elementary Number Theory in $\mathsf{PA}$

In Chapter 4, we proved that ordinary induction on $\mathbb{N}$ implies both Strong Induction and the Well-Ordering Principle. Inside $\mathsf{PA}$, those two principles survive—not as statements about arbitrary subsets of a model, but as **first-order schemas** over all $\mathcal{L}_A$-definable predicates!

To keep our formulas readable, we introduce the **bounded quantifier** abbreviations (which will take center stage in Section 12.3): for any variable $z$ and term $t$ in which $z$ does not occur,
$$
\forall z < t \, \varphi :\equiv \forall z \, (z < t \to \varphi), \qquad \exists z < t \, \varphi :\equiv \exists z \, (z < t \land \varphi),
$$
and analogously $\forall z \le t \, \varphi :\equiv \forall z \, (z \le t \to \varphi)$ and $\exists z \le t \, \varphi :\equiv \exists z \, (z \le t \land \varphi)$.

> [!theorem] Theorem 12.2.3 (Strong Induction Schema and Least Number Principle Schema in $\mathsf{PA}$)
> For every $\mathcal{L}_A$-formula $\varphi(x, \vec{y})$ (with parameters $\vec{y} = (y_1, \dots, y_k)$ and $z$ fresh), $\mathsf{PA}$ proves both of the following schemas:
> 1. **Strong Induction Schema ($\mathrm{SInd}_\varphi$):**
>    $$
>    \forall \vec{y} \, \Big( \forall x \, \big((\forall z < x \, \varphi(z, \vec{y})) \to \varphi(x, \vec{y})\big) \to \forall x \, \varphi(x, \vec{y}) \Big).
>    $$
> 2. **Least Number Principle Schema ($\mathrm{LNP}_\varphi$):**
>    $$
>    \forall \vec{y} \, \Big( \exists x \, \varphi(x, \vec{y}) \to \exists x \, \big(\varphi(x, \vec{y}) \land \forall z < x \, \neg\varphi(z, \vec{y})\big) \Big).
>    $$

**Proof:**
1. Fix arbitrary parameters $\vec{y}$, and assume the hypothesis
   $$
   \forall x \, \big((\forall z < x \, \varphi(z, \vec{y})) \to \varphi(x, \vec{y})\big). \tag{$\star$}
   $$
   Define the auxiliary $\mathcal{L}_A$-formula $\psi(x, \vec{y}) :\equiv \forall z < x \, \varphi(z, \vec{y})$, and apply the ordinary Induction Axiom $\mathrm{Ind}_\psi$ in $\mathsf{PA}$:
   - *Base ($x = 0$):* By (Q8), $\forall z \, \neg(z < 0)$, so $\forall z \, (z < 0 \to \varphi(z, \vec{y}))$ holds vacuously; that is, $\psi(0, \vec{y})$ holds.
   - *Step ($x \to S(x)$):* Assume $\psi(x, \vec{y})$, i.e., $\forall z < x \, \varphi(z, \vec{y})$. Instantiating $(\star)$ at $x$ yields $\varphi(x, \vec{y})$. Now let $z$ satisfy $z < S(x)$. By (Q9), either $z < x$ (so $\varphi(z, \vec{y})$ holds by $\psi(x, \vec{y})$) or $z = x$ (so $\varphi(z, \vec{y})$ holds by $\varphi(x, \vec{y})$ and equality congruence). Thus $\forall z < S(x) \, \varphi(z, \vec{y})$, which is $\psi(S(x), \vec{y})$.

   By $\mathrm{Ind}_\psi$, we obtain $\forall x \, \psi(x, \vec{y})$. Given any $x$, since $x = x$, axiom (Q9) gives $x < S(x)$; instantiating $\psi(S(x), \vec{y})$ at $z = x$ therefore yields $\varphi(x, \vec{y})$. Generalizing on $x$ and $\vec{y}$ proves $\mathrm{SInd}_\varphi$.

2. Fix arbitrary parameters $\vec{y}$, and argue by contraposition. Suppose that there is *no* least element satisfying $\varphi(x, \vec{y})$, i.e.,
   $$
   \neg \exists x \, \big(\varphi(x, \vec{y}) \land \forall z < x \, \neg\varphi(z, \vec{y})\big).
   $$
   By first-order quantifier negation and propositional equivalences, this is logically equivalent to
   $$
   \forall x \, \big((\forall z < x \, \neg\varphi(z, \vec{y})) \to \neg\varphi(x, \vec{y})\big).
   $$
   Applying part (1) ($\mathrm{SInd}_{\neg\varphi}$) to the formula $\neg\varphi(x, \vec{y})$ yields $\forall x \, \neg\varphi(x, \vec{y})$, which is logically equivalent to $\neg \exists x \, \varphi(x, \vec{y})$. Contraposing proves $\mathrm{LNP}_\varphi$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 12.2 - Strong Induction One Initial Segment at a Time
> *With the parameters fixed, $\psi(x)$ covers every $z < x$. The strong induction hypothesis supplies $\varphi(x)$, extending the covered segment by exactly one point to give $\psi(S(x))$. At $x = 0$ the starting segment is empty.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch12 - Formal Arithmetic and Non-Standard Models/fig_12_2_induction_segments/fig_12_2_induction_segments.webp`

> [!warning] The Subtlety of $\mathrm{LNP}_\varphi$ in Non-Standard Models
> Pause and savor a crucial nuance that will return with explosive force in Section 12.4: Theorem 12.2.3 does **not** say that every nonempty subset of a model $\mathcal{M} \models \mathsf{PA}$ has a least element! It says only that every nonempty **$\mathcal{L}_A$-definable** subset $\{x \in M \mid \mathcal{M} \models \varphi[x, \vec{a}]\}$ has a least element. In a non-standard model $\mathcal{M}$, the nonempty set $M \setminus \mathbb{N}$ of non-standard elements will turn out to have *no* least element—precisely because it is *not* definable by any $\mathcal{L}_A$-formula!

Armed with Theorems 12.2.1–12.2.3, we can now bring the Euclidean Division Algorithm and basic divisibility theory from Chapter 5 formally inside $\mathsf{PA}$.

> [!theorem] Theorem 12.2.4 (Euclidean Division Algorithm in $\mathsf{PA}$)
> Peano Arithmetic $\mathsf{PA}$ proves the existence and uniqueness of Euclidean quotient and remainder:
> $$
> \forall a \forall b \, \Big( b \neq 0 \to \exists q \exists r \, \big(a = b \cdot q + r \land r < b\big) \Big),
> $$
> and
> $$
> \forall a \forall b \forall q_1 \forall r_1 \forall q_2 \forall r_2 \, \Big( \big(a = b \cdot q_1 + r_1 \land r_1 < b \land a = b \cdot q_2 + r_2 \land r_2 < b\big) \to (q_1 = q_2 \land r_1 = r_2) \Big).
> $$

**Proof:**
*Existence:* Fix $b \neq 0$, and apply induction on $a$ (with parameter $b$) to the formula $\varphi(a, b) :\equiv \exists q \exists r \, (a = b \cdot q + r \land r < b)$.
- *Base ($a = 0$):* Since $0 \le b$ (Theorem 12.2.2(3)) and $b \neq 0$, we have $0 < b$. Taking $q = 0$ and $r = 0$, we have $b \cdot 0 + 0 = 0 + 0 = 0$ by (Q6) and (Q4).
- *Step ($a \to S(a)$):* Assume there exist $q, r$ with $a = b \cdot q + r$ and $r < b$. By discreteness (Theorem 12.2.2(3)), $S(r) \le b$, so either $S(r) < b$ or $S(r) = b$.
  - If $S(r) < b$, then by (Q5), $S(a) = S(b \cdot q + r) = b \cdot q + S(r)$ with $S(r) < b$, so the pair $(q, S(r))$ witnesses $\varphi(S(a), b)$.
  - If $S(r) = b$, then by (Q5), (Q7), and (Q4),
    $$
    S(a) = S(b \cdot q + r) = b \cdot q + S(r) = b \cdot q + b = b \cdot S(q) = b \cdot S(q) + 0
    $$
    with $0 < b$, so the pair $(S(q), 0)$ witnesses $\varphi(S(a), b)$.

*Uniqueness:* Suppose $a = b \cdot q_1 + r_1 = b \cdot q_2 + r_2$ with $r_1 < b$ and $r_2 < b$. By trichotomy (Theorem 12.2.2(4)), compare $q_1$ and $q_2$. If $q_1 < q_2$, then by Theorem 12.2.2(1), $q_2 = q_1 + S(k)$ for some $k$. Expanding $b \cdot q_2 + r_2$ via distributivity, (Q7), and associativity yields
$$
b \cdot q_2 + r_2 = b \cdot q_1 + b \cdot S(k) + r_2 = b \cdot q_1 + b + (b \cdot k + r_2).
$$
On the other hand, since $r_1 < b$, order compatibility of $+$ (Theorem 12.2.2(5)) and $0 \le b \cdot k + r_2$ give
$$
b \cdot q_1 + r_1 < b \cdot q_1 + b \le b \cdot q_1 + b + (b \cdot k + r_2) = b \cdot q_2 + r_2,
$$
contradicting $b \cdot q_1 + r_1 = b \cdot q_2 + r_2$ and irreflexivity! Symmetrically, $q_2 < q_1$ is impossible. Hence $q_1 = q_2$, and left additive cancellation (Theorem 12.2.1(5)) applied to $b \cdot q_1 + r_1 = b \cdot q_1 + r_2$ forces $r_1 = r_2$. $\blacksquare$

Define the **divisibility** formula in $\mathcal{L}_A$ by
$$
d \mid a :\equiv \exists q \, (d \cdot q = a).
$$
Let us record the foundational properties of divisibility inside $\mathsf{PA}$.

> [!theorem] Proposition 12.2.5 (Divisibility Basics in $\mathsf{PA}$)
> Peano Arithmetic $\mathsf{PA}$ proves all of the following properties of divisibility:
> 1. **Partial order laws:** $\forall a \, (a \mid a)$, $\forall a \forall b \forall c \, ((a \mid b \land b \mid c) \to a \mid c)$, and $\forall a \forall b \, ((a \mid b \land b \mid a) \to a = b)$.
> 2. **Linear combinations:** $\forall d \forall a \forall b \forall u \forall v \, ((d \mid a \land d \mid b) \to d \mid (a \cdot u + b \cdot v))$.
> 3. **Size bound:** $\forall d \forall a \, ((d \mid a \land a \neq 0) \to (d \neq 0 \land d \le a))$.
> 4. **Bounded divisibility equivalence:** $\forall d \forall a \, \big(d \mid a \leftrightarrow \exists q \le a \, (d \cdot q = a)\big)$.
> 5. **Euclidean remainder criterion:** For all $d \neq 0$ and all $a$, $d \mid a$ holds if and only if the unique Euclidean remainder $r$ of $a$ upon division by $d$ equals $0$.

**Proof:**
1. *Reflexivity:* $a \cdot \overline{1} = a$ (Theorem 12.2.1(11)), so $a \mid a$.
   *Transitivity:* If $a \cdot u = b$ and $b \cdot v = c$, then $a \cdot (u \cdot v) = (a \cdot u) \cdot v = b \cdot v = c$, so $a \mid c$.
   *Antisymmetry:* Suppose $a \cdot u = b$ and $b \cdot v = a$. If $a = 0$, then $b = 0 \cdot u = 0 = a$. If $a \neq 0$, then $a \cdot (u \cdot v) = a = a \cdot \overline{1}$, so by multiplicative cancellation (Theorem 12.2.2(5)), $u \cdot v = \overline{1}$. Clearly $u \neq 0$ and $v \neq 0$ (else $u \cdot v = 0 \neq \overline{1}$ by (Q1)). Write $u = S(u')$ and $v = S(v')$ by (Q3). Then
   $$
   \overline{1} = S(u') \cdot S(v') = u' \cdot S(v') + S(v') = S(u' \cdot S(v') + v').
   $$
   By (Q2), $0 = u' \cdot S(v') + v'$, which forces $v' = 0$ (else $v' = S(w)$ contradicts (Q1)) and $u' \cdot S(0) = 0$, hence $u' = 0$. Therefore $u = S(0) = \overline{1}$, so $b = a \cdot \overline{1} = a$.
2. If $d \cdot k = a$ and $d \cdot m = b$, then $d \cdot (k \cdot u + m \cdot v) = (d \cdot k) \cdot u + (d \cdot m) \cdot v = a \cdot u + b \cdot v$ by distributivity and associativity.
3. Suppose $d \cdot q = a$ and $a \neq 0$. Then $d \neq 0$ (by Theorem 12.2.1(6)) and $q \neq 0$ (by (Q6)). By (Q3), $q = S(k)$ for some $k$, so $a = d \cdot S(k) = d \cdot k + d$, which gives $d \le a$ by Theorem 12.2.2(1).
4. The backward implication is immediate. For the forward implication, suppose $d \cdot q = a$. If $a = 0$, then $d \cdot 0 = 0 = a$ with $0 \le 0$, so $q' = 0$ witnesses $\exists q \le a \, (d \cdot q = a)$. If $a \neq 0$, then $d \neq 0$, so by commutativity of $\cdot$ and part (3) applied to $q \mid a$, we have $q \le a$ directly.
5. Let $a = d \cdot q + r$ with $r < d$ (Theorem 12.2.4). If $r = 0$, then $a = d \cdot q + 0 = d \cdot q$, so $d \mid a$. Conversely, if $d \mid a$, then $a = d \cdot q' + 0$ for some $q'$ with $0 < d$; by uniqueness in Theorem 12.2.4, $r = 0$. $\blacksquare$

### What Transfers from Chapter 5—and What Must Wait for Chapter 14?

Take a step back and assess our progress in translating Chapter 5 into $\mathsf{PA}$. Every elementary algebraic law, order law, divisibility fact, Euclidean Division, and even Euclid's proof of the infinitude of primes (Problem 12.2.2!) transfers cleanly into $\mathsf{PA}$. Meanwhile, induction and well-ordering transfer *only as schemas* for $\mathcal{L}_A$-definable predicates.

What about Chapter 4's **Recursion Theorem** and Chapter 5's **Fundamental Theorem of Arithmetic** (unique factorization of every $n \ge 2$ into an arbitrary-length product of primes $p_1 \cdots p_r$)? Here we hit an apparent wall: our language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$ has *no symbols* for exponentiation $x^y$, factorials $n!$, or finite sequences $(a_0, \dots, a_{k-1})$ of arbitrary length! Without a way to talk about finite sequences inside $\mathcal{L}_A$, we cannot even *state* the Fundamental Theorem of Arithmetic or formalize general recursive definitions. Remarkably, this obstacle is only temporary: in **Chapter 14**, **Gödel's $\beta$-function** (using the Chinese Remainder Theorem!) will allow $\mathsf{PA}$ to encode arbitrary finite sequences of numbers as *single* natural numbers using only $+$ and $\cdot$, unlocking exponentiation, full primitive recursion, the Fundamental Theorem of Arithmetic, and the arithmetization of syntax itself!

> [!example] Example: Proving $\forall x \, (x \neq S(x))$ in $\mathsf{PA}$
> Contrast $\mathsf{PA}$ directly with Robinson Arithmetic $\mathsf{Q}$ (Theorem 12.1.2) by giving a complete formal proof of $\forall x \, (x \neq S(x))$ inside $\mathsf{PA}$.

**Solution:**
Let $\varphi(x) :\equiv (x \neq S(x))$. We establish $\forall x \, \varphi(x)$ using the induction axiom $\mathrm{Ind}_\varphi$ (with no parameters):
- *Base case ($x = 0$):* Instantiating (Q1) at $0$ gives $S(0) \neq 0$. By symmetry of equality (E2) and contraposition, $0 \neq S(0)$, i.e., $\varphi(0)$.
- *Inductive step:* Fix $x$ and assume $\varphi(x)$, i.e., $x \neq S(x)$. Suppose for contradiction that $S(x) = S(S(x))$. Instantiating injectivity of successor (Q2) at $x$ and $S(x)$ gives $S(x) = S(S(x)) \to x = S(x)$, whence $x = S(x)$, contradicting our inductive hypothesis! Therefore $S(x) \neq S(S(x))$, i.e., $\varphi(S(x))$.

Applying Modus Ponens to $\mathrm{Ind}_\varphi$ yields $\mathsf{PA} \vdash \forall x \, (x \neq S(x))$. Notice how this single induction axiom immediately banishes the fixed points $S(a) = a$ and $S(b) = b$ that lived in our $\mathsf{Q}$-model $\mathfrak{M}$ of Section 12.1! $\blacksquare$

> [!example] Example: The Halving Lemma in $\mathsf{PA}$
> Prove inside $\mathsf{PA}$ the **Halving Lemma**: every number is either even or odd, i.e.,
> $$
> \mathsf{PA} \vdash \forall x \exists y \, \big(x = y + y \lor x = S(y + y)\big).
> $$

**Solution:**
Let $\varphi(x) :\equiv \exists y \, (x = y + y \lor x = S(y + y))$. We apply the induction axiom $\mathrm{Ind}_\varphi$:
- *Base case ($x = 0$):* By (Q4), $0 = 0 + 0$. Taking $y = 0$ witnesses $0 = y + y$, so $\varphi(0)$ holds.
- *Inductive step:* Assume $\varphi(x)$, and let $y$ witness $x = y + y \lor x = S(y + y)$. We argue by cases:
  - *Case 1: $x = y + y$.* Applying congruence (E4) for $S$ gives $S(x) = S(y + y)$, so the *same* $y$ witnesses the second disjunct of $\varphi(S(x))$.
  - *Case 2: $x = S(y + y)$.* Applying (E4) for $S$, axiom (Q5), and Theorem 12.2.1(3) ($S(u) + v = S(u + v)$) yields
    $$
    S(x) = S(S(y + y)) = S(y + S(y)) = S(y) + S(y).
    $$
    Thus $y' := S(y)$ witnesses the first disjunct of $\varphi(S(x))$.

In both cases $\varphi(S(x))$ holds, so by $\mathrm{Ind}_\varphi$, $\mathsf{PA} \vdash \forall x \exists y \, (x = y + y \lor x = S(y + y))$. Keep this innocent-looking Halving Lemma close at hand: in **Section 12.4**, it will be the exact geometric tool proving that the galaxies of every countable non-standard model of $\mathsf{PA}$ form a dense linear order without endpoints! $\blacksquare$

## 12.2 Exercises

### Problem 12.2.1: Parity Partition and Uniqueness of Halving in $\mathsf{PA}$

> [!abstract] Problem Statement
> Strengthening the Halving Lemma above, prove formally inside $\mathsf{PA}$:
> 1. $\forall y \forall z \, (y + y \neq S(z + z))$ (no number is both even and odd);
> 2. $\forall x \exists! y \, (x = y + y \lor x = S(y + y))$ (the halving quotient $y$ is unique).

### Problem 12.2.2: Prime Divisors and Euclid's Infinitude of Primes in $\mathsf{PA}$

> [!abstract] Problem Statement
> Define the $\mathcal{L}_A$-formula
> $$
> \mathrm{Prime}(p) :\equiv \big(\overline{1} < p \land \forall d \, (d \mid p \to (d = \overline{1} \lor d = p))\big).
> $$
> Without invoking factorials or sequence coding, prove formally inside $\mathsf{PA}$:
> 1. $\forall x \, (\overline{1} < x \to \exists p \, (\mathrm{Prime}(p) \land p \mid x))$;
> 2. $\forall n \exists m \, \big(m \neq 0 \land \forall k \, ((0 < k \land k \le n) \to k \mid m)\big)$ (existence of a nonzero common multiple of $\{1, \dots, n\}$);
> 3. $\forall n \exists p \, (n < p \land \mathrm{Prime}(p))$ (infinitude of primes).

### Problem 12.2.3: Equivalence of Induction, Strong Induction, and LNP over (Q1)–(Q9)

> [!abstract] Problem Statement
> Let $\mathsf{Q}^-$ denote axioms (Q1)–(Q9). Theorem 12.2.3 proved that over $\mathsf{Q}^-$, the Ordinary Induction Schema implies the Strong Induction Schema, which implies the Least Number Principle Schema. Complete the cycle of equivalence by proving directly over $\mathsf{Q}^-$ (without assuming Ordinary Induction!) that:
> 1. $\mathsf{Q}^-$ + the Least Number Principle Schema implies the Strong Induction Schema;
> 2. $\mathsf{Q}^-$ + the Strong Induction Schema implies the Ordinary Induction Schema.

### Problem 12.2.4: Lexicographic Induction Schema in $\mathsf{PA}$

> [!abstract] Problem Statement
> Prove that for every $\mathcal{L}_A$-formula $\varphi(x, y, \vec{w})$, $\mathsf{PA}$ proves the **Lexicographic Induction Schema**:
> $$
> \forall \vec{w} \, \Bigg( \forall x \forall y \, \Big( \big(\forall x' < x \forall y' \, \varphi(x', y', \vec{w}) \land \forall y' < y \, \varphi(x, y', \vec{w})\big) \to \varphi(x, y, \vec{w}) \Big) \to \forall x \forall y \, \varphi(x, y, \vec{w}) \Bigg).
> $$

### Problem 12.2.5: Greatest Common Divisors, Subtraction-Free Bézout, and Euclid's Lemma in $\mathsf{PA}$

> [!abstract] Problem Statement
> Inside $\mathsf{PA}$, call $d$ a **greatest common divisor** of $a$ and $b$ if $d \mid a \land d \mid b \land \forall c \, ((c \mid a \land c \mid b) \to c \mid d)$.
> 1. Using the Least Number Principle applied to the formula $\psi(z, a, b) :\equiv (z \neq 0 \land \exists u \exists v \, (u \cdot a + z = v \cdot b \lor v \cdot b + z = u \cdot a))$, prove inside $\mathsf{PA}$ that for all $a, b$ not both $0$, there exists a unique greatest common divisor $d$ of $a$ and $b$, and moreover $d$ satisfies the **subtraction-free Bézout identity**:
>    $$
>    \exists u \exists v \, (u \cdot a + d = v \cdot b \lor v \cdot b + d = u \cdot a).
>    $$
> 2. Deduce **Euclid's Lemma** inside $\mathsf{PA}$:
>    $$
>    \forall p \forall a \forall b \, \big((\mathrm{Prime}(p) \land p \mid a \cdot b) \to (p \mid a \lor p \mid b)\big).
>    $$

### Problem 12.2.6: Truncated Subtraction and Descending Induction in $\mathsf{PA}$

> [!abstract] Problem Statement
> Define the $\mathcal{L}_A$-formula for **truncated subtraction** by
> $$
> \mathrm{Sub}(x, y, z) :\equiv (y + z = x) \lor (x < y \land z = 0).
> $$
> 1. Prove inside $\mathsf{PA}$ that $\forall x \forall y \exists! z \, \mathrm{Sub}(x, y, z)$, so we may informally write $z = x \mathbin{\dot{-}} y$ inside $\mathsf{PA}$-proofs.
> 2. Prove inside $\mathsf{PA}$ that $(x + y) \mathbin{\dot{-}} y = x$, $(x \mathbin{\dot{-}} y) \mathbin{\dot{-}} z = x \mathbin{\dot{-}} (y + z)$, and $z \cdot (x \mathbin{\dot{-}} y) = (z \cdot x) \mathbin{\dot{-}} (z \cdot y)$.
> 3. Using truncated subtraction (or Strong Induction), prove the **Descending Induction Schema** inside $\mathsf{PA}$: for every $\mathcal{L}_A$-formula $\varphi(x, \vec{y})$,
>    $$
>    \forall \vec{y} \forall b \, \Big( \big(\varphi(b, \vec{y}) \land \forall x < b \, (\varphi(S(x), \vec{y}) \to \varphi(x, \vec{y}))\big) \to \forall x \le b \, \varphi(x, \vec{y}) \Big).
>    $$

---

# 12.3 The Arithmetical Hierarchy and $\Sigma_1$-Completeness of $\mathsf{Q}$

In Section 12.1 we saw that Robinson Arithmetic $\mathsf{Q}$ is remarkably weak on universal statements—it cannot even prove $\forall x \forall y \, (x + y = y + x)$—yet completely faithful on closed equations and inequalities between numerals. That contrast raises a sharp, fundamental question: **precisely which true statements of arithmetic can $\mathsf{Q}$ prove?**

The answer lies in measuring the *quantifier complexity* of $\mathcal{L}_A$-formulas. Some quantifiers search only over a *finite*, explicitly bounded range (like "there exists $d \le p$ dividing $p$"), while others search across the *entire infinite* universe $\mathbb{N}$ (like "for all $n$, every even number $2n \ge 4$ is the sum of two primes"). Separating bounded from unbounded quantifiers gives rise to the **Arithmetical Hierarchy**—one of the organizing backbones of all of mathematical logic and computability theory.

## Bounded Quantifiers and the Arithmetical Hierarchy

Recall our bounded quantifier abbreviations from Section 12.2: for a variable $x$ and an $\mathcal{L}_A$-term $t$ in which $x$ does **not** occur,
$$
\begin{aligned}
\forall x < t \, \varphi &:\equiv \forall x \, (x < t \to \varphi), & \exists x < t \, \varphi &:\equiv \exists x \, (x < t \land \varphi), \\
\forall x \le t \, \varphi &:\equiv \forall x \, (x \le t \to \varphi), & \exists x \le t \, \varphi &:\equiv \exists x \, (x \le t \land \varphi).
\end{aligned}
$$
Why must we prohibit $x$ from occurring inside the bounding term $t$? Think about the formula $\forall x \, (x < S(x) \to \varphi(x))$: since $x < S(x)$ holds for *every* natural number $x$, allowing $x$ to appear inside $t$ would disguise an *unbounded* universal quantifier as a bounded one! Requiring $x \notin \mathrm{FV}(t)$ guarantees that once the parameters in $t$ are fixed to natural numbers, the search range $\{0, 1, \dots, t^{\mathfrak{N}} - 1\}$ (or $\{0, \dots, t^{\mathfrak{N}}\}$) is genuinely finite and predetermined.

> [!abstract] Definition: The Arithmetical Hierarchy ($\Delta_0, \Sigma_n, \Pi_n$)
> 1. The class of **bounded formulas**, denoted $\Delta_0$ (and also $\Sigma_0$ or $\Pi_0$), is the smallest class of $\mathcal{L}_A$-formulas containing all atomic formulas ($t_1 = t_2$ and $t_1 < t_2$) and closed under the Boolean connectives ($\neg, \to$, hence also $\land, \lor, \leftrightarrow$) and bounded quantification ($\forall x < t$, $\exists x < t$, $\forall x \le t$, $\exists x \le t$, where $x$ does not occur in $t$).
> 2. Recursively, for every natural number $n \in \mathbb{N}$:
>    - A formula belongs to **$\Sigma_{n+1}$** if it has the form $\exists x_1 \dots \exists x_k \, \psi$ for some $k \ge 0$ and some formula $\psi \in \Pi_n$.
>    - A formula belongs to **$\Pi_{n+1}$** if it has the form $\forall x_1 \dots \forall x_k \, \psi$ for some $k \ge 0$ and some formula $\psi \in \Sigma_n$.

Let us unpack this hierarchy carefully. Because we allow $k = 0$ (an empty block of quantifiers), the classes form an ascending cumulative web:
$$
\Delta_0 = \Sigma_0 = \Pi_0 \subseteq \Sigma_1 \cap \Pi_1, \qquad \text{and} \qquad \Sigma_n \cup \Pi_n \subseteq \Sigma_{n+1} \cap \Pi_{n+1} \quad \text{for all } n \in \mathbb{N}.
$$
At the bottom sit the **$\Delta_0$-formulas**, whose truth value on any tuple of natural numbers can be decided in finitely many steps simply by evaluating terms and checking finitely many cases for each bounded quantifier. One level up sit two dual families:
- **$\Sigma_1$-formulas** have the form $\exists x_1 \dots \exists x_k \, \theta$ with $\theta \in \Delta_0$: they assert the *existence of a finite witness* $(x_1, \dots, x_k)$ satisfying a boundedly checkable property.
- **$\Pi_1$-formulas** have the form $\forall x_1 \dots \forall x_k \, \theta$ with $\theta \in \Delta_0$: they assert a *universal regularity* holding for all tuples, any counterexample to which can be checked in bounded time.

Notice how classical statements of number theory slot naturally into this hierarchy!
- **Divisibility and Primality ($\Delta_0$):** By Proposition 12.2.5(4), $d \mid a$ is equivalent in $\mathfrak{N}$ (and in $\mathsf{PA}$) to the $\Delta_0$-formula $\exists q \le a \, (d \cdot q = a)$. Consequently, the primality predicate
  $$
  \mathrm{Prime}(p) :\equiv \overline{1} < p \land \forall d \le p \, \big((\exists q \le p \, (d \cdot q = p)) \to (d = \overline{1} \lor d = p)\big)
  $$
  is strictly $\Delta_0$!
- **Goldbach's Conjecture ($\Pi_1$):** "Every even number greater than $2$ is the sum of two primes" can be written as
  $$
  \forall n \, \Big( \overline{1} < n \to \exists p \le n + n \, \exists q \le n + n \, \big(\mathrm{Prime}(p) \land \mathrm{Prime}(q) \land n + n = p + q\big) \Big).
  $$
  Every quantifier inside the parentheses is bounded, leaving a single unbounded $\forall n$ out front: Goldbach's Conjecture is a $\Pi_1$-sentence!
- **Infinitude of Primes and Twin Prime Conjecture ($\Pi_2$):** The sentences $\forall n \exists p \, (n < p \land \mathrm{Prime}(p))$ and $\forall n \exists p \, (n < p \land \mathrm{Prime}(p) \land \mathrm{Prime}(S(S(p))))$ each begin with an unbounded $\forall$ followed by an unbounded $\exists$ over a $\Delta_0$ matrix; both are $\Pi_2$-sentences!

> [!figure] Figure Placeholder: Figure 12.3 - Reading the Arithmetical Hierarchy
> *Trace the inclusions from $\Delta_0$ through both branches of the first two levels. Compare the unbounded quantifier blocks in primality, Goldbach's conjecture, and the infinitude of primes, keeping bounded searches inside the matrix.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch12 - Formal Arithmetic and Non-Standard Models/fig_12_3_quantifier_blocks/fig_12_3_quantifier_blocks.webp`

> [!note] Strict Syntactic Classes vs. Equivalence over a Theory $T$
> Notice that we defined $\Sigma_n$ and $\Pi_n$ *syntactically* (in strict prenex-like form over $\Delta_0$). In practice, one often also says that an $\mathcal{L}_A$-formula $\varphi$ is **$\Sigma_n$ over a theory $T$** (or **$T$-provably $\Sigma_n$**) if there exists a strict $\Sigma_n$-formula $\psi$ such that $T \vdash \varphi \leftrightarrow \psi$, and **$\Delta_n$ over $T$** if $\varphi$ is $T$-provably equivalent to both a $\Sigma_n$-formula and a $\Pi_n$-formula. For instance, by Proposition 12.2.5(4), our original unbounded divisibility formula $\exists q \, (d \cdot q = a)$ is strictly $\Sigma_1$, yet it is $\Delta_0$ over $\mathsf{PA}$! Keeping the distinction between *strict syntactic* $\Sigma_1$ and *$T$-provably $\Sigma_1$* crisp will prevent subtle errors throughout this chapter.

## $\Delta_0$-Completeness and $\Sigma_1$-Completeness of $\mathsf{Q}$

We are now ready to prove the central metamathematical engine of Robinson Arithmetic: $\mathsf{Q}$ decides *every* $\Delta_0$-sentence accurately, and therefore proves *every* true $\Sigma_1$-sentence!

> [!theorem] Theorem 12.3.1 ($\Delta_0$-Completeness Theorem)
> For every $\Delta_0$-formula $\varphi(x_1, \dots, x_k)$ (with free variables among $x_1, \dots, x_k$) and every tuple $\vec{n} = (n_1, \dots, n_k) \in \mathbb{N}^k$ (writing $\overline{\vec{n}}$ for $(\overline{n_1}, \dots, \overline{n_k})$):
> 1. If $\mathfrak{N} \models \varphi[\vec{n}]$, then $\mathsf{Q} \vdash \varphi(\overline{\vec{n}})$.
> 2. If $\mathfrak{N} \not\models \varphi[\vec{n}]$, then $\mathsf{Q} \vdash \neg\varphi(\overline{\vec{n}})$.

**Proof:**
We proceed by structural induction on $\Delta_0$-formulas $\varphi$, proving statements (1) and (2) simultaneously for all tuples $\vec{n} \in \mathbb{N}^k$. Observe first that for any $\mathcal{L}_A$-term $t(x_1, \dots, x_k)$, substituting the closed numerals $\overline{\vec{n}}$ yields a closed term $t(\overline{\vec{n}})$ whose value in $\mathfrak{N}$ is $t(\overline{\vec{n}})^{\mathfrak{N}} = t^{\mathfrak{N}}(\vec{n})$; hence by Theorem 12.1.1(c), $\mathsf{Q} \vdash t(\overline{\vec{n}}) = \overline{t^{\mathfrak{N}}(\vec{n})}$.

- **Case 1: Atomic equality $\varphi \equiv (t_1 = t_2)$.**
  Let $m_1 = t_1^{\mathfrak{N}}(\vec{n})$ and $m_2 = t_2^{\mathfrak{N}}(\vec{n})$. By Theorem 12.1.1(c), $\mathsf{Q} \vdash t_1(\overline{\vec{n}}) = \overline{m_1}$ and $\mathsf{Q} \vdash t_2(\overline{\vec{n}}) = \overline{m_2}$.
  - If $\mathfrak{N} \models (t_1 = t_2)[\vec{n}]$, then $m_1 = m_2$, so $\overline{m_1}$ and $\overline{m_2}$ are the exact same numeral. By symmetry (E2) and transitivity (E3), $\mathsf{Q} \vdash t_1(\overline{\vec{n}}) = t_2(\overline{\vec{n}})$.
  - If $\mathfrak{N} \not\models (t_1 = t_2)[\vec{n}]$, then $m_1 \neq m_2$. By Theorem 12.1.1(d), $\mathsf{Q} \vdash \overline{m_1} \neq \overline{m_2}$. Combining this with $t_1(\overline{\vec{n}}) = \overline{m_1}$ and $t_2(\overline{\vec{n}}) = \overline{m_2}$ via (E2)–(E3) yields $\mathsf{Q} \vdash \neg(t_1(\overline{\vec{n}}) = t_2(\overline{\vec{n}}))$.

- **Case 2: Atomic inequality $\varphi \equiv (t_1 < t_2)$.**
  Again let $m_i = t_i^{\mathfrak{N}}(\vec{n})$ for $i = 1, 2$. By Theorem 12.1.1(c) and equality congruence (E4) for $<$,
  $$
  \mathsf{Q} \vdash t_1(\overline{\vec{n}}) < t_2(\overline{\vec{n}}) \leftrightarrow \overline{m_1} < \overline{m_2}.
  $$
  - If $\mathfrak{N} \models (t_1 < t_2)[\vec{n}]$, then $m_1 < m_2$, so Theorem 12.1.1(f) gives $\mathsf{Q} \vdash \overline{m_1} < \overline{m_2}$, whence $\mathsf{Q} \vdash t_1(\overline{\vec{n}}) < t_2(\overline{\vec{n}})$.
  - If $\mathfrak{N} \not\models (t_1 < t_2)[\vec{n}]$, then $m_1 \ge m_2$, so Theorem 12.1.1(f) gives $\mathsf{Q} \vdash \neg(\overline{m_1} < \overline{m_2})$, whence $\mathsf{Q} \vdash \neg(t_1(\overline{\vec{n}}) < t_2(\overline{\vec{n}}))$.

- **Case 3: Negation $\varphi \equiv \neg\psi$.**
  - If $\mathfrak{N} \models \neg\psi[\vec{n}]$, then $\mathfrak{N} \not\models \psi[\vec{n}]$, so the inductive hypothesis (2) for $\psi$ immediately yields $\mathsf{Q} \vdash \neg\psi(\overline{\vec{n}})$.
  - If $\mathfrak{N} \not\models \neg\psi[\vec{n}]$, then $\mathfrak{N} \models \psi[\vec{n}]$, so the inductive hypothesis (1) for $\psi$ gives $\mathsf{Q} \vdash \psi(\overline{\vec{n}})$. Using the propositional theorem $\alpha \to \neg\neg\alpha$ of $\mathcal{H}_1$, we obtain $\mathsf{Q} \vdash \neg\neg\psi(\overline{\vec{n}})$.

- **Case 4: Implication $\varphi \equiv (\psi \to \chi)$.**
  - If $\mathfrak{N} \models (\psi \to \chi)[\vec{n}]$, then either $\mathfrak{N} \not\models \psi[\vec{n}]$ or $\mathfrak{N} \models \chi[\vec{n}]$. In the first subcase, the inductive hypothesis gives $\mathsf{Q} \vdash \neg\psi(\overline{\vec{n}})$, and the propositional theorem $\neg\alpha \to (\alpha \to \beta)$ yields $\mathsf{Q} \vdash \psi(\overline{\vec{n}}) \to \chi(\overline{\vec{n}})$. In the second subcase, the inductive hypothesis gives $\mathsf{Q} \vdash \chi(\overline{\vec{n}})$, and axiom (L1) yields $\mathsf{Q} \vdash \psi(\overline{\vec{n}}) \to \chi(\overline{\vec{n}})$.
  - If $\mathfrak{N} \not\models (\psi \to \chi)[\vec{n}]$, then $\mathfrak{N} \models \psi[\vec{n}]$ and $\mathfrak{N} \not\models \chi[\vec{n}]$. The inductive hypothesis gives $\mathsf{Q} \vdash \psi(\overline{\vec{n}})$ and $\mathsf{Q} \vdash \neg\chi(\overline{\vec{n}})$. By the propositional theorem $\alpha \to (\neg\beta \to \neg(\alpha \to \beta))$, we conclude $\mathsf{Q} \vdash \neg(\psi(\overline{\vec{n}}) \to \chi(\overline{\vec{n}}))$.

  (Since $\lor, \land, \leftrightarrow$ are defined abbreviations in terms of $\neg$ and $\to$, Cases 3 and 4 automatically handle all Boolean connectives!)

- **Case 5: Bounded universal quantification $\varphi(\vec{x}) \equiv \forall y < t(\vec{x}) \, \psi(y, \vec{x})$, where $y$ does not occur in $t$.**
  Let $m = t^{\mathfrak{N}}(\vec{n})$. By Theorem 12.1.1(c), $\mathsf{Q} \vdash t(\overline{\vec{n}}) = \overline{m}$, so by (E4),
  $$
  \mathsf{Q} \vdash \forall y \, \big(y < t(\overline{\vec{n}}) \leftrightarrow y < \overline{m}\big). \tag{$\dagger$}
  $$
  - *Subcase 5a: $\mathfrak{N} \models (\forall y < t \, \psi)[\vec{n}]$.* Then for every natural number $j < m$, we have $\mathfrak{N} \models \psi[j, \vec{n}]$. By the inductive hypothesis (1) applied to $\psi$, we have $\mathsf{Q} \vdash \psi(\overline{j}, \overline{\vec{n}})$ for each $j \in \{0, 1, \dots, m-1\}$.
    - If $m = 0$: By (Q8), $\mathsf{Q} \vdash \forall y \, \neg(y < \overline{0})$, hence $\mathsf{Q} \vdash \forall y \, (y < \overline{0} \to \psi(y, \overline{\vec{n}}))$. Applying $(\dagger)$ yields $\mathsf{Q} \vdash \forall y < t(\overline{\vec{n}}) \, \psi(y, \overline{\vec{n}})$.
    - If $m \ge 1$: Argue inside $\mathsf{Q}$ for an arbitrary variable $y$ assuming $y < t(\overline{\vec{n}})$. By $(\dagger)$, $y < \overline{m}$. By the **Bounded Quantifier Lemma** (Theorem 12.1.1(e)),
      $$
      y = \overline{0} \lor y = \overline{1} \lor \dots \lor y = \overline{m-1}.
      $$
      For each $j \in \{0, \dots, m-1\}$, the equality $y = \overline{j}$ combined with $\mathsf{Q} \vdash \psi(\overline{j}, \overline{\vec{n}})$ and equality substitution gives $\psi(y, \overline{\vec{n}})$. By finite disjunction elimination (proof by cases in $\mathcal{H}_1$) and Generalization on $y$, we deduce $\mathsf{Q} \vdash \forall y < t(\overline{\vec{n}}) \, \psi(y, \overline{\vec{n}})$.
  - *Subcase 5b: $\mathfrak{N} \not\models (\forall y < t \, \psi)[\vec{n}]$.* Then there exists a specific natural number $j < m$ such that $\mathfrak{N} \not\models \psi[j, \vec{n}]$. By Theorem 12.1.1(f), $\mathsf{Q} \vdash \overline{j} < \overline{m}$, so by $(\dagger)$, $\mathsf{Q} \vdash \overline{j} < t(\overline{\vec{n}})$. By the inductive hypothesis (2) for $\psi$, $\mathsf{Q} \vdash \neg\psi(\overline{j}, \overline{\vec{n}})$. Instantiating $\forall y \, (y < t(\overline{\vec{n}}) \to \psi(y, \overline{\vec{n}}))$ at $\overline{j}$ via (Q1-logic) gives
    $$
    \mathsf{Q} \vdash \big(\forall y < t(\overline{\vec{n}}) \, \psi(y, \overline{\vec{n}})\big) \to \big(\overline{j} < t(\overline{\vec{n}}) \to \psi(\overline{j}, \overline{\vec{n}})\big).
    $$
    Since $\mathsf{Q}$ proves $\overline{j} < t(\overline{\vec{n}})$ and $\neg\psi(\overline{j}, \overline{\vec{n}})$, propositional contraposition in $\mathcal{H}_1$ yields $\mathsf{Q} \vdash \neg \forall y < t(\overline{\vec{n}}) \, \psi(y, \overline{\vec{n}})$.

- **Case 6: Remaining bounded quantifiers ($\exists y < t$, $\forall y \le t$, $\exists y \le t$).**
  First, observe that in pure first-order logic, $\exists y < t \, \psi$ is logically equivalent to $\neg \forall y < t \, \neg\psi$, so $\exists y < t$ reduces directly to Cases 3 and 5. Second, by axiom (Q9) ($\forall y \forall z \, (y < S(z) \leftrightarrow y \le z)$), inside $\mathsf{Q}$ the bounded quantifiers $\forall y \le t \, \psi$ and $\exists y \le t \, \psi$ are provably equivalent to $\forall y < S(t) \, \psi$ and $\exists y < S(t) \, \psi$ (with $y$ still not occurring in $S(t)$), so they follow immediately from the strict cases (or identically via the $\le$ clause of Theorem 12.1.1(e)).

This completes the structural induction and proves the theorem. $\blacksquare$

Now watch how effortlessly $\Sigma_1$-Completeness drops out of $\Delta_0$-Completeness—in just three lines!

> [!theorem] Theorem 12.3.2 ($\Sigma_1$-Completeness Theorem for $\mathsf{Q}$)
> For every $\Sigma_1$-sentence $\sigma$, if $\mathfrak{N} \models \sigma$, then $\mathsf{Q} \vdash \sigma$. Consequently, every theory $T$ extending $\mathsf{Q}$ (in particular, $\mathsf{PA}$) proves every true $\Sigma_1$-sentence.

**Proof:**
Write $\sigma \equiv \exists x_1 \dots \exists x_k \, \psi(x_1, \dots, x_k)$, where $\psi \in \Delta_0$ has free variables among $x_1, \dots, x_k$. Since $\mathfrak{N} \models \sigma$, there exists a witness tuple $(n_1, \dots, n_k) \in \mathbb{N}^k$ such that $\mathfrak{N} \models \psi[n_1, \dots, n_k]$. By Theorem 12.3.1 ($\Delta_0$-Completeness),
$$
\mathsf{Q} \vdash \psi(\overline{n_1}, \dots, \overline{n_k}).
$$
Recall from Chapter 2 that for any formula $\alpha$ and closed term $t$, existential introduction $\alpha[t/x] \to \exists x \, \alpha$ is a theorem of $\mathcal{H}_1$ (as the contrapositive of (Q1-logic) applied to $\neg\alpha$). Applying existential introduction $k$ times—for $\overline{n_k}, \dots, \overline{n_1}$ in turn—yields $\mathsf{Q} \vdash \exists x_1 \dots \exists x_k \, \psi(x_1, \dots, x_k)$, i.e., $\mathsf{Q} \vdash \sigma$. $\blacksquare$

Pause and reflect on the profound consequences of Theorem 12.3.2.

> [!theorem] Corollary 12.3.3 ($\Sigma_1$-Equivalence and $\Pi_1$-Refutability)
> 1. Let $T$ be any sound $\mathcal{L}_A$-theory extending $\mathsf{Q}$ (meaning $\mathfrak{N} \models T$, for instance $T = \mathsf{Q}$ or $T = \mathsf{PA}$). Then for every $\Sigma_1$-sentence $\sigma$,
>    $$
>    T \vdash \sigma \iff \mathfrak{N} \models \sigma \iff \mathsf{Q} \vdash \sigma.
>    $$
> 2. Every **false** $\Pi_1$-sentence $\pi$ (that is, $\mathfrak{N} \not\models \pi$) is **refutable** in $\mathsf{Q}$: $\mathsf{Q} \vdash \neg\pi$.

**Proof:**
1. If $\mathfrak{N} \models \sigma$, then $\mathsf{Q} \vdash \sigma$ by Theorem 12.3.2, hence $T \vdash \sigma$ since $T \supseteq \mathsf{Q}$. Conversely, if $T \vdash \sigma$, then since $\mathfrak{N} \models T$, the Soundness Theorem of Chapter 2 gives $\mathfrak{N} \models \sigma$.
2. Write $\pi \equiv \forall x_1 \dots \forall x_k \, \psi(x_1, \dots, x_k)$ with $\psi \in \Delta_0$. Since $\mathfrak{N} \not\models \pi$, we have $\mathfrak{N} \models \exists x_1 \dots \exists x_k \, \neg\psi(x_1, \dots, x_k)$, which is a true $\Sigma_1$-sentence (as $\neg\psi \in \Delta_0$). By Theorem 12.3.2, $\mathsf{Q} \vdash \exists x_1 \dots \exists x_k \, \neg\psi(x_1, \dots, x_k)$. Since $\exists x_1 \dots \exists x_k \, \neg\psi$ is logically equivalent in $\mathcal{H}_1$ to $\neg \forall x_1 \dots \forall x_k \, \psi \equiv \neg\pi$, we conclude $\mathsf{Q} \vdash \neg\pi$. $\blacksquare$

Look at what Corollary 12.3.3(2) says about famous unsolved problems like **Goldbach's Conjecture**! Because Goldbach's Conjecture is a $\Pi_1$-sentence, if it happens to be *false*, then there exists a concrete even counterexample $2n \ge 4$, and finite checking inside $\mathsf{Q}$ is *guaranteed* to refute Goldbach's Conjecture! Flip that around: if anyone ever proves that Goldbach's Conjecture is independent of $\mathsf{PA}$ (assuming $\mathsf{PA}$ is consistent), then Goldbach's Conjecture *must be true in $\mathfrak{N}$*—because if it were false, $\mathsf{Q}$ (and hence $\mathsf{PA}$) would have refuted it!

## Limits of $\mathsf{Q}$, Consistency vs. $\Sigma_1$-Soundness, and Bounded Collection

Theorem 12.3.2 marks a sharp cliff in provability: while $\mathsf{Q}$ proves all *true* $\Sigma_1$-sentences and refutes all *false* $\Pi_1$-sentences, it fails completely on the dual side—it does *not* prove all true $\Pi_1$-sentences and does *not* refute all false $\Sigma_1$-sentences. Even more subtly, this asymmetry reveals an important gradation in how faithful a formal theory is to $\mathfrak{N}$.

> [!abstract] Definition: Consistency, $\Sigma_1$-Soundness, and Soundness
> Let $T$ be an $\mathcal{L}_A$-theory.
> - $T$ is **consistent** if $T \nvdash \bot$ (where $\bot :\equiv (0 = S(0))$).
> - $T$ is **$\Sigma_1$-sound** if for every $\Sigma_1$-sentence $\sigma$, $T \vdash \sigma \implies \mathfrak{N} \models \sigma$.
> - $T$ is **sound** (with respect to $\mathfrak{N}$) if for every $\mathcal{L}_A$-sentence $\varphi$, $T \vdash \varphi \implies \mathfrak{N} \models \varphi$ (equivalently, $\mathfrak{N} \models T$).

> [!theorem] Proposition 12.3.4 (Limits of $\mathsf{Q}$ and Separation of $\Sigma_1$-Soundness from Consistency)
> 1. $\mathsf{Q}$ is **not** $\Pi_1$-complete: there exists a true $\Pi_1$-sentence $\pi$ such that $\mathsf{Q} \nvdash \pi$ (and dually, a false $\Sigma_1$-sentence $\sigma$ such that $\mathsf{Q} \nvdash \neg\sigma$).
> 2. For every $\mathcal{L}_A$-theory $T$,
>    $$
>    T \text{ is sound} \implies T \text{ is } \Sigma_1\text{-sound} \implies T \text{ is consistent}.
>    $$
> 3. The second implication is **strict** even for theories extending $\mathsf{Q}$: there exists a consistent theory $T \supseteq \mathsf{Q}$ that is **not** $\Sigma_1$-sound.

**Proof:**
1. The sentence $\pi :\equiv \forall x \forall y \, (x + y = y + x)$ is $\Pi_1$ and true in $\mathfrak{N}$, yet $\mathsf{Q} \nvdash \pi$ by Theorem 12.1.2. Dually, $\sigma :\equiv \exists x \exists y \, (x + y \neq y + x)$ is $\Sigma_1$ and false in $\mathfrak{N}$, yet $\mathsf{Q} \nvdash \neg\sigma$ (since $\neg\sigma$ is logically equivalent to $\pi$, which fails in $\mathfrak{M}$).
2. If $T$ is sound, then every sentence provable in $T$ is true in $\mathfrak{N}$; in particular every $\Sigma_1$-sentence provable in $T$ is true in $\mathfrak{N}$, so $T$ is $\Sigma_1$-sound. Next, suppose $T$ is $\Sigma_1$-sound. Observe that $\bot \equiv (0 = S(0))$ is an atomic (hence $\Delta_0$, hence $\Sigma_1$) sentence with $\mathfrak{N} \not\models \bot$. By $\Sigma_1$-soundness, $T \nvdash \bot$, so $T$ is consistent.
3. Consider the theory $T := \mathsf{Q} \cup \{ \exists x \, (x = S(x)) \}$. By Theorem 12.1.2, the structure $\mathfrak{M}$ satisfies $\mathfrak{M} \models \mathsf{Q}$ and $S^{\mathfrak{M}}(a) = a$, so $\mathfrak{M} \models T$. By the Soundness Theorem of Chapter 2, $T$ is consistent! Yet $\sigma :\equiv \exists x \, (x = S(x))$ is a $\Sigma_1$-sentence with $T \vdash \sigma$ and $\mathfrak{N} \not\models \sigma$. Therefore $T$ is consistent, extends $\mathsf{Q}$, and is *not* $\Sigma_1$-sound. $\blacksquare$

Wait until Chapter 15: there, Gödel's Second Incompleteness Theorem will exhibit a far deeper example of a consistent theory that is not $\Sigma_1$-sound—namely $\mathsf{PA} \cup \{\neg\mathrm{Con}(\mathsf{PA})\}$, a theory extending *full Peano Arithmetic* that proves the false $\Sigma_1$-sentence asserting that $\mathsf{PA}$ is inconsistent!

Before moving to worked examples, let us prove one vital structural theorem about $\Sigma_1$-formulas inside $\mathsf{PA}$ itself. Over pure first-order logic, the $\Sigma_1$ class is closed under $\land$, $\lor$, $\exists x$, and bounded $\exists x < t$, because you can pull existential quantifiers across those operations (Problem 12.3.2). What happens, however, if you place a *bounded universal quantifier* $\forall x < t$ in front of a $\Sigma_1$-formula $\exists y \, \theta(x, y, \vec{p})$? To push $\forall x < t$ *inside* $\exists y$, you need a *uniform bound* $w$ large enough to cover the witnesses $y$ for *all* $x < t$ simultaneously! Robinson Arithmetic cannot do this, because it lacks induction—but $\mathsf{PA}$ can!

> [!theorem] Theorem 12.3.5 (Bounded $\Sigma_1$-Collection in $\mathsf{PA}$)
> For every $\Delta_0$-formula $\theta(x, y, \vec{p})$ and every $\mathcal{L}_A$-term $t$ in which $x, y, w$ do not occur (with $w$ a fresh variable),
> $$
> \mathsf{PA} \vdash \forall \vec{p} \, \Big( \forall x < t \, \exists y \, \theta(x, y, \vec{p}) \leftrightarrow \exists w \, \forall x < t \, \exists y < w \, \theta(x, y, \vec{p}) \Big).
> $$

**Proof:**
The backward implication ($\leftarrow$) holds in pure first-order logic: if there exists $w$ such that for all $x < t$ there exists $y < w$ satisfying $\theta(x, y, \vec{p})$, then dropping the condition $y < w$ immediately gives $\forall x < t \, \exists y \, \theta(x, y, \vec{p})$.

For the forward implication ($\to$), we prove the stronger universal statement
$$
\forall z \, \Big( \forall x < z \, \exists y \, \theta(x, y, \vec{p}) \to \exists w \, \forall x < z \, \exists y < w \, \theta(x, y, \vec{p}) \Big)
$$
by formal induction on $z$ (with parameters $\vec{p}$), and then instantiate $z = t$ via (Q1-logic).
- *Base case ($z = 0$):* Take $w = 0$. By (Q8), $\forall x \, \neg(x < 0)$, so $\forall x < 0 \, \exists y < 0 \, \theta(x, y, \vec{p})$ holds vacuously.
- *Inductive step ($z \to S(z)$):* Assume the implication holds for $z$, and suppose $\forall x < S(z) \, \exists y \, \theta(x, y, \vec{p})$.
  - For every $x < z$, axiom (Q9) gives $x < S(z)$, whence $\exists y \, \theta(x, y, \vec{p})$. Thus $\forall x < z \, \exists y \, \theta(x, y, \vec{p})$ holds, so by the inductive hypothesis there exists $w_0$ such that
    $$
    \forall x < z \, \exists y < w_0 \, \theta(x, y, \vec{p}).
    $$
  - Moreover, since $z = z$, axiom (Q9) gives $z < S(z)$, so our hypothesis yields some $y_0$ satisfying $\theta(z, y_0, \vec{p})$.
  - Now set $w := S(w_0 + y_0)$. By Theorem 12.2.2, $w_0 \le w_0 + y_0 < S(w_0 + y_0) = w$ and $y_0 \le w_0 + y_0 < S(w_0 + y_0) = w$.
  - Let $x$ be any element with $x < S(z)$. By (Q9), either $x < z$ or $x = z$. If $x < z$, our choice of $w_0$ gives $y < w_0$ with $\theta(x, y, \vec{p})$, and transitivity of $<$ yields $y < w$. If $x = z$, then $y_0 < w$ satisfies $\theta(x, y_0, \vec{p})$.
  - Therefore $\forall x < S(z) \, \exists y < w \, \theta(x, y, \vec{p})$, witnessing $\exists w \, \forall x < S(z) \, \exists y < w \, \theta(x, y, \vec{p})$.

Instantiating the resulting universal formula at $z = t$ completes the proof. $\blacksquare$

Look at the right-hand side of Theorem 12.3.5: $\exists w \, \forall x < t \, \exists y < w \, \theta(x, y, \vec{p})$ has a single unbounded existential quantifier $\exists w$ followed by a $\Delta_0$-formula—so it is **strictly $\Sigma_1$**! Thus, inside $\mathsf{PA}$, the $\Sigma_1$ class is closed under bounded universal quantification as well.

> [!note] Looking Ahead to Chapters 13, 14, and 15
> Why have we devoted such care to $\Delta_0$ and $\Sigma_1$ formulas? Three threads in the upcoming chapters converge right here:
> 1. **Computability (Chapter 13):** A set $A \subseteq \mathbb{N}$ defined by a $\Delta_0$-formula is always *decidable* (computable), while the sets definable by $\Sigma_1$-formulas turn out to be *precisely* the **computably enumerable** (semi-decidable) sets—those for which membership can be confirmed by a finite search for a witness.
> 2. **Arithmetization of Syntax (Chapter 14):** When we encode formal proofs of a theory $T$ by natural numbers using Gödel numbering, the proof-checking relation $\mathrm{Proof}_T(p, x)$ ("$p$ encodes a valid $T$-proof of the formula with Gödel number $x$") will be expressible by a $\Delta_0$-formula (up to equivalence via Gödel's $\beta$-function), so the provability predicate $\mathrm{Prov}_T(x) :\equiv \exists p \, \mathrm{Proof}_T(p, x)$ is $\Sigma_1$! Theorem 12.3.2 ($\Sigma_1$-Completeness) then immediately delivers the first Hilbert–Bernays–Löb Derivability Condition: whenever $T \vdash \varphi$, we have $\mathsf{Q} \vdash \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$.
> 3. **Gödel's Second Incompleteness Theorem (Chapter 15):** Even better, the entire proof of Theorem 12.3.2 can be *formalized inside $\mathsf{PA}$ itself*, yielding **Formalized $\Sigma_1$-Completeness**: $\mathsf{PA} \vdash \sigma \to \mathrm{Prov}_{\mathsf{PA}}(\overline{\ulcorner \sigma \urcorner})$ for every $\Sigma_1$-sentence $\sigma$. Taking $\sigma$ to be $\mathrm{Prov}_{\mathsf{PA}}(\overline{\ulcorner \varphi \urcorner})$ yields the crucial third Derivability Condition $\Box \varphi \to \Box\Box \varphi$ that drives Gödel's Second Incompleteness Theorem and Löb's Theorem!

> [!example] Example: $\Delta_0$-Formulas for Primality and Explicit $\mathsf{Q}$-Derivations of $\mathrm{Prime}(\overline{3})$ and $\neg\mathrm{Prime}(\overline{6})$
> Consider the $\Delta_0$-formula
> $$
> \mathrm{Prime}(p) :\equiv \overline{1} < p \land \forall d \le p \, \Big( \big(\exists q \le p \, (d \cdot q = p)\big) \to (d = \overline{1} \lor d = p) \Big).
> $$
> 1. Verify that $\mathrm{Prime}(p)$ defines the set of prime numbers in $\mathfrak{N}$ (and is equivalent in $\mathsf{PA}$ to the unbounded definition of Problem 12.2.2).
> 2. Trace explicitly how the proof of Theorem 12.3.1 produces formal $\mathsf{Q}$-derivations of $\mathrm{Prime}(\overline{3})$ and $\neg\mathrm{Prime}(\overline{6})$.

**Solution:**
1. For any $p \in \mathbb{N}$ with $p > 1$, Proposition 12.2.5(3)–(4) guarantees that every divisor $d$ of $p$ satisfies $d \le p$, and its complementary quotient $q$ with $d \cdot q = p$ also satisfies $q \le p$. Hence the bounded quantifiers $\forall d \le p$ and $\exists q \le p$ restrict neither the divisors nor the quotients of $p$, so $\mathrm{Prime}(p)$ is equivalent in $\mathsf{PA}$ (and in $\mathfrak{N}$) to the unbounded definition $\overline{1} < p \land \forall d \, (d \mid p \to (d = \overline{1} \lor d = p))$.

2. *Deriving $\mathsf{Q} \vdash \mathrm{Prime}(\overline{3})$:* First, since $1 < 3$, Theorem 12.1.1(f) gives $\mathsf{Q} \vdash \overline{1} < \overline{3}$. Next, to prove the bounded universal conjunct inside $\mathsf{Q}$, suppose $d \le \overline{3}$. By the $\le$ version of the Bounded Quantifier Lemma (Theorem 12.1.1(e)),
   $$
   d = \overline{0} \lor d = \overline{1} \lor d = \overline{2} \lor d = \overline{3}.
   $$
   We check all four cases:
   - If $d = \overline{1}$ or $d = \overline{3}$, the conclusion $d = \overline{1} \lor d = \overline{3}$ holds immediately.
   - If $d = \overline{0}$, suppose $\exists q \le \overline{3} \, (\overline{0} \cdot q = \overline{3})$. By the Bounded Quantifier Lemma, $q \in \{\overline{0}, \overline{1}, \overline{2}, \overline{3}\}$. For each $k \in \{0, 1, 2, 3\}$, Theorem 12.1.1(b) and (d) prove $\overline{0} \cdot \overline{k} = \overline{0} \neq \overline{3}$, giving a contradiction! Thus $\neg \exists q \le \overline{3} \, (\overline{0} \cdot q = \overline{3})$, so the implication holds vacuously.
   - If $d = \overline{2}$, similarly for each $k \in \{0, 1, 2, 3\}$, Theorem 12.1.1(b) and (d) give $\overline{2} \cdot \overline{0} = \overline{0} \neq \overline{3}$, $\overline{2} \cdot \overline{1} = \overline{2} \neq \overline{3}$, $\overline{2} \cdot \overline{2} = \overline{4} \neq \overline{3}$, and $\overline{2} \cdot \overline{3} = \overline{6} \neq \overline{3}$. Thus $\neg \exists q \le \overline{3} \, (\overline{2} \cdot q = \overline{3})$, and again the implication holds vacuously.

   Eliminating the four-way disjunction and generalizing on $d$ yields $\mathsf{Q} \vdash \mathrm{Prime}(\overline{3})$.

   *Deriving $\mathsf{Q} \vdash \neg\mathrm{Prime}(\overline{6})$:* Notice how much shorter refutation of a universal formula is—we only need *one* counterexample! By Theorem 12.1.1(b), (d), and (f), $\mathsf{Q}$ proves:
   - $\overline{2} \le \overline{6}$ and $\overline{3} \le \overline{6}$,
   - $\overline{2} \cdot \overline{3} = \overline{6}$ (hence $\exists q \le \overline{6} \, (\overline{2} \cdot q = \overline{6})$ by existential introduction at $\overline{3}$),
   - $\overline{2} \neq \overline{1}$ and $\overline{2} \neq \overline{6}$ (hence $\neg(\overline{2} = \overline{1} \lor \overline{2} = \overline{6})$).

   Instantiating the universal quantifier in $\mathrm{Prime}(\overline{6})$ at $d = \overline{2}$ therefore produces a contradiction, whence $\mathsf{Q} \vdash \neg\mathrm{Prime}(\overline{6})$. $\blacksquare$

> [!example] Example: $\Sigma_1$-Completeness in Action vs. the $\Pi_1$ Barrier
> Consider the two sentences
> $$
> \sigma :\equiv \exists x \exists y \, \big(0 < x \land 0 < y \land x \cdot x + y \cdot y = \overline{25}\big), \qquad \pi :\equiv \forall x \forall y \, (x + y = y + x).
> $$
> Classify both sentences in the Arithmetical Hierarchy, prove $\mathsf{Q} \vdash \sigma$ directly, and explain the structural reason why the proof strategy for $\sigma$ breaks down completely for $\pi$.

**Solution:**
The matrix $0 < x \land 0 < y \land x \cdot x + y \cdot y = \overline{25}$ is quantifier-free (hence $\Delta_0$), so $\sigma$ is a **$\Sigma_1$-sentence**. Similarly, $x + y = y + x$ is atomic (hence $\Delta_0$), so $\pi$ is a **$\Pi_1$-sentence**.

Since $3^2 + 4^2 = 9 + 16 = 25$ in $\mathbb{N}$, Theorem 12.1.1(a), (b), and (f) give inside $\mathsf{Q}$:
- $\mathsf{Q} \vdash \overline{0} < \overline{3}$ and $\mathsf{Q} \vdash \overline{0} < \overline{4}$;
- $\mathsf{Q} \vdash \overline{3} \cdot \overline{3} = \overline{9}$ and $\mathsf{Q} \vdash \overline{4} \cdot \overline{4} = \overline{16}$;
- $\mathsf{Q} \vdash \overline{3} \cdot \overline{3} + \overline{4} \cdot \overline{4} = \overline{9} + \overline{16} = \overline{25}$.

Conjoining these three theorems and applying existential introduction twice (for $\overline{4}$ and then $\overline{3}$) yields $\mathsf{Q} \vdash \sigma$.

Why does this strategy succeed for $\sigma$ yet fail utterly for $\pi$? To prove a $\Sigma_1$-sentence $\exists x \exists y \, \theta(x, y)$, $\mathsf{Q}$ only needs to inspect *one* concrete witness pair $(\overline{3}, \overline{4})$—and because $\theta$ is $\Delta_0$, verifying that single pair requires only finitely many computations on numerals, all of which $\mathsf{Q}$ performs faithfully! In contrast, to prove the $\Pi_1$-sentence $\pi \equiv \forall x \forall y \, (x + y = y + x)$, a proof must certify the identity for *all* elements of *every* model of $\mathsf{Q}$—including the rogue fixed points $a$ and $b$ in our countermodel $\mathfrak{M}$ of Theorem 12.1.2, where no finite check on numerals can reach! $\blacksquare$

## 12.3 Exercises

### Problem 12.3.1: Effective Decidability of $\Delta_0$-Truth

> [!abstract] Problem Statement
> 1. Describe explicitly a finite recursive evaluation algorithm that, given any $\Delta_0$-formula $\varphi(x_1, \dots, x_k)$ and any tuple $(n_1, \dots, n_k) \in \mathbb{N}^k$, terminates in finitely many steps and outputs $\mathrm{True}$ if $\mathfrak{N} \models \varphi[\vec{n}]$ and $\mathrm{False}$ otherwise.
> 2. Explain how the inductive proof of Theorem 12.3.1 turns into an effective procedure that, given any true $\Delta_0$-sentence $\varphi$, actually constructs a finite Hilbert derivation of $\varphi$ from $\mathsf{Q}$.

### Problem 12.3.2: Closure Properties of $\Sigma_1$-Formulas

> [!abstract] Problem Statement
> Let $\Sigma_1^{\mathrm{FOL}}$ denote the class of $\mathcal{L}_A$-formulas that are logically equivalent (in pure first-order logic) to a strict $\Sigma_1$-formula, and let $\Sigma_1^{\mathsf{PA}}$ denote the class of $\mathcal{L}_A$-formulas that are $\mathsf{PA}$-provably equivalent to a strict $\Sigma_1$-formula.
> 1. Prove that $\Sigma_1^{\mathrm{FOL}}$ is closed under $\land$, $\lor$, unbounded existential quantification $\exists x$, and bounded existential quantification $\exists x < t$ (where $x$ does not occur in $t$).
> 2. Using Theorem 12.3.5 (Bounded $\Sigma_1$-Collection), prove that $\Sigma_1^{\mathsf{PA}}$ is also closed under bounded universal quantification $\forall x < t$ (where $x$ does not occur in $t$).
> 3. Show that $\Sigma_1^{\mathsf{Q}}$ (formulas $\mathsf{Q}$-provably equivalent to a strict $\Sigma_1$-formula) is *not* closed under negation $\neg$.

### Problem 12.3.3: Characterizing Consistency and $\Sigma_1$-Soundness via $\Pi_1$- and $\Pi_2$-Soundness

> [!abstract] Problem Statement
> For a class $\Gamma$ of $\mathcal{L}_A$-sentences, call an $\mathcal{L}_A$-theory $T$ **$\Gamma$-sound** if for every $\varphi \in \Gamma$, $T \vdash \varphi \implies \mathfrak{N} \models \varphi$. Prove that for *every* $\mathcal{L}_A$-theory $T$ extending $\mathsf{Q}$:
> 1. $T$ is consistent if and only if $T$ is $\Pi_1$-sound.
> 2. $T$ is $\Sigma_1$-sound if and only if $T$ is $\Pi_2$-sound.

### Problem 12.3.4: End-Extensions and Absoluteness of $\Delta_0$-Formulas

> [!abstract] Problem Statement
> Let $\mathcal{A}$ and $\mathcal{B}$ be $\mathcal{L}_A$-structures. We say that $\mathcal{B}$ is an **end-extension** of $\mathcal{A}$, written $\mathcal{A} \subseteq_{\mathrm{end}} \mathcal{B}$, if $\mathcal{A}$ is a substructure of $\mathcal{B}$ (meaning $A \subseteq B$, $0^{\mathcal{A}} = 0^{\mathcal{B}}$, the functions $S^{\mathcal{B}}, +^{\mathcal{B}}, \cdot^{\mathcal{B}}$ restrict to $S^{\mathcal{A}}, +^{\mathcal{A}}, \cdot^{\mathcal{A}}$ on $A$, and $<^{\mathcal{A}} = <^{\mathcal{B}} \cap (A \times A)$) and moreover $A$ is downward-closed in $B$: whenever $a \in A$, $b \in B$, and $b <^{\mathcal{B}} a$, we have $b \in A$.
>
> Assuming $\mathcal{A} \subseteq_{\mathrm{end}} \mathcal{B}$, prove by structural induction on formulas that for every tuple $\vec{a} \in A^k$:
> 1. (**$\Delta_0$-Absoluteness**) For every $\Delta_0$-formula $\varphi(\vec{x})$, $\mathcal{A} \models \varphi[\vec{a}] \iff \mathcal{B} \models \varphi[\vec{a}]$.
> 2. (**Upward Absoluteness of $\Sigma_1$**) For every $\Sigma_1$-formula $\varphi(\vec{x})$, $\mathcal{A} \models \varphi[\vec{a}] \implies \mathcal{B} \models \varphi[\vec{a}]$.
> 3. (**Downward Absoluteness of $\Pi_1$**) For every $\Pi_1$-formula $\varphi(\vec{x})$, $\mathcal{B} \models \varphi[\vec{a}] \implies \mathcal{A} \models \varphi[\vec{a}]$.

### Problem 12.3.5: The Strong Collection Schema in $\mathsf{PA}$

> [!abstract] Problem Statement
> Generalize Theorem 12.3.5 to arbitrary $\mathcal{L}_A$-formulas by proving the **Strong Collection Schema** in $\mathsf{PA}$: for *every* $\mathcal{L}_A$-formula $\theta(x, y, \vec{p})$ (not necessarily $\Delta_0$!) and every term $t$ not containing $x, y, w$,
> $$
> \mathsf{PA} \vdash \forall \vec{p} \, \exists w \, \forall x < t \, \big(\exists y \, \theta(x, y, \vec{p}) \to \exists y < w \, \theta(x, y, \vec{p})\big).
> $$
> Deduce that inside $\mathsf{PA}$, every $\mathcal{L}_A$-definable function on a bounded domain is bounded: if $\mathsf{PA} \vdash \forall \vec{p} \, \forall x < t \, \exists! y \, \varphi(x, y, \vec{p})$, then $\mathsf{PA} \vdash \forall \vec{p} \, \exists w \, \forall x < t \, \exists y < w \, \varphi(x, y, \vec{p})$.

### Problem 12.3.6: Model-Theoretic Preservation Under $\mathsf{Q}$

> [!abstract] Problem Statement
> Using Theorems 12.3.1–12.3.2 and Soundness of first-order logic:
> 1. Prove that for every model $\mathcal{M} \models \mathsf{Q}$ and every $\Sigma_1$-sentence $\sigma$, $\mathfrak{N} \models \sigma \implies \mathcal{M} \models \sigma$.
> 2. Prove that for every model $\mathcal{M} \models \mathsf{Q}$ and every $\Pi_1$-sentence $\pi$, $\mathcal{M} \models \pi \implies \mathfrak{N} \models \pi$.
> 3. Exhibit explicit counterexamples showing that the converses of both (1) and (2) fail over $\mathsf{Q}$.

---

# 12.4 Non-Standard Models of Arithmetic

In Section 12.1 we easily built a non-standard model $\mathfrak{M}$ of $\mathsf{Q}$ by adjoining two fixed points $a$ and $b$ of successor—but $\mathsf{Q}$ had no induction at all, so $\mathfrak{M}$ failed even elementary laws like $x \neq S(x)$ and $x + y = y + x$. Once we restore the full First-Order Induction Axiom Schema in $\mathsf{PA}$ (Section 12.2), you might naturally hope that all such pathologies disappear and that $\mathfrak{N}$ is the *only* model of $\mathsf{PA}$ up to isomorphism—just as Dedekind's Categoricity Theorem guaranteed for second-order Peano arithmetic in Chapter 4.

Prepare for one of the great shocks of twentieth-century mathematics. Not only does $\mathsf{PA}$ have non-standard models—**even True Arithmetic**
$$
\mathrm{Th}(\mathfrak{N}) := \{ \sigma \mid \sigma \text{ is an } \mathcal{L}_A\text{-sentence and } \mathfrak{N} \models \sigma \},
$$
the complete, maximally strong first-order theory containing *every single first-order truth* of $\mathfrak{N}$ (including $\mathsf{PA}$, Goldbach's Conjecture if true, the Twin Prime Conjecture if true, and every true first-order theorem ever to be discovered!), **cannot pin down $\mathfrak{N}$ up to isomorphism!** Even more astonishingly, even though non-standard models of $\mathsf{PA}$ contain weird "infinite numbers," we can determine the *exact linear order type* of every single countable non-standard model of $\mathsf{PA}$ down to the last detail!

## Existence of Non-Standard Models via Compactness

Let us recall the two crown jewels of Chapter 2's model theory: the **Compactness Theorem** (a first-order theory has a model if and only if every finite subset has a model) and the **Downward and Upward Löwenheim–Skolem Theorems** (a theory in a countable language with an infinite model has models of *every* infinite cardinality $\kappa \ge \aleph_0$). Watch how effortlessly they shatter categoricity!

> [!theorem] Theorem 12.4.1 (Existence of Non-Standard Models of $\mathrm{Th}(\mathfrak{N})$ and $\mathsf{PA}$)
> For every infinite cardinal $\kappa \ge \aleph_0$, there exists an $\mathcal{L}_A$-structure $\mathcal{M}_\kappa$ of cardinality $|M_\kappa| = \kappa$ such that $\mathcal{M}_\kappa \models \mathrm{Th}(\mathfrak{N})$ (hence $\mathcal{M}_\kappa \models \mathsf{PA}$ and $\mathcal{M}_\kappa \equiv \mathfrak{N}$), yet $\mathcal{M}_\kappa \not\cong \mathfrak{N}$. In particular, there exist **countable** non-standard models of $\mathrm{Th}(\mathfrak{N})$ and of $\mathsf{PA}$.

**Proof:**
Expand the language $\mathcal{L}_A$ by adjoining a single fresh constant symbol $c$ to form the countable language $\mathcal{L}_A(c) := \mathcal{L}_A \cup \{c\}$. Consider the $\mathcal{L}_A(c)$-theory
$$
\Gamma := \mathrm{Th}(\mathfrak{N}) \cup \{ \overline{n} < c \mid n \in \mathbb{N} \}.
$$
We first verify that $\Gamma$ is finitely satisfiable. Let $\Gamma_0 \subseteq \Gamma$ be any finite subset. Since $\Gamma_0$ is finite, only finitely many sentences of the form $\overline{n} < c$ appear in $\Gamma_0$; let $N \in \mathbb{N}$ be the largest such $n$ (or set $N = 0$ if none appear). Expand the standard model $\mathfrak{N}$ to an $\mathcal{L}_A(c)$-structure $\mathfrak{N}_N := (\mathfrak{N}, c^{\mathfrak{N}_N})$ by setting $c^{\mathfrak{N}_N} := N + 1$. Since $\mathfrak{N} \models \mathrm{Th}(\mathfrak{N})$ and $n < N + 1$ for every $n \le N$, we have $\mathfrak{N}_N \models \Gamma_0$.

Because every finite subset of $\Gamma$ has a model, the **Compactness Theorem** (Chapter 2) guarantees that $\Gamma$ itself has a model $\mathcal{M}^*$. Notice that $\mathcal{M}^*$ must be infinite, since $\Gamma \supseteq \mathsf{Q}$ proves $\overline{m} \neq \overline{n}$ for all $m \neq n$ (Theorem 12.1.1(d)), forcing the interpretations $\overline{n}^{\mathcal{M}^*}$ ($n \in \mathbb{N}$) to be pairwise distinct. Since $\mathcal{L}_A(c)$ is countable and $\Gamma$ has an infinite model, the **Downward and Upward Löwenheim–Skolem Theorems** (Chapter 2) yield, for every infinite cardinal $\kappa \ge \aleph_0$, a model $\mathcal{M}^*_\kappa \models \Gamma$ of cardinality $|M_\kappa| = \kappa$.

Let $\mathcal{M}_\kappa := \mathcal{M}^*_\kappa \upharpoonright \mathcal{L}_A$ be the $\mathcal{L}_A$-reduct obtained by forgetting the interpretation of $c$. Then $|M_\kappa| = \kappa$ and $\mathcal{M}_\kappa \models \mathrm{Th}(\mathfrak{N})$ (and hence $\mathcal{M}_\kappa \models \mathsf{PA}$, since $\mathsf{PA} \subseteq \mathrm{Th}(\mathfrak{N})$).

It remains to prove that $\mathcal{M}_\kappa \not\cong \mathfrak{N}$ (for $\kappa > \aleph_0$ this is already immediate by cardinality, but for $\kappa = \aleph_0$ we need the constant $c$!). Suppose for contradiction that $f : \mathfrak{N} \xrightarrow{\sim} \mathcal{M}_\kappa$ were an $\mathcal{L}_A$-isomorphism. By metalevel induction on $n \in \mathbb{N}$, $f$ must fix every numeral: $f(0) = 0^{\mathcal{M}_\kappa} = \overline{0}^{\mathcal{M}_\kappa}$, and if $f(n) = \overline{n}^{\mathcal{M}_\kappa}$ then
$$
f(n + 1) = f(S^{\mathfrak{N}}(n)) = S^{\mathcal{M}_\kappa}(f(n)) = S^{\mathcal{M}_\kappa}(\overline{n}^{\mathcal{M}_\kappa}) = \overline{n+1}^{\mathcal{M}_\kappa}.
$$
Since $f$ is surjective onto $M_\kappa$, there exists some $m \in \mathbb{N}$ such that $f(m) = c^{\mathcal{M}^*_\kappa}$, which means $c^{\mathcal{M}^*_\kappa} = \overline{m}^{\mathcal{M}_\kappa}$. However, $\mathcal{M}^*_\kappa \models \Gamma$, so $\mathcal{M}^*_\kappa \models \overline{m} < c$, yielding $\mathcal{M}_\kappa \models \overline{m} < \overline{m}$! This contradicts the irreflexivity of $<$ ($\forall x \, \neg(x < x) \in \mathrm{Th}(\mathfrak{N})$). Therefore $\mathcal{M}_\kappa \not\cong \mathfrak{N}$. $\blacksquare$

Stop and appreciate how devastatingly clean that proof is! Notice why we could *not* have gotten a **countable** non-standard model from the Upward Löwenheim–Skolem Theorem alone (Upward LS only gives uncountable models). It was the combination of Compactness with the infinite list of sentences $\{\overline{n} < c \mid n \in \mathbb{N}\}$—creating an element larger than every standard numeral—together with Downward LS that produced a *countable* non-standard model elementarily equivalent to $\mathfrak{N}$.

> [!figure] Figure Placeholder: Figure 12.4 - A Constant Above Every Standard Numeral
> *As the largest finite bound $N$ changes, the animation moves the interpretation of $c$ to $N+1$ in the standard model. A separate scene shows how compactness gives one model of $\Gamma$ in which the same element satisfies every bound $\overline{n}<c$ at once.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch12 - Formal Arithmetic and Non-Standard Models/fig_12_4_compactness/fig_12_4_compactness.webm`

## The Standard Initial Segment and the End-Extension Property

What does a non-standard model $\mathcal{M}$ of $\mathsf{PA}$ (or even of $\mathsf{Q}$) actually *look like* inside? Our first structural theorem shows that the ordinary natural numbers $\mathbb{N}$ sit cleanly at the very bottom of *every* model of $\mathsf{Q}$, with no non-standard intruders ever sneaking in between $0, 1, 2, \dots$.

> [!theorem] Theorem 12.4.2 (Standard Initial Segment and End-Extension Theorem)
> Let $\mathcal{M}$ be any model of $\mathsf{Q}$ (and in particular, any model of $\mathsf{PA}$). Define $\iota : \mathbb{N} \to M$ by $\iota(n) := \overline{n}^{\mathcal{M}}$. Then:
> 1. $\iota : \mathfrak{N} \hookrightarrow \mathcal{M}$ is the **unique** $\mathcal{L}_A$-homomorphism from $\mathfrak{N}$ into $\mathcal{M}$, and $\iota$ is an **embedding** (an injective homomorphism preserving and reflecting $0, S, +, \cdot$, and $<$).
> 2. Its image $\iota(\mathbb{N}) = \{\overline{n}^{\mathcal{M}} \mid n \in \mathbb{N}\}$ is an **initial segment** of $(M, <^{\mathcal{M}})$: for every $n \in \mathbb{N}$ and every $x \in M$, if $x <^{\mathcal{M}} \overline{n}^{\mathcal{M}}$, then $x = \overline{k}^{\mathcal{M}}$ for some $k < n$. That is, $\mathcal{M}$ is an **end-extension** of $\iota(\mathfrak{N}) \cong \mathfrak{N}$.
> 3. Every element $x \in M \setminus \iota(\mathbb{N})$ lies strictly above every standard numeral: $\overline{n}^{\mathcal{M}} <^{\mathcal{M}} x$ for all $n \in \mathbb{N}$.
> 4. For every $\Delta_0$-formula $\varphi(\vec{x})$ and every $\vec{n} \in \mathbb{N}^k$,
>    $$
>    \mathfrak{N} \models \varphi[\vec{n}] \iff \mathcal{M} \models \varphi[\iota(\vec{n})],
>    $$
>    and every true $\Sigma_1$-sentence holds in $\mathcal{M}$.

**Proof:**
1. Let us check that $\iota$ preserves every symbol of $\mathcal{L}_A$, is injective, and reflects $<$:
   - $\iota(0) = \overline{0}^{\mathcal{M}} = 0^{\mathcal{M}}$ and $\iota(n + 1) = \overline{n+1}^{\mathcal{M}} = S(\overline{n})^{\mathcal{M}} = S^{\mathcal{M}}(\iota(n))$ directly by the definition of numerals.
   - By Theorem 12.1.1(a)–(b) and Soundness ($\mathcal{M} \models \mathsf{Q}$), for all $m, n \in \mathbb{N}$:
     $$
     \iota(m + n) = \overline{m+n}^{\mathcal{M}} = (\overline{m} + \overline{n})^{\mathcal{M}} = \iota(m) +^{\mathcal{M}} \iota(n),
     $$
     $$
     \iota(mn) = \overline{mn}^{\mathcal{M}} = (\overline{m} \cdot \overline{n})^{\mathcal{M}} = \iota(m) \cdot^{\mathcal{M}} \iota(n).
     $$
   - If $m \neq n$, then $\mathsf{Q} \vdash \overline{m} \neq \overline{n}$ by Theorem 12.1.1(d), so $\iota(m) \neq \iota(n)$ by Soundness; thus $\iota$ is injective.
   - By Theorem 12.1.1(f) and Soundness, $m < n \implies \iota(m) <^{\mathcal{M}} \iota(n)$ and $m \ge n \implies \neg(\iota(m) <^{\mathcal{M}} \iota(n))$, so $m < n \iff \iota(m) <^{\mathcal{M}} \iota(n)$.
   - For uniqueness, if $h : \mathfrak{N} \to \mathcal{M}$ is any $\mathcal{L}_A$-homomorphism, then $h(0) = 0^{\mathcal{M}} = \iota(0)$ and $h(n + 1) = S^{\mathcal{M}}(h(n))$, so metalevel induction yields $h(n) = \iota(n)$ for all $n \in \mathbb{N}$.

2. Suppose $x \in M$ satisfies $x <^{\mathcal{M}} \overline{n}^{\mathcal{M}}$ for some $n \in \mathbb{N}$. If $n = 0$, this contradicts (Q8) in $\mathcal{M}$. If $n \ge 1$, the Bounded Quantifier Lemma (Theorem 12.1.1(e)) and Soundness give
   $$
   \mathcal{M} \models (x = \overline{0} \lor x = \overline{1} \lor \dots \lor x = \overline{n-1})[x],
   $$
   so $x = \overline{k}^{\mathcal{M}} = \iota(k)$ for some $k \in \{0, \dots, n-1\}$. Thus $\iota(\mathbb{N})$ is an initial segment of $(M, <^{\mathcal{M}})$ and $\iota(\mathfrak{N}) \subseteq_{\mathrm{end}} \mathcal{M}$.

3. Let $x \in M \setminus \iota(\mathbb{N})$ and $n \in \mathbb{N}$. By trichotomy (Q10) in $\mathcal{M}$, we have $x <^{\mathcal{M}} \overline{n}^{\mathcal{M}}$, $x = \overline{n}^{\mathcal{M}}$, or $\overline{n}^{\mathcal{M}} <^{\mathcal{M}} x$. The first case is ruled out by part (2), and the second is ruled out because $x \notin \iota(\mathbb{N})$. Hence $\overline{n}^{\mathcal{M}} <^{\mathcal{M}} x$.

4. For any $\Delta_0$-formula $\varphi(\vec{x})$ and $\vec{n} \in \mathbb{N}^k$: if $\mathfrak{N} \models \varphi[\vec{n}]$, then $\mathsf{Q} \vdash \varphi(\overline{\vec{n}})$ by Theorem 12.3.1, whence $\mathcal{M} \models \varphi[\iota(\vec{n})]$ by Soundness; if $\mathfrak{N} \not\models \varphi[\vec{n}]$, then $\mathsf{Q} \vdash \neg\varphi(\overline{\vec{n}})$, whence $\mathcal{M} \not\models \varphi[\iota(\vec{n})]$. Likewise, if $\sigma$ is a true $\Sigma_1$-sentence, then $\mathsf{Q} \vdash \sigma$ by Theorem 12.3.2, so $\mathcal{M} \models \sigma$ by Soundness. $\blacksquare$

From this point forward, whenever $\mathcal{M} \models \mathsf{Q}$ (and in particular whenever $\mathcal{M} \models \mathsf{PA}$), we follow universal convention and **identify $\mathbb{N}$ with its canonical initial segment $\iota(\mathbb{N}) \subseteq M$**, writing $n$ for $\overline{n}^{\mathcal{M}}$ and dropping superscripts on $+, \cdot, <$ when context is unambiguous. We call elements of $\mathbb{N}$ **standard elements** of $\mathcal{M}$, and elements of $M \setminus \mathbb{N}$ **non-standard** (or **infinite**) elements of $\mathcal{M}$. Thus a model $\mathcal{M} \models \mathsf{PA}$ is non-standard if and only if $M \setminus \mathbb{N} \neq \emptyset$.

## The Overspill Principle and Undefinability of the Standard Cut

Now suppose $\mathcal{M}$ is a non-standard model of $\mathsf{PA}$. Because $\mathcal{M}$ satisfies the full First-Order Induction Schema—and therefore the Least Number Principle Schema (Theorem 12.2.3)—a remarkable rigidity phenomenon governs every $\mathcal{L}_A$-definable property in $\mathcal{M}$: **no first-order formula can "stop dead" right at the boundary between standard and non-standard numbers!** Any property that holds arbitrarily high inside $\mathbb{N}$ must *spill over* into the non-standard realm $M \setminus \mathbb{N}$—in fact, below *any* non-standard threshold you choose!

> [!theorem] Theorem 12.4.3 (Overspill Principle, Underspill, and Undefinability of $\mathbb{N}$)
> Let $\mathcal{M}$ be a non-standard model of $\mathsf{PA}$, let $\varphi(x, \vec{y})$ be any $\mathcal{L}_A$-formula, and let $\vec{a} \in M^k$ be any tuple of parameters from $M$.
> 1. **(Overspill Principle)** Suppose that for every $m \in \mathbb{N}$ there exists $n \in \mathbb{N}$ with $n \ge m$ such that $\mathcal{M} \models \varphi[n, \vec{a}]$ (in particular, this holds if $\mathcal{M} \models \varphi[n, \vec{a}]$ for all $n \in \mathbb{N}$). Then for *every* non-standard element $b \in M \setminus \mathbb{N}$, there exists a non-standard element $c \in M \setminus \mathbb{N}$ with $c <^{\mathcal{M}} b$ such that $\mathcal{M} \models \varphi[c, \vec{a}]$.
> 2. **(Basic Underspill Principle)** Suppose that $\mathcal{M} \models \varphi[c, \vec{a}]$ holds for *every* non-standard element $c \in M \setminus \mathbb{N}$. Then there exists a standard number $m \in \mathbb{N}$ such that $\mathcal{M} \models \varphi[x, \vec{a}]$ for *all* $x \in M$ with $x \ge^{\mathcal{M}} m$ (in particular, $\mathcal{M} \models \varphi[n, \vec{a}]$ for all standard $n \ge m$).
> 3. **(Undefinability of the Standard Cut and Failure of Well-Ordering)**
>    - There is **no** $\mathcal{L}_A$-formula $\varphi(x, \vec{y})$ and parameter tuple $\vec{a} \in M^k$ such that $\{x \in M \mid \mathcal{M} \models \varphi[x, \vec{a}]\} = \mathbb{N}$.
>    - The nonempty set $M \setminus \mathbb{N}$ of non-standard elements has **no $<^{\mathcal{M}}$-least element**.

**Proof:**
1. Fix an arbitrary non-standard element $b \in M \setminus \mathbb{N}$, and suppose for contradiction that $\mathcal{M} \models \neg\varphi[c, \vec{a}]$ for *every* non-standard element $c <^{\mathcal{M}} b$. Consider the $\mathcal{L}_A$-formula with parameters $\vec{a}, b$:
   $$
   \psi(x, \vec{a}, b) :\equiv \forall z \, \big((x \le z \land z < b) \to \neg\varphi(z, \vec{a})\big).
   $$
   Notice first that $\mathcal{M} \models \psi[b, \vec{a}, b]$, because no $z \in M$ satisfies both $b \le^{\mathcal{M}} z$ and $z <^{\mathcal{M}} b$ (by irreflexivity and transitivity of $<^{\mathcal{M}}$, Theorem 12.2.2). Hence $\mathcal{M} \models \exists x \, \psi(x, \vec{a}, b)$.

   Applying the **Least Number Principle Schema** (Theorem 12.2.3) in $\mathcal{M} \models \mathsf{PA}$ to $\psi(x, \vec{a}, b)$, there exists a $<^{\mathcal{M}}$-least element $x_0 \in M$ such that $\mathcal{M} \models \psi[x_0, \vec{a}, b]$. Since $\psi[b, \vec{a}, b]$ holds, we have $x_0 \le^{\mathcal{M}} b$.

   Could $x_0$ be standard? If $x_0 = m \in \mathbb{N}$, then by our hypothesis on $\varphi$, there exists a standard number $n \in \mathbb{N}$ with $m \le n$ such that $\mathcal{M} \models \varphi[n, \vec{a}]$. Since $b$ is non-standard, $n <^{\mathcal{M}} b$ by Theorem 12.4.2(3). Thus $x_0 \le^{\mathcal{M}} n <^{\mathcal{M}} b$ and $\mathcal{M} \models \varphi[n, \vec{a}]$, directly contradicting $\mathcal{M} \models \psi[x_0, \vec{a}, b]$!

   Therefore $x_0$ must be **non-standard**: $x_0 \in M \setminus \mathbb{N}$. In particular $x_0 \neq 0$, so by (Q3) in $\mathcal{M}$ there exists a predecessor $x_0' \in M$ such that $S^{\mathcal{M}}(x_0') = x_0$. Clearly $x_0'$ is also non-standard (if $x_0' = k \in \mathbb{N}$, then $x_0 = k + 1 \in \mathbb{N}$, contradiction). Moreover, $x_0' <^{\mathcal{M}} x_0 \le^{\mathcal{M}} b$, so $x_0' <^{\mathcal{M}} b$. By our contradiction assumption, $\mathcal{M} \models \neg\varphi[x_0', \vec{a}]$. Now take any $z \in M$ with $x_0' \le^{\mathcal{M}} z <^{\mathcal{M}} b$:
   - if $z = x_0'$, then $\mathcal{M} \models \neg\varphi[z, \vec{a}]$;
   - if $x_0' <^{\mathcal{M}} z$, then by discreteness (Theorem 12.2.2(3)), $x_0 = S^{\mathcal{M}}(x_0') \le^{\mathcal{M}} z <^{\mathcal{M}} b$, so $\mathcal{M} \models \neg\varphi[z, \vec{a}]$ by $\psi[x_0, \vec{a}, b]$.

   Consequently $\mathcal{M} \models \psi[x_0', \vec{a}, b]$ with $x_0' <^{\mathcal{M}} x_0$, contradicting the minimality of $x_0$! Thus there must exist a non-standard $c <^{\mathcal{M}} b$ with $\mathcal{M} \models \varphi[c, \vec{a}]$.

2. Suppose $\mathcal{M} \models \varphi[c, \vec{a}]$ for every $c \in M \setminus \mathbb{N}$, and suppose for contradiction that there is *no* standard $m \in \mathbb{N}$ above which $\varphi$ holds everywhere. Since $\varphi$ already holds on all of $M \setminus \mathbb{N}$, this means that for every $m \in \mathbb{N}$ there exists $n \in \mathbb{N}$ with $n \ge m$ such that $\mathcal{M} \models \neg\varphi[n, \vec{a}]$. Applying Overspill (part (1)) to the formula $\neg\varphi(x, \vec{a})$ yields a non-standard $c \in M \setminus \mathbb{N}$ with $\mathcal{M} \models \neg\varphi[c, \vec{a}]$, contradicting our hypothesis!

3. If a formula $\varphi(x, \vec{a})$ satisfied $\mathcal{M} \models \varphi[n, \vec{a}]$ for all $n \in \mathbb{N}$, then by Overspill (part (1)) it would also hold for some $c \in M \setminus \mathbb{N}$, so $\{x \in M \mid \mathcal{M} \models \varphi[x, \vec{a}]\} \neq \mathbb{N}$. Finally, $M \setminus \mathbb{N}$ can have no least element: if $c \in M \setminus \mathbb{N}$ were least, then $c \neq 0$, so by (Q3) $c = S^{\mathcal{M}}(c')$ for some $c' <^{\mathcal{M}} c$; minimality of $c$ in $M \setminus \mathbb{N}$ would force $c' \in \mathbb{N}$, whence $c = S^{\mathcal{M}}(c') \in \mathbb{N}$, a contradiction! $\blacksquare$

Pause right here and enjoy the complete resolution of the tension we flagged in Section 12.2! Inside $\mathcal{M}$, the Least Number Principle Schema $\mathrm{LNP}_\varphi$ holds for *every* formula $\varphi$, yet the nonempty subset $M \setminus \mathbb{N} \subseteq M$ has *no least element*. There is zero contradiction: Theorem 12.4.3(3) shows that $M \setminus \mathbb{N}$ (and its complement $\mathbb{N}$) is **invisible to first-order logic**—no $\mathcal{L}_A$-formula, even with parameters from $M$, can separate the standard elements from the non-standard ones!

Notice also one extra corollary of Overspill that is extraordinarily useful in practice: if $\mathcal{M} \models \varphi[n, \vec{a}]$ holds for *all* $n \in \mathbb{N}$, then applying Overspill to the formula $\chi(x, \vec{a}) :\equiv \forall z \le x \, \varphi(z, \vec{a})$ (which likewise holds for all $n \in \mathbb{N}$!) yields a non-standard $c \in M \setminus \mathbb{N}$ such that $\mathcal{M} \models \forall z \le c \, \varphi(z, \vec{a})$—meaning $\varphi$ holds on the *entire* initial interval $[0, c]$ up to some infinite element $c$!

## The Exact Order Type of Every Countable Non-Standard Model of $\mathsf{PA}$

We now arrive at the geometric climax of this chapter. What does the linear order $(M, <^{\mathcal{M}})$ of a countable non-standard model $\mathcal{M} \models \mathsf{PA}$ actually look like when you zoom out?

We already know it starts with the standard initial segment $0 < 1 < 2 < \dots$ of order type $\omega$. Beyond $\mathbb{N}$ sits a non-standard element $a \in M \setminus \mathbb{N}$. We can march forward from $a$ along $a + 1, a + 2, a + 3, \dots$ using $S^{\mathcal{M}}$, AND—because every non-standard element is nonzero and has a unique non-standard predecessor—we can march *backward* from $a$ along $a - 1, a - 2, a - 3, \dots$ forever without ever hitting $\mathbb{N}$! So $a$ sits inside a doubly infinite copy of $(\mathbb{Z}, <)$:
$$
\cdots < a - 2 < a - 1 < a < a + 1 < a + 2 < \cdots.
$$
Call such a $\mathbb{Z}$-chain a **galaxy** (or **$\mathbb{Z}$-block**). How are all the galaxies of $M \setminus \mathbb{N}$ arranged relative to one another? There cannot be a *largest* galaxy (jump from $a$ to $2a$!), there cannot be a *smallest* galaxy (halve $a$ to $\lfloor a/2 \rfloor$!), and between *any two* galaxies $[a] < [b]$ lies a strictly intermediate galaxy (take the midpoint $\lfloor (a + b)/2 \rfloor$!). By **Cantor's Back-and-Forth Theorem** for countable dense linear orders without endpoints (Chapter 2 / Chapter 9), the galaxies must therefore be ordered *identically to the rational numbers $(\mathbb{Q}, <)$*!

Let us formalize the order-type notation with total precision before proving this masterpiece. Following the order-type product convention of Chapter 7 (where $\alpha \cdot \beta$ denotes $\beta$ copies of $\alpha$ laid end-to-end), let $\mathbb{Z} \cdot \mathbb{Q}$ denote the linear order $(\mathbb{Q} \times \mathbb{Z}, <_{\mathrm{lex}})$ where
$$
(q_1, k_1) <_{\mathrm{lex}} (q_2, k_2) :\iff (q_1 <_{\mathbb{Q}} q_2) \lor (q_1 = q_2 \land k_1 <_{\mathbb{Z}} k_2)
$$
(a $\mathbb{Q}$-indexed dense chain of $\mathbb{Z}$-blocks), and let $\omega + \mathbb{Z} \cdot \mathbb{Q}$ (often written $\mathbb{N} + \mathbb{Z} \cdot \mathbb{Q}$) denote the disjoint union $\mathbb{N} \sqcup (\mathbb{Q} \times \mathbb{Z})$ ordered so that $\mathbb{N}$ has its standard order $\omega$, $\mathbb{Q} \times \mathbb{Z}$ has $<_{\mathrm{lex}}$, and every element of $\mathbb{N}$ precedes every element of $\mathbb{Q} \times \mathbb{Z}$.

> [!theorem] Theorem 12.4.4 (Order Type of Every Countable Non-Standard Model of $\mathsf{PA}$)
> Let $\mathcal{M}$ be any **countable** non-standard model of $\mathsf{PA}$. Then the linear order $(M, <^{\mathcal{M}})$ is order-isomorphic to
> $$
> \omega + \mathbb{Z} \cdot \mathbb{Q} \qquad \big(\text{explicitly realized as } \mathbb{N} \sqcup (\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z})\big).
> $$

**Proof:**
Since $\mathcal{M} \models \mathsf{PA}$, Theorem 12.2.2 guarantees that $<^{\mathcal{M}}$ is a strict linear order on $M$. By Theorem 12.4.2, $\mathbb{N} \subsetneq M$ is an initial segment of order type $\omega$ with every element of $M \setminus \mathbb{N}$ lying strictly above every element of $\mathbb{N}$. We organize the proof into five crisp steps.

**Step 1: The finite-distance equivalence relation $\sim$ on $M \setminus \mathbb{N}$.**
For $a, b \in M \setminus \mathbb{N}$, define
$$
a \sim b :\iff \exists n \in \mathbb{N} \, (a + n = b \lor b + n = a),
$$
where $+$ denotes $+^{\mathcal{M}}$ and $n$ stands for $\overline{n}^{\mathcal{M}}$. Let us verify that $\sim$ is an equivalence relation on $M \setminus \mathbb{N}$:
- *Reflexivity:* $a + 0 = a$ by (Q4).
- *Symmetry:* Immediate from the symmetry of the disjunction.
- *Transitivity:* Suppose $a \sim b$ and $b \sim c$. We check the four possible combinations using Theorem 12.2.1:
  - If $a + n = b$ and $b + m = c$, then $a + (n + m) = c$ by associativity of $+$, with $n + m \in \mathbb{N}$.
  - If $b + n = a$ and $c + m = b$, then $c + (m + n) = a$, with $m + n \in \mathbb{N}$.
  - If $a + n = b$ and $c + m = b$, compare $n$ and $m$ in $\mathbb{N}$. If $n \le m$, write $m = n + k$ ($k \in \mathbb{N}$); then $(c + k) + n = c + m = b = a + n$, so additive cancellation (Theorem 12.2.1(5)) gives $c + k = a$. If $m < n$, write $n = m + k$; similarly $(a + k) + m = c + m$, giving $a + k = c$.
  - If $b + n = a$ and $b + m = c$, compare $n$ and $m$ in $\mathbb{N}$: if $n \le m$, write $m = n + k$, giving $a + k = (b + n) + k = b + m = c$; if $m < n$, write $n = m + k$, giving $c + k = a$.

Each equivalence class $[a] := \{b \in M \setminus \mathbb{N} \mid a \sim b\}$ is called the **galaxy** (or **$\mathbb{Z}$-block**) of $a$. Let us verify that every galaxy $[a]$ is **convex** in $(M \setminus \mathbb{N}, <)$: suppose $a_1, a_2 \in [a]$ and $a_1 \le x \le a_2$. Then $a_2 = a_1 + n$ for some $n \in \mathbb{N}$ (since $a_1 \le a_2$ and $a_1 \sim a_2$, by additive cancellation $a_1 + n = a_2$ cannot go the opposite way with $n > 0$), and $x = a_1 + d$ for some $d \in M$ (Theorem 12.2.2(1)). Since $a_1 + d = x \le a_2 = a_1 + n$, order compatibility of $+$ (Theorem 12.2.2(5)) forces $d \le n$. Because $\mathbb{N}$ is an initial segment (Theorem 12.4.2(2)), we get $d \in \mathbb{N}$, so $x = a_1 + d \sim a_1 \sim a$, i.e., $x \in [a]$.

**Step 2: Every galaxy $[a]$ is order-isomorphic to $(\mathbb{Z}, <)$.**
First observe that for any $a \in M \setminus \mathbb{N}$ and every $n \in \mathbb{N}$, there exists a **unique** element $a - n \in M \setminus \mathbb{N}$ satisfying $(a - n) + n = a$:
- *Existence* holds by metalevel induction on $n$: set $a - 0 := a$; given $a - n \in M \setminus \mathbb{N}$, we have $a - n \neq 0$, so by (Q3) there exists $u \in M$ with $S(u) = a - n$. Clearly $u \in M \setminus \mathbb{N}$ (else $a - n = S(u) \in \mathbb{N}$), and by Theorem 12.2.1(3), $u + (n + 1) = u + S(n) = S(u + n) = S(u) + n = (a - n) + n = a$, so we set $a - (n + 1) := u$.
- *Uniqueness* is immediate from additive cancellation (Theorem 12.2.1(5)).

Now fix $a \in M \setminus \mathbb{N}$, and define $f_a : \mathbb{Z} \to [a]$ by
$$
f_a(k) := \begin{cases} a + k & \text{if } k \ge 0, \\ a - (-k) & \text{if } k < 0. \end{cases}
$$
Clearly $f_a$ maps $\mathbb{Z}$ into $[a]$. To see that $f_a$ is **surjective**, let $b \in [a]$. Then either $b = a + n = f_a(n)$ for some $n \in \mathbb{N}$, or $b + n = a$ for some $n \in \mathbb{N}^+$, in which case $b = a - n = f_a(-n)$ by uniqueness. To see that $f_a$ is **strictly order-preserving** (and hence injective!), let $k_1 < k_2$ in $\mathbb{Z}$ and set $d := k_2 - k_1 \in \mathbb{N}^+$. We verify $f_a(k_1) + d = f_a(k_2)$ in all three sign cases:
- If $0 \le k_1 < k_2$: $f_a(k_1) + d = (a + k_1) + (k_2 - k_1) = a + k_2 = f_a(k_2)$.
- If $k_1 < 0 \le k_2$: since $f_a(k_1) + (-k_1) = a$ and $d = (-k_1) + k_2$, associativity yields $f_a(k_1) + d = (f_a(k_1) + (-k_1)) + k_2 = a + k_2 = f_a(k_2)$.
- If $k_1 < k_2 < 0$: since $d + (-k_2) = -k_1$, we have $(f_a(k_1) + d) + (-k_2) = f_a(k_1) + (-k_1) = a = f_a(k_2) + (-k_2)$, so additive cancellation gives $f_a(k_1) + d = f_a(k_2)$.

Because $d \in \mathbb{N}^+$ satisfies $d = S(d - 1)$, Theorem 12.2.2(1) gives $f_a(k_1) < f_a(k_2)$. Thus $f_a : (\mathbb{Z}, <) \xrightarrow{\sim} ([a], <^{\mathcal{M}})$ is an order-isomorphism!

**Step 3: The induced strict linear order on the set of galaxies $G := (M \setminus \mathbb{N}) / \!\sim$.**
Define a binary relation $\prec$ on $G$ by
$$
[a] \prec [b] :\iff [a] \neq [b] \land a <^{\mathcal{M}} b.
$$
Let us check that $\prec$ is **well-defined** (independent of representatives). Suppose $a' \in [a]$, $b' \in [b]$, $[a] \neq [b]$, and $a < b$. Choose $n, m \in \mathbb{N}$ such that $a' \le a + n$ and $b \le b' + m$ (if $a' \le a$ take $n = 0$, else $a' = a + n$; similarly for $b, b'$). If we had $b' \le a'$, then
$$
a < b \le b' + m \le a' + m \le a + (n + m),
$$
so convexity of $[a]$ (Step 1) would force $b \in [a]$, contradicting $[a] \neq [b]$! Hence by trichotomy, $a' < b'$.

It follows immediately from well-definedness and the linear order axioms for $<^{\mathcal{M}}$ that $(G, \prec)$ is a **strict linear order**. Furthermore, we obtain the ultra-convenient characterization: for all $a, b \in M \setminus \mathbb{N}$,
$$
[a] \prec [b] \iff \forall n \in \mathbb{N} \, (a + n < b) \iff \exists d \in M \setminus \mathbb{N} \, (a + d = b). \tag{$\ddagger$}
$$
Indeed, if $[a] \prec [b]$, then for every $n \in \mathbb{N}$ we have $a + n \in [a]$, so well-definedness gives $a + n < b$; moreover $a < b$ yields $b = a + d$ for some $d \neq 0$, and $d$ cannot lie in $\mathbb{N}$ (else $a \sim b$), so $d \in M \setminus \mathbb{N}$. Conversely, if $a + d = b$ with $d \in M \setminus \mathbb{N}$, then $n < d$ for every $n \in \mathbb{N}$ (Theorem 12.4.2(3)), hence $a + n < a + d = b$ for all $n \in \mathbb{N}$, which forces $a < b$ and $[a] \neq [b]$, i.e., $[a] \prec [b]$.

**Step 4: $(G, \prec)$ is a countable dense linear order without endpoints.**
Since $\mathcal{M}$ is non-standard and countable, $G$ is nonempty and at most countable. We now check the three properties of a dense linear order without endpoints:

1. **No greatest galaxy:** Let $[a] \in G$ be arbitrary. Consider $2a := a + a \in M \setminus \mathbb{N}$. Since $a + a = 2a$ and the difference $a$ is non-standard, $(\ddagger)$ immediately gives $[a] \prec [2a]$. (In particular, $G$ is infinite, hence countably infinite!)
2. **No least galaxy:** Let $[a] \in G$ be arbitrary. Apply the **Halving Lemma** (Section 12.2, Worked Example 2) inside $\mathcal{M} \models \mathsf{PA}$: there exists $b \in M$ such that $a = b + b$ or $a = S(b + b) = b + b + 1$.
   - First, $b$ *must* be non-standard: if $b = k \in \mathbb{N}$, then $a = 2k \in \mathbb{N}$ or $a = 2k + 1 \in \mathbb{N}$, contradicting $a \in M \setminus \mathbb{N}$.
   - Second, $a = b + d$ where either $d = b \in M \setminus \mathbb{N}$ or $d = b + 1 \in M \setminus \mathbb{N}$. By $(\ddagger)$, $[b] \prec [a]$!
3. **Density:** Suppose $[a] \prec [b]$ in $G$. By $(\ddagger)$, $a + k < b$ for *every* $k \in \mathbb{N}$. Apply the **Halving Lemma** inside $\mathcal{M}$ to the sum $a + b$: there exist $c \in M$ and $r \in \{0, 1\}$ such that
   $$
   c + c + r = a + b.
   $$
   We prove that $a + n < c$ and $c + n < b$ for *every* $n \in \mathbb{N}$:
   - Suppose for contradiction that $c \le a + n$ for some $n \in \mathbb{N}$. Then by order compatibility of $+$ (Theorem 12.2.2(5)),
     $$
     a + b = c + c + r \le (a + n) + (a + n) + 1 = a + \big(a + (2n + 1)\big).
     $$
     Canceling $a$ (by order compatibility of $+$) yields $b \le a + (2n + 1)$, contradicting $a + (2n + 1) < b$! Hence $a + n < c$ for all $n \in \mathbb{N}$. In particular, $c > a \in M \setminus \mathbb{N}$ implies $c \in M \setminus \mathbb{N}$, and $(\ddagger)$ yields $[a] \prec [c]$.
   - Suppose for contradiction that $b \le c + n$ for some $n \in \mathbb{N}$. Then
     $$
     b + b \le (c + n) + (c + n) = (c + c) + 2n \le (c + c + r) + 2n = a + b + 2n = b + (a + 2n).
     $$
     Canceling $b$ gives $b \le a + 2n$, contradicting $a + 2n < b$! Hence $c + n < b$ for all $n \in \mathbb{N}$, so $(\ddagger)$ yields $[c] \prec [b]$.

   Therefore $[a] \prec [c] \prec [b]$, proving that $(G, \prec)$ is dense!

**Step 5: Assembling the global order-isomorphism via Cantor's Back-and-Forth Theorem.**
Since $(G, \prec)$ is a countable dense linear order without endpoints, **Cantor's Back-and-Forth Theorem** (Chapter 2 / Chapter 9) provides an order-isomorphism
$$
\Phi : (G, \prec) \xrightarrow{\sim} (\mathbb{Q}, <).
$$
For each galaxy $g \in G$, select a single representative $a_g \in g$ (for instance, fix a bijection $\mathbb{N} \to M$ and take the element of $g$ with smallest index), and let $f_{a_g} : (\mathbb{Z}, <) \xrightarrow{\sim} (g, <^{\mathcal{M}})$ be the order-isomorphism from Step 2. Define $\Psi : M \to \mathbb{N} \sqcup (\mathbb{Q} \times \mathbb{Z})$ by
$$
\Psi(x) := \begin{cases} x & \text{if } x \in \mathbb{N}, \\ \big(\Phi([x]),\, f_{a_{[x]}}^{-1}(x)\big) & \text{if } x \in M \setminus \mathbb{N}. \end{cases}
$$
Let us verify that $\Psi$ is a bijection and strictly order-preserving onto $\mathbb{N} \sqcup (\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z})$:
- *Bijectivity:* $\Psi$ restricts to the identity on $\mathbb{N}$. On $M \setminus \mathbb{N}$, given any $(q, k) \in \mathbb{Q} \times \mathbb{Z}$, let $g = \Phi^{-1}(q) \in G$; then $x = f_{a_g}(k)$ is the unique element of $M \setminus \mathbb{N}$ with $[x] = g$ and $f_{a_g}^{-1}(x) = k$, so $\Psi(x) = (q, k)$.
- *Order preservation:* Let $x <^{\mathcal{M}} y$ in $M$.
  - If $x, y \in \mathbb{N}$, then $\Psi(x) = x < y = \Psi(y)$.
  - If $x \in \mathbb{N}$ and $y \in M \setminus \mathbb{N}$, then $\Psi(x) \in \mathbb{N}$ precedes $\Psi(y) \in \mathbb{Q} \times \mathbb{Z}$.
  - If $x, y \in M \setminus \mathbb{N}$ and $[x] = [y] = g$, then $\Phi([x]) = \Phi([y])$ and $f_{a_g}^{-1}(x) <_{\mathbb{Z}} f_{a_g}^{-1}(y)$ (because $f_{a_g}$ is an order-isomorphism), so $\Psi(x) <_{\mathrm{lex}} \Psi(y)$.
  - If $x, y \in M \setminus \mathbb{N}$ and $[x] \neq [y]$, then $[x] \prec [y]$, whence $\Phi([x]) <_{\mathbb{Q}} \Phi([y])$, so again $\Psi(x) <_{\mathrm{lex}} \Psi(y)$.

Therefore $\Psi : (M, <^{\mathcal{M}}) \xrightarrow{\sim} \mathbb{N} \sqcup (\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Z})$ is an order-isomorphism, completing the proof! $\blacksquare$

Take a moment to step back and marvel at Theorem 12.4.4. Every single countable non-standard model of $\mathsf{PA}$—whether it satisfies $\mathrm{Th}(\mathfrak{N})$ or violates Goldbach's Conjecture or believes $\mathsf{PA}$ is inconsistent—has the **exact same** linear order type $\omega + \mathbb{Z} \cdot \mathbb{Q}$: an ordinary copy of $\mathbb{N}$ followed by a densely ordered rational sky of $\mathbb{Z}$-galaxies!

> [!figure] Figure Placeholder: Figure 12.5 - Two Scales of Order in a Countable Non-Standard Model of $\mathsf{PA}$
> *Beyond the standard initial segment of type $\omega$, the galaxies form a dense order of type $\mathbb{Q}$ without endpoints. Zoom into $[a]$ to see the discrete chain $\dots < a-1 < a < a+1 < \dots$ of type $\mathbb{Z}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch12 - Formal Arithmetic and Non-Standard Models/fig_12_5_galaxies/fig_12_5_galaxies.webp`

> [!note] Three Big-Picture Reflections: Categoricity, Consistency, and Tennenbaum's Theorem
> 1. **Reconciling with Dedekind's Categoricity Theorem (Chapter 4):** Why did Chapter 4 prove that Peano's axioms have only *one* model up to isomorphism, while Theorem 12.4.1 just constructed non-standard models of every infinite cardinality? Because Dedekind's proof used **second-order induction** on the subset $\mathbb{N} \subseteq M$ itself (showing $0 \in \mathbb{N}$ and $\mathbb{N}$ is closed under $S$, hence $\mathbb{N} = M$). In first-order $\mathsf{PA}$, Theorem 12.4.3(3) shows that $\mathbb{N}$ is *not definable* inside any non-standard model $\mathcal{M}$, so the Induction Schema simply cannot be applied to $\mathbb{N}$!
> 2. **Previewing Models of $\mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$ (Chapter 15):** In Chapter 15, Gödel's Second Incompleteness Theorem will imply (via Gödel's Completeness Theorem) that if $\mathsf{PA}$ is consistent, then $\mathsf{PA} \cup \{\neg\mathrm{Con}(\mathsf{PA})\}$ has a model $\mathcal{M}$! How can a model of $\mathsf{PA}$ satisfy "there exists $p$ encoding a proof of $0 = S(0)$" when $\mathsf{PA}$ is actually consistent? Because $\mathcal{M}$ is **non-standard**! No standard $p \in \mathbb{N}$ can be a proof of $0 = S(0)$ (that's a $\Delta_0$ property, hence absolute by Theorem 12.4.2(4)!), so the witness $p$ that $\mathcal{M}$ thinks is a proof of contradiction MUST live out in one of the distant $\mathbb{Z}$-galaxies of $M \setminus \mathbb{N}$—an "infinitely long" pseudo-proof!
> 3. **Tennenbaum's Theorem (State-Only Remark — Preview of Chapter 13):** Seeing the utterly tame, easily computable order type $\omega + \mathbb{Z} \cdot \mathbb{Q}$ in Theorem 12.4.4, you might wonder if you can write down explicit formulas for $+^{\mathcal{M}}$ and $\cdot^{\mathcal{M}}$ on $\mathbb{N} \sqcup (\mathbb{Q} \times \mathbb{Z})$ to construct a concrete countable non-standard model of $\mathsf{PA}$ by hand (the way we wrote down $\mathfrak{M}$ for $\mathsf{Q}$ in Section 12.1!). In 1959, Stanley Tennenbaum proved a stunning negative answer: **no countable non-standard model of $\mathsf{PA}$ can have computable addition or computable multiplication!** (In the precise sense of Chapter 13, if $\mathcal{M} \models \mathsf{PA}$ has domain $\mathbb{N}$ and either $+^{\mathcal{M}}$ or $\cdot^{\mathcal{M}}$ is a recursive function, then $\mathcal{M} \cong \mathfrak{N}$.) That is why Compactness was not merely a convenience in Theorem 12.4.1—every non-standard model of $\mathsf{PA}$ has non-computable arithmetic!

> [!example] Example: Navigating Galaxies and Locating Non-Standard Primes
> Let $\mathcal{M}$ be a non-standard model of $\mathsf{PA}$, and let $c \in M \setminus \mathbb{N}$ be any non-standard element.
> 1. Prove that $c$, $2c$, and $c^2$ lie in three strictly ascending galaxies: $[c] \prec [2c] \prec [c^2]$. (More generally, prove $[c^k] \prec [c^{k+1}]$ for every standard $k \in \mathbb{N}^+$.)
> 2. Prove using Overspill that there exists a non-standard prime $p \in M \setminus \mathbb{N}$ strictly below $c$ (that is, $p <^{\mathcal{M}} c$ and $\mathcal{M} \models \mathrm{Prime}[p]$).

**Solution:**
1. First, $2c = c + c$ differs from $c$ by the non-standard element $c \in M \setminus \mathbb{N}$, so by characterization $(\ddagger)$ in the proof of Theorem 12.4.4, $[c] \prec [2c]$.

   Second, since $c$ is non-standard, $3 <^{\mathcal{M}} c$ (Theorem 12.4.2(3)), so by Theorem 12.2.2(1) we may write $c = 3 + d$ for some $d \in M \setminus \mathbb{N}$ (indeed $d$ cannot be standard, else $c = 3 + d \in \mathbb{N}$). Expanding $c^2 = c \cdot c$ via the algebraic laws of $\mathsf{PA}$ (Theorem 12.2.1):
   $$
   c^2 = (3 + d)(3 + d) = 9 + 6d + d^2 = (6 + 2d) + (3 + 4d + d^2) = 2c + (3 + 4d + d^2).
   $$
   Since $d \le 3 + 4d + d^2$ and $d \in M \setminus \mathbb{N}$, the difference $3 + 4d + d^2$ is non-standard (by Theorem 12.4.2(2)). Hence $(\ddagger)$ yields $[2c] \prec [c^2]$!

   More generally, for any standard $k \in \mathbb{N}^+$ (defining $c^k$ in the metalanguage as the $k$-fold product $c \cdot c \cdots c$), write $c = 2 + e$ with $e \in M \setminus \mathbb{N}$. Then
   $$
   c^{k+1} = c^k \cdot (2 + e) = c^k + c^k \cdot (1 + e).
   $$
   Since $1 + e \ge 1$ and $c^k \ge c \in M \setminus \mathbb{N}$, the difference $c^k \cdot (1 + e) \ge c$ is non-standard, giving $[c^k] \prec [c^{k+1}]$!

2. Consider the $\Delta_0$-formula $\mathrm{Prime}(x)$ from Section 12.3. By Euclid's theorem on the infinitude of primes in $\mathfrak{N}$ (Chapter 5), for every $m \in \mathbb{N}$ there exists a standard prime $n \in \mathbb{N}$ with $n \ge m$ such that $\mathfrak{N} \models \mathrm{Prime}[n]$. Because $\mathrm{Prime}(x)$ is $\Delta_0$, Theorem 12.4.2(4) gives $\mathcal{M} \models \mathrm{Prime}[n]$ for every standard prime $n$. Therefore $\mathrm{Prime}(x)$ holds in $\mathcal{M}$ for arbitrarily large standard numbers! Applying the sharpened **Overspill Principle** (Theorem 12.4.3(1)) with threshold $b = c \in M \setminus \mathbb{N}$ directly yields a non-standard element $p \in M \setminus \mathbb{N}$ with $p <^{\mathcal{M}} c$ such that $\mathcal{M} \models \mathrm{Prime}[p]$. $\blacksquare$

> [!example] Example: A Non-Standard "Universal Multiple" via Overspill
> Prove that every non-standard model $\mathcal{M} \models \mathsf{PA}$ contains a nonzero element $m \in M \setminus \{0\}$ that is divisible in $\mathcal{M}$ by **every** standard positive integer $k \in \mathbb{N}^+$ (that is, $\mathcal{M} \models \overline{k} \mid m$ for all $k \ge 1$).

**Solution:**
Consider the $\mathcal{L}_A$-formula
$$
\varphi(x) :\equiv \exists m \, \Big( m \neq 0 \land \forall k \, \big((0 < k \land k \le x) \to k \mid m\big) \Big).
$$
First, let us verify that $\mathcal{M} \models \varphi[n]$ for every standard $n \in \mathbb{N}$ (in fact, even without invoking Problem 12.2.2, we can check this directly by metalevel induction on $n \in \mathbb{N}$!):
- For $n = 0$: take $m = \overline{1}^{\mathcal{M}} \neq 0$; by (Q8) and Theorem 12.2.2, no $k \in M$ satisfies both $0 < k$ and $k \le 0$, so the universal clause holds vacuously.
- For $n \to n + 1$: if $m \in M \setminus \{0\}$ witnesses $\varphi[n]$ in $\mathcal{M}$, set $m' := m \cdot^{\mathcal{M}} (n + 1)$. Since $m \neq 0$ and $n + 1 \neq 0$, we have $m' \neq 0$ (Problem 12.1.1(2) / Theorem 12.2.2(5)). For any $k \in M$ with $0 < k \le n + 1$, axiom (Q9) gives either $k \le n$ (in which case $k \mid m$ and hence $k \mid m \cdot (n + 1) = m'$ by Proposition 12.2.5(1)) or $k = n + 1$ (in which case $(n + 1) \mid m \cdot (n + 1) = m'$). Thus $m'$ witnesses $\varphi[n + 1]$ in $\mathcal{M}$!

Since $\mathcal{M} \models \varphi[n]$ for *all* $n \in \mathbb{N}$, the **Overspill Principle** (Theorem 12.4.3(1)) guarantees the existence of a non-standard element $c \in M \setminus \mathbb{N}$ such that $\mathcal{M} \models \varphi[c]$. Let $m \in M \setminus \{0\}$ witness $\varphi[c]$ in $\mathcal{M}$, so that
$$
\mathcal{M} \models \forall k \, \big((0 < k \land k \le c) \to k \mid m\big).
$$
Now let $k \in \mathbb{N}^+$ be *any* standard positive integer. By Theorem 12.4.2(3), we have $0 < k <^{\mathcal{M}} c$, so $0 < k \le^{\mathcal{M}} c$. Instantiating the universal clause above at $k$ yields $\mathcal{M} \models \overline{k} \mid m$! (In particular, by Proposition 12.2.5(3), $k \le^{\mathcal{M}} m$ for every $k \in \mathbb{N}^+$, confirming that this "universal multiple" $m$ is necessarily non-standard!) $\blacksquare$

## 12.4 Exercises

### Problem 12.4.1: Generalized Underspill and Undefinability of Proper Cuts

> [!abstract] Problem Statement
> Let $\mathcal{M}$ be a non-standard model of $\mathsf{PA}$. A subset $I \subseteq M$ is called a **cut** of $\mathcal{M}$ if $0 \in I$, $I$ is downward-closed ($x <^{\mathcal{M}} y \in I \implies x \in I$), and $I$ is closed under successor ($x \in I \implies S^{\mathcal{M}}(x) \in I$). (Thus $\mathbb{N}$ is the smallest cut of $\mathcal{M}$.)
> 1. Prove the **Generalized Underspill Principle**: for any $\mathcal{L}_A$-formula $\varphi(x, \vec{y})$ and parameters $\vec{a} \in M^k$, if for every $b \in M \setminus \mathbb{N}$ there exists $c \in M \setminus \mathbb{N}$ with $c <^{\mathcal{M}} b$ and $\mathcal{M} \models \varphi[c, \vec{a}]$, then for every $m \in \mathbb{N}$ there exists $n \in \mathbb{N}$ with $n \ge m$ such that $\mathcal{M} \models \varphi[n, \vec{a}]$.
> 2. Prove that **no proper cut** $I \subsetneq M$ is definable in $\mathcal{M}$ by any $\mathcal{L}_A$-formula with parameters from $M$.

### Problem 12.4.2: Well-Ordered Models of $\mathsf{PA}$ Are Standard

> [!abstract] Problem Statement
> Let $\mathcal{M} \models \mathsf{PA}$. Prove that $(M, <^{\mathcal{M}})$ is a **well-ordering** (meaning every nonempty subset $A \subseteq M$, definable or not, has a $<^{\mathcal{M}}$-least element) if and only if $\mathcal{M} \cong \mathfrak{N}$. Explain how this result recovers Dedekind's Categoricity Theorem (Chapter 4) from the second-order Well-Ordering Principle.

### Problem 12.4.3: Non-Standard Primes Below a Non-Standard Bound

> [!abstract] Problem Statement
> Let $\mathcal{M}$ be a non-standard model of $\mathsf{PA}$, let $a \in M \setminus \mathbb{N}$ be any non-standard element, and consider the set
> $$
> P_a := \{ p \in M \setminus \mathbb{N} \mid p <^{\mathcal{M}} a \text{ and } \mathcal{M} \models \mathrm{Prime}[p] \}.
> $$
> 1. Prove that $P_a$ is nonempty and has **no $<^{\mathcal{M}}$-least element** (hence $P_a$ is infinite, containing an infinite strictly descending chain $a > p_1 > p_2 > \dots$ of non-standard primes).
> 2. Prove that $P_a$ **does** have a $<^{\mathcal{M}}$-greatest element! (Reconcile the existence of a greatest element with the non-existence of a least element in terms of definability in $\mathcal{M}$.)

### Problem 12.4.4: Continuum Many Non-Isomorphic Countable Models of True Arithmetic

> [!abstract] Problem Statement
> Theorem 12.4.4 showed that all countable non-standard models of $\mathrm{Th}(\mathfrak{N})$ share the exact same order type $\omega + \mathbb{Z} \cdot \mathbb{Q}$ and satisfy the exact same first-order sentences. Prove nevertheless that there exist **$2^{\aleph_0}$ pairwise non-isomorphic countable models of $\mathrm{Th}(\mathfrak{N})$**, by carrying out the following steps (where $\mathbb{P} \subset \mathbb{N}$ denotes the set of standard primes):
> 1. For each subset $X \subseteq \mathbb{P}$, define the $\mathcal{L}_A(c)$-theory
>    $$
>    \Gamma_X := \mathrm{Th}(\mathfrak{N}) \cup \{ \overline{p} \mid c \mid p \in X \} \cup \{ \neg(\overline{p} \mid c) \mid p \in \mathbb{P} \setminus X \}.
>    $$
>    Using Unique Prime Factorization in $\mathbb{N}$ (Chapter 5), Compactness, and Downward Löwenheim–Skolem, prove that $\Gamma_X$ has a countable model $(\mathcal{M}_X, c_X)$.
> 2. For any model $\mathcal{M} \models \mathrm{Th}(\mathfrak{N})$ and any $a \in M$, define its **standard prime signature** $S_{\mathcal{M}}(a) := \{ p \in \mathbb{P} \mid \mathcal{M} \models \overline{p} \mid a \}$, and define $\mathcal{S}(\mathcal{M}) := \{ S_{\mathcal{M}}(a) \mid a \in M \} \subseteq \mathcal{P}(\mathbb{P})$. Prove that if $\mathcal{M}_1 \cong \mathcal{M}_2$, then $\mathcal{S}(\mathcal{M}_1) = \mathcal{S}(\mathcal{M}_2)$.
> 3. Prove that if $\mathcal{M}$ is countable, then $\mathcal{S}(\mathcal{M})$ is countable, whereas every $X \subseteq \mathbb{P}$ belongs to $\mathcal{S}(\mathcal{M}_X)$.
> 4. Using cardinal arithmetic (Chapter 6), deduce that the set of isomorphism classes of countable models of $\mathrm{Th}(\mathfrak{N})$ has cardinality $2^{\aleph_0}$.

### Problem 12.4.5: Arithmetic of Galaxies and Archimedean Classes

> [!abstract] Problem Statement
> Let $\mathcal{M}$ be a non-standard model of $\mathsf{PA}$, and let $(G, \prec)$ be its ordered set of galaxies $G = (M \setminus \mathbb{N}) / \!\sim$ from Theorem 12.4.4.
> 1. Prove that galaxy addition $[a] \oplus [b] := [a +^{\mathcal{M}} b]$ is a well-defined associative, commutative binary operation on $G$ satisfying $[a] \prec [b] \implies [a] \oplus [c] \prec [b] \oplus [c]$.
> 2. Show by an explicit counterexample that naive galaxy multiplication $[a] \odot [b] := [a \cdot^{\mathcal{M}} b]$ is **not** well-defined!
> 3. Define a coarser relation on $M \setminus \mathbb{N}$ by
>    $$
>    a \approx b :\iff \exists n \in \mathbb{N}^+ \, (a \le^{\mathcal{M}} n \cdot b \land b \le^{\mathcal{M}} n \cdot a).
>    $$
>    Prove that $\approx$ is an equivalence relation on $M \setminus \mathbb{N}$ whose equivalence classes (called **Archimedean classes**) are convex, that each Archimedean class contains infinitely many $\sim$-galaxies, and that the induced order on $(M \setminus \mathbb{N}) / \!\approx$ has neither a least nor a greatest element. *(Hint for no least Archimedean class: prove inside $\mathsf{PA}$ that $\forall a \exists b \, (b \cdot b \le a < S(b) \cdot S(b))$.)*

### Problem 12.4.6: Galaxies in Uncountable Non-Standard Models

> [!abstract] Problem Statement
> 1. Observe that Steps 1–4 of the proof of Theorem 12.4.4 never used countability of $\mathcal{M}$! Verify that for *every* non-standard model $\mathcal{M} \models \mathsf{PA}$ (countable or uncountable), every galaxy $[a]$ is order-isomorphic to $(\mathbb{Z}, <)$ and the quotient $(G, \prec)$ is a dense linear order without endpoints.
> 2. Using Compactness and Downward Löwenheim–Skolem on $\mathcal{L}_A$ expanded by uncountably many constants $\{ c_\alpha \mid \alpha < \omega_1 \}$ (where $\omega_1$ is the first uncountable ordinal from Chapter 7), construct a non-standard model $\mathcal{M} \models \mathrm{Th}(\mathfrak{N})$ of cardinality $\aleph_1$ whose set of galaxies $(G, \prec)$ contains an order-isomorphic copy of $(\omega_1, <)$.
> 3. Deduce that for the model $\mathcal{M}$ constructed in part (2), $(G, \prec)$ cannot be order-embedded into $(\mathbb{R}, <)$—in sharp contrast with every countable non-standard model of $\mathsf{PA}$, where $(G, \prec) \cong (\mathbb{Q}, <) \subseteq \mathbb{R}$.

---

# Skeleton Index

## 12.1 The Language of Arithmetic and Robinson Arithmetic ($\mathsf{Q}$)

### The Language $\mathcal{L}_A$, Numerals, and the Standard Structure
- Specify the non-logical signature of the language of first-order arithmetic $\mathcal{L}_A$, including the arity and kind of each symbol, and define the standard structure $\mathfrak{N}$.
- State the standard arithmetical abbreviations for inequality, non-strict inequalities, reversed inequalities, and the falsum sentence $\bot$ in $\mathcal{L}_A$.
- Define the canonical numeral $\overline{n}$ recursively for every $n \in \mathbb{N}$, distinguish the natural number $n$ from the formal term $\overline{n}$, and state the value of $\overline{n}^{\mathfrak{N}}$.

### The Axioms of Robinson Arithmetic ($\mathsf{Q}$)
- State all ten axioms (Q1)–(Q10) of Robinson Arithmetic $\mathsf{Q}$ in $\mathcal{L}_A$, and explain the role of each axiom group.
- Distinguish the arithmetic axioms (Q1)–(Q2) of $\mathsf{Q}$ from the first-order quantifier axiom schemes of the Hilbert calculus $\mathcal{H}_1$.
- Explain why $\mathsf{Q}$ is finitely axiomatized and sound with respect to $\mathfrak{N}$, and deduce the consistency of $\mathsf{Q}$.

### Numeral Correctness in $\mathsf{Q}$
- State and prove **Theorem 12.1.1 (Numeral Correctness Theorem)** in all six parts: addition of numerals, multiplication of numerals, evaluation of arbitrary closed $\mathcal{L}_A$-terms, distinctness of distinct numerals, the Bounded Quantifier Lemma (for both $<$ and $\le$), and order comparison of numerals.
- Distinguish metalevel induction from formal induction inside $\mathsf{Q}$ in the proof of Theorem 12.1.1.
- **Worked Example — A Purely Induction-Free Derivation of $\overline{2} \cdot \overline{2} = \overline{4}$ in $\mathsf{Q}$:** Write out a complete, explicit derivation inside $\mathsf{Q}$ of the sentence $\overline{2} \cdot \overline{2} = \overline{4}$, justifying every line solely by axioms (Q4)–(Q7) and equality axioms (E1)–(E4) without using any form of induction.

### The Dramatic Weakness of $\mathsf{Q}$: An Explicit Non-Standard Countermodel
- State and prove **Theorem 12.1.2 (Non-Standard Countermodel of $\mathsf{Q}$)**: construct an explicit non-standard model $\mathfrak{M}$ of $\mathsf{Q}$, verify all ten axioms (Q1)–(Q10), and identify four true universal sentences of $\mathfrak{N}$ that fail in $\mathfrak{M}$ and are therefore unprovable in $\mathsf{Q}$.
- Explain why a single non-standard fixed point of successor is insufficient to refute commutativity of addition in $\mathsf{Q}$.
- **Worked Example — "Cheap Incompleteness" of $\mathsf{Q}$:** Recall that a consistent theory $T$ is complete if for every sentence $\sigma$ of its language, either $T \vdash \sigma$ or $T \vdash \neg\sigma$. Prove that $\mathsf{Q}$ is incomplete by exhibiting a sentence $\sigma$ such that $\mathsf{Q} \nvdash \sigma$ and $\mathsf{Q} \nvdash \neg\sigma$, and explain why this is not yet Gödel's Incompleteness Theorem.
- Complete Problems 12.1.1–12.1.6 in Section 12.1 Exercises.

## 12.2 First-Order Peano Arithmetic ($\mathsf{PA}$)

### The First-Order Induction Axiom Schema and $\mathsf{PA}$
- State the First-Order Induction Axiom Schema $\mathrm{Ind}_\varphi$ (including parameters), explain why parameters are required, and define first-order Peano Arithmetic $\mathsf{PA}$.
- Compare first-order $\mathsf{PA}$ with second-order Peano arithmetic in terms of expressiveness, deductive machinery, and categoricity.
- Justify the soundness and consistency of $\mathsf{PA}$ with respect to $\mathfrak{N}$.

### Developing Algebra and Order Formally Inside $\mathsf{PA}$
- State and prove **Theorem 12.2.1 (Algebraic Laws in $\mathsf{PA}$)** in a non-circular dependency order: associativity of $+$, left additive identity, left successor in $+$, commutativity of $+$, additive cancellation, left multiplicative annihilator, left successor in $\cdot$, commutativity of $\cdot$, distributivity, associativity of $\cdot$, and multiplicative identity.
- State and prove **Theorem 12.2.2 (Order Laws and Trichotomy in $\mathsf{PA}$)**: additive characterizations of $<$ and $\le$, irreflexivity, transitivity, least element and discreteness laws, trichotomy (Q10) and exclusivity, order compatibility with $+$ and $\cdot$, and multiplicative cancellation. Deduce that $\mathsf{PA}$ extends $\mathsf{Q}$.

### Strong Induction, the Least Number Principle, and Elementary Number Theory in $\mathsf{PA}$
- Define the bounded quantifier abbreviations $\forall z < t$, $\exists z < t$, $\forall z \le t$, and $\exists z \le t$, stating the variable-occurrence restriction on $t$.
- State and prove **Theorem 12.2.3 (Strong Induction Schema and Least Number Principle Schema in $\mathsf{PA}$)** from ordinary induction.
- Explain the crucial restriction on which subsets of a model $\mathcal{M} \models \mathsf{PA}$ are governed by the Least Number Principle Schema.
- State and prove **Theorem 12.2.4 (Euclidean Division Algorithm in $\mathsf{PA}$)** (both existence and uniqueness).
- Define the divisibility formula $d \mid a$ in $\mathcal{L}_A$, and state and prove **Proposition 12.2.5 (Divisibility Basics in $\mathsf{PA}$)**: partial order laws, closure under linear combinations, size bound, bounded divisibility equivalence, and the Euclidean remainder criterion.
- Assess which results of elementary number theory transfer verbatim into $\mathsf{PA}$, which transfer only as schemas, and which require later machinery for encoding finite sequences.
- **Worked Example — Proving $\forall x \, (x \neq S(x))$ in $\mathsf{PA}$:** Contrast $\mathsf{PA}$ directly with Robinson Arithmetic $\mathsf{Q}$ by giving a complete formal proof of $\forall x \, (x \neq S(x))$ inside $\mathsf{PA}$.
- **Worked Example — The Halving Lemma in $\mathsf{PA}$:** Prove inside $\mathsf{PA}$ that every number is either even or odd, i.e., $\mathsf{PA} \vdash \forall x \exists y \, (x = y + y \lor x = S(y + y))$.
- Complete Problems 12.2.1–12.2.6 in Section 12.2 Exercises.

## 12.3 The Arithmetical Hierarchy and $\Sigma_1$-Completeness of $\mathsf{Q}$

### Bounded Quantifiers and the Arithmetical Hierarchy
- Explain why the bounded variable $x$ must not occur in the bounding term $t$ in a bounded quantifier.
- Define the syntactic classes $\Delta_0$ ($=\Sigma_0=\Pi_0$), $\Sigma_n$, and $\Pi_n$ of the Arithmetical Hierarchy for all $n \in \mathbb{N}$, and describe their inclusion structure.
- Classify divisibility, primality, Goldbach's Conjecture, the infinitude of primes, and the Twin Prime Conjecture within the Arithmetical Hierarchy.
- Distinguish strict syntactic membership in $\Sigma_n$ or $\Pi_n$ from being $\Sigma_n$, $\Pi_n$, or $\Delta_n$ over a theory $T$.

### $\Delta_0$-Completeness and $\Sigma_1$-Completeness of $\mathsf{Q}$
- State and prove **Theorem 12.3.1 ($\Delta_0$-Completeness Theorem)**.
- State and prove **Theorem 12.3.2 ($\Sigma_1$-Completeness Theorem for $\mathsf{Q}$)**.
- State and prove **Corollary 12.3.3 ($\Sigma_1$-Equivalence and $\Pi_1$-Refutability)**, and explain its consequence for any $\Pi_1$-statement (such as Goldbach's Conjecture) that might be independent of a consistent extension of $\mathsf{Q}$.

### Limits of $\mathsf{Q}$, Consistency vs. $\Sigma_1$-Soundness, and Bounded Collection
- Define consistency, $\Sigma_1$-soundness, and soundness (with respect to $\mathfrak{N}$) for an $\mathcal{L}_A$-theory $T$.
- State and prove **Proposition 12.3.4**: establish whether $\mathsf{Q}$ is $\Pi_1$-complete, state and prove the implication hierarchy among soundness, $\Sigma_1$-soundness, and consistency, and construct an explicit consistent extension of $\mathsf{Q}$ separating consistency from $\Sigma_1$-soundness.
- State and prove **Theorem 12.3.5 (Bounded $\Sigma_1$-Collection in $\mathsf{PA}$)**, and describe its effect on the closure properties of $\Sigma_1$-formulas over $\mathsf{PA}$.
- Outline how $\Delta_0$- and $\Sigma_1$-formulas connect to computability, arithmetization of provability, and Gödel's Second Incompleteness Theorem.
- **Worked Example — $\Delta_0$-Formulas for Primality and Explicit $\mathsf{Q}$-Derivations of $\mathrm{Prime}(\overline{3})$ and $\neg\mathrm{Prime}(\overline{6})$:** Consider the $\Delta_0$-formula $\mathrm{Prime}(p) :\equiv \overline{1} < p \land \forall d \le p \, \big((\exists q \le p \, (d \cdot q = p)) \to (d = \overline{1} \lor d = p)\big)$. (1) Verify that $\mathrm{Prime}(p)$ defines the set of prime numbers in $\mathfrak{N}$ (and is equivalent in $\mathsf{PA}$ to the unbounded definition). (2) Trace explicitly how the proof of Theorem 12.3.1 produces formal $\mathsf{Q}$-derivations of $\mathrm{Prime}(\overline{3})$ and $\neg\mathrm{Prime}(\overline{6})$.
- **Worked Example — $\Sigma_1$-Completeness in Action vs. the $\Pi_1$ Barrier:** Consider the two sentences $\sigma :\equiv \exists x \exists y \, (0 < x \land 0 < y \land x \cdot x + y \cdot y = \overline{25})$ and $\pi :\equiv \forall x \forall y \, (x + y = y + x)$. Classify both sentences in the Arithmetical Hierarchy, prove $\mathsf{Q} \vdash \sigma$ directly, and explain the structural reason why the proof strategy for $\sigma$ breaks down completely for $\pi$.
- Complete Problems 12.3.1–12.3.6 in Section 12.3 Exercises.

## 12.4 Non-Standard Models of Arithmetic

### Existence of Non-Standard Models via Compactness
- Define True Arithmetic $\mathrm{Th}(\mathfrak{N})$.
- State and prove **Theorem 12.4.1 (Existence of Non-Standard Models of $\mathrm{Th}(\mathfrak{N})$ and $\mathsf{PA}$)** for every infinite cardinal $\kappa \ge \aleph_0$, paying special attention to why a countable model built this way is not isomorphic to $\mathfrak{N}$.

### The Standard Initial Segment and the End-Extension Property
- State and prove **Theorem 12.4.2 (Standard Initial Segment and End-Extension Theorem)** for an arbitrary model $\mathcal{M} \models \mathsf{Q}$: unique embedding of $\mathfrak{N}$, initial segment / end-extension property, position of non-standard elements relative to standard numerals, and absoluteness / preservation of $\Delta_0$-formulas and true $\Sigma_1$-sentences.

### The Overspill Principle and Undefinability of the Standard Cut
- State and prove **Theorem 12.4.3**:
  - the Overspill Principle (in sharpened form with an arbitrary non-standard upper bound);
  - the Basic Underspill Principle;
  - undefinability of the standard cut $\mathbb{N}$ in any non-standard model $\mathcal{M} \models \mathsf{PA}$, and non-existence of a least non-standard element.
- Reconcile the non-existence of a least element in $M \setminus \mathbb{N}$ with the Least Number Principle Schema of Theorem 12.2.3.

### The Exact Order Type of Every Countable Non-Standard Model of $\mathsf{PA}$
- State and prove **Theorem 12.4.4 (Order Type of Every Countable Non-Standard Model of $\mathsf{PA}$)**: define the finite-distance equivalence relation on $M \setminus \mathbb{N}$, analyze the structure and order type of each galaxy, classify the induced order on the quotient set of galaxies, and determine the global order type of $(M, <^{\mathcal{M}})$.
- Reconcile the existence of non-standard models of $\mathsf{PA}$ with Dedekind's Categoricity Theorem for second-order Peano arithmetic.
- Explain how a non-standard model can satisfy $\mathsf{PA} \cup \{\neg\mathrm{Con}(\mathsf{PA})\}$ despite the consistency of $\mathsf{PA}$, and state the content of Tennenbaum's Theorem on the computability of non-standard arithmetic.
- **Worked Example — Navigating Galaxies and Locating Non-Standard Primes:** Let $\mathcal{M}$ be a non-standard model of $\mathsf{PA}$, and let $c \in M \setminus \mathbb{N}$ be any non-standard element. (1) Prove that $c$, $2c$, and $c^2$ lie in three strictly ascending galaxies: $[c] \prec [2c] \prec [c^2]$ (and more generally $[c^k] \prec [c^{k+1}]$ for every standard $k \in \mathbb{N}^+$). (2) Prove that there exists a non-standard prime $p \in M \setminus \mathbb{N}$ strictly below $c$.
- **Worked Example — A Non-Standard "Universal Multiple":** Prove that every non-standard model $\mathcal{M} \models \mathsf{PA}$ contains a nonzero element $m \in M \setminus \{0\}$ that is divisible in $\mathcal{M}$ by every standard positive integer $k \in \mathbb{N}^+$.
- Complete Problems 12.4.1–12.4.6 in Section 12.4 Exercises.
