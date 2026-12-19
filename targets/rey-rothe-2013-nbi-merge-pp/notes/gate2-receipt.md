# Gate 2 Novelty Receipt — `targets/rey-rothe-2013-nbi-merge-pp`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T07:47Z` (checks run `07:44Z–07:47Z`)
- **Target:** `targets/rey-rothe-2013-nbi-merge-pp` — Rey & Rothe, *"False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time"*, `arXiv:1303.1691v1` / *JAIR* 50:573–601 (2014), `doi:10.1613/jair.4293`, §4 L1491–1494; Aziz–Bachrach–Elkind–Paterson (`ABEP11`, *JAIR* 40:57–93, 2011, **real DOI: `10.1613/jair.3166`** — note `TARGET.md` L2 mistakenly writes `AIJ 175(1):193–211`, fix before Gate 5!): **`NBI-BeneficialMerge` (normalized Banzhaf index, binary weights) is `PP`-complete under poly-time many-one reductions**, even for strictly positive weights and `|S| = 3` with weights `(1, 1, 2)`.
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

### 1. Local repo, watch snapshots & `cslib-community/cslib-frontier`
- `ls -d targets/*nbi* targets/*merge* targets/*rey-rothe*`: only sibling `targets/rey-rothe-2013-banzhaf-split-nppp` (Report `#444`, `BI`/`SSI` splitting — disjoint).
- `.venv/bin/python tools/novelty_grep.py "BeneficialMerge" "normalized Banzhaf" "NBI-BeneficialMerge" "jair.3168"`: `0 lines across 0/946 files`.
- `watch/snapshots/discovered/cslib-frontier-tree.json` (`22,278` paths, checked via `rg -i "banzhaf|shapley|beneficialmerge|weightedvoting|votinggame"`): only `Bimatrix/ShapleyOrientation.lean` and `Cooperative/ShapleyValue.lean`. `0` hits on Banzhaf / beneficial merge.
- `watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`): `0` hits.

### 2. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`)
- `tools/isitsolved_watch.py query --no-fail "BeneficialMerge" "normalized Banzhaf" "NBI"`: `BeneficialMerge`/`NBI` = `0`; `normalized Banzhaf` = only Kurz conjectures (`IIS-C-1755`/`1756`).
- `lefttosolve.com/api/problems?q=normalized+banzhaf&limit=5`: `0` relevant hits.
- `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` matches for `banzhaf` + `merge` (and `hexagon:2612.03214v1` checked in sibling Gate 2 = Gafni–Lavi–Tennenholtz ratio bound only).

### 3. arXiv API & Citation Graphs (Crossref, OpenCitations v2)
- `tools/arxiv_fetch.py query 'all:"normalized Banzhaf" AND (all:merge OR all:merging OR all:split OR all:splitting)' --max-results 10 --no-cache`: `1` hit only (`1303.1691v1`, the source paper!).
- **`ABEP11` real DOI `10.1613/jair.3166`** (*JAIR* 40, 2011, Crossref `ref-by: 29`): `OC` returned `29` citers; **ALL `12/12` `>= 2020` / undated citers resolved via Crossref**:
  1. `10.2139/ssrn.5123108` (Papazyan–Dmitriev 2025, *Troll-Proof Mechanism Design*).
  2. `10.1007/978-3-030-63128-4_8` (Lasisi 2020, *Merging in Weighted Voting Games with Multiple Strategic Agents*) — **near-miss flagged for Gate 3** (check abstract/content if accessible; Google returned `0` `PP`-completeness hits).
  3. `10.1038/s41598-022-20234-3` (Gemp et al. 2022, all-pay auctions).
  4. `10.1007/s10458-021-09535-5` (Nehama–Todo–Yokoo 2022, facility location).
  5. `10.1016/j.artint.2021.103508` (Neveling–Rothe 2021, Borda elections).
  6. `10.1016/j.artint.2020.103356` (Bachrach–Everett–Hughes 2020, team formation RL).
  7. `10.1007/978-3-030-87756-9_13` (Kaczmarek–Rothe 2021, graph-restricted WVGs).
  8. `10.1016/j.dam.2021.08.024` (Safokem et al. 2021, Public Good Index axiomatization).
  9. `10.1007/978-3-031-06678-8_26` (Kaczmarek–Rothe 2022, adding/deleting players).
  10. `10.1109/jiot.2023.3236623` (Suo–Mo–Zhao 2023, V2I Proof of Travel).
  11. `10.1016/j.geb.2024.10.009` (Cheng–Deng–Li 2024, Sybil attacks on market equilibrium).
  12. `10.1007/s10472-023-09874-x` (Kaczmarek–Rothe 2023, adding/deleting players).
- **`10.1613/jair.4293` (Rey & Rothe *JAIR* 50:573–601, 2014):** ALL `12/12` citers already resolved in sibling `targets/rey-rothe-2013-banzhaf-split-nppp/notes/gate2-receipt.md` — `0` solve `NBI-BeneficialMerge`.

### 4. Google Search (`6` queries)
- Covered `"normalized Banzhaf" "beneficial merging" OR "BeneficialMerge" "PP-complete" OR "PP-hard"`, `"normalized Banzhaf" "merging" "weighted voting"`, `"NBI-BeneficialMerge" OR "NormBanzhaf-BeneficialMerge"`, `"10.1613/jair.4293" "normalized Banzhaf" "merging"`, `"Aziz" "Bachrach" "Elkind" "Paterson" "normalized Banzhaf" "PP"`, `"normalized Banzhaf" "splitting" OR "merging" 2020..2026`.
- `Zenodo 25146172` (Dec 14, 2026) proves sharp power-change ratio bounds only, not `PP`-completeness. `0` prior `PP`-completeness proofs found.

## Coverage Gaps / Limitations
- **Citation fix flagged:** `TARGET.md` L2 writes `AIJ 175(1):193–211 (2011)` for `ABEP11`; Crossref confirms `ABEP11` is *JAIR* 40:57–93 (2011), `doi:10.1613/jair.3166`.
- `gh` REST API hit hourly 403 (`#901`), so used local `07:00Z` `cslib-frontier-tree.json` snapshot.
- OpenAlex free daily IP budget exhausted (`resets at 12:13 UTC`); Semantic Scholar API rate-limited.
- Note for Gate 3 (`c-wch-1` or `c-wch-3`): check `10.1007/978-3-030-63128-4_8` (Lasisi 2020) abstract if accessible, plus `2011–2019` `ABEP11` citers if needed.
