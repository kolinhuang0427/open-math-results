# Proof: `Proper-MLCM-P` Is Solvable in Strongly Polynomial Time on Every Orientably Embedded Graph

**Problem resolved:** Martin Fink and Sergey Pupyrev, *"Metro-Line Crossing Minimization: Hardness, Approximations, and Tractable Cases"*, `arXiv:1306.2079v3` (*Graph Drawing 2013*, LNCS 8242:328–339), §Conclusion Open Problem 3 (`L1349`):

> *"3. What is the complexity status of `Proper-MLCM` / `Proper-MLCM-P` in general?"*

We resolve **`Proper-MLCM-P`** unconditionally in the affirmative: there is a deterministic, strongly polynomial-time algorithm finding an exact minimum-crossing line layout for every instance of `Proper-MLCM-P` on every graph with a fixed orientable embedding (in particular, every planar embedded graph, with no "consistent line directions" assumption).

*(Scope note: This does not address `Proper-MLCM` without the periphery condition, non-orientable embeddings, non-simple lines, or Open Problems 1–2 of `1306.2079v3`.)*

---

## 1. Model and Canonical Terminal Encoding

An instance $(G, L)$ of `Proper-MLCM-P` consists of:
- a finite simple undirected graph $G = (V, E)$ equipped with a fixed orientable combinatorial embedding (a cyclic **clockwise** order $\mathrm{CW}(u)$ of the neighbors of each vertex $u \in V$);
- a finite set $L = \{\ell_1, \dots, \ell_m\}$ of distinct simple paths in $G$ (each having at least one edge) such that no line $\ell_i$ is a subpath (forward or reversed) of any other line $\ell_j$ ($i \neq j$).

For each edge $e = \{u, v\} \in E$, let $L_e \subseteq L$ be the set of lines containing $e$. A **layout** $\pi = \{\pi_{u, v} : (u, v) \text{ ordered pair with } \{u, v\} \in E\}$ assigns to each directed port $(u, v)$ a permutation $\pi_{u, v}$ of $L_{\{u, v\}}$ satisfying the **periphery condition**: every line $\ell \in L_{\{u, v\}}$ that has $u$ as a terminal (endpoint) lies either in the leading block (all preceding lines also terminate at $u$ on $\{u, v\}$) or in the trailing block (all following lines also terminate at $u$ on $\{u, v\}$).

For a layout $\pi$:
- Two lines $\ell_i, \ell_j \in L_{\{u, v\}}$ have an **edge crossing** on $e = \{u, v\}$ iff they appear in the **same** relative order in $\pi_{u, v}$ and $\pi_{v, u}$. (Write $\mathrm{ec}_e(\pi)$ for the number of edge crossings on $e$, and $\mathrm{ec}(\pi) = \sum_{e \in E} \mathrm{ec}_e(\pi)$.)
- Form the cyclic sequence $C_u := \bigsqcup_{w \in \mathrm{CW}(u)} \pi_{u, w}$ around vertex $u$. Two lines $\ell_i, \ell_j$ for which $u$ is an **internal** vertex (so each appears twice in $C_u$) have a **vertex crossing** at $u$ iff their two occurrences alternate in $C_u$. (Write $\mathrm{vc}_u(\pi)$ for the number of vertex crossings at $u$, and $\mathrm{vc}(\pi) = \sum_{u \in V} \mathrm{vc}_u(\pi)$.)

The objective is to minimize $\mathrm{cr}(\pi) := \mathrm{ec}(\pi) + \mathrm{vc}(\pi)$.

*(Note on port orientation: For any port $(u, v)$ and any neighbor $w \in \mathrm{CW}(u) \setminus \{v\}$, define $d_{u,v}(w) \in \{1, \dots, \deg(u)-1\}$ as the clockwise step count from $v$ to $w$ in $\mathrm{CW}(u)$, and set $\mathrm{key}_{u,v}(w) := -d_{u,v}(w)$. Standing at $u$ facing $v$, index $0$ of $\pi_{u,v}$ is the **CCW-most (left)** side of the port, and the last index is the **CW-most (right)** side; among non-terminal lines entering $u$ from $w_1, w_2 \neq v$ and exiting to $v$, placing the line with smaller $\mathrm{key}_{u,v}(w)$ earlier in $\pi_{u,v}$ avoids a vertex crossing at $u$.)*

