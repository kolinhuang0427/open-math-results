# Strong $\mathsf{NP}$-Hardness of Minimum All-Pairs Temporal Connectivity on Cycles

## 1. Problem Statement and Main Theorem

Following Axiotis and Fotakis (*On the Size and the Approximability of Minimum Temporally Connected Subgraphs*, `arXiv:1602.06411v1`, *ICALP 2016*, LIPIcs **55**:149:1–149:14, `intro.tex` L13–15, L42–44 and `prelim.tex` L10–32):

- An (edge-weighted) **temporal graph** $\mathcal{G} = (V, E, L, w)$ consists of an underlying undirected graph $(V, E)$, a lifetime $L \in \mathbb{Z}_{\ge 1}$, a set of temporal edges $\mathcal{E} \subseteq E \times \{1, \dots, L\}$, and positive integer edge weights $w : \mathcal{E} \to \mathbb{Z}_{> 0}$.
- A temporal graph is **proper** if no two incident spatial edges share a timestamp (i.e., if $(e, t), (e', t) \in \mathcal{E}$ with $e \neq e'$, then $e \cap e' = \emptyset$).
- A **temporal path** (resp. **strict temporal path**) from $u_0$ to $u_k$ in a subgraph $\mathcal{E}' \subseteq \mathcal{E}$ is a sequence $(u_0, (e_1, t_1), u_1, \dots, (e_k, t_k), u_k)$ with $e_r = \{u_{r-1}, u_r\}$, $(e_r, t_r) \in \mathcal{E}'$, and $1 \le t_1 \le \dots \le t_k$ (resp. $1 \le t_1 < \dots < t_k$).
- A spanning subgraph $\mathcal{E}' \subseteq \mathcal{E}$ is **(strictly) temporally connected** if for every ordered pair $(u, v) \in V \times V$, there exists a (strict) temporal path from $u$ to $v$ in $\mathcal{E}'$.
- **Minimum All-Pairs Temporal Connectivity ($\mathrm{TC}$ / $\mathrm{MTC}$):** Given $\mathcal{G}$, find a temporally connected spanning subgraph $\mathcal{E}' \subseteq \mathcal{E}$ minimizing $w(\mathcal{E}') := \sum_{(e, t) \in \mathcal{E}'} w(e, t)$. Denote this minimum by $\mathrm{OPT}(\mathcal{G})$.

Axiotis and Fotakis proved that $\mathrm{TC}$ is polynomial-time solvable on trees (Theorem `th:tree`) and $2$-approximable on cycles (Theorem `th:cycle`), leaving open (*"it is open whether $\mathrm{TC}$ remains $\mathsf{NP}$-hard for cycles"*, `intro.tex` L42).

**Theorem 1.** *Minimum All-Pairs Temporal Connectivity ($\mathrm{TC}$) is **strongly $\mathsf{NP}$-hard** even when the underlying graph is a cycle $C_n$, the temporal graph is proper (so non-strict and strict temporal connectivity coincide identically), and all temporal edge weights are strictly positive integers bounded by $O(n^2)$.*

*Scope remark.* Theorem 1 settles both non-strict and strict $\mathrm{TC}$ on cycles under the exact weighted definition of Axiotis and Fotakis (`prelim.tex` L10, L32; `intro.tex` L13, L42–44). Because all weights are polynomially bounded positive integers, strong $\mathsf{NP}$-hardness rules out any pseudo-polynomial-time algorithm unless $\mathsf{P} = \mathsf{NP}$. The **unweighted** ($w \equiv 1$) special case on cycles is not settled by this reduction and remains open. (We also note that for any constant lifetime $L = O(1)$, weighted $\mathrm{TC}$ on cycles lies in $\mathsf{P}$ because the time-expanded graph of $C_n$ has pathwidth $O(L)$; e.g., $L = 2$ is solvable in $O(n^2)$ time.)

---

## 2. Reduction from Minimum Vertex Cover

We reduce from **Minimum Vertex Cover** (Karp 1972): given a simple undirected graph $G = (V, E)$ with $p := |V| \ge 2$, $q := |E| \ge 1$, and an integer $k \in \{1, \dots, p\}$, decide whether $G$ admits a vertex cover $S \subseteq V$ of size $|S| \le k$ (let $\tau(G)$ denote the minimum vertex cover size). Identify $V = \{0, 1, \dots, p - 1\}$ and $E = \{e_0^G, \dots, e_{q-1}^G\}$, writing $e_\ell^G = \{u_\ell, v_\ell\}$ with $u_\ell, v_\ell \in V$ ($u_\ell \neq v_\ell$), and let $d_u := \deg_G(u)$ for each $u \in V$. Note that $\sum_{u=0}^{p-1} d_u = 2q$.

### 2.1 Parameters and Underlying Cycle

Set the positive integer parameters:
$$Q \;:=\; \max(2p,\; 2q,\; 2), \qquad N \;:=\; 4Q, \qquad n \;:=\; 2N \;=\; 8Q, \qquad L \;:=\; N + 4,$$
$$W \;:=\; p + 2, \qquad H \;:=\; (W - 1)(p + 2q) + p^2 + q^2 + 3pq + p + 10, \qquad M_{\mathrm{sw}} \;:=\; 2H.$$
Observe that $N$ is a multiple of $4$ with $N \ge 8$, $2p \le Q$, $2q \le Q$, $W - 1 = p + 1 > p$, and $H = O((p + q)^2) = O(n^2)$.

Let $C_{2N}$ be the cycle on vertices $v_0, v_1, \dots, v_{2N - 1}$ (indices modulo $2N$), with spatial edges $e_x := \{v_x, v_{x+1}\}$ for $x \in \mathbb{Z}_{2N}$. Partition $\mathbb{Z}_{2N}$ into four disjoint quarters of size $2Q$ each:
$$\mathcal{Q}_0 = [0, 2Q - 1], \qquad \mathcal{Q}_1 = [2Q, 4Q - 1], \qquad \mathcal{Q}_2 = [4Q, 6Q - 1], \qquad \mathcal{Q}_3 = [6Q, 8Q - 1].$$

### 2.2 The Parity Cylinder and Diagonal Bijection

Define the **core temporal edge set** $\mathcal{C} \subseteq E(C_{2N}) \times \{3, 4, \dots, N + 2\}$ by assigning:
- all odd timestamps $t \in \{3, 5, \dots, N + 1\}$ to every even edge $e_{2k}$, and
- all even timestamps $t \in \{4, 6, \dots, N + 2\}$ to every odd edge $e_{2k+1}$.

Thus $|\mathcal{C}| = N \cdot \frac{N}{2} + N \cdot \frac{N}{2} = N^2$, and every $(e_x, t) \in \mathcal{C}$ satisfies $x + t \equiv 1 \pmod 2$.

For each $a \in \mathbb{Z}_N$ and $b \in \mathbb{Z}_N$, define the $N$-edge **clockwise diagonal** $D_a^+$ and **counterclockwise diagonal** $D_b^-$ in $\mathcal{C}$:
$$D_a^+ \;:=\; \bigl\{(e_{(2a + r) \bmod 2N},\; r + 3) : 0 \le r \le N - 1\bigr\},$$
$$D_b^- \;:=\; \bigl\{(e_{(2b - r) \bmod 2N},\; r + 3) : 0 \le r \le N - 1\bigr\}.$$
Thus $D_a^+$ is a strict clockwise temporal path from $v_{2a}$ to $v_{2a + N}$, and $D_b^-$ is a strict counterclockwise temporal path from $v_{2b + 1}$ to $v_{2b + 1 - N} = v_{2b + 1 + N}$.

**Claim 1 (Exact Bijection).** *The map $\Phi : \mathbb{Z}_N \times \mathbb{Z}_N \to \mathcal{C}$ defined by*
$$\Phi(a, b) \;:=\; \bigl(e_{(2a + r_{a,b}) \bmod 2N},\; r_{a,b} + 3\bigr), \qquad \text{where } r_{a,b} := (b - a) \bmod N \in \{0, 1, \dots, N - 1\},$$
*is a bijection satisfying $D_a^+ \cap D_b^- = \{\Phi(a, b)\}$ for all $(a, b) \in \mathbb{Z}_N \times \mathbb{Z}_N$.*

*Proof.* Since $b - a \equiv r_{a,b} \pmod N$, we have $2b - 2a \equiv 2r_{a,b} \pmod{2N}$, hence $2a + r_{a,b} \equiv 2b - r_{a,b} \pmod{2N}$. Thus $\Phi(a, b) \in D_a^+ \cap D_b^-$. Conversely, given any $(e_x, t) \in \mathcal{C}$, let $r := t - 3 \in \{0, \dots, N - 1\}$. Because $x + t \equiv 1 \pmod 2$, both $x - r$ and $x + r$ are even integers modulo $2N$, so there exist unique $a, b \in \mathbb{Z}_N$ with $2a \equiv x - r \pmod{2N}$ and $2b \equiv x + r \pmod{2N}$. Then $2(b - a) \equiv 2r \pmod{2N}$, so $b - a \equiv r \pmod N$, i.e., $r_{a,b} = r$ and $\Phi(a, b) = (e_x, t)$. $\square$

### 2.3 Active Diagonals, Omitted Cells, and Extensions

Partition the row indices $a \in \mathbb{Z}_N$ and column indices $b \in \mathbb{Z}_N$ using disjoint quarters:
- **Variable rows (in $[0, 2p - 1] \subseteq [0, Q - 1]$):** for each $u \in \{0, \dots, p - 1\}$, let $a_{\mathrm{hi}}(u) := 2u$ (representing $u \notin S$) and $a_{\mathrm{lo}}(u) := 2u + 1$ (representing $u \in S$). Define
  $$V_{\mathrm{hi}} := \{2u : 0 \le u < p\}, \qquad V_{\mathrm{lo}} := \{2u + 1 : 0 \le u < p\}, \qquad V_{\mathrm{unused}} := V_{\mathrm{hi}} = \{2u : 0 \le u < p\}.$$
- **Edge (clause) columns (in $[Q, Q + 2q - 1] \subseteq [Q, 2Q - 1]$):** for each $\ell \in \{0, \dots, q - 1\}$ (edge $e_\ell^G = \{u_\ell, v_\ell\}$), let $b_{\mathrm{lo}}(\ell) := Q + 2\ell$ (covered by $u_\ell$) and $b_{\mathrm{hi}}(\ell) := Q + 2\ell + 1$ (covered by $v_\ell$). Define
  $$C_{\mathrm{lo}} := \{Q + 2\ell : 0 \le \ell < q\}, \qquad C_{\mathrm{hi}} := \{Q + 2\ell + 1 : 0 \le \ell < q\}, \qquad C_{\mathrm{unused}} := C_{\mathrm{hi}} = \{Q + 2\ell + 1 : 0 \le \ell < q\}.$$
- **Forced and active sets:**
  $$R_{\mathrm{forced}} := \mathbb{Z}_N \setminus (V_{\mathrm{hi}} \cup V_{\mathrm{lo}} \cup C_{\mathrm{unused}}), \qquad R_{\mathrm{active}} := \mathbb{Z}_N \setminus C_{\mathrm{unused}} = R_{\mathrm{forced}} \cup V_{\mathrm{hi}} \cup V_{\mathrm{lo}},$$
  $$C_{\mathrm{forced}} := \mathbb{Z}_N \setminus (C_{\mathrm{lo}} \cup C_{\mathrm{hi}} \cup V_{\mathrm{unused}}), \qquad C_{\mathrm{active}} := \mathbb{Z}_N \setminus V_{\mathrm{unused}} = C_{\mathrm{forced}} \cup C_{\mathrm{lo}} \cup C_{\mathrm{hi}}.$$
Note that $|R_{\mathrm{forced}}| = N - 2p - q$ and $|C_{\mathrm{forced}}| = N - 2q - p$.

Now construct the temporal edge set $\mathcal{E} = \mathcal{E}_{\mathrm{core}} \cup \mathcal{E}_{\mathrm{ext}}$ of $\mathcal{G}_G$ as follows:

1. **Core edges ($\mathcal{E}_{\mathrm{core}}$):** Include $\Phi(a, b)$ iff $a \in R_{\mathrm{active}}$ or $b \in C_{\mathrm{active}}$. Equivalently, $\mathcal{E}_{\mathrm{core}} = \mathcal{C} \setminus \Phi(C_{\mathrm{unused}} \times V_{\mathrm{unused}})$, omitting exactly $pq$ cells. Thus $|\mathcal{E}_{\mathrm{core}}| = N^2 - pq$.
2. **Match cells:** For each edge $e_\ell^G = \{u_\ell, v_\ell\} \in E$ ($0 \le \ell < q$), designate the two cells
   $$m_1(\ell) := \Phi\bigl(a_{\mathrm{lo}}(u_\ell),\; b_{\mathrm{lo}}(\ell)\bigr), \qquad m_2(\ell) := \Phi\bigl(a_{\mathrm{lo}}(v_\ell),\; b_{\mathrm{hi}}(\ell)\bigr).$$
   Since $V_{\mathrm{lo}} \subseteq R_{\mathrm{active}}$ and $C_{\mathrm{lo}} \cup C_{\mathrm{hi}} \subseteq C_{\mathrm{active}}$, all $2q$ match cells are distinct elements of $\mathcal{E}_{\mathrm{core}}$, and all lie in $V_{\mathrm{lo}} \times (C_{\mathrm{lo}} \cup C_{\mathrm{hi}})$ (disjoint from $F_{\mathrm{forced}} := \Phi\bigl((R_{\mathrm{forced}} \times \mathbb{Z}_N) \cup (\mathbb{Z}_N \times C_{\mathrm{forced}})\bigr)$).
   Set weights on $\mathcal{E}_{\mathrm{core}}$:
   $$w(e) := \begin{cases} W & \text{if } e \in \{m_1(\ell), m_2(\ell) : 0 \le \ell < q\}, \\ 1 & \text{otherwise.} \end{cases}$$
3. **Extension edges ($\mathcal{E}_{\mathrm{ext}}$):** Add $2$-edge extensions at timestamps $\{1, 2, N + 3, N + 4\}$ with weights split as evenly as possible (for any integer $T \ge 2$, write $\mathrm{split}(T) := (\lfloor T / 2 \rfloor,\; T - \lfloor T / 2 \rfloor)$):
   - For each variable $u \in \{0, \dots, p - 1\}$:
     - **Start extension** $\mathrm{StartExt}(u) := \{(e_{4u}, 1),\; (e_{4u+1}, 2)\}$, with total weight $\mathrm{tot}_{\mathrm{lo}}(u) := M_{\mathrm{sw}} - (W - 1) d_u + 1$, assigned $\mathrm{split}(\mathrm{tot}_{\mathrm{lo}}(u))$ to the two edges.
     - **End extension** $\mathrm{EndExt}(u) := \{(e_{4u + N}, N + 3),\; (e_{4u + N + 1}, N + 4)\}$, with total weight $\mathrm{tot}_{\mathrm{hi}}(u) := M_{\mathrm{sw}} = 2H$, assigned $(H, H)$ to the two edges.
   - For each edge $\ell \in \{0, \dots, q - 1\}$ (with $b_{\mathrm{lo}} := b_{\mathrm{lo}}(\ell) = Q + 2\ell$):
     - **Start extension** $\mathrm{StartExt}(\ell) := \{(e_{2b_{\mathrm{lo}} + 2}, 1),\; (e_{2b_{\mathrm{lo}} + 1}, 2)\}$, with total weight $\mathrm{tot}_{\mathrm{cl}}(\ell) := M_{\mathrm{sw}} - (W - 1)$, assigned $\mathrm{split}(\mathrm{tot}_{\mathrm{cl}}(\ell))$ to the two edges.
     - **End extension** $\mathrm{EndExt}(\ell) := \{(e_{(2b_{\mathrm{lo}} + 2 - N) \bmod 2N}, N + 3),\; (e_{(2b_{\mathrm{lo}} + 1 - N) \bmod 2N}, N + 4)\}$, with total weight $\mathrm{tot}_{\mathrm{cl}}(\ell) = M_{\mathrm{sw}} - (W - 1)$, assigned $\mathrm{split}(\mathrm{tot}_{\mathrm{cl}}(\ell))$ to the two edges.

### 2.4 Basic Sanity Checks on $\mathcal{G}_G$

- **Disjointness of extensions:**
  - $\mathrm{StartExt}(u)$ uses spatial indices $4u, 4u+1 \in [0, 2Q - 3] \subseteq \mathcal{Q}_0$.
  - $\mathrm{StartExt}(\ell)$ uses spatial indices $2Q + 4\ell + 1, 2Q + 4\ell + 2 \in [2Q + 1, 4Q - 2] \subseteq \mathcal{Q}_1$.
  - $\mathrm{EndExt}(u)$ uses spatial indices $4Q + 4u, 4Q + 4u + 1 \in [4Q, 6Q - 3] \subseteq \mathcal{Q}_2$.
  - $\mathrm{EndExt}(\ell)$ uses spatial indices $(2b_{\mathrm{lo}} + 1 + N) \bmod 2N, (2b_{\mathrm{lo}} + 2 + N) \bmod 2N \in [6Q + 1, 8Q - 2] \subseteq \mathcal{Q}_3$.
  Hence all $4(p + q)$ extension edges are pairwise distinct and disjoint from $\mathcal{E}_{\mathrm{core}}$ (whose timestamps lie in $\{3, \dots, N + 2\}$).
- **Positive polynomially bounded weights:** Since $0 \le d_u \le p - 1 < p$, we have $\mathrm{tot}_{\mathrm{lo}}(u) \in [2H - (W - 1)(p - 1) + 1,\; 2H + 1]$ (with lower bound $> H > 2$), $\mathrm{tot}_{\mathrm{hi}}(u) = 2H$, and $\mathrm{tot}_{\mathrm{cl}}(\ell) = 2H - (W - 1) > H > 2$. Hence every single temporal edge weight is a positive integer in $[1, H + 1]$ with $H + 1 = O((p + q)^2)$.
- **Proper parity property:** Every edge $(e_x, t) \in \mathcal{E}$ (both core and extension) satisfies $x + t \equiv 1 \pmod 2$:
  - $\mathrm{StartExt}(u)$: $(4u, 1)$ has $0 + 1 \equiv 1$, $(4u+1, 2)$ has $1 + 0 \equiv 1$;
  - $\mathrm{EndExt}(u)$: $(4u + N, N + 3)$ has $0 + 1 \equiv 1$, $(4u + N + 1, N + 4)$ has $1 + 0 \equiv 1$ ($N$ is even);
  - $\mathrm{StartExt}(\ell)$: $(2b_{\mathrm{lo}} + 2, 1)$ has $0 + 1 \equiv 1$, $(2b_{\mathrm{lo}} + 1, 2)$ has $1 + 0 \equiv 1$;
  - $\mathrm{EndExt}(\ell)$: $(2b_{\mathrm{lo}} + 2 - N, N + 3)$ has $0 + 1 \equiv 1$, $(2b_{\mathrm{lo}} + 1 - N, N + 4)$ has $1 + 0 \equiv 1$.
  Since consecutive spatial edges $e_x, e_{x+1}$ have opposite parity modulo $2$, no two incident spatial edges ever share a timestamp. Thus $\mathcal{G}_G$ is **proper**, and the construction runs in polynomial time $O((p + q)^2)$.

---

## 3. Structural Lemmas

**Lemma 1 (Proper Parity, Strict $\equiv$ Non-Strict, and Monotone Invariants).** *Let $\mathcal{E}' \subseteq \mathcal{E}$.*
1. *Every non-strict temporal path in $\mathcal{E}'$ is automatically strict.*
2. *For any distinct $v_x, v_y \in V(C_{2N})$, if there exists a temporal path from $v_x$ to $v_y$ in $\mathcal{E}'$, then there exists a spatially simple strict temporal path from $v_x$ to $v_y$ in $\mathcal{E}'$ — either along the clockwise arc $v_x, v_{x+1}, \dots, v_y$ or along the counterclockwise arc $v_x, v_{x-1}, \dots, v_y$.*
3. *Along any spatially simple clockwise temporal path traversing $e_x, e_{x+1}, \dots, e_{x + d - 1}$ at timestamps $t_1 < \dots < t_d$, the integer sequence $\Delta^+(r) := t_r - (x + r - 1)$ ($1 \le r \le d$) is non-decreasing and satisfies $\Delta^+(r) \equiv 1 \pmod 2$ for every $r$.*
4. *Along any spatially simple counterclockwise temporal path traversing $e_{x - 1}, e_{x - 2}, \dots, e_{x - d}$ at timestamps $t_1 < \dots < t_d$, the integer sequence $\Delta^-(r) := t_r + (x - r)$ ($1 \le r \le d$) is non-decreasing and satisfies $\Delta^-(r) \equiv 1 \pmod 2$ for every $r$.*

*Proof.*
(1) Two consecutive temporal edges $(e, t_r), (e', t_{r+1})$ in a temporal path share a vertex. If $e \neq e'$, properness implies $t_r \neq t_{r+1}$, so $t_r < t_{r+1}$. If $e = e'$ and $t_r = t_{r+1}$, deleting both consecutive traversals of $(e, t_r)$ yields a shorter temporal path with the same endpoints; hence the existence of a non-strict temporal path is equivalent to the existence of a strict temporal path.
(2) Take a temporal walk $P$ from $v_x$ to $v_y$ of minimum number of edges. If $P$ visits some vertex $v_z$ twice, say arriving at time $t'$ and later departing at time $t'' \ge t'$, deleting the subwalk between these two visits leaves a strictly shorter temporal walk from $v_x$ to $v_y$, contradiction. Thus $P$ is spatially simple, hence either the clockwise or counterclockwise arc of $C_{2N}$, and strict by (1).
(3) Since $t_{r+1} \ge t_r + 1$, we have $\Delta^+(r + 1) - \Delta^+(r) = (t_{r+1} - t_r) - 1 \ge 0$. Because $(e_{(x + r - 1) \bmod 2N}, t_r) \in \mathcal{E}$ and $2N$ is even, $t_r + (x + r - 1) \equiv 1 \pmod 2$, whence $\Delta^+(r) = t_r - (x + r - 1) \equiv 1 \pmod 2$.
(4) Since $t_{r+1} \ge t_r + 1$, we have $\Delta^-(r + 1) - \Delta^-(r) = (t_{r+1} - t_r) - 1 \ge 0$, and $t_r + (x - r) \equiv 1 \pmod 2$ because $(e_{(x - r) \bmod 2N}, t_r) \in \mathcal{E}$ and $2N$ is even. $\square$

---

**Lemma 2 (Completeness and Exact Cost of Canonical Solutions).** *Let $S \subseteq V$ be any subset of vertices, and let $b : \{0, \dots, q - 1\} \to \{0, 1\}$ be any edge-choice map. Define the canonical subgraph $\mathcal{E}'(S, b) \subseteq \mathcal{E}$ as the union of:*
- *all forced diagonals $F_{\mathrm{forced}} := \bigl(\bigcup_{a \in R_{\mathrm{forced}}} D_a^+\bigr) \cup \bigl(\bigcup_{c \in C_{\mathrm{forced}}} D_c^-\bigr)$,*
- *for each $u \in S$: $P_u^+ := \mathrm{StartExt}(u) \cup D_{2u+1}^+$; for each $u \notin S$: $P_u^+ := D_{2u}^+ \cup \mathrm{EndExt}(u)$,*
- *for each $\ell \in \{0, \dots, q - 1\}$: if $b(\ell) = 0$, $Q_\ell^- := \mathrm{StartExt}(\ell) \cup D_{Q + 2\ell}^-$; if $b(\ell) = 1$, $Q_\ell^- := D_{Q + 2\ell + 1}^- \cup \mathrm{EndExt}(\ell)$.*

*Then $\mathcal{E}'(S, b)$ is strictly (and non-strictly) temporally connected, and its exact weight is*
$$w\bigl(\mathcal{E}'(S, b)\bigr) \;=\; K_0 + |S| - (W - 1)\,\#\mathrm{cov}(S, b),$$
*where*
$$K_0 \;:=\; N^2 - (p + q)^2 + (p + q) M_{\mathrm{sw}}$$
*and $\#\mathrm{cov}(S, b) := \bigl|\{\ell \in \{0, \dots, q - 1\} : (b(\ell) = 0 \land u_\ell \in S) \lor (b(\ell) = 1 \land v_\ell \in S)\}\bigr|$. In particular, if $S$ is a vertex cover of $G$ and $b(\ell) = 0$ when $u_\ell \in S$ (else $b(\ell) = 1$), then $\mathcal{E}'(S, b)$ is temporally connected with weight $K_0 - q(p + 1) + |S|$.*

*Proof.*
**Temporal connectivity.** We verify that every vertex $v_x \in V(C_{2N})$ has strict clockwise and counterclockwise paths in $\mathcal{E}'(S, b)$ covering all $2N$ vertices:
1. *Variable blocks:* For $u \in \{0, \dots, p - 1\}$ and $x \in \{4u, 4u+1, 4u+2, 4u+3\}$, $P_u^+$ is a strict clockwise temporal path from $v_{4u}$ to $v_{4u + N + 2}$ (traversing $v_{4u}, v_{4u+1}, v_{4u+2}, v_{4u+3}$ in order), so $v_x$ reaches $\{v_x, \dots, v_{4u + N + 2}\}$ clockwise. Meanwhile $2u + 1 \in C_{\mathrm{forced}}$, so $D_{2u+1}^- \subseteq F_{\mathrm{forced}}$ is a strict counterclockwise path from $v_{4u+3}$ through $v_{4u+2}, v_{4u+1}, v_{4u}$ to $v_{4u + 3 - N} = v_{4u + N + 3}$, so $v_x$ reaches $\{v_x, \dots, v_{4u + N + 3}\}$ counterclockwise. Their union is $V(C_{2N})$.
2. *Edge blocks:* For $\ell \in \{0, \dots, q - 1\}$ ($b_{\mathrm{lo}} = Q + 2\ell$) and $x \in \{2b_{\mathrm{lo}}, 2b_{\mathrm{lo}}+1, 2b_{\mathrm{lo}}+2, 2b_{\mathrm{lo}}+3\}$, $b_{\mathrm{lo}} \in R_{\mathrm{forced}}$, so $D_{b_{\mathrm{lo}}}^+ \subseteq F_{\mathrm{forced}}$ is a strict clockwise path from $v_{2b_{\mathrm{lo}}}$ through $v_{2b_{\mathrm{lo}}+1}, v_{2b_{\mathrm{lo}}+2}, v_{2b_{\mathrm{lo}}+3}$ to $v_{2b_{\mathrm{lo}} + N}$. Meanwhile $Q_\ell^-$ is a strict counterclockwise path from $v_{2b_{\mathrm{lo}}+3}$ through $v_{2b_{\mathrm{lo}}+2}, v_{2b_{\mathrm{lo}}+1}, v_{2b_{\mathrm{lo}}}$ to $v_{2b_{\mathrm{lo}} + 1 - N} = v_{2b_{\mathrm{lo}} + N + 1}$. Their union is $V(C_{2N})$.
3. *Remaining pairs:* For every $r \in \mathbb{Z}_N \setminus ([0, 2p - 1] \cup [Q, Q + 2q - 1])$, we have both $r \in R_{\mathrm{forced}}$ and $r \in C_{\mathrm{forced}}$. Thus $D_r^+ \subseteq F_{\mathrm{forced}}$ gives a strict clockwise path from $v_{2r}$ through $v_{2r+1}$ to $v_{2r + N}$, and $D_r^- \subseteq F_{\mathrm{forced}}$ gives a strict counterclockwise path from $v_{2r+1}$ through $v_{2r}$ to $v_{2r + 1 - N} = v_{2r + N + 1}$. Hence both $v_{2r}$ and $v_{2r+1}$ reach all of $V(C_{2N})$.

**Exact weight computation.** Write $a_u := 2u + 1$ if $u \in S$ and $a_u := 2u$ if $u \notin S$, and $c_\ell := Q + 2\ell + b(\ell)$. Partition $\mathcal{E}'(S, b)$ into three disjoint sets:
1. *$F_{\mathrm{forced}}$:* A core cell $\Phi(a, c)$ lies outside $F_{\mathrm{forced}}$ iff $a \in \mathbb{Z}_N \setminus R_{\mathrm{forced}}$ (size $2p + q$) and $c \in \mathbb{Z}_N \setminus C_{\mathrm{forced}}$ (size $2q + p$). Every match cell lies in $V_{\mathrm{lo}} \times (C_{\mathrm{lo}} \cup C_{\mathrm{hi}})$, which is disjoint from $F_{\mathrm{forced}}$, so every edge of $F_{\mathrm{forced}}$ has weight $1$. Thus
   $$w(F_{\mathrm{forced}}) = |F_{\mathrm{forced}}| = N^2 - (2p + q)(2q + p) = N^2 - 2p^2 - 5pq - 2q^2.$$
2. *Non-forced core edges $\mathcal{E}'(S, b) \cap (\mathcal{E}_{\mathrm{core}} \setminus F_{\mathrm{forced}})$:* Inside $(\mathbb{Z}_N \setminus R_{\mathrm{forced}}) \times (\mathbb{Z}_N \setminus C_{\mathrm{forced}})$, the chosen rows $\{a_u\}$ and chosen columns $\{c_\ell\}$ cover three disjoint regions:
   - $\{a_u : 0 \le u < p\} \times V_{\mathrm{unused}}$: $p^2$ cells of weight $1$ (weight $p^2$).
   - $C_{\mathrm{unused}} \times \{c_\ell : 0 \le \ell < q\}$: $q^2$ cells of weight $1$ (weight $q^2$).
   - Inside $(V_{\mathrm{hi}} \cup V_{\mathrm{lo}}) \times (C_{\mathrm{lo}} \cup C_{\mathrm{hi}})$, the union of the $p$ chosen rows $\{a_u\}$ and $q$ chosen columns $\{c_\ell\}$ has weight
     $$\sum_{u=0}^{p-1} \sum_{c \in C_{\mathrm{lo}} \cup C_{\mathrm{hi}}} w(\Phi(a_u, c)) + \sum_{\ell=0}^{q-1} \sum_{a \in V_{\mathrm{hi}} \cup V_{\mathrm{lo}}} w(\Phi(a, c_\ell)) - \sum_{u=0}^{p-1} \sum_{\ell=0}^{q-1} w(\Phi(a_u, c_\ell)).$$
     For each $u \in S$, row $a_u = 2u + 1$ contains exactly $d_u$ match cells of weight $W$ and $2q - d_u$ cells of weight $1$, summing to $2q + (W - 1) d_u$; for $u \notin S$, row $a_u = 2u$ sums to $2q$. For each $\ell$, column $c_\ell$ contains exactly $1$ match cell of weight $W$ and $2p - 1$ cells of weight $1$, summing to $2p + (W - 1)$. Finally, a shared cell $\Phi(a_u, c_\ell)$ is a match cell iff either $b(\ell) = 0$ and $u = u_\ell \in S$, or $b(\ell) = 1$ and $u = v_\ell \in S$; thus the overlap sum equals $pq + (W - 1)\,\#\mathrm{cov}(S, b)$.
     Combining all three regions yields
     $$w\bigl(\mathcal{E}'(S, b) \cap (\mathcal{E}_{\mathrm{core}} \setminus F_{\mathrm{forced}})\bigr) = p^2 + q^2 + 3pq + (W - 1) \sum_{u \in S} d_u + q(W - 1) - (W - 1)\,\#\mathrm{cov}(S, b).$$
3. *Extension edges $\mathcal{E}'(S, b) \cap \mathcal{E}_{\mathrm{ext}}$:*
   $$w\bigl(\mathcal{E}'(S, b) \cap \mathcal{E}_{\mathrm{ext}}\bigr) = \sum_{u \in S} \bigl(M_{\mathrm{sw}} - (W - 1) d_u + 1\bigr) + \sum_{u \notin S} M_{\mathrm{sw}} + \sum_{\ell=0}^{q-1} \bigl(M_{\mathrm{sw}} - (W - 1)\bigr)$$
   $$= (p + q) M_{\mathrm{sw}} - (W - 1) \sum_{u \in S} d_u - q(W - 1) + |S|.$$

Summing (1), (2), and (3), the terms $\pm (W - 1)\sum_{u \in S} d_u$ and $\pm q(W - 1)$ cancel identically, and $(N^2 - 2p^2 - 5pq - 2q^2) + (p^2 + q^2 + 3pq) = N^2 - (p + q)^2$, giving
$$w\bigl(\mathcal{E}'(S, b)\bigr) = N^2 - (p + q)^2 + (p + q) M_{\mathrm{sw}} + |S| - (W - 1)\,\#\mathrm{cov}(S, b) = K_0 + |S| - (W - 1)\,\#\mathrm{cov}(S, b).$$
When $S$ is a vertex cover and $b$ selects a covering endpoint for each edge, $\#\mathrm{cov}(S, b) = q$ and $W - 1 = p + 1$, giving weight $K_0 - q(p + 1) + |S|$. $\square$

---

**Lemma 3 (Forced Diagonals).** *Every temporally connected subgraph $\mathcal{E}' \subseteq \mathcal{E}$ contains $F_{\mathrm{forced}}$; that is, $D_a^+ \subseteq \mathcal{E}'$ for every $a \in R_{\mathrm{forced}}$, and $D_c^- \subseteq \mathcal{E}'$ for every $c \in C_{\mathrm{forced}}$.*

*Proof.*
**Part 1 ($a \in R_{\mathrm{forced}}$).** Consider the antipodal pair $(v_{2a}, v_{2a + N})$. First, check the four extension-edge boundary exclusions for $a \in R_{\mathrm{forced}} = \mathbb{Z}_N \setminus (V_{\mathrm{hi}} \cup V_{\mathrm{lo}} \cup C_{\mathrm{unused}})$:
- Timestamp-$1$ edges are $e_{4u}$ ($u < p$) and $e_{2b_{\mathrm{lo}}(\ell) + 2}$ ($\ell < q$). Equality $2a \equiv 4u \pmod{2N}$ gives $a = 2u \in V_{\mathrm{hi}}$; equality $2a \equiv 2b_{\mathrm{lo}}(\ell) + 2 \pmod{2N}$ gives $a = b_{\mathrm{lo}}(\ell) + 1 \in C_{\mathrm{unused}}$. Both are impossible, so $e_{2a}$ has no timestamp $< 3$.
- Timestamp-$2$ edges are $e_{4u + 1}$ and $e_{2b_{\mathrm{lo}}(\ell) + 1}$. Equality $2a - 1 \equiv 4u + 1 \pmod{2N}$ gives $a = 2u + 1 \in V_{\mathrm{lo}}$; equality $2a - 1 \equiv 2b_{\mathrm{lo}}(\ell) + 1 \pmod{2N}$ gives $a = b_{\mathrm{lo}}(\ell) + 1 \in C_{\mathrm{unused}}$. Both are impossible, so $e_{2a - 1}$ has no timestamp $< 4$.
- Timestamp-$(N+3)$ edges are $e_{4u + N}$ and $e_{2b_{\mathrm{lo}}(\ell) + 2 - N}$. Equality $2a + N \equiv 4u + N \pmod{2N}$ gives $a = 2u \in V_{\mathrm{hi}}$; equality $2a + N \equiv 2b_{\mathrm{lo}}(\ell) + 2 - N \pmod{2N}$ gives $a = b_{\mathrm{lo}}(\ell) + 1 \in C_{\mathrm{unused}}$. Both are impossible, so $e_{2a + N}$ has no timestamp $> N + 2$.
- Timestamp-$(N+4)$ edges are $e_{4u + N + 1}$ and $e_{2b_{\mathrm{lo}}(\ell) + 1 - N}$. Equality $2a + N - 1 \equiv 4u + N + 1 \pmod{2N}$ gives $a = 2u + 1 \in V_{\mathrm{lo}}$; equality $2a + N - 1 \equiv 2b_{\mathrm{lo}}(\ell) + 1 - N \pmod{2N}$ gives $a = b_{\mathrm{lo}}(\ell) + 1 \in C_{\mathrm{unused}}$. Both are impossible, so $e_{2a + N - 1}$ has no timestamp $> N + 2$.

Now apply Lemma 1(2) to $(v_{2a}, v_{2a + N})$:
- *No counterclockwise path:* Any spatially simple counterclockwise path traverses $N$ edges from $e_{2a - 1}$ to $e_{2a + N}$. Since $t_1 \ge 4$ on $e_{2a - 1}$, strictness forces $t_N \ge 4 + (N - 1) = N + 3$, contradicting that $e_{2a + N}$ has no timestamp $> N + 2$.
- *Unique clockwise path:* Any spatially simple clockwise path traverses $e_{2a}, \dots, e_{2a + N - 1}$ with $t_1 \ge 3$ and $t_N \le N + 2$. Strictness forces $t_r = r + 2$ for all $r = 1, \dots, N$, which is precisely $D_a^+$.

Hence $D_a^+ \subseteq \mathcal{E}'$.

**Part 2 ($c \in C_{\mathrm{forced}}$).** Symmetrically, consider the antipodal pair $(v_{2c + 1}, v_{2c + 1 - N})$ for $c \in C_{\mathrm{forced}} = \mathbb{Z}_N \setminus (C_{\mathrm{lo}} \cup C_{\mathrm{hi}} \cup V_{\mathrm{unused}})$:
- $e_{2c + 1}$ has no timestamp $2$ (else $c = 2u \in V_{\mathrm{unused}}$ or $c = b_{\mathrm{lo}}(\ell) \in C_{\mathrm{lo}}$), so $t_1 \ge 4$ on $e_{2c + 1}$;
- $e_{2c - N}$ has no timestamp $N + 3$ (else $c = 2u \in V_{\mathrm{unused}}$ or $c = b_{\mathrm{lo}}(\ell) + 1 \in C_{\mathrm{hi}}$), so $t_N \le N + 2$ on $e_{2c - N}$;
- $e_{2c}$ has no timestamp $1$ (else $c = 2u \in V_{\mathrm{unused}}$ or $c = b_{\mathrm{lo}}(\ell) + 1 \in C_{\mathrm{hi}}$), so $t_1 \ge 3$ on $e_{2c}$;
- $e_{2c + 1 - N}$ has no timestamp $N + 4$ (else $c = 2u \in V_{\mathrm{unused}}$ or $c = b_{\mathrm{lo}}(\ell) \in C_{\mathrm{lo}}$), so $t_N \le N + 2$ on $e_{2c + 1 - N}$.

Any clockwise path from $v_{2c + 1}$ to $v_{2c + 1 - N}$ has $N$ edges from $e_{2c + 1}$ ($t_1 \ge 4$) to $e_{2c - N}$ ($t_N \le N + 2$), impossible since $4 + (N - 1) = N + 3 > N + 2$. Any counterclockwise path traverses $e_{2c}, \dots, e_{2c + 1 - N}$ with $t_1 \ge 3$ and $t_N \le N + 2$, forcing $t_r = r + 2$ for all $r = 1, \dots, N$, which is precisely $D_c^-$. Hence $D_c^- \subseteq \mathcal{E}'$. $\square$

---

**Lemma 4 (Variable and Edge Dichotomies).** *Let $\mathcal{E}' \subseteq \mathcal{E}$ be any temporally connected subgraph.*
1. *For every variable $u \in \{0, \dots, p - 1\}$, there exists a spatially simple clockwise temporal path $P_u^+ \subseteq \mathcal{E}'$ from $v_{4u}$ to $v_{4u + N + 2}$ (of length $N + 2$), and one of three cases holds:*
   - *(a) $P_u^+ = \mathrm{StartExt}(u) \cup D_{2u+1}^+$ (uses both edges of $\mathrm{StartExt}(u)$ and neither edge of $\mathrm{EndExt}(u)$);*
   - *(b) $P_u^+ = D_{2u}^+ \cup \mathrm{EndExt}(u)$ (uses neither edge of $\mathrm{StartExt}(u)$ and both edges of $\mathrm{EndExt}(u)$);*
   - *(c) $P_u^+$ switches once from $D_{2u+1}^+$ to $D_{2u}^+$ and uses at least $3$ edges of $\mathrm{StartExt}(u) \cup \mathrm{EndExt}(u)$.*
2. *For every edge $\ell \in \{0, \dots, q - 1\}$ ($b_{\mathrm{lo}} := Q + 2\ell$), there exists a spatially simple counterclockwise temporal path $Q_\ell^- \subseteq \mathcal{E}'$ from $v_{2b_{\mathrm{lo}} + 3}$ to $v_{2b_{\mathrm{lo}} + 1 - N}$ (of length $N + 2$), and one of three cases holds:*
   - *(a) $Q_\ell^- = \mathrm{StartExt}(\ell) \cup D_{b_{\mathrm{lo}}}^-$ (uses both edges of $\mathrm{StartExt}(\ell)$ and neither edge of $\mathrm{EndExt}(\ell)$);*
   - *(b) $Q_\ell^- = D_{b_{\mathrm{lo}} + 1}^- \cup \mathrm{EndExt}(\ell)$ (uses neither edge of $\mathrm{StartExt}(\ell)$ and both edges of $\mathrm{EndExt}(\ell)$);*
   - *(c) $Q_\ell^-$ switches once from $D_{b_{\mathrm{lo}}}^-$ to $D_{b_{\mathrm{lo}} + 1}^-$ and uses at least $3$ edges of $\mathrm{StartExt}(\ell) \cup \mathrm{EndExt}(\ell)$.*

*Proof.*
**Part 1 (Variable $u$).** First we prove that **no** spatially simple counterclockwise temporal path from $v_{4u}$ to $v_{4u + N + 2}$ exists in all of $\mathcal{E}$. Such a path would traverse the $N - 2$ edges $e_{(4u - r) \bmod 2N}$ ($r = 1, \dots, N - 2$) at times $t_1 < \dots < t_{N - 2}$:
- The first edge $e_{(4u - 1) \bmod 2N}$ has index $\equiv 3 \pmod 4$ and lies in $\mathcal{Q}_0 \cup \{2N - 1\}$. Every timestamp-$2$ edge in $\mathcal{E}$ either has index $4u' + 1 \equiv 1 \pmod 4$ (variable) or lies in $\mathcal{Q}_1$ (edge). Hence $e_{(4u - 1) \bmod 2N}$ has no timestamp $2$, so $t_1 \ge 4$.
- The last edge $e_{4u + N + 2}$ has index $\equiv 2 \pmod 4$ and lies in $\mathcal{Q}_2$ (since $4u + 2 \le 4p - 2 \le 2Q - 2$). Every timestamp-$(N + 3)$ edge in $\mathcal{E}$ either has index $4u' + N \equiv 0 \pmod 4$ (variable) or lies in $\mathcal{Q}_3$ (edge). Hence $e_{4u + N + 2}$ has no timestamp $N + 3$, so $t_{N - 2} \le N + 1$ (it is an even edge, so its max core timestamp is $N + 1$).
- By Lemma 1(4), the non-decreasing invariant $\Delta^-(r) = t_r + (4u - r)$ satisfies
  $$4u + 3 \;\le\; \Delta^-(1) \;\le\; \dots \;\le\; \Delta^-(N - 2) \;\le\; (N + 1) + (4u - (N - 2)) \;=\; 4u + 3.$$
  Hence $\Delta^-(r) = 4u + 3$, i.e., $t_r = r + 3$, for every $r \in \{1, \dots, N - 2\}$. In particular, the path must use $(e_{(4u - r) \bmod 2N}, r + 3) \in D_{2u}^-$ for all $1 \le r \le N - 2$.
- However, since $q \ge 1$, the row $a^* := Q + 1 \in C_{\mathrm{unused}}$ and column $2u \in V_{\mathrm{unused}}$ satisfy $\Phi(a^*, 2u) \notin \mathcal{E}$. Its step index along $D_{2u}^-$ is
  $$r^* := (2u - (Q + 1)) \bmod N = 3Q + 2u - 1.$$
  Since $0 \le 2u \le 2p - 2 \le Q - 2$ and $Q \ge 2$, we have $1 < 3Q - 1 \le r^* \le 4Q - 3 = N - 3 < N - 2$. Thus $\Phi(a^*, 2u)$ lies strictly among the required edges, contradicting $\Phi(a^*, 2u) \notin \mathcal{E}$.

By Lemma 1(2), $\mathcal{E}'$ must contain a spatially simple clockwise temporal path $P_u^+$ from $v_{4u}$ to $v_{4u + N + 2}$ traversing $e_{4u + r - 1}$ at times $t_1 < \dots < t_{N + 2}$ ($1 \le r \le N + 2$). Since $t_1 \ge 1$ and $t_{N + 2} \le N + 4$, Lemma 1(3) gives
$$1 - 4u \;\le\; \Delta^+(1) \;\le\; \Delta^+(2) \;\le\; \dots \;\le\; \Delta^+(N + 2) \;\le\; (N + 4) - (4u + N + 1) \;=\; 3 - 4u,$$
with $\Delta^+(r) \equiv 1 \pmod 2$. Thus $\Delta^+(r) \in \{1 - 4u,\; 3 - 4u\}$ for all $r$, and $\Delta^+$ is non-decreasing:
- If $\Delta^+(r) \equiv 1 - 4u$ for all $r$, then $t_r = r$ for all $r \in \{1, \dots, N + 2\}$, yielding $P_u^+ = \{(e_{4u}, 1), (e_{4u+1}, 2)\} \cup D_{2u+1}^+$ (Case (a)).
- If $\Delta^+(r) \equiv 3 - 4u$ for all $r$, then $t_r = r + 2$ for all $r \in \{1, \dots, N + 2\}$, yielding $P_u^+ = D_{2u}^+ \cup \{(e_{4u+N}, N+3), (e_{4u+N+1}, N+4)\}$ (Case (b)).
- Otherwise, there exists a unique switch index $r_0 \in \{1, \dots, N + 1\}$ such that $\Delta^+(r) = 1 - 4u$ for $r \le r_0$ and $\Delta^+(r) = 3 - 4u$ for $r \ge r_0 + 1$.
  - If $r_0 = 1$, $P_u^+$ contains $(e_{4u}, 1)$ (1 edge of $\mathrm{StartExt}(u)$) and both edges $(e_{4u+N}, N+3), (e_{4u+N+1}, N+4)$ of $\mathrm{EndExt}(u)$ ($3$ extension edges).
  - If $r_0 = N + 1$, $P_u^+$ contains both edges of $\mathrm{StartExt}(u)$ and $(e_{4u+N+1}, N+4)$ of $\mathrm{EndExt}(u)$ ($3$ extension edges).
  - If $2 \le r_0 \le N$, $P_u^+$ contains both edges of $\mathrm{StartExt}(u)$ and both edges of $\mathrm{EndExt}(u)$ ($4$ extension edges).
  In every subcase, Case (c) holds.

**Part 2 (Edge $\ell$, $b_{\mathrm{lo}} = Q + 2\ell$).** First we prove that **no** spatially simple clockwise temporal path from $v_{2b_{\mathrm{lo}} + 3}$ to $v_{2b_{\mathrm{lo}} + 1 - N} = v_{2b_{\mathrm{lo}} + 1 + N}$ exists in all of $\mathcal{E}$. Such a path traverses the $N - 2$ edges $e_{2b_{\mathrm{lo}} + 2 + r}$ ($r = 1, \dots, N - 2$) at times $t_1 < \dots < t_{N - 2}$:
- The first edge $e_{2b_{\mathrm{lo}} + 3}$ lies in $\mathcal{Q}_1$ (since $2Q + 3 \le 2b_{\mathrm{lo}} + 3 \le 4Q - 1$) and satisfies $2b_{\mathrm{lo}} + 3 \equiv 2Q + 3 \pmod 4$. Every timestamp-$2$ edge in $\mathcal{E}$ either lies in $\mathcal{Q}_0$ (variable) or has index $2b_{\mathrm{lo}}(\ell') + 1 \equiv 2Q + 1 \pmod 4$ (edge). Hence $e_{2b_{\mathrm{lo}} + 3}$ has no timestamp $2$, so $t_1 \ge 4$.
- The last edge $e_{2b_{\mathrm{lo}} + N}$ lies in $\mathcal{Q}_3$ (since $6Q \le 2b_{\mathrm{lo}} + N \le 8Q - 4$) and satisfies $2b_{\mathrm{lo}} + N \equiv 2Q \pmod 4$. Every timestamp-$(N + 3)$ edge in $\mathcal{E}$ either lies in $\mathcal{Q}_2$ (variable) or has index $2b_{\mathrm{lo}}(\ell') + 2 + N \equiv 2Q + 2 \pmod 4$ (edge). Hence $e_{2b_{\mathrm{lo}} + N}$ has no timestamp $N + 3$, so $t_{N - 2} \le N + 1$.
- By Lemma 1(3), the non-decreasing invariant $\Delta^+(r) = t_r - (2b_{\mathrm{lo}} + 2 + r)$ satisfies
  $$1 - 2b_{\mathrm{lo}} \;\le\; \Delta^+(1) \;\le\; \dots \;\le\; \Delta^+(N - 2) \;\le\; (N + 1) - (2b_{\mathrm{lo}} + N) \;=\; 1 - 2b_{\mathrm{lo}}.$$
  Thus $t_r = r + 3$ for all $1 \le r \le N - 2$, forcing the path to traverse $(e_{2b_{\mathrm{lo}} + 2 + r}, r + 3) \in D_{b_{\mathrm{lo}} + 1}^+$ for all $1 \le r \le N - 2$.
- However, since $p \ge 2$, the row $b_{\mathrm{lo}} + 1 \in C_{\mathrm{unused}}$ and column $c^* := 0 \in V_{\mathrm{unused}}$ satisfy $\Phi(b_{\mathrm{lo}} + 1, 0) \notin \mathcal{E}$. Its step index along $D_{b_{\mathrm{lo}} + 1}^+$ is
  $$r^* := (0 - (b_{\mathrm{lo}} + 1)) \bmod N = N - b_{\mathrm{lo}} - 1.$$
  Since $Q \le b_{\mathrm{lo}} \le 2Q - 2$ and $Q \ge 2$, we have $1 < 2Q + 1 \le r^* \le 3Q - 1 < 4Q - 2 = N - 2$. Thus $\Phi(b_{\mathrm{lo}} + 1, 0)$ lies strictly among the required edges, contradiction.

By Lemma 1(2), $\mathcal{E}'$ contains a spatially simple counterclockwise path $Q_\ell^-$ from $v_{2b_{\mathrm{lo}} + 3}$ to $v_{2b_{\mathrm{lo}} + 1 - N}$ traversing $e_{(2b_{\mathrm{lo}} + 3 - r) \bmod 2N}$ at times $t_1 < \dots < t_{N + 2}$ ($1 \le r \le N + 2$). By Lemma 1(4), the non-decreasing odd integer sequence $\Delta^-(r) = t_r + (2b_{\mathrm{lo}} + 3 - r)$ satisfies
$$2b_{\mathrm{lo}} + 3 \;\le\; \Delta^-(1) \;\le\; \dots \;\le\; \Delta^-(N + 2) \;\le\; (N + 4) + (2b_{\mathrm{lo}} + 3 - (N + 2)) \;=\; 2b_{\mathrm{lo}} + 5.$$
Hence $\Delta^-(r) \in \{2b_{\mathrm{lo}} + 3,\; 2b_{\mathrm{lo}} + 5\}$ for all $r$. Constant $\Delta^- \equiv 2b_{\mathrm{lo}} + 3$ yields Case (a) ($\mathrm{StartExt}(\ell) \cup D_{b_{\mathrm{lo}}}^-$); constant $\Delta^- \equiv 2b_{\mathrm{lo}} + 5$ yields Case (b) ($D_{b_{\mathrm{lo}} + 1}^- \cup \mathrm{EndExt}(\ell)$); any single switch at $r_0 \in \{1, \dots, N + 1\}$ uses at least $3$ edges of $\mathrm{StartExt}(\ell) \cup \mathrm{EndExt}(\ell)$ (Case (c)). $\square$

---

## 4. Proof of Theorem 1 (Soundness and $\mathsf{NP}$-Hardness)

*Proof of Theorem 1.* Let $G = (V, E)$ be an arbitrary graph with $p = |V| \ge 2$ and $q = |E| \ge 1$, and let $\mathcal{G}_G = (C_{2N}, \mathcal{E}, w)$ be constructed as in Section 2.

**Upper bound.** Let $S^* \subseteq V$ be a minimum vertex cover of $G$ ($|S^*| = \tau(G)$), and choose $b^*(\ell) = 0$ if $u_\ell \in S^*$ and $b^*(\ell) = 1$ otherwise. By Lemma 2, $\mathcal{E}'(S^*, b^*)$ is temporally connected with weight
$$\mathrm{OPT}(\mathcal{G}_G) \;\le\; w\bigl(\mathcal{E}'(S^*, b^*)\bigr) \;=\; K_0 - q(p + 1) + \tau(G) \;\le\; K_0 - q(p + 1) + p.$$

**Lower bound.** Let $\mathcal{E}' \subseteq \mathcal{E}$ be any optimal temporally connected subgraph of $\mathcal{G}_G$ ($w(\mathcal{E}') = \mathrm{OPT}(\mathcal{G}_G)$). By Lemma 3, $F_{\mathrm{forced}} \subseteq \mathcal{E}'$. By Lemma 4, for every variable $u \in \{0, \dots, p - 1\}$ there is a clockwise path $P_u^+ \subseteq \mathcal{E}'$ in Case (a), (b), or (c), and for every edge $\ell \in \{0, \dots, q - 1\}$ there is a counterclockwise path $Q_\ell^- \subseteq \mathcal{E}'$ in Case (a), (b), or (c).

We first prove that **no** variable $u$ and **no** edge $\ell$ can use $3$ or more extension edges in $\mathcal{E}'$ (in particular, Case (c) never occurs, and $\mathcal{E}'$ contains exactly $2$ extension edges per gadget). Recall from Section 2.4 that the $p + q$ extension sets $\mathrm{Ext}(u) := \mathrm{StartExt}(u) \cup \mathrm{EndExt}(u)$ and $\mathrm{Ext}(\ell) := \mathrm{StartExt}(\ell) \cup \mathrm{EndExt}(\ell)$ are pairwise disjoint and disjoint from $F_{\mathrm{forced}}$. Moreover, for each variable $u$, every individual edge in $\mathrm{Ext}(u)$ has weight at least $\min\bigl(H,\; \lfloor \mathrm{tot}_{\mathrm{lo}}(u) / 2 \rfloor\bigr) \ge H - (W - 1) d_u$ (since $\lfloor (2H - (W - 1) d_u + 1) / 2 \rfloor = H - \lfloor (W - 1) d_u / 2 \rfloor \ge H - (W - 1) d_u$, and $H \ge H - (W - 1) d_u$ for all $d_u \ge 0$). Similarly, for each edge $\ell$, every individual edge in $\mathrm{Ext}(\ell)$ has weight at least $\lfloor (2H - (W - 1)) / 2 \rfloor \ge H - (W - 1)$.

By Lemma 4, for every variable $u$, $\mathcal{E}' \cap \mathrm{Ext}(u)$ contains either $\mathrm{StartExt}(u)$ (weight $\mathrm{tot}_{\mathrm{lo}}(u) = M_{\mathrm{sw}} - (W - 1) d_u + 1$), or $\mathrm{EndExt}(u)$ (weight $\mathrm{tot}_{\mathrm{hi}}(u) = M_{\mathrm{sw}}$), or at least $3$ edges of $\mathrm{Ext}(u)$ (which by pigeonhole contains either all of $\mathrm{StartExt}(u)$ plus an edge of $\mathrm{EndExt}(u)$, or all of $\mathrm{EndExt}(u)$ plus an edge of $\mathrm{StartExt}(u)$). Similarly, for every edge $\ell$, $\mathcal{E}' \cap \mathrm{Ext}(\ell)$ contains either $\mathrm{StartExt}(\ell)$, or $\mathrm{EndExt}(\ell)$, or at least $3$ edges of $\mathrm{Ext}(\ell)$. Therefore:
- For every variable $u$, $w(\mathcal{E}' \cap \mathrm{Ext}(u)) \ge \min(\mathrm{tot}_{\mathrm{lo}}(u), \mathrm{tot}_{\mathrm{hi}}(u)) \ge M_{\mathrm{sw}} - (W - 1) d_u$. If $|\mathcal{E}' \cap \mathrm{Ext}(u)| \ge 3$, then either $w(\mathcal{E}' \cap \mathrm{Ext}(u)) \ge \mathrm{tot}_{\mathrm{lo}}(u) + H$ or $w(\mathcal{E}' \cap \mathrm{Ext}(u)) \ge 2H + \lfloor \mathrm{tot}_{\mathrm{lo}}(u) / 2 \rfloor$; in either case (for all $d_u \ge 0$),
  $$w(\mathcal{E}' \cap \mathrm{Ext}(u)) \;\ge\; M_{\mathrm{sw}} - (W - 1) d_u + \bigl(H - (W - 1) p\bigr).$$
- For every edge $\ell$, $w(\mathcal{E}' \cap \mathrm{Ext}(\ell)) \ge M_{\mathrm{sw}} - (W - 1)$. If $|\mathcal{E}' \cap \mathrm{Ext}(\ell)| \ge 3$, then
  $$w(\mathcal{E}' \cap \mathrm{Ext}(\ell)) \;\ge\; M_{\mathrm{sw}} - (W - 1) + \bigl(H - (W - 1)\bigr) \;\ge\; M_{\mathrm{sw}} - (W - 1) + \bigl(H - (W - 1) p\bigr).$$

Suppose for contradiction that at least one variable $u$ or edge $\ell$ has $|\mathcal{E}' \cap \mathrm{Ext}(\cdot)| \ge 3$. Summing $w(F_{\mathrm{forced}})$ and $w(\mathcal{E}' \cap \mathrm{Ext}(\cdot))$ over all $p$ variables and $q$ edges (using $\sum_{u=0}^{p-1} d_u = 2q$ and ignoring all non-forced core edges, which have nonnegative weight):
$$\begin{aligned}
w(\mathcal{E}') &\;\ge\; w(F_{\mathrm{forced}}) + \sum_{u=0}^{p-1} w(\mathcal{E}' \cap \mathrm{Ext}(u)) + \sum_{\ell=0}^{q-1} w(\mathcal{E}' \cap \mathrm{Ext}(\ell)) \\
&\;\ge\; \bigl(N^2 - 2p^2 - 5pq - 2q^2\bigr) + (p + q) M_{\mathrm{sw}} - 2q(W - 1) - q(W - 1) + H - (W - 1) p \\
&\;=\; K_0 - q(W - 1) + \Bigl(H - (W - 1)(p + 2q) - p^2 - q^2 - 3pq\Bigr) \\
&\;=\; K_0 - q(p + 1) + p + 10 \;>\; K_0 - q(p + 1) + p \;\ge\; \mathrm{OPT}(\mathcal{G}_G),
\end{aligned}$$
a contradiction!

Consequently, for every variable $u$, $P_u^+$ must be in Lemma 4(1)(a) or 4(1)(b), and for every edge $\ell$, $Q_\ell^-$ must be in Lemma 4(2)(a) or 4(2)(b). Define $S := \{u \in V : P_u^+ \text{ is in Case (a)}\}$ and $b(\ell) := 0$ if $Q_\ell^-$ is in Case (a) else $1$. Then $\mathcal{E}'(S, b) \subseteq \mathcal{E}'$! Since all edge weights are positive, Lemma 2 yields
$$K_0 - q(p + 1) + p \;\ge\; \mathrm{OPT}(\mathcal{G}_G) \;=\; w(\mathcal{E}') \;\ge\; w\bigl(\mathcal{E}'(S, b)\bigr) \;=\; K_0 + |S| - (p + 1)\,\#\mathrm{cov}(S, b).$$
If $\#\mathrm{cov}(S, b) \le q - 1$, then the right-hand side is at least
$$K_0 + 0 - (p + 1)(q - 1) \;=\; K_0 - q(p + 1) + (p + 1) \;>\; K_0 - q(p + 1) + p,$$
a contradiction. Therefore $\#\mathrm{cov}(S, b) = q$, which means for every edge $e_\ell^G = \{u_\ell, v_\ell\} \in E$, either $u_\ell \in S$ or $v_\ell \in S$; hence $S$ is a valid vertex cover of $G$, and
$$\mathrm{OPT}(\mathcal{G}_G) \;\ge\; K_0 - q(p + 1) + |S| \;\ge\; K_0 - q(p + 1) + \tau(G).$$

Combining the upper and lower bounds establishes the exact identity
$$\mathrm{OPT}(\mathcal{G}_G) \;=\; N^2 - (p + q)^2 + (p + q) M_{\mathrm{sw}} - q(p + 1) + \tau(G).$$
Therefore $G$ has a vertex cover of size at most $k$ if and only if $\mathcal{G}_G$ has a (strictly or non-strictly) temporally connected spanning subgraph of total weight at most $N^2 - (p + q)^2 + (p + q) M_{\mathrm{sw}} - q(p + 1) + k$. Since the construction takes polynomial time and every weight is a positive integer bounded by $H + 1 = O((p + q)^2) = O(n^2)$, both non-strict and strict $\mathrm{TC}$ on proper temporal cycles are strongly $\mathsf{NP}$-hard. $\blacksquare$
