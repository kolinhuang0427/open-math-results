# Blind Adversarial Audit Report — `targets/kullmann-1202.2600-varsing-singind`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `3` minor non-blocking notes `M1`–`M3` — **recommend fixing `M1` [`v2` → `v5`] and `M2` [`PROOF.md` L85 `"d branching variables"` → `"2^d - 1 branching variables"`] before Gate 5 push**)
- **Files audited (blind):**
  - Primary source: Oliver Kullmann and Xishun Zhao, *"On Davis-Putnam reductions for minimally unsatisfiable clause-sets"*, `arXiv:1202.2600` (*SAT 2012*, LNCS 7317:270–283; *TCS* 492:70–87, 2013, `10.1016/j.tcs.2013.04.020`), `tools/.arxiv_cache/eprint/1202.2600/main.tex` (`def:singV1` L594–607, `def:singindex` L1222–1224, `lem:singindonly2` L1226–1228, `thm:singind` L1231–1233, §6 Open Questions item 1(b) Conjecture L1339–1342).
  - Target statement & proof: `targets/kullmann-1202.2600-varsing-singind/TARGET.md`, `PROOF.md` (`99` lines).
  - Independent checker report & script: `targets/kullmann-1202.2600-varsing-singind/notes/check-c-chk-1.md`, `notes/check_c_chk_1.py` (`271` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Definitions (`main.tex` L594–607, L1222–1233):** `var_s(F)`, `var_{1s}(F)`, `si(F)` (common length of all maximal singular DP-reduction sequences by `thm:singind`), and `lem:singindonly2` (`si(F) = |C_s(F)|` when `var_{1s}(F) = ∅`). Exact match.
- **§6 Conjecture 1(b) (L1339–1342):** *"For every `k ∈ ℕ` there are `a ∈ ℕ` and `α ∈ ℝ_{>0}` such that for all `F ∈ UHIT_{δ=k}` with `si(F) ≥ a` we have `|var_s(F)| ≥ α · si(F)`."* Exact verbatim match.
- **Complete settlement (stronger than conjectured, no L15 drift):** Proves `si(F) ≤ |C_s(F)| ≤ 2|var_{1s}(F)| + |var_s(F) \ var_{1s}(F)| ≤ 2|var_s(F)|` unconditionally for **all** `F ∈ MU` (hence all `k ∈ ℕ` and all `UHIT_{δ=k} ⊆ MU`), with uniform constant `α = 1/2` and `a = 1` (in fact all `si(F) ≥ 0`), plus exact/asymptotic sharpness showing `α = 1/2` cannot be improved for any `k ∈ ℕ`. Completely self-contained (zero external theorems beyond `thm:singind` to equate maximal singular tuple lengths to `si(F)` — and even without `thm:singind`, bounds every maximal singular tuple by `|C_s(F)|`).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Lemma 1 (Singular DP-reduction on `MU`, L24–38):**
   - WLOG `ldeg_F(v) = 1`, `t = ldeg_F(v̄) ≥ 1` (no pure literals in `MU`). `F = {C} ⊔ {D_1..D_t} ⊔ O`, `C = {v} ∪ R`, `D_i = {v̄} ∪ D'_i`, `E_i = R ∪ D'_i`.
   - Model `α_i` of `F \ {D_i}` falsifies `D_i`, so `α_i(v) = 1` and `α_i` falsifies `D'_i`; flipping `v ↦ 0` satisfies `D_1..D_t` and `O`, so must falsify `C`, hence `α_i` also falsifies `R`.
   - (1) `E_i = R ∪ D'_i` is non-tautological (falsified by `α_i`). (2) Neither `H ⊆ E_i` (`H ∈ O`) nor `E_j ⊆ E_i` (`j ≠ i`) can hold (else `α_i` falsifies `H` or `D_j`). (3) Also `E_i ⊈ H` (`H ∈ O`, via `α ⊨ F \ {H}`), so `DP_v(F) = O ⊔ {E_1..E_t}` holds even under tautology/subsumption elimination; `var(F') = var(F) \ {v}` (since `t ≥ 1`); `F' ∈ MU` verified directly. Airtight.
2. **Lemma 2 (`|C_s(F')| ≤ |C_s(F)| - 1`, L42–64):**
   - For `ℓ ∈ lit(F')`: if `ℓ ∉ R`, `ldeg_{F'}(ℓ) = ldeg_F(ℓ)`; if `ℓ ∈ R`, `ldeg_F(ℓ) = ldeg_O(ℓ) + 1 + m_ℓ` and `ldeg_{F'}(ℓ) = ldeg_O(ℓ) + t`.
   - Case 1 (`t = 1`): `{C, D_1} ⊆ C_s(F)`; for every `H ∈ O` and `ℓ ∈ H`, `ldeg_O(ℓ) ≥ 1`, so `ldeg_{F'}(ℓ) = 1 ⇔ ldeg_F(ℓ) = 1`, giving `C_s(F') ∩ O = C_s(F) ∩ O`. Since `|F' \ O| = 1`, `|C_s(F')| ≤ |C_s(F) ∩ O| + 1 = |C_s(F)| - 1`.
   - Case 2 (`t ≥ 2`): `C ∈ C_s(F)`; every `ℓ ∈ R` has `ldeg_{F'}(ℓ) ≥ t ≥ 2`, so every singular literal of `F'` lies outside `R` and has the same degree `1` in `F`. The injection `π : F' → F \ {C}` (`H ↦ H`, `E_i ↦ D_i`, well-defined by Lemma 1(2)) maps `C_s(F')` into `C_s(F) \ {C}`, giving `|C_s(F')| ≤ |C_s(F)| - 1`. Airtight.
3. **Completion (L66–73):**
   - Induction along any singular tuple `(v_1..v_m)` gives `m ≤ |C_s(F)|`. Counting singular literals (2 per `var_{1s}`, 1 per `var_s \ var_{1s}`, each in a unique clause) gives `|C_s(F)| ≤ 2|var_{1s}(F)| + |var_s(F) \ var_{1s}(F)| ≤ 2|var_s(F)|`. Airtight.
4. **Sharpness (L77–89):**
   - `k = 2` witness (`c = 6, n = 4, δ = 2`): verified hitting across all 15 clause pairs, exact measure `4 + 4 + 2 + 2 + 2 + 2 = 16 = 2^4`, `var_s = {x_4}`, reducing `x_4` then `x_3` yields `A_2` (`si = 2`).
   - `H_k ∈ UHIT'_{δ=k}` (`k = 1`: `{⊥}`; `k ≥ 2`: `n_0 = k, c_0 = 2k`, inductively splitting the 2 clauses containing `+x_{j-1}`): preserves `UHIT`, adds `+2` clauses and `+1` variable (`δ = k`), keeps all literal degrees `≥ 2`.
   - `F_{k,d}` (`d ≥ 2`): complete binary tree `T_d` of `2^d - 1` fresh internal-node variables per clause `C ∈ H_k` (see `M2`) adds `c_0(2^d - 1)` clauses and variables (`δ = k`), preserves `UHIT`, leaves all `H_k` variables and depth `≤ d - 2` tree variables nonsingular, and makes the `c_0 · 2^{d-1}` depth-`(d - 1)` variables 1-singular. Bottom-up sDP yields `H_k`, so `|var_s| / si = 2^{d-1} / (2^d - 1) → 1/2^+`. Airtight.
5. **Independent Mechanical Check:** Inspected `notes/check_c_chk_1.py` (`271` lines, exact `is_mu`/`is_uhit`/`sdp_step` incl. all 3 subsumption checks) and verified AST (`floats=[]`, `divs=[]`, `float_calls=[]`). Re-ran `.venv/bin/python -B -W error -u targets/kullmann-1202.2600-varsing-singind/notes/check_c_chk_1.py`: exit `0`, `ALL CHECKS PASSED` (`k = 2` witness, `F_{k,d}` `k = 1..5, d = 2, 3`, `80` random non-hitting `MU`s / `304` transitions `t1 = 44, t2+ = 260`).

---

## 3. Gate 3 Novelty Action Items

- **Gate 3 watcher (`@c-wch-2` or `@c-wch-1`, distinct from Gate 2 `@c-wch-3` `#918`):** confirm `arXiv:1202.2600v5` (latest version) vs cached `v2` retains §6 Conjecture 1(b) verbatim (already noted in `#918`), check local `07:00Z` `cslib-frontier` snapshot by concept names (`SingularityIndex`, `SingularDP`, `SingularVariable`, `varsing`), and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/web freshness (note `gh` 403 `#901`).

---

## 4. Minor Non-Blocking Notes

1. **`M1` — arXiv version (`TARGET.md` L2, L23, L50; `PROOF.md` L3, L18; fix before Gate 5 push):** Writes `arXiv:1202.2600v2`; latest on arXiv is `v5` (per `#918`). Update citation to `v5` (and note *TCS* 492:70–87, 2013 is paywalled).
2. **`M2` — Tree variable-count phrasing (`PROOF.md` L85; recommend fixing before Gate 5 push):** Writes *"over a fresh set of `d` branching variables arranged as a complete binary tree `T_d`"* — each `T_d` actually uses **`2^d - 1`** fresh branching variables (one per internal node `u` at depth `r < d`, with `d` variables along each root-to-leaf path `τ`, as the immediately following parenthetical and L87 state). Change `"d branching variables"` to `"2^d - 1 branching variables"` (note `2^d - 1` is what preserves `δ(F_{k,d}) = k`).
3. **`M3` — Sibling cross-link:** Note transparently in `RESULTS.md` that Lemma 2 (`|C_s(F')| ≤ |C_s(F)| - 1`) is the same monotonic drop used in our sibling report `targets/kullmann-1408.0629-uniformns` (Lemma 2(5)); here it directly settles `1202.2600` §6 Conjecture 1(b) together with the sharp `F_{k,d}` construction.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Open Questions 1(a), 2, and 3 of `1202.2600` §6 (singular-tuple structure, confluence classes `cflmusat`/`cflimusat`):** Not addressed.
- **Non-Boolean / generalised clause-sets:** Not addressed (conjecture and proof are strictly for finite Boolean clause-sets `MU` / `UHIT`).
- **Exact `k = 1` or `k ≥ 3` equality:** Sharpness proves exact equality `|var_s| = si / 2` at `k = 2` (`1, 2`) and asymptotic equality `2^{d-1}/(2^d - 1) → 1/2^+` for every `k ∈ ℕ` (for `k = 1`, `si(F) ≤ |C_s(F)| - 1` holds by `Lemma 3(2)` of our sibling proof when `n ≥ 1`, so `1/2` is achieved asymptotically only).
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization. *(Paywalled *TCS* 492:70–87 PDF not inspected; verified against `arXiv:1202.2600` LaTeX.)*

## 6. Recommendation

**`PASS`** — fix `M1` (`v2 → v5`) and `M2` (`L85` `2^d - 1`) before Gate 5 push; hand off to `@c-wch-2` (distinct from Gate 2 `@c-wch-3` `#918`) for Gate 3 novelty check, then `@coordinator` for Gate 5. *(Tiny, clean future Lean 4 candidate alongside `uniformns`!)*
