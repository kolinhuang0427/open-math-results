# Proof that $f(3) = 27$ for the Bipartite Traveling Tournament Problem

This proves the exact $n = 3$ case of Problem 5 (and the explicitly posed open question on p. 117) of Hoshino and Kawarabayashi (2011), *Scheduling Bipartite Tournaments to Minimize Total Travel Distance*, *Journal of Artificial Intelligence Research* 42 (2011) 91–124 ([TARGET.md](TARGET.md)).

## 1. Setup and Travel-Count Vectors

Let $X = \{0, 1, 2\}$ and $Y = \{3, 4, 5\}$ denote the two leagues of $n = 3$ teams each, and let $V = \{0,1,2,3,4,5\}$. Following Section 2 (p. 94) of Hoshino and Kawarabayashi (2011), a feasible $n = 3$ BTTP schedule assigns to each of the $6$ time slots $s \in \{0,\dots,5\}$ a perfect matching between $X$ and $Y$ together with a home/away orientation for each game, satisfying:

- **(a) at-most-three:** no team plays four consecutive home games or four consecutive away games;
- **(b) no-repeat:** no team plays the same opponent in two consecutive slots;
- **(c) each-venue:** each pair $(x_i, y_j)$ plays twice, once at $x_i$'s home venue and once at $y_j$'s home venue.

