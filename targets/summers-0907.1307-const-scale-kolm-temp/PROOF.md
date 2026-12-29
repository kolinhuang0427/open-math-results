# Proof: No Constant-Size Tile Set Achieves Both Constant Scale and $O(K(X))$ Temperature Sequences

## 1. Statement (`arXiv:0907.1307v1`, `section5.tex` L3–5)
Let $T$ be any finite tile set in the multiple temperature model (`section2.tex`), with maximum single-side glue strength $M_T := \max_{t \in T,\, \vec{u} \in U_2} \mathrm{str}_t(\vec{u}) \in \mathbb{N}$ (note $M_T$ is a constant depending only on $T$; if $M_T = 0$, only the seed ever attaches, which is trivial). A single seed tile $t_{\mathrm{seed}} \in T$ is placed at the origin $(0, 0)$.

Recall that for a finite connected shape $X \subseteq \mathbb{Z}^2$ and scale $c \in \mathbb{N}$ ($c \ge 1$), $X^c := \{(x, y) \in \mathbb{Z}^2 : (\lfloor x/c \rfloor, \lfloor y/c \rfloor) \in X\}$. A system $\mathcal{T} = (T, \sigma, \langle \tau_i \rangle_{i=0}^{k-1})$ *uniquely produces* $X^c$ if there exists an assembly $\alpha$ with $\mathrm{dom}(\alpha) = X^c$ such that the set of terminal assemblies satisfies $\mathcal{A}_{\Box}[\mathcal{T}] = \{\alpha\}$, and **every** finite assembly sequence $\vec{\alpha}$ in $\mathcal{T}$ extends to an assembly sequence $\vec{\alpha}'$ finishing all $k$ temperature phases with final assembly $\alpha$.

**Theorem 1.** For every finite tile set $T$, every scaling factor $c \in \mathbb{N}$ ($c \ge 1$), and every constant $C \in \mathbb{N}$, there exists a finite connected shape $X \subseteq \mathbb{Z}^2$ (containing $(0, 0)$) such that for every temperature sequence $\langle \tau_i \rangle_{i=0}^{k-1}$ of length $k \le C \cdot K(X)$, the system $\mathcal{T} = (T, \sigma, \langle \tau_i \rangle_{i=0}^{k-1})$ does not uniquely produce $X^c$ (even if $X^c$ is allowed to be translated so the seed lies anywhere in $X^c$).

*(This holds for both plain Kolmogorov complexity $C(X)$ and prefix-free Kolmogorov complexity $K(X)$.)*

---

## 2. Hard-but-Simple Shape Family $X_{B_n}$
Fix a universal deterministic Turing machine $U$ defining both $K(\cdot)$ and the time-bounded complexity $C^t(s) := \min\{|p| : U(p) \text{ outputs } s \text{ in at most } t \text{ steps}\}$.

For each integer $n \ge 2$, let $B_n \in \{0, 1\}^{n^2}$ be the lexicographically first binary string of length $n^2$ such that $C^{n^8}(B_n) \ge \lfloor n^2 / 2 \rfloor$.
- **Existence:** The number of binary strings of length strictly less than $\lfloor n^2 / 2 \rfloor$ is $2^{\lfloor n^2/2 \rfloor} - 1 < 2^{n^2}$ for all $n \ge 2$. Since $U$ is deterministic, at least one string in $\{0, 1\}^{n^2}$ has no program of length $< \lfloor n^2/2 \rfloor$ outputting it within $n^8$ steps.
- **Unbounded Kolmogorov complexity:** Given a self-delimiting description of $n$ (length $\log_2 n + 2 \log_2 \log_2 n + O(1) \le 2 \log_2 n + O(1)$ bits), a fixed program enumerates all $B \in \{0, 1\}^{n^2}$ in lexicographic order, simulates all programs of length $< \lfloor n^2/2 \rfloor$ for $n^8$ steps, and outputs the first $B$ not produced. Thus $K(B_n) \le 2 \log_2 n + O(1)$.
- **Shape definition:** Index the bits of $B_n$ as $B_n(i, j)$ for $0 \le i, j < n$, and set
  $$X_{B_n} := \{0, 1, \dots, 2n\}^2 \setminus \{(2i + 1, 2j + 1) : 0 \le i, j < n,\; B_n(i, j) = 1\}.$$
  Every even row $\{0, \dots, 2n\} \times \{2j\}$ and every even column $\{2i\} \times \{0, \dots, 2n\}$ is completely contained in $X_{B_n}$, so the full grid graph $G^\#_{X_{B_n}}$ is connected (a finite shape) and $(0, 0) \in X_{B_n}$. Clearly $X_{B_n}$ is computable from $(n, B_n)$, so $K(X_{B_n}) \le 2 \log_2 n + O(1)$.
- **Bounding box:** Define $R := \{0, 1, \dots, (2n+1)c - 1\}^2$ (or translated by the seed offset $(s_x, s_y) \in \{0, \dots, (2n+1)c - 1\}^2$ if translation is allowed; storing $(s_x, s_y)$ costs $O(\log n)$ bits). Note $X_{B_n}^c \subseteq R$, $(0, 0) \in R$, $|R| = ((2n+1)c)^2 = O(c^2 n^2)$, and the inner and outer perimeters
  $$\partial_{\mathrm{in}} R := \{p \in R : \exists \vec{u} \in U_2,\; p + \vec{u} \notin R\}, \qquad \partial_{\mathrm{out}} R := \{p \notin R : \exists \vec{u} \in U_2,\; p + \vec{u} \in R\}$$
  have exact sizes
  $$t := |\partial_{\mathrm{in}} R| = 4((2n+1)c - 1) = 8cn + 4c - 4 < 12cn, \qquad |\partial_{\mathrm{out}} R| = 4(2n+1)c = 8cn + 4c \le 12cn$$
  for all $n \ge 1$ and $c \ge 1$ (since $4c - 4 < 4c \le 4cn$).

---

## 3. Lemma 1 (Canonical Temperature Phases and $\tau$-Stability)
Here an assembly $\alpha$ is viewed as an edge-weighted planar grid graph on $\mathrm{dom}(\alpha)$ with edge weight $\mathrm{str}_\alpha(\vec{m}, \vec{u}) \in \{0, 1, \dots, M_T\}$ for each nonzero bond. A *cut* of $\alpha$ not containing the seed $s_0 = (0, 0)$ is a nonempty subset $S \subseteq \mathrm{dom}(\alpha) \setminus \{s_0\}$, and its strength is $\mathrm{cut}_\alpha(S) := \sum_{u \in S,\, v \in \mathrm{dom}(\alpha) \setminus S} w_\alpha(u, v)$. The assembly $\alpha$ is $\tau$-stable iff $\mathrm{cut}_\alpha(S) \ge \tau$ for every nonempty $S \subseteq \mathrm{dom}(\alpha) \setminus \{s_0\}$.

