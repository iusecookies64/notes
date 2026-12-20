# Chapter 8: The Integers

In Chapter 5, we constructed the natural numbers $\mathbb{N} = \{0, 1, 2, \dots\}$ directly from the empty set and the Axiom of Infinity, endowing them with addition, multiplication, a well-ordered linear order, Euclidean division, and the Fundamental Theorem of Arithmetic. Yet from an algebraic standpoint, $\mathbb{N}$ suffers from a glaring asymmetry: an additive equation of the form $a + x = b$ has a solution $x \in \mathbb{N}$ if and only if $a \le b$. Whenever $a > b$, the natural numbers simply lack the object needed to balance the equation. Subtraction is only partially defined, and we cannot freely move terms from one side of an equation to the other.

In this chapter, we resolve that deficiency rigorously without postulating mysterious "negative quantities" out of thin air. Using only ordered pairs in $\mathbb{N} \times \mathbb{N}$ and the quotient-set machinery from Chapter 3, we construct the set of **integers** $\mathbb{Z}$, equip it with well-defined operations and a linear order, prove that it forms an ordered integral domain containing a canonical isomorphic copy of $\mathbb{N}$, and extend divisibility and unique factorization across all signs. Far from being mere algebraic bookkeeping, the presence of additive inverses unlocks two monumental results that could not even be formulated properly inside $\mathbb{N}$: **Bézout's Identity** (which expresses $\gcd(a, b)$ as an integer linear combination $ax + by$) and the **Chinese Remainder Theorem** on the finite quotient rings $\mathbb{Z}/m\mathbb{Z}$. Pay special attention to the Chinese Remainder Theorem in Section 8.4: in Chapter 14, this exact arithmetic theorem will power Gödel's $\beta$-function, enabling formal arithmetic to encode arbitrary finite sequences—and hence entire mathematical proofs—inside single natural numbers.

---

# 8.1 Constructing $\mathbb{Z}$ via Equivalence Classes

How do you build a number system with subtraction when the only tool in your toolbox is $\mathbb{N}$, a system that has only addition? The trick is one of the most versatile ideas in modern mathematics: *represent every desired solution as a formal pair of existing objects, and then declare two pairs equivalent whenever they ought to represent the same solution*.

## Formal Differences and the Equivalence Relation

Think about what an integer should be. Intuitively, every integer can be written as a difference $a - b$ of two natural numbers $a, b \in \mathbb{N}$—namely, the missing solution $x$ to the equation $b + x = a$. Since subtraction does not yet exist globally on $\mathbb{N}$, we cannot form $a - b$ directly; instead, we record the **formal difference** as the Kuratowski ordered pair $(a, b) \in \mathbb{N} \times \mathbb{N}$.

Of course, distinct pairs can encode the same intended integer. For example, $(5, 2)$, $(6, 3)$, and $(3, 0)$ all stand for the intuitive integer "$3$", while $(1, 4)$ and $(0, 3)$ both stand for "$-3$". When should two pairs $(a, b)$ and $(c, d)$ in $\mathbb{N} \times \mathbb{N}$ represent the same integer? Informally, we want "$a - b = c - d$". To purge subtraction completely from the condition, we shift the subtracted terms to the opposite sides and state the condition purely in terms of addition in $\mathbb{N}$: $a + d = b + c$.

> [!abstract] Definition: The Difference Equivalence Relation on $\mathbb{N} \times \mathbb{N}$
> Define a binary relation $\sim$ on $\mathbb{N} \times \mathbb{N}$ by setting, for all $a, b, c, d \in \mathbb{N}$,
> $$
> (a, b) \sim (c, d) \quad :\iff \quad a + d = b + c.
> $$

Before forming equivalence classes, we must check that $\sim$ genuinely partitions $\mathbb{N} \times \mathbb{N}$. Watch carefully where the arithmetic of $\mathbb{N}$ from Chapter 5 enters the proof—especially in transitivity.

> [!theorem] Proposition 8.1.1 (Equivalence Relation on $\mathbb{N} \times \mathbb{N}$)
> The relation $\sim$ is an equivalence relation on $\mathbb{N} \times \mathbb{N}$.

**Proof:**
We verify reflexivity, symmetry, and transitivity using the additive laws of $\mathbb{N}$ proved in Chapter 5.

- *Reflexivity:* Let $(a, b) \in \mathbb{N} \times \mathbb{N}$. By commutativity of addition in $\mathbb{N}$, we have $a + b = b + a$, so $(a, b) \sim (a, b)$.
- *Symmetry:* Suppose $(a, b) \sim (c, d)$, meaning $a + d = b + c$. Using symmetry of equality and commutativity of addition in $\mathbb{N}$, we obtain
  $$
  c + b = b + c = a + d = d + a,
  $$
  which says precisely that $(c, d) \sim (a, b)$.
- *Transitivity:* Suppose $(a, b) \sim (c, d)$ and $(c, d) \sim (e, f)$, so that
  $$
  a + d = b + c \qquad \text{and} \qquad c + f = d + e.
  $$
  Adding the two left-hand sides and the two right-hand sides in $\mathbb{N}$ gives
  $$
  (a + d) + (c + f) = (b + c) + (d + e).
  $$
  By associativity and commutativity of addition in $\mathbb{N}$, we regroup both sides to isolate the common summand $(c + d)$:
  $$
  (a + f) + (c + d) = (b + e) + (c + d).
  $$
  Applying the **Additive Cancellation Law in $\mathbb{N}$** (Chapter 5: $u + w = v + w \implies u = v$) cancels $c + d$ from both sides, yielding $a + f = b + e$. Therefore $(a, b) \sim (e, f)$. $\blacksquare$

Pause and appreciate that final step in transitivity: it succeeded *only* because $(\mathbb{N}, +)$ obeys the Additive Cancellation Law. If we had attempted the exact same construction on a commutative monoid lacking cancellation, the relation $a + d = b + c$ could actually fail to be transitive! In Problem 8.1.1, you will construct an explicit finite counterexample and see how Grothendieck's stabilized equivalence relation rescues the construction in complete generality.

Because $\sim$ is an equivalence relation on the set $\mathbb{N} \times \mathbb{N}$, every equivalence class $[(a, b)] := \{ (c, d) \in \mathbb{N} \times \mathbb{N} : (a, b) \sim (c, d) \}$ is a subset of $\mathbb{N} \times \mathbb{N}$, and the collection of all such classes is a well-defined subset of $\mathcal{P}(\mathbb{N} \times \mathbb{N})$ in $\mathsf{ZF}$ by Power Set and Separation.

> [!abstract] Definition: The Set of Integers
> The set of **integers** is the quotient set
> $$
> \mathbb{Z} := (\mathbb{N} \times \mathbb{N})/\!\sim \; = \big\{ [(a, b)] : (a, b) \in \mathbb{N} \times \mathbb{N} \big\}.
> $$

In other words, an integer is not a single formal difference, but the entire equivalence class of all formal differences that represent the same offset.

## Arithmetic Operations and Well-Definedness

We now want to equip $\mathbb{Z}$ with addition and multiplication. Guided by our informal intuition that $[(a, b)]$ stands for $a - b$, what should $(a - b) + (c - d)$ and $(a - b)(c - d)$ be? Expanding heuristically gives
$$
(a - b) + (c - d) = (a + c) - (b + d)
$$
and
$$
(a - b)(c - d) = ac - ad - bc + bd = (ac + bd) - (ad + bc).
$$
Notice that the right-hand sides involve *only* addition and multiplication in $\mathbb{N}$. That motivates candidate rules on representatives: send $((a, b), (c, d))$ to $[(a + c, b + d)]$ for addition and to $[(ac + bd, ad + bc)]$ for multiplication.

> [!warning] The Well-Definedness Obligation
> Writing a formula in terms of representatives $[(a, b)]$ and $[(c, d)]$ does **not** automatically define a function on $\mathbb{Z} \times \mathbb{Z}$! Every integer $x \in \mathbb{Z}$ has infinitely many distinct representatives—for instance, $[(3, 1)] = [(4, 2)] = [(102, 100)]$. A proposed operation is legitimate only if switching to different representatives of the same classes yields the *exact same* output class.

To formalize this obligation cleanly using Chapter 3, let $\pi: \mathbb{N} \times \mathbb{N} \to \mathbb{Z}$ be the canonical quotient projection $\pi(a, b) = [(a, b)]$, and equip the product set $(\mathbb{N} \times \mathbb{N}) \times (\mathbb{N} \times \mathbb{N})$ with the product equivalence relation $\approx$ defined by
$$
((a, b), (c, d)) \approx ((a', b'), (c', d')) \quad :\iff \quad (a, b) \sim (a', b') \text{ and } (c, d) \sim (c', d').
$$
Since the quotient $\big((\mathbb{N} \times \mathbb{N}) \times (\mathbb{N} \times \mathbb{N})\big)/\!\approx$ is canonically in bijection with $\mathbb{Z} \times \mathbb{Z}$ via $[((a, b), (c, d))]_{\approx} \mapsto ([(a, b)], [(c, d)])$, **Theorem 3.4.3 (Universal Property of Quotients)** guarantees that a map $F: (\mathbb{N} \times \mathbb{N}) \times (\mathbb{N} \times \mathbb{N}) \to \mathbb{Z}$ descends to a unique well-defined binary operation $\bar{F}: \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$ satisfying $\bar{F}([(a, b)], [(c, d)]) = F((a, b), (c, d))$ if and only if $F$ is invariant under $\approx$.

> [!theorem] Theorem 8.1.2 (Well-Definedness of Integer Addition and Multiplication)
> There exist unique binary operations $+: \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$ and $\cdot: \mathbb{Z} \times \mathbb{Z} \to \mathbb{Z}$ such that for all $a, b, c, d \in \mathbb{N}$,
> $$
> [(a, b)] + [(c, d)] = [(a + c, b + d)]
> $$
> and
> $$
> [(a, b)] \cdot [(c, d)] = [(ac + bd, ad + bc)].
> $$

**Proof:**
Consider the maps $F_+, F_\cdot: (\mathbb{N} \times \mathbb{N}) \times (\mathbb{N} \times \mathbb{N}) \to \mathbb{Z}$ defined by
$$
F_+((a, b), (c, d)) := [(a + c, b + d)] \qquad \text{and} \qquad F_\cdot((a, b), (c, d)) := [(ac + bd, ad + bc)].
$$
By Theorem 3.4.3 applied to the product equivalence relation $\approx$, it suffices to show that whenever $(a, b) \sim (a', b')$ and $(c, d) \sim (c', d')$, we have both $(a + c, b + d) \sim (a' + c', b' + d')$ and $(ac + bd, ad + bc) \sim (a'c' + b'd', a'd' + b'c')$.

Assume $(a, b) \sim (a', b')$ and $(c, d) \sim (c', d')$, so that
$$
a + b' = b + a' \qquad \text{and} \qquad c + d' = d + c'.
$$

*For addition:* Adding these two equations in $\mathbb{N}$ gives $(a + b') + (c + d') = (b + a') + (d + c')$. Rearranging by associativity and commutativity of addition in $\mathbb{N}$ yields
$$
(a + c) + (b' + d') = (b + d) + (a' + c'),
$$
which means $(a + c, b + d) \sim (a' + c', b' + d')$. Thus $F_+$ respects $\approx$, and addition is well-defined.

*For multiplication:* Rather than changing both pairs at once, we change one representative at a time and bridge the two steps by transitivity of $\sim$.

First, we show $(ac + bd, ad + bc) \sim (a'c + b'd, a'd + b'c)$. Using associativity, commutativity, and distributivity in $\mathbb{N}$, together with the substitution $a + b' = b + a'$, we compute:
$$
\begin{aligned}
(ac + bd) + (a'd + b'c) &= (ac + b'c) + (bd + a'd) \\
&= (a + b')c + (b + a')d \\
&= (b + a')c + (a + b')d \\
&= (bc + a'c) + (ad + b'd) \\
&= (ad + bc) + (a'c + b'd).
\end{aligned}
$$
Hence $(ac + bd, ad + bc) \sim (a'c + b'd, a'd + b'c)$.

Second, we show $(a'c + b'd, a'd + b'c) \sim (a'c' + b'd', a'd' + b'c')$. Using the same laws in $\mathbb{N}$ together with $c + d' = d + c'$:
$$
\begin{aligned}
(a'c + b'd) + (a'd' + b'c') &= a'(c + d') + b'(d + c') \\
&= a'(d + c') + b'(c + d') \\
&= (a'd + b'c) + (a'c' + b'd').
\end{aligned}
$$
Hence $(a'c + b'd, a'd + b'c) \sim (a'c' + b'd', a'd' + b'c')$.

By transitivity of $\sim$ (Proposition 8.1.1), we conclude that $(ac + bd, ad + bc) \sim (a'c' + b'd', a'd' + b'c')$. Thus $F_\cdot$ respects $\approx$, and Theorem 3.4.3 produces the unique well-defined multiplication operation on $\mathbb{Z}$. $\blacksquare$

Splitting a two-variable invariance check into two one-variable steps is a standard technique you will reuse repeatedly across algebra. To see both how this independence plays out in concrete numbers and why well-definedness is genuinely nontrivial, let us work through two contrasting examples.

> [!example] Example: Verifying Multiplication Independence on Concrete Representatives
> Let $x = [(5, 2)]$ and $y = [(1, 4)]$ in $\mathbb{Z}$, and consider the alternative pairs $(8, 5)$ and $(3, 6)$. Verify that $(5, 2) \sim (8, 5)$ and $(1, 4) \sim (3, 6)$, compute $x \cdot y$ using both sets of representatives, and confirm directly that the resulting ordered pairs lie in the same equivalence class.

**Solution:**
First, we check the equivalences directly from the definition of $\sim$:
- $(5, 2) \sim (8, 5)$ holds because $5 + 5 = 10 = 2 + 8$.
- $(1, 4) \sim (3, 6)$ holds because $1 + 6 = 7 = 4 + 3$.

Next, we apply the multiplication formula $[(a, b)] \cdot [(c, d)] = [(ac + bd, ad + bc)]$ to each pair of representatives:
- Using $(5, 2)$ and $(1, 4)$:
  $$
  [(5, 2)] \cdot [(1, 4)] = [(5 \cdot 1 + 2 \cdot 4,\; 5 \cdot 4 + 2 \cdot 1)] = [(5 + 8,\; 20 + 2)] = [(13, 22)].
  $$
- Using $(8, 5)$ and $(3, 6)$:
  $$
  [(8, 5)] \cdot [(3, 6)] = [(8 \cdot 3 + 5 \cdot 6,\; 8 \cdot 6 + 5 \cdot 3)] = [(24 + 30,\; 48 + 15)] = [(54, 63)].
  $$

Finally, we check whether $(13, 22) \sim (54, 63)$:
$$
13 + 63 = 76 = 22 + 54.
$$
The two pairs are indeed equivalent, so $[(13, 22)] = [(54, 63)]$. Intuitively, $x$ represents $5 - 2 = 3$ and $y$ represents $1 - 4 = -3$, so both computations land in the class $[(0, 9)]$ representing $-9$ (since $13 + 9 = 22 + 0$). $\blacksquare$

What happens if we try a simpler, more naive rule for multiplication—say, multiplying coordinate by coordinate?

> [!example] Example: Why Componentwise Multiplication Fails Well-Definedness
> Show that the candidate rule
> $$
> [(a, b)] \star [(c, d)] := [(ac, bd)]
> $$
> does **not** define a well-defined binary operation on $\mathbb{Z}$.

**Solution:**
To show that $\star$ is not well-defined, we need only produce one pair of input classes for which two valid choices of representatives yield inequivalent outputs.

Observe that $(2, 1) \sim (3, 2)$, since $2 + 2 = 4 = 1 + 3$, so $[(2, 1)] = [(3, 2)]$. Meanwhile, $(1, 0) \sim (1, 0)$ by reflexivity. Applying the proposed rule $\star$ to the same pair of equivalence classes $([(2, 1)], [(1, 0)])$ with these two representative choices gives:
- using $(2, 1)$ and $(1, 0)$: $(2 \cdot 1, 1 \cdot 0) = (2, 0)$;
- using $(3, 2)$ and $(1, 0)$: $(3 \cdot 1, 2 \cdot 0) = (3, 0)$.

However, $(2, 0) \not\sim (3, 0)$ because $2 + 0 = 2 \neq 3 = 0 + 3$. Therefore $[(2, 0)] \neq [(3, 0)]$. Since the output depends on the arbitrary choice of representative for $[(2, 1)]$, the formula $\star$ fails to define a function on $\mathbb{Z} \times \mathbb{Z}$. Conceptually, shifting $(a, b)$ to the equivalent pair $(a + k, b + k)$ multiplies the first coordinate by $c$ and the second by $d$, shifting the formal difference by $kc - kd$ rather than leaving it invariant whenever $c \neq d$. $\blacksquare$

## Identities, Additive Inverses, Subtraction, and Canonical Form

With well-defined addition and multiplication in hand, we now identify the zero element, the multiplicative identity, additive inverses, and subtraction.

> [!abstract] Definition: Zero, One, Additive Inverse, and Subtraction in $\mathbb{Z}$
> Define the distinguished integers
> $$
> 0_{\mathbb{Z}} := [(0, 0)] \qquad \text{and} \qquad 1_{\mathbb{Z}} := [(1, 0)].
> $$
> For every $x = [(a, b)] \in \mathbb{Z}$, define its **additive inverse** (or **negation**) by
> $$
> -x := [(b, a)].
> $$
> For all $x, y \in \mathbb{Z}$, define **subtraction** by
> $$
> x - y := x + (-y).
> $$

Once again, since negation is specified using a representative $(a, b)$, we must verify that it is well-defined before using it.

> [!theorem] Proposition 8.1.3 (Well-Definedness and Properties of Negation)
> The negation map $x \mapsto -x$ is well-defined on $\mathbb{Z}$, and for every $x \in \mathbb{Z}$,
> $$
> x + 0_{\mathbb{Z}} = x, \qquad x + (-x) = 0_{\mathbb{Z}}, \qquad -(-x) = x.
> $$
> Moreover, for every $n \in \mathbb{N}$, $0_{\mathbb{Z}} = [(n, n)]$ and $1_{\mathbb{Z}} = [(n + 1, n)]$.

**Proof:**
*Well-definedness of negation:* Consider $N: \mathbb{N} \times \mathbb{N} \to \mathbb{Z}$ given by $N(a, b) := [(b, a)]$. If $(a, b) \sim (a', b')$, then $a + b' = b + a'$. By symmetry of equality, $b + a' = a + b'$, which is precisely the condition $(b, a) \sim (b', a')$. Thus $N(a, b) = N(a', b')$, and Theorem 3.4.3 yields the unique well-defined negation map $-[(a, b)] = [(b, a)]$ on $\mathbb{Z}$.

Let $x = [(a, b)] \in \mathbb{Z}$. Then:
- $x + 0_{\mathbb{Z}} = [(a, b)] + [(0, 0)] = [(a + 0, b + 0)] = [(a, b)] = x$.
- $x + (-x) = [(a, b)] + [(b, a)] = [(a + b, b + a)]$. Since $(a + b) + 0 = a + b = b + a = (b + a) + 0$, we have $(a + b, b + a) \sim (0, 0)$, so $x + (-x) = [(0, 0)] = 0_{\mathbb{Z}}$.
- $-(-x) = -[(b, a)] = [(a, b)] = x$.

