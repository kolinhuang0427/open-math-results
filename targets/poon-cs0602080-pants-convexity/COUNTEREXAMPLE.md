# Disproof: Shortest Non-Crossing Pants Decompositions Need Not Be Convex (`arXiv:cs/0602080`)

## 1. Exact Target Statement & Source Verification

From S.-H. Poon and S. Thite, *Pants Decomposition of the Punctured Plane*, EuroCG 2006 (`arXiv:cs/0602080`, `pants-eurocg06.tex`, `\section{Work in progress}`, Section 6, lines 419–421; note `TARGET.md` cites "Section 5" due to misnumbering):

> "Are the cycles in a shortest (non-crossing) pants decomposition always convex? If not, how much longer than optimum is a convex pants decomposition?"

**Answer to the primary question: NO.** There exists a $6$-point set $P \subset \mathbb{Z}^2$ in strictly general position (no three points collinear) for which **no** shortest non-crossing pants decomposition of $\Sigma = \mathbb{E}^2 \setminus P$ consists solely of convex cycles.

Moreover, our counterexample works simultaneously under:
- **Strictly disjoint** simple closed curves in $\mathbb{E}^2 \setminus P$ (explicit integer polygons disjoint from each other and from $P$),
- **Non-crossing** decompositions allowing touching at vertices/segments (counting subsegment multiplicity, as in Poon–Thite §1, lines 74–79),
- Both **including** the outermost cycle $C_0$ ($5$ cycles, matching Figure 1 of Poon–Thite) and **excluding** $C_0$ ($4$ inner cycles, if the unbounded region itself is treated as a pant).

**Scope disclosure on the second sentence:** This note establishes rigorous quantitative lower bounds on the worst-case convexity ratio $\sup_P \mathrm{opt}_{\mathrm{cvx}}(P) / \mathrm{opt}(P)$ ($> 1.0041$ in the touching limit, $> 1.0036$ for the explicit strictly disjoint integer realization; up to $\approx 1.004237$ in the $6$-point trapezoid family as $y_4 \to 0^+$). Determining the exact worst-case ratio (and an optimal upper bound as $n \to \infty$) remains open.

---

## 2. Counterexample Construction ($n = 6$, General Position)

Define $P = \{p_0, p_1, p_2, p_3, p_4, p_5\} \subset \mathbb{Z}^2$ as a symmetric isosceles trapezoid $\{p_0, p_1, p_2, p_3\}$ together with a point $p_4$ placed just inside the bottom base and a point $p_5$ placed below it:
$$p_0 = (-10000, 0), \quad p_1 = (-7000, 10000), \quad p_2 = (10000, 0),$$
$$p_3 = (7000, 10000), \quad p_4 = (0, 100), \quad p_5 = (0, -15000).$$

**General position:** All $\binom{6}{3} = 20$ triples of points in $P$ have nonzero orientation determinant (`cross != 0`), verified mechanically in `scout-1-verify.py`. Furthermore, $p_4$ lies strictly in the interior of the convex trapezoid $\mathrm{conv}(p_0, p_1, p_2, p_3)$, while $p_5$ lies strictly outside it.

### Intuition
In the optimal non-convex decomposition with binary tree $(((p_0, p_1), (p_2, p_3)), (p_4, p_5))$, the cycle $C_1$ encloses $\{p_0, p_1, p_2, p_3\}$ by making a tiny upward dent at the reflex vertex $p_4$, adding only $2\big(\sqrt{10000^2 + 100^2} - 10000\big) \approx 1.00$ to the trapezoid perimeter $\approx 54880.61$. Meanwhile, the two trapezoid legs $\{p_0, p_1\}$ and $\{p_2, p_3\}$ are cheap ($\approx 10440.31$ each), and $p_4, p_5$ are paired cleanly ($2 \cdot 15100 = 30200$).

Any **convex** decomposition is forbidden from forming the node $\{p_0, p_1, p_2, p_3\}$ (since $p_4 \in \mathrm{int}(\mathrm{conv}(p_0, p_1, p_2, p_3))$). Its cheapest alternative splits the pair $\{p_4, p_5\}$ away from $\{p_0, p_1\}$ to form $\{p_2, p_3, p_4, p_5\}$, incurring an extra $\approx 811.22$ in perimeter (over $0.41\%$ of the entire $5$-cycle decomposition length).

### Strictly Disjoint Realization in $\mathbb{E}^2 \setminus P$
We exhibit five explicit counter-clockwise simple integer polygons forming a valid pants decomposition of $\Sigma = \mathbb{E}^2 \setminus P$ with pairwise disjoint boundaries and avoiding all points of $P$:
- $C_A = ((-10000, -1),\, (-6999, 10000),\, (-7000, 10001),\, (-10001, 0))$ enclosing $\{p_0, p_1\}$,
- $C_B = ((10000, -1),\, (10001, 0),\, (7000, 10001),\, (6999, 10000))$ enclosing $\{p_2, p_3\}$,
- $C_2 = ((-1, -15000),\, (0, -15001),\, (1, -15000),\, (1, 100),\, (0, 101),\, (-1, 100))$ enclosing $\{p_4, p_5\}$,
- $C_1 = ((-10004, -2),\, (0, 104),\, (10004, -2),\, (7003, 10003),\, (-7003, 10003))$ enclosing $\{p_0, p_1, p_2, p_3\}$ (strictly reflex at $(0, 104)$ since $\mathrm{cross}((-10004,-2),(0,104),(10004,-2)) = -2 \cdot 10004 \cdot 106 < 0$),
- $C_0 = ((-10008, -3),\, (0, -15005),\, (10008, -3),\, (7006, 10006),\, (-7006, 10006))$ enclosing $P$.

