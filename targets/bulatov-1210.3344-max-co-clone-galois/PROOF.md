# Resolution of Problem 2 (`pro:max-quantification`) and Boolean Galois Correspondence for Problem 1 (`pro:max-implementation`) in Bulatov–Hedayaty (arXiv:1210.3344v1)

## 1. Exact Primary-Source Statements and Scope

**Primary source:** Andrei A. Bulatov and Amir Hedayaty, *"Galois correspondence for counting quantifiers"*, `arXiv:1210.3344v1` (LaTeX source `size-mon-journ.tex`, Section 2, extended version of *ISMVL 2012*, published in *Journal of Multiple-Valued Logic and Soft Computing* **24**(5–6):405–424, 2015).

Throughout Section 2 of `arXiv:1210.3344v1`, $D$ denotes an arbitrary finite set (domain), $\mathrm{pPol}(\Gamma)$ denotes the set of all partial polymorphisms of a set of relations $\Gamma$ on $D$, and $\mathrm{Inv}(C)$ denotes the set of all finitary relations on $D$ invariant under every (partial) function in $C$. The two explicitly numbered open problems in Section 2 are:

> **Problem 1** (`\label{pro:max-implementation}`, `size-mon-journ.tex`, lines 616–621):
> *"Find a class $\mathcal{F}$ of (partial) functions and a closure operator $[\cdot]$ on this class such that for any set of relations $\Gamma$ and any set $C \subseteq \mathcal{F}$ it holds that $\langle \Gamma \rangle_{\max} = \mathrm{Inv}(\mathcal{F} \cap \mathrm{pPol}(\Gamma))$, and $[C] = \mathcal{F} \cap \mathrm{pPol}\,\mathrm{Inv}(C)$."*

> **Problem 2** (`\label{pro:max-quantification}`, `size-mon-journ.tex`, lines 653–658):
> *"Find a class $\mathcal{F}$ of (partial) functions and a closure operator $[\cdot]$ on this class such that for any set of relations $\Gamma$ and any set of functions $C \subseteq \mathcal{F}$ it holds that $\langle \Gamma \rangle_{\max\text{-}\exists} = \mathrm{Inv}(\mathcal{F} \cap \mathrm{pPol}(\Gamma))$, and $[C] = \mathcal{F} \cap \mathrm{pPol}\,\mathrm{Inv}(C)$."*

### Summary of What Is Settled Here

1. **Theorem 1 (Complete Negative Settlement of Problem 2 for all $|D| \ge 3$):** For **every** finite domain $D$ with $|D| \ge 3$, **no** class $\mathcal{F}$ of (partial) functions on $D$ (regardless of the closure operator $[\cdot]$) satisfies $\langle \Gamma \rangle_{\max\text{-}\exists} = \mathrm{Inv}(\mathcal{F} \cap \mathrm{pPol}(\Gamma))$ for all sets of relations $\Gamma$ on $D$. Thus Problem 2 (`pro:max-quantification`), which asks for a general finite-domain Galois correspondence analogous to the $k$-existential Galois correspondence of Section 3 (Theorem `the:rel-clones`), has a **negative answer** on every non-Boolean finite domain $|D| \ge 3$.
   *(Remark on $|D| = 2$ for Problem 2: Bulatov and Hedayaty remark at lines 629–634 and 2210–2213 that on $\{0, 1\}$ every max-existential co-clone is $\mathrm{Inv}(C)$ for a set $C$ of total surjective functions via Börner et al. (2009); we note in Section 6 that this remark leaves unproved whether unrestricted $\exists$ is always derivable when fiber sizes reach $2$, and we do not claim or rely on that remark.)*
2. **Theorem 2 (Complete Positive Settlement of Problem 1 on the Boolean Domain $|D| = 2$):** On $D = \{0, 1\}$, we give an explicit intrinsic class $\mathcal{F}_2 \subseteq \mathrm{Op}(\{0, 1\})$ of total Boolean functions and the explicit closure operator $[C] = \mathcal{F}_2 \cap \langle C \rangle_{\mathrm{clone}}$ that **completely solve Problem 1** on $D = \{0, 1\}$, with self-contained clone-generation proofs for all 22 families of Boolean max-co-clones in Table `tab:max-post` (including the four infinite chains).
   *(Scope transparency: Problem 1 on general finite domains $|D| \ge 3$ remains open.)*
3. **Proposition 3 (Structural Obstructions on $|D| \ge 4$):**
   - **(a)** We exhibit an explicit binary relation $Q$ on $D = \{0, 1, 2, 3\}$ refuting **Lemma `lem:max-clones-implementations`** (`size-mon-journ.tex`, lines 540–610): $\{1, 2, 3\} \in \langle \{Q\} \rangle_{\max\text{-}\exists} \subseteq \langle \{Q\} \rangle_{\max}$, yet $\{1, 2, 3\}$ admits **no** single-block max-implementation over $\{Q, =_D\}$. We pinpoint the exact error in lines 600–609.
   - **(b)** We exhibit an explicit binary relation $B$ on $D = \{0, 1, 2, 3, 4, 5\}$ whose max-co-clone $\langle \{B\} \rangle_{\max}$ is **not regular** (fails closure under ordinary existential quantification $\exists$), showing that any hypothetical Galois correspondence for Problem 1 on $|D| \ge 6$ must necessarily involve genuinely partial functions.

---

## 2. Preliminaries and Conventions

Let $D$ be a finite nonempty set. A finitary relation of arity $n \ge 1$ on $D$ is a subset $R \subseteq D^n$. Let $=_D := \{(d, d) : d \in D\}$ be the binary equality relation on $D$.

- **Partial functions and preservation:** An $n$-ary partial function on $D$ ($n \ge 0$) is a map $f : \mathrm{dom}(f) \to D$ with $\mathrm{dom}(f) \subseteq D^n$. Let $\mathrm{pOp}(D)$ be the set of all finitary partial functions on $D$, and $\mathrm{Op}(D) \subseteq \mathrm{pOp}(D)$ the subset of total functions ($\mathrm{dom}(f) = D^n$). For an $r$-ary relation $R \subseteq D^r$, we say $f$ *preserves* $R$ (written $f \in \mathrm{pPol}(R)$, or $R \in \mathrm{Inv}(\{f\})$) if whenever $(a_1^{(j)}, \dots, a_r^{(j)}) \in R$ for all $j \in \{1, \dots, n\}$ and $(a_i^{(1)}, \dots, a_i^{(n)}) \in \mathrm{dom}(f)$ for all $i \in \{1, \dots, r\}$, we have
  $$\bigl(f(a_1^{(1)}, \dots, a_1^{(n)}), \dots, f(a_r^{(1)}, \dots, a_r^{(n)})\bigr) \in R.$$
  For $n = 0$ (nullary functions, if included in $\mathrm{pOp}(D)$), a nonempty-domain $0$-ary function is a constant $c \in D$, which preserves $R$ iff $(c, \dots, c) \in R$; an empty-domain partial function ($\mathrm{dom}(f) = \emptyset$) vacuously preserves every relation. For a set of relations $\Gamma$, $\mathrm{pPol}(\Gamma) := \bigcap_{R \in \Gamma} \mathrm{pPol}(R)$; for a set of partial functions $C$, $\mathrm{Inv}(C) := \bigcap_{f \in C} \mathrm{Inv}(\{f\})$.

- **Max-quantification and max-existential co-clones** (`size-mon-journ.tex`, lines 638–651): For an $(n+1)$-ary relation $\Phi \subseteq D^{n+1}$ ($n \ge 1$) and $\mathbf{a} \in D^n$, let
  $$N_\Phi(\mathbf{a}) := \bigl|\{b \in D : (\mathbf{a}, b) \in \Phi\}\bigr|, \qquad M_\Phi := \max_{\mathbf{c} \in D^n} N_\Phi(\mathbf{c}).$$
  Then $\exists_{\max} y\, \Phi(\mathbf{x}, y) := \{\mathbf{a} \in D^n : N_\Phi(\mathbf{a}) = M_\Phi\}$. (Note: if $\Phi = \emptyset$, then $M_\Phi = 0$ and the literal definition gives $\exists_{\max} y\, \emptyset = D^n$; under the alternative convention restricting to positive counts, $\exists_{\max} y\, \emptyset = \emptyset$. All proofs below work verbatim under **both** conventions.)
  A set $\Lambda$ of finitary relations on $D$ is a *max-existential co-clone* if $=_D \in \Lambda$ and $\Lambda$ is closed under variable manipulations (permuting coordinates, identifying coordinates, adding dummy coordinates), finite conjunctions (intersections), and single-variable max-quantification $\exists_{\max} y$. The smallest max-existential co-clone containing $\Gamma$ is denoted $\langle \Gamma \rangle_{\max\text{-}\exists}$.

- **Max-implementations and max-co-clones** (`size-mon-journ.tex`, lines 449–460, 527–538): For an $(n+m)$-ary relation $\Phi \subseteq D^{n+m}$ ($n, m \ge 1$), $\exists_{\max}(\mathbf{y})\, \Phi(\mathbf{x}, \mathbf{y})$ is the $n$-ary relation consisting of all $\mathbf{a} \in D^n$ maximizing $|\{\mathbf{b} \in D^m : (\mathbf{a}, \mathbf{b}) \in \Phi\}|$. A *max-co-clone* contains $=_D$ and is closed under variable manipulations, conjunctions, and $\exists_{\max}(\mathbf{y})$ for any finite block of variables $\mathbf{y} = (y_1, \dots, y_m)$. The smallest max-co-clone containing $\Gamma$ is denoted $\langle \Gamma \rangle_{\max}$. A *single-block max-implementation* of $R(\mathbf{x})$ over $\Gamma$ is a formula $\exists_{\max}(\mathbf{y})\, \Phi(\mathbf{x}, \mathbf{y})$ where $\Phi$ is a finite conjunction of atoms from $\Gamma \cup \{=_D\}$.

