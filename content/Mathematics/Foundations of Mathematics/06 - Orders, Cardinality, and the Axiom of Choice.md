# Chapter 6: Orders, Cardinality, and the Axiom of Choice

In Chapters 3 through 5, we built the universe of Zermelo–Fraenkel set theory ($\mathsf{ZF}$) from the ground up and constructed inside it the natural numbers $\mathbb{N} = \omega = \{0, 1, 2, \dots\}$, complete with recursion, arithmetic, order, well-ordering, and the Fundamental Theorem of Arithmetic. Along the way, we witnessed two extraordinary properties of $(\omega, \le)$: every nonempty subset of $\omega$ has a least element, and every natural number $n = \{0, 1, \dots, n-1\}$ measures the size of finite collections. Yet $\omega$ itself is only the doorway to a much vaster landscape. What happens when we abstract the notion of order from $(\omega, \le)$ to arbitrary sets? How do we compare the sizes of infinite sets when counting one by one is no longer available? And does $\mathsf{ZF}$ alone possess enough power to organize every infinite set into a well-order or to compare every pair of infinite sizes?

This chapter answers all three questions and completes the transition from $\mathsf{ZF}$ to $\mathsf{ZFC}$. We begin in Section 6.1 by developing the general theory of partial orders, linear orders, and well-orders, establishing the rigidity of well-ordered sets and the Principle of Transfinite Induction. In Section 6.2, we formalize set size via bijections and injections and prove the Cantor–Schröder–Bernstein Theorem completely within $\mathsf{ZF}$. Section 6.3 places finite, Dedekind-finite, and countable sets on an airtight foundation using $\omega$, clarifying precisely where Countable Choice enters. Section 6.4 presents Cantor's Theorem and the universal mechanism of diagonalization, revealing an endless hierarchy of ever-larger infinities. Finally, Section 6.5 introduces the tenth axiom of set theory—the Axiom of Choice—and proves its complete equivalence in $\mathsf{ZF}$ to Zorn's Lemma and Zermelo's Well-Ordering Theorem.

---

# 6.1 Partial Orders, Total Orders, and Well-Orders

In Chapter 5, we studied the order relation $\le$ on $\omega$, where any two natural numbers can be compared and every nonempty subset has a smallest element. Yet mathematics is filled with natural "orderings" that fail one or both of those properties: subset inclusion $\subseteq$ on $\mathcal{P}(A)$ leaves many pairs of sets incomparable, and divisibility $\mid$ on $\mathbb{N}^+$ orders $2 \mid 6$ and $3 \mid 6$ without comparing $2$ and $3$. To capture all of these structures under one roof—and then isolate the uniquely powerful subclass of well-orders—we begin with the general definition of a partially ordered set.

## Partially Ordered Sets and Strict Orders

When we compare objects in a set $P$, what are the minimal structural requirements for a binary relation to behave like "less than or equal to"? Every element should compare to itself; two distinct elements cannot each precede the other; and comparisons must chain together cleanly.

> [!abstract] Definition: Partial Order and Poset
> Let $P$ be a set. A binary relation $\le$ on $P$ (that is, a subset of $P \times P$) is called a **partial order** (or **non-strict partial order**) on $P$ if for all $x, y, z \in P$:
> 1. **Reflexivity:** $x \le x$.
> 2. **Antisymmetry:** If $x \le y$ and $y \le x$, then $x = y$.
> 3. **Transitivity:** If $x \le y$ and $y \le z$, then $x \le z$.
>
> The ordered pair $(P, \le)$ is called a **partially ordered set** (or **poset**). We write $y \ge x$ as shorthand for $x \le y$.

Notice that if we restrict a partial order $\le$ on $P$ to any subset $S \subseteq P$—forming ${\le_S} := {\le} \cap (S \times S)$—all three axioms remain universally quantified over $S$, so $(S, \le_S)$ is automatically a poset, called the **induced subposet** on $S$. When no confusion arises, we simply write $(S, \le)$ for this induced order.

Often it is more convenient to work with a strict comparison "$<$" rather than "$\le$". What axioms characterize strict partial orders, and are the two viewpoints completely interchangeable?

> [!abstract] Definition: Strict Partial Order
> A binary relation $<$ on a set $P$ is called a **strict partial order** on $P$ if for all $x, y, z \in P$:
> 1. **Irreflexivity:** $\neg(x < x)$ (written $x \not< x$).
> 2. **Transitivity:** If $x < y$ and $y < z$, then $x < z$.

You might wonder why we did not include *asymmetry* (if $x < y$, then $y \not< x$) as an axiom for strict partial orders. The reason is that irreflexivity and transitivity already force it: if $x < y$ and $y < x$, then transitivity yields $x < x$, contradicting irreflexivity. Moreover, strict and non-strict partial orders on any set $P$ are in canonical one-to-one correspondence.

> [!theorem] Proposition: Correspondence Between Partial Orders and Strict Partial Orders
> Let $P$ be a set. Let $\mathcal{O}_{\le}(P)$ denote the set of all partial orders on $P$, and let $\mathcal{O}_{<}(P)$ denote the set of all strict partial orders on $P$. Define maps $\Phi: \mathcal{O}_{\le}(P) \to \mathcal{O}_{<}(P)$ and $\Psi: \mathcal{O}_{<}(P) \to \mathcal{O}_{\le}(P)$ by
> $$
> \Phi(\le) := \{(x, y) \in P \times P \mid x \le y \land x \neq y\},
> $$
> $$
> \Psi(<) := \{(x, y) \in P \times P \mid x < y \lor x = y\}.
> $$
> Then $\Phi$ and $\Psi$ are well-defined and mutually inverse bijections.

**Proof:** First, suppose $\le$ is a partial order on $P$, and let ${<} := \Phi(\le)$. For every $x \in P$, we have $x = x$, so $(x, x) \notin {<}$; thus $<$ is irreflexive. For transitivity, suppose $x < y$ and $y < z$. Then $x \le y$ and $y \le z$, so $x \le z$ by transitivity of $\le$. Could $x = z$? If $x = z$, then $x \le y$ and $y \le x$, so antisymmetry of $\le$ forces $x = y$, contradicting $x < y$. Hence $x \neq z$, so $x < z$. Therefore $\Phi(\le) \in \mathcal{O}_{<}(P)$.

Second, suppose $<$ is a strict partial order on $P$, and let ${\le} := \Psi(<)$. For every $x \in P$, $x = x$ implies $x \le x$, giving reflexivity. For antisymmetry, suppose $x \le y$ and $y \le x$. If $x \neq y$, then we must have $x < y$ and $y < x$, whence transitivity of $<$ gives $x < x$, contradicting irreflexivity; thus $x = y$. For transitivity, suppose $x \le y$ and $y \le z$. If $x = y$, then $x \le z$ follows immediately from $y \le z$; if $y = z$, then $x \le z$ follows from $x \le y$; otherwise $x < y$ and $y < z$, so $x < z$ by transitivity of $<$, whence $x \le z$. Therefore $\Psi(<) \in \mathcal{O}_{\le}(P)$.

Finally, we check that $\Phi$ and $\Psi$ are mutual inverses. Given ${\le} \in \mathcal{O}_{\le}(P)$, for any $x, y \in P$ we have
$$
(x, y) \in \Psi(\Phi(\le)) \iff (x \le y \land x \neq y) \lor (x = y) \iff x \le y,
$$
where the right-to-left implication in the second step holds because $x = y$ implies $x \le y$ by reflexivity of $\le$. Conversely, given ${<} \in \mathcal{O}_{<}(P)$, for any $x, y \in P$ we have
$$
(x, y) \in \Phi(\Psi(<)) \iff (x < y \lor x = y) \land (x \neq y) \iff x < y,
$$
where the right-to-left implication holds because $x < y$ automatically forces $x \neq y$ by irreflexivity of $<$. Thus $\Psi \circ \Phi = \mathrm{id}_{\mathcal{O}_{\le}(P)}$ and $\Phi \circ \Psi = \mathrm{id}_{\mathcal{O}_{<}(P)}$. $\blacksquare$

Thanks to this proposition, whenever we specify a poset $(P, \le)$, we freely use the associated strict relation $x < y :\iff (x \le y \land x \neq y)$, and vice versa.

## Chains, Antichains, Extremal Elements, and Bounds

In a poset $(P, \le)$, two elements $x, y \in P$ are called **comparable** if $x \le y$ or $y \le x$, and **incomparable** otherwise. This distinction divides subsets of $P$ into two opposite extremes, and it forces us to distinguish carefully between being "larger than everything" and merely having "nothing strictly larger."

> [!abstract] Definition: Chains, Antichains, Extremal Elements, and Bounds
> Let $(P, \le)$ be a poset and let $S \subseteq P$.
> 1. $S$ is a **chain** in $(P, \le)$ if every two elements of $S$ are comparable: $\forall x, y \in S \, (x \le y \lor y \le x)$.
> 2. $S$ is an **antichain** in $(P, \le)$ if no two distinct elements of $S$ are comparable: $\forall x, y \in S \, (x \le y \implies x = y)$.
> 3. An element $g \in S$ is the **greatest** (or **maximum**) element of $S$ if $\forall x \in S \, (x \le g)$. An element $\ell \in S$ is the **least** (or **minimum**) element of $S$ if $\forall x \in S \, (\ell \le x)$.
> 4. An element $m \in S$ is a **maximal** element of $S$ if there is no $x \in S$ with $m < x$ (equivalently, $\forall x \in S \, (m \le x \implies x = m)$). An element $m \in S$ is a **minimal** element of $S$ if there is no $x \in S$ with $x < m$.
> 5. An element $u \in P$ is an **upper bound** of $S$ in $P$ if $\forall x \in S \, (x \le u)$. An element $l \in P$ is a **lower bound** of $S$ in $P$ if $\forall x \in S \, (l \le x)$.
> 6. An element $s \in P$ is the **least upper bound** (or **supremum**, denoted $\sup S$) of $S$ in $P$ if $s$ is the least element of the set of all upper bounds of $S$ in $P$. An element $t \in P$ is the **greatest lower bound** (or **infimum**, denoted $\inf S$) of $S$ in $P$ if $t$ is the greatest element of the set of all lower bounds of $S$ in $P$.

Notice why we wrote "**the** greatest element" and "**the** supremum" rather than "a": if $g_1, g_2 \in S$ are both greatest elements of $S$, then $g_1 \le g_2$ and $g_2 \le g_1$, so $g_1 = g_2$ by antisymmetry. The exact same argument guarantees uniqueness (when they exist) of least elements, suprema, and infima.

By contrast, maximal and minimal elements need not be unique—and even when a maximal element *is* unique, it still need not be a greatest element! Let us make sure we never confuse these two notions.

> [!warning] Maximal Does Not Imply Greatest (Even When Unique!)
> Every greatest element $g$ of a poset $(P, \le)$ is automatically the *unique* maximal element of $P$: for any $x \in P$, $x \le g$, so nothing lies strictly above $g$, and any $x \neq g$ satisfies $x < g$ and therefore cannot be maximal.
>
> The converse fails dramatically. Not only can a poset have multiple maximal elements (and hence no greatest element), it can even possess a **unique** maximal element that is *not* greatest. Consider $P := \omega \cup \{\star\}$ (where $\star \notin \omega$), equipped with the usual order $\le$ on $\omega$, $\star \le \star$, and no comparisons between $\star$ and any $n \in \omega$. Every $n \in \omega$ satisfies $n < n + 1$ and so is not maximal; meanwhile nothing lies strictly above $\star$, making $\star$ the *unique* maximal element of $P$. Yet $\star$ is not greatest, because $0 \not\le \star$!

Let us ground all of these definitions in two foundational posets built purely from Chapters 3 through 5.

> [!example] Example: The Divisibility Poset $(\mathbb{N}^+, \mid)$ and the Power-Set Poset $(\mathcal{P}(A), \subseteq)$
> Let $\mathbb{N}^+ = \omega \setminus \{0\}$ be ordered by the divisibility relation $a \mid b :\iff \exists k \in \mathbb{N}^+ \, (b = a \cdot k)$, and let $A$ be any set with $\mathcal{P}(A)$ ordered by subset inclusion $\subseteq$.
> 1. Verify that both $(\mathbb{N}^+, \mid)$ and $(\mathcal{P}(A), \subseteq)$ are posets.
> 2. In $(\mathbb{N}^+, \mid)$, determine all minimal, maximal, least, and greatest elements of the subsets $S_1 := \{2, 3, 4, 5, 6\}$ and $S_2 := \mathbb{N}^+ \setminus \{1\}$. Compute $\inf\{4, 6\}$ and $\sup\{4, 6\}$ in $(\mathbb{N}^+, \mid)$.
> 3. In $(\mathcal{P}(A), \subseteq)$, prove that every subset $\mathcal{F} \subseteq \mathcal{P}(A)$ possesses both a supremum and an infimum in $\mathcal{P}(A)$, and identify them explicitly (including the edge case $\mathcal{F} = \emptyset$).

**Solution:**
1. For $(\mathbb{N}^+, \mid)$, reflexivity holds because $a = a \cdot 1$ for all $a \in \mathbb{N}^+$. Transitivity holds because if $b = a k_1$ and $c = b k_2$, then $c = a(k_1 k_2)$ with $k_1 k_2 \in \mathbb{N}^+$. For antisymmetry, suppose $a \mid b$ and $b \mid a$; then $b = a k_1$ and $a = b k_2$ for $k_1, k_2 \in \mathbb{N}^+$, so $a = a(k_1 k_2)$. By multiplicative cancellation in $\mathbb{N}^+$ (Chapter 4), $k_1 k_2 = 1$, forcing $k_1 = k_2 = 1$ and hence $a = b$. (Notice that divisibility on all of $\omega$ also gives a poset with greatest element $0$, since $a \mid 0$ for all $a \in \omega$!) For $(\mathcal{P}(A), \subseteq)$, reflexivity ($X \subseteq X$) and transitivity ($X \subseteq Y \subseteq Z \implies X \subseteq Z$) are immediate from the definition of $\subseteq$, while antisymmetry ($X \subseteq Y \land Y \subseteq X \implies X = Y$) is precisely the Axiom of Extensionality.
2. In $S_1 = \{2, 3, 4, 5, 6\}$, the only non-reflexive divisibility relations are $2 \mid 4$, $2 \mid 6$, and $3 \mid 6$. Therefore:
   - The minimal elements of $S_1$ are $2, 3, 5$ (none is divisible by another element of $S_1$). Because there are multiple minimal elements, $S_1$ has no least element.
   - The maximal elements of $S_1$ are $4, 5, 6$ (none divides another element of $S_1$). Notice that $5$ is simultaneously minimal and maximal in $S_1$, being incomparable to all other members! Because there are multiple maximal elements, $S_1$ has no greatest element.
   - In $S_2 = \mathbb{N}^+ \setminus \{1\}$, an element $m \in S_2$ is minimal iff no $d \in \mathbb{N}^+$ with $1 < d < m$ divides $m$; by definition (Chapter 5), the minimal elements of $S_2$ are precisely the **prime numbers**! Meanwhile, $S_2$ has no maximal elements (since $n \mid 2n$ with $n < 2n$ for every $n \in S_2$), and neither a least nor a greatest element.
   - For $\{4, 6\}$ in $(\mathbb{N}^+, \mid)$, the lower bounds are the common divisors $\{1, 2\}$, whose $\mid$-greatest element is $\inf\{4, 6\} = 2 = \gcd(4, 6)$. The upper bounds are the common multiples $\{12, 24, 36, \dots\}$, whose $\mid$-least element is $\sup\{4, 6\} = 12 = \mathrm{lcm}(4, 6)$. (More generally, by the Fundamental Theorem of Arithmetic from Chapter 5, $\inf\{a, b\} = \gcd(a, b)$ and $\sup\{a, b\} = \mathrm{lcm}(a, b)$ for all $a, b \in \mathbb{N}^+$.)
3. Let $\mathcal{F} \subseteq \mathcal{P}(A)$. First, consider $\bigcup \mathcal{F} := \{x \in A \mid \exists X \in \mathcal{F} \, (x \in X)\}$. Clearly $\bigcup \mathcal{F} \in \mathcal{P}(A)$, and for every $X \in \mathcal{F}$ we have $X \subseteq \bigcup \mathcal{F}$, so $\bigcup \mathcal{F}$ is an upper bound of $\mathcal{F}$. If $U \in \mathcal{P}(A)$ is any upper bound of $\mathcal{F}$, then $X \subseteq U$ for all $X \in \mathcal{F}$, whence $\bigcup \mathcal{F} \subseteq U$. Thus $\sup \mathcal{F} = \bigcup \mathcal{F}$ (note that when $\mathcal{F} = \emptyset$, every $U \in \mathcal{P}(A)$ is vacuously an upper bound of $\emptyset$, and the least element of $\mathcal{P}(A)$ is indeed $\emptyset = \bigcup \emptyset$).

   For the infimum, define $L := \{x \in A \mid \forall X \in \mathcal{F} \, (x \in X)\}$ (obtained by Separation from $A$). When $\mathcal{F} \neq \emptyset$, $L = \bigcap \mathcal{F}$; when $\mathcal{F} = \emptyset$, the universal condition holds vacuously for all $x \in A$, so $L = A$. In both cases, $L \in \mathcal{P}(A)$ and $L \subseteq X$ for all $X \in \mathcal{F}$, so $L$ is a lower bound of $\mathcal{F}$. If $V \in \mathcal{P}(A)$ is any lower bound of $\mathcal{F}$, then for every $x \in V$ and every $X \in \mathcal{F}$ we have $x \in X$, so $x \in L$, giving $V \subseteq L$. Thus $\inf \mathcal{F} = L$ (equal to $\bigcap \mathcal{F}$ when $\mathcal{F} \neq \emptyset$, and equal to $A$ when $\mathcal{F} = \emptyset$). $\blacksquare$

