# Proof: `List nK_2-Coloring Deletion` Parameterized Only by Deletion-Set Size Is $\mathsf{W}[1]$-Hard

## 1. Problem Definition and Main Theorem

Following Chitnis, Egri, and Marx (`arXiv:1308.1068`, `conclusions.tex` L7), an instance of **`Matching-DLHom`** (i.e., `DL-Hom(nK_2)` parameterized solely by the deletion-set size $K$) consists of:
- a simple undirected graph $G = (V, E)$,
- a matching $H = n K_2$ on vertex set $V(H) = \{a_c, b_c : c \in \mathcal{C}\}$ with edge set $E(H) = \{a_c b_c : c \in \mathcal{C}\}$ (where $|\mathcal{C}| = n$),
- a list assignment $L : V \to 2^{V(H)}$, and
- a nonnegative integer parameter $K$ (with $n$ unbounded and **not** part of the parameter).

It asks whether there exists a vertex subset $S \subseteq V$ of size $|S| \le K$ such that $G - S$ admits a list homomorphism $\phi : V \setminus S \to V(H)$ to $H$ (i.e., $\phi(v) \in L(v)$ for all $v \in V \setminus S$, and $\phi(u)\phi(v) \in E(H)$ for all $uv \in E(G - S)$).

*(Note: `Matching-DLHom` trivially lies in $\mathsf{XP}$ in time $O(|V|^K \cdot (|V| + |E|) n)$, since for each candidate $S$ of size $\le K$, every connected component $C$ of $G - S$ maps to $n K_2$ iff $C$ is bipartite with bipartition $(X, Y)$ and there exists $c \in \mathcal{C}$ with either ($a_c \in \bigcap_{v \in X} L(v)$ and $b_c \in \bigcap_{v \in Y} L(v)$) or ($b_c \in \bigcap_{v \in X} L(v)$ and $a_c \in \bigcap_{v \in Y} L(v)$).)*

**Theorem 1.** *`Matching-DLHom` parameterized solely by the deletion-set size $K$ is **$\mathsf{W}[1]$-hard**, even when restricted to simple, connected, **bipartite** graphs $G$ (and list assignments respecting the bipartition, $L(A) \subseteq \{a_c : c \in \mathcal{C}\}$ and $L(B) \subseteq \{b_c : c \in \mathcal{C}\}$). Consequently:*
1. *`Matching-DLHom` is **not** fixed-parameter tractable ($\mathsf{FPT}$) unless $\mathsf{FPT} = \mathsf{W}[1]$, answering Open Problem 3 of Chitnis, Egri, and Marx (`arXiv:1308.1068`, `conclusions.tex` L7) in the negative.*
2. *Assuming the Exponential Time Hypothesis ($\mathsf{ETH}$), `Matching-DLHom` admits no algorithm running in time $f(K) \cdot (|V(G)| + n)^{o(\sqrt{K})}$ for any computable function $f$.*

*(Scope note: This settles Open Problem 3 of `1308.1068` (`L7`). It does not address Open Problems 1 [fixed $H$, resolved by Kim–Kratsch–Pilipczuk–Wahlström, STOC 2022], 2 [digraphs], or 4 [bi-arc graphs with loops]. We do not claim $\mathsf{W}[1]$-membership or an $o(K)$ `ETH` exponent.)*

---

## 2. Parameterized Reduction from `Multicolored Clique`

Recall the standard $\mathsf{W}[1]$-complete problem **`Multicolored Clique`** (Fellows–Hermelin–Rosamond–Vialette 2009; Cygan et al. 2015, Thm. 13.25 & Thm. 14.21): given a positive integer $k \ge 2$, a simple $k$-partite graph $G_0 = (V_1 \sqcup \dots \sqcup V_k, E_0)$ with $|V_r| = N \ge 1$ for every $r \in [k]$ (identifying each $V_r$ with $\{1, \dots, N\}$, writing $(r, v)$ for vertex $v \in V_r$), decide whether there exist $v_1, \dots, v_k \in [N]$ such that $(r, v_r)(s, v_s) \in E_0$ for all $1 \le r < s \le k$. Under $\mathsf{ETH}$, `Multicolored Clique` cannot be solved in $f(k) \cdot N^{o(k)}$ time for any computable function $f$.

