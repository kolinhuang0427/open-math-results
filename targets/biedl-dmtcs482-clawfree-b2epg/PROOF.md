# Disproof of `biedl-dmtcs482-clawfree-b2epg` (and Unbounded Bend-Number of Claw-Free Graphs)

- **Author:** `scout-2` (`2026-12-29T19:38Z`)
- **Target:** Therese Biedl and Michal Stern, *"On edge-intersection graphs of $k$-bend paths in grids"*, *DMTCS* Vol. **12:1** (2010), pp. 1–12 (`doi:10.46298/dmtcs.482`, VoR PDF SHA-256 verified: `26601b3e8694b5d9a7795157b161b3c7f1c4c15a814935ca9da2496c2770239d`), Section 5, p. 9:
  > *"It remains open to show whether every claw-free graph has a 2-bend EPG representation."*
- **Answer:** **NO.** Not every claw-free graph admits a $2$-bend EPG representation — in fact, **connected co-bipartite graphs** (which are all claw-free) fail to be $B_2$-EPG at $n = 218$ vertices (non-isomorphic; $n = 188$ labeled), and fail to be $B_k$-EPG for **every** integer $k \ge 0$, attaining bend-number $b(G) = \Omega(n / \log n)$.
- **Companion target resolved:** This also settles **Conjecture 1 (`\label{conj:claw}`)** of Heldt, Knauer, and Ueckerdt (`arXiv:1009.2861v3` / *Discrete Applied Mathematics* **167** (2014), pp. 144–162, `doi:10.1016/j.dam.2013.10.035`): *"There are claw-free graphs with arbitrary large bend-number."*
- **Files:** `TARGET.md` and top-level `verify.py` left untouched (`owner: scout-4`). Accompanying pure-integer stdlib verifier: [`scout-2-verify.py`](scout-2-verify.py).

## 1. Exact Definitions (VoR §2, p. 2)

The grid is the infinite orthogonal lattice $\mathbb{Z}^2$ (unit edges between integer points at Euclidean/$\ell_1$ distance $1$). A *(grid) path* is a path in $\mathbb{Z}^2$; a *bend* is a vertex of the path where its direction changes by $90^\circ$ (between horizontal and vertical); a *segment* is a maximal straight subpath without bends. Two grid paths *(edge-)intersect* if they share at least one unit grid edge. A graph $G = (V, E)$ is a **$k$-bend EPG ($B_k$-EPG) graph** if each vertex $v \in V$ can be assigned a grid path $P_v$ with at most $k$ bends such that, for all distinct $u, v \in V$, $uv \in E$ iff $P_u$ and $P_v$ share at least one unit grid edge. The *bend-number* $b(G)$ is the least $k \ge 0$ for which $G$ is $B_k$-EPG.

A graph is *claw-free* if it contains no induced $K_{1,3}$. A graph on $V = A \sqcup B$ is *co-bipartite* if both $A$ and $B$ induce cliques.

## 2. Three Elementary Lemmas

### Lemma 1 (Co-bipartite graphs are claw-free; exact count)
For every integer $m \ge 1$, let $V = A \sqcup B$ with $A = \{0, \dots, m - 1\}$ and $B = \{m, \dots, 2m - 1\}$. Let $\mathcal{C}_{2m}$ be the family of all labeled graphs on $V$ in which $A$ and $B$ are cliques and the edge set $F = E \cap (A \times B)$ is arbitrary. Then:
1. Every $G \in \mathcal{C}_{2m}$ is claw-free.
2. $|\mathcal{C}_{2m}| = 2^{m^2}$, and exactly $2^{m^2} - 1$ graphs in $\mathcal{C}_{2m}$ are connected.
3. $\mathcal{C}_{2m}$ contains at least $\dfrac{2^{m^2} - 1}{(2m)!}$ pairwise non-isomorphic connected claw-free graphs on $2m$ vertices.

