# Strong NP-Hardness of Maximum Area and Maximum Perimeter Stabbing Polygons of Non-Crossing Clusters

## Problem Statement and Scope

From José Miguel Díaz-Báñez, Matias Korman, Pablo Pérez-Lantero, Alexander Pilz, Carlos Seara, and Rodrigo I. Silveira, *"New results on stabbing segments with a polygon"*, `arXiv:1211.1490v3` (2014; `segments_discrete-arxiv.tex`, end of Section *Generalization to non-crossing clusters*; published Version of Record: *Comput. Geom.* **48**(1):14–29, 2015, `doi:10.1016/j.comgeo.2014.06.002`, paywalled and unread — all exact definitions and citations below are verified directly from `arXiv:1211.1490v3`):

> **Open Problem 1.** *What is the complexity of finding a maximum (area or perimeter) stabbing polygon of non-crossing clusters of points? That is, find a maximum stabbing polygon whose vertices are elements of $P$ such that no two belong to the same cluster.*

### Exact Definitions

Let $P \subset \mathbb{R}^2$ be a finite point set and let $\mathcal{J} = \{J_1, \dots, J_N\}$ be a family of nonempty subsets (*clusters*) of $P$ (in our construction, $\mathcal{J}$ is a partition of $P$ into pairwise disjoint clusters, each in strict convex position).

- **Non-crossing clusters:** Two clusters $J_a, J_b \subseteq P$ are *non-crossing* (Papadopoulou, *Algorithmica* 40(2):63–82, 2004; Díaz-Báñez et al., `arXiv:1211.1490v3`, §4.2) if the convex hull boundary $\partial\mathrm{CH}(J_a \cup J_b)$ contains at most two segments having one endpoint in $J_a$ and the other endpoint in $J_b$.
- **Maximum Area / Maximum Perimeter Stabbing Polygon (`MaxAreaSPP` / `MaxPerSPP`):** Following Section 1 and Proposition `prop_cluster_hull` of Díaz-Báñez et al. (`arXiv:1211.1490v3`) and Löffler & van Kreveld (*Algorithmica* 56(2):235–269, 2010), a feasible solution chooses one point $q_a \in J_a$ from each cluster $J_a \in \mathcal{J}$ and forms the convex stabbing polygon $\mathcal{P} = \mathrm{CH}(\{q_1, \dots, q_N\})$. The objective is to maximize $\mathrm{Area}(\mathcal{P})$ (`MaxAreaSPP`) or $\mathrm{Perim}(\mathcal{P})$ (`MaxPerSPP`).
  - *Equivalence with rainbow stabbing polygons:* Every choice $(q_1, \dots, q_N) \in \prod_{a=1}^N J_a$ yields a convex polygon $\mathcal{P} = \mathrm{CH}(\{q_1, \dots, q_N\})$ stabbing every $J_a$ whose vertex set $V(\mathcal{P}) \subseteq P$ satisfies $|V(\mathcal{P}) \cap J_a| \le 1$ for all $a$. Conversely, given any convex polygon $\mathcal{P}$ stabbing every $J_a$ with $V(\mathcal{P}) \subseteq P$ and $|V(\mathcal{P}) \cap J_a| \le 1$, picking $q_a$ to be the unique vertex in $V(\mathcal{P}) \cap J_a$ when nonempty and any point of $\mathcal{P} \cap J_a$ otherwise satisfies $\mathrm{CH}(\{q_1, \dots, q_N\}) = \mathcal{P}$. For `MaxAreaSPP`, allowing arbitrary simple (possibly non-convex) stabbing polygons with vertices in $P$ and at most one vertex per cluster yields the exact same maximum, because replacing a simple polygon $\mathcal{P}$ by $\mathrm{CH}(\mathcal{P})$ keeps $V(\mathrm{CH}(\mathcal{P})) \subseteq V(\mathcal{P})$, preserves stabbing of every cluster, and never decreases area.

---

## Main Theorem

**Theorem 1.** *Given a finite point set $P \subset \mathbb{Z}^2$ partitioned into pairwise disjoint, pairwise non-crossing clusters $\mathcal{J} = \{J_1, \dots, J_N\}$ such that each cluster $J_a$ is in strict convex position:*
1. *`MaxAreaSPP` is **strongly $\mathsf{NP}$-complete**.*
2. *`MaxPerSPP` is **strongly $\mathsf{NP}$-hard**.*

*Both results continue to hold when every cluster has cardinality at least $2$ (no singleton clusters) and all point coordinates are polynomially bounded integers.*

*(As noted by Löffler & van Kreveld (2010) and Díaz-Báñez et al. (`arXiv:1211.1490v3`, §1.2), membership of `MaxPerSPP` in $\mathsf{NP}$ is open because comparing a sum of Euclidean edge lengths against a rational threshold reduces to the open Sum-of-Square-Roots problem.)*

---

## Proof of Theorem 1

We give a single polynomial-time many-one reduction from `3-SAT` that simultaneously settles `MaxAreaSPP` and `MaxPerSPP` on the exact same family of non-crossing integer-coordinate clusters.

### 1. Construction

Let $\Phi$ be a `3-SAT` formula with $n \ge 1$ Boolean variables $x_1, \dots, x_n$ and $m \ge 1$ clauses $C_1, \dots, C_m$, each consisting of $3$ literals (repeated variables within a clause are allowed). Define the integer parameters:
$$
r := 2m + 2, \qquad S := 2nr + 2 = 4nm + 4n + 2, \qquad D_\varepsilon := 10{,}000\, n m r S^3, \qquad \varepsilon := \frac{1}{D_\varepsilon}.
$$
Note that $r$ is even with $\frac{3}{2} r = 3m + 3 > 3m$, and $4 \varepsilon^2 S^2 = \frac{4}{10^8 n^2 m^2 r^2 S^4} < \frac{1}{16}$. Define further:
$$
\Delta := \frac{\varepsilon}{4}, \qquad H := \frac{\varepsilon}{400}, \qquad \delta_h := \frac{H}{4m} = \frac{\varepsilon}{1600 m}, \qquad K := \lfloor \sqrt{400 m} \rfloor + 2.
$$
Because $K > \sqrt{400 m}$, we have
$$
\frac{\varepsilon}{4 K^2} < \frac{\varepsilon}{1600 m} = \delta_h.
$$
For each clause index $j \in \{1, \dots, m\}$, set
$$
h_j := H \cdot \frac{4m - 2j + 2}{4m}, \qquad h'_j := H \cdot \frac{4m - 2j + 1}{4m}, \qquad \alpha_j := \Delta - h_j, \qquad \beta_j := \Delta - h'_j.
$$
Then:
- $H = h_1 > h'_1 > h_2 > h'_2 > \dots > h_m > h'_m = H \cdot \frac{2m+1}{4m} > \frac{1}{2} H$, with uniform step $h_j - h'_j = h'_j - h_{j+1} = \delta_h$;
- $0 < \frac{99}{400}\varepsilon = \alpha_1 < \beta_1 < \alpha_2 < \beta_2 < \dots < \alpha_m < \beta_m < \frac{\varepsilon}{4} = \Delta$, with $\beta_j - \alpha_j = \alpha_{j+1} - \beta_j = \delta_h$.

We first define all points with exact rational coordinates in $\mathbb{Q}^2$ around the flat parabola $y = \varepsilon x^2$, and then clear denominators by a single polynomial integer factor.

