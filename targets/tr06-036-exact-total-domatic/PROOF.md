# `Exact-(2, N+, N+)-Partition` Is `DP`-Complete

## Theorem

**Theorem 1.** *Let $\mathrm{td}(G)$ denote the total domatic number of a finite simple undirected graph $G = (V, E)$, i.e., the largest integer $k \ge 0$ such that $V(G)$ admits a partition into $k$ pairwise disjoint total dominating sets (equivalently, a coloring $c : V(G) \to [k]$ such that $\{c(u) : u \in N_G(v)\} = [k]$ for every $v \in V(G)$, where $N_G(v)$ is the open neighborhood of $v$). Then*
$$\mathrm{Exact}\text{-}(2, \mathbb{N}^+, \mathbb{N}^+)\text{-Partition} := \{G : \mathrm{td}(G) = 2\}$$
*is $\mathsf{DP}$-complete under deterministic polynomial-time many-one reductions. Together with Riege and Rothe (`ECCC TR02-068` / `arXiv:cs/0212016` / `TR06-036` Theorem 17(2)), this completes the $(\mathbb{N}^+, \mathbb{N}^+)$ row of `TR06-036` Table 2 to the exact optimal threshold `1 | 2`.*

---

## Proof

**Membership in $\mathsf{DP}$.** Recall $\mathsf{DP} = \{L_1 \cap L_2 : L_1 \in \mathsf{NP},\; L_2 \in \mathsf{coNP}\}$. A finite graph $G$ satisfies $\mathrm{td}(G) = 2$ iff $G \in (2, \mathbb{N}^+, \mathbb{N}^+)\text{-Partition}$ (in $\mathsf{NP}$, by guessing $c : V(G) \to \{0, 1\}$ and verifying $c(N_G(v)) = \{0, 1\}$ for all $v \in V(G)$) and $G \notin (3, \mathbb{N}^+, \mathbb{N}^+)\text{-Partition}$ (in $\mathsf{coNP}$, cf. `TR06-036` Fact 12). Note that every part $V_i$ of a $k$-total-domatic coloring of a nonempty graph is automatically nonempty (since $V(G) \ne \emptyset$ has some vertex $v$, which must have a neighbor in $V_i$).

**Observation (Disjoint union).** *For any two nonempty finite simple graphs $G_1$ and $G_2$, $\mathrm{td}(G_1 \sqcup G_2) = \min\bigl(\mathrm{td}(G_1),\, \mathrm{td}(G_2)\bigr)$.* Indeed, open neighborhoods in $G_1 \sqcup G_2$ stay inside their respective component, so $c : V(G_1 \sqcup G_2) \to [k]$ is a $k$-total-domatic coloring iff both $c|_{V(G_1)}$ and $c|_{V(G_2)}$ are.

---

### Lemma 1 (Three-versus-One Reduction $R(H)$, Avoiding Total Domatic Number $2$)

*A $k$-uniform hypergraph $H = (V_H, E_H)$ is **rainbow $q$-colorable** if there exists $c : V_H \to \{0, \dots, q-1\}$ such that $c(e) = \{0, \dots, q-1\}$ for every $e \in E_H$, and is **properly $2$-colorable** if there exists $c : V_H \to \{0, 1\}$ such that $|c(e)| = 2$ for every $e \in E_H$. There is a deterministic polynomial-time construction $H \mapsto R(H)$ taking any nonempty simple $4$-uniform hypergraph $H = (V_H, E_H)$ (with $E_H \ne \emptyset$) to a finite simple graph $R(H)$ such that:*
1. *If $H$ is rainbow $3$-colorable, then $\mathrm{td}(R(H)) = 3$.*
2. *If $H$ is not properly $2$-colorable, then $\mathrm{td}(R(H)) = 1$.*