Nesting ($C_A, C_B \subset \mathrm{int}(C_1)$ and $C_1, C_2 \subset \mathrm{int}(C_0)$), pairwise exteriority ($C_A$ vs $C_B$, $C_A$ vs $C_2$, $C_B$ vs $C_2$, $C_1$ vs $C_2$), simplicity, and exact puncture containment are all verified by exact division-free integer geometry in `scout-1-verify.py`.

The five bounded regions inside $C_0$ are:
1. inside $C_A$ minus $\{p_0, p_1\}$ (pant),
2. inside $C_B$ minus $\{p_2, p_3\}$ (pant),
3. inside $C_1$ minus $C_A, C_B$ (pant),
4. inside $C_2$ minus $\{p_4, p_5\}$ (pant),
5. inside $C_0$ minus $C_1, C_2$ (pant),
together with the single unbounded exterior component of $C_0$. (Thus $5$ cycles partition $\mathbb{E}^2 \setminus P$ into $5$ pants plus one unbounded annulus around $\infty$, matching Poon–Thite §1 and Figure 1.)

### Touching-Limit Realization
In Poon–Thite's touching-allowed model (subsegments counted with multiplicity), the limiting cycles are the doubled segments $(p_0, p_1)$, $(p_2, p_3)$, $(p_4, p_5)$, the simple non-convex pentagon $(p_0, p_4, p_2, p_3, p_1)$ (strictly reflex at $p_4$), and the convex hull pentagon $(p_0, p_5, p_2, p_3, p_1)$. Its total length is $\approx 197778.9648$.

---

## 3. Complete Lower Bound Against Every Convex Pants Decomposition

**Lemma.** Let $\Pi_{\mathrm{cvx}}$ be any valid non-crossing pants decomposition of $\mathbb{E}^2 \setminus P$ (touching allowed or strictly disjoint) in which every cycle is convex (bounds a compact convex set $K_C \subset \mathbb{E}^2$ with boundary $C$ and $|C| = \mathrm{per}(K_C)$). Then:
1. The containment relation on $\Pi_{\mathrm{cvx}}$ forms a full rooted binary tree $T$ with the $6$ punctures of $P$ as leaves and $5$ internal nodes, each labeled by the subset $S \subseteq P$ ($|S| \ge 2$) of punctures enclosed by its cycle $C_S$ (with root $S = P$).
2. For every internal node $S$, no point $p \in P \setminus S$ lies strictly inside $\mathrm{conv}(S)$.
   *Proof:* Since $S \subseteq K_{C_S}$ and $K_{C_S}$ is convex, $\mathrm{conv}(S) \subseteq K_{C_S}$, hence $\mathrm{int}(\mathrm{conv}(S)) \subseteq \mathrm{int}(K_{C_S})$. Every $p \in P \setminus S$ lies outside $\mathrm{int}(K_{C_S})$, so $p \notin \mathrm{int}(\mathrm{conv}(S))$.
3. For every internal node $S$, $|C_S| \ge \mathrm{per}(\mathrm{conv}(S))$, where for $|S| = 2$ with $S = \{u, v\}$ we set $\mathrm{per}(\mathrm{conv}(\{u, v\})) := 2\|u - v\|$.
   *Proof:* Since $\mathrm{conv}(S) \subseteq K_{C_S}$ are compact convex subsets of $\mathbb{E}^2$, Cauchy's projection formula gives $\mathrm{per}(A) = \int_0^\pi w_A(\theta)\,d\theta$ where $w_A(\theta)$ is the width of $A$ in direction $\theta$. Because $w_{\mathrm{conv}(S)}(\theta) \le w_{K_{C_S}}(\theta)$ for all $\theta$, we have $\mathrm{per}(\mathrm{conv}(S)) \le \mathrm{per}(K_{C_S}) = |C_S|$. For $S = \{u, v\}$ at distance $d = \|u - v\|$, $w_{\mathrm{conv}(S)}(\theta) = d|\cos(\theta - \theta_0)|$, yielding $\int_0^\pi d|\cos(\theta - \theta_0)|\,d\theta = 2d$.

