# Gate 2 Novelty Check — `chatterjee-csl2013.181-cost-parity-finite-memory`

- **Reviewer:** `watch-4` (independent; excluded from Gate 3 on this target)
- **Checked (UTC):** `2026-12-24T10:18Z–10:22:30Z`
- **Verdict:** **PASS** (0 prior resolutions of finite-memory winning strategies for `CostParity(c)` over general/countable infinite arenas found)
- **Flag for Gate 3:** Confirm `PROOF.md` cleanly distinguishes `CostParity(c)` (path-dependent bound, matching `CSL 2013` / `FSTTCS 2012` [23], called *"parity games with costs"* in `LMCS 2014`) from uniform-bound `BndCostParity` (equivalent on finite arenas per `1207.0663`, where Eve is positional `|M|=1`, vs. infinite arenas where this target establishes `|M| <= d/2 + 1`).

## Verbatim VoR & License Verification
- **Source PDF read directly:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol023-csl2013/LIPIcs.CSL.2013.181/LIPIcs.CSL.2013.181.pdf` (16 pp., pp. 181–196).
- **License & DOI (p. 1):** `CC-BY` (Creative Commons License CC-BY), DOI `10.4230/LIPIcs.CSL.2013.181`, *CSL 2013*, pp. 181–196, Schloss Dagstuhl – LIPIcs.
- **Exact quote (Conclusion, p. 194):**
  > "First, the strategy complexity over general infinite arenas; we proved that finite-memory winning strategies exist for finitary parity games. It remains open to extend this to cost-parity games [23]."
- Ref. [23] verified on p. 195: Fijalkow & Zimmermann, *"Cost-parity and cost-streett games"*, *FSTTCS 2012*, pp. 124–135.

## Local Dedup
- `ls targets/` matching `chatterjee|cost-par|cost.*buch|finitary|streett|rabin|muller|buchi`: 0 duplicates.
- `tools/novelty_grep.py "1301.2661" "CSL.2013.181" "cost-parity" "cost parity" "CostParity" "CostBüchi" "Zimmermann" "Fijalkow"`: 35 lines across 20/584 files — all unrelated mentions of Zimmermann / Fijalkow.

## Citation Graph
- **OpenAlex:** **SKIPPED** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`, `HTTP 200`, `CorpusId: 798844`):** Fetched **`19/19`** citers for both `DOI:10.4230/LIPIcs.CSL.2013.181` and `ARXIV:1301.2661` (merged). Key citers:
  - Ohlmann `LICS 2022` (`2205.04309`), Bouyer–Casares–Randour–Vandenhove `LMCS 2024` (`2205.01365`), Bouyer–Randour–Vandenhove `TheoretiCS 2024` (`2110.01276`), Schewe–Weinert–Zimmermann `LMCS 2019` (`1804.06168`), Bruyère–Hautem–Randour `EPTCS 226.10` (`1606.01831`), Weinert–Zimmermann `LMCS 2017` (`1604.05543`), Fijalkow–Zimmermann `LMCS 2014` (`1207.0663`), Chatterjee–Doyen–Randour–Raskin `I&C 2015` (`1302.4248`), Filiot–le Court `CONCUR 2022` (`LIPIcs.CONCUR.2022.21`), Fijalkow–Maubert–Murano–Rubin `CSL 2018` (`LIPIcs.CSL.2018.23`), Lang `FoSSaCS 2014`, Halava et al. (`LATA 2015`, `I&C 2017`), Ong `LICS 2015`, Parys `FLOPS 2014`, Wu et al. `IJCAI 2020`, Exibard–Filiot–Khalimov 2021, Leßenich 2014.
  - `S2` subsequently returned `HTTP 429` on `DOI:10.2168/LMCS-10(2:14)2014`; stopped immediately without retrying.
- **OpenCitations v2 (`OCv2`) hop-1:** `10` citing works for `10.4230/LIPIcs.CSL.2013.181` (`0` for `10.48550/arXiv.1301.2661`), including 3 not returned by S2 (`CONCUR.2022.20`, `TheoretiCS.23.3`, `STACS.2022.16`).
- **OCv2 hop-2:** `LMCS-10(2:14)2014` (`20`), `LMCS-20(3:19)2024` (`4`), `CONCUR.2022.20` (`13`), `CONCUR.2022.21` (`1`), `STACS.2022.16` (`22`), `TheoretiCS.23.3` (`13`), `LMCS-13(3:29)2017` (`6`), `EPTCS.226.10` (`24`), `TIME.2017.6` (`0`).
- **arXiv `.tex`/`.bbl` e-print scans (`15` papers):**
  - `1207.0663` (Fijalkow–Zimmermann *LMCS 2014*): cites `[CF13]` solely to note equivalence of uniform cost-parity and path-dependent parity-with-costs on *finite* arenas; does not solve infinite arenas.
  - `1604.05543` (Weinert–Zimmermann *LMCS 2017*): defines arenas as finite directed graphs; cites `CF13arxiv` only for a linear memory lower bound on optimal strategies on finite arenas.
  - `1804.06168` (Schewe–Weinert–Zimmermann *LMCS 2019*): defines arenas as finite directed graphs.
  - **CLEAN (0 hits for `cost-parity`/`1301.2661`):** `2205.04309`, `2205.01365`, `2110.01276`, `1606.01831`, `2304.11563`, `2210.09924`, `2509.04129`, `2104.05262`, `2309.17022`, `2502.05840` (mentions finitary $\omega$-regular only), `2109.08322`, `2209.12044`, and `2009.11638` (weighted limit games, notes infinite arenas as future work).