*Proof.* Define $R(H)$ on the disjoint union of vertex sets
$$V(R(H)) := V_H \sqcup E_H \sqcup \{r_0, r_1, r_2, d\}$$
with edges:
- $\{v, e\}$ for every $e \in E_H$ and $v \in e$;
- the triangle $\{r_0, r_1\}, \{r_1, r_2\}, \{r_0, r_2\}$;
- $\{r_i, v\}$ for every $i \in \{0, 1, 2\}$ and every $v \in V_H$;
- $\{r_i, d\}$ for every $i \in \{0, 1, 2\}$.

Clearly $R(H)$ is finite, simple, nonempty, and computable in time $O(|V_H| + |E_H|)$. Also $\deg_{R(H)}(d) = 3$, $\deg_{R(H)}(e) = |e| = 4$ for every $e \in E_H$, $\deg_{R(H)}(v) \ge 3$ for every $v \in V_H$, and $\deg_{R(H)}(r_i) = 3 + |V_H| \ge 7$ (as $E_H \ne \emptyset$ implies $|V_H| \ge 4$). Hence $3 = \delta(R(H)) \ge \mathrm{td}(R(H)) \ge 1$ always (for $\mathrm{td} \ge 1$, color every vertex $0$; since $\delta \ge 1$, every vertex has a neighbor of color $0$).

1. *(Completeness)* Suppose $c_H : V_H \to \{0, 1, 2\}$ is a rainbow $3$-coloring of $H$. Define $c : V(R(H)) \to \{0, 1, 2\}$ by $c(v) := c_H(v)$ for $v \in V_H$, $c(r_i) := i$ for $i \in \{0, 1, 2\}$, and $c(e) := c(d) := 0$ for all $e \in E_H$. Then:
   - $N_{R(H)}(d) = \{r_0, r_1, r_2\}$ has colors $\{0, 1, 2\}$;
   - for each $v \in V_H$, $N_{R(H)}(v) \supseteq \{r_0, r_1, r_2\}$ has colors $\{0, 1, 2\}$;
   - for each $e \in E_H$, $N_{R(H)}(e) = e$ has colors $c_H(e) = \{0, 1, 2\}$;
   - fixing any $e_0 \in E_H$, for each $i \in \{0, 1, 2\}$ we have $N_{R(H)}(r_i) \supseteq V_H \supseteq e_0$, which has colors $c_H(e_0) = \{0, 1, 2\}$.

   Thus $c$ is a $3$-total-domatic coloring, and combined with $\mathrm{td}(R(H)) \le \deg(d) = 3$, we get $\mathrm{td}(R(H)) = 3$.

2. *(Soundness)* Suppose for contradiction that $\mathrm{td}(R(H)) \ge 2$, and let $c : V(R(H)) \to \{0, 1\}$ be a $2$-total-domatic coloring. For every hyperedge $e \in E_H$, $N_{R(H)}(e) = e \subseteq V_H$, so $c(e) = \{0, 1\}$. Therefore $c|_{V_H} : V_H \to \{0, 1\}$ leaves no hyperedge monochromatic, contradicting that $H$ is not properly $2$-colorable. Since $\mathrm{td}(R(H)) \ge 1$, we obtain $\mathrm{td}(R(H)) = 1$. $\square$

---

### Lemma 2 (Three-versus-Two Reduction $S(G)$, Avoiding Total Domatic Number $1$)

*There is a deterministic polynomial-time construction $G \mapsto S(G)$ taking any simple graph $G = (V_G, E_G)$ with $E_G \ne \emptyset$ to a finite simple graph $S(G)$ such that:*
1. *If $G$ is properly $3$-colorable, then $\mathrm{td}(S(G)) = 3$.*
2. *If $G$ is not properly $3$-colorable, then $\mathrm{td}(S(G)) = 2$.*

*Proof.* Define $S(G)$ on the disjoint union of vertex sets
$$V(S(G)) := V_G \sqcup \{w_e : e \in E_G\} \sqcup \{T_e : e \in E_G\} \sqcup \{r_0, r_1, r_2, d\}$$
with edges:
- for each edge $e = \{u, v\} \in E_G$, the three edges $\{T_e, u\}, \{T_e, v\}, \{T_e, w_e\}$;
- the triangle $\{r_0, r_1\}, \{r_1, r_2\}, \{r_0, r_2\}$;
- $\{r_i, x\}$ for every $i \in \{0, 1, 2\}$ and every $x \in V_G \sqcup \{w_e : e \in E_G\}$;
- $\{r_i, d\}$ for every $i \in \{0, 1, 2\}$.