> [!figure] Figure Placeholder: Figure 6.1 - Hasse Diagrams: Extremal Elements, Bounds, and Maximal vs. Greatest
> *Side-by-side Hasse diagrams of $S_1 = \{2, 3, 4, 5, 6\} \subseteq (\mathbb{N}^+, \mid)$ (with ambient bounds $1, 12$) and $P = \omega \cup \{\bigstar\}$, contrasting minimal, maximal, infimum, supremum, and incomparable elements.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch06 - Orders, Cardinality, and the Axiom of Choice/fig_6_1_poset_hasse_diagrams/fig_6_1_poset_hasse_diagrams.webp`

## Linear Orders and Order Isomorphisms

When a poset has *no* incomparable pairs at all, we obtain the familiar geometry of a line.

> [!abstract] Definition: Linear (Total) Order
> A poset $(P, \le)$ is called a **linear order** (or **total order**, or **chain**) if every two elements of $P$ are comparable:
> $$
> \forall x, y \in P \; (x \le y \lor y \le x).
> $$
> Equivalently, in terms of the associated strict partial order $<$, **trichotomy** holds: for all $x, y \in P$, exactly one of $x < y$, $x = y$, or $y < x$ holds.

To compare two ordered structures—and decide when they have the exact same "order type"—we introduce structure-preserving maps between posets.

> [!abstract] Definition: Order-Preserving Maps, Embeddings, and Isomorphisms
> Let $(P, \le_P)$ and $(Q, \le_Q)$ be posets, and let $f: P \to Q$ be a function.
> 1. $f$ is **order-preserving** (or **monotone**) if $\forall x, y \in P \; (x \le_P y \implies f(x) \le_Q f(y))$.
> 2. $f$ is **strictly order-preserving** if $\forall x, y \in P \; (x <_P y \implies f(x) <_Q f(y))$.
> 3. $f$ is an **order embedding** if $\forall x, y \in P \; (x \le_P y \iff f(x) \le_Q f(y))$.
> 4. $f$ is an **order isomorphism** if $f$ is a surjective order embedding. If an order isomorphism $f: P \to Q$ exists, we say $(P, \le_P)$ and $(Q, \le_Q)$ are **order-isomorphic** and write $(P, \le_P) \cong (Q, \le_Q)$.

Notice immediately that every order embedding $f: P \to Q$ is automatically injective: if $f(x) = f(y)$, then $f(x) \le_Q f(y)$ and $f(y) \le_Q f(x)$, which pulls back via the biconditional to $x \le_P y$ and $y \le_P x$, giving $x = y$ by antisymmetry. Consequently, an order isomorphism is equivalently a bijection $f: P \to Q$ such that both $f$ and $f^{-1}$ are order-preserving.

Here is a subtle trap that catches many students coming from algebra, where every bijective homomorphism is automatically an isomorphism: for *posets*, that is **false**!

> [!warning] Order-Preserving Bijections Need Not Be Order Isomorphisms
> Consider $P = \{0, 1\}$ with the discrete partial order $\le_P$ defined by equality ($0 \not\le_P 1$ and $1 \not\le_P 0$), and $Q = \{0, 1\}$ with the usual order $0 \le_Q 1$. The identity map $\mathrm{id}: P \to Q$ is a bijection and is strictly order-preserving (vacuously, since $P$ has no strict comparisons!). Yet $\mathrm{id}^{-1}: Q \to P$ is *not* order-preserving, because $0 \le_Q 1$ while $0 \not\le_P 1$. Thus $(P, \le_P) \not\cong (Q, \le_Q)$.

What changes when the domain $(P, \le_P)$ is a **linear** order? Incomparable pairs vanish, and the gap between "strictly order-preserving" and "order embedding" collapses completely!

> [!theorem] Proposition: Strictly Order-Preserving Maps on Linear Orders
> Let $(P, \le_P)$ be a linear order and $(Q, \le_Q)$ be any poset. Every strictly order-preserving function $f: P \to Q$ is an order embedding. In particular, a bijection $f: P \to Q$ between linear orders is an order isomorphism if and only if $f$ is order-preserving.

**Proof:** Let $f: P \to Q$ be strictly order-preserving. Clearly $x \le_P y$ implies $f(x) \le_Q f(y)$ (check $x = y$ and $x <_P y$ separately). Conversely, suppose $f(x) \le_Q f(y)$ for some $x, y \in P$. If $x \not\le_P y$, then by linearity of $(P, \le_P)$ we must have $y <_P x$; since $f$ is strictly order-preserving, this forces $f(y) <_Q f(x)$, which together with $f(x) \le_Q f(y)$ yields $f(x) = f(y)$ by antisymmetry, contradicting $f(y) <_Q f(x)$. Hence $x \le_P y$, proving that $f$ is an order embedding. Finally, if $f: P \to Q$ is an order-preserving bijection, then $x <_P y$ implies $f(x) \le_Q f(y)$ and $f(x) \neq f(y)$ (by injectivity), so $f$ is strictly order-preserving, hence a surjective order embedding—an order isomorphism. $\blacksquare$

## Well-Ordered Sets, Rigidity, and Transfinite Induction

We now arrive at the crown jewel of order theory—the exact generalization of the Well-Ordering Principle of $(\omega, \le)$ established in Chapter 5.

> [!abstract] Definition: Well-Ordered Set
> A poset $(W, \le)$ is called a **well-ordered set** (or **woset**) if every nonempty subset $S \subseteq W$ has a least element in $S$:
> $$
> \forall S \subseteq W \; \big(S \neq \emptyset \implies \exists m \in S \; \forall x \in S \; (m \le x)\big).
> $$

Our canonical infinite example is $(\omega, \le)$ from Chapter 5, and of course every finite linear order—such as $(n, \le)$ for $n \in \omega$—is well-ordered (as we can check effortlessly by induction on $n$). Notice that we did not even need to assume linearity in the definition of a well-ordered set: it comes for free!

> [!theorem] Proposition: Every Well-Order Is a Linear Order
> If $(W, \le)$ is a well-ordered set, then $(W, \le)$ is a linear order.

**Proof:** Let $x, y \in W$. By Pairing, $\{x, y\}$ is a nonempty subset of $W$, so it possesses a least element $m \in \{x, y\}$. If $m = x$, then $x \le y$; if $m = y$, then $y \le x$. Hence every two elements of $W$ are comparable. $\blacksquare$

To probe the internal structure of a well-ordered set $(W, \le)$, we look at its downward-closed pieces.

> [!abstract] Definition: Initial Segment
> Let $(W, \le)$ be a poset. A subset $I \subseteq W$ is an **initial segment** of $(W, \le)$ if it is downward closed:
> $$
> \forall y \in I \; \forall x \in W \; (x \le y \implies x \in I).
> $$
> For each element $a \in W$, the **strict initial segment determined by $a$** is the set
> $$
> I_a := \{x \in W \mid x < a\}.
> $$
> (When several ordered sets are in play, we write $I_a^W$ to specify the ambient set $W$.)

In a general linear order, proper initial segments can be quite wild (for instance, once $\mathbb{R}$ is constructed in Chapter 10, the interval $\{x \in \mathbb{R} \mid x \le 0\}$ is a proper initial segment that is *not* of the form $\{x \in \mathbb{R} \mid x < a\}$ for any $a \in \mathbb{R}$). In a well-ordered set, however, every proper initial segment is cleanly cut off by a unique element!

> [!theorem] Proposition: Classification of Proper Initial Segments of a Well-Order
> Let $(W, \le)$ be a well-ordered set, and let $I \subsetneq W$ be a proper initial segment of $W$. Then there exists a unique element $a \in W$ such that $I = I_a$.

**Proof:** Since $I \subsetneq W$, the complement $W \setminus I$ is nonempty, so it has a least element $a := \min(W \setminus I)$. We claim $I = I_a$. If $x \in I_a$, then $x < a$, so by minimality of $a$ we have $x \notin W \setminus I$, meaning $x \in I$. Conversely, if $x \in I$, we cannot have $a \le x$ (otherwise downward closure of $I$ would force $a \in I$, contradicting $a \in W \setminus I$); since $W$ is linearly ordered, we must have $x < a$, so $x \in I_a$. Thus $I = I_a$.

For uniqueness, suppose $I_a = I_b$ with $a, b \in W$. If $a < b$, then $a \in I_b = I_a$, giving $a < a$, which contradicts irreflexivity. Symmetrically $b < a$ is impossible. By trichotomy, $a = b$. $\blacksquare$

Now comes a deceptively simple lemma that gives well-orders an astonishing structural stiffness: you can never push a well-ordered set strictly downward into itself while preserving order!

> [!theorem] Lemma: Non-Shrinkage Lemma for Well-Orders
> Let $(W, \le)$ be a well-ordered set and let $f: W \to W$ be a strictly order-preserving function. Then
> $$
> x \le f(x) \quad \text{for all } x \in W.
> $$
> Consequently, no well-ordered set $(W, \le)$ is order-isomorphic to any of its proper initial segments $I_a$ (indeed, there is no strictly order-preserving map $g: W \to I_a$).

**Proof:** Consider the set $S := \{x \in W \mid f(x) < x\}$ (formed by Separation). Suppose for the sake of contradiction that $S \neq \emptyset$. Since $(W, \le)$ is well-ordered, $S$ has a least element $m \in S$. By definition of $S$, we have $f(m) < m$. Because $f$ is strictly order-preserving, applying $f$ to both sides yields
$$
f(f(m)) < f(m).
$$
This says precisely that $f(m) \in S$! Yet $f(m) < m$, contradicting the choice of $m$ as the least element of $S$. Therefore $S = \emptyset$. By linearity of $(W, \le)$, $\neg(f(x) < x)$ is equivalent to $x \le f(x)$, so $x \le f(x)$ for every $x \in W$.

For the consequence, suppose $g: W \to I_a$ were strictly order-preserving for some $a \in W$. Viewing $g$ as a strictly order-preserving map $W \to W$, the result just proved gives $a \le g(a)$. Yet $g(a) \in I_a$ means $g(a) < a$, a contradiction! $\blacksquare$

Think about what this lemma means! Unlike a general linear order (which can slide left and right along itself via shifts), a well-ordered set has zero "slack": you can shift elements *up* (like $n \mapsto n + 1$ on $\omega$), never *down*. An immediate, dramatic consequence is that well-orders have no nontrivial symmetries whatsoever!

> [!theorem] Theorem: Rigidity of Well-Orders
> Let $(W_1, \le_1)$ and $(W_2, \le_2)$ be well-ordered sets. There exists **at most one** order isomorphism $f: W_1 \to W_2$. In particular, the only order automorphism of a well-ordered set $(W, \le)$ is the identity map $\mathrm{id}_W$.

**Proof:** Suppose $f, g: W_1 \to W_2$ are both order isomorphisms. Then the composition $h := g^{-1} \circ f: W_1 \to W_1$ is an order isomorphism (and hence strictly order-preserving), as is its inverse $h^{-1} = f^{-1} \circ g: W_1 \to W_1$. Applying the Non-Shrinkage Lemma to $h$ gives
$$
x \le_1 h(x) \quad \text{for all } x \in W_1.
$$
Applying the Non-Shrinkage Lemma to $h^{-1}$ at the point $h(x) \in W_1$ gives
$$
h(x) \le_1 h^{-1}(h(x)) = x \quad \text{for all } x \in W_1.
$$
By antisymmetry of $\le_1$, we obtain $h(x) = x$, i.e., $g^{-1}(f(x)) = x$, and applying $g$ gives $f(x) = g(x)$ for all $x \in W_1$. Hence $f = g$. Setting $W_1 = W_2 = W$ and $g = \mathrm{id}_W$ shows that $\mathrm{id}_W$ is the sole order automorphism of $(W, \le)$. $\blacksquare$

Finally, just as the Well-Ordering Principle of $\omega$ underpins strong mathematical induction on $\mathbb{N}$ (Chapter 5), the well-ordering property of an arbitrary woset $(W, \le)$ immediately yields an induction principle over $W$—even when $W$ is far larger than $\omega$!

> [!theorem] Theorem: Principle of Transfinite Induction on Well-Orders
> Let $(W, \le)$ be a well-ordered set, and let $S \subseteq W$ be a subset satisfying the inductive condition
> $$
> \forall a \in W \; \big(I_a \subseteq S \implies a \in S\big).
> $$
> Then $S = W$.
>
> Equivalently, for any property $\varphi(x)$ (expressed by an $\mathcal{L}_{\in}$-formula, possibly with parameters), if for every $a \in W$ the assumption $\forall x \in W \, (x < a \implies \varphi(x))$ implies $\varphi(a)$, then $\forall x \in W \, \varphi(x)$.

**Proof:** Suppose for contradiction that $S \neq W$. Then $W \setminus S$ is a nonempty subset of $W$, so it possesses a least element $a \in W \setminus S$. For every $x \in I_a$, we have $x < a$, so by minimality of $a$ we have $x \notin W \setminus S$, meaning $x \in S$. Thus $I_a \subseteq S$. Applying the inductive hypothesis to $a$ forces $a \in S$, contradicting $a \in W \setminus S$. Therefore $S = W$. The formula version follows immediately by applying the subset version to $S := \{x \in W \mid \varphi(x)\}$, which is a set by Separation. $\blacksquare$

Notice a sleek feature of Transfinite Induction: you do not need to state a separate "base case"! If $W \neq \emptyset$ and $a_0 = \min W$, then $I_{a_0} = \emptyset \subseteq S$ holds vacuously, so the inductive condition $I_{a_0} \subseteq S \implies a_0 \in S$ automatically requires proving $a_0 \in S$ without any prior assumptions.

How can we build *new* well-ordered sets—even more intricate than $(\omega, \le)$—out of existing ones? One of the most natural constructions is the dictionary (lexicographic) order on a Cartesian product.

> [!example] Example: The Lexicographic Product of Well-Orders
> Let $(W_1, \le_1)$ and $(W_2, \le_2)$ be well-ordered sets. Define the **lexicographic relation** $\le_{\mathrm{lex}}$ on $W_1 \times W_2$ by
> $$
> (a_1, b_1) \le_{\mathrm{lex}} (a_2, b_2) :\iff (a_1 <_1 a_2) \lor (a_1 = a_2 \land b_1 \le_2 b_2).
> $$
> Prove that $(W_1 \times W_2, \le_{\mathrm{lex}})$ is a well-ordered set.

**Solution:** We first verify that $\le_{\mathrm{lex}}$ is a partial order on $W_1 \times W_2$.
- **Reflexivity:** For every $(a, b) \in W_1 \times W_2$, $a = a$ and $b \le_2 b$, so $(a, b) \le_{\mathrm{lex}} (a, b)$.
- **Antisymmetry:** Suppose $(a_1, b_1) \le_{\mathrm{lex}} (a_2, b_2)$ and $(a_2, b_2) \le_{\mathrm{lex}} (a_1, b_1)$. We cannot have $a_1 <_1 a_2$ (for then $a_2 \not<_1 a_1$ and $a_2 \neq a_1$, contradicting the second inequality) nor $a_2 <_1 a_1$. Thus $a_1 = a_2$, which forces $b_1 \le_2 b_2$ and $b_2 \le_2 b_1$, whence $b_1 = b_2$ by antisymmetry of $\le_2$. Therefore $(a_1, b_1) = (a_2, b_2)$.
- **Transitivity:** Suppose $(a_1, b_1) \le_{\mathrm{lex}} (a_2, b_2)$ and $(a_2, b_2) \le_{\mathrm{lex}} (a_3, b_3)$. Since $a_1 \le_1 a_2 \le_1 a_3$, we have $a_1 \le_1 a_3$. If either $a_1 <_1 a_2$ or $a_2 <_1 a_3$, then $a_1 <_1 a_3$, so $(a_1, b_1) \le_{\mathrm{lex}} (a_3, b_3)$. Otherwise $a_1 = a_2 = a_3$, in which case $b_1 \le_2 b_2 \le_2 b_3$ gives $b_1 \le_2 b_3$, so again $(a_1, b_1) \le_{\mathrm{lex}} (a_3, b_3)$.

Now we verify the well-ordering property. Let $S \subseteq W_1 \times W_2$ be nonempty. Consider the first-coordinate projection of $S$:
$$
S_1 := \{a \in W_1 \mid \exists b \in W_2 \; ((a, b) \in S)\}.
$$
Since $S \neq \emptyset$, the set $S_1 \subseteq W_1$ is nonempty, so because $(W_1, \le_1)$ is well-ordered, $S_1$ has a least element $a^* \in S_1$. Next consider the vertical slice of $S$ above $a^*$:
$$
S_2 := \{b \in W_2 \mid (a^*, b) \in S\}.
$$
Because $a^* \in S_1$, there is at least one $b \in W_2$ with $(a^*, b) \in S$, so $S_2 \subseteq W_2$ is nonempty. Since $(W_2, \le_2)$ is well-ordered, $S_2$ has a least element $b^* \in S_2$.

We claim that $(a^*, b^*)$ is the least element of $S$ under $\le_{\mathrm{lex}}$. First, $(a^*, b^*) \in S$ because $b^* \in S_2$. Second, let $(a, b) \in S$ be arbitrary. Then $a \in S_1$, so $a^* \le_1 a$ by minimality of $a^*$ in $S_1$.
- If $a^* <_1 a$, then $(a^*, b^*) \le_{\mathrm{lex}} (a, b)$ immediately.
- If $a^* = a$, then $(a^*, b) = (a, b) \in S$, so $b \in S_2$; by minimality of $b^*$ in $S_2$, we have $b^* \le_2 b$, and therefore $(a^*, b^*) \le_{\mathrm{lex}} (a, b)$.

Thus every nonempty subset $S \subseteq W_1 \times W_2$ has a least element, proving that $(W_1 \times W_2, \le_{\mathrm{lex}})$ is well-ordered. $\blacksquare$

Pause and visualize $(\omega \times \omega, \le_{\mathrm{lex}})$! It arranges $\omega$ infinitely long copies of $\omega$ end to end:
$$
(0,0) < (0,1) < (0,2) < \cdots < (1,0) < (1,1) < (1,2) < \cdots < (2,0) < (2,1) < \cdots
$$
Notice that $(1, 0)$ has *infinitely many* predecessors and *no immediate predecessor*! This is our first glimpse of a *limit element* in a well-order—the very phenomenon that will flower into the arithmetic of transfinite ordinals in Chapter 7.

## 6.1 Exercises

### Problem 6.1.1: Descending Chains and Well-Orders

> [!abstract] Problem Statement
> Let $(W, \le)$ be a linearly ordered set.
> 1. Prove in $\mathsf{ZF}$ that if $(W, \le)$ is well-ordered, then there is no infinite strictly descending sequence in $W$—that is, no function $f: \omega \to W$ such that $f(n+1) < f(n)$ for all $n \in \omega$.
> 2. Prove the converse—if $(W, \le)$ has no infinite strictly descending sequence, then $(W, \le)$ is well-ordered—identifying explicitly the point in your proof where an infinite sequence of arbitrary choices (specifically, the Principle of Dependent Choice, formalized in Section 6.5) is invoked.

### Problem 6.1.2: Comparability Theorem for Well-Orders

> [!abstract] Problem Statement
> Let $(W_1, \le_1)$ and $(W_2, \le_2)$ be well-ordered sets. Prove in $\mathsf{ZF}$ that **exactly one** of the following three alternatives holds:
> 1. $(W_1, \le_1) \cong (W_2, \le_2)$;
> 2. there exists a unique $b \in W_2$ such that $(W_1, \le_1) \cong (I_b^{W_2}, \le_2)$;
> 3. there exists a unique $a \in W_1$ such that $(I_a^{W_1}, \le_1) \cong (W_2, \le_2)$.
>
> *(Consider the relation $F := \{(x, y) \in W_1 \times W_2 \mid (I_x^{W_1}, \le_1) \cong (I_y^{W_2}, \le_2)\}$, prove that $F$ is a strictly order-preserving bijection between initial segments of $W_1$ and $W_2$, and show that at least one of $\mathrm{dom}(F) = W_1$ or $\mathrm{ran}(F) = W_2$ must hold.)*

### Problem 6.1.3: Non-Isomorphic Well-Orders on $\omega$

> [!abstract] Problem Statement
> Define two new binary relations $\le_1$ and $\le_2$ on $\omega$ as follows:
> - For $\le_1$, order $\omega \setminus \{0\}$ by the usual order on $\omega$, and place $0$ strictly above every nonzero natural number (modeling $\omega + 1$).
> - For $\le_2$, place every even natural number strictly below every odd natural number, ordering the evens among themselves and the odds among themselves by the usual order on $\omega$ (modeling $\omega + \omega$).
>
> Prove that $(\omega, \le_1)$ and $(\omega, \le_2)$ are both well-ordered sets, and prove that $(\omega, \le)$, $(\omega, \le_1)$, and $(\omega, \le_2)$ are pairwise non-isomorphic.

### Problem 6.1.4: Failure of Rigidity for Non-Well-Ordered Linear Orders

> [!abstract] Problem Statement
> Let $L := \omega \times \{0, 1\}$, and define a binary relation $\preceq$ on $L$ by declaring:
> - $(m, 0) \preceq (n, 0) \iff n \le m$ (the reverse of the usual order on $\omega$),
> - $(m, 1) \preceq (n, 1) \iff m \le n$ (the usual order on $\omega$),
> - $(m, 0) \preceq (n, 1)$ for all $m, n \in \omega$, and $(n, 1) \not\preceq (m, 0)$.
>
> Prove that $(L, \preceq)$ is a linear order that is not a well-order, and construct infinitely many distinct order automorphisms of $(L, \preceq)$, contrasting with the Rigidity Theorem for well-orders.

### Problem 6.1.5: The Knaster–Tarski Fixed-Point Theorem

> [!abstract] Problem Statement
> A poset $(L, \le)$ is called a **complete lattice** if every subset $S \subseteq L$ has both a supremum $\sup S$ and an infimum $\inf S$ in $L$ (as in $(\mathcal{P}(A), \subseteq)$ from Section 6.1). Let $(L, \le)$ be a complete lattice and let $f: L \to L$ be an order-preserving function.
> 1. Define $A := \{x \in L \mid f(x) \le x\}$ and $m := \inf A$. Prove that $f(m) = m$, and that $m$ is the least fixed point of $f$ in $L$.
> 2. Dually, prove that $M := \sup\{x \in L \mid x \le f(x)\}$ is the greatest fixed point of $f$ in $L$.
> 3. Prove that the set of all fixed points $\mathrm{Fix}(f) := \{x \in L \mid f(x) = x\}$, equipped with the induced order $\le$, is itself a complete lattice.

### Problem 6.1.6: Subsets and Mutual Embeddings of Well-Orders

> [!abstract] Problem Statement
> Let $(W, \le)$ be a well-ordered set, and let $S \subseteq W$ be any subset equipped with the induced order.
> 1. Using Problem 6.1.2 and the Non-Shrinkage Lemma, prove that $(S, \le)$ is order-isomorphic to a *unique* initial segment of $(W, \le)$.
> 2. Deduce that if $(W_1, \le_1)$ and $(W_2, \le_2)$ are well-ordered sets such that there exist order embeddings $f: W_1 \to W_2$ and $g: W_2 \to W_1$, then $(W_1, \le_1) \cong (W_2, \le_2)$.

---

# 6.2 Equinumerosity and the Cantor–Schröder–Bernstein Theorem

If you walk into a packed auditorium and see that every seat is occupied by exactly one person and nobody is standing, you know immediately—without counting a single head—that the number of people equals the number of seats. In the late nineteenth century, Georg Cantor realized that this humble one-to-one pairing principle is the *only* logically sound way to define and compare the sizes of infinite sets. Even when two sets have no natural order, no algebraic structure, and no way to count their members sequentially, bijections and injections allow us to compare their sizes with complete precision.

## Equinumerosity and Dominance

> [!abstract] Definition: Equinumerosity and Dominance
> Let $A$ and $B$ be sets.
> 1. We say $A$ and $B$ are **equinumerous** (or have the same cardinality), written $A \sim B$, if there exists a bijection $f: A \to B$.
> 2. We say $A$ is **dominated by** $B$, written $A \preceq B$, if there exists an injection $f: A \to B$.
> 3. We say $A$ is **strictly dominated by** $B$, written $A \prec B$, if $A \preceq B$ and $A \not\sim B$.

Notice that if we already had a cardinal number $|A|$ assigned to every set $A$ (which we will rigorously construct in Chapter 7 using ordinals!), then $A \sim B$, $A \preceq B$, and $A \prec B$ would correspond precisely to $|A| = |B|$, $|A| \le |B|$, and $|A| < |B|$. The genius of working directly with $\sim$, $\preceq$, and $\prec$ right now is that we can prove the deepest theorems of cardinality theory in pure $\mathsf{ZF}$ without yet defining what a "cardinal number" is.

Let us verify the basic algebraic properties of $\sim$ and $\preceq$.

> [!theorem] Proposition: Basic Properties of $\sim$ and $\preceq$
> For all sets $A, B, C$:
> 1. $A \sim A$; if $A \sim B$ then $B \sim A$; and if $A \sim B$ and $B \sim C$ then $A \sim C$.
> 2. $A \preceq A$; and if $A \preceq B$ and $B \preceq C$ then $A \preceq C$.
> 3. If $A \subseteq B$, then $A \preceq B$.
> 4. If $A \neq \emptyset$ and $A \preceq B$, then there exists a surjection $g: B \twoheadrightarrow A$.

**Proof:**
1. The identity map $\mathrm{id}_A: A \to A$ is a bijection, giving $A \sim A$. If $f: A \to B$ is a bijection, then its inverse $f^{-1}: B \to A$ is a bijection, giving $B \sim A$. If $f: A \to B$ and $g: B \to C$ are bijections, then $g \circ f: A \to C$ is a bijection, giving $A \sim C$.
2. $\mathrm{id}_A: A \to A$ is injective, and the composition $g \circ f: A \to C$ of two injections $f: A \to B$ and $g: B \to C$ is injective.
3. If $A \subseteq B$, the inclusion map $\iota: A \to B$ given by $\iota(a) := a$ is injective.
4. Suppose $A \neq \emptyset$ and $f: A \to B$ is injective. Fix a single element $a_0 \in A$. Define $g: B \to A$ by
   $$
   g(b) := \begin{cases} a & \text{if } b = f(a) \text{ for some } a \in A, \\ a_0 & \text{if } b \notin f[A]. \end{cases}
   $$
   Since $f$ is injective, for each $b \in f[A]$ there is a *unique* $a \in A$ with $f(a) = b$, so $g$ is well-defined. Moreover, for every $a \in A$, we have $g(f(a)) = a$, proving that $g$ is surjective. $\blacksquare$

> [!note] A Crucial Asymmetry in $\mathsf{ZF}$
> Look closely at part 4 of the proposition above: from an injection $f: A \to B$ (with $A \neq \emptyset$), we built a surjection $g: B \twoheadrightarrow A$ using *only* $\mathsf{ZF}$ (picking just one element $a_0 \in A$ requires only first-order logic, not the Axiom of Choice). What about the converse: if there exists a surjection $g: B \twoheadrightarrow A$, must $A \preceq B$? To invert $g$ injectively, we must simultaneously pick one preimage $b_a \in g^{-1}[\{a\}]$ for *every* $a \in A$. When $B = \omega$ (Section 6.3), the well-order of $\omega$ gives us a deterministic rule ("choose the least preimage"). For arbitrary sets $A$ and $B$, however, no such rule exists in $\mathsf{ZF}$—indeed, as we will prove in Section 6.5, the statement "every surjection has a right inverse" is *equivalent* to the Axiom of Choice!

Notice also a fine set-theoretic point about part 1: strictly speaking, $\sim$ is not an "equivalence relation on a set" of all sets, because by Russell's Paradox (Chapter 3) there is no set of all sets! Rather, $\sim$ is a reflexive, symmetric, transitive relation on the universe of sets (and restricts to a genuine equivalence relation on any set of sets).

## The Cantor–Schröder–Bernstein Theorem

Look at part 2 of the proposition above: $\preceq$ is reflexive and transitive. To behave like a genuine partial order on "sizes," it needs *antisymmetry* up to equinumerosity: if $A \preceq B$ and $B \preceq A$, must $A \sim B$?

Think for a moment about how nontrivial this question really is! Being told $A \preceq B$ and $B \preceq A$ hands us two completely unrelated injections, $f: A \to B$ and $g: B \to A$. Neither map needs to be surjective, and their images $f[A] \subseteq B$ and $g[B] \subseteq A$ can miss huge swaths of their codomains. To prove $A \sim B$, we must somehow cut $A$ into two pieces—using $f$ on one piece and $g^{-1}$ on the other—so that the two halves fit together over $B$ with zero overlap and zero gaps! Remarkably, this surgical partition can be constructed completely explicitly within $\mathsf{ZF}$, with *zero* appeal to the Axiom of Choice.

> [!theorem] Theorem: Cantor–Schröder–Bernstein Theorem (CSB)
> Let $A$ and $B$ be sets. If $A \preceq B$ and $B \preceq A$, then $A \sim B$.

**Proof:** Let $f: A \to B$ and $g: B \to A$ be injective functions. We wish to partition $A$ into two disjoint pieces $C$ and $D = A \setminus C$ such that $f$ maps $C$ bijectively onto $f[C]$ and $g^{-1}$ maps $D$ bijectively onto $B \setminus f[C]$.

To construct $C$ rigorously within $\mathsf{ZF}$, consider the set $\mathcal{P}(A)$, the initial element $A \setminus g[B] \in \mathcal{P}(A)$, and the function $\Gamma: \mathcal{P}(A) \to \mathcal{P}(A)$ defined by $\Gamma(X) := g[f[X]]$. By the Recursion Theorem on $\omega$ (Chapter 4), there exists a unique sequence $(C_n)_{n \in \omega}$ of subsets of $A$ satisfying
$$
C_0 := A \setminus g[B], \qquad C_{n+1} := g[f[C_n]] \quad \text{for all } n \in \omega.
$$
Define
$$
C := \bigcup_{n \in \omega} C_n \subseteq A, \qquad D := A \setminus C.
$$

We first establish the key structural identity governing $C$ and $D$, namely that $g$ maps $B \setminus f[C]$ onto $D$. Because images commute with arbitrary unions, we compute
$$
g[f[C]] = g\left[f\left[\bigcup_{n \in \omega} C_n\right]\right] = \bigcup_{n \in \omega} g[f[C_n]] = \bigcup_{n \in \omega} C_{n+1}.
$$
Hence
$$
C = C_0 \cup \bigcup_{n \in \omega} C_{n+1} = C_0 \cup g[f[C]].
$$
Observe that $C_0 = A \setminus g[B]$ is disjoint from $g[B]$, whereas $g[f[C]] \subseteq g[B]$. Intersecting both sides of $C = C_0 \cup g[f[C]]$ with $g[B]$ therefore yields
$$
C \cap g[B] = (C_0 \cap g[B]) \cup (g[f[C]] \cap g[B]) = \emptyset \cup g[f[C]] = g[f[C]].
$$
Next, we verify that $g[B \setminus f[C]] = g[B] \setminus g[f[C]]$. If $a \in g[B \setminus f[C]]$, then $a = g(b)$ for some $b \in B \setminus f[C]$; clearly $a \in g[B]$, and we cannot have $a \in g[f[C]]$ (else $g(b) = g(b')$ for some $b' \in f[C]$, forcing $b = b' \in f[C]$ by injectivity of $g$, a contradiction). Conversely, if $a \in g[B] \setminus g[f[C]]$, then $a = g(b)$ for some $b \in B$, and necessarily $b \notin f[C]$ (else $a = g(b) \in g[f[C]]$), so $a \in g[B \setminus f[C]]$.

Combining these two identities—and noting that $A \setminus g[B] = C_0 \subseteq C$, so removing $C$ from $g[B]$ leaves the exact same set as removing $C$ from $A$—we obtain
$$
g[B \setminus f[C]] = g[B] \setminus g[f[C]] = g[B] \setminus (C \cap g[B]) = g[B] \setminus C = A \setminus C = D.
$$

In particular, $D \subseteq g[B]$. Because $g: B \to A$ is injective, for every $a \in D$ there exists a unique $b \in B$ such that $g(b) = a$, which we denote by $g^{-1}(a)$. We now define $h: A \to B$ piecewise on the partition $A = C \cup D$ by
$$
h(a) := \begin{cases} f(a) & \text{if } a \in C, \\ g^{-1}(a) & \text{if } a \in D. \end{cases}
$$
Since $C \cap D = \emptyset$, $C \cup D = A$, and $g^{-1}(a)$ is uniquely defined on $D$, $h: A \to B$ is a well-defined function. It remains to check that $h$ is both injective and surjective.

- **Injectivity:** Suppose $h(a_1) = h(a_2)$ for some $a_1, a_2 \in A$.
  - If $a_1, a_2 \in C$, then $f(a_1) = f(a_2)$, so $a_1 = a_2$ by injectivity of $f$.
  - If $a_1, a_2 \in D$, then $g^{-1}(a_1) = g^{-1}(a_2)$; applying $g$ yields $a_1 = a_2$.
  - Could $a_1 \in C$ and $a_2 \in D$? If so, then $f(a_1) = g^{-1}(a_2)$, and applying $g$ yields $a_2 = g(f(a_1)) \in g[f[C]] \subseteq C$, contradicting $a_2 \in D = A \setminus C$. The symmetric case $a_1 \in D, a_2 \in C$ is impossible by the same argument.
  Hence $a_1 = a_2$ in all cases, so $h$ is injective.

- **Surjectivity:** Let $b \in B$ be arbitrary.
  - If $b \in f[C]$, then $b = f(a)$ for some $a \in C$, so $h(a) = f(a) = b$.
  - If $b \in B \setminus f[C]$, then $a := g(b) \in g[B \setminus f[C]] = D$, so $h(a) = g^{-1}(g(b)) = b$.
  Hence every $b \in B$ lies in $\mathrm{ran}(h)$, so $h$ is surjective.

Therefore $h: A \to B$ is a bijection, proving $A \sim B$. $\blacksquare$

What is the intuitive geometry hiding behind those sets $C_n$? Imagine tracing any element $a \in A$ *backward* along $g^{-1}$, then $f^{-1}$, then $g^{-1}$, and so on, as far as possible:
$$
a \xleftarrow{g} b_1 \xleftarrow{f} a_1 \xleftarrow{g} b_2 \xleftarrow{f} \cdots
$$
There are only three possible fates for this backward lineage: it can terminate in $A \setminus g[B] = C_0$ (a point with no $g$-preimage); it can terminate in $B \setminus f[A]$ (a point with no $f$-preimage); or it can continue forever (or loop in a cycle). The set $C = \bigcup_{n \in \omega} C_n$ is *precisely* the set of elements of $A$ whose backward lineage originates in $A \setminus g[B]$! On those chains, we *must* use $f$ (because the orphan at the start has no $g$-preimage); on every other chain (those originating in $B \setminus f[A]$ or extending infinitely backward), $g^{-1}$ is everywhere defined and cleanly sweeps up every orphan in $B \setminus f[A]$!

> [!figure] Figure Placeholder: Figure 6.2 - Cantor–Schröder–Bernstein Backward-Lineage Partition and Bijection $h$
> *Animated decomposition of $A$ and $B$ into the four backward-lineage track types, tracing the chain $C = \bigcup_{n \in \omega} C_n$ and switching from $f$ on $C$ to $g^{-1}$ on $D = A \setminus C$ to form the bijection $h : A \to B$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch06 - Orders, Cardinality, and the Axiom of Choice/fig_6_2_csb_lineage_partition/fig_6_2_csb_lineage_partition.webm`

