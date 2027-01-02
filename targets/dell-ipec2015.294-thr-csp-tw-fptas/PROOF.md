# Deterministic $\mathsf{FPT\textrm{-}AS}$ for `MAX-MAJORITY-CSP` and `MAX-THRESHOLD-CSP` Parameterized by Incidence Treewidth

- **Target:** [`TARGET.md`](TARGET.md) — Holger Dell, Eun Jung Kim, Michael Lampis, Valia Mitsou, and Tobias Mömke, *"Complexity and Approximability of Parameterized MAX-CSPs"*, *IPEC 2015*, LIPIcs **43**, pp. 294–306, DOI `10.4230/LIPIcs.IPEC.2015.294` (preprint `arXiv:1511.05546v2`; journal version *Algorithmica* **79**(1), pp. 230–250, 2017, DOI `10.1007/s00453-017-0310-8`).
- **Verbatim open problem (VoR PDF Section 1.3 "Results", p. 296):**
  > "We complement this negative result with two algorithmic results: first, we show that the corresponding MAX-CSP is FPT parameterized by incidence vertex cover. Then, we use this algorithm as a sub-routine to obtain an FPT-AS for incidence feedback vertex set. Both of these algorithmic results also apply to the more general case of THRESHOLD constraints. We leave it as an interesting open problem to examine if the approximation algorithm for feedback vertex set can be extended to treewidth."
- **Companion verifier:** [`verify.py`](verify.py) (independent standalone pure-integer verifier — strictly `ast`, `signal`, `sys`, zero floating point, SHA-256 `82a8a756106456bdf4061c87b1700a0b171492ba3d605c29d11929eb08a88a52`, `2,011` lines, `17,087` AST nodes — checking `17` preprocessing/edge cases, `7` Lemma 1 compression checks incl. tight `2k+3` path and `200`-star, `13` Lemma 2 cut-tree checks, `9` edge + `40` balanced LCG (`20` MAJ / `20` THR) exact `+`-sign ILP/DP vs. brute-force checks incl. `'-'` negative control, and `15` lower-bound checks plus `24` end-to-end `(1-eps)OPT` runs; finite coverage does not substitute for the general proof below).

---

## Definitions and Scope (VoR PDF Sections 1.3, 2, and 5)

Following the VoR PDF (Section 1.3, p. 296; Section 2, pp. 296–298; Section 5, pp. 303–304) and the full-version proofs in `arXiv:1511.05546v2`:
- **Instance:** An unweighted Boolean CSP $\phi$ consists of a finite set of variables $X$ and a finite collection (set or multiset — duplicate constraints are handled identically) of unit-weight constraints $\{C_1, \dots, C_m\}$. Each constraint $C$ is a set of literals (positive or negative occurrences of variables in $X$, with no duplicate identical literal) equipped with an integer threshold $t(C)$. An assignment $\sigma : X \to \{0, 1\}$ satisfies $C$ iff at least $t(C)$ literals in $C$ evaluate to $1$ under $\sigma$. `THRESHOLD` allows arbitrary integer $t(C)$; `MAJORITY` is the special case $t(C) = \lceil |C| / 2 \rceil$ (our proof also applies verbatim if $t(C) = \lfloor |C| / 2 \rfloor$). Let $\mathrm{occ}(\phi) = \sum_{C \in \phi} |C|$ and let $N = |X| + |\phi| + \mathrm{occ}(\phi)$ denote the input size.
- **Note on weights and encodings:** As in VoR Section 2 (p. 298) and Section 5 (p. 303), this theorem applies to **unweighted** literal-set `MAX-MAJORITY-CSP` and `MAX-THRESHOLD-CSP` (unit constraint weight $1$, coefficient in $\{-1, 0, 1\}$ per variable). Arbitrary binary literal or constraint weights are outside the paper's definition (and would break both the $3^M$-variable ILP grouping and the unweighted Markov bound below), so no claim is made for weighted generalizations. After preprocessing below, every surviving constraint satisfies $1 \le t(C) \le |C| \le |X|$, so binary vs. unary encoding of $t(C)$ does not affect polynomial-size bounds.
- **Incidence graph $G^*_\phi$ (VoR Section 2, p. 298):** The unsigned bipartite graph on vertex set $X \cup \phi$ with an edge $(x, C)$ iff variable $x$ appears (positively or negatively) in $C$. Its treewidth is $k := \mathrm{tw}(G^*_\phi)$. (With multisets of constraints, each copy has its own vertex in $\phi$.)
- **$\mathsf{FPT\textrm{-}AS}$ (VoR Section 1.3, p. 296, and Theorem 12, p. 304):** Given an instance $\phi$ with parameter $k = \mathrm{tw}(G^*_\phi)$ and any $\varepsilon > 0$, compute a truth assignment $\sigma^* : X \to \{0, 1\}$ satisfying at least $(1 - \varepsilon)\mathrm{OPT}(\phi)$ constraints in time $f(k, \varepsilon) \cdot \mathrm{poly}(N)$ for some computable function $f$ (not required to be polynomial in $1/\varepsilon$, matching VoR Theorem 12, p. 304).

**Note on an upstream sign typo in the `arXiv:1511.05546v2` full version:** In the full-version proof of VoR Theorem 11 (p. 303; omitted in the LIPIcs conference PDF), the displayed ILP inequality prints a minus sign (`-`) before $(n_i - \sum_{v_i=-1} \ell_v)$, whereas the accompanying correctness proof describes the sum (`+`) of true positive literals and false negative literals. In Step 4 below, we write out the corrected `+` inequality explicitly and prove its equivalence to satisfiability directly.

---

## Main Theorem

