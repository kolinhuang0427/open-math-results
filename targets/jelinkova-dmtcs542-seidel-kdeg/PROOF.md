# Complexity of Seidel Switching to a $k$-Degenerate Graph (`jelinkova-dmtcs542-seidel-kdeg`)

- **Date:** `2026-12-30`
- **Target:** `targets/jelinkova-dmtcs542-seidel-kdeg/`
- **Primary Source:** Eva Jelínková, Ondřej Suchý, Petr Hliněný, and Jan Kratochvíl, *"Parameterized Problems Related to Seidel's Switching"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) **13**(2):19–42 (2011), `doi:10.46298/dmtcs.542`, Section 7 (*Open Problems*, p. 40).
- **Verifier:** [`verify.py`](verify.py) (pure stdlib, zero floats, `AST_ZERO_FLOAT_OK`, `RC=0`).

---

## 1. Exact Scope & Summary of Results

The primary source (*DMTCS* **13**(2), 2011, §7, p. 40) states verbatim:

> **Switching to a $k$-degenerated graph:** *"An $O(n^{k+3})$-time algorithm for this problem follows from the results of Ehrenfeucht et al. [EHHR00a]. If $k$ is a part of the input, no polynomial time algorithm is known. The problem is also not known to be NP-complete. Fixed-parameter tractability would be a good alternative."*

Formally, for a simple undirected graph $G = (V, E)$ and $S \subseteq V$, the **Seidel switch** $G \triangleleft S$ has vertex set $V$ and edge set obtained from $E$ by complementing all pairs between $S$ and $V \setminus S$ (leaving $G[S]$ and $G[V \setminus S]$ unchanged). Note $G \triangleleft S = G \triangleleft (V \setminus S)$. A graph $H$ is **$k$-degenerate** if every nonempty induced subgraph of $H$ contains a vertex of degree at most $k$ (equivalently, $H$ admits a vertex ordering $v_1, \dots, v_n$ where each $v_i$ has at most $k$ neighbors in $\{v_{i+1}, \dots, v_n\}$, or equivalently the $(k+1)$-core of $H$ is empty).

- **Problem (`SWITCH-k-DEGENERATE`):** Given a simple graph $G = (V, E)$ and an integer $k \ge 0$ (part of the input), decide whether there exists $S \subseteq V$ such that $G \triangleleft S$ is $k$-degenerate.

### What Is Settled Here (and What Remains Open)

1. **Classical Complexity — COMPLETELY SETTLED (Theorem 1 & Corollary 1):**
   - **Theorem 1:** `SWITCH-k-DEGENERATE` (with $k$ part of the input) is **$\mathsf{NP}$-complete**, even when restricted to **split graphs** (hence also chordal, perfect, and $2K_2$-free graphs).
   - **Corollary 1:** Assuming the Exponential Time Hypothesis (ETH), `SWITCH-k-DEGENERATE` on $N$-vertex split graphs cannot be solved in $2^{o(k)} \cdot N^{O(1)}$ time or $2^{o(\sqrt{N})}$ time.
2. **Sharp Classical/Parameterized Dichotomy on Split Graphs (Theorem 3):**
   - **Theorem 3:** Parameterized by $k$, `SWITCH-k-DEGENERATE` on **split graphs** admits a linear-time kernel with at most $(2k + 2) + (2k + 1) \cdot 2^{2k + 2}$ vertices (via an exact False-Twin Reduction Lemma, Lemma 3.1) and is solvable in linear $\mathsf{FPT}$ time $2^{O(k^2)} + O((k + 1)n + m)$.
3. **Explicitly Remaining Open:** Full fixed-parameter tractability (`FPT` vs. `W[1]`-hardness) of `SWITCH-k-DEGENERATE` parameterized by $k$ on **general** graphs remains open.

---

## 2. Prior-Art Verification Receipt (`2026-12-30`)

