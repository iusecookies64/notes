# Chapter 4: Constructing the Natural Numbers

In Chapter 3, we assembled the axioms of $\mathsf{ZFC}$ set theory—a remarkably austere foundation whose entire ontology consists of sets built from the empty set $\emptyset$ through a handful of set-formation principles. Up to this point, however, we have not yet constructed a single number. Every working mathematician takes the natural numbers $\mathbb{N} = \{0, 1, 2, \dots\}$ for granted, along with the principle of mathematical induction and the freedom to define sequences recursively. Yet in a rigorous foundational development, we must ask a deeper pair of questions: can we *build* the natural numbers purely from $\emptyset$ and the axioms of set theory, proving the familiar Dedekind–Peano axioms as *theorems* rather than postulating them on faith? And once we have built them, how do we justify recursive definitions—which appear to define a function in terms of itself—without falling into circularity?

This chapter answers both questions completely. Starting from John von Neumann's extraordinarily elegant encoding of each natural number as the set of all smaller natural numbers, we use the Axiom of Infinity and the Axiom Schema of Separation to carve out $\omega = \mathbb{N}$ as the smallest inductive set. From the internal set-theoretic geometry of $\omega$, we prove all five second-order Dedekind–Peano axioms inside $\mathsf{ZF}$ (without even needing the Axiom of Choice or Foundation). We then establish the Recursion Theorem in both its simple and parametric forms, unlocking the rigorous construction of addition, multiplication, and exponentiation in Chapter 5. Finally, we prove Richard Dedekind's Categoricity Theorem, showing that the second-order Peano axioms pin down the natural numbers uniquely up to unique isomorphism—while pausing to note the fateful role of second-order quantification, whose removal in Chapter 12 will shatter categoricity and give rise to non-standard models of arithmetic.

---

# 4.1 Inductive Sets and the von Neumann Construction of $\mathbb{N}$

If you were locked in a room with nothing but the empty set $\emptyset$ and the axioms of $\mathsf{ZF}$ from Chapter 3, how would you manufacture an infinite sequence of distinct mathematical objects to serve as $0, 1, 2, 3, \dots$? You need two ingredients: a starting set to represent $0$, and a set-theoretic operation $S$ that produces a genuinely new "next" set $S(x)$ from any given set $x$, without ever repeating itself. There is only one obvious choice for zero—namely $0 := \emptyset$, the unique set with zero elements. The choice of the successor operation $S(x)$ is far more delicate, and John von Neumann's 1923 insight turned out to be one of the cleanest ideas in modern mathematics.

## The Set-Theoretic Successor and von Neumann's Idea

Suppose we want each natural number $n$ to be a set containing *exactly* $n$ elements—even before we have formally defined cardinality in Chapter 7. We already have $0 = \emptyset$ (zero elements). For $1$, we need a one-element set, and the only object we have so far is $0$, so $1 := \{0\} = \{\emptyset\}$ is forced upon us. Now we have two distinct sets in hand, $0$ and $1$, so to build a two-element set for $2$, why not simply collect both of them together: $2 := \{0, 1\}$? Continuing in this way, we collect all three previous sets to form $3 := \{0, 1, 2\}$, then $4 := \{0, 1, 2, 3\}$, and in general we obtain the next number by adjoining the current number to itself as a new element.

> [!abstract] Definition: Set-Theoretic Successor
> For any set $x$, the **successor** of $x$, denoted $S(x)$, is the set
> $$
> S(x) := x \cup \{x\}.
> $$

Before we celebrate, let us check—with the discipline of Chapter 3—that $S(x)$ actually *exists* as a unique set for every set $x$. Given $x$, the Axiom of Pairing applied to $x$ and $x$ yields the singleton $\{x\} = \{x, x\}$. Applying Pairing a second time to the sets $x$ and $\{x\}$ produces the unordered pair $\{x, \{x\}\}$. Finally, applying the Axiom of Union to $\{x, \{x\}\}$ yields
$$
\bigcup \{x, \{x\}\} = x \cup \{x\} = S(x).
$$
By the Axiom of Extensionality, $S(x)$ is uniquely determined by $x$: an arbitrary set $z$ belongs to $S(x)$ if and only if $z \in x$ or $z = x$.

Let us watch the first few **von Neumann natural numbers** unfold from $\emptyset$:
$$
\begin{aligned}
0 &:= \emptyset, \\
1 &:= S(0) = \emptyset \cup \{\emptyset\} = \{\emptyset\} = \{0\}, \\
2 &:= S(1) = \{0\} \cup \{1\} = \{0, 1\} = \{\emptyset, \{\emptyset\}\}, \\
3 &:= S(2) = \{0, 1\} \cup \{2\} = \{0, 1, 2\} = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}, \\
4 &:= S(3) = \{0, 1, 2\} \cup \{3\} = \{0, 1, 2, 3\}.
\end{aligned}
$$
Pause and appreciate what just happened. In von Neumann's construction, each natural number $n$ literally *is* the set of all natural numbers strictly smaller than $n$:
- $0$ has no elements;
- $1$ consists of $\{0\}$;
- $2$ consists of $\{0, 1\}$;
- $3$ consists of $\{0, 1, 2\}$.

Even more remarkably, the ordinary order relation $m < n$ between natural numbers will turn out to be *nothing other than set membership* $m \in n$, while $m \le n$ will coincide with *set inclusion* $m \subseteq n$! This astonishing economy is not a mere parlor trick: in Chapter 8, the exact same successor operation $S(x) = x \cup \{x\}$ will carry us seamlessly beyond the finite numbers into the transfinite realm of von Neumann ordinals.

> [!figure] Figure Placeholder: Figure 4.1 - Unfolding the von Neumann Natural Numbers via $S(x) = x \cup \{x\}$
> *Animated capsule construction of $0, 1, 2, 3, 4$ showing recursive cloning and wrapping alongside the accumulating membership chain $0 \in 1 \in 2 \in 3 \in 4$ and inclusion chain $0 \subsetneq 1 \subsetneq 2 \subsetneq 3 \subsetneq 4$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch04 - Constructing the Natural Numbers/fig_4_1_von_neumann_successor/fig_4_1_von_neumann_successor.webm`

## Inductive Sets and the Definition of $\omega$

Defining $0, 1, 2, 3, \dots$ one by one only produces individual finite sets; it does not yet collect all of them into a single set $\mathbb{N}$. As we saw in Chapter 3, none of the finitary axioms (Empty Set, Pairing, Union, Power Set, Separation) can ever manufacture an infinite set out of finite ones. That is precisely why we introduced the **Axiom of Infinity**. To state it cleanly, we first isolate the closure property that any candidate set containing all natural numbers must enjoy.

> [!abstract] Definition: Inductive Set
> A set $I$ is called **inductive** if it satisfies the following two conditions:
> 1. $0 \in I$ (that is, $\emptyset \in I$), and
> 2. for every set $x$, if $x \in I$, then $S(x) \in I$.

In the formal language $\mathcal{L}_{\in} = \{\in\}$ of set theory, the Axiom of Infinity from Chapter 3 asserts literally: *there exists an inductive set*. Let us fix one such inductive set and call it $I_0$.

Why can we not simply declare $\mathbb{N} := I_0$? Because the Axiom of Infinity guarantees only that $I_0$ contains $0, 1, 2, \dots$; it does *not* forbid $I_0$ from containing extraneous "junk" elements! For instance, if $I_0$ is inductive and $u$ is some completely unrelated set—say $u = \{\{\emptyset\}\}$—then we can form a larger inductive set containing $u$, $S(u)$, $S(S(u))$, and so on alongside $I_0$. How do we strip away all extraneous elements and isolate *only* those sets forced to belong to every inductive set?

Our intuition immediately suggests taking the intersection of *all* inductive sets. Here, however, we must tread carefully so as not to repeat Russell's mistake from Chapter 3.

> [!warning] Caution: The Collection of All Inductive Sets Is Not a Set
> We cannot form "the set of all inductive sets" and apply the Axiom of Union/Intersection to it naively, because the collection of all inductive sets is a proper class (given any inductive set $I$ and any set $x$, $I \cup \{x, S(x), \dots\}$ would lead to arbitrarily large inductive sets). Instead, we anchor our intersection inside one fixed inductive set $I_0$ using the Axiom Schema of Separation!

Let $I_0$ be an inductive set guaranteed by the Axiom of Infinity. Consider the formula $\varphi(x)$ in $\mathcal{L}_{\in}$ asserting "for every set $I$, if $I$ is inductive, then $x \in I$." Formally, expanding the abbreviations $0 \in I$ and $S(y) \in I$ purely in $\mathcal{L}_{\in}$, $\varphi(x)$ is a legitimate first-order formula. Applying the **Axiom Schema of Separation** to the set $I_0$ and the formula $\varphi(x)$ yields a bona fide set:

> [!abstract] Definition: The Set of Natural Numbers $\omega$
> Let $I_0$ be an inductive set (whose existence is guaranteed by the Axiom of Infinity). We define the set $\omega$ by
> $$
> \omega := \{x \in I_0 \mid \forall I \, (I \text{ is inductive} \implies x \in I)\}.
> $$

At first glance, this definition appears to depend on the particular inductive set $I_0$ we happened to choose. Let us immediately prove that $\omega$ is itself inductive, that it is contained in *every* inductive set, and that it is therefore completely independent of the choice of $I_0$.

> [!theorem] Theorem 4.1.1 (Existence, Inductiveness, and Minimality of $\omega$)
> Let $I_0$ be any inductive set, and let $\omega$ be defined as above. Then:
> 1. $\omega$ is an inductive set.
> 2. For every inductive set $J$, we have $\omega \subseteq J$.
> 3. $\omega$ is the unique smallest inductive set; in particular, the definition of $\omega$ does not depend on the choice of $I_0$.

**Proof:**
We prove each claim directly from the definition of $\omega$.

For (1), we must verify that $0 \in \omega$ and that $x \in \omega$ implies $S(x) \in \omega$. Since $I_0$ is inductive, $0 \in I_0$. Moreover, by definition of inductiveness, $0 \in I$ holds for *every* inductive set $I$. Therefore $0$ satisfies the defining condition of $\omega$, so $0 \in \omega$. Next, suppose $x \in \omega$. Then $x \in I_0$, and $x \in I$ for every inductive set $I$. Because $I_0$ is inductive, $S(x) \in I_0$. Likewise, for any inductive set $I$, we have $x \in I$ and hence $S(x) \in I$. Thus $S(x)$ lies in $I_0$ and belongs to every inductive set $I$, which means $S(x) \in \omega$. Consequently, $\omega$ is inductive.

For (2), let $J$ be an arbitrary inductive set, and let $x \in \omega$. By definition of $\omega$, $x$ belongs to every inductive set $I$. Instantiating $I = J$ yields $x \in J$. Hence $\omega \subseteq J$.

For (3), suppose $I_0'$ is any other inductive set, and let $\omega' := \{x \in I_0' \mid \forall I \, (I \text{ is inductive} \implies x \in I)\}$. By parts (1) and (2) applied to $\omega$, $\omega$ is inductive and $\omega \subseteq \omega'$ (since $\omega'$ is inductive by part (1) applied to $I_0'$). Symmetrically, by part (2) applied to $\omega'$, we have $\omega' \subseteq \omega$. By the Axiom of Extensionality, $\omega = \omega'$. The same argument shows that if $W$ is any inductive set satisfying $W \subseteq J$ for all inductive sets $J$, then $W \subseteq \omega$ and $\omega \subseteq W$, so $W = \omega$. $\blacksquare$

From this point forward, we officially identify the set of natural numbers $\mathbb{N}$ with $\omega$:
$$
\mathbb{N} := \omega.
$$
Throughout the remainder of this textbook, $\mathbb{N}$ and $\omega$ denote the exact same set. We typically write $\omega$ when emphasizing its set-theoretic identity as the smallest inductive set (and later, the smallest infinite ordinal), and $\mathbb{N}$ when treating it as the foundational number system in arithmetic and analysis. Notice that **minimality of $\omega$** already gives us a powerhouse proof technique: whenever we want to prove that every $n \in \omega$ enjoys some property $P(n)$, we form the subset $A := \{n \in \omega \mid P(n)\}$ (by Separation), show that $0 \in A$ and $n \in A \implies S(n) \in A$, and conclude that $A$ is inductive—so $\omega \subseteq A \subseteq \omega$, meaning $A = \omega$! We will formalize this as Peano's Induction Axiom in Section 4.2, and we will use this minimality right now to uncover the remarkable internal architecture of $\omega$.

## Transitivity and Internal Structure of $\omega$

Look again at the first few elements of $\omega$:
- $0 = \emptyset$,
- $1 = \{0\}$,
- $2 = \{0, 1\}$,
- $3 = \{0, 1, 2\}$.

Notice something extraordinary about $3$: its elements are $0, 1, 2$, and *every* element of $3$ is simultaneously a *subset* of $3$ (for example, $2 = \{0, 1\} \in 3$, and indeed $\{0, 1\} \subseteq \{0, 1, 2\} = 3$). In contrast, a random set like $\{\{\emptyset\}\}$ does *not* behave this way: $\{\emptyset\} \in \{\{\emptyset\}\}$, yet $\emptyset \in \{\emptyset\}$ fails to lie in $\{\{\emptyset\}\}$, so $\{\emptyset\} \not\subseteq \{\{\emptyset\}\}$. Sets with this "elements of elements are still elements" property play a starring role throughout set theory.

> [!abstract] Definition: Transitive Set
> A set $A$ is called **transitive** if every element of $A$ is also a subset of $A$; equivalently,
> $$
> \forall x \, \forall y \, \bigl((y \in x \land x \in A) \implies y \in A\bigr).
> $$

Let us verify immediately that the two phrasings in the definition are indeed equivalent. To say that every $x \in A$ satisfies $x \subseteq A$ means $\forall x \, (x \in A \implies \forall y \, (y \in x \implies y \in A))$, which is logically equivalent to $\forall x \, \forall y \, ((y \in x \land x \in A) \implies y \in A)$. Intuitively, a set $A$ is transitive if membership $\in$ does not "leak out" of $A$ when you take one step deeper into any element of $A$.

> [!warning] Caution: Transitive Sets vs. Transitive Relations
> Do not confuse a *transitive set* with a *transitive relation* from Chapter 3! A transitive set $A$ is not a relation at all; rather, the name reflects the fact that membership behaves transitively across its boundary ($y \in x \in A \implies y \in A$). (In Chapter 8, we will see that an ordinal is a transitive set on which the membership relation $\in$ is a strict well-order—in particular, a transitive relation.)

How does the successor operation $S(x) = x \cup \{x\}$ interact with transitivity? Beautifully!

> [!theorem] Lemma 4.1.2 (Successor Preserves Transitivity)
> If $x$ is a transitive set, then $S(x) = x \cup \{x\}$ is also a transitive set.

**Proof:**
Assume $x$ is transitive, and let $u \in S(x) = x \cup \{x\}$. We must prove that $u \subseteq S(x)$. There are two cases:
- **Case 1:** $u \in x$. Since $x$ is transitive, $u \subseteq x$. Because $x \subseteq x \cup \{x\} = S(x)$, it follows that $u \subseteq S(x)$.
- **Case 2:** $u = x$. Then $u = x \subseteq x \cup \{x\} = S(x)$ holds immediately.

In either case $u \subseteq S(x)$, so $S(x)$ is transitive. $\blacksquare$

Armed with Lemma 4.1.2 and the minimality of $\omega$, we can now establish the three cornerstone structural properties of the von Neumann natural numbers. Pay special attention to Part (3): even though the Axiom of Foundation from Chapter 3 forbids $x \in x$ for *every* set $x$, we will prove $n \notin n$ for all $n \in \omega$ **without invoking Foundation at all**!

> [!theorem] Theorem 4.1.3 (Fundamental Structural Properties of $\omega$)
> The set $\omega$ satisfies the following three properties:
> 1. Every $n \in \omega$ is a transitive set.
> 2. $\omega$ itself is a transitive set (that is, every element of a natural number is a natural number).
> 3. For every $n \in \omega$, we have $n \notin n$. Consequently, there do not exist $m, n \in \omega$ such that both $m \in n$ and $n \in m$.

**Proof:**
We prove each statement by constructing an inductive subset of $\omega$ (via Separation) and applying Theorem 4.1.1(2).

**Proof of (1):** Define $A := \{n \in \omega \mid n \text{ is transitive}\}$. Clearly $A \subseteq \omega$. First, $0 = \emptyset$ is vacuously transitive: there is no $x \in \emptyset$, so the implication $x \in \emptyset \implies x \subseteq \emptyset$ holds automatically. Hence $0 \in A$. Next, suppose $n \in A$. Then $n \in \omega$ and $n$ is transitive. Since $\omega$ is inductive, $S(n) \in \omega$; and by Lemma 4.1.2, $S(n)$ is transitive. Thus $S(n) \in A$. Therefore $A$ is an inductive set, so $\omega \subseteq A$ by Theorem 4.1.1(2), giving $A = \omega$.

**Proof of (2):** Define $B := \{n \in \omega \mid n \subseteq \omega\}$. We must show $B = \omega$ (since $\omega$ is transitive precisely when every $n \in \omega$ satisfies $n \subseteq \omega$). Clearly $0 = \emptyset \subseteq \omega$, so $0 \in B$. Now suppose $n \in B$, meaning $n \in \omega$ and $n \subseteq \omega$. Consider any $u \in S(n) = n \cup \{n\}$. If $u \in n$, then $u \in \omega$ because $n \subseteq \omega$; if $u = n$, then $u \in \omega$ because $n \in \omega$. Thus $S(n) \subseteq \omega$. Since $S(n) \in \omega$ as well, we have $S(n) \in B$. Therefore $B$ is an inductive set, so $B = \omega$.

**Proof of (3):** Define $C := \{n \in \omega \mid n \notin n\}$. Since $0 = \emptyset$ has no elements, $0 \notin 0$, so $0 \in C$. Now suppose $n \in C$, which means $n \in \omega$ and $n \notin n$. We aim to show $S(n) \notin S(n)$. Assume for the sake of contradiction that $S(n) \in S(n) = n \cup \{n\}$. There are two possibilities:
- **Case 1:** $S(n) = n$. Since $n \in \{n\} \subseteq n \cup \{n\} = S(n)$, this implies $n \in n$, contradicting $n \in C$.
- **Case 2:** $S(n) \in n$. By Part (1), $n$ is a transitive set, so $S(n) \in n$ implies $S(n) \subseteq n$. Since $n \in S(n)$, this again yields $n \in n$, contradicting $n \in C$.

Both cases lead to a contradiction, so $S(n) \notin S(n)$, and hence $S(n) \in C$. Thus $C$ is an inductive subset of $\omega$, whence $C = \omega$.

Finally, suppose toward a contradiction that $m, n \in \omega$ satisfy $m \in n$ and $n \in m$. Since $m \in \omega$ is transitive by Part (1), $n \in m$ implies $n \subseteq m$. Combined with $m \in n$, this gives $m \in m$, contradicting $m \notin m$. $\blacksquare$

> [!note] Theoretical Remark: Independence from Foundation and Choice
> Take stock of the axioms we have actually used so far: Extensionality, Empty Set, Pairing, Union, Separation, and Infinity. Notice that neither the Axiom of Foundation, nor Replacement, nor the Axiom of Choice was invoked anywhere in Theorem 4.1.1 or Theorem 4.1.3! Although Foundation immediately yields $x \notin x$ for *every* set $x$ (by applying Foundation to the singleton $\{x\}$), proving $n \notin n$ directly from inductiveness shows that the entire foundational theory of the natural numbers rests on a lean core of Zermelo set theory.

Let us reinforce these ideas with two concrete worked examples.

> [!example] Example: Computing $S(S(\emptyset))$ and $S(S(S(\emptyset)))$ and Verifying Transitivity
> Compute $2 = S(S(\emptyset))$ and $3 = S(S(S(\emptyset)))$ explicitly in terms of $\emptyset$, list all elements of $3$, and verify directly from the definition (without citing Theorem 4.1.3) that $3$ is a transitive set.

**Solution:**
Starting from $0 = \emptyset$, we apply the definition $S(x) = x \cup \{x\}$ step by step:
$$
\begin{aligned}
1 = S(\emptyset) &= \emptyset \cup \{\emptyset\} = \{\emptyset\}, \\
2 = S(S(\emptyset)) &= \{\emptyset\} \cup \{\{\emptyset\}\} = \{\emptyset, \{\emptyset\}\}, \\
3 = S(S(S(\emptyset))) &= \{\emptyset, \{\emptyset\}\} \cup \{\{\emptyset, \{\emptyset\}\}\} \\
&= \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}.
\end{aligned}
$$
Thus $3$ has three elements:
1. $x_0 = \emptyset = 0$,
2. $x_1 = \{\emptyset\} = 1$,
3. $x_2 = \{\emptyset, \{\emptyset\}\} = 2$.

To verify directly that $3$ is transitive, we check that $x \subseteq 3$ for each of the three elements $x \in 3$:
- For $x_0 = \emptyset$: every element of $\emptyset$ belongs to $3$ vacuously, so $x_0 \subseteq 3$.
- For $x_1 = \{\emptyset\}$: its sole element is $\emptyset$, which equals $x_0 \in 3$, so $x_1 \subseteq 3$.
- For $x_2 = \{\emptyset, \{\emptyset\}\}$: its elements are $\emptyset = x_0 \in 3$ and $\{\emptyset\} = x_1 \in 3$, so $x_2 \subseteq 3$.

Since every element of $3$ is a subset of $3$, the set $3$ is transitive. Notice how cleanly the chain $0 \in 1 \in 2 \in 3$ mirrors the strict chain of inclusions $0 \subsetneq 1 \subsetneq 2 \subsetneq 3$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 4.2 - Transitive Set ($3 = \{0, 1, 2\}$) vs. Non-Transitive Set ($\{\{\emptyset\}\}$)
> *Side-by-side Euler and membership diagram contrasting $3 = \{0, 1, 2\}$, whose every member is enclosed as a subset, with $\{\{\emptyset\}\}$, where $\emptyset \in \{\emptyset\} \in \{\{\emptyset\}\}$ crosses the outer boundary since $\emptyset \notin \{\{\emptyset\}\}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch04 - Constructing the Natural Numbers/fig_4_2_transitive_vs_nontransitive/fig_4_2_transitive_vs_nontransitive.webp`

