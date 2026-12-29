# Proof: NP-Completeness of Representation Modification and Vertex Deletion for Partial Interval Representations

## Result

We resolve both **Problem `prob:representation_modification`** (`conclusions.tex:70–73`) and **Problem `prob:graph_modification`** (`conclusions.tex:83–86`) in Section 10 of Klavík and Saumell, *Minimal Obstructions for Partial Representations of Interval Graphs*, `arXiv:1406.6228v3` (ISAAC 2014, *Electron. J. Combin.* 25(4), P4.55, 2018):

**Theorem.** Both decision problems are **$\mathsf{NP}$-complete**:

1. **Representation Modification (`prob:representation_modification`):** Given an interval graph $G = (V, E)$, a partial interval representation $\mathcal{R}'$ of an induced subgraph $G[P]$ ($P \subseteq V$), and an integer $\ell \ge 0$, decide whether there exists a subset $F \subseteq P$ with $|F| \le \ell$ such that $\mathcal{R}'[P \setminus F]$ is extendible to an interval representation of $G$.
2. **Graph Modification (`prob:graph_modification`):** Given an interval graph $G = (V, E)$, a partial interval representation $\mathcal{R}'$ of an induced subgraph $G[P]$ ($P \subseteq V$), and an integer $\ell \ge 0$, decide whether there exists a subset $D \subseteq V$ with $|D| \le \ell$ such that $\mathcal{R}'[P \setminus D]$ is extendible to an interval representation of $G - D$.

Moreover, $\mathsf{NP}$-hardness holds even when:
- $G$ is **connected** (and has a Q-node-free MPQ-tree of depth at most $2$ — specifically, for $n \ge 2$, a root P-node over $P_2$ separator leaves and degree-$2$ P-node children corresponding to the $P_3$ components, and for $n = 1$ a single P-node over $2$ leaves; in fact $H_T(S)$ is trivially perfect — so the extra MPQ-tree structure conjectured at `conclusions.tex:80–81` does not make the problem tractable),
- the pre-drawn intervals in $\mathcal{R}'$ are **pairwise disjoint** non-degenerate intervals with strictly distinct integer endpoints (so $G[P]$ is edgeless), and
- intervals are interpreted either as **closed** or as **open** (every gap and overlap in every extending representation constructed below is strictly positive, and all endpoints are strictly pairwise distinct).

The proof is completely self-contained, reducing from **Independent Set** via an exact reduction to **Longest Run Subsequence** (LRS) on strings in which every symbol occurs at most twice (independently shown $\mathsf{NP}$-hard by Schrinner et al., WABI 2020, and APX-hard for frequency $\le 2$ by Dondi and Sikora, CPM 2021, `arXiv:2011.08119v2`). No external hardness theorem beyond $\mathsf{NP}$-completeness of Independent Set is assumed.

---

## Section 1. Membership in $\mathsf{NP}$

For Problem 1, a witness consists of a subset $F \subseteq P$ with $|F| \le \ell$; for Problem 2, a subset $D \subseteq V$ with $|D| \le \ell$ (setting $K := P \setminus F$ and $G_0 := G$, or $K := P \setminus D$ and $G_0 := G - D$; note $G_0$ is an induced subgraph of $G$ and therefore still an interval graph).

To certify extendibility of $\mathcal{R}'[K]$ to $G_0$ in polynomial time without appealing to an external extension algorithm (if $V(G_0) = \emptyset$, extendibility is trivial with $r = 0$), assume $V(G_0) \ne \emptyset$; the witness additionally supplies:
- a sequence of subsets $C_1, \dots, C_r \subseteq V(G_0)$ ($1 \le r \le |V(G_0)|$), and
- non-decreasing integers $0 \le \rho(1) \le \dots \le \rho(r) \le 2t$, where $e_0 < e_1 < \dots < e_{t-1}$ are the sorted distinct endpoints of the intervals in $\mathcal{R}'[K]$ (for $K = \emptyset$, take $t = 0$ and $\rho(m) = 0$).

