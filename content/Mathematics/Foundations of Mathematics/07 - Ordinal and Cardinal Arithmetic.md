# Chapter 7: Ordinal and Cardinal Arithmetic

In Chapters 3 through 6, we built the axiomatic machinery of $\mathsf{ZFC}$, constructed the natural numbers $\mathbb{N} = \omega$ as von Neumann's transitive hierarchy of finite sets, developed the general theory of well-ordered sets, and established the equivalence of the Axiom of Choice, Zorn's Lemma, and the Well-Ordering Theorem. Yet a fundamental question has remained just beyond the horizon: *how far does counting actually go?* When we exhaust all finite numbers $0, 1, 2, \dots$ and gather them into the single completed set $\omega$, the successor operation $S(x) = x \cup \{x\}$ does not stop. We can form $\omega \cup \{\omega\}$, then its successor, and continue endlessly through a vast transfinite landscape.

This chapter develops the two great number systems of the transfinite universe: **ordinal numbers**, which generalize the *order-counting* aspect of natural numbers (first, second, third, $\dots$, $\omega$-th, $(\omega + 1)$-st, $\dots$), and **cardinal numbers**, which generalize their *size-measuring* aspect (how many elements a set possesses). Remarkably, while order and size coincide in the finite realm—a finite set of $n$ elements admits essentially one well-ordering—they diverge dramatically in the infinite. Countably infinite sets can be well-ordered in uncountably many distinct ways, giving rise to a rich, non-commutative **ordinal arithmetic** governed by Cantor Normal Form and culminating in the proof-theoretic milestone $\varepsilon_0$. Meanwhile, **cardinal arithmetic** collapses addition and multiplication of infinite sizes via Hessenberg's Theorem, shifting all genuine subtlety into cardinal exponentiation, cofinality, König's Theorem, and the profound independence of the Continuum Hypothesis.

---

# 7.1 Von Neumann Ordinals and the Well-Order Representation Theorem

In Chapter 5, we saw that well-ordered sets are extraordinarily rigid: no well-ordered set is order-isomorphic to a proper initial segment of itself, and any two well-ordered sets are comparable—one is isomorphic to an initial segment of the other. That comparability theorem suggests we should be able to pick a single *canonical representative* from every isomorphism class of well-ordered sets, just as we use the numbers $0, 1, 2, \dots$ to represent finite linear orders.

Naively, one might try Frege and Russell's strategy: define the "order type" of $(W, <)$ to be the collection of *all* well-ordered sets isomorphic to $(W, <)$. In $\mathsf{ZFC}$, however, that equivalence class is too large to be a set—it is a proper class! John von Neumann's stroke of genius in 1923 was to avoid equivalence classes altogether by constructing each canonical well-ordered set so that **every ordinal is literally the set of all smaller ordinals**, ordered by the membership relation $\in$ itself. We already saw the finite prototype of this idea in Chapter 4: $0 = \emptyset$, $1 = \{0\}$, $2 = \{0, 1\}$, $3 = \{0, 1, 2\}$, and $\omega = \{0, 1, 2, \dots\}$. Let us now extract the exact structural properties that characterize this construction across the entire transfinite universe.

## Definition and Characterization of Ordinals

What distinguishes a von Neumann natural number $n = \{0, 1, \dots, n-1\}$ from an arbitrary finite set like $\{\{0\}\}$? Two things: first, membership does not "skip levels"—whenever an element belongs to an element of the set, it belongs to the set itself; second, membership linearly and well-orders the elements. This motivates our central definition.

> [!abstract] Definition: Transitive Set and Von Neumann Ordinal
> 1. A set $A$ is **transitive** if every element of $A$ is also a subset of $A$:
> $$
> \forall x \forall y \, \bigl((x \in y \land y \in A) \to x \in A\bigr),
> $$
> or equivalently, $\forall y \in A \, (y \subseteq A)$, or equivalently, $\bigcup A \subseteq A$.
> 2. A set $\alpha$ is a **(von Neumann) ordinal** (or simply an **ordinal**) if $\alpha$ is transitive and strictly well-ordered by the membership relation $\in_\alpha := \{(x, y) \in \alpha \times \alpha \mid x \in y\}$.
>
> We denote the collection of all ordinals by $\mathbf{Ord}$, and for ordinals $\alpha, \beta$ we frequently write $\alpha < \beta$ to mean $\alpha \in \beta$ and $\alpha \le \beta$ to mean $\alpha \in \beta \lor \alpha = \beta$.

Be careful not to confuse a **transitive set** with a **transitive relation**! Saying that $A$ is a transitive *set* means that membership steps from $A$ downward stay inside $A$ ($x \in y \in A \implies x \in A$). Saying that $\in$ is a transitive *relation* on $A$ means that whenever $x, y, z \in A$ satisfy $x \in y$ and $y \in z$, we have $x \in z$. Neither implies the other in general, as we will see sharply in our worked examples below.

Notice also how the Axiom of Foundation interacts with the definition of an ordinal. Requiring $(\alpha, \in)$ to be a strict well-order asks both that $\in$ strictly linearly order $\alpha$ and that every nonempty subset of $\alpha$ have an $\in$-least element. Under Foundation, the second requirement comes completely for free!

> [!theorem] Proposition: Characterization of Ordinals Under Foundation
> Under the Axiom of Foundation, a set $\alpha$ is an ordinal if and only if $\alpha$ is transitive and strictly linearly ordered by $\in$. Indeed, it suffices that $\alpha$ be transitive and $\in$-connected on $\alpha$, meaning $\forall x, y \in \alpha \, (x \in y \lor x = y \lor y \in x)$.

**Proof:** If $\alpha$ is an ordinal, then by definition $\alpha$ is transitive and $(\alpha, \in)$ is a strict well-order, hence in particular a strict linear order (and therefore $\in$-connected).

Conversely, suppose $\alpha$ is transitive and $\in$-connected, and assume the Axiom of Foundation. We first verify that $\in$ is a strict linear order on $\alpha$:
1. *Irreflexivity:* For any $x \in \alpha$, applying Foundation to the nonempty set $\{x\}$ yields an element disjoint from $\{x\}$; the only element is $x$, so $x \cap \{x\} = \emptyset$, hence $x \notin x$.
2. *Asymmetry:* For any $x, y \in \alpha$, if both $x \in y$ and $y \in x$, then applying Foundation to $\{x, y\}$ yields an element $m \in \{x, y\}$ with $m \cap \{x, y\} = \emptyset$, which is impossible since $y \in x \cap \{x, y\}$ and $x \in y \cap \{x, y\}$. Thus $x \in y$ implies $y \notin x$.
3. *Transitivity of $\in$ on $\alpha$:* Let $x, y, z \in \alpha$ with $x \in y$ and $y \in z$. By $\in$-connectedness, either $x \in z$, $x = z$, or $z \in x$. If $x = z$, then $x \in y$ and $y \in x$, contradicting asymmetry. If $z \in x$, then every element of the nonempty set $\{x, y, z\}$ meets $\{x, y, z\}$ (since $z \in x$, $x \in y$, and $y \in z$), contradicting Foundation! Therefore $x \in z$.

Together with $\in$-connectedness, properties (1)–(3) show that $(\alpha, \in)$ is a strict linear order. Finally, let $X \subseteq \alpha$ be any nonempty subset. By the Axiom of Foundation, there exists $m \in X$ such that $m \cap X = \emptyset$. For any $x \in X$ with $x \neq m$, since $m, x \in \alpha$ and $\in$ strictly linearly orders $\alpha$, either $m \in x$ or $x \in m$. The latter is impossible because $x \in m \cap X = \emptyset$. Hence $m \in x$ for all $x \in X \setminus \{m\}$, proving that $m$ is the $\in$-least element of $X$. Therefore $(\alpha, \in)$ is strictly well-ordered, so $\alpha$ is an ordinal. $\blacksquare$

> [!note] Avoiding Circularity with Foundation
> Although the proposition above is a convenient shortcut in $\mathsf{ZFC}$, we intentionally defined ordinals *without* invoking Foundation. In fact, every fundamental theorem on ordinals in Sections 7.1 and 7.2 (including Transfinite Recursion and the construction of the cumulative hierarchy $V_\alpha$) holds purely in $\mathsf{ZFC}^-$ ($\mathsf{ZFC}$ minus Foundation). Keeping Foundation out of the proofs below ensures that when we prove Foundation is equivalent to $V = \bigcup_{\alpha \in \mathbf{Ord}} V_\alpha$ in Section 7.2, there is zero logical circularity!

## Fundamental Properties of Ordinals

Let us now establish the core structural laws of ordinals. Watch how tightly the pieces interlock: every lemma sets up the next like dominoes.

> [!theorem] Lemma: Elements of an Ordinal and Proper Subsets
> Let $\alpha$ and $\beta$ be ordinals.
> 1. Every element $\gamma \in \alpha$ is an ordinal, and $\gamma$ coincides with the strict initial segment $I_\gamma^\alpha := \{x \in \alpha \mid x \in \gamma\}$.
> 2. $\alpha \notin \alpha$.
> 3. $\alpha \subsetneq \beta \iff \alpha \in \beta$, and consequently $\alpha \subseteq \beta \iff \alpha \le \beta$.

**Proof:**
1. Let $\gamma \in \alpha$. Since $\alpha$ is transitive, $\gamma \subseteq \alpha$. Immediately this gives $I_\gamma^\alpha = \{x \in \alpha \mid x \in \gamma\} = \gamma$. Moreover, because $(\alpha, \in)$ is strictly well-ordered and $\gamma \subseteq \alpha$, the restriction of $\in$ to $\gamma$ is automatically a strict well-order on $\gamma$. It remains only to check that $\gamma$ is transitive. Let $x \in y$ and $y \in \gamma$. Since $\gamma \subseteq \alpha$, we have $y \in \alpha$, and since $\alpha$ is transitive, $x \in \alpha$. Now $x, y, \gamma$ are all elements of $\alpha$ with $x \in y$ and $y \in \gamma$; because $\in$ is a transitive relation on $\alpha$, we conclude $x \in \gamma$. Thus $\gamma$ is transitive, hence an ordinal.
2. Suppose toward a contradiction that $\alpha \in \alpha$. Because $\in$ is irreflexive on $\alpha$, every $x \in \alpha$ satisfies $x \notin x$. Taking $x = \alpha \in \alpha$ yields $\alpha \notin \alpha$, a contradiction.
3. For the reverse implication ($\Leftarrow$), suppose $\alpha \in \beta$. Since $\beta$ is transitive, $\alpha \subseteq \beta$. By part (2), $\beta \notin \beta$, so $\alpha \neq \beta$, giving $\alpha \subsetneq \beta$.

   For the forward implication ($\Rightarrow$), suppose $\alpha \subsetneq \beta$. Then $\beta \setminus \alpha$ is a nonempty subset of the well-ordered set $(\beta, \in)$, so it possesses an $\in$-least element $\gamma \in \beta \setminus \alpha$. We claim that $\alpha = \gamma$, from which $\alpha \in \beta$ follows immediately.
   - To see $\gamma \subseteq \alpha$, take any $x \in \gamma$. Since $\gamma \in \beta$ and $\beta$ is transitive, $x \in \beta$. If $x \notin \alpha$, then $x \in \beta \setminus \alpha$ with $x \in \gamma$, contradicting the $\in$-minimality of $\gamma$ in $\beta \setminus \alpha$. Hence $x \in \alpha$.
   - To see $\alpha \subseteq \gamma$, take any $x \in \alpha$. Since $\alpha \subsetneq \beta$, both $x$ and $\gamma$ belong to $\beta$, where $\in$ is a strict linear order. Thus either $x \in \gamma$, $x = \gamma$, or $\gamma \in x$. We cannot have $x = \gamma$ since $\gamma \notin \alpha$. Nor can we have $\gamma \in x$, because $\alpha$ is transitive and $x \in \alpha$ would force $\gamma \in \alpha$, a contradiction. Therefore $x \in \gamma$.

   By Extensionality, $\alpha = \gamma \in \beta$. The final equivalence $\alpha \subseteq \beta \iff \alpha \le \beta$ follows immediately by adjoining the equality case $\alpha = \beta$. $\blacksquare$

With this lemma in hand, we can prove that the entire class $\mathbf{Ord}$ is itself strictly well-ordered by $\in$!

> [!theorem] Theorem: Trichotomy and Well-Ordering of $\mathbf{Ord}$
> 1. **Trichotomy:** For any two ordinals $\alpha$ and $\beta$, exactly one of $\alpha \in \beta$, $\alpha = \beta$, or $\beta \in \alpha$ holds.
> 2. **Transitivity of Order:** For any ordinals $\alpha, \beta, \gamma$, if $\alpha < \beta$ and $\beta < \gamma$, then $\alpha < \gamma$.
> 3. **Well-Ordering Principle for $\mathbf{Ord}$:** Every nonempty set (or nonempty definable class) $\mathbf{C}$ of ordinals has a unique $<$-least element.

**Proof:**
1. First, the three conditions are mutually exclusive. If $\alpha \in \beta$ and $\beta \in \alpha$, then transitivity of $\alpha$ forces $\alpha \in \alpha$, contradicting Lemma (2); similarly, $\alpha = \beta$ contradicts $\alpha \notin \alpha$ if either membership holds.

   To prove at least one condition holds, consider the intersection $\gamma := \alpha \cap \beta$. We verify that $\gamma$ is an ordinal: if $x \in y \in \alpha \cap \beta$, then transitivity of $\alpha$ gives $x \in \alpha$ and transitivity of $\beta$ gives $x \in \beta$, so $x \in \gamma$; furthermore, since $\gamma \subseteq \alpha$, the restriction of $\in$ to $\gamma$ is a strict well-order. Now $\gamma \subseteq \alpha$ and $\gamma \subseteq \beta$. Could *both* inclusions be strict? If $\gamma \subsetneq \alpha$ and $\gamma \subsetneq \beta$, then by Lemma (3) we obtain $\gamma \in \alpha$ and $\gamma \in \beta$, whence $\gamma \in \alpha \cap \beta = \gamma$, contradicting Lemma (2)! Consequently, either $\gamma = \alpha$ (meaning $\alpha \subseteq \beta$, so $\alpha = \beta$ or $\alpha \in \beta$) or $\gamma = \beta$ (meaning $\beta \subseteq \alpha$, so $\beta = \alpha$ or $\beta \in \alpha$).
2. If $\alpha \in \beta$ and $\beta \in \gamma$, then transitivity of the set $\gamma$ immediately yields $\alpha \in \gamma$.
3. Let $\mathbf{C}$ be a nonempty set or definable class of ordinals, and choose any $\alpha \in \mathbf{C}$. If $\alpha \cap \mathbf{C} = \emptyset$, then no $\beta \in \mathbf{C}$ satisfies $\beta \in \alpha$; by trichotomy, $\alpha \le \beta$ for every $\beta \in \mathbf{C}$, so $\alpha$ is the least element of $\mathbf{C}$.

   Otherwise, $S := \alpha \cap \mathbf{C} = \{x \in \alpha \mid x \in \mathbf{C}\}$ is a nonempty subset of $\alpha$ (which is a genuine set by the Axiom Schema of Separation even when $\mathbf{C}$ is a proper definable class). Because $(\alpha, \in)$ is strictly well-ordered, $S$ has an $\in$-least element $\mu \in S \subseteq \mathbf{C}$. Take any $\beta \in \mathbf{C}$. Could $\beta \in \mu$? Since $\mu \in \alpha$ and $\alpha$ is transitive, $\beta \in \mu$ would imply $\beta \in \alpha \cap \mathbf{C} = S$, contradicting the $\in$-minimality of $\mu$ in $S$. By trichotomy, $\mu \le \beta$. Hence $\mu$ is the least element of $\mathbf{C}$, and uniqueness follows immediately from trichotomy. $\blacksquare$

Notice an important immediate payoff of this theorem: **any set $X$ whose elements are all ordinals is automatically strictly well-ordered by $\in$!** Indeed, irreflexivity, transitivity, and trichotomy of $\in$ hold on all of $\mathbf{Ord}$, and every nonempty subset of $X$ is a nonempty set of ordinals, hence has an $\in$-least element. Therefore, to check that a set $X$ of ordinals is itself an ordinal, we need only verify that $X$ is *transitive*!

Let us now apply this to build new ordinals from old ones—using natural numbers, successors, and suprema.

> [!theorem] Proposition: Natural Numbers, $\omega$, Successors, and Suprema of Ordinals
> 1. $0 = \emptyset$ is an ordinal, and for every ordinal $\alpha$, its successor
> $$
> \alpha + 1 := S(\alpha) = \alpha \cup \{\alpha\}
> $$
> is an ordinal. Moreover, $\alpha < \alpha + 1$, and there is no ordinal $\gamma$ satisfying $\alpha < \gamma < \alpha + 1$.
> 2. Every natural number $n \in \omega$ is an ordinal, and $\omega$ itself is an ordinal.
> 3. If $X$ is any **set** of ordinals, then $\bigcup X$ is an ordinal, and $\bigcup X = \sup X$ (the least upper bound of $X$ in $(\mathbf{Ord}, \le)$).

**Proof:**
1. Vacuously, $0 = \emptyset$ is transitive and strictly well-ordered by $\in$. Now let $\alpha$ be an ordinal, and consider $\alpha \cup \{\alpha\}$. Every element of $\alpha \cup \{\alpha\}$ is either an element of $\alpha$ (hence an ordinal by our first lemma) or $\alpha$ itself (an ordinal). Thus $\alpha \cup \{\alpha\}$ is a set of ordinals, so we need only check that it is transitive: if $y \in \alpha \cup \{\alpha\}$, then either $y \in \alpha$ (so $y \subseteq \alpha \subseteq \alpha \cup \{\alpha\}$ by transitivity of $\alpha$) or $y = \alpha \subseteq \alpha \cup \{\alpha\}$. Hence $\alpha + 1$ is an ordinal. Clearly $\alpha \in \alpha \cup \{\alpha\} = \alpha + 1$, so $\alpha < \alpha + 1$. Finally, if $\gamma$ is any ordinal with $\gamma < \alpha + 1$, then $\gamma \in \alpha \cup \{\alpha\}$, so $\gamma \in \alpha$ or $\gamma = \alpha$, i.e., $\gamma \le \alpha$. Thus no ordinal lies strictly between $\alpha$ and $\alpha + 1$. (In particular, for all ordinals $\xi$ and $\eta$, $\xi < \eta \iff \xi + 1 \le \eta$.)
2. By mathematical induction on $\omega$, $0$ is an ordinal and whenever $n \in \omega$ is an ordinal, $S(n) = n + 1$ is an ordinal by part (1); hence every $n \in \omega$ is an ordinal. Thus $\omega$ is a set of ordinals. Moreover, $\omega$ is transitive (as proved in Chapter 4, or by induction on $n$: $0 \subseteq \omega$, and $n \subseteq \omega \implies n \cup \{n\} \subseteq \omega$). Therefore $\omega$ is an ordinal.
3. Let $X$ be a set of ordinals. Every $y \in \bigcup X$ satisfies $y \in \alpha$ for some $\alpha \in X$, so $y$ is an ordinal by our first lemma. Hence $\bigcup X$ is a set of ordinals. To check transitivity, let $z \in y \in \bigcup X$; then $y \in \alpha$ for some $\alpha \in X$, and by transitivity of $\alpha$ we get $z \in \alpha \subseteq \bigcup X$. Thus $\bigcup X$ is an ordinal.

   For every $\alpha \in X$, we have $\alpha \subseteq \bigcup X$, so $\alpha \le \bigcup X$; thus $\bigcup X$ is an upper bound for $X$. Conversely, if $\gamma$ is any ordinal satisfying $\alpha \le \gamma$ (i.e., $\alpha \subseteq \gamma$) for all $\alpha \in X$, then $\bigcup X \subseteq \gamma$, whence $\bigcup X \le \gamma$. Therefore $\bigcup X = \sup X$. $\blacksquare$

Pause for a second and notice what happens if we try to form the supremum of *all* ordinals at once! In 1897, Cesare Burali-Forti discovered one of the earliest paradoxes of naive set theory—predating Russell's Paradox by four years. In $\mathsf{ZFC}$, that paradox transforms into a crisp, fundamental theorem.

> [!theorem] Theorem: Burali-Forti Paradox
> There does not exist a set containing all ordinals; that is, $\mathbf{Ord}$ is a **proper class**.

**Proof:** Suppose toward a contradiction that there exists a set $U$ containing all ordinals. By the Axiom Schema of Separation, $\mathbf{Ord} = \{x \in U \mid x \text{ is an ordinal}\}$ would itself be a set. Every element of $\mathbf{Ord}$ is an ordinal, and by our first lemma, whenever $\beta \in \alpha \in \mathbf{Ord}$, we have $\beta \in \mathbf{Ord}$; thus $\mathbf{Ord}$ is a transitive set of ordinals. Consequently, $\mathbf{Ord}$ itself would be an ordinal, forcing $\mathbf{Ord} \in \mathbf{Ord}$, in direct contradiction with the fact that no ordinal is a member of itself! $\blacksquare$

## Zero, Successor, and Limit Ordinals

Look at how ordinals grow: starting from $0$, we can climb step by step via the successor operation ($0, 1, 2, \dots$), and whenever we gather an unending ascending chain into a set, we reach a new ordinal via its supremum ($\omega = \sup\{0, 1, 2, \dots\}$). Then we can climb again ($\omega + 1, \omega + 2, \dots$), take another supremum, and repeat indefinitely. Every ordinal falls into exactly one of three mutually exclusive structural types.

> [!abstract] Definition: Zero, Successor, and Limit Ordinals
> Let $\alpha$ be an ordinal.
> 1. $\alpha$ is **zero** if $\alpha = 0 = \emptyset$.
> 2. $\alpha$ is a **successor ordinal** if there exists an ordinal $\beta$ such that $\alpha = \beta + 1$.
> 3. $\alpha$ is a **limit ordinal** if $\alpha \neq 0$ and $\alpha$ is not a successor ordinal.

How can we recognize a limit ordinal intrinsically, purely from its internal set structure? Take a look at $\bigcup \alpha$. For a successor ordinal like $3 = \{0, 1, 2\}$, $\bigcup 3 = 0 \cup 1 \cup 2 = 2 \neq 3$; taking the union drops the top element! By contrast, for $\omega = \{0, 1, 2, \dots\}$, every $n \in \omega$ belongs to $n + 1 \in \omega$, so $\bigcup \omega = \omega$. The next proposition confirms that this dichotomy holds across all of $\mathbf{Ord}$.

> [!theorem] Proposition: Characterization of Successor and Limit Ordinals
> Let $\alpha$ be an ordinal.
> 1. $\alpha$ is a successor ordinal if and only if $\bigcup \alpha \subsetneq \alpha$, in which case $\beta := \bigcup \alpha$ is the unique ordinal satisfying $\alpha = \beta + 1$ (and $\beta = \max \alpha$).
> 2. A nonzero ordinal $\lambda$ is a limit ordinal if and only if $\lambda = \bigcup \lambda$.
> 3. $\omega$ is the least limit ordinal.

**Proof:**
1. First, since $\alpha$ is transitive, $\bigcup \alpha \subseteq \alpha$ holds for every ordinal $\alpha$. Suppose $\alpha = \beta + 1 = \beta \cup \{\beta\}$. For every $x \in \beta$, we have $x \in \beta \in \alpha$, so $x \in \bigcup \alpha$; conversely, if $x \in \bigcup \alpha$, then $x \in y$ for some $y \in \beta \cup \{\beta\}$, so either $y = \beta$ (giving $x \in \beta$) or $y \in \beta$ (giving $x \in \beta$ by transitivity of $\beta$). Hence $\bigcup(\beta + 1) = \beta \subsetneq \beta + 1$. This also proves uniqueness of the predecessor $\beta = \bigcup \alpha$, and since every $x \in \alpha$ lies in $\beta$ or equals $\beta$, $\beta$ is the greatest element of $\alpha$.

   Conversely, suppose $\gamma := \bigcup \alpha \subsetneq \alpha$. Because $\gamma$ is an ordinal (as $\alpha$ is a set of ordinals), $\gamma \subsetneq \alpha$ implies $\gamma \in \alpha$. Thus $\gamma \subseteq \alpha$ and $\{\gamma\} \subseteq \alpha$, giving $\gamma + 1 \subseteq \alpha$. On the other hand, for any $x \in \alpha$, transitivity of $\alpha$ is not even needed—by definition of union, $x \subseteq \bigcup \alpha = \gamma$, so $x \le \gamma$, which means $x \in \gamma$ or $x = \gamma$, i.e., $x \in \gamma \cup \{\gamma\} = \gamma + 1$. Therefore $\alpha \subseteq \gamma + 1$, whence $\alpha = \gamma + 1$ is a successor ordinal.
2. Immediate from part (1): for $\lambda \neq 0$, $\lambda$ fails to be a successor ordinal if and only if $\bigcup \lambda \not\subsetneq \lambda$, which since $\bigcup \lambda \subseteq \lambda$ holds if and only if $\lambda = \bigcup \lambda$.
3. We know $\omega$ is a nonzero ordinal. For every $n \in \omega$, $n \in n + 1 \in \omega$, so $n \in \bigcup \omega$; thus $\omega \subseteq \bigcup \omega \subseteq \omega$, giving $\omega = \bigcup \omega$, so $\omega$ is a limit ordinal. If $\alpha < \omega$, then $\alpha \in \omega$ is a natural number, and by the basic induction property of $\omega$ from Chapter 4, every $n \in \omega$ is either $0$ or $S(m) = m + 1$ for some $m \in \omega$. Hence no ordinal strictly smaller than $\omega$ is a limit ordinal. $\blacksquare$

## The Well-Order Representation Theorem