Our second worked example demonstrates how the minimality of $\omega$ proves a crucial arithmetic fact in just a few lines—and reveals a charming quirk of inductive proofs.

> [!example] Example: Every Nonzero Natural Number Is a Successor
> Using only the minimality of $\omega$ (Theorem 4.1.1), prove that for every $n \in \omega$, either $n = 0$ or there exists $m \in \omega$ such that $n = S(m)$.

**Solution:**
Apply the Axiom Schema of Separation to $\omega$ to define the subset
$$
P := \{n \in \omega \mid n = 0 \lor \exists m \in \omega \, (n = S(m))\}.
$$
We show that $P$ is an inductive set.
- **Base case:** Since $0 \in \omega$ and the disjunct $0 = 0$ holds, we immediately have $0 \in P$.
- **Inductive step:** Suppose $n \in P$. Because $P \subseteq \omega$, we know $n \in \omega$, and because $\omega$ is inductive, we also have $S(n) \in \omega$. Now we ask: does $S(n)$ belong to $P$? Yes! Taking $m := n \in \omega$ directly witnesses the existential clause $\exists m \in \omega \, (S(n) = S(m))$. Hence $S(n) \in P$.

Therefore $P$ is an inductive subset of $\omega$. By Theorem 4.1.1(2), $\omega \subseteq P$, so $P = \omega$. This means every $n \in \omega$ is either $0$ or of the form $S(m)$ for some $m \in \omega$.

Pause for a moment and notice something remarkable about that inductive step: we did not even need to use the content of the hypothesis $n \in P$—only the fact that $n \in \omega$! Such proofs are sometimes called *degenerate inductions*, yet they remain indispensable: without the minimality of $\omega$, there would be no way to rule out stray elements in $I_0$ that are neither $0$ nor successors of elements of $\omega$. $\blacksquare$

## 4.1 Exercises

### Problem 4.1.1: Characterizations and Closure Properties of Transitive Sets

> [!abstract] Problem Statement
> Prove that for any set $x$, the following three conditions are equivalent:
> 1. $x$ is a transitive set;
> 2. $\bigcup x \subseteq x$;
> 3. $x \subseteq \mathcal{P}(x)$.
>
> Furthermore, prove that if $\mathcal{F}$ is any nonempty family of transitive sets, then both $\bigcup \mathcal{F}$ and $\bigcap \mathcal{F}$ are transitive sets, and prove that $\mathcal{P}(x)$ is a transitive set whenever $x$ is transitive.

### Problem 4.1.2: Membership Versus Inclusion on $\omega$

> [!abstract] Problem Statement
> Prove directly from Theorem 4.1.1 and Theorem 4.1.3 (without assuming trichotomy or arithmetic operations) that for all $m, n \in \omega$,
> $$
> m \subseteq n \iff (m \in n \lor m = n).
> $$

### Problem 4.1.3: Zermelo's Alternative Natural Numbers

> [!abstract] Problem Statement
> In Ernst Zermelo's 1908 axiomatization of set theory, the successor operation was defined by $S_Z(x) := \{x\}$ rather than $S(x) = x \cup \{x\}$. Suppose $J_0$ is a set satisfying $\emptyset \in J_0$ and $\forall x \, (x \in J_0 \implies S_Z(x) \in J_0)$, and define $\omega_Z := \{x \in J_0 \mid \forall J \, ((\emptyset \in J \land \forall y \in J \, (S_Z(y) \in J)) \implies x \in J)\}$.
> 1. Write out the first four elements $0_Z := \emptyset$, $1_Z := S_Z(0_Z)$, $2_Z := S_Z(1_Z)$, and $3_Z := S_Z(2_Z)$ explicitly in terms of $\emptyset$.
> 2. Determine precisely which elements of $\omega_Z$ are transitive sets, and prove your answer rigorously using the minimality of $\omega_Z$.
> 3. Determine whether $\omega_Z$ itself is a transitive set, and prove your answer.
> 4. Compare $\bigcup S_Z(x)$ with $\bigcup S(x)$ for an arbitrary set $x$: for which sets $x$ does $\bigcup S_Z(x) = x$ hold, and for which sets $x$ does $\bigcup S(x) = x$ hold?

### Problem 4.1.4: Trichotomy of Membership on $\omega$

> [!abstract] Problem Statement
> Prove, using only the results of Section 4.1, that for all $m, n \in \omega$, *exactly one* of the following three relations holds:
> $$
> m \in n, \qquad m = n, \qquad \text{or} \qquad n \in m.
> $$
> (Remember to prove both that *at least one* of the three holds and that *at most one* holds.)

### Problem 4.1.5: Transitive Proper Subsets of $\omega$

> [!abstract] Problem Statement
> Prove that if $X \subseteq \omega$ is a transitive set and $X \neq \omega$, then $X \in \omega$. (In other words, the transitive subsets of $\omega$ are precisely the elements of $\omega$ together with $\omega$ itself.)

### Problem 4.1.6: $\omega$ Is a Limit Set

> [!abstract] Problem Statement
> Prove both of the following statements inside $\mathsf{ZF}$ without using the Axiom of Foundation:
> 1. $\bigcup \omega = \omega$.
> 2. There is no set $x$ whatsoever (whether $x \in \omega$ or $x \notin \omega$) such that $\omega = S(x)$.

---

# 4.2 The Peano Axioms and Mathematical Induction

In Section 4.1, we constructed a concrete set $\omega$ from $\emptyset$ together with a distinguished element $0$ and a successor operation $S$. Stepping back from this particular encoding, we can ask a classic structural question first formulated by Richard Dedekind (1888) and Giuseppe Peano (1889): what abstract axioms capture the *essential behavior* of the counting numbers—the endless, unbranching, loop-free chain starting at zero—completely independent of how individual numbers are represented as sets?

## The Dedekind–Peano Axioms

To state the axioms abstractly, we consider any triple $(P, e, \sigma)$ consisting of a set $P$, a chosen starting element $e$, and a successor map $\sigma$.

> [!abstract] Definition: Peano System (Dedekind–Peano Axioms)
> A **Peano system** (or **model of the second-order Peano axioms**) is a triple $(P, e, \sigma)$ satisfying the following five axioms:
> - **(P1)** $e \in P$.
> - **(P2)** $\sigma: P \to P$ is a function.
> - **(P3)** $\forall n \in P \, (\sigma(n) \neq e)$.
> - **(P4)** $\sigma$ is injective: $\forall m, n \in P \, (\sigma(m) = \sigma(n) \implies m = n)$.
> - **(P5) Principle of Mathematical Induction:** For every subset $A \subseteq P$, if $e \in A$ and $\forall n \in P \, (n \in A \implies \sigma(n) \in A)$, then $A = P$.

Let us picture what each axiom accomplishes geometrically by imagining the elements of $P$ as vertices and drawing a directed arrow $x \to \sigma(x)$ from each vertex to its successor. Axioms **(P1)** and **(P2)** declare that there is a distinguished starting vertex $e$ and that every vertex has exactly one outgoing arrow. Axiom **(P3)** forbids any arrow from landing back on $e$, ensuring that the chain genuinely *starts* at $e$ rather than looping back into a circle. Axiom **(P4)** forbids two distinct arrows from merging into the same vertex; together with (P3), this prevents the chain starting at $e$ from ever doubling back into a finite "lasso" (or $\rho$-shape) that cycles endlessly among finitely many vertices.

Wait—are (P1)–(P4) enough? Not quite! Imagine taking our infinite chain $e \to \sigma(e) \to \sigma(\sigma(e)) \to \dots$ and tossing in a completely separate, disconnected chain (or an isolated infinite cycle) floating beside it. Every axiom from (P1) to (P4) would still hold! Axiom **(P5)** is the razor that slices off all disconnected components: it guarantees that *every* element of $P$ is reached from $e$ by applying $\sigma$, leaving nothing outside the single chain generated by $e$.

## Verification of the Peano Axioms for $(\omega, 0, S|_{\omega})$