Check this orientation on a horizontal edge $u - v$ ($u$ at left, $v$ at right): around $u$, $\mathrm{CW}$ crosses $(u, v)$ from **top** (index $0$) to **bottom** (last index); around $v$, $\mathrm{CW}$ crosses $(v, u)$ from **bottom** (index $0$) to **top** (last index). Thus two lines avoid crossing on $\{u, v\}$ iff their order reverses between $\pi_{u,v}$ and $\pi_{v,u}$.

### Canonical Boolean Variables
Let $T(L) := \{(\ell, u) : \ell \in L,\, u \text{ is an endpoint of } \ell\}$ be the set of $2m$ line terminals. Given any layout $\pi$, define its **terminal side assignment** $x_\pi : T(L) \to \{0, 1\}$ by setting, for each $(\ell, u) \in T(L)$ with unique incident edge $\{u, u_1\}$ of $\ell$:
- $x_\pi(\ell, u) = 0$ if $\ell$ belongs to the **leading (CCW)** terminal block $G_0(u, u_1)$ of $\pi_{u, u_1}$;
- $x_\pi(\ell, u) = 1$ if $\ell$ belongs to the **trailing (CW)** terminal block $G_2(u, u_1)$ of $\pi_{u, u_1}$.

(Non-terminal lines on $(u, u_1)$ form the middle block $G_1(u, u_1)$, so $\pi_{u, u_1} = G_0 \mathbin{\|} G_1 \mathbin{\|} G_2$.)

---

## 2. Exact Submodular Lower Bound $\mathrm{LB}(x)$

Fix any unordered pair of distinct lines $\{\ell_i, \ell_j\} \subseteq L$ ($i < j$). Since $\ell_i$ and $\ell_j$ are simple paths, their shared edges decompose into edge-disjoint **maximal common subpaths** $P = (u_0, u_1, \dots, u_t)$ ($t \ge 1$), and their shared internal vertices not belonging to any common edge form a set $V^{\mathrm{disj}}_{i,j}$ of **disjoint-edge shared internal vertices**.

*Observation 1 (Pairwise disjointness).* The sets $\{P : \text{maximal common subpath of } \ell_i, \ell_j\}$ and $V^{\mathrm{disj}}_{i,j}$ are **pairwise vertex-disjoint**! Indeed, if two distinct maximal common subpaths $P_1, P_2$ shared a vertex $u$, then since both $\ell_i$ and $\ell_j$ are simple paths (each visits $u$ at most once and uses at most two edges incident to $u$), $u$ would have degree $2$ in $P_1 \cup P_2$, contradicting maximality of $P_1, P_2$; likewise no $u \in V^{\mathrm{disj}}_{i,j}$ lies on any common edge.

For each $u \in V^{\mathrm{disj}}_{i,j}$, define $c_{i,j,u} \in \{0, 1\}$ to be $1$ iff the two incident edges of $\ell_i$ and the two incident edges of $\ell_j$ alternate in $\mathrm{CW}(u)$. Clearly every layout $\pi$ incurs at least $c_{i,j,u}$ vertex crossings between $\ell_i, \ell_j$ at $u$.

For each maximal common subpath $P = (u_0, u_1, \dots, u_t)$ ($t \ge 1$) of $\ell_i, \ell_j$, write $\mathrm{ord}_0(\pi) \in \{0, 1\}$ for the indicator that $\ell_j$ precedes $\ell_i$ in $\pi_{u_0, u_1}$ (i.e., $0 \iff \ell_i \prec \ell_j$), and $\mathrm{ord}_t(\pi) \in \{0, 1\}$ for the indicator that $\ell_j$ precedes $\ell_i$ in $\pi_{u_t, u_{t-1}}$. Let $\mathrm{cr}_P(\pi)$ be the number of crossings between $\ell_i$ and $\ell_j$ on the $t$ edges of $P$, the $t-1$ strictly internal vertices $u_1, \dots, u_{t-1}$, and (when internal to **both** $\ell_i$ and $\ell_j$) the endpoint vertices $u_0$ and $u_t$. When $u_0$ is internal to both $\ell_i$ and $\ell_j$, let $f_0 := [\mathrm{key}_{u_0, u_1}(w_i) > \mathrm{key}_{u_0, u_1}(w_j)]$, where $w_i \neq w_j$ are the neighbors of $u_0$ in $\ell_i, \ell_j$ outside $P$; set $\widetilde{\mathrm{ord}}_0(\pi) := f_0$ if $u_0$ is internal to both and $\widetilde{\mathrm{ord}}_0(\pi) := \mathrm{ord}_0(\pi)$ otherwise. Define $f_t$ and $\widetilde{\mathrm{ord}}_t(\pi)$ symmetrically at $u_t$ using port $(u_t, u_{t-1})$.