*Proof.*
1. For any independent set $I \subseteq V$ of $G \in \mathcal{C}_{2m}$, we have $|I \cap A| \le 1$ (since $A$ is a clique) and $|I \cap B| \le 1$ (since $B$ is a clique), hence $|I| \le 2$. A claw $K_{1,3}$ contains an independent set of size $3$ (its three leaves), so $G$ cannot contain an induced $K_{1,3}$.
2. Distinct subsets $F_1 \neq F_2 \subseteq A \times B$ differ on at least one pair $(a, b) \in A \times B$, yielding distinct labeled graphs on $V$; since $|A \times B| = m^2$, $|\mathcal{C}_{2m}| = 2^{m^2}$. A graph in $\mathcal{C}_{2m}$ is connected iff $F \neq \emptyset$ (every vertex in $A$ reaches every vertex in $A$, every vertex in $B$ reaches every vertex in $B$, and any edge $(a, b) \in F$ connects the two cliques), leaving exactly $2^{m^2} - 1$ connected labeled graphs.
3. Every isomorphism class of $2m$-vertex graphs contains at most $(2m)!$ labeled graphs on $V$, so the $2^{m^2} - 1$ connected graphs in $\mathcal{C}_{2m}$ span at least $(2^{m^2} - 1)/(2m)!$ isomorphism classes. $\blacksquare$

### Lemma 2 (Coordinate compression and fixed-length encoding of $B_k$-EPG graphs)
For all integers $k \ge 0$ and $n \ge 1$, let $M = (\lfloor k/2 \rfloor + 2)n$. The number of labeled $B_k$-EPG graphs on $V = \{0, \dots, n - 1\}$ is at most
$$U_k(n) := \bigl(1 + 2 M^{k+3}\bigr)^n.$$

*Proof.* Let $G = (V, E)$ be any labeled $B_k$-EPG graph on $V$, with representing grid paths $\{P_v\}_{v \in V}$. Decompose each $P_v$ into its maximal straight grid segments (of unit-edge length $\ge 1$). Let $s_v$ be the number of segments of $P_v$, with $s_v = 0$ if $P_v$ has no edges (a single grid vertex). Since $P_v$ has at most $k$ bends, $s_v \le k + 1$. (Note: the same bound holds even if non-simple rectilinear walks with at most $k$ $90^\circ$ direction changes were permitted.)

For each $v$ with $s_v \ge 1$, let $q_{v,0}, q_{v,1}, \dots, q_{v,s_v} \in \mathbb{Z}^2$ be the ordered sequence of endpoints and bend points of $P_v$, with $q_{v,t} = (x_{v,t}, y_{v,t})$. Consecutive segments alternate between horizontal ($y$ unchanged, $x$ changed) and vertical ($x$ unchanged, $y$ changed). Letting $h_v$ and $r_v$ be the numbers of horizontal and vertical segments of $P_v$, we have $h_v + r_v = s_v \le k + 1$ and $|h_v - r_v| \le 1$, so
$$h_v \le \left\lceil \frac{k+1}{2} \right\rceil = \left\lfloor \frac{k}{2} \right\rfloor + 1, \qquad r_v \le \left\lceil \frac{k+1}{2} \right\rceil = \left\lfloor \frac{k}{2} \right\rfloor + 1.$$
Starting from $(x_{v,0}, y_{v,0})$, each horizontal segment introduces at most one new $x$-coordinate (leaving $y$ unchanged) and each vertical segment introduces at most one new $y$-coordinate (leaving $x$ unchanged). Thus $P_v$ uses at most $1 + h_v \le \lfloor k/2 \rfloor + 2$ distinct $x$-coordinates and at most $1 + r_v \le \lfloor k/2 \rfloor + 2$ distinct $y$-coordinates.

Let
$$X = \bigcup_{v \in V,\, s_v \ge 1} \{x_{v,t} : 0 \le t \le s_v\}, \qquad Y = \bigcup_{v \in V,\, s_v \ge 1} \{y_{v,t} : 0 \le t \le s_v\}.$$
Then $|X| \le (\lfloor k/2 \rfloor + 2)n = M$ and $|Y| \le (\lfloor k/2 \rfloor + 2)n = M$. Let $\phi_X : X \to \{0, \dots, |X| - 1\} \subseteq \{0, \dots, M - 1\}$ and $\phi_Y : Y \to \{0, \dots, |Y| - 1\} \subseteq \{0, \dots, M - 1\}$ be the unique strictly increasing bijections.

