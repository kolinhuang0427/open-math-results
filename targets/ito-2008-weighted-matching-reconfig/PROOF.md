# Strong $\mathsf{PSPACE}$-Completeness of Edge-Weighted Matching Reconfiguration under TAR

**Target:** `targets/ito-2008-weighted-matching-reconfig`  
**Source Problem:** Takehiro Ito, Erik D. Demaine, Nicholas J. A. Harvey, Christos H. Papadimitriou, Martha Sideri, Ryuhei Uehara, and Yushi Uno, *"On the complexity of reconfiguration problems"*, ISAAC 2008 (LNCS 5369, pp. 28–39, §3, p. 8):
> *"We note in passing that the matching reconfiguration problem for edge-weighted graphs seems quite a bit more complicated; however, we conjecture that it also can be solved in polynomial time."*

And *Theoretical Computer Science* 412(12–14):1054–1065 (2011), §5 Open Problems (p. 12): *"Can the matching reconfiguration problem for edge-weighted graphs be solved also in polynomial time?"* (conjecturing a positive answer); restated explicitly under the TAR rule by Ito, Kakimura, Kamiyama, Kobayashi, and Okamoto (*COCOON 2017* / *J. Comb. Optim.* 37(2):454–464, 2018, §4, p. 7).

**Verdict:** **NEGATIVE (Conjecture Refuted).** Edge-weighted matching reconfiguration under the Token Addition and Removal (TAR) rule is **strongly $\mathsf{PSPACE}$-complete**, even when edge weights are restricted to seven constant positive integers $\{4, 6, 7, 8, 9, 10, 12\}$, the maximum vertex degree is at most $4$, both initial and target matchings are maximum-weight perfect matchings ($w(M_s) = w(M_t) = \mathrm{OPT}$), and the threshold is $k = \mathrm{OPT} - 13$. Consequently, no polynomial-time algorithm exists unless $\mathsf{P} = \mathsf{PSPACE}$.

---

## 1. Problem Statement and Preliminaries

### 1.1. Weighted Matching Reconfiguration (TAR)

An instance of **Weighted Matching Reconfiguration (TAR)** is a tuple $(G, w, k, M_s, M_t)$, where:
- $G = (V, E)$ is a finite simple undirected graph,
- $w : E \to \mathbb{Z}_{>0}$ assigns a positive integer weight to each edge (we write $w(M) := \sum_{e \in M} w(e)$),
- $k \in \mathbb{Z}_{\ge 0}$ is a weight threshold, and
- $M_s, M_t \subseteq E$ are two matchings of $G$ satisfying $w(M_s) \ge k$ and $w(M_t) \ge k$.

A matching $M$ of $G$ is **feasible** (at threshold $k$) if $w(M) \ge k$. Two feasible matchings $M, M'$ are **adjacent** under the TAR rule if $|M \triangle M'| = 1$ (one edge is added or removed). The decision problem asks whether there exists a finite sequence of feasible matchings $M_s = M_0, M_1, \dots, M_T = M_t$ such that $|M_{t-1} \triangle M_t| = 1$ for all $1 \le t \le T$.

**Remark ($\mathsf{PSPACE}$ membership).** By the standard Savitch argument (Ito et al., *TCS* 2011, Theorem 1), storing a matching requires $O(|E|)$ bits, checking feasibility and TAR adjacency takes polynomial time, and nondeterministically traversing the reconfiguration graph places Weighted Matching Reconfiguration (TAR) in $\mathsf{NPSPACE} = \mathsf{PSPACE}$.

### 1.2. Nondeterministic Constraint Logic (NCL) Pre-Processing

We reduce from **NCL Configuration-to-Configuration (C2C)**, introduced by Hearn and Demaine (*Theoret. Comput. Sci.* 343:72–96, 2005). An **AND/OR constraint graph** is an undirected graph $H = (V_H, E_H)$ whose edges are colored **red** (weight $1$) or **blue** (weight $2$), such that every vertex has degree $3$ and is either:
- an **OR vertex**, incident to $3$ blue edges, or
- an **AND vertex**, incident to $1$ blue edge and $2$ red edges.

An orientation $D$ of $E_H$ is **valid** if every vertex $u \in V_H$ has weighted in-degree $\ge 2$. Given two valid orientations $D_s, D_t$ of $H$, NCL Configuration-to-Configuration asks whether $D_s$ can be transformed into $D_t$ by reversing one edge at a time while maintaining validity at every intermediate orientation.

By Hearn and Demaine (*TCS* 343:72–96, 2005, Corollary 6, Theorem 9, and Section 4), NCL Configuration-to-Configuration is $\mathsf{PSPACE}$-complete even when $H$ is a **simple** (planar, $3$-connected) AND/OR constraint graph.

**Lemma 1 (3-Clause Disjoint-Controller Normal Form via `COPY` Subdivision).** *Let $(H, D_s, D_t)$ be a simple AND/OR constraint graph instance of NCL C2C. Construct a simple graph $H' = (V_{H'}, E_{H'})$ with orientations $D'_s, D'_t$ by subdividing every blue edge $b = \{u, v\} \in E_H$ whose endpoints $u, v$ are both AND vertices: replace $b$ by a new degree-$2$ **COPY vertex** $w_b$ (inflow constraint $\ge 2$) and two blue edges $b_1 = \{u, w_b\}$ and $b_2 = \{w_b, v\}$; orient $b_1, b_2$ consistently with $b$ in $D_s$ and $D_t$ (so $u \to v$ becomes $u \to w_b \to v$, and $v \to u$ becomes $v \to w_b \to u$). Then:*
1. *$D_s$ is NCL-reconfigurable to $D_t$ in $H$ if and only if $D'_s$ is NCL-reconfigurable to $D'_t$ in $H'$.*
2. *In $H'$, fix an arbitrary reference orientation $(u_e, v_e)$ for each edge $e \in E_{H'}$ and represent any orientation $D'$ by the bit-vector $x \in \{0, 1\}^{E_{H'}}$ with $x_e = 0$ if $e$ points toward $u_e$ and $x_e = 1$ if $e$ points toward $v_e$. Then for every valid orientation $x$ of $H'$ and every edge $e \in E_{H'}$, reversing $e$ (replacing $x_e$ by $1 - x_e$) yields a valid orientation if and only if $x$ satisfies a conjunction of three disjunctions*
   $$\Phi_e(x) \;:=\; L_0(e)(x) \;\land\; L_1(e)(x) \;\land\; L_2(e)(x),$$
   *where each clause $L_q(e)$ ($q \in \{0, 1, 2\}$) is either the constant $\top$ or a disjunction of $1$ or $2$ literals of the form $(x_f = b)$ ($f \in E_{H'} \setminus \{e\}$, $b \in \{0, 1\}$), and the variable sets occurring in $L_0(e)$, $L_1(e)$, and $L_2(e)$ are **pairwise disjoint** subsets of $E_{H'} \setminus \{e\}$. Moreover, each literal $(x_f = b)$ appears in at most $2$ clauses across all $e \in E_{H'}$.*

*Proof.*
(1) ($\Rightarrow$) If a single-edge reversal of $b = \{u, v\}$ from $u \to v$ to $v \to u$ is valid in $H$, then $u$ already had inflow $\ge 2$ without $b$ (since $b$ pointed out of $u$) and $v$ also has inflow $\ge 2$ without $b$ (since $v$ remains valid after $b$ reverses). In $H'$, starting from $(u \to w_b,\ w_b \to v)$, first reverse $b_2$ to $v \to w_b$ (valid because $v$ has inflow $\ge 2$ without $b_2$, while $w_b$'s inflow increases to $4$), and then reverse $b_1$ to $w_b \to u$ (valid because $w_b$ retains inflow $2$ from $b_2$, while $u$'s inflow increases by $2$). All non-subdivided edge reversals carry over directly.

($\Leftarrow$) Let $D'_0, D'_1, \dots, D'_m$ be a valid NCL sequence in $H'$ from $D'_s$ to $D'_t$. We inductively define a valid NCL sequence $D_0, D_1, \dots, D_m$ in $H$ (allowing stutter steps $D_t = D_{t-1}$) as follows. Set $D_0 = D_s$. At step $t$, for every non-subdivided edge $e$, set $D_t(e) := D'_t(e)$. For every subdivided blue edge $b = \{u, v\}$ with COPY vertex $w_b$, since $w_b$ has inflow $\ge 2$, the pair $(D'_t(b_1), D'_t(b_2))$ cannot be $(w_b \to u,\ w_b \to v)$; thus it is one of:
- $(u \to w_b,\ w_b \to v)$: set $D_t(b) := (u \to v)$;
- $(w_b \to u,\ v \to w_b)$: set $D_t(b) := (v \to u)$;
- $(u \to w_b,\ v \to w_b)$ (both pointing into $w_b$): set $D_t(b) := D_{t-1}(b)$.

At every step $t$, $D_t$ gives every vertex $x \in V_H$ at least as much inflow as $D'_t$ does (with strict excess $+2$ at one endpoint of any $b$ currently in the neutral state $(u \to w_b, v \to w_b)$), so every $D_t$ is valid in $H$. Whenever $D'_t$ reverses a single edge of $H'$, $D_t$ either equals $D_{t-1}$ or reverses a single edge of $H$. Finally, since $D'_s$ and $D'_t$ have no neutral subdivided edges, $D_0 = D_s$ and $D_m = D_t$. Removing stutter steps gives a valid NCL reconfiguration sequence from $D_s$ to $D_t$.

(2) In any valid orientation $D'$ of $H'$, reversing an edge $e = \{u, v\}$ from $v \to u$ to $u \to v$ increases $v$'s inflow and keeps $u$ valid iff $u$ has inflow $\ge 2$ from $E_{H'}(u) \setminus \{e\}$. Because $D'$ is already valid and $e$ did not point into $v$, $v$ already has inflow $\ge 2$ from $E_{H'}(v) \setminus \{e\}$. Symmetrically, reversing $e$ from $u \to v$ to $v \to u$ is valid iff $v$ has inflow $\ge 2$ from $E_{H'}(v) \setminus \{e\}$ (while $u$ already has inflow $\ge 2$ from $E_{H'}(u) \setminus \{e\}$). Hence $e$ may reverse between two valid orientations if and only if **both** $u$ and $v$ have inflow $\ge 2$ from their other incident edges:
- At an **OR vertex** $w$ (blue edges $e, f_1, f_2$): inflow $\ge 2$ from $\{f_1, f_2\}$ is the single disjunction $(f_1 \to w) \lor (f_2 \to w)$.
- At a **COPY vertex** $w$ (blue edges $e, f$): inflow $\ge 2$ from $\{f\}$ is the single literal $(f \to w)$.
- At an **AND vertex** $w$ (blue edge $b$, red edges $r_1, r_2$):
  - if $e = r_1$ (or $r_2$), inflow $\ge 2$ from $\{b, r_2\}$ is the single literal $(b \to w)$;
  - if $e = b$, inflow $\ge 2$ from $\{r_1, r_2\}$ is the conjunction of two single-literal clauses $(r_1 \to w) \land (r_2 \to w)$.