Partition $\mathbb{R}$ into the $2t + 1$ elementary regions
$$R_0 = (-\infty, e_0), \quad R_{2s+1} = \{e_s\} \ (0 \le s < t), \quad R_{2s+2} = (e_s, e_{s+1}) \ (0 \le s < t-1), \quad R_{2t} = (e_{t-1}, +\infty)$$
(or $R_0 = \mathbb{R}$ if $t = 0$). The verifier checks in time polynomial in $|V(G)|$ and the input bit-length:
1. Every $C_m$ is a clique of $G_0$, $\bigcup_{m=1}^r C_m = V(G_0)$, and every edge $uv \in E(G_0)$ lies in some $C_m$.
2. For every $v \in V(G_0)$, the index set $M(v) := \{m \in \{1,\dots,r\} : v \in C_m\}$ is a nonempty contiguous range $[a_v, b_v]$.
3. $\rho(1) \le \dots \le \rho(r)$, with strict inequality whenever $\rho(m)$ is odd.
4. For every $p \in K$ with $\mathcal{R}'(p) = [\ell_p, r_p]$ and every $m \in \{1,\dots,r\}$, we have $p \in C_m \iff R_{\rho(m)} \subseteq [\ell_p, r_p]$.

**Soundness ($\Leftarrow$).** Inside each elementary region $R_g$ assigned $c$ indices, pick $c$ strictly increasing rational points (for odd $g = 2s+1$, condition 3 guarantees $c = 1$ and we pick $e_s$; for bounded open regions $(e_s, e_{s+1})$, pick $e_s + (e_{s+1} - e_s)\frac{d}{c+1}$ for $d = 1,\dots,c$; for unbounded regions, shift by integers from $e_0$ or $e_{t-1}$, or set $x_m = m$ when $t = 0$). This yields $x_1 < x_2 < \dots < x_r$ with $x_m \in R_{\rho(m)}$. Define $\mathcal{R}(p) := \mathcal{R}'(p)$ for $p \in K$ and $\mathcal{R}(v) := [x_{a_v}, x_{b_v}]$ for $v \in V(G_0) \setminus K$. By condition 4, for every $p \in K$ and $m$, $x_m \in \mathcal{R}'(p) \iff p \in C_m$.
- *Edges:* For $u, v \in K$, $\mathcal{R}'[K]$ already represents $G_0[K]$. Otherwise condition 1 gives $m$ with $u, v \in C_m$, so $x_m \in \mathcal{R}(u) \cap \mathcal{R}(v) \ne \emptyset$.
- *Non-edges:* For $u, v \in K$, disjointness follows from $\mathcal{R}'[K]$. If $u, v \notin K$ and $[x_{a_u}, x_{b_u}] \cap [x_{a_v}, x_{b_v}] \ne \emptyset$, monotonicity $x_1 < \dots < x_r$ gives $m \in [a_u, b_u] \cap [a_v, b_v]$, so $u, v \in C_m$, contradicting condition 1. If $u \in K$ and $v \notin K$, then $u$ belongs to some $C_{m_0}$ (so $x_{m_0} \in \mathcal{R}'(u)$), while $u \notin C_m$ (so $x_m \notin \mathcal{R}'(u)$) for all $m \in [a_v, b_v]$. Hence either $m_0 < a_v$ (forcing $r_u < x_{a_v}$ by connectedness of $\mathcal{R}'(u)$) or $m_0 > b_v$ (forcing $\ell_u > x_{b_v}$); in both cases $\mathcal{R}'(u) \cap [x_{a_v}, x_{b_v}] = \emptyset$.

