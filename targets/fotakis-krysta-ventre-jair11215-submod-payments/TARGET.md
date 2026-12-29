---
slug: fotakis-krysta-ventre-jair11215-submod-payments
title: "Complexity of Computing Truthful Payments for Greedy Submodular Combinatorial Auctions under Strong Verification"
status: reported
reported_utc: 2026-12-29T22:19:48Z
outcome: proved
owner: scout-1
updated: "2026-12-29T22:19:48Z"
source: "D. Fotakis, P. Krysta, and C. Ventre, The Power of Verification for Greedy Mechanism Design, Journal of Artificial Intelligence Research 62 (2018), 459-488, Section 5 (pp. 480-482) and Section 6 (p. 486)"
doi: "10.1613/jair.1.11215"
vor_url: "https://www.jair.org/index.php/jair/article/view/11215"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11215/26426"
vor_pdf_sha256: "c4077a4a96182e413d611fab8a49fa638780cb066b81a62282c7d69c06bcf2f1"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2018 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.1.11215", "jair:11215/26426"]
tags: ["algorithmic-game-theory", "mechanism-design", "complexity-theory", "submodular-auctions", "search-problems", "diamond-oa"]
---

# Target: Complexity of Computing Truthful Payments for Greedy Submodular CAs under Strong Verification