**Theorem.** *There exists a deterministic algorithm that, given an instance $\phi$ of (unweighted) `MAX-THRESHOLD-CSP` — and in particular `MAX-MAJORITY-CSP` — over variables $X$ with incidence treewidth $k = \mathrm{tw}(G^*_\phi)$ and any $\varepsilon > 0$, outputs a truth assignment $\sigma^* : X \to \{0, 1\}$ satisfying at least $(1 - \varepsilon)\mathrm{OPT}(\phi)$ constraints in time $f(k, \varepsilon) \cdot \mathrm{poly}(|X| + |\phi| + \mathrm{occ}(\phi))$ for a computable function $f$.*

*(Thus the answer to the open problem in VoR PDF Section 1.3, p. 296, is affirmative — even deterministically, without randomization.)*

---

## Proof

### Preprocessing and Trivial Cases

If $\varepsilon \ge 1$, return the all-zero assignment ($0 \ge (1 - \varepsilon)\mathrm{OPT}(\phi)$). Assume henceforth that $\varepsilon \in (0, 1)$.

Perform the following polynomial-time preprocessing (preserving or decreasing $\mathrm{tw}(G^*_\phi)$ since each step only deletes vertices/edges of $G^*_\phi$):
1. **Cancel complementary literal pairs:** For each constraint $C$, as long as some variable $x$ appears both positively and negatively in $C$, every assignment sets exactly one of $\{x, \neg x\}$ to $1$; remove both literals from $C$ and decrement $t(C)$ by $1$. (For `MAJORITY`, this preserves $t(C) = \lceil |C|/2 \rceil$ since $\lceil (|C|-2)/2 \rceil = \lceil |C|/2 \rceil - 1$, and likewise for $\lfloor |C|/2 \rfloor$.)
2. **Strip unsatisfiable and tautological constraints:** Discard every constraint with $t(C) > |C|$ (never satisfiable; leaves $\mathrm{OPT}$ unchanged). Remove every constraint with $t(C) \le 0$ (always satisfied; let $a \ge 0$ be the number removed).
3. **Remove degree-$0$ variables:** Remove every variable occurring in no remaining constraint (assign all such variables $0$ at the end).

Let $\phi_{\mathrm{red}}$ denote the reduced instance with $m = |\phi_{\mathrm{red}}|$ constraints and variable set $X_{\mathrm{red}}$. For any assignment $\sigma$ to $X_{\mathrm{red}}$, extending by $0$ on removed variables satisfies $\mathrm{sat}(\phi, \sigma) = a + \mathrm{sat}(\phi_{\mathrm{red}}, \sigma)$, and $\mathrm{OPT}(\phi) = a + \mathrm{OPT}(\phi_{\mathrm{red}})$. If $\sigma^*$ satisfies $\mathrm{sat}(\phi_{\mathrm{red}}, \sigma^*) \ge (1 - \varepsilon)\mathrm{OPT}(\phi_{\mathrm{red}})$, then since $a \ge 0$ and $1 - \varepsilon \in (0, 1)$,
$$\mathrm{sat}(\phi, \sigma^*) = a + \mathrm{sat}(\phi_{\mathrm{red}}, \sigma^*) \ge a + (1 - \varepsilon)\mathrm{OPT}(\phi_{\mathrm{red}}) \ge (1 - \varepsilon)(a + \mathrm{OPT}(\phi_{\mathrm{red}})) = (1 - \varepsilon)\mathrm{OPT}(\phi).$$
(In particular, if $m = 0$ — which covers $|X| = 0$, $k = 0$ since no constraint with $1 \le t(C) \le |C|$ has arity $0$, and instances where all constraints are trivial or unsatisfiable — returning the all-zero assignment achieves the exact optimum $a = \mathrm{OPT}(\phi)$.)

Rename $\phi_{\mathrm{red}}, X_{\mathrm{red}}$ back to $\phi, X$, and let $k' := \mathrm{tw}(G^*_\phi) \le k$. We now have $m \ge 1$, $|X| \ge 1$, $k' \ge 1$ (since $G^*_\phi$ contains at least one edge), and every constraint $C \in \phi$ satisfies $1 \le t(C) \le |C| \le |X|$ and contains no variable both positively and negatively; in particular, every $C \in \phi$ is individually satisfiable. For simplicity write $k$ for $k'$.

*(Remark: since $\mathrm{OPT}(\phi_{\mathrm{red}}) = 0$ cannot occur when $m \ge 1$ and every constraint is individually satisfiable, we always have $\mathrm{OPT}(\phi_{\mathrm{red}}) \ge 1$; in the original instance, if $a > 0$ and all remaining constraints were stripped so $\mathrm{OPT}(\phi_{\mathrm{red}}) = 0$, the $m = 0$ branch already returns the exact optimum $a$.)*

---

### Step 1: Compressing a Tree Decomposition to $O(km)$ Bags

Compute an optimal width-$k$ tree decomposition $(T, \{X_t\}_{t \in V(T)})$ of $G^*_\phi$ in time $k^{O(k^3)}(|X| + m)$ (Bodlaender, *SIAM J. Comput.* **25**(6):1305–1317, 1996, DOI `10.1137/S0097539793251219`). Root $T$ at an arbitrary node $r_0$. For each $z \in X \cup \phi$, write $T_z := \{t \in V(T) : z \in X_t\}$, which is a nonempty connected subtree of $T$. For each constraint $C \in \phi$, define its **anchor** $t(C) \in T_C$ to be the unique node of $T_C$ closest to the root. Let $A := \{t(C) : C \in \phi\}$ be the set of anchor nodes ($1 \le |A| \le m$).

Maintain a **local variable pool** $X^{\mathrm{loc}}(t)$ at each surviving node $t$ (initially $X^{\mathrm{loc}}(t) = \emptyset$), and perform the following two reduction steps until neither applies:

- **Step A (Prune non-anchor degree-$1$ nodes):** While $|V(T)| > 1$ and there exists a node $u \notin A$ of degree $1$ with unique neighbor $v$: move every variable $x \in X_u \setminus X_v$ together with all variables in $X^{\mathrm{loc}}(u)$ into $X^{\mathrm{loc}}(v)$, delete $u$ from $T$, and if $u = r_0$, reroot $T$ at $v$.
- **Step B (Compress constant-constraint degree-$2$ nodes):** While there exists a non-root node $u \notin A$ of degree $2$ with parent $p$ and unique child $c$ satisfying $X_u \cap \phi = X_p \cap \phi = X_c \cap \phi$: move every variable $x \in X_u \setminus (X_p \cup X_c)$ together with all variables in $X^{\mathrm{loc}}(u)$ into $X^{\mathrm{loc}}(p)$, delete $u$, and add the edge $(p, c)$.

**Lemma 1 (Compression invariants and size bound).** *Steps A and B terminate in polynomial time, returning a rooted tree $T^*$ (root $r^*$) with bags $\{X_t\}_{t \in V(T^*)}$ and pairwise disjoint local pools $\{X^{\mathrm{loc}}(t)\}_{t \in V(T^*)}$ whose union $X_{\mathrm{loc}} := \bigcup_{t \in V(T^*)} X^{\mathrm{loc}}(t)$ is disjoint from $\bigcup_{t \in V(T^*)} (X_t \cap X)$, satisfying:*
1. *For every $t \in V(T^*)$, $|X_t| \le k + 1$ (hence $|X_t \cap X| \le k + 1$ and $|X_t \cap \phi| \le k + 1$).*
2. *For every $C \in \phi$, $T^*_C := \{t \in V(T^*) : C \in X_t\}$ is nonempty and connected, and its anchor remains $t(C)$.*
3. *The non-local variables $X \setminus X_{\mathrm{loc}}$ satisfy: for every $x \in X \setminus X_{\mathrm{loc}}$, $T^*_x := \{t \in V(T^*) : x \in X_t\}$ is nonempty and connected, and every incidence edge $(x, C)$ of $G^*_\phi$ is contained in some bag $X_t$ ($t \in V(T^*)$).*
4. *For every $t \in V(T^*)$ and every $x \in X^{\mathrm{loc}}(t)$, every constraint $C \in \phi$ containing $x$ lies in $X_t \cap \phi$.*
5. *$|V(T^*)| \le (4k + 8) m$.*

*Proof.* Each iteration strictly decreases $|V(T)|$, so the procedure terminates in polynomial time (at most $|V(T)|$ iterations, each checkable in polynomial time). Invariants (1)–(4) hold initially ($X_{\mathrm{loc}} = \emptyset$) and are preserved at every step:
- In **Step A**, let $u \notin A$ have unique neighbor $v$. We claim $X_u \cap \phi \subseteq X_v \cap \phi$. Indeed, take any $C \in X_u \cap \phi$: since $u \notin A$, we have $t(C) \neq u$. If $u \neq r_0$, then $v$ is the parent of $u$, so the path from $u$ to $t(C)$ passes through $v$; if $u = r_0$, then $v$ is the unique child of $r_0$, so the path from $u$ to $t(C)$ also passes through $v$. By connectedness of $T_C$, $C \in X_v$ in both cases. Thus deleting $u$ keeps every $T_C$ nonempty and connected with unchanged anchor $t(C)$ (and when $u = r_0$, rerooting at $v$ does not alter $t(C)$ because $v$ is already the unique neighbor of $r_0$ and lies on every path from $r_0$ to any other node). For any $x \in X_u \setminus X_v$, connectedness of $T_x$ gives $T_x = \{u\}$, so all neighbors of $x$ in $\phi$ lie in $X_u \cap \phi \subseteq X_v \cap \phi$; moving $x$ (and $X^{\mathrm{loc}}(u)$) to $X^{\mathrm{loc}}(v)$ preserves (3) and (4). For any $x \in X_u \cap X_v$, every neighbor $C \in X_u \cap \phi$ also lies in $X_v$, so every edge $(x, C)$ stays covered in $X_v$, and $T_x \setminus \{u\}$ remains nonempty and connected.
- In **Step B**, equality $X_u \cap \phi = X_p \cap \phi = X_c \cap \phi$ guarantees that removing $u$ and adding $(p, c)$ preserves connectedness of every $T_C$ and keeps all anchors unchanged (since $u \notin A$ and the ancestor relation among surviving nodes is unchanged). For any $x \in X_u \setminus (X_p \cup X_c)$, connectedness of $T_x$ gives $T_x = \{u\}$, so all neighbors of $x$ lie in $X_u \cap \phi = X_p \cap \phi$; moving $x$ and $X^{\mathrm{loc}}(u)$ to $X^{\mathrm{loc}}(p)$ preserves (4). For any $x \in X_u \cap X_p$ (resp. $x \in X_u \cap X_c$), every neighbor $C \in X_u \cap \phi$ lies in $X_p \cap \phi$ (resp. $X_c \cap \phi$), so every edge $(x, C)$ remains covered in $X_p$ (resp. $X_c$), and replacing $p - u - c$ by $p - c$ preserves connectivity of $T_x$.

