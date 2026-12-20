# Chapter 2: First-Order Logic

In Chapter 1, propositional logic gave us our first glimpse of the grand architecture of mathematical logic: a sharp separation between *syntax* (strings and formal derivations) and *semantics* (truth valuations and entailment), bridged by the twin pillars of Soundness and Completeness. Yet propositional logic treats mathematical statements as indivisible black boxes—atoms like $p$ and $q$ whose internal anatomy is completely invisible. As soon as we wish to talk about *objects*, *functions*, *relations*, *equality*, and *quantification* ("for every $\varepsilon > 0$, there exists $\delta > 0$..."), propositional logic runs out of expressive power.

**First-order logic** (often abbreviated **FOL**) opens those black boxes. It is the universal formal language of modern mathematics—rich enough to express essentially all mathematical reasoning, yet disciplined enough to retain a complete deductive calculus. Throughout the rest of this book, first-order logic will serve as our exact formal engine: in **Chapter 3**, we will state the axioms of Zermelo–Fraenkel Set Theory ($\mathsf{ZFC}$) inside the astonishingly minimalist first-order language $\mathcal{L}_{\in} = \{\in\}$; in **Chapter 12**, we will formalize arithmetic ($\mathsf{Q}$ and $\mathsf{PA}$) inside $\mathcal{L}_A = \{0, S, +, \cdot, <\}$; and in **Chapter 15**, the precise machinery of syntax, semantics, and provability built here will power Gödel's Incompleteness Theorems and Tarski's Undefinability of Truth. In this chapter, we construct first-order syntax (Section 2.1), Tarski's definition of truth (Section 2.2), our Hilbert deductive system $\mathcal{H}_1$ and its Soundness Theorem (Section 2.3), Gödel's Completeness Theorem via Leon Henkin's celebrated witness construction (Section 2.4), and finally the Compactness and Löwenheim–Skolem theorems—which reveal both the dazzling power and the fundamental expressive boundaries of first-order logic (Section 2.5).

---

# 2.1 First-Order Languages, Terms, and Formulas

## Why Propositional Logic Is Not Enough

Consider one of the most routine arguments in real analysis:

> Every continuous function on $[0, 1]$ is bounded. The sine function is continuous on $[0, 1]$. Therefore, the sine function is bounded.

This deduction is unmistakably valid, yet if we try to capture it in propositional logic, the best we can write is "$p$, $q$, therefore $r$"—an invalid propositional inference! The validity of the argument depends on the internal grammatical link between the universal quantifier *every*, the predicate *is continuous on $[0, 1]$*, the predicate *is bounded*, and the specific object *the sine function*. Even more dramatically, think of the $\varepsilon$-$\delta$ definition of continuity, the group axioms, or the Axiom of Extensionality in set theory. None of these can even be *stated*, let alone analyzed rigorously, without variables ranging over elements of a mathematical universe, symbols for operations and relations, equality, and quantifiers.

First-order logic supplies exactly these ingredients—and deliberately stops there. The adjective **first-order** means that our quantifiers $\forall x$ and $\exists x$ range only over *individual objects* in our domain of discourse (numbers, group elements, points, sets), never over arbitrary subsets or predicates of that domain (that would be *second-order logic*, which sacrifices Completeness and Compactness, as we will appreciate by Section 2.5). Remarkably, once we adopt set theory in Chapter 3, subsets themselves become individual objects in the universe of sets, allowing first-order logic to shoulder all of mathematics without surrendering its metamathematical perfection.

## First-Order Signatures and Alphabets

Every first-order language shares a fixed core of **logical symbols**, augmented by a customizable **signature** of **non-logical symbols** tailored to the mathematical subject at hand.

> [!abstract] Definition: First-Order Language and Signature
> The **logical symbols** common to all first-order languages consist of:
> 1. A countably infinite set of **variables** $\mathrm{Var} = \{v_0, v_1, v_2, \dots\}$ (in practice, we use letters such as $x, y, z, w, x_1, y_1, \dots$ to denote variables).
> 2. The primitive **propositional connectives** $\neg$ (negation) and $\to$ (implication).
> 3. The **universal quantifier** $\forall$.
> 4. The binary **equality symbol** $=$.
> 5. **Punctuation symbols**: left parenthesis $($, right parenthesis $)$, and comma $,$.
>
> A **first-order signature** (or **first-order language**) is a quadruple $\mathcal{L} = (\mathcal{C}, \mathcal{F}, \mathcal{R}, \mathrm{ar})$, where $\mathcal{C}$, $\mathcal{F}$, and $\mathcal{R}$ are pairwise disjoint sets—all disjoint from the logical symbols—consisting respectively of:
> - **constant symbols** $c \in \mathcal{C}$,
> - **function symbols** $f \in \mathcal{F}$,
> - **relation** (or **predicate**) **symbols** $R \in \mathcal{R}$,
>
> together with an **arity function** $\mathrm{ar}: \mathcal{F} \cup \mathcal{R} \to \mathbb{N}^+ = \{1, 2, 3, \dots\}$ assigning to each function or relation symbol a positive integer indicating how many arguments it takes.

We define the **cardinality** of $\mathcal{L}$ to be $|\mathcal{L}| := |\mathcal{C} \cup \mathcal{F} \cup \mathcal{R}|$, and we call $\mathcal{L}$ **countable** if $\mathcal{C} \cup \mathcal{F} \cup \mathcal{R}$ is finite or countably infinite. Notice that $\mathcal{C}$, $\mathcal{F}$, and $\mathcal{R}$ are each permitted to be empty! When all three are empty ($\mathcal{L} = \emptyset$), we obtain the **pure language of equality**, which can still make surprisingly rich claims about the size of a domain.

Before writing down grammatical rules, let us preview the concrete signatures that will accompany us across this entire textbook:

- **The Language of Set Theory**: $\mathcal{L}_{\in} = \{\in\}$, where $\mathcal{C} = \emptyset$, $\mathcal{F} = \emptyset$, and $\mathcal{R} = \{\in\}$ with $\mathrm{ar}(\in) = 2$. Every object of modern mathematics will be built inside this single-symbol signature in Chapters 3–11.
- **The Language of Formal Arithmetic**: $\mathcal{L}_A = \{0, S, +, \cdot, <\}$, where $\mathcal{C} = \{0\}$, $\mathcal{F} = \{S, +, \cdot\}$ with $\mathrm{ar}(S) = 1$ and $\mathrm{ar}(+) = \mathrm{ar}(\cdot) = 2$, and $\mathcal{R} = \{<\}$ with $\mathrm{ar}(<) = 2$. This is the home of Robinson Arithmetic $\mathsf{Q}$, Peano Arithmetic $\mathsf{PA}$, and Gödel's Incompleteness Theorems in Chapters 12–15.
- **The Language of Groups**: $\mathcal{L}_{\mathrm{grp}} = \{e, \cdot, {}^{-1}\}$, with constant $e$, binary function $\cdot$, and unary function ${}^{-1}$.
- **The Language of Ordered Fields**: $\mathcal{L}_{\mathrm{of}} = \{0, 1, +, -, \cdot, <\}$, with constants $0, 1$, unary function $-$, binary functions $+, \cdot$, and binary relation $<$.
- **The Language of Graphs**: $\mathcal{L}_{\mathrm{graph}} = \{E\}$, with a single binary relation symbol $E$ (representing adjacency).

Notice a vital distinction right away: inside $\mathcal{L}_A$, the symbols $0, S, +, \cdot, <$ are at this stage *purely formal marks on paper*. They do not yet mean the number zero, addition, or "less than"—they acquire meaning only when we interpret them in a structure in Section 2.2. Keeping syntax rigorously separate from semantics is what prevents circularity and makes metamathematics possible.

## Terms and Formulas

Every mathematical statement has two grammatical layers: **noun phrases** that name objects (like $x + S(0)$ or $(a \cdot b)^{-1}$), and **declarative sentences** that make assertions about those objects (like $x < y$ or $\forall x \, (x \cdot e = x)$). In first-order logic, these two syntactic categories are called **terms** and **formulas**.

> [!abstract] Definition: $\mathcal{L}$-Terms
> Given a signature $\mathcal{L} = (\mathcal{C}, \mathcal{F}, \mathcal{R}, \mathrm{ar})$, the set $\mathrm{Term}_{\mathcal{L}}$ of **$\mathcal{L}$-terms** is the smallest set of finite strings over the alphabet of $\mathcal{L}$ satisfying:
> 1. Every variable $x \in \mathrm{Var}$ is an $\mathcal{L}$-term.
> 2. Every constant symbol $c \in \mathcal{C}$ is an $\mathcal{L}$-term.
> 3. If $f \in \mathcal{F}$ with $\mathrm{ar}(f) = n \ge 1$ and $t_1, \dots, t_n \in \mathrm{Term}_{\mathcal{L}}$, then the string $f(t_1, \dots, t_n)$ is an $\mathcal{L}$-term.
>
> A term containing no variables is called a **closed term** (or **ground term**).

Officially, every compound term is written in prefix form like $+(x, S(0))$. In practice, whenever a binary function symbol such as $+$ or $\cdot$ has an established mathematical convention, we freely write $(t_1 + t_2)$ or $t_1 \cdot t_2$ as readable shorthand for $+(t_1, t_2)$ and $\cdot(t_1, t_2)$, bearing in mind that the official grammar uses prefix notation so that parsing is completely unambiguous.

Once we can name objects via terms, we can form basic assertions—**atomic formulas**—by testing equality or applying a relation symbol, and then build complex **formulas** using $\neg$, $\to$, and $\forall$.

> [!abstract] Definition: Atomic Formulas and $\mathcal{L}$-Formulas
> An **atomic $\mathcal{L}$-formula** is a string of one of the following two forms:
> 1. $(t_1 = t_2)$, where $t_1, t_2 \in \mathrm{Term}_{\mathcal{L}}$;
> 2. $R(t_1, \dots, t_n)$, where $R \in \mathcal{R}$ with $\mathrm{ar}(R) = n \ge 1$ and $t_1, \dots, t_n \in \mathrm{Term}_{\mathcal{L}}$.
>
> The set $\mathrm{Form}_{\mathcal{L}}$ of **$\mathcal{L}$-formulas** is the smallest set of finite strings over the alphabet of $\mathcal{L}$ satisfying:
> 1. Every atomic $\mathcal{L}$-formula belongs to $\mathrm{Form}_{\mathcal{L}}$.
> 2. If $\varphi \in \mathrm{Form}_{\mathcal{L}}$, then $(\neg \varphi) \in \mathrm{Form}_{\mathcal{L}}$.
> 3. If $\varphi, \psi \in \mathrm{Form}_{\mathcal{L}}$, then $(\varphi \to \psi) \in \mathrm{Form}_{\mathcal{L}}$.
> 4. If $\varphi \in \mathrm{Form}_{\mathcal{L}}$ and $x \in \mathrm{Var}$, then $(\forall x \, \varphi) \in \mathrm{Form}_{\mathcal{L}}$.

Just as in Chapter 1, restricting our official grammar to the minimal primitive set $\{\neg, \to, \forall\}$ makes every structural induction short and clean, while standard **metalinguistic abbreviations** keep formulas readable:
- $\varphi \lor \psi :\equiv (\neg \varphi) \to \psi$
- $\varphi \land \psi :\equiv \neg(\varphi \to \neg \psi)$
- $\varphi \leftrightarrow \psi :\equiv (\varphi \to \psi) \land (\psi \to \varphi)$
- $\exists x \, \varphi :\equiv \neg \forall x \, \neg \varphi$
- $t_1 \neq t_2 :\equiv \neg(t_1 = t_2)$
- $\exists! x \, \varphi :\equiv \exists x \, (\varphi \land \forall y \, (\varphi[y/x] \to y = x))$ (where $y$ is a variable not occurring in $\varphi$, and $\varphi[y/x]$ is the substitution defined shortly)

To avoid a forest of parentheses, we omit outermost parentheses, adopt the binding hierarchy $\neg, \forall, \exists$ (tightest) $\succ \land, \lor \succ \to, \leftrightarrow$ (loosest), and write binary relations like $x < y$ or $x \in y$ in infix notation. Always remember, however, that these abbreviations are merely shorthand: every proof by structural induction needs to handle only the four official clauses of $\mathrm{Form}_{\mathcal{L}}$.

## Unique Readability

Before defining functions recursively on $\mathrm{Term}_{\mathcal{L}}$ and $\mathrm{Form}_{\mathcal{L}}$—such as the set of free variables, substitution, and Tarski's satisfaction relation—we must be certain that no string can be parsed in two different ways. Suppose a formula $\varphi$ could somehow be written simultaneously as $(\psi_1 \to \chi_1)$ and $(\psi_2 \to \chi_2)$ with $\psi_1 \neq \psi_2$; then a recursive definition of truth on $\varphi$ would be ill-defined! The **Unique Readability Theorem** rules out every such ambiguity.

We first state Unique Readability for terms (whose proof by structural induction using parenthesis balance is a classic exercise in Problem 2.1.1) and then prove Unique Readability for formulas in full.

> [!theorem] Theorem: Unique Readability for Terms and Formulas
> 1. **(Terms)** Every $\mathcal{L}$-term $t$ has a unique grammatical parsing: either $t \in \mathrm{Var}$, or $t \in \mathcal{C}$, or there exist a unique $f \in \mathcal{F}$ of arity $n = \mathrm{ar}(f)$ and unique terms $t_1, \dots, t_n \in \mathrm{Term}_{\mathcal{L}}$ such that $t = f(t_1, \dots, t_n)$. Moreover, no proper nonempty prefix of an $\mathcal{L}$-term is an $\mathcal{L}$-term, and every term has balanced parentheses with nonnegative balance on every prefix.
> 2. **(Formulas)** Every $\mathcal{L}$-formula $\varphi$ falls into exactly one of the following five mutually exclusive cases, with uniquely determined components:
>    - $\varphi = (t_1 = t_2)$ for unique $t_1, t_2 \in \mathrm{Term}_{\mathcal{L}}$;
>    - $\varphi = R(t_1, \dots, t_n)$ for unique $R \in \mathcal{R}$ (with $\mathrm{ar}(R) = n$) and unique $t_1, \dots, t_n \in \mathrm{Term}_{\mathcal{L}}$;
>    - $\varphi = (\neg \psi)$ for a unique $\psi \in \mathrm{Form}_{\mathcal{L}}$;
>    - $\varphi = (\psi \to \chi)$ for unique $\psi, \chi \in \mathrm{Form}_{\mathcal{L}}$;
>    - $\varphi = (\forall x \, \psi)$ for a unique $x \in \mathrm{Var}$ and a unique $\psi \in \mathrm{Form}_{\mathcal{L}}$.

**Proof (Part 2, assuming Part 1):** For any finite string $u$ over the alphabet of $\mathcal{L}$, define its **parenthesis balance** $P(u) \in \mathbb{Z}$ to be the number of occurrences of $($ in $u$ minus the number of occurrences of $)$ in $u$.