For each pair $1 \le r < s \le k$, write $E_{r, s} := \{(x, y) \in [N] \times [N] : (r, x)(s, y) \in E_0\}$ (if some $E_{r, s} = \emptyset$, output a trivial constant-size NO-instance).

Given $(G_0, k)$, define the parameter and color set:
$$K := 4 \binom{k}{2} = 2k(k - 1),$$
$$\mathcal{C} \;:=\; \bigsqcup_{r=1}^k \mathcal{C}_r \;\sqcup\; \bigsqcup_{1 \le r < s \le k} \mathcal{C}_{r, s},$$
where:
- $\mathcal{C}_r := \{(\mathrm{v}, r, v) : v \in [N]\}$ for each $r \in [k]$ (so $|\mathcal{C}_r| = N$), and
- $\mathcal{C}_{r, s} := \{(\mathrm{e}, r, s, x, y) : (x, y) \in E_{r, s}\}$ for each $1 \le r < s \le k$ (so $|\mathcal{C}_{r, s}| = |E_{r, s}|$).

Thus $n := |\mathcal{C}| = kN + |E_0|$, and the sets $\mathcal{C}_r$ and $\mathcal{C}_{r, s}$ are pairwise disjoint. Let $H := n K_2$ have vertices $\{a_c, b_c : c \in \mathcal{C}\}$ and edges $\{a_c b_c : c \in \mathcal{C}\}$.

We construct a simple **bipartite** graph $G = (A \sqcup B, E)$ with list assignments satisfying $L(u) = \{a_c : c \in I(u)\}$ for all $u \in A$ and $L(z) = \{b_c : c \in I(z)\}$ for all $z \in B$, where $I(x) \subseteq \mathcal{C}$ is specified below:

1. **Vertex-Choice Bicliques ($r \in [k]$):** Create a complete bipartite graph $U_r \cong K_{K+1, K+1}$ with bipartition $(U_r^A, U_r^B)$, $|U_r^A| = |U_r^B| = K + 1$, placing $U_r^A \subseteq A$ and $U_r^B \subseteq B$. For every $x \in U_r^A \cup U_r^B$, set
   $$I(x) := \mathcal{C}_r.$$

2. **Edge-Choice Bicliques ($1 \le r < s \le k$):** Create a complete bipartite graph $P_{r, s} \cong K_{K+1, K+1}$ with bipartition $(P_{r, s}^A, P_{r, s}^B)$, $|P_{r, s}^A| = |P_{r, s}^B| = K + 1$, placing $P_{r, s}^A \subseteq A$ and $P_{r, s}^B \subseteq B$. For every $x \in P_{r, s}^A \cup P_{r, s}^B$, set
   $$I(x) := \mathcal{C}_{r, s}.$$