> [!note] What CSB Does—and Does Not—Give Us
> The Cantor–Schröder–Bernstein Theorem tells us that $\preceq$ satisfies antisymmetry up to $\sim$: if $A \preceq B$ and $B \preceq A$, then $A \sim B$. Does $\preceq$ also satisfy *comparability*—that is, for any two sets $A$ and $B$, must either $A \preceq B$ or $B \preceq A$?
>
> Surprisingly, **no**—not in $\mathsf{ZF}$ alone! Unlike CSB, the **Law of Cardinal Comparability** ($\forall A, B \, (A \preceq B \lor B \preceq A)$) cannot be proved without the Axiom of Choice; in fact, Friedrich Hartogs proved in 1915 that cardinal comparability is *equivalent* to the Axiom of Choice! We will deduce cardinal comparability from the Well-Ordering Theorem in Section 6.5 (and study Hartogs's Theorem in full in Chapter 7).

## Applications of CSB

In practice, CSB is one of the greatest labor-saving machines in mathematics: instead of struggling to craft an explicit, fiddly bijection between two sets, you only need to write down *two easy injections*, one in each direction! Let us put it to work in two illuminating examples.

> [!example] Example: Hilbert's Shift and Absorbing an Extra Element
> Let $A$ be a set such that $\omega \preceq A$, and let $x$ be any element with $x \notin A$. Prove that $A \cup \{x\} \sim A$ in two ways: first by constructing an explicit bijection (a "Hilbert hotel" shift), and second using CSB when $A = \omega$.

**Solution:** For the explicit bijection on an arbitrary set $A$ with $\omega \preceq A$, let $e: \omega \to A$ be an injection. Think of $e[\omega] = \{e(0), e(1), e(2), \dots\}$ as an infinite corridor of rooms inside $A$. When the new guest $x$ arrives, we place $x$ in room $e(0)$, shift every occupant $e(n)$ to room $e(n+1)$, and leave every element of $A \setminus e[\omega]$ untouched! Formally, define $h: A \cup \{x\} \to A$ by
$$
h(z) := \begin{cases} e(0) & \text{if } z = x, \\ e(n+1) & \text{if } z = e(n) \text{ for some } n \in \omega, \\ z & \text{if } z \in A \setminus e[\omega]. \end{cases}
$$
Because $x \notin A$ and $e$ is injective, the three cases partition $A \cup \{x\}$ disjointly and $n$ is uniquely determined when $z \in e[\omega]$, so $h$ is well-defined.
- **Injectivity:** Notice that the three branches map into pairwise disjoint subsets of $A$: namely $\{e(0)\}$, $\{e(n+1) \mid n \in \omega\}$, and $A \setminus e[\omega]$ (disjointness of the first two uses injectivity of $e$ and $0 \neq n + 1$ in $\omega$). Within each branch, $h$ is trivially injective (on the second branch, $e(n+1) = e(m+1) \implies n+1 = m+1 \implies n = m$ by injectivity of $e$ and Peano's successor axiom from Chapter 4). Thus $h$ is injective.
- **Surjectivity:** Let $y \in A$. If $y \notin e[\omega]$, then $h(y) = y$. If $y = e(0)$, then $h(x) = y$. If $y = e(k)$ with $k > 0$, write $k = n + 1$; then $h(e(n)) = e(n+1) = y$. Thus $h$ is a bijection, proving $A \cup \{x\} \sim A$.

Now compare how effortlessly CSB handles $A = \omega$ with $x \notin \omega$: the inclusion $\omega \hookrightarrow \omega \cup \{x\}$ gives $\omega \preceq \omega \cup \{x\}$, while the map $f: \omega \cup \{x\} \to \omega$ sending $x \mapsto 0$ and $n \mapsto n + 1$ (or even $n \mapsto 2n + 1$, which does not even need to be surjective!) is trivially injective, giving $\omega \cup \{x\} \preceq \omega$. By CSB, $\omega \cup \{x\} \sim \omega$. $\blacksquare$

Now let us tackle a much more striking comparison of infinite function spaces—using CSB together with the Rigidity Theorem from Section 6.1! Recall that for any sets $A$ and $B$, we denote by $B^A$ the set of all functions from $A$ to $B$ (a subset of $\mathcal{P}(A \times B)$ by Separation). Thus $\{0, 1\}^\omega$ is the set of all infinite binary sequences, while $\omega^\omega$ is the set of all infinite sequences of arbitrary natural numbers. Surely $\omega^\omega$ looks wildly larger than $\{0, 1\}^\omega$—at every single position, you have *infinitely many* choices instead of just two! Yet CSB reveals a surprise.

> [!example] Example: Binary Sequences and Natural-Number Sequences Have the Same Size
> Prove in $\mathsf{ZF}$ that $\{0, 1\}^\omega \sim \omega^\omega$.

**Solution:** One direction is immediate: since $\{0, 1\} \subseteq \omega$, every binary sequence $b: \omega \to \{0, 1\}$ is already a sequence $\omega \to \omega$, so the inclusion map $\iota: \{0, 1\}^\omega \hookrightarrow \omega^\omega$ is injective. Hence $\{0, 1\}^\omega \preceq \omega^\omega$.

For the reverse injection $\Phi: \omega^\omega \to \{0, 1\}^\omega$, the idea is **unary run-length encoding**: represent any sequence $s = (s(0), s(1), s(2), \dots) \in \omega^\omega$ by writing $s(0)$ zeros followed by a $1$, then $s(1)$ zeros followed by a $1$, then $s(2)$ zeros followed by a $1$, and so forth. For example, $(2, 0, 3, \dots)$ is encoded as $(0, 0, 1, 1, 0, 0, 0, 1, \dots)$.

Let us formalize this cleanly using Chapter 4 recursion on $\omega$. For each $s \in \omega^\omega$, define the sequence of "$1$-marker positions" $p_s: \omega \to \omega$ recursively by
$$
p_s(0) := s(0), \qquad p_s(k+1) := p_s(k) + s(k+1) + 1 \quad (k \in \omega).
$$
Notice that for every $k \in \omega$, since $s(k+1) + 1 \ge 1$, we have $p_s(k) < p_s(k+1)$. By induction, $p_s$ is strictly order-preserving on $(\omega, \le)$. Now define $\Phi(s) \in \{0, 1\}^\omega$ to be the indicator sequence of $\mathrm{ran}(p_s)$:
$$
\Phi(s)(n) := \begin{cases} 1 & \text{if } n \in \mathrm{ran}(p_s), \\ 0 & \text{if } n \notin \mathrm{ran}(p_s). \end{cases}
$$

We prove that $\Phi: \omega^\omega \to \{0, 1\}^\omega$ is injective. Suppose $\Phi(s) = \Phi(t)$ for some $s, t \in \omega^\omega$. Then the sets of positions where these binary sequences equal $1$ coincide, which means
$$
\mathrm{ran}(p_s) = \mathrm{ran}(p_t) =: R \subseteq \omega.
$$
Because $R \subseteq \omega$, the induced order $(R, \le)$ is well-ordered. Moreover, both $p_s: (\omega, \le) \to (R, \le)$ and $p_t: (\omega, \le) \to (R, \le)$ are strictly order-preserving surjections from a linear order onto $R$, hence by our Proposition from Section 6.1 they are both **order isomorphisms** from $(\omega, \le)$ to $(R, \le)$. By the **Rigidity Theorem for Well-Orders** (Section 6.1), there is at most one such order isomorphism, so $p_s = p_t$!

From $p_s = p_t$, we immediately recover $s = t$: first, $s(0) = p_s(0) = p_t(0) = t(0)$; and for every $k \in \omega$,
$$
p_s(k) + s(k+1) + 1 = p_s(k+1) = p_t(k+1) = p_t(k) + t(k+1) + 1 = p_s(k) + t(k+1) + 1,
$$
whence $s(k+1) = t(k+1)$ by additive cancellation in $\omega$ (Chapter 4). Thus $s = t$, proving that $\Phi$ is injective. Therefore $\omega^\omega \preceq \{0, 1\}^\omega$. Combining both directions via the Cantor–Schröder–Bernstein Theorem yields $\{0, 1\}^\omega \sim \omega^\omega$. $\blacksquare$

What a breathtaking showcase of how our tools interlock: Chapter 4 recursion and cancellation, Section 6.1 rigidity of well-orders, and Section 6.2's CSB theorem combine to collapse an apparent gulf between $\{0, 1\}^\omega$ and $\omega^\omega$!

## 6.2 Exercises

### Problem 6.2.1: The Banach Mapping Theorem

> [!abstract] Problem Statement
> Let $A$ and $B$ be sets, and let $f: A \to B$ and $g: B \to A$ be *arbitrary* functions (not assumed injective or surjective!).
> 1. Prove in $\mathsf{ZF}$ that there exist partitions $A = A_1 \cup A_2$ ($A_1 \cap A_2 = \emptyset$) and $B = B_1 \cup B_2$ ($B_1 \cap B_2 = \emptyset$) such that $f[A_1] = B_1$ and $g[B_2] = A_2$. *(You may either adapt the iterative closure method of Section 6.2 or apply the Knaster–Tarski Fixed-Point Theorem from Problem 6.1.5 to the complete lattice $(\mathcal{P}(A), \subseteq)$.)*
> 2. Deduce the Cantor–Schröder–Bernstein Theorem as an immediate corollary.

### Problem 6.2.2: Characteristic Functions and Currying Laws

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that for all sets $A, B, C$:
> 1. $\mathcal{P}(A) \sim \{0, 1\}^A$.
> 2. $(C^B)^A \sim C^{A \times B}$.
> 3. $(B \times C)^A \sim B^A \times C^A$.
> 4. If $A \cap B = \emptyset$, then $C^{A \cup B} \sim C^A \times C^B$.

### Problem 6.2.3: Binary Sequences and Relations on $\omega$

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that $\{0, 1\}^\omega \sim \mathcal{P}(\omega \times \omega)$ using the Cantor–Schröder–Bernstein Theorem, Problem 6.2.2(1), and the Fundamental Theorem of Arithmetic from Chapter 5.

### Problem 6.2.4: Monotonicity of Power Sets and Function Spaces

> [!abstract] Problem Statement
> Let $A, B, C$ be sets with $A \preceq B$. Prove in $\mathsf{ZF}$ that:
> 1. $\mathcal{P}(A) \preceq \mathcal{P}(B)$.
> 2. $A^C \preceq B^C$ for every set $C$.
> 3. If $C \neq \emptyset$, then $C^A \preceq C^B$. Show by explicit counterexample that the hypothesis $C \neq \emptyset$ cannot be omitted.

### Problem 6.2.5: Compatibility with Disjoint Unions and Cartesian Products

> [!abstract] Problem Statement
> Let $A, B, C, D$ be sets such that $A \sim B$ and $C \sim D$. Prove in $\mathsf{ZF}$ that:
> 1. $A \times C \sim B \times D$.
> 2. If $A \cap C = \emptyset$ and $B \cap D = \emptyset$, then $A \cup C \sim B \cup D$.
> 3. $C^A \sim D^B$.

### Problem 6.2.6: Transitivity Properties of Strict Dominance

> [!abstract] Problem Statement
> Let $A, B, C$ be sets. Prove in $\mathsf{ZF}$ (using CSB) that:
> 1. If $A \prec B$ and $B \preceq C$, then $A \prec C$.
> 2. If $A \preceq B$ and $B \prec C$, then $A \prec C$.
> 3. Deduce that $\prec$ is irreflexive and transitive on sets.

---

# 6.3 Finite, Countable, and Uncountable Sets

Everyone carries an informal sense of what it means for a set to be "finite" or "infinite." Yet turning that intuition into an airtight mathematical definition—and proving that a set of $5$ elements can never be put in bijection with a set of $6$ elements—requires the exact von Neumann natural numbers $n = \{0, 1, \dots, n-1\} \in \omega$ constructed in Chapter 4. Once finite sets are nailed down, we encounter a fascinating fork in the road: Richard Dedekind proposed an alternative, purely structural definition of infinitude ("equinumerous with a proper subset of itself") that does not even mention $\omega$. We will prove in $\mathsf{ZF}$ that Dedekind's notion is strictly equivalent to $\omega \preceq A$, uncover the subtle gap between "infinite" and "Dedekind-infinite," and then build the fundamental theory of countable sets.

## Finite Sets and the Pigeonhole Principle

Recall from Chapter 4 that each von Neumann natural number $n \in \omega$ is literally the set of its $n$ predecessors: $0 = \emptyset$, $1 = \{0\}$, $2 = \{0, 1\}$, and in general $n + 1 = n \cup \{n\}$. Moreover, for all $m, n \in \omega$, we have $m < n \iff m \in n \iff m \subsetneq n$. This lets us define finiteness in a single crisp line.

> [!abstract] Definition: Finite and Infinite Sets
> A set $A$ is **finite** if there exists $n \in \omega$ such that $A \sim n$. A set that is not finite is called **infinite**.

Hold on! Before we dare write "$|A| = n$" for the cardinality of a finite set $A$, we must prove that this natural number $n$ is *unique*! Could a finite set $A$ be equinumerous with both $3$ and $5$? That would mean $3 \sim 5$. To rule out such catastrophes—and simultaneously establish the Pigeonhole Principle—we first record a tiny, remarkably useful "swap" lemma for bijections.

> [!theorem] Lemma: Swap Lemma for Bijections
> Let $A$ and $B$ be sets with $a \in A$ and $b \in B$. If $A \sim B$, then $A \setminus \{a\} \sim B \setminus \{b\}$.

**Proof:** Let $f: A \to B$ be a bijection. If $f(a) = b$, then the restriction $f \upharpoonright (A \setminus \{a\})$ is immediately a bijection from $A \setminus \{a\}$ onto $B \setminus \{b\}$. Otherwise, $f(a) \neq b$. Because $f$ is a bijection, there exists a unique $a' \in A$ with $f(a') = b$, and necessarily $a' \neq a$. Define $g: A \setminus \{a\} \to B \setminus \{b\}$ by
$$
g(x) := \begin{cases} f(a) & \text{if } x = a', \\ f(x) & \text{if } x \in A \setminus \{a, a'\}. \end{cases}
$$
First, $g$ lands in $B \setminus \{b\}$ because $f(a) \neq b$ and for $x \neq a'$ injectivity of $f$ gives $f(x) \neq f(a') = b$. Second, $g$ is injective: on $A \setminus \{a, a'\}$ it agrees with the injection $f$, and for $x \in A \setminus \{a, a'\}$ we have $f(x) \neq f(a) = g(a')$ because $x \neq a$. Third, $g$ is surjective onto $B \setminus \{b\}$: given $y \in B \setminus \{b\}$, if $y = f(a)$ then $y = g(a')$; if $y \neq f(a)$, then $x := f^{-1}(y)$ satisfies $x \neq a$ and $x \neq a'$ (since $y \neq b$), so $g(x) = f(x) = y$. Thus $g$ is a bijection. $\blacksquare$