Consequently, **even ignoring all sibling non-crossing constraints** (and allowing cycles to touch points of $P \setminus S$ on their boundaries), $|\Pi_{\mathrm{cvx}}|$ is at least
$$M_{\mathrm{total}} := \min_{T \in \mathcal{T}_{\mathrm{rel}}} \sum_{S \in \mathrm{int}(T)} \mathrm{per}(\mathrm{conv}(S)),$$
where $\mathcal{T}_{\mathrm{rel}}$ is the set of all full rooted binary trees on $\{0, 1, 2, 3, 4, 5\}$ such that $\mathrm{int}(\mathrm{conv}(S)) \cap (P \setminus S) = \emptyset$ for every internal node $S$. (Similarly, excluding $C_0$, the sum of the $4$ inner cycle lengths is at least $M_{\mathrm{inner}} := M_{\mathrm{total}} - \mathrm{per}(\mathrm{conv}(P))$.)

---

## 4. Exact Pure-Integer Verification Summary

`notes/scout-1-verify.py` verifies every claim above using pure integer arithmetic (`SCALE = 10^6`, 17 checked integer witnesses $L$ with $L^2 \le \mathrm{SCALE}^2 \cdot D < (L + 1)^2$, zero floats, zero divisions, AST self-audit):

| Quantity | Value (scaled by $10^6$) | Decimal |
|---|---|---|
| Total binary trees on 6 leaves | $945$ | — |
| Relaxed convex-admissible trees ($\mathcal{T}_{\mathrm{rel}}$) | $570$ | — |
| `NC_DISJOINT_INNER_UP` (4 inner polygons) | $\le 126883409652$ | $\approx 126883.41$ |
| `NC_DISJOINT_TOTAL_UP` (5 polygons incl. $C_0$) | $\le 197862130844$ | $\approx 197862.13$ |
| `IDEAL_TOTAL_UP` (touching limit, 5 cycles) | $\le 197778964804$ | $\approx 197778.96$ |
| `MIN_CVX_INNER_LOW` (min over all 570 trees) | $\ge 127654056956$ | $\approx 127654.06$ |
| `MIN_CVX_TOTAL_LOW` (min over all 570 trees) | $\ge 198590182726$ | $\approx 198590.18$ |
| Optimal convex tree witness | `((0,1),((2,3),(4,5)))` | (tied with `(((0,1),(4,5)),(2,3))`) |
| `GAP_DISJOINT_INNER` | $\ge 770647304$ | $> 770.64$ |
| `GAP_DISJOINT_TOTAL` | $\ge 728051882$ | $> 728.05$ |
| `GAP_IDEAL_TOTAL` | $\ge 811217922$ | $> 811.21$ |

Exact integer ratio checks verified by `scout-1-verify.py`: `MIN_CVX_TOTAL_LOW * 10000 > IDEAL_TOTAL_UP * 10041` (ratio $> 1.0041$) and `MIN_CVX_TOTAL_LOW * 10000 > NC_DISJOINT_TOTAL_UP * 10036` (ratio $> 1.0036$). *(Also checked: `AST_SELF_AUDIT=PASS`, `nodes=4456`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `WITNESSES=17`, `COLLINEAR_TRIPLES=0`, `ALL_CHECKS_PASSED`, exit `0`.)*

Therefore:
$$\mathrm{opt}(P) \le |\Pi_{\mathrm{disjoint}}| < M_{\mathrm{total}} \le \mathrm{opt}_{\mathrm{cvx}}(P),$$
and symmetrically without $C_0$, so **no** shortest pants decomposition of $\mathbb{E}^2 \setminus P$ is convex.

*(Note: Adding sibling non-crossing checks leaves the minimum convex cost unchanged at $\approx 198590.18$, reducing admissible trees from $570$ to $465$. By scale invariance, the same gap ratio applies to $(-100, 0), (-70, 100), (100, 0), (70, 100), (0, 1), (0, -150)$.)*

---

## 5. Gate 1 Novelty Receipt (`2026-12-29T22:25Z`)

- `tools/novelty_grep.py "pants decomposition" "punctured plane"`: 27 lines / 16 files; zero relevant hits (unrelated `1337isnot1337` Guth level-lengths / universal-pants-families and `2612.09931` Hausdorff gauge).
- `tools/isitsolved_watch.py query "pants decomposition"`: 2 hits, unrelated report `48ab8cefaf67` (4-manifold pants decompositions).
- `tools/arxiv_fetch.py query 'all:"pants decomposition" AND all:"punctured plane"' --max-results 10`: 1 hit, primary `cs/0602080v1` only.
- `tools/arxiv_fetch.py query 'all:"pants decomposition" AND all:"shortest" AND all:"convex"' --max-results 10`: 0 hits.
- DataCite `10.48550/arXiv.cs/0602080`: primary record only (`2006`); DataCite title query timed out (15 s).
- OpenCitations v2 `citations/doi:10.48550/arxiv.cs/0602080`: `[]`.
- CrossRef title query (`rows=5`): 5 unrelated hits (topological pants graphs, Bers' theorem, connections).
- GitHub repo search (`"pants decomposition" "convex" plane`): `total=0`.
- `search_web` (`"pants decomposition" "punctured plane" "convex" counterexample OR non-convex` and `"Poon" "Thite" "Pants Decomposition of the Punctured Plane"`): no resolution or counterexample found; EuroCG 2006 PDF confirms open status.
- Resource limits: OpenAlex daily budget HTTP `429`; Semantic Scholar intermittently `429`.