We have arrived at the crowning theorem of Section 7.1—the result that justifies calling von Neumann ordinals the canonical yardsticks of all well-orderings. Every well-ordered set $(W, <)$, no matter how exotic its elements or ordering rule, is a faithful copy of one and only one von Neumann ordinal!

> [!theorem] Theorem: Well-Order Representation Theorem
> Every well-ordered set $(W, <)$ is order-isomorphic to a **unique** von Neumann ordinal $\alpha$, via a **unique** order-isomorphism $F: (W, <) \to (\alpha, \in)$. We call $\alpha$ the **order type** of $(W, <)$ and denote it by $\mathrm{otp}(W, <)$.

**Proof:**
*Uniqueness:* Suppose $(W, <) \cong (\alpha, \in)$ and $(W, <) \cong (\beta, \in)$ for ordinals $\alpha, \beta$. Composing the inverse of the first isomorphism with the second yields an order-isomorphism $h: (\alpha, \in) \to (\beta, \in)$. If $\alpha \neq \beta$, then by trichotomy we may assume without loss of generality that $\alpha \in \beta$. Then $\alpha = I_\alpha^\beta = \{x \in \beta \mid x < \alpha\}$ is a proper initial segment of $(\beta, \in)$, yet $h^{-1}: (\beta, \in) \to (\alpha, \in)$ is an order-isomorphism between $(\beta, \in)$ and a proper initial segment of itself, contradicting the Rigidity Theorem for well-ordered sets (Chapter 5)! Therefore $\alpha = \beta$, and by the same Rigidity Theorem, the order-isomorphism $F: (W, <) \to (\alpha, \in)$ is unique.

*Existence:* For each $w \in W$, write $I_w := \{u \in W \mid u < w\}$ for the strict initial segment determined by $w$. Consider the subset of elements whose initial segments already have ordinal representatives:
$$
A := \bigl\{w \in W \;\big|\; \exists \gamma \, \bigl(\gamma \in \mathbf{Ord} \land (I_w, <) \cong (\gamma, \in)\bigr)\bigr\}.
$$
Notice that $A$ is a legitimate set by the Axiom Schema of Separation applied to $W$, because both "$\gamma$ is an ordinal" and "there exists an order-isomorphism $g: (I_w, <) \to (\gamma, \in)$" are first-order formulas in $\mathcal{L}_\in$.

By the uniqueness already proved, for each $w \in A$ there exists a *unique* ordinal $\gamma_w$ such that $(I_w, <) \cong (\gamma_w, \in)$. Now invoke the **Axiom Schema of Replacement** on the domain set $A$ and the functional formula $\Phi(w, \gamma) :\equiv \gamma \in \mathbf{Ord} \land ((I_w, <) \cong (\gamma, \in))$: Replacement guarantees that the image
$$
\alpha := \{\gamma_w \mid w \in A\}
$$
is a **set**! By Separation on $A \times \alpha$, the assignment $w \mapsto \gamma_w$ defines a genuine function $F: A \to \alpha$ with $F(w) = \gamma_w$.

We establish three claims.

*Claim 1: $A$ is downward closed in $(W, <)$, and for all $u, w \in A$, $u < w \implies F(u) \in F(w)$.*
Let $w \in A$ and suppose $u < w$. Let $g: (I_w, <) \to (F(w), \in)$ be the unique order-isomorphism. Because $u \in I_w$, we have $g(u) \in F(w)$, so $g(u)$ is an ordinal. Moreover, $g$ maps the subset $I_u = \{x \in I_w \mid x < u\}$ order-isomorphically onto $\{y \in F(w) \mid y \in g(u)\} = g(u)$. Hence $(I_u, <) \cong (g(u), \in)$, which witnesses $u \in A$, and by uniqueness of the ordinal representative we get $F(u) = g(u) \in F(w)$.

*Claim 2: $\alpha$ is an ordinal, and $F: (A, <) \to (\alpha, \in)$ is an order-isomorphism.*
Every element of $\alpha$ is an ordinal, so to show $\alpha$ is an ordinal we need only check that $\alpha$ is transitive. Let $\beta \in F(w)$ for some $w \in A$, and let $g: (I_w, <) \to (F(w), \in)$ be the order-isomorphism. Since $g$ is surjective, there exists $u \in I_w$ with $g(u) = \beta$. As in Claim 1, this implies $u \in A$ and $F(u) = g(u) = \beta$, so $\beta \in \alpha$. Thus $\alpha$ is a transitive set of ordinals, hence an ordinal.

Next, $F: A \to \alpha$ is surjective by definition of $\alpha$, and by Claim 1, $u < w \implies F(u) \in F(w)$ for all $u, w \in A$. Because $<$ is a strict linear order on $A$ and $\in$ is irreflexive on $\alpha$, $F$ is strictly order-preserving (hence injective) and surjective, therefore an order-isomorphism from $(A, <)$ onto $(\alpha, \in)$.

*Claim 3: $A = W$.*
Suppose toward a contradiction that $W \setminus A \neq \emptyset$. Since $(W, <)$ is well-ordered, $W \setminus A$ has a $<$-least element $w_0$. We claim that $I_{w_0} = A$. Indeed, if $u < w_0$, then by minimality of $w_0$ we have $u \notin W \setminus A$, so $u \in A$; conversely, if $u \in A$, we cannot have $w_0 \le u$ (since $A$ is downward closed by Claim 1, which would place $w_0 \in A$), so $u < w_0$. Thus $I_{w_0} = A$.

By Claim 2, however, $F: (A, <) \to (\alpha, \in)$ is an order-isomorphism, which means $(I_{w_0}, <) = (A, <) \cong (\alpha, \in)$! By definition of $A$, this forces $w_0 \in A$, contradicting $w_0 \in W \setminus A$.

Hence $A = W$, and $F: (W, <) \to (\alpha, \in)$ is the desired order-isomorphism. $\blacksquare$

> [!note] Why the Axiom Schema of Replacement Is Indispensable
> Look closely at the step where we formed $\alpha = \{\gamma_w \mid w \in A\}$. Why couldn't we build $\alpha$ using only Zermelo's axioms (without Replacement)? In Zermelo set theory $\mathsf{Z}$ ($\mathsf{ZFC}$ minus Replacement), we can easily construct the well-ordered set $W = \omega \times \{0, 1\}$ consisting of two consecutive copies of $\omega$, and we can construct every individual ordinal $\omega, \omega + 1, \omega + 2, \dots$ by iterating the successor operation. Yet $\mathsf{Z}$ *cannot* prove that the infinite set $\{\omega, \omega + 1, \omega + 2, \dots\}$ exists! Indeed, in Section 7.2 we will build the stage $V_{\omega + \omega}$ of von Neumann's cumulative hierarchy, which is a model of every axiom of $\mathsf{Z}$ plus AC, contains $W$ and every $\omega + n$, and yet does **not** contain the ordinal $\omega + \omega$. It was precisely to secure the Well-Order Representation Theorem (and Transfinite Recursion) that Abraham Fraenkel and Thoralf Skolem independently added Replacement to Zermelo's axioms in 1922!

Let us work through two concrete examples to sharpen our intuition for both the definition of ordinals and the Well-Order Representation Theorem.

> [!example] Example: Testing Sets for Being Von Neumann Ordinals
> Determine which of the following sets are von Neumann ordinals, checking both transitivity and $\in$-well-ordering explicitly:
> 1. $A = \{0, 1, \{1\}\} = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$,
> 2. $B = \mathcal{P}(2) = \{0, 1, \{1\}, 2\}$,
> 3. $C = \{1\} = \{\{\emptyset\}\}$,
> 4. $D = \{0, 1, 2\} = 3$.

**Solution:**
1. Let us first check whether $A = \{0, 1, \{1\}\}$ is transitive. Its elements are $0 = \emptyset \subseteq A$, $1 = \{0\} \subseteq A$, and $\{1\} \subseteq A$ (since $1 \in A$). Surprisingly, **$A$ is transitive!** Yet $A$ is **not** an ordinal, because $\in$ fails to linearly order $A$: we have $0 \in 1$ and $1 \in \{1\}$, yet $0 \notin \{1\}$ and $\{1\} \notin 0$ (as $0 \neq 1$ and $0 = \emptyset$ has no elements). Thus $\in$ is neither connected nor transitive as a relation on $A$. Notice also that $\{1\} \in A$ is not a transitive set, violating our lemma that every element of an ordinal must be an ordinal.
2. Similarly, every element of $B = \mathcal{P}(2)$ is a subset of $2 = \{0, 1\}$, and since $0, 1 \in B$, every subset of $2$ is a subset of $B$. Thus $B$ is transitive. However, $B$ is **not** an ordinal: the distinct elements $\{1\}$ and $2 = \{0, 1\}$ are $\in$-incomparable ($\{1\} \notin \{0, 1\}$ and $2 \notin \{1\}$), and likewise $0$ and $\{1\}$ are $\in$-incomparable.
3. For $C = \{1\}$, the membership relation $\in_C$ is empty on a one-element set, so $(C, \in)$ is vacuously a strict well-order! Nevertheless, $C$ is **not** an ordinal, because $C$ fails to be transitive: $0 \in 1 \in C$, yet $0 \notin C$.
4. Finally, $D = \{0, 1, 2\} = 3$ is transitive ($0 \subseteq D$, $1 = \{0\} \subseteq D$, $2 = \{0, 1\} \subseteq D$) and strictly well-ordered by $\in$ ($0 \in 1 \in 2$ and $0 \in 2$). Hence $D$ **is** an ordinal. $\blacksquare$

