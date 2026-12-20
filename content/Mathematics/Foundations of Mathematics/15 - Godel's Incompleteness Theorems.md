# Chapter 15: Gödel's Incompleteness Theorems

In the autumn of 1930, at a quiet roundtable on the foundations of mathematics in Königsberg, a twenty-four-year-old Viennese logician named Kurt Gödel made a brief, almost understated remark at the end of the discussion. While the leaders of mathematical logic debated whether David Hilbert's grand foundational program could place all of mathematics on an unshakeable finitary bedrock, Gödel quietly announced that one could exhibit arithmetical propositions that are true in the standard natural numbers yet unprovable in the formal system of *Principia Mathematica*—and indeed in any consistent, effectively axiomatized system capable of expressing elementary arithmetic. John von Neumann, sitting in the audience, grasped the seismic implications at once and pulled Gödel aside immediately afterward. Within months, Gödel had added a second, even more astonishing blow: no sufficiently strong consistent formal system can prove its own consistency.

Everything we have built across the preceding fourteen chapters converges right here. In Chapters 1 and 2, we erected the Hilbert calculus $\mathcal{H}_1$ for first-order logic and proved Gödel's Completeness Theorem ($\Sigma \vdash \varphi \iff \Sigma \models \varphi$), showing that first-order derivability completely captures logical consequence. In Chapters 3 through 7, we developed Zermelo–Fraenkel set theory ($\mathsf{ZFC}$), constructed von Neumann's natural numbers $\omega$ and the classical number systems $\mathbb{N} \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{R} \hookrightarrow \mathbb{C}$, encountered Cantor's diagonal argument and its categorical distillation in Lawvere's Fixed-Point Theorem, and climbed the transfinite ordinals up to $\varepsilon_0$ and beyond. Then, in Chapters 12 through 14, we turned our microscope directly onto formal arithmetic ($\mathsf{Q}$ and $\mathsf{PA}$), mapped the boundary between computable and uncomputable problems, and accomplished the decisive technical miracle of **arithmetization**: encoding syntax, substitution, and formal proofs inside the arithmetic of $\mathbb{N}$ itself.

Hilbert's Program sought three monumental guarantees for a single formal system $T$ encompassing mathematics:

1. **Completeness:** For every sentence $\varphi$ in the language of $T$, either $T \vdash \varphi$ or $T \vdash \neg\varphi$.
2. **Decidability (*Entscheidungsproblem*):** There exists an effective algorithm deciding whether an arbitrary first-order sentence is logically valid (or provable in $T$).
3. **Finitary Consistency:** The consistency of $T$ can be proved using only elementary, finitary arithmetical methods (methods certainly formalizable inside $\mathsf{PA}$).

In this climactic chapter, we will see that **every single one of these three goals is mathematically impossible**—not because mathematicians have failed to be clever enough, but because of deep, permanent theorems about the architecture of formal reasoning itself. Let us preview the landscape we are about to conquer, keeping track of the exact hypotheses each landmark theorem demands:

| Landmark Theorem | Section | Exact Hypotheses on Theory $T$ | Core Conclusion |
| :--- | :---: | :--- | :--- |
| **Diagonal Lemma** | 15.1 | None (holds in $\mathsf{Q}$) | Every $\psi(y)$ has a fixed point $\sigma$ with $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ |
| **Tarski's Undefinability Theorem** | 15.1 | None (about $\mathfrak{N}$) | $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ is not definable in $\mathfrak{N}$ |
| **Gödel's First Incompleteness Theorem** | 15.2 | $T \supseteq \mathsf{Q}$, effectively axiomatized, consistent (and $\omega$-consistent / $\Sigma_1$-sound for $\neg G_T$) | $T \nvdash G_T$, $\mathfrak{N} \models G_T$ (and $T \nvdash \neg G_T$) |
| **Gödel–Rosser Theorem** | 15.2 | $T \supseteq \mathsf{Q}$, effectively axiomatized, **consistent** | $T \nvdash R_T$, $T \nvdash \neg R_T$, and $\mathfrak{N} \models R_T$ |
| **Essential Undecidability of $\mathsf{Q}$** | 15.3 | $T \supseteq \mathsf{Q}$, **consistent** (no effective axiomatization needed!) | $\ulcorner \mathrm{Thm}(T) \urcorner$ and $\ulcorner \mathrm{Ref}(T) \urcorner$ are recursively inseparable; $T$ is undecidable |
| **Church's Theorem** | 15.3 | Pure first-order logic in $\mathcal{L}_A$ | $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ is r.e. but not recursive |
| **Löb's Theorem** | 15.4 | $T \supseteq \mathsf{PA}$, effectively axiomatized | $T \vdash \Box\varphi \to \varphi \implies T \vdash \varphi$ |
| **Gödel's Second Incompleteness Theorem** | 15.4 | $T \supseteq \mathsf{PA}$, effectively axiomatized, **consistent** | $T \nvdash \mathrm{Con}(T)$ |
| **Goodstein's Theorem** | 15.5 | Provable in $\mathsf{ZFC}$ (via $\varepsilon_0$), unprovable in $\mathsf{PA}$ | Every Goodstein sequence terminates at $0$ |

Before we dive into the proofs, let us assemble in one place the exact conventions and imported theorems from Chapters 12–14 that serve as our foundation throughout Chapter 15:

- **Language and Standard Model:** $\mathcal{L}_A = \{0, S, +, \cdot, <\}$, with standard model $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ where $\mathbb{N} = \{0, 1, 2, \dots\} = \omega$. For each $n \in \mathbb{N}$, the **numeral** $\overline{n}$ is defined by $\overline{0} := 0$ and $\overline{n+1} := S(\overline{n})$. We abbreviate the canonical refutable sentence by
  $$
  \bot :\equiv (0 = S(0)).
  $$
- **Arithmetical Theories:** Robinson Arithmetic $\mathsf{Q}$ is the finite theory axiomatized by (Q1)–(Q10) from Chapter 12; Peano Arithmetic $\mathsf{PA}$ is axiomatized by (Q1)–(Q9) (which together with induction prove (Q10)) plus the first-order Induction Axiom Schema over all $\mathcal{L}_A$-formulas. We use $\mathrm{Sent}(\mathcal{L}_A)$ for the set of $\mathcal{L}_A$-sentences. For any $\mathcal{L}_A$-theory $T$, we write $\mathrm{Thm}(T) := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : T \vdash \varphi\}$ and $\mathrm{Ref}(T) := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : T \vdash \neg\varphi\}$, and $\mathrm{Th}(\mathfrak{N}) := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : \mathfrak{N} \models \varphi\}$. For any set $\Gamma$ of expressions, we write $\ulcorner \Gamma \urcorner := \{\ulcorner e \urcorner : e \in \Gamma\} \subseteq \mathbb{N}$, and saying that $\Gamma$ is recursive, r.e., or definable means that its set of Gödel numbers $\ulcorner \Gamma \urcorner \subseteq \mathbb{N}$ has that property.
- **From Chapter 12 (Formal Arithmetic):** Numeral Correctness, the **Bounded Quantifier Lemma** ($\mathsf{Q} \vdash \forall x < \overline{m} \, \varphi(x) \leftrightarrow \bigwedge_{k < m} \varphi(\overline{k})$ and its existential dual, proved from (Q8) and (Q9)), **$\Delta_0$-Completeness** and **$\Sigma_1$-Completeness of $\mathsf{Q}$** (every true $\Sigma_1$ sentence is provable in $\mathsf{Q}$), and the **Overspill Lemma** for non-standard models of $\mathsf{PA}$.
- **From Chapter 13 (Computability):** The Halting Set $K$ (r.e. and non-recursive), Post's Theorem ($A$ is recursive iff both $A$ and $\mathbb{N} \setminus A$ are r.e.), **Recursive Inseparability** of the disjoint r.e. sets $K_0 = \{e \in \mathbb{N} : \varphi_e(e) \downarrow = 0\}$ and $K_1 = \{e \in \mathbb{N} : \varphi_e(e) \downarrow = 1\}$, Kleene's Recursion Theorem, the Projection Characterization of r.e. sets, and the identification of an **effectively axiomatized** theory with one whose set of axiom Gödel numbers is recursive.
- **From Chapter 14 (Arithmetization):** The **Representability Theorem** (every recursive function $f : \mathbb{N}^k \to \mathbb{N}$ is functionally—i.e., strongly—representable in $\mathsf{Q}$ by a $\Sigma_1$ formula $F(\vec{x}, y)$, meaning $\mathsf{Q} \vdash \forall y \, (F(\overline{\vec{n}}, y) \leftrightarrow y = \overline{f(\vec{n})})$, and every recursive relation $R(\vec{x})$ is strongly representable in $\mathsf{Q}$ by a $\Sigma_1$ formula $\rho(\vec{x})$, meaning $R(\vec{n}) \implies \mathsf{Q} \vdash \rho(\overline{\vec{n}})$ and $\neg R(\vec{n}) \implies \mathsf{Q} \vdash \neg\rho(\overline{\vec{n}})$; every r.e. relation is $\Sigma_1$-definable in $\mathfrak{N}$). We also import the Gödel numbering $\ulcorner e \urcorner$, the primitive recursive negation function $\mathrm{neg}(\ulcorner \varphi \urcorner) = \ulcorner \neg\varphi \urcorner$ (represented by $\Sigma_1$ formula $\mathrm{Neg}(x, y)$) and **diagonal function** $d(\ulcorner \varphi(v_0) \urcorner) = \ulcorner \varphi[\overline{\ulcorner \varphi \urcorner}/v_0] \urcorner$ (represented by $\Sigma_1$ formula $D(x, y)$), the $\Sigma_1$ proof predicate $\mathrm{Proof}_T(p, x)$ strongly representing the recursive $T$-proof relation for any effectively axiomatized $T$, the provability predicate
  $$
  \mathrm{Prov}_T(x) :\equiv \exists p \, \mathrm{Proof}_T(p, x), \qquad \Box \varphi :\equiv \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}),
  $$
  the consistency sentence
  $$
  \mathrm{Con}(T) :\equiv \neg\mathrm{Prov}_T(\overline{\ulcorner 0 = S(0) \urcorner}) \equiv \neg\Box\bot,
  $$
  the **Basic Provability Theorem (D1)** ($T \vdash \varphi \implies T \vdash \Box\varphi$ for effectively axiomatized $T \supseteq \mathsf{Q}$), and **Craig's Theorem** (every r.e. set of theorems has a recursive axiomatization).

With all our tools gleaming on the workbench, let us unleash the single most powerful engine of self-reference in all of mathematical logic.

---

# 15.1 The Diagonal Lemma and Tarski's Undefinability of Truth

How can a purely arithmetical sentence—built solely out of $0$, $S$, $+$, $\cdot$, $<$, variables, and quantifiers—ever "talk about itself"? At first glance, self-reference looks like a magic trick or a grammatical illusion. A sentence $\sigma$ of $\mathcal{L}_A$ cannot literally contain its own Gödel number $\overline{\ulcorner \sigma \urcorner}$ as a subterm, because $\overline{\ulcorner \sigma \urcorner}$ would be a strict subexpression of $\sigma$, forcing $\ulcorner \overline{\ulcorner \sigma \urcorner} \urcorner < \ulcorner \sigma \urcorner$ while simultaneously the numeral $\overline{n}$ has Gödel number far larger than $n$!

Gödel's breathtaking insight—isolated in clean abstract form by Rudolf Carnap in 1934—is that a sentence $\sigma$ does **not** need to contain $\overline{\ulcorner \sigma \urcorner}$ literally; it only needs to **describe** the number $\ulcorner \sigma \urcorner$ as the output of a computable diagonal substitution applied to a much smaller formula! Just as the English instruction *"Write the following phrase twice, the second time in quotation marks: 'Write the following phrase twice, the second time in quotation marks:'"* produces itself without containing itself, arithmetic can compute its own Gödel number using the diagonal function $d$ from Chapter 14.

## The Diagonal Lemma (Fixed-Point Lemma)

Recall from Chapter 14 that we have fixed a distinguished variable $v_0$ of $\mathcal{L}_A$, and defined the total primitive recursive **diagonal function** $d : \mathbb{N} \to \mathbb{N}$ by setting
$$
d(n) := \begin{cases}
\ulcorner \theta[\overline{n}/v_0] \urcorner & \text{if } n = \ulcorner \theta \urcorner \text{ for some } \mathcal{L}_A\text{-formula } \theta, \\
0 & \text{otherwise.}
\end{cases}
$$
In particular, whenever $n = \ulcorner \theta(v_0) \urcorner$ is the Gödel number of a formula $\theta(v_0)$, $d(n)$ is the Gödel number of the formula obtained by substituting the numeral $\overline{n}$ for every free occurrence of $v_0$ in $\theta$ (notice that since the numeral $\overline{n}$ is a closed term containing no variables, it is automatically substitutable for $v_0$ in $\theta$, and any other free variables of $\theta$ remain completely untouched). By the Representability Theorem of Chapter 14, there is a $\Sigma_1$ formula $D(x, y)$ that functionally (strongly) represents $d$ in $\mathsf{Q}$: for every $n \in \mathbb{N}$,
$$
\mathsf{Q} \vdash \forall y \, \bigl(D(\overline{n}, y) \leftrightarrow y = \overline{d(n)}\bigr).
$$
With this single formula $D(x, y)$ in hand, the Diagonal Lemma emerges in a proof of astonishing brevity and power. Notice especially what it does **not** assume: it requires no consistency assumption, no effective axiomatization, and not even Peano induction—Robinson's tiny ten-axiom theory $\mathsf{Q}$ already proves every fixed-point equivalence!

> [!theorem] Theorem 15.1.1 (Diagonal / Fixed-Point Lemma — Carnap–Gödel)
> Let $\psi(y)$ be any $\mathcal{L}_A$-formula whose only free variable is among $y$. Then there exists an $\mathcal{L}_A$-sentence $\sigma$ such that
> $$
> \mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner}).
> $$
> Moreover, if $\psi(y)$ is $\Sigma_1$, then $\sigma$ may be chosen to be logically equivalent to a $\Sigma_1$ sentence; and if $\psi(y)$ is $\Pi_1$, then $\sigma$ may be chosen to be logically equivalent to a $\Pi_1$ sentence.

**Proof:** By renaming bound variables if necessary (which preserves logical equivalence in $\mathcal{H}_1$), we may assume without loss of generality that the distinguished variable $v_0$ does not appear in $\psi(y)$ and that $y$ is distinct from $v_0$. (If $v_0$ itself was the free variable of $\psi$, we simply pass to $\psi[y/v_0]$ for a fresh variable $y$, noting that $\psi[y/v_0][\overline{k}/y] \equiv \psi[\overline{k}/v_0]$ for every $k \in \mathbb{N}$.)

Define the $\mathcal{L}_A$-formula $\theta(v_0)$ (whose sole free variable is $v_0$) by
$$
\theta(v_0) :\equiv \exists y \, \bigl(D(v_0, y) \land \psi(y)\bigr).
$$
Let $m := \ulcorner \theta(v_0) \urcorner \in \mathbb{N}$ be the Gödel number of $\theta(v_0)$, and define the $\mathcal{L}_A$-sentence $\sigma$ by substituting the numeral $\overline{m}$ for $v_0$ in $\theta(v_0)$:
$$
\sigma :\equiv \theta[\overline{m}/v_0] \equiv \exists y \, \bigl(D(\overline{m}, y) \land \psi(y)\bigr).
$$
Since $v_0$ was the only free variable of $\theta(v_0)$ and $\overline{m}$ is a closed term, $\sigma$ is indeed an $\mathcal{L}_A$-sentence. Now compute $d(m)$: by the definition of the diagonal function $d$,
$$
d(m) = d(\ulcorner \theta(v_0) \urcorner) = \ulcorner \theta[\overline{m}/v_0] \urcorner = \ulcorner \sigma \urcorner.
$$
Because $D(x, y)$ functionally represents $d$ in $\mathsf{Q}$, we have
$$
\mathsf{Q} \vdash \forall y \, \bigl(D(\overline{m}, y) \leftrightarrow y = \overline{\ulcorner \sigma \urcorner}\bigr).
$$
We now verify $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ directly inside $\mathsf{Q}$:

- **($\to$):** Assume $\sigma$, that is, $\exists y \, (D(\overline{m}, y) \land \psi(y))$. Take a witness $y$ satisfying both $D(\overline{m}, y)$ and $\psi(y)$. By (Q1-logic) applied to $\forall y \, (D(\overline{m}, y) \leftrightarrow y = \overline{\ulcorner \sigma \urcorner})$, we deduce $y = \overline{\ulcorner \sigma \urcorner}$. Applying the equality congruence axioms (E4) to $\psi(y)$ yields $\psi(\overline{\ulcorner \sigma \urcorner})$.
- **($\leftarrow$):** Assume $\psi(\overline{\ulcorner \sigma \urcorner})$. By the reflexivity axiom (E1), $\overline{\ulcorner \sigma \urcorner} = \overline{\ulcorner \sigma \urcorner}$. Instantiating $\forall y \, (D(\overline{m}, y) \leftrightarrow y = \overline{\ulcorner \sigma \urcorner})$ at $y = \overline{\ulcorner \sigma \urcorner}$ therefore yields $D(\overline{m}, \overline{\ulcorner \sigma \urcorner})$. Combining $D(\overline{m}, \overline{\ulcorner \sigma \urcorner})$ with $\psi(\overline{\ulcorner \sigma \urcorner})$ and applying existential generalization gives $\exists y \, (D(\overline{m}, y) \land \psi(y))$, which is precisely $\sigma$.

This proves $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$.

Finally, let us check the quantifier complexity of $\sigma$. Recall that $D(x, y)$ is $\Sigma_1$, so we may write $D(x, y)$ in the form $\exists \vec{w} \, \delta(x, y, \vec{w})$ with $\delta \in \Delta_0$ (choosing the variables $\vec{w}$ fresh). If $\psi(y)$ is $\Sigma_1$ (say $\exists \vec{u} \, \gamma(y, \vec{u})$ with $\gamma \in \Delta_0$), then $\sigma \equiv \exists y \, (\exists \vec{w} \, \delta(\overline{m}, y, \vec{w}) \land \exists \vec{u} \, \gamma(y, \vec{u}))$ is logically equivalent in $\mathcal{H}_1$ to $\exists y \exists \vec{w} \exists \vec{u} \, (\delta(\overline{m}, y, \vec{w}) \land \gamma(y, \vec{u}))$, which is $\Sigma_1$.

What if $\psi(y)$ is $\Pi_1$? Here we use the **dual $\forall$-form** of the construction! Define instead
$$
\theta'(v_0) :\equiv \forall y \, \bigl(D(v_0, y) \to \psi(y)\bigr),
$$
set $m' := \ulcorner \theta'(v_0) \urcorner$, and let $\sigma' :\equiv \theta'[\overline{m'}/v_0] \equiv \forall y \, (D(\overline{m'}, y) \to \psi(y))$. Again $d(m') = \ulcorner \sigma' \urcorner$, so $\mathsf{Q} \vdash \forall y \, (D(\overline{m'}, y) \leftrightarrow y = \overline{\ulcorner \sigma' \urcorner})$. Working in $\mathsf{Q}$:
- If $\sigma'$ holds, instantiating at $y = \overline{\ulcorner \sigma' \urcorner}$ and using $D(\overline{m'}, \overline{\ulcorner \sigma' \urcorner})$ yields $\psi(\overline{\ulcorner \sigma' \urcorner})$.
- Conversely, if $\psi(\overline{\ulcorner \sigma' \urcorner})$ holds, then for any $y$ such that $D(\overline{m'}, y)$, we have $y = \overline{\ulcorner \sigma' \urcorner}$, hence $\psi(y)$ by (E4); discharging and generalizing gives $\forall y \, (D(\overline{m'}, y) \to \psi(y)) \equiv \sigma'$.

Thus $\mathsf{Q} \vdash \sigma' \leftrightarrow \psi(\overline{\ulcorner \sigma' \urcorner})$ as well! And now look at the syntactic complexity of $\sigma'$ when $\psi(y)$ is $\Pi_1$ (say $\forall \vec{u} \, \gamma(y, \vec{u})$ with $\gamma \in \Delta_0$): since $D(\overline{m'}, y) \equiv \exists \vec{w} \, \delta(\overline{m'}, y, \vec{w})$ sits in the **antecedent** of an implication, pulling out $\exists \vec{w}$ flips it into a universal quantifier $\forall \vec{w}$! That is, $\sigma'$ is logically equivalent in $\mathcal{H}_1$ to
$$
\forall y \forall \vec{w} \forall \vec{u} \, \bigl(\delta(\overline{m'}, y, \vec{w}) \to \gamma(y, \vec{u})\bigr),
$$
which has only universal unbounded quantifiers in front of a $\Delta_0$ matrix—a $\Pi_1$ sentence! $\blacksquare$

Pause for a moment to appreciate how clean that dual $\forall$-form is. Whenever we apply the Diagonal Lemma to a $\Pi_1$ property like "unprovability" ($\neg\mathrm{Prov}_T(y)$), the $\forall$-form hands us a fixed point that is genuinely $\Pi_1$ right out of the box—no need to invoke $\mathsf{PA}$ or rewrite anything later!

Often we need self-reference in the presence of free parameters $\vec{z} = (z_1, \dots, z_k)$—for instance, to build a family of formulas $\sigma(\vec{z})$ that simultaneously talk about their own Gödel number and about the external inputs $\vec{z}$ (just as Kleene's Recursion Theorem admits parameters). The exact same diagonal function $d$ proves the parametric version with almost zero extra work!

> [!theorem] Theorem 15.1.2 (Parametric Diagonal Lemma — Gödel–Carnap Form)
> Let $\psi(y, z_1, \dots, z_k)$ be any $\mathcal{L}_A$-formula whose free variables are among the distinct variables $y, z_1, \dots, z_k$. Then there exists an $\mathcal{L}_A$-formula $\sigma(z_1, \dots, z_k)$ whose free variables are among $z_1, \dots, z_k$ such that
> $$
> \mathsf{Q} \vdash \forall z_1 \dots \forall z_k \, \bigl(\sigma(z_1, \dots, z_k) \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner}, z_1, \dots, z_k)\bigr).
> $$

**Proof:** First assume that the distinguished variable $v_0$ is distinct from $y, z_1, \dots, z_k$ and does not appear bound in $\psi$ (we will remove this restriction at the end). Define
$$
\theta(v_0, z_1, \dots, z_k) :\equiv \exists y \, \bigl(D(v_0, y) \land \psi(y, z_1, \dots, z_k)\bigr),
$$
where bound variables of $D$ are renamed if necessary so none clash with $z_1, \dots, z_k$. Let $m := \ulcorner \theta \urcorner$, and define
$$
\sigma(z_1, \dots, z_k) :\equiv \theta[\overline{m}/v_0] \equiv \exists y \, \bigl(D(\overline{m}, y) \land \psi(y, z_1, \dots, z_k)\bigr).
$$
Because $\overline{m}$ is a closed term, substituting $\overline{m}$ for $v_0$ leaves every free occurrence of $z_1, \dots, z_k$ completely untouched, so the free variables of $\sigma$ are among $z_1, \dots, z_k$, and by definition of $d$,
$$
d(m) = d(\ulcorner \theta \urcorner) = \ulcorner \theta[\overline{m}/v_0] \urcorner = \ulcorner \sigma \urcorner.
$$
Hence $\mathsf{Q} \vdash \forall y \, (D(\overline{m}, y) \leftrightarrow y = \overline{\ulcorner \sigma \urcorner})$. Repeating the exact two-line argument from Theorem 15.1.1 inside $\mathsf{Q}$ with $z_1, \dots, z_k$ treated as arbitrary variables gives
$$
\mathsf{Q} \vdash \sigma(z_1, \dots, z_k) \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner}, z_1, \dots, z_k),
$$
and applying Generalization (Gen) $k$ times yields
$$
\mathsf{Q} \vdash \forall z_1 \dots \forall z_k \, \bigl(\sigma(z_1, \dots, z_k) \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner}, z_1, \dots, z_k)\bigr).
$$
Finally, what if $v_0$ happens to be one of the variables $z_i$ (or $y$)? If $v_0$ is $y$, we simply replace $y$ by a fresh variable $y'$ in $\psi$ as before. If $v_0$ is $z_i$, pick a fresh variable $w$ not occurring in $\psi$, apply the argument above to $\tilde{\psi}(y, z_1, \dots, w, \dots, z_k) :\equiv \psi[w/z_i]$ using the substitution function $d_w$ for $w$—or even simpler, without changing $d$ at all, note that replacing $v_0$ by a fresh variable $v_r$ only changes which variable $d$ substitutes into, and the modified primitive recursive diagonal function $d_r(\ulcorner \chi \urcorner) = \ulcorner \chi[\overline{\ulcorner \chi \urcorner}/v_r] \urcorner$ is equally representable in $\mathsf{Q}$ by a $\Sigma_1$ formula $D_r(x, y)$! Applying the proof above with $v_r$ in place of $v_0$ directly produces $\sigma(z_1, \dots, z_k)$ with the exact required free variables $z_1, \dots, z_k$. $\blacksquare$

> [!note] What Does $\sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ Really Mean?
> Notice that the Diagonal Lemma does **not** say $\sigma$ is syntactically identical to $\psi(\overline{\ulcorner \sigma \urcorner})$. Rather, it says $\mathsf{Q}$ **proves** the biconditional $\sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$. In every model $\mathcal{M}$ of $\mathsf{Q}$—and in particular in the standard model $\mathfrak{N}$ and inside every theory $T \supseteq \mathsf{Q}$—the sentence $\sigma$ holds if and only if its own Gödel number $\ulcorner \sigma \urcorner$ satisfies the predicate $\psi$. Loosely speaking, $\sigma$ "asserts of itself that it has property $\psi$."

> [!figure] Figure Placeholder: Figure 15.1 - The Diagonal Lemma on Formulas and Codes
> *Two parallel paths track the substitution of $\overline{m}$ into $\theta(v_0)$ and the calculation of $d(m)$ from $m = \ulcorner\theta\urcorner$. The resulting sentence $\sigma$ and its code $\ulcorner\sigma\urcorner$ meet in the biconditional proved by $\mathsf{Q}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch15 - Godel's Incompleteness Theorems/fig_15_1_diagonal_lemma/fig_15_1_diagonal_lemma.webp`

## One Engine, Many Theorems: The Lawvere Synthesis

Before we even apply the Diagonal Lemma to truth or provability, step back and look at the pattern we have seen echoing across the entire textbook. Why did Cantor's proof of $|X| < |\mathcal{P}(X)|$ (Chapter 6.4), Russell's Paradox (Chapter 3.1), the undecidability of the Halting Problem (Chapter 13.2), Kleene's Recursion Theorem (Chapter 13.4), and now the Diagonal Lemma all look uncannily alike?

In Chapter 6.4, we saw that **Lawvere's Fixed-Point Theorem** extracts the pure abstract skeleton behind all of them: given a map $\Phi : A \to B^A$ (equivalently, an evaluation map $e : A \times A \to B$), if $\Phi$ is *point-surjective*—meaning every morphism $g : A \to B$ is represented as $x \mapsto e(a, x)$ for some $a \in A$—then **every** endomorphism $f : B \to B$ possesses a fixed point $b \in B$ with $f(b) = b$ (namely $b = e(a, a)$, where $a$ represents the twisted diagonal $x \mapsto f(e(x, x))$).

Lawvere's theorem has two complementary faces:
- **The Negative Face (Contrapositive):** If $B$ admits a fixed-point-free endomorphism $f : B \to B$ (such as logical negation $\neg$ on the two-element truth-value set $\{0, 1\}$!), then **no** evaluation map $e : A \times A \to B$ can represent all functions $A \to B$ (or even represent the single twisted diagonal $x \mapsto f(e(x, x))$).
- **The Positive Face (Fixed-Point Creation):** If an evaluation map *is* rich enough to represent the twisted diagonal $x \mapsto f(e(x, x))$, then $f$ is **forced** to have a fixed point!

Look at how six crown jewels of this entire book slot effortlessly into a single unified architecture:

| Theorem | Domain $A$ | Target $B$ | Evaluation $e(a, x)$ | Endomorphism $f : B \to B$ | Face of Lawvere's Theorem |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Cantor's Theorem** (Ch. 6.4) | Any set $X$ | $\{0, 1\}$ | $\mathbf{1}_{x \in \Phi(a)}$ | Negation $\neg : 0 \leftrightarrow 1$ | **Negative:** No surjection $X \to \mathcal{P}(X)$ |
| **Russell's Paradox** (Ch. 3.1) | Universe $V$ | $\{0, 1\}$ | $\mathbf{1}_{x \in a}$ | Negation $\neg : 0 \leftrightarrow 1$ | **Negative:** Unrestricted Comprehension fails |
| **Halting Problem** (Ch. 13.2) | Machine codes $\mathbb{N}$ | $\{0, 1\}$ | $\varphi_a(x)$ (if total) | Negation $\neg : 0 \leftrightarrow 1$ | **Negative:** $K$ is not recursive |
| **Kleene's Recursion Theorem** (Ch. 13.4) | Program codes $\mathbb{N}$ | Partial recursive functions | $\varphi_a$ (via universal machine) | Total recursive $h : \mathbb{N} \to \mathbb{N}$ | **Positive:** $\exists e$ with $\varphi_{h(e)} = \varphi_e$ |
| **Tarski's Undefinability** (Ch. 15.1) | Formula codes $\mathbb{N}$ | Truth $\{0, 1\}$ in $\mathfrak{N}$ | Truth of $\varphi_a(\overline{x})$ in $\mathfrak{N}$ | Negation $\neg : 0 \leftrightarrow 1$ | **Negative:** Truth in $\mathfrak{N}$ is not definable in $\mathfrak{N}$ |
| **Gödel's First Incompleteness** (Ch. 15.2) | Formula codes $\mathbb{N}$ | Lindenbaum algebra $\mathrm{Sent}(\mathcal{L}_A)/{\equiv_T}$ | Class of $\varphi_a(\overline{x})$ | $\sigma \mapsto \neg\mathrm{Prov}_T(\overline{\ulcorner \sigma \urcorner})$ | **Positive:** Fixed point $G_T$ exists $\implies$ provability $\neq$ truth! |

Look at those last two rows side by side! Why does applying self-reference to **truth** produce a flat-out **contradiction** (Tarski's Theorem), whereas applying the exact same engine to **provability** produces **incompleteness** (Gödel's Theorem)? Because truth in $\mathfrak{N}$ takes values in $\{0, 1\}$, where negation $\neg$ has *no* fixed point—so a truth predicate simply cannot exist inside $\mathcal{L}_A$. By contrast, the provability predicate $\mathrm{Prov}_T(y)$ *does* exist inside $\mathcal{L}_A$, so the Diagonal Lemma hands us a perfectly legitimate sentence $G_T$ saying "I am not provable in $T$." Because $G_T$ exists without contradiction, **provability cannot coincide with truth!**

## Tarski's Theorem on the Undefinability of Truth

