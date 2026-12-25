# Gate 1 Independent Check — `barat-hajnal-ejc1578-prob13-k2s-arcwidth` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; disclose pure-int `%` in `verify.py` for G5)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (53 lines), `PROOF.md` (116 lines), `verify.py` (319 lines), `notes/novelty-scout-2.md` (49 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'barat|hajnal|1578|arcwidth|arc-width|v8i1r34'` returned only unrelated `hajnal-1993-tc0-depth3` and this target; `grep -nE "barat|arcwidth|arc-width|10\.37236/1578|v8i1r34" INDEX.md RESULTS.md` returned `0` hits (bare `1578` matches are unrelated digit substrings).
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-2`, `outcome: proved`, flat string `source:`, `doi: 10.37236/1578`, official OJS `vor_url`, `license:`, `identifiers: [doi:10.37236/1578]`, relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`, `## Scope and Non-Claims` present, no `## Literature Check`, no internal telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v8i1r34/pdf` (`HTTP 200`, `103,275` bytes, `8` pp., SHA-256 `75deeee3ce5ae3c90cfa2d14e3549218ec5f95f421ec1d080dc198d40f9099aa`) to `scratch/barat01/paper.pdf`.
- **Visually verified (`page_image` + `page_text` on pp. 1, 2, 4, 5, 7, 8):**
  - p. 1: *The arc-width of a graph*, János Barát and Péter Hajnal, *The Electronic Journal of Combinatorics* **8** (2001), `#R34`, `Submitted: January 23, 2001; Accepted: June 13, 2001.`, `MR Subject Classifications: 05C62, 05C83`.
  - p. 2 (`Definition 2`): exact match to `TARGET.md:18` (closed proper arcs of the unit circle, clockwise orientation, unique `l(u)` and `r(u)`).
  - p. 4 (`Lemma 10`): `aw(K_n) = ⌊n/2⌋ + 1`.
  - p. 5 (`Theorem 12`): `aw(K_{s,s}) = s`.
  - p. 7 (`Section 4, Concluding remarks, Problem 13`): matches `TARGET.md:22–24` verbatim: *"The results of Lemma 10 and Theorem 12 show that $K_{s,s}$ has much fewer edges than $K_{2s}$, but its arc-width is less only by one. Hence we ask the following: **Problem 13** How many edges of $K_{2s}$ can be deleted without decreasing the arc-width?"*
  - p. 8: Ref. `[1]` is J. Barát, *Width-type graph parameters* (PhD-Thesis), University of Szeged, Hungary (2001).

## 3. Hand Audit of `PROOF.md`
- **Proposition 1 (`2|F| ≥ n(n - 2k + 1)` for `n, k ≥ 1`):**
  - Proper nonempty closed arcs (Steps 1–4):
    - Step 1: `S^1 \ {l(v), r(v)} = U_v ⊔ (S^1 \ ρ(v))` is a disjoint union of two open arcs when `l(v) ≠ r(v)` (and singleton `ρ(v) = {l(v)}` directly contradicts `w ∉ L_v ∪ R_v` with `ρ(w) ∩ ρ(v) ≠ ∅`). Connectivity of `ρ(w)` gives `N_G(v) ⊆ L_v ∪ R_v ∪ C_v`, and `C_v ∩ (L_v ∪ R_v) = ∅`. Exact.
    - Step 2: `|L_v|, |R_v| ≤ k - 1` (since `v` covers `l(v), r(v)`). Inclusion-exclusion gives `deg_G(v) ≤ 2(k - 1) - |L_v ∩ R_v| + |C_v|`, rearranging with `deg_G(v) = (n - 1) - deg_F(v)` to `|L_v ∩ R_v| - |C_v| + (n - 2k + 1) ≤ deg_F(v)`. Checked `n = 1` edge case (`2 - 2k ≤ 0`). Exact.
    - Step 3: If `w ∈ C_v`, then `l(w), r(w) ∈ ρ(w) ⊆ ρ(v)` (including singletons `l(w) = r(w)`), so `v ∈ L_w ∩ R_w`. Swapping `(v, w) ↦ (w, v)` is injective, so `∑|C_v| ≤ ∑|L_v ∩ R_v|`. Exact without general-position assumptions (coinciding endpoints, identical arcs, singletons, pairs covering `S^1` all verified).
    - Step 4: Summing over `v ∈ V` gives `2|F| ≥ n(n - 2k + 1)`. Exact.
  - Improper full-circle arcs (Step 5): For `n - 2k + 1 ≤ 0`, trivial. For `n ≥ 2k`, `t` full-circle arcs satisfy `t ≤ k`, and `t = k` is impossible since remaining `n - k ≥ k ≥ 1` nonempty arcs raise width to `≥ k + 1`. Thus `1 ≤ t ≤ k - 1` (rules out `k = 1` automatically). Deleting the `t` vertices yields `n' = n - t ≥ 1`, `k' = k - t ≥ 1`, `|F'| ≤ |F|`, and `(n - t)(n - 2k + t + 1) - n(n - 2k + 1) = t(2k - 1 - t) ≥ t k ≥ 1 > 0`. Exact.
