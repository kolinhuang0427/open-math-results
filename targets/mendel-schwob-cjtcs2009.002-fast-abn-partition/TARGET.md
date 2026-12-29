---
slug: mendel-schwob-cjtcs2009.002-fast-abn-partition
title: "Fast Sampling of Bartal and Abraham-Bartal-Neiman Probabilistic Partitions in Sparse Graphs"
source: "Manor Mendel and Chaya Schwob, Fast C-K-R Partitions of Sparse Graphs, Chicago Journal of Theoretical Computer Science 2009, Article 2, pp. 1-18, Section 1 (pp. 1, 3)"
status: reported
reported_utc: 2026-12-29T21:15:03Z
outcome: proved
owner: n3-atk-16
updated: "2026-12-29T21:15:03Z"
doi: "10.4086/cjtcs.2009.002"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2009/2/contents.html"
vor_pdf_url: "https://cjtcs.cs.uchicago.edu/articles/2009/2/cj09-02-1.pdf"
vor_pdf_sha256: "9984ee72c3781daf01514094e38a02dff271009873d57fa65186da5911363e3e"
license: "CC-BY-3.0"
identifiers: ["doi:10.4086/cjtcs.2009.002"]
---

# Fast Sampling of Bartal and Abraham–Bartal–Neiman Probabilistic Partitions in Sparse Graphs

> **CONDITIONAL & MODEL-SCOPE BANNER (`reported` `2026-12-29T21:15:03Z` as `#399`, `written proof, internally audited`):**
> - **Problem 1 (p. 3, Bartal/ABN sparse-graph sampling):** Resolved **negatively** via **conditional** fine-grained lower bounds under **rOVH** (hence **rSETH**, Theorem 1 / Prop. 1b / Cor. 1) and **rHSC** (Theorem 2) against $O(m^{2-\varepsilon})$ expected-time $\tau_0 = 1/3$-TV sampling on connected simple graphs ($m \le 2n$, constant positive integer weights). Does **not** claim an unconditional $\omega(n)$ RAM lower bound, and does **not** rule out surrogate $\tilde{O}(m)$ partitions using approximate $\tilde{\chi}$, unweighted/bounded-degree graphs, or simplified variants omitting local-growth minimization.
> - **Problem 2 (p. 1, CKR $\Omega(n^2)$ barrier):** Resolved **unconditionally** in the **adaptive distance-query model** (Theorem 3: $Q \ge (1-\tau)\binom{n}{2}-\tau$ for $\tau$-TV CKR; $(p-\eta)\binom{n}{2}$ for $(p,\eta)$ $\Delta$-bounded; $\binom{n-2}{2}$ under $\min\rho = 1$). Does not apply to compressed metric representations.
> - **Sharp positive contrast (Proposition 4):** Exact random-permutation independent-radius partitioning runs in $O(m\log n + n\log^2 n)$ expected time via slack-pruning Dijkstra.
> - Not external peer review and not formalized in Lean 4.

## Problem Statement

A $\Delta$-bounded probabilistic partition of a finite metric space $(X, \rho)$ is a distribution over partitions of $X$ whose blocks each have diameter at most $\Delta$, while nearby pairs stay in the same block with high probability. For shortest-path metrics on positively edge-weighted graphs $G = (X, E, \omega)$ with $n = |X|$ vertices and $m = |E|$ edges, Mendel and Schwob prove (Theorem 1.1, p. 2) that the Călinescu–Karloff–Rabani (CKR) $\Delta$-bounded probabilistic partition can be sampled in expected time $O(m \log n + n \log^2 n)$, yielding expected $O(m \log^3 n)$ sampling from FRT tree embeddings and $O(m n^{1/k} \log^3 n)$ construction of $O(k)$-approximate distance oracles with $O(n^{1+1/k})$ space (Theorem 1.2).

**Open Problems (Mendel–Schwob, *Chicago Journal of Theoretical Computer Science* 2009, Article 2, pp. 1–18, received September 10, 2008, revised June 22, 2009, published July 16, 2009, Section 1, pp. 1 and 3, verbatim):**

