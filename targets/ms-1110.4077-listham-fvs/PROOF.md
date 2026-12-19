# Resolution of the Feedback Vertex Set and Vertex Cover Open Questions for `List Hamilton Path` (`arXiv:1110.4077`)

## 1. Problem Statement and Main Theorems

In *The parameterised complexity of list problems on graphs of bounded treewidth* (`arXiv:1110.4077v3`, *Information and Computation* **249**:185–204, 2016, `doi:10.1016/j.ic.2016.08.001`; `arXiv_ListProblems_Revised2.tex` L531), Kitty Meeks and Alexander Scott proved that **$\mathrm{List Hamilton Path}$** is $\mathsf{W}[1]$-hard parameterized by pathwidth (and hence treewidth), and asked verbatim:

> *"A natural open question is whether $\mathrm{List Hamilton Path}$ may belong to FPT with respect to other parameters, such as the feedback vertex set size or the vertex cover number of the graph."*

Recall the definition of **$\mathrm{List Hamilton Path}$**: given a simple undirected graph $H = (V, E)$ on $n = |V|$ vertices and for each $v \in V$ a permitted-position list $L(v) \subseteq \{1, \dots, n\}$, decide whether there exists a bijection $\pi : \{1, \dots, n\} \to V$ such that $\{\pi(t), \pi(t+1)\} \in E$ for all $1 \le t < n$ and $t \in L(\pi(t))$ for all $1 \le t \le n$. Equivalently, we write $\mathrm{pos}(v) := \pi^{-1}(v) \in L(v)$.

Our main novel result is Theorem 1; we also record the tightened bound for vertex cover in Theorem 2:

- **Theorem 1 (Feedback Vertex Set & Linear-Forest Modulator — main novel result).** *Parameterized by the feedback vertex set size $k = \mathrm{fvs}(H)$ (even when accompanied by a modulator $S \subseteq V(H)$ of size $k$ such that $H - S$ is a disjoint union of simple paths), $\mathrm{List Hamilton Path}$ is $\mathsf{W}[1]$-hard. Moreover, assuming the Exponential Time Hypothesis ($\mathsf{ETH}$), there is no computable function $f$ such that $\mathrm{List Hamilton Path}$ can be solved in time $f(k) \cdot |V(H)|^{o(\sqrt{k})}$.*

- **Theorem 2 (Vertex Cover Number — tightening `arXiv:2101.09414v2` Obs. 0.G.1).** *Parameterized by the vertex cover number $k = \mathrm{vc}(H)$, $\mathrm{List Hamilton Path}$ admits a polynomial-time computable kernel with at most $2k + 1$ vertices and is solvable in $O^*(4^k)$ time (in $\mathsf{FPT}$), even when a vertex cover is not supplied with the input.*

*(Prior-work and scope disclosures: $\mathsf{FPT}$ membership for parameter $\mathrm{vc}(H)$ already follows from Gima–Hanaka–Kiyomi–Kobayashi–Otachi [`arXiv:2101.09414v2`, 2021, Observation 0.G.1], who proved $\mathrm{List Hamiltonian Path}$ is $\mathsf{FPT}$ parameterized by treedepth $\mathrm{td}(H)$ via $|V(H)| < 2^{\mathrm{td}(H)}$ and brute-force $n!$, since $\mathrm{td}(H) \le \mathrm{vc}(H) + 1$. Theorem 2 strictly tightens that $2^{k+1}$-vertex / $(2^{k+1})!$ bound to a linear $(2k+1)$-vertex kernel and $O^*(4^k)$ time. Theorem 1 does not establish exact $\mathsf{W}$-hierarchy membership, such as $\mathsf{W}[1]$-completeness, nor does it improve the $\mathsf{ETH}$ exponent from $\sqrt{k}$ to $k$ or construct an $\mathsf{XP}$ algorithm for $\mathrm{fvs}(H)$.)*

---

## 2. Proof of Theorem 2 (Vertex Cover Number)

