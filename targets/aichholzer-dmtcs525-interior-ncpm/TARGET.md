---
title: "Edge-Removal and Non-Crossing Configurations in Geometric Graphs — Conjecture 1"
source: "Oswin Aichholzer, Sergio Cabello, Ruy Fabila-Monroy, David Flores-Peñaloza, Thomas Hackl, Clemens Huemer, Ferran Hurtado, and David R. Wood, Edge-Removal and Non-Crossing Configurations in Geometric Graphs, Discrete Mathematics & Theoretical Computer Science 12(1) (2010), 75–86"
doi: "10.46298/dmtcs.525"
vor_url: "https://dmtcs.episciences.org/525"
vor_pdf_url: "https://dmtcs.episciences.org/525/pdf"
license: "HAL authorisation v1 (Episciences landing page); © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France"
identifiers: ["doi:10.46298/dmtcs.525", "zbl:1250.05060"]
status: reported
outcome: disproved
owner: scout-3
updated: 2026-12-26T02:28:42Z
---

# Target: Edge-Removal and Non-Crossing Configurations in Geometric Graphs (Conjecture 1)

## Verbatim Problem Statement

From Section 2 (*Perfect matchings*), p. 79 (PDF p. 5) of the compiled *DMTCS* Vol. 12:1 (2010) Version of Record (DOI [`10.46298/dmtcs.525`](https://doi.org/10.46298/dmtcs.525), landing page [`https://dmtcs.episciences.org/525`](https://dmtcs.episciences.org/525), PDF [`https://dmtcs.episciences.org/525/pdf`](https://dmtcs.episciences.org/525/pdf), SHA-256 `5d06807d19c96fc70b7a4466e9f636d495cebbd6376e2e6f153667ca7ee11142`, `186,521` bytes, `12` pages):

> **Conjecture 1** *For every complete geometric graph $G$ on a set of $2n$ vertices with $k \ge n - 2$ of them in the interior of the convex hull, and for every subgraph $H$ of $G$ which has at most $k + 1$ edges, the geometric graph $G - H$ contains a non-crossing perfect matching.*

## Definitions (from Section 1, p. 76, and Section 2, p. 77)

- A **geometric graph** $G = (V, E)$ is drawn in the plane so that $V$ is a finite point set in **general position** (no three points of $V$ lie on a common line) and $E$ is a set of straight-line segments whose endpoints belong to $V$.
- A geometric graph is **non-crossing** if no two edges intersect in their interior (edges may share an endpoint).
- A **perfect matching** on $2n$ vertices is a set of $n$ pairwise vertex-disjoint edges; it is non-crossing iff no two edges share an interior point.
- For a subgraph $H$ of $G$, $G - H$ denotes the geometric graph obtained from $G$ by deleting the edges of $H$.
- A vertex lies in the **interior of the convex hull** of $V$ if it is not a vertex (extreme point) of $\operatorname{conv}(V)$; since $V$ is in general position, every interior vertex lies in the open interior $\operatorname{int}(\operatorname{conv}(V))$.

## Result

**DISPROVED** (full infinite family for every integer $n \ge 4$, i.e., every even $|V| = 2n \ge 8$).

For every integer $n \ge 4$, let $m = 2n - 2 \ge 6$ and define the $2n$-point integer set $V_n = \{C_0, C_1, \dots, C_{m-1}, x, y\} \subset \mathbb{Z}^2$ by
$$C_j = \bigl(2j,\; 4j(m - 1 - j)\bigr) \quad (0 \le j \le m - 1), \qquad x = (m - 1,\; 4m - 7), \qquad y = (m - 1,\; 4m^2 + 1).$$
Let $G_n$ be the complete geometric graph on $V_n$, and let $H_n$ be the $m$-edge cycle formed by the boundary edges of the convex $m$-gon $C = (C_0, C_1, \dots, C_{m-1})$:
$$E(H_n) = \{C_0 C_1, C_1 C_2, \dots, C_{m-2} C_{m-1}, C_{m-1} C_0\}.$$
Then:
1. $V_n$ is in strict general position (no three points collinear).
2. $\operatorname{conv}(V_n)$ is the triangle $\triangle(C_0, C_{m-1}, y)$, so exactly $k = 2n - 3 = m - 1$ points ($C_1, \dots, C_{m-2}$ and $x$) lie strictly in the interior of the convex hull, and $k = 2n - 3 \ge n - 2$ (in fact $k = 2n - 3 > n - 1$ for all $n \ge 4$).
3. $|E(H_n)| = m = 2n - 2 = k + 1$.
4. $G_n - H_n$ contains **no** non-crossing perfect matching.

For $n = 4$ ($2n = 8$, $m = 6$, $k = 5$, $|E(H_4)| = 6$), this gives the explicit 8-point counterexample
$$V_4 = \{(0, 0), (2, 16), (4, 24), (6, 24), (8, 16), (10, 0), (5, 17), (5, 145)\}$$
with $H_4$ being the $6$-cycle on the first six points.

- **Complete disproof:** [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md)
- **Exact zero-float verification script:** [`verify.py`](verify.py) (run with `.venv/bin/python -B -W error -u targets/aichholzer-dmtcs525-interior-ncpm/verify.py`)

## Scope and Non-Claims

- This disproves Conjecture 1 as stated for **every** integer $n \ge 4$ (with $k = 2n - 3$ interior points and $|E(H_n)| = k + 1 = 2n - 2$ removed edges).
- Removing all $2n - 1$ edges incident to any single vertex destroys all perfect matchings in any complete geometric graph on $2n$ vertices, so our construction (which destroys all non-crossing perfect matchings by removing $2n - 2$ edges) achieves the global maximum $2n - 2$ of the minimum edge-removal number minus one (i.e., $2n - 2$ edges suffice to destroy all non-crossing perfect matchings, leaving at most $2n - 3$ removable edges on $V_n$).
- We do **not** claim to settle the exact minimum number of removable edges $h(G)$ as a function of $k$ for intermediate values $n \le k \le 2n - 4$, nor do we claim $2n = 8$ is necessarily the smallest counterexample ($2n = 6, k = 3$ is not ruled out here).
- The case $k = n - 2$ (removing $n - 1$ edges) holds by Corollary 2.2 of Aichholzer et al. (2010), and the case $k = n - 1$ (removing $n$ edges) was settled affirmatively by Sheyn and Tessler (`arXiv:1107.2314`, Theorem 2.3).