Clearly $S(G)$ is finite, simple, nonempty, and computable in time $O(|V_G| + |E_G|)$. Since $\deg_{S(G)}(d) = 3$, we have $\mathrm{td}(S(G)) \le 3$.

- *(Lower bound $\mathrm{td}(S(G)) \ge 2$ always)* Define $c_2 : V(S(G)) \to \{0, 1\}$ by $c_2(v) := 0$ for all $v \in V_G$, $c_2(w_e) := 1$ and $c_2(T_e) := 0$ for all $e \in E_G$, $c_2(r_0) := c_2(r_2) := 0$, $c_2(r_1) := 1$, and $c_2(d) := 0$. Every $x \in V_G \sqcup \{w_e : e \in E_G\} \sqcup \{d\}$ is adjacent to $\{r_0, r_1, r_2\}$ (colors $\{0, 1\}$); every $T_e$ ($e = \{u, v\}$) has $N_{S(G)}(T_e) = \{u, v, w_e\}$ (colors $\{0, 1\}$); and fixing any $e_0 = \{u_0, v_0\} \in E_G$, every $r_i$ is adjacent to $\{u_0, w_{e_0}\}$ (colors $\{0, 1\}$). Thus $\mathrm{td}(S(G)) \ge 2$.

- *(Characterization $\mathrm{td}(S(G)) = 3 \iff G$ is $3$-colorable)*
  - **($\Rightarrow$)** Let $c : V(S(G)) \to \{0, 1, 2\}$ be a $3$-total-domatic coloring. For every edge $e = \{u, v\} \in E_G$, we have $N_{S(G)}(T_e) = \{u, v, w_e\}$ of size $3$, so $c(\{u, v, w_e\}) = \{0, 1, 2\}$; in particular, $c(u) \ne c(v)$. Thus $c|_{V_G}$ is a proper $3$-coloring of $G$.
  - **($\Leftarrow$)** Let $c_G : V_G \to \{0, 1, 2\}$ be a proper $3$-coloring of $G$. Define $c : V(S(G)) \to \{0, 1, 2\}$ by $c(v) := c_G(v)$ for $v \in V_G$, setting $c(w_e)$ to the unique color in $\{0, 1, 2\} \setminus \{c_G(u), c_G(v)\}$ for each $e = \{u, v\} \in E_G$, and setting $c(r_i) := i$ ($i \in \{0, 1, 2\}$) and $c(T_e) := c(d) := 0$. Then every $T_e$ has $c(N(T_e)) = \{c_G(u), c_G(v), c(w_e)\} = \{0, 1, 2\}$; every $x \in V_G \sqcup \{w_e : e \in E_G\} \sqcup \{d\}$ has $N(x) \supseteq \{r_0, r_1, r_2\}$ (colors $\{0, 1, 2\}$); and fixing any $e_0 = \{u_0, v_0\} \in E_G$, every $r_i$ has $N(r_i) \supseteq \{u_0, v_0, w_{e_0}\}$ (colors $\{0, 1, 2\}$). Hence $\mathrm{td}(S(G)) = 3$.

Since $\mathrm{td}(S(G)) \in \{2, 3\}$, both (1) and (2) follow. $\square$

---

### Completion of $\mathsf{DP}$-Hardness

By **Austrin, Bhangale, and Potukuchi** (*Improved Inapproximability of Rainbow Coloring*, `arXiv:1810.02784v3`, Theorem 1.3 with $t = 1, d = 3$, also proved separately in Section 4; independently Guruswami–Sandeep, `LIPIcs.APPROX-RANDOM.2019.15` / `ECCC TR19-094`), the promise problem `RAINBOW(4, 3, 2)` is $\mathsf{NP}$-hard under deterministic polynomial-time many-one reductions: for any language $L_1 \in \mathsf{NP}$, there is a deterministic polynomial-time reduction $x \mapsto H_x$ producing a $4$-uniform hypergraph $H_x$ such that
$$x \in L_1 \implies H_x \text{ is rainbow } 3\text{-colorable}, \qquad x \notin L_1 \implies H_x \text{ is not properly } 2\text{-colorable}.$$
(Deduplicating hyperedges and replacing an empty edge set by a single $4$-edge on $4$ vertices preserves both properties and ensures $H_x$ is simple with $E_{H_x} \ne \emptyset$.)

