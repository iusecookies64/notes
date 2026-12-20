# Chapter 3: Axiomatic Set Theory (ZFC)

In Chapters 1 and 2, we built the formal machinery of propositional and first-order logic: a precise syntax of formulas, a semantic notion of truth in structures, and a deductive Hilbert system proven both sound and complete. Yet logic by itself is a canvas with no paint—it tells us how valid inferences work in *any* mathematical domain, without yet supplying a universe of mathematical objects to reason about. In this chapter, we lay down the single foundational first-order theory in which virtually all of modern mathematics can be encoded and developed: **Zermelo–Fraenkel Set Theory** ($\mathsf{ZF}$), the backbone of $\mathsf{ZFC}$ once the Axiom of Choice is adjoined in Chapter 6.

Working purely inside the remarkably austere first-order language $\mathcal{L}_{\in} = \{\in\}$—equipped with equality and just one binary relation symbol for membership—we first diagnose why Georg Cantor's naive conception of sets collapses under Russell's and Cantor's paradoxes, and how the iterative conception of the set-theoretic universe repairs the crisis. We then introduce the nine axioms of $\mathsf{ZF}$ one by one, unpacking both their formal first-order statements and their mathematical purpose, before constructing the essential infrastructure of all mathematics from scratch: Boolean operations, Kuratowski ordered pairs, Cartesian products, binary relations, equivalence relations and quotient sets, and functions with their images, preimages, and inverses. Throughout this chapter, we enforce a strict no-circularity discipline: we have not yet built the natural numbers $\mathbb{N}$ (that is the central task of Chapter 4), so every construction and proof below rests solely on the axioms of $\mathsf{ZF}$ and the first-order logic of Chapter 2.

---

# 3.1 Naive Set Theory and the Crisis of Paradoxes

Before we write down a single axiom of $\mathsf{ZF}$, we should ask an honest question: *why bother with axioms for sets at all?* After all, a "set" feels like the most transparent idea in mathematics—just a collection of objects gathered together into a single whole. Why did mathematicians at the turn of the twentieth century feel compelled to abandon this effortless intuition and replace it with an intricate first-order axiomatic system?

## Cantor's Naive Conception and Unrestricted Comprehension

In the 1870s through the 1890s, Georg Cantor founded set theory while investigating trigonometric series and the sizes of infinite collections. Cantor famously described a set as *"any gathering together into a whole of definite, distinct objects of our perception or of our thought."* Implicit in this early, informal ("naive") set theory were two sweeping principles:

1. **Extensionality:** A set is completely determined by its elements. Two sets having the exact same members are identical, regardless of how they were described.
2. **Unrestricted Comprehension:** Every definable property determines a set—specifically, the set of all objects satisfying that property.

Let us translate Unrestricted Comprehension into the formal first-order language $\mathcal{L}_{\in} = \{\in\}$ (with equality, following Chapter 2). In this language, every object in the domain of discourse is a set, and the atomic formula $x \in y$ is read as "$x$ is an element of $y$" or "$x$ belongs to $y$." We write $x \notin y$ as shorthand for $\neg(x \in y)$, and $x \neq y$ for $\neg(x = y)$.

> [!abstract] Definition: Unrestricted Comprehension Schema
> In the first-order language $\mathcal{L}_{\in} = \{\in\}$, the **Unrestricted Comprehension Schema** asserts that for every $\mathcal{L}_{\in}$-formula $\varphi(x)$ in which the variable $y$ does not occur free,
> $$
> \exists y \forall x \, \big(x \in y \leftrightarrow \varphi(x)\big).
> $$

Informally, this schema claims that for *any* property $\varphi(x)$ whatsoever, we may freely form the set $\{x \mid \varphi(x)\}$ of all sets $x$ satisfying $\varphi(x)$. Notice how seductive this principle is! Want the empty set? Take $\varphi(x) \equiv (x \neq x)$. Want the union of two sets $A$ and $B$? Take $\varphi(x) \equiv (x \in A \lor x \in B)$. Want the universal set of *all* sets? Take $\varphi(x) \equiv (x = x)$. Gottlob Frege even adopted a version of Unrestricted Comprehension (his Basic Law V) as the centerpiece of his monumental effort to reduce all of arithmetic to pure logic.

## Russell's Paradox and Cantor's Paradox

In June 1902, just as the second volume of Frege's *Grundgesetze der Arithmetik* was going to press, Bertrand Russell sent Frege a brief letter that shattered Unrestricted Comprehension overnight. Russell noticed that in a universe where every object is a set, it makes perfect grammatical sense to ask whether a set belongs to *itself*: is $x \in x$ true or false? Everyday collections seem never to belong to themselves (a set of points is not itself a point), whereas a hypothetical "set of all sets" would have to belong to itself. Russell simply plugged the property $\varphi(x) \equiv (x \notin x)$ into Unrestricted Comprehension.

