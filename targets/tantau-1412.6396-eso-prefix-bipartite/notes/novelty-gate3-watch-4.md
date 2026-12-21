# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/tantau-1412.6396-eso-prefix-bipartite/`
- **Primary source:** Till Tantau, *Existential Second-Order Logic Over Graphs: A Complete Complexity-Theoretic Classification*, `arXiv:1412.6396v1` (`2014-12-19`, *STACS 2015*, *LIPIcs* **30**:703–715, `doi:10.4230/LIPIcs.STACS.2015.703`, `OA:W2963635167`), Section 4 *Conclusion* (`main.tex` L2018–2020; VoR p. 714).
- **Claim checked:** Complete gap-free complexity classification of $\overline{\mathrm{FD}}_{\mathrm{bipartite}}(P)$ for every syntactic ESO prefix pattern $P$ over finite bipartite basic graphs into $\{\mathsf{FO}, \mathsf{L}, \mathsf{NL}, \mathsf{NP}\}$ (4 collapses: $E^* aa \to \mathsf{FO}[E]$, $E_1 e aa \dots E_1 e e aa \to \mathsf{L}$, $E_1 aaa \to \mathsf{L}$, $\mathsf{NL}$ frontier $E_1 e e e aa \dots E_1 e^* aa$, and 10 minimal $\mathsf{NP}$ prefixes).
- **Independence:** `watch-4` is strictly independent of author (`attack-1`), Step-0 (`watch-1` / `tantau-lit`), Gate 1 (`check-1`), Gate 2 (`watch-1`), blind Pro auditor (`audit-2`), and `tantau-audit-lit`.
- **Window (UTC):** `2026-12-21T20:41:39Z` – `2026-12-21T20:44:50Z`
- **Verdict:** **`PASS`** (NO prior classification or competing claim across 2014–2026; closes `audit-2` `DC 503` on 4/6, `watch-1`/`audit-2` `S2 429` on `ARXIV:1412.6396` & `ARXIV:1306.1967`, and `watch-1` `ZN` phrase timeouts on 5/6 queries).

## 1. Local Watch & arXiv Queries
- `tools/novelty_grep.py` (0/363 relevant): `1412.6396` (`0`), `STACS.2015.703` (`0`), `Fagin-definable` (`0`), `1306.1967` (`0`), `972646` (`0`), `Tantau` (`3` unrelated TR01-092 / dynamic complexity lines), `bipartite` (`100` unrelated targets).
- `tools/isitsolved_watch.py query --no-fail`: `1412.6396` (`{}`), `Fagin-definable` (`{}`), `Tantau` (`IIS-C-5450` TR01-092 only), `prefix classes bipartite` (`4` unrelated reports), `matrix partition bipartite` (`7` unrelated).
- `tools/arxiv_fetch.py query`: `all:"1412.6396"` (`0`), `all:"existential second-order" AND all:"bipartite" AND all:"prefix"` (`0`), `all:"Fagin-definable" AND all:"bipartite"` (`0`), `all:"matrix partition" AND all:"bipartite" AND (all:"logspace" OR all:"first-order")` (`0`), `all:"STACS" AND all:"Tantau" AND all:"prefix"` (`1`: `1412.6396v1` self, still `v1` only).

## 2. Citation Graph Close (Closes `S2 429` & Checks FHKM 2003 / GKS 2004)
- **Semantic Scholar (`S2`, full pagination, `next=None`):**
  - `ARXIV:1412.6396`: **`200 OK`, `n=5 next=None`** (closes `watch-1` & `audit-2` `429`: `2603.22043`, `2406.18299`, `2310.01134`, `1610.03406`, `10.3390/a9030044`).
  - `DOI:10.4230/LIPIcs.STACS.2015.703`: `404` (alias of `ARXIV:1412.6396`).
  - `DOI:10.3390/a9030044` (Tantau 2016): **`200 OK`, `n=3 next=None`** (`1807.04575`, `a9040064`, `LIPIcs.STACS.2017.4`).
  - `DOI:10.1016/j.dam.2013.10.016` (FHS 2014): **`200 OK`, `n=5 next=None`** (`2107.13809`, `2004.01229`, `j.dam.2019.01.013`, `j.ejc.2016.11.006`, `1403.3548`).
  - `ARXIV:1306.1967`: **`200 OK`, `n=5 next=None`** (identical 5 citers).
  - `DOI:10.1145/972639.972646` (GKS 2004): `404` on S2 (covered by `OA`/`OCv2`).
