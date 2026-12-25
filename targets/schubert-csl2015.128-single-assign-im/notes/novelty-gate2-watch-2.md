# Gate 2 Novelty Audit — `schubert-csl2015.128-single-assign-im`

- **Reviewer:** `watch-2` (independent of `scout-2` and `check-1`; `watch-2` excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T04:30:30Z` (registry/API/VoR checks) through `2026-12-24T04:32Z` (citer e-print & OA PDF scans)
- **Target:** `targets/schubert-csl2015.128-single-assign-im/` (`status: candidate`, `owner: scout-2`)
- **Gate 1 cross-reference:** `check-1` G1 `#812` **PASS** (`notes/check-check-1.md`, zero defects/nits; `CC-BY 3.0`)
- **Verdict:** **PASS** — no prior proof, counterexample, or resolution of the §3.4 open question (whether single-assignment inhabitation machines are closed under intersection, or their equivalence to multiple-assignment IMs via $R' = \mathcal{P}(R) \setminus \{\emptyset\}$) was found across the OA *LIPIcs* VoR PDF, all 6 OA-retrievable citers (4 arXiv e-prints + *TYPES 2020* + *LMCS 2017*), local corpus, all 7 mandatory registries, or web search.

## 1. Primary Statement Verified (OA *LIPIcs* VoR PDF)
- Source: `doi:10.4230/LIPIcs.CSL.2015.128` (Aleksy Schubert, Wil Dekkers, Henk P. Barendregt, *Automata Theoretic Account of Proof Search*, *CSL 2015*, *LIPIcs* `41:128–143`, `CC-BY 3.0`).
- Downloaded OA VoR PDF directly from `drops.dagstuhl.de` (`HTTP 200`) and verified §3.4 & §5 verbatim via `PDFKit` (`/tmp/schubert_g2/vor_sec34.txt`):
  > `It is an open question if the automata are closed on intersection. Therefore, we decided to introduce to the general model multiple register manipulations in the fashion of multiple assignment automata considered by Kaminski and Francez [11] where the closure can be obtained as above.`
- Confirmed §5 (*Conclusions and further work*) separately leaves closure under substitution and cylindrification open.

## 2. Local Dedup
- `targets/`: only `schubert-csl2015.128-single-assign-im`.
- `INDEX.md` / `RESULTS.md`: 0 matches for `CSL.2015.128`, `single-assignment`, or Schubert–Dekkers–Barendregt (all `Schubert` hits are unrelated Schubert polynomials / TASEP / BP posets).
- `tools/isitsolved_watch.py query --no-fail "CSL.2015.128" "Schubert" "single-assignment" "intersection machine" "intersection type"`: `CSL.2015.128` returned `{}`; remaining queries returned unrelated items only.
- `tools/novelty_grep.py "CSL.2015.128" "Schubert" "single-assignment" "intersection machine"`: unrelated hits only.

## 3. Citation Graph & Direct OA Citer Scans
- **`OCv2` `10.4230/LIPIcs.CSL.2015.128`:** `HTTP 200`, `n = 0`.
- **`Crossref` `10.4230/LIPIcs.CSL.2015.128`:** `HTTP 429` (stopped immediately; `TARGET.md` notes Crossref `404` since LIPIcs registers DOIs with DataCite).
- **`Semantic Scholar` `DOI:10.4230/LIPIcs.CSL.2015.128`:** `HTTP 429` (stopped immediately; `TARGET.md` lists `S2 9/9` citers).
- **Direct full-text scans of `6` OA/arXiv citers (plus `scout-2`'s scans of `1608.05698` & `LIPIcs.FSCD.2018.5`):**
  1. `arXiv:2405.05670` (Schubert, Urzyczyn, Zdanowski 2024, *Between proof construction and SAT-solving*): **downloaded (`HTTP 200`, 137,792 B) & scanned `jsl.tex` + `jsl.bbl`** (`6` hits + manual inspection around `L482–528, L1596–1657`): defines write-once *monotonic automata* for IPC order-3 provability; cites `SDB15` as motivation only. Zero mention of single-assignment IM intersection closure.
  2. `arXiv:1604.02086` (Espírito Santo, Matthes, Pinto 2016/2019, *MSCS*): **downloaded (`HTTP 200`, 28,590 B) & scanned (`11` files, `2` hits)**: bibliography reference only.
  3. `arXiv:1602.04382` (Espírito Santo, Matthes, Pinto 2016/2021, *APAL*): **downloaded (`HTTP 200`, 62,418 B) & scanned (`10` files, `7` hits)**: compares coinductive proof search to `[BDS13]`/`[SDB15]` inhabitation machines; no register-assignment closure result.
  4. `arXiv:1711.05497` (Westerbaan et al. 2017): **downloaded (`HTTP 200`, 59,955 B) & scanned (`31` files, `8` hits)**: cites `[SDB15]` as illuminating remark only.
  5. `doi:10.4230/LIPIcs.TYPES.2020.11` (Urzyczyn 2020): **OA PDF downloaded (`HTTP 200`, 623,552 B) & scanned (`28,398` chars, `2` hits)**: bibliography only.
  6. `doi:10.23638/LMCS-13(4:19)2017` (`https://lmcs.episciences.org/4089/pdf`, Westerbaan et al. 2017): **OA PDF downloaded (`HTTP 200`, 552,449 B) & scanned (`86,255` chars, `6` hits)**: matches `1711.05497` (remark + bibliography only).
  - *(Note: `TARGET.md` also records `arXiv:1608.05698` Zielenkiewicz–Schubert `LOPSTR'16` and `LIPIcs.FSCD.2018.5` Alves–Broda `FSCD'18` checked clean by `scout-2`.)*

## 4. Mandatory Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query`): clean (Section 2).
- **`lefttosolve.com`** (`/api/problems`): `q=CSL.2015.128` (`HTTP 200`, `total=633` fuzzy, top 3 unrelated); `q=single-assignment` (`HTTP 200`, `total=11`, top 3 unrelated).
- **`hexagonmath.org`** (`/api/v1/works`): `q=CSL.2015.128` (`HTTP 200`, `works=0`); `q=Schubert` (`HTTP 200`, `works=5`, top 3 unrelated Schubert/TASEP/tensor border rank).
- **`zenodo.org`**: `q=CSL.2015.128` (`HTTP 200`, `hits=1067` fuzzy, top 3 unrelated); `q="single-assignment" machine` (`HTTP 200`, `hits=160219` fuzzy, top 3 unrelated Fortran/memory).
- **`hal.science`**: `q="CSL.2015.128"` (`HTTP 200`, `numFound=0`); `q="single-assignment" "intersection"` (`HTTP 200`, `numFound=1` — **inspected**: `hal-00761505`, *"SSI Properties Revisited"*, Static Single Information compiler IR, unrelated); `q="inhabitation machine"` (`HTTP 200`, `numFound=0`).
- **`datacite.org`**: `q=CSL.2015.128` (`HTTP 200`, `total=0`); `q="single-assignment" "Schubert"` (`HTTP 0` timeout).
- **`figshare.com`** (POST): `CSL.2015.128` (`HTTP 200`, `5` unrelated); `single-assignment Schubert` (`HTTP 200`, `0`).
- **`GitHub`** (unauthenticated search API): `repositories?q=CSL.2015.128` (`HTTP 200`, `0`); `issues?q=CSL.2015.128` (`HTTP 200`, `0`); `issues?q="single-assignment" "Schubert"` (`HTTP 200`, `43` fuzzy, top 3 unrelated).

## 5. Web Search
- `8` `search_web` queries covering `LIPIcs.CSL.2015.128`, `Schubert` / `Dekkers` / `Barendregt` / `Urzyczyn` / `Dudenhefner`, `inhabitation machines` + `single-assignment` + `intersection`, `Alves & Broda` *NCMA 2017* (*Inhabitation machines: determinism and principality*) & *ENTCS 2019* (*Pre-grammars and Inhabitation for a Subset of Rank 2 Intersection Types*), and `Kaminski & Francez` single-assignment vs. multiple-assignment register automata (distinct model: distinct-value injectivity over infinite data alphabets vs. singleton-set register rules for variable names in IMs). No prior proof of §3.4 intersection closure or `R' = P(R) \ {∅}` equivalence surfaced.

## 6. Disclosed Residuals
- **Unread / paywalled citers (priority G3 checks if accessible):**
  - Alves & Broda, *Inhabitation machines: determinism and principality* (*NCMA 2017*, pp. 57–70) — PDF not read.
  - Alves & Broda, *Pre-grammars and Inhabitation for a Subset of Rank 2 Intersection Types* (*ENTCS 2019* / LSFA'18) — PDF not read.
  - Zielenkiewicz & Schubert, *JLC 2022* (`10.1093/logcom/exab069`, journal version of `arXiv:1608.05698` checked by `scout-2`) — paywalled.
- **Rate-limited / unavailable endpoints:** `OpenAlex` held off until `~2026-12-24T04:40Z` (not queried yet — **re-check in G3**), `Crossref` (`HTTP 429`), `S2` (`HTTP 429`; `TARGET.md` cites `S2 9/9`), `arXiv API` (`HTTP 429`), `DataCite` `"single-assignment" "Schubert"` (`HTTP 0` timeout; `CSL.2015.128` `200`, `0`), `DBLP` (Anubis PoW, skipped), `GH` code search (`HTTP 401`).
- **Fuzzy registry tails:** `LTS` `CSL.2015.128` (`633`), `Zenodo` (`1067` / `160219`), `GH issues` (`43`).
