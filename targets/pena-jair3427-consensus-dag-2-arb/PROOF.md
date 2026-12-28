# Proof: `CONSENSUS` for Two DAGs ($m = 2$) is $\mathrm{NP}$-Complete

**Target:** `pena-jair3427-consensus-dag-2-arb`
**Source:** José M. Peña, *Finding Consensus Bayesian Network Structures*, *Journal of Artificial Intelligence Research* **42** (2011), 661–687 (`doi:10.1613/jair.3427`, `jair:10736/25644`, `arXiv:1101.1715v4`), Section 3 (p. 669 / PDF p. 9).
**Answer:** **YES (for the two-DAG question):** `CONSENSUS` remains **$\mathrm{NP}$-complete** when restricted to **$m = 2$** input DAGs.

> **Scope note on the compound wording of p. 669:** Peña (2011, p. 669) asks *"whether `CONSENSUS` remains NP-hard when the number of DAGs to consensuate is two and/or the number of states of each random variable in $\mathbf{V}_L$ is arbitrary."* This proof settles the **two-DAG ($m = 2$)** restriction in the affirmative (using Peña's prescribed state counts $r_v \in \{2, 3, 9\}$). It does **not** settle the arbitrary-variable-cardinality restriction (e.g., uniform binary $r_v = 2$ for all variables).

---

## 1. Exact Problem Statement

Following Section 3 (pp. 665–669) of Peña (2011):

- For a DAG $G = (\mathbf{V}, A_G)$, let $I(G)$ denote the set of conditional independence statements ($d$-separations) $X \perp_G Y \mid Z$ induced by $G$.
- Each variable $v \in \mathbf{V}$ has a prescribed number of states $r_v \in \mathbb{Z}_{\ge 2}$. The **number of parameters** associated with $G$ is
  $$\mathrm{params}(G) := \sum_{v \in \mathbf{V}} p_G(v), \qquad p_G(v) := (r_v - 1) \prod_{u \in \mathrm{Pa}_G(v)} r_u,$$
  where $\mathrm{Pa}_G(v) := \{u \in \mathbf{V} : (u, v) \in A_G\}$ (with the empty product equal to $1$).
- **`2-CONSENSUS` (`CONSENSUS` restricted to $m = 2$ DAGs):**
  - **Instance:** Two DAGs $G^1, G^2$ over a finite set $\mathbf{V}$ of random variables (with state counts $r_v \ge 2$) and a positive integer $d$.
  - **Question:** Does there exist a DAG $C$ over $\mathbf{V}$ such that $I(C) \subseteq I(G^1) \cap I(G^2)$ and $\mathrm{params}(C) \le d$?

**Theorem 1.** *`2-CONSENSUS` is $\mathrm{NP}$-complete (even with all variable state counts $r_v \in \{2, 3, 9\}$).*

The proof is completely self-contained from `FEEDBACK ARC SET` on simple directed graphs of maximum total degree at most $3$ (Gavril, 1977; Garey & Johnson, 1979), without needing Chickering et al.'s (2004) intermediate `LEARN` problem or latent variables $H_{ij}$.

---

## 2. Membership in $\mathrm{NP}$

Membership in $\mathrm{NP}$ follows directly from Peña (2011, Theorem 3, p. 669): given a candidate DAG $C$ over $\mathbf{V}$ and a topological ordering $\alpha$ consistent with $C$, we have $I(C) \subseteq I(G^1) \cap I(G^2)$ iff every causal-list statement $v \perp_{G^i} \mathrm{Pre}_\alpha(v) \setminus \mathrm{Pa}_C(v) \mid \mathrm{Pa}_C(v)$ holds for all $v \in \mathbf{V}$ and $i \in \{1, 2\}$ (since $I(G^1) \cap I(G^2)$ is a graphoid). Each $d$-separation check runs in linear time (Geiger, Verma, & Pearl, 1990), and $\mathrm{params}(C) \le d$ is checked in polynomial time (with $r_v \in \{2, 3, 9\}$, each product has $O(|\mathbf{V}|)$ bits).

---

## 3. Preliminary Lemmas

**Lemma 1 (Induced-subgraph monotonicity of $d$-separation).** *Let $G = (\mathbf{V}, A_G)$ be a DAG, let $S \subseteq \mathbf{V}$, and let $G[S]$ be the induced subgraph of $G$ on $S$. For all distinct $x, y \in S$ and all $Z \subseteq \mathbf{V} \setminus \{x, y\}$,*
$$x \perp_G y \mid Z \implies x \perp_{G[S]} y \mid (Z \cap S).$$

*Proof.* Contrapositively, let $P$ be a path between $x$ and $y$ in $G[S]$ that is active given $Z \cap S$. Then $P$ is also a path in $G$. Every non-collider on $P$ lies in $S \setminus (Z \cap S) = S \setminus Z$, hence outside $Z$. Every collider $w$ on $P$ has a descendant (possibly $w$ itself) in $Z \cap S \subseteq Z$ within $G[S]$, hence also within $G$. Thus $P$ is active in $G$ given $Z$. $\square$

**Corollary 1 (Local forced adjacency).** *Suppose $G^1, G^2, C$ are DAGs over $\mathbf{V}$ with $I(C) \subseteq I(G^1) \cap I(G^2)$. Let $S \subseteq \mathbf{V}$ and $x, y \in S$ be distinct. If no $Z' \subseteq S \setminus \{x, y\}$ simultaneously satisfies $x \perp_{C[S]} y \mid Z'$, $x \perp_{G^1[S]} y \mid Z'$, and $x \perp_{G^2[S]} y \mid Z'$, then $x$ and $y$ must be adjacent in $C$.*

*Proof.* If $x$ and $y$ were non-adjacent in $C$, let $\alpha$ be a topological ordering of $C$; assuming w.l.o.g. $x$ precedes $y$ in $\alpha$, the local Markov property gives $x \perp_C y \mid \mathrm{Pa}_C(y)$. Since $I(C) \subseteq I(G^1) \cap I(G^2)$, we also have $x \perp_{G^1} y \mid \mathrm{Pa}_C(y)$ and $x \perp_{G^2} y \mid \mathrm{Pa}_C(y)$. Applying Lemma 1 with $Z = \mathrm{Pa}_C(y)$ and $Z' = Z \cap S$ yields a contradiction. $\square$

**Lemma 2 (Covered arc reversal, Chickering 1995, Thm. 2).** *Let $G$ be a DAG and let $u \to v$ be a **covered arc**, meaning $\mathrm{Pa}_G(v) = \mathrm{Pa}_G(u) \cup \{u\}$. Replacing $u \to v$ by $v \to u$ produces a DAG $G'$ with $I(G') = I(G)$.*