For (5), if $|V(T^*)| = 1$, then $1 \le 4k + 8$ holds since $k, m \ge 1$. Otherwise $|V(T^*)| \ge 2$. By Step A, every leaf of $T^*$ belongs to $A$; letting $L$ be the set of leaves and $R$ the set of vertices of degree $\ge 3$, we have $2 \le |L| \le |A| \le m$, and since $\sum_{v \in V(T^*)} (\deg(v) - 2) = -2$, we have $|R| \le \sum_{v \in R}(\deg(v) - 2) = |L| - 2 \le m - 2$. Set $S := A \cup R \cup \{r^*\}$; then $|S| \le |A| + |R| + 1 \le 2m - 1$. Suppressing all nodes outside $S$ yields a tree on vertex set $S$ with $|S| - 1 \le 2m - 2$ edges. Each such edge corresponds to a maximal path $P = (u_0, u_1, \dots, u_\ell)$ in $T^*$ with $u_0, u_\ell \in S$ and all interior nodes $u_1, \dots, u_{\ell - 1}$ being degree-$2$, non-root, non-anchor nodes. Because $r^*, R \subseteq S$, we may orient $P$ strictly downward so that $u_{i-1}$ is the parent of $u_i$ for all $i \in \{1, \dots, \ell\}$. Because no interior node is an anchor,
$$X_{u_0} \cap \phi \supseteq X_{u_1} \cap \phi \supseteq \dots \supseteq X_{u_{\ell-1}} \cap \phi.$$
Since $|X_{u_0} \cap \phi| \le k + 1$, the set $J := \{i \in \{1, \dots, \ell - 1\} : X_{u_{i-1}} \cap \phi \supsetneq X_{u_i} \cap \phi\}$ satisfies $|J| \le k + 1$. By termination of Step B, no $i \in \{1, \dots, \ell - 1\}$ satisfies $X_{u_{i-1}} \cap \phi = X_{u_i} \cap \phi = X_{u_{i+1}} \cap \phi$, so every interior index $i \in \{1, \dots, \ell - 1\}$ satisfies $i \in J$, or $i + 1 \in J$, or $i = \ell - 1$ (since $X_{u_{\ell-1}} \cap \phi$ may differ from $X_{u_\ell} \cap \phi$ when $u_\ell \in A$). Hence $P$ has at most $2|J| + 1 \le 2k + 3$ interior nodes, and therefore
$$|V(T^*)| \le |S| + (|S| - 1)(2k + 3) \le (2m - 1) + (2m - 2)(2k + 3) = (4k + 8)m - (4k + 7) \le (4k + 8)m. \quad \square$$

---

### Step 2: Heavy-Constraint Deletion and Residue-Depth Slab Cut

Given any accuracy parameter $\delta \in (0, 1/4]$, define positive integers
$$H(\delta) := \left\lceil \frac{(k + 1)(4k + 8)}{\delta} \right\rceil, \qquad B(\delta) := \left\lceil \frac{H(\delta)}{\delta} \right\rceil.$$
Since $k \ge 1$ and $\delta \le 1/4$, we have $H(\delta) \ge 4 \cdot 2 \cdot 12 = 96$ and $B(\delta) \ge 4 \cdot 96 = 384 \ge 2$. Write $H = H(\delta)$ and $B = B(\delta)$.

1. **Heavy deletion:** Let $\mathcal{C}_{\mathrm{heavy}} := \{C \in \phi : |T^*_C| > H\}$. By Lemma 1(1) and (5),
   $$\sum_{C \in \phi} |T^*_C| = \sum_{t \in V(T^*)} |X_t \cap \phi| \le (k + 1)|V(T^*)| \le (k + 1)(4k + 8)m \le \delta H m.$$
   Hence $|\mathcal{C}_{\mathrm{heavy}}| \cdot H \le \sum_{C \in \mathcal{C}_{\mathrm{heavy}}} |T^*_C| \le \delta H m$, so $|\mathcal{C}_{\mathrm{heavy}}| \le \delta m$.

2. **Baker-style residue-depth cut:** Let $d(t)$ denote the depth of $t$ in $T^*$ ($d(r^*) = 0$). For each residue $r \in \{0, 1, \dots, B - 1\}$, define
   $$\mathcal{C}_r := \{C \in \phi \setminus \mathcal{C}_{\mathrm{heavy}} : \exists t \in T^*_C \text{ with } d(t) \equiv r \pmod B\}.$$
   Every $C \in \phi \setminus \mathcal{C}_{\mathrm{heavy}}$ lies in at most $H$ bags and hence contributes to at most $H$ distinct sets $\mathcal{C}_r$, so $\sum_{r=0}^{B-1} |\mathcal{C}_r| \le H |\phi \setminus \mathcal{C}_{\mathrm{heavy}}| \le Hm$. Selecting $r^*_{\mathrm{cut}} \in \arg\min_{0 \le r < B} |\mathcal{C}_r|$ yields
   $$|\mathcal{C}_{r^*_{\mathrm{cut}}}| \le \frac{Hm}{B} \le \delta m.$$
   *(For the edge case $m = 1$, we have $|V(T^*)| = 1$, $|T^*_{C_1}| = 1 \le H$, $d(r^*) = 0$, and $B \ge 384$, so choosing $r^*_{\mathrm{cut}} = 1$ gives $\mathcal{C}_{r^*_{\mathrm{cut}}} = \emptyset$ and $C_1$ survives.)*

3. Set $\phi' := \phi \setminus (\mathcal{C}_{\mathrm{heavy}} \cup \mathcal{C}_{r^*_{\mathrm{cut}}})$. Then $|\phi \setminus \phi'| \le 2\delta m$.

---

### Step 3: Bounded Constraint-Intersection Components and Contracted Tree