**Lemma 1.**
1. *(Temperature cap)* If $\tau_i > 4 M_T$, then in phase $i$ every non-seed tile can be removed by deleting the cut $\mathrm{dom}(\alpha) \setminus \{s_0\}$ (strength $\le 4 M_T < \tau_i$), and no tile can be $\tau_i$-stably added (since every tile has $4$ sides, max binding strength $\le 4 M_T < \tau_i$). Thus phase $i$ uniquely resets the assembly to $\sigma = \{s_0\}$, so we may assume $\tau_i \in \{0, 1, \dots, 4 M_T + 1\}$.
2. *(Unique maximum $\tau$-stable subassembly)* For any finite assembly $\alpha$ containing $s_0$ and any $\tau \in \mathbb{N}$, there is a **unique** inclusion-maximum $\tau$-stable subassembly $\eta(\alpha, \tau) \subseteq \alpha$ containing $s_0$. Moreover, deleting arbitrary cuts of strength $< \tau$ not containing $s_0$ until no such cut remains always terminates at $\eta(\alpha, \tau)$.
3. *(Persistence of $\tau$-stability)* If $\eta$ is $\tau$-stable (containing $s_0$) and $\eta'$ is obtained by adding a single tile $x$ attached to $\eta$ with total bond strength $\ge \tau$, then $\eta'$ is $\tau$-stable.

*Proof.*
(1) Immediate from $\deg(s_0) \le 4$ and $\deg(x) \le 4$.

(2) First note $\{s_0\}$ is $\tau$-stable (vacuously). If $A, B \subseteq \mathrm{dom}(\alpha)$ both contain $s_0$ and are $\tau$-stable, let $S \subseteq A \cup B$ be any nonempty set not containing $s_0$. Wlog $S \cap A \neq \emptyset$. Every edge between $S \cap A$ and $A \setminus S$ is an edge between $S$ and $(A \cup B) \setminus S$, so $\mathrm{cut}_{A \cup B}(S) \ge \mathrm{cut}_A(S \cap A) \ge \tau$. Thus $A \cup B$ is $\tau$-stable; taking the union of all $\tau$-stable subassemblies containing $s_0$ gives the unique maximum $\eta(\alpha, \tau)$. Finally, if a cut $S \subseteq \mathrm{dom}(\beta) \setminus \{s_0\}$ of $\beta$ has strength $< \tau$ (where $\eta(\alpha, \tau) \subseteq \beta \subseteq \alpha$), then $S \cap \mathrm{dom}(\eta(\alpha, \tau))$ must be empty (otherwise $\mathrm{cut}_{\eta(\alpha, \tau)}(S \cap \mathrm{dom}(\eta(\alpha, \tau))) \le \mathrm{cut}_\beta(S) < \tau$, contradiction). Thus deleting weak cuts never removes any tile of $\eta(\alpha, \tau)$, and terminates precisely at $\eta(\alpha, \tau)$.

(3) Let $S \subseteq \mathrm{dom}(\eta') \setminus \{s_0\}$ be nonempty. If $x \notin S$, $\mathrm{cut}_{\eta'}(S) \ge \mathrm{cut}_\eta(S) \ge \tau$. If $S = \{x\}$, $\mathrm{cut}_{\eta'}(\{x\}) \ge \tau$ by hypothesis. If $x \in S$ and $S' := S \setminus \{x\} \neq \emptyset$, then $S' \subseteq \mathrm{dom}(\eta) \setminus \{s_0\}$ is nonempty, and every edge between $S'$ and $\mathrm{dom}(\eta) \setminus S'$ is also an edge between $S$ and $\mathrm{dom}(\eta') \setminus S$, so $\mathrm{cut}_{\eta'}(S) \ge \mathrm{cut}_\eta(S') \ge \tau$. $\square$

---

## 4. Lemma 2 (Dual-Distance-$< D$ Contraction for Planar Exterior Graphs)
Let $\eta$ be any finite $\tau$-stable assembly containing $s_0 \in R$ with $1 \le \tau \le 4 M_T$, and set $D := \max(\tau, 2) \le 4 M_T + 2 = O_T(1)$.
Partition the edge set of $\eta$ disjointly into:
- $E_{\mathrm{in}}(\eta)$: all nonzero-weight bonds with **both** endpoints in $R$;
- $E_{\mathrm{ext}}(\eta)$: all nonzero-weight bonds with **at least one** endpoint outside $R$.

Let $T_{\mathrm{alive}} := \partial_{\mathrm{in}} R \cap \mathrm{dom}(\eta)$ be the set of boundary tiles of $R$ present in $\eta$, and define the planar exterior graph $G_{\mathrm{ext}} := G_{\mathrm{ext}}(\eta)$ with vertex set $T_{\mathrm{alive}} \cup (\mathrm{dom}(\eta) \setminus R)$ and edge set $E_{\mathrm{ext}}(\eta)$, capping every edge weight $w$ to $\min(w, D) \in \{1, \dots, D\}$ (which preserves every cut of weight $< D$ unchanged). Because $\eta$ is $\tau$-stable with $\tau \ge 1$ and $s_0 \in R$, every nonempty subset $S \subseteq \mathrm{dom}(\eta) \setminus R$ satisfies $\mathrm{cut}_\eta(S) \ge \tau \ge 1$; hence every connected component of $G_{\mathrm{ext}}$ meets $T_{\mathrm{alive}}$ (in particular, if $T_{\mathrm{alive}} = \emptyset$, then $\mathrm{dom}(\eta) \setminus R = \emptyset$ and $G_{\mathrm{ext}}$ is empty).

Form the connected planar multigraph $G^+ := G_{\mathrm{ext}} \cup C_R$, where $C_R$ is the dummy cycle connecting all $t$ points of $\partial_{\mathrm{in}} R$ in cyclic order, drawn just inside the square $R$ so that $C_R$ bounds a single empty face $f_R$ and every edge of $G_{\mathrm{ext}}$ lies strictly outside $f_R$ (and outside the open square enclosed by $C_R$). Since every connected component of $G_{\mathrm{ext}}$ intersects $T_{\mathrm{alive}} \subseteq V(C_R)$, the multigraph $G^+$ is connected; moreover, $|C_R| = t$, and the only edges of the dual $(G^+)^*$ incident to $f_R$ are the dummy dual edges $C_R^*$.

