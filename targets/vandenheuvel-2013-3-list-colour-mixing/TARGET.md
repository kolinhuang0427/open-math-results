---
source: Jan van den Heuvel, "The Complexity of Change", Surveys in Combinatorics 2013 (LMS Lecture Note Series 409, Cambridge University Press, 2013), pp. 127–160 / arXiv:1312.2816v1, Section 3.1 (article.tex L555–585, L789–798)
status: reported
owner: coordinator
updated: 2026-12-17T17:50:00Z
identifiers: arXiv:1312.2816v1, 10.1017/CBO9781139506748.005, k-List-Colour-Mixing, 3-List-Colour-Mixing, list coloring mixing
---

# Target: Complexity Class of $k$-List-Colour-Mixing for $k \ge 3$ (Especially $3$-List-Colour-Mixing)

## Verbatim Statement (`arXiv:1312.2816v1`, `article.tex` L560–585, L789–798)

> Two remaining questions are the complexity class of \textsc{$k$-Colour-Mixing} for $k\ge4$ and \textsc{$k$-List-Colour-Mixing} for $k\ge3$. In view of the fact that \textsc{$k$-Colour-Path} and \textsc{$k$-List-Colour-Path} for those values of~$k$ are \textbf{PSPACE}-complete, one would expect the mixing variants to have a similar complexity. On the other hand, since the \textbf{coNP}-completeness of \textsc{3-Colour-Mixing} is obtained by a particular structure that needs to be present in a graph to fail to be 3-mixing, a similar graph-structural condition for mixing with more colours might well be possible.

And the exact problem definition from `article.tex` L553–585:
- Given a finite simple graph $G = (V, E)$, a list assignment $L$ with $|L(v)| \le k$ for every $v \in V$ (where $L(v)$ is a finite list of colours), an $L$-colouring is a proper vertex colouring $\varphi$ with $\varphi(v) \in L(v)$ for all $v \in V$.
- Two $L$-colourings are adjacent if they differ on exactly one vertex of $G$. The graph $G$ is **$L$-list-mixing** if for every two $L$-colourings $\alpha$ and $\beta$, one can transform $\alpha$ into $\beta$ by recolouring one vertex at a time while maintaining a valid $L$-colouring (i.e., the reconfiguration graph $\mathcal{C}_L(G)$ is connected).
- **\textsc{$k$-List-Colour-Mixing}:**
  - *Instance:* A graph $G$, list assignments $L(v)$ with $|L(v)| \le k$ for each vertex $v \in V$.
  - *Question:* Is $G$ $L$-list-mixing?

## Resolution Summary (`PROOF.md`)

**Answer: $\mathsf{PSPACE}$-complete for every fixed integer $k \ge 3$ (even for $k=3$ on bipartite graphs with total palette $\{0, 1, 2, 3, 4\}$).**

- **Membership in $\mathsf{PSPACE}$:** Iterating over all pairs $(\alpha, \beta) \in \prod_v L(v)$ in $O(n \log k)$ workspace and running Savitch's st-reachability check in $\mathcal{C}_L(G)$ decides $k$-List-Colour-Mixing in $\mathsf{PSPACE}$ (even when $k$ is part of the input).
- **$\mathsf{PSPACE}$-hardness for $k = 3$ (hence all $k \ge 3$):** Polynomial-time reduction from $\mathrm{Conn}(\mathcal{S}_3)$ (connectivity of $3$-CNF solution hypercubes $G(\varphi)$, proven $\mathsf{PSPACE}$-complete even on guaranteed-satisfiable formulas in Gopalan–Kolaitis–Maneva–Papadimitriou, *SIAM J. Comput.* 2009, Lemma 3.6 / `arXiv:cs/0609072v2`, Lemma 9) via a 4-vertex bipartite star gadget per 3-clause ($L(v_i) = \{0,1\}$, $L(u_{j,r}) = \{s_{j,r}, r+1\}$, $L(c_j) = \{2,3,4\}$). Proved exact support (Lemma 1), fiber connectivity (Lemma 2), and transition compatibility (Lemma 3), giving an exact component bijection between $G(\varphi)$ and $\mathcal{C}_L(G_\varphi)$.
- **Verification (`verify.py`):** Exact zero-float check `PASS` (`14/14` 1/2/3-clause polarity gadgets, `7` deterministic edge cases, `60/60` randomized 3-CNF component bijections; AST `floats=[], truedivs=[]`).
- **Remaining sibling question (excluded):** Uniform $k$-Colour-Mixing for $k \ge 4$ (where $L(v) = \{1, \dots, k\}$ for all $v$).

## Gate 1 Novelty Receipt (`2026-12-17T07:25:23Z`)

- **Local repo & `targets/`:** `ls targets/ | grep -iE "list-col|mixing|recol"` -> `0` matches for `List-Colour-Mixing` (only `bn-1412.3493-circular-mixing-q2` and `bousquet-2301.03417-conj3`).
- **`tools/novelty_grep.py "List-Colour-Mixing" "List-Color-Mixing" "list-colouring mixing" "list-coloring mixing"`:** `# 0 lines across 0/103 files in 0.08s`.
- **`tools/isitsolved_watch.py query "List-Colour-Mixing" "3-Mixing" "4-To-3" "Cereceda"`:** `0` relevant hits (`List-Colour-Mixing` returned only 3 unrelated papers; `Cereceda` returned `counts={}`).
- **`tools/arxiv_fetch.py query 'all:"list coloring" AND all:mixing AND all:complexity'` and `'all:"list coloring" AND all:mixing AND all:PSPACE'`:** Returned only `math/0606143v2` (approximate counting) and `0` results respectively.
- **`gh search repos "list-colour-mixing"` & `gh search code "List-Colour-Mixing"`:** `0` relevant hits.
- **Web search (`google_search`, `2026-12-17T07:24Z`):** Queried `"List-Colour-Mixing" OR "List-Color-Mixing"`, `"connectivity of" "list colorings" "PSPACE" OR "coNP"`, `"list colouring" "mixing" "PSPACE-complete"`, and checked `arXiv:2401.03011v1` (Bousquet 2024, which studies uniform $k$-Mixing $k \ge 4$ and leaves PSPACE-completeness open), `LIPIcs.MFCS.2017.51` (Hatanaka–Ito–Zhou 2017, parameterized complexity of path reachability), and `arXiv:1407.4235v1` (Wrochna/bounded pathwidth path reachability). No prior resolution of $k$-List-Colour-Mixing ($k \ge 3$) found.
- **Uncovered scope:** Paywalled conference/journal proceedings or theses not indexed by Google Search or arXiv as of `2026-12-17T07:25Z`.