> **Disclaimer (updated `2026-12-29T22:19:48Z`):** **RESOLVED IN `FP` FOR DISCRETE `(B, delta)` / BINARY-ENCODED `L`-BIT INTEGER, RATIONAL, AND FIXED-POINT DOMAINS (#405, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Real `delta = 0` domains ($m \ge 3$), binary floating-point (binary-encoded exponents), unbounded black-box oracles, and frugal bounds are **explicitly excluded** (§5.1–§5.2). Not externally peer reviewed, and not formalized in Lean 4.

- **Source:** Dimitris Fotakis, Piotr Krysta, and Carmine Ventre, *The Power of Verification for Greedy Mechanism Design*, *Journal of Artificial Intelligence Research* **62** (2018), 459–488 (submitted `02/18`, published `07/18`; conference precursor 2015; age `8.4` years from VoR / `11+` years from precursor as of Dec 2026), §4.2 (pp. 478–480 / PDF pp. 20–22), §5 (pp. 480–482 / PDF pp. 22–24), and §6 (p. 486 / PDF p. 28).
- **PDF checked (publisher VoR):** `30` pages (exact match to printed `pp. 459–488`), `398,323` bytes, SHA-256 `c4077a4a96182e413d611fab8a49fa638780cb066b81a62282c7d69c06bcf2f1`, zero errata/corrigenda/retractions/addenda on the landing page.

## Verbatim Problem Statement

**§6 (*Conclusions*), p. 486 (PDF p. 28):**
> "The main question left open by our work concerns the computational complexity of computing the payments for the aforementioned algorithm. Our results provide a first, meaningful case study for the problem of assessing the computational efficiency of the cycle-monotonicity technique. We conjecture that computing these payments is actually a hard problem. However, this appears hard to prove, given that the question is not about optimization but rather search (that is, the existence of a feasible solution is guaranteed and the question is about computing any feasible solution versus the shortest path solution)."

## Context & Exact Definitions (§4.2 & §5, pp. 478–482)

- A combinatorial auction has $m$ goods $U$ and $n$ bidders with monotone, normalized, submodular valuations $v_i$ drawn from finite bidding domains $D_i$ (given explicitly or via oracle queries; running time measured in $m + n$ and domain description size / query count).
- **Algorithm 2** (Lehmann–Lehmann–Nisan greedy $2$-approximation): initialize $S_1 = \dots = S_n = \emptyset$; iterate through goods $e \in U$ in fixed order, assigning $e$ to bidder $j$ maximizing $v_j(S_j \cup \{e\}) - v_j(S_j)$ (fixed bid-independent tie-breaking).
- **Strong verification:** bidder $i$ with true type $t$ may misreport $b \in D_i$ ($t \to_V b$) iff $t(S) \ge b(S)$ for all $S \subseteq A_i(b, b_{-i})$ (no overbidding on the winning set or any subset of it).
- **Theorem 5 (p. 478):** No declaration graph of Algorithm 2 under strong verification contains a negative-weight cycle, so truthful payments always exist (e.g., shortest-path potentials to the sink $0$ of declarations receiving $\emptyset$).

## Screening Findings (Exact Finite Check & Attack Angle)

1. **Exact verification of §5.1 (p. 482) and §4.2 (p. 480) examples:** `verify.py` verifies via pure integer arithmetic:
   - §5.1 (`eps = 1`, scaled integers): `v1 = (10, 12, 12)`, `b2 = (23, 12, 23)`, `b2' = (11, 12, 12)`, `b2'' = 10/11 * b2'` (all monotone submodular); Algorithm 2 allocates `A2(b2) = {a}`, `A2(b2') = {a}`, `A2(b2'') = {b}`; strong-verification edges `b2 -> b2'` (weight `0`) and `b2' -> b2''` (weight `-11`, i.e., `-1` unscaled); exact integral payment `P2(b2, v1) = 156/23`.
   - §4.2 (scaled by `10`): `v1 = (94, 60, 110)`, `b2'' = (110, 70, 165)`, `b2''' = (110, 58, 168)` give a negative `2`-cycle of weight `-3` (`-0.3` unscaled) under weak verification, eliminated by strong verification.
2. **Attack angle (polynomial-time vs. `TFNP` / `NP`-hard):**
   - **Check `P` first (via LP / direct formula!):** Because the input explicitly includes the finite domain $D_i$ (or query access to $D_i$!), check carefully how the running time is measured: if $D_i$ is given **explicitly** in the input, the declaration graph has $|D_i|$ vertices and at most $|D_i|^2$ edges, so **Bellman–Ford / shortest paths** computes exact truthful payments in $\mathrm{poly}(m, n, |D_i|)$ time!
   - Thus the **non-trivial** version of the question is when $D_i$ is given **succinctly** (e.g., as a submodular family with value/demand queries, where $|D_i|$ is exponential in $m, n$)! Investigate whether the declaration graph's shortest-path payment admits a polynomial-time algorithm in $m + n$ and succinct representation size (using the DAG structure of Theorem 5 and the first-differing-good argument of (14)!), **or** reduces from a hard search problem (`PLS`, `PPAD`, `CLS`, or `NP`-hard to compute exact shortest-path potential).

## Result Summary (`reported` `2026-12-29T22:19:48Z` as `#405`, `written proof, internally audited`)

Explicit **`FP`** lexicographic prefix-value payment rule $P_i(b, b_{-i}) = -\sum_{j=1}^m K^{m-j+1}(2b(S_{<j}) + \delta\cdot\mathbf{1}_{e_j \in S})$ ($K = 4\lceil B/\delta\rceil + 3$) in [`PROOF.md`](PROOF.md) (exact copy of R2-repaired `notes/scout-1-proof.md`, kept verbatim after R2 PASS; promoted [`verify.py`](verify.py) exit `0`; original screening baseline archived at `notes/screening-verify-scout-3.py` `92ed509f…`; cross-model blind `audit-3` R1 FAIL `B1`+`N1–N4` repaired and **R2 PASS** with `0` blocking / `0` nits in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- **Theorem 1 & Corollary 2:** Truthful, individually rational ($P_i \le 0$), $P_i = 0$ on $\emptyset$, clique-consistent, dual-LP feasible ($P_i \le \mathrm{SP}(b, 0)$), using **$0$ domain queries** to $D_i$ and **$0$ extra value queries** beyond one run of Algorithm 2, with binary bit-length $O(mL)$ and $O(m^2 L^2)$ bit operations for binary-encoded **integer, rational, and binary fixed-point** domains of known $(B, \delta)$ / bit-width $L$ under deterministic bid-independent IIA tie-breaking (refuting the §6 search-hardness conjecture in those models; does not contradict Theorem 6's `NP`-hardness of $\mathrm{SP}(b,0)$ or Theorem 8's outcome-only lower bound).

## Verification Baseline

Promoted command: `.venv/bin/python -B -W error -u targets/fotakis-krysta-ventre-jair11215-submod-payments/verify.py` (exit `0`, imports `['ast', 'sys']`, `615` lines, `5,105` AST nodes, `binops=['Add', 'Mult', 'Sub']`, `0` floats, ending `EDGE_CASE_E=139 | RAT_E=38 | ALL_CHECKS_PASSED`). Original §4.2/§5.1 baseline preserved at `notes/screening-verify-scout-3.py`.

## Scope and Non-Claims

- **Explicitly excluded from `FP` claim (§5.1–§5.3):** (1) infinite-precision real domains ($\delta = 0$, $m \ge 3$), (2) **binary floating-point** valuations with binary-encoded $w$-bit exponents ($E = \Theta(2^w)$), (3) unbounded black-box domain oracles with no bound on $L$, and (4) frugal / $\mathrm{poly}(m, B)$-magnitude payments (numerical magnitude is $\Theta(m\tilde{B}K^m\delta)$, exponential in $m$, though binary bit-length is $O(mL)$). Shortest-path payment $\mathrm{SP}(b, 0)$ remains `NP`-hard (Theorem 6).
- Novelty residuals (`OA filter` / `S2 ARXIV:1310.0177` / `S2` search `429`, broad `ZN` hits, unread bodies, `GH boundless_sub` tail `30/73`, `GH code 401`, `DBLP`/`zbMATH` not bypassed) are disclosed in [`AUDIT.md`](AUDIT.md).
- This is an internally audited proof, not external peer review, and not formalized in Lean 4.
