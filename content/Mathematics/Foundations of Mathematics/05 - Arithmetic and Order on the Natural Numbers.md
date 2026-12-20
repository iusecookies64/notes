# Chapter 5: Arithmetic and Order on the Natural Numbers

In Chapter 4, we constructed the set of natural numbers $\mathbb{N} = \omega = \{0, 1, 2, \dots\}$ from the empty set alone via von Neumann's encoding, verified all five Peano Axioms (P1)–(P5), proved the Simple and Parametric Recursion Theorems (Theorems 4.3.1 and 4.3.2), and established Dedekind's Categoricity Theorem. Yet at this moment, $\mathbb{N}$ is an austere structure: it possesses only a distinguished starting point $0$ and a single unary successor operation $S$. There is no addition, no multiplication, no exponentiation, no order relation $<$, and certainly no primes or prime factorizations.

This chapter builds the entire classical arithmetic of $\mathbb{N}$ from those bare foundations. Every familiar rule you have trusted since childhood—that $m + n = n + m$, that $a \cdot (b + c) = a \cdot b + a \cdot c$, that every nonempty set of natural numbers has a least element, and that every natural number greater than $1$ factors uniquely into primes—must be *earned* strictly from the Peano Axioms and the Recursion Theorems. Crucially, we work entirely inside $\mathbb{N}$: negative integers do not exist yet (we will construct $\mathbb{Z}$ in Chapter 8), so subtraction is unavailable. Watching how cleanly even Euclid's Lemma and the Fundamental Theorem of Arithmetic emerge inside the positive semiring $\mathbb{N}$ reveals the remarkable structural strength of mathematical induction.

---

# 5.1 Addition on $\mathbb{N}$ and Its Algebraic Laws

How do you add $m$ and $n$ if your only primitive tool is counting forward by one via the successor function $S$? To compute $m + n$, you start at $m$ and apply the successor operation $n$ times. The Parametric Recursion Theorem (Theorem 4.3.2) turns this intuitive idea into a completely rigorous set-theoretic definition.

## Defining Addition via Parametric Recursion

To apply Theorem 4.3.2, we treat the left summand $m \in \mathbb{N}$ as a parameter and recurse on the right summand $n \in \mathbb{N}$. Setting the parameter set $P = \mathbb{N}$, the codomain $A = \mathbb{N}$, the base function $g: \mathbb{N} \to \mathbb{N}$ to be the identity map $g(m) = m$, and the step function $h: \mathbb{N} \times \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ to be $h(m, n, y) = S(y)$, Theorem 4.3.2 guarantees the existence and uniqueness of a binary operation $+: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ satisfying the recursion clauses below.

> [!abstract] Definition: Addition on $\mathbb{N}$
> **Addition** is the unique function $+: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$, written in infix notation as $m + n := +(m, n)$, satisfying for all $m, n \in \mathbb{N}$:
> $$
> \begin{aligned}
> &\text{(A1)} \quad m + 0 = m, \\
> &\text{(A2)} \quad m + S(n) = S(m + n).
> \end{aligned}
> $$

Before proving any general laws, let us introduce the familiar names for the first few natural numbers:
$$
1 := S(0), \qquad 2 := S(1), \qquad 3 := S(2), \qquad 4 := S(3),
$$
and so on. Notice immediately how the successor function connects to adding $1$: for every $m \in \mathbb{N}$,
$$
m + 1 = m + S(0) = S(m + 0) = S(m),
$$
by (A2) followed by (A1). Be careful, however! At this stage we know $m + 1 = S(m)$, and we know $m + 0 = m$, because our definition recursed on the *right* argument. We do *not* yet know that $0 + m = m$, nor that $1 + m = S(m)$, nor that $m + n = n + m$. Because the definition of $+$ is deliberately asymmetric between its left and right inputs, the order in which we prove the algebraic laws matters tremendously.

## Algebraic Laws of Addition

Our strategy is to follow the natural grain of the recursion: whenever we induct on the right-most variable, (A1) and (A2) fire immediately. Let us begin with associativity, which remarkably requires no preliminary lemmas at all.

> [!theorem] Theorem 5.1.1 (Associativity of Addition)
> For all $m, n, k \in \mathbb{N}$,
> $$
> (m + n) + k = m + (n + k).
> $$

**Proof:** Fix arbitrary $m, n \in \mathbb{N}$, and let
$$
A = \{k \in \mathbb{N} \mid (m + n) + k = m + (n + k)\}.
$$
We show $A = \mathbb{N}$ by the Principle of Mathematical Induction.

- *Base case ($k = 0$):* Applying (A1) twice, we have
  $$
  (m + n) + 0 = m + n = m + (n + 0),
  $$
  so $0 \in A$.
- *Inductive step:* Assume $k \in A$, so that $(m + n) + k = m + (n + k)$. Using (A2) repeatedly together with the inductive hypothesis, we compute
  $$
  \begin{aligned}
  (m + n) + S(k) &= S((m + n) + k) && \text{by (A2)} \\
  &= S(m + (n + k)) && \text{by the inductive hypothesis} \\
  &= m + S(n + k) && \text{by (A2)} \\
  &= m + (n + S(k)) && \text{by (A2).}
  \end{aligned}
  $$
  Hence $S(k) \in A$.

By induction, $A = \mathbb{N}$. Because $m$ and $n$ were arbitrary, associativity holds for all $m, n, k \in \mathbb{N}$. $\blacksquare$

Because addition is associative, we may drop parentheses in repeated sums such as $m + n + k$ without ambiguity. Next, to prove commutativity ($m + n = n + m$), look ahead for a moment at what happens if you induct on $n$: in the base case you must show $m + 0 = 0 + m$, which requires knowing $0 + m = m$; in the inductive step you must show $m + S(n) = S(n) + m$, which transforms via $S(m + n) = S(n + m)$ into needing $S(n + m) = S(n) + m$. Those are precisely the "left-hand mirrors" of (A1) and (A2), so let us prove them first.

> [!theorem] Lemma 5.1.2 (Left Additive Identity)
> For all $n \in \mathbb{N}$,
> $$
> 0 + n = n.
> $$

**Proof:** Let $A = \{n \in \mathbb{N} \mid 0 + n = n\}$. For the base case $n = 0$, clause (A1) directly gives $0 + 0 = 0$, so $0 \in A$. For the inductive step, assume $n \in A$, meaning $0 + n = n$. Then by (A2) and the inductive hypothesis,
$$
0 + S(n) = S(0 + n) = S(n),
$$
so $S(n) \in A$. By induction, $A = \mathbb{N}$. $\blacksquare$

> [!theorem] Lemma 5.1.3 (Left Successor Law)
> For all $m, n \in \mathbb{N}$,
> $$
> S(m) + n = S(m + n).
> $$

**Proof:** Fix an arbitrary $m \in \mathbb{N}$, and let $A = \{n \in \mathbb{N} \mid S(m) + n = S(m + n)\}$.

- *Base case ($n = 0$):* By two applications of (A1),
  $$
  S(m) + 0 = S(m) = S(m + 0),
  $$
  so $0 \in A$.
- *Inductive step:* Assume $n \in A$, so $S(m) + n = S(m + n)$. Then
  $$
  \begin{aligned}
  S(m) + S(n) &= S(S(m) + n) && \text{by (A2)} \\
  &= S(S(m + n)) && \text{by the inductive hypothesis} \\
  &= S(m + S(n)) && \text{by (A2).}
  \end{aligned}
  $$
  Thus $S(n) \in A$.

By induction, $A = \mathbb{N}$, and since $m$ was arbitrary, the identity holds for all $m, n \in \mathbb{N}$. $\blacksquare$

With both left-hand mirrors secured, commutativity falls into place effortlessly.

> [!theorem] Theorem 5.1.4 (Commutativity of Addition)
> For all $m, n \in \mathbb{N}$,
> $$
> m + n = n + m.
> $$

**Proof:** Fix an arbitrary $m \in \mathbb{N}$ and let $A = \{n \in \mathbb{N} \mid m + n = n + m\}$.

- *Base case ($n = 0$):* By (A1) and Lemma 5.1.2,
  $$
  m + 0 = m = 0 + m,
  $$
  so $0 \in A$.
- *Inductive step:* Assume $n \in A$, so $m + n = n + m$. Then
  $$
  \begin{aligned}
  m + S(n) &= S(m + n) && \text{by (A2)} \\
  &= S(n + m) && \text{by the inductive hypothesis} \\
  &= S(n) + m && \text{by Lemma 5.1.3.}
  \end{aligned}
  $$
  Hence $S(n) \in A$.

By induction, $A = \mathbb{N}$. Since $m$ was arbitrary, $m + n = n + m$ for all $m, n \in \mathbb{N}$. $\blacksquare$

Now pause and notice something subtle: so far, we have *only* used the Recursion Theorem and Induction—we have not yet invoked the injectivity of $S$ or the fact that $0$ is not a successor! Why? Because finite modular arithmetic (say, addition modulo $5$) also satisfies associativity, identity, and commutativity, even though $S(4) = 0$ fails the Peano Axiom that $0$ is not a successor. The next two results are where the remaining Peano Axioms genuinely enter the story.

> [!theorem] Theorem 5.1.5 (Additive Cancellation Law)
> For all $a, b, c \in \mathbb{N}$, if $a + c = b + c$, then $a = b$. Equivalently, if $c + a = c + b$, then $a = b$.

**Proof:** Fix arbitrary $a, b \in \mathbb{N}$, and let
$$
A = \{c \in \mathbb{N} \mid a + c = b + c \implies a = b\}.
$$
- *Base case ($c = 0$):* If $a + 0 = b + 0$, then (A1) directly yields $a = b$. Thus $0 \in A$.
- *Inductive step:* Assume $c \in A$, and suppose $a + S(c) = b + S(c)$. By (A2), this becomes
  $$
  S(a + c) = S(b + c).
  $$
  By the Peano Axiom asserting that $S$ is injective, it follows that $a + c = b + c$. Applying the inductive hypothesis ($c \in A$), we obtain $a = b$. Hence $S(c) \in A$.

By induction, $A = \mathbb{N}$, establishing right cancellation for all $a, b, c \in \mathbb{N}$. Left cancellation follows immediately by Commutativity (Theorem 5.1.4): if $c + a = c + b$, then $a + c = b + c$, whence $a = b$. $\blacksquare$

Before proving that nonzero natural numbers have no additive inverses, we record a remarkably handy structural lemma that we will invoke throughout this entire chapter: every nonzero natural number is the successor of a unique predecessor.

> [!theorem] Lemma 5.1.6 (Predecessor Lemma)
> For every $n \in \mathbb{N}$, either $n = 0$, or there exists a unique $k \in \mathbb{N}$ such that $n = S(k)$.