Let $F_{\mathrm{deep}}$ be the set of faces $f$ of $G^+$ at unweighted dual-edge distance $\mathrm{dist}_{(G^+)^*}(f_R, f) \ge D$ from $f_R$. Let $E_{\mathrm{deep}} \subseteq E(G_{\mathrm{ext}})$ be all edges of $G_{\mathrm{ext}}$ incident to at least one face in $F_{\mathrm{deep}}$. Define $H$ from $G_{\mathrm{ext}}$ by contracting every edge in $E_{\mathrm{deep}}$ (recording the induced equivalence relation $\equiv_{\mathrm{deep}}$ on $T_{\mathrm{alive}}$, removing self-loops, and merging parallel edges by summing weights capped at $D$).

**Lemma 2.**
1. *(Exact $D$-capped cut preservation)* For every bipartition $(A, B)$ of $T_{\mathrm{alive}}$ (with $A, B \neq \emptyset$):
   - If some equivalence class of $\equiv_{\mathrm{deep}}$ meets both $A$ and $B$, then $\mathrm{mincut}_{G_{\mathrm{ext}}}(A, B) \ge D$.
   - Otherwise, writing $\tilde{A}, \tilde{B}$ for the images of $A, B$ in $V(H)$, we have $\min(\mathrm{mincut}_{G_{\mathrm{ext}}}(A, B), D) = \min(\mathrm{mincut}_H(\tilde{A}, \tilde{B}), D)$.
2. *(Bounded treewidth)* $\mathrm{tw}(H) \le 5D = O_T(1)$.

*Proof.*
(1) Contracting edges only merges vertices (and capping summed parallel weights at $D$ never reduces any cut below $D$), so every cut of weight $< D$ in $H$ separating $\tilde{A}, \tilde{B}$ pulls back to a cut of the exact same weight in $G_{\mathrm{ext}}$ separating $A, B$ (and in particular, if $\tilde{A} \cap \tilde{B} \neq \emptyset$, no cut of weight $< D$ can exist once we prove the converse below).

For the converse, let $E' = \partial_{G_{\mathrm{ext}}}(S)$ be a **minimum-weight** cut of $G_{\mathrm{ext}}$ separating $A$ and $B$ ($A \subseteq S$, $B \cap S = \emptyset$), and assume its total weight is $< D$. Since every edge has integer weight $\ge 1$, $|E'| \le D - 1$. Extend $S$ to $\partial_{\mathrm{in}} R \setminus T_{\mathrm{alive}}$ arbitrarily (putting all of $\partial_{\mathrm{in}} R \setminus T_{\mathrm{alive}}$ outside $S$; these vertices have no incident edges in $G_{\mathrm{ext}}$) and set $F_C := \partial_{C_R}(S \cap \partial_{\mathrm{in}} R)$. Then $E' \cup F_C = \partial_{G^+}(S)$ is a cut of the connected planar multigraph $G^+$, so its dual $(E' \cup F_C)^*$ is an Eulerian subgraph of $(G^+)^*$ and decomposes into an edge-disjoint union of simple dual cycles $\gamma_1, \dots, \gamma_m$.

Suppose some simple cycle $\gamma_j$ does not contain $f_R$. Since every edge of $F_C^*$ is incident to $f_R$, we have $\gamma_j \subseteq (E')^*$. By the Jordan curve theorem, $\gamma_j$ separates the plane into two regions, one containing $f_R$ (and hence all of $C_R$ and $A \cup B$) and the other containing some set of vertices $U \subseteq V(G_{\mathrm{ext}}) \setminus T_{\mathrm{alive}}$. Replacing $S$ by $S \triangle U$ preserves $A \subseteq S \triangle U$ and $B \cap (S \triangle U) = \emptyset$, and changes the cut of $G_{\mathrm{ext}}$ to $E' \setminus \{e : e^* \in \gamma_j\}$ (every edge crossing $\gamma_j$ now has both endpoints on the same side, while all other edges are unchanged). Since $|\gamma_j| \ge 1$ and every edge has weight $\ge 1$, this strictly reduces the cut weight, contradicting minimality of $E'$.

Hence every $\gamma_j$ passes through $f_R$. Being a simple cycle, $\gamma_j$ uses exactly $2$ edges incident to $f_R$ (both in $F_C^*$), and at most $|E'| \le D - 1$ edges of $(E')^*$. Therefore $|\gamma_j| \le D + 1$, so every face on $\gamma_j$ has dual-edge distance at most $\lfloor (D + 1)/2 \rfloor \le D - 1 < D$ from $f_R$ (since $D \ge 2$). Consequently, no edge of $E'$ is incident to any face in $F_{\mathrm{deep}}$, i.e., $E' \cap E_{\mathrm{deep}} = \emptyset$. Thus $S$ is constant on every connected component of $(V(G_{\mathrm{ext}}), E_{\mathrm{deep}})$: no $\equiv_{\mathrm{deep}}$-class meets both $A$ and $B$, and $E'$ descends to a cut of $H$ separating $\tilde{A}, \tilde{B}$ of the exact same weight.

(2) Let $H^+$ be obtained from $G^+$ by contracting all edges of $E_{\mathrm{deep}}$ and deleting any primal self-loops created during contraction (retaining $C_R$ edges). Observe that every face $f \in V((G^+)^*) \setminus F_{\mathrm{deep}}$ has a shortest dual path to $f_R$ in $(G^+)^*$ whose vertices all lie at distance $< D$ from $f_R$; therefore the induced dual subgraph $K^* := (G^+)^*[V((G^+)^*) \setminus F_{\mathrm{deep}}]$ is **connected**. Consequently, no primal cycle in $E_{\mathrm{deep}}$ can separate two faces of $K^*$. When edges of $E_{\mathrm{deep}}$ are contracted sequentially in $G^+$:
- contracting a non-loop edge $e \in E_{\mathrm{deep}}$ deletes its dual edge $e^*$ (which has at least one endpoint in $F_{\mathrm{deep}}$);
- any primal self-loop $e \in E_{\mathrm{deep}}$ formed during contraction encloses a region containing no face of $K^*$ (since $K^*$ is connected and lies outside $F_{\mathrm{deep}}$), so $e^*$ is a dual bridge separating off a pendant dual component contained entirely in $F_{\mathrm{deep}}$; deleting this primal self-loop removes that dual component inside $F_{\mathrm{deep}}$ without merging or disconnecting any faces of $K^*$.

After contracting all of $E_{\mathrm{deep}}$ and deleting created self-loops, every edge incident to $F_{\mathrm{deep}}$ has been removed, leaving $(H^+)^* \cong K^* = (G^+)^*[V((G^+)^*) \setminus F_{\mathrm{deep}}]$. Thus $(H^+)^*$ is a connected planar multigraph of radius $\le D - 1$. By the classical radius-treewidth bound for planar graphs (Baker 1994 / Eppstein 2000: a planar graph of radius $r$ has treewidth $\le 3r + 1$), we have $\mathrm{tw}((H^+)^*) \le 3(D - 1) + 1 = 3D - 2$.

