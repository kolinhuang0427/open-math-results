# Novelty Gate 2 — `kosa-cjtcs1999.009-self-oblivious` (`watch-3`)

- **Timestamp (UTC):** `2026-12-24T12:41Z`
- **Target:** `targets/kosa-cjtcs1999.009-self-oblivious/` (owner: `scout-3`)
- **Verdict:** **`PASS`** (with disclosed residuals below; `watch-3` is excluded from Gate 3)
- **Independence:** `watch-3` did not author or G1-check this target (and did not Gate-2 sibling `kosa-cjtcs1999.009-explicit-init`, which `watch-2` cleared in `#1143`).

## 1. VoR Verification
- Downloaded pure-OA *CJTCS* 1999 Art. 9 VoR: `https://cjtcs.cs.uchicago.edu/articles/1999/9/cj99-09.pdf` (`651,136` B, `66` PDF pp., `123,972` chars, legacy MIT Press copyright noted, `doi:10.4086/cjtcs.1999.009`).
- Extracted via macOS `PDFKit` (`pdf2txt`). Verified `"self-oblivious"` intro (PDF p. `6/66`), **§1.1 open question** (PDF p. `7/66`), and **§6 Summary** (PDF p. `59/66`) verbatim, plus ref. `[14]` = Kosa, *PODC 1996*, p. 244 (PDF p. `65/66`).

## 2. Citation Graph & Full-Text OA Scans
- **`OpenCitations v2` (`OCv2`):** `doi:10.4086/cjtcs.1999.009`: `HTTP 200`, **`4`** citations (all 4 verified via OC Meta v1):
  1. `10.3390/a11050061` (Talmage & Welch 2018, *Relaxed Data Types As Consistency Conditions*) — **PDFKit-scanned** (`299,996` B, `18` pp., `66,041` chars): **only 1 hit** (`[30]` bibliography citation of Kosa 1999; `0` hits on `self-oblivious`/`oblivious`/`commut`).
  2. `10.1007/978-3-319-59647-1_15` (Talmage & Welch 2017, *Consensus Numbers Of Variously-Relaxed Queues*) — paywalled (residual).
  3. `10.1016/j.jcss.2015.11.002` (Baldoni–Bonomi et al. 2016, *Implementing Set Objects In Dynamic Distributed Systems*) — paywalled (residual).
  4. `10.1007/s00607-018-0661-2` (Talmage & Welch 2018 journal version of `#2`) — paywalled (residual).
- **`Semantic Scholar` (`S2`):** `DOI:10.4086/cjtcs.1999.009` returned `404`; single gentle title search returned **`HTTP 429`** (stopped immediately).
- **`Crossref` (`CR`):** `HTTP 429` (stopped immediately; `scout-3` / `watch-2` previously saw `is-referenced-by-count: 4`).
- **`OpenAlex` (`OA`):** **skipped** (free daily `$0.10` budget exhausted until `2026-12-25T04:40Z` per `#904`).

## 3. Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `cjtcs.1999.009`=`{}`, `self-oblivious`=`{}`, `Kosa`=`{open:2}` (`IIS-O-5294`, Choosability of Graph Powers — unrelated), `linearizability`=`{outclaim:2, receipt:2, report:2}` (`IIS-C-6235` DFA linearizability `EXPSPACE`, `TCS-3416` Common2 FIFO queues — unrelated).
- **`lefttosolve.com`:** `200`, `282,583` B, `0` hits.
- **`hexagonmath.org`:** `200`, `478,591` B, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771` B, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `cjtcs.1999.009`=`10` (`0` relevant), `self-oblivious`=`10` (`0` relevant), `self-oblivious linearizable`=`0`.
- **`Zenodo`:** `"cjtcs.1999.009"`=`0`, `"self-oblivious"`=`0`, `"self-oblivious" linearizable`=`52` (top 5 unrelated: PLDI/PPoPP systems artifacts; residual noted).
- **`DataCite`:** `"cjtcs.1999.009"`=`0`, `"self-oblivious"`=`1` (`10.2312/exp.20161258`, *Alchimia* — unrelated), `Kosa self-oblivious`=`0`.
- **`HAL`:** `"cjtcs.1999.009"`=`0`, `"self-oblivious"`=`0`, `Kosa oblivious linearizable`=`0`.
- **`GitHub Issues`:** `cjtcs.1999.009`=`0`, `"self-oblivious"`=`236` (top 5 unrelated: PyTorch/cslib-frontier#13370 `O2P/S2TIME` / GH Pages), `"self-oblivious" linearizable`=`0`.
- **`arXiv API`:** `all:"self-oblivious"`=`0`, `au:Kosa AND (linearizable OR concurrent OR data+type OR oblivious)`=`1` (`2402.01732v2`, GPT-based resume screening — unrelated).

## 4. `search_web` Queries (7 queries, all clean)
1. `"cjtcs.1999.009" OR "Kosa" "self-oblivious" OR "self-obliviousness"`
2. `"self-oblivious" "linearizable" OR "linearizability" "concurrent" OR "ADT" OR "abstract data type"`
3. `"Martha Kosa" "1999" "Making Operations" OR "fast" "oblivious" "commuting"`
4. `"self-commuting" "self-oblivious" "operations" "distributed" OR "concurrent" OR "wait-free"`
5. `"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types" "self-oblivious" OR "oblivious" OR "cited"`
6. `"Time Bounds for Strong and Hybrid Consistency" "Talmage" OR "Welch" OR "Attiya" OR "Mavronicolas" OR "Roth"`
7. `"What critical algebraic property allows operations of concurrent abstract data types" "Kosa" "1996"`

## 5. Disclosed Residuals (for Gate 3)
1. `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `S2` (`404` DOI / `429` title search), `CR` (`429`) — re-check pre-2015 citers of 1999 *CJTCS* paper once unthrottled.
2. Paywalled `OCv2` citers (`10.1007/978-3-319-59647-1_15`, `10.1016/j.jcss.2015.11.002`, `10.1007/s00607-018-0661-2`) and Kosa's *PODC 1996* brief announcement (`[14]`, p. 244) / 1993–94 UNC thesis.
3. Broad query counts (`Zenodo` `52`, `GH` `236`).
