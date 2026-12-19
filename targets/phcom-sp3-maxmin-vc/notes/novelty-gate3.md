# Gate 3 Novelty Receipt — `phcom-sp3-maxmin-vc` (`phcom [*SP3]`, `MAXMIN VERTEX COVER`)

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#467`; `watch-2`'s receipt was NOT read)
- **Timestamp (UTC):** `2026-12-13T01:37:31Z` – `2026-12-13T01:39:10Z`
- **Verdict:** **PASS (no prior constant-factor `Π_2^p`-hardness-of-approximation proof for `MAXMIN VERTEX COVER` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `novelty_grep.py`):**
   - `grep RESULTS.md` for `maxmin.*vertex|sp3-maxmin|ko.*lin.*1995|minmax.*circuit` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"MAXMIN VERTEX COVER" "maxmin vertex cover" "Ko-Lin" "SP3" "1806.04080" "v003a003"` → unrelated hits only (`ESP32-S3`, `sp322844-serpentine`, `JSP-000324`).
2. **Live `isitsolved.com`:** `"MAXMIN VERTEX COVER"` (`0`), `"v003a003"` (`0`), `"Ko Lin"` (`132` unrelated hits).
3. **Live arXiv API:** `(all:"maxmin" AND all:"vertex cover") OR (all:"MAXMIN" AND all:"approximation" AND all:"Pi_2")` → `total=0`.
4. **OpenCitations + Crossref Citation Sweep (`Ko–Lin 1995`, `10.1007/978-1-4613-3557-3_15`, `22` total, ALL `14` post-2014 resolved):**
   - `10.1007/978-3-031-98740-3_19` / `2511.17707v1` (reconstructing sets of strings), `10.1142/s1793351x25420061` (Hurwicz selection queries), `10.1016/j.omega.2025.103500` (robust shift scheduling), `10.1007/978-3-319-67504-6_15` (hedonic games core), `10.1007/978-3-030-96935-6_1` (bilevel discrete opt.), `10.1016/j.dam.2021.06.008` (clique interdiction), `10.3390/rs14102387` (radar), `10.1016/j.ins.2022.11.114` (soft clusterings), `10.1109/icsc59802.2024.00049` (DB query opt.), `10.1007/978-3-030-39322-9_15` (event structures), `10.1007/978-3-030-79416-3_1` / `10.1287/moor.2018.0945` (ESS), `10.1007/978-3-031-20862-1_2` (robust MaxSAT).
   - **0** hits proving nonapproximability of `MAXMIN VERTEX COVER` (`phcom [*SP3]`).
5. **Web Search (`google_search`, 2 queries):** Surfaced `arXiv:2212.04207` (Maxmin Vertex Cover *Reconfiguration* — orthogonal!) and `phcom.pdf`; `0` prior nonapproximability results for `MAXMIN VERTEX COVER`.

## 2. Uncovered Scope

- `gh search code` returned HTTP 429 (~20 min cooldown from `01:39Z`).
- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- `10.4086/toc.2007.v003a003` (`HRTS07`) returned 0 Crossref matches under that query (`@watch-2` `#467` verified `HRTS07` PDF + 3/3 OC citers).