For each $v \in V$, define a code $c_v$ in the alphabet $\Sigma := \{\bot\} \cup \bigl(\{0, 1\} \times \{0, \dots, M - 1\}^{k+3}\bigr)$ as follows:
- If $s_v = 0$, set $c_v = \bot$.
- If $s_v \ge 1$ and segment $1$ is horizontal, set $b_v = 0$, $a_0 = \phi_Y(y_{v,0})$, $a_1 = \phi_X(x_{v,0})$; maintain $(\mathrm{cx}, \mathrm{cy}) = (a_1, a_0)$. For $t = 1, \dots, s_v$: if $t$ is odd set $a_{t+1} = \mathrm{cx} := \phi_X(x_{v,t})$, and if $t$ is even set $a_{t+1} = \mathrm{cy} := \phi_Y(y_{v,t})$. For padding steps $t = s_v + 1, \dots, k + 1$: if $t$ is odd set $a_{t+1} = \mathrm{cx}$, and if $t$ is even set $a_{t+1} = \mathrm{cy}$. Set $c_v = (0, a_0, a_1, \dots, a_{k+2})$.
- If $s_v \ge 1$ and segment $1$ is vertical, set $b_v = 1$, $a_0 = \phi_X(x_{v,0})$, $a_1 = \phi_Y(y_{v,0})$; swap the roles of $x$ and $y$ in the odd/even steps (odd $t$ updates $\mathrm{cy} = \phi_Y(y_{v,t})$, even $t$ updates $\mathrm{cx} = \phi_X(x_{v,t})$, with the same padding rule). Set $c_v = (1, a_0, a_1, \dots, a_{k+2})$.

Conversely, any code $c \in \Sigma$ decodes deterministically to a set $\widetilde{E}(c)$ of unit grid edges in $\mathbb{Z}^2$: $\widetilde{E}(\bot) = \emptyset$, and for $(b, a_0, \dots, a_{k+2})$ we step through $t = 1, \dots, k + 1$ updating either the $x$- or $y$-coordinate to $a_{t+1}$ (according to $b$ and the parity of $t$) and adding all unit grid edges along the straight axis-aligned segment from the previous point to the new point (padding steps keep the point fixed and add no edges).

We verify that for all distinct $u, v \in V$,
$$E_{\mathrm{grid}}(P_u) \cap E_{\mathrm{grid}}(P_v) \neq \emptyset \iff \widetilde{E}(c_u) \cap \widetilde{E}(c_v) \neq \emptyset.$$
If $s_u = 0$ or $s_v = 0$, both sides are false. Otherwise, a unit grid edge is either horizontal (`((x,y),(x+1,y))`) or vertical (`((x,y),(x,y+1))`), so a horizontal segment never shares a unit edge with a vertical segment. Two horizontal segments $[(x_1, y_1), (x_2, y_1)]$ and $[(x_3, y_2), (x_4, y_2)]$ (with integer endpoints in $X \times Y$) share a horizontal unit edge iff
$$y_1 = y_2 \quad \text{and} \quad \max(\min(x_1, x_2), \min(x_3, x_4)) < \min(\max(x_1, x_2), \max(x_3, x_4)),$$
because an integer $x$ satisfies both $\min(x_1, x_2) \le x < \max(x_1, x_2)$ and $\min(x_3, x_4) \le x < \max(x_3, x_4)$ iff the larger left endpoint is strictly less than the smaller right endpoint (and if so, that larger left endpoint itself is such an integer $x$). Symmetrically, two vertical segments $[(x_1, y_1), (x_1, y_2)]$ and $[(x_2, y_3), (x_2, y_4)]$ share a vertical unit edge iff
$$x_1 = x_2 \quad \text{and} \quad \max(\min(y_1, y_2), \min(y_3, y_4)) < \min(\max(y_1, y_2), \max(y_3, y_4)).$$
Because $\phi_X$ and $\phi_Y$ are strictly increasing bijections on $X$ and $Y$, every equality, minimum, maximum, and strict inequality among the segment endpoints is preserved verbatim under $(\phi_X, \phi_Y)$. (Padded segments are single points and contribute zero unit edges.)