Let $(H, L)$ be an instance of $\mathrm{List Hamilton Path}$ on $n = |V(H)|$ vertices with $\mathrm{vc}(H) \le k$. In $O^*(2^k)$ time (by standard branching on any uncovered edge), either confirm that $\mathrm{vc}(H) > k$ or find a vertex cover $C \subseteq V(H)$ with $|C| \le k$.

Set $I := V(H) \setminus C$. Since $C$ is a vertex cover, $I$ is an independent set of size $n - |C|$. Suppose $\pi : \{1, \dots, n\} \to V(H)$ is a valid list Hamiltonian path. For every $t \in \{1, \dots, n-1\}$, the edge $\{\pi(t), \pi(t+1)\}$ belongs to $E(H)$, so $\pi(t)$ and $\pi(t+1)$ cannot both lie in $I$. Therefore, $|I| \le |C| + 1$ (equivalently, $n = |C| + |I| \le 2|C| + 1 \le 2k + 1$).

Hence, if $n > 2k + 1$, the instance is unconditionally a **NO**-instance (and may be replaced by a constant-size trivial NO-instance). Otherwise $n \le 2k + 1$, giving a kernel of at most $2k + 1$ vertices. Standard Held–Karp dynamic programming maintains the Boolean table $\mathrm{DP}[U, v]$ for every nonempty subset $U \subseteq V(H)$ and $v \in U$, recording whether there is a valid prefix of length $|U|$ using exactly the vertices in $U$, ending at $v$, and placing each vertex $u \in U$ at a position in $L(u)$:
- Base case ($|U| = 1$): $\mathrm{DP}[\{v\}, v] \iff 1 \in L(v)$.
- Transition ($|U| = t \ge 2$): $\mathrm{DP}[U, v] \iff t \in L(v) \text{ and } \exists u \in U \setminus \{v\} \text{ with } \{u, v\} \in E(H) \text{ and } \mathrm{DP}[U \setminus \{v\}, u]$.

Since $n \le 2k + 1$, the number of states is at most $n \cdot 2^n \le (2k+1) \cdot 2^{2k+1} = O(k \cdot 4^k)$, and each transition checks at most $n$ neighbors, giving total running time $O(k^2 \cdot 4^k + 2^k n^{O(1)}) = O^*(4^k)$. $\square$

---

## 3. Proof of Theorem 1 (Feedback Vertex Set & Distance to Linear Forest)

We give a polynomial-time parameterized reduction from **$\mathrm{Multicolored Clique}$**, which is $\mathsf{W}[1]$-complete and admits no $f(r) \cdot N^{o(r)}$-time algorithm under $\mathsf{ETH}$ (Chen–Huang–Kanj–Xia 2006 / Fellows–Hermelin–Rosamond–Vialette 2009).

An instance consists of integers $r \ge 2$ and $N \ge 2$, disjoint vertex sets $V_0, V_1, \dots, V_{r-1}$ with $V_i = \{v_{i, 0}, \dots, v_{i, N-1}\}$, and an edge set $E_0$ containing only edges between distinct color classes $V_i, V_j$ ($i < j$). We ask whether there exists a tuple $(a_0, \dots, a_{r-1}) \in \{0, \dots, N-1\}^r$ such that $\{v_{i, a_i}, v_{j, a_j}\} \in E_0$ for all $0 \le i < j \le r - 1$.

*(Edge cases $r = 1$ or $N = 1$ are solved directly in polynomial time and mapped to a trivial constant-size YES/NO instance.)*

Let $\mathcal{P} := \{(i, j) : 0 \le i < j \le r - 1\}$ ordered lexicographically as $e_0, e_1, \dots, e_{M-1}$, where $M := \binom{r}{2}$.

### 3.1. Construction of $(H, L)$ and the Modulator $S$

The vertex set $V(H)$ is partitioned into a **forest part** $V(H) \setminus S$ and a **modulator** $S$.