To pass back to $H^+$, recall that both treewidth and branchwidth of a multigraph equal the maximum over its $2$-connected blocks (with blocks of $\le 1$ edge having $\mathrm{bw} \le 1$ and $\mathrm{tw} \le 1$), and planar duality induces a bijection between the $2$-connected blocks $B$ of $H^+$ and the $2$-connected blocks $B^*$ of $(H^+)^*$ (up to bridges and self-loops). By Seymour–Thomas (1994), $\mathrm{bw}(B) = \mathrm{bw}(B^*)$ for every $2$-connected planar multigraph $B$ with $|E(B)| \ge 2$, and for any graph with $\mathrm{bw} \ge 2$, $\mathrm{bw} - 1 \le \mathrm{tw} \le \lfloor 3 \cdot \mathrm{bw} / 2 \rfloor - 1$. Hence if $\mathrm{bw}((H^+)^*) \ge 2$,
$$\mathrm{bw}(H^+) = \mathrm{bw}((H^+)^*) \le \mathrm{tw}((H^+)^*) + 1 \le 3D - 1,$$
$$\mathrm{tw}(H) \le \mathrm{tw}(H^+) \le \left\lfloor \frac{3(3D - 1)}{2} \right\rfloor - 1 \le 5D$$
(since $H$ is obtained from $H^+$ by deleting $C_R$ edges and merging parallel edges, neither of which increases treewidth). If $\mathrm{bw}((H^+)^*) \le 1$, then every $2$-connected block of $H^+$ has at most $1$ edge or is a bundle of parallel edges / a cycle, so $\mathrm{tw}(H) \le \mathrm{tw}(H^+) \le 2 \le 5D$. $\square$

---

## 5. Lemma 3 (Self-Contained Bounded-Treewidth $D$-Capped Mimicking Network)
**Lemma 3.** For every graph $H$ of treewidth $\le w$ with positive integer edge weights, threshold $D \ge 2$, and terminal subset $\widetilde{T} \subseteq V(H)$ of size $|\widetilde{T}| \le t$, there exists a graph $M$ containing $\widetilde{T}$ with integer edge weights in $\{1, \dots, D\}$ such that:
1. $|V(M)| \le K_{w,D} \cdot (t + 1)$ and $|E(M)| \le K_{w,D} \cdot (t + 1)$ for a finite constant $K_{w,D}$ depending only on $(w, D)$;
2. for every bipartition $(A, B)$ of $\widetilde{T}$, $\min(\mathrm{mincut}_M(A, B), D) = \min(\mathrm{mincut}_H(A, B), D)$.

*Proof.*
If $|\widetilde{T}| \le 1$, take $M := (\widetilde{T}, \emptyset)$, which satisfies (1) and (2) vacuously. Assume $|\widetilde{T}| \ge 2$. Take a rooted tree decomposition $(\mathcal{T}, \{X_b\})$ of $H$ of width $\le w$ (so $|X_b| \le w + 1$). For each terminal $u \in \widetilde{T}$, mark one bag $b(u)$ containing $u$. Let $\mathcal{S}$ be the set of *special* bags consisting of the root, all marked bags, and all lowest common ancestors of pairs of marked bags; since there are $\le t$ marked bags, $|\mathcal{S}| \le 2t + 1$ (root plus at most $t$ marked bags plus at most $t - 1$ distinct LCAs, hence $\le 2t$; we keep the loose bound $|\mathcal{S}| \le 2t + 1$).

Removing $\mathcal{S}$ partitions $\mathcal{T} \setminus \mathcal{S}$ into:
- maximal subtrees attached to a single special bag $b \in \mathcal{S}$ (merge all such subtrees for a given $b$ into one region $\mathcal{R}_b$, boundary $Y_b := X_b$, size $\le w + 1$; at most $|\mathcal{S}| \le 2t + 1$ such regions);
- maximal components $\mathcal{R}_{b_1, b_2}$ lying between an ancestor special bag $b_1 \in \mathcal{S}$ and its unique closest descendant special bag $b_2 \in \mathcal{S}$ (boundary $Y_{b_1, b_2} := X_{b_1} \cup X_{b_2}$, size $\le 2w + 2$; at most $|\mathcal{S}| - 1 \le 2t$ such regions, corresponding to edges of the compressed tree on $\mathcal{S}$).

In total there are at most $2|\mathcal{S}| - 1 \le 4t + 1$ regions. Assign every edge $e = (x, y) \in E(H)$ to a single bag $b_e$ containing both $x$ and $y$, partitioning $E(H)$ disjointly into: (i) edges assigned to special bags $b \in \mathcal{S}$ (at most $\binom{w+1}{2}$ distinct vertex pairs per special bag, summing parallel weights capped at $D$), and (ii) edge sets $E(\mathcal{R})$ for each of the $\le 4t + 1$ regions $\mathcal{R}$ (with boundary $Y_{\mathcal{R}}$ of size $s \le 2w + 2$).

By the tree-decomposition connectivity axiom:
- every vertex of $V(\mathcal{R})$ that also appears in any bag outside $\mathcal{R}$ belongs to $Y_{\mathcal{R}}$;
- every terminal $u \in \widetilde{T}$ appearing in $V(\mathcal{R})$ has $b(u) \in \mathcal{S}$ outside $\mathcal{R}$, so $u \in Y_{\mathcal{R}}$.

Thus each region subgraph $H_{\mathcal{R}} := (V(\mathcal{R}), E(\mathcal{R}))$ interacts with the rest of $H$ (and with $\widetilde{T}$) exclusively through $Y_{\mathcal{R}}$, so its entire contribution to all $D$-capped cuts separating bipartitions of $\widetilde{T}$ is captured by the function $f_{\mathcal{R}} : \{0, 1\}^{Y_{\mathcal{R}}} \to \{0, 1, \dots, D\}$ defined by
$$f_{\mathcal{R}}(\chi) := \min\Bigl(D,\; \min\bigl\{\mathrm{cut}_{H_{\mathcal{R}}}(S, V(\mathcal{R}) \setminus S) : S \cap Y_{\mathcal{R}} = \chi^{-1}(1)\bigr\}\Bigr).$$
(Indeed, for non-negative integers $a_r$, $\min(\sum_r a_r, D) = \min(\sum_r \min(a_r, D), D)$.)

For each $s \le 2w + 2$, the set of functions $f : \{0, 1\}^s \to \{0, \dots, D\}$ realizable by some finite graph with positive integer edge weights is finite (size at most $(D + 1)^{2^{2w+2}}$). Fix once and for all a single minimum-size witness graph $W_f$ (with integer weights in $\{1, \dots, D\}$; capping any edge weight at $D$ preserves $f$) for each realizable $f$, set $C_{w,D} := \max_f \max(|V(W_f)|, |E(W_f)|)$, and define
$$K_{w,D} := 4 C_{w,D} + 2\binom{w+1}{2} + 2(w + 1).$$
Replacing each $H_{\mathcal{R}}$ by $W_{f_{\mathcal{R}}}$ yields a graph $M$ satisfying (2), with
$$|V(M)| \le (2t + 1)(w + 1) + (4t + 1) C_{w,D} \le K_{w,D}(t + 1), \qquad |E(M)| \le (2t + 1)\binom{w+1}{2} + (4t + 1) C_{w,D} \le K_{w,D}(t + 1),$$
establishing (1). $\square$

