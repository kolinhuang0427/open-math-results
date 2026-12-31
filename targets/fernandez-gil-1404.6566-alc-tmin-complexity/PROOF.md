# Exact Complexity of Reasoning in $\mathcal{ALC} + \mathbf{T}_{\mathsf{min}}$ (`arXiv:1404.6566v1`)

- **Target:** `targets/fernandez-gil-1404.6566-alc-tmin-complexity/`
- **Primary Source:** Oliver Fernández Gil, *"On the Non-Monotonic Description Logic $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$"*, `arXiv:1404.6566v1` (*NMR 2014*), `paper.tex:879–883` (and Giordano, Gliozzi, Olivetti, and Pozzato, *AIJ* **195**, 2013).
- **Open Problem (`paper.tex:879–883`):**
  > *"As possible future work, the exact complexity for reasoning in $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ still remains open. It would be interesting to see if it is actually possible to improve the $\mathsf{NExp}^{\mathsf{NP}}(\mathsf{co\text{-}NExp}^{\mathsf{NP}})$ upper bounds."*
- **Verdict:** **SOLVED (TIGHT LOWER BOUNDS — UPPER BOUNDS CANNOT BE IMPROVED).** In $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ (single typicality operator $\mathbf{T}$, strict syntax of `paper.tex:176–198`, **no nominals**), concept satisfiability is **$\mathsf{NExp}^{\mathsf{NP}}$-complete**, and subsumption and instance checking are **$\mathsf{co\text{-}NExp}^{\mathsf{NP}}$-complete**.

---

## 1. Main Theorem

**Theorem 1.** *In the non-monotonic description logic $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ (with a single typicality operator $\mathbf{T}$, strict TBox syntax $C \sqsubseteq D$ or $\mathbf{T}(A) \sqsubseteq D$ with $C, D$ classical $\mathcal{ALC}$ concepts, and ABox assertions $C_e(a)$):*
1. *Concept satisfiability w.r.t. a knowledge base $\mathcal{K} = (\mathcal{T}, \mathcal{A})$ and $\mathcal{L}_{\mathbf{T}}$ is **$\mathsf{NExp}^{\mathsf{NP}}$-complete**;*
2. *Subsumption w.r.t. $\mathcal{K}$ and $\mathcal{L}_{\mathbf{T}}$ is **$\mathsf{co\text{-}NExp}^{\mathsf{NP}}$-complete**;*
3. *Instance checking w.r.t. $\mathcal{K}$ and $\mathcal{L}_{\mathbf{T}}$ is **$\mathsf{co\text{-}NExp}^{\mathsf{NP}}$-complete**.*

*(Upper bounds: already established in Giordano et al. AIJ 2013 and via the polynomial reduction to concept-circumscribed $\mathcal{ALC}$ in `paper.tex` Theorem 9 for $k = 1$. We prove matching lower bounds for all three problems simultaneously via a single polynomial-time reduction.)*

**Why a direct reduction succeeds where black-box circumscription reduction stalled:** Both Giordano et al. (AIJ 2013, using nominals $\mathcal{ALCO}+\mathbf{T}_{\mathsf{min}}$) and Fernández Gil (`paper.tex:786–800`, using a second typicality operator $\mathcal{ALC}+\mathbf{T}^+_{\mathsf{min}}$) attempted to reduce an *arbitrary* concept-circumscribed $\mathcal{ALC}$ KB $\mathsf{Circ}_{CP}(\mathcal{T}, \emptyset)$ into $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$, which requires keeping arbitrary domain elements inside a relativization concept $D$ despite transitivity of a single $<$. Instead, we reduce **directly** from the canonical $\mathsf{NExp}^{\mathsf{NP}}$-complete ($\Sigma_2^{\mathsf{EXP}}$-complete) $\exists\forall$-$2^n$-Grid Tiling problem and use **abnormality-signature pigeonhole lockdown**: the single preference relation $<$ assigns pairwise incomparable abnormality signatures $\mathsf{ab}_{\mathcal{I}}(g_{r,c}) \subseteq \mathcal{L}_{\mathbf{T}}$ to all $2^{2n}$ leaves of a binary tree rooted at an ABox individual $a_0$, simultaneously (i) locking the existential row-$0$ bit-vector $W \in \{0, 1\}^{2^n}$, (ii) enforcing exact grid confluence ($2^n \times 2^n$ torus/grid uniqueness without nominals or inverse roles), and (iii) forcing $\mathsf{Root}^{\mathcal{I}} = \{a_0^{\mathcal{I}}\}$ in every minimal model.

---

## 2. The $\mathsf{NExp}^{\mathsf{NP}}$-Complete Source Problem

An instance of **$\exists\forall$-$2^n$-Grid Tiling** is a tuple $\mathfrak{P} = (1^n, T, H, V, T_0, T_1, T_{\mathrm{init}}, T_{\mathrm{acc}})$ where $n \ge 1$ is in unary, $T$ is a finite set of tile types, $H, V \subseteq T \times T$, and $T_0, T_1, T_{\mathrm{init}}, T_{\mathrm{acc}} \subseteq T$.

