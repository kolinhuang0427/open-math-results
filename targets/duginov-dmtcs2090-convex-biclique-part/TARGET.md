---
title: "Polynomial-time algorithm for BICLIQUE VERTEX-PARTITION on convex bipartite graphs"
source: "Oleg Duginov, Partitioning the vertex set of a bipartite graph into complete bipartite subgraphs, Discrete Math. Theor. Comput. Sci. 16:3 (2014), 203-214, Section 4.1 (p. 209) and Section 5 (p. 212)"
identifiers: ["doi:10.46298/dmtcs.2090", "dmtcs:2090", "hal:hal-01188904"]
vor_url: "https://dmtcs.episciences.org/2090"
vor_pdf_url: "https://dmtcs.episciences.org/2090/pdf"
vor_pdf_sha256: "0864d0e21cd37d08cdf4359b8a9190cf85b0bcc4147487d0718fde3591be50e9"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science; CC-BY)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T21:06:52Z"
---

# Duginov (2014), §4.1 & §5 Open Problem: Complexity of `BICLIQUE VERTEX-PARTITION` on Convex Bipartite Graphs

**Problem source:** Oleg Duginov, *Partitioning the vertex set of a bipartite graph into complete bipartite subgraphs*, *Discrete Mathematics & Theoretical Computer Science* **16:3** (2014), 203–214 (`doi:10.46298/dmtcs.2090`, `hal:hal-01188904` v1, accepted Sep 2, 2014; **12.3 years** old; canonical VoR PDF `401,178` bytes, `12` pp. matching printed `pp. 203–214`, SHA-256 `0864d0e21cd37d08cdf4359b8a9190cf85b0bcc4147487d0718fde3591be50e9`, zero errata on Episciences).

## Definitions (§2 p. 204, §4.1 p. 209)

For a finite simple graph $G = (V, E)$, a *biclique* is a connected complete bipartite (not necessarily induced) subgraph of $G$ (a single vertex $K_1$ is a biclique). The *biclique vertex-partition number* $b(G)$ is the minimum size of a partition of $V(G)$ into bicliques (by Fleischner et al. 2009, reproduced on p. 204, $b(G)$ equals the minimum size of a biclique vertex-cover of $G$). A bipartite graph $G = ((X, Y), E)$ is *convex on $X$* if $X$ admits a linear ordering in which every $y \in Y$ has a consecutive neighborhood; $G$ is *convex bipartite* if it is convex on $X$ or on $Y$.

## Verbatim Open Problem (§5, p. 212; also noted in §4.1, p. 209)

> To refine the borderline between polynomial time solvability and NP-completeness, it would be interesting to establish the computational complexity of the given graph problem for convex bipartite graphs and for chordal bipartite graphs.

*(On p. 209, Duginov also observes that the square $G^2$ of a convex bipartite graph need not be perfect [Fig. 4], preventing direct application of Remark 8.)*

## Result Summary

**Answer: IN $\mathrm{P}$ (exact $O(N^3 + n + m + e)$ time) for convex bipartite graphs**, where $n = |X|$, $m = |Y|$, $e = |E|$, and $N = n$ if $G$ is convex on $X$ (or $N = m$ if $G$ is convex on $Y$). Full proof in `PROOF.md`:

- **Pre-processing & convex ordering:** Test convexity on $X$ and $Y$ (and obtain a convex ordering $0, \dots, n - 1$ of the convex side) in $O(n + m + e)$ time via Booth–Lueker (1976); peel off isolated vertices ($b(G) = |X_{\mathrm{iso}}| + |Y_{\mathrm{iso}}| + b(G')$), preserving convexity on $X'$.
- **Lemma 1 (Supported Interval-Cover Characterization):** Calling $[L, R] \subseteq \{0, \dots, n' - 1\}$ *supported* if $R \le R_{\max}(L) := \max\{r_y : l_y \le L \le r_y\}$, and letting $\mathcal{J} = \{J_0, \dots, J_{s-1}\}$ be the inclusion-minimal interval neighborhoods ($l_0 < \dots < l_{s-1}$, $r_0 < \dots < r_{s-1}$, $s \le n'$), we have $b(G') \le k$ iff there exist at most $k$ supported nonempty intervals covering $\{0, \dots, n' - 1\}$ such that every $J_j \in \mathcal{J}$ contains at least one of them.
- **Lemma 2 (Canonical Partition-Plus-Singletons Form):** Trimming an inclusion-minimal cover of $\{0, \dots, n' - 1\}$ and shrinking all remaining intervals to points yields $b(G') \le k$ iff there exist supported consecutive intervals $A_1, \dots, A_{k_1}$ partitioning $\{0, \dots, n' - 1\}$ and points $p_1, \dots, p_{k_2}$ ($k_1 + k_2 \le k$) such that every $J_j \in \mathcal{J}$ either contains some $A_i$ or contains some $p_r$.
- **Lemma 3 (Exact $O(N^3 + n + m + e)$ DP):** Dynamic programming on $\mathrm{dp}[x][q]$ ($0 \le x \le n'$, $0 \le q \le s$) with two transitions — firing the greedy stabbing singleton $r_q$ (`jump[q]`) or placing a supported interval $[x, v]$ with $v \le \min(R_{\max}(x), r_q)$ — satisfies $\mathrm{dp}[n'][s] = b(G')$ (proved via exact invariant matching against the greedy stabbing sequence of the intervals uncovered by $A_1, \dots, A_{k_1}$).

## Verification

- Command: `.venv/bin/python -B -W error -u targets/duginov-dmtcs2090-convex-biclique-part/verify.py` (exit `0`; AST nodes `4540`, zero imports, pure-integer, zero floats/division/modulo/pow/bitwise/shifts, zero unused variables; checks connectedness in `check_valid_cover`, induced $C_5$ in $G^2$ of true 8-vertex Duginov Fig. 4, and Fleischner et al. `cover_to_partition` on all structured, random, and larger cases).
- Verbatim stdout:
  ```text
  STRUCTURED_OK cases=14 fig4_b=3
  RAW_BRUTE_FORCE_OK trials=400
  LARGER_WITNESS_OK trials=60
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves the **convex bipartite** part of Duginov (*DMTCS* **16:3**, 2014, §4.1 p. 209 & §5 p. 212): $\mathrm{Biclique Vertex-Partition}$ is in $\mathrm{P}$ (exact $O(N^3 + n + m + e)$ algorithm).
- It does **not** settle the complexity of $\mathrm{Biclique Vertex-Partition}$ on general **chordal bipartite graphs** (the second class mentioned in §5, p. 212), nor on star-convex or tree-convex bipartite graphs, and it invokes Booth–Lueker (1976) for linear-time consecutive-ones ordering recognition.
- The finite checks in `verify.py` verify the DP against exact raw biclique vertex-cover/partition brute force (including non-contiguous bicliques, isolated vertices, supersets, and Duginov's Fig. 4 graph) and check witness validity on small/medium graphs only; they do not replace the general proof in `PROOF.md`.
