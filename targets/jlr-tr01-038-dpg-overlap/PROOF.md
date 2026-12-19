# Complexity of Recognizing Non-Overlapping PAR-Output DPGs and Exact Multiplicity Thresholds (`ECCC TR01-038`, 2001)

## 1. Exact Primary-Source Statement & Scope

From Andreas Jakoby, Maciej Liśkiewicz, and Rüdiger Reischuk, *"Approximating Schedules for Dynamic Graphs Efficiently"*, Electronic Colloquium on Computational Complexity, Report No. 38 (`ECCC TR01-038`, May 14, 2001), §4 (p. 10) and §8 (*Conclusion*, p. 23, verified verbatim from `tools/.eccc_cache/TR01-038.pdf`, rendered pages 2–6, 8–10, 12–13, 15–20, 23):

> **§8 (p. 23, verbatim).** *"Our technical tool to obtain this bound is a careful analysis of the maximum overlap between different subruns that cannot be avoided. This linear upper bound may not be tight, but a precise analysis of overlap that cannot be avoided seems complicated. We have not even succeeded to design a DPG requiring overlap 2. **Furthermore, how can one efficiently recognize DPGs which possess non-overlapping runs and can one find such runs fast?**"*

**Exact Definitions (`TR01-038` Defs. 1–2, Lem. 1, Def. 6, Cor. 5, pp. 2–4, 8, 17):**
- A **PAR-output DPG** $\mathcal{G} = (V, E, I, O)$ is a finite simple DAG $(V, E)$ (parallel edges are allowed as shorthand and eliminated by subdividing with degree-1 dummy nodes without affecting executability or overlap, pp. 3 & 8) with $O(v) = \mathrm{PAR}$ for every non-sink $v$ and $I(v) \in \{\mathrm{ALT}, \mathrm{PAR}\}$.
- A **run** $H_{\mathcal{G}} = (W, F)$ is a DAG with partition $W = \bigsqcup_{v \in V} W(v)$ such that: (1) $|W(q)| = 1$ for every source $q$; (2) for every non-source $v$ and $w \in W(v)$, if $I(v) = \mathrm{ALT}$ then $w$ has a unique predecessor $y \in W(u)$ for some $u \in \mathrm{pred}(v)$, and if $I(v) = \mathrm{PAR}$ then $\mathrm{pred}_{H_{\mathcal{G}}}(w)$ contains exactly one node in $W(u)$ for each $u \in \mathrm{pred}(v)$; (3) for every non-sink $v$ and $w \in W(v)$, $\mathrm{succ}_{H_{\mathcal{G}}}(w)$ contains exactly one node in $W(u')$ for each $u' \in \mathrm{succ}(v)$.
- By Lemma 1 (p. 8), for an executable PAR-output DPG $\mathcal{G}$, the characteristic vector $\chi(\mathcal{G}) = (|W(v)|)_{v \in V}$ and maximum multiplicity $\mu(\mathcal{G}) := \max_{v \in V} |W(v)|$ are independent of the run and computable in polynomial time.
- For $w \in W$, the **subrun** $\mathcal{R}(w)$ is the subgraph of $H_{\mathcal{G}}$ induced by $w$ and all its ancestors. A run $H_{\mathcal{G}}$ is **$k$-overlapping** iff $|\mathcal{R}(w) \cap W(v)| \le k + 1$ for all $w \in W$ and $v \in V$; it is **non-overlapping** iff $k = 0$. The overlap function is $\gamma(\mathcal{G}) := \min\{k : \mathcal{G} \text{ has a } k\text{-overlapping run}\}$.
- For any $\ell \ge 1$, the **complete $\ell$-level DPG** $\mathcal{C}_\ell$ (Definition 6, p. 17) has PAR nodes $u_1, \dots, u_\ell$ ($|W(u_k)| = k$) and ALT nodes $v_{i,j}$ ($1 \le i \le j$, $i + j \le \ell$) with edges $(u_i, v_{i,j}), (u_j, v_{i,j}), (v_{i,j}, u_{i+j})$. By Proposition 6 and Corollary 5 (p. 17), every executable PAR-output DPG $\mathcal{G}$ satisfies $\gamma(\mathcal{G}) \le \gamma(\mathcal{C}_{\mu(\mathcal{G})})$.

---

## 2. Main Results

1. **Theorem 1 ($\mathsf{NP}$-Completeness of Recognizing Non-Overlapping PAR-Output DPGs — Settling the §8 p. 23 Recognition & Fast-Construction Question).**
   Deciding whether an executable PAR-output DPG $\mathcal{G}$ admits a non-overlapping run ($\gamma(\mathcal{G}) = 0$) is **$\mathsf{NP}$-hard**, and is **$\mathsf{NP}$-complete** for polynomial-multiplicity (and in fact **constant-multiplicity $\mu(\mathcal{G}) = 12$**) executable PAR-output DPGs. Hardness holds already for **simple DAGs** (no multiedges) with a **single source**, **constant multiplicity $\mu(\mathcal{G}) = 12$**, constant depth $8$, and linear run size $|W| \le 12|\mathcal{G}|$ (and also with a single sink and $\mu(\mathcal{G}) \le 12|\mathcal{G}|$, or with binary `ALT` in-degree). Consequently, unless $\mathsf{P} = \mathsf{NP}$, no polynomial-time (nor even output-polynomial-time) algorithm can recognize PAR-output DPGs with non-overlapping runs or construct a non-overlapping run whenever one exists.

2. **Theorem 2 (Exact Multiplicity Threshold $\mu = 9$ vs. $\mu = 10$ for Nonzero Overlap).**
   - **(a)** $\gamma(\mathcal{C}_9) = 0$: **every** executable PAR-output DPG $\mathcal{G}$ with $\mu(\mathcal{G}) \le 9$ admits a non-overlapping run (decidable in $O(1)$ time once executability is checked, with a non-overlapping run constructible in polynomial time via `TR01-038` §5).
   - **(b)** This threshold is **exact**: there is an explicit $17$-node ($25$-node simple) executable PAR-output DPG $\mathcal{G}_{10} \subseteq \mathcal{C}_{10}$ with $\mu(\mathcal{G}_{10}) = 10$ (strictly smaller than `TR01-038` Figure 6's $\mu = 12$) satisfying $\gamma(\mathcal{G}_{10}) = 1$.

3. **Theorem 3 (Closed-Form Circle-Arc Bound: $\gamma(\mathcal{C}_{23}) \le 1$, hence No Overlap-$2$ DPG Exists with $\mu(\mathcal{G}) \le 23$).**
   Using a Circle-Arc Neighbor Transitivity Lemma on $\mathbb{Z}/34\mathbb{Z}$ with the exact integer Fibonacci rotation $x_t = (13 t) \bmod 34$, we construct an explicit $1$-overlapping run of the complete $23$-level DPG $\mathcal{C}_{23}$. Hence **every** executable PAR-output DPG with $\mu(\mathcal{G}) \le 23$ satisfies $\gamma(\mathcal{G}) \le 1$. Combined with `TR01-038` Theorem 4's halving recursion, this improves Theorem 2's bound to $\gamma(\mathcal{G}) \le \max\bigl(1,\; 1 + \lfloor \log_2(\mu(\mathcal{G}) / 12) \rfloor\bigr)$ (in particular, $\gamma(\mathcal{G}) \le 2$ for all $\mu(\mathcal{G}) \le 47$). *(Note: the companion question of whether any PAR-output DPG satisfies $\gamma(\mathcal{G}) \ge 2$ remains open; by Theorem 3 any such example must satisfy $\mu(\mathcal{G}) \ge 24$.)*

---

## 3. Proof of Theorem 1 ($\mathsf{NP}$-Completeness of $\gamma(\mathcal{G}) = 0$)

### Membership in $\mathsf{NP}$ (for polynomial multiplicity $\mu(\mathcal{G}) \le \mathrm{poly}(|\mathcal{G}|)$)

Given a PAR-output DPG $\mathcal{G} = (V, E, I, O)$, Lemma 1 (`TR01-038` p. 8) computes $\chi(\mathcal{G})$ and checks executability in polynomial time. When $\mu(\mathcal{G}) \le \mathrm{poly}(|\mathcal{G}|)$, any run $H_{\mathcal{G}} = (W, F)$ has $|W| = \sum_{v \in V} |W(v)| \le \mu(\mathcal{G})|V| = \mathrm{poly}(|\mathcal{G}|)$ vertices and at most $\mu(\mathcal{G})|E| = \mathrm{poly}(|\mathcal{G}|)$ edges. A nondeterministic polynomial-time verifier guesses $H_{\mathcal{G}} = (W, F)$ together with its partition $W = \bigsqcup_{v \in V} W(v)$, checks all local input/output conditions of Definition 1 at every $w \in W$, and computes the ancestor set $\mathcal{R}(w)$ of each $w \in W$ by BFS/DFS to verify $|\mathcal{R}(w) \cap W(v)| \le 1$ for all $w \in W$ and $v \in V$.

### $\mathsf{NP}$-Hardness via Reduction from Monotone `NAE-3-SAT` (3-Uniform Hypergraph 2-Colorability)

Recall that **3-Uniform Hypergraph 2-Colorability** (equivalently **Monotone Not-All-Equal 3-SAT**, Lovász 1973; Garey–Johnson `[SP4]`): given a 3-uniform hypergraph $\mathcal{H} = (\{1, \dots, n\}, \mathcal{E})$ where each hyperedge $C = \{p, q, r\} \in \mathcal{E}$ consists of $3$ distinct vertices, does there exist a $2$-coloring $x : \{1, \dots, n\} \to \{1, 2\}$ such that no hyperedge $C \in \mathcal{E}$ is monochromatic? This problem is $\mathsf{NP}$-complete.

Given $\mathcal{H} = (\{1, \dots, n\}, \mathcal{E})$ with $m = |\mathcal{E}|$, construct the simple, single-source PAR-output DPG $\mathcal{G}_{\mathcal{H}} = (V, E, I, O)$ on $15 + n + 2m$ vertices as follows (all non-sink nodes have $O(v) = \mathrm{PAR}$):

1. **Shared base gadget ($15$ vertices, subdividing parallel edges of `TR01-038` Fig. 6 with dummy `ALT` nodes):**
   - Unique source $a$ ($|W(a)| = 1$);
   - Dummy nodes $a_1, a_2$ with incoming edge from $a$ ($|W(a_1)| = |W(a_2)| = 1$);
   - $b = \mathrm{ALT}(a_1, a_2)$ ($|W(b)| = 2$);
   - $c = \mathrm{ALT}(a, b)$ ($|W(c)| = 3$);
   - Dummy nodes $b_1, b_2$ from $b$ ($|W(b_1)| = |W(b_2)| = 2$), and $d = \mathrm{ALT}(b_1, b_2)$ ($|W(d)| = 4$);
   - $e = \mathrm{ALT}(a, c)$ ($|W(e)| = 4$);
   - Dummy nodes $c_1, c_2$ from $c$ ($|W(c_1)| = |W(c_2)| = 3$), and $g = \mathrm{ALT}(c_1, c_2)$ ($|W(g)| = 6$);
   - Dummy nodes $g_1, g_2$ from $g$ ($|W(g_1)| = |W(g_2)| = 6$), and $j = \mathrm{ALT}(g_1, g_2)$ ($|W(j)| = 12$).
2. **Variable gadgets ($n$ vertices):** For each $r \in \{1, \dots, n\}$, add $f_r = \mathrm{PAR}(d, e)$ ($|W(f_r)| = 4$).
3. **Clause gadgets ($2m$ vertices):** For each hyperedge $C = \{p, q, r\} \in \mathcal{E}$ ($p < q < r$), add
   $$i_C = \mathrm{ALT}(f_p, f_q, f_r) \quad (|W(i_C)| = 12), \qquad k_C = \mathrm{PAR}(i_C, j) \quad (|W(k_C)| = 12).$$

*(Variants: Every edge connects distinct ordered nodes with no duplicate edges, so $\mathcal{G}_{\mathcal{H}}$ is a simple DAG, depth $8$, single source $a$, executable by Lemma 1, with $\mu(\mathcal{G}_{\mathcal{H}}) = 12$ and $|W| = 56 + 4n + 24m \le 12|V|$. If binary `ALT` in-degree is desired, split each $i_C$ into $i'_C = \mathrm{ALT}(f_p, f_q)$ ($8$) and $i_C = \mathrm{ALT}(i'_C, f_r)$ ($12$), preserving $\mu = 12$ and $\gamma$. If a single sink is also required, attach an `ALT` sink $S = \mathrm{ALT}(\{k_C : C \in \mathcal{E}\})$ (or binary `ALT` tree), preserving $\gamma$ with $\mu = 12m$.)*

### Claim: $\gamma(\mathcal{G}_{\mathcal{H}}) = 0 \iff \mathcal{H}$ is $2$-colorable.

#### ($\Rightarrow$) Soundness

Suppose $\mathcal{G}_{\mathcal{H}}$ admits a non-overlapping run $H = (W, F)$. Label $W(a) = \{u_0\}$, $W(b) = \{v_1, v_2\}$, and $W(c) = \{w_1, w_2, w_3\}$ so that $w_1$ has predecessor $v_1$, $w_2$ has predecessor $v_2$, and $w_3$ has predecessor $u_0$. For any $y \in W$, define its $(b, c)$-profile $\pi(y) := (\mathcal{R}(y) \cap W(b),\; \mathcal{R}(y) \cap W(c))$. Since $H$ is non-overlapping, each coordinate of $\pi(y)$ has size at most $1$; write $1, 2, \emptyset$ for $\{v_1\}, \{v_2\}, \emptyset$ in the first coordinate and $1, 2, 3, \emptyset$ for $\{w_1\}, \{w_2\}, \{w_3\}, \emptyset$ in the second.

- In $W(d)$, the $4$ instances have profiles $(1, \emptyset), (1, \emptyset), (2, \emptyset), (2, \emptyset)$.
- In $W(e)$, the $4$ instances have profiles $(1, 1), (2, 2), (\emptyset, 3), (\emptyset, \emptyset)$.
- Consider any variable node $f_r = \mathrm{PAR}(d, e)$. Under $0$-overlap on $W(b)$, the element $(1, 1) \in W(e)$ must pair with one $(1, \emptyset) \in W(d)$ (yielding profile $(1, 1)$), and $(2, 2) \in W(e)$ must pair with one $(2, \emptyset) \in W(d)$ (yielding profile $(2, 2)$). The remaining two elements of $W(d)$ have profiles $(1, \emptyset)$ and $(2, \emptyset)$, and must pair with $(\emptyset, 3)$ and $(\emptyset, \emptyset)$ in $W(e)$.
- Define $x(r) \in \{1, 2\}$ to be the unique value $\ell \in \{1, 2\}$ such that $(\ell, \emptyset) \in W(d)$ pairs with $(\emptyset, 3) \in W(e)$ in $W(f_r)$. Then the multiset of $(b, c)$-profiles in $W(f_r)$ is:
  $$\begin{aligned}
  x(r) = 1: &\quad \{(1, 1),\; (2, 2),\; (1, 3),\; (2, \emptyset)\}, \\
  x(r) = 2: &\quad \{(1, 1),\; (2, 2),\; (2, 3),\; (1, \emptyset)\}.
  \end{aligned}$$
- Now take any clause $C = \{p, q, r\} \in \mathcal{E}$ and its node $k_C = \mathrm{PAR}(i_C, j)$. The multiset of profiles in $W(j)$ consists of $4$ copies of $(1, 1)$, $4$ copies of $(2, 2)$, and $4$ copies of $(\emptyset, 3)$. In a $0$-overlapping matching between $W(i_C) = W(f_p) \sqcup W(f_q) \sqcup W(f_r)$ and $W(j)$:
  - Any $y \in W(i_C)$ matched with a $(1, 1)$-instance of $W(j)$ must have $\pi(y) \in \{(1, 1), (1, \emptyset), (\emptyset, 1), (\emptyset, \emptyset)\}$. Examining the two multisets above, $W(f_s)$ contains exactly $1$ such instance if $x(s) = 1$, and $2$ such instances if $x(s) = 2$. Thus if $x(p) = x(q) = x(r) = 1$, at most $1 + 1 + 1 = 3$ instances of $W(i_C)$ can match the $4$ instances of $(1, 1)$ in $W(j)$, a contradiction.
  - Symmetrically, any $y \in W(i_C)$ matched with a $(2, 2)$-instance of $W(j)$ must have $\pi(y) \in \{(2, 2), (2, \emptyset), (\emptyset, 2), (\emptyset, \emptyset)\}$. Each $W(f_s)$ contains $1$ such instance if $x(s) = 2$, and $2$ if $x(s) = 1$. Thus if $x(p) = x(q) = x(r) = 2$, at most $3 < 4$ instances of $W(i_C)$ can match the $4$ instances of $(2, 2)$ in $W(j)$, a contradiction.

Hence no hyperedge $C \in \mathcal{E}$ is monochromatic, so $x : \{1, \dots, n\} \to \{1, 2\}$ is a valid $2$-coloring of $\mathcal{H}$.

#### ($\Leftarrow$) Completeness

Conversely, let $x : \{1, \dots, n\} \to \{1, 2\}$ be a valid $2$-coloring of $\mathcal{H}$. Build a run $H = (W, F)$ of $\mathcal{G}_{\mathcal{H}}$ as follows:
1. All `ALT` nodes in the base gadget and all $i_C$ have canonical bijections along their incoming edges (disjointly copying predecessors). Note that every base-gadget node up to $d, e, j$ is purely `ALT`-built from $a$, so its subruns are simple paths and are automatically $0$-overlapping.
2. For each $r \in \{1, \dots, n\}$, choose the bijection at $f_r = \mathrm{PAR}(d, e)$ matching $(1, 1) \leftrightarrow (1, \emptyset)$, $(2, 2) \leftrightarrow (2, \emptyset)$, $(\emptyset, 3) \leftrightarrow (x(r), \emptyset)$, and $(\emptyset, \emptyset) \leftrightarrow (3 - x(r), \emptyset)$.
   - Check overlap at every $w \in W(f_r)$: the common ancestors of $d$ and $e$ are $\{a, a_1, a_2, b\}$. Since $|W(a)| = |W(a_1)| = |W(a_2)| = 1$, overlap can only occur at $W(b)$; by construction, every matched pair agrees on $W(b)$ (or has $\emptyset$ on the $e$-side), so $|\mathcal{R}(w) \cap W(v)| \le 1$ for all $v \in V$.
3. For each clause $C = \{p, q, r\} \in \mathcal{E}$, since $C$ is not monochromatic, let $n_1 = |\{s \in C : x(s) = 1\}| \in \{1, 2\}$ and $n_2 = 3 - n_1 \in \{1, 2\}$. Then the $12$ elements of $W(i_C) = W(f_p) \sqcup W(f_q) \sqcup W(f_r)$ have $(b, c)$-profiles:
   $$(1, 1)^3,\quad (2, 2)^3,\quad (1, 3)^{n_1},\quad (2, 3)^{n_2},\quad (2, \emptyset)^{n_1},\quad (1, \emptyset)^{n_2}.$$
   Since $n_1 \ge 1$ and $n_2 \ge 1$, match $W(i_C)$ with $W(j) = \{(1, 1)^4, (2, 2)^4, (\emptyset, 3)^4\}$ by pairing:
   - the $4$ copies of $(1, 1) \in W(j)$ with the $3$ copies of $(1, 1)$ plus $1$ copy of $(1, \emptyset)$ in $W(i_C)$;
   - the $4$ copies of $(2, 2) \in W(j)$ with the $3$ copies of $(2, 2)$ plus $1$ copy of $(2, \emptyset)$ in $W(i_C)$;
   - the $4$ copies of $(\emptyset, 3) \in W(j)$ with the $n_1$ copies of $(1, 3)$, $n_2$ copies of $(2, 3)$, remaining $n_1 - 1$ copies of $(2, \emptyset)$, and remaining $n_2 - 1$ copies of $(1, \emptyset)$ in $W(i_C)$ (note $n_1 + n_2 + (n_1 - 1) + (n_2 - 1) = 2(n_1 + n_2) - 2 = 4$).
   - Check overlap at every $w \in W(k_C)$: the common ancestors of $i_C$ and $j$ in $\mathcal{G}_{\mathcal{H}}$ are precisely $\{a, a_1, a_2, b, c\}$ (no node in $\{b_1, b_2, d, e, f_1, \dots, f_n, i_C\}$ is an ancestor of $j$, and no node in $\{c_1, c_2, g, g_1, g_2, j\}$ is an ancestor of $i_C$). Since $|W(a)| = |W(a_1)| = |W(a_2)| = 1$, and every matched pair above is compatible on both $W(b)$ and $W(c)$ (no pair merges $v_1$ with $v_2$, nor two distinct $w_\alpha \neq w_\beta$), we obtain $|\mathcal{R}(w) \cap W(v)| \le 1$ for every $w \in W(k_C)$ and every $v \in V$. (And if a single `ALT` sink $S$ is appended, each $w \in W(S)$ inherits the subrun of its unique predecessor $w' \in W(k_C)$, preserving $0$-overlap.)

Therefore $H$ is a valid non-overlapping run of $\mathcal{G}_{\mathcal{H}}$, proving $\gamma(\mathcal{G}_{\mathcal{H}}) = 0$.

#### Proof of Corollary 1 (No Fast Construction Algorithm)

If an algorithm $A$ constructs a non-overlapping run of any PAR-output DPG $\mathcal{G}$ with $\gamma(\mathcal{G}) = 0$ in time polynomial in $|\mathcal{G}| + |W|$ (output-polynomial time), then on any instance $\mathcal{G}_{\mathcal{H}}$ (where $|W| \le 12|\mathcal{G}_{\mathcal{H}}|$), running $A$ with the corresponding polynomial time budget and checking whether the output is a valid non-overlapping run decides Monotone `NAE-3-SAT` in polynomial time, implying $\mathsf{P} = \mathsf{NP}$. $\square$

---

## 4. Proof of Theorem 2 (Exact Threshold $\mu = 9$ vs. $\mu = 10$)

### Part (a): $\gamma(\mathcal{C}_9) = 0$ (hence $\gamma(\mathcal{G}) = 0$ for all $\mu(\mathcal{G}) \le 9$)

For $\mathcal{C}_9$ ($29$ nodes: $u_1, \dots, u_9$ and $v_{i,j}$ for $1 \le i \le j$, $i+j \le 9$), specify a run $H_9$ by labeling $W(u_k) = \{0, \dots, k - 1\}$. For each $k \in \{2, \dots, 9\}$ and $i = 1$ ($v_{1, k-1} \to u_k$), map $u_{k-1}[b] \mapsto u_k[b]$ ($0 \le b \le k - 2$) and $u_1[0] \mapsto u_k[k - 1]$. For each $2 \le i \le \lfloor k/2 \rfloor$ ($j = k - i$), list the predecessor $(s_t, a_t) \in (\{i\} \times [0, i-1]) \sqcup (\{j\} \times [0, j-1])$ mapped to $u_k[t]$ for $t = 0, \dots, k - 1$ (when $i = j$, the first occurrence of $(i, a)$ comes from the first copy of $u_i$ in $v_{i, i}$ and the second from the second copy):

- $u_4 \leftarrow v_{2,2}$: $(2,0),(2,1),(2,0),(2,1)$
- $u_5 \leftarrow v_{2,3}$: $(3,0),(3,1),(3,2),(2,1),(2,0)$
- $u_6 \leftarrow v_{2,4}$: $(4,0),(4,1),(4,2),(4,3),(2,0),(2,1)$
- $u_6 \leftarrow v_{3,3}$: $(3,0),(3,1),(3,2),(3,2),(3,0),(3,1)$
- $u_7 \leftarrow v_{2,5}$: $(5,0),(5,1),(5,2),(5,3),(5,4),(2,1),(2,0)$
- $u_7 \leftarrow v_{3,4}$: $(4,0),(4,1),(4,2),(4,3),(3,0),(3,1),(3,2)$
- $u_8 \leftarrow v_{2,6}$: $(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(2,0),(2,1)$
- $u_8 \leftarrow v_{3,5}$: $(5,0),(5,1),(5,2),(3,2),(3,0),(5,3),(5,4),(3,1)$
- $u_8 \leftarrow v_{4,4}$: $(4,0),(4,1),(4,2),(4,3),(4,0),(4,3),(4,2),(4,1)$
- $u_9 \leftarrow v_{2,7}$: $(7,0),(7,1),(7,2),(7,3),(7,4),(7,5),(7,6),(2,1),(2,0)$
- $u_9 \leftarrow v_{3,6}$: $(6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(3,2),(3,1),(3,0)$
- $u_9 \leftarrow v_{4,5}$: $(4,0),(5,1),(5,2),(5,3),(5,4),(4,3),(4,2),(4,1),(5,0)$

Direct exact evaluation (`verify.py`) confirms every Definition 1 constraint holds across all $|W| = 175$ execution instances of $\mathcal{C}_9$ and $|\mathcal{R}(w) \cap W(v)| \le 1$ for all $w \in W$ and all $29$ nodes $v \in V(\mathcal{C}_9)$. By `TR01-038` Corollary 5 (p. 17), every executable PAR-output DPG $\mathcal{G}$ with $\mu(\mathcal{G}) \le 9$ satisfies $\gamma(\mathcal{G}) \le \gamma(\mathcal{C}_9) = 0$. Moreover, given $\mathcal{G}$ with $\mu(\mathcal{G}) \le 9$, `TR01-038` §5's local inverse transformations $\overline{g}_A, \dots, \overline{g}_E$ pull $H_9$ back to a non-overlapping run of $\mathcal{G}$ in polynomial time.

### Part (b): Sharpness at $\mu = 10$ ($\gamma(\mathcal{G}_{10}) = 1$)

Define $\mathcal{G}_{10} \subseteq \mathcal{C}_{10}$ with PAR nodes $u_1, u_2, u_3, u_4, u_5, u_6, u_{10}$ and ALT nodes:
$$\begin{aligned}
u_2 &= \mathrm{PAR}(v_{1,1}), & u_3 &= \mathrm{PAR}(v_{1,2}), & u_4 &= \mathrm{PAR}(v_{1,3}, v_{2,2}), \\
u_5 &= \mathrm{PAR}(v_{1,4}, v_{2,3}), & u_6 &= \mathrm{PAR}(v_{2,4}, v_{3,3}), & u_{10} &= \mathrm{PAR}(v_{4,6}, v_{5,5}),
\end{aligned}$$
where $v_{i,j} = \mathrm{ALT}(u_i, u_j)$ (giving $17$ nodes with parallel edges, or $25$ nodes when all $4$ self-pairs $v_{1,1}, v_{2,2}, v_{3,3}, v_{5,5}$ are subdivided by $2$ dummy nodes each to form a simple DAG). Clearly $\mu(\mathcal{G}_{10}) = 10$.

**Proof that $\gamma(\mathcal{G}_{10}) \ge 1$:**
Suppose for contradiction that $\mathcal{G}_{10}$ has a $0$-overlapping run $H$. Label $W(u_2) = \{1, 2\}$ and $W(u_3) = \{1, 2, 3\}$ so that their $(W(u_2), W(u_3))$-profiles are $(1, 1), (2, 2), (\emptyset, 3)$.
1. **At $u_4 = \mathrm{PAR}(v_{1,3}, v_{2,2})$:** Matching $\{(1,1),(2,2),(\emptyset,3),(\emptyset,\emptyset)\}$ with $\{(1,\emptyset)^2, (2,\emptyset)^2\}$ under $0$-overlap forces $(1,1)$ with $1$ and $(2,2)$ with $2$; by symmetry between $1$ and $2$, assume WLOG $(\emptyset, 3)$ pairs with $1$ and $(\emptyset, \emptyset)$ with $2$. Hence
   $$W(u_4) = \bigl\{(1,1),\; (2,2),\; (1,3),\; (2,\emptyset)\bigr\}.$$
2. **At $u_6 = \mathrm{PAR}(v_{2,4}, v_{3,3})$:** We match $W(v_{2,4}) = \{(1,1),(1,3),(1,\emptyset),(2,2),(2,\emptyset),(2,\emptyset)\}$ with $W(v_{3,3}) = \{(1,1)^2,(2,2)^2,(\emptyset,3)^2\}$.
   - Each $(1,1) \in W(v_{3,3})$ can only match $(1,1)$ or $(1,\emptyset)$ in $W(v_{2,4})$ (exactly $2$ elements), forcing both to produce $(1,1)$.
   - The remaining $u_2 = 1$ element $(1,3) \in W(v_{2,4})$ can only match one $(\emptyset,3) \in W(v_{3,3})$, producing $(1,3)$.
   - The remaining three elements $\{(2,2),(2,\emptyset),(2,\emptyset)\}$ match $\{(2,2),(2,2),(\emptyset,3)\}$, uniquely producing $\{(2,2)^2,(2,3)\}$.
   Hence $W(u_6) = \{(1,1)^2,(1,3),(2,2)^2,(2,3)\}$ is uniquely determined, and therefore
   $$L := W(v_{4,6}) = W(u_4) \sqcup W(u_6) = \bigl\{(1,1)^3,\; (1,3)^2,\; (2,2)^3,\; (2,3)^1,\; (2,\emptyset)^1\bigr\}.$$
   Observe three exact counts in $L$: (i) $L$ has $5$ elements with $u_2 = 1$ and $5$ with $u_2 = 2$ (none with $u_2 = \emptyset$); (ii) $L$ has $3$ copies of $(1,1)$, leaving only $7$ elements not equal to $(1,1)$.
3. **At $u_5 = \mathrm{PAR}(v_{1,4}, v_{2,3})$ and $u_{10} = \mathrm{PAR}(v_{4,6}, v_{5,5})$:** We match $W(v_{1,4}) = \{(1,1),(1,3),(2,2),(2,\emptyset),(\emptyset,\emptyset)\}$ with $W(v_{2,3}) = \{(1,1),(1,\emptyset),(\emptyset,3),(2,2),(2,\emptyset)\}$. Notice the $4$ non-wildcard elements of $W(v_{1,4})$ already include two with $u_2 = 1$ and two with $u_2 = 2$. Consider the element $p^* \in W(v_{2,3})$ paired with the wildcard $(\emptyset, \emptyset) \in W(v_{1,4})$:
   - **Case 1 ($p^* \in \{(1,1), (1,\emptyset)\}$, i.e., $u_2(p^*) = 1$):** Then $W(u_5)$ has $2 + 1 = 3$ elements with $u_2 = 1$, so $R := W(v_{5,5}) = W(u_5) \sqcup W(u_5)$ has $6$ elements with $u_2 = 1$. Since $L$ has only $5$ elements compatible with $u_2 = 1$, no $0$-overlapping matching exists at $u_{10}$.
   - **Case 2 ($p^* \in \{(2,2), (2,\emptyset)\}$, i.e., $u_2(p^*) = 2$):** Then $W(u_5)$ has $3$ elements with $u_2 = 2$, so $R$ has $6$ elements with $u_2 = 2$, whereas $L$ has only $5$ elements compatible with $u_2 = 2$. Contradiction.
   - **Case 3 ($p^* = (\emptyset, 3)$):** The remaining four elements $\{(1,1),(1,3),(2,2),(2,\emptyset)\}$ of $W(v_{1,4})$ match $\{(1,1),(1,\emptyset),(2,2),(2,\emptyset)\}$ of $W(v_{2,3})$. Here $(1,3)$ can only match $(1,\emptyset)$ (staying $(1,3)$), $(1,1)$ must match $(1,1)$, and $\{(2,2),(2,\emptyset)\}$ match $\{(2,2),(2,\emptyset)\}$ (both retaining $u_2 = 2$). Together with $(\emptyset, 3)$ from $p^*$, **four** of the five elements of $W(u_5)$ have $u_2 = 2$ or $u_3 = 3$ (each incompatible with $(1,1)$!). Thus $R = W(u_5) \sqcup W(u_5)$ contains $8$ elements incompatible with $(1,1)$, which must match into the $10 - 3 = 7$ elements of $L \setminus \{(1,1)^3\}$, contradicting Hall's theorem ($8 > 7$).

Hence $\gamma(\mathcal{G}_{10}) \ge 1$. Conversely, an explicit $1$-overlapping run of $\mathcal{G}_{10}$ is verified directly from Definition 1 in `verify.py`, establishing $\gamma(\mathcal{G}_{10}) = 1$. $\square$

---

## 5. Proof of Theorem 3 ($\gamma(\mathcal{C}_{23}) \le 1$ via Circle-Arc Neighbor Transitivity)

### Setup

Fix $\ell = 23$ and define the integer Fibonacci rotation $x_t := (13 t) \bmod 34 \in \mathbb{Z}/34\mathbb{Z}$ for $t \in \{0, 1, \dots, 22\}$. Because $\gcd(13, 34) = 1$, the $23$ residues $x_0, \dots, x_{22}$ are pairwise distinct points on the cyclic circle $\mathbb{R} / 34\mathbb{Z}$. For every $1 \le m \le 23$ and every $0 \le t \le 22$, define $S(t, m) \subseteq \{0, 1, \dots, m - 1\}$ by:
- $S(t, m) := \{t\}$ if $t < m$;
- $S(t, 1) := \{0\}$ if $t \ge 1$;
- for $2 \le m \le t$, let $X_m = \{x_0, \dots, x_{m-1}\}$ partition $\mathbb{R}/34\mathbb{Z}$ into $m$ open circular arcs; the point $x_t$ lies strictly inside a unique open arc $(x_L, x_R)$ bounded by two consecutive points $x_L, x_R \in X_m$ in cyclic order, and we set $S(t, m) := \{L, R\}$.

Clearly $|S(t, m)| \le 2$ for all $t, m$.

### Lemma 3.1 (Nesting / Transitivity)
For all $1 \le m < i \le 23$, all $0 \le t \le 22$, and every $a \in S(t, i)$, we have $S(a, m) \subseteq S(t, m)$.

*Proof.* If $t < i$, then $S(t, i) = \{t\}$, so $a = t$ and $S(a, m) = S(t, m)$. If $t \ge i$ and $m = 1$, then $S(a, 1) = \{0\} = S(t, 1)$. Finally, suppose $t \ge i > m \ge 2$. Let $(x_{L_m}, x_{R_m})$ and $(x_{L_i}, x_{R_i})$ be the unique open arcs of $X_m$ and $X_i$ containing $x_t$. Since $X_m \subset X_i$, no point of $X_m$ lies inside $(x_{L_i}, x_{R_i})$, so the closed arc $[x_{L_i}, x_{R_i}]$ is contained in $[x_{L_m}, x_{R_m}]$. Thus for $a \in S(t, i) = \{L_i, R_i\}$, we have $x_a \in [x_{L_m}, x_{R_m}]$:
- if $a < m$, then $x_a \in X_m \cap [x_{L_m}, x_{R_m}] = \{x_{L_m}, x_{R_m}\}$, so $S(a, m) = \{a\} \subseteq \{L_m, R_m\} = S(t, m)$;
- if $a \ge m$, then $x_a \notin X_m$, so $x_a \in (x_{L_m}, x_{R_m})$, giving $S(a, m) = \{L_m, R_m\} = S(t, m)$. $\square$

### Lemma 3.2 (Circular Gap Hall Condition)
Fix $2 \le i \le j$ with $i + j \le 23$, set $A = \{0, \dots, i-1\}$ and $B = \{j, \dots, j+i-1\}$, and let $G_{i, j}$ be the bipartite graph between $B$ and $A$ with edge $(t, a)$ iff $a \in S(t, i)$. Let $c_0, \dots, c_{i-1}$ be the counts of points $\{x_t : t \in B\}$ falling in the $i$ cyclic open arcs of $X_i$, and define prefix sums $P_0 = 0$, $P_q = \sum_{r=0}^{q-1} (c_r - 1)$ for $1 \le q \le i$ (note $P_i = \sum c_r - i = 0$). If $\max_{0 \le q \le i} P_q - \min_{0 \le q \le i} P_q \le 1$, then $G_{i, j}$ has a perfect matching.

*Proof.* Let $U \subseteq B$ be non-empty. If the points of $U$ occupy all $i$ arcs of $X_i$, then $|N(U)| = i = |B| \ge |U|$. Otherwise, the occupied arcs partition into $p \ge 1$ maximal contiguous cyclic intervals $J_1, \dots, J_p$ of lengths $s_1, \dots, s_p \ge 1$ separated by at least one empty arc between consecutive intervals. Each $J_\nu$ ($s_\nu \le i - 1$) has $s_\nu + 1$ boundary endpoints in $A$, and because empty arcs separate distinct intervals, their endpoint sets are pairwise disjoint; hence $|N(U)| = \sum_{\nu = 1}^p (s_\nu + 1)$. For each cyclic interval $J_\nu = \{r, r+1, \dots, r+s_\nu - 1 \pmod i\}$, the net excess $\sum_{t \in J_\nu} (c_t - 1)$ equals $P_{r + s_\nu} - P_r$ (if non-wrapping) or $(P_i - P_r) + (P_{r+s_\nu - i} - P_0) = P_{r+s_\nu - i} - P_r$ (if wrapping, since $P_i = P_0 = 0$). In both cases it is at most $\max P - \min P \le 1$, so $\sum_{t \in J_\nu} c_t \le s_\nu + 1$. Summing over $\nu = 1, \dots, p$ yields $|U| \le \sum_{\nu=1}^p \sum_{t \in J_\nu} c_t \le \sum_{\nu=1}^p (s_\nu + 1) = |N(U)|$. Hall's Marriage Theorem gives a perfect matching $\psi_{i+j, i} : B \xrightarrow{\sim} A$ with $\psi_{i+j, i}(t) \in S(t, i)$ for all $t \in B$. $\square$

### Proof of Theorem 3

Exact integer verification (`verify.py`) confirms $\max P - \min P \le 1$ for every pair $2 \le i \le j$ with $i + j \le 23$ under $x_t = (13 t) \bmod 34$ (100% integer arithmetic, no floating point). Define a run $H_{23}$ of $\mathcal{C}_{23}$ by setting, at every $v_{i,j} \to u_k$ ($k = i + j \le 23$, $1 \le i \le j$):
- $u_j[b] \mapsto u_k[b]$ for $0 \le b \le j - 1$ (identity on the larger summand);
- $u_i[\psi_{k, i}(t)] \mapsto u_k[t]$ for $j \le t \le k - 1$ (with $\psi_{k, 1}(k-1) := 0 \in S(k-1, 1)$ when $i = 1$).

We verify by induction on $k \ge m$ that $\mathcal{R}_{H_{23}}(w^{(u_k)}_t) \cap W(u_m) \subseteq S(t, m)$ for all $1 \le m \le k \le 23$ and $0 \le t \le k - 1$:
- **Base $k = m$:** $\mathcal{R}(w^{(u_m)}_t) \cap W(u_m) = \{t\} = S(t, m)$.
- **Step $k > m$:** Consider any incoming predecessor of $w^{(u_k)}_t$ through $v_{i, j}$ ($i + j = k$, $1 \le i \le j$).
  - If $t < j$, the predecessor is $w^{(u_j)}_t$; if $j < m$ it contributes $\emptyset$ to $W(u_m)$, and if $j \ge m$ its $W(u_m)$-ancestors lie in $S(t, m)$ by the induction hypothesis.
  - If $t \ge j$, the predecessor is $w^{(u_i)}_a$ where $a = \psi_{k, i}(t) \in S(t, i)$; if $i < m$ it contributes $\emptyset$, if $i = m$ it contributes $\{a\} \subseteq S(t, m)$, and if $i > m$ its $W(u_m)$-ancestors lie in $S(a, m) \subseteq S(t, m)$ by the induction hypothesis and Lemma 3.1.

Thus $|\mathcal{R}_{H_{23}}(w^{(u_k)}_t) \cap W(u_m)| \le |S(t, m)| \le 2$ for all $m \le k \le 23$. For any ALT node $v_{i,j}$, its unique outgoing edge goes to $u_{i+j}$ via a bijection, so for every $w \in W(u_k)$ ($k \ge i+j$) we have $|\mathcal{R}(w) \cap W(v_{i,j})| = |\mathcal{R}(w) \cap W(u_{i+j})| \le 2$, while every $w \in W(v_{i,j})$ has a single predecessor in $W(u_i) \cup W(u_j)$ and inherits its overlap bound $\le 1$. Therefore $H_{23}$ is a $1$-overlapping run of $\mathcal{C}_{23}$ (independently verified across all $155$ nodes and all $|W| = 2{,}366$ execution instances in `verify.py`). By `TR01-038` Corollary 5, every executable PAR-output DPG $\mathcal{G}$ with $\mu(\mathcal{G}) \le 23$ satisfies $\gamma(\mathcal{G}) \le 1$.

Finally, plugging $\gamma(\mathcal{C}_{23}) \le 1$ as the base case into `TR01-038` Theorem 4's halving recurrence $\gamma(\mathcal{C}_\ell) \le \gamma(\mathcal{C}_{\lfloor \ell/2 \rfloor}) + 1$ (pp. 18–20) yields $\gamma(\mathcal{C}_\ell) \le 1 + r$ whenever $\ell < 24 \cdot 2^r$, i.e., $\gamma(\mathcal{G}) \le \max\bigl(1,\; 1 + \lfloor \log_2(\mu(\mathcal{G}) / 12) \rfloor\bigr)$ for every executable PAR-output DPG $\mathcal{G}$. $\square$

---

## 6. What Is Settled and What Is Not Established

- **Settled unconditionally:**
  1. **Complexity of recognizing non-overlapping PAR-output DPGs and constructing non-overlapping runs (`TR01-038` §8, p. 23):** $\mathsf{NP}$-complete for constant-multiplicity ($\mu = 12$) and polynomial-multiplicity PAR-output DPGs (even simple, single-source, depth-$8$ DAGs with linear-size runs), ruling out polynomial-time or output-polynomial-time recognition and construction unless $\mathsf{P} = \mathsf{NP}$.
  2. **Exact multiplicity threshold for nonzero overlap:** $\gamma(\mathcal{G}) = 0$ for all executable PAR-output DPGs with $\mu(\mathcal{G}) \le 9$ (polynomial-time constructible), while $\gamma(\mathcal{G}_{10}) = 1$ already occurs at $\mu = 10$.
  3. **Closed-form overlap-$1$ threshold:** $\gamma(\mathcal{G}) \le 1$ for all executable PAR-output DPGs with $\mu(\mathcal{G}) \le 23$ (proving no overlap-$2$ example can exist for $\mu \le 23$, and improving Theorem 2's bound additively).
- **Not established (explicitly open):**
  - **Existence of an executable PAR-output DPG with $\gamma(\mathcal{G}) \ge 2$ and asymptotic tightness of $\gamma(\mathcal{G}) \le \log_2 \mu(\mathcal{G})$ (`TR01-038` §4 p. 10 & §8 p. 23):** Remains open! By Theorem 3 any $\gamma \ge 2$ DPG requires $\mu(\mathcal{G}) \ge 24$; whether $\gamma(\mathcal{C}_\ell)$ stays $O(1)$ or grows without bound remains open.
  - **Exact complexity of $\gamma(\mathcal{G}) = 0$ for unrestricted (exponential) multiplicity $\mu(\mathcal{G}) \le 2^{|\mathcal{G}| - 1}$:** Proved $\mathsf{NP}$-hard and lies in $\mathsf{NEXPTIME}$; exact placement between $\mathsf{NP}$ and $\mathsf{NEXPTIME}$ for exponential-$\mu$ inputs remains open.
  - **Intermediate constant multiplicities $\mu \in \{10, 11\}$:** Deciding $\gamma(\mathcal{G}) = 0$ is trivially in $\mathsf{P}$ for $\mu \le 9$ and $\mathsf{NP}$-complete for $\mu \ge 12$; the status of $\mu \in \{10, 11\}$ is left open.
  - This write-up has not undergone external peer review and is not yet formalized in Lean.