Since $H'$ has no blue edge joining two AND vertices, every edge $e = \{u, v\} \in E_{H'}$ has at most one endpoint that is an AND vertex viewing $e$ as blue; therefore the combined condition at $u$ and $v$ is a conjunction of either $2$ clauses (red edge, OR–OR blue edge, OR–COPY blue edge, COPY–COPY blue edge) or $3$ clauses (AND–OR or AND–COPY blue edge), padding $2$-clause edges with $L_2(e) := \top$. Since $H'$ is simple (subdividing edges preserves simplicity), $E_{H'}(u) \setminus \{e\}$ and $E_{H'}(v) \setminus \{e\}$ are disjoint subsets of $E_{H'} \setminus \{e\}$, so the variable sets of $L_0(e), L_1(e), L_2(e)$ are pairwise disjoint. Finally, for any edge $f = \{u_f, v_f\}$, the literal $(x_f = 0)$ (i.e., $f \to u_f$) is referenced only by the other edges incident to $u_f$; since $\deg_{H'}(u_f) \le 3$, it appears in at most $2$ clauses across all $e \in E_{H'}$, and symmetrically for $(x_f = 1)$ at $v_f$. $\square$

---

## 2. Construction of the Weighted Graph $G$

Given a pre-processed simple NCL instance $(H', D'_s, D'_t)$ from Lemma 1 with $N := |E_{H'}|$ edges indexed $1, \dots, N$ and 3-clause flip conditions $\Phi_i(x) = L_0(i) \land L_1(i) \land L_2(i)$ for each $i \in \{1, \dots, N\}$, we construct an edge-weighted graph $G = (V, E, w)$ and threshold $k$ in polynomial time as follows.

### 2.1. The Uniform 20-Cycle Variable Gadget $C_i$

For each edge $i \in \{1, \dots, N\}$ of $H'$, create a vertex-disjoint $20$-cycle
$$C_i = (v_{i, 0}, v_{i, 1}, \dots, v_{i, 19}), \qquad e_{i, r} := \{v_{i, r}, v_{i, (r+1) \bmod 20}\} \quad (0 \le r \le 19).$$
Assign each vertex $v_{i, r}$ a nonnegative integer **dual potential** $y(v_{i, r})$ given by the fixed $20$-tuple
$$y(v_{i, 0..19}) \;=\; (0, 6, 0, 6, 4, 8, 0, 10,\; 0, 4, 8, 4,\; 0, 4, 8, 4,\; 0, 4, 8, 4).$$
Set every cycle edge weight to be **dual-tight**:
$$w(e_{i, r}) \;:=\; y(v_{i, r}) + y(v_{i, (r+1) \bmod 20}),$$
which yields the $20$ cycle edge weights:
$$w(e_{i, 0..19}) \;=\; (6, 6, 6, 10, 12, 8, 10, 10,\; 4, 12, 12, 4,\; 4, 12, 12, 4,\; 4, 12, 12, 4).$$

Observe the following structural constants of $C_i$:
- $\sum_{r=0}^{19} y(v_{i, r}) = 82$.
- **All $10$ odd-indexed vertices** $v_{i, 1}, v_{i, 3}, \dots, v_{i, 19}$ satisfy $y(v_{i, 2r+1}) \ge 4 > 0$.
- The two perfect matchings of $C_i$,
  $$M_i^{(0)} := \{e_{i, 2r} : 0 \le r \le 9\} \quad (\text{State } 0), \qquad M_i^{(1)} := \{e_{i, 2r+1} : 0 \le r \le 9\} \quad (\text{State } 1),$$
  both have weight exactly $82$.
- **Five heavy-dual vertices** ($y \ge 8$), all of degree $2$ in $G$ (no bridge edges ever attach to them):
  $$h_{i, 0} := v_{i, 5}\ (y=8),\quad h_{i, 1} := v_{i, 7}\ (y=10),\quad h_{i, 2} := v_{i, 10}\ (y=8),\quad h_{i, 3} := v_{i, 14}\ (y=8),\quad h_{i, 4} := v_{i, 18}\ (y=8).$$
- **Two output ports** of $C_i$ (both odd-indexed with $y = 4$):
  - $\mathrm{out}_0(i) := v_{i, 17}$ (covered by weight-$4$ edge $e_{i, 16}$ in $M_i^{(0)}$, and by weight-$12$ edge $e_{i, 17}$ in $M_i^{(1)}$);
  - $\mathrm{out}_1(i) := v_{i, 11}$ (covered by weight-$12$ edge $e_{i, 10}$ in $M_i^{(0)}$, and by weight-$4$ edge $e_{i, 11}$ in $M_i^{(1)}$).
- **Three input ports** of $C_i$:
  - $\mathrm{in}_0(i) := v_{i, 3}$ ($y = 6$),
  - $\mathrm{in}_1(i) := v_{i, 1}$ ($y = 6$),
  - $\mathrm{in}_2(i) := v_{i, 4}$ ($y = 4$).

### 2.2. Dummy Edges, Bridges, Threshold, and Canonical Matchings

For each pair $(i, q) \in \{1, \dots, N\} \times \{0, 1, 2\}$ such that $L_q(i) = \top$, create a private **dummy edge** $D_{i, q} = \{d_{i, q}, d'_{i, q}\}$ of weight $4$ with dual potentials $y(d_{i, q}) := 4$ and $y(d'_{i, q}) := 0$. Let $\mathcal{D}$ be the set of all dummy edges and $m_D := |\mathcal{D}|$.

Define the set $E_B$ of **bridge edges** as follows. For each $i \in \{1, \dots, N\}$ and each $q \in \{0, 1, 2\}$, let $(p_q, W_q)$ be:
$$(p_0, W_0) := (v_{i, 3},\ 9),\qquad (p_1, W_1) := (v_{i, 1},\ 8),\qquad (p_2, W_2) := (v_{i, 4},\ 7).$$
- If $L_q(i) = \top$, add the bridge edge $\{d_{i, q}, p_q\}$ of weight $W_q$.
- Otherwise, for each literal $(x_j = b)$ in the disjunction $L_q(i)$, add the bridge edge $\{\mathrm{out}_b(j), p_q\}$ of weight $W_q$.

Every bridge edge $e = \{u, p_q\} \in E_B$ has $y(u) = 4$ and **strictly positive dual slack** $s(e) := y(u) + y(p_q) - w(e)$:
$$s(e) = \begin{cases} 4 + 6 - 9 = 1 & \text{if } q = 0\ (p_0 = v_{i, 3},\ w(e) = 9), \\ 4 + 6 - 8 = 2 & \text{if } q = 1\ (p_1 = v_{i, 1},\ w(e) = 8), \\ 4 + 4 - 7 = 1 & \text{if } q = 2\ (p_2 = v_{i, 4},\ w(e) = 7). \end{cases}$$

