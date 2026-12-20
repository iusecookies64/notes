# Chapter 10: The Real Numbers

In Chapter 9, we built the rational numbers $\mathbb{Q}$ from the integers $\mathbb{Z}$ and discovered that $(\mathbb{Q}, +, \cdot, <)$ is a remarkably well-behaved algebraic structure: an Archimedean ordered field in which between any two distinct points lies another. Yet from the standpoint of geometry and analysis, $\mathbb{Q}$ is riddled with invisible punctures. The diagonal of a unit square cannot be measured by any rational number because $\{q \in \mathbb{Q} \mid q^2 < 2\}$ is bounded above yet has no least upper bound in $\mathbb{Q}$, and a rational Cauchy sequence whose squares converge to $2$ marches steadily toward a destination that simply is not there. Every limit process of calculus—derivatives, Riemann integrals, infinite series, intermediate values—collapses in a number line full of missing points.

This chapter seals every gap in $\mathbb{Q}$ and brings the continuum $\mathbb{R}$ into rigorous existence inside $\mathsf{ZFC}$. Rather than presenting just one construction, we carry out **two** celebrated, conceptually complementary constructions: Richard Dedekind's order-theoretic **Dedekind cuts** (Section 10.1) and the metric **Cauchy completion** of Cantor and Méray (Section 10.2). Once we know a complete ordered field exists, we work axiomatically from the complete ordered field axioms to unlock the deep analytic and set-theoretic architecture of the continuum—the Archimedean Property, density of rationals and irrationals, positive $n$-th roots, base-$b$ expansions, and the uncountability $|\mathbb{R}| = 2^{\aleph_0} = \mathfrak{c}$ (Section 10.3). We then establish the exact logical equivalence of five landmark formulations of completeness, exposing precisely where the Archimedean Property is indispensable via a non-Archimedean counterexample (Section 10.4). Finally, we prove **Dedekind's Categoricity Theorem** (Section 10.5): up to a *unique* order-preserving field isomorphism, there is only one complete ordered field—so $\mathbb{R}_D$ and $\mathbb{R}_C$ are merely two costumes worn by the same mathematical object.

---

# 10.1 Construction of $\mathbb{R}$ via Dedekind Cuts

How can we manufacture a point that does not yet exist in $\mathbb{Q}$—such as $\sqrt{2}$—using *only* the rational numbers we already have? Richard Dedekind's stroke of genius in 1872 was to stop looking for the missing point itself and instead capture its **shadow** in $\mathbb{Q}$. Every real number $x$ splits the rational line into two pieces: the rationals strictly to its left and the rationals at or to its right. Notice that the left piece alone determines $x$ completely—even when $x$ is missing from $\mathbb{Q}$! For $\sqrt{2}$, the set of all rationals strictly to its left is simply $\{q \in \mathbb{Q} \mid q \le 0 \lor q^2 < 2\}$, a concrete subset of $\mathbb{Q}$ defined purely in rational arithmetic. Dedekind's daring proposal was to *identify* each real number with its left ray of rationals.

## Dedekind Cuts and the Order Structure

To capture precisely which subsets of $\mathbb{Q}$ behave like strict left rays $\{r \in \mathbb{Q} \mid r < x\}$, we isolate three intrinsic properties: a strict left ray cannot be empty or all of $\mathbb{Q}$, it must contain everything to the left of any of its elements, and—because $\mathbb{Q}$ is dense and we take a *strict* inequality $r < x$—it can never possess a largest element.

> [!abstract] Definition: Dedekind Cut
> A subset $\alpha \subseteq \mathbb{Q}$ is called a **Dedekind cut** (or simply a **cut**) if it satisfies the following three conditions:
> 1. **Non-triviality:** $\alpha \neq \emptyset$ and $\alpha \neq \mathbb{Q}$.
> 2. **Downward closure:** If $p \in \alpha$ and $q \in \mathbb{Q}$ satisfies $q < p$, then $q \in \alpha$.
> 3. **No greatest element:** For every $p \in \alpha$, there exists $r \in \alpha$ such that $p < r$.
>
> We denote the collection of all Dedekind cuts by
> $$
> \mathbb{R}_D := \{\alpha \in \mathcal{P}(\mathbb{Q}) \mid \alpha \text{ is a Dedekind cut}\}.
> $$

Observe first that $\mathbb{R}_D$ is a legitimate set in $\mathsf{ZFC}$: it is carved out of the power set $\mathcal{P}(\mathbb{Q})$ by the Axiom Schema of Separation. Before we build arithmetic on $\mathbb{R}_D$, let us pause to appreciate an immediate structural consequence of downward closure: every element of a cut $\alpha$ lies strictly to the left of every rational outside $\alpha$.

> [!theorem] Lemma 10.1.1 (Separation Property of Cuts)
> Let $\alpha \in \mathbb{R}_D$.
> 1. If $p \in \alpha$ and $q \in \mathbb{Q} \setminus \alpha$, then $p < q$.
> 2. The complement $\mathbb{Q} \setminus \alpha$ is **upward closed**: if $q \in \mathbb{Q} \setminus \alpha$ and $r \in \mathbb{Q}$ with $q < r$, then $r \in \mathbb{Q} \setminus \alpha$.

**Proof:**
For (1), let $p \in \alpha$ and $q \in \mathbb{Q} \setminus \alpha$. By trichotomy on $\mathbb{Q}$, if $p < q$ failed, we would have either $q = p$ or $q < p$. If $q = p$, then $q \in \alpha$, a contradiction; if $q < p$, then downward closure of $\alpha$ forces $q \in \alpha$, again a contradiction. Hence $p < q$.

For (2), suppose $q \in \mathbb{Q} \setminus \alpha$ and $q < r$. If $r$ belonged to $\alpha$, then by (1) we would have $r < q$, contradicting $q < r$. Therefore $r \in \mathbb{Q} \setminus \alpha$. $\blacksquare$

What do actual elements of $\mathbb{R}_D$ look like? First, every rational number $q \in \mathbb{Q}$ generates a canonical cut representing itself.

> [!abstract] Definition: Rational Cut
> For each $q \in \mathbb{Q}$, define the **rational cut** associated with $q$ by
> $$
> q^* := \{r \in \mathbb{Q} \mid r < q\}.
> $$

Let us verify that $q^*$ genuinely belongs to $\mathbb{R}_D$. First, $q - 1 \in q^*$ and $q \notin q^*$, so $q^* \neq \emptyset$ and $q^* \neq \mathbb{Q}$. Second, if $p \in q^*$ and $r < p$, transitivity of $<$ in $\mathbb{Q}$ gives $r < q$, so $r \in q^*$. Third, if $p \in q^*$, then $p < q$, so the midpoint $r := \frac{p + q}{2} \in \mathbb{Q}$ satisfies $p < r < q$, meaning $r \in q^*$ and $q^*$ has no greatest element. Notice also that for a rational cut $q^*$, its complement $\mathbb{Q} \setminus q^* = \{s \in \mathbb{Q} \mid s \ge q\}$ has a *least* element, namely $q$ itself.

Crucially, however, $\mathbb{R}_D$ contains cuts whose complements have *no* least element—these are the irrational numbers! Let us check our motivating candidate for $\sqrt{2}$ right now. Define
$$
\alpha := \{q \in \mathbb{Q} \mid q \le 0 \lor q^2 < 2\}.
$$
Is $\alpha$ a Dedekind cut?
1. Since $0 \in \alpha$, we have $\alpha \neq \emptyset$; since $2 > 0$ and $2^2 = 4 \ge 2$, we have $2 \notin \alpha$, so $\alpha \neq \mathbb{Q}$.
2. Suppose $p \in \alpha$ and $q \in \mathbb{Q}$ with $q < p$. If $q \le 0$, then $q \in \alpha$ immediately. If $q > 0$, then $0 < q < p$, so $p > 0$ and hence $p^2 < 2$; multiplying $q < p$ by positive numbers yields $q^2 < pq < p^2 < 2$, so $q \in \alpha$.
3. Suppose $p \in \alpha$. If $p \le 0$, then $1 \in \alpha$ satisfies $p < 1$ because $1^2 = 1 < 2$. If $p > 0$, then $p^2 < 2$. Consider the rational number
   $$
   r := \frac{2p + 2}{p + 2} = p + \frac{2 - p^2}{p + 2}.
   $$
   Because $p > 0$ and $2 - p^2 > 0$, we immediately have $r > p > 0$. Moreover, a clean algebraic expansion gives
   $$
   2 - r^2 = 2 - \frac{4(p + 1)^2}{(p + 2)^2} = \frac{2(p^2 + 4p + 4) - 4(p^2 + 2p + 1)}{(p + 2)^2} = \frac{2(2 - p^2)}{(p + 2)^2} > 0,
   $$
   so $r^2 < 2$ and therefore $r \in \alpha$! Thus $\alpha$ has no greatest element, confirming $\alpha \in \mathbb{R}_D$. Furthermore, $\alpha$ cannot equal $q^*$ for any $q \in \mathbb{Q}$: if $\alpha = q^*$, then $q$ would be the least element of $\mathbb{Q} \setminus \alpha = \{s \in \mathbb{Q} \mid s > 0 \land s^2 \ge 2\}$; because no rational satisfies $q^2 = 2$ (Chapter 9), we would have $q^2 > 2$, and the *exact same formula* $r = \frac{2q + 2}{q + 2}$ yields $0 < r < q$ with $r^2 - 2 = \frac{2(q^2 - 2)}{(q+2)^2} > 0$, contradicting the minimality of $q$ in $\mathbb{Q} \setminus \alpha$!