Let us now witness the first immediate earthquake triggered by the Diagonal Lemma. Recall that a set $A \subseteq \mathbb{N}$ is **definable in $\mathfrak{N}$** (or **arithmetical**) if there exists an $\mathcal{L}_A$-formula $\tau(y)$ (with one free variable $y$) such that for all $n \in \mathbb{N}$,
$$
n \in A \iff \mathfrak{N} \models \tau(\overline{n}).
$$
Consider the set of Gödel numbers of all **true** sentences of arithmetic:
$$
\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner := \{\ulcorner \varphi \urcorner : \varphi \in \mathrm{Sent}(\mathcal{L}_A) \text{ and } \mathfrak{N} \models \varphi\} \subseteq \mathbb{N}.
$$
Could there be a formula $\mathrm{Tr}(y)$ in $\mathcal{L}_A$ that defines $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ in $\mathfrak{N}$—that is, an internal **truth predicate** satisfying Alfred Tarski's *Convention T*:
$$
\mathfrak{N} \models \varphi \leftrightarrow \mathrm{Tr}(\overline{\ulcorner \varphi \urcorner}) \qquad \text{for every sentence } \varphi \in \mathrm{Sent}(\mathcal{L}_A)?
$$
In 1933 (published in German in 1936), Tarski proved that the answer is a resounding **no**—formalizing the ancient Liar Paradox ("This sentence is false") into a razor-sharp impossibility theorem.

> [!theorem] Theorem 15.1.3 (Tarski's Theorem on the Undefinability of Truth — 1933/1936)
> The set $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ of Gödel numbers of true $\mathcal{L}_A$-sentences is **not** definable in $\mathfrak{N}$ by any $\mathcal{L}_A$-formula. That is, there is no $\mathcal{L}_A$-formula $\mathrm{Tr}(y)$ such that for every sentence $\varphi \in \mathrm{Sent}(\mathcal{L}_A)$,
> $$
> \mathfrak{N} \models \varphi \leftrightarrow \mathrm{Tr}(\overline{\ulcorner \varphi \urcorner}).
> $$

**Proof:** Suppose toward a contradiction that there exists an $\mathcal{L}_A$-formula $\mathrm{Tr}(y)$ such that $\mathfrak{N} \models \varphi \leftrightarrow \mathrm{Tr}(\overline{\ulcorner \varphi \urcorner})$ for every $\mathcal{L}_A$-sentence $\varphi$. Apply the Diagonal Lemma (Theorem 15.1.1) to the negated formula $\neg\mathrm{Tr}(y)$ to obtain an $\mathcal{L}_A$-sentence $L$ (the **Liar sentence**) such that
$$
\mathsf{Q} \vdash L \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner}).
$$
Since $\mathfrak{N}$ is a model of $\mathsf{Q}$ ($\mathfrak{N} \models \mathsf{Q}$), Soundness of $\mathcal{H}_1$ yields
$$
\mathfrak{N} \models L \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner}).
$$
On the other hand, applying our assumed Convention-T property of $\mathrm{Tr}(y)$ to the specific sentence $\varphi :\equiv L$ yields
$$
\mathfrak{N} \models L \leftrightarrow \mathrm{Tr}(\overline{\ulcorner L \urcorner}).
$$
Putting these two biconditionals together gives
$$
\mathfrak{N} \models \mathrm{Tr}(\overline{\ulcorner L \urcorner}) \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner}),
$$
which is impossible since every sentence is either true or false (and never both) in $\mathfrak{N}$. This contradiction proves that no such formula $\mathrm{Tr}(y)$ exists. $\blacksquare$

The exact same three-line diagonal blow works purely syntactically for any consistent theory extending $\mathsf{Q}$, without mentioning the standard model $\mathfrak{N}$ at all!

> [!theorem] Theorem 15.1.4 (Tarski's Theorem for Formal Theories)
> Let $T \supseteq \mathsf{Q}$ be any consistent $\mathcal{L}_A$-theory (not necessarily effectively axiomatized). Then there is no $\mathcal{L}_A$-formula $\mathrm{Tr}(y)$ such that
> $$
> T \vdash \varphi \leftrightarrow \mathrm{Tr}(\overline{\ulcorner \varphi \urcorner}) \qquad \text{for every sentence } \varphi \in \mathrm{Sent}(\mathcal{L}_A).
> $$

**Proof:** Suppose toward a contradiction that such a formula $\mathrm{Tr}(y)$ exists. Apply Theorem 15.1.1 to $\neg\mathrm{Tr}(y)$ to obtain a sentence $L$ such that $\mathsf{Q} \vdash L \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner})$. Since $T \supseteq \mathsf{Q}$, we have $T \vdash L \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner})$. By hypothesis on $\mathrm{Tr}$ applied to $\varphi :\equiv L$, we also have $T \vdash L \leftrightarrow \mathrm{Tr}(\overline{\ulcorner L \urcorner})$. By propositional logic, $T \vdash \mathrm{Tr}(\overline{\ulcorner L \urcorner}) \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner})$, whence $T \vdash \bot$, contradicting the consistency of $T$. $\blacksquare$

Look at what Theorem 15.1.3 immediately tells us about the computational complexity of true arithmetic $\mathrm{Th}(\mathfrak{N})$! Recall from Chapter 14 that every recursive set and every r.e. set is $\Sigma_1$-definable in $\mathfrak{N}$, and hence every co-r.e. set (the complement of an r.e. set) is $\Pi_1$-definable in $\mathfrak{N}$. More generally, every set in the **arithmetical hierarchy** ($\Sigma_n$ or $\Pi_n$ for any $n \in \mathbb{N}$, defined by alternating $n$ blocks of unbounded quantifiers in front of a $\Delta_0$ formula) is definable in $\mathfrak{N}$. Tarski's Theorem smashes through the entire arithmetical hierarchy at once!

> [!theorem] Corollary 15.1.5 (Non-Arithmeticality of $\mathrm{Th}(\mathfrak{N})$)
> The set $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ is neither recursive, nor r.e., nor co-r.e.; indeed, it is not $\Sigma_n$-definable or $\Pi_n$-definable in $\mathfrak{N}$ for any $n \in \mathbb{N}$.

**Proof:** Every recursive set is r.e., every r.e. set is $\Sigma_1$-definable in $\mathfrak{N}$ (Representability Theorem, Chapter 14), every co-r.e. set is $\Pi_1$-definable in $\mathfrak{N}$ (by negating a $\Sigma_1$ definition of its complement), and every $\Sigma_n$- or $\Pi_n$-definable set is definable in $\mathfrak{N}$ by some $\mathcal{L}_A$-formula. Since $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ is not definable in $\mathfrak{N}$ by *any* $\mathcal{L}_A$-formula (Theorem 15.1.3), it cannot belong to any of these classes. $\blacksquare$

> [!note] Truth in the Metalanguage and Partial Truth Predicates
> Two common misunderstandings about Tarski's Theorem deserve to be cleared up immediately:
>
> 1. **Tarski's Theorem does NOT say truth is undefinable *anywhere*!** In Chapter 2, we defined the satisfaction relation $\mathcal{M} \models \varphi[s]$ rigorously inside set theory ($\mathsf{ZFC}$)! Because $\mathbb{N} = \omega$ is a **set** in $\mathsf{ZFC}$, $\mathsf{ZFC}$ defines the set $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner \subseteq \omega$ cleanly by recursion on formula complexity. What Tarski proved is that an arithmetically expressive **object language** ($\mathcal{L}_A$) cannot define its *own* truth predicate—truth for an object language must always be defined in a strictly richer **metalanguage** (such as $\mathsf{ZFC}$ or second-order arithmetic).
> 2. **Tarski's Theorem does NOT rule out *partial* truth predicates!** For each fixed complexity level $n \ge 1$, there **does** exist a $\Sigma_n$ formula $\mathrm{True}_{\Sigma_n}(y)$ in $\mathcal{L}_A$ that defines truth for all $\Sigma_n$ sentences: for every $\Sigma_n$ sentence $\sigma$, $\mathfrak{N} \models \sigma \leftrightarrow \mathrm{True}_{\Sigma_n}(\overline{\ulcorner \sigma \urcorner})$. (For $n = 1$, we can actually construct $\mathrm{True}_{\Sigma_1}(y)$ directly using $\Sigma_1$-Completeness of $\mathsf{Q}$: a $\Sigma_1$ sentence $\sigma$ is true in $\mathfrak{N}$ iff $\mathsf{Q} \vdash \sigma$, so $\mathrm{Prov}_{\mathsf{Q}}(y)$ already serves as a $\Sigma_1$ truth predicate for all $\Sigma_1$ sentences!) Notice why this never triggers a Liar Paradox: $\neg\mathrm{True}_{\Sigma_n}(y)$ is $\Pi_n$, **not** $\Sigma_n$, so its diagonal fixed point is $\Pi_n$ rather than $\Sigma_n$, escaping the domain of $\mathrm{True}_{\Sigma_n}$! As $n$ grows, defining truth for $\Sigma_n$ formulas always requires formulas of complexity at least $\Sigma_n$—there is no single formula in $\mathcal{L}_A$ big enough to swallow *all* complexity levels simultaneously.

## Worked Examples

> [!example] Example: Tracing the Liar Construction Step-by-Step
> Suppose someone claims to have discovered a clever $\mathcal{L}_A$-formula $\tau(y)$ that defines $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ in $\mathfrak{N}$. Trace explicitly—down to the exact syntactic formulas, Gödel numbers, and steps in $\mathsf{Q}$—how the Diagonal Lemma builds a counterexample sentence $L$ refuting their claim. Why does this exact construction fail to produce a contradiction if $\tau(y)$ is only claimed to work on $\Delta_0$ sentences?

**Solution:** Let us watch the Diagonal Lemma machine turn, gear by gear, on the alleged truth predicate $\tau(y)$.

1. **Building the open diagonal formula:** First ensure (by renaming bound variables if needed) that $v_0$ does not appear in $\tau(y)$ and $y \not\equiv v_0$. Using the $\Sigma_1$ formula $D(x, y)$ functionally representing the diagonal function $d$ in $\mathsf{Q}$, form the single-variable formula
   $$
   \theta(v_0) :\equiv \exists y \, \bigl(D(v_0, y) \land \neg\tau(y)\bigr).
   $$
   Read this informally: $\theta(v_0)$ says *"when you diagonalize the formula with code $v_0$, you get a formula whose code fails $\tau$."*
2. **Computing the code and diagonalizing:** Since $\theta(v_0)$ is a concrete finite string of symbols of $\mathcal{L}_A$, it has a specific natural number as its Gödel number, say $m := \ulcorner \theta(v_0) \urcorner \in \mathbb{N}$. Now plug the numeral $\overline{m}$ into $\theta(v_0)$ to form the closed sentence
   $$
   L :\equiv \theta[\overline{m}/v_0] \equiv \exists y \, \bigl(D(\overline{m}, y) \land \neg\tau(y)\bigr).
   $$
   Notice that $L$ does **not** contain $\overline{\ulcorner L \urcorner}$; it only contains the much smaller numeral $\overline{m}$. Yet the diagonal function $d$ takes $m = \ulcorner \theta(v_0) \urcorner$ and outputs $\ulcorner \theta[\overline{m}/v_0] \urcorner = \ulcorner L \urcorner$!
3. **Verifying the fixed point in $\mathsf{Q}$:** Because $D(x, y)$ functionally represents $d$ in $\mathsf{Q}$ and $d(m) = \ulcorner L \urcorner$, we have $\mathsf{Q} \vdash \forall y \, (D(\overline{m}, y) \leftrightarrow y = \overline{\ulcorner L \urcorner})$. Substituting this equivalence inside $L$ gives
   $$
   \mathsf{Q} \vdash L \leftrightarrow \exists y \, \bigl(y = \overline{\ulcorner L \urcorner} \land \neg\tau(y)\bigr),
   $$
   and pure first-order logic with equality simplifies the right-hand side to $\neg\tau(\overline{\ulcorner L \urcorner})$. Thus $\mathsf{Q} \vdash L \leftrightarrow \neg\tau(\overline{\ulcorner L \urcorner})$.
4. **Deriving the contradiction in $\mathfrak{N}$:** Because $\mathfrak{N} \models \mathsf{Q}$, we obtain $\mathfrak{N} \models L \leftrightarrow \neg\tau(\overline{\ulcorner L \urcorner})$. If $\tau(y)$ truly defined $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ for *all* sentences, then applying it to $L$ would give $\mathfrak{N} \models L \leftrightarrow \tau(\overline{\ulcorner L \urcorner})$, forcing $\mathfrak{N} \models \tau(\overline{\ulcorner L \urcorner}) \leftrightarrow \neg\tau(\overline{\ulcorner L \urcorner})$, which is impossible!

Now see why **no contradiction arises** if $\tau(y)$ is only claimed to define truth for **$\Delta_0$ sentences**! Look back at the sentence $L \equiv \exists y \, (D(\overline{m}, y) \land \neg\tau(y))$. Even if $\tau(y)$ were $\Delta_0$ (actually, a truth predicate for $\Delta_0$ sentences already requires unbounded quantifiers, e.g., $\Sigma_1$, to code evaluation trees!), the formula $D(x, y)$ is $\Sigma_1$ and $L$ begins with an **unbounded** quantifier $\exists y$ (or $\forall y$ in the dual form)! Therefore $L$ is **not** a $\Delta_0$ sentence. Consequently, the restricted hypothesis "$\mathfrak{N} \models \varphi \leftrightarrow \tau(\overline{\ulcorner \varphi \urcorner})$ for all $\Delta_0$ sentences $\varphi$" simply **does not apply** to $\varphi :\equiv L$, and the Liar trap snaps shut on empty air. $\blacksquare$

> [!example] Example: Fixed Points of Decidable Properties Are Harmless
> Consider the $\Delta_0$ formula $\mathrm{Even}(y) :\equiv \exists z < S(y) \, (y = \overline{2} \cdot z)$, which says "$y$ is even."
> 1. Show that there exists an $\mathcal{L}_A$-sentence $\sigma$ such that $\mathsf{Q} \vdash \sigma \leftrightarrow \mathrm{Even}(\overline{\ulcorner \sigma \urcorner})$ ("my Gödel number is even").
> 2. Prove that unlike the Liar sentence or the Gödel sentence we will meet in Section 15.2, **$\mathsf{Q}$ itself completely decides $\sigma$**: either $\mathsf{Q} \vdash \sigma$ or $\mathsf{Q} \vdash \neg\sigma$, depending solely on the actual parity of $\ulcorner \sigma \urcorner$.
> 3. Explain what this reveals about why self-reference alone never causes paradox or incompleteness.

**Solution:**
1. Applying the Diagonal Lemma (Theorem 15.1.1) directly to $\psi(y) :\equiv \mathrm{Even}(y)$ immediately yields an $\mathcal{L}_A$-sentence $\sigma$ such that
   $$
   \mathsf{Q} \vdash \sigma \leftrightarrow \mathrm{Even}(\overline{\ulcorner \sigma \urcorner}).
   $$
2. Now let $N := \ulcorner \sigma \urcorner \in \mathbb{N}$ be the actual Gödel number of this concrete sentence $\sigma$. Notice that $\mathrm{Even}(\overline{N}) \equiv \exists z < S(\overline{N}) \, (\overline{N} = \overline{2} \cdot z)$ is a **$\Delta_0$ sentence**! Every natural number $N$ is either even or odd in $\mathfrak{N}$:
   - **Case 1 ($N$ is even):** Then $\mathfrak{N} \models \mathrm{Even}(\overline{N})$. By $\Delta_0$-Completeness of $\mathsf{Q}$ (Chapter 12), $\mathsf{Q} \vdash \mathrm{Even}(\overline{N})$. Combined with the fixed-point equivalence $\mathsf{Q} \vdash \sigma \leftrightarrow \mathrm{Even}(\overline{N})$, Modus Ponens gives $\mathsf{Q} \vdash \sigma$.
   - **Case 2 ($N$ is odd):** Then $\mathfrak{N} \models \neg\mathrm{Even}(\overline{N})$. Since $\neg\mathrm{Even}(\overline{N})$ is also a $\Delta_0$ sentence, $\Delta_0$-Completeness of $\mathsf{Q}$ gives $\mathsf{Q} \vdash \neg\mathrm{Even}(\overline{N})$. Combined with $\mathsf{Q} \vdash \sigma \leftrightarrow \mathrm{Even}(\overline{N})$, propositional logic gives $\mathsf{Q} \vdash \neg\sigma$.

   In either case, $\mathsf{Q}$ decides $\sigma$ cleanly! (Indeed, the exact same argument holds for *any* recursive property $\psi(y)$ strongly represented in $\mathsf{Q}$: $\sigma$ is simply provable if $\ulcorner \sigma \urcorner$ has the property, and refutable if it does not!)
3. This example delivers a vital conceptual lesson. People sometimes imagine that Gödel's Theorem is merely a trick of self-reference—"a sentence talking about itself must be weird or undecidable." Not at all! Here $\sigma$ genuinely talks about itself, and even $\neg\mathrm{Even}(y)$ ("my Gödel number is odd") has a fixed point that $\mathsf{Q}$ effortlessly decides! What makes **truth** paradoxical (Tarski) and **unprovability** undecidable (Gödel) is **not** self-reference alone, but self-reference combined with a predicate whose extension is **semantic or non-recursive**—namely, a predicate that cannot be strongly represented inside the theory itself. $\blacksquare$

## 15.1 Exercises

### Problem 15.1.1: The Simultaneous Diagonal Lemma

> [!abstract] Problem Statement
> Let $\psi_1(y_1, y_2)$ and $\psi_2(y_1, y_2)$ be $\mathcal{L}_A$-formulas whose free variables are among the distinct variables $y_1, y_2$. Prove that there exist $\mathcal{L}_A$-sentences $\sigma_1$ and $\sigma_2$ such that
> $$
> \mathsf{Q} \vdash \sigma_1 \leftrightarrow \psi_1(\overline{\ulcorner \sigma_1 \urcorner}, \overline{\ulcorner \sigma_2 \urcorner}) \qquad \text{and} \qquad \mathsf{Q} \vdash \sigma_2 \leftrightarrow \psi_2(\overline{\ulcorner \sigma_1 \urcorner}, \overline{\ulcorner \sigma_2 \urcorner}).
> $$

### Problem 15.1.2: Undefinability of Satisfaction

> [!abstract] Problem Statement
> Prove that there is no $\mathcal{L}_A$-formula $\mathrm{Sat}(x, y)$ such that for every $\mathcal{L}_A$-formula $\varphi(v_0)$ (with at most $v_0$ free) and every $n \in \mathbb{N}$,
> $$
> \mathfrak{N} \models \mathrm{Sat}(\overline{\ulcorner \varphi \urcorner}, \overline{n}) \iff \mathfrak{N} \models \varphi(\overline{n}).
> $$
> Give two independent proofs:
> 1. Deduce this from Tarski's Theorem on the Undefinability of Truth (Theorem 15.1.3).
> 2. Give a direct diagonalization proof that does **not** invoke the Diagonal Lemma or Theorem 15.1.3.

### Problem 15.1.3: Non-Arithmeticality and Non-Axiomatizability of True Arithmetic

> [!abstract] Problem Statement
> Using Tarski's Theorem (Theorem 15.1.3) and the arithmetization machinery of Chapter 14:
> 1. Show that if an $\mathcal{L}_A$-theory $T$ has an **arithmetically definable** set of axioms (that is, $\ulcorner T \urcorner \subseteq \mathbb{N}$ is definable in $\mathfrak{N}$ by some $\mathcal{L}_A$-formula, even if $\ulcorner T \urcorner$ is not recursive), then its set of theorems $\ulcorner \mathrm{Thm}(T) \urcorner$ is also definable in $\mathfrak{N}$.
> 2. Deduce that $\mathrm{Th}(\mathfrak{N})$ cannot be axiomatized by any arithmetically definable set of axioms—and in particular has no recursive (effective) axiomatization.

### Problem 15.1.4: The Set of True $\Sigma_1$ Sentences

> [!abstract] Problem Statement
> Let $S_1 := \{\ulcorner \sigma \urcorner : \sigma \text{ is a } \Sigma_1 \text{ sentence of } \mathcal{L}_A \text{ and } \mathfrak{N} \models \sigma\}$.
> 1. Prove that $S_1$ is recursively enumerable (and hence $\Sigma_1$-definable in $\mathfrak{N}$).
> 2. Prove that $S_1$ is **not** recursive, and deduce that $\mathbb{N} \setminus S_1$ is not recursively enumerable.

### Problem 15.1.5: No $\Pi_1$ Truth Predicate for $\Sigma_1$ Sentences

> [!abstract] Problem Statement
> Prove that there is no $\Pi_1$ formula $\tau(y)$ of $\mathcal{L}_A$ such that for every $\Sigma_1$ sentence $\sigma \in \mathrm{Sent}(\mathcal{L}_A)$,
> $$
> \mathfrak{N} \models \sigma \leftrightarrow \tau(\overline{\ulcorner \sigma \urcorner}).
> $$
> Conclude that although $\Sigma_1$ truth is definable in $\mathfrak{N}$ by a $\Sigma_1$ formula, it is not definable by any $\Pi_1$ formula.

### Problem 15.1.6: No Theory Strongly Represents Its Own Theorem Set

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{Q}$ be any consistent $\mathcal{L}_A$-theory (not necessarily effectively axiomatized).
> 1. Prove that there is no $\mathcal{L}_A$-formula $\theta(y)$ that strongly represents $\ulcorner \mathrm{Thm}(T) \urcorner$ in $T$—that is, no formula $\theta(y)$ such that for every $\varphi \in \mathrm{Sent}(\mathcal{L}_A)$,
>    $$
>    T \vdash \varphi \implies T \vdash \theta(\overline{\ulcorner \varphi \urcorner}) \qquad \text{and} \qquad T \nvdash \varphi \implies T \vdash \neg\theta(\overline{\ulcorner \varphi \urcorner}).
>    $$
> 2. Using part (1) and the Representability Theorem of Chapter 14, deduce that $\ulcorner \mathrm{Thm}(T) \urcorner$ is **not** recursive.

---

# 15.2 Gödel's First Incompleteness Theorem and Rosser's Strengthening

We now arrive at the theorem that permanently altered our understanding of mathematical proof. Let $T$ be a formal theory extending $\mathsf{Q}$ whose axioms we can effectively recognize. Because $T$ is effectively axiomatized, its proof relation is recursive, so Chapter 14 gives us a $\Sigma_1$ formula $\mathrm{Proof}_T(p, x)$ strongly representing it in $\mathsf{Q}$, and a $\Sigma_1$ provability predicate $\mathrm{Prov}_T(x) :\equiv \exists p \, \mathrm{Proof}_T(p, x)$.

Unlike truth, provability **is** expressible inside $\mathcal{L}_A$. So what happens when we hand the formula $\neg\mathrm{Prov}_T(y)$ ("$y$ is not provable in $T$") to the Diagonal Lemma? We get a sentence $G_T$ asserting, in essence, **"I am not provable in $T$."** Before we unleash $G_T$, however, we must be razor-sharp about the subtle hierarchy of soundness properties a formal theory can satisfy.

## A Hierarchy of Soundness Conditions

Suppose a theory $T$ is consistent—it never proves a contradiction $\bot$. Does consistency guarantee that every sentence $T$ proves is actually *true* in $\mathfrak{N}$? Not necessarily! A consistent theory can still tell arithmetic lies (as we shall soon verify explicitly!). To separate what requires only consistency from what requires stronger truth guarantees, we distinguish four progressively weaker notions.

> [!abstract] Definition: Consistency, $\Sigma_1$-Soundness, $\omega$-Consistency, and Soundness
> Let $T$ be an $\mathcal{L}_A$-theory.
> 1. $T$ is **sound** (arithmetically sound) if $\mathfrak{N} \models T$—equivalently, every sentence $\varphi \in \mathrm{Sent}(\mathcal{L}_A)$ provable in $T$ is true in $\mathfrak{N}$.
> 2. $T$ is **$\omega$-consistent** if there is no $\mathcal{L}_A$-formula $\varphi(x)$ (with one free variable $x$) such that both $T \vdash \exists x \, \varphi(x)$ and $T \vdash \neg\varphi(\overline{n})$ for every $n \in \mathbb{N}$.
> 3. $T$ is **$\Sigma_1$-sound** (also called **$1$-consistent**) if for every $\Sigma_1$ sentence $\sigma \in \mathrm{Sent}(\mathcal{L}_A)$, $T \vdash \sigma \implies \mathfrak{N} \models \sigma$. (We say $T$ is **strictly $\Sigma_1$-sound** when this holds for all single-quantifier $\Sigma_1$ sentences $\exists x \, \delta(x)$ with $\delta \in \Delta_0$.)
> 4. $T$ is **consistent** if there is no sentence $\varphi$ such that both $T \vdash \varphi$ and $T \vdash \neg\varphi$ (equivalently, $T \nvdash \bot$).

Think carefully about what $\omega$-inconsistency means intuitively. An $\omega$-inconsistent theory proves $\neg\varphi(\overline{0})$, $\neg\varphi(\overline{1})$, $\neg\varphi(\overline{2})$, $\dots$ for *every single standard natural number*, yet simultaneously insists $\exists x \, \varphi(x)$—"some witness exists, just not any standard number!" Such a theory can still be completely consistent (its models simply have to be non-standard models where the witness is an infinite element!).

Let us prove cleanly how these four conditions sit in a strict linear chain.

> [!theorem] Proposition 15.2.0 (Hierarchy of Soundness Conditions)
> Let $T \supseteq \mathsf{Q}$ be an $\mathcal{L}_A$-theory. Then:
> $$
> T \text{ is sound} \implies T \text{ is } \omega\text{-consistent} \implies T \text{ is strictly } \Sigma_1\text{-sound} \implies T \text{ is consistent}.
> $$
> Moreover, if $T \supseteq \mathsf{PA}$, then $\omega$-consistency implies full $\Sigma_1$-soundness for all $\Sigma_1$ sentences $\exists x_1 \dots \exists x_k \, \delta(x_1, \dots, x_k)$ ($\delta \in \Delta_0$).

**Proof:** We establish each implication in turn.

1. **Sound $\implies$ $\omega$-consistent:** Suppose $T$ is sound and $T \vdash \neg\varphi(\overline{n})$ for every $n \in \mathbb{N}$. By soundness, $\mathfrak{N} \models \neg\varphi(\overline{n})$ for every $n \in \mathbb{N}$. Since every element of the domain $\mathbb{N}$ of $\mathfrak{N}$ is denoted by some numeral $\overline{n}$, it follows that $\mathfrak{N} \models \forall x \, \neg\varphi(x)$, and hence $\mathfrak{N} \not\models \exists x \, \varphi(x)$. By soundness again, $T \nvdash \exists x \, \varphi(x)$. Thus $T$ is $\omega$-consistent.
2. **$\omega$-consistent $\implies$ strictly $\Sigma_1$-sound:** Suppose $T \supseteq \mathsf{Q}$ is $\omega$-consistent, and let $\sigma \equiv \exists x \, \delta(x)$ be a strict $\Sigma_1$ sentence (with $\delta \in \Delta_0$) such that $T \vdash \sigma$. Suppose toward a contradiction that $\mathfrak{N} \not\models \sigma$. Then for every $n \in \mathbb{N}$, $\mathfrak{N} \models \neg\delta(\overline{n})$. Because $\neg\delta(\overline{n})$ is a true $\Delta_0$ sentence, $\Delta_0$-Completeness of $\mathsf{Q}$ (Chapter 12) yields $\mathsf{Q} \vdash \neg\delta(\overline{n})$, and hence $T \vdash \neg\delta(\overline{n})$, for every $n \in \mathbb{N}$. Together with $T \vdash \exists x \, \delta(x)$, this directly contradicts the $\omega$-consistency of $T$. Hence $\mathfrak{N} \models \sigma$.
   - *Remark on $T \supseteq \mathsf{PA}$:* If $\sigma \equiv \exists x_1 \dots \exists x_k \, \delta(x_1, \dots, x_k)$ has multiple existential quantifiers, $\mathsf{PA}$ proves (by induction) that any $k$ numbers have a strict upper bound $b$, so $\mathsf{PA} \vdash \sigma \leftrightarrow \exists b \, (\exists x_1 < b \dots \exists x_k < b \, \delta(x_1, \dots, x_k))$, reducing $\sigma$ to a strict $\Sigma_1$ sentence (the formula inside $\exists b$ is $\Delta_0$!). Thus for $T \supseteq \mathsf{PA}$, $\omega$-consistency implies full $\Sigma_1$-soundness. (You will verify the details of this reduction in Problem 15.2.2.)
3. **Strictly $\Sigma_1$-sound (or $\Sigma_1$-sound) $\implies$ consistent:** Consider the sentence $\bot \equiv (0 = S(0))$, which is logically equivalent to the strict $\Sigma_1$ sentence $\exists x \, (0 = S(0))$ (with a vacuous quantifier in front of the $\Delta_0$ formula $0 = S(0)$). Since $\mathfrak{N} \not\models \bot$, a strictly $\Sigma_1$-sound theory cannot prove $\bot$, so $T$ is consistent. $\blacksquare$

## Gödel's First Incompleteness Theorem (1931)

We are ready to prove Gödel's original 1931 theorem. Watch how every piece of machinery from Chapters 12–14 clicks into place with zero wasted motion.

> [!theorem] Theorem 15.2.1 (Gödel's First Incompleteness Theorem — 1931)
> Let $T \supseteq \mathsf{Q}$ be an effectively axiomatized $\mathcal{L}_A$-theory. Let $G_T$ be a **Gödel sentence** for $T$ obtained by applying the dual $\forall$-form of the Diagonal Lemma (Theorem 15.1.1) to $\neg\mathrm{Prov}_T(y)$, so that $G_T$ is logically equivalent to a $\Pi_1$ sentence and
> $$
> \mathsf{Q} \vdash G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner}).
> $$
> Then:
> 1. If $T$ is **consistent**, then $T \nvdash G_T$, and moreover $\mathfrak{N} \models G_T$ (so $G_T$ is a **true $\Pi_1$ sentence** unprovable in $T$).
> 2. If $T$ is moreover **$\omega$-consistent** (or even merely **$\Sigma_1$-sound**), then $T \nvdash \neg G_T$.
>
> Consequently, every $\omega$-consistent (or $\Sigma_1$-sound), effectively axiomatized extension $T$ of $\mathsf{Q}$ is **incomplete**: the true $\Pi_1$ sentence $G_T$ is independent of $T$.

**Proof:** Since $T$ is effectively axiomatized, Chapter 14 provides the $\Sigma_1$ formula $\mathrm{Proof}_T(p, x)$ strongly representing the $T$-proof relation in $\mathsf{Q}$, and $\mathrm{Prov}_T(y) \equiv \exists p \, \mathrm{Proof}_T(p, y)$ is $\Sigma_1$, so $\neg\mathrm{Prov}_T(y)$ is logically equivalent to a $\Pi_1$ formula. Applying the dual $\forall$-form of Theorem 15.1.1 to $\neg\mathrm{Prov}_T(y)$ gives an $\mathcal{L}_A$-sentence $G_T$ (logically equivalent to a $\Pi_1$ sentence) with $\mathsf{Q} \vdash G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. Since $T \supseteq \mathsf{Q}$, we also have $T \vdash G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$.

