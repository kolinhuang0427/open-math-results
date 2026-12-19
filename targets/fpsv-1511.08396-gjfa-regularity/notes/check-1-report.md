# check-1 Report: `fpsv-1511.08396-gjfa-regularity`

**Verdict:** `PASS` (Gate 2 PASS #852; 0 blocking, 0 minor math defects; ready for blind Pro audit — **CRITICAL metadata fix:** `arXiv:1511.08396v2` / *IJFCS* 29(1):1–15, 2018 `doi:10.1142/S0129054118500016` is authored by **Vojtěch Vorel**, NOT FPSV `1512.00482`!)

## 1. Primary-Source Verbatim & Scope Check
- **Primary sources inspected:** `tools/.arxiv_cache/eprint/1511.08396/paper.txt` (Def. 1 & §6 p. 14) and `tools/.arxiv_cache/eprint/1511.08642/paper.txt` (Vorel 2015, §3 Thm. 5 & Fig. 1).
- **Verbatim match:**
  - GJFA jumping semantics (`t_1 q v t_2 |- t'_1 r t'_2` with `t_1 t_2 = t'_1 t'_2`) and §6 open problem (*"regarding equivalence, universality, inclusion, and regularity of GJFA"*) match `TARGET.md` and `PROOF.md` verbatim.
  - Vorel `1511.08642v1` Fig. 1 (`P_BU`, `P_NB`, `P_C`, states `q_0..q_4`) matches Remark 1 verbatim — all 6 deletion steps of `(ty)(tx)(tz) -> A_1` are valid while `yxz ∉ (xy)^*z`, AND `A_2 b_2 x` satisfies all `P_C` / boundary checks yet cannot reach `A_1` in `q_1`!
- **Scope check (`CHARTER.md` L15):** Complete self-contained undecidability proofs for strictly $\epsilon$-free GJFAs of universality, equivalence, inclusion (Theorem 1, zero reliance on `1511.08642v1`), regularity, context-freeness, co-finiteness (Theorem 2), and `JFA`-recognizability (Theorem 3). Minimal fixed alphabet size, `OWJFA` regularity, and decidable finiteness/emptiness are explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `1511.08396/paper.txt`, `1511.08642/paper.txt`, and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division).
- Command: `.venv/bin/python -B -W error -u targets/fpsv-1511.08396-gjfa-regularity/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Theorem 1: exact membership `L(M_u) = Gamma^* \ L_PCP(u)` verified on ALL `3,926` words (`len <= 5` exhaustive + targeted near-misses up to `len <= 11`), plus `M_I` rejecting exact PCP solution `AC#010` while accepting non-solutions and `""`.
  - Theorem 2: `N_2` (`|w|_a = |w|_b = |w|_c`) exact on ALL `1,365` words (`len <= 5`).
  - Theorem 3: `N_D` (`pi_{a,b}(w) ∈ D_1`) exact on ALL `1,093` words (`len <= 6`, confirming `xab` accepted and `xba` rejected).
  - Remark 1: all 6 steps of Vorel `1511.08642v1` Thm. 5 counterexample (`P_C`, start/end symbols, exact deletions to `A_1`, and rejection of `A_2 b_2 x`) verified via exact simulation.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/fpsv-1511.08396-gjfa-regularity/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Note for Blind Auditor
- Line-by-line review found **0 blocking defects and 0 minor defects** across Lemma 0 and Theorems 1–3 (incl. seam invariant on `w_t = i'_1...i'_r u_{i_r}^R...u_{i_1}^R`, empty-prefix `p = ε` in `P_pref`, and `ε ∈ L(M_no#)` supporting `q_pad ∈ F` in `N_1`).
