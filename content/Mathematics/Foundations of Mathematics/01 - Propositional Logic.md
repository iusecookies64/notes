# Chapter 1: Propositional Logic

Modern mathematics achieves its extraordinary reliability by separating *what a statement means* from *how a statement is proved*. In everyday mathematical practice—calculus, linear algebra, or elementary analysis—we weave together logical reasoning, set-theoretic language, and arithmetic intuition so effortlessly that the logical machinery itself disappears into the background. Yet when we ask foundational questions—*Can every true mathematical statement be proved? Is our axiomatic system free of hidden contradictions? What does it even mean for a proof to exist?*—informal reasoning is no longer enough. We must turn logic itself into a precise mathematical object that we can analyze with the same rigor we apply to groups, vector spaces, or metric spaces.

This chapter builds the first floor of that edifice: **propositional logic**. Here we ignore the internal structure of statements (predicates, functions, and quantifiers, which arrive in Chapter 2) and study purely how compound propositions are assembled from atomic ones using logical connectives. Despite this austere simplicity, propositional logic already exhibits every central theme of the entire textbook: the strict separation between *syntax* (formal strings and mechanical derivations) and *semantics* (truth valuations and logical consequence), the necessity of *unique readability* for recursive definitions (an idea that will resurface when we encode syntax as integers in Chapter 14), the exact match between provability and truth (**Soundness** and **Completeness**), and the surprising power of **Compactness** to transfer finite mathematical facts into infinite ones.

---

# 1.1 Formal Languages and Propositional Syntax

If we wish to prove theorems *about* mathematical proofs, we must first eliminate every trace of ambiguity from our formulas. Natural language is notoriously slippery: a sentence such as *"Not $A$ and $B$ implies $C$"* can be parsed in at least three distinct ways depending on how negation, conjunction, and implication are grouped. To reason rigorously about logical formulas, we define an artificial symbolic language whose grammar is completely rigid, mechanical, and unambiguous.

## Object Language, Metalanguage, and Alphabet

Before introducing a single symbol, we must draw a sharp boundary between two levels of discourse:

- The **object language**, denoted $\mathcal{L}_{\mathrm{prop}}$, is the formal symbolic language we are studying. Its expressions are finite strings built from a fixed stock of symbols according to explicit formation rules.
- The **metalanguage** is the mathematical English (augmented with set theory, arithmetic, and variables such as $\varphi, \psi, \chi, \Gamma$) that we use *outside* the formal system to define $\mathcal{L}_{\mathrm{prop}}$, state theorems about it, and construct proofs.

This distinction is far from pedantic. The string $P_0 \to P_1$ belongs to the object language; the Greek letters $\varphi$ and $\psi$ do *not*. Instead, $\varphi$ and $\psi$ are **metavariables** standing for arbitrary formulas of $\mathcal{L}_{\mathrm{prop}}$, much as $f$ and $g$ stand for arbitrary functions in real analysis. Keeping object language and metalanguage separate prevents endless confusion later, especially when we distinguish between the formal symbol $\to$ inside a formula and the English word *"implies"* in a proof.

> [!abstract] Definition: Propositional Alphabet
> The **alphabet** $\Sigma$ of propositional logic consists of the following pairwise disjoint collections of atomic symbols:
> 1. A countably infinite set of **propositional variables** (also called **atoms** or **sentence letters**):
>    $$
>    \mathrm{Prop} = \{P_n : n \in \mathbb{N}\} = \{P_0, P_1, P_2, \dots\}.
>    $$
> 2. Two **primitive logical connectives**: $\neg$ (negation, unary) and $\to$ (conditional, binary).
> 3. Two **grouping symbols** (punctuation): $($ and $)$.
>
> A **string** (or **expression**) over $\Sigma$ is any finite sequence of symbols from $\Sigma$. We denote by $\Sigma^*$ the set of all finite strings over $\Sigma$, including the empty string $\varepsilon$ of length $0$. For any string $s \in \Sigma^*$, we write $|s| \in \mathbb{N}$ for its length (the number of symbol occurrences in $s$).

Why do we choose only $\neg$ and $\to$ as primitive connectives, omitting familiar friends such as disjunction ($\lor$), conjunction ($\land$), and the biconditional ($\leftrightarrow$)? The answer is pure mathematical economy. Every structural induction or syntactic proof we write over $\mathcal{L}_{\mathrm{prop}}$ requires one case per primitive connective; having only two primitive connectives cuts our workload in half without sacrificing a shred of expressive power. As we will prove in Section 1.2, every truth-functional connective can already be expressed using $\neg$ and $\to$ alone.

Accordingly, we introduce $\lor$, $\land$, and $\leftrightarrow$ strictly as **metalinguistic abbreviations** (shorthand notations for strings written in the primitive alphabet $\Sigma$), rather than new symbols of $\Sigma$. For any formulas $\varphi$ and $\psi$:
$$
\begin{aligned}
(\varphi \lor \psi) &:\equiv (\neg \varphi \to \psi), \\
(\varphi \land \psi) &:\equiv \neg(\varphi \to \neg \psi), \\
(\varphi \leftrightarrow \psi) &:\equiv ((\varphi \to \psi) \land (\psi \to \varphi)).
\end{aligned}
$$
Here the symbol $:\equiv$ means *"is an abbreviation for the exact official string."* When writing formulas in prose, we also adopt standard informal conventions to keep expressions legible: we often drop the outermost pair of parentheses of a standalone formula (writing $\varphi \lor \psi :\equiv (\neg \varphi) \to \psi$, $\varphi \land \psi :\equiv \neg(\varphi \to \neg \psi)$, and $\varphi \leftrightarrow \psi :\equiv (\varphi \to \psi) \land (\psi \to \varphi)$, where the parentheses around $\neg \varphi$ in $(\neg\varphi) \to \psi$ serve purely as visual grouping so the reader does not confuse it with $\neg(\varphi \to \psi)$), and in informal examples we sometimes use $p, q, r$ to denote distinct variables such as $P_0, P_1, P_2$. Beneath these conveniences, however, every theorem and proof in this chapter applies strictly to the official parenthesized strings over $\Sigma$.

## Inductive Definition of Propositional Formulas

Not every string in $\Sigma^*$ is grammatically meaningful: strings such as $)P_0 \to \neg($ or $\to P_1 P_2$ are syntactic gibberish. We want to carve out the exact subset $\mathrm{Form}_{\mathrm{prop}} \subseteq \Sigma^*$ of **well-formed formulas** (or simply **formulas**). There are two natural ways to describe this subset—one working *bottom-up* by stages, the other working *top-down* via closure—and seeing why they coincide illuminates the very nature of inductive definitions.

> [!abstract] Definition: Well-Formed Propositional Formulas
> **Bottom-Up (Recursive Generation) Definition.** Define a sequence of subsets $(F_k)_{k \in \mathbb{N}}$ of $\Sigma^*$ recursively by:
> $$
> \begin{aligned}
> F_0 &:= \mathrm{Prop}, \\
> F_{k+1} &:= F_k \cup \{\neg \varphi : \varphi \in F_k\} \cup \{(\varphi \to \psi) : \varphi, \psi \in F_k\} \quad \text{for every } k \in \mathbb{N}.
> \end{aligned}
> $$
> Let $\mathrm{Form}_{\mathrm{prop}}^{\downarrow} := \bigcup_{k \in \mathbb{N}} F_k$.
>
> **Top-Down (Intersection) Definition.** Call a subset $X \subseteq \Sigma^*$ **inductive** (or **formula-closed**) if:
> 1. $\mathrm{Prop} \subseteq X$;
> 2. whenever $\varphi \in X$, we have $\neg \varphi \in X$;
> 3. whenever $\varphi, \psi \in X$, we have $(\varphi \to \psi) \in X$.
>
> Let $\mathrm{Form}_{\mathrm{prop}}^{\uparrow} := \bigcap \{X \subseteq \Sigma^* : X \text{ is inductive}\}$.

Notice that the intersection in the top-down definition is taken over a nonempty family of subsets of $\Sigma^*$, because $\Sigma^*$ itself is trivially inductive. Think of the bottom-up definition as building formulas layer by layer from atoms (stage $F_k$ collects all formulas whose construction requires at most $k$ connective applications), whereas the top-down definition characterizes the *smallest* set of strings containing all atoms and closed under our two formation operations. Do these two viewpoints produce the exact same set?

> [!theorem] Proposition 1.1.1 (Equivalence of Bottom-Up and Top-Down Definitions)
> $\mathrm{Form}_{\mathrm{prop}}^{\downarrow} = \mathrm{Form}_{\mathrm{prop}}^{\uparrow}$.

**Proof:** First observe by an immediate induction on $k \in \mathbb{N}$ that the stages are nested: $F_0 \subseteq F_1 \subseteq F_2 \subseteq \cdots$, so $F_j \subseteq F_m$ whenever $j \le m$.

To show $\mathrm{Form}_{\mathrm{prop}}^{\uparrow} \subseteq \mathrm{Form}_{\mathrm{prop}}^{\downarrow}$, it suffices to prove that $\mathrm{Form}_{\mathrm{prop}}^{\downarrow}$ is inductive, since $\mathrm{Form}_{\mathrm{prop}}^{\uparrow}$ is contained in every inductive set.
1. $\mathrm{Prop} = F_0 \subseteq \bigcup_{k \in \mathbb{N}} F_k = \mathrm{Form}_{\mathrm{prop}}^{\downarrow}$.
2. If $\varphi \in \mathrm{Form}_{\mathrm{prop}}^{\downarrow}$, then $\varphi \in F_k$ for some $k \in \mathbb{N}$, whence $\neg \varphi \in F_{k+1} \subseteq \mathrm{Form}_{\mathrm{prop}}^{\downarrow}$.
3. If $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}^{\downarrow}$, then $\varphi \in F_j$ and $\psi \in F_k$ for some $j, k \in \mathbb{N}$. Setting $m := \max(j, k)$, nesting gives $\varphi, \psi \in F_m$, and therefore $(\varphi \to \psi) \in F_{m+1} \subseteq \mathrm{Form}_{\mathrm{prop}}^{\downarrow}$.

Hence $\mathrm{Form}_{\mathrm{prop}}^{\downarrow}$ is inductive, giving $\mathrm{Form}_{\mathrm{prop}}^{\uparrow} \subseteq \mathrm{Form}_{\mathrm{prop}}^{\downarrow}$.

For the reverse inclusion $\mathrm{Form}_{\mathrm{prop}}^{\downarrow} \subseteq \mathrm{Form}_{\mathrm{prop}}^{\uparrow}$, let $X \subseteq \Sigma^*$ be any inductive set. We prove by mathematical induction on $k \in \mathbb{N}$ that $F_k \subseteq X$ for all $k \in \mathbb{N}$. For the base case $k = 0$, $F_0 = \mathrm{Prop} \subseteq X$ by condition (1) of inductiveness. For the inductive step, assume $F_k \subseteq X$. Every element of $F_{k+1}$ belongs to $F_k$, or has the form $\neg \varphi$ for some $\varphi \in F_k \subseteq X$, or has the form $(\varphi \to \psi)$ for some $\varphi, \psi \in F_k \subseteq X$. In all three cases, the closure properties of $X$ force that element into $X$. Thus $F_{k+1} \subseteq X$. It follows that $\mathrm{Form}_{\mathrm{prop}}^{\downarrow} = \bigcup_{k \in \mathbb{N}} F_k \subseteq X$. Because $X$ was an arbitrary inductive set, $\mathrm{Form}_{\mathrm{prop}}^{\downarrow}$ is contained in their intersection $\mathrm{Form}_{\mathrm{prop}}^{\uparrow}$. $\blacksquare$

Henceforth we drop the superscripts and denote this common set simply by $\mathrm{Form}_{\mathrm{prop}}$.

## Structural Induction

The top-down characterization immediately yields our primary engine for proving universal statements about formulas: **Structural Induction**. Rather than inducting clumsily on string length or stage index, we mirror the grammar directly.

> [!theorem] Theorem 1.1.2 (Principle of Structural Induction)
> Let $S \subseteq \mathrm{Form}_{\mathrm{prop}}$ be a subset of formulas satisfying:
> 1. (**Base Case**) $\mathrm{Prop} \subseteq S$;
> 2. (**Negation Step**) whenever $\varphi \in S$, we have $\neg \varphi \in S$;
> 3. (**Conditional Step**) whenever $\varphi, \psi \in S$, we have $(\varphi \to \psi) \in S$.
>
> Then $S = \mathrm{Form}_{\mathrm{prop}}$.

**Proof:** Hypotheses (1)–(3) assert precisely that $S$ is an inductive subset of $\Sigma^*$. By the top-down definition of $\mathrm{Form}_{\mathrm{prop}}$, we have $\mathrm{Form}_{\mathrm{prop}} \subseteq S$. Since $S \subseteq \mathrm{Form}_{\mathrm{prop}}$ by assumption, $S = \mathrm{Form}_{\mathrm{prop}}$. $\blacksquare$

Before attacking deeper questions, let us extract one immediate structural consequence of Theorem 1.1.2. Every formula must be created in *some* way by our rules, and checking its very first symbol already tells us *which* rule produced it.

> [!theorem] Lemma 1.1.3 (Generation Decomposition Lemma)
> Define the three subsets of $\mathrm{Form}_{\mathrm{prop}}$:
> $$
> \mathcal{A} := \mathrm{Prop}, \qquad \mathcal{N} := \{\neg \varphi : \varphi \in \mathrm{Form}_{\mathrm{prop}}\}, \qquad \mathcal{C} := \{(\varphi \to \psi) : \varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}\}.
> $$
> Then $\mathrm{Form}_{\mathrm{prop}} = \mathcal{A} \cup \mathcal{N} \cup \mathcal{C}$, and the three sets $\mathcal{A}, \mathcal{N}, \mathcal{C}$ are pairwise disjoint. In particular, every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ is nonempty ($|\varphi| \ge 1$).

**Proof:** Clearly $\mathcal{A} \cup \mathcal{N} \cup \mathcal{C} \subseteq \mathrm{Form}_{\mathrm{prop}}$ because $\mathrm{Form}_{\mathrm{prop}}$ is inductive. Conversely, let $S := \mathcal{A} \cup \mathcal{N} \cup \mathcal{C}$. We have $\mathrm{Prop} = \mathcal{A} \subseteq S$; if $\varphi \in S$, then $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ so $\neg \varphi \in \mathcal{N} \subseteq S$; if $\varphi, \psi \in S$, then $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$ so $(\varphi \to \psi) \in \mathcal{C} \subseteq S$. By Structural Induction, $S = \mathrm{Form}_{\mathrm{prop}}$.

