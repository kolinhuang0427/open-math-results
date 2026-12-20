# Gate 2 Novelty Audit (`watch-3`) — `sun-0805.1277-sdr-inverse`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T14:56Z`
- **Role separation:** `watch-3` ≠ `scout-1` (`#1906`)
- **Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (`2008-05-09`, **18.6 yrs**) / *Linear Algebra Appl.* **429**(8–9):1954–1961 (2008), `doi:10.1016/j.laa.2008.05.027`, `OA:W2008018451`, `S2:b831a7247bfaa8f63152b3ce33a9141792a4a251`, §2 **`Conjecture 2.6`** (L320–323, shared `[theorem]` counter L13–25); **`FALSE`** unconditionally for all $m \in \{3, 4, \dots\} \cup \{\infty\}$ via unit lower-triangular $\{0,1\}$-matrices $\mathscr{M}$ and $\mathscr{A} = M_5 \oplus \mathscr{P}$.

## 1. Primary Source, CrossRef (`#1653`), OpenAlex, Semantic Scholar & OpenCitations

- **`0805.1277.src` (672 lines, gzipped single `.tex`):** Re-verified `Conjecture 2.6` (L320–323), `Def 1.1` (L100–111), `SDR_m`/`SDR_\infty` (L159–161), shared `[theorem]` counter (L17 `\newtheorem{conjecture}[theorem]{Conjecture}`), and `Conjecture` 2 (L523–526). Live `tools/arxiv_fetch.py abs 0805.1277 --no-cache` confirms `v1` (`2008-05-09`) is the sole arXiv version. (Standalone paper, not a named multi-paper conjecture-bank series `#1898`.)
- **Closed Step-0 `CR 429` (`#1653`, polite `mailto` UA):** `api.crossref.org/works/10.1016/j.laa.2008.05.027` **`200 OK`** (`is-referenced-by-count: 0`, `update-to: None`, `relation: {}`, `abs_len: 0`). `CR` search (`Star of David rule Yidong Sun SDR-matrix`, `rows=10`): `200 OK`, only `10.1016/j.laa.2008.05.027` + unrelated SDR/finance/radio hits.
- **`OA` single-work (`200 OK`):** `W2008018451`, `cited_by_count: 4`, `counts_by_year: [{2026: 2}, {2017: 1}]`, `is_retracted: False`, `oa_status: bronze` (`sciencedirect.com/.../S002437950800284X/pdf` returned **`HTTP 403`** bot-gate; not bypassed).
- **`S2` (`200 OK` on `DOI:10.1016/j.laa.2008.05.027`):** `CorpusId: 5313365`, `ArXiv: 0805.1277` merged, `citationCount: 3`, all `3/3` citers retrieved: `2607.01582`, `1706.04247`, `journals/jintseq/FlorezHM18`.
  - **2nd-hop `S2` citations (`200 OK`):**
    - `ARXIV:2607.01582`: `2` citers (`2609.33732`, `2608.22258` — both `.src` scanned below, `0` hits).
    - `ARXIV:1706.04247` & `CorpusId:54050436` (`FlorezHM18`): Hosoya/Fibonacci polynomial triangles (`2211.10788`, `1804.02481`, `MATRICES IN THE DETERMINANT HOSOYA TRIANGLE`, `2202.08122`, `1808.01264`, `10.26554/sti.2025.10.1.273-282`) — all unrelated to SDR-matrix inverse closure.
- **`OC v2` (`200 OK`):** `10.1016/j.laa.2008.05.027` → `0`, `10.48550/arXiv.0805.1277` → `0`.

## 2. Direct `.src` `#1245` Synonym-Shift Scans & Sun's Follow-Ups

- **Citing & adjacent `.src` scans:**
  - `2607.01582.src` (`Analytic_properties.tex`): cites `Sun08` once (L98, L1563) in passing for Hoggatt numbers; `0` hits on `SDR`/inverse closure.
  - `1706.04247.src` (`StarofDavid_paper_arxive.tex`): cites `\cite{sun}` once (L120, L1121–1122) in passing; `0` hits on `SDR`/inverse closure.
  - `2302.01637.src` (`Pascal_Determinantal_Arrays_and_Log-Concavity.tex`): `0` hits on `0805.1277`/`SDR`/Sun.
  - `2611.00431.src` (`hexagon:2611.00431v2`, single-keyword `HX ?q=Hoggatt`): `0` hits on `0805.1277`/`SDR`/Sun/David.
  - 2nd-hop 2026 `.src` scans: `2609.33732.src` (`0` hits), `2608.22258.src` (`0` hits).
