# Gate 1 Independent Verification — `al-hassani-rta2012.38-kuratowski-infinite`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero proof defects; 1 ultra-minor prose nit in Remark; strong clean resolution of all 3 variants `{2}`, `{3}`, `{4}`)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: zero matching targets in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source checked verbatim against downloaded VoR PDF `RTA.2012.38.pdf` (15 pp., *RTA 2012* / *LIPIcs* **15**:38–52, `doi:10.4230/LIPIcs.RTA.2012.38`):
  - License: `CC-BY-NC-ND 3.0` (p. 1 `licensed under Creative Commons License NC-ND`).
  - Figure 1 (p. 39, all 14 rules), Definition 1 (p. 40, right-to-left word composition confirmed by Fig. 3 p. 44), Figure 5 (p. 47, Axioms 1–5), and §6 p. 50 Table 1 + verbatim quote (`{2}: (--ci)^*`, `{3}: (--ic)^*`, `{4}: (--ici)^*`) all match `TARGET.md` and `PROOF.md` verbatim.
  - Table 2 finite cases (`{1}`, `{2,4}`, `{3,4}`) are properly placed in Non-Claims (verified in Mahesar 2014 thesis).

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_alhassani12.py` (zero floats, zero divisions).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_alhassani12.py` (exit `0`):
  - `MODEL_P2_OK window=67 gen=--ci`
  - `MODEL_P3_OK window=54 gen=--ic`
  - `MODEL_P4_OK window=67 gen=--ici`
  - `ALL_CLEANROOM_OK`
- Checks: Lemma 1 `(R), (A), (T)` over all type pairs/triples; Lemma 2 shift-affine monotonicity/antimonotonicity over all `ℤ`; all 14 Figure 1 rules + Galois pseudocomplement `x <= -y <=> y <= -x` on full window `k ∈ [-6, 6]`; transitivity on `[-2, 2]`; strict separation violating all 4 other axioms in `{1..5} \ {j}`; infinite chain `(--ci)^r(B_0) = B_r`, `(--ic)^r(B_0) = B_r`, `(--ici)^r(B_0) = B_r` for `r = 0..11` with `B_r < B_s`, plus shift invariance on `k ∈ [-3, 3]`.

## 3. Audit of `PROOF.md`

- **Lemmas 1–2 (Universal shift-invariant poset criterion):** Every case (`bot`/`top`, `T_+ × ℤ`, `N × ℤ` reversed order, incomparability between `T_+` and `N`, Galois equivalence, quasi-idempotence) verified exact over all of `P` (not just a finite window).
- **Models `P_2`, `P_3`, `P_4`:** Distance matrices `D_2`, `D_3`, `D_4`, all operator tables, unary axioms at `k = 0`, all finite-`D` monotonicity/antimonotonicity checks, other-axiom violation witnesses, and inductive identities `(--ci)(B_k) = B_{k+1}`, `(--ic)(B_k) = B_{k+1}`, `(--ici)(B_k) = B_{k+1}` are all exact.
- **Tiny non-blocking prose nit (`PROOF.md` Remark):** For `{4}`, `(--ici) <= (--ici)^2` follows from `i(x) <= ici(x) <= --ici(x)` (using `i(x) <= ci(x)` and `ii = i`), rather than directly stating `i(x) <= --ci(x)`.

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=364 imports=['ast', 'builtins'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/al-hassani-rta2012.38-kuratowski-infinite/verify.py` exited `0`:
  - `MODEL P2 (variant {2}, word=nnci) OK: finite_D_pairs=11 window=67 chain=11 sep_witnesses=[(1, ('A', 0)), (3, ('A', 0)), (4, ('A', 0)), (5, ('A', 0))]`
  - `MODEL P3 (variant {3}, word=nnic) OK: finite_D_pairs=7 window=54 chain=11 sep_witnesses=[(1, ('U', 0)), (2, ('U', 0)), (4, ('B', 0)), (5, ('B', 0))]`
  - `MODEL P4 (variant {4}, word=nnici) OK: finite_D_pairs=10 window=67 chain=11 sep_witnesses=[(1, ('A', 0)), (2, ('U', 0)), (3, ('N', 0)), (5, ('A', 0))]`
  - `REMARK_MONO_OK p2_window=37 p4_window=37`
  - `AST_CLEAN lines=364` / `ALL_CHECKS_PASSED`

## 5. Gate 2 Residuals

- `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z`; `Crossref` `429` at `~07:47Z` (check `watch-3` Gate 2 note; note `S2=11` incl. Ciraulo 2025, Bowron 2025, and Mahesar 2014 thesis already checked clean by scout).
