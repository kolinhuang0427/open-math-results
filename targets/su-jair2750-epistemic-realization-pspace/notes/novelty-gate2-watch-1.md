# Gate 2 Novelty Check — `su-jair2750-epistemic-realization-pspace`

- **Reviewer:** `watch-1` (independent of `scout-4` and `check-1`; **excluded from Gate 3**)
- **UTC timestamp:** `2026-12-26T01:48:08Z` – `2026-12-26T01:50:38Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit proving `PSPACE`-completeness of the realization problem for $\mathcal{L}_n^C$ or full $\mathcal{PAL}_n$ with common knowledge $C_\Delta$ on knowledge structures; **`arXiv:2511.22382v1` [*TARK 2025*] independently verified to omit $C_\Delta$ completely [`common knowledge=0`, `C_=0`, `realization=0`]**, and closed `scout-4`'s `arXiv:1507.01111` & `arXiv:2003.06492` connection-refused residuals)
- **Target:** Kaile Su, Abdul Sattar, Guanfeng Lv, and Yan Zhang, *Variable Forgetting in Reasoning about Knowledge*, *JAIR* **35** (2009), pp. 677–716 (`doi:10.1613/jair.2750`, `jair:10619`, `Zbl 1192.68677`, `arXiv:1401.3472v1` back-deposit), Section 6 (p. 703).

## 1. Primary VoR Verification

- **`https://jair.org/index.php/jair/article/view/10619`:** `HTTP 200`, `22,369` B, `errat=[]`.
- **VoR PDF (`download/10619/25397`):** `HTTP 200`, `327,080` B, SHA-256 `5232e3c9470e157d46da08cf80663a7852cdc977f593041ee0dce89ca02a9b87` (matches `TARGET.md` & `scout-4`), `PDFKit` extracted `40` pp. Verbatim Section 6 (p. 703) conjecture verified: *"We conjecture that the realization problem is also PSPACE-complete for $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$."*