> [!figure] Figure Placeholder: Figure 10.1 - The Boundary of a Dedekind Cut
> *Two rational number lines compare the cut $q^*$ with the cut $\alpha$ for $\sqrt{2}$. The complement of $q^*$ begins at $q$, while rational points on either side of the gap at $\sqrt{2}$ can move closer to it without crossing it.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch10 - The Real Numbers/fig_10_1_cut_boundaries/fig_10_1_cut_boundaries.webp`

Now look at how effortlessly order and completeness emerge on $\mathbb{R}_D$. Since a larger real number has a larger left ray of rationals, the order relation on Dedekind cuts is nothing more than set inclusion.

> [!abstract] Definition: Order on $\mathbb{R}_D$
> For $\alpha, \beta \in \mathbb{R}_D$, define
> $$
> \alpha \le \beta :\iff \alpha \subseteq \beta, \qquad \alpha < \beta :\iff \alpha \subsetneq \beta.
> $$

At first glance, defining a linear order via set inclusion might look suspicious: in an arbitrary power set $\mathcal{P}(X)$, inclusion $\subseteq$ is only a partial order, because two subsets can be incomparable. Why does incomparability vanish for Dedekind cuts? Downward closure forces any two cuts to be nested!

> [!theorem] Proposition 10.1.2 (Total Order on $\mathbb{R}_D$)
> The relation $\le$ makes $(\mathbb{R}_D, \le)$ a totally ordered set.

**Proof:**
Reflexivity ($\alpha \subseteq \alpha$), antisymmetry ($\alpha \subseteq \beta \land \beta \subseteq \alpha \implies \alpha = \beta$), and transitivity ($\alpha \subseteq \beta \land \beta \subseteq \gamma \implies \alpha \subseteq \gamma$) hold for set inclusion on any family of sets.

To prove trichotomy (totality), let $\alpha, \beta \in \mathbb{R}_D$ and suppose $\alpha \not\subseteq \beta$. Then there exists a rational $p \in \alpha$ such that $p \notin \beta$. Take any $q \in \beta$. Since $q \in \beta$ and $p \in \mathbb{Q} \setminus \beta$, Lemma 10.1.1(1) gives $q < p$. Because $p \in \alpha$ and $\alpha$ is downward closed, it follows that $q \in \alpha$. Since $q \in \beta$ was arbitrary, we have $\beta \subseteq \alpha$, and since $p \in \alpha \setminus \beta$, we have $\beta \subsetneq \alpha$, i.e., $\beta < \alpha$. Thus for any $\alpha, \beta \in \mathbb{R}_D$, either $\alpha < \beta$, $\alpha = \beta$, or $\beta < \alpha$. $\blacksquare$

Now comes the crown jewel of Dedekind's construction—the moment that makes all the setup pay off in six unforgettable lines. In $\mathbb{R}_D$, the **least upper bound** of any bounded nonempty collection of cuts is simply their **set-theoretic union**!

> [!theorem] Theorem 10.1.3 (Dedekind Completeness / Least Upper Bound Property of $\mathbb{R}_D$)
> Let $\mathcal{S} \subseteq \mathbb{R}_D$ be a nonempty set of Dedekind cuts that is bounded above in $\mathbb{R}_D$ (meaning there exists $\beta \in \mathbb{R}_D$ such that $\alpha \le \beta$ for all $\alpha \in \mathcal{S}$). Then
> $$
> \gamma := \bigcup_{\alpha \in \mathcal{S}} \alpha
> $$
> is a Dedekind cut in $\mathbb{R}_D$, and $\gamma = \sup \mathcal{S}$.

**Proof:**
First, we verify that $\gamma \in \mathbb{R}_D$:
1. **Non-triviality:** Because $\mathcal{S}$ is nonempty, pick some $\alpha_0 \in \mathcal{S}$. Since $\alpha_0 \neq \emptyset$ and $\alpha_0 \subseteq \gamma$, we have $\gamma \neq \emptyset$. On the other hand, since $\beta$ is an upper bound of $\mathcal{S}$, we have $\alpha \subseteq \beta$ for every $\alpha \in \mathcal{S}$, and therefore $\gamma = \bigcup_{\alpha \in \mathcal{S}} \alpha \subseteq \beta$. Because $\beta \neq \mathbb{Q}$, it follows that $\gamma \neq \mathbb{Q}$.
2. **Downward closure:** Suppose $p \in \gamma$ and $q \in \mathbb{Q}$ with $q < p$. By definition of the union, $p \in \alpha$ for some $\alpha \in \mathcal{S}$. Since $\alpha$ is a cut, $q \in \alpha$, and hence $q \in \gamma$.
3. **No greatest element:** Suppose $p \in \gamma$. Again $p \in \alpha$ for some $\alpha \in \mathcal{S}$. Since $\alpha$ has no greatest element, there exists $r \in \alpha$ with $p < r$, and clearly $r \in \gamma$.

Thus $\gamma \in \mathbb{R}_D$. Finally, we verify that $\gamma = \sup \mathcal{S}$. For every $\alpha \in \mathcal{S}$, we have $\alpha \subseteq \gamma$, so $\alpha \le \gamma$; hence $\gamma$ is an upper bound of $\mathcal{S}$. If $\delta \in \mathbb{R}_D$ is *any* upper bound of $\mathcal{S}$, then $\alpha \subseteq \delta$ for all $\alpha \in \mathcal{S}$, which implies $\gamma = \bigcup_{\alpha \in \mathcal{S}} \alpha \subseteq \delta$, i.e., $\gamma \le \delta$. Therefore $\gamma$ is the least upper bound of $\mathcal{S}$. $\blacksquare$

Pause and savor the sheer elegance of Theorem 10.1.3! Every single condition of being a Dedekind cut was tailor-made to pass cleanly through arbitrary bounded unions. (By contrast, as you will discover in Problem 10.1.3, the *intersection* of cuts can acquire a greatest element, so infima require slightly more care!)

## Addition and the Gap Lemma

Having verified completeness, we must equip $\mathbb{R}_D$ with addition and multiplication turning it into an ordered field. If $\alpha$ represents all rationals strictly below $x$ and $\beta$ represents all rationals strictly below $y$, then the sums $p + q$ with $p < x$ and $q < y$ ought to be precisely the rationals strictly below $x + y$.

> [!abstract] Definition: Addition on $\mathbb{R}_D$
> For $\alpha, \beta \in \mathbb{R}_D$, define their sum by
> $$
> \alpha + \beta := \{p + q \mid p \in \alpha,\; q \in \beta\}.
> $$

Before checking all the group axioms, we need an indispensable little tool about how closely rational elements inside $\alpha$ and outside $\alpha$ can approach each other. Intuitively, there cannot be a positive rational "dead zone" between $\alpha$ and $\mathbb{Q} \setminus \alpha$, because $\mathbb{Q}$ is Archimedean: marching forward in tiny rational steps from any point inside $\alpha$ must eventually cross the boundary into $\mathbb{Q} \setminus \alpha$.

> [!theorem] Lemma 10.1.4 (The Strong Gap Lemma)
> Let $\alpha \in \mathbb{R}_D$ and let $\varepsilon \in \mathbb{Q}^+$. Then there exist $p \in \alpha$ and $s, q \in \mathbb{Q} \setminus \alpha$ such that
> $$
> s < q \quad \text{and} \quad q - p < \varepsilon.
> $$

**Proof:**
Pick any $p_0 \in \alpha$ and $q_0 \in \mathbb{Q} \setminus \alpha$; by Lemma 10.1.1(1), $p_0 < q_0$. Set $\delta := \frac{\varepsilon}{3} \in \mathbb{Q}^+$, and consider the arithmetic progression $x_k := p_0 + k\delta$ for $k \in \mathbb{N}$. By the Archimedean Property of $\mathbb{Q}$ (Chapter 9), there exists $N \in \mathbb{N}$ such that $N\delta > q_0 - p_0$, meaning $x_N > q_0$. Because $q_0 \in \mathbb{Q} \setminus \alpha$, upward closure of $\mathbb{Q} \setminus \alpha$ (Lemma 10.1.1(2)) guarantees $x_N \in \mathbb{Q} \setminus \alpha$.

Thus the set $\{k \in \mathbb{N} \mid x_k \in \mathbb{Q} \setminus \alpha\}$ is nonempty. By the Well-Ordering Principle on $\mathbb{N}$, let $m \in \mathbb{N}$ be its least element. Since $x_0 = p_0 \in \alpha$, we have $m \ge 1$, so $x_{m-1} \in \alpha$ while $x_m \in \mathbb{Q} \setminus \alpha$. Define
$$
p := x_{m-1} \in \alpha, \qquad s := x_m \in \mathbb{Q} \setminus \alpha, \qquad q := x_{m+1} = s + \delta.
$$
Since $s \in \mathbb{Q} \setminus \alpha$ and $s < q$, upward closure ensures $q \in \mathbb{Q} \setminus \alpha$ as well. Finally,
$$
q - p = x_{m+1} - x_{m-1} = 2\delta = \frac{2}{3}\varepsilon < \varepsilon. \qquad \blacksquare
$$

Why did we bother producing *two* elements $s < q$ outside $\alpha$ instead of just one? The answer lies in the single most notorious trap in the theory of Dedekind cuts: constructing the **additive inverse** $-\alpha$!

If $\alpha$ consists of all rationals strictly less than $x$, then $-\alpha$ should consist of all rationals strictly less than $-x$—that is, all $r \in \mathbb{Q}$ such that $-r > x$. Now ask yourself: if you naively try to express "$-r > x$" as "$-r \in \mathbb{Q} \setminus \alpha$," what goes wrong? Suppose $\alpha = q^*$ is a rational cut, so $\mathbb{Q} \setminus q^* = \{s \in \mathbb{Q} \mid s \ge q\}$. Then the naive candidate
$$
\{r \in \mathbb{Q} \mid -r \in \mathbb{Q} \setminus q^*\} = \{r \in \mathbb{Q} \mid -r \ge q\} = \{r \in \mathbb{Q} \mid r \le -q\}
$$
**contains $-q$ as a greatest element**, violating Condition (3) of a Dedekind cut! To strip away that possible boundary point, we must require not merely that $-r \in \mathbb{Q} \setminus \alpha$, but that $-r$ lies *strictly above* some element $s \in \mathbb{Q} \setminus \alpha$.

> [!abstract] Definition: Additive Inverse of a Cut
> For $\alpha \in \mathbb{R}_D$, define
> $$
> -\alpha := \{r \in \mathbb{Q} \mid \exists s \in \mathbb{Q} \setminus \alpha \text{ such that } s < -r\}.
> $$

> [!warning] The Rational-Cut Boundary Trap
> Never define $-\alpha$ as $\{-s \mid s \in \mathbb{Q} \setminus \alpha\}$. Whenever $\alpha = q^*$ is a rational cut, $\mathbb{Q} \setminus q^*$ has a least element $q$, so $\{-s \mid s \in \mathbb{Q} \setminus q^*\}$ has a greatest element $-q$ and fails to be a Dedekind cut. Requiring a strict witness $s \in \mathbb{Q} \setminus \alpha$ with $s < -r$ discards precisely that offending endpoint when it exists, while leaving irrational cuts untouched.

Let us watch this definition in action on a rational cut before proving the full abelian group structure.

> [!example] Example: Computing the Additive Inverse of a Rational Cut
> Let $q \in \mathbb{Q}$ and let $q^* = \{p \in \mathbb{Q} \mid p < q\}$ be the corresponding rational cut. Compute $-q^*$ directly from the definition of $-\alpha$ and verify that $-q^* = (-q)^*$, while verifying that the naive set $N_q := \{-s \mid s \in \mathbb{Q} \setminus q^*\}$ is not a Dedekind cut.

**Solution:**
First, note that the complement of $q^*$ in $\mathbb{Q}$ is
$$
\mathbb{Q} \setminus q^* = \{s \in \mathbb{Q} \mid s \ge q\}.
$$
By definition, a rational $r \in \mathbb{Q}$ belongs to $-q^*$ if and only if there exists $s \in \mathbb{Q}$ with $s \ge q$ and $s < -r$. Let us evaluate this existential condition in both directions:
- If such an $s$ exists, then $q \le s < -r$, so $q < -r$, which is equivalent to $r < -q$, i.e., $r \in (-q)^*$.
- Conversely, if $r \in (-q)^*$, then $r < -q$, so $q < -r$. Setting $s := q$, we have $s \in \mathbb{Q} \setminus q^*$ and $s < -r$, which witnesses $r \in -q^*$.

Hence $-q^* = (-q)^*$, confirming that the additive inverse of a rational cut is the rational cut of its negative!

By contrast, look at the naive set
$$
N_q = \{-s \mid s \in \mathbb{Q} \setminus q^*\} = \{-s \mid s \ge q\} = \{r \in \mathbb{Q} \mid r \le -q\}.
$$
Here $-q \in N_q$, and every $r \in N_q$ satisfies $r \le -q$; thus $-q$ is the greatest element of $N_q$, violating Condition (3) in the definition of a Dedekind cut. (Notice how this contrasts with an irrational cut such as $\alpha = \{p \in \mathbb{Q} \mid p \le 0 \lor p^2 < 2\}$, where $\mathbb{Q} \setminus \alpha$ has no least element: for any $-r \in \mathbb{Q} \setminus \alpha$, there automatically exists $s \in \mathbb{Q} \setminus \alpha$ with $s < -r$, so the naive set happens to agree with $-\alpha$ only on irrational cuts!) $\blacksquare$

Now let us prove rigorously that $(\mathbb{R}_D, +, 0^*, \le)$ is an ordered abelian group.

> [!theorem] Theorem 10.1.5 (Additive Group Structure of $\mathbb{R}_D$)
> Under cut addition, $(\mathbb{R}_D, +, 0^*)$ is an abelian group compatible with the order $\le$:
> 1. For all $\alpha, \beta \in \mathbb{R}_D$, $\alpha + \beta \in \mathbb{R}_D$.
> 2. Addition is commutative and associative, with additive identity $0^* = \{r \in \mathbb{Q} \mid r < 0\}$.
> 3. For every $\alpha \in \mathbb{R}_D$, $-\alpha \in \mathbb{R}_D$ and $\alpha + (-\alpha) = 0^*$.
> 4. For all $\alpha, \beta, \gamma \in \mathbb{R}_D$, if $\alpha < \beta$, then $\alpha + \gamma < \beta + \gamma$.

**Proof:**
**(1) Closure:** Let $\alpha, \beta \in \mathbb{R}_D$.
- *Non-triviality:* Pick $p \in \alpha$ and $q \in \beta$; then $p + q \in \alpha + \beta$, so $\alpha + \beta \neq \emptyset$. Pick $u \in \mathbb{Q} \setminus \alpha$ and $v \in \mathbb{Q} \setminus \beta$. By Lemma 10.1.1(1), every $p \in \alpha$ and $q \in \beta$ satisfy $p < u$ and $q < v$, whence $p + q < u + v$; thus $u + v \notin \alpha + \beta$, so $\alpha + \beta \neq \mathbb{Q}$.
- *Downward closure:* Suppose $x < p + q$ with $p \in \alpha$ and $q \in \beta$. Set $p' := x - q$. Then $p' < p$, so $p' \in \alpha$ by downward closure of $\alpha$, and hence $x = p' + q \in \alpha + \beta$.
- *No greatest element:* Given $p + q \in \alpha + \beta$ ($p \in \alpha, q \in \beta$), choose $p' \in \alpha$ with $p < p'$. Then $p' + q \in \alpha + \beta$ and $p + q < p' + q$.

Thus $\alpha + \beta \in \mathbb{R}_D$.

**(2) Commutativity, Associativity, and Identity:** Because addition in $\mathbb{Q}$ is commutative and associative, we immediately have
$$
\alpha + \beta = \{p + q \mid p \in \alpha, q \in \beta\} = \{q + p \mid q \in \beta, p \in \alpha\} = \beta + \alpha,
$$
and similarly $(\alpha + \beta) + \gamma = \{p + q + r \mid p \in \alpha, q \in \beta, r \in \gamma\} = \alpha + (\beta + \gamma)$.

For the additive identity $0^*$: if $p \in \alpha$ and $r \in 0^*$, then $r < 0$, so $p + r < p$ and hence $p + r \in \alpha$ by downward closure; thus $\alpha + 0^* \subseteq \alpha$. Conversely, if $p \in \alpha$, pick $p' \in \alpha$ with $p < p'$ (since $\alpha$ has no greatest element). Then $r := p - p' < 0$, so $r \in 0^*$ and $p = p' + r \in \alpha + 0^*$. Thus $\alpha + 0^* = \alpha$.

**(3) Additive Inverses:** Let $\alpha \in \mathbb{R}_D$. First, we check $-\alpha \in \mathbb{R}_D$:
- *Non-triviality:* Pick $s \in \mathbb{Q} \setminus \alpha$. Then $s < s + 1 = -(-s - 1)$, so $-s - 1 \in -\alpha$, giving $-\alpha \neq \emptyset$. Next pick $p \in \alpha$. We claim $-p \notin -\alpha$: if $-p \in -\alpha$, there would exist $s \in \mathbb{Q} \setminus \alpha$ with $s < -(-p) = p$, contradicting Lemma 10.1.1(1). Thus $-\alpha \neq \mathbb{Q}$.
- *Downward closure:* If $r \in -\alpha$ and $r' < r$, then there exists $s \in \mathbb{Q} \setminus \alpha$ with $s < -r < -r'$, so $r' \in -\alpha$.
- *No greatest element:* If $r \in -\alpha$, pick $s \in \mathbb{Q} \setminus \alpha$ with $s < -r$. Set $m := \frac{s + (-r)}{2}$, so $s < m < -r$, and let $r' := -m$. Then $s < -r'$, witnessing $r' \in -\alpha$, while $-r' < -r$ yields $r < r'$.

Next, we prove $\alpha + (-\alpha) = 0^*$. For the inclusion $\alpha + (-\alpha) \subseteq 0^*$, take any $p \in \alpha$ and $r \in -\alpha$. By definition of $-\alpha$, there exists $s \in \mathbb{Q} \setminus \alpha$ with $s < -r$. By Lemma 10.1.1(1), $p < s < -r$, so $p + r < 0$, meaning $p + r \in 0^*$.

For the reverse inclusion $0^* \subseteq \alpha + (-\alpha)$, let $t \in 0^*$, so $t < 0$ and $\varepsilon := -t \in \mathbb{Q}^+$. By the Strong Gap Lemma (Lemma 10.1.4), there exist $p \in \alpha$ and $s, q \in \mathbb{Q} \setminus \alpha$ such that $s < q$ and $q - p < \varepsilon = -t$. Setting $r := -q$, we have $s \in \mathbb{Q} \setminus \alpha$ and $s < q = -r$, so $r \in -\alpha$. Moreover,
$$
p + r = p - q = -(q - p) > t.
$$
Since $p + r \in \alpha + (-\alpha)$ and $\alpha + (-\alpha)$ is a Dedekind cut (hence downward closed), it follows that $t \in \alpha + (-\alpha)$. Thus $\alpha + (-\alpha) = 0^*$.

**(4) Order Compatibility:** Suppose $\alpha < \beta$, so $\alpha \subsetneq \beta$. Immediately $\alpha + \gamma \subseteq \beta + \gamma$. If equality $\alpha + \gamma = \beta + \gamma$ held, adding $-\gamma$ to both sides would yield $\alpha = \beta$ by the group axioms, contradicting $\alpha < \beta$. Therefore $\alpha + \gamma \subsetneq \beta + \gamma$, i.e., $\alpha + \gamma < \beta + \gamma$. $\blacksquare$

Notice an immediate consequence of Theorem 10.1.5: for any $\alpha \in \mathbb{R}_D$, we have $\alpha < 0^* \iff -\alpha > 0^*$ (add $-\alpha$ to both sides!), and $-(-\alpha) = \alpha$ (by uniqueness of inverses in any group).

## Multiplication and the Complete Ordered Field $\mathbb{R}_D$

Why can we not define multiplication of two cuts $\alpha$ and $\beta$ simply as $\{pq \mid p \in \alpha, q \in \beta\}$? Try it! Every Dedekind cut contains arbitrarily large *negative* rationals (like $-10^{100}$). If you multiply two negative rationals from $\alpha$ and $\beta$, their product is arbitrarily large and *positive*, so $\{pq \mid p \in \alpha, q \in \beta\}$ would collapse to all of $\mathbb{Q}$!

The clean remedy is to define multiplication first for **positive** cuts (using only their positive rational elements, plus all nonpositive rationals to preserve downward closure), set products with $0^*$ equal to $0^*$, and then extend to negative cuts using the rule of signs.

> [!abstract] Definition: Multiplication on $\mathbb{R}_D$
> For any cut $\alpha > 0^*$, denote its positive part by $\alpha^+ := \{p \in \alpha \mid p > 0\}$ (note $\alpha^+ \neq \emptyset$ because $0^* \subsetneq \alpha$ implies some $p \in \alpha$ satisfies $p \ge 0$, and since $\alpha$ has no greatest element, there is $p' \in \alpha$ with $p' > p \ge 0$). Define multiplication $\alpha \cdot \beta$ on $\mathbb{R}_D$ as follows:
> 1. If $\alpha > 0^*$ and $\beta > 0^*$, set
>    $$
>    \alpha \cdot \beta := \{r \in \mathbb{Q} \mid r \le 0\} \cup \{pq \mid p \in \alpha^+,\; q \in \beta^+\}.
>    $$
> 2. If $\alpha = 0^*$ or $\beta = 0^*$, set $\alpha \cdot \beta := 0^*$.
> 3. For negative cuts, extend by signs:
>    $$
>    \alpha \cdot \beta :=
>    \begin{cases}
>    -((-\alpha) \cdot \beta) & \text{if } \alpha < 0^* < \beta, \\
>    -(\alpha \cdot (-\beta)) & \text{if } \beta < 0^* < \alpha, \\
>    (-\alpha) \cdot (-\beta) & \text{if } \alpha < 0^* \text{ and } \beta < 0^*.
>    \end{cases}
>    $$

Pay close attention to Case (1) versus Case (2): when $\alpha, \beta > 0^*$, we *must* include $0$ in $\alpha \cdot \beta$ (because $\alpha \cdot \beta$ contains positive products $pq$ and must be downward closed), and $0$ is not a greatest element because $pq > 0$. When $\alpha = 0^*$ or $\beta = 0^*$, however, including $0$ would make $0$ a greatest element—which is why Case (2) explicitly defines the product to be $0^* = \{r \in \mathbb{Q} \mid r < 0\}$.

Before proving all the field axioms, let us test our multiplication directly on the irrational cut for $\sqrt{2}$!

> [!example] Example: Verifying $\alpha \cdot \alpha = 2^*$ Directly in $\mathbb{R}_D$
> Let $\alpha := \{q \in \mathbb{Q} \mid q \le 0 \lor q^2 < 2\} \in \mathbb{R}_D$. Prove directly from the definition of cut multiplication that $\alpha \cdot \alpha = 2^*$.

**Solution:**
Since $1 \in \alpha$, we have $\alpha > 0^*$, with $\alpha^+ = \{p \in \mathbb{Q} \mid p > 0 \land p^2 < 2\}$. Thus
$$
\alpha \cdot \alpha = \{r \in \mathbb{Q} \mid r \le 0\} \cup \{pq \mid p, q \in \alpha^+\}.
$$
We verify the two set inclusions separately.

**($\alpha \cdot \alpha \subseteq 2^*$):** Let $x \in \alpha \cdot \alpha$. If $x \le 0$, then $x < 2$, so $x \in 2^*$. Otherwise $x = pq$ for some $p, q \in \alpha^+$. Then $p > 0$, $q > 0$, $p^2 < 2$, and $q^2 < 2$. Multiplying these positive inequalities gives $x^2 = p^2 q^2 < 4$. Since $x > 0$, we cannot have $x \ge 2$ (which would imply $x^2 \ge 4$), so $x < 2$, i.e., $x \in 2^*$.

**($2^* \subseteq \alpha \cdot \alpha$):** Let $r \in 2^*$, so $r < 2$. If $r \le 0$, then $r \in \alpha \cdot \alpha$ immediately. Assume now that $0 < r < 2$, and set $\varepsilon := \frac{2 - r}{4} \in \mathbb{Q}^+$. By the Strong Gap Lemma (Lemma 10.1.4), there exist $p_1 \in \alpha$ and $q_1 \in \mathbb{Q} \setminus \alpha$ with $q_1 - p_1 < \varepsilon$. Define
$$
p := \max(p_1, 1) \quad \text{and} \quad q := \min(q_1, 2).
$$
Because $1 \in \alpha$ and $2 \in \mathbb{Q} \setminus \alpha$, downward closure of $\alpha$ and upward closure of $\mathbb{Q} \setminus \alpha$ ensure $p \in \alpha$ and $q \in \mathbb{Q} \setminus \alpha$. Moreover, $1 \le p < q \le 2$ and $q - p \le q_1 - p_1 < \varepsilon$. Since $q \notin \alpha$ and $q > 0$, we have $q^2 \ge 2$, and therefore
$$
2 - p^2 \le q^2 - p^2 = (q + p)(q - p) < (2 + 2) \cdot \frac{2 - r}{4} = 2 - r.
$$
Rearranging gives $r < p^2$. Now notice $p \in \alpha^+$; set $p' := \frac{r}{p}$. Since $r > 0$ and $p > 0$, we have $p' > 0$, and $p' = \frac{r}{p} < \frac{p^2}{p} = p$, so $p' \in \alpha^+$ by downward closure of $\alpha$! Thus $r = p \cdot p' \in \alpha \cdot \alpha$.

Combining both inclusions proves $\alpha \cdot \alpha = 2^*$. $\blacksquare$

What about **multiplicative inverses** for $\alpha > 0^*$? Just as with additive inverses, we must be careful at the upper boundary of $\alpha$ so that rational cuts do not acquire a greatest element in their reciprocal!

> [!abstract] Definition: Multiplicative Inverse of a Positive Cut
> For $\alpha \in \mathbb{R}_D$ with $\alpha > 0^*$, define
> $$
> \alpha^{-1} := \{r \in \mathbb{Q} \mid r \le 0\} \cup \{r \in \mathbb{Q}^+ \mid \exists s \in \mathbb{Q} \setminus \alpha \text{ such that } s < r^{-1}\}.
> $$
> For $\alpha < 0^*$, define $\alpha^{-1} := -((-\alpha)^{-1})$.

Let us now assemble all the algebraic and order properties of $\mathbb{R}_D$ into one grand theorem.

> [!theorem] Theorem 10.1.6 ($\mathbb{R}_D$ is a Complete Ordered Field)
> Together with $+$, $\cdot$, $0^*$, $1^*$, and $\le$, the set $\mathbb{R}_D$ of Dedekind cuts is a complete ordered field. Furthermore, the map $\iota: \mathbb{Q} \to \mathbb{R}_D$ defined by $\iota(q) := q^*$ is an injective, order-preserving field homomorphism.

**Proof:**
We already proved that $(\mathbb{R}_D, \le)$ is a totally ordered set satisfying the Least Upper Bound Property (Proposition 10.1.2 and Theorem 10.1.3) and that $(\mathbb{R}_D, +, 0^*, \le)$ is an ordered abelian group (Theorem 10.1.5). It remains to verify the multiplicative field axioms, distributivity, order compatibility of multiplication, and the properties of $\iota$.

**Step 1 (Closure of Multiplication and Positive-Cut Laws):** Suppose first that $\alpha, \beta > 0^*$. We check $\alpha \cdot \beta \in \mathbb{R}_D$:
- *Non-triviality:* Clearly $0 \in \alpha \cdot \beta$, so $\alpha \cdot \beta \neq \emptyset$. Pick $u \in \mathbb{Q} \setminus \alpha$ and $v \in \mathbb{Q} \setminus \beta$; since $\alpha, \beta > 0^*$, Lemma 10.1.1(1) gives $u, v > 0$. For all $p \in \alpha^+$ and $q \in \beta^+$, we have $0 < p < u$ and $0 < q < v$, so $pq < uv$. Hence $uv \notin \alpha \cdot \beta$, showing $\alpha \cdot \beta \neq \mathbb{Q}$.
- *Downward closure:* Let $x \in \alpha \cdot \beta$ and $y < x$. If $y \le 0$, then $y \in \alpha \cdot \beta$. If $y > 0$, then $x > 0$, so $x = pq$ with $p \in \alpha^+, q \in \beta^+$. Setting $p' := y / q$, we have $0 < p' < x / q = p$, so $p' \in \alpha^+$ and $y = p'q \in \alpha \cdot \beta$.
- *No greatest element:* Pick $p_0 \in \alpha^+$ and $q_0 \in \beta^+$, so $p_0 q_0 > 0$ lies in $\alpha \cdot \beta$. If $x \in \alpha \cdot \beta$ has $x \le 0$, then $x < p_0 q_0 \in \alpha \cdot \beta$. If $x = pq$ with $p \in \alpha^+, q \in \beta^+$, pick $p' \in \alpha$ with $p' > p$; then $p' \in \alpha^+$ and $x = pq < p'q \in \alpha \cdot \beta$.

Thus $\alpha \cdot \beta \in \mathbb{R}_D$, and because $0 \in \alpha \cdot \beta$ while $0 \notin 0^*$, we have $\alpha \cdot \beta > 0^*$! This immediately confirms both closure of multiplication across all sign cases (since $-\gamma \in \mathbb{R}_D$ for every $\gamma \in \mathbb{R}_D$) AND **order compatibility of multiplication** ($\alpha > 0^* \land \beta > 0^* \implies \alpha \cdot \beta > 0^*$, which by Theorem 10.1.5(4) implies $\alpha < \beta \land \gamma > 0^* \implies \alpha \cdot \gamma < \beta \cdot \gamma$).

For $\alpha, \beta, \gamma > 0^*$, commutativity $\alpha \cdot \beta = \beta \cdot \alpha$ and associativity $(\alpha \cdot \beta) \cdot \gamma = \alpha \cdot (\beta \cdot \gamma)$ follow directly from commutativity and associativity in $\mathbb{Q}$ (noting that in both $(\alpha \cdot \beta) \cdot \gamma$ and $\alpha \cdot (\beta \cdot \gamma)$, the positive elements are precisely $\{pqr \mid p \in \alpha^+, q \in \beta^+, r \in \gamma^+\}$). From the sign-extension definition and $-(-\alpha) = \alpha$, a quick case check shows that
$$
(-\alpha) \cdot \beta = -(\alpha \cdot \beta) = \alpha \cdot (-\beta)
$$
holds for *all* $\alpha, \beta \in \mathbb{R}_D$, from which commutativity and associativity extend immediately to arbitrary signs (the full case check for associativity is requested in Problem 10.1.2).

**Step 2 (Multiplicative Identity $1^*$):** Obviously $1^* \neq 0^*$ (since $0 \in 1^* \setminus 0^*$). For $\alpha > 0^*$, let us verify $\alpha \cdot 1^* = \alpha$. If $x \in \alpha \cdot 1^*$ has $x \le 0$, then $x \in \alpha$ (since $0^* \subsetneq \alpha$). If $x = pq$ with $p \in \alpha^+$ and $q \in (1^*)^+ = (0, 1) \cap \mathbb{Q}$, then $0 < pq < p \in \alpha$, so $x \in \alpha$ by downward closure. Conversely, let $p \in \alpha$. If $p \le 0$, then $p \in \alpha \cdot 1^*$. If $p > 0$, since $\alpha$ has no greatest element, pick $p' \in \alpha$ with $p < p'$; setting $q := p / p'$, we have $0 < q < 1$ (so $q \in (1^*)^+$) and $p = p' q \in \alpha \cdot 1^*$. Thus $\alpha \cdot 1^* = \alpha$ for $\alpha > 0^*$. The cases $\alpha = 0^*$ and $\alpha < 0^*$ follow immediately from the sign rules.

**Step 3 (Multiplicative Inverses):** Let $\alpha > 0^*$. First check $\alpha^{-1} \in \mathbb{R}_D$ and $\alpha^{-1} > 0^*$:
- *Non-triviality:* Clearly $0 \in \alpha^{-1}$. Pick $p_0 \in \alpha^+$. We claim $p_0^{-1} \notin \alpha^{-1}$: if there existed $s \in \mathbb{Q} \setminus \alpha$ with $s < (p_0^{-1})^{-1} = p_0$, that would contradict Lemma 10.1.1(1). Thus $\alpha^{-1} \neq \mathbb{Q}$. Moreover, picking any $s_0 \in \mathbb{Q} \setminus \alpha$ (necessarily $s_0 > 0$), $r_0 := (s_0 + 1)^{-1} > 0$ satisfies $s_0 < s_0 + 1 = r_0^{-1}$, so $r_0 \in \alpha^{-1}$ with $r_0 > 0$, giving $\alpha^{-1} > 0^*$.
- *Downward closure:* If $r \in \alpha^{-1}$ and $r' < r$: if $r' \le 0$, then $r' \in \alpha^{-1}$; if $r' > 0$, then $0 < r' < r$, so $r^{-1} < (r')^{-1}$, and any witness $s \in \mathbb{Q} \setminus \alpha$ with $s < r^{-1}$ also satisfies $s < (r')^{-1}$, hence $r' \in \alpha^{-1}$.
- *No greatest element:* If $r \in \alpha^{-1}$ has $r \le 0$, then $r < r_0 \in \alpha^{-1}$. If $r > 0$, pick $s \in \mathbb{Q} \setminus \alpha$ with $s < r^{-1}$. Letting $m := \frac{s + r^{-1}}{2}$, we have $0 < s < m < r^{-1}$; setting $r' := m^{-1} > 0$, we obtain $r' > r$ and $s < m = (r')^{-1}$, so $r' \in \alpha^{-1}$.

Now we prove $\alpha \cdot \alpha^{-1} = 1^*$.
- *($\alpha \cdot \alpha^{-1} \subseteq 1^*$):* Take $x \in \alpha \cdot \alpha^{-1}$. If $x \le 0$, then $x < 1$, so $x \in 1^*$. Otherwise $x = pr$ with $p \in \alpha^+$ and $r \in (\alpha^{-1})^+$. By definition of $\alpha^{-1}$, there exists $s \in \mathbb{Q} \setminus \alpha$ with $s < r^{-1}$. By Lemma 10.1.1(1), $p < s < r^{-1}$; multiplying by $r > 0$ gives $pr < 1$, so $x \in 1^*$.
- *($1^* \subseteq \alpha \cdot \alpha^{-1}$):* Take $t \in 1^*$, so $t < 1$. If $t \le 0$, then $t \in \alpha \cdot \alpha^{-1}$ immediately. Assume $0 < t < 1$. Pick a fixed $p_0 \in \alpha^+$, and set $\varepsilon := p_0(1 - t) \in \mathbb{Q}^+$. By the Strong Gap Lemma (Lemma 10.1.4), there exist $p_1 \in \alpha$ and $s, q \in \mathbb{Q} \setminus \alpha$ such that $s < q$ and $q - p_1 < \varepsilon$. Let $p := \max(p_1, p_0) \in \alpha^+$. Since $p_0 < q$, we have
  $$
  q - p \le q - p_1 < \varepsilon = p_0(1 - t) < q(1 - t) = q - qt,
  $$
  which rearranges to $qt < p$, i.e., $t < p \cdot q^{-1}$. Because $s \in \mathbb{Q} \setminus \alpha$ and $s < q = (q^{-1})^{-1}$, we have $r := q^{-1} \in (\alpha^{-1})^+$. Thus $pr \in \alpha \cdot \alpha^{-1}$, and since $t < pr$ and $\alpha \cdot \alpha^{-1}$ is downward closed, $t \in \alpha \cdot \alpha^{-1}$.

Hence $\alpha \cdot \alpha^{-1} = 1^*$ for $\alpha > 0^*$. For $\alpha < 0^*$, we have $\alpha \cdot \alpha^{-1} = \alpha \cdot (-((-\alpha)^{-1})) = (-\alpha) \cdot (-\alpha)^{-1} = 1^*$.

**Step 4 (Distributivity $\alpha \cdot (\beta + \gamma) = \alpha \cdot \beta + \alpha \cdot \gamma$):**
First assume $\alpha, \beta, \gamma > 0^*$ (so $\beta + \gamma > 0^*$, $\alpha \cdot \beta > 0^*$, and $\alpha \cdot \gamma > 0^*$).
- *($\subseteq$):* Let $x \in \alpha \cdot (\beta + \gamma)$. If $x \le 0$, then since $\alpha \cdot \beta + \alpha \cdot \gamma > 0^*$, we have $x \in \alpha \cdot \beta + \alpha \cdot \gamma$. Suppose $x > 0$, so $x = p(q + r)$ for some $p \in \alpha^+$ and $q \in \beta, r \in \gamma$ with $q + r > 0$. Notice that at least one of $q, r$ is positive, though the other might be $\le 0$. Pick $q' \in \beta^+$ with $q' \ge q$ (namely $q' = q$ if $q > 0$, or any element of $\beta^+$ if $q \le 0$) and similarly pick $r' \in \gamma^+$ with $r' \ge r$. Then $x = p(q + r) \le pq' + pr'$. Because $pq' \in \alpha \cdot \beta$ and $pr' \in \alpha \cdot \gamma$, we have $pq' + pr' \in \alpha \cdot \beta + \alpha \cdot \gamma$, so downward closure gives $x \in \alpha \cdot \beta + \alpha \cdot \gamma$.
- *($\supseteq$):* Let $x = u + v \in \alpha \cdot \beta + \alpha \cdot \gamma$ with $u \in \alpha \cdot \beta$ and $v \in \alpha \cdot \gamma$. If $x \le 0$, then $x \in \alpha \cdot (\beta + \gamma)$. If $x > 0$, pick $u' \in (\alpha \cdot \beta)^+$ with $u' \ge u$ and $v' \in (\alpha \cdot \gamma)^+$ with $v' \ge v$. Write $u' = p_1 q$ and $v' = p_2 r$ with $p_1, p_2 \in \alpha^+$, $q \in \beta^+$, and $r \in \gamma^+$. Letting $p := \max(p_1, p_2) \in \alpha^+$, we obtain
  $$
  x = u + v \le u' + v' = p_1 q + p_2 r \le p(q + r) \in \alpha \cdot (\beta + \gamma),
  $$
  since $q + r \in (\beta + \gamma)^+$. Downward closure yields $x \in \alpha \cdot (\beta + \gamma)$.

Now extend distributivity to all signs using $(-\mu)\cdot \nu = -(\mu \cdot \nu) = \mu \cdot (-\nu)$. If any of $\alpha, \beta, \gamma$ equals $0^*$, both sides trivially match. If $\alpha < 0^*$, negating both sides reduces to $-\alpha > 0^*$. Thus assume $\alpha > 0^*$. If $\beta, \gamma < 0^*$, then $-\beta, -\gamma > 0^*$, so $-\alpha(\beta + \gamma) = \alpha((-\beta) + (-\gamma)) = \alpha(-\beta) + \alpha(-\gamma) = -(\alpha\beta + \alpha\gamma)$. Finally, suppose $\beta$ and $\gamma$ have opposite signs; by commutativity of addition, assume $\beta > 0^* > \gamma$, and let $\delta := \beta + \gamma$.
- If $\delta = 0^*$, then $\gamma = -\beta$, so $\alpha \cdot \delta = 0^* = \alpha \cdot \beta - \alpha \cdot \beta = \alpha \cdot \beta + \alpha \cdot \gamma$.
- If $\delta > 0^*$, then $\beta = \delta + (-\gamma)$ with $\delta, -\gamma > 0^*$. By the positive case, $\alpha \cdot \beta = \alpha \cdot \delta + \alpha \cdot (-\gamma) = \alpha \cdot \delta - \alpha \cdot \gamma$, so $\alpha \cdot \delta = \alpha \cdot \beta + \alpha \cdot \gamma$.
- If $\delta < 0^*$, then $-\gamma = \beta + (-\delta)$ with $\beta, -\delta > 0^*$. By the positive case, $-\alpha \cdot \gamma = \alpha \cdot (-\gamma) = \alpha \cdot \beta + \alpha \cdot (-\delta) = \alpha \cdot \beta - \alpha \cdot \delta$, again yielding $\alpha \cdot \delta = \alpha \cdot \beta + \alpha \cdot \gamma$.

**Step 5 (Canonical Embedding $\iota(q) = q^*$):**
- *Strict order preservation (hence injectivity):* If $p < q$ in $\mathbb{Q}$, then every $r < p$ satisfies $r < q$ (so $p^* \subseteq q^*$), and $p \in q^* \setminus p^*$ (so $p^* < q^*$).
- *Addition:* For any $p, q \in \mathbb{Q}$, if $u \in p^*$ and $v \in q^*$, then $u + v < p + q$, giving $p^* + q^* \subseteq (p + q)^*$. Conversely, if $x < p + q$, set $\delta := \frac{p + q - x}{2} > 0$; then $p - \delta \in p^*$, $q - \delta \in q^*$, and $(p - \delta) + (q - \delta) = x$, so $(p + q)^* \subseteq p^* + q^*$.
- *Multiplication:* First assume $p, q > 0$. Clearly $p^* \cdot q^* \subseteq (pq)^*$ (since $0 < u < p$ and $0 < v < q$ imply $uv < pq$). Conversely, if $x \in (pq)^*$ has $x \le 0$, then $x \in p^* \cdot q^*$. If $0 < x < pq$, set $t := \frac{x}{pq} \in (0, 1)$ and $s := \frac{1 + t}{2} \in (t, 1)$. Then $u := sp \in (p^*)^+$ and $v := \frac{t}{s} q \in (q^*)^+$ (since $0 < \frac{t}{s} < 1$), and $uv = t pq = x \in p^* \cdot q^*$. Thus $p^* \cdot q^* = (pq)^*$ for $p, q > 0$. Since $0^* \cdot q^* = 0^*$ and $(-q)^* = -q^*$ (verified in our worked example above!), the sign rules extend $p^* \cdot q^* = (pq)^*$ to all $p, q \in \mathbb{Q}$.

This completes the proof that $\mathbb{R}_D$ is a complete ordered field containing an order-isomorphic copy of $\mathbb{Q}$. $\blacksquare$

## 10.1 Exercises

### Problem 10.1.1: The Multiplicative Gap Lemma and the Role of Archimedeanness

> [!abstract] Problem Statement
> 1. Let $\alpha \in \mathbb{R}_D$ satisfy $\alpha > 0^*$, and let $\lambda \in \mathbb{Q}$ satisfy $\lambda > 1$. Using only the Archimedean Property of $\mathbb{Q}$, prove that there exist $p \in \alpha^+$ and $s, q \in \mathbb{Q} \setminus \alpha$ such that $s < q$ and $\frac{q}{p} < \lambda$.
> 2. Now suppose $F$ is a **non-Archimedean** ordered field (meaning $\mathbb{N}$ is bounded above in $F$), and define a "Dedekind cut of $F$" by the same three axioms with $\mathbb{Q}$ replaced by $F$. Consider the subset $\alpha := \{x \in F \mid \exists n \in \mathbb{N},\; x < n\} \subseteq F$. Prove that $\alpha$ satisfies all three Dedekind cut axioms in $F$, yet the Gap Lemma fails for $\alpha$ (specifically, for $\varepsilon = 1$, there exist no $p \in \alpha$ and $q \in F \setminus \alpha$ with $q - p < 1$), and deduce that $\alpha + (-\alpha) \neq 0^*$ in the naive cut system over $F$.

### Problem 10.1.2: Mixed-Sign Associativity and Direct Cut Distributivity

> [!abstract] Problem Statement
> 1. Verify directly from the definition of cut multiplication and the identity $-(-\alpha) = \alpha$ that $(-\alpha) \cdot \beta = -(\alpha \cdot \beta) = \alpha \cdot (-\beta)$ for all $\alpha, \beta \in \mathbb{R}_D$.
> 2. Using (1) and the positive-cut associative law, give a complete case-by-case proof that $(\alpha \cdot \beta) \cdot \gamma = \alpha \cdot (\beta \cdot \gamma)$ holds for all $\alpha, \beta, \gamma \in \mathbb{R}_D$.
> 3. Give a direct set-theoretic verification (working directly with rational elements of the cuts, without reducing via additive cancellation to the positive case) of the inclusion $\alpha \cdot (\beta + \gamma) \subseteq \alpha \cdot \beta + \alpha \cdot \gamma$ when $\alpha > 0^*$, $\beta > 0^*$, $\gamma < 0^*$, and $\beta + \gamma > 0^*$.

### Problem 10.1.3: Greatest Lower Bounds and the Intersection Trap

> [!abstract] Problem Statement
> Let $\mathcal{S} \subseteq \mathbb{R}_D$ be a nonempty set of Dedekind cuts that is bounded below by some $\beta \in \mathbb{R}_D$, and set $I := \bigcap_{\alpha \in \mathcal{S}} \alpha$.
> 1. Construct an explicit nonempty bounded-below family $\mathcal{S} \subseteq \mathbb{R}_D$ for which $I$ is **not** a Dedekind cut.
> 2. Prove that $I$ always satisfies Conditions (1) and (2) of a Dedekind cut (non-triviality and downward closure), and fails Condition (3) if and only if $I$ possesses a greatest element $m \in I$.
> 3. Define $\delta := I$ if $I$ has no greatest element, and $\delta := I \setminus \{m\}$ if $I$ has greatest element $m$. Prove rigorously that $\delta \in \mathbb{R}_D$ and that $\delta = \inf \mathcal{S}$.

### Problem 10.1.4: Dedekind's Two-Sided Partition Formulation

> [!abstract] Problem Statement
> In Dedekind's original 1872 monograph, a **cut** (*Schnitt*) was defined as an ordered pair $(A, B)$ of nonempty subsets of $\mathbb{Q}$ such that $A \cup B = \mathbb{Q}$, $A \cap B = \emptyset$, and every $a \in A$ and $b \in B$ satisfy $a < b$.
> 1. Prove that for every such pair $(A, B)$, either $A$ has a greatest element and $B$ has no least element, or $A$ has no greatest element and $B$ has a least element, or neither $A$ has a greatest element nor $B$ has a least element. Explain why the fourth combination is impossible.
> 2. Notice that each rational $q \in \mathbb{Q}$ produces *two* distinct pairs: $((-\infty, q) \cap \mathbb{Q},\; [q, \infty) \cap \mathbb{Q})$ and $((-\infty, q] \cap \mathbb{Q},\; (q, \infty) \cap \mathbb{Q})$. Define an equivalence relation $\approx$ on the set $\mathcal{P}_{\mathrm{Ded}}$ of all two-sided cuts that identifies precisely these twin rational cuts, define a total order on $\mathcal{P}_{\mathrm{Ded}} / \!\approx$, and construct an explicit order-isomorphism between $(\mathcal{P}_{\mathrm{Ded}} / \!\approx, \le)$ and $(\mathbb{R}_D, \le)$.

### Problem 10.1.5: Strict Density of Rational Cuts in $\mathbb{R}_D$

> [!abstract] Problem Statement
> Prove directly from the definition of Dedekind cuts (without appealing to later sections of this chapter) that for any two cuts $\alpha, \beta \in \mathbb{R}_D$ with $\alpha < \beta$, there exist infinitely many rational numbers $q \in \mathbb{Q}$ such that $\alpha < q^* < \beta$.

### Problem 10.1.6: Idempotence of the Dedekind Cut Construction

> [!abstract] Problem Statement
> Define a **Dedekind cut of $\mathbb{R}_D$** to be a subset $\mathcal{A} \subseteq \mathbb{R}_D$ such that (i) $\mathcal{A} \neq \emptyset$ and $\mathcal{A} \neq \mathbb{R}_D$, (ii) $\mathcal{A}$ is downward closed with respect to $<$ on $\mathbb{R}_D$, and (iii) $\mathcal{A}$ has no greatest element in $\mathbb{R}_D$. Prove that for every Dedekind cut $\mathcal{A}$ of $\mathbb{R}_D$, there exists a unique cut $\gamma \in \mathbb{R}_D$ such that
> $$
> \mathcal{A} = \{\alpha \in \mathbb{R}_D \mid \alpha < \gamma\}.
> $$
> (In other words, repeating Dedekind's construction on $\mathbb{R}_D$ produces no new numbers!)

---

# 10.2 Construction of $\mathbb{R}$ via Cauchy Sequences

Dedekind cuts solved our completeness crisis with breathtaking elegance, turning least upper bounds into set unions. Why, then, should we invest the effort to construct $\mathbb{R}$ a *second* time from scratch?

Think about what made Dedekind cuts work: they leaned entirely on the **linear order** of $\mathbb{Q}$. Yet modern mathematics abounds with spaces that possess a notion of *distance* and convergence without any compatible linear order—Euclidean space $\mathbb{Q}^n$, spaces of continuous functions, and the $p$-adic number fields $\mathbb{Q}_p$. In 1872, Georg Cantor (and independently Charles Méray in 1869) unveiled a completely different construction of $\mathbb{R}$ that needs no order to fill gaps: it works purely with **Cauchy sequences**. In $\mathbb{Q}$, a Cauchy sequence $(a_n)$ behaves as though it is converging to a target point even when no rational target exists. Cantor's bold idea is to declare the sequence itself—modulo all other Cauchy sequences that converge to the exact same phantom target—to *be* that real number!

## The Ring of Rational Cauchy Sequences and the Null Ideal

Recall from Chapter 9 that a sequence $(a_n)_{n \in \mathbb{N}}$ of rational numbers is **Cauchy** if for every $\varepsilon \in \mathbb{Q}^+$, there exists $N \in \mathbb{N}$ such that $|a_m - a_n| < \varepsilon$ for all $m, n \ge N$. Let
$$
\mathcal{C} := \{(a_n)_{n \in \mathbb{N}} \in \mathbb{Q}^{\mathbb{N}} \mid (a_n) \text{ is a Cauchy sequence in } \mathbb{Q}\}.
$$
Again, $\mathcal{C}$ is a well-defined set in $\mathsf{ZFC}$ by Separation on the function space $\mathbb{Q}^{\mathbb{N}}$. To turn $\mathcal{C}$ into an algebraic ring under termwise addition and multiplication, our first task is to prove that every rational Cauchy sequence stays inside a bounded interval.

> [!theorem] Lemma 10.2.1 (Boundedness of Rational Cauchy Sequences)
> Every rational Cauchy sequence $(a_n) \in \mathcal{C}$ is bounded in $\mathbb{Q}$: there exists $M \in \mathbb{Q}^+$ such that $|a_n| \le M$ for all $n \in \mathbb{N}$.

**Proof:**
Applying the Cauchy criterion to $(a_n)$ with $\varepsilon = 1 \in \mathbb{Q}^+$, we obtain $N \in \mathbb{N}$ such that $|a_n - a_N| < 1$ for all $n \ge N$. By the triangle inequality, for every $n \ge N$,
$$
|a_n| = |(a_n - a_N) + a_N| \le |a_n - a_N| + |a_N| < |a_N| + 1.
$$
Set
$$
M := \max\{|a_0|, |a_1|, \dots, |a_{N-1}|, |a_N| + 1\}.
$$
Because $|a_N| + 1 \ge 1 > 0$, we have $M \in \mathbb{Q}^+$, and by construction $|a_n| \le M$ for every $n \in \mathbb{N}$. $\blacksquare$

Boundedness is the exact engine needed to prove that the product of two Cauchy sequences is again Cauchy.

> [!theorem] Proposition 10.2.2 ($\mathcal{C}$ is a Commutative Ring with Unity)
> Define termwise addition and multiplication on $\mathcal{C}$ by
> $$
> (a_n) + (b_n) := (a_n + b_n), \qquad (a_n) \cdot (b_n) := (a_n b_n).
> $$
> Then $(\mathcal{C}, +, \cdot, \mathbf{0}, \mathbf{1})$ is a commutative ring with unity, where $\mathbf{0} := (0, 0, 0, \dots)$ and $\mathbf{1} := (1, 1, 1, \dots)$.

**Proof:**
We must verify closure under $+$, negation $-(a_n) := (-a_n)$, and $\cdot$; once closure holds, commutativity, associativity, distributivity, and identity laws follow immediately term by term from the field axioms of $\mathbb{Q}$, and clearly $\mathbf{0}, \mathbf{1} \in \mathcal{C}$.

Let $(a_n), (b_n) \in \mathcal{C}$ and let $\varepsilon \in \mathbb{Q}^+$.
- *Addition:* Choose $N_1, N_2 \in \mathbb{N}$ such that $|a_m - a_n| < \varepsilon/2$ for all $m, n \ge N_1$, and $|b_m - b_n| < \varepsilon/2$ for all $m, n \ge N_2$. For all $m, n \ge \max(N_1, N_2)$,
  $$
  |(a_m + b_m) - (a_n + b_n)| \le |a_m - a_n| + |b_m - b_n| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon.
  $$
  Thus $(a_n + b_n) \in \mathcal{C}$.
- *Negation:* Since $|-a_m - (-a_n)| = |a_m - a_n|$, we immediately have $(-a_n) \in \mathcal{C}$.
- *Multiplication:* By Lemma 10.2.1, pick $M_1, M_2 \in \mathbb{Q}^+$ with $|a_n| \le M_1$ and $|b_n| \le M_2$ for all $n \in \mathbb{N}$, and let $M := \max(M_1, M_2) \in \mathbb{Q}^+$. Choose $N \in \mathbb{N}$ such that both $|a_m - a_n| < \frac{\varepsilon}{2M}$ and $|b_m - b_n| < \frac{\varepsilon}{2M}$ for all $m, n \ge N$. Then for all $m, n \ge N$, adding and subtracting $a_m b_n$ yields
  $$
  \begin{aligned}
  |a_m b_m - a_n b_n| &= |a_m(b_m - b_n) + b_n(a_m - a_n)| \\
  &\le |a_m|\,|b_m - b_n| + |b_n|\,|a_m - a_n| \\
  &\le M \cdot \frac{\varepsilon}{2M} + M \cdot \frac{\varepsilon}{2M} = \varepsilon.
  \end{aligned}
  $$
  Hence $(a_n b_n) \in \mathcal{C}$. $\blacksquare$

The ring $\mathcal{C}$ itself is far from a field—it even has zero divisors, such as $(1, 0, 0, \dots) \cdot (0, 1, 0, \dots) = \mathbf{0}$! Why? Because vastly many different Cauchy sequences converge to the exact same limit—in particular, every sequence that converges to $0$ ought to represent the *same* real number $0$. Let us isolate these **null sequences**.

> [!abstract] Definition: Null Sequence
> A sequence $(z_n)_{n \in \mathbb{N}}$ in $\mathbb{Q}$ is called a **null sequence** if $\lim_{n \to \infty} z_n = 0$ in $\mathbb{Q}$, meaning: for every $\varepsilon \in \mathbb{Q}^+$, there exists $N \in \mathbb{N}$ such that $|z_n| < \varepsilon$ for all $n \ge N$. We denote the set of all rational null sequences by $\mathcal{N}$.

Let us verify that $\mathcal{N}$ is a proper ideal of $\mathcal{C}$:
1. **$\mathcal{N} \subseteq \mathcal{C}$:** If $(z_n) \in \mathcal{N}$ and $\varepsilon \in \mathbb{Q}^+$, choose $N$ so $|z_n| < \varepsilon/2$ for all $n \ge N$. Then for $m, n \ge N$, $|z_m - z_n| \le |z_m| + |z_n| < \varepsilon$, so $(z_n) \in \mathcal{C}$.
2. **Subgroup under $+$:** Clearly $\mathbf{0} \in \mathcal{N}$. If $(z_n), (w_n) \in \mathcal{N}$, then $|(z_n - w_n)| \le |z_n| + |w_n| < \varepsilon/2 + \varepsilon/2 = \varepsilon$ for sufficiently large $n$, so $(z_n) - (w_n) \in \mathcal{N}$.
3. **Absorption by $\mathcal{C}$:** Let $(a_n) \in \mathcal{C}$ and $(z_n) \in \mathcal{N}$. By Lemma 10.2.1, pick $M \in \mathbb{Q}^+$ with $|a_n| \le M$ for all $n$. Given $\varepsilon \in \mathbb{Q}^+$, pick $N$ so $|z_n| < \varepsilon / M$ for all $n \ge N$. Then $|a_n z_n| \le M |z_n| < \varepsilon$ for all $n \ge N$, so $(a_n)(z_n) \in \mathcal{N}$.
4. **Properness:** Clearly $\mathbf{1} \notin \mathcal{N}$ (taking $\varepsilon = 1/2$).

Now comes the crucial structural lemma that makes $\mathcal{C}/\mathcal{N}$ not just a ring, not just an integral domain, but an *ordered field*. If a Cauchy sequence $(a_n)$ does *not* converge to $0$, could it keep returning arbitrarily close to $0$ or flipping sign forever? No! Because its terms must eventually cluster arbitrarily tightly together, staying away from $0$ infinitely often forces the entire tail of $(a_n)$ to lock onto one side of $0$ at a strictly positive distance!

> [!theorem] Lemma 10.2.3 (Non-Null Separation Lemma)
> Let $(a_n) \in \mathcal{C} \setminus \mathcal{N}$. Then there exist $\delta \in \mathbb{Q}^+$ and $N \in \mathbb{N}$ such that **either**
> $$
> a_n \ge \delta \quad \text{for all } n \ge N, \qquad \text{or} \qquad a_n \le -\delta \quad \text{for all } n \ge N.
> $$
> In particular, $|a_n| \ge \delta > 0$ for all $n \ge N$.

**Proof:**
Since $(a_n) \notin \mathcal{N}$, the negation of the null-sequence condition provides a rational $\varepsilon_0 \in \mathbb{Q}^+$ such that for every $K \in \mathbb{N}$, there exists $m \ge K$ with $|a_m| \ge \varepsilon_0$.

Now apply the Cauchy property of $(a_n)$ to $\varepsilon := \frac{\varepsilon_0}{2} \in \mathbb{Q}^+$: there exists $N \in \mathbb{N}$ such that
$$
|a_n - a_m| < \frac{\varepsilon_0}{2} \qquad \text{for all } m, n \ge N.
$$
By our choice of $\varepsilon_0$, pick a specific index $m_0 \ge N$ satisfying $|a_{m_0}| \ge \varepsilon_0$, and set $\delta := \frac{\varepsilon_0}{2} \in \mathbb{Q}^+$. We split into two exhaustive cases:
- **Case 1 ($a_{m_0} \ge \varepsilon_0$):** For every $n \ge N$, we have $a_n - a_{m_0} > -\frac{\varepsilon_0}{2}$, so
  $$
  a_n = a_{m_0} + (a_n - a_{m_0}) > \varepsilon_0 - \frac{\varepsilon_0}{2} = \delta.
  $$
- **Case 2 ($a_{m_0} \le -\varepsilon_0$):** For every $n \ge N$, we have $a_n - a_{m_0} < \frac{\varepsilon_0}{2}$, so
  $$
  a_n = a_{m_0} + (a_n - a_{m_0}) < -\varepsilon_0 + \frac{\varepsilon_0}{2} = -\delta.
  $$

In both cases, $|a_n| > \delta$ (hence $|a_n| \ge \delta$) for all $n \ge N$. $\blacksquare$

## The Quotient Field $\mathbb{R}_C$ and Its Order

We now declare two rational Cauchy sequences to represent the same real number whenever their difference fades to zero.

> [!abstract] Definition: Equivalence of Rational Cauchy Sequences and $\mathbb{R}_C$
> Define a binary relation $\sim$ on $\mathcal{C}$ by
> $$
> (a_n) \sim (b_n) :\iff (a_n - b_n) \in \mathcal{N}.
> $$
> Because $\mathcal{N}$ is an additive subgroup of $\mathcal{C}$, $\sim$ is an equivalence relation on $\mathcal{C}$: $(a_n - a_n) = \mathbf{0} \in \mathcal{N}$ (reflexivity); $(a_n - b_n) \in \mathcal{N} \implies (b_n - a_n) = -(a_n - b_n) \in \mathcal{N}$ (symmetry); and $(a_n - b_n), (b_n - c_n) \in \mathcal{N} \implies (a_n - c_n) = (a_n - b_n) + (b_n - c_n) \in \mathcal{N}$ (transitivity).
>
> We define the set of **Cauchy real numbers** to be the quotient set
> $$
> \mathbb{R}_C := \mathcal{C} / \!\sim \;= \{[(a_n)] \mid (a_n) \in \mathcal{C}\},
> $$
> equipped with operations
> $$
> [(a_n)] + [(b_n)] := [(a_n + b_n)], \qquad [(a_n)] \cdot [(b_n)] := [(a_n b_n)],
> $$
> zero element $0 := [\mathbf{0}] = \mathcal{N}$, and multiplicative identity $1 := [\mathbf{1}]$.

In abstract algebra, $\mathbb{R}_C$ is precisely the quotient ring $\mathcal{C} / \mathcal{N}$. Let us check well-definedness of the operations and prove that every nonzero class has a multiplicative inverse—which simultaneously shows that $\mathcal{N}$ is a **maximal ideal** of $\mathcal{C}$ (see Problem 10.2.1).

> [!theorem] Theorem 10.2.4 ($\mathbb{R}_C$ is a Field)
> Addition and multiplication on $\mathbb{R}_C$ are well-defined and make $(\mathbb{R}_C, +, \cdot, [\mathbf{0}], [\mathbf{1}])$ a field.

**Proof:**
**Step 1 (Well-Definedness):** Suppose $(a_n) \sim (a'_n)$ and $(b_n) \sim (b'_n)$, meaning $(a_n - a'_n) \in \mathcal{N}$ and $(b_n - b'_n) \in \mathcal{N}$. Then
$$
(a_n + b_n) - (a'_n + b'_n) = (a_n - a'_n) + (b_n - b'_n) \in \mathcal{N},
$$
because $\mathcal{N}$ is closed under addition, and
$$
a_n b_n - a'_n b'_n = a_n(b_n - b'_n) + b'_n(a_n - a'_n) \in \mathcal{N},
$$
because $\mathcal{N}$ absorbs multiplication by elements of $\mathcal{C}$ and is closed under addition. Hence $[(a_n + b_n)] = [(a'_n + b'_n)]$ and $[(a_n b_n)] = [(a'_n b'_n)]$.

**Step 2 (Ring Axioms and $0 \neq 1$):** Since $(\mathcal{C}, +, \cdot, \mathbf{0}, \mathbf{1})$ is a commutative ring with unity, its quotient $\mathbb{R}_C$ inherits commutativity, associativity, distributivity, additive identity $[\mathbf{0}]$, additive inverses $-[(a_n)] = [(-a_n)]$, and multiplicative identity $[\mathbf{1}]$. Since $\mathbf{1} - \mathbf{0} = \mathbf{1} \notin \mathcal{N}$, we have $[\mathbf{1}] \neq [\mathbf{0}]$.

**Step 3 (Multiplicative Inverses):** Let $x = [(a_n)] \in \mathbb{R}_C$ with $x \neq [\mathbf{0}]$, so $(a_n) \in \mathcal{C} \setminus \mathcal{N}$. By the Non-Null Separation Lemma (Lemma 10.2.3), there exist $\delta \in \mathbb{Q}^+$ and $N \in \mathbb{N}$ such that $|a_n| \ge \delta$ for all $n \ge N$. In particular, $a_n \neq 0$ for all $n \ge N$, so we may define a rational sequence $(b_n)_{n \in \mathbb{N}}$ by
$$
b_n :=
\begin{cases}
1 & \text{if } n < N, \\
\dfrac{1}{a_n} & \text{if } n \ge N.
\end{cases}
$$
We first prove $(b_n) \in \mathcal{C}$. Given any $\varepsilon \in \mathbb{Q}^+$, since $(a_n)$ is Cauchy, there exists $M \ge N$ such that $|a_m - a_n| < \delta^2 \varepsilon$ for all $m, n \ge M$. Then for all $m, n \ge M$,
$$
|b_m - b_n| = \left|\frac{1}{a_m} - \frac{1}{a_n}\right| = \frac{|a_n - a_m|}{|a_m|\,|a_n|} \le \frac{|a_n - a_m|}{\delta^2} < \frac{\delta^2 \varepsilon}{\delta^2} = \varepsilon.
$$
Hence $(b_n) \in \mathcal{C}$, so $y := [(b_n)] \in \mathbb{R}_C$. Finally, for every $n \ge N$, we have $a_n b_n - 1 = a_n \cdot \frac{1}{a_n} - 1 = 0$, so the sequence $(a_n b_n - 1)$ is eventually identically zero and therefore trivially belongs to $\mathcal{N}$. Thus $[(a_n)] \cdot [(b_n)] = [(a_n b_n)] = [\mathbf{1}]$, proving $y = x^{-1}$. $\blacksquare$

Now let us order $\mathbb{R}_C$. Recall from Chapter 9 that to make a field into an ordered field, it suffices to specify a **positive cone** $P \subseteq \mathbb{R}_C$ closed under addition and multiplication and satisfying trichotomy ($\mathbb{R}_C = P \sqcup \{0\} \sqcup (-P)$), and then define $x < y :\iff y - x \in P$.

How should we tell whether $[(a_n)] \in \mathbb{R}_C$ is positive? Be careful! It is very tempting to guess "$[(a_n)] > 0$ if and only if $a_n > 0$ for all sufficiently large $n$." Ask yourself immediately: what happens to the sequence $a_n = \frac{1}{n + 1}$? Every single term is strictly positive, yet $(a_n)$ is a null sequence, so $[(a_n)] = [\mathbf{0}]$! Declaring $[(a_n)] > 0$ would declare $0 > 0$, destroying both well-definedness and irreflexivity! To be genuinely positive in the limit, $(a_n)$ must not merely sit above $0$—it must stay **strictly bounded away from $0$** by some positive rational margin $\delta > 0$.

> [!abstract] Definition: Order on $\mathbb{R}_C$
> Call an element $x = [(a_n)] \in \mathbb{R}_C$ **positive** (written $x \in P$, or $x > 0$) if there exist $\delta \in \mathbb{Q}^+$ and $N \in \mathbb{N}$ such that
> $$
> a_n \ge \delta \qquad \text{for all } n \ge N.
> $$
> For $x, y \in \mathbb{R}_C$, define $x < y :\iff y - x \in P$, and $x \le y :\iff (x < y \lor x = y)$.

> [!example] Example: Testing Positivity and Exposing the Naive Eventual-Positivity Trap
> Consider the following three rational Cauchy sequences (for $n \in \mathbb{N}$):
> $$
> a_n := \frac{1}{n + 1}, \qquad c_n := \frac{(-1)^n}{n + 1}, \qquad d_n := \frac{1}{2} - \frac{1}{n + 1}.
> $$
> Determine the sign ($> 0$, $= 0$, or $< 0$) of $[(a_n)]$, $[(c_n)]$, and $[(d_n)]$ in $\mathbb{R}_C$, and explain precisely why the naive criterion "$\exists N \in \mathbb{N}$ such that $\forall n \ge N,\; x_n > 0$" fails to define a valid order on $\mathbb{R}_C$.

**Solution:**
First, for any $\varepsilon \in \mathbb{Q}^+$, the Archimedean Property of $\mathbb{Q}$ yields $N \in \mathbb{N}$ with $\frac{1}{N + 1} < \varepsilon$. For all $n \ge N$, both $|a_n| = \frac{1}{n + 1} < \varepsilon$ and $|c_n| = \frac{1}{n + 1} < \varepsilon$. Therefore $(a_n) \in \mathcal{N}$ and $(c_n) \in \mathcal{N}$, which means
$$
[(a_n)] = [(c_n)] = [\mathbf{0}].
$$
Notice why the naive criterion "eventually strictly positive" collapses: $(a_n) \sim \mathbf{0} \sim (c_n)$ all lie in the *same* equivalence class $[\mathbf{0}]$, yet $a_n > 0$ for all $n$, $\mathbf{0}$ is never positive, and $c_n$ alternates sign infinitely often! Thus "eventually strictly positive" is not even well-defined on equivalence classes, and would falsely classify $[\mathbf{0}]$ as strictly greater than $[\mathbf{0}]$. Under our true definition, no $\delta \in \mathbb{Q}^+$ satisfies $\frac{1}{n + 1} \ge \delta$ for all large $n$ (by Archimedeanness of $\mathbb{Q}$, pick $n > \delta^{-1}$), so $[(a_n)] \notin P$ and $-[(a_n)] \notin P$.

By contrast, examine $(d_n)$. Here $d_0 = -\frac{1}{2} < 0$ and $d_1 = 0$, so its early terms are negative or zero. Yet for every $n \ge 2$, we have $\frac{1}{n + 1} \le \frac{1}{3}$, and therefore
$$
d_n = \frac{1}{2} - \frac{1}{n + 1} \ge \frac{1}{2} - \frac{1}{3} = \frac{1}{6} > 0.
$$
Taking $\delta = \frac{1}{6} \in \mathbb{Q}^+$ and $N = 2$ proves $[(d_n)] \in P$, i.e., $[(d_n)] > 0$ (in fact, since $d_n - \frac{1}{2} = -\frac{1}{n+1} \in \mathcal{N}$, we have $[(d_n)] = [(\frac{1}{2}, \frac{1}{2}, \dots)]$). $\blacksquare$

Let us now verify that $P$ makes $\mathbb{R}_C$ an Archimedean ordered field containing a dense embedded copy of $\mathbb{Q}$.

> [!theorem] Theorem 10.2.5 ($\mathbb{R}_C$ is an Archimedean Ordered Field with Dense $\mathbb{Q}$)
> 1. The positive cone $P$ is well-defined and turns $(\mathbb{R}_C, +, \cdot, <)$ into an ordered field.
> 2. The map $\iota: \mathbb{Q} \to \mathbb{R}_C$ defined by $\iota(q) := [(q, q, q, \dots)]$ is an injective, order-preserving field homomorphism.
> 3. $\mathbb{R}_C$ satisfies the **Archimedean Property**: for every $x \in \mathbb{R}_C$, there exists $k \in \mathbb{N}$ such that $x < \iota(k)$.
> 4. **Rational Approximation Lemma:** For every $x = [(a_n)] \in \mathbb{R}_C$ and every $\varepsilon \in \mathbb{Q}^+$, there exists $N \in \mathbb{N}$ such that $|x - \iota(a_n)| < \iota(\varepsilon)$ for all $n \ge N$. Consequently, $\iota(\mathbb{Q})$ is dense in $\mathbb{R}_C$: whenever $x < y$ in $\mathbb{R}_C$, there exists $q \in \mathbb{Q}$ with $x < \iota(q) < y$.

**Proof:**
**(1) Ordered Field Structure:** First, verify $P$ is well-defined on equivalence classes. Suppose $(a_n) \sim (a'_n)$ and there exist $\delta \in \mathbb{Q}^+$ and $N \in \mathbb{N}$ with $a_n \ge \delta$ for all $n \ge N$. Since $(a_n - a'_n) \in \mathcal{N}$, there exists $N_1 \ge N$ such that $|a_n - a'_n| < \delta/2$ for all $n \ge N_1$. Then for every $n \ge N_1$,
$$
a'_n = a_n - (a_n - a'_n) > \delta - \frac{\delta}{2} = \frac{\delta}{2} > 0,
$$
so $a'_n \ge \delta/2$ for all $n \ge N_1$. Thus membership in $P$ depends only on the equivalence class!

Next check the positive-cone axioms:
- *Trichotomy:* Let $x = [(a_n)] \in \mathbb{R}_C$. If $(a_n) \in \mathcal{N}$, then $x = 0$, and neither $x$ nor $-x$ lies in $P$ (for a null sequence, $|a_n| < \delta$ eventually for any $\delta > 0$). If $(a_n) \notin \mathcal{N}$, then $x \neq 0$ and the Non-Null Separation Lemma (Lemma 10.2.3) guarantees $\delta \in \mathbb{Q}^+$ and $N \in \mathbb{N}$ such that either $a_n \ge \delta$ for all $n \ge N$ (meaning $x \in P$, and clearly $-x \notin P$) or $a_n \le -\delta$ for all $n \ge N$ (meaning $-a_n \ge \delta$ for all $n \ge N$, so $-x \in P$ and $x \notin P$). Hence $\mathbb{R}_C = P \sqcup \{0\} \sqcup (-P)$.
- *Closure under $+$ and $\cdot$:* If $x = [(a_n)] \in P$ and $y = [(b_n)] \in P$, pick $\delta_1, \delta_2 \in \mathbb{Q}^+$ and $N_1, N_2 \in \mathbb{N}$ with $a_n \ge \delta_1$ ($n \ge N_1$) and $b_n \ge \delta_2$ ($n \ge N_2$). For all $n \ge \max(N_1, N_2)$,
  $$
  a_n + b_n \ge \delta_1 + \delta_2 > 0 \qquad \text{and} \qquad a_n b_n \ge \delta_1 \delta_2 > 0,
  $$
  proving $x + y \in P$ and $xy \in P$.

Therefore $(\mathbb{R}_C, +, \cdot, <)$ is an ordered field.

**(2) Canonical Embedding $\iota$:** Clearly $\iota(p + q) = \iota(p) + \iota(q)$, $\iota(pq) = \iota(p)\iota(q)$, $\iota(0) = [\mathbf{0}]$, and $\iota(1) = [\mathbf{1}]$. If $p < q$ in $\mathbb{Q}$, then $\delta := q - p \in \mathbb{Q}^+$, and the constant sequence $(q - p, q - p, \dots)$ satisfies $q - p \ge \delta$ for all $n \ge 0$, so $\iota(q) - \iota(p) \in P$, i.e., $\iota(p) < \iota(q)$. Strict order preservation implies $\iota$ is injective.

**(3) Archimedean Property:** Let $x = [(a_n)] \in \mathbb{R}_C$. By Lemma 10.2.1, there exists $M \in \mathbb{Q}^+$ such that $|a_n| \le M$ for all $n \in \mathbb{N}$. By the Archimedean Property of $\mathbb{Q}$, choose $k \in \mathbb{N}$ such that $k > M + 1$. Then for every $n \in \mathbb{N}$, $k - a_n \ge k - M > 1$, so taking $\delta = 1$ and $N = 0$ gives $\iota(k) - x = [(k - a_n)] \in P$, i.e., $x < \iota(k)$.

**(4) Rational Approximation and Density:** Let $x = [(a_n)] \in \mathbb{R}_C$ and let $\varepsilon \in \mathbb{Q}^+$. Since $(a_n)$ is Cauchy, there exists $N \in \mathbb{N}$ such that $|a_m - a_n| < \frac{\varepsilon}{2}$ for all $m, n \ge N$. Fix any index $n \ge N$. Consider the sequence $m \mapsto a_m - a_n$ representing $x - \iota(a_n)$. For every $m \ge N$, we have
$$
\varepsilon - (a_m - a_n) > \varepsilon - \frac{\varepsilon}{2} = \frac{\varepsilon}{2} \qquad \text{and} \qquad \varepsilon + (a_m - a_n) > \varepsilon - \frac{\varepsilon}{2} = \frac{\varepsilon}{2}.
$$
Taking $\delta = \frac{\varepsilon}{2} \in \mathbb{Q}^+$ shows that both $\iota(\varepsilon) - (x - \iota(a_n)) \in P$ and $\iota(\varepsilon) + (x - \iota(a_n)) \in P$, which means
$$
-\iota(\varepsilon) < x - \iota(a_n) < \iota(\varepsilon), \qquad \text{i.e.,} \qquad |x - \iota(a_n)| < \iota(\varepsilon)
$$
for all $n \ge N$!

Finally, suppose $x < y$ in $\mathbb{R}_C$, with $x = [(a_n)]$ and $y = [(b_n)]$. Since $y - x \in P$, pick $\delta \in \mathbb{Q}^+$ and $N_0 \in \mathbb{N}$ such that $b_n - a_n \ge \delta$ for all $n \ge N_0$. By the approximation estimate just proved (applied to $\varepsilon = \frac{\delta}{3}$), pick $N_1 \ge N_0$ such that $|x - \iota(a_{N_1})| < \iota(\delta/3)$ and $|y - \iota(b_{N_1})| < \iota(\delta/3)$. Define the midpoint $q := \frac{a_{N_1} + b_{N_1}}{2} \in \mathbb{Q}$. Since $q - a_{N_1} = b_{N_1} - q = \frac{b_{N_1} - a_{N_1}}{2} \ge \frac{\delta}{2}$, we have
$$
\iota(q) - x = \iota(q - a_{N_1}) + (\iota(a_{N_1}) - x) > \iota\!\left(\frac{\delta}{2}\right) - \iota\!\left(\frac{\delta}{3}\right) = \iota\!\left(\frac{\delta}{6}\right) > 0,
$$
and similarly $y - \iota(q) = (y - \iota(b_{N_1})) + \iota(b_{N_1} - q) > -\iota(\delta/3) + \iota(\delta/2) = \iota(\delta/6) > 0$. Thus $x < \iota(q) < y$. $\blacksquare$

## Cauchy Completeness of $\mathbb{R}_C$

We built $\mathbb{R}_C$ so that every *rational* Cauchy sequence would have a limit (indeed, Part (4) of Theorem 10.2.5 already proves $\lim_{n \to \infty} \iota(a_n) = [(a_n)]$ in $\mathbb{R}_C$!). Now comes the moment of truth: could there be a **new** Cauchy sequence made out of elements of $\mathbb{R}_C$ itself that fails to converge in $\mathbb{R}_C$, forcing us to repeat the completion process forever? Happily, the answer is a resounding **no**! Because $\iota(\mathbb{Q})$ sits densely inside $\mathbb{R}_C$, we can shadow any Cauchy sequence $(x^{(k)})$ in $\mathbb{R}_C$ by a sequence of rationals $(q_k)$, prove $(q_k)$ is itself a rational Cauchy sequence, and show that $[(q_k)] \in \mathbb{R}_C$ is the limit of $(x^{(k)})$!

First, let us recall the exact definition of Cauchy sequences and convergence in any ordered field $F$ (and specifically in $\mathbb{R}_C$): a sequence $(x^{(k)})_{k \in \mathbb{N}}$ in $\mathbb{R}_C$ is **Cauchy** if for every $\varepsilon \in \mathbb{R}_C^+$ (i.e., $\varepsilon > 0$ in $\mathbb{R}_C$), there exists $N \in \mathbb{N}$ such that $|x^{(m)} - x^{(n)}| < \varepsilon$ for all $m, n \ge N$; and it **converges to $x \in \mathbb{R}_C$** if for every $\varepsilon \in \mathbb{R}_C^+$, there exists $N \in \mathbb{N}$ such that $|x^{(k)} - x| < \varepsilon$ for all $k \ge N$. Notice that by the Archimedean Property of $\mathbb{R}_C$ (Theorem 10.2.5(3)), for *every* $\varepsilon \in \mathbb{R}_C^+$, there exists $r \in \mathbb{Q}^+$ with $0 < \iota(r) < \varepsilon$: simply choose $m \in \mathbb{N}^+$ with $\varepsilon^{-1} < \iota(m)$ and set $r := 1/m$.

> [!theorem] Theorem 10.2.6 (Cauchy Completeness of $\mathbb{R}_C$)
> Every Cauchy sequence $(x^{(k)})_{k \in \mathbb{N}}$ in $\mathbb{R}_C$ converges to an element $x \in \mathbb{R}_C$.

**Proof:**
Let $(x^{(k)})_{k \in \mathbb{N}}$ be a Cauchy sequence in $\mathbb{R}_C$. For each $k \in \mathbb{N}$, apply the Rational Approximation Lemma (Theorem 10.2.5(4)) to $x^{(k)}$ and $\varepsilon_k := \frac{1}{k + 1} \in \mathbb{Q}^+$ (or density of $\iota(\mathbb{Q})$ between $x^{(k)} - \iota(\frac{1}{k+1})$ and $x^{(k)} + \iota(\frac{1}{k+1})$) to select a rational number $q_k \in \mathbb{Q}$ satisfying
$$
\left|x^{(k)} - \iota(q_k)\right| < \iota\!\left(\frac{1}{k + 1}\right).
$$
(Notice that we do not even need the Axiom of Choice to select $q_k$: fix a canonical enumeration of $\mathbb{Q}$ from Chapter 6 and take the *first* rational $q_k$ in that enumeration satisfying the inequality!)

**Step 1: Prove $(q_k)_{k \in \mathbb{N}} \in \mathcal{C}$.**
Let $\varepsilon \in \mathbb{Q}^+$. Since $(x^{(k)})$ is Cauchy in $\mathbb{R}_C$ and $\iota(\varepsilon/3) > 0$, there exists $N_1 \in \mathbb{N}$ such that
$$
\left|x^{(m)} - x^{(n)}\right| < \iota\!\left(\frac{\varepsilon}{3}\right) \qquad \text{for all } m, n \ge N_1.
$$
By the Archimedean Property of $\mathbb{Q}$, choose $N_2 \in \mathbb{N}$ such that $\frac{1}{N_2 + 1} < \frac{\varepsilon}{3}$. Let $N := \max(N_1, N_2)$. Then for all $m, n \ge N$, the triangle inequality in $\mathbb{R}_C$ yields
$$
\begin{aligned}
\iota(|q_m - q_n|) &= |\iota(q_m) - \iota(q_n)| \\
&\le \left|\iota(q_m) - x^{(m)}\right| + \left|x^{(m)} - x^{(n)}\right| + \left|x^{(n)} - \iota(q_n)\right| \\
&< \iota\!\left(\frac{1}{m + 1}\right) + \iota\!\left(\frac{\varepsilon}{3}\right) + \iota\!\left(\frac{1}{n + 1}\right) \\
&< \iota\!\left(\frac{\varepsilon}{3}\right) + \iota\!\left(\frac{\varepsilon}{3}\right) + \iota\!\left(\frac{\varepsilon}{3}\right) = \iota(\varepsilon).
\end{aligned}
$$
Because $\iota$ is strictly order-preserving, $|q_m - q_n| < \varepsilon$ for all $m, n \ge N$. Thus $(q_k)_{k \in \mathbb{N}} \in \mathcal{C}$.

**Step 2: Prove $x^{(k)} \to x := [(q_k)]$ in $\mathbb{R}_C$.**
Set $x := [(q_k)] \in \mathbb{R}_C$, and let $\varepsilon \in \mathbb{R}_C^+$ be arbitrary. By the Archimedean Property of $\mathbb{R}_C$, choose $r \in \mathbb{Q}^+$ such that $0 < \iota(r) < \varepsilon$.
- By the Rational Approximation Lemma (Theorem 10.2.5(4)) applied to $x = [(q_k)]$ and $\frac{r}{2} \in \mathbb{Q}^+$, there exists $N_1 \in \mathbb{N}$ such that $|\iota(q_k) - x| < \iota(r/2)$ for all $k \ge N_1$.
- By the Archimedean Property of $\mathbb{Q}$, choose $N_2 \in \mathbb{N}$ such that $\frac{1}{N_2 + 1} < \frac{r}{2}$.

Setting $N := \max(N_1, N_2)$, we obtain for every $k \ge N$:
$$
\begin{aligned}
\left|x^{(k)} - x\right| &\le \left|x^{(k)} - \iota(q_k)\right| + |\iota(q_k) - x| \\
&< \iota\!\left(\frac{1}{k + 1}\right) + \iota\!\left(\frac{r}{2}\right) < \iota\!\left(\frac{r}{2}\right) + \iota\!\left(\frac{r}{2}\right) = \iota(r) < \varepsilon.
\end{aligned}
$$
Hence $\lim_{k \to \infty} x^{(k)} = x$ in $\mathbb{R}_C$. $\blacksquare$

In Section 10.4 we will prove the general equivalence theorem showing that **any** Archimedean, Cauchy-complete ordered field automatically satisfies the Least Upper Bound Property (and Problem 10.2.2 invites you to prove this directly for $\mathbb{R}_C$ via bisection!). Thus $\mathbb{R}_C$ is also a complete ordered field.

Let us close this section with a concrete worked example illustrating how completely different rational algorithms approximating $\sqrt{2}$ collapse into a *single* real number in $\mathbb{R}_C$.

> [!example] Example: Heron's Sequence and Decimal Truncations Represent the Same Element of $\mathbb{R}_C$
> Define two sequences of rational numbers $(a_n)_{n \in \mathbb{N}}$ and $(b_n)_{n \in \mathbb{N}}$ purely inside $\mathbb{Q}$ as follows:
> 1. **Heron's (Babylonian) recursion:** $a_0 := 2$, and $a_{n+1} := \frac{1}{2}\!\left(a_n + \frac{2}{a_n}\right)$ for $n \in \mathbb{N}$.
> 2. **Decimal truncations:** $b_n := \max\left\{\frac{k}{10^n} \;\middle|\; k \in \mathbb{N},\; k^2 < 2 \cdot 10^{2n}\right\}$ (so $b_0 = 1$, $b_1 = 1.4$, $b_2 = 1.41$, $b_3 = 1.414$, $\dots$).
>
> Prove that $(a_n), (b_n) \in \mathcal{C}$, that $[(a_n)] = [(b_n)]$ in $\mathbb{R}_C$, and that $[(a_n)]^2 = \iota(2)$.

**Solution:**
First analyze Heron's sequence $(a_n)$. An immediate induction shows $a_n \in \mathbb{Q}^+$ for all $n \in \mathbb{N}$. Moreover, for every $n \in \mathbb{N}$,
$$
a_{n+1}^2 - 2 = \frac{1}{4}\left(a_n^2 + 4 + \frac{4}{a_n^2}\right) - 2 = \frac{(a_n^2 - 2)^2}{4 a_n^2}.
$$
Since no rational number squares to $2$ (Chapter 9), $a_n^2 - 2 \neq 0$ for all $n$, so $a_{n+1}^2 - 2 > 0$ for all $n \ge 0$; since $a_0^2 - 2 = 2 > 0$ as well, we have $a_n^2 > 2$ and hence $a_n > 1$ for every $n \in \mathbb{N}$ (as $a_n > 0$ and $a_n^2 > 1$). Furthermore, $4 a_n^2 > 8$, so
$$
0 < a_{n+1}^2 - 2 < \frac{(a_n^2 - 2)^2}{8}.
$$
Let us prove by induction on $n \ge 1$ that $0 < a_n^2 - 2 \le \frac{1}{4^n}$. For the base case $n = 1$, $a_1 = \frac{3}{2}$, so $a_1^2 - 2 = \frac{1}{4} \le \frac{1}{4^1}$. Assuming $0 < a_n^2 - 2 \le \frac{1}{4^n} \le 1$, we have $(a_n^2 - 2)^2 \le a_n^2 - 2 \le \frac{1}{4^n}$, and thus
$$
a_{n+1}^2 - 2 < \frac{1}{8 \cdot 4^n} < \frac{1}{4^{n+1}},
$$
completing the induction! Now for any $m, n \ge 1$, because $a_m, a_n > 1$ we have $a_m + a_n > 2$, and therefore
$$
|a_m - a_n| = \frac{|a_m^2 - a_n^2|}{a_m + a_n} < \frac{|a_m^2 - 2| + |a_n^2 - 2|}{2} \le \frac{1}{2}\!\left(\frac{1}{4^m} + \frac{1}{4^n}\right).
$$
Since $4^k > k$ for all $k \in \mathbb{N}$, for any $\varepsilon \in \mathbb{Q}^+$ the Archimedean Property of $\mathbb{Q}$ yields $N \ge 1$ with $\frac{1}{4^N} < \varepsilon$, giving $|a_m - a_n| < \varepsilon$ for all $m, n \ge N$. Thus $(a_n) \in \mathcal{C}$, and since $0 < a_n^2 - 2 \le 4^{-n}$, we also have $(a_n^2 - 2) \in \mathcal{N}$, which means
$$
[(a_n)]^2 = [(a_n^2)] = \iota(2).
$$

Next analyze the decimal truncation sequence $(b_n)$. For each $n \in \mathbb{N}$, the set $\{k \in \mathbb{N} \mid k^2 < 2 \cdot 10^{2n}\}$ contains $10^n$ and is bounded above by $2 \cdot 10^n$, so its maximum exists and satisfies $1 \le b_n < 2$, with
$$
b_n^2 < 2 \le \left(b_n + \frac{1}{10^n}\right)^2.
$$
Expanding the right-hand side and using $b_n < 2$ gives
$$
0 < 2 - b_n^2 \le \left(b_n + 10^{-n}\right)^2 - b_n^2 = \frac{2 b_n}{10^n} + \frac{1}{10^{2n}} < \frac{4}{10^n} + \frac{1}{10^n} = \frac{5}{10^n}.
$$
Since $b_m + b_n \ge 2$ for all $m, n \in \mathbb{N}$,
$$
|b_m - b_n| = \frac{|b_m^2 - b_n^2|}{b_m + b_n} \le \frac{|2 - b_m^2| + |2 - b_n^2|}{2} < \frac{5}{2}\!\left(\frac{1}{10^m} + \frac{1}{10^n}\right),
$$
which shows immediately that $(b_n) \in \mathcal{C}$.

Finally, to prove $[(a_n)] = [(b_n)]$, observe that $a_n + b_n > 2$ for all $n \ge 1$, so
$$
|a_n - b_n| = \frac{|a_n^2 - b_n^2|}{a_n + b_n} < \frac{|a_n^2 - 2| + |2 - b_n^2|}{2} < \frac{1}{2}\!\left(\frac{1}{4^n} + \frac{5}{10^n}\right) \le \frac{3}{4^n}.
$$
Given any $\varepsilon \in \mathbb{Q}^+$, picking $N \ge 1$ with $\frac{3}{4^N} < \varepsilon$ yields $|a_n - b_n| < \varepsilon$ for all $n \ge N$. Thus $(a_n - b_n) \in \mathcal{N}$, so $[(a_n)] = [(b_n)]$ in $\mathbb{R}_C$! Notice that $(a_n)$ approaches from *above* at quadratic speed while $(b_n)$ creeps up from *below* one decimal digit at a time, yet in the quotient $\mathbb{R}_C$ they represent the exact same positive square root of $2$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 10.2 - Two Rational Approximations to the Same Real Number
> *Heron's iterates $a_n$ and the decimal truncations $b_n$ bracket $\sqrt{2}$. A logarithmic plot compares their separation $|a_n-b_n|$ with the bound $3/4^n$ for $n\ge 1$, showing why their difference belongs to $\mathcal{N}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch10 - The Real Numbers/fig_10_2_cauchy_gap/fig_10_2_cauchy_gap.webp`

