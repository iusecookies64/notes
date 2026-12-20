# Chapter 11: The Complex Numbers

Over the last several chapters, we have assembled a remarkable tower of number systems inside $\mathsf{ZFC}$:
$$
\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{R}.
$$
Each ascent repaired a specific deficiency of its predecessor. Moving from $\mathbb{N}$ to $\mathbb{Z}$ supplied solutions to every additive equation $x + a = b$; moving from $\mathbb{Z}$ to $\mathbb{Q}$ solved every nonzero linear equation $ax = b$; and completing $\mathbb{Q}$ to $\mathbb{R}$ repaired every metric and order-theoretic gap, guaranteeing least upper bounds, Cauchy convergence, and positive $n$-th roots. Analytically, the real line $\mathbb{R}$ is as complete as an ordered field can possibly be—in Chapter 10 we proved that it is the unique complete ordered field up to unique isomorphism.

Yet $\mathbb{R}$ suffers from a glaring *algebraic* flaw: the innocent-looking polynomial equation $x^2 + 1 = 0$ has no real solution, because $x^2 \ge 0$ for every $x \in \mathbb{R}$. In this chapter, we perform one final extension—constructing the field $\mathbb{C}$ of complex numbers by adjoining a root $i$ of $x^2 + 1 = 0$. What unfolds is one of the great surprises in all of mathematics. We must pay an unavoidable structural price—no total order can ever make $\mathbb{C}$ an ordered field—yet in exchange, adjoining this *single* root miraculously resolves *every* non-constant polynomial equation over $\mathbb{C}$ (the Fundamental Theorem of Algebra). Along the way, we will witness geometry and metric completeness fuse with algebra, discover that almost every real and complex number transcends polynomial equations altogether, and peek one step beyond $\mathbb{C}$ to see why the classical number tower reaches its natural algebraic summit right here.

---

# 11.1 Constructing $\mathbb{C}$ and the Loss of Order

Historically, complex numbers arrived under a cloud of suspicion. Sixteenth-century algebraists such as Cardano and Bombelli stumbled across expressions like $\sqrt{-1}$ while solving cubic equations with *real* roots, treating them as useful "sophistic" fictions that somehow cancelled out at the end of a calculation. For nearly three centuries, mathematicians worried whether "imaginary" numbers actually existed or merely masked a hidden contradiction.

In modern foundations, we banish all mystery by constructing $\mathbb{C}$ directly out of $\mathbb{R}$ using nothing beyond the set-theoretic machinery already built in Chapters 3 through 10. Even better, we will carry out **two** completely distinct constructions—one geometric and concrete, due to William Rowan Hamilton (1833), and one purely algebraic via polynomial quotients, due to Augustin-Louis Cauchy (1847)—and prove that they produce canonically isomorphic fields.

## Construction 1: Hamilton's Ordered Pairs

What properties *would* expressions of the form $a + bi$ ($a, b \in \mathbb{R}$) have if an element $i$ with $i^2 = -1$ lived inside a field extending $\mathbb{R}$? By distributivity, commutativity, and the rule $i^2 = -1$, addition and multiplication would be forced to obey
$$
(a + bi) + (c + di) = (a + c) + (b + d)i, \qquad (a + bi)(c + di) = (ac - bd) + (ad + bc)i.
$$
Hamilton's brilliant insight was to turn this heuristic completely upside down: instead of assuming that an exotic number $i$ already exists, simply *define* a complex number to be an ordered pair $(a, b)$ of real numbers, and equip the Cartesian plane $\mathbb{R} \times \mathbb{R}$ with the two operations dictated by those formulas.

> [!abstract] Definition: The Complex Numbers (Hamilton Construction)
> Let $\mathbb{C} := \mathbb{R} \times \mathbb{R}$. Define two binary operations $+ : \mathbb{C} \times \mathbb{C} \to \mathbb{C}$ and $\cdot : \mathbb{C} \times \mathbb{C} \to \mathbb{C}$ by
> $$
> (a, b) + (c, d) := (a + c, b + d), \qquad (a, b) \cdot (c, d) := (ac - bd, ad + bc)
> $$
> for all $(a, b), (c, d) \in \mathbb{C}$.

Notice that nothing "imaginary" appears anywhere in this definition: $(a, b)$ is just a Kuratowski ordered pair of real numbers, and the operations use only the already-constructed addition, subtraction, and multiplication of $\mathbb{R}$. Our first task is to verify that this structure satisfies every single field axiom.

> [!theorem] Theorem: Field Structure of $\mathbb{C}$
> Equipped with the operations $+$ and $\cdot$ above, the structure $(\mathbb{C}, +, \cdot, (0, 0), (1, 0))$ is a field.

**Proof:** Closure under both $+$ and $\cdot$ is immediate because $\mathbb{R}$ is closed under addition, subtraction, and multiplication.

We check the additive group axioms first. Since addition on $\mathbb{C}$ is performed componentwise, associativity and commutativity of $+$ on $\mathbb{C}$ follow directly from associativity and commutativity of $+$ on $\mathbb{R}$. For any $(a, b) \in \mathbb{C}$, we have
$$
(a, b) + (0, 0) = (a + 0, b + 0) = (a, b) \qquad \text{and} \qquad (a, b) + (-a, -b) = (a - a, b - b) = (0, 0),
$$
so $(0, 0)$ is the additive identity and $(-a, -b)$ is the additive inverse of $(a, b)$.

Next, we verify the multiplicative and distributive axioms. Let $(a, b), (c, d), (e, f) \in \mathbb{C}$.
1. **Commutativity of multiplication:** Using commutativity of addition and multiplication in $\mathbb{R}$,
   $$
   (a, b) \cdot (c, d) = (ac - bd, ad + bc) = (ca - db, cb + da) = (c, d) \cdot (a, b).
   $$
2. **Associativity of multiplication:** We expand both parenthesizations explicitly:
   $$
   \begin{aligned}
   \bigl((a, b) \cdot (c, d)\bigr) \cdot (e, f)
     &= (ac - bd, ad + bc) \cdot (e, f) \\
     &= \bigl((ac - bd)e - (ad + bc)f, \, (ac - bd)f + (ad + bc)e\bigr) \\
     &= (ace - bde - adf - bcf, \, acf - bdf + ade + bce),
   \end{aligned}
   $$
   while on the other hand,
   $$
   \begin{aligned}
   (a, b) \cdot \bigl((c, d) \cdot (e, f)\bigr)
     &= (a, b) \cdot (ce - df, cf + de) \\
     &= \bigl(a(ce - df) - b(cf + de), \, a(cf + de) + b(ce - df)\bigr) \\
     &= (ace - adf - bcf - bde, \, acf + ade + bce - bdf).
   \end{aligned}
   $$
   Comparing components term by term shows that the two ordered pairs are identical.
3. **Multiplicative identity:** Since $1 \neq 0$ in $\mathbb{R}$, we have $(1, 0) \neq (0, 0)$, and for every $(a, b) \in \mathbb{C}$,
   $$
   (a, b) \cdot (1, 0) = (a \cdot 1 - b \cdot 0, \, a \cdot 0 + b \cdot 1) = (a, b).
   $$
4. **Distributivity:** Computing directly from distributivity in $\mathbb{R}$,
   $$
   \begin{aligned}
   (a, b) \cdot \bigl((c, d) + (e, f)\bigr)
     &= (a, b) \cdot (c + e, d + f) \\
     &= \bigl(a(c + e) - b(d + f), \, a(d + f) + b(c + e)\bigr) \\
     &= (ac - bd, ad + bc) + (ae - bf, af + be) \\
     &= (a, b) \cdot (c, d) + (a, b) \cdot (e, f).
   \end{aligned}
   $$
5. **Multiplicative inverses:** Suppose $(a, b) \in \mathbb{C} \setminus \{(0, 0)\}$. Then either $a \neq 0$ or $b \neq 0$. Because $\mathbb{R}$ is an ordered field, we have $a^2 \ge 0$ and $b^2 \ge 0$, with at least one of these two squares strictly positive. Hence $a^2 + b^2 > 0$, so $a^2 + b^2 \neq 0$ in $\mathbb{R}$, and we may define
   $$
   (a, b)^{-1} := \left(\frac{a}{a^2 + b^2}, \frac{-b}{a^2 + b^2}\right) \in \mathbb{C}.
   $$
   Multiplying directly confirms that this is the inverse of $(a, b)$:
   $$
   \begin{aligned}
   (a, b) \cdot \left(\frac{a}{a^2 + b^2}, \frac{-b}{a^2 + b^2}\right)
     &= \left(a \cdot \frac{a}{a^2 + b^2} - b \cdot \frac{-b}{a^2 + b^2}, \, a \cdot \frac{-b}{a^2 + b^2} + b \cdot \frac{a}{a^2 + b^2}\right) \\
     &= \left(\frac{a^2 + b^2}{a^2 + b^2}, \frac{-ab + ba}{a^2 + b^2}\right) \\
     &= (1, 0).
   \end{aligned}
   $$

All field axioms are verified, so $(\mathbb{C}, +, \cdot, (0, 0), (1, 0))$ is a field. $\blacksquare$

Pause for a moment to appreciate step 5: the single reason $(a, b)^{-1}$ exists for every nonzero pair is that $a^2 + b^2 = 0$ has no nontrivial solution in $\mathbb{R}$—a property that rests squarely on the *ordering* of $\mathbb{R}$. If we tried the same pair construction over a field where $-1$ already had a square root (such as $\mathbb{C}$ itself, or $\mathbb{Z}/5\mathbb{Z}$ where $2^2 + 1^2 = 0$), the formula would fail and the resulting ring would acquire zero divisors!

Now let us embed $\mathbb{R}$ canonically inside $\mathbb{C}$ and recover the familiar notation $a + bi$.

> [!theorem] Proposition: Canonical Embedding and Cartesian Representation
> 1. The map $\iota_{\mathbb{R}} : \mathbb{R} \to \mathbb{C}$ defined by $\iota_{\mathbb{R}}(a) := (a, 0)$ is an injective field homomorphism.
> 2. Setting $i := (0, 1) \in \mathbb{C}$, we have $i^2 = (-1, 0) = -\iota_{\mathbb{R}}(1)$.
> 3. Identifying each $a \in \mathbb{R}$ with $\iota_{\mathbb{R}}(a) = (a, 0)$, every $z \in \mathbb{C}$ admits a **unique** representation of the form
>    $$
>    z = a + bi \qquad \text{with } a, b \in \mathbb{R}.
>    $$

**Proof:** For (1), let $a, c \in \mathbb{R}$. Then
$$
\iota_{\mathbb{R}}(a + c) = (a + c, 0) = (a, 0) + (c, 0) = \iota_{\mathbb{R}}(a) + \iota_{\mathbb{R}}(c),
$$
$$
\iota_{\mathbb{R}}(ac) = (ac, 0) = (ac - 0 \cdot 0, a \cdot 0 + 0 \cdot c) = (a, 0) \cdot (c, 0) = \iota_{\mathbb{R}}(a) \cdot \iota_{\mathbb{R}}(c),
$$
and $\iota_{\mathbb{R}}(1) = (1, 0)$. Moreover, $\iota_{\mathbb{R}}(a) = \iota_{\mathbb{R}}(c)$ implies $(a, 0) = (c, 0)$, hence $a = c$, so $\iota_{\mathbb{R}}$ is injective.

For (2), direct multiplication gives
$$
i^2 = (0, 1) \cdot (0, 1) = (0 \cdot 0 - 1 \cdot 1, \, 0 \cdot 1 + 1 \cdot 0) = (-1, 0) = -\iota_{\mathbb{R}}(1).
$$

For (3), let $z = (a, b) \in \mathbb{C}$. Then
$$
\iota_{\mathbb{R}}(a) + \iota_{\mathbb{R}}(b) \cdot i = (a, 0) + (b, 0) \cdot (0, 1) = (a, 0) + (0, b) = (a, b) = z,
$$
which under the identification $a \equiv (a, 0)$ reads $z = a + bi$. For uniqueness, if $a + bi = c + di$ with $a, b, c, d \in \mathbb{R}$, then $(a, b) = (c, d)$, whence $a = c$ and $b = d$ by the defining property of ordered pairs. $\blacksquare$

This unique Cartesian representation justifies naming the two real coordinates of a complex number.

> [!abstract] Definition: Real and Imaginary Parts
> For $z = a + bi \in \mathbb{C}$ with $a, b \in \mathbb{R}$, we call $\mathrm{Re}(z) := a$ the **real part** of $z$ and $\mathrm{Im}(z) := b$ the **imaginary part** of $z$. A complex number $z$ is *real* if $\mathrm{Im}(z) = 0$, and *purely imaginary* if $\mathrm{Re}(z) = 0$.

> [!warning] Two Subtle Traps in the Cartesian Notation
> First, both $\mathrm{Re}(z)$ and $\mathrm{Im}(z)$ are **real** numbers: for example, $\mathrm{Im}(3 - 4i) = -4$, not $-4i$. Second, observe that $(-i)^2 = (-1)^2 i^2 = -1$ as well. There is nothing algebraically special about choosing $(0, 1)$ rather than $(0, -1)$ as our square root of $-1$; as we will prove shortly, swapping $i$ and $-i$ is an exact symmetry of the field $\mathbb{C}$.

## Construction 2: The Algebraic Quotient $\mathbb{R}[x]/(x^2 + 1)$

Hamilton's ordered-pair construction is concrete and geometric, yet it can feel slightly magical—how would someone who did not already know the formula $(ac - bd, ad + bc)$ ever guess it? Algebra provides a completely conceptual answer that generalizes to *any* field and *any* irreducible polynomial.

Recall the ring $\mathbb{R}[x]$ of polynomials in one indeterminate $x$ with real coefficients. Formally, a polynomial $p(x) \in \mathbb{R}[x]$ is a sequence $(a_0, a_1, a_2, \dots) \in \mathbb{R}^{\mathbb{N}}$ with only finitely many nonzero entries, written as a finite formal sum $p(x) = \sum_{k=0}^n a_k x^k$, with termwise addition and Cauchy-product multiplication
$$
\left(\sum_{j=0}^m a_j x^j\right)\left(\sum_{k=0}^n b_k x^k\right) := \sum_{\ell=0}^{m+n} \left(\sum_{j+k=\ell} a_j b_k\right) x^\ell.
$$
For a nonzero polynomial $p(x) = \sum_{k=0}^n a_k x^k$ with $a_n \neq 0$, its **degree** is $\deg p := n$. Notice that $\mathbb{R}[x]$ is a commutative ring with unity $1$ and has no zero divisors: if $p, q \in \mathbb{R}[x]$ are nonzero with leading terms $a_m x^m$ and $b_n x^n$, then $pq$ has leading term $a_m b_n x^{m+n} \neq 0$, so $\deg(pq) = \deg p + \deg q$.

Now ask: how can we force $x^2 + 1$ to become $0$ inside $\mathbb{R}[x]$? Exactly the way Chapter 3's quotient construction and Chapter 8's modular arithmetic $\mathbb{Z}/m\mathbb{Z}$ force an integer $m$ to become $0$—by modding out by all multiples of $x^2 + 1$!

Let $I := (x^2 + 1) := \{(x^2 + 1) h(x) \mid h \in \mathbb{R}[x]\}$ be the principal ideal generated by $x^2 + 1$ in $\mathbb{R}[x]$. Define the congruence relation on $\mathbb{R}[x]$ by
$$
f \equiv g \pmod{x^2 + 1} \iff f - g \in I \iff \exists h \in \mathbb{R}[x] \, \bigl(f(x) - g(x) = (x^2 + 1) h(x)\bigr).
$$
Just as for $\mathbb{Z}/m\mathbb{Z}$, this is an equivalence relation compatible with polynomial addition and multiplication: if $f_1 - g_1 = (x^2+1)h_1$ and $f_2 - g_2 = (x^2+1)h_2$, then $(f_1 + f_2) - (g_1 + g_2) = (x^2+1)(h_1 + h_2)$ and
$$
f_1 f_2 - g_1 g_2 = (f_1 - g_1) f_2 + g_1 (f_2 - g_2) = (x^2 + 1)(h_1 f_2 + g_1 h_2).
$$
Therefore, on the quotient set $\mathbb{R}[x]/(x^2 + 1)$ of equivalence classes (cosets) $[f] := f + I$, the operations $[f] + [g] := [f + g]$ and $[f] \cdot [g] := [fg]$ are well-defined and make $\mathbb{R}[x]/(x^2 + 1)$ a commutative ring with zero $[0]$ and unity $[1]$. In this quotient ring, $[x]^2 + [1] = [x^2 + 1] = [0]$, so $[x]^2 = -[1]$.

Why is this quotient ring actually a *field*? In Chapter 8, $\mathbb{Z}/m\mathbb{Z}$ turned out to be a field precisely when $m$ was prime—equivalently, when the ideal $m\mathbb{Z}$ was maximal and every residue not divisible by $m$ satisfied a Bézout identity. The exact same phenomenon governs $\mathbb{R}[x]/(x^2 + 1)$!

> [!theorem] Lemma: Division by $x^2 + 1$ and Irreducibility over $\mathbb{R}$
> 1. Every polynomial $f(x) \in \mathbb{R}[x]$ can be written **uniquely** in the form
>    $$
>    f(x) = (x^2 + 1) q(x) + (a + bx)
>    $$
>    with $q(x) \in \mathbb{R}[x]$ and $a, b \in \mathbb{R}$.
> 2. The polynomial $x^2 + 1$ is **irreducible** over $\mathbb{R}$ (it cannot be written as $g(x) h(x)$ with $g, h \in \mathbb{R}[x]$ of positive degrees), and the ideal $I = (x^2 + 1)$ is **maximal** in $\mathbb{R}[x]$ (there is no ideal $J$ satisfying $I \subsetneq J \subsetneq \mathbb{R}[x]$).

**Proof:** For (1), we prove existence by strong induction on $\deg f$ (treating $f = 0$ trivially with $q = 0, a = b = 0$). If $f = 0$ or $\deg f \le 1$, then $f(x) = a + bx$ already has the desired form with $q(x) = 0$. Now suppose $\deg f = n \ge 2$ with leading term $c x^n$ ($c \neq 0$), and assume the claim holds for all polynomials that are zero or have degree strictly less than $n$. Consider
$$
f_1(x) := f(x) - c x^{n-2}(x^2 + 1).
$$
The $x^n$ terms cancel, so $f_1 = 0$ or $\deg f_1 < n$. By the induction hypothesis, $f_1(x) = (x^2 + 1) q_1(x) + (a + bx)$ for some $q_1 \in \mathbb{R}[x]$ and $a, b \in \mathbb{R}$. Rearranging yields
$$
f(x) = (x^2 + 1)\bigl(c x^{n-2} + q_1(x)\bigr) + (a + bx),
$$
completing the induction. For uniqueness, suppose $(x^2 + 1) q_1(x) + (a_1 + b_1 x) = (x^2 + 1) q_2(x) + (a_2 + b_2 x)$. Rearranging gives
$$
(x^2 + 1)\bigl(q_1(x) - q_2(x)\bigr) = (a_2 - a_1) + (b_2 - b_1)x.
$$
If $q_1 - q_2 \neq 0$, then the left-hand side has degree $2 + \deg(q_1 - q_2) \ge 2$, whereas the right-hand side is either $0$ or has degree at most $1$—a contradiction. Hence $q_1 = q_2$, and consequently $a_1 = a_2$ and $b_1 = b_2$.

For (2), if $x^2 + 1 = g(x) h(x)$ with $\deg g \ge 1$ and $\deg h \ge 1$, then $\deg g + \deg h = 2$ forces $\deg g = \deg h = 1$. Writing $g(x) = cx + d$ with $c \neq 0$, evaluating at $x = -d/c \in \mathbb{R}$ would give $(-d/c)^2 + 1 = 0$, impossible since $r^2 + 1 \ge 1 > 0$ for every $r \in \mathbb{R}$. Thus $x^2 + 1$ is irreducible over $\mathbb{R}$.

To see that $I = (x^2 + 1)$ is maximal, let $J$ be any ideal of $\mathbb{R}[x]$ strictly containing $I$, and pick $f \in J \setminus I$. By (1), $f(x) = (x^2 + 1)q(x) + (a + bx)$ for some $q \in \mathbb{R}[x]$ and $a, b \in \mathbb{R}$. Since $f \notin I$, we must have $(a, b) \neq (0, 0)$, so $a^2 + b^2 > 0$. Moreover, $a + bx = f(x) - (x^2 + 1)q(x) \in J$. Now observe the explicit Bézout identity in $\mathbb{R}[x]$:
$$
(a + bx)\left(\frac{a - bx}{a^2 + b^2}\right) + (x^2 + 1)\left(\frac{b^2}{a^2 + b^2}\right) = \frac{(a^2 - b^2 x^2) + (b^2 x^2 + b^2)}{a^2 + b^2} = \frac{a^2 + b^2}{a^2 + b^2} = 1.
$$
Because both $a + bx \in J$ and $x^2 + 1 \in I \subset J$, the left-hand side lies in $J$, so $1 \in J$. Multiplying $1$ by any $p \in \mathbb{R}[x]$ gives $p \in J$, hence $J = \mathbb{R}[x]$. Thus $I$ is maximal. $\blacksquare$

That explicit Bézout identity immediately shows that $\mathbb{R}[x]/(x^2 + 1)$ is a field and connects both constructions of $\mathbb{C}$ by a canonical isomorphism.

> [!theorem] Theorem: Quotient Realization and Isomorphism with $\mathbb{C}$
> The quotient ring $\mathbb{R}[x]/(x^2 + 1)$ is a field, and the map
> $$
> \Phi : \mathbb{R}[x]/(x^2 + 1) \longrightarrow \mathbb{C}, \qquad \Phi([p(x)]) := p(i)
> $$
> is a field isomorphism satisfying $\Phi([a]) = a$ for every $a \in \mathbb{R}$ and $\Phi([x]) = i$.

