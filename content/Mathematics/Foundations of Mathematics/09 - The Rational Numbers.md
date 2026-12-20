# Chapter 9: The Rational Numbers

In Chapter 8, we constructed the integers $\mathbb{Z}$ as a quotient of $\mathbb{N} \times \mathbb{N}$ in order to repair the failure of subtraction in $\mathbb{N}$: every additive equation $a + x = b$ became uniquely solvable. Yet as soon as we turn from addition to multiplication, an analogous obstruction appears. In the ordered integral domain $\mathbb{Z}$, a linear equation of the form $qx = p$ (with $q \neq 0$) has a solution only when $q \mid p$. We can divide $6$ by $2$, but $2x = 1$ and $3x = 5$ have no solutions in $\mathbb{Z}$.

In this chapter, we perform the multiplicative counterpart of Chapter 8's construction, building the **rational numbers** $\mathbb{Q}$ as the *field of fractions* of $\mathbb{Z}$ using the quotient machinery of Chapter 3. Once $\mathbb{Q}$ is in hand, we lift the order from $\mathbb{Z}$ to $\mathbb{Q}$ and uncover a remarkable structure: $\mathbb{Q}$ is an *Archimedean ordered field* that is everywhere *order-dense*—infinitely many rationals crowd between any two distinct rationals—yet still only *countably infinite* ($|\mathbb{Q}| = \aleph_0$). Finally, we expose the dramatic flaw hidden inside this dense landscape. Even though $\mathbb{Q}$ solves every linear equation and leaves no isolated gaps between adjacent points, it is riddled with algebraic, order-theoretic, and metric holes: equations like $x^2 = 2$ go unsolved, nonempty bounded sets fail to have least upper bounds, and Cauchy sequences fail to converge. Diagnosing these exact defects inside $\mathbb{Q}$—without presupposing any larger number system—sets the stage directly for constructing the real numbers $\mathbb{R}$ in Chapter 10.

---

# 9.1 Constructing $\mathbb{Q}$ as the Field of Fractions

## Motivation and the Equivalence Relation of Formal Fractions

Why did we construct $\mathbb{Z}$ from ordered pairs $(a, b) \in \mathbb{N} \times \mathbb{N}$ representing formal differences $a - b$? Because we wanted to invent a solution to $b + x = a$ using only objects we already possessed, and two pairs $(a, b)$ and $(c, d)$ represented the same intended difference precisely when $a + d = b + c$—an equation phrased purely in terms of addition in $\mathbb{N}$.

To invent a solution to the multiplicative equation $qx = p$ (where $p, q \in \mathbb{Z}$ and $q \neq 0$), we follow the exact same blueprint with multiplication in place of addition. Denote the set of nonzero integers by

$$
\mathbb{Z}^* := \mathbb{Z} \setminus \{0\}.
$$

We think of an ordered pair $(p, q) \in \mathbb{Z} \times \mathbb{Z}^*$ as a *formal fraction* representing the desired quotient $p/q$. Why must we exclude $q = 0$ from the second coordinate? Because in any ring where $0 \cdot x = 0$ (Chapter 8), the equation $0 \cdot x = p$ has no solution when $p \neq 0$ and fails to determine $x$ uniquely when $p = 0$. Worse still, if we allowed $q = 0$ in the cross-multiplication relation below, every pair $(p, q)$ would be equivalent to $(0, 0)$, collapsing the entire quotient set to a single point!

When should two formal fractions $(p, q)$ and $(r, s)$ in $\mathbb{Z} \times \mathbb{Z}^*$ represent the same rational number? Informally, $p/q = r/s$ should mean $ps = qr$, an identity stated purely in terms of integer multiplication. Let us formalize this relation and verify that it genuinely partitions $\mathbb{Z} \times \mathbb{Z}^*$ into equivalence classes.

> [!abstract] Definition: Equivalence of Formal Fractions
> Define a binary relation $\sim$ on $\mathbb{Z} \times \mathbb{Z}^*$ by declaring, for all $(p, q), (r, s) \in \mathbb{Z} \times \mathbb{Z}^*$,
> $$
> (p, q) \sim (r, s) \iff ps = qr.
> $$

Before taking the quotient $(\mathbb{Z} \times \mathbb{Z}^*)/\!\sim$, we must check that $\sim$ is an equivalence relation. Watch carefully where the cancellation property of the integral domain $\mathbb{Z}$ enters: reflexivity and symmetry use only the commutativity of multiplication, but transitivity depends fundamentally on the absence of zero divisors in $\mathbb{Z}$.

> [!theorem] Theorem 9.1.1: Equivalence Relation on Formal Fractions
> The relation $\sim$ on $\mathbb{Z} \times \mathbb{Z}^*$ is an equivalence relation.

**Proof:**
We verify reflexivity, symmetry, and transitivity directly from the ring and integral domain axioms of $\mathbb{Z}$ established in Chapter 8.

1. **Reflexivity:** Let $(p, q) \in \mathbb{Z} \times \mathbb{Z}^*$. By commutativity of multiplication in $\mathbb{Z}$, we have $pq = qp$, so $(p, q) \sim (p, q)$.

2. **Symmetry:** Suppose $(p, q) \sim (r, s)$ in $\mathbb{Z} \times \mathbb{Z}^*$. Then $ps = qr$. By symmetry of equality and commutativity of multiplication in $\mathbb{Z}$, we obtain $rq = sp$, which means $(r, s) \sim (p, q)$.

3. **Transitivity:** Suppose $(p, q) \sim (r, s)$ and $(r, s) \sim (u, v)$ in $\mathbb{Z} \times \mathbb{Z}^*$. Then
   $$
   ps = qr \qquad \text{and} \qquad rv = su.
   $$
   Multiplying the first equation on the right by $v$ and applying associativity and commutativity of multiplication in $\mathbb{Z}$, we substitute $rv = su$ to obtain
   $$
   \begin{aligned}
   (pv)s &= (ps)v \\
         &= (qr)v \\
         &= q(rv) \\
         &= q(su) \\
         &= (qu)s.
   \end{aligned}
   $$
   Hence $(pv - qu)s = 0$. Because $(r, s) \in \mathbb{Z} \times \mathbb{Z}^*$, we have $s \neq 0$. Since $\mathbb{Z}$ is an integral domain (it has no zero divisors, so multiplicative cancellation holds for nonzero factors), it follows that $pv - qu = 0$, i.e., $pv = qu$. Thus $(p, q) \sim (u, v)$. $\blacksquare$

Pause and appreciate that cancellation step at the end of transitivity: we cancelled $s$ from $(pv)s = (qu)s$ solely because $s \neq 0$ and $\mathbb{Z}$ has no zero divisors. If we had allowed $s = 0$ or attempted this construction over a ring containing zero divisors, transitivity would collapse—a phenomenon we will witness concretely in our worked example on $\mathbb{Z}/6\mathbb{Z}$ below.

## Arithmetic on $\mathbb{Q}$ and Well-Definedness

Now that $\sim$ is an equivalence relation on $\mathbb{Z} \times \mathbb{Z}^*$, we define the set of rational numbers as the corresponding quotient set.

> [!abstract] Definition: The Set of Rational Numbers $\mathbb{Q}$
> The **set of rational numbers** is the quotient set
> $$
> \mathbb{Q} := (\mathbb{Z} \times \mathbb{Z}^*)/\!\sim.
> $$
> For any $(p, q) \in \mathbb{Z} \times \mathbb{Z}^*$, we denote its equivalence class $[(p, q)]_{\sim} \in \mathbb{Q}$ by the fraction notation
> $$
> \frac{p}{q} := [(p, q)]_{\sim} \qquad (\text{also written } p/q).
> $$

By the definition of equivalence classes, two fractions are equal in $\mathbb{Q}$ if and only if they cross-multiply equally in $\mathbb{Z}$:

$$
\frac{p}{q} = \frac{r}{s} \iff ps = qr.
$$

An immediate and extraordinarily useful consequence of this criterion is that we may freely multiply or cancel a common nonzero integer factor in the numerator and denominator without changing the rational number.

> [!theorem] Lemma 9.1.2: Scaling and Cancellation of Common Factors
> For every $p \in \mathbb{Z}$ and all $q, k \in \mathbb{Z}^*$, we have $qk \in \mathbb{Z}^*$ and
> $$
> \frac{pk}{qk} = \frac{p}{q}.
> $$
> In particular, taking $k = -1$ gives $\frac{-p}{-q} = \frac{p}{q}$.

**Proof:**
Because $q \neq 0$ and $k \neq 0$ in the integral domain $\mathbb{Z}$, their product satisfies $qk \neq 0$, so $(pk, qk) \in \mathbb{Z} \times \mathbb{Z}^*$. By associativity and commutativity of integer multiplication, $(pk)q = (qk)p$, hence $(pk, qk) \sim (p, q)$ and therefore $\frac{pk}{qk} = \frac{p}{q}$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 9.1 - Equivalence Rays Through the Punctured Origin Constructing $\mathbb{Q}$
> *Animation illustrating formal fractions on the punctured lattice $(\mathbb{Z} \times \mathbb{Z}^*)$ grouped into equivalence rays through the excluded origin and vertical line $q = 0$, with each rational class intersecting $q = 1$ uniquely.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch09 - The Rational Numbers/fig_9_1_equivalence_rays/fig_9_1_equivalence_rays.webm`

Next, how should we add and multiply two rational numbers $\frac{p}{q}$ and $\frac{r}{s}$? Guided by elementary arithmetic over a common denominator $qs$, we want

$$
\frac{p}{q} + \frac{r}{s} := \frac{ps + qr}{qs}, \qquad \frac{p}{q} \cdot \frac{r}{s} := \frac{pr}{qs}.
$$

Notice two things that must be verified before these formulas are legitimate definitions on $\mathbb{Q}$. First, the resulting denominators must actually belong to $\mathbb{Z}^*$: since $q \neq 0$ and $s \neq 0$ and $\mathbb{Z}$ is an integral domain, we indeed have $qs \neq 0$, so $(ps + qr, qs)$ and $(pr, qs)$ belong to $\mathbb{Z} \times \mathbb{Z}^*$. Second, because every rational number has infinitely many representatives (for instance, $\frac{1}{2} = \frac{2}{4} = \frac{-3}{-6}$), we must verify that replacing $(p, q)$ or $(r, s)$ by equivalent pairs produces the exact same output equivalence class! By the Universal Property of Quotients (Theorem 3.4.3), proving representative-invariance guarantees that the operations descend uniquely from $\mathbb{Z} \times \mathbb{Z}^*$ to well-defined binary operations on $\mathbb{Q}$.

> [!theorem] Theorem 9.1.3: Well-Definedness of Addition and Multiplication on $\mathbb{Q}$
> The binary operations of **addition** $+: \mathbb{Q} \times \mathbb{Q} \to \mathbb{Q}$ and **multiplication** $\cdot: \mathbb{Q} \times \mathbb{Q} \to \mathbb{Q}$ given by
> $$
> \frac{p}{q} + \frac{r}{s} := \frac{ps + qr}{qs}, \qquad \frac{p}{q} \cdot \frac{r}{s} := \frac{pr}{qs}
> $$
> are well-defined.

**Proof:**
Consider the product equivalence relation $\approx$ on $(\mathbb{Z} \times \mathbb{Z}^*) \times (\mathbb{Z} \times \mathbb{Z}^*)$ defined by $((p, q), (r, s)) \approx ((p', q'), (r', s')) \iff (p, q) \sim (p', q') \text{ and } (r, s) \sim (r', s')$, whose quotient set identifies canonically with $\mathbb{Q} \times \mathbb{Q}$. Define the maps $A, M: (\mathbb{Z} \times \mathbb{Z}^*) \times (\mathbb{Z} \times \mathbb{Z}^*) \to \mathbb{Q}$ by

$$
A((p, q), (r, s)) := \frac{ps + qr}{qs}, \qquad M((p, q), (r, s)) := \frac{pr}{qs}.
$$

Since $q, s \in \mathbb{Z}^*$ implies $qs \in \mathbb{Z}^*$ by the absence of zero divisors in $\mathbb{Z}$, both maps are well-defined on pairs. By Theorem 3.4.3 (Universal Property of Quotients), $A$ and $M$ induce unique well-defined operations $+$ and $\cdot$ on $\mathbb{Q} \times \mathbb{Q}$ provided they are constant on $\approx$-equivalence classes.

Suppose therefore that $(p, q) \sim (p', q')$ and $(r, s) \sim (r', s')$, which means

$$
pq' = qp' \qquad \text{and} \qquad rs' = sr'.
$$

For **addition**, we check $(ps + qr, qs) \sim (p's' + q'r', q's')$ by expanding the cross-product using the ring laws of $\mathbb{Z}$:

$$
\begin{aligned}
(ps + qr)(q's') &= (pq')(ss') + (qq')(rs') \\
                &= (qp')(ss') + (qq')(sr') \\
                &= (qs)(p's') + (qs)(q'r') \\
                &= (qs)(p's' + q'r').
\end{aligned}
$$

Thus $\frac{ps + qr}{qs} = \frac{p's' + q'r'}{q's'}$, proving that $A$ respects $\approx$.

For **multiplication**, we check $(pr, qs) \sim (p'r', q's')$ similarly:

$$
\begin{aligned}
(pr)(q's') &= (pq')(rs') \\
           &= (qp')(sr') \\
           &= (qs)(p'r').
\end{aligned}
$$

Thus $\frac{pr}{qs} = \frac{p'r'}{q's'}$, proving that $M$ respects $\approx$. Applying Theorem 3.4.3 completes the proof. $\blacksquare$

To see why verifying well-definedness is never an empty formality, let us contrast our addition formula with the notoriously tempting "mediant" formula that adds numerators and denominators directly.

> [!example] Example: Standard Fraction Addition vs. Failure of the Naive Mediant
> Consider two proposed binary operations on formal pairs with positive denominators $\mathbb{Z} \times \mathbb{Z}^+$:
> 1. Standard addition: $(p, q) + (r, s) := (ps + qr, qs)$.
> 2. Naive "mediant" addition: $(p, q) \oplus (r, s) := (p + r, q + s)$ (note that $q, s > 0 \implies q + s > 0$).
>
> Using two different representatives of the fractions $\frac{1}{2}$ and $\frac{1}{3}$, illustrate the representative-invariance of standard addition and prove that $\oplus$ fails to define a well-defined operation on $\mathbb{Q}$.

**Solution:**
Choose the equivalent pairs $(1, 2) \sim (2, 4)$ (representing $\frac{1}{2}$, since $1 \cdot 4 = 2 \cdot 2$) and $(1, 3) \sim (3, 9)$ (representing $\frac{1}{3}$, since $1 \cdot 9 = 3 \cdot 3$).

Under **standard addition**, the first pair of representatives yields

$$
\frac{1}{2} + \frac{1}{3} = \frac{1 \cdot 3 + 2 \cdot 1}{2 \cdot 3} = \frac{5}{6},
$$

while the second pair yields

$$
\frac{2}{4} + \frac{3}{9} = \frac{2 \cdot 9 + 4 \cdot 3}{4 \cdot 9} = \frac{30}{36}.
$$

Are $(5, 6)$ and $(30, 36)$ equivalent? Checking the cross-product gives $5 \cdot 36 = 180 = 6 \cdot 30$, so $\frac{5}{6} = \frac{30}{36}$ as classes in $\mathbb{Q}$. In the proof of Theorem 9.1.3, the common scaling factors $2$ and $3$ merely multiplied both numerator and denominator of $\frac{5}{6}$ by $2 \cdot 3 = 6$, leaving the equivalence class untouched.

Under the **mediant operation** $\oplus$, however, the first pair of representatives produces

$$
(1, 2) \oplus (1, 3) = (1 + 1, 2 + 3) = (2, 5), \qquad \text{representing } \frac{2}{5},
$$

whereas the second pair produces

$$
(2, 4) \oplus (3, 9) = (2 + 3, 4 + 9) = (5, 13), \qquad \text{representing } \frac{5}{13}.
$$

Checking equivalence gives $2 \cdot 13 = 26 \neq 25 = 5 \cdot 5$, so $(2, 5) \not\sim (5, 13)$ and hence $\frac{2}{5} \neq \frac{5}{13}$. Because equivalent inputs produce inequivalent outputs, the map $((p, q), (r, s)) \mapsto [(p + r, q + s)]_{\sim}$ fails the compatibility hypothesis of Theorem 3.4.3 and does **not** descend to a well-defined binary operation on $\mathbb{Q}$. (Interestingly, as we will see in Section 9.2 Exercises, the mediant *does* carry deep order-theoretic meaning when restricted to *reduced* fractions—just not as an operation on equivalence classes!) $\blacksquare$

> [!figure] Figure Placeholder: Figure 9.2 - Well-Defined Fraction Addition vs. Naive Mediant Failure
> *Side-by-side comparison showing standard addition mapping equivalent representatives of $\frac{1}{2}$ and $\frac{1}{3}$ onto the single ray $p = \frac{5}{6}q$, whereas the naive mediant sends them to distinct rays $\frac{2}{5}$ and $\frac{5}{13}$ separated at $q = 13$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch09 - The Rational Numbers/fig_9_2_mediant_failure/fig_9_2_mediant_failure.webp`

## Field Axioms and Elementary Field Laws

With well-defined addition and multiplication in place, we identify the additive identity, multiplicative identity, and inverses in $\mathbb{Q}$. Define

$$
0_{\mathbb{Q}} := \frac{0}{1}, \qquad 1_{\mathbb{Q}} := \frac{1}{1}.
$$

Before defining multiplicative inverses, we must know exactly which formal fractions represent $0_{\mathbb{Q}}$—otherwise we might inadvertently flip a representative whose numerator is $0$!

> [!theorem] Lemma 9.1.4: Characterization of $0_{\mathbb{Q}}$ and $1_{\mathbb{Q}}$
> For every $\frac{p}{q} \in \mathbb{Q}$:
> 1. $\frac{p}{q} = 0_{\mathbb{Q}}$ if and only if $p = 0$.
> 2. $\frac{p}{q} = 1_{\mathbb{Q}}$ if and only if $p = q$.
> 3. $0_{\mathbb{Q}} \neq 1_{\mathbb{Q}}$.

**Proof:**
1. By definition of $\sim$, $\frac{p}{q} = \frac{0}{1} \iff p \cdot 1 = q \cdot 0 \iff p = 0$.
2. Similarly, $\frac{p}{q} = \frac{1}{1} \iff p \cdot 1 = q \cdot 1 \iff p = q$.
3. Taking $(p, q) = (0, 1)$ in part (2), $0_{\mathbb{Q}} = 1_{\mathbb{Q}}$ would require $0 = 1$ in $\mathbb{Z}$, which is false (Chapter 8). Hence $0_{\mathbb{Q}} \neq 1_{\mathbb{Q}}$. $\blacksquare$

Using Lemma 9.1.4, we can now construct additive and multiplicative inverses explicitly.