- **Plain co-clones:** For a set of relations $\Sigma$ on $D$, let $\langle \Sigma \rangle_{\mathrm{plain}}$ denote the set of all finitary relations definable by a finite conjunction of atomic formulas $S(x_{i_1}, \dots, x_{i_r})$ with $S \in \Sigma$ (with the empty conjunction defining $D^n$), together with the empty relations $\emptyset_n$ ($n \ge 1$).

---

## 3. Theorem 1: Impossibility of Problem 2 (`pro:max-quantification`) for Every $|D| \ge 3$

**Theorem 1.** *Let $D$ be any finite set with $|D| \ge 3$. There does **not** exist any class $\mathcal{F} \subseteq \mathrm{pOp}(D)$ such that*
$$\langle \Gamma \rangle_{\max\text{-}\exists} = \mathrm{Inv}\bigl(\mathcal{F} \cap \mathrm{pPol}(\Gamma)\bigr) \quad \text{for every set of relations } \Gamma \text{ on } D.$$
*In particular, Problem 2 (`pro:max-quantification`, `arXiv:1210.3344v1`, Section 2) has no solution on any finite domain with $|D| \ge 3$.*

### Proof of Theorem 1

Fix any finite set $D$ with $|D| \ge 3$, and fix three distinct elements $0, 1, 2 \in D$. Define the binary relation $\mathrm{LE}_D \subseteq D^2$ and the unary relation $U \subseteq D$ by
$$\mathrm{LE}_D := \bigl\{(x, y) \in \{0, 1, 2\}^2 : y \le x\bigr\} = \{(0,0), (1,0), (1,1), (2,0), (2,1), (2,2)\}, \qquad U := \{1, 2\},$$
where $\le$ denotes the usual linear order $0 < 1 < 2$ on $\{0, 1, 2\}$. We also define two total unary maps $g_0, g_2 : D \to D$ by
$$g_0(d) := \begin{cases} 0 & \text{if } d = 1, \\ d & \text{if } d \neq 1, \end{cases} \qquad\qquad g_2(d) := \begin{cases} 2 & \text{if } d = 1, \\ d & \text{if } d \neq 1. \end{cases}$$

We establish three lemmas.

#### Lemma 1.1 (Necessary Closure Condition on $\mathcal{F}$)
*Suppose $\mathcal{F} \subseteq \mathrm{pOp}(D)$ satisfies $\langle \Gamma \rangle_{\max\text{-}\exists} = \mathrm{Inv}(\mathcal{F} \cap \mathrm{pPol}(\Gamma))$ for every set of relations $\Gamma$ on $D$. Then for every $f \in \mathcal{F}$, the set $\mathrm{Inv}(\{f\})$ is a max-existential co-clone.*

*Proof.* Fix $f \in \mathcal{F}$ and set $\Gamma := \mathrm{Inv}(\{f\})$. By definition, $f \in \mathrm{pPol}(\Gamma)$, so $f \in \mathcal{F} \cap \mathrm{pPol}(\Gamma)$. Since $\mathrm{Inv}$ is inclusion-reversing,
$$\Gamma \subseteq \langle \Gamma \rangle_{\max\text{-}\exists} = \mathrm{Inv}\bigl(\mathcal{F} \cap \mathrm{pPol}(\Gamma)\bigr) \subseteq \mathrm{Inv}(\{f\}) = \Gamma.$$
Hence $\mathrm{Inv}(\{f\}) = \langle \Gamma \rangle_{\max\text{-}\exists}$, which is a max-existential co-clone. $\square$

#### Lemma 1.2 ($U = \{1, 2\} \notin \langle \{\mathrm{LE}_D\} \rangle_{\max\text{-}\exists}$)
*Let $\Sigma := \{=_D,\, \mathrm{LE}_D,\, \{0\},\, \{2\},\, \{0, 1, 2\}\}$, and let $\mathcal{K} := \langle \Sigma \rangle_{\mathrm{plain}}$ be the set of all finitary relations on $D$ that are either empty ($\emptyset_n$) or definable by a finite conjunction of atomic formulas from $\Sigma$. Then:*
1. *Both $g_0$ and $g_2$ preserve every relation in $\mathcal{K}$.*
2. *$\mathcal{K}$ is a max-existential co-clone.*
3. *$\langle \{\mathrm{LE}_D\} \rangle_{\max\text{-}\exists} \subseteq \mathcal{K}$, and $U = \{1, 2\} \notin \langle \{\mathrm{LE}_D\} \rangle_{\max\text{-}\exists}$.*

*Proof.*
**(1)** It suffices to check that $g_0$ and $g_2$ preserve every predicate in $\Sigma$ (as any total unary polymorphism of $\Sigma$ preserves all finite conjunctions of $\Sigma$-atoms, variable manipulations, and empty relations). Both maps trivially preserve $=_D$; both fix $0$ and $2$ (preserving $\{0\}$ and $\{2\}$); both map $\{0, 1, 2\}$ into $\{0, 2\} \subseteq \{0, 1, 2\}$ (preserving $\{0, 1, 2\}$); and both are order-preserving on $(\{0, 1, 2\}, \le)$ since $0 = g_0(0) = g_0(1) \le g_0(2) = 2$ and $0 = g_2(0) \le g_2(1) = g_2(2) = 2$ (preserving $\mathrm{LE}_D$).

**(2)** By definition, $=_D \in \Sigma \subseteq \mathcal{K}$, and $\mathcal{K}$ is closed under variable manipulations and finite conjunctions (any variable substitution into a conjunction of $\Sigma$-atoms yields a conjunction of $\Sigma$-atoms, and any intersection with $\emptyset_n$ is $\emptyset_n \in \mathcal{K}$). It remains to prove closure under single-variable max-quantification: let $n \ge 1$ and $\Phi(x_1, \dots, x_n, y) \in \mathcal{K}$, and consider $\Psi(\mathbf{x}) := \exists_{\max} y\, \Phi(\mathbf{x}, y)$.

- **Case 0 ($\Phi = \emptyset_{n+1}$):** Then $\Psi = D^n \in \mathcal{K}$ (defined by the empty conjunction), or $\Psi = \emptyset_n \in \mathcal{K}$ under the positive-count convention. In both cases $\Psi \in \mathcal{K}$.