**Question:** Does there exist a bit-vector $W : \{0, \dots, 2^n - 1\} \to \{0, 1\}$ such that there is **no** function $U : \{0, \dots, 2^n - 1\}^2 \to T$ satisfying all of:
1. $U(0, 0) \in T_{\mathrm{init}} \cap T_{W(0)}$ and $U(0, c) \in T_{W(c)}$ for all $1 \le c < 2^n$;
2. $U(2^n - 1, 0) \in T_{\mathrm{acc}}$;
3. $(U(r, c), U(r, c + 1)) \in H$ for all $0 \le r < 2^n$, $0 \le c < 2^n - 1$;
4. $(U(r, c), U(r + 1, c)) \in V$ for all $0 \le r < 2^n - 1$, $0 \le c < 2^n$?

**Lemma 2 ($\mathsf{NExp}^{\mathsf{NP}}$-completeness of $\exists\forall$-$2^n$-Grid Tiling).**
Let $L \in \mathsf{NExp}^{\mathsf{NP}}$ be decided by a nondeterministic Turing machine $M_0$ running in time $2^{q(|x|)}$ with an $\mathsf{NP}$-oracle $O$. In standard $\Sigma_2^{\mathsf{EXP}}$ normal form, $x \in L$ iff there exists an exponential string $W \in \{0, 1\}^{2^{p(|x|)}}$ encoding an accepting computation transcript of $M_0(x)$ together with guessed oracle answers and $\mathsf{NP}$-certificates for all YES-answered queries, such that a fixed single-tape NTM $N(x, W)$ running in time $< 2^n - 1$ (with $n = c \cdot p(|x|)$ polynomial in $|x|$) does **not** accept—where $N(x, W)$ accepts iff either $W$ fails the deterministic transcript/YES-certificate check or some NO-answered query has a valid $\mathsf{NP}$-certificate. Normalizing $N$ so that accepting computations sweep the head back to cell $0$ and idle in $q_{\mathrm{acc}}$ until step $2^n - 1$ (with $x$ hardcoded into $O(|x|)$ initial control states) and applying the standard Cook–Levin $2 \times 2$-window tiling encoding produces $\mathfrak{P} = (1^n, T, H, V, T_0, T_1, T_{\mathrm{init}}, T_{\mathrm{acc}})$ in polynomial time in $|x|$ such that $x \in L \iff \mathfrak{P}$ is a YES-instance. $\square$

---

## 3. Polynomial Reduction to $\mathcal{ALC} + \mathbf{T}_{\mathsf{min}}$

Given $\mathfrak{P} = (1^n, T, H, V, T_0, T_1, T_{\mathrm{init}}, T_{\mathrm{acc}})$, construct the $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ knowledge base $\mathcal{K}_{\mathfrak{P}} = (\mathcal{T}, \mathcal{A})$ and minimization set $\mathcal{L}_{\mathbf{T}}$ as follows.

### Signature and Minimization Set
- **Minimized concept names** ($|\mathcal{L}_{\mathbf{T}}| = 4n + 4$):
  $$\mathcal{L}_{\mathbf{T}} := \{\, R_0, \bar{R}_0, \dots, R_{n-1}, \bar{R}_{n-1},\; C_0, \bar{C}_0, \dots, C_{n-1}, \bar{C}_{n-1},\; W_0, W_1,\; \mathsf{Int},\; \mathsf{Fail} \,\}.$$
- **Auxiliary (non-minimized) concept names:** $D, \mathsf{Root}, \mathsf{NoGrid}, \mathsf{Row0}, \mathsf{RowMax}, \mathsf{Col0}$, level concepts $L_0, \dots, L_{2n}$, helper bits $H_0, \dots, H_{2n-1}$, and tile concepts $\{\mathsf{Tile}_t : t \in T\}$.
- **Roles:** $r$ (binary tree), $\mathsf{east}$ (horizontal grid), $\mathsf{north}$ (vertical grid).
- **ABox individuals:** $a_0$ (tree root) and $c_Z$ for each $Z \in \mathcal{L}_{\mathbf{T}}$ ($4n + 5$ individuals total).

### TBox $\mathcal{T}$ (Strict $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ Syntax)
- **(G1) Forcing atypicality inside $D$:** for every $Z \in \mathcal{L}_{\mathbf{T}}$,
  $$\mathbf{T}(Z) \sqsubseteq \neg D.$$
- **(G2) No incoming role edges into $\mathsf{Root}$:** for each $\rho \in \{r, \mathsf{east}, \mathsf{north}\}$,
  $$\top \sqsubseteq \forall \rho.\,\neg \mathsf{Root}.$$