We first establish two auxiliary claims by structural induction on $\varphi \in \mathrm{Form}_{\mathcal{L}}$:
- **(A)** $P(\varphi) = 0$, and every nonempty proper prefix $u$ of $\varphi$ satisfies either $P(u) \ge 1$ or $u = R$ for some $R \in \mathcal{R}$ (so in particular $P(u) \ge 0$ for every prefix $u$ of $\varphi$).
- **(B)** Every $\mathcal{L}$-formula begins with either $($ or some relation symbol $R \in \mathcal{R}$.

Claim (B) is immediate from the inductive definition of $\mathrm{Form}_{\mathcal{L}}$ (every formula is either $(t_1 = t_2)$, $R(t_1, \dots, t_n)$, $(\neg \psi)$, $(\psi \to \chi)$, or $(\forall x \, \psi)$). Let us verify Claim (A) across the four clauses of $\mathrm{Form}_{\mathcal{L}}$:

1. *Atomic formula $(t_1 = t_2)$:* By Part 1, $P(t_1) = P(t_2) = 0$ and every prefix of $t_1$ or $t_2$ has nonnegative balance. Thus $P((t_1 = t_2)) = 1 + 0 + 0 - 1 = 0$. Any nonempty proper prefix $u$ starts with $($, does not include the final $)$, and consists of $($ followed either by a prefix of $t_1$, or by $t_1 =$ followed by a prefix of $t_2$. Hence $P(u) \ge 1 + 0 = 1$.
2. *Atomic formula $R(t_1, \dots, t_n)$:* Again by Part 1, $P(R(t_1, \dots, t_n)) = 1 + \sum_{i=1}^n P(t_i) - 1 = 0$. If $u$ is a nonempty proper prefix of length $1$, then $u = R$. If $|u| \ge 2$, then $u$ begins with $R($ (contributing $+1$), followed by zero or more complete terms $t_1, \dots, t_{k-1}$ and commas (contributing $0$), plus a prefix of $t_k$ (contributing $\ge 0$), without the closing $)$. Thus $P(u) \ge 1$.
3. *Negation $(\neg \psi)$ and quantification $(\forall x \, \psi)$:* By the induction hypothesis, $P(\psi) = 0$ and every prefix of $\psi$ has balance $\ge 0$. Thus $P(\varphi) = 1 + 0 - 1 = 0$, and every nonempty proper prefix $u$ begins with $($ (or $(\neg$ or $(\forall x$) followed by a prefix of $\psi$, giving $P(u) \ge 1$.
4. *Implication $(\psi \to \chi)$:* By the induction hypothesis, $P(\psi) = P(\chi) = 0$ and every prefix of $\psi$ or $\chi$ has nonnegative balance. Hence $P((\psi \to \chi)) = 1 + 0 + 0 - 1 = 0$. Any nonempty proper prefix $u$ consists of $($ followed either by a prefix of $\psi$, or by $\psi \to$ followed by a prefix of $\chi$, so in either case $P(u) \ge 1$.

This proves (A). An immediate consequence of (A) is the **No-Proper-Prefix Property for Formulas**: *no proper nonempty prefix of an $\mathcal{L}$-formula is an $\mathcal{L}$-formula*. Indeed, if $u$ is a proper nonempty prefix of $\varphi$, then either $P(u) \ge 1$ (so $u$ cannot be a formula, as every formula has balance $0$) or $u = R \in \mathcal{R}$ (which cannot be a formula, as atomic formulas of the form $R(t_1, \dots, t_n)$ have length at least $4$ because $\mathrm{ar}(R) \ge 1$).

Now we verify unique parsing for any $\varphi \in \mathrm{Form}_{\mathcal{L}}$. Inspect the first symbol of $\varphi$:
- If $\varphi$ starts with a relation symbol $R \in \mathcal{R}$, it must have the form $R(t_1, \dots, t_n)$ with $n = \mathrm{ar}(R)$. Removing $R($ and the final $)$ yields the string $t_1, \dots, t_n$. If $t_1, \dots, t_n = s_1, \dots, s_n$, then neither $t_1$ nor $s_1$ can be a proper prefix of the other (by Part 1), so $t_1 = s_1$; removing $t_1,$ and repeating inductively gives $t_i = s_i$ for all $i = 1, \dots, n$.
- Otherwise $\varphi$ starts with $($. Inspect its *second* symbol:
  - If the second symbol is $\neg$, then $\varphi$ can only be $(\neg \psi)$, because no term starts with $\neg$ and by Claim (B) no formula starts with $\neg$. Stripping $(\neg$ and the final $)$ uniquely determines $\psi$.
  - If the second symbol is $\forall$, then similarly $\varphi$ can only be $(\forall x \, \psi)$, uniquely determining the variable $x$ (the third symbol) and $\psi$ (the remainder before the final $)$).
  - If the second symbol belongs to $\mathrm{Var} \cup \mathcal{C} \cup \mathcal{F}$, then by Claim (B) no formula starts with that symbol, so $\varphi$ can only be $(t_1 = t_2)$. Stripping outer parentheses gives $t_1 = t_2$; by the no-proper-prefix property for terms (Part 1), $t_1$ is uniquely determined, and hence $t_2$ is uniquely determined as well.
  - Finally, if the second symbol is $($ or some $R \in \mathcal{R}$, then $\varphi$ cannot be $(t_1 = t_2)$ (no term starts with $($ or $R$), nor $(\neg \psi)$, nor $(\forall x \, \psi)$, so $\varphi$ must be $(\psi \to \chi)$. If $(\psi \to \chi) = (\psi' \to \chi')$, then stripping outer parentheses gives $\psi \to \chi = \psi' \to \chi'$. One of $\psi, \psi'$ must be a prefix of the other; by the no-proper-prefix property for formulas, neither can be a *proper* prefix of the other, so $\psi = \psi'$, which forces $\chi = \chi'$.

All five forms are mutually exclusive and uniquely decomposed. $\blacksquare$

Thanks to Unique Readability, we now possess two indispensable tools: **structural induction** (to prove properties of all terms or all formulas) and **structural recursion** (to define functions uniquely on $\mathrm{Term}_{\mathcal{L}}$ and $\mathrm{Form}_{\mathcal{L}}$ by specifying their values on each grammatical clause).

## Free Variables, Bound Variables, and Sentences

In calculus, consider the two expressions $\int_0^x t^2 \, dt$ and $\int_0^1 t^2 \, dt$. In the first expression, $t$ is a dummy (bound) variable of integration—renaming $t$ to $u$ changes nothing—while $x$ is a genuine free parameter on which the value depends. The second expression has no free variables at all; it denotes a fixed number.

Precisely the same distinction governs variables in first-order formulas. A quantifier $\forall x$ in $(\forall x \, \varphi)$ **binds** all occurrences of $x$ inside its scope $\varphi$. Any occurrence of a variable that does not fall within the scope of a matching quantifier is **free**. Let us make this completely exact by structural recursion.

> [!abstract] Definition: Variables of a Term and Free Variables of a Formula
> For each $\mathcal{L}$-term $t$, the finite set $\mathrm{Var}(t) \subseteq \mathrm{Var}$ of variables occurring in $t$ is defined recursively by:
> - $\mathrm{Var}(x) := \{x\}$ for $x \in \mathrm{Var}$,
> - $\mathrm{Var}(c) := \emptyset$ for $c \in \mathcal{C}$,
> - $\mathrm{Var}(f(t_1, \dots, t_n)) := \bigcup_{i=1}^n \mathrm{Var}(t_i)$.
>
> For each $\mathcal{L}$-formula $\varphi$, the finite set $\mathrm{FV}(\varphi) \subseteq \mathrm{Var}$ of **free variables** of $\varphi$ is defined recursively by:
> - $\mathrm{FV}(t_1 = t_2) := \mathrm{Var}(t_1) \cup \mathrm{Var}(t_2)$,
> - $\mathrm{FV}(R(t_1, \dots, t_n)) := \bigcup_{i=1}^n \mathrm{Var}(t_i)$,
> - $\mathrm{FV}(\neg \varphi) := \mathrm{FV}(\varphi)$,
> - $\mathrm{FV}(\varphi \to \psi) := \mathrm{FV}(\varphi) \cup \mathrm{FV}(\psi)$,
> - $\mathrm{FV}(\forall x \, \varphi) := \mathrm{FV}(\varphi) \setminus \{x\}$.

Notice that a variable can have *both* a free occurrence and a bound occurrence in the very same formula! For instance, in the formula
$$
(x < y) \to \forall x \, (x = z),
$$
the first occurrence of $x$ (inside $x < y$) is free, whereas the occurrences of $x$ inside $\forall x \, (x = z)$ are bound. Because $x$ has at least one free occurrence, our recursive definition gives $\mathrm{FV}((x < y) \to \forall x \, (x = z)) = \{x, y\} \cup (\{x, z\} \setminus \{x\}) = \{x, y, z\}$. Thus "being a free variable of $\varphi$" really means "having at least one free *occurrence* in $\varphi$."

> [!abstract] Definition: Sentences and Universal Closure
> An $\mathcal{L}$-formula $\sigma$ is an **$\mathcal{L}$-sentence** (or **closed formula**) if $\mathrm{FV}(\sigma) = \emptyset$. We denote the set of all $\mathcal{L}$-sentences by $\mathrm{Sent}_{\mathcal{L}}$.
>
> We often write $\varphi(x_1, \dots, x_k)$ to indicate that $\mathrm{FV}(\varphi) \subseteq \{x_1, \dots, x_k\}$ (allowing the possibility that some $x_i$ do not actually occur free in $\varphi$).
>
> Given any $\mathcal{L}$-formula $\varphi$ with $\mathrm{FV}(\varphi) = \{x_1, \dots, x_k\}$ (listed in increasing order of variable index $v_i$), the **universal closure** of $\varphi$ is the sentence
> $$
> \forall \varphi := \forall x_1 \forall x_2 \dots \forall x_k \, \varphi
> $$
> (with $\forall \varphi := \varphi$ if $\varphi$ is already a sentence).

Think of an open formula like $x^2 = 2$ as a *predicate* or *question* about an unspecified object $x$: it is neither true nor false until we specify what $x$ refers to. By contrast, a sentence like $\exists x \, (x \cdot x = 1 + 1)$ makes a definite, self-contained assertion that is either true or false in any given structure (false in $\mathbb{Q}$, true in $\mathbb{R}$).

## Substitution and Variable Capture

A fundamental operation of mathematics is instantiating a universal statement with a specific expression: from "every $x$ satisfies $\varphi(x)$," we want to infer "$\varphi(t)$" for a term $t$. Yet substituting a term $t$ for a variable $x$ inside a quantified formula hides a subtle and notorious trap.

Consider the $\mathcal{L}_A$-formula $\varphi(x) :\equiv \exists y \, (x < y)$, which asserts in $\mathbb{N}$ that "there is a natural number strictly greater than $x$." Clearly $\forall x \, \varphi(x)$ is **true** in $\mathbb{N}$. Now suppose we substitute the term $t = y$ for $x$ naively! Replacing the free $x$ by $y$ yields the formula
$$
\exists y \, (y < y),
$$
which asserts that "some natural number is strictly less than itself"—blatantly **false** in $\mathbb{N}$!

What went wrong? The variable $y$ in the term $t = y$ was *free* (it stood for an arbitrary, unspecified number), so the intended meaning of substituting $y$ for $x$ in "there is some number larger than $x$" was "there is some number larger than $y$." Instead, when $y$ was dropped into the scope of the quantifier $\exists y$ (officially $\neg \forall y \, \neg$), that quantifier **captured** the free variable $y$ and bound it, violently changing the meaning of the formula!

To prevent variable capture, we define syntactic substitution carefully (replacing only *free* occurrences of $x$) and simultaneously isolate the exact syntactic safety condition—"substitutability"—that guarantees no variable of $t$ gets captured.

> [!abstract] Definition: Substitution $u[t/x]$ and $\varphi[t/x]$
> Fix a variable $x \in \mathrm{Var}$ and an $\mathcal{L}$-term $t \in \mathrm{Term}_{\mathcal{L}}$.
>
> 1. For every term $u \in \mathrm{Term}_{\mathcal{L}}$, the term $u[t/x]$ obtained by **substituting $t$ for $x$ in $u$** is defined recursively by:
>    - $y[t/x] := t$ if $y = x$, and $y[t/x] := y$ if $y \neq x$;
>    - $c[t/x] := c$ for $c \in \mathcal{C}$;
>    - $f(u_1, \dots, u_n)[t/x] := f(u_1[t/x], \dots, u_n[t/x])$.
>
> 2. For every formula $\varphi \in \mathrm{Form}_{\mathcal{L}}$, the formula $\varphi[t/x]$ obtained by **substituting $t$ for free occurrences of $x$ in $\varphi$** is defined recursively by:
>    - $(u_1 = u_2)[t/x] := (u_1[t/x] = u_2[t/x])$;
>    - $R(u_1, \dots, u_n)[t/x] := R(u_1[t/x], \dots, u_n[t/x])$;
>    - $(\neg \varphi)[t/x] := \neg (\varphi[t/x])$;
>    - $(\varphi \to \psi)[t/x] := (\varphi[t/x] \to \psi[t/x])$;
>    - $(\forall y \, \varphi)[t/x] := \begin{cases} \forall y \, \varphi & \text{if } y = x, \\ \forall y \, (\varphi[t/x]) & \text{if } y \neq x. \end{cases}$

Look closely at the fifth clause: when $y = x$, all occurrences of $x$ inside $\forall x \, \varphi$ are bound, so substitution leaves $\forall x \, \varphi$ completely untouched! Similarly, a quick structural induction shows that if $x \notin \mathrm{FV}(\varphi)$, then $\varphi[t/x] = \varphi$: indeed, if $x$ never occurs free in $\varphi$, every occurrence of $x$ lies inside some $\forall x \, \psi$ where substitution halts, so nothing changes.

Now we formalize the anti-capture condition.

> [!abstract] Definition: Substitutability ($t$ Free for $x$ in $\varphi$)
> Let $t \in \mathrm{Term}_{\mathcal{L}}$, $x \in \mathrm{Var}$, and $\varphi \in \mathrm{Form}_{\mathcal{L}}$. We define recursively what it means for **$t$ to be substitutable for $x$ in $\varphi$** (also phrased: **$t$ is free for $x$ in $\varphi$**):
> 1. If $\varphi$ is atomic, then $t$ is always substitutable for $x$ in $\varphi$.
> 2. $t$ is substitutable for $x$ in $\neg \varphi$ iff $t$ is substitutable for $x$ in $\varphi$.
> 3. $t$ is substitutable for $x$ in $\varphi \to \psi$ iff $t$ is substitutable for $x$ in both $\varphi$ and $\psi$.
> 4. $t$ is substitutable for $x$ in $\forall y \, \varphi$ iff **either** $x \notin \mathrm{FV}(\forall y \, \varphi)$, **or** both $y \notin \mathrm{Var}(t)$ and $t$ is substitutable for $x$ in $\varphi$.

Let us unpack clause 4 in plain English! When we encounter a subformula $\forall y \, \varphi$, there are only two ways capture can be avoided:
- Either $x$ does not occur free in $\forall y \, \varphi$ at all (which happens if $y = x$, or if $x \notin \mathrm{FV}(\varphi)$), in which case substitution will not even touch $\forall y \, \varphi$, so there is zero risk of capture;
- Or $x$ *does* occur free inside $\forall y \, \varphi$, in which case $t$ will be inserted inside the scope of $\forall y$—so to prevent $\forall y$ from capturing any variable of $t$, we must demand that $y \notin \mathrm{Var}(t)$, and that no deeper quantifier inside $\varphi$ captures a variable of $t$ either.

In short, **$t$ is substitutable for $x$ in $\varphi$ if and only if no free occurrence of $x$ in $\varphi$ lies within the scope of a quantifier $\forall y$ with $y \in \mathrm{Var}(t)$**. Two immediate special cases are worth keeping at your fingertips:
- Every **closed term** $t$ ($\mathrm{Var}(t) = \emptyset$) is automatically substitutable for every variable $x$ in every formula $\varphi$.
- Every variable $x$ is always substitutable for itself in every formula $\varphi$, and $\varphi[x/x] = \varphi$.

> [!example] Example: Translating Pointwise Continuity vs. Uniform Continuity into First-Order Logic
> Consider the signature $\mathcal{L} = \{0, +, -, \cdot, <, F\}$, where $F$ is a unary function symbol intended to represent a function $f: \mathbb{R} \to \mathbb{R}$. Express both:
> 1. "$f$ is continuous at every point of $\mathbb{R}$" (pointwise continuity), and
> 2. "$f$ is uniformly continuous on $\mathbb{R}$"
>
> as formal $\mathcal{L}$-sentences (avoiding any undefined symbols like $|\cdot|$), verify that both are indeed sentences, and explain how the position of a single quantifier separates the two notions.

**Solution:** Since absolute value is not in our signature $\mathcal{L}$, we express $|u - v| < w$ using the order and subtraction symbols as $(u - v < w) \land (v - u < w)$, where $u - v$ abbreviates $u + (-v)$. Using $\varepsilon, \delta, x, y$ as mnemonic variable names from $\mathrm{Var}$:

1. **Pointwise continuity** asserts that for every point $x$ and every tolerance $\varepsilon > 0$, there exists a radius $\delta > 0$ (allowed to depend on *both* $x$ and $\varepsilon$) such that whenever $|x - y| < \delta$, we have $|f(x) - f(y)| < \varepsilon$:
   $$
   \begin{aligned}
   \sigma_{\mathrm{pw}} :\equiv \forall x \forall \varepsilon \, \Bigl(0 < \varepsilon \to \exists \delta \, \Bigl(0 < \delta \land \forall y \, \bigl(&(x - y < \delta \land y - x < \delta) \\
   &\to (F(x) - F(y) < \varepsilon \land F(y) - F(x) < \varepsilon)\bigr)\Bigr)\Bigr).
   \end{aligned}
   $$

2. **Uniform continuity** asserts that for every $\varepsilon > 0$, there exists a *single* $\delta > 0$ (depending only on $\varepsilon$, not on $x$) that works simultaneously for all pairs $x, y$:
   $$
   \begin{aligned}
   \sigma_{\mathrm{unif}} :\equiv \forall \varepsilon \, \Bigl(0 < \varepsilon \to \exists \delta \, \Bigl(0 < \delta \land \forall x \forall y \, \bigl(&(x - y < \delta \land y - x < \delta) \\
   &\to (F(x) - F(y) < \varepsilon \land F(y) - F(x) < \varepsilon)\bigr)\Bigr)\Bigr).
   \end{aligned}
   $$

Let us check $\mathrm{FV}(\sigma_{\mathrm{pw}})$ and $\mathrm{FV}(\sigma_{\mathrm{unif}})$. The quantifier-free core has free variables $\{x, y, \delta, \varepsilon\}$. In $\sigma_{\mathrm{pw}}$, $\forall y$ removes $y$, then $\exists \delta$ removes $\delta$, then $\forall \varepsilon$ removes $\varepsilon$, and $\forall x$ removes $x$, leaving $\mathrm{FV}(\sigma_{\mathrm{pw}}) = \emptyset$. In $\sigma_{\mathrm{unif}}$, $\forall x \forall y$ removes both $x$ and $y$ inside the scope of $\exists \delta$, leaving $\mathrm{FV}(\sigma_{\mathrm{unif}}) = \emptyset$. Thus both are genuine $\mathcal{L}$-sentences.

Notice the dramatic power of first-order syntax: moving the single quantifier $\forall x$ from the outside of $\exists \delta$ to the inside of $\exists \delta$ is the entire logical chasm between pointwise continuity (satisfied by $f(x) = x^2$ on $\mathbb{R}$) and uniform continuity (violated by $f(x) = x^2$ on $\mathbb{R}$). Propositional logic could never see this distinction; first-order logic exposes it at a glance. $\blacksquare$

> [!example] Example: Testing Free Variables, Substitutability, and Variable Capture
> In the language of arithmetic $\mathcal{L}_A = \{0, S, +, \cdot, <\}$, consider the formula
> $$
> \varphi :\equiv \forall y \, (x + y = z) \to \exists x \, (x < y).
> $$
> 1. Compute $\mathrm{FV}(\varphi)$.
> 2. Determine whether each of the terms $t_1 = y + z$, $t_2 = z + z$, and $t_3 = S(0)$ is substitutable for $x$ in $\varphi$, and compute $\varphi[t_i/x]$ for each.
> 3. Determine whether $t_1 = y + z$ is substitutable for $y$ in $\varphi$, and compute $\varphi[t_1/y]$.

**Solution:** Remember that $\exists x \, (x < y)$ is an abbreviation for $\neg \forall x \, \neg (x < y)$.

1. Let $\alpha :\equiv \forall y \, (x + y = z)$ and $\beta :\equiv \neg \forall x \, \neg (x < y)$, so $\varphi = (\alpha \to \beta)$. Then:
   $$
   \begin{aligned}
   \mathrm{FV}(\alpha) &= \mathrm{FV}(x + y = z) \setminus \{y\} = \{x, y, z\} \setminus \{y\} = \{x, z\}, \\
   \mathrm{FV}(\beta) &= \mathrm{FV}(x < y) \setminus \{x\} = \{x, y\} \setminus \{x\} = \{y\}, \\
   \mathrm{FV}(\varphi) &= \mathrm{FV}(\alpha) \cup \mathrm{FV}(\beta) = \{x, y, z\}.
   \end{aligned}
   $$
   Notice that both $x$ and $y$ occur *both* free and bound in $\varphi$: $x$ is free in $\alpha$ and bound in $\beta$, while $y$ is bound in $\alpha$ and free in $\beta$.

2. Let us test substitutability for $x$ in $\varphi = \alpha \to \beta$. By clause 3 of the definition, a term $t$ is substitutable for $x$ in $\varphi$ iff it is substitutable for $x$ in both $\alpha$ and $\beta$.
   - First check $\beta = \neg \forall x \, \neg (x < y)$: because $x \notin \mathrm{FV}(\forall x \, \neg (x < y))$, *every* term $t$ is automatically substitutable for $x$ in $\beta$, and $\beta[t/x] = \beta$.
   - Next check $\alpha = \forall y \, (x + y = z)$: here $x \in \mathrm{FV}(\alpha)$ (since $x \neq y$ and $x \in \{x, y, z\}$). By clause 4, $t$ is substitutable for $x$ in $\alpha$ iff $y \notin \mathrm{Var}(t)$ and $t$ is substitutable for $x$ in the atomic formula $x + y = z$ (which is always true). Thus $t$ is substitutable for $x$ in $\varphi$ iff $y \notin \mathrm{Var}(t)$.
   - For $t_1 = y + z$: since $y \in \mathrm{Var}(t_1) = \{y, z\}$, $t_1$ is **not** substitutable for $x$ in $\varphi$. Performing the raw substitution gives
     $$
     \varphi[t_1/x] = \forall y \, ((y + z) + y = z) \to \exists x \, (x < y),
     $$
     where the free variable $y$ of $t_1$ has been captured by $\forall y$!
   - For $t_2 = z + z$: $\mathrm{Var}(t_2) = \{z\}$, so $y \notin \mathrm{Var}(t_2)$. Hence $t_2$ **is** substitutable for $x$ in $\varphi$, and
     $$
     \varphi[t_2/x] = \forall y \, ((z + z) + y = z) \to \exists x \, (x < y).
     $$
   - For $t_3 = S(0)$: $\mathrm{Var}(t_3) = \emptyset$, so $t_3$ is closed and automatically **is** substitutable for $x$ in $\varphi$, giving
     $$
     \varphi[t_3/x] = \forall y \, (S(0) + y = z) \to \exists x \, (x < y).
     $$

3. Now test whether $t_1 = y + z$ is substitutable for $y$ in $\varphi = \alpha \to \beta$:
   - In $\alpha = \forall y \, (x + y = z)$: $y \notin \mathrm{FV}(\alpha)$, so $t_1$ is substitutable for $y$ in $\alpha$, and $\alpha[t_1/y] = \alpha$.
   - In $\beta = \neg \forall x \, \neg (x < y)$: here $y \in \mathrm{FV}(\forall x \, \neg (x < y))$, so we must check whether $x \notin \mathrm{Var}(t_1)$ and whether $t_1$ is substitutable for $y$ in $x < y$. Since $\mathrm{Var}(t_1) = \{y, z\}$ does **not** contain $x$, and $x < y$ is atomic, $t_1$ **is** substitutable for $y$ in $\beta$!
   - Therefore $t_1 = y + z$ **is** substitutable for $y$ in $\varphi$ (even though $y \in \mathrm{Var}(t_1)$, because $y$ only occurs free inside $\beta$ under $\forall x$, not under $\forall y$!), and
     $$
     \varphi[t_1/y] = \forall y \, (x + y = z) \to \exists x \, (x < y + z).
     $$
   Notice how the recursive definition handles the dual free/bound role of $y$ effortlessly without false alarms. $\blacksquare$

> [!figure] Figure Placeholder: Figure 2.1 - Variable Capture vs. Safe Substitution
> *Animation contrasting illegal variable capture when substituting $t = y$ into $\exists y\,(x < y)$ and $t_1 = y + z$ for free $x$ against safe substitution of $t_1$ for free $y$ skipping the outer scope dome.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch02 - First-Order Logic/fig_2_1_variable_capture/fig_2_1_variable_capture.webm`

## 2.1 Exercises

### Problem 2.1.1: Unique Readability for $\mathcal{L}$-Terms

> [!abstract] Problem Statement
> Let $\mathcal{L} = (\mathcal{C}, \mathcal{F}, \mathcal{R}, \mathrm{ar})$ be a first-order signature. For any finite string $u$ over the alphabet of $\mathcal{L}$, let $P(u)$ denote the number of occurrences of $($ in $u$ minus the number of occurrences of $)$ in $u$.
> 1. Prove by structural induction on $t \in \mathrm{Term}_{\mathcal{L}}$ that $P(t) = 0$, that every prefix $u$ of $t$ satisfies $P(u) \ge 0$, and that every nonempty proper prefix $u$ of a compound term $f(t_1, \dots, t_n)$ satisfies either $u = f$ or $P(u) \ge 1$.
> 2. Deduce that no proper nonempty prefix of an $\mathcal{L}$-term is an $\mathcal{L}$-term.
> 3. Complete the proof of Part 1 of the Unique Readability Theorem: every $t \in \mathrm{Term}_{\mathcal{L}}$ belongs to exactly one of the three syntactic cases (variable, constant, or compound term $f(t_1, \dots, t_n)$), and in the compound case $f$ and $(t_1, \dots, t_n)$ are uniquely determined.

### Problem 2.1.2: Free Variables Under Substitution

> [!abstract] Problem Statement
> Let $\varphi \in \mathrm{Form}_{\mathcal{L}}$, $x \in \mathrm{Var}$, and $t \in \mathrm{Term}_{\mathcal{L}}$.
> 1. Prove by structural induction on $\varphi$ that if $x \notin \mathrm{FV}(\varphi)$, then $\varphi[t/x] = \varphi$.
> 2. Prove by structural induction on $\varphi$ that if $x \in \mathrm{FV}(\varphi)$ and $t$ is substitutable for $x$ in $\varphi$, then
>    $$
>    \mathrm{FV}(\varphi[t/x]) = (\mathrm{FV}(\varphi) \setminus \{x\}) \cup \mathrm{Var}(t).
>    $$
> 3. Construct an explicit formula $\varphi$, variable $x$, and term $t$ (where $t$ is not substitutable for $x$ in $\varphi$) for which the equality in part 2 fails.

### Problem 2.1.3: Sequential vs. Simultaneous Substitution

> [!abstract] Problem Statement
> Let $x_1, x_2 \in \mathrm{Var}$ be distinct variables and $t_1, t_2 \in \mathrm{Term}_{\mathcal{L}}$.
> 1. Give a rigorous structural recursive definition of the **simultaneous substitution** $\varphi[t_1/x_1, t_2/x_2]$ that replaces all free occurrences of $x_1$ by $t_1$ and all free occurrences of $x_2$ by $t_2$ at the same time (first defining $u[t_1/x_1, t_2/x_2]$ for terms $u$).
> 2. Prove by structural induction on $\varphi$ that if $x_1 \notin \mathrm{Var}(t_2)$ and $x_2 \notin \mathrm{Var}(t_1)$, then the two sequential substitutions coincide with simultaneous substitution:
>    $$
>    (\varphi[t_1/x_1])[t_2/x_2] = (\varphi[t_2/x_2])[t_1/x_1] = \varphi[t_1/x_1, t_2/x_2].
>    $$
> 3. Construct an explicit quantifier-free formula $\varphi$ and terms $t_1, t_2$ (so variable capture does not even occur!) such that $(\varphi[t_1/x_1])[t_2/x_2]$, $(\varphi[t_2/x_2])[t_1/x_1]$, and $\varphi[t_1/x_1, t_2/x_2]$ are all pairwise distinct strings.

### Problem 2.1.4: Quantifier-Shift Laws and Failure of Commutativity

> [!abstract] Problem Statement
> Let $\varphi, \psi$ be $\mathcal{L}$-formulas and $x, y \in \mathrm{Var}$.
> 1. Explain informally (using concrete mathematical predicates over $\mathbb{N}$ or $\mathbb{R}$) why $\forall x \forall y \, \varphi$ and $\forall y \forall x \, \varphi$ express the same assertion, why $\exists x \exists y \, \varphi$ and $\exists y \exists x \, \varphi$ express the same assertion, and why $\exists x \forall y \, \varphi$ strictly implies $\forall y \exists x \, \varphi$ while the converse fails.
> 2. For each of the following pairs of formulas, determine which implication(s) hold universally across all interpretations and provide concrete mathematical counterexamples for every implication that fails:
>    - (a) $\forall x \, (\varphi \lor \psi)$ versus $(\forall x \, \varphi) \lor (\forall x \, \psi)$;
>    - (b) $\exists x \, (\varphi \land \psi)$ versus $(\exists x \, \varphi) \land (\exists x \, \psi)$;
>    - (c) $\forall x \, (\varphi \to \psi)$ versus $(\forall x \, \varphi) \to (\forall x \, \psi)$;
>    - (d) $(\forall x \, \varphi) \to \psi$ versus $\exists x \, (\varphi \to \psi)$, assuming $x \notin \mathrm{FV}(\psi)$.

### Problem 2.1.5: Syntactic Reduction to Prenex Normal Form

> [!abstract] Problem Statement
> A formula $\theta \in \mathrm{Form}_{\mathcal{L}}$ is **quantifier-free** if the symbol $\forall$ does not occur in $\theta$. A formula $\pi \in \mathrm{Form}_{\mathcal{L}}$ is in **Prenex Normal Form (PNF)** if it has the form
> $$
> Q_1 x_1 \, Q_2 x_2 \dots Q_k x_k \, \theta
> $$
> where $k \ge 0$, each $Q_i \in \{\forall, \exists\}$ (with $\exists$ as our standard abbreviation), $x_1, \dots, x_k \in \mathrm{Var}$, and $\theta$ is quantifier-free.
> 1. State the exact quantifier-pulling equivalences for moving a quantifier $Q x$ outside $\neg (Q x \, \alpha)$, outside $(Q x \, \alpha) \to \beta$, and outside $\beta \to (Q x \, \alpha)$, specifying the exact free-variable condition required on $\beta$ in the two implication cases.
> 2. Prove by structural induction on $\varphi \in \mathrm{Form}_{\mathcal{L}}$ that if one assumes alphabetic renaming (replacing $\forall x \, \alpha$ by $\forall z \, \alpha[z/x]$ for a fresh variable $z$) and the quantifier-pulling equivalences from part 1, then every $\mathcal{L}$-formula can be systematically converted into a formula in Prenex Normal Form.

### Problem 2.1.6: Cardinality of $\mathrm{Term}_{\mathcal{L}}$ and $\mathrm{Form}_{\mathcal{L}}$

> [!abstract] Problem Statement
> Let $\mathcal{L} = (\mathcal{C}, \mathcal{F}, \mathcal{R}, \mathrm{ar})$ be a first-order signature.
> 1. Prove that if $\mathcal{L}$ is countable (i.e., $\mathcal{C} \cup \mathcal{F} \cup \mathcal{R}$ is finite or countably infinite), then $\mathrm{Term}_{\mathcal{L}}$ and $\mathrm{Form}_{\mathcal{L}}$ are both countably infinite. (Hint: every term and formula is a finite string over a countable alphabet; recall that a countable union of countable sets is countable.)
> 2. Is $\mathrm{Sent}_{\mathcal{L}}$ always countably infinite when $\mathcal{L}$ is countable—even when $\mathcal{C} = \mathcal{F} = \mathcal{R} = \emptyset$? Prove your answer.

---

# 2.2 Structures and Tarski's Definition of Truth

So far we have built a purely formal grammar: terms and formulas are just finite strings of symbols governed by rigid formation rules. Now we breathe mathematical life into them. What does it mean for a sentence like $\forall x \exists y \, (x < y)$ to be **true** in $(\mathbb{N}, <)$ yet **false** in $(\{0, 1, 2\}, <)$?

In 1933, Alfred Tarski provided the exact mathematical definition of truth in a structure—one of the monumental achievements of twentieth-century logic. Tarski's key insight is that we cannot define *truth* for sentences directly by induction, because peeling off a quantifier $\forall x$ from a sentence $\forall x \, \varphi(x)$ leaves behind an *open* formula $\varphi(x)$ with a free variable! Therefore, we must first define the more general notion of **satisfaction** of an arbitrary formula under a variable assignment, and recover truth for sentences as a special case.

## $\mathcal{L}$-Structures and Variable Assignments

To interpret a first-order language $\mathcal{L}$, we specify a nonempty set of objects together with concrete constants, functions, and relations matching the signature of $\mathcal{L}$.

> [!abstract] Definition: $\mathcal{L}$-Structure
> Let $\mathcal{L} = (\mathcal{C}, \mathcal{F}, \mathcal{R}, \mathrm{ar})$ be a first-order signature. An **$\mathcal{L}$-structure** (or **interpretation** of $\mathcal{L}$) is a tuple
> $$
> \mathcal{M} = \bigl(M, \{c^{\mathcal{M}}\}_{c \in \mathcal{C}}, \{f^{\mathcal{M}}\}_{f \in \mathcal{F}}, \{R^{\mathcal{M}}\}_{R \in \mathcal{R}}\bigr)
> $$
> consisting of:
> 1. A **nonempty** set $M$, called the **domain** (or **universe**) of $\mathcal{M}$;
> 2. For each constant symbol $c \in \mathcal{C}$, a distinguished element $c^{\mathcal{M}} \in M$;
> 3. For each function symbol $f \in \mathcal{F}$ of arity $n = \mathrm{ar}(f)$, a total $n$-ary function $f^{\mathcal{M}}: M^n \to M$;
> 4. For each relation symbol $R \in \mathcal{R}$ of arity $n = \mathrm{ar}(R)$, an $n$-ary relation $R^{\mathcal{M}} \subseteq M^n$.

Notice two features built directly into this definition. First, the equality symbol $=$ is *not* part of the signature $\mathcal{L}$—it is a logical symbol whose interpretation is fixed once and for all as genuine identity $\{(a, a) \mid a \in M\}$ in every structure. Second, we strictly require the domain $M$ to be **nonempty**. Why? Because if $M = \emptyset$ were allowed, basic logical principles like $(\forall x \, \varphi) \to (\exists x \, \varphi)$ would fail (in an empty universe, every universal claim holds vacuously while every existential claim is false!). You will investigate the exact anatomy of empty domains in Problem 2.2.6.

Familiar mathematical universes are all $\mathcal{L}$-structures:
- For $\mathcal{L}_A = \{0, S, +, \cdot, <\}$, the **standard model of arithmetic** is $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$, where $\mathbb{N} = \{0, 1, 2, \dots\}$, $S^{\mathfrak{N}}(n) = n + 1$, and $+^{\mathfrak{N}}, \cdot^{\mathfrak{N}}, <^{\mathfrak{N}}$ are ordinary arithmetic addition, multiplication, and strict order. (Note that $(\mathbb{R}, 0, x \mapsto x + 1, +, \cdot, <)$ is *also* a perfectly valid $\mathcal{L}_A$-structure—just not the standard one!)
- For $\mathcal{L}_{<} = \{<\}$, $(\mathbb{Z}, <)$, $(\mathbb{Q}, <)$, and $(\mathbb{R}, <)$ are three different $\mathcal{L}_{<}$-structures.
- For $\mathcal{L}_{\mathrm{grp}} = \{e, \cdot, {}^{-1}\}$, every group $(G, e, \cdot, {}^{-1})$ is an $\mathcal{L}_{\mathrm{grp}}$-structure (and so is any set equipped with an arbitrary constant, binary operation, and unary operation—whether or not the group axioms hold!).

To evaluate terms and formulas containing free variables in $\mathcal{M}$, we assign a domain element to every variable.

> [!abstract] Definition: Variable Assignments and Term Evaluation
> Let $\mathcal{M}$ be an $\mathcal{L}$-structure with domain $M$. A **variable assignment** in $\mathcal{M}$ is any function $s: \mathrm{Var} \to M$. Given $x \in \mathrm{Var}$ and $a \in M$, the **modified assignment** $s[x \mapsto a]: \mathrm{Var} \to M$ is defined by
> $$
> (s[x \mapsto a])(y) := \begin{cases} a & \text{if } y = x, \\ s(y) & \text{if } y \neq x. \end{cases}
> $$
>
> For each $\mathcal{L}$-term $t$ and assignment $s: \mathrm{Var} \to M$, the **denotation** (or **value**) $t^{\mathcal{M}}[s] \in M$ is defined by structural recursion on $t$:
> 1. $x^{\mathcal{M}}[s] := s(x)$ for $x \in \mathrm{Var}$;
> 2. $c^{\mathcal{M}}[s] := c^{\mathcal{M}}$ for $c \in \mathcal{C}$;
> 3. $\bigl(f(t_1, \dots, t_n)\bigr)^{\mathcal{M}}[s] := f^{\mathcal{M}}\bigl(t_1^{\mathcal{M}}[s], \dots, t_n^{\mathcal{M}}[s]\bigr)$ for $f \in \mathcal{F}$ of arity $n$.

Because of Unique Readability for terms, $t^{\mathcal{M}}[s]$ is a completely well-defined element of $M$. And look how naturally the modified assignment $s[x \mapsto a]$ sets up quantification: to test whether $\forall x \, \varphi$ holds under $s$, we keep the values of all variables other than $x$ frozen at $s$, while letting the value of $x$ sweep across every $a \in M$.

## Tarski's Recursive Definition of Satisfaction

We now state the central definition of first-order semantics.

> [!abstract] Definition: Tarski's Definition of Satisfaction ($\mathcal{M} \models \varphi[s]$)
> Let $\mathcal{M}$ be an $\mathcal{L}$-structure and $s: \mathrm{Var} \to M$ a variable assignment. We define the **satisfaction relation** $\mathcal{M} \models \varphi[s]$ (read "$\mathcal{M}$ satisfies $\varphi$ under assignment $s$") by structural recursion on $\varphi \in \mathrm{Form}_{\mathcal{L}}$:
> 1. $\mathcal{M} \models (t_1 = t_2)[s] \iff t_1^{\mathcal{M}}[s] = t_2^{\mathcal{M}}[s]$;
> 2. $\mathcal{M} \models R(t_1, \dots, t_n)[s] \iff \bigl(t_1^{\mathcal{M}}[s], \dots, t_n^{\mathcal{M}}[s]\bigr) \in R^{\mathcal{M}}$;
> 3. $\mathcal{M} \models (\neg \varphi)[s] \iff \mathcal{M} \not\models \varphi[s]$ (i.e., it is not the case that $\mathcal{M} \models \varphi[s]$);
> 4. $\mathcal{M} \models (\varphi \to \psi)[s] \iff \bigl(\mathcal{M} \models \varphi[s] \implies \mathcal{M} \models \psi[s]\bigr)$;
> 5. $\mathcal{M} \models (\forall x \, \varphi)[s] \iff$ for every $a \in M$, $\mathcal{M} \models \varphi\bigl[s[x \mapsto a]\bigr]$.

Let us immediately verify that our metalinguistic abbreviations behave exactly as expected! Unpacking $\exists x \, \varphi :\equiv \neg \forall x \, \neg \varphi$ via clauses 3 and 5:
$$
\begin{aligned}
\mathcal{M} \models (\exists x \, \varphi)[s] &\iff \mathcal{M} \not\models (\forall x \, \neg \varphi)[s] \\
&\iff \text{not (for every } a \in M, \; \mathcal{M} \models (\neg \varphi)[s[x \mapsto a]]) \\
&\iff \text{there exists } a \in M \text{ such that } \mathcal{M} \models \varphi[s[x \mapsto a]].
\end{aligned}
$$
Similarly, clauses 3 and 4 immediately recover the familiar truth conditions for $\lor$, $\land$, and $\leftrightarrow$:
- $\mathcal{M} \models (\varphi \lor \psi)[s] \iff \mathcal{M} \models \varphi[s] \text{ or } \mathcal{M} \models \psi[s]$,
- $\mathcal{M} \models (\varphi \land \psi)[s] \iff \mathcal{M} \models \varphi[s] \text{ and } \mathcal{M} \models \psi[s]$,
- $\mathcal{M} \models (\varphi \leftrightarrow \psi)[s] \iff (\mathcal{M} \models \varphi[s] \iff \mathcal{M} \models \psi[s])$.

> [!note] Object Language vs. Metalanguage — Foreshadowing Chapter 15
> Pause and appreciate a profound philosophical and technical feature of Tarski's definition. On the left-hand side of clause 1, the symbol $=$ is a *formal symbol* of the **object language** $\mathcal{L}$; on the right-hand side, $=$ is actual identity of sets in our **metalanguage** (ordinary mathematical English and set theory). Likewise, in clause 5, the formal quantifier $\forall x$ of $\mathcal{L}$ is explained using the metalanguage phrase *"for every $a \in M$."*
>
> You might wonder: is this two-tier separation between object language and metalanguage merely pedantic, or could a sufficiently rich object language (like $\mathcal{L}_A$ interpreted in $\mathfrak{N}$) define its own truth predicate internally? In **Chapter 15**, we will prove **Tarski's Undefinability of Truth Theorem**, demonstrating that this separation is mathematically *inescapable*: no arithmetically expressive language can contain a formula defining its own set of true sentences!

## Coincidence, Sentences, Entailment, and the Substitution Lemma

A variable assignment $s: \mathrm{Var} \to M$ assigns values to infinitely many variables, yet any given formula $\varphi$ only mentions finitely many of them—and its bound variables are merely dummy placeholders. Intuitively, whether $\mathcal{M} \models \varphi[s]$ holds should depend *only* on the values $s$ assigns to the **free** variables of $\varphi$. Let us prove this fundamental property rigorously.

> [!theorem] Lemma: Coincidence Lemma
> Let $\mathcal{M}$ be an $\mathcal{L}$-structure and let $s_1, s_2: \mathrm{Var} \to M$ be two variable assignments.
> 1. For every $\mathcal{L}$-term $t$, if $s_1(x) = s_2(x)$ for all $x \in \mathrm{Var}(t)$, then $t^{\mathcal{M}}[s_1] = t^{\mathcal{M}}[s_2]$.
> 2. For every $\mathcal{L}$-formula $\varphi$, if $s_1(x) = s_2(x)$ for all $x \in \mathrm{FV}(\varphi)$, then
>    $$
>    \mathcal{M} \models \varphi[s_1] \iff \mathcal{M} \models \varphi[s_2].
>    $$

**Proof:**
1. We proceed by structural induction on $t \in \mathrm{Term}_{\mathcal{L}}$.
   - If $t = x \in \mathrm{Var}$, then $x \in \mathrm{Var}(t)$, so $t^{\mathcal{M}}[s_1] = s_1(x) = s_2(x) = t^{\mathcal{M}}[s_2]$.
   - If $t = c \in \mathcal{C}$, then $t^{\mathcal{M}}[s_1] = c^{\mathcal{M}} = t^{\mathcal{M}}[s_2]$.
   - If $t = f(t_1, \dots, t_n)$, then $\mathrm{Var}(t_i) \subseteq \mathrm{Var}(t)$ for each $i = 1, \dots, n$. Thus $s_1$ and $s_2$ agree on each $\mathrm{Var}(t_i)$, so by the induction hypothesis $t_i^{\mathcal{M}}[s_1] = t_i^{\mathcal{M}}[s_2]$ for all $i$. Applying $f^{\mathcal{M}}$ gives $t^{\mathcal{M}}[s_1] = t^{\mathcal{M}}[s_2]$.

2. We proceed by structural induction on $\varphi \in \mathrm{Form}_{\mathcal{L}}$.
   - *Atomic formulas:* Suppose $\varphi = (t_1 = t_2)$. Since $\mathrm{Var}(t_1) \cup \mathrm{Var}(t_2) = \mathrm{FV}(\varphi)$, part 1 yields $t_1^{\mathcal{M}}[s_1] = t_1^{\mathcal{M}}[s_2]$ and $t_2^{\mathcal{M}}[s_1] = t_2^{\mathcal{M}}[s_2]$, whence $\mathcal{M} \models (t_1 = t_2)[s_1] \iff \mathcal{M} \models (t_1 = t_2)[s_2]$. The case $\varphi = R(t_1, \dots, t_n)$ is completely analogous.
   - *Negation and implication:* For $\varphi = \neg \psi$, $\mathrm{FV}(\psi) = \mathrm{FV}(\varphi)$, so the induction hypothesis directly gives $\mathcal{M} \models (\neg \psi)[s_1] \iff \mathcal{M} \models (\neg \psi)[s_2]$. For $\varphi = \psi \to \chi$, both $\mathrm{FV}(\psi)$ and $\mathrm{FV}(\chi)$ are subsets of $\mathrm{FV}(\varphi)$, so the induction hypothesis applies to both $\psi$ and $\chi$, yielding the result by clause 4 of Tarski's definition.
   - *Universal quantification:* Suppose $\varphi = \forall x \, \psi$, and assume $s_1(y) = s_2(y)$ for all $y \in \mathrm{FV}(\forall x \, \psi) = \mathrm{FV}(\psi) \setminus \{x\}$. Fix an arbitrary element $a \in M$, and compare the modified assignments $s_1[x \mapsto a]$ and $s_2[x \mapsto a]$ on $\mathrm{FV}(\psi)$:
     - For $y = x$, both assignments give $a$;
     - For $y \in \mathrm{FV}(\psi) \setminus \{x\}$, both assignments agree with $s_1(y) = s_2(y)$.
     Hence $s_1[x \mapsto a]$ and $s_2[x \mapsto a]$ agree on *all* of $\mathrm{FV}(\psi)$. By the induction hypothesis applied to $\psi$,
     $$
     \mathcal{M} \models \psi\bigl[s_1[x \mapsto a]\bigr] \iff \mathcal{M} \models \psi\bigl[s_2[x \mapsto a]\bigr].
     $$
     Since $a \in M$ was arbitrary, clause 5 of Tarski's definition gives $\mathcal{M} \models (\forall x \, \psi)[s_1] \iff \mathcal{M} \models (\forall x \, \psi)[s_2]$. $\blacksquare$

The Coincidence Lemma delivers two immediate and indispensable consequences. First, for any closed term $t$, its value $t^{\mathcal{M}}[s]$ does not depend on $s$ at all, so we write simply $t^{\mathcal{M}}$. Second, for any **sentence** $\sigma \in \mathrm{Sent}_{\mathcal{L}}$, $\mathrm{FV}(\sigma) = \emptyset$, so any two assignments vacuously agree on $\mathrm{FV}(\sigma)$! Thus either $\mathcal{M} \models \sigma[s]$ holds for *every* assignment $s$, or it holds for *no* assignment $s$. (Because $M \neq \emptyset$, at least one assignment $s: \mathrm{Var} \to M$ always exists.)

> [!abstract] Definition: Truth in a Structure, Models, Validity, and Semantic Entailment
> 1. For an $\mathcal{L}$-sentence $\sigma$ and an $\mathcal{L}$-structure $\mathcal{M}$, we write $\mathcal{M} \models \sigma$ (read "$\sigma$ is **true** in $\mathcal{M}$" or "$\mathcal{M}$ is a **model** of $\sigma$") if $\mathcal{M} \models \sigma[s]$ for some (equivalently, every) assignment $s: \mathrm{Var} \to M$. More generally, for an arbitrary formula $\varphi$, we write $\mathcal{M} \models \varphi$ (read "$\varphi$ is **universally true** in $\mathcal{M}$") if $\mathcal{M} \models \varphi[s]$ for *every* assignment $s$ (equivalently, $\mathcal{M} \models \forall \varphi$).
> 2. If $\mathrm{FV}(\varphi) \subseteq \{x_1, \dots, x_k\}$ and $a_1, \dots, a_k \in M$, we write $\mathcal{M} \models \varphi[a_1, \dots, a_k]$ to mean $\mathcal{M} \models \varphi[s]$ for any assignment $s$ satisfying $s(x_i) = a_i$ for $1 \le i \le k$.
> 3. Given a set of formulas $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$, we write $\mathcal{M} \models \Gamma[s]$ if $\mathcal{M} \models \gamma[s]$ for all $\gamma \in \Gamma$, and $\mathcal{M} \models \Gamma$ ("$\mathcal{M}$ is a **model** of $\Gamma$") if $\mathcal{M} \models \gamma$ for all $\gamma \in \Gamma$.
> 4. A formula $\varphi$ is **logically valid** (written $\models \varphi$) if $\mathcal{M} \models \varphi[s]$ for every $\mathcal{L}$-structure $\mathcal{M}$ and every assignment $s: \mathrm{Var} \to M$.
> 5. A set of formulas $\Gamma$ is **satisfiable** if there exist an $\mathcal{L}$-structure $\mathcal{M}$ and an assignment $s: \mathrm{Var} \to M$ such that $\mathcal{M} \models \Gamma[s]$. (For a set of sentences $\Gamma$, this simply says $\Gamma$ has a model.)
> 6. Given $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$ and $\varphi \in \mathrm{Form}_{\mathcal{L}}$, we say $\Gamma$ **semantically entails** $\varphi$ (written $\Gamma \models \varphi$) if for every $\mathcal{L}$-structure $\mathcal{M}$ and every assignment $s: \mathrm{Var} \to M$,
>    $$
>    \mathcal{M} \models \Gamma[s] \implies \mathcal{M} \models \varphi[s].
>    $$
>    (When $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ and $\varphi \in \mathrm{Sent}_{\mathcal{L}}$, this reduces to: every model of $\Gamma$ is a model of $\varphi$.)
> 7. Two formulas $\varphi, \psi$ are **logically equivalent** if $\models \varphi \leftrightarrow \psi$, i.e., $\mathcal{M} \models \varphi[s] \iff \mathcal{M} \models \psi[s]$ for every $\mathcal{M}$ and $s$.
> 8. The **complete theory** of an $\mathcal{L}$-structure $\mathcal{M}$ is the set of all sentences true in $\mathcal{M}$:
>    $$
>    \mathrm{Th}(\mathcal{M}) := \{\sigma \in \mathrm{Sent}_{\mathcal{L}} \mid \mathcal{M} \models \sigma\}.
>    $$

Now we prove the second semantic cornerstone: the **Substitution Lemma**. This theorem bridges our syntactic operation $\varphi[t/x]$ from Section 2.1 with our semantic operation $s[x \mapsto a]$ from Section 2.2—and reveals *precisely* why our substitutability condition is the exact mathematical guard against variable capture!

> [!theorem] Lemma: Substitution Lemma
> Let $\mathcal{M}$ be an $\mathcal{L}$-structure, $s: \mathrm{Var} \to M$ an assignment, $x \in \mathrm{Var}$, and $t \in \mathrm{Term}_{\mathcal{L}}$. Let $a := t^{\mathcal{M}}[s] \in M$.
> 1. For every $\mathcal{L}$-term $u$,
>    $$
>    (u[t/x])^{\mathcal{M}}[s] = u^{\mathcal{M}}\bigl[s[x \mapsto a]\bigr].
>    $$
> 2. For every $\mathcal{L}$-formula $\varphi$, **if $t$ is substitutable for $x$ in $\varphi$**, then
>    $$
>    \mathcal{M} \models (\varphi[t/x])[s] \iff \mathcal{M} \models \varphi\bigl[s[x \mapsto a]\bigr].
>    $$

**Proof:**
1. We induct on the structure of $u \in \mathrm{Term}_{\mathcal{L}}$.
   - If $u = x$, then $(x[t/x])^{\mathcal{M}}[s] = t^{\mathcal{M}}[s] = a = (s[x \mapsto a])(x) = x^{\mathcal{M}}[s[x \mapsto a]]$.
   - If $u = y \neq x$, then $(y[t/x])^{\mathcal{M}}[s] = y^{\mathcal{M}}[s] = s(y) = (s[x \mapsto a])(y) = y^{\mathcal{M}}[s[x \mapsto a]]$.
   - If $u = c \in \mathcal{C}$, both sides equal $c^{\mathcal{M}}$.
   - If $u = f(u_1, \dots, u_n)$, then by the induction hypothesis on each $u_i$,
     $$
     \begin{aligned}
     \bigl(f(u_1, \dots, u_n)[t/x]\bigr)^{\mathcal{M}}[s] &= f^{\mathcal{M}}\bigl((u_1[t/x])^{\mathcal{M}}[s], \dots, (u_n[t/x])^{\mathcal{M}}[s]\bigr) \\
     &= f^{\mathcal{M}}\bigl(u_1^{\mathcal{M}}[s[x \mapsto a]], \dots, u_n^{\mathcal{M}}[s[x \mapsto a]]\bigr) \\
     &= \bigl(f(u_1, \dots, u_n)\bigr)^{\mathcal{M}}\bigl[s[x \mapsto a]\bigr].
     \end{aligned}
     $$

2. We induct on the structure of $\varphi \in \mathrm{Form}_{\mathcal{L}}$ (quantifying over *all* assignments $s: \mathrm{Var} \to M$ simultaneously in our induction hypothesis!).
   - *Atomic formulas:* If $\varphi = (u_1 = u_2)$, then by part 1,
     $$
     \begin{aligned}
     \mathcal{M} \models ((u_1 = u_2)[t/x])[s] &\iff (u_1[t/x])^{\mathcal{M}}[s] = (u_2[t/x])^{\mathcal{M}}[s] \\
     &\iff u_1^{\mathcal{M}}[s[x \mapsto a]] = u_2^{\mathcal{M}}[s[x \mapsto a]] \\
     &\iff \mathcal{M} \models (u_1 = u_2)[s[x \mapsto a]].
     \end{aligned}
     $$
     The case $\varphi = R(u_1, \dots, u_n)$ follows identically from part 1.
   - *Negation and implication:* If $\varphi = \neg \psi$ or $\varphi = \psi \to \chi$, substitutability of $t$ for $x$ in $\varphi$ passes directly to $\psi$ (and $\chi$), and the equivalence follows immediately from the induction hypothesis and Tarski's clauses 3 and 4.
   - *Universal quantification:* Suppose $\varphi = \forall y \, \psi$ and $t$ is substitutable for $x$ in $\forall y \, \psi$. We split into the two cases from clause 4 of the definition of substitutability:
     - **Case 1:** $x \notin \mathrm{FV}(\forall y \, \psi)$. Then either $x = y$ or $x \notin \mathrm{FV}(\psi)$. In both subcases, $(\forall y \, \psi)[t/x] = \forall y \, \psi$ (using the fact that $x \notin \mathrm{FV}(\psi) \implies \psi[t/x] = \psi$, which you prove rigorously in Problem 2.1.2). Furthermore, the assignments $s$ and $s[x \mapsto a]$ agree on all variables other than $x$, and hence on all of $\mathrm{FV}(\forall y \, \psi)$. By the Coincidence Lemma,
       $$
       \mathcal{M} \models ((\forall y \, \psi)[t/x])[s] \iff \mathcal{M} \models (\forall y \, \psi)[s] \iff \mathcal{M} \models (\forall y \, \psi)\bigl[s[x \mapsto a]\bigr].
       $$
     - **Case 2:** $x \in \mathrm{FV}(\forall y \, \psi)$. Then $x \neq y$, and by substitutability we have **both** $y \notin \mathrm{Var}(t)$ **and** $t$ is substitutable for $x$ in $\psi$. Since $x \neq y$, we have $(\forall y \, \psi)[t/x] = \forall y \, (\psi[t/x])$. Now fix an arbitrary element $b \in M$, and consider the modified assignment $s' := s[y \mapsto b]$. Because $y \notin \mathrm{Var}(t)$, the assignments $s'$ and $s$ agree on all variables in $\mathrm{Var}(t)$, so by Part 1 of the Coincidence Lemma:
       $$
       t^{\mathcal{M}}[s'] = t^{\mathcal{M}}\bigl[s[y \mapsto b]\bigr] = t^{\mathcal{M}}[s] = a.
       $$
       Applying the induction hypothesis to $\psi$ with the assignment $s'$ yields
       $$
       \mathcal{M} \models (\psi[t/x])\bigl[s[y \mapsto b]\bigr] \iff \mathcal{M} \models \psi\bigl[(s[y \mapsto b])[x \mapsto a]\bigr].
       $$
       Because $x \neq y$, updating $y$ then $x$ produces the exact same function as updating $x$ then $y$: $(s[y \mapsto b])[x \mapsto a] = (s[x \mapsto a])[y \mapsto b]$. Quantifying over all $b \in M$ therefore gives
       $$
       \begin{aligned}
       \mathcal{M} \models ((\forall y \, \psi)[t/x])[s] &\iff \forall b \in M, \; \mathcal{M} \models (\psi[t/x])\bigl[s[y \mapsto b]\bigr] \\
       &\iff \forall b \in M, \; \mathcal{M} \models \psi\bigl[(s[x \mapsto a])[y \mapsto b]\bigr] \\
       &\iff \mathcal{M} \models (\forall y \, \psi)\bigl[s[x \mapsto a]\bigr].
       \end{aligned}
       $$
       This completes the induction. $\blacksquare$

Look back at Case 2 of that proof! You can see with surgical clarity why we insisted on $y \notin \mathrm{Var}(t)$ in the definition of substitutability: it is the *exact* hypothesis that keeps the value $t^{\mathcal{M}}[s[y \mapsto b]]$ frozen at $a = t^{\mathcal{M}}[s]$ while the inner quantifier varies $b$ over $M$! If $y$ occurred in $t$, the denotation of $t$ would shift as $b$ varied, shattering the equivalence.

## Structure-Preserving Maps and the Isomorphism Lemma

In abstract algebra, you already know that isomorphic groups or rings share all structural properties. In first-order logic, we can make this insight completely precise for *arbitrary* signatures $\mathcal{L}$, and test how faithfully first-order sentences distinguish non-isomorphic structures.

> [!abstract] Definition: Homomorphisms, Embeddings, Isomorphisms, and Elementary Equivalence
> Let $\mathcal{M}$ and $\mathcal{N}$ be $\mathcal{L}$-structures with domains $M$ and $N$, and let $h: M \to N$ be a function.
> 1. $h$ is a **homomorphism** (written $h: \mathcal{M} \to \mathcal{N}$) if:
>    - $h(c^{\mathcal{M}}) = c^{\mathcal{N}}$ for every $c \in \mathcal{C}$;
>    - $h\bigl(f^{\mathcal{M}}(a_1, \dots, a_n)\bigr) = f^{\mathcal{N}}\bigl(h(a_1), \dots, h(a_n)\bigr)$ for every $n$-ary $f \in \mathcal{F}$ and all $a_1, \dots, a_n \in M$;
>    - $(a_1, \dots, a_n) \in R^{\mathcal{M}} \implies \bigl(h(a_1), \dots, h(a_n)\bigr) \in R^{\mathcal{N}}$ for every $n$-ary $R \in \mathcal{R}$ and all $a_1, \dots, a_n \in M$.
> 2. $h$ is an **embedding** (written $h: \mathcal{M} \hookrightarrow \mathcal{N}$) if $h$ is an injective homomorphism that also *reflects* every relation:
>    $$
>    (a_1, \dots, a_n) \in R^{\mathcal{M}} \iff \bigl(h(a_1), \dots, h(a_n)\bigr) \in R^{\mathcal{N}}.
>    $$
>    When $M \subseteq N$ and the inclusion map $\iota: M \hookrightarrow N$ is an embedding, we call $\mathcal{M}$ a **substructure** of $\mathcal{N}$ (written $\mathcal{M} \subseteq \mathcal{N}$).
> 3. $h$ is an **isomorphism** if $h$ is a surjective embedding (equivalently, a bijective homomorphism whose inverse $h^{-1}: N \to M$ is also a homomorphism). If an isomorphism exists between $\mathcal{M}$ and $\mathcal{N}$, we write $\mathcal{M} \cong \mathcal{N}$. An isomorphism from $\mathcal{M}$ to itself is an **automorphism** of $\mathcal{M}$.
> 4. $\mathcal{M}$ and $\mathcal{N}$ are **elementarily equivalent** (written $\mathcal{M} \equiv \mathcal{N}$) if they satisfy the exact same $\mathcal{L}$-sentences, i.e., $\mathrm{Th}(\mathcal{M}) = \mathrm{Th}(\mathcal{N})$:
>    $$
>    \text{for every } \sigma \in \mathrm{Sent}_{\mathcal{L}}, \quad \mathcal{M} \models \sigma \iff \mathcal{N} \models \sigma.
>    $$

Can any first-order sentence ever tell two isomorphic structures apart? No! Because first-order logic can talk only about the signature's constants, functions, relations, and identity—never about the "internal set-theoretic names" of domain elements—isomorphic structures satisfy the exact same first-order formulas.

> [!theorem] Theorem: Isomorphism Lemma
> Let $h: \mathcal{M} \to \mathcal{N}$ be an isomorphism of $\mathcal{L}$-structures.
> 1. For every $\mathcal{L}$-term $t$ and every assignment $s: \mathrm{Var} \to M$,
>    $$
>    h\bigl(t^{\mathcal{M}}[s]\bigr) = t^{\mathcal{N}}[h \circ s].
>    $$
> 2. For every $\mathcal{L}$-formula $\varphi$ and every assignment $s: \mathrm{Var} \to M$,
>    $$
>    \mathcal{M} \models \varphi[s] \iff \mathcal{N} \models \varphi[h \circ s].
>    $$
> 3. In particular, isomorphic structures are elementarily equivalent:
>    $$
>    \mathcal{M} \cong \mathcal{N} \implies \mathcal{M} \equiv \mathcal{N}.
>    $$

**Proof:**
1. We induct on the structure of $t \in \mathrm{Term}_{\mathcal{L}}$ (note that part 1 actually uses only the homomorphism properties of $h$!):
   - If $t = x \in \mathrm{Var}$, then $h(x^{\mathcal{M}}[s]) = h(s(x)) = (h \circ s)(x) = x^{\mathcal{N}}[h \circ s]$.
   - If $t = c \in \mathcal{C}$, then $h(c^{\mathcal{M}}[s]) = h(c^{\mathcal{M}}) = c^{\mathcal{N}} = c^{\mathcal{N}}[h \circ s]$.
   - If $t = f(t_1, \dots, t_n)$, then by the homomorphism property and the induction hypothesis:
     $$
     \begin{aligned}
     h\bigl((f(t_1, \dots, t_n))^{\mathcal{M}}[s]\bigr) &= h\bigl(f^{\mathcal{M}}(t_1^{\mathcal{M}}[s], \dots, t_n^{\mathcal{M}}[s])\bigr) \\
     &= f^{\mathcal{N}}\bigl(h(t_1^{\mathcal{M}}[s]), \dots, h(t_n^{\mathcal{M}}[s])\bigr) \\
     &= f^{\mathcal{N}}\bigl(t_1^{\mathcal{N}}[h \circ s], \dots, t_n^{\mathcal{N}}[h \circ s]\bigr) \\
     &= \bigl(f(t_1, \dots, t_n)\bigr)^{\mathcal{N}}[h \circ s].
     \end{aligned}
     $$

2. We induct on the structure of $\varphi \in \mathrm{Form}_{\mathcal{L}}$ (quantifying over all assignments $s: \mathrm{Var} \to M$):
   - *Equality $\varphi = (t_1 = t_2)$:* Using injectivity of $h$ and part 1,
     $$
     \begin{aligned}
     \mathcal{M} \models (t_1 = t_2)[s] &\iff t_1^{\mathcal{M}}[s] = t_2^{\mathcal{M}}[s] \\
     &\iff h\bigl(t_1^{\mathcal{M}}[s]\bigr) = h\bigl(t_2^{\mathcal{M}}[s]\bigr) \\
     &\iff t_1^{\mathcal{N}}[h \circ s] = t_2^{\mathcal{N}}[h \circ s] \\
     &\iff \mathcal{N} \models (t_1 = t_2)[h \circ s].
     \end{aligned}
     $$
   - *Relation $\varphi = R(t_1, \dots, t_n)$:* Using the biconditional embedding property of $h$ on $R$ and part 1,
     $$
     \begin{aligned}
     \mathcal{M} \models R(t_1, \dots, t_n)[s] &\iff \bigl(t_1^{\mathcal{M}}[s], \dots, t_n^{\mathcal{M}}[s]\bigr) \in R^{\mathcal{M}} \\
     &\iff \bigl(h(t_1^{\mathcal{M}}[s]), \dots, h(t_n^{\mathcal{M}}[s])\bigr) \in R^{\mathcal{N}} \\
     &\iff \bigl(t_1^{\mathcal{N}}[h \circ s], \dots, t_n^{\mathcal{N}}[h \circ s]\bigr) \in R^{\mathcal{N}} \\
     &\iff \mathcal{N} \models R(t_1, \dots, t_n)[h \circ s].
     \end{aligned}
     $$
   - *Negation and implication:* Direct from the induction hypothesis and clauses 3 and 4 of Tarski's definition.
   - *Universal quantification $\varphi = \forall x \, \psi$:* Observe first that for any $a \in M$, composing $h$ with the modified assignment $s[x \mapsto a]$ satisfies $h \circ (s[x \mapsto a]) = (h \circ s)[x \mapsto h(a)]$ (check on $x$: both give $h(a)$; check on $y \neq x$: both give $h(s(y))$). Now we use **surjectivity** of $h$—every $b \in N$ has the form $h(a)$ for some $a \in M$:
     $$
     \begin{aligned}
     \mathcal{M} \models (\forall x \, \psi)[s] &\iff \forall a \in M, \; \mathcal{M} \models \psi\bigl[s[x \mapsto a]\bigr] \\
     &\stackrel{\text{IH}}{\iff} \forall a \in M, \; \mathcal{N} \models \psi\bigl[h \circ (s[x \mapsto a])\bigr] \\
     &\iff \forall a \in M, \; \mathcal{N} \models \psi\bigl[(h \circ s)[x \mapsto h(a)]\bigr] \\
     &\iff \forall b \in N, \; \mathcal{N} \models \psi\bigl[(h \circ s)[x \mapsto b]\bigr] \\
     &\iff \mathcal{N} \models (\forall x \, \psi)[h \circ s].
     \end{aligned}
     $$

3. For any sentence $\sigma \in \mathrm{Sent}_{\mathcal{L}}$, pick any assignment $s: \mathrm{Var} \to M$ (which exists since $M \neq \emptyset$). Then $h \circ s: \mathrm{Var} \to N$ is an assignment in $\mathcal{N}$, so part 2 gives $\mathcal{M} \models \sigma \iff \mathcal{M} \models \sigma[s] \iff \mathcal{N} \models \sigma[h \circ s] \iff \mathcal{N} \models \sigma$. Thus $\mathcal{M} \equiv \mathcal{N}$. $\blacksquare$

Pause and ask the natural converse question: **Does $\mathcal{M} \equiv \mathcal{N}$ imply $\mathcal{M} \cong \mathcal{N}$?** In other words, if two structures agree on *every* first-order sentence, must they be isomorphic? For **finite** structures, the answer is *yes* (Problem 2.2.5). For **infinite** structures, the answer is a resounding **no**—and discovering *why* will be one of the centerpiece revelations of Sections 2.4 and 2.5!

> [!example] Example: Evaluating Tarskian Satisfaction in $(\mathbb{Z}, <)$ vs. $(\mathbb{Q}, <)$
> Work in the signature $\mathcal{L}_{<} = \{<\}$, and consider the sentence
> $$
> \sigma_{\mathrm{dense}} :\equiv \forall x \forall y \, \bigl(x < y \to \exists z \, (x < z \land z < y)\bigr)
> $$
> together with the open formula
> $$
> \varphi_{\mathrm{succ}}(x, y) :\equiv (x < y) \land \neg \exists z \, (x < z \land z < y).
> $$
> 1. Using Tarski's definition of satisfaction directly, verify that $(\mathbb{Q}, <) \models \sigma_{\mathrm{dense}}$ while $(\mathbb{Z}, <) \not\models \sigma_{\mathrm{dense}}$, and deduce that $(\mathbb{Z}, <) \not\cong (\mathbb{Q}, <)$.
> 2. Determine the binary relation $\{(a, b) \in M^2 \mid \mathcal{M} \models \varphi_{\mathrm{succ}}[a, b]\}$ defined by $\varphi_{\mathrm{succ}}$ in both $\mathcal{M} = (\mathbb{Z}, <)$ and $\mathcal{M} = (\mathbb{Q}, <)$.

**Solution:**
1. Let $\mathcal{Q} = (\mathbb{Q}, <)$ and $\mathcal{Z} = (\mathbb{Z}, <)$. Fix any assignment $s: \mathrm{Var} \to \mathbb{Q}$. By Tarski's clauses 5 and 4, $\mathcal{Q} \models \sigma_{\mathrm{dense}}[s]$ holds iff for all $a, b \in \mathbb{Q}$, letting $s_{a,b} := (s[x \mapsto a])[y \mapsto b]$,
   $$
   \mathcal{Q} \models (x < y)[s_{a,b}] \implies \mathcal{Q} \models (\exists z \, (x < z \land z < y))[s_{a,b}].
   $$
   Suppose $\mathcal{Q} \models (x < y)[s_{a,b}]$, meaning $a < b$ in $\mathbb{Q}$. Set $c := \frac{a+b}{2} \in \mathbb{Q}$. Then $a < c$ and $c < b$, so under the further modified assignment $s_{a,b}[z \mapsto c]$ we have both $s_{a,b}[z \mapsto c](x) = a < c = s_{a,b}[z \mapsto c](z)$ and $s_{a,b}[z \mapsto c](z) = c < b = s_{a,b}[z \mapsto c](y)$. Hence $\mathcal{Q} \models (x < z \land z < y)[s_{a,b}[z \mapsto c]]$, which establishes $\mathcal{Q} \models (\exists z \, (x < z \land z < y))[s_{a,b}]$. Because $a, b \in \mathbb{Q}$ were arbitrary, $\mathcal{Q} \models \sigma_{\mathrm{dense}}$.

   In contrast, consider $\mathcal{Z} = (\mathbb{Z}, <)$ and any assignment $s: \mathrm{Var} \to \mathbb{Z}$. Choose $a = 0 \in \mathbb{Z}$ and $b = 1 \in \mathbb{Z}$, and let $s_{0,1} := (s[x \mapsto 0])[y \mapsto 1]$. Then $\mathcal{Z} \models (x < y)[s_{0,1}]$ since $0 < 1$. However, there is **no** integer $c \in \mathbb{Z}$ satisfying $0 < c < 1$, so for every $c \in \mathbb{Z}$, $\mathcal{Z} \not\models (x < z \land z < y)[s_{0,1}[z \mapsto c]]$. Therefore $\mathcal{Z} \not\models (\exists z \, (x < z \land z < y))[s_{0,1}]$, making the implication false at $(0, 1)$, so $\mathcal{Z} \not\models \sigma_{\mathrm{dense}}$.

   Since $\sigma_{\mathrm{dense}} \in \mathrm{Th}(\mathcal{Q}) \setminus \mathrm{Th}(\mathcal{Z})$, we have $\mathcal{Z} \not\equiv \mathcal{Q}$. By the contrapositive of the Isomorphism Lemma, $(\mathbb{Z}, <) \not\cong (\mathbb{Q}, <)$.

2. Unpacking Tarski's clauses for $\varphi_{\mathrm{succ}}(x, y)$, we have $\mathcal{M} \models \varphi_{\mathrm{succ}}[a, b]$ iff $a < b$ and there is no $c \in M$ with $a < c < b$.
   - In $\mathcal{Z} = (\mathbb{Z}, <)$, there is no integer strictly between $a$ and $b$ (with $a < b$) iff $b = a + 1$. Thus $\varphi_{\mathrm{succ}}$ defines the graph of the successor function $\{(n, n+1) \mid n \in \mathbb{Z}\}$!
   - In $\mathcal{Q} = (\mathbb{Q}, <)$, whenever $a < b$, the midpoint $c = \frac{a+b}{2}$ always lies strictly between them. Hence $\varphi_{\mathrm{succ}}$ defines the empty relation $\emptyset$ in $\mathcal{Q}$. $\blacksquare$

> [!example] Example: Embeddings vs. Isomorphisms, and Distinguishing $\mathcal{M} \equiv \mathcal{N}$ from $\mathcal{M} \cong \mathcal{N}$
> 1. Verify that the inclusion map $\iota: \mathbb{Z} \hookrightarrow \mathbb{Q}$ is an embedding of $(\mathbb{Z}, <)$ into $(\mathbb{Q}, <)$, yet fails to preserve satisfaction of $\sigma_{\mathrm{dense}}$. Explain which exact hypothesis of the Isomorphism Lemma fails here.
> 2. Explain why $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ are **not** isomorphic, and note how this previews the strict gap between $\mathcal{M} \cong \mathcal{N}$ and $\mathcal{M} \equiv \mathcal{N}$.

**Solution:**
1. The signature $\mathcal{L}_{<} = \{<\}$ has no constants or function symbols, only the binary relation symbol $<$. The inclusion map $\iota(n) = n$ from $\mathbb{Z}$ to $\mathbb{Q}$ is injective, and for all $m, n \in \mathbb{Z}$ we have $m <^{\mathbb{Z}} n \iff \iota(m) <^{\mathbb{Q}} \iota(n)$. Thus $\iota$ is an embedding, making $(\mathbb{Z}, <)$ a substructure of $(\mathbb{Q}, <)$. Yet as proved in the previous example, $(\mathbb{Z}, <) \not\models \sigma_{\mathrm{dense}}$ while $(\mathbb{Q}, <) \models \sigma_{\mathrm{dense}}$.

   Why did the Isomorphism Lemma fail for $\iota$? Look back at the proof of the Isomorphism Lemma: injectivity and relation-reflection sufficed for all *atomic* (and hence all quantifier-free) formulas, **but the $\forall$ quantifier step strictly required surjectivity of $h$**! Because $\iota(\mathbb{Z}) = \mathbb{Z}$ misses non-integer rationals like $\frac{1}{2}$, an existential quantifier $\exists z \, (0 < z \land z < 1)$ can find a witness in $\mathbb{Q}$ that does not lie in the image of $\iota$.

2. Can $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ be isomorphic? Any isomorphism $h: \mathbb{Q} \to \mathbb{R}$ would in particular be a bijection between $\mathbb{Q}$ and $\mathbb{R}$. Because $\mathbb{Q}$ is countable while $\mathbb{R}$ is uncountable (Cantor's Theorem, which we will prove rigorously in Chapter 5), no bijection exists, so $(\mathbb{Q}, <) \not\cong (\mathbb{R}, <)$.

   Yet—astonishingly—we will prove in Section 2.5 (Problem 2.5.6, using the Łoś–Vaught Test!) that $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ satisfy the **exact same first-order sentences** in $\mathcal{L}_{<}$:
   $$
   (\mathbb{Q}, <) \equiv (\mathbb{R}, <), \quad \text{even though} \quad (\mathbb{Q}, <) \not\cong (\mathbb{R}, <).
   $$
   You might pause and ask: *"Wait—doesn't $\mathbb{R}$ satisfy the Completeness Axiom (every nonempty bounded-above subset has a least upper bound), whereas $\mathbb{Q}$ does not?"* Precisely! And the fact that $(\mathbb{Q}, <) \equiv (\mathbb{R}, <)$ will prove that **Dedekind completeness cannot be expressed by any set of first-order sentences** in $\mathcal{L}_{<}$, because quantifying over "every nonempty subset" is *second-order*! Thus $\mathcal{M} \cong \mathcal{N}$ is strictly stronger than $\mathcal{M} \equiv \mathcal{N}$ in the infinite realm. $\blacksquare$

> [!figure] Figure Placeholder: Figure 2.2 - Embeddings, Isomorphisms, and Elementary Equivalence on $(\mathbb{Z}, <)$, $(\mathbb{Q}, <)$, and $(\mathbb{R}, <)$
> *Comparison of discrete $(\mathbb{Z}, <)$, dense countable $(\mathbb{Q}, <)$, and continuous $(\mathbb{R}, <)$ showing the non-surjective embedding $\iota : \mathbb{Z} \hookrightarrow \mathbb{Q}$, density status, immediate-successor definability, and pairwise $\equiv$ vs. $\cong$ relations.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch02 - First-Order Logic/fig_2_2_embedding_vs_isomorphism/fig_2_2_embedding_vs_isomorphism.webp`

## 2.2 Exercises

### Problem 2.2.1: Simultaneous Substitution Lemma and Breakdown Without Substitutability

> [!abstract] Problem Statement
> 1. State the exact condition for a pair of terms $(t_1, t_2)$ to be *simultaneously substitutable* for distinct variables $(x_1, x_2)$ in a formula $\varphi$, and prove by structural induction the **Simultaneous Substitution Lemma**: if $(t_1, t_2)$ is simultaneously substitutable for $(x_1, x_2)$ in $\varphi$, then for every $\mathcal{L}$-structure $\mathcal{M}$ and assignment $s: \mathrm{Var} \to M$,
>    $$
>    \mathcal{M} \models \bigl(\varphi[t_1/x_1, t_2/x_2]\bigr)[s] \iff \mathcal{M} \models \varphi\bigl[(s[x_1 \mapsto t_1^{\mathcal{M}}[s]])[x_2 \mapsto t_2^{\mathcal{M}}[s]]\bigr].
>    $$
> 2. Construct an explicit $\mathcal{L}_A$-formula $\varphi$, variable $x$, term $t$, and assignment $s$ in $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ such that $t$ is **not** substitutable for $x$ in $\varphi$ and the biconditional of the Substitution Lemma fails (compute the truth values of both sides explicitly).

### Problem 2.2.2: Automorphisms Preserve Definable Relations

> [!abstract] Problem Statement
> Let $\mathcal{M}$ be an $\mathcal{L}$-structure with domain $M$. A subset $A \subseteq M^k$ ($k \ge 1$) is said to be **definable (without parameters)** in $\mathcal{M}$ if there exists an $\mathcal{L}$-formula $\varphi(x_1, \dots, x_k)$ with $\mathrm{FV}(\varphi) \subseteq \{x_1, \dots, x_k\}$ such that for all $a_1, \dots, a_k \in M$,
> $$
> (a_1, \dots, a_k) \in A \iff \mathcal{M} \models \varphi[a_1, \dots, a_k].
> $$
> 1. Using the Isomorphism Lemma, prove that if $A \subseteq M^k$ is definable without parameters in $\mathcal{M}$ and $h: \mathcal{M} \to \mathcal{M}$ is any automorphism of $\mathcal{M}$, then $A$ is invariant under $h$:
>    $$
>    (a_1, \dots, a_k) \in A \iff \bigl(h(a_1), \dots, h(a_k)\bigr) \in A.
>    $$
> 2. Use part 1 to prove that in $(\mathbb{Z}, <)$, no singleton $\{n\}$ ($n \in \mathbb{Z}$) is definable without parameters.
> 3. Use part 1 to prove that in $(\mathbb{R}, <)$, the graph of addition $\{(a, b, c) \in \mathbb{R}^3 \mid a + b = c\}$ is **not** definable without parameters.

### Problem 2.2.3: Definability in $(\mathbb{R}, +, \cdot)$, $(\mathbb{C}, +, \cdot)$, and $(\mathbb{Z}, +)$

> [!abstract] Problem Statement
> 1. Prove that the strict order relation $\{(a, b) \in \mathbb{R}^2 \mid a < b\}$ **is** definable without parameters in the ring structure $(\mathbb{R}, +, \cdot)$ (in the signature $\mathcal{L} = \{+, \cdot\}$).
> 2. Using Problem 2.2.2 and an appropriate automorphism, prove that the strict order relation $\{(a, b) \in \mathbb{Z}^2 \mid a < b\}$ is **not** definable without parameters in the additive group $(\mathbb{Z}, +)$.
> 3. Using Problem 2.2.2 and complex conjugation, prove that the singleton $\{i\}$ is **not** definable without parameters in the field structure $(\mathbb{C}, +, \cdot)$.

### Problem 2.2.4: Substructures and Preservation of Universal and Existential Formulas

> [!abstract] Problem Statement
> Let $\mathcal{M}$ be a substructure of $\mathcal{N}$ ($\mathcal{M} \subseteq \mathcal{N}$).
> 1. Prove by structural induction that for every quantifier-free $\mathcal{L}$-formula $\theta$ and every assignment $s: \mathrm{Var} \to M$,
>    $$
>    \mathcal{M} \models \theta[s] \iff \mathcal{N} \models \theta[s].
>    $$
> 2. A formula is **universal** if it has the form $\forall x_1 \dots \forall x_k \, \theta$ with $\theta$ quantifier-free, and **existential** if it has the form $\exists x_1 \dots \exists x_k \, \theta$ with $\theta$ quantifier-free. Deduce from part 1 that for every universal sentence $\sigma_{\forall}$ and every existential sentence $\sigma_{\exists}$:
>    $$
>    \mathcal{N} \models \sigma_{\forall} \implies \mathcal{M} \models \sigma_{\forall}, \qquad \text{and} \qquad \mathcal{M} \models \sigma_{\exists} \implies \mathcal{N} \models \sigma_{\exists}.
>    $$
> 3. Exhibit a substructure $\mathcal{M} \subseteq \mathcal{N}$ together with a universal sentence and an existential sentence showing that neither implication in part 2 reverses in general.

### Problem 2.2.5: Elementary Equivalence Implies Isomorphism for Finite Structures

> [!abstract] Problem Statement
> Let $\mathcal{L}$ be an arbitrary (possibly infinite!) first-order signature, and let $\mathcal{M}$ and $\mathcal{N}$ be $\mathcal{L}$-structures such that the domain $M$ is finite and $\mathcal{M} \equiv \mathcal{N}$. Prove that $\mathcal{M} \cong \mathcal{N}$. (First prove $|M| = |N| = n$, and then consider the finite set of all $n!$ bijections from $M$ to $N$.)

### Problem 2.2.6: Why First-Order Structures Must Have Nonempty Domains

> [!abstract] Problem Statement
> Suppose we temporarily relax the definition of an $\mathcal{L}$-structure to permit the empty domain $M = \emptyset$ (assuming $\mathcal{C} = \emptyset$). In an empty domain, there are no elements $a \in M$ and no variable assignments $s: \mathrm{Var} \to \emptyset$, yet we can still evaluate closed formulas by extending Tarski's clauses vacuously (so every universal sentence $\forall x \, \varphi$ holds vacuously, and every existential sentence $\exists x \, \varphi$ is false).
> 1. Under this convention, evaluate the truth values in the empty structure of each of the following sentences:
>    - (a) $\exists x \, (x = x)$,
>    - (b) $(\forall x \, R(x)) \to (\exists x \, R(x))$,
>    - (c) $(\forall x \, (R(x) \to \sigma)) \to ((\forall x \, R(x)) \to \sigma)$, where $\sigma$ is a false sentence,
>    - (d) $(\forall x \, (\sigma \to R(x))) \to (\sigma \to \forall x \, R(x))$, where $\sigma$ is a true sentence.
> 2. Give an example of two sentences $\alpha, \beta$ that are logically equivalent over all nonempty structures—specifically, one in Prenex Normal Form and one not—whose truth values **disagree** in the empty structure.

---

# 2.3 First-Order Deduction and Soundness

In Section 2.2, we defined semantic entailment $\Gamma \models \varphi$: a formula $\varphi$ follows semantically from $\Gamma$ if it holds under every assignment in every structure satisfying $\Gamma$. That definition quantifies over the proper class of *all* mathematical structures—a vast, uncheckable universe. To actually *prove* theorems in mathematics, we need a finite, purely mechanical, syntactic notion of proof: $\Gamma \vdash \varphi$.

In Chapter 1, we met our Hilbert-style propositional calculus $\mathcal{H}_0$, built from the three axiom schemes (L1)–(L3) and Modus Ponens. We now extend $\mathcal{H}_0$ to our **First-Order Hilbert Calculus $\mathcal{H}_1$** by adding just two quantifier axiom schemes, four equality axiom schemes, and one new inference rule—**Generalization**. Despite its austere economy, we will prove in Section 2.4 that this tiny system captures *every* valid first-order inference in all of mathematics!

## The First-Order Hilbert Calculus $\mathcal{H}_1$

Let $\mathcal{L}$ be a fixed first-order signature. The logical axioms of $\mathcal{H}_1$ (also written $\mathcal{H}_1(\mathcal{L})$ when we wish to emphasize the underlying language) are all formulas matching the following schemes.

> [!abstract] Definition: Logical Axioms of $\mathcal{H}_1$
> For all $\mathcal{L}$-formulas $\varphi, \psi, \chi$, all variables $x, y, z, x_1, \dots, x_n, y_1, \dots, y_n \in \mathrm{Var}$, and all $\mathcal{L}$-terms $t$, the **logical axioms** of $\mathcal{H}_1$ are:
>
> **Propositional Axiom Schemes:**
> - **(L1)** $\varphi \to (\psi \to \varphi)$
> - **(L2)** $(\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$
> - **(L3)** $(\neg \varphi \to \neg \psi) \to (\psi \to \varphi)$
>
> **Quantifier Axiom Schemes:**
> - **(Q1)** $(\forall x \, \varphi) \to \varphi[t/x]$, whenever $t$ is **substitutable for $x$ in $\varphi$**.
> - **(Q2)** $(\forall x \, (\varphi \to \psi)) \to (\varphi \to \forall x \, \psi)$, whenever **$x \notin \mathrm{FV}(\varphi)$**.
>
> **Equality Axiom Schemes:**
> - **(E1)** $x = x$
> - **(E2)** $x = y \to y = x$
> - **(E3)** $(x = y \land y = z) \to x = z$
> - **(E4)** For each $n$-ary function symbol $f \in \mathcal{F}$ and each $n$-ary relation symbol $R \in \mathcal{R}$:
>   $$
>   (x_1 = y_1 \land \dots \land x_n = y_n) \to f(x_1, \dots, x_n) = f(y_1, \dots, y_n),
>   $$
>   $$
>   (x_1 = y_1 \land \dots \land x_n = y_n) \to \bigl(R(x_1, \dots, x_n) \to R(y_1, \dots, y_n)\bigr).
>   $$
>   (Here conjunctions of length $n \ge 2$ associate to the left, and for $n = 1$ the antecedent is simply $x_1 = y_1$.)

Let us pause to check the intuition behind the two quantifier axioms. Axiom **(Q1)** is *Universal Instantiation*: if $\varphi$ holds for *every* object, then it holds for the specific object denoted by $t$—provided $t$ does not suffer variable capture! Axiom **(Q2)** says that if $\varphi$ does not depend on $x$ at all ($x \notin \mathrm{FV}(\varphi)$), and $\varphi \to \psi$ holds for every $x$, then assuming $\varphi$ forces $\psi$ to hold for every $x$. Notice also an immediate gift from Chapter 1: because (L1)–(L3) and Modus Ponens contain our complete propositional system $\mathcal{H}_0$, **every first-order substitution instance of a propositional tautology** (obtained by substituting arbitrary $\mathcal{L}$-formulas for propositional variables) is derivable from $\emptyset$ using only (L1)–(L3) and Modus Ponens! We will freely invoke such *tautological instances* (like $\varphi \to \varphi$, double negation $\neg\neg\varphi \leftrightarrow \varphi$, contraposition, and conjunction/disjunction laws) without re-expanding their propositional proofs from Chapter 1.

Now comes the most delicate point in formulating first-order deduction: **the Generalization rule**. In mathematics, if we prove a formula $\varphi(x)$ for a completely arbitrary $x$—meaning without making any special hypothesis about $x$—we are entitled to conclude $\forall x \, \varphi(x)$. So when proving pure theorems from $\emptyset$ (or from a set $\Gamma$ of *sentences*, which have no free variables), the rule
$$
\text{from } \varphi, \text{ infer } \forall x \, \varphi \quad (\text{Generalization, Gen})
$$
is completely sound.

**What if $\Gamma$ contains open formulas with free variables?** Suppose $\Gamma = \{x = 0\}$. Under the variable assignment $s(x) = 0$ in $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$, the premise $x = 0$ is satisfied. If we naively applied Generalization to $x = 0$, we would infer $\forall x \, (x = 0)$—asserting that *every natural number equals zero*! That single reckless step destroys **both** Soundness (since $\{x = 0\} \not\models \forall x \, (x = 0)$) and the Deduction Theorem (since $\not\vdash (x = 0) \to \forall x \, (x = 0)$)!

How do we keep Generalization 100% rigorous when open premises are present? By tracking which premises from $\Gamma$ each line of a derivation actually depends on, and forbidding Generalization on any variable that occurs free in an active premise!

> [!abstract] Definition: Derivations in $\mathcal{H}_1$ ($\Gamma \vdash \varphi$)
> Let $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$ be a set of $\mathcal{L}$-formulas (called **premises** or **non-logical axioms**) and $\varphi \in \mathrm{Form}_{\mathcal{L}}$. A **derivation** (or **formal proof**) of $\varphi$ from $\Gamma$ in $\mathcal{H}_1$ is a finite sequence of pairs
> $$
> (\psi_1, D_1), \, (\psi_2, D_2), \, \dots, \, (\psi_n, D_n)
> $$
> with $n \ge 1$, $\psi_n = \varphi$, and each $D_i$ a finite subset of $\Gamma$ (the **premise-dependency set** of line $i$), such that for every $i \in \{1, \dots, n\}$, one of the following four conditions holds:
> 1. **(Logical Axiom)** $\psi_i$ is a logical axiom of $\mathcal{H}_1$, and $D_i = \emptyset$.
> 2. **(Premise)** $\psi_i \in \Gamma$, and $D_i = \{\psi_i\}$.
> 3. **(Modus Ponens, MP)** There exist $j, k < i$ such that $\psi_k = (\psi_j \to \psi_i)$, and $D_i = D_j \cup D_k$.
> 4. **(Generalization, Gen)** There exist $j < i$ and a variable $x \in \mathrm{Var}$ such that $\psi_i = \forall x \, \psi_j$, **provided that $x \notin \mathrm{FV}(\gamma)$ for every $\gamma \in D_j$**, and $D_i = D_j$.
>
> We write $\Gamma \vdash \varphi$ (or $\Gamma \vdash_{\mathcal{L}} \varphi$ to specify the language) if there exists a derivation of $\varphi$ from $\Gamma$. When $\Gamma = \emptyset$, we write simply $\vdash \varphi$ and call $\varphi$ a **theorem of $\mathcal{H}_1$**.

Take a moment to appreciate how clean and transparent this definition is:
- Whenever $\Gamma$ consists solely of **sentences** (in particular, whenever $\Gamma = \emptyset$), we have $\mathrm{FV}(\gamma) = \emptyset$ for all $\gamma \in \Gamma$, so the side condition on Gen holds automatically—Generalization applies without restriction!
- **Monotonicity** is instant: if $\Gamma \vdash \varphi$ and $\Gamma \subseteq \Gamma'$, the exact same sequence of pairs $(\psi_i, D_i)$ is a derivation from $\Gamma'$, so $\Gamma' \vdash \varphi$.
- **Finiteness (Syntactic Compactness)** is instant: if $\Gamma \vdash \varphi$, then the finite set $D_n \subseteq \Gamma$ satisfies $D_n \vdash \varphi$.
- Notice also why tracking $D_i$ per line is strictly better than forbidding Gen on all free variables of $\Gamma$: even if $\Gamma$ happens to contain an unused open formula $P(z)$, we can still freely derive a pure logical theorem like $\forall z \, (z = z)$ inside a derivation from $\Gamma$, because $z = z$ has $D_i = \emptyset$!

> [!note] Comparison with Unrestricted-Gen Formulations
> Some logic textbooks omit the dependency restriction on Gen (so $P(x) \vdash \forall x \, P(x)$ becomes derivable). Under that alternative convention, two compensations are forced upon the reader: first, the **Deduction Theorem** fails unless one adds the explicit side condition *"no application of Gen in the derivation of $\psi$ from $\Gamma \cup \{\varphi\}$ generalizes on a variable free in $\varphi$"*; second, assignment-wise soundness fails and must be weakened to *global* entailment ($\mathcal{M} \models \Gamma \implies \mathcal{M} \models \varphi$). By baking the exact free-variable guard directly into Gen, our calculus achieves **both** assignment-wise Soundness and the unconditional First-Order Deduction Theorem simultaneously—and in the proof below, you will see precisely where that guard does its work!

## The First-Order Deduction Theorem

Just as in Chapter 1, the Deduction Theorem is our greatest proof-engineering tool: to prove an implication $\varphi \to \psi$ from $\Gamma$, we may temporarily assume $\varphi$ as a premise and derive $\psi$.

> [!theorem] Theorem: First-Order Deduction Theorem
> For every set of $\mathcal{L}$-formulas $\Gamma$ and all $\mathcal{L}$-formulas $\varphi, \psi$,
> $$
> \Gamma \cup \{\varphi\} \vdash \psi \iff \Gamma \vdash \varphi \to \psi.
> $$

**Proof:**
$(\Leftarrow)$ Suppose $\Gamma \vdash \varphi \to \psi$. By monotonicity, $\Gamma \cup \{\varphi\} \vdash \varphi \to \psi$. Appending the premise line $(\varphi, \{\varphi\})$ and applying MP yields a derivation of $\psi$ from $\Gamma \cup \{\varphi\}$.

$(\Rightarrow)$ Let $(\psi_1, D_1), \dots, (\psi_n, D_n)$ be a derivation of $\psi$ from $\Gamma \cup \{\varphi\}$, so $\psi_n = \psi$ and each $D_i$ is a finite subset of $\Gamma \cup \{\varphi\}$. We prove by strong induction on $i \in \{1, \dots, n\}$ that
$$
D_i \setminus \{\varphi\} \vdash \varphi \to \psi_i.
$$
Once proved for $i = n$, monotonicity gives $\Gamma \vdash \varphi \to \psi$ since $D_n \setminus \{\varphi\} \subseteq \Gamma$. Let $i \in \{1, \dots, n\}$ and assume the claim holds for all $j < i$. We check the four possible justifications for line $(\psi_i, D_i)$:

1. **Logical Axiom ($\psi_i$ is a logical axiom, $D_i = \emptyset$):** Then $D_i \setminus \{\varphi\} = \emptyset$. We form the three-line derivation from $\emptyset$:
   - $(\psi_i, \emptyset)$ by Logical Axiom;
   - $(\psi_i \to (\varphi \to \psi_i), \emptyset)$ by (L1);
   - $(\varphi \to \psi_i, \emptyset)$ by MP.
   Thus $D_i \setminus \{\varphi\} \vdash \varphi \to \psi_i$.

2. **Premise ($\psi_i \in \Gamma \cup \{\varphi\}$, $D_i = \{\psi_i\}$):**
   - If $\psi_i = \varphi$, then $D_i \setminus \{\varphi\} = \emptyset$, and $\emptyset \vdash \varphi \to \varphi$ (a tautological instance proved in Chapter 1 from (L1), (L2), and MP).
   - If $\psi_i \in \Gamma$ and $\psi_i \neq \varphi$, then $D_i \setminus \{\varphi\} = \{\psi_i\}$. Combining premise $(\psi_i, \{\psi_i\})$ with the (L1) instance $\psi_i \to (\varphi \to \psi_i)$ and MP gives $\{\psi_i\} \vdash \varphi \to \psi_i$.

3. **Modus Ponens ($\psi_k = (\psi_j \to \psi_i)$ for $j, k < i$, and $D_i = D_j \cup D_k$):**
   By the induction hypothesis, $D_j \setminus \{\varphi\} \vdash \varphi \to \psi_j$ and $D_k \setminus \{\varphi\} \vdash \varphi \to (\psi_j \to \psi_i)$. By monotonicity, both formulas are derivable from $(D_j \cup D_k) \setminus \{\varphi\} = D_i \setminus \{\varphi\}$. Concatenating these two derivations, adding the (L2) instance
   $$
   \bigl(\varphi \to (\psi_j \to \psi_i)\bigr) \to \bigl((\varphi \to \psi_j) \to (\varphi \to \psi_i)\bigr),
   $$
   and applying MP twice yields $D_i \setminus \{\varphi\} \vdash \varphi \to \psi_i$.

4. **Generalization ($\psi_i = \forall x \, \psi_j$ for some $j < i$, $D_i = D_j$, and $x \notin \mathrm{FV}(\gamma)$ for all $\gamma \in D_j$):**
   We split into two subcases depending on whether $\psi_j$ actually depended on $\varphi$:
   - *Subcase 4a ($\varphi \notin D_j$):* Then $D_i = D_j \subseteq \Gamma$, so every line on which $\psi_i$ depends has premise-dependency set contained in $D_i$ (and thus never cites $\varphi$). Restricting $(\psi_1, D_1), \dots, (\psi_i, D_i)$ to the subsequence of lines whose dependency sets are subsets of $D_i$ preserves every Axiom, Premise, MP, and Gen justification, yielding a valid derivation of $D_i \vdash \psi_i$. Appending the (L1) axiom $\psi_i \to (\varphi \to \psi_i)$ and applying MP gives $D_i \setminus \{\varphi\} \vdash \varphi \to \psi_i$.
   - *Subcase 4b ($\varphi \in D_j$):* **Here is the crucial pivot!** Because $\varphi \in D_j$, the dependency guard on Gen at line $i$ guarantees **two** things simultaneously:
     1. $x \notin \mathrm{FV}(\varphi)$, and
     2. $x \notin \mathrm{FV}(\gamma)$ for every $\gamma \in D_j \setminus \{\varphi\}$.
     By the induction hypothesis, there is a derivation of $\varphi \to \psi_j$ from $D_j \setminus \{\varphi\}$. Since $x$ is not free in any premise of $D_j \setminus \{\varphi\}$, we are legally permitted to apply **Gen on $x$** to the final line of that derivation, yielding
     $$
     D_j \setminus \{\varphi\} \vdash \forall x \, (\varphi \to \psi_j).
     $$
     Next, because $x \notin \mathrm{FV}(\varphi)$, the formula
     $$
     \bigl(\forall x \, (\varphi \to \psi_j)\bigr) \to (\varphi \to \forall x \, \psi_j)
     $$
     is a valid instance of Axiom **(Q2)**! Applying MP yields
     $$
     D_i \setminus \{\varphi\} = D_j \setminus \{\varphi\} \vdash \varphi \to \forall x \, \psi_j,
     $$
     which is $D_i \setminus \{\varphi\} \vdash \varphi \to \psi_i$.

This completes the induction and the proof. $\blacksquare$

Pause and admire Subcase 4b! Notice how the two constraints—$x \notin \mathrm{FV}(\varphi)$ and $x \notin \mathrm{FV}(\gamma)$ for $\gamma \in D_j \setminus \{\varphi\}$—work hand in glove with Axiom (Q2) to push $\varphi$ safely out of the scope of $\forall x$.

Two immediate corollaries follow exactly as in Chapter 1:
- **Cut (Transitivity of Derivability):** If $\Gamma \vdash \alpha$ and $\Gamma \cup \{\alpha\} \vdash \beta$, then $\Gamma \vdash \beta$ (apply the Deduction Theorem to get $\Gamma \vdash \alpha \to \beta$, then MP).
- **Consistency and Proof by Contradiction:** Call $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$ **consistent** (in $\mathcal{H}_1$) if there is *no* formula $\psi$ such that both $\Gamma \vdash \psi$ and $\Gamma \vdash \neg \psi$ (equivalently, since $\vdash \psi \to (\neg \psi \to \chi)$ is a tautological instance, $\Gamma$ is consistent iff there is *some* formula $\chi$ with $\Gamma \not\vdash \chi$). Using the Deduction Theorem and tautological instances $\vdash (\neg \varphi \to \neg \psi) \to ((\neg \varphi \to \psi) \to \varphi)$ and $\vdash (\varphi \to \neg \psi) \to ((\varphi \to \psi) \to \neg \varphi)$, we immediately obtain:
  $$
  \Gamma \vdash \varphi \iff \Gamma \cup \{\neg \varphi\} \text{ is inconsistent}, \qquad \Gamma \vdash \neg \varphi \iff \Gamma \cup \{\varphi\} \text{ is inconsistent}.
  $$

Let us also record one tiny but ubiquitous theorem of $\mathcal{H}_1$ right now: **Quantifier Distribution**.

> [!theorem] Lemma: Quantifier Distribution
> For all $\mathcal{L}$-formulas $\alpha, \beta$ and any variable $x \in \mathrm{Var}$,
> $$
> \vdash \bigl(\forall x \, (\alpha \to \beta)\bigr) \to \bigl((\forall x \, \alpha) \to (\forall x \, \beta)\bigr).
> $$

**Proof:** Let $\Gamma := \{\forall x \, (\alpha \to \beta), \, \forall x \, \alpha\}$. Notice that $x \notin \mathrm{FV}(\gamma)$ for both $\gamma \in \Gamma$!
1. From $\forall x \, (\alpha \to \beta)$ and Axiom (Q1) (with $t = x$, always substitutable for $x$), MP gives $\Gamma \vdash \alpha \to \beta$.
2. From $\forall x \, \alpha$ and Axiom (Q1) (with $t = x$), MP gives $\Gamma \vdash \alpha$.
3. By MP, $\Gamma \vdash \beta$.
4. Because $x$ is not free in either premise in $\Gamma$, Gen on $x$ is legal and gives $\Gamma \vdash \forall x \, \beta$.
5. Applying the First-Order Deduction Theorem twice discharges $\forall x \, \alpha$ and then $\forall x \, (\alpha \to \beta)$, yielding $\vdash (\forall x \, (\alpha \to \beta)) \to ((\forall x \, \alpha) \to (\forall x \, \beta))$. $\blacksquare$

## Generalization on Constants, Existential Rules, and Leibniz's Law

In everyday mathematical proofs, we constantly argue: *"Let $c$ be an arbitrary element (about which we assume nothing); we prove $\varphi(c)$; therefore $\forall x \, \varphi(x)$."* The next metatheorem—**Generalization on Constants**—formalizes this exact principle in $\mathcal{H}_1$, and it will be the linchpin of Leon Henkin's Completeness Proof in Section 2.4!

> [!theorem] Theorem: Generalization on Constants
> Let $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$, $\varphi \in \mathrm{Form}_{\mathcal{L}}$, $x \in \mathrm{Var}$, and let $c \in \mathcal{C}$ be a constant symbol that does **not** occur in $\varphi$ or in any formula of $\Gamma$. If $\Gamma \vdash \varphi[c/x]$, then
> $$
> \Gamma \vdash \forall x \, \varphi.
> $$

**Proof:** Let $(\psi_1, D_1), \dots, (\psi_n, D_n)$ be a derivation of $\varphi[c/x]$ from $\Gamma$. Since this derivation is finite, only finitely many variables appear in $\psi_1, \dots, \psi_n$ and in $\varphi$. Because $\mathrm{Var}$ is infinite, choose a **fresh variable** $y \in \mathrm{Var}$ that does not occur anywhere (neither free nor bound) in $\psi_1, \dots, \psi_n$ or in $\varphi$.

For any term $u$ or formula $\theta$, let $u^*$ and $\theta^*$ denote the result of replacing *every* occurrence of the constant symbol $c$ by the variable $y$. We claim that
$$
(\psi_1^*, D_1), \, (\psi_2^*, D_2), \, \dots, \, (\psi_n^*, D_n)
$$
is a valid derivation of $\psi_n^*$ from $\Gamma$! Let us verify every justification clause for each $i \in \{1, \dots, n\}$:
1. **Premise ($\psi_i \in \Gamma$, $D_i = \{\psi_i\}$):** Since $c$ does not occur in $\Gamma$, $\psi_i^* = \psi_i \in \Gamma$, and $D_i$ is unchanged.
2. **Logical Axiom ($D_i = \emptyset$):**
   - If $\psi_i$ is an instance of (L1)–(L3), then $\psi_i^*$ is manifestly still an instance of (L1)–(L3) (since $(\neg \theta)^* = \neg \theta^*$ and $(\theta \to \eta)^* = \theta^* \to \eta^*$).
   - If $\psi_i$ is an instance of (Q1), say $(\forall z \, \theta) \to \theta[t/z]$ where $t$ is substitutable for $z$ in $\theta$: because $y$ does not occur in $\psi_i$, we have $y \neq z$ and $y$ does not occur anywhere in $\theta$ (in particular, $\theta^*$ contains no quantifier $\forall y$). An easy structural induction shows $(\theta[t/z])^* = \theta^*[t^*/z]$, and because no quantifier $\forall y$ exists in $\theta^*$ and all other quantifiers and variables in $\theta$ and $t$ are unchanged, $t^*$ remains substitutable for $z$ in $\theta^*$. Thus $\psi_i^* = (\forall z \, \theta^*) \to \theta^*[t^*/z]$ is still an instance of (Q1)!
   - If $\psi_i$ is an instance of (Q2), say $(\forall z \, (\theta \to \eta)) \to (\theta \to \forall z \, \eta)$ with $z \notin \mathrm{FV}(\theta)$: since $y \neq z$, replacing $c$ by $y$ can only add $y$ to $\mathrm{FV}(\theta)$, never $z$, so $z \notin \mathrm{FV}(\theta^*)$. Thus $\psi_i^*$ is still an instance of (Q2)!
   - If $\psi_i$ is an instance of (E1)–(E4): these axioms contain no constant symbols at all, so $\psi_i^* = \psi_i$.
3. **Modus Ponens:** If $\psi_k = (\psi_j \to \psi_i)$, then $\psi_k^* = (\psi_j^* \to \psi_i^*)$, so MP remains valid with $D_i = D_j \cup D_k$.
4. **Generalization:** If $\psi_i = \forall z \, \psi_j$ with $z \notin \mathrm{FV}(\gamma)$ for all $\gamma \in D_j$, then $\psi_i^* = \forall z \, \psi_j^*$ and $D_j \subseteq \Gamma$ is completely untouched, so Gen remains valid with $D_i = D_j$.

Now inspect the final line $\psi_n^*$. Since $\psi_n = \varphi[c/x]$ and neither $c$ nor $y$ occurs in $\varphi$, replacing every $c$ in $\varphi[c/x]$ by $y$ yields precisely $\varphi[y/x]$. Thus we have derived $\Gamma \vdash \varphi[y/x]$ with dependency set $D_n \subseteq \Gamma$. Moreover, because $y$ did not occur in $\psi_1, \dots, \psi_n$—which includes every premise in $D_n$—we have $y \notin \mathrm{FV}(\gamma)$ for every $\gamma \in D_n$! Hence Gen on $y$ is legally permitted and yields
$$
\Gamma \vdash \forall y \, \varphi[y/x].
$$

Wait: how do we pass from $\forall y \, \varphi[y/x]$ to $\forall x \, \varphi$—even in the subtle case where $x$ itself might occur free in $\Gamma$? Watch this clean move! We first prove the *zero-premise* theorem
$$
\vdash (\forall y \, \varphi[y/x]) \to \forall x \, \varphi
$$
as follows:
- Because $y$ does not occur in $\varphi$, every free occurrence of $y$ in $\varphi[y/x]$ came from a free occurrence of $x$ in $\varphi$ (hence never inside the scope of any $\forall x$). Therefore $x$ is substitutable for $y$ in $\varphi[y/x]$, and $(\varphi[y/x])[x/y] = \varphi$.
- By Axiom (Q1), $\vdash (\forall y \, \varphi[y/x]) \to \varphi$.
- Since this theorem has dependency set $D = \emptyset$, we may legally apply Gen on $x$ (regardless of whether $x \in \mathrm{FV}(\Gamma)$!) to obtain
  $$
  \vdash \forall x \, \bigl((\forall y \, \varphi[y/x]) \to \varphi\bigr).
  $$
- Observe that $x \notin \mathrm{FV}(\forall y \, \varphi[y/x])$ (if $y = x$ this is vacuous, and here $y \neq x$ because $y$ does not occur in $\varphi$ unless $x \notin \mathrm{FV}(\varphi)$, in which case $x \notin \mathrm{FV}(\varphi[y/x])$ anyway; if $x \in \mathrm{FV}(\varphi)$, every free $x$ in $\varphi$ was replaced by $y$). Hence Axiom (Q2) gives
  $$
  \vdash \forall x \, \bigl((\forall y \, \varphi[y/x]) \to \varphi\bigr) \to \bigl((\forall y \, \varphi[y/x]) \to \forall x \, \varphi\bigr).
  $$
- By MP, $\vdash (\forall y \, \varphi[y/x]) \to \forall x \, \varphi$.

Finally, combining $\Gamma \vdash \forall y \, \varphi[y/x]$ with $\vdash (\forall y \, \varphi[y/x]) \to \forall x \, \varphi$ via MP gives $\Gamma \vdash \forall x \, \varphi$. $\blacksquare$

Next, let us derive the two workhorse rules for the existential quantifier $\exists x \, \varphi :\equiv \neg \forall x \, \neg \varphi$.

> [!theorem] Proposition: Existential Introduction and Existential Elimination
> Let $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$, $\varphi, \psi \in \mathrm{Form}_{\mathcal{L}}$, $x \in \mathrm{Var}$, and $t \in \mathrm{Term}_{\mathcal{L}}$.
> 1. **($\exists$-Introduction)** If $t$ is substitutable for $x$ in $\varphi$, then
>    $$
>    \vdash \varphi[t/x] \to \exists x \, \varphi.
>    $$
> 2. **($\exists$-Elimination — Variable Form)** If $\Gamma \cup \{\varphi\} \vdash \psi$, where $x \notin \mathrm{FV}(\psi)$ and $x \notin \mathrm{FV}(\gamma)$ for every $\gamma \in \Gamma$, then
>    $$
>    \Gamma \cup \{\exists x \, \varphi\} \vdash \psi.
>    $$
> 3. **($\exists$-Elimination — Constant-Witness Form)** Suppose $\Gamma \vdash \exists x \, \varphi$ and $\Gamma \cup \{\varphi[c/x]\} \vdash \psi$, where the constant symbol $c \in \mathcal{C}$ does not occur in $\Gamma$, $\varphi$, or $\psi$. Then
>    $$
>    \Gamma \vdash \psi.
>    $$

**Proof:**
1. Since $t$ is substitutable for $x$ in $\varphi$, it is also substitutable for $x$ in $\neg \varphi$, and $(\neg \varphi)[t/x] = \neg(\varphi[t/x])$. Axiom (Q1) gives
   $$
   \vdash (\forall x \, \neg \varphi) \to \neg (\varphi[t/x]).
   $$
   Combining this with the tautological contraposition law $\vdash (\alpha \to \neg \beta) \to (\beta \to \neg \alpha)$ via MP yields
   $$
   \vdash \varphi[t/x] \to \neg \forall x \, \neg \varphi,
   $$
   which by definition of $\exists$ is $\vdash \varphi[t/x] \to \exists x \, \varphi$.

2. Suppose $\Gamma \cup \{\varphi\} \vdash \psi$ with $x \notin \mathrm{FV}(\psi)$ and $x \notin \mathrm{FV}(\gamma)$ for all $\gamma \in \Gamma$. By the First-Order Deduction Theorem, $\Gamma \vdash \varphi \to \psi$. Using the tautological contraposition $(\varphi \to \psi) \to (\neg \psi \to \neg \varphi)$ and MP gives $\Gamma \vdash \neg \psi \to \neg \varphi$. Because $x$ is not free in any formula of $\Gamma$, Gen on $x$ is legal and produces
   $$
   \Gamma \vdash \forall x \, (\neg \psi \to \neg \varphi).
   $$
   Since $x \notin \mathrm{FV}(\neg \psi) = \mathrm{FV}(\psi)$, Axiom (Q2) and MP yield $\Gamma \vdash \neg \psi \to \forall x \, \neg \varphi$. Applying Axiom (L3) (contraposition $(\neg \psi \to \forall x \, \neg \varphi) \to ((\neg \forall x \, \neg \varphi) \to \psi)$, via double negation on the consequent) and MP yields $\Gamma \vdash (\exists x \, \varphi) \to \psi$. Hence $\Gamma \cup \{\exists x \, \varphi\} \vdash \psi$.

3. Suppose $\Gamma \vdash \exists x \, \varphi$ and $\Gamma \cup \{\varphi[c/x]\} \vdash \psi$, where $c$ does not occur in $\Gamma$, $\varphi$, or $\psi$. Choose a fresh variable $y$ occurring nowhere in $\varphi$ or $\psi$. Observe that $(\varphi[y/x])[c/y] = \varphi[c/x]$ and $y \notin \mathrm{FV}(\psi)$, so
   $$
   \Gamma \vdash (\varphi[y/x] \to \psi)[c/y]
   $$
   by the Deduction Theorem (since $c$ does not occur in $\psi$). Because $c$ does not occur in $\Gamma$ or in $\varphi[y/x] \to \psi$, **Generalization on Constants** yields
   $$
   \Gamma \vdash \forall y \, (\varphi[y/x] \to \psi).
   $$
   By the pure theorem $\vdash \forall y \, (\alpha \to \psi) \to (\exists y \, \alpha \to \psi)$ (which holds with $D = \emptyset$ whenever $y \notin \mathrm{FV}(\psi)$, by repeating the contraposition + (Q2) + (L3) steps of part 2 from the premise $\forall y \, (\alpha \to \psi)$!), we obtain
   $$
   \Gamma \vdash (\exists y \, \varphi[y/x]) \to \psi.
   $$
   Finally, we have already proved $\vdash (\forall y \, \neg \varphi[y/x]) \to \forall x \, \neg \varphi$ (in the final step of Generalization on Constants, applied to $\neg \varphi$!), whose contrapositive is $\vdash (\exists x \, \varphi) \to (\exists y \, \varphi[y/x])$. Combining $\Gamma \vdash \exists x \, \varphi$ with these two implications via MP yields $\Gamma \vdash \psi$. $\blacksquare$

Now we turn to **equality**. Our equality axioms (E1)–(E4) were stated using *variables* $x, y, z, x_i, y_i$. Can we instantiate them with *arbitrary terms*—and upgrade them to **Leibniz's Law** (substituting equals for equals inside *any* formula $\varphi$)? Yes, and notice a tiny trap we must dodge when instantiating multi-variable axioms!

Suppose we want to derive $\vdash t_1 = t_2 \to t_2 = t_1$ from (E2): $x = y \to y = x$. If we naively generalize on $x$ and $y$ to get $\forall x \forall y \, (x = y \to y = x)$ and try to instantiate $x$ with $t_1$, what if $y \in \mathrm{Var}(t_1)$? Then $t_1$ is *not* substitutable for $x$ in $\forall y \, (x = y \to y = x)$! The cure is delightfully simple: pick **fresh** variables $z, w$ not occurring in $t_1$ or $t_2$, start from $z = w \to w = z$, generalize on $z$ alone ($\forall z \, (z = w \to w = z)$), instantiate $z$ with $t_1$ (valid since $z = w \to w = z$ is quantifier-free!) to get $t_1 = w \to w = t_1$, and *only then* generalize on $w$ (valid since $D = \emptyset$ and $w \notin \mathrm{Var}(t_1)$!) and instantiate $w$ with $t_2$ to get $t_1 = t_2 \to t_2 = t_1$!

Applying this exact sequential fresh-variable instantiation to (E1)–(E4) yields:

> [!theorem] Lemma: Term-Instantiated Equality Laws
> For all $\mathcal{L}$-terms $t, t_1, t_2, t_3, u_1, \dots, u_n, v_1, \dots, v_n$, every $n$-ary $f \in \mathcal{F}$, and every $n$-ary $R \in \mathcal{R}$:
> 1. $\vdash t = t$,
> 2. $\vdash t_1 = t_2 \to t_2 = t_1$,
> 3. $\vdash (t_1 = t_2 \land t_2 = t_3) \to t_1 = t_3$,
> 4. $\vdash (u_1 = v_1 \land \dots \land u_n = v_n) \to f(u_1, \dots, u_n) = f(v_1, \dots, v_n)$,
> 5. $\vdash (u_1 = v_1 \land \dots \land u_n = v_n) \to \bigl(R(u_1, \dots, u_n) \leftrightarrow R(v_1, \dots, v_n)\bigr)$.

**Proof:** Parts 1–4 and the forward implication of part 5 follow immediately by choosing pairwise distinct fresh variables $z_1, \dots, z_m$ not occurring in any of the given terms, starting from the corresponding axiom in (E1)–(E4) written in those fresh variables, and sequentially applying Gen (legal since $D = \emptyset$) followed by (Q1) (legal since the matrix is quantifier-free!) to replace each $z_k$ by its target term one by one. For the reverse direction of part 5, combine the symmetric instance $(v_1 = u_1 \land \dots \land v_n = u_n) \to (R(v_1, \dots, v_n) \to R(u_1, \dots, u_n))$ with part 2 ($u_i = v_i \to v_i = u_i$) using propositional logic. $\blacksquare$

From these term-instantiated axioms, we now prove **Leibniz's Law** for arbitrary terms and arbitrary formulas!

> [!theorem] Theorem: Leibniz's Law (Substitution of Equals)
> Let $s, t \in \mathrm{Term}_{\mathcal{L}}$ and $x \in \mathrm{Var}$.
> 1. For every $\mathcal{L}$-term $u$,
>    $$
>    \vdash s = t \to u[s/x] = u[t/x].
>    $$
> 2. For every $\mathcal{L}$-formula $\varphi$ such that both $s$ and $t$ are substitutable for $x$ in $\varphi$,
>    $$
>    \vdash s = t \to \bigl(\varphi[s/x] \leftrightarrow \varphi[t/x]\bigr).
>    $$

**Proof:**
1. We proceed by structural induction on $u \in \mathrm{Term}_{\mathcal{L}}$.
   - If $u = x$, then $u[s/x] = s$ and $u[t/x] = t$, so $s = t \to s = t$ is a tautological instance.
   - If $u = y \neq x$ or $u = c \in \mathcal{C}$, then $u[s/x] = u = u[t/x]$. By Term-Instantiated Equality (1), $\vdash u = u$, and (L1) + MP gives $\vdash s = t \to u = u$.
   - If $u = f(u_1, \dots, u_n)$, then by the induction hypothesis $\vdash s = t \to u_i[s/x] = u_i[t/x]$ for each $i = 1, \dots, n$. Combining these via propositional logic gives $\vdash s = t \to (u_1[s/x] = u_1[t/x] \land \dots \land u_n[s/x] = u_n[t/x])$, and composing with Term-Instantiated Equality (4) yields $\vdash s = t \to f(u_1[s/x], \dots, u_n[s/x]) = f(u_1[t/x], \dots, u_n[t/x])$, i.e., $\vdash s = t \to u[s/x] = u[t/x]$.

2. We proceed by structural induction on $\varphi \in \mathrm{Form}_{\mathcal{L}}$.
   - *Atomic formula $\varphi = (u_1 = u_2)$:* By part 1, $\vdash s = t \to u_1[s/x] = u_1[t/x]$ and $\vdash s = t \to u_2[s/x] = u_2[t/x]$. Assuming $s = t$ and $u_1[s/x] = u_2[s/x]$, symmetry and transitivity (Term-Instantiated Equality 2 and 3) yield $u_1[t/x] = u_1[s/x] = u_2[s/x] = u_2[t/x]$; symmetrically, $u_1[t/x] = u_2[t/x]$ yields $u_1[s/x] = u_2[s/x]$. By the Deduction Theorem and propositional logic, $\vdash s = t \to ((u_1 = u_2)[s/x] \leftrightarrow (u_1 = u_2)[t/x])$.
   - *Atomic formula $\varphi = R(u_1, \dots, u_n)$:* Immediate from part 1 and Term-Instantiated Equality (5).
   - *Negation $\varphi = \neg \psi$ and implication $\varphi = \psi \to \chi$:* Substitutability of $s$ and $t$ for $x$ descends directly to $\psi$ (and $\chi$), and the result follows from the induction hypothesis via the tautological instances $(\alpha \leftrightarrow \beta) \to (\neg \alpha \leftrightarrow \neg \beta)$ and $((\alpha_1 \leftrightarrow \beta_1) \land (\alpha_2 \leftrightarrow \beta_2)) \to ((\alpha_1 \to \alpha_2) \leftrightarrow (\beta_1 \to \beta_2))$.
   - *Universal quantification $\varphi = \forall y \, \psi$:*
     - If $x \notin \mathrm{FV}(\forall y \, \psi)$, then $(\forall y \, \psi)[s/x] = \forall y \, \psi = (\forall y \, \psi)[t/x]$, so $\vdash s = t \to ((\forall y \, \psi) \leftrightarrow (\forall y \, \psi))$ is a tautological instance.
     - If $x \in \mathrm{FV}(\forall y \, \psi)$, then $x \neq y$. Because both $s$ and $t$ are substitutable for $x$ in $\forall y \, \psi$, we have $y \notin \mathrm{Var}(s) \cup \mathrm{Var}(t)$ AND both $s$ and $t$ are substitutable for $x$ in $\psi$. By the induction hypothesis on $\psi$,
       $$
       \vdash s = t \to \bigl(\psi[s/x] \to \psi[t/x]\bigr).
       $$
       Applying Gen on $y$ (legal since $D = \emptyset$) gives $\vdash \forall y \, \bigl(s = t \to (\psi[s/x] \to \psi[t/x])\bigr)$. Because $y \notin \mathrm{Var}(s) \cup \mathrm{Var}(t) = \mathrm{FV}(s = t)$, Axiom (Q2) and MP yield
       $$
       \vdash s = t \to \forall y \, \bigl(\psi[s/x] \to \psi[t/x]\bigr).
       $$
       Combining this with the Quantifier Distribution Lemma $\vdash \forall y \, (\psi[s/x] \to \psi[t/x]) \to (\forall y \, \psi[s/x] \to \forall y \, \psi[t/x])$ gives
       $$
       \vdash s = t \to \bigl(\forall y \, \psi[s/x] \to \forall y \, \psi[t/x]\bigr).
       $$
       Swapping the roles of $s$ and $t$ yields $\vdash t = s \to (\forall y \, \psi[t/x] \to \forall y \, \psi[s/x])$, and composing with symmetry $\vdash s = t \to t = s$ gives $\vdash s = t \to (\forall y \, \psi[t/x] \to \forall y \, \psi[s/x])$. Joining the two directions yields
       $$
       \vdash s = t \to \bigl((\forall y \, \psi)[s/x] \leftrightarrow (\forall y \, \psi)[t/x]\bigr).
       $$
This completes the proof. $\blacksquare$

## The Soundness Theorem for First-Order Logic

We are now ready to verify the first half of the bridge between syntax and semantics: everything provable in $\mathcal{H}_1$ is genuinely true!

> [!theorem] Theorem: Soundness Theorem for First-Order Logic
> For every set of $\mathcal{L}$-formulas $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$ and every $\mathcal{L}$-formula $\varphi \in \mathrm{Form}_{\mathcal{L}}$,
> $$
> \Gamma \vdash \varphi \implies \Gamma \models \varphi.
> $$
> In particular:
> 1. Every theorem of $\mathcal{H}_1$ is logically valid ($\vdash \varphi \implies \models \varphi$).
> 2. Every satisfiable set of $\mathcal{L}$-formulas is consistent.

**Proof:** Let $(\psi_1, D_1), \dots, (\psi_n, D_n)$ be a derivation of $\varphi$ from $\Gamma$, so $\psi_n = \varphi$ and $D_i \subseteq \Gamma$ for all $i$. We prove by induction on $i \in \{1, \dots, n\}$ that $D_i \models \psi_i$—meaning that for every $\mathcal{L}$-structure $\mathcal{M}$ and every variable assignment $s: \mathrm{Var} \to M$,
$$
\mathcal{M} \models D_i[s] \implies \mathcal{M} \models \psi_i[s].
$$

Let $\mathcal{M}$ be an arbitrary $\mathcal{L}$-structure and $s: \mathrm{Var} \to M$ an arbitrary assignment. We check the four possible justifications for line $(\psi_i, D_i)$:

1. **Logical Axiom ($D_i = \emptyset$):** We verify $\mathcal{M} \models \psi_i[s]$ directly for every axiom scheme:
   - *(L1)–(L3):* Under any fixed $\mathcal{M}$ and $s$, Tarski's clauses 3 and 4 evaluate $\neg$ and $\to$ identically to the propositional truth tables of Chapter 1, where (L1)–(L3) are tautologies. Hence $\mathcal{M} \models \psi_i[s]$.
   - *(Q1):* Suppose $\psi_i = (\forall x \, \theta) \to \theta[t/x]$, where $t$ is substitutable for $x$ in $\theta$. Assume $\mathcal{M} \models (\forall x \, \theta)[s]$. Let $a := t^{\mathcal{M}}[s] \in M$. By Tarski's clause 5, $\mathcal{M} \models \theta[s[x \mapsto a]]$. Because $t$ is substitutable for $x$ in $\theta$, the **Substitution Lemma** (Section 2.2) yields $\mathcal{M} \models (\theta[t/x])[s]$. Hence $\mathcal{M} \models ((\forall x \, \theta) \to \theta[t/x])[s]$.
   - *(Q2):* Suppose $\psi_i = (\forall x \, (\theta \to \eta)) \to (\theta \to \forall x \, \eta)$, where $x \notin \mathrm{FV}(\theta)$. Assume $\mathcal{M} \models (\forall x \, (\theta \to \eta))[s]$ and $\mathcal{M} \models \theta[s]$. Fix any $a \in M$. Because $x \notin \mathrm{FV}(\theta)$, the assignments $s$ and $s[x \mapsto a]$ agree on $\mathrm{FV}(\theta)$, so the **Coincidence Lemma** gives $\mathcal{M} \models \theta[s[x \mapsto a]]$. Meanwhile, the first assumption gives $\mathcal{M} \models (\theta \to \eta)[s[x \mapsto a]]$, so Tarski's clause 4 yields $\mathcal{M} \models \eta[s[x \mapsto a]]$. Since $a \in M$ was arbitrary, $\mathcal{M} \models (\forall x \, \eta)[s]$. Thus $\mathcal{M} \models \psi_i[s]$.
   - *(E1)–(E4):* Under Tarski's clause 1, equality in $\mathcal{M}$ is genuine set-theoretic identity on $M$, which is reflexive ($s(x) = s(x)$), symmetric ($s(x) = s(y) \implies s(y) = s(x)$), and transitive ($s(x) = s(y) \text{ and } s(y) = s(z) \implies s(x) = s(z)$). For (E4), if $s(x_r) = s(y_r)$ for $r = 1, \dots, n$, then $(s(x_1), \dots, s(x_n)) = (s(y_1), \dots, s(y_n))$ as $n$-tuples in $M^n$, so $f^{\mathcal{M}}(s(x_1), \dots, s(x_n)) = f^{\mathcal{M}}(s(y_1), \dots, s(y_n))$ and $(s(x_1), \dots, s(x_n)) \in R^{\mathcal{M}} \implies (s(y_1), \dots, s(y_n)) \in R^{\mathcal{M}}$. Thus every equality axiom holds under $(\mathcal{M}, s)$.

2. **Premise ($\psi_i \in \Gamma$, $D_i = \{\psi_i\}$):** If $\mathcal{M} \models D_i[s]$, then trivially $\mathcal{M} \models \psi_i[s]$.

3. **Modus Ponens ($\psi_k = (\psi_j \to \psi_i)$ for $j, k < i$, $D_i = D_j \cup D_k$):** Suppose $\mathcal{M} \models (D_j \cup D_k)[s]$. Then $\mathcal{M} \models D_j[s]$ and $\mathcal{M} \models D_k[s]$. By the induction hypothesis, $\mathcal{M} \models \psi_j[s]$ and $\mathcal{M} \models (\psi_j \to \psi_i)[s]$, whence $\mathcal{M} \models \psi_i[s]$ by Tarski's clause 4.

4. **Generalization ($\psi_i = \forall x \, \psi_j$ for $j < i$, $D_i = D_j$, and $x \notin \mathrm{FV}(\gamma)$ for all $\gamma \in D_j$):** Suppose $\mathcal{M} \models D_j[s]$. We wish to show $\mathcal{M} \models (\forall x \, \psi_j)[s]$, i.e., that $\mathcal{M} \models \psi_j[s[x \mapsto a]]$ for every $a \in M$. Fix an arbitrary $a \in M$. For every $\gamma \in D_j$, since $x \notin \mathrm{FV}(\gamma)$, the assignments $s$ and $s[x \mapsto a]$ agree on $\mathrm{FV}(\gamma)$. By the **Coincidence Lemma**, $\mathcal{M} \models \gamma[s[x \mapsto a]]$ for every $\gamma \in D_j$, i.e., $\mathcal{M} \models D_j[s[x \mapsto a]]$. Applying the induction hypothesis at line $j$ to the assignment $s[x \mapsto a]$ immediately yields $\mathcal{M} \models \psi_j[s[x \mapsto a]]$. Since $a \in M$ was arbitrary, $\mathcal{M} \models (\forall x \, \psi_j)[s]$.

By induction, $D_n \models \psi_n = \varphi$. Since $D_n \subseteq \Gamma$, whenever $\mathcal{M} \models \Gamma[s]$ we also have $\mathcal{M} \models D_n[s]$ and therefore $\mathcal{M} \models \varphi[s]$, proving $\Gamma \models \varphi$.

Part 1 is the special case $\Gamma = \emptyset$. For part 2, suppose $\Gamma$ is satisfiable (so $\mathcal{M} \models \Gamma[s]$ for some $\mathcal{M}, s$) yet inconsistent. Then there exists $\psi$ with $\Gamma \vdash \psi$ and $\Gamma \vdash \neg \psi$. By Soundness, $\Gamma \models \psi$ and $\Gamma \models \neg \psi$, forcing both $\mathcal{M} \models \psi[s]$ and $\mathcal{M} \models (\neg \psi)[s]$, which contradicts Tarski's clause 3! $\blacksquare$

> [!example] Example: A Complete Formal Derivation in $\mathcal{H}_1$
> Give complete derivations in $\mathcal{H}_1$ (explicitly tracking premise dependencies) for both of the following logical validities:
> 1. $\vdash (\forall x \, \varphi) \to (\exists x \, \varphi)$;
> 2. $\vdash (\forall x \forall y \, \varphi) \to (\forall y \forall x \, \varphi)$.

**Solution:**
1. Remember that $\exists x \, \varphi$ abbreviates $\neg \forall x \, \neg \varphi$. Let us derive $(\forall x \, \varphi) \to (\exists x \, \varphi)$ from $\emptyset$:
   - Line 1: $\bigl((\forall x \, \varphi) \to \varphi, \; \emptyset\bigr)$ — Axiom (Q1) with $t = x$ (always substitutable for $x$ in $\varphi$, and $\varphi[x/x] = \varphi$).
   - Line 2: $\bigl(\varphi \to \exists x \, \varphi, \; \emptyset\bigr)$ — $\exists$-Introduction (Proposition above, with $t = x$; directly derived from (Q1) $(\forall x \, \neg \varphi) \to \neg \varphi$ plus contraposition).
   - Line 3: $\bigl(((\forall x \, \varphi) \to \varphi) \to ((\varphi \to \exists x \, \varphi) \to ((\forall x \, \varphi) \to \exists x \, \varphi)), \; \emptyset\bigr)$ — tautological instance (hypothetical syllogism).
   - Line 4: $\bigl((\varphi \to \exists x \, \varphi) \to ((\forall x \, \varphi) \to \exists x \, \varphi), \; \emptyset\bigr)$ — MP from Lines 1 and 3.
   - Line 5: $\bigl((\forall x \, \varphi) \to (\exists x \, \varphi), \; \emptyset\bigr)$ — MP from Lines 2 and 4.

   Look closely at where the **nonempty domain assumption** enters syntactically! Line 1 instantiates $\forall x \, \varphi$ with the free variable $x$ itself; semantically, the validity of Line 1 relies on the existence of at least one assignment $s: \mathrm{Var} \to M$, which exists precisely because $M \neq \emptyset$!

2. Let $\Gamma := \{\forall x \forall y \, \varphi\}$. Notice that neither $x$ nor $y$ is free in the premise $\forall x \forall y \, \varphi$!
   - Line 1: $\bigl(\forall x \forall y \, \varphi, \; \Gamma\bigr)$ — Premise.
   - Line 2: $\bigl((\forall x \forall y \, \varphi) \to \forall y \, \varphi, \; \emptyset\bigr)$ — Axiom (Q1) with $t = x$ (substitutable for $x$ in $\forall y \, \varphi$).
   - Line 3: $\bigl(\forall y \, \varphi, \; \Gamma\bigr)$ — MP from Lines 1 and 2.
   - Line 4: $\bigl((\forall y \, \varphi) \to \varphi, \; \emptyset\bigr)$ — Axiom (Q1) with $t = y$.
   - Line 5: $\bigl(\varphi, \; \Gamma\bigr)$ — MP from Lines 3 and 4.
   - Line 6: $\bigl(\forall x \, \varphi, \; \Gamma\bigr)$ — Gen on $x$ from Line 5 (legal because $x \notin \mathrm{FV}(\forall x \forall y \, \varphi)$!).
   - Line 7: $\bigl(\forall y \forall x \, \varphi, \; \Gamma\bigr)$ — Gen on $y$ from Line 6 (legal because $y \notin \mathrm{FV}(\forall x \forall y \, \varphi)$!).

   Hence $\{\forall x \forall y \, \varphi\} \vdash \forall y \forall x \, \varphi$. By the First-Order Deduction Theorem, $\vdash (\forall x \forall y \, \varphi) \to (\forall y \forall x \, \varphi)$. $\blacksquare$

> [!example] Example: The Generalization Pitfall — What Breaks Without the Dependency Condition
> Let $\mathcal{L} = \{P, Q\}$ where $P$ is unary and $Q$ is binary.
> 1. Inspect the following defective "derivation" of $\vdash P(x) \to \forall x \, P(x)$:
>    - Step 1: $P(x)$ (Premise from $\Gamma = \{P(x)\}$)
>    - Step 2: $\forall x \, P(x)$ (Gen on $x$ from Step 1)
>    - Step 3: $\vdash P(x) \to \forall x \, P(x)$ (Deduction Theorem discharging $P(x)$)
>    Identify the exact illegal step, and exhibit a concrete countermodel proving $\not\models P(x) \to \forall x \, P(x)$.
> 2. Contrast this with a *legitimate* derivation of $\forall y \, Q(x, y) \vdash \forall y \, (P(x) \to Q(x, y))$—even though the premise $\forall y \, Q(x, y)$ is an open formula containing the free variable $x$!

**Solution:**
1. **Step 2 is illegal!** At Step 1, line 1 has premise-dependency set $D_1 = \{P(x)\}$. Because $x \in \mathrm{FV}(P(x))$, our definition of derivation in $\mathcal{H}_1$ strictly forbids applying Gen on $x$ to a line whose dependency set contains $P(x)$.

   To confirm semantically that $P(x) \to \forall x \, P(x)$ is not valid (and hence by Soundness *cannot* be a theorem of $\mathcal{H}_1$), consider the $\mathcal{L}$-structure $\mathcal{M}$ with domain $M = \{0, 1\}$, $P^{\mathcal{M}} = \{0\}$ (and $Q^{\mathcal{M}} = \emptyset$), and any variable assignment $s$ with $s(x) = 0$. Then $\mathcal{M} \models P(x)[s]$ since $0 \in P^{\mathcal{M}}$. However, for $a = 1 \in M$, $s[x \mapsto 1](x) = 1 \notin P^{\mathcal{M}}$, so $\mathcal{M} \not\models (\forall x \, P(x))[s]$. Consequently, $\mathcal{M} \not\models (P(x) \to \forall x \, P(x))[s]$, proving $\not\models P(x) \to \forall x \, P(x)$.

2. Now let $\Gamma = \{\forall y \, Q(x, y)\}$, which has $\mathrm{FV}(\forall y \, Q(x, y)) = \{x\}$. Notice that $y \notin \mathrm{FV}(\forall y \, Q(x, y))$! Thus we are forbidden from generalizing on $x$, **but completely free to generalize on $y$**:
   - Line 1: $\bigl(\forall y \, Q(x, y), \; \Gamma\bigr)$ — Premise.
   - Line 2: $\bigl((\forall y \, Q(x, y)) \to Q(x, y), \; \emptyset\bigr)$ — Axiom (Q1) with $t = y$.
   - Line 3: $\bigl(Q(x, y), \; \Gamma\bigr)$ — MP from Lines 1 and 2.
   - Line 4: $\bigl(Q(x, y) \to (P(x) \to Q(x, y)), \; \emptyset\bigr)$ — Axiom (L1).
   - Line 5: $\bigl(P(x) \to Q(x, y), \; \Gamma\bigr)$ — MP from Lines 3 and 4.
   - Line 6: $\bigl(\forall y \, (P(x) \to Q(x, y)), \; \Gamma\bigr)$ — Gen on $y$ from Line 5 (100% legal because $y \notin \mathrm{FV}(\forall y \, Q(x, y)) = \{x\}$!).

   The open variable $x$ stayed untouched throughout, acting as a fixed parameter, while the bound variable $y$ was safely instantiated and re-generalized. $\blacksquare$

> [!figure] Figure Placeholder: Figure 2.3 - Premise-Dependency Guard on Generalization in $\mathcal{H}_1$
> *Side-by-side derivation DAGs contrasting the blocked generalization on $x$ with its two-element countermodel against a valid six-step derivation generalizing over $y \notin \mathrm{FV}(\Gamma)$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch02 - First-Order Logic/fig_2_3_gen_dependency_guard/fig_2_3_gen_dependency_guard.webp`

## 2.3 Exercises

### Problem 2.3.1: The Quantifier-Switch Theorem in $\mathcal{H}_1$

> [!abstract] Problem Statement
> Give a complete formal derivation in $\mathcal{H}_1$ (you may use the Deduction Theorem, tautological instances, and our $\exists$-Introduction/Elimination rules) of
> $$
> \vdash (\exists x \forall y \, \varphi) \to (\forall y \exists x \, \varphi)
> $$
> for every $\mathcal{L}$-formula $\varphi$ and all variables $x, y \in \mathrm{Var}$ (taking care to verify that your proof works both when $x \neq y$ and when $x = y$).

### Problem 2.3.2: Alphabetic Variance (Renaming Bound Variables)

> [!abstract] Problem Statement
> Let $\varphi \in \mathrm{Form}_{\mathcal{L}}$ and $x, y \in \mathrm{Var}$ be such that $y$ is substitutable for $x$ in $\varphi$ and $y \notin \mathrm{FV}(\varphi)$.
> 1. Prove that $x$ is substitutable for $y$ in $\varphi[y/x]$ and that $(\varphi[y/x])[x/y] = \varphi$. (Be careful when $y$ occurs *bound* inside $\varphi$!)
> 2. Prove in $\mathcal{H}_1$ that
>    $$
>    \vdash (\forall x \, \varphi) \leftrightarrow (\forall y \, \varphi[y/x]) \qquad \text{and} \qquad \vdash (\exists x \, \varphi) \leftrightarrow (\exists y \, \varphi[y/x]).
>    $$

### Problem 2.3.3: The Drinker's Paradox

> [!abstract] Problem Statement
> Let $\varphi \in \mathrm{Form}_{\mathcal{L}}$ be any formula, let $x \in \mathrm{Var}$, and let $y \in \mathrm{Var}$ be a variable that does not occur in $\varphi$. Prove in $\mathcal{H}_1$ that
> $$
> \vdash \exists x \, \bigl(\varphi \to \forall y \, \varphi[y/x]\bigr).
> $$
> *(Informally: in any nonempty tavern, there is someone $x$ such that if $x$ is drinking, then everyone is drinking!)*

### Problem 2.3.4: Unsoundness Without the Side Conditions on (Q1) and (Q2)

> [!abstract] Problem Statement
> 1. Suppose we drop the side condition *"provided $t$ is substitutable for $x$ in $\varphi$"* from Axiom (Q1). Using the formula $\varphi :\equiv \exists y \, (x \neq y)$ and the term $t = y$, prove that the resulting calculus derives $\vdash \exists x \forall y \, (x = y)$, and exhibit a structure showing that the modified calculus is **unsound**.
> 2. Suppose instead we drop the side condition *"provided $x \notin \mathrm{FV}(\varphi)$"* from Axiom (Q2). Prove that the resulting calculus derives $\vdash \exists x \, P(x) \to \forall x \, P(x)$ (or $\vdash P(x) \to \forall x \, P(x)$) for any unary predicate $P \in \mathcal{R}$, and deduce that this modification also renders the calculus **unsound**.

### Problem 2.3.5: Replacement of Logically Equivalent Subformulas

> [!abstract] Problem Statement
> Let $\alpha, \beta \in \mathrm{Form}_{\mathcal{L}}$ satisfy $\vdash \alpha \leftrightarrow \beta$.
> 1. Prove by structural induction on $\chi \in \mathrm{Form}_{\mathcal{L}}$ that if $\chi'$ is obtained from $\chi$ by replacing one or more occurrences of the subformula $\alpha$ by $\beta$, then $\vdash \chi \leftrightarrow \chi'$.
> 2. Show by a concrete example that if we weaken the hypothesis from $\vdash \alpha \leftrightarrow \beta$ to $\Gamma \vdash \alpha \leftrightarrow \beta$ for a set of open premises $\Gamma$, then $\Gamma \vdash \chi \leftrightarrow \chi'$ can **fail** when free variables of $\alpha \leftrightarrow \beta$ become bound inside $\chi$.

### Problem 2.3.6: Minimal Equality Axiomatization and Unique Functionality

> [!abstract] Problem Statement
> 1. For any unary function symbol $f \in \mathcal{F}$, give a derivation in $\mathcal{H}_1$ of $\vdash \forall x \exists! y \, (y = f(x))$.
> 2. Suppose we replace Axioms (E2), (E3), and (E4) of $\mathcal{H}_1$ by the single **Indiscernibility Schema**
>    $$
>    (\text{E}^*) \qquad x = y \to \bigl(\varphi[x/z] \to \varphi[y/z]\bigr)
>    $$
>    (for all formulas $\varphi$ and variables $x, y, z$ such that $x$ and $y$ are substitutable for $z$ in $\varphi$). Prove that Axioms (E2), (E3), and (E4) are all derivable from (E1) and $(\text{E}^*)$ alone.

---

# 2.4 Gödel's Completeness Theorem

In Section 2.3, we established half of the fundamental correspondence between syntax and semantics: **Soundness** ($\Gamma \vdash \varphi \implies \Gamma \models \varphi$). Now we face the vastly deeper converse question: **is $\mathcal{H}_1$ complete?** If a sentence $\sigma$ is true in *every* model of $\Gamma$, must there exist a finite formal proof of $\sigma$ from $\Gamma$ inside our tiny Hilbert system $\mathcal{H}_1$?

At first glance, the answer seems almost miraculous—why should a finite syntactic calculus with just nine axiom schemes and two inference rules be powerful enough to capture truth across *all* mathematical structures, finite and infinite, algebraic and geometric, countable and uncountable? Yet in his 1929 doctoral dissertation at the University of Vienna (published in 1930), the twenty-three-year-old Kurt Gödel proved that the answer is **yes**!

> [!warning] Completeness (1929) vs. Incompleteness (1931)
> Do **not** confuse the two most famous theorems in logic, both proved by Kurt Gödel within two years of each other!
> - **Gödel's Completeness Theorem (1929, proved right here):** Our deductive system $\mathcal{H}_1$ for **first-order logic** is *semantically complete*: for every theory $\Gamma$ and sentence $\sigma$, $\Gamma \models \sigma \implies \Gamma \vdash \sigma$. There is no gap between semantic truth-in-all-models and formal provability.
> - **Gödel's First Incompleteness Theorem (1931, proved in Chapter 15):** Any consistent, effectively axiomatizable **theory of arithmetic** $T$ (such as Peano Arithmetic $\mathsf{PA}$) is *syntactically incomplete*: there exists an $\mathcal{L}_A$-sentence $G$ such that $T \not\vdash G$ and $T \not\vdash \neg G$.
>
> Far from contradicting each other, these two theorems work in tandem! Because first-order logic is *complete*, the syntactic undecidability $T \not\vdash G$ and $T \not\vdash \neg G$ immediately means that $T$ has *both* a model in which $G$ is true (the standard model $\mathfrak{N}$) and a non-standard model in which $G$ is false!

## Reduction to the Model Existence Theorem

Watch how effortlessly Completeness reduces to a single existence theorem about consistent theories!

> [!theorem] Theorem: Model Existence Theorem
> Let $\mathcal{L}$ be a first-order signature and let $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ be a consistent set of $\mathcal{L}$-sentences (in $\mathcal{H}_1(\mathcal{L})$). Then $\Gamma$ has a model $\mathcal{M} \models \Gamma$.
>
> Moreover, if $\mathcal{L}$ is countable, then $\Gamma$ has a **countable** model (i.e., $|M| \le \aleph_0$).

Wait: why does the Model Existence Theorem immediately imply Gödel's Completeness Theorem? Let us check in four lines! Suppose $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$, $\sigma \in \mathrm{Sent}_{\mathcal{L}}$, and $\Gamma \not\vdash \sigma$. By our proof-by-contradiction corollary from Section 2.3, $\Gamma \cup \{\neg \sigma\}$ is consistent! Applying the Model Existence Theorem to $\Gamma \cup \{\neg \sigma\}$ produces an $\mathcal{L}$-structure $\mathcal{M}$ such that $\mathcal{M} \models \Gamma \cup \{\neg \sigma\}$, meaning $\mathcal{M} \models \Gamma$ and $\mathcal{M} \not\models \sigma$. Therefore $\Gamma \not\models \sigma$! Taking the contrapositive gives $\Gamma \models \sigma \implies \Gamma \vdash \sigma$!

So the entire heart of Gödel's Completeness Theorem is this single astonishing question: **starting purely from a consistent set $\Gamma$ of formal strings, how do you build a mathematical structure $\mathcal{M}$ out of thin air to satisfy $\Gamma$?**

In 1949, Leon Henkin discovered a proof of breathtaking elegance—one of the cleanest arguments in all of mathematics. Henkin's radical idea is: **build the model directly out of the syntax itself!** Take the closed terms of the language as the objects of the universe, glue together any two terms that the theory says are equal, and read off the truth of atomic relations directly from membership in a maximally consistent extension $\Delta \supseteq \Gamma$.

There is just *one* obstacle to this dream, and spotting it reveals the entire blueprint of Henkin's proof. Suppose $\Delta$ contains an existential sentence $\exists x \, \varphi(x)$ ("there exists a witness satisfying $\varphi$"), yet for *every* closed term $t$ currently in our language, $\varphi[t/x]$ fails to belong to $\Delta$! (Indeed, in $\mathcal{L} = \{P\}$ with no constants at all, there are *no* closed terms whatsoever!) Then our term universe would have no element witnessing $\exists x \, \varphi(x)$, and $\mathcal{M}_\Delta$ would falsify $\exists x \, \varphi(x)$ even though $\exists x \, \varphi(x) \in \Delta$!

Henkin's stroke of genius was to fix this obstacle *before* building the model: expand the language by adjoining a brand-new constant symbol $c_{\varphi, x}$ for every formula $\varphi(x)$, and add the **Henkin axiom**
$$
(\exists x \, \varphi) \to \varphi[c_{\varphi, x}/x]
$$
promising that *if* a witness exists at all, *then* the new constant $c_{\varphi, x}$ serves as one!

## Proof of the Model Existence Theorem (Henkin's Construction)

We now execute Henkin's proof in complete, airtight detail for any **countable** signature $\mathcal{L}$. (Immediately after the proof, we explain how the exact same argument lifts to arbitrary uncountable languages via Zorn's Lemma.)

Let $\mathcal{L} = (\mathcal{C}, \mathcal{F}, \mathcal{R}, \mathrm{ar})$ be a countable signature and let $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ be consistent in $\mathcal{H}_1(\mathcal{L})$.

### Step 1: Expanding $\mathcal{L}$ to a Henkin Language $\mathcal{L}^+$

If we add witness constants only for $\mathcal{L}$-formulas once, the expanded language immediately acquires *new* existential formulas involving those new constants—which themselves need witnesses! We therefore iterate the expansion $\omega$ times.

Define a nested chain of countable signatures $\mathcal{L}_0 \subseteq \mathcal{L}_1 \subseteq \mathcal{L}_2 \subseteq \dots$ recursively:
- Set $\mathcal{L}_0 := \mathcal{L}$.
- Given countable $\mathcal{L}_n$, let
  $$
  \mathcal{F}_n := \bigl\{(\varphi, x) \in \mathrm{Form}_{\mathcal{L}_n} \times \mathrm{Var} \mid \mathrm{FV}(\varphi) \subseteq \{x\}\bigr\}.
  $$
  Since $\mathcal{L}_n$ is countable, $\mathrm{Form}_{\mathcal{L}_n}$ is countably infinite (Problem 2.1.6), so $\mathcal{F}_n$ is countably infinite. Introduce a set of pairwise distinct **fresh constant symbols**
  $$
  C_n := \{c_{\varphi, x} \mid (\varphi, x) \in \mathcal{F}_n\},
  $$
  disjoint from all symbols of $\mathcal{L}_n$, and form $\mathcal{L}_{n+1}$ by adding $C_n$ to the constant symbols of $\mathcal{L}_n$ (keeping $\mathcal{F}$ and $\mathcal{R}$ unchanged).

Finally, set $C := \bigcup_{n=0}^{\infty} C_n$ and define the expanded signature
$$
\mathcal{L}^+ := \bigcup_{n=0}^{\infty} \mathcal{L}_n = (\mathcal{C} \cup C, \mathcal{F}, \mathcal{R}, \mathrm{ar}).
$$
Because a countable union of countable sets is countable, $\mathcal{L}^+$ is still countable (so $\mathrm{Term}_{\mathcal{L}^+}$, $\mathrm{Form}_{\mathcal{L}^+}$, and $\mathrm{Sent}_{\mathcal{L}^+}$ are all countably infinite). Moreover, **every** $\mathcal{L}^+$-formula $\varphi$ is a finite string and thus contains only finitely many constants from $C$, so $\varphi \in \mathrm{Form}_{\mathcal{L}_n}$ for some $n \in \mathbb{N}$! Hence *every* pair $(\varphi, x)$ with $\varphi \in \mathrm{Form}_{\mathcal{L}^+}$ and $\mathrm{FV}(\varphi) \subseteq \{x\}$ has a dedicated witness constant $c_{\varphi, x} \in C$!

Before adding Henkin axioms, let us verify a subtle first point: **$\Gamma$ remains consistent in the larger calculus $\mathcal{H}_1(\mathcal{L}^+)$.**

> [!theorem] Lemma 1: Conservative Extension by Fresh Constants
> If $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ is consistent in $\mathcal{H}_1(\mathcal{L})$, then $\Gamma$ is consistent in $\mathcal{H}_1(\mathcal{L}^+)$.

**Proof:** Suppose for contradiction that $\Gamma$ is inconsistent in $\mathcal{H}_1(\mathcal{L}^+)$. Letting $\bot :\equiv \neg \forall x \, (x = x)$ (an $\mathcal{L}$-sentence!), we have $\Gamma \vdash_{\mathcal{L}^+} \bot$. Let $(\psi_1, D_1), \dots, (\psi_m, D_m)$ be a derivation of $\bot$ from $\Gamma$ in $\mathcal{H}_1(\mathcal{L}^+)$. Only finitely many new constants $c_1, \dots, c_r \in C$ appear in $\psi_1, \dots, \psi_m$. Choose $r$ pairwise distinct fresh variables $y_1, \dots, y_r \in \mathrm{Var}$ that do not occur anywhere in $\psi_1, \dots, \psi_m$, and replace every occurrence of $c_k$ throughout $\psi_1, \dots, \psi_m$ by $y_k$ ($k = 1, \dots, r$). By the exact same line-by-line verification used in the proof of **Generalization on Constants** (Section 2.3), every logical axiom of $\mathcal{H}_1(\mathcal{L}^+)$ transforms into a logical axiom of $\mathcal{H}_1(\mathcal{L})$, every premise in $\Gamma$ is untouched (as $c_k$ does not occur in $\Gamma$), MP and Gen are preserved, and the final line $\bot$ is untouched (as $c_k$ does not occur in $\bot$). Thus $\Gamma \vdash_{\mathcal{L}} \bot$. Since $\vdash_{\mathcal{L}} \forall x \, (x = x)$ (by (E1) and Gen), $\Gamma$ is inconsistent in $\mathcal{H}_1(\mathcal{L})$, a contradiction! $\blacksquare$

### Step 2: Adjoining Henkin Axioms While Preserving Consistency

From this point forward until Step 6, we work entirely inside the fixed calculus $\mathcal{H}_1(\mathcal{L}^+)$ (writing $\vdash$ for $\vdash_{\mathcal{L}^+}$). The key engine preserving consistency is the following single-step lemma, powered directly by **Generalization on Constants**.

> [!theorem] Lemma 2: Consistency of a Single Henkin Axiom
> Let $\Sigma \subseteq \mathrm{Sent}_{\mathcal{L}^+}$ be consistent in $\mathcal{H}_1(\mathcal{L}^+)$, let $\varphi \in \mathrm{Form}_{\mathcal{L}^+}$ with $\mathrm{FV}(\varphi) \subseteq \{x\}$, and let $c \in C$ be a constant symbol that does **not** occur in $\varphi$ or in any sentence of $\Sigma$. Then the set
> $$
> \Sigma \cup \bigl\{(\exists x \, \varphi) \to \varphi[c/x]\bigr\}
> $$
> is consistent in $\mathcal{H}_1(\mathcal{L}^+)$.

**Proof:** Notice first that $(\exists x \, \varphi) \to \varphi[c/x]$ is a sentence (since $\mathrm{FV}(\varphi) \subseteq \{x\}$ and $c$ is closed). Suppose for contradiction that $\Sigma \cup \{(\exists x \, \varphi) \to \varphi[c/x]\}$ is inconsistent. By proof by contradiction,
$$
\Sigma \vdash \neg\bigl((\exists x \, \varphi) \to \varphi[c/x]\bigr).
$$
Using the tautological instances $\vdash \neg(\alpha \to \beta) \to \alpha$ and $\vdash \neg(\alpha \to \beta) \to \neg \beta$ together with MP, we obtain both:
1. $\Sigma \vdash \exists x \, \varphi$ (which by definition is $\Sigma \vdash \neg \forall x \, \neg \varphi$), and
2. $\Sigma \vdash \neg (\varphi[c/x])$ (which equals $(\neg \varphi)[c/x]$).

Because the constant $c$ does not occur in $\Sigma$ or in $\neg \varphi$, **Generalization on Constants** (Section 2.3) applied to (2) yields
$$
\Sigma \vdash \forall x \, \neg \varphi.
$$
Together with (1), we have both $\Sigma \vdash \forall x \, \neg \varphi$ and $\Sigma \vdash \neg \forall x \, \neg \varphi$, contradicting the consistency of $\Sigma$! $\blacksquare$

Now we define an increasing chain of sets of $\mathcal{L}^+$-sentences $\Gamma_0 \subseteq \Gamma_1 \subseteq \Gamma_2 \subseteq \dots$ recursively:
- $\Gamma_0 := \Gamma$;
- $\Gamma_{n+1} := \Gamma_n \cup \bigl\{(\exists x \, \varphi) \to \varphi[c_{\varphi, x}/x] \mid (\varphi, x) \in \mathcal{F}_n\bigr\}$;
- $\Gamma^+ := \bigcup_{n=0}^{\infty} \Gamma_n \subseteq \mathrm{Sent}_{\mathcal{L}^+}$.

Let us verify carefully that **$\Gamma^+$ is consistent** in $\mathcal{H}_1(\mathcal{L}^+)$!
- First, we prove by induction on $n \in \mathbb{N}$ that each $\Gamma_n$ is consistent. The base case $n = 0$ is Lemma 1. For the inductive step, assume $\Gamma_n$ is consistent, and suppose for contradiction that $\Gamma_{n+1}$ is inconsistent. By finiteness of derivations, there exist finitely many distinct pairs $(\varphi_1, x_1), \dots, (\varphi_k, x_k) \in \mathcal{F}_n$ such that
  $$
  \Gamma_n \cup \{\eta_1, \dots, \eta_k\} \quad \text{is inconsistent,} \qquad \text{where } \eta_j :\equiv (\exists x_j \, \varphi_j) \to \varphi_j[c_j/x_j]
  $$
  and $c_j := c_{\varphi_j, x_j} \in C_n$. By construction, every sentence of $\Gamma_n$ and every formula $\varphi_1, \dots, \varphi_k$ belongs to $\mathcal{L}_n$, so *none* of the pairwise distinct fresh constants $c_1, \dots, c_k \in C_n$ occurs in $\Gamma_n$ or in any $\varphi_r$! Therefore, for each $j = 0, 1, \dots, k-1$, the constant $c_{j+1}$ does not occur in $\Gamma_n \cup \{\eta_1, \dots, \eta_j\}$ or in $\varphi_{j+1}$. Applying Lemma 2 inductively $k$ times shows that $\Gamma_n \cup \{\eta_1, \dots, \eta_k\}$ is consistent—a contradiction! Hence $\Gamma_{n+1}$ is consistent.
- Second, if $\Gamma^+ = \bigcup_{n=0}^{\infty} \Gamma_n$ were inconsistent, a finite proof of a contradiction from $\Gamma^+$ would use only finitely many sentences of $\Gamma^+$. Since $\Gamma_0 \subseteq \Gamma_1 \subseteq \dots$ is an increasing chain, all of those finitely many sentences already lie in $\Gamma_N$ for some single $N \in \mathbb{N}$, making $\Gamma_N$ inconsistent—a contradiction!

Thus $\Gamma^+$ is a consistent set of $\mathcal{L}^+$-sentences containing $\Gamma$ and containing the Henkin axiom $(\exists x \, \varphi) \to \varphi[c_{\varphi, x}/x]$ for **every** $\mathcal{L}^+$-formula $\varphi$ with $\mathrm{FV}(\varphi) \subseteq \{x\}$!

### Step 3: Extending $\Gamma^+$ to a Maximally Consistent Henkin Theory $\Delta$ (Lindenbaum's Lemma)

Even though $\Gamma^+$ is consistent and contains all Henkin axioms, it may still leave many sentences undecided. Just as in Chapter 1, we extend $\Gamma^+$ to a **maximally consistent** set of sentences.

Because $\mathcal{L}^+$ is countable, $\mathrm{Sent}_{\mathcal{L}^+}$ is countably infinite; fix an enumeration $\sigma_0, \sigma_1, \sigma_2, \dots$ of all $\mathcal{L}^+$-sentences. Define an increasing chain $\Delta_0 \subseteq \Delta_1 \subseteq \Delta_2 \subseteq \dots$ recursively by:
- $\Delta_0 := \Gamma^+$;
- For each $k \in \mathbb{N}$,
  $$
  \Delta_{k+1} := \begin{cases} \Delta_k \cup \{\sigma_k\} & \text{if } \Delta_k \cup \{\sigma_k\} \text{ is consistent,} \\ \Delta_k & \text{otherwise.} \end{cases}
  $$
Finally, set
$$
\Delta := \bigcup_{k=0}^{\infty} \Delta_k \subseteq \mathrm{Sent}_{\mathcal{L}^+}.
$$

Let us verify the four fundamental properties of $\Delta$:

> [!theorem] Lemma 3: Properties of the Maximal Henkin Theory $\Delta$
> The set $\Delta \subseteq \mathrm{Sent}_{\mathcal{L}^+}$ satisfies $\Gamma \subseteq \Gamma^+ \subseteq \Delta$ and has the following four properties:
> 1. **(Consistency)** $\Delta$ is consistent in $\mathcal{H}_1(\mathcal{L}^+)$.
> 2. **(Maximality / Completeness)** For every $\sigma \in \mathrm{Sent}_{\mathcal{L}^+}$, **either $\sigma \in \Delta$ or $\neg \sigma \in \Delta$** (and never both).
> 3. **(Deductive Closure)** For every $\sigma \in \mathrm{Sent}_{\mathcal{L}^+}$, $\Delta \vdash \sigma \iff \sigma \in \Delta$.
> 4. **(Universal Witness Property)** For every $\varphi \in \mathrm{Form}_{\mathcal{L}^+}$ with $\mathrm{FV}(\varphi) \subseteq \{x\}$, letting $T_0$ denote the set of all closed $\mathcal{L}^+$-terms,
>    $$
>    (\forall x \, \varphi) \in \Delta \iff \text{for every } t \in T_0, \; \varphi[t/x] \in \Delta.
>    $$

**Proof:**
1. By induction on $k$, each $\Delta_k$ is consistent (starting from the consistency of $\Delta_0 = \Gamma^+$). By finiteness of derivations, $\Delta = \bigcup_{k=0}^\infty \Delta_k$ is consistent.
2. Let $\sigma \in \mathrm{Sent}_{\mathcal{L}^+}$. Consistency ensures $\sigma$ and $\neg \sigma$ cannot both lie in $\Delta$. Suppose $\sigma \notin \Delta$. Pick $k$ with $\sigma = \sigma_k$; since $\sigma_k \notin \Delta_{k+1}$, $\Delta_k \cup \{\sigma_k\}$ is inconsistent, so $\Delta_k \vdash \neg \sigma_k$ and hence $\Delta \vdash \neg \sigma$. Now pick $m$ with $\neg \sigma = \sigma_m$. Could $\Delta_m \cup \{\sigma_m\}$ be inconsistent? If so, $\Delta \cup \{\neg \sigma\}$ would be inconsistent, so $\Delta \vdash \neg \neg \sigma$ and thus $\Delta \vdash \sigma$—contradicting $\Delta \vdash \neg \sigma$ and the consistency of $\Delta$! Hence $\Delta_m \cup \{\sigma_m\}$ is consistent, so $\neg \sigma = \sigma_m \in \Delta_{m+1} \subseteq \Delta$.
3. If $\sigma \in \Delta$, trivially $\Delta \vdash \sigma$. Conversely, if $\Delta \vdash \sigma$, then we cannot have $\neg \sigma \in \Delta$ (by consistency of $\Delta$), so by part 2 we must have $\sigma \in \Delta$.
4. $(\Rightarrow)$ Suppose $(\forall x \, \varphi) \in \Delta$, and let $t \in T_0$ be any closed $\mathcal{L}^+$-term. Because $t$ is closed, $t$ is automatically substitutable for $x$ in $\varphi$, and $\varphi[t/x]$ is a sentence. By Axiom (Q1), $\vdash (\forall x \, \varphi) \to \varphi[t/x]$, so $\Delta \vdash \varphi[t/x]$. By part 3, $\varphi[t/x] \in \Delta$.

   $(\Leftarrow)$ Suppose $\varphi[t/x] \in \Delta$ for every $t \in T_0$, and assume for contradiction that $(\forall x \, \varphi) \notin \Delta$. By part 2, $(\neg \forall x \, \varphi) \in \Delta$. Observe that $\vdash (\neg \forall x \, \varphi) \to (\exists x \, \neg \varphi)$ is a theorem of $\mathcal{H}_1$: indeed, from the tautology $\vdash \neg \neg \varphi \to \varphi$, Gen gives $\vdash \forall x \, (\neg \neg \varphi \to \varphi)$, Quantifier Distribution gives $\vdash (\forall x \, \neg \neg \varphi) \to (\forall x \, \varphi)$, and contraposition gives $\vdash (\neg \forall x \, \varphi) \to (\neg \forall x \, \neg \neg \varphi)$, which by definition is $\vdash (\neg \forall x \, \varphi) \to (\exists x \, \neg \varphi)$. By part 3, $(\exists x \, \neg \varphi) \in \Delta$.

   Now invoke our **Henkin axioms**! Because $\neg \varphi \in \mathrm{Form}_{\mathcal{L}^+}$ has $\mathrm{FV}(\neg \varphi) \subseteq \{x\}$, its witness constant $c := c_{\neg \varphi, x} \in C \subseteq T_0$ has the Henkin axiom
   $$
   \bigl((\exists x \, \neg \varphi) \to (\neg \varphi)[c/x]\bigr) \in \Gamma^+ \subseteq \Delta.
   $$
   By MP and part 3, $(\neg \varphi)[c/x] = \neg (\varphi[c/x]) \in \Delta$. Yet $c \in T_0$, so by our hypothesis $\varphi[c/x] \in \Delta$ as well—contradicting the consistency of $\Delta$! Therefore $(\forall x \, \varphi) \in \Delta$. $\blacksquare$

### Step 4: Constructing the Canonical Quotient Structure $\mathcal{M}_\Delta$

We are finally ready to turn syntax into a genuine $\mathcal{L}^+$-structure! Let $T_0 \subseteq \mathrm{Term}_{\mathcal{L}^+}$ be the set of all **closed $\mathcal{L}^+$-terms**. Notice that $T_0 \neq \emptyset$ (since $C \subseteq T_0$ is countably infinite) and $T_0$ is countable (as a subset of the countable set $\mathrm{Term}_{\mathcal{L}^+}$).

Define a binary relation $\sim$ on $T_0$ by setting, for all $t_1, t_2 \in T_0$:
$$
t_1 \sim t_2 \iff (t_1 = t_2) \in \Delta.
$$
Let us check that $\sim$ is an **equivalence relation** on $T_0$ using our Term-Instantiated Equality Laws (Section 2.3) and Deductive Closure (Lemma 3.3):
- *Reflexivity:* $\vdash t = t$, so $(t = t) \in \Delta$, i.e., $t \sim t$.
- *Symmetry:* If $t_1 \sim t_2$, then $(t_1 = t_2) \in \Delta$; since $\vdash t_1 = t_2 \to t_2 = t_1$, we get $\Delta \vdash t_2 = t_1$, so $(t_2 = t_1) \in \Delta$, i.e., $t_2 \sim t_1$.
- *Transitivity:* If $t_1 \sim t_2$ and $t_2 \sim t_3$, then $(t_1 = t_2) \in \Delta$ and $(t_2 = t_3) \in \Delta$; since $\vdash (t_1 = t_2 \land t_2 = t_3) \to t_1 = t_3$, propositional logic and MP give $\Delta \vdash t_1 = t_3$, so $(t_1 = t_3) \in \Delta$, i.e., $t_1 \sim t_3$.

For each $t \in T_0$, let $[t] := \{u \in T_0 \mid t \sim u\}$ denote its equivalence class, and define the quotient set
$$
M_\Delta := T_0 / {\sim} = \{[t] \mid t \in T_0\}.
$$
Because $T_0$ is nonempty and countable, the domain $M_\Delta$ is **nonempty** and **countable** ($1 \le |M_\Delta| \le \aleph_0$).

We now equip $M_\Delta$ with the canonical $\mathcal{L}^+$-structure $\mathcal{M}_\Delta$:
- For every constant symbol $c \in \mathcal{C} \cup C$:
  $$
  c^{\mathcal{M}_\Delta} := [c].
  $$
- For every $n$-ary function symbol $f \in \mathcal{F}$ and all $[t_1], \dots, [t_n] \in M_\Delta$:
  $$
  f^{\mathcal{M}_\Delta}([t_1], \dots, [t_n]) := \bigl[f(t_1, \dots, t_n)\bigr].
  $$
- For every $n$-ary relation symbol $R \in \mathcal{R}$ and all $[t_1], \dots, [t_n] \in M_\Delta$:
  $$
  ([t_1], \dots, [t_n]) \in R^{\mathcal{M}_\Delta} \iff R(t_1, \dots, t_n) \in \Delta.
  $$

**Well-Definedness Check (Congruence via E4):** Because $f^{\mathcal{M}_\Delta}$ and $R^{\mathcal{M}_\Delta}$ are defined using *representatives* $t_1, \dots, t_n$ of equivalence classes, we MUST verify they do not depend on the choice of representatives! Suppose $[t_i] = [u_i]$ for all $i = 1, \dots, n$, meaning $(t_i = u_i) \in \Delta$ for every $i$. By Term-Instantiated Equality Laws (4) and (5) (derived directly from Axiom (E4)) together with Deductive Closure of $\Delta$:
- $\Delta \vdash f(t_1, \dots, t_n) = f(u_1, \dots, u_n)$, so $\bigl(f(t_1, \dots, t_n) = f(u_1, \dots, u_n)\bigr) \in \Delta$, which means $\bigl[f(t_1, \dots, t_n)\bigr] = \bigl[f(u_1, \dots, u_n)\bigr]$.
- $\Delta \vdash R(t_1, \dots, t_n) \leftrightarrow R(u_1, \dots, u_n)$, so $R(t_1, \dots, t_n) \in \Delta \iff R(u_1, \dots, u_n) \in \Delta$.

Therefore $\mathcal{M}_\Delta$ is a completely well-defined $\mathcal{L}^+$-structure!

### Step 5: Closed Term Evaluation and Henkin's Truth Lemma

First, a three-line structural induction shows that every closed $\mathcal{L}^+$-term $t \in T_0$ names *its own equivalence class* in $\mathcal{M}_\Delta$:
$$
t^{\mathcal{M}_\Delta} = [t].
$$
Indeed, for a constant $c \in \mathcal{C} \cup C$, $c^{\mathcal{M}_\Delta} = [c]$ by definition; for $t = f(t_1, \dots, t_n)$, the induction hypothesis gives
$$
\bigl(f(t_1, \dots, t_n)\bigr)^{\mathcal{M}_\Delta} = f^{\mathcal{M}_\Delta}(t_1^{\mathcal{M}_\Delta}, \dots, t_n^{\mathcal{M}_\Delta}) = f^{\mathcal{M}_\Delta}([t_1], \dots, [t_n]) = \bigl[f(t_1, \dots, t_n)\bigr].
$$

Now comes the crescendo of the entire proof: **Henkin's Truth Lemma**, asserting that semantic truth in $\mathcal{M}_\Delta$ coincides *exactly* with syntactic membership in $\Delta$!

> [!theorem] Lemma 4: Henkin's Truth Lemma
> For every $\mathcal{L}^+$-sentence $\sigma \in \mathrm{Sent}_{\mathcal{L}^+}$,
> $$
> \mathcal{M}_\Delta \models \sigma \iff \sigma \in \Delta.
> $$

**Proof:** Define the **logical complexity** $\mathrm{comp}(\varphi) \in \mathbb{N}$ of a formula $\varphi \in \mathrm{Form}_{\mathcal{L}^+}$ to be the total number of occurrences of the logical symbols $\neg$, $\to$, and $\forall$ in $\varphi$. Notice a vital property of this measure: substituting *any* term $t$ for a variable $x$ alters only atomic subformulas and introduces zero connectives or quantifiers, so $\mathrm{comp}(\varphi[t/x]) = \mathrm{comp}(\varphi) < \mathrm{comp}(\forall x \, \varphi)$! (This is why we induct on $\mathrm{comp}(\sigma)$ rather than raw string length!)

We prove $\mathcal{M}_\Delta \models \sigma \iff \sigma \in \Delta$ for all $\sigma \in \mathrm{Sent}_{\mathcal{L}^+}$ by strong induction on $\mathrm{comp}(\sigma)$.

1. **Base Case ($\mathrm{comp}(\sigma) = 0$, so $\sigma$ is an atomic sentence):**
   - If $\sigma = (t_1 = t_2)$ with $t_1, t_2 \in T_0$, then using closed term evaluation $t_i^{\mathcal{M}_\Delta} = [t_i]$:
     $$
     \mathcal{M}_\Delta \models (t_1 = t_2) \iff t_1^{\mathcal{M}_\Delta} = t_2^{\mathcal{M}_\Delta} \iff [t_1] = [t_2] \iff t_1 \sim t_2 \iff (t_1 = t_2) \in \Delta.
     $$
   - If $\sigma = R(t_1, \dots, t_n)$ with $t_1, \dots, t_n \in T_0$, then:
     $$
     \mathcal{M}_\Delta \models R(t_1, \dots, t_n) \iff ([t_1], \dots, [t_n]) \in R^{\mathcal{M}_\Delta} \iff R(t_1, \dots, t_n) \in \Delta.
     $$

2. **Negation ($\sigma = \neg \psi$, where $\psi \in \mathrm{Sent}_{\mathcal{L}^+}$ and $\mathrm{comp}(\psi) < \mathrm{comp}(\sigma)$):**
   Using the induction hypothesis on $\psi$ together with consistency and maximality of $\Delta$ (Lemma 3.1–3.2):
   $$
   \mathcal{M}_\Delta \models \neg \psi \iff \mathcal{M}_\Delta \not\models \psi \stackrel{\text{IH}}{\iff} \psi \notin \Delta \iff \neg \psi \in \Delta.
   $$

3. **Implication ($\sigma = \psi \to \chi$, where $\psi, \chi \in \mathrm{Sent}_{\mathcal{L}^+}$ and $\mathrm{comp}(\psi), \mathrm{comp}(\chi) < \mathrm{comp}(\sigma)$):**
   By the induction hypothesis,
   $$
   \mathcal{M}_\Delta \models (\psi \to \chi) \iff (\mathcal{M}_\Delta \models \psi \implies \mathcal{M}_\Delta \models \chi) \stackrel{\text{IH}}{\iff} (\psi \in \Delta \implies \chi \in \Delta).
   $$
   It remains to verify $(\psi \in \Delta \implies \chi \in \Delta) \iff (\psi \to \chi) \in \Delta$:
   - $(\Leftarrow)$ If $(\psi \to \chi) \in \Delta$ and $\psi \in \Delta$, then MP and Deductive Closure (Lemma 3.3) yield $\chi \in \Delta$.
   - $(\Rightarrow)$ Suppose $\psi \in \Delta \implies \chi \in \Delta$. Either $\chi \in \Delta$, in which case Axiom (L1) $\chi \to (\psi \to \chi)$ and Deductive Closure yield $(\psi \to \chi) \in \Delta$; or $\chi \notin \Delta$, in which case our implication forces $\psi \notin \Delta$, so by maximality $\neg \psi \in \Delta$, and the tautological instance $\vdash \neg \psi \to (\psi \to \chi)$ with Deductive Closure again yields $(\psi \to \chi) \in \Delta$.

4. **Universal Quantification ($\sigma = \forall x \, \varphi$, where $\mathrm{FV}(\varphi) \subseteq \{x\}$):**
   Fix any variable assignment $s: \mathrm{Var} \to M_\Delta$. Every element $a \in M_\Delta$ has the form $a = [t] = t^{\mathcal{M}_\Delta}[s]$ for some closed term $t \in T_0$. Moreover, every closed term $t \in T_0$ is automatically substitutable for $x$ in $\varphi$, and $\varphi[t/x]$ is a sentence with $\mathrm{comp}(\varphi[t/x]) = \mathrm{comp}(\varphi) = \mathrm{comp}(\sigma) - 1 < \mathrm{comp}(\sigma)$! By the **Substitution Lemma** (Section 2.2), for every $t \in T_0$,
   $$
   \mathcal{M}_\Delta \models \varphi\bigl[s[x \mapsto [t]]\bigr] \iff \mathcal{M}_\Delta \models \varphi\bigl[s[x \mapsto t^{\mathcal{M}_\Delta}[s]]\bigr] \iff \mathcal{M}_\Delta \models (\varphi[t/x])[s] \iff \mathcal{M}_\Delta \models \varphi[t/x].
   $$
   Chaining Tarski's clause 5, the Substitution Lemma, the induction hypothesis, and our **Universal Witness Property** (Lemma 3.4) completes the proof:
   $$
   \begin{aligned}
   \mathcal{M}_\Delta \models \forall x \, \varphi &\iff \text{for every } a \in M_\Delta, \; \mathcal{M}_\Delta \models \varphi\bigl[s[x \mapsto a]\bigr] \\
   &\iff \text{for every } t \in T_0, \; \mathcal{M}_\Delta \models \varphi[t/x] \\
   &\stackrel{\text{IH}}{\iff} \text{for every } t \in T_0, \; \varphi[t/x] \in \Delta \\
   &\stackrel{\text{Lemma 3.4}}{\iff} (\forall x \, \varphi) \in \Delta. \qquad \blacksquare
   \end{aligned}
   $$

### Step 6: Taking the $\mathcal{L}$-Reduct

Because $\Gamma \subseteq \Gamma^+ \subseteq \Delta$, Henkin's Truth Lemma immediately implies that $\mathcal{M}_\Delta \models \sigma$ for every $\sigma \in \Gamma$. Wait—there is one tiny cosmetic detail left: $\mathcal{M}_\Delta$ is an $\mathcal{L}^+$-structure (interpreting all the auxiliary Henkin constants $C$), whereas we need an **$\mathcal{L}$-structure**!

Define the **$\mathcal{L}$-reduct** $\mathcal{M} := \mathcal{M}_\Delta \upharpoonright \mathcal{L}$ to have the exact same domain $M := M_\Delta$ and the exact same interpretations $c^{\mathcal{M}} := c^{\mathcal{M}_\Delta}$ ($c \in \mathcal{C}$), $f^{\mathcal{M}} := f^{\mathcal{M}_\Delta}$ ($f \in \mathcal{F}$), and $R^{\mathcal{M}} := R^{\mathcal{M}_\Delta}$ ($R \in \mathcal{R}$)—simply forgetting the interpretations of the auxiliary constants in $C$. A routine structural induction shows that for every $\mathcal{L}$-term $t$, $t^{\mathcal{M}}[s] = t^{\mathcal{M}_\Delta}[s]$, and for every $\mathcal{L}$-formula $\varphi$, $\mathcal{M} \models \varphi[s] \iff \mathcal{M}_\Delta \models \varphi[s]$.

Therefore, for every $\sigma \in \Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$, we have $\mathcal{M} \models \sigma$, so $\mathcal{M} \models \Gamma$! Furthermore, $|M| = |M_\Delta| \le \aleph_0$, so $\mathcal{M}$ is countable. This completes the proof of the **Model Existence Theorem** for countable languages! $\blacksquare$

> [!note] Extending Henkin's Proof to Uncountable Languages
> What if the signature $\mathcal{L}$ is uncountable, of infinite cardinality $\kappa = |\mathcal{L}| > \aleph_0$? Almost nothing changes!
> - In Step 1, $|\mathcal{F}_n| = \kappa$ at every finite stage $n \in \mathbb{N}$, so adjoining $C_n$ keeps $|\mathcal{L}_{n+1}| = \kappa$, and the final Henkin language $\mathcal{L}^+ = \bigcup_{n=0}^{\infty} \mathcal{L}_n$ still has cardinality $\kappa$ (hence $|T_0| = \kappa$).
> - Step 2 works verbatim—finiteness of derivations never depends on countability!
> - Only Step 3 (Lindenbaum's Lemma) changes: since we can no longer enumerate $\mathrm{Sent}_{\mathcal{L}^+}$ by $\mathbb{N}$, we extend $\Gamma^+$ to a maximally consistent set $\Delta \supseteq \Gamma^+$ using **Zorn's Lemma** (or transfinite recursion along a well-ordering of $\mathrm{Sent}_{\mathcal{L}^+}$, which we will justify rigorously from the Axiom of Choice in **Chapter 6**!).
> - Steps 4, 5, and 6 then proceed word-for-word, producing a model $\mathcal{M} \models \Gamma$ of cardinality $|M| \le |T_0| = \max(\aleph_0, |\mathcal{L}|)$!

## Gödel's Completeness Theorem

Combining the Soundness Theorem (Section 2.3) with the Model Existence Theorem delivers the crown jewel of Chapter 2.

> [!theorem] Theorem: Gödel's Completeness Theorem (1929)
> Let $\mathcal{L}$ be a first-order signature. For every set of $\mathcal{L}$-sentences $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ and every $\mathcal{L}$-sentence $\sigma \in \mathrm{Sent}_{\mathcal{L}}$,
> $$
> \Gamma \vdash \sigma \iff \Gamma \models \sigma.
> $$
> In particular, an $\mathcal{L}$-sentence $\sigma$ is a theorem of $\mathcal{H}_1$ if and only if $\sigma$ is logically valid ($\vdash \sigma \iff \models \sigma$), and $\Gamma$ is consistent if and only if $\Gamma$ is satisfiable.

**Proof:** The forward implication ($\Gamma \vdash \sigma \implies \Gamma \models \sigma$) is the Soundness Theorem. For the reverse implication, assume $\Gamma \not\vdash \sigma$. Then $\Gamma \cup \{\neg \sigma\}$ is consistent. By the Model Existence Theorem, there exists an $\mathcal{L}$-structure $\mathcal{M}$ such that $\mathcal{M} \models \Gamma \cup \{\neg \sigma\}$. Thus $\mathcal{M} \models \Gamma$ and $\mathcal{M} \not\models \sigma$, proving $\Gamma \not\models \sigma$. Contrapositively, $\Gamma \models \sigma \implies \Gamma \vdash \sigma$. $\blacksquare$

*(In Problem 2.4.4, you will extend Gödel's Completeness Theorem from sentences to arbitrary open formulas $\Gamma \cup \{\varphi\}$ by replacing free variables with fresh constants!)*

> [!example] Example: Watching Henkin Witnesses Spin Up an Infinite Chain
> Let $\mathcal{L} = \{<\}$ and let $\Gamma$ consist of the axioms for a strict linear order without a greatest element:
> - $\forall x \, \neg(x < x)$ (irreflexivity),
> - $\forall x \forall y \forall z \, ((x < y \land y < z) \to x < z)$ (transitivity),
> - $\forall x \forall y \, (x < y \lor x = y \lor y < x)$ (trichotomy),
> - $\forall x \exists y \, (x < y)$ (no greatest element).
>
> Trace concretely how Henkin's witness constants generate an infinite strictly ascending sequence inside the canonical model $\mathcal{M}_\Delta$.

**Solution:** Notice first that $\mathcal{L} = \{<\}$ has **no constant symbols at all**—so without Henkin constants, $T_0$ would be empty!

In Step 1, even at stage $n = 0$, $\mathcal{F}_0$ includes the pair $(x = x, x)$, so $C_0$ contributes a fresh constant $d_0 := c_{x=x, x} \in C_0 \subseteq \mathcal{L}_1$. Now trace the cascade of Henkin witnesses across stages $n = 1, 2, 3, \dots$:
- Since $d_0 \in \mathcal{L}_1$, the formula $\varphi_1(y) :\equiv (d_0 < y)$ belongs to $\mathcal{F}_1$, so $C_1$ supplies a witness constant $d_1 := c_{\varphi_1, y} \in C_1 \subseteq \mathcal{L}_2$ together with the Henkin axiom
  $$
  \bigl(\exists y \, (d_0 < y)\bigr) \to (d_0 < d_1) \in \Gamma_2 \subseteq \Delta.
  $$
  Now, because $\forall x \exists y \, (x < y) \in \Gamma \subseteq \Delta$, instantiating $x$ with the closed term $d_0$ via (Q1) gives $\Delta \vdash \exists y \, (d_0 < y)$, so $\exists y \, (d_0 < y) \in \Delta$. By MP with the Henkin axiom and Deductive Closure,
  $$
  (d_0 < d_1) \in \Delta!
  $$
- Next, since $d_1 \in \mathcal{L}_2$, the formula $\varphi_2(y) :\equiv (d_1 < y)$ belongs to $\mathcal{F}_2$, contributing $d_2 := c_{\varphi_2, y} \in C_2$ and its Henkin axiom $(\exists y \, (d_1 < y)) \to (d_1 < d_2) \in \Gamma_3 \subseteq \Delta$. By the exact same reasoning, $(d_1 < d_2) \in \Delta$!
- Continuing inductively across all $k \in \mathbb{N}$ produces an infinite sequence of constants $d_0, d_1, d_2, \dots \in C$ such that $(d_k < d_{k+1}) \in \Delta$ for every $k \in \mathbb{N}$.

Inside the canonical quotient structure $\mathcal{M}_\Delta$, transitivity and irreflexivity in $\Delta$ guarantee that whenever $j < k$, we have $(d_j < d_k) \in \Delta$ and therefore $(d_j = d_k) \notin \Delta$ (since $\Delta \vdash \neg(d_j < d_j)$ and Leibniz's Law forbids both $d_j < d_k$ and $d_j = d_k$!). Hence the equivalence classes $[d_0], [d_1], [d_2], \dots \in M_\Delta$ are **pairwise distinct** and satisfy
$$
[d_0] <^{\mathcal{M}_\Delta} [d_1] <^{\mathcal{M}_\Delta} [d_2] <^{\mathcal{M}_\Delta} \dots
$$
This example reveals why a *single* round of adding Henkin constants is never enough: each witness $d_k$ triggers a new existential demand $\exists y \, (d_k < y)$ that must be witnessed at stage $k+1$! $\blacksquare$

> [!figure] Figure Placeholder: Figure 2.4 - Henkin Witness Construction Generating an Infinite Chain
> *Animation illustrating iterative Henkin constant expansion across $\mathcal{L}_0 \subseteq \mathcal{L}_1 \subseteq \mathcal{L}_2 \subseteq \cdots \subseteq \mathcal{L}^+$ and the resulting infinite ascending chain $[d_0] < [d_1] < [d_2] < \cdots$ in the canonical quotient model $\mathcal{M}_\Delta$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch02 - First-Order Logic/fig_2_4_henkin_witness_chain/fig_2_4_henkin_witness_chain.webm`

> [!example] Example: Tracing a Canonical Term-Quotient Model $\mathcal{M}_\Delta$
> Consider $\mathcal{L} = \{0, S\}$ (a constant $0$ and a unary function symbol $S$) and the consistent theory
> $$
> \Gamma := \bigl\{\forall x \, (S(S(x)) = x), \;\; S(0) \neq 0, \;\; \forall x \, (x = 0 \lor x = S(0))\bigr\}.
> $$
> Explicitly determine the domain $M_\Delta = T_0 / {\sim}$ and the interpretations $0^{\mathcal{M}_\Delta}$ and $S^{\mathcal{M}_\Delta}$ of the canonical Henkin structure $\mathcal{M}_\Delta$ built from any maximally consistent Henkin extension $\Delta \supseteq \Gamma$, and identify $\mathcal{M}_\Delta \upharpoonright \mathcal{L}$ up to isomorphism.

**Solution:** Let $\Delta \subseteq \mathrm{Sent}_{\mathcal{L}^+}$ be any maximally consistent Henkin extension of $\Gamma$, and let $T_0$ be the countably infinite set of all closed $\mathcal{L}^+$-terms (which contains $0, S(0), S(S(0)), \dots$ as well as $c, S(c), S(S(c)), \dots$ for all infinitely many Henkin constants $c \in C$).

Take *any* closed term $t \in T_0$. Because $\forall x \, (x = 0 \lor x = S(0)) \in \Gamma \subseteq \Delta$, Axiom (Q1) gives $\Delta \vdash (t = 0) \lor (t = S(0))$. Could both $(t = 0) \notin \Delta$ and $(t = S(0)) \notin \Delta$? No: by maximality of $\Delta$, that would put both $\neg(t = 0) \in \Delta$ and $\neg(t = S(0)) \in \Delta$, contradicting $\Delta \vdash (t = 0) \lor (t = S(0))$. Therefore, **every** closed term $t \in T_0$ satisfies either $t \sim 0$ or $t \sim S(0)$!

Could we have $[0] = [S(0)]$? No, because $(S(0) \neq 0) \in \Gamma \subseteq \Delta$, so by consistency of $\Delta$ we have $(S(0) = 0) \notin \Delta$, i.e., $0 \not\sim S(0)$. Consequently, even though $T_0$ is countably infinite, the quotient collapses to **exactly two** equivalence classes:
$$
M_\Delta = \bigl\{[0], \; [S(0)]\bigr\}!
$$
(For example, since $\Delta \vdash S(S(0)) = 0$, we have $[S(S(0))] = [0]$, $[S(S(S(0)))] = [S(0)]$, and every Henkin constant $c \in C$ lands in either $[0]$ or $[S(0)]$ depending on which of $c = 0$ or $c = S(0)$ entered $\Delta$ during Lindenbaum's extension!)

Now check the interpretations in $\mathcal{M}_\Delta \upharpoonright \mathcal{L}$:
- $0^{\mathcal{M}_\Delta} = [0]$;
- $S^{\mathcal{M}_\Delta}([0]) = [S(0)]$;
- $S^{\mathcal{M}_\Delta}([S(0)]) = [S(S(0))] = [0]$.

Thus $\mathcal{M}_\Delta \upharpoonright \mathcal{L}$ is isomorphic to $(\mathbb{Z}/2\mathbb{Z}, \, \bar{0}, \, x \mapsto x + \bar{1})$! Notice how the quotient $T_0 / {\sim}$ effortlessly collapses an infinite term algebra into a $2$-element model whenever $\Gamma$ enforces finiteness. $\blacksquare$

## 2.4 Exercises

### Problem 2.4.1: Indispensability of the Henkin Witness Property

> [!abstract] Problem Statement
> Let $\mathcal{L} = (\mathcal{C}, \emptyset, \{P\}, \mathrm{ar})$ where $\mathcal{C} = \{c_0, c_1, c_2, \dots\}$ is a countably infinite set of constants and $P$ is a unary relation symbol. Consider the set of $\mathcal{L}$-sentences
> $$
> \Gamma := \bigl\{P(c_n) \mid n \in \mathbb{N}\bigr\} \cup \bigl\{\exists x \, \neg P(x)\bigr\}.
> $$
> 1. Prove that $\Gamma$ is consistent (by exhibiting a model of $\Gamma$ and appealing to Soundness).
> 2. Extend $\Gamma$ directly inside $\mathcal{L}$ (without adding any new witness constants!) to a maximally consistent set $\Delta \subseteq \mathrm{Sent}_{\mathcal{L}}$ via Lindenbaum's Lemma, and form the canonical quotient structure $\mathcal{M}_\Delta$ on the closed $\mathcal{L}$-terms $T_0 / {\sim}$ exactly as in Step 4. Prove that $\mathcal{M}_\Delta \not\models \exists x \, \neg P(x)$, so $\mathcal{M}_\Delta$ is **not** a model of $\Delta$!
> 3. Identify the exact step in the proof of Henkin's Truth Lemma that breaks down here.

### Problem 2.4.2: Countable Infinite Models via Henkin's Construction

> [!abstract] Problem Statement
> Let $\mathcal{L}$ be a countable signature and let $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ be a consistent set of sentences such that $\Gamma$ has **no finite models**. Prove directly from the countable Model Existence Theorem that $\Gamma$ has a countably infinite model (i.e., a model $\mathcal{M} \models \Gamma$ with $|M| = \aleph_0$).

### Problem 2.4.3: Why the Quotient by $\sim$ Is Essential

> [!abstract] Problem Statement
> Suppose in Step 4 of Henkin's proof we skipped taking equivalence classes modulo $\sim$ and attempted to define a structure $\mathcal{N}_\Delta$ directly on the raw set of closed terms $T_0$, setting $c^{\mathcal{N}_\Delta} = c$, $f^{\mathcal{N}_\Delta}(t_1, \dots, t_n) = f(t_1, \dots, t_n)$, and $(t_1, \dots, t_n) \in R^{\mathcal{N}_\Delta} \iff R(t_1, \dots, t_n) \in \Delta$.
> 1. Show, using the consistent sentence $\forall x \forall y \, (x = y)$ in a signature with two constants $c_1, c_2$, that $\mathcal{N}_\Delta$ fails to satisfy $\Delta$.
> 2. Suppose instead that $\mathcal{L}$ is a language *without* the built-in equality symbol $=$ (so all atomic formulas have the form $R(t_1, \dots, t_n)$ and Axioms (E1)–(E4) are dropped). Verify whether $\mathcal{N}_\Delta$ then satisfies Henkin's Truth Lemma without quotienting!

### Problem 2.4.4: Extended Completeness Theorem for Open Formulas

> [!abstract] Problem Statement
> Prove the **Extended Completeness Theorem**: for every first-order signature $\mathcal{L}$, every set of $\mathcal{L}$-formulas $\Gamma \subseteq \mathrm{Form}_{\mathcal{L}}$, and every $\mathcal{L}$-formula $\varphi \in \mathrm{Form}_{\mathcal{L}}$ (allowing arbitrary free variables in both $\Gamma$ and $\varphi$),
> $$
> \Gamma \models \varphi \implies \Gamma \vdash \varphi.
> $$
> *(Suggestion: expand $\mathcal{L}$ by introducing a distinct fresh constant symbol $c_x$ for each variable $x \in \mathrm{Var}$; replace all free occurrences of every variable $x$ in $\Gamma$ and $\varphi$ simultaneously by $c_x$ to obtain closed sentences $\Gamma^*$ and $\varphi^*$; verify that $\Gamma \models \varphi \implies \Gamma^* \models \varphi^*$ and $\Gamma^* \vdash_{\mathcal{L}^*} \varphi^* \implies \Gamma \vdash_{\mathcal{L}} \varphi$—taking care with bound variables that might collide with free variables during the reverse translation!)*

### Problem 2.4.5: Syntactically Complete Theories and Elementary Equivalence

> [!abstract] Problem Statement
> A set of sentences $T \subseteq \mathrm{Sent}_{\mathcal{L}}$ is called a **complete theory** (or **syntactically complete**) if $T$ is consistent and for every $\sigma \in \mathrm{Sent}_{\mathcal{L}}$, either $T \vdash \sigma$ or $T \vdash \neg \sigma$. Using Gödel's Completeness Theorem, prove that the following three conditions on a set of sentences $T \subseteq \mathrm{Sent}_{\mathcal{L}}$ are equivalent:
> 1. $T$ is a complete theory;
> 2. $T$ is satisfiable, and any two models $\mathcal{M}, \mathcal{N}$ of $T$ are elementarily equivalent ($\mathcal{M} \equiv \mathcal{N}$);
> 3. There exists an $\mathcal{L}$-structure $\mathcal{M}$ such that $\{\sigma \in \mathrm{Sent}_{\mathcal{L}} \mid T \vdash \sigma\} = \mathrm{Th}(\mathcal{M})$.

### Problem 2.4.6: Infinite Disjunctions and Completeness

> [!abstract] Problem Statement
> Let $T \subseteq \mathrm{Sent}_{\mathcal{L}}$ be a set of sentences and let $\{\sigma_i \mid i \in I\} \subseteq \mathrm{Sent}_{\mathcal{L}}$ be an arbitrary (possibly infinite) indexed family of sentences. Suppose that for every model $\mathcal{M} \models T$, there exists at least one index $i \in I$ such that $\mathcal{M} \models \sigma_i$. Using Gödel's Completeness Theorem (and Soundness), prove that there exists a **finite** subset $\{i_1, \dots, i_k\} \subseteq I$ such that
> $$
> T \vdash \sigma_{i_1} \lor \sigma_{i_2} \lor \dots \lor \sigma_{i_k}.
> $$

---

# 2.5 Compactness, Löwenheim–Skolem, and Expressive Limits

Gödel's Completeness Theorem might look at first like a purely internal victory for logic—reassuring us that we did not forget any axioms when writing down $\mathcal{H}_1$. In fact, its consequences explode outward into every corner of mathematics. Because formal derivations are *finite* objects while semantic satisfaction ranges over *infinite* structures, bridging $\vdash$ and $\models$ transfers the finiteness of syntax directly into semantics!

The result is the **Compactness Theorem**—arguably the single most powerful tool in model theory—followed immediately by the **Löwenheim–Skolem Theorems**, which show that first-order logic cannot control the cardinality of infinite models, and a suite of impossibility theorems pinpointing exactly what first-order logic *cannot* express.

## The First-Order Compactness Theorem

In Chapter 1, we proved the Compactness Theorem for propositional logic. Armed with Gödel's Completeness Theorem, its first-order generalization drops out in a single crisp paragraph!

> [!theorem] Theorem: First-Order Compactness Theorem
> Let $\mathcal{L}$ be a first-order signature and let $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ be a set of $\mathcal{L}$-sentences. Then $\Gamma$ has a model if and only if **every finite subset** $\Gamma_0 \subseteq \Gamma$ has a model.

**Proof:**
$(\Rightarrow)$ If $\mathcal{M} \models \Gamma$, then $\mathcal{M} \models \Gamma_0$ for every finite subset $\Gamma_0 \subseteq \Gamma$.

$(\Leftarrow)$ We prove the contrapositive. Suppose $\Gamma$ has **no** model. By the **Model Existence Theorem** (Section 2.4), $\Gamma$ must be inconsistent in $\mathcal{H}_1(\mathcal{L})$, meaning there is some formula $\psi$ such that $\Gamma \vdash \psi$ and $\Gamma \vdash \neg \psi$. Because every formal derivation is a *finite* sequence of formulas, these two derivations cite only finitely many sentences from $\Gamma$; let $\Gamma_0 \subseteq \Gamma$ be the finite set of all premises appearing in either derivation. Then $\Gamma_0 \vdash \psi$ and $\Gamma_0 \vdash \neg \psi$, so $\Gamma_0$ is inconsistent. By the **Soundness Theorem** (Section 2.3), $\Gamma_0$ has no model! Therefore, if every finite subset of $\Gamma$ has a model, then $\Gamma$ itself has a model. $\blacksquare$

> [!theorem] Corollary: Semantic Finiteness of Entailment
> For any $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ and $\sigma \in \mathrm{Sent}_{\mathcal{L}}$, we have $\Gamma \models \sigma$ if and only if there exists a **finite** subset $\Gamma_0 \subseteq \Gamma$ such that $\Gamma_0 \models \sigma$.

**Proof:** By definition, $\Gamma \models \sigma$ iff $\Gamma \cup \{\neg \sigma\}$ has no model. By the Compactness Theorem, $\Gamma \cup \{\neg \sigma\}$ has no model iff some finite subset $\Gamma_0 \cup \{\neg \sigma\}$ (with $\Gamma_0 \subseteq \Gamma$ finite) has no model, which holds iff $\Gamma_0 \models \sigma$. (Equivalently, apply Gödel's Completeness Theorem directly: $\Gamma \models \sigma \iff \Gamma \vdash \sigma \iff \Gamma_0 \vdash \sigma$ for some finite $\Gamma_0 \subseteq \Gamma \iff \Gamma_0 \models \sigma$!) $\blacksquare$

> [!note] Why Is It Called "Compactness"?
> In general topology, a space is *compact* if every family of closed sets with the finite intersection property has nonempty intersection. Consider the space $X_{\mathcal{L}}$ of all complete $\mathcal{L}$-theories (i.e., sets of the form $\mathrm{Th}(\mathcal{M})$), equipped with the topology generated by basic clopen sets $[\sigma] := \{T \in X_{\mathcal{L}} \mid \sigma \in T\}$ for $\sigma \in \mathrm{Sent}_{\mathcal{L}}$. Saying that every finite subset $\Gamma_0 \subseteq \Gamma$ has a model means that the family of closed sets $\{[\gamma] \mid \gamma \in \Gamma\}$ has the finite intersection property; saying that $\Gamma$ has a model means $\bigcap_{\gamma \in \Gamma} [\gamma] \neq \emptyset$. Thus the First-Order Compactness Theorem is *literally* the topological compactness of the Stone space $X_{\mathcal{L}}$!

## The Löwenheim–Skolem Theorems

Because first-order logic includes the equality symbol $=$, it can easily express any *specific* finite bound on the size of a structure. For each positive integer $n \in \mathbb{N}^+$, define the **counting sentences** in the pure language of equality:
$$
\theta_{\ge 1} :\equiv \exists x_1 \, (x_1 = x_1), \qquad \theta_{\ge n} :\equiv \exists x_1 \exists x_2 \dots \exists x_n \, \bigwedge_{1 \le i < j \le n} (x_i \neq x_j) \quad (n \ge 2),
$$
and
$$
\theta_{= n} :\equiv \theta_{\ge n} \land \neg \theta_{\ge n+1}.
$$
Clearly, $\mathcal{M} \models \theta_{\ge n} \iff |M| \ge n$, and $\mathcal{M} \models \theta_{= n} \iff |M| = n$. Thus first-order logic has total control over any fixed finite size $n$.

What about **infinite** cardinalities? Can a first-order theory force all of its models to be uncountable (say, of size $|\mathbb{R}| = \mathfrak{c}$), or force all of its infinite models to be countable (say, of size $|\mathbb{N}| = \aleph_0$)? The astonishing answer—proved by Leopold Löwenheim (1915), Thoralf Skolem (1920), and Alfred Tarski (1936)—is **no in both directions**! First-order logic is completely blind to distinctions between infinite cardinalities.

> [!theorem] Theorem: Downward Löwenheim–Skolem Theorem (Existence Form)
> Let $\mathcal{L}$ be a countable first-order signature and let $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$.
> 1. If $\Gamma$ has a model (even an enormous uncountable one!), then $\Gamma$ has a **countable** model (i.e., $|M| \le \aleph_0$).
> 2. If $\Gamma$ has an **infinite** model, then $\Gamma$ has a **countably infinite** model (i.e., $|M| = \aleph_0$).

**Proof:**
1. Suppose $\Gamma$ has a model. By the Soundness Theorem, $\Gamma$ is consistent in $\mathcal{H}_1(\mathcal{L})$. Since $\mathcal{L}$ is countable, our proof of the **Model Existence Theorem** (Section 2.4) constructs a model $\mathcal{M} \models \Gamma$ whose domain $M = M_\Delta = T_0 / {\sim}$ is a quotient of the countable set $T_0$ of closed $\mathcal{L}^+$-terms, so $|M| \le \aleph_0$.

2. Suppose $\Gamma$ has an infinite model $\mathcal{N}$. Form the expanded set of $\mathcal{L}$-sentences
   $$
   \Gamma_\infty := \Gamma \cup \{\theta_{\ge n} \mid n \in \mathbb{N}^+\}.
   $$
   Because $N$ is infinite, $\mathcal{N} \models \theta_{\ge n}$ for every $n \in \mathbb{N}^+$, so $\mathcal{N} \models \Gamma_\infty$. By part 1 applied to $\Gamma_\infty$, there exists a countable model $\mathcal{M} \models \Gamma_\infty$. Since $\mathcal{M} \models \theta_{\ge n}$ for all $n \in \mathbb{N}^+$, the domain $M$ cannot be finite; hence $|M| = \aleph_0$, and clearly $\mathcal{M} \models \Gamma$. $\blacksquare$

> [!note] Elementary Submodels and Skolem's Paradox
> There is an even sharper version of Downward Löwenheim–Skolem (proved by closing a subset under Skolem choice functions via the Axiom of Choice): given any infinite $\mathcal{L}$-structure $\mathcal{N}$ and any subset $A \subseteq N$, there exists an **elementary substructure** $\mathcal{M} \preceq \mathcal{N}$ containing $A$ (meaning $\mathcal{M} \subseteq \mathcal{N}$ and $\mathcal{M} \models \varphi[s] \iff \mathcal{N} \models \varphi[s]$ for *every* formula $\varphi$ and every $s: \mathrm{Var} \to M$) with $|M| \le \max(|A|, |\mathcal{L}|, \aleph_0)$.
>
> Even our existence form already triggers a celebrated brain-teaser known as **Skolem's Paradox**: in Chapter 3, we will formulate $\mathsf{ZFC}$ set theory in the countable language $\mathcal{L}_{\in} = \{\in\}$. By the Downward Löwenheim–Skolem Theorem, *if $\mathsf{ZFC}$ has any model at all, then $\mathsf{ZFC}$ has a **countable** model $\mathcal{M}$*! How can a countable model $\mathcal{M}$ satisfy Cantor's Theorem (proved inside $\mathsf{ZFC}$!), which asserts that uncountable sets like $\mathbb{R}$ exist? We will resolve this apparent paradox cleanly in Chapters 3 and 5: the set playing the role of $\mathbb{R}$ inside $\mathcal{M}$ only has countably many elements *from our outside perspective*, yet no bijection between $\mathbb{N}^{\mathcal{M}}$ and $\mathbb{R}^{\mathcal{M}}$ exists *as an element of $\mathcal{M}$*!

Now let us push in the exact opposite direction—upward to arbitrarily colossal infinite cardinalities—using Compactness!

> [!theorem] Theorem: Upward Löwenheim–Skolem Theorem
> Let $\mathcal{L}$ be a first-order signature and let $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}}$ be a set of sentences that has an **infinite** model. Then for every infinite cardinal $\kappa \ge \max(\aleph_0, |\mathcal{L}|)$, there exists a model $\mathcal{M} \models \Gamma$ of cardinality $|M| = \kappa$. (In particular, $\Gamma$ has models of arbitrarily large infinite cardinality.)

**Proof:** Fix any infinite cardinal $\kappa \ge \max(\aleph_0, |\mathcal{L}|)$, and let $I$ be a set of cardinality $|I| = \kappa$. Expand $\mathcal{L}$ to a larger signature $\mathcal{L}'$ by adjoining a collection $\{c_\alpha \mid \alpha \in I\}$ of pairwise distinct fresh constant symbols not occurring in $\mathcal{L}$. Notice that $|\mathcal{L}'| = \max(|\mathcal{L}|, \kappa) = \kappa$.

Define the set of $\mathcal{L}'$-sentences
$$
\Gamma' := \Gamma \cup \bigl\{c_\alpha \neq c_\beta \mid \alpha, \beta \in I, \; \alpha \neq \beta\bigr\}.
$$
We first verify that every finite subset $\Gamma'_0 \subseteq \Gamma'$ has a model! Let $\Gamma'_0 \subseteq \Gamma'$ be finite. Only finitely many of the new constants—say $c_{\alpha_1}, \dots, c_{\alpha_m}$—appear in $\Gamma'_0$. Let $\mathcal{N}$ be the given infinite model of $\Gamma$. Because $N$ is infinite, we can choose $m$ pairwise distinct elements $a_1, \dots, a_m \in N$. Expand $\mathcal{N}$ to an $\mathcal{L}'$-structure $\mathcal{N}'$ by setting $c_{\alpha_j}^{\mathcal{N}'} := a_j$ for $1 \le j \le m$, and interpreting every remaining $c_\alpha$ arbitrarily as any fixed element of $N$. Clearly $\mathcal{N}' \models \Gamma$ (since its $\mathcal{L}$-reduct is $\mathcal{N}$), and for every inequality $(c_{\alpha_j} \neq c_{\alpha_k}) \in \Gamma'_0$ we have $a_j \neq a_k$, so $\mathcal{N}' \models \Gamma'_0$!

By the **Compactness Theorem** (applied to $\mathcal{L}'$ via the uncountable Model Existence Theorem noted in Section 2.4), $\Gamma'$ is consistent and admits a model $\mathcal{M}' \models \Gamma'$ whose cardinality satisfies $|M'| \le \max(\aleph_0, |\mathcal{L}'|) = \kappa$. On the other hand, because $\mathcal{M}' \models c_\alpha \neq c_\beta$ for all distinct $\alpha, \beta \in I$, the map
$$
\alpha \longmapsto c_\alpha^{\mathcal{M}'}
$$
is an **injection** from $I$ into $M'$, which forces $|M'| \ge |I| = \kappa$! Combining $\kappa \le |M'| \le \kappa$ (via the Cantor–Schröder–Bernstein Theorem, proved in Chapter 5) yields $|M'| = \kappa$. Taking the $\mathcal{L}$-reduct $\mathcal{M} := \mathcal{M}' \upharpoonright \mathcal{L}$ preserves the domain $M = M'$, giving a model $\mathcal{M} \models \Gamma$ of cardinality exactly $\kappa$. $\blacksquare$

Pause and let the immediate corollary of Upward and Downward Löwenheim–Skolem sink in: **NO infinite mathematical structure—not $(\mathbb{N}, 0, S, +, \cdot, <)$, not $(\mathbb{R}, 0, 1, +, -, \cdot, <)$, not any infinite group or field—can EVER be characterized up to isomorphism by any set of first-order sentences!** Even if you write down *all* true first-order sentences $\mathrm{Th}(\mathcal{M})$ of an infinite structure $\mathcal{M}$, that theory still has models of every infinite cardinality $\kappa \ge \max(\aleph_0, |\mathcal{L}|)$, which cannot possibly be isomorphic to $\mathcal{M}$!

> [!figure] Figure Placeholder: Figure 2.5 - Finite Control vs. Infinite Cardinality Blindness (Löwenheim–Skolem Spectrum)
> *Cardinality spectrum separating exact first-order finite size expressibility from the infinite realm, where Downward and Upward Löwenheim–Skolem produce models at every $\kappa \ge \max(\aleph_0, |\mathcal{L}|)$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch02 - First-Order Logic/fig_2_5_lowenheim_skolem_spectrum/fig_2_5_lowenheim_skolem_spectrum.webp`

## Expressive Limits of First-Order Logic

Compactness does far more than build large models: it acts like an X-ray machine exposing the exact boundaries of what first-order logic can and cannot define. Let us first make the concept of *axiomatizability* precise.

> [!abstract] Definition: Axiomatizable and Finitely Axiomatizable Classes
> Let $\mathcal{L}$ be a first-order signature and let $\mathcal{K}$ be a class of $\mathcal{L}$-structures.
> 1. For any $\Sigma \subseteq \mathrm{Sent}_{\mathcal{L}}$, denote the class of all models of $\Sigma$ by
>    $$
>    \mathrm{Mod}(\Sigma) := \{\mathcal{M} \mid \mathcal{M} \text{ is an } \mathcal{L}\text{-structure and } \mathcal{M} \models \Sigma\}.
>    $$
> 2. $\mathcal{K}$ is **first-order axiomatizable** (or an **elementary class**) if there exists a set of sentences $\Sigma \subseteq \mathrm{Sent}_{\mathcal{L}}$ such that $\mathcal{K} = \mathrm{Mod}(\Sigma)$.
> 3. $\mathcal{K}$ is **finitely axiomatizable** if there exists a **finite** set $\Sigma \subseteq \mathrm{Sent}_{\mathcal{L}}$ such that $\mathcal{K} = \mathrm{Mod}(\Sigma)$ (equivalently, taking the conjunction of $\Sigma$, there is a single sentence $\sigma \in \mathrm{Sent}_{\mathcal{L}}$ with $\mathcal{K} = \mathrm{Mod}(\{\sigma\})$).

Familiar algebraic classes—groups, abelian groups, rings, fields, strict linear orders, graphs—are all *finitely* axiomatizable. What fails to be axiomatizable? Our very first victim is the simplest property imaginable: **finiteness itself**!

> [!theorem] Theorem: Unaxiomatizability of Finiteness
> Let $\Sigma \subseteq \mathrm{Sent}_{\mathcal{L}}$. If $\Sigma$ has finite models of arbitrarily large cardinality (that is, for every $n \in \mathbb{N}^+$ there exists a model $\mathcal{M}_n \models \Sigma$ with $n \le |M_n| < \infty$), then $\Sigma$ has an **infinite** model.
>
> In particular, the class of all **finite** $\mathcal{L}$-structures is **not** first-order axiomatizable.

**Proof:** Consider the set of sentences
$$
\Sigma^* := \Sigma \cup \{\theta_{\ge n} \mid n \in \mathbb{N}^+\}.
$$
Let $\Sigma^*_0 \subseteq \Sigma^*$ be any finite subset. Only finitely many counting sentences $\theta_{\ge n_1}, \dots, \theta_{\ge n_k}$ belong to $\Sigma^*_0$; set $N := \max(\{1, n_1, \dots, n_k\})$. By hypothesis, $\Sigma$ possesses a model $\mathcal{M}_N \models \Sigma$ with $|M_N| \ge N$. Since $|M_N| \ge n_j$ for every $j = 1, \dots, k$, we have $\mathcal{M}_N \models \Sigma^*_0$.

Because every finite subset of $\Sigma^*$ has a model, the **Compactness Theorem** guarantees a model $\mathcal{M}^* \models \Sigma^*$. Then $\mathcal{M}^* \models \Sigma$, and since $\mathcal{M}^* \models \theta_{\ge n}$ for every $n \in \mathbb{N}^+$, the domain $M^*$ must be infinite!

Finally, if some $\Sigma \subseteq \mathrm{Sent}_{\mathcal{L}}$ axiomatized precisely the class of all finite $\mathcal{L}$-structures, then $\Sigma$ would have finite models of every cardinality $n \in \mathbb{N}^+$ (for any nonempty finite set $M$ of size $n$, interpret constants, functions, and relations arbitrarily), forcing $\Sigma$ to have an infinite model—a contradiction! $\blacksquare$

Contrast this with the class of all **infinite** $\mathcal{L}$-structures: that class *is* first-order axiomatizable (by $\{\theta_{\ge n} \mid n \in \mathbb{N}^+\}$!), though not *finitely* axiomatizable (Problem 2.5.4)!

Next, let us apply Compactness to real analysis! Recall that an ordered field $(F, 0, 1, +, -, \cdot, <)$ is **Archimedean** if for every $a \in F$ there exists $n \in \mathbb{N}^+$ such that $a < \underbrace{1 + 1 + \dots + 1}_{n \text{ times}}$. Can first-order logic distinguish Archimedean ordered fields from non-Archimedean ones?

> [!theorem] Theorem: Unaxiomatizability of Archimedean Ordered Fields (Existence of Non-Standard Reals)
> In the language of ordered fields $\mathcal{L}_{\mathrm{of}} = \{0, 1, +, -, \cdot, <\}$, there exists a **non-Archimedean** ordered field $\mathbb{R}^*$ such that $\mathbb{R}^* \equiv (\mathbb{R}, 0, 1, +, -, \cdot, <)$ (so $\mathbb{R}^*$ satisfies every first-order sentence true in $\mathbb{R}$ and yet contains both infinite elements and nonzero infinitesimals).
>
> Consequently, the class of **Archimedean ordered fields** is **not** first-order axiomatizable.

**Proof:** For each $n \in \mathbb{N}^+$, define the closed $\mathcal{L}_{\mathrm{of}}$-term $\widehat{n}$ recursively by $\widehat{1} := 1$ and $\widehat{n+1} := \widehat{n} + 1$ (so $\widehat{n}^{\mathbb{R}} = n$). Let $\Sigma := \mathrm{Th}(\mathbb{R}, 0, 1, +, -, \cdot, <) \subseteq \mathrm{Sent}_{\mathcal{L}_{\mathrm{of}}}$ be the complete first-order theory of the real numbers.

Expand $\mathcal{L}_{\mathrm{of}}$ by a single fresh constant symbol $c$, and consider the set of sentences
$$
\Sigma^+ := \Sigma \cup \{\widehat{n} < c \mid n \in \mathbb{N}^+\}.
$$
Let $\Sigma^+_0 \subseteq \Sigma^+$ be any finite subset. Only finitely many inequalities $\widehat{n_1} < c, \dots, \widehat{n_k} < c$ appear in $\Sigma^+_0$; let $N := \max(\{0, n_1, \dots, n_k\})$. Interpreting $c$ as the real number $N + 1$ turns $(\mathbb{R}, 0, 1, +, -, \cdot, <)$ into an $(\mathcal{L}_{\mathrm{of}} \cup \{c\})$-structure satisfying $\Sigma$ as well as $n_j < N + 1$ for all $j = 1, \dots, k$, hence satisfying $\Sigma^+_0$!

By the **Compactness Theorem**, $\Sigma^+$ has a model $\mathcal{R}^*$. Let $\mathbb{R}^* := \mathcal{R}^* \upharpoonright \mathcal{L}_{\mathrm{of}}$ be its $\mathcal{L}_{\mathrm{of}}$-reduct. Because $\mathbb{R}^* \models \mathrm{Th}(\mathbb{R})$, we have $\mathbb{R}^* \equiv \mathbb{R}$ (in particular, $\mathbb{R}^*$ is an ordered field—indeed a real-closed ordered field!). Yet the element $\omega^* := c^{\mathcal{R}^*} \in \mathbb{R}^*$ satisfies
$$
\widehat{n}^{\mathbb{R}^*} < \omega^* \qquad \text{for every } n \in \mathbb{N}^+,
$$
making $\omega^*$ an **infinite** element of $\mathbb{R}^*$—and its multiplicative inverse $\varepsilon := (\omega^*)^{-1}$ satisfies $0 < \varepsilon < (\widehat{n}^{\mathbb{R}^*})^{-1}$ for every $n \in \mathbb{N}^+$, a genuine nonzero **infinitesimal**! Thus $\mathbb{R}^*$ is **non-Archimedean**!

Finally, if any set of sentences $\Gamma \subseteq \mathrm{Sent}_{\mathcal{L}_{\mathrm{of}}}$ axiomatized the class of Archimedean ordered fields, then since $\mathbb{R}$ is Archimedean we would have $\mathbb{R} \models \Gamma$, hence $\Gamma \subseteq \mathrm{Th}(\mathbb{R})$, forcing $\mathbb{R}^* \models \Gamma$—contradicting that $\mathbb{R}^*$ is non-Archimedean! $\blacksquare$

*(This breathtaking five-line construction is the seed of Abraham Robinson's **Non-Standard Analysis**, which places Leibniz's and Euler's calculus with infinitesimals on a completely rigorous footing!)*

### Preview: Non-Standard Models of Arithmetic

Run the exact same Compactness argument on the **standard model of arithmetic** $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ in our contract's language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$! Recall the formal **numerals** $\overline{0} := 0$ and $\overline{n+1} := S(\overline{n})$ for $n \in \mathbb{N}$ (so $\overline{n}^{\mathfrak{N}} = n$). Let $\mathrm{Th}(\mathfrak{N})$ be **True Arithmetic**—the set of *all* $\mathcal{L}_A$-sentences true in $\mathfrak{N}$. Adjoin a single fresh constant symbol $c$ and form
$$
\Gamma^* := \mathrm{Th}(\mathfrak{N}) \cup \{\overline{n} < c \mid n \in \mathbb{N}\}.
$$
Every finite subset of $\Gamma^*$ is satisfied in $\mathfrak{N}$ by interpreting $c$ as $N + 1$ (where $N$ is the largest index appearing in that finite subset). By the **Compactness Theorem** together with the **Downward Löwenheim–Skolem Theorem**, $\Gamma^*$ has a **countable** model $\mathfrak{M}^+$, whose $\mathcal{L}_A$-reduct $\mathfrak{M} := \mathfrak{M}^+ \upharpoonright \mathcal{L}_A$ satisfies:
1. $\mathfrak{M} \models \mathrm{Th}(\mathfrak{N})$, so $\mathfrak{M} \equiv \mathfrak{N}$ (every first-order theorem of arithmetic—including every instance of mathematical induction!—holds in $\mathfrak{M}$);
2. $|M| = \aleph_0$ (the exact same cardinality as $\mathbb{N}$!);
3. Yet $\mathfrak{M}$ contains a "non-standard integer" $\infty^* := c^{\mathfrak{M}^+}$ satisfying $\overline{0}^{\mathfrak{M}} < \overline{1}^{\mathfrak{M}} < \overline{2}^{\mathfrak{M}} < \dots < \infty^*$, so $\mathfrak{M} \not\cong \mathfrak{N}$!

Why did mathematical induction not block $\infty^*$? Because inside $\mathfrak{M}$, the set of *standard* numbers $\{\overline{n}^{\mathfrak{M}} \mid n \in \mathbb{N}\}$ is **not** definable by any first-order formula of $\mathcal{L}_A$—otherwise the Induction Axiom for that formula would hold in $\mathfrak{M}$ and rule out $\infty^*$! In **Chapter 12**, when we study Peano Arithmetic $\mathsf{PA}$ in depth, we will map out the eerie, beautiful geometry of these countable non-standard models of arithmetic—discovering that beyond the initial standard copy of $\mathbb{N}$ sits a dense linear order without endpoints of disjoint copies of $\mathbb{Z}$!

> [!example] Example: Graph Connectedness Is Not First-Order Axiomatizable
> Work in the signature of simple undirected graphs $\mathcal{L}_{\mathrm{graph}} = \{E\}$, where $E$ is a binary relation symbol (adjacency), axiomatized by
> $$
> \Sigma_{\mathrm{graph}} := \bigl\{\forall x \, \neg E(x, x), \;\; \forall x \forall y \, (E(x, y) \to E(y, x))\bigr\}.
> $$
> A graph $G = (V, E^G)$ is **connected** if for every pair of vertices $u, v \in V$, there exists a finite walk $u = w_0, w_1, \dots, w_n = v$ ($n \ge 0$) with $(w_i, w_{i+1}) \in E^G$ for all $0 \le i < n$. Prove using the Compactness Theorem that the class of connected graphs is **not** first-order axiomatizable in $\mathcal{L}_{\mathrm{graph}}$.

**Solution:** For each $n \in \mathbb{N}$, define the $\mathcal{L}_{\mathrm{graph}}$-formula $\delta_n(x, y)$ asserting "there is a walk of length $n$ from $x$ to $y$":
$$
\delta_0(x, y) :\equiv (x = y),
$$
and for $n \ge 1$,
$$
\delta_n(x, y) :\equiv \exists z_0 \exists z_1 \dots \exists z_n \, \Bigl(z_0 = x \land z_n = y \land \bigwedge_{i=0}^{n-1} E(z_i, z_{i+1})\Bigr).
$$
Notice that in any graph $G$, vertices $u, v \in V$ belong to the same connected component if and only if $G \models \delta_n[u, v]$ for *some* $n \in \mathbb{N}$.

Suppose for contradiction that there exists a set of sentences $\Sigma \subseteq \mathrm{Sent}_{\mathcal{L}_{\mathrm{graph}}}$ such that $\mathrm{Mod}(\Sigma)$ is precisely the class of all connected graphs. Expand $\mathcal{L}_{\mathrm{graph}}$ by two fresh constant symbols $c, d$, and define the set of $(\mathcal{L}_{\mathrm{graph}} \cup \{c, d\})$-sentences
$$
\Sigma^+ := \Sigma \cup \bigl\{\neg \delta_n(c, d) \mid n \in \mathbb{N}\bigr\}.
$$
We verify that every finite subset $\Sigma^+_0 \subseteq \Sigma^+$ has a model. Given finite $\Sigma^+_0 \subseteq \Sigma^+$, let $N \in \mathbb{N}$ be the maximum index $n$ such that $\neg \delta_n(c, d) \in \Sigma^+_0$ (or $N = 0$ if none appear). Consider the finite path graph $P_{N+2}$ with vertex set $V = \{0, 1, \dots, N+1\}$ and edges between consecutive integers $\{k, k+1\}$ ($0 \le k \le N$).
- $P_{N+2}$ is clearly a **connected** graph, so $P_{N+2} \models \Sigma$.
- Interpreting $c^{P_{N+2}} := 0$ and $d^{P_{N+2}} := N+1$, the shortest walk from $0$ to $N+1$ has length $N+1 > N$, so there is *no* walk of length $n \le N$ between $0$ and $N+1$. Hence $P_{N+2} \models \neg \delta_n(c, d)$ for all $n \le N$, showing that this expansion of $P_{N+2}$ satisfies $\Sigma^+_0$!

By the **Compactness Theorem**, $\Sigma^+$ has a model $G^+$. Let $G := G^+ \upharpoonright \mathcal{L}_{\mathrm{graph}}$ be its $\mathcal{L}_{\mathrm{graph}}$-reduct, and let $u := c^{G^+}$ and $v := d^{G^+}$. Because $G \models \Sigma$, $G$ must be a connected graph. Yet $G^+ \models \neg \delta_n(c, d)$ for *every* $n \in \mathbb{N}$, which means there is **no** finite walk of any length $n \in \mathbb{N}$ connecting $u$ and $v$ in $G$! Therefore $G$ is disconnected—contradicting $G \in \mathrm{Mod}(\Sigma)$!

Thus connectedness of graphs cannot be axiomatized by *any* set (even an infinite set!) of first-order sentences. $\blacksquare$

> [!example] Example: Fields of Characteristic $0$ — Axiomatizable, Yet Not Finitely Axiomatizable
> Work in the language of rings $\mathcal{L}_{\mathrm{ring}} = \{0, 1, +, -, \cdot\}$, and let $\Sigma_{\mathrm{field}} \subseteq \mathrm{Sent}_{\mathcal{L}_{\mathrm{ring}}}$ be the standard finite set of field axioms (associativity, commutativity, identities $0, 1$, additive inverses, distributivity, $0 \neq 1$, and $\forall x \, (x \neq 0 \to \exists y \, (x \cdot y = 1))$).
> 1. Show that the class $\mathcal{K}_0$ of all **fields of characteristic $0$** is first-order axiomatizable.
> 2. Prove using the Compactness Theorem that $\mathcal{K}_0$ is **not finitely axiomatizable**.

**Solution:**
1. For each positive integer $n \in \mathbb{N}^+$, define the closed term $\widehat{n}$ recursively by $\widehat{1} := 1$ and $\widehat{n+1} := \widehat{n} + 1$. Recall that a field $F$ has characteristic $0$ iff $\widehat{n}^F \neq 0^F$ for all $n \in \mathbb{N}^+$ (equivalently, since every field has prime or zero characteristic, iff $\widehat{p}^F \neq 0^F$ for every prime $p$). Define the infinite set of sentences
   $$
   \Sigma_0 := \Sigma_{\mathrm{field}} \cup \{\chi_p \mid p \text{ is prime}\}, \qquad \text{where } \chi_p :\equiv (\widehat{p} \neq 0).
   $$
   Then $F \models \Sigma_0$ iff $F$ is a field whose characteristic is not equal to any prime $p$, iff $\mathrm{char}(F) = 0$. Hence $\mathcal{K}_0 = \mathrm{Mod}(\Sigma_0)$ is first-order axiomatizable!

2. Suppose for contradiction that $\mathcal{K}_0$ is **finitely** axiomatizable, so there exists a single sentence $\tau \in \mathrm{Sent}_{\mathcal{L}_{\mathrm{ring}}}$ (the conjunction of a finite axiomatization) such that $\mathrm{Mod}(\{\tau\}) = \mathcal{K}_0 = \mathrm{Mod}(\Sigma_0)$.

   In particular, every model of $\Sigma_0$ is a model of $\tau$, meaning $\Sigma_0 \models \tau$. By the **Semantic Finiteness Corollary** of the Compactness Theorem, there exists a *finite* subset $\Sigma'_0 \subseteq \Sigma_0$ such that $\Sigma'_0 \models \tau$. Because $\Sigma'_0$ is finite, it contains only finitely many sentences $\chi_{p_1}, \dots, \chi_{p_k}$; enlarging $\Sigma'_0$ if necessary, we have
   $$
   \Sigma_{\mathrm{field}} \cup \{\chi_{p_1}, \dots, \chi_{p_k}\} \models \tau.
   $$
   Now pick **any prime number $q$ strictly larger than $\max(\{2, p_1, \dots, p_k\})$** (which exists by Euclid's theorem on the infinitude of primes!), and consider the finite field $\mathbb{F}_q = \mathbb{Z} / q\mathbb{Z}$.
   - $\mathbb{F}_q$ is a field, so $\mathbb{F}_q \models \Sigma_{\mathrm{field}}$.
   - For each $i \in \{1, \dots, k\}$, since $1 < p_i < q$ and $q$ is prime, $q \nmid p_i$, so $\widehat{p_i}^{\mathbb{F}_q} \neq 0^{\mathbb{F}_q}$, i.e., $\mathbb{F}_q \models \chi_{p_i}$.

   Therefore $\mathbb{F}_q \models \Sigma_{\mathrm{field}} \cup \{\chi_{p_1}, \dots, \chi_{p_k}\}$, which forces $\mathbb{F}_q \models \tau$! Since $\mathrm{Mod}(\{\tau\}) = \mathcal{K}_0$, this implies $\mathbb{F}_q$ has characteristic $0$—contradicting $\mathrm{char}(\mathbb{F}_q) = q \neq 0$! Hence fields of characteristic $0$ require an infinite list of first-order axioms. $\blacksquare$

## 2.5 Exercises

### Problem 2.5.1: The Lefschetz Transfer Principle for Fields of Characteristic $0$

> [!abstract] Problem Statement
> Work in $\mathcal{L}_{\mathrm{ring}} = \{0, 1, +, -, \cdot\}$.
> 1. Prove using the Compactness Theorem that if $\sigma \in \mathrm{Sent}_{\mathcal{L}_{\mathrm{ring}}}$ is true in **every** field of characteristic $0$, then there exists an integer $N \in \mathbb{N}$ such that $\sigma$ is true in **every** field of prime characteristic $p > N$.
> 2. Deduce that if a sentence $\sigma \in \mathrm{Sent}_{\mathcal{L}_{\mathrm{ring}}}$ holds in at least one field of characteristic $p$ for infinitely many primes $p$, then $\sigma$ holds in some field of characteristic $0$.

### Problem 2.5.2: Well-Orderings Are Not First-Order Axiomatizable

> [!abstract] Problem Statement
> A strict linear order $(A, <)$ is a **well-ordering** if every nonempty subset $S \subseteq A$ has a $<$-least element (equivalently, there is no infinite strictly descending sequence $a_0 > a_1 > a_2 > \dots$ in $A$). Prove using the Compactness Theorem that the class of all well-ordered sets is **not** first-order axiomatizable in $\mathcal{L}_{<} = \{<\}$.

### Problem 2.5.3: Torsion Groups vs. Torsion-Free Groups

> [!abstract] Problem Statement
> Work in the language of groups $\mathcal{L}_{\mathrm{grp}} = \{e, \cdot, {}^{-1}\}$. Recall that a group $G$ is a **torsion group** if every element $g \in G$ has finite order ($g^n = e$ for some $n \in \mathbb{N}^+$), and **torsion-free** if no element other than $e$ has finite order.
> 1. Prove using the Compactness Theorem that the class of **torsion groups** is **not** first-order axiomatizable. (Consider the cyclic groups $\mathbb{Z} / n\mathbb{Z}$ or the direct sum $\bigoplus_{n \ge 1} \mathbb{Z} / n\mathbb{Z}$.)
> 2. Show that the class of **torsion-free groups** *is* first-order axiomatizable, and determine (with proof!) whether it is **finitely** axiomatizable.

### Problem 2.5.4: Complementary Axiomatizable Classes Are Finitely Axiomatizable

> [!abstract] Problem Statement
> Let $\mathcal{L}$ be a first-order signature and let $\mathcal{K}$ be a class of $\mathcal{L}$-structures. Denote its complement by $\overline{\mathcal{K}} := \{\mathcal{M} \mid \mathcal{M} \text{ is an } \mathcal{L}\text{-structure and } \mathcal{M} \notin \mathcal{K}\}$.
> 1. Prove using the Compactness Theorem that if **both** $\mathcal{K}$ and $\overline{\mathcal{K}}$ are first-order axiomatizable, then $\mathcal{K}$ (and $\overline{\mathcal{K}}$) is **finitely** axiomatizable.
> 2. Deduce immediately from part 1 and the Unaxiomatizability of Finiteness that the class of all **infinite** $\mathcal{L}$-structures is first-order axiomatizable, yet **not** finitely axiomatizable.

### Problem 2.5.5: The Łoś–Vaught Test for Completeness

> [!abstract] Problem Statement
> Let $\mathcal{L}$ be a countable first-order signature and let $T \subseteq \mathrm{Sent}_{\mathcal{L}}$ be a consistent theory. Given an infinite cardinal $\kappa$, we say that $T$ is **$\kappa$-categorical** if all models of $T$ of cardinality $\kappa$ are pairwise isomorphic.
>
> Prove the **Łoś–Vaught Test**: if $T$ has **no finite models** and $T$ is $\kappa$-categorical for some infinite cardinal $\kappa$, then $T$ is **complete** (i.e., for every $\sigma \in \mathrm{Sent}_{\mathcal{L}}$, either $T \vdash \sigma$ or $T \vdash \neg \sigma$).

### Problem 2.5.6: Completeness of $\mathrm{DLO}$ and $(\mathbb{Q}, <) \equiv (\mathbb{R}, <)$

> [!abstract] Problem Statement
> Let $\mathrm{DLO} \subseteq \mathrm{Sent}_{\mathcal{L}_{<}}$ be the theory of **dense linear orders without endpoints**, consisting of the axioms for a strict linear order (irreflexivity, transitivity, trichotomy) together with:
> - $\forall x \forall y \, (x < y \to \exists z \, (x < z \land z < y))$ (density),
> - $\forall x \exists y \, (x < y)$ (no greatest element),
> - $\forall x \exists y \, (y < x)$ (no least element).
> 1. Show that $\mathrm{DLO}$ has no finite models.
> 2. Prove **Cantor's Theorem on Dense Linear Orders** (via a back-and-forth enumeration argument): any two countably infinite models $(A, <_A)$ and $(B, <_B)$ of $\mathrm{DLO}$ are isomorphic! (Thus $\mathrm{DLO}$ is $\aleph_0$-categorical.)
> 3. Apply the Łoś–Vaught Test (Problem 2.5.5) to conclude that $\mathrm{DLO}$ is a complete theory, and deduce that $(\mathbb{Q}, <) \equiv (\mathbb{R}, <)$ even though $(\mathbb{Q}, <) \not\cong (\mathbb{R}, <)$.

---

# Skeleton Index

## 2.1 First-Order Languages, Terms, and Formulas

### Why Propositional Logic Is Not Enough
- Explain why propositional logic fails to validate elementary mathematical deductions involving predicates and quantifiers.
- Explain what the adjective "first-order" restricts regarding quantification, and why set theory resolves this restriction without leaving first-order logic.

### First-Order Signatures and Alphabets
- List the logical symbols common to every first-order language.
- Define a first-order signature $\mathcal{L}$, its components, its arity function, its cardinality, and what it means for $\mathcal{L}$ to be countable.
- Specify the non-logical signatures for set theory, formal arithmetic, groups, ordered fields, and graphs.

### Terms and Formulas
- Give the inductive definition of $\mathcal{L}$-terms ($\mathrm{Term}_{\mathcal{L}}$) and closed (ground) terms.
- Give the inductive definitions of atomic $\mathcal{L}$-formulas and $\mathcal{L}$-formulas ($\mathrm{Form}_{\mathcal{L}}$).
- Define the standard metalinguistic abbreviations $\lor$, $\land$, $\leftrightarrow$, $\exists$, $\neq$, and $\exists!$ in terms of the primitive logical symbols.

### Unique Readability
- State the Unique Readability Theorem for $\mathcal{L}$-terms and $\mathcal{L}$-formulas.
- Prove the Unique Readability Theorem for $\mathcal{L}$-formulas (assuming Unique Readability for terms).
- Explain why Unique Readability is required before using structural induction and structural recursion.

### Free Variables, Bound Variables, and Sentences
- Give the recursive definitions of $\mathrm{Var}(t)$ for terms and $\mathrm{FV}(\varphi)$ for formulas.
- Explain how a variable can have both free and bound occurrences in the same formula.
- Define an $\mathcal{L}$-sentence ($\mathrm{Sent}_{\mathcal{L}}$), the notation $\varphi(x_1, \dots, x_k)$, and the universal closure $\forall \varphi$.

### Substitution and Variable Capture
- Illustrate with an example how naive substitution leads to variable capture and alters truth values.
- Give the recursive definitions of term substitution $u[t/x]$ and formula substitution $\varphi[t/x]$.
- Give the recursive definition of "$t$ is substitutable (free) for $x$ in $\varphi$" and unpack its meaning in plain language.
- Identify special cases in which substitutability holds automatically.
- **Worked Example (Pointwise vs. Uniform Continuity):** Consider the signature $\mathcal{L} = \{0, +, -, \cdot, <, F\}$, where $F$ is a unary function symbol intended to represent a function $f: \mathbb{R} \to \mathbb{R}$. Express both "$f$ is continuous at every point of $\mathbb{R}$" (pointwise continuity) and "$f$ is uniformly continuous on $\mathbb{R}$" as formal $\mathcal{L}$-sentences (avoiding any undefined symbols like $|\cdot|$), verify that both are indeed sentences, and explain how the position of a single quantifier separates the two notions.
- **Worked Example (Free Variables, Substitutability, and Capture):** In the language of arithmetic $\mathcal{L}_A = \{0, S, +, \cdot, <\}$, consider the formula $\varphi :\equiv \forall y \, (x + y = z) \to \exists x \, (x < y)$. Compute $\mathrm{FV}(\varphi)$; determine whether each of $t_1 = y + z$, $t_2 = z + z$, and $t_3 = S(0)$ is substitutable for $x$ in $\varphi$ and compute $\varphi[t_i/x]$ for each; and determine whether $t_1 = y + z$ is substitutable for $y$ in $\varphi$ and compute $\varphi[t_1/y]$.
- Complete Problems 2.1.1–2.1.6 in Section 2.1 Exercises.

## 2.2 Structures and Tarski's Definition of Truth

### $\mathcal{L}$-Structures and Variable Assignments
- Define an $\mathcal{L}$-structure $\mathcal{M}$ and explain why the domain is required to be nonempty and why $=$ is not part of the signature.
- Define a variable assignment $s: \mathrm{Var} \to M$, the modified assignment $s[x \mapsto a]$, and the recursive denotation $t^{\mathcal{M}}[s]$ of an $\mathcal{L}$-term.

### Tarski's Recursive Definition of Satisfaction
- State Tarski's recursive definition of the satisfaction relation $\mathcal{M} \models \varphi[s]$ across all clauses of $\mathrm{Form}_{\mathcal{L}}$.
- Derive the semantic satisfaction conditions for the abbreviations $\exists$, $\lor$, $\land$, and $\leftrightarrow$.
- Explain the distinction between object language and metalanguage in Tarski's definition, and its connection to future undefinability results.

### Coincidence, Sentences, Entailment, and the Substitution Lemma
- State and prove the Coincidence Lemma for both terms and formulas.
- Define truth of a sentence ($\mathcal{M} \models \sigma$), universal truth of a formula, models of $\Gamma$, logical validity ($\models \varphi$), satisfiability, semantic entailment ($\Gamma \models \varphi$), logical equivalence, and the complete theory $\mathrm{Th}(\mathcal{M})$.
- State and prove the Substitution Lemma for both terms and formulas, explaining precisely where the substitutability hypothesis enters the proof.

### Structure-Preserving Maps and the Isomorphism Lemma
- Define homomorphisms, embeddings, substructures, isomorphisms ($\mathcal{M} \cong \mathcal{N}$), automorphisms, and elementary equivalence ($\mathcal{M} \equiv \mathcal{N}$).
- State and prove the Isomorphism Lemma for terms, formulas, and sentences, pinpointing where injectivity, relation-reflection, and surjectivity are each used.
- Compare the relationship between isomorphism and elementary equivalence for finite versus infinite structures.
- **Worked Example (Satisfaction in $(\mathbb{Z}, <)$ vs. $(\mathbb{Q}, <)$):** Work in $\mathcal{L}_{<} = \{<\}$, with $\sigma_{\mathrm{dense}} :\equiv \forall x \forall y \, (x < y \to \exists z \, (x < z \land z < y))$ and $\varphi_{\mathrm{succ}}(x, y) :\equiv (x < y) \land \neg \exists z \, (x < z \land z < y)$. Using Tarski's definition directly, verify that $(\mathbb{Q}, <) \models \sigma_{\mathrm{dense}}$ while $(\mathbb{Z}, <) \not\models \sigma_{\mathrm{dense}}$ and deduce $(\mathbb{Z}, <) \not\cong (\mathbb{Q}, <)$; then determine the binary relation defined by $\varphi_{\mathrm{succ}}$ in both $(\mathbb{Z}, <)$ and $(\mathbb{Q}, <)$.
- **Worked Example (Embeddings, Isomorphisms, and Elementary Equivalence):** Verify that the inclusion map $\iota: \mathbb{Z} \hookrightarrow \mathbb{Q}$ is an embedding of $(\mathbb{Z}, <)$ into $(\mathbb{Q}, <)$ that fails to preserve satisfaction of $\sigma_{\mathrm{dense}}$, identifying which hypothesis of the Isomorphism Lemma fails; then explain why $(\mathbb{Q}, <) \not\cong (\mathbb{R}, <)$ and discuss how this contrasts with elementary equivalence.
- Complete Problems 2.2.1–2.2.6 in Section 2.2 Exercises.

## 2.3 First-Order Deduction and Soundness

### The First-Order Hilbert Calculus $\mathcal{H}_1$
- State all logical axiom schemes of $\mathcal{H}_1$: propositional schemes (L1)–(L3), quantifier schemes (Q1)–(Q2) with their side conditions, and equality schemes (E1)–(E4).
- Explain why every first-order substitution instance of a propositional tautology is derivable from $\emptyset$ in $\mathcal{H}_1$.
- Explain the danger of applying Generalization unrestrictedly to open premises.
- Give the formal definition of a derivation in $\mathcal{H}_1$ from $\Gamma$ ($\Gamma \vdash \varphi$) tracking premise-dependency sets, and state the immediate properties of monotonicity, finiteness, and behavior on closed premises.
- Compare the premise-dependency formulation of Generalization against the unrestricted-Gen convention.

### The First-Order Deduction Theorem
- State and prove the First-Order Deduction Theorem, paying special attention to the Generalization case.
- Deduce Cut (transitivity of derivability), define syntactic consistency, and prove the proof-by-contradiction equivalences.
- State and prove the Quantifier Distribution Lemma inside $\mathcal{H}_1$.

### Generalization on Constants, Existential Rules, and Leibniz's Law
- State and prove the Generalization on Constants Theorem (handling even the case where the quantified variable may occur free in $\Gamma$).
- State and prove Existential Introduction and both the variable form and constant-witness form of Existential Elimination.
- State and prove the Term-Instantiated Equality Laws from (E1)–(E4), explaining how to avoid variable capture during multi-variable instantiation.
- State and prove Leibniz's Law (Substitution of Equals) for both terms and formulas.

### The Soundness Theorem for First-Order Logic
- State and prove the Soundness Theorem for $\mathcal{H}_1$ ($\Gamma \vdash \varphi \implies \Gamma \models \varphi$) and its corollaries on validities and satisfiability/consistency.
- **Worked Example (Complete Formal Derivations in $\mathcal{H}_1$):** Give complete derivations in $\mathcal{H}_1$ (explicitly tracking premise dependencies) for $\vdash (\forall x \, \varphi) \to (\exists x \, \varphi)$ and $\vdash (\forall x \forall y \, \varphi) \to (\forall y \forall x \, \varphi)$.
- **Worked Example (The Generalization Pitfall):** In $\mathcal{L} = \{P, Q\}$ ($P$ unary, $Q$ binary), inspect the defective derivation of $\vdash P(x) \to \forall x \, P(x)$ via premature Generalization on the premise $P(x)$ followed by the Deduction Theorem: identify the exact illegal step and exhibit a countermodel proving $\not\models P(x) \to \forall x \, P(x)$; then contrast this with a valid derivation of $\forall y \, Q(x, y) \vdash \forall y \, (P(x) \to Q(x, y))$.
- Complete Problems 2.3.1–2.3.6 in Section 2.3 Exercises.

## 2.4 Gödel's Completeness Theorem

### Completeness vs. Incompleteness and Reduction to Model Existence
- Contrast Gödel's Completeness Theorem (1929) for first-order logic with Gödel's Incompleteness Theorems (1931) for formal arithmetic.
- State the Model Existence Theorem and deduce Gödel's Completeness Theorem from it.
- Explain the central idea of Henkin's model construction and the witness obstacle that motivates adding Henkin constants and Henkin axioms.

### Proof of the Model Existence Theorem (Henkin's Construction)
- Describe the iterative $\omega$-chain expansion of a countable signature $\mathcal{L}$ to a Henkin language $\mathcal{L}^+$, and prove that $\Gamma$ remains consistent in $\mathcal{H}_1(\mathcal{L}^+)$.
- State and prove the consistency lemma for adjoining a single Henkin axiom, and extend this to show that the full Henkin theory $\Gamma^+$ is consistent in $\mathcal{H}_1(\mathcal{L}^+)$.
- Extend $\Gamma^+$ via Lindenbaum's Lemma to a maximally consistent set $\Delta \subseteq \mathrm{Sent}_{\mathcal{L}^+}$, and prove the four key properties of $\Delta$ (consistency, maximality, deductive closure, and the universal witness property).
- Define the equivalence relation $\sim$ on closed $\mathcal{L}^+$-terms $T_0$, verify that $\sim$ is an equivalence relation, construct the canonical quotient structure $\mathcal{M}_\Delta$ on $M_\Delta = T_0 / {\sim}$, and verify well-definedness of all function and relation interpretations.
- Prove closed term evaluation in $\mathcal{M}_\Delta$, then state and prove Henkin's Truth Lemma (justifying the exact induction measure used!).
- Define the $\mathcal{L}$-reduct $\mathcal{M}_\Delta \upharpoonright \mathcal{L}$ and complete the proof of the Model Existence Theorem, noting what changes for uncountable languages.

### Gödel's Completeness Theorem
- State and prove Gödel's Completeness Theorem for $\mathcal{L}$-sentences.
- **Worked Example (Henkin Witnesses Generating an Infinite Chain):** Let $\mathcal{L} = \{<\}$ and let $\Gamma$ consist of the axioms for a strict linear order without a greatest element (irreflexivity, transitivity, trichotomy, and $\forall x \exists y \, (x < y)$). Trace concretely how Henkin's witness constants generate an infinite strictly ascending sequence inside the canonical model $\mathcal{M}_\Delta$.
- **Worked Example (Tracing a Canonical Term-Quotient Model):** Consider $\mathcal{L} = \{0, S\}$ and $\Gamma := \{\forall x \, (S(S(x)) = x), \, S(0) \neq 0, \, \forall x \, (x = 0 \lor x = S(0))\}$. Explicitly determine the domain $M_\Delta = T_0 / {\sim}$ and interpretations $0^{\mathcal{M}_\Delta}$ and $S^{\mathcal{M}_\Delta}$ of the canonical Henkin structure built from any maximally consistent Henkin extension $\Delta \supseteq \Gamma$, and identify $\mathcal{M}_\Delta \upharpoonright \mathcal{L}$ up to isomorphism.
- Complete Problems 2.4.1–2.4.6 in Section 2.4 Exercises.

## 2.5 Compactness, Löwenheim–Skolem, and Expressive Limits

### The First-Order Compactness Theorem
- State and prove the First-Order Compactness Theorem and its Semantic Finiteness Corollary.
- Explain the topological origin of the name "Compactness."

### The Löwenheim–Skolem Theorems
- Define the first-order counting sentences $\theta_{\ge n}$ and $\theta_{= n}$.
- State and prove the Downward Löwenheim–Skolem Theorem (existence form for both countable and countably infinite models), and discuss the elementary-submodel form and Skolem's Paradox.
- State and prove the Upward Löwenheim–Skolem Theorem, and state its immediate consequence regarding characterizing infinite structures up to isomorphism.

### Expressive Limits of First-Order Logic
- Define first-order axiomatizable (elementary) and finitely axiomatizable classes of $\mathcal{L}$-structures.
- State and prove the Unaxiomatizability of Finiteness.
- State and prove the Unaxiomatizability of Archimedean Ordered Fields and the existence of a non-Archimedean ordered field elementarily equivalent to $\mathbb{R}$.
- Construct a countable non-standard model of True Arithmetic $\mathrm{Th}(\mathfrak{N})$ and explain why it is not isomorphic to $\mathfrak{N}$.
- **Worked Example (Graph Connectedness):** Work in the signature of simple undirected graphs $\mathcal{L}_{\mathrm{graph}} = \{E\}$, axiomatized by $\Sigma_{\mathrm{graph}} := \{\forall x \, \neg E(x, x), \, \forall x \forall y \, (E(x, y) \to E(y, x))\}$. A graph $G = (V, E^G)$ is connected if for every pair of vertices $u, v \in V$, there exists a finite walk $u = w_0, w_1, \dots, w_n = v$ ($n \ge 0$) with $(w_i, w_{i+1}) \in E^G$ for all $0 \le i < n$. Prove using the Compactness Theorem that the class of connected graphs is not first-order axiomatizable in $\mathcal{L}_{\mathrm{graph}}$.
- **Worked Example (Fields of Characteristic $0$):** Work in the language of rings $\mathcal{L}_{\mathrm{ring}} = \{0, 1, +, -, \cdot\}$, and let $\Sigma_{\mathrm{field}} \subseteq \mathrm{Sent}_{\mathcal{L}_{\mathrm{ring}}}$ be the standard finite set of field axioms. Show that the class $\mathcal{K}_0$ of all fields of characteristic $0$ is first-order axiomatizable, and prove using the Compactness Theorem that $\mathcal{K}_0$ is not finitely axiomatizable.
- Complete Problems 2.5.1–2.5.6 in Section 2.5 Exercises.