3. **Pairwise Synchronization Paths ($1 \le r < s \le k$ and each endpoint index $t \in \{r, s\}$):** For each pair $(r, s)$ and each $t \in \{r, s\}$, let $\mathrm{proj}_t(x, y) := x$ if $t = r$ and $\mathrm{proj}_t(x, y) := y$ if $t = s$. We add **two** pairwise internally vertex-disjoint bipartite paths between $U_t^A$ and $P_{r, s}^A$, called the **forward path** $Q_{r, s}^{(t)}$ and the **reverse path** $\widetilde{Q}_{r, s}^{(t)}$:
   - **$Q_{r, s}^{(t)}$** has $2N + 1$ fresh internal vertices $(z_1, w_1, z_2, w_2, \dots, w_N, z_{N+1})$, with $w_1, \dots, w_N \in A$ and $z_1, \dots, z_{N+1} \in B$. Add edges:
     - $u z_1$ for every $u \in U_t^A$;
     - $z_b w_b$ and $w_b z_{b+1}$ for every $b \in \{1, \dots, N\}$;
     - $z_{N+1} p$ for every $p \in P_{r, s}^A$.
     Set $I(w_0) := \mathcal{C}_t$ and $I(w_{N+1}) := \mathcal{C}_{r, s}$ (notational endpoints), and set:
     $$I(w_b) \;:=\; \{(\mathrm{v}, t, v) \in \mathcal{C}_t : v > b\} \;\cup\; \{(\mathrm{e}, r, s, x, y) \in \mathcal{C}_{r, s} : \mathrm{proj}_t(x, y) < b\} \qquad (1 \le b \le N),$$
     $$I(z_b) \;:=\; I(w_{b-1}) \cup I(w_b) \qquad (1 \le b \le N + 1).$$
   - **$\widetilde{Q}_{r, s}^{(t)}$** has $2N + 1$ fresh internal vertices $(\tilde{z}_1, \tilde{w}_1, \tilde{z}_2, \tilde{w}_2, \dots, \tilde{w}_N, \tilde{z}_{N+1})$, with $\tilde{w}_1, \dots, \tilde{w}_N \in A$ and $\tilde{z}_1, \dots, \tilde{z}_{N+1} \in B$, wired in the **reverse** orientation from $P_{r, s}^A$ to $U_t^A$:
     - $p \tilde{z}_1$ for every $p \in P_{r, s}^A$;
     - $\tilde{z}_b \tilde{w}_b$ and $\tilde{w}_b \tilde{z}_{b+1}$ for every $b \in \{1, \dots, N\}$;
     - $\tilde{z}_{N+1} u$ for every $u \in U_t^A$.
     Set $I(\tilde{w}_0) := \mathcal{C}_{r, s}$ and $I(\tilde{w}_{N+1}) := \mathcal{C}_t$ (notational endpoints), and set:
     $$I(\tilde{w}_b) \;:=\; \{(\mathrm{e}, r, s, x, y) \in \mathcal{C}_{r, s} : \mathrm{proj}_t(x, y) > b\} \;\cup\; \{(\mathrm{v}, t, v) \in \mathcal{C}_t : v < b\} \qquad (1 \le b \le N),$$
     $$I(\tilde{z}_b) \;:=\; I(\tilde{w}_{b-1}) \cup I(\tilde{w}_b) \qquad (1 \le b \le N + 1).$$

*(Boundary sanity check: for $b = 1$, $I(w_1) = \{(\mathrm{v}, t, v) : v > 1\}$ and $I(\tilde{w}_1) = \{(\mathrm{e}, r, s, x, y) : \mathrm{proj}_t(x, y) > 1\}$; for $b = N$, $I(w_N) = \{(\mathrm{e}, r, s, x, y) : \mathrm{proj}_t(x, y) < N\}$ and $I(\tilde{w}_N) = \{(\mathrm{v}, t, v) : v < N\}$; for $z_1, z_{N+1}$ we have $\mathcal{C}_t \subseteq I(z_1)$ and $\mathcal{C}_{r, s} \subseteq I(z_{N+1})$, and for $\tilde{z}_1, \tilde{z}_{N+1}$ we have $\mathcal{C}_{r, s} \subseteq I(\tilde{z}_1)$ and $\mathcal{C}_t \subseteq I(\tilde{z}_{N+1})$.)*

**Size and Bipartiteness.** Every edge joins a vertex of $A$ to a vertex of $B$, so $G$ is simple and bipartite. For $k \ge 2$, every biclique $U_r$ is joined via $Q_{r, s}^{(r)}$ (or $Q_{s, r}^{(r)}$) to every $P_{r, s}$ incident to $r$, so $G$ is connected. The exact vertex count is
$$|V(G)| = 2(K + 1)\Bigl(k + \binom{k}{2}\Bigr) + 4\binom{k}{2}(2N + 1) = O(k^4 + k^2 N),$$
with $n = kN + |E_0|$ and total encoding size $\mathrm{poly}(N, |E_0|, k)$. The reduction runs in polynomial time, and $K = 4\binom{k}{2} = O(k^2)$ depends solely on $k$.