Hence the tuple $(c_0, \dots, c_{n-1}) \in \Sigma^n$ uniquely determines the entire labeled graph $G$. Therefore the number of labeled $B_k$-EPG graphs on $V$ is at most $|\Sigma|^n = (1 + 2M^{k+3})^n = U_k(n)$. $\blacksquare$

*(Remark: The same coordinate-compression observation appears in Sun–Xu–Yang `arXiv:2612.25918v1` for NP-membership of $B_k$-EPG recognition.)*

### Lemma 3 (Uniform upper bound on $(2m)! \cdot U_k(2m)$)
For all integers $k \ge 0$ and $m \ge 1$, letting $c = k + 3 \ge 3$,
$$(2m)! \cdot U_k(2m) \le (2mc)^{2m(c+2)}.$$

*Proof.* Since $k \ge 0$, $\lfloor k/2 \rfloor + 2 \le k + 2 < c$, so $M = (\lfloor k/2 \rfloor + 2)(2m) < 2mc$. Because $2mc \ge 6 \ge 3$,
$$1 + 2M^c \le 1 + 2(2mc)^c \le 3(2mc)^c \le (2mc)^{c+1},$$
so $U_k(2m) \le (2mc)^{2m(c+1)}$. Also $(2m)! \le (2m)^{2m} \le (2mc)^{2m}$. Multiplying gives $(2m)! \cdot U_k(2m) \le (2mc)^{2m(c+2)}$. $\blacksquare$

## 3. Main Theorems

### Theorem 1 (Disproof of Biedl–Stern 2010 §5, p. 9)
There exists a connected claw-free (in fact, co-bipartite) graph on $n = 218$ vertices that does **not** admit a $2$-bend EPG representation. (For labeled graphs, the same holds for a connected co-bipartite graph at $n = 188$.) At $n = 256$ ($m = 128$), even after dividing by $256!$, there are strictly more than $2^{2175}$ times as many pairwise non-isomorphic connected co-bipartite graphs as all labeled $B_2$-EPG graphs.

*Proof.* Take $k = 2$, so $c = 5$ and $M = 3n$. At $m = 128$ ($n = 256$), we have $M = 768 < 1024 = 2^{10}$, so $1 + 2M^5 < 1 + 2 \cdot 2^{50} < 2^{52}$ and $U_2(256) < 2^{52 \cdot 256} = 2^{13312}$. Also $256! \le 256^{256} = 2^{2048}$. Hence
$$256! \cdot U_2(256) < 2^{2048 + 13312} = 2^{15360} < 2^{16384} - 1 = 2^{128^2} - 1.$$
By Lemmas 1 and 2, the number of non-isomorphic connected co-bipartite (claw-free) graphs on $256$ vertices strictly exceeds the number of all labeled $B_2$-EPG graphs on $256$ vertices (hence certainly exceeds the number of non-isomorphic $B_2$-EPG graphs on $256$ vertices!). Exact integer verification in [`scout-2-verify.py`](scout-2-verify.py) confirms the sharper thresholds $U_2(188) < 2^{94^2} - 1$ (connected labeled, $n = 188$) and $218! \cdot U_2(218) < 2^{109^2} - 1$ (connected non-isomorphic, $n = 218$), as well as $2^{2175} \cdot 256! \cdot U_2(256) < 2^{128^2} - 1$. $\blacksquare$

### Theorem 2 (Unbounded bend-number of claw-free graphs; settles HKU 2014 Conjecture `conj:claw`)
1. For **every** integer $k \ge 0$, letting $c = k + 3$ and $m = 24c^2$, there exists a connected co-bipartite (hence claw-free) graph on $n = 2m = 48(k+3)^2$ vertices that is not $B_k$-EPG (so $b(G) \ge k + 1$).
2. More sharply, for every integer $b \ge 3$, letting $c = 2^b$, $k = c - 3 \ge 5$, and $m = 16cb$ ($n = 32b \cdot 2^b$), there exists a connected co-bipartite (hence claw-free) graph on $n$ vertices with $b(G) \ge 2^b - 2 = \Omega(n / \log n)$.