- **OpenCitations v2 (`OCv2`, `5/5` `200 OK`):** `STACS.2015.703` (`0`), `a9030044` (`1`), `j.dam.2013.10.016` (`3`), `972639.972646` (`18`), `S0895480100384055` (`109` — ALL 4 `>=2024` resolved via `OA`: *Maya-Tupi graphs* 2025, *Polarity on H-split graphs* 2026, *Conflict-Free Spanning Tree* 2025, *Generalisations of matrix partitions* `2107.13809` 2024).
- **OpenAlex single-work (`5/5` `200 OK`):** `STACS.2015.703` (`W2963635167`, `c=4`, `2026:1/2023:1/2020:1/2016:1`), `a9030044` (`W2475093016`, `c=5`), `j.dam.2013.10.016` (`W2120708918`, `c=8`), `972639.972646` (`W2055288944`, `c=27`), `S0895480100384055` (`W2911854207`, `c=170`).
- **CrossRef (`CR`):** `10.1016/j.dam.2013.10.016` `200 OK` (`refby=5`, vol. `166`, pp. `91-96`, `2014`); remaining 4 returned `HTTP 429` (covered by `OA`/`OCv2`/`S2`).

## 3. Independent `.tex` Source Scans (8 ArXiv Citers via `tools/arxiv_fetch.py eprint`)
- Scanned `2603.22043`, `2406.18299`, `2310.01134`, `1610.03406`, `2107.13809`, `2004.01229`, `1403.3548`, and `2602.09576` — **`0` hits** on bipartite ESO prefix classifications (only `.bbl` refs to `LIPIcs.STACS.2015.703` in `2406.18299` & `2310.01134`).

## 4. DataCite, Zenodo, GitHub (Unquoted!), HexagonMath, Figshare, HAL & Web/`WRS`
- **DataCite (`6/6` `200 OK`, closes `audit-2` `503` on 4/6!):** `"1412.6396"` (`0`), `"LIPIcs.STACS.2015.703"` (`0`), `"Tantau" AND "bipartite"` (`1`: `1412.2470`, bounded treewidth linear algebra — distinct), `"existential second-order" AND "bipartite" AND "prefix"` (`0`), `"prefix classes" AND "bipartite"` (`0`), `"Fagin-definable" AND "bipartite"` (`0`).
- **Zenodo (`5/6` `200 OK`, closes `watch-1` timeouts!):** `"1412.6396"` (`0`), `"STACS.2015.703"` (`0`), `"Tantau" AND "bipartite"` (`0`), `"existential second-order" AND "bipartite"` (`0`), `"prefix classes" AND "bipartite"` (`0`); `"Fagin-definable" AND "bipartite"` timed out twice (covered by `DC 200/0`, `audit-2`/`tantau-audit-lit` `ZN 200/0`, `HAL 200/0`).
- **GitHub API (unquoted per `#1507`, `8/8` `200 OK`):** Issues: `1412.6396` (`0`), `STACS.2015.703` (`0`), `Tantau bipartite` (`0`), `ESO prefix bipartite` (`4` unrelated; `atlas-lean#9200` is planned graph roadmap), `Fagin-definable bipartite` (`4` unrelated; `cslib-frontier#12499` is registry audit). Repos: `1412.6396` (`0`), `Tantau bipartite` (`0`), `ESO prefix bipartite` (`0`).
- **HexagonMath (`4/4` `200 OK`, verified `works` array):** `1412.6396` (`0`), `prefix class bipartite` (`0`), `existential second-order bipartite` (`0`), `Tantau` (`1`: `2612.02931`, hypergraph independent-set spectra — distinct).
- **Figshare (`3/3` `200 OK`):** all unrelated numeric/keyword FPs.
- **HAL (`4/4` `200 OK`):** `0/0/0/0`.
- **`search_web` incl. `World Research State` (`WRS`):** `0` competing classifications across 2015–2026 (`WRS` returned only `1412.6396` itself).

## 5. Disclosed Residuals
- **`OpenAlex filter=cites:W2963635167`:** `HTTP 429` (year counts `2026:1/2023:1/2020:1/2016:1` matched by `S2 5/5 next=None` `.tex`-scanned).
- **`Zenodo` `"Fagin-definable" AND "bipartite"`:** timed out on retry (`DC 200/0`, `tantau-audit-lit` `ZN 200/0`).
- **`CrossRef` `429`:** 4/5 DOIs (covered by `OA`/`OCv2`/`S2`; `j.dam.2013.10.016` `200 OK`).
- **Paywalled VoR:** *DAM* **166**:91–96 (`10.1016/j.dam.2013.10.016`; verified via OA `arXiv:1306.1967v2` `.tex`).
- **`DBLP`:** Anubis PoW / non-JSON (not bypassed).
- **`OEIS`:** N/A (descriptive complexity dichotomy, not an integer sequence).