**Forest part $V(H) \setminus S$ ($6M$ pairwise vertex-disjoint simple paths):**
For each pair $e = (i, j) \in \mathcal{P}$, create six pairwise vertex-disjoint induced paths:
- $C_e = (c_{e,0}, \dots, c_{e,N-1})$ and $C'_e = (c'_{e,0}, \dots, c'_{e,N-1})$, each of $N$ vertices;
- $R_e = (r_{e,0}, \dots, r_{e,N-1})$ and $R'_e = (r'_{e,0}, \dots, r'_{e,N-1})$, each of $N$ vertices;
- $P_e = (p_{e,0}, \dots, p_{e,N^2-1})$ and $P'_e = (p'_{e,0}, \dots, p'_{e,N^2-1})$, each of $N^2$ vertices.

*(For any path $X = (x_0, \dots, x_{\ell-1})$, its only edges inside $H - S$ are $\{x_t, x_{t+1}\}$ for $0 \le t \le \ell - 2$.)*

**Total order and modulator $S$:**
Set
$$\Delta_1 := N^2 + 2N + 9, \qquad \Delta_{2A} := N + 1, \qquad \Delta_{2B} := N^2 + 1.$$
The total number of vertices will be
$$n := 1 + M(\Delta_1 + 2\Delta_{2A} + \Delta_{2B}) = M(2N^2 + 4N + 12) + 1 = O(r^2 N^2).$$
Every hub added below belongs to $S$, and no two non-hub vertices have any edge other than the path edges above. Thus $H - S$ is a disjoint union of $6M$ simple paths (in particular, a linear forest, and hence acyclic), so $S$ is a feedback vertex set of size
$$|S| = (M + 1) + 5M + 4M + 2M = 12M + 1 = 12\binom{r}{2} + 1 = O(r^2).$$

#### Phase 1: Edge Selection & Base-$(N+1)$ Encoding ($M$ blocks, positions $[1,\, 1 + M\Delta_1]$)

Create boundary hubs $h_0, h_1, \dots, h_M \in S$ with singleton lists
$$L(h_t) := \{1 + t\Delta_1\} \qquad (0 \le t \le M).$$
For each $t \in \{0, \dots, M - 1\}$, write $e = e_t = (i, j)$ and $B_e := 1 + t\Delta_1$, and denote $s_e := h_t$ and $u_e := h_{t+1}$. Create five internal hubs $m_e, z_e, w_e, y_{1,e}, y_{2,e} \in S$. Add the following edges and Phase-1 list intervals (each forest vertex's final list is the union of its single Phase-1 interval below and its single Phase-2 interval defined in Phase 2):

1. **Path $C_e$** (encodes $k_C \in \{0, \dots, N-1\}$):
   - Edges: $\{s_e, c_{e,k}\}$ for all $0 \le k < N$, and $\{c_{e,0}, m_e\}$.
   - Phase-1 lists: $[B_e + 1,\, B_e + N]$ for all vertices of $C_e$; $L(m_e) := [B_e + 2,\, B_e + N + 1]$.
2. **Path $P_e$** (encodes $N k_P$ for $k_P \in \{0, \dots, N-1\}$):
   - Edges: $\{m_e, p_{e,0}\}$, and $\{p_{e,Nc}, z_e\}$ for all $0 \le c < N$.
   - Phase-1 lists: $[B_e + 3,\, B_e + N^2 + 2]$ for all vertices of $P_e$;
     $$L(z_e) := \{B_e + 4 + (N + 1)c : 0 \le c < N\}.$$
3. **Path $R_e$** (encodes $b \in \{0, \dots, N-1\}$ and checks $\{v_{i,b}, v_{j,c}\} \in E_0$):
   - Edges: $\{z_e, r_{e,b}\}$ for all $0 \le b < N$, and $\{r_{e,0}, w_e\}$.
   - Phase-1 lists: $[B_e + 5,\, B_e + N^2 + N + 3]$ for all vertices of $R_e$;
     $$L(w_e) := \{B_e + 6 + (N + 1)c + b : 0 \le b, c < N,\; \{v_{i,b}, v_{j,c}\} \in E_0\}.$$
4. **Path $R'_e$** (stores complement $b$ via prefix $0 \dots N-1-b'$):
   - Edges: $\{w_e, r'_{e,0}\}$, and $\{r'_{e,k}, y_{1,e}\}$ for all $0 \le k < N$.
   - Phase-1 lists: $[B_e + 7,\, B_e + N^2 + 2N + 4]$ for all vertices of $R'_e$;
     $$L(y_{1,e}) := \{B_e + N + 7 + (N + 1)c : 0 \le c < N\}.$$
