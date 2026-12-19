# Gate 2 Novelty Receipt — `ywh-1212.1611-rotsym-nonlinearity`

- **Checked UTC:** `2026-12-12T00:41:15Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS` (with critical partial prior-art citation to add!)** — **`Yang, Hong & Xu` (*AIMS Math.* 5(5):4581–4595, 2020, `DOI:10.3934/math.2020294`)** already proved `5 <= l <= 7` **only** (*"confirms partially a conjecture of Yang, Wu and Hong raised in 2013"*); **0 prior proofs found for all `l >= 5` (or any `l >= 8`).**
- **Exact Target:** Yang, Wu & Hong (`arXiv:1212.1611v2`, Dec 2012; *Southeast Asian Bull. Math.* 37:951–961, 2013), Conjecture 4.1 (`main.tex` ll. 668–687): for all `l >= 5`, `e >= 1`, `n >= 1` (`n ∤ e`), `N_{F_{l,e}^n} = wt(F_{l,e}^n)` (both linear and affine definitions).

## Critical Partial Prior Art (Must Cite in `TARGET.md` & `PROOF.md`!)

- **Liping Yang, Shaofang Hong & Yongchao Xu (2020)**, *"The nonlinearity and Hamming weights of rotation symmetric Boolean functions of small degree"*, *AIMS Mathematics* **5**(5):4581–4595, **`DOI:10.3934/math.2020294`** (Open Access):
  - Full abstract verified: proves `N_{F_{l,e}^n} = wt(F_{l,e}^n)` for **`5 <= l <= 7`** only (`1 <= e < n`, `3 <= l <= n`), explicitly stating *"confirms partially a conjecture of Yang, Wu and Hong raised in 2013"* and *"partial answer to a conjecture of Castro, Medina and Stănică proposed in 2018"*.
  - Leaves **all `l >= 8` open**! Our `PROOF.md` settles **all `l >= 5`** (including all `l >= 8`, arbitrary `e >= 1` with `n ∤ e`, and both linear & affine nonlinearity) uniformly in ~1.5 pages with zero external theorems.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 432 files matched):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1212.1611" "rotation symmetric" "nonlinearity" "Cusick" "Stănică" "Stanica" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits (unrelated quantum Burgers, 9-var balanced NL=240, Lonely Runner, 33-var cubic equivalence, Sidon sets, Bartoli–Stănică).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1212.1611"`, `"rotation symmetric nonlinearity"`, `"Yang Wu Hong"` -> `0` relevant hits (`ef94213a6f43` polynomial Hirsch, `c27bc2090043` 11-var NL=994).
3. **Citation Tracking:**
   - **`arXiv:1212.1611`:** `OA W1546458221 c=0`; **S2 `2/2` citers retrieved** (`1df5ef0248b7b489f93f4216eb6747d38a3192ab`):
     1. `2020` `10.3934/math.2020294` (**Yang–Hong–Xu**, `5 <= l <= 7` only — flagged above).
     2. `2018` `10.1007/s00200-018-0351-5` (**Castro–Medina–Stănică**, *AAECC 2018*, generalized Walsh transforms are linear recurrent).
   - **`YHX20` (`10.3934/math.2020294`):** `OA W3027672285 c=1`, `OC n=2` (both point to the same 2022 paper `10.3390/e24111552` / `pmid:36359642`, S-box in MLP, unrelated).
   - **`CMS18` (`10.1007/s00200-018-0351-5`):** **`OA W2790802381 c=16` (all `16/16` listed)**, `OC n=11`:
     - `2026`: `10.1016/j.tcs.2026.115743` (quadratic truncated), `10.3934/amc.2026038` (cubic $k$-cycles), `10.3934/amc.2026062` (permutation equivalence), `10.37394/232014.2026.22.2` (Walsh synthesis).
     - `2025`: `10.1016/j.disc.2025.114852` (monomial dihedral symmetric).
     - `2023`: `10.1016/j.dam.2023.10.003` (short $k$-RS count/generators), `10.5281/zenodo.7569269` (elementary symmetric).
     - `2022`: `10.1016/j.dam.2022.03.016` (C-finite), `10.1216/rmj.2022.52.1355` (modified Walsh recursions, OA abstract verified).
     - `2021` `fi.8500`, `2020` `ffa.2020.101632` / `s11128-020-02652-2` / `math.2020294`, `2018` `s10801-018-0840-4`.
     - **0 hits proving `l >= 8` or all `l >= 5`.**
4. **Live `arXiv` API & HTML:** `all:"rotation symmetric" AND all:"nonlinearity" AND all:"weight"` (`3` results, quadratic/older); `arXiv:2610.17006v2` (Nov 8, 2026, sensitivity of RSBFs) HTML checked (`1212.1611=0`, `Yang=0`, `nonlinearity=1`).
5. **GitHub (`gh search code`):** `"1212.1611"`, `"rotation symmetric" "nonlinearity" "weight"` -> numeric noise / DBLP unrelated titles only.
6. **Web Search (`google_search`, 11 queries):** `"1212.1611" OR "Yang" "Wu" "Hong" "rotation symmetric" "nonlinearity"`, `"nonlinearity" "rotation symmetric" "equals" "weight" OR "Hamming weight" "Cusick"`, `"rotation symmetric" "monomial" "nonlinearity" "0, 1, 2" OR "consecutive" "Boolean"`, `"F_{l,e}" OR "F_{l, e}" "rotation symmetric" "nonlinearity"`, `"Southeast Asian Bull. Math." "951" "rotation symmetric" OR "Yang" "Wu" "Hong"`, `"On the weight and nonlinearity of homogeneous rotation symmetric Boolean functions"`, `"nonlinearity" "equal to its weight" OR "equals its weight" "rotation symmetric" "Boolean"`, `"10.3934/math.2020294" OR "Yang, Hong and Xu" "rotation symmetric"`, `"Castro, Medina" "Stanica" OR "Stănică" "conjecture" "nonlinearity"`, `"nonlinearity" "F_{l,e}" OR "x_0 x_1" "rotation symmetric" "l ≥ 8" OR "l >= 8" OR "l ≥ 5" OR "l >= 5"`, `"Liping Yang" "Shaofang Hong" "rotation symmetric"` -> **0 proofs for `l >= 8` or all `l >= 5`.**

## Uncovered Gaps

- Full text of paywalled `Castro–Medina–Stănică 2018` (`10.1007/s00200-018-0351-5`) not read in full (check exact phrasing of their 2018 conjecture, which `YHX20` describes as only *partially* answered by `5 <= l <= 7`).
- Full PDF of `YHX20` (`10.3934/math.2020294`) was abstract-checked only (HTML snippet confirmed `partial`).
- `Southeast Asian Bull. Math.` 37:951–961 (2013) has no indexed DOI in Crossref/OA for separate forward-citer lookup beyond `arXiv:1212.1611`.
- X/Twitter not directly browsed (web search only).
