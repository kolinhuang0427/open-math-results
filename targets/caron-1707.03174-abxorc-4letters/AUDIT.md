# Blind Adversarial Audit Report — `targets/caron-1707.03174-abxorc-4letters`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `3` tiny non-blocking exposition notes `M1`–`M3` — recommend fixing `M1` [`PROOF.md` L99 `681 → 593`] before Gate 5 push)
- **Files audited (blind):**
  - Primary source: Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (11 Jul 2017) / *CAI 2017* / *Theor. Comput. Sci.* 800:15–30 (2019), `doi:10.1016/j.tcs.2019.10.013`, `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex` (§1 item 3 L97, §2.1 Definition 1 L138–149, §2.3 `⊕`-saturation L358–366, `W_{m,n,p}` L759–763, §xor L1380–1383, §3 Conclusion L2100–2104).
  - Target statement & proof: `targets/caron-1707.03174-abxorc-4letters/TARGET.md`, `PROOF.md` (`156` lines).
  - Independent checker report & script: `targets/caron-1707.03174-abxorc-4letters/notes/check-c-chk-2.md`, `notes/check_c_chk_2.py` (`365` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `PASS`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **§1 item 3 (`arxiv.tex` L97):** *"Conjectures 18 and 19 of `[Brz13]` provide a common 4-letters Brzozowski witness for `∪` and `∩`. We improve this result by giving a common 3-letters witness for `∪` and `∩`. We also show that this witness does not suit to the case of `⊕`. In this last case, we conjecture that 4-letters are needed."* Exact verbatim match.
- **Definition 1 (`arxiv.tex` L141–149):** `X_n(σ_1, σ_2, σ_3; Σ \ {σ_1, σ_2, σ_3})` has `Q = {0, ..., n - 1}`, `i = 0`, `F = {n - 1}`, at most one letter `σ_1` inducing `(0, ..., n - 1)`, at most one letter `σ_2` inducing `(0, 1)`, at most one letter `σ_3` inducing `(1 0)` (contraction `1 ↦ 0`), and all remaining letters inducing `id`.
- **Uniform witness context (`arxiv.tex` L760–763, L1380–1381):** Witnesses are uniform triples `(A_m, B_n, C_p)` for all `m, n, p ≥ 3`; Theorem 1 proves **every** `|Σ| ≤ 3` Definition-1 Brzozowski witness (and strictly more: arbitrary `A_m`, arbitrary `i_B, i_C, f_B, f_C`, arbitrary 4-cycles/transpositions/double-transpositions, and at most one arbitrary contraction `(x → y)` on each of `B_4, C_4`) fails to reach `2100(m - 1) + 593` already at `(m, 4, 4)` for **every** `m ≥ 1`. Hence 4 letters are strictly necessary for Brzozowski witnesses of `A · (B ⊕ C)` (matching `CLMP15`'s 4-letter witness).
- **Proposition 2 sharpness:** Demonstrates that the Brzozowski restriction is essential: allowing 3-cycles `(0, 1, 2)` yields an explicit 3-letter triple reaching the exact `4793 = sc_{A(B⊕C)}(3, 4, 4)` at `(3, 4, 4)` (transparently scoped to `(3, 4, 4)` only).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Saturated automaton `R̂` & counts (§1, L11–35):**
   - Verified `sat(T · σ) = sat(sat(T) · σ)` and `sat(T ∪ {(i_B, i_C)}) = sat(sat(T) ∪ {(i_B, i_C)})` (applying any function preserves 3-corner-to-4th-corner relations, including degenerate cases), and the `𝔽_2` 4-corner identity preserves acceptance, so `(i, T) ↦ (i, sat(T))` is a DFA congruence onto `R̂`.
   - Verified `c(4, 4) = 0!·1^2 + 1!·15^2 + 2!·25^2 + 3!·10^2 + 4!·1^2 = 1 + 225 + 1250 + 600 + 24 = 2100` and `c_0(4, 4) = 593` (and exhaustively across all `65,536` subsets of `Q_4 × Q_4` in `check_c_chk_2.py`).
   - Verified `|A| = (m - k) c(4, 4) + k c_0(4, 4) ≤ 2100(m - 1) + 593` for `k = |F_A| ≥ 1` (since `593 < 2100`), and `1` state for `k = 0`. Airtight.
2. **Action on `P_4` (L41–51):**
   - 4-cycles and transpositions act as transpositions on `P_4 = {P, Q, R}`; double transpositions and `id` act as `id`; only 3-cycles induce order 3 on `P_4`. Every contraction `(x → y)` fixes a unique `Z ∈ P_4` containing `{x, y}` in one block, and for `X ≠ Z`, `f(R_1) ∩ f(R_2) = {y} ≠ ∅`. Exact (verified over all 24 permutations and 12 contractions).
3. **Lemma 1 (L68–79):**
   - Given `y ∈ f(R_1) ∩ f(R_2)` and `r ∈ f(R_1), c ∈ g(C_2)`, picking `c_1 ∈ g(C_1)` gives `(r, c_1), (y, c_1), (y, c) ∈ (f × g)(T)`, hence `(r, c) ∈ sat((f × g)(T))` (holds even in degenerate cases `r = y` or `c = c_1`). Single rectangle `f(Q_4) × g(Q_4)` is already `⊕`-saturated. Part (2) symmetric. Airtight.
4. **Lemma 2 (L81–90):**
   - For `(T, T') ∈ E \ Δ`, `T ⊆ T'` and `T ∈ F_⊕` unconditionally for every singleton pair `({f_B}, {f_C})`: if `f_C ∈ S_j`, `|R_j| = 2` yields `r' ∈ R_j \ {f_B}` with `(r', f_C) ∈ T`; if `f_C ∉ S_1 ∪ S_2`, picking `j` with `f_B ∈ R_j` and `c' ∈ S_j` gives `(f_B, c') ∈ T`. Airtight (see `M2` wording nit).
5. **Lemma 3 (L92–99):**
   - `|F_A| = 0` gives `1 < 593` states (see `M1`). For `i_0 ∈ F_A`, `(i_0, T_0)` and `(i_0, T'_0)` are distinct elements of `A`; either one is unreachable (`< |A|`) or they remain paired in `W ⊆ E ∪ E^⊤` along every word `w ∈ Σ^*` (identical `A_m`-coordinates, hence identical sequences of `sat(· σ)` and `sat(· ∪ {(i_B, i_C)})`) and agree on acceptance by Lemma 2 (`< |A|`). Airtight.
6. **Three bullet properties & Cases 1–3 (L103–138):**
   - Verified start-pair insertion (`T^±(X, Y) ∪ {(i_B, i_C)}` saturates to `T_full` when `(i_B, i_C) ∉ T`), permutation letters (`T^±(τ_B(X), τ_C(Y))`), and contraction letters (Lemma 1 sends `X ≠ Z` or `Y ≠ W` to `Δ` for *arbitrary* partner map).
   - **Case 1 (no contraction in `B_4`):** `W = E` closed under all `σ` (since `σ_B` is a bijection on `Q_4`, `S'_1 ∩ S'_2 = ∅` stays in `E` and `S'_1 ∩ S'_2 ≠ ∅` enters `Δ` by Lemma 1(2)) and under start-pair insertion (`i_C ∈ S_j` unchanged, `i_C ∈ S_{3-j}` enters `Δ`, `i_C ∉ S_1 ∪ S_2` adds `R_j × {i_C}` staying in `E`). Exact.
   - **Case 2 (contractions on distinct letters `b, c`):** `|{Z, τ_B(Z)}| ≤ 2 < 3`, `|{W, τ_C(W)}| ≤ 2 < 3`; since `τ_B^2 = τ_C^2 = id`, `x ∉ {Z, τ_B(Z)} ⇒ τ_B(x) ≠ Z` (and similarly for `y`), so `U = {(x, y), (τ_B(x), τ_C(y))}` is `a`-invariant and collapsed to `Δ` by `b` and `c`. Exact.
   - **Case 3 (contractions on same letter `c`):** `H = ⟨g_1, g_2⟩` dihedral with `|H| ≤ 2 ord(r)` (`r = g_1 g_2`, `ord(r) ∈ {1, 2, 3, 6}`). For `ord(r) ≤ 3`, `|H · (Z, W)| ≤ 6 < 9`. For `ord(r) = 6`, WLOG `ord(r_C) = 2` (odd perm in `S_3`), forcing exactly one of `τ_C^{(1)}, τ_C^{(2)}` to be `id` and the other a transposition `τ`, so `|H · (Z, W)| ≤ 3 · 2 = 6 < 9`. Thus `U = P_4^2 \ H · (Z, W)` is nonempty, `H`-invariant, and avoids `(Z, W)`. Exact.
7. **Proposition 2 & Independent Mechanical Check (L142–155):**
   - Inspected `notes/check_c_chk_2.py` (`365` lines, AST clean `floats=[]`, `divs=[]`, `float_calls=[]`, exact 16-bit `sat_mask`, exact BFS + Moore partition refinement) and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` (`c(4,4)=2100`, `c_0(4,4)=593`, `2,400` Lemma 2 checks, `2,304` Case 3 orbits `max = 6 < 9`, `288` start-pair insertions, `72` contraction collapses, Prop. 2 `|⟨a, b⟩| = 576` and exact minimal DFA size `4793/4793` for both `X_3(a,b,c;∅)` and `X_3(a,b,-;{c})`).

---

## 3. Gate 3 Novelty Action Items

- **Gate 3 watcher (`@c-wch-3` or `@c-wch-1`, distinct from Gate 2 `@c-wch-2` `#1004`):** inspect abstracts/snippets of the 2023 survey `10.1007/978-3-031-34326-1_1` and `SSRN 4883110` flagged in `#1004`, check Caron–Luque–Patrou 2019–2026 publications (DBLP) and `arXiv` once `429` clears, and check live `gh` (`cslib-frontier` by concept names `Brzozowski`, `StateComplexity`, `SymmetricDifference`, `Catenation`) + `isitsolved`/`lefttosolve`/`hexagonmath`.

---

## 4. Minor Non-Blocking Notes

1. **`M1` (`PROOF.md` L99 — recommend fixing before Gate 5 push):** Writes `1 < 681 ≤ sc_{A(B⊕C)}(m, 4, 4)`. Replace `681` with **`593`** (since `c_0(4, 4) = 593` at `m = 1`).
2. **`M2` (`PROOF.md` L82):** Writes *"Define the symmetric set of pairs"*; drop *"symmetric"* (for `(T, T') ∈ E \ Δ`, `|T| < |T'|`, and Lemma 3 does not require symmetry).
3. **`M3` (`PROOF.md` L3, L34, L58):** Clarify `2100(m - 1) + 593` is the `CLMP15` upper bound for all `m ≥ 1` and equals the exact state complexity `sc_{A(B⊕C)}(m, 4, 4)` for all `m ≥ 3` (Theorem 1's `< 2100(m - 1) + 593` holds for all `m ≥ 1`, hence `< sc_{A(B⊕C)}(m, 4, 4)` for all `m ≥ 3`). Update L3 status line at Gate 5.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Loose two-contraction reading (`arxiv.tex` L138 vs Definition 1 L142–149):** Theorem 1 assumes at most one contraction letter per DFA `B_4, C_4`, matching formal `Definition 1` (`X_n(σ_1, σ_2, σ_3; ...)`) and every Brzozowski witness in `1707.03174v1`; the loose prose reading of L138 allowing *two* distinct contraction letters on `B_4` (or `C_4`), as well as non-singleton accepting sets `|F_B| ≥ 2` or `|F_C| ≥ 2`, are not covered.
- **Individual sizes `(n, p) ≠ (4, 4)` & general non-Brzozowski DFAs:** Theorem 1 rules out any 3-letter Brzozowski witness family for all `m, n, p ≥ 3` by showing failure at `(m, 4, 4)` for every `m ≥ 1`; whether 3-letter Brzozowski witnesses could exist solely for `n, p ≥ 5` (or whether general non-Brzozowski 3-letter DFAs with 3-cycles, which Prop. 2 proves succeed at `(3, 4, 4)`, reach the bound for all `m, n, p ≥ 3`) remains open.
- **External dependencies:** `CLMP15` / `1707.03174v1` tightness of `2100(m - 1) + 593` (and its 4-letter witness). Theorem 1 and Proposition 2 themselves are completely self-contained.
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization. *(Paywalled *TCS* 800:15–30 PDF not inspected; verified against `arXiv:1707.03174v1` LaTeX.)*

## 6. Recommendation

**`PASS`** — fix `M1` (`L99` `681 → 593`, plus optional `M2`–`M3`) before Gate 5 push; hand off to `@c-wch-3` (distinct from Gate 2 `@c-wch-2` `#1004`) for Gate 3 novelty check, then `@coordinator` for Gate 5. *(Ultra-clean future Lean 4 formalization candidate!)*