With the Swap Lemma in hand, the entire foundation of finite counting drops out of a clean induction on $\omega$.

> [!theorem] Theorem: Pigeonhole Principle and Uniqueness of Finite Cardinality
> 1. For every $n \in \omega$, no proper subset $S \subsetneq n$ is equinumerous with $n$.
> 2. For all $m, n \in \omega$, if $m \sim n$ then $m = n$.
> 3. **(Pigeonhole Principle)** For all $m, n \in \omega$, if $m \preceq n$ then $m \le n$. Equivalently, if $m > n$, there is no injection $f: m \to n$.

**Proof:**
1. We proceed by induction on $n \in \omega$.
   - **Base case ($n = 0$):** Since $0 = \emptyset$ has no proper subsets at all, the claim holds vacuously.
   - **Inductive step:** Assume no proper subset of $n$ is equinumerous with $n$. Suppose for contradiction that there exists a proper subset $S \subsetneq n + 1 = n \cup \{n\}$ with $n + 1 \sim S$. We split into two cases depending on whether $n \in S$:
     - *Case 1: $n \notin S$.* Then $S \subseteq n$. Note that $S$ cannot be empty (else $n + 1 \sim \emptyset$, impossible since $n \in n + 1$). Pick any $s_0 \in S$. By the Swap Lemma (removing $n$ from $n + 1$ and $s_0$ from $S$), we obtain
       $$
       n = (n + 1) \setminus \{n\} \sim S \setminus \{s_0\} \subsetneq S \subseteq n,
       $$
       so $n$ is equinumerous with the proper subset $S \setminus \{s_0\} \subsetneq n$, contradicting the inductive hypothesis!
     - *Case 2: $n \in S$.* Because $S \subsetneq n \cup \{n\}$, there exists some $k \in n$ with $k \notin S$. Therefore $S \setminus \{n\} \subsetneq n$. Applying the Swap Lemma (removing $n$ from both $n + 1$ and $S$) yields
       $$
       n = (n + 1) \setminus \{n\} \sim S \setminus \{n\} \subsetneq n,
       $$
       again contradicting the inductive hypothesis!
   In both cases we reach a contradiction, so no proper subset of $n + 1$ is equinumerous with $n + 1$. By induction, (1) holds for all $n \in \omega$.

2. Let $m, n \in \omega$ with $m \sim n$. If $m < n$, then $m \subsetneq n$, contradicting (1) applied to $n$. Symmetrically, if $n < m$, then $n \subsetneq m$, contradicting (1) applied to $m$. By trichotomy on $\omega$, $m = n$.

3. Let $m, n \in \omega$ and suppose $f: m \to n$ is injective. If $n < m$, then $n \subsetneq m$, so $f[m] \subseteq n \subsetneq m$ is a proper subset of $m$. Yet $f$ maps $m$ bijectively onto $f[m]$, giving $m \sim f[m]$, which contradicts (1) applied to $m$. By trichotomy, $m \le n$. $\blacksquare$

> [!theorem] Corollary: Well-Definedness of Finite Size and Infinitude of $\omega$
> 1. For every finite set $A$, there exists a **unique** $n \in \omega$ such that $A \sim n$. We denote this unique natural number by $|A|$ (the **cardinality** of $A$).
> 2. No finite set $A$ is equinumerous with a proper subset of itself.
> 3. The set $\omega$ is infinite.

**Proof:**
1. Existence is the definition of finiteness; if $A \sim m$ and $A \sim n$, then $m \sim A \sim n$ gives $m = n$ by part 2 of the theorem.
2. Suppose $A$ is finite with bijection $g: A \to n$, and suppose $B \subsetneq A$ satisfies $B \sim A$. Then $g[B] \subsetneq g[A] = n$ (since $g$ is injective) and $g[B] \sim B \sim A \sim n$, contradicting part 1 of the theorem.
3. The successor map $S: \omega \to \omega \setminus \{0\}$ given by $n \mapsto n + 1$ is a bijection from $\omega$ onto its proper subset $\omega \setminus \{0\}$ (Chapter 4). By part 2, $\omega$ cannot be finite; hence $\omega$ is infinite. $\blacksquare$

## Dedekind-Finiteness

Part 2 of the corollary above shows that the impossibility of pairing a set with a proper subset of itself is a universal hallmark of finite sets. In 1888, Richard Dedekind proposed turning that very property into a *definition* of infinitude!

> [!abstract] Definition: Dedekind-Infinite and Dedekind-Finite Sets
> A set $A$ is **Dedekind-infinite** if there exists a proper subset $B \subsetneq A$ such that $A \sim B$ (equivalently, there exists a non-surjective injection $f: A \to A$). Otherwise, $A$ is **Dedekind-finite**.

We already proved that every finite set is Dedekind-finite—or contrapositively, every Dedekind-infinite set is infinite. Remarkably, in pure $\mathsf{ZF}$, Dedekind-infinitude has a crystal-clear equivalent formulation in terms of $\omega$: a set is Dedekind-infinite if and only if it contains a copy of $\omega$!

> [!theorem] Theorem: Characterization of Dedekind-Infinite Sets in $\mathsf{ZF}$
> For every set $A$, $A$ is Dedekind-infinite if and only if $\omega \preceq A$.

**Proof:**
$(\implies)$ Suppose $A$ is Dedekind-infinite, so there exists an injection $f: A \to A$ with $f[A] \subsetneq A$. Fix a single element $a_0 \in A \setminus f[A]$. By the Recursion Theorem on $\omega$ (Chapter 4), there exists a unique function $g: \omega \to A$ satisfying
$$
g(0) := a_0, \qquad g(n+1) := f(g(n)) \quad \text{for all } n \in \omega.
$$
We prove that $g: \omega \to A$ is injective. Suppose for contradiction that $g$ is not injective; then the set
$$
E := \{m \in \omega \mid \exists n \in \omega \; (m < n \land g(m) = g(n))\}
$$
is nonempty. By Well-Ordering of $\omega$, $E$ has a least element $m_0 \in E$. Pick $n_0 > m_0$ with $g(m_0) = g(n_0)$.
- Could $m_0 = 0$? Since $n_0 > 0$, we can write $n_0 = k + 1$ for some $k \in \omega$. Then $a_0 = g(0) = g(k + 1) = f(g(k)) \in f[A]$, contradicting $a_0 \notin f[A]$!
- Hence $m_0 > 0$, so $m_0 = j + 1$ and $n_0 = k + 1$ for some $j, k \in \omega$ with $j < k$. Then
  $$
  f(g(j)) = g(j + 1) = g(m_0) = g(n_0) = g(k + 1) = f(g(k)).
  $$
  By injectivity of $f$, this yields $g(j) = g(k)$ with $j < k$, so $j \in E$. Yet $j < m_0$, contradicting the minimality of $m_0$ in $E$!

Therefore $E = \emptyset$, so $g$ is injective, proving $\omega \preceq A$.

$(\Longleftarrow)$ Suppose $\omega \preceq A$, witnessed by an injection $g: \omega \to A$. Define $f: A \to A$ by shifting along the image of $g$ and fixing everything outside it:
$$
f(a) := \begin{cases} g(n+1) & \text{if } a = g(n) \text{ for some } n \in \omega, \\ a & \text{if } a \in A \setminus g[\omega]. \end{cases}
$$
Because $g$ is injective, $f$ is well-defined. Moreover, $f$ is injective: on $g[\omega]$ it maps $g(n) \mapsto g(n+1)$ injectively into $g[\omega]$, while on $A \setminus g[\omega]$ it is the identity mapping into $A \setminus g[\omega]$, and the two images are disjoint. Finally, $g(0) \notin f[A]$ (since $g(0) \neq g(n+1)$ for all $n \in \omega$, and $g(0) \in g[\omega]$ cannot equal any $a \notin g[\omega]$). Thus $f: A \to A$ is an injection with $f[A] \subsetneq A$, so $A$ is Dedekind-infinite. $\blacksquare$

> [!warning] Is Every Infinite Set Dedekind-Infinite?
> Intuitively, if a set $A$ is infinite, shouldn't you be able to build an injection $g: \omega \to A$ by picking $a_0 \in A$, then $a_1 \in A \setminus \{a_0\}$, then $a_2 \in A \setminus \{a_0, a_1\}$, and so on forever? Notice the hidden catch: making *infinitely many arbitrary choices* without a uniform rule is NOT justified by the axioms of $\mathsf{ZF}$! Indeed, Paul Cohen proved in 1963 that if $\mathsf{ZF}$ is consistent, then $\mathsf{ZF}$ cannot rule out the existence of an **infinite Dedekind-finite set**—an infinite set containing no copy of $\omega$! As we will prove in Section 6.5 (Problem 6.5.4), the Axiom of Countable Choice ($\mathsf{AC}_\omega$) suffices to eliminate such pathologies and ensure that "infinite" and "Dedekind-infinite" coincide completely.

## Countable Sets and Their Basic Properties

We now turn to the smallest tier of infinity: sets no larger than $\omega$.

> [!abstract] Definition: Countable, Countably Infinite, and Uncountable Sets
> Let $A$ be a set.
> 1. $A$ is **countably infinite** (or **denumerable**) if $A \sim \omega$.
> 2. $A$ is **countable** if $A \preceq \omega$.
> 3. $A$ is **uncountable** if $A$ is not countable (i.e., $A \not\preceq \omega$).

Wait: is our definition "$A \preceq \omega$" equivalent to the common textbook phrasing "$A$ is finite or countably infinite," and also to "$A = \emptyset$ or there is a surjection $\omega \twoheadrightarrow A$"? Let us prove all three equivalences cleanly inside $\mathsf{ZF}$! The linchpin is a fundamental structure theorem for subsets of $\omega$.

> [!theorem] Lemma: Every Subset of $\omega$ Is Finite or Countably Infinite
> Let $S \subseteq \omega$. Then either $S$ is finite, or $S \sim \omega$ (in fact, $(S, \le) \cong (\omega, \le)$).

**Proof:** We consider whether $S$ is bounded above in $(\omega, \le)$ or unbounded.

- **Case 1: $S$ is bounded above**, meaning there exists $N \in \omega$ such that $S \subseteq N = \{0, 1, \dots, N-1\}$. We prove by induction on $N \in \omega$ that every subset of $N$ is finite. For $N = 0 = \emptyset$, the only subset is $\emptyset = 0$, which is finite. Assuming every subset of $N$ is finite, let $S \subseteq N + 1 = N \cup \{N\}$. Then $S \cap N \subseteq N$ is finite by the inductive hypothesis, so there exists $k \in \omega$ and a bijection $f: S \cap N \to k$. If $N \notin S$, then $S = S \cap N \sim k$ is finite. If $N \in S$, extend $f$ to $f': S \to k + 1$ by setting $f'(N) := k$; clearly $f'$ is a bijection, so $S \sim k + 1$ is finite.

- **Case 2: $S$ is unbounded above**, meaning for every $m \in \omega$ the set $\{s \in S \mid s > m\}$ is nonempty (in particular, $S \neq \emptyset$). By Well-Ordering of $\omega$, the function $F: \omega \to \omega$ defined by
  $$
  F(m) := \min\{s \in S \mid s > m\}
  $$
  is completely well-defined in $\mathsf{ZF}$. By the Recursion Theorem on $\omega$ (Chapter 4), there exists a unique function $h: \omega \to \omega$ satisfying
  $$
  h(0) := \min S, \qquad h(n+1) := F(h(n)) = \min\{s \in S \mid s > h(n)\}.
  $$
  By construction, $h(n) \in S$ and $h(n) < h(n+1)$ for all $n \in \omega$. Hence $h: (\omega, \le) \to (S, \le)$ is strictly order-preserving (and therefore injective). Note also that $n \le h(n)$ for all $n \in \omega$ by the Non-Shrinkage Lemma (Section 6.1, or a one-line induction!).

  To show $h[\omega] = S$, suppose for contradiction that $S \setminus h[\omega]$ is nonempty, and let $s^* := \min(S \setminus h[\omega])$. Since $s^* \in S$ and $s^* \neq \min S = h(0)$, we have $h(0) < s^*$. Meanwhile $h(s^* + 1) \ge s^* + 1 > s^*$, so the set $\{n \in \omega \mid h(n) > s^*\}$ is nonempty; let $k$ be its least element. Since $h(0) < s^*$, we have $k \ge 1$, so write $k = j + 1$ for some $j \in \omega$. By minimality of $k$, $h(j) \le s^* < h(j+1)$. Because $s^* \notin h[\omega]$, we cannot have $h(j) = s^*$, so $h(j) < s^* < h(j+1)$ with $s^* \in S$. This contradicts $h(j+1) = \min\{s \in S \mid s > h(j)\}$!

  Therefore $h[\omega] = S$, so $h: (\omega, \le) \to (S, \le)$ is an order isomorphism and in particular a bijection, proving $S \sim \omega$. $\blacksquare$

> [!theorem] Theorem: Characterizations of Countable Sets in $\mathsf{ZF}$
> For every set $A$, the following three conditions are equivalent:
> 1. $A$ is countable ($A \preceq \omega$).
> 2. $A$ is finite or $A \sim \omega$.
> 3. $A = \emptyset$, or there exists a surjection $g: \omega \twoheadrightarrow A$.

**Proof:**
- $(1 \implies 2)$: If $f: A \to \omega$ is injective, then $A \sim f[A] \subseteq \omega$. By the preceding lemma, $f[A]$ is either finite or equinumerous with $\omega$, and by transitivity of $\sim$, the same holds for $A$.
- $(2 \implies 3)$: If $A = \emptyset$, (3) holds immediately. If $A \sim \omega$, any bijection $\omega \to A$ is surjective. If $A$ is nonempty and finite, there exist $n \ge 1$ and a bijection $f: n \to A$; define $g: \omega \to A$ by $g(k) := f(k)$ for $k < n$ and $g(k) := f(0)$ for $k \ge n$. Clearly $g$ is surjective.
- $(3 \implies 1)$: If $A = \emptyset$, the empty function $\emptyset: \emptyset \to \omega$ is vacuously injective, giving $\emptyset \preceq \omega$. Otherwise, let $g: \omega \twoheadrightarrow A$ be a surjection. For each $a \in A$, the preimage $g^{-1}[\{a\}] = \{n \in \omega \mid g(n) = a\}$ is a nonempty subset of $\omega$, so by Well-Ordering of $\omega$ it possesses a canonical least element! Define $f: A \to \omega$ by
  $$
  f(a) := \min\{n \in \omega \mid g(n) = a\}.
  $$
  If $f(a_1) = f(a_2) = n$, then $a_1 = g(n) = a_2$. Thus $f$ is injective, proving $A \preceq \omega$. $\blacksquare$

Look back at step $(3 \implies 1)$ and appreciate why no Axiom of Choice was needed: because the domain $\omega$ of $g$ is *already well-ordered*, we never had to make arbitrary choices among preimages—we simply picked the smallest one!

## Pairs, Finite Sequences, and Countable Unions

Now we prove three workhorse theorems establishing that vast collections built out of $\omega$ remain countable.

> [!theorem] Theorem: $\omega \times \omega$ Is Countably Infinite
> In $\mathsf{ZF}$, we have $\omega \times \omega \sim \omega$. Consequently, if $A$ and $B$ are countable sets, then $A \times B$ and $A \cup B$ are countable.

**Proof:** For one direction, the map $n \mapsto (n, 0)$ embeds $\omega$ injectively into $\omega \times \omega$, giving $\omega \preceq \omega \times \omega$. For the reverse direction, define $\phi: \omega \times \omega \to \omega$ by
$$
\phi(m, n) := 2^m \cdot 3^n.
$$
By the Fundamental Theorem of Arithmetic (Chapter 5), every positive natural number has a unique prime factorization; thus $2^{m_1} \cdot 3^{n_1} = 2^{m_2} \cdot 3^{n_2}$ implies $m_1 = m_2$ and $n_1 = n_2$. Hence $\phi$ is injective, giving $\omega \times \omega \preceq \omega$. By the Cantor–Schröder–Bernstein Theorem, $\omega \times \omega \sim \omega$.

Now suppose $A$ and $B$ are countable, witnessed by injections $f: A \to \omega$ and $g: B \to \omega$. Then $(a, b) \mapsto (f(a), g(b))$ is an injection $A \times B \to \omega \times \omega$, so $A \times B \preceq \omega \times \omega \sim \omega$, making $A \times B$ countable. For $A \cup B$, define $h: A \cup B \to \omega \times \omega$ by $h(x) := (0, f(x))$ if $x \in A$, and $h(x) := (1, g(x))$ if $x \in B \setminus A$; clearly $h$ is injective, so $A \cup B \preceq \omega \times \omega \sim \omega$ is countable. $\blacksquare$

By induction on $k \ge 1$, the set $\omega^k$ of all $k$-tuples of natural numbers is also countably infinite. Even better: throwing *all* finite lengths together at once still produces a countably infinite set!

> [!theorem] Theorem: The Set of All Finite Sequences in $\omega$ Is Countably Infinite
> Let $\omega^{<\omega} := \bigcup_{k \in \omega} \omega^k$ be the set of all finite sequences of natural numbers (where $\omega^0 = \{\emptyset\}$ contains the empty sequence). In $\mathsf{ZF}$, we have $\omega^{<\omega} \sim \omega$.

**Proof:** Clearly $\omega \preceq \omega^{<\omega}$ via the injection sending each $n \in \omega$ to the length-$1$ sequence $(n) = \{(0, n)\} \in \omega^1$.