Finally, for any $n \in \mathbb{N}$, $n + 0 = n + 0$ gives $(n, n) \sim (0, 0)$, so $[(n, n)] = 0_{\mathbb{Z}}$; and $(n + 1) + 0 = n + 1$ gives $(n + 1, n) \sim (1, 0)$, so $[(n + 1, n)] = 1_{\mathbb{Z}}$. $\blacksquare$

Every integer equivalence class contains infinitely many pairs, which can look unwieldy at first glance. Thankfully, each class contains a unique "reduced" representative in which at least one coordinate is $0$. This canonical form is the backbone of many proofs in Section 8.2.

> [!theorem] Proposition 8.1.4 (Canonical Representation of Integers)
> Every integer $z \in \mathbb{Z}$ has **exactly one** of the following two forms:
> 1. $z = [(n, 0)]$ for a unique $n \in \mathbb{N}$, or
> 2. $z = [(0, n)]$ for a unique $n \in \mathbb{N}^+$.

**Proof:**
Let $z = [(a, b)]$ with $a, b \in \mathbb{N}$. By trichotomy of the order $\le_{\mathbb{N}}$ on $\mathbb{N}$ (Chapter 5), either $b \le_{\mathbb{N}} a$ or $a <_{\mathbb{N}} b$.

*Existence:*
- If $b \le_{\mathbb{N}} a$, then by definition of $\le_{\mathbb{N}}$ there exists $n \in \mathbb{N}$ such that $a = b + n$. Then $a + 0 = b + n$, so $(a, b) \sim (n, 0)$, yielding $z = [(n, 0)]$ with $n \in \mathbb{N}$.
- If $a <_{\mathbb{N}} b$, then there exists $n \in \mathbb{N}^+$ such that $b = a + n$. Then $a + n = b + 0$, so $(a, b) \sim (0, n)$, yielding $z = [(0, n)]$ with $n \in \mathbb{N}^+$.

*Uniqueness and Disjointness:*
- If $[(n, 0)] = [(m, 0)]$ for $n, m \in \mathbb{N}$, then $n + 0 = 0 + m$, so $n = m$.
- If $[(0, n)] = [(0, m)]$ for $n, m \in \mathbb{N}^+$, then $0 + m = n + 0$, so $n = m$.
- Suppose for contradiction that $[(n, 0)] = [(0, m)]$ for some $n \in \mathbb{N}$ and $m \in \mathbb{N}^+$. Then $n + m = 0 + 0 = 0$. Since $m \in \mathbb{N}^+$, we may write $m = S(k)$ for some $k \in \mathbb{N}$, whence $n + m = n + S(k) = S(n + k) \neq 0$ by the Peano axiom $\forall u \, (S(u) \neq 0)$, a contradiction.

Thus the two families $\{ [(n, 0)] : n \in \mathbb{N} \}$ and $\{ [(0, n)] : n \in \mathbb{N}^+ \}$ are disjoint, their union is all of $\mathbb{Z}$, and the parameter $n$ in each family is unique. $\blacksquare$

Notice how clearly Proposition 8.1.4 foreshadows the integer number line: the classes $[(n, 0)]$ ($n \in \mathbb{N}$) will become the nonnegative integers $0, 1, 2, \dots$, while the classes $[(0, n)] = -[(n, 0)]$ ($n \in \mathbb{N}^+$) will become the negative integers $-1, -2, -3, \dots$.