> [!figure] Figure Placeholder: Figure 7.1 - Membership Graphs of Ordinal Candidates
> *2×2 diagnostic comparison of membership graphs for $A = \{0, 1, \{1\}\}$, $B = \mathcal{P}(2)$, $C = \{1\}$, and $D = \{0, 1, 2\} = 3$, testing transitivity and $\in$-well-ordering.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch07 - Ordinal and Cardinal Arithmetic/fig_7_1_ordinal_tests/fig_7_1_ordinal_tests.webp`

> [!example] Example: Computing Order Types of Explicit Well-Orders
> Identify the unique von Neumann ordinal order-isomorphic to each of the following well-ordered sets (denoting the $n$-fold iterate of the successor operation $S$ starting at $\omega$ by $\omega + n$ for each $n \in \omega$):
> 1. $(\omega, \prec_1)$, where $0$ is relocated above all positive natural numbers: $m \prec_1 n$ iff ($m, n > 0$ and $m < n$) or ($m > 0$ and $n = 0$).
> 2. $(\omega \times \{0, 1\}, \prec_2)$, ordered as two consecutive copies of $\omega$: $(m, i) \prec_2 (n, j)$ iff $i < j$ or ($i = j$ and $m < n$).
> 3. $(\omega \times \omega, <_{\mathrm{lex}})$, ordered lexicographically: $(m_1, n_1) <_{\mathrm{lex}} (m_2, n_2)$ iff $m_1 < m_2$ or ($m_1 = m_2$ and $n_1 < n_2$). Show that its order type is strictly greater than $\mathrm{otp}(\omega \times \{0, 1\}, \prec_2)$.

**Solution:**
1. Visually, $(\omega, \prec_1)$ arranges the natural numbers as $1 \prec_1 2 \prec_1 3 \prec_1 \dots \prec_1 0$. Define $f: \omega \to \omega + 1 = \omega \cup \{\omega\}$ by
   $$
   f(k) := \begin{cases} k - 1 & \text{if } k \in \mathbb{N}^+, \\ \omega & \text{if } k = 0. \end{cases}
   $$
   It is immediate that $f$ is a bijection: $f$ maps $\mathbb{N}^+$ bijectively onto $\omega$ and sends $0$ to $\omega$. To check order preservation, take $m \prec_1 n$. If $m, n > 0$ with $m < n$, then $f(m) = m - 1 < n - 1 = f(n)$ in $\omega$; if $m > 0$ and $n = 0$, then $f(m) = m - 1 \in \omega = f(0)$. Thus $f$ is an order-isomorphism, so $\mathrm{otp}(\omega, \prec_1) = \omega + 1$.
2. Define the sequence of ordinals $\gamma_n := \omega + n$ by recursion on $\omega$: $\gamma_0 = \omega$ and $\gamma_{n+1} = S(\gamma_n) = \gamma_n \cup \{\gamma_n\}$. By Replacement, $\{\gamma_n \mid n \in \omega\}$ is a set of ordinals, so its supremum
   $$
   \lambda := \bigcup_{n \in \omega} (\omega + n)
   $$
   is a von Neumann ordinal (which we will formally denote $\omega + \omega$ in Section 7.3). Notice that by induction on $k \in \omega$, $\omega + k = \omega \cup \{\omega + j \mid j < k\}$ (base case $\omega + 0 = \omega$; step $\omega + (k + 1) = (\omega + k) \cup \{\omega + k\}$), so every element of $\lambda$ is either an element of $\omega$ or equals $\omega + n$ for a unique $n \in \omega$. Define $g: \omega \times \{0, 1\} \to \lambda$ by
   $$
   g(m, 0) := m, \qquad g(m, 1) := \omega + m.
   $$
   Every element of $\lambda$ is hit once, so $g$ is bijective. Moreover, for all $m, n \in \omega$, we have $m \in \omega \le \omega + n$ (hence $m \in \omega + n$ since $\omega \in \omega + n$ or $\omega = \omega + n$ and $m \in \omega$), $m < n \implies m \in n$, and $m < n \implies \omega + m \in \omega + n$ (by induction on $n$). Thus $g$ is an order-isomorphism, giving $\mathrm{otp}(\omega \times \{0, 1\}, \prec_2) = \lambda = \bigcup_{n \in \omega} (\omega + n)$.
3. First, $(\omega \times \omega, <_{\mathrm{lex}})$ is well-ordered: given any nonempty $S \subseteq \omega \times \omega$, let $m_0$ be the least first coordinate occurring in $S$, and let $n_0$ be the least second coordinate among pairs $(m_0, n) \in S$; then $(m_0, n_0)$ is the $<_{\mathrm{lex}}$-least element of $S$. By the Well-Order Representation Theorem, $\theta := \mathrm{otp}(\omega \times \omega, <_{\mathrm{lex}})$ is a unique ordinal (which will be $\omega \cdot \omega = \omega^2$ in Section 7.3).

   Observe that the subset $W_2 := \{(m, n) \in \omega \times \omega \mid m < 2\} = \{0, 1\} \times \omega$ is precisely the strict initial segment $I_{(2, 0)}$ of $(\omega \times \omega, <_{\mathrm{lex}})$. Reversing the pair coordinates $(m, n) \mapsto (n, m)$ gives an explicit order-isomorphism between $(I_{(2, 0)}, <_{\mathrm{lex}})$ and $(\omega \times \{0, 1\}, \prec_2)$! Under the unique order-isomorphism $F: (\omega \times \omega, <_{\mathrm{lex}}) \to (\theta, \in)$, the strict initial segment $I_{(2, 0)}$ maps onto the ordinal $F(2, 0) \in \theta$. By uniqueness of order types, $\lambda = F(2, 0) \in \theta$, proving that $\lambda < \theta$! $\blacksquare$

## 7.1 Exercises

### Problem 7.1.1: Transitive Sets, Power Sets, and Hereditary Ordinals

> [!abstract] Problem Statement
> 1. Prove (without using the Axiom of Foundation) that a set $\alpha$ is an ordinal if and only if $\alpha$ is transitive and every element of $\alpha$ is an ordinal.
> 2. Prove that if $X$ is any transitive set, then its power set $\mathcal{P}(X)$ is also a transitive set.
> 3. Determine all ordinals $\alpha$ for which $\mathcal{P}(\alpha)$ is an ordinal, and prove your answer rigorously.

### Problem 7.1.2: Intrinsic Characterization of Limit Ordinals

> [!abstract] Problem Statement
> Prove that an ordinal $\alpha$ is a limit ordinal if and only if $\alpha \neq 0$ and for every $\beta \in \alpha$, we have $\beta + 1 \in \alpha$.

### Problem 7.1.3: Order Types of Subsets of Ordinals

> [!abstract] Problem Statement
> Let $\alpha$ be an ordinal and let $A \subseteq \alpha$ be any subset.
> 1. Prove that $(A, \in)$ is a well-ordered set, and let $\beta := \mathrm{otp}(A, \in)$ with unique order-isomorphism $f: (\beta, \in) \to (A, \in)$.
> 2. Prove that $\xi \le f(\xi)$ for every $\xi < \beta$, and deduce that $\beta \le \alpha$.

### Problem 7.1.4: Intersections and Suprema of Sets of Ordinals

> [!abstract] Problem Statement
> Let $X$ be a nonempty set of ordinals.
> 1. Prove that $\bigcap X$ is an ordinal and that $\bigcap X = \min X$.
> 2. Prove that if $X$ has no greatest element, then $\bigcup X = \sup X$ is a limit ordinal. Conversely, show that every limit ordinal $\lambda$ can be expressed as $\bigcup X$ for a nonempty set $X$ of ordinals having no greatest element.

### Problem 7.1.5: Strictly Increasing Maps Between Ordinals

> [!abstract] Problem Statement
> Let $\alpha$ and $\beta$ be ordinals, and let $f: \alpha \to \beta$ be a strictly increasing function (meaning $\xi < \eta \implies f(\xi) < f(\eta)$ for all $\xi, \eta \in \alpha$).
> 1. Prove that $\xi \le f(\xi)$ for every $\xi < \alpha$.
> 2. Deduce that $\alpha \le \beta$, and show directly from part (1) (without invoking the Rigidity Theorem from Chapter 5) that no ordinal is order-isomorphic to a proper initial segment of itself.

### Problem 7.1.6: Well-Ordered Sums and Lexicographic Products

> [!abstract] Problem Statement
> Let $(W_1, <_1)$ and $(W_2, <_2)$ be well-ordered sets.
> 1. Define the **ordered disjoint sum** $W_1 \sqcup W_2 := (W_1 \times \{0\}) \cup (W_2 \times \{1\})$ with $(x, i) \prec_{\mathrm{sum}} (y, j)$ iff $i < j$, or $i = j = 0$ and $x <_1 y$, or $i = j = 1$ and $x <_2 y$. Prove that $(W_1 \sqcup W_2, \prec_{\mathrm{sum}})$ is well-ordered.
> 2. Define the **lexicographic product** on $W_1 \times W_2$ by $(x_1, y_1) <_{\mathrm{lex}} (x_2, y_2)$ iff $x_1 <_1 x_2$, or $x_1 = x_2$ and $y_1 <_2 y_2$. Prove that $(W_1 \times W_2, <_{\mathrm{lex}})$ is well-ordered.
> 3. Prove that if $(W_1, <_1) \cong (W_1', <_1')$ and $(W_2, <_2) \cong (W_2', <_2')$, then $(W_1 \sqcup W_2, \prec_{\mathrm{sum}}) \cong (W_1' \sqcup W_2', \prec_{\mathrm{sum}}')$ and $(W_1 \times W_2, <_{\mathrm{lex}}) \cong (W_1' \times W_2', <_{\mathrm{lex}}')$. Conclude that the order types of ordered sums and lexicographic products depend solely on $\mathrm{otp}(W_1, <_1)$ and $\mathrm{otp}(W_2, <_2)$.

---

# 7.2 Transfinite Recursion and the Cumulative Hierarchy

In Chapter 4, the Recursion Theorem on $\omega$ was our universal workshop for constructing arithmetic: it allowed us to define $m + n$, $m \cdot n$, and $m^n$ rigorously from the single successor operation. To extend arithmetic—and indeed set-theoretic constructions of every kind—beyond $\omega$ across all of $\mathbf{Ord}$, we need the **Transfinite Recursion Theorem**.

There is a subtle metamathematical twist we must handle with care. Because $\mathbf{Ord}$ is a proper class (by Burali-Forti), a function $F$ whose domain is all of $\mathbf{Ord}$ cannot be a set! Instead, $F$ is a **class function** (or **class operation**): a first-order formula $\Phi(x, y)$ in $\mathcal{L}_\in$ (possibly with set parameters) such that $\mathsf{ZFC}$ proves $\forall x \in \mathbf{Ord} \, \exists! y \, \Phi(x, y)$, abbreviated $F(\alpha) = y$. Even though $F$ itself is a proper class, its restriction $F|_\alpha := \{(\xi, F(\xi)) \mid \xi \in \alpha\}$ to any single ordinal $\alpha$ *is* a genuine set (by Replacement!). That exact interplay between class-level formulas and set-level restrictions makes Transfinite Recursion work seamlessly inside first-order $\mathsf{ZFC}$.

## Transfinite Induction and Transfinite Recursion on $\mathbf{Ord}$

Before proving recursion, let us state the class form of Transfinite Induction on $\mathbf{Ord}$, together with its practical three-case formulation matching the classification of ordinals into zero, successor, and limit.

> [!theorem] Proposition: Transfinite Induction on $\mathbf{Ord}$
> Let $\varphi(x)$ be any first-order formula in $\mathcal{L}_\in$ (possibly with set parameters).
> 1. **General Form:** If for every ordinal $\alpha$, the assumption $\forall \xi < \alpha \, \varphi(\xi)$ implies $\varphi(\alpha)$, then $\varphi(\alpha)$ holds for every ordinal $\alpha$.
> 2. **Three-Case Form:** Suppose that:
>    - *(Base case)* $\varphi(0)$ holds;
>    - *(Successor case)* for every ordinal $\alpha$, $\varphi(\alpha)$ implies $\varphi(\alpha + 1)$;
>    - *(Limit case)* for every limit ordinal $\lambda$, $\bigl(\forall \xi < \lambda \, \varphi(\xi)\bigr)$ implies $\varphi(\lambda)$.
>
>    Then $\varphi(\alpha)$ holds for every ordinal $\alpha$.

**Proof:** For (1), consider the definable class $\mathbf{C} := \{\alpha \in \mathbf{Ord} \mid \neg \varphi(\alpha)\}$. If $\mathbf{C}$ is nonempty, then by the Well-Ordering Principle for $\mathbf{Ord}$ (Section 7.1), $\mathbf{C}$ has a least element $\alpha_0$. By minimality of $\alpha_0$, every $\xi < \alpha_0$ satisfies $\varphi(\xi)$; by hypothesis, this forces $\varphi(\alpha_0)$, contradicting $\alpha_0 \in \mathbf{C}$. Hence $\mathbf{C} = \emptyset$, so $\varphi(\alpha)$ holds for all $\alpha \in \mathbf{Ord}$.

For (2), let $\alpha$ be any ordinal and assume $\forall \xi < \alpha \, \varphi(\xi)$. By our classification of ordinals, $\alpha$ is either $0$ (then $\varphi(0)$ holds by the base case), a successor $\beta + 1$ (then $\beta < \alpha$ gives $\varphi(\beta)$, whence $\varphi(\beta + 1)$ holds by the successor case), or a limit ordinal (then $\varphi(\alpha)$ holds by the limit case). Applying (1) completes the proof. $\blacksquare$

Now suppose we are given a rule $G$ that computes the value $F(\alpha)$ from the entire previous history $F|_\alpha$ of values already assigned to all $\xi < \alpha$. Does such a class function $F$ exist, and is it unique? Just as in Chapter 4's proof of recursion on $\omega$, the secret is to build genuine *set-sized* approximating functions $f_\alpha$ on each initial segment $\alpha$, prove they agree wherever they overlap, and glue them together at limit stages using Replacement!

> [!theorem] Theorem: Transfinite Recursion Theorem on $\mathbf{Ord}$
> Let $G$ be a class operation (defined by a first-order formula $\Psi(h, y)$ such that $\forall h \exists! y \, \Psi(h, y)$, abbreviated $y = G(h)$). Then there exists a **unique** class function $F$ with domain $\mathbf{Ord}$ such that for every ordinal $\alpha$,
> $$
> F(\alpha) = G(F|_\alpha),
> $$
> where $F|_\alpha := \{(\xi, F(\xi)) \mid \xi \in \alpha\}$ is a set.

**Proof:** For any ordinal $\alpha$, call a function $f$ (a set!) with domain $\alpha$ an **$\alpha$-approximation** if for every $\xi < \alpha$,
$$
f(\xi) = G(f|_\xi).
$$
We proceed in three clean steps.

*Step 1 (Coherence and uniqueness of approximations):* Suppose $f$ is an $\alpha$-approximation and $g$ is a $\beta$-approximation with $\alpha \le \beta$. We claim that $g|_\alpha = f$. Indeed, if $g|_\alpha \neq f$, then $\{\xi \in \alpha \mid f(\xi) \neq g(\xi)\}$ is a nonempty subset of $\alpha$, so it has a least element $\xi_0 < \alpha$. By minimality of $\xi_0$, we have $f(\eta) = g(\eta)$ for every $\eta < \xi_0$, meaning $f|_{\xi_0} = g|_{\xi_0}$. Therefore
$$
f(\xi_0) = G(f|_{\xi_0}) = G(g|_{\xi_0}) = g(\xi_0),
$$
a contradiction! In particular, setting $\alpha = \beta$, there is at most one $\alpha$-approximation for each ordinal $\alpha$.

*Step 2 (Existence of approximations for every ordinal $\alpha$):* We prove by Three-Case Transfinite Induction on $\alpha$ that there exists an (automatically unique) $\alpha$-approximation $f_\alpha$.
- *Base case ($\alpha = 0 = \emptyset$):* The empty function $f_0 := \emptyset$ has domain $0$ and vacuously satisfies $f_0(\xi) = G(f_0|_\xi)$ for all $\xi \in 0$.
- *Successor case ($\alpha = \beta + 1$):* By the induction hypothesis, there exists a unique $\beta$-approximation $f_\beta$. Define the set
  $$
  f_{\beta+1} := f_\beta \cup \{(\beta, G(f_\beta))\}.
  $$
  Since $\beta \notin \beta = \mathrm{dom}(f_\beta)$, $f_{\beta+1}$ is a function with domain $\beta \cup \{\beta\} = \beta + 1$. For any $\xi < \beta$, $f_{\beta+1}|_\xi = f_\beta|_\xi$, so $f_{\beta+1}(\xi) = f_\beta(\xi) = G(f_\beta|_\xi) = G(f_{\beta+1}|_\xi)$; and for $\xi = \beta$, $f_{\beta+1}|_\beta = f_\beta$, so $f_{\beta+1}(\beta) = G(f_\beta) = G(f_{\beta+1}|_\beta)$. Thus $f_{\beta+1}$ is a $(\beta + 1)$-approximation.
- *Limit case ($\lambda$ a limit ordinal):* By the induction hypothesis, for every $\beta < \lambda$ there exists a unique $\beta$-approximation $f_\beta$. Applying the **Axiom Schema of Replacement** to the domain set $\lambda$ and the functional relation $\beta \mapsto f_\beta$, we obtain the set $\mathcal{A} := \{f_\beta \mid \beta < \lambda\}$. By the Axiom of Union,
  $$
  f_\lambda := \bigcup \mathcal{A} = \bigcup_{\beta < \lambda} f_\beta
  $$
  is a set of ordered pairs. By Step 1, any two functions $f_\beta, f_\gamma \in \mathcal{A}$ agree on $\min(\beta, \gamma)$, so $f_\lambda$ is single-valued (a function!). Its domain is $\bigcup_{\beta < \lambda} \beta = \bigcup \lambda = \lambda$ (since $\lambda$ is a limit ordinal). Finally, let $\xi \in \lambda$. Because $\lambda = \bigcup \lambda$, there exists $\beta \in \lambda$ such that $\xi \in \beta$. Since $f_\beta \subseteq f_\lambda$ and $\mathrm{dom}(f_\beta) = \beta$, we have $f_\lambda|_\xi = f_\beta|_\xi$ and $f_\lambda(\xi) = f_\beta(\xi) = G(f_\beta|_\xi) = G(f_\lambda|_\xi)$. Hence $f_\lambda$ is a $\lambda$-approximation!

*Step 3 (Defining $F$ globally and proving uniqueness):* Define the class function $F$ on $\mathbf{Ord}$ by the first-order formula
$$
F(\alpha) = y \iff \exists f \, \bigl(f \text{ is an } (\alpha + 1)\text{-approximation} \land f(\alpha) = y\bigr).
$$
By Steps 1 and 2, for each $\alpha \in \mathbf{Ord}$ there is a unique $(\alpha + 1)$-approximation $f_{\alpha+1}$, so $F(\alpha) = f_{\alpha+1}(\alpha) = G(f_\alpha)$ is uniquely defined! Moreover, for every $\xi < \alpha$, Step 1 guarantees $f_{\xi+1}(\xi) = f_\alpha(\xi)$, which means $F|_\alpha = f_\alpha$ is a genuine set. Therefore
$$
F(\alpha) = G(f_\alpha) = G(F|_\alpha)
$$
for every ordinal $\alpha$.

For uniqueness, suppose $F'$ is another class function on $\mathbf{Ord}$ satisfying $F'(\alpha) = G(F'|_\alpha)$ for all $\alpha$. If $F \neq F'$, let $\alpha_0$ be the least ordinal with $F(\alpha_0) \neq F'(\alpha_0)$. Then $F|_{\alpha_0} = F'|_{\alpha_0}$, so $F(\alpha_0) = G(F|_{\alpha_0}) = G(F'|_{\alpha_0}) = F'(\alpha_0)$, a contradiction. $\blacksquare$

In practice, almost every transfinite recursion in mathematics splits naturally according to the three kinds of ordinals: an initial value at $0$, a step rule from $\alpha$ to $\alpha + 1$, and a limit rule at every limit ordinal $\lambda$. Let us package this as an immediate corollary so we can deploy it cleanly throughout the rest of the book.

> [!theorem] Corollary: Three-Case Transfinite Recursion
> Let $a$ be a set, and let $H(x, y)$ and $L(x, y)$ be class operations. Then there exists a **unique** class function $F$ with domain $\mathbf{Ord}$ such that:
> 1. $F(0) = a$;
> 2. $F(\alpha + 1) = H(\alpha, F(\alpha))$ for every ordinal $\alpha$;
> 3. $F(\lambda) = L(\lambda, F|_\lambda)$ for every limit ordinal $\lambda$.
>
> In particular, when $L(\lambda, h) := \bigcup_{\beta < \lambda} h(\beta)$, the limit clause reads $F(\lambda) = \bigcup_{\beta < \lambda} F(\beta)$.

**Proof:** Define a single class operation $G(h)$ by cases on the set $h$:
$$
G(h) := \begin{cases}
a & \text{if } h = \emptyset, \\
H(\beta, h(\beta)) & \text{if } h \text{ is a function with } \mathrm{dom}(h) = \beta + 1 \text{ for some } \beta \in \mathbf{Ord}, \\
L(\lambda, h) & \text{if } h \text{ is a function with } \mathrm{dom}(h) = \lambda \text{ a limit ordinal}, \\
\emptyset & \text{otherwise.}
\end{cases}
$$
Since the cases are mutually exclusive and first-order definable (remember $\beta = \bigcup \mathrm{dom}(h)$ in the successor case!), $G$ is a well-defined class operation. Applying the Transfinite Recursion Theorem to $G$ produces the unique class function $F$ satisfying clauses (1)–(3). $\blacksquare$

## Von Neumann's Cumulative Hierarchy $V_\alpha$

Back in Chapter 3, we motivated the axioms of $\mathsf{ZFC}$ through the intuitive picture of the **iterative conception of set**: we begin with nothing at stage $0$, form all possible subsets at each successor stage, and gather everything constructed so far at each limit stage. Now that we possess both ordinals and Three-Case Transfinite Recursion, we can make that picture completely rigorous inside $\mathsf{ZFC}$ itself!

> [!abstract] Definition: Von Neumann's Cumulative Hierarchy
> By Three-Case Transfinite Recursion on $\mathbf{Ord}$, define the class function $\alpha \mapsto V_\alpha$ by:
> $$
> \begin{aligned}
> V_0 &:= \emptyset, \\
> V_{\alpha+1} &:= \mathcal{P}(V_\alpha), \\
> V_\lambda &:= \bigcup_{\beta < \lambda} V_\beta \qquad (\lambda \text{ a limit ordinal}).
> \end{aligned}
> $$
> We denote by $V_{\mathrm{wf}} := \bigcup_{\alpha \in \mathbf{Ord}} V_\alpha := \{x \mid \exists \alpha \in \mathbf{Ord} \, (x \in V_\alpha)\}$ the class of **well-founded sets** (the **von Neumann universe**).

Wait: notice how every stage $V_\alpha$ is a genuine set, built solely using Empty Set, Power Set, Replacement, and Union! Before connecting $V_{\mathrm{wf}}$ to the Axiom of Foundation, let us establish the basic structural properties of the stages $V_\alpha$.

> [!theorem] Proposition: Basic Properties of the Cumulative Hierarchy
> For all ordinals $\alpha$ and $\beta$:
> 1. $V_\alpha$ is a transitive set.
> 2. If $\alpha \le \beta$, then $V_\alpha \subseteq V_\beta$.
> 3. $\alpha \subseteq V_\alpha$ and $\alpha \in V_{\alpha+1}$.

**Proof:**
1. We argue by Three-Case Transfinite Induction on $\alpha$.
   - *Base case:* $V_0 = \emptyset$ is vacuously transitive.
   - *Successor case:* Assume $V_\alpha$ is transitive, and let $x \in y \in V_{\alpha+1} = \mathcal{P}(V_\alpha)$. Then $y \subseteq V_\alpha$, so $x \in V_\alpha$. Because $V_\alpha$ is transitive, $x \subseteq V_\alpha$, which means $x \in \mathcal{P}(V_\alpha) = V_{\alpha+1}$. Thus $V_{\alpha+1}$ is transitive.
   - *Limit case:* Assume $V_\beta$ is transitive for all $\beta < \lambda$. If $x \in y \in V_\lambda = \bigcup_{\beta < \lambda} V_\beta$, then $y \in V_\beta$ for some $\beta < \lambda$; by transitivity of $V_\beta$, $x \in V_\beta \subseteq V_\lambda$. Thus $V_\lambda$ is transitive.
2. We prove $\forall \alpha \le \beta \, (V_\alpha \subseteq V_\beta)$ by Three-Case Transfinite Induction on $\beta$.
   - *Base case ($\beta = 0$):* $\alpha \le 0$ forces $\alpha = 0$, trivial.
   - *Successor case ($\beta = \gamma + 1$):* First observe that $V_\gamma \subseteq V_{\gamma+1}$: if $x \in V_\gamma$, then by part (1) $x \subseteq V_\gamma$, so $x \in \mathcal{P}(V_\gamma) = V_{\gamma+1}$. Now if $\alpha \le \gamma + 1$, then either $\alpha = \gamma + 1$ (trivial) or $\alpha \le \gamma$, in which case the induction hypothesis gives $V_\alpha \subseteq V_\gamma \subseteq V_{\gamma+1}$.
   - *Limit case ($\beta = \lambda$):* If $\alpha = \lambda$, trivial; if $\alpha < \lambda$, then $V_\alpha \subseteq \bigcup_{\xi < \lambda} V_\xi = V_\lambda$ directly by definition of union.
3. We prove $\alpha \subseteq V_\alpha$ by Three-Case Transfinite Induction on $\alpha$ (from which $\alpha \in \mathcal{P}(V_\alpha) = V_{\alpha+1}$ follows immediately).
   - *Base case:* $0 = \emptyset \subseteq V_0$.
   - *Successor case:* Assume $\alpha \subseteq V_\alpha$. Then $\alpha \in \mathcal{P}(V_\alpha) = V_{\alpha+1}$, and by part (2) $\alpha \subseteq V_\alpha \subseteq V_{\alpha+1}$. Hence $\alpha + 1 = \alpha \cup \{\alpha\} \subseteq V_{\alpha+1}$.
   - *Limit case:* Assume $\beta \subseteq V_\beta$ for all $\beta < \lambda$. Take any $\gamma \in \lambda$. Since $\lambda = \bigcup \lambda$, there exists $\beta \in \lambda$ with $\gamma \in \beta$. Then $\gamma \in \beta \subseteq V_\beta \subseteq V_\lambda$. Therefore $\lambda \subseteq V_\lambda$. $\blacksquare$

Every set $x \in V_{\mathrm{wf}}$ first appears at a definite birth stage in this hierarchy! That exact birth stage is called the **rank** of $x$.

> [!abstract] Definition: Rank of a Well-Founded Set
> For any set $x \in V_{\mathrm{wf}}$, the **rank** of $x$, denoted $\mathrm{rank}(x)$, is the least ordinal $\alpha$ such that $x \in V_{\alpha+1}$—equivalently (since $V_{\alpha+1} = \mathcal{P}(V_\alpha)$), the least ordinal $\alpha$ such that $x \subseteq V_\alpha$.

Notice that a set $x \in V_{\mathrm{wf}}$ cannot appear for the very first time at a limit stage $V_\lambda$: if $x \in V_\lambda = \bigcup_{\beta < \lambda} V_\beta$, then $x$ was already present in some earlier $V_\beta$ (and hence $x \subseteq V_\beta$, giving $\mathrm{rank}(x) \le \beta < \lambda$). More generally, for *any* ordinal $\beta$, $x \in V_\beta$ implies $\mathrm{rank}(x) < \beta$: this is vacuous for $\beta = 0$, immediate for $\beta = \delta + 1$ by definition of rank, and just verified for limit $\beta$. Conversely, if $\mathrm{rank}(x) = \gamma < \beta$, then $\gamma + 1 \le \beta$, so $x \in V_{\gamma+1} \subseteq V_\beta$. Thus we obtain a crystal-clear characterization:
$$
x \in V_\beta \iff \mathrm{rank}(x) < \beta
$$
for every $x \in V_{\mathrm{wf}}$ and every ordinal $\beta$.

## Foundation and the Universe of All Sets

Does *every* set in our universe live inside the cumulative hierarchy $V_{\mathrm{wf}}$? Think back to Chapter 3: could there exist an exotic set $x = \{x\}$, or an infinite descending membership chain $\dots \in x_2 \in x_1 \in x_0$? Notice that any such set could *never* belong to $V_{\mathrm{wf}}$, because if $y \in x \in V_{\mathrm{wf}}$ then $y \in V_{\mathrm{rank}(x)}$ forces $\mathrm{rank}(y) < \mathrm{rank}(x)$, and there is no infinite strictly descending chain of ordinals! Remarkably, the Axiom of Foundation is **precisely** the statement that no sets exist outside von Neumann's cumulative hierarchy.

To prove this equivalence cleanly, we first record a tiny, universally useful construction (available in $\mathsf{ZFC}^-$): wrapping any set $x$ inside a transitive set. Given any set $x$, define a sequence of sets $\langle T_n \rangle_{n \in \omega}$ by ordinary recursion on $\omega$:
$$
T_0 := x, \qquad T_{n+1} := \bigcup T_n.
$$
By Replacement and Union, the **transitive closure** of $x$,
$$
\mathrm{TC}(x) := \bigcup_{n \in \omega} T_n,
$$
is a set containing $x = T_0$ as a subset. Moreover, $\mathrm{TC}(x)$ is transitive: if $z \in y \in \mathrm{TC}(x)$, then $y \in T_n$ for some $n \in \omega$, whence $z \in \bigcup T_n = T_{n+1} \subseteq \mathrm{TC}(x)$. (In Problem 7.2.5 you will show that $\mathrm{TC}(x)$ is the smallest transitive superset of $x$.)

Now watch how smoothly $\mathrm{TC}$ unlocks the equivalence between Foundation and the cumulative hierarchy!

> [!theorem] Theorem: Foundation Is Equivalent to $V = \bigcup_{\alpha \in \mathbf{Ord}} V_\alpha$
> Working in $\mathsf{ZFC}^-$ ($\mathsf{ZFC}$ without the Axiom of Foundation), the Axiom of Foundation holds if and only if every set belongs to $V_{\mathrm{wf}} = \bigcup_{\alpha \in \mathbf{Ord}} V_\alpha$.

**Proof:**
*($\Leftarrow$)* Assume every set belongs to $V_{\mathrm{wf}}$, so every set has a well-defined ordinal rank. Let $A$ be any nonempty set. By Replacement, the set of ordinals $R := \{\mathrm{rank}(x) \mid x \in A\}$ is a nonempty set of ordinals, so it has a least element $\mu := \min R$. Choose $m \in A$ with $\mathrm{rank}(m) = \mu$. We claim that $m \cap A = \emptyset$. Take any $y \in m$. Since $\mathrm{rank}(m) = \mu$, we have $m \subseteq V_\mu$, so $y \in V_\mu$. By our equivalence above, $y \in V_\mu$ implies $\mathrm{rank}(y) < \mu = \min R$, which forces $y \notin A$. Thus $m \cap A = \emptyset$, establishing the Axiom of Foundation!

*($\Rightarrow$)* Assume the Axiom of Foundation, and suppose toward a contradiction that there exists a set $x \notin V_{\mathrm{wf}}$. Form the transitive set $T := \mathrm{TC}(\{x\})$. Since $\{x\} \subseteq T$, we have $x \in T$. Note that "$y \in V_{\mathrm{wf}}$" is expressible by a first-order formula in $\mathcal{L}_\in$ (via the existence of an ordinal $\alpha$ and the unique $(\alpha + 1)$-approximation for the cumulative hierarchy with $y \in f(\alpha)$). Hence, by the Axiom Schema of Separation,
$$
B := \{y \in T \mid y \notin V_{\mathrm{wf}}\}
$$
is a set. Because $x \in T$ and $x \notin V_{\mathrm{wf}}$, we have $x \in B$, so $B$ is nonempty.

By the Axiom of Foundation, there exists $m \in B$ such that $m \cap B = \emptyset$. Take any element $y \in m$. Since $m \in B \subseteq T$ and $T$ is transitive, we have $y \in T$. Because $m \cap B = \emptyset$, we know $y \notin B$, and since $y \in T$, this forces $y \in V_{\mathrm{wf}}$! Thus every $y \in m$ has a well-defined ordinal $\mathrm{rank}(y)$. By Replacement, the collection
$$
S := \{\mathrm{rank}(y) + 1 \mid y \in m\}
$$
is a set of ordinals, so $\alpha := \bigcup S = \sup S$ is an ordinal. For every $y \in m$, we have $\mathrm{rank}(y) + 1 \le \alpha$, whence $y \in V_{\mathrm{rank}(y)+1} \subseteq V_\alpha$. Consequently, $m \subseteq V_\alpha$, which means $m \in \mathcal{P}(V_\alpha) = V_{\alpha+1} \subseteq V_{\mathrm{wf}}$, contradicting $m \in B$!

Therefore no set can lie outside $V_{\mathrm{wf}}$, proving that $V = \bigcup_{\alpha \in \mathbf{Ord}} V_\alpha$. $\blacksquare$

This theorem closes a major conceptual loop opened back in Chapter 3: in $\mathsf{ZFC}$, the entire mathematical universe $V$ is *literally* the cumulative hierarchy $\bigcup_{\alpha \in \mathbf{Ord}} V_\alpha$, stratified cleanly by ordinal rank!

Let us explore the first few stages of $V_\alpha$ and compute the rank of every ordinal in two worked examples.

> [!example] Example: Computing the Finite Stages $V_0, V_1, V_2, V_3$ and Their Cardinalities
> Explicitly list all elements of $V_0, V_1, V_2$, and $V_3$, and prove by induction that for every $n \in \omega$, $V_n$ is finite with cardinality satisfying the recurrence $|V_0| = 0$ and $|V_{n+1}| = 2^{|V_n|}$. Compute $|V_4|$ and $|V_5|$.

**Solution:**
Applying $V_0 = \emptyset$ and $V_{n+1} = \mathcal{P}(V_n)$ step by step (using $0 = \emptyset$, $1 = \{0\}$, and $2 = \{0, 1\}$):
- $V_0 = \emptyset$ ($0$ elements).
- $V_1 = \mathcal{P}(\emptyset) = \{\emptyset\} = \{0\} = 1$ ($1$ element).
- $V_2 = \mathcal{P}(\{0\}) = \{\emptyset, \{0\}\} = \{0, 1\} = 2$ ($2$ elements).
- $V_3 = \mathcal{P}(\{0, 1\}) = \{\emptyset, \{0\}, \{1\}, \{0, 1\}\} = \{0, 1, \{1\}, 2\}$ ($4$ elements).

Notice that $V_3 = \mathcal{P}(2)$ is the very first stage that is *not* an ordinal, since the non-ordinal $\{1\}$ appears at rank $2$!

To prove the cardinality formula for all $n \in \omega$, we use induction on $n$. For $n = 0$, $V_0 = \emptyset$ is finite with $|V_0| = 0$. If $V_n$ is finite with $|V_n| = k$, then by Chapter 4's cardinality theorem for finite power sets, $V_{n+1} = \mathcal{P}(V_n)$ is finite with $|V_{n+1}| = 2^{|V_n|}$. Consequently:
$$
|V_4| = 2^{|V_3|} = 2^4 = 16, \qquad |V_5| = 2^{|V_4|} = 2^{16} = 65{,}536,
$$
and $|V_6| = 2^{65{,}536}$—a number with nearly twenty thousand decimal digits! Even at finite stages, the cumulative hierarchy explodes at power-tower speed. $\blacksquare$

> [!example] Example: The Rank of Every Ordinal
> Prove that for every ordinal $\alpha$, $\mathrm{rank}(\alpha) = \alpha$, and deduce that $\alpha \notin V_\alpha$ and $\mathbf{Ord} \cap V_\alpha = \alpha$.

**Solution:**
We prove $\mathrm{rank}(\alpha) = \alpha$ by Transfinite Induction on $\alpha$. Fix an ordinal $\alpha$, and assume that $\mathrm{rank}(\xi) = \xi$ holds for every ordinal $\xi < \alpha$.

By our Basic Properties Proposition, we already know $\alpha \subseteq V_\alpha$, which by definition of rank immediately yields $\mathrm{rank}(\alpha) \le \alpha$. Suppose toward a contradiction that $\gamma := \mathrm{rank}(\alpha) < \alpha$. Then $\gamma \in \alpha$, and by definition of rank, $\alpha \subseteq V_\gamma$. Combining these two facts gives $\gamma \in V_\gamma$. However, we proved above that for any set $x \in V$ and any ordinal $\beta$, $x \in V_\beta \iff \mathrm{rank}(x) < \beta$. Applying this to $x = \gamma$ and $\beta = \gamma$ yields $\mathrm{rank}(\gamma) < \gamma$. Yet since $\gamma < \alpha$, the induction hypothesis gives $\mathrm{rank}(\gamma) = \gamma$, contradicting $\mathrm{rank}(\gamma) < \gamma$! Therefore $\mathrm{rank}(\alpha) = \alpha$.

Now the two deductions follow immediately:
1. Since $x \in V_\alpha \iff \mathrm{rank}(x) < \alpha$, putting $x = \alpha$ gives $\alpha \in V_\alpha \iff \alpha < \alpha$, which is false; hence $\alpha \notin V_\alpha$.
2. For any ordinal $\beta$, $\beta \in V_\alpha \iff \mathrm{rank}(\beta) < \alpha \iff \beta < \alpha \iff \beta \in \alpha$. Thus $\mathbf{Ord} \cap V_\alpha = \alpha$.

In other words, the ordinals form the exact central spine of von Neumann's cumulative hierarchy: the ordinal $\alpha$ itself consists precisely of all ordinals constructed strictly prior to stage $\alpha$! $\blacksquare$

> [!figure] Figure Placeholder: Figure 7.2 - Von Neumann's Cumulative Hierarchy $V_\alpha$ and the Ordinal Spine
> *Animated V-cone construction of stages $V_0$ through $V_5$, limit stage $V_\omega$, and general stage $V_\alpha$ with cardinalities $|V_{n+1}| = 2^{|V_n|}$, highlighting the first non-ordinal $\{1\} \in V_3$ and the central spine $\mathbf{Ord} \cap V_\alpha = \alpha$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch07 - Ordinal and Cardinal Arithmetic/fig_7_2_cumulative_hierarchy/fig_7_2_cumulative_hierarchy.webm`

## 7.2 Exercises

### Problem 7.2.1: Recursive Formula for Rank

> [!abstract] Problem Statement
> Prove that for every set $x$ in $\mathsf{ZFC}$,
> $$
> \mathrm{rank}(x) = \sup\{\mathrm{rank}(y) + 1 \mid y \in x\} = \bigcup\{\mathrm{rank}(y) + 1 \mid y \in x\}.
> $$
> Use this formula to verify directly that if $y \in x$, then $\mathrm{rank}(y) < \mathrm{rank}(x)$, and if $y \subseteq x$, then $\mathrm{rank}(y) \le \mathrm{rank}(x)$.

### Problem 7.2.2: Rank Calculus for Set-Theoretic Operations

> [!abstract] Problem Statement
> Let $a, b, x$ be arbitrary sets in $\mathsf{ZFC}$. Compute the exact rank of each of the following sets in terms of $\mathrm{rank}(a)$, $\mathrm{rank}(b)$, and $\mathrm{rank}(x)$, proving each identity rigorously:
> 1. The unordered pair $\{a, b\}$;
> 2. The Kuratowski ordered pair $(a, b) = \{\{a\}, \{a, b\}\}$;
> 3. The power set $\mathcal{P}(x)$;
> 4. The union $\bigcup x$: prove that $\mathrm{rank}(\bigcup x) \le \mathrm{rank}(x)$, and construct explicit sets $x_1$ and $x_2$ demonstrating that both equality and strict inequality can occur.

### Problem 7.2.3: Hereditarily Finite Sets and the Model $V_\omega$

> [!abstract] Problem Statement
> Call a set $x$ **hereditarily finite** if its transitive closure $\mathrm{TC}(\{x\})$ is finite (equivalently, $x$ is finite, every element of $x$ is finite, every element of an element of $x$ is finite, and so forth).
> 1. Prove that $V_\omega = \bigcup_{n \in \omega} V_n$ is precisely the set of all hereditarily finite sets.
> 2. Verify that when $\in$ is restricted to $V_\omega$, the universe $V_\omega$ satisfies Extensionality, Empty Set, Pairing, Union, Power Set, Separation, Replacement, Foundation, and the Axiom of Choice (i.e., whenever the hypotheses of each axiom lie in $V_\omega$, the set asserted to exist also lies in $V_\omega$), yet $V_\omega$ does **not** satisfy the Axiom of Infinity.

### Problem 7.2.4: The Normal Function Fixed-Point Lemma

> [!abstract] Problem Statement
> A class function $F: \mathbf{Ord} \to \mathbf{Ord}$ is called **normal** if it is:
> - *strictly increasing:* $\alpha < \beta \implies F(\alpha) < F(\beta)$ for all $\alpha, \beta \in \mathbf{Ord}$, and
> - *continuous at limit ordinals:* $F(\lambda) = \sup_{\xi < \lambda} F(\xi)$ for every limit ordinal $\lambda$.
>
> Prove that every normal function $F: \mathbf{Ord} \to \mathbf{Ord}$ has arbitrarily large fixed points: for every ordinal $\alpha$, there exists an ordinal $\gamma \ge \alpha$ such that $F(\gamma) = \gamma$. Moreover, prove that if we define $\alpha_0 := \alpha$ and $\alpha_{n+1} := F(\alpha_n)$ for all $n \in \omega$, then $\gamma := \sup_{n \in \omega} \alpha_n$ is the **least** fixed point of $F$ greater than or equal to $\alpha$.

### Problem 7.2.5: Universal Property of Transitive Closure