**Part (1):** Assume $T$ is consistent, and suppose toward a contradiction that $T \vdash G_T$. By the Basic Provability Theorem (D1) of Chapter 14 (there exists a natural number $m$ coding a $T$-proof of $G_T$, so by strong representability $\mathsf{Q} \vdash \mathrm{Proof}_T(\overline{m}, \overline{\ulcorner G_T \urcorner})$, hence existential generalization gives $\mathsf{Q} \vdash \exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner G_T \urcorner})$), we obtain
$$
T \vdash \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner}).
$$
Combining this with the fixed-point equivalence $T \vdash G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$ yields $T \vdash \neg G_T$. Since we assumed $T \vdash G_T$, this contradicts the consistency of $T$! Therefore,
$$
T \nvdash G_T.
$$
Now let us check that $G_T$ is **true** in $\mathfrak{N}$! Because $T \nvdash G_T$, no natural number $m \in \mathbb{N}$ codes a $T$-proof of $G_T$. Since $\mathrm{Proof}_T(p, x)$ defines the $T$-proof relation in $\mathfrak{N}$, we have $\mathfrak{N} \models \neg\exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner G_T \urcorner})$, i.e., $\mathfrak{N} \models \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. Since $\mathfrak{N} \models \mathsf{Q}$ and $\mathsf{Q} \vdash G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, it follows immediately that $\mathfrak{N} \models G_T$.

**Part (2):** Suppose toward a contradiction that $T \vdash \neg G_T$. From $T \vdash G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, propositional logic gives
$$
T \vdash \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner}), \quad \text{that is,} \quad T \vdash \exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner G_T \urcorner}).
$$
We now obtain a contradiction under **either** hypothesis:
- **Assuming $T$ is $\Sigma_1$-sound:** By Proposition 15.2.0, $T$ is consistent, so Part (1) yields $T \nvdash G_T$, and hence $\mathfrak{N} \not\models \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. Yet $\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$ is a $\Sigma_1$ sentence provable in $T$, contradicting $\Sigma_1$-soundness!
- **Assuming $T$ is $\omega$-consistent:** By Proposition 15.2.0, $T$ is consistent, so Part (1) yields $T \nvdash G_T$. Therefore, for **every** $n \in \mathbb{N}$, $n$ is not the code of a $T$-proof of $G_T$. Because $\mathrm{Proof}_T(p, x)$ **strongly represents** the $T$-proof relation in $\mathsf{Q}$, we have $\mathsf{Q} \vdash \neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner G_T \urcorner})$, and hence $T \vdash \neg\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner G_T \urcorner})$, for every $n \in \mathbb{N}$. Together with $T \vdash \exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner G_T \urcorner})$, this directly violates the $\omega$-consistency of $T$!

Thus in either case $T \nvdash \neg G_T$. $\blacksquare$

Stop and savor that proof! Notice something remarkable about Part (2): we really *did* need more than mere consistency to rule out $T \vdash \neg G_T$! Why? Because as you will prove in Problem 15.2.1, the theory $T' := T \cup \{\neg G_T\}$ is itself **consistent** and effectively axiomatized (whenever $T$ is consistent), yet $T'$ explicitly proves $\neg G_T$ (of course, $T'$ is $\omega$-inconsistent—it proves $\exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner G_T \urcorner})$ even though no standard number is a $T$-proof of $G_T$!). So Gödel's sentence $G_T$ really *can* be refuted by an $\omega$-inconsistent consistent theory—Wait: does $T'$ prove $\neg G_{T'}$? In Section 15.4 we will see the answer is even wilder: yes, $T'$ actually proves $\neg G_{T'}$ too!

## Rosser's Strengthening (1936)

For five years after Gödel's 1931 paper, a nagging question lingered: could there exist a **consistent** (but $\omega$-inconsistent), effectively axiomatized extension $T$ of $\mathsf{Q}$ that is **complete**? In 1936, J. Barkley Rosser—building a subtle, razor-sharp twist onto Gödel's self-referential sentence—eliminated the $\omega$-consistency assumption completely.

What was Rosser's stroke of genius? Instead of saying *"there is no $T$-proof of me,"* Rosser's sentence $R_T$ says:
> *"For every $T$-proof of me, there is a **smaller** $T$-proof of my negation!"*

Think about why this works using **mere consistency**!
- If $T \vdash R_T$, say via a genuine finite proof with code $m$, then because $T$ is consistent, $T$ has **no** proof of $\neg R_T$—in particular, none with code $q < m$! Checking all finitely many numbers $q < m$ is a **finite** check that $\mathsf{Q}$ can carry out using the Bounded Quantifier Lemma! So $\mathsf{Q}$ proves that $R_T$ is false, forcing $T \vdash \neg R_T$, contradicting consistency!
- Conversely, if $T \vdash \neg R_T$, say via a genuine finite proof with code $n$, then because $T$ is consistent, $T$ has no proof of $R_T$ with code $p \le n$. Now suppose $p$ is *any* hypothetical (possibly non-standard!) code of a $T$-proof of $R_T$. Because $p$ cannot be $\le n$, **trichotomy (Q10)** forces $n < p$—which means $n$ itself is a *smaller* proof of $\neg R_T$! Thus $\mathsf{Q}$ proves that *every* proof of $R_T$ is preceded by a proof of $\neg R_T$, which means $\mathsf{Q} \vdash R_T$, again contradicting consistency!

No $\omega$-consistency! No induction! Just the Bounded Quantifier Lemma and axiom (Q10)! Let us carry out every line of Rosser's proof with 100% precision.

Recall from Chapter 14 that the primitive recursive negation function $\mathrm{neg}(\ulcorner \varphi \urcorner) = \ulcorner \neg\varphi \urcorner$ is functionally represented in $\mathsf{Q}$ by a $\Sigma_1$ formula $\mathrm{Neg}(x, y)$: for every $k \in \mathbb{N}$,
$$
\mathsf{Q} \vdash \forall y \, \bigl(\mathrm{Neg}(\overline{k}, y) \leftrightarrow y = \overline{\mathrm{neg}(k)}\bigr).
$$
Define the **Rosser provability predicate** $\mathrm{Prov}_T^R(x)$ by
$$
\mathrm{Prov}_T^R(x) :\equiv \exists p \, \Bigl(\mathrm{Proof}_T(p, x) \land \forall q < p \, \forall y \, \bigl(\mathrm{Neg}(x, y) \to \neg\mathrm{Proof}_T(q, y)\bigr)\Bigr).
$$

> [!theorem] Theorem 15.2.2 (Gödel–Rosser Incompleteness Theorem — 1936)
> Let $T \supseteq \mathsf{Q}$ be any **consistent**, effectively axiomatized $\mathcal{L}_A$-theory. Let $R_T$ be a **Rosser sentence** for $T$ obtained by applying the Diagonal Lemma (Theorem 15.1.1) to $\neg\mathrm{Prov}_T^R(x)$, so that
> $$
> \mathsf{Q} \vdash R_T \leftrightarrow \neg\mathrm{Prov}_T^R(\overline{\ulcorner R_T \urcorner}).
> $$
> Then:
> 1. $T \nvdash R_T$;
> 2. $T \nvdash \neg R_T$;
> 3. $\mathfrak{N} \models R_T$.
>
> In particular, **no consistent, effectively axiomatized extension of $\mathsf{Q}$ is complete.**

**Proof:** First, simplify $\mathrm{Prov}_T^R(\overline{\ulcorner R_T \urcorner})$ inside $\mathsf{Q}$. Because $\mathrm{Neg}(x, y)$ functionally represents $\mathrm{neg}$ in $\mathsf{Q}$ and $\mathrm{neg}(\ulcorner R_T \urcorner) = \ulcorner \neg R_T \urcorner$, we have
$$
\mathsf{Q} \vdash \forall y \, \bigl(\mathrm{Neg}(\overline{\ulcorner R_T \urcorner}, y) \leftrightarrow y = \overline{\ulcorner \neg R_T \urcorner}\bigr).
$$
Consequently, inside $\mathsf{Q}$, for any $q$, the subformula $\forall y \, (\mathrm{Neg}(\overline{\ulcorner R_T \urcorner}, y) \to \neg\mathrm{Proof}_T(q, y))$ is provably equivalent to $\neg\mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner})$ (in one direction, instantiate $y = \overline{\ulcorner \neg R_T \urcorner}$; in the other, any $y$ satisfying $\mathrm{Neg}(\overline{\ulcorner R_T \urcorner}, y)$ equals $\overline{\ulcorner \neg R_T \urcorner}$, so apply (E4)). Therefore:
$$
\mathsf{Q} \vdash \mathrm{Prov}_T^R(\overline{\ulcorner R_T \urcorner}) \leftrightarrow \exists p \, \Bigl(\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner}) \land \forall q < p \, \neg\mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner})\Bigr),
$$
and taking negations (noting that $\neg\forall q < p \, \neg\psi(q) \leftrightarrow \exists q < p \, \psi(q)$ in $\mathcal{H}_1$) gives:
$$
\mathsf{Q} \vdash R_T \leftrightarrow \forall p \, \Bigl(\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner}) \to \exists q < p \, \mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner})\Bigr). \tag{$\dagger$}
$$

**Proof of (1) ($T \nvdash R_T$):** Suppose toward a contradiction that $T \vdash R_T$. Then there exists $m \in \mathbb{N}$ coding a genuine $T$-proof of $R_T$. By strong representability of $\mathrm{Proof}_T$ in $\mathsf{Q}$,
$$
\mathsf{Q} \vdash \mathrm{Proof}_T(\overline{m}, \overline{\ulcorner R_T \urcorner}).
$$
Because $T$ is **consistent** and $T \vdash R_T$, we have $T \nvdash \neg R_T$. Hence no natural number $k \in \mathbb{N}$—and in particular no $k < m$—codes a $T$-proof of $\neg R_T$. By strong representability of $\mathrm{Proof}_T$ in $\mathsf{Q}$, for every $k \in \{0, 1, \dots, m - 1\}$,
$$
\mathsf{Q} \vdash \neg\mathrm{Proof}_T(\overline{k}, \overline{\ulcorner \neg R_T \urcorner}).
$$
By the **Bounded Quantifier Lemma** (Chapter 12, proved from (Q8) and (Q9)), it follows that
$$
\mathsf{Q} \vdash \forall q < \overline{m} \, \neg\mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner}).
$$
(Notice that even if $m = 0$, (Q8) directly gives $\mathsf{Q} \vdash \forall q < \overline{0} \, \neg\mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner})$ vacuously!) Combining this with $\mathsf{Q} \vdash \mathrm{Proof}_T(\overline{m}, \overline{\ulcorner R_T \urcorner})$ and existentially generalizing $\overline{m}$ to $p$, we obtain
$$
\mathsf{Q} \vdash \exists p \, \Bigl(\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner}) \land \forall q < p \, \neg\mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner})\Bigr),
$$
so $\mathsf{Q} \vdash \mathrm{Prov}_T^R(\overline{\ulcorner R_T \urcorner})$. By the fixed-point equivalence, $\mathsf{Q} \vdash \neg R_T$, whence $T \vdash \neg R_T$. Together with our assumption $T \vdash R_T$, this contradicts the consistency of $T$. Hence $T \nvdash R_T$.

**Proof of (2) ($T \nvdash \neg R_T$):** Suppose toward a contradiction that $T \vdash \neg R_T$. Then there exists $n \in \mathbb{N}$ coding a genuine $T$-proof of $\neg R_T$. By strong representability of $\mathrm{Proof}_T$ in $\mathsf{Q}$,
$$
\mathsf{Q} \vdash \mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \neg R_T \urcorner}).
$$
Because $T$ is **consistent** and $T \vdash \neg R_T$, we have $T \nvdash R_T$. Hence no $k \in \{0, 1, \dots, n\}$ codes a $T$-proof of $R_T$. By strong representability of $\mathrm{Proof}_T$ in $\mathsf{Q}$,
$$
\mathsf{Q} \vdash \neg\mathrm{Proof}_T(\overline{k}, \overline{\ulcorner R_T \urcorner}) \qquad \text{for every } k \in \{0, 1, \dots, n\}.
$$
By the Bounded Quantifier Lemma applied to $\overline{n+1} \equiv S(\overline{n})$ together with axiom **(Q9)** ($p < S(\overline{n}) \leftrightarrow (p < \overline{n} \lor p = \overline{n})$), we obtain
$$
\mathsf{Q} \vdash \forall p \, \bigl((p < \overline{n} \lor p = \overline{n}) \to \neg\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner})\bigr).
$$
Now reason inside $\mathsf{Q}$ to prove the right-hand side of ($\dagger$): let $p$ be arbitrary and assume $\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner})$. By axiom **(Q10)** (trichotomy of $<$),
$$
p < \overline{n} \lor p = \overline{n} \lor \overline{n} < p.
$$
By the formula just proved, either of the first two disjuncts $p < \overline{n}$ or $p = \overline{n}$ implies $\neg\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner})$, contradicting our assumption $\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner})$. Therefore the third disjunct must hold: $\overline{n} < p$. Combining $\overline{n} < p$ with $\mathrm{Proof}_T(\overline{n}, \overline{\ulcorner \neg R_T \urcorner})$ and existentially generalizing $\overline{n}$ to $q$ yields
$$
\exists q < p \, \mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner}).
$$
Discharging $\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner})$ and generalizing over $p$ gives
$$
\mathsf{Q} \vdash \forall p \, \Bigl(\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner}) \to \exists q < p \, \mathrm{Proof}_T(q, \overline{\ulcorner \neg R_T \urcorner})\Bigr).
$$
By ($\dagger$), it follows that $\mathsf{Q} \vdash R_T$, and hence $T \vdash R_T$. Together with our assumption $T \vdash \neg R_T$, this contradicts the consistency of $T$. Hence $T \nvdash \neg R_T$.

**Proof of (3) ($\mathfrak{N} \models R_T$):** By Part (1), $T \nvdash R_T$, so no $p \in \mathbb{N}$ satisfies $\mathrm{Proof}_T(p, \overline{\ulcorner R_T \urcorner})$ in $\mathfrak{N}$. Thus the universally quantified implication on the right-hand side of ($\dagger$) holds vacuously in $\mathfrak{N}$. Since $\mathfrak{N} \models \mathsf{Q}$, ($\dagger$) immediately yields $\mathfrak{N} \models R_T$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 15.2 - The Two Finite Checks in Rosser's Argument
> *Two number lines mark the proof codes examined under opposite assumptions. A proof of $R_T$ with code $m$ calls for checking $q < m$. A proof of $\neg R_T$ with code $n$ calls for checking $p \le n$, leaving $n$ as a smaller witness for every $p > n$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch15 - Godel's Incompleteness Theorems/fig_15_2_rosser_bounds/fig_15_2_rosser_bounds.webp`

## Alternative Proofs via Computability: Incompleteness Without Self-Reference

Gödel's and Rosser's proofs are constructive masterpieces: they hand us explicit independent sentences $G_T$ and $R_T$. Yet one might wonder: is incompleteness somehow an artifact of quirky self-referential sentences, or is it an inescapable consequence of the **theory of computation** from Chapter 13?

Let us give **two** remarkably crisp alternative proofs of incompleteness directly from Chapter 13—neither of which uses the Diagonal Lemma at all! First, we extract Rosser's trick into a reusable gem called the **Separation Lemma**, which will pay massive dividends again in Section 15.3.

> [!theorem] Lemma 15.2.3a (The Separation Lemma for Disjoint R.E. Sets)
> Let $A, B \subseteq \mathbb{N}$ be any two **disjoint** recursively enumerable sets ($A \cap B = \emptyset$). Then there exists an $\mathcal{L}_A$-formula $\sigma(x)$ (with one free variable $x$) that separates $A$ from $B$ inside $\mathsf{Q}$:
> $$
> n \in A \implies \mathsf{Q} \vdash \sigma(\overline{n}), \qquad \text{and} \qquad n \in B \implies \mathsf{Q} \vdash \neg\sigma(\overline{n}).
> $$

**Proof:** By the Projection Characterization of r.e. sets (Chapter 13), there exist recursive binary relations $R_A(x, y)$ and $R_B(x, y)$ such that for every $n \in \mathbb{N}$,
$$
n \in A \iff \exists y \in \mathbb{N} \, R_A(n, y), \qquad n \in B \iff \exists y \in \mathbb{N} \, R_B(n, y).
$$
By the Representability Theorem (Chapter 14), there exist $\mathcal{L}_A$-formulas $\rho_A(x, y)$ and $\rho_B(x, y)$ strongly representing $R_A$ and $R_B$ in $\mathsf{Q}$. Now define the Rosser-style separating formula
$$
\sigma(x) :\equiv \exists y \, \bigl(\rho_A(x, y) \land \forall z < y \, \neg\rho_B(x, z)\bigr).
$$
We check both cases using the exact same finite-check / trichotomy technique as in Theorem 15.2.2:

- **Suppose $n \in A$.** Then there exists $m \in \mathbb{N}$ with $R_A(n, m)$. Because $A \cap B = \emptyset$, we have $n \notin B$, so $\neg R_B(n, k)$ holds for every $k \in \mathbb{N}$—in particular for every $k < m$. By strong representability in $\mathsf{Q}$, $\mathsf{Q} \vdash \rho_A(\overline{n}, \overline{m})$ and $\mathsf{Q} \vdash \neg\rho_B(\overline{n}, \overline{k})$ for all $k < m$. By the Bounded Quantifier Lemma, $\mathsf{Q} \vdash \forall z < \overline{m} \, \neg\rho_B(\overline{n}, z)$, and existential generalization yields $\mathsf{Q} \vdash \sigma(\overline{n})$.
- **Suppose $n \in B$.** Then there exists $m \in \mathbb{N}$ with $R_B(n, m)$. Since $A \cap B = \emptyset$, we have $n \notin A$, so $\neg R_A(n, k)$ holds for every $k \le m$. By strong representability in $\mathsf{Q}$, $\mathsf{Q} \vdash \rho_B(\overline{n}, \overline{m})$ and $\mathsf{Q} \vdash \neg\rho_A(\overline{n}, \overline{k})$ for all $k \le m$. By the Bounded Quantifier Lemma and (Q9), $\mathsf{Q} \vdash \forall y \, ((y < \overline{m} \lor y = \overline{m}) \to \neg\rho_A(\overline{n}, y))$. Now reason in $\mathsf{Q}$: for any $y$, assume $\rho_A(\overline{n}, y)$. By (Q10), $y < \overline{m} \lor y = \overline{m} \lor \overline{m} < y$; the first two cases contradict $\rho_A(\overline{n}, y)$, so $\overline{m} < y$. Combining $\overline{m} < y$ with $\rho_B(\overline{n}, \overline{m})$ gives $\exists z < y \, \rho_B(\overline{n}, z)$. Thus $\mathsf{Q} \vdash \forall y \, (\rho_A(\overline{n}, y) \to \exists z < y \, \rho_B(\overline{n}, z))$, which is logically equivalent to $\neg\sigma(\overline{n})$. $\blacksquare$

Look how instantaneously the full strength of the Gödel–Rosser Theorem drops out of Lemma 15.2.3a and the recursive inseparability of $K_0, K_1$ from Chapter 13!

> [!theorem] Theorem 15.2.3 (Incompleteness via Recursive Inseparability)
> Every consistent, effectively axiomatized extension $T \supseteq \mathsf{Q}$ is incomplete.

