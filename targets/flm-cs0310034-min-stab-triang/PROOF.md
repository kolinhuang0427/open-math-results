# Strong $\mathsf{NP}$-Completeness of Minimum General Crossing Number Triangulation (`Cr-\Delta(P)`)

## 1. Problem Definition and Main Theorem

Following Fekete, Lübbecke, and Meijer (*Minimizing the Stabbing Number of Matchings, Trees, and Triangulations*, `arXiv:cs/0310034v3` / *SODA 2004* / *Discrete & Computational Geometry* **40**(4):595–621, 2008, `doi:10.1007/s00454-008-9114-6`, §2 p. 4 & §6 p. 23; and *The Open Problems Project*, `TOPP Problem 20`):

- Let $P \subset \mathbb{Z}^2$ be a finite set of points in the plane (not all collinear). A **triangulation** $T$ of $P$ is a maximal set of pairwise non-crossing closed line segments (edges) with endpoints in $P$ containing no point of $P$ in their relative interior; $T$ partitions $\mathrm{conv}(P)$ into empty triangles with vertices in $P$.
- For any straight line $\ell \subset \mathbb{R}^2$, the **crossing number** $\mathrm{cross}(\ell, T)$ is the number of connected components of $\bigcup_{e \in T} (e \cap \ell)$. The **crossing number** of $T$ is
  $$\mathrm{Cr}(T) \;:=\; \max_{\ell \subset \mathbb{R}^2} \mathrm{cross}(\ell, T),$$
  and the **minimum general crossing number of a triangulation of $P$** is $\mathrm{Cr}\text{-}\Delta(P) := \min_{T} \mathrm{Cr}(T)$.

**Fact 1 (Avoidance Reduction).** *For every finite point set $P \subset \mathbb{R}^2$ and every triangulation $T$ of $P$, $\mathrm{Cr}(T) = \max_{\ell \cap P = \emptyset} |\{e \in T : e \cap \ell \neq \emptyset\}|$. Furthermore, if a line $\ell$ avoiding $P$ intersects the interior of $\mathrm{conv}(P)$, then $\mathrm{cross}(\ell, T) = \#\Delta(\ell, T) + 1$, where $\#\Delta(\ell, T)$ is the number of triangles of $T$ whose interior intersects $\ell$.*