5. **Path $C'_e$** (stores complement $c$ via prefix $0 \dots N-1-c'$):
   - Edges: $\{y_{1,e}, c'_{e,0}\}$, and $\{c'_{e,k}, y_{2,e}\}$ for all $0 \le k < N$.
   - Phase-1 lists: $[B_e + N + 8,\, B_e + N^2 + 2N + 5]$ for all vertices of $C'_e$;
     $$L(y_{2,e}) := \{B_e + 2N + 8 + Nc : 0 \le c < N\}.$$
6. **Path $P'_e$** (stores complement $Nc$ via prefix $0 \dots N^2-1-Nc$):
   - Edges: $\{y_{2,e}, p'_{e,0}\}$, and $\{p'_{e,k}, u_e\}$ for all $0 \le k < N^2$.
   - Phase-1 lists: $[B_e + 2N + 9,\, B_e + N^2 + 2N + 8]$ for all vertices of $P'_e$. (Recall $L(u_e) = \{B_e + \Delta_1\} = \{B_e + N^2 + 2N + 9\}$.)

#### Phase 2A: Color Consistency ($2M$ blocks, stride $\Delta_{2A} = N + 1$)

Maintain a running boundary hub $\alpha_{\mathrm{cur}}$ and position $T_{\mathrm{cur}}$, initialized to $\alpha_{\mathrm{cur}} := h_M$ and $T_{\mathrm{cur}} := 1 + M\Delta_1$.

For each color $i \in \{0, \dots, r - 1\}$, list the $r - 1$ pairs in $\mathcal{P}$ containing $i$ as $(e^{(i)}_0, \sigma_0), \dots, (e^{(i)}_{r-2}, \sigma_{r-2})$, where $\sigma_q = 0$ if $e^{(i)}_q = (i, j)$ (we associate $A_q := R_{e^{(i)}_q}$, $A'_q := R'_{e^{(i)}_q}$) and $\sigma_q = 1$ if $e^{(i)}_q = (j, i)$ (we associate $A_q := C_{e^{(i)}_q}$, $A'_q := C'_{e^{(i)}_q}$).

For each $q = 0, \dots, r - 2$, let $q^+ := (q + 1) \bmod (r - 1)$, $A_L := A_q$, $A'_R := A'_{q^+}$, and $\alpha := \alpha_{\mathrm{cur}}$, $T := T_{\mathrm{cur}}$. Create two hubs $\mu_{i,q}, \beta_{i,q} \in S$ with lists
$$L(\mu_{i,q}) := [T + 1,\, T + N], \qquad L(\beta_{i,q}) := \{T + N + 1\}.$$
Add edges:
- $\{\alpha, a\}$ for all $a \in A_L$, $\{A_L[N-1], \mu_{i,q}\}$, and $\{\alpha, \mu_{i,q}\}$;
- $\{\mu_{i,q}, a'\}$ for all $a' \in A'_R$, $\{A'_R[N-1], \beta_{i,q}\}$, and $\{\mu_{i,q}, \beta_{i,q}\}$.

Add Phase-2 lists $[T + 1,\, T + N - 1]$ to all vertices of $A_L$, and $[T + 2,\, T + N]$ to all vertices of $A'_R$. Update $\alpha_{\mathrm{cur}} \leftarrow \beta_{i,q}$ and $T_{\mathrm{cur}} \leftarrow T + \Delta_{2A}$.

*(Every pair $e = (i, j)$ contributes $(R_e, R'_e)$ once in color $i$ and $(C_e, C'_e)$ once in color $j$, so each of the $4M$ paths $R_e, R'_e, C_e, C'_e$ receives exactly one Phase-2A block.)*

#### Phase 2B: Cleanup of $(P_e, P'_e)$ ($M$ blocks, stride $\Delta_{2B} = N^2 + 1$)