---

## 3. Exact Equivalence Proof

**Lemma 1 (Component Characterization).** *Let $S \subseteq V(G)$ and let $C$ be a connected component of $G - S$. Then $G[C]$ admits a list homomorphism to $H = n K_2$ respecting $L$ if and only if $\bigcap_{x \in C} I(x) \ne \emptyset$.*

*Proof.* Because $G$ is bipartite with bipartition $(A, B)$, $L(x) = \{a_c : c \in I(x)\}$ for $x \in A$, and $L(x) = \{b_c : c \in I(x)\}$ for $x \in B$, and $H = n K_2$ has edges solely of the form $a_c b_c$ ($c \in \mathcal{C}$), any list homomorphism $\phi : C \to V(H)$ must preserve the index $c \in \mathcal{C}$ across every edge of $G[C]$. Since $C$ is connected, there exists a single $c \in \mathcal{C}$ such that $\phi(x) = a_c$ for all $x \in C \cap A$ and $\phi(x) = b_c$ for all $x \in C \cap B$, which respects $L$ iff $c \in \bigcap_{x \in C} I(x)$. $\square$

**Lemma 2 (Soundness).** *If $(G, H, L, K)$ is a YES-instance of `Matching-DLHom`, then $G_0$ contains a $k$-multicolored clique.*

*Proof.* Let $S \subseteq V(G)$ with $|S| \le K$ and let $\phi : V(G) \setminus S \to V(H)$ be a valid list homomorphism.

1. **Exact cut structure.** Consider any of the $K = 4\binom{k}{2}$ synchronization paths $\Pi \in \{Q_{r, s}^{(t)}, \widetilde{Q}_{r, s}^{(t)}\}$ joining $U_t^A$ to $P_{r, s}^A$, and let $I_{\mathrm{int}}(\Pi)$ denote its set of $2N + 1$ internal vertices. Since $|U_t^A| = |P_{r, s}^A| = K + 1 > |S|$, there exist surviving vertices $u \in U_t^A \setminus S$ and $p \in P_{r, s}^A \setminus S$. If $S \cap I_{\mathrm{int}}(\Pi) = \emptyset$, then $u$ and $p$ lie in the same connected component of $G - S$, so by Lemma 1 there is a color $c \in I(u) \cap I(p) = \mathcal{C}_t \cap \mathcal{C}_{r, s} = \emptyset$, a contradiction. Thus $|S \cap I_{\mathrm{int}}(\Pi)| \ge 1$ for every path $\Pi$. Because the $K$ sets $I_{\mathrm{int}}(\Pi)$ are pairwise disjoint and $|S| \le K$, we must have:
   - $|S \cap I_{\mathrm{int}}(\Pi)| = 1$ for every path $\Pi$, and
   - $S \cap (U_r^A \cup U_r^B) = \emptyset$ for all $r \in [k]$ and $S \cap (P_{r, s}^A \cup P_{r, s}^B) = \emptyset$ for all $1 \le r < s \le k$.

2. **Unique vertex and edge colors.** Because each biclique $U_r \cong K_{K+1, K+1}$ and $P_{r, s} \cong K_{K+1, K+1}$ is connected and disjoint from $S$, Lemma 1 assigns to each $U_r$ a unique color $(\mathrm{v}, r, v_r) \in \mathcal{C}_r$ ($v_r \in [N]$) and to each $P_{r, s}$ a unique color $(\mathrm{e}, r, s, x_{r, s}, y_{r, s}) \in \mathcal{C}_{r, s}$ ($(x_{r, s}, y_{r, s}) \in E_{r, s}$).

