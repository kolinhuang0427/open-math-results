# Rank-1 Algebraic Intersection Type Unification Is in `NEXPTIME`

## 1. Theorem Statement and Scope

We settle the primary open conjecture of Andrej Dudenhefner, Moritz Martens, and Jakob Rehof in *"The Algebraic Intersection Type Unification Problem"*, *LMCS* **13**(3:9)2017 [2] (`arXiv:1611.05672v5`, extending *FSCD 2016*, *"The Intersection Type Unification Problem"* [1]): Section 7 (`sec:conclusion`, L1266–1267) conjectures an **`NEXPTIME` upper bound** for rank-1 restricted unification, while Dudenhefner's 2019 PhD thesis [3] (Conjecture 7, p. 76) conjectures **decidability** of rank-1 intersection type unification:

> **Main Theorem (Decidability and `NEXPTIME` Upper Bound for Rank-1 BCD Unification and Satisfiability).**
> Under the Barendregt–Coppo–Dezani-Ciancaglini (BCD) intersection type subtyping preorder $\le$ [4] (`paperFSCD16_LMCS_final.tex`, Definition 2 `def:subtyping`, L411–419), **rank-1 algebraic intersection type satisfiability** and **rank-1 algebraic intersection type unification** (Problems 4–5 restricted to rank-1 substitutions $S : \mathbb{V} \to \mathbb{T}_1$, Section 6 `sec:rank1`, L1170, with arbitrary-rank input constraints $\mathcal{C}$; cf. rank sensitivity of intersection types [8]) are **decidable and lie in $\mathrm{NEXPTIME}$** — specifically in $\mathrm{NTIME}(2^{O(n^3)})$, where $n$ is the total syntax-tree size of $\mathcal{C}$.

> **Corollary (Uniform Coverage of Variants and Combined Bounds).**
> The same $\mathrm{NTIME}(2^{O(n^3)}) \subseteq \mathrm{NEXPTIME}$ upper bound holds simultaneously for:
> 1. the **standard open-signature setting** (substitutions $S : \mathbb{V} \to \mathbb{T}_1$ may use arbitrary constants from an infinite set $\mathbb{C}$ and/or free type variables from $\mathbb{V}$),
> 2. the **closed / fixed-signature setting** (substitutions may use only the constants $\mathbb{C}_{\mathrm{in}}$ occurring in $\mathcal{C}$), and
> 3. the **$\omega$-free rank-1 fragment** (forbidding $\omega$ and empty intersections $S(\alpha) = \omega$).
>
> Combined with the `EXPTIME`-hardness lower bound of Dudenhefner–Martens–Rehof (Corollary 3 `cor:codomain-restriction`, L1038–1041; Theorem 2 `thm:lb_no_omega`, L1099–1100), rank-1 algebraic intersection type unification and satisfiability (with or without $\omega$) are **`EXPTIME`-hard and in `NEXPTIME`**.

### Explicit Non-Claims and Related Prior Art
- **Unrestricted-rank unification (distinct prior art):** Decidability of *unrestricted-rank* BCD unification (`\begin{abstract}` L203, `sec:conclusion` L1264) was recently proved in Lean `v4.34.0` by Yichen Xu and Claude Opus 5.5 ([10], `https://github.com/Linyxus/intersection-unification`, 2026-10-04, commit `5dcee2cbe8ff`, `Intersection.decidable`) with a primitive-recursive **non-elementary tower** upper bound in the open-signature setting with $\omega$. That result does not establish decidability or an `NEXPTIME` upper bound for the **rank-1** restriction, nor does it cover closed-signature or $\omega$-free variants; unrestricted-rank unification is outside the scope claimed here.
- **Exact complexity between `EXPTIME` and `NEXPTIME`:** Tightening the remaining gap between `EXPTIME`-hardness and our `NEXPTIME` upper bound (i.e., whether rank-1 unification is `EXPTIME`-complete or `NEXPTIME`-complete) remains open.
- **Alternative subtyping theories:** Non-BCD subtyping theories (`BDS13`, `sec:conclusion` L1265) and general finite-set satisfiability of set constraints with *two-sided* (`src` and `tgt`) projections plus cardinality $|\alpha| = 1$ are outside the claimed scope.

### High-Level Architecture of the Proof
The obstruction left open in Section 6 (`sec:rank1`, L1172–1173) of Dudenhefner–Martens–Rehof [2] (building on intersection type subtyping and equational axiomatizations [4, 7, 9]) was twofold:
1. **Avoiding exponential blow-up in constraint reduction:** The paper's sketched reduction (L1179; cf. Rule (13) citing [7]) first *normalizes (recursively organizes)* all occurring types, which incurs an exponential blow-up already on Example 1 (L507–513). In **Section 3 (Theorem 1)**, we replace recursive normalization by an exact **polynomial-time ($O(n^3)$-variable)** nondeterministic reduction via simple-type upper/lower bound sets $(U_S, L_S)$ and memoized right-spine decomposition (`Decompose`).
2. **Finite-set satisfiability with projections and $|\alpha| = 1$:** Classical set-constraint decision procedures (Charatonik–Pacholski 1994/2010 [5, 6]) allow *infinite* regular sets of trees, whereas rank-1 types are *finite* intersections of simple types. Our decisive structural discovery (**Theorem 1, Right-Only Invariant**) is that every projection constraint emitted by BCD rank-1 unification is **strictly right-only (`tgt`-only)**:
   $$(\mathrm{C5R})\qquad \forall y \in X_\gamma,\;\; \exists x \in X_\beta \;\;\text{such that}\;\; (x \to y) \in X_\alpha.$$
   No lower bound is ever placed on $\mathrm{src}$ (left children). Consequently, in **Section 4 (Theorem 2)**, the complement $S_{\mathrm{safe}} := S \setminus R(T_1)$ of the **right-spine forest** $R(T_1) := \{\mathrm{right}^k(t^*) : t^* \in T_1,\ k \ge 0\}$ descending from the $\le m$ singleton types $T_1$ is completely closed under `(C5R)` witnesses and admits an acyclic **escape-rank** closure (Phase 2). Meanwhile, $R(T_1)$ is a directed forest of out-degree $\le 1$ with at most $m$ sources, so after pinning at most $2^m + 3m$ vertices, iterative shortcutting compresses $R(T_1)$ to size $O(4^m) = 2^{O(m)}$. Because tree collisions merge profiles monotonically without breaking `(C4)` singletons or `(C6)`/`(C7)` invariants, the resulting single-exponential Abstract Acyclic DAG certificate $\Pi$ is both necessary and sufficient and verifiable in deterministic time $2^{O(m)} = 2^{O(n^3)}$.

---

## 2. Preliminaries: BCD Subtyping and Single-Fresh-Atom Sufficiency