- **Upper bound on `aw(K_{2s})`:** `ρ_0(j) = [j, j + s]` on `ℝ/(2sℤ)` (`0 ≤ j ≤ 2s - 1`): proper (`1 ≤ s < 2s`), pairwise intersecting, width `s + 1` at integer points and `s` on open intervals `(t, t + 1)` (checked `s = 1` too). Exact.
- **Part 1 (`|F| ≤ s - 1 ⇒ aw(K_{2s} - F) = s + 1`):** Every vertex has `deg_G(v) ≥ s ≥ 1`, forcing nonempty arcs. Prop. 1 with `n = 2s, k = s` gives `2|F| ≥ 2s ⇒ |F| ≥ s`, contradiction. Exact.
- **Part 2 (`aw(K_{2s} - M) = s` for perfect matching `M = sK_2`):** `ρ(x_j) = [j, j + s - 1]`, `ρ(y_j) = [j + s, j + 2s - 1]` on `ℝ/(2sℤ)` (proper nonempty, singletons for `s = 1`). All four edge cases verified exact; matched pairs occupy disjoint open/closed halves `[j, j + s - 1]` and `[j + s, j + 2s - 1]` of `ℝ/(2sℤ)`, so width `≤ s` everywhere and `w_ρ(0) = s`. Lower bound: `s = 1` gives `2K_1` (`aw = 1` with nonempty arcs per Def. 2); `s ≥ 2` has `deg = 2s - 2 ≥ 2` and Prop. 1 with `k = s - 1 ≥ 1` gives `|M| ≥ 3s`, contradiction. Exact.
- **Sharpness remark:** `K_6 - 9e = C_6` (`aw = 2`, `2·9 = 18 = 6·3`), `K_3 - 3e = 3K_1` (`aw = 1`, `2·3 = 6 = 3·2`), and `n = 2s - 1, k = s - 1` (`|F| ≥ 2s - 1`). Exact.
- **Formulation note:** `TARGET.md` Scope explicitly states it solves the worst-case deletion formulation (`max m : ∀|F| ≤ m, aw(K_{2s} - F) = s + 1`) and disclaims the separate existential variant (`max{|F| : aw(K_{2s} - F) = s + 1}`).

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_barat01.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  PROP1_CLEANROOM_OK cases=796
  CONSTRUCTIONS_CLEANROOM_OK s=1..15
  SHARPNESS_CLEANROOM_OK C6_3K1
  ```
- **External strict AST audit** on `targets/barat-hajnal-ejc1578-prob13-k2s-arcwidth/verify.py` (319 lines, zero floats, zero `Div`/`FloorDiv`/`Pow`/`divmod`; **6 pure-int `%` ops** to disclose at G5 — accurately matching the docstring, which omits `%` from the forbidden list):
  ```
  EXT_AST_HITS: [('Import', 21, ['ast']), ('Import', 22, ['pathlib']), ('Mod', 54), ('Mod', 119), ('Mod', 168), ('Mod', 169), ('Mod', 246), ('Mod', 101)]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  TEST1_CONSTRUCTIONS_S1_TO_12=PASS
  TEST2_PROP1_AND_STEP5=PASS exhaustive_z4_triples=816
  TEST3_SMALL_AND_TIGHTNESS=PASS
  ALL_CHECKS=PASS
  ```
  *(Minor note: `has_discrete_aw_le` in `verify.py:246` restricts to proper arcs on `Z_m`; for `K_4 - e` at `k = 2`, a full-circle arc leaves `K_3` with width `1`, impossible.)*
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/barat-hajnal-ejc1578-prob13-k2s-arcwidth/`.

## 5. Notes for Gate 2
- Check the residuals in `notes/novelty-scout-2.md` (11 unread `isitsolved` hits, Barát 2001 PhD thesis *Width-type graph parameters* cited as `[1]`, Hutchinson 2005).
- Also search equivalent formulations: circular-arc ply / point-depth / vortex-width / circular-arc representation edge-deletion bounds on `K_{2s}` (and note the worst-case vs. existential distinction in `TARGET.md`). Do NOT call `OpenAlex` during cooldown.