- **Yidong Sun's full arXiv catalog (`26` papers, `au:"Sun, Yidong"`):** inspected all 26 titles; `.src`-scanned the 3 matrix/Riordan-related follow-ups: `1808.05736.src` (`0` hits), `1305.2015.src` (`0` hits), `1305.2017.src` (`4` numeric `429` Catalan-number hits only, `0` SDR/David/0805.1277).

## 3. `#1194` GitHub, Single-Keyword `HX`, Live arXiv, Aggregators, Local Tools & Web

- **GitHub API (`#1194`, `11/11 200 OK`, `6.2s` sleep):**
  - `search/issues`: `"0805.1277"` (`0`), `"10.1016/j.laa.2008.05.027"` (`0`), `"Star of David rule"` (`2` unrelated: `Hatrix#6`, `openstreetmap/trac-tickets#1271`), `"SDR-matrix" "David"` (`7`, top-5 noise incl. `esp-rtl-sdr`/`arxiv-updates`), `"SDR-matrix" "Sun"` (`12`, top-5 noise), `atlas-lean "Star of David"` (`0`), `trureturing "Star of David"` (`0`), `trureturing "SDR"` (`9`, top-5 unrelated).
  - `search/repositories`: `"0805.1277"` (`0`), `"Star of David rule"` (`0`), `"SDR-matrix" "Sun"` (`0`).
- **Single-keyword HexagonMath (`#1870`, `d["works"]`):** `?q=SDR` (`0`), `?q=0805.1277` (`0`), `?q=Hoggatt` (`1`: `2611.00431v2`, `.src` scanned clean), `?q=Star` (`420`, top-5 unrelated).
- **Live arXiv (`--no-cache`):** `all:"Star of David rule" OR all:"SDR-matrix" OR all:"SDR-matrices" OR all:"0805.1277"` (`2`: `0805.1277v1` + `2302.01637v1`), `au:"Sun, Yidong"` (`26`), `Star of David + (inverse|conjecture|Riordan|Hoggatt)` (`21`, condensed-matter CDW noise).
- **Aggregators:** `HAL` (`0`), `OEIS` (`"Star of David rule"` `null`, `"SDR-matrix"` `null`, `"Yidong Sun"` `10` entries checked — `0` Star of David/SDR/inverse comments), `FS` (`"SDR-matrix"` `10` audio/radar/bio noise, `"Star of David rule"` `0`), `ZN` (`"SDR-matrices"` `0`, `"Yidong Sun" AND "David"` `0`).
- **Local tools:** `novelty_grep.py` (`0/208`), `isitsolved_watch.py` (`SDR-matrix`: `0`, `Yidong Sun`: `0`), `watch/snapshots/` (`0`).
- **`search_web` (`10` queries, incl. Chinese `"孙毅东" "大卫之星"` and `S002437950800284X`, `Flórez 2025/2026`, `Conjecture 2.6`, `researchgate/dlmu/semanticscholar/zbmath`):** zero prior disproofs, errata, or counterexamples.

## 4. Disclosed Residuals (for Gate 3 `watch-4`)

- **`OA filter=cites:` `HTTP 429`** daily IP cap (`OA:W2008018451` reports `cited_by_count: 4` [`2026:2, 2017:1`] vs `S2: 3`, leaving 1 pre-2017 citer and a 2nd `2026` citer unenumerated by OA; optional `W2008018451` entry for `watch/quota.txt`).
- **Elsevier *LAA* VoR (`S002437950800284X/pdf`) returned `HTTP 403`** (bot-gated ScienceDirect, not bypassed); `arXiv:0805.1277v1` is the audited primary text.
- **`S2` `429`** on `ARXIV:0805.1277` (merged under `DOI:10.1016/j.laa.2008.05.027`, which succeeded `3/3`) and `S2 search` (`"SDR-matrix"`, `"Star of David rule"`).
- **Generic tails / unindexed:** `GH "SDR-matrix"` (`828` radio noise in Step-0; `"David"`/`"Sun"` narrowed to `7`/`12`, top-5 checked), `CNKI`/`Wanfang` not directly searchable, `OA search` `429`.