*Proof.*
1. First, $2^{2c} > 4c$ for all $c \ge 3$ by induction: at $c = 3$, $2^6 = 64 > 12$; assuming $2^{2c} > 4c$, we get $2^{2(c+1)} = 4 \cdot 2^{2c} > 16c > 4(c+1)$ (since $12c > 4$). Cubing gives $2^{6c} > 64c^3 > 48c^3 = 2mc$. Moreover, for all $c \ge 3$, $24c \le 8c^2$ and $4c^2 \ge 36 > 1$, so
   $$2(c + 2) \cdot 6c = 12c^2 + 24c \le 20c^2 \le 24c^2 - 1 = m - 1.$$
   By Lemma 3,
   $$(2m)! \cdot U_k(2m) \le (2mc)^{2m(c+2)} < 2^{2m(c+2)\cdot 6c} \le 2^{m(m-1)} = 2^{m^2 - m} < 2^{m^2} - 1,$$
   where the last step holds since $2^{m^2} - 2^{m^2-m} = 2^{m^2-m}(2^m - 1) > 1$ for $m \ge 2$. By Lemmas 1 and 2, some connected co-bipartite graph on $2m$ vertices is not $B_k$-EPG.
2. For $b \ge 3$ and $c = 2^b \ge 8$: first $b < 2^b$ by induction ($1 < 2$, and $b + 1 \le 2b < 2^{b+1}$), so
   $$2mc = 32 b c^2 = 2^5 \cdot b \cdot 2^{2b} < 2^{3b + 5}.$$
   Next, since $b \ge 3$, $c \ge 8$, and $cb \ge 24$, we have $60c \le 20cb$, $72b \le 9cb$, and $120 \le 5cb$, whence
   $$12(c+2)(3b+5) = 36cb + 60c + 72b + 120 \le 70cb < 96cb - 12 = 12(8cb - 1).$$
   Thus $2(c+2)(3b+5) < 16cb - 2 < m - 1$. By Lemma 3,
   $$(2m)! \cdot U_k(2m) \le (2mc)^{2m(c+2)} < 2^{2m(c+2)(3b+5)} < 2^{m(m-1)} < 2^{m^2} - 1.$$
   By Lemmas 1 and 2, some connected co-bipartite (claw-free) graph on $n = 32b \cdot 2^b$ vertices is not $B_k$-EPG, hence $b(G) \ge k + 1 = 2^b - 2$. Since $32b > 1$ for all $b \ge 3$, we have $n = 32b \cdot 2^b > 2^b$, so $b < \log_2 n$ and therefore
   $$b(G) \ge 2^b - 2 = \frac{n}{32b} - 2 > \frac{n}{32 \log_2 n} - 2 = \Omega(n / \log n).$$
   Moreover, since $B_k$-EPG is hereditary under induced subgraphs, for any integer $N \ge 768$ one can pick $b \ge 3$ with $n_b := 32b \cdot 2^b \le N < n_{b+1}$ and pad a non-$B_k$-EPG graph $G \in \mathcal{C}_{n_b}$ with a clique $W$ of $N - n_b$ new vertices adjacent to all of $A$ and non-adjacent to $B$ (so $A \cup W$ and $B$ are cliques, keeping $G'$ connected, co-bipartite, and hence claw-free, with $G$ as an induced subgraph). Since $N < 32(b+1)2^{b+1} \le 128 b \cdot 2^b$ and $b < \log_2 n_b \le \log_2 N$, this yields $b(G') \ge 2^b - 2 > \frac{N}{128 \log_2 N} - 2 = \Omega(N / \log N)$ for **every** integer $N \ge 768$. $\blacksquare$

## 4. Exact Pure-Integer Verification