---

## 6. Proof of Theorem 1 (Boundary-Transcript Simulation via Pruned-Exterior Mimicking Networks)
Suppose for contradiction that a finite tile set $T$, constant scale $c \in \mathbb{N}$ ($c \ge 1$), and constant $C \in \mathbb{N}$ exist such that for every finite connected shape $X$, there exists a temperature sequence $\langle \tau_i \rangle_{i=0}^{k-1}$ of length $k \le C \cdot K(X)$ with $\mathcal{T} = (T, \sigma, \langle \tau_i \rangle_{i=0}^{k-1})$ uniquely producing $X^c$.

Fix any sufficiently large $n \ge 2$ and consider $X = X_{B_n}$ with $k \le C \cdot K(X_{B_n}) \le 2C \log_2 n + O(1)$. By Lemma 1(1), assume $\tau_i \in \{0, \dots, 4 M_T + 1\}$ for all $0 \le i < k$.

We inductively construct a valid assembly sequence $\vec{\alpha}$ of $\mathcal{T}$ finishing all $k$ temperature phases, ending at $\tau_i$-terminal assemblies $\alpha^{(i)}$ (with $\alpha^{(-1)} := \sigma$), while recording a short transcript $w_i$ for each phase $i \in \{0, \dots, k - 1\}$:
- **Start of phase $i$:**
  - If $\tau_i = 0$, set $\eta^{(i)} := \alpha^{(i-1)}$ (no deletions) and record `PHASE_0`, then enter the growth loop below (recording any boundary additions $(p^*, t^*)$ on $\partial_{\mathrm{out}} R$ and `END_PHASE`; note a $\tau_i = 0$ phase terminates only if no position admits a $0$-stable tile addition, and the simulator handles it uniformly).
  - If $\tau_i = 4 M_T + 1$, reset $\eta^{(i)} := \alpha^{(i)} := \sigma$ (Lemma 1(1)) and record `RESET`.
  - If $1 \le \tau_i \le 4 M_T$, delete cuts of strength $< \tau_i$ not containing $s_0$ until reaching the unique maximum $\tau_i$-stable subassembly $\eta^{(i)} = \eta(\alpha^{(i-1)}, \tau_i)$ (Lemma 1(2)). Let
    $$T_{\mathrm{alive}}^{(i)} := \partial_{\mathrm{in}} R \cap \mathrm{dom}(\eta^{(i)})$$
    be the set of surviving boundary tiles of $R$. Apply Lemmas 2 and 3 to the **pruned $\tau_i$-stable exterior graph** $G_{\mathrm{ext}}(\eta^{(i)})$ on terminal set $T_{\mathrm{alive}}^{(i)}$ with $D = \max(\tau_i, 2) \le 4 M_T + 2$ and $w = 5D$ to obtain the equivalence partition $\equiv_{\mathrm{deep}}^{(i)}$ on $T_{\mathrm{alive}}^{(i)}$ and the $D$-capped mimicking network $M'_i$ on terminal set $\widetilde{T}_{\mathrm{alive}}^{(i)} := T_{\mathrm{alive}}^{(i)} / {\equiv_{\mathrm{deep}}^{(i)}}$ of size $|V(M'_i)|, |E(M'_i)| \le K_{5D, D}(t + 1) = O_{T,c}(n)$ with integer weights in $\{1, \dots, D\}$. (If $T_{\mathrm{alive}}^{(i)} = \emptyset$, then $G_{\mathrm{ext}}(\eta^{(i)})$ and $M'_i$ are empty.) Record in $w_i$: $\tau_i$, the bitmask of $T_{\mathrm{alive}}^{(i)} \subseteq \partial_{\mathrm{in}} R$, $\equiv_{\mathrm{deep}}^{(i)}$, $M'_i$, and $\eta^{(i)}|_{\partial_{\mathrm{out}} R}$.
- **Growth in phase $i$ ($\tau_i \le 4 M_T$):** By Lemma 1(3), no further deletions ever occur in phase $i$. Repeat:
  1. If any position $p \in R$ has a tile $t \in T$ that can be $\tau_i$-stably added to the current assembly, execute the lexicographically first such $(p, t)$.
  2. Otherwise (no $\tau_i$-stable addition exists in $R$), since the current finite assembly sequence is valid and $\mathcal{T}$ uniquely produces $\alpha$, invoke the definition of unique production (including the extension clause of `section2.tex` L87) to pick a valid completion $\vec{\gamma}$ finishing phase $i$.
     - If $\vec{\gamma}$ adds no tile to $\partial_{\mathrm{out}} R$ before finishing phase $i$, execute $\vec{\gamma}$ to terminate phase $i$ at $\alpha^{(i)}$, record `END_PHASE` in $w_i$, and exit the loop.
     - Otherwise, let $(p^*, t^*)$ be the **first** tile added by $\vec{\gamma}$ to $\partial_{\mathrm{out}} R$. Execute the prefix of $\vec{\gamma}$ up to and including $(p^*, t^*)$ (every prior step lies in $\mathbb{Z}^2 \setminus (R \cup \partial_{\mathrm{out}} R)$ and does not interact with $R$), record $(p^*, t^*)$ in $w_i$, and return to step 1.

Since no deletions occur during growth, each position in $\partial_{\mathrm{out}} R$ receives at most one tile per phase, so at most $|\partial_{\mathrm{out}} R| \le 12cn$ events $(p^*, t^*)$ are recorded in $w_i$.