**Proof:** Suppose toward a contradiction that $T \supseteq \mathsf{Q}$ is consistent, effectively axiomatized, and **complete**. First observe that $\ulcorner \mathrm{Thm}(T) \urcorner$ must then be **recursive**: given any $k \in \mathbb{N}$, we can effectively test whether $k = \ulcorner \varphi \urcorner$ for some sentence $\varphi \in \mathrm{Sent}(\mathcal{L}_A)$ (if not, output $0$). If $k = \ulcorner \varphi \urcorner$, we systematically search through $p = 0, 1, 2, \dots$ checking the recursive proof relation $\mathrm{Proof}_T(p, \ulcorner \varphi \urcorner)$ and $\mathrm{Proof}_T(p, \ulcorner \neg\varphi \urcorner)$. Because $T$ is complete, one of $\varphi$ or $\neg\varphi$ has a $T$-proof, so the search always halts! Because $T$ is consistent, they cannot both have a $T$-proof: output $1$ if $\varphi$ is proved first, and $0$ if $\neg\varphi$ is proved first. (Equivalently, without invoking Church–Turing: both $\ulcorner \mathrm{Thm}(T) \urcorner$ and its complement $\mathbb{N} \setminus \ulcorner \mathrm{Thm}(T) \urcorner = (\mathbb{N} \setminus \mathrm{Sent}_{\mathcal{L}_A}) \cup \{ \ulcorner \varphi \urcorner : \ulcorner \neg\varphi \urcorner \in \ulcorner \mathrm{Thm}(T) \urcorner \}$ are r.e., so $\ulcorner \mathrm{Thm}(T) \urcorner$ is recursive by Post's Theorem!)

Now apply Lemma 15.2.3a to the recursively inseparable disjoint r.e. sets $K_0, K_1 \subseteq \mathbb{N}$ from Chapter 13 to obtain an $\mathcal{L}_A$-formula $\sigma(x)$ separating $K_0$ from $K_1$ in $\mathsf{Q}$. Define
$$
S_T := \{n \in \mathbb{N} : T \vdash \sigma(\overline{n})\} = \{n \in \mathbb{N} : \ulcorner \sigma(\overline{n}) \urcorner \in \ulcorner \mathrm{Thm}(T) \urcorner\}.
$$
Because the substitution map $n \mapsto \ulcorner \sigma(\overline{n}) \urcorner$ is primitive recursive and $\ulcorner \mathrm{Thm}(T) \urcorner$ is recursive, the set $S_T$ is **recursive**! Yet:
- If $n \in K_0$, then $\mathsf{Q} \vdash \sigma(\overline{n})$, hence $T \vdash \sigma(\overline{n})$, so $K_0 \subseteq S_T$.
- If $n \in K_1$, then $\mathsf{Q} \vdash \neg\sigma(\overline{n})$, hence $T \vdash \neg\sigma(\overline{n})$; by consistency of $T$, $T \nvdash \sigma(\overline{n})$, so $K_1 \cap S_T = \emptyset$.

Thus $S_T$ is a recursive set separating $K_0$ from $K_1$, contradicting the recursive inseparability of $K_0$ and $K_1$! Therefore $T$ cannot be complete. $\blacksquare$

And if we assume the theory $T$ is **sound** (true in $\mathfrak{N}$), we do not even need $K_0, K_1$ or the Separation Lemma—the Halting Set $K$ alone yields a stunning five-line proof of incompleteness!

> [!theorem] Theorem 15.2.4 (Incompleteness of Sound Effectively Axiomatized Theories via the Halting Problem)
> Let $T \supseteq \mathsf{Q}$ be any **sound**, effectively axiomatized $\mathcal{L}_A$-theory. Let $\kappa(x)$ be a $\Sigma_1$ formula defining the Halting Set $K$ in $\mathfrak{N}$ (from Chapter 14). Then there exists $e \in \mathbb{N} \setminus K$ such that $\mathfrak{N} \models \neg\kappa(\overline{e})$ yet $T \nvdash \neg\kappa(\overline{e})$ (and also $T \nvdash \kappa(\overline{e})$). In particular, $T$ is incomplete, and $\mathrm{Th}(\mathfrak{N})$ admits no effective axiomatization.

**Proof:** Consider the set
$$
P := \{e \in \mathbb{N} : T \vdash \neg\kappa(\overline{e})\}.
$$
Since $T$ is effectively axiomatized, $\ulcorner \mathrm{Thm}(T) \urcorner$ is r.e., and since $e \mapsto \ulcorner \neg\kappa(\overline{e}) \urcorner$ is primitive recursive, the set $P$ is **r.e.** Moreover, because $T$ is sound: for every $e \in P$, $T \vdash \neg\kappa(\overline{e})$ implies $\mathfrak{N} \models \neg\kappa(\overline{e})$, so $e \notin K$. Thus
$$
P \subseteq \mathbb{N} \setminus K.
$$
Could $P = \mathbb{N} \setminus K$? No! Because $K$ is r.e., if $\mathbb{N} \setminus K = P$ were also r.e., then Post's Theorem (Chapter 13) would force $K$ to be recursive, contradicting the undecidability of the Halting Problem! Therefore $P$ is a **strict** subset of $\mathbb{N} \setminus K$: there exists an index $e \in (\mathbb{N} \setminus K) \setminus P$. For this $e$:
- Since $e \notin K$, $\mathfrak{N} \models \neg\kappa(\overline{e})$.
- Since $e \notin P$, $T \nvdash \neg\kappa(\overline{e})$.
- Since $T$ is sound and $\mathfrak{N} \not\models \kappa(\overline{e})$, we also have $T \nvdash \kappa(\overline{e})$.

Hence $\neg\kappa(\overline{e})$ is a true $\Pi_1$ sentence that is independent of $T$. In particular, since $\mathrm{Th}(\mathfrak{N})$ is sound, extends $\mathsf{Q}$, and is complete, $\mathrm{Th}(\mathfrak{N})$ cannot be effectively axiomatized. $\blacksquare$

Pause and marvel at what Theorem 15.2.4 tells us! For *any* sound formal system $T$ of mathematics (including $\mathsf{PA}$ and $\mathsf{ZFC}$), there is an explicit Turing machine $M_e$ that **runs forever without halting**, yet $T$ is completely powerless to prove that $M_e$ never halts! (In Problem 15.2.6, you will prove there are in fact *infinitely many* such unprovably non-halting machines!)

## Worked Examples

> [!example] Example: Why $G_{\mathsf{PA}}$ Is a $\Pi_1$ Sentence—and What It Says Elementarily
> Unpack the exact quantifier structure of the Gödel sentence $G_{\mathsf{PA}}$ constructed in Theorem 15.2.1 using the dual $\forall$-form of the Diagonal Lemma. Show carefully that $G_{\mathsf{PA}}$ is logically equivalent to a sentence of the form $\forall x \, \delta(x)$ (or $\forall x_1 \dots \forall x_k \, \delta(x_1, \dots, x_k)$) with $\delta \in \Delta_0$, and explain why—just like Goldbach's Conjecture or Fermat's Last Theorem—$G_{\mathsf{PA}}$ asserts that a single primitive recursive property holds for every natural number (and could in principle be refuted by a single numerical counterexample, if only it were false!).

**Solution:** Let us trace the quantifier prefixes carefully from the ground up.

1. **Complexity of $\mathrm{Proof}_{\mathsf{PA}}(p, x)$ and $\mathrm{Prov}_{\mathsf{PA}}(y)$:** From Chapter 14, the binary relation "$p$ is the Gödel number of a $\mathsf{PA}$-proof of the formula with Gödel number $x$" is primitive recursive, so it is strongly represented in $\mathsf{Q}$ by a $\Sigma_1$ formula $\mathrm{Proof}_{\mathsf{PA}}(p, x) \equiv \exists \vec{u} \, \pi(p, x, \vec{u})$, where $\pi$ is $\Delta_0$. Therefore,
   $$
   \mathrm{Prov}_{\mathsf{PA}}(y) :\equiv \exists p \, \mathrm{Proof}_{\mathsf{PA}}(p, y) \equiv \exists p \exists \vec{u} \, \pi(p, y, \vec{u})
   $$
   is $\Sigma_1$. Taking its negation and pushing $\neg$ past the existential quantifiers shows that $\neg\mathrm{Prov}_{\mathsf{PA}}(y)$ is logically equivalent in $\mathcal{H}_1$ to
   $$
   \forall p \forall \vec{u} \, \neg\pi(p, y, \vec{u}),
   $$
   which is $\Pi_1$ because $\neg\pi$ is $\Delta_0$.
2. **Applying the dual $\forall$-form of Theorem 15.1.1:** Writing the $\Sigma_1$ diagonal-representation formula as $D(x, y) \equiv \exists \vec{w} \, \delta_D(x, y, \vec{w})$ (with $\delta_D \in \Delta_0$ and variables $\vec{w}$ disjoint from $p, \vec{u}, y$), the dual $\forall$-form constructs
   $$
   G_{\mathsf{PA}} :\equiv \forall y \, \bigl(D(\overline{m'}, y) \to \neg\mathrm{Prov}_{\mathsf{PA}}(y)\bigr)
   \equiv \forall y \, \Bigl(\exists \vec{w} \, \delta_D(\overline{m'}, y, \vec{w}) \to \forall p \forall \vec{u} \, \neg\pi(p, y, \vec{u})\Bigr).
   $$
   Using the pure first-order equivalences $(\exists w \, \alpha \to \beta) \leftrightarrow \forall w \, (\alpha \to \beta)$ (when $w \notin \mathrm{FV}(\beta)$) and $(\alpha \to \forall u \, \beta) \leftrightarrow \forall u \, (\alpha \to \beta)$ (when $u \notin \mathrm{FV}(\alpha)$), $G_{\mathsf{PA}}$ is logically equivalent in $\mathcal{H}_1$ to
   $$
   \forall y \forall \vec{w} \forall p \forall \vec{u} \, \Bigl(\delta_D(\overline{m'}, y, \vec{w}) \to \neg\pi(p, y, \vec{u})\Bigr).
   $$
   Since $\Delta_0$ formulas are closed under $\neg$ and $\to$, the matrix $\delta_D(\overline{m'}, y, \vec{w}) \to \neg\pi(p, y, \vec{u})$ is $\Delta_0$! (Even further, inside $\mathsf{PA}$, we can collapse the block of universal quantifiers into a *single* universal quantifier $\forall b \, \forall y < b \, \forall \vec{w} < b \, \forall p < b \, \forall \vec{u} < b \, (\dots)$, whose body is $\Delta_0$!)
3. **Elementary meaning:** A $\Pi_1$ sentence $\forall x \, \delta(x)$ (with $\delta \in \Delta_0$) has the exact same logical shape as the most famous universal conjectures of number theory:
   - **Goldbach's Conjecture:** *"For every $n \ge 2$, $2n$ is a sum of two primes."*
   - **Fermat's Last Theorem:** *"For every $a, b, c, n$ with $a, b, c \ge 1$ and $n \ge 3$, $a^n + b^n \neq c^n$."*
   - **The Gödel Sentence $G_{\mathsf{PA}}$:** *"For every $b \in \mathbb{N}$, no $p < b$ codes a $\mathsf{PA}$-proof of $G_{\mathsf{PA}}$."*

   In every such $\Pi_1$ statement, for each individual natural number $b \in \mathbb{N}$ we can mechanically verify $\delta(\overline{b})$ in finitely many steps—indeed $\mathsf{Q}$ proves $\delta(\overline{0}), \delta(\overline{1}), \delta(\overline{2}), \dots$ one by one! If $G_{\mathsf{PA}}$ were *false*, there would exist a concrete finite counterexample $b_0 \in \mathbb{N}$ with $\neg\delta(\overline{b_0})$, and $\mathsf{Q}$ would instantly refute $G_{\mathsf{PA}}$! The miracle of incompleteness is that **every single numerical instance** $\delta(\overline{n})$ is provable in $\mathsf{PA}$, yet the **universal generalization** $\forall b \, \delta(b)$ eludes all proofs in $\mathsf{PA}$. $\blacksquare$

> [!example] Example: "I Am False" vs. "I Am Unprovable"—A Structural Post-Mortem
> Compare side by side the derivation of a contradiction from the Liar sentence $L \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner})$ (Theorem 15.1.3) and the derivation of incompleteness from the Gödel sentence $G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$ (Theorem 15.2.1). Pinpoint the **exact single logical rule** that holds for truth $\mathrm{Tr}$ yet fails for provability $\mathrm{Prov}_T$, and explain how that failure rescues consistency at the cost of completeness.

**Solution:** Look at the two biconditionals side by side inside a sound, effectively axiomatized theory $T \supseteq \mathsf{Q}$ (with $\mathfrak{N} \models T$):
$$
\mathfrak{N} \models L \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner}) \qquad \text{versus} \qquad \mathfrak{N} \models G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner}).
$$
In both cases, truth satisfies **both** directions of Convention T:
- **(T-Out / Reflection):** $\mathfrak{N} \models \mathrm{Tr}(\overline{\ulcorner \varphi \urcorner}) \implies \mathfrak{N} \models \varphi$.
- **(T-In / Completeness):** $\mathfrak{N} \models \varphi \implies \mathfrak{N} \models \mathrm{Tr}(\overline{\ulcorner \varphi \urcorner})$.

Now check those exact two directions for $\mathrm{Prov}_T$ (assuming $T$ is sound):
- **(Prov-Out / Soundness):** Does $\mathfrak{N} \models \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \implies \mathfrak{N} \models \varphi$? **YES!** Because $\mathfrak{N} \models \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ means $T \vdash \varphi$, and since $T$ is sound, $\mathfrak{N} \models \varphi$!
- **(Prov-In / Completeness):** Does $\mathfrak{N} \models \varphi \implies \mathfrak{N} \models \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$? **THIS IS THE EXACT RULE THAT FAILS!**

Watch what happens when we run the Liar argument on $G_T$ using only **(Prov-Out)**:
1. Suppose $\mathfrak{N} \not\models G_T$. By the fixed-point equivalence, $\mathfrak{N} \models \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. Applying **(Prov-Out)** gives $\mathfrak{N} \models G_T$, contradiction! Therefore, **$\mathfrak{N} \models G_T$ is forced!**
2. Now run the second half: since $\mathfrak{N} \models G_T$, the fixed-point equivalence gives $\mathfrak{N} \models \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$, meaning $T \nvdash G_T$. If **(Prov-In)** held for $G_T$, we would deduce $\mathfrak{N} \models \mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$ and crash into a contradiction! Instead, **(Prov-In)** fails specifically at $\varphi :\equiv G_T$: $G_T$ is true in $\mathfrak{N}$, yet unprovable in $T$.

So the Liar paradox does not break mathematics—it *measures* the exact gap between syntactic provability and semantic truth! Because **(Prov-Out)** holds (by soundness) while the Liar symmetry cannot both hold, **(Prov-In)** *must* break down, forcing the existence of true unprovable sentences. $\blacksquare$

## 15.2 Exercises

### Problem 15.2.1: A Consistent Yet $\omega$-Inconsistent Theory

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{Q}$ be a consistent, effectively axiomatized $\mathcal{L}_A$-theory, and let $G_T$ be a Gödel sentence for $T$ satisfying $\mathsf{Q} \vdash G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. Define $T' := T \cup \{\neg G_T\}$. Using **only** the results of Sections 15.1–15.2 (without invoking Gödel's Second Incompleteness Theorem), prove that:
> 1. $T'$ is consistent;
> 2. $T'$ is effectively axiomatized;
> 3. $T'$ is $\omega$-inconsistent (and not $\Sigma_1$-sound).

### Problem 15.2.2: Strict Separation of Soundness Levels and Truth of Consistent $\Pi_1$ Sentences

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{Q}$ be an $\mathcal{L}_A$-theory.
> 1. Prove that if $T \supseteq \mathsf{PA}$ is $\omega$-consistent, then $T$ is $\Sigma_1$-sound for every $\Sigma_1$ sentence of the form $\exists x_1 \dots \exists x_k \, \delta(x_1, \dots, x_k)$ with $\delta \in \Delta_0$.
> 2. Prove that every $\Pi_1$ sentence $\pi \in \mathrm{Sent}(\mathcal{L}_A)$ that is consistent with $\mathsf{Q}$ (i.e., $\mathsf{Q} \cup \{\pi\}$ is consistent) is **true** in $\mathfrak{N}$.
> 3. Deduce that if $T \supseteq \mathsf{Q}$ is sound and $\pi$ is any $\Pi_1$ sentence independent of $T$, then $T \cup \{\pi\}$ is sound, whereas $T \cup \{\neg\pi\}$ is consistent yet **not** $\Sigma_1$-sound.

### Problem 15.2.3: Incompleteness of All Consistent R.E. Theories via Craig's Theorem

> [!abstract] Problem Statement
> Suppose $T \supseteq \mathsf{Q}$ is a consistent $\mathcal{L}_A$-theory whose set of axioms $\ulcorner T \urcorner$ is **not** assumed to be recursive, but whose set of theorems $\ulcorner \mathrm{Thm}(T) \urcorner$ is recursively enumerable (for instance, $\ulcorner T \urcorner$ itself is r.e.). Using Craig's Theorem (Chapter 14) and the Gödel–Rosser Theorem (Theorem 15.2.2), prove that $T$ is incomplete.

### Problem 15.2.4: Infinitely Many Pairwise Inequivalent Independent Sentences and $2^{\aleph_0}$ Completions

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{Q}$ be a consistent, effectively axiomatized $\mathcal{L}_A$-theory.
> 1. By iterating the Gödel–Rosser Theorem along a binary tree of consistent extensions of $T$, construct an infinite sequence of sentences $\varphi_0, \varphi_1, \varphi_2, \dots \in \mathrm{Sent}(\mathcal{L}_A)$ such that for every $k \ge 1$ and every binary string $(\varepsilon_0, \dots, \varepsilon_{k-1}) \in \{0, 1\}^k$, the theory
>    $$
>    T \cup \{\varphi_0^{\varepsilon_0}, \dots, \varphi_{k-1}^{\varepsilon_{k-1}}\}
>    $$
>    is consistent (where $\varphi^1 :\equiv \varphi$ and $\varphi^0 :\equiv \neg\varphi$).
> 2. Deduce that every $\varphi_n$ is independent of $T$, that $T \nvdash \varphi_m \leftrightarrow \varphi_n$ whenever $m \neq n$, and (using Compactness and Lindenbaum's Lemma from Chapter 2) that $T$ has at least $2^{\aleph_0}$ distinct complete consistent extensions!

### Problem 15.2.5: Testing Every Hypothesis of the Gödel–Rosser Theorem

> [!abstract] Problem Statement
> The Gödel–Rosser Theorem asserts that no first-order theory $T$ can simultaneously be (i) consistent, (ii) effectively axiomatized, (iii) an extension of $\mathsf{Q}$, and (iv) complete. Prove that **each** of the three hypotheses (i), (ii), and (iii) is indispensable by exhibiting, for each hypothesis, a concrete **complete** $\mathcal{L}_A$-theory that violates *only* that hypothesis while satisfying the other two. Justify every claim rigorously.

### Problem 15.2.6: Infinitely Many Unprovably Non-Halting Turing Machines

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{Q}$ be a sound, effectively axiomatized $\mathcal{L}_A$-theory, and let $\kappa(x)$ be a $\Sigma_1$ formula defining the Halting Set $K$ in $\mathfrak{N}$. Consider the set
> $$
> U := \{e \in \mathbb{N} : e \notin K \text{ and } T \nvdash \neg\kappa(\overline{e})\}.
> $$
> Prove that $U$ is **not** recursively enumerable, and deduce that $U$ is infinite.

---

# 15.3 Undecidability: Church's Theorem and Essential Undecidability

We have just witnessed the collapse of Hilbert's first dream: no consistent, effectively axiomatized theory extending $\mathsf{Q}$ can be complete. Now we turn to Hilbert's **second** dream—what he and Wilhelm Ackermann called in 1928 *das Entscheidungsproblem* ("the decision problem"), which Hilbert regarded as the central problem of mathematical logic:

> *Is there an effective mechanical procedure that, given an arbitrary first-order sentence $\varphi$, decides in finitely many steps whether $\varphi$ is logically valid ($\models \varphi$)—or, more broadly, whether $\varphi$ is provable in a fixed theory like $\mathsf{PA}$?*

In 1936, Alonzo Church (using the $\lambda$-calculus and Gödel's arithmetization) and Alan Turing (independently, using Turing machines) proved that the answer is **no**. Even more dramatically, using the Separation Lemma we already proved in Section 15.2, we will establish a far stronger phenomenon discovered by Alfred Tarski, Andrzej Mostowski, and Raphael Robinson: **every** consistent extension of $\mathsf{Q}$—even a **complete**, non-effectively-axiomatized theory like $\mathrm{Th}(\mathfrak{N})$!—is **undecidable**. And because $\mathsf{Q}$ is axiomatized by just ten sentences, the undecidability of $\mathsf{Q}$ will topple the *Entscheidungsproblem* for pure first-order logic in three unforgettable lines.

## Decidable and Essentially Undecidable Theories

Let us make the notion of decidability completely precise.

> [!abstract] Definition: Decidable and Essentially Undecidable Theories
> Let $\mathcal{L}$ be a countable first-order language equipped with an effective Gödel numbering, and let $T$ be an $\mathcal{L}$-theory.
> 1. $T$ is **decidable** if its set of theorem Gödel numbers $\ulcorner \mathrm{Thm}(T) \urcorner := \{\ulcorner \varphi \urcorner : \varphi \in \mathrm{Sent}(\mathcal{L}) \text{ and } T \vdash \varphi\}$ is **recursive**. Otherwise, $T$ is **undecidable**.
> 2. $T$ is **essentially undecidable** if $T$ is consistent and **every consistent extension** $T' \supseteq T$ (in the same language $\mathcal{L}$, whether effectively axiomatized or not!) is undecidable.

Before proving undecidability, notice a fundamental positive link between completeness and decidability (which we already glimpsed inside the proof of Theorem 15.2.3).

> [!theorem] Proposition 15.3.0 (Complete + Consistent + Effectively Axiomatized $\implies$ Decidable)
> Let $T$ be a **complete**, **consistent**, and **effectively axiomatized** theory in a countable language $\mathcal{L}$ (with recursive set of sentence codes $\mathrm{Sent}_{\mathcal{L}}$). Then $T$ is **decidable**.

**Proof:** Because $T$ is effectively axiomatized, the binary relation $\mathrm{Proof}_T(p, x)$ is recursive, so $\ulcorner \mathrm{Thm}(T) \urcorner = \{x \in \mathrm{Sent}_{\mathcal{L}} : \exists p \, \mathrm{Proof}_T(p, x)\}$ is **recursively enumerable**. Now consider its complement $\mathbb{N} \setminus \ulcorner \mathrm{Thm}(T) \urcorner$. Because $T$ is both **complete** and **consistent**, for every sentence $\varphi \in \mathrm{Sent}(\mathcal{L})$,
$$
T \nvdash \varphi \iff T \vdash \neg\varphi.
$$
Therefore, for every $n \in \mathbb{N}$,
$$
n \in \mathbb{N} \setminus \ulcorner \mathrm{Thm}(T) \urcorner \iff (n \notin \mathrm{Sent}_{\mathcal{L}}) \lor \bigl(n \in \mathrm{Sent}_{\mathcal{L}} \land \mathrm{neg}(n) \in \ulcorner \mathrm{Thm}(T) \urcorner\bigr).
$$
Since $\mathrm{Sent}_{\mathcal{L}}$ is recursive, $\mathrm{neg}$ is primitive recursive, and $\ulcorner \mathrm{Thm}(T) \urcorner$ is r.e., the set $\mathbb{N} \setminus \ulcorner \mathrm{Thm}(T) \urcorner$ is a union of two r.e. sets and hence is **r.e.** By **Post's Theorem** (Chapter 13), since both $\ulcorner \mathrm{Thm}(T) \urcorner$ and its complement are r.e., $\ulcorner \mathrm{Thm}(T) \urcorner$ is **recursive**—that is, $T$ is decidable! $\blacksquare$

Proposition 15.3.0 is a double-edged sword:
- In the **positive** direction, it gives us a golden recipe for proving theories **decidable** (find a recursive axiomatization and prove completeness—for example, using Vaught's Test from Chapter 2.5!).
- In the **contrapositive** direction, it tells us that any consistent, effectively axiomatized, **undecidable** theory must automatically be **incomplete**!

## Essential Undecidability of $\mathsf{Q}$

Now let us prove the master theorem on the undecidability of arithmetic. Notice the crucial upgrade over Section 15.2: here we drop the effective-axiomatization hypothesis **completely**! Even if an oracle handed you an infinitely complex, non-computable set of axioms extending $\mathsf{Q}$, as long as those axioms stay consistent, there is *still* no algorithm to decide its theorems!

> [!theorem] Theorem 15.3.1 (Inseparability Theorem and Essential Undecidability of $\mathsf{Q}$)
> Let $T \supseteq \mathsf{Q}$ be **any consistent $\mathcal{L}_A$-theory** (not necessarily effectively axiomatized). Then:
> 1. The sets $\ulcorner \mathrm{Thm}(T) \urcorner$ and $\ulcorner \mathrm{Ref}(T) \urcorner := \{\ulcorner \varphi \urcorner : \varphi \in \mathrm{Sent}(\mathcal{L}_A) \text{ and } T \vdash \neg\varphi\}$ are **recursively inseparable**: there is no recursive set $R \subseteq \mathbb{N}$ such that $\ulcorner \mathrm{Thm}(T) \urcorner \subseteq R$ and $\ulcorner \mathrm{Ref}(T) \urcorner \cap R = \emptyset$.
> 2. In particular, $T$ is **undecidable**.
>
> Consequently, **$\mathsf{Q}$ is essentially undecidable**, and $\mathsf{Q}$, $\mathsf{PA}$, and $\mathrm{Th}(\mathfrak{N})$ are all undecidable.

**Proof:** Let $K_0, K_1 \subseteq \mathbb{N}$ be the disjoint, recursively inseparable r.e. sets from Chapter 13. By the **Separation Lemma** (Lemma 15.2.3a), there exists an $\mathcal{L}_A$-formula $\sigma(x)$ such that
$$
n \in K_0 \implies \mathsf{Q} \vdash \sigma(\overline{n}), \qquad \text{and} \qquad n \in K_1 \implies \mathsf{Q} \vdash \neg\sigma(\overline{n}).
$$
Define the primitive recursive function $f : \mathbb{N} \to \mathbb{N}$ by $f(n) := \ulcorner \sigma(\overline{n}) \urcorner$.

**Proof of (1):** Suppose toward a contradiction that there exists a recursive set $R \subseteq \mathbb{N}$ separating $\ulcorner \mathrm{Thm}(T) \urcorner$ from $\ulcorner \mathrm{Ref}(T) \urcorner$:
$$
\ulcorner \mathrm{Thm}(T) \urcorner \subseteq R \qquad \text{and} \qquad \ulcorner \mathrm{Ref}(T) \urcorner \cap R = \emptyset.
$$
Define the inverse-image set
$$
S := f^{-1}(R) = \{n \in \mathbb{N} : \ulcorner \sigma(\overline{n}) \urcorner \in R\}.
$$
Because $f$ is primitive recursive and $R$ is recursive, the characteristic function $\chi_S = \chi_R \circ f$ is recursive, so $S$ is **recursive**! Now check where $K_0$ and $K_1$ land relative to $S$:
- If $n \in K_0$, then $\mathsf{Q} \vdash \sigma(\overline{n})$; since $T \supseteq \mathsf{Q}$, we have $T \vdash \sigma(\overline{n})$, so $f(n) = \ulcorner \sigma(\overline{n}) \urcorner \in \ulcorner \mathrm{Thm}(T) \urcorner \subseteq R$, hence $n \in S$. Thus $K_0 \subseteq S$.
- If $n \in K_1$, then $\mathsf{Q} \vdash \neg\sigma(\overline{n})$; since $T \supseteq \mathsf{Q}$, we have $T \vdash \neg\sigma(\overline{n})$, so $f(n) = \ulcorner \sigma(\overline{n}) \urcorner \in \ulcorner \mathrm{Ref}(T) \urcorner$. Since $\ulcorner \mathrm{Ref}(T) \urcorner \cap R = \emptyset$, we get $f(n) \notin R$, hence $n \notin S$. Thus $K_1 \cap S = \emptyset$.

Therefore $S$ is a recursive set separating $K_0$ from $K_1$, contradicting the recursive inseparability of $K_0$ and $K_1$! This proves (1).

**Proof of (2):** Because $T$ is **consistent**, $\ulcorner \mathrm{Thm}(T) \urcorner$ and $\ulcorner \mathrm{Ref}(T) \urcorner$ are disjoint: $\ulcorner \mathrm{Thm}(T) \urcorner \cap \ulcorner \mathrm{Ref}(T) \urcorner = \emptyset$. If $\ulcorner \mathrm{Thm}(T) \urcorner$ were recursive, then setting $R := \ulcorner \mathrm{Thm}(T) \urcorner$ would yield a recursive set with $\ulcorner \mathrm{Thm}(T) \urcorner \subseteq R$ and $\ulcorner \mathrm{Ref}(T) \urcorner \cap R = \emptyset$, directly contradicting (1)! Hence $\ulcorner \mathrm{Thm}(T) \urcorner$ is not recursive, meaning $T$ is undecidable.

Finally, since $\mathfrak{N} \models \mathsf{Q}$, $\mathfrak{N} \models \mathsf{PA}$, and $\mathfrak{N} \models \mathrm{Th}(\mathfrak{N})$, all three theories are consistent extensions of $\mathsf{Q}$, so all three are undecidable, and $\mathsf{Q}$ is essentially undecidable. $\blacksquare$

Pause and reflect on the sheer scope of Theorem 15.3.1! Not only is $\mathsf{PA}$ undecidable, and not only is $\mathrm{Th}(\mathfrak{N})$ undecidable—you cannot even build a "partial decision procedure" $R$ that says YES to every theorem of $\mathsf{Q}$ and NO to every refutable sentence of $\mathsf{Q}$ (while being allowed to guess arbitrarily on every independent sentence!). No recursive boundary can slice between the theorems and refutations of $\mathsf{Q}$.

## Church's Theorem: The Negative Solution to Hilbert's *Entscheidungsproblem*

We are now three lines away from demolishing Hilbert's *Entscheidungsproblem*. Look back and ask yourself: **why did we spend so much care in Chapter 12 proving representability inside Robinson's tiny finite theory $\mathsf{Q}$ instead of just using Peano Arithmetic $\mathsf{PA}$?**

Here is the ultimate payoff! Peano Arithmetic $\mathsf{PA}$ has **infinitely many** axioms (and in fact is not finitely axiomatizable), so you cannot bundle all of $\mathsf{PA}$ into a single sentence $\mathsf{PA}^*$. Robinson Arithmetic $\mathsf{Q}$, by contrast, has **exactly ten sentences** (Q1)–(Q10)! We can conjoin all ten into a single $\mathcal{L}_A$-sentence
$$
\mathsf{Q}^* :\equiv \mathrm{Q}_1 \land \mathrm{Q}_2 \land \dots \land \mathrm{Q}_{10}.
$$
Let $\mathrm{Val}_{\mathcal{L}_A} := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : \models \varphi\}$ denote the set of **logically valid** $\mathcal{L}_A$-sentences (sentences true in *every* $\mathcal{L}_A$-structure under every interpretation of $0, S, +, \cdot, <$!).

> [!theorem] Theorem 15.3.2 (Church's Theorem — Negative Solution to the *Entscheidungsproblem*, 1936)
> The set $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ of Gödel numbers of logically valid $\mathcal{L}_A$-sentences is **recursively enumerable**, yet **not recursive**. In other words, first-order validity is **semi-decidable** (valid sentences can be effectively listed) but **undecidable** (no algorithm decides logical validity for all first-order sentences).

**Proof:** First, why is $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ recursively enumerable? By **Soundness and Gödel's Completeness Theorem** for $\mathcal{H}_1$ (Chapter 2.4), a sentence $\varphi \in \mathrm{Sent}(\mathcal{L}_A)$ is logically valid ($\models \varphi$) if and only if it is provable in the empty theory ($\emptyset \vdash \varphi$). Since the empty theory $\emptyset$ is trivially effectively axiomatized (its set of non-logical axioms is $\emptyset$, which is recursive!), the binary proof relation $\mathrm{Proof}_{\emptyset}(p, x)$ is recursive, and therefore
$$
\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner = \{x \in \mathrm{Sent}_{\mathcal{L}_A} : \exists p \in \mathbb{N} \, \mathrm{Proof}_{\emptyset}(p, x)\}
$$
is **recursively enumerable**!

Second, why is $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ **not** recursive? Let $\mathsf{Q}^* :\equiv \mathrm{Q}_1 \land \mathrm{Q}_2 \land \dots \land \mathrm{Q}_{10}$ be the single sentence conjoining all ten axioms of $\mathsf{Q}$. For every sentence $\varphi \in \mathrm{Sent}(\mathcal{L}_A)$:
$$
\begin{aligned}
\mathsf{Q} \vdash \varphi &\iff \{\mathsf{Q}^*\} \vdash \varphi \\
&\iff \emptyset \vdash (\mathsf{Q}^* \to \varphi) && \text{(Deduction Theorem, Chapter 2)} \\
&\iff \models (\mathsf{Q}^* \to \varphi) && \text{(Soundness \& Completeness, Chapter 2.4).}
\end{aligned}
$$
Define the total primitive recursive function $g : \mathbb{N} \to \mathbb{N}$ by
$$
g(n) := \begin{cases}
\mathrm{imp}(\ulcorner \mathsf{Q}^* \urcorner, n) & \text{if } n \in \mathrm{Sent}_{\mathcal{L}_A}, \\
\ulcorner \bot \urcorner & \text{otherwise,}
\end{cases}
$$
where $\mathrm{imp}(\ulcorner \alpha \urcorner, \ulcorner \beta \urcorner) = \ulcorner \alpha \to \beta \urcorner$ is the primitive recursive implication-coding function from Chapter 14. Since $\bot$ is not logically valid ($\mathfrak{N} \not\models \bot$), we have for **every** $n \in \mathbb{N}$:
$$
n \in \ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner \iff g(n) \in \ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner.
$$
Thus $\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$ is many-one reducible to $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$! If $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ were recursive, then $\chi_{\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner} = \chi_{\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner} \circ g$ would be recursive, making $\mathsf{Q}$ decidable—directly contradicting **Theorem 15.3.1**! Therefore $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ is **not** recursive. $\blacksquare$

> [!figure] Figure Placeholder: Figure 15.3 - Reducing Theoremhood in $\mathsf{Q}$ to First-Order Validity
> *The ten axioms combine into $\mathsf{Q}^*$. The reduction $g$ sends a sentence code $\ulcorner\varphi\urcorner$ to $\ulcorner\mathsf{Q}^* \to \varphi\urcorner$ and every input outside the sentence codes to $\ulcorner\bot\urcorner$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch15 - Godel's Incompleteness Theorems/fig_15_3_church_reduction/fig_15_3_church_reduction.webp`

> [!note] How Little Language Does Undecidability Require—and Which Famous Theories *Are* Decidable?
> Church's Theorem holds far more generally than just for the arithmetic language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$:
> - **A Single Binary Relation Suffices:** By coding the graphs of $0, S, +, \cdot, <$ inside a single binary relation symbol $R(x, y)$ (using a standard set-theoretic or graph-theoretic interpretation of $\mathsf{Q}$—compare Problem 15.3.5!), first-order validity is already **undecidable** in a purely relational language containing **one single binary predicate symbol** (and no function symbols or constants at all!). On the other hand, as you will prove in Problem 15.3.3, pure **monadic** first-order logic (containing only unary predicates and no equality) *is* decidable! Thus the exact threshold of undecidability in first-order logic lies sharply between arity $1$ and arity $2$.
> - **Turing's Direct Reduction (1936):** Alan Turing independently proved Church's Theorem without passing through $\mathsf{Q}$ at all! Given any Turing machine $M$ and input $n$, Turing effectively constructed a single first-order sentence $\tau_{M, n}$ that describes the step-by-step tape configurations of $M$ on input $n$ and asserts that $M$ reaches a halting state, so that $M$ halts on $n$ if and only if $\models \tau_{M, n}$. Undecidability of the Halting Problem then immediately gives undecidability of first-order validity!
> - **A Rich Landscape of *Decidable* Theories:** Undecidability does **not** mean every mathematical theory is undecidable! Several landmark theories of mathematics are **decidable**:
>   1. **Dense Linear Orders without Endpoints ($\mathrm{DLO}$):** As we proved via Vaught's Test in Chapter 2.5, $\mathrm{DLO}$ is complete, consistent, and finitely axiomatized—hence decidable by Proposition 15.3.0!
>   2. **Presburger Arithmetic ($\mathrm{Th}(\mathbb{N}, 0, S, +)$):** Drop multiplication $\cdot$ from $\mathcal{L}_A$, keeping only addition! Mojżesz Presburger proved in 1929 (using quantifier elimination) that arithmetic with *addition alone* is **complete** and **decidable**! (Similarly, Skolem showed that $(\mathbb{N}, \cdot)$ with multiplication alone is decidable! It is the **interaction** of $+$ and $\cdot$ together that unlocks Gödel coding, universal computation, incompleteness, and undecidability!)
>   3. **Tarski's Real Closed Fields ($\mathrm{Th}(\mathbb{R}, 0, 1, +, \cdot, <)$):** Remarkably, first-order arithmetic over the **real numbers** $\mathbb{R}$—including *both* $+$ and $\cdot$!—is **complete and decidable** (Alfred Tarski, 1948, via quantifier elimination and Sturm's theorem)! Why doesn't Gödel's theorem apply to $(\mathbb{R}, 0, 1, +, \cdot, <)$? Because you **cannot define the subset $\mathbb{N} \subseteq \mathbb{R}$** by any first-order formula in $(\mathbb{R}, 0, 1, +, \cdot, <)$ (every definable subset of $\mathbb{R}$ is a finite union of points and open intervals)!
>   4. **Algebraically Closed Fields of Fixed Characteristic ($\mathrm{ACF}_p$ and $\mathrm{ACF}_0$, e.g., $\mathrm{Th}(\mathbb{C}, 0, 1, +, \cdot)$):** Also complete (by Łoś–Vaught's Test for uncountable categoricity, Chapter 2.5!) and effectively axiomatized, hence **decidable** by Proposition 15.3.0!

## Worked Examples

> [!example] Example: Direct Many-One Reduction $K \le_m \ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$
> Without appealing to the recursively inseparable pair $K_0, K_1$ or the Separation Lemma, give a direct five-line proof that the Halting Set $K$ is many-one reducible to $\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$, and deduce that $\mathsf{Q}$ is undecidable. Why does this simpler proof **not** establish the essential undecidability of $\mathsf{Q}$ for arbitrary consistent extensions $T \supseteq \mathsf{Q}$?

**Solution:** Let us build the direct reduction $K \le_m \ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$ using only $\Sigma_1$-Completeness and Soundness of $\mathsf{Q}$!

1. Because the Halting Set $K \subseteq \mathbb{N}$ is r.e., the Representability Theorem (Chapter 14) gives a $\Sigma_1$ formula $\kappa(x)$ of $\mathcal{L}_A$ that defines $K$ in $\mathfrak{N}$: for every $n \in \mathbb{N}$,
   $$
   n \in K \iff \mathfrak{N} \models \kappa(\overline{n}).
   $$
2. For each $n \in \mathbb{N}$, the sentence $\kappa(\overline{n})$ is a **$\Sigma_1$ sentence**. Now combine two facts about $\mathsf{Q}$:
   - If $n \in K$, then $\mathfrak{N} \models \kappa(\overline{n})$, so by **$\Sigma_1$-Completeness of $\mathsf{Q}$** (Chapter 12), $\mathsf{Q} \vdash \kappa(\overline{n})$.
   - Conversely, if $\mathsf{Q} \vdash \kappa(\overline{n})$, then because $\mathsf{Q}$ is **sound** ($\mathfrak{N} \models \mathsf{Q}$), we have $\mathfrak{N} \models \kappa(\overline{n})$, so $n \in K$.
3. Combining both directions yields, for **every** $n \in \mathbb{N}$:
   $$
   n \in K \iff \mathsf{Q} \vdash \kappa(\overline{n}) \iff \ulcorner \kappa(\overline{n}) \urcorner \in \ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner.
   $$
4. Since the map $h(n) := \ulcorner \kappa(\overline{n}) \urcorner$ is primitive recursive, this shows $K \le_m \ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$. Because $K$ is not recursive (Chapter 13), $\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$ cannot be recursive—so $\mathsf{Q}$ is undecidable!

Now see **why this simpler argument stops short of essential undecidability**! Look closely at step 2: the reverse implication ($T \vdash \kappa(\overline{n}) \implies n \in K$) used the **$\Sigma_1$-soundness** of $\mathsf{Q}$! If $T \supseteq \mathsf{Q}$ is merely a **consistent** extension of $\mathsf{Q}$ (not necessarily $\Sigma_1$-sound), then $T$ can falsely prove $\kappa(\overline{n})$ for indices $n \notin K$ (indeed, for any $e \notin K$ with $\mathsf{Q} \nvdash \neg\kappa(\overline{e})$ from Theorem 15.2.4, the theory $T := \mathsf{Q} \cup \{\kappa(\overline{e})\}$ is consistent yet proves $\kappa(\overline{e})$!), breaking the equivalence $n \in K \iff T \vdash \kappa(\overline{n})$. The argument above only proves that every **$\Sigma_1$-sound** extension of $\mathsf{Q}$ is undecidable. To handle **arbitrary consistent** (even $\Sigma_1$-unsound!) extensions $T \supseteq \mathsf{Q}$, we genuinely needed the symmetric push-pull of a recursively inseparable pair $K_0, K_1$ and Rosser's Separation Lemma in Theorem 15.3.1. $\blacksquare$

> [!example] Example: A Concrete Decision Algorithm for $\mathrm{DLO}$ vs. Undecidability of Consistency with $\mathsf{Q}$
> 1. Recall the theory $\mathrm{DLO}$ of dense linear orders without endpoints in $\mathcal{L}_{<} = \{<\}$ from Chapter 2.5. Explain explicitly how Proposition 15.3.0 yields a concrete decision algorithm for $\mathrm{DLO}$, and trace what happens when the algorithm is fed the sentence $\varphi :\equiv \forall x \exists y \exists z \, (x < y \land y < z)$ versus its negation.
> 2. In sharp contrast, define $\mathrm{Cons}(\mathsf{Q}) := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : \mathsf{Q} \cup \{\varphi\} \text{ is consistent}\}$. Prove that $\ulcorner \mathrm{Cons}(\mathsf{Q}) \urcorner$ is **undecidable** (not recursive), and explain how this directly shows that satisfiability of $\mathcal{L}_A$-sentences is also undecidable.

**Solution:**
1. **Deciding $\mathrm{DLO}$:** Recall from Chapter 2.5 that $\mathrm{DLO}$ is axiomatized by six explicit sentences (irreflexivity, transitivity, linearity, density, no minimum, no maximum), so its axiom set is finite and hence trivially recursive. Moreover, $(\mathbb{Q}, <) \models \mathrm{DLO}$ shows $\mathrm{DLO}$ is consistent, and Cantor's back-and-forth theorem showed $\mathrm{DLO}$ is $\aleph_0$-categorical with no finite models, whence **Vaught's Test** (Chapter 2.5) proves $\mathrm{DLO}$ is **complete**! By Proposition 15.3.0, $\mathrm{DLO}$ is decidable via the following concrete algorithm:
   - Given any input $\mathcal{L}_{<}$-sentence $\psi$, iterate $p = 0, 1, 2, \dots$ in order.
   - At step $p$, check the recursive predicate $\mathrm{Proof}_{\mathrm{DLO}}(p, \ulcorner \psi \urcorner)$: if true, **halt and output YES** ($\mathrm{DLO} \vdash \psi$).
   - Next check $\mathrm{Proof}_{\mathrm{DLO}}(p, \ulcorner \neg\psi \urcorner)$: if true, **halt and output NO** ($\mathrm{DLO} \nvdash \psi$).

   Because $\mathrm{DLO}$ is complete, one of $\psi$ or $\neg\psi$ has a finite $\mathcal{H}_1$-proof from the six $\mathrm{DLO}$ axioms, so the loop is **guaranteed to halt**! Because $\mathrm{DLO}$ is consistent, the answer is guaranteed to be right! When fed $\varphi \equiv \forall x \exists y \exists z \, (x < y \land y < z)$ (which holds in $(\mathbb{Q}, <)$, hence is provable from the "no maximum" axiom applied twice), the search encounters the code $p_0$ of that proof and halts with **YES**. When fed $\neg\varphi$, the search encounters the code $p_1$ of a proof of $\neg\neg\varphi$ (from $\varphi$ via double negation) and halts with **NO**.
2. **Undecidability of $\mathrm{Cons}(\mathsf{Q})$:** By the Deduction Theorem and completeness/consistency, for every $\mathcal{L}_A$-sentence $\varphi$:
   $$
   \varphi \in \mathrm{Thm}(\mathsf{Q}) \iff \mathsf{Q} \vdash \varphi \iff \mathsf{Q} \cup \{\neg\varphi\} \text{ is inconsistent} \iff \neg\varphi \notin \mathrm{Cons}(\mathsf{Q}).
   $$
   Hence for every $n \in \mathbb{N}$:
   $$
   n \in \ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner \iff n \in \mathrm{Sent}_{\mathcal{L}_A} \text{ and } \mathrm{neg}(n) \notin \ulcorner \mathrm{Cons}(\mathsf{Q}) \urcorner.
   $$
   If $\ulcorner \mathrm{Cons}(\mathsf{Q}) \urcorner$ were recursive, then its complement would be recursive, and composing with the primitive recursive function $\mathrm{neg}$ (and intersecting with the recursive set $\mathrm{Sent}_{\mathcal{L}_A}$) would make $\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$ recursive—contradicting Theorem 15.3.1! Therefore $\ulcorner \mathrm{Cons}(\mathsf{Q}) \urcorner$ is **undecidable**.

   Finally, because $\mathsf{Q}$ is finitely axiomatized by $\mathsf{Q}^*$, Gödel's Completeness Theorem tells us that $\mathsf{Q} \cup \{\varphi\}$ is consistent if and only if the single sentence $\mathsf{Q}^* \land \varphi$ has a model (i.e., is **satisfiable**)! Thus $\varphi \mapsto \mathsf{Q}^* \land \varphi$ reduces $\ulcorner \mathrm{Cons}(\mathsf{Q}) \urcorner$ to the set of satisfiable $\mathcal{L}_A$-sentences, proving that first-order satisfiability is undecidable as well! $\blacksquare$

## 15.3 Exercises

### Problem 15.3.1: Computability Classification of Refutability and Consistency

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{Q}$ be a consistent, effectively axiomatized $\mathcal{L}_A$-theory. Recall $\mathrm{Ref}(T) := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : T \vdash \neg\varphi\}$ and define $\mathrm{Cons}(T) := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : T \cup \{\varphi\} \text{ is consistent}\}$.
> 1. Prove that $\ulcorner \mathrm{Ref}(T) \urcorner$ is recursively enumerable, yet **not** recursive.
> 2. Prove that $\ulcorner \mathrm{Cons}(T) \urcorner$ is co-r.e. (that is, $\mathbb{N} \setminus \ulcorner \mathrm{Cons}(T) \urcorner$ is r.e.), yet **not** recursively enumerable.

### Problem 15.3.2: First-Order Satisfiability Is Not Recursively Enumerable

> [!abstract] Problem Statement
> Let $\mathrm{Sat}_{\mathcal{L}_A} := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : \text{there exists an } \mathcal{L}_A\text{-structure } \mathcal{M} \text{ with } \mathcal{M} \models \varphi\}$ denote the set of satisfiable $\mathcal{L}_A$-sentences.
> 1. Using Gödel's Completeness Theorem (Chapter 2.4) and Church's Theorem (Theorem 15.3.2), prove that $\ulcorner \mathrm{Sat}_{\mathcal{L}_A} \urcorner$ is neither recursive nor recursively enumerable.
> 2. Prove that the complement $\mathbb{N} \setminus \ulcorner \mathrm{Sat}_{\mathcal{L}_A} \urcorner$ **is** recursively enumerable.

### Problem 15.3.3: Decidability of Pure Monadic First-Order Logic

> [!abstract] Problem Statement
> Let $k \ge 1$, and let $\mathcal{L}_k = \{P_1, \dots, P_k\}$ be a purely monadic relational language consisting of $k$ unary predicate symbols, with **no** constants, **no** function symbols, **no** relation symbols of arity $\ge 2$, and **no** equality symbol $=$.
> 1. Prove the **Finite Model Property**: an $\mathcal{L}_k$-sentence $\varphi$ is satisfiable if and only if $\varphi$ has a model of cardinality at most $2^k$.
> 2. Deduce that the set of logically valid $\mathcal{L}_k$-sentences (without equality) is **decidable**.

### Problem 15.3.4: Separating $\mathrm{Thm}(\mathsf{PA})$ from $\mathrm{Th}(\mathfrak{N})$ in the Computability Hierarchy

> [!abstract] Problem Statement
> Consider the two sets $\ulcorner \mathrm{Thm}(\mathsf{PA}) \urcorner$ and $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$.
> 1. Determine—with complete proofs—precisely which of the three classes *recursive*, *r.e.*, and *co-r.e.* each of these two sets belongs to (assuming $\mathfrak{N} \models \mathsf{PA}$).
> 2. Prove that $\ulcorner \mathrm{Thm}(\mathsf{PA}) \urcorner$ is many-one reducible to $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ ($\ulcorner \mathrm{Thm}(\mathsf{PA}) \urcorner \le_m \ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$), whereas $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ is **not** many-one reducible to $\ulcorner \mathrm{Thm}(\mathsf{PA}) \urcorner$.

### Problem 15.3.5: Transferring Essential Undecidability via Recursive Translations

> [!abstract] Problem Statement
> Let $\mathcal{L}_1$ and $\mathcal{L}_2$ be countable first-order languages with effective Gödel numberings, let $T_1$ be a consistent $\mathcal{L}_1$-theory, and let $T_2$ be a consistent $\mathcal{L}_2$-theory. Suppose there exists a recursive function $f : \mathbb{N} \to \mathbb{N}$ mapping sentence codes of $\mathcal{L}_1$ to sentence codes of $\mathcal{L}_2$ (write $f(\varphi)$ for the sentence with code $f(\ulcorner \varphi \urcorner)$) such that for every $\mathcal{L}_1$-sentence $\varphi$:
> $$
> T_1 \vdash \varphi \implies T_2 \vdash f(\varphi), \qquad \text{and} \qquad T_1 \vdash \neg\varphi \implies T_2 \vdash \neg f(\varphi).
> $$
> 1. Prove that if $\ulcorner \mathrm{Thm}(T_1) \urcorner$ and $\ulcorner \mathrm{Ref}(T_1) \urcorner$ are recursively inseparable, then $\ulcorner \mathrm{Thm}(T_2) \urcorner$ and $\ulcorner \mathrm{Ref}(T_2) \urcorner$ are also recursively inseparable, and deduce that $T_2$ is **essentially undecidable**.
> 2. Explain briefly how this result implies that $\mathsf{ZFC}$ (assuming $\mathsf{ZFC}$ is consistent) is essentially undecidable.

### Problem 15.3.6: Many-One Completeness of $\mathrm{Thm}(\mathsf{Q})$ and First-Order Validity

> [!abstract] Problem Statement
> An r.e. set $A \subseteq \mathbb{N}$ is called **many-one r.e.-complete** if for every r.e. set $B \subseteq \mathbb{N}$, there exists a total recursive function $f : \mathbb{N} \to \mathbb{N}$ such that $n \in B \iff f(n) \in A$ for all $n \in \mathbb{N}$ (i.e., $B \le_m A$). Prove that both $\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$ and $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ are many-one r.e.-complete.

---

# 15.4 Hilbert–Bernays–Löb Conditions, Löb's Theorem, and Gödel's Second Incompleteness Theorem

In Gödel's 1931 paper, the First Incompleteness Theorem was already a thunderbolt—yet it was the final section of the paper, barely sketched at first and elaborated in detail by Hilbert and Paul Bernays in 1939, that delivered the coup de grâce to **Hilbert's third and deepest goal**: proving the consistency of formal mathematics from within finitary arithmetic.

Pause and look at the proof of Part (1) of Gödel's First Incompleteness Theorem (Theorem 15.2.1):
> *"If $T$ is consistent, then $T \nvdash G_T$—which means $G_T$ is true!"*

Now ask yourself the most daring question in all of metamathematics: **how complicated was that argument?** It used nothing beyond elementary manipulations of finite symbol sequences and proofs—the exact sort of reasoning that $\mathsf{PA}$ can **formalize inside itself**! If $\mathsf{PA}$ can carry out that proof inside itself, then $\mathsf{PA}$ must prove the implication
$$
\mathrm{Con}(T) \to G_T!
$$
And look what happens the instant $T$ proves $\mathrm{Con}(T) \to G_T$: if $T$ could also prove $\mathrm{Con}(T)$, Modus Ponens would hand $T$ a proof of $G_T$—**contradicting Gödel's First Incompleteness Theorem!** Therefore, **$T$ cannot prove $\mathrm{Con}(T)$!**

Turning that electrifying intuition into a 100% bulletproof theorem was famously distilled by Hilbert, Bernays, and Martin Löb (1955) into **three clean abstract laws**—the **Hilbert–Bernays–Löb (HBL) Derivability Conditions**. Once we verify these three laws for any effectively axiomatized $T \supseteq \mathsf{PA}$, both **Löb's Theorem** and **Gödel's Second Incompleteness Theorem** fall like dominoes in a few unforgettable lines!

## The Hilbert–Bernays–Löb (HBL) Derivability Conditions

Throughout this section, let $T \supseteq \mathsf{PA}$ be an **effectively axiomatized** $\mathcal{L}_A$-theory, and fix our canonical $\Sigma_1$ proof predicate $\mathrm{Proof}_T(p, x)$ from Chapter 14 (defined via prime-power / $\beta$-function sequence coding of $\mathcal{H}_1$-proofs from $T$). To make the logical structure shine with diamond clarity, we use the compact modal-style abbreviations:
$$
\bot :\equiv (0 = S(0)), \qquad \Box \varphi :\equiv \mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner}) \equiv \exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner \varphi \urcorner}), \qquad \mathrm{Con}(T) :\equiv \neg\Box\bot.
$$
Read $\Box\varphi$ aloud as *"$T$ proves $\varphi$"* (or *"$\varphi$ is provable in $T$"*), and read $\mathrm{Con}(T) \equiv \neg\Box\bot$ as *"$T$ does not prove $0 = 1$"* (i.e., *"$T$ is consistent"*). Note carefully that $\Box$ is **not** a new connective added to $\mathcal{L}_A$; for every sentence $\varphi$, $\Box\varphi$ is simply a concrete $\Sigma_1$ sentence of $\mathcal{L}_A$!