**Proof:** To see directly that $\mathbb{R}[x]/(x^2 + 1)$ is a field, let $[f] \neq [0]$ in $\mathbb{R}[x]/(x^2 + 1)$. By the Division Lemma, $[f] = [a + bx]$ for unique $a, b \in \mathbb{R}$ with $(a, b) \neq (0, 0)$, so $a^2 + b^2 > 0$. Reducing the Bézout identity above modulo $x^2 + 1$ gives
$$
[a + bx] \cdot \left[\frac{a - bx}{a^2 + b^2}\right] = [1],
$$
so every nonzero coset has a multiplicative inverse (and $[1] \neq [0]$ because $1 \notin (x^2 + 1)$ by degree comparison). Hence $\mathbb{R}[x]/(x^2 + 1)$ is a field.

Now consider the evaluation map $\mathrm{ev}_i : \mathbb{R}[x] \to \mathbb{C}$ defined by $\mathrm{ev}_i\bigl(\sum_{k=0}^n a_k x^k\bigr) := \sum_{k=0}^n a_k i^k$. Because $\mathbb{C}$ is a commutative ring containing $\mathbb{R}$, standard regrouping shows that $\mathrm{ev}_i(p + q) = \mathrm{ev}_i(p) + \mathrm{ev}_i(q)$, $\mathrm{ev}_i(pq) = \mathrm{ev}_i(p)\mathrm{ev}_i(q)$, and $\mathrm{ev}_i(1) = 1$, so $\mathrm{ev}_i$ is a ring homomorphism.

Let us compute $\ker(\mathrm{ev}_i)$. For any $p \in \mathbb{R}[x]$, write $p(x) = (x^2 + 1)q(x) + (a + bx)$ with $a, b \in \mathbb{R}$. Since $i^2 + 1 = 0$, evaluating at $i$ gives
$$
\mathrm{ev}_i(p) = (i^2 + 1)q(i) + (a + bi) = a + bi.
$$
By uniqueness of Cartesian representation, $a + bi = 0$ if and only if $a = b = 0$, which by uniqueness of remainders holds if and only if $p(x) = (x^2 + 1)q(x) \in (x^2 + 1)$. Thus $\ker(\mathrm{ev}_i) = (x^2 + 1)$.