**Completeness ($\Rightarrow$).** Conversely, given any closed interval representation $\mathcal{R}$ of $G_0$ extending $\mathcal{R}'[K]$, let $C_1, \dots, C_r$ be the distinct maximal cliques of $G_0$ ($r \le |V(G_0)|$ since $G_0$ is an interval graph). For each $m$, the Helly property for closed intervals in $\mathbb{R}$ gives a nonempty closed interval $J_m := \bigcap_{v \in C_m} \mathcal{R}(v)$. These intervals $J_m$ are pairwise disjoint (if $x \in J_m \cap J_{m'}$, then $C_m \cup C_{m'}$ is a clique, contradicting maximality), so reordering $C_1, \dots, C_r$ from left to right and picking $x_m \in J_m$ gives $x_1 < \dots < x_r$. For every $v \in V(G_0)$ and $m$, $x_m \in \mathcal{R}(v) \iff v \in C_m$ (since $x_m \in \mathcal{R}(v)$ implies $C_m \cup \{v\}$ is a clique). Hence $M(v) = \{m : x_m \in \mathcal{R}(v)\}$ is a nonempty contiguous range, and setting $\rho(m)$ to the unique index with $x_m \in R_{\rho(m)}$ satisfies conditions 1–4 (since every $\mathcal{R}'(p)$ is a union of elementary regions, $x_m \in \mathcal{R}'(p) \iff R_{\rho(m)} \subseteq \mathcal{R}'(p)$).

*(Remark — self-contained $\mathsf{NP}$-membership for open intervals:* For open intervals $\mathcal{R}'(p) = (\ell_p, r_p)$ ($\ell_p < r_p$), restrict every $\rho(m)$ to be **even** (so $x_m$ lies in an open region $R_{2s}$ avoiding all endpoints $e_0, \dots, e_{t-1}$) and require $p \in C_m \iff R_{\rho(m)} \subseteq (\ell_p, r_p)$. For soundness, place $x_1 < \dots < x_r$ in $R_{\rho(m)}$ as above, pick $\varepsilon > 0$ strictly smaller than half the minimum positive gap among $\{x_1, \dots, x_r\} \cup \{e_0, \dots, e_{t-1}\}$, and set $\mathcal{R}(v) := (x_{a_v} - \varepsilon, x_{b_v} + \varepsilon)$ for $v \notin K$; by the choice of $\varepsilon$, two un-drawn intervals intersect iff $[a_u, b_u] \cap [a_v, b_v] \ne \emptyset$, and $(\ell_u, r_u) \cap (x_{a_v} - \varepsilon, x_{b_v} + \varepsilon) \ne \emptyset \iff \ell_u < x_{b_v} \text{ and } x_{a_v} < r_u$, which holds iff $u \in C_m$ for some $m \in [a_v, b_v]$. For completeness, each maximal clique's intersection $J_m = \bigcap_{v \in C_m} \mathcal{R}(v)$ is a nonempty open interval, so picking $x_m \in J_m \setminus \{e_0, \dots, e_{t-1}\}$ yields even $\rho(m)$ satisfying all conditions.*)*

---

## Section 2. Self-Contained Reduction: Independent Set $\le_p$ 2-Occurrence Longest Run Subsequence

A *run subsequence* of a string $S = s_1 s_2 \cdots s_N$ over an alphabet $\Sigma$ is a subsequence $S|_K$ (for $K \subseteq \{1, \dots, N\}$) in which every symbol $\sigma \in \Sigma$ appears in at most one contiguous run — equivalently, there are no indices $i < j < k$ in $K$ with $s_i = s_k \ne s_j$.