> [!abstract] Problem Statement
> Let $x$ be any set, and let $\mathrm{TC}(x) := \bigcup_{n \in \omega} T_n$ (where $T_0 = x$ and $T_{n+1} = \bigcup T_n$) be its transitive closure constructed in Section 7.2. Prove that:
> 1. $\mathrm{TC}(x)$ is the $\subseteq$-least transitive set containing $x$ as a subset (i.e., if $M$ is any transitive set with $x \subseteq M$, then $\mathrm{TC}(x) \subseteq M$).
> 2. $\mathrm{TC}(x) = x \cup \bigcup_{y \in x} \mathrm{TC}(y)$.
> 3. $\mathrm{rank}(\mathrm{TC}(x)) = \mathrm{rank}(x)$.

### Problem 7.2.6: The $\in$-Recursion Theorem

> [!abstract] Problem Statement
> Let $G$ be a class operation defined on all sets. Using the Cumulative Hierarchy $V = \bigcup_{\alpha \in \mathbf{Ord}} V_\alpha$, prove that there exists a **unique** class function $F$ defined on all sets such that for every set $x$,
> $$
> F(x) = G(F|_x),
> $$
> where $F|_x := \{(y, F(y)) \mid y \in x\}$. (Notice that the rank recursion of Problem 7.2.1 is an instance of $\in$-Recursion!)

---

# 7.3 Ordinal Arithmetic and Cantor Normal Form

We are now ready to do genuine arithmetic with transfinite ordinals! Just as Peano's recursion equations on $\omega$ defined addition, multiplication, and exponentiation for natural numbers, Three-Case Transfinite Recursion on the right-hand argument extends all three operations across the entire class $\mathbf{Ord}$. Yet the moment we cross $\omega$, something thrilling happens: arithmetic sheds its familiar commutative symmetry and reveals a subtle, order-sensitive algebra whose normal form unlocks deep structures all the way to Gödel's incompleteness theorems and Gentzen's consistency proof.

## Recursive Definitions and Order-Type Interpretations

> [!abstract] Definition: Ordinal Addition, Multiplication, and Exponentiation
> Fix an ordinal $\alpha$. Using Three-Case Transfinite Recursion on the right-hand variable $\beta \in \mathbf{Ord}$, we define:
>
> 1. **Ordinal Addition ($\alpha + \beta$):**
> $$
> \begin{aligned}
> \alpha + 0 &:= \alpha, \\
> \alpha + (\beta + 1) &:= (\alpha + \beta) + 1, \\
> \alpha + \lambda &:= \sup_{\xi < \lambda} (\alpha + \xi) = \bigcup_{\xi < \lambda} (\alpha + \xi) \qquad (\lambda \text{ a limit ordinal}).
> \end{aligned}
> $$
> 2. **Ordinal Multiplication ($\alpha \cdot \beta$):**
> $$
> \begin{aligned}
> \alpha \cdot 0 &:= 0, \\
> \alpha \cdot (\beta + 1) &:= (\alpha \cdot \beta) + \alpha, \\
> \alpha \cdot \lambda &:= \sup_{\xi < \lambda} (\alpha \cdot \xi) = \bigcup_{\xi < \lambda} (\alpha \cdot \xi) \qquad (\lambda \text{ a limit ordinal}).
> \end{aligned}
> $$
> 3. **Ordinal Exponentiation ($\alpha^\beta$):**
>    - For $\alpha > 0$:
> $$
> \begin{aligned}
> \alpha^0 &:= 1, \\
> \alpha^{\beta + 1} &:= \alpha^\beta \cdot \alpha, \\
> \alpha^\lambda &:= \sup_{\xi < \lambda} \alpha^\xi = \bigcup_{\xi < \lambda} \alpha^\xi \qquad (\lambda \text{ a limit ordinal}).
> \end{aligned}
> $$
>    - For $\alpha = 0$: $0^0 := 1$, and $0^\beta := 0$ for all $\beta > 0$.

> [!warning] A Subtlety at Base Zero
> Why did we separate out $\alpha = 0$ in the limit clause of ordinal exponentiation? Look closely! Since $0^0 = 1$ while $0^1 = 0, 0^2 = 0, \dots$, taking the naive supremum $\sup_{\xi < \omega} 0^\xi$ *including* $\xi = 0$ would yield $\max\{1, 0\} = 1$ instead of $0$! Equivalently, one may write a single unified limit clause $\alpha^\lambda := \sup_{0 < \xi < \lambda} \alpha^\xi$ for all $\alpha \in \mathbf{Ord}$: when $\alpha = 0$ this gives $\sup\{0\} = 0$, and when $\alpha \ge 1$ we have $\alpha^1 = \alpha \ge 1 = \alpha^0$, so dropping $\xi = 0$ does not change the supremum.

First, notice two immediate sanity checks. When $\beta = 1 = 0 + 1$, the recursive definition gives $\alpha + 1 = (\alpha + 0) + 1 = S(\alpha)$, so our new addition is 100% consistent with our earlier successor notation $\alpha + 1$. Second, restricting $\alpha$ and $\beta$ to $\omega$ never triggers the limit clause, so ordinal $+$, $\cdot$, and exponentiation coincide identically with natural number arithmetic from Chapter 4!

Before we prove algebraic identities, let us give $\alpha + \beta$ and $\alpha \cdot \beta$ concrete geometric meaning as order types of well-ordered sets! Watch the order of factors in multiplication carefully—it is the single most common source of confusion in ordinal arithmetic.

> [!theorem] Proposition: Order-Type Interpretations of Ordinal Sum and Product
> For all ordinals $\alpha$ and $\beta$:
> 1. $\alpha + \beta$ is the order type of the ordered disjoint sum $S(\alpha, \beta) := ((\alpha \times \{0\}) \cup (\beta \times \{1\}), \prec_{\mathrm{sum}})$, where $(x, i) \prec_{\mathrm{sum}} (y, j) \iff i < j \lor (i = j \land x < y)$ ("$\alpha$ followed by $\beta$").
> 2. $\alpha \cdot \beta$ is the order type of the **reverse-lexicographic** product $P(\alpha, \beta) := (\alpha \times \beta, \prec_{\mathrm{revlex}})$, where $(\xi_1, \eta_1) \prec_{\mathrm{revlex}} (\xi_2, \eta_2) \iff \eta_1 < \eta_2 \lor (\eta_1 = \eta_2 \land \xi_1 < \xi_2)$ ("$\beta$ consecutive copies of $\alpha$", equivalently the ordinary lexicographic product $(\beta \times \alpha, <_{\mathrm{lex}})$).

**Proof:** Fix an ordinal $\alpha$; we prove both claims by Three-Case Transfinite Induction on $\beta$.

1. For $\beta = 0$, $S(\alpha, 0) = \alpha \times \{0\} \cong \alpha = \alpha + 0$.

   Suppose $\mathrm{otp}(S(\alpha, \beta)) = \alpha + \beta$, via an order-isomorphism $f_\beta: S(\alpha, \beta) \to \alpha + \beta$. Then $S(\alpha, \beta + 1) = S(\alpha, \beta) \cup \{(\beta, 1)\}$, where $(\beta, 1)$ sits strictly above every element of $S(\alpha, \beta)$. Extending $f_\beta$ by mapping $(\beta, 1) \mapsto \alpha + \beta$ produces an order-isomorphism $S(\alpha, \beta + 1) \to (\alpha + \beta) \cup \{\alpha + \beta\} = (\alpha + \beta) + 1 = \alpha + (\beta + 1)$.

   Now let $\lambda$ be a limit ordinal, and assume $\mathrm{otp}(S(\alpha, \beta)) = \alpha + \beta$ for all $\beta < \lambda$. For each $\beta < \lambda$, let $f_\beta: S(\alpha, \beta) \to \alpha + \beta$ be the unique order-isomorphism. Whenever $\beta < \gamma < \lambda$, $S(\alpha, \beta)$ is an initial segment of $S(\alpha, \gamma)$; thus $f_\gamma|_{S(\alpha, \beta)}$ maps $S(\alpha, \beta)$ order-isomorphically onto an initial segment of $\alpha + \gamma$, which must be an ordinal and hence by uniqueness equals $\alpha + \beta$. By uniqueness of order-isomorphisms (Well-Order Representation Theorem), $f_\gamma|_{S(\alpha, \beta)} = f_\beta$. Consequently, $f_\lambda := \bigcup_{\beta < \lambda} f_\beta$ is a well-defined, strictly order-preserving bijection from $S(\alpha, \lambda) = \bigcup_{\beta < \lambda} S(\alpha, \beta)$ onto $\bigcup_{\beta < \lambda} (\alpha + \beta) = \alpha + \lambda$. Thus $\mathrm{otp}(S(\alpha, \lambda)) = \alpha + \lambda$.

2. For $\beta = 0$, $P(\alpha, 0) = \alpha \times \emptyset = \emptyset \cong 0 = \alpha \cdot 0$.

   Suppose $\mathrm{otp}(P(\alpha, \beta)) = \alpha \cdot \beta$. Notice that $P(\alpha, \beta + 1) = (\alpha \times \beta) \cup (\alpha \times \{\beta\})$, where every element of $\alpha \times \beta$ precedes every element of $\alpha \times \{\beta\}$ under $\prec_{\mathrm{revlex}}$, and $(\alpha \times \{\beta\}, \prec_{\mathrm{revlex}}) \cong (\alpha, \in)$ via $(\xi, \beta) \mapsto \xi$. Therefore $P(\alpha, \beta + 1)$ is order-isomorphic to the ordered disjoint sum of $P(\alpha, \beta)$ (order type $\alpha \cdot \beta$) followed by $\alpha$. By part (1) (and Problem 7.1.6), its order type is $(\alpha \cdot \beta) + \alpha = \alpha \cdot (\beta + 1)$.

   Finally, let $\lambda$ be a limit ordinal, and assume $\mathrm{otp}(P(\alpha, \beta)) = \alpha \cdot \beta$ for all $\beta < \lambda$, witnessed by unique order-isomorphisms $g_\beta: P(\alpha, \beta) \to \alpha \cdot \beta$. For $\beta < \gamma < \lambda$, $P(\alpha, \beta)$ is an initial segment of $P(\alpha, \gamma)$, so by uniqueness of order types and isomorphisms, $g_\gamma|_{P(\alpha, \beta)} = g_\beta$. Therefore $g_\lambda := \bigcup_{\beta < \lambda} g_\beta$ is an order-isomorphism from $P(\alpha, \lambda) = \bigcup_{\beta < \lambda} P(\alpha, \beta)$ onto $\bigcup_{\beta < \lambda} (\alpha \cdot \beta) = \alpha \cdot \lambda$. Hence $\mathrm{otp}(P(\alpha, \lambda)) = \alpha \cdot \lambda$. $\blacksquare$

Pause right here to appreciate what this proposition already tells us!
- $1 + \omega$ places a single element *before* $\omega$: $\bullet, 0, 1, 2, \dots$, which is simply isomorphic to $\omega$! Meanwhile, $\omega + 1$ places a single element *after* $\omega$: $0, 1, 2, \dots, \bullet$, which has a greatest element and is strictly larger than $\omega$!
- $2 \cdot \omega$ consists of $\omega$ copies of $2$: $(0, 0), (1, 0), (0, 1), (1, 1), \dots$, which is simply isomorphic to $\omega$! Meanwhile, $\omega \cdot 2$ consists of $2$ copies of $\omega$: $\omega$ followed by $\omega$, i.e., $\omega + \omega > \omega$!