**Proof:** Let $A = \{0\} \cup \{S(k) \mid k \in \mathbb{N}\}$. Clearly $0 \in A$. If $n \in A$, then $n \in \mathbb{N}$, so $S(n) \in \{S(k) \mid k \in \mathbb{N}\} \subseteq A$. By induction, $A = \mathbb{N}$, establishing existence. Moreover, if $n = 0$, then no $k \in \mathbb{N}$ can satisfy $n = S(k)$ since $0$ is not a successor; if $n = S(k) = S(k')$, then $k = k'$ by injectivity of $S$, establishing uniqueness. $\blacksquare$

> [!theorem] Proposition 5.1.7 (Positivity and Absence of Nonzero Additive Inverses)
> Let $a, b \in \mathbb{N}$.
> 1. If $a + b = 0$, then $a = 0$ and $b = 0$.
> 2. If $a + b = a$, then $b = 0$.

**Proof:**
1. Suppose $a + b = 0$. We first show $b = 0$. Suppose for contradiction that $b \neq 0$. By Lemma 5.1.6, there exists $k \in \mathbb{N}$ such that $b = S(k)$. Then by (A2),
   $$
   0 = a + b = a + S(k) = S(a + k),
   $$
   contradicting the Peano Axiom that $0$ is not a successor. Therefore $b = 0$. Substituting $b = 0$ back into $a + b = 0$ gives $a = a + 0 = 0$.
2. Suppose $a + b = a$. By (A1), $a + b = a + 0$, and left additive cancellation (Theorem 5.1.5) immediately gives $b = 0$. $\blacksquare$

In algebraic language, Theorems 5.1.1, 5.1.4, and 5.1.5 together with Lemma 5.1.2 tell us that $(\mathbb{N}, +, 0)$ is a **commutative cancellative monoid**. Proposition 5.1.7 adds the crucial twist: unlike the integers $\mathbb{Z}$ we will build in Chapter 8, the only element of $\mathbb{N}$ that has an additive inverse is $0$ itself. We can cancel common summands from both sides of an equation, so we can *mimic* subtraction when an equation is balanced, yet we can never subtract a larger number from a smaller one.

## Worked Examples

Let us work through two examples that make the mechanics of our recursive definition concrete and clarify why the proof order above was unavoidable.

> [!example] Example: Computing $S(m) = m + 1 = 1 + m$ and Verifying $2 + 2 = 4$
> Using strictly the definitions $1 := S(0)$, $2 := S(1)$, $3 := S(2)$, $4 := S(3)$, clauses (A1)–(A2), and the results of Section 5.1:
> 1. Prove that $S(m) = m + 1 = 1 + m$ for all $m \in \mathbb{N}$.
> 2. Verify that $2 + 2 = 4$ directly from clauses (A1) and (A2) alone, without invoking associativity or commutativity.

**Solution:**
1. Let $m \in \mathbb{N}$. As we already observed immediately after the definition of addition,
   $$
   m + 1 = m + S(0) = S(m + 0) = S(m),
   $$
   using the definition $1 := S(0)$, clause (A2), and clause (A1). By Commutativity of Addition (Theorem 5.1.4), $1 + m = m + 1 = S(m)$. (Notice that we could also compute $1 + m$ directly from Lemmas 5.1.2 and 5.1.3 without invoking Theorem 5.1.4: $1 + m = S(0) + m = S(0 + m) = S(m)$.)
2. We expand the right-hand summand $2$ using $2 = S(1)$ and $1 = S(0)$, applying (A2) and (A1) step by step:
   $$
   \begin{aligned}
   2 + 2 &= 2 + S(1) && \text{by definition } 2 := S(1) \\
   &= S(2 + 1) && \text{by (A2)} \\
   &= S(2 + S(0)) && \text{by definition } 1 := S(0) \\
   &= S(S(2 + 0)) && \text{by (A2)} \\
   &= S(S(2)) && \text{by (A1)} \\
   &= S(3) && \text{by definition } 3 := S(2) \\
   &= 4 && \text{by definition } 4 := S(3).
   \end{aligned}
   $$
   Every single equality is a direct syntactic substitution from the definitions and recursion clauses. $\blacksquare$

> [!example] Example: Why the Choice of Induction Variable Matters
> Suppose you try to prove Associativity of Addition, $(m + n) + k = m + (n + k)$, *before* establishing Lemma 5.1.3 or Commutativity, by fixing $n, k \in \mathbb{N}$ and inducting on the *left* variable $m$ instead of the right variable $k$. Identify precisely where the argument stalls, and explain how proving Lemma 5.1.3 first would unblock it.

**Solution:** Fix $n, k \in \mathbb{N}$ and attempt to induct on $m$ to prove $(m + n) + k = m + (n + k)$.

- *Base case ($m = 0$):* We must verify $(0 + n) + k = 0 + (n + k)$. Even here, clauses (A1)–(A2) cannot simplify $0 + n$ or $0 + (n + k)$ because $0$ sits on the *left*! We are already forced to prove Lemma 5.1.2 ($0 + x = x$) first.
- *Inductive step:* Assuming $(m + n) + k = m + (n + k)$, we must prove
  $$
  (S(m) + n) + k = S(m) + (n + k).
  $$
  Here the proof hits a brick wall if we only have (A1) and (A2): neither $S(m) + n$ nor $S(m) + (n + k)$ has $S$ applied to the *right* argument, so (A2) cannot be applied to either side.

If, however, we prove Lemma 5.1.2 ($0 + x = x$) and Lemma 5.1.3 ($S(x) + y = S(x + y)$) beforehand—both of which induct on the *right* variable—then the left-variable induction unblocks immediately: for $m = 0$, Lemma 5.1.2 gives $(0 + n) + k = n + k = 0 + (n + k)$; for the inductive step, Lemma 5.1.3 yields
$$
(S(m) + n) + k = S(m + n) + k = S((m + n) + k) = S(m + (n + k)) = S(m) + (n + k).
$$
This illustrates a general rule of thumb in recursive arithmetic: **always induct first on the variable in the recursive slot** (here, the rightmost argument), because that is the slot where the defining equations immediately unpack $0$ and $S$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 5.1 - Recursive Unpacking of $2 + 2 = 4$ and Left-Slot Stall
> *Animates the right-slot recursive peeling of $2 + 2$ via (A2) and (A1) synchronized with $+1$ number-line hops to $4$, then contrasts the left-slot stall on $(S(m)+n)+k$ with how Lemma 5.1.3 unblocks it.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch05 - Arithmetic and Order on the Natural Numbers/fig_5_1_recursive_addition_peeling/fig_5_1_recursive_addition_peeling.webm`

## 5.1 Exercises

### Problem 5.1.1: Direct Proof of Uniqueness of Addition

> [!abstract] Problem Statement
> Without appealing to the uniqueness clause of the Parametric Recursion Theorem (Theorem 4.3.2), prove directly by mathematical induction that if $\oplus: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ is any binary operation satisfying $m \oplus 0 = m$ and $m \oplus S(n) = S(m \oplus n)$ for all $m, n \in \mathbb{N}$, then $m \oplus n = m + n$ for all $m, n \in \mathbb{N}$.

### Problem 5.1.2: Monoid Characterization of Addition

> [!abstract] Problem Statement
> Suppose $\star: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ is a binary operation such that $(\mathbb{N}, \star, 0)$ is a monoid (that is, $\star$ is associative and $m \star 0 = 0 \star m = m$ for all $m \in \mathbb{N}$) and such that $m \star 1 = S(m)$ for all $m \in \mathbb{N}$. Prove that $m \star n = m + n$ for all $m, n \in \mathbb{N}$. (Do *not* assume that $\star$ is commutative!)

### Problem 5.1.3: Predecessor and Truncated Subtraction on $\mathbb{N}$

> [!abstract] Problem Statement
> Using the Simple Recursion Theorem (Theorem 4.3.1), define the **predecessor function** $P: \mathbb{N} \to \mathbb{N}$ by $P(0) = 0$ and $P(S(n)) = n$. Using the Parametric Recursion Theorem (Theorem 4.3.2), define **truncated subtraction** (monus) $\dot{-}: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ by
> $$
> m \dot{-} 0 = m \qquad \text{and} \qquad m \dot{-} S(n) = P(m \dot{-} n).
> $$
> Prove that for all $m, n, k \in \mathbb{N}$:
> 1. $(m + n) \dot{-} n = m$,
> 2. $m \dot{-} (n + k) = (m \dot{-} n) \dot{-} k$,
> 3. $S(m) \dot{-} S(n) = m \dot{-} n$.
>
> Give an explicit counterexample showing that $(m \dot{-} n) + n = m$ does not hold for all $m, n \in \mathbb{N}$.

### Problem 5.1.4: Comparability and Uniqueness of Differences

> [!abstract] Problem Statement
> 1. Prove that for any $m, n \in \mathbb{N}$, there is at most one $k \in \mathbb{N}$ satisfying $m + k = n$.
> 2. Prove by induction on $m$ (with $n$ universally quantified) that for all $m, n \in \mathbb{N}$, either there exists $k \in \mathbb{N}$ such that $m + k = n$, or there exists $k \in \mathbb{N}$ such that $n + k = m$.

### Problem 5.1.5: Generalized Finite Sums

> [!abstract] Problem Statement
> Given any sequence $a: \mathbb{N} \to \mathbb{N}$ (writing $a_i := a(i)$), define the finite sum $\sum_{i=0}^{n} a_i$ via Simple Recursion by
> $$
> \sum_{i=0}^{0} a_i := a_0 \qquad \text{and} \qquad \sum_{i=0}^{S(n)} a_i := \left(\sum_{i=0}^{n} a_i\right) + a_{S(n)}.
> $$
> Prove that for all sequences $a, b: \mathbb{N} \to \mathbb{N}$ and all $m, n \in \mathbb{N}$:
> 1. $\sum_{i=0}^{n} (a_i + b_i) = \sum_{i=0}^{n} a_i + \sum_{i=0}^{n} b_i$,
> 2. $\sum_{i=0}^{m + n + 1} a_i = \sum_{i=0}^{m} a_i + \sum_{j=0}^{n} a_{m + 1 + j}$.

### Problem 5.1.6: Parity Purely via Addition

> [!abstract] Problem Statement
> Call a natural number $n \in \mathbb{N}$ **even** if there exists $k \in \mathbb{N}$ such that $n = k + k$, and **odd** if there exists $k \in \mathbb{N}$ such that $n = (k + k) + 1$. Using strictly the results of Section 5.1 (without multiplication, order, or division), prove that every $n \in \mathbb{N}$ is either even or odd, and that no $n \in \mathbb{N}$ is both even and odd.

---

# 5.2 Multiplication and Exponentiation on $\mathbb{N}$

Addition is iterated succession. By climbing one rung up the ladder of recursion, multiplication becomes iterated addition, and exponentiation becomes iterated multiplication. Once again, the Parametric Recursion Theorem (Theorem 4.3.2) supplies both operations cleanly, and induction—carefully ordered to avoid circularity—unlocks every algebraic law.

## Defining Multiplication and Proving Its Laws

To multiply $m$ by $n$, we begin at $0$ and add $m$ a total of $n$ times. Applying Theorem 4.3.2 with parameter set $P = \mathbb{N}$, codomain $A = \mathbb{N}$, base function $g(m) = 0$, and step function $h(m, n, y) = y + m$ produces a unique binary operation $\cdot: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$.

> [!abstract] Definition: Multiplication on $\mathbb{N}$
> **Multiplication** is the unique function $\cdot: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$, written $m \cdot n$ (or simply $mn$), satisfying for all $m, n \in \mathbb{N}$:
> $$
> \begin{aligned}
> &\text{(M1)} \quad m \cdot 0 = 0, \\
> &\text{(M2)} \quad m \cdot S(n) = (m \cdot n) + m.
> \end{aligned}
> $$

We adopt the standard precedence convention that multiplication binds more tightly than addition, so $m \cdot n + m$ means $(m \cdot n) + m$.

Notice again that we must plan our proof dependency order with care. Unlike addition—where associativity came first—proving associativity of multiplication, $(m \cdot n) \cdot k = m \cdot (n \cdot k)$, will expand $m \cdot (n \cdot S(k)) = m \cdot (n \cdot k + n)$, which immediately demands **left distributivity**! So left distributivity must come *first*.

> [!theorem] Theorem 5.2.1 (Left Distributivity)
> For all $m, n, k \in \mathbb{N}$,
> $$
> m \cdot (n + k) = m \cdot n + m \cdot k.
> $$

**Proof:** Fix arbitrary $m, n \in \mathbb{N}$, and let $A = \{k \in \mathbb{N} \mid m \cdot (n + k) = m \cdot n + m \cdot k\}$.

- *Base case ($k = 0$):* By (A1) and (M1),
  $$
  m \cdot (n + 0) = m \cdot n = m \cdot n + 0 = m \cdot n + m \cdot 0,
  $$
  so $0 \in A$.
- *Inductive step:* Assume $k \in A$, i.e., $m \cdot (n + k) = m \cdot n + m \cdot k$. Then
  $$
  \begin{aligned}
  m \cdot (n + S(k)) &= m \cdot S(n + k) && \text{by (A2)} \\
  &= m \cdot (n + k) + m && \text{by (M2)} \\
  &= (m \cdot n + m \cdot k) + m && \text{by the inductive hypothesis} \\
  &= m \cdot n + (m \cdot k + m) && \text{by Associativity of } + \\
  &= m \cdot n + m \cdot S(k) && \text{by (M2).}
  \end{aligned}
  $$
  Thus $S(k) \in A$.

By induction, $A = \mathbb{N}$, and since $m, n$ were arbitrary, left distributivity holds on $\mathbb{N}$. $\blacksquare$

Just as we proved left-hand mirrors of (A1)–(A2) on the way to commutativity of addition, we now prove the left-hand mirrors of (M1)–(M2).

> [!theorem] Lemma 5.2.2 (Left Zero Annihilation and Left Successor Law)
> For all $m, n \in \mathbb{N}$:
> 1. $0 \cdot n = 0$,
> 2. $S(m) \cdot n = m \cdot n + n$.

**Proof:**
1. Let $A = \{n \in \mathbb{N} \mid 0 \cdot n = 0\}$. Clause (M1) gives $0 \cdot 0 = 0$, so $0 \in A$. Assuming $0 \cdot n = 0$, we compute
   $$
   0 \cdot S(n) = 0 \cdot n + 0 = 0 + 0 = 0
   $$
   by (M2), the inductive hypothesis, and (A1). Hence $S(n) \in A$, and by induction $A = \mathbb{N}$.
2. Fix $m \in \mathbb{N}$ and let $B = \{n \in \mathbb{N} \mid S(m) \cdot n = m \cdot n + n\}$.
   - *Base case ($n = 0$):* By (M1) and (A1), $S(m) \cdot 0 = 0 = 0 + 0 = m \cdot 0 + 0$, so $0 \in B$.
   - *Inductive step:* Assume $n \in B$, so $S(m) \cdot n = m \cdot n + n$. Using (M2), (A2), and the associativity and commutativity of addition, we compute
     $$
     \begin{aligned}
     S(m) \cdot S(n) &= S(m) \cdot n + S(m) && \text{by (M2)} \\
     &= (m \cdot n + n) + S(m) && \text{by the inductive hypothesis} \\
     &= S((m \cdot n + n) + m) && \text{by (A2)} \\
     &= S(m \cdot n + (n + m)) && \text{by Associativity of } + \\
     &= S(m \cdot n + (m + n)) && \text{by Commutativity of } + \\
     &= S((m \cdot n + m) + n) && \text{by Associativity of } + \\
     &= (m \cdot n + m) + S(n) && \text{by (A2)} \\
     &= m \cdot S(n) + S(n) && \text{by (M2).}
     \end{aligned}
     $$
     Hence $S(n) \in B$.

   By induction, $B = \mathbb{N}$, completing the proof. $\blacksquare$

> [!theorem] Theorem 5.2.3 (Right Distributivity)
> For all $m, n, k \in \mathbb{N}$,
> $$
> (m + n) \cdot k = m \cdot k + n \cdot k.
> $$

**Proof:** Fix $m, n \in \mathbb{N}$, and induct on $k$. For $k = 0$, clause (M1) gives $(m + n) \cdot 0 = 0 = 0 + 0 = m \cdot 0 + n \cdot 0$. Assuming $(m + n) \cdot k = m \cdot k + n \cdot k$, we compute
$$
\begin{aligned}
(m + n) \cdot S(k) &= (m + n) \cdot k + (m + n) && \text{by (M2)} \\
&= (m \cdot k + n \cdot k) + (m + n) && \text{by the inductive hypothesis} \\
&= m \cdot k + (n \cdot k + (m + n)) && \text{by Associativity of } + \\
&= m \cdot k + ((n \cdot k + m) + n) && \text{by Associativity of } + \\
&= m \cdot k + ((m + n \cdot k) + n) && \text{by Commutativity of } + \\
&= (m \cdot k + m) + (n \cdot k + n) && \text{by Associativity of } + \\
&= m \cdot S(k) + n \cdot S(k) && \text{by (M2).}
\end{aligned}
$$
By induction, right distributivity holds for all $m, n, k \in \mathbb{N}$. $\blacksquare$

Now both commutativity and associativity of multiplication follow swiftly.

> [!theorem] Theorem 5.2.4 (Commutativity of Multiplication)
> For all $m, n \in \mathbb{N}$,
> $$
> m \cdot n = n \cdot m.
> $$

**Proof:** Fix $m \in \mathbb{N}$ and induct on $n$. For $n = 0$, clause (M1) and Lemma 5.2.2(1) yield $m \cdot 0 = 0 = 0 \cdot m$. Assuming $m \cdot n = n \cdot m$, we obtain
$$
\begin{aligned}
m \cdot S(n) &= m \cdot n + m && \text{by (M2)} \\
&= n \cdot m + m && \text{by the inductive hypothesis} \\
&= S(n) \cdot m && \text{by Lemma 5.2.2(2).}
\end{aligned}
$$
By induction, $m \cdot n = n \cdot m$ for all $m, n \in \mathbb{N}$. $\blacksquare$

> [!theorem] Theorem 5.2.5 (Associativity of Multiplication)
> For all $m, n, k \in \mathbb{N}$,
> $$
> (m \cdot n) \cdot k = m \cdot (n \cdot k).
> $$

**Proof:** Fix $m, n \in \mathbb{N}$ and induct on $k$. For $k = 0$, clause (M1) gives $(m \cdot n) \cdot 0 = 0 = m \cdot 0 = m \cdot (n \cdot 0)$. Assuming $(m \cdot n) \cdot k = m \cdot (n \cdot k)$, we compute
$$
\begin{aligned}
(m \cdot n) \cdot S(k) &= (m \cdot n) \cdot k + m \cdot n && \text{by (M2)} \\
&= m \cdot (n \cdot k) + m \cdot n && \text{by the inductive hypothesis} \\
&= m \cdot (n \cdot k + n) && \text{by Left Distributivity (Theorem 5.2.1)} \\
&= m \cdot (n \cdot S(k)) && \text{by (M2).}
\end{aligned}
$$
By induction, associativity holds for all $m, n, k \in \mathbb{N}$. $\blacksquare$

> [!theorem] Proposition 5.2.6 (Multiplicative Identity)
> For all $m \in \mathbb{N}$,
> $$
> m \cdot 1 = 1 \cdot m = m.
> $$

**Proof:** By definition $1 = S(0)$, so clause (M2), clause (M1), and Lemma 5.1.2 give
$$
m \cdot 1 = m \cdot S(0) = m \cdot 0 + m = 0 + m = m.
$$
By Commutativity of Multiplication (Theorem 5.2.4), $1 \cdot m = m \cdot 1 = m$. $\blacksquare$

Next we establish two fundamental cancellation properties: the product of two nonzero natural numbers is never zero, and nonzero factors may be cancelled from equations. Notice how we prove both *strictly* from our Peano arithmetic so far, without needing an order relation or negative numbers!

> [!theorem] Theorem 5.2.7 (Zero-Product Property)
> For all $a, b \in \mathbb{N}$,
> $$
> a \cdot b = 0 \iff (a = 0 \lor b = 0).
> $$

**Proof:** The reverse implication ($\Leftarrow$) follows immediately from (M1) and Lemma 5.2.2(1). For the forward implication ($\Rightarrow$), we argue by contraposition: assume $a \neq 0$ and $b \neq 0$. By the Predecessor Lemma (Lemma 5.1.6), there exist $a', b' \in \mathbb{N}$ such that $a = S(a')$ and $b = S(b')$. Then by (M2) and (A2),
$$
a \cdot b = S(a') \cdot S(b') = S(a') \cdot b' + S(a') = S(S(a') \cdot b' + a').
$$
Since $0$ is not a successor, we conclude $a \cdot b \neq 0$. $\blacksquare$

In a ring (where subtraction exists), the Zero-Product Property immediately implies multiplicative cancellation: $ac = bc$ becomes $(a - b)c = 0$, forcing $a - b = 0$. Inside $\mathbb{N}$ we do *not* have subtraction, so multiplicative cancellation requires a genuine inductive proof of its own. Pay close attention to a subtle technique used in the proof below: to make the inductive step go through, we must universally quantify $b$ inside the inductive hypothesis!

> [!theorem] Theorem 5.2.8 (Multiplicative Cancellation Law)
> For all $a, b, c \in \mathbb{N}$, if $c \neq 0$ and $a \cdot c = b \cdot c$, then $a = b$. Equivalently, if $c \neq 0$ and $c \cdot a = c \cdot b$, then $a = b$.

**Proof:** Fix $c \in \mathbb{N}$ with $c \neq 0$, and define
$$
A = \{a \in \mathbb{N} \mid \forall b \in \mathbb{N} \, (a \cdot c = b \cdot c \implies a = b)\}.
$$
- *Base case ($a = 0$):* Let $b \in \mathbb{N}$ satisfy $0 \cdot c = b \cdot c$. Since $0 \cdot c = 0$, we have $b \cdot c = 0$. Because $c \neq 0$, the Zero-Product Property (Theorem 5.2.7) forces $b = 0 = a$. Hence $0 \in A$.
- *Inductive step:* Assume $a \in A$, and let $b \in \mathbb{N}$ satisfy $S(a) \cdot c = b \cdot c$. First observe that $b \neq 0$: if $b = 0$, then $S(a) \cdot c = 0 \cdot c = 0$, so by the Zero-Product Property either $S(a) = 0$ (impossible, as $0$ is not a successor) or $c = 0$ (contradicting $c \neq 0$). Since $b \neq 0$, the Predecessor Lemma (Lemma 5.1.6) yields $b' \in \mathbb{N}$ such that $b = S(b')$. Applying Lemma 5.2.2(2) to both sides of $S(a) \cdot c = S(b') \cdot c$, we obtain
  $$
  a \cdot c + c = b' \cdot c + c.
  $$
  By the Additive Cancellation Law (Theorem 5.1.5), this gives $a \cdot c = b' \cdot c$. Now invoke the inductive hypothesis ($a \in A$) at the value $b'$—notice that this is precisely why $b$ had to be universally quantified inside $A$!—to deduce $a = b'$. Therefore $S(a) = S(b') = b$, proving $S(a) \in A$.

By induction, $A = \mathbb{N}$. Left cancellation follows immediately by Commutativity of Multiplication (Theorem 5.2.4). $\blacksquare$

> [!figure] Figure Placeholder: Figure 5.2 - Proof-Dependency Architecture of Addition and Multiplication on $\mathbb{N}$
> *Maps the two-tier theorem DAG across Sections 5.1 and 5.2, separating results needing only recursion and (P5) from those requiring [P3]/[P4], highlighting cross-tier dependencies and the critical ordering constraint requiring Left Distributivity before Associativity of Multiplication.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch05 - Arithmetic and Order on the Natural Numbers/fig_5_2_semiring_proof_dag/fig_5_2_semiring_proof_dag.webp`

## Exponentiation on $\mathbb{N}$ and the Laws of Exponents

Climbing one more rung up the recursive hierarchy, we define exponentiation as iterated multiplication using Parametric Recursion (Theorem 4.3.2) with base function $g(m) = 1$ and step function $h(m, n, y) = y \cdot m$.

> [!abstract] Definition: Exponentiation on $\mathbb{N}$
> **Exponentiation** is the unique function $(m, n) \mapsto m^n$ from $\mathbb{N} \times \mathbb{N}$ to $\mathbb{N}$ satisfying for all $m, n \in \mathbb{N}$:
> $$
> \begin{aligned}
> &\text{(Exp1)} \quad m^0 = 1, \\
> &\text{(Exp2)} \quad m^{S(n)} = m^n \cdot m.
> \end{aligned}
> $$

> [!warning] The Convention $0^0 = 1$
> Notice that clause (Exp1) holds for *every* $m \in \mathbb{N}$, including $m = 0$, so in natural-number arithmetic we have $0^0 = 1$. If you remember from calculus that $0^0$ is an "indeterminate form" for limits, do not confuse limits of continuous functions with the discrete algebraic value of $0^0$! As a limit, $\lim_{(x,y) \to (0^+, 0^+)} x^y$ depends on the path of approach; as an algebraic and combinatorial operation on $\mathbb{N}$, however, $m^n$ is the $n$-fold product of $m$, and an empty product (zero factors) equals the multiplicative identity $1$. We examine this convention in detail in the second worked example below.

> [!theorem] Theorem 5.2.9 (Laws of Exponents)
> For all $a, b, m, n \in \mathbb{N}$:
> 1. $a^1 = a$, $1^n = 1$, and $0^{S(n)} = 0$.
> 2. $a^{m + n} = a^m \cdot a^n$.
> 3. $(a \cdot b)^n = a^n \cdot b^n$.
> 4. $(a^m)^n = a^{m \cdot n}$.

**Proof:**
1. By (Exp2), (Exp1), and Proposition 5.2.6, $a^1 = a^{S(0)} = a^0 \cdot a = 1 \cdot a = a$. For $1^n = 1$, we induct on $n$: $1^0 = 1$ by (Exp1), and if $1^n = 1$, then $1^{S(n)} = 1^n \cdot 1 = 1 \cdot 1 = 1$. Finally, for any $n \in \mathbb{N}$, clauses (Exp2) and (M1) immediately give $0^{S(n)} = 0^n \cdot 0 = 0$.
2. Fix $a, m \in \mathbb{N}$ and induct on $n$.
   - *Base case ($n = 0$):* $a^{m + 0} = a^m = a^m \cdot 1 = a^m \cdot a^0$.
   - *Inductive step:* Assuming $a^{m + n} = a^m \cdot a^n$, we compute
     $$
     \begin{aligned}
     a^{m + S(n)} &= a^{S(m + n)} && \text{by (A2)} \\
     &= a^{m + n} \cdot a && \text{by (Exp2)} \\
     &= (a^m \cdot a^n) \cdot a && \text{by the inductive hypothesis} \\
     &= a^m \cdot (a^n \cdot a) && \text{by Associativity of } \cdot \\
     &= a^m \cdot a^{S(n)} && \text{by (Exp2).}
     \end{aligned}
     $$
   By induction, $a^{m + n} = a^m \cdot a^n$ for all $a, m, n \in \mathbb{N}$.
3. Fix $a, b \in \mathbb{N}$ and induct on $n$.
   - *Base case ($n = 0$):* $(a \cdot b)^0 = 1 = 1 \cdot 1 = a^0 \cdot b^0$.
   - *Inductive step:* Assuming $(a \cdot b)^n = a^n \cdot b^n$, associativity and commutativity of multiplication give
     $$
     (a \cdot b)^{S(n)} = (a \cdot b)^n \cdot (a \cdot b) = (a^n \cdot b^n) \cdot (a \cdot b) = (a^n \cdot a) \cdot (b^n \cdot b) = a^{S(n)} \cdot b^{S(n)}.
     $$
   By induction, $(a \cdot b)^n = a^n \cdot b^n$ for all $a, b, n \in \mathbb{N}$.
4. Fix $a, m \in \mathbb{N}$ and induct on $n$.
   - *Base case ($n = 0$):* $(a^m)^0 = 1 = a^0 = a^{m \cdot 0}$.
   - *Inductive step:* Assuming $(a^m)^n = a^{m \cdot n}$, we apply (Exp2), Part (2), and (M2):
     $$
     (a^m)^{S(n)} = (a^m)^n \cdot a^m = a^{m \cdot n} \cdot a^m = a^{m \cdot n + m} = a^{m \cdot S(n)}.
     $$
   By induction, $(a^m)^n = a^{m \cdot n}$ for all $a, m, n \in \mathbb{N}$. $\blacksquare$

> [!summary] Algebraic Structure of $(\mathbb{N}, +, \cdot, 0, 1)$
> Collecting the theorems of Sections 5.1 and 5.2, the structure $(\mathbb{N}, +, \cdot, 0, 1)$ is a **commutative cancellative semiring without zero divisors**:
> - $(\mathbb{N}, +, 0)$ is a commutative cancellative monoid with no nonzero invertible elements;
> - $(\mathbb{N}, \cdot, 1)$ is a commutative monoid with $1 \neq 0$ and absorbing zero ($0 \cdot m = m \cdot 0 = 0$);
> - multiplication distributes over addition on both sides;
> - there are no zero divisors ($ab = 0 \implies a = 0 \lor b = 0$), and nonzero elements cancel multiplicatively ($c \neq 0 \land ac = bc \implies a = b$).
>
> Everything short of additive and multiplicative inverses is already in place! In Chapters 8 and 9, we will formally adjoin additive inverses to build the ring $\mathbb{Z}$ and then multiplicative inverses to build the field $\mathbb{Q}$.

## Worked Examples

> [!example] Example: Binomial Expansions Strictly in the Semiring $\mathbb{N}$
> Using only the semiring laws and recursive exponentiation established in Sections 5.1 and 5.2, prove that for all $m, n \in \mathbb{N}$:
> 1. $(m + n)^2 = m^2 + 2mn + n^2$,
> 2. $(m + 1)^3 = m^3 + 3m^2 + 3m + 1$.

**Solution:** Notice first that by (Exp2) and Theorem 5.2.9(1), for every $x \in \mathbb{N}$ we have $x^2 = x^{S(1)} = x^1 \cdot x = x \cdot x$ and $x^3 = x^{S(2)} = x^2 \cdot x$. Also, $2 \cdot x = S(1) \cdot x = 1 \cdot x + x = x + x$, and $3 \cdot x = S(2) \cdot x = 2 \cdot x + x$.

1. Applying both distributive laws, commutativity, and associativity, we compute
   $$
   \begin{aligned}
   (m + n)^2 &= (m + n) \cdot (m + n) \\
   &= (m + n) \cdot m + (m + n) \cdot n && \text{by Left Distributivity} \\
   &= (m \cdot m + n \cdot m) + (m \cdot n + n \cdot n) && \text{by Right Distributivity} \\
   &= m^2 + (m \cdot n + m \cdot n) + n^2 && \text{by Commutativity and Associativity} \\
   &= m^2 + 2mn + n^2 && \text{since } 2x = x + x.
   \end{aligned}
   $$
2. Setting $n = 1$ in Part (1) gives $(m + 1)^2 = m^2 + 2m + 1$. Multiplying both sides on the right by $(m + 1)$, we obtain
   $$
   \begin{aligned}
   (m + 1)^3 &= (m + 1)^2 \cdot (m + 1) \\
   &= (m^2 + 2m + 1) \cdot m + (m^2 + 2m + 1) \cdot 1 \\
   &= (m^2 \cdot m + 2m \cdot m + 1 \cdot m) + (m^2 + 2m + 1) \\
   &= m^3 + (2m^2 + m^2) + (m + 2m) + 1 \\
   &= m^3 + 3m^2 + 3m + 1,
   \end{aligned}
   $$
   where we combined $2m^2 + m^2 = (2 + 1)m^2 = 3m^2$ and $m + 2m = (1 + 2)m = 3m$ by Right Distributivity. Every familiar polynomial identity with nonnegative coefficients holds verbatim inside the semiring $\mathbb{N}$. $\blacksquare$

> [!example] Example: Analyzing the Convention $0^0 = 1$
> Suppose someone asks whether we could define $0^0 = c$ for some $c \in \mathbb{N}$ other than $1$ while keeping $m^0 = 1$ for all $m \neq 0$ and $m^{S(n)} = m^n \cdot m$ for all $m, n \in \mathbb{N}$.
> 1. Show that if the Law of Exponents $(a^m)^n = a^{m \cdot n}$ is to hold for all $a, m, n \in \mathbb{N}$, then $c$ can only be $0$ or $1$.
> 2. Show that if we also require the degree-$1$ Binomial Identity $(a + b)^1 = a^1 b^0 + a^0 b^1$ (or polynomial evaluation at $0$) to hold for all $a, b \in \mathbb{N}$, then $c = 1$ is uniquely forced.

**Solution:**
1. Suppose $(a^m)^n = a^{m \cdot n}$ holds at $a = 0$, $m = 0$, and $n = 2$. Then
   $$
   c^2 = (0^0)^2 = 0^{0 \cdot 2} = 0^0 = c.
   $$
   If $c = 0$, this equation reads $0 = 0$, which holds. If $c \neq 0$, then rewriting $c \cdot c = c \cdot 1$ and applying Multiplicative Cancellation (Theorem 5.2.8) yields $c = 1$. Thus $c \in \{0, 1\}$ are the only candidates compatible with the power-of-a-power law. (Interestingly, both $c = 0$ and $c = 1$ satisfy all three laws in Theorem 5.2.9(2)–(4), because $0$ and $1$ are the two idempotents of $(\mathbb{N}, \cdot)$!)
2. Now test the identity $(a + b)^1 = a^1 b^0 + a^0 b^1$ at $a = 1$ and $b = 0$:
   $$
   1 = (1 + 0)^1 = 1^1 \cdot 0^0 + 1^0 \cdot 0^1 = 1 \cdot c + 1 \cdot 0 = c.
   $$
   Hence $c = 1$ is uniquely forced! The exact same phenomenon occurs when evaluating a polynomial $p(x) = \sum_{k=0}^d a_k x^k$ at $x = 0$ (which should yield its constant term $a_0 = a_0 \cdot 0^0$) and in Chapter 7 when counting functions from $\emptyset$ to $\emptyset$: there is precisely $1$ such function (the empty function $\emptyset$), so $|\emptyset^\emptyset| = 1 = 0^0$. Setting $0^0 = 1$ keeps recursion, algebra, and combinatorics in complete harmony. $\blacksquare$

## 5.2 Exercises

### Problem 5.2.1: Units of $(\mathbb{N}, \cdot, 1)$

> [!abstract] Problem Statement
> Prove that for all $m, n \in \mathbb{N}$,
> $$
> m \cdot n = 1 \iff (m = 1 \land n = 1).
> $$
> Conclude that $1$ is the unique element of $\mathbb{N}$ that possesses a multiplicative inverse in $\mathbb{N}$.

### Problem 5.2.2: Exact Conditions for $a^b = 0$ and $a^b = 1$

> [!abstract] Problem Statement
> Prove that for all $a, b \in \mathbb{N}$:
> 1. $a^b = 0 \iff (a = 0 \land b \neq 0)$,
> 2. $a^b = 1 \iff (b = 0 \lor a = 1)$.

### Problem 5.2.3: Generalized Distributivity and Finite Products

> [!abstract] Problem Statement
> Recall the recursive definition of $\sum_{i=0}^{n} a_i$ from Problem 5.1.5, and define the finite product $\prod_{i=0}^{n} a_i$ for any sequence $a: \mathbb{N} \to \mathbb{N}$ via Simple Recursion by
> $$
> \prod_{i=0}^{0} a_i := a_0 \qquad \text{and} \qquad \prod_{i=0}^{S(n)} a_i := \left(\prod_{i=0}^{n} a_i\right) \cdot a_{S(n)}.
> $$
> Prove that for all sequences $a, b: \mathbb{N} \to \mathbb{N}$ and all $c, m, n \in \mathbb{N}$:
> 1. $c \cdot \sum_{i=0}^{n} a_i = \sum_{i=0}^{n} (c \cdot a_i)$,
> 2. $\prod_{i=0}^{n} (a_i \cdot b_i) = \left(\prod_{i=0}^{n} a_i\right) \cdot \left(\prod_{i=0}^{n} b_i\right)$,
> 3. $\left(\prod_{i=0}^{n} a_i\right)^m = \prod_{i=0}^{n} a_i^m$.

### Problem 5.2.4: Closed-Form Summation Identities Strictly in $\mathbb{N}$

> [!abstract] Problem Statement
> Without using division or fractions, prove by mathematical induction that for every $n \in \mathbb{N}$:
> 1. $2 \cdot \sum_{k=0}^{n} k = n \cdot (n + 1)$,
> 2. $6 \cdot \sum_{k=0}^{n} k^2 = n \cdot (n + 1) \cdot (2n + 1)$,
> 3. $\sum_{k=0}^{n} (2k + 1) = (n + 1)^2$.

### Problem 5.2.5: Factorials and Tetration

> [!abstract] Problem Statement
> 1. Define the **factorial function** $n \mapsto n!$ on $\mathbb{N}$ via Simple Recursion by $0! = 1$ and $S(n)! = n! \cdot S(n)$. Prove by induction that for every $n \in \mathbb{N}$,
>    $$
>    \sum_{k=0}^{n} k \cdot k! + 1 = (n + 1)!.
>    $$
> 2. Climbing one rung past exponentiation, define **tetration** $(a, n) \mapsto a \uparrow\uparrow n$ from $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$ via Parametric Recursion by
>    $$
>    a \uparrow\uparrow 0 = 1 \qquad \text{and} \qquad a \uparrow\uparrow S(n) = a^{(a \uparrow\uparrow n)}.
>    $$
>    Compute $2 \uparrow\uparrow 4$ explicitly, and prove by induction that for every $k \in \mathbb{N}$, $0 \uparrow\uparrow (2k) = 1$ and $0 \uparrow\uparrow (2k + 1) = 0$.

### Problem 5.2.6: Uniqueness and Distributive Characterization of Multiplication

> [!abstract] Problem Statement
> 1. Without invoking the uniqueness clause of Theorem 4.3.2, prove directly by induction that if $\odot: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ satisfies $m \odot 0 = 0$ and $m \odot S(n) = (m \odot n) + m$ for all $m, n \in \mathbb{N}$, then $m \odot n = m \cdot n$ for all $m, n \in \mathbb{N}$.
> 2. Prove the stronger characterization: if $\odot: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ is *any* binary operation that distributes on the left over addition (meaning $m \odot (n + k) = (m \odot n) + (m \odot k)$ for all $m, n, k \in \mathbb{N}$) and satisfies $m \odot 1 = m$ for all $m \in \mathbb{N}$, then $\odot$ must equal $\cdot$.

---

# 5.3 Order on $\mathbb{N}$, Strong Induction, and the Well-Ordering Principle

So far we have treated $\mathbb{N}$ purely algebraically, through $+$, $\cdot$, and exponentiation. Yet the natural numbers also carry a canonical linear order: $0 < 1 < 2 < 3 < \dots$. Remarkably, we do not need a new axiom or a new recursion to introduce this order—it is already encoded inside addition! Moreover, once we develop the algebraic order, we will discover an astonishing bridge back to Chapter 4: on von Neumann's $\omega$, the algebraic relation $m < n$ is literally identical to set-theoretic membership $m \in n$.

## Defining the Algebraic Order and Proving Its Properties

How can we tell that $m$ is less than or equal to $n$ using only addition? Precisely when you can reach $n$ from $m$ by adding some natural number $k$.

> [!abstract] Definition: Order Relations on $\mathbb{N}$
> For all $m, n \in \mathbb{N}$, define:
> - $m \le n :\iff \exists k \in \mathbb{N} \, (m + k = n)$,
> - $m < n :\iff (m \le n \land m \neq n)$.
>
> We also write $m \ge n$ to mean $n \le m$, and $m > n$ to mean $n < m$. Recall that $\mathbb{N}^+ := \{k \in \mathbb{N} \mid k \neq 0\} = \{1, 2, 3, \dots\}$.

Let us first note an alternative characterization of strict inequality $<$ that makes algebraic calculations much smoother.

> [!theorem] Lemma 5.3.1 (Characterization of Strict Order)
> For all $m, n \in \mathbb{N}$, the following three conditions are equivalent:
> 1. $m < n$,
> 2. $\exists k \in \mathbb{N}^+ \, (m + k = n)$,
> 3. $\exists k' \in \mathbb{N} \, (m + S(k') = n)$.

