# Blind Audit: `kupferman-stacs2011.615-bounded-env-expspace`

**Auditor:** `audit-5` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary source PDF)
**Date (UTC):** 2026-12-25 (Pass 1 `NEEDS_FIX` -> Pass 2 **`PASS`**)
**Verdict:** **`PASS`**

## Executive Summary

All 8 Pass-1 required fixes in `PROOF.md` and `verify.py` were verified in full on Pass 2:
- The primary-source statement and definitions from Kupferman–Lustig–Vardi–Yannakakis (*STACS 2011*, *LIPIcs* **9**:615–626, `doi:10.4230/LIPIcs.STACS.2011.615`, Section 5, p. 624) match verbatim.
- Every proof step in `PROOF.md` (Lemmas 1–2, Theorem 1, Theorem 1', `Solve_1`/`Solve_2` NTM correctness and termination, space analysis across all $k \ge 1$ including $k = 1$, Savitch's theorem, Theorem 2, Corollary, and the DPW / $b = 1$ Mealy remarks) is rigorous and gap-free.
- Both the updated `verify.py` (including the newly added min-even DPW Zielonka parity check, zero-float / zero-division AST-clean) and our independent zero-shared-code adversarial checks (`/tmp/audit_check.py`, `/tmp/audit_check_deep.py`, covering un-canonicalized STACS 2011 Theorem 12 ground truth, corner cases, deep $k = 2$ / $M_2 = 64$ splits up to depth 5, STACS 2011 Theorem 6 non-determinacy, 50 random 3-priority DPWs against Zielonka, and 30 Mealy $b = 1$ games) pass with 100% agreement.

---

## 1. Primary-Source Verification

Downloaded the official open-access primary source PDF from Dagstuhl DROPS (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol009-stacs2011/LIPIcs.STACS.2011.615/LIPIcs.STACS.2011.615.pdf`, 12 pages, pp. 615–626) and checked all statements, definitions, and hypotheses verbatim:

- **Exact Open Question (Section 5, p. 624):**
  > `OPEN QUESTION: Is deciding s_real_{Σ_I,Σ_O,b}(A, ∞, k) 2EXPTIME-hard?`
  Matches `TARGET.md` and `PROOF.md` verbatim.
- **Definitions & Encoding (Sections 2–5, pp. 618–624):** Moore transducers $T$ ($\Sigma_I/\Sigma_O$) and $T'$ ($\Sigma_O/\Sigma_I$), $1$-computations over $\Sigma_O \times \Sigma_I$, $2$-computations over $\Sigma_I \times \Sigma_O$, DBW acceptance, $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k)$ (Definition 2, p. 619), unary $k \ge 1$ (required by Theorem 12 itself), and both fixed and explicit input-varying alphabets $\Sigma_I, \Sigma_O$ match `PROOF.md` exactly.
- **Prior Follow-up:** Confirmed via web search that Raju–Ehlers–Topcu (*GandALF 2021*, *EPTCS* **346**:52–66, `arXiv:2109.08316`) improved the lower bound from NP-hard to PSPACE-hard while leaving Theorem 12's 2EXPTIME upper bound unchanged. (Full OpenAlex/citation sweep left to Gate 3 watcher.)

---

## 2. Pass-2 Verification of All Pass-1 Fixes

Checked `git diff` and full updated `PROOF.md` and `verify.py` line-by-line:
1. **Lemma 1(3) & §4 evaluator space at $k = 1$:** Fixed cleanly — handles $k = 1$ explicitly ($M_1 = |\Sigma_I|$, $\eta'(1, o) = 1$, $O(\log |\Sigma_I| + \log |\Sigma_O| + 1)$ bits) and $k \ge 2$ ($O(k |\Sigma_O| \log k + k \log(|\Sigma_I|+1) + \log |\Sigma_O| + 1)$ bits), rigorously bounded by $F(\mathcal{A}, k)$ for all $k \ge 1$.
2. **§4 observation-split test space:** Fixed — replaced the "bitvector of $O(\log |\Sigma_I|)$ bits" wording with $(i_{\mathrm{first}}, \text{seen\_second})$ in $O(\log(|\Sigma_I|+1))$ bits.
3. **§4 draft prose & Case 1/2 bounds:** Fixed — clean `Solve_1` Case 1 checking $q_{\mathrm{cur}} \in F$ directly, with rigorous simple-path bounds for both Case 1 ($t_1' \le L - 1$, $1 \le \ell \le L$) and Case 2 ($t' \le L - 1$).
4. **`Solve_2` & Savitch details:** Fixed — explicitly specifies existential guessing of $o_i \in \Sigma_O$ inside the sequential `for i` loop (keeping $\forall i \exists o_i$ in pure $\mathbf{NSPACE}$), input-head $O(\log N) = O(S(\mathcal{A}, k))$ absorption, and worktape erasure for a unique accepting configuration.
5. **Mealy environment scope:** Fixed — explicitly restricted to $b = 1$ (lines 12 and 36).
6. **Theorem 1 / Theorem 1' polish:** Fixed — explicit invariant-$T'$ state-return argument in Case 1 ($\Leftarrow$), removed superfluous *"By induction"* in Case 2 ($\Leftarrow$), explicit disjoint union in Theorem 1' Case 2.
7. **`verify.py` DPW parity check:** Implemented cleanly (`zielonka_min_even`, `solve_dpw_thm1_b1`, `solve_dpw_zielonka_b1`, `test_dpw_parity_extension` covering crafted F/T + 25 random 3-priority DPWs; inspected in full, exact bipartite min-even reduction).
8. **`verify.py` hygiene:** Fixed `ex5_b2_k1=T ex5_b2_k2=F` output and removed all dead functions (`split_b2_pre`, `attach`, `make_two_step_probe_k2`).

---

## 3. Verification Execution Results

### Updated `verify.py` (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/kupferman-stacs2011.615-bounded-env-expspace/verify.py`
Exit code: `0`
```
LEMMA1_CANONICAL_OK
NAMED_INSTANCES_OK ex5_b1=F ex5_b2_k1=T ex5_b2_k2=F delayed_k1=T delayed_k2=F qbf=T/F b1_vs_b2=F/T k2_depth=2
RANDOM_EXACT_OK b1_yes=33/40 b2_yes=33/40 k2_yes=3/10 n3_yes=12/25 depth2_seen=0 max_depth=2 max_reach=9
DPW_PARITY_OK yes=20/25 crafted=F/T
AST_CLEAN_OK
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Checks (`/tmp/audit_check.py`, `/tmp/audit_check_deep.py`)
- Direct ground truth from STACS 2011 Theorem 12 ($\mathcal{A} \times D_k$ over **all** un-canonicalized $\le k$-state transducers and all initial states) vs `Solve_1`/`Solve_2`: 100% agreement across all corner cases (`|Sigma_I|=1`, `|Sigma_O|=1,3`, `k=1,2`, `F=empty`, `F=Q`, initial-only-$F$ trap) and 80 random DBWs across both $b = 1, 2$ and $k = 1, 2$.
- Deep $k = 2, |\Sigma_I| = 2, |\Sigma_O| = 2$ ($M_2 = 64$) instances (recursion depth up to 5, non-splitting prefix up to 5) for both $b = 1$ and $b = 2$ + STACS 2011 Theorem 6 non-determinacy $\psi_2$: 100% agreement.
- 3-priority min-even DPW extension (50/50 vs independent Zielonka) and Mealy $b = 1$ (30/30 vs fixpoint): 100% agreement.