*Proof.* Let $\ell$ be any line intersecting $T$, and suppose $\ell \cap P \neq \emptyset$. If $\ell$ lies along a supporting line of $\mathrm{conv}(P)$, then $\bigcup_{e \in T} (e \cap \ell)$ is a single connected segment (or single point), giving $\mathrm{cross}(\ell, T) = 1 \le \mathrm{cross}(\ell', T)$ for any interior line $\ell'$. Otherwise $\ell$ separates $\mathrm{conv}(P)$ into two nonempty open half-planes $H^+, H^-$. Shift $\ell$ by an infinitesimal $\varepsilon > 0$ into $H^+$ to obtain a parallel line $\ell^+$ avoiding $P$. Every edge $e \in T$ that properly crosses $\ell$ still crosses $\ell^+$, and each connected component $C$ of $\bigcup_{e \in T}(e \cap \ell)$ contained in $\ell$ contains at least one vertex $v \in P \cap \ell$ (not an exterior hull vertex on the $H^-$ side only) that is incident to at least one edge $e_C \in T$ entering $H^+$; these edges $e_C$ are distinct for distinct components $C$ because an edge entering $H^+$ has only one endpoint on $\ell$. Hence $\mathrm{cross}(\ell^+, T) \ge \mathrm{cross}(\ell, T)$. For any $\ell$ avoiding $P$ that enters the interior of $\mathrm{conv}(P)$, the segment $\ell \cap \mathrm{conv}(P)$ crosses the interiors of $t = \#\Delta(\ell, T)$ triangles in sequence, bounded by $t + 1$ edges of $T$. $\square$

In `cs/0310034v3` Theorem 5, Fekete, Lübbecke, and Meijer proved strong $\mathsf{NP}$-completeness of the *axis-parallel* restriction $\mathrm{Cr}\text{-}\Delta_2(P)$, and left the general crossing number $\mathrm{Cr}\text{-}\Delta(P)$ open (§6, p. 23: *"We were not able to extend our $\mathcal{NP}$-hardness proof to the case of finding a triangulation of minimum general crossing number"*).

**Theorem 1 (Strong $\mathsf{NP}$-Completeness of `Cr-\Delta(P)`).** *Given a finite integer point set $P \subset \mathbb{Z}^2$ and an integer $K^*$, deciding whether $\mathrm{Cr}\text{-}\Delta(P) \le K^*$ is **strongly $\mathsf{NP}$-complete**.*

*Scope remark.* Theorem 1 settles the general crossing-number triangulation problem (`Cr-\Delta(P)`) of `cs/0310034v3` §6 and `TOPP Problem 20` unconditionally with polynomial integer coordinates. The edge-stabbing variant `St-\Delta(P)` (where lines through vertices count all incident edges individually), the restriction of `Cr-\Delta(P)` to points in general position (no three collinear), and constant-factor approximation algorithms for `Cr-\Delta(P)` / `St-\Delta(P)` are not addressed here and remain open.

---

## 2. Preliminaries: $\mathsf{NP}$-Membership and `(3, B2)-SAT`

**Proposition 1 ($\mathsf{NP}$-Membership).** *Deciding $\mathrm{Cr}\text{-}\Delta(P) \le K^*$ is in $\mathsf{NP}$.*

*Proof.* Given a candidate triangulation $T$ ($|T| \le 3|P| - 6$), validity of $T$ (non-crossing, no interior vertices on edges, exact Euler count $|T| = 3|P| - 3 - h_{\mathrm{hull}}$) is checked in polynomial time via exact integer orientation tests. By Fact 1 and point-line duality, every combinatorial partition of $P$ induced by a line avoiding $P$ is realized by an infinitesimal perturbation of a line through two points of $P$ (at most $O(|P|^2)$ distinct lines, each with $O(|P|)$ collinear split perturbations), so $\mathrm{Cr}(T)$ is computed in $O(|P|^3)$ exact integer time (indeed $O(|P|^2 \log |P|)$ via radial sweep). $\square$

**Proposition 2 (`(3, B2)-SAT` is $\mathsf{NP}$-Complete).** *Satisfiability of CNF formulas $\Phi$ in which every clause has $2$ or $3$ distinct literals and every variable appears at most twice positively and at most once negatively (`(3, B2)-SAT`) is $\mathsf{NP}$-complete.*

*Proof.* Start from any `3-SAT` formula (every clause has $\le 3$ distinct literals). If a variable $x$ has $t \ge 4$ total occurrences, replace them by $t$ fresh variables $x^{(1)}, \dots, x^{(t)}$ and append the $t$ implication $2$-clauses $(\bar{x}^{(1)} \lor x^{(2)}) \land (\bar{x}^{(2)} \lor x^{(3)}) \land \dots \land (\bar{x}^{(t)} \lor x^{(1)})$; now every variable occurs at most $3$ times. Finally, replace any variable occurring more often negatively than positively by its negation so that every variable occurs at most twice positively and at most once negatively (discarding variables with $0$ occurrences of one polarity by pure-literal elimination, or keeping them with unused slots). Clearly this reduction is polynomial-time and satisfiability-preserving. $\square$

---

## 3. Core Geometric Building Blocks

### 3.1 Strip Crossing Lemma (`FLM08` Lemma 4) and Convex-Hull Bookends

Let $y_0 < y_1$ be two horizontal lines such that $P$ has $a \ge 2$ points $H_0$ on $y = y_0$, $b \ge 2$ points $H_1$ on $y = y_1$, and **no** points strictly inside the open strip $y \in (y_0, y_1)$. Let $\ell: y = \frac{y_0 + y_1}{2}$. For any triangulation $T$ of $P$, let $i = i_0 + i_1$ be the number of pairs of consecutive points along $H_0$ (resp. $H_1$) not joined by an edge of $T$.

**Lemma 1 (Strip Crossing Lower Bound — Fekete–Lübbecke–Meijer Lemma 4).** *In any triangulation $T$ of $P$, there exist four pairwise disjoint sets $A, B, I_0, I_1$ of triangles of $T$ intersected by $\ell$ with $|A| + |B| + |I_0| + |I_1| = a + b + i - 2$:*
- *$A$ ($a - 1 - i_0$ triangles): for each present consecutive edge $(u, v)$ on $H_0$, its unique incident triangle $(u, v, w)$ lying above $y_0$;*
- *$B$ ($b - 1 - i_1$ triangles): for each present consecutive edge $(u, v)$ on $H_1$, its unique incident triangle $(u, v, w)$ lying below $y_1$;*
- *$I_0$ ($2 i_0$ triangles): for each missing consecutive segment $(u, v)$ on $H_0$, the two triangles $(u, u_-, u_+)$ and $(v, v_-, v_+)$ bounded by the leftmost and rightmost edges of $T$ crossing the open segment $(u, v)$ (with $y(u_-), y(v_-) < y_0 < y(u_+), y(v_+)$);*
- *$I_1$ ($2 i_1$ triangles): symmetrically for each missing consecutive segment $(u, v)$ on $H_1$.*

*Proof.* Every triangle in $A$ has two vertices on $H_0$ and one above $y_0$; every triangle in $B$ has two vertices on $H_1$ and one below $y_1$; every triangle in $I_0$ has one vertex on $H_0$, one strictly below $y_0$, one strictly above $y_0$, and intersects the open segment $(u, v)$ on $y = y_0$; every triangle in $I_1$ has one vertex on $H_1$, one strictly above $y_1$, one strictly below $y_1$, and intersects a missing open segment on $y = y_1$. By vertex counts on $y_0, y_1$ and strict separation of open gaps, $A, B, I_0, I_1$ are pairwise disjoint and every triangle in $A \sqcup B \sqcup I_0 \sqcup I_1$ intersects $\ell$. $\square$

Now suppose $P \subset [-B, B]^2$, the leftmost points of $H_0, H_1$ lie at $x_L = -B + \alpha$ ($\alpha > 0$), the rightmost points lie at $x_R = +B - \alpha$, and $P$ contains the four **convex-hull bookend points**
$$BL := (-B,\; y_0 - d), \quad TL := (-B,\; y_0 + 2d), \quad BR := (+B,\; y_0 - d), \quad TR := (+B,\; y_0 + 2d)$$
where $d := y_1 - y_0$, with **no** points of $P$ on the open vertical segments $(BL, TL)$ or $(BR, TR)$. Define the **left-top wedge** $W_{LT}$ as the open region of points $z = (x, y)$ with $y \le y_0$ lying strictly to the right of the directed ray $\overrightarrow{TL \to H_0[0]}$ and strictly below the directed ray $\overrightarrow{TL \to H_1[0]}$, and define $W_{LB}, W_{RT}, W_{RB}$ symmetrically by horizontal and vertical reflection.

**Lemma 2 (Zero-Slack Bookend Lower Bound).** *If $P$ contains no points in the four wedges $W_{LT}, W_{LB}, W_{RT}, W_{RB}$ (and no points with $x < -B + \alpha$ and $y \in [y_0 - d, y_0 + 2d]$ other than $BL, TL$, and symmetrically at $+B$), then for **every** triangulation $T$ of $P$,*
$$\mathrm{cross}(\ell, T) \;\ge\; a + b + i + 3.$$
*Moreover, if $\mathrm{cross}(\ell, T) = a + b + i + 3$ and $i = 0$, then no edge of $T$ with an endpoint in $x \in [0, 8n\Delta]$ and $y < y_0$ can cross the horizontal line $y = y_0$ into $y > y_0$ (and symmetrically for $y = y_1$).*

*Proof.* Because $(BL, TL)$ is a boundary edge of $\mathrm{conv}(P)$, the leftmost triangle $\Delta_1 = (BL, TL, w)$ crossed by $\ell$ has base $(BL, TL)$ on $x = -B$. We exhibit **two** triangles crossed by $\ell$ near the left cap that are disjoint from $S := A \sqcup B \sqcup I_0 \sqcup I_1$:
- **Case 1 ($w \notin H_0 \cup H_1$):** Since $\Delta_1$ has no vertex in $H_0 \cup H_1$, $\Delta_1 \notin S$. Follow the sequence of triangles crossed by $\ell$ rightward until the **first** triangle $\Delta^*$ containing at least one vertex $z^* \in H_0 \cup H_1$, with left edge $e^* = (u^*, v^*)$ crossing $\ell$ ($y(u^*) < y_0$ and $y(v^*) > y_1$). If $e^*$ is **not** an edge of $\Delta_1$, then the triangle $\Delta_{\mathrm{prev}}$ immediately left of $e^*$ along $\ell$ is distinct from $\Delta_1$ and contains no vertex in $H_0 \cup H_1$, immediately yielding two distinct triangles $\Delta_1, \Delta_{\mathrm{prev}} \notin S$. Otherwise $e^*$ is either $(TL, w)$ (when $y(w) < y_0$) or $(BL, w)$ (when $y(w) > y_1$); by symmetry assume $e^* = (TL, w)$ with $y(w) < y_0$. Since $\Delta_1 = (BL, TL, w)$ is an empty triangle, $H_0[0]$ and $H_1[0]$ lie strictly right of $e^* = (TL, w)$ unless $w$ lies strictly right of $\overrightarrow{TL \to H_0[0]}$, which is impossible because $W_{LT} \cap P = \emptyset$ and any $w$ on or above $\overrightarrow{TL \to H_1[0]}$ would place $H_1[0]$ inside $\Delta_1$. Hence $e^*$ crosses both $y = y_0$ and $y = y_1$ strictly left of $H_0[0]$ and $H_1[0]$, so $\Delta^* = (u^*, v^*, z^*)$ intersects no open gap between consecutive points of $H_0$ or $H_1$ and has only one vertex in $H_0 \cup H_1$ ($\Delta^* \notin S$). Thus $\Delta_1, \Delta^* \notin S$ are two distinct triangles.
- **Case 2 ($w \in H_0 \cup H_1$):** By symmetry assume $w \in H_0$. Every point $H_0[t]$ with $t \ge 1$ has $H_0[0]$ strictly inside the triangle $(BL, TL, H_0[t])$, so $w = H_0[0]$. Clearly $\Delta_1 = (BL, TL, H_0[0]) \notin S$ because $(BL, TL)$ lies strictly left of $H_0[0]$ and cannot intersect any open gap of $H_0$. Let $\Delta_2 = (TL, H_0[0], z)$ be the triangle immediately right of the edge $(TL, H_0[0])$ (which crosses $\ell$). Suppose $y(z) \le y_0$: since $z$ lies strictly right of $\overrightarrow{TL \to H_0[0]}$ and $W_{LT} \cap P = \emptyset$, $z$ must lie on or above $\overrightarrow{TL \to H_1[0]}$, whence $H_1[0]$ lies in the closed triangle $(TL, H_0[0], z)$, contradicting that $\Delta_2$ is an empty triangle of $T$. Therefore $y(z) > y_0$. Thus $\Delta_2 = (TL, H_0[0], z)$ has no vertex below $y_0$, only one vertex ($H_0[0]$) on $H_0$, and at most one vertex ($z$) on $H_1$, so $\Delta_2 \notin S$. Again $\Delta_1, \Delta_2 \notin S$ are two distinct triangles.

By exact horizontal reflection at $(BR, TR)$, there are two further distinct triangles crossed by $\ell$ near the right cap outside $S$ (disjoint from the left-cap pair since $a, b \ge 2$). Hence $\#\Delta(\ell, T) \ge (a + b + i - 2) + 4 = a + b + i + 2$, and Fact 1 gives $\mathrm{cross}(\ell, T) \ge a + b + i + 3$.

For the sealing claim when $i = 0$ and $\mathrm{cross}(\ell, T) = a + b + 3$: every consecutive edge along $H_0$ from $H_0[0]$ to $H_0[-1]$ and along $H_1$ from $H_1[0]$ to $H_1[-1]$ belongs to $T$. Suppose for contradiction that an edge $e = (u, v) \in T$ with $x(u) \in [0, 8n\Delta]$ and $y(u) < y_0 < y(v)$ crosses $y = y_0$. Since $e$ cannot cross $[H_0[0], H_0[-1]]$, by symmetry assume $e$ crosses $y = y_0$ strictly left of $H_0[0]$ (at $x < -B + \alpha$). As $x(u) \ge 0 > -B + \alpha$, we must have $x(v) < -B + \alpha$, forcing $v$ onto the left hull $x = -B$ with $y(v) \ge y_0 + 2d$. Thus $e$ crosses $\ell$ strictly between $(BL, TL)$ and $H_0[0]$, and the leftmost triangle $\Delta_1$ (based on $(BL, TL)$, lying left of $e$) has no vertex in $H_0 \cup H_1$ ($\Delta_1 \notin A \cup B$). Let $\Delta_e = (u, v, w)$ be the triangle immediately right of $e$:
- If $w \notin H_0 \cup H_1$, then $\Delta_e \notin A \cup B$ and the first subsequent triangle $\Delta^*$ touching $H_0 \cup H_1$ also lies outside $A \cup B$, giving three distinct left-cap triangles $\Delta_1, \Delta_e, \Delta^* \notin A \cup B$;
- If $w \in H_1$, then $(u, w)$ connects $w$ ($y = y_1$) to $u$ ($y < y_0$) with both endpoints in $[-B + \alpha, 8n\Delta] \subset [x(H_0[0]), x(H_0[-1])]$, so $(u, w)$ crosses an edge of $H_0$ (impossible as $i = 0$);
- If $w \in H_0$, then $w = H_0[0]$ (any $H_0[t]$ with $t \ge 1$ encloses $H_0[0]$ inside $(u, v, w)$), so $\Delta_e \notin A \cup B$, and the triangle $\Delta_3 = (v, H_0[0], z)$ immediately right of $(v, H_0[0])$ cannot lie in $A \cup B$: the only way is $z = H_0[1] = (-B + \alpha + \mathrm{sp}, y_0)$, but at $x = -B + \alpha$ the segment $(v, H_0[1])$ has height $y_0 + \frac{\mathrm{sp}}{\alpha + \mathrm{sp}}(y(v) - y_0) \ge y_0 + \frac{2\,\mathrm{sp}}{\alpha + \mathrm{sp}} d > y_0 + d = y(H_1[0])$ (as $\mathrm{sp} > \alpha$), enclosing $H_1[0]$ strictly inside $(v, H_0[0], H_0[1])$. Thus $\Delta_1, \Delta_e, \Delta_3 \notin A \cup B$ are again three distinct left-cap triangles.

In every case $\#\Delta(\ell, T) \ge (a + b - 2) + 3 + 2 = a + b + 3$, giving $\mathrm{cross}(\ell, T) \ge a + b + 4 > a + b + 3$, a contradiction. The proof for $y = y_1$ is identical by vertical reflection. $\square$

---

### 3.2 Bookend Dyadic Laser-Walls (`BDW`) and Degree-Balance Invariant

Given integer parameters $m \ge 4$, $d = 1$, spacing $\mathrm{sp} \ge 10$, bookend offset $\alpha > 0$, left hull $x = -B$, and band base $y_0$:

A **Left Bookend Dyadic Laser-Wall** $\mathrm{BDW}^{(L)}(m, y_0)$ consists of:
- **Central strip:** $m$ points $L_0 = \{(-B + \alpha + t\,\mathrm{sp},\; y_0) : 0 \le t < m\}$ on $y = y_0$ and $m$ points $L_1 = \{(-B + \alpha + t\,\mathrm{sp},\; y_0 + d) : 0 \le t < m\}$ on $y = y_0 + d$, triangulated with consecutive horizontal edges, vertical rungs $(L_0[t], L_1[t])$, and upper-left diagonals $(L_1[t], L_0[t+1])$.
- **Outer bookends:** $BL = (-B, y_0 - d)$ and $TL = (-B, y_0 + 2d)$ with edges $(BL, TL)$, $(BL, L_0[0])$, $(L_0[0], TL)$, $(L_1[0], TL)$.
- **Inner shield anchors:** $a_L^{\mathrm{bot}} = (-B + \alpha + m\,\mathrm{sp},\; y_0 - d)$ and $a_L^{\mathrm{top}} = (-B + \alpha + m\,\mathrm{sp},\; y_0 + 2d)$.
- **Upper dyadic pyramid** above $L_1$:
  - Layer $1$ at $y = y_0 + 2d$: place mid-points at $x = x(L_1[t])$ for odd $t \in \{1, 3, \dots, \le m - 3\}$ (at least $t = 1$), forming the horizontal chain $R^{(1)} = [TL, \text{mids}, a_L^{\mathrm{top}}]$. Connect $TL$ to $L_1[0], L_1[1]$; connect $a_L^{\mathrm{top}}$ to $L_1[m - 2], L_1[m - 1]$; connect each mid-point at $t$ to $L_1[t], L_1[t+1], L_1[t+2]$ (stopping at $m - 2$ for the last mid-point).
  - Layers $r = 2, 3, \dots, h_{\mathrm{pyr}}$ ($h_{\mathrm{pyr}} \le \lceil \log_2 m \rceil + 1$): while $|R^{(r-1)}| > 2$, place $R^{(r)}$ at $y = y_0 + (r + 1)d$ at the $x$-coordinates of the odd interior vertices $R^{(r-1)}[1], R^{(r-1)}[3], \dots$ (or the midpoint if $|R^{(r-1)}| = 3$), triangulating consecutive triples $(R^{(r-1)}[2k], R^{(r-1)}[2k+1], R^{(r-1)}[2k+2])$ to $R^{(r)}[k]$.
- **Lower dyadic pyramid** below $L_0$: exact vertical reflection at $y = y_0 - d, y_0 - 2d, \dots, y_0 - h_{\mathrm{pyr}} d$ between $BL$ and $a_L^{\mathrm{bot}}$.

A **Right Bookend Dyadic Laser-Wall** $\mathrm{BDW}^{(R)}(m, y_0)$ is built symmetrically against $x = +B$ (either by exact horizontal reflection using $(TR, L_0[-1])$ and upper-right strip diagonals, or equivalently by keeping upper-left strip diagonals with right-bookend diagonal $(BR, L_1[-1])$ — both satisfy Lemma 3 identically; if a parity adjustment $\mathrm{extra} = 1$ is needed, one additional point is placed on $y = y_0$ at $x = x(a_R^{\mathrm{bot}}) = x(L_1[0]) - \mathrm{sp}$, connected to $a_R^{\mathrm{bot}}$, $L_1[0]$, and the extended-core top perimeter vertex on $y_0 + d$, shifting $a + b$ by $+1$). Vertical Bookend Dyadic Walls $\mathrm{BDW}^{(B)}(m, x_0)$ and $\mathrm{BDW}^{(T)}(m, x_0)$ are $90^\circ$ rotations against $y = -B$ and $y = +B$.

**Lemma 3 (Properties of `BDW`).** *In the standard triangulation of $\mathrm{BDW}^{(L)}(m, y_0)$ (and symmetrically $\mathrm{BDW}^{(R)}, \mathrm{BDW}^{(B)}, \mathrm{BDW}^{(T)}$), with $h_{\max} := \lceil \log_2 m \rceil + 2$:*
1. **(Exact Degree-Balance Invariant)** *Along $L_0$, $\deg_{\mathrm{down}}(L_0[0]) = 1$ and $\deg_{\mathrm{up}}(L_0[0]) = 2$ (so $\deg_{\mathrm{down}} - \deg_{\mathrm{up}} = -1$), and for every $1 \le t < m$, $\deg_{\mathrm{down}}(L_0[t]) \in \{1, 2\}$ while $\deg_{\mathrm{up}}(L_0[t]) = 2$ (so $\deg_{\mathrm{down}} - \deg_{\mathrm{up}} \le 0$). Symmetrically along $L_1$, $\deg_{\mathrm{up}}(L_1[0]) - \deg_{\mathrm{down}}(L_1[0]) = -1$ and $\deg_{\mathrm{up}}(L_1[t]) - \deg_{\mathrm{down}}(L_1[t]) \le 0$ for all $1 \le t < m$. (In $\mathrm{BDW}^{(R)}$ with $\mathrm{extra} = 1$, the extra vertex at $x(a_R^{\mathrm{bot}})$ has $\deg_{\mathrm{down}} = 1$ and $\deg_{\mathrm{up}} = 2$ once linked to the extended-core top perimeter, or $\deg_{\mathrm{up}} = 1$ inside $\mathrm{BDW}^{(R)}$ alone; in either case $\deg_{\mathrm{down}} - \deg_{\mathrm{up}} \le 0$.)*
2. **(Steep-Line Bound)** *Every line $\ell$ of slope $|s| \ge \frac{2d}{\mathrm{sp}}$ crosses at most $12 h_{\max} + 10$ edges of $\mathrm{BDW}^{(L)}(m, y_0)$.*
3. **(Off-Center Strip Bound)** *Every line $\ell$ avoiding the open central strip $(y_0, y_0 + d)$ across $\mathrm{BDW}^{(L)}(m, y_0)$ (i.e., $y(\ell) \le y_0$ on $[x(L_0[0]), x(L_0[m-1])]$, or $y(\ell) \ge y_0 + d$ throughout) crosses at most $\frac{3}{2} m + 4 h_{\max} + 6$ edges of $\mathrm{BDW}^{(L)}(m, y_0)$.*
4. **(Small Outer Boundary)** *The convex-hull / outer boundary of $\mathrm{BDW}^{(L)}(m, y_0)$ contains at most $4 h_{\max} + 12$ vertices.*

*Proof.*
(1) Directly from construction: $L_0[0]$ has downward neighbor $BL$ ($1$) and upward neighbors $TL, L_1[0]$ ($2$); $L_0[t]$ ($1 \le t \le m - 2$) has upward neighbors $L_1[t-1], L_1[t]$ ($2$) and at most $2$ downward neighbors (odd indices connect to their vertical mid-point plus the previous mid-point or $BL$; even indices connect only to the preceding mid-point or $a_L^{\mathrm{bot}}$); $L_0[m-1]$ connects downward only to $a_L^{\mathrm{bot}}$ ($1$) and upward to $L_1[m-2], L_1[m-1]$ ($2$). Identical verification holds on $L_1$ and in $\mathrm{BDW}^{(R)}$.
(2) Each of the at most $2 h_{\max} + 1$ horizontal layers has height $d$ and bottom-vertex spacing $s_r \ge \mathrm{sp}$. A line of slope $|s| \ge 2d / \mathrm{sp}$ stays within a horizontal layer of height $d$ for horizontal length $\Delta x = d / |s| \le \mathrm{sp} / 2 \le s_r / 2$. Since every layer edge spans at most $2 s_r$ horizontally, an interval of length $s_r / 2$ intersects at most $6$ edges per layer, plus at most $4$ cap edges, giving $\le 6(2 h_{\max} + 1) + 4 = 12 h_{\max} + 10$.
(3) Suppose $y(\ell) \le y_0$ on the entire $x$-span of $\mathrm{BDW}^{(L)}(m, y_0)$. Then $\ell$ crosses zero edges of the central strip or upper pyramid. Partition the $x$-span into the $m - 1$ unit intervals $[x(L_0[t]), x(L_0[t+1])]$. Across each interval where $\ell$ stays within a single pyramid layer $r \ge 1$, Layer $1$ has $m$ vertices on $y_0$ and $\le \lfloor m / 2 \rfloor + 2$ on $y_0 - d$ (so at most $\frac{3}{2} m + 3$ edges in total across all intervals in Layer $1$), while Layer $r \ge 2$ has vertex spacing $\ge 2^{r-1}\mathrm{sp}$ (density $\le 1$ edge per $\mathrm{sp}$-interval). Since $\ell$ is monotone in $y$, it crosses at most $h_{\max} - 1$ horizontal layer boundaries, contributing at most $4 h_{\max} + 3$ transition and cap edges, for a total of at most $\frac{3}{2} m + 4 h_{\max} + 6$.
(4) Each pyramid layer adds at most $2$ exterior-slope boundary vertices on the upper pyramid and $2$ on the lower pyramid, plus at most $4$ top/bottom apex/cap/anchor vertices, giving $\le 4 h_{\max} + 12$. $\square$

---

## 4. Polynomial-Time Reduction from `(3, B2)-SAT` to `Cr-\Delta(P)`

Let $\Phi$ be a `(3, B2)-SAT` instance with $n \ge 1$ variables $x_0, \dots, x_{n-1}$ and $m \ge 1$ clauses $C_0, \dots, C_{m-1}$ ($|C_j| \in \{2, 3\}$, each variable $x_i$ occurring at most twice positively and at most once negatively).

### 4.1 Band Layout and Exact Integer Scales

Set $C := 3n$ vertical bands, $R := 3n + m$ horizontal bands, $X_{\mathrm{slots}} := 8n + 1$, $N := \max(X_{\mathrm{slots}}, R)$, and strip thickness $d := 1$.

- **Vertical bands ($c \in \{0, \dots, 3n - 1\}$):** Each variable $x_i$ ($0 \le i < n$) owns $8$ horizontal $\Delta$-slots $8i + 0, \dots, 8i + 7$:
  - Slots $8i + 0, 8i + 2, 8i + 4, 8i + 6, 8i + 7$ are single **guide columns** $L_i, M_i, R_i, M'_i, R'_i$;
  - Slots $8i + 1$, $8i + 3$, $8i + 5$ hold the **three vertical bands** $c_{i, 1} = 3i$ ($x_i^{(+, 1)}$), $c_{i, 2} = 3i + 1$ ($x_i^{(+, 2)}$), and $c_{i, 3} = 3i + 2$ ($x_i^{(-)}$), where band $c$ has vertical lines $x_0(c) := s(c)\Delta$ and $x_1(c) := s(c)\Delta + d$ (with $s(c) \in \{8i + 1, 8i + 3, 8i + 5\}$).
  - Add one right-closing column $x = 8n\Delta$.
  - Assign each positive occurrence of $x_i$ in $\Phi$ to a distinct band in $\{c_{i, 1}, c_{i, 2}\}$ and each negative occurrence of $x_i$ to $c_{i, 3}$, so **every vertical band $c$ hosts at most one clause literal**.
- **Horizontal bands ($g \in \{0, \dots, 3n + m - 1\}$):** Band $g$ has horizontal lines $y_0(g) := g\Delta$ and $y_1(g) := g\Delta + d$:
  - For each variable $i \in \{0, \dots, n - 1\}$:
    - Band $3i + 0$: **`FullBot(i)`** (allowed missing edges $i_{\mathrm{allow}} = 0$);
    - Band $3i + 1$: **`VarBand(i)`** ($i_{\mathrm{allow}} = 1$);
    - Band $3i + 2$: **`FullTop(i)`** ($i_{\mathrm{allow}} = 0$).
  - For each clause $j \in \{0, \dots, m - 1\}$:
    - Band $3n + j$: **`ClauseBand(j)`** ($i_{\mathrm{allow}} = |C_j| - 1 \in \{1, 2\}$).
  - Add one top-closing row $y = R\Delta$.

**Extended core grid and omitted points.**
Let $E_x$ be the sorted list of all $11n + 1$ core $x$-coordinates plus two outer core-shield columns $\{-d,\; 8n\Delta + d\}$ ($|E_x| = 11n + 3$), and let $E_y$ be all $2R + 1$ core $y$-coordinates plus two outer core-shield rows $\{-d,\; R\Delta + d\}$ ($|E_y| = 6n + 2m + 3$). Thus $N_{\mathrm{core}} := |E_x| \cdot |E_y| = (11n + 3)(6n + 2m + 3)$.

The core vertex set $P_{\mathrm{core}}$ is $(E_x \times E_y) \setminus \mathcal{O}$, where the omitted set $\mathcal{O}$ consists of:
1. **Variable $i$'s 3-band splitter ($0 \le i < n$):**
   - Omit all $6$ $x$-coordinates of $\{c_{i, 1}, c_{i, 2}, c_{i, 3}\}$ on the four lines $y \in \{3i\Delta + d,\; (3i+1)\Delta,\; (3i+1)\Delta + d,\; (3i+2)\Delta\}$;
   - Omit the two middle-wall points $((8i + 2)\Delta,\; (3i+1)\Delta + d)$ (on $M_i$) and $((8i + 6)\Delta,\; (3i+1)\Delta + d)$ (on $M'_i$).
   Thus on `VarBand(i)`'s top line $y = (3i+1)\Delta + d$, the two consecutive horizontal segments spanning the omitted middle walls are the **positive variable bar** $e_i^+ := ((8i)\Delta, y_1) \text{--} ((8i+4)\Delta, y_1)$ (spanning across BOTH $c_{i, 1}$ and $c_{i, 2}$) and the **negative variable bar** $e_i^- := ((8i+4)\Delta, y_1) \text{--} ((8i+7)\Delta, y_1)$ (spanning across $c_{i, 3}$).
2. **Clause $j$'s literal holes ($0 \le j < m$):**
   - For each literal in $C_j$ assigned to vertical band $c$, omit the single point $(x_1(c),\; (3n + j)\Delta + d)$.
   Thus on `ClauseBand(j)`'s top line $y_1 = (3n + j)\Delta + d$, the horizontal bar $e_H(c, 3n+j) := (x_0(c), y_1) \text{--} ((s(c)+1)\Delta, y_1)$ crosses the vertical bar $e_V(c, 3n+j) := (x_1(c), (3n+j)\Delta) \text{--} (x_1(c), (3n+j+1)\Delta)$ strictly in their interiors at the omitted point $(x_1(c), y_1)$.

**Exact target $K^*$ and polynomial integer scales.**
For each horizontal band $g$, let $a_g^{\mathrm{core}}, b_g^{\mathrm{core}}$ be the numbers of points of $P_{\mathrm{core}}$ on $y_0(g), y_1(g)$, and set $S_H(g) := a_g^{\mathrm{core}} + b_g^{\mathrm{core}} + i_{\mathrm{allow}}(g) + 3$. For each vertical band $c$, let $a_c^{\mathrm{core}}, b_c^{\mathrm{core}}$ be the numbers of points of $P_{\mathrm{core}}$ on $x_0(c), x_1(c)$, and set $S_V(c) := a_c^{\mathrm{core}} + b_c^{\mathrm{core}} + 11$.

Choose $M_{\mathrm{base}}$ as the smallest power of two satisfying
$$M_{\mathrm{base}} \;\ge\; 20\, N_{\mathrm{core}} + 2000\,(R + C)^2,$$
and set
$$K^* \;:=\; 4\, M_{\mathrm{base}} + \max\Bigl(\max_g S_H(g),\;\; \max_c S_V(c)\Bigr) + 10.$$
For each horizontal band $g$ (and symmetrically each vertical band $c$), let $\mathrm{rem} := K^* - S_H(g) \ge 4 M_{\mathrm{base}}$, set $\mathrm{extra}_g := \mathrm{rem} \bmod 2 \in \{0, 1\}$, and split $(\mathrm{rem} - \mathrm{extra}_g)/2 = m_g^{(L)} + m_g^{(R)}$ as evenly as possible ($m_g^{(L)}, m_g^{(R)} \in [M_{\mathrm{base}}, M_{\max}]$ where $M_{\max} \le M_{\mathrm{base}} + N_{\mathrm{core}} + 10$). Let $h_{\max} := \lceil \log_2 M_{\max} \rceil + 2$.

Now fix the exact integer geometric scales:
$$\alpha \;:=\; 6(N + 4), \qquad \mathrm{sp} \;:=\; (h_{\max} + 6)\,\alpha, \qquad L_W \;:=\; M_{\max}\,\mathrm{sp}, \qquad \Delta \;:=\; 2\,L_W,$$
$$B \;:=\; N\,\Delta + \Delta + L_W + 2\alpha.$$
Note that $M_{\max} = O((n+m)^2)$, $h_{\max} = O(\log(n+m))$, $\alpha = O(n+m)$, $\mathrm{sp} = O((n+m)\log(n+m))$, and $B = O((n+m)^4 \log(n+m))$ — every coordinate of $P(\Phi)$ is an integer bounded by a fixed polynomial in $n + m$, and $|P(\Phi)| = O((n+m)^3)$.

Finally, form $P(\Phi) \subset [-B, B]^2$ as the union of:
- $P_{\mathrm{core}}$,
- For each horizontal band $g \in \{0, \dots, R - 1\}$, the twin Bookend Dyadic Laser-Walls $\mathrm{BDW}^{(L)}(m_g^{(L)}, y_0(g))$ (at $x = -B$) and $\mathrm{BDW}^{(R)}(m_g^{(R)}, y_0(g))$ (at $x = +B$, with $\mathrm{extra}_g$),
- For each vertical band $c \in \{0, \dots, C - 1\}$, the twin Bookend Dyadic Laser-Walls $\mathrm{BDW}^{(B)}(m_c^{(B)}, x_0(c))$ (at $y = -B$) and $\mathrm{BDW}^{(T)}(m_c^{(T)}, x_0(c))$ (at $y = +B$, with $\mathrm{extra}_c$),
- The four bounding-square corners $(\pm B, \pm B)$.

**Lemma 4 (Empty Bookend Wedges & Band Separation).** *With the above scales:*
1. *All $4(R + C)$ bookend wedges $W_{LT}, W_{LB}, W_{RT}, W_{RB}$ (and their $90^\circ$-rotated vertical counterparts) contain **zero** points of $P(\Phi)$.*
2. *Every line $\ell$ intersecting both a left wall $\mathrm{BDW}^{(L)}$ of band $g_1$ and a right wall $\mathrm{BDW}^{(R)}$ of a **different** band $g_2 \neq g_1$ has slope $|s| \ge \frac{2d}{\mathrm{sp}}$ (and symmetrically for distinct vertical bands $c_1 \neq c_2$).*

*Proof.*
(1) Consider $W_{LT}$ at $TL_g = (-B, y_0(g) + 2d)$. Any point $z \in P(\Phi)$ with $y(z) \le y_0(g)$ and $x(z) > -B + \alpha$ lies either:
- within band $g$'s lower pyramid or bottom shield row ($y(z) \ge y_0(g) - (h_{\max} + 1)d$ and $x(z) \ge -B + \alpha + \mathrm{sp}$): the ray $\overrightarrow{TL_g \to H_1[0]}$ has slope $-d/\alpha$, reaching $y = y_0(g) - (h_{\max} + 1)d$ at $x = -B + (h_{\max} + 3)\alpha < -B + \alpha + (h_{\max} + 6)\alpha = -B + \alpha + \mathrm{sp}$, so $z$ lies strictly above $\overrightarrow{TL_g \to H_1[0]}$ (outside $W_{LT}$); or
- on band $g - 1$ or below ($y(z) \le y_0(g) - \Delta + (h_{\max} + 2)d \le y_0(g) - 0.9\Delta$): the ray $\overrightarrow{TL_g \to H_0[0]}$ has slope $-2d / \alpha$, reaching $y = y_0(g) - 0.9\Delta$ at
  $$x \;=\; -B + \frac{\alpha}{2}(0.9\Delta + 2) \;>\; -B + 2.7(N + 4)\Delta \;>\; +B$$
  since $2B = (2N + 3)\Delta + 4\alpha < 2.7(N + 4)\Delta$. Thus $z$ lies strictly left of $\overrightarrow{TL_g \to H_0[0]}$ (outside $W_{LT}$).
Identical calculations hold for all $4(R + C)$ bookend wedges.

(2) Any point of $\mathrm{BDW}^{(L)}(g_1)$ and any point of $\mathrm{BDW}^{(R)}(g_2)$ ($g_1 \neq g_2$) satisfy $|\Delta y| \ge \Delta - 2(h_{\max} + 2)d > 0.9\Delta$ and $|\Delta x| \le 2B < (2N + 4)\Delta$, giving
$$|s| \;=\; \frac{|\Delta y|}{|\Delta x|} \;>\; \frac{0.9}{2N + 4} \;>\; \frac{2}{(h_{\max} + 6) \cdot 6(N + 4)} \;=\; \frac{2d}{\mathrm{sp}}. \qquad \square$$

---

## 5. Soundness and Completeness

### 5.1 Soundness ($\mathrm{Cr}\text{-}\Delta(P(\Phi)) \le K^* \implies \Phi$ is satisfiable)

**Lemma 5 (Soundness).** *If $P(\Phi)$ admits a triangulation $T$ with $\mathrm{Cr}(T) \le K^*$, then $\Phi$ is satisfiable.*

*Proof.* Let $T$ be a triangulation of $P(\Phi)$ with $\mathrm{Cr}(T) \le K^*$. By Lemma 4(1), Lemma 2 applies to every horizontal band $g \in \{0, \dots, R - 1\}$ on its central line $\ell_g: y = g\Delta + d / 2$, giving
$$a_g^{\mathrm{tot}} + b_g^{\mathrm{tot}} + i_g + 3 \;\le\; \mathrm{cross}(\ell_g, T) \;\le\; K^* \;=\; a_g^{\mathrm{tot}} + b_g^{\mathrm{tot}} + i_{\mathrm{allow}}(g) + 3,$$
hence **$i_g \le i_{\mathrm{allow}}(g)$** for every horizontal band $g$.

1. **Full horizontal sealing walls (`FullBot(i)` and `FullTop(i)`):** For every variable $i \in \{0, \dots, n - 1\}$, bands $3i$ and $3i + 2$ have $i_{\mathrm{allow}} = 0$, hence $i_{3i} = i_{3i + 2} = 0$. Therefore:
   - Every consecutive horizontal edge along $y = 3i\Delta$, $y = 3i\Delta + d$, $y = (3i+2)\Delta$, and $y = (3i+2)\Delta + d$ belongs to $T$.
   - By the sealing clause of Lemma 2, no edge of $T$ with an endpoint in the core below $y = 3i\Delta$ can cross $y = 3i\Delta$ into $y > 3i\Delta$, and symmetrically no edge of $T$ with an endpoint in the core above $y = (3i+2)\Delta + d$ can cross $y = (3i+2)\Delta + d$ into $y < (3i+2)\Delta + d$.
2. **Consistent truth assignment $\tau$ from `VarBand(i)`:** For each variable $i$, band $3i + 1$ satisfies $i_{3i+1} \le 1$. Consider the five consecutive horizontal segments of variable $i$ in band $3i + 1$:
   - On $y_0 = (3i+1)\Delta$: $b_{i, 1} = (L_i, M_i)$, $b_{i, 2} = (M_i, R_i)$, $b_{i, 3} = (R_i, M'_i)$;
   - On $y_1 = (3i+1)\Delta + d$: $e_i^+ = (L_i, R_i)$, $e_i^- = (R_i, R'_i)$.
   Since at most one of these five segments can be missing from $T$:
   - If at least one of $\{b_{i, 1}, b_{i, 2}, e_i^+\}$ is missing from $T$, set **$\tau(x_i) := \mathrm{TRUE}$**; then **both** $b_{i, 3} \in T$ and $e_i^- \in T$.
   - Otherwise **all three** of $b_{i, 1}, b_{i, 2}, e_i^+$ belong to $T$; set **$\tau(x_i) := \mathrm{FALSE}$**.
3. **Forced vertical bars in every FALSE literal column:** Let $c \in \{c_{i, 1}, c_{i, 2}, c_{i, 3}\}$ be any vertical band whose assigned literal evaluates to $\mathrm{FALSE}$ under $\tau$ (i.e., $c = c_{i, 3}$ if $\tau(x_i) = \mathrm{TRUE}$, or $c \in \{c_{i, 1}, c_{i, 2}\}$ if $\tau(x_i) = \mathrm{FALSE}$). Consider the central vertical line $\ell_c: x = x_0(c) + d / 2$. By Step 1, the two unbroken horizontal lines $y = 3i\Delta$ and $y = (3i+2)\Delta + d$ partition the set of triangles of $T$ intersected by $\ell_c$ into three pairwise disjoint sets:
   - $\mathcal{T}_{\mathrm{below}}$ (triangles in $y \le 3i\Delta$): applying Lemma 1 to the $a_{\mathrm{below}}, b_{\mathrm{below}}$ points of $P(\Phi)$ on $x_0(c), x_1(c)$ with $y \le 3i\Delta$, plus the $2$ bottom bookend triangles of Lemma 2 at $(BL'_c, BR'_c)$ on $y = -B$, gives $|\mathcal{T}_{\mathrm{below}}| \ge (a_{\mathrm{below}} + b_{\mathrm{below}} + i_{\mathrm{below}} - 2) + 2 = a_{\mathrm{below}} + b_{\mathrm{below}} + i_{\mathrm{below}}$.
   - $\mathcal{T}_{\mathrm{above}}$ (triangles in $y \ge (3i+2)\Delta + d$): symmetrically with the $2$ top bookend triangles at $(TL'_c, TR'_c)$ on $y = +B$, $|\mathcal{T}_{\mathrm{above}}| \ge a_{\mathrm{above}} + b_{\mathrm{above}} + i_{\mathrm{above}}$.
   - $\mathcal{T}_{\mathrm{box}}$ (triangles in $3i\Delta \le y \le (3i+2)\Delta + d$): by Steps 1–2, **six** disjoint horizontal edges of $T$ cross $\ell_c$ at the six levels $y \in \{3i\Delta,\; 3i\Delta + d,\; (3i+1)\Delta,\; (3i+1)\Delta + d,\; (3i+2)\Delta,\; (3i+2)\Delta + d\}$, dividing $[3i\Delta,\; (3i+2)\Delta + d]$ into **five** closed horizontal sub-slabs. In each sub-slab bounded by horizontal edges $e_{\mathrm{low}}, e_{\mathrm{high}} \in T$ crossing $\ell_c$, the triangle $\Delta_{\mathrm{low}}$ immediately above $e_{\mathrm{low}}$ has two endpoints on $e_{\mathrm{low}}$, while the triangle $\Delta_{\mathrm{high}}$ immediately below $e_{\mathrm{high}}$ has two endpoints on $e_{\mathrm{high}}$; since a triangle has only $3$ vertices whereas $e_{\mathrm{low}}, e_{\mathrm{high}}$ have $4$ distinct endpoints, $\Delta_{\mathrm{low}} \neq \Delta_{\mathrm{high}}$. Thus each of the five sub-slabs contributes at least $2$ triangles to $\mathcal{T}_{\mathrm{box}}$, giving $|\mathcal{T}_{\mathrm{box}}| \ge 10$.

   Summing over all three disjoint slabs and applying Fact 1 yields
   $$K^* \;\ge\; \mathrm{cross}(\ell_c, T) \;=\; |\mathcal{T}_{\mathrm{below}}| + |\mathcal{T}_{\mathrm{box}}| + |\mathcal{T}_{\mathrm{above}}| + 1 \;\ge\; a_c^{\mathrm{tot}} + b_c^{\mathrm{tot}} + 11 + i_{\mathrm{below}} + i_{\mathrm{above}} \;=\; K^* + i_{\mathrm{below}} + i_{\mathrm{above}}.$$
   Hence $i_{\mathrm{above}} = 0$. In particular, if band $c$ hosts a literal in clause $C_j$, its vertical bar $e_V(c, 3n + j)$ must belong to $T$, which crosses and therefore **forbids** the horizontal bar $e_H(c, 3n + j)$ from belonging to $T$.
4. **Every clause $C_j$ is satisfied by $\tau$:** If all $|C_j|$ literals of $C_j$ evaluated to $\mathrm{FALSE}$ under $\tau$, then by Step 3 all $|C_j|$ horizontal bars $e_H(c, 3n + j)$ ($c \in C_j$) would be missing from $T$, giving $i_{3n + j} \ge |C_j| > |C_j| - 1 = i_{\mathrm{allow}}(3n + j)$, a contradiction. Thus $\tau$ satisfies $\Phi$. $\square$

---

### 5.2 Completeness ($\Phi$ satisfiable $\implies \mathrm{Cr}\text{-}\Delta(P(\Phi)) \le K^*$)

**Lemma 6 (Completeness).** *If $\Phi$ has a satisfying truth assignment $\tau$, then $P(\Phi)$ admits a triangulation $T(\Phi, \tau)$ with $\mathrm{Cr}(T(\Phi, \tau)) \le K^*$.*

*Proof.* Construct $T := T(\Phi, \tau)$ as follows:
1. **Bookend Dyadic Laser-Walls:** Triangulate all $2R + 2C$ walls using their standard triangulation from Section 3.2, and add the four outer bounding-square boundary chains on $x = \pm B$ and $y = \pm B$.
2. **Core variable & clause bars according to $\tau$:**
   - For each variable $i$: if $\tau(x_i) = \mathrm{TRUE}$, omit $e_i^+$ and include the vertical bar $(M_i, (3i+1)\Delta) \text{--} (M_i, (3i+2)\Delta)$, while including $e_i^-$ and omitting the vertical bar on $M'_i$. If $\tau(x_i) = \mathrm{FALSE}$, do the exact opposite (include $e_i^+$, omit $e_i^-$).
   - For each clause $j$ and each literal column $c \in C_j$: if the literal evaluates to $\mathrm{TRUE}$ under $\tau$, include $e_H(c, 3n + j)$ and omit $e_V(c, 3n + j)$; if $\mathrm{FALSE}$, include $e_V(c, 3n + j)$ and omit $e_H(c, 3n + j)$.
3. **Core grid, splitter cells, and outer quadrants:**
   - Include all non-omitted horizontal and vertical grid edges of $P_{\mathrm{core}}$ (except vertical edges across variable $i$'s 4-line gap on $c_{i, 1}, c_{i, 2}, c_{i, 3}$).
   - Triangulate every rectangular grid cell with an upper-left diagonal, except flip to an upper-right diagonal in: (i) the vertical strip of $c_{i, k}$ immediately below `FullBot(i)` and immediately above `FullTop(i)`, and (ii) the empty core cell immediately below `VarBand(i)` right of $R_i$ and $R'_i$.
   - Triangulate each 8-vertex hollow variable/literal box symmetrically: when the horizontal bar is present, connect the top and bottom middle points to both left and right endpoints of the horizontal bar; when the vertical bar is present, connect the left and right middle points to both top and bottom endpoints of the vertical bar.
   - Connect the inner shield anchors of each wall to the nearest corners of the extended core perimeter $\{-d, 8n\Delta + d\} \times \{-d, R\Delta + d\}$, and complete the remaining empty quadrant polygons outside the extended core and wall hulls arbitrarily (by ear-clipping).

**Exact verification of $\mathrm{Cr}(T) \le K^*$ over all lines $\ell \subset \mathbb{R}^2$ avoiding $P(\Phi)$:**

First check the axis-parallel central lines:
- On every horizontal band $g$: `FullBot(i)` and `FullTop(i)` have $i_g = 0$; `VarBand(i)` has exactly $1$ missing horizontal edge ($e_i^+$ or $e_i^-$); `ClauseBand(j)` has at most $|C_j| - 1$ missing horizontal edges (since $\tau$ satisfies $C_j$). Each strip cell has $1$ diagonal, each present/absent 1-point hollow box contributes $0$ or $+1$ extra triangle, and each cap contributes $+2$, yielding $\mathrm{cross}(\ell_g, T) \le a_g^{\mathrm{tot}} + b_g^{\mathrm{tot}} + i_{\mathrm{allow}}(g) + 3 = K^*$.
- On every vertical band $c$ of variable $i$: below `FullBot(i)` and above `FullTop(i)` all edges on $x_0(c), x_1(c)$ are present except possibly $1$ missing edge at $c$'s clause literal when that literal is $\mathrm{TRUE}$ ($i_{\mathrm{clause}} \in \{0, 1\}$). Inside $[3i\Delta, (3i+2)\Delta + d]$, the crossing count is $10$ if $c$'s polarity is $\mathrm{TRUE}$ (variable bar absent $\implies 8$ interior edges strictly between the two rungs) and $11$ if $\mathrm{FALSE}$ ($9$ interior edges). Since $\tau$ never sets both $c$'s polarity to $\mathrm{FALSE}$ and $c$'s clause literal to $\mathrm{TRUE}$, we have $\mathrm{is\_var\_false} + i_{\mathrm{clause}} \le 1$, giving $\mathrm{cross}(\ell_c, T) \le a_c^{\mathrm{tot}} + b_c^{\mathrm{tot}} + 11 = K^*$.

Now let $\ell \subset \mathbb{R}^2$ be **any** line avoiding $P(\Phi)$, with slope $s \in \mathbb{R} \cup \{\infty\}$. Let $E_{\mathrm{ext}}$ be the number of edges of $T$ not lying strictly inside any of the $2R + 2C$ dyadic wall interiors. By Lemma 3(4) and Euler's formula,
$$E_{\mathrm{ext}} \;\le\; 3\bigl(N_{\mathrm{core}} + (2R + 2C)(4 h_{\max} + 12) + 4\bigr) \;=\; 3 N_{\mathrm{core}} + 24(R + C)(h_{\max} + 3) + 12.$$
We partition all lines into four exhaustive cases:

- **Case 1 (Oblique lines: $\frac{2d}{\mathrm{sp}} \le |s| \le \frac{\mathrm{sp}}{2d}$):** By Lemma 3(2), $\ell$ crosses at most $12 h_{\max} + 10$ edges in each of the $2R + 2C$ dyadic walls. Hence
  $$\mathrm{cross}(\ell, T) \;\le\; E_{\mathrm{ext}} + (2R + 2C)(12 h_{\max} + 10) \;\le\; 3 N_{\mathrm{core}} + (R + C)(48 h_{\max} + 92) + 12 \;<\; 2 M_{\mathrm{base}} \;<\; K^*.$$
- **Case 2 (Near-horizontal $|s| < \frac{2d}{\mathrm{sp}}$ failing to hit BOTH central strips of a single band $g$):** By Lemma 3(2), $\ell$ crosses at most $2C(12 h_{\max} + 10)$ edges across all $2C$ vertical walls. Since $|s| < \frac{2d}{\mathrm{sp}}$, Lemma 4(2) guarantees that $\ell$ cannot intersect both $\mathrm{BDW}^{(L)}(g_1)$ and $\mathrm{BDW}^{(R)}(g_2)$ for $g_1 \neq g_2$; nor can it intersect two left walls (vertical gap $\ge 0.9\Delta$ across width $L_W$, requiring $|s| \ge 0.9\Delta / L_W = 1.8 \gg 2d/\mathrm{sp}$) or two right walls. Thus $\ell$ hits at most one band $g$'s walls, and by hypothesis fails to enter the open central strip $(y_0(g), y_1(g))$ of at least one of $\mathrm{BDW}^{(L)}(g)$ or $\mathrm{BDW}^{(R)}(g)$. By Lemma 3(3), the wall whose central strip $\ell$ avoids contributes at most $\frac{3}{2} M_{\max} + 4 h_{\max} + 6$ crossings. On the other wall (even if $\ell$ enters its central strip and exits into pyramid layers), partitioning the wall into its $m - 1 \le M_{\max}$ unit $\mathrm{sp}$-columns shows that in every column $\ell$ stays in a single horizontal layer of density $\le 2$ edges per column (the central strip has density $2$, Layer $\pm 1$ has density $\le 3/2$, Layers $\pm r$ for $r \ge 2$ have density $\le 1$) and by monotonicity crosses at most $2 h_{\max} + 1$ horizontal layer boundaries (contributing at most $6 h_{\max} + 8$ transition and cap edges in total), giving an unconditional bound of at most $2 M_{\max} + 6 h_{\max} + 8$ crossings. Summing yields
  $$\mathrm{cross}(\ell, T) \;\le\; \frac{7}{2} M_{\max} + 10 h_{\max} + 14 + 2C(12 h_{\max} + 10) + E_{\mathrm{ext}} \;\le\; \frac{7}{2} M_{\mathrm{base}} + 7 N_{\mathrm{core}} + (R + C)(48 h_{\max} + 100) + 100 \;<\; 4 M_{\mathrm{base}} \;<\; K^*,$$
  where $10 h_{\max} \le 24 R h_{\max}$ since $R \ge 4$.
- **Case 3 (Near-horizontal $|s| < \frac{2d}{\mathrm{sp}}$ entering BOTH open central strips $(y_0(g), y_1(g))$ of $\mathrm{BDW}^{(L)}(g)$ and $\mathrm{BDW}^{(R)}(g)$ for the same band $g$):** Let $x_L \in [-B + \alpha, -B + \alpha + L_W]$ and $x_R \in [B - \alpha - L_W, B - \alpha]$ be points where $\ell$ lies in $(y_0(g), y_1(g))$. Then:
  1. $x_R - x_L \ge 2B - 2\alpha - 2 L_W \ge 2\Delta = 4 L_W$, so the slope of $\ell$ obeys $|s| \le \frac{d}{x_R - x_L} \le \frac{d}{4 L_W}$.
  2. By convexity of $[x_L, x_R] \supset [-d, 8n\Delta + d]$, $\ell$ lies strictly inside $(y_0(g), y_1(g))$ across the entire extended core $[-d, 8n\Delta + d]$ and all inner wall vertices in $[x_L, x_R]$, hence separates the exact same core vertices as the horizontal line $\ell_g: y = y_0(g) + d/2$.
  3. Across the span $\le L_W + \alpha < 2 L_W$ from $x_L$ to $-B$ (and from $x_R$ to $+B$), the $y$-coordinate of $\ell$ changes by at most $|s| \cdot (L_W + \alpha) < \frac{d}{2} < d$. Consequently, $\ell$ lies strictly inside $(y_0(g) - d,\; y_0(g) + 2d)$ across all of $[-B, +B]$, so $\ell$ crosses **no** pyramid vertex on $y_0(g) - d$ or $y_0(g) + 2d$ and **no** bookend vertex $BL_g, TL_g, BR_g, TR_g$.
  4. Therefore, relative to $\ell_g$, the only vertices of $P(\Phi)$ that change sides are a (possibly empty) outer prefix/suffix $P_{\mathrm{bot}} \subseteq L_0^{(L)} \cup L_0^{(R)}$ moving from below $\ell_g$ to above $\ell$, and a (possibly empty) opposite-end outer prefix/suffix $P_{\mathrm{top}} \subseteq L_1^{(L)} \cup L_1^{(R)}$ moving from above $\ell_g$ to below $\ell$. Because $P_{\mathrm{bot}}$ and $P_{\mathrm{top}}$ lie on opposite walls (separated by $[x_L, x_R]$), no edge connects $P_{\mathrm{bot}}$ to $P_{\mathrm{top}}$, and moving a contiguous outer prefix/suffix $P_{\mathrm{bot}}$ across $\ell$ changes the crossing count by exactly
     $$\Delta(P_{\mathrm{bot}}) \;=\; \mathbf{1}[P_{\mathrm{bot}} \neq \emptyset] + \sum_{v \in P_{\mathrm{bot}}} \bigl(\deg_{\mathrm{down}}(v) - \deg_{\mathrm{up}}(v)\bigr).$$
     By Lemma 3(1), if $P_{\mathrm{bot}} \neq \emptyset$, it contains an outermost wall endpoint ($L_0^{(L)}[0]$ or $L_0^{(R)}[-1]$) with $\deg_{\mathrm{down}} - \deg_{\mathrm{up}} = -1$, and every other vertex in $P_{\mathrm{bot}}$ has $\deg_{\mathrm{down}} - \deg_{\mathrm{up}} \le 0$; hence $\Delta(P_{\mathrm{bot}}) \le 1 + (-1) = 0$. Symmetrically $\Delta(P_{\mathrm{top}}) \le 0$. Therefore
     $$\mathrm{cross}(\ell, T) \;=\; \mathrm{cross}(\ell_g, T) + \Delta(P_{\mathrm{bot}}) + \Delta(P_{\mathrm{top}}) \;\le\; \mathrm{cross}(\ell_g, T) \;\le\; K^*.$$
- **Case 4 (Near-vertical $|1/s| < \frac{2d}{\mathrm{sp}}$):** Exact $90^\circ$-rotated counterpart of Cases 2–3, yielding $\mathrm{cross}(\ell, T) \le K^*$.

Hence $\mathrm{Cr}(T) \le K^*$. $\square$

---

*Proof of Theorem 1.* Combine Proposition 1 ($\mathsf{NP}$-membership), Proposition 2 ($\mathsf{NP}$-completeness of `(3, B2)-SAT`), the polynomial-time, polynomial-coordinate construction of $(P(\Phi), K^*)$ in Section 4, Lemma 5 (Soundness), and Lemma 6 (Completeness). $\blacksquare$
