# Blind Audit: `marshall-1503.06687-asym-osd-poly`

**Auditor:** `audit-5` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary source `arXiv:1503.06687v2` PDF)
**Date (UTC):** 2026-12-25 (Pass 1 `NEEDS_FIX` -> Pass 2 **`PASS`**)
**Verdict:** **`PASS`**

## Executive Summary

All 8 Pass-1 required fixes — including the critical $\mathcal{LP}^+$ / $(d_{\mathrm{free}}, h_+)$ soundness fix for $F_{\mathrm{free}} \neq \emptyset$ — were verified in full on Pass 2:
- The primary-source Open Problem and definitions from Marshall–Meadows–Narendran (*LMCS* **11**(2:11)2015, `doi:10.2168/LMCS-11(2:11)2015`, `arXiv:1503.06687v2`, Section 7, p. 37) match verbatim (including the confirmed `CSAU` ordering note on Definition 7.2 vs Theorem 7.10).
- Every proof step in `PROOF.md` (Lemmas 1–5, Theorems 1–2, $\mathcal{LP}^+$ acyclicity via lexicographic $(d_{\mathrm{free}}, h_+)$, Step 4a in-place duplicate-edge deduplication, Rule (ii) preservation inside just-processed classes, top-down RHS-restricted DAG $F(S)$ computation, and AVL-SLP polynomial runtime) is complete and sound.
- Both the updated `verify.py` (AST-clean, zero floats/divisions, 16 crafted cases including `CE1_sym`, `CE2_asym`, and `dag_shared`, 3,000 random cross-checks vs Tidén–Arnborg, and $\sigma'(n)$ up to $n = 25$ / label length $2^{27} - 1$) and our independent zero-shared-code checks (`/tmp/audit_marshall.py` + Pass-2 stress tests on 2-hop `free` chains, mixed `free`+`plus` $\mathcal{LP}^+$ cycles, and shared LHS/RHS DAGs) pass with 100% agreement.

---

## 1. Primary-Source Verification

Downloaded `arXiv:1503.06687v2` (39 pages, published in *LMCS* **11**(2:11)2015, pp. 1–39, `doi:10.2168/LMCS-11(2:11)2015`) and checked Sections 1–4 and 6–7 directly:
- Verbatim Open Problem (Section 7, p. 37): matches `TARGET.md` verbatim.
- Decomposition $\Delta = R \uplus E$ with $R = \{X \times (Y + Z) \to X \times Y + X \times Z\}$, $E = \emptyset$, and asymmetric $R, \emptyset$-unifier (Definition 7.2, p. 33): exact match.
- `CSAU` note: Definition 7.2 (p. 33) writes $\le_E^{\mathrm{Var}(S)}$, while Theorem 7.10 (p. 36) proves $=_\Delta$ (i.e. $\le_R^{\mathrm{Var}(S)}$; syntactic $\le_\emptyset$ is not even finitary on $\{X \times Y =^\downarrow U\}$). (Full OpenAlex/citation sweep left to Gate 3 watcher.)

---

## 2. Pass-2 Verification of All Pass-1 Fixes

Inspected the complete updated `PROOF.md` and full `git diff` of `verify.py`:
1. **Critical $\mathcal{LP}^+$ fix for $F_{\mathrm{free}} \neq \emptyset$:** `PROOF.md` Lemma 1(3) defines $d_{\mathrm{free}}$ alongside $h_+$ and proves $R$-invariance of both; Section 5.1 extends $\mathcal{LP}$ to $\mathcal{LP}^+$ with directed edges $[u]_r \to [y_j]_r$ for $\mathrm{free}[u] = (f, (y_1, \dots, y_k))$ ($k \ge 1$); Lemma 3(2) proves strict lexicographic decrease of $(d_{\mathrm{free}}(\theta(C)), h_+(\theta(C)))$ along every `free` and `plus` edge of $\mathcal{LP}^+$; Lemmas 4–5 and `verify.py` (`has_cycle_ld_lp` and Step 4 `parents`) are fully updated.
2. **Step 4a duplicate-edge handling:** `PROOF.md` Section 5.2 Step 4a & `verify.py` lines 652–677 delete duplicate equal-length edges with $y_j = y_{j+1}$ **in place** without jumping to Step 2, making Lemma 5 Part 5's $n_C$ retry bound exact.
3. **Lemma 2(3) & `forbidden_vars_dag`:** `PROOF.md` Lemma 2(3) restricts top-down 2-bit reachability (`rhs_reachable`, `under_times_right`) to nodes reachable from RHS roots $t_1, \dots, t_m$; `verify.py` `forbidden_vars_dag(nodes, root_ids)` now properly restricts to `rhs_reach` from `root_ids` and tests `dag_shared`.
4. **`processed` clearing & Rule (ii) preservation:** `PROOF.md` Section 5.2 clears `processed` on any $M = |\mathcal{LP}^+|$ decrease (Step 2 or Step 4c), Lemma 4(1) explicitly justifies why Rule (ii) merging two nodes inside a just-processed class $C$ preserves out-degree $1$ and pushed-`plus`, and `verify.py` tracks `processed_nodes` canonically (avoiding Python set-order representative drift).
5. **Minor slips resolved:** Lemma 1(4) arity restricted to $k \ge 1$; union-find preference favors $V_0$ over Rule-(viii) fresh variables; Lemma 5 Part 5 includes $\log L_{\max}$ for first-mismatch and bounds total per-phase Step-2 SLP equality queries by $O((|\mathcal{N}| + |\mathcal{E}_{\mathrm{lat}}|) \cdot |\mathcal{E}_{\mathrm{lat}}|^2)$.
6. **Regressions added to `verify.py`:** `ce1_sym_free_lp_plus`, `ce2_asym_free_lp_plus`, and `dag_shared` all pass cleanly.

---

## 3. Verification Execution Results

### Updated `verify.py` (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/marshall-1503.06687-asym-osd-poly/verify.py`
Exit code: `0`
```
LEMMA1_2_OK terms=500 dag_depth=30
AVL_SLP_OK big_len=33554432 big_h=25 sf_h=24
CRAFTED_OK cases=16
RANDOM_3000_OK counts={'ok': 316, 'asym_fail': 23, 'clash': 1690, 'cycle': 971, 'skipped_to': 0}
SIGMA_PRIME n= 1 max_len=7 max_nodes=11 max_h=3 slp_rules=5
SIGMA_PRIME n= 5 max_len=127 max_nodes=27 max_h=7 slp_rules=13
SIGMA_PRIME n=10 max_len=4095 max_nodes=47 max_h=12 slp_rules=23
SIGMA_PRIME n=25 max_len=134217727 max_nodes=107 max_h=27 slp_rules=53
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Checks (`/tmp/audit_marshall.py` + Pass-2 Stress Tests)
- `/tmp/audit_marshall.py` (0.26s): 100% agreement between independent $\mathcal{LP}^+$ Section 5.2 solver and independent Tidén–Arnborg reference on `CE1_sym`, `CE2_asym`, 1,500 pure-elementary `{+, *}` instances, and 1,000 general $F_{\mathrm{free}}$ instances.
- Pass-2 stress check directly against updated `verify.py` (`PASS2_MARSHALL_STRESS_OK`, exit `0`): verified 2-hop `free` chain (`C2 ->_free C3 ->_free C1`), mixed `free`+`plus` $\mathcal{LP}^+$ cycle detection (`cycle`), and shared LHS/RHS DAGs with nested $\times$-nodes.