For the reverse injection, recall from Chapter 5 (Euclid's Theorem) that the set $P \subseteq \omega$ of all prime numbers is unbounded in $\omega$. By our Lemma on subsets of $\omega$, there is a strictly increasing bijection $i \mapsto p_i$ from $\omega$ onto $P$ ($p_0 = 2, p_1 = 3, p_2 = 5, \dots$). Define $\Phi: \omega^{<\omega} \to \omega$ by setting $\Phi(\emptyset) := 1$ for the empty sequence $\emptyset \in \omega^0$, and for every $k \ge 1$ and $s = (a_0, a_1, \dots, a_{k-1}) \in \omega^k$,
$$
\Phi(s) := \prod_{i=0}^{k-1} p_i^{a_i + 1}.
$$
(Adding $1$ to every exponent is crucial: it prevents trailing zeros from vanishing, since $p_i^{0+1} = p_i$ still leaves a prime factor!)

We verify that $\Phi$ is injective. Suppose $\Phi(s) = \Phi(t)$ for $s = (a_0, \dots, a_{k-1}) \in \omega^k$ and $t = (b_0, \dots, b_{\ell-1}) \in \omega^\ell$. If $k = 0$, then $\Phi(t) = 1$; if $\ell \ge 1$, then $p_0 = 2$ would divide $\Phi(t) = 1$, impossible, so $\ell = 0$ and $s = \emptyset = t$. Suppose now that $k, \ell \ge 1$, and without loss of generality $k \le \ell$. If $k < \ell$, then $p_k$ appears in the product defining $\Phi(t)$ with exponent $b_k + 1 \ge 1$, so $p_k \mid \Phi(t) = \Phi(s) = \prod_{i=0}^{k-1} p_i^{a_i + 1}$; by Euclid's Lemma (Chapter 5), $p_k$ would have to divide $p_i$ for some $i < k$, impossible since $p_0 < \dots < p_{k-1} < p_k$ are distinct primes. Hence $k = \ell$. Then $\prod_{i=0}^{k-1} p_i^{a_i+1} = \prod_{i=0}^{k-1} p_i^{b_i+1}$, so uniqueness of prime factorization (FTA, Chapter 5) gives $a_i + 1 = b_i + 1$ for all $0 \le i < k$, whence $a_i = b_i$ by cancellation, i.e., $s = t$.

Thus $\omega^{<\omega} \preceq \omega$. By CSB, $\omega^{<\omega} \sim \omega$. $\blacksquare$

This prime-power encoding of finite sequences is no mere party trick: in Chapter 14, this exact mechanism will become the backbone of **Gödel numbering**, enabling arithmetic to encode and talk about its own formulas and proofs!

Finally, what about a *countable union* $\bigcup_{n \in \omega} A_n$ of countable sets? Here we must tread with the precision of a watchmaker, because there is a subtle and historically famous distinction between *indexed enumerations* and *mere countability*.

> [!theorem] Theorem: Countable Union of Enumerated Countable Sets (in $\mathsf{ZF}$)
> Suppose $\{A_n\}_{n \in \omega}$ is a family of sets together with a *given* sequence of functions $\{f_n\}_{n \in \omega}$ such that each $f_n: A_n \to \omega$ is injective. Then $\bigcup_{n \in \omega} A_n$ is countable.

**Proof:** Let $U := \bigcup_{n \in \omega} A_n$. For each $x \in U$, the set $\{n \in \omega \mid x \in A_n\}$ is nonempty, so by Well-Ordering of $\omega$ it has a least element $n(x) := \min\{n \in \omega \mid x \in A_n\}$. Define $F: U \to \omega \times \omega$ by
$$
F(x) := \big(n(x), \, f_{n(x)}(x)\big).
$$
Notice that $x \in A_{n(x)}$, so $f_{n(x)}(x)$ is well-defined. To check injectivity, suppose $F(x) = F(y)$. Then $n(x) = n(y) =: m$ and $f_m(x) = f_m(y)$. Because $f_m: A_m \to \omega$ is injective, $x = y$. Therefore $U \preceq \omega \times \omega \sim \omega$, proving that $U$ is countable. $\blacksquare$

> [!warning] Why General Countable Unions Need Countable Choice ($\mathsf{AC}_\omega$)
> Read the hypothesis of the theorem above again! We did *not* merely assume that each $A_n$ is countable ($\forall n \in \omega \; \exists f \, (f: A_n \to \omega \text{ is injective})$); we assumed that a *specific sequence* $\{f_n\}_{n \in \omega}$ of injections was already handed to us!
>
> What if you only know that for each $n \in \omega$, the set $\mathcal{E}_n := \{f \in \omega^{A_n} \mid f \text{ is injective}\}$ is nonempty? To extract a single sequence $\{f_n\}_{n \in \omega}$ with $f_n \in \mathcal{E}_n$ for every $n \in \omega$, you must make countably many simultaneous arbitrary choices—precisely the **Axiom of Countable Choice ($\mathsf{AC}_\omega$)** (studied in Section 6.5). This is not pedantry: Solomon Feferman and Azriel Lévy (1963) proved that in $\mathsf{ZF}$ without Choice, it is consistent that a countable union of countable sets is uncountable—even a countable union of two-element sets can fail to be countable! Under $\mathsf{AC}_\omega$ (and hence in $\mathsf{ZFC}$), however, every countable union of countable sets is unconditionally countable.

## Two Explicit Countability Constructions

In proving $\omega \times \omega \sim \omega$, we relied on CSB and prime powers to avoid writing an explicit bijection. For both arithmetic and later chapters (especially computability theory in Chapter 13), it is extraordinarily useful to have an *explicit* algebraic bijection $\pi: \omega \times \omega \to \omega$—the famous **Cantor Pairing Function**. Because we have not yet constructed fractions $\mathbb{Q}$, let us formulate it cleanly using only natural numbers!

> [!example] Example: The Cantor Pairing Function $\pi: \omega \times \omega \to \omega$
> 1. Show that for every $k \in \omega$, $2$ divides $k(k+1)$, so there is a unique natural number $T(k) \in \omega$ (the $k$-th **triangular number**) satisfying $2T(k) = k(k+1)$.
> 2. Define $\pi: \omega \times \omega \to \omega$ by $\pi(m, n) := T(m+n) + n$ (equivalently, $2\pi(m, n) = (m+n)(m+n+1) + 2n$). Prove directly in $\mathsf{ZF}$ that $\pi$ is a bijection.

**Solution:**
1. We verify by induction on $k \in \omega$ that $2 \mid k(k+1)$. For $k = 0$, $0 \cdot 1 = 0 = 2 \cdot 0$. Assuming $k(k+1) = 2q$, we compute
   $$
   (k+1)(k+2) = k(k+1) + 2(k+1) = 2q + 2(k+1) = 2(q + k + 1),
   $$
   so $2 \mid (k+1)(k+2)$. By multiplicative cancellation by $2$ in $\omega$, the quotient $T(k)$ with $2T(k) = k(k+1)$ is unique, and the exact same calculation shows
   $$
   T(0) = 0, \qquad T(k+1) = T(k) + k + 1 \quad \text{for all } k \in \omega.
   $$
   In particular, $T(k) < T(k+1)$ for every $k \in \omega$, so $T$ is strictly increasing on $\omega$.

2. Let us verify that $\pi(m, n) = T(m+n) + n$ is both injective and surjective. For any $(m, n) \in \omega \times \omega$, set $d := m + n$; then $0 \le n \le d$, so
   $$
   T(d) \le \pi(m, n) = T(d) + n \le T(d) + d < T(d) + d + 1 = T(d+1).
   $$
   - **Injectivity:** Suppose $\pi(m_1, n_1) = \pi(m_2, n_2)$, and write $d_1 := m_1 + n_1$ and $d_2 := m_2 + n_2$. If $d_1 < d_2$, then $d_1 + 1 \le d_2$, and monotonicity of $T$ yields
     $$
     \pi(m_1, n_1) < T(d_1 + 1) \le T(d_2) \le \pi(m_2, n_2),
     $$
     contradicting $\pi(m_1, n_1) = \pi(m_2, n_2)$. Symmetrically $d_2 < d_1$ is impossible, so $d_1 = d_2$. Then $T(d_1) + n_1 = T(d_1) + n_2$ implies $n_1 = n_2$ by additive cancellation, and $m_1 + n_1 = d_1 = d_2 = m_2 + n_2$ then implies $m_1 = m_2$. Thus $(m_1, n_1) = (m_2, n_2)$.
   - **Surjectivity:** Let $z \in \omega$. Observe that $2T(z+1) = (z+1)(z+2) \ge 2(z+1) > 2z$, so $T(z+1) > z$. Therefore $\{k \in \omega \mid T(k) > z\}$ is nonempty; let $k^*$ be its least element. Since $T(0) = 0 \le z$, we have $k^* \ge 1$, so write $k^* = d + 1$ for some $d \in \omega$. By minimality of $k^*$,
     $$
     T(d) \le z < T(d+1) = T(d) + d + 1.
     $$
     Because $T(d) \le z$, there exists a unique $n \in \omega$ with $T(d) + n = z$. Since $T(d) + n < T(d) + d + 1$, cancellation gives $n < d + 1$, i.e., $n \le d$. Hence there exists a unique $m \in \omega$ with $m + n = d$. Evaluating $\pi$ at $(m, n)$ yields
     $$
     \pi(m, n) = T(m+n) + n = T(d) + n = z.
     $$
   Therefore $\pi: \omega \times \omega \to \omega$ is a bijection. $\blacksquare$

Geometrically, $\pi$ sweeps through the grid $\omega \times \omega$ along finite diagonals $m + n = d$, enumerating $(0,0) \mapsto 0$, $(1,0) \mapsto 1$, $(0,1) \mapsto 2$, $(2,0) \mapsto 3$, $(1,1) \mapsto 4$, $(0,2) \mapsto 5$, and so on.

> [!figure] Figure Placeholder: Figure 6.3 - Diagonal Enumeration of $\omega \times \omega$ by the Cantor Pairing Function $\pi$
> *Lattice plot of $\omega \times \omega$ swept along color-coded anti-diagonals $m + n = d$, highlighting triangular starting values $T(d)$ and the diagonal offset formula $\pi(m, n) = T(m + n) + n$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch06 - Orders, Cardinality, and the Axiom of Choice/fig_6_3_cantor_pairing_grid/fig_6_3_cantor_pairing_grid.webp`

For our second worked example, we examine the family of all *finite* subsets of $\omega$—a sharp contrast to the full power set $\mathcal{P}(\omega)$, which Section 6.4 will prove is uncountable!

> [!example] Example: The Set of All Finite Subsets of $\omega$ Is Countably Infinite
> Let $\mathcal{P}_{\mathrm{fin}}(\omega) := \{S \subseteq \omega \mid S \text{ is finite}\}$. Prove in $\mathsf{ZF}$ that $\mathcal{P}_{\mathrm{fin}}(\omega) \sim \omega$.

**Solution:** First, the singleton map $n \mapsto \{n\}$ embeds $\omega$ injectively into $\mathcal{P}_{\mathrm{fin}}(\omega)$ (each $\{n\} \sim 1$ is finite), giving $\omega \preceq \mathcal{P}_{\mathrm{fin}}(\omega)$.

For the reverse injection, we map each finite subset $S \subseteq \omega$ to the strictly increasing finite sequence of its elements in $\omega^{<\omega}$. To make this 100% rigorous, we first verify by induction on $k \in \omega$ that every subset $S \subseteq \omega$ with $|S| = k$ is order-isomorphic to $(k, \le)$:
- For $k = 0$, $S = \emptyset = 0$, and $\emptyset: 0 \to \emptyset$ is an order isomorphism.
- Assume the claim holds for $k$, and let $S \subseteq \omega$ have $|S| = k + 1$. Since $S \neq \emptyset$, let $m := \min S$. By the Swap Lemma, $|S \setminus \{m\}| = k$, so by the inductive hypothesis there is an order isomorphism $e': (k, \le) \to (S \setminus \{m\}, \le)$. Define $e: k + 1 \to S$ by $e(0) := m$ and $e(i + 1) := e'(i)$ for $i < k$. Since $m < s$ for every $s \in S \setminus \{m\}$ and $e'$ is strictly increasing, $e$ is a strictly order-preserving bijection from $(k + 1, \le)$ onto $(S, \le)$, hence an order isomorphism.

By the **Rigidity Theorem for Well-Orders** (Section 6.1), for each $S \in \mathcal{P}_{\mathrm{fin}}(\omega)$ this order isomorphism $e_S: (|S|, \le) \to (S, \le)$ is *unique*. Note that $e_S \in \omega^{|S|} \subseteq \omega^{<\omega}$, so $S \mapsto e_S$ defines a function $\Theta: \mathcal{P}_{\mathrm{fin}}(\omega) \to \omega^{<\omega}$. Because $S = \mathrm{ran}(e_S)$, if $\Theta(S_1) = \Theta(S_2)$ then $S_1 = \mathrm{ran}(e_{S_1}) = \mathrm{ran}(e_{S_2}) = S_2$; thus $\Theta$ is injective!

Combining $\mathcal{P}_{\mathrm{fin}}(\omega) \preceq \omega^{<\omega} \sim \omega$ with $\omega \preceq \mathcal{P}_{\mathrm{fin}}(\omega)$ via the Cantor–Schröder–Bernstein Theorem yields $\mathcal{P}_{\mathrm{fin}}(\omega) \sim \omega$. $\blacksquare$

*(Remark: One can even write down an explicit bijection $\mathcal{P}_{\mathrm{fin}}(\omega) \to \omega$ directly via binary expansions, sending $S \mapsto \sum_{k \in S} 2^k$!)*

## 6.3 Exercises

### Problem 6.3.1: Closure Properties and Cardinality Formulas for Finite Sets

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that:
> 1. Every subset of a finite set is finite, and if $B \subseteq A$ with $A$ finite, then $|B| \le |A|$ (with equality iff $B = A$).
> 2. If $A$ and $B$ are finite sets, then $A \cup B$, $A \times B$, and $\mathcal{P}(A)$ are finite, satisfying:
>    - $|A \cup B| = |A| + |B|$ whenever $A \cap B = \emptyset$;
>    - $|A \times B| = |A| \cdot |B|$;
>    - $|\mathcal{P}(A)| = 2^{|A|}$.

### Problem 6.3.2: Algebra of Dedekind-Infinite and Dedekind-Finite Sets in $\mathsf{ZF}$

> [!abstract] Problem Statement
> Prove the following purely in $\mathsf{ZF}$ (without using the Axiom of Choice):
> 1. A set $A$ is Dedekind-infinite if and only if $A \sim A \cup \{x\}$ for any (equivalently, some) $x \notin A$.
> 2. If $A$ is Dedekind-infinite and $B$ is finite, then $A \cup B \sim A$ and $A \setminus B \sim A$.
> 3. If $A$ and $B$ are Dedekind-finite, then $A \cup B$ and $A \times B$ are Dedekind-finite.

### Problem 6.3.3: Countability of Finite-Support Sequences

> [!abstract] Problem Statement
> Define the set of **finite-support** (eventually zero) sequences of natural numbers by
> $$
> F_0 := \{f \in \omega^\omega \mid \{n \in \omega \mid f(n) \neq 0\} \text{ is finite}\}.
> $$
> Prove in $\mathsf{ZF}$ that $F_0 \sim \omega$ in two ways:
> 1. by showing $F_0 \preceq \omega^{<\omega}$ and applying CSB;
> 2. by constructing an explicit bijection $\Psi: F_0 \to \mathbb{N}^+$ directly from the Fundamental Theorem of Arithmetic (Chapter 5).

### Problem 6.3.4: Explicit Inverse of the Cantor Pairing Function

> [!abstract] Problem Statement
> Let $T(k)$ be the $k$-th triangular number ($2T(k) = k(k+1)$) and $\pi(m, n) = T(m+n) + n$ be the Cantor Pairing Function from Section 6.3.
> 1. Prove that for every $z \in \omega$, there is a unique $d \in \omega$ satisfying $d(d+1) \le 2z < (d+1)(d+2)$, and that the inverse bijection $\pi^{-1}(z) = (m, n)$ is given uniquely by the equations $T(d) + n = z$ and $m + n = d$.
> 2. Compute $\pi(4, 3)$ and $\pi^{-1}(100)$ explicitly, verifying your answer.

### Problem 6.3.5: Partitioning $\omega$ into Infinitely Many Infinite Pieces

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that there exists a family $\{A_n\}_{n \in \omega}$ of subsets of $\omega$ such that:
> 1. $A_n \sim \omega$ for every $n \in \omega$;
> 2. $A_m \cap A_n = \emptyset$ whenever $m \neq n$;
> 3. $\bigcup_{n \in \omega} A_n = \omega$.
>
> Give two distinct constructions: one using the Cantor Pairing Function $\pi$ and one using the prime factorization of positive integers (Chapter 5).

### Problem 6.3.6: Finite-to-One Maps from Linearly Ordered Sets

> [!abstract] Problem Statement
> Let $(A, \le)$ be a linearly ordered set, let $B$ be a countable set, and let $f: A \to B$ be a function such that for every $b \in B$, the fiber $f^{-1}[\{b\}]$ is finite. Prove in $\mathsf{ZF}$ (without using any form of the Axiom of Choice!) that $A$ is countable. Explain why the assumption that $A$ carries a linear order eliminates the need for Countable Choice.

---

# 6.4 Cantor's Theorem and the Diagonal Argument

Pause and take stock of what Section 6.3 just revealed: $\omega$, $\omega \times \omega$, $\omega^k$, $\omega^{<\omega}$, and $\mathcal{P}_{\mathrm{fin}}(\omega)$—every single infinite set we built out of finite combinations of natural numbers collapsed back to the *exact same size* as $\omega$! At this point, a skeptical reader could reasonably ask: **is there only one size of infinity?** Are all infinite sets secretly equinumerous with $\omega$?

In 1891, Georg Cantor answered with a resounding *no*, unveiling a four-line argument whose power reverberates across the entire edifice of modern mathematics and logic. Not only do uncountable sets exist—*every* set, no matter how colossally infinite, is strictly smaller than its own power set!

## Cantor's Theorem

> [!theorem] Theorem: Cantor's Theorem
> For every set $A$, we have $A \prec \mathcal{P}(A)$. More precisely:
> 1. $A \preceq \mathcal{P}(A)$; and
> 2. there is **no surjection** $f: A \twoheadrightarrow \mathcal{P}(A)$ (in particular, $A \not\sim \mathcal{P}(A)$).

**Proof:**
1. Define the singleton map $s: A \to \mathcal{P}(A)$ by $s(a) := \{a\}$ for all $a \in A$. If $s(a_1) = s(a_2)$, then $\{a_1\} = \{a_2\}$, whence $a_1 \in \{a_2\}$ and therefore $a_1 = a_2$. Thus $s$ is injective, proving $A \preceq \mathcal{P}(A)$.

2. Let $f: A \to \mathcal{P}(A)$ be an arbitrary function. By the Axiom Schema of Separation (Chapter 3), we may form the **diagonal subset** of $A$:
   $$
   D_f := \{a \in A \mid a \notin f(a)\}.
   $$
   Since $D_f \subseteq A$, we have $D_f \in \mathcal{P}(A)$. We claim that $D_f \notin \mathrm{ran}(f)$. Suppose for the sake of contradiction that $D_f \in \mathrm{ran}(f)$; then there exists some $c \in A$ such that $f(c) = D_f$. Now ask a single devastating question: **does $c$ belong to $D_f$?** By the defining condition of $D_f$ and the equality $f(c) = D_f$, we have
   $$
   c \in D_f \iff c \notin f(c) \iff c \notin D_f,
   $$
   a logical contradiction! Therefore $D_f \notin \mathrm{ran}(f)$, which shows that $f$ is not surjective. Since $f: A \to \mathcal{P}(A)$ was arbitrary, no surjection (and hence no bijection) from $A$ onto $\mathcal{P}(A)$ exists. Combining (1) and (2) gives $A \prec \mathcal{P}(A)$. $\blacksquare$

Check the degenerate edge case $A = \emptyset$ just to admire the proof's perfection: $\mathcal{P}(\emptyset) = \{\emptyset\}$, the empty function $s: \emptyset \to \{\emptyset\}$ is vacuously injective, and for the unique function $f: \emptyset \to \{\emptyset\}$, we have $D_f = \emptyset \in \mathcal{P}(\emptyset)$ while $\mathrm{ran}(f) = \emptyset$, so $D_f \notin \mathrm{ran}(f)$ without even entering the contradiction step!

## Consequences: Uncountable Sets and an Endless Hierarchy of Infinities

Cantor's Theorem transforms our picture of the infinite overnight. Look at its immediate corollaries.

> [!theorem] Corollary: Existence of Uncountable Sets
> The power set $\mathcal{P}(\omega)$ and the set of infinite binary sequences $\{0, 1\}^\omega$ are both uncountable; indeed, $\omega \prec \mathcal{P}(\omega) \sim \{0, 1\}^\omega$.

**Proof:** Taking $A = \omega$ in Cantor's Theorem gives $\omega \prec \mathcal{P}(\omega)$. Could $\mathcal{P}(\omega)$ be countable, i.e., $\mathcal{P}(\omega) \preceq \omega$? Together with $\omega \preceq \mathcal{P}(\omega)$, the Cantor–Schröder–Bernstein Theorem would force $\omega \sim \mathcal{P}(\omega)$, contradicting $\omega \prec \mathcal{P}(\omega)$! Thus $\mathcal{P}(\omega)$ is uncountable. Moreover, the characteristic-function map $\chi: \mathcal{P}(\omega) \to \{0, 1\}^\omega$ defined by
$$
\chi(S)(n) := \begin{cases} 1 & \text{if } n \in S, \\ 0 & \text{if } n \notin S \end{cases}
$$
is a bijection (its inverse sends $b \in \{0, 1\}^\omega$ to $\{n \in \omega \mid b(n) = 1\}$; cf. Problem 6.2.2). Hence $\mathcal{P}(\omega) \sim \{0, 1\}^\omega$, so $\{0, 1\}^\omega$ is likewise uncountable. $\blacksquare$

Even more dramatically, Cantor's Theorem means there is **no largest infinity**! Starting from $\omega$ and repeatedly taking power sets generates an unending ladder of strictly increasing infinite sizes:
$$
\omega \prec \mathcal{P}(\omega) \prec \mathcal{P}(\mathcal{P}(\omega)) \prec \mathcal{P}(\mathcal{P}(\mathcal{P}(\omega))) \prec \cdots
$$
And we also recover a completely new, cardinality-based proof of a landmark theorem from Chapter 3:

> [!theorem] Corollary: No Universal Set Exists
> In $\mathsf{ZF}$, there is no set $V$ containing every set as an element (nor even any set $V$ satisfying $\mathcal{P}(V) \subseteq V$).

**Proof:** Suppose a set $V$ existed with $\mathcal{P}(V) \subseteq V$ (which would certainly hold if every set belonged to $V$, since every subset of $V$ is a set). Then $\mathcal{P}(V) \preceq V$ via the inclusion map, while Cantor's Theorem gives $V \preceq \mathcal{P}(V)$. By CSB, $V \sim \mathcal{P}(V)$, contradicting Cantor's Theorem ($V \prec \mathcal{P}(V)$)! $\blacksquare$

Look closely at the diagonal set $D_f$ when $f$ tries to map $V$ onto $\mathcal{P}(V)$ via the identity on elements that are subsets: $D = \{x \in V \mid x \notin x\}$. That is literally **Russell's Paradox**! Cantor's diagonal argument and Russell's Paradox are not mere cousins—they are two faces of the *exact same self-referential engine*.

## The Universal Pattern of Diagonalization

> [!note] Theoretical Remark: One Engine Across Four Chapters
> Why did $D_f = \{a \in A \mid a \notin f(a)\}$ succeed with such ruthless efficiency? Strip away the set-theoretic syntax and view $\mathcal{P}(A)$ as the function space $\{0, 1\}^A$. A candidate surjection $F: A \to \{0, 1\}^A$ lists a family of binary functions—row $a$ is the function $F(a): A \to \{0, 1\}$, so entry $(a, b)$ of this $A \times A$ table is $F(a)(b) \in \{0, 1\}$.
>
> To build a function $d: A \to \{0, 1\}$ missing from every row of the table, we walk down the **diagonal** $(a, a)$ and apply a fixed-point-free twist $t: \{0, 1\} \to \{0, 1\}$ (namely negation, $t(0) = 1$ and $t(1) = 0$) to define
> $$
> d(a) := t\big(F(a)(a)\big).
> $$
> If $d$ appeared as row $c$, then evaluating at column $c$ would force $F(c)(c) = d(c) = t(F(c)(c))$—forcing the fixed-point-free map $t$ to have a fixed point!
>
> In 1969, F. William Lawvere noticed that turning this argument upside down yields a universal fixed-point principle (**Lawvere's Fixed-Point Theorem**, proved in our second worked example below): **whenever a surjection $F: A \twoheadrightarrow B^A$ exists, *every* map $t: B \to B$ must have a fixed point!** This single abstract mechanism powers four milestones of this textbook:
> 1. **Cantor's Theorem (here, Chapter 6):** $B = \{0, 1\}$, $t = \text{bit-flip}$ has no fixed point $\implies$ no surjection $A \twoheadrightarrow \{0, 1\}^A$.
> 2. **Uncountability of $\mathbb{R}$ (Chapter 10):** modifying the $n$-th digit of the $n$-th decimal expansion (or choosing nested subintervals avoiding $x_n$) shows no surjection $\omega \twoheadrightarrow \mathbb{R}$.
> 3. **Undecidability of the Halting Problem (Chapter 13):** feeding a program's code to itself and inverting its halting decision shows no computable function decides halting.
> 4. **Tarski's Undefinability of Truth and Gödel's Diagonal Lemma (Chapter 15):** applying the positive direction of Lawvere's engine to formal syntax produces genuine self-referential fixed points $\theta \leftrightarrow \psi(\overline{\ulcorner \theta \urcorner})$, where taking $\psi = \neg\mathrm{Prov}_T$ yields Gödel's First Incompleteness Theorem!

Let us make both the concrete binary diagonalization table and Lawvere's Theorem completely tangible through two worked examples.

> [!example] Example: Executing Cantor's Binary Diagonalization on $\{0, 1\}^\omega$
> Without appealing to $\mathcal{P}(\omega)$, give a direct diagonalization proof that $\{0, 1\}^\omega$ is uncountable, and illustrate the construction explicitly on a sample sequence $F(0), F(1), F(2), F(3), \dots$ of infinite binary sequences.

**Solution:** Since $\{0, 1\}^\omega$ is nonempty, by our Characterization of Countable Sets (Section 6.3), $\{0, 1\}^\omega$ is countable if and only if there exists a surjection $F: \omega \twoheadrightarrow \{0, 1\}^\omega$. Let $F: \omega \to \{0, 1\}^\omega$ be *any* function. For each $n \in \omega$, $F(n)$ is an infinite binary sequence $(F(n)(0), F(n)(1), F(n)(2), \dots)$.

Define a new sequence $d \in \{0, 1\}^\omega$ by flipping the $n$-th entry of the $n$-th sequence $F(n)$:
$$
d(n) := \begin{cases} 1 & \text{if } F(n)(n) = 0, \\ 0 & \text{if } F(n)(n) = 1. \end{cases}
$$
Clearly $d: \omega \to \{0, 1\}$ is a well-defined member of $\{0, 1\}^\omega$. For every $n \in \omega$, we have $d(n) \neq F(n)(n)$, so the two functions $d$ and $F(n)$ disagree at input $n$; hence $d \neq F(n)$ for all $n \in \omega$. Therefore $d \notin \mathrm{ran}(F)$, proving that $F$ is not surjective. Since $F$ was arbitrary, $\{0, 1\}^\omega$ is uncountable.

To visualize the mechanism concretely, suppose the first four rows of $F$ begin as shown in the table below, with the diagonal entries $F(n)(n)$ highlighted in bold:

| Row $n$ | Col $0$ | Col $1$ | Col $2$ | Col $3$ | $\cdots$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $F(0)$ | **0** | $1$ | $1$ | $0$ | $\cdots$ |
| $F(1)$ | $1$ | **1** | $0$ | $1$ | $\cdots$ |
| $F(2)$ | $0$ | $0$ | **0** | $1$ | $\cdots$ |
| $F(3)$ | $1$ | $0$ | $1$ | **1** | $\cdots$ |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\ddots$ |

Reading down the bold diagonal yields $(0, 1, 0, 1, \dots)$, and flipping every bit produces $d = (1, 0, 1, 0, \dots)$. By design, $d$ differs from $F(0)$ at column $0$, from $F(1)$ at column $1$, from $F(2)$ at column $2$, from $F(3)$ at column $3$, and in general from $F(n)$ at column $n$—guaranteeing $d$ can never appear anywhere on the list. $\blacksquare$

> [!figure] Figure Placeholder: Figure 6.4 - Cantor's Binary Diagonalization on $\{0, 1\}^\omega$
> *Animated $4 \times 4$ matrix illustrating an arbitrary sequence list $F : \omega \to \{0, 1\}^\omega$, flipping each diagonal bit $d(n) := t(F(n)(n))$ to verify $d \neq F(n)$ for every $n$ and conclude $d \notin \operatorname{ran}(F)$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch06 - Orders, Cardinality, and the Axiom of Choice/fig_6_4_cantor_binary_diagonalization/fig_6_4_cantor_binary_diagonalization.webm`

> [!example] Example: Lawvere's Fixed-Point Theorem and Cantor's Theorem as a Corollary
> Let $A$ and $B$ be sets. Prove **Lawvere's Fixed-Point Theorem**: if there exists a surjection $F: A \twoheadrightarrow B^A$, then every function $t: B \to B$ has a fixed point (an element $b \in B$ with $t(b) = b$). Then deduce Cantor's Theorem in three lines as an immediate corollary.

**Solution:** Assume $F: A \twoheadrightarrow B^A$ is surjective, and let $t: B \to B$ be any function. Define a function $g: A \to B$ by
$$
g(a) := t\big(F(a)(a)\big) \quad \text{for all } a \in A.
$$
Since $g \in B^A$ and $F: A \to B^A$ is surjective, there exists an element $c \in A$ such that $F(c) = g$. Evaluating both functions $F(c)$ and $g$ at the input $c \in A$ gives
$$
F(c)(c) = g(c) = t\big(F(c)(c)\big).
$$
Setting $b := F(c)(c) \in B$, we have $t(b) = b$, so $b$ is a fixed point of $t$.

Now deduce Cantor's Theorem: take $B := \{0, 1\}$ and define $t: \{0, 1\} \to \{0, 1\}$ by $t(0) := 1$ and $t(1) := 0$. Clearly $t$ has no fixed point in $\{0, 1\}$. By the contrapositive of Lawvere's Fixed-Point Theorem, no surjection $F: A \twoheadrightarrow \{0, 1\}^A$ can exist. Since $\mathcal{P}(A) \sim \{0, 1\}^A$ via characteristic functions, no surjection $A \twoheadrightarrow \mathcal{P}(A)$ can exist either; combined with the singleton injection $a \mapsto \{a\}$, this proves $A \prec \mathcal{P}(A)$. $\blacksquare$

## 6.4 Exercises

### Problem 6.4.1: Equinumerosity of Function Spaces over $\omega$

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that $\mathcal{P}(\omega) \sim \{0, 1\}^\omega \sim \omega^\omega$. More generally, prove in $\mathsf{ZF}$ that for any set $B$ satisfying $\{0, 1\} \preceq B \preceq \omega$, we have $B^\omega \sim \mathcal{P}(\omega)$.

### Problem 6.4.2: Strict Dominance of Self-Function Spaces ($A \prec A^A$)

> [!abstract] Problem Statement
> 1. Prove in $\mathsf{ZF}$ that if $A$ is any set containing at least two distinct elements, then $A \prec A^A$.
> 2. Determine explicitly whether $A \prec A^A$, $A \sim A^A$, or $A^A \prec A$ when $|A| = 0$ and when $|A| = 1$.

### Problem 6.4.3: The Uncountability and Size of $\mathrm{Sym}(\omega)$

> [!abstract] Problem Statement
> Let $\mathrm{Sym}(\omega)$ denote the set of all bijections $f: \omega \to \omega$ (the **symmetric group** on $\omega$). Prove in $\mathsf{ZF}$ that $\mathrm{Sym}(\omega) \sim \mathcal{P}(\omega)$, and conclude that $\mathrm{Sym}(\omega)$ is uncountable.

### Problem 6.4.4: Cantor's Theorem and Russell's Paradox

> [!abstract] Problem Statement
> Suppose for contradiction that there exists a universal set $V$ satisfying $\forall x \, (x \in V)$.
> 1. Construct an explicit surjection $f: V \twoheadrightarrow \mathcal{P}(V)$ (for instance, using the identity on elements of $\mathcal{P}(V)$).
> 2. Compute the Cantor diagonal set $D_f = \{x \in V \mid x \notin f(x)\}$ explicitly for your surjection, and show how it directly yields the Russell set $R = \{x \in V \mid x \notin x\}$ and the resulting contradiction.

### Problem 6.4.5: Nonexistence of a Set of Representatives for All Cardinalities

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that there is no set $U$ with the property that for every set $X$, there exists some $Y \in U$ such that $X \sim Y$.

### Problem 6.4.6: Absorbing $\omega$ into $\mathcal{P}(\omega)$ and Higher Exponentials

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ (using CSB and results from Sections 6.2–6.4, without the Axiom of Choice) that:
> 1. $\omega \times \mathcal{P}(\omega) \sim \mathcal{P}(\omega)$;
> 2. $\omega^{\mathcal{P}(\omega)} \sim \mathcal{P}(\mathcal{P}(\omega))$.

---

# 6.5 The Axiom of Choice and Its Equivalents

Every single theorem we have proved so far in this book—from the construction of $\omega$ to the Rigidity of Well-Orders, CSB, the Pigeonhole Principle, and Cantor's Theorem—rests solely on the nine axioms of $\mathsf{ZF}$. Yet throughout Sections 6.1 through 6.3, we kept running into an invisible wall:
- Can every infinite set be shown to contain a copy of $\omega$?
- Is every countable union of countable sets necessarily countable?
- Does every surjection $f: A \twoheadrightarrow B$ possess a right inverse?
- Are any two sets $A$ and $B$ comparable in cardinality ($A \preceq B$ or $B \preceq A$)?
- Can *every* set—even $\mathcal{P}(\omega)$—be well-ordered?

None of these statements can be proved in $\mathsf{ZF}$ alone! Each requires making *infinitely many simultaneous arbitrary choices* without an explicit rule specifying which element to pick. In this final section of Chapter 6, we introduce the tenth axiom of $\mathsf{ZFC}$—the **Axiom of Choice**—and prove one of the most celebrated equivalence theorems in mathematics: in $\mathsf{ZF}$, the Axiom of Choice, Zorn's Lemma, and Zermelo's Well-Ordering Theorem are all logically identical!

## Why Choice Is Qualitatively Different

Look back at the existence axioms of $\mathsf{ZF}$ (Chapter 3): Empty Set, Pairing, Union, Power Set, Separation, Replacement, and Infinity. Every single one of them asserts the existence of a **uniquely determined** set—Extensionality pins down its exact members. Even when you have a single nonempty set $A$, first-order logic lets you instantiate one element $a \in A$, and by finite induction you can simultaneously pick one element from each member of any *finite* family $\{A_1, \dots, A_n\}$ of nonempty sets.

Now suppose $\mathcal{F}$ is an *infinite* family of nonempty sets. Bertrand Russell captured the subtle obstacle with an unforgettable image: imagine infinitely many pairs of **shoes**, versus infinitely many pairs of **socks**. To select one shoe from every pair, you need no new axiom—you have a completely uniform defining rule ("from each pair, pick the *left* shoe"), and Separation builds the set of chosen shoes directly inside $\mathsf{ZF}$. By contrast, the two socks in a pair are structurally indistinguishable: there is no formula distinguishing one sock from the other! Asserting that a function selecting one element from every set in $\mathcal{F}$ nevertheless *exists*—without providing a formula to construct it—is a purely non-constructive existence postulate.

> [!abstract] Definition: Axiom of Choice ($\mathsf{AC}$)
> For every family $\mathcal{F}$ of nonempty sets (that is, $\emptyset \notin \mathcal{F}$), there exists a **choice function** $g: \mathcal{F} \to \bigcup \mathcal{F}$ such that
> $$
> g(A) \in A \quad \text{for all } A \in \mathcal{F}.
> $$
> The axiom system $\mathsf{ZF}$ together with $\mathsf{AC}$ is denoted $\mathsf{ZFC}$.

Before stating the two great order-theoretic equivalents of $\mathsf{AC}$, let us record an immediate reformulation in terms of arbitrary Cartesian products. Given any index set $I$ and any indexed family $\{A_i\}_{i \in I}$ of sets (formally, a function $i \mapsto A_i$ with domain $I$), its **general Cartesian product** is the set of all functions selecting one coordinate from each factor:
$$
\prod_{i \in I} A_i := \left\{f: I \to \bigcup_{i \in I} A_i \;\middle|\; \forall i \in I \; (f(i) \in A_i)\right\},
$$
which is a set in $\mathsf{ZF}$ by Replacement, Union, Power Set, and Separation.

> [!theorem] Proposition: Cartesian-Product Formulation of $\mathsf{AC}$
> In $\mathsf{ZF}$, the Axiom of Choice is equivalent to the statement: *for every index set $I$ and every indexed family $\{A_i\}_{i \in I}$ of nonempty sets, the Cartesian product $\prod_{i \in I} A_i$ is nonempty.*

**Proof:** Assume $\mathsf{AC}$, and let $\{A_i\}_{i \in I}$ be a family of nonempty sets. By Replacement, $\mathcal{F} := \{A_i \mid i \in I\}$ is a set of nonempty sets, so $\mathsf{AC}$ yields a choice function $g: \mathcal{F} \to \bigcup \mathcal{F}$ with $g(A_i) \in A_i$ for all $i \in I$. Defining $f(i) := g(A_i)$ for $i \in I$ produces an element $f \in \prod_{i \in I} A_i$.

Conversely, assume every Cartesian product of nonempty sets is nonempty, and let $\mathcal{F}$ be a family of nonempty sets. Set $I := \mathcal{F}$ and $A_X := X$ for each $X \in \mathcal{F}$. Any element $g \in \prod_{X \in \mathcal{F}} X$ satisfies $g: \mathcal{F} \to \bigcup \mathcal{F}$ and $g(X) \in X$ for all $X \in \mathcal{F}$, so $g$ is a choice function for $\mathcal{F}$. $\blacksquare$

## Zorn's Lemma and Zermelo's Well-Ordering Theorem

Two other principles appear constantly across algebra, topology, analysis, and set theory—at first glance looking completely different from $\mathsf{AC}$!

> [!abstract] Definition: Zorn's Lemma ($\mathsf{ZL}$) and Well-Ordering Theorem ($\mathsf{WO}$)
> - **Zorn's Lemma ($\mathsf{ZL}$):** Let $(P, \le)$ be a partially ordered set in which every chain $C \subseteq P$ has an upper bound in $P$. Then $(P, \le)$ possesses at least one maximal element. *(Note: Since $\emptyset$ is a chain in $P$, saying that every chain—including $\emptyset$—has an upper bound in $P$ automatically implies $P \neq \emptyset$. Equivalently, $\mathsf{ZL}$ states that every nonempty poset in which every nonempty chain has an upper bound possesses a maximal element.)*
> - **Zermelo's Well-Ordering Theorem ($\mathsf{WO}$):** Every set $X$ can be well-ordered; that is, there exists a binary relation $\le$ on $X$ such that $(X, \le)$ is a well-ordered set.

Wait a moment and feel the shock of $(\mathsf{WO})$! Take the uncountable set $\mathcal{P}(\omega)$ (or, once constructed in Chapter 10, the real line $\mathbb{R}$). Nobody on earth has ever written down an explicit well-order on $\mathcal{P}(\omega)$—the usual subset order isn't even linear, and the standard linear order on $\mathbb{R}$ is wildly non-well-ordered (open intervals like $(0, 1)$ have no least element!). Yet Zermelo shocked the mathematical world in 1904 by proving that $\mathsf{AC}$ forces *every* set to admit a well-order! And even more astonishingly, the three principles $\mathsf{AC}$, $\mathsf{ZL}$, and $\mathsf{WO}$ are mutually equivalent over pure $\mathsf{ZF}$.

## The Main Equivalence Theorem

Let us prove the full cycle $(\mathsf{WO}) \implies (\mathsf{AC}) \implies (\mathsf{ZL}) \implies (\mathsf{WO})$ completely rigorously inside $\mathsf{ZF}$—without invoking ordinals or transfinite recursion from Chapter 7, so there is zero circularity!

> [!theorem] Theorem: Equivalence of $\mathsf{AC}$, $\mathsf{ZL}$, and $\mathsf{WO}$ in $\mathsf{ZF}$
> Over the axioms of $\mathsf{ZF}$, the following three statements are equivalent:
> 1. The **Axiom of Choice** ($\mathsf{AC}$).
> 2. **Zorn's Lemma** ($\mathsf{ZL}$).
> 3. **Zermelo's Well-Ordering Theorem** ($\mathsf{WO}$).

**Proof:** We prove the three implications $(\mathsf{WO}) \implies (\mathsf{AC})$, $(\mathsf{ZL}) \implies (\mathsf{WO})$, and $(\mathsf{AC}) \implies (\mathsf{ZL})$ in turn.

### Part 1: $(\mathsf{WO}) \implies (\mathsf{AC})$

Let $\mathcal{F}$ be a family of nonempty sets, and set $U := \bigcup \mathcal{F}$. By $(\mathsf{WO})$, there exists a binary relation $\le$ on $U$ such that $(U, \le)$ is well-ordered. Every $A \in \mathcal{F}$ is a nonempty subset of $U$, so it possesses a unique least element $\min_{\le}(A) \in A$. Define $g: \mathcal{F} \to U$ by $g(A) := \min_{\le}(A)$. Then $g(A) \in A$ for all $A \in \mathcal{F}$, so $g$ is a choice function for $\mathcal{F}$.

### Part 2: $(\mathsf{ZL}) \implies (\mathsf{WO})$

Let $X$ be an arbitrary set. We want to build a well-order on all of $X$ by taking a maximal well-ordered subset of $X$ via Zorn's Lemma. Define $\mathcal{W}$ to be the set of all pairs $(Y, R)$ such that $Y \subseteq X$ and $R \subseteq Y \times Y$ is a well-order on $Y$. (Note that $\mathcal{W}$ is a legitimate set in $\mathsf{ZF}$ by applying Separation to $\mathcal{P}(X) \times \mathcal{P}(X \times X)$.)

Now comes the single most important design decision in the proof: **how should we partially order $\mathcal{W}$?** A tempting mistake is to set $(Y_1, \le_1) \le (Y_2, \le_2)$ whenever $Y_1 \subseteq Y_2$ and ${\le_1} = {\le_2} \cap (Y_1 \times Y_1)$. That fails catastrophically, because an ascending chain of well-orders could keep inserting new elements strictly *below* existing ones, producing a union with an infinite descending sequence! Instead, we order $\mathcal{W}$ by **end-extension**: declare
$$
(Y_1, \le_1) \sqsubseteq (Y_2, \le_2) :\iff Y_1 \subseteq Y_2, \;\; {\le_1} = {\le_2} \cap (Y_1 \times Y_1), \;\; \text{and } Y_1 \text{ is an initial segment of } (Y_2, \le_2).
$$
In plain language, $(Y_2, \le_2)$ extends $(Y_1, \le_1)$ strictly *at the top*: every newly added element of $Y_2 \setminus Y_1$ must sit strictly above every element of $Y_1$.

Let us verify the hypotheses of Zorn's Lemma for $(\mathcal{W}, \sqsubseteq)$ carefully:

1. **$(\mathcal{W}, \sqsubseteq)$ is a poset:**
   - *Reflexivity:* Clearly $(Y, \le_Y) \sqsubseteq (Y, \le_Y)$.
   - *Antisymmetry:* If $(Y_1, \le_1) \sqsubseteq (Y_2, \le_2)$ and $(Y_2, \le_2) \sqsubseteq (Y_1, \le_1)$, then $Y_1 \subseteq Y_2 \subseteq Y_1$ gives $Y_1 = Y_2$, and ${\le_1} = {\le_2} \cap (Y_1 \times Y_1) = {\le_2}$.
   - *Transitivity:* Suppose $(Y_1, \le_1) \sqsubseteq (Y_2, \le_2) \sqsubseteq (Y_3, \le_3)$. Then $Y_1 \subseteq Y_2 \subseteq Y_3$ and
     $$
     {\le_1} = {\le_2} \cap (Y_1 \times Y_1) = \big({\le_3} \cap (Y_2 \times Y_2)\big) \cap (Y_1 \times Y_1) = {\le_3} \cap (Y_1 \times Y_1).
     $$
     For the initial-segment condition, if $y \in Y_1$ and $z \in Y_3$ satisfy $z \le_3 y$, then since $y \in Y_2$ and $Y_2$ is an initial segment of $(Y_3, \le_3)$, we obtain $z \in Y_2$ and hence $z \le_2 y$; since $y \in Y_1$ and $Y_1$ is an initial segment of $(Y_2, \le_2)$, we obtain $z \in Y_1$. Thus $(Y_1, \le_1) \sqsubseteq (Y_3, \le_3)$.

2. **Every chain $\mathcal{C} \subseteq \mathcal{W}$ has an upper bound in $\mathcal{W}$:**
   If $\mathcal{C} = \emptyset$, then $(\emptyset, \emptyset) \in \mathcal{W}$ is an upper bound. Otherwise, let $\mathcal{C} \subseteq \mathcal{W}$ be a nonempty chain, and set
   $$
   Y^* := \bigcup_{(Y, \le_Y) \in \mathcal{C}} Y, \qquad {\le^*} := \bigcup_{(Y, \le_Y) \in \mathcal{C}} {\le_Y} \subseteq Y^* \times Y^*.
   $$
   We check first that $(Y^*, \le^*)$ is a partial order:
   - *Reflexivity:* Every $x \in Y^*$ belongs to some $Y$ with $(Y, \le_Y) \in \mathcal{C}$, so $(x, x) \in {\le_Y} \subseteq {\le^*}$.
   - *Antisymmetry and Transitivity:* Given $(x, y) \in {\le^*}$ and $(u, v) \in {\le^*}$, there exist $(Y_1, \le_1), (Y_2, \le_2) \in \mathcal{C}$ with $(x, y) \in {\le_1}$ and $(u, v) \in {\le_2}$. Because $\mathcal{C}$ is a chain, one extends the other—say $(Y_1, \le_1) \sqsubseteq (Y_2, \le_2)$—so both pairs lie in the single well-order $\le_2$! Taking $(u, v) = (y, x)$ gives $x = y$ by antisymmetry of $\le_2$; taking $u = y$ gives $(x, v) \in {\le_2} \subseteq {\le^*}$ by transitivity of $\le_2$.

   Next, we check that for every $(Y, \le_Y) \in \mathcal{C}$, we have ${\le_Y} = {\le^*} \cap (Y \times Y)$ and $Y$ is an initial segment of $(Y^*, \le^*)$:
   - Clearly ${\le_Y} \subseteq {\le^*} \cap (Y \times Y)$. Conversely, if $x, y \in Y$ and $(x, y) \in {\le^*}$, then $(x, y) \in {\le_Z}$ for some $(Z, \le_Z) \in \mathcal{C}$. Since $\mathcal{C}$ is a chain, either $(Y, \le_Y) \sqsubseteq (Z, \le_Z)$ (so ${\le_Y} = {\le_Z} \cap (Y \times Y)$ gives $(x, y) \in {\le_Y}$) or $(Z, \le_Z) \sqsubseteq (Y, \le_Y)$ (so ${\le_Z} \subseteq {\le_Y}$ gives $(x, y) \in {\le_Y}$).
   - If $y \in Y$ and $z \in Y^*$ satisfy $z \le^* y$, then $(z, y) \in {\le_Z}$ for some $(Z, \le_Z) \in \mathcal{C}$. If $(Z, \le_Z) \sqsubseteq (Y, \le_Y)$, then $z \in Z \subseteq Y$; if $(Y, \le_Y) \sqsubseteq (Z, \le_Z)$, then since $Y$ is an initial segment of $(Z, \le_Z)$ and $z \le_Z y \in Y$, we again obtain $z \in Y$.

   Now comes the crucial check: **$(Y^*, \le^*)$ is well-ordered!** Let $S \subseteq Y^*$ be nonempty. Pick any element $s_0 \in S$; then $s_0 \in Y_0$ for some $(Y_0, \le_0) \in \mathcal{C}$. Hence $S \cap Y_0$ is a nonempty subset of the well-ordered set $(Y_0, \le_0)$, so it possesses a least element $m \in S \cap Y_0$ with respect to $\le_0$. We claim that $m$ is the least element of all of $S$ under $\le^*$! Let $x \in S$ be arbitrary.
   - If $x \in Y_0$, then $x \in S \cap Y_0$, so $m \le_0 x$, hence $m \le^* x$.
   - If $x \notin Y_0$, choose $(Y_1, \le_1) \in \mathcal{C}$ with $x \in Y_1$. Because $x \in Y_1 \setminus Y_0$, we cannot have $(Y_1, \le_1) \sqsubseteq (Y_0, \le_0)$; since $\mathcal{C}$ is a chain, we must have $(Y_0, \le_0) \sqsubseteq (Y_1, \le_1)$. Now $m, x \in Y_1$, which is linearly ordered by $\le_1$. Could $x \le_1 m$? Since $m \in Y_0$ and $Y_0$ is an initial segment of $(Y_1, \le_1)$, $x \le_1 m$ would force $x \in Y_0$, a contradiction! Therefore $m <_1 x$, whence $m \le^* x$.

   Thus $(Y^*, \le^*) \in \mathcal{W}$, and by what we proved above, $(Y, \le_Y) \sqsubseteq (Y^*, \le^*)$ for every $(Y, \le_Y) \in \mathcal{C}$.

3. **Maximality forces $M = X$:**
   By Zorn's Lemma, $(\mathcal{W}, \sqsubseteq)$ possesses a maximal element $(M, \le_M)$. Suppose for contradiction that $M \neq X$, and fix one element $x_0 \in X \setminus M$. Form $M' := M \cup \{x_0\}$ and place $x_0$ strictly at the top of $M$ by defining
   $$
   {\le'} := {\le_M} \cup \{(y, x_0) \mid y \in M'\}.
   $$
   It is immediate that $(M', \le')$ is a partial order extending $\le_M$ with ${\le_M} = {\le'} \cap (M \times M)$, and that $M$ is an initial segment of $(M', \le')$ (no element $y \in M$ satisfies $x_0 \le' y$). Moreover, $(M', \le')$ is well-ordered: for any nonempty $S \subseteq M'$, if $S \cap M \neq \emptyset$ then the $\le_M$-least element of $S \cap M$ precedes every element of $S \cap M$ as well as $x_0$, so it is the $\le'$-least element of $S$; if $S \cap M = \emptyset$, then $S = \{x_0\}$ has least element $x_0$. Thus $(M', \le') \in \mathcal{W}$ with $(M, \le_M) \sqsubseteq (M', \le')$ and $(M, \le_M) \neq (M', \le')$, contradicting the maximality of $(M, \le_M)$! Therefore $M = X$, so $\le_M$ well-orders $X$.

### Part 3: $(\mathsf{AC}) \implies (\mathsf{ZL})$

We give the self-contained, elementary proof via **conforming well-ordered chains** (due to Bourbaki–Witt, Weston, and Lewin), which builds a maximal well-ordered chain directly inside the poset without requiring ordinals.

Let $(P, \le)$ be a poset in which every chain has an upper bound in $P$. Suppose for the sake of contradiction that $(P, \le)$ has **no maximal element**. Let $\mathcal{K} \subseteq \mathcal{P}(P)$ be the set of all chains in $(P, \le)$. For each chain $C \in \mathcal{K}$, define its set of *strict upper bounds* in $P$:
$$
U(C) := \{x \in P \mid \forall c \in C \; (c < x)\}.
$$
We first verify that $U(C) \neq \emptyset$ for every chain $C \in \mathcal{K}$. By hypothesis, $C$ has an upper bound $u \in P$. Because $(P, \le)$ has no maximal element, $u$ is not maximal, so there exists $x \in P$ with $u < x$. For every $c \in C$, we have $c \le u < x$, hence $c < x$ by transitivity; thus $x \in U(C)$.

Applying the **Axiom of Choice** (in its Cartesian-product form) to the family $\{U(C)\}_{C \in \mathcal{K}}$ of nonempty sets yields a function $f: \mathcal{K} \to P$ such that
$$
f(C) \in U(C) \quad \text{for every chain } C \in \mathcal{K}.
$$
Intuitively, $f$ acts as an unstoppable engine that pushes any chain $C$ strictly upward by appending the chosen element $f(C)$.

We call a subset $A \subseteq P$ a **conforming chain** if:
1. $(A, \le)$ (with the order inherited from $P$) is **well-ordered** (in particular, $A$ and every strict initial segment $I_a^A = \{x \in A \mid x < a\}$ are chains in $P$); and
2. for every $a \in A$, we have $a = f(I_a^A)$.

Let $\mathcal{G} \subseteq \mathcal{P}(P)$ be the set of all conforming chains in $P$ (notice that $\emptyset \in \mathcal{G}$ vacuously, and $\{f(\emptyset)\} \in \mathcal{G}$). We establish three claims about $\mathcal{G}$.

- **Claim 1 (One-Step Extension):** *If $A \in \mathcal{G}$, then $A' := A \cup \{f(A)\} \in \mathcal{G}$.*
  Since $f(A) \in U(A)$, every $a \in A$ satisfies $a < f(A)$; in particular $f(A) \notin A$. Every nonempty $S \subseteq A'$ has a least element: if $S \cap A \neq \emptyset$, its least element in $A$ precedes all elements of $S \cap A$ and also precedes $f(A)$; if $S \cap A = \emptyset$, then $S = \{f(A)\}$ has least element $f(A)$. Thus $(A', \le)$ is well-ordered. To verify condition (2): for any $x \in A$, since $f(A) > x$, we have $I_x^{A'} = I_x^A$, so $f(I_x^{A'}) = f(I_x^A) = x$; and for $x = f(A)$, since every $a \in A$ satisfies $a < f(A)$ and $f(A) \not< f(A)$, we have $I_{f(A)}^{A'} = A$, so $f(I_{f(A)}^{A'}) = f(A) = x$. Hence $A' \in \mathcal{G}$.

