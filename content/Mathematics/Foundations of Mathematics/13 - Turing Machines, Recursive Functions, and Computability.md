# Chapter 13: Turing Machines, Recursive Functions, and Computability

In the earlier chapters of this book, we built the formal syntax and semantics of first-order logic, grounded mathematics inside $\mathsf{ZFC}$, constructed the classical number systems from $\mathbb{N}$ to $\mathbb{C}$, and began examining formal arithmetic. Throughout that journey, we relied informally on a deeply familiar word: *algorithm*, or *effective procedure*. We said that you can effectively check whether a string of symbols is a well-formed formula, effectively carry out Euclidean division, or effectively verify whether a finite sequence of formulas is a valid Hilbert proof in $\mathcal{H}_1$.

As long as we only want to *display* an algorithm—to prove that a task *can* be done mechanically—an intuitive description is often enough. You write down the steps, verify they always terminate with the right answer, and move on. Everything changes the moment you want to prove a **negative** theorem: that *no algorithm can possibly exist* to solve a given problem. In 1928, David Hilbert and Wilhelm Ackermann posed the *Entscheidungsproblem* (the Decision Problem): does there exist an algorithm that takes any first-order sentence $\varphi$ and decides, in finitely many mechanical steps, whether $\varphi$ is logically valid? To answer "no"—as Alonzo Church and Alan Turing independently did in 1936—you cannot rely on vague intuitions about what "mechanical computation" means. You must capture the very notion of computability inside a razor-sharp mathematical definition.

Remarkably, two radically different definitions emerged in the 1930s:

1. **The Mechanical Model (Turing Machines):** Alan Turing analyzed what a human calculator actually does with pencil, scratch paper, and a finite list of rules. Stripping away every inessential detail left an astonishingly austere abstract device—a finite-state controller reading and writing symbols along an unbounded strip of tape.
2. **The Algebraic Model ($\mu$-Recursive Functions):** Building on Dedekind's recursion theorem and Gödel's 1931 arithmetization of syntax, Stephen Cole Kleene (following Gödel and Jacques Herbrand) defined computable functions from the ground up as a closure of elementary arithmetic operations under composition, primitive recursion, and unbounded search.

The miracle of computability theory is that these two utterly dissimilar worlds define the **exact same class of functions**. In this chapter, we construct both frameworks from scratch, prove the first absolute limitations on mechanical reasoning (the Halting Problem, Post's Theorem, Recursive Inseparability, Rice's Theorem, and the Busy Beaver function), prove the exact equivalence of Turing computability and $\mu$-recursiveness via Kleene's Normal Form Theorem, and uncover self-reference in computation through Kleene's Recursion Theorem. Every major bridge to the arithmetization of syntax (Chapter 14) and Gödel's Incompleteness Theorems (Chapter 15) is forged right here.

---

# 13.1 Turing Machines and Mechanical Computation

Before we build a machine, we need the right mathematical language for what a machine *computes*. Unlike functions in calculus or primitive set theory, a mechanical procedure handed an input $\vec{x} \in \mathbb{N}^k$ is not guaranteed to finish. It might fall into an endless loop, running forever without ever returning an answer. Rather than pretending non-terminating computations do not happen, computability theory puts **partial functions** front and center.

## Partial Functions and Kleene Equality

> [!abstract] Definition: Partial Function, Convergence, Divergence, and Kleene Equality
> Let $k \ge 1$. A **partial function** $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is a function whose domain $\mathrm{dom}(f)$ is a (possibly proper, possibly empty) subset of $\mathbb{N}^k$ and whose codomain is $\mathbb{N}$.
> - If $\vec{x} \in \mathrm{dom}(f)$, we say that $f$ **converges** (or **is defined**) on $\vec{x}$, written $f(\vec{x})\downarrow$. If its value is $y \in \mathbb{N}$, we write $f(\vec{x})\downarrow = y$ (or simply $f(\vec{x}) = y$).
> - If $\vec{x} \notin \mathrm{dom}(f)$, we say that $f$ **diverges** (or **is undefined**) on $\vec{x}$, written $f(\vec{x})\uparrow$.
> - If $\mathrm{dom}(f) = \mathbb{N}^k$, we call $f$ a **total function** and write $f: \mathbb{N}^k \to \mathbb{N}$.
> - Given two partial functions $f, g: \mathbb{N}^k \rightharpoonup \mathbb{N}$ and $\vec{x} \in \mathbb{N}^k$, **Kleene equality** (or **strong equality**), written
>   $$
>   f(\vec{x}) \simeq g(\vec{x}),
>   $$
>   means that either *both* $f(\vec{x})\uparrow$ and $g(\vec{x})\uparrow$, or *both* converge to the same natural number $y \in \mathbb{N}$. We write $f = g$ (as partial functions) to mean that $f(\vec{x}) \simeq g(\vec{x})$ for all $\vec{x} \in \mathbb{N}^k$.

Notice why Kleene equality $\simeq$ is indispensable. Ordinary equality $f(x) = g(x)$ is ambiguous when one or both sides fail to denote a number, whereas $f(x) \simeq g(x)$ states cleanly that the two expressions have identical definedness behavior and identical values whenever defined. Notice also how **composition of partial functions** behaves: given $g: \mathbb{N}^m \rightharpoonup \mathbb{N}$ and $h_1, \dots, h_m: \mathbb{N}^k \rightharpoonup \mathbb{N}$, the composite partial function
$$
f(\vec{x}) \simeq g\bigl(h_1(\vec{x}), \dots, h_m(\vec{x})\bigr)
$$
is **strict**—that is, $f(\vec{x})\downarrow = z$ if and only if *every* $h_j(\vec{x})\downarrow = y_j$ ($1 \le j \le m$) *and* $g(y_1, \dots, y_m)\downarrow = z$. Even if $g$ ignores one of its arguments (say $g(u, v) = 0$), the composition $g(h_1(x), h_2(x))$ diverges whenever $h_1(x)\uparrow$ or $h_2(x)\uparrow$, because mechanically evaluating the arguments before feeding them to $g$ will stall on any divergent subcomputation.

## Formal Definition of a Turing Machine

Imagine a mathematician working through a long calculation on a strip of paper divided into discrete squares. At any instant, the mathematician can only focus on a single square, read the symbol written there, consult a finite lookup table of rules based on their current "state of mind" and the scanned symbol, possibly overwrite that square, shift focus one square left or right, and update their state of mind. Whenever they run out of paper at either end, an assistant glues on a fresh blank square—so the paper behaves as a two-way infinite tape indexed by $\mathbb{Z}$, though at any finite stage only finitely many squares are non-blank.

Turing formalized this exact picture as follows.

> [!abstract] Definition: Deterministic Single-Tape Turing Machine
> A **(deterministic single-tape, two-way infinite) Turing machine** is a 6-tuple
> $$
> M = (Q, \Gamma, \sqcup, \delta, q_0, q_{\mathrm{halt}})
> $$
> where:
> 1. $Q$ is a finite, nonempty set of **internal states**;
> 2. $\Gamma$ is a finite **tape alphabet** containing two distinct distinguished symbols: the **blank symbol** $\sqcup \in \Gamma$ and the **tally stroke** $1 \in \Gamma$ ($\sqcup \neq 1$);
> 3. $q_0 \in Q$ is the **start state** and $q_{\mathrm{halt}} \in Q$ is the **halting state**;
> 4. $\delta: (Q \setminus \{q_{\mathrm{halt}}\}) \times \Gamma \rightharpoonup Q \times \Gamma \times \{L, R\}$ is the partial **transition function**, where $L$ denotes a left shift and $R$ denotes a right shift.

Notice that $\delta$ is intentionally undefined on $q_{\mathrm{halt}}$: once the machine enters $q_{\mathrm{halt}}$, no further transitions are possible and the computation terminates cleanly. What does a snapshot of the machine look like at a given moment?

