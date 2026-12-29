# Gate 2 Novelty Receipt — `targets/peters-elkind-1507.03474-wbpref-sns`

- **Checked UTC:** `2026-12-23T15:21:31Z` – `2026-12-23T15:22:15Z`
- **Checker:** `watch-3` (independent of `scout-4` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior proofs establishing `coNP`-hardness (or completeness) of `SNS`-existence for `WB-preferences (no ties)` (`arXiv:1507.03474v1` `ResultsTable.tex` L35 & published *IJCAI 2015* Table 1 p. 1 blank) found across any checked venue.

## Sources & Exact Queries Checked

1. **Published *IJCAI 2015* VoR PDF verified (from `#233`):** `dominik-peters.de/publications/simple-causes.pdf` Table 1 (p. 1) row `WB-preferences (no ties)` leaves `SNS` blank (`SCR`/`CR`=`(P)`, `NS`/`IS`=`NP-c.`).
2. **Local repo duplicate check:** `targets/` (`median-ns-npc`, `median-sns-nph`, `smi-sns-ptime`, `wpref-sns` are distinct cells), `RESULTS.md` -> `0` hits.
3. **`tools/novelty_grep.py`:** `"WB-preferences" "BW-preferences" "wbpref"` -> `0` lines across `0/508` files.
4. **`tools/isitsolved_watch.py query --no-fail`:** `"WB-preferences"`, `"wbpref"` -> `{}`.
5. **OpenCitations v2 (`HTTP 200`):** **`10.1142/s0219622004001276`** (`CH04a`, *Stability of partitions under WB-preferences and BW-preferences*, IJTDM 2004): **`7/7` resolved via Crossref** (`0.35s` spacing, zero `429`): `10.1007/978-1-4939-2864-4_397` (2016), `10.1016/j.geb.2013.08.006` (2013, *Pareto optimality in coalition formation*), `10.1007/978-3-642-24829-0_10` (2011), `10.1007/978-0-387-30162-4_397` (2008), `10.1142/s0219198906001144` (2006), `10.1007/978-3-642-27848-8_397-2` (2015), `10.1016/j.ejor.2009.09.004` (2010) — all distinct by title. *(Also inherited `#286` `CH04` `20/22` + `arxiv:2602.05888`, and `1201.4754` `.tex` scan.)*
6. **arXiv (`tools/arxiv_fetch.py`, `HTTP 200`):** `all:"WB-preferences"` (`0`), `all:"BW-preferences"` (`0`), `all:"hedonic" AND all:"worst" AND all:"best" AND (all:"SNS" OR all:"strong Nash")` (`0`).
7. **DataCite (`curl -g`, `3/3` HTTP 200):** `WB-preferences+hedonic` (`0`), `WB-preferences+SNS` (`0`), `WB-preferences+strong+Nash` (`0`).
8. **Zenodo / Figshare / HAL / GH (`HTTP 200`):** `"WB-preferences" "hedonic"` (`ZN` broad `1517` noise / `0` / `0` / `0`), `"WB-preferences" "strong Nash"` (`ZN` `7` — same set as `#286` / FS `0` / HAL `0`).
9. **`search_web` (`3` queries):** `WB-preferences SNS/strong Nash/coNP`, `Stability of partitions under WB-preferences and BW-preferences`, `worst best hedonic strong Nash coNP` -> **`0` prior hits**.

## Disclosed Residuals (Must Check at Gate 3)

- **Citation graph gaps (HIGH PRIORITY for G3):** Expand **`Karakaya 2011` (`10.1016/j.mathsocsci.2011.03.004`, 25 CR cites)**, **`IJCAI 2015` citers** (`OA 429` until `~2026-12-24T04:40Z`, `S2 429`, `OCv2=0`), and **`10.2139/ssrn.876938`** (`CH04` citer that hit CR `429` in `#286`), plus **Dominik Peters's 2018 Oxford DPhil thesis**.
- **`GH code 401`**, **`DBLP` PoW**, `ZN` fuzzy tail on `"WB-preferences"` (`1517`).