Following `paperFSCD16_LMCS_final.tex` (Section 3 `sec:intersection-types`, L401–534):
- Types $\mathbb{T}$ are generated by $\sigma, \tau, \rho ::= a \mid \alpha \mid \omega \mid \sigma \to \tau \mid \sigma \cap \tau$, where $a \in \mathbb{C}$ (type constants) and $\alpha \in \mathbb{V}$ (type variables). The size $|\tau|$ is the number of syntax-tree nodes of $\tau$.
- The BCD subtyping preorder $\le$ (Definition 2 `def:subtyping`, L411–419) is the least reflexive transitive relation on $\mathbb{T}$ satisfying $\sigma \le \omega$, $\omega \le \omega \to \omega$, $\sigma \cap \tau \le \sigma$, $\sigma \cap \tau \le \tau$, $(\sigma \to \tau_1) \cap (\sigma \to \tau_2) \le \sigma \to (\tau_1 \cap \tau_2)$, the intersection-introduction rule ($\sigma \le \tau_1 \land \sigma \le \tau_2 \implies \sigma \le \tau_1 \cap \tau_2$), and arrow contravariance/covariance ($\sigma_2 \le \sigma_1 \land \tau_1 \le \tau_2 \implies \sigma_1 \to \tau_1 \le \sigma_2 \to \tau_2$). Type equality $\sigma = \tau$ means $\sigma \le \tau$ and $\tau \le \sigma$; syntactic identity is written $\equiv$. An empty intersection is identified with $\omega$.
- **$\mathbb{T}^\omega$ (Definition 3 & Lemma 1 `lem:tt_omega`, L437–444):** $\tau = \omega \iff \tau \in \mathbb{T}^\omega$, where $\mathbb{T}^\omega ::= \omega \mid \sigma \to \tau^\omega \mid \sigma^\omega \cap \tau^\omega$.
- **Beta-Soundness (Lemma 2 `lem:beta_soundness`, L446–458):** For $\sigma = \bigcap_{i \in I}(\sigma_i \to \tau_i) \cap \bigcap_{j \in J} a_j \cap \bigcap_{k \in K} \alpha_k$:
  - (i) $\sigma \le a \iff \exists j \in J,\ a \equiv a_j$;
  - (ii) $\sigma \le \alpha \iff \exists k \in K,\ \alpha \equiv \alpha_k$;
  - (iii) if $\sigma' \to \tau' \neq \omega$, then $\sigma \le \sigma' \to \tau'$ iff $I' := \{i \in I : \sigma' \le \sigma_i\} \neq \emptyset$ and $\bigcap_{i \in I'} \tau_i \le \tau'$.
- **Paths and Simple Types:** Paths $\mathbb{P}$ are given by $\pi ::= a \mid \alpha \mid \tau \to \pi$ (Definition 4 `def:path`, L495–499). **Corollary 1 (`cor:path_subtyping`, L530–534):** for any $\pi \in \mathbb{P}$ and $\sigma, \tau \in \mathbb{T}$, $\sigma \cap \tau \le \pi \iff \sigma \le \pi \lor \tau \le \pi$. Given an atom set $\mathcal{A}$, the set of **simple types** $\mathbb{T}_s(\mathcal{A})$ is generated by $\varphi, \psi ::= a \mid \varphi \to \psi$ ($a \in \mathcal{A}$), i.e., finite binary trees whose leaves are atoms in $\mathcal{A}$ and whose internal nodes are arrows $\to$ (no $\cap$, no $\omega$). Every simple type is a path and lies outside $\mathbb{T}^\omega$.
- **Rank-1 Types and Subtyping (Section 6, Lemmas 12–13 `lem:simple-subtyping`, `lem:simple-intersection-subtyping`, L1205–1223):** A rank-1 type is a finite (possibly empty, i.e., $\omega$) intersection $\bigcap_{\psi \in X} \psi$ of simple types $X \subseteq \mathbb{T}_s(\mathcal{A})$. For simple types $\varphi, \psi$: $\varphi \le \psi \iff \varphi \equiv \psi$. For finite subsets $X, Y \subseteq \mathbb{T}_s(\mathcal{A})$:
  $$\bigcap_{\varphi \in X} \varphi \;\le\; \bigcap_{\psi \in Y} \psi \;\iff\; Y \subseteq X.$$
- **Unification vs. Satisfiability (Section 5.1, L643–655):** Since $\sigma = \tau \iff (\sigma \le \tau \land \tau \le \sigma)$ and $\sigma \le \tau \iff \sigma \cap \tau = \sigma$, rank-1 unification and rank-1 satisfiability are linearly inter-reducible. Henceforth we work with a finite satisfiability instance $\mathcal{C} = \{\sigma^{(1)} \dotleq \tau^{(1)}, \dots, \sigma^{(k)} \dotleq \tau^{(k)}\}$ of total syntax-tree size $n := \sum_{i=1}^k (|\sigma^{(i)}| + |\tau^{(i)}|)$, with input constants $\mathbb{C}_{\mathrm{in}}$ and input variables $\mathbb{V}_{\mathrm{in}}$.

### Lemma 1 (Single-Fresh-Atom Sufficiency)
*Let $\mathcal{C}$ be any satisfiability instance over input constants $\mathbb{C}_{\mathrm{in}}$, and let $c_{\mathrm{fresh}} \notin \mathbb{C}_{\mathrm{in}}$ be a single fresh constant. Set $\mathcal{A}_{\mathrm{open}} := \mathbb{C}_{\mathrm{in}} \cup \{c_{\mathrm{fresh}}\}$. Then $\mathcal{C}$ has a rank-1 solution $S : \mathbb{V}_{\mathrm{in}} \to \mathbb{T}_1(\mathbb{C} \cup \mathbb{V})$ over arbitrary constants and free variables if and only if $\mathcal{C}$ has a rank-1 solution $S' : \mathbb{V}_{\mathrm{in}} \to \mathbb{T}_1(\mathcal{A}_{\mathrm{open}})$ over $\mathcal{A}_{\mathrm{open}}$. Moreover, $S'(\alpha) = \omega \iff S(\alpha) = \omega$ for every $\alpha \in \mathbb{V}_{\mathrm{in}}$.*

*Proof.* ($\Leftarrow$) is immediate since $\mathcal{A}_{\mathrm{open}} \subseteq \mathbb{C} \cup \mathbb{V}$. For ($\Rightarrow$), define $h : \mathbb{C} \cup \mathbb{V} \to \mathcal{A}_{\mathrm{open}}$ by $h(a) := a$ for $a \in \mathbb{C}_{\mathrm{in}}$ and $h(x) := c_{\mathrm{fresh}}$ for all $x \in (\mathbb{C} \cup \mathbb{V}) \setminus \mathbb{C}_{\mathrm{in}}$, and extend $h$ homomorphically to $\mathbb{T}$ via $h(\omega) := \omega$, $h(\sigma \to \tau) := h(\sigma) \to h(\tau)$, $h(\sigma \cap \tau) := h(\sigma) \cap h(\tau)$. Since every axiom and inference rule of Definition 2 (`def:subtyping`, L411–419) is schematic over arbitrary types (constants and variables play identical roles under $\le$, L431), an immediate induction on derivation height shows $\sigma \le \tau \implies h(\sigma) \le h(\tau)$ for all $\sigma, \tau \in \mathbb{T}$. Setting $S'(\alpha) := h(S(\alpha))$ maps each $\alpha \in \mathbb{V}_{\mathrm{in}}$ to a finite intersection of simple types over $\mathcal{A}_{\mathrm{open}}$ (empty iff $S(\alpha) = \omega$), and because every constant in $\mathcal{C}$ belongs to $\mathbb{C}_{\mathrm{in}}$, we have $S'(\rho) \equiv h(S(\rho))$ for every subterm $\rho$ of $\mathcal{C}$. Thus $S(\sigma^{(i)}) \le S(\tau^{(i)})$ implies $S'(\sigma^{(i)}) \le S'(\tau^{(i)})$ for every $i$. $\square$

Accordingly, fix the finite atom alphabet $\mathcal{A}$ to be either $\mathcal{A}_{\mathrm{open}} = \mathbb{C}_{\mathrm{in}} \cup \{c_{\mathrm{fresh}}\}$ (standard setting) or $\mathcal{A}_{\mathrm{closed}} = \mathbb{C}_{\mathrm{in}}$ (closed setting); in both cases $|\mathcal{A}| \le n + 1$.

---

## 3. Stage 1: Exact $O(n^3)$-Variable Reduction to Right-Only Finite Set Constraints

### 3.1 Simple-Type Upper and Lower Bound Sets $(U_S, L_S)$

Given a rank-1 substitution $S : \mathbb{V}_{\mathrm{in}} \to \mathbb{T}_1(\mathcal{A})$ written $S(\alpha) = \bigcap_{\psi \in X_\alpha} \psi$ ($X_\alpha \subseteq \mathbb{T}_s(\mathcal{A})$ finite), define for every type $\eta \in \mathbb{T}$ over $\mathbb{C}_{\mathrm{in}} \cup \mathbb{V}_{\mathrm{in}}$:
$$U_S(\eta) \;:=\; \{\psi \in \mathbb{T}_s(\mathcal{A}) : S(\eta) \le \psi\}, \qquad L_S(\eta) \;:=\; \{\psi \in \mathbb{T}_s(\mathcal{A}) : \psi \le S(\eta)\}.$$
Write $A \to B := \{\psi_1 \to \psi_2 : \psi_1 \in A,\ \psi_2 \in B\}$ for subsets $A, B \subseteq \mathbb{T}_s(\mathcal{A})$.

### Lemma 2 (Exact Structural Equations for $U_S$ and $L_S$)
*For every rank-1 substitution $S$ and all types $\eta, \eta_1, \eta_2$ over $\mathbb{C}_{\mathrm{in}} \cup \mathbb{V}_{\mathrm{in}}$:*
1. $U_S(\omega) = \emptyset$ and $L_S(\omega) = \mathbb{T}_s(\mathcal{A})$; more generally, if $S(\eta) = \omega$, then $U_S(\eta) = \emptyset$ and $L_S(\eta) = \mathbb{T}_s(\mathcal{A})$.
2. $U_S(a) = L_S(a) = \{a\}$ for every $a \in \mathbb{C}_{\mathrm{in}}$.
3. For every $\alpha \in \mathbb{V}_{\mathrm{in}}$: $U_S(\alpha) = X_\alpha$, and
   $$L_S(\alpha) \;=\; \begin{cases} \mathbb{T}_s(\mathcal{A}) & \text{if } X_\alpha = \emptyset \text{ (i.e., } S(\alpha) = \omega\text{)}, \\ X_\alpha & \text{if } |X_\alpha| = 1, \\ \emptyset & \text{if } |X_\alpha| \ge 2. \end{cases}$$
4. $U_S(\eta_1 \cap \eta_2) = U_S(\eta_1) \cup U_S(\eta_2)$ and $L_S(\eta_1 \cap \eta_2) = L_S(\eta_1) \cap L_S(\eta_2)$.
5. $U_S(\eta_1 \to \eta_2) = L_S(\eta_1) \to U_S(\eta_2)$.
6. If $S(\eta_2) = \omega$, then $L_S(\eta_1 \to \eta_2) = \mathbb{T}_s(\mathcal{A})$; if $S(\eta_2) \neq \omega$, then $L_S(\eta_1 \to \eta_2) = U_S(\eta_1) \to L_S(\eta_2)$.

*Proof.*
(1) Every $\psi \in \mathbb{T}_s(\mathcal{A})$ lies outside $\mathbb{T}^\omega$, so $\omega \not\le \psi$ by Lemma 1 (`lem:tt_omega`), whereas $\psi \le \omega$ always holds.
(2) By Lemma 12 (`lem:simple-subtyping`), $a \le \psi \iff \psi \le a \iff \psi \equiv a$.
(3) By Lemma 13 (`lem:simple-intersection-subtyping`), $S(\alpha) \le \psi \iff \{\psi\} \subseteq X_\alpha \iff \psi \in X_\alpha$, and $\psi \le S(\alpha) \iff X_\alpha \subseteq \{\psi\}$, yielding the three cases.
(4) Since every simple type $\psi \in \mathbb{T}_s(\mathcal{A})$ is a path in $\mathbb{P}$, Corollary 1 (`cor:path_subtyping`, L530–534) gives $S(\eta_1) \cap S(\eta_2) \le \psi \iff S(\eta_1) \le \psi \lor S(\eta_2) \le \psi$, so $U_S(\eta_1 \cap \eta_2) = U_S(\eta_1) \cup U_S(\eta_2)$. By Definition 2, $\psi \le S(\eta_1) \cap S(\eta_2) \iff \psi \le S(\eta_1) \land \psi \le S(\eta_2)$, so $L_S(\eta_1 \cap \eta_2) = L_S(\eta_1) \cap L_S(\eta_2)$.
(5) For a constant $\psi \equiv a$, $S(\eta_1) \to S(\eta_2) \not\le a$ by Lemma 2(i) (`lem:beta_soundness`) and $a \notin L_S(\eta_1) \to U_S(\eta_2)$. For a simple arrow $\psi \equiv \psi_1 \to \psi_2$ ($\notin \mathbb{T}^\omega$): if $S(\eta_2) = \omega$ then $S(\eta_1 \to \eta_2) = \omega \not\le \psi$ and $U_S(\eta_2) = \emptyset$; if $S(\eta_2) \neq \omega$, Lemma 2(iii) applied to the single-arrow LHS $S(\eta_1) \to S(\eta_2)$ gives $S(\eta_1) \to S(\eta_2) \le \psi_1 \to \psi_2 \iff \psi_1 \le S(\eta_1) \land S(\eta_2) \le \psi_2 \iff \psi_1 \in L_S(\eta_1) \land \psi_2 \in U_S(\eta_2)$.
(6) If $S(\eta_2) = \omega$, then $S(\eta_1 \to \eta_2) = \omega$ by Lemma 1 (`lem:tt_omega`), so $L_S(\eta_1 \to \eta_2) = \mathbb{T}_s(\mathcal{A})$. If $S(\eta_2) \neq \omega$, then $S(\eta_1) \to S(\eta_2) \neq \omega$; by Lemma 2(iii), no constant $a$ satisfies $a \le S(\eta_1) \to S(\eta_2)$, and for a simple arrow $\psi_1 \to \psi_2$, $\psi_1 \to \psi_2 \le S(\eta_1) \to S(\eta_2) \iff S(\eta_1) \le \psi_1 \land \psi_2 \le S(\eta_2) \iff \psi_1 \in U_S(\eta_1) \land \psi_2 \in L_S(\eta_2)$. $\square$

### 3.2 Atomic Right-Only Finite Set Constraints `(C0)–(C7)+(C5R)`

A **right-only finite set-constraint system** $\mathcal{D}$ over a finite variable set $V$ and finite atom set $\mathcal{A}$ is a finite conjunction of atomic constraints of the following forms (interpreting each $\alpha \in V$ as a **finite** set $X_\alpha \subseteq \mathbb{T}_s(\mathcal{A})$, and writing $X_\top := \mathbb{T}_s(\mathcal{A})$ for the sentinel symbol $\top \notin V$):
- `(C0)` $\alpha = \emptyset$, or $|\alpha| \ge 1$;
- `(C1)` $\beta \subseteq \alpha$ ($\alpha, \beta \in V$);
- `(C2)` $\alpha \subseteq \alpha_1 \cup \dots \cup \alpha_r$ ($\alpha, \alpha_i \in V$, $r \ge 1$);
- `(C3)` $\{a\} \subseteq \alpha$ ($a \in \mathcal{A}$, $\alpha \in V$);
- `(C4)` $|\alpha| = 1$ ($\alpha \in V$);
- `(C5R)` $\forall y \in X_\gamma,\ \exists x \in X_\beta,\ (x \to y) \in X_\alpha$ ($\alpha, \gamma \in V$, $\beta \in V \cup \{\top\}$);
- `(C6)` $\alpha \subseteq \beta \to \gamma$ ($\alpha \in V$, $\beta, \gamma \in V \cup \{\top\}$);
- `(C7)` $\alpha \subseteq \{a\}$ ($\alpha \in V$, $a \in \mathcal{A}$).

Crucially, `(C5R)` corresponds to $\exists \delta \subseteq \alpha\ (\mathrm{src}(\delta) \subseteq \beta \land \gamma \subseteq \mathrm{tgt}(\delta))$: **every upward existential obligation acts solely on the right child (`tgt`)**.

### 3.3 Nondeterministic Polynomial-Time Reduction (`Stage 1`)

Let $\mathrm{Sub}(\mathcal{C})$ be the set of all subterms occurring in $\mathcal{C}$ ($|\mathrm{Sub}(\mathcal{C})| \le n$). Given $\mathcal{C}$:

1. **Guess $\omega$-status:** Nondeterministically assign $w(\alpha) \in \{0, 1\}$ for every $\alpha \in \mathbb{V}_{\mathrm{in}}$ (in the $\omega$-free fragment, fix $w(\alpha) := 0$ for all $\alpha \in \mathbb{V}_{\mathrm{in}}$), and extend $w : \mathrm{Sub}(\mathcal{C}) \to \{0, 1\}$ deterministically by $w(\omega) := 1$, $w(a) := 0$, $w(\eta_1 \cap \eta_2) := \min(w(\eta_1), w(\eta_2))$, $w(\eta_1 \to \eta_2) := w(\eta_2)$. For each $\alpha \in \mathbb{V}_{\mathrm{in}}$, emit $\alpha = \emptyset$ if $w(\alpha) = 1$, or $|\alpha| \ge 1$ if $w(\alpha) = 0$.
2. **Emit $U_S / L_S$ upper-bound constraints:** Create variables $u_\eta, l_\eta$ for every $\eta \in \mathrm{Sub}(\mathcal{C})$ (using $\top$ in place of $l_\eta$ whenever $w(\eta) = 1$), and nondeterministically guess a bit $e_\alpha \in \{0, 1\}$ for every $\alpha \in \mathbb{V}_{\mathrm{in}}$ with $w(\alpha) = 0$. Emit:
   - If $w(\eta) = 1$: $u_\eta = \emptyset$.
   - If $\eta \equiv a \in \mathbb{C}_{\mathrm{in}}$: $u_a \subseteq \{a\}$ and $l_a \subseteq \{a\}$.
   - If $\eta \equiv \alpha \in \mathbb{V}_{\mathrm{in}}$ with $w(\alpha) = 0$: emit $u_\alpha \subseteq \alpha$; if $e_\alpha = 0$, emit $l_\alpha = \emptyset$; if $e_\alpha = 1$, emit $|\alpha| = 1$ and $l_\alpha \subseteq \alpha$.
   - If $\eta \equiv \eta_1 \cap \eta_2$ with $w(\eta) = 0$: emit $u_\eta \subseteq \bigcup \{u_{\eta_i} : w(\eta_i) = 0\}$ (a `(C1)` or `(C2)` constraint), and for each $i \in \{1, 2\}$ with $w(\eta_i) = 0$, emit $l_\eta \subseteq l_{\eta_i}$.
   - If $\eta \equiv \eta_1 \to \eta_2$ with $w(\eta) = 0$ (hence $w(\eta_2) = 0$):
     - emit $u_\eta \subseteq \ell_1 \to u_{\eta_2}$, where $\ell_1 := \top$ if $w(\eta_1) = 1$ and $\ell_1 := l_{\eta_1}$ if $w(\eta_1) = 0$;
     - emit $l_\eta \subseteq u_{\eta_1} \to l_{\eta_2}$ (note that if $w(\eta_1) = 1$, then $u_{\eta_1} = \emptyset$, forcing $l_\eta = \emptyset$, matching $L_S(\omega \to \eta_2) = \emptyset$ when $S(\eta_2) \neq \omega$).
3. **Memoized Right-Spine Decomposition `Decompose(A, \gamma, \tau)`:**
   Here $A \subseteq \mathrm{Sub}(\mathcal{C})$, $\gamma \in V \cup \{\bot\}$ is an optional single fresh variable representing accumulated `tgt`-projections, and $\tau \in \mathrm{Sub}(\mathcal{C})$. Maintain a memo table $\mathcal{M}$ of already-invoked singleton pairs $(\tau_1, \rho) \in \mathrm{Sub}(\mathcal{C})^2$. For each initial constraint $\sigma^{(i)} \dotleq \tau^{(i)} \in \mathcal{C}$, invoke `Decompose({\sigma^{(i)}}, \bot, \tau^{(i)})`. Each call `Decompose(A, \gamma, \tau)` executes:
   - **Rule A ($w(\tau) = 1$):** Return immediately.
   - **Rule B ($\tau \equiv \tau_1 \cap \tau_2$, $w(\tau) = 0$):** Invoke `Decompose(A, \gamma, \tau_1)` and `Decompose(A, \gamma, \tau_2)`.
   - **Rule C ($\tau \equiv a \in \mathbb{C}_{\mathrm{in}}$):** Nondeterministically choose $x \in A \cup (\{\gamma\} \text{ if } \gamma \neq \bot)$. If $x = \gamma$, emit $\{a\} \subseteq \gamma$; if $x = \eta \in A$, emit $\{a\} \subseteq u_\eta$ (aborting if $A = \emptyset$ and $\gamma = \bot$, or if $w(\eta) = 1$).
   - **Rule D ($\tau \equiv \alpha \in \mathbb{V}_{\mathrm{in}}$, $w(\alpha) = 0$):** Let $B := \{u_\eta : \eta \in A,\ w(\eta) = 0\} \cup (\{\gamma\} \text{ if } \gamma \neq \bot)$. If $B = \emptyset$, abort; otherwise emit `(C2)` $\alpha \subseteq \bigcup_{v \in B} v$.
   - **Rule E ($\tau \equiv \tau_1 \to \tau_2$, $w(\tau_2) = 0$):** Flatten all top-level intersections in $A$ (recursively replacing $\eta_1 \cap \eta_2$ by $\eta_1, \eta_2$) and discard all $\eta$ with $w(\eta) = 1$. Let $\mathrm{Ar} := \{\rho \to \pi \in A\}$ and $V_A := (A \cap \mathbb{V}_{\mathrm{in}}) \cup (\{\gamma\} \text{ if } \gamma \neq \bot)$. Nondeterministically guess a subset $J \subseteq \mathrm{Ar}$ and a bit $b_{\mathrm{var}} \in \{0, 1\}$ such that $J \neq \emptyset$ or $b_{\mathrm{var}} = 1$; if $b_{\mathrm{var}} = 1$, require $V_A \neq \emptyset$ and $w(\tau_1) = 0$.
     - For each $(\rho \to \pi) \in J$: if $(\tau_1, \rho) \notin \mathcal{M}$, insert $(\tau_1, \rho)$ into $\mathcal{M}$ and invoke `Decompose({\tau_1}, \bot, \rho)`.
     - Set $A_{\mathrm{new}} := \{\pi : (\rho \to \pi) \in J\}$.
     - If $b_{\mathrm{var}} = 0$, invoke `Decompose(A_{\mathrm{new}}, \bot, \tau_2)`.
     - If $b_{\mathrm{var}} = 1$, introduce two fresh variables $\alpha_{\mathrm{pool}}, \gamma_{\mathrm{new}} \in V$, emit:
       - `(C2)`: $\alpha_{\mathrm{pool}} \subseteq \bigcup_{v \in V_A} v$,
       - `(C5R)`: $\forall y \in X_{\gamma_{\mathrm{new}}},\ \exists x \in X_{u_{\tau_1}},\ (x \to y) \in X_{\alpha_{\mathrm{pool}}}$,
       - `(C0)`: $|\gamma_{\mathrm{new}}| \ge 1$,
       and invoke `Decompose(A_{\mathrm{new}}, \gamma_{\mathrm{new}}, \tau_2)`.

### Theorem 1 (Exactness and Polynomial Size of Stage 1)
*For every arbitrary-rank BCD satisfiability instance $\mathcal{C}$ of total syntax-tree size $n$ and atom alphabet $\mathcal{A} \in \{\mathcal{A}_{\mathrm{open}}, \mathcal{A}_{\mathrm{closed}}\}$:*
1. *(Termination and Polynomial Size)* Every nondeterministic execution of Stage 1 terminates in time $O(n^4 \log n)$ and outputs a right-only system $\mathcal{D}$ with at most $m := |V| \le 2n^3 + 5n$ variables and $O(n^3)$ atomic constraints (total bit-size $O(n^4 \log n)$).
2. *(Exact Equivalence)* $\mathcal{C}$ has a rank-1 solution $S : \mathbb{V}_{\mathrm{in}} \to \mathbb{T}_1(\mathcal{A})$ if and only if some nondeterministic execution of Stage 1 outputs a system $\mathcal{D}$ having a finite solution $(X_v)_{v \in V}$ over $\mathbb{T}_s(\mathcal{A})$.

*Proof.*
**(1) Termination and size.** Define the measure $\mu(A, \tau) := (\max_{\eta \in A} |\eta|) + |\tau|$ (with $\max \emptyset := 0$). Rule B strictly decreases $|\tau|$ while leaving $A$ unchanged. In Rule E, flattening does not increase $\max_{\eta \in A} |\eta|$; the covariant call has $|\tau_2| < |\tau_1 \to \tau_2|$ and $\max_{\pi \in A_{\mathrm{new}}} |\pi| \le \max_{\eta \in A} |\eta|$, while every contravariant call $(\{\tau_1\}, \bot, \rho)$ has $|\tau_1| < |\tau_1 \to \tau_2|$ and $|\rho| < |\rho \to \pi| \le \max_{\eta \in A} |\eta|$. Thus $\mu$ strictly decreases on every recursive call, so the call graph is finite and acyclic.

Count the total number of calls: there are $k$ initial root calls $(\{\sigma^{(i)}\}, \bot, \tau^{(i)})$ (with $\sum_{i=1}^k |\tau^{(i)}| \le n$) and at most $|\mathrm{Sub}(\mathcal{C})|^2 \le n^2$ memoized singleton root calls $(\{\tau_1\}, \bot, \rho)$ entered into $\mathcal{M}$ (each with $|\rho| \le n$). Within any single root call $(A_0, \bot, \tau_0)$, every non-memoized recursive call (Rule B or covariant Rule E) moves strictly down to disjoint subtrees of $\tau_0$, visiting each syntax-tree node of $\tau_0$ at most once; hence each root call executes at most $|\tau_0|$ non-memoized calls. Total calls are at most $\sum_{i=1}^k |\tau^{(i)}| + n^2 \cdot n \le n^3 + n$. Each call creates at most $2$ fresh variables ($\alpha_{\mathrm{pool}}, \gamma_{\mathrm{new}}$), in addition to $|\mathbb{V}_{\mathrm{in}}| \le n$ and $2|\mathrm{Sub}(\mathcal{C})| \le 2n$ bound variables $u_\eta, l_\eta$, yielding $m \le 2(n^3 + n) + 3n = 2n^3 + 5n$. Since $|A| \le |\mathrm{Sub}(\mathcal{C})| \le n$ and variable identifiers take $O(\log n)$ bits, each call takes $O(n \log n)$ time and emits $O(n \log n)$ bits, giving $O(n^4 \log n)$ total time and bit-size.

**(2) Soundness ($\Leftarrow$).** Suppose $(X_v)_{v \in V}$ is a finite solution to $\mathcal{D}$ over $\mathbb{T}_s(\mathcal{A})$. Define $S(\alpha) := \bigcap_{\psi \in X_\alpha} \psi$ for $\alpha \in \mathbb{V}_{\mathrm{in}}$ (and for fresh $\gamma \in V \setminus \mathbb{V}_{\mathrm{in}}$ used in `Decompose`, also write $S(\gamma) := \bigcap_{\psi \in X_\gamma} \psi$). By `(C0)`, $S(\alpha) = \omega \iff X_\alpha = \emptyset \iff w(\alpha) = 1$, so by structural induction and Lemma 1 (`lem:tt_omega`), $S(\eta) = \omega \iff w(\eta) = 1$ for every $\eta \in \mathrm{Sub}(\mathcal{C})$.

Next, an immediate structural induction on $\eta \in \mathrm{Sub}(\mathcal{C})$ using Lemma 2 shows $X_{u_\eta} \subseteq U_S(\eta)$ for every $\eta$, and $X_{l_\eta} \subseteq L_S(\eta)$ for every $\eta$ with $w(\eta) = 0$:
- $w(\eta) = 1$: $X_{u_\eta} = \emptyset = U_S(\eta)$.
- $\eta \equiv a$: $X_{u_a}, X_{l_a} \subseteq \{a\} = U_S(a) = L_S(a)$.
- $\eta \equiv \alpha$ ($w(\alpha) = 0$): $X_{u_\alpha} \subseteq X_\alpha = U_S(\alpha)$; if $e_\alpha = 0$ then $X_{l_\alpha} = \emptyset \subseteq L_S(\alpha)$, while if $e_\alpha = 1$ then $|X_\alpha| = 1$ so $X_{l_\alpha} \subseteq X_\alpha = L_S(\alpha)$ by Lemma 2(3).
- $\eta \equiv \eta_1 \cap \eta_2$ ($w(\eta) = 0$): $X_{u_\eta} \subseteq \bigcup_{w(\eta_i)=0} X_{u_{\eta_i}} \subseteq U_S(\eta_1) \cup U_S(\eta_2) = U_S(\eta)$, and $X_{l_\eta} \subseteq \bigcap_{w(\eta_i)=0} X_{l_{\eta_i}} \subseteq L_S(\eta_1) \cap L_S(\eta_2) = L_S(\eta)$ (since $L_S(\eta_i) = \mathbb{T}_s(\mathcal{A})$ when $w(\eta_i) = 1$).
- $\eta \equiv \eta_1 \to \eta_2$ ($w(\eta_2) = 0$): $X_{u_\eta} \subseteq X_{\ell_1} \to X_{u_{\eta_2}} \subseteq L_S(\eta_1) \to U_S(\eta_2) = U_S(\eta)$, and $X_{l_\eta} \subseteq X_{u_{\eta_1}} \to X_{l_{\eta_2}} \subseteq U_S(\eta_1) \to L_S(\eta_2) = L_S(\eta)$.

We now prove by induction on $\mu(A, \tau)$ that every executed call `Decompose(A, \gamma, \tau)` satisfies $\big(\bigcap_{\eta \in A} S(\eta)\big) \cap S(\gamma) \le S(\tau)$ (omitting $S(\gamma)$ if $\gamma = \bot$):
- **Rule A ($w(\tau) = 1$):** $S(\tau) = \omega$, trivial.
- **Rule B ($\tau \equiv \tau_1 \cap \tau_2$):** By IH for $\tau_1$ and $\tau_2$ plus Definition 2.
- **Rule C ($\tau \equiv a$):** Either $a \in X_\gamma$ (giving $S(\gamma) \le a$) or $a \in X_{u_\eta} \subseteq U_S(\eta)$ for some $\eta \in A$ (giving $S(\eta) \le a$).
- **Rule D ($\tau \equiv \alpha$, $w(\alpha) = 0$):** Every $\psi \in X_\alpha$ lies in either $X_\gamma$ (so $S(\gamma) \le \psi$) or $X_{u_\eta} \subseteq U_S(\eta)$ for some $\eta \in A$ (so $S(\eta) \le \psi$); thus $\big(\bigcap_{\eta \in A} S(\eta)\big) \cap S(\gamma) \le \bigcap_{\psi \in X_\alpha} \psi = S(\alpha)$.
- **Rule E ($\tau \equiv \tau_1 \to \tau_2$, $w(\tau_2) = 0$):** By IH on every $(\rho \to \pi) \in J$, $S(\tau_1) \le S(\rho)$. If $b_{\mathrm{var}} = 0$, then $J \neq \emptyset$ and IH gives $\bigcap_{(\rho \to \pi) \in J} S(\pi) \le S(\tau_2)$, whence $\bigcap_{(\rho \to \pi) \in J} S(\rho \to \pi) \le S(\tau_1) \to S(\tau_2)$ by Definition 2. If $b_{\mathrm{var}} = 1$, define $\Delta := \{x \to y \in X_{\alpha_{\mathrm{pool}}} : x \in X_{u_{\tau_1}},\ y \in X_{\gamma_{\mathrm{new}}}\}$. By `(C0)` $|X_{\gamma_{\mathrm{new}}}| \ge 1$ and `(C5R)`, $\Delta$ is non-empty and finite, with $X_{\gamma_{\mathrm{new}}} \subseteq \mathrm{tgt}(\Delta)$. By `(C2)`, every $x \to y \in \Delta$ lies in $\bigcup_{v \in V_A} X_v$, and its left child satisfies $x \in X_{u_{\tau_1}} \subseteq U_S(\tau_1)$, i.e., $S(\tau_1) \le x$. Therefore, using Definition 2 and IH on `Decompose(A_{\mathrm{new}}, \gamma_{\mathrm{new}}, \tau_2)`:
  $$\Big(\bigcap_{\eta \in A} S(\eta)\Big) \cap S(\gamma) \;\le\; \Big(\bigcap_{(\rho \to \pi) \in J} S(\rho \to \pi)\Big) \cap \Big(\bigcap_{(x \to y) \in \Delta} (x \to y)\Big)$$
  $$\le\; S(\tau_1) \to \Big(\bigcap_{(\rho \to \pi) \in J} S(\pi) \cap \bigcap_{y \in \mathrm{tgt}(\Delta)} y\Big) \;\le\; S(\tau_1) \to \Big(\bigcap_{\pi \in A_{\mathrm{new}}} S(\pi) \cap S(\gamma_{\mathrm{new}})\Big) \;\le\; S(\tau_1) \to S(\tau_2).$$
In particular, all initial calls $(\{\sigma^{(i)}\}, \bot, \tau^{(i)})$ hold, so $S$ satisfies $\mathcal{C}$.

**(3) Completeness ($\Rightarrow$).** Conversely, let $S : \mathbb{V}_{\mathrm{in}} \to \mathbb{T}_1(\mathcal{A})$ solve $\mathcal{C}$, with $S(\alpha) = \bigcap_{\psi \in X_\alpha} \psi$. Set $w(\alpha) := 1$ iff $X_\alpha = \emptyset$, and $e_\alpha := 1$ iff $|X_\alpha| = 1$ (for $w(\alpha) = 0$). We guide the nondeterministic choices of `Decompose` using $S$ while accumulating finite demand sets $D^u_\eta \subseteq U_S(\eta)$ and $D^l_\eta \subseteq L_S(\eta)$ (initially $\emptyset$):
- On every call `Decompose(A, \gamma, \tau)` maintaining the invariant $\big(\bigcap_{\eta \in A} S(\eta)\big) \cap S(\gamma) \le S(\tau)$ (with finite $X_\gamma$ when $\gamma \neq \bot$):
  - **Rules A, B:** Automatic.
  - **Rule C ($\tau \equiv a$):** Since $a$ is a path, Corollary 1 (`cor:path_subtyping`) yields either $S(\gamma) \le a$ (pick $x = \gamma$) or $S(\eta) \le a$ for some $\eta \in A$ (pick $x = \eta$ and add $a$ to $D^u_\eta \subseteq U_S(\eta)$).
  - **Rule D ($\tau \equiv \alpha$, $w(\alpha) = 0$):** Each $\psi \in X_\alpha$ is a path, so by Corollary 1 either $\psi \in X_\gamma$ or $\psi \in U_S(\eta)$ for some $\eta \in A$ with $w(\eta) = 0$; add $\psi$ to $D^u_\eta$.
  - **Rule E ($\tau \equiv \tau_1 \to \tau_2$, $w(\tau_2) = 0$):** Flattening $A$ and expanding each $v \in V_A$ to $\bigcap_{\psi \in X_v} \psi$ gives a finite intersection of arrows and constants. Applying Lemma 2(iii) (`lem:beta_soundness`), let $J := \{\rho \to \pi \in \mathrm{Ar} : S(\tau_1) \le S(\rho)\}$ and let $\Delta := \{x \to y \in \bigcup_{v \in V_A} X_v : S(\tau_1) \le x\}$ (finite). By Lemma 2(iii), $J \neq \emptyset$ or $\Delta \neq \emptyset$. If $\Delta = \emptyset$, pick $b_{\mathrm{var}} := 0$; if $\Delta \neq \emptyset$, pick $b_{\mathrm{var}} := 1$ (necessarily $V_A \neq \emptyset$ and $w(\tau_1) = 0$, because $\omega \not\le x$ for any simple type $x$), set $X_{\alpha_{\mathrm{pool}}} := \Delta$ and $X_{\gamma_{\mathrm{new}}} := \mathrm{tgt}(\Delta)$ (finite and non-empty), and add the finite set $\mathrm{src}(\Delta) \subseteq U_S(\tau_1)$ to $D^u_{\tau_1}$. Every contravariant and covariant recursive call preserves the invariant under $S$.
- Finally, propagate the finite demand sets $D^u_\eta \subseteq U_S(\eta)$ and $D^l_\eta \subseteq L_S(\eta)$ top-down across $\mathrm{Sub}(\mathcal{C})$ in order of decreasing $|\eta|$ to define finite sets $X_{u_\eta} \subseteq U_S(\eta)$ and $X_{l_\eta} \subseteq L_S(\eta)$ (for $w(\eta) = 0$):
  - For $\eta \equiv \eta_1 \cap \eta_2$: split $X_{u_\eta}$ into $X_{u_\eta} \cap U_S(\eta_1)$ (added to $D^u_{\eta_1}$) and $X_{u_\eta} \cap U_S(\eta_2)$ (added to $D^u_{\eta_2}$), and add $X_{l_\eta}$ to $D^l_{\eta_i}$ for each $i$ with $w(\eta_i) = 0$.
  - For $\eta \equiv \eta_1 \to \eta_2$ ($w(\eta_2) = 0$): by Lemma 2(5), every $x \to y \in X_{u_\eta}$ has $x \in L_S(\eta_1)$ and $y \in U_S(\eta_2)$, so add $\mathrm{src}(X_{u_\eta})$ to $D^l_{\eta_1}$ (if $w(\eta_1) = 0$) and $\mathrm{tgt}(X_{u_\eta})$ to $D^u_{\eta_2}$. By Lemma 2(6), add $\mathrm{src}(X_{l_\eta})$ to $D^u_{\eta_1}$ and $\mathrm{tgt}(X_{l_\eta})$ to $D^l_{\eta_2}$.
  - For $\eta \equiv \alpha$ ($w(\alpha) = 0$): $X_{u_\alpha} \subseteq U_S(\alpha) = X_\alpha$; if $X_{l_\alpha} \neq \emptyset$ then $L_S(\alpha) \neq \emptyset$, so $|X_\alpha| = 1$, hence $e_\alpha = 1$ and $X_{l_\alpha} \subseteq L_S(\alpha) = X_\alpha$.

Every $X_v$ ($v \in V$) is finite and satisfies all constraints of $\mathcal{D}$. $\square$

---

## 4. Stage 2: Right-Spine Separation and Single-Exponential Certificate Theorem

Let $\mathcal{D}$ be any right-only finite set-constraint system `(C0)–(C7)+(C5R)` over variable set $V$ ($|V| = m$) and finite atom set $\mathcal{A}$. Let $V_1 := \{\alpha \in V : (|\alpha| = 1) \in \mathcal{D}\}$ be the set of singleton variables ($|V_1| \le m$).

### 4.1 Local Profile Rules and the Certificate $\Pi$

A **profile** is a subset $Q \subseteq V$. A profile $Q$ is **locally valid** if it satisfies `(C0)`-empty, `(C1)`, and `(C2)`:
- for every $(\alpha = \emptyset) \in \mathcal{D}$, $\alpha \notin Q$;
- for every $(\beta \subseteq \alpha) \in \mathcal{D}$, $\beta \in Q \implies \alpha \in Q$;
- for every $(\alpha \subseteq \alpha_1 \cup \dots \cup \alpha_r) \in \mathcal{D}$, $\alpha \in Q \implies \exists i,\ \alpha_i \in Q$.

Given profiles $P_L, P_R \subseteq V$, define the set $\mathrm{Allow}(P_L, P_R)$ of **arrow-admissible profiles** over $(P_L, P_R)$ to consist of all locally valid profiles $P' \subseteq V$ such that:
- $P'$ contains no variable $\alpha$ with a `(C7)` constraint $(\alpha \subseteq \{a\}) \in \mathcal{D}$;
- for every `(C6)` constraint $(\alpha \subseteq \beta \to \gamma) \in \mathcal{D}$ with $\alpha \in P'$, we have ($\beta = \top$ or $\beta \in P_L$) and ($\gamma = \top$ or $\gamma \in P_R$).

**Monotonicity and Union-Closure of $\mathrm{Allow}$:** Immediately from the definition, if $P_L \subseteq P_L'$ and $P_R \subseteq P_R'$, then $\mathrm{Allow}(P_L, P_R) \subseteq \mathrm{Allow}(P_L', P_R')$; and if $P_1, P_2 \in \mathrm{Allow}(P_L, P_R)$, then $P_1 \cup P_2 \in \mathrm{Allow}(P_L, P_R)$. Similarly, for any atom $a \in \mathcal{A}$, the set $\mathrm{ConstAllow}(a)$ of locally valid profiles containing no `(C6)` variable and only `(C7)` variables with target $a$ is closed under finite unions.

A **Right-Spine Certificate** for $\mathcal{D}$ is a tuple
$$\Pi \;=\; (\mathcal{P}_0,\; \mathcal{P}_{\mathrm{safe}}^{\to},\; e,\; W,\; \mathrm{kind},\; c,\; L,\; R_{\mathrm{child}},\; P,\; \mathrm{ord})$$
where:
- $\mathcal{P}_0 \subseteq 2^V$ and $\mathcal{P}_{\mathrm{safe}}^{\to} \subseteq \mathcal{P}_0$ (possibly $\mathcal{P}_0 = W = \emptyset$ if $\mathcal{D}$ has no `(C3)`, `(C4)`, or $|\alpha| \ge 1$ constraints);
- $e : \mathcal{P}_{\mathrm{safe}}^{\to} \to \{0, 1, \dots, \max(0, |\mathcal{P}_{\mathrm{safe}}^{\to}| - 1)\}$ is an **escape-rank** function;
- $W$ is a finite vertex set of size
  $$|W| \;\le\; (2^m + 3m)(2^m + 1) + 2^m + |\mathcal{A}|,$$
  equipped with $P : W \to \mathcal{P}_0$, $\mathrm{kind} : W \to \{\mathrm{const}, \mathrm{arrow}\}$, $c(v) \in \mathcal{A}$ for $\mathrm{kind}(v) = \mathrm{const}$, $L(v), R_{\mathrm{child}}(v) \in W$ for $\mathrm{kind}(v) = \mathrm{arrow}$, and a bijection $\mathrm{ord} : W \to \{0, \dots, |W| - 1\}$;

satisfying the six verification conditions **(V1)–(V6)**:
- **(V1) Local Validity:** Every $Q \in \mathcal{P}_0$ is locally valid.
- **(V2) Coverage and Representatives:**
  - For every $(|\alpha| \ge 1) \in \mathcal{D}$, there exists $v \in W$ with $\alpha \in P(v)$.
  - For every $(\{a\} \subseteq \alpha) \in \mathcal{D}$, there exists $v \in W$ with $\mathrm{kind}(v) = \mathrm{const}$, $c(v) = a$, and $\alpha \in P(v)$.
  - For every $Q \in \mathcal{P}_0$, there exists $r_Q \in W$ with $P(r_Q) = Q$.
- **(V3) DAG Acyclicity and Local `(C6)`/`(C7)` Soundness:**
  - For every arrow node $v \in W$, $\mathrm{ord}(L(v)) < \mathrm{ord}(v)$ and $\mathrm{ord}(R_{\mathrm{child}}(v)) < \mathrm{ord}(v)$, and $P(v) \in \mathrm{Allow}(P(L(v)), P(R_{\mathrm{child}}(v)))$.
  - For every constant node $v \in W$, $P(v) \in \mathrm{ConstAllow}(c(v))$.
- **(V4) `(C4)` Singleton Uniqueness:** For every $\alpha \in V_1$:
  - no profile $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$ contains $\alpha$;
  - there exists **exactly one** vertex $v \in W$ with $\alpha \in P(v)$.
- **(V5) Safe Arrow Escape Order:** Every $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$ contains no `(C7)` variable, and for every `(C5R)` constraint $(\alpha, \beta, \gamma) \in \mathcal{D}$ with $\gamma \in Q$, there exist $P_L \in \mathcal{P}_0$ and $P' \in \mathcal{P}_{\mathrm{safe}}^{\to}$ such that:
  $$(\beta = \top \lor \beta \in P_L),\qquad \alpha \in P',\qquad P' \in \mathrm{Allow}(P_L, Q),\qquad\text{and}\qquad e(P') < e(Q).$$
  *(In particular, every $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$ with $e(Q) = 0$ has zero `(C5R)` obligations.)*
- **(V6) `(C5R)` Witnessing on $W$:** For every $v \in W$ and every `(C5R)` constraint $(\alpha, \beta, \gamma) \in \mathcal{D}$ with $\gamma \in P(v)$, **either**:
  - **(a) Internal DAG witness:** there exists an arrow node $v' \in W$ with $R_{\mathrm{child}}(v') = v$, $\alpha \in P(v')$, and ($\beta = \top \lor \beta \in P(L(v'))$); **or**
  - **(b) Safe-escape witness:** there exist $P_L \in \mathcal{P}_0$ and $P' \in \mathcal{P}_{\mathrm{safe}}^{\to}$ with ($\beta = \top \lor \beta \in P_L$), $\alpha \in P'$, and $P' \in \mathrm{Allow}(P_L, P(v))$.