> [!figure] Figure Placeholder: Figure 8.1 - Diagonal Equivalence Classes on $\mathbb{N} \times \mathbb{N}$ Collapsing to $\mathbb{Z}$
> *Animation showing parallel slope-1 equivalence diagonals collapsing along $(a, b) \mapsto (a - m, b - m)$ onto the canonical boundary axes and rotating the $b$-axis counterclockwise $90^\circ$ to form the integer line partitioned into $-\mathbb{Z}^+$, $\{0_{\mathbb{Z}}\}$, and $\mathbb{Z}^+$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch08 - The Integers/fig_8_1_difference_classes_to_z/fig_8_1_difference_classes_to_z.webm`

## 8.1 Exercises

### Problem 8.1.1: The Grothendieck Construction Without Cancellation

> [!abstract] Problem Statement
> A **commutative monoid** $(M, +, 0)$ is a set $M$ equipped with an associative, commutative binary operation $+$ and an identity element $0 \in M$ satisfying $a + 0 = a$ for all $a \in M$.
>
> (a) Construct an explicit finite commutative monoid $(M, +, 0)$ for which the relation $(a, b) \sim (c, d) :\iff a + d = b + c$ on $M \times M$ is **not** transitive.
>
> (b) For an arbitrary commutative monoid $(M, +, 0)$, define the stabilized relation $\sim_G$ on $M \times M$ by
> $$
> (a, b) \sim_G (c, d) \quad :\iff \quad \exists e \in M \; (a + d + e = b + c + e).
> $$
> Prove that $\sim_G$ is always an equivalence relation on $M \times M$, that the operation $[(a, b)]_G + [(c, d)]_G := [(a + c, b + d)]_G$ is well-defined and makes $G(M) := (M \times M)/\!\sim_G$ an abelian group (the **Grothendieck group** of $M$), and that the canonical map $\eta: M \to G(M)$ given by $\eta(a) := [(a, 0)]_G$ is injective if and only if $(M, +)$ satisfies the cancellation law $u + w = v + w \implies u = v$.

### Problem 8.1.2: Uniqueness of Additive Inverses and Linear Equations

> [!abstract] Problem Statement
> Working directly from the equivalence-class definition of $\mathbb{Z}$ and the additive laws of $\mathbb{N}$ (without citing Section 8.2), prove that addition on $\mathbb{Z}$ is associative and commutative. Deduce that for every $a \in \mathbb{Z}$, the element $-a$ is the unique $y \in \mathbb{Z}$ satisfying $a + y = 0_{\mathbb{Z}}$, and that for all $a, b \in \mathbb{Z}$, the equation $a + x = b$ has a unique solution $x \in \mathbb{Z}$.

### Problem 8.1.3: Testing Well-Definedness of Candidate Operations

> [!abstract] Problem Statement
> Determine, with complete proof or explicit counterexample, whether each of the following formulas defines a well-defined function on $\mathbb{Z}$ or $\mathbb{Z} \times \mathbb{Z}$:
>
> (a) $f([(a, b)]) := [(a^2, b^2)]$,
>
> (b) $g([(a, b)]) := [(a^2 + b^2,\; 2ab)]$,
>
> (c) $h([(a, b)], [(c, d)]) := [(a + d,\; b + c)]$.

### Problem 8.1.4: Universal Property of the Grothendieck Group $(\mathbb{Z}, +)$

> [!abstract] Problem Statement
> Let $(G, \oplus, e_G)$ be any abelian group, and let $\iota: \mathbb{N} \to \mathbb{Z}$ be the map $\iota(n) := [(n, 0)]$. Suppose $f: \mathbb{N} \to G$ is a monoid homomorphism, meaning $f(0) = e_G$ and $f(m + n) = f(m) \oplus f(n)$ for all $m, n \in \mathbb{N}$. Prove that there exists a **unique** group homomorphism $\tilde{f}: (\mathbb{Z}, +) \to (G, \oplus)$ such that $\tilde{f} \circ \iota = f$.

### Problem 8.1.5: Equivalence Classes as Diagonal Rays and Countability of $\mathbb{Z}$

> [!abstract] Problem Statement
> (a) Prove that for every $(a, b) \in \mathbb{N} \times \mathbb{N}$, the equivalence class $[(a, b)]$ is equinumerous with $\mathbb{N}$ by constructing an explicit bijection $\beta_{a,b}: \mathbb{N} \to [(a, b)]$.
>
> (b) Construct an explicit bijection from $\mathbb{N}$ onto $\mathbb{Z}$, thereby proving $\mathbb{Z} \sim \mathbb{N}$ directly from Proposition 8.1.4.

### Problem 8.1.6: Automorphisms of the Additive Group $(\mathbb{Z}, +)$

> [!abstract] Problem Statement
> An **automorphism** of the additive group $(\mathbb{Z}, +)$ is a bijection $\phi: \mathbb{Z} \to \mathbb{Z}$ satisfying $\phi(x + y) = \phi(x) + \phi(y)$ for all $x, y \in \mathbb{Z}$. Prove that there are exactly two automorphisms of $(\mathbb{Z}, +)$: the identity map $x \mapsto x$ and the negation map $x \mapsto -x$.

---

# 8.2 Ordered Integral Domain Structure and Embedding $\mathbb{N}$

We now have a set $\mathbb{Z}$ with well-defined addition and multiplication. The next task is to verify that $\mathbb{Z}$ satisfies every algebraic law we expect of the integers, embed $\mathbb{N}$ canonically inside $\mathbb{Z}$, extend the linear order from $\mathbb{N}$ to $\mathbb{Z}$, and generalize the Well-Ordering Principle to bounded-below subsets of $\mathbb{Z}$.

## The Integral Domain $(\mathbb{Z}, +, \cdot)$

To state the algebraic properties of $\mathbb{Z}$ with precision—and to prepare for quotient rings in Section 8.4 and the construction of $\mathbb{Q}$ in Chapter 9—we isolate the abstract notion of a commutative ring with unity and an integral domain.

> [!abstract] Definition: Commutative Ring with Unity and Integral Domain
> A **commutative ring with unity** is a structure $(R, +, \cdot, 0_R, 1_R)$ consisting of a set $R$, two binary operations $+$ and $\cdot$ on $R$, and distinguished elements $0_R, 1_R \in R$ satisfying, for all $x, y, z \in R$:
> 1. *Additive associativity:* $(x + y) + z = x + (y + z)$.
> 2. *Additive commutativity:* $x + y = y + x$.
> 3. *Additive identity:* $x + 0_R = x$.
> 4. *Additive inverses:* there exists $-x \in R$ such that $x + (-x) = 0_R$.
> 5. *Multiplicative associativity:* $(xy)z = x(yz)$.
> 6. *Multiplicative commutativity:* $xy = yx$.
> 7. *Multiplicative identity:* $x \cdot 1_R = x$.
> 8. *Distributivity:* $x(y + z) = xy + xz$.
>
> A commutative ring with unity is called an **integral domain** if it also satisfies:
> 9. *Nontriviality:* $1_R \neq 0_R$.
> 10. *Zero-Product Property (No Zero Divisors):* for all $x, y \in R$, if $xy = 0_R$, then $x = 0_R$ or $y = 0_R$.

Notice that left distributivity $x(y + z) = xy + xz$ combined with multiplicative commutativity automatically yields right distributivity $(y + z)x = yx + zx$. Let us verify all ten axioms for $\mathbb{Z}$.

> [!theorem] Theorem 8.2.1 ($\mathbb{Z}$ is an Integral Domain)
> The structure $(\mathbb{Z}, +, \cdot, 0_{\mathbb{Z}}, 1_{\mathbb{Z}})$ is an integral domain.

**Proof:**
Let $x = [(a, b)]$, $y = [(c, d)]$, and $z = [(e, f)]$ be arbitrary elements of $\mathbb{Z}$, with $a, b, c, d, e, f \in \mathbb{N}$. We check axioms (1)–(10) directly from the arithmetic laws of $\mathbb{N}$ established in Chapter 5.

1. *Additive associativity:*
   $$
   \begin{aligned}
   (x + y) + z &= [(a + c, b + d)] + [(e, f)] = [((a + c) + e,\; (b + d) + f)] \\
   &= [(a + (c + e),\; b + (d + f))] = [(a, b)] + [(c + e, d + f)] = x + (y + z).
   \end{aligned}
   $$
2. *Additive commutativity:*
   $$
   x + y = [(a + c, b + d)] = [(c + a, d + b)] = y + x.
   $$
3. *Additive identity* and 4. *Additive inverses:* Already established in Proposition 8.1.3.
5. *Multiplicative associativity:* Expanding both $(xy)z$ and $x(yz)$ using distributivity, associativity, and commutativity in $\mathbb{N}$ yields
   $$
   \begin{aligned}
   (xy)z &= [(ac + bd, ad + bc)] \cdot [(e, f)] \\
   &= [((ac + bd)e + (ad + bc)f,\; (ac + bd)f + (ad + bc)e)] \\
   &= [(ace + bde + adf + bcf,\; acf + bdf + ade + bce)],
   \end{aligned}
   $$
   while on the other hand,
   $$
   \begin{aligned}
   x(yz) &= [(a, b)] \cdot [(ce + df, cf + de)] \\
   &= [(a(ce + df) + b(cf + de),\; a(cf + de) + b(ce + df))] \\
   &= [(ace + adf + bcf + bde,\; acf + ade + bce + bdf)].
   \end{aligned}
   $$
   By associativity and commutativity of addition in $\mathbb{N}$, both coordinates match identically, so $(xy)z = x(yz)$.
6. *Multiplicative commutativity:*
   $$
   xy = [(ac + bd, ad + bc)] = [(ca + db, cb + da)] = [(c, d)] \cdot [(a, b)] = yx.
   $$
7. *Multiplicative identity:*
   $$
   x \cdot 1_{\mathbb{Z}} = [(a, b)] \cdot [(1, 0)] = [(a \cdot 1 + b \cdot 0,\; a \cdot 0 + b \cdot 1)] = [(a, b)] = x.
   $$
8. *Distributivity:*
   $$
   \begin{aligned}
   x(y + z) &= [(a, b)] \cdot [(c + e, d + f)] \\
   &= [(a(c + e) + b(d + f),\; a(d + f) + b(c + e))] \\
   &= [((ac + bd) + (ae + bf),\; (ad + bc) + (af + be))] \\
   &= [(ac + bd, ad + bc)] + [(ae + bf, af + be)] = xy + xz.
   \end{aligned}
   $$
9. *Nontriviality:* If $1_{\mathbb{Z}} = 0_{\mathbb{Z}}$, then $[(1, 0)] = [(0, 0)]$, so $1 + 0 = 0 + 0$, giving $S(0) = 0$ and contradicting the Peano axiom $\forall n \, (S(n) \neq 0)$. Hence $1_{\mathbb{Z}} \neq 0_{\mathbb{Z}}$.
10. *Zero-Product Property:* We prove the contrapositive. Suppose $x \neq 0_{\mathbb{Z}}$ and $y \neq 0_{\mathbb{Z}}$. By Proposition 8.1.4 (Canonical Representation), there exist $m, n \in \mathbb{N}^+$ such that $x \in \{ [(m, 0)], [(0, m)] \}$ and $y \in \{ [(n, 0)], [(0, n)] \}$. Computing $xy$ in all four combinations:
    - $[(m, 0)] \cdot [(n, 0)] = [(mn, 0)]$,
    - $[(m, 0)] \cdot [(0, n)] = [(0, mn)]$,
    - $[(0, m)] \cdot [(n, 0)] = [(0, mn)]$,
    - $[(0, m)] \cdot [(0, n)] = [(mn, 0)]$.

    Since $m, n \in \mathbb{N}^+$, the Zero-Product Property in $\mathbb{N}$ (Chapter 5) implies $mn \in \mathbb{N}^+$, so $mn \neq 0$. Thus $mn + 0 \neq 0 + 0$, which shows that neither $(mn, 0)$ nor $(0, mn)$ is equivalent to $(0, 0)$. In every case, $xy \neq 0_{\mathbb{Z}}$. Hence $xy = 0_{\mathbb{Z}}$ implies $x = 0_{\mathbb{Z}}$ or $y = 0_{\mathbb{Z}}$. $\blacksquare$

Once the ring axioms are established, every familiar sign rule—including the famous identity $(-1)(-1) = 1$—follows purely algebraically, without ever touching ordered pairs again! Even better, proving these identities for an *arbitrary* commutative ring with unity means we will have them ready for free in $\mathbb{Z}/m\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, and $\mathbb{C}$.

> [!theorem] Proposition 8.2.2 (Elementary Ring Identities and Multiplicative Cancellation)
> Let $(R, +, \cdot, 0, 1)$ be any commutative ring with unity (in particular, $\mathbb{Z}$). For all $x, y, z \in R$:
> 1. *Additive cancellation and uniqueness of inverses:* If $x + z = y + z$, then $x = y$. In particular, for each $x \in R$, there is a unique element $-x \in R$ with $x + (-x) = 0$.
> 2. *Multiplication by zero:* $x \cdot 0 = 0$.
> 3. *Double negation and negation of a sum:* $-(-x) = x$ and $-(x + y) = (-x) + (-y)$.
> 4. *Sign rules:* $(-x)y = -(xy) = x(-y)$ and $(-1)x = -x$.
> 5. *Product of negatives:* $(-x)(-y) = xy$; in particular, $(-1)(-1) = 1$.
> 6. *Multiplicative cancellation in integral domains:* If $R$ is an integral domain, $z \neq 0$, and $xz = yz$, then $x = y$.

**Proof:**
1. Suppose $x + z = y + z$. Adding $-z$ to both sides and using associativity, inverses, and the additive identity gives
   $$
   x = x + 0 = x + (z + (-z)) = (x + z) + (-z) = (y + z) + (-z) = y + (z + (-z)) = y + 0 = y.
   $$
   If $x + w = 0 = x + (-x)$, commutativity and additive cancellation immediately give $w = -x$.
2. By distributivity and $0 + 0 = 0$, we have $x \cdot 0 + 0 = x \cdot 0 = x \cdot (0 + 0) = x \cdot 0 + x \cdot 0$. Canceling $x \cdot 0$ by (1) yields $0 = x \cdot 0$.
3. Because $(-x) + x = x + (-x) = 0$, uniqueness of the additive inverse of $-x$ gives $-(-x) = x$. Similarly,
   $$
   (x + y) + ((-x) + (-y)) = (x + (-x)) + (y + (-y)) = 0 + 0 = 0,
   $$
   so uniqueness of additive inverses yields $-(x + y) = (-x) + (-y)$.
4. By distributivity and (2),
   $$
   xy + (-x)y = (x + (-x))y = 0 \cdot y = 0.
   $$
   By uniqueness of the additive inverse of $xy$, we get $(-x)y = -(xy)$. By commutativity, $x(-y) = (-y)x = -(yx) = -(xy)$. Setting $x = 1$ in $(-x)y = -(xy)$ and relabeling gives $(-1)x = -(1 \cdot x) = -x$.
5. Applying (4) twice and then (3):
   $$
   (-x)(-y) = -(x(-y)) = -(-(xy)) = xy.
   $$
   Taking $x = y = 1$ gives $(-1)(-1) = 1 \cdot 1 = 1$.
6. Assume $R$ is an integral domain, $z \neq 0$, and $xz = yz$. Adding $-(yz)$ to both sides and invoking (4) and distributivity gives
   $$
   0 = xz + (-(yz)) = xz + (-y)z = (x + (-y))z.
   $$
   Since $z \neq 0$ and $R$ has no zero divisors, we must have $x + (-y) = 0$. Adding $y$ to both sides yields $x = y$. $\blacksquare$

Pause and reflect on part (5): $(-1)(-1) = 1$ is not an arbitrary convention decreed by schoolteachers—it is an unavoidable logical consequence of distributivity and additive inverses!

## The Canonical Embedding $\mathbb{N} \hookrightarrow \mathbb{Z}$

Strictly speaking, as sets built in $\mathsf{ZF}$, $\mathbb{N}$ is not a subset of $\mathbb{Z}$: an element $n \in \mathbb{N}$ is a von Neumann ordinal, whereas an element of $\mathbb{Z}$ is an equivalence class of Kuratowski pairs of natural numbers. How, then, do we rigorously view $\mathbb{N}$ as sitting inside $\mathbb{Z}$? By exhibiting an injective structure-preserving map $\iota: \mathbb{N} \to \mathbb{Z}$.

> [!abstract] Definition: Canonical Embedding of $\mathbb{N}$ into $\mathbb{Z}$
> Define the **canonical embedding** $\iota: \mathbb{N} \to \mathbb{Z}$ by
> $$
> \iota(n) := [(n, 0)] \qquad \text{for all } n \in \mathbb{N}.
> $$

> [!theorem] Proposition 8.2.3 (Properties of the Canonical Embedding)
> The map $\iota: \mathbb{N} \to \mathbb{Z}$ is injective and preserves $0$, $1$, addition, and multiplication; that is, for all $m, n \in \mathbb{N}$,
> 1. $\iota(0) = 0_{\mathbb{Z}}$ and $\iota(1) = 1_{\mathbb{Z}}$,
> 2. $\iota(m + n) = \iota(m) + \iota(n)$,
> 3. $\iota(m \cdot n) = \iota(m) \cdot \iota(n)$.

**Proof:**
- *Injectivity:* If $\iota(m) = \iota(n)$, then $[(m, 0)] = [(n, 0)]$, so $m + 0 = 0 + n$, which yields $m = n$.
- *Constants:* Directly by definition, $\iota(0) = [(0, 0)] = 0_{\mathbb{Z}}$ and $\iota(1) = [(1, 0)] = 1_{\mathbb{Z}}$.
- *Addition:* $\iota(m) + \iota(n) = [(m, 0)] + [(n, 0)] = [(m + n, 0 + 0)] = [(m + n, 0)] = \iota(m + n)$.
- *Multiplication:* $\iota(m) \cdot \iota(n) = [(m, 0)] \cdot [(n, 0)] = [(mn + 0 \cdot 0,\; m \cdot 0 + 0 \cdot n)] = [(mn, 0)] = \iota(mn)$. $\blacksquare$

Because $\iota$ is an injective semiring homomorphism (and as we shall verify momentarily, strictly order-preserving as well), the image $\iota[\mathbb{N}] \subseteq \mathbb{Z}$ is an exact, indistinguishable copy of $\mathbb{N}$ inside $\mathbb{Z}$. From this point forward, we adopt the standard **identification convention**: we identify each $n \in \mathbb{N}$ with $\iota(n) = [(n, 0)] \in \mathbb{Z}$, dropping the subscripts on $0_{\mathbb{Z}}$ and $1_{\mathbb{Z}}$ and writing $\mathbb{N} \subseteq \mathbb{Z}$. Under this identification,
$$
-n = -[(n, 0)] = [(0, n)],
$$
and for every pair $(a, b) \in \mathbb{N} \times \mathbb{N}$,
$$
[(a, b)] = [(a, 0)] + [(0, b)] = \iota(a) + (-\iota(b)) = a - b.
$$
Our original heuristic—that $[(a, b)]$ represents $a - b$—has now been elevated to a proven theorem inside $\mathbb{Z}$! Moreover, Proposition 8.1.4 now says simply that every integer $z \in \mathbb{Z}$ is uniquely either $n$ (for $n \in \mathbb{N}$) or $-n$ (for $n \in \mathbb{N}^+$).

## Ordering the Integers

Next we lift the linear order $\le_{\mathbb{N}}$ from $\mathbb{N}$ to $\mathbb{Z}$. Informally, we want $a - b \le c - d$, which becomes $a + d \le_{\mathbb{N}} b + c$ once we clear subtraction.

> [!abstract] Definition: Order Relation and Positive Cone on $\mathbb{Z}$
> Define the binary relation $\le$ on $\mathbb{Z}$ by
> $$
> [(a, b)] \le [(c, d)] \quad :\iff \quad a + d \le_{\mathbb{N}} b + c,
> $$
> and write $x < y$ if $x \le y$ and $x \neq y$. Define the **positive cone** of $\mathbb{Z}$ to be $\mathbb{Z}^+ := \iota[\mathbb{N}^+] = \{ [(n, 0)] : n \in \mathbb{N}^+ \}$.

In general, an integral domain $(R, +, \cdot, 0_R, 1_R)$ equipped with a total order $\le_R$ satisfying additive compatibility ($x \le_R y \implies x + z \le_R y + z$) and positive multiplicative compatibility ($x \le_R y \land 0_R \le_R z \implies xz \le_R yz$) is called an **ordered integral domain**. Let us prove that $(\mathbb{Z}, +, \cdot, \le)$ is an ordered integral domain—and in fact a *discrete* one.

> [!theorem] Theorem 8.2.4 (Well-Definedness and Ordered Integral Domain Axioms)
> The relation $\le$ on $\mathbb{Z}$ is well-defined and satisfies the following properties for all $x, y, z \in \mathbb{Z}$:
> 1. **Order-Preserving Embedding:** For all $m, n \in \mathbb{N}$, $m \le_{\mathbb{N}} n \iff \iota(m) \le \iota(n)$ and $m <_{\mathbb{N}} n \iff \iota(m) < \iota(n)$.
> 2. **Positive Cone Characterization:** $x \le y \iff y - x \in \iota[\mathbb{N}]$, and $x < y \iff y - x \in \mathbb{Z}^+$. In particular, $0 < x \iff x \in \mathbb{Z}^+$, $\mathbb{Z}$ partitions into the three disjoint sets $-\mathbb{Z}^+$, $\{0\}$, and $\mathbb{Z}^+$, and $\mathbb{Z}^+$ is closed under addition and multiplication.
> 3. **Total Order and Trichotomy:** $\le$ is reflexive, antisymmetric, and transitive, and for all $x, y \in \mathbb{Z}$, exactly one of $x < y$, $x = y$, or $y < x$ holds.
> 4. **Additive Compatibility:** $x \le y \iff x + z \le y + z$, and $x < y \iff x + z < y + z$.
> 5. **Multiplicative Compatibility:** If $x \le y$ and $0 \le z$, then $xz \le yz$; if $x < y$ and $0 < z$, then $xz < yz$.
> 6. **Sign Reversal:** $x \le y \iff -y \le -x$ and $x < y \iff -y < -x$. More generally, if $x \le y$ and $z \le 0$, then $yz \le xz$; if $x < y$ and $z < 0$, then $yz < xz$.
> 7. **Nonnegativity of Squares:** $x^2 \ge 0$ for all $x \in \mathbb{Z}$, with $x^2 > 0$ whenever $x \neq 0$; in particular, $0 < 1$.
> 8. **Discreteness:** There is no integer $z \in \mathbb{Z}$ such that $x < z < x + 1$. Equivalently, $x < y \iff x + 1 \le y$.

**Proof:**
*Well-definedness:* Suppose $(a, b) \sim (a', b')$ and $(c, d) \sim (c', d')$, so $a + b' = b + a'$ and $c + d' = d + c'$. Assume $a + d \le_{\mathbb{N}} b + c$. Using associativity and commutativity in $\mathbb{N}$, observe the exact identity
$$
(b + c) + (a' + d') = (b + a') + (c + d') = (a + b') + (d + c') = (a + d) + (b' + c').
$$
Since $a + d \le_{\mathbb{N}} b + c$, adding $b' + c'$ to both sides (order compatibility of addition in $\mathbb{N}$, Chapter 5) yields
$$
(b + c) + (a' + d') = (a + d) + (b' + c') \le_{\mathbb{N}} (b + c) + (b' + c').
$$
By additive order cancellation in $\mathbb{N}$ (canceling $b + c$), we conclude $a' + d' \le_{\mathbb{N}} b' + c'$. By symmetry of $\sim$, the converse implication holds identically. Hence $\le$ depends only on the equivalence classes.

Now we verify (1)–(8):

1. For $m, n \in \mathbb{N}$, $\iota(m) \le \iota(n) \iff [(m, 0)] \le [(n, 0)] \iff m + 0 \le_{\mathbb{N}} 0 + n \iff m \le_{\mathbb{N}} n$. Since $\iota$ is injective, $m <_{\mathbb{N}} n \iff \iota(m) < \iota(n)$.
2. Write $x = [(a, b)]$ and $y = [(c, d)]$, so $y - x = [(c + b, d + a)]$. Then
   $$
   \begin{aligned}
   x \le y &\iff a + d \le_{\mathbb{N}} b + c \\
   &\iff \exists n \in \mathbb{N} \; (a + d + n = b + c) \\
   &\iff \exists n \in \mathbb{N} \; ((c + b, d + a) \sim (n, 0)) \\
   &\iff y - x \in \iota[\mathbb{N}].
   \end{aligned}
   $$
   Similarly, $x < y \iff a + d <_{\mathbb{N}} b + c \iff \exists n \in \mathbb{N}^+ \, (a + d + n = b + c) \iff y - x \in \iota[\mathbb{N}^+] = \mathbb{Z}^+$. Setting $x = 0$ gives $0 < y \iff y \in \mathbb{Z}^+$. By Proposition 8.1.4, $\mathbb{Z}$ is the disjoint union of $-\mathbb{Z}^+$, $\{0\}$, and $\mathbb{Z}^+$. Because $\iota$ preserves $+$ and $\cdot$ and $\mathbb{N}^+$ is closed under $+$ and $\cdot$, $\mathbb{Z}^+$ is closed under addition and multiplication.
3. Using (2), every total-order axiom drops out cleanly:
   - *Reflexivity:* $x - x = 0 \in \iota[\mathbb{N}]$, so $x \le x$.
   - *Antisymmetry:* If $x \le y$ and $y \le x$, then $y - x \in \iota[\mathbb{N}]$ and $-(y - x) = x - y \in \iota[\mathbb{N}]$. Since $\iota[\mathbb{N}] = \{0\} \cup \mathbb{Z}^+$ is disjoint from $-\mathbb{Z}^+$, we cannot have $y - x \in \mathbb{Z}^+$; hence $y - x = 0$, i.e., $x = y$.
   - *Transitivity:* If $x \le y$ and $y \le z$, then $y - x \in \iota[\mathbb{N}]$ and $z - y \in \iota[\mathbb{N}]$. Since $\iota[\mathbb{N}]$ is closed under addition, $z - x = (z - y) + (y - x) \in \iota[\mathbb{N}]$, so $x \le z$.
   - *Trichotomy:* For any $x, y \in \mathbb{Z}$, $y - x$ lies in exactly one of $\mathbb{Z}^+$, $\{0\}$, or $-\mathbb{Z}^+$, corresponding respectively to $x < y$, $x = y$, and $y < x$ (since $y - x \in -\mathbb{Z}^+ \iff x - y \in \mathbb{Z}^+$).
4. Since $(y + z) - (x + z) = y - x$, (2) immediately gives $x \le y \iff x + z \le y + z$ and $x < y \iff x + z < y + z$.
5. If $x \le y$ and $0 \le z$, then $y - x \in \iota[\mathbb{N}]$ and $z \in \iota[\mathbb{N}]$, so $yz - xz = (y - x)z \in \iota[\mathbb{N}]$, giving $xz \le yz$. If $x < y$ and $0 < z$, then $y - x \in \mathbb{Z}^+$ and $z \in \mathbb{Z}^+$, so $yz - xz = (y - x)z \in \mathbb{Z}^+$, giving $xz < yz$.
6. Observe that $(-x) - (-y) = y - x$, so by (2), $x \le y \iff -y \le -x$ and $x < y \iff -y < -x$. If $x \le y$ and $z \le 0$, then $0 \le -z$, so (5) gives $x(-z) \le y(-z)$, i.e., $-(xz) \le -(yz)$, which yields $yz \le xz$. Strict inequality follows identically.
7. If $x = 0$, then $x^2 = 0$. If $x > 0$, then $x \in \mathbb{Z}^+$, so $x^2 = x \cdot x \in \mathbb{Z}^+$, i.e., $x^2 > 0$. If $x < 0$, then $-x > 0$, so $x^2 = (-x)(-x) > 0$. Since $1 \neq 0$, we obtain $1 = 1^2 > 0$.
8. Suppose for contradiction that $x < z < x + 1$ for some $z \in \mathbb{Z}$. By (2), both $z - x$ and $(x + 1) - z$ lie in $\mathbb{Z}^+ = \iota[\mathbb{N}^+]$, so there exist $m, n \in \mathbb{N}^+$ with $z - x = \iota(m)$ and $(x + 1) - z = \iota(n)$. Adding these equations gives
   $$
   \iota(1) = 1 = (z - x) + ((x + 1) - z) = \iota(m) + \iota(n) = \iota(m + n).
   $$
   By injectivity of $\iota$, we get $m + n = 1$ in $\mathbb{N}$. Yet $m \ge 1$ and $n \ge 1$ imply $m + n \ge 1 + 1 = 2 > 1$, a contradiction. Therefore no integer lies strictly between $x$ and $x + 1$. Consequently, if $x < y$, then $y \not< x + 1$, so by trichotomy $x + 1 \le y$; conversely, $x + 1 \le y$ implies $x < x + 1 \le y$ (as $0 < 1 \implies x < x + 1$), so $x < y$. $\blacksquare$

Before turning to absolute value and Well-Ordering, let us pause to see how much mileage we get purely from the ordered integral domain axioms—properties that hold not only in $\mathbb{Z}$, but later in $\mathbb{Q}$ and $\mathbb{R}$ as well.

> [!example] Example: Universal Consequences of the Ordered Integral Domain Axioms
> Let $(R, +, \cdot, \le)$ be any ordered integral domain (with additive identity $0$ and multiplicative identity $1$). Prove directly from the ordered integral domain axioms that:
> 1. $0 < 1$,
> 2. for all $a, b \in R$, if $a^2 + b^2 = 0$, then $a = 0$ and $b = 0$,
> 3. the equation $x^2 + 1 = 0$ has no solution $x \in R$.

**Solution:**
First note that additive compatibility implies sign reversal in any ordered integral domain: if $u < v$, adding $-u - v$ to both sides yields $-v < -u$. In particular, $u < 0 \iff 0 < -u$.

1. First verify strict positivity of products: if $0 < u$ and $0 < v$, then $0 \le u$ and $0 \le v$ give $0 = 0 \cdot v \le uv$ by multiplicative compatibility, and since $R$ has no zero divisors, $uv \neq 0$, hence $0 < uv$. Now, since $R$ is an integral domain, $1 \neq 0$, so by trichotomy either $0 < 1$ or $1 < 0$. Suppose for contradiction that $1 < 0$. Then $0 < -1$, so applying strict positivity of products to $-1 > 0$ gives $0 < (-1)(-1) = 1$, contradicting our assumption $1 < 0$. Hence $0 < 1$.
2. For any $u \in R$, if $u > 0$, then $u^2 > 0$; if $u < 0$, then $-u > 0$, so $u^2 = (-u)^2 > 0$; and if $u = 0$, then $u^2 = 0$. Thus $u^2 \ge 0$ for every $u \in R$, with $u^2 > 0$ whenever $u \neq 0$. Now suppose $a^2 + b^2 = 0$. If $a \neq 0$, then $a^2 > 0$, and since $b^2 \ge 0$, additive compatibility gives $0 = a^2 + b^2 \ge a^2 + 0 = a^2 > 0$, contradicting irreflexivity of $<$. Thus $a = 0$, whence $b^2 = 0$, forcing $b = 0$ by the same argument.
3. If $x \in R$ satisfied $x^2 + 1 = 0$, then since $1 = 1^2$, part (2) applied to $a = x$ and $b = 1$ would force $1 = 0$, contradicting nontriviality of $R$. Therefore $x^2 + 1 = 0$ has no solution in any ordered integral domain. $\blacksquare$

This short proof already reveals something deep about future chapters: when we construct the complex numbers $\mathbb{C}$ in Chapter 11—where $i^2 + 1 = 0$ *does* have a solution—it will be impossible to equip $\mathbb{C}$ with any total order compatible with its ring operations!

## Absolute Value and the Well-Ordering Principle on $\mathbb{Z}$

The magnitude of an integer—ignoring its sign—is captured by the absolute value function, which maps $\mathbb{Z}$ back into $\mathbb{N}$.

> [!abstract] Definition: Absolute Value on $\mathbb{Z}$
> For each $x \in \mathbb{Z}$, define its **absolute value** $|x| \in \mathbb{N}$ by
> $$
> |x| := \begin{cases} x & \text{if } x \ge 0, \\ -x & \text{if } x < 0. \end{cases}
> $$

> [!theorem] Proposition 8.2.5 (Properties of Absolute Value and the Triangle Inequality)
> For all $x, y \in \mathbb{Z}$ and all $b \in \mathbb{N}$:
> 1. $|x| \ge 0$, with $|x| = 0 \iff x = 0$, and $|-x| = |x|$.
> 2. $-|x| \le x \le |x|$.
> 3. $|x| \le b \iff -b \le x \le b$.
> 4. *Multiplicativity:* $|xy| = |x| \cdot |y|$.
> 5. *Triangle Inequality:* $|x + y| \le |x| + |y|$.
> 6. *Reverse Triangle Inequality:* $\big| |x| - |y| \big| \le |x - y|$.

**Proof:**
1. If $x > 0$, then $|x| = x > 0$ and $-x < 0$, so $|-x| = -(-x) = x = |x|$. If $x = 0$, then $|0| = 0 = |-0|$. If $x < 0$, then $|x| = -x > 0$ and $-x > 0$, so $|-x| = -x = |x|$. In particular, $|x| = 0 \iff x = 0$.
2. If $x \ge 0$, then $-|x| = -x \le 0 \le x = |x|$. If $x < 0$, then $-|x| = -(-x) = x < 0 < -x = |x|$.
3. If $|x| \le b$, then $-b \le -|x|$ by sign reversal, so (2) gives $-b \le -|x| \le x \le |x| \le b$. Conversely, if $-b \le x \le b$, then both $x \le b$ and $-x \le b$; since $|x| \in \{x, -x\}$, we conclude $|x| \le b$.
4. If $x = 0$ or $y = 0$, both sides equal $0$. Otherwise, check the four sign combinations using Proposition 8.2.2(4)–(5):
   - $x > 0, y > 0$: $xy > 0$, so $|xy| = xy = |x||y|$.
   - $x > 0, y < 0$: $xy < 0$, so $|xy| = -(xy) = x(-y) = |x||y|$.
   - $x < 0, y > 0$: $xy < 0$, so $|xy| = -(xy) = (-x)y = |x||y|$.
   - $x < 0, y < 0$: $xy > 0$, so $|xy| = xy = (-x)(-y) = |x||y|$.
5. By (2), $-|x| \le x \le |x|$ and $-|y| \le y \le |y|$. Adding these inequalities (via additive compatibility) gives
   $$
   -(|x| + |y|) = (-|x|) + (-|y|) \le x + y \le |x| + |y|.
   $$
   Since $|x| + |y| \in \mathbb{N}$, applying (3) with $b = |x| + |y|$ yields $|x + y| \le |x| + |y|$.
6. Writing $x = (x - y) + y$ and applying (5) gives $|x| \le |x - y| + |y|$, so $|x| - |y| \le |x - y|$. Swapping the roles of $x$ and $y$ gives $|y| - |x| \le |y - x| = |-(x - y)| = |x - y|$, which by sign reversal means $-|x - y| \le |x| - |y|$. Applying (3) to $|x| - |y|$ with $b = |x - y| \in \mathbb{N}$ produces $\big| |x| - |y| \big| \le |x - y|$. $\blacksquare$

Unlike $\mathbb{N}$, the set $\mathbb{Z}$ as a whole is *not* well-ordered: for every $n \in \mathbb{Z}$, $n - 1 < n$, so $\mathbb{Z}$ has no least element. Yet the Well-Ordering Principle of $\mathbb{N}$ does not disappear—it holds for every nonempty subset of $\mathbb{Z}$ that possesses a floor.

> [!abstract] Definition: Bounded Below and Bounded Above
> A subset $S \subseteq \mathbb{Z}$ is **bounded below** if there exists $m \in \mathbb{Z}$ (called a **lower bound** of $S$) such that $m \le s$ for all $s \in S$. Similarly, $S$ is **bounded above** if there exists $M \in \mathbb{Z}$ (an **upper bound** of $S$) such that $s \le M$ for all $s \in S$.

> [!theorem] Theorem 8.2.6 (Well-Ordering Principle for $\mathbb{Z}$)
> Every nonempty subset $S \subseteq \mathbb{Z}$ that is bounded below has a unique least element; that is, there exists a unique $s_0 \in S$ such that $s_0 \le s$ for all $s \in S$.

**Proof:**
Let $S \subseteq \mathbb{Z}$ be nonempty, and let $m \in \mathbb{Z}$ be a lower bound for $S$. Define the shifted set
$$
T := \{ s - m : s \in S \}.
$$
For every $s \in S$, $m \le s$ implies $s - m \ge 0$, so $T \subseteq \mathbb{N}$ (under our identification $\mathbb{N} = \iota[\mathbb{N}]$). Since $S$ is nonempty, $T$ is a nonempty subset of $\mathbb{N}$. By the Well-Ordering Principle for $\mathbb{N}$ (Chapter 5), $T$ has a least element $t_0 \in T$.

By definition of $T$, there exists $s_0 \in S$ such that $t_0 = s_0 - m$. For any $s \in S$, we have $s - m \in T$, hence $s_0 - m = t_0 \le s - m$. Adding $m$ to both sides yields $s_0 \le s$. Thus $s_0$ is a least element of $S$. If $s_1 \in S$ is also a least element of $S$, then $s_0 \le s_1$ and $s_1 \le s_0$, so $s_0 = s_1$ by antisymmetry. $\blacksquare$

To see how discreteness, absolute value, and the Well-Ordering Principle for $\mathbb{Z}$ lock together in action, consider the integer counterpart to the Intermediate Value Theorem from calculus.

> [!example] Example: The Discrete Intermediate Value Theorem on $\mathbb{Z}$
> Let $f: \mathbb{Z} \to \mathbb{Z}$ be a function that changes by at most $1$ at each unit step; that is, $|f(n + 1) - f(n)| \le 1$ for all $n \in \mathbb{Z}$. Prove that if $a, b, c \in \mathbb{Z}$ satisfy $a < b$ and $f(a) < c < f(b)$, then there exists $m \in \mathbb{Z}$ with $a < m < b$ such that $f(m) = c$.

**Solution:**
Define the set of inputs in $[a, b]$ where $f$ has reached or passed the target value $c$:
$$
S := \{ n \in \mathbb{Z} : a \le n \le b \text{ and } f(n) \ge c \}.
$$
Since $a < b$ and $f(b) > c$, we have $b \in S$, so $S$ is nonempty. Moreover, every element $n \in S$ satisfies $n \ge a$, so $S$ is bounded below by $a$. By Theorem 8.2.6, $S$ has a least element $m \in S$.

First, note that $m \neq a$ because $f(a) < c$, so $a \notin S$. Since $a \le m$ and $m \neq a$, we have $a < m$, whence discreteness (Theorem 8.2.4(8)) yields $a \le m - 1 < m \le b$. Because $m$ is the *least* element of $S$ and $a \le m - 1 \le b$, we must have $m - 1 \notin S$, which forces $f(m - 1) < c$. Applying discreteness once more gives
$$
f(m - 1) + 1 \le c.
$$
On the other hand, by hypothesis $|f(m) - f(m - 1)| \le 1$, so Proposition 8.2.5(3) gives $f(m) - f(m - 1) \le 1$, i.e., $f(m) \le f(m - 1) + 1$. Combining this with $f(m - 1) + 1 \le c$ yields $f(m) \le c$. Yet $m \in S$ means $f(m) \ge c$. By antisymmetry, $f(m) = c$. Finally, since $f(b) > c = f(m)$, we have $m \neq b$, so $a < m < b$. $\blacksquare$

Notice why this proof works without a trace of real-number completeness: the "no-skipping" hypothesis $|f(n + 1) - f(n)| \le 1$ combined with the discreteness of $\mathbb{Z}$ forces the first crossing point $m$ to land *dead on* $c$.

> [!figure] Figure Placeholder: Figure 8.2 - Discrete Intermediate Value Theorem on $\mathbb{Z}$
> *Plot of an illustrative integer-valued sequence with step bound $|f(n + 1) - f(n)| \le 1$, illustrating how the first index $m = \min S$ entering $y \ge c$ is pinched between the threshold $c$ and $f(m - 1) + 1$ so that $f(m) = c$ exactly.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch08 - The Integers/fig_8_2_discrete_ivt/fig_8_2_discrete_ivt.webp`