Every string in $\mathcal{A}$ begins with a symbol $P_n \in \mathrm{Prop}$, every string in $\mathcal{N}$ begins with $\neg$, and every string in $\mathcal{C}$ begins with $($. Because these symbols of $\Sigma$ are distinct, no string can belong to two of these sets, and every formula has length at least $1$. $\blacksquare$

## The Unique Readability Theorem

Why did we insist on wrapping every conditional $(\varphi \to \psi)$ in parentheses? Consider what happens without them: the string $P_0 \to P_1 \to P_2$ could be read either as $(P_0 \to P_1) \to P_2$ or as $P_0 \to (P_1 \to P_2)$, and when $P_0, P_1, P_2$ are all false, those two readings have opposite truth values! If a single string could be decomposed in two distinct ways, we could never assign a well-defined meaning to formulas by evaluating their subformulas.

The **Unique Readability Theorem** guarantees that our parenthesized grammar completely eliminates syntactic ambiguity: every formula can be parsed in *one and only one* way. To prove it rigorously, we measure the running excess of left parentheses over right parentheses as we scan a string from left to right.

For any string $s \in \Sigma^*$, define its **parenthesis balance** $b(s) \in \mathbb{Z}$ by
$$
b(s) := L(s) - R(s),
$$
where $L(s)$ is the number of occurrences of $($ in $s$ and $R(s)$ is the number of occurrences of $)$ in $s$. Observe that $b$ is additive under string concatenation: $b(uv) = b(u) + b(v)$ for all $u, v \in \Sigma^*$, with $b(\varepsilon) = 0$, $b(\texttt{(}) = 1$, $b(\texttt{)}) = -1$, and $b(a) = 0$ for every other symbol $a \in \Sigma$.

Recall that a string $u \in \Sigma^*$ is an **initial segment** (or **prefix**) of $s \in \Sigma^*$ if there exists $w \in \Sigma^*$ such that $s = uw$; it is a **proper initial segment** if in addition $u \neq s$ (equivalently, $|w| \ge 1$).

> [!theorem] Lemma 1.1.4 (Parenthesis-Balancing Lemma)
> For every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. $b(\varphi) = 0$ (equal numbers of left and right parentheses).
> 2. For every proper initial segment $u$ of $\varphi$, we have $b(u) \ge 0$.
> 3. If $\varphi$ begins with $($, then for every *nonempty* proper initial segment $u$ of $\varphi$, we have $b(u) > 0$.

**Proof:** We argue by Structural Induction on $\varphi$. Let $S$ be the set of all formulas $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ satisfying (1), (2), and (3).

- **Base Case ($\varphi = P_n$).** Here $L(P_n) = R(P_n) = 0$, so $b(P_n) = 0$. The only proper initial segment of $P_n$ is $\varepsilon$, which satisfies $b(\varepsilon) = 0 \ge 0$. Property (3) holds vacuously because $P_n$ does not begin with $($. Thus $P_n \in S$.
- **Negation Step ($\varphi = \neg \psi$, assuming $\psi \in S$).** By additivity of $b$,
  $$
  b(\neg \psi) = b(\neg) + b(\psi) = 0 + 0 = 0,
  $$
  verifying (1). Let $u$ be a proper initial segment of $\neg \psi$. Either $u = \varepsilon$ (giving $b(u) = 0 \ge 0$), or $u = \neg v$ where $v$ is a proper initial segment of $\psi$. In the latter case, the inductive hypothesis (2) for $\psi$ gives $b(u) = b(\neg) + b(v) = b(v) \ge 0$, verifying (2). Property (3) holds vacuously since $\neg \psi$ begins with $\neg$. Hence $\neg \psi \in S$.
- **Conditional Step ($\varphi = (\psi \to \chi)$, assuming $\psi, \chi \in S$).** First,
  $$
  b((\psi \to \chi)) = 1 + b(\psi) + 0 + b(\chi) - 1 = 1 + 0 + 0 - 1 = 0,
  $$
  proving (1). Now let $u$ be any nonempty proper initial segment of $(\psi \to \chi)$. Because $u$ begins with the leading $($ and stops strictly before the trailing $)$, $u$ must take one of four exhaustive forms:
  1. $u = \texttt{(}$, so $b(u) = 1 > 0$.
  2. $u = \texttt{(}v$ where $v$ is a nonempty initial segment of $\psi$ (possibly $v = \psi$). By inductive hypotheses (1) and (2) for $\psi$, $b(v) \ge 0$, so $b(u) = 1 + b(v) \ge 1 > 0$.
  3. $u = \texttt{(}\psi\to$, so $b(u) = 1 + b(\psi) + 0 = 1 > 0$.
  4. $u = \texttt{(}\psi\to w$ where $w$ is a nonempty initial segment of $\chi$ (possibly $w = \chi$). By inductive hypotheses (1) and (2) for $\chi$, $b(w) \ge 0$, so $b(u) = 1 + b(\psi) + 0 + b(w) = 1 + b(w) \ge 1 > 0$.

  In all four cases $b(u) > 0$, proving (3); since $b(\varepsilon) = 0 \ge 0$, property (2) follows as well. Thus $(\psi \to \chi) \in S$.

By Structural Induction, $S = \mathrm{Form}_{\mathrm{prop}}$. $\blacksquare$

The geometry behind Lemma 1.1.4 is vivid: if you plot $b(u)$ as a walk along the characters of a compound conditional $(\psi \to \chi)$, the walk steps up to height $1$ on the opening $($, never dips below height $1$ for the entire interior of the formula, and drops back to height $0$ only at the very last character $)$. That observation immediately forbids one formula from ever sitting inside the beginning of another.

> [!theorem] Lemma 1.1.5 (Prefix-Free Lemma)
> No proper initial segment of a formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ is itself a formula.

**Proof:** We prove by Structural Induction on $\varphi$ that the set $S$ of formulas having no proper initial segment in $\mathrm{Form}_{\mathrm{prop}}$ equals $\mathrm{Form}_{\mathrm{prop}}$.

- **Base Case ($\varphi = P_n$).** The only proper initial segment of $P_n$ is $\varepsilon$, and $\varepsilon \notin \mathrm{Form}_{\mathrm{prop}}$ by Lemma 1.1.3. Hence $P_n \in S$.
- **Negation Step ($\varphi = \neg \psi$, assuming $\psi \in S$).** Suppose for contradiction that a proper initial segment $u$ of $\neg \psi$ belongs to $\mathrm{Form}_{\mathrm{prop}}$. Since $u \neq \varepsilon$ by Lemma 1.1.3, $u$ must share the first symbol $\neg$ of $\neg \psi$. By Lemma 1.1.3, every formula beginning with $\neg$ lies in $\mathcal{N}$, so $u = \neg \theta$ for some $\theta \in \mathrm{Form}_{\mathrm{prop}}$. Deleting the leading $\neg$ from both strings shows that $\theta$ is a proper initial segment of $\psi$, contradicting the inductive hypothesis $\psi \in S$. Thus $\neg \psi \in S$.
- **Conditional Step ($\varphi = (\psi \to \chi)$).** Let $u$ be any proper initial segment of $\varphi$. If $u = \varepsilon$, then $u \notin \mathrm{Form}_{\mathrm{prop}}$ by Lemma 1.1.3. If $u$ is nonempty, then since $\varphi$ begins with $($, Lemma 1.1.4(3) gives $b(u) > 0$. By Lemma 1.1.4(1), every formula has parenthesis balance $0$, so $u \notin \mathrm{Form}_{\mathrm{prop}}$. Hence $(\psi \to \chi) \in S$.

By Structural Induction, $S = \mathrm{Form}_{\mathrm{prop}}$. $\blacksquare$

Everything is now in place for the crown jewel of propositional syntax.

> [!theorem] Theorem 1.1.6 (Unique Readability Theorem)
> Every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ belongs to **exactly one** of the following three classes, and its immediate constituents are uniquely determined:
> 1. $\varphi = P_n$ for a unique $n \in \mathbb{N}$;
> 2. $\varphi = \neg \psi$ for a unique $\psi \in \mathrm{Form}_{\mathrm{prop}}$;
> 3. $\varphi = (\psi \to \chi)$ for a unique ordered pair $(\psi, \chi) \in \mathrm{Form}_{\mathrm{prop}} \times \mathrm{Form}_{\mathrm{prop}}$.

**Proof:** Existence and mutual exclusivity of the three cases were already established in Lemma 1.1.3. It remains to verify uniqueness of the constituents in each case.

1. If $P_n = P_m$ as strings of length $1$, then $n = m$ since distinct propositional variables are distinct symbols of $\Sigma$.
2. If $\neg \psi = \neg \psi'$ as strings in $\Sigma^*$, deleting the first symbol from both sides yields $\psi = \psi'$.
3. Suppose $(\psi \to \chi) = (\psi' \to \chi')$ as strings in $\Sigma^*$, with $\psi, \psi', \chi, \chi' \in \mathrm{Form}_{\mathrm{prop}}$. Stripping the matching outer parentheses $($ and $)$ gives the string equality
   $$
   \psi \to \chi = \psi' \to \chi'.
   $$
   Compare the lengths $|\psi|$ and $|\psi'|$. If $|\psi| < |\psi'|$, then $\psi$ would be a proper initial segment of $\psi'$, contradicting the Prefix-Free Lemma (Lemma 1.1.5). Symmetrically, if $|\psi'| < |\psi|$, then $\psi'$ would be a proper initial segment of $\psi$, again contradicting Lemma 1.1.5. Therefore $|\psi| = |\psi'|$. Because both strings are initial segments of $\psi \to \chi = \psi' \to \chi'$ of the same length, they must coincide: $\psi = \psi'$. Finally, removing the identical prefix $\psi \to$ from both sides yields $\chi = \chi'$. $\blacksquare$

## Structural Recursion and Parse Trees

Just as Structural Induction lets us *prove properties* of all formulas, **Structural Recursion** lets us *define functions* on $\mathrm{Form}_{\mathrm{prop}}$ by specifying their action on atoms and their behavior under $\neg$ and $\to$. Wait—why wasn't Structural Recursion already obvious from the inductive definition? Because to define $h((\varphi \to \psi)) := g_{\to}(h(\varphi), h(\psi))$, we must be certain that no single string can be written simultaneously as $(\varphi \to \psi)$ and $(\varphi' \to \psi')$ with different pieces! If it could, the recipe might assign two conflicting values to the same input string. Unique Readability is the exact guarantor that turns our inductive grammar into a valid recursive domain.

> [!theorem] Theorem 1.1.7 (Structural Recursion Theorem)
> Let $A$ be any set, and suppose we are given functions
> $$
> g_0: \mathrm{Prop} \to A, \qquad g_{\neg}: A \to A, \qquad g_{\to}: A \times A \to A.
> $$
> Then there exists a **unique** function $h: \mathrm{Form}_{\mathrm{prop}} \to A$ satisfying, for all $n \in \mathbb{N}$ and all $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. $h(P_n) = g_0(P_n)$,
> 2. $h(\neg \varphi) = g_{\neg}(h(\varphi))$,
> 3. $h((\varphi \to \psi)) = g_{\to}(h(\varphi), h(\psi))$.

**Proof:** We first establish **uniqueness**. Suppose $h, h': \mathrm{Form}_{\mathrm{prop}} \to A$ both satisfy (1)–(3), and let $S := \{\varphi \in \mathrm{Form}_{\mathrm{prop}} : h(\varphi) = h'(\varphi)\}$. For every $P_n \in \mathrm{Prop}$, $h(P_n) = g_0(P_n) = h'(P_n)$, so $\mathrm{Prop} \subseteq S$. If $\varphi \in S$, then $h(\neg \varphi) = g_{\neg}(h(\varphi)) = g_{\neg}(h'(\varphi)) = h'(\neg \varphi)$, so $\neg \varphi \in S$. If $\varphi, \psi \in S$, then $h((\varphi \to \psi)) = g_{\to}(h(\varphi), h(\psi)) = g_{\to}(h'(\varphi), h'(\psi)) = h'((\varphi \to \psi))$, so $(\varphi \to \psi) \in S$. By Structural Induction, $S = \mathrm{Form}_{\mathrm{prop}}$, whence $h = h'$.

For **existence**, we use the bottom-up stages $(F_k)_{k \in \mathbb{N}}$ from Proposition 1.1.1. First we claim that for every $k \in \mathbb{N}$, the immediate constituents of every compound formula in $F_{k+1}$ already live in $F_k$: specifically,
$$
\text{if } \neg \psi \in F_{k+1} \text{ then } \psi \in F_k, \qquad \text{and} \qquad \text{if } (\psi \to \chi) \in F_{k+1} \text{ then } \psi, \chi \in F_k.
$$
We verify this claim by induction on $k$. Suppose $\neg \psi \in F_{k+1} = F_k \cup \{\neg \alpha : \alpha \in F_k\} \cup \{(\alpha \to \beta) : \alpha, \beta \in F_k\}$. By Lemma 1.1.3, $\neg \psi$ cannot have the form $(\alpha \to \beta)$. If $\neg \psi = \neg \alpha$ for some $\alpha \in F_k$, then Unique Readability gives $\psi = \alpha \in F_k$. Otherwise $\neg \psi \in F_k$: this is impossible when $k = 0$ (since $F_0 = \mathrm{Prop}$ contains no negations), and when $k \ge 1$ the inductive hypothesis gives $\psi \in F_{k-1} \subseteq F_k$. The argument for $(\psi \to \chi) \in F_{k+1}$ is identical: if $(\psi \to \chi) = (\alpha \to \beta)$ with $\alpha, \beta \in F_k$, Unique Readability forces $\psi = \alpha \in F_k$ and $\chi = \beta \in F_k$; otherwise $(\psi \to \chi) \in F_k$, impossible for $k = 0$ and giving $\psi, \chi \in F_{k-1} \subseteq F_k$ for $k \ge 1$.

We now construct, by induction on $k \in \mathbb{N}$, a sequence of functions $h_k: F_k \to A$ such that:
- $h_k$ satisfies clauses (1)–(3) for every formula in $F_k$ (noting that by our claim, all immediate constituents of formulas in $F_k$ also lie in $F_k$), and
- for $k \ge 1$, $h_k$ extends $h_{k-1}$ (i.e., $h_k(\alpha) = h_{k-1}(\alpha)$ for all $\alpha \in F_{k-1}$).

For $k = 0$, set $h_0(P_n) := g_0(P_n)$ on $F_0 = \mathrm{Prop}$, which trivially satisfies (1)–(3) on $F_0$. Given $h_k: F_k \to A$, define $h_{k+1}: F_{k+1} \to A$ for each $\alpha \in F_{k+1}$ by:
$$
h_{k+1}(\alpha) :=
\begin{cases}
g_0(P_n) & \text{if } \alpha = P_n, \\
g_{\neg}(h_k(\psi)) & \text{if } \alpha = \neg \psi, \\
g_{\to}(h_k(\psi), h_k(\chi)) & \text{if } \alpha = (\psi \to \chi).
\end{cases}
$$
This definition is completely well-defined: by the Unique Readability Theorem, every $\alpha \in F_{k+1} \subseteq \mathrm{Form}_{\mathrm{prop}}$ falls into *exactly one* of the three cases with uniquely determined constituents, and by our claim those constituents belong to $F_k$, so $h_k$ is defined on them. Moreover, if $\alpha \in F_k$, then the inductive hypothesis that $h_k$ satisfies (1)–(3) on $F_k$ yields $h_{k+1}(\alpha) = h_k(\alpha)$ in each of the three cases. Consequently $h_{k+1}$ extends $h_k$, and hence for any $\alpha = \neg \psi \in F_{k+1}$ we have $\psi \in F_k \subseteq F_{k+1}$ and $h_{k+1}(\neg \psi) = g_{\neg}(h_k(\psi)) = g_{\neg}(h_{k+1}(\psi))$ (and analogously for $(\psi \to \chi) \in F_{k+1}$), so $h_{k+1}$ satisfies (1)–(3) on $F_{k+1}$.

Finally, define $h: \mathrm{Form}_{\mathrm{prop}} \to A$ by setting $h(\varphi) := h_k(\varphi)$ for any $k \in \mathbb{N}$ such that $\varphi \in F_k$. Since $h_0 \subseteq h_1 \subseteq h_2 \subseteq \cdots$ is a coherent chain of extensions, $h(\varphi)$ does not depend on the choice of $k$. Given any $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$, pick $k$ large enough that $\varphi, \psi \in F_k$; then $\neg \varphi, (\varphi \to \psi) \in F_{k+1}$, and the recursion equations for $h_{k+1}$ immediately verify (1)–(3) for $h$. $\blacksquare$

Structural Recursion immediately unlocks exact definitions of fundamental syntactic notions:

- **Set of propositional variables** $\mathrm{Var}: \mathrm{Form}_{\mathrm{prop}} \to \mathcal{P}(\mathrm{Prop})$:
  $$
  \mathrm{Var}(P_n) := \{P_n\}, \qquad \mathrm{Var}(\neg \varphi) := \mathrm{Var}(\varphi), \qquad \mathrm{Var}((\varphi \to \psi)) := \mathrm{Var}(\varphi) \cup \mathrm{Var}(\psi).
  $$
- **Set of subformulas** $\mathrm{Sub}: \mathrm{Form}_{\mathrm{prop}} \to \mathcal{P}(\mathrm{Form}_{\mathrm{prop}})$:
  $$
  \mathrm{Sub}(P_n) := \{P_n\}, \qquad \mathrm{Sub}(\neg \varphi) := \{\neg \varphi\} \cup \mathrm{Sub}(\varphi), \qquad \mathrm{Sub}((\varphi \to \psi)) := \{(\varphi \to \psi)\} \cup \mathrm{Sub}(\varphi) \cup \mathrm{Sub}(\psi).
  $$
  (Note that $\mathrm{Sub}$ uses a mildly more general form of recursion where $g_{\neg}$ and $g_{\to}$ also see the formulas themselves, justified by the exact same stage-wise proof—see Problem 1.1.5.)
- **Logical complexity** (connective count) $c: \mathrm{Form}_{\mathrm{prop}} \to \mathbb{N}$:
  $$
  c(P_n) := 0, \qquad c(\neg \varphi) := c(\varphi) + 1, \qquad c((\varphi \to \psi)) := c(\varphi) + c(\psi) + 1.
  $$
- **Parse tree (formation tree):** Thanks to Unique Readability, every formula $\varphi$ corresponds to a unique finite rooted ordered tree whose root is labeled by $\varphi$, whose leaves are labeled by atoms $P_n$, where each node labeled $\neg \psi$ has a single child labeled $\psi$, and where each node labeled $(\psi \to \chi)$ has a left child labeled $\psi$ and a right child labeled $\chi$.

> [!note] Looking Ahead to Gödel Numbering (Chapter 14)
> Unique readability may seem like a modest bookkeeping theorem right now, yet it is the hidden pivot on which modern metamathematics turns. In Chapter 14, we will assign a unique natural number $\ulcorner \varphi \urcorner \in \mathbb{N}$—a **Gödel number**—to every formula and every formal proof in arithmetic. For arithmetic itself to talk faithfully about syntax (for example, to decode whether a number $n$ codes a valid application of Modus Ponens or a valid substitution), every syntactic object must decompose unambiguously into its sub-objects. That unambiguous decomposition starts right here with Theorem 1.1.6.

Let us consolidate these syntactic tools with two concrete worked examples.

> [!example] Example: Proving a Syntactic Invariant by Structural Induction
> For any formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, let $a(\varphi)$ denote the total number of occurrences of propositional variables in $\varphi$, and let $c_{\to}(\varphi)$ denote the total number of occurrences of the connective $\to$ in $\varphi$ (counting multiplicity, so $a((P_0 \to P_0)) = 2$ and $c_{\to}((P_0 \to P_0)) = 1$).
> 1. Define $a$ and $c_{\to}$ formally via Structural Recursion.
> 2. Prove that $a(\varphi) = c_{\to}(\varphi) + 1$ for every $\varphi \in \mathrm{Form}_{\mathrm{prop}}$.
> 3. Determine whether the number of occurrences of $\neg$ can be deduced from $a(\varphi)$ and $c_{\to}(\varphi)$, and justify your answer.

**Solution:**
First, let us define both functions cleanly using Theorem 1.1.7 with codomain $A = \mathbb{N}$. For the atom count $a: \mathrm{Form}_{\mathrm{prop}} \to \mathbb{N}$, set
$$
a(P_n) := 1, \qquad a(\neg \varphi) := a(\varphi), \qquad a((\varphi \to \psi)) := a(\varphi) + a(\psi).
$$
For the conditional count $c_{\to}: \mathrm{Form}_{\mathrm{prop}} \to \mathbb{N}$, set
$$
c_{\to}(P_n) := 0, \qquad c_{\to}(\neg \varphi) := c_{\to}(\varphi), \qquad c_{\to}((\varphi \to \psi)) := c_{\to}(\varphi) + c_{\to}(\psi) + 1.
$$
By Theorem 1.1.7, both functions are uniquely well-defined on all of $\mathrm{Form}_{\mathrm{prop}}$, and an easy inspection of string concatenation confirms that they count symbol occurrences exactly.

Now we prove $a(\varphi) = c_{\to}(\varphi) + 1$ for all $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ by Structural Induction. Let $S := \{\varphi \in \mathrm{Form}_{\mathrm{prop}} : a(\varphi) = c_{\to}(\varphi) + 1\}$.
- **Base Case:** For every $P_n \in \mathrm{Prop}$, we have $a(P_n) = 1 = 0 + 1 = c_{\to}(P_n) + 1$, so $P_n \in S$.
- **Negation Step:** Suppose $\varphi \in S$, meaning $a(\varphi) = c_{\to}(\varphi) + 1$. Then
  $$
  a(\neg \varphi) = a(\varphi) = c_{\to}(\varphi) + 1 = c_{\to}(\neg \varphi) + 1,
  $$
  so $\neg \varphi \in S$.
- **Conditional Step:** Suppose $\varphi, \psi \in S$, so $a(\varphi) = c_{\to}(\varphi) + 1$ and $a(\psi) = c_{\to}(\psi) + 1$. Adding these identities gives
  $$
  \begin{aligned}
  a((\varphi \to \psi)) &= a(\varphi) + a(\psi) \\
  &= (c_{\to}(\varphi) + 1) + (c_{\to}(\psi) + 1) \\
  &= (c_{\to}(\varphi) + c_{\to}(\psi) + 1) + 1 \\
  &= c_{\to}((\varphi \to \psi)) + 1,
  \end{aligned}
  $$
  so $(\varphi \to \psi) \in S$.

By Structural Induction (Theorem 1.1.2), $S = \mathrm{Form}_{\mathrm{prop}}$, proving the invariant. (Graph-theoretically, this is the classic identity that a full binary tree with $k$ internal binary nodes has $k + 1$ leaves!)

Finally, the number of occurrences of $\neg$ *cannot* be deduced from $a(\varphi)$ and $c_{\to}(\varphi)$: for any $k \in \mathbb{N}$, the formula $\underbrace{\neg \neg \cdots \neg}_{k \text{ times}} P_0$ satisfies $a = 1$ and $c_{\to} = 0$, yet contains exactly $k$ occurrences of $\neg$. Adding unary connectives leaves the binary branching balance completely untouched. $\blacksquare$

Next, let us see how the Parenthesis-Balancing Lemma turns Unique Readability into a concrete diagnostic test for deciding whether a string is a formula and locating its unique main connective.

> [!example] Example: Parenthesis-Balancing Diagnostics and Locating the Main Connective
> Consider the following two strings over $\Sigma$:
> $$
> s_1 := ((P_0 \to \neg P_1) \to (\neg(P_2 \to P_0) \to P_1)), \qquad s_2 := ((P_0 \to P_1) \to \neg P_2 \to P_0).
> $$
> 1. Prove that for every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ and every decomposition $\varphi = u \to w$, we have $b(u) \ge 1$.
> 2. Deduce that in any conditional formula $\varphi = (\psi \to \chi)$, the *main* occurrence of $\to$ is the **unique** occurrence of $\to$ whose preceding prefix has parenthesis balance exactly $1$.
> 3. Use this criterion to determine whether $s_1$ and $s_2$ belong to $\mathrm{Form}_{\mathrm{prop}}$, and for any valid formula, identify its immediate subformulas and complete parse tree structure.

**Solution:**
Let us first prove (1) by Structural Induction on $\varphi$.
- **Base Case ($\varphi = P_n$):** Vacuously true, since $P_n$ contains no occurrence of $\to$.
- **Negation Step ($\varphi = \neg \psi$):** If $\neg \psi = u \to w$, then $u$ cannot be empty (the first symbol is $\neg$, not $\to$), so $u = \neg u'$ with $\psi = u' \to w$. By the inductive hypothesis for $\psi$, $b(u) = b(\neg) + b(u') = b(u') \ge 1$.
- **Conditional Step ($\varphi = (\psi \to \chi)$):** If $\varphi = u \to w$, then $u$ is a nonempty proper initial segment of $\varphi$ (since $\varphi$ starts with $($, not $\to$). By Lemma 1.1.4(3), $b(u) > 0$, i.e., $b(u) \ge 1$.

This proves (1) for all $\varphi \in \mathrm{Form}_{\mathrm{prop}}$.

Now we prove (2). Write $\varphi = (\psi \to \chi)$. Any occurrence of $\to$ in $\varphi$ falls into one of three places:
- **Inside $\psi$:** Here $\varphi = \texttt{(}u \to w$ where $u$ precedes an occurrence of $\to$ in $\psi$. By (1), $b(u) \ge 1$, so the prefix $\texttt{(}u$ in $\varphi$ has balance $1 + b(u) \ge 2$.
- **The main connective:** Here the prefix is $\texttt{(}\psi$, which by Lemma 1.1.4(1) has balance $1 + b(\psi) = 1 + 0 = 1$.
- **Inside $\chi$:** Here the prefix is $\texttt{(}\psi \to u$ where $u$ precedes an occurrence of $\to$ in $\chi$. By Lemma 1.1.4(1) and part (1), its balance is $1 + b(\psi) + 0 + b(u) = 1 + b(u) \ge 2$.

Thus the main connective $\to$ is indeed the *unique* occurrence of $\to$ preceded by a prefix of balance $1$!

Now apply this diagnostic to $s_1$ and $s_2$:

- **Analyzing $s_2 = ((P_0 \to P_1) \to \neg P_2 \to P_0)$:** Let us scan $s_2$ and record the parenthesis balance immediately before each occurrence of $\to$:
  - First $\to$ (prefix $((P_0$): balance $= 2$.
  - Second $\to$ (prefix $((P_0 \to P_1)$): balance $= 2 - 1 = 1$.
  - Third $\to$ (prefix $((P_0 \to P_1) \to \neg P_2$): balance $= 2 - 1 = 1$.

  There are *two* occurrences of $\to$ at balance $1$! By part (2), no formula of the form $(\psi \to \chi)$ can have two occurrences of $\to$ at balance $1$. Since $s_2$ starts with $($, Lemma 1.1.3 tells us that if $s_2$ were a formula, it would have to be of the form $(\psi \to \chi)$. Hence $s_2 \notin \mathrm{Form}_{\mathrm{prop}}$ (it fails because the inner conditional $\neg P_2 \to P_0$ is missing parentheses).

- **Analyzing $s_1 = ((P_0 \to \neg P_1) \to (\neg(P_2 \to P_0) \to P_1))$:** First check overall balance: $L(s_1) = 4$ and $R(s_1) = 4$, so $b(s_1) = 0$. Checking balances before each $\to$:
  - First $\to$ (prefix $((P_0$): balance $= 2$.
  - Second $\to$ (prefix $((P_0 \to \neg P_1)$): balance $= 1$ (unique main connective!).
  - Third $\to$ (prefix $((P_0 \to \neg P_1) \to (\neg(P_2$): balance $= 3$.
  - Fourth $\to$ (prefix $((P_0 \to \neg P_1) \to (\neg(P_2 \to P_0)$): balance $= 2$.

  Splitting $s_1$ at the unique balance-$1$ arrow yields the immediate subformulas
  $$
  \psi = (P_0 \to \neg P_1), \qquad \chi = (\neg(P_2 \to P_0) \to P_1).
  $$
  We verify recursively that both are formulas and trace the complete parse tree:
  - $\psi = (P_0 \to \neg P_1)$ splits into the atom $P_0$ and $\neg P_1$, which in turn has child $P_1$.
  - $\chi = (\neg(P_2 \to P_0) \to P_1)$ splits at its unique balance-$1$ arrow into $\neg(P_2 \to P_0)$ and the atom $P_1$; the left child $\neg(P_2 \to P_0)$ strips $\neg$ to yield $(P_2 \to P_0)$, which splits into the atoms $P_2$ and $P_0$.

  Since every leaf is an atom in $\mathrm{Prop}$ and every internal step obeys a formation clause, $s_1 \in \mathrm{Form}_{\mathrm{prop}}$, and by Unique Readability this parse tree is the *only* decomposition of $s_1$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 1.1 - Parenthesis-Balance Walks for Valid vs. Invalid Strings
> *Step plots of the prefix parenthesis balance $b(u_k)$ contrast the valid formula $s_1$, which has a unique main implication arrow at balance $1$ splitting it into $\psi$ and $\chi$, with the invalid string $s_2$, which contains two arrows on a flat $b=1$ plateau.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch01 - Propositional Logic/fig_1_1_parenthesis_balance/fig_1_1_parenthesis_balance.webp`

## 1.1 Exercises

### Problem 1.1.1: Unique Readability for Polish (Prefix) Notation

> [!abstract] Problem Statement
> In **Polish (prefix) notation**, parentheses are eliminated completely by placing every connective *before* its arguments. Let $\Sigma_{\mathrm{Pol}} := \mathrm{Prop} \cup \{\neg, \to\}$ (with no parentheses), and define $\mathrm{Form}_{\mathrm{Pol}} \subseteq \Sigma_{\mathrm{Pol}}^*$ inductively as the smallest set containing $\mathrm{Prop}$ such that:
> - if $\varphi \in \mathrm{Form}_{\mathrm{Pol}}$, then $\neg \varphi \in \mathrm{Form}_{\mathrm{Pol}}$;
> - if $\varphi, \psi \in \mathrm{Form}_{\mathrm{Pol}}$, then $\to \varphi \psi \in \mathrm{Form}_{\mathrm{Pol}}$.
>
> Define a weight function $w: \Sigma_{\mathrm{Pol}}^* \to \mathbb{Z}$ by assigning $w(P_n) = 1$, $w(\neg) = 0$, $w(\to) = -1$, and extending additively by $w(uv) = w(u) + w(v)$ (with $w(\varepsilon) = 0$).
> 1. Prove by structural induction that for every $\varphi \in \mathrm{Form}_{\mathrm{Pol}}$, we have $w(\varphi) = 1$, and for every nonempty proper initial segment $u$ of $\varphi$, we have $w(u) \le 0$.
> 2. Deduce the Prefix-Free Lemma and the Unique Readability Theorem for $\mathrm{Form}_{\mathrm{Pol}}$.
> 3. Prove that a string $s \in \Sigma_{\mathrm{Pol}}^*$ belongs to $\mathrm{Form}_{\mathrm{Pol}}$ *if and only if* $w(s) = 1$ and $w(u) \le 0$ for every nonempty proper initial segment $u$ of $s$.

### Problem 1.1.2: Symbol Length, Parentheses, and Subformula Bounds

> [!abstract] Problem Statement
> For any formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, recall that $|\varphi|$ is its string length, $a(\varphi)$ is the number of occurrences of atoms in $\varphi$, $c_{\neg}(\varphi)$ is the number of occurrences of $\neg$, and $c_{\to}(\varphi)$ is the number of occurrences of $\to$.
> 1. Express $|\varphi|$ purely as a linear function of $c_{\neg}(\varphi)$ and $c_{\to}(\varphi)$, and prove your formula by structural induction.
> 2. Prove that for every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, the cardinality of its subformula set satisfies
>    $$
>    |\mathrm{Sub}(\varphi)| \le a(\varphi) + c_{\neg}(\varphi) + c_{\to}(\varphi) = 2c_{\to}(\varphi) + c_{\neg}(\varphi) + 1,
>    $$
>    and characterize the exact structural condition on $\varphi$ under which equality holds.
> 3. Show that for every $k \in \mathbb{N}$, there exists a formula $\varphi_k \in \mathrm{Form}_{\mathrm{prop}}$ with $|\varphi_k| \ge 2^k$ yet $|\mathrm{Sub}(\varphi_k)| \le 2k + 1$.

### Problem 1.1.3: Failure of Unique Readability Without Parentheses

> [!abstract] Problem Statement
> Let $\Sigma_0 := \mathrm{Prop} \cup \{\neg, \to\}$, and define the unparenthesized formula set $\mathrm{Form}_0 \subseteq \Sigma_0^*$ as the smallest set containing $\mathrm{Prop}$ such that whenever $\varphi, \psi \in \mathrm{Form}_0$, both $\neg \varphi \in \mathrm{Form}_0$ and $\varphi \to \psi \in \mathrm{Form}_0$.
> 1. Exhibit two *distinct* mechanisms by which Unique Readability fails in $\mathrm{Form}_0$: one involving $\neg$ and $\to$, and one involving $\to$ alone.
> 2. Prove that if $\varphi \in \mathrm{Form}_0$ contains $n$ occurrences of $\to$ and no occurrences of $\neg$, then the number of distinct parse trees generating the string $\varphi$ equals the $n$-th Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$.
> 3. Prove that Structural Recursion fails on $\mathrm{Form}_0$: explicitly construct a set $A$ and functions $g_0: \mathrm{Prop} \to A$, $g_{\neg}: A \to A$, $g_{\to}: A \times A \to A$ for which *no* function $h: \mathrm{Form}_0 \to A$ satisfies the recursion equations $h(P_n) = g_0(P_n)$, $h(\neg \varphi) = g_{\neg}(h(\varphi))$, and $h(\varphi \to \psi) = g_{\to}(h(\varphi), h(\psi))$ for all $\varphi, \psi \in \mathrm{Form}_0$.

### Problem 1.1.4: Generalized Arity Languages and Unique Readability

> [!abstract] Problem Statement
> Suppose $\mathcal{F}$ is a set of connective symbols, where each symbol $f \in \mathcal{F}$ is assigned an arity $\mathrm{ar}(f) \in \mathbb{N}^+$. Consider the parenthesized prefix grammar over $\mathrm{Prop} \cup \mathcal{F} \cup \{\texttt{(}, \texttt{)}, \texttt{,}\}$ whose formation clauses are:
> - every $P_n \in \mathrm{Prop}$ is a formula;
> - if $f \in \mathcal{F}$ has arity $k = \mathrm{ar}(f)$ and $\varphi_1, \dots, \varphi_k$ are formulas, then $f(\varphi_1, \dots, \varphi_k)$ is a formula.
>
> Prove the Unique Readability Theorem for this generalized language by formulating and proving an appropriate parenthesis-and-comma balancing lemma.

### Problem 1.1.5: Parametric Structural Recursion and Simultaneous Substitution

> [!abstract] Problem Statement
> Prove the following **Parametric Structural Recursion Theorem** on $\mathrm{Form}_{\mathrm{prop}}$: given any set $A$ and functions
> $$
> g_0: \mathrm{Prop} \to A, \qquad g_{\neg}: \mathrm{Form}_{\mathrm{prop}} \times A \to A, \qquad g_{\to}: \mathrm{Form}_{\mathrm{prop}} \times \mathrm{Form}_{\mathrm{prop}} \times A \times A \to A,
> $$
> there exists a unique function $h: \mathrm{Form}_{\mathrm{prop}} \to A$ such that $h(P_n) = g_0(P_n)$, $h(\neg \varphi) = g_{\neg}(\varphi, h(\varphi))$, and $h((\varphi \to \psi)) = g_{\to}(\varphi, \psi, h(\varphi), h(\psi))$ for all $n \in \mathbb{N}$ and $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$.
>
> Use this theorem (or Theorem 1.1.7) to define **uniform substitution**: given any function $\sigma: \mathrm{Prop} \to \mathrm{Form}_{\mathrm{prop}}$, define its unique homomorphic extension $\bar{\sigma}: \mathrm{Form}_{\mathrm{prop}} \to \mathrm{Form}_{\mathrm{prop}}$, and prove that for any two substitutions $\sigma, \tau: \mathrm{Prop} \to \mathrm{Form}_{\mathrm{prop}}$, we have $\overline{\bar{\tau} \circ \sigma} = \bar{\tau} \circ \bar{\sigma}$.

### Problem 1.1.6: Universal Property Characterization of Unique Readability

> [!abstract] Problem Statement
> Let $X$ be a set equipped with a subset $B \subseteq X$, a unary operation $U: X \to X$, and a binary operation $M: X \times X \to X$ such that $X$ is the smallest subset of $X$ containing $B$ and closed under $U$ and $M$. Suppose $(X, B, U, M)$ satisfies the **Structural Recursion Property**: for every set $A$ and every triple of functions $(g_0: B \to A,\, g_U: A \to A,\, g_M: A \times A \to A)$, there exists a (necessarily unique) function $h: X \to A$ such that $h(b) = g_0(b)$ for all $b \in B$, $h(U(x)) = g_U(h(x))$ for all $x \in X$, and $h(M(x, y)) = g_M(h(x), h(y))$ for all $x, y \in X$.
>
> Prove the converse of Theorem 1.1.7: $(X, B, U, M)$ must satisfy **Unique Readability**, meaning that the three sets $B$, $\mathrm{ran}(U)$, and $\mathrm{ran}(M)$ are pairwise disjoint, $U$ is injective, and $M$ is injective.

---

# 1.2 Semantics, Truth Valuations, and Logical Consequence

So far, formulas in $\mathrm{Form}_{\mathrm{prop}}$ are nothing more than lifeless strings of ink governed by grammatical rules. It is time to breathe **meaning** into them. In classical propositional logic, the meaning of a sentence reduces to a single bit of information: whether it is *true* ($1$) or *false* ($0$). Moreover, our connectives are **truth-functional**: the truth value of a compound formula depends *exclusively* on the truth values of its immediate subformulas.

## Truth Valuations and Their Unique Extension

To evaluate every formula in $\mathrm{Form}_{\mathrm{prop}}$, we assign truth values freely to the atomic variables and propagate them upward through the connectives.

> [!abstract] Definition: Truth Valuation
> A **truth valuation** (or **truth assignment**) is any function
> $$
> v: \mathrm{Prop} \to \{0, 1\},
> $$
> where $1$ denotes *truth* and $0$ denotes *falsehood*. We denote the set of all truth valuations by $\mathcal{V} := \{0, 1\}^{\mathrm{Prop}}$.

Once $v$ fixes the truth value of every atom $P_n$, does it determine a unique truth value for every compound formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$? Here our hard work in Section 1.1 pays an immediate dividend.

> [!theorem] Theorem 1.2.1 (Unique Extension of Truth Valuations)
> For every truth valuation $v: \mathrm{Prop} \to \{0, 1\}$, there exists a **unique** function $\bar{v}: \mathrm{Form}_{\mathrm{prop}} \to \{0, 1\}$ satisfying, for all $n \in \mathbb{N}$ and all $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. $\bar{v}(P_n) = v(P_n)$;
> 2. $\bar{v}(\neg \varphi) = 1 - \bar{v}(\varphi)$;
> 3. $\bar{v}((\varphi \to \psi)) = \max(1 - \bar{v}(\varphi), \bar{v}(\psi))$, that is, $\bar{v}((\varphi \to \psi)) = 0$ if and only if $\bar{v}(\varphi) = 1$ and $\bar{v}(\psi) = 0$.

**Proof:** Apply the Structural Recursion Theorem (Theorem 1.1.7) with $A = \{0, 1\}$, $g_0 = v$, $g_{\neg}(x) = 1 - x$, and $g_{\to}(x, y) = \max(1 - x, y)$. Existence and uniqueness of $\bar{v}$ follow immediately. $\blacksquare$

> [!figure] Figure Placeholder: Figure 1.2 - Bottom-Up Truth-Valuation Propagation on the Parse Tree of $s_1$
> *Animation propagating the atomic assignment $v(P_0) = 0, v(P_1) = 0, v(P_2) = 1$ upward through the 5-level parse tree of $s_1$ via $g_{\neg}(x) = 1 - x$ and $g_{\to}(x, y) = \max(1 - x, y)$ to evaluate $\bar{v}(s_1) = 0$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch01 - Propositional Logic/fig_1_2_parse_tree_eval/fig_1_2_parse_tree_eval.webm`

Pause to appreciate the architecture here: without Unique Readability, Theorem 1.2.1 would fail, and the truth value of a formula could depend on how you happened to read it! Let us now verify that our metalinguistic abbreviations $\lor$, $\land$, and $\leftrightarrow$ reproduce the classical truth tables we expect.

> [!theorem] Proposition 1.2.2 (Derived Semantics of Abbreviations)
> For every truth valuation $v$ and all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. $\bar{v}(\varphi \lor \psi) = \max(\bar{v}(\varphi), \bar{v}(\psi))$ (i.e., $1$ iff $\bar{v}(\varphi) = 1$ or $\bar{v}(\psi) = 1$);
> 2. $\bar{v}(\varphi \land \psi) = \min(\bar{v}(\varphi), \bar{v}(\psi))$ (i.e., $1$ iff $\bar{v}(\varphi) = 1$ and $\bar{v}(\psi) = 1$);
> 3. $\bar{v}(\varphi \leftrightarrow \psi) = 1$ if and only if $\bar{v}(\varphi) = \bar{v}(\psi)$.

**Proof:** Let $x := \bar{v}(\varphi)$ and $y := \bar{v}(\psi)$, where $x, y \in \{0, 1\}$.
1. Expanding $(\varphi \lor \psi) :\equiv (\neg \varphi \to \psi)$, we have
   $$
   \bar{v}(\varphi \lor \psi) = \max(1 - (1 - x), y) = \max(x, y).
   $$
2. Expanding $(\varphi \land \psi) :\equiv \neg(\varphi \to \neg \psi)$, we obtain $\bar{v}(\varphi \to \neg \psi) = 0$ if and only if $x = 1$ and $1 - y = 0$ (i.e., $x = 1$ and $y = 1$). Therefore $\bar{v}(\neg(\varphi \to \neg \psi)) = 1$ if and only if $x = 1$ and $y = 1$, which is $\min(x, y)$.
3. Expanding $(\varphi \leftrightarrow \psi) :\equiv ((\varphi \to \psi) \land (\psi \to \varphi))$ and using part (2), we have $\bar{v}(\varphi \leftrightarrow \psi) = 1$ if and only if both $\bar{v}(\varphi \to \psi) = 1$ and $\bar{v}(\psi \to \varphi) = 1$. The first forbids $(x, y) = (1, 0)$ and the second forbids $(x, y) = (0, 1)$; together they hold if and only if $x = y$. $\blacksquare$

Although a valuation $v: \mathrm{Prop} \to \{0, 1\}$ assigns values to infinitely many variables, any single formula $\varphi$ is a finite string and therefore mentions only finitely many atoms. Intuitively, the truth value of $\varphi$ should never care about variables that do not even appear in $\varphi$. Let us make that intuition ironclad.

> [!theorem] Lemma 1.2.3 (Coincidence Lemma)
> Let $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, and let $v, w \in \mathcal{V}$ be two truth valuations such that $v(P) = w(P)$ for every $P \in \mathrm{Var}(\varphi)$. Then $\bar{v}(\varphi) = \bar{w}(\varphi)$.

**Proof:** We argue by Structural Induction on $\varphi$.
- **Base Case ($\varphi = P_n$):** Since $\mathrm{Var}(P_n) = \{P_n\}$, the hypothesis gives $v(P_n) = w(P_n)$, so $\bar{v}(P_n) = \bar{w}(P_n)$.
- **Negation Step ($\varphi = \neg \psi$):** Because $\mathrm{Var}(\neg \psi) = \mathrm{Var}(\psi)$, $v$ and $w$ agree on $\mathrm{Var}(\psi)$. By the inductive hypothesis, $\bar{v}(\psi) = \bar{w}(\psi)$, whence $\bar{v}(\neg \psi) = 1 - \bar{v}(\psi) = 1 - \bar{w}(\psi) = \bar{w}(\neg \psi)$.
- **Conditional Step ($\varphi = (\psi \to \chi)$):** Since $\mathrm{Var}((\psi \to \chi)) = \mathrm{Var}(\psi) \cup \mathrm{Var}(\chi)$, $v$ and $w$ agree on both $\mathrm{Var}(\psi)$ and $\mathrm{Var}(\chi)$. By the inductive hypothesis, $\bar{v}(\psi) = \bar{w}(\psi)$ and $\bar{v}(\chi) = \bar{w}(\chi)$, which forces $\bar{v}((\psi \to \chi)) = \bar{w}((\psi \to \chi))$. $\blacksquare$

The Coincidence Lemma explains why finite truth tables work: if $\mathrm{Var}(\varphi) \subseteq \{P_1, \dots, P_n\}$, we need only check the $2^n$ possible assignments to those $n$ variables, ignoring the infinitely many remaining variables in $\mathrm{Prop}$.

## Tautologies, Satisfiability, Logical Equivalence, and Semantic Entailment

With $\bar{v}$ rigorously established, we can formalize the central semantic concepts of logic.

> [!abstract] Definition: Semantic Classification and Entailment
> Let $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$, $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$, and $v \in \mathcal{V}$.
> 1. **Satisfaction:** We say $v$ **satisfies** $\varphi$, written $v \models \varphi$, if $\bar{v}(\varphi) = 1$. We say $v$ **satisfies** $\Gamma$ (or is a **model** of $\Gamma$), written $v \models \Gamma$, if $v \models \gamma$ for every $\gamma \in \Gamma$.
> 2. **Tautology, Satisfiability, Contradiction:**
>    - $\varphi$ is a **tautology** (or **valid**), written $\models \varphi$, if $v \models \varphi$ for every $v \in \mathcal{V}$.
>    - $\varphi$ is **satisfiable** if there exists at least one $v \in \mathcal{V}$ such that $v \models \varphi$; otherwise $\varphi$ is **unsatisfiable** (a **contradiction**).
>    - Similarly, a set $\Gamma$ is **satisfiable** if there exists $v \in \mathcal{V}$ with $v \models \Gamma$; otherwise $\Gamma$ is **unsatisfiable**.
> 3. **Logical Equivalence:** $\varphi$ and $\psi$ are **logically equivalent**, written $\varphi \equiv \psi$, if $\bar{v}(\varphi) = \bar{v}(\psi)$ for every $v \in \mathcal{V}$ (equivalently, $\models \varphi \leftrightarrow \psi$).
> 4. **Semantic Entailment (Logical Consequence):** $\Gamma$ **semantically entails** $\varphi$, written $\Gamma \models \varphi$, if for every $v \in \mathcal{V}$, whenever $v \models \Gamma$ we also have $v \models \varphi$. (Note that $\emptyset \models \varphi$ coincides with $\models \varphi$.)

> [!warning] Distinguish $\to$, $\leftrightarrow$, $\models$, and $\equiv$
> Keep object language and metalanguage strictly separated! Both $\varphi \to \psi$ and $\varphi \leftrightarrow \psi$ are **formulas** inside $\mathcal{L}_{\mathrm{prop}}$; they can be evaluated under a valuation $v$, negated, or combined into larger formulas. By contrast, $\Gamma \models \varphi$ and $\varphi \equiv \psi$ are **metalanguage assertions** stating universal truths about *all* valuations. Writing "$(\varphi \equiv \psi) \to \chi$" is a category error, just as writing "$(A = B) + 3$" makes no sense in algebra.

Logical equivalence $\equiv$ is an equivalence relation on $\mathrm{Form}_{\mathrm{prop}}$ (reflexive, symmetric, transitive), and even better, it behaves as a *congruence* with respect to formula construction: swapping any subformula for a logically equivalent one preserves the truth value of the entire formula.

> [!theorem] Proposition 1.2.4 (Substitution of Equivalents)
> Suppose $\alpha \equiv \alpha'$. Let $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, and let $\varphi'$ be any formula obtained from $\varphi$ by replacing one or more occurrences of $\alpha$ as a subformula with $\alpha'$. Then $\varphi \equiv \varphi'$.

**Proof:** We prove this by Structural Induction on $\varphi$ (allowing the replacement of zero, one, or multiple occurrences of $\alpha$, since the case of zero replacements is trivial).
- If $\varphi$ itself is replaced by $\alpha'$ (so $\varphi = \alpha$ and $\varphi' = \alpha'$), then $\varphi \equiv \varphi'$ holds by hypothesis.
- Otherwise, if $\varphi = P_n$, no proper subformula exists, so $\varphi' = \varphi$ and $\varphi \equiv \varphi'$.
- If $\varphi = \neg \psi$ and replacements occur strictly inside $\psi$ to yield $\psi'$, then $\varphi' = \neg \psi'$. By the inductive hypothesis, $\psi \equiv \psi'$, so for every $v \in \mathcal{V}$, $\bar{v}(\varphi) = 1 - \bar{v}(\psi) = 1 - \bar{v}(\psi') = \bar{v}(\varphi')$.
- If $\varphi = (\psi \to \chi)$ and replacements occur strictly inside $\psi$ and $\chi$ to yield $\psi'$ and $\chi'$, then $\varphi' = (\psi' \to \chi')$. By the inductive hypothesis, $\psi \equiv \psi'$ and $\chi \equiv \chi'$, so for every $v \in \mathcal{V}$, $\bar{v}(\varphi) = \max(1 - \bar{v}(\psi), \bar{v}(\chi)) = \max(1 - \bar{v}(\psi'), \bar{v}(\chi')) = \bar{v}(\varphi')$.

In all cases $\varphi \equiv \varphi'$. $\blacksquare$

The next theorem links the metalanguage relation $\models$ directly to the object-language connective $\to$. Watch how effortless its proof is—and keep it in mind for Section 1.3, where proving its *syntactic* twin will be a genuine triumph!

> [!theorem] Theorem 1.2.5 (Semantic Deduction Theorem)
> For every set $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> $$
> \Gamma \cup \{\varphi\} \models \psi \iff \Gamma \models \varphi \to \psi.
> $$
> In particular, $\Gamma \cup \{\varphi\}$ is unsatisfiable if and only if $\Gamma \models \neg \varphi$.

**Proof:**
($\Rightarrow$) Suppose $\Gamma \cup \{\varphi\} \models \psi$, and let $v \in \mathcal{V}$ be any valuation such that $v \models \Gamma$. We must show $\bar{v}(\varphi \to \psi) = 1$. If $\bar{v}(\varphi) = 0$, then $\bar{v}(\varphi \to \psi) = 1$ automatically. If $\bar{v}(\varphi) = 1$, then $v \models \Gamma \cup \{\varphi\}$, so by hypothesis $\bar{v}(\psi) = 1$, which again gives $\bar{v}(\varphi \to \psi) = 1$. Thus $\Gamma \models \varphi \to \psi$.

($\Leftarrow$) Suppose $\Gamma \models \varphi \to \psi$, and let $v \in \mathcal{V}$ satisfy $v \models \Gamma \cup \{\varphi\}$. Then $v \models \Gamma$, so $\bar{v}(\varphi \to \psi) = 1$; since we also have $\bar{v}(\varphi) = 1$, the truth table for $\to$ forces $\bar{v}(\psi) = 1$. Hence $\Gamma \cup \{\varphi\} \models \psi$.

For the second assertion, $\Gamma \cup \{\varphi\}$ is unsatisfiable if and only if no valuation satisfies both $\Gamma$ and $\varphi$, which holds if and only if every valuation $v \models \Gamma$ has $\bar{v}(\varphi) = 0$, i.e., $\bar{v}(\neg \varphi) = 1$, which is precisely $\Gamma \models \neg \varphi$. $\blacksquare$

## Boolean Functions, Disjunctive Normal Form, and Conjunctive Normal Form

Every formula $\varphi$ with $\mathrm{Var}(\varphi) \subseteq \{P_1, \dots, P_n\}$ induces a function $f_{\varphi}: \{0, 1\}^n \to \{0, 1\}$, defined for each tuple $\vec{a} = (a_1, \dots, a_n) \in \{0, 1\}^n$ by
$$
f_{\varphi}(a_1, \dots, a_n) := \bar{v}(\varphi),
$$
where $v$ is *any* valuation satisfying $v(P_i) = a_i$ for $1 \le i \le n$ (this does not depend on the choice of $v$ on the other variables, by the Coincidence Lemma!). Any function $f: \{0, 1\}^n \to \{0, 1\}$ ($n \in \mathbb{N}^+$) is called an **$n$-ary Boolean function**.

A natural question arises immediately: there are $2^{2^n}$ distinct $n$-ary Boolean functions—can *every* single one of them be realized by a formula of $\mathcal{L}_{\mathrm{prop}}$? Even better, can every Boolean function be written in a rigid, standardized algebraic format? The answer is yes, via **Disjunctive Normal Form (DNF)** and **Conjunctive Normal Form (CNF)**.

To speak cleanly about multi-term conjunctions and disjunctions without ambiguity, we fix left-associated $k$-ary abbreviations recursively for $k \in \mathbb{N}^+$:
$$
\bigwedge_{i=1}^1 \alpha_i :\equiv \alpha_1, \qquad \bigwedge_{i=1}^{k+1} \alpha_i :\equiv \left(\bigwedge_{i=1}^k \alpha_i\right) \land \alpha_{k+1},
$$
and analogously for $\bigvee_{i=1}^k \alpha_i$. An immediate induction on $k$ using Proposition 1.2.2 shows that $\bar{v}\left(\bigwedge_{i=1}^k \alpha_i\right) = 1$ iff $\bar{v}(\alpha_i) = 1$ for all $i \in \{1, \dots, k\}$, and $\bar{v}\left(\bigvee_{i=1}^k \alpha_i\right) = 1$ iff $\bar{v}(\alpha_i) = 1$ for at least one $i \in \{1, \dots, k\}$.

> [!abstract] Definition: Literals, DNF, and CNF
> 1. A **literal** is either a propositional variable $P_i$ (a *positive literal*) or its negation $\neg P_i$ (a *negative literal*).
> 2. A **fundamental conjunction** (or **cube**) is a finite conjunction $\bigwedge_{j=1}^r \ell_j$ of literals ($r \ge 1$). A formula is in **Disjunctive Normal Form (DNF)** if it is a finite disjunction $\bigvee_{m=1}^s C_m$ of fundamental conjunctions ($s \ge 1$).
> 3. A **fundamental disjunction** (or **clause**) is a finite disjunction $\bigvee_{j=1}^r \ell_j$ of literals ($r \ge 1$). A formula is in **Conjunctive Normal Form (CNF)** if it is a finite conjunction $\bigwedge_{m=1}^s D_m$ of fundamental disjunctions ($s \ge 1$).

> [!theorem] Theorem 1.2.6 (DNF and CNF Representation Theorem)
> For every $n \in \mathbb{N}^+$ and every Boolean function $f: \{0, 1\}^n \to \{0, 1\}$:
> 1. There exists a DNF formula $\varphi_{\mathrm{DNF}}$ with $\mathrm{Var}(\varphi_{\mathrm{DNF}}) \subseteq \{P_1, \dots, P_n\}$ such that $f_{\varphi_{\mathrm{DNF}}} = f$.
> 2. There exists a CNF formula $\varphi_{\mathrm{CNF}}$ with $\mathrm{Var}(\varphi_{\mathrm{CNF}}) \subseteq \{P_1, \dots, P_n\}$ such that $f_{\varphi_{\mathrm{CNF}}} = f$.

**Proof:**
**(1) Construction of DNF.** Let $S := \{\vec{a} \in \{0, 1\}^n : f(\vec{a}) = 1\}$ be the set of truth-table rows where $f$ outputs $1$.
- **Case 1 ($S = \emptyset$, so $f$ is identically $0$).** Set $\varphi_{\mathrm{DNF}} :\equiv P_1 \land \neg P_1$. This is a single fundamental conjunction (hence a DNF formula), uses only $P_1 \in \{P_1, \dots, P_n\}$, and satisfies $f_{\varphi_{\mathrm{DNF}}}(\vec{b}) = \min(b_1, 1 - b_1) = 0 = f(\vec{b})$ for every $\vec{b} \in \{0, 1\}^n$.
- **Case 2 ($S \neq \emptyset$).** For each $\vec{a} = (a_1, \dots, a_n) \in S$, define the literals
  $$
  \ell_i^{a_i} :\equiv
  \begin{cases}
  P_i & \text{if } a_i = 1, \\
  \neg P_i & \text{if } a_i = 0,
  \end{cases}
  $$
  and form the **minterm** $C_{\vec{a}} :\equiv \bigwedge_{i=1}^n \ell_i^{a_i}$. Notice that for any input $\vec{b} = (b_1, \dots, b_n) \in \{0, 1\}^n$, we have $f_{\ell_i^{a_i}}(\vec{b}) = 1$ if and only if $b_i = a_i$. Consequently, $C_{\vec{a}}$ acts as a sharp indicator function for the single row $\vec{a}$:
  $$
  f_{C_{\vec{a}}}(\vec{b}) = 1 \iff \forall i \in \{1, \dots, n\}\, (b_i = a_i) \iff \vec{b} = \vec{a}.
  $$
  Listing the finite nonempty set $S = \{\vec{a}^{(1)}, \dots, \vec{a}^{(s)}\}$, define the DNF formula
  $$
  \varphi_{\mathrm{DNF}} :\equiv \bigvee_{m=1}^s C_{\vec{a}^{(m)}}.
  $$
  Then for every $\vec{b} \in \{0, 1\}^n$:
  $$
  f_{\varphi_{\mathrm{DNF}}}(\vec{b}) = 1 \iff \exists m \in \{1, \dots, s\}\, (f_{C_{\vec{a}^{(m)}}}(\vec{b}) = 1) \iff \vec{b} \in S \iff f(\vec{b}) = 1.
  $$
  Hence $f_{\varphi_{\mathrm{DNF}}} = f$.

**(2) Construction of CNF.** Dually, let $T := \{\vec{a} \in \{0, 1\}^n : f(\vec{a}) = 0\}$ be the set of rows where $f$ outputs $0$.
- **Case 1 ($T = \emptyset$, so $f$ is identically $1$).** Set $\varphi_{\mathrm{CNF}} :\equiv P_1 \lor \neg P_1$, a single fundamental disjunction representing the constant-$1$ function.
- **Case 2 ($T \neq \emptyset$).** For each $\vec{a} = (a_1, \dots, a_n) \in T$, define the dual literals
  $$
  \tilde{\ell}_i^{a_i} :\equiv
  \begin{cases}
  \neg P_i & \text{if } a_i = 1, \\
  P_i & \text{if } a_i = 0,
  \end{cases}
  $$
  and form the **maxterm** $D_{\vec{a}} :\equiv \bigvee_{i=1}^n \tilde{\ell}_i^{a_i}$. Because $f_{\tilde{\ell}_i^{a_i}}(\vec{b}) = 0$ if and only if $b_i = a_i$, we have
  $$
  f_{D_{\vec{a}}}(\vec{b}) = 0 \iff \forall i \in \{1, \dots, n\}\, (b_i = a_i) \iff \vec{b} = \vec{a}.
  $$
  Listing $T = \{\vec{a}^{(1)}, \dots, \vec{a}^{(t)}\}$, set $\varphi_{\mathrm{CNF}} :\equiv \bigwedge_{m=1}^t D_{\vec{a}^{(m)}}$. Then for every $\vec{b} \in \{0, 1\}^n$:
  $$
  f_{\varphi_{\mathrm{CNF}}}(\vec{b}) = 0 \iff \exists m \in \{1, \dots, t\}\, (f_{D_{\vec{a}^{(m)}}}(\vec{b}) = 0) \iff \vec{b} \in T \iff f(\vec{b}) = 0.
  $$
  Since both functions take values in $\{0, 1\}$, $f_{\varphi_{\mathrm{CNF}}} = f$. $\blacksquare$

> [!theorem] Corollary 1.2.7 (Normal Form Equivalence)
> Every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ is logically equivalent to a DNF formula and to a CNF formula whose propositional variables are contained in $\mathrm{Var}(\varphi)$.

**Proof:** Every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ contains at least one variable (by an immediate structural induction, $\mathrm{Var}(\varphi) \neq \emptyset$). Listing $\mathrm{Var}(\varphi) = \{Q_1, \dots, Q_n\}$ with $n \ge 1$ and applying Theorem 1.2.6 (with variables $Q_1, \dots, Q_n$ in place of $P_1, \dots, P_n$) to $f_{\varphi}$ produces $\varphi_{\mathrm{DNF}}$ and $\varphi_{\mathrm{CNF}}$ satisfying $\varphi \equiv \varphi_{\mathrm{DNF}} \equiv \varphi_{\mathrm{CNF}}$. $\blacksquare$

## Functional Completeness and Algebraic Invariants

We can generalize the syntax of Section 1.1 to any collection $\mathcal{C}$ of truth-functional connectives (each equipped with a fixed arity $k \in \mathbb{N}$ and truth function $g_c: \{0, 1\}^k \to \{0, 1\}$), forming the corresponding set of $\mathcal{C}$-formulas. A set of connectives $\mathcal{C}$ is called **functionally complete** (or **adequate**) if for every $n \in \mathbb{N}^+$ and every Boolean function $f: \{0, 1\}^n \to \{0, 1\}$, there exists a $\mathcal{C}$-formula representing $f$.

Theorem 1.2.6 immediately reveals that $\{\neg, \land, \lor\}$ is functionally complete. How small can we make a functionally complete set of connectives? Remarkably, we can shrink it down to two connectives—our primitive pair $\{\neg, \to\}$—and even down to a *single* binary connective, the **Sheffer stroke** (NAND), denoted $\uparrow$ and defined by
$$
x \uparrow y := 1 - xy =
\begin{cases}
0 & \text{if } x = 1 \text{ and } y = 1, \\
1 & \text{otherwise}.
\end{cases}
$$

> [!theorem] Theorem 1.2.8 (Functionally Complete Sets of Connectives)
> Each of the sets $\{\neg, \land, \lor\}$, $\{\neg, \to\}$, and $\{\uparrow\}$ is functionally complete.

**Proof:**
1. **$\{\neg, \land, \lor\}$:** Every DNF formula built in Theorem 1.2.6 uses only $\neg$, $\land$, and $\lor$, so $\{\neg, \land, \lor\}$ represents every $n$-ary Boolean function.
2. **$\{\neg, \to\}$:** By Proposition 1.2.2, our official definitions give the exact semantic equivalences
   $$
   \varphi \lor \psi \equiv (\neg \varphi) \to \psi \qquad \text{and} \qquad \varphi \land \psi \equiv \neg(\varphi \to \neg \psi).
   $$
   By an immediate structural induction on any $\{\neg, \land, \lor\}$-formula $\alpha$, replacing every $\lor$ and $\land$ recursively by these $\{\neg, \to\}$-expressions produces a $\{\neg, \to\}$-formula $\alpha^*$ with $\alpha^* \equiv \alpha$. Since $\{\neg, \land, \lor\}$ is functionally complete, so is $\{\neg, \to\}$.
3. **$\{\uparrow\}$:** We express both primitive connectives $\neg$ and $\to$ using $\uparrow$ alone. For any $x, y \in \{0, 1\}$:
   $$
   x \uparrow x = 1 - x^2 = 1 - x = \neg x,
   $$
   and
   $$
   x \uparrow (y \uparrow y) = 1 - x(1 - y) =
   \begin{cases}
   0 & \text{if } x = 1 \text{ and } y = 0, \\
   1 & \text{otherwise},
   \end{cases}
   $$
   which agrees identically with $x \to y$! Thus $\neg \varphi \equiv \varphi \uparrow \varphi$ and $\varphi \to \psi \equiv \varphi \uparrow (\psi \uparrow \psi)$. By structural induction on any $\{\neg, \to\}$-formula, we can translate it into an equivalent $\{\uparrow\}$-formula. Therefore $\{\uparrow\}$ is functionally complete. $\blacksquare$

Now ask the converse question: how do we *prove* that a given set of connectives $\mathcal{C}$ is **not** functionally complete? Trying a few formulas and failing proves nothing—perhaps a clever formula of length $10^9$ works! To prove impossibility across infinitely many formulas of arbitrary complexity, we use one of mathematics' most powerful ideas: **invariants** established by structural induction. If every atom has a property $\mathcal{P}$, and every connective in $\mathcal{C}$ *preserves* $\mathcal{P}$, then every $\mathcal{C}$-formula must satisfy $\mathcal{P}$; exhibiting even a single Boolean function lacking $\mathcal{P}$ then proves $\mathcal{C}$ is functionally incomplete!

Let us put this invariant method to work on two illuminating non-complete sets.

> [!theorem] Theorem 1.2.9 (Incompleteness of $\{\land, \lor, \to\}$ via Truth Preservation)
> The set of connectives $\{\land, \lor, \to\}$ is **not** functionally complete.

**Proof:** Call an $n$-ary Boolean function $f: \{0, 1\}^n \to \{0, 1\}$ **truth-preserving** if $f(1, 1, \dots, 1) = 1$. Let $v_1 \in \mathcal{V}$ be the constant-$1$ valuation ($v_1(P_k) = 1$ for all $k \in \mathbb{N}$). We prove by structural induction on $\{\land, \lor, \to\}$-formulas $\varphi$ that $\overline{v_1}(\varphi) = 1$:
- **Base Case ($\varphi = P_k$):** $\overline{v_1}(P_k) = v_1(P_k) = 1$.
- **Inductive Steps:** Assuming $\overline{v_1}(\varphi) = 1$ and $\overline{v_1}(\psi) = 1$, we compute
  $$
  \overline{v_1}(\varphi \land \psi) = \min(1, 1) = 1, \qquad \overline{v_1}(\varphi \lor \psi) = \max(1, 1) = 1, \qquad \overline{v_1}(\varphi \to \psi) = \max(1 - 1, 1) = 1.
  $$
By structural induction, every Boolean function $f_{\varphi}$ representable over $\{\land, \lor, \to\}$ satisfies $f_{\varphi}(1, \dots, 1) = \overline{v_1}(\varphi) = 1$. However, unary negation $g(x) = 1 - x$ satisfies $g(1) = 0 \neq 1$, so $g$ cannot be represented by any $\{\land, \lor, \to\}$-formula. $\blacksquare$

What if we include negation $\neg$ and the biconditional $\leftrightarrow$? Now truth preservation fails (because $\neg$ flips $1$ to $0$), and so does falsehood preservation (since $0 \leftrightarrow 0 = 1$). Yet $\{\neg, \leftrightarrow\}$ is *still* functionally incomplete! The hidden obstruction is linear algebra over the two-element field $\mathbb{F}_2 = \mathbb{Z}/2\mathbb{Z}$.

> [!theorem] Theorem 1.2.10 (Incompleteness of $\{\neg, \leftrightarrow\}$ via Linearity over $\mathbb{F}_2$)
> The set of connectives $\{\neg, \leftrightarrow\}$ is **not** functionally complete.

**Proof:** Identify $\{0, 1\}$ with the finite field $\mathbb{F}_2 = \{0, 1\}$, writing $\oplus$ for addition modulo $2$ and juxtaposition for multiplication modulo $2$. Call a function $f: \mathbb{F}_2^n \to \mathbb{F}_2$ **affine** over $\mathbb{F}_2$ if there exist constants $c_0, c_1, \dots, c_n \in \mathbb{F}_2$ such that for all $(x_1, \dots, x_n) \in \mathbb{F}_2^n$,
$$
f(x_1, \dots, x_n) = c_0 \oplus c_1 x_1 \oplus c_2 x_2 \oplus \cdots \oplus c_n x_n.
$$
Observe how $\neg$ and $\leftrightarrow$ act in $\mathbb{F}_2$ arithmetic: for all $x, y \in \mathbb{F}_2$,
$$
\neg x = 1 \oplus x, \qquad x \leftrightarrow y = 1 \oplus x \oplus y,
$$
as is checked immediately on all four inputs $(x, y) \in \mathbb{F}_2^2$.

Fix $n \in \mathbb{N}^+$. We prove by structural induction that every $\{\neg, \leftrightarrow\}$-formula $\varphi$ with $\mathrm{Var}(\varphi) \subseteq \{P_1, \dots, P_n\}$ represents an affine function $f_{\varphi}: \mathbb{F}_2^n \to \mathbb{F}_2$:
- **Base Case ($\varphi = P_k$, $1 \le k \le n$):** $f_{P_k}(x_1, \dots, x_n) = x_k$, which is affine (take $c_k = 1$ and $c_j = 0$ for all $j \neq k$).
- **Negation Step ($\varphi = \neg \psi$):** If $f_{\psi}(\vec{x}) = c_0 \oplus \bigoplus_{i=1}^n c_i x_i$, then
  $$
  f_{\neg \psi}(\vec{x}) = 1 \oplus f_{\psi}(\vec{x}) = (1 \oplus c_0) \oplus \bigoplus_{i=1}^n c_i x_i,
  $$
  which is affine.
- **Biconditional Step ($\varphi = (\psi \leftrightarrow \chi)$):** If $f_{\psi}(\vec{x}) = c_0 \oplus \bigoplus_{i=1}^n c_i x_i$ and $f_{\chi}(\vec{x}) = d_0 \oplus \bigoplus_{i=1}^n d_i x_i$, then by commutativity and associativity of $\oplus$ in $\mathbb{F}_2$,
  $$
  f_{\psi \leftrightarrow \chi}(\vec{x}) = 1 \oplus f_{\psi}(\vec{x}) \oplus f_{\chi}(\vec{x}) = (1 \oplus c_0 \oplus d_0) \oplus \bigoplus_{i=1}^n (c_i \oplus d_i) x_i,
  $$
  which is again affine.

Thus every Boolean function representable over $\{\neg, \leftrightarrow\}$ is affine over $\mathbb{F}_2$. Now consider binary conjunction $g(x_1, x_2) = x_1 x_2$. Suppose for contradiction that $g$ is affine:
$$
x_1 x_2 = c_0 \oplus c_1 x_1 \oplus c_2 x_2 \quad \text{for all } (x_1, x_2) \in \mathbb{F}_2^2.
$$
Evaluating at $(0, 0)$ gives $c_0 = 0$; evaluating at $(1, 0)$ gives $c_1 = 0$; evaluating at $(0, 1)$ gives $c_2 = 0$. Plugging $(1, 1)$ then yields $1 = 0 \oplus 0 \oplus 0 = 0$, a contradiction! (Equivalently, every affine binary function satisfies $f(0,0) \oplus f(1,0) \oplus f(0,1) \oplus f(1,1) = 0$, whereas for $g(x_1, x_2) = x_1 x_2$ this sum equals $1$.) Hence binary conjunction is not representable over $\{\neg, \leftrightarrow\}$, so $\{\neg, \leftrightarrow\}$ is not functionally complete. $\blacksquare$

> [!note] Emil Post's Classification Theorem
> The invariants in Theorems 1.2.9 and 1.2.10 are not isolated tricks. In 1941, Emil Post proved a sweeping classification theorem: a set of Boolean connectives $\mathcal{C}$ is functionally complete *if and only if* $\mathcal{C}$ is not entirely contained in any of **five** maximal closed classes of Boolean functions—(1) truth-preserving functions, (2) falsehood-preserving functions, (3) affine functions over $\mathbb{F}_2$, (4) monotone functions, and (5) self-dual functions. You will explore the remaining invariants in Problems 1.2.1, 1.2.3, and 1.2.6.

Let us sharpen our semantic skills with two worked examples.

> [!example] Example: DNF, CNF, and Primitive Representation of the 3-Variable Majority Function
> Let $M: \{0, 1\}^3 \to \{0, 1\}$ be the $3$-variable **majority function**, defined by $M(x_1, x_2, x_3) = 1$ if and only if at least two of $x_1, x_2, x_3$ equal $1$.
> 1. Construct the canonical DNF formula $\varphi_{\mathrm{DNF}}$ and canonical CNF formula $\varphi_{\mathrm{CNF}}$ for $M$ in the variables $P_1, P_2, P_3$ using the algorithm of Theorem 1.2.6.
> 2. Simplify $\varphi_{\mathrm{DNF}}$ into a short equivalent DNF with only $3$ cubes of length $2$, and verify the equivalence semantically.
> 3. Express $M$ using only the primitive connectives $\{\neg, \to\}$.

**Solution:**
First, we tabulate $M(x_1, x_2, x_3)$ across all $2^3 = 8$ rows of $\{0, 1\}^3$:

| $x_1$ | $x_2$ | $x_3$ | $M(x_1, x_2, x_3)$ | Corresponding Minterm / Maxterm |
| :---: | :---: | :---: | :---: | :--- |
| $0$ | $0$ | $0$ | $0$ | Maxterm: $P_1 \lor P_2 \lor P_3$ |
| $0$ | $0$ | $1$ | $0$ | Maxterm: $P_1 \lor P_2 \lor \neg P_3$ |
| $0$ | $1$ | $0$ | $0$ | Maxterm: $P_1 \lor \neg P_2 \lor P_3$ |
| $0$ | $1$ | $1$ | $1$ | Minterm: $\neg P_1 \land P_2 \land P_3$ |
| $1$ | $0$ | $0$ | $0$ | Maxterm: $\neg P_1 \lor P_2 \lor P_3$ |
| $1$ | $0$ | $1$ | $1$ | Minterm: $P_1 \land \neg P_2 \land P_3$ |
| $1$ | $1$ | $0$ | $1$ | Minterm: $P_1 \land P_2 \land \neg P_3$ |
| $1$ | $1$ | $1$ | $1$ | Minterm: $P_1 \land P_2 \land P_3$ |

Reading off the four rows with output $1$ gives the canonical DNF:
$$
\varphi_{\mathrm{DNF}} :\equiv (\neg P_1 \land P_2 \land P_3) \lor (P_1 \land \neg P_2 \land P_3) \lor (P_1 \land P_2 \land \neg P_3) \lor (P_1 \land P_2 \land P_3).
$$
Reading off the four rows with output $0$ gives the canonical CNF:
$$
\varphi_{\mathrm{CNF}} :\equiv (P_1 \lor P_2 \lor P_3) \land (P_1 \lor P_2 \lor \neg P_3) \land (P_1 \lor \neg P_2 \lor P_3) \land (\neg P_1 \lor P_2 \lor P_3).
$$

Next, observe that "at least two of $x_1, x_2, x_3$ equal $1$" says precisely that at least one of the three pairs $\{x_1, x_2\}$, $\{x_1, x_3\}$, $\{x_2, x_3\}$ consists of two $1$s. Algebraically, by idempotence we may duplicate $(P_1 \land P_2 \land P_3)$ three times in $\varphi_{\mathrm{DNF}}$ and pair one copy with each of the other three minterms, applying distributivity $(\alpha \land \neg P_i) \lor (\alpha \land P_i) \equiv \alpha$:
$$
\begin{aligned}
\varphi_{\mathrm{DNF}} &\equiv \big((\neg P_1 \lor P_1) \land P_2 \land P_3\big) \lor \big(P_1 \land (\neg P_2 \lor P_2) \land P_3\big) \lor \big(P_1 \land P_2 \land (\neg P_3 \lor P_3)\big) \\
&\equiv (P_2 \land P_3) \lor (P_1 \land P_3) \lor (P_1 \land P_2).
\end{aligned}
$$
We double-check semantically: if at least two of $x_1, x_2, x_3$ are $1$, the corresponding conjunction evaluates to $1$; if at most one is $1$, every pair contains a $0$, so all three conjunctions evaluate to $0$.

Finally, to translate $\psi := (P_1 \land P_2) \lor (P_1 \land P_3) \lor (P_2 \land P_3)$ into $\{\neg, \to\}$, we can be even thriftier than brute-force expansion: notice that $\psi \equiv (P_1 \land (P_2 \lor P_3)) \lor (P_2 \land P_3)$, and expanding $A \lor B \equiv (\neg A) \to B$ and $A \land B \equiv \neg(A \to \neg B)$ yields
$$
\begin{aligned}
P_2 \lor P_3 &\equiv (\neg P_2 \to P_3), \\
P_1 \land (P_2 \lor P_3) &\equiv \neg(P_1 \to \neg(\neg P_2 \to P_3)), \\
P_2 \land P_3 &\equiv \neg(P_2 \to \neg P_3),
\end{aligned}
$$
and combining the last two via $A \lor B \equiv (\neg A) \to B$ (canceling the double negation $\neg\neg(P_1 \to \neg(\neg P_2 \to P_3))$ via Proposition 1.2.4!) yields the compact primitive formula
$$
\psi^* :\equiv ((P_1 \to \neg(\neg P_2 \to P_3)) \to \neg(P_2 \to \neg P_3)).
$$
Let us check $\psi^*$ directly: if $x_1 = 0$, the antecedent $(0 \to \dots)$ is $1$, so $\psi^*$ evaluates to $\neg(x_2 \to \neg x_3) = x_2 \land x_3$, matching $M(0, x_2, x_3)$. If $x_1 = 1$, the antecedent simplifies to $\neg(\neg x_2 \to x_3) = \neg(x_2 \lor x_3)$, which is $0$ whenever $x_2 \lor x_3 = 1$ (making $\psi^*$ evaluate to $1$) and $1$ when $x_2 = x_3 = 0$ (making $\psi^*$ evaluate to $\neg(0 \to 1) = 0$), matching $M(1, x_2, x_3)$! $\blacksquare$

> [!figure] Figure Placeholder: Figure 1.3 - The 3-Cube of the Majority Function $M(x_1, x_2, x_3)$
> *Oblique projection of $\{0,1\}^3$ separating the four $M=1$ vertices (with three highlighted prime-implicant edges meeting at $(1,1,1)$ giving the simplified DNF) from the four $M=0$ vertices (giving the four CNF maxterms).*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch01 - Propositional Logic/fig_1_3_majority_hypercube_dnf_cnf/fig_1_3_majority_hypercube_dnf_cnf.webp`

> [!example] Example: Semantic Deduction, Peirce's Law, and Non-Associativity of $\to$
> 1. Prove that $\models ((P_0 \to P_1) \to P_0) \to P_0$ (**Peirce's Law**) using the Semantic Deduction Theorem and a brief case analysis, without constructing a full truth table.
> 2. Prove that $((P_0 \to P_1) \to P_2) \not\equiv (P_0 \to (P_1 \to P_2))$ (implication is not associative), and characterize *all* valuations on which these two formulas disagree.

**Solution:**
For (1), by the Semantic Deduction Theorem (Theorem 1.2.5), $\models ((P_0 \to P_1) \to P_0) \to P_0$ is equivalent to
$$
\{(P_0 \to P_1) \to P_0\} \models P_0.
$$
Let $v \in \mathcal{V}$ be any valuation satisfying $\bar{v}((P_0 \to P_1) \to P_0) = 1$. Suppose for contradiction that $v(P_0) = 0$. Then $\bar{v}(P_0 \to P_1) = \max(1 - 0, v(P_1)) = 1$ (regardless of $v(P_1)$!). Consequently,
$$
\bar{v}((P_0 \to P_1) \to P_0) = \max(1 - 1, 0) = 0,
$$
contradicting our assumption on $v$. Hence $v(P_0) = 1$, which establishes $\{(P_0 \to P_1) \to P_0\} \models P_0$ and therefore Peirce's Law. (Notice how subtle Peirce's Law is: it mentions only $\to$, never $\neg$, yet its proof above relied on classical bivalence—indeed, as you will discover in Problem 1.3.3, Peirce's Law is famously *unprovable* in intuitionistic logic!)

For (2), set $\alpha := ((P_0 \to P_1) \to P_2)$ and $\beta := (P_0 \to (P_1 \to P_2))$. Let us find all valuations $v$ with $\bar{v}(\alpha) \neq \bar{v}(\beta)$ by splitting on $v(P_2)$:
- If $v(P_2) = 1$, then $\bar{v}(\alpha) = 1$ (since its consequent is $P_2$), and $\bar{v}(P_1 \to P_2) = 1$ so $\bar{v}(\beta) = 1$. Thus $\alpha$ and $\beta$ always agree when $v(P_2) = 1$.
- If $v(P_2) = 0$, then $\bar{v}(\alpha) = \bar{v}((P_0 \to P_1) \to P_2) = 1 - \bar{v}(P_0 \to P_1)$, which equals $1$ if and only if $v(P_0) = 1$ and $v(P_1) = 0$. On the other hand, $\bar{v}(\beta) = \bar{v}(P_0 \to (P_1 \to P_2)) = 0$ if and only if $v(P_0) = 1$ and $\bar{v}(P_1 \to P_2) = 0$, which holds if and only if $v(P_0) = 1$ and $v(P_1) = 1$.

Comparing these two outcomes when $v(P_2) = 0$:
- At $(v(P_0), v(P_1), v(P_2)) = (0, 0, 0)$: $\bar{v}(\alpha) = 0$ while $\bar{v}(\beta) = 1$.
- At $(0, 1, 0)$: $\bar{v}(\alpha) = 0$ while $\bar{v}(\beta) = 1$.
- At $(1, 0, 0)$: $\bar{v}(\alpha) = 1$ and $\bar{v}(\beta) = 1$ (agree).
- At $(1, 1, 0)$: $\bar{v}(\alpha) = 0$ and $\bar{v}(\beta) = 0$ (agree).

Therefore $\alpha \not\equiv \beta$, and the exact set of valuations on which they disagree is $\{v \in \mathcal{V} : v(P_0) = 0 \text{ and } v(P_2) = 0\}$. $\blacksquare$

## 1.2 Exercises

### Problem 1.2.1: Monotonicity and the Exact Expressive Power of $\{\land, \lor\}$

> [!abstract] Problem Statement
> Equip $\{0, 1\}^n$ with the componentwise partial order $\vec{a} \le \vec{b} :\iff a_i \le b_i \text{ for all } i \in \{1, \dots, n\}$. A Boolean function $f: \{0, 1\}^n \to \{0, 1\}$ is **monotone** if $\vec{a} \le \vec{b} \implies f(\vec{a}) \le f(\vec{b})$ for all $\vec{a}, \vec{b} \in \{0, 1\}^n$.
> 1. Prove by structural induction that every $\{\land, \lor\}$-formula in $P_1, \dots, P_n$ represents a Boolean function $f$ that is monotone, truth-preserving ($f(1, \dots, 1) = 1$), and falsehood-preserving ($f(0, \dots, 0) = 0$).
> 2. Prove the converse: every $n$-ary Boolean function that is monotone, truth-preserving, and falsehood-preserving is representable by a $\{\land, \lor\}$-formula.

### Problem 1.2.2: Exact Characterization of $\{\neg, \leftrightarrow\}$-Definable Functions

> [!abstract] Problem Statement
> Theorem 1.2.10 showed that every Boolean function representable over $\{\neg, \leftrightarrow\}$ is affine over $\mathbb{F}_2$.
> 1. Prove the converse: for every $n \in \mathbb{N}^+$ and every affine function $f: \mathbb{F}_2^n \to \mathbb{F}_2$, there exists a $\{\neg, \leftrightarrow\}$-formula in $P_1, \dots, P_n$ representing $f$.
> 2. Count the exact number of $n$-ary Boolean functions representable over $\{\neg, \leftrightarrow\}$, and compare this count to the total number of $n$-ary Boolean functions.

### Problem 1.2.3: Classification of All Sole Sufficient Binary Connectives

> [!abstract] Problem Statement
> There are $2^{2^2} = 16$ binary Boolean connectives $\circ: \{0, 1\}^2 \to \{0, 1\}$. Call $\circ$ **sole sufficient** if the singleton set $\{\circ\}$ is functionally complete.
> 1. Prove that the **Peirce arrow** (NOR), defined by $x \downarrow y = 1$ iff $x = 0$ and $y = 0$, is sole sufficient.
> 2. Prove that among all $16$ binary connectives, **only** NAND ($\uparrow$) and NOR ($\downarrow$) are sole sufficient.

### Problem 1.2.4: Propositional Craig Interpolation Theorem

> [!abstract] Problem Statement
> Let $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$ satisfy $\models \varphi \to \psi$.
> 1. Suppose $\mathrm{Var}(\varphi) \cap \mathrm{Var}(\psi) = \emptyset$. Prove that either $\varphi$ is unsatisfiable or $\psi$ is a tautology.
> 2. Suppose $\mathrm{Var}(\varphi) \cap \mathrm{Var}(\psi) \neq \emptyset$. Prove that there exists an **interpolant** $\theta \in \mathrm{Form}_{\mathrm{prop}}$ such that:
>    - $\mathrm{Var}(\theta) \subseteq \mathrm{Var}(\varphi) \cap \mathrm{Var}(\psi)$,
>    - $\models \varphi \to \theta$, and
>    - $\models \theta \to \psi$.

### Problem 1.2.5: Expressive Power of Implication Alone ($\{\to\}$)

> [!abstract] Problem Statement
> Consider the fragment of propositional logic whose sole connective is $\to$ (no negation, no constants).
> 1. Show that binary disjunction $\lor$ is representable over $\{\to\}$.
> 2. Prove by structural induction that for every $\{\to\}$-formula $\varphi$, there exists a propositional variable $P \in \mathrm{Var}(\varphi)$ such that $\models P \to \varphi$.
> 3. Deduce that binary conjunction $\land$ is **not** representable over $\{\to\}$.
> 4. Show that adjoining the $0$-ary falsum constant $\bot$ (always evaluating to $0$) yields a functionally complete set $\{\to, \bot\}$.

### Problem 1.2.6: Self-Dual Boolean Functions

> [!abstract] Problem Statement
> An $n$-ary Boolean function $f: \{0, 1\}^n \to \{0, 1\}$ is called **self-dual** if for every $(x_1, \dots, x_n) \in \{0, 1\}^n$,
> $$
> f(1 - x_1, 1 - x_2, \dots, 1 - x_n) = 1 - f(x_1, x_2, \dots, x_n).
> $$
> Let $M: \{0, 1\}^3 \to \{0, 1\}$ be the $3$-variable majority connective from the worked example above.
> 1. Verify that both $\neg$ and $M$ are self-dual, and prove by structural induction that every $\{\neg, M\}$-formula represents a self-dual Boolean function. Conclude that $\{\neg, M\}$ is not functionally complete.
> 2. Prove that adjoining the $0$-ary constant $0$ makes $\{\neg, M, 0\}$ functionally complete.

---

# 1.3 Hilbert Deduction Systems and the Deduction Theorem

In Section 1.2, we characterized logical consequence $\Gamma \models \varphi$ *semantically*, by quantifying over all truth valuations $v: \mathrm{Prop} \to \{0, 1\}$. That semantic definition is conceptually transparent, yet it hides a deep practical and philosophical drawback: how could a mathematician—or a computer—verify $\Gamma \models \varphi$ when $\Gamma$ is an *infinite* set of axioms? Even for a finite $\Gamma$ involving hundreds of variables, checking $2^n$ rows of a truth table is a blind semantic brute-force search rather than a *proof*.

In this section, we turn completely away from truth values and define a purely **syntactic** notion of proof: a mechanical game of symbol manipulation governed by a tiny collection of axiom schemes and a single rule of inference. For the duration of this section, forget that $\neg$ means "not" and $\to$ means "implies." Our goal is to build an austere formal deductive engine—a **Hilbert-style system**—and develop enough syntactic firepower inside it that we can mirror every standard mode of mathematical reasoning.

## The Hilbert System $\mathcal{H}_0$ and Formal Derivations

Why choose a Hilbert system with only three axiom schemes and a single inference rule instead of a richer natural deduction calculus? Because minimizing the number of axioms and rules makes *metatheorems*—theorems proved *about* the proof system itself, such as the Deduction Theorem, Soundness, and later Gödel's Incompleteness Theorems—dramatically shorter and cleaner to verify. We pay a small upfront price in raw derivation length, and then recover effortless proving power via the Deduction Theorem.

> [!abstract] Definition: The Propositional Hilbert System $\mathcal{H}_0$
> The formal proof system $\mathcal{H}_0$ over $\mathcal{L}_{\mathrm{prop}}$ consists of three **axiom schemes** and one **inference rule**:
>
> **Axiom Schemes** (every formula of the following shapes, for all $\varphi, \psi, \chi \in \mathrm{Form}_{\mathrm{prop}}$, is a **logical axiom** of $\mathcal{H}_0$):
> - **(L1)** $\varphi \to (\psi \to \varphi)$
> - **(L2)** $(\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$
> - **(L3)** $(\neg \varphi \to \neg \psi) \to (\psi \to \varphi)$
>
> **Rule of Inference:**
> - **Modus Ponens (MP):** From $\varphi$ and $\varphi \to \psi$, infer $\psi$.

Notice that (L1), (L2), and (L3) are **schemes** (templates), not three single formulas: each stands for infinitely many logical axioms obtained by plugging arbitrary formulas of $\mathrm{Form}_{\mathrm{prop}}$ into the metavariables $\varphi, \psi, \chi$. Intuitively (speaking momentarily from outside the system), (L1) allows weakening by adding irrelevant hypotheses, (L2) distributes an implication across another implication, and (L3) expresses classical contraposition.

> [!abstract] Definition: Formal Derivation and Syntactic Derivability
> Let $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ be any set of formulas (called **hypotheses** or **premises**), and let $\varphi \in \mathrm{Form}_{\mathrm{prop}}$. A **formal derivation** (or **proof**) of $\varphi$ from $\Gamma$ in $\mathcal{H}_0$ is a finite nonempty sequence of formulas $(\theta_1, \theta_2, \dots, \theta_m)$ such that $\theta_m = \varphi$ and, for every $i \in \{1, \dots, m\}$, at least one of the following holds:
> 1. $\theta_i$ is a logical axiom (an instance of (L1), (L2), or (L3));
> 2. $\theta_i \in \Gamma$;
> 3. there exist indices $j, k < i$ such that $\theta_k$ is $(\theta_j \to \theta_i)$ (so $\theta_i$ follows from $\theta_j$ and $\theta_k$ by **MP**).
>
> We write $\Gamma \vdash \varphi$ (read "$\Gamma$ **proves** $\varphi$" or "$\varphi$ is **derivable** from $\Gamma$") if there exists a formal derivation of $\varphi$ from $\Gamma$. If $\Gamma = \emptyset$, we write simply $\vdash \varphi$ and call $\varphi$ a **theorem** of $\mathcal{H}_0$.

Four elementary structural properties follow almost immediately from the finiteness of derivations. Even though they look obvious, every single one will play a pivotal role in our later proofs—especially **Finiteness**, which will become the hidden engine of the Compactness Theorem in Section 1.4!

> [!theorem] Proposition 1.3.1 (Structural Properties of $\vdash$)
> For all sets of formulas $\Gamma, \Delta \subseteq \mathrm{Form}_{\mathrm{prop}}$ and all $\varphi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. (**Reflexivity**) If $\varphi \in \Gamma$, then $\Gamma \vdash \varphi$.
> 2. (**Monotonicity**) If $\Gamma \vdash \varphi$ and $\Gamma \subseteq \Delta$, then $\Delta \vdash \varphi$.
> 3. (**Finiteness**) $\Gamma \vdash \varphi$ if and only if there exists a *finite* subset $\Gamma_0 \subseteq \Gamma$ such that $\Gamma_0 \vdash \varphi$.
> 4. (**Transitivity / Cut**) If $\Gamma \vdash \delta$ for every $\delta \in \Delta$, and $\Delta \vdash \varphi$, then $\Gamma \vdash \varphi$.

**Proof:**
1. The one-term sequence $(\varphi)$ is a valid derivation of $\varphi$ from $\Gamma$ because $\varphi \in \Gamma$.
2. Any derivation $(\theta_1, \dots, \theta_m)$ of $\varphi$ from $\Gamma$ is immediately a valid derivation from $\Delta$, since every line justified by $\theta_i \in \Gamma$ is also justified by $\theta_i \in \Delta$.
3. The ($\Leftarrow$) direction follows from Monotonicity. For ($\Rightarrow$), suppose $(\theta_1, \dots, \theta_m)$ is a derivation of $\varphi$ from $\Gamma$. Set $\Gamma_0 := \{\theta_1, \dots, \theta_m\} \cap \Gamma$. Then $\Gamma_0$ is a finite subset of $\Gamma$ (with $|\Gamma_0| \le m$), and every premise used in the sequence belongs to $\Gamma_0$, so $(\theta_1, \dots, \theta_m)$ is already a derivation of $\varphi$ from $\Gamma_0$.
4. Suppose $\Delta \vdash \varphi$ via a derivation $(\theta_1, \dots, \theta_m)$. Let $\delta_1, \dots, \delta_r$ be all elements of $\Delta$ appearing in this sequence. For each $s \in \{1, \dots, r\}$, our hypothesis gives a finite derivation $\Pi_s$ of $\delta_s$ from $\Gamma$. If $\varphi = \delta_s$ for some $s$, then $\Pi_s$ already witnesses $\Gamma \vdash \varphi$. Otherwise, form the sequence obtained by concatenating $(\Pi_1, \Pi_2, \dots, \Pi_r)$ followed by the subsequence of $(\theta_1, \dots, \theta_m)$ obtained by omitting any line $\theta_i$ that belongs to $\Delta \setminus \Gamma$ and is neither a logical axiom nor obtained by MP from earlier lines. Because every omitted premise $\delta_s$ already appears as the final line of $\Pi_s$ earlier in the combined sequence, every subsequent MP step citing $\theta_i = \delta_s$ remains valid by citing that earlier line instead. The resulting finite sequence ends in $\theta_m = \varphi$ and is a strict derivation of $\varphi$ from $\Gamma$. $\blacksquare$

## A First Raw Hilbert Proof: The Identity Law

Before building high-level proof tools, we must prove one foundational theorem completely from scratch—using *only* (L1), (L2), and (MP)—because the proof of the Deduction Theorem itself depends on it. Remarkably, proving something as humble as $\varphi \to \varphi$ from raw Hilbert axioms takes five clever lines!

> [!theorem] Lemma 1.3.2 (Identity Law)
> For every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, $\vdash \varphi \to \varphi$.

**Proof:** Consider the following five-line sequence of formulas:
1. $(\varphi \to ((\varphi \to \varphi) \to \varphi)) \to ((\varphi \to (\varphi \to \varphi)) \to (\varphi \to \varphi))$ — *[Instance of (L2) with $\psi := (\varphi \to \varphi)$ and $\chi := \varphi$]*
2. $\varphi \to ((\varphi \to \varphi) \to \varphi)$ — *[Instance of (L1) with $\psi := (\varphi \to \varphi)$]*
3. $(\varphi \to (\varphi \to \varphi)) \to (\varphi \to \varphi)$ — *[MP from (2) and (1)]*
4. $\varphi \to (\varphi \to \varphi)$ — *[Instance of (L1) with $\psi := \varphi$]*
5. $\varphi \to \varphi$ — *[MP from (4) and (3)]*

Every line is an instance of (L1) or (L2) or follows from two earlier lines by MP, and line (5) is $\varphi \to \varphi$. Thus $\vdash \varphi \to \varphi$. $\blacksquare$

Notice that this proof never touched (L3), and notice how tricky it was to guess the right substitution $\psi := (\varphi \to \varphi)$ inside (L2)! Nobody wants to construct large formal proofs by hand in that style. Fortunately, we are about to prove the **Deduction Theorem**, which transforms $\mathcal{H}_0$ from a painful puzzle into a smooth, natural proving machine.

## The Deduction Theorem

In everyday mathematics, if you want to prove a conditional statement *"If $\varphi$, then $\psi$"* from a set of background assumptions $\Gamma$, you temporarily add $\varphi$ to your assumptions and derive $\psi$. Can we do the exact same thing inside $\mathcal{H}_0$? That is the content of Herbrand's and Tarski's **Deduction Theorem**.

> [!theorem] Theorem 1.3.3 (Deduction Theorem for $\mathcal{H}_0$)
> For every set of formulas $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> $$
> \Gamma \cup \{\varphi\} \vdash \psi \iff \Gamma \vdash \varphi \to \psi.
> $$

**Proof:**
($\Leftarrow$) Suppose $\Gamma \vdash \varphi \to \psi$, witnessed by a derivation $(\theta_1, \dots, \theta_m)$ with $\theta_m = (\varphi \to \psi)$. By Monotonicity, this sequence is also valid from $\Gamma \cup \{\varphi\}$. Appending $\theta_{m+1} := \varphi$ (an element of $\Gamma \cup \{\varphi\}$) and $\theta_{m+2} := \psi$ (by MP from $\theta_{m+1}$ and $\theta_m$) produces a valid derivation of $\psi$ from $\Gamma \cup \{\varphi\}$.

($\Rightarrow$) Suppose $\Gamma \cup \{\varphi\} \vdash \psi$, and let $(\theta_1, \theta_2, \dots, \theta_m)$ be a derivation of $\psi = \theta_m$ from $\Gamma \cup \{\varphi\}$. We prove by strong induction on $i \in \{1, \dots, m\}$ that
$$
\Gamma \vdash \varphi \to \theta_i.
$$
Fix $i \in \{1, \dots, m\}$, and assume inductively that $\Gamma \vdash \varphi \to \theta_r$ for all $1 \le r < i$. There are three exhaustive possibilities for how $\theta_i$ was justified in the original derivation:

- **Case 1: $\theta_i$ is a logical axiom or $\theta_i \in \Gamma$.**
  Then $\Gamma \vdash \theta_i$ (via the one-line derivation $(\theta_i)$). Moreover, $\theta_i \to (\varphi \to \theta_i)$ is an instance of (L1), so $\Gamma \vdash \theta_i \to (\varphi \to \theta_i)$. Applying MP gives $\Gamma \vdash \varphi \to \theta_i$.

- **Case 2: $\theta_i$ is the distinguished hypothesis $\varphi$.**
  Here $\varphi \to \theta_i$ is literally $\varphi \to \varphi$. By Lemma 1.3.2, $\vdash \varphi \to \varphi$, so by Monotonicity $\Gamma \vdash \varphi \to \theta_i$.

- **Case 3: $\theta_i$ follows by MP from $\theta_j$ and $\theta_k = (\theta_j \to \theta_i)$ with $j, k < i$.**
  By the strong inductive hypothesis, we already have derivations witnessing
  $$
  \Gamma \vdash \varphi \to \theta_j \qquad \text{and} \qquad \Gamma \vdash \varphi \to (\theta_j \to \theta_i).
  $$
  Consider the instance of axiom scheme (L2):
  $$
  (\varphi \to (\theta_j \to \theta_i)) \to ((\varphi \to \theta_j) \to (\varphi \to \theta_i)).
  $$
  Applying MP to $\varphi \to (\theta_j \to \theta_i)$ and this instance of (L2) yields $\Gamma \vdash (\varphi \to \theta_j) \to (\varphi \to \theta_i)$. Applying MP a second time with $\varphi \to \theta_j$ yields $\Gamma \vdash \varphi \to \theta_i$.

By strong induction, $\Gamma \vdash \varphi \to \theta_i$ holds for every $i \in \{1, \dots, m\}$. Taking $i = m$ gives $\Gamma \vdash \varphi \to \theta_m$, i.e., $\Gamma \vdash \varphi \to \psi$. $\blacksquare$

Step back and marvel at the design of $\mathcal{H}_0$: this proof reveals *why* (L1) and (L2) were chosen in the first place! Case 1 uses (L1) to prefix $\varphi \to$ onto axioms and background premises, Case 2 uses Lemma 1.3.2 (which itself needed only (L1) and (L2)), and Case 3 uses (L2) to push $\varphi \to$ through every Modus Ponens step. The proof is completely constructive: it is literally an algorithm that compiles any derivation using the temporary assumption $\varphi$ into a genuine raw Hilbert proof from $\Gamma$ alone. (In Problem 1.3.6, you will prove that (L1) and (L2) are not merely sufficient, but *necessary* for any Modus-Ponens Hilbert system to satisfy the Deduction Theorem!)

## Core Derived Proof Tools in $\mathcal{H}_0$

Armed with the Deduction Theorem, we can rapidly unlock the entire classical toolkit of propositional reasoning inside $\mathcal{H}_0$. Let us build these tools in a carefully ordered sequence so that each theorem rests strictly on those already proved.

> [!theorem] Proposition 1.3.4 (Hypothetical Syllogism and Ex Falso Quodlibet)
> For all formulas $\varphi, \psi, \chi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. (**Hypothetical Syllogism**) $\{\varphi \to \psi,\, \psi \to \chi\} \vdash \varphi \to \chi$, and hence $\vdash (\varphi \to \psi) \to ((\psi \to \chi) \to (\varphi \to \chi))$.
> 2. (**Ex Falso Quodlibet / Principle of Explosion**) $\{\varphi, \neg \varphi\} \vdash \psi$, and hence $\vdash \neg \varphi \to (\varphi \to \psi)$.

**Proof:**
1. Under the hypotheses $\Gamma = \{\varphi \to \psi, \psi \to \chi, \varphi\}$, one MP step from $\varphi$ and $\varphi \to \psi$ yields $\psi$, and a second MP step from $\psi$ and $\psi \to \chi$ yields $\chi$. Thus $\{\varphi \to \psi, \psi \to \chi, \varphi\} \vdash \chi$. Applying the Deduction Theorem once discharges $\varphi$ to give $\{\varphi \to \psi, \psi \to \chi\} \vdash \varphi \to \chi$; applying it twice more discharges $\psi \to \chi$ and $\varphi \to \psi$ to yield the theorem form.
2. Work under the hypotheses $\{\neg \varphi, \varphi\}$.
   - From $\neg \varphi$ and the instance $\neg \varphi \to (\neg \psi \to \neg \varphi)$ of (L1), MP gives $\neg \psi \to \neg \varphi$.
   - By axiom scheme (L3), we have $(\neg \psi \to \neg \varphi) \to (\varphi \to \psi)$.
   - Applying MP gives $\varphi \to \psi$.
   - Applying MP with the hypothesis $\varphi$ yields $\psi$.

   Thus $\{\neg \varphi, \varphi\} \vdash \psi$. Two applications of the Deduction Theorem produce $\vdash \neg \varphi \to (\varphi \to \psi)$. $\blacksquare$

Now we derive Double Negation and Reverse Contraposition—notice how cleanly (L3) finally enters the stage!

> [!theorem] Proposition 1.3.5 (Double Negation and Contraposition)
> For all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. (**Double Negation Elimination, DNE**) $\vdash \neg\neg \varphi \to \varphi$.
> 2. (**Double Negation Introduction, DNI**) $\vdash \varphi \to \neg\neg \varphi$.
> 3. (**Contraposition**) $\vdash (\varphi \to \psi) \to (\neg \psi \to \neg \varphi)$.

**Proof:**
1. Assume the hypothesis $\neg\neg \varphi$. By Ex Falso Quodlibet (Proposition 1.3.4(2)) applied to $\neg \varphi$ and $\neg\neg\neg \varphi$, we have
   $$
   \vdash \neg\neg \varphi \to (\neg \varphi \to \neg\neg\neg \varphi).
   $$
   Applying MP with our hypothesis $\neg\neg \varphi$ gives $\{\neg\neg \varphi\} \vdash \neg \varphi \to \neg(\neg\neg \varphi)$. Now invoke axiom scheme (L3) with first formula $\varphi$ and second formula $\neg\neg \varphi$:
   $$
   (\neg \varphi \to \neg(\neg\neg \varphi)) \to (\neg\neg \varphi \to \varphi).
   $$
   MP yields $\{\neg\neg \varphi\} \vdash \neg\neg \varphi \to \varphi$, and a final MP with the hypothesis $\neg\neg \varphi$ yields $\{\neg\neg \varphi\} \vdash \varphi$. By the Deduction Theorem, $\vdash \neg\neg \varphi \to \varphi$.
2. Apply part (1) to the formula $\neg \varphi$: we obtain $\vdash \neg\neg(\neg \varphi) \to \neg \varphi$, which is identical to $\vdash \neg(\neg\neg \varphi) \to \neg \varphi$. By axiom scheme (L3) with first formula $\neg\neg \varphi$ and second formula $\varphi$:
   $$
   (\neg(\neg\neg \varphi) \to \neg \varphi) \to (\varphi \to \neg\neg \varphi).
   $$
   One application of MP gives $\vdash \varphi \to \neg\neg \varphi$.
3. Assume the hypothesis $\varphi \to \psi$. From part (1) we have $\vdash \neg\neg \varphi \to \varphi$, from our hypothesis we have $\varphi \to \psi$, and from part (2) we have $\vdash \psi \to \neg\neg \psi$. Applying Hypothetical Syllogism (Proposition 1.3.4(1)) twice chains these implications into
   $$
   \{\varphi \to \psi\} \vdash \neg\neg \varphi \to \neg\neg \psi.
   $$
   Now invoke axiom scheme (L3) with first formula $\neg \varphi$ and second formula $\neg \psi$:
   $$
   (\neg(\neg \varphi) \to \neg(\neg \psi)) \to (\neg \psi \to \neg \varphi).
   $$
   MP gives $\{\varphi \to \psi\} \vdash \neg \psi \to \neg \varphi$, and the Deduction Theorem concludes $\vdash (\varphi \to \psi) \to (\neg \psi \to \neg \varphi)$. $\blacksquare$

With Ex Falso Quodlibet and Double Negation in hand, we can justify one of the workhorses of classical mathematics: **Proof by Contradiction** (*Reductio ad Absurdum*).

> [!theorem] Theorem 1.3.6 (Proof by Contradiction / Reductio ad Absurdum)
> Let $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$.
> 1. If $\Gamma \cup \{\varphi\} \vdash \psi$ and $\Gamma \cup \{\varphi\} \vdash \neg \psi$, then $\Gamma \vdash \neg \varphi$.
> 2. If $\Gamma \cup \{\neg \varphi\} \vdash \psi$ and $\Gamma \cup \{\neg \varphi\} \vdash \neg \psi$, then $\Gamma \vdash \varphi$.
> 3. (**Clavius's Law / Consequentia Mirabilis**) $\vdash (\neg \varphi \to \varphi) \to \varphi$ and $\vdash (\varphi \to \neg \varphi) \to \neg \varphi$.

**Proof:**
1. Suppose $\Gamma \cup \{\varphi\} \vdash \psi$ and $\Gamma \cup \{\varphi\} \vdash \neg \psi$. Fix the theorem $\theta := (\varphi \to \varphi)$ (which is provable by Lemma 1.3.2). By Ex Falso Quodlibet ($\{\psi, \neg \psi\} \vdash \neg \theta$) and Transitivity (Proposition 1.3.1(4)), we obtain $\Gamma \cup \{\varphi\} \vdash \neg \theta$. By the Deduction Theorem, $\Gamma \vdash \varphi \to \neg \theta$. Chaining DNE ($\vdash \neg\neg \varphi \to \varphi$) with $\varphi \to \neg \theta$ via Hypothetical Syllogism gives
   $$
   \Gamma \vdash \neg(\neg \varphi) \to \neg \theta.
   $$
   By axiom scheme (L3) applied to $\neg \varphi$ and $\theta$,
   $$
   (\neg(\neg \varphi) \to \neg \theta) \to (\theta \to \neg \varphi),
   $$
   so MP yields $\Gamma \vdash \theta \to \neg \varphi$. Since $\vdash \theta$ by Lemma 1.3.2, a final MP step delivers $\Gamma \vdash \neg \varphi$.
2. Suppose $\Gamma \cup \{\neg \varphi\} \vdash \psi$ and $\Gamma \cup \{\neg \varphi\} \vdash \neg \psi$. Applying part (1) with $\neg \varphi$ in place of $\varphi$ yields $\Gamma \vdash \neg\neg \varphi$. Combining this with DNE ($\vdash \neg\neg \varphi \to \varphi$) via MP yields $\Gamma \vdash \varphi$.
3. For $\vdash (\neg \varphi \to \varphi) \to \varphi$: under $\{\neg \varphi \to \varphi, \neg \varphi\}$, MP gives $\varphi$, while $\neg \varphi$ is a hypothesis; by part (2), $\{\neg \varphi \to \varphi\} \vdash \varphi$, and the Deduction Theorem yields $\vdash (\neg \varphi \to \varphi) \to \varphi$. The proof of $\vdash (\varphi \to \neg \varphi) \to \neg \varphi$ is identical, using part (1). $\blacksquare$

Finally, let us verify how our metalinguistic abbreviations $\lor$, $\land$, and $\leftrightarrow$ behave inside $\mathcal{H}_0$, and derive the **Law of Excluded Middle** and **Proof by Cases**.

> [!theorem] Proposition 1.3.7 (Derived Rules for $\lor, \land, \leftrightarrow$, Excluded Middle, and Proof by Cases)
> For all sets $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and all formulas $\varphi, \psi, \chi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. (**Law of Excluded Middle**) $\vdash \varphi \lor \neg \varphi$ and $\vdash \neg \varphi \lor \varphi$.
> 2. (**Conjunction Introduction and Elimination**) $\{\varphi, \psi\} \vdash \varphi \land \psi$, $\{\varphi \land \psi\} \vdash \varphi$, and $\{\varphi \land \psi\} \vdash \psi$.
> 3. (**Double Negation Equivalence**) $\vdash \neg\neg \varphi \leftrightarrow \varphi$.
> 4. (**Proof by Cases**) If $\Gamma \cup \{\varphi\} \vdash \chi$ and $\Gamma \cup \{\neg \varphi\} \vdash \chi$, then $\Gamma \vdash \chi$.

**Proof:**
1. By our abbreviation $(\alpha \lor \beta) :\equiv (\neg \alpha \to \beta)$, the formula $\varphi \lor \neg \varphi$ is *literally* $\neg \varphi \to \neg \varphi$, which is an immediate instance of the Identity Law (Lemma 1.3.2)! Similarly, $\neg \varphi \lor \varphi$ is literally $\neg\neg \varphi \to \varphi$, which is DNE (Proposition 1.3.5(1)).
2. Recall $(\varphi \land \psi) :\equiv \neg(\varphi \to \neg \psi)$.
   - *Introduction:* Under $\{\varphi, \psi, \varphi \to \neg \psi\}$, MP from $\varphi$ and $\varphi \to \neg \psi$ derives $\neg \psi$, contradicting the hypothesis $\psi$. By Reductio (Theorem 1.3.6(1)), $\{\varphi, \psi\} \vdash \neg(\varphi \to \neg \psi)$, i.e., $\{\varphi, \psi\} \vdash \varphi \land \psi$.
   - *Left Elimination:* Under $\{\neg(\varphi \to \neg \psi), \neg \varphi\}$, Ex Falso Quodlibet ($\vdash \neg \varphi \to (\varphi \to \neg \psi)$) and MP derive $\varphi \to \neg \psi$, contradicting $\neg(\varphi \to \neg \psi)$. By Reductio (Theorem 1.3.6(2)), $\{\varphi \land \psi\} \vdash \varphi$.
   - *Right Elimination:* Under $\{\neg(\varphi \to \neg \psi), \neg \psi\}$, axiom (L1) ($\neg \psi \to (\varphi \to \neg \psi)$) and MP derive $\varphi \to \neg \psi$, contradicting $\neg(\varphi \to \neg \psi)$. By Reductio (Theorem 1.3.6(2)), $\{\varphi \land \psi\} \vdash \psi$.
3. By Proposition 1.3.5(1)–(2), we have $\vdash \neg\neg \varphi \to \varphi$ and $\vdash \varphi \to \neg\neg \varphi$. Applying Conjunction Introduction (part (2)) and Transitivity yields $\vdash (\neg\neg \varphi \to \varphi) \land (\varphi \to \neg\neg \varphi)$, which is $\vdash \neg\neg \varphi \leftrightarrow \varphi$.
4. Suppose $\Gamma \cup \{\varphi\} \vdash \chi$ and $\Gamma \cup \{\neg \varphi\} \vdash \chi$. By the Deduction Theorem, $\Gamma \vdash \varphi \to \chi$ and $\Gamma \vdash \neg \varphi \to \chi$. Now add the hypothesis $\neg \chi$ to $\Gamma$:
   - From $\varphi \to \chi$ and Contraposition (Proposition 1.3.5(3)), MP yields $\neg \chi \to \neg \varphi$; another MP with $\neg \chi$ yields $\neg \varphi$.
   - From $\neg \varphi$ and $\neg \varphi \to \chi$, MP yields $\chi$.

   Thus $\Gamma \cup \{\neg \chi\} \vdash \chi$ and $\Gamma \cup \{\neg \chi\} \vdash \neg \chi$. By Reductio (Theorem 1.3.6(2)), $\Gamma \vdash \chi$. $\blacksquare$

Look at what we just accomplished: starting from three austere symbol templates and Modus Ponens, we have reconstructed every familiar rule of classical propositional reasoning—conditional proof, transitivity, explosion, double negation, contraposition, reductio ad absurdum, conjunction, excluded middle, and proof by cases—without mentioning a single truth table!

Let us put this deductive toolkit to work in two worked examples.

> [!example] Example: Permuting Antecedents—With and Without the Deduction Theorem
> Prove the **Exchange of Antecedents** theorem in $\mathcal{H}_0$:
> $$
> \vdash (\varphi \to (\psi \to \chi)) \to (\psi \to (\varphi \to \chi)).
> $$
> First give a concise proof using the Deduction Theorem. Then explicitly unwind the innermost application of the Deduction Theorem into a raw Hilbert derivation of $\{\varphi \to (\psi \to \chi),\, \psi\} \vdash \varphi \to \chi$ using only (L1), (L2), and (MP).

**Solution:**
With the Deduction Theorem, the proof is almost instantaneous. Work under the three hypotheses
$$
\Gamma := \{\varphi \to (\psi \to \chi),\, \psi,\, \varphi\}.
$$
1. $\varphi \to (\psi \to \chi)$ — *[Hypothesis]*
2. $\varphi$ — *[Hypothesis]*
3. $\psi \to \chi$ — *[MP from (2) and (1)]*
4. $\psi$ — *[Hypothesis]*
5. $\chi$ — *[MP from (4) and (3)]*

Hence $\{\varphi \to (\psi \to \chi),\, \psi,\, \varphi\} \vdash \chi$. Applying the Deduction Theorem three times in reverse order—discharging $\varphi$, then $\psi$, then $\varphi \to (\psi \to \chi)$—gives:
$$
\begin{aligned}
\{\varphi \to (\psi \to \chi),\, \psi\} &\vdash \varphi \to \chi, \\
\{\varphi \to (\psi \to \chi)\} &\vdash \psi \to (\varphi \to \chi), \\
&\vdash (\varphi \to (\psi \to \chi)) \to (\psi \to (\varphi \to \chi)).
\end{aligned}
$$

Now let us see what happens under the hood when we compile just the *first* Deduction Theorem step (discharging $\varphi$) into a raw derivation from $\{\varphi \to (\psi \to \chi),\, \psi\}$:
1. $\psi$ — *[Hypothesis]*
2. $\psi \to (\varphi \to \psi)$ — *[Instance of (L1)]*
3. $\varphi \to \psi$ — *[MP from (1) and (2)]*
4. $\varphi \to (\psi \to \chi)$ — *[Hypothesis]*
5. $(\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$ — *[Instance of (L2)]*
6. $(\varphi \to \psi) \to (\varphi \to \chi)$ — *[MP from (4) and (5)]*
7. $\varphi \to \chi$ — *[MP from (3) and (6)]*

Notice how already discharging a single variable stretched a 5-line argument to 7 lines—and discharging $\psi$ and $\varphi \to (\psi \to \chi)$ by the same compilation algorithm expands the raw proof into several dozen nested instances of (L1) and (L2)! The Deduction Theorem lets us think cleanly at the conceptual level while guaranteeing mechanically that an exact raw proof in $\mathcal{H}_0$ exists. $\blacksquare$

> [!figure] Figure Placeholder: Figure 1.4 - Unwinding the Deduction Theorem: Exchange of Antecedents
> *Animation compiling the 5-line proof of $\Gamma \cup \{\varphi\} \vdash \chi$ into the 7-line raw Hilbert proof of $\Gamma \vdash \varphi \to \chi$ via (L1), (L2), and Modus Ponens, above the 3-rung discharge ladder to $\vdash (\varphi \to (\psi \to \chi)) \to (\psi \to (\varphi \to \chi))$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch01 - Propositional Logic/fig_1_4_deduction_theorem_compile/fig_1_4_deduction_theorem_compile.webm`

> [!example] Example: Syntactic Equivalences for Implication and Negated Implication
> Using only $\mathcal{H}_0$ and the derived rules of Section 1.3 (never appealing to truth tables!), prove that for all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. $\vdash (\varphi \to \psi) \leftrightarrow (\neg \varphi \lor \psi)$;
> 2. $\vdash \neg(\varphi \to \psi) \leftrightarrow (\varphi \land \neg \psi)$.

**Solution:**
**(1)** Recall that $\neg \varphi \lor \psi$ is the abbreviation for $\neg\neg \varphi \to \psi$. To establish the biconditional via Conjunction Introduction (Proposition 1.3.7(2)), we prove both directions.
- *Left to right ($\vdash (\varphi \to \psi) \to (\neg\neg \varphi \to \psi)$):* Assume $\{\varphi \to \psi,\, \neg\neg \varphi\}$. By DNE ($\vdash \neg\neg \varphi \to \varphi$) and MP, derive $\varphi$. By MP with $\varphi \to \psi$, derive $\psi$. Two applications of the Deduction Theorem yield $\vdash (\varphi \to \psi) \to (\neg\neg \varphi \to \psi)$.
- *Right to left ($\vdash (\neg\neg \varphi \to \psi) \to (\varphi \to \psi)$):* Assume $\{\neg\neg \varphi \to \psi,\, \varphi\}$. By DNI ($\vdash \varphi \to \neg\neg \varphi$) and MP, derive $\neg\neg \varphi$. By MP with $\neg\neg \varphi \to \psi$, derive $\psi$. Two applications of the Deduction Theorem yield $\vdash (\neg\neg \varphi \to \psi) \to (\varphi \to \psi)$.

Combining both theorems with Conjunction Introduction gives $\vdash (\varphi \to \psi) \leftrightarrow (\neg \varphi \lor \psi)$.

**(2)** Again we prove both directions.
- *Left to right ($\vdash \neg(\varphi \to \psi) \to (\varphi \land \neg \psi)$):* Work under the hypothesis $\neg(\varphi \to \psi)$.
  - First we derive $\varphi$: add the temporary hypothesis $\neg \varphi$. By Ex Falso Quodlibet ($\vdash \neg \varphi \to (\varphi \to \psi)$) and MP, we derive $\varphi \to \psi$, which contradicts $\neg(\varphi \to \psi)$. By Reductio (Theorem 1.3.6(2)), $\{\neg(\varphi \to \psi)\} \vdash \varphi$.
  - Next we derive $\neg \psi$: add the temporary hypothesis $\psi$. By (L1) ($\psi \to (\varphi \to \psi)$) and MP, we derive $\varphi \to \psi$, again contradicting $\neg(\varphi \to \psi)$. By Reductio (Theorem 1.3.6(1)), $\{\neg(\varphi \to \psi)\} \vdash \neg \psi$.
  - By Conjunction Introduction, $\{\neg(\varphi \to \psi)\} \vdash \varphi \land \neg \psi$. The Deduction Theorem yields $\vdash \neg(\varphi \to \psi) \to (\varphi \land \neg \psi)$.
- *Right to left ($\vdash (\varphi \land \neg \psi) \to \neg(\varphi \to \psi)$):* Work under $\{\varphi \land \neg \psi,\, \varphi \to \psi\}$. By Conjunction Elimination (Proposition 1.3.7(2)), we derive both $\varphi$ and $\neg \psi$. Applying MP to $\varphi$ and $\varphi \to \psi$ gives $\psi$, contradicting $\neg \psi$. By Reductio (Theorem 1.3.6(1)) discharging $\varphi \to \psi$, we get $\{\varphi \land \neg \psi\} \vdash \neg(\varphi \to \psi)$, and the Deduction Theorem gives $\vdash (\varphi \land \neg \psi) \to \neg(\varphi \to \psi)$.

Finally, Conjunction Introduction gives $\vdash \neg(\varphi \to \psi) \leftrightarrow (\varphi \land \neg \psi)$. $\blacksquare$

## 1.3 Exercises

### Problem 1.3.1: Syntactic Proof of Peirce's Law in $\mathcal{H}_0$

> [!abstract] Problem Statement
> Prove strictly within $\mathcal{H}_0$ (without appealing to semantic completeness) that for all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$,
> $$
> \vdash ((\varphi \to \psi) \to \varphi) \to \varphi.
> $$

### Problem 1.3.2: Syntactic De Morgan's Laws

> [!abstract] Problem Statement
> Using only the axioms, rules, and derived syntactic tools of Section 1.3 (no truth tables), prove both of De Morgan's laws in $\mathcal{H}_0$ for all $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. $\vdash \neg(\varphi \lor \psi) \leftrightarrow (\neg \varphi \land \neg \psi)$;
> 2. $\vdash \neg(\varphi \land \psi) \leftrightarrow (\neg \varphi \lor \neg \psi)$.

### Problem 1.3.3: Independence of Axiom Scheme (L3) via Gödel's Three-Valued Matrix

> [!abstract] Problem Statement
> Define the three-valued algebra $G_3 = (\{0, \tfrac{1}{2}, 1\}, \neg_{G}, \to_{G})$ by setting, for all $x, y \in \{0, \tfrac{1}{2}, 1\}$:
> $$
> \neg_G x :=
> \begin{cases}
> 1 & \text{if } x = 0, \\
> 0 & \text{if } x > 0,
> \end{cases}
> \qquad\qquad
> x \to_G y :=
> \begin{cases}
> 1 & \text{if } x \le y, \\
> y & \text{if } x > y.
> \end{cases}
> $$
> Call a formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ **$G_3$-valid** if $\bar{v}(\varphi) = 1$ for every $G_3$-valuation $v: \mathrm{Prop} \to \{0, \tfrac{1}{2}, 1\}$ (extended uniquely by Theorem 1.1.7 using $\neg_G$ and $\to_G$).
> 1. Prove that every instance of (L1) and (L2) is $G_3$-valid, and that Modus Ponens preserves $G_3$-validity.
> 2. Deduce that every formula derivable from (L1), (L2), and (MP) alone is $G_3$-valid.
> 3. Show that (L3), Double Negation Elimination ($\neg\neg P_0 \to P_0$), and Peirce's Law ($((P_0 \to P_1) \to P_0) \to P_0$) are **not** $G_3$-valid, and conclude that (L3) is independent of (L1) and (L2).

### Problem 1.3.4: Independence of Axiom Scheme (L2) via Łukasiewicz's Three-Valued Matrix

> [!abstract] Problem Statement
> Define Łukasiewicz's three-valued algebra $L_3 = (\{0, \tfrac{1}{2}, 1\}, \neg_L, \to_L)$ by setting, for all $x, y \in \{0, \tfrac{1}{2}, 1\}$:
> $$
> \neg_L x := 1 - x, \qquad\qquad x \to_L y := \min(1,\, 1 - x + y).
> $$
> Call a formula **$L_3$-valid** if it evaluates to $1$ under every $L_3$-valuation $v: \mathrm{Prop} \to \{0, \tfrac{1}{2}, 1\}$.
> 1. Prove that every instance of (L1) and (L3) is $L_3$-valid, and that Modus Ponens preserves $L_3$-validity.
> 2. Exhibit an $L_3$-valuation falsifying an instance of (L2), and conclude that axiom scheme (L2) is independent of (L1) and (L3).

### Problem 1.3.5: Equivalent Formulations of Classical Contraposition

> [!abstract] Problem Statement
> Consider the alternative Hilbert system $\mathcal{H}'_0$ obtained from $\mathcal{H}_0$ by keeping (L1), (L2), and (MP), but replacing (L3) with Mendelson's axiom scheme:
> - **(L3$'$)** $(\neg \psi \to \neg \varphi) \to ((\neg \psi \to \varphi) \to \psi)$.
>
> Prove purely syntactically that $\mathcal{H}_0$ and $\mathcal{H}'_0$ have the exact same derivability relation: for every $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and every $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, $\Gamma \vdash_{\mathcal{H}_0} \varphi \iff \Gamma \vdash_{\mathcal{H}'_0} \varphi$.

### Problem 1.3.6: Exact Characterization of the Deduction Theorem

> [!abstract] Problem Statement
> Let $\mathcal{H}$ be *any* propositional Hilbert proof system over $\mathcal{L}_{\mathrm{prop}}$ whose sole rule of inference is Modus Ponens (and whose logical axioms form some set $\Lambda \subseteq \mathrm{Form}_{\mathrm{prop}}$). Prove that $\mathcal{H}$ satisfies the Deduction Theorem (i.e., $\Gamma \cup \{\varphi\} \vdash_{\mathcal{H}} \psi \iff \Gamma \vdash_{\mathcal{H}} \varphi \to \psi$ for all $\Gamma, \varphi, \psi$) **if and only if** every instance of axiom schemes (L1) and (L2) is a theorem of $\mathcal{H}$.

---

# 1.4 Soundness, Completeness, and Compactness

We now stand between two worlds that we built completely independently:
- the **semantic world** of Section 1.2, governed by truth valuations and semantic entailment $\Gamma \models \varphi$;
- the **syntactic world** of Section 1.3, governed by the Hilbert system $\mathcal{H}_0$ and formal derivability $\Gamma \vdash \varphi$.

Two towering questions immediately confront us. First: *Does our proof system ever lie?* That is, if $\mathcal{H}_0$ proves $\varphi$ from $\Gamma$, must $\varphi$ actually be a logical consequence of $\Gamma$? That is **Soundness**. Second, and far deeper: *Is our proof system strong enough to catch every semantic truth?* That is, if $\Gamma \models \varphi$, must there exist a finite formal proof of $\varphi$ from $\Gamma$ using nothing more than (L1), (L2), (L3), and Modus Ponens? That is **Completeness**.

Proving both directions will unify syntax and semantics completely—and hand us one of the most versatile weapons in all of logic, the **Compactness Theorem**.

## The Soundness Theorem

Let us verify Soundness first. We simply check that every logical axiom is a tautology and that Modus Ponens preserves truth; induction on the length of a derivation does the rest.

> [!theorem] Theorem 1.4.1 (Soundness Theorem for $\mathcal{H}_0$)
> For every set of formulas $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$,
> $$
> \Gamma \vdash \varphi \implies \Gamma \models \varphi.
> $$
> In particular, every theorem of $\mathcal{H}_0$ is a tautology: $\vdash \varphi \implies \models \varphi$.

**Proof:** First we verify that every logical axiom of $\mathcal{H}_0$ is a tautology. Let $v \in \mathcal{V}$ be an arbitrary truth valuation.
- **(L1) $\varphi \to (\psi \to \varphi)$:** Suppose for contradiction that $\bar{v}(\varphi \to (\psi \to \varphi)) = 0$. Then $\bar{v}(\varphi) = 1$ and $\bar{v}(\psi \to \varphi) = 0$. However, $\bar{v}(\psi \to \varphi) = 0$ forces $\bar{v}(\varphi) = 0$, a contradiction. Thus $\bar{v}(\varphi \to (\psi \to \varphi)) = 1$.
- **(L2) $(\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$:** Suppose for contradiction that this formula evaluates to $0$ under $\bar{v}$. Then $\bar{v}(\varphi \to (\psi \to \chi)) = 1$ and $\bar{v}((\varphi \to \psi) \to (\varphi \to \chi)) = 0$. From the latter, $\bar{v}(\varphi \to \psi) = 1$ and $\bar{v}(\varphi \to \chi) = 0$. From $\bar{v}(\varphi \to \chi) = 0$, we obtain $\bar{v}(\varphi) = 1$ and $\bar{v}(\chi) = 0$. Since $\bar{v}(\varphi) = 1$ and $\bar{v}(\varphi \to \psi) = 1$, we must have $\bar{v}(\psi) = 1$. Since $\bar{v}(\varphi) = 1$ and $\bar{v}(\varphi \to (\psi \to \chi)) = 1$, we must have $\bar{v}(\psi \to \chi) = 1$. Finally, $\bar{v}(\psi) = 1$ and $\bar{v}(\psi \to \chi) = 1$ force $\bar{v}(\chi) = 1$, contradicting $\bar{v}(\chi) = 0$. Hence every instance of (L2) evaluates to $1$.
- **(L3) $(\neg \varphi \to \neg \psi) \to (\psi \to \varphi)$:** Suppose for contradiction that this formula evaluates to $0$ under $\bar{v}$. Then $\bar{v}(\neg \varphi \to \neg \psi) = 1$ and $\bar{v}(\psi \to \varphi) = 0$. The latter gives $\bar{v}(\psi) = 1$ and $\bar{v}(\varphi) = 0$. Consequently, $\bar{v}(\neg \varphi) = 1$ and $\bar{v}(\neg \psi) = 0$, forcing $\bar{v}(\neg \varphi \to \neg \psi) = 0$, a contradiction. Hence every instance of (L3) evaluates to $1$.

Next, notice that **MP** preserves truth under $v$: if $\bar{v}(\alpha) = 1$ and $\bar{v}(\alpha \to \beta) = 1$, then the truth table for $\to$ forces $\bar{v}(\beta) = 1$.

Now assume $\Gamma \vdash \varphi$, witnessed by a formal derivation $(\theta_1, \theta_2, \dots, \theta_m)$ with $\theta_m = \varphi$. Let $v \in \mathcal{V}$ be any valuation satisfying $v \models \Gamma$. We prove by strong induction on $i \in \{1, \dots, m\}$ that $\bar{v}(\theta_i) = 1$:
- If $\theta_i$ is a logical axiom, then $\bar{v}(\theta_i) = 1$ since all axioms are tautologies.
- If $\theta_i \in \Gamma$, then $\bar{v}(\theta_i) = 1$ because $v \models \Gamma$.
- If $\theta_i$ follows by MP from $\theta_j$ and $\theta_k = (\theta_j \to \theta_i)$ with $j, k < i$, then by the strong inductive hypothesis $\bar{v}(\theta_j) = 1$ and $\bar{v}(\theta_j \to \theta_i) = 1$, so $\bar{v}(\theta_i) = 1$.

Setting $i = m$ gives $\bar{v}(\varphi) = 1$. Since $v$ was an arbitrary model of $\Gamma$, we conclude $\Gamma \models \varphi$. $\blacksquare$

Soundness immediately delivers a fundamental guarantee: $\mathcal{H}_0$ is free of contradictions! Let us fix once and for all a canonical syntactic falsum abbreviation in $\mathcal{L}_{\mathrm{prop}}$:
$$
\bot :\equiv \neg(P_0 \to P_0).
$$
Notice that $\bar{v}(\bot) = 0$ for every valuation $v \in \mathcal{V}$, so $\bot$ is a contradiction.

> [!theorem] Corollary 1.4.2 (Consistency of $\mathcal{H}_0$)
> $\nvdash \bot$. More generally, there is no formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ such that both $\vdash \varphi$ and $\vdash \neg \varphi$.

**Proof:** Pick any truth valuation $v$ (for example, $v(P_n) = 0$ for all $n \in \mathbb{N}$). If $\vdash \bot$, then Soundness gives $\bar{v}(\bot) = 1$, impossible since $\bar{v}(\bot) = 0$. Similarly, if $\vdash \varphi$ and $\vdash \neg \varphi$, Soundness gives $\bar{v}(\varphi) = 1$ and $1 - \bar{v}(\varphi) = \bar{v}(\neg \varphi) = 1$, impossible. $\blacksquare$

## Syntactic Consistency and Maximal Consistent Sets

How on earth do we prove the *converse*—Completeness ($\Gamma \models \varphi \implies \Gamma \vdash \varphi$)? Think about the contrapositive:
$$
\Gamma \nvdash \varphi \implies \Gamma \not\models \varphi.
$$
Suppose $\Gamma$ fails to prove $\varphi$. To show $\Gamma \not\models \varphi$, we must *construct* a truth valuation $v: \mathrm{Prop} \to \{0, 1\}$ that makes every formula in $\Gamma$ true while making $\varphi$ false (i.e., making $\neg \varphi$ true). In other words, we need to show that whenever a set of formulas (namely $\Gamma \cup \{\neg \varphi\}$) cannot derive a contradiction in $\mathcal{H}_0$, there exists a truth valuation satisfying it!

This brilliant strategy—due to Leon Henkin (1949) and adaptable directly to first-order logic in Chapter 2—builds a valuation directly out of syntax. The obstacle with an arbitrary consistent set $\Gamma$ is that $\Gamma$ may be *undecided* about many atoms (for instance, $\Gamma = \{P_0 \to P_1\}$ tells us neither whether $P_0$ is true nor whether $P_1$ is true). So we first inflate $\Gamma$ into a **maximal consistent set** $\Delta \supseteq \Gamma$ that makes a decisive verdict on *every* formula in $\mathrm{Form}_{\mathrm{prop}}$, and then read off a valuation straight from $\Delta$!

Let us formalize syntactic consistency carefully.

> [!abstract] Definition: Syntactic Consistency
> A set of formulas $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ is **syntactically consistent** (or simply **consistent**) if $\Gamma \nvdash \bot$. Otherwise (if $\Gamma \vdash \bot$), $\Gamma$ is **inconsistent**.

> [!theorem] Proposition 1.4.3 (Equivalent Characterizations of Consistency)
> For any set $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$, the following three conditions are equivalent:
> 1. $\Gamma$ is consistent ($\Gamma \nvdash \bot$).
> 2. There is no formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ such that $\Gamma \vdash \varphi$ and $\Gamma \vdash \neg \varphi$.
> 3. There exists at least one formula $\psi \in \mathrm{Form}_{\mathrm{prop}}$ such that $\Gamma \nvdash \psi$.

**Proof:**
- $(1) \implies (3)$: Immediate, taking $\psi := \bot$.
- $(3) \implies (2)$: Prove the contrapositive. If there is a formula $\varphi$ with $\Gamma \vdash \varphi$ and $\Gamma \vdash \neg \varphi$, then by Ex Falso Quodlibet (Proposition 1.3.4(2)) and Transitivity, $\Gamma \vdash \psi$ for *every* formula $\psi \in \mathrm{Form}_{\mathrm{prop}}$, negating (3).
- $(2) \implies (1)$: Prove the contrapositive. If $\Gamma \vdash \bot$, then $\Gamma \vdash \neg(P_0 \to P_0)$. By the Identity Law (Lemma 1.3.2) and Monotonicity, we also have $\Gamma \vdash P_0 \to P_0$. Taking $\varphi := (P_0 \to P_0)$ violates (2). $\blacksquare$

The next lemma links provability directly to inconsistency of one-formula extensions.

> [!theorem] Lemma 1.4.4 (Consistency and Negation Criterion)
> For every $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and every $\varphi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. $\Gamma \vdash \varphi$ if and only if $\Gamma \cup \{\neg \varphi\}$ is inconsistent.
> 2. $\Gamma \vdash \neg \varphi$ if and only if $\Gamma \cup \{\varphi\}$ is inconsistent.
> 3. If $\Gamma$ is consistent, then at least one of $\Gamma \cup \{\varphi\}$ or $\Gamma \cup \{\neg \varphi\}$ is consistent.

**Proof:**
1. If $\Gamma \vdash \varphi$, then by Monotonicity $\Gamma \cup \{\neg \varphi\} \vdash \varphi$ and $\Gamma \cup \{\neg \varphi\} \vdash \neg \varphi$, so $\Gamma \cup \{\neg \varphi\}$ is inconsistent by Proposition 1.4.3. Conversely, if $\Gamma \cup \{\neg \varphi\}$ is inconsistent, then by Proposition 1.4.3 there exists $\psi$ with $\Gamma \cup \{\neg \varphi\} \vdash \psi$ and $\Gamma \cup \{\neg \varphi\} \vdash \neg \psi$; by Reductio (Theorem 1.3.6(2)), $\Gamma \vdash \varphi$.
2. Identical to (1), using Theorem 1.3.6(1) for the converse.
3. If both $\Gamma \cup \{\varphi\}$ and $\Gamma \cup \{\neg \varphi\}$ were inconsistent, parts (2) and (1) would give $\Gamma \vdash \neg \varphi$ and $\Gamma \vdash \varphi$, contradicting the consistency of $\Gamma$. $\blacksquare$

Now we define maximal consistent sets and prove that they behave syntactically *just like truth valuations*!

> [!abstract] Definition: Maximal Consistent Set (MCS)
> A set of formulas $\Delta \subseteq \mathrm{Form}_{\mathrm{prop}}$ is a **maximal consistent set** (abbreviated **MCS**) if:
> 1. $\Delta$ is consistent; and
> 2. for every set $\Delta' \subseteq \mathrm{Form}_{\mathrm{prop}}$, if $\Delta \subsetneq \Delta'$, then $\Delta'$ is inconsistent.
>
> Equivalently, $\Delta$ is consistent and for every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}} \setminus \Delta$, the set $\Delta \cup \{\varphi\}$ is inconsistent.

> [!theorem] Lemma 1.4.5 (Fundamental Properties of Maximal Consistent Sets)
> Let $\Delta \subseteq \mathrm{Form}_{\mathrm{prop}}$ be a maximal consistent set. Then for all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$:
> 1. (**Deductive Closure**) $\Delta \vdash \varphi \iff \varphi \in \Delta$. (In particular, every theorem of $\mathcal{H}_0$ belongs to $\Delta$, and $\Delta$ is closed under MP.)
> 2. (**Negation Completeness**) Exactly one of $\varphi \in \Delta$ or $\neg \varphi \in \Delta$ holds; in particular, $\neg \varphi \in \Delta \iff \varphi \notin \Delta$.
> 3. (**Implication Truth-Table Property**) $(\varphi \to \psi) \in \Delta \iff (\varphi \notin \Delta \text{ or } \psi \in \Delta)$.

**Proof:**
1. The ($\Leftarrow$) direction is Reflexivity (Proposition 1.3.1(1)). For ($\Rightarrow$), assume $\Delta \vdash \varphi$. Suppose for contradiction that $\varphi \notin \Delta$. By maximality of $\Delta$, the strict superset $\Delta \cup \{\varphi\}$ is inconsistent, so Lemma 1.4.4(2) gives $\Delta \vdash \neg \varphi$. Now $\Delta \vdash \varphi$ and $\Delta \vdash \neg \varphi$, contradicting the consistency of $\Delta$. Hence $\varphi \in \Delta$.
2. Consistency of $\Delta$ prevents both $\varphi \in \Delta$ and $\neg \varphi \in \Delta$ from holding simultaneously. Conversely, suppose $\varphi \notin \Delta$. By maximality, $\Delta \cup \{\varphi\}$ is inconsistent, so Lemma 1.4.4(2) yields $\Delta \vdash \neg \varphi$. By part (1), $\neg \varphi \in \Delta$.
3. We prove both directions:
   - ($\Rightarrow$) Suppose $(\varphi \to \psi) \in \Delta$. If $\varphi \notin \Delta$, we are done. If $\varphi \in \Delta$, then MP gives $\Delta \vdash \psi$, so part (1) gives $\psi \in \Delta$.
   - ($\Leftarrow$) Suppose $\varphi \notin \Delta$ or $\psi \in \Delta$.
     - *Case A ($\psi \in \Delta$):* From $\psi$ and the instance $\psi \to (\varphi \to \psi)$ of (L1), MP gives $\Delta \vdash \varphi \to \psi$, so $(\varphi \to \psi) \in \Delta$ by part (1).
     - *Case B ($\varphi \notin \Delta$):* By part (2), $\neg \varphi \in \Delta$. From $\neg \varphi$ and Ex Falso Quodlibet ($\vdash \neg \varphi \to (\varphi \to \psi)$), MP gives $\Delta \vdash \varphi \to \psi$, so $(\varphi \to \psi) \in \Delta$ by part (1). $\blacksquare$

Pause and admire Lemma 1.4.5(2)–(3): without mentioning $\{0, 1\}$ once, a purely syntactic maximal consistent set mirrors the exact truth tables of $\neg$ and $\to$!

## Lindenbaum's Lemma

All that remains before building our model is to show that every consistent set $\Gamma$ can indeed be inflated into a maximal consistent set $\Delta \supseteq \Gamma$.

First note why $\mathrm{Form}_{\mathrm{prop}}$ can be listed in a sequence $\varphi_0, \varphi_1, \varphi_2, \dots$: our alphabet $\Sigma = \{P_0, P_1, \dots\} \cup \{\neg, \to, \texttt{(}, \texttt{)}\}$ is countably infinite, so for each length $k \in \mathbb{N}$ the set $\Sigma^k$ of length-$k$ strings is countable, and the countable union $\Sigma^* = \bigcup_{k \in \mathbb{N}} \Sigma^k$ is countable (we will formalize countable cardinality in full ZFC rigor in Chapter 5; concretely, one can already order $\Sigma^*$ explicitly by the sum of string length plus the indices of all symbols occurring in the string, since only finitely many strings have any fixed bound!). Because $\mathrm{Form}_{\mathrm{prop}} \subseteq \Sigma^*$ is infinite, we can fix an enumeration $\mathrm{Form}_{\mathrm{prop}} = \{\varphi_0, \varphi_1, \varphi_2, \dots\}$.

> [!theorem] Lemma 1.4.6 (Lindenbaum's Lemma)
> Every consistent set of formulas $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ is contained in a maximal consistent set $\Delta \supseteq \Gamma$.

**Proof:** Fix an enumeration $(\varphi_n)_{n \in \mathbb{N}}$ of all formulas in $\mathrm{Form}_{\mathrm{prop}}$. Define an increasing chain of sets $\Delta_0 \subseteq \Delta_1 \subseteq \Delta_2 \subseteq \cdots$ recursively by
$$
\Delta_0 := \Gamma, \qquad
\Delta_{n+1} :=
\begin{cases}
\Delta_n \cup \{\varphi_n\} & \text{if } \Delta_n \cup \{\varphi_n\} \text{ is consistent}, \\
\Delta_n & \text{otherwise}.
\end{cases}
$$
Now take the union of the entire chain:
$$
\Delta := \bigcup_{n \in \mathbb{N}} \Delta_n.
$$
Clearly $\Gamma = \Delta_0 \subseteq \Delta$. We verify in three crisp steps that $\Delta$ is a maximal consistent set.

1. **Every finite stage $\Delta_n$ is consistent.** We argue by induction on $n \in \mathbb{N}$. For $n = 0$, $\Delta_0 = \Gamma$ is consistent by hypothesis. If $\Delta_n$ is consistent, then $\Delta_{n+1}$ is chosen to be $\Delta_n \cup \{\varphi_n\}$ only when that set is consistent, and $\Delta_n$ otherwise; in both cases $\Delta_{n+1}$ is consistent.
2. **The union $\Delta$ is consistent.** Suppose for contradiction that $\Delta$ is inconsistent, i.e., $\Delta \vdash \bot$. By the **Finiteness** property of derivations (Proposition 1.3.1(3)), there exists a *finite* subset $F \subseteq \Delta$ such that $F \vdash \bot$. Each formula $\gamma \in F$ belongs to $\Delta = \bigcup_{n \in \mathbb{N}} \Delta_n$, so we may pick an index $k(\gamma) \in \mathbb{N}$ with $\gamma \in \Delta_{k(\gamma)}$. Because $F$ is finite, the maximum
   $$
   N := \max\big(\{0\} \cup \{k(\gamma) : \gamma \in F\}\big)
   $$
   is a well-defined natural number. Since the chain is nested ($\Delta_0 \subseteq \Delta_1 \subseteq \cdots$), every $\gamma \in F$ belongs to $\Delta_N$, so $F \subseteq \Delta_N$. By Monotonicity, $\Delta_N \vdash \bot$, contradicting step (1)! Hence $\Delta$ is consistent.
3. **$\Delta$ is maximal consistent.** Let $\psi \in \mathrm{Form}_{\mathrm{prop}} \setminus \Delta$ be any formula omitted from $\Delta$. Because $(\varphi_n)_{n \in \mathbb{N}}$ enumerates all of $\mathrm{Form}_{\mathrm{prop}}$, there exists $m \in \mathbb{N}$ such that $\psi = \varphi_m$. Since $\varphi_m \notin \Delta$ and $\Delta_{m+1} \subseteq \Delta$, we have $\varphi_m \notin \Delta_{m+1}$. By the recursive definition of $\Delta_{m+1}$, this occurs *only* when $\Delta_m \cup \{\varphi_m\}$ is inconsistent. Because $\Delta_m \subseteq \Delta$, Monotonicity implies that $\Delta \cup \{\varphi_m\} = \Delta \cup \{\psi\}$ is also inconsistent!

Therefore $\Delta$ is a maximal consistent set extending $\Gamma$. $\blacksquare$

> [!note] Uncountable Languages and Zorn's Lemma
> Our proof of Lindenbaum's Lemma relied on enumerating $\mathrm{Form}_{\mathrm{prop}}$ in a sequence $(\varphi_n)_{n \in \mathbb{N}}$, which works because $\mathrm{Prop}$ is countable (and notably uses **no** Axiom of Choice!). What if we allow an *uncountable* set of propositional variables $\mathrm{Prop}$? The exact same theorem still holds: the collection $\mathcal{S}$ of all consistent extensions of $\Gamma$, ordered by inclusion $\subseteq$, has the property that the union of any nonempty chain in $\mathcal{S}$ is still consistent (by the exact same Finiteness argument from step (2)!). Applying **Zorn's Lemma**—which we will prove equivalent to the Axiom of Choice in Chapter 6—yields a maximal element $\Delta \in \mathcal{S}$.

## The Model Existence and Completeness Theorems

Now watch the entire syntactic edifice snap seamlessly into the semantic world.

> [!theorem] Theorem 1.4.7 (Model Existence Theorem)
> Every consistent set of formulas $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ is satisfiable.

**Proof:** Let $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ be consistent. By Lindenbaum's Lemma (Lemma 1.4.6), there exists a maximal consistent set $\Delta \supseteq \Gamma$. Define the **canonical truth valuation** $v_{\Delta}: \mathrm{Prop} \to \{0, 1\}$ directly from the atomic members of $\Delta$:
$$
v_{\Delta}(P_n) :=
\begin{cases}
1 & \text{if } P_n \in \Delta, \\
0 & \text{if } P_n \notin \Delta.
\end{cases}
$$
We prove the **Truth Lemma**: for *every* formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$,
$$
\overline{v_{\Delta}}(\varphi) = 1 \iff \varphi \in \Delta.
$$
We argue by Structural Induction on $\varphi$:
- **Base Case ($\varphi = P_n$).** $\overline{v_{\Delta}}(P_n) = v_{\Delta}(P_n) = 1 \iff P_n \in \Delta$ directly by definition of $v_{\Delta}$.
- **Negation Step ($\varphi = \neg \psi$).** Using the inductive hypothesis for $\psi$ and Lemma 1.4.5(2) (Negation Completeness of $\Delta$):
  $$
  \overline{v_{\Delta}}(\neg \psi) = 1 \iff \overline{v_{\Delta}}(\psi) = 0 \stackrel{\text{IH}}{\iff} \psi \notin \Delta \stackrel{\text{Lemma 1.4.5(2)}}{\iff} \neg \psi \in \Delta.
  $$
- **Conditional Step ($\varphi = (\psi \to \chi)$).** Using the inductive hypothesis for $\psi$ and $\chi$ and Lemma 1.4.5(3) (Implication Truth-Table Property of $\Delta$):
  $$
  \begin{aligned}
  \overline{v_{\Delta}}((\psi \to \chi)) = 1
  &\iff \overline{v_{\Delta}}(\psi) = 0 \text{ or } \overline{v_{\Delta}}(\chi) = 1 \\
  &\stackrel{\text{IH}}{\iff} \psi \notin \Delta \text{ or } \chi \in \Delta \\
  &\stackrel{\text{Lemma 1.4.5(3)}}{\iff} (\psi \to \chi) \in \Delta.
  \end{aligned}
  $$

By Structural Induction, the Truth Lemma holds for every $\varphi \in \mathrm{Form}_{\mathrm{prop}}$. Since $\Gamma \subseteq \Delta$, every $\gamma \in \Gamma$ satisfies $\overline{v_{\Delta}}(\gamma) = 1$, so $v_{\Delta} \models \Gamma$. Thus $\Gamma$ is satisfiable. $\blacksquare$

The Truth Lemma also uncovers a striking structural duality: maximal consistent sets and truth valuations are in **canonical one-to-one correspondence**! Indeed, given any valuation $v \in \mathcal{V}$, its **truth set** $\mathrm{Th}(v) := \{\varphi \in \mathrm{Form}_{\mathrm{prop}} : \bar{v}(\varphi) = 1\}$ is satisfiable (by $v$), hence consistent (by Soundness!), and contains either $\varphi$ or $\neg \varphi$ for every $\varphi$, hence is maximal consistent. The maps $\Delta \mapsto v_{\Delta}$ and $v \mapsto \mathrm{Th}(v)$ are mutually inverse bijections between the set of all maximal consistent sets and $\mathcal{V} = \{0, 1\}^{\mathrm{Prop}}$!

Completeness now drops out in four lines.

> [!theorem] Theorem 1.4.8 (Completeness Theorem for Propositional Logic)
> For every set of formulas $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$,
> $$
> \Gamma \models \varphi \implies \Gamma \vdash \varphi.
> $$
> Combining this with Soundness (Theorem 1.4.1), syntactic derivability and semantic entailment coincide identically:
> $$
> \Gamma \vdash \varphi \iff \Gamma \models \varphi.
> $$

**Proof:** We prove the contrapositive: assume $\Gamma \nvdash \varphi$. By Lemma 1.4.4(1), the set $\Gamma \cup \{\neg \varphi\}$ is consistent. By the Model Existence Theorem (Theorem 1.4.7), there exists a truth valuation $v \in \mathcal{V}$ such that $v \models \Gamma \cup \{\neg \varphi\}$. Then $v \models \Gamma$, while $\bar{v}(\neg \varphi) = 1$ forces $\bar{v}(\varphi) = 0$. Therefore $v$ is a countermodel witnessing $\Gamma \not\models \varphi$. $\blacksquare$

Stop for a moment to appreciate what we have just proven. Three tiny axiom schemes (L1)–(L3) and a single rule (MP) capture *every* classical tautology and *every* semantic consequence—even from infinite sets of premises! Furthermore, notice that if we ever need to show $\Gamma \vdash \varphi$ for some intricate propositional law in later chapters, Completeness assures us that checking $\Gamma \models \varphi$ semantically guarantees the existence of a formal derivation in $\mathcal{H}_0$.

## The Compactness Theorem and Infinite Mathematics

Now comes a payoff that feels almost like magic. Notice that our semantic definition of satisfiability says nothing about finiteness, whereas formal derivations in $\mathcal{H}_0$ are *always finite sequences*. Putting Soundness, Completeness, and Finiteness together yields a purely semantic theorem of astonishing reach.

> [!theorem] Theorem 1.4.9 (Compactness Theorem for Propositional Logic)
> Let $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ be any set of formulas. Then $\Gamma$ is satisfiable **if and only if** every finite subset $\Gamma_0 \subseteq \Gamma$ is satisfiable.

**Proof:**
($\Rightarrow$) If $v \in \mathcal{V}$ satisfies $\Gamma$, then $v$ trivially satisfies every finite subset $\Gamma_0 \subseteq \Gamma$.

($\Leftarrow$) Prove the contrapositive. Suppose $\Gamma$ is unsatisfiable. Then vacuously (since no valuation satisfies $\Gamma$) we have $\Gamma \models \bot$. By the **Completeness Theorem** (Theorem 1.4.8), $\Gamma \vdash \bot$. By the **Finiteness** property of formal derivations (Proposition 1.3.1(3)), there exists a finite subset $\Gamma_0 \subseteq \Gamma$ such that $\Gamma_0 \vdash \bot$. By the **Soundness Theorem** (Theorem 1.4.1), $\Gamma_0 \models \bot$. Because $\bar{v}(\bot) = 0$ for every valuation $v$, no valuation can satisfy $\Gamma_0$; hence $\Gamma_0$ is a finite unsatisfiable subset of $\Gamma$. $\blacksquare$

> [!theorem] Corollary 1.4.10 (Entailment Form of Compactness)
> For every $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ and every $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, we have $\Gamma \models \varphi$ if and only if there exists a finite subset $\Gamma_0 \subseteq \Gamma$ such that $\Gamma_0 \models \varphi$.

**Proof:** By Theorem 1.2.5, $\Gamma \models \varphi \iff \Gamma \cup \{\neg \varphi\}$ is unsatisfiable. By Compactness, this holds iff some finite subset $F \subseteq \Gamma \cup \{\neg \varphi\}$ is unsatisfiable, which (setting $\Gamma_0 := F \setminus \{\neg \varphi\}$) holds iff $\Gamma_0 \cup \{\neg \varphi\}$ is unsatisfiable, i.e., $\Gamma_0 \models \varphi$. $\blacksquare$

Why is Theorem 1.4.9 called *Compactness*? Because if we endow the space of all valuations $\mathcal{V} = \{0, 1\}^{\mathbb{N}}$ with the product topology (Cantor space), the sets of valuations satisfying individual formulas are clopen, and Theorem 1.4.9 is literally equivalent to the topological compactness of $\{0, 1\}^{\mathbb{N}}$ (see Problem 1.4.3)!

Let us close Chapter 1 with two worked examples: the first demystifies maximal consistent sets and Lindenbaum's Lemma on an explicit infinite theory, and the second unleashes the Compactness Theorem to prove a landmark theorem of infinite graph theory!

> [!example] Example: Maximal Consistent Extensions of an Infinite Implication Chain
> Consider the infinite set of propositional formulas
> $$
> \Gamma := \{P_n \to P_{n+1} : n \in \mathbb{N}\} \cup \{\neg P_5\}.
> $$
> 1. Prove that $\Gamma$ is consistent.
> 2. Determine exactly which atomic formulas $P_n$ and negated atoms $\neg P_n$ are derivable from $\Gamma$.
> 3. Classify *all* maximal consistent sets $\Delta \supseteq \Gamma$, and explain how Lindenbaum's construction selects one depending on the chosen enumeration of $\mathrm{Form}_{\mathrm{prop}}$.

**Solution:**
1. To prove $\Gamma$ is consistent, Soundness gives the cleanest possible method: simply exhibit a valuation satisfying $\Gamma$! Define $v_{\infty}(P_n) := 0$ for all $n \in \mathbb{N}$. Then $\overline{v_{\infty}}(P_n \to P_{n+1}) = \max(1 - 0, 0) = 1$ for every $n \in \mathbb{N}$, and $\overline{v_{\infty}}(\neg P_5) = 1 - 0 = 1$. Hence $v_{\infty} \models \Gamma$. If $\Gamma$ were inconsistent ($\Gamma \vdash \bot$), Soundness would force $\overline{v_{\infty}}(\bot) = 1$, impossible. Thus $\Gamma$ is consistent.

2. Let $v \in \mathcal{V}$ be *any* valuation satisfying $\Gamma$.
   - Since $v \models \neg P_5$, we have $v(P_5) = 0$.
   - Whenever $v(P_{n+1}) = 0$, the premise $v \models P_n \to P_{n+1}$ forces $v(P_n) = 0$. By backward induction from $n = 4$ down to $0$, every model $v$ of $\Gamma$ satisfies
     $$
     v(P_0) = v(P_1) = v(P_2) = v(P_3) = v(P_4) = v(P_5) = 0.
     $$
     Hence $\Gamma \models \neg P_n$ for all $n \in \{0, 1, 2, 3, 4, 5\}$, and by Completeness (or directly via five applications of Contraposition in $\mathcal{H}_0$), $\Gamma \vdash \neg P_n$ for $0 \le n \le 5$.
   - For $n \ge 6$, define for each $m \in \{6, 7, 8, \dots\}$ the threshold valuation
     $$
     v_m(P_n) :=
     \begin{cases}
     0 & \text{if } n < m, \\
     1 & \text{if } n \ge m.
     \end{cases}
     $$
     Check $v_m \models \Gamma$: since $m \ge 6$, $v_m(P_5) = 0$; and for every $n \in \mathbb{N}$, $v_m(P_n) \le v_m(P_{n+1})$, so $\overline{v_m}(P_n \to P_{n+1}) = 1$.
   - Now for any $n \ge 6$, $v_{\infty}$ satisfies $\Gamma$ with $v_{\infty}(P_n) = 0$ (so $\Gamma \not\models P_n$, hence $\Gamma \nvdash P_n$), whereas $v_6$ satisfies $\Gamma$ with $v_6(P_n) = 1$ (so $\Gamma \not\models \neg P_n$, hence $\Gamma \nvdash \neg P_n$). Thus the *only* atoms or negated atoms derivable from $\Gamma$ are $\neg P_0, \neg P_1, \dots, \neg P_5$.

3. Conversely, let $v$ be *any* model of $\Gamma$. If $v(P_n) = 0$ for all $n \in \mathbb{N}$, then $v = v_{\infty}$. Otherwise, the nonempty set $\{n \in \mathbb{N} : v(P_n) = 1\}$ has a least element $m$ (necessarily $m \ge 6$ since $v(P_0) = \cdots = v(P_5) = 0$). By induction on $k \ge m$, since $v(P_k \to P_{k+1}) = 1$, having $v(P_m) = 1$ forces $v(P_k) = 1$ for all $k \ge m$. Thus $v = v_m$!

   Because $\Delta \mapsto v_{\Delta}$ and $v \mapsto \mathrm{Th}(v)$ are mutually inverse bijections between maximal consistent sets and valuations, the maximal consistent extensions of $\Gamma$ are in exact bijection with the models of $\Gamma$: there are countably infinitely many of them, namely
   $$
   \Delta_{\infty} := \mathrm{Th}(v_{\infty}) \qquad \text{and} \qquad \Delta_m := \mathrm{Th}(v_m) \quad \text{for every } m \ge 6.
   $$
   Look at how Lindenbaum's enumeration picks among them: if the enumeration lists $P_6$ before $\neg P_6$, then $\Gamma \cup \{P_6\}$ is consistent, so $P_6$ enters $\Delta$, immediately locking in $P_7, P_8, \dots$ and forcing $\Delta = \Delta_6$. If instead $\neg P_6, \neg P_7, \dots$ appear before $P_6, P_7, \dots$, Lindenbaum can steer the construction into $\Delta_m$ (for any $m \ge 6$) or into $\Delta_{\infty}$ (for example, if $\neg P_n$ always precedes $P_n$ and every $P_k \to \dots$ formula that would force some $P_m$ true)! $\blacksquare$

> [!figure] Figure Placeholder: Figure 1.5 - Classification of Maximal Consistent Extensions of $\Gamma = \{P_n \to P_{n+1}\} \cup \{\neg P_5\}$
> *Schematic implication chain and truth-value matrix showing contraposition forcing $P_0, \dots, P_5$ to $0$, the stepped $0\mid 1$ boundary across $\Delta_6, \Delta_7, \dots$, and the all-zero limit extension $\Delta_{\infty}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch01 - Propositional Logic/fig_1_5_implication_chain_mcs/fig_1_5_implication_chain_mcs.webp`

> [!example] Example: The De Bruijn–Erdős Theorem for Countable Infinite Graphs
> Recall that a (simple, undirected) **graph** $G = (V, E)$ consists of a vertex set $V$ and a set $E$ of unordered pairs $\{u, w\}$ of distinct vertices (edges). Given $k \in \mathbb{N}^+$, a **proper $k$-coloring** of $G$ is a function $c: V \to \{1, \dots, k\}$ such that $c(u) \neq c(w)$ whenever $\{u, w\} \in E$. A graph is **$k$-colorable** if it admits a proper $k$-coloring.
>
> Use the Compactness Theorem for propositional logic to prove the **De Bruijn–Erdős Theorem (1951)** for countable graphs: *a graph $G = (V, E)$ with countably infinite vertex set $V$ is $k$-colorable if and only if every finite induced subgraph of $G$ is $k$-colorable.*

**Solution:**
The ($\Rightarrow$) direction is immediate: if $c: V \to \{1, \dots, k\}$ is a proper $k$-coloring of $G$, then restricting $c$ to any finite subset $V_0 \subseteq V$ yields a proper $k$-coloring of the finite induced subgraph $G[V_0]$.

For the nontrivial ($\Leftarrow$) direction, assume every finite induced subgraph of $G$ is $k$-colorable. Because $V$ is countably infinite, we may enumerate $V = \{u_0, u_1, u_2, \dots\}$. Notice that $V \times \{1, \dots, k\}$ is also countably infinite, so we may assign a distinct propositional variable $P_{u, i} \in \mathrm{Prop}$ to each pair $(u, i) \in V \times \{1, \dots, k\}$ via the explicit bijection
$$
P_{u_m, i} := P_{km + (i - 1)} \qquad (m \in \mathbb{N},\; i \in \{1, \dots, k\}).
$$
Intuitively, $P_{u, i}$ encodes the statement *"vertex $u$ is assigned color $i$."*

Define the infinite set of propositional formulas $\Gamma_G := \Gamma_{\mathrm{exist}} \cup \Gamma_{\mathrm{uniq}} \cup \Gamma_{\mathrm{edge}}$ encoding all constraints of a proper $k$-coloring:
1. (**At least one color per vertex**) For each $u \in V$:
   $$
   A_u :\equiv P_{u, 1} \lor P_{u, 2} \lor \cdots \lor P_{u, k} \;\in\; \Gamma_{\mathrm{exist}}.
   $$
2. (**At most one color per vertex**) For each $u \in V$ and all $1 \le i < j \le k$:
   $$
   B_{u, i, j} :\equiv \neg(P_{u, i} \land P_{u, j}) \;\in\; \Gamma_{\mathrm{uniq}}.
   $$
3. (**Adjacent vertices receive distinct colors**) For each edge $\{u, w\} \in E$ and each $i \in \{1, \dots, k\}$:
   $$
   C_{u, w, i} :\equiv \neg(P_{u, i} \land P_{w, i}) \;\in\; \Gamma_{\mathrm{edge}}.
   $$

First, let us check that **$\Gamma_G$ is satisfiable if and only if $G$ is $k$-colorable**. Indeed, suppose $v \in \mathcal{V}$ satisfies $\Gamma_G$. For each vertex $u \in V$, $v \models A_u$ guarantees that there is at least one $i \in \{1, \dots, k\}$ with $v(P_{u, i}) = 1$, while $v \models B_{u, i, j}$ for all $i < j$ guarantees that at most one such $i$ exists. Thus we obtain a well-defined function $c: V \to \{1, \dots, k\}$ by letting $c(u)$ be the unique $i$ with $v(P_{u, i}) = 1$. For any edge $\{u, w\} \in E$ and any $i \in \{1, \dots, k\}$, $v \models C_{u, w, i}$ prevents $v(P_{u, i}) = v(P_{w, i}) = 1$, meaning $c(u) \neq c(w)$. Hence $c$ is a proper $k$-coloring of $G$!

Now we show that **every finite subset $\Gamma_0 \subseteq \Gamma_G$ is satisfiable**. Let $\Gamma_0 \subseteq \Gamma_G$ be finite. Since each formula in $\Gamma_0$ is a finite string, only finitely many propositional variables appear across all formulas in $\Gamma_0$, and hence only finitely many vertices $V_0 \subseteq V$ are referenced by the indices of variables occurring in $\Gamma_0$. Consider the finite induced subgraph $G[V_0] = (V_0, E_0)$, where $E_0 = \{\{u, w\} \in E : u, w \in V_0\}$. By hypothesis, $G[V_0]$ admits a proper $k$-coloring $c_0: V_0 \to \{1, \dots, k\}$. Define a valuation $v_0: \mathrm{Prop} \to \{0, 1\}$ by
$$
v_0(P_{u, i}) :=
\begin{cases}
1 & \text{if } u \in V_0 \text{ and } c_0(u) = i, \\
0 & \text{otherwise}.
\end{cases}
$$
Let us verify $v_0 \models \Gamma_0$:
- If $A_u \in \Gamma_0$, then $u \in V_0$, so $i := c_0(u) \in \{1, \dots, k\}$ gives $v_0(P_{u, i}) = 1$, whence $v_0 \models A_u$.
- If $B_{u, i, j} \in \Gamma_0$ ($i < j$), then $u \in V_0$, and since $c_0(u)$ takes a single value, at least one of $v_0(P_{u, i})$ or $v_0(P_{u, j})$ is $0$, whence $v_0 \models B_{u, i, j}$.
- If $C_{u, w, i} \in \Gamma_0$, then $u, w \in V_0$ and $\{u, w\} \in E_0$; because $c_0$ is a proper coloring, $c_0(u) \neq c_0(w)$, so we cannot have $v_0(P_{u, i}) = v_0(P_{w, i}) = 1$, whence $v_0 \models C_{u, w, i}$.

Thus every finite subset $\Gamma_0 \subseteq \Gamma_G$ is satisfiable. By the **Compactness Theorem** (Theorem 1.4.9), the entire infinite set $\Gamma_G$ is satisfiable, and as shown above, any satisfying valuation $v \models \Gamma_G$ yields a proper $k$-coloring of the entire infinite graph $G$! (Note also how you can drop the uniqueness constraints $\Gamma_{\mathrm{uniq}}$ and simply pick the *least* $i$ with $v(P_{u, i}) = 1$, though including $\Gamma_{\mathrm{uniq}}$ makes the correspondence a clean bijection.) $\blacksquare$

Pause for a second: notice how astonishing that proof is! Finite graph colorings on larger and larger finite pieces $G[V_0]$ do *not* have to agree with each other—coloring $V_0 \cup \{w\}$ might force you to completely recolor $V_0$! Yet Compactness effortlessly stitches together a globally coherent coloring of the entire infinite graph. (And using the uncountable version of Compactness via Zorn's Lemma in Chapter 6, the exact same proof extends De Bruijn–Erdős to graphs of *arbitrary* infinite cardinality!)

## 1.4 Exercises

### Problem 1.4.1: Purely Semantic Proof of Compactness via König's Infinity Lemma

> [!abstract] Problem Statement
> Prove the Compactness Theorem for countable propositional logic ($\mathrm{Prop} = \{P_0, P_1, \dots\}$) *purely semantically*, without invoking $\mathcal{H}_0$, Lindenbaum's Lemma, or Completeness, by following this tree construction:
> 1. **König's Lemma for Binary Trees:** Let $T \subseteq \bigcup_{n \in \mathbb{N}} \{0, 1\}^n$ be a nonempty set of finite binary strings closed under taking prefixes (if $\sigma \in T$ and $\tau$ is an initial segment of $\sigma$, then $\tau \in T$). Prove directly by mathematical induction (with no Axiom of Choice) that if $T$ is infinite, then there exists an infinite binary sequence $v \in \{0, 1\}^{\mathbb{N}}$ such that for every $n \in \mathbb{N}$, the finite restriction $(v(0), v(1), \dots, v(n-1))$ belongs to $T$.
> 2. Now let $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ be a set of formulas such that every finite subset of $\Gamma$ is satisfiable. For each $n \in \mathbb{N}$, define $\Gamma_n := \{\gamma \in \Gamma : \mathrm{Var}(\gamma) \subseteq \{P_0, \dots, P_{n-1}\}\}$ (with $\Gamma_0 = \emptyset$), and let $T_{\Gamma}$ be the set of all finite tuples $\sigma = (a_0, \dots, a_{n-1}) \in \{0, 1\}^n$ ($n \in \mathbb{N}$) such that every valuation extending $\sigma$ satisfies $\Gamma_n$. Prove that $T_{\Gamma}$ is an infinite prefix-closed binary tree, and prove that any infinite branch $v \in \{0, 1\}^{\mathbb{N}}$ of $T_{\Gamma}$ determines a truth valuation satisfying $\Gamma$.

### Problem 1.4.2: Order Extension Principle (Szpilrajn's Theorem for Countable Posets)

> [!abstract] Problem Statement
> Let $(A, \preceq)$ be a countably infinite **partially ordered set** (that is, $\preceq$ is reflexive, antisymmetric, and transitive on $A$).
> 1. Prove that every *finite* partially ordered set $(A_0, \preceq_0)$ admits a **linear (total) extension** $\le_0$ (a reflexive, antisymmetric, transitive, and total relation on $A_0$ such that $a \preceq_0 b \implies a \le_0 b$ for all $a, b \in A_0$).
> 2. Using propositional variables $P_{a, b}$ indexed by $A \times A$ and the Compactness Theorem, prove **Szpilrajn's Theorem** for countable posets: there exists a total order $\le$ on $A$ extending $\preceq$.

### Problem 1.4.3: Topological Compactness and Finite Axiomatizability in Cantor Space

> [!abstract] Problem Statement
> Equip the space of truth valuations $\mathcal{V} = \{0, 1\}^{\mathbb{N}}$ with the **product topology** generated by the subbasic open sets
> $$
> U_{n, \epsilon} := \{v \in \mathcal{V} : v(P_n) = \epsilon\} \qquad (n \in \mathbb{N},\; \epsilon \in \{0, 1\}).
> $$
> For any set $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$, define its **model class** $\mathrm{Mod}(\Gamma) := \{v \in \mathcal{V} : v \models \Gamma\}$.
> 1. Prove that for every single formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, the set $\mathrm{Mod}(\{\varphi\})$ is **clopen** (both closed and open) in $\mathcal{V}$, and deduce that $\mathrm{Mod}(\Gamma)$ is closed for every $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$.
> 2. Prove that the Compactness Theorem for propositional logic is logically equivalent to the topological compactness of $\mathcal{V}$ (every family of closed subsets of $\mathcal{V}$ with the finite intersection property has nonempty intersection).
> 3. Call $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$ **finitely axiomatizable** if there exists a finite set $\Gamma_0 \subseteq \mathrm{Form}_{\mathrm{prop}}$ such that $\mathrm{Mod}(\Gamma) = \mathrm{Mod}(\Gamma_0)$. Prove that $\Gamma$ is finitely axiomatizable **if and only if** $\mathrm{Mod}(\Gamma)$ is clopen in $\mathcal{V}$.

### Problem 1.4.4: Non-Finitely Axiomatizable Sets of Formulas

> [!abstract] Problem Statement
> Let $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$.
> 1. Prove that $\Gamma$ is finitely axiomatizable (as defined in Problem 1.4.3) if and only if there exists a finite subset $\Gamma_0 \subseteq \Gamma$ such that $\Gamma_0 \models \gamma$ for every $\gamma \in \Gamma$. (Notice that $\Gamma_0$ is required to be a subset of $\Gamma$ itself, even though the definition of finite axiomatizability allows *any* finite set of formulas!)
> 2. Use part (1) to prove that neither $\Gamma_1 := \{P_n : n \in \mathbb{N}\}$ nor $\Gamma_2 := \{P_n \to P_{n+1} : n \in \mathbb{N}\}$ is finitely axiomatizable.

### Problem 1.4.5: Equivalence of Syntactic Consistency, Semantic Consistency, and Complete Theories

> [!abstract] Problem Statement
> For any set $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$, define its **deductive closure** $\mathrm{Cn}(\Gamma) := \{\varphi \in \mathrm{Form}_{\mathrm{prop}} : \Gamma \vdash \varphi\}$. Call $\Gamma$ **deductively complete** if $\Gamma$ is consistent and for every $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, either $\Gamma \vdash \varphi$ or $\Gamma \vdash \neg \varphi$.
> 1. Prove that $\Gamma$ is syntactically consistent ($\Gamma \nvdash \bot$) if and only if $\Gamma$ is satisfiable.
> 2. Prove that for a consistent set $\Gamma \subseteq \mathrm{Form}_{\mathrm{prop}}$, the following three conditions are equivalent:
>    - $\Gamma$ is deductively complete;
>    - $\mathrm{Cn}(\Gamma)$ is a maximal consistent set;
>    - $\Gamma$ has a *unique* satisfying truth valuation $v \in \mathcal{V}$.

### Problem 1.4.6: Infinite Tiling of the Integer Plane (Wang Tiles)

> [!abstract] Problem Statement
> A **Wang tile** is a unit square whose four edges (North, South, East, West) are each assigned a color from a finite palette $C$. Given a finite set of tile types $\mathcal{T} = \{T_1, \dots, T_m\}$ (with an unlimited supply of translated copies of each type, and no rotations or reflections allowed), a **valid tiling** of a subset $R \subseteq \mathbb{Z}^2$ is a function $f: R \to \mathcal{T}$ such that:
> - whenever $(x, y), (x + 1, y) \in R$, the East color of $f(x, y)$ equals the West color of $f(x + 1, y)$;
> - whenever $(x, y), (x, y + 1) \in R$, the North color of $f(x, y)$ equals the South color of $f(x, y + 1)$.
>
> Use the Compactness Theorem to prove that if every finite $n \times n$ square $\{0, 1, \dots, n - 1\}^2$ ($n \in \mathbb{N}^+$) admits a valid tiling by $\mathcal{T}$, then the entire integer plane $\mathbb{Z}^2$ admits a valid tiling by $\mathcal{T}$.

---

# Skeleton Index

## 1.1 Formal Languages and Propositional Syntax

### Object Language, Metalanguage, and Alphabet
- Distinguish between the object language $\mathcal{L}_{\mathrm{prop}}$ and the metalanguage, including the distinction between propositional variables and metavariables.
- Define the propositional alphabet $\Sigma$, the set of finite strings $\Sigma^*$, and string length.
- Explain why $\mathcal{L}_{\mathrm{prop}}$ restricts its primitive connectives to negation and the conditional, and state the metalinguistic abbreviations defining disjunction, conjunction, and the biconditional.

### Inductive Definition of Propositional Formulas
- State both the bottom-up (recursive generation) definition and the top-down (intersection) definition of $\mathrm{Form}_{\mathrm{prop}}$.
- State and prove Proposition 1.1.1 (Equivalence of Bottom-Up and Top-Down Definitions).

### Structural Induction
- State and prove Theorem 1.1.2 (Principle of Structural Induction).
- State and prove Lemma 1.1.3 (Generation Decomposition Lemma).

### The Unique Readability Theorem
- Explain why parentheses are necessary in propositional syntax, and define the parenthesis-balance function and proper initial segments.
- State and prove Lemma 1.1.4 (Parenthesis-Balancing Lemma).
- State and prove Lemma 1.1.5 (Prefix-Free Lemma).
- State and prove Theorem 1.1.6 (Unique Readability Theorem).

### Structural Recursion and Parse Trees
- Explain why Unique Readability is required to justify recursive definitions on $\mathrm{Form}_{\mathrm{prop}}$.
- State and prove Theorem 1.1.7 (Structural Recursion Theorem).
- Define recursively the set of variables $\mathrm{Var}(\varphi)$, the set of subformulas $\mathrm{Sub}(\varphi)$, the logical complexity $c(\varphi)$, and the parse tree of a formula, and explain why unambiguous parsing is essential for Gödel numbering.
- **Worked Example (Proving a Syntactic Invariant by Structural Induction):** For any formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$, let $a(\varphi)$ denote the total number of occurrences of propositional variables in $\varphi$, and let $c_{\to}(\varphi)$ denote the total number of occurrences of $\to$ in $\varphi$ (counting multiplicity). (1) Define $a$ and $c_{\to}$ formally via Structural Recursion. (2) Prove that $a(\varphi) = c_{\to}(\varphi) + 1$ for every $\varphi \in \mathrm{Form}_{\mathrm{prop}}$. (3) Determine whether the number of occurrences of $\neg$ can be deduced from $a(\varphi)$ and $c_{\to}(\varphi)$, and justify your answer.
- **Worked Example (Parenthesis-Balancing Diagnostics and Locating the Main Connective):** Let $b(s) := L(s) - R(s)$ denote the parenthesis balance of a string $s \in \Sigma^*$, and consider the two strings $s_1 := ((P_0 \to \neg P_1) \to (\neg(P_2 \to P_0) \to P_1))$ and $s_2 := ((P_0 \to P_1) \to \neg P_2 \to P_0)$ over $\Sigma$. (1) Prove that for every formula $\varphi \in \mathrm{Form}_{\mathrm{prop}}$ and every decomposition $\varphi = u \to w$, we have $b(u) \ge 1$. (2) Deduce that in any conditional formula $\varphi = (\psi \to \chi)$, the main occurrence of $\to$ is the unique occurrence of $\to$ whose preceding prefix has parenthesis balance exactly $1$. (3) Use this criterion to determine whether $s_1$ and $s_2$ belong to $\mathrm{Form}_{\mathrm{prop}}$, and for any valid formula, identify its immediate subformulas and complete parse tree structure.
- Complete Problems 1.1.1–1.1.6 in Section 1.1 Exercises.

## 1.2 Semantics, Truth Valuations, and Logical Consequence

### Truth Valuations and Their Unique Extension
- Define truth valuations on $\mathrm{Prop}$, and state and prove Theorem 1.2.1 (Unique Extension of Truth Valuations).
- State and prove Proposition 1.2.2 (Derived Semantics of Abbreviations).
- State and prove Lemma 1.2.3 (Coincidence Lemma), and explain why it justifies finite truth tables.

### Tautologies, Satisfiability, Logical Equivalence, and Semantic Entailment
- Define satisfaction of a formula and of a set of formulas, tautology, satisfiability, contradiction, logical equivalence, and semantic entailment.
- Contrast object-language connectives against metalanguage semantic relations.
- State and prove Proposition 1.2.4 (Substitution of Equivalents).
- State and prove Theorem 1.2.5 (Semantic Deduction Theorem) together with its unsatisfiability corollary.

### Boolean Functions, Disjunctive Normal Form, and Conjunctive Normal Form
- Define the $n$-ary Boolean function induced by a formula, iterated conjunctions and disjunctions, literals, fundamental conjunctions, fundamental disjunctions, DNF, and CNF.
- State and prove Theorem 1.2.6 (DNF and CNF Representation Theorem) and Corollary 1.2.7 (Normal Form Equivalence).

### Functional Completeness and Algebraic Invariants
- Define functional completeness for a set of truth-functional connectives, and define the Sheffer stroke.
- Determine whether each of $\{\neg, \land, \lor\}$, $\{\neg, \to\}$, and $\{\uparrow\}$ is functionally complete, and prove your answers (Theorem 1.2.8).
- Explain the general strategy for proving that a set of connectives is functionally incomplete.
- Determine whether $\{\land, \lor, \to\}$ is functionally complete, and prove your answer (Theorem 1.2.9).
- Determine whether $\{\neg, \leftrightarrow\}$ is functionally complete, and prove your answer (Theorem 1.2.10).
- Identify the five maximal classes of Boolean functions appearing in Post's classification of functional completeness.
- **Worked Example (DNF, CNF, and Primitive Representation of the 3-Variable Majority Function):** Let $M: \{0, 1\}^3 \to \{0, 1\}$ be the $3$-variable majority function, defined by $M(x_1, x_2, x_3) = 1$ if and only if at least two of $x_1, x_2, x_3$ equal $1$. (1) Construct the canonical DNF formula $\varphi_{\mathrm{DNF}}$ and canonical CNF formula $\varphi_{\mathrm{CNF}}$ for $M$ in the variables $P_1, P_2, P_3$. (2) Simplify $\varphi_{\mathrm{DNF}}$ into a short equivalent DNF with only $3$ cubes of length $2$, and verify the equivalence semantically. (3) Express $M$ using only the primitive connectives $\{\neg, \to\}$.
- **Worked Example (Semantic Deduction, Peirce's Law, and Non-Associativity of $\to$):** (1) Prove that $\models ((P_0 \to P_1) \to P_0) \to P_0$ using the Semantic Deduction Theorem and case analysis without a full truth table. (2) Prove that $((P_0 \to P_1) \to P_2) \not\equiv (P_0 \to (P_1 \to P_2))$, and characterize all valuations on which these two formulas disagree.
- Complete Problems 1.2.1–1.2.6 in Section 1.2 Exercises.

## 1.3 Hilbert Deduction Systems and the Deduction Theorem

### The Hilbert System $\mathcal{H}_0$ and Formal Derivations
- State the three axiom schemes and sole inference rule of the Hilbert system $\mathcal{H}_0$, and explain why axiom schemes rather than finitely many individual formulas are used.
- Define a formal derivation from a set of premises $\Gamma$, syntactic derivability $\Gamma \vdash \varphi$, and a theorem of $\mathcal{H}_0$.
- State and prove Proposition 1.3.1 (Structural Properties of $\vdash$).

### A First Raw Hilbert Proof: The Identity Law
- State and prove Lemma 1.3.2 (Identity Law) directly from the axioms and rule of $\mathcal{H}_0$.

### The Deduction Theorem
- State and prove Theorem 1.3.3 (Deduction Theorem for $\mathcal{H}_0$), explaining the role played by the logical axioms in the induction.

### Core Derived Proof Tools in $\mathcal{H}_0$
- State and prove Proposition 1.3.4 (Hypothetical Syllogism and Ex Falso Quodlibet).
- State and prove Proposition 1.3.5 (Double Negation Elimination, Double Negation Introduction, and Contraposition).
- State and prove Theorem 1.3.6 (Proof by Contradiction / Reductio ad Absurdum and Clavius's Law).
- State and prove Proposition 1.3.7 (Law of Excluded Middle, Conjunction Introduction and Elimination, Double Negation Equivalence, and Proof by Cases).
- **Worked Example (Permuting Antecedents—With and Without the Deduction Theorem):** Prove $\vdash (\varphi \to (\psi \to \chi)) \to (\psi \to (\varphi \to \chi))$ in $\mathcal{H}_0$. First give a concise proof using the Deduction Theorem, and then explicitly unwind the innermost application of the Deduction Theorem into a raw Hilbert derivation of $\{\varphi \to (\psi \to \chi),\, \psi\} \vdash \varphi \to \chi$ using only the axioms and Modus Ponens.
- **Worked Example (Syntactic Equivalences for Implication and Negated Implication):** Using only $\mathcal{H}_0$ and the derived syntactic rules of Section 1.3, prove that for all formulas $\varphi, \psi \in \mathrm{Form}_{\mathrm{prop}}$: (1) $\vdash (\varphi \to \psi) \leftrightarrow (\neg \varphi \lor \psi)$; (2) $\vdash \neg(\varphi \to \psi) \leftrightarrow (\varphi \land \neg \psi)$.
- Complete Problems 1.3.1–1.3.6 in Section 1.3 Exercises.

## 1.4 Soundness, Completeness, and Compactness

### The Soundness Theorem
- State and prove Theorem 1.4.1 (Soundness Theorem for $\mathcal{H}_0$).
- Define the canonical syntactic falsum $\bot$, and state and prove Corollary 1.4.2 (Consistency of $\mathcal{H}_0$).

### Syntactic Consistency and Maximal Consistent Sets
- Define syntactic consistency and inconsistency for a set of formulas.
- State and prove Proposition 1.4.3 (Equivalent Characterizations of Consistency).
- State and prove Lemma 1.4.4 (Consistency and Negation Criterion).
- Define a maximal consistent set, and state and prove Lemma 1.4.5 (Fundamental Properties of Maximal Consistent Sets).

### Lindenbaum's Lemma
- Explain why $\mathrm{Form}_{\mathrm{prop}}$ is countable, and state and prove Lemma 1.4.6 (Lindenbaum's Lemma).
- Explain how Lindenbaum's Lemma generalizes when the propositional alphabet is uncountable.

### The Model Existence and Completeness Theorems
- State and prove Theorem 1.4.7 (Model Existence Theorem), including the canonical valuation and Truth Lemma.
- Establish the canonical bijection between maximal consistent sets and truth valuations.
- State and prove Theorem 1.4.8 (Completeness Theorem for Propositional Logic).

### The Compactness Theorem and Infinite Mathematics
- State and prove Theorem 1.4.9 (Compactness Theorem for Propositional Logic) and Corollary 1.4.10 (Entailment Form of Compactness).
- **Worked Example (Maximal Consistent Extensions of an Infinite Implication Chain):** Consider the infinite set of propositional formulas $\Gamma := \{P_n \to P_{n+1} : n \in \mathbb{N}\} \cup \{\neg P_5\}$. (1) Prove that $\Gamma$ is consistent. (2) Determine exactly which atomic formulas $P_n$ and negated atoms $\neg P_n$ are derivable from $\Gamma$. (3) Classify all maximal consistent sets $\Delta \supseteq \Gamma$, and explain how Lindenbaum's construction selects one depending on the chosen enumeration of $\mathrm{Form}_{\mathrm{prop}}$.
- **Worked Example (The De Bruijn–Erdős Theorem for Countable Infinite Graphs):** Given $k \in \mathbb{N}^+$ and a simple undirected graph $G = (V, E)$ with countably infinite vertex set $V$, use the Compactness Theorem for propositional logic to prove that $G$ is $k$-colorable if and only if every finite induced subgraph of $G$ is $k$-colorable.
- Complete Problems 1.4.1–1.4.6 in Section 1.4 Exercises.