Before we check (P1)–(P5) for our von Neumann natural numbers, let us be completely fastidious about **(P2)**. Earlier we defined $S(x) = x \cup \{x\}$ as a set-theoretic operation on *any* set $x$. To view it as a *function* $\sigma: \omega \to \omega$ in the sense of Chapter 3—that is, as a set of Kuratowski ordered pairs in $\omega \times \omega$—we use Separation on $\omega \times \omega$ to define
$$
S|_{\omega} := \{(n, m) \in \omega \times \omega \mid m = S(n)\}.
$$
Is $S|_{\omega}$ genuinely a function from $\omega$ to $\omega$? Let $n \in \omega$. Since $\omega$ is inductive (Theorem 4.1.1(1)), $S(n) \in \omega$, so the pair $(n, S(n))$ belongs to $\omega \times \omega$ and therefore to $S|_{\omega}$. Moreover, if $(n, m) \in S|_{\omega}$ and $(n, m') \in S|_{\omega}$, then $m = S(n) = m'$. Thus for every $n \in \omega$ there exists a unique $m \in \omega$ with $(n, m) \in S|_{\omega}$, confirming that $S|_{\omega}: \omega \to \omega$ is a well-defined function.

Now comes the central payoff of Section 4.1: Peano's axioms are not arbitrary postulates; they are *theorems* of $\mathsf{ZF}$!

> [!theorem] Theorem 4.2.1 (The von Neumann System Satisfies the Peano Axioms)
> The triple $(\omega, 0, S|_{\omega})$ is a Peano system—that is, it satisfies (P1)–(P5).

**Proof:**
We verify each of the five axioms in order.

- **(P1):** By Theorem 4.1.1(1), $\omega$ is an inductive set, so $0 = \emptyset \in \omega$.
- **(P2):** As verified immediately above, $S|_{\omega}: \omega \to \omega$ is a function.
- **(P3):** Let $n \in \omega$. Because $n \in \{n\} \subseteq n \cup \{n\} = S(n)$, the set $S(n)$ contains at least one element (namely $n$). On the other hand, $0 = \emptyset$ has no elements. By the Axiom of Extensionality, $S(n) \neq 0$.
- **(P4):** Let $m, n \in \omega$, and suppose that $S(m) = S(n)$, which means $m \cup \{m\} = n \cup \{n\}$. We prove $m = n$ by contradiction. Suppose $m \neq n$. Since $m \in m \cup \{m\} = n \cup \{n\}$ and $m \neq n$, we must have $m \in n$. By exact symmetry, since $n \in n \cup \{n\} = m \cup \{m\}$ and $n \neq m$, we must have $n \in m$. However, by Theorem 4.1.3(1), $m$ is a transitive set, so $n \in m$ implies $n \subseteq m$. Combined with $m \in n$, this yields $m \in m$, contradicting Theorem 4.1.3(3)! Therefore $m = n$, proving that $S|_{\omega}$ is injective.
- **(P5):** Let $A \subseteq \omega$ be any subset such that $0 \in A$ and $\forall n \in \omega \, (n \in A \implies S(n) \in A)$. To show that $A$ is an inductive set, let $x$ be any set with $x \in A$. Because $A \subseteq \omega$, we have $x \in \omega$, and therefore $S(x) \in A$ by hypothesis. Together with $0 \in A$, this proves that $A$ is inductive. By Theorem 4.1.1(2) (minimality of $\omega$), we obtain $\omega \subseteq A$. Combining $\omega \subseteq A$ with our assumption $A \subseteq \omega$, the Axiom of Extensionality gives $A = \omega$. $\blacksquare$

Pause for a moment to admire a second, even sleeker proof of **(P4)** that uses *only* transitivity—not even $n \notin n$! Let us record it as a proposition because the identity $\bigcup S(n) = n$ is extraordinarily handy in its own right.

> [!theorem] Proposition 4.2.2 (Recovering $n$ via Union and an Alternative Proof of (P4))
> For every transitive set $x$, we have $\bigcup S(x) = x$. In particular, for every $n \in \omega$,
> $$
> \bigcup S(n) = n,
> $$
> from which the injectivity of $S|_{\omega}$ follows immediately.

**Proof:**
Let $x$ be any transitive set. For any set $z$, the definition of union gives
$$
\begin{aligned}
z \in \bigcup S(x) &\iff z \in \bigcup (x \cup \{x\}) \\
&\iff \exists y \, \bigl(y \in x \cup \{x\} \land z \in y\bigr) \\
&\iff \bigl(\exists y \in x \, (z \in y)\bigr) \lor (z \in x).
\end{aligned}
$$
If $z \in x$, then the second disjunct holds, so $z \in \bigcup S(x)$. Conversely, if $z \in \bigcup S(x)$, then either $z \in x$ directly, or there exists $y \in x$ with $z \in y$—in which case transitivity of $x$ gives $z \in x$. Thus $z \in \bigcup S(x) \iff z \in x$, so $\bigcup S(x) = x$ by Extensionality.

Since every $n \in \omega$ is transitive by Theorem 4.1.3(1), we have $\bigcup S(n) = n$ for all $n \in \omega$. Consequently, if $m, n \in \omega$ satisfy $S(m) = S(n)$, taking the union of both sides immediately yields
$$
m = \bigcup S(m) = \bigcup S(n) = n.
$$
Hence $S|_{\omega}$ is injective. $\blacksquare$

What a striking contrast! The first proof of (P4) uses transitivity together with $n \notin n$ via a direct contradiction; the second proof simply observes that the union operator $\bigcup$ acts as a literal *left inverse* to $S$ on transitive sets, instantaneously peeling off the outermost layer of $S(n) = n \cup \{n\}$ to hand back $n$.

## Mathematical Induction in Practice and Its Second-Order Nature

In everyday mathematics, we apply Axiom **(P5)** whenever we prove a universal statement $\forall n \in \mathbb{N} \, \psi(n)$ by **mathematical induction**. Formally, given a property $\psi(n)$ expressible in $\mathcal{L}_{\in}$ (possibly with set parameters), we invoke the Axiom Schema of Separation to form the truth set
$$
A := \{n \in \omega \mid \psi(n)\} \subseteq \omega.
$$
We then execute two verifications:
1. **Base case:** prove $\psi(0)$, establishing $0 \in A$;
2. **Inductive step:** assume the **inductive hypothesis** $\psi(n)$ for an arbitrary $n \in \omega$ (that is, $n \in A$), and deduce $\psi(S(n))$ (that is, $S(n) \in A$).

Axiom **(P5)** then concludes $A = \omega$, meaning $\forall n \in \omega \, \psi(n)$.

Yet there is a deep logical subtlety hidden inside **(P5)** that deserves your fullest attention right now, because it will drive the dramatic plot twist of Section 4.4 and Chapter 12. Look carefully at the quantifier at the beginning of **(P5)**:
$$
\forall A \subseteq P \, \Bigl(\bigl(e \in A \land \forall n \in P \, (n \in A \implies \sigma(n) \in A)\bigr) \implies A = P\Bigr).
$$
This axiom does *not* merely quantify over elements $n \in P$, nor does it apply only to subsets $A \subseteq P$ definable by some first-order formula of arithmetic. It quantifies universally over **every subset** $A \subseteq P$—that is, over the entire power set $\mathcal{P}(P)$! In the terminology of mathematical logic, **(P5)** is a **second-order axiom**. Inside $\mathsf{ZF}$ set theory, quantifying over all subsets $A \subseteq P$ is completely natural because $\mathcal{P}(P)$ is itself a set. However, when we study formal first-order Peano Arithmetic ($\mathsf{PA}$) in Chapter 12—working strictly in the first-order language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$ without a set-theoretic background—we can no longer quantify over arbitrary subsets of the domain. Instead, we must replace the single second-order axiom **(P5)** by an infinite first-order *axiom schema* asserting induction only for subsets definable by first-order $\mathcal{L}_A$-formulas. As we shall discover, that seemingly modest restriction changes the mathematical landscape completely.

Let us conclude this section with two worked examples illustrating the deductive power and logical independence of the Peano axioms.

> [!example] Example: Proving $\sigma(n) \neq n$ Purely from the Peano Axioms
> Let $(P, e, \sigma)$ be an arbitrary Peano system. Using *only* the five Peano axioms (P1)–(P5) (and without assuming any set-theoretic representation such as $\omega$), prove that $\sigma(n) \neq n$ for every $n \in P$.

**Solution:**
Define the subset
$$
A := \{n \in P \mid \sigma(n) \neq n\} \subseteq P.
$$
We verify the hypotheses of **(P5)** to show $A = P$.
- **Base case ($e \in A$):** Instantiating $n = e$ in **(P3)** gives $\sigma(e) \neq e$. Thus $e \in A$.
- **Inductive step ($n \in A \implies \sigma(n) \in A$):** Let $n \in P$ and assume $n \in A$, so that $\sigma(n) \neq n$. We want to prove $\sigma(\sigma(n)) \neq \sigma(n)$. Suppose toward a contradiction that $\sigma(\sigma(n)) = \sigma(n)$. Applying **(P4)** (injectivity of $\sigma$) to the elements $\sigma(n)$ and $n$ immediately forces $\sigma(n) = n$, contradicting our inductive hypothesis! Therefore $\sigma(\sigma(n)) \neq \sigma(n)$, which means $\sigma(n) \in A$.

By **(P5)**, we conclude $A = P$; that is, $\sigma(n) \neq n$ for all $n \in P$. Notice how cleanly each axiom did its job: (P3) anchored the base case, (P4) powered the inductive step, and (P5) propagated the property across all of $P$. $\blacksquare$

Are any of the Peano axioms (P3), (P4), or (P5) redundant? Could one of them be proved from the remaining four? The classic way in logic to prove that an axiom is *independent* of the others is to build a concrete structure (a **countermodel**) satisfying the other four axioms while violating the axiom in question.

> [!example] Example: Independence of (P3), (P4), and (P5)
> Construct three explicit triples $(P, e, \sigma)$—built purely from sets already available in Chapter 3 and Section 4.1—demonstrating that:
> 1. **(P3)** does not follow from (P1), (P2), (P4), (P5);
> 2. **(P4)** does not follow from (P1), (P2), (P3), (P5);
> 3. **(P5)** does not follow from (P1), (P2), (P3), (P4).

**Solution:**
We build and verify each countermodel in turn.

1. **Violating only (P3) (a $2$-cycle):** Let $P_1 := \{0, 1\} = 2$, $e_1 := 0$, and define $\sigma_1: P_1 \to P_1$ by $\sigma_1(0) := 1$ and $\sigma_1(1) := 0$.
   - **(P1) and (P2):** Clearly $0 \in P_1$ and $\sigma_1: P_1 \to P_1$ is a function.
   - **(P4):** Since $\sigma_1(0) = 1 \neq 0 = \sigma_1(1)$, distinct inputs give distinct outputs, so $\sigma_1$ is injective.
   - **(P5):** Suppose $A \subseteq \{0, 1\}$ satisfies $0 \in A$ and $\forall n \in P_1 \, (n \in A \implies \sigma_1(n) \in A)$. From $0 \in A$ we get $1 = \sigma_1(0) \in A$, so $A = \{0, 1\} = P_1$.
   - **Failure of (P3):** $\sigma_1(1) = 0 = e_1$, violating (P3).

2. **Violating only (P4) (a tail collapsing to a fixed point):** Let $P_2 := \{0, 1\} = 2$, $e_2 := 0$, and define $\sigma_2: P_2 \to P_2$ by $\sigma_2(0) := 1$ and $\sigma_2(1) := 1$.
   - **(P1) and (P2):** Clearly $0 \in P_2$ and $\sigma_2: P_2 \to P_2$ is a function.
   - **(P3):** The only value taken by $\sigma_2$ is $1$, and $1 \neq 0 = e_2$, so $\sigma_2(n) \neq e_2$ for all $n \in P_2$.
   - **(P5):** If $A \subseteq \{0, 1\}$ satisfies $0 \in A$ and closure under $\sigma_2$, then $0 \in A$ implies $1 = \sigma_2(0) \in A$, so $A = \{0, 1\} = P_2$.
   - **Failure of (P4):** $\sigma_2(0) = 1 = \sigma_2(1)$ even though $0 \neq 1$, violating injectivity.

3. **Violating only (P5) (two disjoint copies of $\omega$):** Let $P_3 := \omega \times \{0, 1\}$, $e_3 := (0, 0)$, and define $\sigma_3: P_3 \to P_3$ by
   $$
   \sigma_3(n, i) := (S(n), i) \quad \text{for all } n \in \omega \text{ and } i \in \{0, 1\}.
   $$
   - **(P1) and (P2):** Since $0 \in \omega$ and $0 \in \{0, 1\}$, we have $e_3 = (0, 0) \in P_3$. Since $S|_{\omega}: \omega \to \omega$ is a function, $\sigma_3: P_3 \to P_3$ is a well-defined function.
   - **(P3):** For any $(n, i) \in P_3$, Theorem 4.2.1 tells us $S(n) \neq 0$. By the fundamental property of Kuratowski ordered pairs from Chapter 3, $(S(n), i) \neq (0, 0)$, so $\sigma_3(n, i) \neq e_3$.
   - **(P4):** Suppose $\sigma_3(m, i) = \sigma_3(n, j)$, i.e., $(S(m), i) = (S(n), j)$. Then $S(m) = S(n)$ and $i = j$. By (P4) for $\omega$ (Theorem 4.2.1), $S(m) = S(n)$ forces $m = n$, hence $(m, i) = (n, j)$. Thus $\sigma_3$ is injective.
   - **Failure of (P5):** Consider the subset $A := \omega \times \{0\} \subseteq P_3$. We have $e_3 = (0, 0) \in A$, and if $(n, 0) \in A$, then $\sigma_3(n, 0) = (S(n), 0) \in A$. Yet $(0, 1) \in P_3 \setminus A$, so $A \neq P_3$, violating (P5).

Each of (P3), (P4), and (P5) is therefore logically independent of the other four Peano axioms. $\blacksquare$

> [!figure] Figure Placeholder: Figure 4.3 - Directed-Graph Anatomy of the Peano Axioms and Independence Countermodels
> *Four-panel comparison contrasting the standard Peano system $(\omega, 0, S|_{\omega})$ against finite and disconnected countermodels isolating the exact structural failures of (P3), (P4), and (P5).*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch04 - Constructing the Natural Numbers/fig_4_3_peano_axioms_countermodels/fig_4_3_peano_axioms_countermodels.webp`

## 4.2 Exercises

### Problem 4.2.1: Existence and Uniqueness of Predecessors

> [!abstract] Problem Statement
> Let $(P, e, \sigma)$ be a Peano system. Using *only* the Peano axioms (P1)–(P5), prove that for every $n \in P$ with $n \neq e$, there exists a *unique* $m \in P$ such that $\sigma(m) = n$. Identify precisely which of the five axioms are used to establish *existence* and which to establish *uniqueness*, and give an explicit counterexample showing that existence of predecessors can fail if (P5) is omitted while (P1)–(P4) are retained.

### Problem 4.2.2: Ruling Out Two-Cycles and Three-Cycles

> [!abstract] Problem Statement
> Let $(P, e, \sigma)$ be a Peano system.
> 1. Prove directly from (P1)–(P5) that for every $n \in P$,
>    $$
>    \sigma(\sigma(n)) \neq n \quad \text{and} \quad \sigma(\sigma(\sigma(n))) \neq n.
>    $$
> 2. Show by constructing explicit countermodels that the statement $\forall n \in P \, (\sigma(\sigma(n)) \neq n)$ fails to follow if *either* (P3) is omitted (retaining (P1), (P2), (P4), (P5)) *or* (P4) is omitted (retaining (P1), (P2), (P3), (P5)).

### Problem 4.2.3: Surjectivity When Zero Is a Successor

> [!abstract] Problem Statement
> Suppose a triple $(P, e, \sigma)$ satisfies (P1), (P2), and (P5), and suppose that (P3) *fails*—that is, there exists some $a \in P$ such that $\sigma(a) = e$. Prove that $\sigma: P \to P$ must be surjective (note that you should *not* assume (P4)). Deduce that if (P4) also holds, then $\sigma$ is a bijection from $P$ onto $P$.

### Problem 4.2.4: Backward-Closed Subsets of $\omega$

> [!abstract] Problem Statement
> Let $(P, e, \sigma)$ be a Peano system, and suppose a subset $X \subseteq P$ satisfies $e \in X$ and the *backward* closure property
> $$
> \forall n \in P \, \bigl(\sigma(n) \in X \implies n \in X\bigr).
> $$
> 1. Show by an explicit counterexample in $(\omega, 0, S|_{\omega})$ that $X$ need not equal $P$.
> 2. Characterize *all* subsets $X \subseteq \omega$ satisfying $0 \in X$ and $\forall n \in \omega \, (S(n) \in X \implies n \in X)$, and prove your characterization rigorously. (You may use the exercises from Section 4.1 if helpful.)

### Problem 4.2.5: Shifted Induction Starting at $k$

> [!abstract] Problem Statement
> Let $k \in \omega$ be a fixed natural number, and suppose a subset $A \subseteq \omega$ satisfies
> $$
> k \in A \quad \text{and} \quad \forall n \in \omega \, \bigl(n \in A \implies S(n) \in A\bigr).
> $$
> Prove, using only the results of Sections 4.1–4.2 (without assuming addition or order axioms beyond set inclusion), that
> $$
> \{n \in \omega \mid k \subseteq n\} \subseteq A.
> $$

### Problem 4.2.6: Strong (Complete) Induction on $\omega$

> [!abstract] Problem Statement
> Prove the **Principle of Strong Induction** on $\omega$: for every subset $A \subseteq \omega$, if
> $$
> \forall n \in \omega \, \bigl(n \subseteq A \implies n \in A\bigr),
> $$
> then $A = \omega$. Explain clearly why no separate base case "$0 \in A$" needs to be assumed in this formulation.

---

# 4.3 The Recursion Theorem

Every student of mathematics has seen—and happily used—recursive definitions such as
$$
f(0) = 1, \qquad f(S(n)) = S(n) \cdot f(n)
$$
for the factorial function, or "$a_0 = 2$ and $a_{S(n)} = a_n^2 + 1$" for a sequence of real numbers. Intuitively, these two lines tell us how to compute $f(n)$ step by step: start at $0$, apply the rule once to find $f(1)$, apply it again to find $f(2)$, and keep marching upward forever.

Stop and ask yourself a sharp foundational question: **why is such a recipe a legitimate definition of a function in $\mathsf{ZF}$ set theory?** Recall from Chapter 3 that a function $f: \omega \to A$ is not an informal computational procedure—it is a *set* of ordered pairs $f \subseteq \omega \times A$ satisfying the single-valuedness condition $\forall n \in \omega \, \exists! x \in A \, ((n, x) \in f)$. Writing down the pair of equations
$$
f(0) = a \qquad \text{and} \qquad f(S(n)) = g(f(n))
$$
does *not* explicitly construct $f$ via Separation or Replacement; the symbol $f$ appears on both sides of the second equation! Rather than defining a set, those equations merely state a *wish list* of properties that we hope some function satisfies. To place recursive definitions on solid ground—before we use them in Chapter 5 to define addition, multiplication, and exponentiation—we must **prove** that a set-theoretic function $f$ satisfying these equations both *exists* and is *unique*.

Notice also the crucial distinction between **induction** and **recursion**: mathematical induction (Axiom (P5)) lets us *prove* a property of a function or object that already exists, whereas recursion *constructs* a brand-new function from scratch. As we will see in our first worked example below, induction alone without (P3) and (P4) is *not* sufficient to justify recursion!

## The Simple Recursion Theorem

Remarkably, the simplest and cleanest proof of the Recursion Theorem uses *only* the five Peano axioms (P1)–(P5) together with Power Set and Separation. Proving it directly for an arbitrary Peano system $(P, e, \sigma)$—with our concrete system $(\omega, 0, S|_{\omega})$ as the primary instance—takes not a single extra line and will immediately power Dedekind's Categoricity Theorem in Section 4.4.

> [!theorem] Theorem 4.3.1 (Simple Recursion Theorem)
> Let $(P, e, \sigma)$ be any Peano system (in particular, $(\omega, 0, S|_{\omega})$). Given any set $A$, any initial element $a \in A$, and any function $g: A \to A$, there exists a **unique** function $f: P \to A$ such that
> $$
> f(e) = a \qquad \text{and} \qquad f(\sigma(n)) = g(f(n)) \quad \text{for all } n \in P.
> $$

**Proof:**
How can we build the graph of $f$ as a subset of $P \times A$ without already knowing $f$? Think back to how we constructed $\omega$ in Section 4.1: we took the *smallest* set closed under the desired operations! Here, a function $f: P \to A$ satisfying the recursion equations is a relation $f \subseteq P \times A$ that contains the starting pair $(e, a)$ and is closed under the transition $(n, x) \mapsto (\sigma(n), g(x))$. Let us build the smallest relation with those exact closure properties and prove that it is actually a *function*!

Call a relation $R \subseteq P \times A$ **$(a, g)$-closed** if:
1. $(e, a) \in R$, and
2. for all $n \in P$ and all $x \in A$, if $(n, x) \in R$, then $(\sigma(n), g(x)) \in R$.

Since $P \times A$ is a set (Chapter 3), the Power Set Axiom gives the set $\mathcal{P}(P \times A)$, and the Axiom Schema of Separation lets us form the family of all $(a, g)$-closed relations:
$$
\mathcal{C} := \Bigl\{R \in \mathcal{P}(P \times A) \;\Big|\; (e, a) \in R \land \forall n \in P \, \forall x \in A \, \bigl((n, x) \in R \implies (\sigma(n), g(x)) \in R\bigr)\Bigr\}.
$$
First, observe that $\mathcal{C}$ is nonempty because the full Cartesian product $P \times A$ itself belongs to $\mathcal{C}$ (since $e \in P$, $a \in A$, and $\sigma(n) \in P$, $g(x) \in A$ whenever $n \in P, x \in A$). Therefore the intersection
$$
f := \bigcap \mathcal{C} = \{u \in P \times A \mid \forall R \in \mathcal{C} \, (u \in R)\}
$$
is a well-defined subset of $P \times A$.

**Step 1: $f$ is the smallest $(a, g)$-closed relation.**
Because $(e, a) \in R$ for every $R \in \mathcal{C}$, we have $(e, a) \in f$. Likewise, if $(n, x) \in f$, then $(n, x) \in R$ for every $R \in \mathcal{C}$; since each such $R$ is $(a, g)$-closed, $(\sigma(n), g(x)) \in R$ for every $R \in \mathcal{C}$, whence $(\sigma(n), g(x)) \in f$. Thus $f \in \mathcal{C}$, and by definition of intersection, $f \subseteq R$ for every $R \in \mathcal{C}$.

**Step 2: $f$ is a function from $P$ to $A$.**
We must show that for every $n \in P$, there exists a *unique* $x \in A$ such that $(n, x) \in f$. Define the subset
$$
D := \{n \in P \mid \exists! x \in A \, ((n, x) \in f)\} \subseteq P.
$$
We prove $D = P$ using Axiom **(P5)** (Mathematical Induction).

- **Base case ($e \in D$):** Since $f \in \mathcal{C}$, we already have $(e, a) \in f$, proving existence. For uniqueness, suppose toward a contradiction that there exists some $y \in A$ with $y \neq a$ and $(e, y) \in f$. Consider the strictly smaller relation
  $$
  R' := f \setminus \{(e, y)\} \subseteq P \times A.
  $$
  We claim that $R'$ is still $(a, g)$-closed! First, since $y \neq a$, we have $(e, y) \neq (e, a)$, so $(e, a) \in R'$. Second, suppose $(m, x) \in R'$. Then $(m, x) \in f$, so $(\sigma(m), g(x)) \in f$ because $f \in \mathcal{C}$. Could $(\sigma(m), g(x))$ equal the deleted pair $(e, y)$? **No!** By Axiom **(P3)**, $\sigma(m) \neq e$ for every $m \in P$, so their first coordinates can never match! Hence $(\sigma(m), g(x)) \in f \setminus \{(e, y)\} = R'$. This shows $R' \in \mathcal{C}$. By Step 1, $f \subseteq R' = f \setminus \{(e, y)\}$, which contradicts $(e, y) \in f$. Therefore $a$ is the unique element of $A$ paired with $e$ in $f$, so $e \in D$.

- **Inductive step ($n \in D \implies \sigma(n) \in D$):** Assume $n \in D$, so there exists a unique $x_0 \in A$ such that $(n, x_0) \in f$. Since $f \in \mathcal{C}$, we immediately have $(\sigma(n), g(x_0)) \in f$, proving existence for $\sigma(n)$. For uniqueness, suppose toward a contradiction that there exists $y \in A$ with $y \neq g(x_0)$ and $(\sigma(n), y) \in f$. Form the deleted relation
  $$
  R'' := f \setminus \{(\sigma(n), y)\} \subseteq P \times A.
  $$
  We claim that $R'' \in \mathcal{C}$! First, by Axiom **(P3)**, $\sigma(n) \neq e$, so $(\sigma(n), y) \neq (e, a)$ and hence $(e, a) \in R''$. Second, let $(m, u) \in R''$. Then $(m, u) \in f$, so $(\sigma(m), g(u)) \in f$ because $f \in \mathcal{C}$. Could $(\sigma(m), g(u)) = (\sigma(n), y)$? Suppose it were. Comparing coordinates gives $\sigma(m) = \sigma(n)$ and $g(u) = y$. By Axiom **(P4)** (injectivity of $\sigma$), $\sigma(m) = \sigma(n)$ forces $m = n$. Consequently $(n, u) = (m, u) \in f$. Because $n \in D$ and $x_0$ is the *unique* element paired with $n$ in $f$, this forces $u = x_0$. Since $g$ is a function, we obtain $y = g(u) = g(x_0)$, contradicting our assumption $y \neq g(x_0)$! Thus $(\sigma(m), g(u)) \neq (\sigma(n), y)$, meaning $(\sigma(m), g(u)) \in R''$. Therefore $R'' \in \mathcal{C}$, whence $f \subseteq R'' = f \setminus \{(\sigma(n), y)\}$, contradicting $(\sigma(n), y) \in f$. Hence $g(x_0)$ is the unique element of $A$ paired with $\sigma(n)$ in $f$, proving $\sigma(n) \in D$.

By Axiom **(P5)**, $D = P$. Thus $f: P \to A$ is indeed a well-defined function!

**Step 3: $f$ satisfies the recursion equations.**
Because $(e, a) \in f$, we have $f(e) = a$. For every $n \in P$, we have $(n, f(n)) \in f$, and since $f \in \mathcal{C}$, it follows that $(\sigma(n), g(f(n))) \in f$, which means $f(\sigma(n)) = g(f(n))$.

**Step 4: Uniqueness of $f$.**
Suppose $f_1, f_2: P \to A$ are both functions satisfying $f_i(e) = a$ and $f_i(\sigma(n)) = g(f_i(n))$ for all $n \in P$ ($i = 1, 2$). Define
$$
E := \{n \in P \mid f_1(n) = f_2(n)\} \subseteq P.
$$
- **Base case:** $f_1(e) = a = f_2(e)$, so $e \in E$.
- **Inductive step:** If $n \in E$, then $f_1(n) = f_2(n)$, so
  $$
  f_1(\sigma(n)) = g(f_1(n)) = g(f_2(n)) = f_2(\sigma(n)),
  $$
  giving $\sigma(n) \in E$.

By Axiom **(P5)**, $E = P$. Since $f_1$ and $f_2$ have the same domain $P$ and agree on every element of $P$, we conclude $f_1 = f_2$. $\blacksquare$

Take a step back and inspect the machinery inside Step 2 of that proof! Every single Peano axiom had an irreplaceable job to perform:
- **(P3)** ($\sigma(m) \neq e$) stopped the closure step from ever generating a rogue pair $(e, y)$ at the starting point, and guaranteed that deleting a stray pair at $\sigma(n)$ never accidentally deleted $(e, a)$.
- **(P4)** (injectivity of $\sigma$) ensured that no other element $m \neq n$ could collide with $n$ under $\sigma$ and inject a conflicting second output $g(u)$ at $\sigma(n)$.
- **(P5)** (induction) ensured both that single-valuedness propagated across all of $P$ and that the resulting function $f$ was unique.

> [!figure] Figure Placeholder: Figure 4.4 - Proof of the Simple Recursion Theorem via Minimal $(a, g)$-Closed Relation $f = \bigcap \mathcal{C}$
> *Step-by-step animation illustrating the intersection $f = \bigcap \mathcal{C}$ shrinking onto the recursive backbone, followed by the elimination of rogue pairs using (P3) at $e$, (P4) at $\sigma(n)$, and (P5) to certify $D = P$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch04 - Constructing the Natural Numbers/fig_4_4_simple_recursion_proof/fig_4_4_simple_recursion_proof.webm`

> [!note] Theoretical Remark: The Method of Finite Approximations
> Our proof of Theorem 4.3.1 worked "from the top down" by intersecting all closed relations in $\mathcal{P}(P \times A)$. On $(\omega, 0, S|_{\omega})$, there is also a famous "bottom-up" proof via **finite partial approximations** (often called **$n$-attempts**): for each $n \in \omega$, one proves by induction on $n$ that there is a unique finite partial function $h_n: S(n) \to A$ obeying the recursion up to $n$, proves that $h_m$ and $h_n$ agree on their common domain whenever $m \subseteq n$, and finally assembles $f := \bigcup_{n \in \omega} h_n$. You will carry out this illuminating alternative proof in Problem 4.3.2!

## Parametric and Primitive Recursion

The Simple Recursion Theorem constructs functions $f: \omega \to A$ in which $f(S(n))$ depends *only* on the previous value $f(n)$. In practice, however, two richer features appear constantly:
1. **Index dependence:** In a definition like $f(0) = 1$, $f(S(n)) = S(n) \cdot f(n)$ (factorial), the transition rule needs to know both the previous value $f(n)$ *and* the current step index $n$.
2. **Parameter dependence:** In defining binary operations like addition $F(m, 0) = m$ and $F(m, S(n)) = S(F(m, n))$, both the starting value and the step rule depend on an auxiliary parameter $m$ drawn from a parameter set $P$.

Rather than redoing the entire minimal-relation argument from scratch, we can deduce this far more general **Parametric (or Primitive) Recursion Theorem** directly from Simple Recursion using a classic state-augmentation trick!

> [!theorem] Theorem 4.3.2 (Parametric / Primitive Recursion Theorem)
> Let $A$ and $P$ be sets, and let $h: P \to A$ and $g: P \times \omega \times A \to A$ be functions. Then there exists a **unique** function $F: P \times \omega \to A$ such that for all $p \in P$ and all $n \in \omega$,
> $$
> F(p, 0) = h(p) \qquad \text{and} \qquad F(p, S(n)) = g\bigl(p, n, F(p, n)\bigr).
> $$

**Proof:**
We proceed in three clean stages: first handle index dependence for a fixed parameter $p \in P$, then assemble the pointwise functions into a single set-theoretic function $F$ (using only Power Set and Separation—not even Replacement!), and finally verify uniqueness.

**Stage 1: Existence and uniqueness for a fixed parameter $p \in P$.**
Fix an arbitrary $p \in P$. To keep track of the step index $n$ alongside the output value in $A$, we augment the target state space from $A$ to the product set $B := \omega \times A$. Define the initial state $b_0 := (0, h(p)) \in \omega \times A$ and the transition function $\gamma_p: \omega \times A \to \omega \times A$ by
$$
\gamma_p(n, x) := \bigl(S(n), g(p, n, x)\bigr) \quad \text{for all } (n, x) \in \omega \times A.
$$
By the Simple Recursion Theorem (Theorem 4.3.1) applied to $(\omega, 0, S|_{\omega})$ and $(B, b_0, \gamma_p)$, there exists a unique function $\varphi_p: \omega \to \omega \times A$ such that
$$
\varphi_p(0) = (0, h(p)) \qquad \text{and} \qquad \varphi_p(S(n)) = \gamma_p(\varphi_p(n)) \quad \text{for all } n \in \omega.
$$
Let $\pi_1: \omega \times A \to \omega$ and $\pi_2: \omega \times A \to A$ be the coordinate projections, and set $u(n) := \pi_1(\varphi_p(n))$ and $f_p(n) := \pi_2(\varphi_p(n))$ for each $n \in \omega$, so that $\varphi_p(n) = (u(n), f_p(n))$.

We claim that $u(n) = n$ for all $n \in \omega$. Indeed, let $U := \{n \in \omega \mid u(n) = n\}$.
- **Base case:** $u(0) = \pi_1(\varphi_p(0)) = \pi_1(0, h(p)) = 0$, so $0 \in U$.
- **Inductive step:** If $n \in U$, then $u(n) = n$, so $\varphi_p(n) = (n, f_p(n))$. Hence
  $$
  \varphi_p(S(n)) = \gamma_p(n, f_p(n)) = \bigl(S(n), g(p, n, f_p(n))\bigr),
  $$
  which gives $u(S(n)) = S(n)$, so $S(n) \in U$.

By **(P5)**, $U = \omega$. Substituting $u(n) = n$ back into the equation for $\varphi_p$ and reading off the second coordinate immediately yields
$$
f_p(0) = h(p) \qquad \text{and} \qquad f_p(S(n)) = g\bigl(p, n, f_p(n)\bigr) \quad \text{for all } n \in \omega.
$$
Moreover, $f_p$ is the *unique* function $\omega \to A$ with these two properties: if $\tilde{f}: \omega \to A$ also satisfies them, then $\{n \in \omega \mid \tilde{f}(n) = f_p(n)\}$ contains $0$ and is closed under $S$, hence equals $\omega$ by (P5).

**Stage 2: Assembling $F: P \times \omega \to A$ as a single set.**
We have produced a unique function $f_p: \omega \to A$ for each $p \in P$, and we want to set $F(p, n) := f_p(n)$. To verify rigorously that $F$ exists as a set in $\mathsf{ZF}$, recall from Chapter 3 that the function space
$$
A^{\omega} := \{f \in \mathcal{P}(\omega \times A) \mid f \text{ is a function from } \omega \text{ to } A\}
$$
is a legitimate set by Power Set and Separation. Applying Separation to $(P \times \omega) \times A$, we define
$$
F := \Bigl\{((p, n), y) \in (P \times \omega) \times A \;\Big|\; \exists f \in A^{\omega} \, \bigl(f(0) = h(p) \land \forall k \in \omega \, (f(S(k)) = g(p, k, f(k))) \land f(n) = y\bigr)\Bigr\}.
$$
By Stage 1, for every $(p, n) \in P \times \omega$, there exists a unique function $f \in A^{\omega}$ satisfying the recursion equations for $p$ (namely $f_p$), and therefore a unique $y \in A$ such that $((p, n), y) \in F$ (namely $y = f_p(n)$). Hence $F: P \times \omega \to A$ is a well-defined function satisfying $F(p, n) = f_p(n)$, so
$$
F(p, 0) = h(p) \qquad \text{and} \qquad F(p, S(n)) = g\bigl(p, n, F(p, n)\bigr)
$$
for all $p \in P$ and all $n \in \omega$.

**Stage 3: Uniqueness of $F$.**
Suppose $F_1, F_2: P \times \omega \to A$ both satisfy the stated recursion equations. Fix any $p \in P$. The functions $n \mapsto F_1(p, n)$ and $n \mapsto F_2(p, n)$ from $\omega$ to $A$ both satisfy the recursion for $p$, so by the uniqueness established in Stage 1, $F_1(p, n) = F_2(p, n)$ for every $n \in \omega$. Because $p \in P$ was arbitrary, $F_1 = F_2$. $\blacksquare$

Look ahead for a second to Chapter 5, and you will see why Theorem 4.3.2 is the engine of all arithmetic:
- Taking $P = A = \omega$, $h(m) := m$, and $g(m, n, x) := S(x)$ immediately produces a unique binary operation $+: \omega \times \omega \to \omega$ satisfying $m + 0 = m$ and $m + S(n) = S(m + n)$!
- Once $+$ is in hand, taking $h(m) := 0$ and $g(m, n, x) := x + m$ produces multiplication $\cdot: \omega \times \omega \to \omega$ satisfying $m \cdot 0 = 0$ and $m \cdot S(n) = (m \cdot n) + m$!
- Once $\cdot$ is in hand, taking $h(m) := 1$ and $g(m, n, x) := x \cdot m$ produces exponentiation $(m, n) \mapsto m^n$ satisfying $m^0 = 1$ and $m^{S(n)} = m^n \cdot m$!

Before moving to Chapter 5, however, let us examine two revealing worked examples that stress-test the hypotheses of the Recursion Theorem and put it to work right away.

> [!example] Example: Why Recursion Fails Without (P3), (P4), or (P5)
> Return to the three countermodels $(P_1, e_1, \sigma_1)$, $(P_2, e_2, \sigma_2)$, and $(P_3, e_3, \sigma_3)$ from Section 4.2 (violating (P3), (P4), and (P5) respectively). Take the target triple $(A, a, g) := (\omega, 0, S|_{\omega})$.
> 1. Prove that for both $(P_1, e_1, \sigma_1)$ and $(P_2, e_2, \sigma_2)$, there exists **no** function $f$ satisfying $f(e_i) = 0$ and $f(\sigma_i(n)) = S(f(n))$ for all $n \in P_i$.
> 2. Prove that for $(P_3, e_3, \sigma_3)$, a function $f: P_3 \to \omega$ satisfying $f(e_3) = 0$ and $f(\sigma_3(n, i)) = S(f(n, i))$ *does* exist, yet **uniqueness fails** (in fact, there are infinitely many distinct solutions).

**Solution:**
Recall the three structures from Section 4.2:
- $P_1 = \{0, 1\}$, $e_1 = 0$, $\sigma_1(0) = 1$, $\sigma_1(1) = 0$ (satisfies (P1), (P2), (P4), (P5); violates (P3)).
- $P_2 = \{0, 1\}$, $e_2 = 0$, $\sigma_2(0) = 1$, $\sigma_2(1) = 1$ (satisfies (P1), (P2), (P3), (P5); violates (P4)).
- $P_3 = \omega \times \{0, 1\}$, $e_3 = (0, 0)$, $\sigma_3(n, i) = (S(n), i)$ (satisfies (P1)–(P4); violates (P5)).

**Part 1 (Failure of existence without (P3) or (P4)):**
- Suppose toward a contradiction that $f: P_1 \to \omega$ satisfies $f(0) = 0$ and $f(\sigma_1(n)) = S(f(n))$ for all $n \in \{0, 1\}$. Then
  $$
  \begin{aligned}
  f(1) &= f(\sigma_1(0)) = S(f(0)) = S(0) = 1, \\
  f(0) &= f(\sigma_1(1)) = S(f(1)) = S(1) = 2.
  \end{aligned}
  $$
  Hence $0 = f(0) = 2 = S(1)$, contradicting Axiom (P3) in $\omega$! No such function $f$ exists.
- Next, suppose toward a contradiction that $f: P_2 \to \omega$ satisfies $f(0) = 0$ and $f(\sigma_2(n)) = S(f(n))$ for all $n \in \{0, 1\}$. Then
  $$
  \begin{aligned}
  f(1) &= f(\sigma_2(0)) = S(f(0)) = S(0) = 1, \\
  f(1) &= f(\sigma_2(1)) = S(f(1)) = S(1) = 2.
  \end{aligned}
  $$
  This forces $1 = 2$, i.e., $S(0) = S(1)$, which by (P4) in $\omega$ gives $0 = 1 = S(0)$, again contradicting (P3) in $\omega$! Thus no such function $f$ exists.

**Part 2 (Failure of uniqueness without (P5)):**
On $P_3 = \omega \times \{0, 1\}$, consider any fixed $k \in \omega$. First, apply Simple Recursion on $(\omega, 0, S|_{\omega})$ with target $(\omega, k, S|_{\omega})$ to obtain a function $t_k: \omega \to \omega$ satisfying $t_k(0) = k$ and $t_k(S(n)) = S(t_k(n))$ for all $n \in \omega$ (intuitively, $t_k(n)$ is "translation by $k$"). Now define $f_k: P_3 \to \omega$ by
$$
f_k(n, 0) := n \qquad \text{and} \qquad f_k(n, 1) := t_k(n) \quad \text{for all } n \in \omega.
$$
Let us check the recursion equations for $f_k$:
- $f_k(e_3) = f_k(0, 0) = 0$;
- $f_k(\sigma_3(n, 0)) = f_k(S(n), 0) = S(n) = S(f_k(n, 0))$;
- $f_k(\sigma_3(n, 1)) = f_k(S(n), 1) = t_k(S(n)) = S(t_k(n)) = S(f_k(n, 1))$.

Thus *every* $k \in \omega$ yields a valid solution $f_k: P_3 \to \omega$! Moreover, if $k \neq \ell$, then $f_k(0, 1) = t_k(0) = k \neq \ell = t_{\ell}(0) = f_{\ell}(0, 1)$, so $f_k \neq f_{\ell}$. Because the second copy $\omega \times \{1\}$ is unreachable from $(0, 0)$, the recursion equations place no constraint whatsoever on the starting value $f(0, 1)$! $\blacksquare$

Our second worked example shows how Simple Recursion immediately makes the ubiquitous notation $g^n$ ("apply a function $g$ to itself $n$ times") completely rigorous—and lets us prove its basic algebraic law without handwaving.

> [!example] Example: Rigorous Definition and Commutativity of Function Iteration $g^n$
> Let $A$ be a set and let $g: A \to A$ be a function.
> 1. Using the Simple Recursion Theorem on the function space $A^A$, define the $n$-fold iterate $g^n: A \to A$ for every $n \in \omega$ so that $g^0 = \mathrm{id}_A$ and $g^{S(n)} = g \circ g^n$.
> 2. Prove by induction that $g^{S(n)} = g^n \circ g$ for all $n \in \omega$.
> 3. Prove that for every fixed $a \in A$, if $f_a: \omega \to A$ is the unique function given by Simple Recursion with $f_a(0) = a$ and $f_a(S(n)) = g(f_a(n))$, then $f_a(n) = g^n(a)$ for all $n \in \omega$.

**Solution:**
1. Recall that the set of all self-maps $A^A := \{h \in \mathcal{P}(A \times A) \mid h: A \to A \text{ is a function}\}$ is a legitimate set in $\mathsf{ZF}$ by Power Set and Separation. Its identity map $\mathrm{id}_A = \{(x, x) \mid x \in A\}$ belongs to $A^A$. Define the "left composition by $g$" operator $L_g: A^A \to A^A$ by $L_g(h) := g \circ h$. Applying the Simple Recursion Theorem (Theorem 4.3.1) to $(\omega, 0, S|_{\omega})$ with target set $A^A$, initial element $\mathrm{id}_A \in A^A$, and transition map $L_g: A^A \to A^A$, we obtain a unique function $\mathrm{Iter}_g: \omega \to A^A$ such that
   $$
   \mathrm{Iter}_g(0) = \mathrm{id}_A \qquad \text{and} \qquad \mathrm{Iter}_g(S(n)) = g \circ \mathrm{Iter}_g(n) \quad \text{for all } n \in \omega.
   $$
   Writing $g^n := \mathrm{Iter}_g(n)$ yields the unique family of iterates satisfying $g^0 = \mathrm{id}_A$ and $g^{S(n)} = g \circ g^n$.

2. Let $C := \{n \in \omega \mid g^{S(n)} = g^n \circ g\} \subseteq \omega$.
   - **Base case ($n = 0$):** Using the definition of $g^0$ and the identity laws for function composition,
     $$
     g^{S(0)} = g \circ g^0 = g \circ \mathrm{id}_A = g = \mathrm{id}_A \circ g = g^0 \circ g,
     $$
     so $0 \in C$.
   - **Inductive step:** Assume $n \in C$, meaning $g^{S(n)} = g^n \circ g$. Using associativity of function composition (from Chapter 3),
     $$
     g^{S(S(n))} = g \circ g^{S(n)} = g \circ (g^n \circ g) = (g \circ g^n) \circ g = g^{S(n)} \circ g,
     $$
     so $S(n) \in C$.
   By **(P5)**, $C = \omega$, proving $g^{S(n)} = g^n \circ g$ for all $n \in \omega$.

3. Fix $a \in A$, and define $E_a := \{n \in \omega \mid f_a(n) = g^n(a)\} \subseteq \omega$.
   - **Base case:** $f_a(0) = a = \mathrm{id}_A(a) = g^0(a)$, so $0 \in E_a$.
   - **Inductive step:** Assume $n \in E_a$, so $f_a(n) = g^n(a)$. Then
     $$
     f_a(S(n)) = g(f_a(n)) = g(g^n(a)) = (g \circ g^n)(a) = g^{S(n)}(a),
     $$
     hence $S(n) \in E_a$.
   By **(P5)**, $E_a = \omega$, so $f_a(n) = g^n(a)$ for all $n \in \omega$. $\blacksquare$

## 4.3 Exercises

### Problem 4.3.1: Course-of-Values (Strong) Recursion Theorem

> [!abstract] Problem Statement
> In many recursive definitions (such as the Fibonacci sequence), the value $f(n)$ depends not merely on the immediately preceding value $f(n-1)$, but on *all* previous values—that is, on the entire restriction $f|_n: n \to A$. Let $A$ be a set, and define
> $$
> \mathcal{F} := \{h \in \mathcal{P}(\omega \times A) \mid \exists n \in \omega \, (h \text{ is a function from } n \text{ to } A)\}.
> $$
> (Notice that for $n = 0 = \emptyset$, the empty function $\emptyset: 0 \to A$ is the unique element of $A^0$.) Let $G: \mathcal{F} \to A$ be any function. Prove that there exists a **unique** function $f: \omega \to A$ such that
> $$
> f(n) = G(f|_n) \quad \text{for all } n \in \omega.
> $$

### Problem 4.3.2: Alternative Proof of Simple Recursion via Finite Approximations

> [!abstract] Problem Statement
> Let $A$ be a set, $a \in A$, and $g: A \to A$ be a function. For each $n \in \omega$, call a function $h: S(n) \to A$ an **$n$-attempt** if $h(0) = a$ and $h(S(k)) = g(h(k))$ for all $k \in n$. Prove the Simple Recursion Theorem on $(\omega, 0, S|_{\omega})$ *without* using minimal closed relations, by proving the following steps in order:
> 1. First verify that for every $n \in \omega$ and every $k \in n$, we have $S(k) \in S(n)$ (so the condition "$h(S(k)) = g(h(k))$ for all $k \in n$" is well-defined).
> 2. Prove by induction on $n \in \omega$ that for every $n \in \omega$ there exists a *unique* $n$-attempt $h_n: S(n) \to A$.
> 3. Prove that for all $m, n \in \omega$ with $m \subseteq n$, the restriction $h_n|_{S(m)}$ equals $h_m$.
> 4. Form the set $\mathcal{H} := \{h \in \mathcal{P}(\omega \times A) \mid \exists n \in \omega \, (h \text{ is an } n\text{-attempt})\}$ and prove that $f := \bigcup \mathcal{H}$ is the unique function $\omega \to A$ satisfying $f(0) = a$ and $f(S(n)) = g(f(n))$ for all $n \in \omega$.

### Problem 4.3.3: Lawvere's Categorical Characterization of the Natural Numbers

> [!abstract] Problem Statement
> Let $(P, e, \sigma)$ be a triple satisfying (P1) and (P2) (that is, $e \in P$ and $\sigma: P \to P$ is a function). Say that $(P, e, \sigma)$ satisfies the **Universal Recursion Property** if for every set $A$, every $a \in A$, and every function $g: A \to A$, there exists a *unique* function $f: P \to A$ such that $f(e) = a$ and $f(\sigma(n)) = g(f(n))$ for all $n \in P$.
>
> Prove that $(P, e, \sigma)$ satisfies the Universal Recursion Property if and only if $(P, e, \sigma)$ is a Peano system (i.e., satisfies (P1)–(P5)).

### Problem 4.3.4: Parametric Recursion via Function Spaces

> [!abstract] Problem Statement
> Give an alternative proof of the Parametric Recursion Theorem (Theorem 4.3.2) by applying the Simple Recursion Theorem *once* to the state space $\omega \times A^P$, where $A^P$ denotes the set of all functions from $P$ to $A$. Justify explicitly that $A^P$ is a set in $\mathsf{ZF}$, construct the transition map on $\omega \times A^P$, and prove both existence and uniqueness of $F: P \times \omega \to A$.

### Problem 4.3.5: Simultaneous (Mutual) Recursion

> [!abstract] Problem Statement
> Let $A$ and $B$ be sets, let $a_0 \in A$ and $b_0 \in B$, and let $g_1: A \times B \to A$ and $g_2: A \times B \to B$ be functions. Prove that there exist **unique** functions $f_1: \omega \to A$ and $f_2: \omega \to B$ such that $f_1(0) = a_0$, $f_2(0) = b_0$, and for all $n \in \omega$,
> $$
> f_1(S(n)) = g_1\bigl(f_1(n), f_2(n)\bigr) \qquad \text{and} \qquad f_2(S(n)) = g_2\bigl(f_1(n), f_2(n)\bigr).
> $$

### Problem 4.3.6: Splitting Existence and Uniqueness in Simple Recursion

> [!abstract] Problem Statement
> Let $(P, e, \sigma)$ be a triple satisfying (P1) and (P2).
> 1. Prove that if $(P, e, \sigma)$ satisfies (P5), then for every $(A, a, g)$ there exists *at most one* function $f: P \to A$ satisfying $f(e) = a$ and $f(\sigma(n)) = g(f(n))$ for all $n \in P$. Deduce that if $(P, e, \sigma)$ satisfies (P1), (P2), (P5), and the *existence* half of Simple Recursion for every $(A, a, g)$, then $(P, e, \sigma)$ automatically satisfies (P3) and (P4) as well.
> 2. Now drop (P5), and suppose only that $(P, e, \sigma)$ satisfies (P1), (P2), and the *existence* half of Simple Recursion (for every $(A, a, g)$, there exists *at least one* $f: P \to A$ satisfying $f(e) = a$ and $f(\sigma(n)) = g(f(n))$). Prove that **(P3)** still follows automatically, but show by constructing an explicit counterexample that **(P4)** need *not* hold!

---

# 4.4 Categoricity of Second-Order Peano Systems

Pause and reflect on an unsettling philosophical objection you might have entertained back in Section 4.1. We chose John von Neumann's encoding $0 = \emptyset, 1 = \{\emptyset\}, 2 = \{\emptyset, \{\emptyset\}\}, \dots$, where $0 \in 2$ is true! Ernst Zermelo chose a completely different encoding $0_Z = \emptyset, 1_Z = \{\emptyset\}, 2_Z = \{\{\emptyset\}\}, \dots$, where $0_Z \in 2_Z$ is *false*! Someone else might build a third model of the Peano axioms using ordered pairs or infinite trees. Wait: if two mathematicians construct two completely different sets satisfying (P1)–(P5), could their versions of "the natural numbers" ever disagree about any genuine theorem of arithmetic?

Richard Dedekind settled this anxiety once and for all in his landmark 1888 monograph *Was sind und was sollen die Zahlen?* ("What Are Numbers and What Should They Be?"). He proved that any two models of the second-order Peano axioms are structurally indistinguishable—not merely isomorphic, but **uniquely isomorphic**! In the terminology of mathematical logic, the second-order Dedekind–Peano axioms are **categorical**.

## Homomorphisms and Isomorphisms of Peano Systems

To make "structurally indistinguishable" mathematically precise, we define structure-preserving maps between triples $(P, e, \sigma)$.

> [!abstract] Definition: Homomorphism, Isomorphism, and Automorphism
> Let $(P_1, e_1, \sigma_1)$ and $(P_2, e_2, \sigma_2)$ be two triples satisfying (P1) and (P2) (in particular, two Peano systems).
> 1. A **homomorphism** from $(P_1, e_1, \sigma_1)$ to $(P_2, e_2, \sigma_2)$ is a function $\Phi: P_1 \to P_2$ such that
>    $$
>    \Phi(e_1) = e_2 \qquad \text{and} \qquad \Phi(\sigma_1(n)) = \sigma_2(\Phi(n)) \quad \text{for all } n \in P_1.
>    $$
> 2. An **isomorphism** from $(P_1, e_1, \sigma_1)$ to $(P_2, e_2, \sigma_2)$ is a *bijective* homomorphism $\Phi: P_1 \to P_2$. If such an isomorphism exists, we say that the two systems are **isomorphic** and write
>    $$
>    (P_1, e_1, \sigma_1) \cong (P_2, e_2, \sigma_2).
>    $$
> 3. An **automorphism** of $(P, e, \sigma)$ is an isomorphism from $(P, e, \sigma)$ to itself. We denote the set of all automorphisms of $(P, e, \sigma)$ by $\mathrm{Aut}(P, e, \sigma)$.

In plain language, a homomorphism $\Phi$ maps the starting point of the first system to the starting point of the second, and commutes with taking successors ("take the successor in $P_1$ and then translate via $\Phi$" gives the exact same result as "translate via $\Phi$ and then take the successor in $P_2$"). Before proving Dedekind's theorem, let us verify the basic algebraic sanity checks for homomorphisms and isomorphisms.

> [!theorem] Lemma 4.4.1 (Basic Properties of Homomorphisms and Isomorphisms)
> Let $(P_1, e_1, \sigma_1)$, $(P_2, e_2, \sigma_2)$, and $(P_3, e_3, \sigma_3)$ be triples satisfying (P1) and (P2).
> 1. The identity map $\mathrm{id}_{P_1}: P_1 \to P_1$ is an isomorphism from $(P_1, e_1, \sigma_1)$ to itself.
> 2. If $\Phi: P_1 \to P_2$ and $\Psi: P_2 \to P_3$ are homomorphisms (respectively, isomorphisms), then their composition $\Psi \circ \Phi: P_1 \to P_3$ is a homomorphism (respectively, an isomorphism).
> 3. If $\Phi: P_1 \to P_2$ is an isomorphism, then its inverse function $\Phi^{-1}: P_2 \to P_1$ is also an isomorphism from $(P_2, e_2, \sigma_2)$ to $(P_1, e_1, \sigma_1)$.

**Proof:**
1. Clearly $\mathrm{id}_{P_1}$ is a bijection, $\mathrm{id}_{P_1}(e_1) = e_1$, and $\mathrm{id}_{P_1}(\sigma_1(n)) = \sigma_1(n) = \sigma_1(\mathrm{id}_{P_1}(n))$ for all $n \in P_1$.
2. Suppose $\Phi$ and $\Psi$ are homomorphisms. Then $(\Psi \circ \Phi)(e_1) = \Psi(\Phi(e_1)) = \Psi(e_2) = e_3$, and for every $n \in P_1$,
   $$
   (\Psi \circ \Phi)(\sigma_1(n)) = \Psi(\Phi(\sigma_1(n))) = \Psi(\sigma_2(\Phi(n))) = \sigma_3(\Psi(\Phi(n))) = \sigma_3((\Psi \circ \Phi)(n)).
   $$
   Thus $\Psi \circ \Phi$ is a homomorphism. If $\Phi$ and $\Psi$ are both bijections, then $\Psi \circ \Phi$ is also a bijection (Chapter 3), hence an isomorphism.
3. Suppose $\Phi: P_1 \to P_2$ is a bijective homomorphism. Then its inverse $\Phi^{-1}: P_2 \to P_1$ is a bijection. Since $\Phi(e_1) = e_2$, applying $\Phi^{-1}$ yields $\Phi^{-1}(e_2) = e_1$. For any $m \in P_2$, let $n := \Phi^{-1}(m) \in P_1$, so that $\Phi(n) = m$. Using the homomorphism property of $\Phi$,
   $$
   \Phi\bigl(\sigma_1(\Phi^{-1}(m))\bigr) = \Phi(\sigma_1(n)) = \sigma_2(\Phi(n)) = \sigma_2(m).
   $$
   Applying $\Phi^{-1}$ to both sides gives $\sigma_1(\Phi^{-1}(m)) = \Phi^{-1}(\sigma_2(m))$. Thus $\Phi^{-1}$ is an isomorphism. $\blacksquare$

## Dedekind's Categoricity Theorem

With the Simple Recursion Theorem (Theorem 4.3.1) already proved for *arbitrary* Peano systems, Dedekind's Categoricity Theorem now falls into our lap with breathtaking elegance!

> [!theorem] Theorem 4.4.2 (Dedekind's Categoricity Theorem)
> Let $(P_1, e_1, \sigma_1)$ and $(P_2, e_2, \sigma_2)$ be any two Peano systems. Then there exists a **unique** isomorphism
> $$
> \Phi: (P_1, e_1, \sigma_1) \xrightarrow{\;\sim\;} (P_2, e_2, \sigma_2).
> $$
> In fact, $\Phi$ is the unique homomorphism from $(P_1, e_1, \sigma_1)$ to $(P_2, e_2, \sigma_2)$.

**Proof:**
Since $(P_1, e_1, \sigma_1)$ is a Peano system, we apply the Simple Recursion Theorem (Theorem 4.3.1) with target set $A := P_2$, initial element $e_2 \in P_2$, and function $\sigma_2: P_2 \to P_2$. This produces a **unique** function $\Phi: P_1 \to P_2$ satisfying
$$
\Phi(e_1) = e_2 \qquad \text{and} \qquad \Phi(\sigma_1(n)) = \sigma_2(\Phi(n)) \quad \text{for all } n \in P_1.
$$
In other words, $\Phi$ is the *unique homomorphism* from $(P_1, e_1, \sigma_1)$ to $(P_2, e_2, \sigma_2)$.

Now reverse the roles of the two systems! Because $(P_2, e_2, \sigma_2)$ is also a Peano system, applying Theorem 4.3.1 with target $(P_1, e_1, \sigma_1)$ produces a unique homomorphism $\Psi: P_2 \to P_1$ satisfying
$$
\Psi(e_2) = e_1 \qquad \text{and} \qquad \Psi(\sigma_2(m)) = \sigma_1(\Psi(m)) \quad \text{for all } m \in P_2.
$$

We claim that $\Psi \circ \Phi = \mathrm{id}_{P_1}$ and $\Phi \circ \Psi = \mathrm{id}_{P_2}$. To prove $\Psi \circ \Phi = \mathrm{id}_{P_1}$, let
$$
A := \{n \in P_1 \mid (\Psi \circ \Phi)(n) = n\} \subseteq P_1.
$$
- **Base case:** $(\Psi \circ \Phi)(e_1) = \Psi(\Phi(e_1)) = \Psi(e_2) = e_1$, so $e_1 \in A$.
- **Inductive step:** Suppose $n \in A$, so $\Psi(\Phi(n)) = n$. Then
  $$
  (\Psi \circ \Phi)(\sigma_1(n)) = \Psi(\Phi(\sigma_1(n))) = \Psi(\sigma_2(\Phi(n))) = \sigma_1(\Psi(\Phi(n))) = \sigma_1(n),
  $$
  hence $\sigma_1(n) \in A$.

By Axiom **(P5)** in $P_1$, we have $A = P_1$, which means $\Psi \circ \Phi = \mathrm{id}_{P_1}$. (Notice an even sleeker conceptual proof of the exact same step: by Lemma 4.4.1, both $\Psi \circ \Phi$ and $\mathrm{id}_{P_1}$ are homomorphisms from $(P_1, e_1, \sigma_1)$ to itself, so by the uniqueness clause of Simple Recursion they must coincide!)

By complete symmetry—interchanging the indices $1$ and $2$—we also obtain $\Phi \circ \Psi = \mathrm{id}_{P_2}$. Because $\Phi$ possesses a two-sided inverse $\Psi$, $\Phi$ is a bijection (Chapter 3), and therefore $\Phi$ is an isomorphism from $(P_1, e_1, \sigma_1)$ to $(P_2, e_2, \sigma_2)$. Finally, since every isomorphism is in particular a homomorphism and $\Phi$ is the *unique* homomorphism from $P_1$ to $P_2$, $\Phi$ is the unique isomorphism. $\blacksquare$

Stop and appreciate the philosophical beauty of what we have achieved in this chapter. Together, Theorem 4.2.1 and Theorem 4.4.2 tell us two complementary truths:
1. **Existence (Theorem 4.2.1):** Inside $\mathsf{ZF}$ set theory, at least one Peano system exists—namely von Neumann's $(\omega, 0, S|_{\omega})$. Thus the Peano axioms are *consistent* relative to $\mathsf{ZF}$!
2. **Essential Uniqueness (Theorem 4.4.2):** Any two Peano systems are isomorphic via a *unique* isomorphism.

This is the birth of modern **mathematical structuralism**: it makes no mathematical difference whether the number $2$ is implemented as von Neumann's $\{\emptyset, \{\emptyset\}\}$ or Zermelo's $\{\{\emptyset\}\}$ or any other encoding. Every purely structural statement about the natural numbers—and every recursively defined operation we will build in Chapter 5, such as addition, multiplication, order, and divisibility—transfers canonically across the unique isomorphism $\Phi$ with zero ambiguity!

## Second-Order Categoricity Versus First-Order Non-Standard Models

Before we celebrate too quickly, let us ask a deeply probing logical question that connects our work here to both Chapter 2 and Chapter 12: **how did Dedekind's Categoricity Theorem dodge the Löwenheim–Skolem and Compactness Theorems from Chapter 2?**

In Chapter 2, we proved that *no* infinite structure can ever be characterized up to isomorphism by a set of **first-order** sentences! By the Upward Löwenheim–Skolem Theorem, any first-order theory with an infinite model automatically has models of arbitrarily large infinite cardinalities, which can never be isomorphic to one another. Yet Theorem 4.4.2 just proved that *every* model of (P1)–(P5) is isomorphic to $\omega$—so every model has the exact same cardinality as $\omega$! Is there a contradiction?

> [!note] Theoretical Remark: Why Dedekind's Proof Relies Crucially on Second-Order Induction
> There is no contradiction at all, because Axiom **(P5)** is **not a first-order axiom**! Look closely at where Theorem 4.3.1 and Theorem 4.4.2 exploited the full second-order strength of (P5):
> - In the proof of Simple Recursion (Theorem 4.3.1), we formed the intersection $f = \bigcap \mathcal{C}$ over *all* $(a, g)$-closed subsets $R \subseteq P \times A$ (quantifying over the full power set $\mathcal{P}(P \times A)$), and then applied (P5) to the subset $D = \{n \in P \mid \exists! x \in A \, ((n, x) \in f)\}$, whose definition refers to sets entirely external to $P$.
> - In Dedekind's Categoricity Theorem (Theorem 4.4.2), we applied (P5) to $A = \{n \in P_1 \mid (\Psi \circ \Phi)(n) = n\}$, which refers to another model $P_2$ and external functions $\Phi, \Psi$.
>
> When we formalize arithmetic strictly inside **first-order logic** in Chapter 12—defining **first-order Peano Arithmetic** ($\mathsf{PA}$) in the language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$—we are *forbidden* from quantifying over arbitrary subsets $A \subseteq P$. Instead, we replace (P5) by an infinite **first-order induction schema** containing one axiom for each $\mathcal{L}_A$-formula $\varphi(x, \vec{y})$. As a dramatic consequence, categoricity **shatters completely**: by Chapter 2's Compactness Theorem, adjoining a new constant $c$ and the infinite family of sentences $\{c \neq \overline{n} \mid n \in \mathbb{N}\}$ to $\mathsf{PA}$ (or even to the complete first-order theory of the standard model $\mathfrak{N}$) yields consistent **non-standard models** of $\mathsf{PA}$ containing "infinite" elements strictly larger than every standard numeral $\overline{0}, \overline{1}, \overline{2}, \dots$!
>
> This reveals one of the deepest trade-offs in all of mathematical logic: **first-order logic** enjoys Completeness and Compactness at the price of losing categoricity for infinite structures, whereas **second-order logic** (interpreted in full set theory using $\mathcal{P}(P)$) achieves categoricity for $\mathbb{N}$ (and, in Chapter 6, for $\mathbb{R}$) at the price of losing Compactness and any sound, complete formal proof system!

Let us bring Section 4.4 to life with two rich worked examples. First, let us actually construct Zermelo's natural numbers $\omega_Z$ inside $\mathsf{ZF}$—an exercise that unexpectedly calls upon the **Axiom Schema of Replacement** from Chapter 3!—and exhibit the explicit unique isomorphism between $\omega$ and $\omega_Z$.

> [!example] Example: Constructing Zermelo's $\omega_Z$ via Replacement and Its Unique Isomorphism to $\omega$
> Recall Zermelo's successor operation $S_Z(x) := \{x\}$ from Problem 4.1.3. Without assuming any extra axiom of infinity for $S_Z$, construct the set of Zermelo natural numbers
> $$
> \omega_Z = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\{\{\emptyset\}\}\}, \dots\}
> $$
> rigorously inside $\mathsf{ZF}$ using the Axiom Schema of Replacement from Chapter 3. Then verify that $(\omega_Z, \emptyset, S_Z|_{\omega_Z})$ is a Peano system, and exhibit the unique isomorphism $\Phi: (\omega, 0, S|_{\omega}) \xrightarrow{\sim} (\omega_Z, \emptyset, S_Z|_{\omega_Z})$.