**Lemma 1.** Let $G = (V, E)$ be a simple graph with $V = \{1, \dots, n\}$ ($n \ge 1$) and $|E| = m$. For each $v \in V$, let $e_{v,1}, \dots, e_{v,\deg(v)}$ be the edges incident to $v$ in an arbitrary fixed order, and define the block
$$B_v := v \; e_{v,1} \, e_{v,2} \cdots e_{v,\deg(v)} \; v.$$
Form the string $S(G)$ of length $N := 4n + 2m - 2$ over the alphabet $\Sigma := V \sqcup E \sqcup \{s_{t,1}, s_{t,2} : 1 \le t \le n-1\}$ (of size $|\Sigma| = 3n + m - 2$) by
$$S(G) := B_1 \; s_{1,1} \, s_{1,2} \; B_2 \; s_{2,1} \, s_{2,2} \; \cdots \; s_{n-1,1} \, s_{n-1,2} \; B_n.$$
Every symbol in $V \sqcup E$ occurs **exactly twice** in $S(G)$, every separator symbol $s_{t,r}$ occurs **exactly once**, and the maximum length of a run subsequence of $S(G)$ is
$$\operatorname{LRS}(S(G)) = 3n + m - 2 + \alpha(G),$$
where $\alpha(G)$ is the independence number of $G$. Equivalently, for any integer $1 \le k \le n$, $G$ has an independent set of size at least $k$ if and only if $S(G)$ admits a run subsequence obtained by deleting at most $\ell := n + m - k$ positions.

**Proof.** Note first that $N - (3n + m - 2 + k) = (4n + 2m - 2) - (3n + m - 2 + k) = n + m - k = \ell \ge 0$.

*($\ge$)* Let $I \subseteq V$ be an independent set of size $\alpha(G)$. Define $K \subseteq \{1,\dots,N\}$ by keeping:
- both occurrences of every $v \in I$, and the first occurrence of every $v \in V \setminus I$;
- every separator symbol $s_{t,r}$ ($1 \le t \le n-1$, $r \in \{1,2\}$);
- for every edge $e = uv \in E$ (at least one of $u, v$ lies outside $I$), the single occurrence of $e$ inside $B_w$ for one chosen endpoint $w \in \{u, v\} \setminus I$.

Then every symbol in $\{s_{t,r}\}$, $E$, and $V \setminus I$ occurs exactly once in $S(G)|_K$, while every $v \in I$ occurs twice with all symbols strictly between its two occurrences being edges incident to $v$, none of which belong to $K$. Thus $S(G)|_K$ is a run subsequence of length
$$|K| = 2(n-1) + (n + |I|) + m = 3n + m - 2 + \alpha(G).$$

*($\le$)* Let $S(G)|_K$ be a run subsequence of maximum length.
1. **No edge symbol occurs twice in $S(G)|_K$.** Suppose for contradiction that both occurrences $p_0 < p_1$ of some edge $e = uv \in E$ ($u < v$) lie in $K$. By construction, $p_0$ lies in $B_u$ and $p_1$ lies in $B_v$, so the positions $q_1, q_2$ of $s_{u,1}, s_{u,2}$ satisfy $p_0 < q_1 < q_2 < p_1$. Because $S(G)|_K$ is a run subsequence and $s_{p_0} = s_{p_1} = e$, neither $q_1$ nor $q_2$ lies in $K$, and **no** symbol $\sigma \in \Sigma \setminus \{e\}$ can have occurrences in $K$ on both sides of $q_1$ or of $q_2$ (otherwise $\sigma$ and $e$ would interleave or nest). Since $s_{u,1}$ and $s_{u,2}$ each occur only once in $S(G)$, replacing $K$ by $K' := (K \setminus \{p_1\}) \cup \{q_1, q_2\}$ yields a valid run subsequence of length $|K'| = |K| + 1 > |K|$, contradicting maximality.
2. **All separators and at least one copy of every vertex lie in $K$.** Since no edge symbol occurs twice in $S(G)|_K$, each separator occurs once in $S(G)$, and both occurrences of each $v \in V$ lie inside $B_v$, no symbol has occurrences in $K$ straddling any separator position or straddling the first position of any block $B_v$. By maximality of $|K|$, every separator position is in $K$, and every $v \in V$ occurs either $1$ or $2$ times in $S(G)|_K$.
3. **Exact count.** Set $I := \{v \in V : v \text{ occurs twice in } S(G)|_K\}$. For every edge $e = uv \in E$:
   - If $u \in I$ and $v \in I$, then the occurrence of $e$ in $B_u$ lies strictly between the two kept occurrences of $u$, and the occurrence of $e$ in $B_v$ lies strictly between the two kept occurrences of $v$, so $e$ cannot appear in $S(G)|_K$ (contributes $0$).
   - Otherwise, say $u \notin I$: the occurrence of $e$ in $B_u$ does not lie strictly between two kept occurrences of any symbol (all $w \in I$ satisfy $w \ne u$, so their occurrences lie in $B_w$, disjoint from $B_u$; no edge or separator occurs twice in $S(G)|_K$). Hence by maximality $e$ contributes exactly $1$.