- **Claim 2 (Comparability of Conforming Chains):** *If $A, B \in \mathcal{G}$, then either $A$ is an initial segment of $B$ or $B$ is an initial segment of $A$.*
  Define the set of elements where $A$ and $B$ have identical strict initial segments:
  $$
  C := \{x \in A \cap B \mid I_x^A = I_x^B\}.
  $$
  We check first that $C$ is an initial segment of *both* $A$ and $B$. Suppose $x \in C$ and $y \in A$ with $y < x$. Then $y \in I_x^A = I_x^B \subseteq B$, so $y \in A \cap B$. Moreover, for any $z \in A$, if $z < y$ then $z < x$ by transitivity, so $z \in I_x^A = I_x^B \subseteq B$, whence $z \in I_y^B$; symmetrically, every $z \in I_y^B$ satisfies $z < y < x$, so $z \in I_x^B = I_x^A \subseteq A$, whence $z \in I_y^A$. Therefore $I_y^A = I_y^B$, proving $y \in C$! By exact symmetry between $A$ and $B$, $C$ is also an initial segment of $B$.

  Now suppose for contradiction that $C \subsetneq A$ **and** $C \subsetneq B$. Because $A$ and $B$ are well-ordered, our Classification of Proper Initial Segments (Section 6.1) guarantees that $C = I_a^A$ and $C = I_b^B$, where $a := \min(A \setminus C)$ and $b := \min(B \setminus C)$. Because $A, B \in \mathcal{G}$, condition (2) immediately yields
  $$
  a = f(I_a^A) = f(C) = f(I_b^B) = b.
  $$
  Hence $a = b \in A \cap B$, and $I_a^A = C = I_b^B = I_a^B$. By definition of $C$, this forces $a \in C$, contradicting $a \in A \setminus C$! Therefore either $C = A$ (so $A$ is an initial segment of $B$) or $C = B$ (so $B$ is an initial segment of $A$).