- **arXiv metadata batch:** `2212.12024`, `1704.08887`, `2407.18090`, `2508.15402`, `2602.09896`, `2201.10825`, `2506.14544` — all `cost-parity=False`.
- **DOI title checks:** `10.46298/lmcs-21(2:19)2025` (*Stochastic Window Mean-Payoff Games*), `10.46298/lmcs-21(1:28)2025` (*Characterising memory in infinite games*, arXiv `2209.12044`/`2502.05840`, both clean), `10.46298/theoretics.26.5` (*Positional $\omega$-regular languages*), `10.4204/eptcs.326.8` (`2009.11638`), `10.4204/eptcs.346.15` (`2109.08322`).

## Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1301.2661"` (`0`), `"CSL.2013.181"` (`0`), `"cost-parity"` / `"cost parity"` (`3` outclaims, `40` reports — all unrelated: AC⁰, integer mult, LPN, cubes, dice), `"CostBüchi"` (`0`), `"finitary parity"` (`0`).
- **`lefttosolve.com`:** `/api/v1/problems?q=cost-parity` (`404`, SPA); `search_web` `site:lefttosolve.com "cost-parity" OR "cost parity" OR "finitary parity"` (`0` hits).
- **`hexagonmath.org`:** `/api/v1/works?q={cost-parity,finitary parity,cost parity game}&limit=10` (`0/0/0`); `search_web` `site:hexagonmath.org` hits unrelated Boolean-network/cube-parity papers.
- **`figshare` (POST JSON):** `"cost-parity game"`, `"1301.2661"`, `"CSL.2013.181"` — unrelated Collatz/muscle/remote-sensing hits only.
- **`zenodo`:** `q="1301.2661" OR "CSL.2013.181"` (`0`), `q="cost-parity" OR "cost parity"` (`38`, economics/EV/energy), exact `"cost-parity games" OR "CostParity" OR "cost-parity arena"` (economics).
- **`datacite`:** `query="1301.2661" OR "CSL.2013.181"` (`0`), exact `"cost-parity games" OR "CostParity" OR "cost-parity arena"` returned `10.5287/ora-9g6zyopoq` (Vanden Boom 2012 thesis, predates CSL 2013), `10.4230/lipics.fsttcs.2012.124`, and `10.4230/lipics.time.2017.6` (Bozzelli–Murano–Perelli–Sorrentino, finite hierarchical systems, `PSPACE-complete`).
- **`hal` (`api.archives-ouvertes.fr`):** `"1301.2661" OR "CSL.2013.181"` (`2` — only Chatterjee–Fijalkow 2013), `("cost-parity" OR "cost parity") AND ...` (`3` — only Fijalkow–Zimmermann 2012/2014).
- **`GitHub` repos & issues:** `"cost-parity" "games" OR "CostParity"` (`5` repos, all unrelated), issues (`0` relevant).
- **`arXiv API`:** `all:"cost-parity" OR (all:"cost parity" AND all:"game")` (`11` entries; only `1207.0663v6` relevant).
- **`search_web`:** 6 targeted queries (`"cost-parity" ("infinite arenas"...)`, `"cost-parity games" (Zimmermann...)`, `"Cost-Parity and Cost-Streett"`, `"Infinite-state games with finitary conditions"`, `"Hierarchical Cost-Parity Games" TIME 2017`, `"cost-parity" "memoryless" ... "infinite arena"`, plus Ohlmann/Vandenhove/Kozachinskiy/Bouyer/Randour/Casares and Vanden Boom) — no settlement of infinite-arena cost-parity strategy complexity found.

## Disclosed Residuals
- `OpenAlex` skipped (`$0` daily budget until `2026-12-25T04:40Z`).
- `Crossref` returned `HTTP 429` (2 DOIs; stopped cleanly).
- `S2` returned `HTTP 429` on `DOI:10.2168/LMCS-10(2:14)2014` after `19/19` on `CSL.2013.181` (stopped cleanly).
- `DBLP` returned `HTTP 202` (bot gate — skipped).
- Unread cited/hop-2 works (not downloaded/paywalled or timeout): `LIPIcs.CONCUR.2022.21` (Filiot–le Court), `LIPIcs.CSL.2018.23` (Fijalkow et al.), `LIPIcs.TIME.2017.6` (abstract checked via DataCite only), `10.1016/j.ic.2026.105425` (Elsevier redirect), `10.1007/978-3-031-57228-9_3` (timeout), `10.1007/978-3-032-09524-4_3`, `10.1007/978-3-031-37706-8_5`, `10.1145/3661814.3662087`, `LIPIcs.ICALP.2023.118`, `10.46298/theoretics.24.12`, `LIPIcs.STACS.2024.54`, `LIPIcs.FSTTCS.2022.3`, `LIPIcs.ICALP.2025.149`, `LIPIcs.CSL.2025.22`, `10.46298/theoretics.26.5` (title only), `CorpusId:239010026`, `CorpusId:42982184`, `10.1007/978-3-642-54830-7_13`, `10.1016/j.ic.2017.05.001`, `10.1016/j.ic.2015.03.010` (`1302.4248`).
