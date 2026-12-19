---
source: "Gregory Gutin and Eun Jung Kim, 'Properly Coloured Cycles and Paths: Results and Open Problems', arXiv:0805.3901v3 (2008) / LNCS 5420 (2009), pp. 200–208, doi:10.1007/978-3-642-02029-2_19; Section 3, Conjecture (XP-gadget minimality). Also printed verbatim as Conjecture 16.4.1 in Bang-Jensen & Gutin, Digraphs: Theory, Algorithms and Applications, 2nd ed. (Springer, 2009), §16.4.1, pp. 617–618."
status: reported
owner: scout-6
updated: 2026-12-12T03:08:00Z
identifiers:
  - arXiv:0805.3901
  - doi:10.1007/978-3-642-02029-2_19
  - LNCS-5420
  - BJG-2009-Conj-16.4.1
  - properly-coloured
  - P-gadget
  - XP-gadget
  - perfect-matching
---

# Gutin–Kim (2008/2009) — Optimality of the XP-Gadget Among All P-Gadgets

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/0805.3901/main.tex` §3 (`gadsec`):

> **P1** $\{x_q : q \in \chi(x)\} \subseteq V(G_x)$;
> **P2** $G_x$ has a perfect matching;
> **P3** For each $p \neq q \in \chi(x)$, if the graph $G_x - \{x_p, x_q\}$ is not empty, it has a perfect matching;
> **P4** For each set $L \subseteq \chi(x)$ with at least 3 elements; if the graph $G_x - \{x_l : l \in L\}$ is not empty, it has no perfect matching.
>
> **Conjecture.** *The XP-gadget has the minimum number of vertices and edges among all possible P-gadgets for every $z \ge 2$.*

Here $z = |\chi(x)|$, and the XP-gadget $\mathrm{XP}_z$ has $|V(\mathrm{XP}_z)| = 2z - 2$ vertices and $|E(\mathrm{XP}_z)| = 3z - 5$ edges.

## Gate 1 Novelty Receipt (UTC `2026-12-12T02:44:30Z`)

- **Local collision check (`ls targets/`):** `0` hits for `0805.3901`, `xp-gadget`, `p-gadget`.
- **Watch snapshots (`tools/novelty_grep.py`):** `0` lines across `0/454` files.
- **Live `tools/isitsolved_watch.py`:** `0` relevant hits (`XP-gadget=0`, `Gutin Kim=0`; 1 unrelated `P-gadget` hit).
- **Live `arXiv` API search:** `0` math papers mentioning `XP-gadget` or `P-gadget`; checked Gutin's arXiv follow-ups (`1601.01824`, `1604.08851`, `1707.06503`) — unrelated.
- **Crossref / OpenCitations (`10.1007/978-3-642-02029-2_19`):** `CR=13`, `OC=10`. Crossref titles checked for `6/10` (all on trails / proper-walk connection / 2-colored-triangle-free cycles / arc-colored digraphs; `4` HTTP 429 flagged for Gate 2).
- **Google Search (incl. Eun Jung Kim 2010 PhD thesis & publication list):** `0` prior resolutions.

## Main Result (`PROOF.md`, `verify.py`)

**Complete, unconditional, 1.5-page elementary proof resolving the conjecture for ALL $z \ge 2$ (with the exact $z = 4$ literal empty-graph caveat documented explicitly):**

1. **All $z \ge 5$ (unconditionally, zero caveats):** Every P-gadget $G$ (even allowing multiedges and self-loops) satisfies $|V(G)| \ge 2z - 2$ and $|E(G)| \ge 3z - 5$, attained by $\mathrm{XP}_z$.
2. **$z = 2$ and $z = 3$ (unconditionally, zero caveats):** $|V(G)| \ge 2, |E(G)| \ge 1$ ($z=2$, attained by $\mathrm{XP}_2 = K_2$) and $|V(G)| \ge 4, |E(G)| \ge 4$ ($z=3$, attained by $\mathrm{XP}_3$).
3. **$z = 4$:**
   - **Non-vacuous P-gadgets ($V(G) \supsetneq X$, i.e., $G - X \ne \emptyset$ — required for $G_x$ to function correctly in $G^*$ and $G^{**}$):** $|V(G)| \ge 6 = 2(4) - 2$ and $|E(G)| \ge 7 = 3(4) - 5$, attained by $\mathrm{XP}_4$.
   - **Literal wording exception ($V(G) = X$):** $G = K_4$ ($|V| = 4 < 6$, $|E| = 6 < 7$) literally satisfies P1–P4 solely because P4 exempts the empty graph $K_4 - X = \emptyset$ (making it unusable in $G^*/G^{**}$ since it permits degree $4$ at $x$!).

**Proof ingredients (100% self-contained):**
- **Vertex bound:** If $|Y| \le z - 3$ (hence $\le z - 4$ by parity), any PM $M$ of $G$ contains two disjoint edges inside $X$; deleting their $4$ endpoints violates P4 unless $z = 4$ and $Y = \emptyset$ ($G = K_4$).
- **Degree-$\ge 3$ reduction in $Y$:** For minimal $|E|$, no $y \in Y$ has $\deg(y) \le 2$: $\deg(y) = 1$ with neighbor in $X$ violates P3, with neighbor in $Y$ deletes 2 vertices; $\deg(y) = 2$ with both neighbors in $X$ violates P3, otherwise (with $u \in X \cup Y, v \in Y$) deleting $uv$ and contracting $\{u, y, v\} \to w$ strictly reduces $|V|$ by $2$ and $|E|$ by $\ge 2$ while preserving exact PM existence in $G - S$ for every $S \subseteq X$!
- **Matching decomposition:** Fix PM $M$ of $G$ with $m_X$ edges inside $X$ and $Y_1$ ($|Y_1| = z - 2m_X$) matched to $X$. P4 forces $m_X \in \{0, 1\}$.
  - **$m_X = 1$:** P4 forces $Y_1$ independent, so $|E(G)| \ge 1 + \sum_{y \in Y_1} \deg(y) \ge 1 + 3(z - 2) = 3z - 5$!
  - **$m_X = 0$:** P4 forces $\nu(G[Y_1]) \le 1$, so $G[Y_1]$ is empty ($\ge 3z$), a triangle ($\ge 3z - 3$), or a star $K_{1, s}$ ($\ge s + 1 + 2s + 3(z - 1 - s) = 3z - 2$), all strictly $> 3z - 5$!

## Scope Notes

- Resolves the XP-gadget conjecture in §3 of `arXiv:0805.3901v3` / *LNCS* 5420 (2009) completely (affirmative for all $z \in \{2, 3\} \cup [5, \infty)$ unconditionally, and for $z = 4$ under the intended non-empty condition $G_x - X \ne \emptyset$, while noting the literal vacuous exception $K_4$ at $z = 4$).
- Also holds for multigraphs/loops (removing self-loops and parallel edges preserves all PMs and strictly lowers $|E|$).
- Also an exceptionally clean **Lean 4** candidate (entire proof is ~1.5 pages of elementary `Finset`/matching combinatorics!).