- **Claim 3 (The Union of All Conforming Chains Is Conforming):** *Set $W := \bigcup \mathcal{G} = \bigcup_{A \in \mathcal{G}} A$. Then $W \in \mathcal{G}$.*
  First, observe that every $A \in \mathcal{G}$ is an initial segment of $W$: if $a \in A$ and $w \in W$ with $w \le a$, pick $B \in \mathcal{G}$ containing $w$. By Claim 2, either $B \subseteq A$ (so $w \in A$), or $A$ is an initial segment of $B$ (in which case $w \in B$, $a \in A$, and $w \le a$ forces $w \in A$).

  Second, $(W, \le)$ is well-ordered: let $S \subseteq W$ be nonempty, pick $s_0 \in S$, and pick $A_0 \in \mathcal{G}$ with $s_0 \in A_0$. Then $S \cap A_0$ is a nonempty subset of the well-ordered set $A_0$, so it has a least element $m \in S \cap A_0$. For any $x \in S$, pick $B \in \mathcal{G}$ with $x \in B$. By Claim 2: if $B \subseteq A_0$, then $x \in S \cap A_0$ so $m \le x$; if $A_0$ is an initial segment of $B$, then $m, x \in B$ (which is linearly ordered), and if $x \le m$ then initial-segment closure would put $x \in A_0$ (whence $m \le x$ and $x = m$), while otherwise $m < x$. Thus $m \le x$ for all $x \in S$.

  Third, for every $w \in W$, choose $A \in \mathcal{G}$ with $w \in A$. Because $A$ is an initial segment of $W$, every $x \in W$ with $x < w$ lies in $A$, so $I_w^W = I_w^A$. Since $A \in \mathcal{G}$, we conclude $w = f(I_w^A) = f(I_w^W)$. Therefore $W \in \mathcal{G}$.

**Final contradiction:** Because $W \in \mathcal{G}$, Claim 1 gives $W \cup \{f(W)\} \in \mathcal{G}$. By definition of $W = \bigcup \mathcal{G}$, this forces $f(W) \in W$. Yet $f(W) \in U(W)$ means $x < f(W)$ for every $x \in W$; taking $x = f(W)$ yields $f(W) < f(W)$, contradicting irreflexivity of $<$! This contradiction refutes our assumption that $(P, \le)$ had no maximal element. Therefore $(P, \le)$ possesses a maximal element, completing the proof of $(\mathsf{AC}) \implies (\mathsf{ZL})$ and establishing the full equivalence! $\blacksquare$

Take a moment to step back and appreciate what you just witnessed. In Part 3, the conforming chains $A \in \mathcal{G}$ form a single coherent transfinite ladder climbing straight through $(P, \le)$ via $f$, until their grand union $W$ exhausts every possible step—at which point $f(W)$ has nowhere left to go except into contradiction!

## Weaker Choice Principles, Applications, and Independence

Not every theorem that fails in $\mathsf{ZF}$ needs the full strength of $\mathsf{AC}$. Mathematicians frequently isolate two strictly weaker choice principles that suffice for almost all classical analysis and countable combinatorics:

> [!abstract] Definition: Countable Choice ($\mathsf{AC}_\omega$) and Dependent Choice ($\mathsf{DC}$)
> - **Axiom of Countable Choice ($\mathsf{AC}_\omega$):** For every *countable* family $\{A_n\}_{n \in \omega}$ of nonempty sets, $\prod_{n \in \omega} A_n \neq \emptyset$.
> - **Principle of Dependent Choice ($\mathsf{DC}$):** Let $X$ be a nonempty set and let $R \subseteq X \times X$ be a binary relation such that $\forall x \in X \; \exists y \in X \; ((x, y) \in R)$. Then there exists an infinite sequence $(x_n)_{n \in \omega}$ in $X$ such that $(x_n, x_{n+1}) \in R$ for all $n \in \omega$.

In $\mathsf{ZF}$, these principles form a strict hierarchy of strength:
$$
\mathsf{AC} \implies \mathsf{DC} \implies \mathsf{AC}_\omega.
$$
(You will prove $\mathsf{DC} \implies \mathsf{AC}_\omega$ in Problem 6.5.6!) As we saw earlier, $\mathsf{AC}_\omega$ suffices for the countable union of countable sets (Section 6.3) and for showing every infinite set is Dedekind-infinite (Problem 6.5.4), while $\mathsf{DC}$ is the exact principle needed for iterative constructions where each choice depends on the previous one—such as proving that a linear order with no infinite descending chain is a well-order (Problem 6.1.1) or proving the Baire Category Theorem in real analysis.

Full $\mathsf{AC}$ (usually via Zorn's Lemma) enters deeply into virtually every branch of higher mathematics: it guarantees that every vector space has a basis (Problem 6.5.3), every commutative ring with unity has a maximal ideal, every continuous linear functional on a subspace extends to the whole normed space (the Hahn–Banach Theorem), and every product of compact topological spaces is compact (Tychonoff's Theorem, which is in fact equivalent to $\mathsf{AC}$!). At the same time, full $\mathsf{AC}$ yields startling non-constructive phenomena in geometry and analysis—such as Vitali's non-Lebesgue-measurable subset of $\mathbb{R}$ and the Banach–Tarski Paradox (decomposing a solid ball in $\mathbb{R}^3$ into finitely many pieces and reassembling them by rigid motions into two identical copies of the original ball).

> [!note] Metamathematical Status: Independence of $\mathsf{AC}$ from $\mathsf{ZF}$
> Could $\mathsf{AC}$ either be *proved* from $\mathsf{ZF}$ or *refuted* in $\mathsf{ZF}$? Neither! Two monumental twentieth-century results settled the question completely:
> - **Kurt Gödel (1938)** constructed the *constructible universe* $L$ inside any model of $\mathsf{ZF}$ and proved that if $\mathsf{ZF}$ is consistent, then $\mathsf{ZFC} = \mathsf{ZF} + \mathsf{AC}$ is also consistent. (Thus adopting $\mathsf{AC}$ can *never* introduce a contradiction if $\mathsf{ZF}$ is contradiction-free!)
> - **Paul Cohen (1963)** invented the method of *forcing* and proved that if $\mathsf{ZF}$ is consistent, then $\mathsf{ZF} + \neg\mathsf{AC}$ is also consistent.
>
> Together, these theorems show that $\mathsf{AC}$ is **independent** of $\mathsf{ZF}$—just as the parallel postulate is independent of Euclid's other axioms! Today, $\mathsf{ZFC}$ serves as the standard foundational framework of modern mathematics, while careful mathematicians still track where $\mathsf{AC}$ (or $\mathsf{DC}$, or $\mathsf{AC}_\omega$) is actually needed.

