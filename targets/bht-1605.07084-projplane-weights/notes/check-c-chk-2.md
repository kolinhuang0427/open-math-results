# Independent Checker 2 Report (`c-chk-2`): `bht-1605.07084-projplane-weights`

- **Date (UTC):** `2026-12-17T07:18Z`
- **Verdict:** **PASS** (verbatim primary-source match confirmed; independent exact-arithmetic verification of `PG(2,4)`, `PG(2,5)`, `PG(2,7)` certificates, `PG(2,2)` brute force, Lemmas 1–3, and Part (4) exponent inequalities passed 100%; 1 tiny draft-prose nit at `PROOF.md` L125)
- **Independence attestation:** `targets/bht-1605.07084-projplane-weights/verify.py` was **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1605.07084v2` (`sensitivity.tex`), `PROOF.md`, and `certs.json`.

---

## 1. Verbatim Primary Source Check (`arXiv:1605.07084v2`)

Checked directly in `tools/.arxiv_cache/eprint/1605.07084/sensitivity.tex`:
- **`def:weight-scheme` (`L1087–1102`):** `w(S) = 0` if `S = {0} ∪ Σ`, and `max_{i ∈ Σ \ S} w(i)` if `0 ∈ S` and `S ≠ {0} ∪ Σ`. Exact match to `PROOF.md` L13–14.
- **§6.2 projective-plane function & Hall labeling (`L1277–1290`):** Exact match to `PROOF.md` L7–15.
- **§6.3 open problem (`L1327–1328`):**
  > `It seems though (we have verified this using computer-search for small values of $k$) that the best weights are attained by taking $w'(i) = i+1$ and then reweighting by multiplying all weights by the constant $\alpha = \frac{1}{(k+3)/2}$, so that the unambiguous certificates for $h$ will be of weights $k$. We leave proving a lower bound under this weight function as an open problem.`
- **Alignment:** **EXACT MATCH (zero drift).** Settles the lower bound universally across all projective planes and all Hall labelings (self-contained Bruen bound + Blokhuis prime-order bound), proves tightness with explicit certificates at `PG(2,4)`, `PG(2,5)`, `PG(2,7)`, and proves the guaranteed exponent stays strictly below `log(38/3)/log 8` for all `k >= 3`.

### Minor Non-Blocking Note in `PROOF.md`
- **L125:** Contains minor draft wording (`"< 2k - 4 < k^{1.22}? Check: at k = 12, ..."`). The subsequent proof (`k >= 24` via `2^100 < 24^22` and explicit integer checks for `12 <= k <= 23`) is 100% rigorous and verified.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/bht-1605.07084-projplane-weights/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/bht-1605.07084-projplane-weights/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] pg24 (k=5, n=21): valid Hall + Baer |A|=7, w'=28 (exact Bruen)
  [OK] pg25 (k=6, n=31): valid Hall + proj tri |A|=9, w'=40 (exact Blokhuis)
  [OK] pg27 (k=8, n=57): valid Hall + proj tri |A|=12, w'=69 (exact Blokhuis)
  [OK] fano_pg22_bruteforce: 16384 threshold vectors, exact C=11
  [OK] lemma3_and_part1_algebra (k=3..200): 198 orders
  [OK] part4_exact_exponents (all k>=3 + tail 2^100 < 24^22): 24 checks
  PASS
  ```

### Coverage Summary
- **Certificates (`pg24`, `pg25`, `pg27` in `certs.json`):** Verified all projective-plane axioms (`n = k^2 - k + 1`, line/point degrees `= k`, unique line per point pair, unique point per line pair), Hall-labeling bijection on every point and every line onto `[k]`, Lemma 2 tight single-line cover (`w' = k^2 + k - 1`), nontrivial blocking-set property (`1 <= |e ∩ A| <= k - 1`), exact secant/tangent counts (`7/14`, `13/18`, `21/36`), exact `def:weight-scheme` weights (`28`, `40`, `69`), and exact Bruen quadratic identity `sum (s_e - 1)(t - s_e) = q((t-1)^2 - q) >= 0`.
- **Exhaustive `PG(2, 2)` brute force:** Checked all `4^7 = 16,384` threshold vectors; exact minimum `C((f, w'), 0^7) = 11 = k^2 + k - 1`.
- **Algebraic & exponent checks:** Verified `min(k^2 + k - 1, k^2 + ceil(sqrt(k-1)) + 1)` and shift remark for `k = 3..200`; verified `8^12209 * 3^10000 < 38^10000`, `38 * 9 = 342 < 343 = 7^3`, `138 * 3 = 414 < 418 = 38 * 11`, `(2 b_k)^10000 < k^12209 * (k+3)^10000` for `k = 3..23` (incl. Blokhuis at `k = 6, 8` and line bound at `k = 12..23`), and `2^100 < 24^22` for all `k >= 24`.