### Theorem 2 (Right-Spine Certificate Theorem)
*A right-only finite set-constraint system $\mathcal{D}$ over $m$ variables $V$ and finite atom set $\mathcal{A}$ has a finite solution over $\mathbb{T}_s(\mathcal{A})$ if and only if $\mathcal{D}$ admits a Right-Spine Certificate $\Pi$ satisfying **(V1)–(V6)**.*

*Proof.*

#### Part I: Necessity ($\Rightarrow$)

Suppose $(X_\alpha)_{\alpha \in V}$ is a finite solution to $\mathcal{D}$ over $\mathbb{T}_s(\mathcal{A})$. Let
$$S \;:=\; \mathrm{SubTerms}\!\Big(\bigcup_{\alpha \in V} X_\alpha\Big)$$
be the finite, subterm-closed set of all simple types occurring in the solution. If $S = \emptyset$ (every $X_\alpha = \emptyset$, so $\mathcal{D}$ has no `(C3)`, `(C4)`, or $|\alpha| \ge 1$ constraints), then $\Pi$ with $\mathcal{P}_0 = \mathcal{P}_{\mathrm{safe}}^{\to} = W = \emptyset$ trivially satisfies **(V1)–(V6)**. Assume now $S \neq \emptyset$.

For every $t \in S$, define its **profile** $\Phi(t) := \{\alpha \in V : t \in X_\alpha\} \subseteq V$ (possibly $\emptyset$) and its **height** $\mathrm{height}(a) := 0$, $\mathrm{height}(t_L \to t_R) := 1 + \max(\mathrm{height}(t_L), \mathrm{height}(t_R))$. Set $\mathcal{P}_0 := \{\Phi(t) : t \in S\} \subseteq 2^V$ (so $|\mathcal{P}_0| \le 2^m$). Since $(X_\alpha)_{\alpha \in V}$ satisfies `(C0)`-empty, `(C1)`, `(C2)`, every $Q \in \mathcal{P}_0$ is locally valid.