3. **Forward inequality $\mathrm{proj}_t(x_{r, s}, y_{r, s}) \le v_t$.** Fix $1 \le r < s \le k$ and $t \in \{r, s\}$, and let $\xi := \mathrm{proj}_t(x_{r, s}, y_{r, s}) \in [N]$. Let $q$ be the unique vertex in $S \cap I_{\mathrm{int}}(Q_{r, s}^{(t)})$.
   - *Case $q = w_b$ ($1 \le b \le N$):* The prefix $\{z_1, w_1, \dots, w_{b-1}, z_b\}$ remains connected to $U_t^A$ in $G - S$, so $(\mathrm{v}, t, v_t) \in I(w_{b-1})$ (if $b \ge 2$, giving $v_t > b - 1$, i.e., $v_t \ge b$; if $b = 1$, $v_t \ge 1 = b$ holds trivially). The suffix $\{z_{b+1}, w_{b+1}, \dots, w_N, z_{N+1}\}$ remains connected to $P_{r, s}^A$ in $G - S$, so $(\mathrm{e}, r, s, x_{r, s}, y_{r, s}) \in I(w_{b+1})$ (if $b \le N - 1$, giving $\xi < b + 1$, i.e., $\xi \le b$; if $b = N$, $\xi \le N = b$ holds trivially). Hence $\xi \le b \le v_t$.
   - *Case $q = z_b$ ($1 \le b \le N + 1$):*
     - If $b = 1$, then $w_1$ remains connected to $P_{r, s}^A$, forcing $\xi < 1$, contradicting $\xi \in [N]$.
     - If $b = N + 1$, then $w_N$ remains connected to $U_t^A$, forcing $v_t > N$, contradicting $v_t \in [N]$.
     - If $2 \le b \le N$, then $w_{b-1}$ remains connected to $U_t^A$ (forcing $v_t > b - 1$, i.e., $v_t \ge b$) and $w_b$ remains connected to $P_{r, s}^A$ (forcing $\xi < b$, i.e., $\xi \le b - 1$). Hence $\xi \le b - 1 < b \le v_t$.

   In all cases, $\mathrm{proj}_t(x_{r, s}, y_{r, s}) \le v_t$.

4. **Reverse inequality $v_t \le \mathrm{proj}_t(x_{r, s}, y_{r, s})$.** Symmetrically, let $\tilde{q}$ be the unique vertex in $S \cap I_{\mathrm{int}}(\widetilde{Q}_{r, s}^{(t)})$ (where $\widetilde{Q}_{r, s}^{(t)}$ runs from $P_{r, s}^A$ at $\tilde{z}_1$ to $U_t^A$ at $\tilde{z}_{N+1}$).
   - *Case $\tilde{q} = \tilde{w}_b$ ($1 \le b \le N$):* The prefix $\{\tilde{z}_1, \tilde{w}_1, \dots, \tilde{w}_{b-1}, \tilde{z}_b\}$ remains connected to $P_{r, s}^A$ in $G - S$, so $(\mathrm{e}, r, s, x_{r, s}, y_{r, s}) \in I(\tilde{w}_{b-1})$ (if $b \ge 2$, giving $\xi > b - 1$, i.e., $\xi \ge b$; if $b = 1$, $\xi \ge 1 = b$ trivially). The suffix $\{\tilde{z}_{b+1}, \tilde{w}_{b+1}, \dots, \tilde{w}_N, \tilde{z}_{N+1}\}$ remains connected to $U_t^A$ in $G - S$, so $(\mathrm{v}, t, v_t) \in I(\tilde{w}_{b+1})$ (if $b \le N - 1$, giving $v_t < b + 1$, i.e., $v_t \le b$; if $b = N$, $v_t \le N = b$ trivially). Hence $v_t \le b \le \xi$.
   - *Case $\tilde{q} = \tilde{z}_b$ ($1 \le b \le N + 1$):*
     - If $b = 1$, then $\tilde{w}_1$ remains connected to $U_t^A$, forcing $v_t < 1$, contradicting $v_t \in [N]$.
     - If $b = N + 1$, then $\tilde{w}_N$ remains connected to $P_{r, s}^A$, forcing $\xi > N$, contradicting $\xi \in [N]$.
     - If $2 \le b \le N$, then $\tilde{w}_{b-1}$ remains connected to $P_{r, s}^A$ (forcing $\xi \ge b$) and $\tilde{w}_b$ remains connected to $U_t^A$ (forcing $v_t \le b - 1$). Hence $v_t \le b - 1 < b \le \xi$.

   In all cases, $v_t \le \mathrm{proj}_t(x_{r, s}, y_{r, s})$.