Continuing from $\alpha_{\mathrm{cur}}$ and $T_{\mathrm{cur}}$, for each $e \in \mathcal{P}$ set $\gamma := \alpha_{\mathrm{cur}}$ and $T := T_{\mathrm{cur}}$. Create two hubs $\nu_e, \delta_e \in S$ with lists
$$L(\nu_e) := [T + 1,\, T + N^2], \qquad L(\delta_e) := \{T + N^2 + 1\}.$$
Add edges:
- $\{\gamma, p_{e, Nc+1}\}$ for all $0 \le c < N$ with $Nc + 1 < N^2$, and $\{p_{e, N^2-1}, \nu_e\}$;
- $\{\nu_e, p'_{e, N^2-Nc}\}$ for all $1 \le c < N$, $\{p'_{e, N^2-1}, \delta_e\}$, and $\{\nu_e, \delta_e\}$.

Add Phase-2 lists $[T + 1,\, T + N^2 - 1]$ to all vertices of $P_e$, and $[T + 2,\, T + N^2]$ to all vertices of $P'_e$. Update $\alpha_{\mathrm{cur}} \leftarrow \delta_e$ and $T_{\mathrm{cur}} \leftarrow T + \Delta_{2B}$.

At the end, $T_{\mathrm{cur}} = 1 + M(\Delta_1 + 2\Delta_{2A} + \Delta_{2B}) = n$. Notice that the construction produces a simple undirected graph $H$ on $n = O(r^2 N^2)$ vertices in polynomial time, with $|S| = 12\binom{r}{2} + 1$.

---

### 3.2. Completeness ($\mathrm{Multicolored Clique}$ YES $\implies$ $\mathrm{List Hamilton Path}$ YES)

Suppose $(a_0, \dots, a_{r-1}) \in \{0, \dots, N-1\}^r$ is a multicolored clique of $G_0$, so $\{v_{i, a_i}, v_{j, a_j}\} \in E_0$ for all $e = (i, j) \in \mathcal{P}$. Construct $\pi$ by concatenating:

1. Starting at $h_0$ (position $1$), for each $e = (i, j) \in \mathcal{P}$ in order, set $b := a_i$ and $c := a_j$, and append:
   $$(c_{e,c}, c_{e,c-1}, \dots, c_{e,0}),\; m_e,\; (p_{e,0}, \dots, p_{e,Nc}),\; z_e,\; (r_{e,b}, r_{e,b-1}, \dots, r_{e,0}),\; w_e,$$
   $$(r'_{e,0}, \dots, r'_{e,N-1-b}),\; y_{1,e},\; (c'_{e,0}, \dots, c'_{e,N-1-c}),\; y_{2,e},\; (p'_{e,0}, \dots, p'_{e,N^2-1-Nc}),\; u_e.$$
   Direct addition verifies every vertex's exact position:
   - $m_e$: $B_e + c + 2 \in [B_e + 2, B_e + N + 1]$;
   - $z_e$: $B_e + c + 2 + (Nc + 1) + 1 = B_e + 4 + (N + 1)c \in L(z_e)$;
   - $w_e$: $B_e + 4 + (N + 1)c + (b + 1) + 1 = B_e + 6 + (N + 1)c + b \in L(w_e)$ (since $\{v_{i,b}, v_{j,c}\} \in E_0$);
   - $y_{1,e}$: $B_e + 6 + (N + 1)c + b + (N - b) + 1 = B_e + N + 7 + (N + 1)c \in L(y_{1,e})$;
   - $y_{2,e}$: $B_e + N + 7 + (N + 1)c + (N - c) + 1 = B_e + 2N + 8 + Nc \in L(y_{2,e})$;
   - $u_e$: $B_e + 2N + 8 + Nc + (N^2 - Nc) + 1 = B_e + N^2 + 2N + 9 = B_e + \Delta_1 \in L(u_e)$.
   Every subpath sits strictly inside its Phase-1 list interval (since $0 \le b, c \le N - 1$ implies $0 \le Nc \le N^2 - N$ and $N - 1 \le N^2 - 1 - Nc \le N^2 - 1$, all prefix subpaths are nonempty).

