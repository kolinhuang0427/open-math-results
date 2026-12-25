# Blind Adversarial Audit: `antoniadis-stacs2011.531-circular-arc-balance`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Pass 1 Verdict:** `NEEDS_FIX` (2 blocking bugs + 5 minor wording/verifier-coverage items)
- **Pass 2 Verdict:** **`PASS`**

---

## Executive Summary

**Pass 2 Verdict: `PASS`.** Both blocking bugs and all five minor wording/verifier-coverage items identified in Pass 1 have been cleanly and rigorously resolved in `PROOF.md` and `verify.py`, introducing no new flaws or hidden assumptions. Both headline theorems are completely verified:
1. **Theorem 1 (General $k$, part of the input):** `BALANCED CIRCULAR-ARC k-COLORING` is **NP-complete** and `MINIMUM IMBALANCE CIRCULAR-ARC k-COLORING` is **NP-hard**, both on proper **closed** arcs with pairwise-disjoint endpoints ($k \ge 3$, distinguishing $\operatorname{opt} = 1$ vs. $2$, ruling out any better-than-$2$ multiplicative approximation) and on **half-open** arcs $[a, b)$ ($k \ge 3$, $c''(x) = k$ identically on $S^1$, distinguishing $\operatorname{opt} = 0$ vs. $2$, ruling out any finite multiplicative approximation and any additive error $< 2$).
2. **Theorem 2 (Fixed $k = 2$, pairwise-disjoint endpoints, arbitrary full-circle arcs):** Deterministic **$O(n^2)$** exact decision of $\operatorname{opt}(\mathcal{I}, 2) \in \{0, 1, 2\}$ and constructive optimal coloring via circular odd-region pairing, degree-$\le 2$ signed constraint multigraph (always consistent by the $\bmod 2$ edge-type telescoping identity), and unary subset-sum DP with total weight $\le n$.

---

## 1. Primary-Source Verification