**Solution:**
Why can we not simply apply the Simple Recursion Theorem directly to define $n \mapsto S_Z^n(\emptyset)$? Because Theorem 4.3.1 requires a pre-existing codomain *set* $A$ containing $\emptyset$ and closed under $x \mapsto \{x\}$—and building such a set $A$ is precisely our problem! (In fact, it is a classic result of set theory that constructing $\omega_Z$ from $\omega$ cannot be done using Separation alone; the **Axiom Schema of Replacement** is genuinely required because the brace-nesting depth grows without bound.)

Let us first verify a quick helper fact on $\omega$: for every $n \in \omega$ and every $k \in n$, we have $S(k) \in S(n)$. Indeed, let $B := \{n \in \omega \mid \forall k \in n \, (S(k) \in S(n))\}$. Vacuously $0 = \emptyset \in B$. If $n \in B$ and $k \in S(n) = n \cup \{n\}$, then either $k = n$ (giving $S(k) = S(n) \in S(S(n))$) or $k \in n$ (giving $S(k) \in S(n) \subseteq S(S(n))$ by $n \in B$). Hence $S(n) \in B$, so $B = \omega$ by (P5).

Now consider the first-order $\mathcal{L}_{\in}$-formula $\varphi(n, y)$ asserting:
> "there exists a function $f$ with domain $S(n)$ such that $f(0) = \emptyset$, $\forall k \in n \, (f(S(k)) = \{f(k)\})$, and $f(n) = y$."

