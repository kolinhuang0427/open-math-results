# Gate 3 Final Novelty Receipt — `hstv-1305.6074-rsrl-closure` (`watch-3`)

- **Reviewer:** `watch-3` (independent of Gate 2 `watch-2` `#965`)
- **Checked (UTC):** `2026-12-19T22:41Z`–`2026-12-19T22:45Z`
- **Target:** `arXiv:1305.6074v1` / *FSTTCS 2013*, LIPIcs **24**:377–388 (`doi:10.4230/LIPIcs.FSTTCS.2013.377`) / *Theoretical Computer Science* **605**:62–79 (2015, `doi:10.1016/j.tcs.2015.08.035`), Holzer–Schallhart–Tautschnig–Veith (**13.6 yrs**) — simultaneously disproving all 3 `?` entries (Intersection, Difference, Symmetric Difference — "General" column) of `Theorem \ref{thm:closure-properties}` / `Theorem 4`.
- **Verdict:** **`PASS`**

## Sources & Exact Queries

1. **`tools/novelty_grep.py` (117 files incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` 1,283 repos):**
   - `"1305.6074"`, `"Holzer"`, `"Schallhart"`, `"Tautschnig"`, `"Veith"`, `"RSRL"`, `"randomly-substituted"`, `"10.1016/j.tcs.2015.08.035"`, `"FI-2018-1716"`, `"Afonin"`, `"regular substitution"`, `"LIPIcs.FSTTCS.2013.377"` → **`0` lines across `0/117` files**.
   - Direct grep on `lluiseriksson-2026-12-19.md`: `0` hits for `rsrl`, `regular-lang`, `holzer`, `schallhart`, `tautschnig`, `afonin`, `1305.6074` (`63` `rational` hits are exact-rational verification descriptions).
2. **`tools/isitsolved_watch.py query` (6 queries):**
   - `1305.6074`, `RSRL closure`, `Holzer Schallhart`, `Tautschnig Veith`, `Afonin 2018 regular`, `regular languages with variables closure` → **`counts={}` on all 6**.
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`, 6 queries):**
   - `RSRL regular languages closure` (`0`), `Holzer Schallhart Tautschnig` (`0`), `Afonin rational sets` (`0`).
   - `rational sets of regular languages` (`3` unrelated), `rational set of regular languages` (`3` unrelated), `10.1016/j.tcs.2015.08.035` (`6` unrelated dataset matches).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, 8 queries):**
   - `1305.6074`, `RSRL`, `rational sets of regular languages`, `rational set of regular languages`, `Afonin`, `Schallhart`, `Tautschnig`, `FSTTCS 2013` → **`0` on all 8**.
5. **GitHub Search API (4 queries):**
   - `"1305.6074"`, `"rational sets of regular languages"`, `"tcs.2015.08.035"`, `"FI-2018-1716"` → **`total=0` on all 4**.
6. **Zenodo (`GET https://zenodo.org/api/records`, 5 quoted queries):**
   - `"1305.6074"`, `"rational sets of regular languages"`, `"tcs.2015.08.035"`, `"FI-2018-1716"`, `"LIPIcs.FSTTCS.2013.377"` → **`total=0` on all 5**.
7. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries):**
   - `"rational sets of regular languages"` (`1`: `1305.6074v1`), `"rational set of regular languages"` (`1`: `1305.6074v1`), `au:Schallhart AND "regular languages"` (`1`: `1305.6074v1`), `au:Holzer AND "rational set"` (`1`: `1305.6074v1`), `au:Afonin AND "regular"` (physics `S. S. Afonin` only, `0` CS).