**Proof:** The equivalence $(2) \iff (3)$ is immediate from the Predecessor Lemma (Lemma 5.1.6), since $k \in \mathbb{N}^+$ if and only if $k = S(k')$ for some $k' \in \mathbb{N}$. For $(1) \implies (2)$: if $m < n$, then $m + k = n$ for some $k \in \mathbb{N}$ and $m \neq n$; if $k = 0$, we would have $m = m + 0 = n$, contradiction, so $k \in \mathbb{N}^+$. For $(2) \implies (1)$: if $m + k = n$ with $k \in \mathbb{N}^+$, then certainly $m \le n$; moreover, if $m = n$, then $m + k = m$, forcing $k = 0$ by Proposition 5.1.7(2), contradicting $k \in \mathbb{N}^+$. Thus $m \neq n$, so $m < n$. $\blacksquare$

Now we establish that $(\mathbb{N}, \le)$ is a **discrete total order** with least element $0$.

> [!theorem] Theorem 5.3.2 (Total Order Properties, Trichotomy, and Discreteness)
> For all $a, b, c \in \mathbb{N}$:
> 1. *Reflexivity:* $a \le a$.
> 2. *Antisymmetry:* If $a \le b$ and $b \le a$, then $a = b$.
> 3. *Transitivity:* If $a \le b$ and $b \le c$, then $a \le c$. Furthermore, if $a < b$ and $b \le c$ (or $a \le b$ and $b < c$), then $a < c$.
> 4. *Least Element:* $0 \le a$ for every $a \in \mathbb{N}$, and $0 < a \iff a \neq 0$.
> 5. *Discreteness:* $a < b \iff S(a) \le b$, and $a < S(b) \iff a \le b$. In particular, $a < S(a)$ and there is no $c \in \mathbb{N}$ satisfying $a < c < S(a)$.
> 6. *Trichotomy:* Exactly one of the three relations $a < b$, $a = b$, or $b < a$ holds.

**Proof:**
1. Since $a + 0 = a$, we have $a \le a$.
2. Suppose $a \le b$ and $b \le a$. Choose $k, j \in \mathbb{N}$ such that $a + k = b$ and $b + j = a$. Then $a + (k + j) = (a + k) + j = b + j = a$. By Proposition 5.1.7(2), $k + j = 0$, and by Proposition 5.1.7(1), $k = 0$ and $j = 0$. Therefore $b = a + 0 = a$.
3. If $a + k = b$ and $b + j = c$, then $a + (k + j) = c$, so $a \le c$. If in addition either $a < b$ (so $k \neq 0$) or $b < c$ (so $j \neq 0$), then $k + j \neq 0$ by Proposition 5.1.7(1), whence $a < c$ by Lemma 5.3.1.
4. Since $0 + a = a$ (Lemma 5.1.2), we have $0 \le a$; by definition of $<$, $0 < a \iff (0 \le a \land 0 \neq a) \iff a \neq 0$.
5. Using Lemma 5.3.1, clause (A2), and Lemma 5.1.3,
   $$
   a < b \iff \exists k' \in \mathbb{N} \, (a + S(k') = b) \iff \exists k' \in \mathbb{N} \, (S(a) + k' = b) \iff S(a) \le b.
   $$
   For the second equivalence, observe first that $S(a) \le S(b) \iff a \le b$: indeed, $S(a) + k = S(b) \iff S(a + k) = S(b) \iff a + k = b$ by Lemma 5.1.3 and injectivity of $S$. Combining this with the first equivalence yields $a < S(b) \iff S(a) \le S(b) \iff a \le b$. Since $a \le a$, we immediately get $a < S(a)$. Finally, if $a < c < S(a)$, then $S(a) \le c$ and $c \le a$, giving $S(a) \le a$; combined with $a < S(a)$, antisymmetry yields $a = S(a)$, contradicting $a < S(a)$.