It follows that $\Phi([p]) := \mathrm{ev}_i(p) = p(i)$ is well-defined and injective:
$$
[p] = [p'] \iff p - p' \in (x^2 + 1) = \ker(\mathrm{ev}_i) \iff \mathrm{ev}_i(p) = \mathrm{ev}_i(p').
$$
Surjectivity is immediate because for any $a + bi \in \mathbb{C}$ we have $\Phi([a + bx]) = a + bi$. Finally, $\Phi$ preserves addition, multiplication, and unity because $\mathrm{ev}_i$ does:
$$
\Phi([p] + [q]) = \mathrm{ev}_i(p + q) = \Phi([p]) + \Phi([q]), \qquad \Phi([p][q]) = \mathrm{ev}_i(pq) = \Phi([p])\Phi([q]),
$$
and $\Phi([1]) = 1$. Clearly $\Phi([a]) = a$ for all $a \in \mathbb{R}$ and $\Phi([x]) = i$. Thus $\Phi$ is a field isomorphism. $\blacksquare$

This theorem is a classic instance of structural unity in mathematics: Hamilton's ordered pairs give us immediate coordinates and Euclidean geometry, while Cauchy's quotient $\mathbb{R}[x]/(x^2 + 1)$ explains *why* the multiplication law had to take the exact shape it did. Any two ways of cleanly adjoining a root of $x^2 + 1 = 0$ to $\mathbb{R}$ yield the same algebraic object up to isomorphism.

## Complex Conjugation and Modulus

In Chapter 10, we discovered a striking rigidity theorem about the real numbers: the *only* field automorphism of $\mathbb{R}$ is the identity map ($\mathrm{Aut}_{\mathrm{field}}(\mathbb{R}) = \{\mathrm{id}_{\mathbb{R}}\}$). Why? Because every positive real number is a square, so any field automorphism of $\mathbb{R}$ must preserve the ordering, fix $\mathbb{Q}$, and therefore fix all of $\mathbb{R}$ by density.

In $\mathbb{C}$, that rigidity breaks immediately! Because $i$ and $-i$ are both roots of $x^2 + 1 = 0$, reflecting across the real axis sends $i \mapsto -i$ while keeping every algebraic equation over $\mathbb{R}$ intact.

> [!abstract] Definition: Complex Conjugate and Modulus
> For a complex number $z = a + bi \in \mathbb{C}$ ($a, b \in \mathbb{R}$), we define:
> 1. Its **complex conjugate** by $\bar{z} := a - bi$.
> 2. Its **modulus** (or **absolute value**) by $|z| := \sqrt{a^2 + b^2} \in [0, \infty)$, where $\sqrt{\cdot}$ denotes the unique non-negative real square root established in Chapter 10.

Note that when $z = a \in \mathbb{R}$, we have $|a| = \sqrt{a^2}$, which coincides with the real absolute value from Chapter 10. The algebraic interaction between conjugation and modulus is extraordinarily clean—in particular, conjugation gives a two-line proof that the modulus is multiplicative.

> [!theorem] Proposition: Fundamental Properties of Conjugation and Modulus
> For all $z, w \in \mathbb{C}$, the following properties hold:
> 1. **Automorphism and involution:** $\overline{z + w} = \bar{z} + \bar{w}$, $\overline{zw} = \bar{z}\,\bar{w}$, $\overline{1} = 1$, and $\overline{\bar{z}} = z$. Thus $z \mapsto \bar{z}$ is a nontrivial field automorphism of $\mathbb{C}$ of order $2$.
> 2. **Fixed field:** $\bar{z} = z$ if and only if $z \in \mathbb{R}$.
> 3. **Extracting parts:** $\mathrm{Re}(z) = \dfrac{z + \bar{z}}{2}$ and $\mathrm{Im}(z) = \dfrac{z - \bar{z}}{2i}$.
> 4. **Norm identity and inverses:** $z\bar{z} = |z|^2 \ge 0$, with $|z| = 0 \iff z = 0$. Whenever $z \neq 0$, we have $z^{-1} = \dfrac{\bar{z}}{|z|^2}$.
> 5. **Basic bounds:** $|\bar{z}| = |z|$, $|\mathrm{Re}(z)| \le |z|$, and $|\mathrm{Im}(z)| \le |z|$.
> 6. **Multiplicativity of modulus:** $|zw| = |z|\,|w|$, and whenever $w \neq 0$, $|z/w| = |z|/|w|$.

**Proof:** Write $z = a + bi$ and $w = c + di$ with $a, b, c, d \in \mathbb{R}$.

For (1), we compute directly:
$$
\overline{z + w} = \overline{(a + c) + (b + d)i} = (a + c) - (b + d)i = (a - bi) + (c - di) = \bar{z} + \bar{w},
$$
$$
\overline{zw} = \overline{(ac - bd) + (ad + bc)i} = (ac - bd) - (ad + bc)i = (a - bi)(c - di) = \bar{z}\,\bar{w},
$$
$\overline{1} = \overline{1 + 0i} = 1$, and $\overline{\bar{z}} = \overline{a - bi} = a + bi = z$. Because conjugation is its own inverse, it is bijective; since $\bar{i} = -i \neq i$, it is a nontrivial field automorphism of $\mathbb{C}$ of order $2$.

For (2), $\bar{z} = z \iff a - bi = a + bi \iff -b = b \iff b = 0 \iff z \in \mathbb{R}$.

For (3), adding and subtracting $z = a + bi$ and $\bar{z} = a - bi$ gives $z + \bar{z} = 2a$ and $z - \bar{z} = 2bi$, from which the formulas follow.

For (4), $z\bar{z} = (a + bi)(a - bi) = a^2 + b^2 = |z|^2 \ge 0$. Clearly $|z| = 0 \iff a^2 + b^2 = 0 \iff a = b = 0 \iff z = 0$. When $z \neq 0$, dividing $z\bar{z} = |z|^2$ by the nonzero real number $|z|^2$ gives $z \cdot (\bar{z}/|z|^2) = 1$, so $z^{-1} = \bar{z}/|z|^2$.

For (5), $|\bar{z}| = \sqrt{a^2 + (-b)^2} = \sqrt{a^2 + b^2} = |z|$. Since $b^2 \ge 0$, we have $|\mathrm{Re}(z)|^2 = a^2 \le a^2 + b^2 = |z|^2$, and taking non-negative square roots yields $|\mathrm{Re}(z)| \le |z|$; similarly $|\mathrm{Im}(z)| \le |z|$.

For (6), we use (1) and (4) to compute $|zw|^2$:
$$
|zw|^2 = (zw)\overline{(zw)} = (zw)(\bar{z}\,\bar{w}) = (z\bar{z})(w\bar{w}) = |z|^2 |w|^2.
$$
Since $|zw| \ge 0$ and $|z|\,|w| \ge 0$, taking the unique non-negative real square root gives $|zw| = |z|\,|w|$. If $w \neq 0$, then $|z| = |(z/w)w| = |z/w|\,|w|$, so $|z/w| = |z|/|w|$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 11.1 - Conjugation and Reciprocals in the Complex Plane
> *For $z=a+bi\ne 0$, reflection across the real axis gives $\bar z$ at the same distance from the origin. Scaling $\bar z$ by $1/|z|^2$ places $z^{-1}$ on the same ray as $\bar z$, at distance $1/|z|$ from the origin.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch11 - The Complex Numbers/fig_11_1_conjugate_inverse/fig_11_1_conjugate_inverse.webp`

Look at the number-theoretic bonus hiding inside part (6): substituting $z = a + bi$ and $w = c + di$ into $|zw|^2 = |z|^2 |w|^2$ instantly yields the **Brahmagupta–Fibonacci (Lagrange) Two-Square Identity**:
$$
(ac - bd)^2 + (ad + bc)^2 = (a^2 + b^2)(c^2 + d^2).
$$
In particular, the product of any two integers that are sums of two squares is again a sum of two squares—a classic theorem of elementary number theory falling out effortlessly from the multiplicativity of the complex modulus!

> [!note] Wild Automorphisms of $\mathbb{C}$ under the Axiom of Choice
> In Exercise 11.1.1, you will prove that $\mathrm{id}_{\mathbb{C}}$ and complex conjugation $z \mapsto \bar{z}$ are the **only** field automorphisms of $\mathbb{C}$ that fix $\mathbb{R}$ (or even merely preserve continuity). It is a startling fact of set-theoretic algebra, however, that assuming the Axiom of Choice (via transcendence bases of $\mathbb{C}$ over $\mathbb{Q}$), there exist $2^{\mathfrak{c}}$ additional "wild" discontinuous field automorphisms of $\mathbb{C}$ that scramble $\mathbb{R}$ completely! None of them can be explicitly exhibited without Choice.

## The Impossibility of Ordering $\mathbb{C}$

We saw earlier that the ordering of $\mathbb{R}$ was essential in constructing $\mathbb{C}$. Can we extend the linear order $\le$ of $\mathbb{R}$—or invent some totally new order relation on $\mathbb{C}$—so that $(\mathbb{C}, +, \cdot, \le)$ becomes an ordered field?

The answer is a resounding **no**, and the proof is one of the sharpest five-line arguments in mathematics.

> [!theorem] Theorem: Impossibility of Ordering $\mathbb{C}$
> There exists no total order $\le$ on $\mathbb{C}$ that makes $(\mathbb{C}, +, \cdot, \le)$ an ordered field.

**Proof:** Recall that in any ordered field $(F, +, \cdot, \le)$, the square of every nonzero element is strictly positive: if $x > 0$, then compatibility with multiplication gives $x^2 = x \cdot x > 0$; if $x < 0$, then $-x > 0$, so $x^2 = (-x)(-x) > 0$.

Suppose for contradiction that $\le$ is a relation making $(\mathbb{C}, +, \cdot, \le)$ an ordered field. Since $1 \neq 0$ and $i \neq 0$ in $\mathbb{C}$, both of their squares must be strictly positive:
$$
1 = 1^2 > 0 \qquad \text{and} \qquad -1 = i^2 > 0.
$$
By compatibility of $<$ with addition, adding these two strict inequalities yields
$$
0 = 1 + (-1) > 0 + 0 = 0,
$$
contradicting the irreflexivity of $<$ (which forbids $0 > 0$). Hence no such order $\le$ exists. $\blacksquare$

Be careful about what this theorem says and what it does *not* say. As a bare set—or even as an additive group—$\mathbb{C}$ can certainly be totally ordered! For example, the lexicographic order $(a, b) \preceq_{\mathrm{lex}} (c, d)$ defined by "$a < c$, or ($a = c$ and $b \le d$)" is a total order on $\mathbb{C}$ compatible with addition. What the theorem rules out is any total order compatible with *both* addition and multiplication. Moving from $\mathbb{R}$ to $\mathbb{C}$ trades order-theoretic structure for algebraic completeness—a trade whose extraordinary payoff will occupy Section 11.3.

Let us consolidate this section with two illuminating worked examples.

> [!example] Example: A Third Realization of $\mathbb{C}$ via $2 \times 2$ Real Matrices
> Let $M_2(\mathbb{R})$ denote the ring of $2 \times 2$ matrices with real entries, and consider the subset
> $$
> \mathcal{M} := \left\{ \begin{pmatrix} a & -b \\ b & a \end{pmatrix} : a, b \in \mathbb{R} \right\} \subseteq M_2(\mathbb{R}).
> $$
> Prove that $\mathcal{M}$ is a commutative subring of $M_2(\mathbb{R})$ (with unity $I_2$) and that the map $\psi : \mathbb{C} \to \mathcal{M}$ given by
> $$
> \psi(a + bi) := \begin{pmatrix} a & -b \\ b & a \end{pmatrix}
> $$
> is a ring isomorphism (making $\mathcal{M}$ a field isomorphic to $\mathbb{C}$). Show further that under $\psi$, complex conjugation corresponds to matrix transposition and $|z|^2$ corresponds to the determinant.

**Solution:** Notice first why $\mathcal{M}$ arises so naturally: viewing $\mathbb{C} \cong \mathbb{R}^2$ as a $2$-dimensional real vector space with basis $\{1, i\}$, multiplication by $z = a + bi$ is an $\mathbb{R}$-linear map $L_z : \mathbb{C} \to \mathbb{C}$ sending $1 \mapsto a + bi$ and $i \mapsto -b + ai$, whose matrix in the basis $\{1, i\}$ is precisely $\psi(z)$.

Let us verify the algebraic claims directly. Clearly $\psi(0) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} \in \mathcal{M}$ and $\psi(1) = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I_2 \in \mathcal{M}$. For any $z = a + bi$ and $w = c + di$ in $\mathbb{C}$, matrix addition gives
$$
\psi(z) + \psi(w) = \begin{pmatrix} a & -b \\ b & a \end{pmatrix} + \begin{pmatrix} c & -d \\ d & c \end{pmatrix} = \begin{pmatrix} a + c & -(b + d) \\ b + d & a + c \end{pmatrix} = \psi(z + w) \in \mathcal{M},
$$
and similarly $-\psi(z) = \psi(-z) \in \mathcal{M}$. For multiplication,
$$
\psi(z)\psi(w) = \begin{pmatrix} a & -b \\ b & a \end{pmatrix}\begin{pmatrix} c & -d \\ d & c \end{pmatrix} = \begin{pmatrix} ac - bd & -(ad + bc) \\ ad + bc & ac - bd \end{pmatrix} = \psi(zw) \in \mathcal{M}.
$$
Since $\psi$ is surjective onto $\mathcal{M}$ by definition of $\mathcal{M}$, these identities show simultaneously that $\mathcal{M}$ is closed under $+$, $-$, and matrix multiplication (hence is a subring of $M_2(\mathbb{R})$ containing $I_2$) and that $\psi : \mathbb{C} \to \mathcal{M}$ is a surjective ring homomorphism. Moreover, $\psi$ is injective because
$$
\begin{pmatrix} a & -b \\ b & a \end{pmatrix} = \begin{pmatrix} c & -d \\ d & c \end{pmatrix} \implies a = c \text{ and } b = d \implies a + bi = c + di.
$$
Therefore $\psi$ is a ring isomorphism, and since $\mathbb{C}$ is a field, $\mathcal{M}$ is automatically a commutative subring and in fact a field! (In particular, $\psi(i) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ is a $90^\circ$ counter-clockwise rotation matrix satisfying $\psi(i)^2 = -I_2$.)

Finally, for any $z = a + bi$,
$$
\psi(z)^{\mathsf{T}} = \begin{pmatrix} a & -b \\ b & a \end{pmatrix}^{\mathsf{T}} = \begin{pmatrix} a & b \\ -b & a \end{pmatrix} = \psi(a - bi) = \psi(\bar{z}),
$$
and
$$
\det\bigl(\psi(z)\bigr) = a \cdot a - (-b) \cdot b = a^2 + b^2 = |z|^2.
$$
Notice that the multiplicativity of determinants $\det(AB) = \det(A)\det(B)$ then recovers $|zw|^2 = |z|^2 |w|^2$ from a third independent angle! $\blacksquare$

> [!example] Example: Conjugate Root Pairs for Real Polynomials
> Let $p(z) = \sum_{k=0}^n a_k z^k \in \mathbb{R}[z]$ be a polynomial whose coefficients are all **real**.
> 1. Prove that $p(\bar{z}) = \overline{p(z)}$ for every $z \in \mathbb{C}$, and deduce that whenever $z_0 \in \mathbb{C}$ is a root of $p$, its conjugate $\bar{z}_0$ is also a root of $p$.
> 2. If $z_0 \in \mathbb{C} \setminus \mathbb{R}$, prove that $(z - z_0)(z - \bar{z}_0)$ is a monic quadratic polynomial in $\mathbb{R}[z]$ with strictly negative discriminant.

**Solution:** For (1), we apply the fact that complex conjugation is a field automorphism fixing every real number $a_k \in \mathbb{R}$ (so $\overline{a_k} = a_k$). By a quick induction on $k \in \mathbb{N}$, $\overline{z^k} = (\bar{z})^k$. Therefore, for every $z \in \mathbb{C}$,
$$
\overline{p(z)} = \overline{\sum_{k=0}^n a_k z^k} = \sum_{k=0}^n \overline{a_k} \, \overline{z^k} = \sum_{k=0}^n a_k (\bar{z})^k = p(\bar{z}).
$$
In particular, if $p(z_0) = 0$, then $p(\bar{z}_0) = \overline{p(z_0)} = \overline{0} = 0$, so $\bar{z}_0$ is also a root of $p$. (Observe where the hypothesis $a_k \in \mathbb{R}$ is vital: the polynomial $z - i \in \mathbb{C}[z]$ has $i$ as its sole root, not $-i$.)

For (2), write $z_0 = \alpha + \beta i$ with $\alpha, \beta \in \mathbb{R}$. Since $z_0 \notin \mathbb{R}$, we have $\beta \neq 0$. Expanding the product gives
$$
(z - z_0)(z - \bar{z}_0) = z^2 - (z_0 + \bar{z}_0) z + z_0 \bar{z}_0 = z^2 - 2\alpha z + (\alpha^2 + \beta^2).
$$
Both $-2\alpha$ and $\alpha^2 + \beta^2$ are real numbers, so this is a monic quadratic polynomial in $\mathbb{R}[z]$. Its discriminant is
$$
\Delta = (-2\alpha)^2 - 4(1)(\alpha^2 + \beta^2) = 4\alpha^2 - 4\alpha^2 - 4\beta^2 = -4\beta^2 < 0,
$$
which is strictly negative because $\beta \neq 0$. We will put this pairing mechanism to powerful use in Section 11.3 to classify all irreducible polynomials over $\mathbb{R}$. $\blacksquare$

## 11.1 Exercises

### Problem 11.1.1: Rigid Automorphisms of $\mathbb{C}$

> [!abstract] Problem Statement
> Let $\sigma : \mathbb{C} \to \mathbb{C}$ be a field automorphism of $\mathbb{C}$ (a bijective map satisfying $\sigma(z + w) = \sigma(z) + \sigma(w)$ and $\sigma(zw) = \sigma(z)\sigma(w)$ for all $z, w \in \mathbb{C}$).
> 1. Prove that if $\sigma(x) = x$ for all $x \in \mathbb{R}$, then either $\sigma = \mathrm{id}_{\mathbb{C}}$ or $\sigma(z) = \bar{z}$ for all $z \in \mathbb{C}$.
> 2. Prove that if merely $\sigma(\mathbb{R}) \subseteq \mathbb{R}$, then $\sigma(x) = x$ for all $x \in \mathbb{R}$ (and hence $\sigma$ is again either $\mathrm{id}_{\mathbb{C}}$ or conjugation).
> 3. Suppose $\sigma$ is continuous at $0$ in the sense that for every $\varepsilon > 0$ there exists $\delta > 0$ such that $|z| < \delta \implies |\sigma(z)| < \varepsilon$. Prove that $\sigma$ fixes $\mathbb{R}$ pointwise, and deduce that $\mathrm{id}_{\mathbb{C}}$ and conjugation are the only continuous field automorphisms of $\mathbb{C}$.

### Problem 11.1.2: The Parallelogram Law, Polarization, and Equality of Moduli

> [!abstract] Problem Statement
> Let $z, w \in \mathbb{C}$.
> 1. Prove the **Parallelogram Law**:
>    $$
>    |z + w|^2 + |z - w|^2 = 2\bigl(|z|^2 + |w|^2\bigr).
>    $$
> 2. Derive the **Complex Polarization Identity**:
>    $$
>    4 z \bar{w} = |z + w|^2 - |z - w|^2 + i\bigl(|z + iw|^2 - |z - iw|^2\bigr).
>    $$
> 3. Characterize precisely all pairs $(z, w) \in \mathbb{C} \times \mathbb{C}$ for which $|z + w| = |z| + |w|$.

### Problem 11.1.3: Formally Real Fields and Obstructions to Ordering

> [!abstract] Problem Statement
> A field $F$ is called *formally real* if $-1$ cannot be written as a finite sum of squares $x_1^2 + x_2^2 + \dots + x_m^2$ with $m \ge 1$ and $x_1, \dots, x_m \in F$.
> 1. Prove that every field $F$ that can be endowed with an order relation making it an ordered field must be formally real.
> 2. Prove that no finite field (in particular, $\mathbb{Z}/p\mathbb{Z}$ for any prime $p$) is formally real, and hence no finite field can be made into an ordered field.
> 3. Prove that no field $F$ in which every non-constant polynomial has a root can be made into an ordered field.

### Problem 11.1.4: The Gaussian Integers and Euclidean Division

> [!abstract] Problem Statement
> Define the set of **Gaussian integers** by $\mathbb{Z}[i] := \{a + bi \in \mathbb{C} \mid a, b \in \mathbb{Z}\}$, and define the norm $N : \mathbb{Z}[i] \to \mathbb{N}$ by $N(a + bi) := |a + bi|^2 = a^2 + b^2$.
> 1. Prove that $\mathbb{Z}[i]$ is a subring of $\mathbb{C}$ (hence an integral domain) and that $N(\alpha\beta) = N(\alpha)N(\beta)$ for all $\alpha, \beta \in \mathbb{Z}[i]$.
> 2. Determine all units of $\mathbb{Z}[i]$ (elements $\alpha \in \mathbb{Z}[i]$ admitting $\beta \in \mathbb{Z}[i]$ with $\alpha\beta = 1$).
> 3. Prove the **Euclidean Division Algorithm in $\mathbb{Z}[i]$**: for all $\alpha, \beta \in \mathbb{Z}[i]$ with $\beta \neq 0$, there exist $q, r \in \mathbb{Z}[i]$ such that
>    $$
>    \alpha = \beta q + r \qquad \text{and} \qquad N(r) \le \frac{1}{2} N(\beta) < N(\beta).
>    $$

### Problem 11.1.5: Classifying Quadratic Quotients of $\mathbb{R}[x]$

> [!abstract] Problem Statement
> Let $b, c \in \mathbb{R}$, set $\Delta := b^2 - 4c$, and consider the quotient ring $R := \mathbb{R}[x]/(x^2 + bx + c)$.
> 1. Prove that if $\Delta < 0$, then $R$ is isomorphic to the field $\mathbb{C}$.
> 2. Prove that if $\Delta > 0$, then $R$ is isomorphic to the product ring $\mathbb{R} \times \mathbb{R}$ (with componentwise addition and multiplication), and is therefore not an integral domain.
> 3. Prove that if $\Delta = 0$, then $R$ is isomorphic to the ring $\mathbb{R}[t]/(t^2)$ of *dual numbers*, and show that $R$ is isomorphic to neither $\mathbb{C}$ nor $\mathbb{R} \times \mathbb{R}$.

### Problem 11.1.6: The Cayley Transform Between the Half-Plane and Unit Disk

> [!abstract] Problem Statement
> Let $\mathbb{H}^+ := \{z \in \mathbb{C} \mid \mathrm{Im}(z) > 0\}$ denote the open upper half-plane, $\mathbb{D} := \{w \in \mathbb{C} \mid |w| < 1\}$ the open unit disk, and $S^1 := \{w \in \mathbb{C} \mid |w| = 1\}$ the unit circle. Consider the map $f : \mathbb{C} \setminus \{-i\} \to \mathbb{C}$ defined by
> $$
> f(z) := \frac{z - i}{z + i}.
> $$
> 1. Prove that $|f(z)| < 1$ if and only if $z \in \mathbb{H}^+$, and $|f(z)| = 1$ if and only if $z \in \mathbb{R}$.
> 2. Prove that $f$ restricts to a bijection $\mathbb{H}^+ \xrightarrow{\sim} \mathbb{D}$ and to a bijection $\mathbb{R} \xrightarrow{\sim} S^1 \setminus \{1\}$, finding an explicit formula for $f^{-1}$.

---

# 11.2 Geometry, Roots of Unity, and Metric Completeness

Hamilton's construction identifies $\mathbb{C}$ with the Euclidean plane $\mathbb{R}^2$, which is far more than a bookkeeping convenience: complex addition is vector addition, $|z - w|$ is the Euclidean distance between $z$ and $w$, and—as we are about to see—complex multiplication is geometric rotation combined with scaling. In this section we develop the metric and polar geometry of $\mathbb{C}$, extract all $n$-th roots of every complex number, and lift the analytic completeness of $\mathbb{R}$ from Chapter 10 to $\mathbb{C}$. Every tool needed to prove the Fundamental Theorem of Algebra in Section 11.3 will be forged right here.

## The Complex Triangle Inequality

We already know that $|z| \ge 0$ with $|z| = 0 \iff z = 0$ and that $|-z| = |z|$. To verify that $d(z, w) := |z - w|$ makes $\mathbb{C}$ a genuine metric space, we need the Triangle Inequality. Notice how effortlessly complex conjugation proves it without any messy casework on signs.

> [!theorem] Theorem: Triangle Inequality and Reverse Triangle Inequality
> For all $z, w \in \mathbb{C}$,
> $$
> |z + w| \le |z| + |w| \qquad \text{and} \qquad \bigl||z| - |w|\bigr| \le |z - w|.
> $$

**Proof:** Using the norm identity $|u|^2 = u\bar{u}$ and the bound $\mathrm{Re}(u) \le |u|$ from Section 11.1, we expand $|z + w|^2$:
$$
\begin{aligned}
|z + w|^2 &= (z + w)\overline{(z + w)} \\
          &= (z + w)(\bar{z} + \bar{w}) \\
          &= z\bar{z} + z\bar{w} + \bar{z}w + w\bar{w} \\
          &= |z|^2 + 2\mathrm{Re}(z\bar{w}) + |w|^2.
\end{aligned}
$$
Since $\mathrm{Re}(z\bar{w}) \le |z\bar{w}| = |z|\,|\bar{w}| = |z|\,|w|$, it follows that
$$
|z + w|^2 \le |z|^2 + 2|z|\,|w| + |w|^2 = (|z| + |w|)^2.
$$
Because both $|z + w|$ and $|z| + |w|$ are non-negative real numbers, taking non-negative square roots yields $|z + w| \le |z| + |w|$.

For the reverse triangle inequality, write $z = (z - w) + w$ and apply the triangle inequality:
$$
|z| = |(z - w) + w| \le |z - w| + |w| \implies |z| - |w| \le |z - w|.
$$
Interchanging $z$ and $w$ gives $|w| - |z| \le |w - z| = |z - w|$. Combining both inequalities yields $\bigl||z| - |w|\bigr| \le |z - w|$. $\blacksquare$

By a straightforward induction, the triangle inequality extends to any finite sum: $\left|\sum_{k=1}^n z_k\right| \le \sum_{k=1}^n |z_k|$.

## Polar Representation and De Moivre's Theorem

While Cartesian coordinates $z = a + bi$ make complex *addition* transparent, they obscure complex *multiplication* and powers: computing $(1 + i)^{100}$ directly by expanding the binomial is tedious, whereas viewing $z$ by its distance from the origin and its angle makes powers almost effortless.

To treat polar coordinates with complete clarity, let us recall from calculus and real analysis how the trigonometric functions $\cos, \sin : \mathbb{R} \to \mathbb{R}$ are grounded analytically via the everywhere-absolutely-convergent real power series
$$
\cos\theta := \sum_{k=0}^\infty \frac{(-1)^k \theta^{2k}}{(2k)!}, \qquad \sin\theta := \sum_{k=0}^\infty \frac{(-1)^k \theta^{2k+1}}{(2k+1)!}.
$$
(In Exercise 11.2.5, you will prove directly from the Cauchy completeness of $\mathbb{C}$ established later in this section that the complex exponential series $\exp(z) := \sum_{n=0}^\infty \frac{z^n}{n!}$ converges for every $z \in \mathbb{C}$ and satisfies $\exp(z + w) = \exp(z)\exp(w)$, from which $\exp(i\theta) = \cos\theta + i\sin\theta$ and the real angle-addition identities follow directly!) Let us record the three standard analytic properties of $\cos$ and $\sin$ on $\mathbb{R}$ that we will use freely:
1. **Unit-circle identity:** $\cos^2\theta + \sin^2\theta = 1$ for all $\theta \in \mathbb{R}$.
2. **Angle-addition formulas:** For all $\theta, \phi \in \mathbb{R}$,
   $$
   \cos(\theta + \phi) = \cos\theta\cos\phi - \sin\theta\sin\phi, \qquad \sin(\theta + \phi) = \sin\theta\cos\phi + \cos\theta\sin\phi.
   $$
3. **Parameterization of the unit circle:** Defining $S^1 := \{u \in \mathbb{C} \mid |u| = 1\}$ and writing
   $$
   e^{i\theta} := \cos\theta + i\sin\theta \qquad (\theta \in \mathbb{R}),
   $$
   the map $\theta \mapsto e^{i\theta}$ maps $\mathbb{R}$ surjectively onto $S^1$, with $e^{i\theta} = 1$ if and only if $\theta \in 2\pi\mathbb{Z}$ (where $\pi > 0$ is twice the smallest positive zero of $\cos$).

Wait—look at what happens the instant we multiply $e^{i\theta}$ and $e^{i\phi}$ using the angle-addition formulas:
$$
\begin{aligned}
e^{i\theta} e^{i\phi}
  &= (\cos\theta + i\sin\theta)(\cos\phi + i\sin\phi) \\
  &= (\cos\theta\cos\phi - \sin\theta\sin\phi) + i(\sin\theta\cos\phi + \cos\theta\sin\phi) \\
  &= \cos(\theta + \phi) + i\sin(\theta + \phi) = e^{i(\theta + \phi)}.
\end{aligned}
$$
This single computation reveals something profound: $\theta \mapsto e^{i\theta}$ is a surjective **group homomorphism** from the additive group $(\mathbb{R}, +)$ onto the multiplicative circle group $(S^1, \cdot)$ with kernel $2\pi\mathbb{Z}$! In particular, $e^{i \cdot 0} = 1$, $(e^{i\theta})^{-1} = e^{-i\theta} = \overline{e^{i\theta}}$, and $e^{i\theta} = e^{i\phi}$ if and only if $e^{i(\theta - \phi)} = 1$, which holds if and only if $\theta - \phi \in 2\pi\mathbb{Z}$.

From this group homomorphism, polar representation and De Moivre's Theorem follow immediately.

> [!theorem] Proposition: Polar Representation of Complex Numbers
> Every nonzero complex number $z \in \mathbb{C} \setminus \{0\}$ can be written in the form
> $$
> z = r e^{i\theta} = r(\cos\theta + i\sin\theta),
> $$
> where $r = |z| > 0$ is uniquely determined and $\theta \in \mathbb{R}$ (called an **argument** of $z$) is unique modulo $2\pi$. In particular, there is a unique argument $\mathrm{Arg}(z) \in (-\pi, \pi]$, called the **principal argument** of $z$.

**Proof:** Let $z \in \mathbb{C} \setminus \{0\}$ and set $r := |z| > 0$. Define $u := z/r$. By multiplicativity of modulus, $|u| = |z|/r = 1$, so $u \in S^1$. Because $\theta \mapsto e^{i\theta}$ maps $\mathbb{R}$ surjectively onto $S^1$, there exists $\theta \in \mathbb{R}$ with $u = e^{i\theta}$, whence $z = r e^{i\theta}$.

For uniqueness, suppose $r_1 e^{i\theta_1} = r_2 e^{i\theta_2}$ with $r_1, r_2 > 0$ and $\theta_1, \theta_2 \in \mathbb{R}$. Since $|e^{i\theta}| = \sqrt{\cos^2\theta + \sin^2\theta} = 1$, taking moduli gives $r_1 = r_2$. Dividing both sides by $r_1 > 0$ gives $e^{i\theta_1} = e^{i\theta_2}$, so $e^{i(\theta_1 - \theta_2)} = 1$, which implies $\theta_1 - \theta_2 \in 2\pi\mathbb{Z}$. Finally, for any $\theta \in \mathbb{R}$, the real interval $(\frac{\theta - \pi}{2\pi}, \frac{\theta + \pi}{2\pi}]$ has length $1$ and therefore contains a unique integer $k \in \mathbb{Z}$ (by the Archimedean property of $\mathbb{R}$), yielding the unique representative $\theta - 2\pi k \in (-\pi, \pi]$. $\blacksquare$

> [!theorem] Theorem: De Moivre's Theorem
> For every $\theta \in \mathbb{R}$ and every integer $n \in \mathbb{Z}$,
> $$
> (\cos\theta + i\sin\theta)^n = \cos(n\theta) + i\sin(n\theta), \qquad \text{or compactly } (e^{i\theta})^n = e^{in\theta}.
> $$

**Proof:** We first prove $(e^{i\theta})^n = e^{in\theta}$ for all $n \in \mathbb{N}$ by induction on $n$. For the base case $n = 0$, we have $(e^{i\theta})^0 = 1 = \cos 0 + i\sin 0 = e^{i \cdot 0}$. Now assume $(e^{i\theta})^n = e^{in\theta}$ for some $n \in \mathbb{N}$. Then using the homomorphism law $e^{i\alpha} e^{i\beta} = e^{i(\alpha + \beta)}$,
$$
(e^{i\theta})^{n+1} = (e^{i\theta})^n e^{i\theta} = e^{in\theta} e^{i\theta} = e^{i(n+1)\theta}.
$$
This completes the induction for all $n \in \mathbb{N}$.

For a negative integer $n = -m$ with $m \in \mathbb{N}^+$, we know $(e^{i\theta})^m = e^{im\theta}$ by the non-negative case. Since $e^{im\theta} e^{-im\theta} = e^{i \cdot 0} = 1$, the multiplicative inverse of $e^{im\theta}$ is $e^{-im\theta}$. Hence
$$
(e^{i\theta})^n = \bigl((e^{i\theta})^m\bigr)^{-1} = (e^{im\theta})^{-1} = e^{-im\theta} = e^{in\theta}.
$$
Thus the formula holds for every $n \in \mathbb{Z}$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 11.2 - De Moivre's Theorem in Motion
> *The animation follows $z=e^{i\theta}$ and $z^3=e^{3i\theta}$ on paired unit circles. As $\theta$ increases from $0$ to $2\pi$, the image completes three turns, returning to $1$ at each multiple of $2\pi/3$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch11 - The Complex Numbers/fig_11_2_de_moivre/fig_11_2_de_moivre.webm`

## $n$-th Roots and Roots of Unity

In $\mathbb{R}$, extracting $n$-th roots is a messy affair: negative reals have no even roots at all, positive reals have two even roots, and every real has only one odd root. In $\mathbb{C}$, the entire picture becomes astonishingly uniform and symmetric: every nonzero complex number has *precisely* $n$ distinct $n$-th roots, equally spaced around a circle!

> [!theorem] Theorem: Existence and Classification of $n$-th Roots in $\mathbb{C}$
> Let $n \in \mathbb{N}^+$ and let $w \in \mathbb{C} \setminus \{0\}$ have polar representation $w = r e^{i\theta}$ with $r > 0$ and $\theta \in \mathbb{R}$. Then the equation $z^n = w$ has **exactly $n$ distinct solutions** in $\mathbb{C}$, given by
> $$
> z_k = r^{1/n} \exp\!\left(i \frac{\theta + 2\pi k}{n}\right) = r^{1/n}\left(\cos\frac{\theta + 2\pi k}{n} + i\sin\frac{\theta + 2\pi k}{n}\right), \qquad k = 0, 1, \dots, n - 1,
> $$
> where $r^{1/n} > 0$ is the unique positive real $n$-th root of $r$ established in Chapter 10.

**Proof:** We verify three things: every $z_k$ is a solution, the $n$ values $z_0, \dots, z_{n-1}$ are pairwise distinct, and no other solutions exist.

1. **Verification:** For each $k \in \{0, 1, \dots, n - 1\}$, De Moivre's Theorem gives
   $$
   z_k^n = (r^{1/n})^n \exp\!\left(i \cdot n \cdot \frac{\theta + 2\pi k}{n}\right) = r e^{i(\theta + 2\pi k)} = r e^{i\theta} e^{2\pi i k} = r e^{i\theta} \cdot 1 = w.
   $$
2. **Distinctness:** Suppose $z_j = z_k$ for some $j, k \in \{0, 1, \dots, n - 1\}$. Dividing by $r^{1/n} > 0$ yields
   $$
   \exp\!\left(i \frac{\theta + 2\pi j}{n}\right) = \exp\!\left(i \frac{\theta + 2\pi k}{n}\right),
   $$
   so the difference of their arguments must be an integer multiple of $2\pi$:
   $$
   \frac{2\pi(j - k)}{n} \in 2\pi\mathbb{Z} \iff \frac{j - k}{n} \in \mathbb{Z} \iff n \mid (j - k).
   $$
   Since $0 \le j, k \le n - 1$, we have $|j - k| \le n - 1 < n$, so the only way $n$ can divide $j - k$ is if $j - k = 0$, i.e., $j = k$. Thus $z_0, \dots, z_{n-1}$ are pairwise distinct.
3. **Exhaustiveness:** Suppose $z \in \mathbb{C}$ satisfies $z^n = w$. Since $w \neq 0$, we must have $z \neq 0$, so write $z$ in polar form as $z = \rho e^{i\varphi}$ with $\rho > 0$ and $\varphi \in \mathbb{R}$. By De Moivre's Theorem,
   $$
   \rho^n e^{in\varphi} = r e^{i\theta}.
   $$
   By uniqueness of polar representation, $\rho^n = r$ and $n\varphi - \theta = 2\pi m$ for some $m \in \mathbb{Z}$. Since $\rho > 0$, uniqueness of positive real $n$-th roots forces $\rho = r^{1/n}$. Meanwhile, by the Division Algorithm in $\mathbb{Z}$ (Chapter 8), write $m = qn + k$ with $q \in \mathbb{Z}$ and $0 \le k \le n - 1$. Then
   $$
   \varphi = \frac{\theta + 2\pi(qn + k)}{n} = \frac{\theta + 2\pi k}{n} + 2\pi q,
   $$
   whence $e^{i\varphi} = e^{i(\theta + 2\pi k)/n}$ and therefore $z = r^{1/n} e^{i(\theta + 2\pi k)/n} = z_k$. $\blacksquare$

The special case $w = 1$ deserves its own spotlight, because the $n$-th roots of $1$ carry rich algebraic and geometric symmetry.

> [!abstract] Definition: $n$-th Roots of Unity
> For each $n \in \mathbb{N}^+$, the set of **$n$-th roots of unity** is
> $$
> \mu_n := \{z \in \mathbb{C} \mid z^n = 1\} = \left\{ \zeta_n^k \mid k = 0, 1, \dots, n - 1 \right\}, \qquad \text{where } \zeta_n := e^{2\pi i / n}.
> $$

Geometrically, for $n \ge 3$, the points of $\mu_n$ form the vertices of a regular $n$-gon inscribed in the unit circle $S^1$ with one vertex at $1$. Moreover, if $z_0$ is *any* single $n$-th root of $w \neq 0$, then the complete set of $n$-th roots of $w$ is simply $\{z_0 \zeta \mid \zeta \in \mu_n\}$.

> [!theorem] Proposition: Group Structure and Cancellation of $\mu_n$
> Let $n \in \mathbb{N}^+$.
> 1. Under complex multiplication, $\mu_n$ is a finite cyclic subgroup of $(S^1, \cdot)$ of order $n$, generated by $\zeta_n = e^{2\pi i / n}$, and the map $\mathbb{Z}/n\mathbb{Z} \to \mu_n$ given by $[k] \mapsto \zeta_n^k$ is a group isomorphism.
> 2. If $n \ge 2$, then the sum of all $n$-th roots of unity vanishes:
>    $$
>    \sum_{k=0}^{n-1} \zeta_n^k = 0.
>    $$

**Proof:** For (1), every $\zeta \in \mu_n$ satisfies $|\zeta|^n = |\zeta^n| = 1$, hence $|\zeta| = 1$ so $\mu_n \subseteq S^1$. Clearly $1 \in \mu_n$; if $u, v \in \mu_n$, then $(uv)^n = u^n v^n = 1 \cdot 1 = 1$ and $(u^{-1})^n = (u^n)^{-1} = 1$, so $\mu_n$ is a subgroup of $S^1$. By the $n$-th Roots Theorem applied to $w = 1 = 1 \cdot e^{i \cdot 0}$, we have $|\mu_n| = n$ and $\mu_n = \{1, \zeta_n, \zeta_n^2, \dots, \zeta_n^{n-1}\}$, so $\mu_n$ is cyclic with generator $\zeta_n$. For any $j, k \in \mathbb{Z}$, we have $\zeta_n^j = \zeta_n^k \iff \zeta_n^{j-k} = 1 \iff \frac{2\pi(j-k)}{n} \in 2\pi\mathbb{Z} \iff j \equiv k \pmod{n}$, so $[k] \mapsto \zeta_n^k$ is a well-defined bijection; since $\zeta_n^{j+k} = \zeta_n^j \zeta_n^k$, it is a group isomorphism $(\mathbb{Z}/n\mathbb{Z}, +) \xrightarrow{\sim} (\mu_n, \cdot)$.

For (2), suppose $n \ge 2$. Then $0 < \frac{2\pi}{n} \le \pi < 2\pi$, so $\zeta_n = e^{2\pi i / n} \neq 1$. Multiplying the geometric sum by $1 - \zeta_n$ produces a telescoping cancellation:
$$
(1 - \zeta_n) \sum_{k=0}^{n-1} \zeta_n^k = \sum_{k=0}^{n-1} \zeta_n^k - \sum_{k=0}^{n-1} \zeta_n^{k+1} = 1 - \zeta_n^n = 1 - 1 = 0.
$$
Because $\mathbb{C}$ is a field (hence has no zero divisors) and $1 - \zeta_n \neq 0$, we conclude $\sum_{k=0}^{n-1} \zeta_n^k = 0$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 11.3 - Why the Roots of Unity Sum to Zero
> *The five vectors $1,\zeta_5,\ldots,\zeta_5^4$ point to the vertices of a regular pentagon. Moving those same vectors head to tail in order of increasing exponent closes a second pentagon and makes their sum visible.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch11 - The Complex Numbers/fig_11_3_root_cancellation/fig_11_3_root_cancellation.webp`

## Metric Completeness of $\mathbb{C}$ and Continuity of Polynomials

We now bring Chapter 10's analytic powerhouse—completeness of $\mathbb{R}$—into the complex plane. Because $\mathbb{C}$ has no field ordering, we cannot talk about "least upper bounds" of subsets of $\mathbb{C}$. We *can*, however, measure distances using the modulus $|z - w|$, which allows us to define convergence and Cauchy sequences verbatim as in $\mathbb{R}$.

> [!abstract] Definition: Convergence and Cauchy Sequences in $\mathbb{C}$
> Let $(z_n)_{n \in \mathbb{N}}$ be a sequence in $\mathbb{C}$.
> 1. We say $(z_n)$ **converges** to $z \in \mathbb{C}$ (written $z_n \to z$ or $\lim_{n \to \infty} z_n = z$) if for every real $\varepsilon > 0$, there exists $N \in \mathbb{N}$ such that $|z_n - z| < \varepsilon$ for all $n \ge N$.
> 2. We say $(z_n)$ is a **Cauchy sequence** if for every real $\varepsilon > 0$, there exists $N \in \mathbb{N}$ such that $|z_n - z_m| < \varepsilon$ for all $n, m \ge N$.
> 3. We say $(z_n)$ is **bounded** if there exists a real $M > 0$ such that $|z_n| \le M$ for all $n \in \mathbb{N}$.

The bridge between metric properties in $\mathbb{C}$ and those already proved for $\mathbb{R}$ in Chapter 10 is a single elementary inequality: for every $w = u + iv \in \mathbb{C}$ ($u, v \in \mathbb{R}$),
$$
\max(|u|, |v|) \le |w| = \sqrt{u^2 + v^2} \le |u| + |v|.
$$
(The left inequality was Proposition 11.1.(5); the right follows from $u^2 + v^2 \le u^2 + 2|u|\,|v| + v^2 = (|u| + |v|)^2$.)

> [!theorem] Lemma: Componentwise Convergence and Cauchy Criterion
> Let $(z_n)_{n \in \mathbb{N}}$ be a sequence in $\mathbb{C}$ written as $z_n = x_n + i y_n$ with $x_n, y_n \in \mathbb{R}$, and let $z = x + iy \in \mathbb{C}$.
> 1. $z_n \to z$ in $\mathbb{C}$ if and only if $x_n \to x$ and $y_n \to y$ in $\mathbb{R}$.
> 2. $(z_n)$ is Cauchy in $\mathbb{C}$ if and only if $(x_n)$ and $(y_n)$ are Cauchy in $\mathbb{R}$.

**Proof:** For (1), suppose first that $z_n \to z$. Given $\varepsilon > 0$, choose $N \in \mathbb{N}$ such that $|z_n - z| < \varepsilon$ for all $n \ge N$. Then for all $n \ge N$,
$$
|x_n - x| \le |z_n - z| < \varepsilon \qquad \text{and} \qquad |y_n - y| \le |z_n - z| < \varepsilon,
$$
so $x_n \to x$ and $y_n \to y$. Conversely, suppose $x_n \to x$ and $y_n \to y$. Given $\varepsilon > 0$, choose $N_1, N_2 \in \mathbb{N}$ such that $|x_n - x| < \varepsilon/2$ for all $n \ge N_1$ and $|y_n - y| < \varepsilon/2$ for all $n \ge N_2$. Setting $N := \max(N_1, N_2)$, we obtain for all $n \ge N$:
$$
|z_n - z| \le |x_n - x| + |y_n - y| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon,
$$
so $z_n \to z$.

For (2), replacing $z_n - z$ by $z_n - z_m = (x_n - x_m) + i(y_n - y_m)$ in the exact same inequalities $\max(|x_n - x_m|, |y_n - y_m|) \le |z_n - z_m| \le |x_n - x_m| + |y_n - y_m|$ establishes both directions identically. $\blacksquare$

This lemma immediately transfers both Cauchy Completeness and Bolzano–Weierstrass from $\mathbb{R}$ to $\mathbb{C}$.

> [!theorem] Theorem: Cauchy Completeness of $\mathbb{C}$
> Every Cauchy sequence in $\mathbb{C}$ converges to a unique limit in $\mathbb{C}$.

**Proof:** Let $(z_n)$ be a Cauchy sequence in $\mathbb{C}$, with $z_n = x_n + iy_n$. By the Componentwise Lemma, $(x_n)$ and $(y_n)$ are Cauchy sequences in $\mathbb{R}$. By Chapter 10's Cauchy Completeness Theorem for $\mathbb{R}$, there exist $x, y \in \mathbb{R}$ such that $x_n \to x$ and $y_n \to y$. Applying the Componentwise Lemma again gives $z_n \to x + iy \in \mathbb{C}$.

To verify uniqueness of the limit, suppose $z_n \to z$ and $z_n \to z'$. For every $\varepsilon > 0$, choose $N \in \mathbb{N}$ such that $|z_n - z| < \varepsilon/2$ and $|z_n - z'| < \varepsilon/2$ for all $n \ge N$. Then by the triangle inequality,
$$
|z - z'| \le |z - z_N| + |z_N - z'| < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon.
$$
Since this holds for every $\varepsilon > 0$, we must have $|z - z'| = 0$, hence $z = z'$. $\blacksquare$

> [!theorem] Theorem: Bolzano–Weierstrass Theorem in $\mathbb{C}$
> Every bounded sequence $(z_n)_{n \in \mathbb{N}}$ in $\mathbb{C}$ has a convergent subsequence.

**Proof:** Write $z_n = x_n + i y_n$ and choose $M > 0$ such that $|z_n| \le M$ for all $n \in \mathbb{N}$. Then $|x_n| \le |z_n| \le M$ for every $n$, so the real sequence $(x_n)$ is bounded. By Chapter 10's Bolzano–Weierstrass Theorem in $\mathbb{R}$, there exists a strictly increasing sequence of indices $(n_k)_{k \in \mathbb{N}}$ such that $(x_{n_k})$ converges to some $x \in \mathbb{R}$.

Now consider the corresponding imaginary subsequence $(y_{n_k})_{k \in \mathbb{N}}$. Because $|y_{n_k}| \le |z_{n_k}| \le M$ for every $k$, this real sequence is also bounded! Applying the real Bolzano–Weierstrass Theorem a second time yields a strictly increasing sequence of indices $(k_j)_{j \in \mathbb{N}}$ such that $(y_{n_{k_j}})_{j \in \mathbb{N}}$ converges to some $y \in \mathbb{R}$. Meanwhile, $(x_{n_{k_j}})_{j \in \mathbb{N}}$ is a subsequence of the convergent sequence $(x_{n_k})$ and therefore still converges to $x$. By the Componentwise Lemma, the subsequence $(z_{n_{k_j}})_{j \in \mathbb{N}}$ converges to $x + iy \in \mathbb{C}$. $\blacksquare$

Notice the delicate two-stage extraction in that proof: we *cannot* pick one convergent subsequence for $(x_n)$ and a separate convergent subsequence for $(y_n)$ independently, because their index sets might not even intersect! Taking a sub-subsequence of the first subsequence guarantees that both real and imaginary parts converge along the *same* index sequence.

With Bolzano–Weierstrass in hand, we now establish the single analytic proposition that drives the proof of the Fundamental Theorem of Algebra. For a subset $D \subseteq \mathbb{C}$, we say that a function $f : D \to \mathbb{C}$ (or $g : D \to \mathbb{R}$) is **continuous** on $D$ if for every $z_0 \in D$ and every sequence $(z_n)$ in $D$ with $z_n \to z_0$, we have $f(z_n) \to f(z_0)$.

> [!theorem] Proposition: Continuity of Polynomials and Minimum Attainment on Closed Disks
> 1. Every polynomial $p(z) = \sum_{k=0}^n a_k z^k \in \mathbb{C}[z]$ is continuous on $\mathbb{C}$, and the real-valued function $z \mapsto |p(z)|$ is continuous on $\mathbb{C}$.
> 2. (**Extreme Value Theorem on Closed Disks**) For every $R > 0$ and every continuous real-valued function $g : \overline{D}(0, R) \to \mathbb{R}$ on the closed disk $\overline{D}(0, R) := \{z \in \mathbb{C} \mid |z| \le R\}$, there exists $z_0 \in \overline{D}(0, R)$ such that
>    $$
>    g(z_0) \le g(z) \qquad \text{for all } z \in \overline{D}(0, R).
>    $$
>    In particular, for every $p \in \mathbb{C}[z]$ and every $R > 0$, the modulus $|p(z)|$ attains a global minimum on $\overline{D}(0, R)$.

**Proof:** For (1), let us first note the algebraic limit laws in $\mathbb{C}$: if $u_n \to u$ and $v_n \to v$ in $\mathbb{C}$, then $u_n + v_n \to u + v$ (by $|(u_n + v_n) - (u + v)| \le |u_n - u| + |v_n - v|$) and $u_n v_n \to uv$. To check the product law, observe that since $v_n \to v$, there is $N_0$ with $|v_n - v| < 1$ for $n \ge N_0$, so $|v_n| \le B := \max(|v_0|, \dots, |v_{N_0 - 1}|, |v| + 1)$ for all $n$; then
$$
|u_n v_n - uv| = |(u_n - u)v_n + u(v_n - v)| \le B|u_n - u| + |u|\,|v_n - v|,
$$
which can be made smaller than any $\varepsilon > 0$ for sufficiently large $n$. Also, by the reverse triangle inequality $\bigl||u_n| - |u|\bigr| \le |u_n - u|$, $u_n \to u$ implies $|u_n| \to |u|$.

Now suppose $z_m \to z$ in $\mathbb{C}$. By induction on $k \in \mathbb{N}$ using the product law, $z_m^k \to z^k$, and scaling by $a_k$ gives $a_k z_m^k \to a_k z^k$. Applying the sum law $n$ times yields $p(z_m) \to p(z)$, so $p$ is continuous on $\mathbb{C}$. Consequently $|p(z_m)| \to |p(z)|$, proving $z \mapsto |p(z)|$ is continuous on $\mathbb{C}$.

For (2), set $S := \{g(z) \mid z \in \overline{D}(0, R)\} \subseteq \mathbb{R}$, which is nonempty because $0 \in \overline{D}(0, R)$. We first check that $S$ is bounded below in $\mathbb{R}$. Suppose for contradiction that it is not: then for every $n \in \mathbb{N}^+$, there exists $z_n \in \overline{D}(0, R)$ such that $g(z_n) < -n$. Since $|z_n| \le R$ for all $n$, the sequence $(z_n)$ is bounded, so by Bolzano–Weierstrass in $\mathbb{C}$ it admits a convergent subsequence $z_{n_k} \to z^* \in \mathbb{C}$. Because $|z_{n_k}| \le R$ for every $k$ and $|z_{n_k}| \to |z^*|$, we have $|z^*| \le R$, so $z^* \in \overline{D}(0, R)$. By continuity of $g$ at $z^*$, $g(z_{n_k}) \to g(z^*)$, which is impossible since $g(z_{n_k}) < -n_k \le -k$ is unbounded below!

Thus $S$ is nonempty and bounded below in $\mathbb{R}$. By the Least Upper Bound property of $\mathbb{R}$ (Chapter 10, applied to $-S$), the infimum $m := \inf S \in \mathbb{R}$ exists. By definition of infimum, for each $n \in \mathbb{N}^+$ there exists $w_n \in \overline{D}(0, R)$ satisfying
$$
m \le g(w_n) < m + \frac{1}{n}.
$$
Since $|w_n| \le R$ for all $n$, Bolzano–Weierstrass yields a convergent subsequence $w_{n_k} \to z_0 \in \mathbb{C}$. Again, $|w_{n_k}| \le R$ implies $|z_0| = \lim_{k \to \infty} |w_{n_k}| \le R$, so $z_0 \in \overline{D}(0, R)$. Finally, by continuity of $g$ at $z_0$ and the Squeeze Theorem applied to $m \le g(w_{n_k}) < m + \frac{1}{n_k}$, we obtain
$$
g(z_0) = \lim_{k \to \infty} g(w_{n_k}) = m = \inf_{z \in \overline{D}(0, R)} g(z),
$$
so $g(z_0) \le g(z)$ for all $z \in \overline{D}(0, R)$. Taking $g(z) = |p(z)|$ gives the final claim. $\blacksquare$

Let us put polar form, roots of unity, and geometry to work in two concrete examples.

> [!example] Example: Fourth Roots of $-4$ and Real Factorization of $z^4 + 4$
> Find all complex solutions to the equation $z^4 + 4 = 0$ in both polar and Cartesian form, and use them to factor $z^4 + 4$ into irreducible quadratic polynomials with real coefficients.

**Solution:** We solve $z^4 = -4$. Writing $w = -4$ in polar form gives $r = |-4| = 4$ and $\theta = \pi$ (since $\cos\pi = -1$ and $\sin\pi = 0$), so $-4 = 4 e^{i\pi}$. Noting that $4^{1/4} = \sqrt{2}$, our $n$-th Roots Theorem gives the four distinct roots
$$
z_k = \sqrt{2} \exp\!\left(i \frac{\pi + 2\pi k}{4}\right), \qquad k = 0, 1, 2, 3.
$$
Evaluating each angle explicitly:
- For $k = 0$: $z_0 = \sqrt{2} e^{i\pi/4} = \sqrt{2}\left(\frac{1}{\sqrt{2}} + \frac{i}{\sqrt{2}}\right) = 1 + i$.
- For $k = 1$: $z_1 = \sqrt{2} e^{i 3\pi/4} = \sqrt{2}\left(-\frac{1}{\sqrt{2}} + \frac{i}{\sqrt{2}}\right) = -1 + i$.
- For $k = 2$: $z_2 = \sqrt{2} e^{i 5\pi/4} = \sqrt{2}\left(-\frac{1}{\sqrt{2}} - \frac{i}{\sqrt{2}}\right) = -1 - i = \overline{z_1}$.
- For $k = 3$: $z_3 = \sqrt{2} e^{i 7\pi/4} = \sqrt{2}\left(\frac{1}{\sqrt{2}} - \frac{i}{\sqrt{2}}\right) = 1 - i = \overline{z_0}$.

Notice that the four roots sit at the vertices of a square of side length $2$ centered at the origin, occurring in two complex conjugate pairs $\{1 \pm i\}$ and $\{-1 \pm i\}$. Grouping each conjugate pair produces real quadratics:
$$
\bigl(z - (1 + i)\bigr)\bigl(z - (1 - i)\bigr) = (z - 1)^2 + 1 = z^2 - 2z + 2,
$$
$$
\bigl(z - (-1 + i)\bigr)\bigl(z - (-1 - i)\bigr) = (z + 1)^2 + 1 = z^2 + 2z + 2.
$$
Multiplying these two factors confirms directly that
$$
(z^2 - 2z + 2)(z^2 + 2z + 2) = (z^2 + 2)^2 - (2z)^2 = z^4 + 4z^2 + 4 - 4z^2 = z^4 + 4.
$$
Both $z^2 - 2z + 2$ and $z^2 + 2z + 2$ have discriminant $(\pm 2)^2 - 4(2) = -4 < 0$, so neither has a real root and hence both are irreducible over $\mathbb{R}$. $\blacksquare$

> [!example] Example: Multiplication as Rotation-Scaling and Trigonometric Cancellation
> 1. Let $w = \rho e^{i\phi} \in \mathbb{C} \setminus \{0\}$ ($\rho > 0, \phi \in \mathbb{R}$). Describe the geometric action of the map $T_w(z) := wz$ on $\mathbb{C} \cong \mathbb{R}^2$, and relate it to the matrix representation from Section 11.1.
> 2. Use the cancellation of $n$-th roots of unity to prove that for every integer $n \ge 2$,
>    $$
>    \sum_{k=0}^{n-1} \cos\!\left(\frac{2\pi k}{n}\right) = 0 \qquad \text{and} \qquad \sum_{k=0}^{n-1} \sin\!\left(\frac{2\pi k}{n}\right) = 0.
>    $$

**Solution:** For (1), write any nonzero $z \in \mathbb{C}$ in polar form as $z = r e^{i\theta}$ ($r > 0$). By the homomorphism law for $e^{i\theta}$,
$$
T_w(z) = wz = (\rho e^{i\phi})(r e^{i\theta}) = (\rho r) e^{i(\theta + \phi)},
$$
while $T_w(0) = 0$. Geometrically, multiplying by $w$ scales every point's distance from the origin by the factor $\rho = |w|$ and rotates it counter-clockwise around the origin by the angle $\phi$. Comparing with Section 11.1's matrix isomorphism $\psi(a + bi) = \begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ and substituting $a = \rho\cos\phi, b = \rho\sin\phi$, we see
$$
\psi(\rho e^{i\phi}) = \rho \begin{pmatrix} \cos\phi & -\sin\phi \\ \sin\phi & \cos\phi \end{pmatrix},
$$
which is precisely the standard $2 \times 2$ counter-clockwise rotation matrix by angle $\phi$ scaled by $\rho$!

For (2), let $n \ge 2$ and $\zeta_n = e^{2\pi i / n}$. By De Moivre's Theorem, $\zeta_n^k = \cos(2\pi k / n) + i\sin(2\pi k / n)$. Substituting this into the identity $\sum_{k=0}^{n-1} \zeta_n^k = 0$ proved above gives
$$
\left(\sum_{k=0}^{n-1} \cos\frac{2\pi k}{n}\right) + i\left(\sum_{k=0}^{n-1} \sin\frac{2\pi k}{n}\right) = 0 = 0 + 0i.
$$
By uniqueness of real and imaginary parts, both real sums must equal $0$. Geometrically, this says that the average (barycenter) of the $n$ vertices of a regular $n$-gon centered at the origin is the origin itself—a fact that takes real effort with purely trigonometric identities, yet drops out in two lines in $\mathbb{C}$! $\blacksquare$

## 11.2 Exercises

### Problem 11.2.1: Purely Algebraic Square Roots in $\mathbb{C}$

> [!abstract] Problem Statement
> Without using trigonometry, polar coordinates, or De Moivre's Theorem, prove directly from the completeness of $\mathbb{R}$ (existence of non-negative real square roots from Chapter 10) that every complex number $w = a + bi \in \mathbb{C}$ ($a, b \in \mathbb{R}$) has a square root $z = x + iy \in \mathbb{C}$ satisfying $z^2 = w$. Derive explicit formulas for $x$ and $y$ in terms of $a$, $b$, and $|w| = \sqrt{a^2 + b^2}$, addressing carefully the cases $b > 0$, $b < 0$, and $b = 0$.

### Problem 11.2.2: Primitive Roots of Unity and Euler's Totient Function

> [!abstract] Problem Statement
> Fix $n \in \mathbb{N}^+$. An $n$-th root of unity $\zeta \in \mu_n$ is called a **primitive $n$-th root of unity** if $\zeta^k \neq 1$ for every $k \in \{1, 2, \dots, n - 1\}$ (equivalently, $\zeta$ generates the cyclic group $\mu_n$).
> 1. Prove that $\zeta_n^k = e^{2\pi i k/n}$ ($0 \le k < n$) is a primitive $n$-th root of unity if and only if $\gcd(k, n) = 1$.
> 2. Deduce that the number of primitive $n$-th roots of unity is precisely $\varphi(n)$, Euler's totient function from Chapter 8.
> 3. By partitioning $\mu_n$ according to the exact multiplicative order of each element (the smallest $d \in \mathbb{N}^+$ with $\zeta^d = 1$), prove Gauss's identity
>    $$
>    \sum_{d \mid n} \varphi(d) = n.
>    $$

### Problem 11.2.3: Classification of Finite Subgroups of $\mathbb{C}^\times$

> [!abstract] Problem Statement
> Let $G$ be any finite subgroup of the multiplicative group $(\mathbb{C}^\times, \cdot)$ with $|G| = n \ge 1$.
> 1. Prove that $G \subseteq S^1$.
> 2. Prove that $z^n = 1$ for every $z \in G$ (you may either use Lagrange's Theorem or consider the product $\prod_{g \in G} g$ multiplied by $z$).
> 3. Deduce that $G = \mu_n$, and hence that every finite multiplicative subgroup of $\mathbb{C}^\times$ is cyclic.

### Problem 11.2.4: Sequential Compactness (Heine–Borel) in $\mathbb{C}$

> [!abstract] Problem Statement
> Call a subset $K \subseteq \mathbb{C}$ **closed** if whenever $(z_n)$ is a sequence in $K$ converging to $z \in \mathbb{C}$, we have $z \in K$. Call $K$ **bounded** if there exists $R > 0$ such that $K \subseteq \overline{D}(0, R)$. Call $K$ **sequentially compact** if every sequence in $K$ has a subsequence that converges to a limit in $K$.
> 1. Prove that $K \subseteq \mathbb{C}$ is sequentially compact if and only if $K$ is both closed and bounded.
> 2. Deduce that every continuous real-valued function $g : K \to \mathbb{R}$ on a nonempty closed bounded subset $K \subseteq \mathbb{C}$ attains both a global minimum and a global maximum on $K$.

### Problem 11.2.5: The Complex Exponential Series and Functional Equation

> [!abstract] Problem Statement
> For each $z \in \mathbb{C}$ and $N \in \mathbb{N}$, define the partial sum $E_N(z) := \sum_{n=0}^N \frac{z^n}{n!}$.
> 1. Using the Cauchy Completeness Theorem for $\mathbb{C}$, prove that $(E_N(z))_{N \in \mathbb{N}}$ converges in $\mathbb{C}$ for every $z \in \mathbb{C}$. Denote its limit by $\exp(z)$.
> 2. Using the Binomial Theorem, prove that for all $z, w \in \mathbb{C}$ and $N \in \mathbb{N}$,
>    $$
>    \left|E_N(z) E_N(w) - E_N(z + w)\right| \le \sum_{k=N+1}^{2N} \frac{(|z| + |w|)^k}{k!},
>    $$
>    and deduce that $\exp(z + w) = \exp(z)\exp(w)$ for all $z, w \in \mathbb{C}$.
> 3. Deduce that $\exp(z) \neq 0$ for all $z \in \mathbb{C}$ and that $|\exp(i\theta)| = 1$ for all $\theta \in \mathbb{R}$.

### Problem 11.2.6: Equivalence of Sequential and $\varepsilon$-$\delta$ Continuity in $\mathbb{C}$

> [!abstract] Problem Statement
> Let $D \subseteq \mathbb{C}$, let $z_0 \in D$, and let $f : D \to \mathbb{C}$ be a function. Prove that $f$ is sequentially continuous at $z_0$ (for every sequence $(z_n)$ in $D$ with $z_n \to z_0$, we have $f(z_n) \to f(z_0)$) if and only if for every $\varepsilon > 0$ there exists $\delta > 0$ such that for all $z \in D$,
> $$
> |z - z_0| < \delta \implies |f(z) - f(z_0)| < \varepsilon.
> $$

---

# 11.3 The Fundamental Theorem of Algebra

We constructed $\mathbb{C}$ with a very modest objective: to solve *one* stubborn quadratic equation, $x^2 + 1 = 0$. One might reasonably expect that solving $x^2 + 1 = 0$ would only be the beginning of an endless chase—perhaps $x^4 + 2x^2 + 7 = 0$ or $x^5 - ix + 1 = 0$ would force us to invent yet more exotic numbers, adjoin them, and climb an infinite ladder of larger and larger fields!

Miraculously, the chase ends right here. Adjoining the single root $i$ to $\mathbb{R}$ solves **every** non-constant polynomial equation over $\mathbb{C}$, of *any* degree, with *any* complex coefficients! This astonishing fact is the **Fundamental Theorem of Algebra**, first proved completely by Carl Friedrich Gauss in his 1799 doctoral dissertation (and later distilled into a breathtakingly direct minimum-modulus argument built on ideas of Jean le Rond d'Alembert and Jean-Robert Argand).

> [!theorem] Theorem: The Fundamental Theorem of Algebra
> Every non-constant polynomial
> $$
> p(z) = a_n z^n + a_{n-1} z^{n-1} + \dots + a_1 z + a_0 \in \mathbb{C}[z] \qquad (n \ge 1, \, a_n \neq 0)
> $$
> has at least one root $z_0 \in \mathbb{C}$, i.e., $p(z_0) = 0$.

## Strategy of the d'Alembert–Argand Proof

How on earth do you prove that a completely arbitrary degree-$n$ polynomial $p(z)$ hits $0$ somewhere in $\mathbb{C}$, without having any algebraic formula for its roots? (Indeed, by the Abel–Ruffini Theorem, no general radical formula even exists once $n \ge 5$!)

Think geometrically about the non-negative surface $z \mapsto |p(z)|$ hovering over the complex plane. Finding a root of $p$ is identical to finding a point $z_0$ where $|p(z_0)| = 0$. The d'Alembert–Argand proof establishes this in three crystal-clear steps:
1. **Coercivity (Growth at Infinity):** Far from the origin, the leading term $a_n z^n$ swamps all lower-degree terms, forcing $|p(z)|$ to blow up to $+\infty$ as $|z| \to \infty$. Hence outside some sufficiently large disk $\overline{D}(0, R)$, $|p(z)|$ is strictly larger than $|p(0)|$.
2. **Global Minimum Attainment:** By Section 11.2's Extreme Value Theorem on $\overline{D}(0, R)$, $|p(z)|$ attains a minimum on $\overline{D}(0, R)$ at some $z_0$, which Step 1 promotes to a *global* minimum of $|p(z)|$ over all of $\mathbb{C}$.
3. **Local Perturbation (d'Alembert's Lemma):** If $|p(z_0)|$ were strictly positive, we could nudge $z_0$ slightly in a carefully chosen complex direction—extracted using an $n$-th root from Section 11.2!—to make $|p(z)|$ strictly smaller than $|p(z_0)|$. That contradicts global minimality, forcing $p(z_0) = 0$!

Let us prove Step 1 and Step 3 as standalone lemmas, checking every inequality with complete rigor.

> [!theorem] Lemma: Coercivity (Growth at Infinity)
> Let $p(z) = \sum_{j=0}^n a_j z^j \in \mathbb{C}[z]$ with $n \ge 1$ and $a_n \neq 0$. For every real $M > 0$, there exists $R > 0$ such that
> $$
> |p(z)| > M \qquad \text{whenever } |z| > R.
> $$

**Proof:** For every $z \neq 0$, factor out the leading term $a_n z^n$:
$$
p(z) = a_n z^n \left(1 + \sum_{j=0}^{n-1} \frac{a_j}{a_n z^{n-j}}\right).
$$
Define the non-negative constant $A := \sum_{j=0}^{n-1} \frac{|a_j|}{|a_n|} \ge 0$. Whenever $|z| \ge 1$, each exponent $n - j$ satisfies $n - j \ge 1$, so $|z|^{-(n-j)} \le |z|^{-1}$. By the triangle inequality,
$$
\left|\sum_{j=0}^{n-1} \frac{a_j}{a_n z^{n-j}}\right| \le \sum_{j=0}^{n-1} \frac{|a_j|}{|a_n| \, |z|^{n-j}} \le \frac{1}{|z|} \sum_{j=0}^{n-1} \frac{|a_j|}{|a_n|} = \frac{A}{|z|}.
$$
In particular, whenever $|z| \ge \max(1, 2A)$, we have $\frac{A}{|z|} \le \frac{1}{2}$, so the reverse triangle inequality gives
$$
|p(z)| = |a_n|\,|z|^n \left|1 + \sum_{j=0}^{n-1} \frac{a_j}{a_n z^{n-j}}\right| \ge |a_n|\,|z|^n \left(1 - \frac{A}{|z|}\right) \ge \frac{|a_n|}{2} |z|^n \ge \frac{|a_n|}{2} |z|,
$$
where the final inequality holds because $|z| \ge 1$ and $n \ge 1$. Now set
$$
R := \max\!\left(1, \, 2A, \, \frac{2M}{|a_n|}\right) > 0.
$$
For every $z \in \mathbb{C}$ with $|z| > R$, we simultaneously have $|z| > 1$, $|z| > 2A$, and $|z| > \frac{2M}{|a_n|}$, whence
$$
|p(z)| \ge \frac{|a_n|}{2} |z| > \frac{|a_n|}{2} \cdot \frac{2M}{|a_n|} = M. \qquad \blacksquare
$$

Next comes the heart of the entire argument—d'Alembert's Local Perturbation Lemma. Pay close attention to how we normalize around $z_0$ and use a $k$-th root in $\mathbb{C}$ to steer the lowest non-constant term straight toward $0$.

> [!theorem] Lemma: d'Alembert's Local Perturbation Lemma
> Let $p(z) \in \mathbb{C}[z]$ be a non-constant polynomial, and let $z_0 \in \mathbb{C}$. If $p(z_0) \neq 0$, then for every $\varepsilon > 0$ there exists $z \in \mathbb{C}$ with $|z - z_0| < \varepsilon$ such that $|p(z)| < |p(z_0)|$.

**Proof:** Re-center the polynomial at $z_0$ and normalize its value at $z_0$ to $1$ by defining
$$
q(w) := \frac{p(z_0 + w)}{p(z_0)}.
$$
Expanding each power $(z_0 + w)^j$ by the Binomial Theorem shows that $q(w)$ is a polynomial in $w$ of the same degree $n = \deg p \ge 1$, with leading coefficient $c_n = a_n / p(z_0) \neq 0$ and constant term $q(0) = p(z_0)/p(z_0) = 1$. Write $q(w) = 1 + \sum_{j=1}^n c_j w^j$. Since $c_n \neq 0$, the set $\{j \in \{1, \dots, n\} \mid c_j \neq 0\}$ is nonempty; let $k$ be its **smallest** element. Then
$$
q(w) = 1 + c_k w^k + \sum_{j=k+1}^n c_j w^j,
$$
where $1 \le k \le n$, $c_k \neq 0$, and the trailing sum is understood to be $0$ if $k = n$.

Because $-1/c_k \in \mathbb{C} \setminus \{0\}$, Section 11.2's $n$-th Roots Theorem guarantees the existence of a complex number $u \in \mathbb{C}$ such that $u^k = -1/c_k$, i.e.,
$$
c_k u^k = -1.
$$
Now let $t$ be a real parameter in the interval $(0, 1]$, and evaluate $q$ along the ray $w = tu$:
$$
\begin{aligned}
q(tu) &= 1 + c_k t^k u^k + \sum_{j=k+1}^n c_j t^j u^j \\
      &= (1 - t^k) + t^{k+1} \sum_{j=k+1}^n c_j t^{j - k - 1} u^j.
\end{aligned}
$$
Define the non-negative constant $B := \sum_{j=k+1}^n |c_j|\,|u|^j \ge 0$ (so $B = 0$ if $k = n$). Since $0 < t \le 1$, we have both $0 < t^k \le 1$ (which ensures $|1 - t^k| = 1 - t^k$) and $t^{j - k - 1} \le 1$ for every $j \ge k + 1$. Applying the triangle inequality gives
$$
|q(tu)| \le |1 - t^k| + t^{k+1} \sum_{j=k+1}^n |c_j| t^{j - k - 1} |u|^j \le (1 - t^k) + B t^{k+1} = 1 - t^k(1 - Bt).
$$
Now fix any real $t$ satisfying
$$
0 < t < \min\!\left(\frac{1}{B + 1}, \, \frac{\varepsilon}{|u| + 1}\right).
$$
Because $B \ge 0$, we have $\frac{1}{B + 1} \le 1$, so $0 < t < 1$ and hence $t^k > 0$. Moreover, $Bt < \frac{B}{B + 1} < 1$, so $1 - Bt > 0$. Consequently $t^k(1 - Bt) > 0$, which yields
$$
|q(tu)| \le 1 - t^k(1 - Bt) < 1.
$$
Setting $z := z_0 + tu$, we have $|z - z_0| = t|u| < \frac{\varepsilon |u|}{|u| + 1} < \varepsilon$, and multiplying $|q(tu)| < 1$ by $|p(z_0)| > 0$ produces
$$
|p(z)| = |p(z_0 + tu)| = |p(z_0)|\,|q(tu)| < |p(z_0)|. \qquad \blacksquare
$$

> [!figure] Figure Placeholder: Figure 11.4 - A Direction of Descent in d'Alembert's Lemma
> *Along $w=tu$ with $c_k u^k=-1$, the leading change takes $1$ to $1-t^k$. For sufficiently small $t>0$, the disk centered there with radius $Bt^{k+1}$ contains $q(tu)$ and lies strictly inside the unit circle.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch11 - The Complex Numbers/fig_11_4_descent_disk/fig_11_4_descent_disk.webp`

Everything is now in place. Watch how the proof of the Fundamental Theorem of Algebra snaps shut in six lines!

**Proof of the Fundamental Theorem of Algebra:** Let $p(z) = \sum_{j=0}^n a_j z^j \in \mathbb{C}[z]$ with $n \ge 1$ and $a_n \neq 0$. Apply the Coercivity Lemma with $M := |p(0)| + 1 > 0$ to obtain $R > 0$ such that
$$
|p(z)| > |p(0)| + 1 > |p(0)| \qquad \text{whenever } |z| > R.
$$
By Section 11.2's Extreme Value Theorem on Closed Disks, the continuous function $z \mapsto |p(z)|$ attains a minimum on $\overline{D}(0, R)$ at some point $z_0 \in \overline{D}(0, R)$:
$$
|p(z_0)| \le |p(z)| \qquad \text{for all } z \in \overline{D}(0, R).
$$
Since $0 \in \overline{D}(0, R)$, we have $|p(z_0)| \le |p(0)|$. For every $z \in \mathbb{C}$ with $|z| > R$, it therefore follows that $|p(z)| > |p(0)| \ge |p(z_0)|$. Hence $z_0$ is a **global minimum** of $|p(z)|$ over all of $\mathbb{C}$:
$$
|p(z_0)| \le |p(z)| \qquad \text{for all } z \in \mathbb{C}.
$$
If $p(z_0)$ were nonzero, then d'Alembert's Local Perturbation Lemma would produce a complex number $z \in \mathbb{C}$ satisfying $|p(z)| < |p(z_0)|$, contradicting the global minimality of $|p(z_0)|$. Therefore $p(z_0) = 0$. $\blacksquare$

## Complete Factorization over $\mathbb{C}$ and $\mathbb{R}$

Having guaranteed *one* root for every non-constant complex polynomial, we immediately obtain complete linear factorization over $\mathbb{C}$—and a full classification of all irreducible polynomials over $\mathbb{R}$. First, let us prove the elementary Root-Factor Lemma in three lines using the geometric-sum identity.

> [!theorem] Lemma: Root-Factor Lemma
> Let $F$ be a field, let $p(z) = \sum_{k=0}^n a_k z^k \in F[z]$ be a polynomial of degree $n \ge 1$, and suppose $r \in F$ satisfies $p(r) = 0$. Then there exists $g(z) \in F[z]$ of degree $n - 1$ with the same leading coefficient $a_n$ such that
> $$
> p(z) = (z - r) g(z).
> $$

**Proof:** Since $p(r) = 0$, we subtract $p(r)$ from $p(z)$ and apply the identity $z^k - r^k = (z - r)\sum_{j=0}^{k-1} z^{k-1-j} r^j$ for each $k \ge 1$:
$$
p(z) = p(z) - p(r) = \sum_{k=1}^n a_k (z^k - r^k) = (z - r) \underbrace{\sum_{k=1}^n a_k \left(\sum_{j=0}^{k-1} z^{k-1-j} r^j\right)}_{g(z)}.
$$
Clearly $g(z) \in F[z]$, and its highest-degree term arises uniquely from $k = n, j = 0$, namely $a_n z^{n-1} \neq 0$, so $\deg g = n - 1$ with leading coefficient $a_n$. $\blacksquare$

> [!theorem] Corollary: Complete Linear Factorization over $\mathbb{C}$
> Every polynomial $p(z) = a_n z^n + \dots + a_0 \in \mathbb{C}[z]$ of degree $n \ge 1$ ($a_n \neq 0$) factors as
> $$
> p(z) = a_n (z - r_1)(z - r_2)\cdots(z - r_n)
> $$
> for complex numbers $r_1, \dots, r_n \in \mathbb{C}$, uniquely determined up to permutation.

**Proof:** We prove existence by induction on $n \ge 1$. For $n = 1$, $p(z) = a_1 z + a_0 = a_1\bigl(z - (-a_0/a_1)\bigr)$ directly. Assume the factorization holds for all complex polynomials of degree $n - 1 \ge 1$, and let $\deg p = n$. By the Fundamental Theorem of Algebra, $p$ has a root $r_1 \in \mathbb{C}$. By the Root-Factor Lemma, $p(z) = (z - r_1) g(z)$, where $g \in \mathbb{C}[z]$ has degree $n - 1$ and leading coefficient $a_n$. Applying the induction hypothesis to $g$ yields $g(z) = a_n (z - r_2)\cdots(z - r_n)$, hence $p(z) = a_n (z - r_1)(z - r_2)\cdots(z - r_n)$.

For uniqueness up to permutation, we again induct on $n \ge 1$. Suppose
$$
a_n \prod_{j=1}^n (z - r_j) = a_n \prod_{j=1}^n (z - s_j)
$$
in $\mathbb{C}[z]$. Evaluating both sides at $z = r_1$ gives $0 = a_n \prod_{j=1}^n (r_1 - s_j)$. Since $\mathbb{C}$ is a field and $a_n \neq 0$, at least one factor vanishes, so $r_1 = s_m$ for some $m \in \{1, \dots, n\}$. If $n = 1$, we are done. If $n \ge 2$, recall that $\mathbb{C}[z]$ is an integral domain (the product of two nonzero polynomials has degree equal to the sum of their degrees, hence is nonzero). Rearranging gives
$$
(z - r_1) \left(a_n \prod_{j=2}^n (z - r_j) - a_n \prod_{\substack{1 \le j \le n \\ j \neq m}} (z - s_j)\right) = 0,
$$
and since $z - r_1 \neq 0$, canceling $z - r_1$ yields $a_n \prod_{j=2}^n (z - r_j) = a_n \prod_{j \neq m} (z - s_j)$. By the induction hypothesis, $(r_2, \dots, r_n)$ is a permutation of $(s_1, \dots, \widehat{s_m}, \dots, s_n)$, so $(r_1, \dots, r_n)$ is a permutation of $(s_1, \dots, s_n)$. $\blacksquare$

In abstract algebra, a field $F$ in which every non-constant polynomial in $F[z]$ has a root in $F$ (equivalently, splits completely into linear factors) is called **algebraically closed**. The Fundamental Theorem of Algebra states that $\mathbb{C}$ is algebraically closed.

Combining this with conjugate root pairs (Example 11.1.2) reveals the complete factorization structure of real polynomials!

> [!theorem] Corollary: Irreducible Factorization over $\mathbb{R}$ and Odd-Degree Roots
> 1. Every non-constant real polynomial $p(x) = a_n x^n + \dots + a_0 \in \mathbb{R}[x]$ ($a_n \neq 0$) factors over $\mathbb{R}$ as
>    $$
>    p(x) = a_n \prod_{j=1}^s (x - \alpha_j) \prod_{k=1}^t (x^2 + b_k x + c_k),
>    $$
>    where $s, t \in \mathbb{N}$ satisfy $s + 2t = n$, all $\alpha_j, b_k, c_k \in \mathbb{R}$, and $b_k^2 - 4c_k < 0$ for each $k$ (so each quadratic factor is irreducible over $\mathbb{R}$). In particular, the only irreducible polynomials in $\mathbb{R}[x]$ are linear polynomials and quadratics with negative discriminant.
> 2. Every real polynomial of odd degree has at least one real root.

**Proof:** For (1), we proceed by strong induction on $n = \deg p \ge 1$. If $n = 1$, then $p(x) = a_1(x - \alpha_1)$ with $\alpha_1 = -a_0/a_1 \in \mathbb{R}$ ($s = 1, t = 0$). Now assume $n \ge 2$ and the claim holds for all non-constant real polynomials of degree strictly less than $n$.

- **Case 1:** $p$ has a real root $\alpha \in \mathbb{R}$. By the Root-Factor Lemma applied over $F = \mathbb{R}$, $p(x) = (x - \alpha) g(x)$ where $g \in \mathbb{R}[x]$ has degree $n - 1 \ge 1$ and leading coefficient $a_n$. Applying the induction hypothesis to $g$ gives the desired factorization of $p$.
- **Case 2:** $p$ has no real root. Viewing $p$ inside $\mathbb{C}[z]$, the Fundamental Theorem of Algebra provides a root $z_0 \in \mathbb{C}$, which must satisfy $z_0 \notin \mathbb{R}$, so $\bar{z}_0 \neq z_0$. By Example 11.1.2, $\bar{z}_0$ is also a root of $p$. Factoring in $\mathbb{C}[z]$ via the Root-Factor Lemma gives $p(z) = (z - z_0) h(z)$. Evaluating at $\bar{z}_0$ yields $0 = (\bar{z}_0 - z_0) h(\bar{z}_0)$, and since $\bar{z}_0 - z_0 \neq 0$ we get $h(\bar{z}_0) = 0$. Applying the Root-Factor Lemma a second time gives $h(z) = (z - \bar{z}_0) g(z)$ for some $g \in \mathbb{C}[z]$ of degree $n - 2$ with leading coefficient $a_n$, so
  $$
  p(z) = q(z) g(z), \qquad \text{where } q(z) := (z - z_0)(z - \bar{z}_0) = z^2 - 2\mathrm{Re}(z_0) z + |z_0|^2 \in \mathbb{R}[z].
  $$
  We must verify that $g$ actually lies in $\mathbb{R}[z]$! For any polynomial $f(z) = \sum c_j z^j \in \mathbb{C}[z]$, let $\bar{f}(z) := \sum \bar{c}_j z^j$ be the polynomial obtained by conjugating every coefficient. Since conjugation is a field automorphism of $\mathbb{C}$, we have $\overline{q g} = \bar{q}\,\bar{g}$. Because $p$ and $q$ have real coefficients, $\bar{p} = p$ and $\bar{q} = q$, so
  $$
  q(z) g(z) = p(z) = \bar{p}(z) = \bar{q}(z) \bar{g}(z) = q(z) \bar{g}(z).
  $$
  Since $\mathbb{C}[z]$ is an integral domain and $q \neq 0$, canceling $q(z)$ gives $\bar{g}(z) = g(z)$, meaning every coefficient of $g$ is real! By Example 11.1.2, $q(x)$ has discriminant $-4\mathrm{Im}(z_0)^2 < 0$. If $n = 2$, then $g(x) = a_2$ is constant and we are done; if $n \ge 3$, then $\deg g = n - 2 \ge 1$ and the strong induction hypothesis applies to $g$.

For (2), if $n = \deg p$ is odd, then $s = n - 2t$ must be odd, so $s \ge 1$. Hence $\alpha_1 \in \mathbb{R}$ is a real root of $p$. $\blacksquare$

> [!note] Why the "Fundamental Theorem of Algebra" Is Not Purely Algebraic
> Pause and look back at our proof: we invoked **completeness of $\mathbb{R}$** twice—once via real $n$-th roots and the unit circle in Section 11.2, and once via Bolzano–Weierstrass to guarantee the minimum of $|p(z)|$ on $\overline{D}(0, R)$. Was this analytic machinery merely a convenience, or is it fundamentally unavoidable?
>
> It is genuinely unavoidable! Consider the subfield $\mathbb{Q}(i) := \{a + bi \mid a, b \in \mathbb{Q}\} \subset \mathbb{C}$. Just like $\mathbb{C}$, it is constructed by adjoining $i$ to an ordered field ($\mathbb{Q}$), and it satisfies every single field axiom. Yet the polynomial $x^2 - 2 \in \mathbb{Q}(i)[x]$ has **no** root in $\mathbb{Q}(i)$: if $(a + bi)^2 = 2$ with $a, b \in \mathbb{Q}$, then $a^2 - b^2 = 2$ and $2ab = 0$; $b = 0$ gives $a^2 = 2$ (impossible in $\mathbb{Q}$), while $a = 0$ gives $-b^2 = 2$ (impossible in $\mathbb{Q}$). Pure algebra alone can never distinguish $\mathbb{R}$ from $\mathbb{Q}$ tightly enough to prove the Fundamental Theorem of Algebra. Even the most algebraic known proofs (using Galois theory and Sylow subgroups) must still borrow two analytic consequences of the completeness of $\mathbb{R}$: that every positive real has a square root, and that every odd-degree real polynomial has a real root.

Let us inspect the gears of d'Alembert's proof and real factorization through two concrete examples.

> [!example] Example: Executing d'Alembert's Local Perturbation Explicitly
> Consider the polynomial $p(z) = z^2 + 1$. Execute d'Alembert's Local Perturbation Lemma explicitly at two non-root points:
> 1. $z_0 = 1$, where $p(1) = 2$;
> 2. $z_0 = 0$, where $p(0) = 1$ (a stationary point where $p'(0) = 0$).
> In each case, find $q(w)$, the leading order $k$, the descent direction $u$, the proof's bound $B$, and verify directly that $|p(z_0 + tu)| < |p(z_0)|$ for all $0 < t < \frac{1}{B + 1}$.

**Solution:**
1. At $z_0 = 1$, we have $p(1) = 2$ and
   $$
   q(w) = \frac{p(1 + w)}{p(1)} = \frac{(1 + w)^2 + 1}{2} = \frac{2 + 2w + w^2}{2} = 1 + w + \frac{1}{2} w^2.
   $$
   Here the smallest positive index with nonzero coefficient is $k = 1$, with $c_1 = 1$ and $c_2 = \frac{1}{2}$. The condition $c_1 u^1 = -1$ gives $u = -1$. Along the ray $w = tu = -t$ ($t > 0$),
   $$
   q(-t) = 1 - t + \frac{1}{2} t^2, \qquad B = |c_2|\,|u|^2 = \frac{1}{2}.
   $$
   The proof's threshold is $\frac{1}{B + 1} = \frac{2}{3}$. For any $t \in (0, 2/3)$, we have $1 - t + \frac{1}{2}t^2 = 1 - t\left(1 - \frac{t}{2}\right) \in (0, 1)$, so $|p(1 - t)| = 2|q(-t)| < 2 = |p(1)|$. (For instance, at $t = \frac{1}{2}$, $z = \frac{1}{2}$ gives $|p(1/2)| = \frac{5}{4} < 2$.)

2. At $z_0 = 0$, we have $p(0) = 1$ and
   $$
   q(w) = \frac{p(0 + w)}{p(0)} = 1 + w^2.
   $$
   Notice what happened: the linear term vanished ($c_1 = 0$)! Moving in the real directions $w = \pm t$ only *increases* $|p(w)| = 1 + t^2 > 1$, which is why a real-variable gradient search gets trapped at $z_0 = 0$. In $\mathbb{C}$, however, the lowest non-constant index is $k = 2$ with $c_2 = 1$, so we solve $c_2 u^2 = -1 \implies u^2 = -1$, giving $u = i$ (or $u = -i$). Here $k = n = 2$, so the tail is empty ($B = 0$) and $\frac{1}{B + 1} = 1$. For every $t \in (0, 1)$,
   $$
   q(ti) = 1 + (ti)^2 = 1 - t^2 \in (0, 1),
   $$
   so $|p(ti)| = 1 - t^2 < 1 = |p(0)|$. Escaping along the imaginary axis drops $|p(z)|$ straight down to the root $i$ at $t = 1$! $\blacksquare$

> [!example] Example: Complete Factorization of $x^4 + 1$ and $x^6 + 1$ over $\mathbb{C}$ and $\mathbb{R}$
> Factor both $x^4 + 1$ and $x^6 + 1$ completely into linear factors over $\mathbb{C}$, and into irreducible factors over $\mathbb{R}$.

**Solution:**
1. For $x^4 + 1 = 0$, we solve $x^4 = -1 = e^{i\pi}$. By Section 11.2's $n$-th Roots Theorem, the four distinct roots are
   $$
   r_k = e^{i(\pi + 2\pi k)/4}, \qquad k = 0, 1, 2, 3,
   $$
   namely $e^{i\pi/4}$, $e^{i3\pi/4}$, $e^{i5\pi/4} = e^{-i3\pi/4} = \overline{r_1}$, and $e^{i7\pi/4} = e^{-i\pi/4} = \overline{r_0}$. Over $\mathbb{C}$,
   $$
   x^4 + 1 = (x - e^{i\pi/4})(x - e^{-i\pi/4})(x - e^{i3\pi/4})(x - e^{-i3\pi/4}).
   $$
   Using $(x - e^{i\theta})(x - e^{-i\theta}) = x^2 - (2\cos\theta)x + 1$, with $\cos(\pi/4) = \frac{\sqrt{2}}{2}$ and $\cos(3\pi/4) = -\frac{\sqrt{2}}{2}$, we obtain the irreducible factorization over $\mathbb{R}$:
   $$
   x^4 + 1 = \bigl(x^2 - \sqrt{2}x + 1\bigr)\bigl(x^2 + \sqrt{2}x + 1\bigr),
   $$
   where both quadratics have discriminant $(\pm\sqrt{2})^2 - 4 = -2 < 0$.

2. For $x^6 + 1 = 0$, solving $x^6 = -1 = e^{i\pi}$ yields the six roots $s_k = e^{i(\pi + 2\pi k)/6}$ ($k = 0, \dots, 5$), which pair into three conjugate pairs:
   $$
   \bigl\{e^{\pm i\pi/6}\bigr\}, \qquad \bigl\{e^{\pm i\pi/2}\bigr\} = \{\pm i\}, \qquad \bigl\{e^{\pm i 5\pi/6}\bigr\}.
   $$
   Thus over $\mathbb{C}$,
   $$
   x^6 + 1 = (x - i)(x + i)(x - e^{i\pi/6})(x - e^{-i\pi/6})(x - e^{i5\pi/6})(x - e^{-i5\pi/6}).
   $$
   Noting $\cos(\pi/6) = \frac{\sqrt{3}}{2}$ and $\cos(5\pi/6) = -\frac{\sqrt{3}}{2}$, multiplying each conjugate pair gives the irreducible real factorization
   $$
   x^6 + 1 = (x^2 + 1)\bigl(x^2 - \sqrt{3}x + 1\bigr)\bigl(x^2 + \sqrt{3}x + 1\bigr),
   $$
   whose three quadratics have discriminants $-4$, $-1$, and $-1$ respectively. (Expanding confirms $(x^2 + 1)\bigl((x^2 + 1)^2 - 3x^2\bigr) = (x^2 + 1)(x^4 - x^2 + 1) = x^6 + 1$.) $\blacksquare$

## 11.3 Exercises

### Problem 11.3.1: Euclidean Division, Factor Theorem, and Root Bounds in $F[z]$

> [!abstract] Problem Statement
> Let $F$ be an arbitrary field.
> 1. Prove the **Polynomial Division Algorithm**: for any $f, g \in F[z]$ with $g \neq 0$, there exist unique polynomials $q, r \in F[z]$ such that $f = gq + r$ and either $r = 0$ or $\deg r < \deg g$.
> 2. Deduce the **Remainder Theorem** (the remainder of $f(z)$ upon division by $z - a$ is $f(a)$) and the **Factor Theorem** ($z - a$ divides $f(z)$ in $F[z]$ if and only if $f(a) = 0$).
> 3. Prove that every nonzero polynomial $f \in F[z]$ of degree $n$ has at most $n$ distinct roots in $F$.
> 4. Show by an explicit example that this root bound fails over the commutative ring $\mathbb{Z}/8\mathbb{Z}$, and explain which hypothesis of part (3) breaks down.

### Problem 11.3.2: Vieta's Formulas and Necessary Conditions for All-Real Roots

> [!abstract] Problem Statement
> Let $p(z) = z^n + a_{n-1}z^{n-1} + \dots + a_1 z + a_0 \in \mathbb{C}[z]$ ($n \ge 2$) have complex roots $r_1, \dots, r_n$ counted with multiplicity, so $p(z) = \prod_{j=1}^n (z - r_j)$.
> 1. Prove **Vieta's Formulas**: for every $k \in \{1, \dots, n\}$,
>    $$
>    a_{n-k} = (-1)^k \sum_{1 \le j_1 < j_2 < \dots < j_k \le n} r_{j_1} r_{j_2} \cdots r_{j_k}.
>    $$
> 2. Deduce that $\sum_{j=1}^n r_j^2 = a_{n-1}^2 - 2 a_{n-2}$.
> 3. Prove that if $p \in \mathbb{R}[z]$ has all $n$ roots in $\mathbb{R}$, then $(n - 1)a_{n-1}^2 \ge 2n a_{n-2}$.

### Problem 11.3.3: The Gauss–Lucas Theorem

> [!abstract] Problem Statement
> For a polynomial $p(z) = \sum_{k=0}^n a_k z^k \in \mathbb{C}[z]$ of degree $n \ge 2$, define its **formal derivative** by $p'(z) := \sum_{k=1}^n k a_k z^{k-1}$.
> 1. Writing $p(z) = a_n \prod_{j=1}^n (z - r_j)$, prove the logarithmic derivative identity
>    $$
>    \frac{p'(z)}{p(z)} = \sum_{j=1}^n \frac{1}{z - r_j} \qquad \text{whenever } p(z) \neq 0.
>    $$
> 2. Prove the **Gauss–Lucas Theorem**: every root $w \in \mathbb{C}$ of $p'(z)$ lies in the convex hull of the roots of $p(z)$, meaning there exist real numbers $\lambda_1, \dots, \lambda_n \ge 0$ with $\sum_{j=1}^n \lambda_j = 1$ such that
>    $$
>    w = \sum_{j=1}^n \lambda_j r_j.
>    $$

### Problem 11.3.4: Every Algebraically Closed Field Is Infinite

> [!abstract] Problem Statement
> Prove that no finite field $F$ can be algebraically closed (i.e., for every finite field $F$, there exists a non-constant polynomial $p \in F[z]$ having no root in $F$).

### Problem 11.3.5: The Maximum Modulus Principle for Polynomials

> [!abstract] Problem Statement
> Let $p(z) \in \mathbb{C}[z]$ be a non-constant polynomial and let $R > 0$.
> 1. Prove that $|p(z)|$ cannot attain a local maximum at any point $z_0 \in \mathbb{C}$ (that is, for every $z_0 \in \mathbb{C}$ and every $\varepsilon > 0$, there exists $z \in \mathbb{C}$ with $|z - z_0| < \varepsilon$ and $|p(z)| > |p(z_0)|$).
> 2. Deduce that $\max_{|z| \le R} |p(z)|$ is attained exclusively on the boundary circle $\{z \in \mathbb{C} \mid |z| = R\}$.

### Problem 11.3.6: Non-Closure of $\mathbb{Q}(i)$ and Quadratic Field Extensions

> [!abstract] Problem Statement
> Let $\mathbb{Q}(i) := \{a + bi \in \mathbb{C} \mid a, b \in \mathbb{Q}\}$.
> 1. Prove that $\mathbb{Q}(i)$ is a countable subfield of $\mathbb{C}$.
> 2. Prove that neither $x^2 - 2$ nor $x^3 - 2$ has a root in $\mathbb{Q}(i)$.
> 3. More generally, let $K$ be any subfield of $\mathbb{C}$ and let $r \in \mathbb{C} \setminus K$ satisfy a quadratic equation $r^2 + br + c = 0$ with $b, c \in K$. Prove that $K(r) := \{u + vr \mid u, v \in K\}$ is a subfield of $\mathbb{C}$ containing both $K$ and $r$.

---

# 11.4 Algebraic vs. Transcendental Numbers and Beyond $\mathbb{C}$

By the Fundamental Theorem of Algebra, every polynomial equation with integer (or rational) coefficients finds all of its roots inside $\mathbb{C}$. That immediately prompts the converse question: **does every complex number arise as a root of some integer polynomial?**

Think about all the familiar numbers we encounter across elementary mathematics: every rational $p/q$ solves $qx - p = 0$; $\sqrt{2}$ solves $x^2 - 2 = 0$; $i$ solves $x^2 + 1 = 0$; $\sqrt[5]{7 + \sqrt{3}}$ solves a degree-$10$ integer polynomial. Could *every* real and complex number be captured by integer polynomials? As we are about to prove in two radically different ways—first via Cantor's cardinality revolution from Chapter 6, and then via Joseph Liouville's explicit Diophantine obstruction—the exact opposite is true: integer polynomials capture only a tiny countable dust inside an uncountable ocean of **transcendental** numbers!

## Algebraic Numbers, Degree, and Cantor's Existence Proof

Let us formalize the dichotomy cleanly.

> [!abstract] Definition: Algebraic Numbers, Degree, and Transcendental Numbers
> 1. A complex number $\alpha \in \mathbb{C}$ is called **algebraic** (over $\mathbb{Q}$) if there exists a nonzero polynomial $p(x) \in \mathbb{Z}[x]$ such that $p(\alpha) = 0$. The set of all algebraic numbers in $\mathbb{C}$ is denoted by $\overline{\mathbb{Q}}$.
> 2. The **degree** of an algebraic number $\alpha \in \overline{\mathbb{Q}}$, denoted $\deg(\alpha)$, is the smallest positive integer $n \in \mathbb{N}^+$ for which there exists a nonzero polynomial $p \in \mathbb{Z}[x]$ of degree $n$ with $p(\alpha) = 0$.
> 3. A complex number $\tau \in \mathbb{C} \setminus \overline{\mathbb{Q}}$ is called **transcendental**.

Notice immediately that replacing $\mathbb{Z}[x]$ by $\mathbb{Q}[x]$ changes neither the definition of $\overline{\mathbb{Q}}$ nor the degree $\deg(\alpha)$: every integer polynomial already lies in $\mathbb{Q}[x]$, and conversely, given any nonzero $f(x) = \sum_{k=0}^n \frac{u_k}{v_k} x^k \in \mathbb{Q}[x]$ ($v_k \in \mathbb{Z}^+$), multiplying through by the positive integer $D := \prod_{k=0}^n v_k$ yields a nonzero polynomial $D f(x) \in \mathbb{Z}[x]$ of the exact same degree with the exact same roots.

Notice also what $\deg(\alpha) = 1$ means: $\alpha$ satisfies $a_1 \alpha + a_0 = 0$ with $a_1 \in \mathbb{Z} \setminus \{0\}$ if and only if $\alpha = -a_0/a_1 \in \mathbb{Q}$. Thus the algebraic numbers of degree $1$ are precisely the rational numbers $\mathbb{Q}$, while every irrational algebraic number (such as $\sqrt{2}$, $i$, or $\sqrt[3]{2}$) has degree $n \ge 2$. Before moving to Cantor's countability theorem and Liouville's approximation bound, let us prove one short lemma about polynomials of minimal degree.

> [!theorem] Lemma: No Rational Roots for Minimal-Degree Polynomials
> Suppose $\alpha \in \overline{\mathbb{Q}}$ has degree $n = \deg(\alpha) \ge 2$, and let $f(x) \in \mathbb{Z}[x]$ be a nonzero polynomial of degree $n$ such that $f(\alpha) = 0$. Then $f(r) \neq 0$ for every rational number $r \in \mathbb{Q}$.

**Proof:** Suppose for contradiction that $f(r) = 0$ for some $r \in \mathbb{Q}$. Viewing $f$ inside $\mathbb{Q}[x]$, the Root-Factor Lemma (Section 11.3) gives $f(x) = (x - r) g(x)$ for some nonzero polynomial $g \in \mathbb{Q}[x]$ of degree $n - 1 \ge 1$. Clearing the denominators of the coefficients of $g$ by multiplying by a common denominator $D \in \mathbb{Z}^+$ yields a nonzero polynomial $h(x) := D g(x) \in \mathbb{Z}[x]$ of degree $n - 1$.

Because $\deg(\alpha) = n \ge 2$, we know $\alpha \notin \mathbb{Q}$, so $\alpha - r \neq 0$. Evaluating $f(x) = (x - r) g(x)$ at $x = \alpha$ gives
$$
0 = f(\alpha) = (\alpha - r) g(\alpha),
$$
forcing $g(\alpha) = 0$ and hence $h(\alpha) = D g(\alpha) = 0$. Since $h \in \mathbb{Z}[x]$ is nonzero with $\deg h = n - 1 < n$, this contradicts the minimality of $n = \deg(\alpha)$. $\blacksquare$

Now we unleash Chapter 6's theory of countability on $\overline{\mathbb{Q}}$. Watch how cleanly an explicit **height** function enumerates $\mathbb{Z}[x]$ in finite layers, bypassing even Countable Choice!

> [!theorem] Theorem: Countability of $\overline{\mathbb{Q}}$ and Abundance of Transcendental Numbers (Cantor, 1874)
> 1. The set $\mathbb{Z}[x]$ of all polynomials with integer coefficients is countably infinite.
> 2. The set $\overline{\mathbb{Q}}$ of all algebraic numbers is countably infinite ($|\overline{\mathbb{Q}}| = \aleph_0$).
> 3. Both the real transcendental numbers $\mathbb{R} \setminus \overline{\mathbb{Q}}$ and the complex transcendental numbers $\mathbb{C} \setminus \overline{\mathbb{Q}}$ are uncountable and have cardinality $\mathfrak{c} = 2^{\aleph_0}$.

**Proof:** For (1), assign to each nonzero polynomial $p(x) = \sum_{k=0}^d a_k x^k \in \mathbb{Z}[x]$ ($d = \deg p \ge 0$, $a_d \neq 0$) its **height**
$$
H(p) := d + |a_0| + |a_1| + \dots + |a_d| \in \mathbb{N}^+.
$$
Notice $H(p) \ge |a_d| \ge 1$. For each positive integer $N \in \mathbb{N}^+$, define the layer
$$
F_N := \{p \in \mathbb{Z}[x] \setminus \{0\} \mid H(p) = N\}.
$$
Every $p \in F_N$ satisfies $\deg p \le N$ and $|a_k| \le N$ for each $0 \le k \le \deg p$. Hence there are at most $N + 1$ choices for the degree $d$ and at most $2N + 1$ choices for each of the $d + 1 \le N + 1$ coefficients, so $F_N$ is a **finite** set! Because $\mathbb{Z}[x] = \{0\} \cup \bigcup_{N=1}^\infty F_N$ is a countable union of finite sets (and each $F_N$ can be ordered lexicographically by $(d, a_0, \dots, a_d)$), $\mathbb{Z}[x]$ is countable; since $\mathbb{Z} \subseteq \mathbb{Z}[x]$, it is countably infinite.

For (2), for each nonzero polynomial $p \in \mathbb{Z}[x]$, let $Z(p) := \{z \in \mathbb{C} \mid p(z) = 0\}$. By Corollary 1 of Section 11.3, $p$ has at most $\deg p$ distinct roots in $\mathbb{C}$ (and $0$ roots if $\deg p = 0$), so $Z(p)$ is finite. For each $N \in \mathbb{N}^+$, define
$$
A_N := \bigcup_{p \in F_N} Z(p).
$$
Being a finite union of finite sets, each $A_N$ is finite (and canonically ordered by the lexicographic order on $\mathbb{C} = \mathbb{R} \times \mathbb{R}$). Since every algebraic number is a root of some nonzero $p \in \mathbb{Z}[x]$, we have $\overline{\mathbb{Q}} = \bigcup_{N=1}^\infty A_N$, which is a countable union of finite sets and hence countable. Since $\mathbb{Z} \subseteq \overline{\mathbb{Q}}$, we conclude $|\overline{\mathbb{Q}}| = \aleph_0$.

For (3), we established in Chapter 10 that $|\mathbb{R}| = \mathfrak{c} > \aleph_0$, and by Chapter 6's cardinal arithmetic $|\mathbb{C}| = |\mathbb{R} \times \mathbb{R}| = \mathfrak{c} \cdot \mathfrak{c} = \mathfrak{c}$. Since $\mathbb{R} \cap \overline{\mathbb{Q}} \subseteq \overline{\mathbb{Q}}$ is countably infinite (as $\mathbb{Z} \subseteq \mathbb{R} \cap \overline{\mathbb{Q}}$), we have
$$
\mathbb{R} = (\mathbb{R} \cap \overline{\mathbb{Q}}) \cup (\mathbb{R} \setminus \overline{\mathbb{Q}}).
$$
If $\mathbb{R} \setminus \overline{\mathbb{Q}}$ were countable, then $\mathbb{R}$ would be the union of two countable sets and therefore countable—contradicting $|\mathbb{R}| = \mathfrak{c}$. More sharply, since removing a set of cardinality $\aleph_0$ from a set of cardinality $\mathfrak{c}$ preserves cardinality (Chapter 6), both $|\mathbb{R} \setminus \overline{\mathbb{Q}}| = \mathfrak{c}$ and $|\mathbb{C} \setminus \overline{\mathbb{Q}}| = \mathfrak{c}$. $\blacksquare$

Pause and let the drama of Cantor's 1874 proof sink in! In half a page—without computing a single integral, derivative, or infinite series—Cantor proved that transcendental numbers overwhelmingly dominate the real line and the complex plane. Yet his proof is famously **non-constructive**: it guarantees $\mathfrak{c}$ transcendental numbers without handing us a single concrete specimen!

## Liouville's Approximation Theorem and Explicit Transcendence

How do you actually put your finger on a specific real number and prove that **no** nonzero integer polynomial of *any* degree can ever annihilate it? Thirty years before Cantor, Joseph Liouville (1844) cracked this problem with an astonishingly simple yet profound idea: **irrational algebraic numbers cannot be approximated "too well" by rationals.**

Why? Intuitively, if $f(\alpha) = 0$ for an integer polynomial $f$ of degree $n \ge 2$, then evaluating $f$ at a nearby rational $p/q$ cannot yield $0$ (by our Minimal-Degree Lemma), so clearing the denominator $q^n$ produces a *nonzero integer*—whose absolute value is at least $1$! That forces $|f(p/q)| \ge 1/q^n$, which bounds $|\alpha - p/q|$ away from $0$! Even better, by using the algebraic factorization of $f(\alpha) - f(p/q)$ instead of derivatives, we can prove Liouville's Theorem with **zero calculus**—pure algebra and the triangle inequality alone!

> [!theorem] Theorem: Liouville's Diophantine Approximation Theorem (1844)
> Let $\alpha \in \mathbb{R}$ be an algebraic number of degree $n \ge 2$. Then there exists a constant $C > 0$ (depending only on $\alpha$) such that for all integers $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^+$,
> $$
> \left|\alpha - \frac{p}{q}\right| > \frac{C}{q^n}.
> $$

**Proof:** Let $f(x) = \sum_{k=0}^n a_k x^k \in \mathbb{Z}[x]$ be a nonzero integer polynomial of minimal degree $n = \deg(\alpha) \ge 2$ satisfying $f(\alpha) = 0$ (so $a_n \neq 0$). Let $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^+$ be arbitrary.

By the Minimal-Degree Lemma proved above, $f(p/q) \neq 0$. Multiplying by $q^n$ clears all denominators:
$$
q^n f\!\left(\frac{p}{q}\right) = \sum_{k=0}^n a_k p^k q^{n-k} \in \mathbb{Z}.
$$
Since $f(p/q) \neq 0$ and $q^n \ge 1$, the integer $q^n f(p/q)$ is a **nonzero integer**, so $\left|q^n f(p/q)\right| \ge 1$, which gives the key lower bound
$$
\left|f\!\left(\frac{p}{q}\right)\right| \ge \frac{1}{q^n}.
$$

Now we compare $\left|\alpha - \frac{p}{q}\right|$ against $1$. Set $R := |\alpha| + 1 > 1$, and define the constant
$$
M := \sum_{k=1}^n k |a_k| R^{k-1}.
$$
Note that $M > 0$ because $a_n \neq 0$, $n \ge 2$, and $R > 1$, so the $k = n$ term alone satisfies $n |a_n| R^{n-1} \ge 2 > 0$. Define
$$
C := \min\!\left(\frac{1}{2}, \, \frac{1}{2M}\right) > 0,
$$
which depends solely on $\alpha$ (through $f$ and $|\alpha|$), not on $p$ or $q$. We verify the inequality in two exhaustive cases:

- **Case 1:** $\left|\alpha - \frac{p}{q}\right| \ge 1$. Since $q \ge 1$ implies $q^n \ge 1$, we have
  $$
  \left|\alpha - \frac{p}{q}\right| \ge 1 > \frac{1}{2} \ge C \ge \frac{C}{q^n}.
  $$
- **Case 2:** $\left|\alpha - \frac{p}{q}\right| < 1$. Then by the triangle inequality,
  $$
  \left|\frac{p}{q}\right| \le |\alpha| + \left|\frac{p}{q} - \alpha\right| < |\alpha| + 1 = R,
  $$
  and trivially $|\alpha| < |\alpha| + 1 = R$ as well. Using $f(\alpha) = 0$ and the algebraic identity $x^k - y^k = (x - y)\sum_{j=0}^{k-1} x^j y^{k-1-j}$, we factor
  $$
  -f\!\left(\frac{p}{q}\right) = f(\alpha) - f\!\left(\frac{p}{q}\right) = \left(\alpha - \frac{p}{q}\right) \sum_{k=1}^n a_k \sum_{j=0}^{k-1} \alpha^j \left(\frac{p}{q}\right)^{k-1-j}.
  $$
  Taking absolute values and bounding the double sum using the triangle inequality together with $|\alpha| < R$ and $|p/q| < R$ yields
  $$
  \left|f\!\left(\frac{p}{q}\right)\right| \le \left|\alpha - \frac{p}{q}\right| \sum_{k=1}^n |a_k| \sum_{j=0}^{k-1} R^j R^{k-1-j} = \left|\alpha - \frac{p}{q}\right| \sum_{k=1}^n k |a_k| R^{k-1} = M \left|\alpha - \frac{p}{q}\right|.
  $$
  Combining this upper bound with our lower bound $\left|f(p/q)\right| \ge \frac{1}{q^n}$ gives
  $$
  \left|\alpha - \frac{p}{q}\right| \ge \frac{1}{M q^n} > \frac{1}{2M q^n} \ge \frac{C}{q^n},
  $$
  where the strict inequality holds because $\frac{1}{M q^n} > 0$.

In both cases, $\left|\alpha - \frac{p}{q}\right| > \frac{C}{q^n}$ holds for all $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^+$. $\blacksquare$

Now Liouville's strategy for constructing a transcendental number leaps off the page: build an infinite series of rationals whose digits thin out *so fast* that its partial sums approximate the limit far faster than $C/q^n$ for **every** $n$!

> [!theorem] Corollary: Transcendence of Liouville's Constant
> The real number
> $$
> L := \sum_{k=1}^\infty \frac{1}{10^{k!}} = 0.110001000000000000000001\dots
> $$
> converges in $\mathbb{R}$ and is **transcendental**.

**Proof:** First, the partial sums $S_m := \sum_{k=1}^m 10^{-k!}$ form a strictly increasing sequence in $\mathbb{R}$. Since $k! \ge k$ for all $k \ge 1$, every partial sum satisfies
$$
S_m \le \sum_{k=1}^m \frac{1}{10^k} = \frac{1}{9}\left(1 - \frac{1}{10^m}\right) < \frac{1}{9}.
$$
By the Least Upper Bound property of $\mathbb{R}$ (Chapter 10), $L := \sup\{S_m \mid m \in \mathbb{N}^+\} = \lim_{m \to \infty} S_m \in \mathbb{R}$ exists.

For each $m \in \mathbb{N}^+$, express $S_m$ as a rational number with denominator $q_m := 10^{m!} \in \mathbb{Z}^+$:
$$
\frac{p_m}{q_m} := S_m = \sum_{k=1}^m \frac{1}{10^{k!}}, \qquad \text{where } p_m := \sum_{k=1}^m 10^{m! - k!} \in \mathbb{Z}^+.
$$
Notice that $m! - k! \ge 0$ for $1 \le k \le m$, so $p_m$ is indeed a positive integer. Let us tightly upper-bound the tail error $L - \frac{p_m}{q_m} = \sum_{k=m+1}^\infty 10^{-k!} > 0$. Observe by induction on $k \ge m + 1$ that $k! \ge (m + 1)! + (k - m - 1)$: the base case $k = m + 1$ is equality, and in the inductive step $(k + 1)! = (k + 1)k! \ge 2 k! = k! + k! \ge k! + 1 \ge (m + 1)! + (k - m)$. Therefore, comparing against a geometric series of ratio $1/10$:
$$
0 < L - \frac{p_m}{q_m} = \sum_{k=m+1}^\infty \frac{1}{10^{k!}} \le \frac{1}{10^{(m+1)!}} \sum_{j=0}^\infty \frac{1}{10^j} = \frac{10/9}{10^{(m+1)!}} < \frac{2}{10^{(m+1)!}} = \frac{2}{q_m^{m+1}},
$$
because $q_m^{m+1} = (10^{m!})^{m+1} = 10^{(m+1) \cdot m!} = 10^{(m+1)!}$.

Now suppose for contradiction that $L$ is algebraic of some degree $n \ge 1$.
- If $n = 1$, then $L = a/b \in \mathbb{Q}$ with $a \in \mathbb{Z}$ and $b \in \mathbb{Z}^+$. Since $L - \frac{p_m}{q_m} > 0$, we have $\frac{a}{b} \neq \frac{p_m}{q_m}$, so $|a q_m - b p_m| \ge 1$. Hence
  $$
  \left|L - \frac{p_m}{q_m}\right| = \frac{|a q_m - b p_m|}{b q_m} \ge \frac{1}{b q_m} > \frac{C}{q_m^1}
  $$
  for $C := \frac{1}{2b} > 0$ and all $m \ge 1$.
- If $n \ge 2$, Liouville's Approximation Theorem gives a constant $C > 0$ such that $\left|L - \frac{p_m}{q_m}\right| > \frac{C}{q_m^n}$ for all $m \ge 1$.

In either case ($n \ge 1$), there exists $C > 0$ such that for every $m \in \mathbb{N}^+$,
$$
\frac{C}{q_m^n} < L - \frac{p_m}{q_m} < \frac{2}{q_m^{m+1}},
$$
which rearranges to
$$
C \cdot q_m^{m + 1 - n} < 2 \qquad \text{for all } m \in \mathbb{N}^+.
$$
By the Archimedean property of $\mathbb{R}$, pick an integer $m \ge n$ large enough that $m > \frac{2}{C}$. Since $q_m = 10^{m!} \ge m! \ge m > \frac{2}{C}$ and $m + 1 - n \ge 1$, we obtain
$$
C \cdot q_m^{m + 1 - n} \ge C \cdot q_m > C \cdot \frac{2}{C} = 2,
$$
a contradiction! Therefore $L$ cannot be algebraic of any degree $n \ge 1$; $L$ is transcendental. $\blacksquare$

Liouville's constant $L$ was the very first number ever proved transcendental. Proving that naturally occurring constants of analysis are transcendental required vastly deeper techniques: **Charles Hermite** proved $e$ is transcendental in 1873, and **Ferdinand von Lindemann** proved $\pi$ is transcendental in 1882—immediately settling the 2,000-year-old Greek problem of *squaring the circle* with straightedge and compass (since every compass-and-straightedge constructible length is algebraic of degree a power of $2$). Amazingly, even today some simple combinations such as $e + \pi$ and $e\pi$ remain open problems, though at least one of the two must be transcendental because they are the coefficients of $(x - e)(x - \pi) = x^2 - (e + \pi)x + e\pi$!

> [!figure] Figure Placeholder: Figure 11.5 - Factorial Gaps in Liouville's Constant
> *A strip of decimal digits marks the first four nonzero places of $L$. Truncating after position $m!$ gives a denominator $q_m=10^{m!}$, while the next nonzero digit at $(m+1)!$ explains the bound $0<L-S_m<2/q_m^{m+1}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch11 - The Complex Numbers/fig_11_5_factorial_gaps/fig_11_5_factorial_gaps.webp`

## Structural Epilogue: Beyond $\mathbb{C}$ and the Cayley–Dickson Ladder

Having climbed from $\mathbb{N}$ all the way to $\mathbb{C}$, an irresistible question arises: **what happens if we keep going?** Hamilton obtained $\mathbb{C}$ from $\mathbb{R}$ by doubling the dimension from $1$ to $2$ via ordered pairs $(a, b) \in \mathbb{R} \times \mathbb{R}$. For over a decade, Hamilton tried desperately to build a $3$-dimensional number system of "triples" $(a, b, c) \in \mathbb{R}^3$ with division and a multiplicative norm—and failed repeatedly.

In a flash of insight on October 16, 1843 (famously carved into Brougham Bridge in Dublin), Hamilton realized that dimension $3$ is impossible, whereas dimension **$4$** works—provided one sacrifices **commutativity** of multiplication! This produces **Hamilton's quaternions**
$$
\mathbb{H} := \{a + bi + cj + dk \mid a, b, c, d \in \mathbb{R}\}
$$
governed by the celebrated relations
$$
i^2 = j^2 = k^2 = ijk = -1,
$$
which force the anti-commutative cyclic rules $ij = k = -ji$, $jk = i = -kj$, and $ki = j = -ik$. Equivalently, $\mathbb{H}$ arises by applying a generalized pair construction—the **Cayley–Dickson doubling process**—to $\mathbb{C} \times \mathbb{C}$:
$$
(z_1, w_1) \cdot (z_2, w_2) := (z_1 z_2 - \bar{w}_2 w_1, \, w_2 z_1 + w_1 \bar{z}_2),
$$
where the subtle placement of conjugates preserves multiplicative inverses and the Euclidean norm $|q_1 q_2| = |q_1|\,|q_2|$ (you will explore $\mathbb{H}$ directly in Exercise 11.4.5!).

What if we double once more, applying Cayley–Dickson to $\mathbb{H} \times \mathbb{H}$? In dimension $8$ we obtain the **octonions** $\mathbb{O}$ (discovered independently by John Graves in 1843 and Arthur Cayley in 1845): we still retain multiplicative inverses and a multiplicative norm $|xy| = |x|\,|y|$, at the price of sacrificing **associativity**! Double one final time to dimension $16$ (the **sedenions** $\mathbb{S}$), and even the division property collapses—nonzero sedenions can multiply to $0$!

This progressive erosion of algebraic laws is no accident of Hamilton's construction; two landmark classification theorems prove that no cleverer multiplication table can ever escape it:
- **Frobenius's Theorem (1877):** Up to isomorphism, the *only* finite-dimensional associative division algebras over $\mathbb{R}$ are $\mathbb{R}$ (dimension $1$), $\mathbb{C}$ (dimension $2$), and $\mathbb{H}$ (dimension $4$).
- **Hurwitz's Theorem (1898):** Up to isomorphism, the *only* finite-dimensional normed division algebras over $\mathbb{R}$ (satisfying $|xy| = |x|\,|y|$) are $\mathbb{R}, \mathbb{C}, \mathbb{H}$, and $\mathbb{O}$ (dimensions $1, 2, 4, 8$).

| Algebra | Dimension over $\mathbb{R}$ | Ordered? | Commutative? | Associative? | Division / Multiplicative Norm? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\mathbb{R}$ (Reals) | $1$ | Yes | Yes | Yes | Yes |
| $\mathbb{C}$ (Complexes) | $2$ | **No** | Yes | Yes | Yes |
| $\mathbb{H}$ (Quaternions) | $4$ | No | **No** | Yes | Yes |
| $\mathbb{O}$ (Octonions) | $8$ | No | No | **No** | Yes |
| $\mathbb{S}$ (Sedenions) | $16$ | No | No | No | **No** (zero divisors) |

Look at what Frobenius's Theorem tells us about the tower we have constructed across Chapters 5 through 11:
$$
\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{R} \hookrightarrow \mathbb{C}.
$$
Every single floor of this skyscraper has been erected rigorously inside $\mathsf{ZFC}$ starting from the empty set $\emptyset$ alone—and $\mathbb{C}$ is the unique **commutative** finite-dimensional extension of $\mathbb{R}$ with division! It is both metrically complete and algebraically closed, marking the natural summit of classical number-system foundations.

With the classical universe of numbers now firmly built on set-theoretic bedrock, we are ready in Part V to turn the mirror of formal logic back onto mathematics itself—asking what formal axiomatic systems of arithmetic can and cannot prove, culminating in Gödel's Incompleteness Theorems.

Before turning that page, let us sharpen our mastery of algebraic numbers and Liouville bounds with two worked examples.

> [!example] Example: Minimal Polynomial and Degree of $\sqrt{2} + \sqrt{3}$
> Prove that $\alpha := \sqrt{2} + \sqrt{3} \in \mathbb{R}$ is an algebraic number of degree $4$, and find a monic integer polynomial of degree $4$ with $\alpha$ as a root.

**Solution:** First we find an integer polynomial annihilating $\alpha$. Squaring $\alpha = \sqrt{2} + \sqrt{3}$ gives $\alpha^2 = 5 + 2\sqrt{6}$, so $\alpha^2 - 5 = 2\sqrt{6}$. Squaring a second time eliminates the radical:
$$
(\alpha^2 - 5)^2 = 24 \implies \alpha^4 - 10\alpha^2 + 1 = 0.
$$
Thus $\alpha$ is a root of $p(x) := x^4 - 10x^2 + 1 \in \mathbb{Z}[x]$, which proves $\alpha \in \overline{\mathbb{Q}}$ and $\deg(\alpha) \le 4$.

To prove $\deg(\alpha) = 4$, we show that $p(x)$ is **irreducible** over $\mathbb{Q}$ (i.e., has no factor of degree $1$, $2$, or $3$ in $\mathbb{Q}[x]$). Why does irreducibility of $p$ over $\mathbb{Q}$ force $\deg(\alpha) = 4$? Suppose $m(x) \in \mathbb{Q}[x]$ is a nonzero polynomial of minimal degree $d = \deg(\alpha)$ with $m(\alpha) = 0$. Dividing $p(x)$ by $m(x)$ in $\mathbb{Q}[x]$ gives $p(x) = m(x) q(x) + r(x)$ with $r = 0$ or $\deg r < d$. Evaluating at $\alpha$ gives $r(\alpha) = p(\alpha) - m(\alpha) q(\alpha) = 0$. By minimality of $d$, we must have $r = 0$, so $m(x)$ divides $p(x)$ in $\mathbb{Q}[x]$! If $p$ has no nontrivial factor in $\mathbb{Q}[x]$, this forces $d = \deg m = \deg p = 4$.

Let us verify that $p(x)$ has no factor of degree $1$ or $2$ in $\mathbb{Q}[x]$ (which automatically rules out degree $3$, since the complementary factor would have degree $1$). Substituting $x = \pm\sqrt{2} \pm \sqrt{3}$ shows that the four distinct roots of $p(x)$ in $\mathbb{C}$ are
$$
r_1 = \sqrt{2} + \sqrt{3}, \qquad r_2 = \sqrt{2} - \sqrt{3}, \qquad r_3 = -\sqrt{2} + \sqrt{3}, \qquad r_4 = -\sqrt{2} - \sqrt{3}.
$$
1. **No linear factor in $\mathbb{Q}[x]$:** None of $r_1, r_2, r_3, r_4$ is rational. Indeed, if $\pm\sqrt{2} \pm \sqrt{3} = q \in \mathbb{Q}$, then squaring gives $5 \pm 2\sqrt{6} = q^2$, whence $\sqrt{6} = \pm\frac{q^2 - 5}{2} \in \mathbb{Q}$. Writing $\sqrt{6} = a/b$ with $a, b \in \mathbb{Z}^+$ gives $a^2 = 6 b^2$, which is impossible by Unique Prime Factorization (Chapter 8), since the prime $2$ divides $a^2$ an even number of times and $6b^2$ an odd number of times.
2. **No quadratic factor in $\mathbb{Q}[x]$:** Suppose $p(x) = g(x) h(x)$ with monic quadratics $g, h \in \mathbb{Q}[x]$. One of $g, h$—say $g$—has $r_1$ as a root, so $g(x) = (x - r_1)(x - r_j) = x^2 - (r_1 + r_j)x + r_1 r_j$ for some $j \in \{2, 3, 4\}$. For $g$ to lie in $\mathbb{Q}[x]$, *both* $r_1 + r_j$ and $r_1 r_j$ must be rational. We check all three cases:
   - $j = 2$: $r_1 + r_2 = 2\sqrt{2} \notin \mathbb{Q}$.
   - $j = 3$: $r_1 + r_3 = 2\sqrt{3} \notin \mathbb{Q}$.
   - $j = 4$: $r_1 + r_4 = 0 \in \mathbb{Q}$, but $r_1 r_4 = -(\sqrt{2} + \sqrt{3})^2 = -5 - 2\sqrt{6} \notin \mathbb{Q}$.

Every case fails! Hence $p(x) = x^4 - 10x^2 + 1$ is irreducible over $\mathbb{Q}$, and $\deg(\sqrt{2} + \sqrt{3}) = 4$. $\blacksquare$

> [!example] Example: Explicit Liouville Bound for $\sqrt{2}$
> Prove directly that for every $p \in \mathbb{Z}$ and every $q \in \mathbb{Z}^+$,
> $$
> \left|\sqrt{2} - \frac{p}{q}\right| > \frac{1}{4 q^2}.
> $$
> Discuss briefly why the exponent $2$ in the denominator cannot be lowered.

**Solution:** Note first that $\sqrt{2}$ is algebraic of degree $2$ with minimal polynomial $f(x) = x^2 - 2$. For any $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^+$, because $\sqrt{2} \notin \mathbb{Q}$ we have $p^2 \neq 2q^2$, so the integer $2q^2 - p^2$ is nonzero and therefore $|2q^2 - p^2| \ge 1$.

We split into the same two cases as in Liouville's Theorem:
- **Case 1:** $\left|\sqrt{2} - \frac{p}{q}\right| \ge 1$. Then since $q \ge 1$, we immediately have
  $$
  \left|\sqrt{2} - \frac{p}{q}\right| \ge 1 > \frac{1}{4} \ge \frac{1}{4 q^2}.
  $$
- **Case 2:** $\left|\sqrt{2} - \frac{p}{q}\right| < 1$. Observe that $\left(\frac{3}{2}\right)^2 = \frac{9}{4} > 2$, so $\sqrt{2} < \frac{3}{2}$. Using the triangle inequality,
  $$
  \left|\sqrt{2} + \frac{p}{q}\right| = \left|2\sqrt{2} + \left(\frac{p}{q} - \sqrt{2}\right)\right| \le 2\sqrt{2} + \left|\frac{p}{q} - \sqrt{2}\right| < 2\left(\frac{3}{2}\right) + 1 = 4.
  $$
  Factoring $2 - (p/q)^2 = (\sqrt{2} - p/q)(\sqrt{2} + p/q)$ therefore gives
  $$
  \left|\sqrt{2} - \frac{p}{q}\right| = \frac{\left|2 - (p/q)^2\right|}{\left|\sqrt{2} + p/q\right|} = \frac{|2q^2 - p^2|}{q^2 \left|\sqrt{2} + p/q\right|} > \frac{1}{4 q^2}.
  $$

Why can the exponent $2$ not be improved? Consider the sequence of solutions to Pell's equation $p_k^2 - 2q_k^2 = (-1)^k$ generated by $(p_1, q_1) = (1, 1)$ and $p_{k+1} + q_{k+1}\sqrt{2} = (1 + \sqrt{2})^{k+1}$ (giving $3/2, 7/5, 17/12, 41/29, \dots$). For every such pair,
$$
\left|\sqrt{2} - \frac{p_k}{q_k}\right| = \frac{|2q_k^2 - p_k^2|}{q_k^2 (\sqrt{2} + p_k/q_k)} = \frac{1}{q_k^2 (\sqrt{2} + p_k/q_k)} \sim \frac{1}{2\sqrt{2}\, q_k^2},
$$
showing that rational approximations to $\sqrt{2}$ genuinely achieve order $1/q^2$ infinitely often! (For algebraic numbers of degree $n \ge 3$, however, Klaus Roth proved in 1955—winning the Fields Medal—that the exponent $n$ in Liouville's Theorem can actually be sharpened all the way down to $2 + \varepsilon$ for every $\varepsilon > 0$!) $\blacksquare$

## 11.4 Exercises

### Problem 11.4.1: The Field $\overline{\mathbb{Q}}$ Is Algebraically Closed

> [!abstract] Problem Statement
> Use finite-dimensional vector spaces over $\mathbb{Q}$ (from linear algebra) to establish the field and closure structure of the algebraic numbers $\overline{\mathbb{Q}} \subseteq \mathbb{C}$.
> 1. For any $\alpha \in \mathbb{C}$, let $\mathbb{Q}[\alpha] := \{p(\alpha) \mid p \in \mathbb{Q}[x]\}$. Prove that $\alpha \in \overline{\mathbb{Q}}$ if and only if $\mathbb{Q}[\alpha]$ is a finite-dimensional $\mathbb{Q}$-vector space, and prove that when $\alpha \in \overline{\mathbb{Q}}$, $\mathbb{Q}[\alpha]$ is actually a **subfield** of $\mathbb{C}$.
> 2. If $\alpha, \beta \in \overline{\mathbb{Q}}$, prove that $\mathbb{Q}[\alpha, \beta] := \left\{\sum_{j, k} c_{jk} \alpha^j \beta^k \mid c_{jk} \in \mathbb{Q}\right\}$ is a finite-dimensional $\mathbb{Q}$-vector space, and deduce that $\alpha + \beta$, $\alpha - \beta$, $\alpha\beta$, and (when $\beta \neq 0$) $\alpha/\beta$ all belong to $\overline{\mathbb{Q}}$. Thus $\overline{\mathbb{Q}}$ is a subfield of $\mathbb{C}$.
> 3. Prove that if $\gamma \in \mathbb{C}$ satisfies a non-constant polynomial equation $\gamma^m + \beta_{m-1}\gamma^{m-1} + \dots + \beta_0 = 0$ with coefficients $\beta_0, \dots, \beta_{m-1} \in \overline{\mathbb{Q}}$, then $\gamma \in \overline{\mathbb{Q}}$. Conclude that $\overline{\mathbb{Q}}$ is a **countable algebraically closed field**.

### Problem 11.4.2: Uncountably Many Explicit Transcendental Numbers Without Cantor

> [!abstract] Problem Statement
> Fix an integer base $b \ge 3$. For each infinite sequence $c = (c_k)_{k=1}^\infty \in \{1, 2\}^{\mathbb{N}^+}$, define the real number
> $$
> L_c := \sum_{k=1}^\infty \frac{c_k}{b^{k!}}.
> $$
> 1. Prove that $L_c$ converges in $\mathbb{R}$ and is transcendental for every $c \in \{1, 2\}^{\mathbb{N}^+}$.
> 2. Prove that the map $c \mapsto L_c$ from $\{1, 2\}^{\mathbb{N}^+}$ into $\mathbb{R} \setminus \overline{\mathbb{Q}}$ is injective, and deduce directly—without appealing to the countability of $\overline{\mathbb{Q}}$—that $|\mathbb{R} \setminus \overline{\mathbb{Q}}| = \mathfrak{c}$.

### Problem 11.4.3: Density of Algebraic and Transcendental Numbers in $\mathbb{R}$

> [!abstract] Problem Statement
> Prove that for every pair of real numbers $a < b$, the open interval $(a, b) \subseteq \mathbb{R}$ contains:
> 1. infinitely many irrational algebraic numbers;
> 2. uncountably many (in fact, $\mathfrak{c}$) transcendental numbers.

### Problem 11.4.4: Closure Properties of Transcendental Numbers

> [!abstract] Problem Statement
> Let $\tau \in \mathbb{C}$ be a transcendental number.
> 1. Prove that for every $r, s \in \mathbb{Q}$ with $r \neq 0$ and every $n \in \mathbb{Z} \setminus \{0\}$, both $r\tau + s$ and $\tau^n$ are transcendental.
> 2. More generally, let $p, q \in \mathbb{Q}[x]$ be polynomials such that $q \neq 0$ and the rational function $p(x)/q(x)$ is non-constant (meaning there is no $c \in \mathbb{Q}$ with $p(x) = c q(x)$ in $\mathbb{Q}[x]$). Prove that $q(\tau) \neq 0$ and that $p(\tau)/q(\tau)$ is transcendental.

### Problem 11.4.5: Hamilton's Quaternions and Euler's Four-Square Identity

> [!abstract] Problem Statement
> Let $\mathbb{H} := \{a + bi + cj + dk \mid a, b, c, d \in \mathbb{R}\}$ with componentwise addition and the unique $\mathbb{R}$-bilinear associative multiplication determined by $i^2 = j^2 = k^2 = -1$ and $ij = k = -ji$, $jk = i = -kj$, $ki = j = -ik$. For $q = a + bi + cj + dk \in \mathbb{H}$, define its conjugate $\bar{q} := a - bi - cj - dk$ and its norm $|q| := \sqrt{a^2 + b^2 + c^2 + d^2}$.
> 1. Prove that $\overline{q_1 q_2} = \bar{q}_2 \bar{q}_1$ and $q\bar{q} = \bar{q}q = |q|^2$ for all $q, q_1, q_2 \in \mathbb{H}$.
> 2. Prove that every nonzero $q \in \mathbb{H}$ has a unique two-sided multiplicative inverse $q^{-1} = \bar{q}/|q|^2$ (so $\mathbb{H}$ is a non-commutative division ring).
> 3. Prove that $|q_1 q_2| = |q_1|\,|q_2|$ for all $q_1, q_2 \in \mathbb{H}$, and deduce **Euler's Four-Square Identity**: if two integers are each sums of four integer squares, then their product is also a sum of four integer squares.
> 4. Determine the complete solution set of the equation $q^2 = -1$ in $\mathbb{H}$, showing that it is geometrically a $2$-sphere $S^2$ of infinitely many square roots of $-1$.

### Problem 11.4.6: Explicit Quadratic Approximation and Why Liouville's Test Misses $e$

> [!abstract] Problem Statement
> 1. Let $d \in \mathbb{Z}^+$ be a positive integer that is not a perfect square. Prove directly that for all $p \in \mathbb{Z}$ and $q \in \mathbb{Z}^+$,
>    $$
>    \left|\sqrt{d} - \frac{p}{q}\right| > \frac{1}{(2\sqrt{d} + 1) q^2}.
>    $$
> 2. Define Euler's constant by $e := \sum_{k=0}^\infty \frac{1}{k!}$, and for each $m \in \mathbb{N}^+$ let $\frac{p_m}{q_m} := \sum_{k=0}^m \frac{1}{k!}$ with $q_m := m!$. Prove that
>    $$
>    \frac{1}{(m + 1) q_m} < e - \frac{p_m}{q_m} < \frac{2}{(m + 1) q_m}.
>    $$
>    Explain why the upper bound suffices to prove that $e$ is **irrational**, while the lower bound proves that the partial sums $p_m/q_m$ alone can **never** violate Liouville's approximation inequality for degree $n = 2$.

---

# Skeleton Index

## 11.1 Constructing $\mathbb{C}$ and the Loss of Order

### Construction 1: Hamilton's Ordered Pairs
- Define the set $\mathbb{C}$ and its addition and multiplication operations via Hamilton's ordered-pair construction.
- State and prove the theorem verifying that Hamilton's construction yields a field, including the explicit derivation of multiplicative inverses and why the ordering of $\mathbb{R}$ is essential.
- Define the canonical embedding $\iota_{\mathbb{R}} : \mathbb{R} \hookrightarrow \mathbb{C}$ and the imaginary unit $i$, and state and prove the proposition establishing the embedding properties, the square of $i$, and the unique Cartesian representation of every complex number.
- Define the real part $\mathrm{Re}(z)$, imaginary part $\mathrm{Im}(z)$, real complex numbers, and purely imaginary numbers, and explain two common pitfalls in Cartesian notation.

### Construction 2: The Algebraic Quotient $\mathbb{R}[x]/(x^2 + 1)$
- Recall the formal definition of the polynomial ring $\mathbb{R}[x]$, its degree, and why it has no zero divisors.
- Define the principal ideal $(x^2 + 1)$ and the quotient ring $\mathbb{R}[x]/(x^2 + 1)$, and verify that its induced operations are well-defined.
- State and prove the lemma establishing unique division with remainder by $x^2 + 1$ in $\mathbb{R}[x]$, the irreducibility of $x^2 + 1$ over $\mathbb{R}$, and the maximality of the ideal $(x^2 + 1)$.
- State and prove the theorem showing that $\mathbb{R}[x]/(x^2 + 1)$ is a field and constructing an explicit field isomorphism from $\mathbb{R}[x]/(x^2 + 1)$ onto $\mathbb{C}$.

### Complex Conjugation and Modulus
- Define the complex conjugate $\bar{z}$ and the modulus $|z|$ of a complex number $z$.
- State and prove the proposition collecting the fundamental algebraic and metric properties of conjugation and modulus (automorphism/involution property, fixed field, extracting real and imaginary parts, norm identity and inverses, basic bounds, and multiplicativity of modulus).
- Contrast the automorphism group of $\mathbb{C}$ with the rigidity of $\mathbb{R}$ from Chapter 10, note the number-theoretic identity yielded by multiplicativity of modulus, and summarize the existence of wild discontinuous automorphisms of $\mathbb{C}$ under the Axiom of Choice.

### The Impossibility of Ordering $\mathbb{C}$
- State and prove the theorem that no total order on $\mathbb{C}$ can make $\mathbb{C}$ an ordered field.
- Explain the distinction between ordering $\mathbb{C}$ as a set or additive group versus ordering $\mathbb{C}$ as a field.
- **Worked Example (A Third Realization of $\mathbb{C}$ via $2 \times 2$ Real Matrices):** Let $M_2(\mathbb{R})$ denote the ring of $2 \times 2$ matrices with real entries, and consider $\mathcal{M} := \left\{ \begin{pmatrix} a & -b \\ b & a \end{pmatrix} : a, b \in \mathbb{R} \right\} \subseteq M_2(\mathbb{R})$. Prove that $\mathcal{M}$ is a commutative subring of $M_2(\mathbb{R})$ (with unity $I_2$) and that $\psi(a + bi) := \begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ is a ring isomorphism from $\mathbb{C}$ onto $\mathcal{M}$. Show further that under $\psi$, complex conjugation corresponds to matrix transposition and $|z|^2$ corresponds to the determinant.
- **Worked Example (Conjugate Root Pairs for Real Polynomials):** Let $p(z) = \sum_{k=0}^n a_k z^k \in \mathbb{R}[z]$ have real coefficients. (1) Prove that $p(\bar{z}) = \overline{p(z)}$ for every $z \in \mathbb{C}$, and deduce that whenever $z_0 \in \mathbb{C}$ is a root of $p$, its conjugate $\bar{z}_0$ is also a root of $p$. (2) If $z_0 \in \mathbb{C} \setminus \mathbb{R}$, prove that $(z - z_0)(z - \bar{z}_0)$ is a monic quadratic polynomial in $\mathbb{R}[z]$ with strictly negative discriminant.
- Complete Problems 11.1.1–11.1.6 in Section 11.1 Exercises.

## 11.2 Geometry, Roots of Unity, and Metric Completeness

### The Complex Triangle Inequality
- State and prove both the complex Triangle Inequality and the Reverse Triangle Inequality.

### Polar Representation and De Moivre's Theorem
- State the analytic grounding of $\cos\theta$, $\sin\theta$, and $e^{i\theta}$ on the unit circle $S^1$, and verify that $\theta \mapsto e^{i\theta}$ is a surjective group homomorphism from $(\mathbb{R}, +)$ onto $(S^1, \cdot)$ and identify its kernel.
- State and prove the proposition establishing polar representation of nonzero complex numbers, including uniqueness of the modulus, argument modulo $2\pi$, and the principal argument $\mathrm{Arg}(z)$.
- State and prove De Moivre's Theorem for all integers $n \in \mathbb{Z}$.

### $n$-th Roots and Roots of Unity
- State and prove the theorem establishing the existence, exact count, and explicit formula for all $n$-th roots of any nonzero complex number.
- Define the set $\mu_n$ of $n$-th roots of unity, and state and prove the proposition characterizing its multiplicative group structure and determining the sum of all elements of $\mu_n$ for $n \ge 2$.

### Metric Completeness of $\mathbb{C}$ and Continuity of Polynomials
- Define convergence, Cauchy sequences, and boundedness for sequences in $\mathbb{C}$.
- State and prove the lemma characterizing convergence and the Cauchy property in $\mathbb{C}$ in terms of real and imaginary parts.
- State and prove the Cauchy Completeness Theorem for $\mathbb{C}$ (including uniqueness of limits).
- State and prove the Bolzano–Weierstrass Theorem in $\mathbb{C}$, explaining why a two-stage subsequence extraction is required.
- Define sequential continuity on subsets of $\mathbb{C}$, and state and prove the proposition establishing the continuity of every complex polynomial, the continuity of $z \mapsto |p(z)|$, and the Extreme Value Theorem for continuous real-valued functions on closed disks $\overline{D}(0, R)$.
- **Worked Example (Fourth Roots of $-4$ and Real Factorization of $z^4 + 4$):** Find all complex solutions to the equation $z^4 + 4 = 0$ in both polar and Cartesian form, and use them to factor $z^4 + 4$ into irreducible quadratic polynomials with real coefficients.
- **Worked Example (Multiplication as Rotation-Scaling and Trigonometric Cancellation):** (1) Let $w = \rho e^{i\phi} \in \mathbb{C} \setminus \{0\}$ ($\rho > 0, \phi \in \mathbb{R}$). Describe the geometric action of the map $T_w(z) := wz$ on $\mathbb{C} \cong \mathbb{R}^2$, and relate it to the matrix representation from Section 11.1. (2) Use the cancellation of $n$-th roots of unity to prove that for every integer $n \ge 2$, $\sum_{k=0}^{n-1} \cos(2\pi k / n) = 0$ and $\sum_{k=0}^{n-1} \sin(2\pi k / n) = 0$.
- Complete Problems 11.2.1–11.2.6 in Section 11.2 Exercises.

## 11.3 The Fundamental Theorem of Algebra

### Strategy of the d'Alembert–Argand Proof
- State the Fundamental Theorem of Algebra and outline the three-step geometric strategy of the d'Alembert–Argand proof.
- State and prove the Coercivity (Growth at Infinity) Lemma for non-constant polynomials in $\mathbb{C}[z]$.
- State and prove d'Alembert's Local Perturbation Lemma for non-constant polynomials at any non-root point $z_0 \in \mathbb{C}$.
- Assemble the Coercivity Lemma, the Extreme Value Theorem on closed disks, and d'Alembert's Lemma to give a complete proof of the Fundamental Theorem of Algebra.

### Complete Factorization over $\mathbb{C}$ and $\mathbb{R}$
- State and prove the Root-Factor Lemma over an arbitrary field $F$.
- State and prove the corollary establishing complete linear factorization of every non-constant polynomial in $\mathbb{C}[z]$ and its uniqueness up to permutation; define what it means for a field to be algebraically closed.
- State and prove the corollary classifying the irreducible factorization of every non-constant polynomial in $\mathbb{R}[x]$ and deducing the existence of a real root for every odd-degree real polynomial.
- Explain why the Fundamental Theorem of Algebra is not a purely algebraic theorem and why analytic completeness of $\mathbb{R}$ is genuinely indispensable (illustrating with $\mathbb{Q}(i)$).
- **Worked Example (Executing d'Alembert's Local Perturbation Explicitly):** Consider the polynomial $p(z) = z^2 + 1$. Execute d'Alembert's Local Perturbation Lemma explicitly at (1) $z_0 = 1$ and (2) $z_0 = 0$. In each case, find $q(w)$, the leading order $k$, the descent direction $u$, the proof's bound $B$, and verify directly that $|p(z_0 + tu)| < |p(z_0)|$ for all $0 < t < \frac{1}{B + 1}$.
- **Worked Example (Complete Factorization of $x^4 + 1$ and $x^6 + 1$ over $\mathbb{C}$ and $\mathbb{R}$):** Factor both $x^4 + 1$ and $x^6 + 1$ completely into linear factors over $\mathbb{C}$, and into irreducible factors over $\mathbb{R}$.
- Complete Problems 11.3.1–11.3.6 in Section 11.3 Exercises.

## 11.4 Algebraic vs. Transcendental Numbers and Beyond $\mathbb{C}$

### Algebraic Numbers, Degree, and Cantor's Existence Proof
- Define algebraic numbers, the set $\overline{\mathbb{Q}}$, the degree $\deg(\alpha)$ of an algebraic number, and transcendental numbers; explain why replacing $\mathbb{Z}[x]$ by $\mathbb{Q}[x]$ leaves these notions unchanged.
- State and prove the lemma showing that a minimal-degree integer polynomial for an algebraic number of degree $n \ge 2$ has no rational roots.
- State and prove Cantor's theorem establishing the countability of $\mathbb{Z}[x]$, the countability of $\overline{\mathbb{Q}}$, and the cardinality of the real and complex transcendental numbers.

### Liouville's Approximation Theorem and Explicit Transcendence
- State and prove Liouville's Diophantine Approximation Theorem for real algebraic numbers of degree $n \ge 2$.
- Define Liouville's constant $L$ and prove that $L$ converges in $\mathbb{R}$ and is transcendental.
- Summarize the historical milestones of Hermite and Lindemann concerning $e$ and $\pi$.

### Structural Epilogue: Beyond $\mathbb{C}$ and the Cayley–Dickson Ladder
- Describe the Cayley–Dickson doubling progression through $\mathbb{R}$, $\mathbb{C}$, the quaternions $\mathbb{H}$, the octonions $\mathbb{O}$, and the sedenions $\mathbb{S}$, tracking which algebraic property is lost at each stage.
- State Frobenius's Theorem and Hurwitz's Theorem, and explain why $\mathbb{C}$ represents the natural structural summit of the classical commutative number tower $\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{R} \hookrightarrow \mathbb{C}$.
- **Worked Example (Minimal Polynomial and Degree of $\sqrt{2} + \sqrt{3}$):** Prove that $\alpha := \sqrt{2} + \sqrt{3} \in \mathbb{R}$ is an algebraic number of degree $4$, and find a monic integer polynomial of degree $4$ with $\alpha$ as a root.
- **Worked Example (Explicit Liouville Bound for $\sqrt{2}$):** Prove directly that for every $p \in \mathbb{Z}$ and every $q \in \mathbb{Z}^+$, $\left|\sqrt{2} - \frac{p}{q}\right| > \frac{1}{4 q^2}$. Discuss briefly why the exponent $2$ in the denominator cannot be lowered.
- Complete Problems 11.4.1–11.4.6 in Section 11.4 Exercises.