- **(G3) Tree levels inside $D$:** $\mathsf{Root} \sqsubseteq D \sqcap L_0$; $L_k \sqsubseteq D$ ($0 \le k \le 2n$); $L_{k_1} \sqcap L_{k_2} \sqsubseteq \bot$ ($0 \le k_1 < k_2 \le 2n$).
- **(G4) Binary tree of depth $2n$ via role $r$:** for every $0 \le k < 2n$,
  $$L_k \sqsubseteq \mathsf{Int}, \qquad L_k \sqsubseteq \exists r.(L_{k+1} \sqcap H_k) \sqcap \exists r.(L_{k+1} \sqcap \neg H_k),$$
  and for every $0 \le j < k$,
  $$L_k \sqcap H_j \sqsubseteq \forall r.\, H_j, \qquad L_k \sqcap \neg H_j \sqsubseteq \forall r.\, \neg H_j.$$
- **(G5) Leaf coordinate & row-$0$ bit transfer:** for every $0 \le j < n$ (encoding row $r$ in $H_0, \dots, H_{n-1}$ and column $c$ in $H_n, \dots, H_{2n-1}$, bit $0$ = LSB),
  $$L_{2n} \sqcap H_j \sqsubseteq R_j,\quad L_{2n} \sqcap \neg H_j \sqsubseteq \bar{R}_j,\quad R_j \sqcap \bar{R}_j \sqsubseteq \bot,$$
  $$L_{2n} \sqcap H_{n+j} \sqsubseteq C_j,\quad L_{2n} \sqcap \neg H_{n+j} \sqsubseteq \bar{C}_j,\quad C_j \sqcap \bar{C}_j \sqsubseteq \bot.$$
  Define $\mathsf{Row0} \equiv L_{2n} \sqcap \bar{R}_0 \sqcap \dots \sqcap \bar{R}_{n-1}$, $\mathsf{RowMax} \equiv L_{2n} \sqcap R_0 \sqcap \dots \sqcap R_{n-1}$, $\mathsf{Col0} \equiv L_{2n} \sqcap \bar{C}_0 \sqcap \dots \sqcap \bar{C}_{n-1}$ (two GCIs each), and
  $$\mathsf{Row0} \sqsubseteq W_0 \sqcup W_1, \qquad W_0 \sqcap W_1 \sqsubseteq \bot.$$
- **(G6) Grid-activation guard:**
  $$\mathsf{Root} \sqcap \neg \mathsf{Fail} \sqsubseteq \neg \mathsf{NoGrid}, \qquad L_k \sqcap \neg \mathsf{NoGrid} \sqsubseteq \forall r.\,\neg \mathsf{NoGrid} \quad (0 \le k < 2n).$$