6. *At most one:* By definition, $a < b$ and $b < a$ each require $a \neq b$. If both $a < b$ and $b < a$ held, then $a \le b$ and $b \le a$, so antisymmetry would force $a = b$, contradicting $a < b$.

   *At least one:* Define
   $$
   A = \{a \in \mathbb{N} \mid \forall b \in \mathbb{N} \, (a < b \lor a = b \lor b < a)\}.
   $$
   - *Base case ($a = 0$):* For any $b \in \mathbb{N}$, either $b = 0$ (so $a = b$) or $b \neq 0$ (so $0 < b$ by Part (4)). Thus $0 \in A$.
   - *Inductive step:* Assume $a \in A$, and let $b \in \mathbb{N}$ be arbitrary. By the inductive hypothesis, one of three cases occurs:
     - If $b < a$, then since $a < S(a)$, transitivity gives $b < S(a)$.
     - If $b = a$, then $b = a < S(a)$.
     - If $a < b$, then by Discreteness (Part (5)), $S(a) \le b$, so either $S(a) = b$ or $S(a) < b$.
     In all cases, at least one of $S(a) < b$, $S(a) = b$, or $b < S(a)$ holds, so $S(a) \in A$.

   By induction, $A = \mathbb{N}$, proving Trichotomy. $\blacksquare$

Now let us check how our order interacts with all three arithmetic operations: addition, multiplication, and exponentiation.

> [!theorem] Theorem 5.3.3 (Order Compatibility with Arithmetic)
> For all $a, b, c, m, n \in \mathbb{N}$:
> 1. *Addition:* $a \le b \iff a + c \le b + c$, and $a < b \iff a + c < b + c$.
> 2. *Multiplication:* If $a \le b$, then $a \cdot c \le b \cdot c$. Moreover, if $c > 0$, then
>    $$
>    a \le b \iff a \cdot c \le b \cdot c \qquad \text{and} \qquad a < b \iff a \cdot c < b \cdot c.
>    $$
> 3. *Exponentiation:*
>    - If $a \ge 1$ and $m \le n$, then $a^m \le a^n$; if $a \ge 2$ and $m < n$, then $a^m < a^n$.
>    - If $a \le b$, then $a^n \le b^n$; if $a < b$ and $n \ge 1$, then $a^n < b^n$.

**Proof:**
1. If $a + k = b$, then $(a + c) + k = (a + k) + c = b + c$, and conversely $(a + c) + k = b + c$ implies $(a + k) + c = b + c$, whence $a + k = b$ by Additive Cancellation (Theorem 5.1.5). The strict equivalence follows identically because $k \neq 0$ is preserved in both directions.
2. Suppose $a \le b$, so $a + k = b$ for some $k \in \mathbb{N}$. Multiplying by $c$ and applying Right Distributivity gives $a \cdot c + k \cdot c = b \cdot c$, hence $a \cdot c \le b \cdot c$ for *every* $c \in \mathbb{N}$. Now assume $c > 0$ (so $c \neq 0$). If $a < b$, then $k \neq 0$, so the Zero-Product Property (Theorem 5.2.7) ensures $k \cdot c \neq 0$, whence $a \cdot c < b \cdot c$. For the converses when $c > 0$, use Trichotomy: if $a \cdot c \le b \cdot c$ yet $b < a$, we would get $b \cdot c < a \cdot c$, contradicting Trichotomy; hence $a \le b$. Similarly, if $a \cdot c < b \cdot c$ yet $b \le a$, we would get $b \cdot c \le a \cdot c$, contradicting Trichotomy; hence $a < b$.
3. First observe by a quick induction on $k$ that whenever $a \ge 1$, we have $a^k \ge 1$ for all $k \in \mathbb{N}$: $a^0 = 1 \ge 1$, and if $a^k \ge 1$, then by Part (2), $a^{S(k)} = a^k \cdot a \ge 1 \cdot a = a \ge 1$.
   - Now suppose $a \ge 1$ and $m \le n$, so $n = m + k$ for some $k \in \mathbb{N}$. Since $a^k \ge 1$ and $a^m \ge 1 > 0$, Part (2) yields $a^m = a^m \cdot 1 \le a^m \cdot a^k = a^{m + k} = a^n$. If furthermore $a \ge 2$ and $m < n$, then $n = m + S(k')$ for some $k' \in \mathbb{N}$; since $a^{k'} \ge 1$ and $a \ge 2$, Part (2) gives $a^{S(k')} = a^{k'} \cdot a \ge 1 \cdot 2 = 2 > 1$, so multiplying by $a^m > 0$ gives $a^m = a^m \cdot 1 < a^m \cdot a^{S(k')} = a^n$.
   - Suppose $a \le b$. We prove $a^n \le b^n$ by induction on $n$: for $n = 0$, $a^0 = 1 \le 1 = b^0$; assuming $a^n \le b^n$, two applications of Part (2) yield
     $$
     a^{S(n)} = a^n \cdot a \le b^n \cdot a \le b^n \cdot b = b^{S(n)}.
     $$
     Finally, suppose $a < b$ and $n \ge 1$, so $n = S(k)$ for some $k \in \mathbb{N}$. Note that $b > a \ge 0$, so $b > 0$. We induct on $k$: for $k = 0$, $a^1 = a < b = b^1$. Assuming $a^{S(k)} < b^{S(k)}$, we apply Part (2) (first multiplying $a \le b$ by $a^{S(k)}$, then multiplying $a^{S(k)} < b^{S(k)}$ by $b > 0$) to obtain
     $$
     a^{S(S(k))} = a^{S(k)} \cdot a \le a^{S(k)} \cdot b < b^{S(k)} \cdot b = b^{S(S(k))}.
     $$
     By transitivity, $a^{S(S(k))} < b^{S(S(k))}$, completing the induction. $\blacksquare$

## The Bridge Theorem: Algebraic Order Equals Set-Theoretic Membership

Pause for a moment and remember where $\mathbb{N}$ came from in Chapter 4. We defined $\mathbb{N} = \omega$ via von Neumann's sets:
$$
0 = \emptyset, \qquad 1 = \{0\}, \qquad 2 = \{0, 1\}, \qquad 3 = \{0, 1, 2\}, \qquad S(n) = n \cup \{n\}.
$$
Look at the elements of $3$: they are precisely the natural numbers strictly less than $3$! And notice that $2 \subseteq 3$ while $2 \le 3$. Is that a coincidence of small numbers, or a universal identity? The Bridge Theorem proves that von Neumann's set-theoretic construction and Peano's algebraic order are two faces of the exact same relation.

> [!theorem] Theorem 5.3.4 (Bridge Theorem: Algebraic Order Equals Membership)
> For all $m, n \in \omega = \mathbb{N}$,
> $$
> m < n \iff m \in n \qquad \text{and} \qquad m \le n \iff m \subseteq n.
> $$

**Proof:** We first prove $m < n \iff m \in n$ by induction on $n$ with $m$ universally quantified. Let
$$
A = \{n \in \mathbb{N} \mid \forall m \in \mathbb{N} \, (m < n \iff m \in n)\}.
$$
- *Base case ($n = 0$):* For any $m \in \mathbb{N}$, we know $0 \le m$, so by Trichotomy $m < 0$ is false; likewise, since $0 = \emptyset$, $m \in 0$ is false. Thus both sides of the biconditional are false, giving $0 \in A$.
- *Inductive step:* Assume $n \in A$, so that for all $m \in \mathbb{N}$, $m < n \iff m \in n$. Let $m \in \mathbb{N}$ be arbitrary. Combining Discreteness (Theorem 5.3.2(5)), the inductive hypothesis, and the von Neumann successor $S(n) = n \cup \{n\}$, we obtain the chain of equivalences
  $$
  \begin{aligned}
  m < S(n) &\iff m \le n \\
  &\iff (m < n \lor m = n) \\
  &\iff (m \in n \lor m \in \{n\}) \\
  &\iff m \in n \cup \{n\} = S(n).
  \end{aligned}
  $$
  Hence $S(n) \in A$.

