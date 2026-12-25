# Gate 1 Independent Verification — `hella-1509.07204-unary-minc-sat`

**Verdict: PASS** (0 blocking defects; 3 minor non-blocking nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/hella-1509.07204-unary-minc-sat/` (`owner: scout-4`)
**Primary Source:** Lauri Hella and Johanna Stumpf, *"The expressive power of modal logic with inclusion atoms"*, *Proceedings of GandALF 2015*, *EPTCS* **193**, 2015, pp. 129–143, `doi:10.4204/EPTCS.193.10`, `arXiv:1509.07204`, Creative Commons Attribution License (`CC-BY`).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (7,607 B), `PROOF.md` (28,479 B), `verify.py` (26,544 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `1509.07204` / `EPTCS.193.10` / `Stumpf` in `targets/`, `INDEX.md`, or `RESULTS.md` (existing `hella-1504.06409-bintree-minc-lax` and `hella-1609.06951-val-minc` are distinct papers).
- Hygiene grep matched only `TARGET.md:4:owner: scout-4` (zero `.tex`/`.src`/`tools/`/`file://`/internal-agent leaks). Relative links valid; `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

Downloaded `https://arxiv.org/pdf/1509.07204` (`HTTP 200`, 175,883 B, 15 pp.) and verified pp. 1–6 and 13–15:
- Header & license: *EPTCS* **193**, 2015, pp. 129–143, `doi:10.4204/EPTCS.193.10`, Creative Commons Attribution License.
- Definitions (§2.1 pp. 131–132, §3 p. 134, §1 p. 130 for `ML(▽)`): NNF `ML(Φ)`, no nesting of inclusion atoms in `MINC`, lax team semantics, `ML(▽)` semantics, and flatness Proposition 2.5 match `TARGET.md` and `PROOF.md`.
- Open question (§6, pp. 142–143) and footnote 1 (p. 143) match `TARGET.md` verbatim.

## 3. Mathematical Audit & Clean-Room Check

Line-by-line audit of `PROOF.md`:
- **Step 1 (`PSPACE`-hardness):** flatness of `ML` under both lax and strict team semantics reduces Kripke satisfiability of basic modal logic `K` (Ladner 1977) to all 8 lax and 4 strict problems. Sound.
- **Step 2 (Linear translation `τ : MINC_1 → ML(▽)`, Lemma 1):** `τ(φ ⊆ ψ) = ((φ ∧ ψ) ∨ (φ^D ∧ ψ^D)) ∨ (▽ψ ∧ ▽ψ^D)` is exact under both lax and strict semantics (pairwise disjoint `T_1, T_2, T_3` in all 3 cases of `(⇒)` and both subcases of `(⇐)`). Sound. (See Nit 1 for the constant `4|θ|` vs `5|θ|`.)
- **Step 3 (Nonempty-team to pointed reduction, Lemma 2):** `□φ ∧ ◇(p ∨ ¬p)` works uniformly for lax and strict semantics on both general and finite models. Sound.
- **Step 4 (`NPSPACE` procedure `Check(θ)` / `Solve(O, W_req, ℓ)`):**
  - Pre-order occurrence processing (`Occ(θ)`) ensures every parent is processed strictly before its children and `B ∩ D = ∅`.
  - Witness obligation tracking (`M`, `W_req`, `W_deep`) handles nested `▽`, `▽` behind `□` and `◇`, and `D = ∅, W_deep ≠ ∅`.
  - Space bound `O(N · d) = O(N^2)` nondeterministic bits ⇒ `DSPACE(N^4) ⊆ PSPACE` by Savitch's theorem.
  - Soundness (finite execution tree ⇒ finite Kripke model `T_o = {u : o ∈ O_cur(u)}`) and Completeness (depth-`d` unfolding preserving `last(T'_o) = T_o`, witness paths `π_t`, and pruning `C(π)`) are airtight for both lax and strict semantics.

Independent zero-float clean-room verifier (`scratch/check_hella15.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Verified `τ` equivalence across all 2-world models over `{p, q}` and all teams (lax & strict) including nested `◇(p ⊆ q)`, `□(p ⊆ q)`, `(p ⊆ q) ∨ r`, `(p ⊆ q) ∧ r` (`eq_checks=59392`).
- Implemented `npspace_check` from scratch with witness-tree reconstruction & semantic verification across 13 crafted `MINC_1` and `ML(▽)` cases (lax & strict).
- Result: exit `0`, `CLEAN_ROOM_HELLA15_ALL_OK eq_checks=59392 solver_cases=13`.

## 4. Audit & Execution of `verify.py`

Read `targets/hella-1509.07204-unary-minc-sat/verify.py` (694 lines) in full:
- Logic of `ml_dual`, `ml_eval`, `team_eval`, `translate`, `compile_formula`, `sat_npspace` (with model reconstruction), `check_lemma1`, `check_lemma2`, `check_handcrafted`, `check_fuzz`, and `check_mutations` is exact.
- External AST audit: `IMPORTS: ['ast', 'sys']`, `HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/hella-1509.07204-unary-minc-sat/verify.py` (exit `0`):
  - `AST_SELF_AUDIT_OK`
  - `MODELS_ENUMERATED count=264`
  - `LEMMA1_OK pairs=56 checks=116480`
  - `LEMMA2_OK forms=7`
  - `HANDCRAFTED_OK cases=16 (lax+strict)`
  - `FUZZ_OK n=120 lax=(80S/40U) strict=(80S/40U)`
  - `MUTATION_TESTS_OK caught=7/7`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.

## 5. Non-Blocking Nits

1. **Constant factor in `PROOF.md:54`:** writes `|τ(θ)| ≤ 4|θ|` (false on `θ = (p ⊆ q)`, where `|θ| = 3` and `|τ(θ)| = 13 > 12`); the tight linear bound is `|τ(θ)| ≤ 5|θ|` (since every inclusion atom has `|φ| + |ψ| + 1 ≥ 3`, giving `2|φ| + 4|ψ| + 7 ≤ 4(|φ| + |ψ| + 1) + 3 ≤ 5(|φ| + |ψ| + 1)`).
2. **`TARGET.md` front-matter & minor typo:** `vor_url` and `license` are nested under `identifiers:` rather than top-level YAML keys (no `source` key), and `## Step-0 Dedup and Novelty Check` uses mild internal heading wording (`Step-0`); `PROOF.md:78` writes `p lor ¬p` (missing backslash).
3. **`verify.py` docstring / self-audit minor polish:** docstring line 15 says `"Six adversarial mutation/corruption tests"` while 7 tests run (`caught=7/7`); `ast_self_audit()` does not check `ast.AugAssign` or `ast.Pow` (external audit confirmed 0 hits anyway).