*Proof.* Let $P := \mathrm{Pa}_G(u) = \mathrm{Pa}_G(v) \setminus \{u\}$. If $G'$ had a directed cycle, $G$ would contain a directed path $u \to w \to \cdots \to p \to v$ with $p \in P$; since $p \in \mathrm{Pa}_G(u)$, this forms a cycle $u \to w \to \cdots \to p \to u$ in $G$, a contradiction. Thus $G'$ is a DAG with the same skeleton as $G$. Moreover, $G$ and $G'$ have the exact same v-structures (immoralities): any pair $\{x, y\}$ of parents of $v$ in $G$ containing $u$ has its other member in $P = \mathrm{Pa}_G(u)$ (hence adjacent to $u$); any pair $\{x, y\} \subseteq P$ stays a v-structure at $v$ in $G'$ iff it was one in $G$; and any pair $\{x, v\}$ of parents of $u$ in $G'$ satisfies $x \in P = \mathrm{Pa}_G(v) \setminus \{u\}$ (hence adjacent to $v$). Two DAGs with the same skeleton and v-structures are $I$-equivalent (Verma & Pearl, 1990). $\square$

Also note that if $H$ and $H'$ are DAGs over $\mathbf{V}$ with $A_H \subseteq A_{H'}$, then $I(H') \subseteq I(H)$ (every path active in $H$ given $Z$ remains active in $H'$ given $Z$).

---

## 4. Polynomial-Time Reduction from Degree-3 `FEEDBACK ARC SET`

Let $(F, k)$ be an instance of `FEEDBACK ARC SET` where $F = (V_F, A_F)$ is a simple directed graph (no self-loops, no parallel arcs; anti-parallel pairs $(i, j), (j, i)$ are allowed) with total degree $\deg_F(v) := \mathrm{in}_F(v) + \mathrm{out}_F(v) \le 3$ for every $v \in V_F$ (NP-complete by Gavril, 1977; Garey & Johnson, 1979). If $|A_F| = 0$ or $k \ge |A_F|$, output a trivial fixed-size yes-instance (two binary variables with $G^1 = G^2 = \{X \to Y\}$, $d = 3$). Assume henceforth $0 \le k < |A_F|$.

Using the same variable set $\mathbf{V}_L$, state counts, and base DAG $C^1$ as Peña (2011, p. 666):

- Start with $\mathbf{V}_L$ containing one variable $V_i$ (with $r_{V_i} = 9$) for each vertex $i \in V_F$.
- For each directed arc $e = (i, j) \in A_F$, add seven private internal variables
  $$I_e := \{A_e, B_e, C_e, D_e, E_e, F_e, G_e\}$$
  with state counts $r_{A_e} = r_{D_e} = r_{G_e} = 9$, $r_{B_e} = r_{E_e} = r_{F_e} = 2$, and $r_{C_e} = 3$.
- Define the base DAG $C^1$ over $\mathbf{V}_L$ by placing, for each $e = (i, j) \in A_F$, the seven arcs
  $$A_e \to B_e,\quad V_i \to B_e,\quad B_e \to C_e,\quad D_e \to E_e,\quad G_e \to E_e,\quad E_e \to F_e,\quad F_e \to V_j.$$
- Define the **two** input DAGs $G^1, G^2$ over $\mathbf{V}_L$ by modifying each edge component $e = (i, j) \in A_F$ of $C^1$ as follows:
  - **$G^1$:** omit $E_e \to F_e$ and add $F_e \to C_e$:
    $$A_e \to B_e,\quad V_i \to B_e,\quad B_e \to C_e,\quad F_e \to C_e,\quad D_e \to E_e,\quad G_e \to E_e,\quad F_e \to V_j.$$
  - **$G^2$:** omit $B_e \to C_e$ and add $C_e \to F_e$:
    $$A_e \to B_e,\quad V_i \to B_e,\quad D_e \to E_e,\quad G_e \to E_e,\quad E_e \to F_e,\quad C_e \to F_e,\quad F_e \to V_j.$$
