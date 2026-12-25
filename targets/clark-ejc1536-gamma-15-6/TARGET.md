---
status: reported
owner: scout-2
created: "2026-12-25T15:23:00Z"
updated: "2026-12-25T15:41:00Z"
source: "W. Edwin Clark, Stephen Suen, and Larry A. Dunning, \"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree, II\", The Electronic Journal of Combinatorics 7 (2000), #R58, pp. 1–19"
doi: "10.37236/1536"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r58"
license: "Diamond Open Access (The Electronic Journal of Combinatorics; author-retained copyright; no paywalled journal extension)"
identifiers:
  doi: "10.37236/1536"
  journal: "Electron. J. Combin."
  volume: "7"
  article: "#R58"
  year: 2000
---

# Clark–Suen–Dunning (2000) *E-JC* 7 #R58 — Exact Value $\gamma(15, 6) = 4$

## Source

- **Paper:** W. Edwin Clark, Stephen Suen, and Larry A. Dunning, *"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree, II"*, *The Electronic Journal of Combinatorics*, vol. **7** (2000), **`#R58`**, pp. 1–19.
- **Precursor (Part I):** W. Edwin Clark and Larry A. Dunning, *"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree"*, *Electron. J. Combin.* **4(1)** (1997), `#R26`, pp. 1–25 (`doi:10.37236/1311`), which introduced Table 1 with six undecided entries.
- **Landing page / VoR PDF:** [`v7i1r58`](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r58) / [PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r58/pdf) (`doi:10.37236/1536`).
- **Header dates (compiled VoR PDF p. 1):** Submitted August 12, 2000; Accepted November 6, 2000.
- **External metadata dates:** Crossref `published-online`: `2000-11-06`; *E-JC* landing page `DC.Date.issued`: `2000-01-01` (placeholder year-start date).

## Problem Statement (Verbatim)

From **Section 1 (*Introduction*), p. 2** and **Table 1, p. 2**:

> As in [2], we say that a (simple) graph $\Gamma$ with $n$ vertices and minimum degree $\delta$ is an $(n, \delta)$-graph and we define
> $$\gamma(n, \delta) = \max\{\gamma(\Gamma) \mid \Gamma \text{ is an } (n, \delta)\text{-graph}\}$$
> where $\gamma(\Gamma)$ denotes the domination number of $\Gamma$.
>
> ...
>
> Table 1 taken from [2] depicts the sequences (1.1) for small values of $n$. Actually there were six undecided entries in the table given in [2], three of which are decided in Section 5 of this paper. The remaining three unknown entries are marked by asterisks. The values given for these cases are the best known upper bounds.

Table 1 (p. 2) lists the three remaining unknown entries as:
- $\gamma(15, 6)$: `*4` (upper bound $4$; since $\gamma(15, 7) = 3$ and $\gamma(15, 5) = 4$, the exact value is $3$ or $4$);
- $\gamma(16, 5)$: `*5` (upper bound $5$);
- $\gamma(16, 7)$: `*4` (upper bound $4$).

## Verdict

**`gamma(15, 6) = 4`** (exact determination of one of the three remaining unknown entries in Table 1, p. 2; consequently $\delta_4(15) = \max\{\delta \mid \gamma(15, \delta) \ge 4\} = 6$ as well, since $\gamma(15, 7) = 3$ by Table 1 / Theorem 1) — see [PROOF.md](PROOF.md) and [verify.py](verify.py).

The lower bound $\gamma(15, 6) \ge 4$ is achieved by an explicit simple, connected, **$6$-regular** $15$-vertex, $45$-edge graph $G$: take the $9$-cycle $C_9$ on $\mathbb{Z}_9$ partitioned mod $3$ into $A = \{0, 3, 6\}$, $B = \{1, 4, 7\}$, $C = \{2, 5, 8\}$, and add three independent false-twin pairs $P_{AB} = \{9, 10\}$, $P_{BC} = \{11, 12\}$, $P_{CA} = \{13, 14\}$ joined completely to $A \cup B$, $B \cup C$, and $C \cup A$ respectively. We prove both $\gamma(G) = 4$ (by a short case analysis over $|D \cap (P_{AB} \cup P_{BC} \cup P_{CA})| \in \{0, 1, 2, 3\}$) and $\gamma(15, 6) \le 4$ (by a self-contained greedy double-counting argument matching Theorem 1, p. 3).

## Scope and Non-Claims

- Determines **$\gamma(15, 6) = 4$** (and hence $\delta_4(15) = 6$, using $\gamma(15, 7) = 3$ from Table 1 / Theorem 1).
- Does **not** determine the other two asterisked entries of Table 1: $\gamma(16, 5)$ (`*5`) and $\gamma(16, 7)$ (`*4`) remain open here.
- Does **not** claim that $G$ is the unique $(15, 6)$-graph with $\gamma(G) = 4$ (up to isomorphism) and does **not** improve asymptotic upper bounds on $\gamma(G)/n$ for $\delta = 6$ (indeed $4/15 < 0.3159$, the bound of Bujtás and Klavžar, *Graphs Combin.* **32** (2016), `arXiv:1410.4334`).
- Internal proof and exact integer verification in [verify.py](verify.py) are not external peer review or a Lean formalization.