> [!figure] Figure Placeholder: Figure 7.3 - Visualizing $1 + \omega = \omega \neq \omega + 1$ and $2 \cdot \omega = \omega \neq \omega \cdot 2$
> *Two-act animation contrasting left-absorption ($1 + \omega \cong \omega$ via $n \mapsto n+1$ and $2 \cdot \omega \cong \omega$ by unrolling revlex pairs) against right-extension ($\omega + 1 > \omega$ with a greatest element and $\omega \cdot 2 = \omega + \omega > \omega$ across a divider bar at $\omega$).*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch07 - Ordinal and Cardinal Arithmetic/fig_7_3_noncommutativity/fig_7_3_noncommutativity.webm`

## Algebraic Laws, Monotonicity, and Dramatic Failures

Let us now establish the exact algebraic laws that *do* hold for ordinal arithmetic, together with the exact points where classical arithmetic breaks down. Our proofs rely on two clean preliminary lemmas: monotonicity on each side and a general continuity principle for limits.

> [!theorem] Lemma: Monotonicity and Identity Properties
> For all ordinals $\alpha, \alpha', \beta, \gamma$:
> 1. **Identities:** $0 + \beta = \beta$, $0 \cdot \beta = 0$, $1 \cdot \beta = \beta$, $\alpha \cdot 1 = \alpha$, $1^\beta = 1$, and $\alpha^1 = \alpha$.
> 2. **Strict Right Monotonicity:**
>    - $\beta < \gamma \implies \alpha + \beta < \alpha + \gamma$;
>    - if $\alpha > 0$, then $\beta < \gamma \implies \alpha \cdot \beta < \alpha \cdot \gamma$;
>    - if $\alpha > 1$, then $\beta < \gamma \implies \alpha^\beta < \alpha^\gamma$.
> 3. **Weak Left Monotonicity:** If $\alpha \le \alpha'$, then $\alpha + \beta \le \alpha' + \beta$, $\alpha \cdot \beta \le \alpha' \cdot \beta$, and $\alpha^\beta \le (\alpha')^\beta$.

**Proof:**
1. Each identity is a three-line transfinite induction on $\beta$ (with $\alpha \cdot 1 = \alpha \cdot 0 + \alpha = 0 + \alpha = \alpha$ and $\alpha^1 = \alpha^0 \cdot \alpha = 1 \cdot \alpha = \alpha$). Let us verify $0 + \beta = \beta$: $0 + 0 = 0$; $0 + (\beta + 1) = (0 + \beta) + 1 = \beta + 1$; and for limit $\lambda$, $0 + \lambda = \sup_{\xi < \lambda} (0 + \xi) = \sup_{\xi < \lambda} \xi = \bigcup \lambda = \lambda$. The remaining identities ($0 \cdot \beta = 0$, $1 \cdot \beta = \beta$, $1^\beta = 1$) follow identically.
2. We prove all three by Three-Case Transfinite Induction on $\gamma$:
   - *Addition:* $\gamma = 0$ is vacuous. For $\gamma = \delta + 1$, if $\beta < \delta + 1$ then $\beta \le \delta$, so by the induction hypothesis $\alpha + \beta \le \alpha + \delta < (\alpha + \delta) + 1 = \alpha + \gamma$. For limit $\gamma = \lambda$, if $\beta < \lambda = \bigcup \lambda$, there exists $\xi \in \lambda$ with $\beta < \xi < \lambda$; by the induction hypothesis, $\alpha + \beta < \alpha + \xi \le \sup_{\eta < \lambda} (\alpha + \eta) = \alpha + \lambda$.
   - *Multiplication ($\alpha > 0$):* $\gamma = 0$ is vacuous. For $\gamma = \delta + 1$, if $\beta \le \delta$ then by the induction hypothesis $\alpha \cdot \beta \le \alpha \cdot \delta$; since $0 < \alpha$, strict right monotonicity of addition gives $\alpha \cdot \delta = \alpha \cdot \delta + 0 < \alpha \cdot \delta + \alpha = \alpha \cdot (\delta + 1)$. For limit $\gamma = \lambda$, pick $\xi$ with $\beta < \xi < \lambda$ and apply the induction hypothesis: $\alpha \cdot \beta < \alpha \cdot \xi \le \alpha \cdot \lambda$.
   - *Exponentiation ($\alpha > 1$):* First verify by Three-Case Transfinite Induction on $\xi$ that $\alpha \ge 1 \implies \alpha^\xi > 0$ for every $\xi$: indeed, $\alpha^0 = 1 > 0$; if $\alpha^\xi > 0$, then strict right monotonicity of multiplication (with $0 < 1 \le \alpha$) gives $\alpha^{\xi+1} = \alpha^\xi \cdot \alpha \ge \alpha^\xi \cdot 1 = \alpha^\xi > 0$; and for any limit ordinal $\lambda$, $\alpha^\lambda = \sup_{\eta < \lambda} \alpha^\eta \ge \alpha^0 = 1 > 0$. Now fix $\alpha > 1$ and induct on $\gamma$: for $\gamma = \delta + 1$, if $\beta \le \delta$, then $\alpha^\beta \le \alpha^\delta = \alpha^\delta \cdot 1 < \alpha^\delta \cdot \alpha = \alpha^{\delta + 1}$ by strict right monotonicity of multiplication (since $\alpha^\delta > 0$ and $1 < \alpha$). For limit $\lambda$, pick $\xi$ with $\beta < \xi < \lambda$; then $\alpha^\beta < \alpha^\xi \le \alpha^\lambda$.
3. Fix $\alpha \le \alpha'$ and induct on $\beta$.
   - *Addition:* $\alpha + 0 = \alpha \le \alpha' = \alpha' + 0$. If $\alpha + \beta \le \alpha' + \beta$, then either equality holds (giving equal successors) or $\alpha + \beta < \alpha' + \beta$, in which case $(\alpha + \beta) + 1 \le \alpha' + \beta < (\alpha' + \beta) + 1$. For limit $\lambda$, $\alpha + \xi \le \alpha' + \xi \le \alpha' + \lambda$ for every $\xi < \lambda$, so taking suprema yields $\alpha + \lambda \le \alpha' + \lambda$.
   - *Multiplication:* $\alpha \cdot 0 = 0 = \alpha' \cdot 0$. If $\alpha \cdot \beta \le \alpha' \cdot \beta$, then by weak left monotonicity and strict right monotonicity of addition, $\alpha \cdot (\beta + 1) = \alpha \cdot \beta + \alpha \le \alpha' \cdot \beta + \alpha \le \alpha' \cdot \beta + \alpha' = \alpha' \cdot (\beta + 1)$. Limit stages follow directly by taking suprema.
   - *Exponentiation:* If $\alpha = 0$, then $0^0 = 1 = (\alpha')^0$ and $0^\beta = 0 \le (\alpha')^\beta$ for all $\beta > 0$. If $\alpha \ge 1$, then $\alpha' \ge 1$ as well: $\alpha^0 = 1 = (\alpha')^0$; $\alpha^{\beta+1} = \alpha^\beta \cdot \alpha \le (\alpha')^\beta \cdot \alpha \le (\alpha')^\beta \cdot \alpha' = (\alpha')^{\beta+1}$; and limit stages follow immediately by taking suprema. $\blacksquare$

Notice an immediate consequence of strict right monotonicity: **left cancellation** holds for all three operations! That is, $\alpha + \beta = \alpha + \gamma \implies \beta = \gamma$, $\alpha \cdot \beta = \alpha \cdot \gamma \implies \beta = \gamma$ (for $\alpha > 0$), and $\alpha^\beta = \alpha^\gamma \implies \beta = \gamma$ (for $\alpha > 1$).

Now let us prove a compact continuity lemma that makes the limit step of every algebraic law effortless.

> [!theorem] Lemma: Continuity Under Strictly Increasing Suprema
> Let $F: \mathbf{Ord} \to \mathbf{Ord}$ be a weakly increasing class function ($\xi \le \eta \implies F(\xi) \le F(\eta)$) that is continuous at every limit ordinal ($F(\mu) = \sup_{\eta < \mu} F(\eta)$). Let $\lambda$ be a limit ordinal, and let $\langle \gamma_\xi \rangle_{\xi < \lambda}$ be a strictly increasing sequence of ordinals with supremum $\gamma := \sup_{\xi < \lambda} \gamma_\xi$. Then $\gamma$ is a limit ordinal and
> $$
> F\Bigl(\sup_{\xi < \lambda} \gamma_\xi\Bigr) = \sup_{\xi < \lambda} F(\gamma_\xi).
> $$

**Proof:** Since $\lambda$ is a limit ordinal, $0 \in \lambda$ and there exists $\xi \in \lambda$ with $0 < \xi$, so $0 \le \gamma_0 < \gamma_\xi \le \gamma$, showing $\gamma \neq 0$. Moreover, $\gamma$ cannot be a successor ordinal $\delta + 1$: if $\gamma = \delta + 1$, then $\delta < \gamma = \sup_{\xi < \lambda} \gamma_\xi$ implies there exists $\xi < \lambda$ with $\delta < \gamma_\xi$, whence $\delta + 1 \le \gamma_\xi$; choosing $\xi' \in \lambda$ with $\xi < \xi'$ (possible since $\lambda = \bigcup \lambda$) gives $\gamma = \delta + 1 \le \gamma_\xi < \gamma_{\xi'} \le \gamma$, a contradiction. Thus $\gamma$ is a limit ordinal.

By continuity of $F$ at $\gamma$, $F(\gamma) = \sup_{\eta < \gamma} F(\eta)$. For every $\xi < \lambda$, choosing $\xi' \in \lambda$ with $\xi < \xi'$ gives $\gamma_\xi < \gamma_{\xi'} \le \gamma$, so $F(\gamma_\xi) \le \sup_{\eta < \gamma} F(\eta) = F(\gamma)$, and hence $\sup_{\xi < \lambda} F(\gamma_\xi) \le F(\gamma)$. Conversely, for every $\eta < \gamma = \sup_{\xi < \lambda} \gamma_\xi$, there exists $\xi < \lambda$ such that $\eta < \gamma_\xi$; since $F$ is weakly increasing, $F(\eta) \le F(\gamma_\xi) \le \sup_{\xi < \lambda} F(\gamma_\xi)$. Taking the supremum over all $\eta < \gamma$ yields $F(\gamma) \le \sup_{\xi < \lambda} F(\gamma_\xi)$. Therefore equality holds. $\blacksquare$

Now watch how smoothly all five fundamental algebraic laws of ordinal arithmetic fall into place!

> [!theorem] Theorem: Algebraic Laws of Ordinal Arithmetic
> For all ordinals $\alpha, \beta, \gamma$:
> 1. **Associativity of Addition:** $(\alpha + \beta) + \gamma = \alpha + (\beta + \gamma)$.
> 2. **Left Distributivity:** $\alpha \cdot (\beta + \gamma) = \alpha \cdot \beta + \alpha \cdot \gamma$.
> 3. **Associativity of Multiplication:** $(\alpha \cdot \beta) \cdot \gamma = \alpha \cdot (\beta \cdot \gamma)$.
> 4. **Exponent Addition Law:** $\alpha^{\beta + \gamma} = \alpha^\beta \cdot \alpha^\gamma$.
> 5. **Exponent Multiplication Law:** $(\alpha^\beta)^\gamma = \alpha^{\beta \cdot \gamma}$.

**Proof:** In every part we induct on $\gamma$ via Three-Case Transfinite Induction, applying the Continuity Lemma at limit stages (remembering that for fixed $\alpha$, $\eta \mapsto \alpha + \eta$ is strictly increasing and continuous; for $\alpha > 0$, $\eta \mapsto \alpha \cdot \eta$ is strictly increasing and continuous; and for $\alpha > 1$, $\eta \mapsto \alpha^\eta$ is strictly increasing and continuous).

1. *Associativity of Addition:*
   - $\gamma = 0$: $(\alpha + \beta) + 0 = \alpha + \beta = \alpha + (\beta + 0)$.
   - $\gamma = \delta + 1$: $(\alpha + \beta) + (\delta + 1) = ((\alpha + \beta) + \delta) + 1 = (\alpha + (\beta + \delta)) + 1 = \alpha + ((\beta + \delta) + 1) = \alpha + (\beta + (\delta + 1))$.
   - $\gamma = \lambda$ limit: Since $\xi \mapsto \beta + \xi$ is strictly increasing with supremum $\beta + \lambda$, the Continuity Lemma and the induction hypothesis give
     $$
     (\alpha + \beta) + \lambda = \sup_{\xi < \lambda} \bigl((\alpha + \beta) + \xi\bigr) = \sup_{\xi < \lambda} \bigl(\alpha + (\beta + \xi)\bigr) = \alpha + \sup_{\xi < \lambda} (\beta + \xi) = \alpha + (\beta + \lambda).
     $$
2. *Left Distributivity:* If $\alpha = 0$, both sides equal $0$. Assume $\alpha > 0$.
   - $\gamma = 0$: $\alpha \cdot (\beta + 0) = \alpha \cdot \beta = \alpha \cdot \beta + 0 = \alpha \cdot \beta + \alpha \cdot 0$.
   - $\gamma = \delta + 1$: Using the induction hypothesis and part (1),
     $$
     \begin{aligned}
     \alpha \cdot (\beta + (\delta + 1)) &= \alpha \cdot ((\beta + \delta) + 1) = \alpha \cdot (\beta + \delta) + \alpha \\
     &= (\alpha \cdot \beta + \alpha \cdot \delta) + \alpha = \alpha \cdot \beta + (\alpha \cdot \delta + \alpha) = \alpha \cdot \beta + \alpha \cdot (\delta + 1).
     \end{aligned}
     $$
   - $\gamma = \lambda$ limit: Applying the Continuity Lemma twice (first to $\eta \mapsto \alpha \cdot \eta$ with $\beta + \xi$, then to $\eta \mapsto \alpha \cdot \beta + \eta$ with $\alpha \cdot \xi$),
     $$
     \alpha \cdot (\beta + \lambda) = \sup_{\xi < \lambda} \bigl(\alpha \cdot (\beta + \xi)\bigr) = \sup_{\xi < \lambda} (\alpha \cdot \beta + \alpha \cdot \xi) = \alpha \cdot \beta + \sup_{\xi < \lambda} (\alpha \cdot \xi) = \alpha \cdot \beta + \alpha \cdot \lambda.
     $$
3. *Associativity of Multiplication:* If $\alpha = 0$ or $\beta = 0$, both sides equal $0$. Assume $\alpha > 0$ and $\beta > 0$.
   - $\gamma = 0$: $0 = 0$.
   - $\gamma = \delta + 1$: Using the induction hypothesis and part (2),
     $$
     (\alpha \cdot \beta) \cdot (\delta + 1) = (\alpha \cdot \beta) \cdot \delta + \alpha \cdot \beta = \alpha \cdot (\beta \cdot \delta) + \alpha \cdot \beta = \alpha \cdot (\beta \cdot \delta + \beta) = \alpha \cdot (\beta \cdot (\delta + 1)).
     $$
   - $\gamma = \lambda$ limit: Since $\xi \mapsto \beta \cdot \xi$ is strictly increasing with supremum $\beta \cdot \lambda$,
     $$
     (\alpha \cdot \beta) \cdot \lambda = \sup_{\xi < \lambda} \bigl((\alpha \cdot \beta) \cdot \xi\bigr) = \sup_{\xi < \lambda} \bigl(\alpha \cdot (\beta \cdot \xi)\bigr) = \alpha \cdot \sup_{\xi < \lambda} (\beta \cdot \xi) = \alpha \cdot (\beta \cdot \lambda).
     $$
4. *Exponent Addition Law:* Check edge cases first. If $\alpha = 0$: when $\beta = \gamma = 0$ both sides equal $1$; when $\beta > 0$ or $\gamma > 0$, we have $\beta + \gamma > 0$, so $0^{\beta+\gamma} = 0$ and at least one factor of $0^\beta \cdot 0^\gamma$ is $0$, giving $0 = 0$. If $\alpha = 1$, both sides equal $1$. Assume $\alpha \ge 2$ (so $\alpha^\beta \ge 1$).
   - $\gamma = 0$: $\alpha^{\beta + 0} = \alpha^\beta = \alpha^\beta \cdot 1 = \alpha^\beta \cdot \alpha^0$.
   - $\gamma = \delta + 1$: Using the induction hypothesis and part (3),
     $$
     \alpha^{\beta + (\delta + 1)} = \alpha^{(\beta + \delta) + 1} = \alpha^{\beta + \delta} \cdot \alpha = (\alpha^\beta \cdot \alpha^\delta) \cdot \alpha = \alpha^\beta \cdot (\alpha^\delta \cdot \alpha) = \alpha^\beta \cdot \alpha^{\delta + 1}.
     $$
   - $\gamma = \lambda$ limit: Applying the Continuity Lemma twice (to $\eta \mapsto \alpha^\eta$ with $\beta + \xi$, and to $\eta \mapsto \alpha^\beta \cdot \eta$ with $\alpha^\xi$),
     $$
     \alpha^{\beta + \lambda} = \sup_{\xi < \lambda} \alpha^{\beta + \xi} = \sup_{\xi < \lambda} (\alpha^\beta \cdot \alpha^\xi) = \alpha^\beta \cdot \sup_{\xi < \lambda} \alpha^\xi = \alpha^\beta \cdot \alpha^\lambda.
     $$
5. *Exponent Multiplication Law:* Check edge cases first. If $\alpha = 0$: for $\beta = 0$, $(0^0)^\gamma = 1^\gamma = 1 = 0^0 = 0^{0 \cdot \gamma}$; for $\beta > 0$ and $\gamma = 0$, $(0^\beta)^0 = 1 = 0^{\beta \cdot 0}$; for $\beta > 0$ and $\gamma > 0$, $\beta \cdot \gamma > 0$, so $(0^\beta)^\gamma = 0^\gamma = 0 = 0^{\beta \cdot \gamma}$. If $\alpha = 1$ or $\beta = 0$, both sides equal $1$. Assume $\alpha \ge 2$ and $\beta \ge 1$ (so $\alpha^\beta \ge \alpha^1 = \alpha \ge 2$).
   - $\gamma = 0$: $(\alpha^\beta)^0 = 1 = \alpha^0 = \alpha^{\beta \cdot 0}$.
   - $\gamma = \delta + 1$: Using the induction hypothesis and part (4),
     $$
     (\alpha^\beta)^{\delta + 1} = (\alpha^\beta)^\delta \cdot \alpha^\beta = \alpha^{\beta \cdot \delta} \cdot \alpha^\beta = \alpha^{\beta \cdot \delta + \beta} = \alpha^{\beta \cdot (\delta + 1)}.
     $$
   - $\gamma = \lambda$ limit: Since $\beta \ge 1$, $\xi \mapsto \beta \cdot \xi$ is strictly increasing with supremum $\beta \cdot \lambda$; by the Continuity Lemma,
     $$
     (\alpha^\beta)^\lambda = \sup_{\xi < \lambda} (\alpha^\beta)^\xi = \sup_{\xi < \lambda} \alpha^{\beta \cdot \xi} = \alpha^{\sup_{\xi < \lambda} (\beta \cdot \xi)} = \alpha^{\beta \cdot \lambda}. \qquad \blacksquare
     $$

Now contrast those five surviving laws with four laws of elementary arithmetic that **collapse dramatically** in the transfinite!

> [!theorem] Proposition: Failures of Classical Laws in Ordinal Arithmetic
> In ordinal arithmetic, commutativity of addition, commutativity of multiplication, right distributivity, and the power-of-a-product law all fail:
> 1. $1 + \omega = \omega \neq \omega + 1$;
> 2. $2 \cdot \omega = \omega \neq \omega \cdot 2$;
> 3. $(\omega + 1) \cdot 2 = \omega \cdot 2 + 1 \neq \omega \cdot 2 + 2 = \omega \cdot 2 + 1 \cdot 2$;
> 4. $(2 \cdot 2)^\omega = \omega \neq \omega^2 = 2^\omega \cdot 2^\omega$.

**Proof:**
1. $1 + \omega = \sup_{n < \omega} (1 + n) = \bigcup_{n < \omega} (n + 1) = \omega$, whereas $\omega < \omega + 1$.
2. $2 \cdot \omega = \sup_{n < \omega} (2 \cdot n) = \omega$ (since $n \le 2n < \omega$ for all $n < \omega$), whereas $\omega \cdot 2 = \omega \cdot 1 + \omega = \omega + \omega > \omega + 0 = \omega$.
3. Using associativity of addition and part (1):
   $$
   (\omega + 1) \cdot 2 = (\omega + 1) + (\omega + 1) = \omega + (1 + \omega) + 1 = \omega + \omega + 1 = \omega \cdot 2 + 1,
   $$
   whereas $\omega \cdot 2 + 1 \cdot 2 = \omega \cdot 2 + 2 > \omega \cdot 2 + 1$.
4. Since $2^n < 4^n < \omega$ and $n < 2^n$ for all $n < \omega$, we have $2^\omega = \sup_{n < \omega} 2^n = \omega$ and $(2 \cdot 2)^\omega = 4^\omega = \sup_{n < \omega} 4^n = \omega$. On the other hand, $2^\omega \cdot 2^\omega = \omega \cdot \omega = \omega^2 > \omega^1 = \omega$. $\blacksquare$

## Left Subtraction and the Ordinal Division Algorithm

Even though right-hand operations are non-commutative and non-cancellative, the strict monotonicity and continuity on the *right* give us two extraordinarily sharp algebraic tools: **left subtraction** and **left-hand Euclidean division**.

> [!theorem] Proposition: Left Subtraction and the Ordinal Division Algorithm
> 1. **Left Subtraction:** For any ordinals $\alpha \le \beta$, there exists a **unique** ordinal $\gamma$ such that $\alpha + \gamma = \beta$.
> 2. **Ordinal Division Algorithm:** For every ordinal $\alpha$ and every ordinal $\beta > 0$, there exist **unique** ordinals $\gamma$ and $\rho$ such that
> $$
> \alpha = \beta \cdot \gamma + \rho \qquad \text{and} \qquad \rho < \beta.
> $$

**Proof:**
1. Uniqueness of $\gamma$ is immediate from left cancellation of addition. For existence, note that $\alpha + \beta \ge 0 + \beta = \beta$ (by weak left monotonicity), so the definable class $\{\xi \in \mathbf{Ord} \mid \alpha + \xi \ge \beta\}$ is nonempty; let $\gamma$ be its least element. We claim that $\alpha + \gamma = \beta$. Suppose toward a contradiction that $\alpha + \gamma > \beta$.
   - $\gamma$ cannot be $0$, because $\alpha + 0 = \alpha \le \beta$.
   - $\gamma$ cannot be a successor $\delta + 1$, because minimality of $\gamma$ implies $\alpha + \delta < \beta$, which forces $(\alpha + \delta) + 1 \le \beta$, i.e., $\alpha + \gamma \le \beta$.
   - $\gamma$ cannot be a limit ordinal, because minimality of $\gamma$ implies $\alpha + \xi < \beta$ for all $\xi < \gamma$, whence $\alpha + \gamma = \sup_{\xi < \gamma} (\alpha + \xi) \le \beta$.

   All three cases yield a contradiction, so $\alpha + \gamma = \beta$.

2. *Existence:* Since $\beta \ge 1$, weak left monotonicity gives $\beta \cdot (\alpha + 1) \ge 1 \cdot (\alpha + 1) = \alpha + 1 > \alpha$. Thus the class $\{\xi \in \mathbf{Ord} \mid \beta \cdot \xi > \alpha\}$ is nonempty; let $\delta$ be its least element. Notice $\delta \neq 0$ (since $\beta \cdot 0 = 0 \not> \alpha$). Also $\delta$ cannot be a limit ordinal: if it were, then $\beta \cdot \xi \le \alpha$ for every $\xi < \delta$ would imply $\beta \cdot \delta = \sup_{\xi < \delta} (\beta \cdot \xi) \le \alpha$, contradicting $\beta \cdot \delta > \alpha$. Hence $\delta$ is a successor ordinal: $\delta = \gamma + 1$ for a unique ordinal $\gamma$.

   By minimality of $\delta = \gamma + 1$, we have
   $$
   \beta \cdot \gamma \le \alpha < \beta \cdot (\gamma + 1) = \beta \cdot \gamma + \beta.
   $$
   Applying part (1) to $\beta \cdot \gamma \le \alpha$, there exists a unique ordinal $\rho$ such that $\alpha = \beta \cdot \gamma + \rho$. Since $\beta \cdot \gamma + \rho = \alpha < \beta \cdot \gamma + \beta$, strict right monotonicity of addition forces $\rho < \beta$.

   *Uniqueness:* Suppose $\beta \cdot \gamma_1 + \rho_1 = \beta \cdot \gamma_2 + \rho_2$ with $\rho_1, \rho_2 < \beta$. If $\gamma_1 \neq \gamma_2$, say without loss of generality $\gamma_1 < \gamma_2$, then $\gamma_1 + 1 \le \gamma_2$, so
   $$
   \beta \cdot \gamma_1 + \rho_1 < \beta \cdot \gamma_1 + \beta = \beta \cdot (\gamma_1 + 1) \le \beta \cdot \gamma_2 \le \beta \cdot \gamma_2 + \rho_2,
   $$
   a contradiction! Hence $\gamma_1 = \gamma_2$, and left cancellation of addition immediately yields $\rho_1 = \rho_2$. $\blacksquare$

## The Cantor Normal Form Theorem

Every positive natural number has a unique base-$10$ expansion as a finite sum of powers of $10$ with digits in $\{1, \dots, 9\}$. Georg Cantor discovered an astonishing transfinite analogue: **every nonzero ordinal has a unique "base-$\omega$" expansion** as a finite decreasing sum of powers of $\omega$ with finite positive integer coefficients!

Before proving this landmark theorem, let us record a tiny, razor-sharp observation that applies to *any* strictly increasing ordinal function $F: \mathbf{Ord} \to \mathbf{Ord}$: we always have $\xi \le F(\xi)$ for every $\xi \in \mathbf{Ord}$! Why? If there were any ordinal with $F(\xi) < \xi$, let $\xi_0$ be the *least* such ordinal and put $\eta := F(\xi_0) < \xi_0$; strict monotonicity would then give $F(\eta) < F(\xi_0) = \eta$, contradicting the minimality of $\xi_0$! In particular, applying this to $F(\xi) = \omega^\xi$ yields $\xi \le \omega^\xi$ for every ordinal $\xi$.

> [!theorem] Theorem: Cantor Normal Form Theorem
> Every ordinal $\alpha > 0$ can be written **uniquely** in the form
> $$
> \alpha = \omega^{\beta_1} \cdot c_1 + \omega^{\beta_2} \cdot c_2 + \dots + \omega^{\beta_k} \cdot c_k,
> $$
> where $k \in \mathbb{N}^+$, $\alpha \ge \beta_1 > \beta_2 > \dots > \beta_k$, and $c_1, c_2, \dots, c_k \in \mathbb{N}^+$ (i.e., $0 < c_i < \omega$).

**Proof:**
We first establish a clean upper bound for any valid Cantor Normal Form expression.

*Claim:* For any $k \in \mathbb{N}^+$, any strictly decreasing ordinals $\beta_1 > \beta_2 > \dots > \beta_k$, and any finite positive integers $c_1, \dots, c_k \in \mathbb{N}^+$,
$$
\omega^{\beta_1} \cdot c_1 \le \omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k < \omega^{\beta_1} \cdot (c_1 + 1) < \omega^{\beta_1 + 1}.
$$
We verify this by ordinary induction on $k \ge 1$. For $k = 1$, since $c_1 < c_1 + 1 < \omega$ and $\omega^{\beta_1} > 0$, strict right monotonicity of multiplication gives $\omega^{\beta_1} \cdot c_1 < \omega^{\beta_1} \cdot (c_1 + 1) < \omega^{\beta_1} \cdot \omega = \omega^{\beta_1 + 1}$. For $k \ge 2$, let $R := \omega^{\beta_2} \cdot c_2 + \dots + \omega^{\beta_k} \cdot c_k$. By the induction hypothesis, $R < \omega^{\beta_2 + 1}$. Because $\beta_2 < \beta_1$, we have $\beta_2 + 1 \le \beta_1$, and thus $R < \omega^{\beta_2 + 1} \le \omega^{\beta_1}$. Adding $\omega^{\beta_1} \cdot c_1$ on the left yields
$$
\omega^{\beta_1} \cdot c_1 \le \omega^{\beta_1} \cdot c_1 + R < \omega^{\beta_1} \cdot c_1 + \omega^{\beta_1} = \omega^{\beta_1} \cdot (c_1 + 1) < \omega^{\beta_1} \cdot \omega = \omega^{\beta_1 + 1},
$$
proving the Claim.

*Existence:* We argue by Transfinite Induction on $\alpha > 0$. Fix $\alpha > 0$ and assume every ordinal $0 < \rho < \alpha$ admits a Cantor Normal Form. Since $\alpha \le \omega^\alpha < \omega^{\alpha + 1}$, the class $\{\delta \in \mathbf{Ord} \mid \omega^\delta > \alpha\}$ is nonempty; let $\delta$ be its least element. Notice that $\delta \neq 0$ (since $\omega^0 = 1 \le \alpha$), and $\delta$ cannot be a limit ordinal (else $\omega^\xi \le \alpha$ for all $\xi < \delta$ would imply $\omega^\delta = \sup_{\xi < \delta} \omega^\xi \le \alpha$, contradiction). Hence $\delta = \beta_1 + 1$ for a unique ordinal $\beta_1$, which satisfies
$$
\omega^{\beta_1} \le \alpha < \omega^{\beta_1 + 1}.
$$
In particular, $\beta_1 \le \omega^{\beta_1} \le \alpha$.

Now apply the **Ordinal Division Algorithm** to divide $\alpha$ by $\omega^{\beta_1} > 0$: there exist unique ordinals $c_1$ and $\rho$ such that
$$
\alpha = \omega^{\beta_1} \cdot c_1 + \rho \qquad \text{and} \qquad \rho < \omega^{\beta_1}.
$$
We must have $c_1 > 0$, because $c_1 = 0$ would force $\alpha = \rho < \omega^{\beta_1}$, contradicting $\omega^{\beta_1} \le \alpha$. Likewise, $\omega^{\beta_1} \cdot c_1 \le \alpha < \omega^{\beta_1 + 1} = \omega^{\beta_1} \cdot \omega$ implies $c_1 < \omega$ by strict right monotonicity of multiplication; hence $c_1 \in \mathbb{N}^+$.

If $\rho = 0$, then $\alpha = \omega^{\beta_1} \cdot c_1$ is already in Cantor Normal Form. If $\rho > 0$, then $\rho < \omega^{\beta_1} \le \alpha$, so by the induction hypothesis $\rho$ admits a Cantor Normal Form
$$
\rho = \omega^{\beta_2} \cdot c_2 + \dots + \omega^{\beta_k} \cdot c_k
$$
with $\beta_2 > \dots > \beta_k$ and $c_2, \dots, c_k \in \mathbb{N}^+$. Since $\omega^{\beta_2} \le \omega^{\beta_2} \cdot c_2 \le \rho < \omega^{\beta_1}$, strict monotonicity of $\xi \mapsto \omega^\xi$ ensures $\beta_2 < \beta_1$. Substituting into $\alpha = \omega^{\beta_1} \cdot c_1 + \rho$ yields a valid Cantor Normal Form for $\alpha$.

*Uniqueness:* We prove uniqueness by Transfinite Induction on $\alpha > 0$. Suppose $\alpha$ has two Cantor Normal Form representations, which we split into leading terms plus remainders:
$$
\alpha = \omega^{\beta_1} \cdot c_1 + R = \omega^{\gamma_1} \cdot d_1 + R',
$$
where $R$ (respectively $R'$) is either $0$ or a Cantor Normal Form whose leading exponent is strictly less than $\beta_1$ (respectively $\gamma_1$). By our Claim (and trivially if $R = 0$ or $R' = 0$), we have $R < \omega^{\beta_1}$, $R' < \omega^{\gamma_1}$, and
$$
\omega^{\beta_1} \le \alpha < \omega^{\beta_1 + 1} \qquad \text{and} \qquad \omega^{\gamma_1} \le \alpha < \omega^{\gamma_1 + 1}.
$$
If $\beta_1 < \gamma_1$, then $\beta_1 + 1 \le \gamma_1$, forcing $\alpha < \omega^{\beta_1 + 1} \le \omega^{\gamma_1} \le \alpha$, a contradiction! Symmetrically, $\gamma_1 < \beta_1$ is impossible. Thus $\beta_1 = \gamma_1$.

Now $\alpha = \omega^{\beta_1} \cdot c_1 + R = \omega^{\beta_1} \cdot d_1 + R'$ with $R, R' < \omega^{\beta_1}$. By the **uniqueness clause of the Ordinal Division Algorithm**, we immediately conclude that $c_1 = d_1$ and $R = R'$. If $R = R' = 0$, both expressions have length $1$ and coincide identically. If $R = R' > 0$, then $R < \omega^{\beta_1} \le \alpha$, so by the induction hypothesis the remaining Cantor Normal Forms of $R$ and $R'$ coincide term by term. $\blacksquare$

## The Proof-Theoretic Milestone $\varepsilon_0$

Look closely at the inequality $\alpha \ge \beta_1$ in the Cantor Normal Form Theorem! For every small ordinal, the leading exponent $\beta_1$ is *strictly* smaller than $\alpha$: for instance, $\omega = \omega^1$ has $1 < \omega$, $\omega^2$ has $2 < \omega^2$, and $\omega^\omega$ has $\omega < \omega^\omega$. Could equality $\beta_1 = \alpha$ ever actually occur—that is, could an ordinal $\alpha$ satisfy $\omega^\alpha = \alpha$?

Yes! Define a sequence of power towers of $\omega$ recursively on $\omega$:
$$
\tau_0 := \omega, \qquad \tau_{n+1} := \omega^{\tau_n},
$$
so that $\tau_0 = \omega$, $\tau_1 = \omega^\omega$, $\tau_2 = \omega^{\omega^\omega}$, $\tau_3 = \omega^{\omega^{\omega^\omega}}$, and so on. By Replacement and Union, we collect this infinite tower into a single ordinal!

> [!abstract] Definition: The Ordinal $\varepsilon_0$
> Define $\varepsilon_0$ to be the supremum of the iterated exponential tower of $\omega$:
> $$
> \varepsilon_0 := \sup_{n \in \omega} \tau_n = \bigcup_{n \in \omega} \tau_n = \sup\bigl\{\omega,\, \omega^\omega,\, \omega^{\omega^\omega},\, \dots\bigr\}.
> $$

> [!theorem] Proposition: $\varepsilon_0$ Is the Least Fixed Point of $\xi \mapsto \omega^\xi$
> The ordinal $\varepsilon_0$ is a limit ordinal satisfying $\omega^{\varepsilon_0} = \varepsilon_0$, and for every ordinal $\xi$ with $\omega^\xi = \xi$, we have $\varepsilon_0 \le \xi$.

**Proof:** First verify by ordinary induction on $n$ that $\tau_n < \tau_{n+1}$ for all $n \in \omega$: for $n = 0$, $\tau_0 = \omega = \omega^1 < \omega^\omega = \tau_1$; if $\tau_n < \tau_{n+1}$, then strict monotonicity of $\xi \mapsto \omega^\xi$ gives $\tau_{n+1} = \omega^{\tau_n} < \omega^{\tau_{n+1}} = \tau_{n+2}$. Thus $\langle \tau_n \rangle_{n < \omega}$ is strictly increasing.

Applying the Continuity Lemma to $F(\xi) = \omega^\xi$ and the strictly increasing sequence $\langle \tau_n \rangle_{n < \omega}$, we conclude both that $\varepsilon_0 = \sup_{n < \omega} \tau_n$ is a limit ordinal and that
$$
\omega^{\varepsilon_0} = \omega^{\sup_{n < \omega} \tau_n} = \sup_{n < \omega} \omega^{\tau_n} = \sup_{n < \omega} \tau_{n+1} = \varepsilon_0
$$
(the last equality holding because $\tau_0 < \tau_1 < \tau_2 < \dots$, so dropping $\tau_0$ leaves the supremum unchanged).

Now let $\xi$ be any ordinal satisfying $\omega^\xi = \xi$. Observe that $\xi \ge \omega$: indeed, $\omega^0 = 1 \neq 0$, and for every finite $n \in \mathbb{N}^+$ we have $\omega^n \ge \omega^1 = \omega > n$. By induction on $n \in \omega$, we obtain $\tau_n \le \xi$: the base case is $\tau_0 = \omega \le \xi$, and if $\tau_n \le \xi$, then monotonicity gives $\tau_{n+1} = \omega^{\tau_n} \le \omega^\xi = \xi$. Taking the supremum over all $n \in \omega$ yields $\varepsilon_0 = \sup_{n < \omega} \tau_n \le \xi$. $\blacksquare$

> [!note] Foreshadowing Chapter 15: $\varepsilon_0$, Gentzen, and Goodstein
> Even though $\varepsilon_0$ towers above every finite power of $\omega$ and is completely closed under addition, multiplication, and base-$\omega$ exponentiation, we are about to prove in Example 2 below that $\varepsilon_0$ is still **countable**! Remarkably, this single countable ordinal turns out to measure the exact logical horizon of first-order Peano Arithmetic ($\mathsf{PA}$). In the Chapter 15 Epilogue, we will see $\varepsilon_0$ return at center stage: Gerhard Gentzen (1936) proved the consistency of $\mathsf{PA}$ using quantifier-free transfinite induction up to $\varepsilon_0$ (and no smaller ordinal suffices!), and Reuben Goodstein (1944) crafted a purely elementary theorem about natural numbers whose termination proof requires transfinite induction up to $\varepsilon_0$—making it true in $\mathbb{N}$ yet unprovable in $\mathsf{PA}$!

Let us work through two examples: first mastering explicit ordinal calculations into Cantor Normal Form, and second proving that $\varepsilon_0$ is countable.

> [!example] Example: Simplifying Transfinite Expressions into Cantor Normal Form
> Express each of the following ordinals in Cantor Normal Form, justifying every step rigorously:
> 1. $(\omega^2 + \omega \cdot 3 + 5) + (\omega^2 \cdot 2 + 4)$;
> 2. $(\omega + 1)^2$, contrasting your result with $\omega^2 + \omega \cdot 2 + 1$.

**Solution:**
Before computing, recall a handy consequence of $1 + \omega = \omega$: for every finite $n \in \omega$, $n + \omega = \omega$ (by induction on $n$: $0 + \omega = \omega$, and $(n + 1) + \omega = n + (1 + \omega) = n + \omega = \omega$). More generally, whenever $n < \omega$ and $\alpha \ge \omega$, writing $\alpha = \omega + \eta$ by Left Subtraction gives $n + \alpha = (n + \omega) + \eta = \omega + \eta = \alpha$.

1. Write $\omega^2 \cdot 2 = \omega^2 + \omega^2$ and use associativity of addition:
   $$
   (\omega^2 + \omega \cdot 3 + 5) + (\omega^2 \cdot 2 + 4) = \omega^2 + \omega \cdot 3 + (5 + \omega^2) + \omega^2 + 4.
   $$
   Since $\omega^2 \ge \omega$, we have $5 + \omega^2 = \omega^2$. Next, using left distributivity and $3 + \omega = \omega$,
   $$
   \omega \cdot 3 + \omega^2 = \omega \cdot 3 + \omega \cdot \omega = \omega \cdot (3 + \omega) = \omega \cdot \omega = \omega^2.
   $$
   Substituting both simplifications and applying left distributivity once more yields:
   $$
   \begin{aligned}
   (\omega^2 + \omega \cdot 3 + 5) + (\omega^2 \cdot 2 + 4)
   &= \omega^2 + (\omega \cdot 3 + \omega^2) + \omega^2 + 4 \\
   &= \omega^2 + \omega^2 + \omega^2 + 4 \\
   &= \omega^2 \cdot (1 + 1 + 1) + 4 \\
   &= \omega^2 \cdot 3 + \omega^0 \cdot 4.
   \end{aligned}
   $$
   Notice how the smaller terms $\omega \cdot 3 + 5$ on the left were completely absorbed by the leading $\omega^2$ on the right!

2. Using the definition of ordinal exponentiation and left distributivity:
   $$
   (\omega + 1)^2 = (\omega + 1) \cdot (\omega + 1) = (\omega + 1) \cdot \omega + (\omega + 1) \cdot 1 = (\omega + 1) \cdot \omega + \omega + 1.
   $$
   To evaluate $(\omega + 1) \cdot \omega = \sup_{n < \omega} ((\omega + 1) \cdot n)$, we first prove by ordinary induction on $n \in \mathbb{N}^+$ that $(\omega + 1) \cdot n = \omega \cdot n + 1$. For $n = 1$, $(\omega + 1) \cdot 1 = \omega + 1 = \omega \cdot 1 + 1$. Assuming the formula for $n$, we obtain:
   $$
   (\omega + 1) \cdot (n + 1) = (\omega \cdot n + 1) + (\omega + 1) = \omega \cdot n + (1 + \omega) + 1 = \omega \cdot n + \omega + 1 = \omega \cdot (n + 1) + 1.
   $$
   Now for every $n \in \mathbb{N}^+$, we have $\omega \cdot n < \omega \cdot n + 1 < \omega \cdot n + \omega = \omega \cdot (n + 1) < \omega \cdot \omega = \omega^2$. Taking suprema over $n \in \mathbb{N}^+$ squeezes $(\omega + 1) \cdot \omega$ cleanly:
   $$
   \omega^2 = \sup_{n < \omega} (\omega \cdot n) \le \sup_{n \in \mathbb{N}^+} (\omega \cdot n + 1) \le \sup_{n < \omega} (\omega \cdot (n + 1)) = \omega^2,
   $$
   so $(\omega + 1) \cdot \omega = \omega^2$. Substituting back gives
   $$
   (\omega + 1)^2 = \omega^2 + \omega + 1 = \omega^2 \cdot 1 + \omega^1 \cdot 1 + \omega^0 \cdot 1,
   $$
   which is strictly smaller than $\omega^2 + \omega \cdot 2 + 1$ because the failure of right distributivity caused the middle $1 \cdot \omega$ term to vanish inside $\omega^2$! $\blacksquare$

> [!example] Example: Proving That $\varepsilon_0$ Is Countable
> Prove rigorously that the ordinal $\varepsilon_0 = \sup\{\omega, \omega^\omega, \omega^{\omega^\omega}, \dots\}$ is countable.

**Solution:**
Recall our recursive sequence $\tau_0 = \omega$ and $\tau_{n+1} = \omega^{\tau_n}$, so that $\varepsilon_0 = \bigcup_{n \in \omega} \tau_n$. We prove by induction on $n \in \omega$ that every ordinal $\tau_n$ is countable.

*Base case ($n = 0$):* $\tau_0 = \omega$ is countable by definition.

*Inductive step:* Assume $\tau_n$ is countable. Consider any nonzero ordinal $\alpha \in \tau_{n+1} = \omega^{\tau_n}$. By the Cantor Normal Form Theorem, $\alpha$ has a unique expansion
$$
\alpha = \omega^{\beta_1} \cdot c_1 + \omega^{\beta_2} \cdot c_2 + \dots + \omega^{\beta_k} \cdot c_k
$$
with $k \in \mathbb{N}^+$, $\beta_1 > \beta_2 > \dots > \beta_k$, and $c_1, \dots, c_k \in \mathbb{N}^+$. Because $\omega^{\beta_1} \le \alpha < \omega^{\tau_n}$, strict monotonicity of $\xi \mapsto \omega^\xi$ implies $\beta_1 < \tau_n$, and therefore all exponents $\beta_1, \dots, \beta_k$ belong to $\tau_n$!

Define a map $\Phi: \tau_{n+1} \setminus \{0\} \to \bigcup_{k \in \mathbb{N}^+} (\tau_n \times \mathbb{N}^+)^k$ by sending $\alpha$ to the finite tuple $\bigl((\beta_1, c_1), \dots, (\beta_k, c_k)\bigr)$ determined by its Cantor Normal Form. By the uniqueness clause of the Cantor Normal Form Theorem, $\Phi$ is injective! Since $\tau_n$ and $\mathbb{N}^+$ are countable, their Cartesian product $\tau_n \times \mathbb{N}^+$ is countable, hence for each $k \in \mathbb{N}^+$ the finite power $(\tau_n \times \mathbb{N}^+)^k$ is countable, and the countable union $\bigcup_{k \in \mathbb{N}^+} (\tau_n \times \mathbb{N}^+)^k$ of finite sequences over a countable set is countable (Chapter 5/6). Since $\Phi$ injects $\tau_{n+1} \setminus \{0\}$ into a countable set, $\tau_{n+1} = \{0\} \cup (\tau_{n+1} \setminus \{0\})$ is countable!

Finally, $\varepsilon_0 = \bigcup_{n \in \omega} \tau_n$ is a countable union of countable sets (which is countable in $\mathsf{ZFC}$ by Chapter 6), so $\varepsilon_0$ is countable! $\blacksquare$

## 7.3 Exercises

### Problem 7.3.1: Generalized Base-$\beta$ Cantor Normal Form

> [!abstract] Problem Statement
> Fix an arbitrary ordinal $\beta \ge 2$. Prove that every ordinal $\alpha > 0$ can be expressed **uniquely** in the form
> $$
> \alpha = \beta^{\gamma_1} \cdot c_1 + \beta^{\gamma_2} \cdot c_2 + \dots + \beta^{\gamma_k} \cdot c_k,
> $$
> where $k \in \mathbb{N}^+$, $\gamma_1 > \gamma_2 > \dots > \gamma_k$, and $0 < c_i < \beta$ for every $i \in \{1, \dots, k\}$.

### Problem 7.3.2: Characterization of Additively Indecomposable Ordinals

> [!abstract] Problem Statement
> An ordinal $\gamma > 0$ is called **additively indecomposable** (or a **principal ordinal for addition**) if $\alpha + \beta < \gamma$ whenever $\alpha < \gamma$ and $\beta < \gamma$. Prove that for any ordinal $\gamma > 0$, the following three conditions are equivalent:
> 1. $\gamma$ is additively indecomposable;
> 2. $\alpha + \gamma = \gamma$ for every ordinal $\alpha < \gamma$;
> 3. $\gamma = \omega^\beta$ for some ordinal $\beta$.

### Problem 7.3.3: Transfinite Powers of Polynomials in $\omega$

> [!abstract] Problem Statement
> 1. Prove that $\omega^\omega = \sup\{\omega^n \mid n \in \omega\}$ and prove rigorously that $(\omega + 1)^\omega = \omega^\omega$.
> 2. More generally, for every positive integer $m \in \mathbb{N}^+$, compute the Cantor Normal Form of $(\omega^m + 1)^n$ for each $n \in \mathbb{N}^+$ and determine $(\omega^m + 1)^\omega$, proving your answer in full.

### Problem 7.3.4: Closure of Countable Ordinals Under Ordinal Arithmetic

> [!abstract] Problem Statement
> Prove (in $\mathsf{ZFC}$) that if $\alpha$ and $\beta$ are countable ordinals, then $\alpha + \beta$, $\alpha \cdot \beta$, and $\alpha^\beta$ are all countable ordinals.

### Problem 7.3.5: Hereditary Cantor Normal Form Below $\varepsilon_0$

> [!abstract] Problem Statement
> 1. Prove that if $0 < \alpha < \varepsilon_0$, then every exponent $\beta_i$ occurring in the Cantor Normal Form of $\alpha$ satisfies $\beta_i < \alpha$.
> 2. Using part (1) and Transfinite Induction, prove that every ordinal $0 < \alpha < \varepsilon_0$ admits a finite **hereditary Cantor Normal Form**—that is, every positive exponent $\beta_i$ in its Cantor Normal Form can itself be expanded in Cantor Normal Form, and recursively expanding all positive exponents terminates after finitely many steps in an expression built solely from the symbol $\omega$, positive integers $c \in \mathbb{N}^+$, $+$, $\cdot$, and exponentiation. Explain concisely why this process fails at $\alpha = \varepsilon_0$.

### Problem 7.3.6: Right Cancellation in Ordinal Arithmetic

> [!abstract] Problem Statement
> 1. Give explicit counterexamples demonstrating that right cancellation fails in general for ordinal addition ($\alpha + \gamma = \beta + \gamma \not\Rightarrow \alpha = \beta$), ordinal multiplication ($\alpha \cdot \gamma = \beta \cdot \gamma \not\Rightarrow \alpha = \beta$ with $\gamma > 0$), and ordinal exponentiation ($\alpha^\gamma = \beta^\gamma \not\Rightarrow \alpha = \beta$ with $\gamma > 0$).
> 2. Prove, however, that right cancellation **does** hold for every finite nonzero natural number $n \in \mathbb{N}^+$ in both addition and multiplication:
>    - if $\alpha + n = \beta + n$, then $\alpha = \beta$;
>    - if $\alpha \cdot n = \beta \cdot n$, then $\alpha = \beta$.

---

# 7.4 Cardinal Numbers, Cardinal Arithmetic, and König's Theorem

We just saw something startling at the end of Section 7.3: $\omega$, $\omega + 1$, $\omega \cdot 2$, $\omega^2$, $\omega^\omega$, and even the monstrous tower $\varepsilon_0$ are all **countable**—from the standpoint of pure size (bijections), they all have the exact same cardinality as $\omega$! To measure *size* rather than *order*, we want to pick one single canonical representative from each equinumerosity class of sets. Thanks to von Neumann ordinals and the Well-Ordering Theorem, that canonical representative is staring right at us: the **least ordinal** of a given size!

## Cardinals as Initial Ordinals and Hartogs's Theorem

> [!abstract] Definition: Cardinal Number (Initial Ordinal)
> An ordinal $\kappa$ is a **cardinal** (or **initial ordinal**) if $\kappa$ is not equinumerous with any strictly smaller ordinal:
> $$
> \forall \alpha < \kappa \, (\alpha \not\sim \kappa).
> $$

Every finite ordinal $n \in \omega$ is a cardinal (by the Pigeonhole Principle from Chapter 4, no finite set is equinumerous with a proper subset), and $\omega$ is a cardinal (no finite ordinal is equinumerous with $\omega$). On the other hand, $\omega + 1$, $\omega \cdot 2$, and $\varepsilon_0$ are *not* cardinals, because each is equinumerous with the strictly smaller ordinal $\omega$. Notice also that every infinite cardinal $\kappa$ is automatically a **limit ordinal**: if $\kappa = \delta + 1$ for some $\delta \ge \omega$, then the bijection $f: \delta + 1 \to \delta$ defined by $f(\delta) := 0$, $f(n) := n + 1$ for $n < \omega$, and $f(\xi) := \xi$ for $\omega \le \xi < \delta$ would show $\delta + 1 \sim \delta$, contradicting that $\kappa$ is a cardinal!

Under the Axiom of Choice (equivalently, the Well-Ordering Theorem from Chapter 6), every set can be well-ordered, hence is equinumerous with some ordinal—and therefore with a unique least ordinal!

> [!theorem] Theorem: Cardinality Assignment in $\mathsf{ZFC}$
> Under the Axiom of Choice, for every set $X$ there exists a **unique** cardinal $\kappa$, called the **cardinality** of $X$ and denoted $|X|$, such that $X \sim \kappa$. Furthermore, for all sets $X$ and $Y$:
> 1. $|X| = |Y| \iff X \sim Y$;
> 2. $|X| \le |Y| \iff X \preceq Y$;
> 3. $|X| < |Y| \iff X \prec Y$;
> 4. If $A$ is any set of cardinals, then $\sup A = \bigcup A$ is a cardinal.

**Proof:** By the Well-Ordering Theorem (Chapter 6), $X$ admits a well-ordering $(X, <)$, which by the Well-Order Representation Theorem (Section 7.1) is order-isomorphic—and hence equinumerous—to some ordinal $\alpha$. Thus the nonempty definable class $\{\beta \in \mathbf{Ord} \mid \beta \sim X\}$ has a least element $\kappa$. If any $\gamma < \kappa$ satisfied $\gamma \sim \kappa$, then $\gamma \sim X$, contradicting the minimality of $\kappa$; hence $\kappa$ is a cardinal. For uniqueness, if $\kappa_1, \kappa_2$ are cardinals with $\kappa_1 \sim X \sim \kappa_2$, then $\kappa_1 \sim \kappa_2$; by trichotomy of ordinals, neither $\kappa_1 < \kappa_2$ nor $\kappa_2 < \kappa_1$ can hold without violating the definition of a cardinal, so $\kappa_1 = \kappa_2$.

Now verify (1)–(4):
1. Immediate from uniqueness of $|X|$ and transitivity of $\sim$.
2. If $|X| \le |Y|$, then $|X| \subseteq |Y|$ provides an inclusion injection $|X| \hookrightarrow |Y|$, so $X \sim |X| \preceq |Y| \sim Y$. Conversely, suppose $X \preceq Y$, so $|X| \preceq |Y|$. If $|Y| < |X|$, then $|Y| \subseteq |X|$ gives $|Y| \preceq |X|$ as well; by the Cantor–Schröder–Bernstein Theorem (Chapter 5), $|X| \sim |Y|$, contradicting that $|X|$ is a cardinal and $|Y| < |X|$. By trichotomy of ordinals, $|X| \le |Y|$.
3. Immediate from (1) and (2).
4. Let $A$ be a set of cardinals, and set $\mu := \bigcup A$, which is an ordinal. Suppose toward a contradiction that $\alpha < \mu$ satisfies $\alpha \sim \mu$. Since $\alpha \in \bigcup A$, there exists a cardinal $\kappa \in A$ such that $\alpha \in \kappa$, meaning $\alpha < \kappa \le \mu$. Then $\alpha \subseteq \kappa \subseteq \mu \sim \alpha$, giving both $\alpha \preceq \kappa$ and $\kappa \preceq \alpha$. By Cantor–Schröder–Bernstein, $\alpha \sim \kappa$, contradicting that $\kappa$ is a cardinal and $\alpha < \kappa$! Hence $\mu = \sup A$ is a cardinal. $\blacksquare$

Wait: do uncountable cardinals actually *exist* as initial ordinals—even *without* invoking the Axiom of Choice? We know by Cantor's Theorem that $|\mathcal{P}(\omega)| > |\omega|$, yet without AC we do not know that $\mathcal{P}(\omega)$ can be well-ordered! In 1915, Friedrich Hartogs proved a gem of pure $\mathsf{ZF}$ set theory showing that for *every* set $X$, there always exists a well-ordered cardinal that cannot fit inside $X$.

> [!theorem] Theorem: Hartogs's Theorem (in $\mathsf{ZF}$)
> Working purely in $\mathsf{ZF}$ (without the Axiom of Choice), for every set $X$ there exists a least ordinal $h(X)$ such that $h(X) \not\preceq X$ (i.e., there is no injection from $h(X)$ into $X$). Moreover, $h(X)$ is always a cardinal!

**Proof:** Let $X$ be any set. By Power Set and Separation, the collection of all well-orderings of subsets of $X$,
$$
\mathcal{W}(X) := \bigl\{(A, R) \in \mathcal{P}(X) \times \mathcal{P}(X \times X) \;\big|\; (A, R) \text{ is a well-ordered set}\bigr\},
$$
is a genuine set. By the Well-Order Representation Theorem (proved in Section 7.1 purely in $\mathsf{ZF}$!), every pair $(A, R) \in \mathcal{W}(X)$ is order-isomorphic to a unique ordinal $\mathrm{otp}(A, R)$. Applying the **Axiom Schema of Replacement** to $\mathcal{W}(X)$, we obtain the set of ordinals
$$
h(X) := \bigl\{\mathrm{otp}(A, R) \;\big|\; (A, R) \in \mathcal{W}(X)\bigr\}.
$$
We first verify that $h(X) = \{\alpha \in \mathbf{Ord} \mid \alpha \preceq X\}$:
- If $\alpha \in \mathbf{Ord}$ admits an injection $f: \alpha \to X$, let $A := f[\alpha] \subseteq X$ and transfer the well-order $\in$ on $\alpha$ to $A$ by setting $R := \{(f(\xi), f(\eta)) \mid \xi \in \eta \in \alpha\}$. Then $(A, R) \in \mathcal{W}(X)$ and $(A, R) \cong (\alpha, \in)$, so $\alpha = \mathrm{otp}(A, R) \in h(X)$.
- Conversely, if $\alpha \in h(X)$, then $\alpha = \mathrm{otp}(A, R)$ for some $(A, R) \in \mathcal{W}(X)$, and the order-isomorphism $\alpha \to A \subseteq X$ is an injection witnessing $\alpha \preceq X$.

Next, $h(X)$ is a transitive set of ordinals: if $\beta \in \alpha \in h(X)$, then $\beta \subseteq \alpha \preceq X$, so $\beta \preceq X$, giving $\beta \in h(X)$. Therefore $h(X)$ is an **ordinal**!

Could $h(X) \preceq X$? By the characterization above, that would place $h(X) \in h(X)$, which is impossible for an ordinal! Hence $h(X) \not\preceq X$. Moreover, every ordinal $\alpha < h(X)$ belongs to $h(X)$ and therefore satisfies $\alpha \preceq X$; thus $h(X)$ is the **least** ordinal not injecting into $X$.

Finally, $h(X)$ is a cardinal: if $\alpha < h(X)$ satisfied $\alpha \sim h(X)$, then composing the bijection $h(X) \to \alpha$ with an injection $\alpha \hookrightarrow X$ would produce an injection $h(X) \hookrightarrow X$, contradicting $h(X) \not\preceq X$. $\blacksquare$

For any cardinal $\kappa$, we call $\kappa^+ := h(\kappa)$ the **successor cardinal** of $\kappa$. Under $\mathsf{ZFC}$, $\kappa^+$ is literally the **least cardinal strictly greater than $\kappa$**: indeed, $\kappa \preceq \kappa$ gives $\kappa \in h(\kappa) = \kappa^+$ (so $\kappa < \kappa^+$), and any cardinal $\mu > \kappa$ satisfies $\mu \not\preceq \kappa$ (by Theorem part (2)), forcing $\kappa^+ = h(\kappa) \le \mu$. In particular, $\omega^+ = \omega_1 = \aleph_1$ is the **first uncountable ordinal**!

## The Aleph and Beth Hierarchies

Using Three-Case Transfinite Recursion, we can now enumerate **all** infinite cardinals in strictly increasing order—giving rise to Georg Cantor's iconic **Aleph hierarchy**—and compare it against the iterated power-set **Beth hierarchy**.

> [!abstract] Definition: The Aleph ($\aleph_\alpha$) and Beth ($\beth_\alpha$) Hierarchies
> By Three-Case Transfinite Recursion on $\mathbf{Ord}$, define:
> 1. **The Aleph Hierarchy:**
> $$
> \begin{aligned}
> \aleph_0 &:= \omega, \\
> \aleph_{\alpha+1} &:= \aleph_\alpha^+, \\
> \aleph_\lambda &:= \sup_{\beta < \lambda} \aleph_\beta \qquad (\lambda \text{ a limit ordinal}).
> \end{aligned}
> $$
> (When emphasizing its role as an initial ordinal rather than a cardinal size, we frequently write $\omega_\alpha$ for the exact same object $\aleph_\alpha$; thus $\omega_0 = \omega = \aleph_0$ and $\omega_1 = \aleph_1$.)
> 2. **The Beth Hierarchy:**
> $$
> \begin{aligned}
> \beth_0 &:= \aleph_0, \\
> \beth_{\alpha+1} &:= |\mathcal{P}(\beth_\alpha)|, \\
> \beth_\lambda &:= \sup_{\beta < \lambda} \beth_\beta \qquad (\lambda \text{ a limit ordinal}).
> \end{aligned}
> $$

Let us verify immediately that the Aleph hierarchy exhausts *every* infinite cardinal without skipping a single one!

> [!theorem] Proposition: Exhaustion of All Infinite Cardinals by $\aleph_\alpha$
> 1. For every ordinal $\alpha$, $\aleph_\alpha$ is an infinite cardinal, and $\alpha < \beta \implies \aleph_\alpha < \aleph_\beta$.
> 2. In $\mathsf{ZFC}$, for every infinite cardinal $\kappa$, there exists a **unique** ordinal $\alpha$ such that $\kappa = \aleph_\alpha$.
> 3. For every ordinal $\alpha$, $\aleph_\alpha \le \beth_\alpha$.

**Proof:**
1. By Three-Case Transfinite Induction on $\alpha$: $\aleph_0 = \omega$ is an infinite cardinal; if $\aleph_\alpha$ is an infinite cardinal, then $\aleph_{\alpha+1} = \aleph_\alpha^+$ is a strictly larger cardinal; and if $\lambda$ is a limit ordinal and each $\aleph_\beta$ ($\beta < \lambda$) is an infinite cardinal, then $\aleph_\lambda = \sup_{\beta < \lambda} \aleph_\beta$ is a cardinal (by our Cardinality Assignment Theorem, part (4)) strictly larger than every $\aleph_\beta$ (since $\beta < \lambda$ implies $\beta + 1 < \lambda$, giving $\aleph_\beta < \aleph_{\beta+1} \le \aleph_\lambda$). Strict monotonicity $\alpha < \beta \implies \aleph_\alpha < \aleph_\beta$ follows immediately by induction on $\beta$.
2. Let $\kappa$ be any infinite cardinal. Because $\xi \mapsto \aleph_\xi$ is strictly increasing, we have $\xi \le \aleph_\xi$ for every ordinal $\xi$ (by the two-line argument from Section 7.3!). In particular, $\kappa \le \aleph_\kappa$, so the class $\{\xi \in \mathbf{Ord} \mid \aleph_\xi \ge \kappa\}$ is nonempty; let $\alpha$ be its least element. We claim $\aleph_\alpha = \kappa$. Suppose toward a contradiction that $\aleph_\alpha > \kappa$.
   - $\alpha$ cannot be $0$, because $\kappa$ is infinite, hence $\kappa \ge \omega = \aleph_0$.
   - $\alpha$ cannot be a successor $\beta + 1$, because minimality of $\alpha$ yields $\aleph_\beta < \kappa$, which forces $\aleph_{\beta+1} = \aleph_\beta^+ \le \kappa$ (as $\kappa$ is a cardinal strictly above $\aleph_\beta$), contradicting $\aleph_\alpha > \kappa$.
   - $\alpha$ cannot be a limit ordinal, because minimality of $\alpha$ gives $\aleph_\beta < \kappa$ for all $\beta < \alpha$, whence $\aleph_\alpha = \sup_{\beta < \alpha} \aleph_\beta \le \kappa$, contradicting $\aleph_\alpha > \kappa$.

   Therefore $\kappa = \aleph_\alpha$, and uniqueness of $\alpha$ follows from strict monotonicity in part (1).
3. By Three-Case Transfinite Induction: $\aleph_0 = \beth_0$; if $\aleph_\alpha \le \beth_\alpha$, then Cantor's Theorem gives $\aleph_\alpha \le \beth_\alpha < |\mathcal{P}(\beth_\alpha)| = \beth_{\alpha+1}$, so since $\beth_{\alpha+1}$ is a cardinal strictly above $\aleph_\alpha$ we get $\aleph_{\alpha+1} = \aleph_\alpha^+ \le \beth_{\alpha+1}$; and limit stages follow directly by taking suprema. $\blacksquare$

## Cardinal Arithmetic and Hessenberg's Theorem

Now let us define addition, multiplication, and exponentiation for cardinal numbers! Notice how unlike ordinal arithmetic—which is defined recursively to track order—cardinal arithmetic is defined directly via disjoint unions, Cartesian products, and function sets!

> [!abstract] Definition: Cardinal Arithmetic
> Let $\kappa$ and $\mu$ be cardinals, and let $\{\kappa_i\}_{i \in I}$ be any set-indexed family of cardinals. We define:
> 1. **Binary Cardinal Addition:**
> $$
> \kappa + \mu := \bigl|(\kappa \times \{0\}) \cup (\mu \times \{1\})\bigr|;
> $$
> 2. **Binary Cardinal Multiplication:**
> $$
> \kappa \cdot \mu := |\kappa \times \mu|;
> $$
> 3. **Cardinal Exponentiation:**
> $$
> \kappa^\mu := |\kappa^\mu|,
> $$
> where $\kappa^\mu$ on the right-hand side denotes the set of all functions $f: \mu \to \kappa$;
> 4. **Indexed Cardinal Sums and Products:**
> $$
> \sum_{i \in I} \kappa_i := \Bigl|\bigcup_{i \in I} (\kappa_i \times \{i\})\Bigr|, \qquad \prod_{i \in I} \kappa_i := \Bigl|\prod_{i \in I} \kappa_i\Bigr|,
> $$
> where $\prod_{i \in I} \kappa_i = \bigl\{f: I \to \bigcup_{i \in I} \kappa_i \;\big|\; \forall i \in I \, (f(i) \in \kappa_i)\bigr\}$ is the Cartesian product of the family.

> [!warning] Cardinal vs. Ordinal Arithmetic — Never Confuse Identical Symbols!
> Because every cardinal is *also* an ordinal, the symbols $+$, $\cdot$, and exponentiation are heavily overloaded! Their meanings diverge radically on infinite sets:
> - As **ordinals**, $\omega + 1 > \omega$, $2 \cdot \omega = \omega < \omega \cdot 2$, and **$2^\omega = \sup_{n < \omega} 2^n = \omega$** (countable!).
> - As **cardinals**, $\aleph_0 + 1 = \aleph_0$, $2 \cdot \aleph_0 = \aleph_0 = \aleph_0 \cdot 2$, and **$2^{\aleph_0} = |\mathcal{P}(\omega)| = \mathfrak{c} > \aleph_0$** (uncountable!).
>
> Throughout Section 7.4, whenever operations are applied to cardinals denoted $\kappa, \mu, \nu, \lambda, \aleph_\alpha, \beth_\alpha$, or $\mathfrak{c}$, they always denote **cardinal arithmetic** unless explicitly specified otherwise!

It is immediate from canonical bijections on disjoint unions and Cartesian products that cardinal addition and multiplication are **commutative**, **associative**, **monotone** in both arguments, and satisfy **distributivity** ($\kappa \cdot (\mu + \nu) = \kappa \cdot \mu + \kappa \cdot \nu$). Likewise, identifying each subset $A \subseteq \kappa$ with its indicator function $\mathbf{1}_A: \kappa \to 2 = \{0, 1\}$ yields the fundamental identity
$$
|\mathcal{P}(\kappa)| = 2^\kappa,
$$
so $\beth_{\alpha+1} = 2^{\beth_\alpha}$ and $\mathfrak{c} = |\mathbb{R}| = 2^{\aleph_0} = \beth_1$.

In Chapters 4 and 5, we proved that $\aleph_0 \cdot \aleph_0 = \aleph_0$ via Cantor's pairing function on $\mathbb{N} \times \mathbb{N}$. Does the same miraculous collapse happen for *every* infinite cardinal $\kappa$—even uncountable ones like $\aleph_1$, $\mathfrak{c}$, or $\aleph_\omega$? Yes! In 1906, Gerhard Hessenberg proved that **every** infinite cardinal absorbs itself under multiplication. His proof is one of the cleanest transfinite arguments in all of mathematics: we generalize Cantor's diagonal pairing order on $\mathbb{N} \times \mathbb{N}$ to a canonical well-ordering of the entire class $\mathbf{Ord} \times \mathbf{Ord}$!

> [!theorem] Theorem: Hessenberg's Theorem (Cardinal Absorption Law)
> For every infinite cardinal $\kappa$,
> $$
> \kappa \cdot \kappa = \kappa.
> $$

**Proof:** Define the **canonical binary relation $\triangleleft$** on $\mathbf{Ord} \times \mathbf{Ord}$ by declaring $(\alpha_1, \beta_1) \triangleleft (\alpha_2, \beta_2)$ if and only if one of the following three mutually exclusive conditions holds:
1. $\max(\alpha_1, \beta_1) < \max(\alpha_2, \beta_2)$; or
2. $\max(\alpha_1, \beta_1) = \max(\alpha_2, \beta_2)$ and $\alpha_1 < \alpha_2$; or
3. $\max(\alpha_1, \beta_1) = \max(\alpha_2, \beta_2)$, $\alpha_1 = \alpha_2$, and $\beta_1 < \beta_2$.

*Step 1: Verify that $\triangleleft$ strictly well-orders $\mathbf{Ord} \times \mathbf{Ord}$ (and hence every $\kappa \times \kappa$).*
Notice that $(\alpha_1, \beta_1) \triangleleft (\alpha_2, \beta_2)$ is simply the lexicographic order on the triples $(\max(\alpha, \beta), \alpha, \beta) \in \mathbf{Ord}^3$, and the map $(\alpha, \beta) \mapsto (\max(\alpha, \beta), \alpha, \beta)$ is injective. Thus $\triangleleft$ is irreflexive, transitive, and trichotomous. To verify well-foundedness, let $S \subseteq \mathbf{Ord} \times \mathbf{Ord}$ be any nonempty set. First let $m$ be the least element of the nonempty set of ordinals $\{\max(\alpha, \beta) \mid (\alpha, \beta) \in S\}$; next let $\alpha_0$ be the least element of $\{\alpha \mid \exists \beta \, ((\alpha, \beta) \in S \land \max(\alpha, \beta) = m)\}$; finally let $\beta_0$ be the least element of $\{\beta \mid (\alpha_0, \beta) \in S \land \max(\alpha_0, \beta) = m\}$. Then $(\alpha_0, \beta_0)$ is the unique $\triangleleft$-least element of $S$.

*Step 2: Minimal counterexample on infinite cardinals.*
Suppose toward a contradiction that the class of infinite cardinals $\kappa$ with $\kappa \cdot \kappa \neq \kappa$ is nonempty, and let $\kappa$ be its **least** element. Clearly $\kappa \times \{0\} \subseteq \kappa \times \kappa$ gives $\kappa \le |\kappa \times \kappa| = \kappa \cdot \kappa$, so our assumption forces $|\kappa \times \kappa| > \kappa$.

Apply the Well-Order Representation Theorem (Section 7.1) to the well-ordered set $(\kappa \times \kappa, \triangleleft)$: there exist a unique ordinal $\theta$ and an order-isomorphism
$$
F: (\kappa \times \kappa, \triangleleft) \xrightarrow{\;\sim\;} (\theta, \in).
$$
Since $|\theta| = |\kappa \times \kappa| > \kappa$ and $\kappa$ is a cardinal, we must have $\theta > \kappa$ (if $\theta \le \kappa$, then $|\theta| \le \kappa$, contradiction). Consequently, $\kappa \in \theta$, so there is a unique pair $(\alpha, \beta) \in \kappa \times \kappa$ such that $F(\alpha, \beta) = \kappa$.

Because $F$ is an order-isomorphism, $F$ maps the strict initial segment
$$
I_{(\alpha, \beta)} := \{(\xi, \eta) \in \kappa \times \kappa \mid (\xi, \eta) \triangleleft (\alpha, \beta)\}
$$
bijectively onto the ordinal $\kappa = \{\zeta \in \theta \mid \zeta < \kappa\}$, whence $|I_{(\alpha, \beta)}| = \kappa$.

Now put $\delta := \max(\alpha, \beta)$ and $\gamma := \delta + 1$. Since $\alpha < \kappa$ and $\beta < \kappa$, we have $\delta < \kappa$. Earlier we observed that every infinite cardinal $\kappa$ is a limit ordinal (so $\kappa = \bigcup \kappa$), which means there exists $\eta \in \kappa$ with $\delta \in \eta$, giving $\gamma = \delta + 1 \le \eta < \kappa$.

Look at every pair $(\xi, \eta) \in I_{(\alpha, \beta)}$: by definition of $\triangleleft$, we have $\max(\xi, \eta) \le \max(\alpha, \beta) = \delta < \gamma$, so $\xi < \gamma$ and $\eta < \gamma$. Therefore
$$
I_{(\alpha, \beta)} \subseteq \gamma \times \gamma!
$$
Taking cardinalities yields
$$
\kappa = |I_{(\alpha, \beta)}| \le |\gamma \times \gamma| = |\gamma| \cdot |\gamma|.
$$
Because $\gamma < \kappa$ and $\kappa$ is a cardinal, we have $|\gamma| < \kappa$. Now split into two cases:
- *Case 1 ($|\gamma|$ is finite):* Then $|\gamma| \cdot |\gamma|$ is a finite natural number, contradicting $\kappa \le |\gamma| \cdot |\gamma|$ because $\kappa$ is infinite.
- *Case 2 ($|\gamma|$ is an infinite cardinal):* Since $|\gamma| < \kappa$, the minimality of $\kappa$ ensures that Hessenberg's Theorem holds for $|\gamma|$, giving $|\gamma| \cdot |\gamma| = |\gamma| < \kappa$, again contradicting $\kappa \le |\gamma| \cdot |\gamma|$!

Both cases produce a contradiction! Therefore $\kappa \cdot \kappa = \kappa$ holds for every infinite cardinal $\kappa$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 7.4 - Hessenberg's Canonical Well-Order $\triangleleft$ on $\kappa \times \kappa$
> *Side-by-side view of finite shells $m = \max(\alpha, \beta) \in \{0, 1, 2\}$ ordered lexicographically by $(\max(\alpha, \beta), \alpha, \beta)$ alongside the transfinite initial segment $I_{(\alpha, \beta)} \subseteq \gamma \times \gamma$ yielding the minimal-counterexample contradiction $\kappa \le |\gamma| \cdot |\gamma| < \kappa$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch07 - Ordinal and Cardinal Arithmetic/fig_7_4_hessenberg_order/fig_7_4_hessenberg_order.webp`