1. **Frame clusters ($2S + 1$ singletons):** For each integer $t \in \{-S, \dots, S\}$, define the point $w_t := (t,\; \varepsilon t^2)$ and the singleton cluster $W_t := \{w_t\}$. Let $W_{\mathrm{pts}} := \{w_{-S}, \dots, w_S\}$ and $W := \mathrm{CH}(W_{\mathrm{pts}})$. The boundary $\partial W$ consists of the horizontal top edge $w_{-S} w_S$ on $y = \varepsilon S^2$ and the $2S$ lower chords $e_t := w_t w_{t+1}$ ($t = -S, \dots, S - 1$).

2. **Variable clusters ($n$ clusters of size $2$):** For each $i \in \{0, \dots, n - 1\}$ (representing variable $x_{i+1}$), set $L_i := -2nr + 4ri$. Observe that:
   - $L_0 = -2nr = -S + 2$,
   - $L_{n-1} + \frac{7}{2}r = 2nr - \frac{1}{2}r = S - 2 - \frac{1}{2}r \le S - 4$,
   - $L_{i+1} - \big(L_i + \frac{7}{2}r\big) = \frac{1}{2}r \ge 2$ for all $0 \le i \le n - 2$.

   Define the two spikes of variable cluster $V_i := \{T_i, F_i\}$ as the exact intersections of pairs of tangents to the parabola $y = \varepsilon x^2$:
   - $T_i := \big(L_i + r,\; \varepsilon L_i (L_i + 2r)\big)$, the intersection of the tangents to $y = \varepsilon x^2$ at $w_{L_i}$ and $w_{L_i + 2r}$;
   - $F_i := \big(L_i + \frac{5}{2}r,\; \varepsilon (L_i + \frac{3}{2}r)(L_i + \frac{7}{2}r)\big)$, the intersection of the tangents to $y = \varepsilon x^2$ at $w_{L_i + \frac{3}{2}r}$ and $w_{L_i + \frac{7}{2}r}$.

   Writing $c_i^T := L_i + r$ and $c_i^F := L_i + \frac{5}{2}r$, both spikes satisfy $y(v) = \varepsilon\big(x(v)^2 - r^2\big)$ (strictly below the parabola $y = \varepsilon x^2$). The tangent span $[L_i, L_i + 2r]$ of $T_i$ and the tangent span $[L_i + \frac{3}{2}r, L_i + \frac{7}{2}r]$ of $F_i$ overlap only on $[L_i + \frac{3}{2}r, L_i + 2r]$, leaving two disjoint *exclusive shadow* intervals of integer edge indices:
   - $\mathcal{E}_i^- := \{L_i + 1, \dots, L_i + \frac{3}{2}r - 1\}$ (inside $T_i$'s span, disjoint from $F_i$'s span; size $\frac{3}{2}r - 1 = 3m + 2 > 3m$),
   - $\mathcal{E}_i^+ := \{L_i + 2r + 1, \dots, L_i + \frac{7}{2}r - 1\}$ (inside $F_i$'s span, disjoint from $T_i$'s span; size $\frac{3}{2}r - 1 = 3m + 2 > 3m$).

   Intuitively, choosing $T_i$ encodes $x_{i+1} = \mathrm{TRUE}$ (shadowing all negative-literal slots in $\mathcal{E}_i^-$ and leaving all positive-literal slots in $\mathcal{E}_i^+$ exposed), while choosing $F_i$ encodes $x_{i+1} = \mathrm{FALSE}$ (shadowing $\mathcal{E}_i^+$ and leaving $\mathcal{E}_i^-$ exposed).

3. **Clause clusters ($m$ strictly nested clusters):** Assign each literal occurrence $\ell_{j, k}$ ($j \in \{1, \dots, m\}$, $k \in \{1, 2, 3\}$) a distinct integer edge index $t_{j, k}$:
   - if $\ell_{j, k} = x_{i+1}$ (positive), choose a distinct unused $t_{j, k} \in \mathcal{E}_i^+$;
   - if $\ell_{j, k} = \neg x_{i+1}$ (negative), choose a distinct unused $t_{j, k} \in \mathcal{E}_i^-$.

   For each clause $C_j$ ($j \in \{1, \dots, m\}$):
   - Define the three *gadget points* $G_j := \{p_{j, 1}, p_{j, 2}, p_{j, 3}\}$, where for $k \in \{1, 2, 3\}$ and $t = t_{j, k}$,
     $$
     p_{j, k} := \left(t + \frac{1}{2},\; \varepsilon\left(t + \frac{1}{2}\right)^2 + \alpha_j\right).
     $$
   - Set $X_j := S - \frac{j}{2m}$, and define the *dummy enclosure set* $D_j$ on the shifted parabola $y = \varepsilon x^2 + \beta_j$:
     $$
     D_j := \big\{(\pm X_j,\; \varepsilon X_j^2 + \beta_j)\big\} \cup \left\{\left(\frac{u}{K},\; \varepsilon\frac{u^2}{K^2} + \beta_j\right) : u \in \mathbb{Z},\; \left|\frac{u}{K}\right| < X_j\right\}.
     $$
   - Define the clause cluster $K_j := \operatorname{ext}\big(\mathrm{CH}(G_j \cup D_j)\big)$ (the extreme vertices of $\mathrm{CH}(G_j \cup D_j)$).

   *Verification that $G_j \subseteq K_j$:* Every point $(x, y) \in G_j \cup D_j$ satisfies $y \ge \varepsilon x^2 + \alpha_j$ (strictly for all points in $D_j$, since $\beta_j > \alpha_j$), and the three points of $G_j$ lie on the strictly convex parabola $y = \varepsilon x^2 + \alpha_j$ at distinct $x$-coordinates. Thus the tangent line to $y = \varepsilon x^2 + \alpha_j$ at each $p_{j, k}$ touches $G_j \cup D_j$ uniquely at $p_{j, k}$, so $G_j \subseteq \operatorname{ext}(\mathrm{CH}(G_j \cup D_j)) = K_j$.

4. **Polynomial size and integer scaling:** Let $\mathcal{J} := \{W_{-S}, \dots, W_S, V_0, \dots, V_{n-1}, K_1, \dots, K_m\}$. The number of clusters is $N = (2S + 1) + n + m = O(nm)$, and each $K_j$ has at most $3 + 2KS + 3 = O(n m^{3/2})$ points, giving $|P| = O(n m^{5/2})$ total points. Every coordinate denominator divides the common integer
   $$
   M := 3200\, m^2 K^2 D_\varepsilon = O(n^4 m^8).
   $$
   Multiplying every coordinate by $M$ maps $P$ into $\mathbb{Z}^2$ with every coordinate bounded in absolute value by $O(S^2 M) = O(n^6 m^{10})$ (polynomial value, $O(\log(nm))$ bits). Since uniform scaling multiplies areas by $M^2$ and perimeters by $M$ and preserves convex hulls, non-crossing, and strict convex position, we carry out the analysis in the unscaled rational coordinates $\mathbb{Q}^2$ and scale the final thresholds by $M^2$ and $M$.

---

### 2. Structural Lemmas

**Lemma 1 (Pairwise disjointness, strict convex position, and non-crossing).** *The clusters in $\mathcal{J}$ are pairwise disjoint, every cluster is in strict convex position, and every pair of distinct clusters in $\mathcal{J}$ is non-crossing (having at most $2$ cross-edges on $\partial\mathrm{CH}(J_a \cup J_b)$, even if collinear boundary points are counted).*