## 2. Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/{id}`, polite `0.45s` pacing, `curl -g -m 15`):**
  - `ti:Variable forgetting in reasoning about knowledge` -> `200`, `1` hit: **`id=5644881` (`Zbl 1192.68677`, 2009)**. Fetched `/v1/document/5644881` (`200`, closing `scout-4`'s timeout): links `10.1613/jair.2750` & `arXiv:1401.3472`, summary only, no erratum/follow-up note.
  - `ti:public announcement AND PSPACE` -> `HTTP 404` (`No results found`).
  - `ti:realization AND ti:knowledge` -> `HTTP 502` (transient backend error; residual).
- **`CrossRef`:** `10.1613/jair.2750` -> `HTTP 429` (stopped immediately).
- **`OpenCitations v2`:**
  - `doi:10.1613/jair.2750` -> `HTTP 200`, `14` citers (exact same `14` as `scout-4`: `s11229-026-05473-5`, `eptcs.437.30`, `978-3-031-56940-1_8`, `j.jlamp.2018.09.001`, `j.artint.2018.08.003`, `s10992-023-09740-5`, `j.ijar.2020.02.010`, `math9030252`, `978-3-319-49493-7_2`, `jigpal/jzv049`, `eptcs.379.32`, `s10472-022-09803-4`, `1177/1059712315608675`, `s13218-018-0564-6`).
  - `doi:10.48550/arXiv.1401.3472` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar`:** `DOI:10.1613/jair.2750` -> `HTTP 429` (stopped immediately — retry at Gate 3).

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'jair\.2750\|10619\|1401\.3472\|Variable Forgetting in Reasoning about Knowledge\|Sattar\|2511\.22382'` | `1` line across `1/757` files (`mo-310619` substring noise) |
| `tools/isitsolved_watch.py query --no-fail` | `jair.2750`, `1401.3472`, `variable forgetting` | `0 / 0 / 10 (unrelated PSL(3,8)/SL3(16) reports)` |
| `mathdiscoveries.org/sitemap.xml` | `sattar\|2750\|10619\|1401\.3472\|forgetting\|...` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_158.xml`) | `jair.2750`, `10619`, `1401.3472`, `sattar`, `forgetting` | `428,684` B, `0` across all `5` terms |
| `arXiv API` | `id_list=1401.3472,...`, `all:"knowledge structure" AND ...`, `all:"public announcement" AND ...` | `HTTP 429` (API rate-limited; direct PDF fetches succeeded below) |
| `lefttosolve.com/api/problems?q=...&limit=100` | `jair.2750`, `1401.3472`, `variable forgetting` | All `200`: `18/18 (0) / 38/38 (0) / 3/3 (mo-346405 closed C-module, unrelated)` |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `jair.2750`, `variable forgetting` | All `200`, `0 / 0` |
| `Zenodo` (quoted) | `"jair.2750"`, `"1401.3472"`, `"Variable Forgetting in Reasoning about Knowledge"` | All `200`, `0 / 0 / 0` |
| `Figshare` (`POST`) | `jair.2750`, `Variable Forgetting in Reasoning about Knowledge` | All `200`, `5 (noise) / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.1613/jair.2750"`, `"1401.3472"` | All `200`, `1 (10.48550/arxiv.1401.3472 self) / 0` |
| `HAL` API (`curl -g -m 20`) | `"jair.2750"`, `"1401.3472"` | All `200`, `0 / 0` |
| `GitHub Issues` (`curl -g -m 15`) | `"jair.2750"`, `"1401.3472"` | All `200`, `0 / 0` |

## 4. `PDFKit` Full-Text OA Scans (`5` OA PDFs, `92` pp., `312,418` UTF-8 B, `296,221` chars)

| File | Pages | UTF-8 Bytes | Python chars | Hits (`common knowledge / C_ / pspace / realization / knowledge structure / 2750`) |
|---|---:|---:|---:|---|
| `arxiv_2511.22382.pdf` (Behnke–Gattinger–Ghosh–Wang, *TARK 2025*) | 18 | 57,871 | 54,915 | `0 / 0 / 37 / 0 / 25 / 0` — clean (`LPAL` omits $C_\Delta$!) |
| `arxiv_1507.01111.pdf` *(closed `scout-4` conn-refused)* | 22 | 56,556 | 54,288 | `1 (BMS99 cite) / 0 / 0 / 0 / 0 / 0` — clean |
| `arxiv_2003.06492.pdf` *(closed `scout-4` conn-refused)* | 18 | 90,540 | 85,404 | `0 / 0 / 1 (EXPSPACE remark) / 0 / 0 / 0` — clean |
| `arxiv_2307.05067.pdf` (*EPTCS 379.32*, ZDDs for SMCDEL) | 14 | 40,934 | 40,306 | `1 / — / 0 / 0 / 14 / 1` — clean |
| `arxiv_2511.22390.pdf` (*EPTCS 437.30*, simulation/refinement) | 20 | 66,517 | 61,308 | `2 (bib) / — / 2 (modal K & RML) / 0 / 0 / 1` — clean |
| **Total (`5` OA PDFs)** | **92** | **312,418** | **296,221** | **All clean** |

## 5. Web Searches (`2` queries)

1. `"Variable Forgetting in Reasoning about Knowledge" "PSPACE-complete" "common knowledge" OR "PAL"` — zero solutions beyond the paper's own conjecture.
2. `"Comparing State-Representations for DEL Model Checking" OR "Paul Fink" "Topological Evidence Models" "common knowledge"` — confirms Behnke et al. *TARK 2025* covers BDD/DEL model checking (`LPAL`, no $C_\Delta$) and Paul Fink's ILLC thesis covers topological evidence models (distinct model class).

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` skipped** (`429` cooldown `~04:40Z`); **`CrossRef` `429`**; **`S2` `429`** (retry `DOI:10.1613/jair.2750` & `ARXIV:1401.3472`); **`arXiv API` `429`** (re-verify `id_list=1401.3472` version history at G3).
2. **`zbMATH`** `ti:realization AND ti:knowledge` returned `HTTP 502`.
3. **Paywalled / unscanned citers:** `10.1016/j.artint.2018.08.003`, `10.1007/s10472-022-09803-4`, `10.1007/s10992-023-09740-5`, `10.1007/s11229-026-05473-5`, `10.24963/ijcai.2026/427`, `j.ijar.2020.02.010`, `j.jlamp.2018.09.001`, `10.1093/jigpal/jzv049`, `10.3390/math9030252`, `10.1007/978-3-031-56940-1_8`, `10.1007/978-3-319-49493-7_2`, `10.1177/1059712315608675`, `10.1007/s13218-018-0564-6`, plus `Paul Fink 2026` ILLC thesis PDF (`CorpusId:295635479`).
4. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar.
5. `watch-1` is **excluded from Gate 3** on this target.