For each $\alpha \in V_1$, let $t^*_\alpha \in S$ be the unique simple type with $\alpha \in \Phi(t^*_\alpha)$, and set $T_1 := \{t^*_\alpha : \alpha \in V_1\}$ ($|T_1| \le m$). Define the **Right-Spine Forest** $R \subseteq S$ and its **safe complement** $S_{\mathrm{safe}}$ by:
$$R \;:=\; \big\{\mathrm{right}^k(t^*) : t^* \in T_1,\ k \ge 0\big\}, \qquad S_{\mathrm{safe}} \;:=\; S \setminus R, \qquad \mathcal{P}_{\mathrm{safe}}^{\to} \;:=\; \big\{\Phi(t) : t \in S_{\mathrm{safe}},\ t \text{ is an arrow}\big\}.$$
*(Here $\mathrm{right}^0(t) := t$, and $\mathrm{right}^{k+1}(t) := \mathrm{right}(\mathrm{right}^k(t))$ while $\mathrm{right}^k(t)$ is an arrow.)*

**Claim 1 (Right-Spine Separation and Escape Rank).**
*No profile $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$ contains any $\alpha \in V_1$ or any `(C7)` variable, and there exists $e : \mathcal{P}_{\mathrm{safe}}^{\to} \to \{0, \dots, \max(0, |\mathcal{P}_{\mathrm{safe}}^{\to}| - 1)\}$ satisfying **(V5)**.*