Hessenberg's Theorem collapses *all* infinite cardinal addition and multiplication into a single one-line formula!

> [!theorem] Corollary: Absorption Laws and the Cardinal Union Bound
> Let $\kappa$ and $\mu$ be cardinals, at least one of which is infinite.
> 1. $\kappa + \mu = \max(\kappa, \mu)$.
> 2. If $\kappa > 0$ and $\mu > 0$, then $\kappa \cdot \mu = \max(\kappa, \mu)$.
> 3. **Cardinal Union Bound:** If $\lambda$ is an infinite cardinal and $\{A_i\}_{i \in I}$ is a family of sets with $|I| \le \lambda$ and $|A_i| \le \lambda$ for every $i \in I$, then $\bigl|\bigcup_{i \in I} A_i\bigr| \le \lambda$.

**Proof:** Set $\lambda := \max(\kappa, \mu)$, which is infinite.
1. $\lambda \le \kappa + \mu \le \lambda + \lambda = 2 \cdot \lambda \le \lambda \cdot \lambda = \lambda$, so $\kappa + \mu = \lambda$.
2. For $\kappa, \mu \ge 1$, $\lambda = \lambda \cdot 1 \le \kappa \cdot \mu \le \lambda \cdot \lambda = \lambda$, so $\kappa \cdot \mu = \lambda$.
3. Using the Axiom of Choice, for each $i \in I$ with $A_i \neq \emptyset$, choose a surjection $\phi_i: \lambda \twoheadrightarrow A_i$ (possible because $0 < |A_i| \le \lambda$ implies an injection $A_i \hookrightarrow \lambda$ with a left-inverse surjection $\lambda \twoheadrightarrow A_i$). Let $I' := \{i \in I \mid A_i \neq \emptyset\}$. Then the map $\Phi: I' \times \lambda \to \bigcup_{i \in I} A_i$ given by $\Phi(i, \xi) := \phi_i(\xi)$ is surjective. Using AC once more to pick a right inverse $\bigcup_{i \in I} A_i \hookrightarrow I' \times \lambda$, we obtain
   $$
   \Bigl|\bigcup_{i \in I} A_i\Bigr| \le |I' \times \lambda| = |I'| \cdot \lambda \le \lambda \cdot \lambda = \lambda. \qquad \blacksquare
   $$