- **Case 1 ($\Phi \neq \emptyset_{n+1}$):** Represent $\Phi(\mathbf{x}, y)$ as a finite conjunction of $\Sigma$-atoms. Note that $y = y$ is tautological and $\mathrm{LE}_D(y, y)$ is equivalent to $y \in \{0, 1, 2\}$. Let $\Phi_0(\mathbf{x})$ be the conjunction of all atoms in $\Phi$ not containing $y$ (so $\Phi_0 \in \mathcal{K}$). We partition into three exhaustive subcases according to the remaining atoms containing $y$:

  - **Subcase 1a ($y$ appears in an equality $y = x_i$ or $x_i = y$, or in a constant atom $y = 0$ or $y = 2$):**
    Then for every $\mathbf{a} \in D^n$, at most one $b \in D$ satisfies $\Phi(\mathbf{a}, b)$ (namely $b = a_i$, $b = 0$, or $b = 2$ respectively), so $N_\Phi(\mathbf{a}) \in \{0, 1\}$. Since $\Phi \neq \emptyset$, $M_\Phi = 1$, and therefore $\Psi(\mathbf{x}) = \exists y\, \Phi(\mathbf{x}, y)$ is obtained by substituting $y \leftarrow x_i$ (or $y \leftarrow 0$, or $y \leftarrow 2$) into every atom of $\Phi$.
    - Substituting $y \leftarrow x_i$ leaves every atom in $\Sigma$.
    - Substituting $y \leftarrow 0$ transforms each atom containing $y$ as follows: $(0 = x_i) \equiv (x_i = 0)$; $\mathrm{LE}_D(0, x_i) \equiv (x_i = 0)$; $\mathrm{LE}_D(x_j, 0) \equiv (x_j \in \{0, 1, 2\})$; $(0 = 0)$, $(0 \in \{0, 1, 2\})$, and $\mathrm{LE}_D(0, 0)$ are true; and $(0 = 2)$ yields $\emptyset_n \in \mathcal{K}$.
    - Substituting $y \leftarrow 2$ transforms each atom containing $y$ as follows: $(2 = x_i) \equiv (x_i = 2)$; $\mathrm{LE}_D(2, x_i) \equiv (x_i \in \{0, 1, 2\})$; $\mathrm{LE}_D(x_j, 2) \equiv (x_j = 2)$; $(2 = 2)$, $(2 \in \{0, 1, 2\})$, and $\mathrm{LE}_D(2, 2)$ are true; and $(2 = 0)$ yields $\emptyset_n \in \mathcal{K}$.
    In all cases, $\Psi \in \mathcal{K}$.

  - **Subcase 1b ($y$ does not appear in $y = x_i$, $y = 0$, $y = 2$, $\mathrm{LE}_D(y, x_i)$, or $\mathrm{LE}_D(x_j, y)$):**
    Then the only atoms containing $y$ are $y = y$, $y \in \{0, 1, 2\}$, and $\mathrm{LE}_D(y, y)$ (equivalent to $y \in \{0, 1, 2\}$). Hence for every $\mathbf{a} \in \Phi_0$, the fiber $\{b \in D : (\mathbf{a}, b) \in \Phi\}$ is either all of $D$ (size $|D| \ge 3$) or $\{0, 1, 2\}$ (size $3$), independent of $\mathbf{a}$, while for $\mathbf{a} \notin \Phi_0$ the fiber is empty (size $0$). Since $\Phi \neq \emptyset$, $\Phi_0 \neq \emptyset$, so $M_\Phi \in \{3, |D|\}$ and $\Psi = \Phi_0 \in \mathcal{K}$.

  - **Subcase 1c ($y$ does not appear in $y = x_i$, $y = 0$, or $y = 2$, and $y$ appears in at least one atom $\mathrm{LE}_D(y, x_i)$ or $\mathrm{LE}_D(x_j, y)$):**
    Set
    $$I_L := \bigl\{i \in \{1, \dots, n\} : \mathrm{LE}_D(y, x_i) \text{ appears in } \Phi\bigr\}, \qquad I_U := \bigl\{j \in \{1, \dots, n\} : \mathrm{LE}_D(x_j, y) \text{ appears in } \Phi\bigr\}.$$
    (Recall $\mathrm{LE}_D(y, x_i)$ means $x_i, y \in \{0, 1, 2\}$ and $x_i \le y$, while $\mathrm{LE}_D(x_j, y)$ means $x_j, y \in \{0, 1, 2\}$ and $y \le x_j$.) Because $I_L \cup I_U \neq \emptyset$, every satisfying assignment has $y \in \{0, 1, 2\}$. Define the $\mathcal{K}$-relation
    $$\Phi_{\mathrm{ex}}(\mathbf{x}) := \Phi_0(\mathbf{x}) \wedge \bigwedge_{i \in I_L \cup I_U} \bigl(x_i \in \{0, 1, 2\}\bigr) \wedge \bigwedge_{i \in I_L,\, j \in I_U} \mathrm{LE}_D(x_j, x_i).$$
    For every $\mathbf{a} \in D^n$:
    - If $\mathbf{a} \notin \Phi_{\mathrm{ex}}$, then no $b \in D$ satisfies $\Phi(\mathbf{a}, b)$ (since $a_i \le b \le a_j$ implies $a_i \le a_j$), so $N_\Phi(\mathbf{a}) = 0$.
    - If $\mathbf{a} \in \Phi_{\mathrm{ex}}$, set
      $$L(\mathbf{a}) := \max\bigl(\{0\} \cup \{a_i : i \in I_L\}\bigr), \qquad U(\mathbf{a}) := \min\bigl(\{2\} \cup \{a_j : j \in I_U\}\bigr).$$
      By the atoms of $\Phi_{\mathrm{ex}}$, $0 \le L(\mathbf{a}) \le U(\mathbf{a}) \le 2$, and the fiber of $y$ over $\mathbf{a}$ is precisely the interval $\{b \in \{0, 1, 2\} : L(\mathbf{a}) \le b \le U(\mathbf{a})\}$, whose cardinality is
      $$N_\Phi(\mathbf{a}) = U(\mathbf{a}) - L(\mathbf{a}) + 1 \in \{1, 2, 3\}.$$
    Since $\Phi \neq \emptyset$, $\Phi_{\mathrm{ex}} \neq \emptyset$ and $M_\Phi = \max_{\mathbf{a} \in \Phi_{\mathrm{ex}}} N_\Phi(\mathbf{a}) \in \{1, 2, 3\}$.

    **We prove $M_\Phi \neq 2$.** Suppose to the contrary that some $\mathbf{a} \in \Phi_{\mathrm{ex}}$ satisfies $N_\Phi(\mathbf{a}) = 2$. Then the integer interval $[L(\mathbf{a}), U(\mathbf{a})] \subseteq \{0, 1, 2\}$ is either $[0, 1]$ or $[1, 2]$.
    - If $[L(\mathbf{a}), U(\mathbf{a})] = [0, 1]$, then $a_i = 0$ for all $i \in I_L$ and $a_j \in \{1, 2\}$ for all $j \in I_U$. By part (1), $g_2$ preserves $\Phi_{\mathrm{ex}} \in \mathcal{K}$, so $\mathbf{a}' := g_2(\mathbf{a}) \in \Phi_{\mathrm{ex}}$. Since $g_2(0) = 0$ and $g_2(\{1, 2\}) = \{2\}$, we have $a'_i = 0$ for all $i \in I_L$ and $a'_j = 2$ for all $j \in I_U$, giving $L(\mathbf{a}') = 0$, $U(\mathbf{a}') = 2$, and $N_\Phi(\mathbf{a}') = 3 > 2$.
    - If $[L(\mathbf{a}), U(\mathbf{a})] = [1, 2]$, then $a_i \in \{0, 1\}$ for all $i \in I_L$ and $a_j = 2$ for all $j \in I_U$. By part (1), $\mathbf{a}' := g_0(\mathbf{a}) \in \Phi_{\mathrm{ex}}$. Since $g_0(\{0, 1\}) = \{0\}$ and $g_0(2) = 2$, we have $a'_i = 0$ for all $i \in I_L$ and $a'_j = 2$ for all $j \in I_U$, giving $L(\mathbf{a}') = 0$, $U(\mathbf{a}') = 2$, and $N_\Phi(\mathbf{a}') = 3 > 2$.
    Hence $M_\Phi \in \{1, 3\}$.
    - If $M_\Phi = 1$, then $N_\Phi(\mathbf{a}) = 1$ for every $\mathbf{a} \in \Phi_{\mathrm{ex}}$, so $\Psi = \Phi_{\mathrm{ex}} \in \mathcal{K}$.
    - If $M_\Phi = 3$, then for $\mathbf{a} \in \Phi_{\mathrm{ex}}$ we have $N_\Phi(\mathbf{a}) = 3 \iff L(\mathbf{a}) = 0 \text{ and } U(\mathbf{a}) = 2 \iff a_i = 0$ for all $i \in I_L$ and $a_j = 2$ for all $j \in I_U$. Thus
      $$\Psi(\mathbf{x}) = \Phi_{\mathrm{ex}}(\mathbf{x}) \wedge \bigwedge_{i \in I_L} (x_i = 0) \wedge \bigwedge_{j \in I_U} (x_j = 2) \in \mathcal{K}.$$

This establishes that $\mathcal{K}$ is a max-existential co-clone.

**(3)** Since $\mathrm{LE}_D \in \Sigma \subseteq \mathcal{K}$ and $\mathcal{K}$ is a max-existential co-clone, $\langle \{\mathrm{LE}_D\} \rangle_{\max\text{-}\exists} \subseteq \mathcal{K}$. By part (1), $g_0$ preserves every relation in $\mathcal{K}$; however, $1 \in U = \{1, 2\}$ while $g_0(1) = 0 \notin U$, so $g_0$ violates $U$. Therefore $U \notin \mathcal{K}$, and consequently $U \notin \langle \{\mathrm{LE}_D\} \rangle_{\max\text{-}\exists}$. $\square$

#### Lemma 1.3 (No Max-Existential Partial Polymorphism of $\mathrm{LE}_D$ Violates $\{1, 2\}$)
*Let $f \in \mathrm{pPol}(\{\mathrm{LE}_D\})$ be any partial function on $D$ (of any arity $n \ge 0$) that violates $U = \{1, 2\}$. Then $\mathrm{Inv}(\{f\})$ is **not** closed under single-variable max-quantification $\exists_{\max} y$ (hence is not a max-existential co-clone).*

*Proof.* Since $f$ violates $U = \{1, 2\}$, there exists $\mathbf{a} = (a_1, \dots, a_n) \in \{1, 2\}^n \cap \mathrm{dom}(f)$ such that $c := f(\mathbf{a}) \notin \{1, 2\}$. (For $n = 0$, $\mathbf{a} = ()$ is the empty tuple and $c = f() \notin \{1, 2\}$.) For every $i \in \{1, \dots, n\}$, $a_i \in \{1, 2\}$ implies $(a_i, a_i) \in \mathrm{LE}_D$. Since $f \in \mathrm{pPol}(\{\mathrm{LE}_D\})$, applying $f$ coordinatewise to $(a_1, a_1), \dots, (a_n, a_n) \in \mathrm{LE}_D$ yields $(c, c) = (f(\mathbf{a}), f(\mathbf{a})) \in \mathrm{LE}_D$. (For $n = 0$, preservation of $\mathrm{LE}_D$ directly gives $(c, c) \in \mathrm{LE}_D$.) By definition of $\mathrm{LE}_D$, $(c, c) \in \mathrm{LE}_D$ implies $c \in \{0, 1, 2\}$. Since $c \notin \{1, 2\}$, we must have
$$f(\mathbf{a}) = c = 0.$$