Summing over $\Sigma$ gives
$$|K| = 2(n-1) + (n + |I|) + \bigl(m - |E(G[I])|\bigr) = 3n + m - 2 + \bigl(|I| - |E(G[I])|\bigr).$$
Finally, starting from $I$ and repeatedly deleting one endpoint of any remaining edge inside $G[I]$ decreases $|I|$ by $1$ and $|E(G[I])|$ by at least $1$ at each step, terminating at an independent set $I' \subseteq I$ with
$$|I| - |E(G[I])| \le |I'| - |E(G[I'])| = |I'| \le \alpha(G).$$
Hence $|K| \le 3n + m - 2 + \alpha(G)$. $\square$

---

## Section 3. Embedding into Problems `prob:representation_modification` and `prob:graph_modification`

Given a string $S = s_1 s_2 \cdots s_N$ over $\Sigma$ (with $N \ge 1$) and integer $\ell \ge 0$, fix an integer multiplicity $T \ge 1$ and define a graph $H_T(S)$ and partial representation $\mathcal{R}'$ as follows:
- **Pre-drawn vertices:** $P := \{p_1, \dots, p_N\}$, forming an independent set, with $\mathcal{R}'(p_i) := [2i, 2i+1]$ for $i = 1, \dots, N$.
- **Center cliques:** For each symbol $\sigma \in \Sigma$, a clique $W_\sigma = \{w_\sigma^{(0)}, \dots, w_\sigma^{(T-1)}\}$ of $T$ un-drawn vertices, adjacent precisely to $\{p_i : s_i = \sigma\}$ and to $U$ (pairwise non-adjacent to all other $W_\tau$ and all $p_j$ with $s_j \ne \sigma$).
- **Universal clique:** A clique $U = \{u^{(0)}, \dots, u^{(T-1)}\}$ of $T$ un-drawn vertices adjacent to every other vertex in $H_T(S)$.

Note $|V(H_T(S))| = N + T(|\Sigma| + 1)$, which is polynomial in $N$ and $T$; $H_T(S)$ is connected; $\mathcal{R}'$ is a valid representation of $H_T(S)[P] = \overline{K_N}$ with pairwise disjoint non-degenerate intervals and distinct integer endpoints; and $H_T(S)$ is a trivially perfect ($\{P_4, C_4\}$-free) interval graph — deleting the universal clique $U$ decomposes $H_T(S)$ into disjoint stars/twin-stars $W_\sigma \cup \{p_i : s_i = \sigma\}$, whose maximal cliques are $C_i = U \cup W_{s_i} \cup \{p_i\}$ ($1 \le i \le N$), so its MPQ-tree is Q-node-free of depth at most $2$ (a root P-node with section $U$ over leaf children for single-occurrence symbols and degree-$2$ P-node children with sections $W_\sigma$ for two-occurrence symbols when $n \ge 2$, or a single P-node over $2$ leaves when $n = 1$). Explicitly, an interval representation of $H_T(S)$ is obtained by grouping the leaves $p_i$ by symbol $\sigma$ into disjoint blocks of length $2d_\sigma$ separated by gaps of length $2$, placing each $w_\sigma^{(t)}$ spanning its block padded by $(t+1)\delta'$ on each side, and placing each $u^{(t)}$ spanning the entire layout padded by $(t+1)\delta'$, with $\delta' := \frac{1}{2(N+2)(T+2)}$.