By induction, $A = \mathbb{N}$, proving $m < n \iff m \in n$ for all $m, n \in \mathbb{N}$.

Before proving the second equivalence, recall from Chapter 4 that $\omega$ is a transitive set—that is, $n \subseteq \mathbb{N}$ for every $n \in \mathbb{N}$ (which also follows immediately by induction: $0 = \emptyset \subseteq \mathbb{N}$, and if $n \subseteq \mathbb{N}$ then $S(n) = n \cup \{n\} \subseteq \mathbb{N}$). Now let $m, n \in \mathbb{N}$:

- ($\Rightarrow$) Assume $m \le n$, and let $x \in m$. Since $m \subseteq \mathbb{N}$, we have $x \in \mathbb{N}$, so the first equivalence gives $x < m$. By transitivity of order, $x < n$, and the first equivalence yields $x \in n$. Thus $m \subseteq n$.
- ($\Leftarrow$) Assume $m \subseteq n$. Suppose for contradiction that $m \not\le n$. By Trichotomy, $n < m$, so the first equivalence gives $n \in m$. Since $m \subseteq n$, this forces $n \in n$, which by the first equivalence implies $n < n$, contradicting Trichotomy! Therefore $m \le n$. $\blacksquare$

This theorem is a preview of a grand theme we will encounter in Chapter 10: every von Neumann ordinal is strictly well-ordered by the membership relation $\in$ itself!

> [!figure] Figure Placeholder: Figure 5.3 - The Bridge Theorem: Algebraic Order, Subset Inclusion, and Membership
> *Aligns algebraic order ($m < n$), the directed membership graph ($m \in n$) spotlighting $S(2) = 2 \cup \{2\} = 3$, and nested von Neumann containment ($m \subseteq n$) across the shared columns $0, 1, 2, 3, 4$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch05 - Arithmetic and Order on the Natural Numbers/fig_5_3_bridge_theorem_von_neumann/fig_5_3_bridge_theorem_von_neumann.webp`

## Strong Induction, the Well-Ordering Principle, and Infinite Descent

In Ordinary Induction, to prove a property at $S(n)$ you are allowed to assume it only at the immediately preceding number $n$. Yet in number theory—such as factoring a composite number $n = a \cdot b$, where $a$ and $b$ are smaller than $n$ but rarely equal to $n - 1$—you need the property to hold for *all* numbers strictly less than $n$. Alternatively, you might prefer to argue by contradiction by picking the *smallest* counterexample.

Let us state all three principles formally for subsets of $\mathbb{N}$:

- **(IND) Principle of Ordinary Induction:** If $A \subseteq \mathbb{N}$ satisfies $0 \in A$ and $\forall n \in \mathbb{N} \, (n \in A \implies S(n) \in A)$, then $A = \mathbb{N}$.
- **(SIND) Principle of Strong (Complete) Induction:** If $A \subseteq \mathbb{N}$ satisfies
  $$
  \forall n \in \mathbb{N} \, \Bigl(\bigl(\forall k \in \mathbb{N} \, (k < n \implies k \in A)\bigr) \implies n \in A\Bigr),
  $$
  then $A = \mathbb{N}$.
- **(WOP) Well-Ordering Principle:** Every nonempty subset $B \subseteq \mathbb{N}$ has a **least element**—that is, an element $m \in B$ such that $m \le b$ for all $b \in B$. (By antisymmetry of $\le$, this least element is unique, and we denote it by $\min(B)$.)

> [!note] Why Strong Induction Has No Separate Base Case
> Look closely at the hypothesis of (SIND) when $n = 0$: the inner condition $\forall k \in \mathbb{N} \, (k < 0 \implies k \in A)$ is **vacuously true**, because no natural number $k$ satisfies $k < 0$. Therefore, verifying the single implication in (SIND) for all $n \in \mathbb{N}$ automatically forces $0 \in A$! In practice, however, proofs by strong induction still handle $n = 0$ (and sometimes $n = 1$ or several small values) as explicit cases whenever the general argument for $n$ requires $n$ to be large enough.

> [!theorem] Theorem 5.3.5 (Equivalence of Induction, Strong Induction, and Well-Ordering)
> Given the order and predecessor properties of $(\mathbb{N}, 0, S, <)$ established in Lemma 5.1.6 and Theorem 5.3.2, the three principles (IND), (SIND), and (WOP) are logically equivalent:
> $$
> \text{(IND)} \implies \text{(SIND)} \implies \text{(WOP)} \implies \text{(IND)}.
> $$
> Since (IND) is Peano Axiom (P5), all three principles hold unconditionally on $\mathbb{N}$.

**Proof:**
- **(IND) $\implies$ (SIND):** Suppose $A \subseteq \mathbb{N}$ satisfies the hypothesis of (SIND). Define the auxiliary set of "initial segments contained in $A$":
  $$
  B = \{n \in \mathbb{N} \mid \forall k \in \mathbb{N} \, (k < n \implies k \in A)\}.
  $$
  We prove $B = \mathbb{N}$ using (IND):
  - *Base case ($0 \in B$):* Since no $k \in \mathbb{N}$ satisfies $k < 0$, the implication $k < 0 \implies k \in A$ holds vacuously for all $k \in \mathbb{N}$. Hence $0 \in B$.
  - *Inductive step:* Assume $n \in B$. By definition of $B$, every $k < n$ belongs to $A$. By the (SIND) hypothesis on $A$, this forces $n \in A$. Now let $k \in \mathbb{N}$ satisfy $k < S(n)$. By Discreteness (Theorem 5.3.2(5)), $k \le n$, so either $k < n$ (in which case $k \in A$ because $n \in B$) or $k = n$ (in which case $k \in A$ as just shown). Hence every $k < S(n)$ belongs to $A$, meaning $S(n) \in B$.

  By (IND), $B = \mathbb{N}$. Now let $n \in \mathbb{N}$ be arbitrary. Since $S(n) \in B$ and $n < S(n)$, the definition of $B$ yields $n \in A$. Thus $A = \mathbb{N}$.

- **(SIND) $\implies$ (WOP):** Let $B \subseteq \mathbb{N}$ be nonempty, and suppose for contradiction that $B$ has no least element. Let $A = \mathbb{N} \setminus B$. We check that $A$ satisfies the hypothesis of (SIND): let $n \in \mathbb{N}$, and assume that every $k < n$ lies in $A$, meaning no element of $B$ is strictly smaller than $n$. Could $n$ belong to $B$? If $n \in B$, then for every $b \in B$ we cannot have $b < n$ (else $b \in A = \mathbb{N} \setminus B$, impossible), so by Trichotomy $n \le b$—making $n$ the least element of $B$, contrary to assumption! Hence $n \notin B$, i.e., $n \in A$. By (SIND), $A = \mathbb{N}$, which forces $B = \emptyset$, contradicting the assumption that $B$ is nonempty. Therefore $B$ has a least element.

- **(WOP) $\implies$ (IND):** Suppose $A \subseteq \mathbb{N}$ satisfies $0 \in A$ and $\forall n \in \mathbb{N} \, (n \in A \implies S(n) \in A)$. Let $B = \mathbb{N} \setminus A$, and suppose for contradiction that $B \neq \emptyset$. By (WOP), $B$ has a least element $m = \min(B)$. Because $0 \in A$, we have $m \neq 0$, so by the Predecessor Lemma (Lemma 5.1.6) there exists $k \in \mathbb{N}$ such that $m = S(k)$. Since $k < S(k) = m$ and $m$ is the least element of $B$, we must have $k \notin B$, i.e., $k \in A$. By the inductive closure of $A$, it follows that $m = S(k) \in A$, contradicting $m \in B = \mathbb{N} \setminus A$. Hence $B = \emptyset$, which means $A = \mathbb{N}$. $\blacksquare$

An immediately celebrated reformulation of the Well-Ordering Principle—pioneered by Pierre de Fermat in the seventeenth century to settle difficult Diophantine equations—is the **Method of Infinite Descent**.

> [!theorem] Corollary 5.3.6 (Fermat's Method of Infinite Descent)
> Let $P(n)$ be a property of natural numbers such that whenever $P(n)$ holds for some $n \in \mathbb{N}$, there exists $m \in \mathbb{N}$ with $m < n$ such that $P(m)$ holds. Then there is no $n \in \mathbb{N}$ for which $P(n)$ holds.

**Proof:** Let $B = \{n \in \mathbb{N} \mid P(n)\}$. If $B \neq \emptyset$, then by the Well-Ordering Principle, $B$ has a least element $n_0 = \min(B)$. Since $P(n_0)$ holds, the hypothesis yields $m \in \mathbb{N}$ with $m < n_0$ and $P(m)$. Then $m \in B$ and $m < n_0$, contradicting the minimality of $n_0$. Therefore $B = \emptyset$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 5.4 - Logical Equivalence Cycle: (IND), (SIND), (WOP), and Infinite Descent
> *Displays the clockwise equivalence cycle connecting Ordinary Induction, Strong Induction, and the Well-Ordering Principle via their exact proof sets, together with Corollary 5.3.6 (Fermat's Method of Infinite Descent) branching from (WOP).*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch05 - Arithmetic and Order on the Natural Numbers/fig_5_4_induction_wop_equivalence/fig_5_4_induction_wop_equivalence.webp`

## Worked Examples

> [!example] Example: Proving $n < 2^n$ for All $n \in \mathbb{N}$
> Prove that $n < 2^n$ for every $n \in \mathbb{N}$, and deduce that the function $n \mapsto 2^n$ is strictly order-preserving on $\mathbb{N}$ (that is, $m < n \implies 2^m < 2^n$).

**Solution:** We prove $n < 2^n$ by Ordinary Induction on $n$.

- *Base case ($n = 0$):* Since $2^0 = 1 = S(0)$, we have $0 < 1 = 2^0$.
- *Inductive step:* Assume $n < 2^n$. By Discreteness (Theorem 5.3.2(5)), this implies $S(n) \le 2^n$. Also, since $0 \le n < 2^n$, transitivity gives $0 < 2^n$. Adding $2^n$ to both sides of $0 < 2^n$ by Theorem 5.3.3(1) yields
  $$
  2^n = 0 + 2^n < 2^n + 2^n = 2^n \cdot 2 = 2^{S(n)}.
  $$
  Combining $S(n) \le 2^n$ with $2^n < 2^{S(n)}$ by transitivity, we conclude $S(n) < 2^{S(n)}$.