## 8.2 Exercises

### Problem 8.2.1: Categoricity of the Integers

> [!abstract] Problem Statement
> Let $(R, +_R, \cdot_R, \le_R)$ be an ordered integral domain whose positive cone $R^+ := \{ r \in R : 0_R <_R r \}$ is well-ordered under $\le_R$.
>
> (a) Prove that $1_R$ is the least element of $R^+$.
>
> (b) Prove that there exists a **unique** order-preserving ring isomorphism $\Phi: \mathbb{Z} \to R$ (a bijection satisfying $\Phi(x + y) = \Phi(x) +_R \Phi(y)$, $\Phi(xy) = \Phi(x) \cdot_R \Phi(y)$, $\Phi(0) = 0_R$, $\Phi(1) = 1_R$, and $x \le y \iff \Phi(x) \le_R \Phi(y)$ for all $x, y \in \mathbb{Z}$).

### Problem 8.2.2: Rigidity of the Ring $\mathbb{Z}$

> [!abstract] Problem Statement
> A **ring homomorphism** $\varphi: \mathbb{Z} \to \mathbb{Z}$ is a map satisfying $\varphi(x + y) = \varphi(x) + \varphi(y)$ and $\varphi(xy) = \varphi(x)\varphi(y)$ for all $x, y \in \mathbb{Z}$ (without assuming a priori that $\varphi(1) = 1$). Prove that the only ring homomorphisms $\varphi: \mathbb{Z} \to \mathbb{Z}$ are the zero map $x \mapsto 0$ and the identity map $\mathrm{id}_{\mathbb{Z}}(x) = x$. Deduce that the only ring automorphism of $\mathbb{Z}$ is $\mathrm{id}_{\mathbb{Z}}$, and contrast this with Problem 8.1.6.

### Problem 8.2.3: Well-Ordering for Bounded-Above Subsets

> [!abstract] Problem Statement
> Prove that every nonempty subset $S \subseteq \mathbb{Z}$ that is bounded above has a unique greatest element. Deduce that a nonempty subset $S \subseteq \mathbb{Z}$ is finite if and only if it is both bounded below and bounded above.

### Problem 8.2.4: The Unit Group of $\mathbb{Z}$

> [!abstract] Problem Statement
> An integer $u \in \mathbb{Z}$ is called a **unit** if there exists $v \in \mathbb{Z}$ such that $uv = 1$. Prove that the set of units of $\mathbb{Z}$, denoted $\mathbb{Z}^\times$, is precisely $\{1, -1\}$.

### Problem 8.2.5: The Binomial Theorem in $\mathbb{Z}$

> [!abstract] Problem Statement
> For $n, k \in \mathbb{N}$ with $0 \le k \le n$, define the binomial coefficients recursively by $\binom{n}{0} = \binom{n}{n} = 1$ and $\binom{n + 1}{k} = \binom{n}{k - 1} + \binom{n}{k}$ for $1 \le k \le n$. Prove by induction on $n \in \mathbb{N}$ that for all $x, y \in \mathbb{Z}$,
> $$
> (x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k},
> $$
> with the convention $z^0 := 1$ for all $z \in \mathbb{Z}$. Deduce that $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$ for every $n \in \mathbb{N}^+$.

### Problem 8.2.6: Equality Cases of the Triangle Inequalities

> [!abstract] Problem Statement
> (a) Prove that for all $x, y \in \mathbb{Z}$, equality $|x + y| = |x| + |y|$ holds if and only if $xy \ge 0$.
>
> (b) Determine, with proof, necessary and sufficient conditions on $x, y \in \mathbb{Z}$ for equality $\big| |x| - |y| \big| = |x - y|$ to hold.

---

# 8.3 Divisibility, Greatest Common Divisors, and Bézout's Identity

Now we reap the true arithmetic harvest of constructing $\mathbb{Z}$. In Chapter 5, we proved Euclidean division and unique prime factorization inside $\mathbb{N}$, but working without subtraction forced delicate workarounds whenever we wanted to combine multiples. Inside $\mathbb{Z}$, additive inverses unlock the structural centerpiece of elementary number theory: **Bézout's Identity**, which transforms divisibility from a combinatorial puzzle into a clean algebraic theorem.

## The Euclidean Division Algorithm on $\mathbb{Z}$

We begin by lifting Euclidean division from $\mathbb{N}$ to all integers, handling every combination of signs for the dividend $a$ and nonzero divisor $b$ while insisting that the remainder remain nonnegative and strictly smaller than $|b|$.

> [!theorem] Theorem 8.3.1 (Euclidean Division Algorithm on $\mathbb{Z}$)
> For every $a \in \mathbb{Z}$ and every $b \in \mathbb{Z} \setminus \{0\}$, there exist **unique** integers $q, r \in \mathbb{Z}$ such that
> $$
> a = bq + r \qquad \text{and} \qquad 0 \le r < |b|.
> $$

**Proof:**
We establish existence first, splitting by the sign of $b$, and then prove uniqueness in full generality.

*Existence — Case 1 ($b > 0$):* Consider the set of nonnegative candidate remainders
$$
S := \{ a - bk : k \in \mathbb{Z} \text{ and } a - bk \ge 0 \}.
$$
We verify that $S$ is nonempty:
- If $a \ge 0$, take $k = 0$: then $a - b \cdot 0 = a \ge 0$, so $a \in S$.
- If $a < 0$, take $k = a$: since $b > 0$, discreteness (Theorem 8.2.4(8)) gives $b \ge 1$, so $b - 1 \ge 0$, while $-a > 0$; thus $a - ba = (-a)(b - 1) \ge 0$, so $a - ba \in S$.

Since $S$ is a nonempty subset of $\mathbb{Z}$ bounded below by $0$, Theorem 8.2.6 yields a least element $r \in S$. By definition of $S$, $r \ge 0$ and $r = a - bq$ for some $q \in \mathbb{Z}$, so $a = bq + r$. We claim $r < b = |b|$. Suppose for contradiction that $r \ge b$. Then $r - b \ge 0$, and
$$
r - b = (a - bq) - b = a - b(q + 1),
$$
so $r - b \in S$. Yet $b > 0$ implies $r - b < r$, contradicting the minimality of $r$ in $S$. Hence $0 \le r < b = |b|$.

*Existence — Case 2 ($b < 0$):* Then $-b = |b| > 0$. Applying Case 1 to $a$ and $-b$ produces integers $q', r \in \mathbb{Z}$ such that $a = (-b)q' + r$ and $0 \le r < -b = |b|$. Setting $q := -q'$ gives $a = bq + r$ with $0 \le r < |b|$.

*Uniqueness (for any $b \neq 0$):* Suppose $a = bq_1 + r_1 = bq_2 + r_2$ with $0 \le r_1, r_2 < |b|$. Rearranging yields $b(q_1 - q_2) = r_2 - r_1$, and taking absolute values (Proposition 8.2.5(4)) gives
$$
|b| \cdot |q_1 - q_2| = |r_2 - r_1|.
$$
Since $0 \le r_1 < |b|$ and $0 \le r_2 < |b|$, we have $-|b| < -r_1 \le r_2 - r_1 \le r_2 < |b|$, so $|r_2 - r_1| < |b|$. If $q_1 \neq q_2$, then $|q_1 - q_2| \ge 1$ by discreteness, forcing $|b| \cdot |q_1 - q_2| \ge |b| \cdot 1 = |b|$, a contradiction. Therefore $|q_1 - q_2| = 0$, so $q_1 = q_2$, and consequently $r_2 - r_1 = b \cdot 0 = 0$, i.e., $r_1 = r_2$. $\blacksquare$

> [!warning] Sign Caution for Negative Dividends
> The requirement $0 \le r < |b|$ means the remainder is *never* negative! For example, dividing $a = -7$ by $b = 3$ gives $-7 = 3(-3) + 2$ (quotient $q = -3$, remainder $r = 2$), **not** $-7 = 3(-2) + (-1)$. Similarly, dividing $a = -7$ by $b = -3$ gives $-7 = (-3)(3) + 2$ (quotient $q = 3$, remainder $r = 2$, since $0 \le 2 < |-3| = 3$).