Now let $L \in \mathsf{DP}$ be arbitrary, so $L = L_1 \cap L_2$ with $L_1 \in \mathsf{NP}$ and $\overline{L_2} \in \mathsf{NP}$.
- Let $x \mapsto H_x$ be the deterministic polynomial-time reduction above for $L_1$.
- Let $x \mapsto G_x$ be a standard deterministic polynomial-time many-one reduction from $\overline{L_2} \in \mathsf{NP}$ to `3-Colorability` (replacing any edgeless graph by $K_2$, which is $3$-colorable, preserves the reduction and ensures $E_{G_x} \ne \emptyset$):
  $$x \in L_2 \implies G_x \text{ is not properly } 3\text{-colorable}, \qquad x \notin L_2 \implies G_x \text{ is properly } 3\text{-colorable}.$$

Output $F_x := R(H_x) \sqcup S(G_x)$, which is computable in deterministic polynomial time. By Lemmas 1 and 2 and the disjoint-union observation, $\mathrm{td}(F_x) = \min\bigl(\mathrm{td}(R(H_x)),\, \mathrm{td}(S(G_x))\bigr)$:
- If $x \in L_1$ and $x \in L_2$: $\mathrm{td}(R(H_x)) = 3$ and $\mathrm{td}(S(G_x)) = 2$, so $\mathrm{td}(F_x) = \mathbf{2}$ (YES).
- If $x \in L_1$ and $x \notin L_2$: $\mathrm{td}(R(H_x)) = 3$ and $\mathrm{td}(S(G_x)) = 3$, so $\mathrm{td}(F_x) = 3 \ne 2$ (NO).
- If $x \notin L_1$ and $x \in L_2$: $\mathrm{td}(R(H_x)) = 1$ and $\mathrm{td}(S(G_x)) = 2$, so $\mathrm{td}(F_x) = 1 \ne 2$ (NO).
- If $x \notin L_1$ and $x \notin L_2$: $\mathrm{td}(R(H_x)) = 1$ and $\mathrm{td}(S(G_x)) = 3$, so $\mathrm{td}(F_x) = 1 \ne 2$ (NO).

Thus $x \in L \iff F_x \in \mathrm{Exact}\text{-}(2, \mathbb{N}^+, \mathbb{N}^+)\text{-Partition}$. Therefore `Exact-(2, N+, N+)-Partition` is $\mathsf{DP}$-complete. $\blacksquare$

---

## Verification

`verify.py` (exact `int` + `z3` Boolean/LIA verification; AST-checked zero floats/complex constants and zero true-division ops; run under `.venv/bin/python -B -W error -u`) verifies:
- Lemma 1 on 3-rainbow hypergraphs (4-vertex and 6-vertex $\to \mathrm{td} = 3$) and $K_7^{(4)}$ (not $2$-colorable $\to \mathrm{td} = 1$), plus negative control $K_5^{(4)}$ ($2$-colorable but not $3$-rainbow $\to \mathrm{td} = 2$).
- Lemma 2 on $K_2, K_3, C_5$ ($3$-colorable $\to \mathrm{td} = 3$) and $K_4, W_5$ (not $3$-colorable $\to \mathrm{td} = 2$), plus direct verification of the explicit always-valid $2$-TD coloring $c_2$.
- All $4$ truth-table cells of $R(H) \sqcup S(G)$ confirming $\mathrm{td}(R(H) \sqcup S(G)) = 2 \iff (H \text{ rainbow } 3\text{-col}) \land (G \text{ not } 3\text{-col})$.