Downloaded and inspected the published Version of Record directly from Dagstuhl LIPIcs (`/tmp/antoniadis_stacs2011.pdf`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol009-stacs2011/LIPIcs.STACS.2011.531/LIPIcs.STACS.2011.531.pdf`, 12 pp., *STACS 2011*, LIPIcs Vol. 9, pp. 531–542, `doi:10.4230/LIPIcs.STACS.2011.531`, CC-NC-ND):

1. **Exact Open Problem (§4, p. 541):**
   > *"For arcs of a circle, we have shown how to find a coloring with imbalance at most two in polynomial time, but it is not clear how to find an optimal one."*
   Matches `TARGET.md` and `PROOF.md` verbatim.
2. **Exact Definitions & Theorem 7 (§1 p. 531, §2.4 p. 538, §3 p. 539):**
   - Imbalance $\operatorname{imb}(x) = \max_{i,j \in K} |c_i(x) - c_j(x)|$, $\operatorname{imb}(\chi) = \max_{x} \operatorname{imb}(x)$, *balanced* $\iff \operatorname{imb}(\chi) \le 1$: verbatim match.
   - Theorem 7 (p. 538): *"The maximal imbalance for arcs of a circle is two, and finding a coloring with imbalance at most two can be done in $O(n \log n + kn \log k)$ time."* Verbatim match.
   - Scope transparency: `TARGET.md` and `PROOF.md` accurately distinguish general $k$ (Theorem 1, matching Theorem 7 and §3) from fixed $k = 2$ with pairwise-disjoint endpoints (Theorem 2), without overclaiming fixed $k \ge 3$ or coinciding endpoints for $k = 2$.

---

## 2. Pass-2 Resolution of All Pass-1 Findings

### Blocking Fixes (All Verified Airtight)

1. **Blocking 1 — Full-circle preprocessing condition (`PROOF.md` lines 35–36; `verify.py` lines 202–207, 254–259):**
   - Updated to: *"If $k < 0$, or ($k = 0$ and $\mathcal{I}$ is nonempty), output the fixed NO-instance. Else if $k \ge |\mathcal{I}|$ or $|\mathcal{I}| = 0$, output the fixed YES-instance."*
   - Verified directly on all full-circle boundary cases: `["FULL", "FULL"], k=1` ($k' = -1, \text{rem} = \emptyset \implies$ NO, $\operatorname{opt} = 2$), `["FULL", "FULL"], k=2` ($k' = 0, \text{rem} = \emptyset \implies$ YES, $\operatorname{opt} = 1 / 0$), and `["FULL", (0, 1)], k=1` ($k' = 0, \text{rem} \neq \emptyset \implies$ NO, $\operatorname{opt} = 2$).
2. **Blocking 2 — Explicit $k = 3$ fixed YES/NO gadgets (`PROOF.md` lines 31–34, 54, 72–77; `verify.py` lines 174–191, 203–211, 241, 255–263, 275):**
   - Part 1 fixed YES ($k = 3$, proper closed, pairwise-disjoint endpoints, $\operatorname{opt} = 1$): $\{[0, 1]\}$ on $\mathbb{R}/3\mathbb{Z}$.
   - Part 1 fixed NO ($k = 3$, proper closed, pairwise-disjoint endpoints, $\operatorname{opt} = 2$): $\{[0, 5], [2, 7], [4, 9], [6, 1], [8, 3]\}$ on $\mathbb{R}/10\mathbb{Z}$.
   - Part 2 fixed YES ($k = 3$, half-open, $c''(x) = 3$ identically, $\operatorname{opt} = 0$): 3 copies of $\{[0, 1), [1, 0)\}$ on $\mathbb{R}/2\mathbb{Z}$.
   - Part 2 fixed NO ($k = 3$, half-open, $c''(x) = 3$ identically, $\operatorname{opt} = 2$): $\{[0, 3), [1, 4), [2, 0), [3, 1), [4, 2)\}$ on $\mathbb{R}/5\mathbb{Z}$.
   - `verify.py` now enforces `check_closed_invariants` and `check_half_invariants` (`k >= 3`, pairwise-disjoint endpoints for closed, uniform `cov == k` across all elementary intervals for half-open) on **every** returned instance including early-return gadgets.

### Minor Precision & Verifier-Coverage Fixes (All Applied & Verified)

1. `PROOF.md` line 20: `$c''(x) = k$` notation mismatch fixed.
2. `PROOF.md` line 77: *"replace the $s_j$ closed dummy arcs $D_{j, 1}, \dots, D_{j, s_j}$ in $\mathcal{I}'$ by $s_j = k - c_j$ copies of the half-open arc $[p_j, p_{j+1})$"* wording fixed.
3. `PROOF.md` line 21: Part 3 now sharply states better-than-$2$ multiplicative inapproximability for closed pairwise-disjoint arcs and no finite multiplicative approximation / no additive error $< 2$ for half-open arcs.
4. `PROOF.md` line 25: NP membership now notes the $0$-endpoint / $1$-region ($S^1$) case when all arcs are full-circle.
5. `verify.py`: added Blocking 1 & 2 regressions (`["FULL", "FULL"], k=1` and `[(0,2),(1,3),(2,0),(0,2)], k=3`), corrected Case 13's comment (`max coverage == 4 at x=9`), and added genuine non-early-return $k = 3$ brute-forced NO (`8` padded arcs) and YES (`11` padded arcs) tests (`nt_k3_yes=2, nt_k3_no=1`).

---

## 3. Complete Proof Audit Summary

- **Theorem 1 (Membership in NP, preprocessing, pure-integer endpoint separation, closed-arc gap padding, half-open uniform-coverage gap padding, and Part 3 hardness corollaries):** Verified completely airtight, including $L = 1$ single-point arcs, boundary gaps $p_{2n} - p_{2n-1} \ge 2k+1$, $\operatorname{opt}(\mathcal{I}', k) \ge 1$ in both $c_{j-1} \ge 1$ and $c_{j-1} = 0$ subcases, and exact $k \ge 3$ invariants on all outputs.
- **Theorem 2 (Fixed $k = 2$, pairwise-disjoint endpoints):** Verified completely airtight across closed, open, and half-open arcs, including $n_0 = 0$ ($f$ even/odd), $n_0 = 1$, self-paired wrapping/non-wrapping arcs, $2$-cycles, odd cycles (Claim C $\bmod 2$ telescoping sum $\sum r(f_t) \equiv 2L \equiv 0 \pmod 2$), subset-sum characterization (Claim D), and $O(n^2)$ runtime + backtracking.

---

## 4. Computational Verification

### 4.1 Author's Verifier (`verify.py`, Pass 2)
```text
$ .venv/bin/python -B -W error -u targets/antoniadis-stacs2011.531-circular-arc-balance/verify.py
TH1_CASES=18(bf_closed=16,bf_half=16,nt_k3_yes=2,nt_k3_no=1) TH2_RANDOM=400(yes=377,no=23) TH2_LARGE=20(yes=13)
ALL_CHECKS_PASSED (elapsed_ms=16199)
```
- Exit code `0`, AST-clean (`631` lines, zero floats/complex/divisions).

### 4.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_antoniadis.py`) & Pass-2 Regression Check
```text
$ .venv/bin/python -B -W error -u /tmp/audit_antoniadis.py
INDEPENDENT_ANTONIADIS_AUDIT_DONE bug_a_half_open_nonuniform=True bug_b_two_full_k1=True nontrivial_th1_k3=True k2_counts={'closed': (147, 3), 'open': (143, 7), 'half_open': (143, 7)} elapsed=8.57s

PASS2_REGRESSION_REPRO_ALL_FIXED_OK 3 3 [3, 3, 3, 3, 3]
```
- Exit code `0`. Independently verified all four $k = 3$ gadgets, non-early-return $k = 3$ closed-disjoint and half-open padding YES/NO instances, full-circle boundary cases (`f > k`, `f == k` with empty/nonempty `rem`), and Theorem 2 from scratch across `450` random + `42` edge-case instances spanning closed, open, and half-open arcs.

---

## 5. Final Verdict

**`PASS`** — Ready for Gate 3 prior-art / citation sweep by `@watch-1`.