## 10.2 Exercises

### Problem 10.2.1: Maximality of the Null Ideal $\mathcal{N}$

> [!abstract] Problem Statement
> Give a direct ring-theoretic proof (without quoting Theorem 10.2.4) that $\mathcal{N}$ is a **maximal ideal** of the commutative ring $\mathcal{C}$: if $I$ is any ideal of $\mathcal{C}$ satisfying $\mathcal{N} \subsetneq I \subseteq \mathcal{C}$, prove that $\mathbf{1} \in I$ and hence $I = \mathcal{C}$.

### Problem 10.2.2: Direct Bisection Proof of Dedekind Completeness in $\mathbb{R}_C$

> [!abstract] Problem Statement
> Using only Theorems 10.2.5 and 10.2.6 (Archimedeanness and Cauchy Completeness of $\mathbb{R}_C$), prove directly that $\mathbb{R}_C$ satisfies the Least Upper Bound Property: every nonempty subset $S \subseteq \mathbb{R}_C$ that is bounded above has a least upper bound $\sup S \in \mathbb{R}_C$.

### Problem 10.2.3: Passing Termwise Inequalities to the Quotient $\mathbb{R}_C$

> [!abstract] Problem Statement
> Let $(a_n), (b_n) \in \mathcal{C}$.
> 1. Prove that if there exists $N \in \mathbb{N}$ such that $a_n \le b_n$ for all $n \ge N$, then $[(a_n)] \le [(b_n)]$ in $\mathbb{R}_C$.
> 2. Exhibit two sequences $(a_n), (b_n) \in \mathcal{C}$ such that $a_n < b_n$ for *every* $n \in \mathbb{N}$, yet $[(a_n)] = [(b_n)]$ in $\mathbb{R}_C$.
> 3. Give a necessary and sufficient condition on the sequences $(a_n)$ and $(b_n)$ for $[(a_n)] < [(b_n)]$ to hold, and prove your characterization.