- **Additive inverse:** For any $x = \frac{p}{q} \in \mathbb{Q}$, define $-x := \frac{-p}{q}$. Is this well-defined? If $\frac{p}{q} = \frac{p'}{q'}$, then $pq' = qp'$, so $(-p)q' = -(pq') = -(qp') = q(-p')$, giving $\frac{-p}{q} = \frac{-p'}{q'}$. (By Lemma 9.1.2, we also have $\frac{-p}{q} = \frac{p}{-q}$.) Moreover,
  $$
  \frac{p}{q} + \frac{-p}{q} = \frac{pq + q(-p)}{q^2} = \frac{0}{q^2} = 0_{\mathbb{Q}}
  $$
  by Lemma 9.1.4(1), since $q^2 \neq 0$.

- **Multiplicative inverse:** Let $x = \frac{p}{q} \in \mathbb{Q}$ satisfy $x \neq 0_{\mathbb{Q}}$. By Lemma 9.1.4(1), $p \neq 0$, so $p \in \mathbb{Z}^*$ and therefore $(q, p) \in \mathbb{Z} \times \mathbb{Z}^*$. Define $x^{-1} := \frac{q}{p}$. Is this well-defined? Suppose $\frac{p}{q} = \frac{p'}{q'} \neq 0_{\mathbb{Q}}$; then $p, p' \in \mathbb{Z}^*$ and $pq' = qp'$, which reads $qp' = pq'$ and hence $\frac{q}{p} = \frac{q'}{p'}$. Moreover, since $pq = qp \in \mathbb{Z}^*$,
  $$
  \frac{p}{q} \cdot \frac{q}{p} = \frac{pq}{qp} = \frac{pq}{pq} = 1_{\mathbb{Q}}
  $$
  by Lemma 9.1.4(2).

The algebraic structure we have just built is the archetype of a **field**—one of the central structures in all of mathematics.

> [!abstract] Definition: Field
> A **field** is a quintuple $(F, +, \cdot, 0_F, 1_F)$ consisting of a set $F$, two binary operations $+, \cdot: F \times F \to F$, and two elements $0_F, 1_F \in F$ such that $(F, +, \cdot, 0_F, 1_F)$ is a commutative ring with unity $1_F \neq 0_F$ in which every nonzero element has a multiplicative inverse. Explicitly, for all $x, y, z \in F$:
> 1. **(Additive Associativity)** $(x + y) + z = x + (y + z)$.
> 2. **(Additive Commutativity)** $x + y = y + x$.
> 3. **(Additive Identity)** $x + 0_F = x$.
> 4. **(Additive Inverses)** There exists $-x \in F$ such that $x + (-x) = 0_F$.
> 5. **(Multiplicative Associativity)** $(x \cdot y) \cdot z = x \cdot (y \cdot z)$.
> 6. **(Multiplicative Commutativity)** $x \cdot y = y \cdot x$.
> 7. **(Multiplicative Identity)** $x \cdot 1_F = x$.
> 8. **(Non-triviality)** $1_F \neq 0_F$.
> 9. **(Multiplicative Inverses)** If $x \neq 0_F$, there exists $x^{-1} \in F$ such that $x \cdot x^{-1} = 1_F$.
> 10. **(Distributivity)** $x \cdot (y + z) = (x \cdot y) + (x \cdot z)$.

We now verify rigorously that $(\mathbb{Q}, +, \cdot, 0_{\mathbb{Q}}, 1_{\mathbb{Q}})$ satisfies all ten axioms.

> [!theorem] Theorem 9.1.5: Field Axioms for $\mathbb{Q}$
> The structure $(\mathbb{Q}, +, \cdot, 0_{\mathbb{Q}}, 1_{\mathbb{Q}})$ is a field.

**Proof:**
Let $x = \frac{p}{q}$, $y = \frac{r}{s}$, and $z = \frac{u}{v}$ be arbitrary elements of $\mathbb{Q}$ (with $q, s, v \in \mathbb{Z}^*$). We check each axiom using the ring axioms of $\mathbb{Z}$ (Chapter 8) and Lemma 9.1.2.

1. **Additive Associativity:**
   $$
   \begin{aligned}
   (x + y) + z &= \frac{ps + qr}{qs} + \frac{u}{v} = \frac{(ps + qr)v + (qs)u}{(qs)v} \\
               &= \frac{psv + qrv + qsu}{qsv} = \frac{p(sv) + q(rv + su)}{q(sv)} \\
               &= \frac{p}{q} + \frac{rv + su}{sv} = x + (y + z).
   \end{aligned}
   $$

2. **Additive Commutativity:**
   $$
   x + y = \frac{ps + qr}{qs} = \frac{rq + sp}{sq} = y + x.
   $$

3. **Additive Identity:**
   $$
   x + 0_{\mathbb{Q}} = \frac{p}{q} + \frac{0}{1} = \frac{p \cdot 1 + q \cdot 0}{q \cdot 1} = \frac{p}{q} = x.
   $$

4. **Additive Inverses:** Verified above: $x + (-x) = \frac{p}{q} + \frac{-p}{q} = \frac{0}{q^2} = 0_{\mathbb{Q}}$.

5. **Multiplicative Associativity:**
   $$
   (x \cdot y) \cdot z = \frac{pr}{qs} \cdot \frac{u}{v} = \frac{(pr)u}{(qs)v} = \frac{p(ru)}{q(sv)} = \frac{p}{q} \cdot \frac{ru}{sv} = x \cdot (y \cdot z).
   $$

6. **Multiplicative Commutativity:**
   $$
   x \cdot y = \frac{pr}{qs} = \frac{rp}{sq} = y \cdot x.
   $$

7. **Multiplicative Identity:**
   $$
   x \cdot 1_{\mathbb{Q}} = \frac{p}{q} \cdot \frac{1}{1} = \frac{p \cdot 1}{q \cdot 1} = \frac{p}{q} = x.
   $$

8. **Non-triviality:** Proved in Lemma 9.1.4(3): $1_{\mathbb{Q}} \neq 0_{\mathbb{Q}}$.

9. **Multiplicative Inverses:** Verified above: if $x = \frac{p}{q} \neq 0_{\mathbb{Q}}$, then $p \neq 0$ and $x \cdot x^{-1} = \frac{p}{q} \cdot \frac{q}{p} = 1_{\mathbb{Q}}$.

10. **Distributivity:** Computing the left-hand side directly gives
    $$
    x \cdot (y + z) = \frac{p}{q} \cdot \frac{rv + su}{sv} = \frac{p(rv + su)}{qsv} = \frac{prv + psu}{qsv}.
    $$
    Computing the right-hand side and cancelling the nonzero factor $q \in \mathbb{Z}^*$ via Lemma 9.1.2 yields
    $$
    x \cdot y + x \cdot z = \frac{pr}{qs} + \frac{pu}{qv} = \frac{prqv + qspu}{qsqv} = \frac{q(prv + psu)}{q(qsv)} = \frac{prv + psu}{qsv}.
    $$
    Hence $x \cdot (y + z) = x \cdot y + x \cdot z$. $\blacksquare$

Once we know that a structure is a field, an entire suite of familiar algebraic laws follows automatically from the field axioms alone—we will reuse these exact propositions verbatim for $\mathbb{R}$ in Chapter 10 and $\mathbb{C}$ in Chapter 11!

> [!theorem] Proposition 9.1.6: Elementary Laws in Any Field
> Let $(F, +, \cdot, 0, 1)$ be any field. Then for all $a, b, c, d \in F$:
> 1. *(Uniqueness of inverses and identities)* The additive identity $0$, multiplicative identity $1$, additive inverse $-a$, and (for $a \neq 0$) multiplicative inverse $a^{-1}$ are unique. Moreover, $a \cdot 0 = 0$, $-(-a) = a$, $(-1)a = -a$, and $(-a)(-b) = ab$.
> 2. *(No zero divisors and cancellation)* If $ab = 0$, then $a = 0$ or $b = 0$. Consequently, if $ab = ac$ and $a \neq 0$, then $b = c$. Thus every field is an integral domain.
> 3. *(Inverse identities)* If $a \neq 0$ and $b \neq 0$, then $a^{-1} \neq 0$, $(a^{-1})^{-1} = a$, $ab \neq 0$, and $(ab)^{-1} = a^{-1}b^{-1}$.
> 4. *(Unique solvability of linear equations)* For every $a \in F \setminus \{0\}$ and every $b \in F$, the equation $ax = b$ has the unique solution $x = a^{-1}b$.
> 5. *(Division algebra)* Defining $a / b := a b^{-1}$ for $b \neq 0$, we have for all $b, d \neq 0$:
>    $$
>    \frac{a}{b} = \frac{c}{d} \iff ad = bc, \qquad \frac{a}{b} + \frac{c}{d} = \frac{ad + bc}{bd}, \qquad \frac{a}{b} \cdot \frac{c}{d} = \frac{ac}{bd},
>    $$
>    and if $c \neq 0$, then $(a / b) / (c / d) = (ad) / (bc)$.

**Proof:**
1. The uniqueness of $0, 1, -a$ and the identities $a \cdot 0 = 0$, $-(-a) = a$, $(-1)a = -a$, $(-a)(-b) = ab$ hold in every commutative ring with unity (Chapter 8). For uniqueness of $a^{-1}$ when $a \neq 0$, suppose $ab = 1$ and $ac = 1$; then $b = b \cdot 1 = b(ac) = (ba)c = 1 \cdot c = c$.
2. Suppose $ab = 0$ and $a \neq 0$. Multiplying on the left by $a^{-1}$ yields $b = 1 \cdot b = (a^{-1}a)b = a^{-1}(ab) = a^{-1} \cdot 0 = 0$. For cancellation, $ab = ac \implies a(b - c) = 0$; since $a \neq 0$, we conclude $b - c = 0$, i.e., $b = c$.
3. If $a \neq 0$, then $a^{-1} = 0$ would imply $1 = a \cdot a^{-1} = a \cdot 0 = 0$, contradicting $1 \neq 0$. Since $a^{-1} \cdot a = 1$, uniqueness of multiplicative inverses gives $(a^{-1})^{-1} = a$. If $a \neq 0$ and $b \neq 0$, then $ab \neq 0$ by part (2), and $(ab)(a^{-1}b^{-1}) = (aa^{-1})(bb^{-1}) = 1 \cdot 1 = 1$, so $(ab)^{-1} = a^{-1}b^{-1}$ by uniqueness.
4. Substituting $x = a^{-1}b$ gives $a(a^{-1}b) = (aa^{-1})b = 1 \cdot b = b$. Conversely, if $ax = b$, multiplying both sides by $a^{-1}$ forces $x = a^{-1}b$.
5. Let $b, d \neq 0$, so $bd \neq 0$ and $(bd)^{-1} = b^{-1}d^{-1}$ by part (3).
   - If $ab^{-1} = cd^{-1}$, multiplying by $bd$ gives $ad = bc$; conversely, if $ad = bc$, multiplying by $b^{-1}d^{-1}$ gives $ab^{-1} = cd^{-1}$.
   - For addition:
     $$
     (ad + bc)(bd)^{-1} = (ad)(b^{-1}d^{-1}) + (bc)(b^{-1}d^{-1}) = ab^{-1} + cd^{-1}.
     $$
   - For multiplication: $(ab^{-1})(cd^{-1}) = (ac)(b^{-1}d^{-1}) = (ac)(bd)^{-1}$.
   - If $c \neq 0$, then $(cd^{-1})^{-1} = c^{-1}(d^{-1})^{-1} = c^{-1}d = d c^{-1}$, so $(a/b)/(c/d) = (ab^{-1})(dc^{-1}) = (ad)(bc)^{-1} = (ad)/(bc)$. $\blacksquare$

Wait a moment! Looking back at Theorem 9.1.1, Theorem 9.1.3, and Theorem 9.1.5, did we ever use anything special about $\mathbb{Z}$ beyond the fact that $\mathbb{Z}$ is an integral domain? Not a single thing! Let us highlight this powerful algebraic insight—and test what explodes when zero divisors enter the picture—in a worked example.

> [!example] Example: The Field of Fractions of an Integral Domain and Failure in $\mathbb{Z}/6\mathbb{Z}$
> 1. Explain why the exact construction of $\mathbb{Q}$ from $\mathbb{Z}$ works verbatim for *any* integral domain $D$ to yield a field $\mathrm{Frac}(D)$, called the **field of fractions** of $D$.
> 2. Demonstrate explicitly two distinct ways in which this construction breaks down if we attempt to apply it to the commutative ring $R = \mathbb{Z}/6\mathbb{Z}$ (with $R^* := R \setminus \{\bar{0}\}$).

**Solution:**
1. Let $D$ be any integral domain (a commutative ring with unity $1_D \neq 0_D$ and no zero divisors), and set $D^* := D \setminus \{0_D\}$. Check every point in Theorems 9.1.1, 9.1.3, and 9.1.5 where a property of $\mathbb{Z}$ was invoked:
   - *Equivalence relation $\sim$ on $D \times D^*$:* Reflexivity and symmetry used only commutativity of multiplication in $D$. Transitivity deduced $pv = qu$ from $(pv)s = (qu)s$ using $s \neq 0_D$ and zero-divisor-freeness of $D$.
   - *Closure of denominators:* For $q, s \in D^*$, we have $qs \in D^*$ precisely because $D$ has no zero divisors.
   - *Well-definedness and field axioms:* Every calculation in Theorems 9.1.3 and 9.1.5, Lemma 9.1.2, and Lemma 9.1.4 used only the commutative ring axioms of $D$, the fact $1_D \neq 0_D$, and the absence of zero divisors in $D$.
   Therefore, $\mathrm{Frac}(D) := (D \times D^*)/\!\sim$ is always a field containing an isomorphic copy of $D$ via $d \mapsto d/1_D$. (For example, applying this construction to the polynomial ring $\mathbb{Q}[t]$ yields the field of rational functions $\mathbb{Q}(t)$, which we will investigate in Section 9.2!)

2. Now try the same recipe on $R = \mathbb{Z}/6\mathbb{Z}$, where $R^* = \{\bar{1}, \bar{2}, \bar{3}, \bar{4}, \bar{5}\}$. Because $\bar{2} \cdot \bar{3} = \bar{6} = \bar{0}$, $R$ contains zero divisors, and the construction fails catastrophically at **two** independent junctures:
   - **Failure of transitivity of $\sim$:** Define $(\bar{a}, \bar{b}) \sim (\bar{c}, \bar{d}) \iff \bar{a}\bar{d} = \bar{b}\bar{c}$ on $R \times R^*$. Consider the three pairs $(\bar{0}, \bar{1})$, $(\bar{0}, \bar{2})$, and $(\bar{3}, \bar{1})$ in $R \times R^*$. We have
     $$
     (\bar{0}, \bar{1}) \sim (\bar{0}, \bar{2}) \quad \text{because } \bar{0} \cdot \bar{2} = \bar{0} = \bar{1} \cdot \bar{0},
     $$
     and
     $$
     (\bar{0}, \bar{2}) \sim (\bar{3}, \bar{1}) \quad \text{because } \bar{0} \cdot \bar{1} = \bar{0} = \bar{2} \cdot \bar{3}.
     $$
     Yet $(\bar{0}, \bar{1}) \not\sim (\bar{3}, \bar{1})$, because $\bar{0} \cdot \bar{1} = \bar{0} \neq \bar{3} = \bar{1} \cdot \bar{3}$ in $\mathbb{Z}/6\mathbb{Z}$! Thus $\sim$ is not even an equivalence relation, so we cannot form a quotient set at all.
   - **Failure of denominator closure:** Even ignoring equivalence classes, $R^*$ is not closed under multiplication: $\bar{2}, \bar{3} \in R^*$, yet their product $\bar{2} \cdot \bar{3} = \bar{0} \notin R^*$. Hence we cannot even form the denominator $qs$ in the addition or multiplication of $(\bar{1}, \bar{2})$ and $(\bar{1}, \bar{3})$.

This confirms that being an integral domain is not merely sufficient for constructing a field of fractions—it is *necessary*, because every subring of a field must be free of zero divisors by Proposition 9.1.6(2). $\blacksquare$

## Canonical Embedding of $\mathbb{Z}$ and Lowest-Terms Representation

We set out to *extend* $\mathbb{Z}$ into a field. To make that extension precise, we exhibit a canonical copy of $\mathbb{Z}$ sitting inside $\mathbb{Q}$ and confirm that our quotient notation $\frac{p}{q}$ coincides seamlessly with division inside the field $\mathbb{Q}$.

> [!theorem] Proposition 9.1.7: Canonical Embedding of $\mathbb{Z}$ into $\mathbb{Q}$
> The map $\iota_{\mathbb{Z}}: \mathbb{Z} \to \mathbb{Q}$ defined by $\iota_{\mathbb{Z}}(n) := \frac{n}{1}$ is an injective ring homomorphism preserving unity: for all $m, n \in \mathbb{Z}$,
> 1. $\iota_{\mathbb{Z}}(m + n) = \iota_{\mathbb{Z}}(m) + \iota_{\mathbb{Z}}(n)$,
> 2. $\iota_{\mathbb{Z}}(mn) = \iota_{\mathbb{Z}}(m) \cdot \iota_{\mathbb{Z}}(n)$,
> 3. $\iota_{\mathbb{Z}}(0) = 0_{\mathbb{Q}}$ and $\iota_{\mathbb{Z}}(1) = 1_{\mathbb{Q}}$,
> 4. $\iota_{\mathbb{Z}}(m) = \iota_{\mathbb{Z}}(n) \implies m = n$.
>
> Moreover, for every $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^*$, the equivalence class $\frac{p}{q}$ equals the field quotient $\iota_{\mathbb{Z}}(p) \cdot \iota_{\mathbb{Z}}(q)^{-1}$.

**Proof:**
For all $m, n \in \mathbb{Z}$, direct computation gives

$$
\iota_{\mathbb{Z}}(m) + \iota_{\mathbb{Z}}(n) = \frac{m}{1} + \frac{n}{1} = \frac{m \cdot 1 + 1 \cdot n}{1 \cdot 1} = \frac{m + n}{1} = \iota_{\mathbb{Z}}(m + n)
$$

and

$$
\iota_{\mathbb{Z}}(m) \cdot \iota_{\mathbb{Z}}(n) = \frac{m}{1} \cdot \frac{n}{1} = \frac{mn}{1} = \iota_{\mathbb{Z}}(mn).
$$

By definition, $\iota_{\mathbb{Z}}(0) = \frac{0}{1} = 0_{\mathbb{Q}}$ and $\iota_{\mathbb{Z}}(1) = \frac{1}{1} = 1_{\mathbb{Q}}$. For injectivity, if $\frac{m}{1} = \frac{n}{1}$, then $m \cdot 1 = 1 \cdot n$, so $m = n$. Finally, for $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^*$, we have $\iota_{\mathbb{Z}}(q) = \frac{q}{1} \neq 0_{\mathbb{Q}}$, so $\iota_{\mathbb{Z}}(q)^{-1} = \frac{1}{q}$, and thus

$$
\iota_{\mathbb{Z}}(p) \cdot \iota_{\mathbb{Z}}(q)^{-1} = \frac{p}{1} \cdot \frac{1}{q} = \frac{p}{q}. \qquad \blacksquare
$$

Because $\iota_{\mathbb{Z}}$ preserves all ring structure and is injective, we follow standard mathematical practice and identify each integer $n \in \mathbb{Z}$ with $\iota_{\mathbb{Z}}(n) = \frac{n}{1} \in \mathbb{Q}$, obtaining our chain of canonical embeddings $\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q}$. Every element of $\mathbb{Q}$ is literally the quotient $p/q = p \cdot q^{-1}$ of two integers inside $\mathbb{Q}$, and every linear equation $qx = p$ ($q \neq 0$) in $\mathbb{Z}$ now has the unique solution $x = p/q \in \mathbb{Q}$.