Now define the binary relation $R \subseteq D^2$ by
$$R := \bigl(D \times \{0\}\bigr) \cup \bigl(\{1, 2\} \times \{0, 1\}\bigr).$$
We claim that $R \in \mathrm{Inv}(\{f\})$ and $\exists_{\max} y\, R(x, y) = U$:
1. **$R \in \mathrm{Inv}(\{f\})$:** For $n = 0$, $f() = 0$ and $(0, 0) \in R$, so $R \in \mathrm{Inv}(\{f\})$. For $n \ge 1$, let $(x_1, y_1), \dots, (x_n, y_n) \in R$ be arbitrary tuples such that $\mathbf{x} = (x_1, \dots, x_n) \in \mathrm{dom}(f)$ and $\mathbf{y} = (y_1, \dots, y_n) \in \mathrm{dom}(f)$. By definition of $R$, every $y_i \in \{0, 1\}$. Since every $a_i \in \{1, 2\}$, we have $y_i \le 1 \le a_i$ and $a_i, y_i \in \{0, 1, 2\}$, hence $(a_i, y_i) \in \mathrm{LE}_D$ for every $i \in \{1, \dots, n\}$. Because $\mathbf{a}, \mathbf{y} \in \mathrm{dom}(f)$ and $f \in \mathrm{pPol}(\{\mathrm{LE}_D\})$,
   $$\bigl(0, f(\mathbf{y})\bigr) = \bigl(f(\mathbf{a}), f(\mathbf{y})\bigr) \in \mathrm{LE}_D.$$
   The only $b \in D$ satisfying $(0, b) \in \mathrm{LE}_D$ is $b = 0$, so $f(\mathbf{y}) = 0$. Since $D \times \{0\} \subseteq R$, we conclude that $(f(\mathbf{x}), f(\mathbf{y})) = (f(\mathbf{x}), 0) \in R$. Thus $R \in \mathrm{Inv}(\{f\})$.
2. **$\exists_{\max} y\, R(x, y) = U$:** For each $x \in \{1, 2\}$, the fiber $\{y \in D : (x, y) \in R\} = \{0, 1\}$ has cardinality $2$. For each $x \in D \setminus \{1, 2\}$ (nonempty since $0 \in D \setminus \{1, 2\}$), the fiber is $\{0\}$ of cardinality $1$. Thus $M_R = 2$ and $\exists_{\max} y\, R(x, y) = \{1, 2\} = U$.

Since $R \in \mathrm{Inv}(\{f\})$ while $\exists_{\max} y\, R = U \notin \mathrm{Inv}(\{f\})$, $\mathrm{Inv}(\{f\})$ is not closed under $\exists_{\max} y$. $\square$

#### Completion of Proof of Theorem 1
Suppose for contradiction that some $\mathcal{F} \subseteq \mathrm{pOp}(D)$ satisfies $\langle \Gamma \rangle_{\max\text{-}\exists} = \mathrm{Inv}(\mathcal{F} \cap \mathrm{pPol}(\Gamma))$ for all $\Gamma$. Applying this to $\Gamma = \{\mathrm{LE}_D\}$, Lemma 1.2 gives
$$U = \{1, 2\} \notin \langle \{\mathrm{LE}_D\} \rangle_{\max\text{-}\exists} = \mathrm{Inv}\bigl(\mathcal{F} \cap \mathrm{pPol}(\{\mathrm{LE}_D\})\bigr).$$
Therefore there exists $f \in \mathcal{F} \cap \mathrm{pPol}(\{\mathrm{LE}_D\})$ that violates $U$. By Lemma 1.1, $\mathrm{Inv}(\{f\})$ must be a max-existential co-clone; by Lemma 1.3, $\mathrm{Inv}(\{f\})$ is not a max-existential co-clone — a contradiction. $\square$

---

## 4. Theorem 2: Positive Solution to Problem 1 (`pro:max-implementation`) on the Boolean Domain $|D| = 2$

On the Boolean domain $D = \{0, 1\}$, Bulatov and Hedayaty completely classified the lattice of Boolean max-co-clones in Theorem `the:max-post` and Table `tab:max-post` (`size-mon-journ.tex`, lines 1156–1208). Every Boolean max-co-clone in Table `tab:max-post` is a regular co-clone $\Lambda = \mathrm{Inv}(C_\Lambda)$ for a Post clone $C_\Lambda \subseteq \mathrm{Op}(\{0, 1\})$ of total Boolean functions. We prove that Problem 1 has an **exact, positive Galois correspondence** on $D = \{0, 1\}$.

Recall the notation of `size-mon-journ.tex` (lines 1083–1187): $\delta_0 = \{0\}$, $\delta_1 = \{1\}$, $\mathrm{EQ} = \{(0,0),(1,1)\}$, $\mathrm{NEQ} = \{(0,1),(1,0)\}$, $\mathrm{IMP} = \{(0,0),(0,1),(1,1)\}$, $\mathrm{OR}^k = \{0,1\}^k \setminus \{(0,\dots,0)\}$, $\mathrm{NAND}^k = \{0,1\}^k \setminus \{(1,\dots,1)\}$, and $\mathrm{Compl}_{3,0} = \{0,1\}^3 \setminus \{(0,0,0),(1,1,1)\}$. Let $\langle C \rangle_{\mathrm{clone}}$ denote the ordinary Post clone of total Boolean functions generated by $C \subseteq \mathrm{Op}(\{0, 1\})$ (closure under projections and functional composition).

**Theorem 2.** *On $D = \{0, 1\}$, define the class of total Boolean functions*
$$\mathcal{F}_2 := \bigl\{f \in \mathrm{Op}(\{0, 1\}) : \mathrm{Inv}(\{f\}) \text{ is a Boolean max-co-clone}\bigr\},$$
*and define the closure operator $[\cdot]$ on subsets $C \subseteq \mathcal{F}_2$ by*
$$[C] := \mathcal{F}_2 \cap \langle C \rangle_{\mathrm{clone}}.$$
*Then:*
1. *(Intrinsic characterization of $\mathcal{F}_2$): A total Boolean function $f \in \mathrm{Op}(\{0, 1\})$ belongs to $\mathcal{F}_2$ if and only if at least one of the following holds:*
   - *(i) $f$ is a projection ($f(x_1, \dots, x_n) = x_i$); or*
   - *(ii) $f$ is non-monotone (i.e., $f$ violates $\mathrm{IMP}$); or*
   - *(iii) $f$ is monotone, idempotent ($f(0,\dots,0) = 0$, $f(1,\dots,1) = 1$), and violates all three relations $\mathrm{OR}^2$, $\mathrm{NAND}^2$, and $\mathrm{NEQ}$.*
2. *(Exact Galois correspondence solving Problem 1 on $D = \{0, 1\}$): For every set of Boolean relations $\Gamma$ and every $C \subseteq \mathcal{F}_2$,*
   $$\langle \Gamma \rangle_{\max} = \mathrm{Inv}\bigl(\mathcal{F}_2 \cap \mathrm{pPol}(\Gamma)\bigr) \qquad \text{and} \qquad [C] = \mathcal{F}_2 \cap \mathrm{pPol}\,\mathrm{Inv}(C).$$

### Proof of Theorem 2

#### Step 1: Explicit generating sets $G_\Lambda \subseteq \mathcal{F}_2$ for every row $\Lambda$ of Table `tab:max-post`

For $k \ge 2$, let $\mathrm{th}_2^{k+1}(x_1, \dots, x_{k+1}) := \bigvee_{1 \le i < j \le k+1} (x_i \wedge x_j)$ (outputting $1$ iff at least two inputs equal $1$), and let $\mathrm{th}_k^{k+1}(x_1, \dots, x_{k+1}) := \bigwedge_{1 \le i < j \le k+1} (x_i \vee x_j)$ be its Boolean dual (outputting $0$ iff at least two inputs equal $0$, i.e., $\neg \mathrm{th}_2^{k+1}(\neg x_1, \dots, \neg x_{k+1})$). Let $\mathrm{maj}(x, y, z) := \mathrm{th}_2^3(x, y, z) = (x \wedge y) \vee (x \wedge z) \vee (y \wedge z)$.

Consider the following explicit generating set $G_\Lambda \subseteq \mathrm{Op}(\{0, 1\})$ for each of the 22 families of Boolean max-co-clones $\Lambda$ in Table `tab:max-post` (with Post dual clone $C_\Lambda = \mathrm{Pol}(\Lambda)$):