> [!theorem] Theorem 15.4.0 (Hilbert–Bernays–Löb Derivability Conditions)
> Let $T \supseteq \mathsf{PA}$ be an effectively axiomatized $\mathcal{L}_A$-theory. For all $\mathcal{L}_A$-sentences $\varphi$ and $\psi$:
> - **(D1) Necessitation (Basic Provability):** If $T \vdash \varphi$, then $T \vdash \Box\varphi$.
> - **(D2) Formalized Modus Ponens (Distribution):** $T \vdash \Box(\varphi \to \psi) \to (\Box\varphi \to \Box\psi)$.
> - **(D3) Formalized $\Sigma_1$-Completeness for Provability (Positive Introspection):** $T \vdash \Box\varphi \to \Box\Box\varphi$.

Why do we now require $T \supseteq \mathsf{PA}$ rather than merely $T \supseteq \mathsf{Q}$? Watch the proofs of (D1), (D2), and (D3) closely—you will see **precisely** where Peano induction enters the stage!

**Proof of (D1):** This is the **Basic Provability Theorem** from Chapter 14 (which already holds for $T \supseteq \mathsf{Q}$!): if $T \vdash \varphi$, there is a genuine finite $T$-proof of $\varphi$ with Gödel number $m \in \mathbb{N}$. By strong representability of $\mathrm{Proof}_T$ in $\mathsf{Q}$, $\mathsf{Q} \vdash \mathrm{Proof}_T(\overline{m}, \overline{\ulcorner \varphi \urcorner})$. Existential generalization gives $\mathsf{Q} \vdash \exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner \varphi \urcorner})$, i.e., $\mathsf{Q} \vdash \Box\varphi$, and hence $T \vdash \Box\varphi$. $\blacksquare$

**Proof of (D2):** Here is where Peano induction first earns its keep! Recall from Chapter 14 how $\mathrm{Proof}_T(p, x)$ is defined inside arithmetic: $p = \langle c_0, \dots, c_{\ell - 1} \rangle$ codes a non-empty sequence of formula Gödel numbers ($\mathrm{Seq}(p) \land \mathrm{lh}(p) > 0$) whose final entry $(p)_{\mathrm{lh}(p)-1}$ equals $x$, such that every entry $(p)_i$ ($i < \mathrm{lh}(p)$) is either a logical axiom of $\mathcal{H}_1$, an axiom of $T$, or obtained from earlier entries $(p)_j$ ($j < i$) by Modus Ponens (MP) or Generalization (Gen).

Reason inside $\mathsf{PA}$ (and hence inside $T \supseteq \mathsf{PA}$), and assume both $\Box(\varphi \to \psi)$ and $\Box\varphi$. Then there exist elements $p_1$ and $p_2$ such that
$$
\mathrm{Proof}_T(p_1, \overline{\ulcorner \varphi \to \psi \urcorner}) \qquad \text{and} \qquad \mathrm{Proof}_T(p_2, \overline{\ulcorner \varphi \urcorner}).
$$
Let $\ell_1 := \mathrm{lh}(p_1) > 0$ and $\ell_2 := \mathrm{lh}(p_2) > 0$. Using the sequence-coding machinery developed via Gödel's $\beta$-function and proved total by induction inside $\mathsf{PA}$ (Chapter 14), we can concatenate $p_1$ and $p_2$ and append one more entry $\overline{\ulcorner \psi \urcorner}$ to form a single coded sequence
$$
p := (p_1 \ast p_2) \ast \langle \overline{\ulcorner \psi \urcorner} \rangle
$$
of length $\mathrm{lh}(p) = \ell_1 + \ell_2 + 1$ satisfying:
1. For all $i < \ell_1$, $(p)_i = (p_1)_i$;
2. For all $i$ with $\ell_1 \le i < \ell_1 + \ell_2$, $(p)_i = (p_2)_{i - \ell_1}$;
3. For the final index $i = \ell_1 + \ell_2$, $(p)_i = \overline{\ulcorner \psi \urcorner}$.

Let us verify inside $\mathsf{PA}$ that $\mathrm{Proof}_T(p, \overline{\ulcorner \psi \urcorner})$ holds! Clearly $\mathrm{Seq}(p)$, $\mathrm{lh}(p) = \ell_1 + \ell_2 + 1 > 0$, and $(p)_{\mathrm{lh}(p) - 1} = \overline{\ulcorner \psi \urcorner}$. Now take any index $i < \ell_1 + \ell_2 + 1$; by basic order properties proved by induction in $\mathsf{PA}$, one of three cases holds:
- **Case 1 ($i < \ell_1$):** Since $\mathrm{Proof}_T(p_1, \overline{\ulcorner \varphi \to \psi \urcorner})$ holds, $(p_1)_i$ is either a logical axiom, a $T$-axiom, or inferred by MP/Gen from earlier entries $(p_1)_j$ ($j < i$). Since $(p)_k = (p_1)_k$ for all $k \le i < \ell_1$, the exact same justification holds for $(p)_i$ in $p$.
- **Case 2 ($\ell_1 \le i < \ell_1 + \ell_2$):** Put $i' := i - \ell_1 < \ell_2$. Since $\mathrm{Proof}_T(p_2, \overline{\ulcorner \varphi \urcorner})$ holds, $(p_2)_{i'}$ is either a logical axiom, a $T$-axiom, or inferred by MP/Gen from earlier entries $(p_2)_{j'}$ with $j' < i'$. Shifting indices by $+\ell_1$ (using monotonicity of addition in $\mathsf{PA}$), those exact entries appear in $p$ at positions $j := \ell_1 + j' < \ell_1 + i' = i$, so $(p)_i = (p_2)_{i'}$ is validly justified in $p$.
- **Case 3 ($i = \ell_1 + \ell_2$):** Consider the two earlier indices $j_1 := \ell_1 - 1 < \ell_1 + \ell_2$ and $j_2 := \ell_1 + \ell_2 - 1 < \ell_1 + \ell_2$. We have
  $$
  (p)_{j_1} = (p_1)_{\ell_1 - 1} = \overline{\ulcorner \varphi \to \psi \urcorner} = \mathrm{imp}(\overline{\ulcorner \varphi \urcorner}, \overline{\ulcorner \psi \urcorner})
  $$
  and
  $$
  (p)_{j_2} = (p_2)_{\ell_2 - 1} = \overline{\ulcorner \varphi \urcorner}.
  $$
  Therefore $(p)_i = \overline{\ulcorner \psi \urcorner}$ follows from $(p)_{j_1}$ and $(p)_{j_2}$ by **Modus Ponens**!

Thus $\mathrm{Proof}_T(p, \overline{\ulcorner \psi \urcorner})$ holds! Existentially generalizing $p$ gives $\exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner \psi \urcorner})$, i.e., $\Box\psi$. Discharging the two assumptions inside $\mathsf{PA}$ yields
$$
\mathsf{PA} \vdash \Box(\varphi \to \psi) \to (\Box\varphi \to \Box\psi),
$$
and hence $T \vdash \Box(\varphi \to \psi) \to (\Box\varphi \to \Box\psi)$. $\blacksquare$

Now let us examine **(D3)**! Notice what (D3) really says: $\Box\varphi$ is a **$\Sigma_1$ sentence**, and (D3) asserts that *if $\Box\varphi$ is true, then $T$ proves $\Box\varphi$*—which is literally **$\Sigma_1$-Completeness formalized inside $\mathsf{PA}$!**

> [!theorem] Theorem 15.4.0b (Formalized $\Sigma_1$-Completeness)
> For every $\Sigma_1$ sentence $\sigma$ of $\mathcal{L}_A$,
> $$
> \mathsf{PA} \vdash \sigma \to \mathrm{Prov}_{\mathsf{Q}}(\overline{\ulcorner \sigma \urcorner}).
> $$
> Consequently, for every effectively axiomatized theory $T \supseteq \mathsf{PA}$ (where $\mathsf{PA} \vdash \forall x \, (\mathrm{Prov}_{\mathsf{Q}}(x) \to \mathrm{Prov}_T(x))$ since every $\mathsf{Q}$-axiom is provable in $\mathsf{PA}$ and hence in $T$),
> $$
> T \vdash \sigma \to \Box\sigma.
> $$

**Proof Structure and Deduction of (D3):** Just as Hilbert and Bernays showed in 1939, proving Formalized $\Sigma_1$-Completeness is a faithful internal replay of our Chapter 12 proof of $\Sigma_1$-Completeness of $\mathsf{Q}$, carried out **inside $\mathsf{PA}$**! Let us trace every single stage of the structural induction so you see *why* it succeeds—and why Peano induction is essential at each step (while transparently acknowledging that writing out every low-level primitive recursive coding lemma in full syntactic detail would fill fifty pages of routine bookkeeping):

1. **Internalizing numerals and term evaluation:** Inside $\mathsf{PA}$, define the primitive recursive numeral-coding function $\mathrm{num}(x) := \ulcorner \overline{x} \urcorner$ by recursion ($\mathrm{num}(0) = \ulcorner 0 \urcorner$ and $\mathrm{num}(S(x)) = \mathrm{succ}(\mathrm{num}(x))$). Using **induction inside $\mathsf{PA}$** together with formalized Modus Ponens (D2) and the axioms (Q1)–(Q9), prove inside $\mathsf{PA}$ that:
   - $\mathsf{PA} \vdash \forall x \forall y \, \bigl(x = y \to \mathrm{Prov}_{\mathsf{Q}}(\mathrm{eq}(\mathrm{num}(x), \mathrm{num}(y)))\bigr)$ and the analogous implications for $x \neq y$, $x < y$, and $\neg(x < y)$;
   - $\mathsf{PA} \vdash \forall x \forall y \, \mathrm{Prov}_{\mathsf{Q}}\bigl(\mathrm{eq}(\mathrm{add}(\mathrm{num}(x), \mathrm{num}(y)), \mathrm{num}(x + y))\bigr)$, where the base case $y = 0$ invokes axiom (Q4) and the inductive step $y \mapsto S(y)$ invokes axiom (Q5) and (D2);
   - $\mathsf{PA} \vdash \forall x \forall y \, \mathrm{Prov}_{\mathsf{Q}}\bigl(\mathrm{eq}(\mathrm{mul}(\mathrm{num}(x), \mathrm{num}(y)), \mathrm{num}(x \cdot y))\bigr)$, where the base case $y = 0$ invokes (Q6) and the inductive step invokes (Q7) and (D2).

   By an external (meta-)induction on the syntactic complexity of any $\mathcal{L}_A$-term $t(x_1, \dots, x_k)$, it follows that $\mathsf{PA}$ proves that $\mathsf{Q}$ computes the correct numeral value of $t(\overline{x_1}, \dots, \overline{x_k})$ uniformly for all $x_1, \dots, x_k$.
2. **Formalized $\Delta_0$-Completeness:** Write $\ulcorner \theta(\dot{x}_1, \dots, \dot{x}_k) \urcorner$ for the primitive recursive term in $\mathsf{PA}$ denoting the Gödel number obtained by substituting $\mathrm{num}(x_i)$ for $x_i$ in $\theta$. By meta-induction on the syntactic complexity of $\Delta_0$ formulas $\delta(\vec{x})$, prove simultaneously:
   $$
   \mathsf{PA} \vdash \forall \vec{x} \, \bigl(\delta(\vec{x}) \to \mathrm{Prov}_{\mathsf{Q}}(\ulcorner \delta(\dot{\vec{x}}) \urcorner)\bigr) \quad \text{and} \quad \mathsf{PA} \vdash \forall \vec{x} \, \bigl(\neg\delta(\vec{x}) \to \mathrm{Prov}_{\mathsf{Q}}(\ulcorner \neg\delta(\dot{\vec{x}}) \urcorner)\bigr).
   $$
   - *Atomic formulas* follow directly from Step 1.
   - *Propositional connectives* ($\neg, \to$) follow by applying formalized tautologies of $\mathcal{H}_1$ and (D2).
   - *Bounded quantifiers* ($\forall w < t(\vec{x}) \, \gamma(w, \vec{x})$): here we use **induction inside $\mathsf{PA}$ on the bound $b = t(\vec{x})$**! The base case $b = 0$ uses axiom (Q8) ($\forall w \, \neg(w < 0)$), and the inductive step $b \mapsto S(b)$ uses axiom (Q9) ($w < S(b) \leftrightarrow w < b \lor w = b$) together with (D2) to extend a $\mathsf{Q}$-proof of $\forall w < \overline{b} \, \gamma$ and a $\mathsf{Q}$-proof of $\gamma(\overline{b})$ into a $\mathsf{Q}$-proof of $\forall w < \overline{S(b)} \, \gamma$!
3. **Formalized Existential Generalization ($\Sigma_1$ step):** Let $\sigma \equiv \exists x_1 \dots \exists x_k \, \delta(x_1, \dots, x_k)$ with $\delta \in \Delta_0$. Reason inside $\mathsf{PA}$: assume $\sigma$, and pick witnesses $x_1, \dots, x_k$ with $\delta(x_1, \dots, x_k)$. By Step 2, $\mathrm{Prov}_{\mathsf{Q}}(\ulcorner \delta(\dot{x}_1, \dots, \dot{x}_k) \urcorner)$. Since $\mathsf{Q}$ proves the first-order logical validity $\delta(\overline{x_1}, \dots, \overline{x_k}) \to \exists v_1 \dots \exists v_k \, \delta(v_1, \dots, v_k)$ (formalizable uniformly in $x_1, \dots, x_k$ via axiom (Q1-logic) and contraposition), formalized Modus Ponens (D2) yields $\mathrm{Prov}_{\mathsf{Q}}(\overline{\ulcorner \sigma \urcorner})$!
4. **Immediate Deduction of (D3):** For any $\mathcal{L}_A$-sentence $\varphi$, the sentence $\Box\varphi \equiv \exists p \, \mathrm{Proof}_T(p, \overline{\ulcorner \varphi \urcorner})$ is a **$\Sigma_1$ sentence** (since $\mathrm{Proof}_T$ is $\Sigma_1$). Applying Formalized $\Sigma_1$-Completeness directly to $\sigma :\equiv \Box\varphi$ yields
   $$
   T \vdash \Box\varphi \to \Box\Box\varphi,
   $$
   which is precisely **(D3)**! $\blacksquare$

## Löb's Theorem and Henkin's Problem (1955)

Now watch what happens when you combine the **Diagonal Lemma** with just the three laws **(D1), (D2), (D3)**—never peeking inside Gödel numbers or $\beta$-functions again!

In 1952, Leon Henkin posed a delightful riddle: Gödel built a sentence $G$ saying *"I am not provable"* ($G \leftrightarrow \neg\Box G$), and $G$ turned out to be true yet unprovable. What about the **Henkin sentence** $H$ saying **"I *am* provable"** ($H \leftrightarrow \Box H$)? Is $H$ true and provable, or false and unprovable, or independent?

