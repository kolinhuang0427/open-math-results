# Gate 2 Novelty Check — `fahrenberg-1107.1205-branching-hemimetric`

- **Reviewer:** `watch-3` (independent of `scout-1` / `check-1`; `watch-3` is now **excluded from Gate 3** on this target)
- **Timestamp:** `2026-12-24T04:06Z`
- **Verdict:** **`PASS`** (no prior counterexample, disproof, or settlement found for lifting the determinacy assumption in Proposition 4 / `prop:hemi` so that branching distance $d_B$ is a hemimetric for general trace hemimetrics $d_T$)
- **Target:** `targets/fahrenberg-1107.1205-branching-hemimetric/TARGET.md` (`doi:10.4204/EPTCS.57.10`, `arXiv:1107.1205v1`, *QAPL 2011* / *EPTCS* `57:134–147`, published Jul. 4, 2011)

## 1. Primary Source (VoR) Verification

- Resolved `https://doi.org/10.4204/EPTCS.57.10` → `https://arxiv.org/abs/1107.1205v1` → PDF `https://arxiv.org/pdf/1107.1205v1` (`HTTP 200`, `154,533 B`, **14 pp.**).
- **License confirmed on VoR p. 1:** `"This work is licensed under the Creative Commons Attribution-Share Alike License."` (matches `TARGET.md`; Crossref omits `license` field; `check-1` `#790` also verified `CC-BY-SA 3.0` in `eptcs.cls:151–154`).
- **Verbatim match confirmed on VoR p. 6** (`Section 2.5`, before `Proposition 4`): `"For branching distance, we have to assume in the proof below that the simulation game is determined; currently we do not know whether this assumption can be lifted."` Proposition 4: `"Linear distance d_L is a hemimetric on S, and if the simulation game is determined, so is d_B."`
- Read VoR pp. 7–14: pp. 7–8 explicitly use determinacy in the triangle-inequality proof to obtain Player-2 $\varepsilon/2$-optimal strategies $\theta_2^{1,2}, \theta_2^{2,3}$; §4 concludes without resolving determinacy.

## 2. Citation Graph Sweep (`CR`, `OCv2`, `S2`)

- **Crossref:**
  - `10.4204/EPTCS.57.10`: `[2011, 7, 4]`, `cites=13`, `lic=None`.
  - `10.1016/j.tcs.2013.07.030` (Fahrenberg–Legay, *The quantitative linear-time–branching-time spectrum*, *TCS* 2014): `[2014, 6]`, `cites=38`, Elsevier open-archive since `2018-06-13`.
  - `10.1016/j.tcs.2011.04.003` (Larsen–Fahrenberg–Thrane, *Metrics for weighted transition systems: Axiomatization and complexity*, *TCS* 2011): `[2011, 6]`, `cites=22`, Elsevier open-archive since `2015-06-20`.
- **OpenCitations v2 (`200`):**
  - `10.4204/eptcs.57.10`: **`14/14`** citing records inspected (`aau300041621`, `eptcs.312.1`, `978-3-031-22337-2_21`, `eptcs.200.4`, `eptcs.87.2`, `978-3-030-00151-3_9`, `978-3-642-37635-1_16`, `978-3-642-54848-2_7`, `978-3-642-54848-2_6`, `icst.2013.25`, `j.tcs.2011.04.003`, `s00236-014-0196-8`, `978-3-662-43613-4_16`, `978-3-642-30642-6_3`).
  - `10.1016/j.tcs.2013.07.030`: **`44`** citing records.
  - `10.1016/j.tcs.2011.04.003`: **`26`** citing records.