> [!abstract] Definition: Configuration, Computation Step, and Halting
> Let $M = (Q, \Gamma, \sqcup, \delta, q_0, q_{\mathrm{halt}})$ be a Turing machine.
> 1. A **tape contents** is a function $\tau: \mathbb{Z} \to \Gamma$ with finite non-blank support: the set $\{z \in \mathbb{Z} \mid \tau(z) \neq \sqcup\}$ is finite.
> 2. A **configuration** (or **instantaneous description**) of $M$ is a triple $C = (q, \tau, h)$, where $q \in Q$ is the current state, $\tau$ is the tape contents, and $h \in \mathbb{Z}$ is the **head position**.
> 3. We write $C \vdash_M C'$ (the **one-step transition relation**) if $C = (q, \tau, h)$ with $q \neq q_{\mathrm{halt}}$, $(q, \tau(h)) \in \mathrm{dom}(\delta)$, $\delta(q, \tau(h)) = (q', a', D)$, and $C' = (q', \tau', h')$ where:
>    - $\tau'(h) = a'$ and $\tau'(z) = \tau(z)$ for all $z \in \mathbb{Z} \setminus \{h\}$;
>    - $h' = h - 1$ if $D = L$, and $h' = h + 1$ if $D = R$.
> 4. The **multi-step computation relation** $\vdash_M^*$ is the reflexive transitive closure of $\vdash_M$: $C \vdash_M^* C'$ iff there exists a finite sequence of configurations $C = C_0, C_1, \dots, C_t = C'$ ($t \ge 0$) such that $C_j \vdash_M C_{j+1}$ for all $0 \le j < t$.
> 5. A configuration $C = (q, \tau, h)$ is **halting** if $q = q_{\mathrm{halt}}$. If $C \vdash_M^* C_{\mathrm{end}}$ for a halting configuration $C_{\mathrm{end}}$, we say that $M$ **halts** from $C$.

Because $\delta$ is a (partial) function, every configuration $C$ has at most one successor $C'$ under $\vdash_M$. Thus the computation of $M$ from any starting configuration $C_0$ is a uniquely determined finite or infinite sequence $C_0 \vdash_M C_1 \vdash_M C_2 \vdash_M \cdots$. There are two ways $M$ can fail to reach $q_{\mathrm{halt}}$: either the computation runs forever without repeating or enters an infinite loop, or it arrives at a state $q \neq q_{\mathrm{halt}}$ scanning a symbol $a$ where $\delta(q, a)\uparrow$ (an abnormal stall). In both cases, $M$ never reaches $q_{\mathrm{halt}}$, and we treat the computation as **diverging**.

> [!note] Translation Invariance of Turing Machines
> Because the transition function $\delta$ inspects only the internal state $q$ and the symbol $\tau(h)$—never the numerical cell coordinate $h \in \mathbb{Z}$—Turing machines are completely **translation-invariant**. If we shift a tape $\tau$ and head $h$ by any integer $c \in \mathbb{Z}$ (setting $\tau_c(z) := \tau(z - c)$ and $h_c := h + c$), then $(q, \tau, h) \vdash_M (q', \tau', h')$ if and only if $(q, \tau_c, h_c) \vdash_M (q', \tau'_c, h'_c)$. Consequently, the absolute integer index of a block on the tape never affects a machine's subsequent behavior; only the relative positions of symbols and the head matter.

## Unary Input/Output Convention and Clean Computation

To connect Turing machines to partial functions $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$, we must fix a convention for representing natural numbers on the tape. Recall from our global conventions that $\mathbb{N} = \{0, 1, 2, \dots\}$ includes zero. If we naively represented $n$ by $n$ strokes `1`, then $0$ would be represented by the empty block—completely indistinguishable from blank tape! A machine handed the tuple $(2, 0, 3)$ would see $11 \sqcup \sqcup 111$ and would have no clean way to distinguish two blank separators from a zero argument or the empty region beyond the input.

The remedy is standard and completely eliminates this ambiguity: represent $n \in \mathbb{N}$ by the block $1^{n+1}$ of **$n + 1$ consecutive strokes**. Thus $0$ is encoded as $1$, $1$ is encoded as $11$, $2$ is encoded as $111$, and so on. Every natural number—including $0$—occupies a nonempty contiguous block of `1`s, so single blanks $\sqcup$ serve unambiguously as separators between arguments.

> [!abstract] Definition: Standard Configurations and Turing-Computable Functions
> Let $k \ge 1$ and $\vec{n} = (n_1, \dots, n_k) \in \mathbb{N}^k$.
> 1. The **standard initial configuration** of $M$ on input $\vec{n}$ is $C_{\mathrm{init}}(\vec{n}) = (q_0, \tau_{\vec{n}}, 0)$, where $\tau_{\vec{n}}$ places the string
>    $$
>    1^{n_1 + 1} \sqcup 1^{n_2 + 1} \sqcup \cdots \sqcup 1^{n_k + 1}
>    $$
>    in consecutive cells starting at cell $0$, with $\sqcup$ in all other cells, and the head at cell $0$ (the leftmost `1` of $1^{n_1 + 1}$). We often depict a configuration by underlining the scanned cell, e.g., $\cdots \sqcup \underline{1} 1^{n_1} \sqcup 1^{n_2+1} \cdots$.
> 2. Given any halting tape $\tau$, its **output value** is
>    $$
>    \mathrm{val}(\tau) := \max\!\bigl(0, \, \#\{z \in \mathbb{Z} \mid \tau(z) = 1\} - 1\bigr).
>    $$
> 3. A halting configuration $(q_{\mathrm{halt}}, \tau, h)$ is in **clean (standard) output format** for $m \in \mathbb{N}$ if $\tau(z) = 1$ for $h \le z \le h + m$ and $\tau(z) = \sqcup$ for all other $z \in \mathbb{Z}$—that is, the entire tape consists of a single contiguous block $1^{m+1}$ beginning at the head position $h$. Note that for a clean output configuration, $\mathrm{val}(\tau) = (m + 1) - 1 = m$.
> 4. A Turing machine $M$ **computes** a partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ if for every $\vec{n} \in \mathbb{N}^k$:
>    - $f(\vec{n})\downarrow$ if and only if $M$ halts from $C_{\mathrm{init}}(\vec{n})$;
>    - whenever $C_{\mathrm{init}}(\vec{n}) \vdash_M^* (q_{\mathrm{halt}}, \tau, h)$, we have $\mathrm{val}(\tau) = f(\vec{n})$.
>    If in addition every halting configuration reached from $C_{\mathrm{init}}(\vec{n})$ is in clean output format for $f(\vec{n})$, we say that $M$ **cleanly computes** $f$.
> 5. A partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is **Turing-computable** if there exists a Turing machine $M$ that computes $f$.

Why do we distinguish general output $\mathrm{val}(\tau)$ from **clean** output? Two reasons that fit together like clockwork. On the one hand, when we enumerate *all* Turing machines in Section 13.2 and arithmetize them in Section 13.4, an arbitrary machine might leave stray symbols or scattered `1`s on the tape when it halts; defining $\mathrm{val}(\tau)$ guarantees that *every* halting computation assigns a well-defined natural number output. On the other hand, when we *build* complex machines by wiring smaller machines together, clean output format is priceless: because of translation invariance, if $M_1$ cleanly outputs $m$ (leaving $\underline{1} 1^m$ surrounded by blanks), then feeding $M_1$'s halting state directly into $M_2$'s start state starts $M_2$ in a genuine standard initial configuration for $m$!

Does restricting to clean machines reduce the class of computable functions? Not at all—as we now prove.

> [!theorem] Proposition 13.1.1 (Clean Output Normalization Lemma)
> Every Turing-computable partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is cleanly computed by some Turing machine $M^*$.

**Proof:** Let $M = (Q, \Gamma, \sqcup, \delta, q_0, q_{\mathrm{halt}})$ compute $f$. At first glance you might think we can simply let $M$ finish and then sweep the tape to gather all `1`s into one block. Wait—how would a cleanup routine scanning an *infinite* tape know when it has seen the leftmost and rightmost `1`s? If it walks out into the blank infinity looking for more `1`s, it will never know when to stop!

The trick is to keep track of the entire visited region *during* $M$'s execution using two fresh boundary markers $\triangleleft, \triangleright \notin \Gamma$. Set $\Gamma^* := \Gamma \cup \{\triangleleft, \triangleright\}$ and construct $M^*$ in three phases:

1. **Phase 0 (Bracketing the Input):** Starting at cell $0$ on $1^{n_1+1} \sqcup \cdots \sqcup 1^{n_k+1}$, $M^*$ steps left onto cell $-1$, writes $\triangleleft$, steps back to cell $0$, scans right across the $k$ input blocks separated by single blanks (since $k$ is a fixed constant, $M^*$ simply counts $k$ blocks in its finite state control), writes $\triangleright$ on the blank cell immediately to the right of the $k$-th block, and walks left back to $\triangleleft$ and one step right onto cell $0$, entering $M$'s start state $q_0$.
2. **Phase 1 (Bounded-Window Simulation):** $M^*$ executes the transitions of $M$ whenever scanning a symbol in $\Gamma$. Whenever a transition of $M$ moves the head onto $\triangleleft$, $M^*$ interrupts: it overwrites $\triangleleft$ with $\sqcup$, moves one cell left, writes $\triangleleft$, moves one cell right back onto that fresh $\sqcup$, and resumes $M$'s current state. Symmetrically, whenever the head moves onto $\triangleright$, $M^*$ overwrites $\triangleright$ with $\sqcup$, moves one cell right, writes $\triangleright$, moves one cell left onto that fresh $\sqcup$, and resumes. By induction on the number of simulated steps, $M^*$ simulates $M$ identically on every step, and every non-blank cell ever touched lies strictly between $\triangleleft$ and $\triangleright$.
3. **Phase 2 (Cleanup on Halting):** Instead of halting when $M$ transitions to $q_{\mathrm{halt}}$, $M^*$ enters a cleanup state. It walks left to $\triangleleft$, then scans rightward from $\triangleleft$ toward $\triangleright$:
   - Every symbol $a \in \Gamma \setminus \{\sqcup, 1\}$ is immediately erased to $\sqcup$.
   - Every `1` encountered is compacted leftward using one extra temporary marker $\bullet \notin \Gamma^*$: overwrite the `1` with $\bullet$, walk left to $\triangleleft$, scan right past any already-compacted `1`s to the first $\sqcup$ and write `1`, walk right back to $\bullet$, overwrite $\bullet$ with $\sqcup$, and continue scanning right toward $\triangleright$.
   - When $\triangleright$ is reached, erase $\triangleright$ to $\sqcup$, walk left back to $\triangleleft$, erase $\triangleleft$ to $\sqcup$, and step one cell right. If that cell contains `1`, the tape now holds a single contiguous block $1^c$ ($c \ge 1$) of all `1`s that $M$ produced, with the head on the leftmost `1`; halt in $q_{\mathrm{halt}}^*$. If that cell contains $\sqcup$ (meaning $M$ left zero `1`s on the tape, so $\mathrm{val}(\tau) = 0$), write `1` on that cell, step left and back right onto it, and halt in $q_{\mathrm{halt}}^*$.

In every halting case, $M^*$ reaches $q_{\mathrm{halt}}^*$ with a single contiguous block $1^{\mathrm{val}(\tau) + 1}$ starting at the head and blanks everywhere else; if $M$ does not reach $q_{\mathrm{halt}}$, $M^*$ never enters Phase 2 and therefore diverges as well. Hence $M^*$ cleanly computes $f$. $\blacksquare$

What about the size of the tape alphabet $\Gamma$? In constructing $M^*$ above, we freely added extra symbols $\triangleleft, \triangleright, \bullet$. Does enlarging the tape alphabet beyond the bare minimum $\{\sqcup, 1\}$ give a Turing machine extra computational power? Again, the answer is no, and proving this now will pay huge dividends when we study the Busy Beaver function in Section 13.2.

> [!theorem] Proposition 13.1.2 (Binary Alphabet Lemma)
> Every Turing-computable partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is cleanly computed by a **binary Turing machine**, that is, a Turing machine whose tape alphabet is simply $\Gamma = \{\sqcup, 1\}$.

**Proof:** By Proposition 13.1.1, let $M = (Q, \Gamma, \sqcup, \delta, q_0, q_{\mathrm{halt}})$ cleanly compute $f$. Choose an integer $b \ge 3$ large enough that $2^b \ge |\Gamma| + 3$. We encode each symbol of $\Gamma$ as a unique $b$-cell binary block in $\{\sqcup, 1\}^b$: assign $\sqcup \mapsto \sqcup^b$, assign $1 \mapsto 1\sqcup^{b-1}$, reserve two temporary delimiter blocks $M_{\mathrm{bar}} := 1^b$ and $M_{\mathrm{sep}} := 11\sqcup^{b-2}$, and assign the remaining symbols of $\Gamma \setminus \{\sqcup, 1\}$ to distinct unused blocks in $\{\sqcup, 1\}^b$. We build a binary machine $M_{\mathrm{bin}}$ operating in three phases:

1. **Phase 0 (Encoding the Input):** Starting at cell $0$ on $1^{n_1+1} \sqcup \cdots \sqcup 1^{n_k+1}$, $M_{\mathrm{bin}}$ scans right across the $k$ input blocks (tracked in finite state) and writes $\sqcup M_{\mathrm{bar}}$ immediately after block $k$, then walks left across all $k$ blocks back to cell $0$. For each block $j = 1, \dots, k$ in turn, $M_{\mathrm{bin}}$ erases the leftmost remaining `1` of block $j$, checks whether the next cell is `1` or $\sqcup$ (detecting whether block $j$ is finished), walks right across the remaining unconsumed blocks past $M_{\mathrm{bar}}$ (counting the exact number of remaining separating blanks via state $j$), advances in $b$-cell strides past already-written encoded blocks ($1\sqcup^{b-1}$ and $M_{\mathrm{sep}}$) to the first $\sqcup^b$, and writes $1\sqcup^{b-1}$ (followed by $M_{\mathrm{sep}}$ if block $j < k$ just finished). It then returns left in $b$-cell strides to $M_{\mathrm{bar}}$ (unambiguously recognized since $1^b$ never appears to its right) and back to the leftmost remaining `1`. Once block $k$ is exhausted, $M_{\mathrm{bin}}$ erases $M_{\mathrm{bar}}$, sweeps right in $b$-cell strides converting the $k - 1$ occurrences of $M_{\mathrm{sep}}$ to $\sqcup^b$ until reaching the end of encoded block $k$, and returns to the first cell of the encoded input.
2. **Phase 1 (Block-by-Block Simulation):** Each cell $z$ of $M$'s tape is represented by the $b$-cell block $[bz, bz + b - 1]$ of $M_{\mathrm{bin}}$'s tape, with $M_{\mathrm{bin}}$ positioned at the leftmost bit of the active block. To simulate one step of $M$ from state $q$: $M_{\mathrm{bin}}$ scans right across the $b$ cells of the current block, recording all $b$ bits in its finite state control (identifying the encoded symbol $a \in \Gamma$), determines $\delta(q, a) = (q', a', D)$, walks back left across the $b$ cells overwriting them with the $b$-bit code of $a'$, and shifts $b$ cells left (if $D = L$) or $b$ cells right (if $D = R$) to enter the start of the neighboring block in state $q'$.
3. **Phase 2 (Decoding Clean Output):** Because $M$ is clean, when $M$ reaches $q_{\mathrm{halt}}$ its tape consists solely of $r = f(\vec{n}) + 1 \ge 1$ consecutive encoded `1`-blocks ($1\sqcup^{b-1}$ repeated $r$ times), with the head at cell $0$ of the first block and blanks everywhere else. To compact these $r$ strokes into $r$ adjacent cells without losing track of the last block, $M_{\mathrm{bin}}$ uses a $b$-cell lookahead:
   - First, from cell $0$ (keeping the initial `1` in place), step right $b$ cells to cell $b$. If cell $b$ is $\sqcup$ (so $r = 1$), step left $b$ cells back to cell $0$ and halt! If cell $b$ is `1`, enter the compaction loop at cell $b$.
   - **Compaction loop** (head on the leftmost uncompacted `1`, at cell $tb$ for some $t \ge 1$, while cells $0, \dots, t - 1$ hold `1` and cells $t, \dots, tb - 1$ are $\sqcup$): peek $b$ cells right at cell $(t + 1)b$.
     - If cell $(t + 1)b$ is `1`, step left $b$ cells back to cell $tb$, erase it to $\sqcup$, scan left across blanks to cell $t - 1$ (the rightmost `1` of the compacted prefix), step right to cell $t$, write `1`, and scan right across blanks to the guaranteed `1` at cell $(t + 1)b$; repeat the loop.
     - If cell $(t + 1)b$ is $\sqcup$, this is the final `1`: step left $b$ cells back to cell $tb$, erase it to $\sqcup$, scan left across blanks to cell $t - 1$, step right to cell $t$, write `1`, scan left across all `1`s to cell $-1$, step right onto cell $0$, and halt in $q_{\mathrm{halt}}^{\mathrm{bin}}$.

The final tape holds $1^r = 1^{f(\vec{n})+1}$ at cells $0, \dots, r - 1$ with the head at cell $0$ and blanks elsewhere, so $M_{\mathrm{bin}}$ cleanly computes $f$. $\blacksquare$

## Explicit Machine Constructions and Modular Composition

Now let us get our hands dirty and actually build several foundational Turing machines with complete transition tables and correctness proofs. Doing so gives you genuine mechanical intuition—and directly supplies the base machines we will need in Section 13.4 to prove Kleene's Equivalence Theorem.

### The Zero, Successor, and Projection Machines

**1. The Zero Machine $M_Z$** (cleanly computes $Z(n) = 0$):
Take $Q = \{q_0, q_1, q_{\mathrm{halt}}\}$ and $\Gamma = \{\sqcup, 1\}$, with transition table:

| State | Read $\sqcup$ | Read $1$ |
| :--- | :--- | :--- |
| $q_0$ | $(q_1, 1, L)$ | $(q_0, \sqcup, R)$ |
| $q_1$ | $(q_{\mathrm{halt}}, \sqcup, R)$ | — |

Let us check correctness on any input $1^{n+1}$ ($n \ge 0$) occupying cells $0, \dots, n$ with head at cell $0$. In state $q_0$, the machine sweeps rightward across cells $0, 1, \dots, n$, erasing every `1` to $\sqcup$. At cell $n + 1$, it reads $\sqcup$, writes a single `1` in cell $n + 1$, and steps left onto the blank at cell $n$ in state $q_1$. In state $q_1$, it reads $\sqcup$ and steps right back onto cell $n + 1$ in $q_{\mathrm{halt}}$. The resulting tape contains a single `1` at cell $n + 1$ with all other cells blank and the head at cell $n + 1$—the clean output representation of $0$.

**2. The Successor Machine $M_S$** (cleanly computes $S(n) = n + 1$):
Take $Q = \{q_0, q_1, q_2, q_{\mathrm{halt}}\}$ and $\Gamma = \{\sqcup, 1\}$, with transition table:

| State | Read $\sqcup$ | Read $1$ |
| :--- | :--- | :--- |
| $q_0$ | — | $(q_1, 1, L)$ |
| $q_1$ | $(q_2, 1, L)$ | — |
| $q_2$ | $(q_{\mathrm{halt}}, \sqcup, R)$ | — |

On input $1^{n+1}$ in cells $0, \dots, n$ with head at cell $0$: $q_0$ steps left onto the blank at cell $-1$ ($q_1$); $q_1$ writes a fresh `1` at cell $-1$ and steps left to cell $-2$ ($q_2$); $q_2$ reads $\sqcup$ and steps right onto cell $-1$ in $q_{\mathrm{halt}}$. In just three steps—regardless of how large $n$ is!—the tape contains $1^{n+2}$ in cells $-1, 0, \dots, n$ with the head on the leftmost `1` at cell $-1$.

**3. The Projection Machine $M_{P_i^k}$** ($1 \le i \le k$, cleanly computes $P_i^k(n_1, \dots, n_k) = n_i$):
Take $\Gamma = \{\sqcup, 1\}$ and states $\{e_1, \dots, e_{i-1}, s_0, f_{i+1}, \dots, f_k, b_1, b_2, q_{\mathrm{halt}}\}$ (starting in $e_1$ if $i > 1$, or in $s_0$ if $i = 1$):
- **Erase blocks $1, \dots, i - 1$:** For each $1 \le r \le i - 1$, $\delta(e_r, 1) = (e_r, \sqcup, R)$ and $\delta(e_r, \sqcup) = (e_{r+1}, \sqcup, R)$ (where $e_i := s_0$).
- **Preserve block $i$:** $\delta(s_0, 1) = (s_0, 1, R)$; if $i < k$, set $\delta(s_0, \sqcup) = (f_{i+1}, \sqcup, R)$, whereas if $i = k$, set $\delta(s_0, \sqcup) = (b_2, \sqcup, L)$ directly.
- **Erase blocks $i + 1, \dots, k$ (when $i < k$):** For each $i + 1 \le r \le k$, $\delta(f_r, 1) = (f_r, \sqcup, R)$; for $r < k$, set $\delta(f_r, \sqcup) = (f_{r+1}, \sqcup, R)$, and for $r = k$, set $\delta(f_k, \sqcup) = (b_1, \sqcup, L)$.
- **Return to the leftmost `1` of block $i$:** $\delta(b_1, \sqcup) = (b_1, \sqcup, L)$, $\delta(b_1, 1) = (b_2, 1, L)$; $\delta(b_2, 1) = (b_2, 1, L)$, $\delta(b_2, \sqcup) = (q_{\mathrm{halt}}, \sqcup, R)$.

Tracing the four phases shows that blocks $1, \dots, i - 1$ and $i + 1, \dots, k$ are completely erased, block $i$ ($1^{n_i + 1}$) is left intact, and the head returns to the leftmost `1` of block $i$ before entering $q_{\mathrm{halt}}$.

### The Copier and Addition Machines

**4. The Copier Machine $M_{\mathrm{copy}}$:**
Given a single input $1^{n+1}$ at cells $0, \dots, n$ with head at cell $0$, $M_{\mathrm{copy}}$ produces the duplicated pair $1^{n+1} \sqcup 1^{n+1}$ with all other cells blank and the head back at cell $0$. Using an auxiliary marker $X$ (so $\Gamma = \{\sqcup, 1, X\}$) and states $\{q_0, q_1, q_2, q_3, q_4, q_5, q_{\mathrm{halt}}\}$:

| State | Read $\sqcup$ | Read $1$ | Read $X$ |
| :--- | :--- | :--- | :--- |
| $q_0$ | $(q_5, \sqcup, L)$ | $(q_1, X, R)$ | — |
| $q_1$ | $(q_2, \sqcup, R)$ | $(q_1, 1, R)$ | — |
| $q_2$ | $(q_3, 1, L)$ | $(q_2, 1, R)$ | — |
| $q_3$ | $(q_4, \sqcup, L)$ | $(q_3, 1, L)$ | — |
| $q_4$ | — | $(q_4, 1, L)$ | $(q_0, X, R)$ |
| $q_5$ | $(q_{\mathrm{halt}}, \sqcup, R)$ | — | $(q_5, 1, L)$ |

Look how cleanly the invariant works. After $j$ iterations ($0 \le j \le n + 1$), the tape reads $X^j 1^{n+1-j} \sqcup 1^j$ with the head at cell $j$ in state $q_0$. While $j < n + 1$, $q_0$ marks cell $j$ as $X$, $q_1$ crosses the remaining unmarked `1`s and the separating $\sqcup$, $q_2$ crosses the $j$ already-copied `1`s and writes a new `1` at the first blank, $q_3$ returns left across the copied `1`s and the separating $\sqcup$, and $q_4$ returns left across the unmarked `1`s to the rightmost $X$ and steps right to cell $j + 1$ in $q_0$. When $j = n + 1$, cell $n + 1$ is $\sqcup$, so $q_0$ enters $q_5$, which sweeps leftward restoring every $X$ back to `1`, hits $\sqcup$ at cell $-1$, and steps right onto cell $0$ in $q_{\mathrm{halt}}$.

**5. The Addition Machine $M_{\mathrm{add}}$** (cleanly computes $(n_1, n_2) \mapsto n_1 + n_2$):
On standard input $1^{n_1+1} \sqcup 1^{n_2+1}$, the tape holds $n_1 + n_2 + 2$ strokes separated by one blank, whereas the clean output $1^{n_1 + n_2 + 1}$ needs $n_1 + n_2 + 1$ contiguous strokes. A remarkably clean strategy is to *fill* the separating blank with a `1`—producing a single contiguous block of $n_1 + n_2 + 3 \ge 3$ strokes—return to the left end, and erase the two leftmost strokes! Since $n_1 + n_2 + 3 \ge 3$, there is always at least one `1` remaining, and stepping right after erasing the second `1` places the head directly on the leftmost `1` of the answer.

Take $Q = \{q_0, q_1, q_2, q_3, q_{\mathrm{halt}}\}$ and $\Gamma = \{\sqcup, 1\}$:

| State | Read $\sqcup$ | Read $1$ |
| :--- | :--- | :--- |
| $q_0$ | $(q_1, 1, L)$ | $(q_0, 1, R)$ |
| $q_1$ | $(q_2, \sqcup, R)$ | $(q_1, 1, L)$ |
| $q_2$ | — | $(q_3, \sqcup, R)$ |
| $q_3$ | — | $(q_{\mathrm{halt}}, \sqcup, R)$ |

Let us watch $M_{\mathrm{add}}$ in action in our first worked example!

> [!example] Example: Step-by-Step Trace of the Addition Machine on $(2, 1)$
> Trace the complete sequence of configurations of $M_{\mathrm{add}}$ starting from the standard initial configuration for $(n_1, n_2) = (2, 1)$, and verify that it halts in clean output format representing $2 + 1 = 3$.

**Solution:**
In our unary convention, $2$ is encoded as $111$ and $1$ is encoded as $11$, so the standard initial configuration $C_0$ places $111 \sqcup 11$ in cells $0, 1, 2, 3, 4, 5$ with the head at cell $0$ (underlined below) and all other cells blank. Writing only cells $-1$ through $5$ (with cells outside this window always blank), the exact computation proceeds step by step:

$$
\begin{aligned}
C_0 &= (q_0, \; \sqcup \, \underline{1} \, 1 \, 1 \, \sqcup \, 1 \, 1, \; h = 0) \\
&\vdash (q_0, \; \sqcup \, 1 \, \underline{1} \, 1 \, \sqcup \, 1 \, 1, \; h = 1) \\
&\vdash (q_0, \; \sqcup \, 1 \, 1 \, \underline{1} \, \sqcup \, 1 \, 1, \; h = 2) \\
&\vdash (q_0, \; \sqcup \, 1 \, 1 \, 1 \, \underline{\sqcup} \, 1 \, 1, \; h = 3) \\
&\vdash (q_1, \; \sqcup \, 1 \, 1 \, \underline{1} \, 1 \, 1 \, 1, \; h = 2) && \text{(filled cell $3$ with $1$, moved $L$)} \\
&\vdash (q_1, \; \sqcup \, 1 \, \underline{1} \, 1 \, 1 \, 1 \, 1, \; h = 1) \\
&\vdash (q_1, \; \sqcup \, \underline{1} \, 1 \, 1 \, 1 \, 1 \, 1, \; h = 0) \\
&\vdash (q_1, \; \underline{\sqcup} \, 1 \, 1 \, 1 \, 1 \, 1 \, 1, \; h = -1) \\
&\vdash (q_2, \; \sqcup \, \underline{1} \, 1 \, 1 \, 1 \, 1 \, 1, \; h = 0) && \text{(reached left boundary, moved $R$)} \\
&\vdash (q_3, \; \sqcup \, \sqcup \, \underline{1} \, 1 \, 1 \, 1 \, 1, \; h = 1) && \text{(erased cell $0$, moved $R$)} \\
&\vdash (q_{\mathrm{halt}}, \; \sqcup \, \sqcup \, \sqcup \, \underline{1} \, 1 \, 1 \, 1, \; h = 2) && \text{(erased cell $1$, moved $R$, halted)}.
\end{aligned}
$$

When $M_{\mathrm{add}}$ enters $q_{\mathrm{halt}}$ at step 10, the tape contains the single contiguous block $1111 = 1^{3+1}$ in cells $2, 3, 4, 5$, all other cells are blank, and the head sits on cell $2$ (the leftmost `1`). Thus $M_{\mathrm{add}}$ halts cleanly with output $3 = 2 + 1$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 13.1 - Ten Steps of the Unary Addition Machine
> *Follow the head and state of $M_{\mathrm{add}}$ on $(2,1)$ as it fills the separator in $111\sqcup 11$, returns left, and erases two strokes. The animation ends with the head on cell $2$ and four strokes encoding $3$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch13 - Turing Machines, Recursive Functions, and Computability/fig_13_1_unary_addition/fig_13_1_unary_addition.webm`

Now let us build and verify a clean machine whose behavior splits into two cases depending on whether its input is $0$ or positive.

> [!example] Example: A Clean Turing Machine for Truncated Predecessor
> Construct a clean Turing machine $M_{\mathrm{pred}}$ over $\Gamma = \{\sqcup, 1\}$ computing the truncated predecessor function
> $$
> \mathrm{pred}(n) := \max(0, n - 1) = \begin{cases} 0 & \text{if } n = 0, \\ n - 1 & \text{if } n \ge 1, \end{cases}
> $$
> and verify its correctness for all $n \in \mathbb{N}$.

**Solution:**
On standard input $1^{n+1}$ in cells $0, \dots, n$ with head at cell $0$, we need to leave the tape unchanged if $n = 0$ (block length $1$), and shorten the block by one stroke if $n \ge 1$ (block length $\ge 2$). How can the machine tell the difference? Simply step right from cell $0$ to cell $1$ and inspect what is there!
- If cell $1$ contains $\sqcup$, then $n = 0$: step right back left onto cell $0$ and halt immediately.
- If cell $1$ contains `1`, then $n \ge 1$: step back left onto cell $0$, erase cell $0$ to $\sqcup$, and step right onto cell $1$ in $q_{\mathrm{halt}}$.

This translates into a 4-state machine with $Q = \{q_0, q_1, q_2, q_{\mathrm{halt}}\}$ and transition table:

| State | Read $\sqcup$ | Read $1$ |
| :--- | :--- | :--- |
| $q_0$ | — | $(q_1, 1, R)$ |
| $q_1$ | $(q_{\mathrm{halt}}, \sqcup, L)$ | $(q_2, 1, L)$ |
| $q_2$ | — | $(q_{\mathrm{halt}}, \sqcup, R)$ |

Let us check both cases rigorously:
- **Case $n = 0$:** The initial configuration is $(q_0, \underline{1}, h = 0)$ (with $\sqcup$ at all cells $z \neq 0$). We get
  $$
  (q_0, \underline{1}\sqcup, 0) \vdash (q_1, 1\underline{\sqcup}, 1) \vdash (q_{\mathrm{halt}}, \underline{1}\sqcup, 0).
  $$
  The machine halts in $2$ steps with a single `1` at cell $0$ and head at cell $0$—clean output for $0 = \mathrm{pred}(0)$.
- **Case $n \ge 1$:** The initial configuration places $1^{n+1}$ in cells $0, 1, \dots, n$ with head at cell $0$. Since $n \ge 1$, cell $1$ contains `1`. Thus:
  $$
  (q_0, \underline{1} 1 1^{n-1}, 0) \vdash (q_1, 1 \underline{1} 1^{n-1}, 1) \vdash (q_2, \underline{1} 1 1^{n-1}, 0) \vdash (q_{\mathrm{halt}}, \sqcup \underline{1} 1^{n-1}, 1).
  $$
  The machine halts in $3$ steps with $1^n = 1^{(n-1)+1}$ in cells $1, \dots, n$, blanks everywhere else, and the head at cell $1$ (the leftmost `1`)—clean output for $n - 1 = \mathrm{pred}(n)$.

Thus $M_{\mathrm{pred}}$ cleanly computes $\mathrm{pred}(n)$ for every $n \in \mathbb{N}$. $\blacksquare$

### Modular Composition and Protected Workspaces

Writing out raw state tables for complex algorithms would quickly become unbearable—like programming modern software in raw voltage levels. Just as high-level programming composes subroutines, we can wire clean Turing machines together systematically using three simple structural lemmas.

> [!theorem] Lemma 13.1.3 (Modular Composition, Branching, and Loops)
> Let $M_1, M_2$ be Turing machines with disjoint state sets (which can always be achieved by renaming states) and combined tape alphabet $\Gamma := \Gamma_1 \cup \Gamma_2$.
> 1. **Sequential Composition ($M_1; M_2$):** Identifying the halting state $q_{\mathrm{halt}}^{(1)}$ of $M_1$ with the start state $q_0^{(2)}$ of $M_2$ (keeping start state $q_0^{(1)}$ and halting state $q_{\mathrm{halt}}^{(2)}$) produces a Turing machine $M_1; M_2$ that runs $M_1$, and if $M_1$ halts in configuration $(q_{\mathrm{halt}}^{(1)}, \tau, h)$, continues by running $M_2$ from $(q_0^{(2)}, \tau, h)$. In particular, if $M_1$ cleanly computes $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ and $M_2$ cleanly computes $g: \mathbb{N} \rightharpoonup \mathbb{N}$, then $M_1; M_2$ cleanly computes $g \circ f$.
> 2. **Conditional Branching and Looping:** Given any machine $M_{\mathrm{test}}$ and machines $M_{\mathrm{yes}}, M_{\mathrm{no}}$ (with pairwise disjoint state sets), we may add transitions out of $q_{\mathrm{halt}}^{(\mathrm{test})}$ that move left and immediately back right (leaving tape and head unchanged) into $q_0^{(\mathrm{yes})}$ if the scanned symbol belongs to a chosen subset $A \subseteq \Gamma$, and into $q_0^{(\mathrm{no})}$ otherwise. Similarly, routing one branch back to $q_0^{(\mathrm{test})}$ implements a **while-loop** that repeats $M_{\mathrm{test}}$ until the halting symbol satisfies the exit condition.

**Proof:** For sequential composition, since $Q_1$ and $Q_2$ are disjoint apart from identifying $q_{\mathrm{halt}}^{(1)} = q_0^{(2)}$, and $\delta_1$ is undefined on $q_{\mathrm{halt}}^{(1)}$, the union $\delta := \delta_1 \cup \delta_2$ is a well-defined deterministic partial transition function on $(Q_1 \cup Q_2) \setminus \{q_{\mathrm{halt}}^{(2)}\}$. Any computation of $M_1; M_2$ begins in $Q_1$, never leaves $Q_1$ unless $M_1$ reaches $q_{\mathrm{halt}}^{(1)}$, and upon doing so executes $M_2$ from the identical tape and head position. If $M_1$ cleanly computes $f(\vec{n}) = m$, then by translation invariance $(q_0^{(2)}, \tau, h)$ is a shifted standard initial configuration for $m$, so $M_2$ halts cleanly with $g(m)$ iff $g(m)\downarrow$. For branching, since a Turing machine must move $L$ or $R$ on every step, an auxiliary bounce state $q_{\mathrm{bounce}, a}$ per symbol $a \in \Gamma$ moves $R$ from $q_{\mathrm{halt}}^{(\mathrm{test})}$ reading $a$ and moves $L$ back to the exact same cell into the target start state without altering any cell. Looping follows identically by taking the target start state to be $q_0^{(\mathrm{test})}$. $\blacksquare$

What if we want to run a subroutine $M$ on part of the tape while *protecting* saved inputs or intermediate values stored elsewhere on the tape? A clean machine $M$ assumes the cells to the left of its input are infinite blank space; if $M$ wanders left, it could overwrite our saved data! The next lemma gives us a completely general shield.

> [!theorem] Lemma 13.1.4 (Protected Workspace Lemma)
> Let $M = (Q, \Gamma, \sqcup, \delta, q_0, q_{\mathrm{halt}})$ be a clean Turing machine computing $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$, and let $\# \notin \Gamma$ be a fresh barrier symbol. There exists a Turing machine $\widehat{M}$ over alphabet $\Gamma \cup \{\#\}$ with the following behavior: whenever $\widehat{M}$ is started on a tape of the form
> $$
> \text{[arbitrary finite string $w$ to the left of $\#$]} \; \# \; \underline{1} 1^{n_1} \sqcup \cdots \sqcup 1^{n_k + 1} \; \sqcup \sqcup \cdots
> $$
> (with all cells strictly to the right of the $k$-tuple blank, and the head on the leftmost `1` immediately to the right of $\#$):
> - If $f(\vec{n})\uparrow$, then $\widehat{M}$ diverges.
> - If $f(\vec{n})\downarrow = m$, then $\widehat{M}$ halts with the prefix $w\#$ completely untouched in its original cells, followed immediately by $\underline{1} 1^m$ (with the head on the leftmost `1` immediately to the right of $\#$) and $\sqcup$ in all cells further right.

**Proof:** Let $\widehat{M}$ run $M$ verbatim whenever scanning any symbol in $\Gamma$, while also maintaining an expanding right-end marker $\triangleright \notin \Gamma \cup \{\#\}$ (initialized right after the $k$-tuple just as in Proposition 13.1.1) so $\widehat{M}$ always knows the finite right extent of its workspace. Whenever a simulated step of $M$ moves the head left onto $\#$, $\widehat{M}$ pauses $M$ and shifts the entire finite block between $\#$ and $\triangleright$ (inclusive) one cell to the right, writing a fresh $\sqcup$ in the cell immediately to the right of $\#$, then returns to that fresh $\sqcup$ and resumes $M$'s state! In effect, $\widehat{M}$ dynamically inserts blank tape to the right of $\#$ whenever $M$ tries to cross the barrier, so the simulated workspace behaves indistinguishably from a genuine two-way infinite tape to the right of $\#$.

When $M$ enters $q_{\mathrm{halt}}$, because $M$ is clean, the region strictly between $\#$ and $\triangleright$ contains a single contiguous block $1^{m+1}$ surrounded by blanks. $\widehat{M}$ erases $\triangleright$, shifts the block $1^{m+1}$ leftward until its leftmost `1` sits immediately to the right of $\#$ (leaving blanks everywhere to its right), parks the head on that leftmost `1`, and halts. The saved data $w\#$ was never modified. $\blacksquare$

## Glimpsing the Universal Turing Machine

Before concluding Section 13.1, pause and ask a revolutionary question. Every Turing machine we have constructed so far—$M_Z$, $M_S$, $M_{\mathrm{add}}$, $M_{\mathrm{pred}}$—is a *special-purpose* device wired for a single fixed function. Could there exist a **single** Turing machine $U$ capable of simulating *every* Turing machine?

Think about what such a **Universal Turing Machine** would need to do. We would encode the complete finite transition table of an arbitrary machine $M$ as a natural number $e \in \mathbb{N}$ (its "program"), feed the pair $(e, x)$ to $U$ as input, and have $U$ decode $e$, maintain a representation of $M$'s tape, state, and head position, and execute $M$'s transitions one by one on input $x$—halting with $M$'s output if $M(x)$ halts, and running forever if $M(x)$ runs forever.

In 1936, Turing constructed precisely such a machine—laying the conceptual blueprint for the stored-program digital computer, where programs are just data! Rather than wrestling with a sprawling multi-hundred-state transition table right now, we will take an infinitely cleaner route: in Section 13.4, we will arithmetize Turing machine computations via Kleene's Normal Form Theorem, proving in one breathtaking stroke both that every Turing-computable function is $\mu$-recursive *and* that a single Universal Turing Machine exists. First, however, let us see what happens the moment you realize Turing machines can be coded as numbers and fed to one another: we immediately slam headfirst into the absolute limits of computation.

## 13.1 Exercises

### Problem 13.1.1: Stay-Option Moves and Binary-Radix Representation

> [!abstract] Problem Statement
> 1. Suppose we generalize the definition of a Turing machine so that the transition function takes values in $Q \times \Gamma \times \{L, R, S\}$, where $S$ ("stay") leaves the head position unchanged ($h' = h$). Prove rigorously that every partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ computable by a machine with stay moves is computable by a standard Turing machine using only $\{L, R\}$.
> 2. Consider an alternative **binary-radix I/O convention** over tape alphabet $\Gamma \supseteq \{\sqcup, 0, 1\}$, where each $n \in \mathbb{N}$ is represented by its standard base-$2$ numeral without leading zeros (with $0$ represented by `0`, $1$ by `1`, $2$ by `10`, $5$ by `101`, etc.), and tuples $(n_1, \dots, n_k)$ are separated by single blanks $\sqcup$. Prove rigorously that a partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is computable under the binary-radix convention if and only if it is Turing-computable under our standard unary convention.

### Problem 13.1.2: Multi-Tape Turing Machine Simulation

> [!abstract] Problem Statement
> A **$k$-tape deterministic Turing machine** ($k \ge 1$) has $k$ independent two-way infinite tapes, each with its own read/write head; in a single step, based on its current state and the $k$-tuple of symbols currently scanned by the $k$ heads, it updates its state, overwrites all $k$ scanned cells, and moves each head independently in $\{L, R\}$. Tape $1$ holds the standard input at start and the output upon halting (with tapes $2, \dots, k$ initially blank).
>
> Prove rigorously that every partial function computable by a $k$-tape Turing machine is computable by a standard single-tape Turing machine. *(Design an explicit single-tape alphabet encoding $k$ parallel tracks together with head-position markers, explain how one $k$-tape step is simulated by sweeping across the marked region, and verify preservation of halting and output.)*

### Problem 13.1.3: One-Way Infinite Tape Equivalence

> [!abstract] Problem Statement
> A **one-way infinite Turing machine** has tape cells indexed by $\mathbb{N} = \{0, 1, 2, \dots\}$ rather than $\mathbb{Z}$; if the machine attempts to move left from cell $0$, the head either remains at cell $0$ or halts abnormally (analyze both conventions).
>
> Prove rigorously that a partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is computable by a one-way infinite Turing machine if and only if it is computable by our standard two-way infinite Turing machine.

### Problem 13.1.4: Clean Turing Machines for Truncated Subtraction and Multiplication

> [!abstract] Problem Statement
> 1. Construct a clean Turing machine (explicit transition table or completely specified modular composition of explicit submachines) that computes truncated subtraction (monus):
>    $$
>    x \dot{-} y := \max(0, x - y)
>    $$
>    for all $(x, y) \in \mathbb{N}^2$, and prove its correctness by identifying the exact loop invariant.
> 2. Construct a clean Turing machine computing multiplication $(x, y) \mapsto x \cdot y$ for all $(x, y) \in \mathbb{N}^2$ (paying careful attention to the edge cases $x = 0$ and $y = 0$), and prove its correctness.

### Problem 13.1.5: Arbitrary Argument Rearrangement Machines

> [!abstract] Problem Statement
> Let $k, m \ge 1$ and let $\sigma: \{1, \dots, m\} \to \{1, \dots, k\}$ be any function (not necessarily injective or surjective). Prove that there exists a Turing machine $M_\sigma$ that, started on the standard initial configuration for $(n_1, \dots, n_k) \in \mathbb{N}^k$, halts with the tape containing the exact standard initial configuration for $(n_{\sigma(1)}, \dots, n_{\sigma(m)})$ (i.e., $1^{n_{\sigma(1)}+1} \sqcup \cdots \sqcup 1^{n_{\sigma(m)}+1}$ with the head on the leftmost `1` and blanks elsewhere). Verify all cases, including when $\sigma$ repeats or omits arguments.

### Problem 13.1.6: Uncountably Many Uncomputable Functions

> [!abstract] Problem Statement
> Call two Turing machines $M_1 = (Q_1, \Gamma_1, \sqcup_1, \delta_1, q_{0,1}, q_{\mathrm{halt},1})$ and $M_2 = (Q_2, \Gamma_2, \sqcup_2, \delta_2, q_{0,2}, q_{\mathrm{halt},2})$ **isomorphic** if there exist bijections $\alpha: Q_1 \to Q_2$ and $\beta: \Gamma_1 \to \Gamma_2$ preserving the start state, halting state, blank, tally stroke, and transition function.
> 1. Prove that isomorphic Turing machines compute the exact same $k$-ary partial function for every $k \ge 1$.
> 2. Prove that the set of isomorphism classes of Turing machines is **countably infinite**.
> 3. Deduce via Cantor's Theorem (Chapter 6.4) that there are **uncountably many** total functions $f: \mathbb{N} \to \mathbb{N}$—and indeed uncountably many subsets $A \subseteq \mathbb{N}$—that are **not** Turing-computable.

---

# 13.2 The Halting Problem, Diagonalization, and Rice's Theorem

Counting arguments like Problem 13.1.6 already reveal that *most* functions $\mathbb{N} \to \mathbb{N}$ are uncomputable: there are only countably many Turing machines, yet $2^{\aleph_0}$ total functions. That cardinality gap, however, is non-constructive—it tells us uncomputable functions exist without handing us a single concrete mathematical problem that defeats every algorithm.

In 1936, Alan Turing produced the first explicit, concrete uncomputable problem: the **Halting Problem**. Even more startlingly, the engine behind Turing's proof is the exact same diagonal mechanism that drove Cantor's Theorem and Lawvere's Fixed-Point Theorem in Chapter 6.4. Once we establish that one problem is undecidable, a cascade of reductions exposes an entire continent of uncomputable problems—culminating in Post's Theorem, Kleene's Recursive Inseparability Theorem, Rice's sweeping impossibility theorem, and Radó's monstrously fast-growing Busy Beaver function.

## Effective Coding and Enumeration of Turing Machines

To speak mathematically about a Turing machine taking *another Turing machine* as input, we must encode every Turing machine $M$ as a natural number $e \in \mathbb{N}$. Let us set up this encoding cleanly right now—and design it using prime-power coding so that it interlocks seamlessly with the full arithmetization of computation in Sections 13.3 and 13.4.

Up to relabeling states and tape symbols (which does not alter the computed function), any Turing machine $M = (Q, \Gamma, \sqcup, \delta, q_0, q_{\mathrm{halt}})$ can be normalized so that:
- its states are integers in $\{0, 1, \dots, s - 1\}$ with start state $q_0 = 0$ and halting state $q_{\mathrm{halt}} = 1$;
- its tape symbols are integers in $\{0, 1, \dots, m - 1\}$ with blank $\sqcup = 0$ and tally stroke $1 \mapsto 1$;
- its move directions are coded as $L \mapsto 0$ and $R \mapsto 1$.

Now let $p_0 = 2, p_1 = 3, p_2 = 5, p_3 = 7, \dots$ denote the strictly increasing enumeration of the prime numbers (indexed from $0$). By the Fundamental Theorem of Arithmetic (Chapter 5), every finite sequence $(a_0, a_1, \dots, a_{r-1}) \in \mathbb{N}^r$ is uniquely encoded by the positive natural number
$$
\langle a_0, a_1, \dots, a_{r-1} \rangle := \prod_{i < r} p_i^{a_i + 1},
$$
with the empty sequence coded by $\langle \rangle := 1$. Notice the $+1$ in each exponent: because $a_i + 1 \ge 1$, even trailing zeros leave an unmistakable prime factor, so different finite sequences *always* receive distinct codes!

Under this coding:
1. Each transition entry $\delta(q, a) = (q', a', d)$ (with $q \neq 1$ and $d \in \{0, 1\}$) is coded as the 5-tuple code $\tau = \langle q, a, q', a', d \rangle \in \mathbb{N}$.
2. The entire transition table $\delta = \{\tau_0, \tau_1, \dots, \tau_{r-1}\}$ (listed in any fixed order, with no two transitions sharing the same $(q, a)$ pair) is coded as the single natural number
   $$
   e = \langle \tau_0, \tau_1, \dots, \tau_{r-1} \rangle \in \mathbb{N}.
   $$

We call a natural number $e \in \mathbb{N}$ a **valid Turing machine code** if it decodes via prime factorization to a sequence of valid 5-tuples forming a deterministic transition function with no transitions out of state $1$. What about natural numbers $e \in \mathbb{N}$ that are *not* valid transition-table codes (such as $e = 0$ or $e = 15 = 3 \cdot 5$, which skips $p_0 = 2$)? Rather than leaving gaps in our indexing, we adopt the standard convention: whenever $e$ is not a valid code, we define $M_e$ to be the **trivial diverging machine** with empty transition table $\delta = \emptyset$ (which never reaches $q_{\mathrm{halt}} = 1$ on any input).

> [!abstract] Definition: Standard Enumeration of Turing Machines and Computable Partial Functions
> Through the coding above, every natural number $e \in \mathbb{N}$ specifies a unique Turing machine $M_e$, yielding a canonical enumeration $M_0, M_1, M_2, \dots$ containing (an isomorphic copy of) every Turing machine. For each $k \ge 1$ and each $e \in \mathbb{N}$:
> - Let $\varphi_e^{(k)}: \mathbb{N}^k \rightharpoonup \mathbb{N}$ denote the $k$-ary partial function computed by $M_e$. We call $e$ an **index** (or **Gödel number**) for $\varphi_e^{(k)}$.
> - For $k = 1$, we abbreviate $\varphi_e := \varphi_e^{(1)}$, and denote its domain by
>   $$
>   W_e := \mathrm{dom}(\varphi_e) = \{x \in \mathbb{N} \mid \varphi_e(x)\downarrow\}.
>   $$

Two crucial properties of this indexing deserve attention immediately. First, every Turing-computable partial function has **infinitely many** indices $e \in \mathbb{N}$ (for instance, one can pad a valid transition table with arbitrarily many unreachable transitions on unused states without altering the computed function). Second, our encoding is completely **effective**: given $e \in \mathbb{N}$, one can mechanically factor $e$ to check whether $e$ is valid and recover every transition of $M_e$, and conversely, given any transition table, one can mechanically compute its code $e$. In Section 13.4, we will prove rigorously via **Kleene's Normal Form Theorem** and the **$s$-$m$-$n$ Theorem** that decoding $e$, simulating $M_e$ step by step on input $\vec{x}$, and syntactically transforming machine codes are all fully computable—indeed, per-step primitive recursive—operations. In the present section, we will use our transparent mechanical simulation of Turing machines (and explicitly note where Section 13.4 formalizes universal simulation and parametric code transformations).

## Decidable Sets, Recursively Enumerable Sets, and Many-One Reducibility

Every decision problem about natural numbers ("Is $n$ prime?", "Does machine $M_e$ halt on input $e$?") asks whether a given input belongs to a certain subset $A \subseteq \mathbb{N}$ (or relation $R \subseteq \mathbb{N}^k$). How do Turing machines classify such subsets? There are two fundamental levels of mechanical recognizability: being able to answer *both* "yes" and "no" in finite time, versus being able to confirm "yes" in finite time while possibly running forever on "no."

> [!abstract] Definition: Decidable (Recursive) and Recursively Enumerable (r.e.) Sets
> Let $k \ge 1$ and let $R \subseteq \mathbb{N}^k$ be a $k$-ary relation (when $k = 1$, a subset $A \subseteq \mathbb{N}$).
> 1. The **characteristic function** of $R$ is the total function $\chi_R: \mathbb{N}^k \to \{0, 1\}$ defined by
>    $$
>    \chi_R(\vec{x}) := \begin{cases} 1 & \text{if } \vec{x} \in R, \\ 0 & \text{if } \vec{x} \notin R. \end{cases}
>    $$
> 2. We say that $R$ is **decidable** (or **computable**, or **recursive**) if its characteristic function $\chi_R$ is a total Turing-computable function.
> 3. We say that $R$ is **recursively enumerable (r.e.)** (or **semi-decidable**, or **computably enumerable**) if there exists a Turing-computable partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ such that $R = \mathrm{dom}(f)$. In particular, a unary set $A \subseteq \mathbb{N}$ is r.e. if and only if $A = W_e$ for some $e \in \mathbb{N}$.
> 4. A set $A \subseteq \mathbb{N}$ is **co-r.e.** if its complement $\overline{A} := \mathbb{N} \setminus A$ is r.e.

Wait—why is a semi-decidable set called *recursively enumerable*? If $A = \mathrm{dom}(f)$ is nonempty, imagine simulating $f(0), f(1), f(2), \dots$ in parallel by dovetailing (running $1$ step of $f(0)$, then $2$ steps of $f(0)$ and $f(1)$, then $3$ steps of $f(0), f(1), f(2)$, and so on), printing out $x$ the instant $f(x)$ halts: this mechanically *enumerates* (lists) all elements of $A$! We leave the exact equivalence between domains of partial computable functions and ranges of total computable functions to Problem 13.2.2 and Problem 13.4.1.

Notice immediately that every decidable set $A$ is r.e.: given a machine computing $\chi_A$, modify it so that on output $1$ it halts cleanly with $0$, whereas on output $0$ it enters an infinite loop (say, moving right endlessly on blanks); the resulting partial function has domain exactly $A$. The converse, as we are about to discover, fails dramatically.

To transfer undecidability from one problem to another, we formalize the idea of reducing question $A$ to question $B$.

> [!abstract] Definition: Many-One Reducibility
> Let $A, B \subseteq \mathbb{N}$. We say that $A$ is **many-one reducible** to $B$, written $A \le_m B$, if there exists a total Turing-computable function $f: \mathbb{N} \to \mathbb{N}$ such that for all $x \in \mathbb{N}$,
> $$
> x \in A \iff f(x) \in B.
> $$
> (For $k$-ary relations $R \subseteq \mathbb{N}^k$ and $S \subseteq \mathbb{N}^\ell$, $R \le_m S$ analogously means there exist total computable functions $f_1, \dots, f_\ell: \mathbb{N}^k \to \mathbb{N}$ such that $\vec{x} \in R \iff (f_1(\vec{x}), \dots, f_\ell(\vec{x})) \in S$.)

Why is $\le_m$ so effective? If you can effectively translate every instance $x$ of problem $A$ into an equivalent instance $f(x)$ of problem $B$, then $B$ must be *at least as hard* as $A$.

> [!theorem] Proposition 13.2.0 (Basic Properties of Many-One Reducibility)
> Let $A, B, C \subseteq \mathbb{N}$.
> 1. $\le_m$ is reflexive ($A \le_m A$) and transitive ($A \le_m B$ and $B \le_m C \implies A \le_m C$).
> 2. $A \le_m B$ if and only if $\overline{A} \le_m \overline{B}$.
> 3. If $A \le_m B$ and $B$ is recursive (resp. r.e.), then $A$ is recursive (resp. r.e.). Contrapositively, if $A \le_m B$ and $A$ is not recursive (resp. not r.e.), then $B$ is not recursive (resp. not r.e.).

**Proof:**
1. The identity $P_1^1(x) = x$ is total computable, giving $A \le_m A$. If $f$ reduces $A$ to $B$ and $g$ reduces $B$ to $C$, then $g \circ f$ is total computable (Lemma 13.1.3) and satisfies $x \in A \iff f(x) \in B \iff g(f(x)) \in C$, giving $A \le_m C$.
2. For any function $f: \mathbb{N} \to \mathbb{N}$, $x \in A \iff f(x) \in B$ is logically equivalent to $x \notin A \iff f(x) \notin B$, i.e., $x \in \overline{A} \iff f(x) \in \overline{B}$.
3. Let $f: \mathbb{N} \to \mathbb{N}$ witness $A \le_m B$. If $B$ is recursive, then $\chi_A = \chi_B \circ f$ is total computable by Lemma 13.1.3, so $A$ is recursive. If $B = \mathrm{dom}(g)$ is r.e., then $A = \mathrm{dom}(g \circ f)$, and $g \circ f$ is Turing-computable by Lemma 13.1.3, so $A$ is r.e. The contrapositives follow immediately. $\blacksquare$

## The Halting Problem and Diagonalization

We are ready for Turing's landmark discovery. Consider two closely related sets:
- the **diagonal halting set**
  $$
  K := \{e \in \mathbb{N} \mid \varphi_e(e)\downarrow\} = \{e \in \mathbb{N} \mid e \in W_e\},
  $$
  consisting of all machines that halt when fed their own code as input;
- the **general halting set**
  $$
  H := \{(e, x) \in \mathbb{N}^2 \mid \varphi_e(x)\downarrow\},
  $$
  consisting of all machine–input pairs for which the computation terminates.

> [!theorem] Theorem 13.2.1 (Undecidability of the Halting Problem — Turing 1936)
> Neither the diagonal halting set $K$ nor the general halting set $H$ is recursive (decidable).

**Proof:** Suppose for the sake of contradiction that $K$ is recursive, meaning its characteristic function $\chi_K: \mathbb{N} \to \{0, 1\}$ is computed cleanly by some Turing machine $M_K$. Using Lemma 13.1.3, modify $M_K$ into a new Turing machine $D$ that computes the unary partial function $d: \mathbb{N} \rightharpoonup \mathbb{N}$ defined by
$$
d(e) \simeq \begin{cases} \uparrow & \text{if } \chi_K(e) = 1 \text{ (i.e., } e \in K\text{)}, \\ 0 & \text{if } \chi_K(e) = 0 \text{ (i.e., } e \notin K\text{)}. \end{cases}
$$
Explicitly, on input $e$, $D$ first runs $M_K$; since $M_K$ halts cleanly on either $1$ (representing $0$) or $11$ (representing $1$), $D$ steps one cell right from the halting head position to inspect whether a second `1` is present. If it sees `1` (meaning $\chi_K(e) = 1$), $D$ enters an infinite loop (e.g., $\delta(q_{\mathrm{loop}}, a) = (q_{\mathrm{loop}}, a, R)$ for all $a \in \Gamma$); if it sees $\sqcup$ (meaning $\chi_K(e) = 0$), $D$ steps back left onto the single `1` and enters $q_{\mathrm{halt}}$ (outputting $0$).

Because $D$ is a valid Turing machine, it appears in our enumeration as $M_{e_0}$ for some index $e_0 \in \mathbb{N}$, so $\varphi_{e_0} = d$. Now ask the fatal self-referential question: **does $e_0$ belong to $K$?** Evaluating the definitions gives
$$
e_0 \in K \iff \varphi_{e_0}(e_0)\downarrow \iff d(e_0)\downarrow \iff \chi_K(e_0) = 0 \iff e_0 \notin K,
$$
an outright contradiction! Therefore $\chi_K$ cannot be Turing-computable, so $K$ is undecidable.

Finally, the diagonal map $e \mapsto (e, e)$ is total computable (realized by our copier $M_{\mathrm{copy}}$ in Section 13.1!) and satisfies $e \in K \iff (e, e) \in H$. Thus $K \le_m H$, and by Proposition 13.2.0(3), $H$ is undecidable as well. $\blacksquare$

Pause and savor the structural unity with Chapter 6.4! Imagine an infinite two-dimensional table whose $(e, x)$ entry records the behavior of $\varphi_e(x)$ (either a natural number or $\uparrow$). Just as Cantor negated the diagonal of a putative enumeration of $\mathcal{P}(\mathbb{N})$ to construct a set missing from the list, Turing inverted the halting behavior along the diagonal $(e, e)$ to construct $d$. Even deeper, recall **Lawvere's Fixed-Point Theorem** (Chapter 6.4): whenever a map $\Phi: A \to B^A$ is point-surjective, *every* endomorphism $\alpha: B \to B$ must possess a fixed point! Here the indexing $e \mapsto \varphi_e$ surjects $\mathbb{N}$ onto the space of computable partial functions $\mathbb{N} \to \mathbb{N}_\uparrow$ (where $\mathbb{N}_\uparrow := \mathbb{N} \cup \{\uparrow\}$). If $\chi_K$ were computable, then the "flip halt and loop" map $\alpha: \mathbb{N}_\uparrow \to \mathbb{N}_\uparrow$ sending every $y \in \mathbb{N}$ to $\uparrow$ and $\uparrow$ to $0$ could be applied effectively along the diagonal to yield a computable function $d \in \mathrm{im}(\Phi)$—forcing $\alpha$ to have a fixed point, which $\alpha$ plainly does *not* have! In Section 13.4, we will see the *positive* side of Lawvere's theorem in computability: because total computable index transformations *are* representable, every computable transformation of programs *must* have a fixed point (Kleene's Recursion Theorem).

> [!figure] Figure Placeholder: Figure 13.2 - Turning the Halting Diagonal Against Itself
> *The diagonal of the machine–input table pairs each machine with its own index. Trace both predictions of a hypothetical decider for $K$ at $e_0$, the index of $D$, and compare each with what $D$ does on that very input.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch13 - Turing Machines, Recursive Functions, and Computability/fig_13_2_halting_diagonal/fig_13_2_halting_diagonal.webp`

## Post's Theorem and Non-r.e. Sets

We know $K$ is undecidable—no Turing machine can answer both "yes" and "no" for membership in $K$. Yet can a Turing machine at least confirm every "yes" instance of $K$? Yes! Given input $e$, simply simulate $M_e$ on input $e$ (using the Universal Turing Machine, formalized in Section 13.4 via Kleene's Normal Form Theorem): if $e \in K$, the simulation eventually halts, confirming membership; if $e \notin K$, the simulation runs forever. Thus $K = \mathrm{dom}(e \mapsto \varphi_e(e))$ is **recursively enumerable**.

Wait—what about the complement $\overline{K} = \{e \in \mathbb{N} \mid \varphi_e(e)\uparrow\}$? Can *that* be recursively enumerable? Emile Post answered this question with a gem of a characterization that permanently links recursive sets and r.e. sets.

> [!theorem] Theorem 13.2.2 (Post's Theorem — 1944)
> A subset $A \subseteq \mathbb{N}$ (or $k$-ary relation $R \subseteq \mathbb{N}^k$) is recursive if and only if **both** $A$ and its complement $\overline{A} = \mathbb{N} \setminus A$ are recursively enumerable.

**Proof:** We give the proof for $A \subseteq \mathbb{N}$; the $k$-ary case is identical.

($\Rightarrow$) Suppose $A$ is recursive, so $\chi_A$ is total computable. Just as in the proof of Theorem 13.2.1, define two partial computable functions:
$$
f_1(x) \simeq \begin{cases} 0 & \text{if } \chi_A(x) = 1, \\ \uparrow & \text{if } \chi_A(x) = 0, \end{cases}
\qquad
f_0(x) \simeq \begin{cases} 0 & \text{if } \chi_A(x) = 0, \\ \uparrow & \text{if } \chi_A(x) = 1. \end{cases}
$$
Both $f_1$ and $f_0$ are Turing-computable (run the clean machine for $\chi_A$, and branch to halt or loop forever according to its output). Clearly $A = \mathrm{dom}(f_1)$ and $\overline{A} = \mathrm{dom}(f_0)$, so both $A$ and $\overline{A}$ are r.e.

($\Leftarrow$) Conversely, suppose both $A$ and $\overline{A}$ are r.e. Then there exist Turing machines $M_a$ and $M_b$ such that $A = \mathrm{dom}(\varphi_a) = W_a$ and $\overline{A} = \mathrm{dom}(\varphi_b) = W_b$. How can we decide whether $x \in A$? If we naively ran $M_a$ on $x$ first and waited for it to finish before running $M_b$, we would get stuck forever whenever $x \notin A$!

Instead, we run $M_a$ and $M_b$ **in parallel by interleaving (dovetailing)** their execution one step at a time! Formally, construct a Turing machine $M$ that takes input $x \in \mathbb{N}$ and maintains two simulated configurations on its tape—one for $M_a$ started on $x$, and one for $M_b$ started on $x$ (kept cleanly separated on two parallel tracks, just as in Problem 13.1.2, or separated by a barrier symbol $\#$ using Lemma 13.1.4; equivalently, once Section 13.4 establishes Kleene's primitive recursive $T$-predicate, $M$ simply searches $t = 0, 1, 2, \dots$ for the least $t$ such that either $M_a(x)$ halts within $t$ steps or $M_b(x)$ halts within $t$ steps). In round $t = 1, 2, 3, \dots$:
1. Advance the simulated computation of $M_a$ on $x$ by one step. If $M_a$ reaches its halting state, clear the tape and halt cleanly with output $1$.
2. Otherwise, advance the simulated computation of $M_b$ on $x$ by one step. If $M_b$ reaches its halting state, clear the tape and halt cleanly with output $0$.

Why is $M$ guaranteed to halt on *every* $x \in \mathbb{N}$? Because $A \cup \overline{A} = \mathbb{N}$ and $A \cap \overline{A} = \emptyset$, for every $x \in \mathbb{N}$ **exactly one** of $M_a(x)$ and $M_b(x)$ terminates in finitely many steps:
- If $x \in A$, then $M_a(x)$ halts in some finite number of steps $t_0$ while $M_b(x)$ never halts, so $M$ halts in round $t_0$ with output $1 = \chi_A(x)$.
- If $x \notin A$, then $M_b(x)$ halts in some finite number of steps $t_1$ while $M_a(x)$ never halts, so $M$ halts in round $t_1$ with output $0 = \chi_A(x)$.

Thus $M$ computes $\chi_A$ as a total function, proving that $A$ is recursive. $\blacksquare$

> [!theorem] Corollary 13.2.2a
> The diagonal halting set $K$ is r.e. but not recursive, and its complement $\overline{K} = \{e \in \mathbb{N} \mid \varphi_e(e)\uparrow\}$ is **not** recursively enumerable.

**Proof:** As noted above (and verified completely formally via Kleene's Normal Form in Section 13.4, where $e \in K \iff \exists y \, T_1(e, e, y)$), $K$ is r.e. By Theorem 13.2.1, $K$ is not recursive. If $\overline{K}$ were r.e., then by Post's Theorem (Theorem 13.2.2) $K$ would be recursive, contradiction. Hence $\overline{K}$ is not r.e. $\blacksquare$

Look at the hierarchy that has just crystallized before our eyes:
$$
\text{Recursive} \;\subsetneq\; \text{r.e.} \;\subsetneq\; \mathcal{P}(\mathbb{N}),
$$
with $K \in \text{r.e.} \setminus \text{Recursive}$ and $\overline{K} \notin \text{r.e.}$ (though $\overline{K}$ is co-r.e.). In Problem 13.2.4, you will discover natural sets like $\mathrm{Tot} = \{e \mid \varphi_e \text{ is total}\}$ that lie *outside* both r.e. and co-r.e.!

## Kleene's Recursive Inseparability Theorem

Look closely at Post's Theorem again. If two *complementary* r.e. sets cover all of $\mathbb{N}$, they must both be recursive. Now ask a subtler question: suppose $A$ and $B$ are two **disjoint** r.e. sets whose union is *not* all of $\mathbb{N}$ (so there is a buffer zone $\mathbb{N} \setminus (A \cup B)$ between them). Can we always draw a *computable* dividing line $C$ between $A$ and $B$—that is, a recursive set $C$ with $A \subseteq C$ and $C \cap B = \emptyset$?

Intuitively, you might expect the answer to be yes if the buffer zone is huge. Remarkably, Kleene proved in 1950 that the answer is a resounding **no**: there exist disjoint r.e. sets so inextricably tangled that *no* computable boundary can ever separate them!

> [!abstract] Definition: Recursively Inseparable Sets
> Two disjoint sets $A, B \subseteq \mathbb{N}$ ($A \cap B = \emptyset$) are called **recursively separable** if there exists a recursive set $C \subseteq \mathbb{N}$ such that $A \subseteq C$ and $C \cap B = \emptyset$ (equivalently, $A \subseteq C$ and $B \subseteq \overline{C}$). Otherwise, $A$ and $B$ are called **recursively inseparable**.

> [!theorem] Theorem 13.2.3 (Recursive Inseparability Theorem — Kleene 1950)
> Define the two sets
> $$
> K_0 := \{e \in \mathbb{N} \mid \varphi_e(e)\downarrow = 0\}, \qquad K_1 := \{e \in \mathbb{N} \mid \varphi_e(e)\downarrow = 1\}.
> $$
> Then $K_0$ and $K_1$ are disjoint recursively enumerable sets that are **recursively inseparable**: there is no recursive set $C \subseteq \mathbb{N}$ such that $K_0 \subseteq C$ and $C \cap K_1 = \emptyset$.

**Proof:** First, $K_0 \cap K_1 = \emptyset$ because each $\varphi_e$ is a single-valued partial function, so $\varphi_e(e)$ cannot equal both $0$ and $1$. Second, both $K_0$ and $K_1$ are r.e.: to semi-decide $K_0$, define the partial computable function $g_0(e)$ that simulates $M_e$ on input $e$, halts with $0$ if $M_e(e)$ halts with output $0$, and enters an infinite loop if $M_e(e)$ halts with any output $\neq 0$. Clearly $K_0 = \mathrm{dom}(g_0)$, so $K_0$ is r.e. Replacing $0$ by $1$ shows $K_1$ is r.e. (In Section 13.4, Kleene's Normal Form writes $e \in K_0 \iff \exists y \, (T_1(e, e, y) \land U(y) = 0)$ explicitly.)

Now suppose for contradiction that there exists a recursive separator $C \subseteq \mathbb{N}$ satisfying $K_0 \subseteq C$ and $C \cap K_1 = \emptyset$. Since $C$ is recursive, its characteristic function $\chi_C: \mathbb{N} \to \{0, 1\}$ is a total Turing-computable function! Therefore $\chi_C$ appears in our enumeration: there exists an index $e_0 \in \mathbb{N}$ such that
$$
\varphi_{e_0}(e) = \chi_C(e) \quad \text{for all } e \in \mathbb{N}.
$$
Now test whether $e_0$ belongs to $C$:
- **Case 1: $e_0 \in C$.** Then $\varphi_{e_0}(e_0) = \chi_C(e_0) = 1$, which by definition means $e_0 \in K_1$. Since $C \cap K_1 = \emptyset$, this forces $e_0 \notin C$—contradiction!
- **Case 2: $e_0 \notin C$.** Then $\varphi_{e_0}(e_0) = \chi_C(e_0) = 0$, which by definition means $e_0 \in K_0$. Since $K_0 \subseteq C$, this forces $e_0 \in C$—contradiction!

Both cases collapse into contradiction, so no recursive separator $C$ exists. $\blacksquare$

Pause for a second and admire that five-line diagonalization! Notice how it *strengthens* the undecidability of the Halting Problem: neither $K_0$ nor $K_1$ can be recursive (otherwise $C = K_0$ or $C = \overline{K_1}$ would separate them), and no recursive approximation can even squeeze between them.

> [!note] Foreshadowing Chapter 15: Essential Undecidability and Gödel's First Incompleteness Theorem
> Bookmark Theorem 13.2.3—it is a master key for the climax of this book! In Chapter 15 (Gödel's Incompleteness Theorems), we will show that every consistent formal theory $T$ extending Robinson Arithmetic $\mathsf{Q}$ can represent the r.e. sets $K_0$ and $K_1$ so that if $T$ were decidable (or complete and effectively axiomatized), the set of $e$ for which $T$ proves a certain sentence $\sigma(\overline{e})$ would form a **recursive separator** of $K_0$ and $K_1$! Theorem 13.2.3 immediately obliterates that possibility, yielding both the **Essential Undecidability of $\mathsf{Q}$** and **Gödel–Rosser's First Incompleteness Theorem** directly from computability theory.

## Rice's Theorem

So far we have proved that halting ($K$, $H$) and specific halting-output sets ($K_0$, $K_1$) are undecidable. You might wonder: what about other natural questions you could ask about an arbitrary Turing machine $M_e$?
- Does $M_e$ halt on input $0$?
- Does $M_e$ halt on *all* inputs (is $\varphi_e$ total)?
- Does $M_e$ ever output the number $42$?
- Does $M_e$ compute a constant function, or a polynomial, or a strictly increasing function?

In 1953, Henry Gordon Rice proved a breathtaking meta-theorem that answers *all* such questions simultaneously with one sweeping "No": **every non-trivial semantic property of computable functions is undecidable!**

Let $\mathcal{F}_1 := \{\varphi_e \mid e \in \mathbb{N}\}$ denote the set of all unary Turing-computable partial functions. A property $\mathcal{P} \subseteq \mathcal{F}_1$ is called **non-trivial** if $\emptyset \subsetneq \mathcal{P} \subsetneq \mathcal{F}_1$—that is, at least one computable partial function has property $\mathcal{P}$, and at least one computable partial function lacks property $\mathcal{P}$. The **index set** of $\mathcal{P}$ is
$$
I_{\mathcal{P}} := \{e \in \mathbb{N} \mid \varphi_e \in \mathcal{P}\}.
$$

> [!theorem] Theorem 13.2.4 (Rice's Theorem — 1953)
> For every non-trivial subset $\mathcal{P} \subseteq \mathcal{F}_1$ ($\emptyset \subsetneq \mathcal{P} \subsetneq \mathcal{F}_1$), the index set $I_{\mathcal{P}} = \{e \in \mathbb{N} \mid \varphi_e \in \mathcal{P}\}$ is **undecidable** (not recursive).

**Proof:** Let $\varnothing \in \mathcal{F}_1$ denote the nowhere-defined (empty) partial function (computed by any machine that loops forever on all inputs).

First, observe that without loss of generality we may assume $\varnothing \notin \mathcal{P}$. Why? If instead $\varnothing \in \mathcal{P}$, consider the complementary property $\mathcal{Q} := \mathcal{F}_1 \setminus \mathcal{P}$. Because $\mathcal{P}$ is non-trivial, $\mathcal{Q}$ is also non-trivial and satisfies $\varnothing \notin \mathcal{Q}$. Moreover, $I_{\mathcal{Q}} = \mathbb{N} \setminus I_{\mathcal{P}}$. Since recursive sets are closed under complement (if $\chi_A$ is computable, so is $1 - \chi_A$), proving $I_{\mathcal{Q}}$ is undecidable immediately proves $I_{\mathcal{P}}$ is undecidable!

Assume therefore that $\varnothing \notin \mathcal{P}$. Because $\mathcal{P} \neq \emptyset$, there exists at least one computable partial function $g \in \mathcal{P}$; fix a Turing machine $M_a$ computing $g$, so $\varphi_a = g \in \mathcal{P}$.

We will reduce $K$ to $I_{\mathcal{P}}$ ($K \le_m I_{\mathcal{P}}$). Given any natural number $e \in \mathbb{N}$, construct a Turing machine $M_{f(e)}$ whose behavior on any input $x \in \mathbb{N}$ is as follows:
1. Save the input $x$ to the left of a barrier symbol $\#$ (Lemma 13.1.4).
2. In the protected workspace to the right of $\#$, write down the fixed pair $(e, e)$ (using hard-wired states that print $1^{e+1} \sqcup 1^{e+1}$) and run the Universal Turing Machine to simulate $M_e$ on input $e$.
3. If and when that simulation halts, erase everything to the right of $\#$, erase $\#$, reposition the head on the leftmost `1` of the saved input $x$, and run the fixed machine $M_a$ on input $x$!

Wait: pause and check two essential things about this construction!
- First, is the map $e \mapsto f(e)$ (sending $e$ to the Gödel code of the machine $M_{f(e)}$) a **total computable** function? Yes! Notice that $M_{f(e)}$ is NOT executed during the construction of $f(e)$—we simply take the fixed template of the universal simulator and $M_a$, and plug in a finite chain of states that writes $1^{e+1} \sqcup 1^{e+1}$ before calling the simulator! Constructing that transition table from $e$ is a completely routine, terminating syntactic transformation. (In Section 13.4, the **$s$-$m$-$n$ Theorem** formalizes this exact step in one line: letting $e_\psi$ be an index for $\psi(e, x) \simeq \varphi_a(x) + 0 \cdot \varphi_e(e)$, we simply set $f(e) := s_1^1(e_\psi, e)$, which is even primitive recursive!)
- Second, what partial function does $M_{f(e)}$ compute?
  - **If $e \in K$:** then $M_e(e)$ halts in finitely many steps! Thus step 2 always terminates regardless of $x$, so $M_{f(e)}$ always proceeds to step 3 and computes $\varphi_a(x) = g(x)$ for every $x \in \mathbb{N}$. Hence $\varphi_{f(e)} = g \in \mathcal{P}$, which means $f(e) \in I_{\mathcal{P}}$.
  - **If $e \notin K$:** then $M_e(e)$ never halts! Thus step 2 runs forever for every input $x \in \mathbb{N}$, so $M_{f(e)}$ never reaches step 3 and never halts on any input. Hence $\varphi_{f(e)} = \varnothing \notin \mathcal{P}$, which means $f(e) \notin I_{\mathcal{P}}$.

Therefore, for every $e \in \mathbb{N}$,
$$
e \in K \iff f(e) \in I_{\mathcal{P}},
$$
establishing $K \le_m I_{\mathcal{P}}$. Since $K$ is undecidable (Theorem 13.2.1), Proposition 13.2.0(3) entails that $I_{\mathcal{P}}$ is undecidable. $\blacksquare$

> [!warning] Caution: Semantic vs. Syntactic Properties!
> Rice's Theorem applies **strictly** to *extensional (semantic)* properties—properties of the *function* $\varphi_e$ computed by $M_e$, meaning that whenever $\varphi_{e_1} = \varphi_{e_2}$, we must have $e_1 \in I_{\mathcal{P}} \iff e_2 \in I_{\mathcal{P}}$. It does **not** apply to *intensional (syntactic)* properties of the machine description $M_e$ itself! For example:
> - "Does $M_e$ have at most $10$ states?" is **decidable** (just decode $e$ and inspect its transition table).
> - "Does $M_e$ halt on input $0$ within $1000$ steps?" is **decidable** (just simulate $M_e(0)$ for $1000$ steps and check!).
>
> Neither of these sets is an index set $I_{\mathcal{P}}$, because two different machines $M_{e_1}$ and $M_{e_2}$ can compute the exact same function $\varphi_{e_1} = \varphi_{e_2}$ while having different state counts or running times.

Let us practice wielding Rice's Theorem and many-one reducibility in two classic worked examples!

> [!example] Example: Applying Rice's Theorem to Emptiness, Totality, and Equivalence
> Prove that each of the following three decision problems is undecidable:
> 1. **Emptiness:** $\mathrm{Empty} := \{e \in \mathbb{N} \mid W_e = \emptyset\}$.
> 2. **Totality:** $\mathrm{Tot} := \{e \in \mathbb{N} \mid \varphi_e \text{ is total}\}$.
> 3. **Program Equivalence:** $\mathrm{Eq} := \{(e_1, e_2) \in \mathbb{N}^2 \mid \varphi_{e_1} = \varphi_{e_2}\}$.

**Solution:**
For (1) and (2), we verify that each set is an index set $I_{\mathcal{P}}$ of a non-trivial property $\mathcal{P} \subseteq \mathcal{F}_1$ and invoke Rice's Theorem (Theorem 13.2.4):

1. Let $\mathcal{P}_1 := \{\varnothing\} = \{f \in \mathcal{F}_1 \mid \mathrm{dom}(f) = \emptyset\}$. Then $e \in \mathrm{Empty} \iff \varphi_e \in \mathcal{P}_1$, so $\mathrm{Empty} = I_{\mathcal{P}_1}$ depends solely on the function $\varphi_e$. Moreover, $\mathcal{P}_1$ is non-trivial: $\varnothing \in \mathcal{P}_1$, while the total computable function $Z(x) = 0$ has $\mathrm{dom}(Z) = \mathbb{N} \neq \emptyset$, so $Z \in \mathcal{F}_1 \setminus \mathcal{P}_1$. By Theorem 13.2.4, $\mathrm{Empty}$ is undecidable.
2. Let $\mathcal{P}_2 := \{f \in \mathcal{F}_1 \mid \mathrm{dom}(f) = \mathbb{N}\}$. Clearly $\mathrm{Tot} = I_{\mathcal{P}_2}$ is an index set. It is non-trivial because $Z \in \mathcal{P}_2$ whereas $\varnothing \in \mathcal{F}_1 \setminus \mathcal{P}_2$. By Theorem 13.2.4, $\mathrm{Tot}$ is undecidable.
3. Notice that $\mathrm{Eq} \subseteq \mathbb{N}^2$ is a *binary* relation, so Rice's Theorem does not apply directly to pairs—we bridge the gap with a one-line many-one reduction! Fix an index $e_\varnothing \in \mathbb{N}$ of the empty function $\varphi_{e_\varnothing} = \varnothing$. Consider the total computable map $e \mapsto (e, e_\varnothing)$. For every $e \in \mathbb{N}$,
   $$
   e \in \mathrm{Empty} \iff \varphi_e = \varnothing \iff \varphi_e = \varphi_{e_\varnothing} \iff (e, e_\varnothing) \in \mathrm{Eq}.
   $$
   Thus $\mathrm{Empty} \le_m \mathrm{Eq}$. Since $\mathrm{Empty}$ is undecidable by part (1), Proposition 13.2.0(3) implies that $\mathrm{Eq}$ is undecidable! (Notice we could equally well have fixed an index for $Z$ and reduced $\{e \mid \varphi_e = Z\}$ to $\mathrm{Eq}$.) $\blacksquare$

Our second worked example reveals that $K$ is not merely *one* undecidable r.e. set—it is a **hardest** r.e. set under many-one reducibility!

> [!example] Example: Many-One Completeness of the Halting Set $K$
> A set $B \subseteq \mathbb{N}$ is called **r.e.-complete** (or **many-one complete for r.e. sets**) if $B$ is r.e. and every r.e. set $A \subseteq \mathbb{N}$ satisfies $A \le_m B$. Prove that the diagonal halting set $K$ is r.e.-complete.

**Solution:**
We already know that $K$ is r.e. Now let $A \subseteq \mathbb{N}$ be an arbitrary r.e. set. By definition, $A = W_a = \mathrm{dom}(\varphi_a)$ for some fixed Turing machine $M_a$.

We must construct a total computable function $f: \mathbb{N} \to \mathbb{N}$ such that for every $x \in \mathbb{N}$, $x \in A \iff f(x) \in K$. Given any $x \in \mathbb{N}$, define $f(x)$ to be the Gödel code of the Turing machine $M_{f(x)}$ that works as follows on *any* input $y \in \mathbb{N}$:
1. Erase the input $y$ completely (using a slight variant of $M_Z$);
2. Write the fixed constant input $1^{x+1}$ onto the tape with head at the leftmost `1`;
3. Execute the fixed machine $M_a$ on that input $x$!

Just as in Theorem 13.2.4, generating the code $f(x)$ of $M_{f(x)}$ from $x$ is purely syntactic and terminates for every $x \in \mathbb{N}$ (in Section 13.4, letting $d$ be an index for $\psi(x, y) \simeq \varphi_a(x)$, we simply set $f(x) := s_1^1(d, x)$). Notice that for every $x \in \mathbb{N}$ and *every* $y \in \mathbb{N}$,
$$
\varphi_{f(x)}(y) \simeq \varphi_a(x).
$$
In particular, substituting the specific input $y = f(x)$ gives
$$
f(x) \in K \iff \varphi_{f(x)}(f(x))\downarrow \iff \varphi_a(x)\downarrow \iff x \in W_a = A!
$$
Thus $A \le_m K$ via $f$. Since $A$ was an arbitrary r.e. set, $K$ is r.e.-complete. $\blacksquare$

## Uncomputability of the Busy Beaver Function

Undecidable problems like $K$ are 0–1 decision questions. You might wonder: is there an equally concrete *total numerical function* $f: \mathbb{N} \to \mathbb{N}$ that grows so unimaginably fast that no Turing machine can ever compute it?

In 1962, Tibor Radó introduced the **Busy Beaver game**. Consider the collection of all **binary Turing machines** over tape alphabet $\Gamma = \{\sqcup, 1\}$ having $n$ non-halting states $\{q_0, q_1, \dots, q_{n-1}\}$, one halting state $q_{\mathrm{halt}}$, and a *total* transition function
$$
\delta: \{q_0, \dots, q_{n-1}\} \times \{\sqcup, 1\} \to \{q_0, \dots, q_{n-1}, q_{\mathrm{halt}}\} \times \{\sqcup, 1\} \times \{L, R\}.
$$
Notice that for each fixed $n \ge 1$, there are $2n$ entries in the transition table and $(n + 1) \cdot 2 \cdot 2 = 4(n + 1)$ choices for each entry, so there are only finitely many—exactly $(4(n + 1))^{2n}$—such machines in total! Start each such machine in state $q_0$ on the **all-blank tape** ($\tau(z) = \sqcup$ for all $z \in \mathbb{Z}$, $h = 0$). Some of them run forever; let $\mathcal{B}_n$ be the finite subset of those that eventually reach $q_{\mathrm{halt}}$. For every $n \ge 1$, $\mathcal{B}_n$ is nonempty (for instance, the machine that writes `1` and immediately enters $q_{\mathrm{halt}}$ halts in one step).

> [!abstract] Definition: The Busy Beaver Function $\mathrm{BB}(n)$
> For each $n \ge 1$, the **Busy Beaver (productivity) function** $\mathrm{BB}: \mathbb{N}^+ \to \mathbb{N}$ is defined by
> $$
> \mathrm{BB}(n) := \max_{M \in \mathcal{B}_n} \#\{z \in \mathbb{Z} \mid \tau_M(z) = 1\},
> $$
> where $\tau_M$ is the tape contents when $M$ halts starting from the all-blank tape (with the convention $\mathrm{BB}(0) := 0$ to view $\mathrm{BB}$ as a total function on $\mathbb{N}$).
> *(A closely related variant is the **maximum shifts / step-count function** $S_{\mathrm{BB}}(n)$, defined as the maximum number of steps taken before halting by any $M \in \mathcal{B}_n$ on the all-blank tape; clearly $S_{\mathrm{BB}}(n) \ge \mathrm{BB}(n)$ since a machine can write at most one `1` per step.)*

Because $\mathcal{B}_n$ is finite and nonempty for every $n \ge 1$, $\mathrm{BB}(n)$ is a completely well-defined total function on $\mathbb{N}$! Known exact values already hint at its explosive growth: $\mathrm{BB}(1) = 1$, $\mathrm{BB}(2) = 4$, $\mathrm{BB}(3) = 6$, $\mathrm{BB}(4) = 13$, $\mathrm{BB}(5) = 4098$, and $\mathrm{BB}(6)$ already dwarfs $10^{10^{10^{10^{10}}}}$. Yet its growth goes far beyond any tower of exponentials—it outruns *every* computable function!

> [!theorem] Theorem 13.2.5 (Uncomputability of the Busy Beaver Function — Radó 1962)
> For every total Turing-computable function $f: \mathbb{N} \to \mathbb{N}$, there exists $N \in \mathbb{N}$ such that
> $$
> \mathrm{BB}(n) > f(n) \quad \text{for all } n \ge N.
> $$
> In particular, $\mathrm{BB}: \mathbb{N} \to \mathbb{N}$ is **not** Turing-computable.

**Proof:** First, let us verify that $\mathrm{BB}$ is **strictly increasing** on $\mathbb{N}^+$: for every $m \ge 1$, $\mathrm{BB}(m + 1) \ge \mathrm{BB}(m) + 1$. Take a champion machine $M \in \mathcal{B}_m$ that halts on the all-blank tape leaving $\mathrm{BB}(m)$ ones. Build an $(m + 1)$-state binary machine $M' \in \mathcal{B}_{m+1}$ by redirecting every transition of $M$ that enters $q_{\mathrm{halt}}$ into a single fresh state $q_m$, and setting
$$
\delta'(q_m, 1) = (q_m, 1, R), \qquad \delta'(q_m, \sqcup) = (q_{\mathrm{halt}}, 1, R).
$$
When $M'$ finishes simulating $M$, the tape has only finitely many `1`s, so scanning rightward in state $q_m$ must eventually encounter a blank cell $\sqcup$; $M'$ writes one fresh `1` there (leaving all $\mathrm{BB}(m)$ existing `1`s untouched) and halts! Thus $M' \in \mathcal{B}_{m+1}$ produces $\mathrm{BB}(m) + 1$ ones, proving $\mathrm{BB}(m + 1) \ge \mathrm{BB}(m) + 1$ (and hence $\mathrm{BB}(n) \ge \mathrm{BB}(m)$ whenever $n \ge m \ge 1$).

Now let $f: \mathbb{N} \to \mathbb{N}$ be an arbitrary total Turing-computable function. Define the auxiliary function
$$
F(k) := f(2k) + f(2k + 1) \quad (k \in \mathbb{N}).
$$
Since $f$ and addition are total Turing-computable (and multiplication by $2$ is just $k + k$), $F: \mathbb{N} \to \mathbb{N}$ is total Turing-computable. By our **Binary Alphabet Lemma** (Proposition 13.1.2), there exists a clean binary Turing machine $M_F$ (over $\Gamma = \{\sqcup, 1\}$) computing $F$; let $c \ge 1$ be the number of non-halting states of $M_F$. (We may complete any unused transitions of $M_F$ arbitrarily, e.g., sending them to $q_{\mathrm{halt}}$, without altering its execution on standard inputs.)

For every $k \in \mathbb{N}$, construct a $(k + 2)$-state binary prefix machine $M_{\mathrm{write}, k}$ with non-halting states $\{w_0, w_1, \dots, w_{k+1}\}$ that starts on the all-blank tape at cell $0$, writes $1^{k+1}$ leftward across cells $0, -1, \dots, -k$, and steps back onto cell $-k$ into the start state $q_0^{(F)}$ of $M_F$:
- for each $0 \le j \le k$: $\delta(w_j, \sqcup) = (w_{j+1}, 1, L)$ (and $\delta(w_j, 1) = (q_{\mathrm{halt}}, 1, R)$, never reached);
- for $w_{k+1}$: $\delta(w_{k+1}, \sqcup) = (q_0^{(F)}, \sqcup, R)$ (and $\delta(w_{k+1}, 1) = (q_{\mathrm{halt}}, 1, R)$, never reached).

Combining $M_{\mathrm{write}, k}$ with $M_F$ yields a binary Turing machine $M^{(k)}$ with exactly $k + c + 2$ non-halting states. Started on the all-blank tape, $M^{(k)}$ writes $1^{k+1}$ in cells $-k, \dots, 0$, places the head on cell $-k$ (the leftmost `1`), and hands control to $M_F$—which by translation invariance cleanly computes $F(k)$ and halts with exactly $F(k) + 1$ ones on the tape! Therefore $M^{(k)} \in \mathcal{B}_{k+c+2}$, and by definition of $\mathrm{BB}$:
$$
\mathrm{BB}(k + c + 2) \ge F(k) + 1 \quad \text{for all } k \in \mathbb{N}.
$$

Finally, set $N := 2c + 4$, and take any $n \ge N$. Let $k := \lfloor n / 2 \rfloor$. Then $n \in \{2k, 2k + 1\}$, and since $n \ge 2c + 4$, we have $k \ge c + 2$, which yields
$$
k + c + 2 \le k + k = 2k \le n.
$$
Using the monotonicity of $\mathrm{BB}$ established at the start of the proof, we obtain
$$
\mathrm{BB}(n) \ge \mathrm{BB}(k + c + 2) \ge F(k) + 1 = f(2k) + f(2k + 1) + 1 \ge f(n) + 1 > f(n).
$$
This holds for every $n \ge N$. In particular, $\mathrm{BB}$ cannot be Turing-computable: taking $f = \mathrm{BB}$ would produce $N$ such that $\mathrm{BB}(N) > \mathrm{BB}(N)$, a contradiction! $\blacksquare$

Think about what Theorem 13.2.5 reveals philosophically: the Halting Problem is not an isolated pathology—even the *finite* question of how long $n$-state machines can run before halting hides infinite complexity! If you could compute $\mathrm{BB}(n)$ (or $S_{\mathrm{BB}}(n)$), you could solve the Halting Problem on blank tape simply by simulating any $n$-state machine for $S_{\mathrm{BB}}(n)$ steps and stopping if it has not halted yet. Because the Halting Problem is undecidable, $\mathrm{BB}(n)$ is forced to outrun every computable growth rate in the mathematical universe!

## 13.2 Exercises

### Problem 13.2.1: Closure Properties of Recursive and r.e. Sets

> [!abstract] Problem Statement
> 1. Prove that the collection of recursive subsets of $\mathbb{N}$ forms a **Boolean algebra**: if $A, B \subseteq \mathbb{N}$ are recursive, then $A \cup B$, $A \cap B$, and $\mathbb{N} \setminus A$ are recursive.
> 2. Prove that if $A, B \subseteq \mathbb{N}$ are r.e., then both $A \cup B$ and $A \cap B$ are r.e.
> 3. Show explicitly why the collection of r.e. sets is **not** closed under complementation.

### Problem 13.2.2: Range Characterizations of Recursive and r.e. Sets

> [!abstract] Problem Statement
> Let $A \subseteq \mathbb{N}$.
> 1. Prove that $A$ is nonempty and r.e. if and only if $A$ is the **range** of some total Turing-computable function $f: \mathbb{N} \to \mathbb{N}$ (i.e., $A = \{f(n) \mid n \in \mathbb{N}\}$).
> 2. Prove that $A$ is infinite and recursive if and only if $A$ is the range of some **strictly increasing** total Turing-computable function $f: \mathbb{N} \to \mathbb{N}$ (i.e., $f(0) < f(1) < f(2) < \cdots$).

### Problem 13.2.3: Infinite Recursive Subsets of Infinite r.e. Sets

> [!abstract] Problem Statement
> Prove that every infinite recursively enumerable set $A \subseteq \mathbb{N}$ contains an infinite **recursive** subset $B \subseteq A$. *(Consider enumerating $A$ by a total computable function and extracting a strictly increasing subsequence.)*

### Problem 13.2.4: Totality Is Neither r.e. Nor co-r.e.

> [!abstract] Problem Statement
> Let $\mathrm{Tot} := \{e \in \mathbb{N} \mid \varphi_e \text{ is total}\}$.
> 1. Prove directly by diagonalization that $\mathrm{Tot}$ is **not** r.e. *(Suppose $\mathrm{Tot}$ were enumerated as the range of a total computable function $g: \mathbb{N} \to \mathbb{N}$, and construct a total computable function differing from every $\varphi_{g(n)}$.)*
> 2. Prove that $K \le_m \mathrm{Tot}$ (equivalently, $\overline{K} \le_m \overline{\mathrm{Tot}}$), and deduce that $\mathrm{Tot}$ is **neither r.e. nor co-r.e.**

### Problem 13.2.5: Finiteness of Domains Is Neither r.e. Nor co-r.e.

> [!abstract] Problem Statement
> Let $\mathrm{Fin} := \{e \in \mathbb{N} \mid W_e \text{ is finite}\}$ and $\mathrm{Inf} := \{e \in \mathbb{N} \mid W_e \text{ is infinite}\} = \overline{\mathrm{Fin}}$.
> 1. Construct an explicit many-one reduction proving $\overline{K} \le_m \mathrm{Fin}$, and deduce that $\mathrm{Fin}$ is **not** r.e.
> 2. Construct an explicit many-one reduction proving $\overline{K} \le_m \mathrm{Inf}$, and deduce that $\mathrm{Fin}$ is **not** co-r.e. (hence neither r.e. nor co-r.e.).

### Problem 13.2.6: Uncomputable Upper Bounds and Step-Count Busy Beaver

> [!abstract] Problem Statement
> 1. Prove that there does **not** exist any total Turing-computable function $g: \mathbb{N} \to \mathbb{N}$ such that $\mathrm{BB}(n) \le g(n)$ for all $n \in \mathbb{N}$.
> 2. Let $S_{\mathrm{BB}}(n)$ be the Busy Beaver step-count function (the maximum number of computation steps before halting taken by any $M \in \mathcal{B}_n$ starting on the all-blank tape). Deduce from Theorem 13.2.5 that $S_{\mathrm{BB}}(n)$ eventually strictly dominates every total Turing-computable function and is uncomputable.
> 3. Suppose hypothetically that we had an oracle computing an upper bound $B(n) \ge S_{\mathrm{BB}}(n)$ for all $n \in \mathbb{N}$. Explain rigorously how one could use $B$ to decide whether any given binary Turing machine $M$ halts on the all-blank tape.

---

# 13.3 Primitive Recursive and General ($\mu$-)Recursive Functions

Let us now step completely away from tapes, heads, and state tables—and enter a purely algebraic world. Suppose we had never heard of Turing machines and instead asked an algebraist or number theorist: *Which functions on $\mathbb{N}$ can be built from scratch by elementary arithmetic rules?*

This was the exact path explored by Dedekind, Skolem, Gödel, and Kleene. Remarkably, almost every function encountered in elementary number theory and proof theory—addition, multiplication, factorials, Euclidean division, prime enumeration, even syntax manipulation—falls inside a crisp, strictly total class called the **primitive recursive functions**. Yet as Wilhelm Ackermann discovered in 1928, primitive recursion alone is *not* enough to capture all intuitive algorithms. Adjoining a single new operation—**unbounded minimization** (searching for a zero without an a priori upper bound)—catapults us into the class of **partial $\mu$-recursive functions**, which Section 13.4 will prove coincides *precisely* with the Turing-computable partial functions!

## Primitive Recursive Functions and Relations

To define a class of functions inductively from the ground up, we start with the most trivial building blocks imaginable and specify how to construct more complex functions out of simpler ones.

> [!abstract] Definition: Initial Functions and Primitive Recursive Functions ($\mathrm{PR}$)
> 1. The **initial functions** are the following total functions on $\mathbb{N}$:
>    - the **zero function** $Z: \mathbb{N} \to \mathbb{N}$, defined by $Z(x) := 0$;
>    - the **successor function** $S: \mathbb{N} \to \mathbb{N}$, defined by $S(x) := x + 1$;
>    - for every $n \ge 1$ and $1 \le i \le n$, the **projection function** $P_i^n: \mathbb{N}^n \to \mathbb{N}$, defined by $P_i^n(x_1, \dots, x_n) := x_i$.
> 2. **Composition (Substitution):** Given $g: \mathbb{N}^m \to \mathbb{N}$ and $h_1, \dots, h_m: \mathbb{N}^k \to \mathbb{N}$ ($k, m \ge 1$), the function $f: \mathbb{N}^k \to \mathbb{N}$ obtained from $g, h_1, \dots, h_m$ by composition is
>    $$
>    f(\vec{x}) := g\bigl(h_1(\vec{x}), \dots, h_m(\vec{x})\bigr).
>    $$
> 3. **Primitive Recursion:**
>    - For $k \ge 1$, given $g: \mathbb{N}^k \to \mathbb{N}$ and $h: \mathbb{N}^{k+2} \to \mathbb{N}$, the function $f: \mathbb{N}^{k+1} \to \mathbb{N}$ obtained from $g$ and $h$ by primitive recursion is the unique total function satisfying
>      $$
>      \begin{aligned}
>      f(\vec{x}, 0) &= g(\vec{x}), \\
>      f(\vec{x}, y + 1) &= h\bigl(\vec{x}, y, f(\vec{x}, y)\bigr).
>      \end{aligned}
>      $$
>    - For $k = 0$ (parameter-free recursion), given a constant $c \in \mathbb{N}$ and $h: \mathbb{N}^2 \to \mathbb{N}$, the unary function $f: \mathbb{N} \to \mathbb{N}$ is defined by $f(0) = c$ and $f(y + 1) = h(y, f(y))$.
> 4. The class $\mathrm{PR}$ of **primitive recursive functions** is the smallest class of functions containing all initial functions and closed under composition and primitive recursion.
> 5. A $k$-ary relation $R \subseteq \mathbb{N}^k$ is **primitive recursive** if its characteristic function $\chi_R: \mathbb{N}^k \to \{0, 1\}$ (where $\chi_R(\vec{x}) = 1$ iff $\vec{x} \in R$) belongs to $\mathrm{PR}$.

Two quick technical sanity checks before we start building! First, by the Recursion Theorem on $\mathbb{N}$ (established in our construction of $\mathbb{N}$ in Chapter 5), the equations of primitive recursion always define a unique **total** function; hence, by structural induction on the definition of $\mathrm{PR}$, **every primitive recursive function is total**. Second, notice that parameter-free recursion ($k = 0$) is actually redundant once $k \ge 1$ recursion is available: first define the constant functions $C_c^n(\vec{x}) := S^c(Z(P_1^n(\vec{x})))$ via repeated composition of $S$ with $Z$; then given $c \in \mathbb{N}$ and $h(y, z) \in \mathrm{PR}$, define $\tilde{f}(x, y)$ by $k = 1$ primitive recursion with $\tilde{f}(x, 0) = C_c^1(x)$ and $\tilde{f}(x, y + 1) = h(P_2^3(x, y, \tilde{f}(x, y)), P_3^3(x, y, \tilde{f}(x, y)))$, and recover $f(y) = \tilde{f}(y, y) = \tilde{f}(P_1^1(y), P_1^1(y))$. Also note that projections and composition allow us to freely permute, repeat, or ignore variables in any primitive recursive function (for example, $f(x, y) := g(y, x, x) = g(P_2^2(x, y), P_1^2(x, y), P_1^2(x, y))$).

## Building the Primitive Recursive Toolkit

Let us systematically expand our repertoire from the bare initial functions $Z, S, P_i^n$ all the way to primes, finite sequence coding, and course-of-values recursion. Every single tool here will be used directly in Section 13.4 and Chapter 14!

### Elementary Arithmetic Operations

Each of the following functions belongs to $\mathrm{PR}$ by explicit primitive recursion and composition:

1. **Addition:**
   $$
   \begin{aligned}
   \mathrm{add}(x, 0) &= x = P_1^1(x), \\
   \mathrm{add}(x, y + 1) &= S\bigl(\mathrm{add}(x, y)\bigr) = S\bigl(P_3^3(x, y, \mathrm{add}(x, y))\bigr).
   \end{aligned}
   $$
2. **Multiplication:**
   $$
   \mathrm{mul}(x, 0) = Z(x) = 0, \qquad \mathrm{mul}(x, y + 1) = \mathrm{add}\bigl(\mathrm{mul}(x, y), x\bigr).
   $$
3. **Exponentiation** (with the combinatorial convention $0^0 = 1$):
   $$
   \mathrm{exp}(x, 0) = C_1^1(x) = 1, \qquad \mathrm{exp}(x, y + 1) = \mathrm{mul}\bigl(\mathrm{exp}(x, y), x\bigr).
   $$
4. **Factorial:**
   $$
   0! = 1, \qquad (y + 1)! = y! \cdot S(y).
   $$
5. **Truncated Predecessor $\mathrm{pred}(y) = \max(0, y - 1)$:**
   $$
   \mathrm{pred}(0) = 0, \qquad \mathrm{pred}(y + 1) = y = P_1^2\bigl(y, \mathrm{pred}(y)\bigr).
   $$
6. **Truncated Subtraction (Monus) $x \dot{-} y = \max(0, x - y)$:**
   $$
   x \dot{-} 0 = x, \qquad x \dot{-} (y + 1) = \mathrm{pred}(x \dot{-} y).
   $$
7. **Symmetric Distance:** $|x - y| := (x \dot{-} y) + (y \dot{-} x)$.
8. **Signum and Inverted Signum:**
   $$
   \mathrm{sg}(0) = 0, \quad \mathrm{sg}(y + 1) = 1; \qquad \overline{\mathrm{sg}}(0) = 1, \quad \overline{\mathrm{sg}}(y + 1) = 0.
   $$
   Thus $\mathrm{sg}(x) = 1$ if $x > 0$ and $0$ if $x = 0$, whereas $\overline{\mathrm{sg}}(x) = 1 \dot{-} \mathrm{sg}(x)$ flips $0$ and positive numbers.
9. **Minimum and Maximum:**
   $$
   \min(x, y) = x \dot{-} (x \dot{-} y), \qquad \max(x, y) = x + (y \dot{-} x).
   $$
   (Quick check: if $x \le y$, then $x \dot{-} y = 0$ so $\min = x$ and $\max = x + (y - x) = y$; if $x > y$, then $x \dot{-} y = x - y$ so $\min = x - (x - y) = y$ and $\max = x + 0 = x$.)

### Logic, Definition by Cases, Bounded Operators, and Bounded Minimization

The signum functions act as a bridge between arithmetic and logic, turning order relations and Boolean connectives into primitive recursive algebra.

> [!theorem] Proposition 13.3.0 (Closure Properties of Primitive Recursive Functions and Relations)
> 1. **Order and Equality:** The binary relations $=$, $\le$, and $<$ on $\mathbb{N}$ are primitive recursive.
> 2. **Boolean Combinations:** If $R_1, R_2 \subseteq \mathbb{N}^k$ are primitive recursive relations, then so are $\neg R_1$, $R_1 \land R_2$, $R_1 \lor R_2$, $R_1 \to R_2$, and $R_1 \leftrightarrow R_2$.
> 3. **Definition by Cases:** If $g_1, \dots, g_m: \mathbb{N}^k \to \mathbb{N}$ are in $\mathrm{PR}$ and $R_1, \dots, R_m \subseteq \mathbb{N}^k$ are pairwise disjoint, exhaustive primitive recursive relations (i.e., every $\vec{x} \in \mathbb{N}^k$ satisfies exactly one $R_j$), then the piecewise function
>    $$
>    f(\vec{x}) := \begin{cases} g_1(\vec{x}) & \text{if } R_1(\vec{x}), \\ \vdots \\ g_m(\vec{x}) & \text{if } R_m(\vec{x}) \end{cases}
>    $$
>    belongs to $\mathrm{PR}$.
> 4. **Bounded Sums and Products:** If $f(\vec{x}, i) \in \mathrm{PR}$, then the functions
>    $$
>    S_f(\vec{x}, z) := \sum_{i < z} f(\vec{x}, i), \qquad P_f(\vec{x}, z) := \prod_{i < z} f(\vec{x}, i)
>    $$
>    (where empty sums equal $0$ and empty products equal $1$) belong to $\mathrm{PR}$, and likewise for $\sum_{i \le z}$ and $\prod_{i \le z}$.
> 5. **Bounded Quantifiers:** If $R(\vec{x}, y)$ is a primitive recursive relation, then so are the relations
>    $$
>    \exists y < z \, R(\vec{x}, y), \qquad \forall y < z \, R(\vec{x}, y), \qquad \exists y \le z \, R(\vec{x}, y), \qquad \forall y \le z \, R(\vec{x}, y).
>    $$
> 6. **Bounded Minimization:** If $R(\vec{x}, y)$ is a primitive recursive relation, then the two bounded search functions
>    $$
>    (\mu y < z) \, R(\vec{x}, y) := \begin{cases} \text{least } y < z \text{ with } R(\vec{x}, y) & \text{if } \exists y < z \, R(\vec{x}, y), \\ z & \text{otherwise,} \end{cases}
>    $$
>    and
>    $$
>    (\mu y \le z) \, R(\vec{x}, y) := \begin{cases} \text{least } y \le z \text{ with } R(\vec{x}, y) & \text{if } \exists y \le z \, R(\vec{x}, y), \\ 0 & \text{otherwise} \end{cases}
>    $$
>    both belong to $\mathrm{PR}$.

**Proof:**
1. Simply write down their characteristic functions from our arithmetic toolkit:
   $$
   \chi_{=}(x, y) = \overline{\mathrm{sg}}(|x - y|), \qquad \chi_{\le}(x, y) = \overline{\mathrm{sg}}(x \dot{-} y), \qquad \chi_{<}(x, y) = \mathrm{sg}(y \dot{-} x).
   $$
2. Again, express the characteristic functions arithmetically:
   $$
   \chi_{\neg R_1} = 1 \dot{-} \chi_{R_1}, \qquad \chi_{R_1 \land R_2} = \chi_{R_1} \cdot \chi_{R_2}, \qquad \chi_{R_1 \lor R_2} = \mathrm{sg}(\chi_{R_1} + \chi_{R_2}).
   $$
   Implication ($R_1 \to R_2 \equiv \neg R_1 \lor R_2$) and biconditional follow immediately.
3. Because every $\vec{x}$ satisfies exactly one $R_j$, exactly one $\chi_{R_j}(\vec{x})$ equals $1$ and all others equal $0$, so
   $$
   f(\vec{x}) = \sum_{j=1}^m g_j(\vec{x}) \cdot \chi_{R_j}(\vec{x}) \in \mathrm{PR}.
   $$
4. $S_f$ and $P_f$ satisfy direct primitive recursions:
   $$
   \begin{aligned}
   S_f(\vec{x}, 0) &= 0, & S_f(\vec{x}, z + 1) &= S_f(\vec{x}, z) + f(\vec{x}, z), \\
   P_f(\vec{x}, 0) &= 1, & P_f(\vec{x}, z + 1) &= P_f(\vec{x}, z) \cdot f(\vec{x}, z).
   \end{aligned}
   $$
   For $\sum_{i \le z}$ and $\prod_{i \le z}$, simply substitute $S(z)$ in place of $z$.
5. Using bounded sums and products:
   $$
   \chi_{\exists y < z \, R}(\vec{x}, z) = \mathrm{sg}\!\left(\sum_{y < z} \chi_R(\vec{x}, y)\right), \qquad \chi_{\forall y < z \, R}(\vec{x}, z) = \prod_{y < z} \chi_R(\vec{x}, y).
   $$
   Notice that when $z = 0$, the empty sum is $0$ (so $\exists y < 0 \, R$ is false) and the empty product is $1$ (so $\forall y < 0 \, R$ is vacuously true!). Replacing $z$ by $S(z)$ handles $\exists y \le z$ and $\forall y \le z$.
6. Here is a wonderfully compact closed form for $(\mu y < z) \, R(\vec{x}, y)$:
   $$
   (\mu y < z) \, R(\vec{x}, y) = \sum_{u < z} \prod_{y \le u} \bigl(1 \dot{-} \chi_R(\vec{x}, y)\bigr).
   $$
   Let us check every case! Suppose $y_0 < z$ is the least witness satisfying $R(\vec{x}, y_0)$. For every $u < y_0$, every $y \le u$ has $1 \dot{-} \chi_R(\vec{x}, y) = 1$, so the inner product equals $1$; for every $u \ge y_0$, the factor $y = y_0$ makes the inner product $0$. Hence the outer sum adds $1$ exactly $y_0$ times (for $u = 0, 1, \dots, y_0 - 1$), returning $y_0$! If no $y < z$ satisfies $R(\vec{x}, y)$, every inner product is $1$, so the outer sum returns $z$ (including $0$ when $z = 0$). Since bounded sums and products preserve $\mathrm{PR}$, $(\mu y < z) \, R(\vec{x}, y) \in \mathrm{PR}$. Finally,
   $$
   (\mu y \le z) \, R(\vec{x}, y) = \chi_{\exists y \le z \, R}(\vec{x}, z) \cdot (\mu y < z + 1) \, R(\vec{x}, y) \in \mathrm{PR}.
   $$
   $\blacksquare$

### Number Theory and the $n$-th Prime Function

With bounded quantifiers and bounded minimization in hand, elementary number theory falls into $\mathrm{PR}$ almost effortlessly:

1. **Euclidean Quotient and Remainder:** For $a, b \in \mathbb{N}$:
   - If $b > 0$, then $b \cdot (a + 1) \ge a + 1 > a$, so there is always a least $q \le a$ such that $a < b \cdot (q + 1)$; that unique $q$ satisfies $bq \le a < b(q + 1)$, which is the Euclidean quotient! Defining $\mathrm{quot}(a, 0) := 0$ by cases,
     $$
     \mathrm{quot}(a, b) := \begin{cases} (\mu q \le a)\bigl(a < b \cdot (q + 1)\bigr) & \text{if } b > 0, \\ 0 & \text{if } b = 0, \end{cases}
     $$
     and
     $$
     \mathrm{rem}(a, b) := a \dot{-} \bigl(b \cdot \mathrm{quot}(a, b)\bigr).
     $$
     Thus both $\mathrm{quot}$ and $\mathrm{rem}$ belong to $\mathrm{PR}$, and $a = b \cdot \mathrm{quot}(a, b) + \mathrm{rem}(a, b)$ holds for *all* $a, b \in \mathbb{N}$ (with $0 \le \mathrm{rem}(a, b) < b$ whenever $b > 0$).
2. **Divisibility:** $b \mid a \iff \exists q \le a \, (b \cdot q = a)$. Notice this works even for $b = 0$ ($0 \mid 0$ holds with $q = 0$, while $0 \mid a$ is false for $a > 0$), so divisibility is a primitive recursive binary relation.
3. **Primality:**
   $$
   \mathrm{Prime}(n) \iff (n \ge 2) \land \forall d < n \, \bigl(d \mid n \to d \le 1\bigr).
   $$
   By Proposition 13.3.0(2, 5), $\mathrm{Prime}$ is primitive recursive!
4. **The $n$-th Prime Function $p_n$** (indexed from $0$: $p_0 = 2, p_1 = 3, p_2 = 5, p_3 = 7, \dots$):
   Can we define $p_{n+1}$ from $p_n$ via *bounded* minimization? We just need an explicit primitive recursive upper bound on the next prime after $p_n$! Euclid's classic proof of the infinitude of primes (Chapter 5) hands us one on a silver platter: the integer $N := p_n! + 1 \ge 3$ has some prime divisor $q \le N$, and no prime $p \le p_n$ can divide $N$ (since $p \mid p_n!$ would force $p \mid (N - p_n!) = 1$). Therefore $p_n < q \le p_n! + 1$, which guarantees that the very next prime $p_{n+1}$ satisfies $p_{n+1} \le p_n! + 1$! Hence
   $$
   \begin{aligned}
   p_0 &= 2, \\
   p_{n+1} &= \bigl(\mu q \le p_n! + 1\bigr)\bigl(q > p_n \land \mathrm{Prime}(q)\bigr)
   \end{aligned}
   $$
   is a valid primitive recursion using bounded minimization (Proposition 13.3.0(6) and composition with $y \mapsto y! + 1$), so $n \mapsto p_n$ belongs to $\mathrm{PR}$!

### Prime-Power Sequence Coding and Course-of-Values Recursion

We are now ready to prove that the prime-power sequence coding we introduced in Section 13.2—and which Chapter 14 will use to arithmetize all of first-order syntax and Hilbert proofs—is completely primitive recursive!

> [!theorem] Theorem 13.3.1 (Prime-Power Sequence Coding)
> Encode each finite sequence $(a_0, a_1, \dots, a_{k-1}) \in \mathbb{N}^k$ by the natural number
> $$
> \langle a_0, a_1, \dots, a_{k-1} \rangle := \prod_{i < k} p_i^{a_i + 1},
> $$
> with the empty sequence ($k = 0$) encoded by $\langle \rangle := 1$. Then:
> 1. The coding is injective: two finite sequences have the same code if and only if they have the same length and identical entries.
> 2. For every fixed $k \ge 1$, the $k$-ary encoding map $(a_0, \dots, a_{k-1}) \mapsto \langle a_0, \dots, a_{k-1} \rangle$ belongs to $\mathrm{PR}$.
> 3. The following predicate and decoding/manipulation functions all belong to $\mathrm{PR}$:
>    - **Sequence recognition:** $\mathrm{Seq}(s) \iff s$ is the code of some (possibly empty) finite sequence;
>    - **Length:** $\mathrm{lh}(s) = k$ if $s = \langle a_0, \dots, a_{k-1} \rangle$ (and $0$ otherwise);
>    - **Component extraction:** $(s)_i = a_i$ if $s = \langle a_0, \dots, a_{k-1} \rangle$ and $i < k$ (and $0$ if $i \ge k$ or $s = 0$);
>    - **Concatenation:** $s \ast t = \langle a_0, \dots, a_{m-1}, b_0, \dots, b_{n-1} \rangle$ whenever $s = \langle a_0, \dots, a_{m-1} \rangle$ and $t = \langle b_0, \dots, b_{n-1} \rangle$.

**Proof:**
1. **Injectivity** follows immediately from the Fundamental Theorem of Arithmetic (Chapter 5): every exponent $a_i + 1$ is strictly positive, so $p_i \mid s$ if and only if $i < k$, uniquely fixing both the length $k$ and each entry $a_i = v_{p_i}(s) - 1$.
2. For fixed $k \ge 1$, $\langle a_0, \dots, a_{k-1} \rangle = p_0^{a_0 + 1} \cdot p_1^{a_1 + 1} \cdots p_{k-1}^{a_{k-1} + 1}$ is a composition of constants, $S$, $\mathrm{exp}$, and $\mathrm{mul}$, hence in $\mathrm{PR}$.
3. First observe by induction on $j$ that $p_j \ge j + 2 > j$ for all $j \in \mathbb{N}$ (base: $p_0 = 2 > 0$; step: $p_{j+1} \ge p_j + 1 \ge j + 3$). Consequently, if $s \ge 1$ and $p_j \mid s$, then $j < p_j \le s$.
   - **Sequence recognition $\mathrm{Seq}(s)$:** A positive integer $s \ge 1$ is a valid sequence code if and only if the set of primes dividing $s$ is a contiguous initial segment $\{p_0, \dots, p_{k-1}\}$ (empty when $s = 1$). Because every prime divisor $p_j$ of $s$ satisfies $j < s$, this holds iff
     $$
     \mathrm{Seq}(s) \iff (s \ge 1) \land \forall i < s \, \forall j < s \, \Bigl((i < j \land p_j \mid s) \to p_i \mid s\Bigr).
     $$
     Indeed, for $s = 1$ no $p_j$ divides $1$ so $\mathrm{Seq}(1)$ holds ($1 = \langle \rangle$); for $s > 1$ satisfying the formula, letting $k - 1$ be the largest $j$ with $p_j \mid s$, every $i < k$ satisfies $p_i \mid s$ while no $p_j$ with $j \ge k$ divides $s$, so $s = \prod_{i < k} p_i^{e_i}$ with all $e_i \ge 1$. By Proposition 13.3.0, $\mathrm{Seq} \in \mathrm{PR}$.
   - **Length $\mathrm{lh}(s)$:** If $s = \langle a_0, \dots, a_{k-1} \rangle$, then $p_i \mid s$ for $i < k$ and $p_k \nmid s$. Moreover, $k \le s$ (for $k = 0$, $0 \le 1$; for $k \ge 1$, $k < 2^k \le \prod_{i < k} p_i \le s$). Hence $k$ is the least $i \le s$ with $p_i \nmid s$:
     $$
     \mathrm{lh}(s) := \begin{cases} (\mu i \le s)(p_i \nmid s) & \text{if } \mathrm{Seq}(s), \\ 0 & \text{otherwise,} \end{cases}
     $$
     which is in $\mathrm{PR}$ by definition by cases and bounded minimization.
   - **Component extraction $(s)_i$:** For any $s \ge 1$ and any $i \in \mathbb{N}$, since $p_i^{s+1} \ge 2^{s+1} > s$, we have $p_i^{s+1} \nmid s$. Thus the exact exponent of $p_i$ in the prime factorization of $s$ is the least $e \le s$ such that $p_i^{e+1} \nmid s$:
     $$
     (s)_i := \begin{cases} \bigl((\mu e \le s)\,\neg(p_i^{e+1} \mid s)\bigr) \dot{-} 1 & \text{if } s \ge 1, \\ 0 & \text{if } s = 0. \end{cases}
     $$
     If $s = \langle a_0, \dots, a_{k-1} \rangle$ and $i < k$, the exact exponent is $a_i + 1$, so $(s)_i = (a_i + 1) \dot{-} 1 = a_i$; if $i \ge k$, the exponent is $0$, so $(s)_i = 0 \dot{-} 1 = 0$. Clearly $(s, i) \mapsto (s)_i$ belongs to $\mathrm{PR}$. (Notice also the handy bound: whenever $s \ge 1$, $(s)_i < s$, because $a_i < a_i + 1 < 2^{a_i + 1} \le p_i^{a_i + 1} \le s$.)
   - **Concatenation $s \ast t$:** Simply multiply $s$ by the entries of $t$ shifted up to primes starting at index $\mathrm{lh}(s)$:
     $$
     s \ast t := s \cdot \prod_{j < \mathrm{lh}(t)} p_{\mathrm{lh}(s) + j}^{(t)_j + 1}.
     $$
     When $s = \langle a_0, \dots, a_{m-1} \rangle$ and $t = \langle b_0, \dots, b_{n-1} \rangle$, this yields $\bigl(\prod_{i < m} p_i^{a_i + 1}\bigr) \cdot \bigl(\prod_{j < n} p_{m+j}^{b_j + 1}\bigr) = \langle a_0, \dots, a_{m-1}, b_0, \dots, b_{n-1} \rangle$ (checking edge cases: if $t = 1$, $\mathrm{lh}(t) = 0$ and the empty product is $1$, giving $s$; if $s = 1$, $\mathrm{lh}(s) = 0$, giving $t$). By bounded product and composition, $(s, t) \mapsto s \ast t$ belongs to $\mathrm{PR}$. $\blacksquare$

Ordinary primitive recursion lets $f(\vec{x}, y + 1)$ depend *only* on the single immediately preceding value $f(\vec{x}, y)$. What if a definition needs to look back at *two* prior values (like Fibonacci), or *all* earlier values $f(\vec{x}, 0), \dots, f(\vec{x}, y - 1)$ (like strong induction)? Prime-power coding lets us bundle the entire history into a single natural number, turning strong recursion into ordinary primitive recursion!

> [!theorem] Theorem 13.3.2 (Course-of-Values Recursion Theorem)
> Let $G: \mathbb{N}^{k+2} \to \mathbb{N}$ be a primitive recursive function ($k \ge 0$). Define $f: \mathbb{N}^{k+1} \to \mathbb{N}$ uniquely by
> $$
> f(\vec{x}, y) := G\Bigl(\vec{x}, \, y, \, \bigl\langle f(\vec{x}, 0), f(\vec{x}, 1), \dots, f(\vec{x}, y - 1) \bigr\rangle\Bigr),
> $$
> where for $y = 0$ the sequence argument is the empty sequence code $\langle \rangle = 1$. Then $f$ is primitive recursive.

**Proof:** Define the **history function** $\tilde{f}: \mathbb{N}^{k+1} \to \mathbb{N}$ by
$$
\tilde{f}(\vec{x}, y) := \bigl\langle f(\vec{x}, 0), f(\vec{x}, 1), \dots, f(\vec{x}, y - 1) \bigr\rangle.
$$
Observe that $\tilde{f}$ satisfies an **ordinary** primitive recursion:
$$
\begin{aligned}
\tilde{f}(\vec{x}, 0) &= 1, \\
\tilde{f}(\vec{x}, y + 1) &= \tilde{f}(\vec{x}, y) \cdot p_y^{G(\vec{x}, y, \tilde{f}(\vec{x}, y)) + 1}.
\end{aligned}
$$
Let us verify this by induction on $y$: at $y = 0$, $\tilde{f}(\vec{x}, 0) = 1 = \langle \rangle$; assuming $\tilde{f}(\vec{x}, y) = \langle f(\vec{x}, 0), \dots, f(\vec{x}, y - 1) \rangle$, we have $G(\vec{x}, y, \tilde{f}(\vec{x}, y)) = f(\vec{x}, y)$ by definition of $f$, so multiplying by $p_y^{f(\vec{x}, y) + 1}$ produces $\langle f(\vec{x}, 0), \dots, f(\vec{x}, y - 1), f(\vec{x}, y) \rangle = \tilde{f}(\vec{x}, y + 1)$.

Because $G$, $p_y$, $\mathrm{exp}$, $S$, and $\mathrm{mul}$ are all primitive recursive, ordinary primitive recursion places $\tilde{f} \in \mathrm{PR}$. Finally, we recover $f$ by a single composition:
$$
f(\vec{x}, y) = G\bigl(\vec{x}, y, \tilde{f}(\vec{x}, y)\bigr) = \bigl(\tilde{f}(\vec{x}, y + 1)\bigr)_y,
$$
proving $f \in \mathrm{PR}$. $\blacksquare$

*(Note that **simultaneous primitive recursion**—defining $m$ functions $f_1, \dots, f_m$ mutually from their previous values—also stays within $\mathrm{PR}$, as you will prove rigorously in Problem 13.3.2!)*

Let us put the Course-of-Values Recursion Theorem to work right away.

> [!example] Example: Primitive Recursiveness of the Fibonacci Sequence
> Define the Fibonacci sequence $F: \mathbb{N} \to \mathbb{N}$ by $F(0) = 0$, $F(1) = 1$, and $F(y) = F(y - 1) + F(y - 2)$ for all $y \ge 2$. Prove rigorously that $F \in \mathrm{PR}$.

**Solution:**
Because $F(y)$ depends on both $F(y - 1)$ and $F(y - 2)$, we invoke Theorem 13.3.2 (with $k = 0$ parameters). Define $G: \mathbb{N}^2 \to \mathbb{N}$ by cases (Proposition 13.3.0(3)):
$$
G(y, s) := \begin{cases}
0 & \text{if } y = 0, \\
1 & \text{if } y = 1, \\
(s)_{y \dot{-} 1} + (s)_{y \dot{-} 2} & \text{if } y \ge 2.
\end{cases}
$$
First check that $G \in \mathrm{PR}$: the three conditions $y = 0$, $y = 1$, and $y \ge 2$ are pairwise disjoint and exhaustive primitive recursive relations, and each branch is built from constants, component extraction $(s)_i$ (Theorem 13.3.1), monus $\dot{-}$, and addition.

Now verify that $F(y) = G\bigl(y, \langle F(0), \dots, F(y - 1) \rangle\bigr)$ for every $y \in \mathbb{N}$:
- For $y = 0$: $G(0, \langle \rangle) = 0 = F(0)$.
- For $y = 1$: $G(1, \langle F(0) \rangle) = 1 = F(1)$.
- For $y \ge 2$: setting $s = \langle F(0), \dots, F(y - 1) \rangle$, both $y - 1 < y$ and $y - 2 < y$, so $(s)_{y \dot{-} 1} = F(y - 1)$ and $(s)_{y \dot{-} 2} = F(y - 2)$, whence $G(y, s) = F(y - 1) + F(y - 2) = F(y)$.

By the Course-of-Values Recursion Theorem (Theorem 13.3.2), $F \in \mathrm{PR}$. $\blacksquare$

## Beyond Primitive Recursion: Ackermann's Function

After seeing that $+$, $\cdot$, exponentiation, factorials, primes, sequence coding, and strong recursion are *all* primitive recursive, you might be forgiven for guessing that $\mathrm{PR}$ already captures *every* total computable function! In fact, in the 1920s, Hilbert conjectured precisely that—until his student Wilhelm Ackermann refuted it in 1928 (later simplified to two variables by Rózsa Péter in 1935).

Think about the hierarchy of arithmetic operations:
- level $0$: successor $y \mapsto y + 1$;
- level $1$: addition (iterating successor);
- level $2$: multiplication (iterating addition);
- level $3$: exponentiation (iterating multiplication);
- level $4$: tetration / power towers (iterating exponentiation); and so on.

Each individual level is primitive recursive, because it performs one more nested primitive recursion. What happens if we package *all* levels into a single two-variable function $A(x, y)$—where $x$ selects the recursion depth—and then diagonalize along $n \mapsto A(n, n)$?

> [!abstract] Definition: The Ackermann–Péter Function
> The **Ackermann–Péter function** $A: \mathbb{N}^2 \to \mathbb{N}$ is defined by the double recursion:
> $$
> \begin{aligned}
> A(0, y) &= y + 1, \\
> A(x + 1, 0) &= A(x, 1), \\
> A(x + 1, y + 1) &= A\bigl(x, A(x + 1, y)\bigr).
> \end{aligned}
> $$

Let us inspect its first few rows: $A(0, y) = y + 1$, $A(1, y) = y + 2$, $A(2, y) = 2y + 3$, $A(3, y) = 2^{y+3} - 3$, and $A(4, y) = \underbrace{2^{2^{\cdot^{\cdot^{2}}}}}_{y+3} - 3$ (a tower of $y + 3$ twos, minus $3$!). We now prove rigorously that $A$ is a well-defined, total, mechanically computable function that *strictly outgrows* every primitive recursive function.

> [!figure] Figure Placeholder: Figure 13.3 - Fixed Rows and the Ackermann Diagonal
> *Compare the growth of $A(x,y)$ along the first four fixed rows with the path of $A(n,n)$ through the table. Each diagonal step changes the recursion level as well as the argument.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch13 - Turing Machines, Recursive Functions, and Computability/fig_13_3_ackermann_rows/fig_13_3_ackermann_rows.webp`

> [!theorem] Theorem 13.3.3 (Ackermann's Function Is Total Computable Yet Not Primitive Recursive)
> 1. The defining equations determine a unique total function $A: \mathbb{N}^2 \to \mathbb{N}$, which is mechanically computable.
> 2. **(Majorization Theorem):** For every $k$-ary primitive recursive function $f: \mathbb{N}^k \to \mathbb{N}$, there exists a constant $c \in \mathbb{N}$ such that for all $x_1, \dots, x_k \in \mathbb{N}$,
>    $$
>    f(x_1, \dots, x_k) < A\bigl(c, \max(x_1, \dots, x_k)\bigr).
>    $$
> 3. Consequently, neither the diagonal function $a(n) := A(n, n)$ nor $A(x, y)$ itself is primitive recursive.

**Proof:**
**Part 1 (Totality and Computability):** Under the lexicographic well-ordering on $\mathbb{N} \times \mathbb{N}$ (of order type $\omega^2$, Chapter 7), every recursive call on the right-hand side is strictly smaller than the left-hand side: $(x, 1) <_{\mathrm{lex}} (x + 1, 0)$, $(x + 1, y) <_{\mathrm{lex}} (x + 1, y + 1)$, and $(x, z) <_{\mathrm{lex}} (x + 1, y + 1)$ for every $z$. Equivalently, by outer induction on $x$ and inner induction on $y$: for $x = 0$, $A(0, y) = y + 1$ is uniquely defined for all $y$; assuming $A(x, \cdot)$ is total, $A(x + 1, 0) = A(x, 1)$ is defined, and if $A(x + 1, y)$ is defined then $A(x + 1, y + 1) = A(x, A(x + 1, y))$ is defined by the outer inductive hypothesis.

Why is $A$ mechanically computable? Maintain a finite stack (sequence) of natural numbers $[x_1, x_2, \dots, x_m, v]$ representing the nested expression $A(x_1, A(x_2, \dots, A(x_m, v) \cdots))$, initialized to $[x, y]$. While the stack has length $\ge 2$, pop its top two elements $(u, v)$: if $u = 0$, push $v + 1$; if $u > 0$ and $v = 0$, push $(u - 1, 1)$; if $u > 0$ and $v > 0$, push $(u - 1, u, v - 1)$. Each rewrite step preserves the value of the nested expression and strictly decreases the stack under the multiset/lexicographic ordinal measure in $\omega^\omega$ (or simply executes the exact finite evaluation tree guaranteed by part 1), so a Turing machine implementing this stack always halts with $A(x, y)$! (Even better, in Section 13.4 we will see directly that $A$ is total $\mu$-recursive.)

**Part 2 (Monotonicity Lemmas and Majorization):** First we establish four crisp monotonicity properties of $A$ plus the closed form for row $2$:

- **(M1) $y < A(x, y)$ for all $x, y \in \mathbb{N}$:**
  Outer induction on $x$, inner on $y$. Base $x = 0$: $A(0, y) = y + 1 > y$. Step $x \to x + 1$: at $y = 0$, $A(x + 1, 0) = A(x, 1) > 1 > 0$; at $y \to y + 1$, by inner IH $A(x + 1, y) > y$ (so $A(x + 1, y) \ge y + 1$), and by outer IH $A(x + 1, y + 1) = A(x, A(x + 1, y)) > A(x + 1, y) \ge y + 1$.
- **(M2) $A(x, y) < A(x, y + 1)$ for all $x, y \in \mathbb{N}$** (strictly increasing in $y$):
  For $x = 0$, $y + 1 < y + 2$. For $x + 1$, $A(x + 1, y + 1) = A(x, A(x + 1, y)) > A(x + 1, y)$ immediately by (M1).
- **(M3) $A(x, y + 1) \le A(x + 1, y)$ for all $x, y \in \mathbb{N}$:**
  Fix $x$ and induct on $y$. Base $y = 0$: $A(x, 1) = A(x + 1, 0)$. Step $y \to y + 1$: by IH and (M1), $A(x + 1, y) \ge A(x, y + 1) > y + 1$, so $y + 2 \le A(x + 1, y)$. Since $A(x, \cdot)$ is strictly increasing by (M2), $A(x, y + 2) \le A(x, A(x + 1, y)) = A(x + 1, y + 1)$.
- **(M4) $A(x, y) < A(x + 1, y)$ for all $x, y \in \mathbb{N}$** (strictly increasing in $x$):
  Immediate from (M2) and (M3): $A(x, y) < A(x, y + 1) \le A(x + 1, y)$.
- **(M5) $A(2, z) = 2z + 3$ for all $z \in \mathbb{N}$:**
  First check by induction on $z$ that $A(1, z) = z + 2$: $A(1, 0) = A(0, 1) = 2$, and $A(1, z + 1) = A(0, A(1, z)) = (z + 2) + 1 = (z + 1) + 2$. Then for row $2$: $A(2, 0) = A(1, 1) = 3$, and $A(2, z + 1) = A(1, A(2, z)) = (2z + 3) + 2 = 2(z + 1) + 3$.

Now write $M(\vec{x}) := \max(x_1, \dots, x_k)$. We prove the **Majorization Theorem** by structural induction on the derivation of $f \in \mathrm{PR}$:

- **Zero $Z(x) = 0$:** $0 < x + 1 = A(0, x)$. Choose $c = 0$.
- **Successor $S(x) = x + 1$:** $x + 1 < x + 2 = A(1, x)$. Choose $c = 1$.
- **Projections $P_i^n(\vec{x}) = x_i$:** $x_i \le M(\vec{x}) < M(\vec{x}) + 1 = A(0, M(\vec{x}))$. Choose $c = 0$.
- **Composition $f(\vec{x}) = g(h_1(\vec{x}), \dots, h_m(\vec{x}))$:**
  By the inductive hypothesis, there exist $c_0, c_1, \dots, c_m \in \mathbb{N}$ such that $g(\vec{u}) < A(c_0, M(\vec{u}))$ and $h_j(\vec{x}) < A(c_j, M(\vec{x}))$ for each $1 \le j \le m$. Set $d := \max(c_0, c_1, \dots, c_m)$ and $y := M(\vec{x})$. By (M4), $h_j(\vec{x}) < A(c_j, y) \le A(d, y)$ for all $j$, so $\max_j h_j(\vec{x}) < A(d, y)$. Applying (M4), (M2), the defining equation of $A$, and (M3):
  $$
  \begin{aligned}
  f(\vec{x}) &< A\bigl(c_0, \max_j h_j(\vec{x})\bigr) \le A\bigl(d, A(d, y)\bigr) \\
  &< A\bigl(d, A(d + 1, y)\bigr) = A(d + 1, y + 1) \le A(d + 2, y).
  \end{aligned}
  $$
  Thus $c := d + 2$ works!
- **Primitive Recursion $f(\vec{x}, 0) = g(\vec{x})$, $f(\vec{x}, y + 1) = h(\vec{x}, y, f(\vec{x}, y))$:**
  By the inductive hypothesis, there exist $c_1, c_2 \in \mathbb{N}$ such that $g(\vec{x}) < A(c_1, M(\vec{x}))$ and $h(\vec{x}, y, z) < A(c_2, \max(M(\vec{x}), y, z))$. Set $d := \max(c_1, c_2, 1)$ (so $d + 1 \ge 2$) and write $m := M(\vec{x})$. We first prove by induction on $y$ that
  $$
  f(\vec{x}, y) < A(d + 1, m + y) \quad \text{for all } y \in \mathbb{N}.
  $$
  - *Base $y = 0$:* $f(\vec{x}, 0) = g(\vec{x}) < A(c_1, m) \le A(d, m) < A(d + 1, m) = A(d + 1, m + 0)$ by (M4).
  - *Step $y \to y + 1$:* By IH, $f(\vec{x}, y) < A(d + 1, m + y)$. By (M1), both $m \le m + y < A(d + 1, m + y)$ and $y \le m + y < A(d + 1, m + y)$. Hence $\max(m, y, f(\vec{x}, y)) < A(d + 1, m + y)$, so by (M4) and (M2):
    $$
    f(\vec{x}, y + 1) = h\bigl(\vec{x}, y, f(\vec{x}, y)\bigr) < A\bigl(c_2, A(d + 1, m + y)\bigr) \le A\bigl(d, A(d + 1, m + y)\bigr) = A(d + 1, m + y + 1).
    $$
  Now let $M := \max(m, y) = \max(x_1, \dots, x_k, y)$. Then $m + y \le 2M < 2M + 3 = A(2, M)$ by (M5). Because $d + 1 \ge 2$, (M4) yields $A(2, M) \le A(d + 1, M) < A(d + 2, M)$. Combining this with (M2) and (M3):
  $$
  f(\vec{x}, y) < A(d + 1, m + y) < A\bigl(d + 1, A(d + 2, M)\bigr) = A(d + 2, M + 1) \le A(d + 3, M).
  $$
  Thus $c := d + 3$ works! (Parameter-free recursion reduces to $k = 1$ as noted earlier.)

**Part 3 ($a(n) = A(n, n) \notin \mathrm{PR}$):** Suppose for contradiction that $a(n) = A(n, n)$ belonged to $\mathrm{PR}$. By Part 2, there would exist $c \in \mathbb{N}$ such that $A(n, n) < A(c, n)$ for *every* $n \in \mathbb{N}$. Setting $n = c$ gives $A(c, c) < A(c, c)$, contradiction! Since $a(n) = A(P_1^1(n), P_1^1(n))$ is obtained from $A$ by composition, $A$ itself cannot belong to $\mathrm{PR}$ either. $\blacksquare$

Ackermann's theorem shows that $\mathrm{PR}$ fails to capture all total computable functions because of *growth rate*. Before we introduce the missing closure operator, let us see an even shorter, purely diagonal explanation of the exact same gap!

> [!example] Example: No Universal Evaluator for $\mathrm{PR}$ Can Be Primitive Recursive
> Prove that there does **not** exist a binary primitive recursive function $E: \mathbb{N}^2 \to \mathbb{N}$ that enumerates all unary primitive recursive functions (that is, such that for every unary $f \in \mathrm{PR}$, there exists $e \in \mathbb{N}$ with $E(e, x) = f(x)$ for all $x \in \mathbb{N}$). Explain why this immediately implies that there exists a total computable function outside $\mathrm{PR}$.

**Solution:**
Suppose for contradiction that such a primitive recursive function $E: \mathbb{N}^2 \to \mathbb{N}$ existed. Define the unary function
$$
d(x) := S\bigl(E(x, x)\bigr) = E(x, x) + 1.
$$
Because $E \in \mathrm{PR}$ and $S, P_1^1 \in \mathrm{PR}$, $d$ is obtained from $E, S, P_1^1$ by composition, so $d \in \mathrm{PR}$! By our assumption on $E$, there must exist some index $e_0 \in \mathbb{N}$ such that $d(x) = E(e_0, x)$ for all $x \in \mathbb{N}$. Plugging in $x = e_0$ gives
$$
E(e_0, e_0) = d(e_0) = E(e_0, e_0) + 1,
$$
which is impossible! Hence no primitive recursive universal evaluator $E$ exists.

Now notice the conceptual payoff: the syntax of primitive recursive definitions (finite derivation trees built from the symbols $Z, S, P_i^n$, composition, and primitive recursion) is completely effective and can be encoded in $\mathbb{N}$ so that a mechanical interpreter $E_{\mathrm{PR}}(e, x)$ decodes the $e$-th valid $\mathrm{PR}$ definition and evaluates it on input $x$ (defaulting to $0$ on invalid codes). Because every primitive recursive function is total, $E_{\mathrm{PR}}(e, x)$ is a **total computable** function enumerating all unary functions in $\mathrm{PR}$. By the diagonal argument above, $E_{\mathrm{PR}}$ (and its diagonal $x \mapsto E_{\mathrm{PR}}(x, x) + 1$) *cannot* belong to $\mathrm{PR}$! $\blacksquare$

## General ($\mu$-)Recursive Functions

Why did primitive recursion miss functions like $A(x, y)$ and $E_{\mathrm{PR}}(e, x)$? Every primitive recursion is a *bounded* `for`-loop: before the loop begins, you already know it will execute exactly $y$ iterations. What makes a general algorithm—like a Turing machine—more powerful is the ability to run a **`while`-loop**: keep searching $y = 0, 1, 2, \dots$ until a target condition finally holds, with *no* advance upper bound on how long the search might take!

Of course, the moment you allow unbounded searches, you pay an unavoidable price: some searches never find a witness and therefore run forever. That is *precisely* how partiality enters our algebraic world!

> [!abstract] Definition: Unbounded Minimization ($\mu$-Operator) and Partial / Total Recursive Functions
> 1. **Unbounded Minimization ($\mu$-Operator):** Given a partial function $g: \mathbb{N}^{k+1} \rightharpoonup \mathbb{N}$ ($k \ge 1$), the partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ written
>    $$
>    f(\vec{x}) \simeq \mu y \, [g(\vec{x}, y) = 0]
>    $$
>    is defined by:
>    $$
>    f(\vec{x}) \downarrow = y \iff g(\vec{x}, y)\downarrow = 0 \;\land\; \forall j < y \, \bigl(g(\vec{x}, j)\downarrow \;\land\; g(\vec{x}, j) \neq 0\bigr).
>    $$
>    If no such $y \in \mathbb{N}$ exists, then $f(\vec{x})\uparrow$.
> 2. **Partial Recursive ($\mu$-Recursive) Functions:** The class of **partial recursive** (or **partial $\mu$-recursive**) functions is the smallest class of partial functions $\mathbb{N}^k \rightharpoonup \mathbb{N}$ ($k \ge 1$) containing the initial functions $Z, S, P_i^n$ and closed under:
>    - **strict composition**: $f(\vec{x}) \simeq g(h_1(\vec{x}), \dots, h_m(\vec{x}))$;
>    - **primitive recursion** (extended strictly to partial functions):
>      $$
>      f(\vec{x}, 0) \simeq g(\vec{x}), \qquad f(\vec{x}, y + 1) \simeq h\bigl(\vec{x}, y, f(\vec{x}, y)\bigr),
>      $$
>      where $f(\vec{x}, y + 1)\downarrow$ requires $f(\vec{x}, y)\downarrow$ and $h(\vec{x}, y, f(\vec{x}, y))\downarrow$;
>    - **unbounded minimization**: $f(\vec{x}) \simeq \mu y \, [g(\vec{x}, y) = 0]$.
> 3. **Total Recursive Functions:** A **total recursive** (or simply **recursive**) function is a partial recursive function that is total ($\mathrm{dom}(f) = \mathbb{N}^k$).
> 4. **Recursive and r.e. Relations (Algebraic View):** A relation $R \subseteq \mathbb{N}^k$ is **recursive** if its characteristic function $\chi_R$ is total recursive, and **recursively enumerable** if $R = \mathrm{dom}(f)$ for some partial recursive function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$.

> [!warning] Why the Condition "$g(\vec{x}, j)\downarrow$ for all $j < y$" Is Non-Negotiable!
> Read the definition of $\mu y \, [g(\vec{x}, y) = 0]$ with eagle eyes! Why does it require $g(\vec{x}, j)$ to be *defined* and nonzero for every $j < y$, rather than merely saying "the least $y$ such that $g(\vec{x}, y)\downarrow = 0$"?
>
> Imagine how a machine evaluates $\mu y \, [g(\vec{x}, y) = 0]$: it tests $g(\vec{x}, 0)$, then $g(\vec{x}, 1)$, then $g(\vec{x}, 2)$, and so on sequentially. If $g(\vec{x}, 0)\uparrow$, the machine gets stuck forever testing $y = 0$—it can **never** move on to discover that $g(\vec{x}, 1) = 0$! Indeed, if we dropped the requirement $g(\vec{x}, j)\downarrow$, we could solve the Halting Problem: define the partial computable function $g(e, 0) \simeq 0 \cdot \varphi_e(e)$ (which equals $0$ iff $e \in K$, and diverges if $e \notin K$) and $g(e, y) := 0$ for all $y \ge 1$. Under a non-strict "least $y$ with $g(e, y)\downarrow = 0$", the search would return $0$ if $e \in K$ and $1$ if $e \notin K$—deciding $K$! Requiring $g(\vec{x}, j)\downarrow$ for all $j < y$ keeps $\mu$ faithfully mechanical.

> [!figure] Figure Placeholder: Figure 13.4 - When $\mu$ Cannot Reach a Zero
> *Compare two sequential searches with $g(\vec{x},1)=0$. A defined nonzero value at $y=0$ lets the search advance and return $1$. If the first test diverges, the second test never starts.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch13 - Turing Machines, Recursive Functions, and Computability/fig_13_4_strict_search/fig_13_4_strict_search.webp`

Notice also a shorthand we will frequently use: when $R(\vec{x}, y)$ is a primitive recursive (or recursive) relation, its negated characteristic function $1 \dot{-} \chi_R(\vec{x}, y)$ is *total*, so we abbreviate
$$
\mu y \, R(\vec{x}, y) := \mu y \, \bigl[1 \dot{-} \chi_R(\vec{x}, y) = 0\bigr],
$$
which returns the least $y \in \mathbb{N}$ such that $R(\vec{x}, y)$ holds, and diverges if no such $y$ exists.

We now stand at the summit overlooking two magnificent peaks: the mechanical world of Turing machines (Sections 13.1–13.2) and the algebraic world of $\mu$-recursive functions (Section 13.3). In the final section of this chapter, we prove that they are **the exact same mountain**.

## 13.3 Exercises

### Problem 13.3.1: Primitive Recursive Number Theory and Cantor Pairing

> [!abstract] Problem Statement
> Prove rigorously that each of the following functions belongs to $\mathrm{PR}$:
> 1. Integer square root: $f(x) := \lfloor \sqrt{x} \rfloor$.
> 2. Greatest common divisor $\gcd(a, b)$ (with $\gcd(0, 0) := 0$) and least common multiple $\mathrm{lcm}(a, b)$ (with $\mathrm{lcm}(a, 0) = \mathrm{lcm}(0, b) := 0$).
> 3. Cantor's pairing bijection $\pi: \mathbb{N}^2 \to \mathbb{N}$ from Chapter 6.3,
>    $$
>    \pi(x, y) := \frac{(x + y)(x + y + 1)}{2} + y,
>    $$
>    together with its two inverse projection functions $\pi_1, \pi_2: \mathbb{N} \to \mathbb{N}$ satisfying $\pi(\pi_1(z), \pi_2(z)) = z$ and $\pi_1(\pi(x, y)) = x$, $\pi_2(\pi(x, y)) = y$.

### Problem 13.3.2: Simultaneous Primitive Recursion

> [!abstract] Problem Statement
> Suppose $g_1, g_2: \mathbb{N}^k \to \mathbb{N}$ and $h_1, h_2: \mathbb{N}^{k+3} \to \mathbb{N}$ are primitive recursive functions, and define $f_1, f_2: \mathbb{N}^{k+1} \to \mathbb{N}$ by **simultaneous primitive recursion**:
> $$
> \begin{aligned}
> f_1(\vec{x}, 0) &= g_1(\vec{x}), & f_1(\vec{x}, y + 1) &= h_1\bigl(\vec{x}, y, f_1(\vec{x}, y), f_2(\vec{x}, y)\bigr), \\
> f_2(\vec{x}, 0) &= g_2(\vec{x}), & f_2(\vec{x}, y + 1) &= h_2\bigl(\vec{x}, y, f_1(\vec{x}, y), f_2(\vec{x}, y)\bigr).
> \end{aligned}
> $$
> Prove rigorously that both $f_1$ and $f_2$ belong to $\mathrm{PR}$, and generalize your proof to $m$ mutually defined functions $f_1, \dots, f_m$.

### Problem 13.3.3: Bounded Quantifiers and Minimization with a Primitive Recursive Bound

> [!abstract] Problem Statement
> Let $R \subseteq \mathbb{N}^{k+1}$ be a primitive recursive relation and let $g: \mathbb{N}^k \to \mathbb{N}$ be a primitive recursive function. Prove that:
> 1. The relations $Q_1(\vec{x}) :\iff \exists y \le g(\vec{x}) \, R(\vec{x}, y)$ and $Q_2(\vec{x}) :\iff \forall y \le g(\vec{x}) \, R(\vec{x}, y)$ are primitive recursive.
> 2. The function $f(\vec{x}) := (\mu y \le g(\vec{x})) \, R(\vec{x}, y)$ (returning the least $y \le g(\vec{x})$ with $R(\vec{x}, y)$, and $0$ if none exists) is primitive recursive.

### Problem 13.3.4: Exact Rows and Additive Majorization for Ackermann's Function

> [!abstract] Problem Statement
> Let $A: \mathbb{N}^2 \to \mathbb{N}$ be the Ackermann–Péter function.
> 1. Prove by induction that for all $y \in \mathbb{N}$, $A(3, y) = 2^{y + 3} - 3$.
> 2. Prove that for all $x, y, z \in \mathbb{N}$,
>    $$
>    A(x, y) + A(x, z) \le A\bigl(x + 2, \max(y, z)\bigr).
>    $$
> 3. Show that for every $k \in \mathbb{N}$, the unary function $y \mapsto A(k, y)$ *is* primitive recursive, even though $(x, y) \mapsto A(x, y)$ is not.

### Problem 13.3.5: Non-Enumerability of Total Recursive Functions

> [!abstract] Problem Statement
> Prove rigorously that there does **not** exist any total recursive binary function $E: \mathbb{N}^2 \to \mathbb{N}$ such that $\{x \mapsto E(e, x) \mid e \in \mathbb{N}\}$ equals the set of all unary total recursive functions. Explain clearly why this diagonal argument breaks down if $E$ is allowed to be a *partial* recursive function enumerating all unary *partial* recursive functions.

### Problem 13.3.6: Regular Minimization and Primitive Recursive Graphs

> [!abstract] Problem Statement
> A total function $g: \mathbb{N}^{k+1} \to \mathbb{N}$ is called **regular** if for every $\vec{x} \in \mathbb{N}^k$, there exists $y \in \mathbb{N}$ such that $g(\vec{x}, y) = 0$.
> 1. Prove that if $g$ is total recursive and regular, then $f(\vec{x}) := \mu y \, [g(\vec{x}, y) = 0]$ is a **total recursive** function.
> 2. Let $\mathcal{R}_{\mathrm{reg}}$ be the smallest class of total functions containing $Z, S, P_i^n$ and closed under composition, primitive recursion, and regular minimization. Prove that every function in $\mathcal{R}_{\mathrm{reg}}$ is total recursive, and prove that every total function $f: \mathbb{N}^k \to \mathbb{N}$ whose **graph** $\{(\vec{x}, y) \in \mathbb{N}^{k+1} \mid f(\vec{x}) = y\}$ is a primitive recursive relation belongs to $\mathcal{R}_{\mathrm{reg}}$.

---

# 13.4 Equivalence of Turing Computability and $\mu$-Recursiveness

We have constructed two completely independent formalizations of mechanical computation:
- Alan Turing's hardware model of finite-state machines shuttling along an unbounded tape (Sections 13.1–13.2);
- Stephen Kleene's algebraic model of partial functions generated from $Z, S, P_i^n$ by composition, primitive recursion, and unbounded minimization $\mu$ (Section 13.3).

On the surface, these two definitions could hardly look less alike—one talks of tape cells and head movements, the other of algebraic closures and equations on $\mathbb{N}$. Yet in 1936–1937, Kleene and Turing proved that they define the **exact same class of partial functions**. Even more amazingly, the proof in the hard direction—arithmetizing Turing machines via prime-power coding—yields **Kleene's Normal Form Theorem**, which simultaneously constructs a Universal Turing Machine, proves the $s$-$m$-$n$ Theorem, unlocks Kleene's Recursion Theorem, and gives the projection characterization of recursively enumerable sets that powers Chapter 14!

## Kleene's Equivalence Theorem and Kleene's Normal Form Theorem

Let us state both flagship theorems together, because the proof of the ($\Rightarrow$) direction of Kleene's Equivalence Theorem *is* Kleene's Normal Form Theorem!

> [!theorem] Theorem 13.4.1 (Kleene's Equivalence Theorem — 1936/1937)
> For every $k \ge 1$, a partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is **Turing-computable** if and only if $f$ is **partial $\mu$-recursive**. Consequently, a total function is Turing-computable iff it is total recursive, and a relation $R \subseteq \mathbb{N}^k$ is Turing-decidable (resp. Turing-r.e.) iff it is recursive (resp. r.e.) in the $\mu$-recursive sense.

> [!theorem] Theorem 13.4.2 (Kleene's Normal Form Theorem — 1936)
> For every $k \ge 1$, there exists a **primitive recursive** $(k + 2)$-ary relation $T_k(e, \vec{x}, y)$ (known as **Kleene's $T$-predicate**) and a **primitive recursive** unary function $U: \mathbb{N} \to \mathbb{N}$ (independent of $k$ and $e$) such that for every index $e \in \mathbb{N}$ and every input $\vec{x} \in \mathbb{N}^k$:
> 1. $\varphi_e^{(k)}(\vec{x})\downarrow \iff \exists y \in \mathbb{N} \, T_k(e, \vec{x}, y)$;
> 2. $\varphi_e^{(k)}(\vec{x}) \simeq U\bigl(\mu y \, T_k(e, \vec{x}, y)\bigr)$.
>
> In particular, *every* Turing-computable (equivalently, partial recursive) function can be expressed using **at most one** application of unbounded minimization $\mu$, applied to a primitive recursive relation!

**Proof of Theorem 13.4.1 ($\Leftarrow$: Every partial recursive function is Turing-computable):**
We prove by structural induction on the derivation of a partial recursive function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ that $f$ is **cleanly** computed by some Turing machine $M_f$.

1. **Base Cases (Initial Functions):** In Section 13.1, we explicitly constructed clean Turing machines $M_Z$, $M_S$, and $M_{P_i^n}$ computing $Z$, $S$, and $P_i^n$.
2. **Strict Composition:** Suppose $f(\vec{x}) \simeq g(h_1(\vec{x}), \dots, h_m(\vec{x}))$, where by the inductive hypothesis $g: \mathbb{N}^m \rightharpoonup \mathbb{N}$ and $h_1, \dots, h_m: \mathbb{N}^k \rightharpoonup \mathbb{N}$ are cleanly computed by Turing machines $M_g, M_{h_1}, \dots, M_{h_m}$. Using our Copier machine $M_{\mathrm{copy}}$ (generalized to duplicate a $k$-tuple of unary blocks), Modular Composition (Lemma 13.1.3), and Protected Workspaces (Lemma 13.1.4), construct a clean machine $M_f$ as follows:
   - Starting from $\vec{x} = (x_1, \dots, x_k)$ on the tape, write a barrier $\#$ immediately to the right of $\vec{x}$, copy $\vec{x}$ immediately to the right of $\#$, and run the protected machine $\widehat{M}_{h_1}$ on that copy. If $h_1(\vec{x})\uparrow$, then $\widehat{M}_{h_1}$ diverges, so $M_f$ diverges. Otherwise $\widehat{M}_{h_1}$ halts cleanly with $1^{y_1 + 1}$ (where $y_1 = h_1(\vec{x})$) right after $\#$, leaving the original $\vec{x}$ untouched to the left of $\#$.
   - Proceeding sequentially for $j = 2, \dots, m$: place a new barrier $\#$ after the already-computed values $y_1, \dots, y_{j-1}$ (separated by single blanks), copy the saved input $\vec{x}$ from the left end to the right of this barrier, and run $\widehat{M}_{h_j}$ to produce $y_j = h_j(\vec{x})$. Once $y_j$ is produced, shift it left across the temporary barrier and erase that barrier, leaving $y_1 \sqcup \cdots \sqcup y_j$ after the primary barrier $\#$.
   - After all $m$ values $y_1, \dots, y_m$ have converged, erase the original saved input $\vec{x}$ and the primary barrier $\#$, position the head on the leftmost `1` of $1^{y_1 + 1} \sqcup \cdots \sqcup 1^{y_m + 1}$, and execute $M_g$!
   Notice how strictness is satisfied automatically: $M_f$ reaches $q_{\mathrm{halt}}$ iff every $h_j(\vec{x})\downarrow = y_j$ and $g(y_1, \dots, y_m)\downarrow$, in which case $M_g$ halts cleanly with $f(\vec{x})$.
3. **Strict Primitive Recursion:** Suppose $f(\vec{x}, 0) \simeq g(\vec{x})$ and $f(\vec{x}, y + 1) \simeq h(\vec{x}, y, f(\vec{x}, y))$, where $M_g$ and $M_h$ cleanly compute $g$ and $h$. On standard input $(\vec{x}, y)$, construct $M_f$ to maintain a structured tape separated by barriers:
   $$
   \underbrace{1^{x_1+1} \sqcup \cdots \sqcup 1^{x_k+1}}_{\text{saved }\vec{x}} \; \# \; \underbrace{1^{r+1}}_{\text{remaining }r} \; \# \; \underbrace{1^{i+1}}_{\text{counter }i} \; \# \; \underbrace{1^{v+1}}_{\text{value }v},
   $$
   initialized with $r := y$, $i := 0$ (block `1`), and $v := g(\vec{x})$ computed by copying $\vec{x}$ past the third barrier and running $\widehat{M}_g$ (diverging if $g(\vec{x})\uparrow$). Now enter a loop (Lemma 13.1.3):
   - Inspect the block $1^{r+1}$ to test whether $r = 0$ (checking whether the cell right of its leftmost `1` is $\sqcup$, exactly as in $M_{\mathrm{pred}}$).
   - **If $r = 0$:** erase $\vec{x}, r, i$ and all barriers, move the head to the leftmost `1` of $1^{v+1}$, and halt cleanly!
   - **If $r > 0$:** append a fourth barrier after $v$, copy the $(k + 2)$-tuple $(\vec{x}, i, v)$ to its right, and run $\widehat{M}_h$ to obtain $v' = h(\vec{x}, i, v)$ (diverging if $h(\vec{x}, i, v)\uparrow$). Overwrite the old $v$ with $v'$, increment $i \to i + 1$ (inserting one `1` using $M_S$ and shifting right), decrement $r \to r - 1$ (erasing one `1` using $M_{\mathrm{pred}}$), and repeat the loop.
   By induction on $i$, after $i$ loop iterations the accumulator holds $v = f(\vec{x}, i)$ and $r = y - i$, terminating cleanly with $f(\vec{x}, y)$ when $i = y$ iff $g(\vec{x})$ and all intermediate $h(\vec{x}, j, f(\vec{x}, j))$ ($0 \le j < y$) converge.
4. **Unbounded Minimization:** Suppose $f(\vec{x}) \simeq \mu y \, [g(\vec{x}, y) = 0]$, where $M_g$ cleanly computes $g: \mathbb{N}^{k+1} \rightharpoonup \mathbb{N}$. Construct $M_f$ to keep saved $\vec{x}$ and a candidate counter $y$ (initialized to $0$, block `1`) to the left of a barrier $\#$. In a loop:
   - Copy $(\vec{x}, y)$ to the right of $\#$ and run $\widehat{M}_g$ on $(\vec{x}, y)$.
   - Notice: if $g(\vec{x}, y)\uparrow$, then $\widehat{M}_g$ runs forever and $M_f$ diverges—*faithfully implementing* the strict requirement that $g(\vec{x}, j)\downarrow$ for all $j < y$!
   - If $\widehat{M}_g$ halts cleanly with $1^{z+1}$, test whether $z = 0$ (whether the cell right of the leftmost `1` is $\sqcup$):
     - **If $z = 0$:** erase the output `1`, erase $\vec{x}$ and all barriers, position the head on the leftmost `1` of $1^{y+1}$, and halt cleanly with $y$!
     - **If $z > 0$:** erase $1^{z+1}$, increment $y \to y + 1$ (shifting $\#$ one cell right if needed), and repeat the loop.

Thus every partial recursive function is cleanly Turing-computable! $\blacksquare$

**Proof of Theorem 13.4.2 and Theorem 13.4.1 ($\Rightarrow$: Arithmetization of Turing Machines):**
Now comes the reverse direction—encoding the entire step-by-step mechanics of an arbitrary Turing machine $M_e$ purely inside primitive recursive arithmetic! Everything we built in Section 13.3 (bounded quantifiers, prime-power sequence coding $\langle \cdots \rangle$, $\mathrm{Seq}$, $\mathrm{lh}$, $(s)_i$, and concatenation $\ast$) snaps together like a Swiss watch.

**Step 1: Recognizing Valid Machine Codes $\mathrm{TM}(e)$.**
Recall our canonical coding from Section 13.2: states are numbers with $q_0 = 0$ and $q_{\mathrm{halt}} = 1$; symbols are numbers with $\sqcup = 0$ and tally stroke $1 \mapsto 1$; directions are $L \mapsto 0$ and $R \mapsto 1$. Each transition $\delta(q, a) = (q', a', d)$ is coded as $\tau = \langle q, a, q', a', d \rangle$, and $M_e$ is coded by $e = \langle \tau_0, \dots, \tau_{r-1} \rangle$. Thus $e$ is a valid deterministic Turing machine code if and only if:
$$
\begin{aligned}
\mathrm{TM}(e) \iff &\;\mathrm{Seq}(e) \;\land\; \forall i < \mathrm{lh}(e) \, \Bigl(\mathrm{Seq}\bigl((e)_i\bigr) \land \mathrm{lh}\bigl((e)_i\bigr) = 5 \\
&\;\land\; \bigl((e)_i\bigr)_0 \neq 1 \land \bigl((e)_i\bigr)_4 \le 1\Bigr) \\
&\;\land\; \forall i < \mathrm{lh}(e) \, \forall j < \mathrm{lh}(e) \, \Bigl(i \neq j \to \neg\Bigl(\bigl((e)_i\bigr)_0 = \bigl((e)_j\bigr)_0 \land \bigl((e)_i\bigr)_1 = \bigl((e)_j\bigr)_1\Bigr)\Bigr).
\end{aligned}
$$
Every quantifier is bounded by $\mathrm{lh}(e)$ and every component is primitive recursive (Theorem 13.3.1 and Proposition 13.3.0), so $\mathrm{TM}(e)$ is a **primitive recursive** relation!

**Step 2: Stack-Pair Coding of Configurations.**
How do we encode a full configuration $(q, \tau, h)$ of a two-way infinite tape into a single natural number $c$ so that moving left or right is trivially primitive recursive? View the tape relative to the head position $h$ as three pieces:
- the currently scanned symbol $a = \tau(h)$;
- a finite sequence $\ell = \langle \tau(h - 1), \tau(h - 2), \dots, \tau(h - u) \rangle$ listing cells strictly to the **left** of the head from nearest outward (with all cells beyond $u$ understood to be blank $0$);
- a finite sequence $r = \langle \tau(h + 1), \tau(h + 2), \dots, \tau(h + v) \rangle$ listing cells strictly to the **right** of the head from nearest outward (with all cells beyond $v$ understood to be blank $0$).

Encode the entire configuration as the 4-tuple code
$$
c := \langle q, a, \ell, r \rangle.
$$
Now define three tiny primitive recursive stack helpers on sequence codes $s$:
$$
\mathrm{push}(x, s) := \langle x \rangle \ast s, \qquad \mathrm{head}(s) := (s)_0, \qquad \mathrm{tail}(s) := \prod_{i < \mathrm{lh}(s) \dot{-} 1} p_i^{(s)_{i+1} + 1}.
$$
Check what these do! If $s = \langle s_0, s_1, \dots, s_{u-1} \rangle$ ($u \ge 1$), then $\mathrm{push}(x, s) = \langle x, s_0, \dots, s_{u-1} \rangle$, $\mathrm{head}(s) = s_0$, and $\mathrm{tail}(s) = \langle s_1, \dots, s_{u-1} \rangle$. If $s = \langle \rangle = 1$ (empty—meaning all remaining cells in that direction are blank $\sqcup = 0$), then $\mathrm{push}(x, 1) = \langle x \rangle$, $\mathrm{head}(1) = (1)_0 = 0 = \sqcup$, and $\mathrm{tail}(1) = 1 = \langle \rangle$! Thus popping an empty stack automatically feeds fresh blank cells $\sqcup$ from the infinite tape, with *zero* coordinate arithmetic!

**Step 3: Initial Configuration $\mathrm{Init}_k(e, \vec{x}, c)$, Single Step $\mathrm{Step}(e, c, c')$, and Halting $\mathrm{Halt}(c)$.**
Define the primitive recursive helper $\mathrm{ones}(m) := \prod_{i < m} p_i^2 = \langle \underbrace{1, \dots, 1}_{m} \rangle$ (note $\mathrm{ones}(0) = 1 = \langle \rangle$). In the standard initial configuration for $\vec{x} = (x_1, \dots, x_k)$, the state is $q = 0$, the scanned symbol is $a = 1$ (the leftmost `1` of $1^{x_1 + 1}$), the left stack is $\ell = 1 = \langle \rangle$, and the right stack is
$$
r_k(\vec{x}) := \mathrm{ones}(x_1) \ast \langle 0 \rangle \ast \mathrm{ones}(x_2 + 1) \ast \cdots \ast \langle 0 \rangle \ast \mathrm{ones}(x_k + 1)
$$
(with $r_1(x_1) = \mathrm{ones}(x_1)$ for $k = 1$). Hence the function $\mathrm{init}_k(\vec{x}) := \langle 0, 1, 1, r_k(\vec{x}) \rangle$ is primitive recursive, and the initial-configuration predicate
$$
\mathrm{Init}_k(e, \vec{x}, c) :\iff \mathrm{TM}(e) \land c = \mathrm{init}_k(\vec{x})
$$
is **primitive recursive**.

Next, check what happens in one step from $c = \langle q, a, \ell, r \rangle$ when transition $\tau = (e)_i = \langle q, a, q', a', d \rangle$ fires:
- If $d = 0$ (move **left**): the written symbol $a'$ is pushed onto the right stack $r$, the new scanned symbol is $\mathrm{head}(\ell)$, and the left stack becomes $\mathrm{tail}(\ell)$, giving $c' = \langle q', \mathrm{head}(\ell), \mathrm{tail}(\ell), \mathrm{push}(a', r) \rangle$.
- If $d = 1$ (move **right**): the written symbol $a'$ is pushed onto the left stack $\ell$, the new scanned symbol is $\mathrm{head}(r)$, and the right stack becomes $\mathrm{tail}(r)$, giving $c' = \langle q', \mathrm{head}(r), \mathrm{push}(a', \ell), \mathrm{tail}(r) \rangle$.

Therefore, the one-step transition relation is given by:
$$
\begin{aligned}
\mathrm{Step}(e, c, c') :\iff &\;\mathrm{TM}(e) \land \mathrm{Seq}(c) \land \mathrm{lh}(c) = 4 \\
&\;\land\; \exists i < \mathrm{lh}(e) \, \Bigl(\bigl((e)_i\bigr)_0 = (c)_0 \land \bigl((e)_i\bigr)_1 = (c)_1 \\
&\;\land\; \Bigl[\Bigl(\bigl((e)_i\bigr)_4 = 0 \land c' = \bigl\langle \bigl((e)_i\bigr)_2, \mathrm{head}((c)_2), \mathrm{tail}((c)_2), \mathrm{push}\bigl(((e)_i)_3, (c)_3\bigr) \bigr\rangle\Bigr) \\
&\;\lor\; \Bigl(\bigl((e)_i\bigr)_4 = 1 \land c' = \bigl\langle \bigl((e)_i\bigr)_2, \mathrm{head}((c)_3), \mathrm{push}\bigl(((e)_i)_3, (c)_2\bigr), \mathrm{tail}((c)_3) \bigr\rangle\Bigr)\Bigr]\Bigr).
\end{aligned}
$$
And a configuration $c$ is halting if and only if its state is $q_{\mathrm{halt}} = 1$:
$$
\mathrm{Halt}(c) :\iff \mathrm{Seq}(c) \land \mathrm{lh}(c) = 4 \land (c)_0 = 1.
$$
Both $\mathrm{Step}(e, c, c')$ and $\mathrm{Halt}(c)$ are clearly **primitive recursive**!

**Step 4: Kleene's $T$-Predicate $T_k(e, \vec{x}, y)$ and Output Extractor $U(y)$.**
We say that a natural number $y$ codes a **valid halting computation history** $\langle c_0, c_1, \dots, c_t \rangle$ of machine $M_e$ on input $\vec{x}$ if and only if:
$$
\begin{aligned}
T_k(e, \vec{x}, y) :\iff &\;\mathrm{Seq}(y) \land \mathrm{lh}(y) \ge 1 \land \mathrm{Init}_k\bigl(e, \vec{x}, (y)_0\bigr) \\
&\;\land\; \forall j < \mathrm{lh}(y) \dot{-} 1 \, \mathrm{Step}\bigl(e, (y)_j, (y)_{j+1}\bigr) \\
&\;\land\; \mathrm{Halt}\bigl((y)_{\mathrm{lh}(y) \dot{-} 1}\bigr).
\end{aligned}
$$
Because $\mathrm{Seq}$, $\mathrm{lh}$, $(y)_j$, $\mathrm{Init}_k$, $\mathrm{Step}$, $\mathrm{Halt}$, and bounded universal quantification all preserve $\mathrm{PR}$, **$T_k(e, \vec{x}, y)$ is a primitive recursive $(k + 2)$-ary relation!** Moreover, because $\mathrm{TM}(e)$ enforces determinism and forbids transitions out of state $1$, if $M_e$ halts on $\vec{x}$ then there is a **unique** code $y = \langle c_0, c_1, \dots, c_t \rangle$ satisfying $T_k(e, \vec{x}, y)$; if $M_e$ never reaches $q_{\mathrm{halt}}$ on $\vec{x}$ (including when $\neg \mathrm{TM}(e)$), then *no* $y \in \mathbb{N}$ satisfies $T_k(e, \vec{x}, y)$.

Finally, how do we extract the numerical output $\mathrm{val}(\tau_{\mathrm{end}})$ from the final configuration $c_{\mathrm{end}} = (y)_{\mathrm{lh}(y) \dot{-} 1} = \langle q, a, \ell, r \rangle$? Every `1` on the entire two-way infinite tape appears either at the head ($a = (c_{\mathrm{end}})_1$), somewhere in the left stack $\ell = (c_{\mathrm{end}})_2$, or somewhere in the right stack $r = (c_{\mathrm{end}})_3$! Thus the total number of `1`s on the halting tape is counted by the primitive recursive function
$$
\mathrm{onesCount}(c) := \chi_{=}\bigl((c)_1, 1\bigr) + \sum_{i < \mathrm{lh}((c)_2)} \chi_{=}\bigl(((c)_2)_i, 1\bigr) + \sum_{i < \mathrm{lh}((c)_3)} \chi_{=}\bigl(((c)_3)_i, 1\bigr),
$$
and the output extractor is simply
$$
U(y) := \mathrm{onesCount}\bigl((y)_{\mathrm{lh}(y) \dot{-} 1}\bigr) \dot{-} 1.
$$
Clearly $U: \mathbb{N} \to \mathbb{N}$ is **primitive recursive** and completely independent of $k$ and $e$.

Now assemble the pieces! For every $e \in \mathbb{N}$ and every $\vec{x} \in \mathbb{N}^k$:
- $M_e$ halts on input $\vec{x}$ iff $\exists y \, T_k(e, \vec{x}, y)$ iff $\mu y \, T_k(e, \vec{x}, y)\downarrow$ (since $1 \dot{-} \chi_{T_k}$ is primitive recursive, hence total!).
- Whenever $M_e$ halts on $\vec{x}$, $\mu y \, T_k(e, \vec{x}, y)$ yields the unique computation history code $y$, and $U(y) = \mathrm{val}(\tau_{\mathrm{end}}) = \varphi_e^{(k)}(\vec{x})$!

Therefore,
$$
\varphi_e^{(k)}(\vec{x}) \simeq U\bigl(\mu y \, T_k(e, \vec{x}, y)\bigr).
$$
This proves **Kleene's Normal Form Theorem (Theorem 13.4.2)**, and because $U$ and $T_k$ are primitive recursive, every Turing-computable function $\varphi_e^{(k)}$ is partial $\mu$-recursive—completing **Kleene's Equivalence Theorem (Theorem 13.4.1)**! $\blacksquare$

Pause and reflect on the sheer beauty of what we just achieved. Not only do Turing machines and $\mu$-recursive functions compute the exact same partial functions, we also proved that *no matter how deeply nested* the `while`-loops in a Turing machine or $\mu$-recursive definition might be, they can always be flattened into a **single** unbounded search $\mu y \, T_k(e, \vec{x}, y)$ over primitive recursive computation histories!

## Landmark Corollaries: Universal Machines, $s$-$m$-$n$, Recursion, and Projection

Kleene's Normal Form Theorem is a fountain of major results. Let us harvest its four most consequential corollaries—every one of which is directly exported to Chapters 14 and 15!

### 1. Universal Partial Recursive Functions and Universal Turing Machines

> [!theorem] Corollary 13.4.2a (Universal Partial Recursive Function and Universal Turing Machine)
> For each $k \ge 1$, the $(k + 1)$-ary universal function
> $$
> \Phi_k(e, x_1, \dots, x_k) \simeq \varphi_e^{(k)}(x_1, \dots, x_k) \simeq U\bigl(\mu y \, T_k(e, x_1, \dots, x_k, y)\bigr)
> $$
> is partial $\mu$-recursive, and therefore by Theorem 13.4.1 is computed by a single **Universal Turing Machine** $M_{\mathrm{univ}}^{(k)}$.

**Proof:** Since $T_k$ and $U$ are primitive recursive, $\Phi_k(e, \vec{x}) \simeq U(\mu y \, [1 \dot{-} \chi_{T_k}(e, \vec{x}, y) = 0])$ is obtained from primitive recursive functions by one unbounded minimization and one composition, hence is partial recursive; by Theorem 13.4.1, some Turing machine $M_{\mathrm{univ}}^{(k)}$ computes $\Phi_k$. $\blacksquare$

Notice how this simultaneously places our earlier results in Section 13.2 on 100% formal bedrock: $K = \mathrm{dom}(e \mapsto \Phi_1(e, e))$, $K_0 = \mathrm{dom}(e \mapsto \mu y \, (T_1(e, e, y) \land U(y) = 0))$, and $K_1 = \mathrm{dom}(e \mapsto \mu y \, (T_1(e, e, y) \land U(y) = 1))$ are all rigorously proved to be r.e.!

### 2. The $s$-$m$-$n$ (Parameter) Theorem

Frequently in computability theory—as we already saw in the proofs of Rice's Theorem (Theorem 13.2.4) and the r.e.-completeness of $K$—we have a computable function of $m + n$ arguments $\varphi_e^{(m+n)}(\vec{y}, \vec{x})$, and we want to "hard-wire" (fix) the first $m$ parameters $\vec{y}$ to obtain an index for the resulting $n$-ary function of $\vec{x}$. The **$s$-$m$-$n$ Theorem** proves that computing this new index from $(e, \vec{y})$ is always an injective **primitive recursive** operation!

> [!theorem] Theorem 13.4.3 (The $s$-$m$-$n$ / Parameter Theorem — Kleene 1938)
> For all integers $m, n \ge 1$, there exists an **injective primitive recursive** function $s_n^m: \mathbb{N}^{m+1} \to \mathbb{N}$ such that for every $e \in \mathbb{N}$, every $\vec{y} = (y_1, \dots, y_m) \in \mathbb{N}^m$, and every $\vec{x} = (x_1, \dots, x_n) \in \mathbb{N}^n$:
> $$
> \varphi_{s_n^m(e, y_1, \dots, y_m)}^{(n)}(x_1, \dots, x_n) \simeq \varphi_e^{(m+n)}(y_1, \dots, y_m, x_1, \dots, x_n).
> $$

**Proof:** Given any $(e, y_1, \dots, y_m) \in \mathbb{N}^{m+1}$, we construct explicitly—by primitive recursive arithmetic on sequence codes—the Gödel code $s_n^m(e, \vec{y})$ of a Turing machine $M^*$ that takes input $\vec{x} = (x_1, \dots, x_n)$, prepends the standard unary blocks for $y_1, \dots, y_m$ to the left of $\vec{x}$, and then runs $M_e$!

First handle the valid-code case $\mathrm{TM}(e)$:
1. **Prefix machine prepending $(y_1, \dots, y_m)$:** Starting on the standard initial configuration for $\vec{x}$ with the head at cell $0$ (scanning the leftmost `1` of $1^{x_1+1}$), let $N := \sum_{j=1}^m (y_j + 1) + m$ and set the state offset $B := N + 3$. Build a finite chain of fresh states $0, 2, 3, \dots, B - 1$ (avoiding $q_{\mathrm{halt}} = 1$!) that walks leftward cell by cell writing the exact reverse of $1^{y_1+1} \sqcup \cdots \sqcup 1^{y_m+1} \sqcup$:
   - State $0$ (at cell $0$, reading `1`): leave `1`, move $L$ to state $2$ (landing on the separating blank at cell $-1$).
   - State $2$ (at cell $-1$, reading $\sqcup$): leave $\sqcup$, move $L$ to state $3$ (cell $-2$).
   - Next $y_m + 1$ states: on $\sqcup$, write `1`, move $L$ to the next state.
   - For each $j = m - 1$ down to $1$: one state on $\sqcup$ leaves $\sqcup$ and moves $L$, followed by $y_j + 1$ states that on $\sqcup$ write `1` and move $L$.
   - The final prefix state $B - 1$ sits one blank cell to the left of $1^{y_1+1}$: on $\sqcup$, it leaves $\sqcup$ and moves $R$ directly into state $B$!
   Check what this prefix achieves: starting from standard input $\vec{x}$ at cell $0$, it always terminates in state $B$ with the tape holding
   $$
   \underline{1} 1^{y_1} \sqcup \cdots \sqcup 1^{y_m + 1} \sqcup 1^{x_1 + 1} \sqcup \cdots \sqcup 1^{x_n + 1}
   $$
   and blanks elsewhere—the exact shifted standard initial configuration for $(\vec{y}, \vec{x})$!
2. **Shifting $M_e$'s states:** Relabel every state $q$ occurring in $e$ via the primitive recursive injection
   $$
   \rho_B(q) := \begin{cases} B & \text{if } q = 0, \\ 1 & \text{if } q = 1, \\ q + B - 1 & \text{if } q \ge 2. \end{cases}
   $$
   Apply $\rho_B$ to both the source state $((e)_i)_0$ and target state $((e)_i)_2$ of every transition $(e)_i$ of $M_e$. None of the shifted non-halting states collide with the prefix states $\{0, 2, \dots, B - 1\}$, the halting state remains $1$, and $M_e$'s start state $0$ becomes $B$, seamlessly joining onto the prefix!
3. **Ensuring injectivity via a harmless unreachable tag state:** Let $M_{\max}$ be $1$ plus the largest state number appearing in the combined prefix and shifted $M_e$ table, and set $q_{\mathrm{tag}} := M_{\max} + 2$ (strictly larger than all reachable states and $\neq 1$). Append a single unreachable self-loop transition $\langle q_{\mathrm{tag}}, 0, q_{\mathrm{tag}}, \langle e, y_1, \dots, y_m \rangle, 1 \rangle$ at the end of the transition table! Because $q_{\mathrm{tag}}$ is never reachable from state $0$, this transition has zero effect on the computed function—yet the written-symbol field of the final transition entry is *literally* $\langle e, y_1, \dots, y_m \rangle$, making $(e, \vec{y}) \mapsto s_n^m(e, \vec{y})$ trivially **injective**!
4. **Invalid-code case $\neg \mathrm{TM}(e)$:** When $\neg \mathrm{TM}(e)$, $\varphi_e^{(m+n)} = \varnothing$. Simply set $s_n^m(e, \vec{y})$ to the valid code of the two-transition nowhere-halting machine $\bigl\langle \langle 0, 1, 0, 1, 1 \rangle, \, \langle 2, 0, 2, \langle e, y_1, \dots, y_m \rangle, 1 \rangle \bigr\rangle$ (whose first transition loops forever on state $0$, and whose second unreachable transition uniquely tags $\langle e, \vec{y} \rangle$—and differs in length/start transition from every valid-code output since $B \ge 4$!).

Every step constructs the output sequence code by bounded products and concatenations of primitive recursive functions of $(e, y_1, \dots, y_m)$ (and definition by cases on $\mathrm{TM}(e)$). Hence $s_n^m$ is injective, primitive recursive, and satisfies $\varphi_{s_n^m(e, \vec{y})}^{(n)}(\vec{x}) \simeq \varphi_e^{(m+n)}(\vec{y}, \vec{x})$ for all $e, \vec{y}, \vec{x}$. $\blacksquare$

Look how effortlessly Theorem 13.4.3 closes the formal circle on our reductions from Section 13.2! In **Rice's Theorem** (Theorem 13.2.4), given $\varphi_a \in \mathcal{P}$ (with $\varnothing \notin \mathcal{P}$), the binary function
$$
\psi(e, x) \simeq \varphi_a(x) + 0 \cdot \varphi_e(e) \simeq \Phi_1(a, x) + 0 \cdot \Phi_1(e, e)
$$
is partial recursive (by strictness of composition, it converges to $\varphi_a(x)$ iff $e \in K$ and $\varphi_a(x)\downarrow$, and diverges for all $x$ if $e \notin K$!). Letting $e_\psi$ be an index for $\psi$ and setting $f(e) := s_1^1(e_\psi, e)$ yields an explicit *primitive recursive* reduction $K \le_m I_{\mathcal{P}}$!

### 3. Kleene's Recursion (Fixed-Point) Theorem

Now we come to one of the most astonishing and seemingly paradoxical results in all of mathematics. Imagine a total computable function $f: \mathbb{N} \to \mathbb{N}$ that transforms any Turing machine $M_e$ into a completely scrambled new machine $M_{f(e)}$ (perhaps adding states, rewriting loops, or changing outputs). You might think $f$ could be chosen so that $M_{f(e)}$ *always* computes a different function from $M_e$ ($\varphi_{f(e)} \neq \varphi_e$ for every $e$). **Impossible!** Kleene proved in 1938 that *every* computable transformation of machine indices has a behavioral fixed point!

> [!theorem] Theorem 13.4.4 (Kleene's Recursion / Fixed-Point Theorem — 1938)
> For every total computable function $f: \mathbb{N} \to \mathbb{N}$, there exists an index $e \in \mathbb{N}$ such that
> $$
> \varphi_e = \varphi_{f(e)} \qquad \bigl(\text{i.e., } \forall x \in \mathbb{N}, \; \varphi_e(x) \simeq \varphi_{f(e)}(x)\bigr).
> $$

**Proof:** Define the binary partial function $\psi: \mathbb{N}^2 \rightharpoonup \mathbb{N}$ by
$$
\psi(u, x) \simeq \Phi_1\bigl(\Phi_1(u, u), x\bigr) \simeq \begin{cases} \varphi_{\varphi_u(u)}(x) & \text{if } \varphi_u(u)\downarrow, \\ \uparrow & \text{otherwise.} \end{cases}
$$
Because $\Phi_1$ is partial recursive (Corollary 13.4.2a), $\psi$ is partial recursive by composition, so $\psi = \varphi_d^{(2)}$ for some fixed index $d \in \mathbb{N}$.

By the $s$-$m$-$n$ Theorem (Theorem 13.4.3), the unary function
$$
g(u) := s_1^1(d, u)
$$
is total computable (in fact primitive recursive!) and satisfies, for all $u, x \in \mathbb{N}$,
$$
\varphi_{g(u)}(x) \simeq \varphi_d^{(2)}(u, x) \simeq \psi(u, x) \simeq \Phi_1\bigl(\Phi_1(u, u), x\bigr).
$$
Now consider the composite function $f \circ g: \mathbb{N} \to \mathbb{N}$. Since both $f$ and $g$ are total computable, $f \circ g$ is total computable, so it has an index $v \in \mathbb{N}$:
$$
\varphi_v(u) = f\bigl(g(u)\bigr) \quad \text{for all } u \in \mathbb{N}.
$$
Set $e := g(v)$. Because $f \circ g$ is total, $\Phi_1(v, v) = \varphi_v(v) = f(g(v)) = f(e)$ converges! Substituting $u = v$ into the defining identity of $g$ yields, for every $x \in \mathbb{N}$,
$$
\varphi_e(x) \simeq \varphi_{g(v)}(x) \simeq \Phi_1\bigl(\Phi_1(v, v), x\bigr) \simeq \Phi_1\bigl(f(g(v)), x\bigr) \simeq \Phi_1\bigl(f(e), x\bigr) \simeq \varphi_{f(e)}(x).
$$
Hence $\varphi_e = \varphi_{f(e)}$! $\blacksquare$

STOP AND MARVEL AT THAT EIGHT-LINE PROOF! Look closely at the heart of the magic: we did *not* make $e = f(e)$ (obviously $f(e) = e + 1$ has no *numerical* fixed point!). Rather, we produced an index $e$ whose **computed behavior** $\varphi_e$ equals the behavior $\varphi_{f(e)}$ of its transformed code!

Look also at how Theorem 13.4.4 ties the entire book together:
- **Looking backward to Chapter 6.4:** Kleene's Recursion Theorem is the exact computational incarnation of **Lawvere's Fixed-Point Theorem**—the indexing $e \mapsto \varphi_e$ is point-surjective onto computable functions, and $g(u) = s_1^1(d, u)$ realizes self-application inside the computable category, forcing every computable transformation $f$ on indices to possess a semantic fixed point!
- **Looking forward to Chapter 15:** When we prove **Gödel's Diagonal Lemma** (finding for any arithmetic formula $\psi(v_0)$ a sentence $\theta$ such that $\mathsf{Q} \vdash \theta \leftrightarrow \psi(\overline{\ulcorner \theta \urcorner})$), the proof will be the *exact logical mirror image* of the 8-line proof above—with the syntactic diagonal function $d(\ulcorner \varphi \urcorner) = \ulcorner \varphi(\overline{\ulcorner \varphi \urcorner}) \urcorner$ playing the exact role of $g(u) = s_1^1(d, u)$!

Let us enjoy two dazzling applications of Kleene's Recursion Theorem right now!

> [!example] Example: A Five-Line Proof of Rice's Theorem via Kleene's Recursion Theorem
> Reprove Rice's Theorem (Theorem 13.2.4)—that for every non-trivial property $\mathcal{P} \subseteq \mathcal{F}_1$, the index set $I_{\mathcal{P}} = \{e \in \mathbb{N} \mid \varphi_e \in \mathcal{P}\}$ is undecidable—directly from Kleene's Recursion Theorem (Theorem 13.4.4), without reducing from $K$ and without case-splitting on $\varnothing \in \mathcal{P}$.

**Solution:**
Suppose for contradiction that $I_{\mathcal{P}}$ is recursive, so $\chi_{I_{\mathcal{P}}}$ is total computable. Because $\mathcal{P}$ is non-trivial ($\emptyset \subsetneq \mathcal{P} \subsetneq \mathcal{F}_1$), we can fix two indices $a, b \in \mathbb{N}$ such that $a \in I_{\mathcal{P}}$ (i.e., $\varphi_a \in \mathcal{P}$) and $b \notin I_{\mathcal{P}}$ (i.e., $\varphi_b \notin \mathcal{P}$). Define the total function $f: \mathbb{N} \to \mathbb{N}$ by
$$
f(e) := \begin{cases} b & \text{if } e \in I_{\mathcal{P}}, \\ a & \text{if } e \notin I_{\mathcal{P}}. \end{cases}
$$
Since $f(e) = b \cdot \chi_{I_{\mathcal{P}}}(e) + a \cdot (1 \dot{-} \chi_{I_{\mathcal{P}}}(e))$ and $\chi_{I_{\mathcal{P}}}$ is total computable, $f$ is total computable!

By Kleene's Recursion Theorem (Theorem 13.4.4), there exists an index $e \in \mathbb{N}$ such that $\varphi_e = \varphi_{f(e)}$. Because membership in $I_{\mathcal{P}}$ depends *only* on the function $\varphi_e$, we must have
$$
e \in I_{\mathcal{P}} \iff f(e) \in I_{\mathcal{P}}.
$$
Yet by definition of $f$:
- if $e \in I_{\mathcal{P}}$, then $f(e) = b \notin I_{\mathcal{P}}$;
- if $e \notin I_{\mathcal{P}}$, then $f(e) = a \in I_{\mathcal{P}}$.

In either case we reach an immediate contradiction! Therefore $I_{\mathcal{P}}$ is undecidable. $\blacksquare$

> [!example] Example: Existence of a Self-Reproducing Program (A Quine)
> Prove that there exists a Turing machine index $e \in \mathbb{N}$ such that for **every** input $x \in \mathbb{N}$,
> $$
> \varphi_e(x) = e.
> $$
> *(Such a machine ignores its input and prints out its own Gödel number—a mathematical **Quine**!)*

**Solution:**
Consider the total computable binary projection function $h(u, x) := P_1^2(u, x) = u$. Let $d \in \mathbb{N}$ be an index for $h$, so $\varphi_d^{(2)}(u, x) = u$ for all $u, x \in \mathbb{N}$.

By the $s$-$m$-$n$ Theorem (Theorem 13.4.3), the unary function
$$
f(u) := s_1^1(d, u)
$$
is total computable (indeed primitive recursive) and satisfies
$$
\varphi_{f(u)}(x) \simeq \varphi_d^{(2)}(u, x) = u \quad \text{for all } u, x \in \mathbb{N}.
$$
(Intuitively, $f(u)$ returns the code of the constant-$u$ machine!) Now apply Kleene's Recursion Theorem (Theorem 13.4.4) to $f$: there exists an index $e \in \mathbb{N}$ such that $\varphi_e = \varphi_{f(e)}$. Then for every $x \in \mathbb{N}$,
$$
\varphi_e(x) \simeq \varphi_{f(e)}(x) = e.
$$
Thus $M_e$ is a total Turing machine that outputs its own Gödel number $e$ on every input! $\blacksquare$

### 4. Projection Characterization of Recursively Enumerable Sets

Our fourth landmark corollary characterizes every recursively enumerable relation in a form that bridges computability theory directly to first-order arithmetic!

> [!theorem] Theorem 13.4.5 (Projection / Normal Form Characterization of r.e. Sets)
> Let $k \ge 1$ and let $R \subseteq \mathbb{N}^k$ be a $k$-ary relation. The following three statements are equivalent:
> 1. $R$ is **recursively enumerable** (i.e., $R = \mathrm{dom}(f)$ for some partial recursive / Turing-computable function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$).
> 2. There exists a **primitive recursive** $(k + 1)$-ary relation $P \subseteq \mathbb{N}^{k+1}$ such that for all $\vec{x} \in \mathbb{N}^k$,
>    $$
>    R(\vec{x}) \iff \exists y \in \mathbb{N} \, P(\vec{x}, y).
>    $$
> 3. There exists a **recursive** $(k + 1)$-ary relation $Q \subseteq \mathbb{N}^{k+1}$ such that for all $\vec{x} \in \mathbb{N}^k$,
>    $$
>    R(\vec{x}) \iff \exists y \in \mathbb{N} \, Q(\vec{x}, y).
>    $$

**Proof:**
- **(1) $\Rightarrow$ (2):** Suppose $R = \mathrm{dom}(f)$ for a partial recursive (hence Turing-computable) function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$. Let $e \in \mathbb{N}$ be an index for $f$, so $f = \varphi_e^{(k)}$. By Kleene's Normal Form Theorem (Theorem 13.4.2), for all $\vec{x} \in \mathbb{N}^k$,
  $$
  R(\vec{x}) \iff \varphi_e^{(k)}(\vec{x})\downarrow \iff \exists y \in \mathbb{N} \, T_k(e, \vec{x}, y).
  $$
  Setting $P(\vec{x}, y) :\iff T_k(e, \vec{x}, y)$ (with fixed constant $e$) defines a primitive recursive $(k + 1)$-ary relation satisfying (2)!
- **(2) $\Rightarrow$ (3):** Immediate, because every primitive recursive relation is recursive.
- **(3) $\Rightarrow$ (1):** Suppose $R(\vec{x}) \iff \exists y \, Q(\vec{x}, y)$ for a recursive relation $Q \subseteq \mathbb{N}^{k+1}$. Since $Q$ is recursive, $\chi_Q$ is total recursive, so $g(\vec{x}, y) := 1 \dot{-} \chi_Q(\vec{x}, y)$ is total recursive. Define the partial recursive function
  $$
  f(\vec{x}) \simeq \mu y \, \bigl[g(\vec{x}, y) = 0\bigr].
  $$
  Because $g$ is total, $f(\vec{x})\downarrow$ if and only if there exists $y \in \mathbb{N}$ with $g(\vec{x}, y) = 0$ (i.e., $\chi_Q(\vec{x}, y) = 1$, meaning $Q(\vec{x}, y)$ holds). Hence $\mathrm{dom}(f) = \{\vec{x} \in \mathbb{N}^k \mid \exists y \, Q(\vec{x}, y)\} = R$, proving $R$ is r.e. $\blacksquare$

> [!figure] Figure Placeholder: Figure 13.5 - Projecting Witnesses onto the Input Axis
> *For $k=1$, each marked pair $(x,y)$ satisfying $P$ projects onto an input $x$ in $R$. Several witnesses can certify the same input, while an empty column in the visible window leaves membership unresolved.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch13 - Turing Machines, Recursive Functions, and Computability/fig_13_5_witness_projection/fig_13_5_witness_projection.webp`

> [!note] The Bridge to Chapter 14: From r.e. Sets to $\Sigma_1$-Definability
> Pause and appreciate the logical shape of Theorem 13.4.5! Geometrically, it says that the r.e. subsets of $\mathbb{N}^k$ are *precisely* the **projections** (existential shadows $\exists y \, P(\vec{x}, y)$) of primitive recursive relations in one higher dimension. In Chapter 14 (Arithmetization of Syntax & Representability), we will prove via Gödel's $\beta$-function that every primitive recursive relation is definable by a $\Sigma_1$-formula of $\mathcal{L}_A = \{0, S, +, \cdot, <\}$ (and numeralwise representable in Robinson Arithmetic $\mathsf{Q}$). Adding one existential quantifier $\exists y$ keeps a formula $\Sigma_1$—so Theorem 13.4.5 immediately yields the profound equivalence: **a relation on $\mathbb{N}^k$ is recursively enumerable if and only if it is $\Sigma_1$-definable in the standard model $\mathfrak{N}$!**

## The Church–Turing Thesis and Effectively Axiomatized Theories

We have proved rigorously (Theorem 13.4.1) that Turing-computable partial functions and partial $\mu$-recursive functions are identical. Over the decade following 1936, logicians proposed numerous other formalisms intended to capture "effective mechanical calculation": Alonzo Church's **$\lambda$-calculus** (1936), Emil Post's **canonical string-rewriting systems** (1936/1943), Andrei Markov's **normal algorithms**, and later **register / unlimited-register machines** (the direct mathematical abstraction of modern CPU architectures). Every single one of them turned out to be mathematically equivalent—defining the **exact same class of partial functions**!

This extraordinary convergence motivates the **Church–Turing Thesis** (proposed independently by Church and Turing in 1936):

> [!summary] The Church–Turing Thesis
> A partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$ is computable by an intuitive **effective procedure (algorithm)** if and only if $f$ is **Turing-computable** (equivalently, **partial $\mu$-recursive**).

Why do mathematicians call this a *thesis* rather than a *theorem*? Because its left-hand side—"intuitive effective procedure"—is an informal, pre-mathematical concept, whereas its right-hand side ("Turing-computable") is a precise mathematical definition. You cannot *formally prove* an equivalence between an informal notion and a formal one! Nonetheless, the Church–Turing Thesis enjoys overwhelming support from three independent pillars:

1. **Confluence of Independent Formalisms:** Radically different definitions—mechanical tapes, algebraic $\mu$-recursion, functional $\lambda$-abstraction, string-rewriting rules, and random-access register machines—all land on the *identical* class of functions.
2. **Turing's Conceptual Analysis:** Turing derived his machine model directly from physical and cognitive constraints on any finite-rule discrete calculator: finite alphabet of distinguishable symbols, finite local neighborhood inspected at each step, finite number of internal states of mind, and deterministic local updates.
3. **Invariance under Extensions:** Allowing multi-tape machines, larger alphabets, stay-moves, multi-dimensional tapes, or parallel interleaving leaves the class of computable functions completely unchanged.

In everyday mathematical work, the Church–Turing Thesis plays a vital methodological role: whenever we need to confirm that a clearly finite, mechanical algorithm (like checking whether a finite string is a valid first-order formula) is recursive, the Thesis reassures us that it *can* be formalized as a Turing machine or $\mu$-recursive function—though for core foundational pillars (like Kleene's $T$-predicate here, and Gödel's proof predicate in Chapter 14), we still carry out the explicit primitive recursive verification so our main theorems never depend on an unproved heuristic!

We close Chapter 13 by formulating the exact computability-theoretic notion that links formal logic (Chapters 1–2) to Gödel's Incompleteness Theorems (Chapters 14–15). In a first-order theory $T$—such as Robinson Arithmetic $\mathsf{Q}$, Peano Arithmetic $\mathsf{PA}$, or $\mathsf{ZFC}$—what makes $T$ a genuinely *mechanically checkable* foundation for mathematics? Even if $T$ has *infinitely* many axioms (like the Induction Axiom Schema of $\mathsf{PA}$ or the Separation and Replacement Schemas of $\mathsf{ZFC}$), a mathematician (or machine) must be able to decide, given any formula $\sigma$, whether $\sigma$ is an axiom of $T$!

> [!abstract] Definition: Effectively Axiomatized Formal Theory
> Let $\mathcal{L}$ be a countable first-order language with an effective Gödel numbering $\varphi \mapsto \ulcorner \varphi \urcorner \in \mathbb{N}$ assigning unique natural numbers to all $\mathcal{L}$-formulas (as we will construct explicitly for $\mathcal{L}_A$ in Chapter 14). A first-order $\mathcal{L}$-theory $T$ (a set of $\mathcal{L}$-sentences) is called **effectively axiomatized** (or **recursively axiomatized**) if the set of Gödel numbers of its axioms,
> $$
> \mathrm{Ax}_T := \{\ulcorner \sigma \urcorner \mid \sigma \in T\} \subseteq \mathbb{N},
> $$
> is a **recursive** (decidable) subset of $\mathbb{N}$.
>
> More broadly, $T$ is **effectively axiomatizable** if there exists an effectively axiomatized theory $T'$ having the exact same deductive closure as $T$ (i.e., $T \vdash \varphi \iff T' \vdash \varphi$ for all $\mathcal{L}$-sentences $\varphi$).

Why is effective axiomatization the precise hypothesis of Gödel's Incompleteness Theorems? Look ahead for just a moment! If $\mathrm{Ax}_T$ is recursive, then given any natural number $p$ coding a finite sequence of $\mathcal{L}$-formulas $\langle \varphi_0, \dots, \varphi_{m-1} \rangle$, we can mechanically decide whether each $\varphi_i$ is either a logical axiom of $\mathcal{H}_1$, an axiom of $T$, or obtained from earlier $\varphi_j, \varphi_k$ by Modus Ponens or Generalization! Thus the binary proof relation
$$
\mathrm{Proof}_T(p, x) :\iff \text{"$p$ codes a valid $\mathcal{H}_1$-proof from $T$ of the formula with Gödel number $x$"}
$$
is **recursive** (and even primitive recursive for $\mathsf{Q}$ and $\mathsf{PA}$!). By our **Projection Characterization of r.e. Sets** (Theorem 13.4.5), the set of theorems of $T$,
$$
\mathrm{Thm}(T) := \{\ulcorner \varphi \urcorner \mid T \vdash \varphi\} = \{x \in \mathbb{N} \mid \exists p \, \mathrm{Proof}_T(p, x)\},
$$
is automatically **recursively enumerable**!

And notice the astonishing consequence waiting right around the corner: if $T$ is both **consistent** and **complete** (for every sentence $\varphi$, $T$ proves either $\varphi$ or $\neg\varphi$), then $\overline{\mathrm{Thm}(T)}$ would also be r.e. (just wait for $T$ to prove $\neg\varphi$!), so by **Post's Theorem** (Theorem 13.2.2), $\mathrm{Thm}(T)$ would be **recursive (decidable)**! Once Chapter 14 embeds recursive functions inside arithmetic and Chapter 15 applies **Recursive Inseparability** (Theorem 13.2.3) to show that no consistent extension of $\mathsf{Q}$ can be decidable, Gödel's First Incompleteness Theorem will drop out like ripe fruit!

## 13.4 Exercises

### Problem 13.4.1: Primitive Recursive Range Characterization of r.e. Sets

> [!abstract] Problem Statement
> Using Kleene's $T$-predicate $T_1(e, x, y)$ (Theorem 13.4.2) and Cantor's primitive recursive pairing bijection $\pi$ with its inverses $\pi_1, \pi_2$ (Problem 13.3.1), prove rigorously that a nonempty subset $A \subseteq \mathbb{N}$ is recursively enumerable if and only if $A$ is the **range of a primitive recursive unary function** $g: \mathbb{N} \to \mathbb{N}$.

### Problem 13.4.2: Projection Collapsing Lemma

> [!abstract] Problem Statement
> Suppose $R \subseteq \mathbb{N}^3$ is a recursively enumerable ternary relation, and define the unary relation
> $$
> S(x) :\iff \exists y_1 \in \mathbb{N} \, \exists y_2 \in \mathbb{N} \, R(x, y_1, y_2).
> $$
> Prove rigorously that $S$ is recursively enumerable, and that in fact there exists a single **primitive recursive** binary relation $P \subseteq \mathbb{N}^2$ such that $S(x) \iff \exists z \in \mathbb{N} \, P(x, z)$ for all $x \in \mathbb{N}$.

### Problem 13.4.3: The Reduction Theorem for r.e. Sets and Separation of co-r.e. Sets

> [!abstract] Problem Statement
> 1. **(Reduction Theorem for r.e. Sets):** Prove that for any two recursively enumerable sets $A, B \subseteq \mathbb{N}$, there exist **disjoint** recursively enumerable sets $A', B' \subseteq \mathbb{N}$ such that $A' \subseteq A$, $B' \subseteq B$, and $A' \cup B' = A \cup B$. *(Hint: express $A$ and $B$ via Theorem 13.4.5 as $\exists y \, P_A(x, y)$ and $\exists y \, P_B(x, y)$ and compare least witnesses!)*
> 2. Deduce as a corollary that any two disjoint **co-r.e.** sets $C, D \subseteq \mathbb{N}$ are always **recursively separable** (there exists a recursive set $E$ with $C \subseteq E$ and $E \cap D = \emptyset$). Contrast this sharply with Theorem 13.2.3 (Recursive Inseparability for r.e. sets)!

### Problem 13.4.4: Self-Referential Programs via Kleene's Recursion Theorem

> [!abstract] Problem Statement
> Using the $s$-$m$-$n$ Theorem (Theorem 13.4.3) and Kleene's Recursion Theorem (Theorem 13.4.4), prove each of the following:
> 1. There exists an index $e \in \mathbb{N}$ whose domain is the singleton consisting solely of itself: $W_e = \{e\}$.
> 2. There exists an index $e \in \mathbb{N}$ such that $\varphi_e(x) = e + x$ for all $x \in \mathbb{N}$.
> 3. **(Double Recursion / Mutual Quines):** There exist *distinct* indices $e_1 \neq e_2$ such that $\varphi_{e_1}(x) = e_2$ and $\varphi_{e_2}(x) = e_1$ for all $x \in \mathbb{N}$.

### Problem 13.4.5: Co-r.e. Completeness of Emptiness

> [!abstract] Problem Statement
> Let $\mathrm{Empty} := \{e \in \mathbb{N} \mid W_e = \emptyset\}$.
> 1. Prove that $\mathbb{N} \setminus \mathrm{Empty} = \{e \in \mathbb{N} \mid W_e \neq \emptyset\}$ is recursively enumerable (so $\mathrm{Empty}$ is co-r.e.).
> 2. Prove using the $s$-$m$-$n$ Theorem that for **every** co-r.e. set $B \subseteq \mathbb{N}$, $B \le_m \mathrm{Empty}$ (that is, $\mathrm{Empty}$ is **co-r.e.-complete**).
> 3. Deduce that $\mathrm{Empty}$ is **not** recursively enumerable.

### Problem 13.4.6: Parametric Recursion Theorem

> [!abstract] Problem Statement
> Prove the **Parametric Recursion Theorem**: for every binary total computable function $f: \mathbb{N}^2 \to \mathbb{N}$, there exists a total computable (indeed primitive recursive) function $h: \mathbb{N} \to \mathbb{N}$ such that for every $y \in \mathbb{N}$,
> $$
> \varphi_{h(y)} = \varphi_{f(h(y), y)}.
> $$
> *(Carefully adapt the proof of Theorem 13.4.4 using $s_1^2$ and $s_1^1$ so the fixed-point index depends uniformly and primitive recursively on the parameter $y$.)*

---

# Skeleton Index

## 13.1 Turing Machines and Mechanical Computation

### Partial Functions and Kleene Equality
- Define a $k$-ary partial function $f: \mathbb{N}^k \rightharpoonup \mathbb{N}$, its domain $\mathrm{dom}(f)$, convergence $f(\vec{x})\downarrow$, divergence $f(\vec{x})\uparrow$, and total functions.
- Define **Kleene equality** $f(\vec{x}) \simeq g(\vec{x})$ and explain the strictness rule for composing partial functions.

### Formal Definition of a Turing Machine
- Define a deterministic single-tape, two-way infinite Turing machine $M = (Q, \Gamma, \sqcup, \delta, q_0, q_{\mathrm{halt}})$ and specify the constraints on each component.
- Define tape contents, configurations (instantaneous descriptions), the one-step relation $\vdash_M$, the multi-step relation $\vdash_M^*$, and halting vs. diverging computations.
- Explain why Turing machines are translation-invariant and why this matters for composing machines.

### Unary Input/Output Convention and Clean Computation
- State the standard unary input convention for a $k$-tuple $(n_1, \dots, n_k) \in \mathbb{N}^k$, explaining why $0 \in \mathbb{N}$ cannot be encoded by zero strokes.
- Define the general output value $\mathrm{val}(\tau)$, clean (standard) output format, computing a partial function, cleanly computing a partial function, and Turing-computable partial functions.
- State and prove **Proposition 13.1.1 (Clean Output Normalization Lemma)**, explaining the subtle obstacle with scanning an unbounded tape and how it is overcome.
- State and prove **Proposition 13.1.2 (Binary Alphabet Lemma)**.

### Explicit Machine Constructions and Modular Composition
- Construct clean Turing machines (transition tables and correctness arguments) for the Zero function $M_Z$, the Successor function $M_S$, the Projection functions $M_{P_i^k}$, the Copier $M_{\mathrm{copy}}$, and Addition $M_{\mathrm{add}}$.
- **Worked Example — Step-by-Step Trace of the Addition Machine on $(2, 1)$:** Trace the complete sequence of configurations of $M_{\mathrm{add}}$ starting from the standard initial configuration for $(n_1, n_2) = (2, 1)$, and verify that it halts in clean output format representing $2 + 1 = 3$.
- **Worked Example — A Clean Turing Machine for Truncated Predecessor:** Construct a clean Turing machine $M_{\mathrm{pred}}$ over $\Gamma = \{\sqcup, 1\}$ computing the truncated predecessor function $\mathrm{pred}(n) := \max(0, n - 1)$ for all $n \in \mathbb{N}$, and verify its correctness for all $n \in \mathbb{N}$.
- State and prove **Lemma 13.1.3 (Modular Composition, Branching, and Loops)**.
- State and prove **Lemma 13.1.4 (Protected Workspace Lemma)**.

### Glimpsing the Universal Turing Machine
- Explain conceptually what a Universal Turing Machine does and how it differs from special-purpose Turing machines.
- Complete Problems 13.1.1–13.1.6 in Section 13.1 Exercises.

## 13.2 The Halting Problem, Diagonalization, and Rice's Theorem

### Effective Coding and Enumeration of Turing Machines
- Explain how Turing machines are normalized and injectively encoded into $\mathbb{N}$ via prime-power coding, including the convention for invalid numerical codes.
- Define the canonical enumeration $M_0, M_1, M_2, \dots$, the $k$-ary computable partial functions $\varphi_e^{(k)}$, the unary shorthand $\varphi_e$, and the domain $W_e$.

### Decidable Sets, Recursively Enumerable Sets, and Many-One Reducibility
- Define the characteristic function $\chi_R$, decidable (recursive) relations, recursively enumerable (r.e.) relations, and co-r.e. sets.
- Define many-one reducibility $A \le_m B$.
- State and prove **Proposition 13.2.0 (Basic Properties of Many-One Reducibility)**.

### The Halting Problem and Diagonalization
- Define the diagonal halting set $K$ and the general halting set $H$.
- State and prove **Theorem 13.2.1 (Undecidability of the Halting Problem — Turing 1936)**.
- Explain the conceptual connection between Turing's diagonal proof and Cantor's Theorem / Lawvere's Fixed-Point Theorem from Chapter 6.4.

### Post's Theorem and Non-r.e. Sets
- State and prove **Theorem 13.2.2 (Post's Theorem — 1944)**.
- State and prove **Corollary 13.2.2a** regarding the r.e. / non-r.e. status of $K$ and $\overline{K}$.

### Kleene's Recursive Inseparability Theorem
- Define recursively separable and recursively inseparable pairs of disjoint sets.
- State and prove **Theorem 13.2.3 (Recursive Inseparability Theorem — Kleene 1950)** for the sets $K_0$ and $K_1$.
- Explain the role Theorem 13.2.3 plays in Chapter 15's proofs of Essential Undecidability and Gödel's First Incompleteness Theorem.

### Rice's Theorem
- Define non-trivial properties $\mathcal{P} \subseteq \mathcal{F}_1$ and index sets $I_{\mathcal{P}}$.
- State and prove **Theorem 13.2.4 (Rice's Theorem — 1953)**.
- Distinguish semantic (extensional) properties from syntactic (intensional) properties of Turing machines and give concrete examples of decidable syntactic properties.
- **Worked Example — Applying Rice's Theorem to Emptiness, Totality, and Equivalence:** Prove that each of the following three decision problems is undecidable: (1) $\mathrm{Empty} := \{e \in \mathbb{N} \mid W_e = \emptyset\}$; (2) $\mathrm{Tot} := \{e \in \mathbb{N} \mid \varphi_e \text{ is total}\}$; (3) $\mathrm{Eq} := \{(e_1, e_2) \in \mathbb{N}^2 \mid \varphi_{e_1} = \varphi_{e_2}\}$.
- **Worked Example — Many-One Completeness of the Halting Set $K$:** A set $B \subseteq \mathbb{N}$ is called r.e.-complete if $B$ is r.e. and every r.e. set $A \subseteq \mathbb{N}$ satisfies $A \le_m B$. Prove that the diagonal halting set $K$ is r.e.-complete.

### Uncomputability of the Busy Beaver Function
- Define the class $\mathcal{B}_n$ of halting $n$-state binary Turing machines on the all-blank tape, the Busy Beaver productivity function $\mathrm{BB}(n)$, and the step-count variant $S_{\mathrm{BB}}(n)$.
- State and prove **Theorem 13.2.5 (Uncomputability of the Busy Beaver Function — Radó 1962)**, including the strict monotonicity of $\mathrm{BB}$ and its eventual dominance over every total computable function.
- Complete Problems 13.2.1–13.2.6 in Section 13.2 Exercises.

## 13.3 Primitive Recursive and General ($\mu$-)Recursive Functions

### Primitive Recursive Functions and Relations
- Define the initial functions ($Z, S, P_i^n$), composition, primitive recursion (for $k \ge 1$ and $k = 0$), the class $\mathrm{PR}$, and primitive recursive relations.
- Explain why every primitive recursive function is total and why parameter-free recursion ($k = 0$) reduces to $k = 1$ primitive recursion.

### Building the Primitive Recursive Toolkit
- Derive explicitly that constants, addition, multiplication, exponentiation, factorial, predecessor, truncated subtraction ($\dot{-}$), symmetric distance, $\mathrm{sg}$, $\overline{\mathrm{sg}}$, $\min$, and $\max$ all belong to $\mathrm{PR}$.
- State and prove **Proposition 13.3.0 (Closure Properties of Primitive Recursive Functions and Relations)**: equality/order relations, Boolean operations, definition by cases, bounded sums and products, bounded quantifiers, and bounded minimization.
- Prove that Euclidean quotient $\mathrm{quot}(a, b)$, remainder $\mathrm{rem}(a, b)$, divisibility $b \mid a$, primality $\mathrm{Prime}(n)$, and the $n$-th prime function $p_n$ belong to $\mathrm{PR}$.
- State and prove **Theorem 13.3.1 (Prime-Power Sequence Coding)** for $\langle a_0, \dots, a_{k-1} \rangle$, $\mathrm{Seq}(s)$, $\mathrm{lh}(s)$, $(s)_i$, and $s \ast t$.
- State and prove **Theorem 13.3.2 (Course-of-Values Recursion Theorem)**.
- **Worked Example — Primitive Recursiveness of the Fibonacci Sequence:** Define the Fibonacci sequence $F: \mathbb{N} \to \mathbb{N}$ by $F(0) = 0$, $F(1) = 1$, and $F(y) = F(y - 1) + F(y - 2)$ for all $y \ge 2$. Prove rigorously that $F \in \mathrm{PR}$.

### Beyond Primitive Recursion: Ackermann's Function
- Define the two-variable Ackermann–Péter function $A(x, y)$.
- State and prove **Theorem 13.3.3 (Ackermann's Function Is Total Computable Yet Not Primitive Recursive)**, including totality, mechanical computability, monotonicity properties, the Majorization Theorem for $\mathrm{PR}$, and the non-primitive-recursiveness of $n \mapsto A(n, n)$ and $A$.
- **Worked Example — No Universal Evaluator for $\mathrm{PR}$ Can Be Primitive Recursive:** Prove that there does not exist a binary primitive recursive function $E: \mathbb{N}^2 \to \mathbb{N}$ that enumerates all unary primitive recursive functions (that is, such that for every unary $f \in \mathrm{PR}$, there exists $e \in \mathbb{N}$ with $E(e, x) = f(x)$ for all $x \in \mathbb{N}$). Explain why this immediately implies that there exists a total computable function outside $\mathrm{PR}$.

### General ($\mu$-)Recursive Functions
- Define the unbounded minimization operator $\mu y \, [g(\vec{x}, y) = 0]$, explicitly stating its convergence condition for all $j < y$ and explaining why weakening that condition breaks mechanical computability.
- Define partial recursive ($\mu$-recursive) functions, total recursive functions, and recursive / r.e. relations in the algebraic framework.
- Complete Problems 13.3.1–13.3.6 in Section 13.3 Exercises.

## 13.4 Equivalence of Turing Computability and $\mu$-Recursiveness

### Kleene's Equivalence Theorem and Kleene's Normal Form Theorem
- State **Theorem 13.4.1 (Kleene's Equivalence Theorem — 1936/1937)** and **Theorem 13.4.2 (Kleene's Normal Form Theorem — 1936)**.
- Prove the ($\Leftarrow$) direction of Theorem 13.4.1 (every partial recursive function is cleanly Turing-computable).
- Prove Theorem 13.4.2 (and hence the ($\Rightarrow$) direction of Theorem 13.4.1) by explicitly constructing the primitive recursive predicates and functions $\mathrm{TM}(e)$, stack-pair configuration coding, $\mathrm{Init}_k(e, \vec{x}, c)$, $\mathrm{Step}(e, c, c')$, $\mathrm{Halt}(c)$, Kleene's $T$-predicate $T_k(e, \vec{x}, y)$, and the output extractor $U(y)$.

### Landmark Corollaries: Universal Machines, $s$-$m$-$n$, Recursion, and Projection
- State and prove **Corollary 13.4.2a (Universal Partial Recursive Function and Universal Turing Machine)**.
- State and prove **Theorem 13.4.3 (The $s$-$m$-$n$ / Parameter Theorem — Kleene 1938)**, including primitive recursiveness and injectivity of $s_n^m$, and explain how it formalizes the reductions in Section 13.2.
- State and prove **Theorem 13.4.4 (Kleene's Recursion / Fixed-Point Theorem — 1938)**, and explain its connections to Lawvere's Fixed-Point Theorem (Chapter 6.4) and Gödel's Diagonal Lemma (Chapter 15).
- **Worked Example — A Five-Line Proof of Rice's Theorem via Kleene's Recursion Theorem:** Reprove Rice's Theorem (Theorem 13.2.4)—that for every non-trivial property $\mathcal{P} \subseteq \mathcal{F}_1$, the index set $I_{\mathcal{P}} = \{e \in \mathbb{N} \mid \varphi_e \in \mathcal{P}\}$ is undecidable—directly from Kleene's Recursion Theorem (Theorem 13.4.4), without reducing from $K$ and without case-splitting on $\varnothing \in \mathcal{P}$.
- **Worked Example — Existence of a Self-Reproducing Program (A Quine):** Prove that there exists a Turing machine index $e \in \mathbb{N}$ such that for every input $x \in \mathbb{N}$, $\varphi_e(x) = e$.
- State and prove **Theorem 13.4.5 (Projection / Normal Form Characterization of r.e. Sets)**, and explain how it connects to $\Sigma_1$-definability in Chapter 14.

### The Church–Turing Thesis and Effectively Axiomatized Theories
- State the **Church–Turing Thesis**, explain why it is a thesis rather than a formal theorem, and summarize the main pillars of evidence supporting it.
- Define an **effectively axiomatized** (and effectively axiomatizable) formal first-order theory, and explain why effective axiomatization guarantees that the set of theorems $\mathrm{Thm}(T)$ is recursively enumerable.
- Complete Problems 13.4.1–13.4.6 in Section 13.4 Exercises.