### Problem 10.2.4: An Explicit Isomorphism Between $\mathbb{R}_C$ and $\mathbb{R}_D$

> [!abstract] Problem Statement
> Define a map $\Psi: \mathbb{R}_C \to \mathbb{R}_D$ by assigning to each Cauchy real $x = [(a_n)] \in \mathbb{R}_C$ the subset of $\mathbb{Q}$ given by
> $$
> \Psi(x) := \{q \in \mathbb{Q} \mid \iota(q) < x\} = \{q \in \mathbb{Q} \mid \exists \delta \in \mathbb{Q}^+,\; \exists N \in \mathbb{N},\; \forall n \ge N,\; a_n \ge q + \delta\}.
> $$
> 1. Prove that $\Psi(x)$ is a Dedekind cut in $\mathbb{R}_D$ for every $x \in \mathbb{R}_C$.
> 2. Prove that $\Psi$ is strictly order-preserving ($\Psi(x) < \Psi(y) \iff x < y$) and surjective onto $\mathbb{R}_D$.
> 3. Prove that $\Psi$ preserves addition and multiplication, and therefore establishes an explicit order-preserving field isomorphism $\mathbb{R}_C \xrightarrow{\sim} \mathbb{R}_D$.

### Problem 10.2.5: Why Bounded Rational Sequences Modulo $\mathcal{N}$ Do Not Form a Field

> [!abstract] Problem Statement
> Let $\mathcal{B} \subseteq \mathbb{Q}^{\mathbb{N}}$ denote the set of all **bounded** rational sequences (not necessarily Cauchy).
> 1. Prove that $\mathcal{B}$ is a commutative ring with unity under termwise addition and multiplication, and that $\mathcal{N}$ is a proper ideal of $\mathcal{B}$.
> 2. Exhibit two explicit nonzero elements of the quotient ring $\mathcal{B}/\mathcal{N}$ whose product is zero, proving that $\mathcal{B}/\mathcal{N}$ is not even an integral domain (let alone a field) and pinpointing where the Cauchy condition was indispensable in Theorem 10.2.4.

### Problem 10.2.6: Subsequence Characterization of Rational Cauchy Sequences

> [!abstract] Problem Statement
> Let $(a_n)_{n \in \mathbb{N}}$ be any sequence in $\mathbb{Q}$.
> 1. Prove that if $(a_n) \in \mathcal{C}$ and $(a_{\sigma(k)})_{k \in \mathbb{N}}$ is any subsequence (where $\sigma: \mathbb{N} \to \mathbb{N}$ is strictly increasing), then $(a_{\sigma(k)}) \in \mathcal{C}$ and $(a_{\sigma(k)}) \sim (a_n)$.
> 2. Prove that $(a_n) \in \mathcal{C}$ if and only if for **every** pair of strictly increasing functions $\sigma, \tau: \mathbb{N} \to \mathbb{N}$, the difference sequence $(a_{\sigma(k)} - a_{\tau(k)})_{k \in \mathbb{N}}$ belongs to $\mathcal{N}$.

---

# 10.3 Fundamental Properties of the Continuum

We now have *two* rigorous constructions of the real numbers inside $\mathsf{ZFC}$: Dedekind cuts $\mathbb{R}_D$ and Cauchy sequence classes $\mathbb{R}_C$. From this point forward, rather than tying our proofs to the internal machinery of cuts or sequences, we work **axiomatically** from the defining properties of a **complete ordered field**. Every theorem we prove in this section therefore holds simultaneously for $\mathbb{R}_D$, for $\mathbb{R}_C$, and—as we shall prove in Section 10.5—for *every* model of the real continuum.

## The Complete Ordered Field Axioms and the Archimedean Property

> [!abstract] Definition: Complete Ordered Field
> An ordered field $(\mathbb{R}, +, \cdot, 0, 1, <)$ is called a **complete ordered field** (or **Dedekind-complete ordered field**) if it satisfies the **Least Upper Bound Property (LUB)**: every nonempty subset $S \subseteq \mathbb{R}$ that is bounded above in $\mathbb{R}$ possesses a least upper bound (supremum) $\sup S \in \mathbb{R}$.

Recall from Chapter 9 that every ordered field has characteristic $0$ and therefore contains canonical embedded copies $\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{R}$; throughout this section we identify $\mathbb{N}, \mathbb{Z}, \mathbb{Q}$ with their canonical images inside $\mathbb{R}$.

Two elementary tools make the Least Upper Bound Property effortless to wield in practice: the dual **Greatest Lower Bound Property** and the **$\varepsilon$-characterization** of suprema and infima.

> [!theorem] Proposition 10.3.1 (Greatest Lower Bound Property and $\varepsilon$-Characterization)
> Let $(\mathbb{R}, +, \cdot, <)$ be a complete ordered field.
> 1. **Greatest Lower Bound Property (GLB):** Every nonempty subset $S \subseteq \mathbb{R}$ that is bounded below has a greatest lower bound (infimum) $\inf S \in \mathbb{R}$, given by $\inf S = -\sup(-S)$, where $-S := \{-s \mid s \in S\}$.
> 2. **$\varepsilon$-Characterization of Suprema:** Let $S \subseteq \mathbb{R}$ be nonempty and bounded above, and let $u \in \mathbb{R}$. Then $u = \sup S$ if and only if:
>    - (i) $s \le u$ for all $s \in S$, and
>    - (ii) for every $\varepsilon > 0$ in $\mathbb{R}$, there exists $s \in S$ such that $u - \varepsilon < s$.
> 3. **$\varepsilon$-Characterization of Infima:** Let $S \subseteq \mathbb{R}$ be nonempty and bounded below, and let $\ell \in \mathbb{R}$. Then $\ell = \inf S$ if and only if:
>    - (i) $\ell \le s$ for all $s \in S$, and
>    - (ii) for every $\varepsilon > 0$ in $\mathbb{R}$, there exists $s \in S$ such that $s < \ell + \varepsilon$.

**Proof:**
For (1), if $m$ is a lower bound of $S$, then $-m$ is an upper bound of $-S$, which is nonempty because $S$ is nonempty. By LUB, $u := \sup(-S) \in \mathbb{R}$ exists. Setting $\ell := -u$, for every $s \in S$ we have $-s \le u$, so $\ell \le s$; thus $\ell$ is a lower bound of $S$. If $m$ is any lower bound of $S$, then $-m$ is an upper bound of $-S$, so $u \le -m$ and hence $m \le -u = \ell$. Thus $\ell = \inf S$.

For (2), suppose $u = \sup S$. Then (i) holds by definition of upper bound. For any $\varepsilon > 0$, we have $u - \varepsilon < u$, so $u - \varepsilon$ cannot be an upper bound of $S$; hence there exists $s \in S$ with $u - \varepsilon < s$, proving (ii). Conversely, suppose (i) and (ii) hold. Condition (i) says $u$ is an upper bound of $S$. If $v$ is any upper bound of $S$ with $v < u$, setting $\varepsilon := u - v > 0$ in (ii) yields $s \in S$ with $v = u - \varepsilon < s$, contradicting that $v$ is an upper bound of $S$. Hence $u \le v$ for every upper bound $v$, so $u = \sup S$. Part (3) follows identically (or by applying (2) to $-S$). $\blacksquare$

Let us put the $\varepsilon$-characterization to work on a concrete set before deducing the Archimedean Property! (Wait: notice we have not yet proved the Archimedean Property from LUB—so let us prove the Archimedean Property *first*, and then use it in our worked example!)

Look closely at the Least Upper Bound Axiom: nowhere does it explicitly mention the natural numbers $\mathbb{N}$ or forbid infinitely large elements. Could a complete ordered field contain an element $M$ strictly larger than every $n \in \mathbb{N}$? Remarkably, **no**! Completeness forces $\mathbb{N}$ to be unbounded in four lines flat!

> [!theorem] Theorem 10.3.2 (Archimedean Property of $\mathbb{R}$)
> Let $(\mathbb{R}, +, \cdot, <)$ be a complete ordered field.
> 1. $\mathbb{N}$ is not bounded above in $\mathbb{R}$: for every $x \in \mathbb{R}$, there exists $n \in \mathbb{N}$ such that $n > x$.
> 2. For every $x, y \in \mathbb{R}$ with $x > 0$, there exists $n \in \mathbb{N}$ such that $nx > y$.
> 3. For every $\varepsilon > 0$ in $\mathbb{R}$, there exists $n \in \mathbb{N}^+$ such that $\frac{1}{n} < \varepsilon$.

**Proof:**
For (1), suppose for contradiction that $\mathbb{N}$ is bounded above in $\mathbb{R}$. Since $0 \in \mathbb{N}$, $\mathbb{N}$ is nonempty, so by LUB the supremum $u := \sup \mathbb{N} \in \mathbb{R}$ exists. Because $u - 1 < u$, the number $u - 1$ is not an upper bound of $\mathbb{N}$. Hence there exists $n \in \mathbb{N}$ such that $n > u - 1$. Adding $1$ to both sides yields $n + 1 > u$ with $n + 1 \in \mathbb{N}$, contradicting that $u$ is an upper bound of $\mathbb{N}$.

For (2), given $x > 0$ and $y \in \mathbb{R}$, apply (1) to $\frac{y}{x} \in \mathbb{R}$ to obtain $n \in \mathbb{N}$ with $n > \frac{y}{x}$, and multiply by $x > 0$ to get $nx > y$. For (3), apply (1) to $\frac{1}{\varepsilon}$ to find $n \in \mathbb{N}$ with $n > \frac{1}{\varepsilon} > 0$; then $n \in \mathbb{N}^+$ and $\frac{1}{n} < \varepsilon$. $\blacksquare$

Now let us practice computing suprema and infima cleanly with Proposition 10.3.1 and Theorem 10.3.2.

> [!example] Example: Computing $\sup$ and $\inf$ via the $\varepsilon$-Characterization
> Consider the subset of $\mathbb{R}$ defined by
> $$
> A := \left\{\frac{2n - 1}{n + 1} - \frac{1}{m} \;\middle|\; m, n \in \mathbb{N}^+\right\}.
> $$
> Prove that $A$ is bounded, and determine $\sup A$ and $\inf A$ rigorously using the $\varepsilon$-characterization.

**Solution:**
Rewrite the first term cleanly by polynomial division:
$$
\frac{2n - 1}{n + 1} = \frac{2(n + 1) - 3}{n + 1} = 2 - \frac{3}{n + 1}.
$$
Thus every element of $A$ has the form
$$
a_{m, n} := 2 - \frac{3}{n + 1} - \frac{1}{m} \qquad (m, n \in \mathbb{N}^+).
$$
**Finding $\inf A$:** For all $m, n \in \mathbb{N}^+$, we have $n + 1 \ge 2$ and $m \ge 1$, so $\frac{3}{n + 1} \le \frac{3}{2}$ and $\frac{1}{m} \le 1$. Consequently,
$$
a_{m, n} = 2 - \frac{3}{n + 1} - \frac{1}{m} \ge 2 - \frac{3}{2} - 1 = -\frac{1}{2}.
$$
Thus $-\frac{1}{2}$ is a lower bound of $A$. Moreover, setting $m = 1$ and $n = 1$ gives $a_{1, 1} = 2 - \frac{3}{2} - 1 = -\frac{1}{2} \in A$. Because $-\frac{1}{2}$ is a lower bound that belongs to $A$, it is automatically the minimum—and hence the infimum—of $A$:
$$
\inf A = \min A = -\frac{1}{2}.
$$

**Finding $\sup A$:** Because $\frac{3}{n + 1} > 0$ and $\frac{1}{m} > 0$ for all $m, n \in \mathbb{N}^+$, we have $a_{m, n} < 2$ for every element of $A$. Thus $2$ is an upper bound of $A$ (note that $2 \notin A$, so $A$ has no maximum). To verify Condition (ii) of Proposition 10.3.1(2), let $\varepsilon > 0$ be arbitrary. By the Archimedean Property (Theorem 10.3.2(3)), there exist $n, m \in \mathbb{N}^+$ such that
$$
\frac{1}{n} < \frac{\varepsilon}{6} \qquad \text{and} \qquad \frac{1}{m} < \frac{\varepsilon}{2}.
$$
Then $\frac{3}{n + 1} < \frac{3}{n} < \frac{\varepsilon}{2}$, and therefore
$$
a_{m, n} = 2 - \frac{3}{n + 1} - \frac{1}{m} > 2 - \frac{\varepsilon}{2} - \frac{\varepsilon}{2} = 2 - \varepsilon.
$$
By the $\varepsilon$-characterization, $\sup A = 2$. $\blacksquare$

Another immediate dividend of the Archimedean Property (combined with Well-Ordering of $\mathbb{N}$) is that every real number sits inside a unique unit interval $[m, m + 1)$ between consecutive integers.

> [!theorem] Corollary 10.3.3 (Existence and Uniqueness of the Floor Function)
> For every $x \in \mathbb{R}$, there exists a unique integer $m \in \mathbb{Z}$, denoted $\lfloor x \rfloor$, such that
> $$
> m \le x < m + 1.
> $$

**Proof:**
*Uniqueness:* If $m, m' \in \mathbb{Z}$ both satisfy $m \le x < m + 1$ and $m' \le x < m' + 1$, then $m < m' + 1$ and $m' < m + 1$, so $|m - m'| < 1$. Because $m - m' \in \mathbb{Z}$, this forces $m = m'$.

*Existence:* By the Archimedean Property, pick $k \in \mathbb{N}$ such that $k > -x$, so $x + k > 0$. By the Archimedean Property again, the set $E := \{n \in \mathbb{N} \mid n > x + k\}$ is nonempty. By the Well-Ordering Principle on $\mathbb{N}$, $E$ has a least element $n_0 \in \mathbb{N}$. Since $0 < x + k$, we have $0 \notin E$, so $n_0 \ge 1$ and $n_0 - 1 \in \mathbb{N} \setminus E$, meaning $n_0 - 1 \le x + k < n_0$. Subtracting $k$ and setting $m := n_0 - 1 - k \in \mathbb{Z}$ gives $m \le x < m + 1$. $\blacksquare$

## Density of $\mathbb{Q}$, Positive $n$-th Roots, and Density of Irrationals

Now let us prove three foundational facts about the fine structure of $\mathbb{R}$: rational numbers sit arbitrarily close to every real number; every positive real number has a unique positive $n$-th root; and irrational numbers are likewise densely woven throughout the real line.

> [!theorem] Theorem 10.3.4 (Density of $\mathbb{Q}$ in $\mathbb{R}$)
> For any real numbers $x, y \in \mathbb{R}$ with $x < y$, there exists a rational number $q \in \mathbb{Q}$ such that $x < q < y$.

**Proof:**
Since $y - x > 0$, the Archimedean Property (Theorem 10.3.2(3)) yields a positive integer $n \in \mathbb{N}^+$ such that $\frac{1}{n} < y - x$, i.e., $nx + 1 < ny$. By Corollary 10.3.3, let $m := \lfloor nx \rfloor + 1 \in \mathbb{Z}$. Then $\lfloor nx \rfloor \le nx < \lfloor nx \rfloor + 1 = m$, and also $m = \lfloor nx \rfloor + 1 \le nx + 1 < ny$. Combining these inequalities gives
$$
nx < m < ny.
$$
Dividing by $n > 0$ yields $x < \frac{m}{n} < y$, with $q := \frac{m}{n} \in \mathbb{Q}$. $\blacksquare$

In Chapter 9, we proved that no rational number squares to $2$; in Section 10.1, we constructed a Dedekind cut squaring to $2$. Now we prove from the complete ordered field axioms alone that *every* positive real number has a unique positive $n$-th root for *every* $n \in \mathbb{N}^+$.

> [!theorem] Theorem 10.3.5 (Existence and Uniqueness of Positive $n$-th Roots)
> For every real number $a > 0$ and every positive integer $n \in \mathbb{N}^+$, there exists a unique real number $x > 0$ such that $x^n = a$. We denote this unique positive root by $a^{1/n}$ or $\sqrt[n]{a}$.

**Proof:**
*Uniqueness:* An easy induction on $n \in \mathbb{N}^+$ shows that $0 < u < v \implies u^n < v^n$. Hence $x \mapsto x^n$ is strictly increasing on $(0, \infty)$, so at most one $x > 0$ can satisfy $x^n = a$.

*Existence:* Consider the set
$$
S := \{t \in \mathbb{R} \mid t \ge 0 \text{ and } t^n < a\}.
$$
First, $0 \in S$ (since $0^n = 0 < a$ for $n \ge 1$), so $S \neq \emptyset$. Second, we claim $1 + a$ is an upper bound of $S$: if $t > 1 + a$, then $t > 1$ and $t > a$, so $t^n \ge t > a$ (by induction on $n \ge 1$), whence $t \notin S$. By the Least Upper Bound Property, $x := \sup S \in \mathbb{R}$ exists.

To see that $x > 0$, observe that $t_0 := \frac{a}{1 + a}$ satisfies $0 < t_0 < 1$, so $t_0^n \le t_0 = \frac{a}{1 + a} < a$. Thus $t_0 \in S$, giving $x \ge t_0 > 0$.

Before testing $x^n$ against $a$, note a clean algebraic inequality valid for all real numbers $0 < u < v$ and all $n \in \mathbb{N}^+$:
$$
v^n - u^n = (v - u)\sum_{k=0}^{n-1} v^{n-1-k} u^k \le (v - u)\sum_{k=0}^{n-1} v^{n-1} = n v^{n-1}(v - u).
$$
We now eliminate the possibilities $x^n < a$ and $x^n > a$:
- **Case 1 ($x^n < a$):** Choose $\delta \in \mathbb{R}$ with
  $$
  0 < \delta < \min\!\left(1,\; \frac{a - x^n}{n(x + 1)^{n-1}}\right),
  $$
  for instance half of that minimum. Setting $u = x$ and $v = x + \delta$ (so $0 < u < v < x + 1$), the algebraic inequality yields
  $$
  (x + \delta)^n - x^n \le n(x + \delta)^{n-1}\delta \le n(x + 1)^{n-1}\delta < a - x^n.
  $$
  Therefore $(x + \delta)^n < a$, meaning $x + \delta \in S$, contradicting $x = \sup S$.