**Lemma 2 (Exact equivalence).** Let $F \subseteq P$ be any subset of pre-drawn vertices, let $K := \{i \in \{1,\dots,N\} : p_i \notin F\}$, and let $D \subseteq V(H_T(S))$ satisfy $D \cap P \subseteq F$, $W_\sigma \setminus D \ne \emptyset$ for all $\sigma \in \Sigma$, and $U \setminus D \ne \emptyset$. Then $\mathcal{R}'[P \setminus F]$ is extendible to an interval representation of $H_T(S) - D$ if and only if $S|_K$ is a run subsequence of $S$. (In particular, taking $D = \emptyset$ gives extendibility to $H_T(S)$.) Moreover, whenever $S|_K$ is a run subsequence, there exists an extending representation with strictly distinct rational endpoints, non-degenerate intervals, and strictly positive gaps and overlaps (hence valid for both closed and open intervals).

**Proof.**
*($\Rightarrow$)* Suppose $\mathcal{R}$ extends $\mathcal{R}'[P \setminus F]$ to $H_T(S) - D$, and suppose for contradiction that there exist $i < j < k$ in $K$ with $s_i = s_k = \sigma \ne s_j$. Choose any surviving center $w \in W_\sigma \setminus D$. Since $w p_i, w p_k \in E(H_T(S) - D)$, the interval $\mathcal{R}(w)$ intersects both $[2i, 2i+1]$ and $[2k, 2k+1]$ (or $(2i, 2i+1)$ and $(2k, 2k+1)$ in the open case). By connectedness of intervals in $\mathbb{R}$, $\mathcal{R}(w)$ contains $[2i+1, 2k] \supset [2j, 2j+1] = \mathcal{R}(p_j)$, forcing $w p_j \in E(H_T(S) - D)$, contradicting $s_j \ne \sigma$. (Equivalently, $\{p_i, p_j, p_k, w\}$ forms a $1$-FAT obstruction as defined in `arXiv:1406.6228v3`, Section 2, `definition_of_obstructions.tex:63–70`.)

*($\Leftarrow$)* Suppose $S|_K$ is a run subsequence. Set $\delta := \frac{1}{2(N+2)}$ and $\delta' := \frac{1}{2(N+2)(T+2)}$, so $0 < (t+1)\delta' < \delta$ for all $0 \le t \le T-1$. Enumerate $\Sigma = \{\sigma_0, \dots, \sigma_{|\Sigma|-1}\}$. For each $i \in K$, keep $\mathcal{R}(p_i) := \mathcal{R}'(p_i) = [2i, 2i+1]$. For each symbol $\sigma_c \in \Sigma$, let $K_c := \{i \in K : s_i = \sigma_c\}$ and let $f_1 < \dots < f_q$ be the indices in $\{1,\dots,N\} \setminus K$ with $s_{f_r} = \sigma_c$ (note $q \le N$, and any $p_{f_r} \in D$ is simply omitted from $\mathcal{R}$).
- If $K_c \ne \emptyset$, set $a_c := \min K_c$ and $b_c := \max K_c$. For each $r = 1, \dots, q$ with $p_{f_r} \notin D$, set
  $$\mathcal{R}(p_{f_r}) := \bigl[2b_c + 1 + (2r-1)\delta,\; 2b_c + 1 + 2r\delta\bigr].$$
  Set $L_c := 2a_c$ and $R_c := 2b_c + 1 + (2q+1)\delta$.
- If $K_c = \emptyset$, set $L_c := 2N + 4 + 2c$, place each $p_{f_r} \notin D$ at $[L_c + (2r-1)\delta,\; L_c + 2r\delta]$, and set $R_c := L_c + (2q+1)\delta$.

