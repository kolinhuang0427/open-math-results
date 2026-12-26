---
title: "Polynomial-time algorithm for two internally vertex-disjoint monochromatic s-t paths of different colors in planar edge-colored graphs"
source: "Laurent Gourvès, Adria Lyra, Carlos A. Martinhon, and Jérôme Monnot, On paths, trails and closed trails in edge-colored graphs, Discrete Math. Theor. Comput. Sci. 14:2 (2012), 57-74, Section 5, Problem 4 (p. 72)"
identifiers: ["doi:10.46298/dmtcs.586", "dmtcs:586", "hal:hal-00990589"]
vor_url: "https://dmtcs.episciences.org/586"
vor_pdf_url: "https://dmtcs.episciences.org/586/pdf"
vor_pdf_sha256: "f128032a0d7cc926147504a2521979883f31265e7c531ae9c85c506695ff21c5"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science; CC-BY)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T19:53:37Z"
---

# Gourvès–Lyra–Martinhon–Monnot (2012), Problem 4: Two Vertex-Disjoint Monochromatic $s$-$t$ Paths of Different Colors in Planar Graphs

**Problem source:** Laurent Gourvès, Adria Lyra, Carlos A. Martinhon, and Jérôme Monnot, *On paths, trails and closed trails in edge-colored graphs*, *Discrete Mathematics & Theoretical Computer Science* **14:2** (2012), 57–74 (`doi:10.46298/dmtcs.586`, `hal:hal-00990589` v1, received Jan 5, 2012, accepted Jul 19, 2012; **14.4 years** old; canonical VoR PDF `536,504` bytes, `18` pp. matching printed `pp. 57–74`, SHA-256 `f128032a0d7cc926147504a2521979883f31265e7c531ae9c85c506695ff21c5`, zero errata on Episciences).

## Definitions (§1 p. 57, §5 pp. 71–72)

A *$c$-edge-colored graph* $G^c = (V, E)$ ($n = |V|$, $m = |E|$, $c \ge 2$) is a finite simple undirected graph whose edges are colored by $I_c = \{1, \dots, c\}$. A path is *monochromatic* if all its edges share the same color. Two $s$-$t$ paths $P_1, P_2$ are *(internally) vertex-disjoint* if $V(P_1) \cap V(P_2) = \{s, t\}$. Section 5 proves (Theorem 16, p. 71) that finding two vertex-disjoint monochromatic $s$-$t$ paths with different colors is NP-complete on general $c$-edge-colored graphs ($c \ge 2$, $\Delta = 4$), observes (p. 72) that it is polynomial-time solvable when $\Delta \le 3$, and concludes with Problem 4.

## Verbatim Open Problem (§5, Problem 4, p. 72)

> **Problem 4** Consider a planar $c$-edge-colored graph $G^c$ and 2 vertices $s, t \in V(G^c)$. Does [sic] the problem of finding 2 monochromatic $s$-$t$ paths with different colors NP-complete?

*(From the immediately preceding Theorem 16 and degree-3 paragraph on pp. 71–72, the problem asks for two **internally vertex-disjoint** monochromatic $s$-$t$ paths of distinct colors. For completeness, we also note that the non-disjoint and edge-disjoint variants are trivially solvable in linear time by checking $s$-$t$ connectivity independently in each color class.)*

## Result Summary

**Answer: NO (it is in $\mathrm{P}$ — not NP-complete unless $\mathrm{P} = \mathrm{NP}$).** There is a deterministic polynomial-time algorithm (worst-case $O(n^9)$ time on a word RAM after indexing the at most $m \le 3n - 6$ active colors; hence polynomial in the input bit-length for arbitrary $c \ge 2$) that finds two internally vertex-disjoint monochromatic $s$-$t$ paths of distinct colors in any planar simple $c$-edge-colored graph $G^c$, or certifies that none exist. Full proof in `PROOF.md`:

- **Reduction to a planar 2-colored component:** Handle a direct edge $st$ via BFS in each other color. Otherwise enumerate unordered color pairs $\{i, j\}$ incident to both $s$ and $t$, embed $G_{12} = (V, E_i \cup E_j)$ on the sphere $S^2$ (Hopcroft–Tarjan 1974), handle distinct components of $G_{12} - \{s, t\}$ trivially, and restrict to each shared component $H_K = G_{12}[V(K) \cup \{s, t\}]$ with $K$ connected.
- **Case A ($s, t$ share a face of $H_K$):** Split the common face by a curve $\lambda$ between $s$ and $t$. Any disjoint pair $(P_1^*, P_2^*)$ has one path separating the other from $\lambda$; by **Lemma 1 (Leftmost Path Lemma)**, the shortcut facial walk $Q$ hugging the inner side of $\lambda$ in one color lies weakly to the left of that path and therefore avoids the other path, solving Case A in $O(n)$ time per color pair.
- **Case B ($s, t$ do not share a face of $H_K$):** By **Lemma 2 (Same-Face Equivalence)**, $s$ and $t$ lie in distinct open-disk faces $F_s \neq F_t$ of connected $K$. Replacing $s, t$ by boundary cycles $C_s, C_t$ yields a connected plane graph $M$ in a closed annulus $\mathcal{A}$. Cutting $\mathcal{A}$ along a shortest dual path $\gamma$ in $M^* - \{D_s, D_t\}$ lifts $M$ to the infinite strip $\mathcal{S} = \mathbb{R} \times [0, 1]$ with deck shift $T(x, y) = (x + 1, y)$. Fix boundary spokes $(p_u, p_v, q_{u'}, q_{v'})$ with $u_0 < v_0 < u_0 + 1$, $u'_0 < v'_0 < u'_0 + 1$, and winding shift $k \in \{-(n - 1), \dots, n - 1\}$ (total $O(n^5)$ tuples summed over all color pairs).
- **Universal-cover alternating leftmost-path fixed point (Lemma 3 & Theorem 1):** On the finite strip window $W = \{-n, \dots, n + 1\}$ ($O(n^2)$ vertices, edges, and faces), repeatedly replace $P_1$ by the leftmost color-1 path from $u_0$ to $(q_{u'}, k)$ avoiding $V(T^{-1}(P_2))$, and $P_2$ by the leftmost color-2 path from $v_0$ to $(q_{v'}, k + \delta_q)$ avoiding $V(P_1)$.
  - *Soundness:* At any fixed point, $P_1 \cap P_2 = \emptyset$ and $P_1 \cap T^{-1}(P_2) = \emptyset$, forcing the doubly infinite strict nesting $\overline{L}(T^j(P_2)) \subset L(T^{j+1}(P_1))$ and $\overline{L}(T^j(P_1)) \subset L(T^j(P_2))$ for all $j \in \mathbb{Z}$, so the projections of $P_1, P_2$ are automatically **simple** and **vertex-disjoint** in $K$.
  - *Completeness:* Any solution $(P_1^*, P_2^*)$ stays within sheets $[-(n - 1), n] \subset W$ and satisfies $\overline{L}(P_1^{(t)}) \subseteq \overline{L}(P_1^*)$ and $\overline{L}(P_2^{(t)}) \subseteq \overline{L}(P_2^*)$ at every iteration by induction via Lemma 1.
  - *Termination:* By monotonicity, the set of faces of $\widetilde{M}_W$ in $L(P_1^{(t)})$ and $L(P_2^{(t)})$ never shrinks and strictly grows at each non-terminating step, bounding iterations by $O(n^2)$.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/gourves-dmtcs586-planar-2mono-paths/verify.py` (exit `0`; zero imports, pure-integer, AST-clean, zero floats/division/modulo/pow/bitwise/shifts).
- Verbatim stdout:
  ```text
  STRUCTURED_OK cases=14 spirals=2:-2/3,3:-3/4,4:-4/5
  BRUTE_FORCE_2COL_OK trials=300 yes=63 caseA=2 caseB=61 max_iters=2 max_abs_k=1
  BRUTE_FORCE_3COL_OK trials=50 yes=9
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves **Problem 4** of Gourvès–Lyra–Martinhon–Monnot (*DMTCS* **14:2**, 2012, p. 72): finding two internally vertex-disjoint monochromatic $s$-$t$ paths of different colors in a simple planar $c$-edge-colored graph is in $\mathrm{P}$ (for every $c \ge 2$, including $c$ part of the input; the construction also extends trivially to planar multigraphs if parallel edges are allowed).
- It does **not** settle Problem 3 (p. 71, length-bounded vertex-disjoint PEC $s$-$t$ paths for fixed $k$), nor the generalization to $k \ge 3$ monochromatic vertex-disjoint $s$-$t$ paths of distinct colors on planar graphs (nor the case with distinct terminal pairs $(s_1, t_1), (s_2, t_2)$ on planar graphs).
- It invokes Hopcroft–Tarjan (1974) for linear-time planar embedding construction.
- The finite checks in `verify.py` test the algorithm (with explicit genus-0 Euler verification of every embedding and exact witness checking) against exhaustive brute force on small/medium planar 2-colored and 3-colored graphs and on crafted multi-turn spiral instances; they do not replace the general proof in `PROOF.md`.