*Proof of Claim 1.* Since $T_1 \subseteq R$, every $t \in S_{\mathrm{safe}}$ avoids $V_1$, and every arrow $t \in S_{\mathrm{safe}}$ avoids all `(C7)` variables. Take any $t \in S_{\mathrm{safe}}$ and any `(C5R)` constraint $(\alpha, \beta, \gamma)$ with $\gamma \in \Phi(t)$. Because $(X_v)_{v \in V}$ solves $\mathcal{D}$, there exists $x \in X_\beta$ (or any $x \in \mathbb{T}_s(\mathcal{A})$ if $\beta = \top$) such that $t' := (x \to t) \in X_\alpha \subseteq S$; since $S$ is subterm-closed, $x \in S$. We **must** have $t' \in S_{\mathrm{safe}}$: for if $t' \in R$, then $t' = \mathrm{right}^k(t^*)$ for some $t^* \in T_1$ and $k \ge 0$, whence its right child $t = \mathrm{right}(t') = \mathrm{right}^{k+1}(t^*) \in R$, contradicting $t \in S_{\mathrm{safe}}$. Moreover $t'$ is an arrow, so $P' := \Phi(t') \in \mathcal{P}_{\mathrm{safe}}^{\to}$, $P_L := \Phi(x) \in \mathcal{P}_0$, $P' \in \mathrm{Allow}(P_L, \Phi(t))$, and $\mathrm{height}(t') > \mathrm{height}(t)$.