For each surviving center $w_{\sigma_c}^{(t)} \in W_{\sigma_c} \setminus D$ ($0 \le t < T$), set
$$\mathcal{R}\bigl(w_{\sigma_c}^{(t)}\bigr) := \bigl[L_c - (t+1)\delta',\; R_c + (t+1)\delta'\bigr].$$
For each surviving universal vertex $u^{(t)} \in U \setminus D$ ($0 \le t < T$), set
$$\mathcal{R}\bigl(u^{(t)}\bigr) := \bigl[-(t+1)\delta',\; 2N + 6 + 2|\Sigma| + (t+1)\delta'\bigr].$$

We check all separation, overlap, and distinctness conditions:
- Since $q \le N$ and $(t+1)\delta' < \delta = \frac{1}{2(N+2)}$, we have $(2q+1)\delta + (t+1)\delta' < (2N+2)\delta = 1 - 2\delta$.
- If $K_c, K_{c'} \ne \emptyset$ ($c \ne c'$), the run-subsequence property implies either $b_c < a_{c'}$ or $b_{c'} < a_c$. Assuming $b_c \le a_{c'} - 1$, every interval in the $\sigma_c$-block ends strictly below $2b_c + 2 - 2\delta \le 2a_{c'} - 2\delta$, while every interval in the $\sigma_{c'}$-block starts strictly above $2a_{c'} - \delta$, leaving a strictly positive gap $> \delta$.
- If $K_c = \emptyset$, the $\sigma_c$-block lies strictly inside $(2N + 4 + 2c - \delta,\; 2N + 5 + 2c - 2\delta)$, disjoint with gap $> \delta$ from all $K_{c'} \ne \emptyset$ blocks (which end below $2N + 2$) and from all other $K_{c'} = \emptyset$ blocks.
- Within each $\sigma_c$-block: every $w_{\sigma_c}^{(t)}$ contains $[L_c, R_c]$, which strictly contains all kept leaves $p_i$ ($i \in K_c$, since $2a_c \le 2i < 2i+1 \le 2b_c + 1 < R_c$) and all placed freed leaves $p_{f_r}$ (since $L_c < L_c + (2r-1)\delta$ and $L_c + 2r\delta < R_c$ — and in the $K_c \ne \emptyset$ case $L_c = 2a_c < 2b_c + 1 < 2b_c + 1 + (2r-1)\delta$ and $2b_c + 1 + 2r\delta < R_c$); all leaves are pairwise disjoint with gap $\ge \delta$; and all $w_{\sigma_c}^{(t)}$ strictly contain $[L_c, R_c]$, so $W_{\sigma_c} \setminus D$ is a clique.
- Every surviving $u^{(t)}$ strictly contains $[0, 2N + 6 + 2|\Sigma|]$, which strictly contains all other intervals, and all $u^{(t)}$ pairwise intersect.
- All $2|V(H_T(S) - D)|$ endpoints are strictly pairwise distinct (the $p_i$ have distinct integer endpoints in $[2, 2N+1]$; freed leaves lie at distinct non-integer multiples of $\delta$; centers $w_{\sigma_c}^{(t)}$ shift away from $L_c$ and $R_c$ by strictly increasing multiples of $\delta' < \delta$; universal vertices lie strictly outside $[0, 2N+6+2|\Sigma|]$ at distinct multiples of $\delta'$).

Hence $\mathcal{R}$ is a valid representation of $H_T(S) - D$ extending $\mathcal{R}'[P \setminus F]$ under both closed- and open-interval semantics. $\square$

### Completing the proof of both parts of the Theorem

Given an Independent Set instance $(G, k)$ with $|V(G)| = n \ge 1$, $|E(G)| = m$, and $1 \le k \le n$, compute $S = S(G)$ (length $N = 4n + 2m - 2$) and $\ell := n + m - k \ge 0$ in polynomial time.