| Max-co-clone $\Lambda$ | Post clone $C_\Lambda = \mathrm{Pol}(\Lambda)$ | Explicit generating set $G_\Lambda \subseteq \mathcal{F}_2$ |
|---|---|---|
| $IBF$ | $BF$ (all Boolean functions) | $\{\neg(x \wedge y)\}$ |
| $IR_0$ | $R_0$ ($0$-preserving) | $\{(x \wedge y) \oplus z\}$ |
| $IR_1$ | $R_1$ ($1$-preserving) | $\{(x \vee y) \oplus z \oplus 1\}$ |
| $IR_2$ | $R_2$ (idempotent) | $\{x \oplus (y \wedge \neg z)\}$ |
| $IM_2$ | $M_2$ (monotone idempotent) | $\{(x \wedge y) \vee (z \wedge w)\}$ |
| $IS_0$ | $S_0$ ($\mathrm{Pol}(\{\mathrm{OR}^\ell : \ell \ge 1\})$) | $\{x \vee \neg y\}$ |
| $IS_0^k$ ($k \ge 2$) | $S_0^k = \mathrm{Pol}(\{\mathrm{OR}^k\})$ | $\{\mathrm{th}_2^{k+1}(x_1, \dots, x_{k+1}) \vee \neg w\}$ |
| $IS_{02}$ | $S_{02} = S_0 \cap R_0$ | $\{x \vee (y \wedge \neg z)\}$ |
| $IS_{02}^k$ ($k \ge 2$) | $S_{02}^k = S_0^k \cap R_0$ | $\{\mathrm{th}_2^{k+1}(x_1, \dots, x_{k+1}) \vee (u \wedge \neg v)\}$ |
| $IS_1$ | $S_1$ ($\mathrm{Pol}(\{\mathrm{NAND}^\ell : \ell \ge 1\})$) | $\{x \wedge \neg y\}$ |
| $IS_1^k$ ($k \ge 2$) | $S_1^k = \mathrm{Pol}(\{\mathrm{NAND}^k\})$ | $\{\mathrm{th}_k^{k+1}(x_1, \dots, x_{k+1}) \wedge \neg w\}$ |
| $IS_{12}$ | $S_{12} = S_1 \cap R_1$ | $\{x \wedge (y \vee \neg z)\}$ |
| $IS_{12}^k$ ($k \ge 2$) | $S_{12}^k = S_1^k \cap R_1$ | $\{\mathrm{th}_k^{k+1}(x_1, \dots, x_{k+1}) \wedge (u \vee \neg v)\}$ |
| $ID$ | $D$ (self-dual) | $\{\neg\mathrm{maj}(x, y, z)\}$ |
| $ID_1$ | $D_1$ (self-dual idempotent) | $\{\mathrm{maj}(x, y, \neg z)\}$ |
| $IL$ | $L$ (affine) | $\{x \oplus y,\; x \oplus y \oplus 1\}$ |
| $IL_0$ | $L_0$ ($0$-preserving affine) | $\{x \oplus y\}$ |
| $IL_1$ | $L_1$ ($1$-preserving affine) | $\{x \oplus y \oplus 1\}$ |
| $IL_2$ | $L_2$ (idempotent affine) | $\{x \oplus y \oplus z\}$ |
| $IL_3$ | $L_3$ (self-dual affine) | $\{x \oplus y \oplus z \oplus 1\}$ |
| $IN_2$ | $N_2$ (projections and negations) | $\{\neg x\}$ |
| $II_2$ | $I_2$ (projections) | $\{x\}$ |