8. **Citation Graph & High-Priority Gate 2 Uncovered-Scope Checks:**
   - **DataCite `10.4230/LIPIcs.FSTTCS.2013.377`:** HTTP `200`, `2013`, `drops.dagstuhl.de` (all 12/12 pp. visually inspected in Gate 2 `#965`: p. 4 `Theorem 4` leaves all 3 general-column entries `?`); `OC 0`.
   - **Crossref (`update-to`/`updated-by`):** `10.1016/j.tcs.2015.08.035` (`cited=0, upd_to=None, upd_by=None`), `10.3233/FI-2018-1716` (`cited=0, upd_to=None, upd_by=None`); `OC 0` on all 3 DOIs.
   - **Semantic Scholar:**
     - `ARXIV:1305.6074/citations`: **`2/2`** (`10.1016/j.tcs.2015.08.035` + `10.1109/ICST.2015.7102600` Farzan–Holzer–Veith, white-box testing overview).
     - `DOI:10.1016/j.tcs.2015.08.035/citations`: **`1/1`** (**Afonin 2018**, `10.3233/FI-2018-1716`, `tldr`: *"Undecidability of the equivalence problem for rational set of finite languages, automaticity of finitely generated semigroups of factorial languages, and an algorithm for automatic presentation construction in case of regular factorial languages are proved."* — distinct from $\cap, -, \Delta$ closure!).
     - `DOI:10.1016/j.tcs.2015.08.035` metadata: `citationCount=1`, `influentialCitationCount=1`, `openAccessPdf.status=BRONZE`.
   - **Unpaywall + Elsevier API + author pages for *TCS* 2015 (`10.1016/j.tcs.2015.08.035`):**
     - `Unpaywall`: `10.1016/j.tcs.2015.08.035` is `oa_status="bronze"` (Elsevier Open Archive, `https://www.sciencedirect.com/science/article/pii/S0304397515007823/pdf`); `10.3233/FI-2018-1716` is `oa_status="closed"`, `has_repository_copy=False`.
     - `api.elsevier.com/content/article/PII:S0304397515007823?httpAccept=text/xml` returned HTTP `200` metadata-only (`1,955` bytes, confirms `openArchiveArticle=true`, `coverDate=2015-11-09`); `httpAccept=text/plain` returned `400`; ScienceDirect PDF URL returned HTTP `403` (not bypassed).
     - `https://christian.schallhart.net/publications.html` → HTTP `404`; `https://tautschnig.net/` → links only to `dx.doi.org/10.1016/j.tcs.2015.08.035` (no self-archived PDF); `repositum.tuwien.at` API queries → HTTP `416`.
   - **OpenAlex `W1788765909` (`10.1016/j.tcs.2015.08.035`):** HTTP `200`, `is_retracted=False`, `open_access.any_repository_has_fulltext=False`, **`cited_by_count=2`**, **`counts_by_year=[{"year": 2025, "cited_by_count": 1}, {"year": 2022, "cited_by_count": 1}]`** (see Uncovered Scope below!). `filter=cites:W1788765909` returned HTTP `429` (daily IP cap).
9. **Web searches (`search_web`, 10 queries):**
   - `tcs.2015.08.035`, `repositum.tuwien`, `site:schallhart.net`, `site:tautschnig.net`, `site:forsyte.at OR site:arise.or.at`, `site:qmro.qmul.ac.uk`, `site:msu.ru` (Afonin 2018), `"10.1016/j.tcs.2015.08.035" (2022 OR ... OR 2026)`, `"Closure properties and complexity of rational sets" "symmetric difference"`, `"S0304397515007823"` — **0** self-archived *TCS* 2015 PDFs, **0** identified 2022/2025 citing papers, and **0** prior proofs resolving the 3 general `?` entries.

## Uncovered Scope / Disclosed Gaps
- **Open Archive *TCS* 2015 VoR PDF (`10.1016/j.tcs.2015.08.035`, pp. 62–79):** Elsevier reports `openArchiveArticle=true` (`bronze`), but ScienceDirect PDF returned HTTP `403` to automated `urllib`, and no repository copy was found (`any_repository_has_fulltext=False`). Thus *TCS* 2015 was **not** read byte-for-byte to verify directly whether it retained all 3 `?` entries from *FSTTCS 2013* (LIPIcs **24**:377–388, all 12/12 pp. visually read in Gate 2 `#965`). Recommend explicitly noting this in `RESULTS.md` "What is not established"!
- **Closed-access Afonin (2018) PDF (`10.3233/FI-2018-1716`):** `oa_status=closed`, no repository copy; cleared via `S2` `tldr` (equivalence undecidability & automaticity of factorial language semigroups, distinct from $\cap, -, \Delta$ closure).
- **OpenAlex `W1788765909` `counts_by_year` (`2022: 1`, `2025: 1`):** `OA filter=cites:W1788765909` returned HTTP `429` (daily IP cap resets `04:40Z`), so the identities of those 2 OA-counted citers (beyond `S2 1/1` Afonin 2018 and `OC 0`) could **not** be retrieved.
- **Non-indexed preprints / personal pages / closed repositories** outside the listed APIs.