- **Primary source verified verbatim:** *DMTCS* **13**(2):19–42 (2011), pp. 1–24 (`doi:10.46298/dmtcs.542`, §1 p. 20, §2.2 p. 21, §7 p. 40).
- **Citation & database checks:**
  - CrossRef (`doi:10.46298/dmtcs.542`, `is-referenced-by-count: 1`), OpenCitations v2 (`0`), Semantic Scholar (`17/17` citing papers retrieved with `next: None`), and OpenAlex single-work (`W1576667471`, `cited_by_count: 19`, `[2026:4, 2024:1, 2023:1, ...]`).
  - Citing and adjacent papers inspected directly:
    - All three `2026` Semantic Scholar citers: `arXiv:2612.42550` (dynamic Seidel switching on antiregular graphs), `arXiv:2612.27647` (dynamic Seidel switching modular rules), and `arXiv:2612.23172` (quantum circuits) — none address `SWITCH-k-DEGENERATE`.
    - Antony et al., *Switching Classes: Characterization and Computation* (MFCS 2024, `arXiv:2403.04263`): hereditary $H$-free and minor-closed switching classes; does not address $k$-degenerate graphs.
    - Fomin, Golovach, Sagunov, Telle, *Partial complementation of graphs* (SWAT 2018 / *Algorithmica* 2020, `arXiv:1804.10920`): studies **subgraph complementation** $G \oplus S$ (not Seidel switching), obtaining only `XP` time $n^{2^{O(d)}}$ for $d$-degenerate graphs.
    - Crespelle et al. (CSR 2023, `arXiv:2001.06867`): edge-modification survey; Foucaud et al. (`arXiv:1910.01099`): signed/edge-colored homomorphisms; Jelínek, Jelínková, Kratochvíl (IWOCA 2016, `arXiv:1603.00254`): `SWITCH-FEW-EDGES`; Lindzey (`arXiv:1408.4900`): speeding up graph algorithms via switching classes.
    - Gajarský–Král' (*Recovering sparse graphs*, `arXiv:1709.09985v3`): recovers $d$-degenerate graphs up to $f(d, k)$ exceptional vertices; does not decide exact Seidel switching to $k$-degenerate graphs.
  - Local/web checks: `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, read-only `gh search code`, and `search_web` returned `0` prior resolutions.
  - Residual note: OpenAlex `filter=cites:` was rate-limited (`429`); `1` of the `4` OpenAlex `2026` citers in `W1576667471` is not in Semantic Scholar (`17/17`) and remains pending the OpenAlex reset.

---

## 3. Theorem 1: $\mathsf{NP}$-Completeness of `SWITCH-k-DEGENERATE` on Split Graphs

### Theorem 1
*`SWITCH-k-DEGENERATE` (with $k$ given as part of the input) is $\mathsf{NP}$-complete, even when the input graph $G$ is restricted to be a split graph.*

### Proof

**Membership in $\mathsf{NP}$.** Given a candidate switch set $S \subseteq V(G)$, one computes $H = G \triangleleft S$ in $O(|V(G)|^2)$ time and tests whether $H$ is $k$-degenerate in $O(|V(G)| + |E(H)|) = O(|V(G)|^2)$ time via Matula–Beck greedy minimum-degree peeling. Thus `SWITCH-k-DEGENERATE` $\in \mathsf{NP}$.

**Reduction from `3-SAT`.** Let $\varphi$ be a CNF formula over Boolean variables $v_1, \dots, v_n$ ($n \ge 1$) with clauses $C_1, \dots, C_m$, where every clause $C_j$ is a disjunction of $s_j \in \{1, 2, 3\}$ literals of pairwise distinct variables (any 3-SAT instance is reduced to this form in linear time by deleting tautological clauses containing both $v_i$ and $\neg v_i$, deduplicating repeated literals within each clause, and removing duplicate clauses (or treating $\mathcal{F}$ as a multiset of blocks); empty clauses make $\varphi$ trivially unsatisfiable).

Set
$$r := n + 3, \qquad k := r - 1 = n + 2, \qquad q := 2r - 1 = 2n + 5.$$

Construct a split graph $G_\varphi = (X \sqcup W, E)$ as follows:
1. **Clique $X$ of size $2r = 2n + 6$:**
   $$X := \{T_0, T_1, T_2, D_0, D_1, D_2\} \;\cup\; \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\},$$
   where all $\binom{2r}{2}$ pairs inside $X$ are adjacent in $G_\varphi$. Here $T_0, T_1, T_2$ are constant vertices, $D_0, D_1, D_2$ are dummy vertices, and $x_i, \bar{x}_i$ represent the positive and negative literals of variable $v_i$.
2. **Constraint family $\mathcal{F}$ of even-sized subsets of $X$:**
   - Two constant-pinning sets (size $2$, $d = 1$):
     $$T^{(1)} := \{T_0, T_1\}, \qquad T^{(2)} := \{T_0, T_2\}.$$
   - $n$ variable-pair sets (size $4$, $d = 2$): for each $i \in \{1, \dots, n\}$,
     $$T^{\mathrm{var}}_i := \{x_i, \bar{x}_i, T_0, T_1\}.$$
   - $m$ clause sets (size $2s_j \in \{2, 4, 6\}$, $d = s_j \in \{1, 2, 3\}$): for each clause $C_j = (\ell_{j,1} \vee \dots \vee \ell_{j,s_j})$ (with literals identified with their corresponding vertices in $\{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$),
     $$T^{\mathrm{cl}}_j := \{\ell_{j,1}, \dots, \ell_{j,s_j}, T_0, \dots, T_{s_j - 1}\}.$$
   Since each clause has $s_j$ literals of distinct variables and $\{T_0, T_1, T_2\}$ is disjoint from all literal vertices, $|T^{\mathrm{cl}}_j| = 2s_j$. Note also that every $T \in \mathcal{F}$ has $|T| = 2d$ with $1 \le d \le 3 < n + 3 = r$.
3. **Independent set $W$ of constraint blocks:**
   For each $T \in \mathcal{F}$, introduce a fresh set $W_T$ of $q = 2r - 1$ pairwise non-adjacent vertices, and connect every $w \in W_T$ to every vertex of $T$ (and to no other vertices in $X \cup W$). Let $W := \bigsqcup_{T \in \mathcal{F}} W_T$.

Clearly $X$ induces a clique and $W$ induces an independent set, so $G_\varphi$ is a **split graph** with
$$|V(G_\varphi)| \;=\; 2r + (2r - 1)(2 + n + m) \;=\; O\big(n(n + m)\big),$$
constructible in polynomial time.

#### Claim 1.1 (Balanced-Split Obstruction Lemma)
*Let $S \subseteq V(G_\varphi)$ be any subset such that $H := G_\varphi \triangleleft S$ is $k$-degenerate ($k = r - 1$), and set $S_X := S \cap X$ and $\bar{S}_X := X \setminus S$. Then:*
1. $|S_X| = |\bar{S}_X| = r$.
2. *For every $T \in \mathcal{F}$ with $|T| = 2d$, we have $|T \cap S_X| \neq d$.*

*Proof of Claim 1.1.*
1. Since $X$ is a clique in $G_\varphi$, the induced subgraph $H[X]$ is the disjoint union $K_{|S_X|} \sqcup K_{|\bar{S}_X|}$. Because $H$ is $(r - 1)$-degenerate, $H$ contains no $K_{r + 1}$, so $|S_X| \le r$ and $|\bar{S}_X| \le r$. Since $|S_X| + |\bar{S}_X| = |X| = 2r$, both equal $r$.
2. Suppose for contradiction that $|T \cap S_X| = d$ for some $T \in \mathcal{F}$ of size $2d$. Then $|T \cap \bar{S}_X| = 2d - d = d$, $|S_X \setminus T| = r - d$, and $|\bar{S}_X \setminus T| = r - d$. Partition $W_T$ into $W_T^+ := W_T \cap S$ and $W_T^- := W_T \setminus S$. Since $|W_T^+| + |W_T^-| = 2r - 1$, at least one of $W_T^-$ and $W_T^+$ has size at least $r$.
   - **Case A ($|W_T^-| \ge r$):** Set $L := (S_X \setminus T) \cup (T \cap \bar{S}_X) \subseteq X$ and $R := W_T^- \subseteq W_T$. Since $S_X$ and $\bar{S}_X$ are disjoint, $|L| = (r - d) + d = r$, while $|R| \ge r$ and $L \cap R = \emptyset$. For every $w \in R$ (so $w \notin S$ and $N_{G_\varphi}(w) = T$):
     - for every $a \in S_X \setminus T$: $a \in S$, $w \notin S$, and $aw \notin E(G_\varphi)$, so $aw \in E(H)$;
     - for every $b \in T \cap \bar{S}_X$: $b \notin S$, $w \notin S$, and $bw \in E(G_\varphi)$, so $bw \in E(H)$.
     Hence $H[L \cup R]$ contains the complete bipartite graph $K_{r, |R|} \supseteq K_{r, r}$, so every vertex of $H[L \cup R]$ has degree at least $r = k + 1$, contradicting that $H$ is $k$-degenerate.
   - **Case B ($|W_T^+| \ge r$):** Symmetrically, set $L' := (\bar{S}_X \setminus T) \cup (T \cap S_X) \subseteq X$ and $R' := W_T^+ \subseteq W_T$. Then $|L'| = (r - d) + d = r$, $|R'| \ge r$, and $L' \cap R' = \emptyset$. For every $w \in R'$ ($w \in S$, $N_{G_\varphi}(w) = T$):
     - for every $a' \in \bar{S}_X \setminus T$: $a' \notin S$, $w \in S$, and $a'w \notin E(G_\varphi)$, so $a'w \in E(H)$;
     - for every $b' \in T \cap S_X$: $b' \in S$, $w \in S$, and $b'w \in E(G_\varphi)$, so $b'w \in E(H)$.
     Again $H[L' \cup R']$ contains $K_{r, r}$ and has minimum degree $\ge r = k + 1$, contradiction. $\square$

#### Correctness of the Reduction

**($\Rightarrow$) Suppose $\varphi$ is satisfied by a truth assignment $\alpha : \{v_1, \dots, v_n\} \to \{\mathrm{True}, \mathrm{False}\}$.**
Define
$$S := \{T_0, T_1, T_2\} \;\cup\; \{x_i : \alpha(v_i) = \mathrm{True}\} \;\cup\; \{\bar{x}_i : \alpha(v_i) = \mathrm{False}\} \;\subseteq\; X,$$
and set $H := G_\varphi \triangleleft S$. Then $|S| = 3 + n = r$ and $S \cap W = \emptyset$.
- Since $W \subseteq V(G_\varphi) \setminus S$ is an independent set in $G_\varphi$, it remains an independent set in $H$. For each $T \in \mathcal{F}$ of size $2d$ and every $w \in W_T$, we have $N_H(w) = (T \setminus S) \cup (S \setminus T)$, so
  $$d_H(w) \;=\; (2d - |T \cap S|) + (r - |T \cap S|) \;=\; r + 2d - 2|T \cap S|.$$
  Check all three block types:
  - For $T \in \{T^{(1)}, T^{(2)}\}$ ($d = 1$): $T \subseteq S$, so $|T \cap S| = 2$ and $d_H(w) = r + 2 - 4 = r - 2 < k$.
  - For $T = T^{\mathrm{var}}_i$ ($d = 2$): $T_0, T_1 \in S$ and exactly one of $x_i, \bar{x}_i$ is in $S$, so $|T \cap S| = 3$ and $d_H(w) = r + 4 - 6 = r - 2 < k$.
  - For $T = T^{\mathrm{cl}}_j$ ($d = s_j \in \{1, 2, 3\}$): $T_0, \dots, T_{s_j - 1} \in S$ and at least one literal of $C_j$ is true under $\alpha$ (hence in $S$), so $|T \cap S| \ge s_j + 1 = d + 1$, giving
    $$d_H(w) \;\le\; r + 2d - 2(d + 1) \;=\; r - 2 \;<\; k.$$
  Thus every $w \in W$ has degree at most $k$ in $H$, so all of $W$ peels immediately.
- After deleting $W$, the remaining graph is $H[X] = K_{|S|} \sqcup K_{|X \setminus S|} = K_r \sqcup K_r$, in which every vertex has degree $r - 1 = k$, so $H[X]$ peels completely.
Hence $H = G_\varphi \triangleleft S$ is $k$-degenerate.

**($\Leftarrow$) Suppose $H := G_\varphi \triangleleft S$ is $k$-degenerate for some $S \subseteq V(G_\varphi)$.**
By Claim 1.1(1), $|S_X| = |\bar{S}_X| = r$. Replacing $S$ by $V(G_\varphi) \setminus S$ if necessary (which leaves $H$ unchanged), assume without loss of generality that **$T_0 \in S_X$**.
- Applying Claim 1.1(2) to $T^{(1)} = \{T_0, T_1\}$ ($d = 1$) gives $|T^{(1)} \cap S_X| \neq 1$; since $T_0 \in S_X$, we must have $T_1 \in S_X$. Similarly $T^{(2)} = \{T_0, T_2\}$ forces $T_2 \in S_X$. Hence $\{T_0, T_1, T_2\} \subseteq S_X$.
- For each $i \in \{1, \dots, n\}$, applying Claim 1.1(2) to $T^{\mathrm{var}}_i = \{x_i, \bar{x}_i, T_0, T_1\}$ ($d = 2$) gives $2 + |\{x_i, \bar{x}_i\} \cap S_X| = |T^{\mathrm{var}}_i \cap S_X| \neq 2$, so $|\{x_i, \bar{x}_i\} \cap S_X| \ge 1$.
- Because $\{T_0, T_1, T_2\}$ and $\{x_1, \bar{x}_1\}, \dots, \{x_n, \bar{x}_n\}$ are pairwise disjoint subsets of $X$,
  $$r \;=\; |S_X| \;\ge\; |\{T_0, T_1, T_2\} \cap S_X| + \sum_{i=1}^n |\{x_i, \bar{x}_i\} \cap S_X| \;\ge\; 3 + n \;=\; r.$$
  Therefore equality holds in every term: for every $i \in \{1, \dots, n\}$, $|\{x_i, \bar{x}_i\} \cap S_X| = 1$ (and $D_0, D_1, D_2 \notin S_X$). Define the Boolean truth assignment $\alpha(v_i) := \mathrm{True}$ iff $x_i \in S_X$; then for every literal $\ell$, $\alpha(\ell) = \mathrm{True}$ iff $\ell \in S_X$.
- Finally, for each clause $C_j = (\ell_{j,1} \vee \dots \vee \ell_{j,s_j})$, applying Claim 1.1(2) to $T^{\mathrm{cl}}_j$ ($d = s_j$) yields
  $$s_j + |\{\ell_{j,1}, \dots, \ell_{j,s_j}\} \cap S_X| \;=\; |T^{\mathrm{cl}}_j \cap S_X| \;\neq\; s_j,$$
  so $|\{\ell_{j,1}, \dots, \ell_{j,s_j}\} \cap S_X| \ge 1$, meaning $\alpha$ satisfies $C_j$.

Hence $\varphi$ is satisfiable. This completes the proof of Theorem 1. $\blacksquare$

### Corollary 1 (ETH Lower Bound)
*Assuming the Exponential Time Hypothesis (ETH), `SWITCH-k-DEGENERATE` on $N$-vertex split graphs admits no $2^{o(k)} \cdot N^{O(1)}$-time algorithm and no $2^{o(\sqrt{N})}$-time algorithm.*

*Proof.* By the Sparsification Lemma of Impagliazzo–Paturi–Zane (2001), ETH implies that 3-SAT on $n$ variables and $m = O(n)$ clauses requires $2^{\Omega(n)}$ time. Under Theorem 1, such an instance maps in polynomial time to a split graph $G_\varphi$ with $N = O(n(n + m)) = O(n^2)$ vertices and $k = n + 2 = \Theta(\sqrt{N})$. Any $2^{o(k)} \cdot N^{O(1)}$-time or $2^{o(\sqrt{N})}$-time algorithm would solve sparse 3-SAT in $2^{o(n)}$ time, refuting ETH. $\blacksquare$

---

## 4. Theorem 3: False-Twin Kernelization and Linear-Time $\mathsf{FPT}$ on Split Graphs

In sharp contrast to Theorem 1 ($\mathsf{NP}$-completeness on split graphs when $k$ is part of the input), `SWITCH-k-DEGENERATE` is linear-time fixed-parameter tractable on split graphs parameterized by $k$.

### Lemma 3.1 (False-Twin Reduction Lemma)
*Let $G = (V, E)$ be a graph, $k \ge 0$, and let $W_T \subseteq V$ be an independent set of pairwise false twins (i.e., $N_G(w) = T$ for all $w \in W_T$, with $T \cap W_T = \emptyset$). If $|W_T| \ge 2k + 2$ and $w^* \in W_T$, then $(G, k)$ is a YES-instance of `SWITCH-k-DEGENERATE` if and only if $(G - w^*, k)$ is.*

*Proof.* ($\Rightarrow$) Induced subgraphs of $k$-degenerate graphs are $k$-degenerate, so if $G \triangleleft S$ is $k$-degenerate, then $(G - w^*) \triangleleft (S \setminus \{w^*\}) = (G \triangleleft S) - w^*$ is $k$-degenerate.

($\Leftarrow$) Suppose $H_1 := (G - w^*) \triangleleft S_1$ is $k$-degenerate for some $S_1 \subseteq V \setminus \{w^*\}$, and set $W_T' := W_T \setminus \{w^*\}$ (so $|W_T'| \ge 2k + 1$). Because $W_T'$ is an independent set in $G - w^*$, $H_1[W_T'] = K_{|W_T' \cap S_1|,\, |W_T' \setminus S_1|}$. Since $H_1$ is $k$-degenerate, it contains no $K_{k + 1, k + 1}$, so $\min(|W_T' \cap S_1|, |W_T' \setminus S_1|) \le k$, and hence the larger side has size at least $(2k + 1) - k = k + 1$. Replacing $S_1$ by $(V \setminus \{w^*\}) \setminus S_1$ if necessary (leaving $H_1$ unchanged), assume $|Z| \ge k + 1$ where $Z := W_T' \setminus S_1$.

Set $S := S_1 \subseteq V$ (so $w^* \notin S$) and $H := G \triangleleft S$. Then $H - w^* = H_1$. Because $w^*$ and every $u \in Z$ lie outside $S$ and have the exact same neighborhood $T$ in $G$ (with $w^* u \notin E(G)$), we have $N_H(w^*) = N_{H_1}(u)$ for every $u \in Z$ (and $w^*$ has no edges to $Z$ in $H$). Let $v_1, \dots, v_{n-1}$ be a $k$-degeneracy ordering of $H_1$, and let $u^* \in Z$ be the vertex of $Z$ appearing earliest in this ordering. No neighbor $y \in N_{H_1}(u^*)$ can precede $u^*$ in the ordering: otherwise $y$ would be adjacent in $H_1$ to all $|Z| \ge k + 1$ vertices of $Z$, all of which follow $y$, contradicting that $v_1, \dots, v_{n-1}$ is a $k$-degeneracy ordering. Hence every neighbor of $u^*$ in $H_1$ follows $u^*$, so
$$d_H(w^*) \;=\; |N_H(w^*)| \;=\; |N_{H_1}(u^*)| \;\le\; k.$$
Prepending $w^*$ to $v_1, \dots, v_{n-1}$ gives a $k$-degeneracy ordering of $H$. $\square$

### Theorem 3 (Split-Graph Kernelization & Linear-Time $\mathsf{FPT}$)
*Parameterized by $k$, `SWITCH-k-DEGENERATE` restricted to $n$-vertex, $m$-edge split graphs admits a kernel with at most $(2k + 2) + (2k + 1) \cdot 2^{2k + 2}$ vertices (computable in $O((k + 1)n + m)$ time) and is decidable in time $2^{O(k^2)} + O((k + 1)n + m)$.*

*Proof.* Compute a split partition $V(G) = X \sqcup W$ ($X$ clique, $W$ independent set) in $O(n + m)$ time via Hammer–Simeone (1981). If $|X| > 2k + 2$, return `NO`, since for any $S \subseteq V$, $(G \triangleleft S)[X] = K_{|S \cap X|} \sqcup K_{|X \setminus S|}$ contains a clique of size $\lceil |X|/2 \rceil \ge k + 2$.

Otherwise $|X| \le 2k + 2$. Partition $W$ into false-twin classes $W_T := \{w \in W : N_G(w) = T\}$ ($T \subseteq X$) in $O((k + 1)n + m)$ time (e.g., via a binary trie of depth $|X|$). Repeatedly applying Lemma 3.1 until every class has size $|W_T| \le 2k + 1$ yields an equivalent split graph $G_{\mathrm{ker}} = (X \sqcup W_{\mathrm{ker}}, E_{\mathrm{ker}})$ with at most $(2k + 2) + (2k + 1) \cdot 2^{2k + 2}$ vertices.

To solve $G_{\mathrm{ker}}$, observe that in any $k$-degenerate switch $G_{\mathrm{ker}} \triangleleft S$, we must have $\max(|S \cap X|, |X \setminus S|) \le k + 1$ and $\min(|S \cap W_{\mathrm{ker}}|, |W_{\mathrm{ker}} \setminus S|) \le k$. By $S \leftrightarrow V(G_{\mathrm{ker}}) \setminus S$ symmetry, we may assume $|S \cap W_{\mathrm{ker}}| \le k$. Moreover, because each class $W_T$ consists of false twins, $G_{\mathrm{ker}} \triangleleft S$ up to isomorphism depends only on $S_X := S \cap X$ and the count tuple $(c_T)_{T \subseteq X}$ with $c_T := |S \cap W_T| \in \{0, \dots, \min(k, |W_T|)\}$ and $\sum_T c_T \le k$. There are at most $2^{2k+2}$ choices for $S_X$ and at most $\sum_{j=0}^k \binom{2^{2k+2} + j - 1}{j} = \binom{2^{2k+2} + k}{k} \le (2^{2k+2} + k)^k = 2^{2k^2 + O(k)}$ choices for $(c_T)$. Testing $k$-degeneracy of each candidate takes $O(|V(G_{\mathrm{ker}})|^2) = O(k^2 \cdot 2^{4k})$ time, yielding total running time $2^{O(k^2)} + O((k + 1)n + m)$. $\blacksquare$

---

## 5. Independent Exact Verification Summary

Executed `.venv/bin/python -B -W error -u targets/jelinkova-dmtcs542-seidel-kdeg/verify.py` (`RC=0`):
- **AST Zero-Float Check:** `AST_ZERO_FLOAT_OK` (zero float literals, zero `/` true-division ops, zero `float` references).
- **Theorem 1:** Verified split-graph structure, explicit YES switches ($d_H(w) \le r - 2 < k$ for all $w \in W$, exact Matula–Beck peeling verified), exhaustive check of all $\binom{2r}{r}$ balanced clique partitions $S_X$ and explicit $K_{r, r}$ obstructions in both Case A and Case B on 10 SAT/UNSAT CNF formulas, plus full $2^9$ exhaustive switch enumeration on a scaled core-lemma instance.
- **Theorem 3:** 100% agreement with exact brute force on 150 random/adversarial split graphs (`85 YES / 65 NO`), plus direct verification of the False-Twin Kernelization shrinking inflated twin classes ($2k + 5 \to 2k + 1$) back to exact kernel size.
- *(Note: `verify.py` also includes auxiliary self-checks for companion structural/algorithmic drafts archived in `notes/`.)*