> [!theorem] Theorem 3.1.1 (Russell's Paradox)
> The Unrestricted Comprehension Schema is inconsistent in first-order logic. Specifically, the single instance of Unrestricted Comprehension for the formula $\varphi(x) \equiv (x \notin x)$ derives a contradiction.

**Proof:**
Assume the instance of Unrestricted Comprehension for $\varphi(x) \equiv (x \notin x)$:
$$
\exists y \forall x \, (x \in y \leftrightarrow x \notin x).
$$
Let $R$ denote a set witnessing this existential statement (working inside our deductive system from Chapter 2, we reason from $\forall x \, (x \in R \leftrightarrow x \notin x)$). By Universal Instantiation—Axiom (Q1) from Chapter 2, substituting the variable $R$ for $x$—we obtain
$$
R \in R \leftrightarrow R \notin R.
$$
By our propositional abbreviations from Chapter 2, this gives both $R \in R \to \neg(R \in R)$ and $\neg(R \in R) \to R \in R$. From $R \in R \to \neg(R \in R)$, classical propositional logic yields $\neg(R \in R)$ (for if $R \in R$ held, Modus Ponens would yield $\neg(R \in R)$, a contradiction). Applying Modus Ponens to $\neg(R \in R)$ and $\neg(R \in R) \to R \in R$ then yields $R \in R$. We have derived both $R \in R$ and $\neg(R \in R)$, a contradiction. $\blacksquare$

Pause and admire the brutal economy of that proof! It did not use Extensionality, it did not use equality, and it did not even use any special properties of infinite sets. The formula $\exists y \forall x \, (x \in y \leftrightarrow x \notin x)$ is outright *unsatisfiable* in every first-order structure—its negation $\neg \exists y \forall x \, (x \in y \leftrightarrow x \notin x)$ is a theorem of pure first-order logic!

Even before Russell's letter, Cantor himself had encountered a closely related paradox in 1899 by considering the "set of all sets." To appreciate Cantor's Paradox, let us introduce two elementary abbreviations that will recur constantly throughout this chapter:
- We write $A \subseteq B$ ("$A$ is a subset of $B$") for $\forall x \, (x \in A \to x \in B)$.
- Informally within naive set theory, the **power set** $\mathcal{P}(A)$ is the set $\{y \mid y \subseteq A\}$ of all subsets of $A$, and a **function** $f$ from $A$ to $B$ is a rule assigning to each $a \in A$ a unique element $f(a) \in B$ (we will formalize both notions rigorously inside $\mathsf{ZF}$ in Sections 3.2 and 3.5).

> [!theorem] Theorem 3.1.2 (Cantor's Paradox — Naive Formulation)
> Within naive set theory (assuming Unrestricted Comprehension), the existence of a universal set $V = \{x \mid x = x\}$ leads to a contradiction via Cantor's diagonal argument.

**Proof:**
First, we establish the diagonal principle for any set $A$: there can be no surjective rule $f$ assigning to each $a \in A$ a subset $f(a) \subseteq A$ such that every subset of $A$ appears as $f(a)$ for some $a \in A$. Indeed, suppose such a rule $f$ existed. Form the diagonal subset
$$
D_f = \{x \in A \mid x \notin f(x)\}.
$$
Since $D_f \subseteq A$ and $f$ is surjective onto $\mathcal{P}(A)$, there must exist some $a \in A$ such that $f(a) = D_f$. Asking whether $a \in D_f$ then produces
$$
a \in D_f \iff a \notin f(a) \iff a \notin D_f,
$$
a contradiction.

Now suppose a universal set $V = \{x \mid x = x\}$ exists, so that $\forall x \, (x \in V)$. Consider the power set $\mathcal{P}(V) = \{y \mid y \subseteq V\}$. For every $x \in V$ and every $w \in x$, since $w$ is a set we have $w \in V$; hence $x \subseteq V$, meaning $x \in \mathcal{P}(V)$. Conversely, every $y \in \mathcal{P}(V)$ is a set, so $y \in V$. Thus $\mathcal{P}(V) = V$. Consequently, the identity rule $f(x) = x$ maps $V$ surjectively onto $\mathcal{P}(V)$, contradicting the diagonal principle established above! $\blacksquare$

Notice something deeply revealing in that proof: when we plug the identity rule $f(x) = x$ on $V$ into Cantor's diagonal subset $D_f = \{x \in V \mid x \notin f(x)\}$, we get literally $\{x \in V \mid x \notin x\}$—Russell's set $R$! Cantor's Paradox and Russell's Paradox are two faces of the exact same diagonal obstruction: a set cannot be so large that it already contains all of its own subsets as elements.

## The Iterative Hierarchy and Sets vs. Proper Classes

What, intuitively, went wrong with Unrestricted Comprehension? Look closely at the pathology behind both Russell's set $R$ and the universal set $V$. Both collections try to define a set by quantifying over *the entire completed totality of all sets*, including the very set being defined! This circularity is sometimes called **impredicative size explosion**: we tried to wrap the whole universe of sets inside a single box, and then demanded that the box itself be one of the items lying inside the box.

The philosophical cure—developed through the work of Ernst Zermelo, Abraham Fraenkel, John von Neumann, and Kurt Gödel—is the **Iterative (or Cumulative) Conception of Sets**. Instead of imagining all sets springing into existence simultaneously via arbitrary predicates, we picture the universe of sets being built upward in **stages**:

- At Stage $0$, we start with nothing and form the empty set $\emptyset$.
- At each subsequent stage, we are allowed to form new sets ONLY out of objects that *already existed at earlier stages*—for instance, by collecting all subsets of the stage just completed (taking the power set), or by gathering together collections indexed by an already-existing set.
- At "limit" stages (after infinitely many earlier stages, a notion we will make completely rigorous via transfinite recursion and ordinals in Chapter 7), we pool together all sets formed at all preceding stages and continue upward without end.

This picture immediately explains *why* the paradoxes vanish:
1. **No set can belong to itself ($x \notin x$):** Every element of a set $x$ must have been formed at a strictly *earlier* stage than $x$ itself. Since a set cannot be formed earlier than itself, $x \in x$ is impossible!
2. **There is no universal set $V$:** No matter how high a stage you reach, you can always form the power set of that stage to produce brand-new sets at the next stage. The cumulative hierarchy $V$ has no "final ceiling."
3. **Why Separation replaces Unrestricted Comprehension:** You may NOT freely carve out $\{x \mid \varphi(x)\}$ from the boundless universe. Instead, you may only carve out $\{x \in A \mid \varphi(x)\}$ from an *already-existing set* $A$. Since every element of $A$ already exists at an earlier stage, any subcollection of $A$ is also formed at no later stage than $A$ itself—it can never be "too big"!

This leads naturally to a vital conceptual distinction that you will encounter throughout foundations and higher mathematics: the distinction between **sets** and **proper classes**.

> [!note] Sets versus Proper Classes
> In $\mathsf{ZF}$, the quantifiers $\forall x$ and $\exists x$ range strictly over **sets**—the objects that appear at some stage of the cumulative hierarchy and can therefore themselves be elements of other sets. Informally, however, we often speak of a **class** $\mathbf{C} = \{x \mid \varphi(x)\}$ defined by an $\mathcal{L}_{\in}$-formula $\varphi(x)$ (possibly with set parameters).
> - If there exists a set $A$ such that $\forall x \, (x \in A \leftrightarrow \varphi(x))$, we say the class $\mathbf{C}$ is a **set**.
> - If no such set $A$ exists—because the objects satisfying $\varphi(x)$ appear at arbitrarily high stages of the cumulative hierarchy and are "too big" to be gathered into a single set—we call $\mathbf{C}$ a **proper class**.
>
> For example, the universe $\mathbf{V} = \{x \mid x = x\}$ and the Russell class $\mathbf{R} = \{x \mid x \notin x\}$ are proper classes. In pure $\mathsf{ZF}$, proper classes are *not* objects in the domain of discourse; writing "$x \in \mathbf{C}$" is purely a convenient metalinguistic abbreviation for "$\varphi(x)$." Because a proper class is not a set, it can never appear on the left-hand side of $\in$ (we never form $\{\mathbf{V}\}$ or ask whether $\mathbf{R} \in \mathbf{R}$), which permanently blocks Russell's Paradox.

> [!figure] Figure Placeholder: Figure 3.1 - The Cumulative Hierarchy and Proper Classes
> *Visualizes the open-topped cumulative hierarchy forming sets strictly upward by stages, showing bounded Separation inside a set, blocked self-membership ($x \in x$), and proper classes $\mathbf{V}$ and $\mathbf{R}$ outgrowing every stage.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch03 - Axiomatic Set Theory (ZFC)/fig_3_1_cumulative_hierarchy_and_classes/fig_3_1_cumulative_hierarchy_and_classes.webp`

## Framing ZFC as a First-Order Theory in $\mathcal{L}_{\in}$

Let us pause to connect Chapter 3 explicitly to the logical architecture of Chapter 2. **Zermelo–Fraenkel Set Theory** ($\mathsf{ZF}$) is a formal first-order theory in the language $\mathcal{L}_{\in} = \{\in\}$ with equality. Its axioms are a specific collection of $\mathcal{L}_{\in}$-sentences (including two infinite *axiom schemas*, one formula for each $\mathcal{L}_{\in}$-formula $\varphi$, just like the propositional axiom schemas (L1)–(L3) in Chapter 1). A theorem of $\mathsf{ZF}$ is simply an $\mathcal{L}_{\in}$-sentence $\sigma$ such that $\mathsf{ZF} \vdash \sigma$ in the Hilbert proof system of Chapter 2.

Notice a remarkable economy in $\mathcal{L}_{\in}$: there are **no primitive constant symbols** (not even $\emptyset$) and **no primitive function symbols** (not even $\cup$ or $\mathcal{P}$). Every familiar symbol of set theory—$\emptyset$, $\{a, b\}$, $A \cup B$, $\mathcal{P}(A)$, $(a, b)$, $A \times B$—is introduced strictly as a **definitional abbreviation**, justified only after we prove from the axioms of $\mathsf{ZF}$ that a *unique* set with the desired membership condition exists! Furthermore, in pure $\mathsf{ZF}$ there are no non-set "urelements" or "atoms" (such as apples or geometric points): *every* element of a set is itself a set. As we will verify across Chapters 4 through 11, pure sets built ultimately out of nothing but $\emptyset$ are astonishingly rich enough to encode ordered pairs, functions, natural numbers, integers, rationals, real numbers, and complex numbers.

Let us warm up with two concrete worked examples before laying down the formal axioms in Section 3.2.

> [!example] Example: Deriving a Contradiction from a Universal Set via Restricted Separation
> Suppose we abandon Unrestricted Comprehension and assume only the restricted principle that for any existing set $A$, the subcollection $B = \{x \in A \mid x \notin x\}$ exists as a set. Show that even under this weakened principle, no universal set $V$ (satisfying $\forall x \, (x \in V)$) can exist.

**Solution:**
Suppose for the sake of contradiction that there exists a set $V$ such that $\forall x \, (x \in V)$. Applying our restricted principle to $A = V$, there exists a set $B$ characterized by the membership condition
$$
\forall x \, \big(x \in B \leftrightarrow (x \in V \land x \notin x)\big).
$$
Let us instantiate this universally quantified biconditional at $x = B$:
$$
B \in B \leftrightarrow (B \in V \land B \notin B).
$$
Because $V$ is a universal set and $B$ is a set, we know that $B \in V$ is true. Consequently, the conjunction $(B \in V \land B \notin B)$ is logically equivalent to $B \notin B$, and the biconditional simplifies to
$$
B \in B \leftrightarrow B \notin B.
$$
Just as in the proof of Theorem 3.1.1, this yields both $B \in B$ and $B \notin B$, a contradiction. Therefore, no universal set $V$ can exist. $\blacksquare$

What a crucial lesson this example teaches! Simply restricting comprehension to subsets of existing sets does *not* make a universal set safe—on the contrary, restricted comprehension *proves* that no universal set exists! In fact, as we will see in Section 3.2, applying the exact same argument to an arbitrary set $A$ proves a positive, constructive theorem: for *every* set $A$, there is a set $B$ with $B \notin A$.

Our second worked example addresses the single most common source of early errors in axiomatic set theory: confusing the membership relation $\in$ with the subset relation $\subseteq$.

> [!example] Example: Membership ($\in$) versus Inclusion ($\subseteq$) on Nested Sets
> Let $a = \emptyset$, $b = \{\emptyset\}$, and $c = \{\emptyset, \{\emptyset\}\}$ (anticipating the Empty Set and Pairing axioms of Section 3.2, where $\emptyset$ has no elements, $\{x\}$ has $x$ as its unique element, and $\{x, y\}$ has exactly $x$ and $y$ as elements).
> 1. Prove that $a$, $b$, and $c$ are pairwise distinct.
> 2. Determine, with justification, which of the relations $x \in y$ and $x \subseteq y$ hold among $x, y \in \{a, b, c\}$.

**Solution:**
First, let us check pairwise distinctness using Extensionality (two sets are equal if and only if they have the exact same elements):
- Since $a \in b$ (as $a = \emptyset$ and $b = \{\emptyset\}$) while $a \notin a$ (as $\emptyset$ has no elements), we have $a \neq b$.
- Since $a \in c$ while $a \notin a$, we have $a \neq c$.
- Since $b \in c$ (as $b = \{\emptyset\}$ is one of the two listed elements of $c = \{\emptyset, \{\emptyset\}\}$), while the only element of $b$ is $a$ and $a \neq b$, we have $b \notin b$. Because $b \in c$ and $b \notin b$, we conclude $b \neq c$.

Now let us systematically check membership ($\in$) and inclusion ($\subseteq$) for all pairs from $\{a, b, c\}$:

1. **Membership ($\in$):**
   - For $y = a = \emptyset$: no set belongs to $a$, so $a \notin a$, $b \notin a$, and $c \notin a$.
   - For $y = b = \{a\}$: the sole element of $b$ is $a$. Since $a, b, c$ are pairwise distinct, we have $a \in b$, while $b \notin b$ and $c \notin b$.
   - For $y = c = \{a, b\}$: the elements of $c$ are precisely $a$ and $b$. Thus $a \in c$ and $b \in c$, while $c \notin c$ (since $c \neq a$ and $c \neq b$).

2. **Inclusion ($\subseteq$):** Recall that $x \subseteq y$ means $\forall z \, (z \in x \to z \in y)$.
   - Reflexivity holds for every set: $a \subseteq a$, $b \subseteq b$, and $c \subseteq c$.
   - For $x = a = \emptyset$: the implication $z \in \emptyset \to z \in y$ is vacuously true for every set $y$ because the antecedent $z \in \emptyset$ is always false. Hence $a \subseteq a$, $a \subseteq b$, and $a \subseteq c$.
   - For $x = b = \{a\}$: to check $b \subseteq y$, we need only check whether its sole element $a$ belongs to $y$. Since $a \notin a$, we have $b \not\subseteq a$. Since $a \in c$, we have $b \subseteq c$.
   - For $x = c = \{a, b\}$: we must check whether both $a$ and $b$ belong to $y$. Since $a \notin a$, $c \not\subseteq a$. Since $b \notin b$, $c \not\subseteq b$.

Notice the striking behavior we just uncovered: we have **both** $a \in b$ and $a \subseteq b$, **both** $a \in c$ and $a \subseteq c$, and **both** $b \in c$ and $b \subseteq c$! In elementary intuition, people often imagine $\in$ and $\subseteq$ as mutually exclusive, yet in pure set theory a set can easily be *both* a member and a subset of another set. (In fact, $a, b, c$ are the first three von Neumann natural numbers $0, 1, 2$ that we will build in Chapter 4!) $\blacksquare$

## 3.1 Exercises

### Problem 3.1.1: Curry's Paradox (Unrestricted Comprehension Without Negation)

> [!abstract] Problem Statement
> Russell's Paradox uses negation ($\neg$) to derive a contradiction from Unrestricted Comprehension. Surprisingly, negation is not even necessary to collapse Unrestricted Comprehension into triviality. Let $\psi$ be an *arbitrary* $\mathcal{L}_{\in}$-sentence (even one that does not involve negation, such as $\forall x \forall y \, (x = y)$). Assuming the instance of Unrestricted Comprehension for the formula $\varphi(x) \equiv (x \in x \to \psi)$—that is, assuming there exists a set $C$ such that
> $$
> \forall x \, \big(x \in C \leftrightarrow (x \in x \to \psi)\big)
> $$
> —give a rigorous proof of $\psi$ using only the implication rules of propositional logic (Modus Ponens and the Deduction Theorem, or Axioms (L1) and (L2) from Chapter 1) and Universal Instantiation, without using negation at any step.

### Problem 3.1.2: The Barber Paradox versus Russell's Paradox

> [!abstract] Problem Statement
> A popular informal illustration of Russell's Paradox is the *Barber Paradox*: "In a certain town, there is a barber who shaves all and only those townspeople who do not shave themselves."
> 1. Express the claim that such a barber exists as a sentence $\sigma$ in a first-order language with a single binary relation symbol $S(x, y)$ (meaning "$x$ shaves $y$"), where the domain of discourse consists of the townspeople.
> 2. Prove rigorously in first-order logic that $\vdash \neg \sigma$.
> 3. Explain precisely why the Barber Paradox is *not* a genuine paradox (no foundational crisis occurs), whereas Russell's Paradox—which has the exact same logical skeleton—destroys naive set theory.

### Problem 3.1.3: Russell's Class Is a Proper Class

> [!abstract] Problem Statement
> Let $T$ be any first-order theory in $\mathcal{L}_{\in}$ that proves the single separation instance
> $$
> \forall A \exists B \forall x \, \big(x \in B \leftrightarrow (x \in A \land x \notin x)\big).
> $$
> 1. Prove in $T$ that for every set $A$, there exists a set $B$ such that $B \notin A$.
> 2. Prove in $T$ that there does not exist a set $W$ containing every non-self-membered set—that is, prove
> $$
> T \vdash \neg \exists W \forall x \, (x \notin x \to x \in W).
> $$
> Conclude that even if a set theory allowed some sets to satisfy $x \in x$, the Russell collection $\{x \mid x \notin x\}$ could never be a set (nor even a subcollection of a set).

### Problem 3.1.4: Proper Classes Beyond the Universe

> [!abstract] Problem Statement
> Suppose a first-order theory $T$ in $\mathcal{L}_{\in}$ proves the axioms of Empty Set ($\emptyset$), Pairing ($\{a, b\}$), Union ($\bigcup \mathcal{F}$), and the separation instance from Problem 3.1.3. Prove in $T$ that none of the following collections can be a set:
> 1. The collection of all singletons: $\neg \exists S \forall x \, \big(x \in S \leftrightarrow \exists y \, (x = \{y\})\big)$.
> 2. The collection of all sets containing $\emptyset$: $\neg \exists U \forall x \, (x \in U \leftrightarrow \emptyset \in x)$.
> 3. The collection of all nonempty sets: $\neg \exists N \forall x \, (x \in N \leftrightarrow x \neq \emptyset)$.

### Problem 3.1.5: Stratified Comprehension and Quine's Escape Route

> [!abstract] Problem Statement
> One alternative approach to blocking Russell's Paradox—pioneered by W. V. O. Quine in his system *New Foundations* ($\mathsf{NF}$)—restricts comprehension not by bounding it inside an existing set, but by imposing a syntactic typing discipline. Call an $\mathcal{L}_{\in}$-formula $\varphi$ **stratified** if one can assign a metatheoretic integer label $t(v)$ to every variable symbol $v$ occurring in $\varphi$ (free or bound) such that:
> - for every atomic subformula $u = w$ occurring in $\varphi$, $t(u) = t(w)$;
> - for every atomic subformula $u \in w$ occurring in $\varphi$, $t(w) = t(u) + 1$.
>
> Answer the following:
> 1. Prove that the Russell formula $x \notin x$ is *not* stratified.
> 2. Prove that the universal formula $x = x$ *is* stratified (so Stratified Comprehension permits the existence of a universal set $V$).
> 3. Show that the formula $\exists y \, (x \in y \land y \in x)$ is not stratified, whereas $\exists y \, (x \in y \land y \in z)$ is stratified.
> 4. Suppose a system adopts Stratified Comprehension and therefore has a universal set $V = \{x \mid x = x\}$. Examine the proof of Cantor's Paradox (Theorem 3.1.2) for $V$ with the identity map $f(x) = x$, and explain precisely which step of the diagonal argument fails to be stratified.

---

# 3.2 The Zermelo–Fraenkel Axioms

Having seen why naive comprehension collapses and how the iterative hierarchy motivates a disciplined universe of sets, we are ready to state the axioms of **Zermelo–Fraenkel Set Theory** ($\mathsf{ZF}$) in full first-order precision. Remember: $\mathsf{ZFC}$ consists of ten axioms (counting schemas as single principles). In this section, we introduce the nine axioms of $\mathsf{ZF}$; the tenth axiom—the **Axiom of Choice** ($\mathsf{AC}$)—has such subtle mathematical and metamathematical character that it deserves its own dedicated investigation in Chapter 6.

As we present each axiom, pay attention to a recurring rhythm:
1. First, we state the axiom as an exact $\mathcal{L}_{\in}$-sentence (or schema of $\mathcal{L}_{\in}$-sentences).
2. Next, we unpack its intuitive meaning within the cumulative hierarchy.
3. Whenever an axiom asserts the existence of a set with a prescribed membership condition, we immediately invoke **Extensionality** to prove that the set is *unique*, thereby licensing us to introduce clean, standard notation as a definitional extension of $\mathcal{L}_{\in}$.

## Axioms 1–5: Identity and Elementary Set Constructions

### Axiom 1: Axiom of Extensionality

The first axiom tells us what makes two sets the same—and, equally importantly, what it means for sets to be purely extensional rather than defined by the wording of a rule.

> [!abstract] Definition: Axiom of Extensionality
> $$
> \forall A \forall B \, \Big(\forall x \, (x \in A \leftrightarrow x \in B) \to A = B\Big).
> $$

In plain language, two sets with the exact same elements are equal. Notice that the converse implication,
$$
\forall A \forall B \, \Big(A = B \to \forall x \, (x \in A \leftrightarrow x \in B)\Big),
$$
is already a theorem of first-order logic with equality, thanks to the congruence schema (E4) from Chapter 2 applied to the binary relation symbol $\in$. Combining Extensionality with (E4) yields the fundamental equivalence
$$
A = B \iff \forall x \, (x \in A \leftrightarrow x \in B).
$$
Extensionality also gives us our workhorse uniqueness principle: whenever we prove that *some* set $C$ satisfies $\forall x \, (x \in C \leftrightarrow \Phi(x))$ for a membership condition $\Phi(x)$, that set $C$ is automatically **unique**. Indeed, if $C_1$ and $C_2$ both satisfy this biconditional, then for every $x$, $x \in C_1 \leftrightarrow \Phi(x) \leftrightarrow x \in C_2$, whence $C_1 = C_2$ by Extensionality.

### Axiom 2: Axiom of the Empty Set

Extensionality tells us how to compare sets, but it does not assert that any specific set exists. We begin building the universe from the ground floor—Stage $0$ of the cumulative hierarchy.

> [!abstract] Definition: Axiom of the Empty Set
> $$
> \exists E \forall x \, (x \notin E).
> $$

There exists a set with no elements at all. Is it unique? Let us check rigorously!

> [!theorem] Proposition 3.2.1 (Uniqueness of the Empty Set)
> There exists a unique set $E$ such that $\forall x \, (x \notin E)$.

**Proof:**
Existence is given directly by the Axiom of the Empty Set. For uniqueness, suppose $E_1$ and $E_2$ both satisfy $\forall x \, (x \notin E_1)$ and $\forall x \, (x \notin E_2)$. Let $x$ be an arbitrary set. Since both $x \in E_1$ and $x \in E_2$ are false, the biconditional $x \in E_1 \leftrightarrow x \in E_2$ is true (both directions hold vacuously). By Generalization, $\forall x \, (x \in E_1 \leftrightarrow x \in E_2)$, so $E_1 = E_2$ by the Axiom of Extensionality. $\blacksquare$

Uniqueness justifies introducing the constant symbol $\emptyset$ (the **empty set**) characterized by $\forall x \, (x \notin \emptyset)$. Whenever a formula mentions $\emptyset$, say $\emptyset \in A$, it is officially shorthand for $\exists e \, (e \in A \land \forall x \, (x \notin e))$.

### Axiom 3: Axiom of Pairing

With only $\emptyset$ in hand, our universe could consist of just a single lonely set $\{\emptyset\}$—wait, we don't even have $\{\emptyset\}$ yet! To climb from Stage $0$ upward, we need a way to gather two already-existing sets into a single set.

> [!abstract] Definition: Axiom of Pairing
> $$
> \forall a \forall b \exists P \forall x \, \big(x \in P \leftrightarrow (x = a \lor x = b)\big).
> $$

By Extensionality, for any sets $a$ and $b$, the set $P$ whose elements are precisely $a$ and $b$ is unique; we denote it by $\{a, b\}$ and call it the **(unordered) pair** of $a$ and $b$. Notice that nothing in the axiom requires $a$ and $b$ to be distinct! Setting $b = a$ yields the **singleton** $\{a\} := \{a, a\}$, characterized by
$$
\forall x \, (x \in \{a\} \leftrightarrow x = a).
$$
From $\emptyset$ and Pairing alone, we immediately generate an endless cascade of distinct sets: $\emptyset$, $\{\emptyset\}$, $\{\{\emptyset\}\}$, $\{\emptyset, \{\emptyset\}\}$, and so forth.

Before moving on, let us record an elementary but indispensable lemma about unordered pairs that we will use repeatedly in Section 3.3.

> [!theorem] Lemma 3.2.2 (Equality of Unordered Pairs)
> For all sets $a, b, c, d$:
> 1. $\{a, b\} = \{b, a\}$.
> 2. $\{a\} = \{b\} \iff a = b$.
> 3. $\{a, b\} = \{c, d\} \iff \big((a = c \land b = d) \lor (a = d \land b = c)\big)$.

**Proof:**
Part (1) is immediate from Extensionality and commutativity of disjunction: $(x = a \lor x = b) \leftrightarrow (x = b \lor x = a)$. For (2), if $\{a\} = \{b\}$, then $a \in \{a\} = \{b\}$ gives $a = b$; the converse holds by equality substitution.

For (3), the implication ($\Leftarrow$) follows immediately from (1) and equality substitution. For ($\Rightarrow$), assume $\{a, b\} = \{c, d\}$. Since $a \in \{a, b\} = \{c, d\}$, either $a = c$ or $a = d$.
- **Case 1: $a = c$.** Since $b \in \{a, b\} = \{c, d\}$, either $b = d$ (in which case $a = c \land b = d$, done) or $b = c$. If $b = c$, then $a = b = c$, so $\{a, b\} = \{c\}$. Since $d \in \{c, d\} = \{c\}$, we deduce $d = c = b$, so again $a = c \land b = d$.
- **Case 2: $a = d$.** Since $b \in \{a, b\} = \{c, d\}$, either $b = c$ (in which case $a = d \land b = c$, done) or $b = d$. If $b = d$, then $a = b = d$, so $\{a, b\} = \{d\}$. Since $c \in \{c, d\} = \{d\}$, we deduce $c = d = b$, so again $a = d \land b = c$.

In every case, $(a = c \land b = d) \lor (a = d \land b = c)$ holds. $\blacksquare$

### Axiom 4: Axiom of Union

Pairing lets us form sets of size two, but how do we build a set of three elements $\{a, b, c\}$, or pool together the elements of arbitrarily many sets at once? That is the job of the Axiom of Union.

> [!abstract] Definition: Axiom of Union
> $$
> \forall \mathcal{F} \exists U \forall x \, \big(x \in U \leftrightarrow \exists A \, (A \in \mathcal{F} \land x \in A)\big).
> $$

Think of $\mathcal{F}$ as a shipping crate filled with boxes $A \in \mathcal{F}$; the Axiom of Union lets you dump the contents of all those boxes into a single combined box $U$. By Extensionality, $U$ is unique for each set $\mathcal{F}$; we denote it by $\bigcup \mathcal{F}$ (sometimes written $\bigcup_{A \in \mathcal{F}} A$ when we wish to emphasize the index). Thus:
$$
x \in \bigcup \mathcal{F} \iff \exists A \, (A \in \mathcal{F} \land x \in A).
$$
Look how immediately familiar operations drop out of Union combined with Pairing:
- **Binary union:** For any two sets $A$ and $B$, define $A \cup B := \bigcup \{A, B\}$. Let us check its membership condition:
  $$
  x \in A \cup B \iff \exists C \, (C \in \{A, B\} \land x \in C) \iff (x \in A \lor x \in B).
  $$
- **Explicit finite lists:** Using Pairing and binary union repeatedly, we can form $\{a, b, c\} := \{a, b\} \cup \{c\}$, $\{a, b, c, d\} := \{a, b, c\} \cup \{d\}$, and in general $\{a_1, \dots, a_k\}$ for any fixed finite list of sets in the metalanguage.
- **Successor operation:** For any set $x$, define its **successor** by
  $$
  S(x) := x \cup \{x\}.
  $$
  This operation—adding $x$ itself to the elements of $x$—will be the engine of the Axiom of Infinity below and the construction of the natural numbers in Chapter 4.
- **Boundary cases:** Check that $\bigcup \emptyset = \emptyset$ (there is no $A \in \emptyset$, so $\exists A \, (A \in \emptyset \land x \in A)$ is always false) and $\bigcup \{A\} = A$ for every set $A$.

### Axiom 5: Axiom of Power Set

First, let us officially record the subset relation as a definitional abbreviation in $\mathcal{L}_{\in}$:

> [!abstract] Definition: Subset and Proper Subset
> For any sets $A$ and $B$, we say that $A$ is a **subset** of $B$, written $A \subseteq B$, if
> $$
> \forall x \, (x \in A \to x \in B).
> $$
> We say that $A$ is a **proper subset** of $B$, written $A \subsetneq B$, if $A \subseteq B \land A \neq B$.

Notice that by Extensionality, $A = B \iff (A \subseteq B \land B \subseteq A)$—the classic **double-inclusion** method for proving two sets equal. Also verify immediately that $\emptyset \subseteq A$ and $A \subseteq A$ for every set $A$, and that $\subseteq$ is transitive: if $A \subseteq B$ and $B \subseteq C$, then $A \subseteq C$.

The Axiom of Power Set is our main engine for climbing from one stage of the cumulative hierarchy to the next: given any set $A$, it gathers *all* subsets of $A$ into a single set.

> [!abstract] Definition: Axiom of Power Set
> $$
> \forall A \exists P \forall B \, \big(B \in P \leftrightarrow B \subseteq A\big).
> $$

By Extensionality, the set $P$ is unique for each $A$; we denote it by $\mathcal{P}(A)$ and call it the **power set** of $A$. Thus $B \in \mathcal{P}(A) \iff B \subseteq A$. In particular, for every set $A$, both $\emptyset \in \mathcal{P}(A)$ and $A \in \mathcal{P}(A)$ (so $\mathcal{P}(A)$ is always nonempty!).

## Axioms 6–7: The Two Axiom Schemas

The first five axioms are single first-order sentences. The next two principles are **axiom schemas**—infinite families of $\mathcal{L}_{\in}$-sentences, one for every formula $\varphi$ in $\mathcal{L}_{\in}$—that govern how definable properties interact with sets.

### Axiom 6: Axiom Schema of Separation (Comprehension)

This is Zermelo's surgical replacement for Unrestricted Comprehension. Instead of forming $\{x \mid \varphi(x)\}$ out of thin air, we may only *separate out* the elements satisfying $\varphi$ from an already-existing set $A$. Notice that we also allow finitely many auxiliary set **parameters** $p_1, \dots, p_k$ inside $\varphi$, so that properties like "$x \in p_1$" or "$x \subseteq p_1$" can be used freely.

> [!abstract] Definition: Axiom Schema of Separation (Comprehension)
> For every $\mathcal{L}_{\in}$-formula $\varphi(x, p_1, \dots, p_k)$ whose free variables are among $x, p_1, \dots, p_k$ (and in which the variables $A$ and $B$ do not occur free), the following sentence is an axiom:
> $$
> \forall p_1 \dots \forall p_k \forall A \exists B \forall x \, \Big(x \in B \leftrightarrow \big(x \in A \land \varphi(x, p_1, \dots, p_k)\big)\Big).
> $$

Why do we require that $B$ not occur free in $\varphi$? Because if $B$ appeared free inside $\varphi(x)$—say $\varphi(x) \equiv (x \notin B)$—then the axiom would say $\forall A \exists B \forall x \, (x \in B \leftrightarrow (x \in A \land x \notin B))$, which for any nonempty $A$ yields an immediate contradiction! The variable-freshness condition simply enforces that the defining property $\varphi$ cannot circularly refer to the very set $B$ being defined.

By Extensionality, for any fixed $A$ and parameters $\vec{p} = (p_1, \dots, p_k)$, the set $B$ is unique; we denote it by
$$
\{x \in A \mid \varphi(x, \vec{p})\}.
$$
Let us immediately verify how Separation resolves Russell's Paradox—turning a catastrophe into a clean, illuminating theorem of $\mathsf{ZF}$!

> [!theorem] Theorem 3.2.3 (No Universal Set)
> In $\mathsf{ZF}$ (using Separation alone), for every set $A$ there exists a set $B$ such that $B \notin A$. In particular, there is no universal set:
> $$
> \neg \exists V \forall x \, (x \in V).
> $$

**Proof:**
Let $A$ be any set. Apply the Axiom Schema of Separation to $A$ with the formula $\varphi(x) \equiv (x \notin x)$ to obtain the set
$$
B = \{x \in A \mid x \notin x\}.
$$
We claim that $B \notin A$. Suppose toward a contradiction that $B \in A$. Instantiating the defining biconditional of $B$ at $x = B$ yields
$$
B \in B \leftrightarrow (B \in A \land B \notin B).
$$
Since we assumed $B \in A$, the right-hand side is equivalent to $B \notin B$, giving $B \in B \leftrightarrow B \notin B$, a contradiction. Therefore $B \notin A$.

Finally, if a universal set $V$ existed with $\forall x \, (x \in V)$, then taking $A = V$ would produce a set $B$ with $B \notin V$, contradicting $\forall x \, (x \in V)$. $\blacksquare$

Look at what happened to Russell's Paradox: instead of breaking the theory, it transformed into a proof that *no set can contain everything*. Every set $A$ leaves something out! (Later, once we introduce the Axiom of Foundation, we will see that $x \notin x$ actually holds for *every* $x$, so the witness $B = \{x \in A \mid x \notin x\}$ turns out to be $A$ itself—proving $A \notin A$!)

### Axiom 7: Axiom Schema of Replacement

For roughly a decade after Zermelo's 1908 axiomatization, mathematicians worked with Extensionality, Empty Set, Pairing, Union, Power Set, Separation, and Infinity (so-called **Zermelo set theory**, $\mathsf{Z}$). Yet Abraham Fraenkel and Thoralf Skolem independently realized in 1922 that $\mathsf{Z}$ is too weak to build certain natural infinite sets that arise by *replacing* each element of an existing set with another set. For example, once we have the natural numbers $\omega = \{0, 1, 2, \dots\}$ in Chapter 4, consider the sequence of iterated power sets:
$$
\omega, \quad \mathcal{P}(\omega), \quad \mathcal{P}(\mathcal{P}(\omega)), \quad \mathcal{P}(\mathcal{P}(\mathcal{P}(\omega))), \quad \dots
$$
Each individual set in this list exists in $\mathsf{Z}$, yet surprisingly, $\mathsf{Z}$ cannot prove that the *collection* of all of them is a set! (Intuitively, $\mathsf{Z}$ has a model consisting only of the sets formed below stage $\omega + \omega$, where the sequence climbs right up to the ceiling of the model!)

The **Axiom Schema of Replacement** cures this limitation. It says that if a formula $\varphi(x, y, \vec{p})$ behaves like a *functional rule* on a set $A$—assigning to each $x \in A$ a *unique* set $y$—then the collection of all outputs $y$ is no "larger" than $A$ itself, and therefore must also be a set!

Let us use the standard abbreviation $\exists! y \, \psi(y)$ ("there exists a unique $y$ such that $\psi(y)$") for
$$
\exists y \, \Big(\psi(y) \land \forall z \, \big(\psi(z) \to z = y\big)\Big),
$$
and bounded quantifiers $\forall x \in A \, \theta$ for $\forall x \, (x \in A \to \theta)$ and $\exists x \in A \, \theta$ for $\exists x \, (x \in A \land \theta)$.

> [!abstract] Definition: Axiom Schema of Replacement
> For every $\mathcal{L}_{\in}$-formula $\varphi(x, y, p_1, \dots, p_k)$ whose free variables are among $x, y, p_1, \dots, p_k$ (and in which the variables $A$ and $B$ do not occur free), the following sentence is an axiom:
> $$
> \forall p_1 \dots \forall p_k \forall A \, \Bigg(\Big(\forall x \in A \exists! y \, \varphi(x, y, \vec{p})\Big) \to \exists B \forall y \, \Big(y \in B \leftrightarrow \exists x \in A \, \varphi(x, y, \vec{p})\Big)\Bigg).
> $$

By Extensionality, when the uniqueness hypothesis $\forall x \in A \exists! y \, \varphi(x, y, \vec{p})$ holds, the resulting image set $B$ is unique; writing $F(x)$ informally for the unique $y$ satisfying $\varphi(x, y, \vec{p})$, we denote this image set by $\{F(x) \mid x \in A\}$ or $\{y \mid \exists x \in A \, \varphi(x, y, \vec{p})\}$.

Notice a huge conceptual contrast with Separation: in Separation, you already have a pre-existing "bounding set" inside which the desired elements sit; in Replacement, the outputs $y$ can live arbitrarily high up in the cumulative hierarchy—you do *not* need to bound them in advance! That is precisely why Replacement will be indispensable in Chapter 7 when we prove the **Transfinite Recursion Theorem** and construct arbitrary von Neumann ordinals and cumulative stages $V_\alpha$.

Even better, Replacement is so strong that (together with the Empty Set axiom) it completely subsumes the Axiom Schema of Separation! Let us prove this remarkable logical dependency right now.

> [!theorem] Theorem 3.2.4 (Replacement Implies Separation)
> Every instance of the Axiom Schema of Separation is derivable from the Axiom of the Empty Set and the Axiom Schema of Replacement.

**Proof:**
Let $\psi(x, \vec{p})$ be any $\mathcal{L}_{\in}$-formula with free variables among $x, p_1, \dots, p_k$, and fix arbitrary parameters $\vec{p}$ and an arbitrary set $A$. We seek a set $B$ such that
$$
\forall x \, \big(x \in B \leftrightarrow (x \in A \land \psi(x, \vec{p}))\big).
$$
We argue by cases according to whether any element of $A$ satisfies $\psi(x, \vec{p})$:

- **Case 1: $\neg \exists a \in A \, \psi(a, \vec{p})$.** Take $B = \emptyset$ (which exists by the Axiom of the Empty Set). For every set $x$, $x \in \emptyset$ is false, and $x \in A \land \psi(x, \vec{p})$ is also false by our case assumption. Hence $x \in B \leftrightarrow (x \in A \land \psi(x, \vec{p}))$ holds for all $x$.

- **Case 2: $\exists a \in A \, \psi(a, \vec{p})$.** Fix a witness $a_0 \in A$ such that $\psi(a_0, \vec{p})$ holds. Consider the $\mathcal{L}_{\in}$-formula $\varphi(x, y, a_0, \vec{p})$ defined by
  $$
  \varphi(x, y, a_0, \vec{p}) :\equiv \big(\psi(x, \vec{p}) \land y = x\big) \lor \big(\neg \psi(x, \vec{p}) \land y = a_0\big).
  $$
  Intuitively, $\varphi$ defines the rule that leaves every "good" element $x \in A$ alone ($y = x$) and redirects every "bad" element $x \in A$ onto our chosen good element $a_0$ ($y = a_0$). Let us verify the functional hypothesis $\forall x \in A \exists! y \, \varphi(x, y, a_0, \vec{p})$:
  - If $\psi(x, \vec{p})$ holds, then the second disjunct of $\varphi$ is false for all $y$, so $\varphi(x, y, a_0, \vec{p}) \leftrightarrow y = x$, which is satisfied by the unique set $y = x$.
  - If $\neg \psi(x, \vec{p})$ holds, then the first disjunct is false for all $y$, so $\varphi(x, y, a_0, \vec{p}) \leftrightarrow y = a_0$, which is satisfied by the unique set $y = a_0$.

  Thus Replacement applies to $A$ with formula $\varphi(x, y, a_0, \vec{p})$, producing a set $B$ satisfying
  $$
  \forall y \, \big(y \in B \leftrightarrow \exists x \in A \, \varphi(x, y, a_0, \vec{p})\big).
  $$
  We verify that $B$ has the exact desired elements:
  - ($\Leftarrow$) Suppose $y \in A \land \psi(y, \vec{p})$. Taking $x = y \in A$, the first disjunct $\psi(y, \vec{p}) \land y = y$ holds, so $\varphi(y, y, a_0, \vec{p})$ holds, whence $y \in B$.
  - ($\Rightarrow$) Suppose $y \in B$. Then there exists $x \in A$ such that $\varphi(x, y, a_0, \vec{p})$. Either $\psi(x, \vec{p}) \land y = x$—in which case $y = x \in A$ and $\psi(y, \vec{p})$—or $\neg \psi(x, \vec{p}) \land y = a_0$—in which case, since $a_0 \in A$ and $\psi(a_0, \vec{p})$ by our choice of $a_0$, we again have $y \in A$ and $\psi(y, \vec{p})$.

In both cases, $\forall y \, (y \in B \leftrightarrow (y \in A \land \psi(y, \vec{p})))$ holds (and renaming the bound variable $y$ to $x$ yields the desired Separation instance). $\blacksquare$

Although Theorem 3.2.4 shows that Separation is logically redundant once Empty Set and Replacement are present (and in Problem 3.2.1 you will uncover even more redundancies!), we keep all nine standard axioms explicitly in our list of $\mathsf{ZF}$ both for historical clarity and because it is often illuminating to track *which* constructions require only Separation and which genuinely require the stronger engine of Replacement.

> [!figure] Figure Placeholder: Figure 3.2 - Separation vs. Replacement and Why Replacement Implies Separation
> *Compares bounded carving by Separation, cross-stage image collection by Replacement, and the witness-redirect construction proving Theorem 3.2.4 (Replacement $\Rightarrow$ Separation).*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch03 - Axiomatic Set Theory (ZFC)/fig_3_2_separation_vs_replacement/fig_3_2_separation_vs_replacement.webp`

## Axioms 8–9: Infinity and Foundation

### Axiom 8: Axiom of Infinity

Wait a moment: stop and test what sets we can actually prove exist using Axioms 1–7 alone! Starting from $\emptyset$, Pairing, Union, Power Set, Separation, and Replacement let us build finite sets of arbitrarily large finite size—and yet *every* set built by repeated applications of these operations to finite sets remains finite! (More precisely, the collection $V_\omega$ of all *hereditarily finite sets* is a model of Axioms 1–7 and Foundation, as we will appreciate in Chapters 4 and 7!) Without an explicit axiom guaranteeing at least one infinite set, we could never construct $\mathbb{N}$, let alone $\mathbb{R}$.

Recall our successor abbreviation $S(x) := x \cup \{x\}$. We call a set $I$ **inductive** if $\emptyset \in I$ and $I$ is closed under taking successors: $\forall x \, (x \in I \to S(x) \in I)$.

> [!abstract] Definition: Axiom of Infinity
> $$
> \exists I \, \Big(\emptyset \in I \land \forall x \, \big(x \in I \to S(x) \in I\big)\Big).
> $$

*(In pure primitive $\mathcal{L}_{\in}$ without abbreviations, this sentence expands completely to $\exists I \, \big(\exists e \, (e \in I \land \forall z \, (z \notin e)) \land \forall x \, (x \in I \to \exists y \, (y \in I \land \forall z \, (z \in y \leftrightarrow (z \in x \lor z = x))))\big)$.)*

Unlike Extensionality-backed axioms such as Empty Set or Power Set, the Axiom of Infinity does **not** specify a unique set $I$: if $I$ is inductive, then so is $I \cup \{\{\{\emptyset\}\}\}$ or any larger inductive set. In Chapter 4, we will unpack the Axiom of Infinity in complete detail, intersect all inductive subsets of $I$ to extract the unique *smallest* inductive set $\omega = \mathbb{N}$, and prove the Principle of Mathematical Induction directly from the axioms of $\mathsf{ZF}$!

### Axiom 9: Axiom of Foundation (Regularity)

Our final $\mathsf{ZF}$ axiom formalizes the core structural feature of the cumulative hierarchy: sets cannot loop back on themselves in membership cycles or descend forever into bottomless membership chains. Every nonempty set must contain a "bottom-most" element—an $\in$-minimal member that shares no elements with the set itself.

> [!abstract] Definition: Axiom of Foundation (Regularity)
> $$
> \forall A \, \Big(\exists x \, (x \in A) \to \exists x \, \big(x \in A \land \forall y \, (y \in x \to y \notin A)\big)\Big).
> $$

Once we define binary intersection $x \cap A$ just below, this axiom takes the crisp, memorable form:
$$
\forall A \, \big(A \neq \emptyset \to \exists x \in A \, (x \cap A = \emptyset)\big).
$$
Why does this capture the iterative hierarchy? Imagine $A$ is any nonempty set. Each element $x \in A$ was born at some stage of the hierarchy. Pick an element $x \in A$ of *minimal* birth stage. Then every member $y \in x$ was born at an even strictly earlier stage than $x$, so $y$ cannot belong to $A$ (otherwise $x$ wouldn't have minimal birth stage among elements of $A$)! Thus $x$ and $A$ are disjoint: $x \cap A = \emptyset$.

Let us immediately prove two striking consequences of Foundation.

> [!theorem] Theorem 3.2.5 (No Self-Membership and No 2-Cycles)
> In $\mathsf{ZF}$ (using Foundation and Pairing):
> 1. For every set $x$, $x \notin x$.
> 2. For all sets $x$ and $y$, we cannot have both $x \in y$ and $y \in x$.

**Proof:**
1. Suppose toward a contradiction that $x \in x$ for some set $x$. By Pairing, form the singleton $A = \{x\}$. Since $x \in A$, $A$ is nonempty, so the Axiom of Foundation guarantees an element $z \in A$ such that $\forall w \, (w \in z \to w \notin A)$. Because $x$ is the sole element of $A$, we must have $z = x$. Thus $\forall w \, (w \in x \to w \notin A)$. Instantiating at $w = x$ gives $x \in x \to x \notin A$. Since $x \in x$ by assumption, Modus Ponens yields $x \notin A$, contradicting $x \in A$. Therefore $x \notin x$.
2. Suppose toward a contradiction that $x \in y$ and $y \in x$ for some sets $x, y$. By Pairing, form $A = \{x, y\}$. Since $x \in A$, $A$ is nonempty, so Foundation yields an element $z \in A$ such that $\forall w \, (w \in z \to w \notin A)$. Since $z \in \{x, y\}$, either $z = x$ or $z = y$:
   - If $z = x$, instantiating at $w = y$ gives $y \in x \to y \notin A$. Since $y \in x$, we deduce $y \notin A$, contradicting $y \in \{x, y\} = A$.
   - If $z = y$, instantiating at $w = x$ gives $x \in y \to x \notin A$. Since $x \in y$, we deduce $x \notin A$, contradicting $x \in \{x, y\} = A$.

Both cases lead to a contradiction, so $\neg(x \in y \land y \in x)$. $\blacksquare$

Notice that the exact same strategy—applying Foundation to a finite set $\{x_0, x_1, \dots, x_{k-1}\}$—kills off $\in$-cycles of *every* finite length (you will prove this in Problem 3.2.2). Once we build $\omega$ in Chapter 4, Foundation will likewise rule out infinite descending membership chains $\dots \in x_2 \in x_1 \in x_0$ (via the set $\{x_n \mid n \in \omega\}$).

> [!note] Looking Ahead to Axiom 10 (The Axiom of Choice)
> Together, Axioms 1–9 constitute **Zermelo–Fraenkel Set Theory ($\mathsf{ZF}$)**. In Chapter 6, we will adjoin the tenth axiom—the **Axiom of Choice ($\mathsf{AC}$)**—yielding full **$\mathsf{ZFC}$**. Everything in Chapters 3, 4, and 5 (up to where we explicitly flag Choice!) will be developed purely in $\mathsf{ZF}$, so that you see with complete precision exactly where Choice is *not* needed and where it becomes essential.

## Intersection, Set Difference, and Boolean Set Algebra

Now let us put our axioms to work building the remaining fundamental operations on sets—and watch out for a famous trap with arbitrary intersections!

Suppose $\mathcal{F}$ is a **nonempty** family of sets (meaning $\exists A_0 \, (A_0 \in \mathcal{F})$). We want to form the **intersection** $\bigcap \mathcal{F}$ of all sets belonging to $\mathcal{F}$: the set of all $x$ that belong to *every* $A \in \mathcal{F}$. Can we prove that such a set exists in $\mathsf{ZF}$? YES—and we don't even need a new axiom, just Separation!

> [!theorem] Proposition 3.2.6 (Existence and Uniqueness of Arbitrary Intersections)
> For every nonempty set $\mathcal{F}$, there exists a unique set $W$ such that
> $$
> \forall x \, \big(x \in W \leftrightarrow \forall A \, (A \in \mathcal{F} \to x \in A)\big).
> $$

**Proof:**
Because $\mathcal{F}$ is nonempty, fix some set $A_0 \in \mathcal{F}$. Apply the Axiom Schema of Separation to $A_0$ with parameter $\mathcal{F}$ and formula $\varphi(x, \mathcal{F}) \equiv \forall A \, (A \in \mathcal{F} \to x \in A)$ to obtain the set
$$
W = \{x \in A_0 \mid \forall A \, (A \in \mathcal{F} \to x \in A)\}.
$$
We verify that $W$ satisfies the desired equivalence independently of the choice of $A_0$:
- ($\Rightarrow$) If $x \in W$, then by definition of $W$, $\forall A \, (A \in \mathcal{F} \to x \in A)$.
- ($\Leftarrow$) Suppose $\forall A \, (A \in \mathcal{F} \to x \in A)$. Since $A_0 \in \mathcal{F}$, instantiating at $A = A_0$ yields $x \in A_0$. Thus both $x \in A_0$ and $\forall A \, (A \in \mathcal{F} \to x \in A)$ hold, meaning $x \in W$.

Finally, uniqueness of $W$ follows immediately from the Axiom of Extensionality. $\blacksquare$

We denote this unique set by $\bigcap \mathcal{F}$ (for $\mathcal{F} \neq \emptyset$). Why did we insist that $\mathcal{F}$ be **nonempty**? Because if $\mathcal{F} = \emptyset$, the condition $\forall A \, (A \in \emptyset \to x \in A)$ is vacuously true for *every* set $x$—so $\bigcap \emptyset$ would have to be the universal set, which Theorem 3.2.3 just proved does not exist! We will verify this carefully in our first worked example below.

With arbitrary intersections in place (for nonempty families), we define all the standard Boolean operations using Pairing, Union, and Separation:

> [!abstract] Definition: Binary Intersection, Relative Complement, and Symmetric Difference
> For any sets $A$ and $B$:
> 1. **Binary intersection:** $A \cap B := \bigcap \{A, B\} = \{x \in A \mid x \in B\}$. We say $A$ and $B$ are **disjoint** if $A \cap B = \emptyset$.
> 2. **Relative complement (set difference):** $A \setminus B := \{x \in A \mid x \notin B\}$.
> 3. **Symmetric difference:** $A \triangle B := (A \setminus B) \cup (B \setminus A)$.

Every one of these sets exists and is unique in $\mathsf{ZF}$ by Pairing, Union, Separation, and Extensionality, with membership characterizations:
$$
\begin{aligned}
x \in A \cap B &\iff (x \in A \land x \in B), \\
x \in A \setminus B &\iff (x \in A \land x \notin B), \\
x \in A \triangle B &\iff \big((x \in A \land x \notin B) \lor (x \in B \land x \notin A)\big).
\end{aligned}
$$
Notice that in $\mathsf{ZF}$, there is no *absolute* complement $A^c = \{x \mid x \notin A\}$ (for if $A^c$ were a set, then $A \cup A^c$ would be the universal set $V$, contradicting Theorem 3.2.3!). Complement must always be taken *relative* to a fixed ambient set $X$, as $X \setminus A$.

Let us now prove the fundamental laws of Boolean set algebra, including both their finitary forms and their generalized forms for arbitrary families of sets.

> [!theorem] Theorem 3.2.7 (Boolean Set Algebra Laws)
> For all sets $A, B, C, X$ and every family of sets $\mathcal{F}$:
> 1. **Commutativity and Associativity:**
>    $$
>    A \cup B = B \cup A, \qquad A \cap B = B \cap A,
>    $$
>    $$
>    (A \cup B) \cup C = A \cup (B \cup C), \qquad (A \cap B) \cap C = A \cap (B \cap C).
>    $$
> 2. **Idempotence and Absorption:**
>    $$
>    A \cup A = A, \qquad A \cap A = A, \qquad A \cup (A \cap B) = A, \qquad A \cap (A \cup B) = A.
>    $$
> 3. **Binary Distributivity:**
>    $$
>    A \cap (B \cup C) = (A \cap B) \cup (A \cap C), \qquad A \cup (B \cap C) = (A \cup B) \cap (A \cup C).
>    $$
> 4. **Generalized Distributivity of $\cap$ over $\bigcup$:** The collection $\mathcal{G} = \{A \cap B \mid B \in \mathcal{F}\}$ is a set, and
>    $$
>    A \cap \bigcup \mathcal{F} = \bigcup \{A \cap B \mid B \in \mathcal{F}\}.
>    $$
> 5. **Binary De Morgan's Laws:**
>    $$
>    X \setminus (A \cup B) = (X \setminus A) \cap (X \setminus B), \qquad X \setminus (A \cap B) = (X \setminus A) \cup (X \setminus B).
>    $$

**Proof:**
Each identity in (1), (2), (3), and (5) follows directly from Extensionality and the corresponding propositional tautology from Chapter 1. Let us illustrate the exact method on the second distributive law in (3) and the first De Morgan law in (5), and then give the full proof of (4).

For $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$, let $x$ be an arbitrary set. Then:
$$
\begin{aligned}
x \in A \cup (B \cap C) &\iff x \in A \lor (x \in B \land x \in C) \\
&\iff (x \in A \lor x \in B) \land (x \in A \lor x \in C) \\
&\iff x \in (A \cup B) \cap (A \cup C),
\end{aligned}
$$
so equality holds by Extensionality. (The remaining identities in (1)–(3) follow identically from commutativity, associativity, idempotence, absorption, and distributivity of $\lor$ and $\land$.)

For $X \setminus (A \cup B) = (X \setminus A) \cap (X \setminus B)$, let $x$ be any set:
$$
\begin{aligned}
x \in X \setminus (A \cup B) &\iff x \in X \land \neg(x \in A \lor x \in B) \\
&\iff x \in X \land (x \notin A \land x \notin B) \\
&\iff (x \in X \land x \notin A) \land (x \in X \land x \notin B) \\
&\iff x \in (X \setminus A) \cap (X \setminus B),
\end{aligned}
$$
and the second law in (5) follows identically using $\neg(P \land Q) \leftrightarrow (\neg P \lor \neg Q)$.

Now let us prove (4) with complete care! First, why does $\mathcal{G} = \{A \cap B \mid B \in \mathcal{F}\}$ even exist as a set in $\mathsf{ZF}$? Notice that for every $B \in \mathcal{F}$, $A \cap B \subseteq A$, so $A \cap B \in \mathcal{P}(A)$. Hence we can form $\mathcal{G}$ using Power Set and Separation alone (without even invoking Replacement!):
$$
\mathcal{G} = \{Y \in \mathcal{P}(A) \mid \exists B \in \mathcal{F} \, (Y = A \cap B)\}.
$$
(Alternatively, Replacement applied to $\mathcal{F}$ with $\varphi(B, Y, A) \equiv (Y = A \cap B)$ produces $\mathcal{G}$ directly.) Now let $x$ be an arbitrary set. We have:
$$
\begin{aligned}
x \in A \cap \bigcup \mathcal{F} &\iff x \in A \land \exists B \, (B \in \mathcal{F} \land x \in B) \\
&\iff \exists B \, (B \in \mathcal{F} \land x \in A \land x \in B) \\
&\iff \exists B \, (B \in \mathcal{F} \land x \in A \cap B) \\
&\iff \exists Y \, (Y \in \mathcal{G} \land x \in Y) \\
&\iff x \in \bigcup \mathcal{G}.
\end{aligned}
$$
In the second step, pulling $x \in A$ inside $\exists B$ is valid in first-order logic because $B$ is not free in $x \in A$; in the fourth step, if $B \in \mathcal{F}$ and $x \in A \cap B$, take $Y = A \cap B \in \mathcal{G}$, and conversely if $Y \in \mathcal{G}$ and $x \in Y$, then $Y = A \cap B$ for some $B \in \mathcal{F}$. By Extensionality, $A \cap \bigcup \mathcal{F} = \bigcup \{A \cap B \mid B \in \mathcal{F}\}$. $\blacksquare$

Let us now work through two rich examples that exercise Power Set, Separation, Extensionality, and Generalized De Morgan's Laws at full rigor.

> [!example] Example: Iterated Power Sets of $\emptyset$ and the Nonexistence of $\bigcap \emptyset$
> 1. Prove in $\mathsf{ZF}$ that $\mathcal{P}(\emptyset) = \{\emptyset\}$ and $\mathcal{P}(\mathcal{P}(\emptyset)) = \{\emptyset, \{\emptyset\}\}$, and verify that $\emptyset \neq \{\emptyset\}$.
> 2. Prove rigorously in $\mathsf{ZF}$ that there is no set $W$ satisfying $\forall x \, \big(x \in W \leftrightarrow \forall A \, (A \in \emptyset \to x \in A)\big)$—that is, $\bigcap \emptyset$ does not exist as a set.

**Solution:**
1. To prove $\mathcal{P}(\emptyset) = \{\emptyset\}$, let $B$ be an arbitrary set. We show $B \subseteq \emptyset \iff B = \emptyset$:
   - ($\Leftarrow$) If $B = \emptyset$, then $B \subseteq \emptyset$ holds trivially.
   - ($\Rightarrow$) Suppose $B \subseteq \emptyset$. If there existed $x \in B$, then $x \in \emptyset$, impossible. Thus $\forall x \, (x \notin B)$, so $B = \emptyset$ by Proposition 3.2.1 (Extensionality).
   
   Therefore $B \in \mathcal{P}(\emptyset) \iff B \subseteq \emptyset \iff B = \emptyset \iff B \in \{\emptyset\}$, whence $\mathcal{P}(\emptyset) = \{\emptyset\}$ by Extensionality.

   Next, we verify $\emptyset \neq \{\emptyset\}$: we have $\emptyset \in \{\emptyset\}$ while $\emptyset \notin \emptyset$, so by Extensionality (via (E4)), $\emptyset \neq \{\emptyset\}$.

   Now to prove $\mathcal{P}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$, let $B$ be any set. We show $B \subseteq \{\emptyset\} \iff (B = \emptyset \lor B = \{\emptyset\})$:
   - ($\Leftarrow$) Both $\emptyset \subseteq \{\emptyset\}$ and $\{\emptyset\} \subseteq \{\emptyset\}$ hold immediately.
   - ($\Rightarrow$) Suppose $B \subseteq \{\emptyset\}$. Consider two cases: either $\emptyset \in B$ or $\emptyset \notin B$.
     - If $\emptyset \notin B$, can $B$ have any element $x$? If $x \in B$, then since $B \subseteq \{\emptyset\}$, we get $x \in \{\emptyset\}$, so $x = \emptyset$, contradicting $\emptyset \notin B$. Hence $\forall x \, (x \notin B)$, so $B = \emptyset$.
     - If $\emptyset \in B$, then $\{\emptyset\} \subseteq B$. Combined with our assumption $B \subseteq \{\emptyset\}$, double inclusion (Extensionality) yields $B = \{\emptyset\}$.
   
   Thus $B \in \mathcal{P}(\mathcal{P}(\emptyset)) \iff B \in \{\emptyset, \{\emptyset\}\}$, so $\mathcal{P}(\mathcal{P}(\emptyset)) = \{\emptyset, \{\emptyset\}\}$ by Extensionality.

2. Suppose toward a contradiction that there exists a set $W$ such that
   $$
   \forall x \, \big(x \in W \leftrightarrow \forall A \, (A \in \emptyset \to x \in A)\big).
   $$
   Let $x$ be an arbitrary set. For every set $A$, the antecedent $A \in \emptyset$ is false, so the implication $A \in \emptyset \to x \in A$ is vacuously true. By Generalization, $\forall A \, (A \in \emptyset \to x \in A)$ holds. Applying our assumed biconditional for $W$, we deduce $x \in W$. Since $x$ was arbitrary, Generalization gives $\forall x \, (x \in W)$, meaning $W$ is a universal set—directly contradicting Theorem 3.2.3! Therefore no such set $W$ exists. $\blacksquare$

> [!example] Example: Proving a Generalized De Morgan Law
> Let $X$ be any set and let $\mathcal{F}$ be any **nonempty** family of sets.
> 1. Justify why $\mathcal{H} = \{X \setminus A \mid A \in \mathcal{F}\}$ is a legitimate, nonempty set in $\mathsf{ZF}$ (without even needing Replacement).
> 2. Prove the Generalized De Morgan Law:
>    $$
>    X \setminus \bigcup \mathcal{F} = \bigcap \{X \setminus A \mid A \in \mathcal{F}\}.
>    $$
> 3. Explain precisely why the hypothesis $\mathcal{F} \neq \emptyset$ cannot be omitted.

**Solution:**
1. For every $A \in \mathcal{F}$, we have $X \setminus A \subseteq X$, so $X \setminus A \in \mathcal{P}(X)$. By Power Set and Separation,
   $$
   \mathcal{H} := \{Y \in \mathcal{P}(X) \mid \exists A \in \mathcal{F} \, (Y = X \setminus A)\}
   $$
   is a legitimate set in $\mathsf{ZF}$. Moreover, since $\mathcal{F}$ is nonempty, there exists some $A_0 \in \mathcal{F}$; then $X \setminus A_0 \in \mathcal{H}$, so $\mathcal{H}$ is nonempty. Consequently, by Proposition 3.2.6, the intersection $\bigcap \mathcal{H}$ exists as a set in $\mathsf{ZF}$.

2. Let $x$ be an arbitrary set. Using the defining properties of set difference, arbitrary union, and arbitrary intersection (together with the quantifier negation equivalence $\neg \exists A \, \psi(A) \leftrightarrow \forall A \, \neg \psi(A)$ from Chapter 2), we compute:
   $$
   \begin{aligned}
   x \in X \setminus \bigcup \mathcal{F} &\iff x \in X \land \neg \exists A \, (A \in \mathcal{F} \land x \in A) \\
   &\iff x \in X \land \forall A \, \big(A \in \mathcal{F} \to x \notin A\big) \\
   &\iff \forall A \, \big(A \in \mathcal{F} \to (x \in X \land x \notin A)\big) \\
   &\iff \forall A \, \big(A \in \mathcal{F} \to x \in X \setminus A\big) \\
   &\iff \forall Y \, \big(Y \in \mathcal{H} \to x \in Y\big) \\
   &\iff x \in \bigcap \mathcal{H}.
   \end{aligned}
   $$
   Wait—pause and inspect the third equivalence! Let us verify BOTH directions carefully, because this is exactly where $\mathcal{F} \neq \emptyset$ enters!
   - ($\Rightarrow$) If $x \in X$ and $\forall A \, (A \in \mathcal{F} \to x \notin A)$, then for any $A \in \mathcal{F}$ we have both $x \in X$ and $x \notin A$.
   - ($\Leftarrow$) Suppose $\forall A \, (A \in \mathcal{F} \to (x \in X \land x \notin A))$. We immediately get $\forall A \, (A \in \mathcal{F} \to x \notin A)$. How do we deduce $x \in X$? Because $\mathcal{F} \neq \emptyset$, pick a witness $A_0 \in \mathcal{F}$! Instantiating at $A = A_0$ gives $x \in X \land x \notin A_0$, hence $x \in X$!

   By Extensionality, $X \setminus \bigcup \mathcal{F} = \bigcap \mathcal{H} = \bigcap \{X \setminus A \mid A \in \mathcal{F}\}$.

3. If $\mathcal{F} = \emptyset$, then the left-hand side is $X \setminus \bigcup \emptyset = X \setminus \emptyset = X$, a perfectly well-defined set. Meanwhile, $\mathcal{H} = \{X \setminus A \mid A \in \emptyset\} = \emptyset$, so the right-hand side becomes $\bigcap \emptyset$, which does not exist as a set in $\mathsf{ZF}$ (and even if we restricted intersections to subsets of $X$, the equivalence in step 3 above would break down for $x \notin X$ without a witness $A_0 \in \mathcal{F}$). Thus $\mathcal{F} \neq \emptyset$ is genuinely indispensable! $\blacksquare$

## 3.2 Exercises

### Problem 3.2.1: Interdependence Among the $\mathsf{ZF}$ Axioms

> [!abstract] Problem Statement
> In Theorem 3.2.4, we proved that Empty Set and Replacement imply Separation. Explore two further logical dependencies among our axioms:
> 1. Prove that in standard first-order logic (where the logical theorem $\exists A \, (A = A)$ holds because structures have nonempty domains), the Axiom of the Empty Set is derivable from the Axiom Schema of Separation alone.
> 2. Prove that the Axiom of Pairing is derivable from the Axioms of Extensionality, Empty Set, Power Set, and the Axiom Schema of Replacement. (Make sure your proof uses no abbreviations whose existence relies on Pairing!)

### Problem 3.2.2: Eliminating Arbitrary Finite $\in$-Cycles

> [!abstract] Problem Statement
> Fix any positive integer $k \ge 1$ in the metalanguage. Prove in $\mathsf{ZF}$ (using Foundation, Pairing, and Union) that there do not exist sets $x_0, x_1, \dots, x_{k-1}$ such that
> $$
> x_0 \in x_1 \in \dots \in x_{k-1} \in x_0.
> $$

### Problem 3.2.3: Power Sets and Binary Operations

> [!abstract] Problem Statement
> Let $A$ and $B$ be arbitrary sets. Prove in $\mathsf{ZF}$:
> 1. $\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$.
> 2. $\mathcal{P}(A) \cup \mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$.
> 3. $\mathcal{P}(A) \cup \mathcal{P}(B) = \mathcal{P}(A \cup B)$ if and only if $A \subseteq B$ or $B \subseteq A$.

### Problem 3.2.4: The Boolean Ring Structure of $(\mathcal{P}(X), \triangle, \cap)$

> [!abstract] Problem Statement
> Recall that the symmetric difference of two sets is $A \triangle B := (A \setminus B) \cup (B \setminus A)$. Prove in $\mathsf{ZF}$ that for all sets $A, B, C$:
> 1. $A \triangle B = (A \cup B) \setminus (A \cap B)$.
> 2. $(A \triangle B) \triangle C = A \triangle (B \triangle C)$.
> 3. $A \cap (B \triangle C) = (A \cap B) \triangle (A \cap C)$.
> 4. $A \triangle \emptyset = A$ and $A \triangle A = \emptyset$.
>
> Conclude that for every set $X$, the operations $\triangle$ (as "addition") and $\cap$ (as "multiplication") make $\mathcal{P}(X)$ a commutative ring with additive identity $\emptyset$, multiplicative identity $X$, and in which every element satisfies $A \cap A = A$ and $A \triangle A = \emptyset$ (a *Boolean ring*).

### Problem 3.2.5: Interaction Between Union and Power Set

> [!abstract] Problem Statement
> Let $A$ and $\mathcal{F}$ be arbitrary sets. Prove in $\mathsf{ZF}$:
> 1. $\bigcup \mathcal{P}(A) = A$.
> 2. $\mathcal{F} \subseteq \mathcal{P}(\bigcup \mathcal{F})$.
> 3. Characterize precisely when equality $\mathcal{F} = \mathcal{P}(\bigcup \mathcal{F})$ holds—that is, find a clean necessary and sufficient condition on $\mathcal{F}$ and prove the equivalence. (Test your characterization on $\mathcal{F} = \emptyset$ and $\mathcal{F} = \{\emptyset\}$!)

### Problem 3.2.6: Generalized Distributivity of $\cup$ and the Second De Morgan Law

> [!abstract] Problem Statement
> Let $X$ be any set and let $\mathcal{F}$ be any nonempty family of sets.
> 1. Prove that $\mathcal{U} = \{X \cup A \mid A \in \mathcal{F}\}$ exists as a nonempty set in $\mathsf{ZF}$ *without* invoking the Axiom Schema of Replacement.
> 2. Prove that $X \cup \bigcap \mathcal{F} = \bigcap \{X \cup A \mid A \in \mathcal{F}\}$.
> 3. Prove the second Generalized De Morgan Law:
>    $$
>    X \setminus \bigcap \mathcal{F} = \bigcup \{X \setminus A \mid A \in \mathcal{F}\}.
>    $$

---

# 3.3 Ordered Pairs, Cartesian Products, and Relations

Stop and notice a glaring omission in the set-theoretic toolkit we have built so far: **sets have no notion of order**. By the Axiom of Extensionality (and Lemma 3.2.2), $\{a, b\} = \{b, a\}$ for all sets $a$ and $b$. Yet almost every branch of mathematics depends essentially on *ordered* data—coordinates $(x, y)$ in the plane, directed edges in a graph, asymmetric relations like "$x$ is less than $y$," and input–output pairs $(a, f(a))$ defining a function.

We face a classic foundational crossroads: should we enlarge our language $\mathcal{L}_{\in}$ with a brand-new primitive notion of "ordered pair" and add new axioms governing it, or can we *encode* order purely out of unordered sets using the axioms of $\mathsf{ZF}$ we already have? In 1914 Norbert Wiener showed that encoding is possible, and in 1921 Kazimierz Kuratowski discovered an astonishingly sleek encoding that has been the universal standard ever since.

## Kuratowski's Ordered Pair

What is the *only* mathematical property we actually need an ordered pair $(a, b)$ to satisfy? Think about it: we do not care what $(a, b)$ "looks like" internally as a set, as long as it uniquely remembers which element came *first* and which came *second*—that is, as long as two ordered pairs are equal if and only if their first coordinates agree and their second coordinates agree:
$$
(a, b) = (c, d) \iff (a = c \land b = d).
$$
Why doesn't the unordered pair $\{a, b\}$ work? Because $\{a, b\}$ forgets which element was listed first! How can we tag one of the two elements as the "first coordinate" using nothing but braces? Simple: drop a singleton $\{a\}$ into the box alongside $\{a, b\}$!

> [!abstract] Definition: Kuratowski Ordered Pair
> For any sets $a$ and $b$, the **(Kuratowski) ordered pair** $(a, b)$ is defined by
> $$
> (a, b) := \big\{\{a\}, \{a, b\}\big\}.
> $$
> We call $a$ the **first coordinate** and $b$ the **second coordinate** of $(a, b)$.

Let us check right away that $(a, b)$ exists and is unique in $\mathsf{ZF}$: given sets $a$ and $b$, the Axiom of Pairing yields the unique sets $\{a\} = \{a, a\}$ and $\{a, b\}$, and applying Pairing a second time to $\{a\}$ and $\{a, b\}$ produces the unique set $\{\{a\}, \{a, b\}\}$. Notice what happens in the degenerate case $a = b$: then $\{a, b\} = \{a\}$, so $(a, a) = \{\{a\}, \{a\}\} = \{\{a\}\}$ has just one element! Does this collapse break the characteristic property? Let us check with total rigor.

> [!theorem] Theorem 3.3.1 (Characteristic Property of Kuratowski Ordered Pairs)
> For all sets $a, b, c, d$,
> $$
> (a, b) = (c, d) \iff (a = c \land b = d).
> $$

**Proof:**
The backward implication ($\Leftarrow$) is immediate by equality substitution (E4): if $a = c$ and $b = d$, then $\{\{a\}, \{a, b\}\} = \{\{c\}, \{c, d\}\}$.

For the forward implication ($\Rightarrow$), assume $(a, b) = (c, d)$, meaning
$$
\big\{\{a\}, \{a, b\}\big\} = \big\{\{c\}, \{c, d\}\big\}.
$$
We divide cleanly into two exhaustive cases based on whether $a = b$ or $a \neq b$:

- **Case 1: $a = b$.** Then $\{a, b\} = \{a\}$, so $(a, b) = \{\{a\}\}$. Our hypothesis becomes
  $$
  \big\{\{a\}\big\} = \big\{\{c\}, \{c, d\}\big\}.
  $$
  Since $\{c\} \in \{\{c\}, \{c, d\}\} = \{\{a\}\}$ and $\{c, d\} \in \{\{c\}, \{c, d\}\} = \{\{a\}\}$, both elements on the right must equal $\{a\}$:
  $$
  \{c\} = \{a\} \qquad \text{and} \qquad \{c, d\} = \{a\}.
  $$
  From $\{c\} = \{a\}$, Lemma 3.2.2 gives $c = a$. From $\{c, d\} = \{a\}$, we have $d \in \{c, d\} = \{a\}$, so $d = a$. Since $a = b$, we obtain $b = d$ as well. Hence $a = c \land b = d$.

- **Case 2: $a \neq b$.** First observe that $\{a\} \neq \{a, b\}$, because $b \in \{a, b\}$ whereas $b \notin \{a\}$. Next we show that $c \neq d$: for if $c = d$, then $\{\{a\}, \{a, b\}\} = \{\{c\}\}$, which forces $\{a\} = \{c\}$ and $\{a, b\} = \{c\}$, implying $\{a\} = \{a, b\}$—a contradiction! Thus $c \neq d$, and therefore $\{c\} \neq \{c, d\}$.

  Now, since $\{a\} \in \{\{a\}, \{a, b\}\} = \{\{c\}, \{c, d\}\}$, either $\{a\} = \{c\}$ or $\{a\} = \{c, d\}$. Could $\{a\} = \{c, d\}$? If so, then both $c \in \{a\}$ and $d \in \{a\}$, forcing $c = a$ and $d = a$, hence $c = d$—contradicting $c \neq d$! Therefore we must have $\{a\} = \{c\}$, which gives $a = c$ by Lemma 3.2.2.

  Finally, since $\{a, b\} \in \{\{c\}, \{c, d\}\}$, either $\{a, b\} = \{c\}$ or $\{a, b\} = \{c, d\}$. We cannot have $\{a, b\} = \{c\}$, because $\{c\} = \{a\}$ whereas $\{a, b\} \neq \{a\}$. Thus $\{a, b\} = \{c, d\}$. Since $b \in \{a, b\} = \{c, d\}$, either $b = c$ or $b = d$. Because $c = a$ and $a \neq b$, we have $b \neq c$, leaving $b = d$. Hence $a = c \land b = d$.

In both cases, $a = c$ and $b = d$. $\blacksquare$

Pause and check what axioms we used in Theorem 3.3.1: **only Extensionality and Pairing**! Kuratowski's definition does not even rely on Foundation (unlike the shorter candidate $\{a, \{a, b\}\}$ that you will dissect in Problem 3.3.2). From this moment onward, we almost never need to unpack $(a, b)$ back into $\{\{a\}, \{a, b\}\}$—except when proving that collections of ordered pairs actually exist as sets in $\mathsf{ZF}$!

## Cartesian Products in $\mathsf{ZF}$

Given two sets $A$ and $B$, we want to form their **Cartesian product** $A \times B$, the set of all ordered pairs $(a, b)$ with $a \in A$ and $b \in B$. Wait: *how do we know $A \times B$ is actually a set in $\mathsf{ZF}$?* Remember, we cannot invoke Unrestricted Comprehension! To apply the Axiom Schema of Separation, we must first exhibit an already-existing bounding set that contains every ordered pair $(a, b)$ with $a \in A$ and $b \in B$. Where do Kuratowski pairs live?

Look at the internal nesting of $(a, b) = \{\{a\}, \{a, b\}\}$:
1. Both $a$ and $b$ belong to $A \cup B$.
2. Therefore $\{a\} \subseteq A \cup B$ and $\{a, b\} \subseteq A \cup B$, which means $\{a\} \in \mathcal{P}(A \cup B)$ and $\{a, b\} \in \mathcal{P}(A \cup B)$.
3. Consequently, $(a, b) = \{\{a\}, \{a, b\}\} \subseteq \mathcal{P}(A \cup B)$, which means $(a, b) \in \mathcal{P}(\mathcal{P}(A \cup B))$!

What an elegant bound! Two applications of Power Set on $A \cup B$ trap every single ordered pair from $A$ and $B$, allowing Separation to carve out $A \times B$ cleanly—without even needing Replacement!

> [!theorem] Theorem 3.3.2 (Existence and Uniqueness of Cartesian Products)
> For all sets $A$ and $B$, there exists a unique set $P$ such that
> $$
> \forall z \, \Big(z \in P \leftrightarrow \exists a \in A \exists b \in B \, \big(z = (a, b)\big)\Big).
> $$

**Proof:**
Given sets $A$ and $B$, Union and Pairing guarantee the set $A \cup B$, and applying the Axiom of Power Set twice yields $\mathcal{P}(\mathcal{P}(A \cup B))$. Apply the Axiom Schema of Separation to $\mathcal{P}(\mathcal{P}(A \cup B))$ with parameters $A, B$ to form the set
$$
P := \big\{z \in \mathcal{P}(\mathcal{P}(A \cup B)) \mid \exists a \in A \exists b \in B \, (z = (a, b))\big\}.
$$
We verify that $P$ satisfies the required biconditional for every set $z$:
- ($\Rightarrow$) If $z \in P$, then by definition of $P$, there exist $a \in A$ and $b \in B$ with $z = (a, b)$.
- ($\Leftarrow$) Suppose $z = (a, b) = \{\{a\}, \{a, b\}\}$ for some $a \in A$ and $b \in B$. Then $a \in A \cup B$ and $b \in A \cup B$, so both $\{a\} \subseteq A \cup B$ and $\{a, b\} \subseteq A \cup B$. By definition of the power set, $\{a\} \in \mathcal{P}(A \cup B)$ and $\{a, b\} \in \mathcal{P}(A \cup B)$. Hence every element of $z = \{\{a\}, \{a, b\}\}$ belongs to $\mathcal{P}(A \cup B)$, meaning $z \subseteq \mathcal{P}(A \cup B)$, i.e., $z \in \mathcal{P}(\mathcal{P}(A \cup B))$. Together with $\exists a \in A \exists b \in B \, (z = (a, b))$, this places $z \in P$.

Uniqueness of $P$ follows immediately from the Axiom of Extensionality. $\blacksquare$

We denote this unique set by $A \times B$ and call it the **Cartesian product** of $A$ and $B$. Observe an immediate boundary fact: $A \times B = \emptyset$ if and only if $A = \emptyset$ or $B = \emptyset$ (for if $a \in A$ and $b \in B$, then $(a, b) \in A \times B$, so $A \times B \neq \emptyset$; conversely, if either $A$ or $B$ is empty, no $(a, b)$ can satisfy $a \in A \land b \in B$). Also notice that in general $A \times B \neq B \times A$ whenever $A, B$ are nonempty and $A \neq B$.

## Binary Relations, Domain, Range, Inverse, and Composition

With ordered pairs and Cartesian products solidly rooted in $\mathsf{ZF}$, we can now formalize the concept of a **relation**. Intuitively, a binary relation (like "is less than," "divides," or "is perpendicular to") links certain inputs $a$ to certain outputs $b$. In extensional set theory, we identify a relation directly with the set of all ordered pairs $(a, b)$ for which the relation holds!

> [!abstract] Definition: Binary Relation
> A set $R$ is called a **(binary) relation** if every element of $R$ is an ordered pair:
> $$
> \forall z \in R \exists a \exists b \, \big(z = (a, b)\big).
> $$
> Given sets $A$ and $B$, a **relation from $A$ to $B$** is any subset $R \subseteq A \times B$, and a **relation on $A$** is any subset $R \subseteq A \times A$. We commonly write $a \mathrel{R} b$ as infix shorthand for $(a, b) \in R$.

Notice how flexible that first definition is: a binary relation $R$ does not even need to come packaged with pre-specified ambient sets $A$ and $B$! Given *any* binary relation $R$, we naturally want to extract its **domain** (the set of all first coordinates), its **range** (the set of all second coordinates), and its **field** (the union of its domain and range). Wait—if we aren't given ambient sets $A$ and $B$ in advance, how do we know $\mathrm{dom}(R)$ and $\mathrm{ran}(R)$ are sets in $\mathsf{ZF}$?

Look again at Kuratowski's pair $(a, b) = \{\{a\}, \{a, b\}\}$! If $(a, b) \in R$, then peeling off one layer of braces via Union puts $\{a\} \in \bigcup R$ and $\{a, b\} \in \bigcup R$; peeling off a second layer of braces puts BOTH $a \in \bigcup \bigcup R$ and $b \in \bigcup \bigcup R$! Thus $\bigcup \bigcup R$ serves as a universal bounding set for all coordinates occurring anywhere in $R$!

> [!theorem] Proposition 3.3.3 (Existence of Domain, Range, and Field)
> For every binary relation $R$, there exist unique sets $\mathrm{dom}(R)$, $\mathrm{ran}(R)$, and $\mathrm{fld}(R)$ characterized by:
> $$
> \begin{aligned}
> a \in \mathrm{dom}(R) &\iff \exists b \, \big((a, b) \in R\big), \\
> b \in \mathrm{ran}(R) &\iff \exists a \, \big((a, b) \in R\big), \\
> x \in \mathrm{fld}(R) &\iff x \in \mathrm{dom}(R) \lor x \in \mathrm{ran}(R).
> \end{aligned}
> $$

**Proof:**
Given a binary relation $R$, applying the Axiom of Union twice yields the set $U := \bigcup \bigcup R$. Suppose $(a, b) \in R$. Since $(a, b) = \{\{a\}, \{a, b\}\}$ and $\{a, b\} \in (a, b) \in R$, we have $\{a, b\} \in \bigcup R$. Since $a \in \{a, b\}$ and $b \in \{a, b\}$, applying the definition of union a second time gives $a \in \bigcup \bigcup R = U$ and $b \in \bigcup \bigcup R = U$.

Consequently, we may apply the Axiom Schema of Separation to $U$ to form:
$$
\begin{aligned}
\mathrm{dom}(R) &:= \{a \in U \mid \exists b \, ((a, b) \in R)\}, \\
\mathrm{ran}(R) &:= \{b \in U \mid \exists a \, ((a, b) \in R)\},
\end{aligned}
$$
and then define $\mathrm{fld}(R) := \mathrm{dom}(R) \cup \mathrm{ran}(R)$ via Pairing and Union. By our observation above, any $a$ with $\exists b \, ((a, b) \in R)$ automatically lies in $U$ (and similarly for $b$), so both equivalences hold without restriction. Uniqueness follows from Extensionality. $\blacksquare$

Observe an immediate bonus of Proposition 3.3.3: every binary relation $R$ satisfies $R \subseteq \mathrm{dom}(R) \times \mathrm{ran}(R)$! This makes it effortless to justify two fundamental operations on relations—**inversion** and **composition**—strictly inside $\mathsf{ZF}$.

> [!abstract] Definition: Inverse Relation and Composition of Relations
> Let $R$ and $S$ be binary relations.
> 1. The **inverse (or converse) relation** $R^{-1}$ is the set
>    $$
>    R^{-1} := \big\{z \in \mathrm{ran}(R) \times \mathrm{dom}(R) \mid \exists a \exists b \, \big(z = (b, a) \land (a, b) \in R\big)\big\}.
>    $$
>    Thus $(b, a) \in R^{-1} \iff (a, b) \in R$.
> 2. The **composition** $S \circ R$ (read "$S$ following $R$" or "$S$ composed with $R$") is the set
>    $$
>    S \circ R := \big\{z \in \mathrm{dom}(R) \times \mathrm{ran}(S) \mid \exists a \exists c \, \big(z = (a, c) \land \exists b \, ((a, b) \in R \land (b, c) \in S)\big)\big\}.
>    $$
>    Thus $(a, c) \in S \circ R \iff \exists b \, \big((a, b) \in R \land (b, c) \in S\big)$.

Both $R^{-1}$ and $S \circ R$ exist and are unique in $\mathsf{ZF}$ by Proposition 3.3.3, Theorem 3.3.2, Separation, and Extensionality.

> [!warning] Convention Check on Composition Order ($S \circ R$)
> Be attentive to the right-to-left order in $S \circ R$: to move from $a$ to $c$ via $S \circ R$, we *first* travel from $a$ to an intermediate element $b$ via $R$, and *then* travel from $b$ to $c$ via $S$. We adopt this right-to-left convention deliberately so that in Section 3.5, when $f: A \to B$ and $g: B \to C$ are functions viewed as relations, their relation composition $g \circ f$ coincides *exactly* with standard function composition $(g \circ f)(a) = g(f(a))$!

Does composing three relations depend on how we group the parentheses? Let us prove rigorously that relation composition is associative.

> [!theorem] Theorem 3.3.4 (Associativity of Relation Composition)
> For all binary relations $R$, $S$, and $T$,
> $$
> (T \circ S) \circ R = T \circ (S \circ R).
> $$

**Proof:**
Both $(T \circ S) \circ R$ and $T \circ (S \circ R)$ are binary relations (sets of ordered pairs). Thus, by Extensionality, it suffices to verify that an arbitrary ordered pair $(a, d)$ belongs to $(T \circ S) \circ R$ if and only if it belongs to $T \circ (S \circ R)$. Indeed, unpacking the definition of composition step by step yields:
$$
\begin{aligned}
(a, d) \in (T \circ S) \circ R &\iff \exists b \, \big((a, b) \in R \land (b, d) \in T \circ S\big) \\
&\iff \exists b \, \Big((a, b) \in R \land \exists c \, \big((b, c) \in S \land (c, d) \in T\big)\Big) \\
&\iff \exists b \exists c \, \big((a, b) \in R \land (b, c) \in S \land (c, d) \in T\big) \\
&\iff \exists c \exists b \, \big((a, b) \in R \land (b, c) \in S \land (c, d) \in T\big) \\
&\iff \exists c \, \Big(\exists b \, \big((a, b) \in R \land (b, c) \in S\big) \land (c, d) \in T\Big) \\
&\iff \exists c \, \big((a, c) \in S \circ R \land (c, d) \in T\big) \\
&\iff (a, d) \in T \circ (S \circ R).
\end{aligned}
$$
Every quantifier manipulation above is a valid first-order equivalence from Chapter 2 (since $c$ is not free in $(a, b) \in R$ and $b$ is not free in $(c, d) \in T$). By Extensionality, $(T \circ S) \circ R = T \circ (S \circ R)$. $\blacksquare$

Let us consolidate these ideas with two concrete worked examples.

> [!example] Example: Constructing a Concrete Cartesian Product Inside $\mathcal{P}(\mathcal{P}(A \cup B))$
> Let $A = \{\emptyset\}$ and $B = \{\emptyset, \{\emptyset\}\}$.
> 1. Write out the elements of $A \times B$ explicitly as pure sets using Kuratowski's definition of ordered pair.
> 2. Compute $A \cup B$ and $\mathcal{P}(A \cup B)$, and explicitly verify that every element of $A \times B$ belongs to $\mathcal{P}(\mathcal{P}(A \cup B))$.

**Solution:**
To keep nested braces readable, let us temporarily denote $u := \emptyset$ and $v := \{\emptyset\}$ (we proved $u \neq v$ in Section 3.2). Then $A = \{u\}$ and $B = \{u, v\}$.

1. The elements of $A \times B$ are all Kuratowski pairs $(a, b)$ with $a \in \{u\}$ and $b \in \{u, v\}$, namely $(u, u)$ and $(u, v)$. Unpacking each via $(a, b) := \{\{a\}, \{a, b\}\}$:
   $$
   \begin{aligned}
   (u, u) &= \{\{u\}, \{u, u\}\} = \{\{u\}\} = \big\{\{\emptyset\}\big\}, \\
   (u, v) &= \{\{u\}, \{u, v\}\} = \big\{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\big\}.
   \end{aligned}
   $$
   Hence $A \times B = \{(u, u), (u, v)\} = \big\{\{\{\emptyset\}\},\, \{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}\big\}$.

2. Now let us trace the bounding hierarchy of Theorem 3.3.2:
   - First, $A \cup B = \{u\} \cup \{u, v\} = \{u, v\}$.
   - Next, what are all subsets of $\{u, v\}$? Since $u \neq v$, the four distinct subsets of $\{u, v\}$ are $\emptyset$, $\{u\}$, $\{v\}$, and $\{u, v\}$. Thus
     $$
     \mathcal{P}(A \cup B) = \big\{\emptyset, \{u\}, \{v\}, \{u, v\}\big\}.
     $$
   - Finally, inspect the elements of $(u, u)$ and $(u, v)$:
     - The sole element of $(u, u) = \{\{u\}\}$ is $\{u\} \in \mathcal{P}(A \cup B)$, so $(u, u) \subseteq \mathcal{P}(A \cup B)$, meaning $(u, u) \in \mathcal{P}(\mathcal{P}(A \cup B))$.
     - The two elements of $(u, v) = \{\{u\}, \{u, v\}\}$ are $\{u\}$ and $\{u, v\}$, both of which belong to $\mathcal{P}(A \cup B)$; hence $(u, v) \subseteq \mathcal{P}(A \cup B)$, meaning $(u, v) \in \mathcal{P}(\mathcal{P}(A \cup B))$.

   Thus $A \times B \subseteq \mathcal{P}(\mathcal{P}(A \cup B))$ holds concretely, exhibiting how just two layers of braces above $A \cup B$ suffice to capture every Kuratowski pair! $\blacksquare$

> [!figure] Figure Placeholder: Figure 3.3 - Kuratowski Ordered Pair Encoding and Nesting in $\mathcal{P}(\mathcal{P}(A \cup B))$
> *Animates why unordered pairs forget order, how the Kuratowski singleton tag distinguishes $(u, v)$ from $(v, u)$ and collapses $(u, u)$ to $\{\{u\}\}$, and how $A \times B$ sits inside $\mathcal{P}(\mathcal{P}(A \cup B))$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch03 - Axiomatic Set Theory (ZFC)/fig_3_3_kuratowski_pair_unfolding/fig_3_3_kuratowski_pair_unfolding.webm`

> [!example] Example: Reversal Law for the Inverse of a Relation Composition
> Let $R$ and $S$ be arbitrary binary relations. Prove in $\mathsf{ZF}$ that
> $$
> (S \circ R)^{-1} = R^{-1} \circ S^{-1}.
> $$

**Solution:**
Before computing, think intuitively about why the order *must* reverse: $S \circ R$ is a two-step path that first walks across $R$ (from $a$ to $b$) and then walks across $S$ (from $b$ to $c$). To walk that path *in reverse* (from $c$ back to $a$), you must first undo the *last* step $S$ (walking from $c$ to $b$ via $S^{-1}$) and only then undo the *first* step $R$ (walking from $b$ to $a$ via $R^{-1}$)—which in our right-to-left composition notation is $R^{-1} \circ S^{-1}$!

Now let us make this intuition airtight. Both $(S \circ R)^{-1}$ and $R^{-1} \circ S^{-1}$ are binary relations, so by Extensionality it suffices to verify membership for an arbitrary ordered pair $(c, a)$:
$$
\begin{aligned}
(c, a) \in (S \circ R)^{-1} &\iff (a, c) \in S \circ R \\
&\iff \exists b \, \big((a, b) \in R \land (b, c) \in S\big) \\
&\iff \exists b \, \big((b, a) \in R^{-1} \land (c, b) \in S^{-1}\big) \\
&\iff \exists b \, \big((c, b) \in S^{-1} \land (b, a) \in R^{-1}\big) \\
&\iff (c, a) \in R^{-1} \circ S^{-1}.
\end{aligned}
$$
Every step is a biconditional justified directly by the definitions of inversion and composition together with commutativity of $\land$. By Extensionality, $(S \circ R)^{-1} = R^{-1} \circ S^{-1}$. $\blacksquare$

## 3.3 Exercises

### Problem 3.3.1: Wiener's Ordered Pair

> [!abstract] Problem Statement
> Seven years before Kuratowski's definition, Norbert Wiener proposed encoding ordered pairs as
> $$
> (a, b)_W := \big\{\{\{a\}, \emptyset\}, \{\{b\}\}\big\}.
> $$
> Prove in $\mathsf{ZF}$—using only Extensionality, Empty Set, and Pairing (without invoking Foundation)—that Wiener's definition satisfies the characteristic property of ordered pairs:
> $$
> (a, b)_W = (c, d)_W \iff (a = c \land b = d).
> $$

### Problem 3.3.2: Short Ordered Pairs and the Crucial Role of Foundation

> [!abstract] Problem Statement
> Consider two tempting alternatives to Kuratowski's ordered pair: $q(a, b) := \{\{a\}, \{b\}\}$ and $p(a, b) := \{a, \{a, b\}\}$.
> 1. Show by a concrete example in $\mathsf{ZF}$ that $q(a, b)$ fails the characteristic property of ordered pairs.
> 2. Prove in $\mathsf{ZF}$ (using the Axiom of Foundation!) that $p(a, b) = \{a, \{a, b\}\}$ *does* satisfy the characteristic property: for all sets $a, b, c, d$,
>    $$
>    p(a, b) = p(c, d) \iff (a = c \land b = d).
>    $$
> 3. Show that Foundation is genuinely needed in part (2): if Foundation were omitted and there existed distinct sets $a \neq c$ satisfying $a = \{c\}$ and $c = \{a\}$, exhibit explicit ordered pairs witnessing that $p$ fails the characteristic property.

### Problem 3.3.3: Cartesian Products Under Boolean Operations

> [!abstract] Problem Statement
> Let $A, B, C, D$ be arbitrary sets. Prove in $\mathsf{ZF}$:
> 1. $(A \times B) \cap (C \times D) = (A \cap C) \times (B \cap D)$.
> 2. $(A \times B) \cup (C \times D) \subseteq (A \cup C) \times (B \cup D)$.
> 3. Find a clean necessary and sufficient condition on $A, B, C, D$ for equality $(A \times B) \cup (C \times D) = (A \cup C) \times (B \cup D)$ to hold, and prove your characterization rigorously. (Be careful to handle empty sets!)

### Problem 3.3.4: Ordered Triples and Non-Associativity of Pairing

> [!abstract] Problem Statement
> Define the **ordered triple** $(a, b, c)$ of sets $a, b, c$ via nested Kuratowski pairs by $(a, b, c) := ((a, b), c)$.
> 1. Prove that $(a, b, c) = (a', b', c') \iff (a = a' \land b = b' \land c = c')$.
> 2. Prove in $\mathsf{ZF}$ (using Foundation) that for *all* sets $a, b, c$,
>    $$
>    ((a, b), c) \neq (a, (b, c)).
>    $$
>    (Hence the sets $(A \times B) \times C$ and $A \times (B \times C)$ are actually *disjoint* whenever all three sets are nonempty!)

### Problem 3.3.5: Distributivity of Relation Composition Over Unions and Intersections

> [!abstract] Problem Statement
> Let $S$ be a binary relation and let $\mathcal{R}$ be any family of binary relations.
> 1. Justify why $\{S \circ R \mid R \in \mathcal{R}\}$ is a set in $\mathsf{ZF}$, and prove that
>    $$
>    S \circ \Big(\bigcup \mathcal{R}\Big) = \bigcup \{S \circ R \mid R \in \mathcal{R}\}.
>    $$
> 2. Prove that for all binary relations $R_1, R_2$,
>    $$
>    S \circ (R_1 \cap R_2) \subseteq (S \circ R_1) \cap (S \circ R_2).
>    $$
> 3. Construct explicit pure sets $S, R_1, R_2$ in $\mathsf{ZF}$ showing that the inclusion in part (2) can be strict.

### Problem 3.3.6: Algebraic Properties of Relational Inversion

> [!abstract] Problem Statement
> Prove in $\mathsf{ZF}$ that for all binary relations $R$ and $S$:
> 1. $(R^{-1})^{-1} = R$.
> 2. $\mathrm{dom}(R^{-1}) = \mathrm{ran}(R)$ and $\mathrm{ran}(R^{-1}) = \mathrm{dom}(R)$.
> 3. $R \subseteq S \iff R^{-1} \subseteq S^{-1}$.
> 4. $(R \cup S)^{-1} = R^{-1} \cup S^{-1}$ and $(R \cap S)^{-1} = R^{-1} \cap S^{-1}$.

---

# 3.4 Equivalence Relations, Partitions, and Quotient Sets

One of the deepest habits of mathematical thought is **abstraction by identification**: taking objects that are superficially distinct, declaring them "equivalent" for the purpose at hand, and collapsing each bundle of equivalent objects into a single new mathematical entity. In Chapters 8, 9, 10, and 11, this single construction will allow us to build the integers $\mathbb{Z}$ from pairs of natural numbers, the rationals $\mathbb{Q}$ from pairs of integers, the real numbers $\mathbb{R}$ from Cauchy sequences of rationals, and even to formalize modular arithmetic and quotient algebras. In this section, we build the exact set-theoretic engine behind all of these constructions: **equivalence relations**, **partitions**, and **quotient sets**.

## Equivalence Relations and Equivalence Classes

What properties make a binary relation $\sim$ on a set $A$ behave like a generalized version of equality? Look back at the equality axioms (E1)–(E3) from Chapter 2: equality is reflexive ($x = x$), symmetric ($x = y \to y = x$), and transitive ($(x = y \land y = z) \to x = z$). Stripping away substitutivity for arbitrary predicates leaves precisely the definition of an equivalence relation.

> [!abstract] Definition: Reflexive, Symmetric, Transitive, and Equivalence Relations
> Let $A$ be a set and let $\sim \, \subseteq A \times A$ be a binary relation on $A$ (writing $x \sim y$ for $(x, y) \in \, \sim$). We say that $\sim$ is:
> 1. **Reflexive on $A$** if $\forall x \in A \, (x \sim x)$.
> 2. **Symmetric** if $\forall x, y \in A \, (x \sim y \to y \sim x)$.
> 3. **Transitive** if $\forall x, y, z \in A \, ((x \sim y \land y \sim z) \to x \sim z)$.
>
> We call $\sim$ an **equivalence relation on $A$** if it is reflexive on $A$, symmetric, and transitive.

Notice how carefully we wrote "reflexive *on $A$*": symmetry and transitivity depend only on the pairs belonging to the relation itself, whereas reflexivity explicitly depends on the ambient set $A$! (For instance, the empty relation $\emptyset$ is symmetric and transitive on *every* set $A$, yet it is reflexive on $A$ only when $A = \emptyset$.)

Given an equivalence relation $\sim$ on $A$, we gather together all elements of $A$ that are equivalent to a given element $a \in A$.

> [!abstract] Definition: Equivalence Class and Quotient Set
> Let $\sim$ be an equivalence relation on a set $A$.
> 1. For each $a \in A$, the **equivalence class** of $a$ (with respect to $\sim$) is the set
>    $$
>    [a]_\sim := \{x \in A \mid x \sim a\}.
>    $$
>    (When the relation $\sim$ is clear from context, we write simply $[a]$. Any element $x \in [a]_\sim$ is called a **representative** of the class $[a]_\sim$.)
> 2. The **quotient set** of $A$ modulo $\sim$ is the set of all equivalence classes:
>    $$
>    A/\!\sim \, := \big\{X \in \mathcal{P}(A) \mid \exists a \in A \, (X = [a]_\sim)\big\}.
>    $$

Check set-existence in $\mathsf{ZF}$! For each $a \in A$, $[a]_\sim$ exists by Separation applied to $A$, and satisfies $[a]_\sim \subseteq A$, hence $[a]_\sim \in \mathcal{P}(A)$. Therefore Power Set and Separation guarantee that $A/\!\sim$ is a legitimate subset of $\mathcal{P}(A)$—again with zero appeal to Replacement! (Also note that by symmetry, $\{x \in A \mid x \sim a\} = \{x \in A \mid a \sim x\}$, so the order inside the defining formula does not matter.)

Now let us establish the three structural laws governing equivalence classes.

> [!theorem] Proposition 3.4.1 (Fundamental Properties of Equivalence Classes)
> Let $\sim$ be an equivalence relation on a set $A$. For all $a, b \in A$:
> 1. $a \in [a]_\sim$ (in particular, every equivalence class is nonempty).
> 2. $[a]_\sim = [b]_\sim \iff a \sim b$.
> 3. Either $[a]_\sim = [b]_\sim$ or $[a]_\sim \cap [b]_\sim = \emptyset$.

**Proof:**
1. Since $\sim$ is reflexive on $A$ and $a \in A$, we have $a \sim a$, so $a \in [a]_\sim$.
2. ($\Rightarrow$) Suppose $[a]_\sim = [b]_\sim$. By (1), $a \in [a]_\sim$, so $a \in [b]_\sim$, which by definition means $a \sim b$.
   ($\Leftarrow$) Suppose $a \sim b$. We prove $[a]_\sim = [b]_\sim$ by double inclusion:
   - Let $x \in [a]_\sim$. Then $x \sim a$. Combined with $a \sim b$, transitivity yields $x \sim b$, so $x \in [b]_\sim$. Thus $[a]_\sim \subseteq [b]_\sim$.
   - Since $a \sim b$, symmetry yields $b \sim a$. By the exact same argument with $a$ and $b$ swapped, $[b]_\sim \subseteq [a]_\sim$.
   By Extensionality, $[a]_\sim = [b]_\sim$.
3. Suppose $[a]_\sim \cap [b]_\sim \neq \emptyset$. Fix an element $c \in [a]_\sim \cap [b]_\sim$. Then $c \in [a]_\sim$ and $c \in [b]_\sim$, so $c \sim a$ and $c \sim b$. By symmetry on $c \sim a$, we have $a \sim c$. By transitivity applied to $a \sim c$ and $c \sim b$, we obtain $a \sim b$. By (2), $[a]_\sim = [b]_\sim$. Thus whenever $[a]_\sim \cap [b]_\sim \neq \emptyset$, we must have $[a]_\sim = [b]_\sim$, proving the dichotomy. $\blacksquare$

Pause and absorb property (2): $[a]_\sim = [b]_\sim \iff a \sim b$! This is the exact alchemy of abstraction: inside $A$, $a$ and $b$ may be completely different elements linked only by the relation $a \sim b$; once we pass to the quotient set $A/\!\sim$, their equivalence classes $[a]_\sim$ and $[b]_\sim$ become **literally equal sets**!

## Partitions and the Fundamental Theorem of Equivalence Relations

Look at what Proposition 3.4.1 tells us about the quotient set $A/\!\sim$: its elements are nonempty subsets of $A$, any two distinct elements are disjoint, and every $a \in A$ belongs to at least one of them (namely $[a]_\sim$). In other words, $A/\!\sim$ slices $A$ cleanly into non-overlapping, nonempty pieces that completely cover $A$. Let us give this geometric slicing a formal name.

> [!abstract] Definition: Partition of a Set
> A set $\Pi$ is a **partition** of a set $A$ if $\Pi \subseteq \mathcal{P}(A)$ (every element of $\Pi$ is a subset of $A$) and the following three conditions hold:
> 1. **Nonemptiness of blocks:** $\forall P \in \Pi \, (P \neq \emptyset)$ (equivalently, $\emptyset \notin \Pi$).
> 2. **Pairwise disjointness:** $\forall P, Q \in \Pi \, (P \neq Q \to P \cap Q = \emptyset)$.
> 3. **Exhaustiveness (covering):** $\bigcup \Pi = A$.
>
> The elements $P \in \Pi$ are called the **blocks** (or **cells**) of the partition $\Pi$.

Check the subtle edge case $A = \emptyset$! What are the partitions of $\emptyset$? If $\Pi = \emptyset$, let us test all three conditions: (1) $\emptyset \notin \emptyset$ holds; (2) pairwise disjointness holds vacuously; (3) $\bigcup \emptyset = \emptyset = A$ holds! On the other hand, $\Pi = \{\emptyset\}$ is *not* a partition of $\emptyset$ because it violates condition (1) ($\emptyset \in \Pi$). Thus $\emptyset$ has a unique partition, namely $\Pi = \emptyset$—matching perfectly the unique equivalence relation $\emptyset \subseteq \emptyset \times \emptyset$ on $\emptyset$, whose quotient set is $\emptyset/\emptyset = \emptyset$!

Every equivalence relation on $A$ produces a partition of $A$ (its quotient set). Conversely, given any partition $\Pi$ of $A$, we can declare two elements $x, y \in A$ to be equivalent if and only if they fall in the same block of $\Pi$. Are these two constructions exact inverses of one another? Let us prove the **Fundamental Theorem of Equivalence Relations** completely inside $\mathsf{ZF}$!

First, note that the set of all equivalence relations on $A$ and the set of all partitions of $A$ both exist in $\mathsf{ZF}$ by Power Set and Separation:
$$
\begin{aligned}
\mathrm{Eq}(A) &:= \{E \in \mathcal{P}(A \times A) \mid E \text{ is an equivalence relation on } A\}, \\
\mathrm{Part}(A) &:= \{\Pi \in \mathcal{P}(\mathcal{P}(A)) \mid \Pi \text{ is a partition of } A\}.
\end{aligned}
$$

> [!theorem] Theorem 3.4.2 (Fundamental Theorem of Equivalence Relations)
> Let $A$ be any set. Define two assignments between $\mathrm{Eq}(A)$ and $\mathrm{Part}(A)$:
> - For each $E \in \mathrm{Eq}(A)$, set $\Phi(E) := A/E$.
> - For each $\Pi \in \mathrm{Part}(A)$, set
>   $$
>   \Psi(\Pi) := E_\Pi := \{(x, y) \in A \times A \mid \exists P \in \Pi \, (x \in P \land y \in P)\}.
>   $$
> Then:
> 1. For every $E \in \mathrm{Eq}(A)$, $\Phi(E) \in \mathrm{Part}(A)$.
> 2. For every $\Pi \in \mathrm{Part}(A)$, $\Psi(\Pi) \in \mathrm{Eq}(A)$.
> 3. For every $E \in \mathrm{Eq}(A)$, $\Psi(\Phi(E)) = E$.
> 4. For every $\Pi \in \mathrm{Part}(A)$, $\Phi(\Psi(\Pi)) = \Pi$.
>
> *(In the terminology of Section 3.5, $\Phi$ and $\Psi$ are mutually inverse bijections between $\mathrm{Eq}(A)$ and $\mathrm{Part}(A)$.)*

**Proof:**
1. Let $E \in \mathrm{Eq}(A)$. By definition, every element of $\Phi(E) = A/E$ is of the form $[a]_E \subseteq A$, so $A/E \subseteq \mathcal{P}(A)$. Let us verify the three partition axioms:
   - *Nonemptiness:* By Proposition 3.4.1(1), for every $a \in A$, $a \in [a]_E$, so $[a]_E \neq \emptyset$.
   - *Pairwise disjointness:* By Proposition 3.4.1(3), if $[a]_E, [b]_E \in A/E$ are distinct, then $[a]_E \cap [b]_E = \emptyset$.
   - *Exhaustiveness:* Since every $[a]_E \subseteq A$, we immediately have $\bigcup (A/E) \subseteq A$. Conversely, for any $a \in A$, we have $a \in [a]_E$ and $[a]_E \in A/E$, so $a \in \bigcup (A/E)$. By Extensionality, $\bigcup (A/E) = A$.
   Hence $\Phi(E) \in \mathrm{Part}(A)$.

2. Let $\Pi \in \mathrm{Part}(A)$. By Separation on $A \times A$, $E_\Pi$ is a binary relation on $A$. We verify reflexivity, symmetry, and transitivity:
   - *Reflexivity:* Let $x \in A$. Since $\bigcup \Pi = A$, there exists $P \in \Pi$ such that $x \in P$. Thus $x \in P \land x \in P$, giving $(x, x) \in E_\Pi$.
   - *Symmetry:* If $(x, y) \in E_\Pi$, there exists $P \in \Pi$ with $x \in P \land y \in P$; hence $y \in P \land x \in P$, so $(y, x) \in E_\Pi$.
   - *Transitivity:* Suppose $(x, y) \in E_\Pi$ and $(y, z) \in E_\Pi$. Then there exist $P, Q \in \Pi$ such that $x, y \in P$ and $y, z \in Q$. Because $y \in P \cap Q$, we have $P \cap Q \neq \emptyset$. By pairwise disjointness of $\Pi$, this forces $P = Q$! Consequently $x, z \in P$, proving $(x, z) \in E_\Pi$.
   Hence $\Psi(\Pi) = E_\Pi \in \mathrm{Eq}(A)$.

3. Let $E \in \mathrm{Eq}(A)$. Both $\Psi(\Phi(E)) = E_{A/E}$ and $E$ are subsets of $A \times A$. For any $(x, y) \in A \times A$:
   $$
   \begin{aligned}
   (x, y) \in E_{A/E} &\iff \exists P \in A/E \, (x \in P \land y \in P) \\
   &\iff \exists a \in A \, \big(x \in [a]_E \land y \in [a]_E\big) \\
   &\iff \exists a \in A \, \big((x, a) \in E \land (y, a) \in E\big).
   \end{aligned}
   $$
   We check that this final statement is equivalent to $(x, y) \in E$:
   - ($\Rightarrow$) If $(x, a) \in E$ and $(y, a) \in E$, symmetry yields $(a, y) \in E$ and transitivity yields $(x, y) \in E$.
   - ($\Leftarrow$) If $(x, y) \in E$, take $a = y \in A$; then $(x, y) \in E$ and $(y, y) \in E$ (by reflexivity!).
   By Extensionality, $\Psi(\Phi(E)) = E$.

4. Let $\Pi \in \mathrm{Part}(A)$. We first determine the equivalence class $[a]_{E_\Pi}$ for any $a \in A$. Since $\bigcup \Pi = A$, there exists a block $P_a \in \Pi$ with $a \in P_a$ (and by pairwise disjointness, $P_a$ is the *unique* block of $\Pi$ containing $a$). We claim $[a]_{E_\Pi} = P_a$:
   - If $x \in P_a$, then since $a \in P_a$, we have $(x, a) \in E_\Pi$, so $x \in [a]_{E_\Pi}$.
   - Conversely, if $x \in [a]_{E_\Pi}$, then $(x, a) \in E_\Pi$, so there is some $Q \in \Pi$ with $x \in Q$ and $a \in Q$. Because $a \in P_a \cap Q$, pairwise disjointness forces $Q = P_a$, whence $x \in P_a$.
   Thus $[a]_{E_\Pi} = P_a$. Now we verify $\Phi(\Psi(\Pi)) = A/E_\Pi = \Pi$ by double inclusion:
   - Every element of $A/E_\Pi$ has the form $[a]_{E_\Pi} = P_a \in \Pi$, so $A/E_\Pi \subseteq \Pi$.
   - Conversely, let $P \in \Pi$. By the nonemptiness condition of a partition, $P \neq \emptyset$, so fix some $a \in P$. Since $a \in P$ and $P$ is the unique block of $\Pi$ containing $a$, our calculation above gives $P = P_a = [a]_{E_\Pi} \in A/E_\Pi$. Thus $\Pi \subseteq A/E_\Pi$.
   By Extensionality, $\Phi(\Psi(\Pi)) = \Pi$. $\blacksquare$

Pause and spot where *every single one* of the three partition axioms earned its keep in that proof: exhaustiveness gave reflexivity of $E_\Pi$; pairwise disjointness gave transitivity of $E_\Pi$; and nonemptiness of blocks ensured every block $P \in \Pi$ had a witness $a \in P$ so that $P = [a]_{E_\Pi} \in A/E_\Pi$! Remove any one of the three partition axioms, and the correspondence breaks down.

## Well-Definedness on Quotient Sets (The Universal Property of Quotients)

Suppose you have constructed a quotient set $A/\!\sim$ and you want to define a map out of $A/\!\sim$ into some target set $B$. Almost always, you try to specify the value of the map on an equivalence class $[a]_\sim$ by choosing a representative $a$ and applying a known rule $f: A \to B$:
$$
\bar{f}([a]_\sim) := f(a).
$$
Stop right there! Ask the single most dangerous question in algebra and foundations: **is $\bar{f}$ actually well-defined?** What if $a$ and $a'$ are two *different* representatives of the *exact same* equivalence class—meaning $a \sim a'$, so $[a]_\sim = [a']_\sim$—and yet $f(a) \neq f(a')$? Then our purported rule would assign *two different outputs* to the single input set $[a]_\sim$, so it would not be a function at all!

Let us make this completely rigorous right now. Anticipating Section 3.5's dedicated study of functions, recall from Section 3.3 that a **function** (or **map**) $f: A \to B$ is simply a binary relation $f \subseteq A \times B$ that is *total* on $A$ ($\forall a \in A \exists b \in B \, ((a, b) \in f)$) and *single-valued* ($\forall a \in A \forall b_1, b_2 \in B \, (((a, b_1) \in f \land (a, b_2) \in f) \to b_1 = b_2)$), where we write $f(a) = b$ for $(a, b) \in f$.

Given any equivalence relation $\sim$ on $A$, there is a canonical **projection (or quotient) map** $\pi: A \to A/\!\sim$ defined as the relation
$$
\pi := \big\{(a, X) \in A \times (A/\!\sim) \mid X = [a]_\sim\big\},
$$
so $\pi(a) = [a]_\sim$ for every $a \in A$. Clearly $\pi$ is a legitimate map $A \to A/\!\sim$. Now we state and prove the **Universal Property of Quotient Sets**, which gives the exact necessary and sufficient criterion for a map $f: A \to B$ to descend to $A/\!\sim$.

> [!theorem] Theorem 3.4.3 (Universal Property of Quotient Sets)
> Let $\sim$ be an equivalence relation on a set $A$, let $\pi: A \to A/\!\sim$ be the canonical projection $\pi(a) = [a]_\sim$, and let $f: A \to B$ be any map into a set $B$. Then there exists a map $\bar{f}: A/\!\sim \to B$ satisfying $\bar{f} \circ \pi = f$ (that is, $\bar{f}([a]_\sim) = f(a)$ for all $a \in A$) if and only if $f$ is **invariant on equivalence classes**:
> $$
> \forall x, y \in A \, \big(x \sim y \to f(x) = f(y)\big).
> $$
> Moreover, whenever such a map $\bar{f}$ exists, it is **unique**.

**Proof:**
($\Rightarrow$) Suppose there exists a map $\bar{f}: A/\!\sim \to B$ such that $\bar{f}([a]_\sim) = f(a)$ for all $a \in A$. Let $x, y \in A$ satisfy $x \sim y$. By Proposition 3.4.1(2), $[x]_\sim = [y]_\sim$. Since $\bar{f}$ is a single-valued map, applying it to equal inputs yields equal outputs:
$$
f(x) = \bar{f}([x]_\sim) = \bar{f}([y]_\sim) = f(y).
$$

($\Leftarrow$) Conversely, assume $\forall x, y \in A \, (x \sim y \to f(x) = f(y))$. Using Separation on $(A/\!\sim) \times B$, define the binary relation
$$
\bar{f} := \big\{(X, b) \in (A/\!\sim) \times B \mid \exists a \in A \, (X = [a]_\sim \land b = f(a))\big\}.
$$
We verify that $\bar{f}$ is a map from $A/\!\sim$ to $B$ (total on $A/\!\sim$ and single-valued):
- *Totality:* Let $X \in A/\!\sim$. By definition of the quotient set, there exists $a \in A$ such that $X = [a]_\sim$. Setting $b = f(a) \in B$, we have $(X, b) \in \bar{f}$.
- *Single-valuedness (well-definedness):* Suppose $(X, b_1) \in \bar{f}$ and $(X, b_2) \in \bar{f}$. Then there exist $a_1, a_2 \in A$ such that $X = [a_1]_\sim$ with $b_1 = f(a_1)$, and $X = [a_2]_\sim$ with $b_2 = f(a_2)$. Since $[a_1]_\sim = X = [a_2]_\sim$, Proposition 3.4.1(2) gives $a_1 \sim a_2$. By our invariance hypothesis on $f$, it follows that $f(a_1) = f(a_2)$, and therefore $b_1 = b_2$!

Thus $\bar{f}: A/\!\sim \to B$ is a well-defined map. For every $a \in A$, we have $([a]_\sim, f(a)) \in \bar{f}$, meaning $\bar{f}(\pi(a)) = \bar{f}([a]_\sim) = f(a)$, i.e., $\bar{f} \circ \pi = f$.

Finally, we prove **uniqueness**: suppose $\bar{g}: A/\!\sim \to B$ is any map satisfying $\bar{g} \circ \pi = f$. To show $\bar{g} = \bar{f}$ (as sets of ordered pairs in $(A/\!\sim) \times B$), pick any $X \in A/\!\sim$. By definition of $A/\!\sim$, write $X = [a]_\sim$ for some $a \in A$. Then
$$
\bar{g}(X) = \bar{g}([a]_\sim) = (\bar{g} \circ \pi)(a) = f(a) = (\bar{f} \circ \pi)(a) = \bar{f}([a]_\sim) = \bar{f}(X).
$$
Since $\bar{g}$ and $\bar{f}$ have the exact same ordered pairs $(X, \bar{f}(X))$ for $X \in A/\!\sim$, Extensionality gives $\bar{g} = \bar{f}$. $\blacksquare$

> [!note] Foreshadowing the Number Systems (Chapters 8–11)
> Keep Theorem 3.4.3—and its binary-operation companion in Problem 3.4.3—close at hand! Whenever we construct a new number system later in this book, we will define it as a quotient set:
> - **Chapter 8 ($\mathbb{Z}$):** Pairs of natural numbers $\mathbb{N} \times \mathbb{N}$ modulo $(a, b) \sim (c, d) \iff a + d = b + c$.
> - **Chapter 9 ($\mathbb{Q}$):** Pairs $\mathbb{Z} \times (\mathbb{Z} \setminus \{0\})$ modulo $(p, q) \sim (r, s) \iff p \cdot s = q \cdot r$.
> - **Chapter 10 ($\mathbb{R}$):** Cauchy sequences in $\mathbb{Q}$ modulo vanishing difference (or Dedekind cuts).
> - **Chapter 11 ($\mathbb{C}$):** Pairs in $\mathbb{R} \times \mathbb{R}$ (and equivalently, polynomial quotients).
>
> Every single time we define addition, multiplication, or order on equivalence classes in those chapters, verifying *well-definedness* will be a direct application of Theorem 3.4.3 and Problem 3.4.3!

Let us put all of Section 3.4 into action through two pure-$\mathsf{ZF}$ worked examples.

> [!example] Example: The Kernel Equivalence Relation and Its Fiber Partition
> Let $A$ and $B$ be sets and let $h: A \to B$ be a map.
> 1. Define a binary relation $\sim_h$ on $A$ by $x \sim_h y \iff h(x) = h(y)$ (the **kernel equivalence relation** of $h$). Prove that $\sim_h$ is an equivalence relation on $A$.
> 2. Now specialize to the concrete pure sets $u = \emptyset$, $v = \{\emptyset\}$, $A = \mathcal{P}(\{u, v\})$, $B = \{u, v\}$, and the map $h: A \to B$ defined by
>    $$
>    h(X) = \begin{cases} u & \text{if } u \in X, \\ v & \text{if } u \notin X. \end{cases}
>    $$
>    Compute every equivalence class of $\sim_h$ and write out the quotient set $A/\!\sim_h$ explicitly.

**Solution:**
1. First verify $\sim_h$ exists as a set via Separation on $A \times A$:
   $$
   \sim_h \, := \{(x, y) \in A \times A \mid h(x) = h(y)\}.
   $$
   Now check the three axioms of an equivalence relation on $A$:
   - *Reflexivity:* For every $x \in A$, $h(x) = h(x)$ by equality axiom (E1), so $x \sim_h x$.
   - *Symmetry:* For all $x, y \in A$, if $x \sim_h y$, then $h(x) = h(y)$, so $h(y) = h(x)$ by (E2), hence $y \sim_h x$.
   - *Transitivity:* For all $x, y, z \in A$, if $x \sim_h y$ and $y \sim_h z$, then $h(x) = h(y)$ and $h(y) = h(z)$, so $h(x) = h(z)$ by (E3), hence $x \sim_h z$.
   Therefore $\sim_h \in \mathrm{Eq}(A)$. (Notice that for any $a \in A$, the equivalence class $[a]_{\sim_h} = \{x \in A \mid h(x) = h(a)\}$ is the exact set of inputs in $A$ that $h$ sends to the same output $h(a)$—the *fiber* over $h(a)$!)

2. In our concrete specialization, $u = \emptyset$ and $v = \{\emptyset\}$ are distinct, so $A = \mathcal{P}(\{u, v\}) = \{\emptyset, \{u\}, \{v\}, \{u, v\}\}$. Let us evaluate $h$ on all four elements of $A$:
   - $u \notin \emptyset \implies h(\emptyset) = v$.
   - $u \in \{u\} \implies h(\{u\}) = u$.
   - $u \notin \{v\}$ (since $u \neq v$) $\implies h(\{v\}) = v$.
   - $u \in \{u, v\} \implies h(\{u, v\}) = u$.

   Consequently, there are precisely two distinct equivalence classes:
   $$
   \begin{aligned}
   [\{u\}]_{\sim_h} &= [\{u, v\}]_{\sim_h} = \big\{\{u\}, \{u, v\}\big\}, \\
   [\emptyset]_{\sim_h} &= [\{v\}]_{\sim_h} = \big\{\emptyset, \{v\}\big\}.
   \end{aligned}
   $$
   Therefore the quotient set (and corresponding partition of $A$) is
   $$
   A/\!\sim_h \, = \Big\{\big\{\{u\}, \{u, v\}\big\},\, \big\{\emptyset, \{v\}\big\}\Big\}.
   $$
   Notice that the two blocks are nonempty, disjoint, and their union recovers all four subsets in $A = \mathcal{P}(\{u, v\})$, matching Theorem 3.4.2! $\blacksquare$

> [!figure] Figure Placeholder: Figure 3.4 - Equivalence Relation Collapse to Quotient Partition and Universal Factorization
> *Animates partitioning $A = \mathcal{P}(\{u, v\})$ into equivalence blocks under $\sim_h$, collapsing each block into a quotient element via Theorem 3.4.2, and inducing the unique map $\bar{h}: A/{\sim_h} \to B$ satisfying $\bar{h} \circ \pi = h$.*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch03 - Axiomatic Set Theory (ZFC)/fig_3_4_equivalence_to_quotient/fig_3_4_equivalence_to_quotient.webm`

> [!example] Example: Testing Well-Definedness versus Ill-Definedness on a Quotient Set
> Fix a set $X$ and a proper subset $S \subsetneq X$. Define a relation $\sim$ on $\mathcal{P}(X)$ by
> $$
> Y \sim Z \iff Y \cap S = Z \cap S.
> $$
> (Notice that $\sim$ is the kernel equivalence relation of the map $h: \mathcal{P}(X) \to \mathcal{P}(X)$ given by $h(Y) = Y \cap S$, so by the preceding example $\sim$ is an equivalence relation on $\mathcal{P}(X)$.)
> 1. Let $T$ be any subset of $S$ ($T \subseteq S$). Determine whether the formula $\bar{f}([Y]_\sim) := Y \cap T$ defines a well-defined map $\bar{f}: \mathcal{P}(X)/\!\sim \to \mathcal{P}(X)$.
> 2. Determine whether the formula $\bar{g}([Y]_\sim) := Y \cup S$ defines a well-defined map $\bar{g}: \mathcal{P}(X)/\!\sim \to \mathcal{P}(X)$.

**Solution:**
By Theorem 3.4.3, a candidate map $\bar{f}([Y]_\sim) := f(Y)$ is well-defined on $\mathcal{P}(X)/\!\sim$ if and only if $f: \mathcal{P}(X) \to \mathcal{P}(X)$ satisfies $Y \sim Z \implies f(Y) = f(Z)$ for all $Y, Z \in \mathcal{P}(X)$.

1. Consider $f(Y) := Y \cap T$ for a fixed subset $T \subseteq S$. Since $T \subseteq S$, we have $S \cap T = T$ (for $x \in S \cap T \iff (x \in S \land x \in T) \iff x \in T$). Now assume $Y \sim Z$, meaning $Y \cap S = Z \cap S$. Using associativity of binary intersection (Theorem 3.2.7), we compute:
   $$
   \begin{aligned}
   f(Y) &= Y \cap T = Y \cap (S \cap T) = (Y \cap S) \cap T \\
        &= (Z \cap S) \cap T = Z \cap (S \cap T) = Z \cap T = f(Z).
   \end{aligned}
   $$
   Hence $f$ is invariant on equivalence classes, so by Theorem 3.4.3 there exists a unique well-defined map $\bar{f}: \mathcal{P}(X)/\!\sim \to \mathcal{P}(X)$ with $\bar{f}([Y]_\sim) = Y \cap T$ for all $Y \subseteq X$.

2. Now test $g(Y) := Y \cup S$. Intuitively, the relation $Y \sim Z$ only inspects what $Y$ and $Z$ look like *inside* $S$, ignoring everything *outside* $S$ (in $X \setminus S$). Yet $Y \cup S$ preserves everything in $Y$ that lies *outside* $S$! This alerts us to test two subsets of $X$ that agree inside $S$ but differ outside $S$.

   Since $S \subsetneq X$, there exists at least one element $x_0 \in X \setminus S$. Take $Y := \emptyset \in \mathcal{P}(X)$ and $Z := \{x_0\} \in \mathcal{P}(X)$.
   - First check $Y \sim Z$: we have $Y \cap S = \emptyset \cap S = \emptyset$, and since $x_0 \notin S$, we also have $Z \cap S = \{x_0\} \cap S = \emptyset$. Thus $Y \cap S = Z \cap S$, so $Y \sim Z$, meaning $[Y]_\sim = [Z]_\sim$.
   - Now compare $g(Y)$ and $g(Z)$:
     $$
     g(Y) = \emptyset \cup S = S, \qquad g(Z) = \{x_0\} \cup S.
     $$
     Since $x_0 \in \{x_0\} \cup S = g(Z)$ while $x_0 \notin S = g(Y)$, we have $g(Y) \neq g(Z)$!

   By Theorem 3.4.3, $g$ fails invariance on equivalence classes, so **no** well-defined map $\bar{g}: \mathcal{P}(X)/\!\sim \to \mathcal{P}(X)$ can satisfy $\bar{g}([Y]_\sim) = Y \cup S$ for all $Y \subseteq X$. $\blacksquare$

## 3.4 Exercises

### Problem 3.4.1: Diagnosing a Classic Bogus Proof

> [!abstract] Problem Statement
> Consider the following purported proof that every symmetric, transitive relation $R$ on a set $A$ is automatically reflexive on $A$:
> *"Let $x \in A$. Take $y \in A$ such that $x \mathrel{R} y$. By symmetry, $y \mathrel{R} x$. Applying transitivity to $x \mathrel{R} y$ and $y \mathrel{R} x$, we conclude $x \mathrel{R} x$. Since $x \in A$ was arbitrary, $R$ is reflexive on $A$."*
> 1. Identify the exact logical fallacy in this proof.
> 2. Construct an explicit nonempty set $A$ and a nonempty relation $R \subseteq A \times A$ in $\mathsf{ZF}$ that is symmetric and transitive, yet *not* reflexive on $A$.
> 3. Prove that a symmetric, transitive relation $R$ on a set $A$ is reflexive on $A$ if and only if $\mathrm{dom}(R) = A$.

### Problem 3.4.2: Intersections of Equivalence Relations and Equivalence Closure

> [!abstract] Problem Statement
> Let $A$ be any set.
> 1. Prove that if $\mathcal{E} \subseteq \mathrm{Eq}(A)$ is any nonempty family of equivalence relations on $A$, then $\bigcap \mathcal{E} \in \mathrm{Eq}(A)$.
> 2. Given an arbitrary binary relation $R \subseteq A \times A$, prove that there exists a unique $\subseteq$-smallest equivalence relation $\overline{R} \in \mathrm{Eq}(A)$ satisfying $R \subseteq \overline{R}$ (called the **equivalence closure** of $R$ on $A$): that is, $R \subseteq \overline{R}$, and for every $E \in \mathrm{Eq}(A)$, if $R \subseteq E$ then $\overline{R} \subseteq E$.

### Problem 3.4.3: Universal Property of Quotients for Binary Operations (Congruences)

> [!abstract] Problem Statement
> Let $\sim$ be an equivalence relation on a set $A$, and let $\star: A \times A \to A$ be a binary operation on $A$ (i.e., a map assigning to each pair $(a, b) \in A \times A$ a unique element $a \star b \in A$). Prove that there exists a binary operation $*: (A/\!\sim) \times (A/\!\sim) \to A/\!\sim$ satisfying
> $$
> [a]_\sim * [b]_\sim = [a \star b]_\sim \qquad \text{for all } a, b \in A
> $$
> if and only if $\sim$ is a **congruence** with respect to $\star$:
> $$
> \forall a_1, a_2, b_1, b_2 \in A \, \Big((a_1 \sim a_2 \land b_1 \sim b_2) \to (a_1 \star b_1) \sim (a_2 \star b_2)\Big).
> $$
> Prove moreover that when such an operation $*$ exists, it is unique.

### Problem 3.4.4: Composition of Two Equivalence Relations

> [!abstract] Problem Statement
> Let $E_1, E_2 \in \mathrm{Eq}(A)$ be two equivalence relations on a set $A$.
> 1. Prove that the relation composition $E_2 \circ E_1$ is an equivalence relation on $A$ if and only if $E_2 \circ E_1 = E_1 \circ E_2$.
> 2. Prove that whenever $E_2 \circ E_1 = E_1 \circ E_2$, the relation $E_2 \circ E_1$ equals the equivalence closure $\overline{E_1 \cup E_2}$ (the $\subseteq$-smallest equivalence relation on $A$ containing $E_1 \cup E_2$).
> 3. Taking $A = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$, construct two explicit equivalence relations $E_1, E_2 \in \mathrm{Eq}(A)$ such that $E_2 \circ E_1$ is *not* an equivalence relation on $A$.

### Problem 3.4.5: Refinement of Partitions versus Inclusion of Equivalence Relations

> [!abstract] Problem Statement
> Let $A$ be a set. Given two partitions $\Pi_1, \Pi_2 \in \mathrm{Part}(A)$, we say that $\Pi_1$ **refines** $\Pi_2$, written $\Pi_1 \preceq \Pi_2$, if every block of $\Pi_1$ is a subset of some block of $\Pi_2$:
> $$
> \forall P \in \Pi_1 \exists Q \in \Pi_2 \, (P \subseteq Q).
> $$
> Prove that for all equivalence relations $E_1, E_2 \in \mathrm{Eq}(A)$,
> $$
> E_1 \subseteq E_2 \iff A/E_1 \preceq A/E_2.
> $$

### Problem 3.4.6: The Complete Lattice of Equivalence Relations

> [!abstract] Problem Statement
> Let $A$ be any set, and consider $\mathrm{Eq}(A)$ ordered by subset inclusion $\subseteq$.
> 1. Using Problem 3.4.2, prove that *every* subset $\mathcal{E} \subseteq \mathrm{Eq}(A)$ (including $\mathcal{E} = \emptyset$!) possesses both a **greatest lower bound** $\bigwedge \mathcal{E} \in \mathrm{Eq}(A)$ (an element below every $E \in \mathcal{E}$ that contains every common lower bound in $\mathrm{Eq}(A)$) and a **least upper bound** $\bigvee \mathcal{E} \in \mathrm{Eq}(A)$ (an element above every $E \in \mathcal{E}$ that is contained in every common upper bound in $\mathrm{Eq}(A)$).
> 2. Explicitly identify the $\subseteq$-largest element ($\bigwedge \emptyset = \bigvee \mathrm{Eq}(A)$) and the $\subseteq$-smallest element ($\bigvee \emptyset = \bigwedge \mathrm{Eq}(A)$) of $\mathrm{Eq}(A)$.
> 3. Show by a concrete example in $\mathsf{ZF}$ that for two equivalence relations $E_1, E_2 \in \mathrm{Eq}(A)$, the least upper bound $\bigvee \{E_1, E_2\}$ need *not* equal $E_1 \cup E_2$.

---

# 3.5 Functions, Images, and Bijections

Every branch of mathematics—analysis, algebra, topology, logic, and set theory itself—revolves around **functions**. Informally, we think of a function $f: A \to B$ as a "rule" or "machine" that accepts any input $a \in A$ and outputs a single element $f(a) \in B$. Yet in an extensional theory of sets, what *is* a rule? Two different formulas might produce the exact same input–output table, and an arbitrary correspondence between infinite sets might have no finite algebraic formula at all! Set theory solves both issues in one stroke by identifying a function with its **graph**—a special kind of binary relation.

## Functions as Relations and Function Sets $B^A$

> [!abstract] Definition: Function (Map)
> Let $A$ and $B$ be sets. A **function** (or **map**) from $A$ to $B$, written $f: A \to B$, is a binary relation $f \subseteq A \times B$ satisfying two conditions:
> 1. **Totality on $A$:** $\forall a \in A \exists b \in B \, \big((a, b) \in f\big)$ (so $\mathrm{dom}(f) = A$).
> 2. **Functionality (Single-Valuedness):**
>    $$
>    \forall a \in A \forall b_1, b_2 \in B \, \Big(\big((a, b_1) \in f \land (a, b_2) \in f\big) \to b_1 = b_2\Big).
>    $$
>
> Together, (1) and (2) assert that $\forall a \in A \exists! b \in B \, ((a, b) \in f)$. For each $a \in A$, we denote this unique $b \in B$ by $f(a)$ (the **value** of $f$ at $a$). We call $A = \mathrm{dom}(f)$ the **domain**, $B$ the **codomain**, and $\mathrm{ran}(f) = \{b \in B \mid \exists a \in A \, (f(a) = b)\} \subseteq B$ the **range** (or **image**) of $f$.

Pause and appreciate a subtle distinction that often goes unnoticed in introductory courses! From the set of ordered pairs $f$ alone, you can always recover both $\mathrm{dom}(f) = A$ and $\mathrm{ran}(f)$ (by Proposition 3.3.3). You can *not*, however, recover the codomain $B$ purely from the graph $f$ whenever $\mathrm{ran}(f) \subsetneq B$! For instance, the exact same set of pairs $f = \{(\emptyset, \emptyset)\}$ satisfies both $f \subseteq \{\emptyset\} \times \{\emptyset\}$ and $f \subseteq \{\emptyset\} \times \{\emptyset, \{\emptyset\}\}$. As a map $\{\emptyset\} \to \{\emptyset\}$, it hits every element of its codomain; as a map $\{\emptyset\} \to \{\emptyset, \{\emptyset\}\}$, it misses $\{\emptyset\}$! Whenever a property (such as surjectivity) depends on the codomain, writing $f: A \to B$ explicitly specifies the intended codomain $B$ alongside the graph $f$.

Because functions are sets of ordered pairs, the Axiom of Extensionality immediately tells us when two functions $f, g: A \to B$ are equal:

> [!theorem] Proposition 3.5.1 (Function Extensionality)
> Let $f: A \to B$ and $g: A \to B$ be functions with the same domain $A$ and codomain $B$. Then
> $$
> f = g \iff \forall a \in A \, \big(f(a) = g(a)\big).
> $$

**Proof:**
($\Rightarrow$) If $f = g$ as sets, then for any $a \in A$, $(a, f(a)) \in f = g$, so by single-valuedness of $g$ we have $f(a) = g(a)$.

($\Leftarrow$) Suppose $\forall a \in A \, (f(a) = g(a))$. Both $f$ and $g$ are subsets of $A \times B$. For any $(a, b) \in A \times B$:
$$
(a, b) \in f \iff b = f(a) \iff b = g(a) \iff (a, b) \in g.
$$
By the Axiom of Extensionality, $f = g$. $\blacksquare$

Now, given two sets $A$ and $B$, can we gather *all* functions from $A$ to $B$ into a single set in $\mathsf{ZF}$? Absolutely! Every function $f: A \to B$ is a subset of $A \times B$, which means $f \in \mathcal{P}(A \times B)$. By Power Set and Separation, the collection of all functions from $A$ to $B$ is a legitimate set in $\mathsf{ZF}$!

> [!abstract] Definition: Function Set $B^A$
> For any sets $A$ and $B$, the **set of all functions from $A$ to $B$**, denoted $B^A$ (or ${}^A B$), is defined by
> $$
> B^A := \Big\{f \in \mathcal{P}(A \times B) \mid \forall a \in A \exists! b \in B \, \big((a, b) \in f\big)\Big\}.
> $$

Let us immediately check the empty-set boundary cases of $B^A$—they are remarkably illuminating (and foreshadow cardinal exponentiation $b^0 = 1$, $0^0 = 1$, and $0^a = 0$ in Chapter 5!):
- **Case $A = \emptyset$ (any $B$, including $B = \emptyset$):** Since $\emptyset \times B = \emptyset$, the only subset of $\emptyset \times B$ is $f = \emptyset$. Does $f = \emptyset$ satisfy $\forall a \in \emptyset \exists! b \in B \, ((a, b) \in \emptyset)$? YES—vacuously, because there is no $a \in \emptyset$! Therefore, for *every* set $B$, there is a unique **empty function** $\emptyset: \emptyset \to B$, and
  $$
  B^\emptyset = \{\emptyset\} \qquad (\text{in particular, } \emptyset^\emptyset = \{\emptyset\}).
  $$
- **Case $B = \emptyset$ and $A \neq \emptyset$:** Fix some element $a_0 \in A$. For any candidate $f \subseteq A \times \emptyset = \emptyset$, totality would require $\exists b \in \emptyset \, ((a_0, b) \in f)$, which is false because $\emptyset$ has no elements. Hence no function $A \to \emptyset$ exists:
  $$
  \emptyset^A = \emptyset \qquad \text{whenever } A \neq \emptyset.
  $$

## Composition, Identity, Inclusion, and Restriction

How do functions interact with the relation composition $S \circ R$ we defined in Section 3.3? Let us check that composing two functions as binary relations produces a function with the exact familiar formula!

> [!theorem] Proposition 3.5.2 (Composition of Functions)
> Let $f: A \to B$ and $g: B \to C$ be functions. Then their relation composition $g \circ f$ (defined in Section 3.3) is a function $g \circ f: A \to C$ satisfying
> $$
> (g \circ f)(a) = g\big(f(a)\big) \qquad \text{for all } a \in A.
> $$
> Moreover, if $h: C \to D$ is a third function, then $(h \circ g) \circ f = h \circ (g \circ f)$.

**Proof:**
Since $\mathrm{dom}(f) = A$ and $\mathrm{ran}(g) \subseteq C$, the definition of relation composition gives $g \circ f \subseteq A \times C$, with
$$
(a, c) \in g \circ f \iff \exists b \in B \, \big((a, b) \in f \land (b, c) \in g\big).
$$
Let us check totality and single-valuedness on $A$:
- *Totality:* For any $a \in A$, totality of $f$ yields $b = f(a) \in B$ with $(a, b) \in f$, and totality of $g$ yields $c = g(b) = g(f(a)) \in C$ with $(b, c) \in g$. Hence $(a, g(f(a))) \in g \circ f$.
- *Single-valuedness:* Suppose $(a, c_1) \in g \circ f$ and $(a, c_2) \in g \circ f$. Then there exist $b_1, b_2 \in B$ with $(a, b_1) \in f$, $(b_1, c_1) \in g$, $(a, b_2) \in f$, and $(b_2, c_2) \in g$. Single-valuedness of $f$ forces $b_1 = b_2$, and then single-valuedness of $g$ forces $c_1 = c_2$.

Thus $g \circ f: A \to C$ is a function, and since $(a, g(f(a))) \in g \circ f$, we have $(g \circ f)(a) = g(f(a))$ for every $a \in A$. Finally, associativity $(h \circ g) \circ f = h \circ (g \circ f)$ holds immediately as a special case of Theorem 3.3.4! $\blacksquare$

Three simple, ubiquitous functions deserve formal definitions right away:

> [!abstract] Definition: Identity Map, Inclusion Map, and Restriction
> Let $A$ and $B$ be sets, and let $C \subseteq A$.
> 1. The **identity function** on $A$ is $\mathrm{id}_A := \{(a, a) \in A \times A \mid a \in A\}$, so $\mathrm{id}_A(a) = a$ for all $a \in A$.
> 2. The **inclusion map** of $C$ into $A$ is $\iota_C^A := \{(c, c) \in C \times A \mid c \in C\}$, written $\iota_C^A: C \hookrightarrow A$, with $\iota_C^A(c) = c$ for all $c \in C$.
> 3. Given a function $f: A \to B$, the **restriction** of $f$ to $C$ is the function $f|_C: C \to B$ defined by
>    $$
>    f|_C := f \cap (C \times B) = f \circ \iota_C^A,
>    $$
>    so $f|_C(c) = f(c)$ for all $c \in C$. (Conversely, $f$ is called an **extension** of $f|_C$ to $A$.)

Verify immediately from Proposition 3.5.1 that for every function $f: A \to B$, we have $f \circ \mathrm{id}_A = f$ and $\mathrm{id}_B \circ f = f$ (the identity maps act as two-sided neutral elements for composition!).

## Direct Images and Preimages

A function $f: A \to B$ maps individual elements of $A$ to individual elements of $B$. Equally useful is lifting $f$ to act on *subsets* of $A$ (moving forward) and on *subsets* of $B$ (pulling backward).

> [!abstract] Definition: Direct Image and Preimage (Inverse Image)
> Let $f: A \to B$ be a function.
> 1. For any subset $X \subseteq A$, the **direct image** (or simply **image**) of $X$ under $f$ is the subset of $B$ defined by
>    $$
>    f[X] := \big\{b \in B \mid \exists a \in X \, (f(a) = b)\big\}.
>    $$
> 2. For any subset $Y \subseteq B$, the **preimage** (or **inverse image**) of $Y$ under $f$ is the subset of $A$ defined by
>    $$
>    f^{-1}[Y] := \big\{a \in A \mid f(a) \in Y\big\}.
>    $$

Both $f[X]$ and $f^{-1}[Y]$ exist in $\mathsf{ZF}$ immediately by Separation (on $B$ and $A$, respectively). Note the immediate special cases: $f[\emptyset] = \emptyset$, $f[A] = \mathrm{ran}(f)$, $f^{-1}[\emptyset] = \emptyset$, and $f^{-1}[B] = A$.

> [!warning] Two Classic Notational Pitfalls: $f^{-1}[Y]$ vs. $f^{-1}$, and $f[X]$ vs. $f(X)$
> 1. **Preimage does NOT require an inverse function!** The notation $f^{-1}[Y]$ is defined for *every* function $f: A \to B$ and *every* subset $Y \subseteq B$, even when $f$ is neither injective nor surjective and therefore has *no* inverse function $f^{-1}: B \to A$. (Indeed, viewing $f^{-1} \subseteq B \times A$ purely as the *inverse relation* from Section 3.3, $f^{-1}[Y] = \{a \in A \mid \exists b \in Y \, ((b, a) \in f^{-1})\}$—which explains why the notation $f^{-1}[Y]$ is completely harmonious!)
> 2. **Why square brackets $f[X]$ instead of $f(X)$?** In pure set theory, a set $X$ can simultaneously be *both* an element of $A$ and a subset of $A$! For example, on $A = \{\emptyset, \{\emptyset\}\}$, take $X = \{\emptyset\}$: we have both $X \in A$ and $X \subseteq A$. Writing $f(X)$ denotes the value of $f$ at the single element $X \in A$, whereas writing $f[X] = \{f(\emptyset)\}$ denotes the direct image of the subset $X \subseteq A$—which are generally completely different sets! Using square brackets $f[X]$ and $f^{-1}[Y]$ eliminates this ambiguity forever.

How do direct images and preimages interact with arbitrary unions, arbitrary intersections, and relative complements? Pay close attention to the striking asymmetry we are about to prove: **preimages preserve every single Boolean set operation faithfully**, whereas **direct images preserve unions but can fail to preserve intersections and complements!**

> [!theorem] Theorem 3.5.3 (Image and Preimage Preservation Laws)
> Let $f: A \to B$ be a function.
> 1. **Direct image laws:** For every family of subsets $\mathcal{X} \subseteq \mathcal{P}(A)$, the family $\{f[X] \mid X \in \mathcal{X}\}$ is a set in $\mathsf{ZF}$, and:
>    - $f\Big[\bigcup \mathcal{X}\Big] = \bigcup \{f[X] \mid X \in \mathcal{X}\}$.
>    - If $\mathcal{X} \neq \emptyset$, then $f\Big[\bigcap \mathcal{X}\Big] \subseteq \bigcap \{f[X] \mid X \in \mathcal{X}\}$.
> 2. **Preimage laws:** For every family of subsets $\mathcal{Y} \subseteq \mathcal{P}(B)$ and every subset $Y \subseteq B$, the family $\{f^{-1}[Y] \mid Y \in \mathcal{Y}\}$ is a set in $\mathsf{ZF}$, and:
>    - $f^{-1}\Big[\bigcup \mathcal{Y}\Big] = \bigcup \{f^{-1}[Y] \mid Y \in \mathcal{Y}\}$.
>    - If $\mathcal{Y} \neq \emptyset$, then $f^{-1}\Big[\bigcap \mathcal{Y}\Big] = \bigcap \{f^{-1}[Y] \mid Y \in \mathcal{Y}\}$.
>    - $f^{-1}[B \setminus Y] = A \setminus f^{-1}[Y]$.
> 3. **Round-trip inclusions:** For every $X \subseteq A$ and every $Y \subseteq B$:
>    - $X \subseteq f^{-1}\big[f[X]\big]$.
>    - $f\big[f^{-1}[Y]\big] \subseteq Y$.

**Proof:**
First, justify set-existence of the two image families without even needing Replacement: since $f[X] \in \mathcal{P}(B)$ for every $X \in \mathcal{X}$ and $f^{-1}[Y] \in \mathcal{P}(A)$ for every $Y \in \mathcal{Y}$, Power Set and Separation yield
$$
\begin{aligned}
\mathcal{F}_1 &:= \{Z \in \mathcal{P}(B) \mid \exists X \in \mathcal{X} \, (Z = f[X])\} = \{f[X] \mid X \in \mathcal{X}\}, \\
\mathcal{F}_2 &:= \{W \in \mathcal{P}(A) \mid \exists Y \in \mathcal{Y} \, (W = f^{-1}[Y])\} = \{f^{-1}[Y] \mid Y \in \mathcal{Y}\}.
\end{aligned}
$$
Moreover, $\mathcal{F}_1$ is nonempty whenever $\mathcal{X} \neq \emptyset$, and $\mathcal{F}_2$ is nonempty whenever $\mathcal{Y} \neq \emptyset$.

1. **Direct image laws:**
   - For arbitrary union, let $b \in B$ (since both sides are subsets of $B$). Then:
     $$
     \begin{aligned}
     b \in f\Big[\bigcup \mathcal{X}\Big] &\iff \exists a \in \bigcup \mathcal{X} \, \big(f(a) = b\big) \\
     &\iff \exists a \exists X \in \mathcal{X} \, \big(a \in X \land f(a) = b\big) \\
     &\iff \exists X \in \mathcal{X} \exists a \in X \, \big(f(a) = b\big) \\
     &\iff \exists X \in \mathcal{X} \, \big(b \in f[X]\big) \\
     &\iff b \in \bigcup \mathcal{F}_1.
     \end{aligned}
     $$
     By Extensionality, $f[\bigcup \mathcal{X}] = \bigcup \{f[X] \mid X \in \mathcal{X}\}$.
   - For arbitrary intersection (with $\mathcal{X} \neq \emptyset$), let $b \in f[\bigcap \mathcal{X}]$. Then there exists $a \in \bigcap \mathcal{X}$ such that $f(a) = b$. For *every* $X \in \mathcal{X}$, since $a \in \bigcap \mathcal{X}$ we have $a \in X$, and therefore $b = f(a) \in f[X]$. Thus $\forall Z \in \mathcal{F}_1 \, (b \in Z)$, meaning $b \in \bigcap \mathcal{F}_1$. Hence $f[\bigcap \mathcal{X}] \subseteq \bigcap \{f[X] \mid X \in \mathcal{X}\}$.

2. **Preimage laws:** Every set involved is a subset of $A$, so let $a \in A$.
   - For arbitrary union:
     $$
     \begin{aligned}
     a \in f^{-1}\Big[\bigcup \mathcal{Y}\Big] &\iff f(a) \in \bigcup \mathcal{Y} \\
     &\iff \exists Y \in \mathcal{Y} \, \big(f(a) \in Y\big) \\
     &\iff \exists Y \in \mathcal{Y} \, \big(a \in f^{-1}[Y]\big) \\
     &\iff a \in \bigcup \mathcal{F}_2.
     \end{aligned}
     $$
   - For arbitrary intersection (with $\mathcal{Y} \neq \emptyset$):
     $$
     \begin{aligned}
     a \in f^{-1}\Big[\bigcap \mathcal{Y}\Big] &\iff f(a) \in \bigcap \mathcal{Y} \\
     &\iff \forall Y \in \mathcal{Y} \, \big(f(a) \in Y\big) \\
     &\iff \forall Y \in \mathcal{Y} \, \big(a \in f^{-1}[Y]\big) \\
     &\iff a \in \bigcap \mathcal{F}_2.
     \end{aligned}
     $$
   - For relative complement: since $f(a) \in B$ automatically for every $a \in A$,
     $$
     \begin{aligned}
     a \in f^{-1}[B \setminus Y] &\iff f(a) \in B \setminus Y \\
     &\iff f(a) \notin Y \\
     &\iff a \notin f^{-1}[Y] \\
     &\iff a \in A \setminus f^{-1}[Y].
     \end{aligned}
     $$
   By Extensionality, all three preimage identities hold!

3. **Round-trip inclusions:**
   - Let $x \in X$. Then $f(x) \in f[X]$ by definition of direct image, which by definition of preimage means $x \in f^{-1}[f[X]]$. Thus $X \subseteq f^{-1}[f[X]]$.
   - Let $b \in f[f^{-1}[Y]]$. Then there exists $a \in f^{-1}[Y]$ such that $f(a) = b$. By definition of preimage, $a \in f^{-1}[Y]$ means $f(a) \in Y$, so $b \in Y$. Thus $f[f^{-1}[Y]] \subseteq Y$. $\blacksquare$

Why did the proof of $f[\bigcap \mathcal{X}] \subseteq \bigcap \{f[X] \mid X \in \mathcal{X}\}$ fail to reverse? Think about the logic of quantifiers! Saying $b \in \bigcap \{f[X] \mid X \in \mathcal{X}\}$ means $\forall X \in \mathcal{X} \exists a \in X \, (f(a) = b)$: each $X$ has *its own* preimage $a_X \in X$ sent to $b$, which might be *different* elements of $A$! Saying $b \in f[\bigcap \mathcal{X}]$ means $\exists a \forall X \in \mathcal{X} \, (a \in X \land f(a) = b)$: a *single* element $a$ belongs to *every* $X$ and maps to $b$. Switching $\forall X \exists a$ to $\exists a \forall X$ fails unless $f$ is incapable of sending two distinct elements of $A$ to the same $b$—that is, unless $f$ is **injective**! We will prove this exact equivalence in Worked Example 1 below.

## Injectivity, Surjectivity, Bijectivity, and Inverses

Let us now introduce the three fundamental structural classes of functions and characterize them completely in terms of left, right, and two-sided inverses—revealing along the way our very first glimpse of where the Axiom of Choice quietly enters mathematics!

> [!abstract] Definition: Injective, Surjective, and Bijective Functions; One-Sided and Two-Sided Inverses
> Let $f: A \to B$ be a function.
> 1. $f$ is **injective** (or **one-to-one**) if distinct inputs yield distinct outputs:
>    $$
>    \forall a_1, a_2 \in A \, \big(f(a_1) = f(a_2) \to a_1 = a_2\big).
>    $$
> 2. $f$ is **surjective** (or **onto $B$**) if every element of the codomain is hit:
>    $$
>    \forall b \in B \exists a \in A \, \big(f(a) = b\big) \qquad \big(\text{equivalently, } \mathrm{ran}(f) = B\big).
>    $$
> 3. $f$ is **bijective** (a **bijection** or **one-to-one correspondence**) if $f$ is both injective and surjective.
> 4. A function $g: B \to A$ is called:
>    - a **left inverse** (or **retraction**) of $f$ if $g \circ f = \mathrm{id}_A$;
>    - a **right inverse** (or **section**) of $f$ if $f \circ g = \mathrm{id}_B$;
>    - a **two-sided inverse** (or simply **inverse**) of $f$ if both $g \circ f = \mathrm{id}_A$ and $f \circ g = \mathrm{id}_B$.

Notice how cleanly left inverses characterize injections—with one essential boundary condition ($A \neq \emptyset$)!

> [!theorem] Theorem 3.5.4 (Left Inverses Characterize Injections)
> Let $f: A \to B$ be a function with $A \neq \emptyset$. Then $f$ is injective if and only if $f$ possesses a left inverse $g: B \to A$ (satisfying $g \circ f = \mathrm{id}_A$).

**Proof:**
($\Leftarrow$) Suppose there exists $g: B \to A$ such that $g \circ f = \mathrm{id}_A$. (Notice this direction does not even require $A \neq \emptyset$!) Let $a_1, a_2 \in A$ satisfy $f(a_1) = f(a_2)$. Applying $g$ to both sides yields
$$
a_1 = \mathrm{id}_A(a_1) = (g \circ f)(a_1) = g(f(a_1)) = g(f(a_2)) = (g \circ f)(a_2) = \mathrm{id}_A(a_2) = a_2.
$$
Thus $f$ is injective.

($\Rightarrow$) Conversely, assume $f$ is injective and $A \neq \emptyset$. Because $A \neq \emptyset$, fix a single arbitrary element $a_0 \in A$ (this single instantiation uses only existential instantiation in first-order logic—no Axiom of Choice!). Intuitively, we define $g(b)$ to undo $f$ whenever $b$ lies in $\mathrm{ran}(f)$, and send every leftover element $b \in B \setminus \mathrm{ran}(f)$ to our default element $a_0$. Formally, apply Separation to $B \times A$ to define
$$
g := \Big\{(b, a) \in B \times A \mid \big(b \in \mathrm{ran}(f) \land f(a) = b\big) \lor \big(b \notin \mathrm{ran}(f) \land a = a_0\big)\Big\}.
$$
Let us verify that $g: B \to A$ is a function:
- *Totality on $B$:* Let $b \in B$. If $b \in \mathrm{ran}(f)$, then there exists $a \in A$ with $f(a) = b$, so $(b, a) \in g$. If $b \notin \mathrm{ran}(f)$, then $(b, a_0) \in g$.
- *Single-valuedness:* Suppose $(b, a_1) \in g$ and $(b, a_2) \in g$.
  - If $b \in \mathrm{ran}(f)$, then $f(a_1) = b = f(a_2)$, so **injectivity of $f$** forces $a_1 = a_2$.
  - If $b \notin \mathrm{ran}(f)$, then $a_1 = a_0$ and $a_2 = a_0$, so $a_1 = a_2$.

Thus $g: B \to A$ is a well-defined function. Finally, let $a \in A$ and set $b := f(a)$. Then $b \in \mathrm{ran}(f)$ and $f(a) = b$, so $(b, a) \in g$, meaning $g(f(a)) = g(b) = a = \mathrm{id}_A(a)$. By Proposition 3.5.1, $g \circ f = \mathrm{id}_A$. $\blacksquare$

Why was the hypothesis $A \neq \emptyset$ indispensable in Theorem 3.5.4? Suppose $A = \emptyset$ and $B = \{\emptyset\} \neq \emptyset$. Then the empty function $\emptyset: \emptyset \to \{\emptyset\}$ is vacuously injective (there are no $a_1, a_2 \in \emptyset$ to violate injectivity!), yet no left inverse $g: \{\emptyset\} \to \emptyset$ can exist because $\emptyset^{\{\emptyset\}} = \emptyset$!

Now look at the dual question for **right inverses** and **surjections**. Half of the characterization is effortless in $\mathsf{ZF}$:

> [!theorem] Proposition 3.5.5 (Right Inverses Imply Surjectivity)
> Let $f: A \to B$ be a function. If $f$ possesses a right inverse $h: B \to A$ (satisfying $f \circ h = \mathrm{id}_B$), then $f$ is surjective.

**Proof:**
Let $b \in B$. Set $a := h(b) \in A$. Then
$$
f(a) = f(h(b)) = (f \circ h)(b) = \mathrm{id}_B(b) = b,
$$
proving $\forall b \in B \exists a \in A \, (f(a) = b)$, so $f$ is surjective. $\blacksquare$

What about the converse of Proposition 3.5.5: *does every surjective function $f: A \to B$ possess a right inverse $h: B \to A$?* Pause and try to prove it inside $\mathsf{ZF}$!

Suppose $f: A \to B$ is surjective. For *each* $b \in B$, surjectivity guarantees that the fiber $f^{-1}[\{b\}] = \{a \in A \mid f(a) = b\}$ is nonempty. To build a right inverse $h: B \to A$, we need to choose one element $h(b) \in f^{-1}[\{b\}]$ for *every* $b \in B$ simultaneously! Wait: in Theorem 3.5.4, we only needed to pick a *single* default element $a_0 \in A$ once and for all, while injectivity guaranteed that every nonempty fiber $f^{-1}[\{b\}]$ had a *unique* element—leaving zero ambiguity. For a general surjection $f: A \to B$, however, $B$ may be infinite and each fiber $f^{-1}[\{b\}]$ may contain many elements with no uniform $\mathcal{L}_{\in}$-formula capable of singling out one element from each fiber!

> [!note] The Shadow of the Axiom of Choice
> Can we prove in $\mathsf{ZF}$ alone that every surjection $f: A \to B$ has a right inverse? **No!** As we will prove in Chapter 6, the principle
> *"Every surjective function $f: A \to B$ admits a right inverse $h: B \to A$"*
> is logically **equivalent over $\mathsf{ZF}$** to the **Axiom of Choice ($\mathsf{AC}$)**! This is why the left-inverse theorem (Theorem 3.5.4) is a theorem of $\mathsf{ZF}$, whereas the full right-inverse characterization of surjections requires $\mathsf{ZFC}$.

What happens, however, when $f: A \to B$ is **bijective**—both injective *and* surjective? Then every fiber $f^{-1}[\{b\}]$ is nonempty (by surjectivity) and contains *at most one* element (by injectivity)—so every fiber is a **singleton**, leaving *no choices to make*! Consequently, bijections *always* possess a unique two-sided inverse purely in $\mathsf{ZF}$, without any appeal to the Axiom of Choice and without even requiring $A \neq \emptyset$!

> [!theorem] Theorem 3.5.6 (Two-Sided Inverses Characterize Bijections — Without Choice)
> Let $f: A \to B$ be any function (even if $A = \emptyset$). Then $f$ is bijective if and only if $f$ possesses a two-sided inverse $g: B \to A$ (satisfying $g \circ f = \mathrm{id}_A$ and $f \circ g = \mathrm{id}_B$). Moreover, when such a function $g$ exists, it is **unique** and coincides with the inverse relation $f^{-1}$ from Section 3.3.

**Proof:**
($\Leftarrow$) Suppose $g: B \to A$ satisfies $g \circ f = \mathrm{id}_A$ and $f \circ g = \mathrm{id}_B$. As noted in the proof of Theorem 3.5.4, $g \circ f = \mathrm{id}_A$ implies $f$ is injective (without needing $A \neq \emptyset$); by Proposition 3.5.5, $f \circ g = \mathrm{id}_B$ implies $f$ is surjective. Hence $f$ is bijective.

($\Rightarrow$) Assume $f: A \to B$ is bijective. Consider the inverse relation $f^{-1} \subseteq B \times A$ from Section 3.3:
$$
f^{-1} = \{(b, a) \in B \times A \mid (a, b) \in f\} = \{(b, a) \in B \times A \mid f(a) = b\}.
$$
We verify purely in $\mathsf{ZF}$ that $f^{-1}$ is a function from $B$ to $A$:
- *Totality on $B$:* Let $b \in B$. Since $f$ is surjective, there exists $a \in A$ with $f(a) = b$, so $(b, a) \in f^{-1}$.
- *Single-valuedness:* Suppose $(b, a_1) \in f^{-1}$ and $(b, a_2) \in f^{-1}$. Then $f(a_1) = b = f(a_2)$, so injectivity of $f$ yields $a_1 = a_2$.

Thus $f^{-1}: B \to A$ is a function. Let us check both compositions:
- For any $a \in A$, $(a, f(a)) \in f$ implies $(f(a), a) \in f^{-1}$, so $f^{-1}(f(a)) = a = \mathrm{id}_A(a)$; by Proposition 3.5.1, $f^{-1} \circ f = \mathrm{id}_A$.
- For any $b \in B$, setting $a := f^{-1}(b)$ means $(b, a) \in f^{-1}$, hence $(a, b) \in f$, so $f(f^{-1}(b)) = f(a) = b = \mathrm{id}_B(b)$; by Proposition 3.5.1, $f \circ f^{-1} = \mathrm{id}_B$.

Finally, for **uniqueness**, we prove something even stronger: if $g: B \to A$ is *any* left inverse of $f$ and $h: B \to A$ is *any* right inverse of $f$, then $g = h$! Indeed, using associativity of composition (Proposition 3.5.2) and the identity laws:
$$
g = g \circ \mathrm{id}_B = g \circ (f \circ h) = (g \circ f) \circ h = \mathrm{id}_A \circ h = h.
$$
In particular, any two-sided inverse $g$ of $f$ must equal $f^{-1}$. $\blacksquare$

> [!figure] Figure Placeholder: Figure 3.5 - Fibers, One-Sided Inverses, and Where Choice Enters
> *Contrasts fiber sizes and inverse existence for injective ($\mathsf{ZF}$ left inverse with default $a_0$), surjective (right inverse converse equivalent to AC), and bijective maps (unique two-sided inverse $f^{-1}$ in $\mathsf{ZF}$).*
> *Visualization file:* `tempp/Visualization/Foundations of Mathematics/Ch03 - Axiomatic Set Theory (ZFC)/fig_3_5_function_fibers_and_inverses/fig_3_5_function_fibers_and_inverses.webp`

Notice that if $f: A \to B$ is a bijection, then $f^{-1}: B \to A$ is also a bijection (since $f$ is its two-sided inverse!), and $(f^{-1})^{-1} = f$. Let us close the theory of Section 3.5 by recording how injectivity, surjectivity, and bijectivity behave under composition.

> [!theorem] Proposition 3.5.7 (Composition Preserves Injectivity, Surjectivity, and Bijectivity)
> Let $f: A \to B$ and $g: B \to C$ be functions.
> 1. If $f$ and $g$ are injective, then $g \circ f: A \to C$ is injective.
> 2. If $f$ and $g$ are surjective, then $g \circ f: A \to C$ is surjective.
> 3. If $f$ and $g$ are bijective, then $g \circ f: A \to C$ is bijective, with inverse $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.

**Proof:**
1. Suppose $f$ and $g$ are injective, and let $a_1, a_2 \in A$ satisfy $(g \circ f)(a_1) = (g \circ f)(a_2)$, i.e., $g(f(a_1)) = g(f(a_2))$. Since $g$ is injective, $f(a_1) = f(a_2)$. Since $f$ is injective, $a_1 = a_2$. Hence $g \circ f$ is injective.
2. Suppose $f$ and $g$ are surjective, and let $c \in C$. Since $g$ is surjective, there exists $b \in B$ with $g(b) = c$. Since $f$ is surjective, there exists $a \in A$ with $f(a) = b$. Then $(g \circ f)(a) = g(f(a)) = g(b) = c$, proving $g \circ f$ is surjective.
3. If $f$ and $g$ are bijective, then $g \circ f$ is both injective (by (1)) and surjective (by (2)), hence bijective. Its inverse relation $(g \circ f)^{-1}$ equals $f^{-1} \circ g^{-1}$ immediately by our reversal law in Section 3.3 (or directly by checking $(f^{-1} \circ g^{-1}) \circ (g \circ f) = \mathrm{id}_A$ and $(g \circ f) \circ (f^{-1} \circ g^{-1}) = \mathrm{id}_C$ and invoking uniqueness in Theorem 3.5.6). $\blacksquare$

Let us wrap up Chapter 3 with two illuminating worked examples that sharpen our command of direct images, injectivity, surjectivity, and composition.

> [!example] Example: Characterizing Injectivity via Preservation of Binary Intersections
> Let $f: A \to B$ be a function. Prove in $\mathsf{ZF}$ that $f$ is injective if and only if
> $$
> f[X \cap Y] = f[X] \cap f[Y] \qquad \text{for all } X, Y \subseteq A.
> $$

**Solution:**
($\Rightarrow$) Assume $f$ is injective, and let $X, Y \subseteq A$. By Theorem 3.5.3(1) (applied to $\mathcal{X} = \{X, Y\}$), we already know $f[X \cap Y] \subseteq f[X] \cap f[Y]$. For the reverse inclusion, let $b \in f[X] \cap f[Y]$. Then $b \in f[X]$ and $b \in f[Y]$, so there exist $x \in X$ and $y \in Y$ such that $f(x) = b$ and $f(y) = b$. Since $f(x) = f(y)$ and $f$ is **injective**, we must have $x = y$! Consequently, $x \in X \cap Y$ and $f(x) = b$, which places $b \in f[X \cap Y]$. By Extensionality, $f[X \cap Y] = f[X] \cap f[Y]$.

($\Leftarrow$) Conversely, assume $f[X \cap Y] = f[X] \cap f[Y]$ holds for all subsets $X, Y \subseteq A$. To prove $f$ is injective, let $a_1, a_2 \in A$ satisfy $f(a_1) = f(a_2)$, and suppose toward a contradiction that $a_1 \neq a_2$. Consider the singleton subsets $X := \{a_1\} \subseteq A$ and $Y := \{a_2\} \subseteq A$.
- Since $a_1 \neq a_2$, we have $X \cap Y = \{a_1\} \cap \{a_2\} = \emptyset$, so $f[X \cap Y] = f[\emptyset] = \emptyset$.
- On the other hand, $f[X] = \{f(a_1)\}$ and $f[Y] = \{f(a_2)\} = \{f(a_1)\}$, so
  $$
  f[X] \cap f[Y] = \{f(a_1)\} \cap \{f(a_1)\} = \{f(a_1)\} \neq \emptyset.
  $$

Thus $f[X \cap Y] = \emptyset \neq \{f(a_1)\} = f[X] \cap f[Y]$, contradicting our hypothesis! Therefore $a_1 = a_2$, proving that $f$ is injective. $\blacksquare$

> [!example] Example: Deductions from the Surjectivity and Bijectivity of a Composite $g \circ f$
> Let $f: A \to B$ and $g: B \to C$ be functions.
> 1. Prove that if $g \circ f: A \to C$ is surjective, then $g: B \to C$ is surjective.
> 2. Show by constructing explicit pure sets $A, B, C$ and functions $f, g$ in $\mathsf{ZF}$ that $g \circ f$ can be **bijective** even though $f$ is *not* surjective and $g$ is *not* injective.

**Solution:**
1. Assume $g \circ f: A \to C$ is surjective, and let $c \in C$ be arbitrary. By surjectivity of $g \circ f$, there exists $a \in A$ such that $(g \circ f)(a) = c$, i.e., $g(f(a)) = c$. Setting $b := f(a) \in B$, we have found $b \in B$ with $g(b) = c$. Since $c \in C$ was arbitrary, $g$ is surjective.

2. Let $u := \emptyset$ and $v := \{\emptyset\}$ (so $u \neq v$). Define our three sets purely in $\mathsf{ZF}$ by
   $$
   A := \{u\}, \qquad B := \{u, v\}, \qquad C := \{u\}.
   $$
   Define $f: A \to B$ by $f := \{(u, u)\}$ (the inclusion map $u \mapsto u$) and define $g: B \to C$ by $g := \{(u, u), (v, u)\}$ (the constant map sending both $u$ and $v$ to $u$). Verify all four claims cleanly:
   - Clearly $f: A \to B$ and $g: B \to C$ are valid functions.
   - What is $g \circ f: A \to C$? Its only input is $u \in A$, and $(g \circ f)(u) = g(f(u)) = g(u) = u$. Thus $g \circ f = \{(u, u)\} = \mathrm{id}_{\{u\}}$, which is trivially **bijective**!
   - Yet $f$ is **not surjective**: $v \in B$, while $\mathrm{ran}(f) = \{u\}$ and $v \neq u$, so $v \notin \mathrm{ran}(f)$.
   - And $g$ is **not injective**: $u, v \in B$ satisfy $u \neq v$, yet $g(u) = u = g(v)$.

   Notice how cleanly this connects back to Theorems 3.5.4 and Proposition 3.5.5: when $g \circ f = \mathrm{id}_A$ (a bijection!), $g$ is merely a *left inverse* of $f$ and $f$ is merely a *right inverse* of $g$—forcing $f$ to be injective and $g$ to be surjective, while leaving $B$ free to contain extra "unused" elements like $v$ that prevent $f$ from being surjective and $g$ from being injective! $\blacksquare$

## 3.5 Exercises

### Problem 3.5.1: Characterizing Injectivity and Surjectivity via Image–Preimage Round-Trips

> [!abstract] Problem Statement
> Let $f: A \to B$ be a function. Prove in $\mathsf{ZF}$:
> 1. $f$ is injective if and only if $f^{-1}\big[f[X]\big] = X$ for every subset $X \subseteq A$.
> 2. $f$ is surjective if and only if $f\big[f^{-1}[Y]\big] = Y$ for every subset $Y \subseteq B$.

### Problem 3.5.2: Currying (The Exponential Law for Function Sets)

> [!abstract] Problem Statement
> Let $A, B, C$ be arbitrary sets. Construct an explicit bijection
> $$
> \Phi: C^{A \times B} \to (C^B)^A
> $$
> purely in $\mathsf{ZF}$, and prove rigorously that $\Phi$ is well-defined, injective, and surjective. (Make sure your proof explicitly covers all edge cases in which one or more of $A, B, C$ is empty!)

### Problem 3.5.3: Distributivity of Function Sets Over Cartesian Products

> [!abstract] Problem Statement
> Let $A, B, C$ be arbitrary sets. Construct an explicit bijection
> $$
> \Psi: (B \times C)^A \to B^A \times C^A
> $$
> purely in $\mathsf{ZF}$, and prove rigorously that $\Psi$ is well-defined, injective, and surjective (including all empty-set boundary cases).

### Problem 3.5.4: Cancellation Laws (Monomorphisms and Epimorphisms in the Universe of Sets)

> [!abstract] Problem Statement
> Let $f: A \to B$ be a function. Prove in $\mathsf{ZF}$:
> 1. **(Left-cancellation characterizes injections):** $f$ is injective if and only if for every set $X$ and all functions $h_1, h_2: X \to A$,
>    $$
>    f \circ h_1 = f \circ h_2 \implies h_1 = h_2.
>    $$
> 2. **(Right-cancellation characterizes surjections):** $f$ is surjective if and only if for every set $Y$ and all functions $g_1, g_2: B \to Y$,
>    $$
>    g_1 \circ f = g_2 \circ f \implies g_1 = g_2.
>    $$

### Problem 3.5.5: Injectivity and Surjectivity of Composite Functions

> [!abstract] Problem Statement
> Let $f: A \to B$ and $g: B \to C$ be functions. Prove in $\mathsf{ZF}$:
> 1. If $g \circ f$ is injective, then $f$ is injective.
> 2. If $g \circ f$ is injective and $f$ is surjective, then $g$ is injective.
> 3. If $g \circ f$ is surjective and $g$ is injective, then $f$ is surjective.
> 4. If $g \circ f$ is bijective, prove that $f$ is surjective if and only if $g$ is injective (and when either holds, both $f$ and $g$ are bijective).

### Problem 3.5.6: Direct Image and Set Difference

> [!abstract] Problem Statement
> Let $f: A \to B$ be a function. Prove in $\mathsf{ZF}$:
> 1. For all subsets $X, Y \subseteq A$, $f[X] \setminus f[Y] \subseteq f[X \setminus Y]$.
> 2. $f[X \setminus Y] = f[X] \setminus f[Y]$ holds for all subsets $X, Y \subseteq A$ if and only if $f$ is injective.
> 3. $f[A \setminus X] = B \setminus f[X]$ holds for all subsets $X \subseteq A$ if and only if $f$ is bijective.

---

# Skeleton Index

## 3.1 Naive Set Theory and the Crisis of Paradoxes

### Cantor's Naive Conception and Unrestricted Comprehension
- State Cantor's informal conception of a set and the two implicit principles of naive set theory.
- State the formal first-order schema of **Unrestricted Comprehension** in $\mathcal{L}_{\in} = \{\in\}$, including its variable-freshness condition.

### Russell's Paradox and Cantor's Paradox
- State and prove **Theorem 3.1.1 (Russell's Paradox)** directly from Unrestricted Comprehension in first-order logic.
- State and prove **Theorem 3.1.2 (Cantor's Paradox — Naive Formulation)** and explain the structural relationship between Cantor's diagonal argument and Russell's Paradox.

### The Iterative Hierarchy and Sets vs. Proper Classes
- Explain the conceptual flaw behind Unrestricted Comprehension and describe how the **Iterative (Cumulative) Hierarchy** of sets resolves both Russell's and Cantor's paradoxes.
- Distinguish between **sets** and **proper classes** in $\mathsf{ZF}$, and explain how the status of proper classes prevents self-membership paradoxes.

### Framing ZFC as a First-Order Theory in $\mathcal{L}_{\in}$
- Describe the primitive vocabulary of $\mathcal{L}_{\in} = \{\in\}$ and explain how familiar set-theoretic symbols are introduced as definitional abbreviations within $\mathsf{ZF}$.
- **Example (Deriving a Contradiction from a Universal Set via Restricted Separation):** Suppose we abandon Unrestricted Comprehension and assume only the restricted principle that for any existing set $A$, the subcollection $B = \{x \in A \mid x \notin x\}$ exists as a set. Show that even under this weakened principle, no universal set $V$ (satisfying $\forall x \, (x \in V)$) can exist.
- **Example (Membership ($\in$) versus Inclusion ($\subseteq$) on Nested Sets):** Let $a = \emptyset$, $b = \{\emptyset\}$, and $c = \{\emptyset, \{\emptyset\}\}$. (1) Prove that $a$, $b$, and $c$ are pairwise distinct. (2) Determine, with justification, which of the relations $x \in y$ and $x \subseteq y$ hold among $x, y \in \{a, b, c\}$.
- Complete Problems 3.1.1–3.1.5 in Section 3.1 Exercises.

## 3.2 The Zermelo–Fraenkel Axioms

### Axioms 1–5: Identity and Elementary Set Constructions
- State the **Axiom of Extensionality** in $\mathcal{L}_{\in}$, explain how it combines with the equality congruence axiom from Chapter 2, and explain why it guarantees uniqueness for sets defined by membership conditions.
- State the **Axiom of the Empty Set**, and state and prove **Proposition 3.2.1 (Uniqueness of the Empty Set)**.
- State the **Axiom of Pairing**, define unordered pairs and singletons, and state and prove **Lemma 3.2.2 (Equality of Unordered Pairs)**.
- State the **Axiom of Union**, define arbitrary union $\bigcup \mathcal{F}$, binary union $A \cup B$, and the successor operation $S(x)$, and evaluate the boundary cases $\bigcup \emptyset$ and $\bigcup \{A\}$.
- Define **subset** ($A \subseteq B$) and **proper subset** ($A \subsetneq B$), state the **Axiom of Power Set**, and justify the notation $\mathcal{P}(A)$.

### Axioms 6–7: The Two Axiom Schemas
- State the **Axiom Schema of Separation (Comprehension)** in $\mathcal{L}_{\in}$ with parameters, and explain the necessity of the variable-freshness condition.
- State and prove **Theorem 3.2.3 (No Universal Set)** and explain how Separation resolves Russell's Paradox.
- Motivate the limitation of Zermelo set theory ($\mathsf{Z}$), state the **Axiom Schema of Replacement** in $\mathcal{L}_{\in}$, and explain its conceptual difference from Separation and its future role in Chapter 7.
- State and prove **Theorem 3.2.4 (Replacement Implies Separation)**.

### Axioms 8–9: Infinity and Foundation
- Define an **inductive set**, state the **Axiom of Infinity** in $\mathcal{L}_{\in}$, explain why Axioms 1–7 cannot prove the existence of an infinite set, and note why Infinity does not specify a unique set.
- State the **Axiom of Foundation (Regularity)** in $\mathcal{L}_{\in}$, interpret it within the cumulative hierarchy, and state and prove **Theorem 3.2.5 (No Self-Membership and No 2-Cycles)**.
- Identify how $\mathsf{ZF}$ relates to $\mathsf{ZFC}$ via the tenth axiom deferred to Chapter 6.

### Intersection, Set Difference, and Boolean Set Algebra
- State and prove **Proposition 3.2.6 (Existence and Uniqueness of Arbitrary Intersections)** for nonempty families, and explain why the nonemptiness hypothesis is required.
- Define **binary intersection**, **disjoint sets**, **relative complement**, and **symmetric difference**, and explain why absolute complement does not exist in $\mathsf{ZF}$.
- State and prove **Theorem 3.2.7 (Boolean Set Algebra Laws)**, including the set-existence justification in the generalized distributive law.
- **Example (Iterated Power Sets of $\emptyset$ and the Nonexistence of $\bigcap \emptyset$):** (1) Prove in $\mathsf{ZF}$ that $\mathcal{P}(\emptyset) = \{\emptyset\}$ and $\mathcal{P}(\mathcal{P}(\emptyset)) = \{\emptyset, \{\emptyset\}\}$, and verify that $\emptyset \neq \{\emptyset\}$. (2) Prove rigorously in $\mathsf{ZF}$ that there is no set $W$ satisfying $\forall x \, \big(x \in W \leftrightarrow \forall A \, (A \in \emptyset \to x \in A)\big)$—that is, $\bigcap \emptyset$ does not exist as a set.
- **Example (Proving a Generalized De Morgan Law):** Let $X$ be any set and let $\mathcal{F}$ be any nonempty family of sets. (1) Justify why $\mathcal{H} = \{X \setminus A \mid A \in \mathcal{F}\}$ is a legitimate, nonempty set in $\mathsf{ZF}$ without using Replacement. (2) Prove $X \setminus \bigcup \mathcal{F} = \bigcap \{X \setminus A \mid A \in \mathcal{F}\}$. (3) Explain precisely why the hypothesis $\mathcal{F} \neq \emptyset$ cannot be omitted.
- Complete Problems 3.2.1–3.2.6 in Section 3.2 Exercises.

## 3.3 Ordered Pairs, Cartesian Products, and Relations

### Kuratowski's Ordered Pair
- Explain why order is not inherent in sets and define the **Kuratowski ordered pair** $(a, b)$.
- State and prove **Theorem 3.3.1 (Characteristic Property of Kuratowski Ordered Pairs)**, carefully treating all cases and identifying which axioms are used.

### Cartesian Products in $\mathsf{ZF}$
- State and prove **Theorem 3.3.2 (Existence and Uniqueness of Cartesian Products)** in $\mathsf{ZF}$, and characterize when $A \times B = \emptyset$.

### Binary Relations, Domain, Range, Inverse, and Composition
- Define a **binary relation**, a relation from $A$ to $B$, and a relation on $A$.
- State and prove **Proposition 3.3.3 (Existence of Domain, Range, and Field)** for an arbitrary binary relation $R$ purely in $\mathsf{ZF}$.
- Define the **inverse relation** $R^{-1}$ and the **composition** $S \circ R$, verify their existence in $\mathsf{ZF}$, and explain the right-to-left composition convention.
- State and prove **Theorem 3.3.4 (Associativity of Relation Composition)**.
- **Example (Constructing a Concrete Cartesian Product Inside $\mathcal{P}(\mathcal{P}(A \cup B))$):** Let $A = \{\emptyset\}$ and $B = \{\emptyset, \{\emptyset\}\}$. (1) Write out the elements of $A \times B$ explicitly as pure sets using Kuratowski's definition of ordered pair. (2) Compute $A \cup B$ and $\mathcal{P}(A \cup B)$, and explicitly verify that every element of $A \times B$ belongs to $\mathcal{P}(\mathcal{P}(A \cup B))$.
- **Example (Reversal Law for the Inverse of a Relation Composition):** Let $R$ and $S$ be arbitrary binary relations. Prove in $\mathsf{ZF}$ that $(S \circ R)^{-1} = R^{-1} \circ S^{-1}$.
- Complete Problems 3.3.1–3.3.6 in Section 3.3 Exercises.

## 3.4 Equivalence Relations, Partitions, and Quotient Sets

### Equivalence Relations and Equivalence Classes
- Define **reflexive on $A$**, **symmetric**, **transitive**, and **equivalence relation on $A$**, noting why reflexivity explicitly depends on $A$.
- Define the **equivalence class** $[a]_\sim$ and the **quotient set** $A/\!\sim$, and justify their existence in $\mathsf{ZF}$.
- State and prove **Proposition 3.4.1 (Fundamental Properties of Equivalence Classes)**.

### Partitions and the Fundamental Theorem of Equivalence Relations
- Define a **partition** of a set $A$, verify the edge case $A = \emptyset$, and justify why $\mathrm{Eq}(A)$ and $\mathrm{Part}(A)$ are sets in $\mathsf{ZF}$.
- State and prove **Theorem 3.4.2 (Fundamental Theorem of Equivalence Relations)**, identifying the exact role of each partition axiom in the proof.

### Well-Definedness on Quotient Sets (The Universal Property of Quotients)
- Define the **canonical projection** $\pi: A \to A/\!\sim$ and explain the issue of **well-definedness** for maps out of a quotient set.
- State and prove **Theorem 3.4.3 (Universal Property of Quotient Sets)**, including both existence and uniqueness, and explain how this theorem underpins the later constructions of $\mathbb{Z}, \mathbb{Q}, \mathbb{R}$, and $\mathbb{C}$.
- **Example (The Kernel Equivalence Relation and Its Fiber Partition):** Let $A$ and $B$ be sets and let $h: A \to B$ be a map. (1) Define a binary relation $\sim_h$ on $A$ by $x \sim_h y \iff h(x) = h(y)$ and prove that $\sim_h$ is an equivalence relation on $A$. (2) Specialize to $u = \emptyset$, $v = \{\emptyset\}$, $A = \mathcal{P}(\{u, v\})$, $B = \{u, v\}$, and the map $h: A \to B$ sending $X \mapsto u$ if $u \in X$ and $X \mapsto v$ if $u \notin X$; compute every equivalence class of $\sim_h$ and write out $A/\!\sim_h$ explicitly.
- **Example (Testing Well-Definedness versus Ill-Definedness on a Quotient Set):** Fix a set $X$ and a proper subset $S \subsetneq X$, and define the equivalence relation $\sim$ on $\mathcal{P}(X)$ by $Y \sim Z \iff Y \cap S = Z \cap S$. (1) For any subset $T \subseteq S$, determine whether $\bar{f}([Y]_\sim) := Y \cap T$ defines a well-defined map $\mathcal{P}(X)/\!\sim \to \mathcal{P}(X)$. (2) Determine whether $\bar{g}([Y]_\sim) := Y \cup S$ defines a well-defined map $\mathcal{P}(X)/\!\sim \to \mathcal{P}(X)$.
- Complete Problems 3.4.1–3.4.6 in Section 3.4 Exercises.

## 3.5 Functions, Images, and Bijections

### Functions as Relations and Function Sets $B^A$
- Define a **function** $f: A \to B$ as a binary relation, define its domain, codomain, and range, and explain why the codomain is not uniquely determined by the graph alone.
- State and prove **Proposition 3.5.1 (Function Extensionality)**.
- Define the **function set** $B^A$, justify its existence in $\mathsf{ZF}$, and determine $B^\emptyset$ (for arbitrary $B$) and $\emptyset^A$ (for $A \neq \emptyset$).

### Composition, Identity, Inclusion, and Restriction
- State and prove **Proposition 3.5.2 (Composition of Functions)**, connecting it to relation composition and associativity from Section 3.3.
- Define the **identity function** $\mathrm{id}_A$, the **inclusion map** $\iota_C^A$, and the **restriction** $f|_C$ (and **extension**), and verify the neutral-element laws for $\mathrm{id}_A$.

### Direct Images and Preimages
- Define the **direct image** $f[X]$ and the **preimage** $f^{-1}[Y]$, explain why preimages do not require an inverse function, and explain the notational distinction between $f[X]$ and $f(X)$.
- State and prove **Theorem 3.5.3 (Image and Preimage Preservation Laws)**, justifying the set-existence of the image families and analyzing how direct images and preimages behave with respect to arbitrary unions, intersections, and complements.

### Injectivity, Surjectivity, Bijectivity, and Inverses
- Define **injective**, **surjective**, and **bijective** functions, as well as **left**, **right**, and **two-sided inverses**.
- State and prove **Theorem 3.5.4 (Left Inverses Characterize Injections)** and analyze the necessity of the nonemptiness hypothesis on the domain.
- State and prove **Proposition 3.5.5 (Right Inverses Imply Surjectivity)** and analyze the status of its converse in $\mathsf{ZF}$ versus $\mathsf{ZFC}$.
- State and prove **Theorem 3.5.6 (Two-Sided Inverses Characterize Bijections — Without Choice)**, including uniqueness of inverses and why Choice is not needed.
- State and prove **Proposition 3.5.7 (Composition Preserves Injectivity, Surjectivity, and Bijectivity)**.
- **Example (Characterizing Injectivity via Preservation of Binary Intersections):** Let $f: A \to B$ be a function. Prove in $\mathsf{ZF}$ that $f$ is injective if and only if $f[X \cap Y] = f[X] \cap f[Y]$ for all $X, Y \subseteq A$.
- **Example (Deductions from the Surjectivity and Bijectivity of a Composite $g \circ f$):** Let $f: A \to B$ and $g: B \to C$ be functions. (1) Prove that if $g \circ f: A \to C$ is surjective, then $g: B \to C$ is surjective. (2) Show by constructing explicit pure sets $A, B, C$ and functions $f, g$ in $\mathsf{ZF}$ that $g \circ f$ can be bijective even though $f$ is not surjective and $g$ is not injective.
- Complete Problems 3.5.1–3.5.6 in Section 3.5 Exercises.