*Proof.*
- **Disjointness:** For every point $(x, y)$, inspect the parabolic offset $y - \varepsilon x^2$: it equals $0$ on $W_{\mathrm{pts}}$, $-\varepsilon r^2 < 0$ on $\bigcup_i V_i$ (all $2n$ spikes have distinct $x$-coordinates), $\alpha_j$ on $G_j$, and $\beta_j$ on $D_j$. Because the values $0$, $-\varepsilon r^2$, $\alpha_1, \dots, \alpha_m$, $\beta_1, \dots, \beta_m$ are pairwise distinct, all clusters are pairwise disjoint.
- **Strict convex position:** Every $W_t$ has size $1$, every $V_i$ has size $2$, and every $K_j = \operatorname{ext}(\mathrm{CH}(G_j \cup D_j))$ is the vertex set of a convex polygon.
- **Non-crossing:** Consider any two distinct clusters $J_a, J_b \in \mathcal{J}$:
  1. *Two clause clusters $K_j, K_{j'}$ with $1 \le j < j' \le m$:* We show $K_{j'} \subset \operatorname{int}(\mathrm{CH}(D_j)) \subseteq \operatorname{int}(\mathrm{CH}(K_j))$. Take any $p = (x, y) \in K_{j'}$.
     - *Horizontal bounds:* Every point of $D_{j'}$ has $|x| \le X_{j'} < X_j$, and every point of $G_{j'}$ has $|x| \le S - 2 < S - \frac{1}{2} \le X_{j'} < X_j$. Hence $x \in (-X_j, X_j)$.
     - *Top boundary:* The top edge of $\mathrm{CH}(D_j)$ is the horizontal segment $y = y_j := \varepsilon X_j^2 + \beta_j$ over $[-X_j, X_j]$. If $p \in D_{j'}$, then $y \le y_{j'} := \varepsilon X_{j'}^2 + \beta_{j'}$, and since $X_j - X_{j'} = \frac{j' - j}{2m} \ge \frac{1}{2m}$, $X_j + X_{j'} \ge 2S - 1$, $S = 4nm + 4n + 2$, and $\beta_{j'} - \beta_j < H = \frac{\varepsilon}{400}$,
       $$
       y_j - y_{j'} = \varepsilon(X_j - X_{j'})(X_j + X_{j'}) - (\beta_{j'} - \beta_j) > \varepsilon \cdot \frac{2S - 1}{2m} - \frac{\varepsilon}{400} > \varepsilon\left(4n - \frac{1}{400}\right) > 0.
       $$
       If $p \in G_{j'}$, then $|x| \le S - 2$, so $y = \varepsilon x^2 + \alpha_{j'} < \varepsilon(S - 2)^2 + \frac{\varepsilon}{4} < \varepsilon(S - 1)^2 < \varepsilon X_j^2 + \beta_j = y_j$. Thus $y < y_j$ strictly.
     - *Lower boundary:* The lower chain of $\mathrm{CH}(D_j)$ over $[-X_j, X_j]$ consists of chords joining consecutive points $(x_a, \varepsilon x_a^2 + \beta_j)$ and $(x_b, \varepsilon x_b^2 + \beta_j)$ with $0 < x_b - x_a \le \frac{1}{K}$. On $[x_a, x_b]$, the linear interpolant satisfies the exact identity
       $$
       y_{\mathrm{seg}}(x) = \varepsilon x^2 + \beta_j + \varepsilon(x - x_a)(x_b - x) \le \varepsilon x^2 + \beta_j + \frac{\varepsilon}{4 K^2} < \varepsilon x^2 + \beta_j + \delta_h = \varepsilon x^2 + \alpha_{j+1}.
       $$
       Since $j' \ge j + 1$, every $p \in K_{j'}$ satisfies $y \ge \varepsilon x^2 + \alpha_{j'} \ge \varepsilon x^2 + \alpha_{j+1} > y_{\mathrm{seg}}(x)$.

     Therefore $K_{j'} \subset \operatorname{int}(\mathrm{CH}(D_j)) \subseteq \operatorname{int}(\mathrm{CH}(K_j))$, whence $\partial\mathrm{CH}(K_j \cup K_{j'}) = \partial\mathrm{CH}(K_j)$ contains **$0$** cross-edges.
  2. *Variable cluster $V_i$ and clause cluster $K_j$:* Let $\bar{c}_i := L_i + \frac{7}{4}r$ and consider the tangent line $\tau_{\bar{c}_i} : y = \varepsilon(2 \bar{c}_i x - \bar{c}_i^2)$ to $y = \varepsilon x^2$ at $x = \bar{c}_i$. For every $(x, y) \in K_j$,
     $$
     y - \tau_{\bar{c}_i}(x) = (y - \varepsilon x^2) + \varepsilon(x - \bar{c}_i)^2 \ge \alpha_j > 0.
     $$
     For both $v \in \{T_i, F_i\}$, we have $x(v) = \bar{c}_i \pm \frac{3}{4}r$ and $y(v) = \varepsilon(x(v)^2 - r^2)$, so
     $$
     y(v) - \tau_{\bar{c}_i}(x(v)) = -\varepsilon r^2 + \varepsilon\left(\frac{3}{4}r\right)^2 = -\frac{7}{16}\varepsilon r^2 < 0.
     $$
     Thus $\tau_{\bar{c}_i}$ strictly separates $V_i$ from $K_j$, so $\partial\mathrm{CH}(V_i \cup K_j)$ crosses $\tau_{\bar{c}_i}$ exactly twice and has **$2$** cross-edges.
  3. *Two variable clusters $V_i, V_{i'}$ with $i < i'$:* Because $x(T_i) < x(F_i) = L_i + \frac{5}{2}r < L_i + \frac{7}{2}r + 1 < L_{i'} + r = x(T_{i'}) < x(F_{i'})$, the vertical line $x = L_i + \frac{7}{2}r + 1$ strictly separates $V_i$ from $V_{i'}$, yielding **$2$** cross-edges.
  4. *A singleton cluster $W_t = \{w_t\}$ and any other cluster $J$:* We have $w_t \notin \mathrm{CH}(J)$ for every $J \neq W_t$ (if $J = W_{t'}$ then $w_t \neq w_{t'}$; if $J = V_i$ then $\mathrm{CH}(V_i)$ lies strictly below $\tau_{\bar{c}_i}$ while $w_t$ lies on or above $\tau_{\bar{c}_i}$; if $J = K_j$ then $\mathrm{CH}(K_j) \subset \{y \ge \varepsilon x^2 + \alpha_j\}$ while $y(w_t) = \varepsilon t^2 < \varepsilon t^2 + \alpha_j$). Since $w_t$ is a single point strictly outside $\mathrm{CH}(J)$, even counting collinear boundary points, $w_t$ appears once on $\partial\mathrm{CH}(W_t \cup J)$ with at most **$2$** incident cross-edges. $\square$

---

**Lemma 2 (Exact tangent separation and independent edge decomposition).** *Let $S_{\mathrm{sel}} = W_{\mathrm{pts}} \cup \{v_0, \dots, v_{n-1}\} \cup \{q_1, \dots, q_m\}$ be any feasible selection with $v_i \in V_i$ and $q_j \in K_j$, and set $\mathcal{P} := \mathrm{CH}(S_{\mathrm{sel}})$. For each $i \in \{0, \dots, n - 1\}$, let $[a_i, b_i]$ be the tangent span of $v_i$ ($[L_i, L_i + 2r]$ if $v_i = T_i$; $[L_i + \frac{3}{2}r, L_i + \frac{7}{2}r]$ if $v_i = F_i$). Call an integer $t \in \{-S, \dots, S\}$ **unshadowed** if $t \notin \bigcup_{i=0}^{n-1} (a_i, b_i)$, and call a frame edge $e_t = w_t w_{t+1}$ **unshadowed** if $[t, t + 1] \not\subseteq [a_i, b_i]$ for all $i$. Then:*
1. *Every unshadowed $w_t$ and every $v_i$ is a vertex of $\mathcal{P}$; the top edge $w_{-S} w_S$ and the tangent edges $w_{a_i} v_i, v_i w_{b_i}$ ($i = 0, \dots, n - 1$) are all boundary edges of $\mathcal{P}$.*
2. *Every chosen clause point $q_j$ with $x(q_j) \in [a_i, b_i]$ for some $i$ lies in $\mathrm{CH}(\{w_{-S}, w_{a_i}, v_i, w_{b_i}, w_S\}) \subseteq \mathrm{CH}(W \cup \{v_i\})$, contributing $0$ to $\mathrm{Area}(\mathcal{P})$ and $\mathrm{Perim}(\mathcal{P})$.*
3. *Let $Q_t$ denote the set of chosen clause points $q_j$ lying strictly below the chord $e_t = w_t w_{t+1}$ of an unshadowed edge $e_t$ (so $x(q_j) \in (t, t+1)$ and $y(q_j) < y_{\mathrm{chord}, t}(x(q_j))$). Every chosen clause point $q_j$ not in any $Q_t$ lies inside $\mathrm{CH}(W \cup \{v_0, \dots, v_{n-1}\})$, and*
   $$
   \mathrm{Area}(\mathcal{P}) = \mathrm{Area}(W) + \sum_{i=0}^{n-1} G_{\mathrm{var}}^{\mathrm{area}}(v_i) + \sum_{t\text{ unshadowed}} \Delta A_t(Q_t),
   $$
   $$
   \mathrm{Perim}(\mathcal{P}) = \mathrm{Perim}(W) + \sum_{i=0}^{n-1} G_{\mathrm{var}}^{\mathrm{per}}(v_i) + \sum_{t\text{ unshadowed}} \Delta P_t(Q_t),
   $$
   *where $G_{\mathrm{var}}^{\mathrm{area}}(v_i) := \mathrm{Area}(\mathrm{CH}(W \cup \{v_i\})) - \mathrm{Area}(W)$, $G_{\mathrm{var}}^{\mathrm{per}}(v_i) := \mathrm{Perim}(\mathrm{CH}(W \cup \{v_i\})) - \mathrm{Perim}(W)$, $\Delta A_t(Q_t) := \mathrm{Area}(\mathrm{CH}(\{w_t, w_{t+1}\} \cup Q_t))$, $\Delta P_t(\emptyset) := 0$, and for $Q_t \neq \emptyset$, $\Delta P_t(Q_t) := \mathrm{Perim}(\mathrm{CH}(\{w_t, w_{t+1}\} \cup Q_t)) - 2|w_t w_{t+1}|$.*

*Proof.* For any unshadowed $t \in \{-S, \dots, S\}$, consider the affine functional of the tangent line $\tau_t$ to $y = \varepsilon x^2$ at $w_t$:
$$
\Phi_t(x, y) := y - \varepsilon(2tx - t^2) = (y - \varepsilon x^2) + \varepsilon(x - t)^2.
$$
We check $\Phi_t \ge 0$ on every point of $S_{\mathrm{sel}}$:
- For every $w_s \in W_{\mathrm{pts}}$: $\Phi_t(w_s) = \varepsilon(s - t)^2 \ge 0$, with equality iff $s = t$.
- For every $q_j \in K_j$: $y(q_j) > \varepsilon x(q_j)^2$, so $\Phi_t(q_j) > 0$ strictly.
- For every $v_i = (c_i, \varepsilon(c_i^2 - r^2))$ where $c_i := \frac{a_i + b_i}{2}$: since $t \notin (a_i, b_i)$, we have $|c_i - t| \ge r$, so
  $$
  \Phi_t(v_i) = -\varepsilon r^2 + \varepsilon(c_i - t)^2 \ge 0,
  $$
  with equality iff $t \in \{a_i, b_i\}$.

Thus $\tau_t$ is a supporting line of $\mathcal{P}$ for every unshadowed $t$, touching $S_{\mathrm{sel}}$ only at $\{w_t\}$ when $t \notin \bigcup_i \{a_i, b_i\}$, and only at $\{w_t, v_i\}$ when $t \in \{a_i, b_i\}$ (recall $b_i < a_{i+1}$, so the closed spans $[a_i, b_i]$ are pairwise disjoint). Hence every unshadowed $w_t$ and every $v_i$ is an extreme vertex of $\mathcal{P}$, and $w_{a_i} v_i, v_i w_{b_i}$ are boundary edges of $\mathcal{P}$.

For the top boundary, every $w_s \in W_{\mathrm{pts}}$ satisfies $y \le \varepsilon S^2$ (equality iff $s = \pm S$), every $v_i$ has $y(v_i) < \varepsilon x(v_i)^2 < \varepsilon S^2$, and every $q_j \in K_j$ has $y(q_j) \le \varepsilon X_j^2 + \beta_j < \varepsilon S^2$ (checked in the proof of Lemma 1 since $\varepsilon(S^2 - X_j^2) - \beta_j \ge \varepsilon\frac{2S - 1}{2m} - \frac{\varepsilon}{4} > 0$). Hence $y = \varepsilon S^2$ supports $\mathcal{P}$ along the top edge $w_{-S} w_S$.

Now take any $q_j = (x, y) \in K_j$. We have $x \in (-S, S)$ and $\varepsilon x^2 < y < \varepsilon S^2$. If $x \in [a_i, b_i]$, then $y > \varepsilon x^2 \ge \max(\tau_{a_i}(x), \tau_{b_i}(x))$ while $y < \varepsilon S^2$, so $q_j$ lies strictly inside $\mathrm{CH}(\{w_{-S}, w_{a_i}, v_i, w_{b_i}, w_S\}) \subseteq \mathrm{CH}(W \cup \{v_i\})$. Otherwise $x$ belongs to a unique unshadowed interval $[t, t + 1]$ (if $x = t$ is an integer, then $y > \varepsilon t^2 = y(w_t)$ and $y < \varepsilon S^2$, so $q_j \in W$). On $(t, t + 1)$, either $y \ge y_{\mathrm{chord}, t}(x)$ (so $q_j \in W$) or $y < y_{\mathrm{chord}, t}(x)$ (so $q_j \in Q_t$). Since the unshadowed vertices $w_t$ and the edges $w_{-S} w_S$, $w_{a_i} v_i$, $v_i w_{b_i}$ all lie on $\partial\mathcal{P}$, the region $\mathcal{P} \setminus W$ decomposes into pairwise interior-disjoint pieces: one V-shaped piece $\mathrm{CH}(W \cup \{v_i\}) \setminus W$ for each $i$, and one cap $\mathrm{CH}(\{w_t, w_{t+1}\} \cup Q_t)$ for each unshadowed edge $e_t$. Both the area and perimeter decompositions follow immediately. $\square$

---

**Lemma 3 (Exact single-edge bounds for Area and Perimeter).** *Fix any unshadowed frame edge $e_t = w_t w_{t+1}$ ($t \in \{-S, \dots, S - 1\}$), with slope $s_t := \varepsilon(2t + 1)$ and length $L_t := \sqrt{1 + s_t^2}$. For every point $q = (x, y) \in K_j$, associate the parameter $h(q) := h_j$ if $q \in G_j$ and $h(q) := h'_j$ if $q \in D_j \cap K_j$ (so $y = \varepsilon x^2 + \Delta - h(q)$ and $h(q) \in (\frac{1}{2}H, H]$). Let $Q_t \subseteq \bigcup_{j=1}^m K_j$ be any nonempty set of points lying strictly below chord $e_t$, ordered so that $h^{(1)} \ge h^{(2)} \ge \dots \ge h^{(k)}$ where $h^{(a)} = h(q^{(a)})$ and $k = |Q_t|$. Then:*
1. *(Area, $k = 1$): Writing $u := x(q^{(1)}) - (t + \frac{1}{2})$, we have $\Delta A_t(\{q^{(1)}\}) = \frac{1}{2}(h^{(1)} - \varepsilon u^2) \le \frac{1}{2} h^{(1)}$, with equality iff $u = 0$.*
2. *(Area, $k \ge 2$): $\Delta A_t(Q_t) < \sum_{a=1}^k \frac{1}{2} h^{(a)}$.*
3. *(Perimeter, single midpoint gadget point): If $Q_t = \{p_{j, \ell}\}$ (so $u = 0$ and $h(p_{j, \ell}) = h_j$), then*
   $$
   \Delta P_t(\{p_{j, \ell}\}) \ge 2 h_j^2 - 16 \varepsilon^2 S^2 H^2.
   $$
4. *(Perimeter, $k = 1$): $\Delta P_t(\{q^{(1)}\}) \le 2 (h^{(1)})^2$.*
5. *(Perimeter, $k \ge 2$): $\Delta P_t(Q_t) < \sum_{a=1}^k 2 (h^{(a)})^2$.*

*Proof.* For $x = t + \frac{1}{2} + u$ ($u \in [-\frac{1}{2}, \frac{1}{2}]$), the chord $e_t$ has equation $y_{\mathrm{chord}, t}(x) = \varepsilon(t + \frac{1}{2})^2 + s_t u + \frac{\varepsilon}{4}$, while $\varepsilon x^2 = \varepsilon(t + \frac{1}{2})^2 + s_t u + \varepsilon u^2$. Hence any point $q = (x, y)$ with $y = \varepsilon x^2 + \frac{\varepsilon}{4} - h$ has vertical depth below $e_t$ equal to
$$
d_v(q) := y_{\mathrm{chord}, t}(x) - y = h - \varepsilon u^2.
$$
Because $q \in Q_t$ lies strictly below $e_t$, we have $0 < d_v(q) \le h$ and $|u| < \sqrt{h / \varepsilon}$.

- **Part 1:** For a single point $q^{(1)}$, $\mathrm{CH}(\{w_t, w_{t+1}, q^{(1)}\})$ is a triangle of horizontal base-width $1$ and vertical height $d_v(q^{(1)}) = h^{(1)} - \varepsilon u^2$ from the chord $e_t$, so $\Delta A_t(\{q^{(1)}\}) = \frac{1}{2}(h^{(1)} - \varepsilon u^2) \le \frac{1}{2} h^{(1)}$, with equality iff $u = 0$.

- **Trapezoid containment (for Parts 2 and 5):** Let $h^* := h^{(1)}$ and $\eta := \sqrt{h^* / \varepsilon} \le \sqrt{H / \varepsilon} = \frac{1}{20}$. Consider the convex trapezoid $Z(h^*)$ with vertices $w_t$, $w_{t+1}$, and
  $$
  A := \big(t + \tfrac{1}{2} - \eta,\; y_{\mathrm{chord}, t}(t + \tfrac{1}{2} - \eta) - h^*\big), \qquad B := \big(t + \tfrac{1}{2} + \eta,\; y_{\mathrm{chord}, t}(t + \tfrac{1}{2} + \eta) - h^*\big).
  $$
  Every $q \in Q_t$ satisfies $|u(q)| \le \eta$ and $0 \le y_{\mathrm{chord}, t}(x(q)) - y(q) \le h^*$, so $Q_t$ lies inside the parallelogram spanned by the segment $AB$ and its vertical translate on $e_t$, which is contained in $Z(h^*)$. Hence $\mathrm{CH}(\{w_t, w_{t+1}\} \cup Q_t) \subseteq Z(h^*)$.

- **Part 2:** By inclusion monotonicity of area,
  $$
  \Delta A_t(Q_t) \le \mathrm{Area}(Z(h^*)) = \frac{1 + 2\eta}{2} h^* = \frac{1}{2} h^{(1)} + \eta h^{(1)} \le \frac{1}{2} h^{(1)} + \frac{1}{20} h^{(1)}.
  $$
  Since $k \ge 2$ and $h^{(2)} > \frac{1}{2} H \ge \frac{1}{2} h^{(1)}$, we have $\frac{1}{2} h^{(2)} > \frac{1}{4} h^{(1)} > \frac{1}{20} h^{(1)}$, so $\Delta A_t(Q_t) < \frac{1}{2} h^{(1)} + \frac{1}{2} h^{(2)} \le \sum_{a=1}^k \frac{1}{2} h^{(a)}$.

- **Part 3:** For $q = p_{j, \ell}$ ($u = 0$, $d_v = h_j$), let $X := |w_t q|$ and $Y := |q w_{t+1}|$. Then $X^2 = \frac{1}{4} L_t^2 - s_t h_j + h_j^2$ and $Y^2 = \frac{1}{4} L_t^2 + s_t h_j + h_j^2$, so $X^2 + Y^2 = \frac{1}{2} L_t^2 + 2 h_j^2$ and
  $$
  4 X^2 Y^2 = \left(\frac{1}{2} L_t^2 + 2 h_j^2\right)^2 - 4 s_t^2 h_j^2 = \frac{1}{4} L_t^4 + 2(1 - s_t^2) h_j^2 + 4 h_j^4,
  $$
  using $L_t^2 - 2 s_t^2 = 1 - s_t^2$. Because $|s_t| \le 2\varepsilon S < \frac{1}{4} < 1$, we have $0 < \frac{1 - s_t^2}{L_t^2} < 1$, so
  $$
  \left(\frac{1}{2} L_t^2 + \frac{2(1 - s_t^2)}{L_t^2} h_j^2\right)^2 = \frac{1}{4} L_t^4 + 2(1 - s_t^2) h_j^2 + \frac{4(1 - s_t^2)^2}{L_t^4} h_j^4 \le 4 X^2 Y^2,
  $$
  yielding $2 X Y \ge \frac{1}{2} L_t^2 + \frac{2(1 - s_t^2)}{L_t^2} h_j^2$. Adding $X^2 + Y^2$ gives
  $$
  (X + Y)^2 \ge L_t^2 + 2 h_j^2 \left(1 + \frac{1 - s_t^2}{1 + s_t^2}\right) = L_t^2 + \frac{4 h_j^2}{L_t^2}.
  $$
  By Part 4 (proved independently below), $X + Y \le L_t + 2 h_j^2$, so $X + Y + L_t \le 2(L_t + h_j^2)$. Hence
  $$
  \Delta P_t(\{p_{j, \ell}\}) = \frac{(X + Y)^2 - L_t^2}{X + Y + L_t} \ge \frac{2 h_j^2}{L_t^2(L_t + h_j^2)}.
  $$
  Since $s_t^2 \le 4\varepsilon^2 S^2 \le \frac{1}{16}$ and $h_j^2 \le \varepsilon^2 \le \varepsilon^2 S^2$, we have $L_t^2 \le 1 + 4\varepsilon^2 S^2$ and $L_t + h_j^2 \le 1 + \frac{1}{2} s_t^2 + h_j^2 \le 1 + 3\varepsilon^2 S^2$, so $L_t^2(L_t + h_j^2) \le 1 + 7\varepsilon^2 S^2 + 12\varepsilon^4 S^4 \le 1 + 8\varepsilon^2 S^2$. Using $\frac{1}{1 + \gamma} \ge 1 - \gamma$ for $\gamma \ge 0$,
  $$
  \Delta P_t(\{p_{j, \ell}\}) \ge 2 h_j^2 (1 - 8\varepsilon^2 S^2) \ge 2 h_j^2 - 16 \varepsilon^2 S^2 H^2.
  $$

- **Part 4:** For any single point $q^{(1)}$ with offset $u$, parameter $h = h^{(1)} \le H = \frac{\varepsilon}{400}$, and vertical depth $d_v = h - \varepsilon u^2 \in (0, h]$, set $a_1 := \frac{1}{2} + u > 0$ and $a_2 := \frac{1}{2} - u > 0$ (so $a_1 + a_2 = 1$ and $a_1 a_2 = \frac{1}{4} - u^2$). Then $|w_t q^{(1)}|^2 = a_1^2 L_t^2 - 2 a_1 s_t d_v + d_v^2$ and $|q^{(1)} w_{t+1}|^2 = a_2^2 L_t^2 + 2 a_2 s_t d_v + d_v^2$. Applying $\sqrt{U + V} \le \sqrt{U} + \frac{V}{2\sqrt{U}}$ (valid for all $U > 0, U + V \ge 0$) with $U = a_1^2 L_t^2$ and $U = a_2^2 L_t^2$, the linear $\pm \frac{s_t d_v}{L_t}$ terms cancel identically:
  $$
  \Delta P_t(\{q^{(1)}\}) = |w_t q^{(1)}| + |q^{(1)} w_{t+1}| - L_t \le \frac{d_v^2}{2 L_t}\left(\frac{1}{a_1} + \frac{1}{a_2}\right) = \frac{2(h - \varepsilon u^2)^2}{(1 - 4 u^2) L_t}.
  $$
  Write $z := \frac{\varepsilon u^2}{h} \in [0, 1)$. Then $4 u^2 = \frac{4h}{\varepsilon} z \le \frac{1}{100} z$, whereas $(1 - z)^2 = 1 - 2z + z^2 \le 1 - z \le 1 - 4 u^2$ (since $z^2 \le z$). Because $L_t \ge 1$, this yields $\Delta P_t(\{q^{(1)}\}) \le 2 h^2$.

- **Part 5:** By inclusion monotonicity of convex-polygon perimeter, $\mathrm{CH}(\{w_t, w_{t+1}\} \cup Q_t) \subseteq Z(h^*)$ gives $\Delta P_t(Q_t) \le |w_t A| + |AB| + |B w_{t+1}| - L_t$. Setting $a := \frac{1}{2} - \eta \ge \frac{9}{20}$, we have $|AB| = 2\eta L_t = (1 - 2a) L_t$, $|w_t A|^2 = a^2 L_t^2 - 2 a s_t h^* + (h^*)^2$, and $|B w_{t+1}|^2 = a^2 L_t^2 + 2 a s_t h^* + (h^*)^2$. Applying $\sqrt{U + V} \le \sqrt{U} + \frac{V}{2\sqrt{U}}$ again cancels the $\pm \frac{s_t h^*}{L_t}$ terms identically:
  $$
  \Delta P_t(Q_t) \le |w_t A| + |B w_{t+1}| - 2 a L_t \le \frac{(h^*)^2}{a L_t} \le \frac{2 (h^{(1)})^2}{1 - 2\eta} \le \frac{20}{9} (h^{(1)})^2.
  $$
  Because $k \ge 2$ and $h^{(2)} > \frac{1}{2} H \ge \frac{1}{2} h^{(1)}$, we have $2(h^{(2)})^2 > \frac{1}{2}(h^{(1)})^2 > \frac{2}{9}(h^{(1)})^2$, and therefore $\Delta P_t(Q_t) < 2(h^{(1)})^2 + 2(h^{(2)})^2 \le \sum_{a=1}^k 2(h^{(a)})^2$. $\square$

---

**Lemma 4 (Exact frame and variable-spike values).**
1. *(Area):* $\mathrm{Area}(W) = \varepsilon \frac{4 S^3 - S}{3}$, and for every variable spike $v_i \in \{T_i, F_i\}$ ($i = 0, \dots, n - 1$),
   $$
   G_{\mathrm{var}}^{\mathrm{area}}(v_i) = \varepsilon \cdot \frac{2 r^3 + r}{3}.
   $$
2. *(Perimeter):* Setting $W_{\mathrm{rat}} := 4S + \frac{\varepsilon^2 S(4S^2 - 1)}{3}$ and $G_{\mathrm{var}}^{\mathrm{rat}} := \frac{\varepsilon^2 r(8r^2 + 1)}{3}$, we have
   $$
   W_{\mathrm{rat}} - 4 \varepsilon^4 S^5 \le \mathrm{Perim}(W) \le W_{\mathrm{rat}},
   $$
   and for every variable spike $v_i \in \{T_i, F_i\}$ ($i = 0, \dots, n - 1$),
   $$
   G_{\mathrm{var}}^{\mathrm{rat}} - 4 \varepsilon^4 r S^4 \le G_{\mathrm{var}}^{\mathrm{per}}(v_i) \le G_{\mathrm{var}}^{\mathrm{rat}} + 4 \varepsilon^4 r S^4.
   $$

*Proof.*
- **Part 1 (Area):** The region $W$ lies below $y = \varepsilon S^2$ and above the $2S$ chords $w_t w_{t+1}$ ($t = -S, \dots, S - 1$), so
  $$
  \mathrm{Area}(W) = 2\varepsilon S^3 - \sum_{t=-S}^{S-1} \varepsilon\frac{t^2 + (t+1)^2}{2} = 2\varepsilon S^3 - \varepsilon\left(S^2 + 2\sum_{t=1}^{S-1} t^2\right) = 2\varepsilon S^3 - \varepsilon\left(S^2 + \frac{(S-1)S(2S-1)}{3}\right) = \varepsilon\frac{4S^3 - S}{3}.
  $$
  For any variable spike $v_i = (c, \varepsilon(c^2 - r^2))$ spanning $[c - r, c + r]$, the area-preserving shear $(x, y) \mapsto (x - (c - r),\; y - 2\varepsilon(c - r)x + \varepsilon(c - r)^2)$ (Jacobian determinant $1$) maps $y = \varepsilon x^2$ to itself and sends $(w_{c-r}, \dots, w_{c+r}, v_i)$ to $(w_0, \dots, w_{2r}, (r, 0))$. The triangle $\triangle(w_0, (r, 0), w_{2r})$ has area $\frac{1}{2} \cdot r \cdot 4\varepsilon r^2 = 2\varepsilon r^3$, while the polygonal region between segment $w_0 w_{2r}$ and chain $w_0 w_1 \dots w_{2r}$ has area
  $$
  \frac{1}{2}(2r)(4\varepsilon r^2) - \sum_{u=0}^{2r-1} \varepsilon\frac{u^2 + (u+1)^2}{2} = 4\varepsilon r^3 - \varepsilon\left(2r^2 + \frac{(2r-1)(2r)(4r-1)}{6}\right) = \varepsilon\frac{4r^3 - r}{3}.
  $$
  Subtracting gives $G_{\mathrm{var}}^{\mathrm{area}}(v_i) = 2\varepsilon r^3 - \varepsilon\frac{4r^3 - r}{3} = \varepsilon\frac{2r^3 + r}{3}$, completely independent of $c$.

- **Part 2 (Perimeter):** For every $z \in [0, 1]$, we have $1 + \frac{1}{2}z - \frac{1}{8}z^2 > 0$, $(1 + \frac{1}{2}z)^2 = 1 + z + \frac{1}{4}z^2 \ge 1 + z$, and $(1 + \frac{1}{2}z - \frac{1}{8}z^2)^2 = 1 + z - \frac{z^3(8-z)}{64} \le 1 + z$, giving the elementary sandwich
  $$
  1 + \frac{1}{2}z - \frac{1}{8}z^2 \le \sqrt{1 + z} \le 1 + \frac{1}{2}z \qquad (z \in [0, 1]).
  $$
  For $W$, the top edge $w_{-S} w_S$ has length $2S$ and each lower edge $e_t$ ($t = -S, \dots, S - 1$) has length $\sqrt{1 + z_t}$ with $z_t := \varepsilon^2(2t + 1)^2 < 4\varepsilon^2 S^2 < 1$. Using $\sum_{t=-S}^{S-1} (2t + 1)^2 = 2\sum_{k=1}^S (2k - 1)^2 = \frac{2S(4S^2 - 1)}{3}$, summing the sandwich over $2S$ terms yields
  $$
  W_{\mathrm{rat}} - 2S \cdot \frac{1}{8}(4\varepsilon^2 S^2)^2 \le \mathrm{Perim}(W) \le W_{\mathrm{rat}},
  $$
  where $2S \cdot \frac{1}{8}(4\varepsilon^2 S^2)^2 = 4\varepsilon^4 S^5$.

  For a variable spike $v_i = (c, \varepsilon(c^2 - r^2))$ spanning $[c - r, c + r] \subseteq [-S, S]$, direct algebra gives
  $$
  |w_{c-r} v_i| = r\sqrt{1 + 4\varepsilon^2(c - r)^2}, \qquad |v_i w_{c+r}| = r\sqrt{1 + 4\varepsilon^2(c + r)^2}, \qquad |w_{c+u} w_{c+u+1}| = \sqrt{1 + \varepsilon^2(2c + 2u + 1)^2}
  $$
  for $u \in \{-r, \dots, r - 1\}$. Every argument $z$ under a square root lies in $[0, 4\varepsilon^2 S^2] \subset [0, 1]$. Summing the leading $1 + \frac{1}{2}z$ terms, the $c^2$ and $c$ terms cancel identically:
  $$
  r\big(1 + 2\varepsilon^2(c - r)^2\big) + r\big(1 + 2\varepsilon^2(c + r)^2\big) - \sum_{u=-r}^{r-1} \left(1 + \frac{1}{2}\varepsilon^2(2c + 2u + 1)^2\right)
  $$
  $$
  = 4\varepsilon^2 r(c^2 + r^2) - \frac{\varepsilon^2}{2}\left(8r c^2 + \frac{2r(4r^2 - 1)}{3}\right) = \frac{\varepsilon^2 r(8r^2 + 1)}{3} = G_{\mathrm{var}}^{\mathrm{rat}}.
  $$
  The negative error from the two tangent edges is at least $-\frac{1}{8}(2r)(4\varepsilon^2 S^2)^2 = -4\varepsilon^4 r S^4$, and the positive error from subtracting the $2r$ replaced edges is at most $+\frac{1}{8}(2r)(4\varepsilon^2 S^2)^2 = +4\varepsilon^4 r S^4$. $\square$

---

### 3. Reduction Equivalence (SAT $\iff$ Optimal Value $\ge \tau$)

Define the two exact rational thresholds (computable in polynomial time with zero square roots):
$$
\tau_{\mathrm{area}} := \varepsilon\frac{4S^3 - S}{3} + n\varepsilon\frac{2r^3 + r}{3} + \frac{1}{2}\sum_{j=1}^m h_j \in \mathbb{Q},
$$
$$
\tau_{\mathrm{per}} := W_{\mathrm{rat}} + n G_{\mathrm{var}}^{\mathrm{rat}} + \sum_{j=1}^m 2 h_j^2 - \frac{H^2}{4m} \in \mathbb{Q}.
$$

#### Direction ($\Rightarrow$): $\Phi$ is satisfiable

Let $\sigma : \{x_1, \dots, x_n\} \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$ satisfy every clause $C_j$. For each $i \in \{0, \dots, n - 1\}$, choose $v_i := T_i$ if $\sigma(x_{i+1}) = \mathrm{TRUE}$ and $v_i := F_i$ if $\sigma(x_{i+1}) = \mathrm{FALSE}$. For each clause $C_j$ ($j = 1, \dots, m$), pick a literal $\ell_{j, k}$ satisfied by $\sigma$, and choose its gadget point $q_j := p_{j, k} \in G_j \subseteq K_j$. By construction, the edge $e_{t_{j, k}}$ lies in the exclusive shadow of the *unchosen* spike of its variable, so $e_{t_{j, k}}$ is unshadowed; moreover, all $3m$ literal occurrences occupy distinct edges, so every $Q_t$ has size at most $1$, with $Q_{t_{j, k}} = \{p_{j, k}\}$ (at midpoint $u = 0$, depth $h_j$).

- **Area:** By Lemmas 2, 3(1), and 4(1),
  $$
  \mathrm{Area}(\mathcal{P}) = \varepsilon\frac{4S^3 - S}{3} + n\varepsilon\frac{2r^3 + r}{3} + \sum_{j=1}^m \frac{1}{2} h_j = \tau_{\mathrm{area}}.
  $$
- **Perimeter:** By Lemmas 2, 3(3), and 4(2),
  $$
  \mathrm{Perim}(\mathcal{P}) \ge \big(W_{\mathrm{rat}} - 4\varepsilon^4 S^5\big) + n\big(G_{\mathrm{var}}^{\mathrm{rat}} - 4\varepsilon^4 r S^4\big) + \sum_{j=1}^m \big(2 h_j^2 - 16\varepsilon^2 S^2 H^2\big)
  $$
  $$
  = \tau_{\mathrm{per}} + \frac{H^2}{4m} - \Big(4\varepsilon^4 S^5 + 4 n \varepsilon^4 r S^4 + 16 m \varepsilon^2 S^2 H^2\Big).
  $$
  Using $D_\varepsilon = 10{,}000\, n m r S^3$, $H = \frac{\varepsilon}{400}$, $\frac{H^2}{4m} = \frac{\varepsilon^2}{640{,}000 m}$, and $n, m \ge 1, r \ge 4, S \ge 10$:
  - $4\varepsilon^4 S^5 = \frac{4}{10^8 n^2 m^2 r^2 S}\varepsilon^2 < \frac{1}{100}\cdot\frac{H^2}{4m}$,
  - $4 n \varepsilon^4 r S^4 = \frac{4}{10^8 n m^2 r S^2}\varepsilon^2 < \frac{1}{100}\cdot\frac{H^2}{4m}$,
  - $16 m \varepsilon^2 S^2 H^2 = \frac{16}{10^8 n^2 m r^2 S^4} H^2 < \frac{1}{100}\cdot\frac{H^2}{4m}$.

  Hence $\mathrm{Perim}(\mathcal{P}) > \tau_{\mathrm{per}}$.

#### Direction ($\Leftarrow$): $\Phi$ is unsatisfiable

Let $S_{\mathrm{sel}} = W_{\mathrm{pts}} \cup \{v_0, \dots, v_{n-1}\} \cup \{q_1, \dots, q_m\}$ be *any* feasible selection, with $\mathcal{P} = \mathrm{CH}(S_{\mathrm{sel}})$. Define the truth assignment $\sigma(x_{i+1}) := \mathrm{TRUE}$ if $v_i = T_i$ and $\mathrm{FALSE}$ if $v_i = F_i$. Because $\Phi$ is unsatisfiable, some clause $C_{j_0}$ ($j_0 \in \{1, \dots, m\}$) has all three literals falsified by $\sigma$. Hence all three gadget points $p_{j_0, 1}, p_{j_0, 2}, p_{j_0, 3} \in G_{j_0}$ lie inside the tangent spans $[a_i, b_i]$ of the chosen variable spikes $v_i$, and therefore contribute $0$ by Lemma 2(2). Thus, if $q_{j_0}$ appears in any unshadowed edge set $Q_t$, we must have $q_{j_0} \in D_{j_0} \cap K_{j_0}$, whence $h(q_{j_0}) = h'_{j_0} = h_{j_0} - \delta_h$. Every other clause $j \neq j_0$ has $h(q_j) \le h_j$.

- **Area:** Applying Lemmas 2, 3(1)–(2), and 4(1) across all unshadowed edges $e_t$:
  $$
  \sum_{t\text{ unshadowed}} \Delta A_t(Q_t) \le \sum_{j=1}^m \frac{1}{2} h(q_j) \cdot \mathbf{1}[q_j \in \textstyle\bigcup_t Q_t] \le \frac{1}{2} h'_{j_0} + \sum_{j \neq j_0} \frac{1}{2} h_j = \left(\sum_{j=1}^m \frac{1}{2} h_j\right) - \frac{1}{2}\delta_h,
  $$
  so $\mathrm{Area}(\mathcal{P}) \le \tau_{\mathrm{area}} - \frac{1}{2}\delta_h < \tau_{\mathrm{area}}$.

- **Perimeter:** Applying Lemmas 2, 3(4)–(5), and 4(2) across all unshadowed edges $e_t$, and noting that
  $$
  2 h_{j_0}^2 - 2 (h'_{j_0})^2 = 2(h_{j_0} + h'_{j_0})\delta_h > 2 \cdot H \cdot \frac{H}{4m} = \frac{H^2}{2m},
  $$
  we obtain
  $$
  \sum_{t\text{ unshadowed}} \Delta P_t(Q_t) \le 2(h'_{j_0})^2 + \sum_{j \neq j_0} 2 h_j^2 < \left(\sum_{j=1}^m 2 h_j^2\right) - \frac{H^2}{2m}.
  $$
  Adding the upper bounds from Lemma 4(2) gives
  $$
  \mathrm{Perim}(\mathcal{P}) < W_{\mathrm{rat}} + n\big(G_{\mathrm{var}}^{\mathrm{rat}} + 4\varepsilon^4 r S^4\big) + \left(\sum_{j=1}^m 2 h_j^2\right) - \frac{H^2}{2m} = \tau_{\mathrm{per}} - \frac{H^2}{4m} + 4 n \varepsilon^4 r S^4 < \tau_{\mathrm{per}},
  $$
  since $4 n \varepsilon^4 r S^4 < \frac{1}{100}\cdot\frac{H^2}{4m}$.

### 4. Membership in $\mathsf{NP}$ for `MaxAreaSPP` and Elimination of Singletons

- **$\mathsf{NP}$-completeness of `MaxAreaSPP`:** Given rational/integer clusters $\mathcal{J}$ and a rational threshold $\tau$, a certificate is a tuple $(q_1, \dots, q_N) \in \prod_{a=1}^N J_a$. Its convex hull $\mathcal{P} = \mathrm{CH}(\{q_1, \dots, q_N\})$ and twice its area $2\,\mathrm{Area}(\mathcal{P}) = \left|\sum_k (x_k y_{k+1} - x_{k+1} y_k)\right|$ are computed in polynomial time using exact integer arithmetic, and compared against $2\tau$. Thus `MaxAreaSPP` is in $\mathsf{NP}$, and hence strongly $\mathsf{NP}$-complete; `MaxPerSPP` is strongly $\mathsf{NP}$-hard.
- **Eliminating singleton clusters (every cluster of size $\ge 2$):** Replace each singleton frame cluster $W_t = \{w_t\}$ ($t \in \{-S, \dots, S\}$) by the $2$-point segment $W'_t := \{w_t, w'_t\}$, where
  $$
  w'_t := \left(t,\; \varepsilon t^2 + \frac{\alpha_1}{2}\right) \quad (|t| < S), \qquad w'_{\pm S} := \left(\pm\left(S - \frac{\alpha_1}{4\varepsilon S}\right),\; \varepsilon S^2\right).
  $$
  (Scaling by $4 S M$ keeps all coordinates polynomially bounded integers.) Then:
  1. Every $w'_t$ lies in $W$: for $|t| < S$, $w'_t$ lies on the vertical segment from $w_t$ to the midpoint $(t, \varepsilon t^2 + \varepsilon)$ of $w_{t-1} w_{t+1} \subset W$ (as $\frac{1}{2}\alpha_1 < \frac{\varepsilon}{8} < \varepsilon$); for $t = \pm S$, $0 < \frac{\alpha_1}{4\varepsilon S} < \frac{1}{16S} < S$, so $w'_{\pm S}$ lies on the top edge $w_{-S} w_S$ of $W$.
  2. Pairwise non-crossing is preserved: the $2S + 1$ segments $W'_t$ lie in pairwise disjoint vertical strips around $x = t$ (separated by the vertical lines $x = t + \frac{1}{2}$); each $W'_t$ lies on or above $\tau_{\bar{c}_i}$ while $V_i$ lies strictly below $\tau_{\bar{c}_i}$ (where $\bar{c}_i = L_i + \frac{7}{4}r$ as in Lemma 1(2), so a slight downward parallel shift of $\tau_{\bar{c}_i}$ strictly separates $W'_t$ from $V_i$); and each $W'_t$ lies strictly below the shifted tangent line $\ell_t : y = \varepsilon(2tx - t^2) + \frac{3}{4}\alpha_1$ (for $t = \pm S$, $\ell_{\pm S}(x(w'_{\pm S})) = \varepsilon S^2 + \frac{1}{4}\alpha_1 > \varepsilon S^2 = y(w'_{\pm S})$), whereas every $(x, y) \in \bigcup_{j=1}^m K_j$ satisfies $y - \ell_t(x) \ge \alpha_1 - \frac{3}{4}\alpha_1 = \frac{1}{4}\alpha_1 > 0$, strictly separating $W'_t$ from every $K_j$.
  3. Neither optimal value changes: given any selection $S_{\mathrm{sel}}$ using some points $w'_t$, simultaneously replacing every $w'_t$ by $w_t$ yields a selection $\widetilde{S}_{\mathrm{sel}}$ whose hull contains $W$ and therefore contains every $w'_t \in W$, whence $\mathrm{CH}(S_{\mathrm{sel}}) \subseteq \mathrm{CH}(\widetilde{S}_{\mathrm{sel}})$ and both Area and Perimeter can only increase or stay equal. $\square$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/diaz-banez-1211.1490-max-stab-noncross-clusters/verify.py
```
Pure-integer, zero-float, zero-`/` verifier that constructs the exact integer-coordinate reduction (both with singleton frame clusters and with size-$\ge 2$ frame clusters), checks pairwise disjointness, strict convex position, and the non-crossing property ($\le 2$ cross-edges under both extreme-vertex and all-boundary convex hulls) across all cluster pairs, checks the Exact Tangent Separation Lemma on all variable assignments, runs unconstrained raw brute force over all outside-$W$ point combinations on 1-variable ($m = 2$) and 2-variable ($m = 1$) SAT/UNSAT instances (both singleton-frame and size-$\ge 2$ variants), verifies literal SAT witness hulls directly on every satisfiable instance, and verifies exact area and exact `isqrt`-interval perimeter separation across SAT and UNSAT 3-SAT instances on $n = 1, 2, 3$ variables. Exits `0` and prints `PASS`.