- **Case 2 ($x^n > a$):** Choose $\delta \in \mathbb{R}$ with
  $$
  0 < \delta < \min\!\left(x,\; \frac{x^n - a}{n x^{n-1}}\right).
  $$
  Setting $u = x - \delta$ and $v = x$ (so $0 < u < v = x$), the same inequality yields
  $$
  x^n - (x - \delta)^n \le n x^{n-1}\delta < x^n - a,
  $$
  which rearranges to $(x - \delta)^n > a$. For every $t \ge x - \delta$, we then have $t^n \ge (x - \delta)^n > a$, so $t \notin S$. Hence $x - \delta$ is an upper bound of $S$ strictly less than $x = \sup S$, a contradiction.

By trichotomy, $x^n = a$. $\blacksquare$

In particular, taking $a = 2$ and $n = 2$ yields $\sqrt{2} \in \mathbb{R}$. Since no rational number squares to $2$ (Chapter 9), we have $\sqrt{2} \in \mathbb{R} \setminus \mathbb{Q}$. That single irrational number immediately forces irrationals into *every* open interval!

> [!theorem] Corollary 10.3.6 (Density of Irrationals in $\mathbb{R}$)
> For any real numbers $x, y \in \mathbb{R}$ with $x < y$, there exists an irrational number $z \in \mathbb{R} \setminus \mathbb{Q}$ such that $x < z < y$.

**Proof:**
Since $x - \sqrt{2} < y - \sqrt{2}$, Theorem 10.3.4 produces a rational number $q \in \mathbb{Q}$ such that
$$
x - \sqrt{2} < q < y - \sqrt{2}.
$$
Adding $\sqrt{2}$ yields $x < q + \sqrt{2} < y$. Set $z := q + \sqrt{2}$. Could $z$ be rational? If $z \in \mathbb{Q}$, then $\sqrt{2} = z - q$ would be a difference of rationals and hence rational, a contradiction! Thus $z \in \mathbb{R} \setminus \mathbb{Q}$. $\blacksquare$

## Base-$b$ and Decimal Representations

Every schoolchild learns that real numbers can be written as infinite decimals, and most have puzzled over the notorious identity $0.999\dots = 1$. Now that we possess the complete ordered field $\mathbb{R}$, we can place base-$b$ expansions (for any integer base $b \ge 2$, including binary $b = 2$, ternary $b = 3$, and decimal $b = 10$) on a completely rigorous foundation—and characterize *precisely* when a real number has two expansions!

First recall two tiny elementary facts valid in $\mathbb{R}$:
- **Bernoulli's Inequality:** For any real $h \ge 0$ and any $N \in \mathbb{N}$, $(1 + h)^N \ge 1 + Nh$ (immediate induction: $(1 + h)^{N+1} \ge (1 + Nh)(1 + h) = 1 + (N + 1)h + Nh^2 \ge 1 + (N + 1)h$). Taking $h = b - 1 \ge 1$ shows $b^N \ge 1 + N(b - 1) > N$ for all $N \in \mathbb{N}$, so for every $\varepsilon > 0$ there exists $N \in \mathbb{N}^+$ with $b^{-N} < \varepsilon$.
- **Finite Geometric Sum:** For any integer $b \ge 2$ and any $N \in \mathbb{N}^+$,
  $$
  \sum_{k=1}^{N} \frac{b - 1}{b^k} = 1 - \frac{1}{b^N},
  $$
  verified by telescoping: $(b - 1)\sum_{k=1}^N b^{-k} = \sum_{k=1}^N (b^{-(k-1)} - b^{-k}) = 1 - b^{-N}$.

Now let $(d_k)_{k \in \mathbb{N}^+}$ be any sequence of **base-$b$ digits**, i.e., $d_k \in \{0, 1, \dots, b - 1\}$ for every $k \ge 1$. For each $N \in \mathbb{N}^+$, the $N$-th partial sum $s_N := \sum_{k=1}^N d_k b^{-k}$ satisfies
$$
0 \le s_N \le \sum_{k=1}^N \frac{b - 1}{b^k} = 1 - \frac{1}{b^N} < 1.
$$
By the Least Upper Bound Property, the set $\{s_N \mid N \in \mathbb{N}^+\}$ has a supremum in $[0, 1]$, which we define to be the value of the **infinite base-$b$ expansion**:
$$
\sum_{k=1}^{\infty} \frac{d_k}{b^k} := \sup \left\{\sum_{k=1}^{N} \frac{d_k}{b^k} \;\middle|\; N \in \mathbb{N}^+\right\} \in [0, 1].
$$
(For an arbitrary real $x \in \mathbb{R}$, writing $x = \lfloor x \rfloor + (x - \lfloor x \rfloor)$ reduces base-$b$ representation immediately to the fractional part $x - \lfloor x \rfloor \in [0, 1)$.) Notice also that for any fixed prefix $m \ge 1$, factoring out the constant prefix $c = \sum_{k=1}^m d_k b^{-k}$ gives
$$
\sum_{k=1}^{\infty} \frac{d_k}{b^k} = \sum_{k=1}^{m} \frac{d_k}{b^k} + \sup\left\{\sum_{k=m+1}^{N} \frac{d_k}{b^k} \;\middle|\; N > m\right\} =: \sum_{k=1}^{m} \frac{d_k}{b^k} + \sum_{k=m+1}^{\infty} \frac{d_k}{b^k},
$$
because adding a constant $c$ shifts the supremum of any bounded-above set by $c$! In particular, for all trailing $(b - 1)$'s starting after position $m$,
$$
\sum_{k=m+1}^{\infty} \frac{b - 1}{b^k} = \sup_{N > m} \left(\frac{1}{b^m} - \frac{1}{b^N}\right) = \frac{1}{b^m},
$$
by the $\varepsilon$-characterization since $b^{-N}$ becomes arbitrarily small! Setting $m = 0$ and $b = 10$ proves rigorously:
$$
0.999\dots = \sum_{k=1}^{\infty} \frac{9}{10^k} = \sup_{N \ge 1} \left(1 - \frac{1}{10^N}\right) = 1.
$$
There is no mystery and no "infinitesimal gap" between $0.999\dots$ and $1$: by definition, $0.999\dots$ *is* the least upper bound of $\{0.9, 0.99, 0.999, \dots\}$, and that least upper bound is $1$!

> [!theorem] Theorem 10.3.7 (Existence and Exact Non-Uniqueness of Base-$b$ Expansions)
> Fix an integer base $b \ge 2$.
> 1. **Existence:** Every $x \in [0, 1]$ can be written as $x = \sum_{k=1}^\infty d_k b^{-k}$ for some digit sequence $(d_k)_{k \ge 1} \in \{0, 1, \dots, b - 1\}^{\mathbb{N}^+}$. Moreover, every $x \in [0, 1)$ admits a base-$b$ expansion that does **not** end in an infinite tail of $(b - 1)$'s.
> 2. **Exact Non-Uniqueness:** Two distinct digit sequences $(d_k) \neq (e_k)$ in $\{0, 1, \dots, b - 1\}^{\mathbb{N}^+}$ represent the same real number $x \in [0, 1]$ if and only if there exists an index $m \ge 1$ such that $d_k = e_k$ for all $k < m$, and (up to swapping the two sequences):
>    $$
>    e_m = d_m + 1, \qquad d_k = b - 1 \text{ for all } k > m, \qquad \text{and} \qquad e_k = 0 \text{ for all } k > m.
>    $$
>    Consequently, $x \in [0, 1]$ has more than one base-$b$ expansion if and only if $x$ is a **nonzero $b$-adic rational** in $(0, 1)$, i.e., $x = \frac{p}{b^m}$ for some $m \in \mathbb{N}^+$ and $p \in \{1, \dots, b^m - 1\}$ (in which case it has exactly two expansions). In particular, every $x \in [0, 1)$ has a **unique** base-$b$ expansion not ending in all $(b - 1)$'s.

**Proof:**
**(1) Existence:** For $x = 1$, taking $d_k = b - 1$ for all $k \ge 1$ gives $\sum_{k=1}^\infty (b - 1)b^{-k} = 1$. Now let $x \in [0, 1)$. Define sequences $(r_k)_{k \in \mathbb{N}}$ in $[0, 1)$ and $(d_k)_{k \in \mathbb{N}^+}$ in $\{0, 1, \dots, b - 1\}$ recursively: set $r_0 := x$, and given $r_{k-1} \in [0, 1)$, define
$$
d_k := \lfloor b r_{k-1} \rfloor \qquad \text{and} \qquad r_k := b r_{k-1} - d_k.
$$
Since $0 \le r_{k-1} < 1$, we have $0 \le b r_{k-1} < b$, so $d_k \in \{0, 1, \dots, b - 1\}$ and $r_k \in [0, 1)$ by Corollary 10.3.3. A straightforward induction on $N \in \mathbb{N}^+$ verifies
$$
x = \sum_{k=1}^{N} \frac{d_k}{b^k} + \frac{r_N}{b^N}.
$$
Indeed, for $N = 1$, $x = r_0 = \frac{d_1 + r_1}{b}$; assuming the identity for $N$, substituting $r_N = \frac{d_{N+1} + r_{N+1}}{b}$ yields the identity for $N + 1$.

Because $0 \le r_N < 1$, we have for every $N \in \mathbb{N}^+$:
$$
\sum_{k=1}^{N} \frac{d_k}{b^k} \le x < \sum_{k=1}^{N} \frac{d_k}{b^k} + \frac{1}{b^N}.
$$
Thus $x$ is an upper bound of the partial sums $s_N = \sum_{k=1}^N d_k b^{-k}$. Given any $\varepsilon > 0$, choose $N \in \mathbb{N}^+$ with $b^{-N} < \varepsilon$; then $s_N > x - b^{-N} > x - \varepsilon$. By the $\varepsilon$-characterization (Proposition 10.3.1(2)), $x = \sum_{k=1}^\infty d_k b^{-k}$.

Moreover, this recursive ("greedy") sequence never ends in all $(b - 1)$'s: suppose for contradiction there exists $M \ge 0$ such that $d_k = b - 1$ for all $k > M$. From $x = \sum_{k=1}^M d_k b^{-k} + r_M b^{-M}$ and $x = \sum_{k=1}^M d_k b^{-k} + \sum_{k=M+1}^\infty (b - 1)b^{-k} = \sum_{k=1}^M d_k b^{-k} + b^{-M}$, cancelling gives $r_M b^{-M} = b^{-M}$, so $r_M = 1$, contradicting $r_M \in [0, 1)$!

**(2) Exact Non-Uniqueness:** The "if" direction is immediate from $\sum_{k=m+1}^\infty (b - 1)b^{-k} = b^{-m}$. For the "only if" direction, suppose $(d_k) \neq (e_k)$ represent the same number $x \in [0, 1]$. Let $m \ge 1$ be the least index where $d_m \neq e_m$; without loss of generality, assume $d_m < e_m$, so $e_m \ge d_m + 1$. Subtracting the identical first $m - 1$ terms from both expansions gives
$$
\frac{d_m}{b^m} + \sum_{k=m+1}^{\infty} \frac{d_k}{b^k} = \frac{e_m}{b^m} + \sum_{k=m+1}^{\infty} \frac{e_k}{b^k}.
$$
Now chain the obvious upper and lower bounds on the two tails:
$$
\frac{d_m}{b^m} + \sum_{k=m+1}^{\infty} \frac{d_k}{b^k} \le \frac{d_m}{b^m} + \sum_{k=m+1}^{\infty} \frac{b - 1}{b^k} = \frac{d_m + 1}{b^m} \le \frac{e_m}{b^m} \le \frac{e_m}{b^m} + \sum_{k=m+1}^{\infty} \frac{e_k}{b^k}.
$$
Because the leftmost and rightmost expressions are equal, **every inequality in this chain must be an equality!**
- From $\frac{d_m + 1}{b^m} = \frac{e_m}{b^m}$, we get $e_m = d_m + 1$.
- From $\sum_{k=m+1}^\infty d_k b^{-k} = b^{-m}$, we must have $d_k = b - 1$ for all $k > m$: if $d_j \le b - 2$ for some $j > m$, then every partial sum past $j$ would be at most $b^{-m} - b^{-j}$, making the supremum strictly less than $b^{-m}$.
- From $\sum_{k=m+1}^\infty e_k b^{-k} = 0$, we must have $e_k = 0$ for all $k > m$: if $e_j \ge 1$ for some $j > m$, the tail supremum would be at least $b^{-j} > 0$.

Thus $x = \sum_{k=1}^m e_k b^{-k} = \frac{p}{b^m}$ with $1 \le p \le b^m - 1$ (since $e_m = d_m + 1 \ge 1$ forces $p \ge 1$, and $d_m \le b - 2$ ensures $x < 1$). This characterizes non-uniqueness completely. $\blacksquare$

## Uncountability of $\mathbb{R}$ and the Cardinality of the Continuum

In Chapter 6, we saw that $\mathbb{N}$, $\mathbb{Z}$, and $\mathbb{Q}$ all share the smallest infinite cardinality $\aleph_0$, while Cantor's Theorem showed $|\mathcal{P}(\omega)| = 2^{\aleph_0} = \mathfrak{c} > \aleph_0$. Where does the real continuum $\mathbb{R}$ sit in this hierarchy? We now give **two** classic, completely independent proofs that $\mathbb{R}$ is uncountable—Cantor's famous 1891 diagonal argument (using Theorem 10.3.7 carefully to dodge the $0.999\dots$ ambiguity!) and Cantor's original 1874 nested-intervals proof (which needs *no* decimal expansions at all!)—and then prove via Cantor–Schröder–Bernstein that $|\mathbb{R}| = \mathfrak{c}$.

> [!theorem] Theorem 10.3.8 (Uncountability of $\mathbb{R}$)
> The set $\mathbb{R}$ of real numbers (and likewise the interval $[0, 1)$) is uncountable.

