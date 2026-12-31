# Gate 1 Independent Verification — `andersen-rta2012.53-conjugacy-undec`

- **Verifier:** `check-1`
- **Verdict:** **PASS**
- **Target:** `targets/andersen-rta2012.53-conjugacy-undec/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`)
- **Primary source verified:** `RTA.2012.53.pdf` (16 pp., downloaded to scratch), Søren Bjerg Andersen & Jakob Grue Simonsen, *Term Rewriting Systems as Topological Dynamical Systems*, *RTA’12*, *LIPIcs* **15**:53–68, DOI `10.4230/LIPIcs.RTA.2012.53`, p. 1 footer `licensed under Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`).

## 1. Local Dedup & Source Fidelity
- Local dedup clean (no prior `andersen` / `RTA.2012.53` / conjugacy target in `INDEX.md`, `RESULTS.md`, or `targets/`).
- Verbatim checks against `RTA.2012.53.pdf`: §7 p. 66 open problem statement, Defs. 4.1–4.2, Cor. 4.4 + Footnote 1 (p. 58), metric `d` (p. 55), and Def. 6.1 (p. 62) all match `TARGET.md` and `PROOF.md`.

## 2. Independent Hand Audit of `PROOF.md`
- **Lemmas 1–4** checked line by line: zero mathematical defects found.
- Fixed 9-symbol signature, left-linearity, non-collapsingness, no extra RHS vars, orthogonality, and root-symbol rank acyclicity (Rules 1–3 strictly decrease rank; only Rule 4 increases rank) all hold.
- **Halting case (Lemma 2):** Primitive periods `2T+2` vs `4T+4` (and `p >= |C|` lower bound); note `q_H != q_0` ensures `T >= 1` while `T = 0` also works verbatim (`PROOF.md:27`).
- **Non-halting case (Lemma 4):** Distinct configurations `c_k` via strictly growing history `h`, Group 1 forward reversibility, involution `h(h(t)) = t`, preservation of maximal `g`-run lengths, exact redex-position preservation and equivariance (Subcase 1b reversibility and `r >= k <=> r+1 >= k+1`), and uniform continuity modulus `M_D = D + max_{0<=k<=D} height(F(c_k))` are completely airtight.

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_andersen12.py`, zero-float, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `HALTING_OK T=6 pM=14 pMp=28`
  - `NONHALTING_OK corpus=100 modulus_D=0..3`
  - `ALL_CLEANROOM_CHECKS_PASSED`
- **Finder verifier** (`targets/andersen-rta2012.53-conjugacy-undec/verify.py`, read in full, 676 lines):
  - AST audit: `lines=676 imports=['ast', 'builtins', 'os', 'sys'] floats=[] float_calls=[] divs=[] fdivs=0`, `AST_CLEAN lines=676`
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `HALTING_CASES_OK machines=3 periods=(4/8,14/28,8/16)`
  - `NONHALTING_CASES_OK machines=2 corpus=474 cont_pairs=72`
  - `ALL_CHECKS_PASSED`

## 4. Non-Blocking Nits
- `verify.py:371-376`: comment mentions `and nested F(c_0) inside s/B`, while the loop checks `wrap_g(prefix_r, f_c0)` for `prefix_r in (1, 2)` only (harmless comment mismatch).

## 5. Gate 2 Residual (`watch-3`)
- OpenAlex free daily budget hit `$0` (`HTTP 429`, resets `2026-12-25T04:40Z`); confirm Gate 2 novelty check once complete.