2. In each Phase-2A block for color $i$ and index $q$ starting at $\alpha$ (position $T$), with $a := a_i$, append:
   - $(A_L[a+1], \dots, A_L[N-1])$ if $a < N - 1$ (empty if $a = N - 1$, using edge $\{\alpha, \mu_{i,q}\}$);
   - $\mu_{i,q}$, landing at $T + (N - 1 - a) + 1 = T + N - a \in [T + 1, T + N]$;
   - $(A'_R[N-a], \dots, A'_R[N-1])$ if $a > 0$ (empty if $a = 0$, using edge $\{\mu_{i,q}, \beta_{i,q}\}$);
   - $\beta_{i,q}$, landing at $(T + N - a) + a + 1 = T + N + 1 \in L(\beta_{i,q})$.

3. In each Phase-2B block for $e = (i, j)$ starting at $\gamma$ (position $T$), with $c := a_j$, append:
   - $(p_{e, Nc+1}, \dots, p_{e, N^2-1})$ (always nonempty since $Nc + 1 \le N^2 - N + 1 \le N^2 - 1$);
   - $\nu_e$, landing at $T + (N^2 - 1 - Nc) + 1 = T + N^2 - Nc \in [T + 1, T + N^2]$;
   - $(p'_{e, N^2-Nc}, \dots, p'_{e, N^2-1})$ if $c > 0$ (empty if $c = 0$, using edge $\{\nu_e, \delta_e\}$);
   - $\delta_e$, landing at $(T + N^2 - Nc) + Nc + 1 = T + N^2 + 1 \in L(\delta_e)$.

Every edge used exists in $H$, every vertex in $S$ is visited exactly once, and every path $C_e, C'_e, R_e, R'_e, P_e, P'_e$ is partitioned into two complementary contiguous segments visited exactly once in Phase 1 and Phase 2 respectively. Hence $\pi$ is a valid list Hamiltonian path of $(H, L)$.

---

### 3.3. Soundness ($\mathrm{List Hamilton Path}$ YES $\implies$ $\mathrm{Multicolored Clique}$ YES)

Suppose $\pi : \{1, \dots, n\} \to V(H)$ is a valid list Hamiltonian path of $(H, L)$.