We prove by induction on $n \in \omega$ that for every $n \in \omega$, there exists a *unique* function $f_n$ with domain $S(n)$ satisfying $f_n(0) = \emptyset$ and $\forall k \in n \, (f_n(S(k)) = \{f_n(k)\})$—from which it follows immediately that for every $n \in \omega$ there is a unique set $y$ satisfying $\varphi(n, y)$, namely $y = f_n(n)$.
- **Base case ($n = 0$):** Here $S(0) = \{0\}$ and $k \in 0 = \emptyset$ is vacuous. The function $f_0 := \{(0, \emptyset)\}$ is clearly the unique function on $\{0\}$ with $f_0(0) = \emptyset$, giving the unique value $y = \emptyset$.
- **Inductive step ($n \to S(n)$):** Assume $f_n$ is the unique such function on $S(n)$.
  - *Existence:* Since $S(n) \notin S(n)$ (Theorem 4.1.3(3)), adjoining one new ordered pair yields a function
    $$
    f_{S(n)} := f_n \cup \{(S(n), \{f_n(n)\})\}
    $$
    with domain $S(n) \cup \{S(n)\} = S(S(n))$ agreeing with $f_n$ on $S(n)$. For every $k \in S(n) = n \cup \{n\}$: if $k \in n$, then both $k$ and $S(k)$ lie in $S(n)$ (by our helper fact!), so $f_{S(n)}(S(k)) = f_n(S(k)) = \{f_n(k)\} = \{f_{S(n)}(k)\}$; if $k = n$, then $f_{S(n)}(S(n)) = \{f_n(n)\} = \{f_{S(n)}(n)\}$.
  - *Uniqueness:* If $h$ is any function on $S(S(n))$ with $h(0) = \emptyset$ and $\forall k \in S(n) \, (h(S(k)) = \{h(k)\})$, then its restriction $h|_{S(n)}$ satisfies the conditions on $S(n)$ (since $k \in n \implies k, S(k) \in S(n)$), so $h|_{S(n)} = f_n$ by the inductive hypothesis. Moreover $h(S(n)) = \{h(n)\} = \{f_n(n)\} = f_{S(n)}(S(n))$, so $h = f_{S(n)}$.