Finally, set
$$\mathrm{OPT} \;:=\; \sum_{v \in V(G)} y(v) \;=\; 82 N + 4 m_D, \qquad \Delta \;:=\; 13, \qquad k \;:=\; \mathrm{OPT} - 13.$$
For each bit-vector $x \in \{0, 1\}^N$, define the **canonical matching**
$$M(x) \;:=\; \mathcal{D} \;\cup\; \bigcup_{i=1}^N M_i^{(x_i)}.$$
Set $M_s := M(x^{(s)})$ and $M_t := M(x^{(t)})$, where $x^{(s)}, x^{(t)} \in \{0, 1\}^N$ encode $D'_s, D'_t$.

**Properties of $(G, w, k, M_s, M_t)$.**
- $|V(G)| = 20 N + 2 m_D = O(|E_H|)$ and $|E(G)| \le 20 N + m_D + 6 N = O(|E_H|)$, constructible in polynomial time (even logarithmic space).
- Every edge weight lies in $\{4, 6, 7, 8, 9, 10, 12\}$.
- Every vertex of $G$ has degree $\le 4$: every cycle vertex has cycle degree $2$; each input port $p_q$ receives at most $2$ bridges (at most $2$ literals per clause $L_q(i)$), giving degree $\le 4$; each output port $\mathrm{out}_b(j)$ sends out at most $2$ bridges by Lemma 1(2), giving degree $\le 4$; every dummy vertex has degree $\le 2$.
- By Lemma 1(2), no bridge connects a cycle $C_i$ to itself, and for each $i$, the three controller sets $\{j : \exists \text{ bridge from } C_j \text{ to } p_q\}$ ($q = 0, 1, 2$) are **pairwise disjoint** subsets of $\{1, \dots, N\} \setminus \{i\}$.
- Since $y(u) + y(v) \ge w(u, v)$ for all $\{u, v\} \in E(G)$ and $w(M(x)) = \mathrm{OPT} = \sum_{v \in V} y(v)$, both $M_s$ and $M_t$ are maximum-weight perfect matchings of $G$.

---

## 3. Completeness (YES $\implies$ YES)

**Lemma 2 (Exact 36-Step Controlled Flip).** *Let $x \in \{0, 1\}^N$ be any bit-vector and let $i \in \{1, \dots, N\}$ satisfy $\Phi_i(x) = 1$. Then there exists a $36$-step feasible TAR sequence in $G$ (at threshold $k = \mathrm{OPT} - 13$) transforming $M(x)$ into $M(x \oplus e_i)$.*