> [!figure] Figure Placeholder: Figure 8.3 - Valid vs. Invalid Remainders in Euclidean Division ($a = -7$)
> *Stacked number lines comparing $b = 3$ and $b = -3$ for $a = -7$, showing why $0 \le r < |b|$ forces the valid jump rightward from $-9$ ($r = +2$) inside the half-open interval $[-9, -6)$ rather than leftward from $-6$ ($r = -1$).*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch08 - The Integers/fig_8_3_negative_euclidean_division/fig_8_3_negative_euclidean_division.webp`

## Divisibility, Greatest Common Divisors, and Bézout's Identity

With signs in play, divisibility behaves almost identically to divisibility in $\mathbb{N}$, with one crucial nuance: antisymmetry is replaced by equality *up to sign*.

> [!abstract] Definition: Divisibility and Associates in $\mathbb{Z}$
> Let $a, d \in \mathbb{Z}$. We say **$d$ divides $a$**, written $d \mid a$, if there exists $k \in \mathbb{Z}$ such that $a = dk$. Otherwise we write $d \nmid a$. Two integers $a, b \in \mathbb{Z}$ are called **associates** if $a \mid b$ and $b \mid a$.

> [!theorem] Proposition 8.3.2 (Elementary Properties of Divisibility)
> For all $a, b, c, d \in \mathbb{Z}$:
> 1. $d \mid 0$, $1 \mid a$, and $(-1) \mid a$; moreover, $0 \mid a \iff a = 0$.
> 2. *Reflexivity and Transitivity:* $a \mid a$, and if $a \mid b$ and $b \mid c$, then $a \mid c$.
> 3. *Linear Combinations:* If $d \mid a$ and $d \mid b$, then $d \mid (ax + by)$ for all $x, y \in \mathbb{Z}$.
> 4. *Sign Invariance and Bounding:* $d \mid a \iff |d| \mid |a|$. If $d \mid a$ and $a \neq 0$, then $1 \le |d| \le |a|$.
> 5. *Associates:* $a \mid b$ and $b \mid a$ if and only if $b = a$ or $b = -a$ (equivalently, $|a| = |b|$).

**Proof:**
1. $0 = d \cdot 0$, $a = 1 \cdot a$, and $a = (-1)(-a)$. Also $0 \mid a \iff \exists k \in \mathbb{Z} \, (a = 0 \cdot k) \iff a = 0$.
2. $a = a \cdot 1$. If $b = ak$ and $c = b\ell$, then $c = a(k\ell)$, so $a \mid c$.
3. If $a = dk$ and $b = d\ell$, then $ax + by = d(kx + \ell y)$, so $d \mid (ax + by)$.
4. If $a = dk$, then $|a| = |d||k|$, so $|d| \mid |a|$. Conversely, if $|a| = |d|m$, then $a = \pm |a| = d(\pm m)$, so $d \mid a$. If $a = dk$ with $a \neq 0$, then both $d \neq 0$ and $k \neq 0$, hence $|d| \ge 1$ and $|k| \ge 1$, giving $1 \le |d| = |d| \cdot 1 \le |d||k| = |a|$.
5. If $b = \pm a$, then $b = a(\pm 1)$ and $a = b(\pm 1)$, so $a \mid b$ and $b \mid a$. Conversely, suppose $a \mid b$ and $b \mid a$. If $a = 0$, then $0 \mid b$ forces $b = 0 = \pm a$. If $a \neq 0$, write $b = ak$ and $a = b\ell$; then $a \cdot 1 = a = a(k\ell)$, so multiplicative cancellation (Proposition 8.2.2(6)) yields $k\ell = 1$. Taking absolute values gives $|k||\ell| = 1$, with $|k|, |\ell| \ge 1$. If $|k| \ge 2$, then $|k||\ell| \ge 2 \cdot 1 = 2 > 1$, impossible; thus $|k| = 1$, so $k = \pm 1$ and $b = \pm a$. $\blacksquare$

Now let us define the greatest common divisor carefully. Rather than defining $\gcd(a, b)$ merely as the largest common divisor under $\le$, we define it by its **universal divisibility property**. Why? First, this definition seamlessly includes the boundary case $(a, b) = (0, 0)$ (yielding $\gcd(0, 0) = 0$, whereas there is no largest divisor of $0$ under $\le$!). Second, whenever $(a, b) \neq (0, 0)$, the universal divisibility property automatically forces $\gcd(a, b)$ to be the largest common divisor under $\le$, while also generalizing effortlessly to rings that carry no order relation at all.

> [!abstract] Definition: Greatest Common Divisor
> Let $a, b \in \mathbb{Z}$. A nonnegative integer $d \in \mathbb{N}$ is called a **greatest common divisor** of $a$ and $b$ if:
> 1. $d \mid a$ and $d \mid b$ ($d$ is a common divisor of $a$ and $b$), and
> 2. for every $c \in \mathbb{Z}$, if $c \mid a$ and $c \mid b$, then $c \mid d$ (the **universal divisibility property**).

Observe immediately that if a greatest common divisor of $a$ and $b$ exists, it is **unique**: if $d_1, d_2 \in \mathbb{N}$ both satisfy (1) and (2), then $d_1 \mid d_2$ and $d_2 \mid d_1$, so Proposition 8.3.2(5) gives $d_1 = \pm d_2$; since $d_1, d_2 \ge 0$, we obtain $d_1 = d_2$. We denote this unique nonnegative integer by $\gcd(a, b)$. Notice at once that $\gcd(0, 0) = 0$, since $0 \mid 0$ and every $c \in \mathbb{Z}$ satisfies $c \mid 0$.

For $(a, b) \neq (0, 0)$, does a greatest common divisor satisfying the universal divisibility property *actually exist*? Simply taking the largest common divisor under $\le$ does not immediately explain why every *other* common divisor must *divide* it! **Bézout's Identity** resolves both existence and the universal divisibility property in a single, astonishing stroke using Well-Ordering and Euclidean division.

> [!theorem] Theorem 8.3.3 (Bézout's Identity and Existence of $\gcd$)
> Let $a, b \in \mathbb{Z}$ be integers not both zero, and define the set of all integer linear combinations
> $$
> a\mathbb{Z} + b\mathbb{Z} := \{ ax + by : x, y \in \mathbb{Z} \}.
> $$
> Let $d$ be the least positive integer in $a\mathbb{Z} + b\mathbb{Z}$. Then:
> 1. $d = \gcd(a, b)$; in particular, $\gcd(a, b)$ exists, is strictly positive, and is the greatest common divisor of $a$ and $b$ under the order $\le$.
> 2. There exist integers $x, y \in \mathbb{Z}$ such that
>    $$
>    \gcd(a, b) = ax + by.
>    $$
> 3. $a\mathbb{Z} + b\mathbb{Z} = d\mathbb{Z} := \{ dk : k \in \mathbb{Z} \}$.

**Proof:**
Set $I := a\mathbb{Z} + b\mathbb{Z}$ and $I^+ := I \cap \mathbb{Z}^+ = \{ n \in I : n > 0 \}$. Since $a$ and $b$ are not both zero, either $a \neq 0$ (in which case $|a| = a \cdot (\pm 1) + b \cdot 0 \in I^+$) or $b \neq 0$ (in which case $|b| = a \cdot 0 + b \cdot (\pm 1) \in I^+$). Hence $I^+$ is a nonempty subset of $\mathbb{Z}$ bounded below by $1$. By Theorem 8.2.6 (Well-Ordering Principle), $I^+$ has a least element $d > 0$. Since $d \in I$, there exist $x_0, y_0 \in \mathbb{Z}$ such that
$$
d = ax_0 + by_0.
$$

We first prove claim (3): $I = d\mathbb{Z}$.
- *($d\mathbb{Z} \subseteq I$):* For any $k \in \mathbb{Z}$, $dk = (ax_0 + by_0)k = a(x_0 k) + b(y_0 k) \in I$.
- *($I \subseteq d\mathbb{Z}$):* Let $m = ax + by \in I$ be arbitrary. Since $d > 0$, Theorem 8.3.1 produces $q, r \in \mathbb{Z}$ with $m = dq + r$ and $0 \le r < d$. Solving for $r$ shows that $r$ is itself a linear combination of $a$ and $b$:
  $$
  r = m - dq = (ax + by) - (ax_0 + by_0)q = a(x - x_0 q) + b(y - y_0 q) \in I.
  $$
  If $r > 0$, then $r \in I^+$ and $r < d$, contradicting the minimality of $d$ in $I^+$. Therefore $r = 0$, so $m = dq \in d\mathbb{Z}$.

This establishes $a\mathbb{Z} + b\mathbb{Z} = d\mathbb{Z}$, proving both (3) and (2).

Finally, we verify (1): $d = \gcd(a, b)$.
- Since $a = a \cdot 1 + b \cdot 0 \in I = d\mathbb{Z}$ and $b = a \cdot 0 + b \cdot 1 \in I = d\mathbb{Z}$, we have $d \mid a$ and $d \mid b$.
- Suppose $c \in \mathbb{Z}$ satisfies $c \mid a$ and $c \mid b$. By Proposition 8.3.2(3), $c \mid (ax_0 + by_0) = d$.

Thus $d$ satisfies both axioms of the greatest common divisor, so $d = \gcd(a, b) > 0$. Moreover, for any common divisor $c$ of $a$ and $b$, $c \mid d$ and $d > 0$ imply $c \le |c| \le d$ by Proposition 8.3.2(4), confirming that $d$ is indeed the greatest common divisor under $\le$. $\blacksquare$

Pause to see why this theorem simply could not live in $\mathbb{N}$: the proof required subtracting $dq$ from $m$ to obtain $r = a(x - x_0 q) + b(y - y_0 q) \in I$! In $\mathbb{N}$, $\gcd(5, 3) = 1$, yet there are *no* natural numbers $x, y \in \mathbb{N}$ with $5x + 3y = 1$. Only inside $\mathbb{Z}$ do we have $5(2) + 3(-3) = 1$.

> [!note] Principal Ideal Domains
> In abstract algebra, a subset $I$ of a commutative ring $R$ that is closed under subtraction and under multiplication by arbitrary elements of $R$ is called an **ideal**. Theorem 8.3.3(3) shows that every ideal $a\mathbb{Z} + b\mathbb{Z}$ generated by two integers is actually generated by a *single* integer $d = \gcd(a, b)$. As we will prove in the second worked example of this section, *every* ideal (and even every additive subgroup!) of $\mathbb{Z}$ has the form $d\mathbb{Z}$—making $\mathbb{Z}$ the archetypal **Principal Ideal Domain (PID)**.

## The Euclidean Algorithm and Extended Euclidean Algorithm

Theorem 8.3.3 proves that $\gcd(a, b)$ and its Bézout coefficients $x, y$ *exist*, but Well-Ordering does not hand us a fast way to compute them. That constructive gap is filled by the **Euclidean Algorithm**, one of the oldest and fastest algorithms in mathematics.

> [!theorem] Lemma 8.3.4 (Euclidean Reduction Lemma)
> For all $a, b, q, r \in \mathbb{Z}$, if $a = bq + r$, then $\gcd(a, b) = \gcd(b, r)$. Furthermore, $\gcd(a, b) = \gcd(|a|, |b|)$ and $\gcd(a, 0) = |a|$.

**Proof:**
We show that the pair $(a, b)$ and the pair $(b, r)$ share the exact same set of common divisors.
- If $c \mid a$ and $c \mid b$, then $c \mid (a - bq) = r$ by Proposition 8.3.2(3), so $c$ is a common divisor of $b$ and $r$.
- Conversely, if $c \mid b$ and $c \mid r$, then $c \mid (bq + r) = a$, so $c$ is a common divisor of $a$ and $b$.

Because $\gcd$ is uniquely characterized by its set of common divisors, $\gcd(a, b) = \gcd(b, r)$. Likewise, $c \mid a \iff c \mid |a|$ gives $\gcd(a, b) = \gcd(|a|, |b|)$. Finally, the common divisors of $a$ and $0$ are simply all divisors of $a$; since $|a| \in \mathbb{N}$ divides $a$ and every divisor $c$ of $a$ divides $|a|$, we have $\gcd(a, 0) = |a|$. $\blacksquare$

> [!theorem] Theorem 8.3.5 (The Euclidean Algorithm and Extended Euclidean Algorithm)
> Let $a, b \in \mathbb{Z}$ with $b \neq 0$. Set $r_0 := |a|$ and $r_1 := |b|$, and recursively apply the Euclidean Division Algorithm as long as $r_k > 0$:
> $$
> r_{k-1} = r_k q_k + r_{k+1}, \qquad 0 \le r_{k+1} < r_k \qquad (k = 1, 2, \dots).
> $$
> Then:
> 1. *(Termination):* There exists a unique index $n \ge 1$ such that $r_n > 0$ and $r_{n+1} = 0$.
> 2. *(Correctness):* The last nonzero remainder satisfies $r_n = \gcd(a, b)$.
> 3. *(Extended Euclidean Algorithm):* Choose signs $s_a, s_b \in \{1, -1\}$ such that $|a| = s_a a$ and $|b| = s_b b$ (taking $s_a = 1$ if $a = 0$), and define sequences $(x_k)$ and $(y_k)$ recursively by
>    $$
>    (x_0, y_0) := (s_a, 0), \qquad (x_1, y_1) := (0, s_b),
>    $$
>    $$
>    x_{k+1} := x_{k-1} - q_k x_k, \qquad y_{k+1} := y_{k-1} - q_k y_k \qquad (1 \le k \le n).
>    $$
>    Then $r_k = a x_k + b y_k$ for all $0 \le k \le n + 1$; in particular, $a x_n + b y_n = \gcd(a, b)$.

**Proof:**
1. Suppose for contradiction that $r_k > 0$ for every $k \ge 1$. Then the nonempty set $R := \{ r_k : k \ge 1 \} \subseteq \mathbb{N}$ has a least element $r_m \in R$ by Well-Ordering. Yet since $r_m > 0$, the next division step produces $r_{m+1} \in R$ with $r_{m+1} < r_m$, contradicting the minimality of $r_m$. Hence there is a least index $n \ge 1$ such that $r_{n+1} = 0$ (and $r_n > 0$).
2. Applying Lemma 8.3.4 repeatedly (formally by induction on $k$ from $1$ to $n$) gives
   $$
   \gcd(a, b) = \gcd(|a|, |b|) = \gcd(r_0, r_1) = \gcd(r_1, r_2) = \cdots = \gcd(r_n, r_{n+1}) = \gcd(r_n, 0) = r_n.
   $$
3. We prove $r_k = a x_k + b y_k$ for $0 \le k \le n + 1$ by strong induction on $k$. For the base cases:
   - $k = 0$: $a x_0 + b y_0 = s_a a + 0 = |a| = r_0$.
   - $k = 1$: $a x_1 + b y_1 = 0 + s_b b = |b| = r_1$.

   For the inductive step, assume $r_{k-1} = a x_{k-1} + b y_{k-1}$ and $r_k = a x_k + b y_k$ for some $1 \le k \le n$. Then
   $$
   \begin{aligned}
   a x_{k+1} + b y_{k+1} &= a(x_{k-1} - q_k x_k) + b(y_{k-1} - q_k y_k) \\
   &= (a x_{k-1} + b y_{k-1}) - q_k (a x_k + b y_k) \\
   &= r_{k-1} - q_k r_k = r_{k+1}.
   \end{aligned}
   $$
   Setting $k = n$ yields $a x_n + b y_n = r_n = \gcd(a, b)$. $\blacksquare$

## Coprimality, Euclid's Lemma, and Unique Factorization in $\mathbb{Z}$

Perhaps the single most important special case of Bézout's Identity occurs when two integers share no common positive divisor other than $1$.

> [!abstract] Definition: Coprime Integers
> Two integers $a, b \in \mathbb{Z}$ are **coprime** (or **relatively prime**) if $\gcd(a, b) = 1$.

> [!theorem] Corollary 8.3.6 (Bézout Characterization of Coprimality)
> Two integers $a, b \in \mathbb{Z}$ are coprime if and only if there exist $x, y \in \mathbb{Z}$ such that $ax + by = 1$.

**Proof:**
$(\Rightarrow)$ Immediate from Theorem 8.3.3(2).
$(\Leftarrow)$ Suppose $ax + by = 1$ for some $x, y \in \mathbb{Z}$. Then $a$ and $b$ cannot both be $0$ (otherwise $0 = 1$). Let $d := \gcd(a, b) > 0$. Since $d \mid a$ and $d \mid b$, Proposition 8.3.2(3) gives $d \mid (ax + by) = 1$. By Proposition 8.3.2(4), $1 \le d \le 1$, so $d = 1$. $\blacksquare$

Look how effortlessly Bézout's Identity collapses **Euclid's Lemma**—and its far-reaching generalization to arbitrary coprime integers—into three lines!

> [!theorem] Theorem 8.3.7 (Generalized Euclid's Lemma)
> Let $a, b, c \in \mathbb{Z}$. If $\gcd(a, b) = 1$ and $a \mid bc$, then $a \mid c$.
>
> In particular, if $p \in \mathbb{N}$ is prime and $p \mid bc$, then $p \mid b$ or $p \mid c$.

**Proof:**
Since $\gcd(a, b) = 1$, Corollary 8.3.6 gives integers $x, y \in \mathbb{Z}$ such that $ax + by = 1$. Multiplying both sides by $c$ yields
$$
acx + bcy = c.
$$
Clearly $a \mid acx$, and since $a \mid bc$, we also have $a \mid bcy$. By Proposition 8.3.2(3), $a \mid (acx + bcy) = c$.

For the prime case, recall that a positive prime $p \ge 2$ has only two positive divisors, $1$ and $p$. Hence $\gcd(p, b) \in \{1, p\}$. If $p \nmid b$, then $\gcd(p, b) = 1$, so the first claim forces $p \mid c$. $\blacksquare$

Compare that three-line proof with the sign-restricted argument we had to navigate in $\mathbb{N}$ in Chapter 5: additive inverses turn Euclid's Lemma into a single distributive identity! We can now state and prove Unique Factorization for all nonzero integers outside $\{-1, 1\}$.

> [!theorem] Theorem 8.3.8 (Unique Factorization in $\mathbb{Z}$)
> Every integer $n \in \mathbb{Z} \setminus \{0, 1, -1\}$ can be written in the form
> $$
> n = \varepsilon \, p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k},
> $$
> where $\varepsilon \in \{1, -1\}$, $k \ge 1$, $p_1 < p_2 < \cdots < p_k$ are positive primes, and $e_1, \dots, e_k \in \mathbb{N}^+$. Moreover, this factorization is **unique**: the sign $\varepsilon$, the number of primes $k$, the primes $p_i$, and the exponents $e_i$ are all uniquely determined by $n$.

**Proof:**
Let $\varepsilon := 1$ if $n > 0$ and $\varepsilon := -1$ if $n < 0$, so that $n = \varepsilon |n|$. Since $n \notin \{0, 1, -1\}$, we have $|n| \in \mathbb{N}$ with $|n| \ge 2$. By the Fundamental Theorem of Arithmetic on $\mathbb{N}$ (Chapter 5)—which also follows directly by strong induction and Theorem 8.3.7—$|n|$ admits a unique prime factorization $|n| = p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k}$ with $p_1 < p_2 < \cdots < p_k$ prime and $e_i \in \mathbb{N}^+$. Multiplying by $\varepsilon$ gives existence.

For uniqueness, suppose
$$
n = \varepsilon \, p_1^{e_1} \cdots p_k^{e_k} = \varepsilon' \, q_1^{f_1} \cdots q_m^{f_m}
$$
are two such representations. Because every product of positive primes is strictly positive, the sign of $n$ agrees with both $\varepsilon$ and $\varepsilon'$, forcing $\varepsilon = \varepsilon'$. Multiplying both sides by $\varepsilon$ (using $\varepsilon^2 = 1$) yields $p_1^{e_1} \cdots p_k^{e_k} = q_1^{f_1} \cdots q_m^{f_m} = |n|$ in $\mathbb{N}$. By uniqueness of prime factorization in $\mathbb{N}$, we conclude $k = m$, $p_i = q_i$, and $e_i = f_i$ for all $1 \le i \le k$. $\blacksquare$

In ring-theoretic terms, pulling out the unit $\varepsilon \in \mathbb{Z}^\times = \{1, -1\}$ and insisting on positive primes $p_1 < \cdots < p_k$ chooses one canonical representative from each associate class $\{p, -p\}$.

Let us now put the Extended Euclidean Algorithm and the PID structure of $\mathbb{Z}$ to work in two substantive examples.

> [!example] Example: Executing the Extended Euclidean Algorithm and Solving a Linear Diophantine Equation
> Compute $d = \gcd(252, 198)$, find integers $x_0, y_0 \in \mathbb{Z}$ satisfying $252 x_0 + 198 y_0 = d$, and determine **all** integer solutions $(x, y) \in \mathbb{Z} \times \mathbb{Z}$ to the linear Diophantine equation
> $$
> 252x + 198y = 54.
> $$

**Solution:**
We execute the Euclidean Algorithm starting from $r_0 = 252$ and $r_1 = 198$:
$$
\begin{aligned}
252 &= 198 \cdot 1 + 54, \\
198 &= 54 \cdot 3 + 36, \\
54 &= 36 \cdot 1 + 18, \\
36 &= 18 \cdot 2 + 0.
\end{aligned}
$$
The last nonzero remainder is $r_4 = 18$, so $d = \gcd(252, 198) = 18$.

To compute Bézout coefficients, we can either run the forward recurrence of Theorem 8.3.5(3) or back-substitute from the second-to-last equation. Let us verify both! Running the forward recurrence $(x_{k+1}, y_{k+1}) = (x_{k-1} - q_k x_k,\; y_{k-1} - q_k y_k)$ produces:

| Step $k$ | Remainder $r_k$ | Quotient $q_k$ | $x_k$ | $y_k$ | Verification $252 x_k + 198 y_k$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $0$ | $252$ | — | $1$ | $0$ | $252(1) + 198(0) = 252$ |
| $1$ | $198$ | $1$ | $0$ | $1$ | $252(0) + 198(1) = 198$ |
| $2$ | $54$ | $3$ | $1$ | $-1$ | $252(1) + 198(-1) = 54$ |
| $3$ | $36$ | $1$ | $-3$ | $4$ | $252(-3) + 198(4) = 36$ |
| $4$ | $18$ | $2$ | $4$ | $-5$ | $252(4) + 198(-5) = 18$ |

Thus $(x_0, y_0) = (4, -5)$ satisfies $252(4) + 198(-5) = 1008 - 990 = 18$. (Back-substitution confirms this: $18 = 54 - 36 = 54 - (198 - 3 \cdot 54) = 4 \cdot 54 - 198 = 4(252 - 198) - 198 = 4 \cdot 252 - 5 \cdot 198$.)

Now we solve $252x + 198y = 54$. Since $54 = 3 \cdot 18$, multiplying our Bézout identity by $3$ yields a particular solution $(x_p, y_p) = (12, -15)$:
$$
252(12) + 198(-15) = 3024 - 2970 = 54.
$$
(Notice that row $k = 2$ of the table also handed us the simpler particular solution $(1, -1)$ directly!)

To find *all* solutions $(x, y) \in \mathbb{Z} \times \mathbb{Z}$, subtract the particular identity $252(12) + 198(-15) = 54$ from $252x + 198y = 54$:
$$
252(x - 12) + 198(y + 15) = 0.
$$
Factoring out $d = 18$ (noting $252 = 18 \cdot 14$ and $198 = 18 \cdot 11$) and canceling $18 \neq 0$ by Proposition 8.2.2(6) yields
$$
14(x - 12) = -11(y + 15).
$$
Thus $11 \mid 14(x - 12)$. Since $\gcd(11, 14) = 1$, Generalized Euclid's Lemma (Theorem 8.3.7) forces $11 \mid (x - 12)$. Hence there exists $t \in \mathbb{Z}$ such that $x - 12 = 11t$, i.e., $x = 12 + 11t$. Substituting into $14(11t) = -11(y + 15)$ and canceling $11 \neq 0$ gives $y + 15 = -14t$, i.e., $y = -15 - 14t$.

Conversely, for every $t \in \mathbb{Z}$,
$$
252(12 + 11t) + 198(-15 - 14t) = (3024 - 2970) + (2772 - 2772)t = 54.
$$
Therefore, the complete set of integer solutions is $\{ (12 + 11t,\; -15 - 14t) : t \in \mathbb{Z} \}$ (note that $t = -1$ recovers $(1, -1)$). $\blacksquare$

> [!figure] Figure Placeholder: Figure 8.4 - Euclidean Algorithm & Extended Coefficients for $\gcd(252, 198)$
> *Proportional bar animation stepping through repeated division of $252$ and $198$ down to $\gcd(252, 198) = 18$, subdividing both bars into $14 \times 18$ and $11 \times 18$, and tracking the extended Bézout coefficients to $252(4) + 198(-5) = 18$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch08 - The Integers/fig_8_4_euclidean_algorithm_252_198/fig_8_4_euclidean_algorithm_252_198.webm`

