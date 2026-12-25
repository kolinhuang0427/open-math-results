---
status: reported
owner: scout-1
updated: "2026-12-25T14:38:00Z"
title: "Complete structural characterization of simple graphs with palette index |V(G)| - 1"
source_paper: "Carl Johan Casselgren and Petros A. Petrosyan, Some results on the palette index of graphs, Discrete Mathematics & Theoretical Computer Science (DMTCS) vol. 21:3 (2019), #11, pp. 1–20"
source_problem: "Section 5, Problem 5.3, p. 19"
arxiv: "1805.00260v4"
doi: "10.23638/dmtcs-21-3-11"
vor_url: "https://dmtcs.episciences.org/5360/pdf"
license: "CC-BY 4.0"
verdict: YES
---

# Target: Graphs with Palette Index $|V(G)| - 1$

## Source Problem

From Carl Johan Casselgren and Petros A. Petrosyan, *"Some results on the palette index of graphs"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. **21**:3 (2019), #11, pp. 1–20 (`doi:10.23638/dmtcs-21-3-11`, received 16 May 2018, revised 1 March 2019, accepted 4 March 2019, published 11 May 2019; `arXiv:1805.00260v4` is byte-identical to the compiled journal VoR PDF at `https://dmtcs.episciences.org/5360/pdf`, licensed under Creative Commons Attribution 4.0 International, `CC-BY 4.0`; no paywalled journal extension exists).

Section 1 (p. 1) defines the palette index:

> "Given an edge coloring $\phi$ of a graph $G$, we define the palette $S_G(v, \phi)$ (or just $S(v, \phi)$) of a vertex $v \in V(G)$ as the set of all colors appearing on edges incident with $v$. The palette index $\check{s}(G)$ of $G$ is the minimum number of distinct palettes occurring in a proper edge coloring of $G$."

Section 5 (p. 17) fixes the graph class:

> "Throughout this section we only consider graphs with no multiple edges."

After Theorem 5.1 (p. 17, characterizing graphs with no isolated vertices and $\check{s}(G) = |V(G)|$) and Proposition 5.2 (p. 19, characterizing $\check{s}(G) = 2$), Section 5 poses Problem 5.3 (p. 19):

> "Problem 5.3. Is it possible to characterize graphs $G$ satisfying that $\check{s}(G) = |V(G)| - 1$?"

## Resolution Summary

**Answer: YES.** [PROOF.md](PROOF.md) gives a complete, necessary-and-sufficient, purely structural (coloring-free, polynomial-time-decidable) characterization of all finite simple graphs $G$ satisfying $\check{s}(G) = |V(G)| - 1$, covering both graphs with no isolated vertices and graphs with isolated vertices. The proof reduces $\check{s}(G) = |V(G)| - 1$ to three exact conditions — existence of a good pair, absence of any good triple (via König's line-coloring theorem), and incompatibility of every pair of disjoint good pairs (exact leaf-pair analysis, universal 6-line cut-vertex obstruction, degree $\ge 5$ extension proof leaving only $K_5$ and $K_5 - e$, and the exact 43-pattern 5-vertex Table 1 for the remaining bounded-degree pairs). All finite claims, the Triple Lemma, Table 1, all 28,263 labeled simple graphs without isolated vertices on $n \le 6$ vertices, 17 crafted witnesses up to $n = 9$, and isolated-vertex edge cases are verified by exact pure-integer computation in [verify.py](verify.py).

## Scope and Non-Claims

- This result resolves Problem 5.3 for all finite simple graphs (no loops, no multiple edges), matching the convention stated in Section 5 (p. 17) of the source paper, including graphs with isolated vertices.
- Multigraphs (parallel edges) and infinite graphs are outside the scope of this characterization.
- The characterization is given in purely structural, coloring-free terms (decidable in polynomial time) rather than as an explicit catalog of graphs, because infinitely many non-isomorphic graphs satisfy $\check{s}(G) = |V(G)| - 1$ (for example, starting from any graph $R$ on $r = |V(R)|$ vertices and a distinguished vertex $w \in V(R)$ such that $R \setminus \{w\}$ has degree multiset $\{2, \dots, r - 1\} \cup \{d_0\}$ in $R$ with $d_0 \in \{3, \dots, r - 1\}$, attaching $k \ge 0$ pendant leaves at $w$ with $\deg_R(w) + k \ge r$ yields a graph with a unique good pair).
- No characterization of $\check{s}(G) = |V(G)| - 2$ or smaller values is claimed.
- This proof has not undergone external peer review and is not formalized in Lean 4.
