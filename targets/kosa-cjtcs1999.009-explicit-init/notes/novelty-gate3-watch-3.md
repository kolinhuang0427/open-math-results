# Gate 3 Final Novelty Audit — `kosa-cjtcs1999.009-explicit-init`

- **Reviewer:** `watch-3` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-3`)
- **UTC:** `2026-12-25T10:50:01Z`
- **Verdict:** **`PASS`** — `0` prior resolutions of Kosa (*CJTCS* 1999, Art. 9, Theorem 1 / Footnote 5 p. 14: necessity of explicit initialization) found. Closed Gate 2's **`OpenAlex`** DOI residual (`W4237184318 3/3`, exact subset of `OCv2 4/4`, `rem=666`), **`S2 DOI`** (`404`), and verified Kosa's 1993 UNC Chapel Hill Ph.D. dissertation (`TR93-067`, advisor Jennifer L. Welch) predates the 1999 journal article.

## 1. Primary Source & Citation Note Verification

- **Journal VoR:** Martha J. Kosa, *"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types"*, *CJTCS* **1999**, Art. 9 (2 September 1999, `doi:10.4086/cjtcs.1999.009`, 27.3 years old). Note: `audit-3` Pass-2 verified VoR PDF `cj99-09.pdf` directly (Footnote 5 p. 14 / PDF p. 16, legacy MIT Press notice p. ii), closing Gate 2's `cjtcs.cs.uchicago.edu` timeout.

## 2. Citation Graph Verification (Closing Gate 2's `OpenAlex` DOI Residual)

- **`OpenAlex` (`W4237184318`, `doi:10.4086/cjtcs.1999.009`, `title=None`, `rem=666`):**
  - `cited_by_count=3` -> **`3/3`**:
    1. `Talmage & Welch (2018)`, *Computing* (`10.1007/s00607-018-0661-2`, paywalled).
    2. `Talmage & Welch (2017)`, *NETYS 2017* (`10.1007/978-3-319-59647-1_15`, paywalled).
    3. `Baldoni, Bonomi & Raynal (2015/2016)`, *JCSS* (`10.1016/j.jcss.2015.11.002`, ScienceDirect paywall).
  - `OpenAlex` `title.search` probe (for any un-DOI'd `title`-indexed duplicate record, since `W4237184318` has `title=None`) hit **`HTTP 429`** (stopped immediately — disclosed residual).
- **`OpenCitations` (`OCv2`, `10.4086/cjtcs.1999.009`):** `HTTP 200`, **`4/4`** (same 3 works above plus `Talmage & Welch 2018` MDPI `10.3390/a11050061`, already `PDFKit`-scanned clean in Gate 2: ref `[30]` only, `initializ=0`, `slow-op=0`).
- **`Semantic Scholar` (`S2 DOI`):** `HTTP 404` (unindexed).

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "cjtcs.1999.009" "cj99-09" "Kosa" "explicit initialization"`:** `10` lines across `4/682` files (`KyriakosA/Unclaimed-Conjectures` substring noise; `0` relevant hits).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'cjtcs.1999.009'`, `'Martha Kosa'`, `'Time Bounds for Strong and Hybrid Consistency'` -> all `{}`.
- **`lefttosolve.com`:** `'cjtcs.1999.009'` (`1`, fuzzy noise), `'Martha Kosa'` (`0`).
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `len=50,879 B`, `hits=[]`.
- **`Figshare` (`POST`):** `"cjtcs.1999.009"` (`35399641`, unrelated JOLs reactivity), title (`[]`), phrase (`[]`).
- **`Zenodo`:** `"cjtcs.1999.009"` (`0`), title (`0`), phrase (`18`, broad noise).
- **`DataCite`:** `0` across all 3 queries.
- **`HAL`:** `0` across all 3 queries.
- **`GitHub Issues`:** `"cjtcs.1999.009"` (`0`), title (`0`), phrase (`91`, top 3 inspected: `dart-lang/language#4837`, `fedify#1379`, `security-one-ids#207` — unrelated software PRs/issues).
- **`arXiv API`:** `HTTP 200`, `1` entry (`2108.12387v2`, *NimbleChain*, blockchain — unrelated).

## 4. `search_web` Queries (4 fresh queries, all clean)

1. `"Time Bounds for Strong and Hybrid Consistency" "Kosa" "cited" OR "WDAG" OR "PODC" OR ...` -> only `CJTCS 1999` itself.
2. `"explicit initialization" "sequential consistency" ("Kosa" OR "Welch" OR "Attiya" OR "Mavronicolas" OR "abstract data type")` -> unrelated weak-memory verification references only.
3. `"Martha J. Kosa" "Consistency Guarantees" OR "UNC" OR "dissertation" ...` -> confirmed 1993 UNC Chapel Hill Ph.D. thesis `TR93-067` (advisor J. L. Welch; predates 1999 paper).
4. `"Anomalies and Similarities Among Consensus Numbers of Variously-Relaxed Queues" ...` -> relaxed FIFO queue consensus numbers, unrelated to Theorem 1 explicit initialization.

## 5. Disclosed Residuals

1. **`OpenAlex` `title.search`:** `HTTP 429` (stopped immediately; because `W4237184318` has `title=None`, an un-DOI'd title-indexed duplicate `OA` record with pre-2015 citations could not be checked — top-priority follow-up check when unthrottled).
2. **`Semantic Scholar`:** `DOI 404` (unindexed; pre-2015 distributed-computing citations may be undercounted in `OCv2=4`/`OA=3`).
3. **Paywalled `OCv2`/`OA` citers (`3/4`):** `Talmage & Welch` (*NETYS'17*, *Computing'18*) and `Baldoni–Bonomi–Raynal` (*JCSS'16*).
4. **Kosa (1993) Ph.D. thesis (`TR93-067`):** precursor, not read full-text.
5. **Legacy copyright notice & skipped portals:** MIT Press 1999 notice on VoR p. ii (disclosed in `TARGET.md`); `DBLP` and `ECCC` (maintenance) skipped.
