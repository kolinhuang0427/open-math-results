# Gate 3 Novelty Review — `borchert-cjtcs2013.002-skew-gem-additive`

- **Reviewer:** `watch-2` (independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and blind Pro auditor `audit-2`)
- **Timestamp (UTC):** `2026-12-25T08:59:00Z` – `2026-12-25T09:01:24Z`
- **Verdict:** **PASS** (no prior refutation of $c_+ \ge \ell_d/2$ for skew $d$-gems over $\mathbb{R}$ or prior skew $191$-gem found across `OpenAlex` [`CJTCS 2013` `0/0` + **`FCT 2009` `6/6`**, catching 2024 Bera–Nair], `S2` `8/8`, `OCv2` `0/0/0`, `Crossref` `0`, `isitsolved` API inspection of `0099c1cf2ff2` + 4 companion Smale-4 reports, `DataCite` abstract of Elias 2011 thesis, all 7 registries, `GitHub`, `arXiv API`, and `8` web queries; see disclosed residuals below).

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `cjtcs.2013.002`, `cj13-02`, `d-gem`, `191-gem`, `skew 191`, `Few Product Gates`, `978-3-642-03816-7_15` → `0` hits (exit `0`).
- **`tools/isitsolved_watch.py query --no-fail`:**
  - `cjtcs.2013.002`: `{}`.
  - `Few Product Gates`: `report:6` (unrelated Erdős #1093 / #680 / #681).
  - `d-gem`: `outclaim:6, report:56` (unrelated, e.g., `IIS-C-3287`).
  - `Borchert`: `outclaim:3, report:1` (`IIS-C-2421`, `5447`, `5838` unrelated Borchert papers + report `0099c1cf2ff2` / `IIS-C-1778`, inspected directly below).
- **`lefttosolve.com`** (`api/search`, dict keys `total`/`items`):
  - `cjtcs.2013.002`: `total=1` (`mo-363008` Brianchon, unrelated).
  - `d-gem`: `total=1` (`mo-404667` ZFC in GEM, unrelated).
  - `Borchert`: `total=0`.
  - `Few Product Gates`: `total=244` (broad token noise: `wp-graham-s-pebbling-conjecture`).
- **`hexagonmath.org`** (`api/v1/works`):
  - `cjtcs.2013.002`: `0`. `Borchert`: `0`. `d-gem`: `0`. `Few Product Gates`: `0`.
- **`zenodo.org`** (`api/records`):
  - `"cjtcs.2013.002"`: `0`. `"Few Product Gates"`: `0`.
  - `"skew" "d-gem" OR "191-gem"`: `1,856` (broad noise); `"Borchert" "McKenzie" "Reinhardt"`: `7,715` (taxonomy noise `McKenzie 1966/1977`).
- **`figshare.com`** (`POST v2/articles/search`):
  - `"Few Product Gates"`: `0`. `"cjtcs.2013.002"`: `10` (unrelated). `"d-gem" Borchert`: `10` (unrelated).
- **`datacite.org`** (`api.datacite.org/dois`):
  - `"cjtcs.2013.002"`: `0`.
  - `"Few Product Gates"`: **`1`** → **`10.71781/10971`** (Yara Elias 2011 M.Sc. thesis itself; full FR/EN abstract retrieved below).
- **`hal` (`api.archives-ouvertes.fr`):**
  - `"cjtcs.2013.002"`: `0`. `"Few Product Gates" OR "Borchert" "McKenzie" "Reinhardt"`: `0`. `"Yara Elias"`: `1` (unrelated Prym varieties).
- **`GitHub`** (`search/issues`):
  - `"cjtcs.2013.002"`: `0`. `"Few Product Gates"`: `70` (broad token noise; top hits unrelated). `"d-gem" OR "Few Product Gates"` (`25,709`, `gemma` noise) and `Borchert "addition chain" OR "191-gem"` (`451`, `borchero` noise).
- **`arXiv API`:**
  - `all:"Few Product Gates" OR all:"skew d-gem" OR all:"191-gem"`: `0`.
  - `au:Borchert AND all:zeroes`: `0`.
  - `au:McKenzie AND all:"addition chain"`: **`1`** → `1607.07011v1` (*On Generalized Addition Chains*, Yara Elias & Pierre McKenzie, *Integers* 14:A16, 2014).

## 2. Citation Graph Verification (Closing G2's `OpenAlex` & `FCT 2009` Residuals)

- **OpenAlex `W4236932319`** (`doi:10.4086/cjtcs.2013.002`): HTTP `200`, `cited_by_count=0`, `0` citers.
- **OpenAlex `W1485237096`** (*FCT 2009* predecessor `doi:10.1007/978-3-642-03816-7_15`, **missed by G2 where `S2 DOI` returned `404`**): HTTP `200`, **`6/6` citers**:
  1. `10.1090/s0025-5718-2012-02532-4` / `1011.1262` (Caley 2012/2013 — already scanned clean in G2).
  2. `10.1016/j.jnt.2016.10.009` (Filaseta & Markovich 2016/2017 — PTE 2-adic valuations; residual).
  3. `10.1515/9783110560855-013` & `1809.06141` (*On the Reconstruction of Static and Dynamic Discrete Structures* 2018/2019 — already scanned clean in G2).
  4. `10.71781/10971` (Yara Elias 2011 M.Sc. thesis — full FR/EN abstract fetched via DataCite below).
  5. **NEW (absent from G2):** **`10.4064/aa230810-29-12`** — Ranjan Bera & Saranya G. Nair, *"Newton polygons and the constant associated with the Prouhet–Tarry–Escott problem"*, *Acta Arithmetica* **213** (2024), pp. 75–95. Verified via `search_web` abstract: extends Filaseta–Markovich (2017) 2-adic valuation bounds for PTE constants $C_{10}, C_{12}$ via Newton polygons only.
  *(Subsequent `OA` title-duplicate search returned `HTTP 429`; stopped cleanly.)*
- **Semantic Scholar (`DOI:10.4086/cjtcs.2013.002`):** HTTP `200`, `8/8` citers (identical to G2).
- **OpenCitations (`OCv2`):** `10.4086/cjtcs.2013.002` → `0`; `10.1007/978-3-642-03816-7_15` → `0`; `10.71781/10971` → `0`.
- **Crossref (`10.4086/cjtcs.2013.002`):** HTTP `200`, `cited_by=0`.

## 3. Closed Gate 2 Residuals

1. **`isitsolved` report `0099c1cf2ff2` / `IIS-C-1778` (`iis:2611.00175`, 2026-11-28, `0xOsprey`):** fetched via `https://isitsolved.com/api/journal/0099c1cf2ff2` (`20,773 B`). Cites Borchert–McKenzie–Reinhardt (2013) **once** purely for Paterson–Stockmeyer (1973) non-scalar product gates; **`0` hits** for `skew`, `191`, `382`, `l_d`, `addition chain`, `c_+`, or `additive`. **CLEARED.**
2. **4 companion Smale-4 `isitsolved` reports (`50c175fa47e7`, `74dcc0d9948c`, `ca0c902898bc`, `39b8a928ed68`):** fetched via `api/journal/`. Every `"gem"` match is `"Gemini"`; `"addition chain"` hits refer to windowed $\mathbb{F}_p$ chains / constant-building chains only; `0` hits for `Borchert`, `McKenzie`, `Reinhardt`, `skew`, `191`, `382`, `l_d`, `c_+`. **CLEARED.**
3. **Yara Elias (2011) M.Sc. thesis (`10.71781/10971`, DataCite metadata HTTP `200`):** full English abstract confirms focus on **Strassen's conjecture**, generalized $g$-addition chains, and $d$-gems over $\mathbb{Z}$ (PDF itself remains Anubis-gated). Follow-up journal paper **`arXiv:1607.07011`** (Elias & McKenzie, *On Generalized Addition Chains*, *Integers* 14:A16, 2014) confirmed via `search_web` to study $g$-addition chain lengths $l_g(d)$ only.

## 4. Exact `search_web` Queries (8 total)

1. `"Yara Elias" "Représentation d'un polynôme" OR "chaînes additives" "gem" OR "skew" OR "191" OR "c_+"`
2. `"Few Product Gates but Many Zeroes" ("2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026" OR "conjecture" OR "counterexample" OR "skew")`
3. `"d-gem" ("skew" OR "product gates" OR "addition chain" OR "191" OR "l_d/2") "real"`
4. `"1607.07011" OR ("On Generalized Addition Chains" "Yara Elias" "Pierre McKenzie") "gem" OR "skew" OR "c_+" OR "real" OR "191"`
5. `"Borchert" "McKenzie" "Reinhardt" ("l_d/2" OR "l_d / 2" OR "c_+" OR "additive gates" OR "Chebyshev" OR "191")`
6. `("Filaseta" "Markovich" "Newton polygons") OR "199590081" OR "199433721" "skew" OR "gem" OR "real roots" OR "191"`
7. `"10.4064/aa230810-29-12"` / `"Ranjan Bera" "Saranya G. Nair" "Prouhet" ("Borchert" OR "gem" OR "skew" OR "addition chain" OR "real roots")`
8. `"shub-smale-tau9" OR ("0xOsprey" "Borchert") OR ("2611.00175" "Borchert")` / `"0099c1cf2ff2"` / `"Few Product Gates but Many Zeros" "cites" OR "cited by" OR "2024".."2026"`

## 5. Disclosed Residuals

1. **Yara Elias (2011) M.Sc. thesis PDF (`10.71781/10971`, `umontreal.scholaris.ca/handle/1866/5337`):** behind Anubis PoW (NOT bypassed). Full FR/EN abstract retrieved via `DataCite` (Strassen's conjecture / $g$-addition chains / $d$-gems over $\mathbb{Z}$); predates *CJTCS* 2013 VoR.
2. **Bera & Nair (2024, `10.4064/aa230810-29-12`, *Acta Arith.* 213:75–95):** `impan.pl` download URL returned HTML (`44 KB`) rather than raw PDF; abstract verified via `search_web` (2-adic valuations of PTE constants $C_{10}, C_{12}$).
3. **Unread non-OA citers:** `10.1016/j.jnt.2016.10.009` (Filaseta & Markovich 2017, ScienceDirect Bronze, PTE 2-adic valuations) and TUM discrete tomography theses (`CorpusId:199590081`, `199433721`).
4. **Rate limits / PoW / broad token noise:** `OpenAlex` title-duplicate search returned `HTTP 429` (stopped cleanly); `DBLP` Anubis PoW skipped; broad noise on `ZN`/`GH`/`LTS` (`d-gem` matches `gem`, `Borchert` matches `borchero`).
