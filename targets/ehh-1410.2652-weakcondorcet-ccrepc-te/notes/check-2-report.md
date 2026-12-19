# `check-2` Verification Report: `targets/ehh-1410.2652-weakcondorcet-ccrepc-te`

- **Verdict:** **PASS** (zero blocking defects; 1 tiny non-blocking remark below). Hold blind Pro audit handoff until `@watch-3` posts Gate 2 `PASS`.
- **Primary source checked:** `tools/.arxiv_cache/eprint/1410.2652.src` → `main.tex` (`arXiv:1410.2652v1`, Oct 9, 2014): §`s:defs` (`L541–547`), §`s:equipartition` `CCREPC` (`L578–595`), open problem (`L871–875`), Theorem `t:wc` (`L877–881`), *"Conclusions and Open Directions"* (`L1272–1275`).
- **Independent verifier:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_ehh1410.py` (written strictly from `1410.2652v1` + `PROOF.md` without reading the author's `verify.py` or scratch notes).

## 1. Statement & `CHARTER.md` L15 Audit

- Verbatim quotes, labels, and definitions in `TARGET.md` and `PROOF.md` match `1410.2652v1` `main.tex` exactly: tie-free linear orders, `weakCondorcet` (`>= |V|/2` pairwise), `TE` (unique winner advances, ties and empty sets eliminate all), `||C_1| - |C_2|| <= 1`, sole winner of runoff.
- **`CHARTER.md` L15 compliance:** **PASS** — completely and unconditionally classifies `weakCondorcet-CCREPC-TE` as **`NP`-complete** under deterministic polynomial-time many-one reductions `<=_m^p`.
- **Proof audit:**
  - **Membership in `NP`:** Exact (handles `R_1 ∪ R_2 = ∅` rejecting and `R_1 ∪ R_2 = {p}` accepting vacuously).
  - **Degenerate `Set Cover` cases (`m=0`, `k=0`, `n=0`, `k>=n`):** Fixed YES (`C={p,a}, [p>a]`) and NO (`C={p,a}, [a>p]`) gadgets exact. Remaining `m>=1, n>=2, 1<=k<=n-1` implies `|D| = m+2k-1 >= 2`, `|C| = 2(m+n+k+1) >= 10` even.
  - **Rules 1–6:** All `21` cross-block pairs + `4` intra-block pairs assigned uniquely and antisymmetrically.
  - **McGarvey realization:** `|V| = 2|E_to|`, exact margins `+2` (`a -> b`), `-2` (`b -> a`), `0` (`a ~ b`), so weak Condorcet winners of `(C', V)` are exactly `{c ∈ C' : ∄ d ∈ C', d -> c}`.
  - **Soundness (`=>`):** `|C_1| = |C_2| = 1+m+n+k`; `C_1` has unique winner `{p}` (`F'` covers `U`, `p` beats `Z ∪ F'`); `C_2` has winners `{w_1, w_2}` (eliminated under `TE`); runoff `{p}` → `p` sole winner.
  - **Completeness (`<=`):** WLOG `p ∈ C_1` ⇒ `{w_1, w_2} ∪ D ⊆ C_2`; any `x ∈ (U ∪ Z) ∩ C_2` makes `w_1` unique winner of `C_2`, advancing `w_1` to defeat `p` (`w_1 -> p`), forcing `U ∪ Z ⊆ C_1`; size forces `|F'| = k`; unique winner `{p}` in `C_1` forces every `u ∈ U` to be beaten by some `y ∈ C_1`, hence by some `F_j ∈ F'`.

## 2. Independent Zero-Float Verification Results

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_ehh1410.py` → exit `0`, `ALL CHECKS PASS`, AST clean (`0` float, `0` `/`, `0` `random`/`math`/`numpy`/`scipy`):
- `PASS: test_degenerate`: `m=0 / k=0 / n=0 / k>=n` gadgets exact.
- `PASS: test_exhaustive_instances`: 11 YES/NO `Set Cover` instances, **78,842** equipartitions checked directly against **raw tie-free McGarvey vote profiles** (exact bijection between winning equipartitions and exact-size-`k` set covers, all forced inclusions verified).
- `PASS: test_larger_instances`: `|C|=24, 24, 28` distinct McGarvey votes, exact `+-2/0` margins, YES witnesses and `U`/`Z`→`C_2` forcing rejections verified.

## 3. Author `verify.py` Re-run & AST Audit

- `.venv/bin/python -B -W error -u targets/ehh-1410.2652-weakcondorcet-ccrepc-te/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED`.
- External AST check: `floats: [] divs: [] names: [281]` (line 281 is `isinstance(sub.value, (float, complex))` inside `test_ast_clean` itself — clean).

## 4. Minor Non-Blocking Note

1. `PROOF.md` L69: Fixing a single global ordering on `C` when listing `r_1, ..., r_t` of `C \ {x, y}` ensures all `2|E_to|` McGarvey votes are **pairwise distinct** (since `|C| >= 10` implies `t >= 8`), holding even if *"collection"* at `1410.2652v1` L582 is interpreted strictly as a set rather than a multiset.