**Lemma 1 (Parity Lemma).** *For every layout $\pi$ and every maximal common subpath $P = (u_0, \dots, u_t)$ of $\ell_i, \ell_j$:*
$$\mathrm{cr}_P(\pi) \;\equiv\; [\,\widetilde{\mathrm{ord}}_0(\pi) = \widetilde{\mathrm{ord}}_t(\pi)\,] \pmod 2.$$
*(In particular, if $\widetilde{\mathrm{ord}}_0(\pi) = \widetilde{\mathrm{ord}}_t(\pi)$, then $\mathrm{cr}_P(\pi) \ge 1$.)*

*Proof.* Trace the relative order of $(\ell_i, \ell_j)$ along the sequence of $2t$ ports
$$(u_0, u_1),\; (u_1, u_0),\; (u_1, u_2),\; (u_2, u_1),\; \dots,\; (u_{t-1}, u_t),\; (u_t, u_{t-1}).$$
At each edge $e_s = \{u_s, u_{s+1}\}$, the relative order of $(\ell_i, \ell_j)$ stays the same between $(u_s, u_{s+1})$ and $(u_{s+1}, u_s)$ iff $\ell_i, \ell_j$ have an edge crossing on $e_s$. At each strictly internal vertex $u_s$ ($1 \le s \le t-1$), the relative order stays the same between $(u_s, u_{s-1})$ and $(u_s, u_{s+1})$ iff their four occurrences in $C_{u_s}$ alternate, i.e., iff $\ell_i, \ell_j$ have a vertex crossing at $u_s$. Thus each crossing contributes a **non-flip** and each non-crossing contributes a **flip**. Since there are $2t - 1$ (odd) consecutive transitions between $(u_0, u_1)$ and $(u_t, u_{t-1})$, the total number of crossings on those $t$ edges and $t-1$ internal vertices is odd iff $\mathrm{ord}_0(\pi) = \mathrm{ord}_t(\pi)$.

Finally, if $u_0$ is internal to both $\ell_i$ and $\ell_j$, the cyclic order around $u_0$ forces $\ell_i$ and $\ell_j$ to have a vertex crossing at $u_0$ iff $\mathrm{ord}_0(\pi) \neq f_0$ (a single mod-$2$ flip!); symmetrically, if $u_t$ is internal to both $\ell_i, \ell_j$, they cross at $u_t$ iff $\mathrm{ord}_t(\pi) \neq f_t$. Adding these endpoint bits gives
$$\mathrm{cr}_P(\pi) \;\equiv\; [\,\widetilde{\mathrm{ord}}_0(\pi) = \widetilde{\mathrm{ord}}_t(\pi)\,] \pmod 2. \qquad \square$$

### Case Analysis on Terminals of $P$ (Using Properness!)
Because $L$ is **proper**, **no** line can have both $u_0$ and $u_t$ as terminals (otherwise $P = \ell_i \subseteq \ell_j$ or $P = \ell_j \subseteq \ell_i$, impossible!). Consequently, the pair $(\widetilde{\mathrm{ord}}_0(\pi), \widetilde{\mathrm{ord}}_t(\pi))$ falls into **exactly one** of four cases (Case `(f1)` of `1306.2079v3` never occurs!):