Our second worked example classifies every additive subgroup of $\mathbb{Z}$, demonstrating the full power of Well-Ordering plus Euclidean division.

> [!example] Example: Classification of Additive Subgroups of $\mathbb{Z}$
> A nonempty subset $H \subseteq \mathbb{Z}$ is called an **additive subgroup** of $\mathbb{Z}$ if $u - v \in H$ for all $u, v \in H$. Prove that every additive subgroup $H \subseteq \mathbb{Z}$ has the form
> $$
> H = d\mathbb{Z} := \{ dk : k \in \mathbb{Z} \}
> $$
> for a **unique** nonnegative integer $d \in \mathbb{N}$.

**Solution:**
First observe two immediate consequences of $H$ being nonempty and closed under subtraction:
- Picking any $u \in H$ gives $0 = u - u \in H$.
- For any $u \in H$, $-u = 0 - u \in H$; hence for any $u, v \in H$, $u + v = u - (-v) \in H$.

Now we split into two cases.

*Case 1 ($H = \{0\}$):* Setting $d := 0$ gives $0\mathbb{Z} = \{0\} = H$.

*Case 2 ($H \neq \{0\}$):* Choose $u \in H \setminus \{0\}$. Since both $u$ and $-u$ belong to $H$, we have $|u| \in H \cap \mathbb{Z}^+$. Thus $H^+ := H \cap \mathbb{Z}^+$ is nonempty and bounded below by $1$. By Theorem 8.2.6, $H^+$ has a least element $d \in \mathbb{N}^+$. We prove $H = d\mathbb{Z}$:
- *($d\mathbb{Z} \subseteq H$):* We first prove by induction on $k \in \mathbb{N}$ that $dk \in H$. For $k = 0$, $d \cdot 0 = 0 \in H$. Assuming $dk \in H$, closure under addition gives $d(k + 1) = dk + d \in H$. For $k < 0$, $-k \in \mathbb{N}^+$, so $d(-k) \in H$, and closure under negation gives $dk = -(d(-k)) \in H$. Thus $d\mathbb{Z} \subseteq H$.
- *($H \subseteq d\mathbb{Z}$):* Let $h \in H$ be arbitrary. By Theorem 8.3.1, there exist $q, r \in \mathbb{Z}$ such that $h = dq + r$ and $0 \le r < d$. Since $h \in H$ and $dq \in d\mathbb{Z} \subseteq H$, closure under subtraction gives $r = h - dq \in H$. If $r > 0$, then $r \in H^+$ with $r < d$, contradicting the minimality of $d$ in $H^+$. Hence $r = 0$, so $h = dq \in d\mathbb{Z}$.

*Uniqueness:* Suppose $d_1 \mathbb{Z} = d_2 \mathbb{Z}$ with $d_1, d_2 \in \mathbb{N}$. Then $d_1 = d_1 \cdot 1 \in d_2 \mathbb{Z}$ implies $d_2 \mid d_1$, and symmetrically $d_2 \in d_1 \mathbb{Z}$ implies $d_1 \mid d_2$. By Proposition 8.3.2(5), $d_1 = \pm d_2$; since $d_1, d_2 \ge 0$, we conclude $d_1 = d_2$. $\blacksquare$

Since every $d\mathbb{Z}$ is also closed under multiplication by arbitrary integers, the additive subgroups of $\mathbb{Z}$ coincide precisely with the ideals of $\mathbb{Z}$—and every single one is principal!

## 8.3 Exercises

### Problem 8.3.1: Complete Solution of Linear Diophantine Equations

> [!abstract] Problem Statement
> Let $a, b, c \in \mathbb{Z}$ with $(a, b) \neq (0, 0)$, and set $d := \gcd(a, b)$.
>
> (a) Prove that the linear Diophantine equation $ax + by = c$ has at least one integer solution $(x, y) \in \mathbb{Z} \times \mathbb{Z}$ if and only if $d \mid c$.
>
> (b) Assuming $d \mid c$ and letting $(x_0, y_0) \in \mathbb{Z} \times \mathbb{Z}$ be one particular solution, prove that the set of all integer solutions is
> $$
> \big\{ (x_0 + b' t,\; y_0 - a' t) : t \in \mathbb{Z} \big\},
> $$
> where $a', b' \in \mathbb{Z}$ are the unique integers satisfying $a = d a'$ and $b = d b'$.

### Problem 8.3.2: Least Common Multiples and the Product Identity

> [!abstract] Problem Statement
> Let $a, b \in \mathbb{Z}$. A nonnegative integer $m \in \mathbb{N}$ is called a **least common multiple** of $a$ and $b$ if $a \mid m$, $b \mid m$, and for every $c \in \mathbb{Z}$, $(a \mid c \land b \mid c) \implies m \mid c$.
>
> (a) Prove that every pair of integers $a, b \in \mathbb{Z}$ has a unique least common multiple, denoted $\mathrm{lcm}(a, b)$, and determine $\mathrm{lcm}(a, 0)$.
>
> (b) Prove that for all $a, b \in \mathbb{Z}$,
> $$
> \gcd(a, b) \cdot \mathrm{lcm}(a, b) = |ab|.
> $$

### Problem 8.3.3: Pairwise Coprime Divisors

> [!abstract] Problem Statement
> (a) Prove that if $a, b, c \in \mathbb{Z}$ satisfy $a \mid c$, $b \mid c$, and $\gcd(a, b) = 1$, then $ab \mid c$.
>
> (b) Let $k \in \mathbb{N}^+$, and let $m_1, m_2, \dots, m_k \in \mathbb{Z}$ be **pairwise coprime** (meaning $\gcd(m_i, m_j) = 1$ whenever $1 \le i < j \le k$). Prove by induction on $k$ that if $m_i \mid c$ for every $1 \le i \le k$, then $(m_1 m_2 \cdots m_k) \mid c$.

### Problem 8.3.4: Lamé's Complexity Bound for the Euclidean Algorithm

> [!abstract] Problem Statement
> Define the Fibonacci sequence $(F_n)_{n \in \mathbb{N}}$ recursively by $F_0 := 0$, $F_1 := 1$, and $F_{n + 2} := F_{n + 1} + F_n$ for all $n \in \mathbb{N}$. Suppose the Euclidean Algorithm (Theorem 8.3.5) applied to positive integers $a > b > 0$ terminates in exactly $n \ge 1$ division steps (so $r_0 = a$, $r_1 = b$, $r_n > 0$, and $r_{n + 1} = 0$).
>
> (a) Prove by induction on $j$ ($0 \le j \le n$) that $r_{n - j} \ge F_{j + 2}$, and deduce that $b \ge F_{n + 1}$ and $a \ge F_{n + 2}$.
>
> (b) Prove that $F_{m + 5} > 10 F_m$ for every $m \ge 2$, and deduce by induction on $k \in \mathbb{N}^+$ that $F_{5k + 2} > 10^k$.
>
> (c) Conclude **Lamé's Theorem**: if $b < 10^k$ (that is, $b$ has at most $k$ base-$10$ digits), then the Euclidean Algorithm performs at most $5k$ division steps.

### Problem 8.3.5: Greatest Common Divisor of Fibonacci Numbers

> [!abstract] Problem Statement
> Using the Fibonacci sequence $(F_n)_{n \in \mathbb{N}}$ from Problem 8.3.4:
>
> (a) Prove that $\gcd(F_n, F_{n + 1}) = 1$ for every $n \in \mathbb{N}$.
>
> (b) Prove that $F_{m + n} = F_{m - 1} F_n + F_m F_{n + 1}$ for all $m \in \mathbb{N}^+$ and $n \in \mathbb{N}$.
>
> (c) Deduce that $\gcd(F_m, F_n) = F_{\gcd(m, n)}$ for all $m, n \in \mathbb{N}$.

### Problem 8.3.6: Greatest Common Divisor of $a^m - 1$ and $a^n - 1$

> [!abstract] Problem Statement
> Let $a \in \mathbb{Z}$ with $a \ge 2$, and let $m, n \in \mathbb{N}^+$. Prove that
> $$
> \gcd(a^m - 1,\; a^n - 1) = a^{\gcd(m, n)} - 1.
> $$

---

# 8.4 Congruence Arithmetic and the Chinese Remainder Theorem

In Section 8.1, we used an equivalence relation on $\mathbb{N} \times \mathbb{N}$ to expand $\mathbb{N}$ into $\mathbb{Z}$. Now we run the quotient machine in the opposite direction: we impose a divisibility-based equivalence relation on $\mathbb{Z}$ to collapse the infinite ring of integers into a family of finite rings $\mathbb{Z}/m\mathbb{Z}$. This simple quotient construction leads rapidly to Fermat's Little Theorem, Euler's Totient Theorem, and the **Chinese Remainder Theorem**—the arithmetic engine behind Gödel's coding of finite sequences in Chapter 14.

## Congruence Modulo $m$ and the Quotient Ring $\mathbb{Z}/m\mathbb{Z}$

Often in arithmetic, we do not care about an integer's full size—only about its remainder upon division by a fixed positive modulus $m$. Gauss's congruence language captures this precisely by treating integers whose difference is divisible by $m$ as equivalent.

> [!abstract] Definition: Congruence Modulo $m$
> Fix $m \in \mathbb{N}^+$. For $a, b \in \mathbb{Z}$, we say **$a$ is congruent to $b$ modulo $m$**, written
> $$
> a \equiv b \pmod{m},
> $$
> if $m \mid (a - b)$.

> [!theorem] Proposition 8.4.1 (Congruence as a Ring Equivalence Relation)
> Fix $m \in \mathbb{N}^+$. Then:
> 1. The binary relation $\equiv_m$ on $\mathbb{Z}$ defined by $a \equiv_m b :\iff a \equiv b \pmod{m}$ is an equivalence relation.
> 2. $a \equiv b \pmod{m}$ if and only if $a$ and $b$ leave the same remainder upon Euclidean division by $m$.
> 3. *Ring Compatibility:* If $a \equiv a' \pmod{m}$ and $b \equiv b' \pmod{m}$, then
>    $$
>    a + b \equiv a' + b' \pmod{m} \qquad \text{and} \qquad ab \equiv a'b' \pmod{m}.
>    $$

**Proof:**
1. *Reflexivity:* $a - a = 0 = m \cdot 0$, so $m \mid (a - a)$.
   *Symmetry:* If $m \mid (a - b)$, then $m \mid -(a - b) = b - a$.
   *Transitivity:* If $m \mid (a - b)$ and $m \mid (b - c)$, then $m \mid ((a - b) + (b - c)) = a - c$ by Proposition 8.3.2(3).
2. By Theorem 8.3.1, write $a = mq_1 + r_1$ and $b = mq_2 + r_2$ with $0 \le r_1, r_2 < m$. Then
   $$
   a - b = m(q_1 - q_2) + (r_1 - r_2),
   $$
   so $m \mid (a - b) \iff m \mid (r_1 - r_2)$. Since $0 \le r_1, r_2 < m$, we have $|r_1 - r_2| < m$. If $r_1 - r_2 \neq 0$, Proposition 8.3.2(4) would require $m \le |r_1 - r_2| < m$, impossible. Hence $m \mid (r_1 - r_2) \iff r_1 - r_2 = 0 \iff r_1 = r_2$.
