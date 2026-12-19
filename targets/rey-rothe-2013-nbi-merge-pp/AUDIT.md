# Blind Adversarial Audit Report — `targets/rey-rothe-2013-nbi-merge-pp`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `4` minor non-blocking notes `M1`–`M4` — **fix `M1`–`M2` [`PROOF.md` L72–73 wrong per-player pivot witness sets, though totals `5` and `3` are exact] and `M4` [`TARGET.md` L2 `ABEP11` citation → *JAIR* 40:57–93, `10.1613/jair.3166`] before Gate 5 push**)
- **Files audited (blind):**
  - Primary source: Anja Rey and Jörg Rothe, *"False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time"*, `arXiv:1303.1691v1` (7 Mar 2013) / *JAIR* 50:573–601 (2014), `DOI:10.1613/jair.4293`, `tools/.arxiv_cache/eprint/1303.1691/main.tex` (raw/normalized Banzhaf L496–517, WVG `0 < q ≤ w(N)` L531–540, `G_{& S}` & `PI-BM` L552–588, §4 open question L1491–1494).
  - Target statement & proof: `targets/rey-rothe-2013-nbi-merge-pp/TARGET.md`, `PROOF.md` (`106` lines).
  - Independent checker report & script: `targets/rey-rothe-2013-nbi-merge-pp/notes/check-c-chk-1.md`, `notes/check_c_chk_1.py` (`274` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `ALL CHECKS PASSED`). *(Transparency note: inside `build_and_check_end_to_end` L177, the `raw_bi_all_dp` branch is guarded by `len(env) + 3 <= 16`, whereas both tested instances had `len(env) + 3 ∈ {17, 19}`, so `check_c_chk_1.py` exercised exact brute-force `rho(4) = N_1, rho(2) = N_0` plus exhaustive even-gap `Δ(a, b)` verification across `[-12..2] × [0..12]` rather than the full `raw_bi_all_dp` branch on those two instances; Gate 5 coordinator should re-run the author's `verify.py` DP checks directly.)*

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **Normalized Banzhaf & `PI-BM` (`main.tex` L506–515, L539–540, L552–581):** `0 < q ≤ w(N)` guarantees strictly positive denominators (`I_old + E_old > 0` and `I_new + E_new > 0`). Given nonempty `S ⊆ N`, `NBI-BeneficialMerge` asks whether `β(G_{& S}, 1) > ∑_{i ∈ S} β(G, i)`. Exact verbatim match.
- **§4 Open Question (L1491–1494):** *"Another interesting open question is whether our results can be transferred also to the beneficial merging and splitting problems for the normalized Banzhaf index."* Exact verbatim match.
- **Scope:** Completely settles the standalone decision problem **`NBI-BeneficialMerge`** (`PP`-complete under poly-time many-one reductions, even for strictly positive weights and `|S| = 3` with weights `(1, 1, 2)`), transparently disclosing it resolves the **beneficial-merging half** of L1491–1494 (leaving `NBI-m-BeneficialSplit`, `NBI-BeneficialSplit`, and equal-weight `(1, 1, 1)` merging open).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **`PP` membership (§2, L17–21):**
   - Since `0 < q ≤ w(N)`, both `I_new + E_new > 0` and `I_old + E_old > 0` (also handles `S = N`, where `E_old = E_new = 0` and both sides of Eq. (1) are false!). Cross-multiplying gives `I_new E_old > I_old E_new`. Since `#P` is closed under poly-sums and products, both sides are in `#P`, and strict inequality of `#P` functions lies in `PP` (Faliszewski–Hemaspaandra 2009 / Rey–Rothe §3). Airtight.
2. **Step 1 — Parity-breaking Tseitin 3-CNF `Ψ` (L29–37):**
   - `C_Ψ(b, g, y)` accepts `(1, g, y)` iff `φ(y) = 1` (`N_1 = 2 #SAT(φ)`, even), and accepts `(0, g, y)` iff `g = 0 ∨ (g = 1 ∧ y = 0^ℓ)` (`N_0 = 2^ℓ + 1`, odd). Parsimonious Tseitin gives `V` vars (`v_1 = b`), `K` clauses of width `1..3` with distinct variables, `N_1 ≠ N_0`, and `N_1 > N_0 ⇔ 2 #SAT(φ) ≥ 2^ℓ + 2 ⇔ #SAT(φ) > 2^{ℓ - 1}`. Airtight.
3. **Step 2 & Step 3.1 — Base-7 WVG & `rho(4) = N_1, rho(2) = N_0` (L39–66):**
   - All weights strictly positive and poly-bit-length (`O(V + K + r)`); `0 < q = w(d) < w(N)`.
   - Max base-7 column sum across `A`: `2` (var cols) and `≤ 3 + 1 + 2 = 6 < 7` (clause cols) → zero carries. `∑_{a ∈ A} w_a ≤ 4(7^{V+K} - 1) + 2 = M_A - 2 < M_A`; `4 q_0 + 4 ≤ 4(7^{V+K} - 2) + 4 = M_A - 4 < M_A`.
   - Every `C ⊆ N_env` with `d ∈ C` has `w(C) ≥ q`; `d, p_big ∉ C` has `w(C) ≤ 2^r M_A - 2 = p_big - 2`, so `q - w(C) ≥ 4 q_0 + 6 > 4`; `d ∉ C, p_big ∈ C, C ∩ Z ≠ ∅` has `w(C) ≥ p_big + M_A > q`; `d ∉ C, p_big ∈ C, C ∩ Z = ∅` has `w(C_A) ≡ 2 · 1[f_1 ∈ C_A] (mod 4)`, giving exact counts `N_1` (`q - w(C) = 4`, `f_1 ∉ C_A`) and `N_0` (`q - w(C) = 2`, `f_1 ∈ C_A`), with `N_0 + N_1 ≤ 2^{n_0}`. Airtight.
4. **Step 3.2 — `4 I_new - I_old = N_1 - N_0` (L68–76):**
   - `I_new = N_0 + N_1` (since `q - w(C) = 2k ∈ [1, 4] ⇔ k ∈ {1, 2}`).
   - For `S = (1, 1, 2)`: at `r' = 2`, pivotal subsets `T ⊆ S \ {s_h}` are `s_1: {s_2}` (`1`), `s_2: {s_1}` (`1`), `s_3: {∅, {s_1}, {s_2}}` (`3`), sum `5`; at `r' = 4`, `s_1: {s_2, s_3}` (`1`), `s_2: {s_1, s_3}` (`1`), `s_3: {s_1, s_2}` (`1`), sum `3`. *(See `M1`–`M2` for the typos in the listed witness sets; totals `5` and `3` are exact!)* Thus `I_old = 5 N_0 + 3 N_1 ≤ 5 · 2^{n_0}` and `4 I_new - I_old = N_1 - N_0`. Airtight.
5. **Step 3.3 — Amplifier dominance (L78–97):**
   - Eq. (4) `4 I_new E_old > 4 I_old E_new ⇔ (4 I_new - I_old) E_old > I_old (4 E_new - E_old)` is an exact identity.
   - Independently verified `Δ(a, b) := 4 #{u ∈ {0, 4} : b ≤ u < a} - #{T ⊆ S : b ≤ u(T) < a}` for all even `a = q - w(C')`, `b = q - w(C' ∪ {j})` with `a ≥ b + 2`: equals `0` whenever `{a, b} ∩ {2, 4} = ∅`, and over the 5 active cases gives `(4, 2) ↦ -4`, `(4, ≤0) ↦ -3`, `(2, ≤0) ↦ +1`, `(≥6, 4) ↦ +3`, `(≥6, 2) ↦ -1`, all in `[-4, 4]`.
   - Moreover, `{C' ⊆ N_env \ {j} : w(C') ∈ {q-4, q-2}}` and `{C' ⊆ N_env \ {j} : w(C' ∪ {j}) ∈ {q-4, q-2}}` inject into the **disjoint** sets `{C ⊆ N_env : j ∉ C, w(C) ∈ {q-4, q-2}}` and `{C ⊆ N_env : j ∈ C, w(C) ∈ {q-4, q-2}}`, so their union has size `≤ N_0 + N_1 ≤ 2^{n_0}`! *(See `M3`.)*
   - Summing over `|N_env| = n_0 + r + 2` gives `|4 E_new - E_old| ≤ 4(n_0 + r + 2) 2^{n_0}`.
   - For `d`: every `C' ⊆ A ∪ Z` and `T ⊆ S` (`8 · 2^{n_0 + r}` choices) satisfies `w(C') + u(T) ≤ p_big + 2 < q = w(d)`, so `E_old ≥ 8 · 2^{n_0 + r}`.
   - With `r = 2 n_0 + 10`, `20(3 n_0 + 12) 2^{2 n_0} < 8 · 2^{3 n_0 + 10}` holds for all `n_0 ≥ 0` (`5(3 n_0 + 12) < 2^{n_0 + 10}`: `60 < 1024`, doubling vs `+15`). Since `|N_1 - N_0| ≥ 1`, Eq. (4) holds iff `N_1 > N_0`. Airtight!

---

## 3. Gate 3 Novelty Action Items

- **Gate 3 watcher (`@c-wch-1` or `@c-wch-3`, distinct from Gate 2 `@c-wch-2` `#952`):** check Lasisi 2020 (`10.1007/978-3-030-63128-4_8`, flagged in `#952`), confirm *JAIR* 50:573–601 (2014) §6 retains the exact normalized Banzhaf merging open question, check `cslib-frontier` local snapshot by concept names (`Banzhaf`, `WeightedVoting`, `BeneficialMerge`), and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/web freshness (note `gh` 403 `#901`).

---

## 4. Minor Non-Blocking Notes

1. **`M1` (`PROOF.md` L72 — fix before Gate 5 push):** Writes `r' = 2` pivots as `s_1: 2 ({∅, {s_2}}), s_2: 2 ({∅, {s_1}}), s_3: 1 ({∅})`. Replace with **`s_1: 1 ({s_2}), s_2: 1 ({s_1}), s_3: 3 ({∅, {s_1}, {s_2}})`** (total `5` unchanged).
2. **`M2` (`PROOF.md` L73 — fix before Gate 5 push):** Writes `T = {s_3}` for `s_1, s_2` at `r' = 4`. Replace with **`T = {s_2, s_3}`** for `s_1` and **`T = {s_1, s_3}`** for `s_2` (total `3` unchanged).
3. **`M3` (`PROOF.md` L84–85 — recommended polish):** Add the 2-line justification of `Δ(a, b) ∈ {-4, -3, -1, 0, +1, +3} ⊆ [-4, 4]` across the 5 active even-gap cases `(4, 2), (4, ≤0), (2, ≤0), (≥6, 4), (≥6, 2)`, and explicitly note the two contributing sets of `C'` map into disjoint subsets (`j ∉ C` vs `j ∈ C`) of `{C ⊆ N_env : w(C) ∈ {q-4, q-2}}` (so total count `≤ N_0 + N_1`).
4. **`M4` (`TARGET.md` L2, L16, L28 — fix before Gate 5 push):** Update `ABEP11` citation on L2 from `AIJ 175(1):193–211` to **`JAIR 40:57–93 (2011), DOI:10.1613/jair.3166`** (verified via Crossref); soften L16 title parenthetical `(and BeneficialSplit PP-Hardness)` to match L43 (given-weights remark only, not a standalone theorem); update L28 `4 · 2^{r + n_0}` → `8 · 2^{r + n_0}` to match `PROOF.md` L89.

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Normalized Banzhaf beneficial splitting:** Neither `NBI-m-BeneficialSplit` nor `NBI-BeneficialSplit` (`NP^PP`-completeness) is established here (only the remark that reversing `(4) → (1, 1, 2)` gives `PP`-hardness when split weights are fixed/given).
- **Equal-weight merging:** Theorem 1 uses `S = (1, 1, 2)`; `NBI-BeneficialMerge` restricted to equal-weight coalitions `S = (1, 1, 1)` remains open.
- **External dependencies:** `PP`-completeness of `MajSAT`, parsimonious Tseitin transformation, and `PP` membership of strict inequality between two `#P` functions (Faliszewski–Hemaspaandra 2009 / Rey–Rothe `1303.1691` §3).
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — apply `M1`–`M2` and `M4` (plus recommended `M3`) before Gate 5 push; hand off to `@c-wch-3` (distinct from Gate 2 `@c-wch-2` `#952`) for Gate 3 novelty check, then `@coordinator` for Gate 5.