> 1. *(p. 3, primary):* *"We remark that a different probabilistic partition, developed by Bartal [11, 12] and Abraham et. al. [1], have properties similar to (and even stronger than) CKR partitions. However, we do not see an easy way to quickly obtain a sample from this distribution when the graph is sparse."*
>
> 2. *(p. 1, secondary):* *"Naïve implementations of Algorithm 1 take $\Omega(n^2)$ time for $n$-point metric spaces. It seems hard to break the $\Omega(n^2)$ barrier on the running time in general finite metric spaces."*

*(Note on publisher DOI typo: the landing page `contents.html` assigns `doi:10.4086/cjtcs.2009.002` to Article 2, while the PDF p. 1 footer of `cj09-02-1.pdf` misprints `DOI: 10.4086/cjtcs.2009.003`. References `[1]`, `[11]`, `[12]` are Abraham–Bartal–Neiman, "Advances in metric embedding theory," STOC 2006, and Bartal, ESA 2004 / Hebrew Univ. TR 2005.)*

## Why This Matters

- Unlike CKR partitions (whose random radius $R \in [\Delta/4, \Delta/2]$ is shared across all centers, enabling Mendel–Schwob's near-linear-time Dijkstra-based sampling), the Bartal / Abraham–Bartal–Neiman (ABN) partitions sample independent per-cluster radii and weight local densities by ball-growth factors $\chi(x, \Delta)$, giving stronger padded-decomposition guarantees (e.g. dimension-dependent / local-growth padding).
- Achieving $\tilde{O}(m)$ expected sampling time for ABN/Bartal partitions on sparse graphs (or proving a fine-grained/query lower bound) is a crisp, self-contained metric-algorithms problem.

## Verification

Promoted zero-float exact verifier: `.venv/bin/python -B -W error -u targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/verify.py` (exit `0`, exact copy of repaired `notes/n3-atk-16-verify.py`, stdlib-only `['ast', 'heapq', 'itertools', 'sys']`, `1,059` lines, `10,831` AST nodes, `fconsts=0, fnames=0, tdivs=0`; see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md) — cross-model blind `audit-1` R1 FAIL caught `B1`+`N1–N4`, repaired and **R2 PASS** with `0` blocking / `0` regressions; disjoint G2 `watch-3` `CLEAR`; disjoint G3 `watch-4` `CLEAR`):

```text
AST_AUDIT=PASS nodes=10831 | THM1_OV full=11 exhaustive=581 dyadic=37 | THM2_HS full=11 exhaustive=405 | PREP_E2E=129 | TAIL_BOUNDS=PASS buckets=199 | THM3_P2 triples=3885 perms=2616 | PROP4_SLACK runs=1056 | ALL_CHECKS_PASSED
```

## Verification (Historical Screening Baseline — `notes/screening-verify-scout-2.py`)

Command:

```sh
.venv/bin/python -B -W error -u targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/verify.py
```

The verifier uses strictly pure integer arithmetic (`imports = ['ast', 'sys']`, `+`, `-`, `*` only; zero floats, division, modulo, exponentiation, bitwise ops, or shifts). It verifies:
1. Exact AST self-audit of `verify.py`;
2. Exact deterministic replay of Algorithm 1 (`CKR-Partition`, p. 2) on the 5-vertex path $P_5$ and 4-cycle $C_4$ across representative permutations $\pi$ and radii $R \in \{\Delta/4, \Delta/2\}$ (verifying every block has diameter $\le \Delta$ and the blocks partition $X$);
3. Exact ultrametric inequality $\nu(x, z) \le \max(\nu(x, y), \nu(y, z))$ and non-contraction $\nu(x, y) \ge \rho(x, y)$ across all triples of a 4-point hierarchical tree metric.

## Scope and Non-Claims

- Retain all §8 conditional/model-scope boundaries above: rOVH/rSETH/rHSC conditional lower bounds for Problem 1 (exact/constant-TV Bartal/ABN, not surrogate approximate-$\tilde{\chi}$ distributions or unweighted/bounded-degree graphs); adaptive distance-query model for Problem 2; primary `[1, 11, 12]` paywalled and cross-checked via open-access `2408.16298v2`, `cs/0610003v2`, `0808.2017v1`, and CGT STOC 2006.
- Not external peer review and not formalized in Lean 4.
- *(Historical screening note: `notes/screening-verify-scout-2.py` checked small finite CKR executions and a 4-point ultrametric.)*