- Define the positive integer budget
  $$d := \mathrm{params}(C^1) + 10 |A_F| + 2k.$$

Both $G^1$ and $G^2$ are **DAGs** for every simple digraph $F$:
- In $G^1$, every directed path has length at most $3$ (the only nodes with both incoming and outgoing arcs are $V_i$, whose parents are $F_{hi}$ and children are $B_{ij}$, and $B_{ij}$, whose only child is the sink $C_{ij}$; all $F_{ij}$ have in-degree $0$ and all $C_{ij}, E_{ij}$ have out-degree $0$).
- In $G^2$, every directed path has length at most $3$ (the only nodes with both incoming and outgoing arcs are $E_{ij}$, whose parents are roots $D_{ij}, G_{ij}$, and $F_{ij}$, whose only child is $V_j$; all $V_j$ have only sink children $B_{jk}$, and all $B_{ij}$ have out-degree $0$).

Notice also that $|\mathbf{V}_L| = |V_F| + 7|A_F|$, $|A_{G^1}| = |A_{G^2}| = 7|A_F|$, and $\mathrm{params}(C^1) = 192|A_F| + \sum_{v \in V_F} 8 \cdot 2^{\mathrm{in}_F(v)}$ (since $p_{C^1}(A_e) = p_{C^1}(D_e) = p_{C^1}(G_e) = 8$, $p_{C^1}(B_e) = p_{C^1}(E_e) = 81$, $p_{C^1}(C_e) = 4$, $p_{C^1}(F_e) = 2$, summing to $192$, and $p_{C^1}(V_j) = 8 \cdot 2^{\mathrm{in}_F(j)}$). Clearly $(G^1, G^2, d)$ is constructed in polynomial time and $d > 0$.

For any acyclic subset $Y \subseteq A_F$ (with complement $B := A_F \setminus Y$, a feedback arc set of $F$), define the canonical DAG $C^0(Y)$ over $\mathbf{V}_L$ by starting from $C^1$ and adding:
- for each $e \in Y$: the arcs $B_e \to F_e$ and $C_e \to F_e$ (increasing $p(F_e)$ from $2$ to $1 \cdot 2 \cdot 2 \cdot 3 = 12$, i.e., **$\Delta_{C^0}(e) = +10$**);
- for each $e \in B$: the arcs $E_e \to C_e$ and $F_e \to C_e$ (increasing $p(C_e)$ from $4$ to $2 \cdot 2 \cdot 2 \cdot 2 = 16$, i.e., **$\Delta_{C^0}(e) = +12$**).

Thus
$$\mathrm{params}(C^0(Y)) = \mathrm{params}(C^1) + 10 |Y| + 12 |B| = \mathrm{params}(C^1) + 10 |A_F| + 2|B|.$$

Moreover, $C^0(Y)$ is a **DAG**: roots $A_e, D_e, G_e$ cannot lie on any cycle; for $e \in B$, $C_e$ is a sink and $B_e$ only enters $C_e$, so no directed path crosses from $V_i$ to $V_j$ through $I_e$ (nor from $V_j$ to $V_i$, since $F_e$ only leaves to $C_e, V_j$); for $e \in Y$, every directed path through $I_e$ connecting two vertices of $V_F$ goes from $V_i$ to $V_j$. Hence any cycle in $C^0(Y)$ would project to a directed cycle in $(V_F, Y)$, contradicting acyclicity of $Y$.

---

## 5. Proof of Correctness

### Forward direction: $(F, k) \in \mathrm{FAS} \implies (G^1, G^2, d) \in \mathrm{2\text{-}CONSENSUS}$

Let $B \subseteq A_F$ be a feedback arc set of $F$ with $|B| \le k$, and let $Y := A_F \setminus B$ (acyclic). Set $C := C^0(Y)$. Then $C$ is a DAG with
$$\mathrm{params}(C) = \mathrm{params}(C^1) + 10|A_F| + 2|B| \le \mathrm{params}(C^1) + 10|A_F| + 2k = d.$$
We show $I(C) \subseteq I(G^1)$ and $I(C) \subseteq I(G^2)$ by covered arc reversals and arc additions (Lemma 2):