- **(G7) Tiling constraints** (abbreviating $\mathsf{Act} := L_{2n} \sqcap \neg \mathsf{NoGrid}$):
  - Unique tile: $\mathsf{Act} \sqsubseteq \bigsqcup_{t \in T} \mathsf{Tile}_t$ and $\mathsf{Tile}_t \sqcap \mathsf{Tile}_{t'} \sqsubseteq \bot$ ($t \neq t'$).
  - Row-$0$ / corner / top-left boundary:
    $$\mathsf{Row0} \sqcap \neg \mathsf{Col0} \sqcap \neg \mathsf{NoGrid} \sqcap W_b \sqsubseteq \bigsqcup_{t \in T_b} \mathsf{Tile}_t \quad (b \in \{0, 1\}),$$
    $$\mathsf{Row0} \sqcap \mathsf{Col0} \sqcap \neg \mathsf{NoGrid} \sqcap W_b \sqsubseteq \bigsqcup_{t \in T_{\mathrm{init}} \cap T_b} \mathsf{Tile}_t \quad (b \in \{0, 1\}),$$
    $$\mathsf{RowMax} \sqcap \mathsf{Col0} \sqcap \neg \mathsf{NoGrid} \sqsubseteq \bigsqcup_{t \in T_{\mathrm{acc}}} \mathsf{Tile}_t.$$
  - Horizontal (`east`) successor for $c < 2^n - 1$: $\mathsf{Act} \sqcap (\bar{C}_0 \sqcup \dots \sqcup \bar{C}_{n-1}) \sqsubseteq \exists \mathsf{east}.\,\mathsf{Act}$; row preservation $\mathsf{Act} \sqcap R_j \sqsubseteq \forall \mathsf{east}.\,R_j$ and $\mathsf{Act} \sqcap \bar{R}_j \sqsubseteq \forall \mathsf{east}.\,\bar{R}_j$ ($0 \le j < n$); binary column increment $c \mapsto c + 1$ ($0 \le j < n$):
    $$\mathsf{Act} \sqcap C_0 \sqcap \dots \sqcap C_{j-1} \sqcap C_j \sqsubseteq \forall \mathsf{east}.\,\bar{C}_j, \qquad \mathsf{Act} \sqcap C_0 \sqcap \dots \sqcap C_{j-1} \sqcap \bar{C}_j \sqsubseteq \forall \mathsf{east}.\,C_j,$$
    $$\mathsf{Act} \sqcap \bar{C}_i \sqcap C_j \sqsubseteq \forall \mathsf{east}.\,C_j, \qquad \mathsf{Act} \sqcap \bar{C}_i \sqcap \bar{C}_j \sqsubseteq \forall \mathsf{east}.\,\bar{C}_j \qquad (0 \le i < j < n);$$
    and compatibility $\mathsf{Act} \sqcap \mathsf{Tile}_t \sqsubseteq \forall \mathsf{east}.\,\bigl(\bigsqcup_{(t, t') \in H} \mathsf{Tile}_{t'}\bigr)$ ($t \in T$).
  - Vertical (`north`) successor for $r < 2^n - 1$: exact symmetric axioms swapping $(R, \bar{R}) \leftrightarrow (C, \bar{C})$, $\mathsf{east} \leftrightarrow \mathsf{north}$, and $H \leftrightarrow V$.

### ABox $\mathcal{A}$
$$\mathsf{Root}(a_0), \qquad D(a_0),$$
and for every $Z \in \mathcal{L}_{\mathbf{T}}$:
$$(\neg D)(c_Z), \qquad (\mathbf{T}(Z))(c_Z), \qquad (\neg Y)(c_Z) \quad (\forall Y \in \mathcal{L}_{\mathbf{T}} \setminus \{Z\}).$$

Every GCI in $\mathcal{T}$ has classical RHS and classical or $\mathbf{T}(Z)$ LHS (`paper.tex:189–191`); total size of $(\mathcal{T}, \mathcal{A}, \mathcal{L}_{\mathbf{T}})$ is $O(n^2 + |T|^2)$, polynomial in $|\mathfrak{P}|$.

---

## 4. Correctness Proof

Write $\mathsf{ab}_{\mathcal{I}}(x) := \{Z \in \mathcal{L}_{\mathbf{T}} : x \in (\neg \Box \neg Z)^{\mathcal{I}}\}$ for any interpretation $\mathcal{I}$. By (G1), in every model $\mathcal{I} \models \mathcal{K}_{\mathfrak{P}}$, for every $x \in D^{\mathcal{I}}$ and $Z \in \mathcal{L}_{\mathbf{T}}$:
$$x \in Z^{\mathcal{I}} \implies x \notin [\mathbf{T}(Z)]^{\mathcal{I}} \implies Z \in \mathsf{ab}_{\mathcal{I}}(x). \tag{$\star$}$$
Moreover, for any $r, c \in \{0, \dots, 2^n - 1\}$, abbreviate $\mathrm{bin}_R(r) := \{R_j \text{ if } r_j = 1 \text{ else } \bar{R}_j : 0 \le j < n\}$ and $\mathrm{bin}_C(c) := \{C_j \text{ if } c_j = 1 \text{ else } \bar{C}_j : 0 \le j < n\}$.

### Lemma 3 (Anchor Distinctness and Root Uniqueness in Minimal Models)
In every model $\mathcal{I} \models \mathcal{K}_{\mathfrak{P}}$, the $4n + 4$ anchors $\{c_Z^{\mathcal{I}} : Z \in \mathcal{L}_{\mathbf{T}}\}$ are pairwise distinct and disjoint from $D^{\mathcal{I}}$. In every **minimal** model $\mathcal{I}$ of $\mathcal{K}_{\mathfrak{P}}$ w.r.t. $\mathcal{L}_{\mathbf{T}}$, we have $\mathsf{Root}^{\mathcal{I}} = \{a_0^{\mathcal{I}}\}$.

*Proof.* Distinctness of $c_Z^{\mathcal{I}}$ follows immediately from $(\mathbf{T}(Z))(c_Z)$ (so $c_Z^{\mathcal{I}} \in Z^{\mathcal{I}}$) and $(\neg Z)(c_{Z'})$ for $Z' \neq Z$; disjointness from $D^{\mathcal{I}}$ follows from $(\neg D)(c_Z)$. Now suppose $\mathcal{I}$ is a minimal model and some $d^* \in \mathsf{Root}^{\mathcal{I}}$ satisfies $d^* \neq a_0^{\mathcal{I}}$. By (G3)–(G4) and $(\star)$, $d^* \in D^{\mathcal{I}} \cap \mathsf{Int}^{\mathcal{I}}$, so $\mathsf{Int} \in \mathsf{ab}_{\mathcal{I}}(d^*) \neq \emptyset$. By (G2), $d^*$ has no incoming $r$-, $\mathsf{east}$-, or $\mathsf{north}$-edges. Construct $\mathcal{J}$ on $\Delta^{\mathcal{J}} := \Delta^{\mathcal{I}}$ with $a^{\mathcal{J}} := a^{\mathcal{I}}$ for all $a \in \mathsf{N}_I$:
- For all $x \neq d^*$, keep all concept memberships identical to $\mathcal{I}$, and keep all role edges $(x, y)$ with $x \neq d^*$ (note $y \neq d^*$ automatically by (G2)!);
- For $d^*$, remove $d^*$ from every concept name (so $d^* \notin D^{\mathcal{J}}$, $d^* \notin \mathsf{Root}^{\mathcal{J}}$) and give $d^*$ no outgoing role edges;
- Define the height-2 strict partial order $<_{\mathcal{J}}$ by: $c_Z^{\mathcal{I}} <_{\mathcal{J}} x \iff (x \notin \{c_Y^{\mathcal{I}} : Y \in \mathcal{L}_{\mathbf{T}}\} \cup \{d^*\} \text{ and } Z \in \mathsf{ab}_{\mathcal{I}}(x))$.
Since $<_{\mathcal{J}}$ is bipartite of height $\le 2$, it is irreflexive, transitive, and smooth (even if $\Delta^{\mathcal{I}}$ is infinite). Because each $c_Z^{\mathcal{I}}$ belongs only to $Z$ among $\mathcal{L}_{\mathbf{T}}$, we have $\mathsf{ab}_{\mathcal{J}}(c_Y^{\mathcal{I}}) = \emptyset \subseteq \mathsf{ab}_{\mathcal{I}}(c_Y^{\mathcal{I}})$, $\mathsf{ab}_{\mathcal{J}}(x) = \mathsf{ab}_{\mathcal{I}}(x)$ for all $x \notin \{c_Y^{\mathcal{I}}\} \cup \{d^*\}$, and $\mathsf{ab}_{\mathcal{J}}(d^*) = \emptyset \subsetneq \mathsf{ab}_{\mathcal{I}}(d^*)$. Every GCI (G1)–(G7) and every ABox assertion holds in $\mathcal{J}$ (for (G1) at $x \in D^{\mathcal{J}}$, $x \in Z^{\mathcal{J}} = Z^{\mathcal{I}} \implies Z \in \mathsf{ab}_{\mathcal{I}}(x) = \mathsf{ab}_{\mathcal{J}}(x)$; at $d^* \notin D^{\mathcal{J}}$, (G1) holds trivially, (G2) holds with no outgoing edges, and (G3)–(G7) have LHS $\sqsubseteq D$). Thus $\mathcal{J} \models \mathcal{K}_{\mathfrak{P}}$ and $\mathcal{J} <_{\mathcal{L}_{\mathbf{T}}} \mathcal{I}$, contradicting minimality of $\mathcal{I}$. $\square$

### Lemma 4 (Equivalence of $\mathfrak{P}$ with All Three Reasoning Tasks)
The following four statements are equivalent:
1. $\mathfrak{P}$ is a YES-instance of $\exists\forall$-$2^n$-Grid Tiling;
2. The concept $\mathsf{Root} \sqcap \mathsf{Fail}$ is satisfiable w.r.t. $\mathcal{K}_{\mathfrak{P}}$ in $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$;
3. $\mathcal{K}_{\mathfrak{P}} \not\models^{\mathcal{L}_{\mathbf{T}}}_{\mathsf{min}} \mathsf{Root} \sqsubseteq \neg \mathsf{Fail}$;
4. $\mathcal{K}_{\mathfrak{P}} \not\models^{\mathcal{L}_{\mathbf{T}}}_{\mathsf{min}} (\neg \mathsf{Fail})(a_0)$.

*Proof.*
- **(2) $\Leftrightarrow$ (3):** Immediate from the definition of subsumption.
- **(2) $\Leftrightarrow$ (4):** Immediate from Lemma 3 ($\mathsf{Root}^{\mathcal{I}} = \{a_0^{\mathcal{I}}\}$ in every minimal model $\mathcal{I}$).
- **(1) $\Rightarrow$ (4) (YES-instance $\implies$ minimal model $\mathcal{I}_W$ with $a_0^{\mathcal{I}_W} \in \mathsf{Fail}^{\mathcal{I}_W}$):**
  Let $W : \{0, \dots, 2^n - 1\} \to \{0, 1\}$ admit no valid $2^n \times 2^n$ tiling $U$. Define a finite interpretation $\mathcal{I}_W$ on the disjoint union $\Delta^{\mathcal{I}_W} := A_{\mathrm{anc}} \sqcup V_{\mathrm{int}} \sqcup V_{\mathrm{leaf}}$, where:
  - $A_{\mathrm{anc}} := \{e_Z : Z \in \mathcal{L}_{\mathbf{T}}\}$ ($4n + 4$ anchors, $c_Z^{\mathcal{I}_W} := e_Z$), with $e_Z \in Z^{\mathcal{I}_W}$ only, $e_Z \notin D^{\mathcal{I}_W}$, no outgoing roles, no $<_{\mathcal{I}_W}$-predecessors;
  - $V_{\mathrm{int}} := \{v_\sigma : \sigma \in \{0, 1\}^{< 2n}\}$ ($2^{2n} - 1$ internal nodes, $a_0^{\mathcal{I}_W} := v_\varepsilon$), with $v_\sigma \in (D \sqcap L_{|\sigma|} \sqcap \mathsf{Int} \sqcap \mathsf{NoGrid})^{\mathcal{I}_W}$, $v_\sigma \in \mathsf{Root}^{\mathcal{I}_W} \cap \mathsf{Fail}^{\mathcal{I}_W} \iff \sigma = \varepsilon$, helper bits $H_j$ set by $\sigma$, standard binary-tree $r$-edges from $v_\sigma$ to its two children, and $<_{\mathcal{I}_W}$-predecessors $e_{\mathsf{Int}} <_{\mathcal{I}_W} v_\sigma$ (plus $e_{\mathsf{Fail}} <_{\mathcal{I}_W} v_\varepsilon$);
  - $V_{\mathrm{leaf}} := \{g_{r, c} : 0 \le r, c < 2^n\}$ ($2^{2n}$ leaves), with $g_{r, c} \in (D \sqcap L_{2n} \sqcap \mathsf{NoGrid})^{\mathcal{I}_W}$, helper bits and $(R_j/\bar{R}_j, C_j/\bar{C}_j)$ set by $(r, c)$, $\mathsf{Row0}/\mathsf{RowMax}/\mathsf{Col0}$ set accordingly, $g_{0, c} \in W_{W(c)}^{\mathcal{I}_W}$ (and $g_{r, c} \notin W_0 \cup W_1$ for $r \ge 1$), empty $\mathsf{east}/\mathsf{north}$ roles, and $<_{\mathcal{I}_W}$-predecessors $e_Z <_{\mathcal{I}_W} g_{r, c} \iff g_{r, c} \in Z^{\mathcal{I}_W}$.

  Clearly $<_{\mathcal{I}_W}$ is bipartite of height $2$ (irreflexive, transitive, smooth), $\mathcal{I}_W \models \mathcal{K}_{\mathfrak{P}}$ ((G6)–(G7) hold vacuously since $\mathsf{NoGrid}^{\mathcal{I}_W} = \Delta^{\mathcal{I}_W}$ and $v_\varepsilon \in \mathsf{Fail}^{\mathcal{I}_W}$), and $a_0^{\mathcal{I}_W} \in \mathsf{Fail}^{\mathcal{I}_W}$. Observe the exact abnormality sets in $\mathcal{I}_W$:
  - $\mathsf{ab}_{\mathcal{I}_W}(e_Z) = \emptyset$;
  - $\mathsf{ab}_{\mathcal{I}_W}(v_\varepsilon) = \{\mathsf{Int}, \mathsf{Fail}\}$, and $\mathsf{ab}_{\mathcal{I}_W}(v_\sigma) = \{\mathsf{Int}\}$ for $\sigma \neq \varepsilon$;
  - $\mathsf{ab}_{\mathcal{I}_W}(g_{0, c}) = \mathrm{bin}_R(0) \cup \mathrm{bin}_C(c) \cup \{W_{W(c)}\}$, and $\mathsf{ab}_{\mathcal{I}_W}(g_{r, c}) = \mathrm{bin}_R(r) \cup \mathrm{bin}_C(c)$ for $r \ge 1$.

  Suppose for contradiction that some model $\mathcal{J} \models \mathcal{K}_{\mathfrak{P}}$ satisfies $\mathcal{J} <_{\mathcal{L}_{\mathbf{T}}} \mathcal{I}_W$. Then $\Delta^{\mathcal{J}} = \Delta^{\mathcal{I}_W}$, $a_0^{\mathcal{J}} = v_\varepsilon$, $c_Z^{\mathcal{J}} = e_Z$, and $\mathsf{ab}_{\mathcal{J}}(x) \subseteq \mathsf{ab}_{\mathcal{I}_W}(x)$ for all $x \in \Delta^{\mathcal{I}_W}$ (strict for some $x^*$).
  - **Pigeonhole pinning of all $2^{2n}$ leaves:** Since $v_\varepsilon \in (\mathsf{Root} \sqcap D)^{\mathcal{J}} \subseteq L_0^{\mathcal{J}}$, (G3)–(G5) force, for every $(r, c) \in \{0, \dots, 2^n - 1\}^2$, an element $g'_{r, c} \in L_{2n}^{\mathcal{J}} \subseteq D^{\mathcal{J}}$ belonging to every concept in $\mathrm{bin}_R(r) \cup \mathrm{bin}_C(c)$ (and some $W_{b_c}$ when $r = 0$). By $(\star)$, $\mathrm{bin}_R(r) \cup \mathrm{bin}_C(c) \subseteq \mathsf{ab}_{\mathcal{J}}(g'_{r, c}) \subseteq \mathsf{ab}_{\mathcal{I}_W}(g'_{r, c})$. In $\Delta^{\mathcal{I}_W}$, the **unique** element whose $\mathsf{ab}_{\mathcal{I}_W}$ contains $\mathrm{bin}_R(r) \cup \mathrm{bin}_C(c)$ is $g_{r, c}$! Hence $g'_{r, c} = g_{r, c}$ for all $(r, c)$, $b_c = W(c)$ for all $c$, and $\mathsf{ab}_{\mathcal{J}}(g_{r, c}) = \mathsf{ab}_{\mathcal{I}_W}(g_{r, c})$ for every leaf $g_{r, c}$.
  - **Pigeonhole pinning of all $2^{2n} - 1$ internal nodes:** By (G3)–(G4), the levels $L_0^{\mathcal{J}}, \dots, L_{2n-1}^{\mathcal{J}} \subseteq D^{\mathcal{J}} \cap \mathsf{Int}^{\mathcal{J}}$ are pairwise disjoint, and each $L_k^{\mathcal{J}}$ contains at least $2^k$ distinct elements (differing on $H_0, \dots, H_{k-1}$). Thus at least $\sum_{k=0}^{2n-1} 2^k = 2^{2n} - 1$ distinct elements of $\Delta^{\mathcal{J}}$ satisfy $\mathsf{Int} \in \mathsf{ab}_{\mathcal{J}}(x) \subseteq \mathsf{ab}_{\mathcal{I}_W}(x)$. Since $\{x \in \Delta^{\mathcal{I}_W} : \mathsf{Int} \in \mathsf{ab}_{\mathcal{I}_W}(x)\} = V_{\mathrm{int}}$ has size **exactly** $2^{2n} - 1$, every $v \in V_{\mathrm{int}}$ satisfies $\mathsf{Int} \in \mathsf{ab}_{\mathcal{J}}(v)$.
  - **Forced grid activation and tiling:** The only remaining pair in $\mathcal{I}_W^{\Box^-}_{\mathcal{L}_{\mathbf{T}}}$ is $(v_\varepsilon, \neg \Box \neg \mathsf{Fail})$. Hence $\mathcal{J}^{\Box^-}_{\mathcal{L}_{\mathbf{T}}} \subsetneq \mathcal{I}_W^{\Box^-}_{\mathcal{L}_{\mathbf{T}}}$ forces $\mathsf{Fail} \notin \mathsf{ab}_{\mathcal{J}}(v_\varepsilon)$, which by $(\star)$ (as $v_\varepsilon \in D^{\mathcal{J}}$) forces $v_\varepsilon \notin \mathsf{Fail}^{\mathcal{J}}$. By (G6), $v_\varepsilon \in (\neg \mathsf{NoGrid})^{\mathcal{J}}$, and propagating along the $r$-tree forces $g_{r, c} \in \mathsf{Act}^{\mathcal{J}}$ for every $(r, c)$. By (G7), each $g_{r, c}$ belongs to a unique tile concept $\mathsf{Tile}_{U(r, c)}^{\mathcal{J}}$, with $U(0, 0) \in T_{\mathrm{init}} \cap T_{W(0)}$, $U(0, c) \in T_{W(c)}$ ($c \ge 1$), and $U(2^n - 1, 0) \in T_{\mathrm{acc}}$. Whenever $c < 2^n - 1$, (G7) gives an $\mathsf{east}$-successor $y \in \mathsf{Act}^{\mathcal{J}} \subseteq D^{\mathcal{J}}$ of $g_{r, c}$ satisfying $\mathrm{bin}_R(r) \cup \mathrm{bin}_C(c + 1)$ (by the carry-bit increment axioms); by $(\star)$ and uniqueness of abnormality signatures in $\mathcal{I}_W$, necessarily **$y = g_{r, c + 1}$**, so $(U(r, c), U(r, c + 1)) \in H$. Symmetrically, for $r < 2^n - 1$, the $\mathsf{north}$-successor of $g_{r, c}$ is forced to be $g_{r + 1, c}$, so $(U(r, c), U(r + 1, c)) \in V$. Thus $U$ is a valid $2^n \times 2^n$ tiling extending $W$, contradicting the choice of $W$. Therefore $\mathcal{I}_W$ is a minimal model of $\mathcal{K}_{\mathfrak{P}}$ with $a_0^{\mathcal{I}_W} \in \mathsf{Fail}^{\mathcal{I}_W}$.

- **(4) $\Rightarrow$ (1) (NO-instance $\implies$ no minimal model $\mathcal{I}$ has $a_0^{\mathcal{I}} \in \mathsf{Fail}^{\mathcal{I}}$):**
  Suppose $\mathfrak{P}$ is a NO-instance, and suppose for contradiction that $\mathcal{I}$ is a minimal model of $\mathcal{K}_{\mathfrak{P}}$ (with finite or infinite domain $\Delta^{\mathcal{I}}$) satisfying $a_0^{\mathcal{I}} \in \mathsf{Fail}^{\mathcal{I}}$. Since $a_0^{\mathcal{I}} \in (\mathsf{Root} \sqcap D)^{\mathcal{I}} \subseteq L_0^{\mathcal{I}}$, (G3)–(G5) allow us to select inside $D^{\mathcal{I}}$ one concrete $2n$-depth binary tree:
  - pairwise distinct internal nodes $V_{\mathrm{int}} = \{v_\sigma \in L_{|\sigma|}^{\mathcal{I}} : \sigma \in \{0, 1\}^{< 2n}\}$ with $v_\varepsilon = a_0^{\mathcal{I}}$;
  - pairwise distinct leaves $V_{\mathrm{leaf}} = \{g_{r, c} \in L_{2n}^{\mathcal{I}} : 0 \le r, c < 2^n\}$ with $g_{r, c}$ satisfying $\mathrm{bin}_R(r) \cup \mathrm{bin}_C(c)$ and $g_{0, c} \in W_{W(c)}^{\mathcal{I}}$ for a well-defined bit $W(c) \in \{0, 1\}$.
  By (G3) and Lemma 3, $A_{\mathrm{anc}} := \{c_Z^{\mathcal{I}} : Z \in \mathcal{L}_{\mathbf{T}}\}$, $V_{\mathrm{int}}$, and $V_{\mathrm{leaf}}$ are pairwise disjoint finite subsets of $\Delta^{\mathcal{I}}$. By $(\star)$, $\mathsf{Int} \in \mathsf{ab}_{\mathcal{I}}(v_\sigma)$ for all $\sigma$, $\mathsf{Fail} \in \mathsf{ab}_{\mathcal{I}}(a_0^{\mathcal{I}})$, $\mathrm{bin}_R(r) \cup \mathrm{bin}_C(c) \subseteq \mathsf{ab}_{\mathcal{I}}(g_{r, c})$, and $W_{W(c)} \in \mathsf{ab}_{\mathcal{I}}(g_{0, c})$.

  Since $\mathfrak{P}$ is a NO-instance, there exists a valid $2^n \times 2^n$ tiling $U$ for $W$. Construct $\mathcal{J}$ on $\Delta^{\mathcal{J}} := \Delta^{\mathcal{I}}$ with $a^{\mathcal{J}} := a^{\mathcal{I}}$ for all $a \in \mathsf{N}_I$:
  - On $A_{\mathrm{anc}} \sqcup V_{\mathrm{int}} \sqcup V_{\mathrm{leaf}}$, set concepts, $r$-tree edges, $\mathsf{east}/\mathsf{north}$ grid edges, tile concepts $\mathsf{Tile}_{U(r,c)}$, and height-2 order $<_{\mathcal{J}}$ from $A_{\mathrm{anc}}$ exactly as in $\mathcal{I}_W$, **except** set $\mathsf{Fail}^{\mathcal{J}} := \{c_{\mathsf{Fail}}^{\mathcal{I}}\}$ (removing $a_0^{\mathcal{I}}$ from $\mathsf{Fail}$ and removing $(c_{\mathsf{Fail}}^{\mathcal{I}}, a_0^{\mathcal{I}})$ from $<_{\mathcal{J}}$) and set $\mathsf{NoGrid}^{\mathcal{J}} := \emptyset$;
  - On all remaining elements $x \in \Delta^{\mathcal{I}} \setminus (A_{\mathrm{anc}} \sqcup V_{\mathrm{int}} \sqcup V_{\mathrm{leaf}})$ (even if infinitely many), set $x$ outside every concept name, with no outgoing role edges and no $<_{\mathcal{J}}$-predecessors.

  Then $<_{\mathcal{J}}$ is bipartite of height $2$ (irreflexive, transitive, smooth), $\mathcal{J} \models \mathcal{K}_{\mathfrak{P}}$ (every tiling constraint (G7) is satisfied by $U$, and every extra element $x \notin D^{\mathcal{J}}$ satisfies (G1)–(G7) vacuously), $\mathsf{ab}_{\mathcal{J}}(y) \subseteq \mathsf{ab}_{\mathcal{I}}(y)$ for every $y \in \Delta^{\mathcal{I}}$, and $(a_0^{\mathcal{I}}, \neg \Box \neg \mathsf{Fail}) \in \mathcal{I}^{\Box^-}_{\mathcal{L}_{\mathbf{T}}} \setminus \mathcal{J}^{\Box^-}_{\mathcal{L}_{\mathbf{T}}}$. Thus $\mathcal{J} <_{\mathcal{L}_{\mathbf{T}}} \mathcal{I}$, contradicting minimality of $\mathcal{I}$. $\square$

Combining Lemma 2, Lemma 4, and the known $\mathsf{NExp}^{\mathsf{NP}}$ / $\mathsf{co\text{-}NExp}^{\mathsf{NP}}$ upper bounds proves Theorem 1. $\blacksquare$

---

## 5. Executable Verification Receipt

[`verify.py`](verify.py) (zero-float, division-free, pure Python stdlib, self-auditing AST) implements an exact strict-syntax checker and $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ model checker, builds the full reduction $(\mathcal{T}, \mathcal{A}, \mathcal{L}_{\mathbf{T}})$ for concrete YES and NO instances at $n = 1$ ($2 \times 2$ grids) and $n = 2$ ($4 \times 4$ grids, 43-element models, nontrivial $T_{\mathrm{acc}}$ and $H$), verifies binary-increment GCIs for $n = 1..4$, verifies exhaustive pigeonhole minimality on YES witnesses, verifies explicit strictly preferred models $\mathcal{J} <_{\mathcal{L}_{\mathbf{T}}} \mathcal{I}$ on all NO witnesses (including all $16$ bit-vectors at $n = 2$), and verifies Lemma 3's elimination of adversarial unnamed $\mathsf{Root} \sqcap \mathsf{Fail}$ elements and duplicate leaves:

```text
$ .venv/bin/python -B -W error -u targets/fernandez-gil-1404.6566-alc-tmin-complexity/verify.py
PASS inc_checks=26 n1_kb=(62gci,74abox) n2_kb=(113gci,158abox,dom=43) yes_no_4x4=OK adv_root_elim=OK strict_syntax=OK ast=clean
```
Exit code: **`0`**.