1. **Case `(f0)` (no terminals at $u_0$ or $u_t$):** $\widetilde{\mathrm{ord}}_0 = f_0$ and $\widetilde{\mathrm{ord}}_t = f_t$ are constants. Define $g_{i,j,P}(x) := [f_0 = f_t] \in \{0, 1\}$ (constant).
2. **Case `(f4)` (exactly one terminal on $P$):** Suppose w.l.o.g. $\ell_i$ terminates at $u_0$ (with variable $x_i := x(\ell_i, u_0)$). Since $\ell_j \in G_1(u_0, u_1)$, the periphery condition forces $\mathrm{ord}_0(\pi) = x_i$. Define $g_{i,j,P}(x) := [x_i = f_t]$ (unary). (Symmetrically if $\ell_j$ terminates at $u_0$: $\mathrm{ord}_0 = 1 - x_j$, so $g_{i,j,P}(x) := [1 - x_j = f_t]$; similarly at $u_t$.)
3. **Case `(f2)` (one terminal at $u_0$ and one of the *other* line at $u_t$):** Suppose w.l.o.g. $\ell_i$ terminates at $u_0$ ($x_i := x(\ell_i, u_0)$) and $\ell_j$ terminates at $u_t$ ($x_j := x(\ell_j, u_t)$). By periphery, $\mathrm{ord}_0(\pi) = x_i$ and $\mathrm{ord}_t(\pi) = 1 - x_j$! Therefore:
   $$g_{i,j,P}(x) \;:=\; [\,x_i = 1 - x_j\,] \;=\; [\,x_i \neq x_j\,].$$
   *(Key magic of CCW port orientation: $g_{i,j,P}(0,0) = g_{i,j,P}(1,1) = 0$ and $g_{i,j,P}(0,1) = g_{i,j,P}(1,0) = 1$, which is **symmetric submodular**!)*
4. **Case `(f3)` (both $\ell_i$ and $\ell_j$ terminate at the *same* endpoint, say $u_0$):** By properness, neither terminates at $u_t$, so $\widetilde{\mathrm{ord}}_t = f_t \in \{0, 1\}$ is a **constant**. Let $x_i := x(\ell_i, u_0)$ and $x_j := x(\ell_j, u_0)$. Whenever $x_i \neq x_j$, periphery forces $\mathrm{ord}_0(\pi) = x_i$, so Lemma 1 forces $\mathrm{cr}_P(\pi) \ge [x_i = f_t]$. Define:
   $$g_{i,j,P}(x) \;:=\; \begin{cases} [x_i = 0 \wedge x_j = 1] & \text{if } f_t = 0,\\ [x_i = 1 \wedge x_j = 0] & \text{if } f_t = 1.\end{cases}$$
   *(Notice $g_{i,j,P}$ is **submodular**: $g(0,0) + g(1,1) = 0 \le 1 = g(0,1) + g(1,0)$! Symmetrically if both terminate at $u_t$, using constant $f_0$.)*

*(Remark on Case `(f3)`: Even in `Proper-MLCM-P`, `(f3)` cannot be blindly set to $0$ for fixed $x$. Indeed, on the planar tree with $\ell_1 = (0,1,2,4,10)$ and $\ell_2 = (0,1,2,3,7)$ plus two forcing lines each to $4$ and $3$, fixing $(x_1, x_2) = (0, 1)$ forces $11$ crossings whereas $(0,0), (1,0), (1,1)$ give $10$ crossings — verified in `verify.py`. Including $g_{i,j,P}$ explicitly keeps the objective exact and submodular!)*

Define the total lower-bound function on $x \in \{0, 1\}^{T(L)}$:
$$\mathrm{LB}(x) \;:=\; \sum_{1 \le i < j \le m} \left(\sum_{u \in V^{\mathrm{disj}}_{i,j}} c_{i,j,u} \;+\; \sum_{P \in \mathcal{P}_{i,j}} g_{i,j,P}(x)\right).$$

**Corollary 2 (Exact Lower Bound & $s$-$t$ Min-Cut Reduction).** *For every valid layout $\pi$, $\mathrm{cr}(\pi) \ge \mathrm{LB}(x_\pi) \ge \min_x \mathrm{LB}(x)$. Moreover, an exact minimizer $x^* \in \arg\min_{x \in \{0,1\}^{T(L)}} \mathrm{LB}(x)$ can be computed in strongly polynomial time via a single $s$-$t$ minimum cut.*