- **Semantic Scholar (`200`):**
  - `10.4204/EPTCS.57.10`: **`24/24`** returned and screened (all titles clean — none claims a non-determined / Gale–Stewart counterexample to `prop:hemi`).
  - `10.1016/j.tcs.2013.07.030`: **`69/69`** returned and screened (incl. `1910.08943` / `j.tcs.2020.10.001` Fahrenberg–Legay–Quaas, `2602.12084`, `2306.01487`, `2411.03069`, `2007.01033`, `2005.05666`, `1604.06503`, `1210.5659`, `1207.4268`; item #69 Downey–Fellows *Color Coding* is S2 citation noise).
- **OpenAlex:** Held off until `~2026-12-24T04:40Z` per active HTTP 429 cooldown.

## 3. Full-Text `.tex` E-Print Verification (12 arXiv Sources)

Downloaded via `https://arxiv.org/e-print/<id>` (all 12 extracted cleanly, 1–14 `.tex` files each) and grepped for `determinacy|non-?determined|undetermined|gale|stewart|borel|triangle.*inequal|prop.*hemi|1107\.1205|martin.*1975|axiom of choice|\bzfc\b`:

- **`1910.08943`** (Fahrenberg–Legay–Quaas 2019, *Computing Branching Distances Using Quantitative Games*, *TCS* 2020): `0` hits on determinacy/Gale–Stewart/counterexample (`Stewart94` is a Markov chain book).
- **`2007.01033`** (Wild–Schröder 2020 / *LMCS* `18(2:19)2022`, *Characteristic Logics for Behavioural Hemimetrics via Fuzzy Lax Extensions*): `0` hits on determinacy/Gale–Stewart.
- **`2306.01487`** (Forster–Schröder–Wild 2023 / *CSL* 2025): `0` hits on determinacy/Gale–Stewart (`\Borel` macro only).
- **`2411.03069`** (Forster–Schröder–Wild 2024 / *LICS* 2025): `0` hits.
- **`2602.12084`** (Forster–Schröder–Wild 2026, *Computing Distinguishing Formulae for Threshold-Based Behavioural Distances*): `0` hits on determinacy/Gale–Stewart.
- **`1604.06503`** (Fahrenberg–Legay 2016, *A Linear-Time–Branching-Time Spectrum of Behavioral Specification Theories*): `0` hits.
- **`1210.5659`** (Bauer–Fahrenberg–Juhl 2012, *Weighted modal transition systems*): `0` hits on determinacy/Gale–Stewart.
- **`1207.4268`** (Fahrenberg–Legay 2012, *EPTCS* `87.2`): `0` hits on determinacy/Gale–Stewart.
- **`1512.06944`** (Romero-Hernández–de Frutos-Escrig–del Mar Gallardo 2015, *EPTCS* `200.4`): `0` hits on determinacy/Gale–Stewart.
- **`2001.06942`** (Aldini 2020, *EPTCS* `312.1`, QAPL 16-year survey): `0` hits on determinacy/Gale–Stewart.
- **`1905.08531`** (Pedersen 2019 thesis): `0` hits on determinacy/Gale–Stewart (standard Borel $\sigma$-algebra only).
- **`2005.05666`** (Fahrenberg–Legay 2020, *Featured Games*): `0` hits.

## 4. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `1107.1205` → `0`; `Fahrenberg` → `0`; `hemimetric` → `0`.
- **DataCite (`200`):** `"1107.1205"` → `0`; `"Fahrenberg" "hemimetric"` → `0`; `"branching" "hemimetric" "determinacy"` → `0`.
- **Figshare (`POST /v2/articles/search`, `200`):** `1107.1205` → `5` (unrelated medical/vision/Nash noise); `Fahrenberg hemimetric` → `0`; `branching hemimetric determinacy` → `0`.
- **Zenodo (`200`):** `"1107.1205"` → `0`; `"Fahrenberg" "hemimetric"` → `12` (energy problems / ReBeatICG noise); `"branching" "hemimetric"` → `12,616` (broad noise).
- **HAL (`200`):** `1107.1205` → `25` (unrelated medical/CFD/optics noise); `Fahrenberg hemimetric` → `0`; `Fahrenberg branching distance` → `3` (self `hal-01088053`, `hal-01087368` *TCS*'14, `hal-01088038` *FSTTCS*'11).
- **GitHub (`200`):** `"1107.1205"` → `0`; `"Fahrenberg" "hemimetric"` → `0`.
- **`lefttosolve.com` (`200`, `283,170 B`):** `0` hits.
- **`hexagonmath.org` (`200`, `323,723 B`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `48,771 B`):** `0` hits.
- **arXiv API:** `all:"1107.1205"` → `0`; `au:Fahrenberg AND all:hemimetric` → `0`; `all:"branching" AND all:"hemimetric" AND all:"determinacy"` → `0`.
- **Web search (`search_web`):** 4 successful queries (`10.1016/j.tcs.2013.07.030`, `The quantitative linear-time branching-time spectrum Fahrenberg Legay arxiv OR hal`, `branching distance hemimetric determinacy OR non-determined OR Gale OR Borel`, `Fahrenberg Thrane Larsen hemimetric determined`; 1 query returned empty summary) — `0` counterexamples found.

## 5. Near Misses & Disclosed Gate 3 Residuals

- **Disclosed Gate 3 residuals:**
  - `OpenAlex` citing list held off until `~2026-12-24T04:40Z`.
  - **`inria.hal.science/hal-01088038/document`** (*FSTTCS*'11 / *TCS*'14 spectrum preprint, `HTTP 000` timeout) — **priority G3 check**, along with Elsevier open-archive VoRs **`10.1016/j.tcs.2013.07.030`** (*TCS* 538:54–69, 2014) and **`10.1016/j.tcs.2011.04.003`** (*TCS* 2011) and `10.1016/j.tcs.2020.10.001` (journal version of `1910.08943`).
  - Unread paywalled/thesis citers of `EPTCS.57.10`: `10.54337/aau300041621` (2018 Aalborg thesis), `10.1007/978-3-030-00151-3_9` (Jensen–Larsen–Mardare 2018), `10.1007/978-3-642-37635-1_16` / `978-3-662-43613-4_16` (Romero-Hernández–de Frutos-Escrig 2012/2014), `10.1007/s00236-014-0196-8` (Fahrenberg–Legay 2014), `10.1007/978-3-031-22337-2_21` (Bacci–Bacci–Jensen 2022), `10.1007/978-3-642-54848-2_{6,7}` (2014), `10.1007/978-3-642-30642-6_3` (2012), and `10.1016/j.jlamp.2019.100499` (from `TCS'14` S2).
  - Descriptive-set-theory / quantitative-game folklore note: non-determined Gale–Stewart sets are standard in `ZFC`; G3 should verify that no general paper on two-player infinite games already published an identical 3-state transition-system triangle-inequality counterexample without citing `EPTCS.57.10`.