## Cofinality: Regular vs. Singular Cardinals

Since infinite cardinal addition and multiplication have completely collapsed to $\max$, all the real mystery of infinite cardinals lives in **cardinal exponentiation** $\kappa^\mu$—and the key structural invariant controlling cardinal exponentiation is **cofinality**: how short a ladder do you need to climb to the top of a limit ordinal?

> [!abstract] Definition: Cofinal Subset, Cofinality, Regular and Singular Cardinals
> Let $\alpha$ be a limit ordinal.
> 1. A subset $C \subseteq \alpha$ is **cofinal** in $\alpha$ if $\sup C = \alpha$—equivalently, $\forall \xi < \alpha \, \exists \eta \in C \, (\xi < \eta)$.
> 2. A function $f: \beta \to \alpha$ is **cofinal** in $\alpha$ if its range $f[\beta]$ is cofinal in $\alpha$ (i.e., $\sup_{\xi < \beta} f(\xi) = \alpha$).
> 3. The **cofinality** of $\alpha$, denoted $\mathrm{cf}(\alpha)$, is the least ordinal $\beta$ for which there exists a cofinal function $f: \beta \to \alpha$. (For completeness, one sets $\mathrm{cf}(0) := 0$ and $\mathrm{cf}(\beta + 1) := 1$.)
> 4. An infinite cardinal $\kappa$ is called **regular** if $\mathrm{cf}(\kappa) = \kappa$, and **singular** if $\mathrm{cf}(\kappa) < \kappa$.

Let us establish the essential properties of cofinality—including why $\mathrm{cf}(\alpha)$ is always a regular cardinal and why $\aleph_0$ and every successor cardinal $\kappa^+$ are regular!

> [!theorem] Proposition: Fundamental Properties of Cofinality and Regular Cardinals
> Let $\alpha$ be a limit ordinal.
> 1. There exists a **strictly increasing** cofinal function $h: \mathrm{cf}(\alpha) \to \alpha$. Consequently, $\mathrm{cf}(\alpha)$ also equals the least order type $\mathrm{otp}(C, \in)$ of a cofinal subset $C \subseteq \alpha$.
> 2. $\mathrm{cf}(\alpha)$ is an infinite cardinal satisfying $\aleph_0 \le \mathrm{cf}(\alpha) \le |\alpha| \le \alpha$, and $\mathrm{cf}(\mathrm{cf}(\alpha)) = \mathrm{cf}(\alpha)$ (so $\mathrm{cf}(\alpha)$ is always a regular cardinal!).
> 3. $\aleph_0 = \omega$ is regular, and (under $\mathsf{ZFC}$) every infinite successor cardinal $\kappa^+$ is regular.