Thus $\forall n \in \omega \, \exists! y \, \varphi(n, y)$ holds in $\mathsf{ZF}$! Applying the **Axiom Schema of Replacement** to the domain $\omega$ and the functional formula $\varphi(n, y)$, we conclude that the image
$$
\omega_Z := \{y \mid \exists n \in \omega \, \varphi(n, y)\}
$$
is a legitimate set! Moreover, by Separation on $\omega \times \omega_Z$,
$$
\Phi := \{(n, y) \in \omega \times \omega_Z \mid \varphi(n, y)\}
$$
is a surjective function $\Phi: \omega \to \omega_Z$ satisfying $\Phi(0) = \emptyset$ and, from $f_{S(n)}(S(n)) = \{f_n(n)\}$,
$$
\Phi(S(n)) = \{\Phi(n)\} = S_Z(\Phi(n)) \quad \text{for all } n \in \omega.
$$

Let us now verify that $(\omega_Z, \emptyset, S_Z|_{\omega_Z})$ satisfies all five Peano axioms:
- **(P1):** $\emptyset = \Phi(0) \in \omega_Z$.
- **(P2):** If $y \in \omega_Z$, then $y = \Phi(n)$ for some $n \in \omega$, so $S_Z(y) = \{\Phi(n)\} = \Phi(S(n)) \in \omega_Z$. Hence $S_Z|_{\omega_Z} := \{(y, z) \in \omega_Z \times \omega_Z \mid z = \{y\}\}$ is a function $\omega_Z \to \omega_Z$.
- **(P3):** For any $y \in \omega_Z$, we have $y \in \{y\} = S_Z(y)$, so $S_Z(y)$ is nonempty and hence $S_Z(y) \neq \emptyset$.
- **(P4):** Suppose $S_Z(x) = S_Z(y)$, i.e., $\{x\} = \{y\}$. Since $x \in \{x\} = \{y\}$, we immediately obtain $x = y$! (Notice how effortless (P4) is for Zermelo's encoding compared with von Neumann's—no transitivity needed at all—precisely the trade-off for losing transitivity!)
- **(P5):** Suppose $A \subseteq \omega_Z$ satisfies $\emptyset \in A$ and $\forall y \in \omega_Z \, (y \in A \implies \{y\} \in A)$. Consider the preimage $C := \{n \in \omega \mid \Phi(n) \in A\} \subseteq \omega$. Since $\Phi(0) = \emptyset \in A$, we have $0 \in C$; and if $n \in C$, then $\Phi(n) \in A$, so $\Phi(S(n)) = \{\Phi(n)\} \in A$, giving $S(n) \in C$. By (P5) on $\omega$, $C = \omega$. Because $\Phi: \omega \to \omega_Z$ is surjective, every $y \in \omega_Z$ has the form $\Phi(n)$ for some $n \in \omega = C$, so $y \in A$. Thus $A = \omega_Z$.

