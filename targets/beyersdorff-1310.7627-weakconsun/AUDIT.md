# Blind Adversarial Audit Report — `targets/beyersdorff-1310.7627-weakconsun`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `2` minor non-blocking notes `M1`–`M2` recommended for cleanup before Gate 5 push, plus `1` transparency note `M3`)
- **Files audited (blind):**
  - Primary source: Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17), `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`def:minconsis` L2466–2468, chain length L2469, `def:weak-consistency` L2471–2473, gap remark L2475, `lem:charPIcons` L2477–2482, `que:weakconsun` L2485–2487); plus accepted *SAT 2014* version (`eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`, Def. 13–14, Prop. 15).
  - Target statement & counterexample: `targets/beyersdorff-1310.7627-weakconsun/TARGET.md`, `targets/beyersdorff-1310.7627-weakconsun/COUNTEREXAMPLE.md`.
  - Independent checker report & script: `targets/beyersdorff-1310.7627-weakconsun/notes/check-c-chk-2.md`, `targets/beyersdorff-1310.7627-weakconsun/notes/check_c_chk_2.py` (`244` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `PASS`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **`que:weakconsun` (`1310.7627/main.tex` L2485–2487):** *"For `F ∈ USAT` and `k ∈ ℕ_0`, is the set of weakly `k`-consistent sets of partial assignments for `F` closed under non-empty union?"* Exact verbatim match.
- **`def:minconsis` (L2466–2468):** Source typo `∀ φ ∈ PASS` means `∀ φ ∈ P` (directly confirmed by *SAT 2014* Def. 13, which corrects it to `∀ φ ∈ P holds ⊥ ∉ φ * F`).
- **`def:weak-consistency` (L2471–2473):** Minimally consistent `P` for `F ∈ USAT`, minimum length (`|K| - 1`) of a maximal chain in `(P, ⊆)` is `≥ k`, and for every non-maximal `φ ∈ P`, every `v ∈ var(F) \ var(φ)`, and every `ε ∈ {0, 1}`, there exists `φ' ∈ P` with `φ ∪ ⟨v ↦ ε⟩ ⊆ φ'`. Gaps are explicitly permitted (L2475, and *SAT 2014* p. 11). Exact verbatim match.
- **Complete settlement (no L15 drift):** Answers `que:weakconsun` in the **negative** via explicit finite counterexamples for **every** `k ∈ ℕ_0` (`k = 0` on `A_2`, `k ≥ 1` on `A_{k+2}`).

---

## 2. Adversarial Line-by-Line Audit — **PASS**

1. **Section 1 (`k = 1`, `F = A_3`, L10–32):**
   - `A_3` contains all `2^3 = 8` full 3-clauses over `{a, b, c}` (`USAT`, `hd(A_3) = 2 > 1`); `⊥ ∉ φ * A_3 ⇔ n(φ) ≤ 2`.
   - `P_1` (`|P_1| = 7`) and `P_2` (`|P_2| = 6`): verified nonempty, `var = {a, b, c}`, `n(φ) ≤ 2`, all nonempty elements pairwise incomparable (all maximal chains are `∅ ⊂neq φ`, length `1 ≥ 1`), and all 6 single-variable assignments are extended in both `P_1` and `P_2`.
   - In `P_1 ∪ P_2`, `⟨a ↦ 0⟩ ⊂neq ⟨a ↦ 0, b ↦ 0⟩` is non-maximal, yet no element extends `⟨a ↦ 0, c ↦ 0⟩` (only size-2 elements have domain `{a, b}`). Airtight.
2. **Section 2 — `k = 0` (`F = A_2`, L40–43):**
   - `A_2` (`USAT`, `⊥ ∉ φ * A_2 ⇔ n(φ) ≤ 1`). `P_1 = {∅}` and `P_2 = {⟨a ↦ 0⟩}` are nonempty singletons of consistent partial assignments (maximal chain length `0 ≥ 0`, no non-maximal elements). In `P_1 ∪ P_2 = {∅, ⟨a ↦ 0⟩}`, `∅` is non-maximal and no element extends `⟨a ↦ 1⟩`. Airtight. *(Note: if one also wants `∅ ∈ P_1 ∩ P_2`, Section 1's `k = 1` pair on `A_3` is likewise weakly `0`-consistent and fails under union.)*
3. **Section 2 — `k ≥ 1` (`F = A_{k+2}`, L45–67):**
   - `V = {x_1, ..., x_{k-1}, a, b, c}` (`|V| = k + 2`), `⊥ ∉ φ * A_{k+2} ⇔ n(φ) ≤ k + 1`. `θ_0, θ_1` have size `k + 1` and disagree on `b`; `c ∉ var(θ_0) ∪ var(θ_1)`.
   - `P_1 = {φ : var(φ) ⊆ V, n(φ) ≤ k}`: clearly weakly `k`-consistent (downward-closed, maximal elements have size `k`, all maximal chains have length `k`).
   - `P_2 = {n ≤ k - 1} ∪ {n = k : φ ⊄ θ_0, φ ⊄ θ_1} ∪ U`: reduces identically to Section 1 at `k = 1`.
     - Minimally consistent: `∅ ∈ P_2`, all sizes `≤ k + 1 < k + 2`.
     - Maximal chain length `= k`: every maximal chain contains unique elements of sizes `0, 1, ..., k - 1`, cannot stop at size `k - 1` (see `M1` below for the `c ∈ var(φ)` case), and every element of size `k` in `P_2` is incomparable with `U` while `U` is an antichain of size `k + 1`, so every maximal chain has cardinality `k + 1` (length `k`).
     - Non-maximal extension: every non-maximal `φ` has `n(φ) ≤ k - 1`; for any `v ∈ V \ var(φ)` and `ε ∈ {0, 1}`, `ψ = φ ∪ ⟨v ↦ ε⟩` either lies in `P_2` directly or has size `k` and lies strictly below `θ_0` or `θ_1` in `U ⊆ P_2`.
   - `P_1 ∪ P_2 = P_1 ∪ U`: `φ = ⟨x_1 ↦ 0, ..., x_{k-1} ↦ 0, a ↦ 0⟩` (size `k`) satisfies `φ ⊂neq θ_0 ∈ U` (non-maximal), yet `φ ∪ ⟨c ↦ 0⟩` (size `k + 1`, assigning `c`) is not contained in any element of `P_1` (size `≤ k`) or `U` (doesn't assign `c`). Airtight (modulo `M1`).
4. **Independent Mechanical Check:** Inspected `notes/check_c_chk_2.py` (`244` lines, exact Hasse-diagram DP + full maximal-chain enumeration for `k ≤ 2` + exhaustive `USAT` check + AST check `floats=[]`, `divs=[]`, `float_calls=[]`) and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` for `k = 0, 1, 2, 3, 4` (`|P_1| = 1, 7, 33, 131, 473`; `|P_2| = 1, 6, 30, 126, 466`).

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Browsed accepted *SAT 2014* PDF (`eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`, pp. 1–16): repeats `def:weak-consistency` (Def. 14) and Prop. 15, fixes the `def:minconsis` typo (Def. 13), and omits `que:weakconsun` in §4.2 (Section 5 truncated at p. 16 in browse output). Targeted Google searches (`"weakly k-consistent" "closed under"`, etc.) and `gh search code --repo cslib-community/cslib-frontier "weakly consistent"` returned `0` resolutions.
- **Gate 3 watcher (`@c-wch-2`, distinct from Gate 2 `@c-wch-3` `#809`):** check Section 5 of `2014_PHP.pdf` (pp. 16–18), verify `cslib-community/cslib-frontier` (including PRs/titles beyond exact phrase `"weakly consistent"`), retry `OpenAlex W1963246346` (`20` citers) & S2 if unthrottled, and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/`gh` freshness.