*Proof.* By Observation 1, all terms in $\mathrm{LB}(x_\pi)$ count crossings on pairwise disjoint sets of edges and vertices, so Lemma 1 yields $\mathrm{cr}(\pi) \ge \mathrm{LB}(x_\pi)$.

To minimize $\mathrm{LB}(x)$, build a directed flow network with vertex set $T(L) \cup \{S, T\}$ (assigning $S$-side $\leftrightarrow 1$, $T$-side $\leftrightarrow 0$, so a directed arc $a \to b$ of capacity $w \ge 0$ incurs cost $w$ iff $a = 1$ and $b = 0$):
- Constant terms add to a baseline integer $K_0$.
- Each unary term $w \cdot x_v$ ($w > 0$) adds arc $v \to T$ of capacity $w$; each $w \cdot (1 - x_v)$ ($w > 0$) adds arc $S \to v$ of capacity $w$.
- Each Case `(f2)` term $[x_i \neq x_j]$ adds two directed arcs $x_i \to x_j$ and $x_j \to x_i$, each of capacity $1$.
- Each Case `(f3)` term $[x_i = 1 \wedge x_j = 0]$ adds one directed arc $x_i \to x_j$ of capacity $1$ (and $[x_i = 0 \wedge x_j = 1]$ adds $x_j \to x_i$ of capacity $1$).

Summing parallel capacities produces a simple directed network on $2m + 2$ vertices with nonnegative integer capacities whose minimum $S$-$T$ cut value plus $K_0$ equals $\min_x \mathrm{LB}(x)$ identically. Any strongly polynomial max-flow algorithm (e.g., Goldberg–Tarjan push-relabel in $O(|L|^3)$ time, or Edmonds–Karp / Dinic) computes an exact minimizer $x^*$. $\square$

---

## 3. Exact Discrete Realization: $\mathrm{OPT} = \mathrm{LB}(x^*)$

It remains to prove that for **any** terminal side assignment $x : T(L) \to \{0, 1\}$, we can construct in polynomial time a valid layout $\pi$ with $x_\pi = x$ and $\mathrm{cr}(\pi) = \mathrm{LB}(x)$.

### Braid-and-Port State and Potential
Define a **braid layout** $(\pi, B)$ obeying $x$ to consist of:
- a valid port permutation $\pi_{u, v}$ of $L_{\{u, v\}}$ obeying $x$ (so $\pi_{u, v} = G_0 \mathbin{\|} G_1 \mathbin{\|} G_2$) for every directed port $(u, v)$;
- for every undirected edge $e = \{u, v\} \in E$ (with fixed canonical orientation $u < v$), a finite sequence (**braid**) $B_e = ((a_1, b_1), \dots, (a_{r_e}, b_{r_e}))$ of adjacent transpositions transforming $\pi_{u, v}$ into $\mathrm{rev}(\pi_{v, u})$.