Although every rational number has infinitely many fraction representations, the arithmetic of $\mathbb{Z}$ from Chapter 8—specifically greatest common divisors, Bézout's Identity, and Euclid's Lemma—gives each rational number a *single, canonical* representative in lowest terms. This canonical form will be our workhorse throughout the rest of the chapter (from counting $\mathbb{Q}$ without Choice to proving the Rational Root Theorem).

> [!theorem] Theorem 9.1.8: Unique Lowest-Terms Representation
> Every rational number $x \in \mathbb{Q}$ can be expressed **uniquely** in the form
> $$
> x = \frac{p}{q}, \qquad \text{where } p \in \mathbb{Z}, \quad q \in \mathbb{Z}^+, \quad \text{and} \quad \gcd(p, q) = 1.
> $$

**Proof:**
*(Existence)* Write $x = \frac{a}{b}$ with $a \in \mathbb{Z}$ and $b \in \mathbb{Z}^*$. If $b < 0$, replace $(a, b)$ with $(-a, -b)$; by Lemma 9.1.2, $\frac{-a}{-b} = \frac{a}{b}$ and $-b > 0$. Thus we may assume without loss of generality that $b \in \mathbb{Z}^+$.

Because $b \neq 0$, the positive greatest common divisor $d := \gcd(a, b) \in \mathbb{Z}^+$ exists (Chapter 8). Write $a = dp$ and $b = dq$ for integers $p, q \in \mathbb{Z}$; since $b > 0$ and $d > 0$, we must have $q \in \mathbb{Z}^+$. By Lemma 9.1.2,

$$
x = \frac{a}{b} = \frac{dp}{dq} = \frac{p}{q}.
$$

To verify that $\gcd(p, q) = 1$, apply Bézout's Identity (Chapter 8) to $a$ and $b$: there exist integers $u, v \in \mathbb{Z}$ such that $au + bv = d$. Substituting $a = dp$ and $b = dq$ gives $d(pu + qv) = d$. Cancelling $d \neq 0$ in $\mathbb{Z}$ yields $pu + qv = 1$. Any positive common divisor $c$ of $p$ and $q$ must therefore divide $1$, forcing $c = 1$; hence $\gcd(p, q) = 1$.

*(Uniqueness)* Suppose $x = \frac{p}{q} = \frac{p'}{q'}$, where $p, p' \in \mathbb{Z}$, $q, q' \in \mathbb{Z}^+$, and $\gcd(p, q) = \gcd(p', q') = 1$. From $\frac{p}{q} = \frac{p'}{q'}$ we have

$$
pq' = qp'.
$$

This equation shows that $q \mid pq'$. Because $\gcd(p, q) = 1$, Euclid's Lemma (Chapter 8) implies that $q \mid q'$. By complete symmetry, $q' \mid qp'$ and $\gcd(p', q') = 1$ imply that $q' \mid q$. Since $q$ and $q'$ are both positive integers, $q \mid q'$ and $q' \mid q$ force $q = q'$. Substituting $q = q'$ into $pq' = qp'$ gives $pq = qp'$, and cancelling $q \neq 0$ in $\mathbb{Z}$ yields $p = p'$. $\blacksquare$

> [!note] Checking the Edge Case $x = 0$
> Does Theorem 9.1.8 cover $x = 0$ without needing a separate exception? Yes! Recall from Chapter 8 that for any $q \in \mathbb{Z}^+$, the greatest common divisor of $0$ and $q$ is $\gcd(0, q) = q$. Thus the condition $\gcd(0, q) = 1$ holds if and only if $q = 1$, uniquely selecting $0 = \frac{0}{1}$ as the canonical lowest-terms representation of zero.

## 9.1 Exercises

### Problem 9.1.1: Universal Property of the Field of Fractions

> [!abstract] Problem Statement
> Let $F$ be an arbitrary field, and let $\varphi: \mathbb{Z} \to F$ be an injective ring homomorphism satisfying $\varphi(1) = 1_F$.
> 1. Prove that there exists a **unique** ring homomorphism $\widetilde{\varphi}: \mathbb{Q} \to F$ such that $\widetilde{\varphi} \circ \iota_{\mathbb{Z}} = \varphi$.
> 2. Prove that $\widetilde{\varphi}$ is automatically injective (so its image is a subfield of $F$ isomorphic to $\mathbb{Q}$).
> 3. A field $F$ is said to have **characteristic $0$** if the $n$-fold sum $n \cdot 1_F := \underbrace{1_F + 1_F + \dots + 1_F}_{n \text{ times}}$ is nonzero for every $n \in \mathbb{N}^+$. Deduce that every field of characteristic $0$ contains a unique subfield isomorphic to $\mathbb{Q}$.

### Problem 9.1.2: Algebraic Rigidity of $\mathbb{Q}$

> [!abstract] Problem Statement
> A **field automorphism** of $\mathbb{Q}$ is a bijective ring homomorphism $\sigma: \mathbb{Q} \to \mathbb{Q}$ with $\sigma(1) = 1$.
> 1. Prove that if $\sigma: \mathbb{Q} \to \mathbb{Q}$ is *any* ring homomorphism (not assumed surjective, and not even assumed to satisfy $\sigma(1) = 1$), then either $\sigma(x) = 0$ for all $x \in \mathbb{Q}$ or $\sigma = \mathrm{id}_{\mathbb{Q}}$.
> 2. Deduce that the automorphism group of the field $\mathbb{Q}$ is trivial: $\mathrm{Aut}_{\mathrm{field}}(\mathbb{Q}) = \{\mathrm{id}_{\mathbb{Q}}\}$.

### Problem 9.1.3: Localization at a Prime and Dyadic Rationals

> [!abstract] Problem Statement
> Fix a prime number $p \in \mathbb{Z}^+$, and define two subsets of $\mathbb{Q}$:
> $$
> \mathbb{Z}_{(p)} := \left\{\frac{a}{b} \in \mathbb{Q} \;\middle|\; a \in \mathbb{Z}, \; b \in \mathbb{Z}^+, \; p \nmid b\right\}, \qquad \mathbb{Z}\!\left[\frac{1}{2}\right] := \left\{\frac{a}{2^k} \in \mathbb{Q} \;\middle|\; a \in \mathbb{Z}, \; k \in \mathbb{N}\right\}.
> $$
> 1. Prove that $\mathbb{Z}_{(p)}$ is a subring of $\mathbb{Q}$ containing $\mathbb{Z}$, characterize its set of units (elements $u \in \mathbb{Z}_{(p)}$ with $u^{-1} \in \mathbb{Z}_{(p)}$), and prove that the set of non-units in $\mathbb{Z}_{(p)}$ forms an ideal (closed under addition, negation, and multiplication by any element of $\mathbb{Z}_{(p)}$).
> 2. Prove that the set of **dyadic rationals** $\mathbb{Z}[1/2]$ is a subring of $\mathbb{Q}$ containing $\mathbb{Z}$, determine its group of units, and prove that $\mathbb{Z}[1/2] \neq \mathbb{Z}_{(p)}$ for every prime $p$.

### Problem 9.1.4: General Localization and Failure of Transitivity in $\mathbb{Z}/4\mathbb{Z}$

> [!abstract] Problem Statement
> 1. Let $D$ be an integral domain, and let $S \subseteq D \setminus \{0_D\}$ be a nonempty **multiplicatively closed** subset (meaning $1_D \in S$, and $s, t \in S \implies st \in S$). Prove that the relation $(a, s) \sim (b, t) \iff at = bs$ on $D \times S$ is an equivalence relation, and that $S^{-1}D := (D \times S)/\!\sim$ equipped with the usual fraction addition and multiplication is an integral domain containing an isomorphic copy of $D$ in which every element of $S$ becomes invertible.
> 2. Let $R = \mathbb{Z}/4\mathbb{Z}$ and $R^* = \{\bar{1}, \bar{2}, \bar{3}\}$. Exhibit an explicit triple in $R \times R^*$ showing that the relation $(\bar{a}, \bar{b}) \sim (\bar{c}, \bar{d}) \iff \bar{a}\bar{d} = \bar{b}\bar{c}$ fails transitivity on $R \times R^*$. Then determine all multiplicatively closed subsets $S \subseteq R^*$ (with $\bar{1} \in S$) for which $\sim$ *is* an equivalence relation on $R \times S$.

### Problem 9.1.5: Integer Sums of Reduced Fractions

> [!abstract] Problem Statement
> 1. Let $x = \frac{p}{q}$ and $y = \frac{r}{s}$ be rational numbers in canonical lowest-terms representation ($q, s \in \mathbb{Z}^+$, $\gcd(p, q) = \gcd(r, s) = 1$). Prove that if $x + y \in \mathbb{Z}$, then $q = s$.
> 2. Does the analogous statement hold for three reduced fractions—that is, if $\frac{p}{q} + \frac{r}{s} + \frac{u}{v} \in \mathbb{Z}$ with positive denominators in lowest terms, must any two denominators be equal? Prove your answer or give a counterexample.

### Problem 9.1.6: Canonical Partial Fraction Decomposition in $\mathbb{Q}$

> [!abstract] Problem Statement
> Let $q_1, q_2 \in \mathbb{Z}^+$ be positive integers with $\gcd(q_1, q_2) = 1$, and let $a \in \mathbb{Z}$.
> 1. Prove that there exist integers $n, r_1, r_2 \in \mathbb{Z}$ with $0 \le r_1 < q_1$ and $0 \le r_2 < q_2$ such that
>    $$
>    \frac{a}{q_1 q_2} = n + \frac{r_1}{q_1} + \frac{r_2}{q_2}.
>    $$
> 2. Prove that the triple $(n, r_1, r_2)$ is uniquely determined by $\frac{a}{q_1 q_2}$.
> 3. Generalize parts (1) and (2) by induction to any finite collection of pairwise coprime positive integers $q_1, q_2, \dots, q_k \in \mathbb{Z}^+$.

---

# 9.2 Ordered Field Structure, Density, and Countability

## Positivity and the Order Relation on $\mathbb{Q}$

The integers $\mathbb{Z}$ are not merely an algebraic ring—they carry a total order $<$ compatible with addition and multiplication (Chapter 8). Can we extend this order to $\mathbb{Q}$ so that the rational numbers sit along a single ordered line?

To discover the right definition, suppose we have a rational number $x = \frac{p}{q}$. When $q > 0$, our intuition says $\frac{p}{q} > 0$ should mean $p > 0$. What if $q < 0$? Since $\frac{p}{q} = \frac{-p}{-q}$ with $-q > 0$, positivity should then mean $-p > 0$, i.e., $p < 0$. In *both* cases, $\frac{p}{q}$ ought to be positive precisely when $p$ and $q$ have the *same sign*—which in the ordered integral domain $\mathbb{Z}$ is captured by the single condition $pq >_{\mathbb{Z}} 0$!

Let us formalize this idea via the **positive cone** $\mathbb{Q}^+$ and verify immediately that the condition $pq >_{\mathbb{Z}} 0$ does not depend on which representative $(p, q)$ we pick.

> [!abstract] Definition: Positive Rationals and Order on $\mathbb{Q}$
> Define the set of **positive rational numbers** by
> $$
> \mathbb{Q}^+ := \left\{\frac{p}{q} \in \mathbb{Q} \;\middle|\; pq >_{\mathbb{Z}} 0\right\}.
> $$
> Using $\mathbb{Q}^+$, define the strict order $<$ and weak order $\le$ on $\mathbb{Q}$ by
> $$
> x < y :\iff y - x \in \mathbb{Q}^+, \qquad x \le y :\iff (x < y \text{ or } x = y),
> $$
> where $y - x := y + (-x)$. As usual, $y > x$ means $x < y$, and $y \ge x$ means $x \le y$.

Before we can trust this definition, we must check that membership in $\mathbb{Q}^+$ is well-defined on equivalence classes! Look closely at the sign-cancelling trick in the proof below—squaring the denominators turns every possible sign flip $(p, q) \mapsto (-p, -q)$ into multiplication by a strictly positive integer.

> [!theorem] Lemma 9.2.1: Well-Definedness of $\mathbb{Q}^+$
> If $(p, q) \sim (p', q')$ in $\mathbb{Z} \times \mathbb{Z}^*$, then $pq >_{\mathbb{Z}} 0$ if and only if $p'q' >_{\mathbb{Z}} 0$. Consequently, the set $\mathbb{Q}^+$ and the relations $<$ and $\le$ on $\mathbb{Q}$ are well-defined.

**Proof:**
Suppose $(p, q) \sim (p', q')$, so $pq' = qp'$ in $\mathbb{Z}$. Multiplying both sides of $pq' = qp'$ by $qq'$ and rearranging by associativity and commutativity of multiplication in $\mathbb{Z}$ gives

$$
(pq)(q')^2 = (pq')(qq') = (qp')(qq') = (p'q')q^2.
$$

Because $q, q' \in \mathbb{Z}^*$ are nonzero integers, their squares satisfy $q^2 >_{\mathbb{Z}} 0$ and $(q')^2 >_{\mathbb{Z}} 0$ in the ordered integral domain $\mathbb{Z}$ (Chapter 8). Since multiplying an integer by a strictly positive integer preserves and reflects positivity in $\mathbb{Z}$, we obtain