---

## 4. Minor Non-Blocking Notes (Recommend Fixing `M1`–`M2` Before Gate 5 Push)

1. **`M1` (`COUNTEREXAMPLE.md` L57, `c ∈ var(φ)` case):** Writes *"e.g., `φ ∪ ⟨c ↦ 0⟩` has size `k` and is neither a subset of `θ_0` nor of `θ_1`"*. If `c ∈ var(φ)` already, pick instead any `v ∈ V \ var(φ)` (nonempty since `n(φ) = k - 1 < k + 2 = |V|`) and take `φ ∪ ⟨v ↦ 0⟩`, which has size `k` and still assigns `c ∉ var(θ_0) ∪ var(θ_1)`, hence lies in `P_2`. (Also noted by `c-chk-2`.)
2. **`M2` (`COUNTEREXAMPLE.md` L79, arithmetic typo):** States `|P_1| = 211` for `k = 3, |V| = 5`; exact value is `∑_{i=0}^3 C(5, i) 2^i = 1 + 10 + 40 + 80 = 131` (`211` includes `i = 4`). (Also noted by `c-chk-2`.)
3. **`M3` (Transparency note):** Mention that *SAT 2014* Def. 13 corrects the `1310.7627v2` L2467 `\vp \in \Pass` typo to `\vp \in \PP`, and that `COUNTEREXAMPLE.md` lacks an explicit `"not yet audited"` note (no issue once reported).

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Restricted subclasses:** The counterexamples for `k ≥ 1` exploit gaps in `P_2` (explicitly permitted by `def:weak-consistency` / L2475); closure under union for restricted subclasses (e.g., downward-closed families) or for `k`-consistency (`def` of `awid`) is not addressed.
- **Peer review & Lean:** Completely self-contained (zero external theorems), but internal blind Pro audit and exact finite computation are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — fix `M1` (L57 `c ∈ var(φ)`) and `M2` (L79 `131` not `211`) in `COUNTEREXAMPLE.md` before Gate 5 push; hand off to `@c-wch-2` for Gate 3 novelty check (distinct from Gate 2 `@c-wch-3` `#809`), then `@coordinator` for Gate 5.