By induction, $n < 2^n$ for every $n \in \mathbb{N}$. Strict order-preservation ($m < n \implies 2^m < 2^n$) is the $a = 2$ case of Theorem 5.3.3(3): writing $n = m + S(k')$, we have $2^{S(k')} = 2^{k'} \cdot 2 \ge 1 \cdot 2 = 2 > 1$, so multiplying by $2^m > 0$ gives $2^m < 2^m \cdot 2^{S(k')} = 2^n$. (In Chapter 7, the inequality $n < 2^n$ will reappear as the finite shadow of Cantor's Theorem $|A| < |\mathcal{P}(A)|$!) $\blacksquare$

> [!example] Example: Fermat's Infinite Descent on $a^3 + 2b^3 = 4c^3$
> Prove strictly within $\mathbb{N}$ (using Infinite Descent, without negative numbers or prime factorization) that the only triple $(a, b, c) \in \mathbb{N}^3$ satisfying
> $$
> a^3 + 2b^3 = 4c^3
> $$
> is $(a, b, c) = (0, 0, 0)$.

**Solution:** First let us record the basic parity fact on $\mathbb{N}$: every $n \in \mathbb{N}$ is either *even* ($\exists k \in \mathbb{N} \, (n = 2k)$) or *odd* ($\exists k \in \mathbb{N} \, (n = 2k + 1)$), and never both. Indeed, existence follows by a two-line induction ($0 = 2 \cdot 0$; $S(2k) = 2k + 1$; $S(2k + 1) = 2(k + 1)$), while mutual exclusion follows by induction on $k$ with $j$ universally quantified (if $2k = 2j + 1$, then $k = 0$ fails since $0 \neq S(2j)$, and for $k = S(k')$ we get $j \neq 0$ else $2(k' + 1) = 1 \implies S(2k') = 0$, so writing $j = S(j')$ gives $S(S(2k')) = S(S(2j' + 1))$ and hence $2k' = 2j' + 1$, contradicting the inductive hypothesis).

Notice also that the cube of an odd number is odd: if $x = 2k + 1$, then expanding as in Section 5.2 yields
$$
x^3 = (2k + 1)^3 = 8k^3 + 12k^2 + 6k + 1 = 2(4k^3 + 6k^2 + 3k) + 1.
$$

Now, for each $s \in \mathbb{N}$, define the property $P(s)$ to mean:
$$
\text{"There exist } a, b, c \in \mathbb{N} \text{ such that } s = a + b + c, \; s > 0, \text{ and } a^3 + 2b^3 = 4c^3.\text{"}
$$
Suppose $P(s)$ holds for some $s \in \mathbb{N}$, witnessed by $(a, b, c)$. We will produce a witness $(a_1, b_1, c_1)$ with $s_1 = a_1 + b_1 + c_1 < s$ satisfying $P(s_1)$:

1. If $a$ were odd, then $a^3 = 2u + 1$ for some $u \in \mathbb{N}$, so $a^3 + 2b^3 = 2(u + b^3) + 1$ would be odd, while $4c^3 = 2(2c^3)$ is even—impossible! Thus $a$ is even: $a = 2a_1$ for some $a_1 \in \mathbb{N}$. Substituting gives
   $$
   2(4a_1^3 + b^3) = 8a_1^3 + 2b^3 = 4c^3 = 2(2c^3),
   $$
   and Multiplicative Cancellation by $2 \neq 0$ (Theorem 5.2.8) yields $4a_1^3 + b^3 = 2c^3$.
2. Rewriting this as $b^3 + 2(2a_1^3) = 2c^3$, the exact same parity argument shows $b$ cannot be odd; hence $b = 2b_1$ for some $b_1 \in \mathbb{N}$. Substituting gives $2(2a_1^3 + 4b_1^3) = 2c^3$, and cancelling $2$ yields $2(a_1^3 + 2b_1^3) = c^3$.
3. By the same parity argument once more, $c$ must be even: $c = 2c_1$ for some $c_1 \in \mathbb{N}$. Substituting gives $2(a_1^3 + 2b_1^3) = 8c_1^3 = 2(4c_1^3)$, and cancelling $2$ gives
   $$
   a_1^3 + 2b_1^3 = 4c_1^3.
   $$

Set $s_1 := a_1 + b_1 + c_1$. Then $s = a + b + c = 2(a_1 + b_1 + c_1) = 2s_1$. Since $s > 0$, we must have $s_1 > 0$ (otherwise $s = 2 \cdot 0 = 0$). Adding $s_1$ to $0 < s_1$ gives $s_1 < s_1 + s_1 = 2s_1 = s$. Thus $P(s_1)$ holds with $s_1 < s$!

By Fermat's Method of Infinite Descent (Corollary 5.3.6), $P(s)$ holds for *no* $s \in \mathbb{N}$. Consequently, any solution $(a, b, c) \in \mathbb{N}^3$ to $a^3 + 2b^3 = 4c^3$ must satisfy $a + b + c = 0$, which by Proposition 5.1.7(1) forces $a = b = c = 0$. $\blacksquare$

## 5.3 Exercises

### Problem 5.3.1: Maximum Principle for Bounded Subsets of $\mathbb{N}$

> [!abstract] Problem Statement
> A subset $A \subseteq \mathbb{N}$ is **bounded above** if there exists $M \in \mathbb{N}$ such that $a \le M$ for all $a \in A$. Using the Well-Ordering Principle, prove that every nonempty subset $A \subseteq \mathbb{N}$ that is bounded above has a **greatest element** (an element $m \in A$ such that $a \le m$ for all $a \in A$).

### Problem 5.3.2: Strictly Decreasing and Weakly Increasing Sequences in $\mathbb{N}$

> [!abstract] Problem Statement
> 1. Prove that there does not exist a function $f: \mathbb{N} \to \mathbb{N}$ such that $f(S(n)) < f(n)$ for all $n \in \mathbb{N}$.
> 2. Prove that for *every* function $g: \mathbb{N} \to \mathbb{N}$, there exists a strictly increasing sequence of indices $n_0 < n_1 < n_2 < \dots$ in $\mathbb{N}$ such that $g(n_0) \le g(n_1) \le g(n_2) \le \dots$.

### Problem 5.3.3: Cancellation Laws for Powers and Exponents

> [!abstract] Problem Statement
> Using Theorem 5.3.3 and Trichotomy, prove that:
> 1. For all $a, b \in \mathbb{N}$ and all $n \in \mathbb{N}^+$, if $a^n = b^n$, then $a = b$.
> 2. For all $a, m, n \in \mathbb{N}$ with $a \ge 2$, if $a^m = a^n$, then $m = n$.

### Problem 5.3.4: Strictly Increasing Maps and Order Automorphisms of $\mathbb{N}$

> [!abstract] Problem Statement
> Let $f: \mathbb{N} \to \mathbb{N}$ be a strictly increasing function—that is, $f(m) < f(n)$ whenever $m < n$ (equivalently, $f(n) < f(S(n))$ for all $n \in \mathbb{N}$).
> 1. Prove by induction that $n \le f(n)$ for every $n \in \mathbb{N}$.
> 2. Deduce that if $f: \mathbb{N} \to \mathbb{N}$ is a bijection that preserves order (meaning $m < n \iff f(m) < f(n)$ for all $m, n \in \mathbb{N}$), then $f$ must be the identity function: $f(n) = n$ for all $n \in \mathbb{N}$.

### Problem 5.3.5: The Postage Stamp Problem via Strong Induction

> [!abstract] Problem Statement
> Prove by Strong Induction that every natural number $n \ge 8$ can be written in the form $n = 3a + 5b$ for some $a, b \in \mathbb{N}$. Also prove that $7$ cannot be written in this form.

### Problem 5.3.6: The Archimedean Property of $\mathbb{N}$

> [!abstract] Problem Statement
> Prove that for every $a \in \mathbb{N}$ and every $b \in \mathbb{N}^+$, there exists $n \in \mathbb{N}$ such that $n \cdot b > a$. Deduce using the Well-Ordering Principle that there exists a unique $q \in \mathbb{N}$ such that
> $$
> q \cdot b \le a < (q + 1) \cdot b.
> $$

---

# 5.4 Euclidean Division, Primes, and the Fundamental Theorem of Arithmetic

With the Well-Ordering Principle in hand, we are ready for the crowning jewel of elementary arithmetic: the multiplicative anatomy of the natural numbers. Every natural number $n \ge 2$ decomposes into a unique product of indivisible atoms—the prime numbers. In standard undergraduate number theory, this theorem is usually proved inside $\mathbb{Z}$ using Bézout's identity $ax + by = \gcd(a, b)$, which relies heavily on negative coefficients. Because we have not yet constructed $\mathbb{Z}$, we will prove Euclidean Division, Euclid's Lemma, and the Fundamental Theorem of Arithmetic **entirely inside $\mathbb{N}$**, revealing how naturally they flow from the Well-Ordering Principle alone.

## The Euclidean Division Algorithm and Divisibility

Even though exact division is only occasionally possible in $\mathbb{N}$, division *with remainder* is always possible—and always unique.

> [!theorem] Theorem 5.4.1 (Euclidean Division Algorithm on $\mathbb{N}$)
> For every $a \in \mathbb{N}$ and every $b \in \mathbb{N}^+$, there exist unique $q, r \in \mathbb{N}$ such that
> $$
> a = b \cdot q + r \qquad \text{and} \qquad 0 \le r < b.
> $$
> The numbers $q$ and $r$ are called the **quotient** and **remainder** upon dividing $a$ by $b$.

**Proof:**
- *Existence:* Consider the set of all achievable remainders:
  $$
  R = \{r \in \mathbb{N} \mid \exists q \in \mathbb{N} \, (a = b \cdot q + r)\}.
  $$
  First, $R$ is nonempty because $a = b \cdot 0 + a$, so $a \in R$. By the Well-Ordering Principle (Theorem 5.3.5), $R$ has a least element $r = \min(R)$. By definition of $R$, there exists $q \in \mathbb{N}$ such that $a = b \cdot q + r$. Clearly $0 \le r$. We claim $r < b$. Suppose for contradiction that $r \ge b$ (by Trichotomy). Then there exists $r' \in \mathbb{N}$ such that $b + r' = r$. Since $b > 0$, Lemma 5.3.1 gives $r' < r' + b = r$. Moreover,
  $$
  a = b \cdot q + r = b \cdot q + (b + r') = (b \cdot q + b) + r' = b \cdot S(q) + r',
  $$
  which places $r' \in R$ with $r' < r$, contradicting the minimality of $r$ in $R$! Thus $0 \le r < b$.

- *Uniqueness:* Suppose $a = b \cdot q_1 + r_1 = b \cdot q_2 + r_2$ with $0 \le r_1 < b$ and $0 \le r_2 < b$. We first show $q_1 = q_2$. Suppose for contradiction that $q_1 \neq q_2$; by Trichotomy and symmetry, assume without loss of generality that $q_1 < q_2$. By Discreteness (Theorem 5.3.2(5)), $S(q_1) \le q_2$. Multiplying by $b > 0$ (Theorem 5.3.3(2)) yields $b \cdot S(q_1) \le b \cdot q_2$. Using $r_1 < b$ and $0 \le r_2$, we obtain the strict chain
  $$
  a = b \cdot q_1 + r_1 < b \cdot q_1 + b = b \cdot S(q_1) \le b \cdot q_2 \le b \cdot q_2 + r_2 = a,
  $$
  giving $a < a$, which violates Trichotomy! Hence $q_1 = q_2$. Then $b \cdot q_1 + r_1 = b \cdot q_1 + r_2$, and Additive Cancellation (Theorem 5.1.5) forces $r_1 = r_2$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 5.5 - Euclidean Division via Well-Ordering of Remainders ($a = 42, b = 5$)
> *Animates the eight jumps of width $5$ shrinking the remainder set $R$ down to $r = \min(R) = 2 \in [0, 5)$ while ruling out the $q = 9$ overshoot, then visualizes the Trichotomy contradiction $a < a$ proving uniqueness of $(q, r)$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch05 - Arithmetic and Order on the Natural Numbers/fig_5_5_euclidean_division_wop/fig_5_5_euclidean_division_wop.webm`

When the remainder $r$ is zero, $b$ divides $a$ evenly. Let us formalize divisibility on $\mathbb{N}$ and gather its essential laws.

> [!abstract] Definition: Divisibility on $\mathbb{N}$
> For $d, n \in \mathbb{N}$, we say that $d$ **divides** $n$ (or that $d$ is a **divisor** of $n$, or $n$ is a **multiple** of $d$), written $d \mid n$, if there exists $k \in \mathbb{N}$ such that $n = d \cdot k$. If no such $k$ exists, we write $d \nmid n$.

> [!theorem] Proposition 5.4.2 (Basic Properties of Divisibility on $\mathbb{N}$)
> For all $a, b, c, d, x, y \in \mathbb{N}$:
> 1. *Reflexivity and Extremes:* $a \mid a$, $1 \mid a$, and $a \mid 0$; conversely, $0 \mid a \iff a = 0$.
> 2. *Transitivity:* If $a \mid b$ and $b \mid c$, then $a \mid c$.
> 3. *Antisymmetry on $\mathbb{N}$:* If $a \mid b$ and $b \mid a$, then $a = b$.
> 4. *Nonnegative Linear Combinations:* If $d \mid a$ and $d \mid b$, then $d \mid (a \cdot x + b \cdot y)$.
> 5. *Difference Closure:* If $d \mid a$, $d \mid b$, and $a + c = b$, then $d \mid c$.
> 6. *Size Bound:* If $d \mid a$ and $a > 0$, then $1 \le d \le a$.

**Proof:**
1. Immediate from $a = a \cdot 1$, $a = 1 \cdot a$, $0 = a \cdot 0$, and $a = 0 \cdot k \iff a = 0$.
2. If $b = a k_1$ and $c = b k_2$, then $c = (a k_1) k_2 = a (k_1 k_2)$, so $a \mid c$.
3. Suppose $a \mid b$ and $b \mid a$. If $a = 0$, then $0 \mid b$ gives $b = 0 = a$. Assume $a > 0$, and write $b = a k_1$ and $a = b k_2$. Then $a \cdot 1 = a = a(k_1 k_2)$, so Multiplicative Cancellation ($a \neq 0$) gives $k_1 k_2 = 1$. Since $k_1 = 0$ or $k_2 = 0$ would force $0 = 1$, both $k_1 \ge 1$ and $k_2 \ge 1$. If $k_1 \ge 2$, then Theorem 5.3.3(2) yields $1 = k_1 k_2 \ge 2 \cdot 1 = 2 > 1$, impossible. Thus $k_1 = 1$, whence $b = a \cdot 1 = a$.
4. If $a = d k_1$ and $b = d k_2$, then $ax + by = d k_1 x + d k_2 y = d(k_1 x + k_2 y)$, so $d \mid (ax + by)$.
5. Assume $d \mid a$, $d \mid b$, and $a + c = b$, and write $a = d k_1$ and $b = d k_2$. If $d = 0$, then $a = b = 0$, so $c = 0$ and $0 \mid 0$. If $d > 0$, then $d k_1 = a \le a + c = b = d k_2$, so Theorem 5.3.3(2) implies $k_1 \le k_2$. Choose $k_3 \in \mathbb{N}$ such that $k_1 + k_3 = k_2$. Then
   $$
   a + d k_3 = d k_1 + d k_3 = d(k_1 + k_3) = d k_2 = b = a + c,
   $$
   and Additive Cancellation (Theorem 5.1.5) gives $c = d k_3$, proving $d \mid c$.
6. Write $a = d \cdot k$. Since $a > 0$, the Zero-Product Property forces $d \neq 0$ and $k \neq 0$, hence $d \ge 1$ and $k \ge 1$. Multiplying $1 \le k$ by $d > 0$ gives $d = d \cdot 1 \le d \cdot k = a$. $\blacksquare$

Property (5), *Difference Closure*, is our purely natural-number surrogate for "if $d \mid a$ and $d \mid b$, then $d \mid (b - a)$"—notice how cleanly it works without ever leaving $\mathbb{N}$! Also notice that Properties (1)–(3) show that divisibility $(\mathbb{N}, \mid)$ is itself a partial order on $\mathbb{N}$ (with least element $1$ and greatest element $0$).

## Primes, Euclid's Theorems, and Unique Factorization

> [!abstract] Definition: Prime and Composite Numbers
> A natural number $p \in \mathbb{N}$ is **prime** if $p \ge 2$ and its only divisors in $\mathbb{N}$ are $1$ and $p$ (equivalently: $p \ge 2$, and whenever $p = a \cdot b$ with $a, b \in \mathbb{N}$, either $a = 1$ or $b = 1$).
>
> A natural number $n \in \mathbb{N}$ is **composite** if $n \ge 2$ and $n$ is not prime—equivalently, there exist $a, b \in \mathbb{N}$ with $n = a \cdot b$, $1 < a < n$, and $1 < b < n$.

Why are $0$ and $1$ classified as *neither* prime nor composite? For $0$, the reason is obvious: every natural number divides $0$, so $0$ has infinitely many divisors. For $1$, the exclusion is much more instructive: $1$ is the unique multiplicatively invertible element (the unique *unit*) of $\mathbb{N}$. If $1$ were counted as a prime, then the uniqueness of prime factorization would collapse immediately, since $6 = 2 \cdot 3 = 1 \cdot 2 \cdot 3 = 1 \cdot 1 \cdot 2 \cdot 3$ would admit infinitely many factorizations! Instead, $1$ plays the role of the *empty product* of zero primes, while every $n \ge 2$ is either prime or composite.

> [!theorem] Lemma 5.4.3 (Existence of a Prime Divisor)
> Every natural number $n \ge 2$ is divisible by at least one prime; in fact, its least divisor greater than $1$ is prime.

**Proof:** Let $D = \{d \in \mathbb{N} \mid d \ge 2 \text{ and } d \mid n\}$. Since $n \ge 2$ and $n \mid n$, we have $n \in D$, so $D$ is nonempty. By the Well-Ordering Principle, $D$ has a least element $p = \min(D)$. We claim $p$ is prime. Certainly $p \ge 2$. Let $d \in \mathbb{N}$ satisfy $d \mid p$. Since $p > 0$, Proposition 5.4.2(6) gives $1 \le d \le p$. By transitivity of divisibility, $d \mid n$. If $d \neq 1$, then $d \ge 2$, so $d \in D$; minimality of $p$ then forces $p \le d$, whence $d = p$ by antisymmetry. Thus the only divisors of $p$ are $1$ and $p$, so $p$ is prime. $\blacksquare$

This simple lemma already unlocks one of the oldest and most celebrated proofs in all of mathematics.

> [!theorem] Theorem 5.4.4 (Euclid's Theorem: Infinitude of Primes)
> For every $n \in \mathbb{N}$, there exists a prime number $p$ such that $p > n$. (Equivalently, there are infinitely many primes: no finite collection of primes contains all primes.)

**Proof:** Using Simple Recursion (Theorem 4.3.1), recall the factorial function $0! = 1$ and $S(k)! = k! \cdot S(k)$. A routine induction on $n$ shows both that $n! \ge 1$ for every $n \in \mathbb{N}$ and that every $d \in \mathbb{N}$ satisfying $1 \le d \le n$ divides $n!$ (for $n = 0$ this is vacuous; if true for $n$, then for $1 \le d \le S(n)$, either $d \le n$ so $d \mid n! \mid S(n)!$, or $d = S(n)$ so $S(n) \mid S(n)!$).

Now fix an arbitrary $n \in \mathbb{N}$ and set $N := n! + 1$. Since $n! \ge 1$, we have $N \ge 2$. By Lemma 5.4.3, $N$ has a prime divisor $p$. We claim $p > n$. Suppose for contradiction that $p \le n$. Since $p$ is prime, $p \ge 2 > 0$, so $1 \le p \le n$, which implies $p \mid n!$. Now we have $p \mid n!$, $p \mid N$, and $n! + 1 = N$. By Difference Closure (Proposition 5.4.2(5)), it follows that $p \mid 1$. By Proposition 5.4.2(6), this forces $p \le 1$, contradicting $p \ge 2$! Therefore $p > n$.

*(Note: Euclid's classical variant takes any finite list of primes $p_1, \dots, p_k$ and applies the exact same argument to $N = p_1 p_2 \cdots p_k + 1 \ge 2$ to produce a prime divisor $p$ distinct from all of $p_1, \dots, p_k$.)* $\blacksquare$

Now we come to the decisive engine behind unique factorization: **Euclid's Lemma**. Notice that the definition of a prime $p$ says only that $p$ cannot be *factored* nontrivially ($p = ab \implies a = 1 \lor b = 1$); algebraists call this property *irreducibility*. Euclid's Lemma asserts a seemingly much stronger property (*primality*): whenever $p$ divides a product $ab$, it must divide one of the factors $a$ or $b$. As Problem 5.4.6 will dramatically show, irreducibility does *not* automatically imply primality in arbitrary multiplicative systems! Inside $\mathbb{N}$, it is the **Euclidean Division Algorithm**—together with the Well-Ordering Principle—that makes the two notions coincide.

> [!theorem] Lemma 5.4.5 (Euclid's Lemma on $\mathbb{N}$)
> Let $p \in \mathbb{N}$ be prime and let $a, b \in \mathbb{N}$. If $p \mid a \cdot b$, then $p \mid a$ or $p \mid b$.

**Proof:** Assume $p \mid a \cdot b$ and $p \nmid a$; we must prove that $p \mid b$. Consider the set
$$
S = \{x \in \mathbb{N}^+ \mid p \mid x \cdot b\}.
$$
Observe two key memberships in $S$:
1. Since $p \ge 2 > 0$ and $p \mid p \cdot b$, we have $p \in S$; in particular, $S$ is nonempty.
2. Since $p \nmid a$ whereas $p \mid 0$, we must have $a \neq 0$, so $a \in \mathbb{N}^+$; together with $p \mid a \cdot b$, this gives $a \in S$.

By the Well-Ordering Principle, $S$ has a least element $m = \min(S)$. We claim that **$m$ divides every element of $S$**.

To prove this claim, let $x \in S$ be arbitrary. Because $m \in S \subseteq \mathbb{N}^+$, we have $m > 0$, so Euclidean Division (Theorem 5.4.1) produces $q, r \in \mathbb{N}$ such that
$$
x = m \cdot q + r \qquad \text{and} \qquad 0 \le r < m.
$$
Multiplying both sides by $b$ yields
$$
x \cdot b = (m \cdot b) \cdot q + r \cdot b.
$$
Since $x \in S$ and $m \in S$, we know that $p \mid x \cdot b$ and $p \mid m \cdot b$ (hence $p \mid (m \cdot b) \cdot q$). Applying Difference Closure (Proposition 5.4.2(5)) to $(m \cdot b) \cdot q + r \cdot b = x \cdot b$, we deduce that $p \mid r \cdot b$. Now if $r > 0$, then $r \in \mathbb{N}^+$ and $p \mid r \cdot b$, putting $r \in S$ with $r < m$ and contradicting the minimality of $m$ in $S$! Therefore $r = 0$, which means $x = m \cdot q$, i.e., $m \mid x$. This establishes the claim.

Now apply the claim to our two distinguished elements $p \in S$ and $a \in S$:
- Since $p \in S$, we obtain $m \mid p$. Because $p$ is prime, its only divisors are $1$ and $p$, so either $m = 1$ or $m = p$.
- Since $a \in S$, we obtain $m \mid a$. If $m = p$, this would give $p \mid a$, contradicting our hypothesis $p \nmid a$!

Therefore $m = 1$. Since $m \in S$, we have $1 \in S$, which by definition of $S$ means $p \mid 1 \cdot b = b$. $\blacksquare$

Pause and admire that proof! Not a single negative number appeared, yet the Well-Ordering Principle + Euclidean Division carved out the exact structure of the ideal $S = \{x \in \mathbb{N}^+ \mid p \mid xb\}$ and forced $1 \in S$. Extending Euclid's Lemma to any finite product is a brisk induction.

> [!theorem] Corollary 5.4.6 (Generalized Euclid's Lemma)
> Let $p \in \mathbb{N}$ be prime, and let $a_1, a_2, \dots, a_k \in \mathbb{N}$ with $k \ge 1$.
> 1. If $p \mid a_1 a_2 \cdots a_k$, then $p \mid a_i$ for some $1 \le i \le k$.
> 2. If $q_1, q_2, \dots, q_k$ are primes and $p \mid q_1 q_2 \cdots q_k$, then $p = q_i$ for some $1 \le i \le k$.

**Proof:**
1. We induct on $k \ge 1$ (equivalently, write $k = S(m)$ and induct on $m \in \mathbb{N}$). For $k = 1$, $p \mid a_1$ is tautological. Assuming the statement holds for products of $k$ factors, suppose $p \mid (a_1 \cdots a_k) \cdot a_{k+1}$. By Lemma 5.4.5, either $p \mid a_1 \cdots a_k$ (in which case the inductive hypothesis yields $p \mid a_i$ for some $1 \le i \le k$) or $p \mid a_{k+1}$.
2. By Part (1), $p \mid q_i$ for some $1 \le i \le k$. Since $q_i$ is prime, its only divisors are $1$ and $q_i$; because $p \ge 2$, we conclude $p = q_i$. $\blacksquare$

We are now ready to prove the **Fundamental Theorem of Arithmetic**. To state uniqueness cleanly and rigorously without invoking permutations beforehand, we arrange the prime factors in nondecreasing order $p_1 \le p_2 \le \dots \le p_k$ (which is always possible by commutativity and associativity of multiplication, since $\le$ is a total order on $\mathbb{N}$).

> [!theorem] Theorem 5.4.7 (Fundamental Theorem of Arithmetic)
> Every natural number $n \ge 2$ can be expressed as a finite product of prime numbers in nondecreasing order:
> $$
> n = p_1 \cdot p_2 \cdots p_k \qquad (k \ge 1, \; p_1 \le p_2 \le \dots \le p_k \text{ all prime}).
> $$
> Moreover, this representation is **unique**: if $n = p_1 \cdots p_k = q_1 \cdots q_\ell$ where $p_1 \le \dots \le p_k$ and $q_1 \le \dots \le q_\ell$ are all prime, then $k = \ell$ and $p_i = q_i$ for every $1 \le i \le k$.

**Proof:**
- *Existence (by Strong Induction):* Let
  $$
  A = \{0, 1\} \cup \{n \in \mathbb{N} \mid n \ge 2 \text{ and } n \text{ is a finite product of primes}\}.
  $$
  We prove $A = \mathbb{N}$ by Strong Induction (Theorem 5.3.5). Let $n \in \mathbb{N}$ and assume every $m < n$ belongs to $A$. If $n = 0$ or $n = 1$, then $n \in A$ immediately. Assume now that $n \ge 2$.
  - If $n$ is prime, then $n$ is already a product of $k = 1$ prime (itself), so $n \in A$.
  - If $n$ is composite, then $n = a \cdot b$ for some $a, b \in \mathbb{N}$ with $1 < a < n$ and $1 < b < n$. By the strong inductive hypothesis, $a \in A$ and $b \in A$. Since $a \ge 2$ and $b \ge 2$, each is a finite product of primes: $a = p_1 \cdots p_r$ and $b = p'_1 \cdots p'_s$. Then $n = a \cdot b = p_1 \cdots p_r \cdot p'_1 \cdots p'_s$ is a finite product of primes, so $n \in A$.

  By Strong Induction, $A = \mathbb{N}$. Finally, by commutativity and associativity of multiplication and the totality of $\le$, any finite product of primes can be reordered into nondecreasing order $p_1 \le p_2 \le \dots \le p_k$.

- *Uniqueness (by Strong Induction):* Let
  $$
  U = \{0, 1\} \cup \{n \in \mathbb{N} \mid n \ge 2 \text{ and } n \text{ has a unique nondecreasing prime factorization}\}.
  $$
  Let $n \in \mathbb{N}$, and assume every $m < n$ lies in $U$. If $n = 0$ or $n = 1$, then $n \in U$ immediately. Suppose $n \ge 2$, and suppose
  $$
  n = p_1 \cdot p_2 \cdots p_k = q_1 \cdot q_2 \cdots q_\ell
  $$
  are two prime factorizations with $p_1 \le p_2 \le \dots \le p_k$ and $q_1 \le q_2 \le \dots \le q_\ell$.

  Since $p_1 \mid n = q_1 \cdots q_\ell$, Corollary 5.4.6(2) implies $p_1 = q_j$ for some $1 \le j \le \ell$. Because the $q$-factors are in nondecreasing order, we have $q_1 \le q_j = p_1$. By exact symmetry, $q_1 \mid n = p_1 \cdots p_k$, so $q_1 = p_i$ for some $1 \le i \le k$, yielding $p_1 \le p_i = q_1$. By antisymmetry of $\le$, we conclude
  $$
  p_1 = q_1.
  $$

  We now compare the remaining factors:
  - If $k = 1$, then $q_1 \cdot 1 = p_1 = q_1 \cdots q_\ell$. If $\ell \ge 2$, then setting $M = q_2 \cdots q_\ell \ge 2$ gives $q_1 \cdot 1 = q_1 \cdot M$; cancelling $q_1 > 0$ yields $1 = M \ge 2$, impossible! Thus $\ell = 1$, and $p_1 = q_1$.
  - Symmetrically, if $\ell = 1$, then $k = 1$ and $p_1 = q_1$.
  - Suppose $k \ge 2$ and $\ell \ge 2$, and write $k = S(k')$, $\ell = S(\ell')$ with $k', \ell' \ge 1$. Set $n' := p_2 \cdots p_k$ and $n'' := q_2 \cdots q_\ell$. Then $p_1 \cdot n' = n = q_1 \cdot n'' = p_1 \cdot n''$. Since $p_1 > 0$, Multiplicative Cancellation (Theorem 5.2.8) gives $n' = n''$. Moreover, since $p_2 \ge 2$ we have $n' \ge 2 > 0$, and since $p_1 \ge 2 > 1$, Theorem 5.3.3(2) gives
    $$
    2 \le n' = 1 \cdot n' < p_1 \cdot n' = n.
    $$
    Hence $n' < n$, so the strong inductive hypothesis applies to $n'$! Because $p_2 \le \dots \le p_k$ and $q_2 \le \dots \le q_\ell$ are both nondecreasing prime factorizations of $n'$, we deduce that $k' = \ell'$ (hence $k = S(k') = S(\ell') = \ell$) and $p_i = q_i$ for every $2 \le i \le k$. Combined with $p_1 = q_1$, the two factorizations are identical, so $n \in U$.

  By Strong Induction, $U = \mathbb{N}$, completing the proof. $\blacksquare$

Grouping equal primes together in Theorem 5.4.7 yields the **canonical prime-power factorization**: every $n \ge 2$ can be written uniquely in the form
$$
n = p_1^{e_1} \cdot p_2^{e_2} \cdots p_r^{e_r},
$$
where $r \ge 1$, $p_1 < p_2 < \dots < p_r$ are distinct primes, and $e_1, \dots, e_r \in \mathbb{N}^+$.

> [!note] Looking Ahead: From Unique Factorization to Gödel Numbering (Chapter 14)
> The Fundamental Theorem of Arithmetic is far more than a crown jewel of number theory—it is the bridge that allows *arithmetic to talk about syntax*. Suppose you have any finite sequence of natural numbers $(a_1, a_2, \dots, a_k)$, perhaps representing the symbols of a logical formula or the lines of a formal proof. Let $p_1 = 2, p_2 = 3, p_3 = 5, \dots$ list the primes in increasing order, and encode the sequence as the single natural number
> $$
> N = p_1^{a_1 + 1} \cdot p_2^{a_2 + 1} \cdots p_k^{a_k + 1}.
> $$
> (We shift each exponent by $+1$ so that trailing zeros are never lost!) Because Theorem 5.4.7 guarantees uniqueness of the prime-power decomposition of $N$, *no two distinct finite sequences ever receive the same code*, and the original sequence $(a_1, \dots, a_k)$ can be uniquely recovered from $N$ purely via divisibility! In Chapter 14, this encoding—refined into Gödel numbering $\ulcorner e \urcorner$ and paired with Gödel's $\beta$-function—will allow Peano Arithmetic to formalize its own provability predicate and will power Gödel's Incompleteness Theorems.

## Worked Examples

> [!example] Example: Repeated Euclidean Division and Base-$b$ Representations
> Explain how repeated application of the Euclidean Division Algorithm (Theorem 5.4.1) decomposes any natural number $n \in \mathbb{N}^+$ into base-$b$ digits for any base $b \ge 2$, and prove that the process always terminates. Apply the method explicitly to write $n = 213$ in base $b = 5$.

**Solution:** Let $b \ge 2$ and let $n \in \mathbb{N}^+$. We define a sequence of quotients $q_0, q_1, \dots$ and remainders (digits) $d_0, d_1, \dots$ inductively starting at $q_0 := n$. Whenever $q_i > 0$, Theorem 5.4.1 provides unique $q_{i+1}, d_i \in \mathbb{N}$ such that
$$
q_i = b \cdot q_{i+1} + d_i \qquad \text{and} \qquad 0 \le d_i < b.
$$
Why must this process eventually reach $q_{k+1} = 0$? Whenever $q_i > 0$, observe that if $q_{i+1} > 0$, then since $b \ge 2 > 1$, Theorem 5.3.3(2) yields
$$
q_{i+1} = 1 \cdot q_{i+1} < b \cdot q_{i+1} \le b \cdot q_{i+1} + d_i = q_i,
$$
and if $q_{i+1} = 0$, then trivially $0 = q_{i+1} < q_i$. In every step with $q_i > 0$, the quotient drops strictly: $q_{i+1} < q_i$. By the Well-Ordering Principle (or Corollary 5.3.6 / Problem 5.3.2(1)), the set of produced quotients must contain a least element, which cannot be positive—hence $q_{k+1} = 0$ for some $k \in \mathbb{N}$ with $q_k = d_k \neq 0$. Back-substituting the equations yields the base-$b$ expansion
$$
n = d_k b^k + d_{k-1} b^{k-1} + \dots + d_1 b + d_0.
$$

Let us execute this algorithm for $n = 213$ and $b = 5$:
$$
\begin{aligned}
213 &= 5 \cdot 42 + 3 && (d_0 = 3, \; q_1 = 42), \\
42  &= 5 \cdot 8  + 2 && (d_1 = 2, \; q_2 = 8), \\
8   &= 5 \cdot 1  + 3 && (d_2 = 3, \; q_3 = 1), \\
1   &= 5 \cdot 0  + 1 && (d_3 = 1, \; q_4 = 0).
\end{aligned}
$$
Back-substituting from bottom to top confirms
$$
213 = 1 \cdot 5^3 + 3 \cdot 5^2 + 2 \cdot 5^1 + 3 \cdot 5^0 = 125 + 75 + 10 + 3,
$$
so the base-$5$ representation of $213$ is $(1323)_5$. Problem 5.4.1 asks you to turn this procedure into a complete proof of existence *and* uniqueness for all $n \in \mathbb{N}^+$ and all bases $b \ge 2$. $\blacksquare$

> [!example] Example: Why $\sqrt{2}$ Is Not a Ratio of Natural Numbers (via FTA)
> Using the Fundamental Theorem of Arithmetic, prove that there do not exist $a, b \in \mathbb{N}^+$ such that
> $$
> a^2 = 2b^2.
> $$

**Solution:** Suppose for contradiction that there exist $a, b \in \mathbb{N}^+$ satisfying $a^2 = 2b^2$. For every $n \in \mathbb{N}^+$, define the **$2$-adic valuation** $v_2(n) \in \mathbb{N}$ to be the exact number of occurrences of the prime $2$ in the unique prime factorization of $n$ (setting $v_2(1) = 0$, and $v_2(n) = 0$ if $2 \nmid n$). By Theorem 5.4.7, we may write
$$
a = 2^{e} \cdot u \qquad \text{and} \qquad b = 2^{f} \cdot w,
$$
where $e = v_2(a) \in \mathbb{N}$, $f = v_2(b) \in \mathbb{N}$, and $u, w \in \mathbb{N}^+$ are not divisible by $2$ (each is either $1$ or a product of odd primes).

Squaring $a$ and $b$ using the Laws of Exponents (Theorem 5.2.9) yields
$$
a^2 = 2^{2e} \cdot u^2 \qquad \text{and} \qquad 2b^2 = 2^{2f + 1} \cdot w^2.
$$
Because $2$ is prime and $2 \nmid u$, Euclid's Lemma (Lemma 5.4.5) implies $2 \nmid u^2$; similarly $2 \nmid w^2$. Consequently, in the unique prime factorization of $a^2$, the prime $2$ appears with exact multiplicity $2e$, whereas in the unique prime factorization of $2b^2$, the prime $2$ appears with exact multiplicity $2f + 1$.

Since $a^2 = 2b^2$, the uniqueness clause of the Fundamental Theorem of Arithmetic (Theorem 5.4.7) forces
$$
2e = 2f + 1.
$$
However, $2e = 2 \cdot e + 0$ has remainder $0$ upon Euclidean division by $2$, whereas $2f + 1 = 2 \cdot f + 1$ has remainder $1$ upon Euclidean division by $2$, contradicting the uniqueness of remainders in Theorem 5.4.1! Therefore, no $a, b \in \mathbb{N}^+$ satisfy $a^2 = 2b^2$. (When we construct $\mathbb{Q}$ and $\mathbb{R}$ in Chapters 9 and 10, this single calculation immediately proves that $\sqrt{2}$ is irrational!) $\blacksquare$

## 5.4 Exercises

### Problem 5.4.1: Existence and Uniqueness of Base-$b$ Representations

> [!abstract] Problem Statement
> Let $b \in \mathbb{N}$ satisfy $b \ge 2$. Prove that every $n \in \mathbb{N}^+$ can be written in the form
> $$
> n = \sum_{i=0}^{k} d_i \cdot b^i,
> $$
> where $k \in \mathbb{N}$, $0 \le d_i < b$ for all $0 \le i \le k$, and $d_k \neq 0$. Moreover, prove that $k$ and the digits $d_0, d_1, \dots, d_k$ are uniquely determined by $n$ and $b$.

### Problem 5.4.2: Infinitely Many Primes of the Form $4k + 3$

> [!abstract] Problem Statement
> Prove strictly within $\mathbb{N}$ that there are infinitely many prime numbers of the form $4k + 3$ ($k \in \mathbb{N}$)—that is, for every $n \in \mathbb{N}$, there exists a prime $p > n$ such that $p = 4k + 3$ for some $k \in \mathbb{N}$.

### Problem 5.4.3: Greatest Common Divisors and Coprime Divisibility in $\mathbb{N}$

> [!abstract] Problem Statement
> Let $a, b \in \mathbb{N}$ not both be zero.
> 1. Prove that there exists a unique $d \in \mathbb{N}^+$ (denoted $d = \gcd(a, b)$) such that:
>    - $d \mid a$ and $d \mid b$, and
>    - whenever $c \in \mathbb{N}$ satisfies $c \mid a$ and $c \mid b$, we have $c \mid d$.
> 2. Say that $a$ and $b$ are **coprime** if $\gcd(a, b) = 1$. Prove that if $\gcd(a, b) = 1$ and $a \mid b \cdot c$ for some $c \in \mathbb{N}$, then $a \mid c$.

### Problem 5.4.4: The Divisor-Counting Function $\tau(n)$

> [!abstract] Problem Statement
> For each $n \in \mathbb{N}^+$, let $\tau(n)$ denote the number of divisors of $n$ in $\mathbb{N}^+$ (for example, $\tau(1) = 1$ and $\tau(6) = 4$).
> 1. Using the Fundamental Theorem of Arithmetic, prove that if $n \ge 2$ has canonical prime-power factorization $n = p_1^{e_1} p_2^{e_2} \cdots p_r^{e_r}$, then
>    $$
>    \tau(n) = (e_1 + 1)(e_2 + 1) \cdots (e_r + 1).
>    $$
> 2. Deduce that for every $n \in \mathbb{N}^+$, $\tau(n)$ is odd if and only if $n$ is a perfect square (i.e., $n = m^2$ for some $m \in \mathbb{N}^+$).

### Problem 5.4.5: Irrationality of $k$-th Roots

> [!abstract] Problem Statement
> 1. Prove that for every prime number $p$ and every $k \in \mathbb{N}$ with $k \ge 2$, there do not exist $a, b \in \mathbb{N}^+$ such that $a^k = p \cdot b^k$.
> 2. More generally, fix $k \ge 2$ and characterize precisely which $n \in \mathbb{N}^+$ admit a solution $a, b \in \mathbb{N}^+$ to the equation $a^k = n \cdot b^k$. Prove your characterization using the Fundamental Theorem of Arithmetic.

### Problem 5.4.6: Failure of Unique Factorization in Hilbert's Monoid

> [!abstract] Problem Statement
> Define the subset $H := \{4k + 1 \mid k \in \mathbb{N}\} = \{1, 5, 9, 13, 17, 21, \dots\} \subseteq \mathbb{N}$.
> 1. Prove that $1 \in H$ and that $H$ is closed under multiplication (if $a, b \in H$, then $a \cdot b \in H$).
> 2. Call an element $h \in H$ with $h > 1$ an **$H$-irreducible** (or *Hilbert prime*) if whenever $h = a \cdot b$ with $a, b \in H$, either $a = 1$ or $b = 1$. Prove that every element of $H$ greater than $1$ can be factored as a finite product of $H$-irreducibles.
> 3. Prove that $9$, $21$, and $49$ are all $H$-irreducibles, and observe that $441 = 21 \cdot 21 = 9 \cdot 49$ provides two genuinely distinct factorizations of $441$ into $H$-irreducibles.
> 4. Identify explicitly which key lemma from Section 5.4 fails inside $H$, and exhibit a concrete counterexample in $H$ demonstrating its failure.

---

# Skeleton Index

## 5.1 Addition on $\mathbb{N}$ and Its Algebraic Laws

### Defining Addition via Parametric Recursion
- Define addition $+: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ using the Parametric Recursion Theorem (Theorem 4.3.2), specifying the parameter set, base function, step function, and defining recursion clauses.
- Relate the successor operation $S(m)$ to addition by $1$ directly from the definition, and explain why the reverse order $1 + m$ cannot be assumed immediately.

### Algebraic Laws of Addition
- State and prove Associativity of Addition (Theorem 5.1.1).
- State and prove the Left Additive Identity (Lemma 5.1.2) and the Left Successor Law (Lemma 5.1.3), explaining their role in the dependency order.
- State and prove Commutativity of Addition (Theorem 5.1.4).
- State and prove the Additive Cancellation Law (Theorem 5.1.5) for both right and left cancellation, identifying which Peano Axiom enters here.
- State and prove the Predecessor Lemma (Lemma 5.1.6).
- State and prove Positivity and the Absence of Nonzero Additive Inverses (Proposition 5.1.7).
- Summarize the algebraic structure of $(\mathbb{N}, +, 0)$ and explain what property distinguishes it from a group.

### Worked Examples
- **Example (Computing $S(m) = m + 1 = 1 + m$ and Verifying $2 + 2 = 4$):** Using strictly the definitions $1 := S(0)$, $2 := S(1)$, $3 := S(2)$, $4 := S(3)$, clauses (A1)–(A2), and the results of Section 5.1: (1) prove that $S(m) = m + 1 = 1 + m$ for all $m \in \mathbb{N}$; (2) verify that $2 + 2 = 4$ directly from clauses (A1) and (A2) alone, without invoking associativity or commutativity.
- **Example (Why the Choice of Induction Variable Matters):** Suppose you try to prove Associativity of Addition, $(m + n) + k = m + (n + k)$, before establishing Lemma 5.1.3 or Commutativity, by fixing $n, k \in \mathbb{N}$ and inducting on the left variable $m$ instead of the right variable $k$. Identify precisely where the argument stalls, and explain how proving Lemma 5.1.3 first would unblock it.
- Complete Problems 5.1.1–5.1.6 in Section 5.1 Exercises.

## 5.2 Multiplication and Exponentiation on $\mathbb{N}$

### Defining Multiplication and Proving Its Laws
- Define multiplication $\cdot: \mathbb{N} \times \mathbb{N} \to \mathbb{N}$ via the Parametric Recursion Theorem (Theorem 4.3.2).
- Explain why Left Distributivity must be proved before Associativity of Multiplication.
- State and prove Left Distributivity (Theorem 5.2.1).
- State and prove Left Zero Annihilation and the Left Successor Law for multiplication (Lemma 5.2.2).
- State and prove Right Distributivity (Theorem 5.2.3).
- State and prove Commutativity of Multiplication (Theorem 5.2.4) and Associativity of Multiplication (Theorem 5.2.5).
- State and prove the Multiplicative Identity property (Proposition 5.2.6).
- State and prove the Zero-Product Property (Theorem 5.2.7).
- State and prove the Multiplicative Cancellation Law (Theorem 5.2.8) strictly inside $\mathbb{N}$, explaining why it does not follow automatically from the Zero-Product Property without subtraction and why universal quantification of the second variable is required in the inductive hypothesis.

### Exponentiation on $\mathbb{N}$ and the Laws of Exponents
- Define exponentiation $(m, n) \mapsto m^n$ on $\mathbb{N} \times \mathbb{N}$ via Parametric Recursion.
- Discuss the value assigned to $0^0$ under this definition and contrast the discrete algebraic/combinatorial viewpoint with indeterminate limits in calculus.
- State and prove all parts of the Laws of Exponents (Theorem 5.2.9).
- Summarize the complete algebraic structure of $(\mathbb{N}, +, \cdot, 0, 1)$.

### Worked Examples
- **Example (Binomial Expansions Strictly in the Semiring $\mathbb{N}$):** Using only the semiring laws and recursive exponentiation established in Sections 5.1 and 5.2, prove that for all $m, n \in \mathbb{N}$: (1) $(m + n)^2 = m^2 + 2mn + n^2$; (2) $(m + 1)^3 = m^3 + 3m^2 + 3m + 1$.
- **Example (Analyzing the Convention $0^0 = 1$):** Suppose someone asks whether we could define $0^0 = c$ for some $c \in \mathbb{N}$ other than $1$ while keeping $m^0 = 1$ for all $m \neq 0$ and $m^{S(n)} = m^n \cdot m$ for all $m, n \in \mathbb{N}$. (1) Show that if the Law of Exponents $(a^m)^n = a^{m \cdot n}$ is to hold for all $a, m, n \in \mathbb{N}$, then $c$ can only be $0$ or $1$. (2) Show that if we also require the degree-$1$ Binomial Identity $(a + b)^1 = a^1 b^0 + a^0 b^1$ (or polynomial evaluation at $0$) to hold for all $a, b \in \mathbb{N}$, then $c = 1$ is uniquely forced.
- Complete Problems 5.2.1–5.2.6 in Section 5.2 Exercises.

## 5.3 Order on $\mathbb{N}$, Strong Induction, and the Well-Ordering Principle

### Defining the Algebraic Order and Proving Its Properties
- Define the algebraic order relations $\le$ and $<$ on $\mathbb{N}$ in terms of addition.
- State and prove the equivalent characterizations of strict order $<$ (Lemma 5.3.1).
- State and prove Reflexivity, Antisymmetry, Transitivity, the Least Element property, Discreteness, and Trichotomy for $(\mathbb{N}, \le)$ (Theorem 5.3.2).
- State and prove Order Compatibility with addition, multiplication, and exponentiation (Theorem 5.3.3), specifying the exact positivity and base hypotheses required for strict inequalities.

### The Bridge Theorem: Algebraic Order Equals Set-Theoretic Membership
- State and prove the Bridge Theorem (Theorem 5.3.4) connecting the algebraic order relations on $\mathbb{N}$ to set-theoretic membership and inclusion on von Neumann's $\omega$.

### Strong Induction, the Well-Ordering Principle, and Infinite Descent
- State precisely the Principle of Ordinary Induction (IND), the Principle of Strong Induction (SIND), and the Well-Ordering Principle (WOP).
- Explain why Strong Induction requires no separate base-case hypothesis in its formal statement.
- State and prove the logical equivalence of (IND), (SIND), and (WOP) (Theorem 5.3.5).
- State and prove Fermat's Method of Infinite Descent (Corollary 5.3.6).

### Worked Examples
- **Example (Proving $n < 2^n$ for All $n \in \mathbb{N}$):** Prove that $n < 2^n$ for every $n \in \mathbb{N}$, and deduce that the function $n \mapsto 2^n$ is strictly order-preserving on $\mathbb{N}$ (that is, $m < n \implies 2^m < 2^n$).
- **Example (Fermat's Infinite Descent on $a^3 + 2b^3 = 4c^3$):** Prove strictly within $\mathbb{N}$ (using Infinite Descent, without negative numbers or prime factorization) that the only triple $(a, b, c) \in \mathbb{N}^3$ satisfying $a^3 + 2b^3 = 4c^3$ is $(a, b, c) = (0, 0, 0)$.
- Complete Problems 5.3.1–5.3.6 in Section 5.3 Exercises.

## 5.4 Euclidean Division, Primes, and the Fundamental Theorem of Arithmetic

### The Euclidean Division Algorithm and Divisibility
- State and prove both existence and uniqueness in the Euclidean Division Algorithm on $\mathbb{N}$ (Theorem 5.4.1).
- Define divisibility $d \mid n$ on $\mathbb{N}$.
- State and prove the basic properties of divisibility on $\mathbb{N}$ (Proposition 5.4.2), including reflexivity, transitivity, antisymmetry, nonnegative linear combinations, difference closure, and the size bound.

### Primes, Euclid's Theorems, and Unique Factorization
- Define prime numbers and composite numbers in $\mathbb{N}$, and explain why neither $0$ nor $1$ falls into either category.
- State and prove the Existence of a Prime Divisor for every natural number greater than $1$ (Lemma 5.4.3).
- State and prove Euclid's Theorem on the Infinitude of Primes (Theorem 5.4.4) strictly inside $\mathbb{N}$.
- Contrast irreducibility with primality, and state and prove Euclid's Lemma on $\mathbb{N}$ (Lemma 5.4.5) strictly inside $\mathbb{N}$ without negative numbers.
- State and prove the Generalized Euclid's Lemma for finite products (Corollary 5.4.6).
- State and prove both existence and uniqueness in the Fundamental Theorem of Arithmetic (Theorem 5.4.7), and state its canonical prime-power form.
- Explain conceptually how unique prime factorization enables the encoding of arbitrary finite sequences of natural numbers as single natural numbers (previewing Gödel numbering in Chapter 14).

### Worked Examples
- **Example (Repeated Euclidean Division and Base-$b$ Representations):** Explain how repeated application of the Euclidean Division Algorithm (Theorem 5.4.1) decomposes any natural number $n \in \mathbb{N}^+$ into base-$b$ digits for any base $b \ge 2$, and prove that the process always terminates. Apply the method explicitly to write $n = 213$ in base $b = 5$.
- **Example (Why $\sqrt{2}$ Is Not a Ratio of Natural Numbers (via FTA)):** Using the Fundamental Theorem of Arithmetic, prove that there do not exist $a, b \in \mathbb{N}^+$ such that $a^2 = 2b^2$.
- Complete Problems 5.4.1–5.4.6 in Section 5.4 Exercises.