Think about why Henkin's puzzle is genuinely sneaky! Look at both options:
- If $H$ is true and provable, everything is completely consistent ("I am provable"—and indeed it is!).
- If $H$ is false and unprovable, everything *also* seems completely consistent ("I am provable"—and it's lying!).

So mere semantic reflection in $\mathfrak{N}$ cannot tell us which way $H$ falls! In 1955, Martin Löb stunned the logic community by proving a sweeping generalization—**Löb's Theorem**—that not only solves Henkin's Problem decisively ($H$ is ALWAYS **provable**!) but simultaneously gives a three-line proof of Gödel's Second Incompleteness Theorem!

> [!theorem] Theorem 15.4.1 (Löb's Theorem — 1955)
> Let $T \supseteq \mathsf{PA}$ be an effectively axiomatized $\mathcal{L}_A$-theory, and let $\varphi$ be any $\mathcal{L}_A$-sentence.
> $$
> \text{If } T \vdash \Box\varphi \to \varphi, \qquad \text{then } T \vdash \varphi.
> $$

**Proof:** Assume $T \vdash \Box\varphi \to \varphi$. Consider the single-variable $\mathcal{L}_A$-formula $\mathrm{Prov}_T(y) \to \varphi$ (where $y$ is distinct from all bound variables in $\varphi$; remember $\varphi$ is a sentence, so $y$ does not occur free in $\varphi$). Apply the **Diagonal Lemma** (Theorem 15.1.1) to $\mathrm{Prov}_T(y) \to \varphi$ to obtain an $\mathcal{L}_A$-sentence $\psi$ such that $\mathsf{Q} \vdash \psi \leftrightarrow (\mathrm{Prov}_T(\overline{\ulcorner \psi \urcorner}) \to \varphi)$, and hence (since $T \supseteq \mathsf{PA} \supseteq \mathsf{Q}$):
$$
T \vdash \psi \leftrightarrow (\Box\psi \to \varphi). \tag{1}
$$
Now watch the twelve-step symphony unfold using ONLY (D1), (D2), (D3), and propositional logic:

1. From (1), extract the left-to-right implication:
   $$
   T \vdash \psi \to (\Box\psi \to \varphi). \tag{2}
   $$
2. Apply **(D1)** to (2):
   $$
   T \vdash \Box\bigl(\psi \to (\Box\psi \to \varphi)\bigr). \tag{3}
   $$
3. Apply **(D2)** to (3) (and Modus Ponens):
   $$
   T \vdash \Box\psi \to \Box(\Box\psi \to \varphi). \tag{4}
   $$
4. By **(D2)** applied to the implication $\Box\psi \to \varphi$:
   $$
   T \vdash \Box(\Box\psi \to \varphi) \to (\Box\Box\psi \to \Box\varphi). \tag{5}
   $$
5. Chain (4) and (5) by propositional logic:
   $$
   T \vdash \Box\psi \to (\Box\Box\psi \to \Box\varphi). \tag{6}
   $$
6. Invoke **(D3)** for $\psi$:
   $$
   T \vdash \Box\psi \to \Box\Box\psi. \tag{7}
   $$
7. Combine (6) and (7) using the propositional axiom (L2) ($(A \to (B \to C)) \to ((A \to B) \to (A \to C))$):
   $$
   T \vdash \Box\psi \to \Box\varphi. \tag{8}
   $$
8. Now combine (8) with our hypothesis $T \vdash \Box\varphi \to \varphi$ by propositional logic:
   $$
   T \vdash \Box\psi \to \varphi. \tag{9}
   $$
9. From the right-to-left direction of (1), $T \vdash (\Box\psi \to \varphi) \to \psi$; combining with (9) by Modus Ponens yields:
   $$
   T \vdash \psi. \tag{10}
   $$
10. Apply **(D1)** to (10):
    $$
    T \vdash \Box\psi. \tag{11}
    $$
11. Finally, apply Modus Ponens to (9) and (11):
    $$
    T \vdash \varphi! \tag{12}
    $$
$\blacksquare$

Stop and take a deep breath! Look at what Löb's Theorem says conceptually: a formal theory $T \supseteq \mathsf{PA}$ can **never** prove its own **soundness** for a sentence $\varphi$ ("if I prove $\varphi$, then $\varphi$ is true", i.e., $\Box\varphi \to \varphi$) *unless $T$ already proves $\varphi$ outright*! In other words, $\mathsf{PA}$ is completely incapable of certifying its own reliability on any sentence it has not already proved!

Two stunning corollaries drop straight out of the proof we just wrote!

> [!theorem] Corollary 15.4.2 (Solution to Henkin's Problem)
> Let $T \supseteq \mathsf{PA}$ be effectively axiomatized, and let $H$ be any **Henkin sentence** satisfying $T \vdash H \leftrightarrow \Box H$. Then $T \vdash H$!

**Proof:** Since $T \vdash H \leftrightarrow \Box H$, we have in particular $T \vdash \Box H \to H$. By Löb's Theorem (Theorem 15.4.1), $T \vdash H$. $\blacksquare$

Even better, notice that steps (1)–(8) of our proof of Löb's Theorem **never once used the hypothesis $T \vdash \Box\varphi \to \varphi$!** That means we can internalize steps (9)–(12) inside $\Box$ in just five extra lines to obtain **Formalized Löb's Theorem**—showing that $T$ actually *proves Löb's Theorem inside itself!*

> [!theorem] Corollary 15.4.3 (Formalized Löb's Theorem)
> Let $T \supseteq \mathsf{PA}$ be effectively axiomatized. Then for every $\mathcal{L}_A$-sentence $\varphi$,
> $$
> T \vdash \Box(\Box\varphi \to \varphi) \to \Box\varphi.
> $$

**Proof:** Take the exact same fixed-point sentence $\psi$ with $T \vdash \psi \leftrightarrow (\Box\psi \to \varphi)$ from the proof of Theorem 15.4.1. Steps (1)–(8) of that proof did not use any assumption on $\varphi$, so unconditionally we have:
$$
T \vdash \Box\psi \to \Box\varphi. \tag{A}
$$
Now derive the formalized implication in four crisp steps:
1. By propositional logic, $(\Box\psi \to \Box\varphi) \to \bigl((\Box\varphi \to \varphi) \to (\Box\psi \to \varphi)\bigr)$ is a tautology. Combining with (A) gives $T \vdash (\Box\varphi \to \varphi) \to (\Box\psi \to \varphi)$.
2. Applying **(D1)** and **(D2)** yields:
   $$
   T \vdash \Box(\Box\varphi \to \varphi) \to \Box(\Box\psi \to \varphi). \tag{B}
   $$
3. On the other hand, from $T \vdash (\Box\psi \to \varphi) \to \psi$, applying **(D1)** and **(D2)** gives:
   $$
   T \vdash \Box(\Box\psi \to \varphi) \to \Box\psi. \tag{C}
   $$
4. Chaining (B), (C), and (A) by propositional logic immediately gives:
   $$
   T \vdash \Box(\Box\varphi \to \varphi) \to \Box\varphi!
   $$
$\blacksquare$

## Gödel's Second Incompleteness Theorem (1931)

Everything is now aligned for the summit of the chapter. We will prove **Gödel's Second Incompleteness Theorem** in **two** completely rigorous ways: first as a breathtaking three-line knockout from Löb's Theorem, and second by formalizing Gödel's First Incompleteness Theorem inside $T$—which simultaneously reveals the extraordinary equivalence $T \vdash G_T \leftrightarrow \mathrm{Con}(T)$!

> [!theorem] Theorem 15.4.4 (Gödel's Second Incompleteness Theorem — 1931)
> Let $T \supseteq \mathsf{PA}$ be an effectively axiomatized and **consistent** $\mathcal{L}_A$-theory. Then
> $$
> T \nvdash \mathrm{Con}(T).
> $$
> Moreover, if $G_T$ is any Gödel sentence for $T$ ($T \vdash G_T \leftrightarrow \neg\Box G_T$), then
> $$
> T \vdash G_T \leftrightarrow \mathrm{Con}(T).
> $$

**Proof 1 (Three-Line Knockout from Löb's Theorem):** First recall that $\bot \equiv (0 = S(0))$ is provably false in $\mathsf{Q}$: by axiom **(Q1)** ($\forall x \, (S(x) \neq 0)$), instantiating $x = 0$ gives $S(0) \neq 0$, and symmetry of equality (E2) gives $\mathsf{Q} \vdash \neg\bot$, hence $T \vdash \neg\bot$. Therefore, inside $T$,
$$
T \vdash \mathrm{Con}(T) \leftrightarrow (\Box\bot \to \bot)
$$
(indeed, $\neg\Box\bot \to (\Box\bot \to \bot)$ is a propositional tautology, and $(\Box\bot \to \bot) \to \neg\Box\bot$ follows from $\neg\bot$ by contraposition).

Now suppose toward a contradiction that $T \vdash \mathrm{Con}(T)$. Then $T \vdash \Box\bot \to \bot$. Applying **Löb's Theorem** (Theorem 15.4.1) with $\varphi :\equiv \bot$ immediately gives
$$
T \vdash \bot,
$$
contradicting the consistency of $T$! Therefore $T \nvdash \mathrm{Con}(T)$. $\blacksquare$

**Proof 2 (Formalizing the First Incompleteness Theorem: Proving $T \vdash G_T \leftrightarrow \mathrm{Con}(T)$):** Let $G_T$ be any sentence such that $T \vdash G_T \leftrightarrow \neg\Box G_T$. We prove both directions of $T \vdash G_T \leftrightarrow \mathrm{Con}(T)$ directly from (D1)–(D3):

- **Direction 1 ($T \vdash \mathrm{Con}(T) \to G_T$, formalizing Part (1) of Theorem 15.2.1):**
  1. From $T \vdash G_T \to \neg\Box G_T$, propositional logic ($\neg A \to (A \to B)$) gives $T \vdash G_T \to (\Box G_T \to \bot)$.
  2. Applying **(D1)** and **(D2)** once gives $T \vdash \Box G_T \to \Box(\Box G_T \to \bot)$; applying **(D2)** again gives $T \vdash \Box G_T \to (\Box\Box G_T \to \Box\bot)$.
  3. By **(D3)**, $T \vdash \Box G_T \to \Box\Box G_T$.
  4. Combining steps 2 and 3 via (L2) gives $T \vdash \Box G_T \to \Box\bot$.
  5. Contraposing gives $T \vdash \neg\Box\bot \to \neg\Box G_T$, i.e., $T \vdash \mathrm{Con}(T) \to \neg\Box G_T$.
  6. Since $T \vdash \neg\Box G_T \to G_T$, we conclude $T \vdash \mathrm{Con}(T) \to G_T$.

- **Direction 2 ($T \vdash G_T \to \mathrm{Con}(T)$):**
  1. Since $T \vdash \neg\bot$ (from (Q1)), propositional logic ($\neg\bot \to (\bot \to G_T)$) gives $T \vdash \bot \to G_T$.
  2. Applying **(D1)** and **(D2)** yields $T \vdash \Box\bot \to \Box G_T$.
  3. Contraposing gives $T \vdash \neg\Box G_T \to \neg\Box\bot$, i.e., $T \vdash \neg\Box G_T \to \mathrm{Con}(T)$.
  4. Since $T \vdash G_T \to \neg\Box G_T$, we conclude $T \vdash G_T \to \mathrm{Con}(T)$.

Combining both directions establishes $T \vdash G_T \leftrightarrow \mathrm{Con}(T)$! Now, because $T$ is consistent and effectively axiomatized (and $T \supseteq \mathsf{PA} \supseteq \mathsf{Q}$), Gödel's First Incompleteness Theorem (Theorem 15.2.1(1)) guarantees $T \nvdash G_T$. Since $T \vdash G_T \leftrightarrow \mathrm{Con}(T)$, it follows immediately that $T \nvdash \mathrm{Con}(T)$! $\blacksquare$

> [!figure] Figure Placeholder: Figure 15.4 - Two Proofs of Gödel's Second Incompleteness Theorem
> *One path applies Löb's theorem to $\Box\bot \to \bot$. The other uses the derivability conditions to prove $T \vdash G_T \leftrightarrow \mathrm{Con}(T)$ and then invokes the first incompleteness theorem. Both paths give $T \nvdash \mathrm{Con}(T)$ for a consistent, effectively axiomatized extension of $\mathsf{PA}$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch15 - Godel's Incompleteness Theorems/fig_15_4_second_incompleteness/fig_15_4_second_incompleteness.webp`

## Profound Consequences and a Crucial Warning

Take a moment to absorb the staggering fallout of Theorem 15.4.4.

1. **The Fate of Hilbert's Program:** Hilbert hoped to prove the consistency of strong mathematical theories (like $\mathsf{PA}$, analysis, or $\mathsf{ZFC}$) using *finitary* methods—methods strictly weaker than $\mathsf{PA}$. Theorem 15.4.4 proves that even **all of $\mathsf{PA}$** is not strong enough to prove $\mathrm{Con}(\mathsf{PA})$! To prove $\mathrm{Con}(T)$, you must step **outside** $T$ into a strictly stronger system (such as $\mathsf{ZFC}$ or transfinite induction up to $\varepsilon_0$, as we shall explore in Section 15.5).
2. **A Consistent Theory That Asserts Its Own Inconsistency!** Assuming $\mathsf{PA}$ is consistent, Theorem 15.4.4 tells us $\mathsf{PA} \nvdash \mathrm{Con}(\mathsf{PA})$. Therefore, the theory
   $$
   T' := \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})
   $$
   is **consistent** and effectively axiomatized! Yet $T'$ explicitly asserts $\exists p \, \mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner 0 = S(0) \urcorner})$—while still proving $\neg\mathrm{Proof}_{\mathsf{PA}}(\overline{n}, \overline{\ulcorner 0 = S(0) \urcorner})$ for every single standard natural number $n \in \mathbb{N}$! Thus $T'$ is a dramatic, natural example of a **consistent yet $\omega$-inconsistent** theory—confirming that our hierarchy in Section 15.2 is strictly separated! (Even more bizarrely, as you will verify in Problem 15.4.4, $T'$ proves $\neg\mathrm{Con}(T')$—it is a consistent theory that proves its own inconsistency!)
3. **The Infinite Consistency Hierarchy:** Assuming $\mathsf{PA}$ is sound ($\mathfrak{N} \models \mathsf{PA}$), we know $\mathfrak{N} \models \mathrm{Con}(\mathsf{PA})$, so adding $\mathrm{Con}(\mathsf{PA})$ as a new axiom produces a strictly stronger **sound**, effectively axiomatized theory $T_1 := \mathsf{PA} + \mathrm{Con}(\mathsf{PA})$. Since $T_1$ is still consistent (indeed sound!) and effectively axiomatized, Theorem 15.4.4 strikes again: $T_1 \nvdash \mathrm{Con}(T_1)$! Repeating forever generates an endless, strictly ascending ladder of consistency strength:
   $$
   \mathsf{PA} \subsetneq \mathsf{PA} + \mathrm{Con}(\mathsf{PA}) \subsetneq \mathsf{PA} + \mathrm{Con}(\mathsf{PA}) + \mathrm{Con}\bigl(\mathsf{PA} + \mathrm{Con}(\mathsf{PA})\bigr) \subsetneq \dots
   $$
   (Be careful! We needed **soundness**—or at least $\Sigma_1$-soundness—to ensure that $T + \mathrm{Con}(T)$ remains consistent! As Problem 15.4.6 shows, for an $\omega$-inconsistent consistent theory like $T' = \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$, adding $\mathrm{Con}(T')$ actually makes it *inconsistent*!)

> [!warning] Intensionality and Feferman's Caution: Not Every "Consistency Formula" Fails to Be Provable!
> Gödel's Second Incompleteness Theorem is **intensional**: it depends critically on choosing a *canonical* provability predicate $\mathrm{Prov}_T(x)$ satisfying the HBL conditions (D1)–(D3)! What happens if you rig a non-standard provability predicate?
> - **Rosser's Provability Predicate:** Consider $\mathrm{Con}^R(T) :\equiv \neg\mathrm{Prov}_T^R(\overline{\ulcorner \bot \urcorner})$, asserting *"there is no Rosser proof of $0 = 1$."* Look at what $\mathrm{Prov}_T^R(\overline{\ulcorner \bot \urcorner})$ says: *"there is a proof $p$ of $\bot$ with no smaller proof $q < p$ of $\neg\bot$."* Because $\mathsf{PA}$ already has a tiny concrete proof $n_0$ of $\neg\bot$ (from (Q1)!), $\mathsf{PA}$ can trivially check every $p \le \overline{n_0}$ to see none proves $\bot$, and for every $p > \overline{n_0}$, $n_0$ is a smaller proof of $\neg\bot$! Thus **$\mathsf{PA} \vdash \mathrm{Con}^R(\mathsf{PA})$**! Why doesn't this contradict Gödel's Second Incompleteness Theorem? Because $\mathrm{Prov}_T^R$ fails the HBL conditions (specifically (D2) and (D3))!
> - **Feferman's Trick (1960):** Solomon Feferman constructed an even subtler non-canonical formula $\mathrm{Ax}^*_{\mathsf{PA}}(x)$ that defines the exact same set of $\mathsf{PA}$-axioms in $\mathfrak{N}$ (saying "$x$ is an axiom of $\mathsf{PA}$ and the first $x$ axioms of $\mathsf{PA}$ are consistent"), for which the resulting consistency sentence $\mathrm{Con}^*(\mathsf{PA})$ IS provable in $\mathsf{PA}$!
>
> The moral is vital: Gödel's Second Theorem applies specifically to natural, canonical presentations of $T$ whose provability predicate satisfies the HBL derivability conditions (D1)–(D3).

## Worked Examples

> [!example] Example: Duality Between the Gödel Sentence and the Henkin Sentence
> Compare the Gödel sentence $G$ ($T \vdash G \leftrightarrow \neg\Box G$, "I am unprovable") with the Henkin sentence $H$ ($T \vdash H \leftrightarrow \Box H$, "I am provable") inside a consistent, effectively axiomatized theory $T \supseteq \mathsf{PA}$.
> 1. Show explicitly how the proof of Löb's Theorem constructs an auxiliary sentence $\psi$ to prove $T \vdash H$ directly (without quoting Theorem 15.4.1 as a black box!).
> 2. Explain why $H$ is provable in $T$ (hence true in $\mathfrak{N}$ if $T$ is sound), whereas $G$ is unprovable in $T$ yet true in $\mathfrak{N}$—and compare the exact status of $G$ and $H$ in the non-standard theory $T' := \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$.

**Solution:**
1. **Direct proof that $T \vdash H$:** We are given $T \vdash H \leftrightarrow \Box H$, so in particular $T \vdash \Box H \to H$. Apply the Diagonal Lemma to $\mathrm{Prov}_T(y) \to H$ to obtain $\psi$ such that
   $$
   T \vdash \psi \leftrightarrow (\Box\psi \to H).
   $$
   Notice what $\psi$ says: *"If I am provable, then $H$ holds."* Now trace the deduction inside $T$:
   - From $T \vdash \psi \to (\Box\psi \to H)$, applying (D1) and (D2) twice gives $T \vdash \Box\psi \to (\Box\Box\psi \to \Box H)$.
   - By (D3), $T \vdash \Box\psi \to \Box\Box\psi$, so propositional logic gives $T \vdash \Box\psi \to \Box H$.
   - Combining with $T \vdash \Box H \to H$ gives $T \vdash \Box\psi \to H$.
   - Since $T \vdash (\Box\psi \to H) \to \psi$, we obtain $T \vdash \psi$!
   - By (D1), $T \vdash \Box\psi$.
   - Finally, Modus Ponens on $T \vdash \Box\psi \to H$ and $T \vdash \Box\psi$ gives $T \vdash H$!
2. **Contrasting $G$ and $H$ in $T$ vs. $T' = \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$:**
   - In any consistent effectively axiomatized $T \supseteq \mathsf{PA}$:
     - $H$ is **provable** ($T \vdash H$), and hence true in $\mathfrak{N}$ whenever $T$ is sound (indeed, because $\mathsf{PA} \vdash H$, $H$ is true in *every* model of $\mathsf{PA}$, standard or non-standard!).
     - $G$ is **unprovable** ($T \nvdash G$), yet **true in $\mathfrak{N}$**! Moreover, by Theorem 15.4.4, $T \vdash G \leftrightarrow \mathrm{Con}(T)$.
   - Now look at $T' := \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$ (assuming $\mathsf{PA}$ is consistent):
     - Since $\mathsf{PA} \vdash H_{\mathsf{PA}}$ and $T' \supseteq \mathsf{PA}$, we still have $T' \vdash H_{\mathsf{PA}}$ (and of course $T' \vdash H_{T'}$ as well!).
     - Meanwhile, since $\mathsf{PA} \vdash G_{\mathsf{PA}} \leftrightarrow \mathrm{Con}(\mathsf{PA})$ and $T' \vdash \neg\mathrm{Con}(\mathsf{PA})$, we have **$T' \vdash \neg G_{\mathsf{PA}}$**! Even more remarkably, $T' \vdash \neg\mathrm{Con}(T')$ (Problem 15.4.4), and since $T' \vdash G_{T'} \leftrightarrow \mathrm{Con}(T')$, we even have **$T' \vdash \neg G_{T'}$**! Thus $G_{T'}$ is *refuted* in $T'$ (while $H_{T'}$ is *proved* in $T'$). $\blacksquare$

> [!example] Example: $\mathsf{PA}$ Proves Gödel's Second Incompleteness Theorem Inside Itself!
> Let $T \supseteq \mathsf{PA}$ be effectively axiomatized. Using ONLY the HBL conditions (D1)–(D3), prove that
> $$
> T \vdash \mathrm{Con}(T) \to \neg\Box\mathrm{Con}(T).
> $$
> Unpack what this remarkable theorem means: why does it say that $T$ itself proves Gödel's Second Incompleteness Theorem?

**Solution:** Look at the sentence $\mathrm{Con}(T) \to \neg\Box\mathrm{Con}(T)$: translated back into English, it reads literally:
> *"If $T$ is consistent, then $T$ does not prove $\mathrm{Con}(T)$!"*

That is word-for-word the statement of **Gödel's Second Incompleteness Theorem**, formalized inside $T$ itself! Let us derive it in **two** short, completely rigorous ways from (D1)–(D3):

- **Method 1 (Via Formalized Löb's Theorem, Corollary 15.4.3):**
  1. Instantiate Corollary 15.4.3 at $\varphi :\equiv \bot$:
     $$
     T \vdash \Box(\Box\bot \to \bot) \to \Box\bot.
     $$
  2. As verified in Proof 1 of Theorem 15.4.4 (using $\mathsf{Q} \vdash \neg\bot$ from (Q1)), $T \vdash \mathrm{Con}(T) \to (\Box\bot \to \bot)$.
  3. Applying **(D1)** and **(D2)** gives $T \vdash \Box\mathrm{Con}(T) \to \Box(\Box\bot \to \bot)$.
  4. Chaining steps 3 and 1 yields $T \vdash \Box\mathrm{Con}(T) \to \Box\bot$.
  5. Contraposing gives $T \vdash \neg\Box\bot \to \neg\Box\mathrm{Con}(T)$, which is precisely
     $$
     T \vdash \mathrm{Con}(T) \to \neg\Box\mathrm{Con}(T)!
     $$

- **Method 2 (Directly from Proof 2 of Theorem 15.4.4):**
  1. By Theorem 15.4.4, $T \vdash \mathrm{Con}(T) \to G_T$, so by (D1) and (D2), $T \vdash \Box\mathrm{Con}(T) \to \Box G_T$.
  2. In Step 4 of Proof 2 of Theorem 15.4.4, we already proved $T \vdash \Box G_T \to \Box\bot$.
  3. Chaining these gives $T \vdash \Box\mathrm{Con}(T) \to \Box\bot$, and contraposing yields $T \vdash \mathrm{Con}(T) \to \neg\Box\mathrm{Con}(T)$!

Notice the breathtaking irony: $\mathsf{PA}$ is strong enough to prove the *metatheorem* *"If I am consistent, then I cannot prove my own consistency"*—and yet, for that very reason, $\mathsf{PA}$ can never detach the consequent to prove $\neg\Box\mathrm{Con}(\mathsf{PA})$ unconditionally unless $\mathsf{PA}$ is actually inconsistent! $\blacksquare$

## 15.4 Exercises

### Problem 15.4.1: Basic Modal Laws of Provability

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{PA}$ be an effectively axiomatized $\mathcal{L}_A$-theory. Using **only** the Hilbert–Bernays–Löb derivability conditions (D1)–(D3), propositional logic, and $T \vdash \neg\bot$, prove that for all $\mathcal{L}_A$-sentences $\varphi$ and $\psi$:
> 1. If $T \vdash \varphi \to \psi$, then $T \vdash \Box\varphi \to \Box\psi$;
> 2. $T \vdash \Box(\varphi \land \psi) \leftrightarrow (\Box\varphi \land \Box\psi)$;
> 3. $T \vdash (\Box\varphi \lor \Box\psi) \to \Box(\varphi \lor \psi)$—and prove that when $T$ is sound, the converse $T \vdash \Box(\varphi \lor \psi) \to (\Box\varphi \lor \Box\psi)$ fails for suitable sentences $\varphi, \psi$;
> 4. $T \vdash \Box\neg\varphi \to (\Box\varphi \to \Box\bot)$, and hence $T \vdash \mathrm{Con}(T) \to \neg(\Box\varphi \land \Box\neg\varphi)$.

### Problem 15.4.2: Gödel's Second Incompleteness Theorem Implies Löb's Theorem

> [!abstract] Problem Statement
> In Section 15.4, we deduced Gödel's Second Incompleteness Theorem from Löb's Theorem. Prove the converse—showing that the two theorems are equivalent! Specifically, let $T \supseteq \mathsf{PA}$ be effectively axiomatized, and assume:
> - **Gödel's Second Incompleteness Theorem** holds for every consistent, effectively axiomatized extension $T' \supseteq \mathsf{PA}$; and
> - **Formalized Deduction Theorem:** for every sentence $\varphi$, $T' := T \cup \{\neg\varphi\}$ is effectively axiomatized and satisfies $T \vdash \Box_{T'}\bot \to \Box_T \varphi$ (hence $T \vdash \neg\Box_T \varphi \to \mathrm{Con}(T')$).
>
> Deduce **Löb's Theorem**: for every $\mathcal{L}_A$-sentence $\varphi$, if $T \vdash \Box_T \varphi \to \varphi$, then $T \vdash \varphi$.

### Problem 15.4.3: Iterated Löb's Theorem and Formalized Henkin's Theorem

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{PA}$ be an effectively axiomatized $\mathcal{L}_A$-theory. Define $\Box^0 \varphi :\equiv \varphi$ and $\Box^{n+1} \varphi :\equiv \Box(\Box^n \varphi)$ for all $n \in \mathbb{N}$.
> 1. Using Corollary 15.4.3 (Formalized Löb's Theorem) and (D1)–(D3), prove by induction on $n \ge 1$ that for every $\mathcal{L}_A$-sentence $\varphi$,
>    $$
>    T \vdash \Box(\Box^n \varphi \to \varphi) \to \Box\varphi.
>    $$
>    Deduce that if $T \vdash \Box^n \varphi \to \varphi$ for some $n \ge 1$, then $T \vdash \varphi$.
> 2. Prove the **Formalized Henkin Theorem**: for every $\mathcal{L}_A$-sentence $\varphi$,
>    $$
>    T \vdash \Box(\varphi \leftrightarrow \Box\varphi) \to \Box\varphi.
>    $$

### Problem 15.4.4: Independence of $\mathrm{Con}(T)$ and Theories That Prove Their Own Inconsistency

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{PA}$ be an effectively axiomatized $\mathcal{L}_A$-theory.
> 1. Prove that if $T$ is **$\Sigma_1$-sound**, then $T \nvdash \neg\mathrm{Con}(T)$, and hence $\mathrm{Con}(T)$ is independent of $T$.
> 2. Assume $\mathsf{PA}$ is consistent, and define $T' := \mathsf{PA} \cup \{\neg\mathrm{Con}(\mathsf{PA})\}$. Prove that $T'$ is consistent and effectively axiomatized, yet $T' \vdash \neg\mathrm{Con}(T')$ (so $T'$ is a consistent theory that **proves its own inconsistency**!).

### Problem 15.4.5: Uniqueness of Gödel and Henkin Sentences vs. Rosser Sentences

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{PA}$ be a consistent, effectively axiomatized $\mathcal{L}_A$-theory.
> 1. Prove that any two Gödel sentences $G_1, G_2$ for $T$ (satisfying $T \vdash G_i \leftrightarrow \neg\Box G_i$ for $i = 1, 2$) are provably equivalent in $T$: $T \vdash G_1 \leftrightarrow G_2$.
> 2. Prove that any two Henkin sentences $H_1, H_2$ for $T$ (satisfying $T \vdash H_i \leftrightarrow \Box H_i$ for $i = 1, 2$) are provably equivalent in $T$: $T \vdash H_1 \leftrightarrow H_2$.
> 3. Assuming that $\mathrm{Prov}_T^R(\overline{\ulcorner R_T \urcorner})$ is equivalent in $T$ to a $\Sigma_1$ sentence (so that Formalized $\Sigma_1$-Completeness applies to it), prove using Theorem 15.4.0b and (D1)–(D2) that for any Rosser sentence $R_T$ of $T$,
>    $$
>    T \vdash \mathrm{Con}(T) \to R_T \qquad \text{(and hence } T \vdash G_T \to R_T \text{)}.
>    $$

### Problem 15.4.6: The Consistency Hierarchy and the Need for Soundness

> [!abstract] Problem Statement
> Let $T \supseteq \mathsf{PA}$ be an effectively axiomatized $\mathcal{L}_A$-theory.
> 1. Prove that if $T$ is **sound** (or merely $\Sigma_1$-sound), then $T_1 := T \cup \{\mathrm{Con}(T)\}$ is consistent and effectively axiomatized, and satisfies
>    $$
>    T_1 \nvdash \mathrm{Con}(T_1).
>    $$
> 2. Using Problem 15.4.4(2), show by an explicit counterexample (assuming $\mathsf{PA}$ is consistent) that the conclusion of part (1) can **fail** if the soundness hypothesis on $T$ is weakened to mere consistency!

---

# 15.5 Epilogue: Completeness vs. Incompleteness and the Architecture of Mathematics

We have now climbed all the way to the summit of our fifteen-chapter journey. Standing at the top, let us look back across the entire mountain range we have crossed—from propositional truth tables and Hilbert's calculus $\mathcal{H}_1$ in Chapters 1–2, through Zermelo–Fraenkel set theory, von Neumann's $\omega$, Cantor's diagonalization, and the transfinite ordinal $\varepsilon_0$ in Chapters 3–7, to formal arithmetic, computability, arithmetization, and Gödel's Theorems in Chapters 12–15. Four grand threads remain to be woven together so that the whole architecture of mathematics locks into crystal focus.

## Reconciling Gödel's Completeness and Incompleteness Theorems

Every student who studies both Chapter 2 and Chapter 15 faces the same famous, irresistible question:

> *"Wait a minute! In Chapter 2.4 we proved **Gödel's Completeness Theorem**, and in Chapter 15.2 we proved **Gödel's Incompleteness Theorem**—by the exact same Kurt Gödel, within two years of each other! How can mathematics be both complete and incomplete at the same time?"*

The confusion vanishes the moment we distinguish **two completely different uses of the word "complete"**—one about **first-order logic**, the other about a **specific first-order theory**:

| Feature | Gödel's Completeness Theorem (Ch. 2.4, 1929) | Gödel's First Incompleteness Theorem (Ch. 15.2, 1931) |
| :--- | :--- | :--- |
| **Object of study** | The deductive system $\mathcal{H}_1$ of **first-order logic** | Any consistent, effectively axiomatized **theory** $T \supseteq \mathsf{Q}$ (e.g., $\mathsf{PA}$) |
| **Meaning of "complete"** | **Semantic completeness:** $\Sigma \models \varphi \implies \Sigma \vdash \varphi$ (every sentence true in **all** models of $\Sigma$ is provable from $\Sigma$) | **Negation completeness (syntactic completeness):** for every sentence $\varphi$, either $T \vdash \varphi$ or $T \vdash \neg\varphi$ |
| **Verdict** | **TRUE!** First-order logic misses no universal logical consequence | **FALSE!** There exists a sentence $G_T$ true in $\mathfrak{N}$ such that $T \nvdash G_T$ and $T \nvdash \neg G_T$ |

Far from contradicting one another, Gödel's Completeness Theorem and Gödel's Incompleteness Theorems **join hands** to produce one of the most jaw-dropping bridges in all of logic—straight back to the **non-standard models of $\mathsf{PA}$** we discovered in Chapter 12.4!

Look at what happens when we combine **Gödel's Second Incompleteness Theorem** (Theorem 15.4.4) with **Gödel's Completeness Theorem** (Chapter 2.4)! Assuming $\mathsf{PA}$ is consistent, Theorem 15.4.4 tells us:
$$
\mathsf{PA} \nvdash \mathrm{Con}(\mathsf{PA}).
$$
By the Deduction Theorem, $\mathsf{PA} \cup \{\neg\mathrm{Con}(\mathsf{PA})\}$ is **consistent**. Now invoke **Gödel's Completeness Theorem** ("every consistent first-order theory has a model"!): there **must exist** a model
$$
\mathcal{M} \models \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})!
$$
Pause and gaze inside this extraordinary structure $\mathcal{M}$!
1. Because $\mathcal{M} \models \mathsf{PA}$, $\mathcal{M}$ satisfies **every** axiom of Peano Arithmetic—addition, multiplication, order, primes, sequence coding, and every single first-order induction axiom!
2. Yet $\mathcal{M} \models \neg\mathrm{Con}(\mathsf{PA})$, which means $\mathcal{M} \models \exists p \, \mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner 0 = S(0) \urcorner})$! Inside $\mathcal{M}$, there is an element $p \in M$ that $\mathcal{M}$ swears is the Gödel number of a $\mathsf{PA}$-proof of $0 = S(0)$!
3. Why doesn't this make $\mathsf{PA}$ inconsistent? Because $\mathcal{M}$ **cannot** be the standard model $\mathfrak{N}$! For every standard natural number $n \in \mathbb{N}$, $\mathsf{PA}$ proves $\neg\mathrm{Proof}_{\mathsf{PA}}(\overline{n}, \overline{\ulcorner 0 = S(0) \urcorner})$, so $\mathcal{M}$ agrees that **no standard number** $n \in \mathbb{N}$ codes a proof of $0 = S(0)$. Thus the witness $p$ **must be a non-standard (infinite) element** $p \in M \setminus \mathbb{N}$ sitting far out in the $\mathbb{Z} \cdot \mathbb{Q}$ part of $\mathcal{M}$! From the outside (our standard vantage point in $\mathbb{N}$), $p$ does **not** correspond to any genuine finite proof of $0 = S(0)$—it is an "infinite pseudo-proof" visible only inside $\mathcal{M}$!

Thus Completeness and Incompleteness are two sides of one coin: $\mathsf{PA}$ fails to prove $G_{\mathsf{PA}}$ and $\mathrm{Con}(\mathsf{PA})$ **precisely because** first-order logic cannot pin down the standard model $\mathfrak{N}$ up to isomorphism (unlike second-order Peano arithmetic in Chapter 5!). Every independent sentence $\varphi$ of $\mathsf{PA}$ splits the universe of models of $\mathsf{PA}$ in two: models where $\varphi$ holds (like $\mathfrak{N}$ for $G_{\mathsf{PA}}$) and exotic non-standard models where $\neg\varphi$ holds!

## Closing the Grand Circle: Incompleteness of $\mathsf{ZFC}$

So far in Chapter 15, we have stated Gödel's Theorems for theories $T$ written in the language $\mathcal{L}_A = \{0, S, +, \cdot, <\}$ of arithmetic. What about **$\mathsf{ZFC}$**, our foundational set theory from Chapters 3–7, written in the pure membership language $\mathcal{L}_{\in} = \{\in\}$? Does switching from arithmetic to set theory escape incompleteness?

Not for a second! Look back at what we accomplished in **Chapters 4 and 5**: inside $\mathsf{ZFC}$, we defined the von Neumann set of natural numbers $\omega$, the empty set $0 := \emptyset$, the successor operation $S(x) := x \cup \{x\}$, addition $+$, multiplication $\cdot$, and the strict order $< := {\in}\upharpoonright_{\omega \times \omega}$, and we **proved every single axiom of $\mathsf{PA}$** (indeed, full second-order induction over arbitrary subsets of $\omega$!) as theorems of $\mathsf{ZFC}$!

Formally, for every $\mathcal{L}_A$-sentence $\varphi$, let $\varphi^{\omega}$ denote its **relativization to $\omega$** in $\mathcal{L}_{\in}$ (restricting every quantifier $\forall x$ to $\forall x \in \omega$, and translating $0, S, +, \cdot, <$ by their explicit $\mathsf{ZFC}$ definitions on $\omega$). This translation $\varphi \mapsto \varphi^{\omega}$ is primitive recursive, commutes with all Boolean connectives, and satisfies:
$$
\mathsf{PA} \vdash \varphi \implies \mathsf{ZFC} \vdash \varphi^{\omega}.
$$
In model-theoretic terms, **$\mathsf{ZFC}$ interprets $\mathsf{PA}$**. Moreover, $\mathsf{ZFC}$ is **effectively axiomatized** (we can mechanically recognize every instance of the axioms and schemas of Separation and Replacement!). Therefore, the entire arithmetization machinery of Chapter 14 and all the proofs of Chapter 15 carry over verbatim to $\mathsf{ZFC}$:
- The $\mathcal{L}_A$-formula $\mathrm{Proof}_{\mathsf{ZFC}}(p, x)$ strongly represents the recursive $\mathsf{ZFC}$-proof relation in $\mathsf{Q}$, and its translation $(\mathrm{Proof}_{\mathsf{ZFC}})^{\omega}$ represents $\mathsf{ZFC}$-provability inside $\mathsf{ZFC}$ itself, satisfying the HBL conditions (D1)–(D3)!
- By **Gödel's First and Rosser's Incompleteness Theorems**, if $\mathsf{ZFC}$ is consistent, then $\mathsf{ZFC}$ is **incomplete** (there are arithmetical sentences $\varphi^{\omega}$ true in $\omega$ yet neither provable nor refutable in $\mathsf{ZFC}$)!
- By **Gödel's Second Incompleteness Theorem**, if $\mathsf{ZFC}$ is consistent, then
  $$
  \mathsf{ZFC} \nvdash \mathrm{Con}(\mathsf{ZFC})^{\omega}!
  $$

Now compare $\mathsf{ZFC}$ with $\mathsf{PA}$! Remember what we proved in **Chapters 2, 4, and 5**: because $\omega$ is a **set** inside $\mathsf{ZFC}$, $\mathsf{ZFC}$ constructs the set-sized structure $\mathfrak{N} = (\omega, 0, S, +, \cdot, <)$, defines Tarski's satisfaction relation $\mathfrak{N} \models \varphi$ by transfinite/ordinary recursion on formulas, verifies $\mathfrak{N} \models \mathsf{PA}$, and applies the Soundness Theorem to conclude that no $\mathsf{PA}$-proof can end in $0 = S(0)$! Therefore:
$$
\mathsf{ZFC} \vdash \mathrm{Con}(\mathsf{PA})^{\omega} \qquad \text{yet} \qquad \mathsf{ZFC} \nvdash \mathrm{Con}(\mathsf{ZFC})^{\omega}!
$$
Each foundational tier can verify the consistency of the tier strictly below it, yet can never verify its own! And as we saw in **Chapter 7.4**, incompleteness in $\mathsf{ZFC}$ is far from confined to self-referential Gödel sentences:
- The **Continuum Hypothesis** ($\mathsf{CH}$: $2^{\aleph_0} = \aleph_1$), Hilbert's First Problem of 1900, was proved **independent of $\mathsf{ZFC}$** by Kurt Gödel (1938, constructible universe $L \models \mathsf{ZFC} + \mathsf{CH}$) and Paul Cohen (1963, forcing $\models \mathsf{ZFC} + \neg\mathsf{CH}$)!
- Above $\mathsf{ZFC}$, modern set theory climbs the **large-cardinal hierarchy** (strongly inaccessible cardinals, Mahlo cardinals, measurable cardinals, Woodin cardinals, ...). Adding the existence of a strongly inaccessible cardinal $\kappa$ produces a set model $V_\kappa \models \mathsf{ZFC}$ inside the universe—so $\mathsf{ZFC} + \text{"}\exists \text{ strongly inaccessible cardinal"}$ proves $\mathrm{Con}(\mathsf{ZFC})$, climbing strictly higher on the consistency ladder just as $\mathsf{ZFC}$ climbed above $\mathsf{PA}$!

## From $\varepsilon_0$ to Concrete Unprovability: Gentzen and Goodstein

A skeptic might still ask one lingering question about arithmetic: *"Sure, $\mathsf{CH}$ is independent of $\mathsf{ZFC}$, and the self-referential Gödel sentence $G_{\mathsf{PA}}$ is independent of $\mathsf{PA}$. But are there **natural, completely non-metamathematical theorems about ordinary natural numbers**—statements with no Gödel numbers, no proof predicates, and no self-reference—that are TRUE yet UNPROVABLE in $\mathsf{PA}$?"*

For nearly half a century after 1931, mathematicians wondered whether every "ordinary" theorem of elementary number theory might actually be provable in $\mathsf{PA}$. The answer—dramatically closing the circle all the way back to **Chapter 7.3's ordinal $\varepsilon_0$**—is a resounding **NO!**

First, let us recall **Gerhard Gentzen's landmark 1936 Consistency Theorem**. In Chapter 7.3, we constructed the countable ordinal
$$
\varepsilon_0 := \sup\bigl\{\omega,\; \omega^\omega,\; \omega^{\omega^\omega},\; \dots\bigr\},
$$
the smallest ordinal $\alpha > 0$ satisfying $\omega^\alpha = \alpha$, and proved that every ordinal $\alpha < \varepsilon_0$ has a unique **Cantor Normal Form** $\alpha = \omega^{\alpha_k} \cdot c_k + \dots + \omega^{\alpha_0} \cdot c_0$ with $\alpha > \alpha_k > \dots > \alpha_0$ and finite positive integers $c_i \in \mathbb{N}^+$.

> [!note] Gentzen's Consistency Theorem (1936)
> How can one prove $\mathrm{Con}(\mathsf{PA})$ without invoking all of $\mathsf{ZFC}$? In 1936, Gerhard Gentzen gave an astonishingly sharp proof of $\mathrm{Con}(\mathsf{PA})$ using only **finitary arithmetic (Primitive Recursive Arithmetic) augmented by quantifier-free transfinite induction up to $\varepsilon_0$**!
>
> Gentzen's method assigns to every formal proof $\pi$ in $\mathsf{PA}$ an ordinal complexity $o(\pi) < \varepsilon_0$, and defines an explicit cut-reduction step showing that if $\pi$ were a proof of $\bot$, we could reduce it to a simpler proof $\pi'$ of $\bot$ with strictly smaller ordinal $o(\pi') < o(\pi)$! Because the ordinals below $\varepsilon_0$ are well-ordered (no infinite strictly descending chain!), no proof of $\bot$ can exist!
>
> Combined with **Gödel's Second Incompleteness Theorem**, Gentzen's theorem pinpoints the **exact proof-theoretic threshold of $\mathsf{PA}$**:
> - For every ordinal $\alpha < \varepsilon_0$, $\mathsf{PA}$ **proves** transfinite induction up to $\alpha$;
> - Yet $\mathsf{PA}$ **cannot prove** transfinite induction up to $\varepsilon_0$ itself!
>
> Thus $\varepsilon_0$ is the **proof-theoretic ordinal** of Peano Arithmetic.

Now watch that exact ordinal $\varepsilon_0$ come roaring to life in a completely elementary game about writing integers in increasing bases—**Goodstein's Theorem (1944)**!

> [!abstract] Definition: Hereditary Base-$b$ Representation and Goodstein Sequences
> Fix an integer base $b \ge 2$.
> 1. The **hereditary base-$b$ representation** of $n \in \mathbb{N}$ is defined recursively as follows:
>    - For $n = 0$, the representation is $0$ (the empty sum).
>    - For $n > 0$, first write $n$ uniquely in ordinary base $b$:
>      $$
>      n = c_k b^{e_k} + c_{k-1} b^{e_{k-1}} + \dots + c_0 b^{e_0},
>      $$
>      where $0 < c_i < b$ and $e_k > e_{k-1} > \dots > e_0 \ge 0$. Since $e_i < 2^{e_i} \le b^{e_i} \le n$ for every $i$, recursively replace each exponent $e_i$ by its own hereditary base-$b$ representation (stopping when all exponents are $0$ or $1$, or written solely with digits $< b$ and base $b$).
> 2. The **base-bump operator** $B_b : \mathbb{N} \to \mathbb{N}$ replaces every occurrence of the base $b$ by $b + 1$ throughout the hereditary base-$b$ representation of $n$: formally, $B_b(0) := 0$, and for $n = \sum_{i=0}^k c_i b^{e_i}$ (with $0 < c_i < b$ and $e_k > \dots > e_0 \ge 0$),
>    $$
>    B_b(n) := \sum_{i=0}^k c_i (b + 1)^{B_b(e_i)}.
>    $$
> 3. Given any starting natural number $m \in \mathbb{N}$, the **Goodstein sequence** $(G_b(m))_{b \ge 2}$ is defined recursively by
>    $$
>    G_2(m) := m, \qquad G_{b+1}(m) := \begin{cases} B_b(G_b(m)) - 1 & \text{if } G_b(m) > 0, \\ 0 & \text{if } G_b(m) = 0. \end{cases}
>    $$

Let us pause to appreciate how violently counterintuitive Goodstein sequences look! Start with a tiny number like $m = 4 = 2^2$. Bump $2$ to $3$: $3^3 = 27$; subtract $1$: $26 = 2 \cdot 3^2 + 2 \cdot 3 + 2$. Bump $3$ to $4$: $2 \cdot 4^2 + 2 \cdot 4 + 2 = 42$; subtract $1$: $41$. Next comes $60$, then $83$, then $109$, ... the numbers skyrocket astronomically faster than exponentials, fast-growing towers, and Ackermann functions! Surely subtracting a measly $1$ at each step can never overcome replacing the base $b$ by $b + 1$ in every exponent tower?

And yet—**every single Goodstein sequence eventually crashes all the way down to $0$!** The secret weapon is the **ordinal mirror map** $g_b : \mathbb{N} \to \varepsilon_0$, which replaces every occurrence of the base $b$ by the first infinite ordinal $\omega$!

Define $g_b : \mathbb{N} \to \varepsilon_0$ recursively on $n \in \mathbb{N}$ by setting $g_b(0) := 0$, and for $n = \sum_{i=0}^k c_i b^{e_i}$ ($0 < c_i < b$, $e_k > \dots > e_0 \ge 0$),
$$
g_b(n) := \omega^{g_b(e_k)} \cdot c_k + \omega^{g_b(e_{k-1})} \cdot c_{k-1} + \dots + \omega^{g_b(e_0)} \cdot c_0.
$$
(Pay close attention to the order of ordinal multiplication from Chapter 7.3: in Cantor Normal Form, the finite positive coefficient $c_i$ stands on the **right** of $\omega^{g_b(e_i)}$, since $c_i \cdot \omega^\alpha = \omega^\alpha$ whenever $\alpha \ge 1$!)

To make our proof of Goodstein's Theorem **100% airtight** with zero handwaving, we first prove three clean structural properties of $B_b$ and $g_b$ in a single lemma.

> [!theorem] Lemma 15.5.0 (Monotonicity and Base-Bump Invariance)
> For every integer base $b \ge 2$ and all $m, n \in \mathbb{N}$:
> 1. **Strict Monotonicity of $B_b$:** If $m < n$, then $B_b(m) < B_b(n)$. Consequently, for $n = \sum_{i=0}^k c_i b^{e_i}$ in base $b$, the expression $\sum_{i=0}^k c_i (b+1)^{B_b(e_i)}$ is **already** the unique hereditary base-$(b+1)$ representation of $B_b(n)$.
> 2. **Strict Monotonicity and Cantor Normal Form of $g_b$:** $g_b(n) < \varepsilon_0$ is in Cantor Normal Form, and if $m < n$, then $g_b(m) < g_b(n)$.
> 3. **Base-Bump Invariance:** $g_{b+1}(B_b(n)) = g_b(n)$.

**Proof:** Fix $b \ge 2$. We prove (1), (2), and (3) cleanly by strong induction on $n \in \mathbb{N}$.

**Proof of (1):** Assume $m < n$ and that strict monotonicity of $B_b$ holds for all pairs $m' < n' < n$. If $m = 0$, then $n > 0$ has leading term $c_s b^{e_s}$ ($c_s \ge 1$), so $B_b(0) = 0 < c_s (b+1)^{B_b(e_s)} \le B_b(n)$. Now suppose $0 < m < n$, and write their base-$b$ expansions
$$
m = \sum_{i=0}^r a_i b^{d_i}, \qquad n = \sum_{j=0}^s c_j b^{e_j},
$$
with $0 < a_i, c_j < b$, $d_r > \dots > d_0 \ge 0$, and $e_s > \dots > e_0 \ge 0$. Note that every exponent satisfies $d_i < m < n$ and $e_j < n$, so the induction hypothesis applies to all comparisons among exponents! In particular, $B_b(d_r) > B_b(d_{r-1}) > \dots > B_b(d_0) \ge 0$. Because $m < n$, comparing their leading terms in base $b$ leaves three exhaustive cases:
- **Case 1 ($d_r < e_s$):** By the induction hypothesis, $B_b(d_r) < B_b(e_s)$, so $B_b(d_r) + 1 \le B_b(e_s)$. Since $a_i \le b - 1 < b$ and all exponents $B_b(d_i)$ are distinct and $\le B_b(d_r)$, summing the geometric series gives
  $$
  B_b(m) = \sum_{i=0}^r a_i (b+1)^{B_b(d_i)} \le \sum_{t=0}^{B_b(d_r)} (b - 1)(b+1)^t < \sum_{t=0}^{B_b(d_r)} b(b+1)^t = (b+1)^{B_b(d_r) + 1} - 1 < (b+1)^{B_b(e_s)} \le B_b(n).
  $$
- **Case 2 ($d_r = e_s$ and $a_r < c_s$):** Then $a_r + 1 \le c_s$, and all lower terms of $B_b(m)$ have exponents strictly less than $B_b(d_r) = B_b(e_s)$, so by the exact same geometric series bound their sum is strictly less than $(b+1)^{B_b(e_s)}$! Hence
  $$
  B_b(m) = a_r (b+1)^{B_b(e_s)} + \sum_{i < r} a_i (b+1)^{B_b(d_i)} < (a_r + 1)(b+1)^{B_b(e_s)} \le c_s (b+1)^{B_b(e_s)} \le B_b(n).
  $$
- **Case 3 ($d_r = e_s$ and $a_r = c_s$):** Put $m' := m - c_s b^{e_s}$ and $n' := n - c_s b^{e_s}$. Then $m' < n' < n$, so the induction hypothesis yields $B_b(m') < B_b(n')$. Adding the common leading term $c_s (b+1)^{B_b(e_s)}$ to both sides gives $B_b(m) < B_b(n)$.

This completes the induction for $B_b$! Because $0 < c_i < b < b + 1$ and $e_k > \dots > e_0 \ge 0$ implies $B_b(e_k) > \dots > B_b(e_0) \ge 0$, the expression $\sum_{i=0}^k c_i (b+1)^{B_b(e_i)}$ is automatically the unique base-$(b+1)$ expansion of $B_b(n)$ (and recursively its hereditary base-$(b+1)$ representation!).

**Proof of (2):** We prove simultaneously by strong induction on $n$ that $g_b(n) < \varepsilon_0$ is in Cantor Normal Form and that $m < n \implies g_b(m) < g_b(n)$. For $n = 0$, $g_b(0) = 0 < \varepsilon_0$ trivially. For $n = \sum_{j=0}^s c_j b^{e_j} > 0$, each $e_j < n$ satisfies $g_b(e_j) < \varepsilon_0$ and $g_b(e_s) > \dots > g_b(e_0)$ by the induction hypothesis; since $\varepsilon_0$ is closed under $\alpha \mapsto \omega^\alpha$ and ordinal addition (Chapter 7.3), $g_b(n) = \sum_{j=0}^s \omega^{g_b(e_j)} \cdot c_j < \varepsilon_0$ is in Cantor Normal Form!

Now take $m < n$. If $m = 0$, then $g_b(0) = 0 < \omega^{g_b(e_s)} \cdot c_s \le g_b(n)$. If $0 < m < n$, write $m = \sum_{i=0}^r a_i b^{d_i}$ as before. Recall from Chapter 7.3 the fundamental Cantor Normal Form tail bound: whenever $\alpha_r > \alpha_{r-1} > \dots > \alpha_0$ and $a_i \in \mathbb{N}^+$, we have $\omega^{\alpha_{r-1}} \cdot a_{r-1} + \dots + \omega^{\alpha_0} \cdot a_0 < \omega^{\alpha_r}$ (easily verified by induction on $r$, since $\omega^\beta \cdot a + \tau < \omega^\beta \cdot (a + 1) < \omega^{\beta + 1} \le \omega^\alpha$ for $\beta < \alpha$!). Using strict right-monotonicity of ordinal addition:
- **Case 1 ($d_r < e_s$):** By the induction hypothesis, $g_b(d_r) < g_b(e_s)$, so $g_b(d_r) + 1 \le g_b(e_s)$, and the tail bound gives
  $$
  g_b(m) = \omega^{g_b(d_r)} \cdot a_r + \sum_{i < r} \omega^{g_b(d_i)} \cdot a_i < \omega^{g_b(d_r)} \cdot (a_r + 1) < \omega^{g_b(d_r) + 1} \le \omega^{g_b(e_s)} \le g_b(n).
  $$
- **Case 2 ($d_r = e_s$ and $a_r < c_s$):** By the tail bound,
  $$
  g_b(m) < \omega^{g_b(e_s)} \cdot (a_r + 1) \le \omega^{g_b(e_s)} \cdot c_s \le g_b(n).
  $$
- **Case 3 ($d_r = e_s$ and $a_r = c_s$):** Put $m' := m - c_s b^{e_s} < n - c_s b^{e_s} =: n' < n$. By the induction hypothesis, $g_b(m') < g_b(n')$, and by strict right-monotonicity of ordinal addition, $g_b(m) = \omega^{g_b(e_s)} \cdot c_s + g_b(m') < \omega^{g_b(e_s)} \cdot c_s + g_b(n') = g_b(n)$.

**Proof of (3):** Again by strong induction on $n$. For $n = 0$, $g_{b+1}(B_b(0)) = g_{b+1}(0) = 0 = g_b(0)$. For $n = \sum_{i=0}^k c_i b^{e_i} > 0$, by Part (1) the expression $B_b(n) = \sum_{i=0}^k c_i (b+1)^{B_b(e_i)}$ is **already** the unique base-$(b+1)$ expansion of $B_b(n)$! Therefore, by definition of $g_{b+1}$ and the induction hypothesis applied to each $e_i < n$,
$$
g_{b+1}(B_b(n)) = \sum_{i=0}^k \omega^{g_{b+1}(B_b(e_i))} \cdot c_i = \sum_{i=0}^k \omega^{g_b(e_i)} \cdot c_i = g_b(n).
$$
$\blacksquare$

Now watch **Goodstein's Theorem** fall in four lines of pure transfinite poetry!

> [!theorem] Theorem 15.5.1 (Goodstein's Theorem — 1944)
> For every natural number $m \in \mathbb{N}$, there exists an integer $b \ge 2$ such that $G_b(m) = 0$.

**Proof (in $\mathsf{ZFC}$):** Suppose toward a contradiction that $G_b(m) > 0$ for every integer $b \ge 2$. Then for every $b \ge 2$, we have $B_b(G_b(m)) > 0$ (by Lemma 15.5.0(1), since $G_b(m) > 0 = B_b(0)$), so $G_{b+1}(m) = B_b(G_b(m)) - 1 < B_b(G_b(m))$. Applying Lemma 15.5.0(2) (strict monotonicity of $g_{b+1}$) and Lemma 15.5.0(3) (base-bump invariance) immediately gives:
$$
g_{b+1}\bigl(G_{b+1}(m)\bigr) = g_{b+1}\bigl(B_b(G_b(m)) - 1\bigr) < g_{b+1}\bigl(B_b(G_b(m))\bigr) = g_b\bigl(G_b(m)\bigr).
$$
Therefore,
$$
\varepsilon_0 > g_2(G_2(m)) > g_3(G_3(m)) > g_4(G_4(m)) > \dots
$$
is an infinite strictly descending sequence of ordinals below $\varepsilon_0$! This directly contradicts the **Well-Ordering of $\mathbf{Ord}$** (Chapter 7.1: every non-empty set of ordinals has a least element, so no infinite strictly descending chain of ordinals exists!). Hence there must exist $b \ge 2$ such that $G_b(m) = 0$. $\blacksquare$

Stop and marvel at what just happened! While the finite integers $G_b(m)$ explode beyond human imagination, their **infinite ordinal shadows** $g_b(G_b(m)) < \varepsilon_0$ are **strictly marching downhill** at every single step: bumping $b \mapsto b + 1$ leaves the $\omega$-shadow completely unchanged, and subtracting $1$ forces a strict drop! Because you cannot step downhill forever in a well-ordering, the sequence *must* eventually hit $0$!

And now comes the punchline that stunned the mathematical world in 1982:

> [!note] Natural Independence from $\mathsf{PA}$: Kirby–Paris (1982) and Paris–Harrington (1977)
> Notice that the statement of Goodstein's Theorem—*"For every $m \in \mathbb{N}$, there exists $b \ge 2$ such that $G_b(m) = 0$"*—is a **purely elementary $\Pi_2$ sentence of $\mathcal{L}_A$** (using sequence coding from Chapter 14 to express the primitive recursive computation of $G_b(m)$)! It mentions no Gödel numbers, no proof predicates, no self-reference, and no infinite ordinals!
>
> Yet in 1982, **Laurie Kirby and Jeff Paris** proved a theorem that transformed our understanding of incompleteness:
>
> > **Kirby–Paris Theorem (1982):** *Goodstein's Theorem is **unprovable in $\mathsf{PA}$**!*
>
> Why? Because proving Goodstein's Theorem for arbitrary $m \in \mathbb{N}$ implicitly requires proving the termination of arbitrary descending paths starting from ordinals arbitrarily close to **$\varepsilon_0$**—which is equivalent over weak arithmetic to **transfinite induction up to $\varepsilon_0$**, and by Gentzen's Consistency Theorem + Gödel's Second Incompleteness Theorem, $\mathsf{PA}$ cannot prove that!
>
> Five years earlier, **Jeff Paris and Leo Harrington (1977)** had discovered the first natural combinatorial statement independent of $\mathsf{PA}$: the **Paris–Harrington Theorem**, a tiny strengthening of the Finite Ramsey Theorem demanding that the guaranteed monochromatic subset $H$ satisfy $|H| \ge \min(H)$ (a "relatively large" homogeneous set). Like Goodstein's Theorem, the Paris–Harrington principle is a true $\Pi_2$ statement of finite combinatorics easily proved in $\mathsf{ZFC}$ (via the Infinite Ramsey Theorem and Compactness), yet its associated Ramsey numbers grow so fast that proving it in $\mathsf{PA}$ would imply $\mathrm{Con}(\mathsf{PA})$!

## Philosophical Coda: Hilbert's Program and the Journey Completed

Let us pause one final time and look back at where we started in Chapter 1.

When Hilbert proposed his program a century ago, he ended a famous 1930 radio address in Königsberg—literally the day after Gödel's quiet remark—with the stirring motto now engraved on his tombstone in Göttingen:

> *"Wir müssen wissen. Wir werden wissen."* ("We must know. We will know.")

Did Gödel's Incompleteness Theorems crush mathematics or prove that human reason is defective? **Not at all!** Look instead at what Gödel actually revealed:
1. **No single fixed formal system exhausts mathematical truth.** Any consistent, mechanically checkable set of axioms $T$ extending $\mathsf{Q}$ leaves true arithmetic sentences unproved—not merely artificial Liar-style sentences like $G_T$, but deep structural truths like $\mathrm{Con}(T)$, natural finite-arithmetic principles like Goodstein's Theorem, and profound set-theoretic questions like the Continuum Hypothesis.
2. **Incompleteness is an invitation to climb higher, not a wall to stop at.** Whenever we recognize a consistent system $T$ as sound, we *gain* the insight that $G_T$ and $\mathrm{Con}(T)$ are true—and we can legitimately step upward to $T + \mathrm{Con}(T)$, from $\mathsf{PA}$ to $\mathsf{ZFC}$, and from $\mathsf{ZFC}$ into the vast transfinite universe of large cardinals.
3. **Every chapter of this book was a necessary pillar of this insight.** Without formal first-order logic and Completeness (Chapters 1–2), we could not distinguish provability from truth or construct non-standard models. Without $\mathsf{ZFC}$, $\omega$, Cantor's diagonalization, and $\varepsilon_0$ (Chapters 3–7), we could neither build the number systems nor witness Goodstein's ordinals marching down below $\varepsilon_0$. Without formal arithmetic, computability, and Gödel numbering (Chapters 12–14), arithmetic could never have held up a mirror to itself.

Mathematics is not a static, closed machine whose theorems can all be cranked out once and for all from one final list of axioms. It is an infinite, living, inexhaustibly creative ascent—and now you hold the rigorous foundations to explore wherever it leads next.

## Worked Examples

> [!example] Example: Watching Goodstein Sequences Dance Against Their Ordinals ($m = 3$ and $m = 4$)
> 1. Compute the **entire** Goodstein sequence $(G_b(3))_{b \ge 2}$ from $b = 2$ until termination at $0$, recording at each step its hereditary base-$b$ representation, its numerical value, and its Cantor Normal Form ordinal $g_b(G_b(3)) < \varepsilon_0$. Verify directly that the ordinals strictly decrease at every step!
> 2. Compute the first five terms $G_2(4), G_3(4), G_4(4), G_5(4), G_6(4)$ alongside their ordinals $g_b(G_b(4))$, explain why $G_b(4)$ surges wildly upward even while its ordinals steadily drop, and state the exact base at which $G_b(4)$ finally reaches $0$.

**Solution:**
1. **Complete trace of $G_b(3)$:** Start at $b = 2$ with $G_2(3) = 3$:

   | Base $b$ | Hereditary base-$b$ rep. of $G_b(3)$ | Decimal value $G_b(3)$ | Bumped value $B_b(G_b(3))$ | Ordinal $g_b(G_b(3))$ |
   | :---: | :--- | :---: | :---: | :--- |
   | $2$ | $2^1 + 1$ | $3$ | $3^1 + 1 = 4$ | $\omega + 1$ |
   | $3$ | $3^1$ | $3$ | $4^1 = 4$ | $\omega$ |
   | $4$ | $3$ | $3$ | $3$ | $3$ |
   | $5$ | $2$ | $2$ | $2$ | $2$ |
   | $6$ | $1$ | $1$ | $1$ | $1$ |
   | $7$ | $0$ | $0$ | — | $0$ |

   Watch the decisive step from $b = 3$ to $b = 4$! At $b = 3$, we have $G_3(3) = 3^1$, whose ordinal is the **limit ordinal $\omega$**. Bumping $3 \to 4$ gives $4^1$ (still ordinal $\omega$), and subtracting $1$ borrows from $4^1$ to produce $3$—collapsing the infinite ordinal $\omega$ all the way down to the finite ordinal $3$! From there, every bump leaves a constant $< b$ unchanged, and subtracting $1$ counts down $3 \to 2 \to 1 \to 0$, terminating at $b = 7$! Look at the ordinal chain:
   $$
   \omega + 1 > \omega > 3 > 2 > 1 > 0.
   $$
   Strictly decreasing at every single step!

2. **The dramatic explosion of $G_b(4)$:** Start at $b = 2$ with $G_2(4) = 4 = 2^2$ (note that the exponent $2$ equals the base $2$, so in hereditary base $2$ it bumps too!):

   | Base $b$ | Hereditary base-$b$ rep. of $G_b(4)$ | Decimal value $G_b(4)$ | Ordinal $g_b(G_b(4))$ |
   | :---: | :--- | :---: | :--- |
   | $2$ | $2^2$ | $4$ | $\omega^\omega$ |
   | $3$ | $2 \cdot 3^2 + 2 \cdot 3 + 2$ | $26$ | $\omega^2 \cdot 2 + \omega \cdot 2 + 2$ |
   | $4$ | $2 \cdot 4^2 + 2 \cdot 4 + 1$ | $41$ | $\omega^2 \cdot 2 + \omega \cdot 2 + 1$ |
   | $5$ | $2 \cdot 5^2 + 2 \cdot 5$ | $60$ | $\omega^2 \cdot 2 + \omega \cdot 2$ |
   | $6$ | $2 \cdot 6^2 + 1 \cdot 6 + 5$ | $83$ | $\omega^2 \cdot 2 + \omega + 5$ |

   Look at what happened between $b = 2$ and $b = 3$: bumping $2^2$ gave $3^3 = 27$, and subtracting $1$ dropped the ordinal from $\omega^\omega$ to $\omega^2 \cdot 2 + \omega \cdot 2 + 2$! At $b = 5$, the constant term hits $0$, forcing a borrow from $2 \cdot 6$ at $b = 6$ (dropping $\omega \cdot 2$ to $\omega + 5$). Every time we borrow from a multiple of the base $b$, the constant term resets to $b - 1$, so clearing each copy of $b$ essentially **doubles** the base $b + 1 \mapsto 2(b + 1)$!
   - Clearing the remaining terms down to $2 \cdot b^2$ takes until $b = 23$ ($G_{23}(4) = 2 \cdot 23^2$, ordinal $\omega^2 \cdot 2$).
   - Borrowing from $2 \cdot 24^2$ creates $23$ copies of the base $b$; clearing all $23$ copies doubles $b + 1$ twenty-four times, reaching $G_{b_*}(4) = b_*^2$ (ordinal $\omega^2$) at $b_* = 3 \cdot 2^{27} - 1 = 402{,}653{,}183$!
   - Borrowing from that final $b^2$ at $b = 3 \cdot 2^{27} = 402{,}653{,}184$ creates $402{,}653{,}183$ copies of the base $b$, doubling $b + 1$ over **four hundred million times**!
   - Thus $G_b(4)$ climbs all the way to a peak of $3 \cdot 2^{402{,}653{,}210} - 1$ before finally counting down one-by-one to $0$ at the exact base
     $$
     b_{\mathrm{end}} = 3 \cdot 2^{402{,}653{,}211} - 1
     $$
     —a number with over $121$ million decimal digits! (You will derive this exact closed-form exponent in Problem 15.5.1!) And yet for $m = 4$, the starting ordinal was only $\omega^\omega$, barely the second rung of the $\varepsilon_0$ ladder! $\blacksquare$

> [!figure] Figure Placeholder: Figure 15.5 - Goodstein's Sequence and Its Descending Ordinals
> *An animation follows $G_b(4)$ from base $2$ through base $6$. Each base change preserves the associated ordinal, then subtracting $1$ lowers it even as the successive terms grow from $4$ to $83$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch15 - Godel's Incompleteness Theorems/fig_15_5_goodstein_descent/fig_15_5_goodstein_descent.webm`

> [!example] Example: Inside a Non-Standard Model $\mathcal{M} \models \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$
> Assuming $\mathfrak{N} \models \mathsf{PA}$, Gödel's Second Incompleteness Theorem and Completeness guarantee the existence of a model $\mathcal{M} \models \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$.
> 1. Compare the truth values of $G_{\mathsf{PA}}$, $\mathrm{Con}(\mathsf{PA})$, and $\mathrm{Proof}_{\mathsf{PA}}(\overline{n}, \overline{\ulcorner \bot \urcorner})$ (for every $n \in \mathbb{N}$) in $\mathfrak{N}$ versus in $\mathcal{M}$.
> 2. Prove that for every element $p \in M$ witnessing $\mathcal{M} \models \mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$, $p$ must be non-standard, AND prove via **Overspill** (Chapter 12.4) that there exists a **non-standard** threshold $c \in M \setminus \mathbb{N}$ such that $\mathcal{M} \models \forall p < c \, \neg\mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$!

**Solution:**
1. **Comparing $\mathfrak{N}$ vs. $\mathcal{M}$:**
   - **On $\mathrm{Con}(\mathsf{PA})$:** Since $\mathfrak{N} \models \mathsf{PA}$, $\mathsf{PA}$ is genuinely consistent, so $\mathfrak{N} \models \mathrm{Con}(\mathsf{PA})$. By construction, $\mathcal{M} \models \neg\mathrm{Con}(\mathsf{PA})$.
   - **On $G_{\mathsf{PA}}$:** By Theorem 15.4.4, $\mathsf{PA} \vdash G_{\mathsf{PA}} \leftrightarrow \mathrm{Con}(\mathsf{PA})$. Since both $\mathfrak{N}$ and $\mathcal{M}$ satisfy $\mathsf{PA}$, we have $\mathfrak{N} \models G_{\mathsf{PA}}$, whereas $\mathcal{M} \models \neg G_{\mathsf{PA}}$!
   - **On every standard numeral $\overline{n}$ ($n \in \mathbb{N}$):** Because $\mathsf{PA}$ is consistent, no standard natural number $n \in \mathbb{N}$ codes a $\mathsf{PA}$-proof of $\bot$. By strong representability of $\mathrm{Proof}_{\mathsf{PA}}$ in $\mathsf{Q} \subseteq \mathsf{PA}$, we have $\mathsf{PA} \vdash \neg\mathrm{Proof}_{\mathsf{PA}}(\overline{n}, \overline{\ulcorner \bot \urcorner})$ for every $n \in \mathbb{N}$. Therefore **both** $\mathfrak{N}$ and $\mathcal{M}$ satisfy $\neg\mathrm{Proof}_{\mathsf{PA}}(\overline{n}, \overline{\ulcorner \bot \urcorner})$ for every $n \in \mathbb{N}$!
2. **Non-standardness of every witness and the Overspill threshold:**
   - Suppose $p \in M$ satisfies $\mathcal{M} \models \mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$. By part (1), $p$ cannot equal the interpretation $\overline{n}^{\mathcal{M}}$ of any standard numeral $\overline{n}$ ($n \in \mathbb{N}$). Hence $p \in M \setminus \mathbb{N}$ is strictly non-standard!
   - Now define the $\mathcal{L}_A$-formula
     $$
     \psi(b) :\equiv \forall p < b \, \neg\mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner}).
     $$
     For every standard $n \in \mathbb{N}$, since $\mathsf{PA} \vdash \neg\mathrm{Proof}_{\mathsf{PA}}(\overline{k}, \overline{\ulcorner \bot \urcorner})$ for all $k < n$, the Bounded Quantifier Lemma gives $\mathsf{PA} \vdash \psi(\overline{n})$, and hence $\mathcal{M} \models \psi(\overline{n})$ for **every** $n \in \mathbb{N}$!
   - Because $\mathcal{M}$ is a non-standard model of $\mathsf{PA}$ and $\mathcal{M} \models \psi(\overline{n})$ for all $n \in \mathbb{N}$, the **Overspill Lemma** (Chapter 12.4) immediately guarantees a non-standard element $c \in M \setminus \mathbb{N}$ such that $\mathcal{M} \models \psi(c)$, i.e., $\mathcal{M} \models \forall p < c \, \neg\mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$! (Indeed, if $\psi(b)$ failed for every non-standard $b \in M \setminus \mathbb{N}$, then $\psi(b)$ would define the standard cut $\mathbb{N}$ inside $\mathcal{M}$; since $\mathbb{N}$ contains $0$ and is closed under successor $S$, $\mathcal{M}$ would satisfy $\psi(0) \land \forall b \, (\psi(b) \to \psi(S(b)))$ while failing $\forall b \, \psi(b)$, violating the Induction Axiom Schema of $\mathsf{PA}$!) Equivalently, applying the Least Number Principle in $\mathsf{PA}$ to $\mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$ yields a smallest witness $p_0 \in M \setminus \mathbb{N}$, which automatically satisfies $\mathcal{M} \models \forall p < p_0 \, \neg\mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$!

   Thus inside $\mathcal{M}$, the "proof" $p_0$ of $0 = S(0)$ sits above an entire infinite initial segment $[0, c)$ of non-standard numbers containing no contradictions—and as you will prove in Problem 15.5.4, $p_0$ must even pass through infinitely long, non-standard **formula codes** $(p_0)_i \in M \setminus \mathbb{N}$! (Indeed, by a deeper proof-theoretic theorem of Krajíček and Pudlák, the number of lines $\mathrm{lh}(p_0)$ of any such $\mathsf{PA}$-proof of $\bot$ in $\mathcal{M}$ must be non-standard as well!) $\blacksquare$

## 15.5 Exercises

### Problem 15.5.1: Exact Termination Base of the Goodstein Sequence $G_b(4)$

> [!abstract] Problem Statement
> Consider the Goodstein sequence $(G_b(4))_{b \ge 2}$ starting at $m = 4$.
> 1. Compute $G_2(4), G_3(4), G_4(4), G_5(4), G_6(4), G_7(4)$ in hereditary base-$b$ representation together with their exact Cantor Normal Form ordinals $g_b(G_b(4)) < \omega^\omega$.
> 2. Prove the exact base-doubling lemma: whenever $b \ge 3$ and $G_b(m) = A \cdot b^2 + c \cdot b$ with $c \ge 1$ and $A < b$, the next base $b'$ at which the constant term returns to $0$ (with $G_{b'}(m) = A \cdot (b')^2 + (c - 1) \cdot b'$) satisfies $b' + 1 = 2(b + 1)$.
> 3. Using part (2), derive the exact base $b_*$ at which $G_{b_*}(4) = b_*^2$ (ordinal $\omega^2$), and the exact base $b_{\mathrm{end}}$ at which $G_{b_{\mathrm{end}}}(4) = 0$ (expressed cleanly in exponential notation).

### Problem 15.5.2: Direct Hereditary Cantor Normal Form Proof of Strict Ordinal Decrease

> [!abstract] Problem Statement
> In our proof of Goodstein's Theorem (Theorem 15.5.1), we deduced $g_b(n - 1) < g_b(n)$ from the general strict monotonicity of $g_b$ (Lemma 15.5.0(2)). Give a **direct** proof by strong induction on $n \ge 1$ that for every base $b \ge 2$,
> $$
> g_b(n - 1) < g_b(n),
> $$
> by explicitly computing the hereditary base-$b$ representation of $n - 1$ from that of $n$ (analyzing both the case where the lowest nonzero term has exponent $e_0 = 0$ and the borrowing step when $e_0 > 0$) and comparing the resulting Cantor Normal Forms directly. Then deduce strict monotonicity ($m < n \implies g_b(m) < g_b(n)$) as an immediate corollary!

### Problem 15.5.3: Transfinite Iteration of Consistency Statements

> [!abstract] Problem Statement
> Assume $\mathfrak{N} \models \mathsf{PA}$. Define a sequence of $\mathcal{L}_A$-theories recursively by $T_0 := \mathsf{PA}$ and $T_{n+1} := T_n \cup \{\mathrm{Con}(T_n)\}$ for all $n \in \mathbb{N}$, where each consistency sentence $\mathrm{Con}(T_n)$ is constructed uniformly from $n$ via a primitive recursive function $n \mapsto \ulcorner \mathrm{Con}(T_n) \urcorner$ satisfying $\ulcorner \mathrm{Con}(T_n) \urcorner > n$. Define the limit theory
> $$
> T_\omega := \bigcup_{n \in \mathbb{N}} T_n.
> $$
> 1. Prove by induction on $n$ that every $T_n$ is sound and effectively axiomatized, and that $\mathrm{Thm}(T_0) \subsetneq \mathrm{Thm}(T_1) \subsetneq \mathrm{Thm}(T_2) \subsetneq \dots$ is a strictly increasing chain of theories.
> 2. Prove that $T_\omega$ is still **sound** and **effectively axiomatized**, and deduce that $T_\omega$ is incomplete and $T_\omega \nvdash \mathrm{Con}(T_\omega)$.

### Problem 15.5.4: Non-Standard Proofs and Non-Standard Formula Codes in Models of $\mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$

> [!abstract] Problem Statement
> Assume $\mathfrak{N} \models \mathsf{PA}$, and let $\mathcal{M}$ be any model of $\mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$.
> 1. Prove that every element $p \in M$ satisfying $\mathcal{M} \models \mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$ must be non-standard ($p \in M \setminus \mathbb{N}$).
> 2. Prove (by formalizing duplicate-line elimination and the Pigeonhole Principle inside $\mathsf{PA}$) that for every standard $m \in \mathbb{N}$, $\mathsf{PA}$ proves there is no $\mathsf{PA}$-proof of $\bot$ all of whose lines have Gödel number $< \overline{m}$; deduce that every witness $p \in M$ to $\mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$ must contain at least one **non-standard formula code** $(p)_i \in M \setminus \mathbb{N}$.
> 3. Using the **Overspill Lemma** (Chapter 12.4), prove that there exists a non-standard element $c \in M \setminus \mathbb{N}$ such that $\mathcal{M}$ contains no $\mathsf{PA}$-proof of $\bot$ all of whose lines are strictly bounded by $c$.

### Problem 15.5.5: $\mathsf{ZFC}$ Proves $\mathrm{Con}(\mathsf{PA})$, and $\mathsf{PA}$ Cannot Prove $\mathrm{Con}(\mathsf{PA}) \to \mathrm{Con}(\mathsf{ZFC})$

> [!abstract] Problem Statement
> 1. Outline rigorously how $\mathsf{ZFC}$ proves $\mathrm{Con}(\mathsf{PA})^{\omega}$ using the construction of the set $\omega$ and its arithmetic operations (Chapters 4–5), Tarski's recursive definition of satisfaction $\models$ for set-sized structures, and the Soundness Theorem for $\mathcal{H}_1$ (Chapter 2).
> 2. Assuming $\mathsf{ZFC}$ is consistent and satisfies Gödel's Second Incompleteness Theorem ($\mathsf{ZFC} \nvdash \mathrm{Con}(\mathsf{ZFC})^{\omega}$), prove that
>    $$
>    \mathsf{PA} \nvdash \mathrm{Con}(\mathsf{PA}) \to \mathrm{Con}(\mathsf{ZFC}).
>    $$
>    Explain briefly what this tells us about trying to establish the relative consistency of set theory from the consistency of Peano Arithmetic using finitary methods.

### Problem 15.5.6: No Consistent Effectively Axiomatized Theory Captures All True $\Pi_1$ Sentences

> [!abstract] Problem Statement
> In Chapter 12, we saw that $\mathsf{Q}$ alone proves **every** true $\Sigma_1$ sentence of $\mathcal{L}_A$. In stark contrast, prove that there is **no** consistent, effectively axiomatized theory $T \supseteq \mathsf{Q}$ that proves every $\Pi_1$ sentence true in $\mathfrak{N}$! Give **two** independent proofs: one using Gödel's First Incompleteness Theorem (Theorem 15.2.1), and one using the Halting Set $K$ together with Problem 15.2.2(2).

---

# Skeleton Index

## 15.1 The Diagonal Lemma and Tarski's Undefinability of Truth

### The Diagonal Lemma (Fixed-Point Lemma)
- Explain how an $\mathcal{L}_A$-sentence can refer to its own Gödel number without literally containing its own numeral as a subterm.
- Recall the definition of the diagonal function $d$ and the representability property of its formula $D(x, y)$ in $\mathsf{Q}$.
- State and prove the Diagonal / Fixed-Point Lemma (Theorem 15.1.1), including both the $\exists$-form and the dual $\forall$-form, and analyze the syntactic complexity of the resulting fixed point when $\psi(y)$ is $\Sigma_1$ or $\Pi_1$.
- State and prove the Parametric Diagonal Lemma (Theorem 15.1.2) in the presence of free parameter variables $\vec{z}$, addressing variable-distinctness subtleties.
- Clarify the precise logical meaning of $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ (as opposed to syntactic identity).

### One Engine, Many Theorems: The Lawvere Synthesis
- Recall Lawvere's Fixed-Point Theorem and distinguish its negative (impossibility) face from its positive (fixed-point creation) face.
- Construct a unifying comparison across Cantor's Theorem, Russell's Paradox, the Halting Problem, Kleene's Recursion Theorem, Tarski's Undefinability Theorem, and Gödel's First Incompleteness Theorem, identifying the domain $A$, target $B$, evaluation map $e$, endomorphism $f$, and face of Lawvere's Theorem in each case.

### Tarski's Theorem on the Undefinability of Truth
- Define definability in $\mathfrak{N}$ and Convention T for an internal truth predicate.
- State and prove Tarski's Theorem on the Undefinability of Truth (Theorem 15.1.3).
- State and prove Tarski's Theorem for Formal Theories (Theorem 15.1.4).
- State and prove Corollary 15.1.5 classifying $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ against the recursive, r.e., co-r.e., and arithmetical ($\Sigma_n / \Pi_n$) classes.
- Reconcile Tarski's Theorem with (1) the definability of truth for $\mathfrak{N}$ in the metalanguage $\mathsf{ZFC}$, and (2) the existence of partial truth predicates for fixed complexity levels inside $\mathcal{L}_A$.

### Worked Examples
- **Example (Tracing the Liar Construction Step-by-Step):** Suppose someone claims to have discovered a clever $\mathcal{L}_A$-formula $\tau(y)$ that defines $\ulcorner \mathrm{Th}(\mathfrak{N}) \urcorner$ in $\mathfrak{N}$. Trace explicitly—down to the exact syntactic formulas, Gödel numbers, and steps in $\mathsf{Q}$—how the Diagonal Lemma builds a counterexample sentence $L$ refuting their claim. Why does this exact construction fail to produce a contradiction if $\tau(y)$ is only claimed to work on $\Delta_0$ sentences?
- **Example (Fixed Points of Decidable Properties Are Harmless):** Consider the $\Delta_0$ formula $\mathrm{Even}(y) :\equiv \exists z < S(y) \, (y = \overline{2} \cdot z)$, which says "$y$ is even."
  1. Show that there exists an $\mathcal{L}_A$-sentence $\sigma$ such that $\mathsf{Q} \vdash \sigma \leftrightarrow \mathrm{Even}(\overline{\ulcorner \sigma \urcorner})$.
  2. Prove that $\mathsf{Q}$ itself completely decides $\sigma$: either $\mathsf{Q} \vdash \sigma$ or $\mathsf{Q} \vdash \neg\sigma$, depending solely on the actual parity of $\ulcorner \sigma \urcorner$.
  3. Explain what this reveals about why self-reference alone never causes paradox or incompleteness.

### Exercises
- Complete Problems 15.1.1–15.1.6 in Section 15.1 Exercises.

## 15.2 Gödel's First Incompleteness Theorem and Rosser's Strengthening

### A Hierarchy of Soundness Conditions
- Define soundness, $\omega$-consistency, $\Sigma_1$-soundness (and strict $\Sigma_1$-soundness), and consistency for an $\mathcal{L}_A$-theory $T$.
- State and prove the implication hierarchy among soundness, $\omega$-consistency, strict $\Sigma_1$-soundness, and consistency for theories $T \supseteq \mathsf{Q}$ (Proposition 15.2.0), noting how full $\Sigma_1$-soundness relates when $T \supseteq \mathsf{PA}$.

### Gödel's First Incompleteness Theorem (1931)
- Define the Gödel sentence $G_T$ of an effectively axiomatized theory $T \supseteq \mathsf{Q}$ and determine its quantifier complexity.
- State and prove both parts of Gödel's First Incompleteness Theorem (Theorem 15.2.1), specifying the exact hypothesis needed for unprovability of $G_T$ versus unprovability of $\neg G_T$ (both under $\omega$-consistency and under $\Sigma_1$-soundness).

### Rosser's Strengthening (1936)
- Motivate and define the Rosser provability predicate $\mathrm{Prov}_T^R(x)$ and the Rosser sentence $R_T$.
- State and prove the Gödel–Rosser Incompleteness Theorem (Theorem 15.2.2) in full detail, establishing unprovability of $R_T$, unprovability of $\neg R_T$, and truth of $R_T$ in $\mathfrak{N}$ using only consistency.

### Alternative Proofs via Computability: Incompleteness Without Self-Reference
- State and prove the Separation Lemma for disjoint r.e. sets in $\mathsf{Q}$ (Lemma 15.2.3a).
- State and prove incompleteness of every consistent, effectively axiomatized extension $T \supseteq \mathsf{Q}$ via recursive inseparability (Theorem 15.2.3).
- State and prove incompleteness of every sound, effectively axiomatized extension $T \supseteq \mathsf{Q}$ via the Halting Set $K$, together with its corollary on axiomatizing $\mathrm{Th}(\mathfrak{N})$ (Theorem 15.2.4).

### Worked Examples
- **Example (Why $G_{\mathsf{PA}}$ Is a $\Pi_1$ Sentence—and What It Says Elementarily):** Unpack the exact quantifier structure of the Gödel sentence $G_{\mathsf{PA}}$ constructed in Theorem 15.2.1 using the dual $\forall$-form of the Diagonal Lemma. Show carefully that $G_{\mathsf{PA}}$ is logically equivalent to a universal sentence with a $\Delta_0$ matrix, and explain its elementary meaning by comparing it with classical $\Pi_1$ number-theoretic conjectures.
- **Example ("I Am False" vs. "I Am Unprovable"—A Structural Post-Mortem):** Compare side by side the derivation of a contradiction from the Liar sentence $L \leftrightarrow \neg\mathrm{Tr}(\overline{\ulcorner L \urcorner})$ and the derivation of incompleteness from the Gödel sentence $G_T \leftrightarrow \neg\mathrm{Prov}_T(\overline{\ulcorner G_T \urcorner})$. Pinpoint the exact logical rule that holds for truth yet fails for provability, and explain how that failure rescues consistency at the cost of completeness.

### Exercises
- Complete Problems 15.2.1–15.2.6 in Section 15.2 Exercises.

## 15.3 Undecidability: Church's Theorem and Essential Undecidability

### Decidable and Essentially Undecidable Theories
- Define what it means for a theory $T$ to be decidable, undecidable, and essentially undecidable.
- State and prove Proposition 15.3.0 connecting completeness, consistency, and effective axiomatizability to decidability.

### Essential Undecidability of $\mathsf{Q}$
- State and prove the Inseparability Theorem and Essential Undecidability of $\mathsf{Q}$ (Theorem 15.3.1), emphasizing which hypothesis from Section 15.2 is no longer required and deducing undecidability for $\mathsf{Q}$, $\mathsf{PA}$, and $\mathrm{Th}(\mathfrak{N})$.

### Church's Theorem: The Negative Solution to Hilbert's *Entscheidungsproblem*
- State and prove Church's Theorem (Theorem 15.3.2), classifying $\ulcorner \mathrm{Val}_{\mathcal{L}_A} \urcorner$ as r.e. yet non-recursive and explaining why $\mathsf{Q}$ rather than $\mathsf{PA}$ plays the pivotal role.
- Summarize the minimal relational signature required for undecidability of first-order logic, Turing's independent proof strategy, and four landmark mathematical theories that *are* decidable (identifying why Gödel's incompleteness does not apply to them).

### Worked Examples
- **Example (Direct Many-One Reduction $K \le_m \ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$):** Without appealing to the recursively inseparable pair $K_0, K_1$ or the Separation Lemma, give a direct proof that the Halting Set $K$ is many-one reducible to $\ulcorner \mathrm{Thm}(\mathsf{Q}) \urcorner$, and deduce that $\mathsf{Q}$ is undecidable. Explain why this simpler proof does not establish the essential undecidability of $\mathsf{Q}$ for arbitrary consistent extensions $T \supseteq \mathsf{Q}$.
- **Example (A Concrete Decision Algorithm for $\mathrm{DLO}$ vs. Undecidability of Consistency with $\mathsf{Q}$):**
  1. Recall the theory $\mathrm{DLO}$ of dense linear orders without endpoints in $\mathcal{L}_{<} = \{<\}$ from Chapter 2.5. Explain explicitly how Proposition 15.3.0 yields a concrete decision algorithm for $\mathrm{DLO}$, and trace what happens when the algorithm is fed $\varphi :\equiv \forall x \exists y \exists z \, (x < y \land y < z)$ versus its negation.
  2. Define $\mathrm{Cons}(\mathsf{Q}) := \{\varphi \in \mathrm{Sent}(\mathcal{L}_A) : \mathsf{Q} \cup \{\varphi\} \text{ is consistent}\}$. Prove that $\ulcorner \mathrm{Cons}(\mathsf{Q}) \urcorner$ is undecidable, and explain how this directly shows that satisfiability of $\mathcal{L}_A$-sentences is also undecidable.

### Exercises
- Complete Problems 15.3.1–15.3.6 in Section 15.3 Exercises.

## 15.4 Hilbert–Bernays–Löb Conditions, Löb's Theorem, and Gödel's Second Incompleteness Theorem

### The Hilbert–Bernays–Löb (HBL) Derivability Conditions
- Define the abbreviations $\bot$, $\Box\varphi$, and $\mathrm{Con}(T)$, and state the three Hilbert–Bernays–Löb derivability conditions (D1), (D2), and (D3) for an effectively axiomatized theory $T \supseteq \mathsf{PA}$ (Theorem 15.4.0).
- Prove (D1) and (D2) in full detail, identifying where Peano induction enters the proof of (D2).
- State Formalized $\Sigma_1$-Completeness (Theorem 15.4.0b), outline the stages of its structural induction inside $\mathsf{PA}$, and deduce (D3) from it.

### Löb's Theorem and Henkin's Problem (1955)
- State Henkin's Problem and explain why pure semantic reasoning in $\mathfrak{N}$ cannot immediately resolve it.
- State and prove Löb's Theorem (Theorem 15.4.1).
- State and prove Corollary 15.4.2 (Solution to Henkin's Problem) and Corollary 15.4.3 (Formalized Löb's Theorem).

### Gödel's Second Incompleteness Theorem (1931)
- State Gödel's Second Incompleteness Theorem (Theorem 15.4.4) along with the provable equivalence between $G_T$ and $\mathrm{Con}(T)$.
- Give two complete proofs of Theorem 15.4.4: one deriving it from Löb's Theorem, and a second proving $T \vdash G_T \leftrightarrow \mathrm{Con}(T)$ directly from (D1)–(D3).

### Profound Consequences and a Crucial Warning
- Analyze the implications of Gödel's Second Incompleteness Theorem for Hilbert's Program, for the consistency and $\omega$-inconsistency of $\mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$, and for the infinite consistency hierarchy (specifying the exact hypothesis needed to preserve consistency at each step).
- Explain the intensionality warning for Gödel's Second Incompleteness Theorem, contrasting canonical provability predicates with Rosser-style and Feferman-style consistency sentences.

### Worked Examples
- **Example (Duality Between the Gödel Sentence and the Henkin Sentence):** Compare the Gödel sentence $G$ ($T \vdash G \leftrightarrow \neg\Box G$) with the Henkin sentence $H$ ($T \vdash H \leftrightarrow \Box H$) inside a consistent, effectively axiomatized theory $T \supseteq \mathsf{PA}$.
  1. Show explicitly how the proof of Löb's Theorem constructs an auxiliary sentence $\psi$ to prove $T \vdash H$ directly without quoting Theorem 15.4.1 as a black box.
  2. Compare the provability and truth status of $G$ and $H$ in $T$ versus in the theory $T' := \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$.
- **Example ($\mathsf{PA}$ Proves Gödel's Second Incompleteness Theorem Inside Itself!):** Let $T \supseteq \mathsf{PA}$ be effectively axiomatized. Using only the HBL conditions (D1)–(D3), prove that $T \vdash \mathrm{Con}(T) \to \neg\Box\mathrm{Con}(T)$, and explain what this metamathematical self-knowledge means.

### Exercises
- Complete Problems 15.4.1–15.4.6 in Section 15.4 Exercises.

## 15.5 Epilogue: Completeness vs. Incompleteness and the Architecture of Mathematics

### Reconciling Gödel's Completeness and Incompleteness Theorems
- Compare Gödel's Completeness Theorem and Gödel's First Incompleteness Theorem with respect to their object of study, their distinct meanings of "completeness," and their conclusions.
- Explain how Completeness and Gödel's Second Incompleteness Theorem combine to guarantee the existence of a non-standard model $\mathcal{M} \models \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$, and explain why the contradiction witness in $\mathcal{M}$ does not imply inconsistency of $\mathsf{PA}$.

### Closing the Grand Circle: Incompleteness of $\mathsf{ZFC}$
- Explain how the construction of $\omega$ in Chapters 4–5 yields an interpretation of $\mathsf{PA}$ in $\mathsf{ZFC}$ and transfers Gödel's First and Second Incompleteness Theorems to $\mathsf{ZFC}$.
- Compare the status of $\mathrm{Con}(\mathsf{PA})$ and $\mathrm{Con}(\mathsf{ZFC})$ inside $\mathsf{ZFC}$, and relate this to the Continuum Hypothesis and the large-cardinal hierarchy.

### From $\varepsilon_0$ to Concrete Unprovability: Gentzen and Goodstein
- State Gentzen's Consistency Theorem and explain how it identifies the exact proof-theoretic ordinal of $\mathsf{PA}$.
- Define hereditary base-$b$ representations, the base-bump operator $B_b$, Goodstein sequences $(G_b(m))_{b \ge 2}$, and the ordinal mirror map $g_b$.
- State and prove Lemma 15.5.0 establishing strict monotonicity of $B_b$, strict monotonicity and Cantor Normal Form of $g_b$, and base-bump invariance.
- State and prove Goodstein's Theorem (Theorem 15.5.1) in $\mathsf{ZFC}$.
- State the Kirby–Paris Theorem and the Paris–Harrington Theorem, and explain why they provide concrete, non-metamathematical examples of incompleteness in $\mathsf{PA}$.

### Philosophical Coda: Hilbert's Program and the Journey Completed
- Synthesize the conceptual lessons of Gödel's Theorems for Hilbert's Program and the unity of logic, set theory, computability, and arithmetic across the textbook.

### Worked Examples
- **Example (Watching Goodstein Sequences Dance Against Their Ordinals — $m = 3$ and $m = 4$):**
  1. Compute the entire Goodstein sequence $(G_b(3))_{b \ge 2}$ from $b = 2$ until termination at $0$, recording at each step its hereditary base-$b$ representation, its numerical value, and its Cantor Normal Form ordinal $g_b(G_b(3))$, verifying directly that the ordinals strictly decrease.
  2. Compute the first five terms $G_2(4), \dots, G_6(4)$ alongside their ordinals $g_b(G_b(4))$, explain why $G_b(4)$ surges upward while its ordinals drop, and determine the exact base at which $G_b(4)$ finally reaches $0$.
- **Example (Inside a Non-Standard Model $\mathcal{M} \models \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$):** Assuming $\mathfrak{N} \models \mathsf{PA}$, let $\mathcal{M} \models \mathsf{PA} + \neg\mathrm{Con}(\mathsf{PA})$.
  1. Compare the truth values of $G_{\mathsf{PA}}$, $\mathrm{Con}(\mathsf{PA})$, and $\mathrm{Proof}_{\mathsf{PA}}(\overline{n}, \overline{\ulcorner \bot \urcorner})$ (for every $n \in \mathbb{N}$) in $\mathfrak{N}$ versus in $\mathcal{M}$.
  2. Prove that every element $p \in M$ witnessing $\mathcal{M} \models \mathrm{Proof}_{\mathsf{PA}}(p, \overline{\ulcorner \bot \urcorner})$ must be non-standard, and prove via Overspill that there exists a non-standard threshold $c \in M \setminus \mathbb{N}$ below which no proof of $\bot$ exists in $\mathcal{M}$.

### Exercises
- Complete Problems 15.5.1–15.5.6 in Section 15.5 Exercises.