**Proof:**
1. Set $\beta := \mathrm{cf}(\alpha)$, and let $f: \beta \to \alpha$ be a cofinal function. Define $h: \beta \to \alpha$ by Transfinite Recursion on $\xi < \beta$:
   $$
   h(\xi) := \max\Bigl(f(\xi),\, \sup_{\eta < \xi} \bigl(h(\eta) + 1\bigr)\Bigr).
   $$
   We must check that $h(\xi)$ stays strictly below $\alpha$ for every $\xi < \beta$! Suppose toward a contradiction that $\xi < \beta$ is least such that $\sup_{\eta < \xi} (h(\eta) + 1) = \alpha$. Could $\sup_{\eta < \xi} h(\eta) < \alpha$? If $\gamma := \sup_{\eta < \xi} h(\eta) < \alpha$, then since $\alpha$ is a limit ordinal we would have $\gamma + 1 < \alpha$, whence $\sup_{\eta < \xi} (h(\eta) + 1) \le \gamma + 1 < \alpha$, contradiction! Therefore $\sup_{\eta < \xi} h(\eta) = \alpha$, meaning $h|_\xi: \xi \to \alpha$ is a cofinal map with domain $\xi < \beta$, contradicting the minimality of $\beta = \mathrm{cf}(\alpha)$!

   Thus $h(\xi) < \alpha$ is well-defined for all $\xi < \beta$. For every $\eta < \xi < \beta$, $h(\eta) < h(\eta) + 1 \le h(\xi)$, so $h$ is strictly increasing; and $f(\xi) \le h(\xi)$ for all $\xi < \beta$, so $h$ is cofinal in $\alpha$. Since $h: (\beta, \in) \to (h[\beta], \in)$ is an order-isomorphism, $C := h[\beta]$ is a cofinal subset of $\alpha$ with $\mathrm{otp}(C, \in) = \beta$; conversely, any cofinal subset $C' \subseteq \alpha$ yields a cofinal map $\mathrm{otp}(C', \in) \to \alpha$, so $\beta \le \mathrm{otp}(C', \in)$.

2. First, no finite ordinal $n < \omega$ can map cofinally into a limit ordinal $\alpha$, because $f[n]$ is a finite set of ordinals strictly below $\alpha$, so its supremum equals $\max f[n] < \alpha$ (or $0 < \alpha$ if $n = 0$). Hence $\mathrm{cf}(\alpha) \ge \omega = \aleph_0$. Next, any bijection $|\alpha| \to \alpha$ is cofinal, so $\mathrm{cf}(\alpha) \le |\alpha| \le \alpha$.

   To see that $\beta := \mathrm{cf}(\alpha)$ is a cardinal, suppose $\gamma < \beta$ satisfied $\gamma \sim \beta$ via a bijection $b: \gamma \to \beta$; then $f \circ b: \gamma \to \alpha$ would be cofinal, contradicting the minimality of $\beta$.

   Finally, let $\delta := \mathrm{cf}(\beta)$ and let $g: \delta \to \beta$ be cofinal. Let $h: \beta \to \alpha$ be the strictly increasing cofinal map from part (1). Then $h \circ g: \delta \to \alpha$ is cofinal in $\alpha$: for any $\zeta < \alpha$, choose $\xi < \beta$ with $\zeta < h(\xi)$, and choose $\eta < \delta$ with $\xi < g(\eta)$; since $h$ is strictly increasing, $\zeta < h(\xi) < h(g(\eta))$. By minimality of $\beta = \mathrm{cf}(\alpha)$, we get $\beta \le \delta = \mathrm{cf}(\beta) \le \beta$, so $\mathrm{cf}(\beta) = \beta$.

3. Since $\omega \le \mathrm{cf}(\omega) \le \omega$, $\aleph_0 = \omega$ is regular. Now let $\kappa$ be any infinite cardinal, and suppose toward a contradiction that $\mu := \mathrm{cf}(\kappa^+) < \kappa^+$, so $\mu \le \kappa$. Let $f: \mu \to \kappa^+$ be cofinal. Because $\kappa^+$ is a limit ordinal and $f$ is cofinal, every ordinal $\zeta < \kappa^+$ satisfies $\zeta < f(\xi)$ (i.e., $\zeta \in f(\xi)$) for some $\xi < \mu$; hence
   $$
   \kappa^+ = \bigcup_{\xi < \mu} f(\xi).
   $$
   For every $\xi < \mu$, $f(\xi) < \kappa^+$ implies $|f(\xi)| \le \kappa$. Applying the **Cardinal Union Bound** (which uses AC!) with $\lambda = \kappa$ and $|I| = \mu \le \kappa$ gives
   $$
   \kappa^+ = \Bigl|\bigcup_{\xi < \mu} f(\xi)\Bigr| \le \kappa,
   $$
   contradicting $\kappa < \kappa^+$! Therefore $\mathrm{cf}(\kappa^+) = \kappa^+$, so every infinite successor cardinal is regular. $\blacksquare$

What about *limit* cardinals like $\aleph_\omega = \sup_{n < \omega} \aleph_n$? Clearly the map $n \mapsto \aleph_n$ climbs all the way to the top of $\aleph_\omega$ in just $\omega$ steps! Thus $\mathrm{cf}(\aleph_\omega) = \omega < \aleph_\omega$, making $\aleph_\omega$ our first **singular** cardinal!

## König's Theorem and the Continuum Hypothesis

How large can the continuum $2^{\aleph_0}$ be? Cantor's Theorem tells us $2^{\aleph_0} > \aleph_0$, so $2^{\aleph_0} \ge \aleph_1$. Could $2^{\aleph_0}$ equal $\aleph_2$? Could it equal $\aleph_\omega$? In 1905, Julius König proved a breathtaking generalization of Cantor's diagonal argument that places the single strongest absolute ZFC restriction known on cardinal exponentiation!

> [!theorem] Theorem: König's Theorem (1905)
> Let $I$ be any index set, and let $\{\kappa_i\}_{i \in I}$ and $\{\lambda_i\}_{i \in I}$ be families of cardinals such that $\kappa_i < \lambda_i$ for every $i \in I$. Then
> $$
> \sum_{i \in I} \kappa_i < \prod_{i \in I} \lambda_i.
> $$

**Proof:** If $I = \emptyset$, then $\sum_{i \in \emptyset} \kappa_i = |\emptyset| = 0$ while $\prod_{i \in \emptyset} \lambda_i = |\{\emptyset\}| = 1$ (consisting of the unique empty function), and $0 < 1$ holds. Assume $I \neq \emptyset$. Since $0 \le \kappa_i < \lambda_i$ for every $i \in I$, each ordinal $\lambda_i$ is at least $1$, so $0 \in \lambda_i$ for all $i \in I$. Thus the constant-$0$ function belongs to $\prod_{i \in I} \lambda_i$, proving $\prod_{i \in I} \lambda_i \neq \emptyset$ (so $\prod_{i \in I} \lambda_i \ge 1$). If $\sum_{i \in I} \kappa_i = 0$, the strict inequality $0 < \prod_{i \in I} \lambda_i$ holds trivially.

Assume now that $S := \bigsqcup_{i \in I} \kappa_i = \bigcup_{i \in I} (\kappa_i \times \{i\})$ is nonempty, and put $P := \prod_{i \in I} \lambda_i$. We prove by diagonalization that **no function $F: S \to P$ can be surjective!**

Let $F: S \to P$ be an arbitrary function. For each element $(\alpha, i) \in S$, $F(\alpha, i)$ is a function in $P = \prod_{j \in I} \lambda_j$, so its $i$-th coordinate is $F(\alpha, i)(i) \in \lambda_i$. For each index $i \in I$, collect all $i$-th coordinates produced by the $i$-th summand $\kappa_i \times \{i\}$:
$$
D_i := \bigl\{F(\alpha, i)(i) \;\big|\; \alpha \in \kappa_i\bigr\} \subseteq \lambda_i.
$$
Because $D_i$ is the image of $\kappa_i$ under the map $\alpha \mapsto F(\alpha, i)(i)$, we have $|D_i| \le |\kappa_i| = \kappa_i < \lambda_i$. Consequently, $D_i$ cannot equal $\lambda_i$: the complement $\lambda_i \setminus D_i$ is a **nonempty** subset of the ordinal $\lambda_i$!

Define the diagonal function $d \in \prod_{i \in I} \lambda_i$ by picking the least missing element in every coordinate:
$$
d(i) := \min(\lambda_i \setminus D_i) \qquad \text{for every } i \in I.
$$
We claim that $d \notin F[S]$. Take any $(\alpha, i) \in S$. By definition of $D_i$, we have $F(\alpha, i)(i) \in D_i$, whereas $d(i) \in \lambda_i \setminus D_i$, so $F(\alpha, i)(i) \neq d(i)$ and therefore $F(\alpha, i) \neq d$! Hence $F$ is not surjective.

Finally, why does the nonexistence of any surjection $S \twoheadrightarrow P$ force $|S| < |P|$? Suppose toward a contradiction that $|P| \le |S|$, i.e., there exists an injection $j: P \hookrightarrow S$. Since $P$ is nonempty (containing the constant-$0$ function $g_0$), we can define a surjection $F: S \twoheadrightarrow P$ by setting $F(j(g)) := g$ for $j(g) \in \mathrm{ran}(j)$ and $F(s) := g_0$ for $s \in S \setminus \mathrm{ran}(j)$—contradicting what we just proved! Therefore $\sum_{i \in I} \kappa_i = |S| < |P| = \prod_{i \in I} \lambda_i$. $\blacksquare$

Pause to see Cantor's Theorem hiding right inside König's Theorem: set $\kappa_i := 1$ and $\lambda_i := 2$ for every $i \in I$. Then König's Theorem reads $|I| = \sum_{i \in I} 1 < \prod_{i \in I} 2 = 2^{|I|}$! Now unleash König's Theorem on the cofinality of $2^\kappa$!

> [!theorem] Corollary: König's Bound on Cardinal Powers
> For every infinite cardinal $\kappa$,
> $$
> \mathrm{cf}(2^\kappa) > \kappa.
> $$
> In particular, $\mathrm{cf}(2^{\aleph_0}) > \aleph_0$, and consequently **$2^{\aleph_0} \neq \aleph_\omega$**.

**Proof:** Suppose toward a contradiction that $\mu := \mathrm{cf}(2^\kappa) \le \kappa$. Let $f: \mu \to 2^\kappa$ be a cofinal function. Since $2^\kappa$ is an infinite cardinal (hence a limit ordinal) and $f$ is cofinal, we have $2^\kappa = \bigcup_{\xi < \mu} f(\xi)$, with $|f(\xi)| < 2^\kappa$ for every $\xi < \mu$. Setting $\kappa_\xi := |f(\xi)|$ and $\lambda_\xi := 2^\kappa$ for each $\xi \in \mu$, we have $\kappa_\xi < \lambda_\xi$ for all $\xi < \mu$. Applying **König's Theorem** over $I = \mu$ gives:
$$
2^\kappa = \Bigl|\bigcup_{\xi < \mu} f(\xi)\Bigr| \le \sum_{\xi < \mu} |f(\xi)| < \prod_{\xi < \mu} 2^\kappa = |(2^\kappa)^\mu|.
$$
Now evaluate $|(2^\kappa)^\mu|$ via the canonical currying bijection $\Psi: (2^\kappa)^\mu \to 2^{\mu \times \kappa}$ defined by $\Psi(F)(\xi, \alpha) := F(\xi)(\alpha)$ (clearly bijective with inverse $\Psi^{-1}(G)(\xi)(\alpha) := G(\xi, \alpha)$). Since $\mu \le \kappa$ and $\kappa$ is infinite, Hessenberg's Theorem gives $|\mu \times \kappa| = \mu \cdot \kappa \le \kappa \cdot \kappa = \kappa$, so
$$
|(2^\kappa)^\mu| = |2^{\mu \times \kappa}| = 2^{\mu \cdot \kappa} \le 2^\kappa.
$$
Chaining these inequalities produces $2^\kappa < 2^\kappa$, an outright contradiction! Therefore $\mathrm{cf}(2^\kappa) > \kappa$.

Finally, setting $\kappa = \aleph_0$ gives $\mathrm{cf}(2^{\aleph_0}) > \aleph_0 = \omega$. Since $\mathrm{cf}(\aleph_\omega) = \omega$, it follows immediately that $2^{\aleph_0} \neq \aleph_\omega$. $\blacksquare$

What an astonishing conclusion! Purely from the axioms of $\mathsf{ZFC}$, we know that $2^{\aleph_0} \ge \aleph_1$ (Cantor) and $2^{\aleph_0} \neq \aleph_\omega$ (König)—and similarly $2^{\aleph_0}$ can never equal $\aleph_{\omega + \omega}$, $\aleph_{\omega_1 \cdot \omega}$, or *any* cardinal of countable cofinality. Yet can $\mathsf{ZFC}$ tell us the *exact* Aleph number of the continuum $2^{\aleph_0}$?

This question leads directly to the most famous open problem of late nineteenth- and twentieth-century set theory:

> [!abstract] Definition: The Continuum Hypothesis ($\mathsf{CH}$) and Generalized Continuum Hypothesis ($\mathsf{GCH}$)
> 1. The **Continuum Hypothesis ($\mathsf{CH}$)** asserts that $2^{\aleph_0} = \aleph_1$ (equivalently, $\mathfrak{c} = \aleph_1$, or $\beth_1 = \aleph_1$—meaning there exists no set whose cardinality lies strictly between $\aleph_0$ and $2^{\aleph_0}$).
> 2. The **Generalized Continuum Hypothesis ($\mathsf{GCH}$)** asserts that for every ordinal $\alpha$,
> $$
> 2^{\aleph_\alpha} = \aleph_{\alpha+1},
> $$
> equivalently $\beth_\alpha = \aleph_\alpha$ for every ordinal $\alpha$.

Georg Cantor spent decades trying in vain to prove $\mathsf{CH}$, and David Hilbert placed it at the very top of his celebrated 1900 list of 23 problems for the twentieth century. The resolution, arriving in two monumental acts across a quarter-century, transformed modern mathematical logic:
- In **1938**, **Kurt Gödel** constructed the inner model $L$ of *constructible sets* inside any model of $\mathsf{ZF}$ and proved that $L$ satisfies $\mathsf{ZFC} + \mathsf{GCH}$! Thus, if $\mathsf{ZF}$ is consistent, then $\mathsf{CH}$ (and $\mathsf{GCH}$) **cannot be disproved** from $\mathsf{ZFC}$.
- In **1963**, **Paul Cohen** invented the revolutionary technique of *forcing* to expand models of $\mathsf{ZFC}$ by adjoining generic sets of reals, proving that if $\mathsf{ZF}$ is consistent, then $\mathsf{ZFC} + \neg\mathsf{CH}$ is also consistent! Indeed, Cohen and Robert Solovay showed that **König's Bound $\mathrm{cf}(\kappa) > \aleph_0$ is the ONLY restriction $\mathsf{ZFC}$ places on $2^{\aleph_0}$**: for *any* cardinal $\kappa$ with $\mathrm{cf}(\kappa) > \aleph_0$—such as $\aleph_1$, $\aleph_2$, $\aleph_{17}$, or $\aleph_{\omega_1}$—it is consistent with $\mathsf{ZFC}$ that $2^{\aleph_0} = \kappa$!

> [!note] A Deep Echo of Chapter 15
> The independence of $\mathsf{CH}$ from $\mathsf{ZFC}$ is the grand set-theoretic counterpart to Gödel's Incompleteness Theorems, which we will prove in full in Chapters 14 and 15! While Gödel's First Incompleteness Theorem constructs a *metamathematical* sentence undecidable in $\mathsf{PA}$ or $\mathsf{ZFC}$, the Gödel–Cohen independence theorem demonstrates that even a concrete, classical mathematical question about the real line $\mathbb{R}$ lies fundamentally beyond the deductive reach of $\mathsf{ZFC}$.

Let us close Section 7.4 with two illuminating worked examples applying Hessenberg's Theorem and König's Bound.

> [!example] Example: Computing Cardinal Powers via Hessenberg's Theorem
> 1. Prove that $\aleph_0^{\aleph_0} = 2^{\aleph_0} = \mathfrak{c}$, and more generally that $\kappa^\kappa = 2^\kappa$ for every infinite cardinal $\kappa$.
> 2. Compute $\mathfrak{c} + \aleph_0$, $\mathfrak{c} \cdot \aleph_0$, $\mathfrak{c} \cdot \mathfrak{c}$, and $\mathfrak{c}^{\aleph_0}$ (thus determining the cardinality of the set $\mathbb{R}^\mathbb{N}$ of all infinite sequences of real numbers!).

**Solution:**
1. Let $\kappa$ be any infinite cardinal. Because $2 \subseteq \kappa$, every function $\kappa \to 2$ is also a function $\kappa \to \kappa$, so $2^\kappa \le \kappa^\kappa$. For the upper bound, notice that every function $f: \kappa \to \kappa$ is literally a subset of the Cartesian product $\kappa \times \kappa$ (its graph!). Hence the inclusion map $\kappa^\kappa \hookrightarrow \mathcal{P}(\kappa \times \kappa)$ is injective, yielding
   $$
   \kappa^\kappa \le |\mathcal{P}(\kappa \times \kappa)| = 2^{|\kappa \times \kappa|} = 2^{\kappa \cdot \kappa} = 2^\kappa,
   $$
   where the last equality uses **Hessenberg's Theorem** ($\kappa \cdot \kappa = \kappa$). By antisymmetry of cardinal order, $\kappa^\kappa = 2^\kappa$. Setting $\kappa = \aleph_0$ yields $\aleph_0^{\aleph_0} = 2^{\aleph_0} = \mathfrak{c}$!

2. Since $\aleph_0 < \mathfrak{c}$ and $\mathfrak{c}$ is infinite, the Absorption Laws (Corollary to Hessenberg's Theorem) immediately give:
   $$
   \mathfrak{c} + \aleph_0 = \max(\mathfrak{c}, \aleph_0) = \mathfrak{c}, \qquad \mathfrak{c} \cdot \aleph_0 = \max(\mathfrak{c}, \aleph_0) = \mathfrak{c}, \qquad \mathfrak{c} \cdot \mathfrak{c} = \mathfrak{c}.
   $$
   For $\mathfrak{c}^{\aleph_0} = |(2^{\aleph_0})^{\aleph_0}|$, the currying bijection $(2^{\aleph_0})^{\aleph_0} \to 2^{\aleph_0 \times \aleph_0}$ used in the proof of König's Corollary together with Hessenberg's Theorem ($\aleph_0 \cdot \aleph_0 = \aleph_0$) gives:
   $$
   \mathfrak{c}^{\aleph_0} = |(2^{\aleph_0})^{\aleph_0}| = |2^{\aleph_0 \times \aleph_0}| = 2^{\aleph_0 \cdot \aleph_0} = 2^{\aleph_0} = \mathfrak{c}.
   $$
   Since $|\mathbb{R}| = \mathfrak{c}$ and $|\mathbb{N}| = \aleph_0$, this proves $|\mathbb{R}^\mathbb{N}| = \mathfrak{c}^{\aleph_0} = \mathfrak{c} = |\mathbb{R}|$: the set of all infinite sequences of real numbers has the exact same cardinality as the real line itself! $\blacksquare$

> [!example] Example: $\aleph_\omega$ as the Least Singular Cardinal and Ruling Out Values of $2^{\aleph_0}$
> 1. Prove rigorously that $\mathrm{cf}(\aleph_\omega) = \omega$, and show that $\aleph_\omega$ is the **least** singular cardinal.
> 2. Deduce that $2^{\aleph_0} \neq \aleph_\omega$, and prove similarly that $2^{\aleph_0} \neq \aleph_{\omega \cdot 2}$.

**Solution:**
1. Since $\aleph_\omega = \sup_{n < \omega} \aleph_n$ is a limit ordinal, the function $f: \omega \to \aleph_\omega$ defined by $f(n) := \aleph_n$ is cofinal in $\aleph_\omega$, proving $\mathrm{cf}(\aleph_\omega) \le \omega$. On the other hand, we proved in Section 7.4 that every limit ordinal satisfies $\mathrm{cf}(\alpha) \ge \omega$. Therefore $\mathrm{cf}(\aleph_\omega) = \omega < \aleph_\omega$, so $\aleph_\omega$ is singular.

   To verify that $\aleph_\omega$ is the *least* singular cardinal, take any infinite cardinal $\kappa < \aleph_\omega$. By the Exhaustion Proposition, $\kappa = \aleph_\alpha$ for a unique ordinal $\alpha$, and strict monotonicity of $\xi \mapsto \aleph_\xi$ forces $\alpha < \omega$, i.e., $\alpha \in \omega$ is a natural number. Either $\alpha = 0$ (so $\kappa = \aleph_0$, which is regular) or $\alpha = n + 1$ for some $n \in \omega$ (so $\kappa = \aleph_{n+1} = \aleph_n^+$ is a successor cardinal, hence regular by our Regularity Proposition!). Thus *every* infinite cardinal strictly smaller than $\aleph_\omega$ is regular, making $\aleph_\omega$ the smallest singular cardinal!

2. By König's Bound on Cardinal Powers, $\mathrm{cf}(2^{\aleph_0}) > \aleph_0 = \omega$. Since $\mathrm{cf}(\aleph_\omega) = \omega$, we immediately conclude $2^{\aleph_0} \neq \aleph_\omega$.

   Now consider $\aleph_{\omega \cdot 2} = \aleph_{\omega + \omega}$. Because $\omega + \omega = \sup_{n < \omega} (\omega + n)$ is a limit ordinal, we have
   $$
   \aleph_{\omega + \omega} = \sup_{\beta < \omega + \omega} \aleph_\beta = \sup_{n < \omega} \aleph_{\omega + n},
   $$
   where the second equality holds because every $\beta < \omega + \omega$ lies below $\omega + n$ for some $n < \omega$, and $\beta \mapsto \aleph_\beta$ is increasing. Thus the map $n \mapsto \aleph_{\omega + n}$ from $\omega$ to $\aleph_{\omega + \omega}$ is cofinal, giving $\omega \le \mathrm{cf}(\aleph_{\omega + \omega}) \le \omega$, i.e., $\mathrm{cf}(\aleph_{\omega \cdot 2}) = \omega$. By König's Bound once again, $2^{\aleph_0} \neq \aleph_{\omega \cdot 2}$! $\blacksquare$

> [!figure] Figure Placeholder: Figure 7.5 - The Aleph Line: Regular vs. Singular Cardinals and Constraints on $2^{\aleph_0}$
> *Transfinite diagram distinguishing regular cardinals, singular cardinals of cofinality $\omega$ ($\aleph_\omega, \aleph_{\omega \cdot 2}$ ruled out by König's Bound), and $\aleph_{\omega_1}$ ($\mathrm{cf} = \omega_1 > \aleph_0$), alongside Cantor's lower bound, $\mathsf{CH}$, and consistent $\neg\mathsf{CH}$ values of $2^{\aleph_0}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch07 - Ordinal and Cardinal Arithmetic/fig_7_5_aleph_cofinality_konig/fig_7_5_aleph_cofinality_konig.webp`

## 7.4 Exercises

### Problem 7.4.1: Cofinality of Limit Alephs and Arbitrarily Large Singular Cardinals

> [!abstract] Problem Statement
> 1. Prove that an infinite cardinal $\kappa$ is regular if and only if $\kappa$ cannot be written as the union of fewer than $\kappa$ sets each of cardinality strictly less than $\kappa$.
> 2. Prove that for every limit ordinal $\lambda$, $\mathrm{cf}(\aleph_\lambda) = \mathrm{cf}(\lambda)$.
> 3. Using part (2) and the Normal Function Fixed-Point Lemma (Problem 7.2.4), prove that there exists an infinite cardinal $\kappa$ satisfying $\kappa = \aleph_\kappa$ and $\mathrm{cf}(\kappa) = \omega$ (hence $\kappa$ is singular!).

### Problem 7.4.2: König's Strict Power Inequality $\kappa^{\mathrm{cf}(\kappa)} > \kappa$

> [!abstract] Problem Statement
> Using König's Theorem, prove that for every infinite cardinal $\kappa$,
> $$
> \kappa^{\mathrm{cf}(\kappa)} > \kappa.
> $$
> Deduce that if $\kappa$ is an infinite cardinal and $\mu$ is a cardinal satisfying $\kappa^\mu = \kappa$, then $\mu < \mathrm{cf}(\kappa)$.

### Problem 7.4.3: Laws of Cardinal Exponentiation

> [!abstract] Problem Statement
> Prove the three binary laws of cardinal exponentiation for all cardinals $\kappa, \mu, \nu$:
> 1. $\kappa^{\mu + \nu} = \kappa^\mu \cdot \kappa^\nu$;
> 2. $(\kappa^\mu)^\nu = \kappa^{\mu \cdot \nu}$;
> 3. $(\kappa \cdot \mu)^\nu = \kappa^\nu \cdot \mu^\nu$.
>
> Then generalize (1) and (3) to arbitrary set-indexed families of cardinals $\{\kappa_i\}_{i \in I}$ and $\{\mu_i\}_{i \in I}$: prove that
> $$
> \kappa^{\sum_{i \in I} \mu_i} = \prod_{i \in I} \kappa^{\mu_i} \qquad \text{and} \qquad \Bigl(\prod_{i \in I} \kappa_i\Bigr)^\nu = \prod_{i \in I} \kappa_i^\nu.
> $$

### Problem 7.4.4: Collapsing Base Powers

> [!abstract] Problem Statement
> Prove that if $\kappa$ and $\mu$ are cardinals with $\mu$ infinite and $2 \le \kappa \le 2^\mu$, then
> $$
> \kappa^\mu = 2^\mu.
> $$
> Use this result to evaluate $\aleph_1^{\aleph_0}$ assuming $\mathsf{CH}$, and to evaluate $(\aleph_\omega)^{\aleph_\omega}$ in $\mathsf{ZFC}$ without $\mathsf{CH}$.

### Problem 7.4.5: Hartogs's Equivalence Theorem (in $\mathsf{ZF}$)

> [!abstract] Problem Statement
> Working purely in $\mathsf{ZF}$ (without the Axiom of Choice), consider the **Principle of Cardinal Comparability**: for all sets $X$ and $Y$, either $X \preceq Y$ or $Y \preceq X$. Using Hartogs's Theorem from Section 7.4, prove that the Principle of Cardinal Comparability implies the Well-Ordering Theorem (and hence is equivalent to the Axiom of Choice over $\mathsf{ZF}$!).

### Problem 7.4.6: Regularity of $\omega_1$ and Countable Unions of Countable Ordinals

> [!abstract] Problem Statement
> Using the Axiom of Choice (specifically Countable Choice), prove directly—without appealing to the general Regularity Proposition of Section 7.4—that the first uncountable ordinal $\omega_1 = \aleph_1$ has no countable cofinal subset. Deduce that:
> 1. Every countable set of countable ordinals has a countable supremum strictly below $\omega_1$;
> 2. Every countable union of countable sets is countable.
>
> Identify precisely where Countable Choice enters your argument.

---

# Skeleton Index

## 7.1 Von Neumann Ordinals and the Well-Order Representation Theorem

### Definition and Characterization of Ordinals
- Define a transitive set and state the equivalent characterizations of transitivity.
- Define a von Neumann ordinal and the notation $\mathbf{Ord}$, $\alpha < \beta$, and $\alpha \le \beta$.
- Distinguish carefully between a transitive set and a transitive binary relation.
- State and prove the characterization of von Neumann ordinals under the Axiom of Foundation.
- Explain why defining ordinals without invoking Foundation avoids circularity in the subsequent development of the cumulative hierarchy.

### Fundamental Properties of Ordinals
- State and prove the lemma relating elements of an ordinal to strict initial segments, irreflexivity of membership on ordinals, and the equivalence between proper subset inclusion and membership for ordinals.
- State and prove Trichotomy, Transitivity of Order, and the Well-Ordering Principle for $\mathbf{Ord}$ (for both sets and definable classes).
- Explain what suffices to verify that a set whose elements are all ordinals is itself an ordinal.
- State and prove the proposition covering $0$, the successor ordinal $\alpha + 1 = S(\alpha)$, every $n \in \omega$, $\omega$ itself, and the supremum $\bigcup X$ of any set $X$ of ordinals.
- State and prove the Burali-Forti Paradox.

### Zero, Successor, and Limit Ordinals
- Define zero, successor ordinals, and limit ordinals.
- State and prove the intrinsic characterization of successor ordinals and limit ordinals in terms of $\bigcup \alpha$, and identify and verify the least limit ordinal.

### The Well-Order Representation Theorem
- State and prove the Well-Order Representation Theorem (both uniqueness and existence of $\mathrm{otp}(W, <)$ and the order-isomorphism).
- Explain why the Axiom Schema of Replacement is genuinely indispensable for the Well-Order Representation Theorem (contrasting $\mathsf{ZFC}$ with Zermelo set theory $\mathsf{Z}$).
- **Worked Example:** Determine which of the following sets are von Neumann ordinals, checking both transitivity and $\in$-well-ordering explicitly:
  1. $A = \{0, 1, \{1\}\} = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$,
  2. $B = \mathcal{P}(2) = \{0, 1, \{1\}, 2\}$,
  3. $C = \{1\} = \{\{\emptyset\}\}$,
  4. $D = \{0, 1, 2\} = 3$.
- **Worked Example:** Identify the unique von Neumann ordinal order-isomorphic to each of the following well-ordered sets (denoting the $n$-fold iterate of the successor operation $S$ starting at $\omega$ by $\omega + n$ for each $n \in \omega$):
  1. $(\omega, \prec_1)$, where $0$ is relocated above all positive natural numbers: $m \prec_1 n$ iff ($m, n > 0$ and $m < n$) or ($m > 0$ and $n = 0$).
  2. $(\omega \times \{0, 1\}, \prec_2)$, ordered as two consecutive copies of $\omega$: $(m, i) \prec_2 (n, j)$ iff $i < j$ or ($i = j$ and $m < n$).
  3. $(\omega \times \omega, <_{\mathrm{lex}})$, ordered lexicographically: $(m_1, n_1) <_{\mathrm{lex}} (m_2, n_2)$ iff $m_1 < m_2$ or ($m_1 = m_2$ and $n_1 < n_2$). Show that its order type is strictly greater than $\mathrm{otp}(\omega \times \{0, 1\}, \prec_2)$.
- Complete Problems 7.1.1–7.1.6 in Section 7.1 Exercises.

## 7.2 Transfinite Recursion and the Cumulative Hierarchy

### Transfinite Induction and Transfinite Recursion on $\mathbf{Ord}$
- Explain why a function with domain $\mathbf{Ord}$ must be formalized as a class function rather than a set, while its restriction to any ordinal $\alpha$ is a set.
- State and prove both the General Form and the Three-Case Form of Transfinite Induction on $\mathbf{Ord}$.
- State and prove the Transfinite Recursion Theorem on $\mathbf{Ord}$.
- State and prove the Three-Case Transfinite Recursion Corollary.

### Von Neumann's Cumulative Hierarchy $V_\alpha$
- Define von Neumann's Cumulative Hierarchy $V_\alpha$ via Three-Case Transfinite Recursion and define the class $V_{\mathrm{wf}}$ of well-founded sets.
- State and prove the basic properties of the stages $V_\alpha$ (transitivity, monotonicity in $\alpha$, and placement of ordinals relative to $V_\alpha$).
- Define the rank $\mathrm{rank}(x)$ of a well-founded set and characterize membership $x \in V_\beta$ in terms of $\mathrm{rank}(x)$ and $\beta$.

### Foundation and the Universe of All Sets
- Define the transitive closure $\mathrm{TC}(x)$ of a set $x$ and verify its basic properties.
- State and prove the equivalence between the Axiom of Foundation and $V = \bigcup_{\alpha \in \mathbf{Ord}} V_\alpha$ over $\mathsf{ZFC}^-$.
- **Worked Example:** Explicitly list all elements of $V_0, V_1, V_2$, and $V_3$, and prove by induction that for every $n \in \omega$, $V_n$ is finite with cardinality satisfying the recurrence $|V_0| = 0$ and $|V_{n+1}| = 2^{|V_n|}$. Compute $|V_4|$ and $|V_5|$.
- **Worked Example:** Prove that for every ordinal $\alpha$, $\mathrm{rank}(\alpha) = \alpha$, and deduce that $\alpha \notin V_\alpha$ and $\mathbf{Ord} \cap V_\alpha = \alpha$.
- Complete Problems 7.2.1–7.2.6 in Section 7.2 Exercises.

## 7.3 Ordinal Arithmetic and Cantor Normal Form

### Recursive Definitions and Order-Type Interpretations
- Define ordinal addition, ordinal multiplication, and ordinal exponentiation by Three-Case Transfinite Recursion on the right-hand argument.
- Explain the subtlety that arises at base zero in the limit clause of ordinal exponentiation and how to resolve it.
- State and prove the order-type interpretations of ordinal addition and ordinal multiplication.

### Algebraic Laws, Monotonicity, and Dramatic Failures
- State and prove the identity properties, strict right monotonicity, and weak left monotonicity for ordinal addition, multiplication, and exponentiation (together with left cancellation).
- State and prove the Continuity Lemma for a weakly increasing continuous ordinal operation applied to the supremum of a strictly increasing limit sequence.
- State and prove the five algebraic laws of ordinal arithmetic (associativity of addition, left distributivity, associativity of multiplication, and the two exponent laws).
- Determine whether commutativity of addition, commutativity of multiplication, right distributivity, and the power-of-a-product law hold in ordinal arithmetic, constructing and proving counterexamples where they fail.

### Left Subtraction and the Ordinal Division Algorithm
- State and prove Left Subtraction for ordinals.
- State and prove the Ordinal Division Algorithm (both existence and uniqueness).

### The Cantor Normal Form Theorem
- State and prove the fundamental order comparison between $\xi$ and $F(\xi)$ for any strictly increasing class function $F: \mathbf{Ord} \to \mathbf{Ord}$.
- State and prove the Cantor Normal Form Theorem (both existence and uniqueness).

### The Proof-Theoretic Milestone $\varepsilon_0$
- Define the ordinal $\varepsilon_0$.
- State and prove the fixed-point characterization of $\varepsilon_0$ with respect to $\xi \mapsto \omega^\xi$.
- Describe the role $\varepsilon_0$ will play in the Chapter 15 Epilogue in relation to Peano Arithmetic, Gentzen's Consistency Proof, and Goodstein's Theorem.
- **Worked Example:** Express each of the following ordinals in Cantor Normal Form, justifying every step rigorously:
  1. $(\omega^2 + \omega \cdot 3 + 5) + (\omega^2 \cdot 2 + 4)$;
  2. $(\omega + 1)^2$, contrasting your result with $\omega^2 + \omega \cdot 2 + 1$.
- **Worked Example:** Prove rigorously that the ordinal $\varepsilon_0 = \sup\{\omega, \omega^\omega, \omega^{\omega^\omega}, \dots\}$ is countable.
- Complete Problems 7.3.1–7.3.6 in Section 7.3 Exercises.

## 7.4 Cardinal Numbers, Cardinal Arithmetic, and König's Theorem

### Cardinals as Initial Ordinals and Hartogs's Theorem
- Define a cardinal (initial ordinal), determine which ordinal type (zero, successor, or limit) every infinite cardinal must belong to, and prove your answer.
- State and prove the Cardinality Assignment Theorem in $\mathsf{ZFC}$ (including compatibility with $\sim$, $\preceq$, $\prec$, and closure under suprema of sets of cardinals).
- State and prove Hartogs's Theorem purely in $\mathsf{ZF}$, and define the successor cardinal $\kappa^+$.

### The Aleph and Beth Hierarchies
- Define the Aleph hierarchy $\aleph_\alpha$ (and initial-ordinal notation $\omega_\alpha$) and the Beth hierarchy $\beth_\alpha$ via Three-Case Transfinite Recursion.
- State and prove the proposition showing that $\aleph_\alpha$ strictly enumerates all infinite cardinals in $\mathsf{ZFC}$ and compare $\aleph_\alpha$ against $\beth_\alpha$.

### Cardinal Arithmetic and Hessenberg's Theorem
- Define binary cardinal addition, binary cardinal multiplication, cardinal exponentiation, and arbitrary indexed cardinal sums and products.
- Contrast ordinal arithmetic and cardinal arithmetic on infinite ordinals/cardinals with concrete examples illustrating where identical symbols yield dramatically different outcomes.
- State and prove Hessenberg's Theorem for infinite cardinals.
- State and prove the Absorption Laws for infinite cardinal addition and multiplication, together with the Cardinal Union Bound.

### Cofinality: Regular vs. Singular Cardinals
- Define cofinal subsets, cofinal functions, the cofinality $\mathrm{cf}(\alpha)$ of a limit ordinal, regular cardinals, and singular cardinals.
- State and prove the fundamental properties of cofinality (strictly increasing cofinal realizations, order-type characterization, cardinal bounds, iterated cofinality, and the regularity or singularity of $\aleph_0$ and infinite successor cardinals in $\mathsf{ZFC}$).

### König's Theorem and the Continuum Hypothesis
- State and prove König's Theorem for arbitrary families of cardinals, and explain how Cantor's Theorem arises as a special case.
- State and prove the corollary of König's Theorem bounding the cofinality of cardinal exponentials of base $2$, and determine what concrete candidate cardinal values it rules out for the continuum $2^{\aleph_0}$.
- State the Continuum Hypothesis ($\mathsf{CH}$) and the Generalized Continuum Hypothesis ($\mathsf{GCH}$), and summarize the metamathematical independence results of Gödel and Cohen (and how they relate to Chapter 15).
- **Worked Example:**
  1. Prove that $\aleph_0^{\aleph_0} = 2^{\aleph_0} = \mathfrak{c}$, and more generally that $\kappa^\kappa = 2^\kappa$ for every infinite cardinal $\kappa$.
  2. Compute $\mathfrak{c} + \aleph_0$, $\mathfrak{c} \cdot \aleph_0$, $\mathfrak{c} \cdot \mathfrak{c}$, and $\mathfrak{c}^{\aleph_0}$ (thus determining the cardinality of the set $\mathbb{R}^\mathbb{N}$ of all infinite sequences of real numbers!).
- **Worked Example:**
  1. Prove rigorously that $\mathrm{cf}(\aleph_\omega) = \omega$, and show that $\aleph_\omega$ is the **least** singular cardinal.
  2. Deduce that $2^{\aleph_0} \neq \aleph_\omega$, and prove similarly that $2^{\aleph_0} \neq \aleph_{\omega \cdot 2}$.
- Complete Problems 7.4.1–7.4.6 in Section 7.4 Exercises.