$$
pq >_{\mathbb{Z}} 0 \iff (pq)(q')^2 >_{\mathbb{Z}} 0 \iff (p'q')q^2 >_{\mathbb{Z}} 0 \iff p'q' >_{\mathbb{Z}} 0.
$$

In particular, replacing $(p, q)$ by $(-p, -q)$ leaves the sign of the product untouched because $(-p)(-q) = pq$. Thus $\mathbb{Q}^+$ is a well-defined subset of $\mathbb{Q}$, and since subtraction $(x, y) \mapsto y - x$ is well-defined on $\mathbb{Q}$, the relations $<$ and $\le$ are well-defined as well. $\blacksquare$

In day-to-day calculations, it is almost always most convenient to write rational numbers with *positive* denominators (which is always possible by Lemma 9.1.2, replacing $(p, q)$ by $(-p, -q)$ whenever $q < 0$). Under that convention, comparing fractions reduces directly to integer cross-multiplication.

> [!theorem] Lemma 9.2.2: Common-Denominator Criterion for Order
> For all $p, r \in \mathbb{Z}$ and all positive denominators $q, s \in \mathbb{Z}^+$,
> $$
> \frac{p}{q} < \frac{r}{s} \iff ps <_{\mathbb{Z}} qr, \qquad \frac{p}{q} \le \frac{r}{s} \iff ps \le_{\mathbb{Z}} qr.
> $$

**Proof:**
Compute the difference:

$$
\frac{r}{s} - \frac{p}{q} = \frac{rq - ps}{qs}.
$$

Since $q > 0$ and $s > 0$, their product satisfies $qs > 0$ in $\mathbb{Z}$. Therefore,

$$
\frac{p}{q} < \frac{r}{s} \iff \frac{rq - ps}{qs} \in \mathbb{Q}^+ \iff (rq - ps)(qs) >_{\mathbb{Z}} 0 \iff rq - ps >_{\mathbb{Z}} 0 \iff ps <_{\mathbb{Z}} qr.
$$

Combined with $\frac{p}{q} = \frac{r}{s} \iff ps = qr$, this also yields $\frac{p}{q} \le \frac{r}{s} \iff ps \le_{\mathbb{Z}} qr$. $\blacksquare$

> [!warning] Watch the Signs of Denominators!
> Lemma 9.2.2 **requires** both denominators $q$ and $s$ to be positive (or, more generally, to have the same sign, so that $qs > 0$). If $q$ and $s$ have opposite signs, then $qs < 0$ and cross-multiplication *reverses* the inequality! For example, $\frac{1}{-3} < \frac{1}{2}$ (a negative rational is less than a positive one), yet $1 \cdot 2 = 2 > -3 = (-3) \cdot 1$. Always normalize denominators to be positive before cross-multiplying inequalities.

## Ordered Field Axioms and Algebraic Inequalities

Just as $\mathbb{Q}$ served as our prototype for a field, $(\mathbb{Q}, +, \cdot, <)$ introduces the concept of an **ordered field**, which will govern both $\mathbb{Q}$ and $\mathbb{R}$.

> [!abstract] Definition: Ordered Field
> An **ordered field** is a field $(F, +, \cdot, 0, 1)$ equipped with a binary relation $<$ on $F$ satisfying:
> 1. **(Trichotomy)** For all $x, y \in F$, exactly one of $x < y$, $x = y$, or $y < x$ holds.
> 2. **(Transitivity)** For all $x, y, z \in F$, if $x < y$ and $y < z$, then $x < z$.
> 3. **(Additive Compatibility)** For all $x, y, z \in F$, if $x < y$, then $x + z < y + z$.
> 4. **(Multiplicative Compatibility)** For all $x, y, z \in F$, if $x < y$ and $0 < z$, then $xz < yz$.

Notice that axioms (1) and (2) say that $<$ is a strict total order on $F$ (in particular, irreflexivity $x \not< x$ is built into trichotomy since $x = x$ holds). Let us prove that $\mathbb{Q}$ satisfies all four axioms and extends the order on $\mathbb{Z}$.

> [!theorem] Theorem 9.2.3: $\mathbb{Q}$ is an Ordered Field Extending $\mathbb{Z}$
> Equipped with the relation $<$ defined via $\mathbb{Q}^+$, the rational numbers $(\mathbb{Q}, +, \cdot, <)$ form an ordered field. Moreover, the canonical embedding $\iota_{\mathbb{Z}}: \mathbb{Z} \hookrightarrow \mathbb{Q}$ is order-preserving: for all $m, n \in \mathbb{Z}$,
> $$
> m <_{\mathbb{Z}} n \iff \iota_{\mathbb{Z}}(m) < \iota_{\mathbb{Z}}(n).
> $$

**Proof:**
We first establish the three structural properties of the positive cone $\mathbb{Q}^+$:

- *Trichotomy of $\mathbb{Q}^+$:* Let $x = \frac{p}{q} \in \mathbb{Q}$. By trichotomy in $\mathbb{Z}$, the integer $pq$ satisfies exactly one of $pq > 0$, $pq = 0$, or $pq < 0$. By definition, $pq > 0 \iff x \in \mathbb{Q}^+$. Since $q \neq 0$, $pq = 0 \iff p = 0 \iff x = 0$ (Lemma 9.1.4). Finally, $pq < 0 \iff (-p)q > 0 \iff \frac{-p}{q} = -x \in \mathbb{Q}^+$. Hence every $x \in \mathbb{Q}$ satisfies exactly one of $x \in \mathbb{Q}^+$, $x = 0$, or $-x \in \mathbb{Q}^+$.

- *Additive closure of $\mathbb{Q}^+$:* Let $x, y \in \mathbb{Q}^+$. Using Lemma 9.1.2, write $x = \frac{p}{q}$ and $y = \frac{r}{s}$ with positive denominators $q, s \in \mathbb{Z}^+$. Since $pq > 0$ and $q > 0$, we must have $p > 0$; similarly, $r > 0$. Then $ps + qr > 0$ and $qs > 0$ in $\mathbb{Z}$, so $(ps + qr)(qs) > 0$, which proves $x + y = \frac{ps + qr}{qs} \in \mathbb{Q}^+$.

- *Multiplicative closure of $\mathbb{Q}^+$:* Let $x = \frac{p}{q}$ and $y = \frac{r}{s}$ belong to $\mathbb{Q}^+$, so $pq > 0$ and $rs > 0$ in $\mathbb{Z}$. Then $(pr)(qs) = (pq)(rs) > 0$, which proves $xy = \frac{pr}{qs} \in \mathbb{Q}^+$.

Now we deduce the four ordered field axioms directly from these cone properties:

1. **Trichotomy:** Given $x, y \in \mathbb{Q}$, apply trichotomy of $\mathbb{Q}^+$ to $y - x$: exactly one of $y - x \in \mathbb{Q}^+$ (meaning $x < y$), $y - x = 0$ (meaning $x = y$), or $-(y - x) = x - y \in \mathbb{Q}^+$ (meaning $y < x$) holds.
2. **Transitivity:** If $x < y$ and $y < z$, then $y - x \in \mathbb{Q}^+$ and $z - y \in \mathbb{Q}^+$. By additive closure of $\mathbb{Q}^+$, $z - x = (z - y) + (y - x) \in \mathbb{Q}^+$, so $x < z$.
3. **Additive Compatibility:** If $x < y$, then $(y + z) - (x + z) = y - x \in \mathbb{Q}^+$, so $x + z < y + z$.
4. **Multiplicative Compatibility:** If $x < y$ and $0 < z$, then $y - x \in \mathbb{Q}^+$ and $z = z - 0 \in \mathbb{Q}^+$. By multiplicative closure of $\mathbb{Q}^+$, $yz - xz = (y - x)z \in \mathbb{Q}^+$, so $xz < yz$.

Finally, for any $m, n \in \mathbb{Z}$, we have

$$
\iota_{\mathbb{Z}}(m) < \iota_{\mathbb{Z}}(n) \iff \frac{n}{1} - \frac{m}{1} = \frac{n - m}{1} \in \mathbb{Q}^+ \iff (n - m) \cdot 1 >_{\mathbb{Z}} 0 \iff m <_{\mathbb{Z}} n,
$$

confirming that $\iota_{\mathbb{Z}}$ is strictly order-preserving. $\blacksquare$

Now let us harvest the universal algebraic inequalities that hold in *every* ordered field—including Bernoulli's Inequality, which will become a key analytical weapon in Section 9.3 and Chapter 10. Recall that for any element $a$ of a field $F$, its natural-number powers $a^n$ ($n \in \mathbb{N}$) are defined recursively by $a^0 := 1$ and $a^{n+1} := a^n \cdot a$.

> [!theorem] Proposition 9.2.4: Universal Inequalities in Any Ordered Field
> Let $(F, +, \cdot, <)$ be any ordered field. For all $x, y, z, w \in F$:
> 1. If $x < y$ and $z < w$, then $x + z < y + w$.
> 2. $x > 0 \iff -x < 0$. If $x < y$ and $z < 0$, then $xz > yz$.
> 3. For every $x \in F \setminus \{0\}$, $x^2 > 0$. In particular, $1 > 0$ and $-1 < 0$.
> 4. If $x > 0$, then $x^{-1} > 0$. If $0 < x < y$, then $0 < y^{-1} < x^{-1}$.
> 5. If $0 \le x < y$, then $x^2 < y^2$; conversely, if $x, y \ge 0$ and $x^2 < y^2$, then $x < y$.
> 6. **(Bernoulli's Inequality)** For every $x \in F$ with $x \ge -1$ and every $n \in \mathbb{N}$,
>    $$
>    (1 + x)^n \ge 1 + nx,
>    $$
>    where $nx$ denotes the $n$-fold sum of $x$ (with $0x := 0$). Moreover, the inequality is strict whenever $x \neq 0$ and $n \ge 2$.

**Proof:**
1. By additive compatibility, $x < y \implies x + z < y + z$, and $z < w \implies y + z < y + w$; transitivity gives $x + z < y + w$.
2. Adding $-x$ to both sides of $x > 0$ gives $0 > -x$, i.e., $-x < 0$; conversely, adding $x$ to $-x < 0$ recovers $0 < x$. If $x < y$ and $z < 0$, then $-z > 0$, so multiplicative compatibility yields $x(-z) < y(-z)$, i.e., $-xz < -yz$. Adding $xz + yz$ to both sides gives $yz < xz$.
3. Let $x \neq 0$. By trichotomy, either $x > 0$ or $x < 0$. If $x > 0$, multiplying $x > 0$ by $x > 0$ gives $x^2 > 0$. If $x < 0$, then $-x > 0$, so $x^2 = (-x)^2 > 0$. Since $1 \neq 0$ in any field, $1 = 1^2 > 0$, and hence $-1 < 0$ by part (2).
4. Suppose $x > 0$. Since $x \neq 0$, we have $x^{-1} \neq 0$. If $x^{-1} < 0$, then part (2) applied to $x^{-1} < 0$ and $x > 0$ would yield $1 = x \cdot x^{-1} < 0$, contradicting part (3). By trichotomy, $x^{-1} > 0$. Now suppose $0 < x < y$. Then $x^{-1} > 0$ and $y^{-1} > 0$, so $x^{-1}y^{-1} > 0$. Multiplying $x < y$ by $x^{-1}y^{-1} > 0$ gives $y^{-1} < x^{-1}$, hence $0 < y^{-1} < x^{-1}$.
5. Suppose $0 \le x < y$. Notice that $y - x > 0$ and $y + x > 0$ (since $y > x \ge 0$). Thus $y^2 - x^2 = (y - x)(y + x) > 0$, so $x^2 < y^2$. Conversely, suppose $x, y \ge 0$ and $x^2 < y^2$. We cannot have $x = y$ (which would give $x^2 = y^2$) nor $x > y$ (which by the forward implication would give $x^2 > y^2$, contradicting trichotomy). Hence $x < y$.
6. We prove $(1 + x)^n \ge 1 + nx$ by induction on $n \in \mathbb{N}$. For the base case $n = 0$, both sides equal $1$, so $(1 + x)^0 = 1 \ge 1 + 0x$. Now assume $(1 + x)^n \ge 1 + nx$ for some $n \in \mathbb{N}$. Because $x \ge -1$, we have $1 + x \ge 0$. Multiplying both sides of the induction hypothesis by $1 + x \ge 0$ preserves the weak inequality:
   $$
   (1 + x)^{n+1} = (1 + x)^n (1 + x) \ge (1 + nx)(1 + x) = 1 + (n + 1)x + nx^2 \ge 1 + (n + 1)x,
   $$
   where the final inequality holds because $n \ge 0$ and $x^2 \ge 0$ (by part (3)), so $nx^2 \ge 0$. This completes the induction.

   For strictness when $x \neq 0$ and $n \ge 2$, we consider two cases. If $x = -1$, then $(1 + x)^n = 0^n = 0$, whereas $1 + nx = 1 - n \le -1 < 0$, so $(1 + x)^n > 1 + nx$ holds directly for all $n \ge 2$. If $x > -1$ and $x \neq 0$, then $1 + x > 0$ and $x^2 > 0$. For $n = 2$, $(1 + x)^2 = 1 + 2x + x^2 > 1 + 2x$. Inductively, if $(1 + x)^n > 1 + nx$ for some $n \ge 2$, multiplying by $1 + x > 0$ preserves strictness:
   $$
   (1 + x)^{n+1} > (1 + nx)(1 + x) = 1 + (n + 1)x + nx^2 > 1 + (n + 1)x. \qquad \blacksquare
   $$

> [!note] Why Finite Fields and $\mathbb{C}$ Cannot Be Ordered
> Proposition 9.2.4(3) has an immediate, sweeping consequence: in *any* ordered field $F$, we have $1 > 0$, hence by induction $1 + 1 + \dots + 1 > 0$ for every finite sum of $1$'s. Therefore every ordered field must have characteristic $0$ (in particular, no finite field such as $\mathbb{Z}/p\mathbb{Z}$ can be ordered). Moreover, because every square is non-negative, no field containing an element $i$ with $i^2 = -1$ (such as the complex numbers $\mathbb{C}$ in Chapter 11) can ever be made into an ordered field!

In $\mathbb{Q}$, something even stronger is true: not only *can* $\mathbb{Q}$ be ordered, its field structure leaves us *zero choice* about how to order it.

> [!example] Example: Uniqueness of the Field Ordering on $\mathbb{Q}$
> Prove that the relation $<$ constructed in Theorem 9.2.3 is the **unique** relation on $\mathbb{Q}$ making $(\mathbb{Q}, +, \cdot, <)$ into an ordered field.

**Solution:**
Suppose $\prec$ is *any* binary relation making $(\mathbb{Q}, +, \cdot, \prec)$ into an ordered field, and let $P := \{x \in \mathbb{Q} \mid 0 \prec x\}$ be its positive cone. We will show that $P = \mathbb{Q}^+$.

First, by Proposition 9.2.4(3) applied to $(\mathbb{Q}, +, \cdot, \prec)$, we have $0 \prec 1$, so $1 \in P$. By induction on $n \in \mathbb{N}^+$, every positive integer lies in $P$: $1 \in P$, and if $n \in P$, then additive compatibility ($0 \prec 1 \implies n \prec n + 1$) and transitivity ($0 \prec n \prec n + 1$) give $n + 1 \in P$. Next, by Proposition 9.2.4(4), for every $q \in \mathbb{Z}^+$, since $q \in P$ we also have $q^{-1} \in P$.

Now take any $x \in \mathbb{Q}^+$ (in our standard order). By Theorem 9.1.8, we can write $x = \frac{p}{q} = p \cdot q^{-1}$ with $p, q \in \mathbb{Z}^+$. Since $p \in P$ and $q^{-1} \in P$, multiplicative compatibility for $\prec$ gives $x = p \cdot q^{-1} \in P$. Thus $\mathbb{Q}^+ \subseteq P$.

Conversely, suppose $x \in P$. By trichotomy of the standard order $<$, either $x \in \mathbb{Q}^+$, $x = 0$, or $-x \in \mathbb{Q}^+$. We cannot have $x = 0$, since $0 \not\prec 0$. If $-x \in \mathbb{Q}^+$, then by what we just proved $-x \in P$, meaning $0 \prec -x$; adding $x$ to both sides would yield $x \prec 0$, contradicting $0 \prec x$ by trichotomy of $\prec$. Hence $x \in \mathbb{Q}^+$.

Therefore $P = \mathbb{Q}^+$. Consequently, for all $x, y \in \mathbb{Q}$,

$$
x \prec y \iff 0 \prec y - x \iff y - x \in P \iff y - x \in \mathbb{Q}^+ \iff x < y.
$$

Thus $\prec$ coincides identically with $<$. $\blacksquare$

## Absolute Value and the Archimedean Property

To measure distances between rational numbers—an essential step for discussing approximation and sequences in Section 9.3—we introduce the absolute value.

> [!abstract] Definition: Absolute Value
> In any ordered field $(F, +, \cdot, <)$ (and in particular in $\mathbb{Q}$), the **absolute value** $|x|$ of an element $x \in F$ is defined by
> $$
> |x| := \begin{cases}
> x & \text{if } x \ge 0, \\
> -x & \text{if } x < 0.
> \end{cases}
> $$

Let us record and prove the standard metric properties of $|\cdot|$.

> [!theorem] Proposition 9.2.5: Properties of the Absolute Value and Triangle Inequalities
> In any ordered field $F$, for all $x, y \in F$ and $a \in F$:
> 1. $|x| \ge 0$, with $|x| = 0 \iff x = 0$; $|-x| = |x|$; and $-|x| \le x \le |x|$.
> 2. For $a \ge 0$, $|x| \le a \iff -a \le x \le a$ (and for $a > 0$, $|x| < a \iff -a < x < a$).
> 3. $|xy| = |x||y|$, and for $x \neq 0$, $|x^{-1}| = |x|^{-1}$.
> 4. **(Triangle Inequality)** $|x + y| \le |x| + |y|$.
> 5. **(Reverse Triangle Inequality)** $\big||x| - |y|\big| \le |x - y|$.

**Proof:**
1. If $x \ge 0$, then $|x| = x \ge 0$, $-|x| = -x \le 0 \le x = |x|$, and if $x > 0$ then $-x < 0$ so $|-x| = -(-x) = x = |x|$ (while for $x = 0$, $|-0| = |0| = 0$). If $x < 0$, then $-x > 0$, so $|x| = -x > 0$, $|-x| = -x = |x|$, and $-|x| = x < 0 < -x = |x|$. Clearly $|x| = 0 \iff x = 0$.
2. Suppose $a \ge 0$. If $|x| \le a$, then $-a \le -|x| \le x \le |x| \le a$ by part (1). Conversely, if $-a \le x \le a$, then both $x \le a$ and $-x \le a$, and since $|x|$ equals either $x$ or $-x$, we get $|x| \le a$. The strict version for $a > 0$ follows identically by replacing $\le$ with $<$.
3. Checking the four sign cases for $x, y$: if $x, y \ge 0$, then $xy \ge 0$ and $|xy| = xy = |x||y|$; if $x \ge 0$ and $y < 0$, then $xy \le 0$ and $|xy| = -(xy) = x(-y) = |x||y|$; the case $x < 0, y \ge 0$ is symmetric; and if $x < 0, y < 0$, then $xy > 0$ and $|xy| = xy = (-x)(-y) = |x||y|$. For $x \neq 0$, applying multiplicativity to $x \cdot x^{-1} = 1$ gives $|x||x^{-1}| = |1| = 1$, hence $|x^{-1}| = |x|^{-1}$.
4. By part (1), $-|x| \le x \le |x|$ and $-|y| \le y \le |y|$. Adding these inequalities gives
   $$
   -(|x| + |y|) \le x + y \le |x| + |y|.
   $$
   Since $|x| + |y| \ge 0$, part (2) immediately yields $|x + y| \le |x| + |y|$.
5. Write $x = (x - y) + y$. By the Triangle Inequality (4), $|x| \le |x - y| + |y|$, so $|x| - |y| \le |x - y|$. Swapping $x$ and $y$ gives $|y| - |x| \le |y - x| = |-(x - y)| = |x - y|$, i.e., $-|x - y| \le |x| - |y|$. Since $|x - y| \ge 0$, part (2) yields $\big||x| - |y|\big| \le |x - y|$. $\blacksquare$

Now we come to a pivotal property of $\mathbb{Q}$ that does *not* hold in every ordered field (as Problem 9.2.2 will prove!). Intuitively, it says that $\mathbb{Q}$ contains neither "infinitely large" numbers surpassing every natural number nor "infinitely small" positive numbers (infinitesimals) sitting strictly between $0$ and every reciprocal $1/n$.

> [!theorem] Theorem 9.2.6: The Archimedean Property and Floor Function in $\mathbb{Q}$
> The ordered field $\mathbb{Q}$ satisfies the following properties:
> 1. **(Archimedean Property)** For every $x \in \mathbb{Q}$, there exists $n \in \mathbb{N}$ such that $n > x$.
> 2. **(Reciprocal Form)** For every $\varepsilon \in \mathbb{Q}^+$, there exists $n \in \mathbb{N}^+$ such that $\frac{1}{n} < \varepsilon$.
> 3. **(Floor Function)** For every $x \in \mathbb{Q}$, there exists a unique integer $m \in \mathbb{Z}$, denoted $\lfloor x \rfloor$, such that $m \le x < m + 1$.

**Proof:**
1. Let $x \in \mathbb{Q}$, and write $x = \frac{p}{q}$ with $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^+$. Set $n := |p| + 1 \in \mathbb{N}^+$. Because $q \ge 1$ and $|p| + 1 > 0$, we have
   $$
   nq = (|p| + 1)q \ge |p| + 1 > |p| \ge p.
   $$
   By Lemma 9.2.2 (with $n = \frac{n}{1}$), $p \cdot 1 < n \cdot q$ implies $x = \frac{p}{q} < n$.

2. Let $\varepsilon \in \mathbb{Q}^+$. Then $\varepsilon^{-1} \in \mathbb{Q}^+$ by Proposition 9.2.4(4). Applying part (1) to $\varepsilon^{-1}$ yields $n \in \mathbb{N}$ such that $n > \varepsilon^{-1} > 0$. Thus $n \in \mathbb{N}^+$, and taking reciprocals via Proposition 9.2.4(4) gives $0 < \frac{1}{n} < \varepsilon$.

3. Let $x \in \mathbb{Q}$. We prove existence using part (1) and the Well-Ordering Principle of $\mathbb{N}$ (note that this proof will apply verbatim to any Archimedean ordered field, including $\mathbb{R}$ in Chapter 10!). Apply part (1) to $-x$ to obtain $k \in \mathbb{N}$ with $k > -x$, so $-k < x$. Consider the subset of natural numbers
   $$
   E := \{j \in \mathbb{N} \mid -k + j > x\}.
   $$
   Applying part (1) to $x + k$ yields $N \in \mathbb{N}$ with $N > x + k$, i.e., $-k + N > x$, so $N \in E$ and $E$ is nonempty. By the Well-Ordering Principle of $\mathbb{N}$, $E$ has a least element $j_0 \in E$. Because $-k + 0 = -k < x$, we have $0 \notin E$, so $j_0 \ge 1$ and hence $j_0 - 1 \in \mathbb{N}$. By minimality of $j_0$, we have $j_0 - 1 \notin E$. Setting $m := -k + (j_0 - 1) \in \mathbb{Z}$ therefore gives
   $$
   m \le x < m + 1.
   $$
   (Concretely for $x = \frac{p}{q}$ with $q > 0$, Euclidean division in Chapter 8 writes $p = mq + r$ with $0 \le r < q$, immediately producing this exact integer $m = \lfloor p/q \rfloor$!)

   For uniqueness, suppose $m, m' \in \mathbb{Z}$ both satisfy $m \le x < m + 1$ and $m' \le x < m' + 1$. Then $m \le x < m' + 1$, so $m < m' + 1$. Because $m$ and $m'$ are integers, this implies $m \le m'$. Symmetrically, $m' \le x < m + 1$ implies $m' \le m$, and hence $m = m'$. $\blacksquare$

## Order Density and Countability of $\mathbb{Q}$

In $\mathbb{N}$ and $\mathbb{Z}$, every element $n$ has an immediate successor $n + 1$: nothing lies strictly between $n$ and $n + 1$. In $\mathbb{Q}$, that discreteness evaporates completely.

> [!theorem] Theorem 9.2.7: Order Density of $\mathbb{Q}$
> For all $x, y \in \mathbb{Q}$ with $x < y$, there exists $z \in \mathbb{Q}$ such that $x < z < y$. Consequently, every nonempty open rational interval
> $$
> (x, y)_{\mathbb{Q}} := \{z \in \mathbb{Q} \mid x < z < y\} \qquad (x < y)
> $$
> is infinite.

**Proof:**
Given $x, y \in \mathbb{Q}$ with $x < y$, set $z := \frac{x + y}{2} = (x + y) \cdot 2^{-1} \in \mathbb{Q}$. Adding $x$ to both sides of $x < y$ yields $2x < x + y$, and adding $y$ yields $x + y < 2y$. Since $2 = 1 + 1 > 0$, Proposition 9.2.4(4) gives $2^{-1} > 0$, so multiplying $2x < x + y < 2y$ by $2^{-1}$ yields

$$
x < \frac{x + y}{2} < y.
$$

To prove rigorously that $(x, y)_{\mathbb{Q}}$ is infinite, define a sequence $(z_n)_{n \in \mathbb{N}}$ recursively by

$$
z_0 := \frac{x + y}{2}, \qquad z_{n+1} := \frac{x + z_n}{2} \quad (n \in \mathbb{N}).
$$

By induction on $n \in \mathbb{N}$, using the midpoint inequality just proved, we have $x < z_{n+1} < z_n < y$ for every $n \in \mathbb{N}$. Thus every $z_n$ lies in $(x, y)_{\mathbb{Q}}$, and by induction $m < n \implies z_n < z_m$. In particular, the map $n \mapsto z_n$ is an injection from $\mathbb{N}$ into $(x, y)_{\mathbb{Q}}$, proving that $(x, y)_{\mathbb{Q}}$ is infinite. $\blacksquare$

Because $\mathbb{Q}$ is order-dense—packed infinitely densely into every tiny interval $(x, y)_{\mathbb{Q}}$, no matter how minuscule $y - x$ is—our geometric intuition might naturally guess that $\mathbb{Q}$ must be *strictly larger* in cardinality than the sparse, discrete set $\mathbb{N}$. Yet Georg Cantor stunned the nineteenth-century mathematical world by showing that this intuition is completely false: $\mathbb{Q}$ has the exact same size $\aleph_0$ as $\mathbb{N}$!

Using Theorem 9.1.8 (Unique Lowest-Terms Representation) together with the Cantor–Schröder–Bernstein Theorem from Chapter 6, we can give a completely airtight proof that requires **no Axiom of Choice**.

> [!theorem] Theorem 9.2.8: Countability of $\mathbb{Q}$
> The set $\mathbb{Q}$ is countably infinite; that is, $\mathbb{Q} \sim \mathbb{N}$ (equivalently, $|\mathbb{Q}| = \aleph_0$).

**Proof:**
We exhibit injections in both directions between $\mathbb{N}$ and $\mathbb{Q}$ and invoke the Cantor–Schröder–Bernstein Theorem (Chapter 6).

1. **$\mathbb{N} \preceq \mathbb{Q}$:** Restricting the canonical embedding $\iota_{\mathbb{Z}}: \mathbb{Z} \hookrightarrow \mathbb{Q}$ to $\mathbb{N}$ defines an injection $f: \mathbb{N} \to \mathbb{Q}$ via $f(n) := \frac{n}{1}$. Thus $\mathbb{N} \preceq \mathbb{Q}$.

2. **$\mathbb{Q} \preceq \mathbb{N}$:** By Theorem 9.1.8, every $x \in \mathbb{Q}$ has a *unique* canonical representation $x = \frac{p}{q}$ with $p \in \mathbb{Z}$, $q \in \mathbb{Z}^+$, and $\gcd(p, q) = 1$. Define $g: \mathbb{Q} \to \mathbb{Z} \times \mathbb{Z}^+$ by setting $g(x) := (p, q)$. This map is well-defined by uniqueness of the canonical pair, and it is injective because if $g(x) = g(y) = (p, q)$, then $x = \frac{p}{q} = y$.

   Now recall from Chapter 6 (and Chapter 8) the explicit bijections:
   - $\tau: \mathbb{Z} \xrightarrow{\sim} \mathbb{N}$ defined by $\tau(p) = 2p$ for $p \ge 0$ and $\tau(p) = -2p - 1$ for $p < 0$,
   - $\sigma: \mathbb{Z}^+ \xrightarrow{\sim} \mathbb{N}$ defined by $\sigma(q) = q - 1$,
   - the Cantor pairing bijection $\pi: \mathbb{N} \times \mathbb{N} \xrightarrow{\sim} \mathbb{N}$ given by $\pi(a, b) = \frac{(a + b)(a + b + 1)}{2} + b$.

   Composing these bijections produces an explicit bijection $\Phi: \mathbb{Z} \times \mathbb{Z}^+ \xrightarrow{\sim} \mathbb{N}$ given by $\Phi(p, q) := \pi(\tau(p), \sigma(q))$. Therefore the composition $\Phi \circ g: \mathbb{Q} \to \mathbb{N}$ is an injection, proving $\mathbb{Q} \preceq \mathbb{N}$.

By the Cantor–Schröder–Bernstein Theorem, $\mathbb{N} \preceq \mathbb{Q}$ and $\mathbb{Q} \preceq \mathbb{N}$ imply $\mathbb{Q} \sim \mathbb{N}$, so $|\mathbb{Q}| = \aleph_0$. $\blacksquare$

Pause and reflect on the profound tension between Theorems 9.2.7 and 9.2.8. As a *linear order*, $(\mathbb{Q}, <)$ could hardly look more different from $(\mathbb{N}, <)$: $\mathbb{N}$ is well-ordered and discrete, while $\mathbb{Q}$ has no endpoints and is infinitely dense between any two points. Yet as bare *sets*, forgetting the order, $\mathbb{Q}$ and $\mathbb{N}$ can be paired off one-to-one without a single element left over! Notice also how Theorem 9.1.8 allowed us to define the injection $g: \mathbb{Q} \hookrightarrow \mathbb{Z} \times \mathbb{Z}^+$ constructively without appealing to the Axiom of Choice to pick representatives out of equivalence classes.

> [!figure] Figure Placeholder: Figure 9.3 - Constructive Injection $\Phi \circ g: \mathbb{Q} \hookrightarrow \mathbb{N}$
> *Antidiagonal Cantor enumeration of $\mathbb{Z} \times \mathbb{Z}^+$ via $\Phi(p, q) = \pi(\tau(p), \sigma(q))$, distinguishing canonical lowest-terms fractions (colored by sign) from skipped reducible pairs without invoking the Axiom of Choice.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch09 - The Rational Numbers/fig_9_3_countability_grid/fig_9_3_countability_grid.webp`

Cantor–Schröder–Bernstein guarantees that a bijection $\mathbb{Q} \leftrightarrow \mathbb{N}$ exists, and even produces one algorithmically, though its formula is somewhat indirect. Can we write down a clean, closed-form bijection between $\mathbb{Q}^+$ and $\mathbb{N}^+$ directly? Using the Fundamental Theorem of Arithmetic from Chapter 8, the answer is a resounding yes!

> [!example] Example: An Explicit Bijection $\mathbb{Q}^+ \xrightarrow{\sim} \mathbb{N}^+$ via Prime Factorization
> Let $p_1 < p_2 < p_3 < \dots$ be the strictly increasing enumeration of all prime numbers ($p_1 = 2, p_2 = 3, p_3 = 5, \dots$). Use the Fundamental Theorem of Arithmetic (Chapter 8) to construct an explicit bijection $\Psi: \mathbb{Q}^+ \xrightarrow{\sim} \mathbb{N}^+$, and prove rigorously that $\Psi$ is both injective and surjective.

**Solution:**
First, we establish that every positive rational number $x \in \mathbb{Q}^+$ has a unique **signed prime factorization**

$$
x = \prod_{i=1}^{\infty} p_i^{e_i},
$$

where $(e_i)_{i \ge 1}$ is a sequence of integers $e_i \in \mathbb{Z}$ with only finitely many nonzero entries (so the product is effectively finite, with the empty product equal to $1$). Indeed, by Theorem 9.1.8, write $x = \frac{a}{b}$ uniquely with $a, b \in \mathbb{Z}^+$ and $\gcd(a, b) = 1$. By the Fundamental Theorem of Arithmetic, $a = \prod_{i=1}^\infty p_i^{\alpha_i}$ and $b = \prod_{i=1}^\infty p_i^{\beta_i}$ for unique finitely supported sequences $(\alpha_i), (\beta_i)$ in $\mathbb{N}$. Because $\gcd(a, b) = 1$, no prime divides both $a$ and $b$, so for every $i \ge 1$ at least one of $\alpha_i, \beta_i$ is $0$. Setting $e_i := \alpha_i - \beta_i \in \mathbb{Z}$ gives a finitely supported integer sequence with $x = \prod_{i=1}^\infty p_i^{e_i}$. Conversely, if $x = \prod_{i=1}^\infty p_i^{e_i}$ for any finitely supported sequence $(e_i)$ in $\mathbb{Z}$, grouping the positive exponents into $A := \prod_{e_i > 0} p_i^{e_i}$ and negative exponents into $B := \prod_{e_i < 0} p_i^{-e_i}$ yields $x = \frac{A}{B}$ with $A, B \in \mathbb{Z}^+$ and $\gcd(A, B) = 1$; uniqueness of the reduced form (Theorem 9.1.8) and uniqueness of prime factorization in $\mathbb{Z}^+$ then force $e_i = \alpha_i - \beta_i$ for all $i \ge 1$.

Now take the explicit bijection $\tau: \mathbb{Z} \xrightarrow{\sim} \mathbb{N}$ defined by

$$
\tau(e) := \begin{cases}
2e & \text{if } e \ge 0, \\
-2e - 1 & \text{if } e < 0.
\end{cases}
$$

Crucially, $\tau(0) = 0$! Therefore, whenever $(e_i)_{i \ge 1}$ has only finitely many nonzero integer terms, the sequence $(\tau(e_i))_{i \ge 1}$ has only finitely many nonzero natural-number terms. We define $\Psi: \mathbb{Q}^+ \to \mathbb{N}^+$ by

$$
\Psi\!\left(\prod_{i=1}^{\infty} p_i^{e_i}\right) := \prod_{i=1}^{\infty} p_i^{\tau(e_i)}.
$$

For instance, $\Psi(1) = 1$, $\Psi(2) = 2^{\tau(1)} = 4$, $\Psi(1/2) = 2^{\tau(-1)} = 2$, and $\Psi(3/2) = 2^{\tau(-1)} \cdot 3^{\tau(1)} = 2^1 \cdot 3^2 = 18$.

- **Well-definedness:** Because the sequence $(e_i)$ is uniquely determined by $x \in \mathbb{Q}^+$ and $\tau(0) = 0$, the product $\prod_{i=1}^\infty p_i^{\tau(e_i)}$ is a well-defined positive integer.
- **Injectivity:** Suppose $\Psi(x) = \Psi(y)$, where $x = \prod_{i=1}^\infty p_i^{e_i}$ and $y = \prod_{i=1}^\infty p_i^{e_i'}$. Then $\prod_{i=1}^\infty p_i^{\tau(e_i)} = \prod_{i=1}^\infty p_i^{\tau(e_i')}$ in $\mathbb{N}^+$. By uniqueness of prime factorization in $\mathbb{N}^+$, we have $\tau(e_i) = \tau(e_i')$ for every $i \ge 1$. Because $\tau$ is injective, $e_i = e_i'$ for all $i \ge 1$, hence $x = y$.
- **Surjectivity:** Let $n \in \mathbb{N}^+$. Factor $n = \prod_{i=1}^\infty p_i^{k_i}$ with $k_i \in \mathbb{N}$ finitely supported (all $k_i = 0$ if $n = 1$). Since $\tau$ is bijective with $\tau^{-1}(0) = 0$, setting $e_i := \tau^{-1}(k_i) \in \mathbb{Z}$ produces a finitely supported sequence in $\mathbb{Z}$. Defining $x := \prod_{i=1}^\infty p_i^{e_i} \in \mathbb{Q}^+$ gives
  $$
  \Psi(x) = \prod_{i=1}^{\infty} p_i^{\tau(\tau^{-1}(k_i))} = \prod_{i=1}^{\infty} p_i^{k_i} = n.
  $$

Thus $\Psi: \mathbb{Q}^+ \xrightarrow{\sim} \mathbb{N}^+$ is a completely explicit bijection! (Extending $\Psi$ via $0 \mapsto 0$, $x \mapsto 2\Psi(x)$ for $x > 0$, and $x \mapsto 2\Psi(-x) - 1$ for $x < 0$ immediately yields a direct bijection $\mathbb{Q} \xrightarrow{\sim} \mathbb{N}$.) $\blacksquare$

## 9.2 Exercises

### Problem 9.2.1: Cantor's Back-and-Forth Theorem for Countable Dense Linear Orders

> [!abstract] Problem Statement
> A strict total order $(A, <_A)$ is called a **dense linear order without endpoints** if:
> - for all $x, y \in A$ with $x <_A y$, there exists $z \in A$ such that $x <_A z <_A y$, and
> - for every $x \in A$, there exist $u, v \in A$ such that $u <_A x <_A v$.
>
> 1. Let $(A, <_A)$ and $(B, <_B)$ be any two countably infinite dense linear orders without endpoints. By fixing enumerations $A = \{a_0, a_1, a_2, \dots\}$ and $B = \{b_0, b_1, b_2, \dots\}$ and constructing a nested chain of finite partial order-isomorphisms (alternating between adding the first unused element of $A$ to the domain and the first unused element of $B$ to the range), prove that there exists an order-isomorphism $f: A \xrightarrow{\sim} B$ (i.e., a bijection satisfying $x <_A y \iff f(x) <_B f(y)$).
> 2. Deduce that $(\mathbb{Q}, <)$, $(\mathbb{Z}[1/2], <)$, and $((0, 1)_{\mathbb{Q}}, <)$ are all pairwise order-isomorphic.

### Problem 9.2.2: A Non-Archimedean Ordered Field

> [!abstract] Problem Statement
> Let $\mathbb{Q}[t]$ denote the integral domain of polynomials in one indeterminate $t$ with rational coefficients, and let $\mathbb{Q}(t) := \mathrm{Frac}(\mathbb{Q}[t])$ be its field of fractions (rational functions $f(t)/g(t)$ with $g \neq 0$). Call a nonzero polynomial $f(t) = c_d t^d + c_{d-1} t^{d-1} + \dots + c_0 \in \mathbb{Q}[t]$ ($c_d \neq 0$) **leading-positive** if $c_d > 0$, and define
> $$
> P_{\infty} := \left\{\frac{f(t)}{g(t)} \in \mathbb{Q}(t) \;\middle|\; f(t)g(t) \text{ is leading-positive}\right\}.
> $$
> 1. Prove that $P_{\infty}$ is well-defined and determines an ordered field structure $<_{\infty}$ on $\mathbb{Q}(t)$ extending the standard order on $\mathbb{Q}$.
> 2. Prove that $(\mathbb{Q}(t), <_{\infty})$ violates the Archimedean Property by showing that $t >_{\infty} n$ for every $n \in \mathbb{N}$, and consequently $0 <_{\infty} t^{-1} <_{\infty} \frac{1}{n}$ for every $n \in \mathbb{N}^+$ (an *infinitesimal* element).
> 3. Define a second ordering $<_{0}$ on $\mathbb{Q}(t)$ by declaring a nonzero polynomial positive if its *lowest-degree* nonzero coefficient is positive. Prove that $<_0$ also makes $\mathbb{Q}(t)$ a non-Archimedean ordered field, and show that $0 <_0 t <_0 \frac{1}{n}$ for every $n \in \mathbb{N}^+$.

### Problem 9.2.3: Open Intervals and Order-Automorphisms of $(\mathbb{Q}, <)$

> [!abstract] Problem Statement
> 1. Prove that for all $a, b \in \mathbb{Q}$ with $a < b$, the open rational interval $(a, b)_{\mathbb{Q}} = \{x \in \mathbb{Q} \mid a < x < b\}$ has neither a least element nor a greatest element.
> 2. Contrast the algebraic rigidity of $\mathbb{Q}$ (Problem 9.1.2) with its order flexibility: let $\mathrm{Aut}_{\mathrm{ord}}(\mathbb{Q}, <)$ be the set of all order-preserving bijections $\varphi: \mathbb{Q} \to \mathbb{Q}$ ($x < y \iff \varphi(x) < \varphi(y)$). Prove that $\mathrm{Aut}_{\mathrm{ord}}(\mathbb{Q}, <)$ is **uncountable** (i.e., $|\mathrm{Aut}_{\mathrm{ord}}(\mathbb{Q}, <)| \ge 2^{\aleph_0}$).

### Problem 9.2.4: The Mediant Inequality and Farey Neighbors

> [!abstract] Problem Statement
> Let $\frac{p}{q}$ and $\frac{r}{s}$ be rational numbers with $q, s \in \mathbb{Z}^+$ and $\frac{p}{q} < \frac{r}{s}$.
> 1. Prove that the mediant lies strictly between them:
>    $$
>    \frac{p}{q} < \frac{p + r}{q + s} < \frac{r}{s}.
>    $$
> 2. Suppose further that $rq - ps = 1$ (such fractions are called **Farey neighbors**). Prove that $\frac{p}{q}$, $\frac{r}{s}$, and their mediant $\frac{p + r}{q + s}$ are all automatically in canonical lowest terms, and prove that $\frac{p + r}{q + s}$ is the **unique** rational number of smallest positive denominator lying strictly between $\frac{p}{q}$ and $\frac{r}{s}$.

### Problem 9.2.5: Characterization of Archimedean Ordered Fields

> [!abstract] Problem Statement
> Let $(F, +, \cdot, <)$ be an ordered field.
> 1. Prove that $F$ contains a unique ordered subfield isomorphic to $(\mathbb{Q}, +, \cdot, <)$ (so we may identify $\mathbb{Q} \subseteq F$).
> 2. Prove that $F$ satisfies the Archimedean Property ($\forall x \in F, \, \exists n \in \mathbb{N}, \, n > x$) if and only if $\mathbb{Q}$ is order-dense in $F$ (that is, for all $x, y \in F$ with $x < y$, there exists $q \in \mathbb{Q}$ such that $x < q < y$).
> 3. Prove that the dyadic rationals $\mathbb{Z}[1/2]$ are already order-dense in $\mathbb{Q}$: for all $x, y \in \mathbb{Q}$ with $x < y$, there exist $m \in \mathbb{Z}$ and $k \in \mathbb{N}$ such that $x < \frac{m}{2^k} < y$.

### Problem 9.2.6: The Calkin–Wilf Bijection

> [!abstract] Problem Statement
> Define a function $T: \mathbb{N}^+ \to \mathbb{Q}^+$ recursively as follows: set $T(1) := \frac{1}{1}$, and whenever $T(n) = \frac{p}{q}$ in canonical lowest-terms representation ($p, q \in \mathbb{Z}^+$, $\gcd(p, q) = 1$), set
> $$
> T(2n) := \frac{p}{p + q}, \qquad T(2n + 1) := \frac{p + q}{q}.
> $$
> 1. Prove by induction that for every $n \in \mathbb{N}^+$, the fractions $\frac{p}{p + q}$ and $\frac{p + q}{q}$ produced at each step are automatically in canonical lowest terms, with $T(2n) < 1$ and $T(2n + 1) > 1$.
> 2. Prove rigorously that $T: \mathbb{N}^+ \to \mathbb{Q}^+$ is a bijection.

---

# 9.3 The Incompleteness of $\mathbb{Q}$

## The Pythagorean Crisis and the Rational Root Theorem

Pause and take stock of what $\mathbb{Q}$ achieves. It is a field in which every linear equation $ax + b = 0$ ($a \neq 0$) has a unique solution. It carries a unique field ordering, satisfies the Archimedean Property, and is order-dense everywhere: between any two distinct points on the rational line sit infinitely many other rationals.

To the ancient Pythagoreans, it seemed inconceivable that any geometric length could escape a ratio of whole numbers. Yet consider the simplest nonlinear equation in geometry: the diagonal of a unit square has squared length $1^2 + 1^2 = 2$, leading directly to the equation $x^2 = 2$. Can we solve $x^2 = 2$ inside $\mathbb{Q}$?

> [!theorem] Theorem 9.3.1: No Rational Square Root of $2$
> There exists no rational number $q \in \mathbb{Q}$ such that $q^2 = 2$.

We present **two** classic proofs of Theorem 9.3.1: the first leverages the prime-factorization machinery of Chapter 8 directly, while the second uses Fermat's method of infinite descent (via the Well-Ordering Principle of $\mathbb{N}$) and requires not even prime factorization.

**Proof 1 (Via Unique Factorization and the $2$-adic Valuation):**
Suppose for contradiction that there exists $q \in \mathbb{Q}$ with $q^2 = 2$. Write $q = \frac{a}{b}$ with $a, b \in \mathbb{Z}$ and $b \neq 0$. Then $a^2 = 2b^2$. Since $b \neq 0$, we have $2b^2 \neq 0$, so $a \neq 0$.

Recall from Chapter 8 that for any nonzero integer $n \in \mathbb{Z}^*$, its **$2$-adic valuation** $v_2(n) \in \mathbb{N}$—the exact exponent of the prime $2$ in the unique prime factorization of $|n|$—satisfies $v_2(mn) = v_2(m) + v_2(n)$ and $v_2(2) = 1$. Computing $v_2$ on both sides of $a^2 = 2b^2$ gives

$$
2 v_2(a) = v_2(a^2) = v_2(2b^2) = v_2(2) + v_2(b^2) = 1 + 2 v_2(b).
$$

The left-hand side is an even integer whereas the right-hand side is an odd integer, contradicting the uniqueness of remainder modulo $2$ (Euclidean Division, Chapter 8). Hence no such $q \in \mathbb{Q}$ exists. $\blacksquare$

**Proof 2 (Via Infinite Descent / Well-Ordering):**
Suppose for contradiction that there exists $q \in \mathbb{Q}$ with $q^2 = 2$. Replacing $q$ by $|q| > 0$, we may write $|q| = \frac{a}{b}$ with $a, b \in \mathbb{Z}^+$ satisfying $a^2 = 2b^2$. Thus the set

$$
B := \{b \in \mathbb{Z}^+ \mid \exists a \in \mathbb{Z}^+, \; a^2 = 2b^2\}
$$

is a nonempty subset of $\mathbb{N}$. By the Well-Ordering Principle of $\mathbb{N}$, $B$ possesses a least element $b_0 \in B$, along with $a_0 \in \mathbb{Z}^+$ such that $a_0^2 = 2b_0^2$.

Since $a_0^2 = 2b_0^2$ is even, $a_0$ itself must be even (if $a_0 = 2k + 1$ were odd, then $a_0^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$ would be odd). Write $a_0 = 2a_1$ with $a_1 \in \mathbb{Z}^+$. Substituting into $a_0^2 = 2b_0^2$ yields $4a_1^2 = 2b_0^2$, and cancelling $2$ gives $b_0^2 = 2a_1^2$. By the exact same parity argument, $b_0$ must be even, so $b_0 = 2b_1$ for some $b_1 \in \mathbb{Z}^+$ with $b_1 < b_0$. Substituting once more gives $4b_1^2 = 2a_1^2$, hence $a_1^2 = 2b_1^2$. This shows $b_1 \in B$ with $b_1 < b_0$, contradicting the minimality of $b_0$. $\blacksquare$

> [!note] Staying Strictly Inside $\mathbb{Q}$
> Notice how carefully Theorem 9.3.1 is phrased: we have **not** said "$\sqrt{2}$ is irrational," because we have not yet constructed a number system in which an object called $\sqrt{2}$ exists! Everything we prove in this chapter lives strictly inside $\mathbb{Q}$. Once we construct $\mathbb{R}$ in Chapter 10 and prove the existence of a positive real number $\sqrt{2} \in \mathbb{R}$ satisfying $(\sqrt{2})^2 = 2$, Theorem 9.3.1 will immediately tell us that $\sqrt{2} \in \mathbb{R} \setminus \mathbb{Q}$.

The obstruction revealed by $x^2 = 2$ is far from an isolated quirk. A general divisibility theorem over $\mathbb{Z}$ allows us to test *any* polynomial equation with integer coefficients for rational solutions.

> [!theorem] Theorem 9.3.2: Rational Root Theorem
> Let
> $$
> f(x) = a_d x^d + a_{d-1} x^{d-1} + \dots + a_1 x + a_0
> $$
> be a polynomial of degree $d \ge 1$ with integer coefficients $a_0, a_1, \dots, a_d \in \mathbb{Z}$ such that $a_d \neq 0$ and $a_0 \neq 0$. If $q = \frac{p}{r} \in \mathbb{Q}$ is written in canonical lowest terms ($p \in \mathbb{Z}$, $r \in \mathbb{Z}^+$, $\gcd(p, r) = 1$) and satisfies $f(q) = 0$, then
> $$
> p \mid a_0 \qquad \text{and} \qquad r \mid a_d.
> $$

**Proof:**
Substitute $q = \frac{p}{r}$ into $f(q) = 0$ and multiply both sides by $r^d \in \mathbb{Z}^+$ to clear denominators:

$$
a_d p^d + a_{d-1} p^{d-1} r + \dots + a_1 p r^{d-1} + a_0 r^d = 0.
$$

First isolate the constant-coefficient term on the left-hand side:

$$
a_0 r^d = -p\left(a_d p^{d-1} + a_{d-1} p^{d-2} r + \dots + a_1 r^{d-1}\right).
$$

This shows that $p \mid a_0 r^d$. We claim that $\gcd(p, r^d) = 1$: indeed, if any prime number $w$ divided both $p$ and $r^d$, then by Euclid's Lemma (Chapter 8) applied inductively to the $d$-fold product $r^d$, $w$ would divide $r$, contradicting $\gcd(p, r) = 1$. Since $p \mid a_0 r^d$ and $\gcd(p, r^d) = 1$, Euclid's Lemma implies $p \mid a_0$.

Similarly, isolate the leading-coefficient term:

$$
a_d p^d = -r\left(a_{d-1} p^{d-1} + a_{d-2} p^{d-2} r + \dots + a_1 p r^{d-2} + a_0 r^{d-1}\right).
$$

Thus $r \mid a_d p^d$. By the same prime-divisor argument, $\gcd(r, p) = 1$ implies $\gcd(r, p^d) = 1$, and Euclid's Lemma yields $r \mid a_d$. $\blacksquare$

As an immediate consequence, rational $k$-th roots of positive integers exist *only* in the trivial case where the integer is already a perfect $k$-th power!

> [!theorem] Corollary 9.3.3: Rational $k$-th Roots of Positive Integers
> Let $n \in \mathbb{N}^+$ and $k \in \mathbb{N}$ with $k \ge 2$. There exists $q \in \mathbb{Q}$ such that $q^k = n$ if and only if there exists $m \in \mathbb{N}^+$ such that $m^k = n$.

**Proof:**
If $m \in \mathbb{N}^+$ satisfies $m^k = n$, then $q := m \in \mathbb{Z} \hookrightarrow \mathbb{Q}$ immediately satisfies $q^k = n$.

Conversely, suppose $q = \frac{p}{r} \in \mathbb{Q}$ in canonical lowest terms ($r \in \mathbb{Z}^+$, $\gcd(p, r) = 1$) satisfies $q^k = n$. Then $q$ is a rational root of the polynomial $f(x) = x^k - n$, which has integer coefficients with leading coefficient $a_k = 1 \neq 0$ and constant term $a_0 = -n \neq 0$. By Theorem 9.3.2, $r \mid 1$. Since $r \in \mathbb{Z}^+$, this forces $r = 1$, so $q = p \in \mathbb{Z}$ and $p^k = n$. Setting $m := |p| \in \mathbb{N}^+$ (note $p \neq 0$ since $n \ge 1$) and using Proposition 9.2.5(3), we obtain $m^k = |p|^k = |p^k| = |n| = n$. $\blacksquare$

Let us put the Rational Root Theorem to work on a famous cubic polynomial.

> [!example] Example: Proving $x^3 - 3x + 1 = 0$ Has No Rational Roots
> Prove that the polynomial $f(x) = x^3 - 3x + 1$ has no roots in $\mathbb{Q}$.

**Solution:**
Here $f(x) = a_3 x^3 + a_2 x^2 + a_1 x + a_0$ has integer coefficients $a_3 = 1$, $a_2 = 0$, $a_1 = -3$, and $a_0 = 1$, with both $a_3 \neq 0$ and $a_0 \neq 0$. Suppose $q = \frac{p}{r} \in \mathbb{Q}$ (in canonical lowest terms, $r \in \mathbb{Z}^+$) satisfies $f(q) = 0$. By Theorem 9.3.2, we must have

$$
p \mid 1 \qquad \text{and} \qquad r \mid 1.
$$

Since $r > 0$, this forces $r = 1$ and $p \in \{-1, 1\}$, leaving only two candidate rational roots: $q = 1$ and $q = -1$. Evaluating $f$ at both candidates gives

$$
f(1) = 1^3 - 3(1) + 1 = -1 \neq 0, \qquad f(-1) = (-1)^3 - 3(-1) + 1 = 3 \neq 0.
$$

Neither candidate is a root, so $f(x) = x^3 - 3x + 1$ has no rational roots! (As a geometric aside—which belongs to field theory rather than our proof—this exact cubic arises from the triple-angle identity for $\cos(20^\circ)$, and its lack of rational roots lies at the heart of the classical proof that a $60^\circ$ angle cannot be trisected with straightedge and compass.) $\blacksquare$

## Order Incompleteness: Failure of the Least Upper Bound Property

One might at first dismiss the absence of a rational solution to $x^2 = 2$ as a purely *algebraic* inconvenience—much like the absence of a solution to $x^2 = -1$ in $\mathbb{R}$. Why is the missing square root of $2$ in $\mathbb{Q}$ so much more catastrophic for analysis and geometry?

Because we can *trap* the missing number from both sides using the order on $\mathbb{Q}$! Consider the set of all positive rationals whose squares are less than $2$:

$$
S := \{q \in \mathbb{Q} \mid q > 0 \text{ and } q^2 < 2\}.
$$

Clearly $S$ is nonempty ($1 \in S$) and bounded above ($2$ exceeds every element of $S$). If the rational line had no "gaps," there would be a sharp boundary point sitting cleanly at the top edge of $S$—a *least upper bound*. Let us formalize this order-theoretic concept first.

> [!abstract] Definition: Upper Bounds and Least Upper Bound (Supremum)
> Let $(F, <)$ be a linearly ordered set (in particular, an ordered field), and let $S \subseteq F$ be a subset.
> 1. An element $u \in F$ is an **upper bound** of $S$ if $x \le u$ for all $x \in S$. If $S$ has at least one upper bound in $F$, we say $S$ is **bounded above** in $F$.
> 2. An element $s \in F$ is a **least upper bound** (or **supremum**) of $S$ in $F$, denoted $s = \sup S$, if:
>    - $s$ is an upper bound of $S$ ($x \le s$ for all $x \in S$), and
>    - for every upper bound $u \in F$ of $S$, we have $s \le u$.
>
> (Note that by antisymmetry of $\le$, if a supremum of $S$ exists in $F$, it is unique. Lower bounds, **bounded below**, and **greatest lower bound / infimum** $\inf S$ are defined symmetrically by reversing all inequalities.)

We now prove—completely rigorously and without presupposing $\mathbb{R}$—that $\mathbb{Q}$ fails the Least Upper Bound Property. The proof exhibits a single, astonishingly clean rational transformation $q \mapsto \frac{2q + 2}{q + 2}$ that nudges *any* positive rational $q$ strictly closer to the missing boundary without ever crossing it!

> [!theorem] Theorem 9.3.4: Failure of the Least Upper Bound Property in $\mathbb{Q}$
> Let
> $$
> S := \{q \in \mathbb{Q} \mid q > 0 \text{ and } q^2 < 2\}.
> $$
> Then $S$ is nonempty and bounded above in $\mathbb{Q}$, yet $S$ has **no** least upper bound in $\mathbb{Q}$.

**Proof:**
First, $S$ is nonempty because $1 \in \mathbb{Q}$ satisfies $1 > 0$ and $1^2 = 1 < 2$, so $1 \in S$. Second, $S$ is bounded above by $2 \in \mathbb{Q}$: indeed, if some $x \in S$ satisfied $x > 2$, then Proposition 9.2.4(5) would give $x^2 > 2^2 = 4 > 2$, contradicting $x \in S$; hence $x \le 2$ for every $x \in S$.

To show that $S$ has no supremum in $\mathbb{Q}$, we prove two stronger facts simultaneously: (i) $S$ has no greatest element, and (ii) the set of upper bounds of $S$ in $\mathbb{Q}$ has no least element. For any positive rational number $q \in \mathbb{Q}^+$, consider the rational number

$$
r := \frac{2q + 2}{q + 2} = q + \frac{2 - q^2}{q + 2}.
$$

Since $q > 0$, we have $q + 2 > 0$ and $2q + 2 > 0$, so $r \in \mathbb{Q}^+$ is well-defined and strictly positive. Computing $r - q$ and $r^2 - 2$ directly in $\mathbb{Q}$ yields two key algebraic identities:

$$
r - q = \frac{2 - q^2}{q + 2},
$$

and

$$
\begin{aligned}
r^2 - 2 &= \left(\frac{2q + 2}{q + 2}\right)^2 - 2 = \frac{(4q^2 + 8q + 4) - 2(q^2 + 4q + 4)}{(q + 2)^2} \\
        &= \frac{2q^2 - 4}{(q + 2)^2} = \frac{2(q^2 - 2)}{(q + 2)^2}.
\end{aligned}
$$

Notice that $(q + 2)^2 > 0$, so $r^2 - 2$ always has the **exact same sign** as $q^2 - 2$, whereas $r - q$ has the **opposite sign**! Now let $q \in \mathbb{Q}$ be *any* upper bound of $S$.

- Because $1 \in S$ and $q$ is an upper bound of $S$, we must have $q \ge 1 > 0$.
- By Theorem 9.3.1, we cannot have $q^2 = 2$.
- Could we have $q^2 < 2$? If $q^2 < 2$, then $2 - q^2 > 0$ and $q^2 - 2 < 0$. Our two identities then give
  $$
  r - q = \frac{2 - q^2}{q + 2} > 0 \quad \text{and} \quad r^2 - 2 = \frac{2(q^2 - 2)}{(q + 2)^2} < 0.
  $$
  Thus $r > q > 0$ and $r^2 < 2$, which means $r \in S$ with $r > q$! (In particular, $S$ has no greatest element, and $q$ cannot be an upper bound of $S$.)
- By trichotomy, we are forced to have $q^2 > 2$. Then $2 - q^2 < 0$ and $q^2 - 2 > 0$, so our exact same two identities yield
  $$
  r - q = \frac{2 - q^2}{q + 2} < 0 \quad \text{and} \quad r^2 - 2 = \frac{2(q^2 - 2)}{(q + 2)^2} > 0.
  $$
  Hence $0 < r < q$ and $r^2 > 2$. Is $r$ still an upper bound of $S$? Yes: for every $x \in S$, we have $x > 0$, $r > 0$, and $x^2 < 2 < r^2$, which by Proposition 9.2.4(5) implies $x < r$.

We have proved that for *every* upper bound $q \in \mathbb{Q}$ of $S$, there exists a strictly smaller upper bound $r \in \mathbb{Q}$ of $S$. Therefore, $S$ cannot possess a least upper bound in $\mathbb{Q}$. $\blacksquare$

What a revelation! Every rational number lies either strictly in the lower class $A := \{q \in \mathbb{Q} \mid q \le 0 \text{ or } q^2 < 2\}$ (which has no greatest element) or strictly in the upper class $B := \{q \in \mathbb{Q} \mid q > 0 \text{ and } q^2 > 2\}$ (which has no least element). Despite $\mathbb{Q}$ being dense everywhere, a razor-thin chasm separates $A$ from $B$—an **order hole** with no rational number standing inside it.

> [!figure] Figure Placeholder: Figure 9.4 - Order Incompleteness of $\mathbb{Q}$: Rational Hops Around the $x^2 = 2$ Gap
> *Animation applying the sign-preserving rational map $r(q) = \frac{2q + 2}{q + 2}$ to hop inward from both $S = \{q > 0 : q^2 < 2\}$ and $B = \{q > 0 : q^2 > 2\}$, zooming into $[1.39, 1.44]$ to show the empty gap where no rational supremum exists.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch09 - The Rational Numbers/fig_9_4_order_incompleteness/fig_9_4_order_incompleteness.webm`

## Sequences, Cauchy Sequences, and Metric Incompleteness

There is a second, equally fundamental way to detect the holes in $\mathbb{Q}$: by watching sequences of rational approximations try—and fail—to land on a limit. Let us define sequences, convergence, and the Cauchy criterion strictly inside $\mathbb{Q}$, using only the rational absolute value $|\cdot|$ and rational tolerances $\varepsilon \in \mathbb{Q}^+$.

> [!abstract] Definition: Sequences, Convergence, and Cauchy Sequences in $\mathbb{Q}$
> 1. A **sequence in $\mathbb{Q}$** is a function $a: \mathbb{N} \to \mathbb{Q}$, denoted $(a_n)_{n=0}^{\infty}$ or simply $(a_n)$ (where $a_n := a(n)$).
> 2. A sequence $(a_n)$ in $\mathbb{Q}$ is **bounded** if there exists $M \in \mathbb{Q}^+$ such that $|a_n| \le M$ for all $n \in \mathbb{N}$.
> 3. A sequence $(a_n)$ in $\mathbb{Q}$ **converges** to a limit $L \in \mathbb{Q}$ (written $\lim_{n \to \infty} a_n = L$ or $a_n \to L$) if
>    $$
>    \forall \varepsilon \in \mathbb{Q}^+, \; \exists N \in \mathbb{N}, \; \forall n \in \mathbb{N}, \; \bigl(n \ge N \implies |a_n - L| < \varepsilon\bigr).
>    $$
>    If no such $L \in \mathbb{Q}$ exists, we say $(a_n)$ **diverges** in $\mathbb{Q}$.
> 4. A sequence $(a_n)$ in $\mathbb{Q}$ is a **Cauchy sequence** if its terms eventually become arbitrarily close to *one another*:
>    $$
>    \forall \varepsilon \in \mathbb{Q}^+, \; \exists N \in \mathbb{N}, \; \forall m, n \in \mathbb{N}, \; \bigl(m, n \ge N \implies |a_m - a_n| < \varepsilon\bigr).
>    $$

Why is the Cauchy condition so illuminating? Notice that defining *convergence* requires knowing the target limit $L$ in advance, whereas defining a *Cauchy sequence* is completely intrinsic—it talks only about distances $|a_m - a_n|$ between terms of the sequence itself! Every convergent sequence must clearly clump together like this, and every Cauchy sequence must remain bounded. Let us verify these foundational properties (along with the algebraic and order limit laws we need immediately below) purely inside $\mathbb{Q}$.

> [!theorem] Proposition 9.3.5: Basic Properties of Convergent and Cauchy Sequences in $\mathbb{Q}$
> Let $(a_n)$ and $(b_n)$ be sequences in $\mathbb{Q}$.
> 1. *(Uniqueness of Limits)* If $a_n \to L$ and $a_n \to L'$ in $\mathbb{Q}$, then $L = L'$.
> 2. *(Convergent $\implies$ Cauchy)* If $(a_n)$ converges to some $L \in \mathbb{Q}$, then $(a_n)$ is a Cauchy sequence in $\mathbb{Q}$.
> 3. *(Cauchy $\implies$ Bounded)* Every Cauchy sequence in $\mathbb{Q}$ (and in particular every convergent sequence in $\mathbb{Q}$) is bounded.
> 4. *(Sum and Product Limit Laws)* If $a_n \to L$ and $b_n \to M$ in $\mathbb{Q}$, then $a_n + b_n \to L + M$ and $a_n b_n \to LM$. In particular, if $a_n \to L$, then $a_n^2 \to L^2$.
> 5. *(Order Preservation of Limits)* If $a_n \to L$ in $\mathbb{Q}$ and there exist $c \in \mathbb{Q}$ and $N_0 \in \mathbb{N}$ such that $a_n \ge c$ for all $n \ge N_0$, then $L \ge c$. Symmetrically, if $a_n \le c$ for all $n \ge N_0$, then $L \le c$.

**Proof:**
1. Suppose $a_n \to L$ and $a_n \to L'$, and assume for contradiction that $L \neq L'$. Set $\varepsilon := \frac{|L - L'|}{2} \in \mathbb{Q}^+$. Choose $N_1, N_2 \in \mathbb{N}$ such that $|a_n - L| < \varepsilon$ for all $n \ge N_1$ and $|a_n - L'| < \varepsilon$ for all $n \ge N_2$. Setting $N := \max(N_1, N_2)$, the Triangle Inequality (Proposition 9.2.5(4)) yields
   $$
   |L - L'| \le |L - a_N| + |a_N - L'| < \varepsilon + \varepsilon = |L - L'|,
   $$
   contradicting irreflexivity of $<$. Thus $L = L'$.

2. Suppose $a_n \to L$ in $\mathbb{Q}$, and let $\varepsilon \in \mathbb{Q}^+$. Since $\frac{\varepsilon}{2} \in \mathbb{Q}^+$, there exists $N \in \mathbb{N}$ such that $|a_n - L| < \frac{\varepsilon}{2}$ for all $n \ge N$. Then for all $m, n \ge N$, the Triangle Inequality gives
   $$
   |a_m - a_n| \le |a_m - L| + |L - a_n| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon,
   $$
   showing that $(a_n)$ is Cauchy.

3. Suppose $(a_n)$ is Cauchy in $\mathbb{Q}$. Applying the Cauchy condition with $\varepsilon = 1 \in \mathbb{Q}^+$ produces $N \in \mathbb{N}$ such that $|a_n - a_N| < 1$ for all $n \ge N$. By the Triangle Inequality, $|a_n| \le |a_n - a_N| + |a_N| < |a_N| + 1$ for every $n \ge N$. Defining $M \in \mathbb{Q}^+$ by
   $$
   M := \max\bigl\{|a_0|, |a_1|, \dots, |a_{N-1}|, \, |a_N| + 1\bigr\}
   $$
   (with $M := |a_0| + 1$ if $N = 0$), we obtain $|a_n| \le M$ for all $n \in \mathbb{N}$.

4. Let $\varepsilon \in \mathbb{Q}^+$. For the sum, choose $N_1, N_2 \in \mathbb{N}$ such that $|a_n - L| < \frac{\varepsilon}{2}$ for $n \ge N_1$ and $|b_n - M| < \frac{\varepsilon}{2}$ for $n \ge N_2$. Then for all $n \ge \max(N_1, N_2)$,
   $$
   |(a_n + b_n) - (L + M)| \le |a_n - L| + |b_n - M| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon.
   $$
   For the product, by parts (2) and (3) the convergent sequence $(a_n)$ is bounded, so there exists $B \in \mathbb{Q}^+$ with $|a_n| \le B$ for all $n \in \mathbb{N}$. Set $C := \max(B, |M| + 1) \in \mathbb{Q}^+$, so that $B \le C$ and $|M| < C$. Choose $N_1, N_2 \in \mathbb{N}$ such that $|a_n - L| < \frac{\varepsilon}{2C}$ for $n \ge N_1$ and $|b_n - M| < \frac{\varepsilon}{2C}$ for $n \ge N_2$. Then for all $n \ge \max(N_1, N_2)$,
   $$
   \begin{aligned}
   |a_n b_n - LM| &= \bigl|a_n(b_n - M) + (a_n - L)M\bigr| \\
                  &\le |a_n| \cdot |b_n - M| + |M| \cdot |a_n - L| \\
                  &< B \cdot \frac{\varepsilon}{2C} + |M| \cdot \frac{\varepsilon}{2C} \le \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon.
   \end{aligned}
   $$
   Taking $(b_n) = (a_n)$ yields $a_n^2 \to L^2$.

5. Suppose $a_n \to L$ and $a_n \ge c$ for all $n \ge N_0$. Assume for contradiction that $L < c$, and set $\varepsilon := c - L \in \mathbb{Q}^+$. Since $a_n \to L$, there exists $N_1 \in \mathbb{N}$ such that $|a_n - L| < \varepsilon$ for all $n \ge N_1$. Setting $N := \max(N_0, N_1)$, we obtain $a_N - L < c - L$, hence $a_N < c$, contradicting $a_N \ge c$. Thus $L \ge c$. Applying this result to $(-a_n)$ converging to $-L$ gives the symmetric statement for $a_n \le c$. $\blacksquare$

Now ask the converse of Proposition 9.3.5(2): if a sequence of rational numbers clumps together arbitrarily tightly (i.e., is Cauchy), must it converge to some rational number? Using the ancient Babylonian (Heron / Newton) iteration for approximating a square root of $2$, we prove that the answer is a dramatic **no**!

> [!theorem] Theorem 9.3.6: Failure of Cauchy Completeness in $\mathbb{Q}$
> Define a sequence $(a_n)_{n=0}^{\infty}$ in $\mathbb{Q}$ recursively by
> $$
> a_0 := 2, \qquad a_{n+1} := \frac{1}{2}\left(a_n + \frac{2}{a_n}\right) \qquad (n \in \mathbb{N}).
> $$
> Then:
> 1. $(a_n)$ is well-defined in $\mathbb{Q}$ with $a_n \ge 1$ and $a_n^2 > 2$ for every $n \in \mathbb{N}$.
> 2. $(a_n)$ is strictly decreasing: $a_{n+1} < a_n$ for every $n \in \mathbb{N}$.
> 3. For every $n \in \mathbb{N}$, $0 < a_n^2 - 2 \le \frac{2}{4^n}$.
> 4. $(a_n)$ is a Cauchy sequence in $\mathbb{Q}$ satisfying $\lim_{n \to \infty} a_n^2 = 2$.
> 5. $(a_n)$ does **not** converge to any limit in $\mathbb{Q}$.

**Proof:**
Observe first that for any nonzero $x \in \mathbb{Q}$, setting $y := \frac{1}{2}\left(x + \frac{2}{x}\right)$ gives the exact algebraic identity

$$
\begin{aligned}
y^2 - 2 &= \frac{1}{4}\left(x^2 + 4 + \frac{4}{x^2}\right) - 2 \\
        &= \frac{1}{4}\left(x^2 - 4 + \frac{4}{x^2}\right) = \frac{(x^2 - 2)^2}{4x^2}.
\end{aligned}
$$

1. We prove by induction on $n \in \mathbb{N}$ that $a_n$ is well-defined in $\mathbb{Q}$ with $a_n \ge 1$ and $a_n^2 > 2$. For $n = 0$, $a_0 = 2 \in \mathbb{Q}$ satisfies $a_0 \ge 1$ and $a_0^2 = 4 > 2$. Assume the claim holds for $n$. Because $a_n \ge 1 > 0$, the denominator $a_n$ is nonzero, so $a_{n+1} = \frac{1}{2}\left(a_n + \frac{2}{a_n}\right)$ is well-defined and strictly positive in $\mathbb{Q}$. Moreover, $a_n^2 - 2 > 0$, so the algebraic identity above yields
   $$
   a_{n+1}^2 - 2 = \frac{(a_n^2 - 2)^2}{4a_n^2} > 0,
   $$
   showing $a_{n+1}^2 > 2 > 1 = 1^2$. Since $a_{n+1} > 0$, Proposition 9.2.4(5) gives $a_{n+1} > 1$, completing the induction.

2. For every $n \in \mathbb{N}$, since $a_n > 0$ and $a_n^2 > 2$, we compute
   $$
   a_n - a_{n+1} = a_n - \frac{1}{2}\left(a_n + \frac{2}{a_n}\right) = \frac{a_n^2 - 2}{2a_n} > 0,
   $$
   so $a_{n+1} < a_n$.

3. Because $(a_n)$ is decreasing by part (2), we have $a_n \le a_0 = 2$ for every $n \in \mathbb{N}$, and therefore $0 < a_n^2 - 2 \le 4 - 2 = 2$. At the same time, $a_n^2 > 2$ implies $4a_n^2 > 8$. Combining these two bounds with our exact identity yields, for every $n \in \mathbb{N}$,
   $$
   0 < a_{n+1}^2 - 2 = \frac{(a_n^2 - 2)^2}{4a_n^2} < \frac{2(a_n^2 - 2)}{8} = \frac{1}{4}(a_n^2 - 2).
   $$
   An immediate induction on $n \in \mathbb{N}$ now gives $0 < a_n^2 - 2 \le \frac{2}{4^n}$: the base case $n = 0$ reads $a_0^2 - 2 = 2 \le \frac{2}{4^0}$, and if $a_n^2 - 2 \le \frac{2}{4^n}$, then $a_{n+1}^2 - 2 < \frac{1}{4} \cdot \frac{2}{4^n} = \frac{2}{4^{n+1}}$.

4. To prove $\lim_{n \to \infty} a_n^2 = 2$, let $\varepsilon \in \mathbb{Q}^+$. By the Archimedean Property (Theorem 9.2.6), choose $N \in \mathbb{N}^+$ such that $\frac{1}{N} < \frac{\varepsilon}{2}$ (so $\frac{2}{N} < \varepsilon$). Notice that by Bernoulli's Inequality (Proposition 9.2.4(6)), $4^n = (1 + 3)^n \ge 1 + 3n > n$ for every $n \in \mathbb{N}$. Hence for every $n \ge N$, part (3) gives
   $$
   |a_n^2 - 2| = a_n^2 - 2 \le \frac{2}{4^n} < \frac{2}{n} \le \frac{2}{N} < \varepsilon.
   $$
   Thus $\lim_{n \to \infty} a_n^2 = 2$.

   To prove $(a_n)$ is Cauchy, note that for all $m, n \in \mathbb{N}$, we have $a_m, a_n \ge 1$ by part (1), so $a_m + a_n \ge 2$. Factoring the difference of squares $|a_m^2 - a_n^2| = |a_m - a_n|(a_m + a_n)$ yields
   $$
   |a_m - a_n| = \frac{|a_m^2 - a_n^2|}{a_m + a_n} \le \frac{1}{2}|a_m^2 - a_n^2| \le \frac{1}{2}\bigl(|a_m^2 - 2| + |a_n^2 - 2|\bigr).
   $$
   Given any $\varepsilon \in \mathbb{Q}^+$, since $a_n^2 \to 2$, there exists $N \in \mathbb{N}$ such that $|a_n^2 - 2| < \varepsilon$ for all $n \ge N$. For all $m, n \ge N$, we conclude
   $$
   |a_m - a_n| \le \frac{1}{2}\bigl(|a_m^2 - 2| + |a_n^2 - 2|\bigr) < \frac{1}{2}(\varepsilon + \varepsilon) = \varepsilon.
   $$
   Hence $(a_n)$ is a Cauchy sequence in $\mathbb{Q}$.

5. Suppose for contradiction that $(a_n)$ converges to some rational limit $L \in \mathbb{Q}$. By Proposition 9.3.5(4), we must have $\lim_{n \to \infty} a_n^2 = L^2$. On the other hand, part (4) proved $\lim_{n \to \infty} a_n^2 = 2$. By uniqueness of limits in $\mathbb{Q}$ (Proposition 9.3.5(1)), it follows that $L^2 = 2$, contradicting Theorem 9.3.1. Therefore $(a_n)$ has no limit in $\mathbb{Q}$. $\blacksquare$

Watch how fast Heron's rational sequence homes in on the missing hole: $a_0 = 2$, $a_1 = \frac{3}{2} = 1.5$, $a_2 = \frac{17}{12} \approx 1.4167$, $a_3 = \frac{577}{408} \approx 1.414216$—its terms collapse together exponentially fast, yet the exact point they converge toward simply does not exist in $\mathbb{Q}$!

> [!figure] Figure Placeholder: Figure 9.5 - Heron's Rational Sequence and Exponential Error Decay in $\mathbb{Q}$
> *Dual plot tracking the first four rational iterates $a_0, \dots, a_3$ approaching the missing $x^2 = 2$ limit (no $L \in \mathbb{Q}$) alongside a log-scale comparison of the exact squared error $a_n^2 - 2$ against the exponential bound $\frac{2}{4^n}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch09 - The Rational Numbers/fig_9_5_heron_metric_gap/fig_9_5_heron_metric_gap.webp`

And the holes in $\mathbb{Q}$ are not confined to algebraic roots of polynomials like $x^2 = 2$. Even the most famous analytic series in mathematics—the factorial series defining Euler's number $e$—produces a rational Cauchy sequence whose missing limit cannot be rational, and we can prove this classical theorem of Fourier *entirely inside $\mathbb{Q}$*!

> [!example] Example: Irrationality of the Exponential Series Purely Inside $\mathbb{Q}$
> Define the sequence of rational partial sums $(s_n)_{n=0}^{\infty}$ in $\mathbb{Q}$ by
> $$
> s_n := \sum_{k=0}^{n} \frac{1}{k!} = 1 + \frac{1}{1!} + \frac{1}{2!} + \dots + \frac{1}{n!} \qquad (n \in \mathbb{N}),
> $$
> where $0! := 1$ and $(k + 1)! := (k + 1) \cdot k!$. Without presupposing the existence of the real number $e$, prove strictly inside $\mathbb{Q}$ that:
> 1. $(s_n)$ is a Cauchy sequence in $\mathbb{Q}$;
> 2. $(s_n)$ does **not** converge to any limit $L \in \mathbb{Q}$.

**Solution:**
First, we establish a sharp upper bound on the tail differences $s_m - s_n$ for all integers $m > n \ge 1$. Write

$$
s_m - s_n = \sum_{k=n+1}^{m} \frac{1}{k!} = \frac{1}{n!} \sum_{j=1}^{m-n} \frac{n!}{(n + j)!}.
$$

For each $j \ge 1$, the denominator $(n + j)!/n! = (n + 1)(n + 2)\cdots(n + j)$ is a product of $j$ factors, each at least $n + 1$, so

$$
\frac{n!}{(n + j)!} = \frac{1}{(n + 1)(n + 2)\cdots(n + j)} \le \frac{1}{(n + 1)^j}.
$$

Set $r := \frac{1}{n + 1} \in \mathbb{Q}^+$ and $M := m - n \ge 1$. Using the finite geometric sum identity $(1 - r)\sum_{j=1}^{M} r^j = r - r^{M+1} = r(1 - r^M)$ (verified by telescoping), together with $\frac{r}{1 - r} = \frac{1/(n+1)}{n/(n+1)} = \frac{1}{n}$, we obtain

$$
\sum_{j=1}^{m-n} \frac{1}{(n + 1)^j} = \frac{r(1 - r^{m-n})}{1 - r} = \frac{1 - (n + 1)^{-(m - n)}}{n} < \frac{1}{n}.
$$

Therefore, for every pair of integers $m > n \ge 1$, we have the two-sided bound

$$
\frac{1}{(n + 1)!} \le s_m - s_n < \frac{1}{n! \cdot n},
$$

where the lower bound holds simply because $s_m - s_n$ is a sum of positive terms starting with $\frac{1}{(n + 1)!}$.

1. **Proof that $(s_n)$ is Cauchy in $\mathbb{Q}$:** Let $\varepsilon \in \mathbb{Q}^+$. By the Archimedean Property (Theorem 9.2.6), choose $N \in \mathbb{N}^+$ such that $\frac{1}{N} < \varepsilon$. Let $m, n \ge N$. If $m = n$, then $|s_m - s_n| = 0 < \varepsilon$. Otherwise, assuming without loss of generality that $m > n \ge N \ge 1$, our upper bound and $n! \ge 1$ yield
   $$
   |s_m - s_n| = s_m - s_n < \frac{1}{n! \cdot n} \le \frac{1}{n} \le \frac{1}{N} < \varepsilon.
   $$
   Thus $(s_n)$ is a Cauchy sequence in $\mathbb{Q}$.

2. **Proof that $(s_n)$ has no limit in $\mathbb{Q}$:** Suppose for contradiction that $\lim_{n \to \infty} s_n = L$ for some $L \in \mathbb{Q}$. Since $s_n \ge s_0 = 1$ for all $n \in \mathbb{N}$, Proposition 9.3.5(5) implies $L \ge 1 > 0$. By Theorem 9.1.8, write $L = \frac{p}{q}$ with $p, q \in \mathbb{Z}^+$.

   Fix the positive integer $n := \max(q, 2)$, so that $n \ge q$ and $n \ge 2$. Treating $n$ as fixed and letting $m$ vary over all integers $m > n$, our two-sided bound gives

   $$
   \frac{1}{(n + 1)!} \le s_m - s_n \le \frac{1}{n! \cdot n} \qquad (\forall m > n).
   $$

   As $m \to \infty$ (with $n$ fixed), we have $s_m - s_n \to L - s_n$ by Proposition 9.3.5(4). Applying Order Preservation of Limits (Proposition 9.3.5(5)) to both inequalities yields

   $$
   \frac{1}{(n + 1)!} \le L - s_n \le \frac{1}{n! \cdot n}.
   $$

   Multiplying all three sides by the positive integer $n!$ gives

   $$
   \frac{1}{n + 1} \le n!(L - s_n) \le \frac{1}{n}.
   $$

   Because $n \ge 2$, we have $0 < \frac{1}{n + 1}$ and $\frac{1}{n} \le \frac{1}{2} < 1$, which traps $n!(L - s_n)$ strictly between $0$ and $1$:

   $$
   0 < n!(L - s_n) < 1.
   $$

   On the other hand, $n!(L - s_n)$ must be an **integer**! Indeed:
   - Because $1 \le q \le n$, $q$ is one of the factors in $n! = 1 \cdot 2 \cdots q \cdots n$, so $q \mid n!$ and hence $n! L = \frac{n!}{q} \cdot p \in \mathbb{Z}$.
   - For every $0 \le k \le n$, we have $k! \mid n!$, so $n! s_n = \sum_{k=0}^{n} \frac{n!}{k!} \in \mathbb{Z}$.

   Hence $n!(L - s_n) = n! L - n! s_n$ is an integer lying strictly between $0$ and $1$—impossible in $\mathbb{Z}$! This contradiction proves that $(s_n)$ cannot converge to any rational number. $\blacksquare$

## Two Faces of Incompleteness: Looking Ahead to $\mathbb{R}$

Take a step back and look at what Section 9.3 has uncovered. Even though $\mathbb{Q}$ is an Archimedean ordered field that is order-dense everywhere, it suffers from two deeply linked forms of **incompleteness**:

> [!summary] Diagnosing the Holes in $\mathbb{Q}$
> 1. **Order Incompleteness (Missing Suprema):** Nonempty subsets of $\mathbb{Q}$ that are bounded above—such as $S = \{q \in \mathbb{Q} \mid q > 0, \, q^2 < 2\}$—can fail to possess a least upper bound in $\mathbb{Q}$ (Theorem 9.3.4). They partition $\mathbb{Q}$ cleanly into a lower half with no maximum and an upper half with no minimum.
> 2. **Metric Incompleteness (Non-Convergent Cauchy Sequences):** Rational sequences whose terms cluster arbitrarily close together—such as Heron's sequence $(a_n)$ (Theorem 9.3.6) or the exponential partial sums $(s_n)$ in the worked example above—can fail to converge to any point in $\mathbb{Q}$.

These two diagnoses are not dead ends; they are *blueprints*! In Chapter 10, each diagnosis will directly generate a rigorous construction of the **real numbers** $\mathbb{R}$ out of $\mathbb{Q}$:

- **Richard Dedekind's approach (Dedekind Cuts):** Turn every order hole into an actual mathematical object by defining a real number to be a downward-closed subset ("cut") of $\mathbb{Q}$ with no greatest element, thereby building the Least Upper Bound Property directly into the fabric of $\mathbb{R}$.
- **Georg Cantor's approach (Cauchy Completion):** Turn every metric hole into an actual mathematical object by defining $\mathbb{R}$ as a quotient of the ring of rational Cauchy sequences modulo the null sequences (previewed in Problem 9.3.6 below), thereby forcing every Cauchy sequence to converge.

Miraculously, we will prove in Chapter 10 that both constructions yield **the exact same** mathematical structure up to a unique ordered field isomorphism—the uncountable, complete ordered field $\mathbb{R}$!

## 9.3 Exercises

### Problem 9.3.1: Missing Supremum for the Cube Root of $2$

> [!abstract] Problem Statement
> Define the subset
> $$
> T := \{q \in \mathbb{Q} \mid q^3 < 2\}.
> $$
> 1. Prove that $T$ is nonempty and bounded above in $\mathbb{Q}$.
> 2. Without presupposing $\mathbb{R}$, prove rigorously by exhibiting explicit rational perturbations (both for $q \in T$ with $q \ge 1$ and for any upper bound $q$ of $T$) that $T$ has **no** least upper bound in $\mathbb{Q}$.

### Problem 9.3.2: Liouville's Binary Series Inside $\mathbb{Q}$

> [!abstract] Problem Statement
> Define the sequence $(b_n)_{n=1}^{\infty}$ in $\mathbb{Q}$ by
> $$
> b_n := \sum_{k=1}^{n} \frac{1}{2^{k!}} = \frac{1}{2^1} + \frac{1}{2^2} + \frac{1}{2^6} + \dots + \frac{1}{2^{n!}}.
> $$
> Without presupposing $\mathbb{R}$, prove strictly inside $\mathbb{Q}$ that:
> 1. $(b_n)$ is a Cauchy sequence in $\mathbb{Q}$;
> 2. $(b_n)$ does not converge to any limit $L \in \mathbb{Q}$.

### Problem 9.3.3: Monotone Bounded Rational Sequences Are Always Cauchy

> [!abstract] Problem Statement
> A sequence $(a_n)$ in $\mathbb{Q}$ is **monotone non-decreasing** if $a_n \le a_{n+1}$ for all $n \in \mathbb{N}$ (and **monotone non-increasing** if $a_n \ge a_{n+1}$ for all $n \in \mathbb{N}$).
> 1. Prove strictly inside $\mathbb{Q}$ (using the Archimedean Property) that every monotone bounded sequence $(a_n)$ in $\mathbb{Q}$ is a Cauchy sequence in $\mathbb{Q}$.
> 2. Explain briefly why Theorem 9.3.6 shows that the Monotone Convergence Theorem fails in $\mathbb{Q}$ even though every monotone bounded sequence in $\mathbb{Q}$ is Cauchy.

### Problem 9.3.4: Quadratic Ordered Field Extensions $\mathbb{Q}(\sqrt{p})$ Are Still Incomplete

> [!abstract] Problem Statement
> Fix a prime number $p \in \mathbb{Z}^+$. On the set $K := \mathbb{Q} \times \mathbb{Q}$, define addition componentwise and multiplication by
> $$
> (a, b) + (c, d) := (a + c, b + d), \qquad (a, b) \cdot (c, d) := (ac + pbd, \, ad + bc).
> $$
> Write $a + b\alpha$ for $(a, b)$, where $\alpha := (0, 1)$ satisfies $\alpha^2 = (p, 0)$.
> 1. Using Corollary 9.3.3, prove that $K$ is a field containing an isomorphic copy of $\mathbb{Q}$ via $a \mapsto (a, 0)$.
> 2. Define $P_+ \subseteq K$ to be the set of all $(a, b) \neq (0, 0)$ such that one of the following holds:
>    - $a \ge 0$ and $b \ge 0$;
>    - $a > 0$, $b < 0$, and $a^2 > pb^2$;
>    - $a < 0$, $b > 0$, and $pb^2 > a^2$.
>    Prove that $P_+$ is the positive cone of an Archimedean ordered field structure on $K$ in which $\alpha > 0$. Exhibit a second distinct field ordering on $K$ in which $\alpha < 0$ (contrasting sharply with the uniqueness of the ordering on $\mathbb{Q}$ established in Section 9.2!).
> 3. Prove that $K$ is *still* incomplete: for any prime $r \neq p$, prove there is no $x \in K$ satisfying $x^2 = r$, and deduce that $\{x \in K \mid x > 0 \text{ and } x^2 < r\}$ has no least upper bound in $K$.

### Problem 9.3.5: The $p$-adic Metric on $\mathbb{Q}$

> [!abstract] Problem Statement
> Fix a prime number $p \in \mathbb{Z}^+$. Every nonzero rational number $x \in \mathbb{Q} \setminus \{0\}$ can be written as $x = p^k \frac{a}{b}$, where $k \in \mathbb{Z}$, $a, b \in \mathbb{Z}^*$, and $p \nmid a$, $p \nmid b$. Define the **$p$-adic valuation** $v_p(x) := k$, and define the **$p$-adic absolute value** $|\cdot|_p: \mathbb{Q} \to \mathbb{Q}$ by
> $$
> |x|_p := p^{-v_p(x)} \quad \text{for } x \neq 0, \qquad |0|_p := 0.
> $$
> 1. Prove that $v_p(x)$ is well-defined on $\mathbb{Q} \setminus \{0\}$ and satisfies $v_p(xy) = v_p(x) + v_p(y)$ and $v_p(x + y) \ge \min(v_p(x), v_p(y))$ whenever $x, y, x + y \neq 0$.
> 2. Deduce that for all $x, y \in \mathbb{Q}$, $|x|_p \ge 0$ (with equality iff $x = 0$), $|xy|_p = |x|_p |y|_p$, and $|\cdot|_p$ satisfies the **strong triangle (ultrametric) inequality**:
>    $$
>    |x + y|_p \le \max\bigl(|x|_p, |y|_p\bigr).
>    $$
> 3. Define $c_n := \sum_{k=0}^{n} p^k = 1 + p + p^2 + \dots + p^n$ in $\mathbb{Q}$. Prove that $(c_n)$ is a Cauchy sequence with respect to $|\cdot|_p$ (i.e., $\forall \varepsilon \in \mathbb{Q}^+, \, \exists N \in \mathbb{N}, \, \forall m, n \ge N, \, |c_m - c_n|_p < \varepsilon$), and prove that in the $p$-adic sense $(c_n)$ actually converges to the rational number $\frac{1}{1 - p}$ (meaning $\lim_{n \to \infty} \left|c_n - \frac{1}{1 - p}\right|_p = 0$).

### Problem 9.3.6: The Ring of Rational Cauchy Sequences and Null Sequences

> [!abstract] Problem Statement
> Let $\mathcal{C}$ denote the set of all Cauchy sequences in $\mathbb{Q}$, and let
> $$
> \mathcal{N} := \left\{(a_n) \in \mathcal{C} \;\middle|\; \lim_{n \to \infty} a_n = 0\right\}
> $$
> denote the subset of **null sequences**. Define termwise addition and multiplication on $\mathcal{C}$ by $(a_n) + (b_n) := (a_n + b_n)$ and $(a_n) \cdot (b_n) := (a_n b_n)$.
> 1. Prove that $\mathcal{C}$ is closed under termwise addition and multiplication and forms a commutative ring with additive identity $(0, 0, 0, \dots)$ and multiplicative identity $(1, 1, 1, \dots)$.
> 2. Prove that $\mathcal{N}$ is an ideal of $\mathcal{C}$ (that is, $\mathcal{N}$ is closed under addition and additive inverses, and if $(a_n) \in \mathcal{N}$ and $(b_n) \in \mathcal{C}$, then $(a_n b_n) \in \mathcal{N}$).
> 3. Prove that if $(a_n) \in \mathcal{C} \setminus \mathcal{N}$, then there exist $\delta \in \mathbb{Q}^+$ and $N \in \mathbb{N}$ such that $|a_n| \ge \delta$ for all $n \ge N$, and use this to construct a Cauchy sequence $(b_n) \in \mathcal{C}$ such that $(a_n)(b_n) - (1, 1, 1, \dots) \in \mathcal{N}$.

---

# Skeleton Index

## 9.1 Constructing $\mathbb{Q}$ as the Field of Fractions

### Motivation and the Equivalence Relation of Formal Fractions
- Explain the algebraic motivation for constructing $\mathbb{Q}$ from $\mathbb{Z} \times \mathbb{Z}^*$ and explain why $0$ must be excluded from the second coordinate.
- Define the equivalence relation $\sim$ on $\mathbb{Z} \times \mathbb{Z}^*$.
- State and prove Theorem 9.1.1 (verifying whether $\sim$ is an equivalence relation on $\mathbb{Z} \times \mathbb{Z}^*$), explicitly identifying which algebraic property of $\mathbb{Z}$ is indispensable.

### Arithmetic on $\mathbb{Q}$ and Well-Definedness
- Define the set $\mathbb{Q}$ and the fraction notation $\frac{p}{q}$.
- State and prove Lemma 9.1.2 (scaling and cancellation of common nonzero factors).
- Define addition and multiplication on $\mathbb{Q}$, explain why denominators remain nonzero, and state and prove Theorem 9.1.3 (well-definedness of addition and multiplication via Theorem 3.4.3).
- **Worked Example (Standard Fraction Addition vs. Failure of the Naive Mediant):** Consider two proposed binary operations on formal pairs with positive denominators $\mathbb{Z} \times \mathbb{Z}^+$: (1) standard addition $(p, q) + (r, s) := (ps + qr, qs)$, and (2) naive "mediant" addition $(p, q) \oplus (r, s) := (p + r, q + s)$. Using two different representatives of $\frac{1}{2}$ and $\frac{1}{3}$, illustrate the representative-invariance of standard addition and prove that $\oplus$ fails to define a well-defined operation on $\mathbb{Q}$.

### Field Axioms and Elementary Field Laws
- Define $0_{\mathbb{Q}}$ and $1_{\mathbb{Q}}$, and state and prove Lemma 9.1.4 (characterizing when $\frac{p}{q}$ equals $0_{\mathbb{Q}}$ or $1_{\mathbb{Q}}$, and verifying $0_{\mathbb{Q}} \neq 1_{\mathbb{Q}}$).
- Define additive inverses and multiplicative inverses for nonzero elements of $\mathbb{Q}$ and prove both operations are well-defined.
- Define a **field** by listing all ten field axioms.
- State and prove Theorem 9.1.5 (that $(\mathbb{Q}, +, \cdot, 0_{\mathbb{Q}}, 1_{\mathbb{Q}})$ is a field).
- State and prove Proposition 9.1.6 (elementary laws in any field: uniqueness of identities and inverses, absence of zero divisors and cancellation, inverse identities, unique solvability of linear equations, and division algebra).
- **Worked Example (The Field of Fractions of an Integral Domain and Failure in $\mathbb{Z}/6\mathbb{Z}$):** (1) Explain why the exact construction of $\mathbb{Q}$ from $\mathbb{Z}$ works verbatim for any integral domain $D$ to yield its field of fractions $\mathrm{Frac}(D)$. (2) Demonstrate explicitly two distinct ways in which this construction breaks down when applied to the commutative ring $R = \mathbb{Z}/6\mathbb{Z}$ (with $R^* := R \setminus \{\bar{0}\}$).

### Canonical Embedding of $\mathbb{Z}$ and Lowest-Terms Representation
- Define the canonical map $\iota_{\mathbb{Z}}: \mathbb{Z} \to \mathbb{Q}$ and state and prove Proposition 9.1.7 (that $\iota_{\mathbb{Z}}$ is an injective unity-preserving ring homomorphism compatible with field division).
- State and prove Theorem 9.1.8 (existence and uniqueness of canonical lowest-terms representation for every $x \in \mathbb{Q}$), and explain how $x = 0$ is handled.
- Complete Problems 9.1.1–9.1.6 in Section 9.1 Exercises.

## 9.2 Ordered Field Structure, Density, and Countability

### Positivity and the Order Relation on $\mathbb{Q}$
- Define the positive cone $\mathbb{Q}^+$ and the order relations $<$ and $\le$ on $\mathbb{Q}$.
- State and prove Lemma 9.2.1 (well-definedness of $\mathbb{Q}^+$, $<$, and $\le$).
- State and prove Lemma 9.2.2 (the common-denominator criterion for comparing fractions), and explain the pitfall when denominators have opposite signs.

### Ordered Field Axioms and Algebraic Inequalities
- Define an **ordered field**.
- State and prove Theorem 9.2.3 (that $(\mathbb{Q}, +, \cdot, <)$ is an ordered field and $\iota_{\mathbb{Z}}: \mathbb{Z} \hookrightarrow \mathbb{Q}$ is strictly order-preserving).
- State and prove Proposition 9.2.4 (universal inequalities in any ordered field, including sign reversal, positivity of nonzero squares, reciprocals, squaring inequalities, and Bernoulli's Inequality with its strictness condition).
- Explain why no finite field and no field containing a square root of $-1$ can be made into an ordered field.
- **Worked Example (Uniqueness of the Field Ordering on $\mathbb{Q}$):** Prove that the relation $<$ constructed in Theorem 9.2.3 is the unique relation on $\mathbb{Q}$ making $(\mathbb{Q}, +, \cdot, <)$ into an ordered field.

### Absolute Value and the Archimedean Property
- Define the **absolute value** $|x|$ in an ordered field.
- State and prove Proposition 9.2.5 (basic properties of $|x|$, multiplicativity, the Triangle Inequality, and the Reverse Triangle Inequality).
- State and prove Theorem 9.2.6 (the Archimedean Property of $\mathbb{Q}$, its reciprocal form, and the existence and uniqueness of the floor function $\lfloor x \rfloor$).

### Order Density and Countability of $\mathbb{Q}$
- State and prove Theorem 9.2.7 (order density of $\mathbb{Q}$ and infinitude of every nonempty open rational interval).
- State and prove Theorem 9.2.8 (determining the cardinality of $\mathbb{Q}$ without invoking the Axiom of Choice).
- Compare the order-theoretic structure of $\mathbb{Q}$ with its cardinality relative to $\mathbb{N}$.
- **Worked Example (An Explicit Bijection $\mathbb{Q}^+ \xrightarrow{\sim} \mathbb{N}^+$ via Prime Factorization):** Let $p_1 < p_2 < p_3 < \dots$ be the strictly increasing enumeration of all prime numbers. Use the Fundamental Theorem of Arithmetic to construct an explicit bijection $\Psi: \mathbb{Q}^+ \xrightarrow{\sim} \mathbb{N}^+$, and prove rigorously that $\Psi$ is both injective and surjective.
- Complete Problems 9.2.1–9.2.6 in Section 9.2 Exercises.

## 9.3 The Incompleteness of $\mathbb{Q}$

### The Pythagorean Crisis and the Rational Root Theorem
- State and prove Theorem 9.3.1 (determining whether any rational number satisfies $q^2 = 2$) using two distinct approaches.
- Explain why Theorem 9.3.1 is stated purely inside $\mathbb{Q}$ without presupposing $\sqrt{2}$ or $\mathbb{R}$.
- State and prove Theorem 9.3.2 (the Rational Root Theorem for polynomials in $\mathbb{Z}[x]$).
- State and prove Corollary 9.3.3 (characterizing when a positive integer has a rational $k$-th root for $k \ge 2$).
- **Worked Example (Proving $x^3 - 3x + 1 = 0$ Has No Rational Roots):** Prove that the polynomial $f(x) = x^3 - 3x + 1$ has no roots in $\mathbb{Q}$.

### Order Incompleteness: Failure of the Least Upper Bound Property
- Define upper bound, bounded above, least upper bound (supremum), lower bound, bounded below, and greatest lower bound (infimum) in a linearly ordered set.
- State and prove Theorem 9.3.4 (analyzing upper bounds and the existence of a least upper bound in $\mathbb{Q}$ for the set of positive rationals whose square is less than $2$).

### Sequences, Cauchy Sequences, and Metric Incompleteness
- Define a sequence in $\mathbb{Q}$, boundedness, convergence to a limit in $\mathbb{Q}$, divergence, and a Cauchy sequence in $\mathbb{Q}$.
- State and prove Proposition 9.3.5 (uniqueness of limits, convergence implies Cauchy, Cauchy implies bounded, sum and product limit laws, and order preservation of limits in $\mathbb{Q}$).
- Define the Heron/Newton recursive sequence for $2$ in $\mathbb{Q}$ and prove Theorem 9.3.6 (analyzing its monotonicity, bounds, Cauchy property, and convergence in $\mathbb{Q}$).
- **Worked Example (Irrationality of the Exponential Series Purely Inside $\mathbb{Q}$):** Define the sequence of rational partial sums $s_n := \sum_{k=0}^{n} \frac{1}{k!}$ for $n \in \mathbb{N}$. Without presupposing the existence of the real number $e$, prove strictly inside $\mathbb{Q}$ that (1) $(s_n)$ is a Cauchy sequence in $\mathbb{Q}$, and (2) $(s_n)$ does not converge to any limit $L \in \mathbb{Q}$.

### Two Faces of Incompleteness: Looking Ahead to $\mathbb{R}$
- Compare the two forms of incompleteness exposed in $\mathbb{Q}$ and explain how each motivates a construction of $\mathbb{R}$ in Chapter 10.
- Complete Problems 9.3.1–9.3.6 in Section 9.3 Exercises.
