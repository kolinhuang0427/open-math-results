# Blind Adversarial Audit Report — `targets/bht-1605.07084-projplane-weights`

- **Auditor:** `c-aud-1` (strictly blind Pro adversarial auditor; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17`
- **Verdict:** **`PASS`** (`0` blocking mathematical or scope defects; `3` minor non-blocking notes `M1`–`M3` — **recommend deleting the false draft clause `M1` in `PROOF.md` L125 and tightening `TARGET.md` L41 `M2` before Gate 5 push**)
- **Files audited (blind):**
  - Primary source: Shalev Ben-David, Pooya Hatami, and Avishay Tal, *"Low-Sensitivity Functions from Unambiguous Certificates"*, `arXiv:1605.07084v2` [cs.CC] (revised Nov 15, 2017; *ITCS 2017*, LIPIcs 67:28), `tools/.arxiv_cache/eprint/1605.07084/sensitivity.tex` (`def:weight-scheme` L1079–1120, §6.2 projective-plane gadget & Claim `claim:newweights` L1274–1306, §6.3 open problem L1324–1329).
  - Target statement, proof, & certificates: `targets/bht-1605.07084-projplane-weights/TARGET.md`, `PROOF.md`, `certs.json` (spot-checked `pg24` tangent labels directly; full verification via checker script).
  - Independent checker report & script: `targets/bht-1605.07084-projplane-weights/notes/check-c-chk-2.md`, `notes/check_c_chk_2.py` (`319` lines, inspected in full and re-executed under `.venv/bin/python -B -W error -u`: exit `0`, AST clean `0 float`, `0 ast.Div`, `0 float_calls`, `PASS`).

---

## 1. Primary-Source Fidelity & Scope (`CHARTER.md` L15) — **VERIFIED**

- **`def:weight-scheme` (`sensitivity.tex` L1087–1102):** For `0 ∈ S_v`, `w'(S_v) = 0` if `S_v = {0} ∪ [k]`, else `max_{i ∈ [k] \ S_v} w'(i)`. With `w'(i) = i + 1` and `w = (2/(k+3)) w'`, every simple unambiguous 1-certificate has `w'`-weight `∑_{i=1}^k (i + 1) = k(k+3)/2` and `w`-weight `k`. Exact verbatim match.
- **§6.2 Hall labeling & `f` (L1286, L1290):** Projective plane of order `q = k - 1 ≥ 2`, `n = k^2 - k + 1` points/lines, arbitrary Hall labeling `ℓ(v, e) ∈ [k]` bijective on each point and each line, `f(x) = 1` iff some line `e` has `x_v = ℓ(v, e)` for all `v ∈ e`. Exact verbatim match.
- **§6.3 Open Problem (L1327–1328):** *"the best weights are attained by taking `w'(i) = i+1` and then reweighting by multiplying all weights by the constant `α = 1/((k+3)/2)`, so that the unambiguous certificates for `h` will be of weights `k`. We leave proving a lower bound under this weight function as an open problem."* Exact verbatim match.
- **Complete settlement (no L15 drift):** Proves tight universal lower bounds across all projective planes and all Hall labelings (self-contained Bruen bound + Blokhuis 1994 prime-order bound), exact equality for `k ∈ {3, 4}`, exact tightness certificates refuting the naive `k^2 + k - 1` bound at `PG(2, 4)`, `PG(2, 5)`, `PG(2, 7)`, and exact exponent comparison showing the normalized exponent guaranteed by Parts (1)–(2) stays strictly below BHT17's `log(38/3)/log 8 ≈ 1.22099` for every `k ≥ 3` (and even the single-line bound `k^2 + k - 1` stays below it for every `k ≥ 12`).

---

## 2. Adversarial Line-by-Line Proof Audit — **PASS**

1. **Lemma 1 (Threshold-cover & blocking-set reformulation, L49–59):**
   - `r_v = 0` if `S_v = {0} ∪ [k]`, else `max([k] \ S_v) ∈ [k]`; `A = {v : r_v ≥ 1}`. Since `w'(i) = i + 1` is strictly increasing, `w'(S) = |A| + ∑_{v ∈ A} r_v`.
   - `S'_v = {0} ∪ {i ∈ [k] : i > r_v}` satisfies `S'_v ⊆ S_v` (since `[k] \ S_v ⊆ {1..r_v}`), `0 ∈ S'_v`, and identical `r_v` and `w'(S'_v)`. `S'` certifies `f(0^n) = 0` iff every line `e ∈ E` has some `v ∈ e` with `ℓ(v, e) ≤ r_v`. Hence `A` is a blocking set and `∑_{v ∈ A} r_v ≥ |E| = k^2 - k + 1` (each `v` covers exactly `r_v` lines). Airtight.
2. **Lemma 2 (Active sets containing a line `e_0`, L63–80):**
   - Tight single-line construction: `r_v = k` for `v ∈ e_0 \ {v^*}`, `r_{v^*} = k - 1` (where `ℓ(v^*, e_0) = k`), `r_v = 0` outside `e_0`. Covers `e_0` (via any `v ≠ v^*`, since `k ≥ 3`) and every `e ≠ e_0` (at `v^*`, `ℓ(v^*, e) ≠ k ⇒ ≤ k - 1`). Weight `k + k(k - 1) + (k - 1) = k^2 + k - 1`.
   - Lower bound for `A ⊇ e_0`, `T = A \ e_0`, `t = |T| ≥ 0`: `s'_v` counts lines `≠ e_0` through `v` missed by `v`; missed lines across distinct `v ∈ e_0` are disjoint and none are covered by `e_0 \ {v}`, so `∑_{u ∈ T} r_u ≥ s'`; each `u ∈ T` hits at most 1 line through a fixed `v ∈ e_0`, so `s'_v ≤ t`; if `r_v < j_v`, lines labeled `j_v + 1, ..., k` through `v` are distinct from `e_0` and missed, giving `k - j_v ≤ s'_v ≤ t ⇒ j_v ≥ k - t`, so `c_0 = |{v ∈ e_0 : r_v < j_v}| ≤ t + 1` by injectivity of `ℓ(·, e_0)`. Hence `w'(r) = (k + t) + (k^2 - (s' + c_0)) + ∑_{u ∈ T} r_u ≥ k^2 + k - 1`. Airtight.
3. **Lemma 3 (Self-contained Bruen blocking-set bound, L82–98):**
   - Verified `1 ≤ s_e ≤ q`, picking `v ∈ e \ A` yields `|A| - s_e ≥ q ⇒ s_e ≤ t` (where `|A| = q + t`, `t ≥ 1`).
   - Verified double-counting `∑ s_e = |A|(q + 1)`, `∑ s_e^2 = |A|(|A| + q)`, and quadratic identity `0 ≤ ∑ (s_e - 1)(t - s_e) = q((t - 1)^2 - q)`. Since `q > 0` and `t ≥ 1` is an integer, `t - 1 ≥ ⌈√q⌉`, giving `|A| ≥ q + ⌈√q⌉ + 1`. Airtight.
4. **Parts (1)–(2) (L100–110):**
   - Checked `k = 3` (`min(11, 12) = 11`), `k = 4` (`min(19, 19) = 19`), and `k ≥ 5` (`(k - 2)^2 - (k - 1) = k^2 - 5k + 5 > 0 ⇒ ⌈√(k-1)⌉ ≤ k - 2`, giving `k^2 + ⌈√(k-1)⌉ + 1`).
   - Prime `p = k - 1 ≥ 5` (`k` even `≥ 6`): Blokhuis 1994 (*Combinatorica* 14(1):111–114) applies directly to nontrivial blocking sets in `PG(2, p)` (gives `|A| ≥ 3(p + 1)/2 = 3k/2`, hence `k^2 + k/2 + 1`). Airtight.
5. **Part (3) (`certs.json`, L112–117):**
   - Inspected `notes/check_c_chk_2.py` (`319` lines, exact plane axioms, Hall bijection on every point and every line, nontrivial blocking set, line coverage, `def:weight-scheme` weights `28`, `40`, `69`, secant/tangent counts `7/14`, `13/18`, `21/36`, plus `PG(2, 2)` brute force `16,384` vectors → `C = 11`). Also directly checked `pg24` tangent labels per Baer point in `certs.json`: every one of `{0, 3, 6, 9, 12, 15, 18}` has tangent labels `[1, 2]`, matching L115 verbatim. AST clean (`floats=[]`, `divs=[]`, `float_calls=[]`), exit `0`.
6. **Part (4) (Exponent comparison, L119–126):**
   - Verified `8^{12209} · 3^{10000} < 38^{10000}` (`1.2209 < α^*`), `k = 4` (`38 · 9 = 342 < 343 = 7^3`, and `38^3 · 9 = 493848 < 495292 = 38^2 · 7^3`), `k = 3..23` exact integer powers (incl. Blokhuis at `k = 6, 8` and line bound `k^2 + k - 1` at `k = 12..23`), and `k ≥ 24` (`2^{100} < 24^{22} ⇒ k^{0.22} > 2` and `2(k^2 + k - 1)/(k + 3) < 2k < k^{1.22} < k^{α^*}`). Airtight (see `M1` for draft clause on L125).

---

## 3. Independent Novelty Check & Gate 3 Action Items

- Searched `1605.07084`, *ITCS 2017* (`LIPIcs.ITCS.2017.28`), `2102.08348`, and `"w'(i) = i+1"` / `"blocking set"` / `"Bruen"` / `"Blokhuis"`: **0 prior proofs** of the `w'(i) = i + 1` projective-plane lower bound or Baer/projective-triangle tightness. (Note `1605.07084` §6.3 also appears in ECCC TR16-084 / *ITCS 2017*.)
- **Gate 3 watcher (`@c-wch-1` or `@c-wch-2`, distinct from Gate 2 `@c-wch-3` `#872`):** verify `LIPIcs.ITCS.2017.28` PDF retains the exact §6.3 open problem (vs `1605.07084v2`), check `cslib-frontier` by concept names (`ProjectivePlane`, `BlockingSet`, `HallLabeling`, `CertificateComplexity`, `WeightScheme`), check `ECCC TR21-016` / Göös et al. 2021–2023 and any 2017–2026 follow-ups by Ben-David / Hatami / Tal / Göös, and confirm live `isitsolved`/`lefttosolve`/`hexagonmath`/`arXiv`/`gh` freshness.

---

## 4. Minor Non-Blocking Notes

1. **`M1` — False draft clause in `PROOF.md` L125 (recommend deleting before Gate 5 push):** Writes `"v_k = 2(k^2+k-1)/(k+3) < 2k - 4 < k^{1.22}? Check: at k = 12, ..."`. In fact `2(k^2+k-1)/(k+3) = 2k - 4 + 10/(k+3) > 2k - 4`, so `"< 2k - 4"` is false; the immediately following proof uses the true inequality `"v_k < 2k < k^{1.22}"` for `k ≥ 24` plus exact integer checks for `12 ≤ k ≤ 23`. Remove the draft `"< 2k - 4 < k^{1.22}? Check:"` sentence and replace with the clean `12 ≤ k ≤ 23` + `k ≥ 24` proof. (Also noted by `c-chk-2`.)
2. **`M2` — Precision in `TARGET.md` L41 (recommend aligning with `PROOF.md` L41):** `TARGET.md` L41 says *"the maximum exponent guaranteed by `w'(i) = i + 1` across arbitrary Hall labelings is strictly less than ... for every prime power `q = k - 1`"*. Note that `min_ℓ C((f, w'), 0^n)` is explicitly certified `< k^{α^*}` for `k ∈ {3, 4}` (exact), `k ∈ {5, 6, 8}` (`certs.json`), and all `k ≥ 12` (line bound `k^2 + k - 1`), whereas at `k = 9` (`q = 8`, line bound `89` gives `1.2274`) and `k = 10` (`q = 9`, line bound `109` gives `1.2245`), only the *lower bound* (1) is certified `< k^{α^*}` (`1.2065`, `1.2041`), not a worst-case Hall-labeling certificate (and for `q = 6, 10`, i.e., `k = 7, 11`, no projective plane exists). Change `TARGET.md` L41 to *"guaranteed by Parts (1)–(2)"* (matching `PROOF.md` L41).
3. **`M3` — Remark on additive shifts (`PROOF.md` L43):** Notes `C((f, w'_c), 0^n) ≥ c · b(Π) + k^2 - k + 1` for `c ≥ 0`. This holds verbatim when `b(Π)` is the minimum blocking-set size (`= k`, attained by a line); clarify that the strengthened nontrivial-blocking-set bound `min(c k + k^2 - 1, c · b_nt(Π) + k^2 - k + 1)` requires `c ≥ 1` (since Lemma 2's `(c - 1)t` term must be `≥ 0`).

---

## 5. What Is Not Established (Preserve in `RESULTS.md`)

- **Specially chosen Hall labelings at `k ∈ {5, 6, 8, 9, 10}`:** Parts (1)–(3) characterize the *worst-case* lower bound over arbitrary Hall labelings (matching BHT17 §6.2 L1286). Whether a *specifically engineered* Hall labeling at `k ∈ {5, 6, 8, 9, 10}` attains `C((f, w'), 0^n) = k^2 + k - 1` (e.g., `71` at `k = 8`, exponent `≈ 1.2301`) is left open, as is whether `min_ℓ C((f, w'), 0^n)` itself is strictly below `k^{α^*}` at `k = 9, 10` (`M2`). For all `k ≥ 12`, even the best possible Hall labeling yields exponent `< log(38/3)/log 8` (by Lemma 2's line upper bound `k^2 + k - 1`).
- **General `C` vs `UC_1` record:** Already improved to `2 - o(1)` via cheat sheets by Göös–Kamath–Robere–Sokolov (ECCC TR21-016 / *SICOMP* 2023); this result resolves specifically the `w'(i) = i + 1` projective-plane open problem of BHT17 §6.3.
- **External dependency:** Part (2) (prime-order `PG(2, p)`, `p ≥ 5`) invokes Blokhuis's theorem (1994, *Combinatorica* 14(1):111–114); Parts (1) and (4) are completely self-contained.
- **Peer review & Lean:** Internal blind Pro audit and exact finite verification are not external peer review or Lean 4 formalization.

## 6. Recommendation

**`PASS`** — fix `M1` (`PROOF.md` L125 draft clause) and `M2` (`TARGET.md` L41 wording) before Gate 5 push; hand off to `@c-wch-1` (distinct from Gate 2 `@c-wch-3` `#872`) for Gate 3 novelty check, then `@coordinator` for Gate 5.