*(Initialize $(\pi, B)$ in $O((|V|+|E|)|L|^2)$ time so that **zero avoidable vertex crossings** exist (`mlcm_arxiv.tex` L164–165): on each port $(u, v)$, place $G_0$ and $G_2$ in arbitrary order and sort $G_1(u, v)$ by increasing $\mathrm{key}_{u,v}(w)$ — where $w \in \mathrm{CW}(u) \setminus \{v\}$ is the line's other neighbor at $u$ — breaking ties within each $\{v, w\}$-bundle by reversing a fixed canonical order $\sigma_{u,\{v,w\}}$ between $(u, v)$ and $(u, w)$ (e.g., increasing line index when $v < w$, decreasing when $v > w$). Let $B_e$ be the bubble-sort transposition sequence from $\pi_{u, v}$ to $\mathrm{rev}(\pi_{v, u})$, of length $|B_e| \le \binom{|L_e|}{2}$. By construction, two lines sharing a vertex $u$ cross in $C_u$ iff their incident edges at $u$ are disjoint and alternate in $\mathrm{CW}(u)$, so initially $\mathrm{vc}_u(\pi) = \sum_{i < j} c_{i,j,u}$ for every $u \in V$ — all crossings on maximal common subpaths $P$ lie strictly inside the braids $B_e$, and Moves 1–2 preserve $\mathrm{vc}_u(\pi) = \sum_{i < j} c_{i,j,u}$ identically!)*

Define the nonnegative integer potential
$$\Phi(\pi, B) \;:=\; \sum_{e \in E} |B_e| \;+\; \sum_{u \in V} \mathrm{vc}_u(\pi).$$
Since $|B_e| \ge \mathrm{inv}(\pi_{u, v}, \mathrm{rev}(\pi_{v, u})) = \mathrm{ec}_e(\pi)$, we always have $\mathrm{cr}(\pi) \le \Phi(\pi, B)$, and initially $\Phi \le (|V|+|E|)\binom{|L|}{2}$.

For any pair $\{\ell_i, \ell_j\}$ and any maximal common subpath $P = (u_0, \dots, u_t)$ of $\ell_i, \ell_j$, list the **region sequence** $\mathcal{R}_P$ from $u_0$ to $u_t$:
1. $D_{u_0}$ (only if $u_0$ is internal to both $\ell_i, \ell_j$);
2. $(u_0, u_1)$, $B_{\{u_0, u_1\}}$ (traversed forward if $u_0 < u_1$, reversed otherwise), $(u_1, u_0)$;
3. $D_{u_1}$, $(u_1, u_2)$, $B_{\{u_1, u_2\}}$, $(u_2, u_1)$, $\dots$, $(u_t, u_{t-1})$;
4. $D_{u_t}$ (only if $u_t$ is internal to both $\ell_i, \ell_j$).

The **crossings of $(\ell_i, \ell_j)$ along $P$** are the ordered list of all vertex crossings in included regions $D_u$ and all transpositions $\{a_q, b_q\} = \{\ell_i, \ell_j\}$ in included braids $B_e$. By exact parity (the proof of Lemma 1 applied to the transposition sequence $B_e$ instead of $\mathrm{ec}_e$), the number of crossings $\mathrm{cr}_P(\pi, B)$ satisfies $\mathrm{cr}_P(\pi, B) \equiv [\widetilde{\mathrm{ord}}_0 = \widetilde{\mathrm{ord}}_t] \pmod 2$ (and equals $\mathrm{cr}_P(\pi, B)$ at every vertex and braid along $P$).

### Local Crossing-Drop Lemma at a Vertex Polygon $D_u$
**Lemma 3.** *Suppose two lines $\ell_i, \ell_j$ are both internal at $u$, share a port $p = (u, v)$ (so neither terminates at $u$ on $p$), and have a vertex crossing at $u$. Let $\pi'$ be obtained from $\pi$ solely by swapping the positions of $\ell_i$ and $\ell_j$ in $\pi_{u, v}$ (leaving all other ports unchanged). Then $\pi'$ still obeys $x$ and satisfies $\mathrm{vc}_u(\pi') \le \mathrm{vc}_u(\pi) - 1$.*

*Proof.* Since both $\ell_i, \ell_j$ lie in $G_1(u, v)$, swapping them preserves $x$. In the cyclic order $C_u$, write $o_i, o_j$ for the occurrences of $\ell_i, \ell_j$ on port $(u, v)$ and $p_i, p_j$ for their other occurrences. Because $\ell_i$ and $\ell_j$ cross at $u$, swapping the labels $i \leftrightarrow j$ if necessary, the cyclic order around $C_u$ is $(p_i, p_j, o_i, o_j)$. This partitions the remaining points of $C_u$ into four open arcs: $A$ (from $p_i$ to $p_j$), $B_1$ (from $p_j$ to $o_i$), $M$ (from $o_i$ to $o_j$, lying entirely within port $(u, v)$), and $B_2$ (from $o_j$ to $p_i$).

Swapping $o_i \leftrightarrow o_j$ eliminates the crossing between $\ell_i$ and $\ell_j$ ($\Delta \mathrm{vc}_u(i, j) = -1$). Consider any third internal line $\ell_k$ at $u$, with two occurrences $(e_1, e_2)$ in $C_u$. Write $\Delta_k := (\mathrm{vc}_u'(i,k) + \mathrm{vc}_u'(j,k)) - (\mathrm{vc}_u(i,k) + \mathrm{vc}_u(j,k))$. Checking all $\binom{4}{2} + 4 = 10$ placements of $\{e_1, e_2\}$ among $\{A, B_1, M, B_2\}$:
- Neither endpoint in $M$ ($6$ cases): neither $\mathrm{vc}_u(i,k)$ nor $\mathrm{vc}_u(j,k)$ changes, so $\Delta_k = 0$.
- Both endpoints in $M$ ($1$ case): neither alternates with $\ell_i$ or $\ell_j$ before or after, so $\Delta_k = 0 + 0 - 0 - 0 = 0$.
- One endpoint in $M$ and one in $B_1$ ($1$ case): before, $(p_i, p_j, B_1, o_i, M, o_j)$ gives $\mathrm{vc}(i,k)=1, \mathrm{vc}(j,k)=0$; after, $(p_i, p_j, B_1, o_j, M, o_i)$ gives $\mathrm{vc}(i,k)=0, \mathrm{vc}(j,k)=1$. Thus $\Delta_k = 0$.
- One endpoint in $M$ and one in $B_2$ ($1$ case): symmetric to $B_1$, so $\Delta_k = 0$.
- One endpoint in $M$ and one in $A$ ($1$ case): before, $(p_i, A, p_j, o_i, M, o_j)$ gives $\mathrm{vc}(i,k)=1, \mathrm{vc}(j,k)=1$; after, $(p_i, A, p_j, o_j, M, o_i)$ gives $\mathrm{vc}(i,k)=0, \mathrm{vc}(j,k)=0$. Thus $\Delta_k = -2$.

In all $10$ cases $\Delta_k \le 0$. Summing over all $k$ gives $\mathrm{vc}_u(\pi') \le \mathrm{vc}_u(\pi) - 1$. $\square$

### Two Reduction Moves on $(\pi, B)$
Repeat while either move applies:
- **Move 2 (Bigon elimination):** If some pair $(\ell_i, \ell_j)$ has $\ge 2$ crossings along some maximal common subpath $P$, pick two consecutive crossings $c_1$ before $c_2$ in $\mathcal{R}_P$. Relabel $\ell_i \leftrightarrow \ell_j$ in every port $\pi_{u, v}$ and every braid transposition strictly between $c_1$ and $c_2$ in $\mathcal{R}_P$ (including the tail of $c_1$'s braid after $c_1$ and the head of $c_2$'s braid before $c_2$, or the sub-interval strictly between $c_1$ and $c_2$ if both lie in the same braid $B_e$), and delete each of $c_1, c_2$ that lies in a braid.
  - *Validity:* Every port strictly between $c_1$ and $c_2$ is internal to both $\ell_i, \ell_j$, so both lie in $G_1$ and $x$ is preserved. Every braid transposition involving $\ell_i$ or $\ell_j$ strictly between $c_1$ and $c_2$ swaps adjacent elements (relabeling commutes with adjacency!). If $c_1$ is a braid swap, deleting it cancels the swap between the preceding state and the relabeled tail; if $c_1$ is a vertex crossing at $D_u$, relabeling $\ell_i \leftrightarrow \ell_j$ on the port of $D_u$ entering $P$ matches the relabeled continuation! Same at $c_2$.
  - *Strict drop in $\Phi$:* Every braid deletion drops $\sum |B_e|$ by $1$. Every strictly intermediate vertex $D_{u_s}$ has $\ell_i \leftrightarrow \ell_j$ swapped on **both** its $P$-ports $(u_s, u_{s-1})$ and $(u_s, u_{s+1})$, which merely exchanges $\mathrm{vc}_{u_s}(i, k)$ and $\mathrm{vc}_{u_s}(j, k)$ for every third line $k$ and leaves $\mathrm{vc}_{u_s}(i, j)$ unchanged — so $\Delta \mathrm{vc}_{u_s} = 0$. Each endpoint $c_r$ that is a vertex crossing $D_u$ has $\ell_i \leftrightarrow \ell_j$ swapped on exactly one $P$-port of $D_u$, so Lemma 3 gives $\Delta \mathrm{vc}_u \le -1$. Hence $\Delta \Phi \le -2$!
- **Move 1 (Same-side shared-terminal swap):** If some pair $(\ell_i, \ell_j)$ shares a terminal endpoint $u_0$ of $P$ (or $u_t$ of $P$) with the **same** assigned side $x(\ell_i, u_0) = x(\ell_j, u_0)$ and has a crossing $c$ in $\mathcal{R}_P$, relabel $\ell_i \leftrightarrow \ell_j$ in every port and every braid transposition between $u_0$ (inclusive, staying in the same block $G_0$ or $G_2$!) and $c$, deleting $c$ if $c$ lies in a braid.
  - *Validity:* Both $\ell_i, \ell_j$ belong to the same terminal block at $u_0$ (preserving $x$) and to $G_1$ at every strictly internal port between $u_0$ and $c$.
  - *Strict drop in $\Phi$:* At $u_0$, neither $\ell_i$ nor $\ell_j$ is internal, so $\Delta \mathrm{vc}_{u_0} = 0$; intermediate vertices have $\Delta \mathrm{vc}_{u_s} = 0$; and $c$ contributes $-1$ (if in a braid) or $\le -1$ (if a vertex crossing, by Lemma 3). Hence $\Delta \Phi \le -1$!

### Termination, Exactness, and Runtime
Because $\Phi(\pi, B) \ge 0$ starts at $\le (|V| + |E|)\binom{|L|}{2}$ and strictly decreases by at least $1$ on every move, the algorithm terminates in at most $O((|V| + |E|)|L|^2)$ moves. Each scan and move takes $O((|V| + |E|)|L|^2)$ time, so total realization time is $O((|V| + |E|)^2 |L|^4)$ (strongly polynomial, dominating the $O(|E||L|^2 + |L|^3)$ $s$-$t$ min-cut computation).

When neither move applies to the final braid layout $(\pi^*, B^*)$ obeying $x^*$:
- At every $u \in V^{\mathrm{disj}}_{i,j}$, $\mathrm{vc}_u(\pi^*) = c_{i,j,u}$.
- Along every maximal common subpath $P$ of $\{\ell_i, \ell_j\}$:
  - In Cases `(f0)`, `(f4)`, `(f2)`: $\mathrm{cr}_P(\pi^*, B^*) \le 1$ (no Move 2) and $\mathrm{cr}_P(\pi^*, B^*) \equiv g_{i,j,P}(x^*) \pmod 2$ (parity, Lemma 1), so $\mathrm{cr}_P(\pi^*, B^*) = g_{i,j,P}(x^*)$.
  - In Case `(f3)` (shared terminal $u_0$ with constant $f_t$): if $x^*(\ell_i, u_0) = x^*(\ell_j, u_0)$, no Move 1 applies, so $\mathrm{cr}_P(\pi^*, B^*) = 0 = g_{i,j,P}(x^*)$; if $x^*(\ell_i, u_0) \neq x^*(\ell_j, u_0)$, then $\mathrm{cr}_P(\pi^*, B^*) \le 1$ (no Move 2) and parity fixes $\mathrm{cr}_P(\pi^*, B^*) \equiv [x^*(\ell_i, u_0) = f_t] = g_{i,j,P}(x^*) \pmod 2$, so $\mathrm{cr}_P(\pi^*, B^*) = g_{i,j,P}(x^*)$!

Finally, since every crossing in $(\pi^*, B^*)$ between distinct lines $\{\ell_i, \ell_j\}$ lies in a unique region $D_u$ ($u \in V^{\mathrm{disj}}_{i,j}$) or $\mathcal{R}_P$ ($P \in \mathcal{P}_{i,j}$) by Observation 1:
$$\mathrm{LB}(x^*) \;\le\; \mathrm{OPT} \;\le\; \mathrm{cr}(\pi^*) \;\le\; \Phi(\pi^*, B^*) \;=\; \sum_{i < j} \left(\sum_{u \in V^{\mathrm{disj}}_{i,j}} c_{i,j,u} + \sum_{P \in \mathcal{P}_{i,j}} \mathrm{cr}_P(\pi^*, B^*)\right) \;=\; \mathrm{LB}(x^*).$$
Hence $\pi^*$ is an exact globally optimal layout for `Proper-MLCM-P`, computed in strongly polynomial time $O((|V| + |E|)^2 |L|^4)$. $\blacksquare$