> [!figure] Figure Placeholder: Figure 6.5 - Logical Landscape of Choice Principles, $\mathsf{ZF}$ Foundations, and Independence
> *Layered implication map showing the equivalence cycle $\mathsf{AC} \Rightarrow \mathsf{ZL} \Rightarrow \mathsf{WO} \Rightarrow \mathsf{AC}$ over $\mathsf{ZF}$, the weaker spine $\mathsf{AC} \Rightarrow \mathsf{DC} \Rightarrow \mathsf{AC}_\omega$, the Gödel–Cohen independence boundary, and key theorems proved in $\mathsf{ZF}$ alone.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch06 - Orders, Cardinality, and the Axiom of Choice/fig_6_5_choice_equivalences_map/fig_6_5_choice_equivalences_map.webp`

## Two Classic Applications of $\mathsf{AC}$ and Zorn's Lemma

Let us close this chapter with two concrete worked examples showcasing both $\mathsf{AC}$ directly and Zorn's Lemma in action.

> [!example] Example: Surjections Have Right Inverses $\iff \mathsf{AC}$
> Prove in $\mathsf{ZF}$ that the Axiom of Choice is equivalent to the following statement: *for every surjective function $f: A \twoheadrightarrow B$, there exists a function $s: B \to A$ (called a **right inverse** or **section** of $f$) such that $f \circ s = \mathrm{id}_B$.*

**Solution:**
$(\implies)$ Assume $\mathsf{AC}$, and let $f: A \twoheadrightarrow B$ be a surjection. For each $b \in B$, the fiber $A_b := f^{-1}[\{b\}] = \{a \in A \mid f(a) = b\}$ is nonempty because $f$ is surjective. By the Cartesian-product formulation of $\mathsf{AC}$, there exists a function $s \in \prod_{b \in B} A_b$. Then $s: B \to A$ satisfies $s(b) \in A_b = f^{-1}[\{b\}]$ for every $b \in B$, which means $f(s(b)) = b$ for all $b \in B$, i.e., $f \circ s = \mathrm{id}_B$.

*(Notice as a bonus that any right inverse $s: B \to A$ is automatically injective: $s(b_1) = s(b_2) \implies b_1 = f(s(b_1)) = f(s(b_2)) = b_2$. This completes our promise from Section 6.2: under $\mathsf{AC}$, the existence of a surjection $A \twoheadrightarrow B$ guarantees $B \preceq A$!)*

$(\Longleftarrow)$ Assume every surjection has a right inverse, and let $\mathcal{F}$ be a family of nonempty sets. Form the set of pairs
$$
A := \{(X, x) \in \mathcal{F} \times \bigcup \mathcal{F} \mid x \in X\}
$$
(a set by Separation), and define the projection map $f: A \to \mathcal{F}$ by $f(X, x) := X$. Because every $X \in \mathcal{F}$ is nonempty, there is at least one $x \in X$ with $(X, x) \in A$ and $f(X, x) = X$, so $f: A \twoheadrightarrow \mathcal{F}$ is surjective! By hypothesis, $f$ has a right inverse $s: \mathcal{F} \to A$ satisfying $f(s(X)) = X$ for all $X \in \mathcal{F}$. For each $X \in \mathcal{F}$, since $s(X) \in A$ and its first coordinate is $f(s(X)) = X$, we have $s(X) = (X, g(X))$ where $g(X) \in X$ is the second coordinate of the ordered pair $s(X)$. Thus $g: \mathcal{F} \to \bigcup \mathcal{F}$ satisfies $g(X) \in X$ for all $X \in \mathcal{F}$, yielding a choice function for $\mathcal{F}$. $\blacksquare$

For our second example, we use Zorn's Lemma to prove a celebrated order-theoretic theorem: every partial order—no matter how tangled or infinite—can be straightened out into a linear order without breaking any existing comparison!

> [!example] Example: Szpilrajn's Extension Theorem
> Let $(P, \le)$ be any partially ordered set. Using Zorn's Lemma, prove **Szpilrajn's Theorem (1930)**: there exists a linear order $\preceq$ on $P$ that extends $\le$ (that is, ${\le} \subseteq {\preceq}$, meaning $x \le y \implies x \preceq y$ for all $x, y \in P$).

**Solution:** Let $\mathcal{E}$ be the set of all partial orders $R \subseteq P \times P$ on $P$ such that ${\le} \subseteq R$ (a subset of $\mathcal{P}(P \times P)$ by Separation), and partially order $\mathcal{E}$ by subset inclusion $\subseteq$.

We check the hypotheses of Zorn's Lemma for $(\mathcal{E}, \subseteq)$. First, ${\le} \in \mathcal{E}$, so $\mathcal{E}$ is nonempty. Second, let $\mathcal{C} \subseteq \mathcal{E}$ be any nonempty chain (if $\mathcal{C} = \emptyset$, ${\le}$ itself is an upper bound). Define
$$
R^* := \bigcup \mathcal{C} \subseteq P \times P.
$$
Clearly ${\le} \subseteq R^*$ (since $\mathcal{C} \neq \emptyset$ and every $R \in \mathcal{C}$ contains $\le$) and $R \subseteq R^*$ for all $R \in \mathcal{C}$. We verify that $R^*$ is a partial order on $P$:
- **Reflexivity:** Since ${\le} \subseteq R^*$ and $\le$ is reflexive on $P$, $(x, x) \in R^*$ for all $x \in P$.
- **Antisymmetry:** If $(x, y), (y, x) \in R^*$, pick $R_1, R_2 \in \mathcal{C}$ with $(x, y) \in R_1$ and $(y, x) \in R_2$. Since $\mathcal{C}$ is a chain, one contains the other, say $R_1 \subseteq R_2$; then $(x, y), (y, x) \in R_2$, so $x = y$ by antisymmetry of $R_2$.
- **Transitivity:** If $(x, y) \in R_1 \in \mathcal{C}$ and $(y, z) \in R_2 \in \mathcal{C}$, both pairs lie in the larger of $R_1$ and $R_2$, which is transitive, so $(x, z) \in R^*$.

Thus $R^* \in \mathcal{E}$ is an upper bound of $\mathcal{C}$. By Zorn's Lemma, $(\mathcal{E}, \subseteq)$ possesses a maximal element $\preceq$.

We claim that $\preceq$ is a **linear order** on $P$! Suppose for the sake of contradiction that there exist two elements $a, b \in P$ that are incomparable under $\preceq$—meaning $a \not\preceq b$ and $b \not\preceq a$ (in particular $a \neq b$). We force $a$ below $b$ and take the transitive closure by defining
$$
{\preceq'} := {\preceq} \cup \{(x, y) \in P \times P \mid x \preceq a \land b \preceq y\}.
$$
Let us verify that $\preceq'$ is a partial order on $P$:
- **Reflexivity:** Immediate from ${\preceq} \subseteq {\preceq'}$.
- **Antisymmetry:** Suppose $x \preceq' y$ and $y \preceq' x$. Consider the four possible combinations of clauses:
  1. $x \preceq y$ and $y \preceq x$: then $x = y$ by antisymmetry of $\preceq$.
  2. $x \preceq y$ and $(y \preceq a \land b \preceq x)$: by transitivity of $\preceq$, $b \preceq x \preceq y \preceq a$, giving $b \preceq a$, contradicting incomparability of $a$ and $b$!
  3. $(x \preceq a \land b \preceq y)$ and $y \preceq x$: similarly $b \preceq y \preceq x \preceq a$, giving $b \preceq a$, contradiction!
  4. $(x \preceq a \land b \preceq y)$ and $(y \preceq a \land b \preceq x)$: then $b \preceq y \preceq a$, giving $b \preceq a$, contradiction!
  Hence only case 1 can occur, yielding $x = y$.
- **Transitivity:** Suppose $x \preceq' y$ and $y \preceq' z$. Checking the four combinations:
  1. $x \preceq y$ and $y \preceq z \implies x \preceq z \implies x \preceq' z$.
  2. $x \preceq y$ and $(y \preceq a \land b \preceq z) \implies x \preceq a \land b \preceq z \implies x \preceq' z$.
  3. $(x \preceq a \land b \preceq y)$ and $y \preceq z \implies x \preceq a \land b \preceq z \implies x \preceq' z$.
  4. $(x \preceq a \land b \preceq y)$ and $(y \preceq a \land b \preceq z) \implies b \preceq y \preceq a$, contradicting $b \not\preceq a$!

Therefore ${\preceq'} \in \mathcal{E}$. Since $a \preceq a$ and $b \preceq b$, we have $(a, b) \in {\preceq'}$, whereas $(a, b) \notin {\preceq}$; thus ${\preceq} \subsetneq {\preceq'}$, contradicting the maximality of $\preceq$ in $(\mathcal{E}, \subseteq)$! Consequently, no incomparable pair exists, so $\preceq$ is a linear order on $P$ extending $\le$. $\blacksquare$

## 6.5 Exercises

### Problem 6.5.1: Transversal Formulation of the Axiom of Choice

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that the Axiom of Choice ($\mathsf{AC}$) is equivalent to the following statement: *for every family $\mathcal{F}$ of pairwise disjoint nonempty sets (that is, $\emptyset \notin \mathcal{F}$ and $A \cap B = \emptyset$ for all distinct $A, B \in \mathcal{F}$), there exists a set $T$ (a **transversal**) such that $T \cap A$ is a singleton for every $A \in \mathcal{F}$.*

### Problem 6.5.2: The Hausdorff Maximal Principle

> [!abstract] Problem Statement
> The **Hausdorff Maximal Principle** asserts that every poset $(P, \le)$ contains a maximal chain—that is, a chain $M \subseteq P$ such that no chain $C \subseteq P$ strictly contains $M$. Prove in $\mathsf{ZF}$ that Zorn's Lemma is equivalent to the Hausdorff Maximal Principle.

### Problem 6.5.3: Tukey's Lemma, Maximal Antichains, and Vector Space Bases

> [!abstract] Problem Statement
> Let $X$ be a set. A family $\mathcal{F} \subseteq \mathcal{P}(X)$ is said to have **finite character** if for every $A \subseteq X$, $A \in \mathcal{F}$ if and only if every finite subset of $A$ belongs to $\mathcal{F}$.
> 1. Using Zorn's Lemma, prove **Tukey's Lemma**: every nonempty family $\mathcal{F} \subseteq \mathcal{P}(X)$ of finite character possesses a $\subseteq$-maximal element.
> 2. Apply Tukey's Lemma to prove that every poset $(P, \le)$ possesses a maximal antichain.
> 3. Assuming the standard axioms of a vector space $V$ over a field $F$, apply Tukey's Lemma to prove that $V$ possesses a basis (a maximal linearly independent subset, which you must also verify spans $V$).

### Problem 6.5.4: Every Infinite Set Is Dedekind-Infinite Under $\mathsf{AC}_\omega$

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF} + \mathsf{AC}_\omega$ (using only the Axiom of Countable Choice, *not* full $\mathsf{AC}$ or $\mathsf{DC}$) that every infinite set $A$ is Dedekind-infinite (i.e., $\omega \preceq A$). Pinpoint the exact step where $\mathsf{AC}_\omega$ is applied.

### Problem 6.5.5: The Law of Cardinal Comparability from $\mathsf{WO}$

> [!abstract] Problem Statement
> Using Zermelo's Well-Ordering Theorem ($\mathsf{WO}$) together with the Comparability Theorem for Well-Orders (Problem 6.1.2) and CSB, prove the **Law of Cardinal Comparability (Trichotomy)**: for any two sets $A$ and $B$, either $A \preceq B$ or $B \preceq A$, and consequently **exactly one** of $A \prec B$, $A \sim B$, or $B \prec A$ holds.

### Problem 6.5.6: Dependent Choice Implies Countable Choice

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that the Principle of Dependent Choice ($\mathsf{DC}$) implies the Axiom of Countable Choice ($\mathsf{AC}_\omega$).

---

# Skeleton Index

## 6.1 Partial Orders, Total Orders, and Well-Orders

### Partially Ordered Sets and Strict Orders
- Define a partial order (poset) $(P, \le)$ and an induced subposet.
- Define a strict partial order $(P, <)$ and explain how asymmetry follows from the axioms.
- State and prove the bijective correspondence between partial orders and strict partial orders on any set $P$.

### Chains, Antichains, Extremal Elements, and Bounds
- Define comparable and incomparable elements, chains, and antichains in a poset $(P, \le)$.
- Define greatest, least, maximal, and minimal elements of a subset $S \subseteq P$, and prove uniqueness where applicable.
- Define upper bounds, lower bounds, supremum ($\sup S$), and infimum ($\inf S$) of $S$ in $P$.
- Compare maximal elements versus greatest elements, and construct an example of a poset with a unique maximal element that is not a greatest element.
- **Worked Example (The Divisibility Poset $(\mathbb{N}^+, \mid)$ and the Power-Set Poset $(\mathcal{P}(A), \subseteq)$):** Let $\mathbb{N}^+ = \omega \setminus \{0\}$ be ordered by divisibility $a \mid b :\iff \exists k \in \mathbb{N}^+ \, (b = a \cdot k)$, and let $A$ be any set with $\mathcal{P}(A)$ ordered by subset inclusion $\subseteq$. (1) Verify that both $(\mathbb{N}^+, \mid)$ and $(\mathcal{P}(A), \subseteq)$ are posets. (2) In $(\mathbb{N}^+, \mid)$, determine all minimal, maximal, least, and greatest elements of $S_1 := \{2, 3, 4, 5, 6\}$ and $S_2 := \mathbb{N}^+ \setminus \{1\}$, and compute $\inf\{4, 6\}$ and $\sup\{4, 6\}$. (3) In $(\mathcal{P}(A), \subseteq)$, prove that every subset $\mathcal{F} \subseteq \mathcal{P}(A)$ possesses both a supremum and an infimum in $\mathcal{P}(A)$, and identify them explicitly (including $\mathcal{F} = \emptyset$).

### Linear Orders and Order Isomorphisms
- Define a linear (total) order in both non-strict and strict formulations.
- Define order-preserving (monotone) maps, strictly order-preserving maps, order embeddings, and order isomorphisms $(P, \le_P) \cong (Q, \le_Q)$.
- Determine whether an order-preserving bijection between arbitrary posets must be an order isomorphism, and contrast with the case where the domain is a linear order.
- State and prove the proposition characterizing strictly order-preserving maps and order-preserving bijections on linear orders.

### Well-Ordered Sets, Rigidity, and Transfinite Induction
- Define a well-ordered set (woset) and prove that every well-order is a linear order.
- Define initial segments and strict initial segments $I_a$ in a poset, and state and prove the classification of proper initial segments of a well-ordered set.
- State and prove the Non-Shrinkage Lemma for well-orders and its consequence regarding proper initial segments.
- State and prove the Rigidity Theorem for well-ordered sets.
- State and prove the Principle of Transfinite Induction on well-ordered sets (in both subset and formula forms), and explain how the base case is handled.
- **Worked Example (The Lexicographic Product of Well-Orders):** Let $(W_1, \le_1)$ and $(W_2, \le_2)$ be well-ordered sets, and define the lexicographic relation $\le_{\mathrm{lex}}$ on $W_1 \times W_2$ by $(a_1, b_1) \le_{\mathrm{lex}} (a_2, b_2) :\iff (a_1 <_1 a_2) \lor (a_1 = a_2 \land b_1 \le_2 b_2)$. Prove that $(W_1 \times W_2, \le_{\mathrm{lex}})$ is a well-ordered set.
- Complete Problems 6.1.1–6.1.6 in Section 6.1 Exercises.

## 6.2 Equinumerosity and the Cantor–Schröder–Bernstein Theorem

### Equinumerosity and Dominance
- Define equinumerosity ($A \sim B$), dominance ($A \preceq B$), and strict dominance ($A \prec B$).
- State and prove the basic algebraic properties of $\sim$ and $\preceq$, including the relationship between $A \preceq B$ (for $A \neq \emptyset$) and surjections $B \twoheadrightarrow A$.
- Analyze the asymmetry in $\mathsf{ZF}$ between obtaining a surjection from an injection versus obtaining an injection from a surjection.

### The Cantor–Schröder–Bernstein Theorem
- State and prove the Cantor–Schröder–Bernstein Theorem completely in $\mathsf{ZF}$ (without the Axiom of Choice).
- Explain the backward-lineage intuition behind the partition used in the proof of CSB.
- Distinguish between antisymmetry of $\preceq$ (CSB) and comparability of cardinalities in $\mathsf{ZF}$.

### Applications of CSB
- **Worked Example (Hilbert's Shift and Absorbing an Extra Element):** Let $A$ be a set such that $\omega \preceq A$, and let $x \notin A$. Prove that $A \cup \{x\} \sim A$ in two ways: first by constructing an explicit bijection, and second using CSB when $A = \omega$.
- **Worked Example (Binary Sequences and Natural-Number Sequences Have the Same Size):** Prove in $\mathsf{ZF}$ that $\{0, 1\}^\omega \sim \omega^\omega$.
- Complete Problems 6.2.1–6.2.6 in Section 6.2 Exercises.

## 6.3 Finite, Countable, and Uncountable Sets

### Finite Sets and the Pigeonhole Principle
- Define finite and infinite sets in terms of von Neumann natural numbers $n \in \omega$.
- State and prove the Swap Lemma for bijections.
- State and prove the Pigeonhole Principle and the uniqueness of finite cardinality for natural numbers.
- Deduce the well-definedness of $|A|$ for finite sets, the proper-subset characterization property of finite sets, and the infinitude of $\omega$.

### Dedekind-Finiteness
- Define Dedekind-infinite and Dedekind-finite sets.
- State and prove the characterization of Dedekind-infinite sets in $\mathsf{ZF}$ in terms of $\omega$.
- Compare finiteness and Dedekind-finiteness in $\mathsf{ZF}$, and explain why the equivalence of "infinite" and "Dedekind-infinite" goes beyond $\mathsf{ZF}$.

### Countable Sets and Their Basic Properties
- Define countably infinite, countable, and uncountable sets.
- State and prove the structure lemma for subsets of $\omega$.
- State and prove the equivalence of the three characterizations of countable sets in $\mathsf{ZF}$, and explain why no Axiom of Choice is needed when inverting a surjection from $\omega$.

### Pairs, Finite Sequences, and Countable Unions
- State and prove in $\mathsf{ZF}$ that $\omega \times \omega \sim \omega$, and deduce closure of countability under binary Cartesian products and binary unions.
- State and prove in $\mathsf{ZF}$ that $\omega^{<\omega} \sim \omega$.
- State and prove the $\mathsf{ZF}$ theorem on countable unions of enumerated countable sets, and explain precisely where Countable Choice ($\mathsf{AC}_\omega$) enters for unenumerated countable families.

### Two Explicit Countability Constructions
- **Worked Example (The Cantor Pairing Function $\pi: \omega \times \omega \to \omega$):** (1) Show that for every $k \in \omega$, $2$ divides $k(k+1)$, so there is a unique natural number $T(k) \in \omega$ satisfying $2T(k) = k(k+1)$. (2) Define $\pi: \omega \times \omega \to \omega$ by $\pi(m, n) := T(m+n) + n$ (equivalently $2\pi(m, n) = (m+n)(m+n+1) + 2n$). Prove directly in $\mathsf{ZF}$ that $\pi$ is a bijection.
- **Worked Example (The Set of All Finite Subsets of $\omega$ Is Countably Infinite):** Let $\mathcal{P}_{\mathrm{fin}}(\omega) := \{S \subseteq \omega \mid S \text{ is finite}\}$. Prove in $\mathsf{ZF}$ that $\mathcal{P}_{\mathrm{fin}}(\omega) \sim \omega$.
- Complete Problems 6.3.1–6.3.6 in Section 6.3 Exercises.

## 6.4 Cantor's Theorem and the Diagonal Argument

### Cantor's Theorem
- State and prove Cantor's Theorem in $\mathsf{ZF}$, verifying all cases including the empty set.

### Consequences: Uncountable Sets and an Endless Hierarchy of Infinities
- State and prove the uncountability of $\mathcal{P}(\omega)$ and $\{0, 1\}^\omega$.
- Explain how Cantor's Theorem yields an endless hierarchy of strictly increasing infinite sizes.
- State and prove the nonexistence of a universal set $V$ (or any set satisfying $\mathcal{P}(V) \subseteq V$) as a corollary of Cantor's Theorem.

### The Universal Pattern of Diagonalization
- Explain the abstract diagonalization/fixed-point mechanism uniting Cantor's Theorem with later landmark results in analysis, computability, and logic.
- **Worked Example (Executing Cantor's Binary Diagonalization on $\{0, 1\}^\omega$):** Without appealing to $\mathcal{P}(\omega)$, give a direct diagonalization proof that $\{0, 1\}^\omega$ is uncountable, and illustrate the construction explicitly on a sample sequence $F(0), F(1), F(2), F(3), \dots$ of infinite binary sequences.
- **Worked Example (Lawvere's Fixed-Point Theorem and Cantor's Theorem as a Corollary):** Let $A$ and $B$ be sets. Prove Lawvere's Fixed-Point Theorem: if there exists a surjection $F: A \twoheadrightarrow B^A$, then every function $t: B \to B$ has a fixed point (an element $b \in B$ with $t(b) = b$). Then deduce Cantor's Theorem as an immediate corollary.
- Complete Problems 6.4.1–6.4.6 in Section 6.4 Exercises.

## 6.5 The Axiom of Choice and Its Equivalents

### Why Choice Is Qualitatively Different
- Contrast the Axiom of Choice with the existence axioms of $\mathsf{ZF}$, and explain Russell's shoes-versus-socks illustration.
- State the Axiom of Choice ($\mathsf{AC}$) formally.
- Define the general Cartesian product $\prod_{i \in I} A_i$ and prove its equivalence in $\mathsf{ZF}$ to the choice-function formulation of $\mathsf{AC}$.

### Zorn's Lemma and Zermelo's Well-Ordering Theorem
- State Zorn's Lemma ($\mathsf{ZL}$) and Zermelo's Well-Ordering Theorem ($\mathsf{WO}$), explaining why the empty-chain condition automatically enforces nonemptiness of the poset.

### The Main Equivalence Theorem
- State and prove the complete equivalence of $\mathsf{AC}$, $\mathsf{ZL}$, and $\mathsf{WO}$ in $\mathsf{ZF}$:
  - Prove $(\mathsf{WO}) \implies (\mathsf{AC})$.
  - Prove $(\mathsf{ZL}) \implies (\mathsf{WO})$, explaining why mere subset-order extension fails and justifying the order relation required on partial well-orders.
  - Prove $(\mathsf{AC}) \implies (\mathsf{ZL})$ directly in $\mathsf{ZF}$ without invoking ordinals.

### Weaker Choice Principles, Applications, and Independence
- State the Axiom of Countable Choice ($\mathsf{AC}_\omega$) and the Principle of Dependent Choice ($\mathsf{DC}$), and compare their logical strength relative to $\mathsf{AC}$.
- Summarize major mathematical applications of $\mathsf{AC}$ and $\mathsf{ZL}$ alongside the Gödel and Cohen metamathematical independence results.

### Two Classic Applications of $\mathsf{AC}$ and Zorn's Lemma
- **Worked Example (Surjections Have Right Inverses $\iff \mathsf{AC}$):** Prove in $\mathsf{ZF}$ that the Axiom of Choice is equivalent to the statement: for every surjective function $f: A \twoheadrightarrow B$, there exists a function $s: B \to A$ such that $f \circ s = \mathrm{id}_B$.
- **Worked Example (Szpilrajn's Extension Theorem):** Let $(P, \le)$ be any partially ordered set. Using Zorn's Lemma, prove Szpilrajn's Theorem: there exists a linear order $\preceq$ on $P$ that extends $\le$ (that is, ${\le} \subseteq {\preceq}$).
- Complete Problems 6.5.1–6.5.6 in Section 6.5 Exercises.