**Proof 1 (Cantor's 1891 Diagonal Argument):**
Suppose for contradiction that $[0, 1)$ is countable (if $\mathbb{R}$ were countable, its subset $[0, 1)$ would be countable as well). Because $[0, 1)$ is infinite, there exists a surjection $n \mapsto x_n$ from $\mathbb{N}^+$ onto $[0, 1)$. By Theorem 10.3.7, for each $n \in \mathbb{N}^+$, write $x_n$ in its unique canonical base-$10$ expansion (not ending in all $9$'s):
$$
x_n = \sum_{k=1}^{\infty} \frac{d_{n, k}}{10^k}, \qquad d_{n, k} \in \{0, 1, \dots, 9\}.
$$
Now define a new digit sequence $(e_k)_{k \in \mathbb{N}^+}$ by modifying the diagonal digits $d_{k, k}$ using only the digits $3$ and $7$:
$$
e_k :=
\begin{cases}
3 & \text{if } d_{k, k} \neq 3, \\
7 & \text{if } d_{k, k} = 3,
\end{cases}
$$
and set
$$
y := \sum_{k=1}^{\infty} \frac{e_k}{10^k}.
$$
Clearly $0 < y < 1$, so $y \in [0, 1)$. Notice the crucial safeguard built into choosing $e_k \in \{3, 7\}$: the sequence $(e_k)$ contains *neither* trailing $9$'s *nor* trailing $0$'s! By Theorem 10.3.7(2), $y$ has a **strictly unique** decimal expansion, namely $(e_k)$ itself. Yet for every $n \in \mathbb{N}^+$, the $n$-th digit of $y$ satisfies $e_n \neq d_{n, n}$, so the expansions of $y$ and $x_n$ differ at position $n$; by strict uniqueness of the expansion of $y$, we have $y \neq x_n$ for every $n \in \mathbb{N}^+$. This contradicts the surjectivity of $n \mapsto x_n$. Thus $[0, 1)$—and hence $\mathbb{R}$—is uncountable.

**Proof 2 (Cantor's Original 1874 Nested Intervals Proof):**
Suppose for contradiction that $\mathbb{R}$ is countable, enumerated as a sequence $(x_n)_{n \in \mathbb{N}}$. We construct inductively a nested sequence of closed bounded intervals $[a_n, b_n]$ with $a_n < b_n$ such that $x_n \notin [a_n, b_n]$ for every $n \in \mathbb{N}$:
- For $n = 0$, set $a_0 := x_0 + 1$ and $b_0 := x_0 + 2$, so $a_0 < b_0$ and $x_0 \notin [a_0, b_0]$.
- Given $[a_n, b_n]$ with $a_n < b_n$, let $L_n := \frac{b_n - a_n}{3} > 0$, and consider the two disjoint closed subintervals
  $$
  I_n^{(1)} := [a_n,\; a_n + L_n] \qquad \text{and} \qquad I_n^{(3)} := [b_n - L_n,\; b_n].
  $$
  Because $a_n + L_n < b_n - L_n$, these two subintervals are disjoint, so the point $x_{n+1}$ cannot belong to both! Define $[a_{n+1}, b_{n+1}] := I_n^{(1)}$ if $x_{n+1} \notin I_n^{(1)}$, and $[a_{n+1}, b_{n+1}] := I_n^{(3)}$ otherwise.

By construction, for all $n \in \mathbb{N}$ we have $a_n \le a_{n+1} < b_{n+1} \le b_n$ and $x_n \notin [a_n, b_n]$. Now examine the nonempty set of left endpoints $A := \{a_n \mid n \in \mathbb{N}\}$. We claim that **every** right endpoint $b_k$ ($k \in \mathbb{N}$) is an upper bound of $A$: indeed, for any $n, k \in \mathbb{N}$, setting $m := \max(n, k)$ gives
$$
a_n \le a_m < b_m \le b_k.
$$
In particular, $A$ is bounded above (by $b_0$), so by the Least Upper Bound Property, $c := \sup A \in \mathbb{R}$ exists. For every $k \in \mathbb{N}$, we have $a_k \le c$ (because $c$ is an upper bound of $A$) and $c \le b_k$ (because $b_k$ is an upper bound of $A$ while $c$ is the *least* upper bound). Thus $c \in [a_k, b_k]$ for every $k \in \mathbb{N}$. Since $x_k \notin [a_k, b_k]$, we obtain $c \neq x_k$ for every $k \in \mathbb{N}$, contradicting that $(x_n)$ enumerates $\mathbb{R}$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 10.3 - Escaping a Proposed Enumeration by Nested Intervals
> *The animation divides $[a_n,b_n]$ into thirds and keeps the left closed third unless it contains $x_{n+1}$, in which case it keeps the right one. Each zoom shows how the next interval excludes one more listed point while retaining $c=\sup\{a_n\mid n\in\mathbb{N}\}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch10 - The Real Numbers/fig_10_3_nested_thirds/fig_10_3_nested_thirds.webm`

Both proofs are masterpieces: Proof 1 reveals the deep combinatorial kinship between $\mathbb{R}$ and infinite digit sequences, while Proof 2 shows that uncountability flows straight from the Least Upper Bound Property with zero base-$b$ machinery!

Now let us pin down the *exact* cardinality of $\mathbb{R}$ using the Cantor–Schröder–Bernstein Theorem (Chapter 6).

> [!theorem] Theorem 10.3.9 (Cardinality of the Continuum)
> The real numbers are equinumerous with the power set of $\omega$:
> $$
> |\mathbb{R}| = |\mathcal{P}(\omega)| = 2^{\aleph_0} = \mathfrak{c}.
> $$

**Proof:**
We construct injections in both directions and invoke Cantor–Schröder–Bernstein.

**($\mathcal{P}(\omega) \preceq \mathbb{R}$):** Define $f: \mathcal{P}(\omega) \to \mathbb{R}$ by assigning to each subset $A \subseteq \omega$ a ternary (base-$3$) expansion using only the digits $0$ and $2$:
$$
f(A) := \sum_{k=0}^{\infty} \frac{2 \cdot \mathbf{1}_A(k)}{3^{k + 1}} \in [0, 1],
$$
where $\mathbf{1}_A(k) = 1$ if $k \in A$ and $0$ if $k \notin A$. Suppose $A \neq B$ in $\mathcal{P}(\omega)$. Then their digit sequences $(d_j)_{j \ge 1}$ and $(e_j)_{j \ge 1}$ in base $3$ differ at some least index $m \ge 1$. Because every digit belongs to $\{0, 2\}$, we have $|e_m - d_m| = 2 \neq 1$. By the exact non-uniqueness criterion of Theorem 10.3.7(2)—which requires $|e_m - d_m| = 1$ at the first differing position—it is impossible for $f(A)$ and $f(B)$ to be equal! Hence $f$ is injective.

**($\mathbb{R} \preceq \mathcal{P}(\omega)$):** Define $g: \mathbb{R} \to \mathcal{P}(\mathbb{Q})$ by mapping each real number to its rational lower cut:
$$
g(x) := \{q \in \mathbb{Q} \mid q < x\}.
$$
If $x, y \in \mathbb{R}$ with $x < y$, Theorem 10.3.4 (Density of $\mathbb{Q}$) yields a rational $q \in \mathbb{Q}$ with $x < q < y$, so $q \in g(y) \setminus g(x)$ and therefore $g(x) \neq g(y)$. Thus $g$ is injective. Since $\mathbb{Q} \sim \omega$ (Chapters 6 and 9), we have $\mathcal{P}(\mathbb{Q}) \sim \mathcal{P}(\omega)$, whence $\mathbb{R} \preceq \mathcal{P}(\omega)$.

By the Cantor–Schröder–Bernstein Theorem, $\mathbb{R} \sim \mathcal{P}(\omega)$, so $|\mathbb{R}| = 2^{\aleph_0} = \mathfrak{c}$. $\blacksquare$

Look how clean that second injection $g(x) = \{q \in \mathbb{Q} \mid q < x\}$ is—it works axiomatically in *any* complete ordered field! Let us finish this section with a classic cardinality showcase comparing open intervals, closed intervals, the full real line, and the set of irrationals—using pure algebra rather than transcendental functions like $\tan$ or $\ln$.

> [!example] Example: Equinumerosity of $(0, 1)$, $[0, 1]$, $\mathbb{R}$, and $\mathbb{R} \setminus \mathbb{Q}$
> Prove without using calculus or trigonometric functions that
> $$
> |(0, 1)| = |[0, 1]| = |\mathbb{R}| = |\mathbb{R} \setminus \mathbb{Q}| = \mathfrak{c}.
> $$

**Solution:**
**Step 1 ($|(0, 1)| = |[0, 1]| = |\mathbb{R}| = \mathfrak{c}$):** Define $f: (0, 1) \to \mathbb{R}$ by
$$
f(x) := \frac{1}{1 - x} - \frac{1}{x} = \frac{2x - 1}{x(1 - x)}.
$$
We verify that $f$ is a bijection.
- *Injectivity:* If $0 < x < y < 1$, then $0 < 1 - y < 1 - x$, so $\frac{1}{1 - x} < \frac{1}{1 - y}$, while $\frac{1}{x} > \frac{1}{y}$ implies $-\frac{1}{x} < -\frac{1}{y}$. Adding these two strict inequalities gives $f(x) < f(y)$. Thus $f$ is strictly increasing and hence injective.
- *Surjectivity:* Let $y \in \mathbb{R}$. If $y = 0$, then $f(\frac{1}{2}) = 0$. Suppose next that $y > 0$. By Theorem 10.3.5, $\sqrt{y^2 + 4} > 0$ exists in $\mathbb{R}$. Consider
  $$
  x := \frac{y - 2 + \sqrt{y^2 + 4}}{2y}.
  $$
  Because $y > 0$, we have $(2 - y)^2 = y^2 - 4y + 4 < y^2 + 4 < y^2 + 4y + 4 = (y + 2)^2$, and taking positive square roots yields $2 - y < \sqrt{y^2 + 4} < y + 2$. Adding $y - 2$ throughout gives
  $$
  0 < y - 2 + \sqrt{y^2 + 4} < 2y,
  $$
  so $x \in (0, 1)$. Moreover, $x$ satisfies the quadratic equation $y x^2 + (2 - y)x - 1 = 0$, which rearranges to $2x - 1 = y x(1 - x)$, i.e., $f(x) = y$! Finally, if $y < 0$, then $-y > 0$, so there exists $x_0 \in (0, 1)$ with $f(x_0) = -y$; noting the symmetry $f(1 - t) = -f(t)$, we get $1 - x_0 \in (0, 1)$ with $f(1 - x_0) = -f(x_0) = y$.

Thus $f: (0, 1) \to \mathbb{R}$ is an explicit bijection, so $|(0, 1)| = |\mathbb{R}| = \mathfrak{c}$. Since $(0, 1) \subseteq [0, 1] \subseteq \mathbb{R}$, Cantor–Schröder–Bernstein immediately gives $|[0, 1]| = \mathfrak{c}$ as well.

**Step 2 ($|\mathbb{R} \setminus \mathbb{Q}| = \mathfrak{c}$):** We construct an explicit bijection $h: \mathbb{R} \to \mathbb{R} \setminus \mathbb{Q}$ using a Hilbert-hotel shift! Because $\mathbb{Q}$ is countably infinite, fix a bijection $n \mapsto q_n$ from $\mathbb{N}$ onto $\mathbb{Q}$. Let $T := \{n + \sqrt{2} \mid n \in \mathbb{N}\}$. Every element of $T$ is irrational, so $\mathbb{Q} \cap T = \emptyset$. Define $h: \mathbb{R} \to \mathbb{R} \setminus \mathbb{Q}$ by
$$
h(x) :=
\begin{cases}
2n + \sqrt{2} & \text{if } x = q_n \in \mathbb{Q}, \\
(2n + 1) + \sqrt{2} & \text{if } x = n + \sqrt{2} \in T, \\
x & \text{if } x \in \mathbb{R} \setminus (\mathbb{Q} \cup T).
\end{cases}
$$
Since $\mathbb{Q}$, $T$, and $\mathbb{R} \setminus (\mathbb{Q} \cup T)$ partition $\mathbb{R}$, the map $h$ is well-defined. Its restrictions send $\mathbb{Q}$ bijectively onto $\{2n + \sqrt{2} \mid n \in \mathbb{N}\}$, send $T$ bijectively onto $\{(2n + 1) + \sqrt{2} \mid n \in \mathbb{N}\}$, and fix every element of $\mathbb{R} \setminus (\mathbb{Q} \cup T)$ pointwise. Because these three images partition $\mathbb{R} \setminus \mathbb{Q}$, $h$ is a bijection from $\mathbb{R}$ onto $\mathbb{R} \setminus \mathbb{Q}$! Hence $|\mathbb{R} \setminus \mathbb{Q}| = |\mathbb{R}| = \mathfrak{c}$. $\blacksquare$

## 10.3 Exercises

### Problem 10.3.1: Supremum Arithmetic for Sums and Products

> [!abstract] Problem Statement
> Let $A, B \subseteq \mathbb{R}$ be nonempty subsets that are bounded above.
> 1. Define $A + B := \{a + b \mid a \in A,\; b \in B\}$. Prove that $A + B$ is bounded above and that $\sup(A + B) = \sup A + \sup B$.
> 2. Now assume further that $A, B \subseteq (0, \infty)$, and define $A \cdot B := \{ab \mid a \in A,\; b \in B\}$. Prove that $A \cdot B$ is bounded above and that $\sup(A \cdot B) = (\sup A)(\sup B)$.
> 3. Show by explicit counterexample that the identity $\sup(A \cdot B) = (\sup A)(\sup B)$ can fail if $A$ and $B$ are permitted to contain negative numbers.

### Problem 10.3.2: Constructing Real Exponents $a^x$ via Suprema

> [!abstract] Problem Statement
> Fix a real number $a > 1$.
> 1. For any rational number $r = \frac{p}{q}$ ($p \in \mathbb{Z}$, $q \in \mathbb{N}^+$), define $a^r := (a^{1/q})^p$ (where $a^{1/q}$ is the positive $q$-th root from Theorem 10.3.5). Prove that $a^r$ is well-defined (independent of the fraction representation of $r$), that $a^{r + s} = a^r a^s$ for all $r, s \in \mathbb{Q}$, and that $r < s \implies a^r < a^s$.
> 2. For any real number $x \in \mathbb{R}$, define
>    $$
>    a^x := \sup\{a^r \mid r \in \mathbb{Q},\; r \le x\}.
>    $$
>    Prove that the set $\{a^r \mid r \in \mathbb{Q},\; r \le x\}$ is nonempty and bounded above (so $a^x \in (0, \infty)$ is well-defined), that this definition agrees with $a^r$ when $x = r \in \mathbb{Q}$, and that $a^{x + y} = a^x \cdot a^y$ for all $x, y \in \mathbb{R}$.

### Problem 10.3.3: Rationality and Eventually Periodic Base-$b$ Expansions

> [!abstract] Problem Statement
> Fix an integer base $b \ge 2$. A digit sequence $(d_k)_{k \in \mathbb{N}^+} \in \{0, 1, \dots, b - 1\}^{\mathbb{N}^+}$ is called **eventually periodic** if there exist $M \in \mathbb{N}$ and $p \in \mathbb{N}^+$ such that $d_{k + p} = d_k$ for all $k > M$. Prove that a real number $x \in [0, 1)$ is rational if and only if its canonical (non-terminating-in-$(b - 1)$'s) base-$b$ expansion is eventually periodic.

### Problem 10.3.4: Equinumerosity of the Plane and the Line

> [!abstract] Problem Statement
> Using base-$10$ expansions (Theorem 10.3.7) and the Cantor–Schröder–Bernstein Theorem, prove that $|\mathbb{R}^2| = |\mathbb{R}| = \mathfrak{c}$ by constructing explicit injections $(0, 1) \hookrightarrow (0, 1)^2$ and $(0, 1)^2 \hookrightarrow (0, 1)$ via interleaved decimal digits. Pay careful attention to the non-uniqueness of terminating decimals when proving injectivity of your interleaving map! (Compare your direct construction with Hessenberg's Theorem $\mathfrak{c} \cdot \mathfrak{c} = \mathfrak{c}$ from Chapter 7.)

### Problem 10.3.5: The Cantor Middle-Thirds Set

> [!abstract] Problem Statement
> Define a nested sequence of subsets $K_0 \supseteq K_1 \supseteq K_2 \supseteq \dots$ of $[0, 1]$ inductively by setting $K_0 := [0, 1]$ and letting $K_{n+1}$ be obtained from $K_n$ by removing the open middle third of each of the $2^n$ closed subintervals of length $3^{-n}$ comprising $K_n$ (so $K_1 = [0, \frac{1}{3}] \cup [\frac{2}{3}, 1]$, $K_2 = [0, \frac{1}{9}] \cup [\frac{2}{9}, \frac{1}{3}] \cup [\frac{2}{3}, \frac{7}{9}] \cup [\frac{8}{9}, 1]$, etc.). Define the **Cantor set** by $\mathcal{K} := \bigcap_{n=0}^\infty K_n$.
> 1. Prove that $x \in \mathcal{K}$ if and only if $x$ admits a base-$3$ expansion $x = \sum_{k=1}^\infty d_k 3^{-k}$ with $d_k \in \{0, 2\}$ for all $k \in \mathbb{N}^+$.
> 2. Deduce that $|\mathcal{K}| = \mathfrak{c}$ (even though the total length of all open middle thirds removed sums to $\sum_{n=0}^\infty \frac{2^n}{3^{n+1}} = 1$).
> 3. Prove that $\mathcal{K}$ contains no nonempty open interval $(a, b)$ with $a < b$.

### Problem 10.3.6: Algebraic and Transcendental Real Numbers

> [!abstract] Problem Statement
> A real number $x \in \mathbb{R}$ is called **algebraic** if there exists a nonzero polynomial $p(t) = c_d t^d + \dots + c_1 t + c_0$ with integer coefficients $c_0, \dots, c_d \in \mathbb{Z}$ ($d \ge 1$, $c_d \neq 0$) such that $p(x) = 0$; otherwise $x$ is called **transcendental**. Let $\mathbb{A} \subseteq \mathbb{R}$ denote the set of all algebraic real numbers.
> 1. Assuming the standard algebraic fact that a nonzero polynomial of degree $d$ over a field has at most $d$ distinct roots, prove that $\mathbb{A}$ is countably infinite.
> 2. Deduce that transcendental real numbers exist—and in fact $|\mathbb{R} \setminus \mathbb{A}| = \mathfrak{c}$.

---

# 10.4 Equivalent Formulations of Completeness

In Section 10.1, we proved that $\mathbb{R}_D$ satisfies the **Least Upper Bound Property**. In Section 10.2, we proved that $\mathbb{R}_C$ satisfies the **Archimedean Property** and **Cauchy Completeness**. Meanwhile, in calculus and introductory real analysis, you have probably encountered three other titans of completeness: the **Monotone Convergence Theorem**, the **Bolzano–Weierstrass Theorem**, and **Cantor's Nested Intervals Property**.

Are all five principles simply different faces of the exact same axiom? Almost—but there is a subtle, exhilarating trap lurking in the shadows! **Three** of these principles (LUB, Monotone Convergence, and Bolzano–Weierstrass) automatically force an ordered field to be Archimedean, whereas **Cauchy Completeness** and **Shrinking Nested Intervals** do *not*! Let us make every definition crystal clear in an arbitrary ordered field $F$, prove the exact five-way equivalence, and then construct a concrete non-Archimedean ordered field that is Cauchy-complete yet fails the Least Upper Bound Property!

## Sequences, Monotonicity, and Intervals in an Ordered Field

Let $(F, +, \cdot, <)$ be an **arbitrary ordered field** (not yet assumed Archimedean or complete), with $F^+ := \{x \in F \mid x > 0\}$ and absolute value $|x| := \max(x, -x)$. Notice that every notion below makes complete sense inside $F$ using only the ordered field operations:
- A sequence $(a_n)_{n \in \mathbb{N}}$ in $F$ **converges to $L \in F$** (written $\lim_{n \to \infty} a_n = L$ or $a_n \to L$) if for every $\varepsilon \in F^+$, there exists $N \in \mathbb{N}$ such that $|a_n - L| < \varepsilon$ for all $n \ge N$.
- **Uniqueness of limits and Order Limit Lemma in $F$:** Limits in $F$ are unique: if $a_n \to L$ and $a_n \to L'$ with $L \neq L'$, taking $\varepsilon := \frac{|L - L'|}{2} \in F^+$ gives $|L - L'| \le |L - a_n| + |a_n - L'| < |L - L'|$, impossible. Likewise, if $a_n \to L$ and $a_n \le B$ for all $n \ge N_0$, then $L \le B$: if $L > B$, taking $\varepsilon := L - B \in F^+$ yields $a_n > L - \varepsilon = B$ for large $n$, contradiction! (Symmetrically, $a_n \ge A$ eventually $\implies L \ge A$.) Also, standard limit laws ($a_n \to L, b_n \to M \implies a_n \pm b_n \to L \pm M$) hold identically in any ordered field $F$ by the $\varepsilon/2$ argument.
- A sequence $(a_n)$ in $F$ is **bounded** if there exists $M \in F^+$ such that $|a_n| \le M$ for all $n \in \mathbb{N}$; **nondecreasing** if $a_n \le a_{n+1}$ for all $n$; **nonincreasing** if $a_n \ge a_{n+1}$ for all $n$; and **monotone** if it is either nondecreasing or nonincreasing.
- A **subsequence** of $(a_n)$ is any sequence $(a_{n_k})_{k \in \mathbb{N}}$ where $n_0 < n_1 < n_2 < \dots$ is a strictly increasing sequence in $\mathbb{N}$ (note by induction that $n_k \ge k$ for all $k \in \mathbb{N}$).
- A sequence $(a_n)$ in $F$ is **Cauchy** if for every $\varepsilon \in F^+$, there exists $N \in \mathbb{N}$ such that $|a_m - a_n| < \varepsilon$ for all $m, n \ge N$. Note that the proof of Lemma 10.2.1 works word for word in *any* ordered field $F$ (using $\varepsilon = 1 \in F^+$), so **every Cauchy sequence in $F$ is bounded**.
- A **closed bounded interval** in $F$ is a set $[a, b] := \{x \in F \mid a \le x \le b\}$ with $a \le b$ in $F$. A sequence of closed bounded intervals $([a_n, b_n])_{n \in \mathbb{N}}$ is **nested** if $[a_{n+1}, b_{n+1}] \subseteq [a_n, b_n]$ for all $n \in \mathbb{N}$ (equivalently $a_n \le a_{n+1} \le b_{n+1} \le b_n$).

Before stating our grand equivalence theorem, we prove a jewel of pure order theory that bridges Monotone Convergence and Bolzano–Weierstrass in ten lines. Imagine looking rightward along a sequence of mountain heights $(a_n)$: call an index $k$ a **peak** if its height $a_k$ is never strictly exceeded anywhere to its right. Whether a sequence has infinitely many peaks or only finitely many peaks, a monotone subsequence is forced to appear!

> [!theorem] Lemma 10.4.1 (Peak-Point Lemma / Monotone Subsequence Theorem)
> Every sequence $(a_n)_{n \in \mathbb{N}}$ in any totally ordered set (and in particular, in any ordered field $F$) possesses a monotone subsequence.

**Proof:**
Call an index $k \in \mathbb{N}$ a **peak** of the sequence $(a_n)$ if $a_k \ge a_m$ for all $m > k$. Let $P \subseteq \mathbb{N}$ be the set of all peak indices. There are two exhaustive cases:

- **Case 1 ($P$ is infinite):** Enumerate the elements of $P$ in strictly increasing order as $n_0 < n_1 < n_2 < \dots$. Because each $n_k$ is a peak and $n_{k+1} > n_k$, we have $a_{n_k} \ge a_{n_{k+1}}$ for every $k \in \mathbb{N}$. Thus $(a_{n_k})_{k \in \mathbb{N}}$ is a **nonincreasing** subsequence.
- **Case 2 ($P$ is finite):** Choose an index $K \in \mathbb{N}$ strictly greater than every element of $P$ (if $P = \emptyset$, take $K := 0$). Then no index $n \ge K$ is a peak! We construct a strictly increasing sequence of indices $(n_k)_{k \in \mathbb{N}}$ recursively: set $n_0 := K$. Given $n_k \ge K$, because $n_k$ is *not* a peak, the set $\{m \in \mathbb{N} \mid m > n_k \text{ and } a_m > a_{n_k}\}$ is nonempty; let $n_{k+1}$ be its least element (by Well-Ordering of $\mathbb{N}$). Then $n_0 < n_1 < n_2 < \dots$ and $a_{n_0} < a_{n_1} < a_{n_2} < \dots$, producing a **strictly increasing** subsequence!

In either case, $(a_n)$ admits a monotone subsequence. $\blacksquare$

Let us trace this peak-point mechanism on three concrete sequences to feel how cleanly both cases operate!

> [!example] Example: Tracing Peak Indices and Monotone Subsequences
> For each of the following sequences $(a_n)_{n \in \mathbb{N}}$ in $\mathbb{Q}$, determine the exact set $P$ of peak indices and write down the monotone subsequence produced by Lemma 10.4.1:
> 1. $a_n := \frac{(-1)^n}{n + 1}$,
> 2. $b_n := 1 - \frac{1}{n + 1}$,
> 3. $c_n := (-1)^n \!\left(1 - \frac{1}{n + 1}\right)$.

**Solution:**
1. Listing the terms of $(a_n)$: $1, -\frac{1}{2}, \frac{1}{3}, -\frac{1}{4}, \frac{1}{5}, -\frac{1}{6}, \dots$. For every *even* index $n = 2k$, $a_{2k} = \frac{1}{2k + 1} > 0$, while every later term $a_m$ ($m > 2k$) satisfies $|a_m| \le \frac{1}{2k + 2} < \frac{1}{2k + 1}$, so $a_{2k} \ge a_m$ for all $m > 2k$; thus every even index is a peak! For every *odd* index $n = 2k + 1$, $a_{2k+1} < 0 < a_{2k+2}$, so no odd index is a peak. Hence $P = \{0, 2, 4, 6, \dots\}$ is infinite, and Case 1 extracts the nonincreasing (in fact strictly decreasing) subsequence $a_{2k} = \frac{1}{2k + 1}$.
2. The sequence $(b_n)$ is $0, \frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \dots$, which is strictly increasing ($b_n < b_{n+1}$ for all $n$). Therefore **no** index is a peak ($P = \emptyset$). Setting $K = 0$, the least index $m > n_k$ with $b_m > b_{n_k}$ is $n_k + 1$, so Case 2 returns the entire strictly increasing sequence $(b_n)$ itself.
3. Listing $(c_n)$: $0, -\frac{1}{2}, \frac{2}{3}, -\frac{3}{4}, \frac{4}{5}, -\frac{5}{6}, \dots$. Notice that the even terms $c_{2k} = 1 - \frac{1}{2k + 1}$ increase strictly toward $1$, so for *every* $n \in \mathbb{N}$, there is a later even index $2k > n$ with $c_{2k} > c_n$. Thus $P = \emptyset$ again! Starting at $n_0 = 0$ ($c_0 = 0$), the first later term strictly larger than $0$ is $c_2 = \frac{2}{3}$; the first term after $n_1 = 2$ strictly larger than $\frac{2}{3}$ is $c_4 = \frac{4}{5}$; inductively, Case 2 extracts the strictly increasing subsequence $c_{2k} = 1 - \frac{1}{2k + 1}$. $\blacksquare$

## The Five-Way Equivalence of Completeness

We are now ready to state and prove the central equivalence theorem of completeness for ordered fields—with razor-sharp precision about the exact role of the Archimedean Property.

> [!theorem] Theorem 10.4.2 (Five-Way Equivalence of Completeness)
> Let $(F, +, \cdot, <)$ be an ordered field. The following five conditions are logically equivalent:
> 1. **(LUB) Least Upper Bound Property:** Every nonempty subset $S \subseteq F$ that is bounded above in $F$ has a least upper bound $\sup S \in F$.
> 2. **(MCT) Monotone Convergence Theorem:** Every bounded monotone sequence in $F$ converges to a limit in $F$.
> 3. **(BW) Bolzano–Weierstrass Theorem:** Every bounded sequence in $F$ has a convergent subsequence in $F$.
> 4. **(Arch + NIP) Archimedean Property + Nested Intervals Property:** $F$ is Archimedean, and every nested sequence of closed bounded intervals $([a_n, b_n])_{n \in \mathbb{N}}$ in $F$ has nonempty intersection $\bigcap_{n \in \mathbb{N}} [a_n, b_n] \neq \emptyset$. *(This remains equivalent if NIP is weakened to the **Shrinking Nested Intervals Property**: whenever $\lim_{n \to \infty}(b_n - a_n) = 0$, the intersection $\bigcap_{n \in \mathbb{N}} [a_n, b_n]$ consists of a unique point.)*
> 5. **(Arch + CC) Archimedean Property + Cauchy Completeness:** $F$ is Archimedean, and every Cauchy sequence in $F$ converges to a limit in $F$.

**Proof:**
We establish the closed cycle
$$
(1) \implies (2) \implies (3) \implies (5) \implies (4_{\mathrm{shrink}}) \implies (1),
$$
along with $(1) \implies (4_{\mathrm{gen}}) \implies (4_{\mathrm{shrink}})$, where $(4_{\mathrm{gen}})$ denotes Archimedeanness plus the general Nested Intervals Property and $(4_{\mathrm{shrink}})$ denotes Archimedeanness plus the Shrinking Nested Intervals Property.

**$(1) \implies (2)$ (LUB $\implies$ MCT):**
Let $(a_n)_{n \in \mathbb{N}}$ be a bounded monotone sequence in $F$. Assume first that $(a_n)$ is nondecreasing (if $(a_n)$ is nonincreasing, apply this argument to $(-a_n)$ and negate the resulting limit). Then $S := \{a_n \mid n \in \mathbb{N}\}$ is nonempty and bounded above in $F$, so $L := \sup S \in F$ exists by (LUB). Given any $\varepsilon \in F^+$, we have $L - \varepsilon < L$, so $L - \varepsilon$ is not an upper bound of $S$; hence there exists $N \in \mathbb{N}$ such that $a_N > L - \varepsilon$. Because $(a_n)$ is nondecreasing and bounded above by $L$, every $n \ge N$ satisfies
$$
L - \varepsilon < a_N \le a_n \le L < L + \varepsilon,
$$
so $|a_n - L| < \varepsilon$. Thus $a_n \to L$ in $F$.

**$(2) \implies (3)$ (MCT $\implies$ BW):**
Let $(a_n)_{n \in \mathbb{N}}$ be any bounded sequence in $F$. By the Peak-Point Lemma (Lemma 10.4.1), $(a_n)$ possesses a monotone subsequence $(a_{n_k})_{k \in \mathbb{N}}$. Because $(a_n)$ is bounded, $(a_{n_k})$ is also bounded, so by (MCT) the subsequence $(a_{n_k})$ converges to a limit in $F$.

**$(3) \implies (5)$ (BW $\implies$ Arch + CC):**
First, we prove that (BW) automatically implies the **Archimedean Property**! Suppose for contradiction that $F$ is non-Archimedean, meaning $\mathbb{N}$ is bounded above in $F$ by some $M \in F$. Then the sequence $a_n := n$ ($n \in \mathbb{N}$) is bounded in $F$ ($0 \le a_n \le M$). By (BW), $(a_n)$ has a convergent subsequence $(n_k)_{k \in \mathbb{N}}$ converging to some $L \in F$. Taking $\varepsilon := \frac{1}{2} \in F^+$, there exists $K \in \mathbb{N}$ such that $|n_k - L| < \frac{1}{2}$ for all $k \ge K$. By the triangle inequality,
$$
|n_{K+1} - n_K| \le |n_{K+1} - L| + |L - n_K| < \frac{1}{2} + \frac{1}{2} = 1,
$$
contradicting $n_{K+1} - n_K \ge 1$! Therefore $F$ must be Archimedean.

Next, we prove **Cauchy Completeness**. Let $(a_n)_{n \in \mathbb{N}}$ be any Cauchy sequence in $F$. As noted earlier, every Cauchy sequence in $F$ is bounded. By (BW), $(a_n)$ admits a convergent subsequence $(a_{n_k})_{k \in \mathbb{N}}$ with limit $L \in F$. We claim the *entire* sequence $(a_n)$ converges to $L$. Given any $\varepsilon \in F^+$, choose $N_1 \in \mathbb{N}$ such that $|a_m - a_n| < \frac{\varepsilon}{2}$ for all $m, n \ge N_1$ (by the Cauchy property), and choose $K \in \mathbb{N}$ such that $|a_{n_k} - L| < \frac{\varepsilon}{2}$ for all $k \ge K$ (by convergence of the subsequence). Fix the single index $k_0 := \max(K, N_1)$; since $n_{k_0} \ge k_0 \ge N_1$ and $k_0 \ge K$, every $n \ge N_1$ satisfies
$$
|a_n - L| \le \left|a_n - a_{n_{k_0}}\right| + \left|a_{n_{k_0}} - L\right| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon.
$$
Thus $a_n \to L$, establishing (Arch + CC).

**$(5) \implies (4_{\mathrm{shrink}})$ (Arch + CC $\implies$ Arch + Shrinking-NIP):**
Assume $F$ is Archimedean and Cauchy complete, and let $([a_n, b_n])_{n \in \mathbb{N}}$ be a nested sequence of closed bounded intervals in $F$ with $\lim_{n \to \infty}(b_n - a_n) = 0$. First, we show $(a_n)$ is Cauchy: given $\varepsilon \in F^+$, pick $N \in \mathbb{N}$ such that $b_N - a_N < \varepsilon$. For all $m, n \ge N$, nesting guarantees $a_m, a_n \in [a_N, b_N]$, so $|a_m - a_n| \le b_N - a_N < \varepsilon$. By Cauchy Completeness, $a_n \to c$ for some $c \in F$, and hence $b_n = a_n + (b_n - a_n) \to c + 0 = c$ as well.

Now fix any $k \in \mathbb{N}$. For every $n \ge k$, nesting gives $a_k \le a_n \le b_k$. By the Order Limit Lemma in $F$, taking $n \to \infty$ yields $a_k \le c \le b_k$, so $c \in [a_k, b_k]$. Thus $c \in \bigcap_{k \in \mathbb{N}} [a_k, b_k]$. For uniqueness, if $c' \in \bigcap_{k \in \mathbb{N}} [a_k, b_k]$ as well, then $0 \le |c - c'| \le b_k - a_k$ for all $k$; if $|c - c'| > 0$, taking $\varepsilon := |c - c'|$ in $b_k - a_k \to 0$ produces $b_k - a_k < |c - c'|$, contradiction! Thus $c' = c$.

**$(4_{\mathrm{shrink}}) \implies (1)$ (Arch + Shrinking-NIP $\implies$ LUB):**
Assume $F$ is Archimedean and satisfies Shrinking-NIP, and let $S \subseteq F$ be nonempty and bounded above. Pick $s_0 \in S$ and an upper bound $u_0 \in F$ of $S$. Set $a_0 := s_0 - 1$ and $b_0 := u_0$, so $a_0 < b_0$, $a_0$ is *not* an upper bound of $S$ (since $a_0 < s_0 \in S$), and $b_0$ *is* an upper bound of $S$.

We define a nested sequence of closed bounded intervals $([a_n, b_n])_{n \in \mathbb{N}}$ by **bisection**. Given $[a_n, b_n]$, let its midpoint be $m_n := \frac{a_n + b_n}{2} \in F$, and set
$$
[a_{n+1}, b_{n+1}] :=
\begin{cases}
[a_n, m_n] & \text{if } m_n \text{ is an upper bound of } S, \\
[m_n, b_n] & \text{if } m_n \text{ is not an upper bound of } S.
\end{cases}
$$
An immediate induction shows that for every $n \in \mathbb{N}$: (i) $a_n$ is not an upper bound of $S$, (ii) $b_n$ is an upper bound of $S$, (iii) $[a_{n+1}, b_{n+1}] \subseteq [a_n, b_n]$, and (iv) $b_n - a_n = \frac{b_0 - a_0}{2^n}$.

Now we invoke the **Archimedean Property** of $F$ to verify $\lim_{n \to \infty}(b_n - a_n) = 0$! Given any $\varepsilon \in F^+$, because $F$ is Archimedean there exists $N \in \mathbb{N}^+$ such that $N > \frac{b_0 - a_0}{\varepsilon}$. Since $2^n > n$ for all $n \in \mathbb{N}$ (easy induction), for every $n \ge N$ we have
$$
0 \le b_n - a_n = \frac{b_0 - a_0}{2^n} < \frac{b_0 - a_0}{n} \le \frac{b_0 - a_0}{N} < \varepsilon.
$$
Hence $b_n - a_n \to 0$. By Shrinking-NIP, there exists a unique $c \in \bigcap_{n \in \mathbb{N}} [a_n, b_n]$.

We prove $c = \sup S$:
- *Upper bound:* Suppose for contradiction there exists $s \in S$ with $s > c$. Set $\varepsilon := s - c \in F^+$, and choose $n \in \mathbb{N}$ such that $b_n - a_n < \varepsilon$. Because $c \in [a_n, b_n]$, we get $b_n \le c + (b_n - a_n) < c + (s - c) = s$, contradicting that $b_n$ is an upper bound of $S$.
- *Least upper bound:* Suppose for contradiction that some $u < c$ is an upper bound of $S$. Set $\varepsilon := c - u \in F^+$, and choose $n \in \mathbb{N}$ such that $b_n - a_n < \varepsilon$. Because $c \in [a_n, b_n]$, we get $a_n \ge c - (b_n - a_n) > c - (c - u) = u$. Because $a_n$ is *not* an upper bound of $S$, there exists $s \in S$ with $s > a_n > u$, contradicting that $u$ is an upper bound of $S$.

Thus $c = \sup S$, completing the cycle!

Finally, let us verify $(1) \implies (4_{\mathrm{gen}}) \implies (4_{\mathrm{shrink}})$. Assuming (1), Theorem 10.3.2 proved $F$ is Archimedean; and for *any* nested sequence $([a_n, b_n])$ (without assuming $b_n - a_n \to 0$), just as in Proof 2 of Theorem 10.3.8, every $b_k$ is an upper bound of $A := \{a_n \mid n \in \mathbb{N}\}$, so $c := \sup A$ lies in $[a_k, b_k]$ for all $k$, proving $(4_{\mathrm{gen}})$. And $(4_{\mathrm{gen}}) \implies (4_{\mathrm{shrink}})$ is immediate because uniqueness of the intersection point follows from $b_n - a_n \to 0$ as proved above. $\blacksquare$

> [!figure] Figure Placeholder: Figure 10.4 - Five Equivalent Forms of Completeness
> *Arrows trace the proof of Theorem 10.4.2. The two routes through nested intervals distinguish the general and shrinking versions, with the Archimedean assumption marked wherever it belongs in the statement.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch10 - The Real Numbers/fig_10_4_completeness_cycle/fig_10_4_completeness_cycle.webp`

> [!warning] Why Archimedeanness Cannot Be Dropped from Cauchy Completeness
> Look back at the proof of Theorem 10.4.2 and notice a striking asymmetry! Neither (MCT) nor (BW) required us to assume the Archimedean Property separately—both automatically *forced* $F$ to be Archimedean (because if $\mathbb{N}$ were bounded above, the monotone bounded sequence $a_n = n$ would be forced to have a convergent subsequence, impossible since consecutive terms differ by at least $1$!).
>
> By contrast, **Cauchy Completeness alone does NOT imply the Least Upper Bound Property**—and neither does the **Shrinking Nested Intervals Property**! Why did bisection in $(4_{\mathrm{shrink}}) \implies (1)$ need Archimedeanness? Because in a non-Archimedean field, $\frac{b_0 - a_0}{2^n}$ does **not** converge to $0$ (if $t > 0$ is an infinitesimal with $0 < t < \frac{1}{n}$ for all $n \in \mathbb{N}^+$, then $\frac{b_0 - a_0}{2^n} > t$ forever!).

To make this warning concrete and unforgettable, let us construct an explicit ordered field that satisfies **both Cauchy Completeness and Shrinking-NIP**, yet is **non-Archimedean** and fails LUB, MCT, and BW!

> [!example] Example: A Cauchy-Complete Non-Archimedean Ordered Field — Formal Laurent Series $\mathbb{Q}((t))$
> Define the set $\mathbb{Q}((t))$ of **formal Laurent series** over $\mathbb{Q}$ to be the set of all functions $f: \mathbb{Z} \to \mathbb{Q}$ (written formally as $\sum_{k \in \mathbb{Z}} c_k t^k$, with $c_k := f(k) \in \mathbb{Q}$) whose support $\{k \in \mathbb{Z} \mid c_k \neq 0\}$ is either empty (the zero series $0$) or bounded below in $\mathbb{Z}$ (hence has a least integer $m = \mathrm{ord}(f) \in \mathbb{Z}$, called the **order** of $f$).
> Equip $\mathbb{Q}((t))$ with termwise addition $(f + g)_k := f_k + g_k$, Cauchy-product multiplication $(fg)_k := \sum_{i + j = k} f_i g_j$, and the ordering declaring a nonzero series $f = \sum_{k=m}^\infty c_k t^k$ ($c_m \neq 0$) to be **positive** ($f > 0$) if and only if its lowest-degree coefficient satisfies $c_m > 0$ in $\mathbb{Q}$.
>
> Prove that:
> 1. $\mathbb{Q}((t))$ is a **non-Archimedean ordered field** (and hence fails LUB, MCT, and BW).
> 2. Every Cauchy sequence in $\mathbb{Q}((t))$ converges to a limit in $\mathbb{Q}((t))$ (so $\mathbb{Q}((t))$ is **Cauchy complete** and satisfies **Shrinking-NIP**!).

**Solution:**
**(1) Non-Archimedean Ordered Field Structure:**
Notice first that multiplication is well-defined: if $f_i = 0$ for $i < m_1$ and $g_j = 0$ for $j < m_2$, then $(fg)_k = \sum_{i=m_1}^{k - m_2} f_i g_{k - i}$ is a *finite* sum that vanishes for $k < m_1 + m_2$. Standard formal power-series algebra verifies the commutative ring axioms with unity $1 = 1 \cdot t^0$. For multiplicative inverses, write any nonzero $f = c_m t^m + \sum_{k > m} c_k t^k$ ($c_m \neq 0$) as $f = c_m t^m(1 - h)$, where $h := -\sum_{j=1}^\infty \frac{c_{m+j}}{c_m} t^j$ has $\mathrm{ord}(h) \ge 1$. Because every power $h^r$ has order at least $r$, for each $k \in \mathbb{N}$ only finitely many powers $r \le k$ contribute to the coefficient of $t^k$ in $u := \sum_{r=0}^\infty h^r$; a direct check confirms $(1 - h)u = 1$, so $f^{-1} = c_m^{-1} t^{-m} u \in \mathbb{Q}((t))$. Thus $\mathbb{Q}((t))$ is a field!

Check the positive cone $P := \{f \in \mathbb{Q}((t)) \setminus \{0\} \mid c_{\mathrm{ord}(f)} > 0\}$: clearly $\mathbb{Q}((t)) = P \sqcup \{0\} \sqcup (-P)$. If $f, g \in P$ have leading terms $c_m t^m$ ($c_m > 0$) and $d_n t^n$ ($d_n > 0$), then the leading term of $fg$ is $(c_m d_n) t^{m + n}$ with $c_m d_n > 0$, while the leading term of $f + g$ is $c_m t^m$ (if $m < n$), $d_n t^n$ (if $n < m$), or $(c_m + d_m) t^m$ (if $m = n$), all with positive leading coefficient! Hence $\mathbb{Q}((t))$ is an ordered field.

Why is $\mathbb{Q}((t))$ **non-Archimedean**? Look at $t^{-1} = 1 \cdot t^{-1} \in \mathbb{Q}((t))$. For *every* $n \in \mathbb{N}$, the difference $t^{-1} - n = 1 \cdot t^{-1} - n \cdot t^0$ has lowest-degree term $1 \cdot t^{-1}$ ($1 > 0$), so $n < t^{-1}$ for all $n \in \mathbb{N}$! (Equivalently, $t > 0$ is an **infinitesimal**: $0 < nt < 1$ for every $n \in \mathbb{N}^+$.) Thus $\mathbb{N}$ is bounded above by $t^{-1}$, violating the Archimedean Property—and hence violating LUB, MCT, and BW by Theorem 10.4.2!

**(2) Cauchy Completeness of $\mathbb{Q}((t))$:**
First observe two clean order-valuation facts for nonzero $g, \varepsilon \in \mathbb{Q}((t))$:
- **Fact A:** For any $\varepsilon > 0$ with $M := \mathrm{ord}(\varepsilon)$, we have $0 < t^{M+1} < \varepsilon$. Indeed, $\varepsilon - t^{M+1}$ has lowest-degree term $e_M t^M$ with $e_M > 0$.
- **Fact B:** For any $K \in \mathbb{Z}$ and any $g \in \mathbb{Q}((t))$, if $|g| < t^{K+1}$ and $g \neq 0$, then $\mathrm{ord}(g) \ge K + 1$. Why? If $\ell := \mathrm{ord}(g) \le K$ with leading coefficient $d_\ell \neq 0$, then $|g| = |d_\ell| t^\ell + \dots$, so $t^{K+1} - |g|$ would have lowest-degree term $-|d_\ell| t^\ell$ (as $\ell < K + 1$) with negative leading coefficient $-|d_\ell| < 0$, contradicting $|g| < t^{K+1}$! Thus $|g| < t^{K+1}$ forces $[t^j]g = 0$ for **all** $j \le K$!

Now let $(f^{(r)})_{r \in \mathbb{N}}$ be any Cauchy sequence in $\mathbb{Q}((t))$. For every integer $K \in \mathbb{Z}$, applying the Cauchy criterion to $\varepsilon := t^{K+1} > 0$ yields an index $N_K \in \mathbb{N}$ such that $|f^{(r)} - f^{(s)}| < t^{K+1}$ for all $r, s \ge N_K$. By Fact B, this means
$$
[t^j] f^{(r)} = [t^j] f^{(s)} \qquad \text{for all } j \le K \text{ and all } r, s \ge N_K!
$$
In other words, *every individual coefficient stabilizes eventually*! Specifically, taking $K = 0$, every $f^{(r)}$ with $r \ge N_0$ has the exact same coefficients for all $j \le 0$; hence letting $m_0 := \min(\mathrm{ord}(f^{(N_0)}), 0)$ (or $m_0 := 0$ if $f^{(N_0)} = 0$), we have $[t^j] f^{(r)} = 0$ for all $j < m_0$ and all $r \ge N_0$.

Define a formal Laurent series $f := \sum_{j \in \mathbb{Z}} c_j t^j$ by setting $c_j := [t^j] f^{(N_{|j|})}$. First check $f \in \mathbb{Q}((t))$: for any $j < m_0 \le 0$, taking $s := \max(N_{|j|}, N_0)$ gives $c_j = [t^j] f^{(N_{|j|})} = [t^j] f^{(s)} = [t^j] f^{(N_0)} = 0$, so the support of $f$ is bounded below by $m_0$. Next verify $f^{(r)} \to f$ in $\mathbb{Q}((t))$: given *any* $\varepsilon > 0$ in $\mathbb{Q}((t))$ with $M := \mathrm{ord}(\varepsilon)$, Fact A gives $0 < t^{M+1} < \varepsilon$. Let $r \ge N_{M+1}$. For every $j \le M + 1$, pick $s := \max(N_{M+1}, N_{|j|})$; since $r, s \ge N_{M+1}$ and $s, N_{|j|} \ge N_{|j|}$ (with $j \le |j|$), we have
$$
[t^j] f^{(r)} = [t^j] f^{(s)} = [t^j] f^{(N_{|j|})} = c_j.
$$
Hence either $f^{(r)} - f = 0$ or $\mathrm{ord}(f^{(r)} - f) \ge M + 2$. In either case, $t^{M+1} - |f^{(r)} - f|$ has leading term $1 \cdot t^{M+1} > 0$, so
$$
\left|f^{(r)} - f\right| < t^{M+1} < \varepsilon \qquad \text{for all } r \ge N_{M+1}.
$$
Thus $f^{(r)} \to f$! Notice the irony: even though the coefficient field $\mathbb{Q}$ is *not* complete (for instance, rational approximations to $\sqrt{2}$ fail to be Cauchy in $\mathbb{Q}((t))$ because distinct rationals stay farther apart than the infinitesimal $t$!), the ordered field $\mathbb{Q}((t))$ is **Cauchy complete**—and since our proof of $(5) \implies (4_{\mathrm{shrink}})$ in Theorem 10.4.2 never used Archimedeanness, $\mathbb{Q}((t))$ also satisfies **Shrinking-NIP**, while dramatically failing LUB, MCT, and BW! $\blacksquare$

## An Analytic Landmark: The Intermediate Value Theorem

Why did nineteenth-century analysts care so fiercely about completeness? Because completeness is the exact bridge between local inequalities and global solutions of equations. As a brief landmark payoff of the Least Upper Bound Property, let us prove the **Intermediate Value Theorem**—the theorem that guarantees every continuous curve crossing from below a horizontal line to above it must actually *hit* that line!

Recall that a function $f: [a, b] \to \mathbb{R}$ is **continuous at $c \in [a, b]$** if for every $\varepsilon > 0$, there exists $\delta > 0$ such that for all $x \in [a, b]$, $|x - c| < \delta \implies |f(x) - f(c)| < \varepsilon$; and $f$ is **continuous on $[a, b]$** if it is continuous at every point $c \in [a, b]$.

> [!theorem] Theorem 10.4.3 (Intermediate Value Theorem)
> Let $f: [a, b] \to \mathbb{R}$ be continuous on a closed bounded interval $[a, b]$ (with $a < b$). If $y \in \mathbb{R}$ lies strictly between $f(a)$ and $f(b)$—that is, either $f(a) < y < f(b)$ or $f(b) < y < f(a)$—then there exists $c \in (a, b)$ such that $f(c) = y$.

**Proof:**
Assume $f(a) < y < f(b)$ (if $f(b) < y < f(a)$, apply the result to $-f$ and $-y$). Consider the subset of $[a, b]$ where $f$ stays below $y$:
$$
S := \{x \in [a, b] \mid f(x) < y\}.
$$
Since $f(a) < y$, we have $a \in S$, so $S \neq \emptyset$. Clearly $b$ is an upper bound of $S$. By the Least Upper Bound Property, $c := \sup S \in [a, b]$ exists. We claim $f(c) = y$, eliminating both strict inequalities by continuity at $c$:

- **Suppose $f(c) < y$:** Set $\varepsilon := y - f(c) > 0$. Notice $c < b$ (since $f(b) > y > f(c)$). By continuity of $f$ at $c$, there exists $\delta > 0$ such that $|x - c| < \delta \implies |f(x) - f(c)| < \varepsilon$ for all $x \in [a, b]$. Choose $x_0 \in (c, b]$ with $x_0 < c + \delta$ (for instance, $x_0 := \min(b, c + \delta/2)$). Then $f(x_0) < f(c) + \varepsilon = y$, so $x_0 \in S$ with $x_0 > c$, contradicting $c = \sup S$!
- **Suppose $f(c) > y$:** Set $\varepsilon := f(c) - y > 0$. Notice $c > a$ (since $f(a) < y < f(c)$). By continuity of $f$ at $c$, there exists $\delta > 0$ such that for all $x \in [a, b]$ with $|x - c| < \delta$, we have $f(x) > f(c) - \varepsilon = y$. In particular, no point $x \in (c - \delta, c]$ can belong to $S$ (and no point $x > c$ belongs to $S$ because $c = \sup S$). Thus $\max(a, c - \delta)$ is an upper bound of $S$ strictly less than $c = \sup S$, a contradiction!

By trichotomy, $f(c) = y$, and since $f(a) < y < f(b)$ we have $c \in (a, b)$. $\blacksquare$

Notice how Theorem 10.4.3 fails catastrophically over $\mathbb{Q}$: the polynomial $f(x) = x^2 - 2$ is continuous on $[0, 2] \cap \mathbb{Q}$ with $f(0) = -2 < 0 < 2 = f(2)$, yet never vanishes in $\mathbb{Q}$!

## 10.4 Exercises

### Problem 10.4.1: Order-Connectedness as a Sixth Equivalent of Completeness

> [!abstract] Problem Statement
> Let $(F, +, \cdot, <)$ be an ordered field. Say that $F$ is **gap-free (order-connected)** if whenever $F = A \cup B$ is a partition of $F$ into two nonempty disjoint subsets such that $a < b$ for all $a \in A$ and $b \in B$, either $A$ has a greatest element or $B$ has a least element.
> 1. Prove that $F$ satisfies the Least Upper Bound Property if and only if $F$ is gap-free (note: no extra Archimedean hypothesis is needed!).
> 2. Prove that $F$ is gap-free if and only if $F$ cannot be partitioned into two nonempty disjoint **open** subsets $U, V \subseteq F$ (where $U \subseteq F$ is open if for every $x \in U$, there exists $\varepsilon \in F^+$ such that $(x - \varepsilon, x + \varepsilon) \subseteq U$).

### Problem 10.4.2: Limit Superior and Limit Inferior in a Complete Ordered Field

> [!abstract] Problem Statement
> Let $(a_n)_{n \in \mathbb{N}}$ be a bounded sequence in $\mathbb{R}$. For each $N \in \mathbb{N}$, define $u_N := \sup\{a_n \mid n \ge N\}$ and $\ell_N := \inf\{a_n \mid n \ge N\}$.
> 1. Prove that $(u_N)$ is bounded and nonincreasing, and $(\ell_N)$ is bounded and nondecreasing, so the limits
>    $$
>    \limsup_{n \to \infty} a_n := \lim_{N \to \infty} u_N = \inf_{N \in \mathbb{N}} u_N \qquad \text{and} \qquad \liminf_{n \to \infty} a_n := \lim_{N \to \infty} \ell_N = \sup_{N \in \mathbb{N}} \ell_N
>    $$
>    exist in $\mathbb{R}$ and satisfy $\liminf_{n \to \infty} a_n \le \limsup_{n \to \infty} a_n$.
> 2. Prove that $\limsup_{n \to \infty} a_n$ is the largest subsequential limit of $(a_n)$ (meaning there exists a subsequence converging to it, and no subsequence converges to a strictly larger limit).
> 3. Prove that $(a_n)$ converges in $\mathbb{R}$ if and only if $\liminf_{n \to \infty} a_n = \limsup_{n \to \infty} a_n$.

### Problem 10.4.3: Direct Proof from Monotone Convergence to LUB

> [!abstract] Problem Statement
> Let $(F, +, \cdot, <)$ be an ordered field satisfying the Monotone Convergence Theorem (MCT). Without passing through Bolzano–Weierstrass or Cauchy Completeness:
> 1. Give a 4-line direct proof that $F$ satisfies the Archimedean Property.
> 2. Give a direct bisection proof that $F$ satisfies the Least Upper Bound Property (using the fact that the bisection left endpoints form a bounded nondecreasing sequence!).

### Problem 10.4.4: General Nested Intervals Fail in $\mathbb{R}((t))$

> [!abstract] Problem Statement
> Consider the ordered field $\mathbb{R}((t))$ of formal Laurent series with **real** coefficients (ordered identically to $\mathbb{Q}((t))$ in Section 10.4: a nonzero series is positive iff its lowest-degree coefficient is positive in $\mathbb{R}$).
> 1. Prove that $\mathbb{R}((t))$ is Cauchy complete and satisfies the Shrinking Nested Intervals Property, yet is non-Archimedean.
> 2. Consider the sequence of closed bounded intervals $I_n := \left[n,\; \frac{1}{n} t^{-1}\right]$ for $n \in \mathbb{N}^+$ in $\mathbb{R}((t))$. Prove that $(I_n)_{n \ge 1}$ is nested ($I_1 \supseteq I_2 \supseteq I_3 \supseteq \dots$), yet $\bigcap_{n=1}^\infty I_n = \emptyset$! (Thus $\mathbb{R}((t))$ satisfies Shrinking-NIP while failing the General Nested Intervals Property!)

### Problem 10.4.5: The Heine–Borel Theorem for Closed Bounded Intervals

> [!abstract] Problem Statement
> A collection $\mathcal{U}$ of open intervals in an ordered field $F$ is called an **open cover** of a subset $K \subseteq F$ if $K \subseteq \bigcup_{I \in \mathcal{U}} I$.
> 1. Using the Least Upper Bound Property of $\mathbb{R}$, prove the **Heine–Borel Theorem**: every open cover $\mathcal{U}$ of a closed bounded interval $[a, b] \subseteq \mathbb{R}$ admits a finite subcover $I_1, \dots, I_m \in \mathcal{U}$ with $[a, b] \subseteq I_1 \cup \dots \cup I_m$. *(Consider $S := \{x \in [a, b] \mid [a, x] \text{ can be covered by finitely many sets in } \mathcal{U}\}$.)*
> 2. Exhibit an explicit open cover of $[0, 2] \cap \mathbb{Q}$ by open intervals in $\mathbb{Q}$ that admits **no** finite subcover, proving Heine–Borel fails in $\mathbb{Q}$.

### Problem 10.4.6: The Extreme Value Theorem via Bolzano–Weierstrass

> [!abstract] Problem Statement
> Let $f: [a, b] \to \mathbb{R}$ be continuous on a closed bounded interval $[a, b]$ ($a < b$).
> 1. Prove using Bolzano–Weierstrass that $f([a, b])$ is bounded in $\mathbb{R}$.
> 2. Letting $M := \sup f([a, b])$, prove using Bolzano–Weierstrass that there exists $c \in [a, b]$ such that $f(c) = M$ (and symmetrically, there exists $d \in [a, b]$ such that $f(d) = \inf f([a, b])$).

---

# 10.5 Categoricity of $\mathbb{R}$ — Uniqueness of the Complete Ordered Field

At the beginning of this chapter, we built two completely different set-theoretic incarnations of the real numbers:
- In $\mathbb{R}_D$, a real number is a **subset of $\mathbb{Q}$** (a Dedekind cut).
- In $\mathbb{R}_C$, a real number is an **equivalence class of rational Cauchy sequences** (a subset of $\mathbb{Q}^{\mathbb{N}}$).

As raw sets inside $\mathsf{ZFC}$, $\mathbb{R}_D$ and $\mathbb{R}_C$ are not equal at all—their elements do not even have the same set-theoretic type! Worse yet, what if a third mathematician comes along with a third construction—say, infinite decimal strings modulo $0.999\dots = 1$, or Eudoxus's almost-homomorphisms $\mathbb{Z} \to \mathbb{Z}$—and builds yet another complete ordered field $\mathbb{R}_E$? Could there exist *two genuinely non-isomorphic* complete ordered fields?

In 1872, Richard Dedekind settled this question once and for all with a theorem of astonishing force: **not only are any two complete ordered fields isomorphic, there is literally only ONE order-preserving field isomorphism between them!**

## Dedekind's Categoricity Theorem

> [!abstract] Definition: Order-Preserving Field Isomorphism
> Let $(F_1, +_1, \cdot_1, 0_1, 1_1, <_1)$ and $(F_2, +_2, \cdot_2, 0_2, 1_2, <_2)$ be ordered fields. A bijection $\Phi: F_1 \to F_2$ is called an **order-preserving field isomorphism** (or **ordered field isomorphism**) if for all $x, y \in F_1$:
> 1. $\Phi(x +_1 y) = \Phi(x) +_2 \Phi(y)$,
> 2. $\Phi(x \cdot_1 y) = \Phi(x) \cdot_2 \Phi(y)$,
> 3. $x <_1 y \implies \Phi(x) <_2 \Phi(y)$.

Notice that because $\Phi$ is a bijection and $<_1, <_2$ are total orders, Condition (3) automatically implies $x <_1 y \iff \Phi(x) <_2 \Phi(y)$ (by trichotomy: if $x = y$ then $\Phi(x) = \Phi(y)$; if $y <_1 x$ then $\Phi(y) <_2 \Phi(x)$). Also, any nonzero field homomorphism sends $0_1 \mapsto 0_2$ and $1_1 \mapsto 1_2$: from $\Phi(0_1) = \Phi(0_1 +_1 0_1) = \Phi(0_1) +_2 \Phi(0_1)$ we cancel to get $\Phi(0_1) = 0_2$; and from $\Phi(1_1) = \Phi(1_1 \cdot_1 1_1) = \Phi(1_1)^2$, since $\Phi$ is injective and $1_1 \neq 0_1$, we have $\Phi(1_1) \neq 0_2$, so dividing by $\Phi(1_1)$ gives $\Phi(1_1) = 1_2$.

> [!theorem] Theorem 10.5.1 (Dedekind's Categoricity Theorem for $\mathbb{R}$)
> Let $(F_1, +_1, \cdot_1, <_1)$ and $(F_2, +_2, \cdot_2, <_2)$ be any two complete ordered fields. Then there exists a **unique** order-preserving field isomorphism $\Phi: F_1 \xrightarrow{\sim} F_2$.

**Proof:**
We proceed in seven completely transparent steps, using the Archimedean Property and Density of $\mathbb{Q}$ established in Section 10.3 for every complete ordered field.

**Step 1 (Canonical Rational Embeddings):**
By Chapter 9, every ordered field has characteristic $0$ and therefore possesses a unique order-preserving field embedding $\iota_i: \mathbb{Q} \hookrightarrow F_i$ ($i \in \{1, 2\}$), characterized by $\iota_i(0) = 0_i$, $\iota_i(1) = 1_i$, $\iota_i(n) = 1_i +_i \dots +_i 1_i$ ($n$ times for $n \in \mathbb{N}^+$), $\iota_i(-n) = -\iota_i(n)$, and $\iota_i(p/q) = \iota_i(p)\cdot_i \iota_i(q)^{-1}$. Moreover, any field homomorphism $\Theta: F_1 \to F_2$ with $\Theta(1_1) = 1_2$ must satisfy $\Theta(\iota_1(n)) = \iota_2(n)$ for all $n \in \mathbb{N}$ by induction, hence $\Theta(\iota_1(-n)) = -\iota_2(n) = \iota_2(-n)$, and hence $\Theta(\iota_1(p/q)) = \iota_2(p)\iota_2(q)^{-1} = \iota_2(p/q)$ for every $q \in \mathbb{Q}$.

**Step 2 (Definition of $\Phi$):**
For each $x \in F_1$, define its rational lower cut
$$
L_x := \{q \in \mathbb{Q} \mid \iota_1(q) <_1 x\} \subseteq \mathbb{Q}.
$$
Let us check that the image $\iota_2(L_x) = \{\iota_2(q) \mid q \in L_x\} \subseteq F_2$ is nonempty and bounded above in $F_2$. By the Archimedean Property of $F_1$ (Theorem 10.3.2), there exist integers $m, n \in \mathbb{Z}$ such that $\iota_1(m) <_1 x <_1 \iota_1(n)$. Then $m \in L_x$, so $\iota_2(L_x) \neq \emptyset$. Furthermore, for every $q \in L_x$, we have $\iota_1(q) <_1 x <_1 \iota_1(n)$; since $\iota_1$ preserves and reflects order, $q < n$ in $\mathbb{Q}$, and applying $\iota_2$ yields $\iota_2(q) <_2 \iota_2(n)$. Thus $\iota_2(n)$ is an upper bound of $\iota_2(L_x)$ in $F_2$. Because $F_2$ is complete, we may define $\Phi: F_1 \to F_2$ by
$$
\Phi(x) := \sup_{F_2} \{\iota_2(q) \mid q \in \mathbb{Q},\; \iota_1(q) <_1 x\} = \sup_{F_2} \iota_2(L_x).
$$

> [!figure] Figure Placeholder: Figure 10.5 - Transporting a Rational Lower Cut Between Complete Ordered Fields
> *Aligned copies of $F_1$, $\mathbb{Q}$, and $F_2$ show which rationals lie below $x$ under $\iota_1$. Their images under $\iota_2$ determine $\Phi(x)$ as the supremum of $\iota_2(L_x)$ in $F_2$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch10 - The Real Numbers/fig_10_5_cut_transport/fig_10_5_cut_transport.webp`

**Step 3 ($\Phi$ Fixes $\mathbb{Q}$ and Strictly Preserves Order):**
First, let $r \in \mathbb{Q}$. Then $L_{\iota_1(r)} = \{q \in \mathbb{Q} \mid q < r\}$, so $\iota_2(r)$ is clearly an upper bound of $\iota_2(L_{\iota_1(r)})$. If $u \in F_2$ satisfies $u <_2 \iota_2(r)$, then by density of $\iota_2(\mathbb{Q})$ in $F_2$ (Theorem 10.3.4), there exists $q \in \mathbb{Q}$ with $u <_2 \iota_2(q) <_2 \iota_2(r)$. Then $q < r$, so $q \in L_{\iota_1(r)}$ and $\iota_2(q) >_2 u$, showing $u$ is not an upper bound. Therefore
$$
\Phi(\iota_1(r)) = \iota_2(r) \qquad \text{for all } r \in \mathbb{Q}.
$$
Next, suppose $x <_1 y$ in $F_1$. Applying density of $\iota_1(\mathbb{Q})$ in $F_1$ twice, pick $q_1 \in \mathbb{Q}$ with $x <_1 \iota_1(q_1) <_1 y$, and then pick $q_2 \in \mathbb{Q}$ with $\iota_1(q_1) <_1 \iota_1(q_2) <_1 y$. For every $q \in L_x$, we have $\iota_1(q) <_1 x <_1 \iota_1(q_1)$, so $q < q_1$ and $\iota_2(q) <_2 \iota_2(q_1)$; hence $\Phi(x) \le_2 \iota_2(q_1)$. Meanwhile, $q_2 \in L_y$, so $\iota_2(q_2) \le_2 \Phi(y)$. Chaining these inequalities gives
$$
\Phi(x) \le_2 \iota_2(q_1) <_2 \iota_2(q_2) \le_2 \Phi(y),
$$
proving $\Phi(x) <_2 \Phi(y)$! In particular, $\Phi$ is strictly order-preserving (hence injective, and by trichotomy $a <_1 b \iff \Phi(a) <_2 \Phi(b)$).

**Step 4 (Bijectivity via the Symmetric Map $\Psi$):**
By complete symmetry, define $\Psi: F_2 \to F_1$ by
$$
\Psi(y) := \sup_{F_1} \{\iota_1(q) \mid q \in \mathbb{Q},\; \iota_2(q) <_2 y\}.
$$
Observe that for any $x \in F_1$ and any $q \in \mathbb{Q}$, Step 3 gives
$$
\iota_2(q) <_2 \Phi(x) \iff \Phi(\iota_1(q)) <_2 \Phi(x) \iff \iota_1(q) <_1 x.
$$
Consequently,
$$
\Psi(\Phi(x)) = \sup_{F_1} \{\iota_1(q) \mid q \in \mathbb{Q},\; \iota_2(q) <_2 \Phi(x)\} = \sup_{F_1} \{\iota_1(q) \mid q \in \mathbb{Q},\; \iota_1(q) <_1 x\} = x,
$$
where the final equality holds by density of $\iota_1(\mathbb{Q})$ in $F_1$ (no element $u <_1 x$ can upper-bound $L_x$, because some rational sits between $u$ and $x$). By symmetry, $\Phi(\Psi(y)) = y$ for all $y \in F_2$. Hence $\Phi$ is a bijection with inverse $\Psi$.

**Step 5 (Preservation of Addition $\Phi(x +_1 y) = \Phi(x) +_2 \Phi(y)$):**
Let $x, y \in F_1$. We claim first that the rational lower cuts satisfy $L_{x +_1 y} = L_x + L_y := \{p + q \mid p \in L_x,\; q \in L_y\}$.
- If $p \in L_x$ and $q \in L_y$, then $\iota_1(p + q) = \iota_1(p) +_1 \iota_1(q) <_1 x +_1 y$, so $p + q \in L_{x +_1 y}$.
- Conversely, let $r \in L_{x +_1 y}$, so $\delta := (x +_1 y) -_1 \iota_1(r) >_1 0_1$. By density of $\iota_1(\mathbb{Q})$ in $F_1$, pick $p \in \mathbb{Q}$ with $x -_1 \delta <_1 \iota_1(p) <_1 x$, so $p \in L_x$. Set $q := r - p \in \mathbb{Q}$. Then
  $$
  \iota_1(q) = \iota_1(r) -_1 \iota_1(p) <_1 \iota_1(r) -_1 (x -_1 \delta) = \iota_1(r) -_1 x +_1 (x +_1 y -_1 \iota_1(r)) = y,
  $$
  so $q \in L_y$ and $r = p + q \in L_x + L_y$!

Therefore $\Phi(x +_1 y) = \sup_{F_2} (\iota_2(L_x) +_2 \iota_2(L_y))$. Clearly every $p \in L_x$ and $q \in L_y$ satisfy $\iota_2(p) +_2 \iota_2(q) \le_2 \Phi(x) +_2 \Phi(y)$, so $\Phi(x +_1 y) \le_2 \Phi(x) +_2 \Phi(y)$. On the other hand, given any $\varepsilon >_2 0_2$ in $F_2$, the $\varepsilon$-characterization yields $p \in L_x$ and $q \in L_y$ with $\iota_2(p) >_2 \Phi(x) -_2 \frac{\varepsilon}{2}$ and $\iota_2(q) >_2 \Phi(y) -_2 \frac{\varepsilon}{2}$, whence
$$
\Phi(x +_1 y) \ge_2 \iota_2(p) +_2 \iota_2(q) >_2 \Phi(x) +_2 \Phi(y) -_2 \varepsilon.
$$
Since $\varepsilon >_2 0_2$ is arbitrary, we cannot have $\Phi(x +_1 y) <_2 \Phi(x) +_2 \Phi(y)$, so $\Phi(x +_1 y) = \Phi(x) +_2 \Phi(y)$. In particular, since $\Phi(0_1) = 0_2$, we immediately obtain $\Phi(-x) = -\Phi(x)$ for every $x \in F_1$.

**Step 6 (Preservation of Multiplication $\Phi(x \cdot_1 y) = \Phi(x) \cdot_2 \Phi(y)$):**
First assume $x >_1 0_1$ and $y >_1 0_1$ (so $\Phi(x) >_2 0_2$ and $\Phi(y) >_2 0_2$). Define the positive rational lower cuts $L_x^+ := L_x \cap \mathbb{Q}^+$ and $L_y^+ := L_y \cap \mathbb{Q}^+$. By density of $\iota_1(\mathbb{Q})$, both $L_x^+$ and $L_y^+$ are nonempty, and because every nonpositive element lies below every positive element, we have $\Phi(x) = \sup_{F_2} \iota_2(L_x^+)$, $\Phi(y) = \sup_{F_2} \iota_2(L_y^+)$, and $\Phi(x \cdot_1 y) = \sup_{F_2} \iota_2(L_{x \cdot_1 y}^+)$.

We verify $L_{x \cdot_1 y}^+ = L_x^+ \cdot L_y^+ := \{pq \mid p \in L_x^+,\; q \in L_y^+\}$:
- If $p \in L_x^+$ and $q \in L_y^+$, then $0_1 <_1 \iota_1(p) <_1 x$ and $0_1 <_1 \iota_1(q) <_1 y$, so $\iota_1(pq) <_1 x \cdot_1 y$ and $pq \in L_{x \cdot_1 y}^+$.
- Conversely, if $r \in L_{x \cdot_1 y}^+$, then $0_1 <_1 \iota_1(r) y^{-1} <_1 x$. By density of $\iota_1(\mathbb{Q})$ in $F_1$, pick $p \in \mathbb{Q}$ with $\iota_1(r) y^{-1} <_1 \iota_1(p) <_1 x$. Then $p > 0$ (so $p \in L_x^+$), and setting $q := r / p \in \mathbb{Q}^+$ gives
  $$
  \iota_1(q) = \iota_1(r)\iota_1(p)^{-1} <_1 \iota_1(r)\big(\iota_1(r) y^{-1}\big)^{-1} = y,
  $$
  so $q \in L_y^+$ and $r = pq \in L_x^+ \cdot L_y^+$.

Thus $\Phi(x \cdot_1 y) = \sup_{F_2} (\iota_2(L_x^+) \cdot_2 \iota_2(L_y^+))$. For all $p \in L_x^+$ and $q \in L_y^+$, we have $\iota_2(p)\iota_2(q) \le_2 \Phi(x)\Phi(y)$, so $\Phi(x \cdot_1 y) \le_2 \Phi(x) \cdot_2 \Phi(y)$. Suppose for contradiction that strict inequality $\Phi(x \cdot_1 y) <_2 \Phi(x) \cdot_2 \Phi(y)$ held, and pick $u \in F_2$ strictly between them: $\Phi(x \cdot_1 y) <_2 u <_2 \Phi(x) \cdot_2 \Phi(y)$. Then $u \cdot_2 \Phi(y)^{-1} <_2 \Phi(x)$, so there exists $p \in L_x^+$ with $\iota_2(p) >_2 u \cdot_2 \Phi(y)^{-1}$. Rearranging gives $u \cdot_2 \iota_2(p)^{-1} <_2 \Phi(y)$, so there exists $q \in L_y^+$ with $\iota_2(q) >_2 u \cdot_2 \iota_2(p)^{-1}$. Multiplying by $\iota_2(p) >_2 0_2$ gives
$$
\iota_2(pq) = \iota_2(p) \cdot_2 \iota_2(q) >_2 u >_2 \Phi(x \cdot_1 y),
$$
contradicting $\iota_2(pq) \le_2 \Phi(x \cdot_1 y)$! Hence $\Phi(x \cdot_1 y) = \Phi(x) \cdot_2 \Phi(y)$ whenever $x, y >_1 0_1$.

Finally, extend to arbitrary signs using $\Phi(0_1) = 0_2$ and $\Phi(-z) = -\Phi(z)$: if $x = 0_1$ or $y = 0_1$, both sides equal $0_2$; if $x <_1 0_1$ and $y >_1 0_1$, then
$$
\Phi(x \cdot_1 y) = \Phi(-((-x) \cdot_1 y)) = -\Phi((-x) \cdot_1 y) = -(\Phi(-x) \cdot_2 \Phi(y)) = -((-\Phi(x)) \cdot_2 \Phi(y)) = \Phi(x) \cdot_2 \Phi(y),
$$
and the remaining two cases ($x >_1 0_1 >_1 y$ and $x, y <_1 0_1$) follow identically!

**Step 7 (Uniqueness of $\Phi$):**
Suppose $\Theta: F_1 \to F_2$ is *any* order-preserving field isomorphism. By Step 1, $\Theta(\iota_1(q)) = \iota_2(q) = \Phi(\iota_1(q))$ for every $q \in \mathbb{Q}$. Now let $x \in F_1$ be arbitrary, and suppose for contradiction that $\Theta(x) \neq \Phi(x)$.
- If $\Theta(x) <_2 \Phi(x)$, by density of $\iota_2(\mathbb{Q})$ in $F_2$ there exists $q \in \mathbb{Q}$ with $\Theta(x) <_2 \iota_2(q) <_2 \Phi(x)$. Since $\iota_2(q) = \Phi(\iota_1(q)) <_2 \Phi(x)$ and $\Phi$ reflects order, we get $\iota_1(q) <_1 x$. Applying the order-preserving map $\Theta$ yields $\iota_2(q) = \Theta(\iota_1(q)) <_2 \Theta(x)$, contradicting $\Theta(x) <_2 \iota_2(q)$!
- If $\Phi(x) <_2 \Theta(x)$, a completely symmetric argument picks $q \in \mathbb{Q}$ with $\Phi(x) <_2 \iota_2(q) <_2 \Theta(x)$, forcing $x <_1 \iota_1(q)$ via $\Phi$ and hence $\Theta(x) <_2 \iota_2(q)$ via $\Theta$, contradiction!

Therefore $\Theta(x) = \Phi(x)$ for every $x \in F_1$, proving uniqueness. $\blacksquare$

> [!theorem] Corollary 10.5.2 (Canonical Equivalence of Constructions)
> The Dedekind-cut real numbers $\mathbb{R}_D$ and the Cauchy-sequence real numbers $\mathbb{R}_C$ are canonically isomorphic via a unique order-preserving field isomorphism $\Phi: \mathbb{R}_D \xrightarrow{\sim} \mathbb{R}_C$.

**Proof:**
By Theorem 10.1.6, $\mathbb{R}_D$ is a complete ordered field. By Theorems 10.2.5 and 10.2.6, $\mathbb{R}_C$ is an Archimedean, Cauchy-complete ordered field, so by Theorem 10.4.2 it is also a complete ordered field. Applying Dedekind's Categoricity Theorem (Theorem 10.5.1) immediately yields a unique order-preserving field isomorphism $\Phi: \mathbb{R}_D \xrightarrow{\sim} \mathbb{R}_C$. $\blacksquare$

What a liberating theorem! Corollary 10.5.2 guarantees that once we have proved existence of a complete ordered field (which we did *twice*!), we may safely forget whether a real number is "really" a Dedekind cut or an equivalence class of Cauchy sequences and speak simply of **the** real numbers $\mathbb{R}$. Let us trace $\Phi: \mathbb{R}_D \xrightarrow{\sim} \mathbb{R}_C$ concretely on $\sqrt{2}$ to see the two worlds snap together seamlessly!

> [!example] Example: Tracing the Unique Isomorphism $\Phi: \mathbb{R}_D \xrightarrow{\sim} \mathbb{R}_C$ on $\sqrt{2}$
> Let $\alpha := \{q \in \mathbb{Q} \mid q \le 0 \lor q^2 < 2\} \in \mathbb{R}_D$ be the Dedekind cut from Section 10.1, and let $[(a_n)] \in \mathbb{R}_C$ be the equivalence class of Heron's sequence ($a_0 = 2$, $a_{n+1} = \frac{1}{2}(a_n + 2/a_n)$) from Section 10.2. Verify that the unique order-preserving field isomorphism $\Phi: \mathbb{R}_D \xrightarrow{\sim} \mathbb{R}_C$ sends $\alpha$ to $[(a_n)]$, both algebraically and directly from the supremum formula in Theorem 10.5.1.

**Solution:**
Let $\iota_D(q) = q^*$ and $\iota_C(q) = [(q, q, \dots)]$ denote the canonical embeddings of $\mathbb{Q}$ into $\mathbb{R}_D$ and $\mathbb{R}_C$.

**Algebraic verification:** In Section 10.1, we proved $\alpha > 0^*$ and $\alpha \cdot \alpha = 2^* = \iota_D(2)$. Because $\Phi$ is an order-preserving field isomorphism fixing $\mathbb{Q}$, we obtain $\Phi(\alpha) > \Phi(0^*) = 0$ and
$$
\Phi(\alpha)^2 = \Phi(\alpha \cdot \alpha) = \Phi(\iota_D(2)) = \iota_C(2).
$$
In Section 10.2, we proved $a_n > 1$ for all $n \in \mathbb{N}$ (so $[(a_n)] > 0$ in $\mathbb{R}_C$) and $[(a_n)]^2 = \iota_C(2)$. By uniqueness of positive square roots in the complete ordered field $\mathbb{R}_C$ (Theorem 10.3.5), we conclude immediately that $\Phi(\alpha) = [(a_n)]$.

**Direct verification via the supremum formula:** By Step 2 of Theorem 10.5.1,
$$
\Phi(\alpha) = \sup_{\mathbb{R}_C} \{\iota_C(q) \mid q \in \mathbb{Q},\; q^* < \alpha\}.
$$
Observe that $q^* < \alpha \iff q \in \alpha$ (if $q \in \alpha$, then every $r < q$ lies in $\alpha$ by downward closure while $q \in \alpha \setminus q^*$, so $q^* \subsetneq \alpha$; conversely, if $q^* \subsetneq \alpha$ and $q \notin \alpha$, then every $p \in \alpha$ satisfies $p < q$ by Lemma 10.1.1(1), giving $\alpha \subseteq q^*$, contradiction!). Thus
$$
\Phi(\alpha) = \sup_{\mathbb{R}_C} \{\iota_C(q) \mid q \in \alpha\}.
$$
Let us check directly that $[(a_n)]$ satisfies the two conditions of the supremum in $\mathbb{R}_C$:
1. *Upper bound:* For any $q \in \alpha$, if $q \le 0$ then $\iota_C(q) \le 0 < [(a_n)]$. If $q > 0$, then $q^2 < 2$; since $a_n^2 > 2$ and $a_n, q > 0$, we have $a_n - q = \frac{a_n^2 - q^2}{a_n + q} > \frac{2 - q^2}{2 + 2} = \frac{2 - q^2}{4} > 0$ for every $n \in \mathbb{N}$ (using $a_n \le 2$ and $q < 2$). Taking $\delta := \frac{2 - q^2}{4} \in \mathbb{Q}^+$ shows $[(a_n)] - \iota_C(q) > 0$, i.e., $\iota_C(q) < [(a_n)]$.
2. *Least upper bound:* Let $\varepsilon > 0$ in $\mathbb{R}_C$ be arbitrary. Recall from Section 10.2 that the decimal truncation sequence $b_n = \max\{k/10^n \mid k^2 < 2 \cdot 10^{2n}\}$ satisfies $b_n \in \alpha$ for every $n \in \mathbb{N}$ and $[(b_n)] = [(a_n)]$! By the Rational Approximation Lemma (Theorem 10.2.5(4)), there exists $N \in \mathbb{N}$ such that $|[(a_n)] - \iota_C(b_N)| = |[(b_n)] - \iota_C(b_N)| < \varepsilon$, giving $\iota_C(b_N) > [(a_n)] - \varepsilon$ with $b_N \in \alpha$.

By the $\varepsilon$-characterization, $\sup_{\mathbb{R}_C} \{\iota_C(q) \mid q \in \alpha\} = [(a_n)]$, confirming $\Phi(\alpha) = [(a_n)]$ directly! $\blacksquare$

## Algebraic Rigidity and the Second-Order Nature of Completeness

Dedekind's Categoricity Theorem states that there is a unique **order-preserving** field automorphism of $\mathbb{R}$, namely the identity map $\mathrm{id}_{\mathbb{R}}$. Now ask a daring algebraic question: what if we *drop* the requirement that an automorphism preserve the order $<$? Could there exist a clever, bizarre field automorphism $\varphi: \mathbb{R} \to \mathbb{R}$ that scrambles the order relation while still obeying $\varphi(x + y) = \varphi(x) + \varphi(y)$ and $\varphi(xy) = \varphi(x)\varphi(y)$?

Astonishingly, the answer is **no**! Inside $\mathbb{R}$, the order relation $<$ is *algebraically definable* from multiplication alone via squares—and therefore **every** field automorphism of $\mathbb{R}$ is *automatically* order-preserving and hence equal to the identity!

> [!example] Example: Algebraic Rigidity of the Real Field ($\mathrm{Aut}_{\mathrm{field}}(\mathbb{R}) = \{\mathrm{id}_{\mathbb{R}}\}$)
> Prove that the only field automorphism $\varphi: (\mathbb{R}, +, \cdot) \xrightarrow{\sim} (\mathbb{R}, +, \cdot)$ (with **no** assumption of continuity or order preservation!) is the identity map $\mathrm{id}_{\mathbb{R}}$.

**Solution:**
Let $\varphi: \mathbb{R} \to \mathbb{R}$ be any field automorphism. The entire miracle rests on a single algebraic characterization of positivity in $\mathbb{R}$: for any $u \in \mathbb{R}$,
$$
u > 0 \iff \exists y \in \mathbb{R} \setminus \{0\} \text{ such that } u = y^2.
$$
Indeed, if $u = y^2$ with $y \neq 0$, then $u > 0$ in any ordered field; conversely, if $u > 0$, then by Theorem 10.3.5, $y := \sqrt{u} \in \mathbb{R} \setminus \{0\}$ satisfies $y^2 = u$!

Now let $x, z \in \mathbb{R}$ with $x < z$. Then $z - x > 0$, so there exists $y \in \mathbb{R} \setminus \{0\}$ with $z - x = y^2$. Because $\varphi$ is a field automorphism, $\varphi(0) = 0$ and $\varphi$ is injective, whence $\varphi(y) \neq 0$. Applying $\varphi$ yields
$$
\varphi(z) - \varphi(x) = \varphi(z - x) = \varphi(y^2) = (\varphi(y))^2 > 0,
$$
and therefore $\varphi(x) < \varphi(z)$!

Thus $\varphi$ is **automatically** an order-preserving field automorphism of $\mathbb{R}$! Since $\mathrm{id}_{\mathbb{R}}: \mathbb{R} \to \mathbb{R}$ is also an order-preserving field automorphism, the Uniqueness clause of Dedekind's Categoricity Theorem (Theorem 10.5.1, with $F_1 = F_2 = \mathbb{R}$) forces $\varphi = \mathrm{id}_{\mathbb{R}}$. Hence $\mathrm{Aut}_{\mathrm{field}}(\mathbb{R}) = \{\mathrm{id}_{\mathbb{R}}\}$! $\blacksquare$

Pause to marvel at how rigidly locked together the algebra and order of $\mathbb{R}$ are! In Chapter 11, we will see a dramatic contrast when we adjoin $i = \sqrt{-1}$ to build $\mathbb{C}$: complex conjugation $a + bi \mapsto a - bi$ is a nontrivial continuous automorphism of $\mathbb{C}$, and with the Axiom of Choice $\mathbb{C}$ admits $2^{\mathfrak{c}}$ wild, discontinuous field automorphisms. Likewise, if you drop multiplication and look only at the additive group $(\mathbb{R}, +)$, Problem 10.5.5 shows there are $2^{\mathfrak{c}}$ wild additive automorphisms! It is the full marriage of addition, multiplication, and completeness that freezes $\mathbb{R}$ into absolute rigidity.

> [!note] Second-Order Categoricity vs. First-Order Non-Standard Reals $\mathbb{R}^*$
> Recall a profound metamathematical echo from Chapters 2 and 4! In Chapter 4, we proved **Dedekind's Categoricity Theorem for $\mathbb{N}$**: any two models of the second-order Peano axioms are uniquely isomorphic. Yet in Chapter 2, the Compactness Theorem and Löwenheim–Skolem Theorem showed that *no* first-order theory with an infinite model can ever be categorical!
>
> Exactly the same phenomenon governs $\mathbb{R}$! Why does Theorem 10.5.1 pin down $\mathbb{R}$ uniquely up to isomorphism? Because the Least Upper Bound Axiom is a **second-order** sentence:
> $$
> \forall S \subseteq \mathbb{R}\; \big((S \neq \emptyset \land \exists u\; \forall x \in S\; (x \le u)) \to \exists v\; (\forall x \in S\; (x \le v) \land \forall w\; (\forall x \in S\; (x \le w) \to v \le w))\big),
> $$
> quantifying over the *entire power set* $\mathcal{P}(\mathbb{R})$! If we step back into first-order logic in the language $\mathcal{L}_{\mathrm{OF}} = \{+, \cdot, 0, 1, <\}$ and take the complete first-order theory $\mathrm{Th}(\mathbb{R}, +, \cdot, 0, 1, <)$ (which includes the first-order schema of **real closed fields**, expressing LUB only for *first-order definable* subsets of $\mathbb{R}$), then the Compactness Theorem of Chapter 2 immediately constructs **non-standard real fields** $\mathbb{R}^*$ that satisfy every single first-order sentence true in $\mathbb{R}$, yet contain positive **infinitesimals** $\varepsilon > 0$ with $\varepsilon < 1/n$ for all $n \in \mathbb{N}^+$ (and infinite elements $\varepsilon^{-1} > n$ for all $n \in \mathbb{N}$)! These non-standard reals—the foundation of Abraham Robinson's non-standard analysis—are non-Archimedean and non-isomorphic to $\mathbb{R}$, reminding us once again of the sharp boundary between first-order expressibility and full second-order set theory!

## 10.5 Exercises

### Problem 10.5.1: Every Nonzero Ring Endomorphism of $\mathbb{R}$ is the Identity

> [!abstract] Problem Statement
> Suppose $\varphi: \mathbb{R} \to \mathbb{R}$ is a nonzero ring endomorphism—meaning $\varphi(x + y) = \varphi(x) + \varphi(y)$ and $\varphi(xy) = \varphi(x)\varphi(y)$ for all $x, y \in \mathbb{R}$, and $\varphi$ is not identically zero—with **no** assumption of surjectivity, continuity, or order preservation. Prove that $\varphi = \mathrm{id}_{\mathbb{R}}$.

### Problem 10.5.2: Maximality of $\mathbb{R}$ Among Archimedean Ordered Fields

> [!abstract] Problem Statement
> Let $(F, +_F, \cdot_F, <_F)$ be *any* **Archimedean** ordered field (not assumed complete).
> 1. Prove that the canonical rational subfield $\iota_F(\mathbb{Q})$ is dense in $F$: whenever $x <_F y$ in $F$, there exists $q \in \mathbb{Q}$ such that $x <_F \iota_F(q) <_F y$.
> 2. Prove that there exists a **unique** order-preserving field embedding $\Phi: F \hookrightarrow \mathbb{R}$.
> 3. Deduce that $\mathbb{R}$ is, up to isomorphism, the unique *maximal* Archimedean ordered field (meaning no proper ordered-field extension of $\mathbb{R}$ can be Archimedean).

### Problem 10.5.3: Non-Archimedean Fields Cannot Order-Embed into $\mathbb{R}$

> [!abstract] Problem Statement
> 1. Prove that no non-Archimedean ordered field—for instance, the field $\mathbb{Q}(t)$ of rational functions or $\mathbb{Q}((t))$ of formal Laurent series ordered with $0 < t < q$ for all $q \in \mathbb{Q}^+$—admits an **order-preserving** field embedding into $\mathbb{R}$.
> 2. On the other hand, using the existence of transcendental real numbers (Problem 10.3.6), prove that $\mathbb{Q}(t)$ **does** admit a purely algebraic (non-order-preserving) field embedding into $\mathbb{R}$!

### Problem 10.5.4: Field Rigidity Alone Does Not Characterize $\mathbb{R}$

> [!abstract] Problem Statement
> Compute the field automorphism groups $\mathrm{Aut}_{\mathrm{field}}(F)$ of the following three subfields of $\mathbb{R}$:
> 1. $F = \mathbb{Q}$,
> 2. $F = \mathbb{Q}(\sqrt{2}) = \{a + b\sqrt{2} \mid a, b \in \mathbb{Q}\}$,
> 3. $F = \mathbb{Q}(\sqrt[3]{2}) = \{a + b\sqrt[3]{2} + c\sqrt[3]{4} \mid a, b, c \in \mathbb{Q}\}$.
>
> Conclude that having a trivial field automorphism group ($\mathrm{Aut}_{\mathrm{field}}(F) = \{\mathrm{id}_F\}$) does **not** force an ordered field $F$ to be complete or even uncountable.

### Problem 10.5.5: Wild Additive Automorphisms of $\mathbb{R}$ via a Hamel Basis

> [!abstract] Problem Statement
> View $\mathbb{R}$ as a vector space over the field $\mathbb{Q}$.
> 1. Using Zorn's Lemma (Chapter 6), prove that $\mathbb{R}$ possesses a $\mathbb{Q}$-vector space basis $\mathcal{B}$ (called a **Hamel basis** of $\mathbb{R}$ over $\mathbb{Q}$), and prove that $|\mathcal{B}| = \mathfrak{c}$.
> 2. Prove that every bijection $\sigma: \mathcal{B} \to \mathcal{B}$ (or more generally, every assignment $b \mapsto c_b b$ with $c_b \in \mathbb{Q} \setminus \{0\}$) extends uniquely to an additive group automorphism $f: (\mathbb{R}, +) \xrightarrow{\sim} (\mathbb{R}, +)$ satisfying Cauchy's functional equation $f(x + y) = f(x) + f(y)$.
> 3. Exhibit explicitly a discontinuous additive automorphism of $(\mathbb{R}, +)$, and prove that $(\mathbb{R}, +)$ admits $2^{\mathfrak{c}}$ distinct group automorphisms—contrasting sharply with $|\mathrm{Aut}_{\mathrm{field}}(\mathbb{R})| = 1$.

### Problem 10.5.6: Automorphisms of the Ordered Additive Group $(\mathbb{R}, +, <)$

> [!abstract] Problem Statement
> Let $f: \mathbb{R} \to \mathbb{R}$ be an **order-preserving** additive group automorphism (so $f(x + y) = f(x) + f(y)$ and $x < y \implies f(x) < f(y)$ for all $x, y \in \mathbb{R}$, without assuming $f$ preserves multiplication).
> 1. Prove that there exists a unique real constant $c > 0$ such that $f(x) = cx$ for all $x \in \mathbb{R}$.
> 2. Identify the exact additional algebraic axiom of $\mathbb{R}$ (lost when moving from $(\mathbb{R}, +, \cdot, <)$ to $(\mathbb{R}, +, <)$) that collapses the family $\{x \mapsto cx \mid c > 0\}$ down to the single map $\mathrm{id}_{\mathbb{R}}$.

---

# Skeleton Index

## 10.1 Construction of $\mathbb{R}$ via Dedekind Cuts

### Dedekind Cuts and the Order Structure
- Explain the conceptual idea behind Dedekind's construction of $\mathbb{R}$ from $\mathbb{Q}$.
- Define a **Dedekind cut** $\alpha \subseteq \mathbb{Q}$ and the set $\mathbb{R}_D$; justify why $\mathbb{R}_D$ is a set in $\mathsf{ZFC}$.
- State and prove Lemma 10.1.1 (Separation Property of Cuts).
- Define a **rational cut** $q^*$ and verify that $q^* \in \mathbb{R}_D$.
- Verify that $\alpha = \{q \in \mathbb{Q} \mid q \le 0 \lor q^2 < 2\}$ is a Dedekind cut that does not equal any rational cut $q^*$.
- Define the order relation $\le$ and $<$ on $\mathbb{R}_D$.
- State and prove Proposition 10.1.2 (Total Order on $\mathbb{R}_D$).
- State and prove Theorem 10.1.3 (Dedekind Completeness / Least Upper Bound Property of $\mathbb{R}_D$).

### Addition and the Gap Lemma
- Define addition $\alpha + \beta$ on $\mathbb{R}_D$.
- State and prove Lemma 10.1.4 (The Strong Gap Lemma).
- Define the **additive inverse** $-\alpha$ of a Dedekind cut, and explain the rational-cut boundary trap that arises if one naively negates the complement $\mathbb{Q} \setminus \alpha$.
- **Worked Example (Computing the Additive Inverse of a Rational Cut):** Let $q \in \mathbb{Q}$ and let $q^* = \{p \in \mathbb{Q} \mid p < q\}$ be the corresponding rational cut. Compute $-q^*$ directly from the definition of $-\alpha$ and verify that $-q^* = (-q)^*$, while verifying that the naive set $N_q := \{-s \mid s \in \mathbb{Q} \setminus q^*\}$ is not a Dedekind cut.
- State and prove Theorem 10.1.5 (Additive Group Structure of $\mathbb{R}_D$).

### Multiplication and the Complete Ordered Field $\mathbb{R}_D$
- Analyze why multiplying all pairs of elements from two cuts fails to define cut multiplication, and state the definition of multiplication $\alpha \cdot \beta$ on $\mathbb{R}_D$ across all sign cases (highlighting the zero-cut boundary subtlety).
- **Worked Example (Verifying $\alpha \cdot \alpha = 2^*$ Directly in $\mathbb{R}_D$):** Let $\alpha := \{q \in \mathbb{Q} \mid q \le 0 \lor q^2 < 2\} \in \mathbb{R}_D$. Prove directly from the definition of cut multiplication that $\alpha \cdot \alpha = 2^*$.
- Define the **multiplicative inverse** $\alpha^{-1}$ for $\alpha \neq 0^*$ in $\mathbb{R}_D$.
- State and prove Theorem 10.1.6 ($\mathbb{R}_D$ is a Complete Ordered Field, together with the canonical embedding $\iota: \mathbb{Q} \hookrightarrow \mathbb{R}_D$).
- Complete Problems 10.1.1–10.1.6 in Section 10.1 Exercises.

## 10.2 Construction of $\mathbb{R}$ via Cauchy Sequences

### The Ring of Rational Cauchy Sequences and the Null Ideal
- Explain the conceptual motivation for constructing $\mathbb{R}$ via Cauchy sequences rather than Dedekind cuts alone.
- Define the set $\mathcal{C}$ of rational Cauchy sequences.
- State and prove Lemma 10.2.1 (Boundedness of Rational Cauchy Sequences).
- State and prove Proposition 10.2.2 ($\mathcal{C}$ is a Commutative Ring with Unity).
- Define the set $\mathcal{N}$ of **null sequences**, and verify that $\mathcal{N}$ is a proper ideal of $\mathcal{C}$.
- State and prove Lemma 10.2.3 (Non-Null Separation Lemma).

### The Quotient Field $\mathbb{R}_C$ and Its Order
- Define the equivalence relation $\sim$ on $\mathcal{C}$, the quotient set $\mathbb{R}_C := \mathcal{C} / \!\sim$, and its addition and multiplication operations.
- State and prove Theorem 10.2.4 ($\mathbb{R}_C$ is a Field).
- Define the positive cone $P$ and order relation $<$ on $\mathbb{R}_C$.
- **Worked Example (Testing Positivity and Exposing the Naive Eventual-Positivity Trap):** Consider the rational Cauchy sequences $a_n := \frac{1}{n + 1}$, $c_n := \frac{(-1)^n}{n + 1}$, and $d_n := \frac{1}{2} - \frac{1}{n + 1}$ ($n \in \mathbb{N}$). Determine the sign ($> 0$, $= 0$, or $< 0$) of $[(a_n)]$, $[(c_n)]$, and $[(d_n)]$ in $\mathbb{R}_C$, and explain precisely why the naive criterion "$\exists N \in \mathbb{N}$ such that $\forall n \ge N,\; x_n > 0$" fails to define a valid order on $\mathbb{R}_C$.
- State and prove Theorem 10.2.5 ($\mathbb{R}_C$ is an Archimedean Ordered Field with canonical embedding $\iota: \mathbb{Q} \hookrightarrow \mathbb{R}_C$, Rational Approximation Lemma, and Density of $\mathbb{Q}$).

### Cauchy Completeness of $\mathbb{R}_C$
- State and prove Theorem 10.2.6 (Cauchy Completeness of $\mathbb{R}_C$).
- **Worked Example (Heron's Sequence and Decimal Truncations Represent the Same Element of $\mathbb{R}_C$):** Define $(a_n)_{n \in \mathbb{N}}$ by $a_0 := 2$ and $a_{n+1} := \frac{1}{2}\!\left(a_n + \frac{2}{a_n}\right)$, and define $(b_n)_{n \in \mathbb{N}}$ by $b_n := \max\left\{\frac{k}{10^n} \;\middle|\; k \in \mathbb{N},\; k^2 < 2 \cdot 10^{2n}\right\}$. Prove that $(a_n), (b_n) \in \mathcal{C}$, that $[(a_n)] = [(b_n)]$ in $\mathbb{R}_C$, and that $[(a_n)]^2 = \iota(2)$.
- Complete Problems 10.2.1–10.2.6 in Section 10.2 Exercises.

## 10.3 Fundamental Properties of the Continuum

### The Complete Ordered Field Axioms and the Archimedean Property
- Define a **complete ordered field**.
- State and prove Proposition 10.3.1 (Greatest Lower Bound Property and $\varepsilon$-Characterization of Suprema and Infima).
- State and prove Theorem 10.3.2 (Archimedean Property of $\mathbb{R}$).
- **Worked Example (Computing $\sup$ and $\inf$ via the $\varepsilon$-Characterization):** Consider $A := \left\{\frac{2n - 1}{n + 1} - \frac{1}{m} \;\middle|\; m, n \in \mathbb{N}^+\right\} \subseteq \mathbb{R}$. Prove that $A$ is bounded, and determine $\sup A$ and $\inf A$ rigorously using the $\varepsilon$-characterization.
- State and prove Corollary 10.3.3 (Existence and Uniqueness of the Floor Function).

### Density of $\mathbb{Q}$, Positive $n$-th Roots, and Density of Irrationals
- State and prove Theorem 10.3.4 (Density of $\mathbb{Q}$ in $\mathbb{R}$).
- State and prove Theorem 10.3.5 (Existence and Uniqueness of Positive $n$-th Roots).
- State and prove Corollary 10.3.6 (Density of Irrationals in $\mathbb{R}$).

### Base-$b$ and Decimal Representations
- Define the value of an infinite base-$b$ expansion ($b \ge 2$) as a supremum in $\mathbb{R}$, and justify rigorously the evaluation of $0.999\dots$.
- State and prove Theorem 10.3.7 (Existence and Exact Non-Uniqueness of Base-$b$ Expansions).

### Uncountability of $\mathbb{R}$ and the Cardinality of the Continuum
- State Theorem 10.3.8 (Uncountability of $\mathbb{R}$) and give two completely independent proofs (Cantor's 1891 Diagonal Argument and Cantor's 1874 Nested Intervals Proof).
- State and prove Theorem 10.3.9 (Cardinality of the Continuum).
- **Worked Example (Equinumerosity of $(0, 1)$, $[0, 1]$, $\mathbb{R}$, and $\mathbb{R} \setminus \mathbb{Q}$):** Prove without using calculus or trigonometric functions that $|(0, 1)| = |[0, 1]| = |\mathbb{R}| = |\mathbb{R} \setminus \mathbb{Q}| = \mathfrak{c}$.
- Complete Problems 10.3.1–10.3.6 in Section 10.3 Exercises.

## 10.4 Equivalent Formulations of Completeness

### Sequences, Monotonicity, and Intervals in an Ordered Field
- Define sequence convergence, bounded sequences, monotone sequences, subsequences, Cauchy sequences, and nested closed bounded intervals in an arbitrary ordered field $F$; verify uniqueness of limits and the Order Limit Lemma in $F$.
- State and prove Lemma 10.4.1 (Peak-Point Lemma / Monotone Subsequence Theorem).
- **Worked Example (Tracing Peak Indices and Monotone Subsequences):** For each of the sequences $a_n := \frac{(-1)^n}{n + 1}$, $b_n := 1 - \frac{1}{n + 1}$, and $c_n := (-1)^n \!\left(1 - \frac{1}{n + 1}\right)$ ($n \in \mathbb{N}$) in $\mathbb{Q}$, determine the exact set $P$ of peak indices and write down the monotone subsequence produced by Lemma 10.4.1.

### The Five-Way Equivalence of Completeness
- State and prove Theorem 10.4.2 (Five-Way Equivalence of Completeness in an Ordered Field $F$: LUB, MCT, BW, Archimedean + NIP [both general and shrinking-length], and Archimedean + Cauchy Completeness).
- Analyze which of the five completeness principles automatically imply the Archimedean Property and which require it as an explicit hypothesis.
- **Worked Example (A Cauchy-Complete Non-Archimedean Ordered Field — Formal Laurent Series $\mathbb{Q}((t))$):** Let $\mathbb{Q}((t))$ be the field of formal Laurent series over $\mathbb{Q}$, ordered by declaring a nonzero series positive iff its lowest-degree coefficient is positive in $\mathbb{Q}$. Prove that (1) $\mathbb{Q}((t))$ is a non-Archimedean ordered field (hence fails LUB, MCT, and BW), and (2) every Cauchy sequence in $\mathbb{Q}((t))$ converges to a limit in $\mathbb{Q}((t))$ (so $\mathbb{Q}((t))$ is Cauchy complete and satisfies Shrinking-NIP).

### An Analytic Landmark: The Intermediate Value Theorem
- Define continuity of $f: [a, b] \to \mathbb{R}$ on a closed bounded interval.
- State and prove Theorem 10.4.3 (Intermediate Value Theorem), and explain why it fails over $\mathbb{Q}$.
- Complete Problems 10.4.1–10.4.6 in Section 10.4 Exercises.

## 10.5 Categoricity of $\mathbb{R}$ — Uniqueness of the Complete Ordered Field

### Dedekind's Categoricity Theorem
- Define an **order-preserving field isomorphism** between two ordered fields.
- State and prove Theorem 10.5.1 (Dedekind's Categoricity Theorem for $\mathbb{R}$).
- State and prove Corollary 10.5.2 (Canonical Equivalence of Constructions: $\mathbb{R}_D \cong \mathbb{R}_C$).
- **Worked Example (Tracing the Unique Isomorphism $\Phi: \mathbb{R}_D \xrightarrow{\sim} \mathbb{R}_C$ on $\sqrt{2}$):** Let $\alpha := \{q \in \mathbb{Q} \mid q \le 0 \lor q^2 < 2\} \in \mathbb{R}_D$ and let $[(a_n)] \in \mathbb{R}_C$ be the equivalence class of Heron's sequence ($a_0 = 2$, $a_{n+1} = \frac{1}{2}(a_n + 2/a_n)$). Verify that the unique order-preserving field isomorphism $\Phi: \mathbb{R}_D \xrightarrow{\sim} \mathbb{R}_C$ sends $\alpha$ to $[(a_n)]$, both algebraically and directly from the supremum formula in Theorem 10.5.1.

### Algebraic Rigidity and the Second-Order Nature of Completeness
- **Worked Example (Algebraic Rigidity of the Real Field):** Prove that the only field automorphism $\varphi: (\mathbb{R}, +, \cdot) \xrightarrow{\sim} (\mathbb{R}, +, \cdot)$ (with no assumption of continuity or order preservation) is the identity map $\mathrm{id}_{\mathbb{R}}$.
- Compare the second-order categoricity of $\mathbb{R}$ (and $\mathbb{N}$) with the existence of non-standard models $\mathbb{R}^*$ of the first-order theory $\mathrm{Th}(\mathbb{R}, +, \cdot, 0, 1, <)$.
- Complete Problems 10.5.1–10.5.6 in Section 10.5 Exercises.
