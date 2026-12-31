---
source: https://arxiv.org/abs/1310.8245v1 (Section 4, lines 896-898 of yoo.tex)
status: reported
owner: scout-5
updated: 2026-12-31T04:56:00Z
identifiers: 1310.8245, Mamageishvili, Mihalak, Muller, Tree Nash Equilibria in the Network Creation Game, 1.3n, LP upper bound
---

# LP Strategy-Change Bound of `alpha <= 1.3n` in the Network Creation Game

## Primary Source & Verbatim Conjecture

- Paper: Akaki Mamageishvili, Matúš Mihalák, Dominik Müller, *Tree Nash Equilibria in the Network Creation Game*, `arXiv:1310.8245v1` (`cs.GT`, 2013-10-30), Section 4 ("Small cycles and experimental results", `yoo.tex` lines 896–898; also summarized in Abstract line 61 and Intro lines 224–227).
- Verbatim quote (Sec. 4, lines 896–898):
  > "The largest upper bound of $1.3n$ on $\alpha$ appears for $c=13$, and then only decreases, which is why we conjecture: the upper-bound of $\alpha \leq 1.3n$ can be proved by the considered strategy changes."
- Verbatim quote (Intro, lines 224–227):
  > "Using the same ideas, we show that if a non-tree Nash equilibrium has girth at most 10, then $\alpha \leq 1.3 n$. By further experimental results, we conjecture that this holds for any girth, i.e., that non-tree Nash equilibria can appear only for $\alpha \leq 1.3 n$."
- Context:
  - In the sum Network Creation Game on $n$ vertices with edge cost $\alpha > 0$, each vertex chooses a set of incident edges to buy; cost is $\alpha \cdot \deg_{\text{bought}}(v) + \sum_{u} d_G(v, u)$.
  - For a cycle $C = (v_0, \ldots, v_{c-1})$ of girth $c$ in a non-tree NE, vertices are partitioned into $V_d$ by normalized outer distance vectors $d = (d_0, \ldots, d_{c-1}) \in \{0,\ldots,c-1\}^c$ with $\min_i d_i = 0$ ($|D| = c^c - (c-1)^c$), with $\sum_{d \in D} |V_d| = 1$ (normalized fraction of $n$).
  - The "considered strategy changes" (Sec. 4, lines 845–855) are:
    1. strategy changes from Theorem `thm:no_short_cycle` (deleting two adjacent bought cycle edges and buying one edge to $a_i$ for $i=2,\ldots,c-2$; or deleting one bought cycle edge);
    2. buying one extra edge (to another vertex of the cycle);
    3. swapping an edge of the cycle with a new edge towards a vertex of the cycle.
  - Note: For $c \le 7$, exact LP gives $\alpha \le 1$; for $c=8$, $191/185$; for $c=9$, $13/12$; for $c=10$, $1.2$. For $c=11..15$, the authors only sampled $2^c$ extreme $\{0,c-1\}^c$ variables plus $2^c$ random variables (and not all orientations)!

## Gate 1 Novelty Receipt (2026-12-30T11:30Z)

- `tools/novelty_grep.py 1310.8245 Mamageishvili`: `1310.8245` has `0` hits; `Mamageishvili` hits only an unrelated liquid-democracy paper.
- `tools/isitsolved_watch.py query 1310.8245`: `counts={}`.
- `tools/arxiv_fetch.py query`:
  - `all:"network creation game" AND all:"1.3"` -> `0` results.
  - `all:"network creation game" AND all:"tree" AND submittedDate:[201401010000 TO 202612312359]` -> `10` results including Dippel–Vetta `2106.05175v1` ($\alpha > 3n - 3$) and `2310.08663v1` ($\alpha > 2n$). Neither addresses whether `1310.8245`'s specific LP bound exceeds `1.3n` for some girth $c \ge 11$ (nor does $\alpha > 2n$ settle the `[n, 2n)` tree conjecture gap).
- `search_web`: `"1310.8245" OR "Mamageishvili" "1.3n" network creation game tree conjecture` -> refers only to `1310.8245`.
- `gh search code '"1205.3077" OR "1310.8245" OR "1304.6806"'`: `no code results matched your search`.
- Not covered: Semantic Scholar HTTP 429; OpenAlex `filter=cites:` skipped (429 until 2026-12-31T04:40Z).