### Lemma 4 (Exact Deterministic Reconstruction of $\eta^{(i)}|_R$)
Let $\alpha := \alpha^{(i-1)}$, $\tau := \tau_i \in \{1, \dots, 4 M_T\}$, $D := \max(\tau, 2)$, $\eta := \eta(\alpha, \tau)$, $T_{\mathrm{alive}} := \partial_{\mathrm{in}} R \cap \mathrm{dom}(\eta)$, and let $(\equiv_{\mathrm{deep}}, M')$ be the equivalence partition and $D$-capped mimicking network produced by Lemmas 2 and 3 from $G_{\mathrm{ext}}(\eta)$ on $T_{\mathrm{alive}}$. Define the following deterministic procedure `Reconstruct_eta_R` given only $\alpha|_R$ (hence its internal edge set $E_{\mathrm{in}}$ on $R$), $\tau$, $T_{\mathrm{alive}}$, $\equiv_{\mathrm{deep}}$, and $M'$:
1. Delete all dead boundary tiles $T_{\mathrm{dead}} := (\partial_{\mathrm{in}} R \cap \mathrm{dom}(\alpha)) \setminus T_{\mathrm{alive}}$ from $\mathrm{dom}(\alpha) \cap R$, initializing
   $$U := (\mathrm{dom}(\alpha) \cap R) \setminus T_{\mathrm{dead}}.$$
2. Repeat until no deletion occurs:
   - Form the auxiliary weighted graph $J'(U)$ as the **disjoint union** of $(U, E_{\mathrm{in}}[U])$ and the **unmodified** graph $M'$, plus one linking edge $(u, [u]_{\equiv_{\mathrm{deep}}})$ of weight $D$ for each $u \in T_{\mathrm{alive}}$ (where $[u]_{\equiv_{\mathrm{deep}}} \in \widetilde{T}_{\mathrm{alive}} \subseteq V(M')$; if $T_{\mathrm{alive}} = \emptyset$, then $J'(U) = (U, E_{\mathrm{in}}[U])$).
   - For each $v \in U \setminus \{s_0\}$, run Ford–Fulkerson with flow capped at $\tau$ from $s_0$ to $v$ in $J'(U)$.
   - If some $v \in U \setminus \{s_0\}$ has an $(s_0, v)$-cut $S \subseteq V(J'(U)) \setminus \{s_0\}$ ($v \in S$) of weight $< \tau$, update $U \leftarrow U \setminus (S \cap U)$ (deleting **only** vertices in $U$, leaving $M'$ completely unchanged) and continue the loop.
3. Return $U$.

**Claim.** `Reconstruct_eta_R` terminates in at most $|R|$ iterations and outputs $U = \mathrm{dom}(\eta) \cap R$ (hence $\alpha|_U = \eta|_R$).

*Proof.*
Since every deletion removes $S \cap U \ni v \neq \emptyset$, $|U|$ strictly decreases by at least $1$ per iteration, so the loop terminates in at most $|R|$ iterations. Note also that $s_0 \in \mathrm{dom}(\eta) \cap R \subseteq (\mathrm{dom}(\alpha) \cap R) \setminus T_{\mathrm{dead}}$, so $s_0 \in U$ and $T_{\mathrm{alive}} \subseteq U$ initially.

**Direction 1 (No false negatives: $\mathrm{dom}(\eta) \cap R \subseteq U$ is an invariant).**
Assume $\mathrm{dom}(\eta) \cap R \subseteq U$ at the start of an iteration (so in particular $s_0 \in U$ and $T_{\mathrm{alive}} \subseteq U$), and let $S \subseteq V(J'(U)) \setminus \{s_0\}$ satisfy $\mathrm{cut}_{J'(U)}(S) < \tau$. We show $S \cap (\mathrm{dom}(\eta) \cap R) = \emptyset$. Suppose for contradiction there exists $w \in S \cap (\mathrm{dom}(\eta) \cap R)$.

Put $U_S := S \cap U$, $A := S \cap T_{\mathrm{alive}}$, and $B := T_{\mathrm{alive}} \setminus A$. Since $\mathrm{cut}_{J'(U)}(S) < \tau \le D$, no weight-$D$ linking edge $(u, [u]_{\equiv_{\mathrm{deep}}})$ crosses $S$, so $u \in S \iff [u]_{\equiv_{\mathrm{deep}}} \in S$ for every $u \in T_{\mathrm{alive}}$. Hence no $\equiv_{\mathrm{deep}}$-class meets both $A$ and $B$, the images $\tilde{A}, \tilde{B} \subseteq \widetilde{T}_{\mathrm{alive}}$ are disjoint, $S \cap \widetilde{T}_{\mathrm{alive}} = \tilde{A}$, and
$$\mathrm{cut}_{J'(U)}(S) = \mathrm{cut}_{(U, E_{\mathrm{in}}[U])}(U_S) + \mathrm{cut}_{M'}(S \cap V(M')).$$
Because $\mathrm{dom}(\eta) \cap R \subseteq U$, restricting $E_{\mathrm{in}}[U]$ to $\mathrm{dom}(\eta) \cap R$ can only decrease cut weights:
$$\mathrm{cut}_{E_{\mathrm{in}}(\eta)}(U_S \cap \mathrm{dom}(\eta)) \le \mathrm{cut}_{(U, E_{\mathrm{in}}[U])}(U_S).$$
Consider three cases for $(A, B)$:
- *Case 1a ($A \neq \emptyset$ and $B \neq \emptyset$):* In $M'$, $S \cap V(M')$ separates $\tilde{A}$ from $\tilde{B}$, so $\mathrm{mincut}_{M'}(\tilde{A}, \tilde{B}) \le \mathrm{cut}_{M'}(S \cap V(M')) < \tau \le D$. By Lemma 3(2) and Lemma 2(1) on $G_{\mathrm{ext}}(\eta)$, $\mathrm{mincut}_{G_{\mathrm{ext}}(\eta)}(A, B) = \mathrm{mincut}_{M'}(\tilde{A}, \tilde{B})$, so there exists $S_{\mathrm{ext}} \subseteq V(G_{\mathrm{ext}}(\eta))$ with $S_{\mathrm{ext}} \cap T_{\mathrm{alive}} = A$ and $\mathrm{cut}_{G_{\mathrm{ext}}(\eta)}(S_{\mathrm{ext}}) \le \mathrm{cut}_{M'}(S \cap V(M'))$. Set $S_\eta := (U_S \cap \mathrm{dom}(\eta)) \cup S_{\mathrm{ext}} \subseteq \mathrm{dom}(\eta)$. Note $w \in S_\eta \neq \emptyset$; moreover $s_0 \notin S_\eta$ (since $s_0 \notin U_S$, and if $s_0 \in T_{\mathrm{alive}}$ then $s_0 \notin A = S_{\mathrm{ext}} \cap T_{\mathrm{alive}}$). Using $E(\eta) = E_{\mathrm{in}}(\eta) \sqcup E_{\mathrm{ext}}(\eta)$ and $S_\eta \cap V(G_{\mathrm{ext}}(\eta)) = S_{\mathrm{ext}}$, we obtain
  $$\mathrm{cut}_\eta(S_\eta) = \mathrm{cut}_{E_{\mathrm{in}}(\eta)}(U_S \cap \mathrm{dom}(\eta)) + \mathrm{cut}_{G_{\mathrm{ext}}(\eta)}(S_{\mathrm{ext}}) \le \mathrm{cut}_{J'(U)}(S) < \tau,$$
  contradicting $\tau$-stability of $\eta$.
- *Case 1b ($A = \emptyset$):* Set $S_\eta := U_S \cap \mathrm{dom}(\eta) \subseteq (\mathrm{dom}(\eta) \cap R) \setminus (T_{\mathrm{alive}} \cup \{s_0\})$. Then $w \in S_\eta \neq \emptyset$, $s_0 \notin S_\eta$, and $S_\eta$ has no incident edges in $E_{\mathrm{ext}}(\eta)$, so $\mathrm{cut}_\eta(S_\eta) = \mathrm{cut}_{E_{\mathrm{in}}(\eta)}(S_\eta) \le \mathrm{cut}_{J'(U)}(S) < \tau$, contradicting $\tau$-stability of $\eta$.
- *Case 1c ($B = \emptyset$, so $T_{\mathrm{alive}} \subseteq U_S$):* Set $S_\eta := (U_S \cap \mathrm{dom}(\eta)) \cup (\mathrm{dom}(\eta) \setminus R)$. Then $w \in S_\eta \neq \emptyset$, $s_0 \notin S_\eta$ (as $s_0 \in R \setminus U_S$), and $V(G_{\mathrm{ext}}(\eta)) \subseteq S_\eta$ so zero edges of $E_{\mathrm{ext}}(\eta)$ cross $S_\eta$. Thus $\mathrm{cut}_\eta(S_\eta) = \mathrm{cut}_{E_{\mathrm{in}}(\eta)}(U_S \cap \mathrm{dom}(\eta)) \le \mathrm{cut}_{J'(U)}(S) < \tau$, again contradicting $\tau$-stability of $\eta$.

Hence $S \cap (\mathrm{dom}(\eta) \cap R) = \emptyset$. Deleting $S \cap U$ therefore never removes any tile of $\mathrm{dom}(\eta) \cap R$ (in particular, $s_0 \in U$ and $T_{\mathrm{alive}} \subseteq U$ persist at every iteration, and $M'$ remains completely intact).

**Direction 2 (No false positives: at termination, $U \subseteq \mathrm{dom}(\eta) \cap R$).**
Let $U$ be the output upon termination. By Direction 1 and the initialization $U \subseteq (\mathrm{dom}(\alpha) \cap R) \setminus T_{\mathrm{dead}}$, we have $\mathrm{dom}(\eta) \cap R \subseteq U$ and $U \cap \partial_{\mathrm{in}} R = T_{\mathrm{alive}}$. Consider the subassembly $\beta$ of $\alpha$ with domain
$$\mathrm{dom}(\beta) := U \cup (\mathrm{dom}(\eta) \setminus R).$$
Clearly $\eta \subseteq \beta \subseteq \alpha$ and $s_0 \in \mathrm{dom}(\beta)$. Because $\mathrm{dom}(\beta) \cap \partial_{\mathrm{in}} R = U \cap \partial_{\mathrm{in}} R = T_{\mathrm{alive}} = \mathrm{dom}(\eta) \cap \partial_{\mathrm{in}} R$ and $\mathrm{dom}(\beta) \setminus R = \mathrm{dom}(\eta) \setminus R$, no edge of $\alpha$ connects $U \setminus T_{\mathrm{alive}}$ to $\mathbb{Z}^2 \setminus R$; thus the edge set of $\beta$ is the **exact disjoint union**
$$E(\beta) = E_{\mathrm{in}}[U] \;\sqcup\; E_{\mathrm{ext}}(\eta).$$

We prove $\beta$ is $\tau$-stable. Take any nonempty $W \subseteq \mathrm{dom}(\beta) \setminus \{s_0\}$, and put $W_{\mathrm{in}} := W \cap U$, $W_{\mathrm{ext}} := W \cap V(G_{\mathrm{ext}}(\eta))$, $A := W \cap T_{\mathrm{alive}}$, and $B := T_{\mathrm{alive}} \setminus A$. Then
$$\mathrm{cut}_\beta(W) = \mathrm{cut}_{(U, E_{\mathrm{in}}[U])}(W_{\mathrm{in}}) + \mathrm{cut}_{G_{\mathrm{ext}}(\eta)}(W_{\mathrm{ext}}).$$
- *Case 2a ($W_{\mathrm{in}} = \emptyset$):* Then $W \subseteq \mathrm{dom}(\eta) \setminus R \subseteq \mathrm{dom}(\eta) \setminus \{s_0\}$ is nonempty, and every edge of $\beta$ incident to $W$ belongs to $E_{\mathrm{ext}}(\eta) \subseteq E(\eta)$. Hence $\mathrm{cut}_\beta(W) = \mathrm{cut}_\eta(W) \ge \tau$ by $\tau$-stability of $\eta$.
- *Case 2b ($W_{\mathrm{in}} \neq \emptyset$):* Choose any vertex $v \in W_{\mathrm{in}} \subseteq U \setminus \{s_0\}$. By the stopping condition of `Reconstruct_eta_R`, every set $S \subseteq V(J'(U)) \setminus \{s_0\}$ containing $v$ satisfies $\mathrm{cut}_{J'(U)}(S) \ge \tau$.
  - If $A = \emptyset$, take $S := W_{\mathrm{in}} \subseteq V(J'(U)) \setminus \{s_0\}$; zero edges of $M'$ and zero linking edges cross $S$, so $\mathrm{cut}_\beta(W) \ge \mathrm{cut}_{(U, E_{\mathrm{in}}[U])}(W_{\mathrm{in}}) = \mathrm{cut}_{J'(U)}(S) \ge \tau$.
  - If $B = \emptyset$ (so $T_{\mathrm{alive}} \subseteq W_{\mathrm{in}}$), take $S := W_{\mathrm{in}} \cup V(M') \subseteq V(J'(U)) \setminus \{s_0\}$ (since $s_0 \notin W_{\mathrm{in}}$ and $V(M') \cap U = \emptyset$); zero edges of $M'$ and zero linking edges cross $S$, so $\mathrm{cut}_\beta(W) \ge \mathrm{cut}_{(U, E_{\mathrm{in}}[U])}(W_{\mathrm{in}}) = \mathrm{cut}_{J'(U)}(S) \ge \tau$.
  - If $A \neq \emptyset$ and $B \neq \emptyset$: if some $\equiv_{\mathrm{deep}}$-class meets both $A$ and $B$, or if $\mathrm{mincut}_{G_{\mathrm{ext}}(\eta)}(A, B) \ge D$, then Lemma 2(1) gives $\mathrm{cut}_\beta(W) \ge \mathrm{cut}_{G_{\mathrm{ext}}(\eta)}(W_{\mathrm{ext}}) \ge D \ge \tau$. Otherwise $\tilde{A}, \tilde{B}$ are disjoint nonempty subsets partitioning $\widetilde{T}_{\mathrm{alive}}$ and $\mathrm{mincut}_{M'}(\tilde{A}, \tilde{B}) = \mathrm{mincut}_{G_{\mathrm{ext}}(\eta)}(A, B) < D$ by Lemma 2(1) and Lemma 3(2). Let $S_M \subseteq V(M')$ be a minimum $(\tilde{A}, \tilde{B})$-cut in $M'$ with $S_M \cap \widetilde{T}_{\mathrm{alive}} = \tilde{A}$, so $\mathrm{cut}_{M'}(S_M) \le \mathrm{cut}_{G_{\mathrm{ext}}(\eta)}(W_{\mathrm{ext}})$. Set $S := W_{\mathrm{in}} \cup S_M \subseteq V(J'(U)) \setminus \{s_0\}$. Then $v \in S$, $s_0 \notin S$ (since $s_0 \notin W_{\mathrm{in}}$ and $V(M') \cap U = \emptyset$), and for every $u \in T_{\mathrm{alive}}$ we have $u \in W_{\mathrm{in}} \iff u \in A \iff [u]_{\equiv_{\mathrm{deep}}} \in \tilde{A} \iff [u]_{\equiv_{\mathrm{deep}}} \in S_M$, so **zero** linking edges cross $S$. Therefore
    $$\mathrm{cut}_\beta(W) = \mathrm{cut}_{(U, E_{\mathrm{in}}[U])}(W_{\mathrm{in}}) + \mathrm{cut}_{G_{\mathrm{ext}}(\eta)}(W_{\mathrm{ext}}) \ge \mathrm{cut}_{(U, E_{\mathrm{in}}[U])}(W_{\mathrm{in}}) + \mathrm{cut}_{M'}(S_M) = \mathrm{cut}_{J'(U)}(S) \ge \tau.$$

Thus $\beta$ is $\tau$-stable. Since $\eta = \eta(\alpha, \tau)$ is the unique maximum $\tau$-stable subassembly of $\alpha$ containing $s_0$ (Lemma 1(2)), we obtain $\beta \subseteq \eta$, hence $U = \mathrm{dom}(\beta) \cap R \subseteq \mathrm{dom}(\eta) \cap R$. Combined with Direction 1, $U = \mathrm{dom}(\eta) \cap R$. $\square$

### Deterministic Reconstruction of $B_n$ and Contradiction
Consider the fixed deterministic algorithm $\mathcal{A}_{T,c}$ that takes $w = (n, (s_x, s_y), w_0, \dots, w_{k-1})$ and maintains the current assembly restricted to $R \cup \partial_{\mathrm{out}} R$:
- Start with $\alpha^{(-1)}|_{R \cup \partial_{\mathrm{out}} R} = \sigma$.
- In phase $i$ ($1 \le \tau_i \le 4 M_T$): execute `Reconstruct_eta_R` on $(\alpha^{(i-1)}|_R, \tau_i, T_{\mathrm{alive}}^{(i)}, \equiv_{\mathrm{deep}}^{(i)}, M'_i)$ to compute the exact restriction $\eta^{(i)}|_R$ (Lemma 4), and initialize $\partial_{\mathrm{out}} R$ to the recorded $\eta^{(i)}|_{\partial_{\mathrm{out}} R}$.
- Simulate the growth loop exactly: greedily execute the lex-first $\tau_i$-stable addition in $R$ (all neighbors of every $p \in R$ lie in $R \cup \partial_{\mathrm{out}} R$, which is maintained identically!) until none exists, then read the next $(p^*, t^*)$ from $w_i$ and place it on $\partial_{\mathrm{out}} R$, repeating until `END_PHASE`.
- After phase $k - 1$, since $\mathcal{T}$ uniquely produces $\alpha$ with $\mathrm{dom}(\alpha) = X_{B_n}^c$, read off $B_n(i, j) = \mathbf{1}[(c(2i+1), c(2j+1)) \notin \mathrm{dom}(\alpha^{(k-1)}|_R)]$ for all $0 \le i, j < n$ (shifted by $(s_x, s_y)$ if translated).

*(Note: when $\tau_i = 0$, $\mathcal{A}_{T,c}$ skips deletion and retains $\alpha^{(i-1)}|_{\partial_{\mathrm{out}} R}$ from phase $i - 1$, then runs the growth loop; when $\tau_i = 4 M_T + 1$, it resets both $R$ and $\partial_{\mathrm{out}} R$ to $\sigma$.)*

**Bit-length and runtime contradiction:**
- **Length of program $(\mathcal{A}_{T,c}, w)$:** Each phase record $w_i$ encodes: $\tau_i$ ($O_T(1)$ bits), the bitmask of $T_{\mathrm{alive}}^{(i)} \subseteq \partial_{\mathrm{in}} R$ ($t < 12cn$ bits), $\equiv_{\mathrm{deep}}^{(i)}$ ($O(t \log t) = O_{T,c}(n \log n)$ bits), $M'_i$ ($O_{T,c}(n)$ vertices and edges with weights in $\{1, \dots, D\}$, taking $O_{T,c}(n \log n)$ bits), $\eta^{(i)}|_{\partial_{\mathrm{out}} R}$ ($O_{T,c}(n)$ bits), and $\le 12cn$ additions $(p^*, t^*)$ ($O_{T,c}(n \log n)$ bits). Over $k \le 2C \log_2 n + O(1)$ phases, the total program length (including the $O_{T,c}(1)$-bit description of $\mathcal{A}_{T,c}$) is
  $$L(n) = O_{T,c,C}(n \log^2 n) < \left\lfloor \frac{n^2}{2} \right\rfloor$$
  for all sufficiently large $n$.
- **Runtime of $\mathcal{A}_{T,c}(w)$:** In each phase, $|V(J'_i(U))| \le |R| + |V(M'_i)| = O_{T,c}(n^2)$ and $|E(J'_i(U))| \le |E_{\mathrm{in}}| + |E(M'_i)| + t = O_{T,c}(n^2)$. Capped Ford–Fulkerson runs in $O(\tau_i \cdot |E(J'_i(U))|) = O_{T,c}(n^2)$ per vertex, $O_{T,c}(n^4)$ per deletion pass, and at most $|R| = O_{T,c}(n^2)$ passes, giving $O_{T,c}(n^6)$ time per phase. Greedy growth performs at most $|R| = O_{T,c}(n^2)$ additions, each scanning $R$ in $O_{T,c}(n^2)$ time ($O_{T,c}(n^4)$ total). Over $k = O_C(\log n)$ phases, the total runtime is
  $$O_{T,c,C}(n^6 \log n) \le n^8$$
  for all sufficiently large $n$.

This contradicts $C^{n^8}(B_n) \ge \lfloor n^2 / 2 \rfloor$. $\square$

*(Remark: The exact same proof rules out any $k = O(K(X)^d)$ for any fixed constant $d$, indeed any $k = o(n / \log n)$.)*