Therefore $(\omega_Z, \emptyset, S_Z|_{\omega_Z})$ is a Peano system! Since $\Phi: \omega \to \omega_Z$ satisfies $\Phi(0) = \emptyset$ and $\Phi(S(n)) = S_Z(\Phi(n))$, $\Phi$ is a homomorphism—and therefore, by Dedekind's Categoricity Theorem (Theorem 4.4.2), $\Phi$ is the **unique isomorphism** $(\omega, 0, S|_{\omega}) \xrightarrow{\sim} (\omega_Z, \emptyset, S_Z|_{\omega_Z})$, mapping $0 \mapsto \emptyset$, $1 \mapsto \{\emptyset\}$, $2 \mapsto \{\{\emptyset\}\}$, $3 \mapsto \{\{\{\emptyset\}\}\}$, and so on! $\blacksquare$

> [!figure] Figure Placeholder: Figure 4.5 - Dedekind's Categoricity Theorem: Unique Isomorphism $(\omega, 0, S|_{\omega}) \xrightarrow{\sim} (\omega_Z, \emptyset, S_Z|_{\omega_Z})$
> *Commuting ladder diagram pairing the von Neumann and Zermelo natural-number encodings under the unique mutually inverse isomorphisms $\Phi$ and $\Psi = \Phi^{-1}$, distinguishing invariant structural properties from encoding-dependent membership facts.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch04 - Constructing the Natural Numbers/fig_4_5_categoricity_omega_zermelo/fig_4_5_categoricity_omega_zermelo.webp`

Our second worked example explores the **rigidity** of Peano systems and shows how dramatically both categoricity and rigidity collapse once Axiom (P5) is removed.

> [!example] Example: Rigidity of Peano Systems Versus Non-Rigid Models Without (P5)
> 1. Prove that every Peano system $(P, e, \sigma)$ is **rigid**, meaning its only automorphism is the identity map: $\mathrm{Aut}(P, e, \sigma) = \{\mathrm{id}_P\}$.
> 2. Consider the two structures
>    $$
>    P_1 := \omega \times \{0, 1\}, \quad e_1 := (0, 0), \quad \sigma_1(n, i) := (S(n), i),
>    $$
>    and
>    $$
>    P_2 := \omega \times \{0, 1, 2\}, \quad e_2 := (0, 0), \quad \sigma_2(n, i) := (S(n), i).
>    $$
>    Prove that $(\omega, 0, S|_{\omega})$, $(P_1, e_1, \sigma_1)$, and $(P_2, e_2, \sigma_2)$ all satisfy (P1)–(P4), yet are **pairwise non-isomorphic**, and prove that $(P_2, e_2, \sigma_2)$ is *not* rigid by constructing a non-trivial automorphism of $(P_2, e_2, \sigma_2)$.

**Solution:**
1. Let $(P, e, \sigma)$ be any Peano system. By Lemma 4.4.1(1), $\mathrm{id}_P$ is an automorphism of $(P, e, \sigma)$. By Dedekind's Categoricity Theorem (Theorem 4.4.2) applied with $(P_1, e_1, \sigma_1) = (P_2, e_2, \sigma_2) = (P, e, \sigma)$, there is a *unique* isomorphism (indeed, a unique homomorphism!) from $(P, e, \sigma)$ to itself. Hence every automorphism must equal $\mathrm{id}_P$, so $\mathrm{Aut}(P, e, \sigma) = \{\mathrm{id}_P\}$.

2. We already checked in Section 4.2 that $(\omega, 0, S|_{\omega})$ and $(P_1, e_1, \sigma_1)$ satisfy (P1)–(P4), and the exact same verification shows that $(P_2, e_2, \sigma_2)$ satisfies (P1)–(P4) (namely $(0, 0) \in P_2$, $\sigma_2$ is a function, $S(n) \neq 0$ yields $\sigma_2(n, i) \neq (0, 0)$, and $(S(m), i) = (S(n), j)$ implies $m = n$ and $i = j$).

   To prove that these three structures are pairwise non-isomorphic, consider for any triple $(P, e, \sigma)$ its set of **source elements** (elements with no predecessor):
   $$
   \mathrm{Src}(P, \sigma) := P \setminus \mathrm{im}(\sigma) = \{x \in P \mid \forall y \in P \, (\sigma(y) \neq x)\}.
   $$
   Notice a crucial structural invariant: if $\Phi: (P, e, \sigma) \xrightarrow{\sim} (P', e', \sigma')$ is an isomorphism, then $\Phi$ maps $\mathrm{Src}(P, \sigma)$ **bijectively** onto $\mathrm{Src}(P', \sigma')$! Let us check this directly. For any $x \in P$,
   $$
   \begin{aligned}
   x \in \mathrm{im}(\sigma) &\iff \exists y \in P \, (\sigma(y) = x) \\
   &\iff \exists y \in P \, (\Phi(\sigma(y)) = \Phi(x)) && \text{(since $\Phi$ is injective)} \\
   &\iff \exists y \in P \, (\sigma'(\Phi(y)) = \Phi(x)) && \text{(since $\Phi$ is a homomorphism)} \\
   &\iff \exists z \in P' \, (\sigma'(z) = \Phi(x)) && \text{(since $\Phi$ is surjective)} \\
   &\iff \Phi(x) \in \mathrm{im}(\sigma').
   \end{aligned}
   $$
   Taking complements, $x \in \mathrm{Src}(P, \sigma) \iff \Phi(x) \in \mathrm{Src}(P', \sigma')$. Because $\Phi$ is a bijection from $P$ to $P'$, its restriction to $\mathrm{Src}(P, \sigma)$ is a bijection onto $\mathrm{Src}(P', \sigma')$.

   Now compute the source sets of our three structures (using the fact from the second worked example of Section 4.1 that every nonzero element of $\omega$ is a successor, while $0$ is not):
   - $\mathrm{Src}(\omega, S|_{\omega}) = \{0\}$ (one element);
   - $\mathrm{Src}(P_1, \sigma_1) = \{(0, 0), (0, 1)\}$ (two distinct elements);
   - $\mathrm{Src}(P_2, \sigma_2) = \{(0, 0), (0, 1), (0, 2)\}$ (three distinct elements).

   There is no bijection between a $1$-element set and a $2$-element set (a function from $\{0\}$ has at most one image element, so it cannot be surjective onto $\{(0, 0), (0, 1)\}$), nor between a $1$-element set and a $3$-element set. Similarly, there is no bijection $h: \{(0, 0), (0, 1)\} \to \{(0, 0), (0, 1), (0, 2)\}$: its image $\{h(0, 0), h(0, 1)\}$ omits at least one of the three distinct elements $(0, 0), (0, 1), (0, 2)$ (by checking cases directly). Consequently, no two of $(\omega, 0, S|_{\omega})$, $(P_1, e_1, \sigma_1)$, and $(P_2, e_2, \sigma_2)$ are isomorphic!

   Finally, define $\alpha: P_2 \to P_2$ by fixing the $0$-th copy and swapping the $1$-st and $2$-nd copies:
   $$
   \alpha(n, 0) := (n, 0), \qquad \alpha(n, 1) := (n, 2), \qquad \alpha(n, 2) := (n, 1) \quad \text{for all } n \in \omega.
   $$
   Clearly $\alpha \circ \alpha = \mathrm{id}_{P_2}$, so $\alpha$ is a bijection. Moreover, $\alpha(e_2) = \alpha(0, 0) = (0, 0) = e_2$, and for all $n \in \omega$:
   - $\alpha(\sigma_2(n, 0)) = \alpha(S(n), 0) = (S(n), 0) = \sigma_2(\alpha(n, 0))$,
   - $\alpha(\sigma_2(n, 1)) = \alpha(S(n), 1) = (S(n), 2) = \sigma_2(\alpha(n, 1))$,
   - $\alpha(\sigma_2(n, 2)) = \alpha(S(n), 2) = (S(n), 1) = \sigma_2(\alpha(n, 2))$.

   Thus $\alpha \in \mathrm{Aut}(P_2, e_2, \sigma_2)$, and $\alpha \neq \mathrm{id}_{P_2}$ since $\alpha(0, 1) = (0, 2) \neq (0, 1)$. Dropping (P5) destroys both categoricity and rigidity! $\blacksquare$

## 4.4 Exercises

### Problem 4.4.1: Initial Embedding into Any Model of (P1)–(P4)

> [!abstract] Problem Statement
> Let $(Q, e, \sigma)$ be any triple satisfying (P1)–(P4) (without assuming (P5)).
> 1. Prove that there exists a *unique* homomorphism $\Phi: (\omega, 0, S|_{\omega}) \to (Q, e, \sigma)$.
> 2. Prove that $\Phi$ is **injective**.
> 3. Deduce that $\mathrm{im}(\Phi)$ is the smallest subset of $Q$ containing $e$ and closed under $\sigma$, and that $(\mathrm{im}(\Phi), e, \sigma|_{\mathrm{im}(\Phi)})$ is a Peano system uniquely isomorphic to $(\omega, 0, S|_{\omega})$.

### Problem 4.4.2: Predecessors Alone Cannot Restore Categoricity

> [!abstract] Problem Statement
> In the second worked example of Section 4.4, we separated models of (P1)–(P4) by counting predecessor-less source elements. Could adding the axiom *"every element other than $e$ has a predecessor"* restore categoricity without (P5)? Investigate this using the following concrete set-theoretic construction built purely from $\omega$: define
> $$
> Q := (\omega \times \{0\}) \cup (\omega \times \{1\}) \cup (\omega \times \{2\}), \qquad e := (0, 0),
> $$
> and define $\sigma: Q \to Q$ by
> $$
> \begin{aligned}
> \sigma(n, 0) &:= (S(n), 0) && \text{for all } n \in \omega, \\
> \sigma(n, 1) &:= (S(n), 1) && \text{for all } n \in \omega, \\
> \sigma(0, 2) &:= (0, 1), && \\
> \sigma(S(n), 2) &:= (n, 2) && \text{for all } n \in \omega.
> \end{aligned}
> $$
> 1. Verify that $\sigma: Q \to Q$ is a well-defined function and that $(Q, e, \sigma)$ satisfies (P1), (P2), (P3), (P4), *and* the predecessor property: for every $x \in Q \setminus \{e\}$, there exists a unique $y \in Q$ with $\sigma(y) = x$.
> 2. Prove that $(Q, e, \sigma)$ is **not** isomorphic to $(\omega, 0, S|_{\omega})$.
> 3. Construct a non-trivial automorphism of $(Q, e, \sigma)$, and explain how to produce infinitely many distinct automorphisms in $\mathrm{Aut}(Q, e, \sigma)$.

### Problem 4.4.3: Transfer of Peano Axioms Along Isomorphisms and Bijections

> [!abstract] Problem Statement
> 1. Prove that if $(P_1, e_1, \sigma_1)$ is a Peano system and $(P_2, e_2, \sigma_2)$ is a triple satisfying (P1) and (P2) such that $(P_1, e_1, \sigma_1) \cong (P_2, e_2, \sigma_2)$, then $(P_2, e_2, \sigma_2)$ is also a Peano system.
> 2. Let $(P_1, e_1, \sigma_1)$ be a Peano system, let $X$ be any set, and let $f: P_1 \to X$ be a bijection. Prove that there exists a *unique* pair $(e_X, \sigma_X)$ such that $(X, e_X, \sigma_X)$ is a Peano system and $f$ is an isomorphism from $(P_1, e_1, \sigma_1)$ to $(X, e_X, \sigma_X)$.

### Problem 4.4.4: A Proper Peano Subsystem Inside $\omega$

> [!abstract] Problem Statement
> Define $\tau: \omega \to \omega$ by $\tau(n) := S(S(n))$, and let $E$ be the smallest subset of $\omega$ containing $0$ and closed under $\tau$:
> $$
> E := \bigcap \bigl\{X \in \mathcal{P}(\omega) \;\big|\; 0 \in X \land \forall n \in X \, (\tau(n) \in X)\bigr\}.
> $$
> 1. Prove directly that $(E, 0, \tau|_E)$ is a Peano system.
> 2. Describe the unique isomorphism $\Phi: (\omega, 0, S|_{\omega}) \xrightarrow{\sim} (E, 0, \tau|_E)$ by giving its recursion equations and computing $\Phi(0)$, $\Phi(1)$, $\Phi(2)$, and $\Phi(3)$.
> 3. Prove that $1 \notin E$, and conclude that $\omega$ admits a bijection onto a *proper* subset of itself.

### Problem 4.4.5: Failure of Categoricity for Cyclic Systems

> [!abstract] Problem Statement
> Consider the axiom system obtained from (P1)–(P5) by replacing (P3) with its negation, namely:
> $$
> (\neg\mathrm{P3}) \qquad \exists a \in P \, (\sigma(a) = e).
> $$
> 1. Prove that the system (P1), (P2), ($\neg$P3), (P4), (P5) is *not* categorical by exhibiting two non-isomorphic models and rigorously proving that no isomorphism exists between them.
> 2. Let $(P, e, \sigma)$ be any model of (P1), (P2), ($\neg$P3), (P4), (P5). Prove that there exists a unique homomorphism $\Phi: (\omega, 0, S|_{\omega}) \to (P, e, \sigma)$, prove that $\Phi$ is *surjective*, and prove that $\Phi$ is *not* injective.

### Problem 4.4.6: Infinitely Many Pairwise Non-Isomorphic Models of (P1)–(P4)

> [!abstract] Problem Statement
> For each nonzero natural number $k \in \omega \setminus \{0\}$, define the triple $M_k := (\omega \times k, (0, 0), \sigma_k)$ where $\sigma_k(n, i) := (S(n), i)$ for all $n \in \omega$ and $i \in k$.
> 1. Prove that $M_k$ satisfies (P1)–(P4) for every $k \in \omega \setminus \{0\}$, and prove that $M_k$ satisfies (P5) if and only if $k = 1$.
> 2. Prove by induction on $k \in \omega$ that for all $k, \ell \in \omega$, if there exists a bijection $f: k \to \ell$, then $k = \ell$.
> 3. Use Part 2 to prove that for all $k, \ell \in \omega \setminus \{0\}$, we have $M_k \cong M_{\ell}$ if and only if $k = \ell$.

---

# Skeleton Index

## 4.1 Inductive Sets and the von Neumann Construction of $\mathbb{N}$

### The Set-Theoretic Successor and von Neumann's Idea
- Define the set-theoretic successor $S(x)$ of an arbitrary set $x$.
- Justify the existence and uniqueness of $S(x)$ for every set $x$ directly from the axioms of $\mathsf{ZF}$ introduced in Chapter 3.
- Construct the first several von Neumann natural numbers starting from $\emptyset$, and describe the relationship between each natural number $n$ and the natural numbers preceding it.

### Inductive Sets and the Definition of $\omega$
- Define what it means for a set $I$ to be an inductive set.
- Recall the Axiom of Infinity from Chapter 3, and explain why an arbitrary inductive set $I_0$ cannot simply be taken as $\mathbb{N}$.
- Explain why one cannot naively take the intersection of "the set of all inductive sets," and explain how to define $\omega$ legitimately inside $\mathsf{ZF}$ from a fixed inductive set $I_0$.
- State and prove **Theorem 4.1.1 (Existence, Inductiveness, and Minimality of $\omega$)**, including the independence of $\omega$ from the initial choice of $I_0$.
- Explain the identification $\mathbb{N} := \omega$ and how minimality of $\omega$ already yields a proof technique for universal properties of natural numbers.

### Transitivity and Internal Structure of $\omega$
- Define a transitive set, and verify the equivalence of the subset formulation and the element-of-element formulation.
- Distinguish clearly between a transitive set and a transitive relation.
- State and prove **Lemma 4.1.2 (Successor Preserves Transitivity)**.
- State and prove **Theorem 4.1.3 (Fundamental Structural Properties of $\omega$)** concerning the transitivity of elements of $\omega$, the transitivity of $\omega$ itself, and self-membership on $\omega$.
- Identify precisely which $\mathsf{ZF}$ axioms were used in proving Theorems 4.1.1 and 4.1.3, noting which major $\mathsf{ZFC}$ axioms were not required.
- **Worked Example:** Compute $2 = S(S(\emptyset))$ and $3 = S(S(S(\emptyset)))$ explicitly in terms of $\emptyset$, list all elements of $3$, and verify directly from the definition (without citing Theorem 4.1.3) that $3$ is a transitive set.
- **Worked Example:** Using only the minimality of $\omega$ (Theorem 4.1.1), prove that for every $n \in \omega$, either $n = 0$ or there exists $m \in \omega$ such that $n = S(m)$.
- Complete Problems 4.1.1–4.1.6 in Section 4.1 Exercises.

## 4.2 The Peano Axioms and Mathematical Induction

### The Dedekind–Peano Axioms
- Define a Peano system $(P, e, \sigma)$ by stating all five Dedekind–Peano axioms (P1)–(P5).
- Interpret each of the five axioms geometrically in terms of a directed graph of elements and successor arrows, explaining what pathology each axiom eliminates.

### Verification of the Peano Axioms for $(\omega, 0, S|_{\omega})$
- Construct the restricted successor function $S|_{\omega}: \omega \to \omega$ explicitly as a set of ordered pairs, and verify that it satisfies the set-theoretic definition of a function.
- State and prove **Theorem 4.2.1 (The von Neumann System Satisfies the Peano Axioms)**.
- State and prove **Proposition 4.2.2 (Recovering $n$ via Union and an Alternative Proof of (P4))**, and compare the hypotheses used in the two proofs of (P4).

### Mathematical Induction in Practice and Its Second-Order Nature
- Explain how Axiom (P5) justifies proofs by mathematical induction in practice, identifying the roles of Separation, the base case, the inductive hypothesis, and the inductive step.
- Explain why Axiom (P5) is a second-order axiom, and contrast it with the first-order induction axiom schema in $\mathsf{PA}$.
- **Worked Example:** Let $(P, e, \sigma)$ be an arbitrary Peano system. Using *only* the five Peano axioms (P1)–(P5) (and without assuming any set-theoretic representation such as $\omega$), prove that $\sigma(n) \neq n$ for every $n \in P$.
- **Worked Example:** Construct three explicit triples $(P, e, \sigma)$—built purely from sets already available in Chapter 3 and Section 4.1—demonstrating that:
  1. **(P3)** does not follow from (P1), (P2), (P4), (P5);
  2. **(P4)** does not follow from (P1), (P2), (P3), (P5);
  3. **(P5)** does not follow from (P1), (P2), (P3), (P4).
- Complete Problems 4.2.1–4.2.6 in Section 4.2 Exercises.

## 4.3 The Recursion Theorem

### The Simple Recursion Theorem
- Explain why writing recursive equations for a function does not automatically constitute a valid set-theoretic definition in $\mathsf{ZF}$, and distinguish the role of mathematical induction from that of recursion.
- State and prove **Theorem 4.3.1 (Simple Recursion Theorem)** for an arbitrary Peano system $(P, e, \sigma)$.
- Analyze the proof of Theorem 4.3.1 to identify the exact role played by each of (P3), (P4), and (P5).
- Compare the two main proof strategies discussed for establishing the Simple Recursion Theorem.

### Parametric and Primitive Recursion
- Motivate the need for both index dependence and parameter dependence beyond Simple Recursion.
- State and prove **Theorem 4.3.2 (Parametric / Primitive Recursion Theorem)** from Simple Recursion, verifying that the assembled function exists as a set in $\mathsf{ZF}$.
- Explain how Parametric Recursion will be used in Chapter 5 to define the fundamental arithmetic operations on $\omega$.
- **Worked Example:** Return to the three countermodels $(P_1, e_1, \sigma_1)$, $(P_2, e_2, \sigma_2)$, and $(P_3, e_3, \sigma_3)$ from Section 4.2 (violating (P3), (P4), and (P5) respectively). Take the target triple $(A, a, g) := (\omega, 0, S|_{\omega})$.
  1. Prove that for both $(P_1, e_1, \sigma_1)$ and $(P_2, e_2, \sigma_2)$, there exists **no** function $f$ satisfying $f(e_i) = 0$ and $f(\sigma_i(n)) = S(f(n))$ for all $n \in P_i$.
  2. Prove that for $(P_3, e_3, \sigma_3)$, a function $f: P_3 \to \omega$ satisfying $f(e_3) = 0$ and $f(\sigma_3(n, i)) = S(f(n, i))$ *does* exist, yet **uniqueness fails** (in fact, there are infinitely many distinct solutions).
- **Worked Example:** Let $A$ be a set and let $g: A \to A$ be a function.
  1. Using the Simple Recursion Theorem on the function space $A^A$, define the $n$-fold iterate $g^n: A \to A$ for every $n \in \omega$ so that $g^0 = \mathrm{id}_A$ and $g^{S(n)} = g \circ g^n$.
  2. Prove by induction that $g^{S(n)} = g^n \circ g$ for all $n \in \omega$.
  3. Prove that for every fixed $a \in A$, if $f_a: \omega \to A$ is the unique function given by Simple Recursion with $f_a(0) = a$ and $f_a(S(n)) = g(f_a(n))$, then $f_a(n) = g^n(a)$ for all $n \in \omega$.
- Complete Problems 4.3.1–4.3.6 in Section 4.3 Exercises.

## 4.4 Categoricity of Second-Order Peano Systems

### Homomorphisms and Isomorphisms of Peano Systems
- Define a homomorphism, an isomorphism, and an automorphism for triples $(P, e, \sigma)$ satisfying (P1) and (P2).
- State and prove **Lemma 4.4.1 (Basic Properties of Homomorphisms and Isomorphisms)**.

### Dedekind's Categoricity Theorem
- State and prove **Theorem 4.4.2 (Dedekind's Categoricity Theorem)**.
- Explain the philosophical and structuralist significance of combining Theorem 4.2.1 with Theorem 4.4.2.

### Second-Order Categoricity Versus First-Order Non-Standard Models
- Reconcile Dedekind's Categoricity Theorem with the Compactness and Löwenheim–Skolem Theorems from Chapter 2, identifying precisely where the proofs in Sections 4.3 and 4.4 rely on second-order quantification in (P5).
- Compare the metamathematical properties of second-order Peano systems with those of first-order Peano Arithmetic ($\mathsf{PA}$).
- **Worked Example:** Recall Zermelo's successor operation $S_Z(x) := \{x\}$ from Problem 4.1.3. Without assuming any extra axiom of infinity for $S_Z$, construct the set of Zermelo natural numbers
  $$
  \omega_Z = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\{\{\emptyset\}\}\}, \dots\}
  $$
  rigorously inside $\mathsf{ZF}$ using the Axiom Schema of Replacement from Chapter 3. Then verify that $(\omega_Z, \emptyset, S_Z|_{\omega_Z})$ is a Peano system, and exhibit the unique isomorphism $\Phi: (\omega, 0, S|_{\omega}) \xrightarrow{\sim} (\omega_Z, \emptyset, S_Z|_{\omega_Z})$.
- **Worked Example:**
  1. Prove that every Peano system $(P, e, \sigma)$ is **rigid**, meaning its only automorphism is the identity map: $\mathrm{Aut}(P, e, \sigma) = \{\mathrm{id}_P\}$.
  2. Consider the two structures
     $$
     P_1 := \omega \times \{0, 1\}, \quad e_1 := (0, 0), \quad \sigma_1(n, i) := (S(n), i),
     $$
     and
     $$
     P_2 := \omega \times \{0, 1, 2\}, \quad e_2 := (0, 0), \quad \sigma_2(n, i) := (S(n), i).
     $$
     Prove that $(\omega, 0, S|_{\omega})$, $(P_1, e_1, \sigma_1)$, and $(P_2, e_2, \sigma_2)$ all satisfy (P1)–(P4), yet are **pairwise non-isomorphic**, and prove that $(P_2, e_2, \sigma_2)$ is *not* rigid by constructing a non-trivial automorphism of $(P_2, e_2, \sigma_2)$.
- Complete Problems 4.4.1–4.4.6 in Section 4.4 Exercises.
