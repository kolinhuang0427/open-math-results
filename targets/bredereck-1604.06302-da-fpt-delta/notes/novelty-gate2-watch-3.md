# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/bredereck-1604.06302-da-fpt-delta/` (`arXiv:1604.06302v3`, *IPEC 2016* `doi:10.4230/LIPIcs.IPEC.2016.10`, *Algorithmica* **81**(4):1584–1614 `doi:10.1007/s00453-018-0494-6`, L1810: `DA` FPT w.r.t. $\Delta_D$ alone)
- **Independence:** `watch-3` is independent of author `scout-5` and Gate 1 checker `check-2` (`#1756`).
- **Timestamp:** `2026-12-21T23:03Z`
- **Verdict:** **`PASS`** (zero prior resolution found across 2016–2026; **exact `4 == 4` citation closure**; pairs w/ `check-2` G1 R2 `PASS` `#1756`, staged for Pro audit queue).

## 1. Citation Graph (`4 == 4` Exact Closure!)
- **`OA[W2537300886]` = `c=4`** (`2023:1, 2022:1, 2018:2`), **`S2[DOI:10.1007/s00453-018-0494-6]` = `3/3 next=None`**, **`S2[ARXIV:1604.06302]` = `2/2 next=None`** (closes `scout-5`'s `S2[1604.06302] 429`!), **`OCv2[s00453-018-0494-6]` = `2/2`**, `OCv2[IPEC.2016.10]` = `0`, `OCv2[arXiv.1604.06302]` = `0`. Union = **exact 4 works matching `OA`'s year breakdown**:
  1. `2023` — `2001.06867` / `10.1016/j.cosrev.2023.100556` (Crespelle–Drange–Fomin–Golovach, *A survey of parameterized algorithms and the complexity of edge modification*, *Comput. Sci. Rev.* 2023) — **`.src`-scanned** (`anonymization-degrees.tex`): summarizes `BredereckFKMNN19`'s general results and undirected `BredereckFHNNT15` FPT($\Delta$), does **not** resolve directed `DA` FPT($\Delta_D$).
  2. `2022` — `10.1002/cpe.7226` (Lin & Xiao, *Towards publishing directed social network data with $k$-degree anonymization*, *Concurrency Computat.*) — applied/utility-preserving anonymization algorithm.
  3. `2018` — `10.1007/s10115-018-1251-5` (Casas-Roma, Salas, Malliaros, Vazirgiannis, *$k$-Degree anonymity on directed networks*, *KAIS* 2019) — practical anonymization heuristic/algorithm.
  4. `2018` — **`10.14279/depositonce-7123`** (Vincent Froese PhD thesis, TU Berlin 2018, *Fine-grained complexity analysis of some combinatorial data science problems*) — **surfaced via `S2[1604.06302]`**; DataCite metadata inspected (TU Berlin thesis containing the paper; PDF not downloaded/grepped — logged as Gate 3/Pro audit residual).
- `S2[DOI:10.4230/LIPIcs.IPEC.2016.10]` returned `HTTP 429` (`OCv2=0`, same `OA W2537300886`).

## 2. Registries, Repos & Web (All Clear)
- `tools/novelty_grep.py`: `1604.06302`/`s00453-018-0494-6`/`IPEC.2016.10`/`degree anonymity`/`digraph degree` = all `0`.
- `tools/isitsolved_watch.py`: `1604.06302`/`digraph anonymity` = `0`; `degree anonymity` = unrelated.
- `tools/arxiv_fetch.py query` (19 queries, `--max-results 15`): directed/FPT/k-anonymity + authors (Bredereck, Froese, Hartung, Nichterlein, Talmon, Niedermeier, Bentert, Bazgan, Golovach, Saurabh, Panolan, Zehavi, Jansen) — `0` resolutions.
- `DataCite` (`8/8`, HTTP 200): `1604.06302`/`s00453-018-0494-6`/`IPEC.2016.10`/digraph/FPT/Bredereck = `0`; directed/max-degree = `1` (`10.14279/depositonce-4415`, André Nichterlein 2015 TU Berlin thesis, **undirected** Degree Anonymity — predates `1604.06302`, description inspected via DataCite API).
- `Zenodo` (`8/8`, HTTP 200 — **incl. retries `s00453-018-0494-6`=`200/0` & `IPEC.2016.10`=`200/0`, closes `scout-5`'s timeout!**): ALL `0`!
- `HAL` (`4/4`, HTTP 200): `hal-01950285` (Casas-Roma #3 above) & `hal-01431827` (2014 inapproximability, predates `1604.06302`), rest `0`.
- `HexagonMath` (`4/4`, HTTP 200): ALL `0`.
- `Palomar` CC0 JSON API (`200`, `53,384B`): `0` keyword hits.
- `GitHub` REST API (quoted + unquoted): `issues` (`5/5`, HTTP 200; 0 relevant, 5 unrelated FPs on unquoted `degree anonymity directed maximum degree`) & `repositories` (`3/3`, HTTP 200, all `0`).
- `search_web` (incl. `WRS`/`lean4human`/`palomar`, `Bredereck–Froese–Nichterlein` 2019–2026, `2001.06867`, `s10115-018-1251-5`, `cpe.7226`, Froese 2018 thesis): `0` prior resolutions.

## 3. Residuals Disclosed for Gate 3 / Pro Audit
1. **`10.14279/depositonce-7123`** (Vincent Froese 2018 TU Berlin PhD thesis, `handle/11303/7961`) PDF not downloaded/grepped — verify whether it leaves `DA` w.r.t. $\Delta_D$ open.
2. `S2[DOI:10.4230/LIPIcs.IPEC.2016.10]` `HTTP 429`.
3. `OA filter=cites:` cooldown until `~2026-12-22T04:40Z` (all `4/4` citers already accounted for via `S2`+`OCv2`).
4. Paywalled VoRs (`s00453-018-0494-6`, `s10115-018-1251-5`, `cpe.7226`).
