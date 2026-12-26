# Superpolynomial Separations of `#DPLL-Cache` from `RC-Cache+`, `AND/OR-Cache+`, and `DDP`

**Paper:** Fahiem Bacchus, Shannon Dalmao, and Toniann Pitassi, *Solving #SAT and Bayesian Inference with Backtracking Search*, *Journal of Artificial Intelligence Research* **34** (2009), 391–442, `doi:10.1613/jair.2648` (§4, p. 416 / PDF p. 26).

**Outcome:** **YES (Conjecture Proved — Superpolynomial Separations for All Three Algorithms).** Neither `RC-Cache+`, nor `AND/OR-Cache+`, nor `DDP` can polynomially simulate `#DPLL-Cache`. In fact, on an explicit bounded-width 3-CNF family $\Psi_k$ with $N = \Theta(k^2)$ variables and $\Theta(k^2)$ clauses:
- $\mathrm{Time}[\#\text{DPLL-Cache}](\Psi_k) = \mathrm{poly}(N)$,
- $\mathrm{Time}[\text{RC-Cache+}](\Psi_k) \ge 2^{\Omega(\sqrt{N})}$ (with dynamic cut ordering, unit propagation, and empty-clause pruning),
- $\mathrm{Time}[\text{AND/OR-Cache+}](\Psi_k) \ge 2^{\Omega(\sqrt{N})}$ (even with dynamic chain ordering and unit propagation), and
- $\mathrm{Time}[\text{DDP}](\Psi_k) \ge N^{\Omega(\log N)}$ (both with and without unit propagation).

*(Remark: As a corollary, this also recovers and strengthens Theorem 6 of the paper for `RC-Space`, `RC-Cache`, `AND/OR-Space`, `AND/OR-Cache`, and `VE` — improving `#DPLL-Cache`'s upper bound from quasipolynomial $n^{O(\log n)}$ to polynomial $\mathrm{poly}(N)$.)*

---

## 1. Definitions (Matching §2.4 and §4 of the Paper)

Following Definition 8 (p. 416), a nondeterministic #SAT algorithm $A$ *polynomially simulates* $B$ if there is a fixed polynomial $p$ such that $\mathrm{Time}[A](f) \le p(\mathrm{Time}[B](f))$ for every CNF formula $f$. Here `Time[A](f)` is the minimum runtime of $A$ on $f$ over all valid choices of its nondeterministic input (for `#DPLL-Cache`, the dynamic branching tree; for `RC-Cache+`, the branch decomposition $T$ over clauses of $f$ and the dynamic ordering within each cut set $\vec{x} = \mathrm{label}(\mathrm{left}(r)) \cap \mathrm{label}(\mathrm{right}(r))$; for `AND/OR-Cache+`, the pseudo tree $T$ of the primal graph of $f$ and the dynamic ordering within each chain; for `DDP`, the dynamic branching tree with disjoint-component recursion and no caching).

We assume throughout that `RC-Cache+`, `AND/OR-Cache+`, and `DDP` may perform unit propagation and empty-clause detection (with `RC-Cache+` using Algorithm 2's static `label` sets, p. 401; in Cases 2–3 of Theorem A it may also delete clauses satisfied by $z = b$ before forming the cut).

Note on `#DPLL-Cache` (Algorithm 8, p. 411): `#DPLL-Cache` computes the exact satisfying probability (or model count with factor $2$ per isolated variable) of a set of variable-disjoint components $\Phi$, caching solved components by their remaining clause set. Unit propagation is realized inside Algorithm 8 by choosing any variable appearing in a unit clause (p. 408).

---

## 2. The Switch-Grid Formula $\Phi_k$ (Separating `#DPLL-Cache` from `RC-Cache+` and `AND/OR-Cache+`)

For an integer $k \ge 35$, set $m := k - 1 \ge 34$. Define $\Phi_k$ over the variable set
$$V(\Phi_k) := \{z\} \;\sqcup\; X \;\sqcup\; A \;\sqcup\; P,$$
where
- $X := \{x_{i,j} : 1 \le i, j \le k\}$ ($k^2$ variables),
- $A := \{a_{i,j} : 1 \le i, j \le m\}$ ($m^2$ variables),
- $P := \{p_{i,j} : 1 \le i, j \le m\}$ ($m^2$ variables),

giving $n_1 := |V(\Phi_k)| = 1 + k^2 + 2(k-1)^2 = \Theta(k^2)$ variables.

The clauses of $\Phi_k$ are grouped into three families indexed by $(i, j) \in [m] \times [m]$:
1. **$z$-free parity constraints $c^0_{i,j}$** (4 clauses encoding $p_{i,j} = x_{i,j} \oplus a_{i,j}$):
   $$(x_{i,j} \vee a_{i,j} \vee \neg p_{i,j}),\quad (x_{i,j} \vee \neg a_{i,j} \vee p_{i,j}),\quad (\neg x_{i,j} \vee a_{i,j} \vee p_{i,j}),\quad (\neg x_{i,j} \vee \neg a_{i,j} \vee \neg p_{i,j}).$$
2. **Row bindings $R_{i,j}$** (2 clauses encoding $z = 0 \implies a_{i,j} = x_{i,j+1}$):
   $$(z \vee a_{i,j} \vee \neg x_{i,j+1}),\quad (z \vee \neg a_{i,j} \vee x_{i,j+1}).$$
3. **Column bindings $D_{i,j}$** (2 clauses encoding $z = 1 \implies a_{i,j} = x_{i+1,j}$):
   $$(\neg z \vee a_{i,j} \vee \neg x_{i+1,j}),\quad (\neg z \vee \neg a_{i,j} \vee x_{i+1,j}).$$

Thus $\Phi_k$ is a 3-CNF formula with exactly $8m^2 = 8(k-1)^2$ clauses.

### Lemma 1 (Exact Solutions of $\Phi_k$)
$\Phi_k$ has exactly $2^{k^2 + 1}$ satisfying assignments:
- For $z = 0$: every assignment to $X \in \{0, 1\}^{k^2}$ extends uniquely to a satisfying assignment of $\Phi_k|_{z=0}$ via $a_{i,j} = x_{i,j+1}$ and $p_{i,j} = x_{i,j} \oplus x_{i,j+1}$ for all $(i, j) \in [m]^2$.
- For $z = 1$: every assignment to $X \in \{0, 1\}^{k^2}$ extends uniquely to a satisfying assignment of $\Phi_k|_{z=1}$ via $a_{i,j} = x_{i+1,j}$ and $p_{i,j} = x_{i,j} \oplus x_{i+1,j}$ for all $(i, j) \in [m]^2$.

**Proof.** Setting $z = 0$ satisfies all $D_{i,j}$ clauses and reduces $R_{i,j}$ to $a_{i,j} \leftrightarrow x_{i,j+1}$. Together with $c^0_{i,j}$ ($p_{i,j} \leftrightarrow x_{i,j} \oplus a_{i,j}$), the values of all $a_{i,j}$ and $p_{i,j}$ are uniquely determined as functions of $X$, and every choice of $X$ satisfies every clause. The $z = 1$ case is identical with rows and columns swapped. $\square$

### Lemma 2 (`#DPLL-Cache` Solves $\Phi_k$ in Polynomial Time)
There exists an execution of `#DPLL-Cache` on $\Phi_k$ making $O(k^2)$ recursive calls and running in time $\mathrm{poly}(k)$.

**Proof.** At the root, branch on $z$.
- On the $z = 0$ branch, all $D_{i,j}$ clauses are satisfied and removed, and the remaining clauses decompose via $\mathrm{ToComponents}$ into $m = k - 1$ pairwise variable-disjoint row components $\psi_1, \dots, \psi_m$, where
  $$\psi_i = \bigwedge_{j=1}^{m} \Big[(a_{i,j} \leftrightarrow x_{i,j+1}) \;\wedge\; (p_{i,j} \leftrightarrow x_{i,j} \oplus a_{i,j})\Big].$$
  (The variables $x_{k,1}, \dots, x_{k,k}$ do not appear in any remaining clause; in Algorithm 8's probability representation they contribute factor $1$ automatically.)
  Process each component $\psi_i$ sequentially (first solve $\psi_1$ completely, then retrieve it from the cache on remaining calls, etc.). To solve $\psi_i$ inductively for $j = 1, \dots, m$, let $\psi_{i, \ge j}$ denote the suffix of $\psi_i$ over indices $j, \dots, m$. Given $\psi_{i, \ge j}|_{x_{i,j} = b}$ ($b \in \{0, 1\}$):
  1. Branch on $a_{i,j}$.
  2. For each value $d \in \{0, 1\}$ of $a_{i,j}$, the clauses on $p_{i,j}$ reduce to the unit clause $(p_{i,j})$ or $(\neg p_{i,j})$, and the clauses on $x_{i,j+1}$ reduce to $(x_{i,j+1})$ or $(\neg x_{i,j+1})$. Branch on $p_{i,j}$ (one branch immediately yields the empty clause `{()}` and returns $0$) and then on $x_{i,j+1}$ (one branch yields `{()}` and returns $0$; the surviving branch sets $x_{i,j+1} = d$ and leaves $\psi_{i, \ge j+1}|_{x_{i,j+1} = d}$).
  3. Notice that $\psi_{i, \ge j+1}|_{x_{i,j+1} = d}$ depends **only** on $(i, j+1, d)$ and **not** on $b = x_{i,j}$. Thus the first time $(i, j+1, d)$ is reached (under $b = 0$) it is solved and cached; the second time (under $b = 1$) it is an immediate cache hit!
  Hence each $\psi_{i, \ge j}|_{x_{i,j} = b}$ generates $O(1)$ recursive calls outside cache hits, giving $O(m)$ calls per component $\psi_i$ and $O(m^2) = O(k^2)$ calls total on the $z = 0$ branch.
- On the $z = 1$ branch, all $R_{i,j}$ clauses vanish and the formula decomposes symmetrically into $m$ column components, solved in $O(m^2) = O(k^2)$ calls.

Each call performs linear work in the component size ($O(k)$), so total runtime is $O(k^3) = \mathrm{poly}(n_1)$. $\square$

*(Remark: Even the component-free branching order in $\psi_i$ puts $x_{i,j}, a_{i,j}, p_{i,j}$ in constant-size blocks; notice also that each $\psi_i$ has branchwidth $2$, so Theorem 2 gives the same $\mathrm{poly}(k)$ bound.)*

---

## 3. Exponential Lower Bound for `RC-Cache+` on $\Phi_k$

### Lemma 3 (Three-Colored Grid Boundary Lemma)
Let $m \ge 34$, and partition the grid $[m] \times [m]$ into three disjoint sets $L_0, R_0, M$ such that $|L_0| + |M| \in [m^2/4,\, m^2/2]$ and $|R_0| \ge m^2/2$. Let $E_H$ be the set of horizontal edges $\{(i, j), (i, j+1)\}$ with one endpoint in $L_0$ and the other in $R_0$, and let $E_V$ be the set of vertical edges $\{(i, j), (i+1, j)\}$ with one endpoint in $L_0$ and the other in $R_0$. Then
$$\max(|M|,\, |E_H|,\, |E_V|) \ge \frac{m}{32}.$$

**Proof.** If $|M| \ge m/32$, we are done. Assume $|M| < m/32$. Since $m \ge 34$, we have $|L_0| \ge m^2/4 - m/32 > m^2/8$ and $|R_0| \ge m^2/2 > m^2/8$.

Call a row (or column) *clean* if it contains no element of $M$. There are at most $|M|$ non-clean rows and at most $|M|$ non-clean columns, hence at least $m - |M|$ clean rows and at least $m - |M|$ clean columns. Call a clean row/column:
- *pure-$L_0$* if it contains only elements of $L_0$,
- *pure-$R_0$* if it contains only elements of $R_0$,
- *mixed* if it contains at least one element of $L_0$ and at least one element of $R_0$.

Note that every mixed clean row contains at least one edge of $E_H$ (since adjacent cells along the row cannot jump from $L_0$ to $R_0$ without a direct $(L_0, R_0)$ transition, as the row has no $M$ cell), and distinct mixed clean rows contribute disjoint edges to $E_H$. Symmetrically, distinct mixed clean columns contribute disjoint edges to $E_V$. Let $r_L, r_R, r_{\mathrm{mix}}$ be the numbers of pure-$L_0$, pure-$R_0$, and mixed clean rows, and $c_L, c_R, c_{\mathrm{mix}}$ those for clean columns.

- **Case 1:** $r_L \ge 1$ and $r_R \ge 1$. Every clean column meets a pure-$L_0$ row (in $L_0$) and a pure-$R_0$ row (in $R_0$), hence is mixed. Thus $|E_V| \ge c_{\mathrm{mix}} \ge m - |M| > 31m/32 \ge m/32$.
- **Case 2:** $c_L \ge 1$ and $c_R \ge 1$. Symmetrically, $|E_H| \ge r_{\mathrm{mix}} \ge m - |M| > m/32$.
- **Case 3:** $(r_L = 0 \vee r_R = 0)$ and $(c_L = 0 \vee c_R = 0)$.
  - If $r_L = 0$ and $c_L = 0$: every element of $L_0$ lying in both a clean row and a clean column lies at the intersection of a mixed clean row and a mixed clean column. The remaining elements of $L_0$ lie in the at most $|M|$ non-clean rows or at most $|M|$ non-clean columns, so
    $$\frac{m^2}{8} < |L_0| \le 2|M|m + r_{\mathrm{mix}} c_{\mathrm{mix}} < \frac{m^2}{16} + r_{\mathrm{mix}} c_{\mathrm{mix}},$$
    whence $r_{\mathrm{mix}} c_{\mathrm{mix}} > m^2/16$, so $\max(|E_H|, |E_V|) \ge \max(r_{\mathrm{mix}}, c_{\mathrm{mix}}) > m/4 > m/32$.
  - If $r_R = 0$ and $c_R = 0$: the identical bound applied to $|R_0| > m^2/8$ yields $\max(|E_H|, |E_V|) > m/4 > m/32$.
  - If $r_L = 0$ and $c_R = 0$: every element of $L_0$ in a clean row lies in a mixed clean row, so $m^2/8 < |L_0| \le |M|m + r_{\mathrm{mix}} m < m^2/32 + r_{\mathrm{mix}} m$, whence $|E_H| \ge r_{\mathrm{mix}} > 3m/32 > m/32$.
  - If $r_R = 0$ and $c_L = 0$: symmetrically, $|E_V| \ge c_{\mathrm{mix}} > 3m/32 > m/32$. $\square$

### Theorem A (`RC-Cache+` Lower Bound on $\Phi_k$)
For every $k \ge 35$ ($m = k - 1 \ge 34$),
$$\mathrm{Time}[\text{RC-Cache+}](\Phi_k) \ge 2^{\lceil m/32 \rceil}.$$

**Proof.** Fix any binary branch decomposition $T$ whose leaves are the clauses of $\Phi_k$, and any execution of `RC-Cache+` on $(T, \Phi_k)$. For any node $u$ of $T$, let $\mathcal{L}(u)$ be the set of clauses at leaves in the subtree rooted at $u$, and let $\mathcal{R}(u)$ be the complement set of clauses outside $u$. Define the cell count
$$w(u) := \big|\{(i, j) \in [m]^2 : c^0_{i,j} \cap \mathcal{L}(u) \neq \emptyset\}\big|.$$
At the root, $w(\mathrm{root}) = m^2$; at every leaf, $w(\ell) \le 1$. Walk down from the root to a child $u^*$ maximizing $w$, stopping at the first node $u$ with $w(u) \le m^2/2$. Its parent $q$ satisfies $w(q) > m^2/2$, and since $q$ has two children with $w(u_1) + w(u_2) \ge w(q) > m^2/2$, the heavier child $u$ satisfies
$$\frac{m^2}{4} < w(u) \le \frac{m^2}{2}.$$
Set $L := \mathcal{L}(u)$ and $R := \mathcal{R}(u)$, and let $S_u := \mathrm{label}(u) = \mathrm{Vars}(L) \cap \mathrm{Vars}(R)$ be the exact set of variables occurring in both $L$ and $R$ (Definition 2, p. 396).

Define the active cuts on $z = 0$ and $z = 1$:
- $S_u^{(0)}$: variables occurring in at least one clause of $L \cap (c^0 \cup R_{\mathrm{bind}})$ and at least one clause of $R \cap (c^0 \cup R_{\mathrm{bind}})$;
- $S_u^{(1)}$: variables occurring in at least one clause of $L \cap (c^0 \cup D_{\mathrm{bind}})$ and at least one clause of $R \cap (c^0 \cup D_{\mathrm{bind}})$.
Here $R_{\mathrm{bind}} = \bigcup_{i,j} R_{i,j}$ and $D_{\mathrm{bind}} = \bigcup_{i,j} D_{i,j}$. Clearly $S_u^{(0)} \subseteq S_u$ and $S_u^{(1)} \subseteq S_u$ (and every variable in $S_u^{(b)}$ remains active in both $L$ and $R$ even if all clauses satisfied by $z = b$ are deleted!).

Partition $[m]^2$ into:
- $L_0 := \{(i, j) : c^0_{i,j} \subseteq L\}$,
- $R_0 := \{(i, j) : c^0_{i,j} \subseteq R\}$,
- $M := \{(i, j) : c^0_{i,j} \cap L \neq \emptyset \text{ and } c^0_{i,j} \cap R \neq \emptyset\}$.

Then $|L_0| + |M| = w(u) \in [m^2/4, m^2/2]$ and $|R_0| = m^2 - w(u) \ge m^2/2$. By Lemma 3, $\max(|M|, |E_H|, |E_V|) \ge \lceil m/32 \rceil$. We construct a family $\mathcal{A}$ of at least $2^{\lceil m/32 \rceil}$ full satisfying assignments of $\Phi_k$ (all agreeing on $z = b$ for a single $b \in \{0, 1\}$) that induce **pairwise distinct** assignments to $S_u^{(b)}$:

- **Case 1 ($|M| \ge \lceil m/32 \rceil$):** Fix $b = 0$. For every $(i, j) \in M$, the private variable $p_{i,j}$ occurs in all four clauses of $c^0_{i,j}$, so $p_{i,j} \in S_u^{(0)}$. For each choice of $\beta \in \{0, 1\}^M$, define a full assignment $\hat{\alpha}_\beta$ with $z = 0$ by setting, in each row $i \in [m]$: $x_{i,1} = 0$, and for $j = 1, \dots, m$:
  $$x_{i,j+1} := x_{i,j} \oplus p_{i,j}^*,\qquad a_{i,j} := x_{i,j+1},\qquad p_{i,j} := p_{i,j}^*,$$
  where $p_{i,j}^* = \beta(i, j)$ if $(i, j) \in M$ and $0$ otherwise, and $x_{k,j} := 0$ for all $j \in [k]$ (row $k$ variables do not appear in $c^0$ or $R_{\mathrm{bind}}$). By Lemma 1, each $\hat{\alpha}_\beta$ is a full satisfying assignment of $\Phi_k$, and distinct $\beta \neq \beta'$ disagree on some $p_{i,j} \in S_u^{(0)}$. Thus $|\mathcal{A}| = 2^{|M|} \ge 2^{\lceil m/32 \rceil}$.

- **Case 2 ($|E_H| \ge \lceil m/32 \rceil$):** Fix $b = 0$. For each horizontal edge $e = \{(i, j), (i, j+1)\} \in E_H$, one of $c^0_{i,j}, c^0_{i,j+1}$ lies wholly in $L$ and the other wholly in $R$. Examine the two clauses of $R_{i,j}$ (both containing $a_{i,j}$ and $x_{i,j+1}$):
  - If $R_{i,j}$ intersects the side of $c^0_{i,j+1}$, then $a_{i,j} \in S_u^{(0)}$ (shared with $c^0_{i,j}$ on the opposite side).
  - Otherwise $R_{i,j}$ lies wholly on the side of $c^0_{i,j}$, so $x_{i,j+1} \in S_u^{(0)}$ (shared with $c^0_{i,j+1}$ on the opposite side).
  Thus each edge $e = \{(i, j), (i, j+1)\} \in E_H$ yields a variable $v_e \in \{a_{i,j}, x_{i,j+1}\} \cap S_u^{(0)}$. By Lemma 1, every assignment to $X \in \{0, 1\}^{k^2}$ extends to a full satisfying assignment of $\Phi_k|_{z=0}$ satisfying $a_{i,j} = x_{i,j+1}$, so $v_e = x_{i,j+1}$! Since distinct edges $\{(i, j), (i, j+1)\} \in E_H$ have distinct right endpoints $(i, j+1)$, varying $\{x_{i,j+1} : \{(i, j), (i, j+1)\} \in E_H\}$ freely over $\{0, 1\}^{|E_H|}$ (and fixing all other $x \in X$ to $0$) yields $2^{|E_H|} \ge 2^{\lceil m/32 \rceil}$ full satisfying assignments of $\Phi_k|_{z=0}$ that pairwise disagree on $\{v_e : e \in E_H\} \subseteq S_u^{(0)}$.

- **Case 3 ($|E_V| \ge \lceil m/32 \rceil$):** Fix $b = 1$. Symmetrically, each vertical edge $e = \{(i, j), (i+1, j)\} \in E_V$ yields a variable $v_e \in \{a_{i,j}, x_{i+1,j}\} \cap S_u^{(1)}$ equal to $x_{i+1,j}$ on $z = 1$, and distinct edges have distinct bottom endpoints $(i+1, j)$, yielding $2^{|E_V|} \ge 2^{\lceil m/32 \rceil}$ full satisfying assignments of $\Phi_k|_{z=1}$ pairwise disagreeing on $S_u^{(1)}$.

**Why `RC-Cache+` must make at least $|\mathcal{A}|$ distinct calls at $u$:**
Take any $\hat{\alpha} \in \mathcal{A}$. Because $\hat{\alpha}$ is a *full satisfying assignment* of $\Phi_k$, no partial assignment $\rho \subseteq \hat{\alpha}$ can falsify any clause of $\Phi_k$ or cause any recursive call along $\hat{\alpha}$ to return $0$ (by soundness of `#SAT` evaluation and unit propagation, the model count of every subformula consistent with $\hat{\alpha}$ is strictly positive).

Trace the execution of `RC-Cache+` from the root down to $u$ along every $\hat{\alpha} \in \mathcal{A}$:
- At the root, all $\hat{\alpha} \in \mathcal{A}$ share the empty assignment $\rho = \emptyset$.
- At every internal node $w$ on the path from the root to $q$ (inclusive), because no subformula consistent with $\hat{\alpha}$ returns $0$, `RC-Cache+` must recurse into the child $w_{\mathrm{next}}$ on the path to $u$ along a partial assignment $\rho_{w_{\mathrm{next}}}(\hat{\alpha}) \subseteq \hat{\alpha}$ extending $\rho_w(\hat{\alpha})$ to the cut variables $\vec{x}_w$ (either by branching or by unit propagation).
- For every variable $v \in S_u^{(b)} \subseteq \mathrm{label}(u)$, pick a leaf clause $\ell_1 \in L$ and a leaf clause $\ell_2 \in R$ containing $v$ (both in $c^0 \cup R_{\mathrm{bind}}$ for $b = 0$, or $c^0 \cup D_{\mathrm{bind}}$ for $b = 1$), and let $w := \mathrm{LCA}_T(\ell_1, \ell_2)$. Because $\ell_1 \in \mathcal{L}(u)$ and $\ell_2 \notin \mathcal{L}(u)$, node $w$ is a strict ancestor of $u$ (lying on the path from the root to $q$), and $\ell_1, \ell_2$ lie in opposite child subtrees of $w$. Hence $v \in \mathrm{label}(\mathrm{left}(w)) \cap \mathrm{label}(\mathrm{right}(w))$, so $v$ is instantiated (by branching or unit propagation) at or before node $w$, giving $v \in \mathrm{dom}(\rho_u(\hat{\alpha}))$ upon reaching $u$.

Thus, for any two distinct $\hat{\alpha}_1, \hat{\alpha}_2 \in \mathcal{A}$, they disagree on some $v \in S_u^{(b)} \subseteq \mathrm{label}(u)$, so the calls `(u, rho_u(alpha_1) cap label(u))` and `(u, rho_u(alpha_2) cap label(u))` carry strictly distinct cache keys. Hence `RC-Cache+` executes at least $|\mathcal{A}| \ge 2^{\lceil m/32 \rceil}$ distinct recursive calls at node $u$.

*(This argument covers Algorithm 2 / `RC-Cache+` as defined on p. 401 — static `label` sets from $T$, dynamic ordering within each cut $\vec{x}_w$, unit propagation, and empty-clause pruning — and in Cases 2–3 continues to hold even if clauses satisfied by $z = b$ are deleted before computing the cut.)* $\square$

---

## 4. Exponential Lower Bound for `AND/OR-Cache+` on $\Phi_k$

### Lemma 4 (Treewidth of the $m \times m$ Grid via Cross Bramble)
Every tree decomposition $(T, \{\widetilde{B}_v\}_{v \in V(T)})$ of the $m \times m$ grid graph $G_{m \times m}$ ($m \ge 1$) contains a bag of size $|\widetilde{B}_v| \ge m$.

**Proof.** For each $(i, j) \in [m]^2$, let the *cross* $C_{i,j} := (\{i\} \times [m]) \cup ([m] \times \{j\})$. Each $C_{i,j}$ induces a connected subgraph of $G_{m \times m}$, and any two crosses $C_{i,j}, C_{i',j'}$ intersect (at $(i, j')$ and $(i', j)$). Moreover, any vertex set $H \subseteq [m]^2$ hitting every cross has $|H| \ge m$: if $H$ hits all $m$ rows then $|H| \ge m$; otherwise $H$ misses some row $i_0$, so to hit $C_{i_0, j}$ for all $j \in [m]$, $H$ must hit all $m$ columns, giving $|H| \ge m$.

Suppose for contradiction that no bag $\widetilde{B}_v$ hits every cross. For each edge $e = \{u, w\}$ of $T$, let $T_u, T_w$ be the two components of $T \setminus \{e\}$ containing $u, w$, and let $S_e := \widetilde{B}_u \cap \widetilde{B}_w$. By the running-intersection property, $S_e$ separates $U_e := \bigcup_{x \in T_u} \widetilde{B}_x \setminus S_e$ from $W_e := \bigcup_{x \in T_w} \widetilde{B}_x \setminus S_e$. Since $S_e \subseteq \widetilde{B}_u$, some cross $C$ avoids $S_e$; by connectivity of $C$ and edge coverage of the tree decomposition, $C$ lies wholly in $U_e$ or wholly in $W_e$. Because any two crosses intersect, it is impossible for one cross avoiding $S_e$ to lie in $U_e$ and another to lie in $W_e$. Hence every edge $e$ receives a unique orientation toward the side containing all crosses avoiding $S_e$. Since $T$ is a finite tree, some node $v$ has all incident edges oriented toward $v$. By assumption, $\widetilde{B}_v$ misses some cross $C^*$. By connectivity, $C^*$ lies wholly in $\bigcup_{x \in T_w} \widetilde{B}_x \setminus \widetilde{B}_v$ for some neighbor $w$ of $v$; thus $C^*$ avoids $S_{\{v,w\}}$ and lies on the $w$-side, so $\{v, w\}$ must be oriented toward $w$, a contradiction. $\square$

### Theorem B (`AND/OR-Cache+` Lower Bound on $\Phi_k$)
For every $k \ge 35$ ($m = k - 1$),
$$\mathrm{Time}[\text{AND/OR-Cache+}](\Phi_k) \ge 2^{\lceil (m-1)/6 \rceil}.$$

**Proof.** Fix any pseudo tree $T$ for the primal graph $G(\Phi_k)$ and any execution of `AND/OR-Cache+` on $(T, \Phi_k)$. For each node $v \in V(T)$, recall (p. 403) that $\mathrm{label}_T(v)$ is the set of strict ancestors of $v$ in $T$ sharing a clause with $v$ or a descendant of $v$. Set $B_v := \{v\} \cup \mathrm{label}_T(v)$. Then $(T, \{B_v\})$ is a valid tree decomposition of $G(\Phi_k)$: every edge of $G(\Phi_k)$ links an ancestor $u$ to a descendant $v$ (Definition 6, p. 402), so $\{u, v\} \subseteq B_v$; and for each variable $u$, $\{v : u \in B_v\}$ is a connected subtree of $T$ rooted at $u$ (if $u \in \mathrm{label}_T(v)$, then $u$ shares a clause with some descendant of $v$, hence also with a descendant of every node between $u$ and $v$).

For each $v \in V(T)$, define the contracted bag
$$\widetilde{B}_v := \{(i, j) \in [m]^2 : B_v \cap \{x_{i,j}, a_{i,j}, p_{i,j}\} \neq \emptyset\}.$$
Verify that $(T, \{\widetilde{B}_v\})$ is a tree decomposition of $G_{m \times m}$:
- Every $(i, j) \in [m]^2$ belongs to $\widetilde{B}_{x_{i,j}}$.
- Every horizontal edge $\{(i, j), (i, j+1)\}$ ($1 \le j < m$) is covered because $R_{i,j}$ puts edge $\{a_{i,j}, x_{i,j+1}\}$ in $G(\Phi_k)$, so some bag $B_v$ contains both $a_{i,j}$ and $x_{i,j+1}$, hence $\widetilde{B}_v$ contains both $(i, j)$ and $(i, j+1)$.
- Every vertical edge $\{(i, j), (i+1, j)\}$ ($1 \le i < m$) is covered identically by $D_{i,j}$ via $\{a_{i,j}, x_{i+1,j}\}$.
- For each $(i, j) \in [m]^2$, the set $\{v : (i, j) \in \widetilde{B}_v\}$ is the union of the three connected subtrees for $x_{i,j}, a_{i,j}, p_{i,j}$; since $c^0_{i,j}$ makes $\{x_{i,j}, a_{i,j}, p_{i,j}\}$ a clique in $G(\Phi_k)$, these three subtrees pairwise intersect, so their union is connected.

By Lemma 4, there exists a node $v \in V(T)$ with $|\widetilde{B}_v| \ge m$. Since the triples $\{x_{i,j}, a_{i,j}, p_{i,j}\}$ for $(i, j) \in [m]^2$ are pairwise disjoint, $|B_v \cap U| \ge m$, where $U := \{x_{i,j}, a_{i,j}, p_{i,j} : (i, j) \in [m]^2\}$. Removing $v$ deletes at most one element of $U$, so
$$|\mathrm{label}_T(v) \cap U| \ge m - 1.$$
Every $u \in \mathrm{label}_T(v) \cap U$ shares a clause $C \in c^0 \cup R_{\mathrm{bind}} \cup D_{\mathrm{bind}}$ with $v$ or a descendant of $v$. Place $u \in S_0$ if $C \in c^0 \cup R_{\mathrm{bind}}$, and $u \in S_1$ if $C \in c^0 \cup D_{\mathrm{bind}}$. Then $\mathrm{label}_T(v) \cap U = S_0 \cup S_1$, so $\max(|S_0|, |S_1|) \ge \lceil (m - 1)/2 \rceil$.

Assume w.l.o.g. $|S_0| \ge \lceil (m - 1)/2 \rceil$ and set $b := 0$ (the case $|S_1| \ge \lceil (m - 1)/2 \rceil$ with $b := 1$ is identical with rows and columns swapped). On $z = 0$ (Lemma 1), each variable in $U$ is a nonzero $\mathbb{F}_2$-linear functional of the $k^2$ free variables $X \in \mathbb{F}_2^{k^2}$ (writing $e_{i,j}$ for the basis vector of $x_{i,j}$):
$$x_{i,j} = e_{i,j},\qquad a_{i,j} = e_{i,j+1},\qquad p_{i,j} = e_{i,j} + e_{i,j+1}.$$
Each of the three sets $\{e_{i,j} : (i, j) \in [m]^2\}$, $\{e_{i,j+1} : (i, j) \in [m]^2\}$, and $\{e_{i,j} + e_{i,j+1} : (i, j) \in [m]^2\}$ is linearly independent over $\mathbb{F}_2$: for the third set, in any nonempty subset, pick a row $i$ appearing in it and the minimum index $j$ for that row; then $e_{i,j}$ appears with coefficient $1$ in the sum, so the sum is nonzero. By pigeonhole on $S_0 = (S_0 \cap X) \sqcup (S_0 \cap A) \sqcup (S_0 \cap P)$,
$$\mathrm{rank}_{\mathbb{F}_2}(S_0) \ge \left\lceil \frac{|S_0|}{3} \right\rceil \ge \left\lceil \frac{m - 1}{6} \right\rceil.$$
(For $b = 1$, $a_{i,j} = e_{i+1,j}$ and $p_{i,j} = e_{i,j} + e_{i+1,j}$, which is independent by taking minimum $i$ in a column.)

Therefore, picking a basis $I \subseteq S_0$ of size $t := \mathrm{rank}_{\mathbb{F}_2}(S_0) \ge \lceil (m - 1)/6 \rceil$, we obtain a family $\mathcal{A}$ of $2^t$ full satisfying assignments of $\Phi_k|_{z=0}$ that realize all $2^t$ distinct truth assignments to $I \subseteq S_0 \subseteq \mathrm{label}_T(v)$.

**Why `AND/OR-Cache+` must explore at least $2^t$ distinct nodes:**
Recall (p. 404) that `AND/OR-Cache+` partitions $T$ into maximal chains (paths whose non-terminal nodes have a single child), allows dynamic reordering within each chain, and caches only at the bottom node of each chain, using the key `(T_w, ρ ∩ label_T(w))`.

Let $\mathrm{ch}(v)$ be the chain containing $v$, with top node $v_{\mathrm{top}}$ and bottom node $w$ (so $v_{\mathrm{top}}$ is an ancestor of $v$ and $w$ is a descendant of $v$, possibly equal to $v$). Split $I = I_{\mathrm{above}} \sqcup I_{\mathrm{in}}$, where $I_{\mathrm{above}}$ consists of the variables of $I$ lying strictly above $v_{\mathrm{top}}$ in $T$, and $I_{\mathrm{in}} := I \cap \mathrm{ch}(v)$ (since $I \subseteq \mathrm{label}_T(v)$, every element of $I$ is a strict ancestor of $v$, hence lies either strictly above $v_{\mathrm{top}}$ or on $\mathrm{ch}(v)$). Observe that $I_{\mathrm{above}} \subseteq \mathrm{label}_T(v_{\mathrm{top}})$, because every $u \in I_{\mathrm{above}}$ is a strict ancestor of $v_{\mathrm{top}}$ sharing a clause with $v$ or a descendant of $v$ (which is also a descendant of $v_{\mathrm{top}}$).

Partition $\mathcal{A}$ by the full restriction $\hat{\alpha} \mapsto \hat{\alpha}\big|_{\mathrm{label}_T(v_{\mathrm{top}})}$ into nonempty equivalence classes $\mathcal{A}_1, \dots, \mathcal{A}_r$ (with $\sum_{j=1}^r |\mathcal{A}_j| = |\mathcal{A}| = 2^t$).
- **Distinct classes enter distinct calls at $v_{\mathrm{top}}$:** Take any $\hat{\alpha}_1 \in \mathcal{A}_j$ and $\hat{\alpha}_2 \in \mathcal{A}_{j'}$ with $j \neq j'$. Then $\hat{\alpha}_1(u) \neq \hat{\alpha}_2(u)$ for some $u \in \mathrm{label}_T(v_{\mathrm{top}})$. Because every $\hat{\alpha} \in \mathcal{A}$ is a full satisfying assignment of $\Phi_k$, no recursive call along $\hat{\alpha}$ can return $0$ (no empty clause or unsound pruning). For every chain-top cache-lookup node $c$ strictly below $u$ and an ancestor of $v_{\mathrm{top}}$ (including $c = v_{\mathrm{top}}$ itself, covering the case where $u$ lies in the chain immediately above $v_{\mathrm{top}}$), variable $u$ is already instantiated before entering $T_c$ and satisfies $u \in \mathrm{label}_T(c)$ (since $u$ shares a clause with $v$ or a descendant of $v$, which is a descendant of $c$). Hence the cache key $(T_c, \rho \cap \mathrm{label}_T(c))$ separates $\hat{\alpha}_1$ from $\hat{\alpha}_2$ at every such lookup, so $\mathcal{A}_1, \dots, \mathcal{A}_r$ cannot merge before entering $v_{\mathrm{top}}$ and trigger $r$ distinct non-cached calls at $v_{\mathrm{top}}$.
- **Each class $\mathcal{A}_j$ traverses at least $|\mathcal{A}_j|$ distinct root-to-$w$ paths inside $\mathrm{ch}(v)$:** Fix a class $\mathcal{A}_j$ with shared assignment $\gamma_j := \hat{\alpha}\big|_{\mathrm{label}_T(v_{\mathrm{top}})}$. Because $\mathrm{label}_T(v_{\mathrm{top}}) \supseteq I_{\mathrm{above}}$, all $\hat{\alpha} \in \mathcal{A}_j$ agree on $I_{\mathrm{above}}$ and hence realize $|\mathcal{A}_j|$ pairwise distinct truth assignments to $I_{\mathrm{in}} \subseteq \mathrm{ch}(v)$. By Definition 6 and the definition of $\mathrm{label}_T(v_{\mathrm{top}})$, no clause touching $T_{v_{\mathrm{top}}}$ contains any variable outside $T_{v_{\mathrm{top}}} \cup \mathrm{label}_T(v_{\mathrm{top}})$; therefore every $\hat{\alpha} \in \mathcal{A}_j$ restricts to a satisfying assignment of the residual subformula on $T_{v_{\mathrm{top}}}$ induced by $\gamma_j$. Consequently, neither empty-clause pruning nor unit propagation inside $\mathrm{ch}(v)$ can eliminate any $\hat{\alpha} \in \mathcal{A}_j$ (and any variable unit-propagated directly by $\gamma_j$ takes the same value in all of $\mathcal{A}_j$, so any two distinct $\hat{\alpha}_1, \hat{\alpha}_2 \in \mathcal{A}_j$ must branch to opposite values at some variable of $\mathrm{ch}(v)$ — if they branched identically at every branching variable, all unit-propagated values would agree, contradicting $\hat{\alpha}_1|_{I_{\mathrm{in}}} \neq \hat{\alpha}_2|_{I_{\mathrm{in}}}$). Since `AND/OR-Cache+` performs **no** caching inside $\mathrm{ch}(v)$ (only at the bottom node $w$), the call for $\mathcal{A}_j$ must traverse at least $|\mathcal{A}_j|$ distinct root-to-$w$ paths inside $\mathrm{ch}(v)$.

Summing over all $r$ distinct calls entering $v_{\mathrm{top}}$ yields at least
$$\sum_{j=1}^r |\mathcal{A}_j| = |\mathcal{A}| = 2^t \ge 2^{\lceil (m - 1)/6 \rceil}$$
distinct visits to $w$ in the search tree of `AND/OR-Cache+`! $\square$

*(Remark: Notice this argument holds regardless of where $z$ is placed in $T$ — even if $z$ lies strictly below $v$, because $z$ was never included in $I$, and every $\hat{\alpha} \in \mathcal{A}$ satisfies all of $\Phi_k$ with $z = 0$!)*

---

## 5. Monotone 2-CNF Grid $F_{d, k}$ (Separating `#DPLL-Cache` from `DDP`)

For integers $d \ge 10$ and $k \ge 2d$, define the monotone 2-CNF grid formula $F_{d, k}$ over variables $Y = \{y_{i,j} : 1 \le i \le d,\ 1 \le j \le k\}$ ($dk$ variables) with clauses
$$(y_{i,j} \vee y_{i,j+1}) \quad (1 \le i \le d,\ 1 \le j < k) \qquad \text{and} \qquad (y_{i,j} \vee y_{i+1,j}) \quad (1 \le i < d,\ 1 \le j \le k).$$
Thus $F_{d, k}$ is the positive 2-CNF of all edges of the $d \times k$ grid $G_{d, k}$ (maximum degree $4$).

### Lemma 5 (`#DPLL-Cache` Solves $F_{d, k}$ in Time $O(d k \cdot 2^d)$)
There exists an execution of `#DPLL-Cache` on $F_{d, k}$ making $O(d k \cdot 2^d)$ recursive calls. In particular, when $d = \lceil \log_2 k \rceil$, `#DPLL-Cache` solves $F_{d, k}$ in time $\mathrm{poly}(k)$.

**Proof.** Branch on the variables in column-major order: $j = 1, 2, \dots, k$, and within column $j$, $i = 1, \dots, d$. At step $(j, i)$ (immediately before assigning $y_{i,j}$), the unassigned variables are $\{y_{i,j}, \dots, y_{d,j}\}$ together with columns $j + 1, \dots, k$. Among all previously assigned variables, the only ones that appear in any clause together with an unassigned variable are:
- $y_{i-1, j}$ (when $i \ge 2$), via the vertical clause $(y_{i-1,j} \vee y_{i,j})$, and
- $y_{r, j-1}$ for $r \in \{i, \dots, d\}$ (when $j \ge 2$), via the horizontal clause $(y_{r,j-1} \vee y_{r,j})$.

This frontier contains at most $d$ variables ($d$ when $i = 1$ and $j \ge 2$, and $1 + (d - i + 1) = d - i + 2 \le d$ when $i \ge 2$). Setting a frontier variable to $0$ yields a unit clause forcing its unassigned neighbor to $1$, while setting it to $1$ satisfies that clause; all clauses wholly inside the already-assigned variables are satisfied (since any empty clause immediately returns $0$). Hence the reduced residual formula on the unassigned variables depends solely on $(j, i)$ and the truth assignment to this frontier of size at most $d$, giving at most $2^d$ distinct cached subformulas per pair $(j, i)$. Each cached subformula makes at most $2$ recursive calls (for $y_{i,j} \in \{0, 1\}$), so `#DPLL-Cache` makes $O(d k \cdot 2^d)$ recursive calls in total (and runs in time $\mathrm{poly}(d, k) \cdot 2^d$). For $d = \lceil \log_2 k \rceil$, $2^d < 2k$, yielding $O(k^2 \log k)$ calls and $\mathrm{poly}(k)$ total time. $\square$

*(Remark: This is exactly Theorem 2 applied to the path decomposition of $G_{d,k}$ of width $d$, made fully explicit and elementary.)*

### Theorem C (`DDP` Lower Bound on $F_{d, k}$)
Let $d \ge 10$ and $k \ge 2d$, and let $\lambda := 5/4$ and $c := 1/16$ (note the exact integer inequalities $(4/5) + (4/5)^5 = 17620/15625 > 1$ and $\lambda^4 = 625/256 > 2$, so $\lambda^{d/4} > 2^{d/16}$). Then every execution of `DDP` on $F_{d, k}$ (with or without unit propagation, under any dynamic variable ordering) has at least
$$\left(\frac{k + 1}{2d}\right)^{d/16}$$
leaves in its search tree.

**Proof.** For any partial assignment $\rho$ encountered by `DDP` on $F_{d, k}$, define the *closed killed set*
$$S_\rho := \mathrm{dom}(\rho) \;\cup\; \{w \in Y : \exists u \in \mathrm{dom}(\rho) \text{ with } \rho(u) = 0 \text{ and } \{u, w\} \in E(G_{d,k})\}.$$
Call $\rho$ *valid* if it contains no falsified clause $(u \vee w)$ with $\rho(u) = \rho(w) = 0$. Notice that every valid $\rho$ is satisfiable (extend $\rho$ by setting every variable outside $\mathrm{dom}(\rho)$ to $1$; every variable forced by a $0$-neighbor is set to $1$, and every remaining clause contains at least one variable set to $1$). Furthermore, for any variable $u \notin S_\rho$, $u$ has no neighbor assigned $0$ by $\rho$, so both extensions $\rho_1 := \rho \cup \{u = 1\}$ and $\rho_0 := \rho \cup \{u = 0\}$ are valid, with:
- $|S_{\rho_1}| = |S_\rho| + 1$ (setting $u = 1$ forces no neighbors), and
- $|S_{\rho_0}| \le |S_\rho| + 5$ (setting $u = 0$ adds $u$ and its at most $4$ grid neighbors to $S_\rho$).

For any sub-rectangle $R = [d] \times [a, b]$ of length $r = b - a + 1 \ge d$ and any valid $\rho$ with $s := |S_\rho \cap R| < d/2$:
- Since $s < d/2$, strictly more than $d/2$ rows of $[d]$ contain no vertex of $S_\rho \cap R$.
- Since $r \ge d > s$, at least one column of $[a, b]$ contains no vertex of $S_\rho \cap R$.
- Let $H(R, S_\rho) \subseteq R \setminus S_\rho$ be the set of all vertices lying in an $(S_\rho \cap R)$-free row **and** an $(S_\rho \cap R)$-free column. Then $H(R, S_\rho)$ is nonempty and connected in $G_{d,k} \setminus S_\rho$: from $(i_1, j_1)$ to $(i_2, j_2)$ in $H(R, S_\rho)$, walk along the free row $i_1$ to $(i_1, j_2)$ and then along the free column $j_2$ to $(i_2, j_2)$.
- Moreover, no edge between vertices of $H(R, S_\rho)$ is satisfied or falsified by $\rho$ (every vertex of $H(R, S_\rho)$ lies outside $S_\rho$, hence is unassigned and shares an active 2-clause with every neighbor in $G_{d,k} \setminus S_\rho$). Thus all of $H(R, S_\rho)$ lies inside a single connected component of the residual primal graph of $F_{d,k}|_\rho$.

**Claim:** Let $(C, \rho)$ be any recursive `DDP` call on a valid partial assignment $\rho$ and a union of connected components $C$ of $F_{d,k}|_\rho$. Suppose $R = [d] \times [a, b]$ is a rectangle of length $r = b - a + 1 \ge 1$ such that $s := |S_\rho \cap R| < d/2$ and (whenever $r \ge 2d$) $H(R, S_\rho) \subseteq \mathrm{Vars}(C)$. Then the number of leaves $L(C, \rho)$ in the `DDP` subtree rooted at $(C, \rho)$ satisfies
$$\lambda^s \cdot L(C, \rho) \ge \left(\frac{r + 1}{2d}\right)^{c d}.$$

**Proof of Claim (by structural induction on the `DDP` subtree):**
- **Base case ($r \le 2d - 1$):** Here $(r + 1)/(2d) \le 1$, so $((r + 1)/(2d))^{cd} \le 1 \le \lambda^s \cdot 1 \le \lambda^s \cdot L(C, \rho)$ (since $\rho$ is valid, $C$ is satisfiable, so $L(C, \rho) \ge 1$).
- **Inductive step ($r \ge 2d$):**
  1. **AND-node** (splitting $C$ into disjoint components $C_1, \dots, C_t$): Since $H(R, S_\rho)$ is connected in $G_{d,k} \setminus S_\rho$, all of $H(R, S_\rho)$ lies inside a unique component $C_j$. Every other component $C_\ell$ is satisfiable (hence has at least $1$ leaf), so $L(C, \rho) \ge L(C_j, \rho)$ (since in `DDP` the recursive calls for $C_1, \dots, C_t$ each have at least $1$ leaf, and the total leaves of the AND-node is $\sum_{\ell} L(C_\ell, \rho) \ge L(C_j, \rho)$!). Apply the IH to $(C_j, \rho, R)$.
  2. **OR-node branching on $u \in S_\rho$:** (This can occur only if `DDP` does not eagerly unit-propagate, or if $u \notin R$ is in $S_\rho$.) Note that since $\rho$ is valid and $u \in S_\rho \setminus \mathrm{dom}(\rho)$, $u$ has a neighbor set to $0$, so the branch $\rho_1 = \rho \cup \{u = 1\}$ is valid, leaves $S_{\rho_1} = S_\rho$ completely unchanged (every vertex already in $S_\rho$ stays in $S_\rho$, and setting $u = 1$ adds no neighbors!), and leaves $H(R, S_\rho)$ untouched. Apply the IH to the $u = 1$ child (since $L(C, \rho) \ge L(C|_{u=1}, \rho_1)$).
  3. **OR-node branching on $u \notin R$ with $u \notin S_\rho$:** Follow the valid branch $\rho_1 = \rho \cup \{u = 1\}$. Setting $u = 1$ adds only $\{u\}$ to $S_\rho$, so $S_{\rho_1} \cap R = S_\rho \cap R$, leaving $s$ and $H(R, S_\rho)$ unchanged. Apply the IH to the $u = 1$ child.
  4. **OR-node branching on $u \in R \setminus S_\rho$:** Both branches $\rho_1 = \rho \cup \{u = 1\}$ and $\rho_0 = \rho \cup \{u = 0\}$ are valid, with $s_1 := |S_{\rho_1} \cap R| \le s + 1$ and $s_0 := |S_{\rho_0} \cap R| \le s + 5$. (If `DDP` performs unit propagation immediately after setting $u = 0$, the propagated variables are precisely the neighbors of $u$ added to $S_{\rho_0}$, and because $F_{d,k}$ is monotone positive, setting them to $1$ creates no new unit clauses, so propagation terminates in one round with the residual killed set still equal to $S_{\rho_0}$.) For each $b \in \{0, 1\}$, we claim
     $$\lambda^{s_b} \cdot L_b \ge \left(\frac{r + 1}{2d}\right)^{c d},$$
     where $L_b$ is the leaf count of the component $C_b$ of $C|_{\rho_b}$ containing the relevant giant component:
     - *If $s_b < d/2$:* Check $H(R, S_{\rho_b}) \cap H(R, S_\rho) \neq \emptyset$: there are $> d/2$ free rows in $R$ for $S_{\rho_b}$ and $> d/2$ free rows for $S_\rho$, so by pigeonhole some row $i_1$ is free for both; and since $r \ge 2d > s_b$, some column $j_1$ is free for $S_{\rho_b}$ (hence also for $S_\rho \subseteq S_{\rho_b}$). Thus $(i_1, j_1) \in H(R, S_{\rho_b}) \cap H(R, S_\rho)$, so $H(R, S_{\rho_b})$ lies in a unique component $C_b$ of $C|_{\rho_b}$. Apply the IH to $(C_b, \rho_b, R)$.
     - *If $s_b \ge d/2$:* Note $s_b \le s + 5 \le \lfloor (d - 1)/2 \rfloor + 5 \le (d + 9)/2$. Partition $[a, b]$ into two disjoint contiguous halves giving disjoint rectangles $R_1, R_2$ of lengths $r_1 = \lfloor r/2 \rfloor$ and $r_2 = \lceil r/2 \rceil$ (both $\ge d$, since $r \ge 2d$). Since $|S_{\rho_b} \cap R_1| + |S_{\rho_b} \cap R_2| = s_b$, pick $R^* \in \{R_1, R_2\}$ with $s^* := |S_{\rho_b} \cap R^*| \le \lfloor s_b / 2 \rfloor$. Then:
       - $s^* \le (d + 9)/4 < d/2$ (for all $d \ge 10$),
       - $s_b - s^* \ge s_b / 2 \ge d/4$,
       - $r^* := |R^*| \ge \lfloor r/2 \rfloor \ge d$, so $2(r^* + 1) \ge 2(\lfloor r/2 \rfloor + 1) \ge r + 1$ (exact for both even and odd $r$), and
       - $H(R^*, S_{\rho_b}) \cap H(R, S_\rho) \neq \emptyset$ by the same pigeonhole ($> d/2$ free rows in $R^*$ for $S_{\rho_b}$ and $> d/2$ free rows in $R$ for $S_\rho$, plus $r^* \ge d > s^*$ gives a free column in $R^*$ for $S_{\rho_b}$, hence also free in $R$ for $S_\rho$).
       So $H(R^*, S_{\rho_b})$ lies in a unique component $C_b$ of $C|_{\rho_b}$. Applying the IH to $(C_b, \rho_b, R^*)$ gives
       $$\lambda^{s_b} \cdot L_b = \lambda^{s_b - s^*} \cdot \lambda^{s^*} L_b \ge \lambda^{d/4} \left(\frac{r^* + 1}{2d}\right)^{c d} \ge 2^{c d} \left(\frac{r^* + 1}{2d}\right)^{c d} = \left(\frac{2r^* + 2}{2d}\right)^{c d} \ge \left(\frac{r + 1}{2d}\right)^{c d},$$
       using $\lambda^{d/4} = ((5/4)^4)^{d/16} = (625/256)^{d/16} > 2^{d/16} = 2^{cd}$.

     Summing the two disjoint branches ($L(C, \rho) \ge L_0 + L_1$):
     $$\lambda^s \cdot L(C, \rho) \ge \left(\lambda^{s - s_0} + \lambda^{s - s_1}\right) \left(\frac{r + 1}{2d}\right)^{c d} \ge \left(\lambda^{-5} + \lambda^{-1}\right) \left(\frac{r + 1}{2d}\right)^{c d} > \left(\frac{r + 1}{2d}\right)^{c d},$$
     since $\lambda^{-5} + \lambda^{-1} = (4/5)^5 + (4/5) = 1024/3125 + 4/5 = 17620/15625 > 1$.

Applying the Claim to the root $(F_{d,k}, \emptyset)$ with $R = G_{d,k}$ ($r = k$, $s = 0$) completes the proof. $\square$

---

## 6. Combined Separation Theorem (Resolving the §4 Open Problem)

**Theorem (Resolution of §4 Open Problem, p. 416).** For every integer $k \ge 1024$, let $d_k := \lceil \log_2 k \rceil \ge 10$ (so $k \ge 2 d_k$), and let
$$\Psi_k := \Phi_k(z, X, A, P) \;\wedge\; F_{d_k, k}(Y)$$
on disjoint variable sets. Then $\Psi_k$ has $N_k = 1 + k^2 + 2(k-1)^2 + k \lceil \log_2 k \rceil = \Theta(k^2)$ variables and $\Theta(k^2)$ clauses, and:
1. $\mathrm{Time}[\#\text{DPLL-Cache}](\Psi_k) = \mathrm{poly}(N_k)$ (by Lemmas 2 and 5, after splitting the two disjoint components at the root).
2. $\mathrm{Time}[\text{RC-Cache+}](\Psi_k) \ge 2^{\lceil (k-1)/32 \rceil} = 2^{\Omega(\sqrt{N_k})}$.
3. $\mathrm{Time}[\text{AND/OR-Cache+}](\Psi_k) \ge 2^{\lceil (k-2)/6 \rceil} = 2^{\Omega(\sqrt{N_k})}$.
4. $\mathrm{Time}[\text{DDP}](\Psi_k) \ge \left(\frac{k+1}{2 \lceil \log_2 k \rceil}\right)^{\lceil \log_2 k \rceil / 16} = N_k^{\Omega(\log N_k)}$.

Consequently, none of `RC-Cache+`, `AND/OR-Cache+`, or `DDP` can polynomially simulate `#DPLL-Cache`.

**Proof of (2)–(4).**
- **(2) `RC-Cache+`:** Given any branch decomposition $T$ of the clauses of $\Psi_k$, find the node $u$ with $w(u) \in (m^2/4, m^2/2]$ counting only the $c^0_{i,j}$ clauses of $\Phi_k$ (exactly as in Theorem A; the leaves of $F_{d_k, k}$ contribute $0$ to $w$). Every full satisfying assignment $\hat{\alpha} \in \mathcal{A}$ of $\Phi_k$ extends to a full satisfying assignment of $\Psi_k$ by setting all $y \in Y$ to $1$. Thus no partial assignment consistent with $\hat{\alpha}$ can return $0$, and the exact argument of Theorem A yields at least $2^{\lceil (k-1)/32 \rceil}$ distinct calls at $u$.
- **(3) `AND/OR-Cache+`:** Given any pseudo tree $T$ of $G(\Psi_k)$, set $B_v := \{v\} \cup \mathrm{label}_T(v)$ and contract to $\widetilde{B}_v := \{(i, j) \in [m]^2 : B_v \cap \{x_{i,j}, a_{i,j}, p_{i,j}\} \neq \emptyset\}$ (ignoring $Y$ and $z$). By Lemma 4, some $v \in V(T)$ has $|\widetilde{B}_v| \ge m$, so $|\mathrm{label}_T(v) \cap U| \ge m - 1$. Extending each $\hat{\alpha} \in \mathcal{A}$ by $Y = 1$ gives $2^{\lceil (m-1)/6 \rceil}$ full satisfying assignments of $\Psi_k$, and the exact argument of Theorem B yields at least $2^{\lceil (m-1)/6 \rceil}$ distinct visits to the bottom of $v$'s chain.
- **(4) `DDP`:** Because $\Phi_k$ and $F_{d_k, k}$ are variable-disjoint and both satisfiable, in any `DDP` run on $\Psi_k$ the component containing $F_{d_k, k}$ is never pruned by $\Phi_k$; if `DDP` branches on variables of $\Phi_k$ before splitting the two components, following a single fixed satisfying assignment of $\Phi_k$ (Lemma 1) yields a subtree exploring $F_{d_k, k}$ with at least as many leaves as $\mathrm{Time}[\text{DDP}](F_{d_k, k}) \ge ((k+1)/(2d_k))^{d_k/16}$ (Theorem C). $\square$

*(For the asymptotics of (4): for all $k \ge 1024$, $d_k = \lceil \log_2 k \rceil \ge 10$ and $2 d_k \le k^{1/2}$, so $((k+1)/(2d_k))^{d_k/16} \ge k^{d_k/32} = 2^{\Omega(\log^2 k)} = N_k^{\Omega(\log N_k)}$, which grows strictly faster than every fixed polynomial in $N_k$.)*

---

## 7. Remarks on Stronger Variants and Scope

- Notice that the paper's proof of Theorem 6 (p. 434) used `SP_{n,n}` (quasipolynomial for `#DPLL-Cache`) to separate static orderings from `#DPLL-Cache`. Our $\Psi_k$ separates `#DPLL-Cache` (in *polynomial* time $\mathrm{poly}(N_k)$) from `RC-Cache+` and `AND/OR-Cache+` (exponential $2^{\Omega(\sqrt{N_k})}$) and from `DDP` (quasipolynomial $N_k^{\Omega(\log N_k)}$).
- **Dynamic cut-shrinking caveat for `RC-Cache+`:** Theorem A applies to `RC-Cache+` as formally defined on p. 401 (static `label` sets from $T$, dynamic ordering within $\vec{x}_q$, unit propagation, empty-clause pruning), and remains valid in Cases 2–3 even if clauses satisfied by $z = b$ are deleted before forming the cut. It does not analyze hypothetical stronger variants that also delete `c^0_{i,j}` clauses satisfied by an ancestor assignment to $x_{i,j}$ or cache by full semantic formula isomorphism rather than `(u, ρ ∩ label(u))`.
- **No claim for clause-learning `#DPLL-Cache` vs. `DDP` with caching:** `DDP` (Bayardo & Pehoushek, 2000) explicitly has no caching (p. 405). Augmenting `DDP` with component caching is a different algorithm (essentially `#DPLL-Cache` without component interleaving, which our proof does not separate from `#DPLL-Cache`).
- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