3. Write $a - a' = mk$ and $b - b' = m\ell$ with $k, \ell \in \mathbb{Z}$. Then $(a + b) - (a' + b') = (a - a') + (b - b') = m(k + \ell)$, so $a + b \equiv a' + b' \pmod{m}$. For multiplication, inserting and subtracting $a'b$ gives
   $$
   ab - a'b' = (ab - a'b) + (a'b - a'b') = (a - a')b + a'(b - b') = m(kb + a'\ell),
   $$
   so $ab \equiv a'b' \pmod{m}$. $\blacksquare$

Proposition 8.4.1(3) is the exact invariance condition required by Chapter 3's Universal Property of Quotients (Theorem 3.4.3) to push addition and multiplication down from $\mathbb{Z}$ onto the quotient set $\mathbb{Z}/\!\equiv_m$.

> [!abstract] Definition: The Quotient Ring $\mathbb{Z}/m\mathbb{Z}$
> For $m \in \mathbb{N}^+$, define the quotient set
> $$
> \mathbb{Z}/m\mathbb{Z} := \mathbb{Z}/\!\equiv_m \; = \big\{ [a]_m : a \in \mathbb{Z} \big\},
> $$
> where $[a]_m := \{ x \in \mathbb{Z} : x \equiv a \pmod{m} \} = \{ a + mk : k \in \mathbb{Z} \}$ is the **residue class** (or **congruence class**) of $a$ modulo $m$.

> [!theorem] Theorem 8.4.2 (Ring Structure and Cardinality of $\mathbb{Z}/m\mathbb{Z}$)
> For every $m \in \mathbb{N}^+$, there exist unique binary operations $+$ and $\cdot$ on $\mathbb{Z}/m\mathbb{Z}$ satisfying
> $$
> [a]_m + [b]_m = [a + b]_m \qquad \text{and} \qquad [a]_m \cdot [b]_m = [ab]_m
> $$
> for all $a, b \in \mathbb{Z}$. Under these operations, $(\mathbb{Z}/m\mathbb{Z}, +, \cdot, [0]_m, [1]_m)$ is a commutative ring with unity (with additive inverse $-[a]_m = [-a]_m$), the canonical projection $\pi_m: \mathbb{Z} \to \mathbb{Z}/m\mathbb{Z}$ given by $\pi_m(a) = [a]_m$ is a surjective ring homomorphism, and
> $$
> \mathbb{Z}/m\mathbb{Z} = \big\{ [0]_m, [1]_m, \dots, [m - 1]_m \big\}
> $$
> has cardinality exactly $m$.

**Proof:**
By Proposition 8.4.1(3), the maps $(a, b) \mapsto [a + b]_m$ and $(a, b) \mapsto [ab]_m$ from $\mathbb{Z} \times \mathbb{Z}$ to $\mathbb{Z}/m\mathbb{Z}$ respect the product equivalence relation of $\equiv_m$. Applying **Theorem 3.4.3 (Universal Property of Quotients)** (just as in Theorem 8.1.2) yields the unique well-defined operations $+$ and $\cdot$ on $\mathbb{Z}/m\mathbb{Z}$.

All eight axioms of a commutative ring with unity transfer immediately from $\mathbb{Z}$ via the defining formulas. For any $a, b, c \in \mathbb{Z}$:
- $([a]_m + [b]_m) + [c]_m = [(a + b) + c]_m = [a + (b + c)]_m = [a]_m + ([b]_m + [c]_m)$;
- $[a]_m + [b]_m = [a + b]_m = [b + a]_m = [b]_m + [a]_m$;
- $[a]_m + [0]_m = [a + 0]_m = [a]_m$ and $[a]_m + [-a]_m = [a + (-a)]_m = [0]_m$;
- $([a]_m [b]_m)[c]_m = [(ab)c]_m = [a(bc)]_m = [a]_m([b]_m [c]_m)$;
- $[a]_m [b]_m = [ab]_m = [ba]_m = [b]_m [a]_m$ and $[a]_m [1]_m = [a \cdot 1]_m = [a]_m$;
- $[a]_m([b]_m + [c]_m) = [a(b + c)]_m = [ab + ac]_m = [a]_m[b]_m + [a]_m[c]_m$.

The map $\pi_m(a) = [a]_m$ is surjective by definition of a quotient set, and preserves $+$, $\cdot$, $0$, and $1$ directly by the operation definitions. Finally, by Theorem 8.3.1 and Proposition 8.4.1(2), every $a \in \mathbb{Z}$ is congruent modulo $m$ to a unique remainder $r \in \{0, 1, \dots, m - 1\}$, so the map $r \mapsto [r]_m$ is a bijection from $\{0, 1, \dots, m - 1\}$ onto $\mathbb{Z}/m\mathbb{Z}$. Hence $|\mathbb{Z}/m\mathbb{Z}| = m$. $\blacksquare$

Notice that when $m = 1$, every integer is divisible by $1$, so $\mathbb{Z}/1\mathbb{Z} = \{[0]_1\}$ is the trivial zero ring with $[1]_1 = [0]_1$. For every $m \ge 2$, however, $m \nmid 1$, so $[1]_m \neq [0]_m$.

## Units, Fields, Fermat's Little Theorem, and Euler's Theorem

In $\mathbb{Z}$, almost no nonzero integer has a multiplicative inverse (only $1$ and $-1$). In $\mathbb{Z}/m\mathbb{Z}$, the landscape is far richer: for instance, in $\mathbb{Z}/5\mathbb{Z}$, every nonzero class is invertible ($[2]_5 [3]_5 = [6]_5 = [1]_5$ and $[4]_5 [4]_5 = [16]_5 = [1]_5$), whereas in $\mathbb{Z}/6\mathbb{Z}$, $[2]_6 [3]_6 = [6]_6 = [0]_6$, so $[2]_6$ and $[3]_6$ are zero divisors and cannot be invertible. Which residue classes are invertible, and when does $\mathbb{Z}/m\mathbb{Z}$ become a field?

> [!abstract] Definition: Units and Fields
> In a commutative ring with unity $(R, +, \cdot, 0_R, 1_R)$, an element $u \in R$ is called a **unit** (or **invertible**) if there exists $v \in R$ such that $uv = 1_R$. The set of all units of $R$ is denoted $R^\times$.
>
> A nontrivial commutative ring with unity ($1_R \neq 0_R$) in which every nonzero element is a unit (that is, $R^\times = R \setminus \{0_R\}$) is called a **field**.

Observe that the multiplicative inverse of a unit $u$ is unique (if $uv = 1_R = uw$, then $v = v(uw) = (vu)w = w$), so we denote it $u^{-1}$. Also note that $R^\times$ is always closed under multiplication (if $u, v \in R^\times$, then $(uv)(v^{-1}u^{-1}) = 1_R$), and every field is automatically an integral domain (if $xy = 0_R$ and $x \neq 0_R$, multiplying by $x^{-1}$ yields $y = 0_R$).

Bézout's Identity completely characterizes the units of $\mathbb{Z}/m\mathbb{Z}$ and the solvability of linear congruences.

> [!theorem] Theorem 8.4.3 (Units in $\mathbb{Z}/m\mathbb{Z}$, Prime Fields, and Linear Congruences)
> Let $m \in \mathbb{N}^+$ and $a, b \in \mathbb{Z}$.
> 1. $[a]_m \in (\mathbb{Z}/m\mathbb{Z})^\times$ if and only if $\gcd(a, m) = 1$.
> 2. For $m \ge 2$, the following three statements are equivalent:
>    - (i) $\mathbb{Z}/m\mathbb{Z}$ is a field;
>    - (ii) $\mathbb{Z}/m\mathbb{Z}$ is an integral domain;
>    - (iii) $m$ is prime.
> 3. *(Linear Congruences):* Setting $d := \gcd(a, m)$, the linear congruence $ax \equiv b \pmod{m}$ has a solution $x \in \mathbb{Z}$ if and only if $d \mid b$. When $d = 1$, the solution is unique modulo $m$.

**Proof:**
1. Follow the chain of equivalences:
   $$
   \begin{aligned}
   [a]_m \in (\mathbb{Z}/m\mathbb{Z})^\times &\iff \exists x \in \mathbb{Z} \; \big([a]_m [x]_m = [1]_m\big) \\
   &\iff \exists x \in \mathbb{Z} \; \big(m \mid (ax - 1)\big) \\
   &\iff \exists x, y \in \mathbb{Z} \; (ax + my = 1) \\
   &\iff \gcd(a, m) = 1,
   \end{aligned}
   $$
   where the final equivalence is Corollary 8.3.6.
2. We prove the cycle (i) $\implies$ (ii) $\implies$ (iii) $\implies$ (i):
   - *(i) $\implies$ (ii):* Every field is an integral domain, as observed above.
   - *(ii) $\implies$ (iii):* We prove the contrapositive. Suppose $m \ge 2$ is composite, so $m = rs$ for integers $1 < r, s < m$. Then $m \nmid r$ and $m \nmid s$, so $[r]_m \neq [0]_m$ and $[s]_m \neq [0]_m$, yet $[r]_m [s]_m = [rs]_m = [m]_m = [0]_m$. Hence $\mathbb{Z}/m\mathbb{Z}$ has zero divisors and is not an integral domain.
   - *(iii) $\implies$ (i):* Suppose $m = p$ is prime. Since $p \ge 2$, $[1]_p \neq [0]_p$. Let $[a]_p \in \mathbb{Z}/p\mathbb{Z}$ be any nonzero class, so $p \nmid a$. Because $p$ is prime, $\gcd(a, p) = 1$, so part (1) guarantees $[a]_p \in (\mathbb{Z}/p\mathbb{Z})^\times$. Thus $\mathbb{Z}/p\mathbb{Z}$ is a field.
3. Observe that $ax \equiv b \pmod{m}$ holds for some $x \in \mathbb{Z}$ if and only if there exist $x, y \in \mathbb{Z}$ such that $ax + my = b$, which says $b \in a\mathbb{Z} + m\mathbb{Z}$. By Theorem 8.3.3(3), $a\mathbb{Z} + m\mathbb{Z} = d\mathbb{Z}$, so this holds if and only if $d \mid b$. When $d = 1$, part (1) provides $[a]_m^{-1} \in (\mathbb{Z}/m\mathbb{Z})^\times$, and the congruence $[a]_m [x]_m = [b]_m$ is equivalent to $[x]_m = [a]_m^{-1} [b]_m$, determining a unique residue class modulo $m$. $\blacksquare$

Counting the units in $\mathbb{Z}/m\mathbb{Z}$ defines one of the most celebrated functions in number theory.

> [!abstract] Definition: Euler's Totient Function
> For every $m \in \mathbb{N}^+$, **Euler's totient function** $\varphi(m)$ is the number of units in $\mathbb{Z}/m\mathbb{Z}$:
> $$
> \varphi(m) := \big| (\mathbb{Z}/m\mathbb{Z})^\times \big| = \big| \{ r \in \mathbb{N} : 0 \le r < m \text{ and } \gcd(r, m) = 1 \} \big|.
> $$

In particular, $\varphi(1) = 1$ (since $\gcd(0, 1) = 1$, and $[0]_1 = [1]_1$ is its own inverse in $\mathbb{Z}/1\mathbb{Z}$), and for every prime $p$, $\varphi(p) = p - 1$ (every class $[1]_p, \dots, [p - 1]_p$ is a unit). Remarkably, simply permuting the finite set $(\mathbb{Z}/m\mathbb{Z})^\times$ by multiplication yields both Euler's Totient Theorem and Fermat's Little Theorem in a single self-contained stroke!

> [!theorem] Theorem 8.4.4 (Euler's Totient Theorem and Fermat's Little Theorem)
> 1. *(Euler's Totient Theorem):* For every $m \in \mathbb{N}^+$ and every $a \in \mathbb{Z}$ with $\gcd(a, m) = 1$,
>    $$
>    a^{\varphi(m)} \equiv 1 \pmod{m}.
>    $$
> 2. *(Fermat's Little Theorem):* Let $p$ be a prime and let $a \in \mathbb{Z}$. If $p \nmid a$, then
>    $$
>    a^{p - 1} \equiv 1 \pmod{p}.
>    $$
>    Moreover, for **every** $a \in \mathbb{Z}$ (whether or not $p \mid a$),
>    $$
>    a^p \equiv a \pmod{p}.
>    $$

**Proof:**
1. Write $U := (\mathbb{Z}/m\mathbb{Z})^\times = \{ u_1, u_2, \dots, u_k \}$, where $k = \varphi(m) \ge 1$. Since $\gcd(a, m) = 1$, Theorem 8.4.3(1) ensures $[a]_m \in U$, with inverse $[a]_m^{-1} \in U$. Define the multiplication map $L_a: U \to U$ by $L_a(u) := [a]_m u$ (which lands in $U$ because $U$ is closed under multiplication). This map is a bijection because it has an explicit two-sided inverse $L_{a^{-1}}: U \to U$, $u \mapsto [a]_m^{-1} u$:
   $$
   [a]_m^{-1}([a]_m u) = u \qquad \text{and} \qquad [a]_m([a]_m^{-1} u) = u \qquad \text{for all } u \in U.
   $$
   Consequently, as sets,
   $$
   \big\{ [a]_m u_1,\; [a]_m u_2,\; \dots,\; [a]_m u_k \big\} = \{ u_1, u_2, \dots, u_k \}.
   $$
   Multiplying all elements of this finite set together (the product is independent of order by commutativity and associativity of multiplication in $\mathbb{Z}/m\mathbb{Z}$) gives
   $$
   ([a]_m u_1)([a]_m u_2) \cdots ([a]_m u_k) = u_1 u_2 \cdots u_k.
   $$
   Grouping the $k = \varphi(m)$ copies of $[a]_m$ on the left yields
   $$
   [a]_m^{\varphi(m)} P = P, \qquad \text{where } P := u_1 u_2 \cdots u_k \in U.
   $$
   Because $P$ is a product of units, $P \in U$ has an inverse $P^{-1} \in U$. Multiplying both sides by $P^{-1}$ gives $[a]_m^{\varphi(m)} = [1]_m$, which is precisely $a^{\varphi(m)} \equiv 1 \pmod{m}$.
2. Let $p$ be prime. If $p \nmid a$, then $\gcd(a, p) = 1$ and $\varphi(p) = p - 1$, so part (1) directly yields $a^{p - 1} \equiv 1 \pmod{p}$; multiplying both sides by $a$ gives $a^p \equiv a \pmod{p}$. If $p \mid a$, then $a \equiv 0 \pmod{p}$, so $a^p \equiv 0^p = 0 \equiv a \pmod{p}$ as well. $\blacksquare$

## The Chinese Remainder Theorem

Now we arrive at the crowning theorem of Chapter 8. Suppose you are given several pairwise coprime moduli $m_1, m_2, \dots, m_k$ and an arbitrary target remainder $a_i$ for each modulus $m_i$. Can a single integer $x$ simultaneously hit *all* $k$ target remainders?

To state both the arithmetic form and the deeper structural (ring-isomorphism) form cleanly, recall two quick definitions:
- Given commutative rings with unity $R_1, \dots, R_k$, their **direct product ring** $R_1 \times \cdots \times R_k$ is the Cartesian product equipped with componentwise addition $(r_1, \dots, r_k) + (s_1, \dots, s_k) := (r_1 + s_1, \dots, r_k + s_k)$, componentwise multiplication $(r_1, \dots, r_k) \cdot (s_1, \dots, s_k) := (r_1 s_1, \dots, r_k s_k)$, additive identity $(0_{R_1}, \dots, 0_{R_k})$, and multiplicative identity $(1_{R_1}, \dots, 1_{R_k})$. (All eight ring axioms hold coordinate by coordinate.)
- A **ring isomorphism** between commutative rings with unity $R$ and $S$ is a bijection $\Psi: R \to S$ satisfying $\Psi(x + y) = \Psi(x) + \Psi(y)$, $\Psi(xy) = \Psi(x)\Psi(y)$, $\Psi(0_R) = 0_S$, and $\Psi(1_R) = 1_S$ for all $x, y \in R$.

> [!theorem] Theorem 8.4.5 (The Chinese Remainder Theorem — CRT)
> Let $m_1, m_2, \dots, m_k \in \mathbb{N}^+$ ($k \ge 1$) be **pairwise coprime** positive integers (meaning $\gcd(m_i, m_j) = 1$ for all $1 \le i < j \le k$), and set $M := m_1 m_2 \cdots m_k$.
> 1. *(Arithmetic Form):* For any integers $a_1, a_2, \dots, a_k \in \mathbb{Z}$, the simultaneous system of congruences
>    $$
>    \begin{cases}
>    x \equiv a_1 \pmod{m_1}, \\
>    x \equiv a_2 \pmod{m_2}, \\
>    \quad \vdots \\
>    x \equiv a_k \pmod{m_k}
>    \end{cases}
>    $$
>    admits a solution $x \in \mathbb{Z}$. Moreover, any two solutions $x, x' \in \mathbb{Z}$ satisfy $x \equiv x' \pmod{M}$ (in particular, there is a unique solution satisfying $0 \le x < M$).
> 2. *(Ring-Isomorphism Form):* The map
>    $$
>    \Psi: \mathbb{Z}/M\mathbb{Z} \longrightarrow \mathbb{Z}/m_1\mathbb{Z} \times \mathbb{Z}/m_2\mathbb{Z} \times \cdots \times \mathbb{Z}/m_k\mathbb{Z}
>    $$
>    defined by
>    $$
>    \Psi([x]_M) := \big([x]_{m_1},\; [x]_{m_2},\; \dots,\; [x]_{m_k}\big)
>    $$
>    is a well-defined **ring isomorphism**.

**Proof:**
We first establish two elementary coprimality facts so the proof is completely self-contained.

- *Claim A:* If $m, a, b \in \mathbb{Z}$ satisfy $\gcd(m, a) = 1$ and $\gcd(m, b) = 1$, then $\gcd(m, ab) = 1$.
  Indeed, by Corollary 8.3.6 there exist $x, y, u, v \in \mathbb{Z}$ with $mx + ay = 1$ and $mu + bv = 1$. Multiplying these two equations yields
  $$
  1 = (mx + ay)(mu + bv) = m(mxu + xbv + ayu) + (ab)(yv),
  $$
  so $\gcd(m, ab) = 1$ by Corollary 8.3.6. By induction on the number of factors, if $m$ is coprime to each of $n_1, \dots, n_r$, then $\gcd(m, n_1 \cdots n_r) = 1$.
- *Claim B:* If $m_1, \dots, m_k$ are pairwise coprime and $m_i \mid c$ for every $1 \le i \le k$, then $(m_1 \cdots m_k) \mid c$.
  We induct on $k \ge 1$. The case $k = 1$ is immediate. Assuming $(m_1 \cdots m_{k - 1}) \mid c$, write $c = (m_1 \cdots m_{k - 1})t$ for some $t \in \mathbb{Z}$. By Claim A, $\gcd(m_k, m_1 \cdots m_{k - 1}) = 1$. Since $m_k \mid c = (m_1 \cdots m_{k - 1})t$, Generalized Euclid's Lemma (Theorem 8.3.7) yields $m_k \mid t$, so $t = m_k s$ and $c = (m_1 \cdots m_k)s$.

Now we prove **(1) Arithmetic Form (Constructive Bézout Proof)**:
For each $i \in \{1, \dots, k\}$, define the complementary product (with empty product $= 1$ when $k = 1$)
$$
M_i := \prod_{\substack{1 \le j \le k \\ j \neq i}} m_j, \qquad \text{so that } M = m_i M_i.
$$
Because $m_i$ is coprime to every $m_j$ ($j \neq i$), Claim A implies $\gcd(M_i, m_i) = 1$. By Theorem 8.4.3(1) (equivalently Bézout's Identity), for each $i$ there exists an integer $y_i \in \mathbb{Z}$ such that
$$
M_i y_i \equiv 1 \pmod{m_i}.
$$
On the other hand, whenever $j \neq i$, the factor $m_j$ divides $M_i$, so
$$
M_i y_i \equiv 0 \pmod{m_j} \qquad \text{for all } j \neq i.
$$
Now assemble the candidate solution
$$
x := \sum_{i=1}^{k} a_i M_i y_i \in \mathbb{Z}.
$$
For any fixed $j \in \{1, \dots, k\}$, reducing $x$ modulo $m_j$ annihilates every summand with $i \neq j$ and leaves only $a_j$:
$$
x = a_j (M_j y_j) + \sum_{\substack{1 \le i \le k \\ i \neq j}} a_i (M_i y_i) \equiv a_j \cdot 1 + \sum_{i \neq j} a_i \cdot 0 = a_j \pmod{m_j}.
$$
Thus $x$ simultaneously solves all $k$ congruences.

For uniqueness modulo $M$: suppose $x, x' \in \mathbb{Z}$ are both solutions. Then for every $1 \le i \le k$, $x \equiv a_i \equiv x' \pmod{m_i}$, so $m_i \mid (x - x')$. By Claim B, $M = m_1 \cdots m_k \mid (x - x')$, hence $x \equiv x' \pmod{M}$. Conversely, if $x' \equiv x \pmod{M}$, then $m_i \mid M \mid (x' - x)$, so $x'$ also solves the system. By Theorem 8.3.1, the congruence class $[x]_M$ contains a unique integer in $\{0, 1, \dots, M - 1\}$.

Finally, we prove **(2) Ring-Isomorphism Form**:
- *Well-definedness:* Suppose $[x]_M = [x']_M$, so $M \mid (x - x')$. Since $m_i \mid M$ for every $1 \le i \le k$, transitivity of divisibility yields $m_i \mid (x - x')$, hence $[x]_{m_i} = [x']_{m_i}$ for all $i$. By Theorem 3.4.3, $\Psi$ is well-defined.
- *Ring homomorphism:* For all $[x]_M, [y]_M \in \mathbb{Z}/M\mathbb{Z}$,
  $$
  \begin{aligned}
  \Psi([x]_M + [y]_M) &= \Psi([x + y]_M) = \big([x + y]_{m_1}, \dots, [x + y]_{m_k}\big) \\
  &= \big([x]_{m_1}, \dots, [x]_{m_k}\big) + \big([y]_{m_1}, \dots, [y]_{m_k}\big) = \Psi([x]_M) + \Psi([y]_M),
  \end{aligned}
  $$
  and identically
  $$
  \Psi([x]_M [y]_M) = \Psi([xy]_M) = \big([xy]_{m_1}, \dots, [xy]_{m_k}\big) = \Psi([x]_M)\Psi([y]_M),
  $$
  with $\Psi([0]_M) = ([0]_{m_1}, \dots, [0]_{m_k})$ and $\Psi([1]_M) = ([1]_{m_1}, \dots, [1]_{m_k})$.
- *Bijectivity:* Given any tuple $([a_1]_{m_1}, \dots, [a_k]_{m_k})$ in the codomain, the solution $x$ constructed in part (1) satisfies $\Psi([x]_M) = ([a_1]_{m_1}, \dots, [a_k]_{m_k})$, proving $\Psi$ is surjective. If $\Psi([x]_M) = \Psi([x']_M)$, then $x \equiv x' \pmod{m_i}$ for all $i$, so the uniqueness half of part (1) gives $x \equiv x' \pmod{M}$, i.e., $[x]_M = [x']_M$, proving $\Psi$ is injective.

Therefore $\Psi$ is a ring isomorphism. $\blacksquare$

Pause and admire the structural elegance of what we just proved! The auxiliary elements $e_i := M_i y_i$ act as modular "indicator switches" ($e_i \equiv 1 \pmod{m_i}$ and $e_i \equiv 0 \pmod{m_j}$ for $j \neq i$)—the arithmetic analog of Lagrange interpolation polynomials—allowing us to synthesize any desired vector of remainders by taking the linear combination $\sum_{i=1}^k a_i e_i$. Even more, from the algebraic viewpoint, once we see that $\Psi$ is injective, notice that its finite domain $\mathbb{Z}/M\mathbb{Z}$ and finite codomain $\mathbb{Z}/m_1\mathbb{Z} \times \cdots \times \mathbb{Z}/m_k\mathbb{Z}$ have the *exact same cardinality* $M = m_1 m_2 \cdots m_k$, which would already guarantee surjectivity—yet the constructive Bézout proof hands us an explicit recipe for finding $x$!

> [!note] Bridge to Chapter 14: From the Chinese Remainder Theorem to Gödel's $\beta$-Function
> The Chinese Remainder Theorem is far more than a clever puzzle-solving tool; it is one of the load-bearing pillars of mathematical logic in this textbook.
>
> In Chapter 14, we will study formal arithmetic ($\mathsf{Q}$ and $\mathsf{PA}$) in the austere language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$, which contains symbols *only* for zero, successor, addition, multiplication, and order—no built-in symbol for finite tuples, exponentiation, or sequences. To prove his Incompleteness Theorems, Kurt Gödel needed a way for first-order arithmetic to represent **arbitrary finite sequences** of natural numbers $(a_0, a_1, \dots, a_{k-1})$—such as the finite sequence of Gödel numbers of formulas in a formal proof—using only a fixed number of integer parameters.
>
> Theorem 8.4.5 delivers exactly this miracle. Given *any* finite list $(a_0, a_1, \dots, a_{k-1}) \in \mathbb{N}^k$, one can choose a single positive integer $d$ large enough that the $k$ integers
> $$
> m_i := 1 + (i + 1)d \qquad (0 \le i < k)
> $$
> are **pairwise coprime** and satisfy $m_i > a_i$ for every $i$ (you will prove this exact lemma right here in Problem 8.4.3!). Theorem 8.4.5 then produces a *single* natural number $c$ solving
> $$
> c \equiv a_i \pmod{1 + (i + 1)d} \qquad \text{for every } 0 \le i < k.
> $$
> Because $0 \le a_i < 1 + (i + 1)d$, the uniqueness of Euclidean remainders (Theorem 8.3.1) guarantees that the $i$-th entry of the list is recovered simply by taking the remainder of $c$ modulo $1 + (i + 1)d$:
> $$
> \beta(c, d, i) := \mathrm{rem}\big(c,\; 1 + (i + 1)d\big) = a_i.
> $$
> In this way, a single pair of integers $(c, d)$ encodes an *arbitrarily long* finite sequence of numbers using nothing beyond addition, multiplication, and Euclidean division. That is **Gödel's $\beta$-function**, and the Chinese Remainder Theorem is what makes it work.

Let us close the chapter with two worked examples illustrating both the constructive arithmetic side and the powerful algebraic isomorphism side of Theorem 8.4.5.

> [!example] Example: Solving a Three-Modulus CRT System Constructively
> Find the unique integer $x$ with $0 \le x < 140$ satisfying the simultaneous system of congruences
> $$
> \begin{cases}
> x \equiv 3 \pmod{4}, \\
> x \equiv 2 \pmod{5}, \\
> x \equiv 4 \pmod{7},
> \end{cases}
> $$
> and describe all integer solutions.

**Solution:**
First verify the pairwise coprimality hypothesis: $\gcd(4, 5) = 1$, $\gcd(4, 7) = 1$, and $\gcd(5, 7) = 1$. (Notice that $m_1 = 4$ is composite—Theorem 8.4.5 requires pairwise coprimality, not primality!) The product modulus is $M = 4 \cdot 5 \cdot 7 = 140$.

Following the constructive proof of Theorem 8.4.5(1), we compute the complementary products $M_i$ and find an inverse $y_i$ of $M_i$ modulo $m_i$ for each $i \in \{1, 2, 3\}$:
- $m_1 = 4$: $M_1 = 5 \cdot 7 = 35 \equiv 3 \pmod{4}$. We need $3 y_1 \equiv 1 \pmod{4}$, which is solved by $y_1 = 3$ (check: $35 \cdot 3 = 105 = 4 \cdot 26 + 1$).
- $m_2 = 5$: $M_2 = 4 \cdot 7 = 28 \equiv 3 \pmod{5}$. We need $3 y_2 \equiv 1 \pmod{5}$, which is solved by $y_2 = 2$ (check: $28 \cdot 2 = 56 = 5 \cdot 11 + 1$).
- $m_3 = 7$: $M_3 = 4 \cdot 5 = 20 \equiv 6 \equiv -1 \pmod{7}$. We need $(-1) y_3 \equiv 1 \pmod{7}$, which is solved by $y_3 = -1$ (or equivalently $y_3 = 6$; check: $20 \cdot (-1) = -20 = 7(-3) + 1$).

Now assemble the solution $x_0 = a_1 M_1 y_1 + a_2 M_2 y_2 + a_3 M_3 y_3$:
$$
x_0 = 3(35)(3) + 2(28)(2) + 4(20)(-1) = 315 + 112 - 80 = 347.
$$
Dividing $347$ by $M = 140$ gives $347 = 140 \cdot 2 + 67$, so the unique solution in $\{0, 1, \dots, 139\}$ is $x = 67$.

Let us verify $x = 67$ directly against all three congruences:
- $67 = 4 \cdot 16 + 3 \equiv 3 \pmod{4}$,
- $67 = 5 \cdot 13 + 2 \equiv 2 \pmod{5}$,
- $67 = 7 \cdot 9 + 4 \equiv 4 \pmod{7}$.

By Theorem 8.4.5(1), the set of all integer solutions is $\{ 67 + 140k : k \in \mathbb{Z} \}$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 8.5 - Modular Indicator-Switch Synthesis for the CRT ($M = 4 \cdot 5 \cdot 7 = 140$)
> *Two-panel diagram pairing the orthogonal idempotent synthesis table ($3 \cdot 105 + 2 \cdot 56 + 4 \cdot (-20) = 347 \equiv 67 \pmod{140}$) with the ring isomorphism $\Psi : \mathbb{Z}/140\mathbb{Z} \to \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z} \times \mathbb{Z}/7\mathbb{Z}$ mapped onto three modular clock dials.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch08 - The Integers/fig_8_5_crt_indicator_switches/fig_8_5_crt_indicator_switches.webp`

Our final worked example showcases how the ring-isomorphism form of CRT proves a classic number-theoretic identity almost effortlessly—without a single messy inclusion-exclusion count!

> [!example] Example: Multiplicativity of Euler's Totient Function via CRT
> Prove directly from the ring-isomorphism form of the Chinese Remainder Theorem (Theorem 8.4.5(2)) that for all $m, n \in \mathbb{N}^+$ with $\gcd(m, n) = 1$,
> $$
> \varphi(mn) = \varphi(m)\varphi(n).
> $$

**Solution:**
Since $\gcd(m, n) = 1$, Theorem 8.4.5(2) gives a ring isomorphism
$$
\Psi: \mathbb{Z}/mn\mathbb{Z} \xrightarrow{\;\sim\;} \mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}, \qquad \Psi([x]_{mn}) = \big([x]_m, [x]_n\big).
$$
We make two general ring-theoretic observations:
1. *Every ring isomorphism $\Psi: R \to S$ restricts to a bijection between unit groups $R^\times \to S^\times$.* Indeed, if $u \in R^\times$ has inverse $v \in R$, then $\Psi(u)\Psi(v) = \Psi(uv) = \Psi(1_R) = 1_S$, so $\Psi(u) \in S^\times$. Conversely, because the inverse map $\Psi^{-1}: S \to R$ is also a ring isomorphism (verification: $\Psi(\Psi^{-1}(s_1) + \Psi^{-1}(s_2)) = s_1 + s_2$, and similarly for $\cdot, 0, 1$), any $w \in S^\times$ satisfies $\Psi^{-1}(w) \in R^\times$. Thus $\Psi$ maps $R^\times$ bijectively onto $S^\times$.
2. *In a direct product ring $R_1 \times R_2$, $(R_1 \times R_2)^\times = R_1^\times \times R_2^\times$.* Indeed, $(u_1, u_2) \in R_1 \times R_2$ has a multiplicative inverse $(v_1, v_2)$ if and only if $(u_1 v_1, u_2 v_2) = (1_{R_1}, 1_{R_2})$, which holds if and only if $u_1 v_1 = 1_{R_1}$ and $u_2 v_2 = 1_{R_2}$, i.e., $u_1 \in R_1^\times$ and $u_2 \in R_2^\times$.

Combining (1) and (2), $\Psi$ restricts to a bijection
$$
(\mathbb{Z}/mn\mathbb{Z})^\times \xrightarrow{\;\sim\;} (\mathbb{Z}/m\mathbb{Z})^\times \times (\mathbb{Z}/n\mathbb{Z})^\times.
$$
Taking cardinalities of these finite sets yields
$$
\varphi(mn) = \big| (\mathbb{Z}/mn\mathbb{Z})^\times \big| = \big| (\mathbb{Z}/m\mathbb{Z})^\times \big| \cdot \big| (\mathbb{Z}/n\mathbb{Z})^\times \big| = \varphi(m)\varphi(n).
$$
$\blacksquare$

In Problem 8.4.5, you will combine this multiplicativity identity with Unique Factorization (Theorem 8.3.8) to obtain a closed formula for $\varphi(n)$ for every positive integer $n$.

## 8.4 Exercises

### Problem 8.4.1: The Generalized Chinese Remainder Theorem

> [!abstract] Problem Statement
> Let $m_1, m_2, \dots, m_k \in \mathbb{N}^+$ be arbitrary positive integers (not necessarily pairwise coprime), and let $a_1, a_2, \dots, a_k \in \mathbb{Z}$.
>
> (a) For $k = 2$, prove that the system $x \equiv a_1 \pmod{m_1}$, $x \equiv a_2 \pmod{m_2}$ has a solution $x \in \mathbb{Z}$ if and only if $a_1 \equiv a_2 \pmod{\gcd(m_1, m_2)}$, and that when a solution exists, any two solutions are congruent modulo $\mathrm{lcm}(m_1, m_2)$.
>
> (b) Generalize to arbitrary $k \ge 2$: prove that the simultaneous system $x \equiv a_i \pmod{m_i}$ ($1 \le i \le k$) has a solution $x \in \mathbb{Z}$ if and only if $a_i \equiv a_j \pmod{\gcd(m_i, m_j)}$ for all $1 \le i < j \le k$, and that any two solutions are congruent modulo $\mathrm{lcm}(m_1, m_2, \dots, m_k)$ (defined as the unique positive generator of the additive subgroup $\bigcap_{i=1}^{k} m_i \mathbb{Z}$).

### Problem 8.4.2: Wilson's Theorem

> [!abstract] Problem Statement
> Prove **Wilson's Theorem**: an integer $p \ge 2$ is prime if and only if
> $$
> (p - 1)! \equiv -1 \pmod{p}.
> $$

### Problem 8.4.3: Pairwise Coprime Moduli for Gödel's $\beta$-Function

> [!abstract] Problem Statement
> Let $k \in \mathbb{N}^+$, and let $d \in \mathbb{N}^+$ be any positive multiple of $k!$ (for example, $d = s!$ for some $s \ge k$). Define the $k$ integers
> $$
> m_i := 1 + (i + 1)d \qquad \text{for } 0 \le i < k.
> $$
> (a) Prove that $m_0, m_1, \dots, m_{k-1}$ are **pairwise coprime**.
>
> (b) Given *any* finite sequence of natural numbers $(a_0, a_1, \dots, a_{k-1}) \in \mathbb{N}^k$, prove that there exist natural numbers $c, d \in \mathbb{N}$ (with $d \ge 1$) such that for every $0 \le i < k$, $a_i$ is the unique remainder of $c$ upon Euclidean division by $1 + (i + 1)d$.

### Problem 8.4.4: Square Roots of Unity Modulo $m$

> [!abstract] Problem Statement
> (a) Let $p$ be a prime. Prove that every integer solution to $x^2 \equiv 1 \pmod{p}$ satisfies either $x \equiv 1 \pmod{p}$ or $x \equiv -1 \pmod{p}$, and determine the exact number of distinct residue classes $[x]_p \in \mathbb{Z}/p\mathbb{Z}$ solving $[x]_p^2 = [1]_p$ when $p = 2$ and when $p$ is odd.
>
> (b) Let $m = p_1 p_2 \cdots p_r$ be a product of $r \ge 1$ distinct odd primes. Using Theorem 8.4.5(2), determine the exact number of residue classes $[x]_m \in \mathbb{Z}/m\mathbb{Z}$ satisfying $[x]_m^2 = [1]_m$.

### Problem 8.4.5: Closed Formula for Euler's Totient Function

> [!abstract] Problem Statement
> (a) Prove that for every prime $p$ and every exponent $e \in \mathbb{N}^+$,
> $$
> \varphi(p^e) = p^{e - 1}(p - 1).
> $$
> (b) Deduce that if $n \ge 2$ has unique prime factorization $n = p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k}$, then
> $$
> \varphi(n) = \prod_{i=1}^{k} p_i^{e_i - 1}(p_i - 1).
> $$
> (c) Prove that $\varphi(n)$ is even for every integer $n \ge 3$.

### Problem 8.4.6: Gauss's Divisor Sum Identity for $\varphi$

> [!abstract] Problem Statement
> Prove that for every positive integer $n \in \mathbb{N}^+$,
> $$
> \sum_{\substack{d \mid n \\ d > 0}} \varphi(d) = n.
> $$

---

# Skeleton Index

## 8.1 Constructing $\mathbb{Z}$ via Equivalence Classes

### Formal Differences and the Equivalence Relation
- Explain the algebraic motivation for extending $\mathbb{N}$ to $\mathbb{Z}$ using formal pairs in $\mathbb{N} \times \mathbb{N}$.
- Define the binary relation $\sim$ on $\mathbb{N} \times \mathbb{N}$ used to equate formal differences without presupposing subtraction.
- State and prove Proposition 8.1.1 (Equivalence Relation on $\mathbb{N} \times \mathbb{N}$), identifying which arithmetic property of $\mathbb{N}$ is essential for transitivity.
- Define the set of integers $\mathbb{Z}$ as a quotient set and explain why it exists as a set in $\mathsf{ZF}$.

### Arithmetic Operations and Well-Definedness
- Explain the well-definedness obligation when specifying operations on equivalence classes and its connection to Theorem 3.4.3 (Universal Property of Quotients).
- State and prove Theorem 8.1.2 (Well-Definedness of Integer Addition and Multiplication).
- **Worked Example:** Let $x = [(5, 2)]$ and $y = [(1, 4)]$ in $\mathbb{Z}$, and consider the alternative pairs $(8, 5)$ and $(3, 6)$. Verify that $(5, 2) \sim (8, 5)$ and $(1, 4) \sim (3, 6)$, compute $x \cdot y$ using both sets of representatives, and confirm directly that the resulting ordered pairs lie in the same equivalence class.
- **Worked Example:** Show that the candidate rule $[(a, b)] \star [(c, d)] := [(ac, bd)]$ does not define a well-defined binary operation on $\mathbb{Z}$.

### Identities, Additive Inverses, Subtraction, and Canonical Form
- Define $0_{\mathbb{Z}}$, $1_{\mathbb{Z}}$, additive inverses (negation), and subtraction on $\mathbb{Z}$.
- State and prove Proposition 8.1.3 (Well-Definedness and Properties of Negation).
- State and prove Proposition 8.1.4 (Canonical Representation of Integers).
- Complete Problems 8.1.1–8.1.6 in Section 8.1 Exercises.

## 8.2 Ordered Integral Domain Structure and Embedding $\mathbb{N}$

### The Integral Domain $(\mathbb{Z}, +, \cdot)$
- Define a commutative ring with unity and an integral domain.
- State and prove Theorem 8.2.1 ($\mathbb{Z}$ is an Integral Domain).
- State and prove Proposition 8.2.2 (Elementary Ring Identities and Multiplicative Cancellation) for an arbitrary commutative ring with unity and for integral domains.

### The Canonical Embedding $\mathbb{N} \hookrightarrow \mathbb{Z}$
- Define the canonical embedding $\iota: \mathbb{N} \to \mathbb{Z}$.
- State and prove Proposition 8.2.3 (Properties of the Canonical Embedding) and explain the identification convention $\mathbb{N} \subseteq \mathbb{Z}$.

### Ordering the Integers
- Define the order relation $\le$, the positive cone $\mathbb{Z}^+$, and an ordered integral domain.
- State and prove Theorem 8.2.4 (Well-Definedness and Ordered Integral Domain Axioms), including order preservation of $\iota$, positive-cone characterization, total order and trichotomy, additive and multiplicative compatibility, sign reversal, nonnegativity of squares, and discreteness.
- **Worked Example:** Let $(R, +, \cdot, \le)$ be any ordered integral domain (with additive identity $0$ and multiplicative identity $1$). Prove directly from the ordered integral domain axioms that: (1) $0 < 1$, (2) for all $a, b \in R$, if $a^2 + b^2 = 0$, then $a = 0$ and $b = 0$, and (3) the equation $x^2 + 1 = 0$ has no solution $x \in R$.

### Absolute Value and the Well-Ordering Principle on $\mathbb{Z}$
- Define the absolute value $|x|$ on $\mathbb{Z}$.
- State and prove Proposition 8.2.5 (Properties of Absolute Value and the Triangle Inequality), including multiplicativity, the Triangle Inequality, and the Reverse Triangle Inequality.
- Define what it means for a subset of $\mathbb{Z}$ to be bounded below or bounded above.
- State and prove Theorem 8.2.6 (Well-Ordering Principle for $\mathbb{Z}$).
- **Worked Example:** Let $f: \mathbb{Z} \to \mathbb{Z}$ be a function such that $|f(n + 1) - f(n)| \le 1$ for all $n \in \mathbb{Z}$. Prove that if $a, b, c \in \mathbb{Z}$ satisfy $a < b$ and $f(a) < c < f(b)$, then there exists $m \in \mathbb{Z}$ with $a < m < b$ such that $f(m) = c$.
- Complete Problems 8.2.1–8.2.6 in Section 8.2 Exercises.

## 8.3 Divisibility, Greatest Common Divisors, and Bézout's Identity

### The Euclidean Division Algorithm on $\mathbb{Z}$
- State and prove Theorem 8.3.1 (Euclidean Division Algorithm on $\mathbb{Z}$) for arbitrary $a \in \mathbb{Z}$ and $b \in \mathbb{Z} \setminus \{0\}$.
- Explain the sign convention for the remainder when the dividend or divisor is negative.

### Divisibility, Greatest Common Divisors, and Bézout's Identity
- Define divisibility $d \mid a$ and associates in $\mathbb{Z}$.
- State and prove Proposition 8.3.2 (Elementary Properties of Divisibility).
- Define the greatest common divisor $\gcd(a, b)$ via the universal divisibility property, prove its uniqueness, and explain why this formulation handles $(0, 0)$ naturally.
- State and prove Theorem 8.3.3 (Bézout's Identity and Existence of $\gcd$), and explain why it cannot be formulated in $\mathbb{N}$ alone.
- Explain what it means for $\mathbb{Z}$ to be a Principal Ideal Domain.

### The Euclidean Algorithm and Extended Euclidean Algorithm
- State and prove Lemma 8.3.4 (Euclidean Reduction Lemma).
- State and prove Theorem 8.3.5 (The Euclidean Algorithm and Extended Euclidean Algorithm), including termination, correctness, and constructive generation of Bézout coefficients.

### Coprimality, Euclid's Lemma, and Unique Factorization in $\mathbb{Z}$
- Define coprime integers and state and prove Corollary 8.3.6 (Bézout Characterization of Coprimality).
- State and prove Theorem 8.3.7 (Generalized Euclid's Lemma) and its prime specialization.
- State and prove Theorem 8.3.8 (Unique Factorization in $\mathbb{Z}$).
- **Worked Example:** Compute $d = \gcd(252, 198)$, find integers $x_0, y_0 \in \mathbb{Z}$ satisfying $252 x_0 + 198 y_0 = d$, and determine all integer solutions $(x, y) \in \mathbb{Z} \times \mathbb{Z}$ to the linear Diophantine equation $252x + 198y = 54$.
- **Worked Example:** A nonempty subset $H \subseteq \mathbb{Z}$ is called an additive subgroup of $\mathbb{Z}$ if $u - v \in H$ for all $u, v \in H$. Prove that every additive subgroup $H \subseteq \mathbb{Z}$ has the form $H = d\mathbb{Z} := \{ dk : k \in \mathbb{Z} \}$ for a unique nonnegative integer $d \in \mathbb{N}$.
- Complete Problems 8.3.1–8.3.6 in Section 8.3 Exercises.

## 8.4 Congruence Arithmetic and the Chinese Remainder Theorem

### Congruence Modulo $m$ and the Quotient Ring $\mathbb{Z}/m\mathbb{Z}$
- Define congruence modulo $m$ for $m \in \mathbb{N}^+$.
- State and prove Proposition 8.4.1 (Congruence as a Ring Equivalence Relation), including its characterization via Euclidean remainders and compatibility with addition and multiplication.
- Define the quotient ring $\mathbb{Z}/m\mathbb{Z}$ and its residue classes.
- State and prove Theorem 8.4.2 (Ring Structure and Cardinality of $\mathbb{Z}/m\mathbb{Z}$).

### Units, Fields, Fermat's Little Theorem, and Euler's Theorem
- Define units, the unit group $R^\times$, and fields.
- State and prove Theorem 8.4.3 (Units in $\mathbb{Z}/m\mathbb{Z}$, Prime Fields, and Linear Congruences).
- Define Euler's totient function $\varphi(m)$.
- State and prove Theorem 8.4.4 (Euler's Totient Theorem and Fermat's Little Theorem).

### The Chinese Remainder Theorem
- Define the direct product of commutative rings with unity and a ring isomorphism.
- State and prove Theorem 8.4.5 (The Chinese Remainder Theorem), covering both the arithmetic form and the ring-isomorphism form.
- Explain the conceptual role of the Chinese Remainder Theorem in encoding arbitrary finite sequences of integers for Gödel's $\beta$-function in Chapter 14.
- **Worked Example:** Find the unique integer $x$ with $0 \le x < 140$ satisfying the simultaneous system of congruences $x \equiv 3 \pmod{4}$, $x \equiv 2 \pmod{5}$, and $x \equiv 4 \pmod{7}$, and describe all integer solutions.
- **Worked Example:** Prove directly from the ring-isomorphism form of the Chinese Remainder Theorem (Theorem 8.4.5(2)) that for all $m, n \in \mathbb{N}^+$ with $\gcd(m, n) = 1$, $\varphi(mn) = \varphi(m)\varphi(n)$.
- Complete Problems 8.4.1–8.4.6 in Section 8.4 Exercises.
