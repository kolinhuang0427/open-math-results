---
status: reported
owner: scout-1
updated: 2026-12-25
arxiv: "1611.09531"
doi: "10.23638/dmtcs-19-3-16"
vor_url: "https://dmtcs.episciences.org/3728/pdf"
license: "CC-BY 4.0"
---

# Improving the 3PM-Admissibility Order Bound for 3-Connected 4-Regular Graphs from 18 to 42

## Source & Verbatim Open Problem

- **Authors:** Hao Lin and Xiumei Wang
- **Title:** *Three matching intersection property for matching covered graphs*
- **Venue:** *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. 19:3, 2017, #16, pp. 1–7 (received 22 June 2017, accepted 12 December 2017; published 15 January 2018; `arXiv:1611.09531v4`, pure diamond open access, `CC-BY 4.0`).
- **DOI:** `10.23638/dmtcs-19-3-16`
- **VoR URL:** `https://dmtcs.episciences.org/3728/pdf` (landing page `https://dmtcs.episciences.org/articles/3728`; no paywalled journal extension exists).

### Verbatim Definitions and Result (compiled VoR PDF)

From §1 (p. 1):

> **Definition 1.1.** A matching covered graph $G$ is called a *3PM-admissible* graph (or $G$ admits the 3PM property) if there exist three perfect matchings $M_1$, $M_2$, and $M_3$ of $G$ such that $M_1 \cap M_2 \cap M_3 = \emptyset$.

From §3 (p. 5):

> **Theorem 3.2** Every 3-connected 4-regular simple graph $G$ on at most 18 even number of vertices is 3PM-admissible.

From §4, *Concluding remarks*, second bullet (p. 7):

> Jackson’s theorem asserts that every 2-connected 4-regular graph on at most 12 vertices is hamiltonian. Further, Jackson conjectured that every 3-connected 4-regular graph on at most 16 vertices is hamiltonian (see [3]). Now, we obtain an easier assertion that every 3-connected 4-regular graph on at most 18 vertices is 3PM-admissible. Can we further improve this upper bound?

*(In the paper, `[3]` refers to H. J. Broersma, "On same intriguing problems in hamiltonian graph theory — a survey", *Discrete Math.* 251 (2002), 47–69.)*

## Resolution Summary

**Answer: Yes.** We improve the upper bound in Theorem 3.2 from $n \le 18$ to **$n \le 42$** (a $+24$-vertex increase, more than doubling the threshold), and in fact prove the stronger statement that every 3-edge-connected 4-regular loopless graph (simple or multigraph) on an even number $n \le 42$ of vertices possesses three **pairwise distinct** perfect matchings $M_1, M_2, M_3$ with $M_1 \cap M_2 \cap M_3 = \emptyset$. The proof is short, self-contained, and combines Hall's marriage theorem (bipartite case) with Edmonds' perfect matching polytope theorem, an incidence-matrix rank bound, Carathéodory's theorem, and a two-step residual averaging argument (non-bipartite case).

See [PROOF.md](PROOF.md) for the complete proof and [verify.py](verify.py) for exact pure-integer verification of the proof inequalities, the incidence-matrix rank lemma, and explicit decompositions and 3PM-admissibility witnesses on concrete 3-connected 4-regular graphs (including $n = 6, 8, 10, 16$, a new $n = 20$ case where $G - M_1$ has no perfect matching, and a loopless $n = 4$ multigraph).

## Scope and Non-Claims

- We **settle in the affirmative** the second bullet of §4 (*Concluding remarks*, p. 7) asking whether the vertex bound $18$ in Theorem 3.2 can be further improved: we raise it from $n \le 18$ to $n \le 42$ (and weaken "3-connected simple" to "3-edge-connected loopless", while also ensuring $M_1, M_2, M_3$ are pairwise distinct).
- We do **not** determine whether *every* 3-connected 4-regular graph of arbitrary even order $n \ge 44$ is 3PM-admissible.
- We do **not** address the first bullet of §4 (whether every polyhedral graph is 3PM-admissible), the third bullet of §4 (whether every 3-connected graph with independent perfect matching polytope is 3PM-admissible), or the Fan–Raspaud conjecture for bridgeless cubic graphs.
- Standard classical theorems cited without reproving: Hall's marriage theorem (1935) / Kőnig's line-coloring theorem (1916), Edmonds' perfect matching polytope theorem (1965), and Carathéodory's theorem (1907).

## Novelty Check (2026-12-25)

- Local repository and curated novelty snapshots: 0 matches for `1611.09531` or Lin–Wang's 3PM bound.
- Live solved-problem index query for `1611.09531`: 0 matches.
- CrossRef (`10.23638/dmtcs-19-3-16`): confirmed *DMTCS* vol. 19:3, #16 (published 15 January 2018), `cited = 0`.
- OpenCitations v2 and DataCite returned HTTP 404 for `10.23638/dmtcs-19-3-16`, and Semantic Scholar returned HTTP 429 during the lookup.
- Web search across 2017–2026 for `"3PM-admissible"`, `"4-regular"`, `"Lin"`/`"Wang"`, and three perfect matchings with empty intersection surfaced only the primary paper (`arXiv:1611.09531` / *DMTCS* 2018) and no improvement to Theorem 3.2 beyond $n = 18$.