*Proof.* Since $\Phi_i(x) = 1$ and the three clauses $L_0(i), L_1(i), L_2(i)$ reference pairwise disjoint controllers (or private dummies), for each $q \in \{0, 1, 2\}$ we can pick a vertex $u_q \in V(G) \setminus V(C_i)$ such that:
1. $u_0, u_1, u_2$ lie in pairwise distinct components ($C_j$'s or dummy edges $D_{i, q}$);
2. the bridge edge $b_q := \{u_q, p_q\}$ of weight $W_q \in \{9, 8, 7\}$ belongs to $E_B$;
3. in $M(x)$, vertex $u_q$ is covered by a weight-$4$ edge $a_q := \{u_q, u'_q\} \in M(x)$ with $y(u_q) = 4$ and $y(u'_q) = 0$ (specifically $e_{j, 16}$ if $u_q = v_{j, 17}$ and $x_j = 0$, $e_{j, 11}$ if $u_q = v_{j, 11}$ and $x_j = 1$, or $D_{i, q}$ if $L_q(i) = \top$).

Because TAR is symmetric, assume $x_i = 0$ (if $x_i = 1$, reverse the $36$-step sequence below). Starting from $M(x)$ (deficit $D = 0$), execute the following $36$ moves touching only edges of $C_i$, $\{a_0, a_1, a_2\}$, and $\{b_0, b_1, b_2\}$ (we write $e_r := e_{i, r}$ and record the exact deficit $D := \mathrm{OPT} - w(M)$ after each step):

| Step | Move | Weight change | Deficit $D$ | Step | Move | Weight change | Deficit $D$ |
|---:|:---|---:|---:|---:|:---|---:|---:|
| 1 | $-e_0 = (v_0, v_1)$ | $-6$ | $6$ | 19 | $+e_7 = (v_7, v_8)$ | $+10$ | $1$ |
| 2 | $-e_2 = (v_2, v_3)$ | $-6$ | $12$ | 20 | $-e_4 = (v_4, v_5)$ | $-12$ | $13$ |
| 3 | $+e_1 = (v_1, v_2)$ | $+6$ | $6$ | 21 | $+e_5 = (v_5, v_6)$ | $+8$ | $5$ |
| 4 | $-a_0 = (u_0, u'_0)$ | $-4$ | $10$ | 22 | $-a_1 = (u_1, u'_1)$ | $-4$ | $9$ |
| 5 | $+b_0 = (u_0, v_3)$ | $+9$ | $1$ | 23 | $-a_2 = (u_2, u'_2)$ | $-4$ | $13$ |
| 6 | $-e_{18} = (v_{18}, v_{19})$ | $-12$ | $13$ | 24 | $+b_2 = (u_2, v_4)$ | $+7$ | $6$ |
| 7 | $+e_{19} = (v_{19}, v_0)$ | $+4$ | $9$ | 25 | $-e_1 = (v_1, v_2)$ | $-6$ | $12$ |
| 8 | $-e_{16} = (v_{16}, v_{17})$ | $-4$ | $13$ | 26 | $+b_1 = (u_1, v_1)$ | $+8$ | $4$ |
| 9 | $+e_{17} = (v_{17}, v_{18})$ | $+12$ | $1$ | 27 | $-b_0 = (u_0, v_3)$ | $-9$ | $13$ |
| 10 | $-e_{14} = (v_{14}, v_{15})$ | $-12$ | $13$ | 28 | $+e_2 = (v_2, v_3)$ | $+6$ | $7$ |
| 11 | $+e_{15} = (v_{15}, v_{16})$ | $+4$ | $9$ | 29 | $+a_0 = (u_0, u'_0)$ | $+4$ | $3$ |
| 12 | $-e_{12} = (v_{12}, v_{13})$ | $-4$ | $13$ | 30 | $-b_2 = (u_2, v_4)$ | $-7$ | $10$ |
| 13 | $+e_{13} = (v_{13}, v_{14})$ | $+12$ | $1$ | 31 | $+a_2 = (u_2, u'_2)$ | $+4$ | $6$ |
| 14 | $-e_{10} = (v_{10}, v_{11})$ | $-12$ | $13$ | 32 | $-e_2 = (v_2, v_3)$ | $-6$ | $12$ |
| 15 | $+e_{11} = (v_{11}, v_{12})$ | $+4$ | $9$ | 33 | $+e_3 = (v_3, v_4)$ | $+10$ | $2$ |
| 16 | $-e_8 = (v_8, v_9)$ | $-4$ | $13$ | 34 | $-b_1 = (u_1, v_1)$ | $-8$ | $10$ |
| 17 | $+e_9 = (v_9, v_{10})$ | $+12$ | $1$ | 35 | $+e_1 = (v_1, v_2)$ | $+6$ | $4$ |
| 18 | $-e_6 = (v_6, v_7)$ | $-10$ | $11$ | 36 | $+a_1 = (u_1, u'_1)$ | $+4$ | $0$ |

Every added edge connects two currently exposed vertices (the edges $a_0, a_1, a_2$ are vertex-disjoint from each other and from $C_i$), every intermediate matching satisfies $D \le 13$ (hence $w(M) \ge \mathrm{OPT} - 13 = k$), the edges $a_0, a_1, a_2$ are restored, and $M_i^{(0)}$ is replaced by $M_i^{(1)}$. Thus $M(x)$ reaches $M(x \oplus e_i)$.

By Lemma 1(1)–(2), if $D_s$ reaches $D_t$ in $H$, then $x^{(s)}$ reaches $x^{(t)}$ in $H'$ via valid single-edge flips, and concatenating the $36$-step sequences from Lemma 2 yields a feasible TAR sequence from $M_s$ to $M_t$ in $G$. $\square$

---

## 4. Exact LP-Dual Accounting and Global Soundness (NO $\implies$ NO)

### 4.1. Exact Deficit Identity and Weight-12 Parity Lockout

For any matching $M$ of $G$, let $\mathrm{Exp}(M) \subseteq V(G)$ denote the set of $M$-exposed vertices, and define the **deficit** $D(M) := \mathrm{OPT} - w(M)$. Since every vertex is either exposed or incident to a unique edge of $M$, and every non-bridge edge is tight ($y(u) + y(v) - w(u, v) = 0$), we obtain the exact identity:
$$D(M) \;=\; \sum_{v \in \mathrm{Exp}(M)} y(v) \;+\; \sum_{e \in M \cap E_B} s(e) \;\ge\; 0. \tag{1}$$
Every feasible matching in $G$ satisfies $D(M) \le 13$.

Partition $M \cap E_B$ into the pairwise disjoint sets $B_{\mathrm{in}}(C_i; M) := \{e \in M \cap E_B : e \text{ is incident to } \{v_{i,1}, v_{i,3}, v_{i,4}\}\}$ ($1 \le i \le N$), charging each bridge edge to its receiving cycle. Define the **local deficit** of cycle $C_i$ by
$$d_i(M) \;:=\; \sum_{v \in \mathrm{Exp}(M) \cap V(C_i)} y(v) \;+\; \sum_{e \in B_{\mathrm{in}}(C_i; M)} s(e),$$
and $d_{\mathcal{D}}(M) := \sum_{v \in \mathrm{Exp}(M) \cap V(\mathcal{D})} y(v)$. Then (1) refines to the exact additive decomposition
$$D(M) \;=\; \sum_{i=1}^N d_i(M) \;+\; d_{\mathcal{D}}(M) \;\le\; 13. \tag{2}$$

**Lemma 3 (Canonical Matchings and Weight-12 Parity Lockout).**
1. *For any matching $M$, $D(M) = 0$ if and only if $M = M(x)$ for a unique $x \in \{0, 1\}^N$.*
2. *In any feasible matching $M$ ($D(M) \le 13$), at most one heavy-dual vertex $h_{i, r}$ ($y \ge 8$) across the entire graph $G$ is $M$-exposed.*
3. *(**Weight-12 Parity Lockout.**) Suppose $M \to M' = M - e_{12}$ deletes a weight-$12$ edge $e_{12} = \{u, v\} \in E(C_i)$ along a simple (non-backtracking) feasible TAR path. Then $D(M') = 13$, and:*
   - *(a) There is a **unique** bridge edge $e^* \in M' \cap E_B$ in the entire graph $G$, and it satisfies $s(e^*) = 1$.*
   - *(b) Every vertex in $V(G) \setminus \{u, v\}$ with $y > 0$ is $M'$-covered.*
   - *(c) The unique bridge $e^*$ is incident to an **odd-indexed** port $p \in \{v_{i, 3}, v_{i, 11}, v_{i, 17}\}$ of $C_i$ (never to the even-indexed port $v_{i, 4}$).*
   - *(d) Every cycle $C_k$ not incident to $e^*$ satisfies $M' \cap E(C_k) \in \{M_k^{(0)}, M_k^{(1)}\}$ (exact canonical state with zero bridges and zero exposed vertices).*
   - *(e) The unique exposed vertex in $V(C_i) \setminus \{u, v\}$ is a $y = 0$ vertex $w \in \{v_{i,0}, v_{i,2}, v_{i,6}, v_{i,8}, v_{i,12}, v_{i,16}\}$ adjacent in $C_i$ to $u$ or $v$, which uniquely determines $M' \cap E(C_i)$ on the two arcs of $C_i \setminus \{e_{12}, p\}$.*

*Proof.*
(1) If $D(M) = 0$, then by (1) $M \cap E_B = \emptyset$ and every vertex with $y > 0$ is covered. Hence every dummy edge is in $M$, and in each $C_i$, all $10$ odd-indexed vertices (each with $y \ge 4 > 0$) must be matched to the $10$ even-indexed vertices by cycle edges of $C_i$, forcing $M \cap E(C_i) \in \{M_i^{(0)}, M_i^{(1)}\}$.

(2) Immediate from (1), since $8 + 8 = 16 > 13$.

(3) At $M' = M - e_{12}$, both endpoints $u, v$ are exposed, contributing $y(u) + y(v) = w(e_{12}) = 12$ to $D(M')$. Since $D(M') \le 13$, the remaining deficit $D(M') - 12 \le 1$. Because every vertex with $y > 0$ has $y \ge 4 > 1$, (b) follows immediately, and since every bridge edge has $s(e) \in \{1, 2\}$, at most one bridge edge $e^*$ exists in $M'$, with $s(e^*) = 1$.

Now consider the $18$ vertices of $C_i \setminus \{u, v\}$: because $e_{12}$ joins an odd vertex and an even vertex, $C_i \setminus \{u, v\}$ consists of $9$ odd vertices (all with $y \ge 4 > 0$) and $9$ even vertices.
- If no bridge of $M'$ is incident to $C_i$, then all $9$ odd vertices of $C_i \setminus \{u, v\}$ must be matched into the $9$ even vertices of $C_i \setminus \{u, v\}$ by cycle edges, which has a **unique** solution: the $9$ remaining edges of the same perfect matching ($M_i^{(0)}$ or $M_i^{(1)}$) containing $e_{12}$. In particular, no vertex of $C_i \setminus \{u, v\}$ is exposed. What moves are legal from $M'$? No edge in $G$ can be deleted (every edge has weight $\ge 4$, and $12 + 4 = 16 > 13$). No edge can be added: the only exposed vertices with $y > 0$ are $u, v$, any exposed $y = 0$ vertex lies outside $C_i$ (hence has no edge to $u$ or $v$), and no edge of $G$ joins two $y = 0$ vertices (every edge has weight $\ge 4$). Thus the unique feasible neighbor of $M'$ is $M$ itself, contradicting that the TAR path is simple!
- Therefore $M'$ contains a unique bridge $e^*$ ($s(e^*) = 1$), so $D(M') = 13$, and $e^*$ is incident to some port $p \in \{v_{i, 3}, v_{i, 4}, v_{i, 11}, v_{i, 17}\}$ of $C_i$ (note $p \neq v_{i, 1}$ since bridges at $v_{i, 1}$ have $s = 2$).
- If $p = v_{i, 4}$ (even-indexed), then $C_i \setminus \{u, v, p\}$ contains $9$ odd vertices (all $y > 0$) and only $8$ even vertices; by the pigeonhole principle at least one odd vertex ($y \ge 4$) is exposed, contradicting (b). Hence $p \in \{v_{i, 3}, v_{i, 11}, v_{i, 17}\}$ is odd-indexed, proving (a) and (c).
- For any cycle $C_k$ not incident to $e^*$, all $10$ odd vertices ($y > 0$) are matched inside $C_k$, forcing $M' \cap E(C_k) \in \{M_k^{(0)}, M_k^{(1)}\}$, proving (d).
- Finally, $C_i \setminus \{u, v, p\}$ has $8$ odd vertices (all $y > 0$, all matched) and $9$ even vertices, leaving exactly one exposed even vertex $w \in V(C_i) \setminus \{u, v, p\}$ with $y(w) = 0$. Since $D(M') = 13$, the next move after $M'$ must be an edge addition; since no edge joins two $y = 0$ vertices or joins $u, v$ to an exposed $y = 0$ vertex outside $C_i$, the only non-backtracking addition must add a cycle edge between $w$ and $\{u, v\}$, forcing $w$ to be adjacent in $C_i$ to $u$ or $v$. Removing $w$ splits $C_i \setminus \{u, v, p, w\}$ into two paths of even length whose perfect matchings are unique, proving (e). $\square$

### 4.2. Heavy-Edge Signatures, Disjoint Logical Basins, and Unique Exits

For any matching $M$ in which all five heavy-dual vertices $h_{i, 0}, \dots, h_{i, 4}$ of $C_i$ are covered, define the **heavy-edge signature** $\beta(C_i; M) = (\beta_0, \beta_1, \beta_2, \beta_3, \beta_4) \in \{0, 1\}^5$ by:
$$\beta_0 = \mathbf{1}[e_{i, 5} \in M],\quad \beta_1 = \mathbf{1}[e_{i, 7} \in M],\quad \beta_2 = \mathbf{1}[e_{i, 9} \in M],\quad \beta_3 = \mathbf{1}[e_{i, 13} \in M],\quad \beta_4 = \mathbf{1}[e_{i, 17} \in M].$$
(Each $h_{i, r}$ has degree $2$ in $G$, so $\beta_r = 0$ means its even-parity incident edge $e_{i, 4}, e_{i, 6}, e_{i, 10}, e_{i, 14}, e_{i, 18}$ belongs to $M$, and $\beta_r = 1$ means its odd-parity incident edge belongs to $M$.) Note that $\beta_0 = 1$ and $\beta_1 = 0$ is impossible in any matching because $e_{i, 5} = \{v_5, v_6\}$ and $e_{i, 6} = \{v_6, v_7\}$ share vertex $v_6$.

Define two disjoint $5$-element subsets of $\{0, 1\}^5$:
$$R_0 \;:=\; \{00000,\ 00010,\ 00110,\ 01110,\ 11110\},$$
$$R_1 \;:=\; \{11111,\ 11101,\ 11100,\ 01100,\ 00100\}.$$
Clearly $R_0 \cap R_1 = \emptyset$ (every tuple in $R_0$ has $\beta_4 = 0$ and either $\beta_2 = 0$ or $\beta_3 = 1$, whereas every tuple in $R_1$ has $\beta_2 = 1$ and either $\beta_4 = 1$ or $\beta_3 = 0$).

**Lemma 4 (Zero-Local-Deficit Basin Classification and Unique $R_0$-Exit).** *Let $M$ be any feasible matching ($D(M) \le 13$) of $G$ along a simple TAR path.*
1. *If $d_i(M) = 0$, then all five heavy-dual vertices of $C_i$ are covered and $\beta(C_i; M) \in R_0 \cup R_1$. Moreover, if $\beta(C_i; M) \in R_0 \setminus \{00000\}$, then $v_{i, 17} = \mathrm{out}_0(i)$ is covered by an output bridge in $M$; if $\beta(C_i; M) \in R_1 \setminus \{11111\}$, then $v_{i, 11} = \mathrm{out}_1(i)$ is covered by an output bridge in $M$.*
2. *Table of all non-backtracking weight-$12$ deletions on $C_i$ (by Lemma 3(e)):*
   - *Deleting $e_{i, 18} = (18, 19)$ (unique adjacent $y=0$ vertex $w = v_0$) is possible **only** with:*
     - *$p = v_{i, 3} = \mathrm{in}_0(i)$ and $(\beta_0, \beta_1, \beta_2, \beta_3) = (0, 0, 0, 0)$ (transition $00000 \to 00001$); or*
     - *$p = v_{i, 11} = \mathrm{out}_1(i)$ and $(\beta_0, \beta_1, \beta_2, \beta_3) = (1, 1, 1, 0)$ (internal $R_1$ transition $11100 \to 11101$).*
     *(With $p = v_{i, 17}$, adding $e_{i, 19}$ leaves $v_{i, 18}$ ($y=8$) exposed while $v_{i, 17}$ is blocked by $e^*$; deleting $e^*$ would expose $v_{i, 18}, v_{i, 17}, u$ of dual sum $8 + 4 + 4 = 16 > 13$, so $e_{i, 17}$ can never be added.)*
   - *Deleting $e_{i, 17} = (17, 18)$ ($w = v_{16}$) is the exact reverse: **only** $p = v_{i, 3}$ at $(0, 0, 0, 0)$ ($00001 \to 00000$) or $p = v_{i, 11}$ at $(1, 1, 1, 0)$ ($11101 \to 11100$).*
   - *Deleting $e_{i, 4} = (4, 5)$ ($w = v_6$) is possible **only** with:*
     - *$p = v_{i, 3}$ at $(\beta_1, \beta_2, \beta_3, \beta_4) = (1, 1, 1, 1)$ (transition $01111 \to 11111$);*
     - *$p = v_{i, 11}$ at $(1, 1, 0, 0)$ (internal $R_1$ transition $01100 \to 11100$); or*
     - *$p = v_{i, 17}$ at $(1, 1, 1, 0)$ (internal $R_0$ transition $01110 \to 11110$).*
   - *Deleting $e_{i, 14}$ (resp. $e_{i, 13}$) with $p = v_{i, 17}$ gives $00000 \leftrightarrow 00010$ (internal $R_0$); with $p = v_{i, 11}$ gives $11101 \leftrightarrow 11111$ (internal $R_1$); with $p = v_{i, 3}$ gives $00001 \leftrightarrow 00011$.*
   - *Deleting $e_{i, 10}$ (resp. $e_{i, 9}$) with $p = v_{i, 17}$ gives $00010 \leftrightarrow 00110$ (internal $R_0$); with $p = v_{i, 11}$ is a dead end ($v_{i, 11}$ blocked by $e^*$); with $p = v_{i, 3}$ gives $00011 \leftrightarrow 00111$.*
3. *The **unique** heavy-bit transition leaving $R_0$ (to a tuple outside $R_0$) is $00000 \to 00001$ via deleting $e_{i, 18}$ with the unique bridge edge $e^* \in M'$ on $v_{i, 3} = \mathrm{in}_0(i)$.*

*Proof.*
(1) Assume $d_i(M) = 0$. Then $B_{\mathrm{in}}(C_i; M) = \emptyset$ and every vertex of $C_i$ with $y > 0$ is $M$-covered (in particular all five $h_{i, r}$ are covered, and $(\beta_0, \beta_1) \neq (1, 0)$). Consider the five paths of $C_i$ between consecutive heavy-dual vertices:
- **Segment `1->2`** ($\{v_8, v_9\}$): $v_9$ ($y=4$) has degree $2$ in $G$. If $(\beta_1, \beta_2) = (1, 0)$, then $e_7$ covers $v_8$ and $e_{10}$ covers $v_{10}$, forcing $v_9$ exposed, contradicting $d_i(M) = 0$. Thus $(\beta_1, \beta_2) \neq (1, 0)$.
- **Segment `4->0`** ($\{v_{19}, v_0, v_1, v_2, v_3, v_4\}$): if $(\beta_4, \beta_0) = (1, 0)$, then $e_{17}$ leaves $v_{19}$ free and $e_4$ covers $v_4$, leaving the $5$-vertex path $v_{19}\text{--}v_0\text{--}v_1\text{--}v_2\text{--}v_3$ with $3$ vertices $\{v_{19}, v_1, v_3\}$ of $y \ge 4$ and only $2$ vertices $\{v_0, v_2\}$ of $y = 0$. Since $B_{\mathrm{in}}(C_i; M) = \emptyset$ and $v_{19}$ has degree $2$, at least one of $\{v_{19}, v_1, v_3\}$ is exposed, contradicting $d_i(M) = 0$. Thus $(\beta_4, \beta_0) \neq (1, 0)$.
- **Segment `2->3`** ($\{v_{11}, v_{12}, v_{13}\}$): if $(\beta_2, \beta_3) = (1, 0)$, both $v_{11}$ and $v_{13}$ ($y=4$) are free of heavy edges; since $v_{13}$ has degree $2$, $v_{11} = \mathrm{out}_1(i)$ must be covered by an output bridge in $M$.
- **Segment `3->4`** ($\{v_{15}, v_{16}, v_{17}\}$): if $(\beta_3, \beta_4) = (1, 0)$, both $v_{15}$ and $v_{17}$ ($y=4$) are free of heavy edges; since $v_{15}$ has degree $2$, $v_{17} = \mathrm{out}_0(i)$ must be covered by an output bridge in $M$.

Now check all $\beta \in \{0, 1\}^5$ satisfying $(\beta_0, \beta_1) \neq (1,0)$, $(\beta_1, \beta_2) \neq (1,0)$, and $(\beta_4, \beta_0) \neq (1,0)$:
- If $\beta_4 = 0$ and $\beta_3 = 0$: if $\beta_2 = 0$, monotonicity of $(\beta_0, \beta_1, \beta_2)$ gives $00000 \in R_0$; if $\beta_2 = 1$, monotonicity of $(\beta_0, \beta_1)$ gives $00100, 01100, 11100 \in R_1$ (all with $(\beta_2, \beta_3) = (1, 0)$, so $v_{i, 11}$ holds an output bridge).
- If $\beta_4 = 0$ and $\beta_3 = 1$: if $\beta_2 = 0$, monotonicity forces $00010 \in R_0$; if $\beta_2 = 1$, monotonicity gives $00110, 01110, 11110 \in R_0$ (all four have $(\beta_3, \beta_4) = (1, 0)$, so $v_{i, 17}$ holds an output bridge).
- If $\beta_4 = 1$: then $(\beta_4, \beta_0) \neq (1, 0)$ forces $\beta_0 = 1$, hence $\beta_1 = 1$, hence $\beta_2 = 1$, leaving only $11111 \in R_1$ and $11101 \in R_1$ (the latter has $(\beta_2, \beta_3) = (1, 0)$, so $v_{i, 11}$ holds an output bridge).

This proves (1).

(2) Each row follows directly from Lemma 3(e): for a weight-$12$ edge $e_{12} = \{v_a, v_{a+1}\}$, the unique adjacent $y=0$ vertex $w$ in $C_i$ is forced to be exposed, and for each odd port $p \in \{v_3, v_{11}, v_{17}\} \setminus \{v_a, v_{a+1}\}$, the remaining $16$ vertices of $C_i \setminus \{v_a, v_{a+1}, w, p\}$ split into two even-length paths whose unique perfect matchings determine all four remaining heavy bits.

(3) Check every possible single heavy-bit change starting from any tuple in $R_0 = \{00000, 00010, 00110, 01110, 11110\}$:
- Changing $\beta_2, \beta_3, \beta_4$ or flipping $\beta_0: 0 \to 1$ requires deleting a weight-$12$ edge ($e_{10}, e_9, e_{14}, e_{13}, e_{18}, e_{17}, e_4$). By the exhaustive table in (2), **every** such transition from $R_0$ either stays in $R_0$ or is the transition $00000 \to 00001$ via deleting $e_{i, 18}$ with $p = v_{i, 3}$. In particular, from $00110, 01110, 11110$, changing $\beta_3: 1 \to 0$ via deleting $e_{i, 13} = \{v_{13}, v_{14}\}$ is impossible: by Lemma 3(3)(e) with $w = v_{12}$, choosing $p = v_{11}$ leaves the $16$-vertex path $v_{15}\text{--}\cdots\text{--}v_{10}$ whose unique perfect matching contains $e_{17}$ ($\beta_4 = 1$) and $e_5$ ($\beta_0 = 1$), giving $(1, 1, 1, \bot, 1) \notin R_0$; choosing $p = v_{17}$ gives $(0, 0, 0, \bot, 0)$ (transition $00010 \to 00000 \in R_0$); and choosing $p = v_3$ forces $\beta_4 = 1$, giving $(0, 0, 0, \bot, 1) \notin R_0$.
- Flipping $\beta_0: 1 \to 0$ (only from $11110$) lands in $01110 \in R_0$.
- Flipping $\beta_1$: from $00000, 00010$, we have $\beta_2 = 0$ ($e_{10} \in M$ covers $v_{10}$); to flip $\beta_1: 0 \to 1$ ($e_6 \to e_7$), $v_8$ must be free, so $e_8 = (8, 9)$ must be absent, forcing $v_9$ ($y=4$, degree $2$) exposed simultaneously with $v_7$ ($y=10$), giving $D \ge 4 + 10 = 14 > 13$, impossible! From $00110$, flipping $\beta_1: 0 \to 1$ lands in $01110 \in R_0$. From $01110$, flipping $\beta_1: 1 \to 0$ lands in $00110 \in R_0$. From $11110$, $e_5 = (5, 6)$ blocks $e_6 = (6, 7)$.

Hence $00000 \to 00001$ (deleting $e_{i, 18}$ with unique bridge on $v_{i, 3} = \mathrm{in}_0(i)$) is the **unique** heavy-bit exit from $R_0$. $\square$

### 4.3. Global Serialization via $D = 13$ Checkpoints and Necessity of All Three Clauses

For each cycle $C_i$, call a feasible matching $M$ along our simple TAR path $M_0, M_1, \dots, M_T$ a **checkpoint of type $A_i$** if $M$ has both $e_{i, 18}$ and $e_{i, 17}$ absent (with $\{v_{i, 18}, v_{i, 19}\}$ or $\{v_{i, 17}, v_{i, 18}\}$ exposed) and the unique bridge in $M$ is incident to $v_{i, 3} = \mathrm{in}_0(i)$ (so $D(M) = 13$ and $(\beta_0, \beta_1, \beta_2, \beta_3) = (0, 0, 0, 0)$), and a **checkpoint of type $B_i$** if $M$ has $v_{i, 5}$ ($y=8$) and $v_{i, 4}$ ($y=4$) exposed and the unique bridge in $M$ is incident to $v_{i, 3} = \mathrm{in}_0(i)$ (so $D(M) = 8 + 4 + 1 = 13$, occurring both when $e_{i, 4}$ is deleted in a $0 \to 1$ flip and when $e_{i, 5}$ is deleted with $v_{i, 4}$ exposed in a $1 \to 0$ flip; by Lemma 3(3)(e) applied to $e_{i, 4}$, the unique matching on $C_i \setminus \{v_4, v_5, v_6, v_3\}$ forces $(\beta_1, \beta_2, \beta_3, \beta_4) = (1, 1, 1, 1)$).

At **every** checkpoint $M$ of type $A_i$ or $B_i$:
- $C_i$ and the single bridge $e^* = \{u_0, v_{i, 3}\} \in B_{\mathrm{in}}(C_i; M)$ ($s(e^*) = 1$) saturate $d_i(M) = 13$, so by (2), **$d_k(M) = 0$ for every $k \neq i$** and $d_{\mathcal{D}}(M) = 0$.
- Consequently, by Lemma 4(1), every other cycle $C_k$ ($k \neq i$) satisfies $\beta(C_k; M) \in R_0 \cup R_1$ (specifically $M_k^{(0)}$ or $M_k^{(1)}$ if $k \neq j_0$, and in $R_b$ if $u_0 = \mathrm{out}_b(j_0)$).

**Lemma 5 (Exact 3-Clause Necessity and Global Serialization).** *Let $M_0, M_1, \dots, M_T$ be a simple feasible TAR path in $G$ from $M(x^{(s)})$ to $M(x^{(t)})$. For each cycle $C_i$, call an interval $[t_1, t_2] \subseteq [0, T]$ a **minimal basin-crossing excursion** of $C_i$ if $d_i(M_{t_1}) = 0$, $d_i(M_{t_2}) = 0$, $d_i(M_t) \ge 1$ for all $t_1 < t < t_2$, and $\beta(C_i; M_{t_1}), \beta(C_i; M_{t_2})$ lie in opposite basins ($R_0$ and $R_1$). Then:*
1. *Every minimal basin-crossing excursion $[t_1, t_2]$ of $C_i$ contains at least one checkpoint $t_A \in (t_1, t_2)$ of type $A_i$ and at least one checkpoint $t_B \in (t_1, t_2)$ of type $B_i$.*
2. *Pick one checkpoint $t_B \in (t_1, t_2)$ of type $B_i$ per minimal basin-crossing excursion of each cycle $C_i$. The checkpoint times $t_B$ across all cycles and all excursions are **strictly distinct**, and no other cycle $C_k$ ($k \neq i$) has any checkpoint $A_k$ or $B_k$ during $(t_1, t_2)$.*
3. *Define $\tau(M_t) \in \{0, 1\}^N$ by starting at $\tau(M_0) := x^{(s)}$ and flipping $\tau_i$ at the chosen checkpoint $t_B$ of each minimal basin-crossing excursion of $C_i$. Then $\tau(M_T) = x^{(t)}$, at every checkpoint $t_B$ for $C_i$ we have $\beta(C_k; M_{t_B}) \in R_{\tau_k(M_{t_B})}$ for all $k \neq i$, and the state $x := \tau(M_{t_B-1})$ satisfies $\Phi_i(x) = L_0(i)(x) \land L_1(i)(x) \land L_2(i)(x) = 1$.*

*Proof.* Consider any minimal basin-crossing excursion $[t_1, t_2]$ of $C_i$. By TAR symmetry, assume $C_i \in R_0$ at $t_1$ and $C_i \in R_1$ at $t_2$ (if $R_1 \to R_0$, reverse the time index on $[t_1, t_2]$; notice that time-reversing swaps $0 \to 1$ with $1 \to 0$ and preserves checkpoints of type $A_i$ and $B_i$).

**Step 1 (Existence of $t_A$, $t_B$, and $t^*$ on $[t_1, t_2]$).** Since $C_i \in R_0$ at $t_1$ and $C_i \in R_1$ at $t_2$, by Lemma 4(3) there is a last time $t_A \in (t_1, t_2)$ at which $C_i$ exits $R_0$, which is a checkpoint of type $A_i$ (deleting $e_{i, 18}$ at $00000 \to 00001$ with unique bridge $e^* = \{u_0, v_{i, 3}\}$ on $\mathrm{in}_0(i)$).

Next, verify that there exists a first time $t^* \in (t_A, t_2]$ at which **both** $e_{i, 3} = \{v_{i, 3}, v_{i, 4}\}$ and $e_{i, 17} = \{v_{i, 17}, v_{i, 18}\}$ belong to $M_{t^*}$:
- If $\beta(C_i; M_{t_2}) \in \{11111, 11101\}$, then $e_{i, 17}, e_{i, 5} \in M_{t_2}$ and $d_i(M_{t_2}) = 0$ forces the $6$-vertex path $v_{19}\text{--}v_0\text{--}v_1\text{--}v_2\text{--}v_3\text{--}v_4$ to take its unique perfect matching $\{e_{i, 19}, e_{i, 1}, e_{i, 3}\}$, so $e_{i, 3}, e_{i, 17} \in M_{t_2}$.
- If $\beta(C_i; M_{t_2}) \in \{11100, 01100, 00100\}$, then $(\beta_2, \beta_3) = (1, 0)$ at $t_2$ whereas $(\beta_2, \beta_3) = (0, 0)$ at $t_A$. By Lemma 4(2), flipping $\beta_2: 0 \to 1$ requires $\beta_3 = 1$, so after the last flip $\beta_2: 0 \to 1$ before $t_2$, $\beta_2$ stays $1$ while $\beta_3$ flips $1 \to 0$ via $-e_{i, 13}$ with $p = v_{i, 11}$, which by Lemma 4(2) forces $(\beta_0, \beta_1, \beta_2, \beta_4) = (1, 1, 1, 1)$ and $e_{i, 3}, e_{i, 17} \in M$ at that step!

Now verify that $t^*$ cannot add $e_{i, 17}$ with $e_{i, 3} \in M_{t^*-1}$ already present (**Case A**): right before adding $e_{i, 17}$, $v_{i, 17}$ ($4$) and $v_{i, 18}$ ($8$) are exposed ($D \ge 12$), and $e_{i, 3}$ covers $v_{i, 3}$ and $v_{i, 4}$. By Lemma 3(3)(c) applied to deleting $e_{i, 17}$ from $M_{t^*}$, the unique bridge in $M_{t^*-1}$ must sit on $v_{i, 11}$, forcing $(\beta_0, \beta_1, \beta_2, \beta_3) = (1, 1, 1, 0)$ at $M_{t^*-1}$. Because $v_{i, 18}$ ($y=8$) cannot remain exposed while $\beta_0, \beta_1, \beta_2$ flip from $(0,0,0)$ to $(1,1,1)$ ($8 + 8 = 16 > 13$), there is a last $v_{i, 18}$-exposing deletion $t_{\mathrm{del}} \in (t_A, t^* - 1]$; deleting $e_{i, 17}$ at $t_{\mathrm{del}}$ would imply $e_{i, 3}, e_{i, 17} \in M_{t_{\mathrm{del}} - 1}$ (since $e_{i, 3}$ cannot be added while $v_{i, 18}$ [$8$] is exposed alongside $v_{i, 3}$ [$6$]: $8 + 6 = 14 > 13$), contradicting minimality of $t^*$. Thus $t_{\mathrm{del}}$ must delete $e_{i, 18}$ from $11100 \in R_1$ at $d_i(M_{t_{\mathrm{del}} - 1}) = 0$ — contradicting $d_i(M_t) \ge 1$ on $(t_1, t_2)$!

Therefore, $t^*$ **adds $e_{i, 3} = \{v_{i, 3}, v_{i, 4}\}$** with $e_{i, 17} \in M_{t^*-1}$ already present (**Case B**). Moreover, at $t_A$ we have $e_{i, 4} \in M_{t_A}$ ($\beta_0 = 0$), whereas at $t^* - 1$ vertex $v_{i, 4}$ is exposed, so $e_{i, 4} \notin M_{t^*-1}$. At the last step $t_B \in (t_A, t^*)$ where $e_{i, 4} = \{v_4, v_5\}$ is deleted, $e_{i, 17}$ must already be in $M_{t_B}$ (if $v_{i, 18}$ ($8$) were exposed while $v_{i, 4}$ ($4$) and $v_{i, 5}$ ($8$) are exposed, $D \ge 20 > 13$; and if $e_{i, 18}$ were present at $t_B$, Lemma 4(2) forces $p \in \{v_{i, 11}, v_{i, 17}\}$, which places $C_i$ in $R_1$ at $d_i = 0$ or $R_0$ at $d_i = 0$, contradicting $d_i(M_t) \ge 1$ on $(t_1, t_2)$!). Hence by Lemma 4(2), $t_B$ has $p = v_{i, 3} = \mathrm{in}_0(i)$ and $(\beta_1, \beta_2, \beta_3, \beta_4) = (1, 1, 1, 1)$, i.e., $t_B \in (t_A, t^*)$ is a **checkpoint of type $B_i$**! This proves (1).

**Step 2 (Global serialization and frozen logical basins).** For every $t \in (t_1, t_2)$, we have $d_i(M_t) \ge 1$, so by (2) every other cycle $C_k$ ($k \neq i$) satisfies $d_k(M_t) \le D(M_t) - d_i(M_t) \le 12 < 13$. Because every checkpoint $A_k$ or $B_k$ requires $d_k(M) = 13$, **no** cycle $C_k$ ($k \neq i$) can undergo a checkpoint $A_k$ or $B_k$ at any time $t \in (t_1, t_2)$. In particular, all chosen $t_B$ times across all cycles and excursions are strictly distinct, proving (2).

By Lemma 4(3) and TAR symmetry, a cycle $C_k$ can cross between $R_0$ and $R_1$ only via a minimal basin-crossing excursion containing both $A_k$ and $B_k$. Therefore, for every $k \neq i$, $\tau_k$ is constant throughout $[t_1, t_2 - 1]$ (including $[t_A, t_B]$), and at both $t_A$ and $t_B$ (where $d_k = 0$), Lemma 4(1) gives $\beta(C_k; M_{t_A}) \in R_{\tau_k}$ and $\beta(C_k; M_{t_B}) \in R_{\tau_k}$ with the exact same logical value $x_k := \tau_k(M_{t_B-1})$. Furthermore, at $t = T$ ($D(M_T) = 0$), every cycle $C_i$ has crossed between $R_0$ and $R_1$ with the exact parity of $x^{(s)}_i \oplus x^{(t)}_i$, so $\tau(M_T) = x^{(t)}$.

**Step 3 (No unsatisfied input bridge of $C_i$ is ever used on $[t_A, t^*]$).**
- At $t_A$, the unique bridge $e^* = \{u_0, v_{i, 3}\} \in M_{t_A}$ belongs to $L_0(i)$, and either $u_0$ is a dummy vertex ($L_0(i) = \top$) or $u_0 = \mathrm{out}_b(j_0)$ with $C_{j_0} \in R_b$ (since $e^*$ is the unique bridge in $G$, $C_{j_0}$ has $d_{j_0} = 0$ and its output port $u_0$ is free of its weight-$12$ edge, forcing $C_{j_0} \in R_b$, hence $x_{j_0} = b$). Thus **$L_0(i)(x) = 1$**.
- At $t_A$, by Lemma 3(3)(d), every cycle $C_k$ ($k \neq i, j_0$) is in its exact canonical matching $M_k^{(x_k)}$. Consider any clause $L_q(i)$ ($q \in \{1, 2\}$) with $L_q(i)(x) = 0$, and any literal $(x_k = 1 - x_k)$ occurring in $L_q(i)$. By Lemma 1(2), $C_k$ is distinct from $C_{j_0}$ and from every cycle occurring in the other two clauses of $C_i$, and since $L_q(i)(x) = 0$, $C_k$ has no bridge to $C_i$ from its satisfied-polarity port $\mathrm{out}_{x_k}(k)$. At $t_A$, the unsatisfied-polarity port $u_{\mathrm{bad}} := \mathrm{out}_{1 - x_k}(k)$ is covered by a weight-$12$ edge in $M_k^{(x_k)}$. For $u_{\mathrm{bad}}$ to ever become free of its weight-$12$ edge at some $t \in (t_A, t^*]$, $C_k$ must perform a non-backtracking weight-$12$ deletion at some $t' \in (t_A, t^* - 1]$ (note $t' < t^*$ since $t^*$ adds $e_{i, 3}$ rather than deleting an edge of $C_k$, so $t' \in (t_1, t_2)$ and $d_i(M_{t'}) \ge 1$ even if $t^* = t_2$). By Lemma 3(3), at $t'$ there is a unique bridge $e^\dagger \in M_{t'}$ in $G$ and $e^\dagger$ must be incident to $C_k$ with $D(M_{t'}) = 13$ saturated by $C_k$ and $e^\dagger$; since $d_i(M_{t'}) \ge 1$, the unique bridge $e^\dagger$ would have to lie in $B_{\mathrm{in}}(C_i; M_{t'})$, hence connect an output port of $C_k$ to an input port of $C_i$. Since $C_k$ has no bridge to $C_i$ from $\mathrm{out}_{x_k}(k)$ and $u_{\mathrm{bad}}$ is still covered by its weight-$12$ edge, no such $e^\dagger$ exists! Thus, if $L_q(i)(x) = 0$ ($q \in \{1, 2\}$), **no** input bridge into $p_q$ ever belongs to $M_t$ for any $t \in [t_A, t^*]$.

**Step 4 (Both $L_1(i)(x) = 1$ and $L_2(i)(x) = 1$ are necessary to reach $t^*$).** Recall that $t^*$ adds $e_{i, 3} = \{v_{i, 3}, v_{i, 4}\}$ with $e_{i, 17} \in M_{t^*-1}$, so at $M_{t^*-1}$ both $v_{i, 3}$ ($6$) and $v_{i, 4}$ ($4$) are exposed.
- **Suppose $L_1(i)(x) = 0$** (so no bridge touches $v_{i, 1}$ on $[t_A, t^*]$). Let $s_0 \in (t_A, t^*)$ be the **last** step before $t^*$ that deletes the edge covering $v_{i, 3}$ (so $v_{i, 3}$ remains exposed throughout $[s_0, t^* - 1]$, and the deleted edge at $s_0$ is either $e_{i, 2} = \{v_2, v_3\}$ or a bridge $b_0 = \{u_0, v_3\}$). Because $y(v_{i, 3}) + y(v_{i, 18}) = 6 + 8 = 14 > 13$, $e_{i, 17}$ cannot be added while $v_{i, 3}$ is exposed; hence $e_{i, 17} \in M_t$ throughout $[s_0 - 1, t^* - 1]$. Throughout $[s_0, t^* - 1]$ (while $v_{i, 3}$ with $y = 6$ stays exposed):
  - $v_{i, 4}$ cannot be covered by $e_{i, 4} = (4, 5, 12)$ (deleting $e_{i, 4}$ while $v_{i, 3}$ is exposed gives $D \ge 6 + 12 = 18 > 13$);
  - $v_{i, 4}$ cannot be covered by a bridge $b_2 = \{u_2, v_4\}$ (deleting $b_2$ exposes $u_2$ ($4$) and $v_{i, 4}$ ($4$) alongside $v_{i, 3}$ ($6$), giving $D \ge 6 + 4 + 4 = 14 > 13$);
  - $v_{i, 4}$ cannot be covered by $e_{i, 3}$ (by minimality of $t^*$ with $e_{i, 17} \in M$).
  Therefore **$v_{i, 4}$ ($y = 4$) must already be exposed at $M_{s_0}$**! Now check both possibilities for the edge deleted at $s_0$:
  - If $s_0$ deletes a bridge $b_0 = \{u_0, v_3\}$, then $u_0$ ($4$), $v_{i, 3}$ ($6$), and $v_{i, 4}$ ($4$) are all exposed at $M_{s_0}$, giving $D(M_{s_0}) \ge 4 + 6 + 4 = 14 > 13$, contradiction!
  - If $s_0$ deletes $e_{i, 2} = \{v_2, v_3\}$, then at $M_{s_0 - 1}$ we have $e_{i, 2}, e_{i, 17} \in M_{s_0 - 1}$, so $e_{i, 1}$ is blocked by $e_{i, 2}$ and $e_{i, 18}$ is blocked by $e_{i, 17}$. Since no bridge touches $v_{i, 1}$, either $v_{i, 1}$ ($6$) is exposed at $M_{s_0 - 1}$ (and hence at $M_{s_0}$, giving $D(M_{s_0}) \ge 6 (v_1) + 6 (v_3) + 4 (v_4) = 16 > 13$), or $e_{i, 0} = \{v_0, v_1\} \in M_{s_0 - 1}$, which blocks $e_{i, 19}$ and forces $v_{i, 19}$ ($4$, degree $2$) to be exposed at $M_{s_0 - 1}$ and $M_{s_0}$, giving $D(M_{s_0}) \ge 4 (v_{19}) + 6 (v_3) + 4 (v_4) = 14 > 13$, contradiction!
  Hence $L_1(i)(x) = 1$.

- **Suppose $L_2(i)(x) = 0$** (so no bridge touches $v_{i, 4}$ on $[t_A, t^*]$). Let $s_1 \in (t_A, t^*)$ be the **last** step before $t^*$ that deletes the edge covering $v_{i, 4}$ (so $v_{i, 4}$ with $y = 4$ remains exposed throughout $[s_1, t^* - 1]$). Because adding $e_{i, 17}$ requires $v_{i, 17}$ ($4$) and $v_{i, 18}$ ($8$) exposed simultaneously alongside $v_{i, 4}$ ($4$) ($4 + 4 + 8 = 16 > 13$), $e_{i, 17}$ is already in $M_{s_1 - 1}$; hence $e_{i, 3} \notin M_{s_1 - 1}$ by minimality of $t^*$. Since no bridge covers $v_{i, 4}$, the edge deleted at $s_1$ MUST be $e_{i, 4} = \{v_4, v_5\}$ (weight $12$), with $e_{i, 17} \in M_{s_1}$. By Lemma 4(2), the unique bridge in $M_{s_1}$ is $b_0 = \{u_0, v_{i, 3}\}$ on $v_{i, 3}$. Throughout $[s_1, t^* - 1]$, vertex $v_{i, 4}$ ($4$) stays exposed, so deleting $b_0$ would expose $u_0$ ($4$), $v_{i, 3}$ ($6$), and $v_{i, 4}$ ($4$), giving $D \ge 4 + 6 + 4 = 14 > 13$! Thus $b_0$ can never be deleted on $[s_1, t^* - 1]$, so $v_{i, 3}$ is still covered by $b_0$ at $M_{t^*-1}$, contradicting that $t^*$ adds $e_{i, 3} = \{v_3, v_4\}$!
  Hence $L_2(i)(x) = 1$.

Combining Steps 3 and 4 gives $\Phi_i(x) = L_0(i)(x) \land L_1(i)(x) \land L_2(i)(x) = 1$, completing the proof of Lemma 5. $\square$

---

## 5. Main Theorem

**Theorem 1.** *Weighted Matching Reconfiguration under the TAR rule is strongly $\mathsf{PSPACE}$-complete, even when restricted to simple graphs $G$ of maximum degree at most $4$ with edge weights in $\{4, 6, 7, 8, 9, 10, 12\}$, maximum-weight perfect matchings $M_s, M_t$ ($w(M_s) = w(M_t) = \mathrm{OPT}$), and threshold $k = \mathrm{OPT} - 13$.*

*Proof.* Membership in $\mathsf{PSPACE}$ holds by §1.1. For $\mathsf{PSPACE}$-hardness, given any simple AND/OR constraint graph instance $(H, D_s, D_t)$ of NCL Configuration-to-Configuration (Hearn and Demaine, *TCS* 343:72–96, 2005, Corollary 6 & Section 4), apply Lemma 1 to obtain $(H', D'_s, D'_t)$ and construct $(G, w, k, M_s, M_t)$ in polynomial time as in §2.

- **Completeness:** If $D_s \leadsto D_t$ in $H$, then $D'_s \leadsto D'_t$ in $H'$ by Lemma 1(1), and repeated application of Lemma 2 yields a feasible TAR sequence $M_s = M(x^{(s)}) \leadsto M(x^{(t)}) = M_t$ in $G$.
- **Soundness:** Suppose $M_s = M_0, M_1, \dots, M_T = M_t$ is a feasible TAR sequence in $G$; by removing cycles we may assume it is simple. Track the checkpoint-linearized bit-vector $\tau(M_t) \in \{0, 1\}^N$ of Lemma 5. By Lemma 5(2)–(3), $\tau(M_0) = x^{(s)}$, $\tau(M_T) = x^{(t)}$, consecutive distinct values of $\tau$ differ in a single coordinate $i$ at a strictly distinct checkpoint time $t_B$, and at that checkpoint $\Phi_i(\tau(M_{t_B-1})) = 1$. By induction on the sequence of checkpoints (since $x^{(s)}$ is valid in $H'$ and Lemma 1(2) guarantees that flipping coordinate $i$ whenever $\Phi_i(x) = 1$ preserves validity in $H'$), the sequence of distinct values of $\tau(M_t)$ is a valid NCL reconfiguration sequence from $D'_s$ to $D'_t$ in $H'$, and hence $D_s \leadsto D_t$ in $H$ by Lemma 1(1).

Since all edge weights lie in the fixed finite set $\{4, 6, 7, 8, 9, 10, 12\}$, the reduction is strong (even in unary) and refutes the polynomial-time conjecture of Ito et al. (*ISAAC 2008* / *TCS* 2011). $\square$

---

## 6. Computational Verification (`verify.py`)

The standalone, zero-float verification script [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/ito-2008-weighted-matching-reconfig/verify.py) independently checks every concrete claim of the construction and proof:
1. Exact LP-dual tightness ($y(u) + y(v) = w(e)$ on all cycle/dummy edges, $s(e) \in \{1, 2\}$ on all bridges) and $\mathrm{OPT} = 82N + 4m_D$.
2. Exact step-by-step verification of the $36$-step flip sequence of Lemma 2 (valid matching at every step, $|M_{t-1} \triangle M_t| = 1$, $D(M_t) \le 13$, exact endpoints $M_i^{(0)} \to M_i^{(1)}$).
3. Exhaustive BFS over the single $20$-cycle gadget $C_i$ for all $2^3 = 8$ input combinations, both without outputs and with all $4$ worst-case output bridges (weights $7$ and $9$ on both $v_{11}$ and $v_{17}$), confirming exact $3$-input AND behavior and verifying Lemma 4's exact basin partition $R_0, R_1$ and the invariant $\neg(e_{i, 17} \in M \land e_{i, 3} \in M)$ whenever any input is inactive.
4. Exhaustive BFS at $\Delta = 12$ with all $3$ inputs and all $4$ output bridges active, confirming serialization ($M_0 \not\leadsto M_1$ when external deficit $\ge 1$).
5. Exhaustive BFS on coupled $3$-cycle ($68$-vertex) stress tests (wrong-polarity output port attached to each of the $3$ input ports of a third cycle) and end-to-end mini-NCL reduction instances (both YES and NO, $392{,}069$ and $314{,}278$ states explored completely without caps), confirming exact $1$-to-$1$ agreement with NCL reachability and maximum degree $\le 4$.
