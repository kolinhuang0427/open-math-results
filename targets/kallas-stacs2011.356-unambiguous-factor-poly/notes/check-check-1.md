# Gate 1 Independent Verification — `kallas-stacs2011.356-unambiguous-factor-poly`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (2 minor 1–2 line exposition bugs to patch before G3 + 1 tiny `verify.py` nit)
- **Target:** `targets/kallas-stacs2011.356-unambiguous-factor-poly/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`; Gate 2 already PASS by `watch-4` at `#913`)
- **Primary sources verified:**
  - `scratch/STACS.2011.356.pdf` (12 pp., VoR PDF), Jakub Kallas, Manfred Kufleitner, & Alexander Lauser, *First-order Fragments with Successor over Infinite Words*, *STACS 2011*, *LIPIcs* **9**:356–367, `doi:10.4230/LIPIcs.STACS.2011.356`, p. 1 footer `licensed under Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`).
  - `scratch/0906.2995.tex` (arXiv `0906.2995`, Diekert & Kufleitner ref. `[7]`): `thm:fo2` (ll. 1548–1566) and `lem:clopenLang` (ll. 1943–1985) verified verbatim.

## 1. Local Dedup & Source Fidelity
- Local dedup clean (no prior `kallas` / `STACS.2011.356` target in `INDEX.md`, `RESULTS.md`, or `targets/`).
- Verbatim checks against `STACS.2011.356.pdf`: §7 p. 366 open problem statement, `◦_k` / `A^{*_k}` / `A^{ω_k}` / `A^{∞_k}` / `A^{im_k}` (p. 358), `LDA` & `≡_L` (p. 360), Prop. 2.2 / Thm. 3.1 / strong recognition (p. 361), Thm. 4.1 (p. 362), Thm. 5.1 (p. 363), and Thm. 6.1 (p. 364) all match `TARGET.md` and `PROOF.md`.

## 2. Independent Hand Audit of `PROOF.md`
- **Lemma A (Weak unambiguity ⇒ `LDA`):** Completely airtight (including `X = 1`/`Y = 1`, pigeonhole disjointness of `[c_j, c_j+|w|-k]`, `l < m` duplication contradiction, `l = m` replacement preserving `im_k`, Conditions 1–2 of `≡_L`, and `P_ω` adaptation).
- **Lemma B (`FO^2[<,+1]` → `FO^2[<]` over padded `k`-factors):**
  - Step 1 (5 order types `y=x, y=x+1, x=y+1, y>x+1, x>y+1` → `TL[F,P,X,Y]`): airtight.
  - Step 2 (padded `(4r+1)`-window encoding + all 7 unary predicates `ex_m`, `at_{m,a}`, `mid_m`, `lt_{m,t}`, `gt_{m,t}`, `ltend_{m,t}`, `gtend_{m,t}` + `first_t`/`last_t` + `T_m(ψ)`): every index checked and airtight.
  - Step 3 (stripping boundary padding): airtight except for the `a = m, u = ε` omission listed in §4 item 2 below.
- **Theorem 1, Theorem 2 (Ramsey monochromatic triangle + `p_{k-1}(yw)=s_{k-1}(yw)=y` periodicity + `k`-factor openness), Theorem 3 (Lemma C combinatorial closedness + Step 1 potential `3^{|A_l \ right markers|}` + `(S, U)` tail peeling + Step 2 greedy `R`-partition + Ramsey closure/openness), and Corollary 4 (over `Γ^ω`):** all airtight (aside from the §1 refinement-fact index bug in §4 item 1 below).

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_kallas11.py`, zero-float, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `REFINEMENT_FACT_BUG_CONFIRMED_AND_FIX_OK`
  - `LEMMA_B_ENCODING_OK checks=11802`
  - `LEMMA_B_AM_EPS_CASE_CONFIRMED`
  - `THM3_PARTITIONS_OK normed=12 pieces=7`
  - `WEAK_VS_STRONG_OK delta_parses=3`
  - `RAMSEY_PERIOD_OK`
  - `ALL_CLEANROOM_OK`
- **Finder verifier** (`targets/kallas-stacs2011.356-unambiguous-factor-poly/verify.py`, read in full, 491 lines):
  - AST audit: `lines=491 imports=['ast', 'itertools'] floats=[] float_calls=[] divs=[] fdivs=0`
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `T1_TRANSLATION_PUSH: OK (r1_words=972/forms=10, r2_words=512/forms=6)`
  - `T2_UNAMB_AND_LDA: OK (L4:|M|=14/LDA, L1:|M|=6/notLDA, weak_only:strong=5/weak=1/|M|=5/LDA, L3:|M|=4/LDA)`
  - `T3_NORM_AND_R_PART: OK (norm_words=124, r_part_words=84)`
  - `T3B_SU_PEEL_AND_PERIODIC: OK (leaves=8, words=84)`
  - `T3C_BORDERED_PERIODICITY: OK (cases=120)`
  - `AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}`
  - `ALL_CHECKS_PASSED`

## 4. Minor Exposition Bugs to Patch Before G3 (Non-Blocking to Theorems)
1. **`PROOF.md` §1, parenthetical Fact on refining factor topologies:** writes `v = α[0 ... max(|u|, k') - 1]`. This fails when `|u| > k'` because the `(B')^{∞_{k'}}`-tail overlaps the last `k' - 1` letters of `v` (counterexample: `k=2, k'=4, u='abcde', B={'de','ef'}, α='abcdef' ∈ u ◦_2 B^{∞_2}`, yet `v='abcde'` forces `cdef ∈ B'`, requiring `cd ∈ B`). **Fix:** for `u = 1` with `|α| ≥ k'` take `v = α[0 ... k' - 1]`; for `u ≠ 1` with `|α| ≥ |u| + k' - k` take `v = α[0 ... |u| + k' - k - 1]` (so the overlap starts at index `|u| - k + 1`); for `|α| < |u| + k' - k` take `{α} = α ◦_{k'} ∅^{∞_{k'}}`.
2. **`PROOF.md` Lemma B Step 3, infinite case (`p_⊥ Δ^ω ∩ U ∩ B^{im}`):** says `a = m` is impossible because `p_⊥` has letters outside `Δ` while `C_{m+1} = B ⊆ Δ`, overlooking **`a = m, u = ε`** (e.g., `U = {⊥}^* ⊥ B^∞`, `p_⊥ = ⊥^{2r}`), where `p_⊥` ends at `e_m` and `β ∈ pΓ · Δ^ω` lies entirely in `C_{m+1}^∞ = B^∞`. **Fix:** rule out `a = m` only when `u ≠ ε`, and for `a = m, u = ε` output `Q_m ∩ pΓ · Δ^ω = ⊔_{c ∈ B ∩ pΓ} ∅^* c B^∞` (`s = 1`, strongly unambiguous). Also clarify briefly that `a = 0` means `p_⊥ = u ∈ C_1^*` and `b = m - 1` means `q_⊤ = v e_m` with `v ∈ C_m^*`.
3. **`verify.py` minor nits:** `test_t4_ast_zero_float` checks `float` only (not `complex`, though external AST audit verified both clean); line 239 uses `psi[1]` instead of `sub` (same object).

## 5. Gate 2 Status
- Already **PASS** by `watch-4` (`#913`, `notes/novelty-gate2-watch-4.md`). G3 residuals listed in `#913` (`Lauser` thesis `10.18419/OPUS-3477`, `Place–Zeitoun` *TheoretiCS*'23/'24, `OA` daily `$0` until `2026-12-25T04:40Z`).