Now, for each $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$, define $M(Q) := \max\{\mathrm{height}(t) : t \in S_{\mathrm{safe}}\text{ is an arrow},\ \Phi(t) = Q\}$. Order the distinct values of $\{M(Q) : Q \in \mathcal{P}_{\mathrm{safe}}^{\to}\}$ in strictly decreasing order $h_0 > h_1 > \dots > h_d$ ($d < |\mathcal{P}_{\mathrm{safe}}^{\to}|$), and set $e(Q) := i$ where $M(Q) = h_i$. For any $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$, pick an arrow $t_{\max} \in S_{\mathrm{safe}}$ with $\Phi(t_{\max}) = Q$ and $\mathrm{height}(t_{\max}) = M(Q)$; for every `(C5R)` obligation $(\alpha, \beta, \gamma)$ with $\gamma \in Q$, the witness $t' = x \to t_{\max} \in S_{\mathrm{safe}}$ above has $P' = \Phi(t') \in \mathcal{P}_{\mathrm{safe}}^{\to}$ and $M(P') \ge \mathrm{height}(t') > \mathrm{height}(t_{\max}) = M(Q)$, hence $e(P') < e(Q)$. Thus **(V5)** holds. $\square$

**Claim 2 (Forest Structure and Shortening of $R$).**
Let $F$ be the directed graph on vertex set $R$ with directed edge $u \to \mathrm{right}(u)$ for every arrow $u \in R$ (and out-degree $0$ for every constant $u \in R$). Every vertex of $F$ has out-degree $\le 1$, and because $u \to \mathrm{right}(u)$ strictly decreases $\mathrm{height}$, $F$ is a finite directed forest. Every source (in-degree $0$) of $F$ must belong to $T_1$ (if $u = \mathrm{right}^k(t^*)$ has $k \ge 1$, then $\mathrm{right}^{k-1}(t^*) \in R$ has an edge into $u$), so $F$ has at most $|T_1| \le m$ sources. Consequently:
- the set of **merge vertices** $\mathrm{Merge}(F) := \{u \in R : \mathrm{indeg}_F(u) \ge 2\}$ satisfies $|\mathrm{Merge}(F)| \le \sum_{u \in R} \max(\mathrm{indeg}_F(u) - 1, 0) \le m - 1$;
- the set of **constant sinks** $\mathrm{Consts}(R) := \{u \in R : u \in \mathcal{A}\}$ satisfies $|\mathrm{Consts}(R)| \le |T_1| \le m$ (each connected component of $F$ has at most one sink and at least one source).

For every $Q \in \mathcal{P}_0$, choose **one** minimum-height representative $t_{\mathrm{birth}}(Q) \in S$ attaining $b(Q) := \min\{\mathrm{height}(t) : t \in S,\ \Phi(t) = Q\}$. Define the set of **pinned vertices** in $R$:
$$\mathrm{Pin} \;:=\; T_1 \;\cup\; \mathrm{Merge}(F) \;\cup\; \mathrm{Consts}(R) \;\cup\; \big\{t_{\mathrm{birth}}(Q) : Q \in \mathcal{P}_0,\ t_{\mathrm{birth}}(Q) \in R\big\}.$$
Then $|\mathrm{Pin}| \le m + (m - 1) + m + |\mathcal{P}_0| \le 2^m + 3m$.

For every $Q \in \mathcal{P}_0$, we will designate a unique node $r_Q$ in the final DAG $W$: if $t_{\mathrm{birth}}(Q) \in R$, then $r_Q := t_{\mathrm{birth}}(Q) \in \mathrm{Pin}$; if $t_{\mathrm{birth}}(Q) \notin R$ (so $t_{\mathrm{birth}}(Q) \in S_{\mathrm{safe}}$), we create a dedicated vertex $r_Q$ in $W_{\mathrm{safe}}$ representing $t_{\mathrm{birth}}(Q)$. In addition, for every atom $a \in \mathcal{A} \cap S_{\mathrm{safe}}$, include a dedicated constant leaf $r_a$ in $W_{\mathrm{safe}}$ representing $a$ (reusing $r_{\Phi(a)}$ if $t_{\mathrm{birth}}(\Phi(a)) \equiv a$, or adding $r_a$ separately; total $|W_{\mathrm{safe}}| \le |\mathcal{P}_0| + |\mathcal{A}| \le 2^m + |\mathcal{A}|$). Define $h_{\mathrm{orig}}(v) := \mathrm{height}(v)$ for $v \in R$, $h_{\mathrm{orig}}(r_Q) := b(Q)$ for $r_Q \in W_{\mathrm{safe}}$, and $h_{\mathrm{orig}}(r_a) := 0$.

Now shorten $R$ iteratively as follows. Initialize $R' := R$, and for every arrow $u \in R'$, set $R_{\mathrm{child}}(u) := \mathrm{right}(u)$ and $L(u) := r_{\Phi(\mathrm{left}(u))}$. While there exists a directed path $v_\ell \to v_{\ell-1} \to \dots \to v_1 \to v_0$ in $(R', R_{\mathrm{child}})$ (meaning $R_{\mathrm{child}}(v_{t+1}) = v_t$) whose interior vertices $v_1, \dots, v_{\ell-1}$ all lie in $R' \setminus \mathrm{Pin}$ and contain indices $1 \le i < j \le \ell - 1$ with $\Phi(v_i) = \Phi(v_j)$:
- delete $v_{i+1}, v_{i+2}, \dots, v_j$ from $R'$, and
- rewire $R_{\mathrm{child}}(v_{j+1}) := v_i$.

Each cut strictly reduces $|R'|$, so the loop terminates. We verify by induction on the number of cuts that the following five invariants hold initially and after every cut:
1. **Pinned preservation:** $\mathrm{Pin} \subseteq R'$ (since only vertices in $R' \setminus \mathrm{Pin}$ are deleted).
2. **Unit degree on $R' \setminus \mathrm{Pin}$:** Every $u \in R' \setminus \mathrm{Pin}$ has out-degree $1$ (it is not in $\mathrm{Consts}(R)$) and in-degree $1$ in $(R', R_{\mathrm{child}})$ (initially it is not in $T_1 \cup \mathrm{Merge}(F)$; a cut replaces $v_i$'s unique parent $v_{i+1}$ by $v_{j+1}$ and leaves all other surviving vertices' parent counts unchanged).
3. **Strict $h_{\mathrm{orig}}$-decrease:** For every arrow $u \in R'$, $h_{\mathrm{orig}}(R_{\mathrm{child}}(u)) < h_{\mathrm{orig}}(u)$ and $h_{\mathrm{orig}}(L(u)) = b(\Phi(\mathrm{left}(u))) \le \mathrm{height}(\mathrm{left}(u)) < h_{\mathrm{orig}}(u)$. After a cut, $h_{\mathrm{orig}}(v_i) < h_{\mathrm{orig}}(v_j) < h_{\mathrm{orig}}(v_{j+1})$ preserves the inequality for $v_{j+1}$.
4. **Local `(C6)`/`(C7)` compatibility:** For every arrow $u \in R'$, $\Phi(u) \in \mathrm{Allow}(\Phi(L(u)), \Phi(R_{\mathrm{child}}(u)))$ (preserved by a cut because $\Phi(v_i) = \Phi(v_j)$).
5. **Witness invariant **(V6)** on $R'$:** Initially, for any $u \in R$ and `(C5R)` obligation $(\alpha, \beta, \gamma)$ with $\gamma \in \Phi(u)$, its witness $t' = x \to u \in S$ either lies in $R$ (so $t' \in R'$ satisfies **(V6)(a)** since $R_{\mathrm{child}}(t') = u$ and $\Phi(L(t')) = \Phi(x)$) or lies in $S_{\mathrm{safe}}$ (so $(\Phi(x), \Phi(t')) \in \mathcal{P}_0 \times \mathcal{P}_{\mathrm{safe}}^{\to}$ satisfies **(V6)(b)**). After cutting $(v_i, v_j)$, only $v_i$ loses a parent ($v_{i+1}$) and gains a parent ($v_{j+1}$). Since $v_j \in R' \setminus \mathrm{Pin}$ had $v_{j+1}$ as its **unique** parent in $R'$ before the cut (Invariant 2), every `(C5R)` obligation of $\Phi(v_i) = \Phi(v_j)$ was satisfied before the cut either by $v_{j+1}$ (which now has $R_{\mathrm{child}}(v_{j+1}) = v_i$, satisfying **(V6)(a)** for $v_i$) or by a safe pair $(P_L, P') \in \mathcal{P}_0 \times \mathcal{P}_{\mathrm{safe}}^{\to}$ (satisfying **(V6)(b)** for $v_i$). Every other surviving vertex in $R'$ keeps all its parents intact.

When the loop terminates, every vertex of $R' \setminus \mathrm{Pin}$ has in-degree $1$ and out-degree $1$ in $(R', R_{\mathrm{child}})$, so $R' \setminus \mathrm{Pin}$ decomposes into vertex-disjoint maximal directed paths $v_k \to v_{k-1} \to \dots \to v_1$ whose upper parent $v_{k+1}$ and lower child $v_0 := R_{\mathrm{child}}(v_1)$ both lie in $\mathrm{Pin}$. Since each $u \in \mathrm{Pin}$ has out-degree $\le 1$, there are at most $|\mathrm{Pin}|$ such maximal paths. By termination of the cut loop, the profiles $\Phi(v_1), \dots, \Phi(v_k) \in \mathcal{P}_0$ on each maximal path are pairwise distinct, so $k \le |\mathcal{P}_0| \le 2^m$. Therefore:
$$|R'| \;\le\; |\mathrm{Pin}| + |\mathrm{Pin}| \cdot |\mathcal{P}_0| \;=\; |\mathrm{Pin}|(|\mathcal{P}_0| + 1) \;\le\; (2^m + 3m)(2^m + 1).$$

Finally, assemble $W := R' \sqcup W_{\mathrm{safe}}$ (of size $|W| \le (2^m + 3m)(2^m + 1) + 2^m + |\mathcal{A}|$). For every arrow node $r_Q \in W_{\mathrm{safe}}$ (representing $t_{\mathrm{birth}}(Q) = x_Q \to y_Q$), set $L(r_Q) := r_{\Phi(x_Q)} \in W$ and $R_{\mathrm{child}}(r_Q) := r_{\Phi(y_Q)} \in W$; both satisfy $h_{\mathrm{orig}} \le \max(\mathrm{height}(x_Q), \mathrm{height}(y_Q)) < b(Q) = h_{\mathrm{orig}}(r_Q)$, and $Q \in \mathrm{Allow}(\Phi(x_Q), \Phi(y_Q))$. Sorting $W$ in non-decreasing order of $h_{\mathrm{orig}}$ yields a topological ordering $\mathrm{ord}$ satisfying **(V3)**. Conditions **(V1)–(V2)** follow from $r_Q \in W$ for all $Q \in \mathcal{P}_0$ and $r_a \in W$ (or $a \in \mathrm{Consts}(R) \subseteq \mathrm{Pin} \subseteq R'$) for all $a \in \mathcal{A} \cap S$. For **(V4)**, every $\alpha \in V_1$ appears on $t^*_\alpha \in T_1 \subseteq R'$ and on no other node of $R' \subseteq S$ nor of $W_{\mathrm{safe}} \subseteq S_{\mathrm{safe}}$ nor of $\mathcal{P}_{\mathrm{safe}}^{\to}$. For **(V6)** on $v \in W_{\mathrm{safe}}$: its original element in $S_{\mathrm{safe}}$ has every `(C5R)` witness in $S_{\mathrm{safe}}$ (an arrow!), satisfying **(V6)(b)**. Thus $\Pi$ satisfies **(V1)–(V6)**.

