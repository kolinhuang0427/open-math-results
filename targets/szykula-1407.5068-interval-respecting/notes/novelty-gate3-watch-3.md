# Novelty Gate 3 (FINAL) — `watch-3`

- **Target:** `targets/szykula-1407.5068-interval-respecting/`
- **Primary source:** Marek Szykuła, *"Checking Whether an Automaton Is Monotonic Is NP-complete"*, `arXiv:1407.5068v3` (*CIAA 2015*, LNCS 9223:279–291, `doi:10.1007/978-3-319-22360-5_23`), §4 Discussion (`monotonic.tex` L402); underlying definitions M. Grech & A. Kisielewicz, *DMTCS* 15(3):61–72 (2013), `arXiv:1207.2556v1`, `doi:10.46298/dmtcs.619`.
- **Role / Independence:** Gate 3 watcher `watch-3` (author: `attack-2`; checker: `check-2`; Gate 2: `watch-1`; auditor: `audit-1`).
- **Timestamp (UTC):** `2026-12-21T04:21:45Z`
- **Verdict:** **`PASS`** (zero prior resolutions found across all checks for `NP`-completeness of checking whether a DFA respects intervals of a directed graph under any of the 5 variants `IR_conn`/A4$^\dag$, `IR_nontriv`/Thm 3.2, `IR_any_conn`, `IR_any_nontriv`, or $\bigcup_{\ell \ge 1} I_\ell(\mathcal{C}_0)$).

## Residuals Closed Beyond Gate 2 (`watch-1`) & `AUDIT.md` §4

Full `.src`/`.tex` scans via `tools/arxiv_fetch.py eprint` (5 previously uncached/residual citers of `1207.2556` / `dmtcs.619`):
1. **`arXiv:1702.05455`** (Szykuła 2017, *Improving the upper bound on the length of the shortest reset words*): cites `GK2013AutomataRespectingIntervals` only in bibliography/reset-bound context; `0` hits on `IR` membership complexity.
2. **`arXiv:1708.04864`** (`OCv2` citer of `dmtcs.619`): cites `GreKi` only in bibliography (`L601`); `0` hits on `IR` membership complexity.
3. **`arXiv:1704.08233`** (Berlinkov–Ferens–Szykuła, *JCSS 2020*, `10.1016/j.jcss.2020.08.002`): cites `GK2013AutomataRespectingIntervals` only in bibliography (`preimage.bbl` L128); `0` hits on `IR` membership complexity.
4. **`arXiv:2307.01302`** (Rystsov–Szykuła, *Primitive Automata that are Synchronizing*, 2023): cites `GK2013AutomataRespectingIntervals` once (`main.tex` L90) for congruence-based upper bounds on reset words; `0` hits on `IR` membership complexity.
5. **`arXiv:2201.05075`** (Bondar–Casas–Volkov, *Completely reachable automata*, *IJFCS 2023*): cites `GrechK13a` once (`main` L214) for Černý conjecture bounds; `0` hits on `IR` membership complexity.

## Full Gate 3 Checks Executed

- **Local watch snapshots (`tools/novelty_grep.py`):** `0` lines across `0/278` files for `"1407.5068" "1207.2556" "interval-respecting" "dmtcs.619" "22360-5_23"`.
- **`tools/isitsolved_watch.py`:** `'1407.5068'` → `{}`; `'1207.2556'` → `{}`.
- **Semantic Scholar (`S2`):**
  - `DOI:10.1007/978-3-319-22360-5_23/citations`: HTTP `200`, `4/4` (`next=None`) — `1910.01935` (+ dup), `1703.06356`, `LIPIcs.FUN.2022.14` (all cleared in Gate 2 / `AUDIT.md` §4).
  - `ARXIV:1207.2556/citations`: HTTP `200`, `32/32` (`next=None`) — all post-2021 entries: `2508.15655` (Volkov living list, cleared), `2307.01302` (scanned above), `2201.05075` (scanned above), `10.4213/rm10005` (Volkov *RMS 2022*, paywalled/disclosed).
- **OpenAlex (`OA`) single-work:**
  - `W1203745828` (`1407.5068` / *CIAA 2015*): `cited_by_count = 5` (`2025:1, 2022:2, 2020:1, 2018:1`).
  - `W1848705440` (`dmtcs.619`): `cited_by_count = 31` (`2026:2, 2025:2, 2023:2, ...`).
  - `W4285173356` (*CIAA 2022* Hoffmann, `10.1007/978-3-031-07469-1_18`): `cited_by_count = 2` (`2026:1, 2023:1`; constrained synchronization).
- **Registries:**
  - HexagonMath (`HX`): `"respects intervals"` → `[]` (HTTP `200`).
  - GitHub (`GH`): `"1407.5068" OR "1207.2556"` → `0` repos, `0` issues (HTTP `200`).
  - HAL: `"1407.5068" OR "1207.2556"` → `numFound = 0` (HTTP `200`).
  - OEIS: `"interval-respecting"` → `A346528` (*Distance between first appearance and last appearance of n in A105224* — unrelated).
- **`search_web` (`4` queries):** Szykuła PhD thesis + `"intervals"`, Volkov *RMS 2022* (`"monotonic"` `"NP-complete"` / `"respects intervals"`), `"respecting intervals of a directed graph"` `2025`/`2026`, Hoffmann *CIAA 2022* — `0` prior resolutions found. *(Note: `arXiv:2204.02180` is an unrelated physics paper.)*
- **arXiv `Comments:` metadata:** verified clean in Gate 2 (`watch-1`) and `AUDIT.md` §1 (`1407.5068v3`, `1207.2556v1`).

## Disclosures / Residuals (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:` HTTP `429`** (daily cap until `~2026-12-21T04:40Z`): queue `W1203745828[5]` and `W1848705440[31, 2026:2]` in `watch/quota.txt` for post-reset enumeration (specifically to identify the second 2026 citer of `W1848705440` besides `2508.15655`).
- **Rate-limited / unavailable endpoints:** CrossRef `429` on both DOIs; Zenodo socket timeout (`-1`); Figshare `404` on `/v2/articles/search` query; inherited arXiv synonym query timeout (`watch-1` / `AUDIT.md` §4); DBLP non-JSON.
- **Paywalled / unread VoRs:** Springer *CIAA 2015* VoR (`10.1007/978-3-319-22360-5_23`), *CIAA 2022* (`10.1007/978-3-031-07469-1_18`), Grech–Kisielewicz *DAM 2020* (`10.1016/j.dam.2020.04.029`, title = road colored digraphs), Volkov *RMS 2022* (`10.4213/rm10005e`), Szykuła PhD thesis (Wrocław), *JCSS 2020* VoR (covered via `1704.08233` above).
