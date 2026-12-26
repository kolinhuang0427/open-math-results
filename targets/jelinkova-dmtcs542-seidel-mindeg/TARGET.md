---
title: "NP-completeness of switching to minimum degree at least ceil(n/2) + k for every fixed k >= 0"
source: "Eva Jelinkova, Ondrej Suchy, Petr Hlineny, and Jan Kratochvil, Parameterized Problems Related to Seidel's Switching, Discrete Math. Theor. Comput. Sci. 13:2 (2011), 19-42, Section 7 Open Problems (p. 40)"
identifiers: ["doi:10.46298/dmtcs.542", "dmtcs:542", "hal:hal-00990491"]
vor_url: "https://dmtcs.episciences.org/542"
vor_pdf_url: "https://dmtcs.episciences.org/542/pdf"
vor_pdf_sha256: "6de9de36dcdf42857b054b6420c40f12abaa25191aab8191ab47e5df9a77ba6a"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science; CC-BY)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T18:47:37Z"
---

# Jelínková–Suchý–Hliněný–Kratochvíl (2011), §7 Open Problem 2: Parameterization Above Guaranteed Value for Seidel Switching Minimum Degree

**Problem source:** Eva Jelínková, Ondřej Suchý, Petr Hliněný, and Jan Kratochvíl, *Parameterized Problems Related to Seidel's Switching*, *Discrete Mathematics & Theoretical Computer Science* **13:2** (2011), 19–42 (`doi:10.46298/dmtcs.542`, `hal:hal-00990491` v1, published May 10, 2011; **15.6 years** old; canonical VoR PDF `407,618` bytes, `24` pp. matching printed `pp. 19–42`, SHA-256 `6de9de36dcdf42857b054b6420c40f12abaa25191aab8191ab47e5df9a77ba6a`, zero errata on Episciences).

*(Note: Jelínek–Jelínková–Kratochvíl 2016 [`arXiv:1603.00254`] corrected a flaw in Section 4 of `dmtcs.542` [switching to at most $k$ edges]. Our proof is completely independent of Section 4 and uses only Definition 2.2 [p. 21] and the open problem statement in §7 [p. 40].)*

## Definitions (§2.2, p. 21)

For a simple undirected graph $G = (V, E)$ on $n = |V|$ vertices and a subset $A \subseteq V$, Seidel's switch $S(G, A)$ is the graph on vertex set $V$ with edge set $E \triangle \{xy : x \in A,\; y \in V \setminus A\}$. Two graphs $G$ and $H$ are *switching-equivalent* ($G \sim H$) if $S(G, A) \cong H$ for some $A \subseteq V$. Since minimum degree is isomorphism-invariant, $G$ is switching-equivalent to a graph with all degrees at least $d$ if and only if there exists $A \subseteq V$ such that every vertex of $S(G, A)$ has degree at least $d$.

## Verbatim Open Problem (§7, p. 40)

> **Parameterization above guaranteed value** It is not known whether it is possible to decide in polynomial time whether the input graph is switching-equivalent to a graph having all degrees at least $\lceil n/2 \rceil + k$, where $k$ is a fixed constant.

## Result Summary

**Answer: NO (unless $\mathrm{P} = \mathrm{NP}$) for every fixed integer $k \ge 0$; complete dichotomy over all $k \in \mathbb{Z}$.** Full self-contained proof in `PROOF.md`:

- **Trivial regime ($k \le -1$):** In $\mathrm{P}$ (always YES for every graph $G$, via greedy edge-increasing switching in $O(n^3)$ time, achieving $\delta \ge \lceil n/2 \rceil - 1$ for odd $n$ and $\delta \ge n/2 = \lceil n/2 \rceil$ for even $n$). In particular, the special case $k = 0$ restricted to *even*-order graphs is also trivially YES.
- **Hard regime (every fixed integer $k \ge 0$):** **$\mathrm{NP}$-complete** (already on odd-order graphs $n = 2r + 1$, via a polynomial-time Karp reduction from $3\mathrm{SAT}$ through exact-$3$-distinct-variable Monotone $3\mathrm{SAT}$):
  1. **Seidel-matrix score formulation:** $B_{uv} = +1$ (edge), $-1$ (non-edge), $0$ (diagonal), $x_u = -1$ iff $u \in A$. For odd $n$, $d_{S(G,A)}(u) \ge \lceil n/2 \rceil + k \iff \sigma_x(u) := x_u (Bx)_u \ge t := 2k + 2 \ge 2$.
  2. **Twin-Lock (Lemma 1):** Exact true twins share sign and exact anti-twins have opposite signs (else $\sigma_x(u) + \sigma_x(v) = -2 < 2t$). This locks anchor sets $P^+, P^-$ ($x|_{P^+} = +1, x|_{P^-} = -1$ WLOG) and makes each variable block $V_i$ ($|V_i| = s$) monochromatic ($x_i \in \{\pm 1\}$).
  3. **Simultaneous $Q/A$ Lock:** Comparing $f_Q$ and $f_A$ forces $x|_{Q \cup A} = +1$, fixing the external bias on every $u \in U$ to an exact target integer $b_u$.
  4. **Exact Balance $\Sigma := \sum_{i=1}^{2N} x_i = 0$ via Threshold Blocks $Z_+, Z_-$:** With $m := M + 1$, $K := M + 3$, $Z_+ = \bigsqcup_{r=0}^{K-1} Z_+^{(r)}$, $Z_- = \bigsqcup_{r=0}^{K-1} Z_-^{(r)}$ ($|Z_\pm^{(r)}| = m$, $B(Z_\pm, Z_\pm) = -1$, $B(Z_+, Z_-) = +1$, $B(Z_\pm, C) = -1$, $B(Z_\pm, V_i) = +1$), and $s := 2mK + M + t + 4$: $|\Sigma| \ge 4$ fails on $V_i$; $\Sigma = +2$ locks $x|_{Z_-} = +1$ and forces every $z \in Z_+^{(r)}$ to obey $x_z = +1 \iff r \ge p_+ - f$, giving $(m + 1) p_+ = m(K + f)$, hence $(M + 2) \mid (M + 3 + f)$, impossible since $M + 2 < M + 3 + f < 2(M + 2)$ for all $0 \le f \le M$; $\Sigma = -2$ fails symmetrically on $Z_-$.
  5. **Clause Lock & Equivalence:** With $\Sigma = 0$ and $p_+ = p_- = 0$, every flipped clause $c_j$ gets $\sigma_x(c_j) \le 2 - 2f \le 0 < t$, forcing $x|_C = +1$. Then every non-clause vertex satisfies $\sigma_x \ge t$ unconditionally, and each clause $c_j$ satisfies $\sigma_x(c_j) = 2s(3 \pm \sum_{i \in c_j} x_i) \ge t \iff c_j$ has at least one true literal.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/jelinkova-dmtcs542-seidel-mindeg/verify.py` (exit `0`; zero imports, pure-integer, AST-clean, zero floats/division/modulo/pow/bitwise/shifts).
- Verbatim stdout:
  ```text
  PADDING_GADGETS_OK truth_rows=32 unsat5_assigns=32
  Z_THRESHOLD_OK exh_m1_masks=1536 fixed_point_checks=50030
  INSTANCES_OK count=12 k0_n=4081 k0_min_deg=2056 k0_need=2041
  EXPLICIT_MATRIX_OK n=2885 t=2 anti_twin_sum=-2
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves Open Problem 2 (*Parameterization above guaranteed value*, §7, p. 40) of Jelínková–Suchý–Hliněný–Kratochvíl (*DMTCS* **13:2**, 2011) unconditionally: the problem is in $\mathrm{P}$ (trivially YES) for every fixed integer $k \le -1$, and $\mathrm{NP}$-complete for every fixed integer $k \ge 0$.
- It does **not** settle Open Problem 1 (switching to a $k$-degenerate graph) or Open Problem 3 (dichotomy for switching to an $H$-free graph), nor does it classify the complexity restricted to *even*-order graphs for fixed $k \ge 1$ (for $k = 0$ on even-order graphs it is trivially YES, noted in `PROOF.md`).
- The finite checks in `verify.py` verify the `3-SAT -> Monotone-3-SAT` gadget truth tables, the `(M + 2) nmid (M + 3 + f)` threshold-block obstruction for small $(k, M)$, and exact vertex scores and lock inequalities on small constructed instances (including a full explicit adjacency-matrix Seidel switch for the smallest witness); they do not replace the general proof in `PROOF.md`.