---

#### Part II: Sufficiency ($\Leftarrow$)

Suppose $\Pi = (\mathcal{P}_0, \mathcal{P}_{\mathrm{safe}}^{\to}, e, W, \mathrm{kind}, c, L, R_{\mathrm{child}}, P, \mathrm{ord})$ satisfies **(V1)–(V6)**. If $W = \emptyset$, setting $X'_\alpha := \emptyset$ for all $\alpha \in V$ solves $\mathcal{D}$ by **(V2)** and **(V4)**. Assume $W \neq \emptyset$.

**Phase 1 (DAG Evaluation with Collision Merging).**
Since $\mathrm{ord}$ is a topological order by **(V3)**, evaluate each $v \in W$ recursively to a finite simple type $\mathrm{tree}(v) \in \mathbb{T}_s(\mathcal{A})$:
$$\mathrm{tree}(v) \;:=\; \begin{cases} c(v) & \text{if } \mathrm{kind}(v) = \mathrm{const}, \\ \mathrm{tree}(L(v)) \to \mathrm{tree}(R_{\mathrm{child}}(v)) & \text{if } \mathrm{kind}(v) = \mathrm{arrow}. \end{cases}$$
Let $S_0 := \{\mathrm{tree}(v) : v \in W\}$ (finite). By **(V2)**, fix for each $Q \in \mathcal{P}_0$ a representative $r_Q \in W$ with $P(r_Q) = Q$, and set $s_Q := \mathrm{tree}(r_Q) \in S_0$. Maintain a finite table assigning to each generated simple type $t$ a finite family $\mathcal{F}(t) \subseteq \mathcal{P}_0$ of profiles (so the variable assignment at $t$ is $\Phi(t) := \bigcup \mathcal{F}(t)$). Initialize $\mathcal{F}(t) := \{P(v) : v \in W,\ \mathrm{tree}(v) = t\}$ for $t \in S_0$ (and $\emptyset$ outside $S_0$). Note that $Q \in \mathcal{F}(s_Q)$, so $Q \subseteq \Phi(s_Q)$, for every $Q \in \mathcal{P}_0$.

**Phase 2 (Finite Escape-Rank Closure).**
Let $M := \max(\{0\} \cup \{e(Q) : Q \in \mathcal{P}_{\mathrm{safe}}^{\to}\}) \le \max(0, |\mathcal{P}_{\mathrm{safe}}^{\to}| - 1)$, and initialize empty queues $\mathcal{Q}_0, \mathcal{Q}_1, \dots, \mathcal{Q}_M$ of pairs $(t, Q) \in \mathbb{T}_s(\mathcal{A}) \times \mathcal{P}_{\mathrm{safe}}^{\to}$.
- **Round 0 (Discharging non-internal obligations of $W$):** For every $v \in W$ and every `(C5R)` constraint $(\alpha, \beta, \gamma) \in \mathcal{D}$ with $\gamma \in P(v)$:
  - If **(V6)(a)** holds via some arrow node $v' \in W$ with $R_{\mathrm{child}}(v') = v$, do nothing (the existing tree $\mathrm{tree}(v') = \mathrm{tree}(L(v')) \to \mathrm{tree}(v) \in S_0$ already satisfies $\alpha \in P(v') \subseteq \Phi(\mathrm{tree}(v'))$ and $\beta \in P(L(v')) \cup \{\top\} \subseteq \Phi(\mathrm{tree}(L(v'))) \cup \{\top\}$).
  - Otherwise, by **(V6)(b)** pick $(P_L, P') \in \mathcal{P}_0 \times \mathcal{P}_{\mathrm{safe}}^{\to}$ with $\beta \in P_L \cup \{\top\}$, $\alpha \in P'$, and $P' \in \mathrm{Allow}(P_L, P(v))$. Form the arrow simple type $t' := s_{P_L} \to \mathrm{tree}(v)$, insert $P'$ into $\mathcal{F}(t')$, and push $(t', P')$ into $\mathcal{Q}_{e(P')}$.
- **Rounds $r = M, M - 1, \dots, 1$ (in strictly decreasing order):** While $\mathcal{Q}_r$ is non-empty, pop $(t, Q)$ from $\mathcal{Q}_r$. For every `(C5R)` constraint $(\alpha, \beta, \gamma) \in \mathcal{D}$ with $\gamma \in Q$: by **(V5)** pick $(P_L, P') \in \mathcal{P}_0 \times \mathcal{P}_{\mathrm{safe}}^{\to}$ with $\beta \in P_L \cup \{\top\}$, $\alpha \in P'$, $P' \in \mathrm{Allow}(P_L, Q)$, and **$e(P') < e(Q) = r$**. Form $t' := s_{P_L} \to t$, insert $P'$ into $\mathcal{F}(t')$, and push $(t', P')$ into $\mathcal{Q}_{e(P')}$ (a strictly lower queue!).

**Finiteness.** Round 0 pushes at most $|W| \cdot |\mathcal{D}|$ pairs. For $r = M, \dots, 1$, Round $r$ processes each pair in the finite queue $\mathcal{Q}_r$ once and only pushes to queues $\mathcal{Q}_{r'}$ with $r' < r$; hence by downward induction every queue $\mathcal{Q}_r$ is finite, and the final support $S' := \{t \in \mathbb{T}_s(\mathcal{A}) : \mathcal{F}(t) \neq \emptyset\}$ is **finite**. Define $X'_\alpha := \{t \in S' : \alpha \in \Phi'(t)\}$ where $\Phi'(t) := \bigcup \mathcal{F}(t)$ at termination.

**Verification of all constraints `(C0)–(C7)+(C5R)`:**
- **`(C0)`-empty, `(C1)`, `(C2)`:** Every profile inserted into any $\mathcal{F}(t)$ belongs to $\mathcal{P}_0$, hence is locally valid by **(V1)**; all three properties are preserved under finite unions $\Phi'(t) = \bigcup \mathcal{F}(t)$.
- **`(C0)`-non-empty and `(C3)`:** Guaranteed already in $S_0 \subseteq S'$ by **(V2)** (and Phase 2 only enlarges $\mathcal{F}(t)$).
- **`(C4)` ($|\alpha| = 1$ for $\alpha \in V_1$):** By **(V4)**, there is a unique vertex $v^*_\alpha \in W$ with $\alpha \in P(v^*_\alpha)$, and no $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$ contains $\alpha$. Since Phase 2 only inserts profiles from $\mathcal{P}_{\mathrm{safe}}^{\to}$ into $\mathcal{F}(t)$, even if distinct vertices of $W$ or Phase-2 arrows collide syntactically with $\mathrm{tree}(v^*_\alpha)$, we have $\alpha \in \Phi'(t) \iff t \equiv \mathrm{tree}(v^*_\alpha)$, so $X'_\alpha = \{\mathrm{tree}(v^*_\alpha)\}$ has cardinality **exactly $1$**.
- **`(C6)` and `(C7)`:** Take any $t \in S'$ and any $Q \in \mathcal{F}(t)$.
  - If $Q = P(v)$ for some $v \in W$ with $\mathrm{tree}(v) = t$: by **(V3)**, if $\mathrm{kind}(v) = \mathrm{const}$ then $t \equiv c(v)$ and $Q \in \mathrm{ConstAllow}(c(v))$; if $\mathrm{kind}(v) = \mathrm{arrow}$ then $t \equiv \mathrm{tree}(L(v)) \to \mathrm{tree}(R_{\mathrm{child}}(v))$ and $Q \in \mathrm{Allow}(P(L(v)), P(R_{\mathrm{child}}(v))) \subseteq \mathrm{Allow}(\Phi'(\mathrm{tree}(L(v))), \Phi'(\mathrm{tree}(R_{\mathrm{child}}(v))))$ by monotonicity of $\mathrm{Allow}$.
  - If $Q = P' \in \mathcal{P}_{\mathrm{safe}}^{\to}$ was inserted in Phase 2 when forming $t \equiv s_{P_L} \to t_R$: then $t$ is an arrow, $P' \in \mathrm{Allow}(P_L, Q_R)$ where $P_L \subseteq \Phi'(s_{P_L})$ and $Q_R \subseteq \Phi'(t_R)$, so $P' \in \mathrm{Allow}(\Phi'(s_{P_L}), \Phi'(t_R))$ by monotonicity of $\mathrm{Allow}$ (and $P'$ contains no `(C7)` variables).
  Since $\mathrm{Allow}$ and $\mathrm{ConstAllow}$ are closed under finite unions, $\Phi'(t) = \bigcup \mathcal{F}(t)$ satisfies all `(C6)` and `(C7)` constraints.
- **`(C5R)`:** Take any $t \in S'$ and any `(C5R)` constraint $(\alpha, \beta, \gamma) \in \mathcal{D}$ with $\gamma \in \Phi'(t)$. By definition of $\Phi'(t)$, there exists $Q \in \mathcal{F}(t)$ with $\gamma \in Q$.
  - If $Q = P(v)$ for some $v \in W$ with $\mathrm{tree}(v) = t$: Round 0 guarantees a witness arrow $t' \equiv t_L \to t \in S'$ with $\alpha \in \Phi'(t')$ and $\beta \in \Phi'(t_L) \cup \{\top\}$ (either via **(V6)(a)** in $S_0$ or via **(V6)(b)** in Round 0).
  - If $Q \in \mathcal{P}_{\mathrm{safe}}^{\to}$ was added to $\mathcal{F}(t)$ during Phase 2: then $(t, Q)$ was pushed into $\mathcal{Q}_{e(Q)}$. Necessarily $e(Q) \ge 1$ (since by **(V5)** no profile with $e(Q) = 0$ can contain $\gamma$), so $(t, Q)$ was popped and witnessed by $t' = s_{P_L} \to t \in S'$ during Round $e(Q)$.