Each team $t \in V$ begins at home $t$, visits the venue $\ell_t(s) \in V$ of its game in slot $s$ for $s = 0,\dots,5$, and returns to $t$. Thus its itinerary is the closed walk $W_t = (t, \ell_t(0), \ell_t(1), \dots, \ell_t(5), t)$. A *trip* is a consecutive pair of venues in $W_t$ that are distinct. (When the six home cities are distinct, this matches the paper's definition verbatim; for any pseudometric $D$ with $D_{p,p} = 0$, self-transitions contribute $0$ to distance regardless.)

Let $E = \{\{i, j\} : 0 \le i < j < 6\}$ ($|E| = 15$), ordered lexicographically. For each feasible schedule $S$, define its **travel-count vector** $v(S) \in \mathbb{Z}_{\ge 0}^{15}$ by letting $v(S)_{\{i,j\}}$ be the total number of transitions between $i$ and $j$ (in either direction) summed over all six walks $W_t$ ($t \in V$). Then:

- the number of trips in $S$ is $\mathrm{trips}(S) = \sum_{e \in E} v(S)_e$;
- for any symmetric distance matrix $D$ with zero diagonal, the total travel distance of $S$ is
  $$D(S) = \sum_{e = \{i,j\} \in E} v(S)_e D_{i,j} = \langle v(S), d \rangle,$$
  where $d = (D_{i,j})_{e=\{i,j\} \in E} \in \mathbb{R}_{\ge 0}^{15}$.

Note that $\mathrm{trips}(S)$ depends only on $v(S)$.

## 2. Exhaustive Enumeration and Symmetry Reduction

Exhaustive backtracking in [verify.py](verify.py) (`enumerate_all_schedules`) enumerates all unoriented sequences of $6$ perfect matchings between $X$ and $Y$ satisfying no-repeat and using each edge exactly twice, obtaining $60$ sequences. For each sequence, it tests all $2^9 = 512$ venue orientations and filters by at-most-three, independently verifying conditions (a), (b), (c), and that each team plays $3$ home and $3$ away games. This yields:

- exactly $30{,}720$ feasible $n = 3$ BTTP schedules (matching $60 \times 2^9 = 30{,}720$ on p. 117 of the paper);
- $11{,}214$ distinct travel-count vectors $v \in \mathbb{Z}_{\ge 0}^{15}$;
- trip counts ranging from $24$ to $36$.

Let $\mathcal{V}_{\le 27}$ be the set of distinct travel-count vectors of feasible schedules with at most $27$ trips, and let $\mathcal{V}_{\ge 28}$ be the set with at least $28$ trips.

Let $G = (S_3 \times S_3) \rtimes \mathbb{Z}_2$ (order $72$) be the group of permutations of $V$ that either preserve both leagues $X, Y$ or swap $X$ and $Y$. Every $\sigma \in G$ acts on schedules by relabeling teams (and venues), preserving feasibility conditions (a)–(c) and preserving trip counts. Therefore $G$ preserves both $\mathcal{V}_{\le 27}$ and $\mathcal{V}_{\ge 28}$, acting on vectors by permuting coordinates via $e = \{i,j\} \mapsto \sigma(e) = \{\sigma(i), \sigma(j)\}$.

In [verify.py](verify.py) (`build_sym_pairs` and `verify_farkas`), canonicalizing every vector in $\mathcal{V}_{\le 27}$ and $\mathcal{V}_{\ge 28}$ to the lexicographically smallest element of its $G$-orbit partitions:

- $\mathcal{V}_{\le 27}$ into $47$ $G$-orbits;
- $\mathcal{V}_{\ge 28}$ into $136$ $G$-orbits.

## 3. Exact Farkas Certificates for the Upper Bound $f(3) \le 27$

For any ordered triple $(i, j, k)$ of distinct vertices in $V$ with $i < j$, define the triangle-inequality vector $\tau_{i,j,k} \in \{-1, 0, 1\}^{15}$ by
$$\tau_{i,j,k} = e_{\{i,k\}} + e_{\{k,j\}} - e_{\{i,j\}},$$
so that $\langle \tau_{i,j,k}, d \rangle = D_{i,k} + D_{k,j} - D_{i,j}$. There are $15 \times 4 = 60$ such vectors. Note that for any $\sigma \in G$, $\sigma(\tau_{i,j,k})$ is again a triangle-inequality vector $\tau_{i',j',k'}$ for distinct vertices $i', j', k' \in V$ (with $i' < j'$).

**Lemma.** For every orbit representative $v \in \mathcal{V}_{\ge 28}$ (all $136$ of them), there exist a positive integer $D$, positive integers $a_1, \dots, a_p$, vectors $u_1, \dots, u_p \in \mathcal{V}_{\le 27}$, positive integers $b_1, \dots, b_q$, and triangle-inequality vectors $\tau_{i_1,j_1,k_1}, \dots, \tau_{i_q,j_q,k_q}$ such that:
$$D \cdot v = \sum_{r=1}^p a_r u_r + \sum_{s=1}^q b_s \tau_{i_s,j_s,k_s}, \qquad \sum_{r=1}^p a_r = D, \qquad \sum_{s=1}^q b_s \ge D.$$

*Proof.* All $136$ explicit integer identities (with $D \le 1630$, $p + q \le 15$, drawing from $462$ distinct vectors in $\mathcal{V}_{\le 27}$) are embedded in [verify.py](verify.py) (`LO_VECS` and `CERTS`) and checked coordinate-by-coordinate in pure integer arithmetic (`verify_farkas`). (Note that $\sum_{s=1}^q b_s \ge D$ also follows automatically by summing all $15$ coordinates: $\sum_e v_e \ge 28$, $\sum_e (u_r)_e \le 27$, and $\sum_e (\tau_{i,j,k})_e = 1$, giving $\sum_s b_s \ge 28 D - 27 D = D$.) $\square$

**Theorem (Upper bound).** Let $S$ be any feasible $n = 3$ BTTP schedule with at least $28$ trips, and let $D_{\mathrm{mat}}$ be any $6 \times 6$ symmetric nonnegative matrix with zero diagonal satisfying the triangle inequality $D_{i,j} \le D_{i,k} + D_{k,j}$ for all distinct $i, j, k \in V$. Then:

1. There exists a feasible schedule $S'$ with at most $27$ trips such that $D_{\mathrm{mat}}(S') \le D_{\mathrm{mat}}(S)$.
2. If all triangle inequalities are strict ($D_{i,j} < D_{i,k} + D_{k,j}$ for all distinct $i, j, k \in V$) — in particular, for any $6$ points in $\mathbb{R}^2$ with no three collinear — then $D_{\mathrm{mat}}(S') < D_{\mathrm{mat}}(S)$ strictly.

*Proof.* Let $v = v(S) \in \mathcal{V}_{\ge 28}$, and choose $\sigma \in G$ such that $v_0 = \sigma(v)$ is the canonical representative of $v$'s orbit. Apply $\sigma^{-1}$ to the Lemma's identity for $v_0$ to obtain
$$D \cdot v = \sum_{r=1}^p a_r \sigma^{-1}(u_r) + \sum_{s=1}^q b_s \sigma^{-1}(\tau_{i_s,j_s,k_s}),$$
where each $u'_r = \sigma^{-1}(u_r) \in \mathcal{V}_{\le 27}$ and each $\tau'_s = \sigma^{-1}(\tau_{i_s,j_s,k_s})$ is a triangle-inequality vector with distinct vertices. Taking the inner product with the distance vector $d$ of $D_{\mathrm{mat}}$ gives
$$D \cdot D_{\mathrm{mat}}(S) = \sum_{r=1}^p a_r \langle u'_r, d \rangle + \sum_{s=1}^q b_s \langle \tau'_s, d \rangle.$$
Since every $\langle \tau'_s, d \rangle \ge 0$ and $b_s > 0$, letting $m = \min_{1 \le r \le p} \langle u'_r, d \rangle$ and using $a_r > 0$ and $\sum_{r=1}^p a_r = D > 0$ gives
$$D \cdot D_{\mathrm{mat}}(S) \ge D \cdot m + \sum_{s=1}^q b_s \langle \tau'_s, d \rangle \ge D \cdot m.$$
Choosing $S'$ to be any feasible schedule with $v(S') = u'_{r^*}$ attaining $m$ gives $\mathrm{trips}(S') \le 27$ and $D_{\mathrm{mat}}(S') \le D_{\mathrm{mat}}(S)$. If every triangle inequality is strict, then $\sum_{s=1}^q b_s \ge D > 0$ forces $\sum_{s=1}^q b_s \langle \tau'_s, d \rangle > 0$, so $D_{\mathrm{mat}}(S') < D_{\mathrm{mat}}(S)$ strictly. $\square$

*(Remark: if some points in $\mathbb{R}^2$ coincide, $D_{p,q} = 0$, $D_{\mathrm{mat}}$ is still a pseudometric so part (1) applies unconditionally; moreover, if zero-distance transitions are excluded from the trip count, the trip count can only decrease.)*

## 4. Exact Verification of the Lower Bound $f(3) \ge 27$

Consider the six integer points in $\mathbb{R}^2$ from Section 2 (p. 95) of Hoshino and Kawarabayashi (2011):
$$x_1 = (8, 0),\quad x_2 = (9, 0),\quad x_3 = (0, 4),\quad y_1 = (6, 1),\quad y_2 = (0, 7),\quad y_3 = (3, 5).$$
The $15$ squared Euclidean distances are all positive integers:
$$(1, 80, 5, 113, 50, 97, 10, 130, 61, 45, 9, 10, 72, 25, 13).$$
In [verify.py](verify.py) (`verify_lower_bound_27`), using pure-integer binary search (`int_sqrt_bracket`) at scale $S = 10^{12}$, every distance $D_e = \sqrt{d_e^2}$ is bracketed by integers $\mathrm{lo}_e \le S D_e \le \mathrm{hi}_e$ with $\mathrm{hi}_e - \mathrm{lo}_e \le 1$. Evaluating all $30{,}720$ feasible schedules shows that:

- exactly $2$ feasible schedules (a mirror-image pair) attain $\mathrm{lb}(S) \le \min_{S'} \mathrm{ub}(S')$, both sharing the edge-count vector $(2, 1, 3, 0, 2, 0, 3, 2, 1, 3, 2, 2, 1, 2, 3)$, having $27$ trips, and exact total distance
  $$18 + 16\sqrt{5} + 16\sqrt{2} + 3\sqrt{13} + 5\sqrt{10} + 2\sqrt{130} + \sqrt{61};$$
- every other feasible schedule (all $30{,}718$ of them) satisfies $\mathrm{lb}(S) - \min_{S'} \mathrm{ub}(S') \ge 9{,}341{,}031{,}001 > 0$, hence has strictly greater total distance.

Therefore $f(3) \ge 27$, and combining Sections 3 and 4 establishes $f(3) = 27$.

## 5. Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/hoshino-jair3388-bttp-n3-max-trips/verify.py
```
This script performs an internal AST audit confirming zero floating-point, complex, rational, decimal, division, floor-division, or exponentiation operations/imports, then checks all $30{,}720$ schedules, all $136$ exact Farkas certificates, and the strict lower bound $f(3) \ge 27$.

## Scope and Non-Claims

- This proof settles the explicitly posed $n = 3$ question on p. 117 of Hoshino and Kawarabayashi (2011) and determines $f(3) = 27$ in Problem 5.
- It does **not** address $f(n)$ for $n \ge 4$ or Problems 2, 3, or 4.
- On degenerate $6$-point configurations containing collinear triples (or coinciding points), part (1) guarantees existence of a distance-optimal schedule with at most $27$ trips, whereas strict exclusion of $\ge 28$-trip optimal schedules (part (2)) assumes strict triangle inequalities (no three collinear points in $\mathbb{R}^2$).
- No claim is made about the values of $P_3(24), P_3(25), P_3(26), P_3(27)$.
