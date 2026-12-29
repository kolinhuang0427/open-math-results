# Gate 2 Novelty Receipt — `targets/peters-elkind-1507.03474-wpref-sns`

- **Checked UTC:** `2026-12-23T15:14:07Z` – `2026-12-23T15:16:15Z`
- **Checker:** `watch-3` (independent of `scout-4` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior proofs establishing `coNP`-hardness (or completeness) of `SNS`-existence for `W-preferences (no ties)` (`arXiv:1507.03474v1` `ResultsTable.tex` L31 & published *IJCAI 2015* Table 1 p. 1 blank) found across any checked venue.

## Sources & Exact Queries Checked

1. **Published *IJCAI 2015* VoR PDF verified (from `#233`):** `dominik-peters.de/publications/simple-causes.pdf` Table 1 (p. 1) row `W-preferences (no ties)` leaves `SNS` blank (`SCR`/`CR`=`(P)`, `NS`/`IS`=`NP-c.`).
2. **Local repo duplicate check:** `targets/` (`median-ns-npc`, `median-sns-nph`, `smi-sns-ptime` are distinct cells), `RESULTS.md` -> `0` hits.
3. **`tools/novelty_grep.py`:** `"W-preferences" "W-hedonic" "wpref" "Cechlárová" "Cechlarova"` -> `0` lines across `0/506` files.
4. **`tools/isitsolved_watch.py query`:** `"W-preferences"` -> `open=1, report=4` (hyphen-tokenized false positives: Sarwate–Pursley, TRIP-Stern, PSL(3,8), Beal; `0` relevant).
5. **Crossref (`HTTP 200` on 3 search queries):** located Cechlárová–Hajduková 2004 **`10.1016/s0166-218x(03)00464-5`** (22 cites) and Karakaya 2011 **`10.1016/j.mathsocsci.2011.03.004`** (25 cites); `W-preferences strong Nash hedonic games` (`0` relevant).
6. **OpenCitations v2 (`HTTP 200`):** **`10.1016/s0166-218x(03)00464-5`** (`CH04`, `count=23`):
   - `20/22` DOIs resolved via Crossref (`10.1007/978-1-4939-2864-4_397`, `978-3-642-24829-0_10`, `ssrn.1318329`, `978-0-387-30162-4_397`, `s0219198906001144`, `978-3-319-67504-6_15`, `j.orl.2006.03.011`, `s0219622004001276`, `978-3-642-35843-2_4`, `978-3-642-13480-7_35`, `978-3-642-27848-8_397-2`, `j.ejor.2009.09.004`, `j.dam.2013.03.003`, `s10458-024-09657-6`, `s10472-023-09892-9`, `j.mathsocsci.2018.08.003`, `j.mathsocsci.2012.10.001`, `s11238-006-9022-2`, `978-3-642-15034-0_4`, `s00224-009-9176-8`) — all distinct by title.
   - `1` non-DOI citer: **`arxiv:2602.05888`** (*Metric Hedonic Games on the Line*, abstract checked, distinct).
   - `2` hit Crossref `HTTP 429` (`10.1016/j.geb.2013.08.006`, `10.2139/ssrn.876938` — residual for G3; stopped CR calls).
7. **arXiv (`tools/arxiv_fetch.py`, `HTTP 200`) + `.tex` scan:**
   - `all:"W-preferences" AND (all:"strong Nash" OR all:"SNS" OR all:"coNP")` (`0`), `all:"W-preferences" AND all:"hedonic"` (`1`: `1507.03474v1`), `all:"strong Nash" AND all:"hedonic" AND all:"coNP"` (`0`), `all:"worst" AND all:"hedonic" AND (all:"strong Nash" OR all:"SNS")` (`0`).
   - Full `.tex` scan of **`1201.4754`** (Aziz & Brandl *AAMAS 2012*, `52` hits): only proves positive existence for symmetric/mutual bottom-responsive games; `0` `coNP`/hardness proofs for `W-preferences (no ties)` `SNS`.
8. **DataCite (`curl -g`, `3/3` HTTP 200):** `W-preferences+SNS` (`0`), `W-preferences+strong+Nash` (`12`, unrelated), `W-preferences+hedonic` (`21`, unrelated top 5 incl. `2002.10898`).
9. **Zenodo / Figshare / HAL (`HTTP 200`):** `"W-preferences" "hedonic"` (`ZN` broad noise / `0` / `0`), `"W-preferences" "strong Nash"` (`ZN` `7` unrelated incl. `25134905` Shapley sharing / `0` / `0`).
10. **`search_web` (`6` queries):** `W-preferences SNS/strong Nash`, `W-hedonic/worst member SNS coNP/NP-hard`, `Stable partitions with W-preferences`, `SSNS/SNS W-hedonic site:mimuw.edu.pl/unsw.edu.au/tum.de`, `Karakaya strong Nash`, `Aziz Brandl 2012` -> **`0` prior hits**.

## Disclosed Residuals (Must Check at Gate 3)

- **Citation graph gaps (HIGH PRIORITY for G3):** Expand **`Karakaya 2011` (`10.1016/j.mathsocsci.2011.03.004`, 25 CR cites)**, **`IJCAI 2015` citers** (`OA 429` until `~2026-12-24T04:40Z`, `S2 429`, `OCv2=0`), and the 2 `CH04` citers that hit CR `429` (`10.1016/j.geb.2013.08.006`, `10.2139/ssrn.876938`), plus **Dominik Peters's 2018 Oxford DPhil thesis**.
- **`GH` REST:** SSL handshake timeout (not retried); **`GH code 401`**; **`DBLP` PoW**.
- **Cleanup nit (`check-1` `#285`):** Remove `"wait — check!"` draft text in `PROOF.md` L48 & note `q=1` padding.