1. **$I(C) \subseteq I(G^1)$:**
   - Start from $G^1$ and add $B_e \to F_e$ for every $e \in Y$, obtaining $H_1$. In $H_1$, all $A_e, D_e, G_e$ and all $F_e$ ($e \in B$) have in-degree $0$, while all $C_e, E_e$ have out-degree $0$; the remaining arcs are $V_i \to B_{ij}$, $B_{ij} \to F_{ij}$ ($(i,j) \in Y$), and $F_{ij} \to V_j$. Any cycle in $H_1$ would thus yield a directed cycle in $(V_F, Y)$, impossible. Hence $H_1$ is a DAG and $I(H_1) \subseteq I(G^1)$.
   - For each $e \in Y$ sequentially, in the current DAG we have $\mathrm{Pa}(F_e) = \{B_e\}$ and $\mathrm{Pa}(C_e) = \{B_e, F_e\}$ (since $E_e \to F_e$ is absent in $G^1$, and no step touches another edge component's internal nodes). Thus $F_e \to C_e$ is a covered arc. Reversing $F_e \to C_e$ to $C_e \to F_e$ for all $e \in Y$ yields a DAG $H_2$ with $I(H_2) = I(H_1) \subseteq I(G^1)$ (Lemma 2).
   - Adding $\{E_e \to F_e : e \in A_F\} \cup \{E_e \to C_e : e \in B\}$ to $H_2$ yields exactly $C^0(Y)$ (a DAG), so $I(C^0(Y)) \subseteq I(H_2) \subseteq I(G^1)$.

2. **$I(C) \subseteq I(G^2)$:**
   - Start from $G^2$ and add $E_e \to C_e$ for every $e \in B$, obtaining $K_1$. In $K_1$, all $A_e, D_e, G_e$ and all $C_e$ ($e \in Y$) have in-degree $0$, and all $B_e$ have out-degree $0$; remaining arcs are $E_e \to C_e$ ($e \in B$), $E_e \to F_e$, $C_e \to F_e$, $F_e \to V_j$, and $V_i \to B_{ij}$ (with $B_{ij}$ a sink). Thus every directed path has length at most $4$ and $K_1$ is a DAG, giving $I(K_1) \subseteq I(G^2)$.
   - For each $e \in B$ sequentially, we have $\mathrm{Pa}(C_e) = \{E_e\}$ and $\mathrm{Pa}(F_e) = \{E_e, C_e\}$ (since $B_e \to C_e$ is absent in $G^2$, and components' internal nodes are disjoint). Thus $C_e \to F_e$ is a covered arc. Reversing $C_e \to F_e$ to $F_e \to C_e$ for all $e \in B$ yields a DAG $K_2$ with $I(K_2) = I(K_1) \subseteq I(G^2)$ (Lemma 2).
   - Adding $\{B_e \to C_e : e \in A_F\} \cup \{B_e \to F_e : e \in Y\}$ to $K_2$ yields exactly $C^0(Y)$ (a DAG), so $I(C^0(Y)) \subseteq I(K_2) \subseteq I(G^2)$.

Hence $(G^1, G^2, d)$ is a yes-instance of `2-CONSENSUS`.

---

### Reverse direction: $(G^1, G^2, d) \in \mathrm{2\text{-}CONSENSUS} \implies (F, k) \in \mathrm{FAS}$

Let $C$ be any DAG over $\mathbf{V}_L$ with $I(C) \subseteq I(G^1) \cap I(G^2)$ and $\mathrm{params}(C) \le d$. Define
$$Y := \{(i, j) \in A_F : \text{there is a directed path from } V_i \text{ to } V_j \text{ in } C\}, \qquad B := A_F \setminus Y.$$
Because $C$ is acyclic, $(V_F, Y)$ is acyclic, so $B$ is a feedback arc set of $F$. Set $C^0 := C^0(Y)$. Since $\mathrm{params}(C^0) = \mathrm{params}(C^1) + 10|A_F| + 2|B|$ and $d = \mathrm{params}(C^1) + 10|A_F| + 2k$, it suffices to prove
$$\mathrm{params}(C^0) \le \mathrm{params}(C),$$
which immediately gives $2|B| \le 2k$, i.e., $|B| \le k$.

#### Step 1: Forced skeleton of $C$

Every arc $(x, y)$ of $C^1$ appears in $G^1$ or $G^2$ (in fact all except $E_e \to F_e$ appear in $G^1$, and $E_e \to F_e$ appears in $G^2$), and the pair $\{C_e, F_e\}$ is adjacent in both $G^1$ and $G^2$. Applying Corollary 1 with $S = \{x, y\}$, $x$ and $y$ cannot be $d$-separated by any $Z' = \emptyset$ in both $G^1$ and $G^2$. Therefore the skeleton of $C$ contains:
- all seven undirected edges of $C^1$ on every edge component $e = (i, j) \in A_F$, and
- the undirected edge $\{C_e, F_e\}$ on every edge component $e \in A_F$.

#### Step 2: Partition into vertex-disjoint edge halves and local excess bounds

For each arc $e = (i, j) \in A_F$, split its seven internal nodes into two disjoint sets:
$$H_{\mathrm{out}}(e) := \{A_e, B_e, C_e\} \quad (\text{charged to } V_i), \qquad H_{\mathrm{in}}(e) := \{D_e, G_e, E_e, F_e\} \quad (\text{charged to } V_j),$$
and consider the two induced subgraphs on
$$S_{\mathrm{out}}(e) := \{V_i\} \cup H_{\mathrm{out}}(e) \quad (r = (9, 2, 3, 9)), \qquad S_{\mathrm{in}}(e) := \{V_j\} \cup H_{\mathrm{in}}(e) \quad (r = (9, 9, 2, 2, 9)).$$
Because $F$ has no self-loops ($V_i \neq V_j$) and the sets $I_e$ are pairwise disjoint across distinct arcs $e \in A_F$ (even for anti-parallel pairs $(i, j), (j, i)$), the restrictions of $G^1$ and $G^2$ to these sets are exactly:
- $G^1[S_{\mathrm{out}}(e)] = \{A_e \to B_e,\, V_i \to B_e,\, B_e \to C_e\}$, $G^2[S_{\mathrm{out}}(e)] = \{A_e \to B_e,\, V_i \to B_e\}$;
- $G^1[S_{\mathrm{in}}(e)] = \{D_e \to E_e,\, G_e \to E_e,\, F_e \to V_j\}$, $G^2[S_{\mathrm{in}}(e)] = \{D_e \to E_e,\, G_e \to E_e,\, E_e \to F_e,\, F_e \to V_j\}$.

Define the local parent multiplier and internal excess of each half in $C$:
$$m_{\mathrm{out}}(e) := \prod_{u \in \mathrm{Pa}_C(V_i) \cap H_{\mathrm{out}}(e)} r_u, \qquad \Delta_{\mathrm{out}}(e) := \sum_{v \in H_{\mathrm{out}}(e)} \bigl(p_{C[S_{\mathrm{out}}(e)]}(v) - p_{C^1}(v)\bigr),$$
$$m_{\mathrm{in}}(e) := \prod_{u \in \mathrm{Pa}_C(V_j) \cap H_{\mathrm{in}}(e)} r_u, \qquad \Delta_{\mathrm{in}}(e) := \sum_{v \in H_{\mathrm{in}}(e)} \bigl(p_{C[S_{\mathrm{in}}(e)]}(v) - p_{C^1}(v)\bigr).$$
(Note that $p_{C^1}$ summed over $H_{\mathrm{out}}(e)$ is $8 + 81 + 4 = 93$, and summed over $H_{\mathrm{in}}(e)$ is $8 + 8 + 81 + 2 = 99$.)

Call $e$ **out-deviating** ($e \in \mathrm{DEV}_{\mathrm{out}}$) if $C[S_{\mathrm{out}}(e)] \neq C^1[S_{\mathrm{out}}(e)]$, and **in-deviating** ($e \in \mathrm{DEV}_{\mathrm{in}}$) if $C[S_{\mathrm{in}}(e)] \neq C^1[S_{\mathrm{in}}(e)]$.

**Lemma 3 (Exhaustive local bounds on $S_{\mathrm{out}}(e)$ and $S_{\mathrm{in}}(e)$).** *For every DAG $C$ satisfying $I(C) \subseteq I(G^1) \cap I(G^2)$ and every $e \in A_F$:*

1. *For $S_{\mathrm{out}}(e)$ (base cost $93$), one of the following holds:*
   - *$e \notin \mathrm{DEV}_{\mathrm{out}}$: $m_{\mathrm{out}}(e) = 1$, $\Delta_{\mathrm{out}}(e) = 0$.*
   - *$e \in \mathrm{DEV}_{\mathrm{out}}$: $(m_{\mathrm{out}}(e), \Delta_{\mathrm{out}}(e))$ is dominated (meaning $\ge$ in both coordinates) by one of*
     $$(1,\, 32),\quad (2,\, 56),\quad (3,\, 80),\quad (9,\, 0),\quad (18,\, -72),\quad (27,\, 176).$$
     *(In fact, every proper single-arc DAG supergraph of $C^1[S_{\mathrm{out}}(e)]$ achieves $(m_{\mathrm{out}}, \Delta_{\mathrm{out}}) \in \{(1, 32), (1, 64), (9, 0)\}$ — adding $A_e \to C_e$ or $V_i \to C_e$ raises $p(C_e)$ from $4$ to $2 \cdot 2 \cdot 9 = 36$, i.e. $+32$, adding $V_i \to A_e$ raises $p(A_e)$ from $8$ to $72$, and adding $A_e \to V_i$ gives $(9, 0)$ — while every alternative orientation of $\{A_e - B_e, V_i - B_e, B_e - C_e\}$ satisfies one of $(1, 64), (2, 56), (3, 80), (18, -72), (27, 176)$.)*

2. *For $S_{\mathrm{in}}(e)$ (base cost $99$), one of the following holds:*
   - *$e \notin \mathrm{DEV}_{\mathrm{in}}$: $m_{\mathrm{in}}(e) = 2$, $\Delta_{\mathrm{in}}(e) = 0$.*
   - *$e \in \mathrm{DEV}_{\mathrm{in}}$: $(m_{\mathrm{in}}(e), \Delta_{\mathrm{in}}(e))$ is dominated by one of*
     $$(1,\, 72),\quad (2,\, 16),\quad (4,\, 0),\quad (9,\, 152),\quad (18,\, 0),\quad (81,\, 664).$$
     *(In fact, every proper single-arc DAG supergraph of $C^1[S_{\mathrm{in}}(e)]$ achieves $(m_{\mathrm{in}}, \Delta_{\mathrm{in}}) \in \{(2, 16), (2, 64), (4, 0), (18, 0)\}$ — adding $E_e \to V_j$ yields $(4, 0)$ and adding $D_e \to V_j$ or $G_e \to V_j$ yields $(18, 0)$, while every alternative orientation satisfies one of $(1, 72), (2, 16), (9, 152), (81, 664)$.)*

*Proof.* By Corollary 1, for every orientation of the forced skeleton ($3$ edges on $S_{\mathrm{out}}(e)$, $4$ edges on $S_{\mathrm{in}}(e)$), any pair $\{x, y\}$ failing local $d$-separability in $G^1[S] \cap G^2[S]$ must be adjacent in $C[S]$. Branching on both orientations of every such forced pair (acyclic extensions only) visits a subgraph $D \subseteq C[S]$ satisfying Corollary 1; since adding arcs to a DAG never decreases any $p(v)$ or parent multiplier, $\Delta(C[S]) \ge \Delta(D)$ and $m(C[S]) \ge m(D)$ (and if $D = C^1[S]$ yet $C[S] \supsetneq C^1[S]$, then $C[S]$ contains at least one single-arc acyclic supergraph of $C^1[S]$, which yields $(m_{\mathrm{out}}, \Delta_{\mathrm{out}}) \in \{(1, 32), (1, 64), (9, 0)\}$ on $S_{\mathrm{out}}(e)$ or $(m_{\mathrm{in}}, \Delta_{\mathrm{in}}) \in \{(2, 16), (2, 64), (4, 0), (18, 0)\}$ on $S_{\mathrm{in}}(e)$). Exhaustive enumeration of all acyclic forced-adjacency closures and all single-arc acyclic supergraphs (implemented and verified in pure integer arithmetic by `verify.py`) yields exactly the lower envelopes stated above. $\square$

*(Key intuitive witness of the only negative $\Delta_{\mathrm{out}}$ case: $(m_{\mathrm{out}}, \Delta_{\mathrm{out}}) = (18, -72)$ arises from $B_e \to A_e$, $B_e \to V_i$, $A_e \to V_i$, $B_e \to C_e$, which reduces $p(B_e)$ from $81$ to $1$ and increases $p(A_e)$ from $8$ to $16$ [net $-72$], while forcing both $B_e$ and $A_e$ to be parents of $V_i$ [multiplier $2 \cdot 9 = 18$]. For $(1, 72)$ on $S_{\mathrm{in}}(e)$: $V_j \to F_e$, $F_e \to E_e$, $E_e \to D_e$, $E_e \to G_e$, $G_e \to D_e$ drops $F_e$ from $\mathrm{Pa}_C(V_j)$ [multiplier $1$], while costing $p(D_e)+p(G_e)+p(E_e)+p(F_e) = 144 + 16 + 9 + 9 = 178$ vs. $99$ [net $+79$; minimum across all completions is $+72$ when $p(F_e)$ is $9$ and $E_e$ drops to $2$ — verified verbatim by `verify.py` as `('E','D'), ('E','G'), ('F','E'), ('G','D'), ('V','F')`: $p(E)=2, p(F)=9, p(G)=16, p(D)=144$, sum $171 = 99 + 72$].)*

#### Step 3: Non-deviating edge collider excess

Suppose $e = (i, j) \in A_F$ satisfies $e \notin \mathrm{DEV}_{\mathrm{out}}$ and $e \notin \mathrm{DEV}_{\mathrm{in}}$. Then $C$ contains $V_i \to B_e \to C_e$ and $E_e \to F_e \to V_j$, together with the undirected edge $\{C_e, F_e\}$ (Step 1). Consider the two orientations:

- **Case $C_e \to F_e$:** Apply Corollary 1 with $S = \{B_e, C_e, F_e\}$. In $C[S]$ we have the chain $B_e \to C_e \to F_e$, so any $Z' \subseteq \{C_e\}$ separating $B_e$ from $F_e$ in $C[S]$ must contain $C_e$. Yet in $G^1[S] = \{B_e \to C_e \leftarrow F_e\}$, $C_e \in Z'$ activates the collider at $C_e$. Hence $B_e$ and $F_e$ must be adjacent in $C$, and acyclicity with $B_e \to C_e \to F_e$ forces $B_e \to F_e$. Therefore:
  1. $C$ contains the directed path $V_i \to B_e \to F_e \to V_j$, so **$e \in Y$** and $\Delta_{C^0}(e) = 10$;
  2. $\mathrm{Pa}_C(F_e) \supseteq \{E_e, B_e, C_e\}$ (with $B_e, C_e \notin S_{\mathrm{in}}(e)$), so $p_C(F_e) \ge 1 \cdot 2 \cdot 2 \cdot 3 = 12 = p_{C[S_{\mathrm{in}}(e)]}(F_e) + 10$.

- **Case $F_e \to C_e$:** Apply Corollary 1 with $S = \{C_e, E_e, F_e\}$. In $C[S]$ we have the chain $E_e \to F_e \to C_e$, so any $Z' \subseteq \{F_e\}$ separating $E_e$ from $C_e$ in $C[S]$ must contain $F_e$. Yet in $G^2[S] = \{C_e \to F_e \leftarrow E_e\}$, $F_e \in Z'$ activates the collider at $F_e$. Hence $E_e$ and $C_e$ must be adjacent in $C$, and acyclicity with $E_e \to F_e \to C_e$ forces $E_e \to C_e$. Therefore $\mathrm{Pa}_C(C_e) \supseteq \{B_e, E_e, F_e\}$ (with $E_e, F_e \notin S_{\mathrm{out}}(e)$), so $p_C(C_e) \ge 2 \cdot 2 \cdot 2 \cdot 2 = 16 = p_{C[S_{\mathrm{out}}(e)]}(C_e) + 12 \ge p_{C[S_{\mathrm{out}}(e)]}(C_e) + \Delta_{C^0}(e)$ (since $\Delta_{C^0}(e) \in \{10, 12\}$).

Define $\mathrm{coll}(e) := 10$ if $e \notin \mathrm{DEV}_{\mathrm{out}} \cup \mathrm{DEV}_{\mathrm{in}}$ and $C_e \to F_e$, $\mathrm{coll}(e) := 12$ if $e \notin \mathrm{DEV}_{\mathrm{out}} \cup \mathrm{DEV}_{\mathrm{in}}$ and $F_e \to C_e$, and $\mathrm{coll}(e) := 0$ otherwise. Because the extra parents $\{B_e, C_e\}$ (for $F_e$) and $\{E_e, F_e\}$ (for $C_e$) lie outside $S_{\mathrm{in}}(e)$ and $S_{\mathrm{out}}(e)$ respectively, and all $I_e$ are pairwise disjoint, every node $v \in \mathbf{V}_L \setminus V_F$ satisfies $p_C(v) \ge p_{C[\text{its half}]}(v)$ plus its $\mathrm{coll}(e)$ term (if any). Summing over all $v \in \mathbf{V}_L$ gives
$$\mathrm{params}(C) - \mathrm{params}(C^1) \ge \sum_{e \in A_F} \mathrm{coll}(e) + \sum_{V_i \in V_F} \left(p_C(V_i) - p_{C^1}(V_i) + \sum_{e \in \mathrm{out}_F(i)} \Delta_{\mathrm{out}}(e) + \sum_{e \in \mathrm{in}_F(i)} \Delta_{\mathrm{in}}(e)\right).$$

#### Step 4: Vertex-charging inequality

For every $V_i \in V_F$, because the sets $H_{\mathrm{out}}(e)$ ($e \in \mathrm{out}_F(i)$) and $H_{\mathrm{in}}(e)$ ($e \in \mathrm{in}_F(i)$) are pairwise disjoint subsets of $\mathbf{V}_L \setminus \{V_i\}$,
$$p_C(V_i) = 8 \prod_{u \in \mathrm{Pa}_C(V_i)} r_u \ge 8 \left(\prod_{e \in \mathrm{out}_F(i)} m_{\mathrm{out}}(e)\right)\left(\prod_{e \in \mathrm{in}_F(i)} m_{\mathrm{in}}(e)\right),$$
while $p_{C^1}(V_i) = 8 \cdot 2^{\mathrm{in}_F(i)}$. Write $d_i^{\mathrm{out}} := |\mathrm{out}_F(i) \cap \mathrm{DEV}_{\mathrm{out}}|$ and $d_i^{\mathrm{in}} := |\mathrm{in}_F(i) \cap \mathrm{DEV}_{\mathrm{in}}|$.

**Lemma 4 (Vertex charging).** *For every $V_i \in V_F$ (with $\mathrm{in}_F(i) + \mathrm{out}_F(i) \le 3$),*
$$8 \left(\prod_{e \in \mathrm{out}_F(i)} m_{\mathrm{out}}(e)\right)\left(\prod_{e \in \mathrm{in}_F(i)} m_{\mathrm{in}}(e)\right) - 8 \cdot 2^{\mathrm{in}_F(i)} + \sum_{e \in \mathrm{out}_F(i)} \Delta_{\mathrm{out}}(e) + \sum_{e \in \mathrm{in}_F(i)} \Delta_{\mathrm{in}}(e) \ge 12\,(d_i^{\mathrm{out}} + d_i^{\mathrm{in}}).$$

*Proof.* We verify all combinations using Lemma 3 by exhaustive enumeration over every tuple of envelope points with $\mathrm{in}_F(i) + \mathrm{out}_F(i) \le 3$ (implemented in `verify.py` in pure integer arithmetic: zero failures, minimum slack $0$ at $\mathrm{in} = \mathrm{out} = 0$). For intuition, the tightest cases split cleanly by whether any outgoing edge takes the sole negative-$\Delta$ point $(18, -72)$:
- If no outgoing edge takes $(18, -72)$: every non-dev incoming edge keeps factor $2$, every dev incoming edge with $m_{\mathrm{in}} = 2$ adds $\Delta_{\mathrm{in}} - 12 \ge 4$, every dev incoming edge with $m_{\mathrm{in}} \ge 4$ at least doubles $V_i$'s factor over $C^1$'s factor $2$ (gaining at least $8(4 - 2) - 12 = +4$ at $(4, 0)$, and $\ge +140$ at $m_{\mathrm{in}} \ge 9$), every dev outgoing edge with $m_{\mathrm{out}} = 1$ adds $\Delta_{\mathrm{out}} - 12 \ge 20$, every dev outgoing edge with $m_{\mathrm{out}} \ge 2$ either adds $\Delta_{\mathrm{out}} - 12 \ge 44$ or (at $(9, 0)$) multiplies $V_i$ by $9$ (gaining at least $+52$), and $k_0 \ge 1$ incoming edges at $(1, 72)$ contribute $60 k_0$ while dropping $8 \cdot 2^{\mathrm{in}_F(i)}$ by at most $8(2^3 - 1) = 56$.
- If $o_{18} \ge 1$ outgoing edges take $(18, -72)$: then $\mathrm{in}_F(i) \le 2$ (so $8 \cdot 2^{\mathrm{in}_F(i)} \le 32$), and the $o_{18}$ edges alone contribute $8 \cdot 18^{o_{18}} - 32 - 84\,o_{18} \ge +28$ ($+28, +2392, +46372$ for $o_{18} = 1, 2, 3$), while every remaining edge with $\Delta - 12\,\mathbf{1}[\mathrm{dev}] < 0$ has multiplier $\ge 4$ (adding at least $3 \cdot 144 - 12 = +420$). $\square$

Finally, combine Steps 3 and 4:
$$\mathrm{params}(C) - \mathrm{params}(C^1) \ge \sum_{e \in A_F} \mathrm{coll}(e) + \sum_{e \in A_F} 12\bigl(\mathbf{1}[e \in \mathrm{DEV}_{\mathrm{out}}] + \mathbf{1}[e \in \mathrm{DEV}_{\mathrm{in}}]\bigr).$$
For every $e \in A_F$:
- If $e \notin \mathrm{DEV}_{\mathrm{out}} \cup \mathrm{DEV}_{\mathrm{in}}$, Step 3 gives $\mathrm{coll}(e) \ge \Delta_{C^0}(e)$.
- If $e \in \mathrm{DEV}_{\mathrm{out}} \cup \mathrm{DEV}_{\mathrm{in}}$, then $12(\mathbf{1}[e \in \mathrm{DEV}_{\mathrm{out}}] + \mathbf{1}[e \in \mathrm{DEV}_{\mathrm{in}}]) \ge 12 \ge \Delta_{C^0}(e)$ (since $\Delta_{C^0}(e) \in \{10, 12\}$).

Therefore
$$\mathrm{params}(C) - \mathrm{params}(C^1) \ge \sum_{e \in A_F} \Delta_{C^0}(e) = \mathrm{params}(C^0) - \mathrm{params}(C^1),$$
so $\mathrm{params}(C^0) \le \mathrm{params}(C) \le d = \mathrm{params}(C^1) + 10|A_F| + 2k$, yielding $|B| \le k$. Thus $(F, k)$ is a yes-instance of `FEEDBACK ARC SET`. $\square$

---

## 6. Note on the Second Restriction of Peña (2011, p. 669)

The construction above sets $r_v \in \{2, 3, 9\}$ (identical to Peña, 2011, p. 666). It settles the **$m = 2$ DAGs** question completely. The separate restriction regarding arbitrary variable state counts (for example, uniform binary $r_v = 2$ for all $v \in \mathbf{V}$) is left open here (replacing $V_j$ by a binary node allows reversing $F_e \to V_j$ at cost $4$ vs. $14$ on $C_e$, so a different encoding of high-arity vertex nodes is needed).

---

## 7. Computational Verification Scope

`verify.py` (exact pure-integer Python stdlib script, AST-audited: imports only `ast` and `sys`, zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops) verifies:
- Covered arc reversal exact $I$-invariance across all $4{,}608$ $(x, y, Z)$ triples of a $9$-node edge component (both $G^1$ and $G^2$ steps).
- The exact $3$-step DAG/covered-arc-reversal proofs $G^1 \to C^0(Y)$ and $G^2 \to C^0(Y)$ on single-edge (`YES`/`NO`), $2$-edge path/fork/collider (all $12$ `YES`/`NO` combos), $3$-cycle + chord with anti-parallel $2$-cycle (`4` edges, `31` nodes), and $10$ random degree-$\le 3$ digraphs.
- Exact inclusions $I(C^0_{\mathrm{no}}) \subseteq I(G^1) \cap I(G^2)$ and $I(C^0_{\mathrm{yes}}) \subseteq I(G^1) \cap I(G^2)$ across all $4{,}608$ triples of a single edge component (plus $I(G^1) \cap I(G^2) \subseteq I(C^1) \cap I(C^2) \cap I(C^3)$ on the single component: `only_in_G = 0`).
- Exact exhaustive enumeration of Lemma 3's lower envelopes for $S_{\mathrm{out}}(e)$ (incl. proper supergraphs of $C^1[S_{\mathrm{out}}(e)]$: `[(1, 32), (1, 64), (9, 0)]`) and $S_{\mathrm{in}}(e)$ (incl. proper supergraphs of $C^1[S_{\mathrm{in}}(e)]$: `[(2, 16), (2, 64), (4, 0), (18, 0)]`).
- Exhaustive verification of Lemma 4's vertex-charging inequality across all tuples with $\mathrm{in}_F(i) + \mathrm{out}_F(i) \le 3$ (`0` failures, min slack `0`).
- Step 3's collider forcing on $\{B_e, C_e, F_e\}$ and $\{C_e, E_e, F_e\}$ (all triples checked).
- End-to-end directed $3$-cycle reduction ($k = 1$, $d = 656$, exact causal-list $d$-separation check for $I(C^0) \subseteq I(G^1) \cap I(G^2)$, exact parameter count `656`, and acyclicity failure for $Y = A_F$).

Finite computational checks do not substitute for the general proofs above (except that Lemmas 3 and 4 are themselves finite exhaustive checks over fixed-size graphs and degree $\le 3$ tuples). Nothing here is externally peer-reviewed or formalized in Lean 4.