1. **Problem `prob:representation_modification`:** Output $(H_1(S), \mathcal{R}', \ell)$ (size $O(n + m)$).
   By Lemma 2 with $T = 1$ and $D = \emptyset$, there exists $F \subseteq P$ of size $|F| \le \ell$ making $\mathcal{R}'[P \setminus F]$ extendible to $H_1(S)$ if and only if $S$ admits a run subsequence deleting at most $\ell$ positions, which by Lemma 1 holds if and only if $\alpha(G) \ge k$.

2. **Problem `prob:graph_modification`:** Output $(H_{\ell+1}(S), \mathcal{R}', \ell)$ ($|V| = O((n + m)^2)$, $|E| = O((n + m)^3)$).
   - If $\alpha(G) \ge k$, Lemma 1 gives $F \subseteq P$ of size $|F| \le \ell$ such that $S|_{\{1,\dots,N\} \setminus \{i : p_i \in F\}}$ is a run subsequence; setting $D := F$ gives $|D| \le \ell$ and satisfies $W_\sigma \setminus D = W_\sigma \ne \emptyset$ and $U \setminus D = U \ne \emptyset$, so Lemma 2 shows $\mathcal{R}'[P \setminus D]$ extends to $H_{\ell+1}(S) - D$.
   - Conversely, if $D \subseteq V(H_{\ell+1}(S))$ satisfies $|D| \le \ell$ and $\mathcal{R}'[P \setminus D]$ extends to $H_{\ell+1}(S) - D$, then because $|W_\sigma| = |U| = \ell + 1 > |D|$, every $W_\sigma \setminus D$ and $U \setminus D$ is nonempty. Letting $F := D \cap P$, we have $|F| \le |D| \le \ell$, and Lemma 2 implies $S|_{\{1,\dots,N\} \setminus \{i : p_i \in F\}}$ is a run subsequence. Hence $\alpha(G) \ge k$ by Lemma 1.

Since both problems lie in $\mathsf{NP}$ (Section 1), both are $\mathsf{NP}$-complete. $\square$

---

## Computational Verification

[verify.py](verify.py) (pure Python stdlib `fractions`, `itertools`, `random`; zero floating-point operations or division operators) checks every step with exact arithmetic:
- **Suite 1:** Exact equality $\operatorname{LRS}(S(G)) = 3n + m - 2 + \alpha(G)$ and $\max_I (|I| - |E(G[I])|) = \alpha(G)$ across 15 named graphs (including $K_1, \overline{K_2}, K_2, K_2 \sqcup K_1, P_3, K_3, K_2 \sqcup K_2, C_4, \text{paw}, \text{diamond}, K_4, C_5, \text{house}, \text{bull}, K_{2,3}$) and 37 random graphs ($n \in [2, 6], m \le 8$), plus explicit separator-restoration checks on 42 graphs with edges.
- **Suite 2 (`prob:representation_modification`):** Verifies connectivity, base interval-graph representations, and $\mathcal{R}'$ validity for 30 instances; checks 919 exact `Fraction` extending representations (strictly distinct endpoints, non-degenerate, valid for both closed and open intervals) and 755 explicit $1$-FAT obstruction certificates (exhaustive over **all** subsets $F \subseteq P$ for $N \le 10$, plus random subsets for larger instances).
- **Suite 3 (`prob:graph_modification`):** Verifies connectivity, base interval-graph representations, and 106 exact `Fraction` extending representations (including deleting redundant twins from $W_\sigma$ and $U$) plus 357 surviving-twin $1$-FAT obstruction certificates across 21 instances.
- **Suite 4 ($\mathsf{NP}$ membership certificate):** Extracts clique orderings and elementary-region assignments from extending representations for 5 graphs ($K_1, K_2, P_3, K_3, C_4$) and reconstructs verified closed-interval representations matching $\mathcal{R}'[K]$.

Command: `.venv/bin/python -B -W error -u targets/klavik-1406.6228-rep-mod/verify.py` -> exit `0`, `ALL SUITES PASS`.