5. **Conclusion:** Combining (3) and (4), $\mathrm{proj}_t(x_{r, s}, y_{r, s}) = v_t$ for both $t = r$ and $t = s$, i.e., $(x_{r, s}, y_{r, s}) = (v_r, v_s) \in E_{r, s}$ for all $1 \le r < s \le k$. Thus $\{(1, v_1), \dots, (k, v_k)\}$ is a $k$-multicolored clique in $G_0$. $\square$

**Lemma 3 (Completeness).** *If $G_0$ contains a $k$-multicolored clique $\{(1, v_1^*), \dots, (k, v_k^*)\}$, then $(G, H, L, K)$ is a YES-instance of `Matching-DLHom`.*

*Proof.* Define $S$ of size exactly $K = 4\binom{k}{2}$ by selecting, for every $1 \le r < s \le k$ and every $t \in \{r, s\}$, the single vertex $w_{v_t^*}$ on $Q_{r, s}^{(t)}$ and the single vertex $\tilde{w}_{v_t^*}$ on $\widetilde{Q}_{r, s}^{(t)}$.

Deleting $S$ splits $G - S$ into pairwise-disjoint connected components of exactly two types:
- **Vertex component $C_r$ ($r \in [k]$):** Consists of $U_r$, together with:
  - for each incident pair $(r, s)$ (or $(s, r)$), the prefix $\{z_1, w_1, \dots, w_{v_r^* - 1}, z_{v_r^*}\}$ of $Q$ and the suffix $\{\tilde{z}_{v_r^* + 1}, \tilde{w}_{v_r^* + 1}, \dots, \tilde{w}_N, \tilde{z}_{N+1}\}$ of $\widetilde{Q}$.
  Assign color $c_r^* := (\mathrm{v}, r, v_r^*) \in \mathcal{C}_r$ to $C_r$ (mapping $C_r \cap A \mapsto a_{c_r^*}$ and $C_r \cap B \mapsto b_{c_r^*}$). Verify containment:
  - On $U_r$: $I(x) = \mathcal{C}_r \ni c_r^*$.
  - On $Q$'s prefix: for every $1 \le j \le v_r^* - 1$, $v_r^* > j \implies c_r^* \in I(w_j)$; and for every $1 \le j \le v_r^*$, $j - 1 \le v_r^* - 1 \implies c_r^* \in I(w_{j-1}) \subseteq I(z_j)$ (using $I(w_0) = \mathcal{C}_r$ for $j = 1$).
  - On $\widetilde{Q}$'s suffix: for every $v_r^* + 1 \le j \le N$, $v_r^* < j \implies c_r^* \in I(\tilde{w}_j)$; and for every $v_r^* + 1 \le j \le N + 1$, $j \ge v_r^* + 1 \implies c_r^* \in I(\tilde{w}_j) \subseteq I(\tilde{z}_j)$ (using $I(\tilde{w}_{N+1}) = \mathcal{C}_r$ for $j = N + 1$).