**Step 1 (Boundary locking & block isolation).**
Every boundary hub ($h_0, \dots, h_M$, every $\beta_{i,q}$, and every $\delta_e$) has a singleton list, fixing its exact position along $\pi$. In particular, the $M + 2M + M = 4M$ intervals between consecutive boundary hubs are pairwise disjoint. For every internal hub and every path vertex in $H$, its permitted list $L(v)$ intersects a Phase-1 interval $[B_e + 1, B_e + \Delta_1 - 1]$ only for the $5$ internal hubs $\{m_e, z_e, w_e, y_{1,e}, y_{2,e}\}$ and the $6$ paths $\{C_e, P_e, R_e, R'_e, C'_e, P'_e\}$ belonging to $e$; similarly, $L(v)$ intersects a Phase-2A interval $[T + 1, T + N]$ only for $\{\mu_{i,q}\} \cup A_L \cup A'_R$, and a Phase-2B interval $[T + 1, T + N^2]$ only for $\{\nu_e\} \cup P_e \cup P'_e$.

**Step 2 (Phase-1 structure and base-$(N+1)$ extraction).**
Fix any $e = (i, j) \in \mathcal{P}$ and consider the subpath $\pi_e$ of $\pi$ on the positions $[B_e, B_e + \Delta_1]$, starting at $s_e$ and ending at $u_e$. The only vertices whose lists intersect $(B_e, B_e + \Delta_1)$ are $\{m_e, z_e, w_e, y_{1,e}, y_{2,e}\}$ and $C_e \cup P_e \cup R_e \cup R'_e \cup C'_e \cup P'_e$. Every internal hub $m_e, z_e, w_e, y_{1,e}, y_{2,e}$ has its entire list inside $(B_e, B_e + \Delta_1)$, so $\pi_e$ must visit all five of them. Removing $\{m_e, z_e, w_e, y_{1,e}, y_{2,e}\}$ separates $s_e$ from $u_e$ through six connected pieces in strict series:
$$s_e \;\text{---}\; C_e \;\text{---}\; m_e \;\text{---}\; P_e \;\text{---}\; z_e \;\text{---}\; R_e \;\text{---}\; w_e \;\text{---}\; R'_e \;\text{---}\; y_{1,e} \;\text{---}\; C'_e \;\text{---}\; y_{2,e} \;\text{---}\; P'_e \;\text{---}\; u_e.$$
Hence $\pi_e$ traverses each piece exactly once in that order, using a single contiguous subpath of each path (since no path vertex has any neighbor in $\pi_e$ outside its two adjacent hubs in the series):

1. $s_e \to c_{e, k_C} \to \dots \to c_{e, 0} \to m_e$ for some $k_C \in \{0, \dots, N - 1\}$, placing $m_e$ at $B_e + k_C + 2$.
2. $m_e \to p_{e, 0} \to \dots \to p_{e, N k_P} \to z_e$ for some $k_P \in \{0, \dots, N - 1\}$, placing $z_e$ at $B_e + 4 + k_C + N k_P$. Since $L(z_e) = \{B_e + 4 + (N + 1)c : 0 \le c < N\}$, there exists $c_e \in \{0, \dots, N - 1\}$ with
   $$k_C - c_e = N(c_e - k_P).$$
   Because $|k_C - c_e| \le N - 1 < N$, this forces $k_C = k_P = c_e$, and $\mathrm{pos}(z_e) = B_e + 4 + (N + 1)c_e$.
3. $z_e \to r_{e, b_e} \to \dots \to r_{e, 0} \to w_e$ for some $b_e \in \{0, \dots, N - 1\}$, placing $w_e$ at $B_e + 6 + (N + 1)c_e + b_e$. Since $L(w_e) = \{B_e + 6 + (N + 1)c + b : \{v_{i,b}, v_{j,c}\} \in E_0\}$ and $0 \le b_e, b < N < N + 1$, uniqueness of base-$(N + 1)$ representation forces
   $$\{v_{i, b_e}, v_{j, c_e}\} \in E_0.$$
4. $w_e \to r'_{e, 0} \to \dots \to r'_{e, N-1-b'_e} \to y_{1,e}$ for some $b'_e \in \{0, \dots, N - 1\}$, placing $y_{1,e}$ at $B_e + N + 7 + (N + 1)c_e + (b_e - b'_e)$. Membership in $L(y_{1,e}) = \{B_e + N + 7 + (N + 1)c : 0 \le c < N\}$ together with $|b_e - b'_e| \le N - 1 < N + 1$ forces $b'_e = b_e$, and $\mathrm{pos}(y_{1,e}) = B_e + N + 7 + (N + 1)c_e$.
5. $y_{1,e} \to c'_{e, 0} \to \dots \to c'_{e, N-1-c'_e} \to y_{2,e}$ for some $c'_e \in \{0, \dots, N - 1\}$, placing $y_{2,e}$ at $B_e + 2N + 8 + N c_e + (c_e - c'_e)$. Membership in $L(y_{2,e}) = \{B_e + 2N + 8 + Nc : 0 \le c < N\}$ together with $|c_e - c'_e| \le N - 1 < N$ forces $c'_e = c_e$, and $\mathrm{pos}(y_{2,e}) = B_e + 2N + 8 + N c_e$.
6. $y_{2,e} \to p'_{e, 0} \to \dots \to p'_{e, t_e} \to u_e$ for some $t_e \in \{0, \dots, N^2 - 1\}$. Since $\mathrm{pos}(u_e) = B_e + N^2 + 2N + 9$, we obtain $t_e = N^2 - 1 - N c_e$.

**Step 3 (Phase-2A color consistency).**
Because every vertex of $C_e, C'_e, R_e, R'_e$ has its list strictly inside its Phase-1 interval and its single Phase-2A interval, the exact vertices remaining unvisited before a Phase-2A block $(\alpha, \mu_{i,q}, \beta_{i,q})$ at $[T, T + N + 1]$ are:
- $\mu_{i,q}$ (whose entire list is $[T + 1, T + N]$, so it must be visited in this block);
- the suffix $A_L[a_L + 1 \dots N - 1]$ of $A_L$ (size $N - 1 - a_L$, empty iff $a_L = N - 1$), where $a_L = b_{e_L}$ if $\sigma_q = 0$ and $a_L = c_{e_L}$ if $\sigma_q = 1$;
- the suffix $A'_R[N - a_R \dots N - 1]$ of $A'_R$ (size $a_R$, empty iff $a_R = 0$), where $a_R = b_{e_R}$ if $\sigma_{q^+} = 0$ and $a_R = c_{e_R}$ if $\sigma_{q^+} = 1$.

All other vertices in $A_L$ and $A'_R$ were already visited in Phase 1, and all vertices of $\pi$ outside $[T, T + N + 1]$ are disjoint from $A_L \cup A'_R \cup \{\mu_{i,q}\}$, so $\pi$ must visit every single remaining vertex of $A_L[a_L + 1 \dots N - 1]$ and $A'_R[N - a_R \dots N - 1]$ plus $\mu_{i,q}$ during the $N$ positions $[T + 1, T + N]$. Counting vertices directly gives:
$$(N - 1 - a_L) + 1 + a_R = N \implies a_R = a_L.$$
*(Note: this counting equality holds unconditionally — even without analyzing the traversal order inside the block!)*

Since $q$ cycles through $0, 1, \dots, r - 2$ with $q^+ = (q + 1) \bmod (r - 1)$, all $r - 1$ incident copies for each color $i$ take a single common value $a_i \in \{0, \dots, N - 1\}$. That is, for every $e = (i, j) \in \mathcal{P}$, we have $b_e = a_i$ and $c_e = a_j$. Combining with Step 2.3 gives $\{v_{i, a_i}, v_{j, a_j}\} \in E_0$ for all $0 \le i < j \le r - 1$, so $(a_0, \dots, a_{r-1})$ is a multicolored clique of $G_0$.

### 3.4. Parameter Bound and $\mathsf{ETH}$ Lower Bound

The reduction runs in time $O(r^2 N^2)$ (polynomial in $r + N$), produces $|V(H)| = M(2N^2 + 4N + 12) + 1 = O(r^2 N^2)$, and supplies a feedback vertex set $S$ (in fact, a modulator to a disjoint union of $6M$ paths) of size $k = 12\binom{r}{2} + 1 = \Theta(r^2)$. Therefore:
- $\mathrm{List Hamilton Path}$ parameterized by $\mathrm{fvs}(H)$ (and by distance to linear forest) is $\mathsf{W}[1]$-hard.
- Any algorithm solving $\mathrm{List Hamilton Path}$ in time $f(k) \cdot |V(H)|^{o(\sqrt{k})}$ would solve $\mathrm{Multicolored Clique}$ in time $f(O(r^2)) \cdot (O(r^2 N^2))^{o(r)} = g(r) \cdot N^{o(r)}$, refuting $\mathsf{ETH}$. $\square$

---

## 4. Verification Summary

`targets/ms-1110.4077-listham-fvs/verify.py` (pure integer arithmetic; AST-verified zero float constants, zero `ast.Div`, zero `float`/`Decimal` calls) verifies the exact reduction graph $H$, confirms $|S| = 12\binom{r}{2} + 1$, verifies $H - S$ is strictly a disjoint union of $6\binom{r}{2}$ induced simple paths, validates the completeness path witness, and runs a zero-assumption global `ortools` CP-SAT solver directly on raw $(H, L)$ (`AddCircuit` + `AddAllDifferent` + position-domain constraints). All 13 YES/NO instances (covering $r = 2, 3$ and $N = 2, 3$ up to $|V| = 127, |S| = 37$, including dense triangle-free 3-partite near-misses) and the $r = 4, N = 3$ completeness check pass.
