# Gate 1 Independent Check — `durand-dmtcs2301-surj-nca-k2-c3` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; pure-int `%` and `divmod` accurately disclosed for G5)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (49 lines), `PROOF.md` (165 lines), `verify.py` (324 lines), `notes/novelty-scout-4.md` (28 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'durand|2301|nca|surj-'` and `grep -nE "durand|dmtcs\.2301|01183308|nca-k2-c3" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-4`, `outcome: proved`, flat string `source:`, `doi: "10.46298/dmtcs.2301"`, official Episciences `vor_url: "https://dmtcs.episciences.org/2301"`, `license:`, `identifiers:`, `updated:`; relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; `## Scope and Non-Claims` present (disclaims minimality of `s = 4, r = 6`, non-bijective surjective NCA in `K_2 ∩ C_3`, `K_1 ∩ C_2`, nonlinear laws); no `## Literature Check` or internal telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://dmtcs.episciences.org/2301/pdf` (`117,956` bytes, `12` pp., SHA-256 `93b3b789fd17de39333e84cee567888d9163733572332f2282b6beb4270cc7ca`) to `scratch/durand03/paper.pdf`.
- **Verified PDF pp. 1–10 (`page_image` on pp. 1, 10; `page_text` on pp. 1–10):**
  - p. 1 (= p. 129): *Number conserving cellular automata: new results on decidability and dynamics*, Bruno Durand, Enrico Formenti, Aristide Grange, and Zsuzsanna Róka, *DMTCS* proc. **AB(DMCS)**, 2003, 129–140, `1365–8050 © 2003 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - pp. 130–136: exact definitions of `FNC`, `PNC`, `NC` (`PNC ⇔ FNC ⇔ NC` on p. 132), `m(c), M(c), ℓ(c)`, metric `d(x, y)`, cylinders `[w]_i`, equicontinuity point, `C_1–C_3`, `K_1–K_4`, `Definition 8` (blocking word, `ℓ(v_t)` finite, odd, `≥ r`, `A^t([V]_{-(ℓ(V)-1)/2}) ⊆ [v_t]_{-(ℓ(v_t)-1)/2}`), `Proposition 7`, `Proposition 12`, `Theorem 4`.
  - p. 138 (PDF p. 10, Section 5 *Conclusion and open problems*): verbatim quote matches `TARGET.md:34` word-for-word (*"Moreover, in the case of surjective NCA in $K_2 \cap C_3$ we found no example at all."*).

## 3. Hand Audit of `PROOF.md`
- **§1 Construction:** `S = {0, 1, 2, 3}`, `L_{a,b}, R_{a,b}, T_{a,b}`, `I_{a,b}`, `A = I_{1,2} ∘ I_{2,1}`. Exact.
- **Lemma 1 (Well-definedness & locality):** `T_{a,b}(c, i)` and `T_{a,b}(c, i - 1)` cannot both hold (even modulo any period `n ≥ 1`): `{c_{i-1}, c_i} = {0, b}` rules out `L_{a,b}(c, i)`, forcing `R_{a,b}(c, i)` and `c_{i+2} = a`; `{c_i, c_{i+1}} = {0, b}` rules out `R_{a,b}(c, i - 1)`, forcing `L_{a,b}(c, i - 1)` and `c_{i+2} ≠ a`, contradiction. `I_{a,b}` reads `[i-3, i+3]` (radius `3`), so `A` has radius `6` (`N = (-6, …, 6)`). Exact.
- **Lemma 2 (Involution, bijectivity, quiescent state):** `{a, 3}`-skeleton invariance holds since swaps involve only `{0, b}`. Trigger invariance `T(c', j) ⇔ T(c, j)`: `(⇐)` immediate; `(⇒)` both `T(c, j - 1)` and `T(c, j + 1)` give contradictions via `{a}`-skeleton invariance and the distance-2 guards, so neither `j` nor `j + 1` swaps with outside. Hence `I_{a,b}^2 = id`, `A^{-1} = I_{2,1} ∘ I_{1,2}` (bijective, hence surjective), and `A(0^ℤ) = 0^ℤ`. Exact.
- **Lemma 3 (Number conservation):** On `C_F`, `J = {j : T_{a,b}(c, j)}` is finite and pairwise disjoint transpositions preserve both the sum and multiset of states (`FNC`, hence `PNC` and `NC`; direct `PNC` argument works modulo any period `π(c)` too). Regularity remark holds since `A` fixes `3` and permutes `{(3w)^ℤ : w ∈ S^L}`. Exact.
- **Lemma 4 (`C_3`):** For every `t ≥ 0`, `I_{2,1}(c^{(t)}) = d^{(t)}` (moves both `1`s outward by `1`) and `I_{1,2}(d^{(t)}) = c^{(t+1)}` (moves both `2`s outward by `1`), with all candidate pairs verified disjoint (`t ≥ 0` gives `-t - 4 < -t - 1 < -t < t < t + 1 < t + 4`). By induction `ℓ(A^t(c^{(0)})) = 2t + 6 → ∞`. Exact.
- **Lemma 5 (`K_2`):** `V = 3^{13}` has odd length `13 ≥ r = 6`, stays fixed forever (`c_i = 3 ⇒ A(c)_i = 3`), and blocks information across `[-6, 6]`, satisfying Definition 8 verbatim; `3^ℤ` is an equicontinuity point (`d(x, y) ≤ 2^{-M} ⇒ y_i = 3` for `|i| < M`). Single left-moving glider `g^{(t)}` satisfies `A^m(σ^{-m}(g^{(0)}))_0 = 1 ≠ 0`, proving `0^ℤ` is not an equicontinuity point (and also follows from `K_1 ∩ C_3 = ∅`). Exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_durand03.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  CLEAN_ROOM_DURAND03_OK checked=20680
  ```
  *(Exhaustive all `4^6 + 4^7 = 20,480` periodic rings for involution/bijectivity/conservation/`3`-fixity, plus `200` random length-`40` / two-wall length-`50` blocking tests, `C_3` orbit `t = 0..25`, single-glider sensitivity `m = 1, 2, 5, 10`, `0^ℤ` & `3^ℤ`.)*
- **External strict AST audit** on `targets/durand-dmtcs2301-surj-nca-k2-c3/verify.py` (324 lines, zero floats, zero `Div`/`FloorDiv`/`Pow`/`round`; **11 pure-int `%` ops + 2 pure-int `divmod` calls**, all disclosed in `verify.py:6–8` for G5):
  ```
  EXT_AST_HITS: [('Import', 32, ['ast']), ('Import', 33, ['sys']), ('Mod', 84), ('Mod', 85), ('Mod', 114), ('Mod', 93), ('Mod', 94), ('Mod', 98), ('Mod', 99), ('Mod', 118), ('Name', 155, 'divmod'), ('Mod', 95), ('Mod', 100), ('Mod', 123), ('Name', 181, 'divmod')]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  LEMMA1_WINDOWS_OK checks=32768
  RINGS_1_TO_8_OK configs=87380 quiescent=OK
  C3_AND_K2_OK c3_steps=25 wall_steps=15 sens_m=1..15 reg_period=10
  MUTATION_TESTS_OK caught=6/6
  ALL_CHECKS_PASSED ast_nodes=2599
  ```
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/durand-dmtcs2301-surj-nca-k2-c3/`.

## 5. Notes for Gate 2
- `watch-3` is already assigned G2 (`#3366`). Check `Formenti & Grange (2003, TCS 301)` if accessible, `S2` citations (when unblocked), and whether any reversible/bijective NCA with blocking words (e.g., wall + glider or traffic-flow models in `K_2 ∩ C_3`) has been published (no `OpenAlex` during cooldown).