We verify $\langle G_\Lambda \rangle_{\mathrm{clone}} = C_\Lambda$ for every row (and hence $\mathrm{Inv}(G_\Lambda) = \mathrm{Inv}(C_\Lambda) = \Lambda$ by Geiger's theorem; moreover, for every singleton $G_\Lambda = \{g\}$, we immediately get $g \in \mathcal{F}_2$, while for $G_{IL} = \{x \oplus y, x \oplus y \oplus 1\}$, both generators already belong to $\mathcal{F}_2$ via $IL_0$ and $IL_1$):

- **$BF$:** $\neg(x \wedge y)$ is the Sheffer stroke, generating $BF$.
- **$R_0$:** Let $h(x, y, z) = (x \wedge y) \oplus z \in R_0$. Then $h(x, x, x) = x \oplus x = 0$, $h(x, y, 0) = x \wedge y$, and $h(x, x, z) = x \oplus z$; since $\{x \wedge y, x \oplus z\}$ yields every algebraic normal form with zero constant term, $\langle h \rangle_{\mathrm{clone}} = R_0$.
- **$R_1$:** Exact Boolean dual of $R_0$ via $x \mapsto \neg x$.
- **$R_2$:** Let $r(x, y, z) = x \oplus (y \wedge \neg z) \in R_2$ ($r(0,0,0)=0$, $r(1,1,1)=1$). Then $r(x, x, z) = x \oplus (x \wedge \neg z) = x \wedge z$, $r(x, y, x) = x \oplus (y \wedge \neg x) = x \vee y$, and $r(x, y \vee z, y \wedge z) = x \oplus ((y \vee z) \wedge \neg(y \wedge z)) = x \oplus y \oplus z$. Every idempotent Boolean function $f \in R_2$ has algebraic normal form $f(\mathbf{x}) = \bigoplus_{S \in \mathcal{S}} \bigwedge_{i \in S} x_i$ with no constant term (since $f(0,\dots,0)=0$) and odd $|\mathcal{S}|$ (since $f(1,\dots,1)=1$); each monomial is built from $\wedge$, and an odd-length XOR of monomials is built by iterating $a \oplus b \oplus c$. Hence $\langle r \rangle_{\mathrm{clone}} = R_2$.
- **$M_2$:** Let $m(x, y, z, w) = (x \wedge y) \vee (z \wedge w) \in M_2$. Then $m(x, y, x, y) = x \wedge y$ and $m(x, x, z, z) = x \vee z$, and $\{\wedge, \vee\}$ generates every non-constant monotone Boolean function, i.e., $M_2$.
- **$D_1$ and $D$ (self-contained):**
  - Let $d_1(x, y, z) := \mathrm{maj}(x, y, \neg z) \in D_1$ (self-dual since $\neg\mathrm{maj}(\neg x, \neg y, z) = \mathrm{maj}(x, y, \neg z)$, idempotent since $d_1(0,0,0)=0$ and $d_1(1,1,1)=1$). When $x = y$, $d_1(x, x, u) = x$; when $x \neq y$, $d_1(x, y, u) = \neg u$. Hence $d_1(x, y, d_1(x, y, z)) = \mathrm{maj}(x, y, z) \in \langle d_1 \rangle_{\mathrm{clone}}$. Now let $f(x_1, \mathbf{y}) \in D_1$ be any $n$-ary self-dual idempotent function ($n \ge 1$), and set $g(\mathbf{y}) := f(0, \mathbf{y})$. Notice that any self-dual function $F(x_1, \mathbf{y})$ satisfying $F(0, \mathbf{y}) = g(\mathbf{y})$ automatically satisfies $F(1, \mathbf{y}) = \neg F(0, \neg\mathbf{y}) = \neg g(\neg\mathbf{y}) = f(1, \mathbf{y})$, so $F = f$. If $g \equiv 0$, then $f(x_1, \mathbf{y}) = x_1 \in \langle d_1 \rangle_{\mathrm{clone}}$. Otherwise, since $g(0, \dots, 0) = f(0, \dots, 0) = 0$, $g$ is a nonempty disjunction of minterms each containing at least one positive literal $y_i$. Starting from $F_{y_i}(x_1, \mathbf{y}) := y_i \in \langle d_1 \rangle_{\mathrm{clone}}$, at $x_1 = 0$ the operations $\mathrm{maj}(F_A, F_B, x_1)$ (evaluating to $A \wedge B$), $d_1(x_1, F_A, y_k)$ (evaluating to $A \wedge \neg y_k$), and $d_1(F_A, F_B, x_1)$ (evaluating to $A \vee B$) build a formula $F_g \in \langle d_1 \rangle_{\mathrm{clone}}$ with $F_g(0, \mathbf{y}) = g(\mathbf{y})$, hence $F_g = f$. Thus $\langle d_1 \rangle_{\mathrm{clone}} = D_1$.
  - Let $d(x, y, z) := \neg\mathrm{maj}(x, y, z) \in D$. Then $d(x, x, x) = \neg x$ and $\neg d(x, y, z) = \mathrm{maj}(x, y, z)$, so $\{\neg x, \mathrm{maj}\} \subseteq \langle d \rangle_{\mathrm{clone}}$. For any $n$-ary $f(x_1, \mathbf{y}) \in D$ with $g(\mathbf{y}) := f(0, \mathbf{y})$, starting from $F_0 = x_1$, $F_1 = \neg x_1$, $F_{y_i} = y_i$, $F_{\neg y_i} = \neg y_i$ and combining via $\mathrm{maj}(F_A, F_B, x_1)$ ($A \wedge B$ at $x_1 = 0$) and $\mathrm{maj}(F_A, F_B, \neg x_1)$ ($A \vee B$ at $x_1 = 0$) builds $F_g \in \langle d \rangle_{\mathrm{clone}}$ agreeing with $f$ at $x_1 = 0$, hence everywhere by self-duality. Thus $\langle d \rangle_{\mathrm{clone}} = D$.
- **$L_0, L_1, L_2, L_3, L$:** Standard linear algebra over $\mathbb{F}_2$: every affine function has the form $c \oplus \bigoplus_{i \in S} x_i$:
  - $L_0$ ($c = 0$): generated by $x \oplus y$ (with $0 = x \oplus x$).
  - $L_1$ ($|S| + c$ odd): generated by $x \oplus y \oplus 1$ (with $1 = x \oplus x \oplus 1$).
  - $L_2$ ($c = 0$, $|S|$ odd): generated by $x \oplus y \oplus z$.
  - $L_3$ ($|S|$ odd, $c \in \{0, 1\}$): generated by $x \oplus y \oplus z \oplus 1$ (giving $\neg x = x \oplus x \oplus x \oplus 1$ and $x \oplus y \oplus z = \neg(x \oplus y \oplus z \oplus 1)$).
  - $L$ (all affine): generated by $G_{IL} = \{x \oplus y, x \oplus y \oplus 1\}$ (both in $\mathcal{F}_2$ via $IL_0$ and $IL_1$).
- **$N_2$ and $I_2$:** Trivially $\langle \neg x \rangle_{\mathrm{clone}} = N_2$ and $\langle x \rangle_{\mathrm{clone}} = I_2$.
- **$S_0$ and $S_{02}$ (self-contained):**
  - Let $h \in S_0 = \mathrm{Pol}(\{\mathrm{OR}^\ell : \ell \ge 1\})$ be $n$-ary, and set $q(a, b) := a \vee \neg b \in S_0$. If $h^{-1}(0) = \emptyset$, then $h \equiv 1 = q(x, x) \in \langle q \rangle_{\mathrm{clone}}$. Otherwise, if for every coordinate $j \in \{1, \dots, n\}$ there existed $r^{(j)} \in h^{-1}(0)$ with $r^{(j)}_j = 1$, then the matrix with rows $r^{(1)}, \dots, r^{(n)}$ would have all columns in $\mathrm{OR}^n$ while $h$ outputs $(0, \dots, 0) \notin \mathrm{OR}^n$, contradicting $h \in S_0$. Hence there exists $i \in \{1, \dots, n\}$ such that $x_i = 1 \implies h(\mathbf{x}) = 1$, so $h(\mathbf{x}) = x_i \vee \phi(\mathbf{x})$ for some $\phi : \{0, 1\}^n \to \{0, 1\}$. Using $q(a, b) = a \vee \neg b$:
    - $a \vee b = q(a, q(a, b))$ (so $(x_i \vee A) \vee (x_i \vee B) = x_i \vee (A \vee B)$);
    - $q(x_i, x_i \vee A) = x_i \vee \neg(x_i \vee A) = x_i \vee (\neg x_i \wedge \neg A) = x_i \vee \neg A$;
    - by De Morgan's law, $x_i \vee (A \wedge B) = q(x_i,\, q(x_i, x_i \vee A) \vee q(x_i, x_i \vee B))$.
    Starting from $x_i \vee x_j = q(x_i, q(x_i, x_j))$ and $x_i \vee \neg x_j = q(x_i, x_j)$ (and $x_i \vee 0 = x_i$, $x_i \vee 1 = q(x_i, x_i)$), writing $\phi$ in DNF gives $h = x_i \vee \phi \in \langle q \rangle_{\mathrm{clone}}$. Thus $\langle x \vee \neg y \rangle_{\mathrm{clone}} = S_0$.
  - Let $h \in S_{02} = S_0 \cap R_0$ be $n$-ary, and set $p(a, b, c) := a \vee (b \wedge \neg c) \in S_{02}$. Then $h(\mathbf{x}) = x_i \vee \phi(\mathbf{x})$ with $\phi(0, \dots, 0) = 0$. If $\phi \equiv 0$, then $h = x_i \in \langle p \rangle_{\mathrm{clone}}$. Otherwise, every minterm in the DNF of $\phi$ contains at least one positive literal $x_j$. Using $p(a, b, a) = a \vee b$, $p(x_i, x_i \vee M, z) = x_i \vee (M \wedge \neg z)$, and $p(x_i, x_i \vee M, p(x_i, x_i \vee M, u)) = x_i \vee (M \wedge u)$ (verified directly for $x_i = 1$ and $x_i = 0$), starting from $x_i \vee x_j = p(x_i, x_j, x_i)$ we construct $x_i \vee M$ for every minterm $M$ of $\phi$ and disjoin them via $p(a, b, a)$. Thus $\langle x \vee (y \wedge \neg z) \rangle_{\mathrm{clone}} = S_{02}$.
- **$S_0^k$ and $S_{02}^k$ for every $k \ge 2$ (self-contained):**
  - First check $f_k(x_1, \dots, x_{k+1}, w) := \mathrm{th}_2^{k+1}(x_1, \dots, x_{k+1}) \vee \neg w \in S_0^k$: any input $r \in f_k^{-1}(0)$ has $w = 1$ and at most one $1$ among its first $k + 1$ coordinates; hence any $k$ rows in $f_k^{-1}(0)$ contain at most $k$ ones across the first $k + 1$ coordinates, leaving at least one coordinate all-$0$, so $f_k$ preserves $\mathrm{OR}^k$. Moreover, $f_k(x, \dots, x, w) = x \vee \neg w$ (generating $S_0$, including $1 = f_k(x, \dots, x, x)$) and $f_k(x_1, \dots, x_{k+1}, 1) = \mathrm{th}_2^{k+1}(x_1, \dots, x_{k+1})$.
  - Similarly, $g_k(x_1, \dots, x_{k+1}, u, v) := \mathrm{th}_2^{k+1}(x_1, \dots, x_{k+1}) \vee (u \wedge \neg v) \in S_{02}^k$: $g_k(0,\dots,0) = 0$, any $k$ rows in $g_k^{-1}(0)$ have at most $k$ ones in the first $k+1$ coordinates (so $g_k$ preserves $\mathrm{OR}^k$), $g_k(x, \dots, x, u, v) = x \vee (u \wedge \neg v)$ (generating $S_{02}$), and $g_k(x_1, \dots, x_{k+1}, x_1, x_1) = \mathrm{th}_2^{k+1}(x_1, \dots, x_{k+1})$.
  - Now let $h \in S_0^k$ (resp. $h \in S_{02}^k$) be any $n$-ary function. We show $h \in \langle f_k \rangle_{\mathrm{clone}}$ (resp. $h \in \langle g_k \rangle_{\mathrm{clone}}$) by induction on $m := |h^{-1}(0) \setminus \{(0, \dots, 0)\}|$:
    - *Base case ($m \le k$):* Since $h \in S_0^k$, any $k$ tuples in $h^{-1}(0)$ share a coordinate equal to $0$. Because $(0, \dots, 0)$ already has $0$ in every coordinate, all tuples in $h^{-1}(0)$ share a common coordinate $i$ equal to $0$; hence $h \in S_0 = \langle x \vee \neg w \rangle \subseteq \langle f_k \rangle$ (and if $h \in S_{02}^k$, $h \in S_{02} = \langle x \vee (u \wedge \neg v) \rangle \subseteq \langle g_k \rangle$).
    - *Inductive step ($m \ge k + 1$):* Choose $k + 1$ distinct nonzero tuples $r^{(1)}, \dots, r^{(k+1)} \in h^{-1}(0) \setminus \{(0, \dots, 0)\}$. For each $s \in \{1, \dots, k+1\}$, define $h_s(\mathbf{x}) := 1$ if $\mathbf{x} = r^{(s)}$ and $h_s(\mathbf{x}) := h(\mathbf{x})$ otherwise. Then $h_s^{-1}(0) = h^{-1}(0) \setminus \{r^{(s)}\} \subseteq h^{-1}(0)$, so $h_s \in S_0^k$ (and since $r^{(s)} \neq (0,\dots,0)$, $h_s(0,\dots,0) = h(0,\dots,0)$, so $h_s \in S_{02}^k$ whenever $h \in S_{02}^k$) with strictly smaller $m - 1$. By the inductive hypothesis, every $h_s$ lies in $\langle f_k \rangle$ (resp. $\langle g_k \rangle$). Finally,
      $$h(\mathbf{x}) = \mathrm{th}_2^{k+1}\bigl(h_1(\mathbf{x}), \dots, h_{k+1}(\mathbf{x})\bigr) \qquad \text{for all } \mathbf{x} \in \{0, 1\}^n,$$
      since for $h(\mathbf{x}) = 1$ all $k+1 \ge 3$ arguments equal $1$, for $\mathbf{x} = r^{(t)}$ exactly $1$ argument equals $1$, and for $\mathbf{x} \in h^{-1}(0) \setminus \{r^{(1)}, \dots, r^{(k+1)}\}$ all arguments equal $0$. Hence $h \in \langle f_k \rangle_{\mathrm{clone}}$ (resp. $\langle g_k \rangle_{\mathrm{clone}}$).
- **$S_1, S_1^k, S_{12}, S_{12}^k$:** Exact Boolean duals of $S_0, S_0^k, S_{02}, S_{02}^k$ under $x \mapsto \neg x$.

#### Step 2: Proof of Part (2) (Galois Correspondence)

- **First identity ($\langle \Gamma \rangle_{\max} = \mathrm{Inv}(\mathcal{F}_2 \cap \mathrm{pPol}(\Gamma))$ for all $\Gamma \subseteq \mathrm{Rel}(\{0, 1\})$):**
  - ($\subseteq$): For every $f \in \mathcal{F}_2 \cap \mathrm{pPol}(\Gamma)$, we have $\Gamma \subseteq \mathrm{Inv}(\{f\})$ and (by definition of $\mathcal{F}_2$) $\mathrm{Inv}(\{f\})$ is a max-co-clone; hence $\langle \Gamma \rangle_{\max} \subseteq \mathrm{Inv}(\{f\})$. Taking the intersection over all $f \in \mathcal{F}_2 \cap \mathrm{pPol}(\Gamma)$ yields $\langle \Gamma \rangle_{\max} \subseteq \mathrm{Inv}(\mathcal{F}_2 \cap \mathrm{pPol}(\Gamma))$.
  - ($\supseteq$): Set $\Lambda := \langle \Gamma \rangle_{\max}$. By Theorem `the:max-post` (`arXiv:1210.3344v1`, Table `tab:max-post`), $\Lambda$ is one of the 22 families listed above. By Step 1, $G_\Lambda \subseteq \mathcal{F}_2$ satisfies $\mathrm{Inv}(G_\Lambda) = \Lambda$. Since $\Gamma \subseteq \Lambda = \mathrm{Inv}(G_\Lambda)$, we have $G_\Lambda \subseteq \mathcal{F}_2 \cap \mathrm{pPol}(\Gamma)$, and therefore
    $$\mathrm{Inv}\bigl(\mathcal{F}_2 \cap \mathrm{pPol}(\Gamma)\bigr) \subseteq \mathrm{Inv}(G_\Lambda) = \Lambda = \langle \Gamma \rangle_{\max}.$$

- **Second identity ($[C] = \mathcal{F}_2 \cap \mathrm{pPol}\,\mathrm{Inv}(C)$ for all $C \subseteq \mathcal{F}_2$):**
  Since $\mathcal{F}_2 \subseteq \mathrm{Op}(\{0, 1\})$ consists exclusively of total Boolean functions, $\mathcal{F}_2 \cap \mathrm{pPol}\,\mathrm{Inv}(C) = \mathcal{F}_2 \cap \mathrm{Pol}\,\mathrm{Inv}(C)$. By Geiger (1968) and Bodnarchuk–Kaluzhnin–Kotov–Romov (1969), $\mathrm{Pol}\,\mathrm{Inv}(C) = \langle C \rangle_{\mathrm{clone}}$ for every set $C \subseteq \mathrm{Op}(\{0, 1\})$. Thus $[C] = \mathcal{F}_2 \cap \langle C \rangle_{\mathrm{clone}} = \mathcal{F}_2 \cap \mathrm{pPol}\,\mathrm{Inv}(C)$.

#### Step 3: Proof of Part (1) (Intrinsic Characterization of $\mathcal{F}_2$)

For any $f \in \mathrm{Op}(\{0, 1\})$, by Geiger's theorem $\mathrm{Inv}(\{f\}) = \mathrm{Inv}(\langle f \rangle_{\mathrm{clone}})$, so $f \in \mathcal{F}_2$ iff the Post clone $\langle f \rangle_{\mathrm{clone}}$ is the dual clone $C_\Lambda = \mathrm{Pol}(\Lambda)$ of some $\Lambda$ in Table `tab:max-post`. Comparing Post's complete lattice of Boolean clones (Table `tab:plain-post`, lines 1104–1149) with Table `tab:max-post` (lines 1161–1182):
- **Non-monotone case:** Every non-monotone Post clone lies in
  $$\{BF, R_0, R_1, R_2, D, D_1, L, L_0, L_1, L_2, L_3, N, N_2, S_0, S_0^k, S_{02}, S_{02}^k, S_1, S_1^k, S_{12}, S_{12}^k\}.$$
  Every clone in this list except $N = \langle \neg x, 0 \rangle$ appears in Table `tab:max-post`. However, every function in $N$ is essentially unary ($0$, $1$, $x_i$, or $\neg x_i$), so a single function in $N$ generates only $I_0, I_1, I_2$, or $N_2$ — never $N$. Therefore **every** non-monotone $f \in \mathrm{Op}(\{0, 1\})$ satisfies $\langle f \rangle_{\mathrm{clone}} \in \{C_\Lambda : \Lambda \in \text{Table `tab:max-post`}\}$, i.e., $f \in \mathcal{F}_2$.
- **Monotone case:** The only monotone clones in Table `tab:max-post` are $I_2$ (projections) and $M_2$ (all monotone idempotent functions). A monotone function $f$ generates $I_2$ iff $f$ is a projection, and generates $M_2$ iff $f \in M_2$ (monotone and idempotent) and $f$ belongs to none of the maximal subclones of $M_2$ in Post's lattice. Inspecting Table `tab:plain-post`, the maximal subclones of $M_2$ are precisely $S_{00}^2 = M_2 \cap \mathrm{Pol}(\mathrm{OR}^2)$, $S_{10}^2 = M_2 \cap \mathrm{Pol}(\mathrm{NAND}^2)$, and $D_2 = M_2 \cap \mathrm{Pol}(\mathrm{NEQ})$ (since $V_2 \subset S_{00} \subset S_{00}^2$ and $E_2 \subset S_{10} \subset S_{10}^2$). Thus a monotone $f$ generates $M_2$ iff $f$ is monotone, idempotent, and violates $\mathrm{OR}^2$, $\mathrm{NAND}^2$, and $\mathrm{NEQ}$. $\square$

---

## 5. Proposition 3: Refutation of Lemma `lem:max-clones-implementations` and Non-Regular Max-Co-Clones

### Proposition 3(a): Counterexample to Lemma `lem:max-clones-implementations` (`size-mon-journ.tex`, lines 540–610)

Lemma `lem:max-clones-implementations` of `arXiv:1210.3344v1` asserts:
> *"Let $\Gamma$ be a set of relations and $R \in \langle \Gamma \rangle_{\max}$. Then there is a max-implementation of $R$ by $\Gamma$."*

**Proposition 3(a).** *Lemma `lem:max-clones-implementations` is false. On $D = \{0, 1, 2, 3\}$, let*
$$Q := \{(0, 0)\} \cup \bigl(\{1, 2, 3\}^2 \setminus \{(1, 3)\}\bigr) \subseteq D^2.$$
*Then $\{1, 2, 3\} \in \langle \{Q\} \rangle_{\max\text{-}\exists} \subseteq \langle \{Q\} \rangle_{\max}$, yet there is **no** single-block max-implementation $\exists_{\max}(y_1, \dots, y_q)\, \Phi(x, y_1, \dots, y_q)$ of $\{1, 2, 3\}$ over $\{Q, =_D\}$.*

*Proof.*
**Step 1 ($\{1, 2, 3\} \in \langle \{Q\} \rangle_{\max\text{-}\exists}$):**
- For $Q(x, y)$: fiber sizes over $x = 0, 1, 2, 3$ are $|\{0\}|=1$, $|\{1,2\}|=2$, $|\{1,2,3\}|=3$, $|\{1,2,3\}|=3$; hence $\exists_{\max} y\, Q(x, y) = \{2, 3\}$.
- For $Q(y, x)$: fiber sizes over $x = 0, 1, 2, 3$ are $|\{0\}|=1$, $|\{1,2,3\}|=3$, $|\{1,2,3\}|=3$, $|\{2,3\}|=2$; hence $\exists_{\max} y\, Q(y, x) = \{1, 2\}$.
- Conjunction gives $\{2\} = \{2, 3\} \cap \{1, 2\} \in \langle \{Q\} \rangle_{\max\text{-}\exists}$.
- For $\Phi_1(x, y) := Q(x, y) \wedge \{2\}(y)$: fiber sizes over $x = 0, 1, 2, 3$ are $0, 1, 1, 1$; hence $\exists_{\max} y\, \Phi_1(x, y) = \{1, 2, 3\} \in \langle \{Q\} \rangle_{\max\text{-}\exists} \subseteq \langle \{Q\} \rangle_{\max}$.

**Step 2 (No single-block max-implementation over $\{Q, =_D\}$):**
Let $\mathcal{P}(x, y_1, \dots, y_q)$ be any finite conjunction of equality atoms $u = v$ and $Q$-atoms $Q(u, v)$. Contracting all equality atoms into equivalence classes of variables does not change the extension count $\#\varphi(a)$ for any $a \in D$. Let $G = (V, E)$ be the resulting directed multigraph whose vertices are the equivalence classes, with distinguished vertex $v_x = [x]$ and a directed edge $(u, v) \in E$ for each atom $Q(u, v)$.

Let $C_x \subseteq V$ be the connected component of $v_x$ in the underlying undirected graph of $G$. Every connected component $C \neq C_x$ admits at least one valid assignment (mapping all vertices of $C$ to $0$, since $(0, 0) \in Q$), so the components outside $C_x$ contribute a positive constant factor $K \ge 1$ independent of $x$. Let $c(a)$ denote the number of valid assignments $\psi : C_x \to D$ with $\psi(v_x) = a$, so $\#\varphi(a) = K \cdot c(a)$.

- **Case 1 ($C_x = \{v_x\}$):** Whether or not $v_x$ carries self-loops $Q(v_x, v_x)$, we have $(a, a) \in Q$ for all $a \in \{0, 1, 2, 3\}$, so $c(0) = c(1) = c(2) = c(3) = 1$. Hence $\exists_{\max}(\mathbf{y})\, \mathcal{P} = \{0, 1, 2, 3\} \neq \{1, 2, 3\}$.
- **Case 2 ($C_x$ has an outgoing edge $(v_x, w) \in E$ with $w \neq v_x$):** Because $(2, b), (b, 2), (2, 2) \in Q$ for all $b \in \{1, 2, 3\}$ and $(0, b), (b, 0) \notin Q$ for all $b \in \{1, 2, 3\}$, every valid assignment $\psi : C_x \to D$ with $\psi(v_x) = 1$ takes values in $\{1, 2, 3\}$, and changing $\psi(v_x)$ from $1$ to $2$ yields a valid assignment $\psi'$ with $\psi'(v_x) = 2$. This gives an injection showing $c(2) \ge c(1)$. Moreover, the assignment $\psi^*(v_x) := 2$ and $\psi^*(u) := 3$ for all $u \in C_x \setminus \{v_x\}$ is valid (all edges map into $\{(2,2), (2,3), (3,2), (3,3)\} \subseteq Q$) and does not lie in the image of this injection because $(\psi(v_x), \psi^*(w)) = (1, 3) \notin Q$. Thus $c(2) \ge c(1) + 1 > c(1)$, so $1 \notin \exists_{\max}(\mathbf{y})\, \mathcal{P}$.
- **Case 3 ($C_x$ has an incoming edge $(w, v_x) \in E$ with $w \neq v_x$):** Symmetrically, replacing $\psi(v_x) = 3$ with $2$ injects extensions of $3$ into extensions of $2$, while $\psi^{**}(v_x) := 2$ and $\psi^{**}(u) := 1$ for all $u \in C_x \setminus \{v_x\}$ is valid (only pairs in $\{1, 2\}^2 \subseteq Q$) and is missed because $(\psi^{**}(w), 3) = (1, 3) \notin Q$. Thus $c(2) \ge c(3) + 1 > c(3)$, so $3 \notin \exists_{\max}(\mathbf{y})\, \mathcal{P}$.

Since $C_x$ is connected, Cases 1–3 are exhaustive, so $\exists_{\max}(\mathbf{y})\, \mathcal{P} \neq \{1, 2, 3\}$. $\square$

*Diagnosis of the gap in `size-mon-journ.tex` (lines 600–609):* In step (3) of the proof of Lemma `lem:max-clones-implementations`, the authors claim that any $\mathbf{a} \in R$ has exactly $L N^c$ extensions to $\Psi(\mathbf{x}, \mathbf{u}) = \bigwedge_{s=1}^c \Phi(\mathbf{x}, \mathbf{y}, \mathbf{z}^s)$. In fact, $\mathbf{a} \in R$ has $L$ optimal extensions $\mathbf{b}$ with $N$ extensions each, **plus** potentially different numbers $k(\mathbf{a})$ of *suboptimal* extensions $\mathbf{b}$ having $0 < N'(\mathbf{a}, \mathbf{b}) < N$ extensions in $\Phi$, yielding total count $L N^c + \sum_{\mathbf{b} \text{ subopt}} N'(\mathbf{a}, \mathbf{b})^c$. Because this secondary term can strictly differ between two tuples $\mathbf{a}_1, \mathbf{a}_2 \in R$, the tie in $R$ is broken for every finite $c \ge 1$. (Notice that `Theorem the:max-implementation` on AP-reducibility remains valid under iterated max-implementations by transitivity of $\le_{\mathrm{AP}}$.)

### Proposition 3(b): Existence of a Non-Regular Max-Co-Clone on $|D| \ge 6$

**Proposition 3(b).** *Let $D$ be any finite set with $|D| \ge 6$, with distinct elements $0, 1, 2, 3, 4, 5 \in D$, and define*
$$B := \bigl(\{0\} \times \{3\}\bigr) \cup \bigl(\{1, 2\} \times \{4, 5\}\bigr) \subseteq D^2.$$
*Then $\langle \{B\} \rangle_{\max} = \langle \{=_D, B, \{1, 2\}, \{4, 5\}\} \rangle_{\mathrm{plain}}$, and $\exists y\, B(x, y) = \{0, 1, 2\} \notin \langle \{B\} \rangle_{\max}$. Thus $\langle \{B\} \rangle_{\max}$ is not a regular co-clone.*

*Proof.* Set $\mathcal{M}_B := \langle \{=_D, B, \{1, 2\}, \{4, 5\}\} \rangle_{\mathrm{plain}}$. Notice first that $\exists_{\max} y\, B(x, y) = \{1, 2\}$ (fibers of sizes $1, 2, 2, 0, 0, 0$) and $\exists_{\max} x\, B(x, y) = \{4, 5\}$ (fibers of sizes $0, 0, 0, 1, 2, 2$), so $\mathcal{M}_B \subseteq \langle \{B\} \rangle_{\max}$.

For the reverse inclusion, we prove $\mathcal{M}_B$ is closed under arbitrary multi-variable max-implementation $\exists_{\max}(\mathbf{y})\, \Phi(\mathbf{x}, \mathbf{y})$. If $\Phi = \emptyset$, the result is $D^n$ (or $\emptyset_n$), both in $\mathcal{M}_B$. Otherwise, contract equality atoms in $\Phi$ into equivalence classes and decompose the graph of $B$-atoms into connected components $C_1, \dots, C_r$. Since $B \subseteq \{0, 1, 2\} \times \{3, 4, 5\}$ and $\{0, 1, 2\} \cap \{3, 4, 5\} = \emptyset$, every component $C_t$ with at least one $B$-edge is bipartite with left-part $L_t$ (sources of $B$-edges) and right-part $R_t$ (targets of $B$-edges); any valid assignment on $C_t$ is either **Type 0** (all of $L_t$ mapped to $0$, all of $R_t$ mapped to $3$) or **Type 1** (each vertex of $L_t$ mapped independently into $\{1, 2\}$, each vertex of $R_t$ mapped independently into $\{4, 5\}$).

For any fixed assignment $\mathbf{a}$ to $\mathbf{x}$, the extension count factors across components: $N_\Phi(\mathbf{a}) = \prod_{t=1}^r N_t(\mathbf{a})$.
- Components containing no free variable contribute a positive constant factor independent of $\mathbf{a}$ (since $\Phi \neq \emptyset$).
- Components containing no auxiliary equivalence class enforce a constraint on $\mathbf{x}$ that is a conjunction of atoms from $\{=_D, B, \{1, 2\}, \{4, 5\}\}$, contributing factor $1$ if satisfied and $0$ otherwise.
- Any remaining component $C_t$ contains at least one $B$-edge, at least one free variable, and $k_t \ge 1$ auxiliary equivalence classes. Fixing $\mathbf{a}$ fixes the type of $C_t$: Type 0 gives $N_t(\mathbf{a}) = 1$ (if not blocked by $\{1, 2\}$ or $\{4, 5\}$ atoms), Type 1 gives $N_t(\mathbf{a}) = 2^{k_t} \ge 2$, and any incompatible assignment gives $0$.

Because no atom of $\mathcal{M}_B$ forbids $\{1, 2\}$ on $L_t$ or $\{4, 5\}$ on $R_t$, setting every free vertex in any $L_t$ (or constrained by $\{1, 2\}$) to $1$, every free vertex in any $R_t$ (or constrained by $\{4, 5\}$) to $4$, and every unconstrained isolated free vertex to $0$ yields a valid assignment $\mathbf{a}^*$ that **simultaneously** achieves Type 1 (maximum factor $2^{k_t} \ge 2 > 1$) on every mixed component $C_t$! Therefore $\mathbf{a}$ maximizes $N_\Phi(\mathbf{a})$ if and only if $\mathbf{a}$ satisfies all free-only components and places every free variable in a mixed component $C_t$ into $\{1, 2\}$ (if in $L_t$) or $\{4, 5\}$ (if in $R_t$). This condition is a finite conjunction of atoms from $\{=_D, B, \{1, 2\}, \{4, 5\}\}$, so $\exists_{\max}(\mathbf{y})\, \Phi \in \mathcal{M}_B$. Thus $\langle \{B\} \rangle_{\max} = \mathcal{M}_B$.

Finally, define the partial unary function $u : D \setminus \{3\} \to D$ by $u(0) := 3$ and $u(d) := d$ for all $d \in D \setminus \{0, 3\}$. Then $u$ preserves $=_D$, $\{1, 2\}$, $\{4, 5\}$, and $B$ (since $(0, 3) \in B$ has $3 \notin \mathrm{dom}(u)$, while $u$ fixes $\{1, 2\} \times \{4, 5\}$ pointwise), so $u \in \mathrm{pPol}(\mathcal{M}_B)$. Yet $0 \in \{0, 1, 2\} \cap \mathrm{dom}(u)$ while $u(0) = 3 \notin \{0, 1, 2\}$, so $\{0, 1, 2\} \notin \mathcal{M}_B = \langle \{B\} \rangle_{\max}$. $\square$

---

## 6. Concluding Remarks and Open Questions

1. **Problem 2 (`pro:max-quantification`):** Completely settled in the negative for every finite domain $|D| \ge 3$ (Theorem 1). On $D = \{0, 1\}$, Bulatov and Hedayaty assert (lines 629–634 and 2210–2213) that max-existential co-clones coincide with sets of relations invariant under total surjective functions (which are closed under both $\exists$ and $\forall$ by Börner et al. 2009); note that their sentence implicitly assumes every Boolean max-existential co-clone is closed under unrestricted $\exists$ even when fibers of size $2$ occur, which is non-obvious because $\exists_{\max} y\, R$ equals $\forall y\, R$ rather than $\exists y\, R$ when $\max_{\mathbf{x}} |R(\mathbf{x}, y)| = 2$. Determining whether every Boolean max-existential co-clone is indeed closed under unrestricted $\exists$ would sharpen the $|D| = 2$ side of Problem 2, while Theorem 1 already rules out any general finite-domain Galois correspondence for all $|D| \ge 3$.
2. **Problem 1 (`pro:max-implementation`):** Completely settled positively on $D = \{0, 1\}$ (Theorem 2). For general finite domains $|D| \ge 3$, Problem 1 remains open; Proposition 3(b) shows that any Galois class $\mathcal{F}$ for $|D| \ge 6$ would necessarily contain genuinely partial operations, and Proposition 3(a) shows that single-block max-implementations do not suffice to generate $\langle \Gamma \rangle_{\max}$ for $|D| \ge 4$.
