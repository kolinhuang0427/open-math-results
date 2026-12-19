---
source: "arXiv:1710.07132v1 [cs.CC; cs.DS] (19 Oct 2017), Michał Karpiński and Krzysztof Piecuch, 'On vertex coloring without monochromatic triangles' (CSR 2018, LNCS 10846)"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1710.07132"
  - "1710.07132v1"
  - "10.1007/978-3-319-90530-3"
  - "polar gadget"
  - "K4-free"
  - "Question 2"
---

# Target: Minimality of the $K_4$-Free Polar Gadget (`arXiv:1710.07132v1`, Question 2)

## Exact Quoted Statement

Primary source: Michał Karpiński and Krzysztof Piecuch, *On vertex coloring without monochromatic triangles*, `arXiv:1710.07132v1` (`cs.CC`, `cs.DS`, 19 October 2017; published at CSR 2018, LNCS `10846`, DOI `10.1007/978-3-319-90530-3`), Section 2 (`mono-arxiv.tex`, lines 473–540).

Caption of Figure `fig:k4free` (line 473):
> The $K_4$-free polar gadget. It consists of 12 vertices, 30 edges and 20 triangles.

Definition (line 477):
> We say that egde $xy$ is *polar*, if in every triangle-free 2-coloring $c$, $c(x) \neq c(y)$.

Lemma `lma:k4free` (lines 479–484):
> Let $G$ be a $K_4$-free polar gadget. Then the following are true:
> (i) $G$ is triangle-free 2-colorable,
> (ii) $uv$ is a polar edge,
> (iii) $G$ is $K_4$-free.

**Question 2** (`mono-arxiv.tex`, lines 538–540):
> Is $K_4$-free polar gadget the smallest is terms of vertices/edges/triangles graph that satisfy the properties of Lemma \ref{lma:k4free}?

*(Note: A direct check of the figure `k4free.pdf` in `1710.07132v1` shows it has $12$ vertices, $30$ edges, and **$21$** triangles — not $20$.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Answer:** **No** (strictly smaller in both **vertices** and **edges**!).
- **Explicit counterexample $G_{11}$:** $11$ vertices $\{0, 1, \dots, 10\}$, $29$ edges (the edge-union of $11$ proof triangles), $22$ triangles, $K_4$-free, triangle-free $2$-colorable, with polar edge $\{0, 1\}$.
- **Self-contained proof:** ~15 lines (4-line forcing proof for polarity, 5-line partition proof for $K_4$-freeness, explicit 2-coloring $c_0 = \{0,4,5,6,7,8,9\}$, $c_1 = \{1,2,3,10\}$).
- **Consequence (Theorem 8 improved):** Gluing three copies of $G_{11}$ along a triangle gives a $K_4$-free graph $H$ with $\omega(H) = 3$, $\chi_3(H) = 3$ on $30$ vertices and $87$ edges (down from $33$ vertices and $90$ edges).
- **Verification:** Zero-float `verify.py` checks all three properties exhaustively over all $\binom{11}{4} = 330$ quadruples, all $\binom{11}{3} = 165$ triples, and all $2^{11} = 2048$ colorings, printing `PASS`.

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T02:17:00Z` UTC: no published resolution found.