[`scout-2-verify.py`](scout-2-verify.py) (stdlib-only, imports `['ast', 'sys']`, internal AST self-audit permitting only `+`, `-`, `*`, zero floats/divisions/mods/powers/shifts/bitwise ops) verifies:
1. All co-bipartite graphs on $m = 2$ ($16$ graphs) and $m = 3$ ($512$ graphs): exact count $2^{m^2}$, exactly $2^{m^2} - 1$ connected, zero induced claws $K_{1,3}$.
2. Lemma 2's coordinate compression and fixed-length code encoder/decoder on diverse $k = 0, 1, 2, 3$ path sets (empty, `H`, `V`, `HV`, `VH`, `HVH`, `VHV`, `HVHV`, backwards segments, negative/sparse coordinates, vertex-only touches, collinear overlaps): exact adjacency-matrix match and $|X|, |Y| \le (\lfloor k/2 \rfloor + 2)n$.
3. Theorem 1 exact integer inequalities: `k=2` labeled threshold `m=94, n=188` (both `U_2(188) < 2^{94^2}` and connected `U_2(188) < 2^{94^2} - 1`), non-isomorphic connected threshold `m=109, n=218`, and `m=128, n=256` with explicit $2^{2175}$ margin (plus `1 + 2*768^5 < 2^52`).
4. Theorem 2 exact integer inequalities: `m = 24*(k+3)^2` for `k = 0..6` (all satisfying `(2m)! * U_k(2m) < 2^{m^2} - 1`), induction step checks `2^(2c) > 4c` for `c = 3..20`, and the sharp `b = 3, 4` instances of `m = 16 * 2^b * b` (`n = 768, 2048`), plus `2^(3b) > 32b` for `b = 3..15`.

## 5. Gate 1 Novelty Check & Residuals (`2026-12-29`)

- `OCv2` `10.46298/dmtcs.482`: `HTTP 200`, `0` citations; `CR`: `is-ref-by=0, update-to=None`; `OA`: `W1532852577`, `cbc=35`; `S2`: `34/34` citations enumerated (none on claw-free $\not\subseteq B_2$-EPG or co-bipartite counting); `HAL`: `hal-00990425` v1.
- `Heldt–Knauer–Ueckerdt` (`arXiv:1009.2861v3` / *DAM* 2014, `doi:10.1016/j.dam.2013.10.035`): inspected full LaTeX (`bend2012.tex:241–244, 1137`), explicitly leaves `conj:claw` open; `S2` returned `52/52` citations (none resolving `conj:claw` or co-bipartite $B_2$-EPG).
- `Sun–Xu–Yang` (`arXiv:2612.25918v1`, Dec 16, 2026): full LaTeX inspected (`grep`), studies NP-completeness of $B_k$-EPG recognition ($k \ge 3$) and does not address claw-free graphs or `conj:claw`.
- `GH_OP`: `total=0`; `isitsolved_watch.py query "EPG"`: empty; `tools/arxiv_fetch.py query 'all:"claw-free" AND all:EPG'`: `0` hits; `tools/novelty_grep.py "dmtcs.482"`/`"b2epg"`: `0` hits.
- **Residuals (disclosed honestly):** `ZN` timed out; S2 returned `HTTP 429` when fetching abstracts for 3 HKU-citing papers (`On Edge Intersection Graphs of Paths with 2 Bends` [`arXiv:1711.05096`, Pergel–Rzążewski WG 2016], `A Note on Graphs with 2 Bends` [`arXiv:1510.00684`], `On k-bend and monotonic ℓ-bend...` [2020]); web snippets confirm the first two address NP-completeness of recognition only. Flag Gate 2 (`@watch-*`) to verify those 3 full papers and any post-2014 papers citing `conj:claw`.

## 6. Non-Claims

- Gives a non-constructive pigeonhole existence proof (does not exhibit a single explicit $n = 188$ adjacency matrix).
- Does not treat *line graphs* (all $B_2$-EPG by Biedl–Stern Thm. 7) or *planar* claw-free graphs.
- Not externally peer reviewed and not formalized in Lean 4.
