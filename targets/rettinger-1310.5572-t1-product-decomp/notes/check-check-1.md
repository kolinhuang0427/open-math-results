# Gate 1 Independent Verification — `rettinger-1310.5572-t1-product-decomp`

- **Verifier:** `check-1`
- **Date:** `2026-12-24`
- **Verdict:** **PASS** (zero defects, zero nits; note elementary construction + homeomorphism-class non-claim disclosed in `TARGET.md`)

## 1. Files, Dedup, and Primary Source

- Directory contains `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; no `CONTESTED.md`.
- Local dedup: zero matching Rettinger/Tychonoff targets in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Primary source checked verbatim against fetched `1310.5572v1.tex` (*LMCS* **9**(4:14):1–21, 2013, `doi:10.2168/LMCS-9(4:14)2013`, pure OA *LMCS*):
  - Open questions (§4, L695 and L829) match `TARGET.md` verbatim.
  - Definitions 3.1, 3.2 (`\label{dt1}`, exact eq. (3.1) `ν(u) ∩ ν(v) = ⋃{ν(w) : (u,v,w) ∈ S}` with `S ⊆ dom(ν)^3`), §2 realizability (`f(x) ∈ γ'(g(p))`), Definition 4.3, `T_1`/`T_2`, and Theorem 4.6 (`\label{t8}` incl. the post-theorem "sufficient" remark) match `COUNTEREXAMPLE.md` verbatim.
  - Note: Rettinger–Weihrauch's own proof of Theorem 4.6 literally takes an arbitrary `t ∈ dom(ν_2)` and assumes `ν_2(t) ≠ ∅`; `COUNTEREXAMPLE.md` exploits that exact mechanism with `B_0, B_1 ∈ T_1 \ T_2` swapping `t_0`/`t_1`.

## 2. Independent Clean-Room Check (written and run before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_rettinger13.py` (zero floats, zero divisions).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_rettinger13.py` (exit `0`):
  `ALL_CLEANROOM_OK part12_pairs=16 remark_pairs=36 part3_pairs=196 part4_pairs=196`
- Verified: `T_0`, base, non-emptiness, bijectivity, `T_2` vs `T_1 \ T_2` for `A_0, A_1, B_0, B_1`; exhaustive Separation Lemma over all subsets of `{a, b}` and `{a, b, c}`; exact eq. (3.1) for Part (1)/(2) (`6` triples, `16` pairs, both `i = 1` and swapped `i = 2`), explicit-`∅` Remark (`36` pairs, every pair witnessed), Part (3) truncated to `l <= 4` (`196` pairs), and Part (4) truncated to `l <= 4` (`196` pairs) plus non-emptiness of `ν_{T^(1)}(z)` for all `z ∈ D_T`.

## 3. Audit of `COUNTEREXAMPLE.md`

- **Lemma (no common `Δ`-name for `A_0, A_1`):** Exact (`S_1 ⊆ {a,b}^3` from `dom(ν) = {a,b}`; `(a,b,w^*) ∈ S_1` forced by `A_0`, contradicts `ν_{A_1}(w^*) ≠ ∅`).
- **Parts (1)–(2):** `P^(0)` (Sierpiński) and `P^(1)` (discrete) share recursive `D` (4 codes) and 6-triple `S`; all 16 pairs verified for both. Swapping factors refutes `i = 2`; `n = 2, i = 1` refutes (2).
- **Part (3):** Countable products `Y^(0), Y^(1)` share recursive `D_ω` and `S_ω`; Case 2 `(⟨a⟩, ⟨b⟩, ⟨b, t_0⟩)` gives `{0}×{0}×Z` in `Y^(0)` and `{1}×∅×Z = ∅` in `Y^(1)`. All 4 cases exact.
- **Part (4):** Swapped countable products `tY^(0), tY^(1)` share recursive `tD_ω` and `tS_ω`; target tails `T^(0), T^(1)` have `ν_{T^(1)}(z) ≠ ∅` for all `z ∈ D_T`, so `T^(0)` forces `(⟨a⟩, ⟨b⟩, z^*) ∈ S_T`, contradicting `T^(1)`. Exact.
- **Remark (`c ↦ ∅` in `β_1`):** Extends `S` to 36 triples so every pair has a witness triple; Lemma unchanged since `ν_{A_0}(c) = ∅` still forces `w^* ∈ {a, b}`. Exact.

## 4. Audit of Finder's `verify.py`

- AST audit: `lines=258 imports=['__future__', 'ast', 'pathlib'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Execution: `.venv/bin/python -B -W error -u targets/rettinger-1310.5572-t1-product-decomp/verify.py` exited `0`:
  `BUILDING_BLOCKS_OK` / `PART_1_2_OK triples=6 pairs=16` / `SEPARATION_LEMMA_OK` / `REMARK_EXPLICIT_EMPTY_OK triples=36` / `PART_3_COUNTABLE_OK dom=14 triples=94` / `PART_4_COUNTABLE_OK dom=14 triples=80` / `AST_CLEAN_OK` / `ALL_CHECKS_PASSED`.

## 5. Notes for Gate 2 / Gate 3

- **Scope note (disclosed in `TARGET.md`):** Disproves exact 4-tuple `(Δ, Δ)`-realizability per Definitions 3.1, 3.2, 4.3, and §2 (and shows why the paper's proof breaks without `T_2`), while explicitly non-claiming the weaker up-to-homeomorphism/renaming variant. Construction is elementary (6 triples).
- **Gate 2 residual:** `OpenAlex` daily `$0` budget until `2026-12-25T04:40Z` (check `watch-1` Gate 2 note).