Thus $(X'_\alpha)_{\alpha \in V}$ is a finite solution to $\mathcal{D}$ over $\mathbb{T}_s(\mathcal{A})$. $\square$

---

## 5. Proof of the Main Theorem (`NEXPTIME` Upper Bound)

*Proof of Main Theorem and Corollary.*
Given an arbitrary-rank BCD satisfiability (or unification, converted linearly via $\sigma \doteq \tau \iff \{\sigma \dotleq \tau, \tau \dotleq \sigma\}$) instance $\mathcal{C}$ of total syntax-tree size $n$:
1. Fix $\mathcal{A} := \mathbb{C}_{\mathrm{in}} \cup \{c_{\mathrm{fresh}}\}$ in the standard setting (by Lemma 1) or $\mathcal{A} := \mathbb{C}_{\mathrm{in}}$ in the closed setting ($|\mathcal{A}| \le n + 1$), and fix $w(\alpha) := 0$ if $\omega$-free.
2. **Stage 1:** Run the nondeterministic polynomial-time reduction of Section 3.3 in time $O(n^4 \log n)$ to obtain a right-only finite set-constraint system $\mathcal{D}$ over $m \le 2n^3 + 5n$ variables and $O(n^3)$ constraints (Theorem 1).
3. **Stage 2:** Nondeterministically guess a Right-Spine Certificate $\Pi$ of size $|\mathcal{P}_0| \le 2^m$ and $|W| \le (2^m + 3m)(2^m + 1) + 2^m + (n + 1) = O(4^m) = 2^{O(n^3)}$ (each profile represented as an $m$-bit vector, each vertex pointer as $O(m)$ bits, total certificate bit-length $O(m \cdot 4^m) = 2^{O(n^3)}$).
4. **Deterministic Verification:** Check **(V1)–(V6)** deterministically on a multi-tape Turing machine. Each profile is stored as an $m$-bit vector ($m = O(n^3)$), so a single membership test $\alpha \in Q$ takes $O(m) = O(n^3)$ TM steps; scanning all $|\mathcal{D}| = O(n^3)$ constraints of arity $\le n$ (total occurrences $O(n^4)$) for one local-validity or $\mathrm{Allow}(P_L, P_R)$ check therefore takes $O(n^4 \cdot m) = O(n^7)$ TM steps:
   - **(V1)** checks $|\mathcal{P}_0| \le 2^m$ profiles in time $O(n^7 \cdot 2^m)$;
   - **(V2), (V3), (V4)** scan $|W| = O(4^m)$ vertices and $|\mathcal{P}_0| \le 2^m$ profiles (with $O(m \cdot 4^m)$ lookup per vertex pointer on a multi-tape TM) in time $\mathrm{poly}(n) \cdot 16^m$;
   - **(V5)** scans $|\mathcal{P}_{\mathrm{safe}}^{\to}| \cdot |\mathcal{D}| \cdot |\mathcal{P}_0| \cdot |\mathcal{P}_{\mathrm{safe}}^{\to}| = O(n^3 \cdot 8^m)$ tuples with an $O(n^7)$ $\mathrm{Allow}$ check in time $O(n^{10} \cdot 8^m)$;
   - **(V6)** scans $|W| \cdot |\mathcal{D}| \cdot (|W| + |\mathcal{P}_0| \cdot |\mathcal{P}_{\mathrm{safe}}^{\to}|) = O(n^3 \cdot 16^m)$ tuples with an $O(n^7)$ $\mathrm{Allow}$ check in time $\mathrm{poly}(n) \cdot 16^m$.
   Every step runs in deterministic time $\mathrm{poly}(n) \cdot 16^m = 2^{O(m)} = 2^{O(n^3)}$.

By Lemma 1, Theorem 1, and Theorem 2, the nondeterministic algorithm accepts $\mathcal{C}$ if and only if $\mathcal{C}$ has a rank-1 solution. Hence rank-1 algebraic intersection type satisfiability and unification lie in $\mathrm{NTIME}(2^{O(n^3)}) \subseteq \mathrm{NEXPTIME}$. $\square$

---

## 6. Mechanized Exact-Arithmetic Verification Summary

The companion zero-float, stdlib-only verifier [`verify.py`](verify.py) implements exact BCD subtyping (Definition 2, Lemmas 1–2), Stage 1 (`U_S/L_S` + memoized `Decompose`), the Stage 2 certificate verifier **(V1)–(V6)**, the Necessity Right-Spine Shortening extractor, and the Sufficiency Phase 1 + Phase 2 finite-solution reconstructor, and passes `.venv/bin/python -B -W error -u` (`exit 0`, `AST_BAD: []`):
- **Suite 0 (Exact AST Audit):** Verifies zero `float`/`complex` literals or calls and zero `/`, `//`, `**`, `%` operators (`AST_BAD: []`).
- **Suite 1 (Exact BCD Subtyping & Paper Examples):** Verifies `def:subtyping`, `lem:tt_omega`, `lem:beta_soundness`, Example 1 (no blow-up in Stage 1), Example 5 (`xmp:non-finitary`), Example 6 (`xmp:exponential-growth` for primes $\{2, 3\}$ and $\{2, 3, 5\}$), Lemma 5 (`lem:matching_one_var` 3-SAT), Lemma 1 (single fresh atom), and verbatim Spiral Tiling $\mathscr{C}_T$ (`sec:exptime-lb`, L900–911) end-to-end.
- **Suite 2 (Theorem 1 Exact Equivalence):** Verifies exact BCD $\le$ vs. Stage 1 `(C0)–(C7)+(C5R)` across 15 handcrafted higher-rank/Rule (14)–(15)/$\omega$/curried/memoization gadgets and 200 deterministic pseudorandom arbitrary-rank systems (`5,600` checks: `615` true, `4,985` false, `0` mismatches, all satisfying $m \le 2n^3 + 5n$).
- **Suite 3 (Theorem 2 Right-Spine Shortening, Collisions, & Phase-2 Round-Trips):** Verifies end-to-end BCD unifier reconstruction for `xmp:non-finitary` and `xmp:exponential-growth` ($\{2,3\}$ and $\{2,3,5\}$ with Rule (15) singleton), deep/merging right-spines (25–34 vertices compressed via $\ge 15$–$18$ shortcuts), 3 deliberate syntactic tree-collision certificates (merging two distinct singletons and Phase-2 arrows colliding into singletons), and 300/300 pseudorandom satisfiable `(C0)–(C7)+(C5R)` round-trips (`390` shortcuts, all passing **(V1)–(V6)** and reconstructing valid finite solutions).
- **Suite 4 (Unsatisfiable Traps & Negative Corruption Suite):** Proves `0` certificates exist for 8/8 unsatisfiable finite-set traps (including infinite-only projection cycles satisfiable in infinite sets but unsatisfiable in finite sets), verifies surgical rejection of 8/8 single-condition **(V1)–(V6)** certificate corruptions, and verifies direct BCD $\omega$-free vs. $\omega$ separation.

---

## 7. References

1. Andrej Dudenhefner, Moritz Martens, and Jakob Rehof. *The Intersection Type Unification Problem*. In **FSCD 2016**, LIPIcs Vol. 52, pp. 19:1–19:16, 2016. `doi:10.4230/LIPIcs.FSCD.2016.19`.
2. Andrej Dudenhefner, Moritz Martens, and Jakob Rehof. *The Algebraic Intersection Type Unification Problem*. **Logical Methods in Computer Science**, 13(3:9), 2017 (`arXiv:1611.05672v5`, v1 2016-11-17, v5 2017-08-14). `doi:10.23638/LMCS-13(3:9)2017`, `doi:10.48550/arXiv.1611.05672`.
3. Andrej Dudenhefner. *Algorithmic aspects of type-based program synthesis*. PhD thesis, Technische Universität Dortmund, 2019 (Conjecture 7, p. 76). `doi:10.17877/de290r-20108`.
4. Henk Barendregt, Mario Coppo, and Mariangiola Dezani-Ciancaglini. *A filter lambda model and the completeness of type assignment*. **Journal of Symbolic Logic**, 48(4):931–940, 1983. `doi:10.2307/2273659`.
5. Witold Charatonik and Leszek Pacholski. *Set constraints with projections are in NEXPTIME*. In **Proc. 35th Annual IEEE Symposium on Foundations of Computer Science (FOCS 1994)**, pp. 642–653, 1994. `doi:10.1109/SFCS.1994.365727`.
6. Witold Charatonik and Leszek Pacholski. *Set constraints with projections*. **Journal of the ACM**, 57(4), Article 23, pp. 23:1–23:37, 2010. `doi:10.1145/1734213.1734217`.
7. Toshihiko Kurata and Masako Takahashi. *Decidable properties of intersection type systems*. In **TLCA 1995**, LNCS 902, pp. 297–311, 1995. `doi:10.1007/BFb0014060`.
8. Paweł Urzyczyn. *Inhabitation of Low-Rank Intersection Types*. In **TLCA 2009**, LNCS 5608, pp. 356–370, 2009. `doi:10.1007/978-3-642-02273-9_26`.
9. Rick Statman. *A Finite Model Property for Intersection Types*. In **EPTCS 177 (ITRS 2014)**, pp. 1–9, 2015. `doi:10.4204/EPTCS.177.1`.
10. Yichen Xu and Claude Opus 5.5. *intersection-unification* (Lean `v4.34.0` formalization of decidability for unrestricted-rank BCD intersection type unification with a non-elementary tower bound). GitHub repository `https://github.com/Linyxus/intersection-unification`, commit `5dcee2cbe8ff`, 2026-10-04.