Define the **bag-intersection graph** $\mathcal{I}(\phi')$ on vertex set $\phi'$, placing an edge between $C_1, C_2 \in \phi'$ iff $T^*_{C_1} \cap T^*_{C_2} \neq \emptyset$. *(Crucially, adjacency is by shared **bag** in $T^*$, not merely shared variable: a high-fanout star of constraints $C_j$ living in distinct child bags $\{x_0, C_j\}$ below a hub bag $\{x_0\}$ splits into separate singleton components linked only through the adhesion $\{x_0\}$.)*

Let $\mathcal{K}_1, \dots, \mathcal{K}_q$ be the connected components of $\mathcal{I}(\phi')$. For each $i \in [q]$, define
$$T^*(\mathcal{K}_i) := \bigcup_{C \in \mathcal{K}_i} T^*_C, \qquad U_i := \bigcup_{t \in T^*(\mathcal{K}_i)} (X_t \cap X), \qquad L_i := \left\{x \in \bigcup_{t \in T^*(\mathcal{K}_i)} X^{\mathrm{loc}}(t) : x \text{ occurs in some } C \in \phi'\right\}.$$

**Lemma 2 (Component bounds and contracted tree).** *Set $\Delta_{\mathrm{br}} := (k + 1)(H - 1)$ and $M(k, \delta) := (k + 1)((k + 1)H)^B$. Then:*
1. *The subtrees $T^*(\mathcal{K}_1), \dots, T^*(\mathcal{K}_q)$ are nonempty, connected, and pairwise vertex-disjoint.*
2. *For every $i \in [q]$, $|T^*(\mathcal{K}_i)| \le ((k + 1)H)^B$, $|\mathcal{K}_i| \le M(k, \delta)$, and $|U_i| \le M(k, \delta)$.*
3. *For every $i \in [q]$ and every $C \in \mathcal{K}_i$, all variables occurring in $C$ belong to $U_i \cup L_i$. Moreover, $L_1, \dots, L_q$ are pairwise disjoint and disjoint from $U := \bigcup_{i=1}^q U_i$.*
4. *Contracting each subtree $T^*(\mathcal{K}_i)$ into a single super-node $v_i$ (and leaving each node $u \in V(T^*) \setminus \bigcup_{i=1}^q T^*(\mathcal{K}_i)$ as a singleton node) produces a tree $\mathcal{T}$. Defining $U_{v_i} := U_i$ and $U_u := X_u \cap X$ for singleton nodes $u$: (a) for every non-local variable $x \in X \setminus X_{\mathrm{loc}}$, the set $\{v \in V(\mathcal{T}) : x \in U_v\}$ induces a connected subtree of $\mathcal{T}$; and (b) for every edge $e = (v, w)$ of $\mathcal{T}$, arising from a unique bridge edge $(t, u)$ of $T^*$, the adhesion $S_{v, w} := U_v \cap U_w$ equals $(X_t \cap X_u) \cap X$ and has size at most $k + 1$.*

*Proof.* (1) Connectedness follows from Lemma 1(2) and the definition of $\mathcal{I}(\phi')$. If some bag $t$ lay in $T^*(\mathcal{K}_i) \cap T^*(\mathcal{K}_j)$, then $X_t$ would contain constraints from both $\mathcal{K}_i$ and $\mathcal{K}_j$, giving an edge in $\mathcal{I}(\phi')$ and contradicting $i \neq j$.

(2) By definition of $\mathcal{C}_{r^*_{\mathrm{cut}}}$, no node $t \in T^*(\mathcal{K}_i)$ satisfies $d(t) \equiv r^*_{\mathrm{cut}} \pmod B$. Because $T^*(\mathcal{K}_i)$ is connected in $T^*$, it has a unique highest node $t_0$ (of minimum depth), and the depths occurring in $T^*(\mathcal{K}_i)$ form a contiguous integer interval missing all multiples of $B$ shifted by $r^*_{\mathrm{cut}}$; hence every $t \in T^*(\mathcal{K}_i)$ is a descendant of $t_0$ with $d(t) - d(t_0) \le B - 2$. Now take any $t \in T^*(\mathcal{K}_i)$ and any child $t'$ of $t$ in $T^*$ that lies in $T^*(\mathcal{K}_i)$. Since removing the edge $(t, t')$ disconnects $t$ from $t'$ in the tree $T^*$, connectedness of $T^*(\mathcal{K}_i)$ forces some constraint $C \in \mathcal{K}_i$ to satisfy $\{t, t'\} \subseteq T^*_C$, i.e., $C \in X_t \cap X_{t'}$. Each constraint $C \in X_t \cap \phi'$ satisfies $|T^*_C| \le H$ and already contains $t$, so it appears in at most $H - 1$ children of $t$; since $|X_t \cap \phi'| \le k + 1$, node $t$ has at most $\Delta_{\mathrm{br}} = (k + 1)(H - 1)$ children in $T^*(\mathcal{K}_i)$. Using $k \ge 1, H \ge 96, B \ge 384$ (so $\Delta_{\mathrm{br}} \ge 190 \ge 2$ and $B \ge 2$),
$$|T^*(\mathcal{K}_i)| \le \sum_{j=0}^{B-2} \Delta_{\mathrm{br}}^j = \frac{\Delta_{\mathrm{br}}^{B-1} - 1}{\Delta_{\mathrm{br}} - 1} < \Delta_{\mathrm{br}}^{B-1} \le ((k + 1)H)^B.$$
Since every bag contains at most $k + 1$ constraints and at most $k + 1$ variables, both $|\mathcal{K}_i|$ and $|U_i|$ are at most $(k + 1)|T^*(\mathcal{K}_i)| \le M(k, \delta)$.

(3) Take $C \in \mathcal{K}_i$ and a variable $x$ occurring in $C$. If $x \in X \setminus X_{\mathrm{loc}}$, Lemma 1(3) gives a bag $t \in V(T^*)$ with $x, C \in X_t$, so $t \in T^*_C \subseteq T^*(\mathcal{K}_i)$ and hence $x \in U_i$. If $x \in X_{\mathrm{loc}}$, Lemma 1(4) places $x \in X^{\mathrm{loc}}(t)$ for a unique bag $t$ with $C \in X_t \cap \phi'$, so $t \in T^*_C \subseteq T^*(\mathcal{K}_i)$ and hence $x \in L_i$. Moreover, for any $x \in L_i$, all constraints of $\phi'$ containing $x$ lie in $X_t \cap \phi'$, so they share bag $t$ and therefore all belong to the same component $\mathcal{K}_i$. Disjointness of $L_1, \dots, L_q$ follows from (1) and the disjointness of $\{X^{\mathrm{loc}}(t)\}$; disjointness from $U \subseteq X \setminus X_{\mathrm{loc}}$ follows from Lemma 1.

(4) Contracting pairwise vertex-disjoint connected subtrees of a tree yields a tree $\mathcal{T}$. For any $x \in X \setminus X_{\mathrm{loc}}$, $\{v \in V(\mathcal{T}) : x \in U_v\}$ is the image of the connected subtree $T^*_x$ under the contraction map, hence connected. For any edge $e = (v, w)$ of $\mathcal{T}$ coming from the unique bridge edge $(t, u)$ of $T^*$ between the contracted preimages $\pi^{-1}(v)$ and $\pi^{-1}(w)$, connectedness of $T^*_x$ implies that $T^*_x$ intersects both $\pi^{-1}(v)$ and $\pi^{-1}(w)$ iff $T^*_x$ contains both $t$ and $u$; hence $U_v \cap U_w = (X_t \cap X_u) \cap X$, of size at most $|X_t \cap X| \le k + 1$. $\square$

---

### Step 4: Exact Bottom-Up Dynamic Programming on $\mathcal{T}$

Root $\mathcal{T}$ at the node (super-node or singleton) containing $r^*$. For each non-root node $v \in V(\mathcal{T})$ with parent $p = \mathrm{par}(v)$, let $S_{p, v} := U_p \cap U_v$ ($|S_{p, v}| \le k + 1$); at the root set $S_{\mathrm{par}(\mathrm{root}), \mathrm{root}} := \emptyset$. Write $\mathcal{C}_{\mathrm{sub}}(v)$ for the union of all components $\mathcal{K}_i$ whose super-node $v_i$ lies in the subtree of $\mathcal{T}$ rooted at $v$, and $X_{\mathrm{sub}}(v)$ for the union of all variables occurring in $\mathcal{C}_{\mathrm{sub}}(v)$ together with all $U_w$ in that subtree.

In bottom-up order on $\mathcal{T}$, for each node $v$ and each assignment $\sigma_0 : S_{\mathrm{par}(v), v} \to \{0, 1\}$, compute
$$F_v(\sigma_0) := \max_{\substack{\tau : X_{\mathrm{sub}}(v) \cup S_{\mathrm{par}(v), v} \to \{0, 1\} \\ \tau|_{S_{\mathrm{par}(v), v}} = \sigma_0}} \mathrm{sat}(\mathcal{C}_{\mathrm{sub}}(v), \tau).$$
To compute $F_v(\sigma_0)$ for all $\sigma_0$, iterate once over all truth assignments $\sigma : U_v \to \{0, 1\}$ (at most $2^M$ if $v = v_i$, at most $2^{k+1}$ if $v$ is a singleton); each $\sigma$ restricts to a unique $\sigma_0 = \sigma|_{S_{\mathrm{par}(v), v}}$ and contributes the candidate value
$$\mathrm{val}_v(\sigma) := \mathrm{loc}_v(\sigma) + \sum_{w \in \mathrm{children}_{\mathcal{T}}(v)} F_w\big(\sigma|_{S_{v, w}}\big),$$
where $\mathrm{loc}_v(\sigma) := 0$ if $v$ is a singleton, and if $v = v_i$ is a component super-node, $\mathrm{loc}_{v_i}(\sigma)$ is the exact maximum number of constraints in $\mathcal{K}_i$ satisfied by extending $\sigma$ to $L_i$. Update $F_v(\sigma|_{S_{\mathrm{par}(v), v}}) := \max(F_v(\sigma|_{S_{\mathrm{par}(v), v}}), \mathrm{val}_v(\sigma))$ (storing backpointers to the winning $\sigma$ and local assignment).

**Computing $\mathrm{loc}_{v_i}(\sigma)$ exactly via ILP (corrected VoR Theorem 11, p. 303).** Fix $\sigma : U_i \to \{0, 1\}$. For each constraint $C \in \mathcal{K}_i$, let $a_C(\sigma)$ be the number of literals in $C$ involving variables of $U_i$ that evaluate to $1$ under $\sigma$, let $C_{\mathrm{res}}$ be the remaining literals of $C$ (all involving variables of $L_i$, by Lemma 2(3)), and set $t'(C) := t(C) - a_C(\sigma)$.
- If $t'(C) \le 0$, then $C$ is satisfied for every extension to $L_i$; count it in $s_0(\sigma)$.
- If $t'(C) > |C_{\mathrm{res}}|$, then $C$ cannot be satisfied by any extension to $L_i$; discard it.
- Let $\mathcal{K}_i^{\mathrm{res}}$ be the remaining $M' \le |\mathcal{K}_i| \le M$ constraints (each satisfying $1 \le t'(C) \le |C_{\mathrm{res}}|$ and containing no variable both positively and negatively).

Iterate over all subsets $\mathcal{S} = \{C_1, \dots, C_r\} \subseteq \mathcal{K}_i^{\mathrm{res}}$ ($2^{M'} \le 2^M$ choices). If $\mathcal{S} = \emptyset$, it is trivially feasible. Otherwise, associate with each variable $x \in L_i$ its signed incidence vector $\mathbf{u}(x) \in \{-1, 0, 1\}^r$, where $u(x)_j = 1$ if $x$ occurs positively in $C_j$, $-1$ if negatively, and $0$ if absent. For each vector $\mathbf{u} \in \{-1, 0, 1\}^r \setminus \{\mathbf{0}\}$, let $B_{\mathbf{u}} := |\{x \in L_i : \mathbf{u}(x) = \mathbf{u}\}|$, and introduce an integer variable $\ell_{\mathbf{u}}$ (variables with $\mathbf{u}(x) = \mathbf{0}$ do not occur in $\mathcal{S}$ and may be assigned $0$). For each $j \in [r]$, let $n_j := |\{x \in L_i : u(x)_j = -1\}|$ be the number of negative literals in $(C_j)_{\mathrm{res}}$. Consider the ILP:
$$0 \le \ell_{\mathbf{u}} \le B_{\mathbf{u}} \quad \forall \mathbf{u} \in \{-1, 0, 1\}^r \setminus \{\mathbf{0}\},$$
$$\sum_{\substack{\mathbf{u} \in \{-1, 0, 1\}^r \setminus \{\mathbf{0}\} \\ u_j = 1}} \ell_{\mathbf{u}} \;+\; \left(n_j - \sum_{\substack{\mathbf{u} \in \{-1, 0, 1\}^r \setminus \{\mathbf{0}\} \\ u_j = -1}} \ell_{\mathbf{u}}\right) \;\ge\; t'(C_j) \qquad \forall j \in [r]. \tag{1}$$
*(Equivalently, $\sum_{u_j = 1} \ell_{\mathbf{u}} - \sum_{u_j = -1} \ell_{\mathbf{u}} \ge t'(C_j) - n_j$. This corrects the printed `-` typo in the `arXiv:1511.05546v2` full-version proof of VoR Theorem 11, p. 303.)*

**Equivalence of (1) with simultaneous satisfiability of $\mathcal{S}$.** Given a truth assignment $\tau : L_i \to \{0, 1\}$ satisfying all of $\mathcal{S}$, set $\ell_{\mathbf{u}} := |\{x \in L_i : \mathbf{u}(x) = \mathbf{u} \text{ and } \tau(x) = 1\}|$. Then $0 \le \ell_{\mathbf{u}} \le B_{\mathbf{u}}$; for each $j \in [r]$, the first sum in (1) counts positive literals of $(C_j)_{\mathrm{res}}$ set to $1$ by $\tau$, while $n_j - \sum_{u_j = -1} \ell_{\mathbf{u}}$ counts variables occurring negatively in $(C_j)_{\mathrm{res}}$ that are set to $0$ by $\tau$ (hence true negative literals), so their sum equals the exact number of true literals in $(C_j)_{\mathrm{res}}$ and is at least $t'(C_j)$. Conversely, given any integer solution $(\ell_{\mathbf{u}})$ to (1), for each $\mathbf{u} \neq \mathbf{0}$ set any $\ell_{\mathbf{u}}$ variables of type $\mathbf{u}$ to $1$ and the remaining $B_{\mathbf{u}} - \ell_{\mathbf{u}}$ to $0$ (and set type-$\mathbf{0}$ variables to $0$). Since each $x \in L_i$ has a unique vector $\mathbf{u}(x)$, the left-hand side of (1) again equals the exact number of true literals in $(C_j)_{\mathrm{res}}$, so every $C_j \in \mathcal{S}$ is satisfied.

Set $\mathrm{loc}_{v_i}(\sigma) := s_0(\sigma) + \max\{|\mathcal{S}| : \mathcal{S} \subseteq \mathcal{K}_i^{\mathrm{res}} \text{ with (1) feasible}\}$.

**Correctness of the DP.** By Lemma 2(3)–(4), for any node $v \in V(\mathcal{T})$ and any fixed assignment $\sigma : U_v \to \{0, 1\}$: (i) the sets $X_{\mathrm{sub}}(w) \setminus S_{v, w}$ for distinct children $w$ of $v$ are pairwise disjoint and disjoint from $U_v$ (by connectivity of each non-local subtree $\{z : x \in U_z\}$ and disjointness of local pools $L_i$); and (ii) if $v = v_i$, the local pool $L_i$ is disjoint from $U_v$ and from every child subtree. Hence the maximum over all extensions of $\sigma$ decomposes additively into $\mathrm{loc}_v(\sigma) + \sum_{w} F_w(\sigma|_{S_{v, w}})$. By induction bottom-up, $F_{\mathrm{root}}(\emptyset) = \mathrm{OPT}(\phi')$. Top-down backpointer traversal produces an assignment $\sigma^*$ on $U \cup \bigcup_{i=1}^q L_i$ (setting all remaining variables outside $U \cup \bigcup_{i=1}^q L_i$ arbitrarily to $0$) satisfying $\mathrm{sat}(\phi', \sigma^*) = \mathrm{OPT}(\phi')$.

**Running time.** Set $M := M(k, \delta)$. Note $|V(\mathcal{T})| \le |V(T^*)| \le (4k + 8)m$.
- Across all nodes $v \in V(\mathcal{T})$, there are at most $2^M |V(\mathcal{T})|$ outer iterations of $\sigma$, and summing child lookups over all $v$ takes $O(2^M \cdot k(k+2)m) = O(2^M k^2 m)$ time.
- Across all component super-nodes $v_i$ ($q \le m$) and all $\sigma : U_i \to \{0, 1\}$: constructing $\mathcal{K}_i^{\mathrm{res}}$ and enumerating $\mathcal{S} \subseteq \mathcal{K}_i^{\mathrm{res}}$ involves at most $q \cdot 2^M \cdot 2^M \le 4^M m$ ILP instances.
- Each ILP (1) has $p \le 3^M - 1 < 3^M$ integer variables, at most $2p + M$ linear inequalities, coefficients in $\{-1, 0, 1\}$, and right-hand sides in $[-|X|, |X|]$, so its encoding length is $L_{\mathrm{ILP}} = O(pM + (p + M)\log(|X| + 2)) = O(3^M (M + \log(|X| + 2)))$. By Lenstra's theorem (Lenstra, *Math. Oper. Res.* **8**(4):538–548, 1983, DOI `10.1287/moor.8.4.538`), feasibility is decided in time $p^{O(p^3)} \cdot \mathrm{poly}(L_{\mathrm{ILP}})$ (improved to $p^{O(p)} \cdot \mathrm{poly}(L_{\mathrm{ILP}})$ by Kannan, *Math. Oper. Res.* **12**(3):415–440, 1987, DOI `10.1287/moor.12.3.415`).
- Top-down reconstruction takes $O(N)$ time.

Altogether, Steps 1–4 run deterministically in time $g(k, \delta) \cdot \mathrm{poly}(N)$ for an explicit computable function $g$.

---

### Step 5: Linear Lower Bound on $\mathrm{OPT}(\phi)$ and Parameter Choice

We establish a computable constant $c(k) > 0$ such that $\mathrm{OPT}(\phi) \ge c(k) m$:
- **`MAX-MAJORITY-CSP`:** Take any assignment $\sigma : X \to \{0, 1\}$ and its bitwise negation $\bar{\sigma}$. For each constraint $C \in \phi$, if $\sigma$ sets $t$ literals of $C$ to $1$, then $\bar{\sigma}$ sets $|C| - t$ literals of $C$ to $1$. Since $2\max(t, |C| - t) \ge t + (|C| - t) = |C|$, we have $\max(t, |C| - t) \ge \lceil |C|/2 \rceil \ge \lfloor |C|/2 \rfloor$, so at least one of $\sigma, \bar{\sigma}$ satisfies $C$. Thus $\mathrm{sat}(\phi, \sigma) + \mathrm{sat}(\phi, \bar{\sigma}) \ge m$, giving $\mathrm{OPT}(\phi) \ge m/2$, and we set $c(k) := 1/2$.
- **`MAX-THRESHOLD-CSP` (general):** In the analysis (no extra algorithmic work is needed), consider applying Steps 2–3 to $T^*$ with fixed $\delta_0 = 1/4$, obtaining $H_0 := H(1/4)$, $B_0 := B(1/4)$, $M_0 := M(k, 1/4)$, and a sub-CSP $\phi'_0 \subseteq \phi$ with $|\phi'_0| \ge m - 2(\tfrac{1}{4})m = m/2$, partitioned into components $\mathcal{K}_1, \dots, \mathcal{K}_{q_0}$ satisfying $|\mathcal{K}_i| \le M_0$ and $|U_i| \le M_0$. Then $m/2 \le \sum_{i=1}^{q_0} |\mathcal{K}_i| \le q_0 M_0$, so $q_0 \ge m / (2 M_0)$. Draw a uniformly random assignment $\sigma : U^{(0)} \to \{0, 1\}$ on the non-local variables $U^{(0)} := \bigcup_{i=1}^{q_0} U_i$ (setting variables outside $U^{(0)} \cup \bigcup_{i=1}^{q_0} L_i^{(0)}$ to $0$). For each $i \in [q_0]$, pick one constraint $C_i \in \mathcal{K}_i$; since $1 \le t(C_i) \le |C_i|$ and $C_i$ has no complementary literal pair, there exists a truth assignment $\tau_i$ to $\mathrm{var}(C_i)$ satisfying $C_i$. By Lemma 2(3), $\mathrm{var}(C_i) \subseteq U_i \cup L_i^{(0)}$, and the local pools $L_1^{(0)}, \dots, L_{q_0}^{(0)}$ are pairwise disjoint and disjoint from $U^{(0)}$; therefore, given $\sigma$, we may independently set each $x \in L_i^{(0)} \cap \mathrm{var}(C_i)$ to $\tau_i(x)$ (and remaining variables of $L_i^{(0)}$ to $0$). Constraint $C_i$ is then satisfied whenever $\sigma|_{U_i \cap \mathrm{var}(C_i)} = \tau_i|_{U_i \cap \mathrm{var}(C_i)}$, which happens with probability $2^{-|U_i \cap \mathrm{var}(C_i)|} \ge 2^{-|U_i|} \ge 2^{-M_0}$. By linearity of expectation,
  $$\mathbb{E}_\sigma\big[\mathrm{sat}(\phi'_0, \widehat{\sigma})\big] \ge \sum_{i=1}^{q_0} 2^{-M_0} = q_0 \cdot 2^{-M_0} \ge \frac{m}{2 M_0 2^{M_0}} =: c(k) \cdot m,$$
  where $\widehat{\sigma}$ denotes the completion of $\sigma$ obtained by setting each $L_i^{(0)} \cap \mathrm{var}(C_i)$ according to $\tau_i$ and all remaining variables to $0$.
  Hence there exists an assignment satisfying at least $c(k) m$ constraints of $\phi'_0$, so $\mathrm{OPT}(\phi) \ge \mathrm{OPT}(\phi'_0) \ge c(k) m$.

**Conclusion.** Run Steps 2–4 with $\delta := \frac{\varepsilon \cdot c(k)}{2} \in (0, 1/4]$. Since $|\phi \setminus \phi'| \le 2\delta m = \varepsilon c(k) m \le \varepsilon \mathrm{OPT}(\phi)$, the reconstructed assignment $\sigma^*$ satisfies
$$\mathrm{sat}(\phi, \sigma^*) \ge \mathrm{sat}(\phi', \sigma^*) = \mathrm{OPT}(\phi') \ge \mathrm{OPT}(\phi) - |\phi \setminus \phi'| \ge (1 - \varepsilon)\mathrm{OPT}(\phi),$$
and the total running time is $k^{O(k^3)}(|X| + m) + g(k, \varepsilon c(k)/2) \cdot \mathrm{poly}(N) = f(k, \varepsilon) \cdot \mathrm{poly}(N)$ for a computable function $f$. $\square$

---

## References

- H. L. Bodlaender, *A Linear-Time Algorithm for Finding Tree-Decompositions of Small Treewidth*, *SIAM J. Comput.* **25**(6), pp. 1305–1317, 1996, DOI `10.1137/S0097539793251219`.
- H. Dell, E. J. Kim, M. Lampis, V. Mitsou, and T. Mömke, *Complexity and Approximability of Parameterized MAX-CSPs*, *IPEC 2015*, LIPIcs **43**, pp. 294–306, DOI `10.4230/LIPIcs.IPEC.2015.294` (preprint `arXiv:1511.05546v2`; journal version *Algorithmica* **79**(1), pp. 230–250, 2017, DOI `10.1007/s00453-017-0310-8`).
- R. Kannan, *Minkowski's Convex Body Theorem and Integer Programming*, *Math. Oper. Res.* **12**(3), pp. 415–440, 1987, DOI `10.1287/moor.12.3.415`.
- H. W. Lenstra Jr., *Integer Programming with a Fixed Number of Variables*, *Math. Oper. Res.* **8**(4), pp. 538–548, 1983, DOI `10.1287/moor.8.4.538`.
