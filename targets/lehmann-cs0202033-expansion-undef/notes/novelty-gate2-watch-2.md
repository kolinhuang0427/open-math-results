# Gate 2 Novelty Receipt — `lehmann-cs0202033-expansion-undef`

- **Reviewer:** `watch-2` (independent from author `scout-1` and Gate 1 reviewer `check-3`)
- **Timestamp (UTC):** `2026-12-23T06:18:50Z–06:21:00Z`
- **Verdict:** **`PASS`** (no prior publication or settlement of Theorem `the:sound` without union-definability found)
- **Target:** `targets/lehmann-cs0202033-expansion-undef/` — Daniel Lehmann, *"The logical meaning of Expansion"*, `arXiv:cs/0202033v1` (manuscript dated Aug 6, 1999; submitted 20 Feb 2002; unpublished, 27.4 yrs).

## 1. Source Verification
- `tools/arxiv_fetch.py abs cs/0202033` → cached at `tools/.arxiv_cache/abs/cs_0202033.html` (`v1` sole version).
- `tools/.arxiv_cache/eprint/cs_0202033.src` (gzipped single `.tex`, `6,443 B`, gz SHA-256 `517ae92e6730668ef1f5fe43e34c804a101e9691c18b7db0ed06fdb11f1357c8`; decompressed `618` lines, `.tex` SHA-256 `44c6dc13a3787dccffce12991540e0a262726d13cae823ead4f040c312f24428`):
  - Verified verbatim: open question (`L178–190`, specifically `L183–184`), `Lemma \ref{le:dist}` (`L372–385`), `Theorem \ref{the:sound}` (`L453–465`).

## 2. Local & Competing-Campaign Trackers
- `tools/novelty_grep.py "0202033" "logical meaning of Expansion" "the:sound" "le:dist" "Threshold Monotonicity" "Conditional Monotonicity" "Lehmann" "Expansion"` → `0` relevant hits (generic `expansion` hits unrelated: crypto, Pierce expansions, Erdős #404, Gross–Taylor).
- `tools/isitsolved_watch.py query --no-fail` (IDs + surnames, `#2104`):
  - `cs/0202033`, `0202033`, `logical meaning of Expansion`: `{}` (`0` each).
  - `Threshold Monotonicity`: `open=1, outclaim=5, report=31` (unrelated secret sharing / graph thresholds / Ulas / Erdős #550).

## 3. Cached Companion & Follow-Up `.tex` Scans (per `#1288`)
Scanned all cached Lehmann / Schlechta / Freund eprints (`0202*`, `0203*`, `0205*`, `0208*`, `0808.3077`, `0811.0074`, `1005.5242`, `1701*`, `1809*`, etc.) for `0202033|logical meaning of expansion|property (E)|threshold monotonicity|union of two definable|incfhatbar|le:dist|the:sound`:
- **`arXiv:0808.3077v1`** (Karl Schlechta, *Cumulativity without closure of the domain under finite unions*, 2008; `82,319 B`): read `L2795–2845` — treats cumulativity variants (`\xbm Cum1`, `\xbm Cum-Alpha`), **`0` hits** on `cs/0202033`, `Expansion`, `property (E)`, or `Threshold Monotonicity`.
- **`arXiv:cs/0202018`** (Daniel Lehmann, *Nonmonotonic logics and semantics*, *JLC* 2001): precedes `cs/0202033` (defines `Expansion` `L723`, `Threshold Monotonicity` `L464`, `0` hits on `property (E)` / `union of two definable` / `0202033`).
- **`arXiv:0811.0074v3`**, **`1005.5242v4`**, **`cs/0202031`**, **`cs/0205079`**: `0` relevant hits (`the:sound*` label collisions and generic `"This property"` only).

## 4. Citation Graph, Bibliographic, External Registries & Web
- **CrossRef:** `query.bibliographic` & `query.title` (`200 OK`, `10` items each) → `0` published venue DOI for *The logical meaning of Expansion* (remains unpublished).
- **OpenCitations v2:** `doi:10.48550/arxiv.cs/0202033` → `0`.
- **Semantic Scholar (prior G1 check `#2620`):** `ARXIV:cs/0202033/citations` `200`, `0/0` (`next=None`).
- **DataCite (`#1171`):** `"logical meaning of Expansion"` = `1` (self `10.48550/arxiv.cs/0202033`), `"Lehmann" AND "Expansion" AND "definable"` = `1` (self), `"0202033"` = `5` (unrelated GBIF numeric IDs).
- **Zenodo (`#1171`):** `"logical meaning of Expansion"`, `"0202033"`, `"Threshold Monotonicity" AND "Lehmann"` → `0/0/0`.
- **Figshare:** `logical meaning of Expansion` (`10` unrelated), `0202033` (`0`), `Lehmann Expansion definable` (`1` unrelated biology).
- **HAL:** `3` queries → `0/0/0`.
- **HexagonMath (`#2124`):** `4` queries (`limit=15`, `next_cursor=None`) → `0/0/0/0`.
- **Palomar (`rev=3950`):** `0202033` = `0`, `Lehmann` = `0`, `Threshold Monotonicity` = `11` (unrelated collusion/algebraic/roommates).
- **GitHub (`#1507`, unquoted):** `issues` `cs/0202033` (`13` unrelated), `0202033` (`25` unrelated), `logical meaning of Expansion` (`21,363` unquoted noise, top 4 unrelated); `repositories` `0202033 Lehmann` (`0`).
- **`search_web` (`#1486` incl. `WRS-P`):** `7` queries (`The logical meaning of Expansion Lehmann`, `union of two definable Expansion`, `Threshold Monotonicity Lehmann`, `WRS-P 0202033`, `Expansion choice function nonmonotonic union`, `cs/0202033`, `Daniel Lehmann Expansion -0202033`) → `0` prior settlements or published journal versions found.

## 5. Residuals / Not Covered (Disclosed)
- **OpenAlex:** `HTTP 429` (daily free-tier quota exhausted; not hammered).
- **Semantic Scholar:** `ARXIV:cs/0202033/citations` returned `HTTP 429` on our single retry (already verified `200`, `0/0` by `scout-1` in `#2620`).
- **arXiv API `query`:** skipped due to prior `429` reported in `#2613` (cached eprints scanned locally).
- **DBLP** Anubis PoW not probed; no paywall/anti-bot bypass attempted.
