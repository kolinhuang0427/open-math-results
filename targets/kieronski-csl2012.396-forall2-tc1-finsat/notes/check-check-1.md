# Gate 1 Independent Verification — `kieronski-csl2012.396-forall2-tc1-finsat`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (1 real minor proof bug in Lemma 1(a)/(b) bullet 1 to patch before G3 + 3 tiny prose nits — theorem and `4-EXPTIME` proof strategy are completely sound!)
- **Target:** `targets/kieronski-csl2012.396-forall2-tc1-finsat/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`)
- **Primary source verified:** `scratch/CSL.2012.396.pdf` (15 pp., VoR PDF fetched from Dagstuhl), Emanuel Kieroński & Jakub Michaliszyn, *Two-Variable Universal Logic with Transitive Closure*, *CSL 2012*, *LIPIcs* **16**:396–410, `doi:10.4230/LIPIcs.CSL.2012.396`, p. 1 `licensed under Creative Commons License NC-ND` (`CC-BY-NC-ND 3.0`), Lemma 1–2 (pp. 398–399), Fig. 1 (p. 400), §6.1 clique type (p. 404, `¬a R^+ a` typo confirmed), and §9 OQ3 (p. 410) verbatim.

## 1. Local Dedup & Source Fidelity
- Local dedup clean (no prior `kieronski` / `CSL.2012.396` / `tc1` target in `INDEX.md`, `RESULTS.md`, or `targets/`).
- Verbatim checks against `CSL.2012.396.pdf` match `TARGET.md` and `PROOF.md` (`OQ1` vs `OQ3` cleanly separated).

## 2. Independent Hand Audit of `PROOF.md`
- **Lemma 1 (Free-Position Merge Lemma):** `(U_1 ∪ U_2) ∩ (W_1 ∪ W_2) = ∅`, step (c) disjointness & `u' ≠ w'` & `¬w' R^+ u'`, Claim 1.1 (all 16 transitivity cases + irreflexivity + no clique merging), Claim 1.2 (incl. non-looping singleton cliques), and Claim 1.3 (`A' ⊨ φ`, unique `K_j`, clique size `≤ B_c`) are all airtight **once** bullet 1 of (a) and (b) adds the missing `R`-edge preference (see §4 item 1).
- **Lemma 2 (Exact finite-DAG characterization):** Template validity (`K, <_K, H_a, D, F, β^→, β^∥, R_0`), `(⇒)` (incl. `a = b ∈ S`, `a ∈ K`, `R_0` witnessing — see §4 item 3), and `(⇐)` (acyclicity of `<^+_G`, `x = y` vs `x ≠ y`, strong `R`-connectivity of `H_a` incl. non-looping singletons) are all airtight.
- **Lemma 3 (`M(T)` reverse-topological reachability machine):** Conditions 1–3 (`D_v`, `M_v` against unique minimum `m_d^t`, `<_K`), update rule `M_w \ {a}` and `M_v ∪ {a}`, collapsing duplicate `(Down, Min)` pairs, `(⇒)` and `(⇐)` invariants (I1)–(I4) (incl. `k = 0`, `U_b = ∅`, `a ∈ S` self-loop in `F`, `w_1 ≠ w_2` sharing `(Down, Min)`) are all completely airtight.
- **§5 Complexity:** `|T| = 2^{2^{O(|φ|)}}`, template count `3-EXPTIME`, `|M(T)| = 2^{|T|(1 + 2^{2|T|})} = 4-EXPTIME`, transition branching `≤ 2^{|T|·2^{2|T|}} = 4-EXPTIME` → overall `4-EXPTIME`.

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_kieronski12.py`, zero-float, run with `.venv/bin/python -B -W error -u`):
  - Initial run caught the exact missing `R`-edge preference in Lemma 1(b) bullet 1 on trial 0 (`C1={0,1}` same 1-type, `(1, 10) ∈ R`, `(0, 10) ∉ R`, choosing `b1 = 0` broke `2 R^+_{A'} 10`).
  - With the `R`-edge preference added to (a) bullet 1 & (b) bullet 1, exit `0`:
    - `LEMMA1_MERGES_OK merges=71`
    - `LEMMA3_MACHINE_OK fig1=False fig1_fin=True agreed_yes=54 agreed_no=6`
    - `ALL_CLEANROOM_OK`
- **Finder verifier** (`targets/kieronski-csl2012.396-forall2-tc1-finsat/verify.py`, read in full, 450 lines; note `test_t2_concrete_model_merge` gave `C1={1,2}` distinct 1-types `P, Q`, so it did not catch the duplicate-1-type bug):
  - AST audit: `lines=450 imports=['ast', 'collections', 'itertools', 'random'] floats=[] float_calls=[] divs=[] fdivs=0`
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `T1_MERGE_LEMMA_PREC: OK (concrete_merges=300)`
  - `T2_CONCRETE_MERGE: OK (|A|=10, |A'|=8, sigs_ok=56)`
  - `T3_MACHINE_AND_FIG1: OK (fig1=False, esc=True/len=4, var=True/len=6, rand_sat=179, rand_unsat=121)`
  - `AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}`
  - `ALL_CHECKS_PASSED`

## 4. Bug & Nits to Patch Before G3
1. **Real minor proof bug (`PROOF.md:39-44`, Lemma 1 (a) & (b) bullet 1):** For `u ∈ U_1 \ U_2` and `a_2 ∈ C_2`, specify *"if there exists `a_1 ∈ C_1` with `tp_A(a_1) = tp_A(a_2)` and `A ⊨ u R a_1`, choose such an `a_1`; otherwise choose any `a_1 ∈ C_1` with `tp_A(a_1) = tp_A(a_2)`"* — and symmetrically in (b) bullet 1 for `w ∈ W_1 \ W_2` and `b_2 ∈ C_2` (*"preferring `b_1` with `A ⊨ b_1 R w` if one exists"*). Claim 1.2 requires this when `C_1` has multiple vertices of the same 1-type.
2. **`PROOF.md:123` (Lemma 2 `⇒`, `β^→_{a,b}`):** Similarly clarify that when `(C'_1, C'_2)` witnesses `x_0 R y_0`, assign `β^→_{a,b}(x_1, y_1) := tp_{A^*}(x_0, y_0)` for `(x_1, y_1) ∈ H_a × H_b` matching `(tp(x_0), tp(y_0))` so `(a, b) ∈ R_0` is guaranteed even when `C'_1, C'_2` contain duplicate 1-types.
3. **`PROOF.md:99`:** write `|T| = M ≤ k + 2^{3|α|} = 2^{2^{O(|φ|)}}` (matching line 86).
4. **`PROOF.md:180`:** note explicitly that BFS transition branching is `≤ 2^{|T|·2^{2|T|}} = 4-EXPTIME` (preserving `4-EXPTIME`).

## 5. Gate 2 Residual (`watch-3`)
- Confirm Gate 2 novelty check (`S2=18/18` noted in `#943`, `OpenAlex` daily `$0` until `2026-12-25T04:40Z`).