- **Edge component $C_{r, s}$ ($1 \le r < s \le k$):** Consists of $P_{r, s}$, together with (for each $t \in \{r, s\}$):
  - the suffix $\{z_{v_t^* + 1}, w_{v_t^* + 1}, \dots, w_N, z_{N+1}\}$ of $Q_{r, s}^{(t)}$ and the prefix $\{\tilde{z}_1, \tilde{w}_1, \dots, \tilde{w}_{v_t^* - 1}, \tilde{z}_{v_t^*}\}$ of $\widetilde{Q}_{r, s}^{(t)}$.
  Because $\{(1, v_1^*), \dots, (k, v_k^*)\}$ is a clique in $G_0$, we have $(v_r^*, v_s^*) \in E_{r, s}$, so $c_{r, s}^* := (\mathrm{e}, r, s, v_r^*, v_s^*) \in \mathcal{C}_{r, s}$ exists, and $\mathrm{proj}_t(v_r^*, v_s^*) = v_t^*$. Assign $c_{r, s}^*$ to $C_{r, s}$. Verify containment:
  - On $P_{r, s}$: $I(x) = \mathcal{C}_{r, s} \ni c_{r, s}^*$.
  - On $Q_{r, s}^{(t)}$'s suffix: for every $v_t^* + 1 \le j \le N$, $v_t^* < j \implies c_{r, s}^* \in I(w_j)$; and for every $v_t^* + 1 \le j \le N + 1$, $c_{r, s}^* \in I(w_j) \subseteq I(z_j)$ (using $I(w_{N+1}) = \mathcal{C}_{r, s}$ for $j = N + 1$).
  - On $\widetilde{Q}_{r, s}^{(t)}$'s prefix: for every $1 \le j \le v_t^* - 1$, $v_t^* > j \implies c_{r, s}^* \in I(\tilde{w}_j)$; and for every $1 \le j \le v_t^*$, $c_{r, s}^* \in I(\tilde{w}_{j-1}) \subseteq I(\tilde{z}_j)$ (using $I(\tilde{w}_0) = \mathcal{C}_{r, s}$ for $j = 1$).

By Lemma 1, every connected component of $G - S$ admits a valid list homomorphism to $H = n K_2$, and $|S| = K$. $\square$

*Proof of Theorem 1.* Lemmas 2 and 3 establish that $(G_0, k) \mapsto (G, H, L, K)$ is a polynomial-time parameterized reduction from `Multicolored Clique` to `Matching-DLHom` with $K = 4\binom{k}{2} = 2k(k - 1)$, where $G$ is simple, connected, and bipartite. Since `Multicolored Clique` is $\mathsf{W}[1]$-complete, `Matching-DLHom` is $\mathsf{W}[1]$-hard (hence not $\mathsf{FPT}$ unless $\mathsf{FPT} = \mathsf{W}[1]$). Moreover, since $|V(G)| = O(k^4 + k^2 N)$ and $n = kN + |E_0| = O(k^2 N^2)$, any $f(K) \cdot (|V(G)| + n)^{o(\sqrt{K})}$-time algorithm for `Matching-DLHom` would decide `Multicolored Clique` on $k$-partite graphs of part size $N$ in time $f(2k(k-1)) \cdot O(k^4 + k^2 N^2)^{o(k)} = f'(k) \cdot N^{o(k)}$, refuting $\mathsf{ETH}$ (Cygan et al. 2015, Thm. 14.21). $\square$

*(Remark: Deleting the $B$-side vertices $U_r^B, P_{r, s}^B, z_b, \tilde{z}_b$, turning each $U_r^A$ and $P_{r, s}^A$ into a clique $K_{K+1}$, and joining consecutive $w_{b-1} w_b$ and $\tilde{w}_{b-1} \tilde{w}_b$ directly — plus joining $U_t^A$ to $w_1$, $w_N$ to $P_{r, s}^A$, $P_{r, s}^A$ to $\tilde{w}_1$, and $\tilde{w}_N$ to $U_t^A$ — yields the same $\mathsf{W}[1]$-hardness for `List nK_1-Coloring Deletion` on reflexive $n K_1$ parameterized solely by $K$.)*
