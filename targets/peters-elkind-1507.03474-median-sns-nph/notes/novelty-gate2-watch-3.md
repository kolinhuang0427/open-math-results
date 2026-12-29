# Gate 2 Novelty Receipt — `targets/peters-elkind-1507.03474-median-sns-nph`

- **Checked UTC:** `2026-12-23T14:16:34Z` – `2026-12-23T14:18:00Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior proofs establishing `NP`-hardness of `SNS`-existence (strong Nash stability, Karakaya 2011) for cardinal Median hedonic games on `S` (`arXiv:1507.03474v1` & published *IJCAI 2015* Table 1 `Median` / `SNS` = blank) found across any checked venue.

## Sources & Exact Queries Checked

1. **Published *IJCAI 2015* VoR PDF verified directly:** Downloaded & read all 7 pages of `https://dominik-peters.de/publications/simple-causes.pdf` (`200,576B`):
   - **Table 1 (p. 1), `Median` row:** `SNS` = blank (open), `SCR` = `NP-h.`, `CR` = `NP-h.`, `NS` = blank (open), `IS` = blank (open) — matches `arXiv:1507.03474v1` `ResultsTable.tex` L48 verbatim! *(Retroactively confirms `peters-elkind-1507.03474-median-ns-npc`'s VoR too.)*
   - **Remark I (p. 3):** confirms `SNS-EXISTENCE` is `NP`-hard under Theorem 1 plus `{1-1}`-toxicity (strengthened from weak `{1-1}`-toxicity).
   - **Median Games (p. 6):** only notes `J0,5K`-utilities satisfy Theorem 3 (and `S\{i}` satisfies Theorems 1 & 2); never checks `{1-1}`-toxicity for `SNS` on `S`.
2. **Local repo duplicate check:** `targets/` (`peters-elkind-1507.03474-median-ns-npc` is a distinct cell: `NS`), `RESULTS.md` -> `0` hits.
3. **`tools/novelty_grep.py`:** `"strictly Nash" "strict Nash" "SNS" "median" "1507.03474"` (`51` unrelated lines across `32/504` files — CSlib median timings, Hexagon $k$-median, Lyon's gamma median, etc.).
4. **`tools/isitsolved_watch.py query`:** `"1507.03474"` -> `{}`.
5. **Crossref (`HTTP 200`):** `"strictly Nash stable median hedonic games"` (top 5: `10.1613/jair.1.17157` skill games, `jair.1.11211` FHG, `kr.2026/23` Boolean, `ipl.2012.08.016` 0/1-additive, `s10472-015-9461-y` wonderfully stable — all distinct).
6. **arXiv (`tools/arxiv_fetch.py`, `HTTP 200`):** `all:"hedonic" AND all:"strictly Nash" AND all:"median"` (`0`), `all:"hedonic" AND all:"SNS" AND all:"median"` (`0`), `all:"median" AND all:"hedonic" AND all:"social"` (`0`).
7. **DataCite (`curl -g`):** `median+hedonic+SNS` (`0`), `strictly+Nash+median+hedonic` (timed out at 12s).
8. **Figshare / HAL (`HTTP 200`):** `"strictly Nash" "median" "hedonic"` (`0`/`0`), `"SNS" "median" "hedonic"` (`0`/`0`).
9. **GitHub REST Search:** `issues "strictly Nash" "median" "hedonic"` (`0`), `issues "SNS" "median" "hedonic"` (`2`: `ZitaSaMartins/scidata-studio#3`, `Ekeany/Boruta-Shap#111`, unrelated).
10. **`search_web` (`3` queries):** `strictly Nash/SNS median hedonic`, `Simple Causes of Complexity SNS median site:ijcai.org OR site:dominik-peters.de`, `median games social hedonic SNS/IS/NS` -> **`0` post-2015 hits**. *(Plus inherited `#215` checks: `ZN`/`mathdiscoveries` `0` hits for `1507.03474`, `OCv2=0` for `10.48550/arxiv.1507.03474`.)*

## Disclosed Residuals (Must Check at Gate 3)

- **Citation graph gap (HIGH PRIORITY for G3):** `IJCAI 2015` has no Crossref DOI and `OCv2=0` for `10.48550/arxiv.1507.03474`; `OA 429` (`~2026-12-24T04:40Z`) & `S2 429` prevented expanding `1507.03474` citing papers! Gate 3 **must** expand `S2`/`OA` citers of *Simple Causes of Complexity in Hedonic Games* (and check Dominik Peters's 2018 Oxford DPhil thesis) once unthrottled.
- **Note on `proof` check for G1:** verify the exact `{1,1}`-toxicity remark (Remark I of IJCAI'15 PDF matches `PROOF.md`'s exact argument — also note `"strong Nash stability"` vs `"strongly Nash stable"` is minor terminology consistency).
- **DataCite** 1 timeout (`strictly+Nash+median+hedonic`); **`GH code 401`**; **`DBLP` PoW**; `IJCAI` PDF URL `Papers/161.pdf` was a different paper (correct VoR retrieved from `dominik-peters.de/publications/simple-causes.pdf`).
