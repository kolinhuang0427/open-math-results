# Gate 1 Independent Verification — `rodriguez-fsttcs2008.1764-picrwl-csubst`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (2 tiny non-blocking nits below)
- **Target:** `targets/rodriguez-fsttcs2008.1764-picrwl-csubst/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`)
- **Primary source verified:** `scratch/h17/rodriguez08.pdf` (12 pp., VoR PDF), Juan Rodríguez-Hortalá, *A Hierarchy of Semantics for Non-deterministic Term Rewriting Systems*, *FSTTCS 2008*, *LIPIcs* **2**:328–339, `doi:10.4230/LIPIcs.FSTTCS.2008.1764`, p. 1 & p. 12 footer `Creative Commons Attribution-NonCommercial-No Derivative Works 3.0 License` (`CC-BY-NC-ND 3.0`). Also checked `scratch/h17/1203.2431/proofs.tex` ll. 445–495 and `conclusions.tex` ll. 85–125.

## 1. Local Dedup & Source Fidelity
- Local dedup clean (no prior `rodriguez`/`picrwl`/`csubst`/`1764` target in `INDEX.md`, `RESULTS.md`, or `targets/`).
- Verbatim checks against `rodriguez08.pdf`: §4 p. 335 conjecture (`PDF p. 8`), CS definition + `dom(θ)` (p. 331), `CSubst_⊥^?` & `?(Θ)` (p. 332), Figure 2 `πCRWL` 4-rule calculus (p. 333), and §6 p. 338 determinism remark all match `TARGET.md` and `PROOF.md`.
- Note on p. 331 vs pp. 332–333 strict-`dom` mismatch: verified verbatim — retaining identity bindings (`dom(θ_ij) = var(p_i)`) or using *TPLP 2012*'s repaired `?(Θ)` (`1203.2431/proofs.tex:466`) both yield `d(X, 0) ∈ [[f(c(X ? 0))]]^{pl}`, whereas both strict-`dom` readings exclude `d(X, 0)`.

## 2. Independent Hand Audit of `PROOF.md`
- **Lemmas 1–4** checked line by line: zero circularity (Lemma 2 does not use Lemma 1), well-founded strong induction on proof size `K`, simultaneous substitution avoids variable capture, ground patterns (`var(p_i) = ∅`) and `n = 0` work cleanly.
- **Theorem 1 (§4 Conjecture):** All 4 cases (`B`, `RR`, `DC`, `POR`) are completely airtight under both declared-domain and repaired-*TPLP-2012* conventions; avoids the flawed bubbling Theorem 6 of *FSTTCS 2008*.
- **Bonus Corollary 2 (`?`-free determinism):**
  - Proof-size substitution bound checked carefully (`|t| = size(t_j -> t) <= L` for `t_j ∈ CTerm_⊥`, including `⊥`, `X`, 0-ary `c`).
  - Part (1) (`CRWL`-det ⇒ `[[e]]^{sg} = [[e]]^{pl}` on `?`-free `Exp_⊥`, and `= [[e]]^{rw}` on `?`-free `Exp`) is airtight.
  - Part (2) (`P_rec` converse counterexample) and `P_rhs` (`?` in user rule RHS counterexample) are both valid.

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_rodriguez08.py`, zero-float, unbounded fixed-point evaluator supporting `declared`, `tplp2012`, `strict_exact`, `strict_sub`, nullary/ground/swapping substitutions, and `if-then`, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `STRICT_DOM_REMARK_OK`
  - `THEOREM1_OK checked=238`
  - `COR2_AND_COUNTEREXAMPLES_OK`
  - `ALL_CLEANROOM_OK`
- **Finder verifier** (`targets/rodriguez-fsttcs2008.1764-picrwl-csubst/verify.py`, read in full, 479 lines):
  - AST audit: `lines=479 imports=['ast', 'itertools', 'os'] floats=[] float_calls=[] divs=[] fdivs=0`, `AST_CLEAN`
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `LEMMA_1_2_RAW_OK trees=4`
  - `DECLARED_DOM_REMARK_OK`
  - `THEOREM_1_OK cases=560`
  - `DET_COUNTEREX_RHS_OK sg_f1_len=2 pl_f1_len=3`
  - `DET_QFREE_OK`
  - `DET_CONVERSE_COUNTEREX_OK sg_a=4 pl_a=5 exprs=8`
  - `ALL_CHECKS_PASSED`

## 4. Non-Blocking Nits
1. `PROOF.md` (Corollary 2(2), definition of `M`): omits the clause `M(if e_1 then e_2) = M(e_2)` if `M(e_1) = true`, else `⊥`, even though every CS includes `if true then X -> X` (`if then` is not `?`). With that clause added, `[[e]]_{P_rec}^{pl} = downclosure(M(e))` holds for all `?`-free `e ∈ Exp_⊥` (verified in `check_rodriguez08.py`).
2. `verify.py:245` comment says `? in RHS`, though `prog1..prog3` only put `?` in `exprs`/`thetas` (not in user rule RHSs), and `STD_RULES` omits `if true then X -> X` (harmless since no test uses `if`).

## 5. Gate 2 Residual (`watch-1`)
- OpenAlex free daily budget hit `$0` (`HTTP 429`, resets `2026-12-25T04:40Z`); check remaining unread citers flagged in `TARGET.md` once complete.
