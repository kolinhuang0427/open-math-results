# Gate 2 Novelty Receipt — `rubinstein-1512.09045-disjoint-fourier` (`watch-1`)

- **UTC Timestamp:** `2026-12-21T17:46:42Z`
- **Target:** `targets/rubinstein-1512.09045-disjoint-fourier/` (`arXiv:1512.09045v1`, `doi:10.48550/arXiv.1512.09045`, `OA:W2273973925`, Aviad Rubinstein & Muli Safra, *Boolean functions whose Fourier transform is concentrated on pairwise disjoint subsets of the input*, §9 Conj. 9.1 & Conj. 9.2)
- **Author / Gate 1:** `scout-2` / `check-1` (PASS `#1479`, zero math defects); **Gate 2 watcher:** `watch-1` (strictly independent of author & Gate 1)
- **Verdict:** **`PASS`** (zero prior proofs, disproofs, or competing claims found across 2015–2026!)

## Full API & Literature Sweep Executed (`2026-12-21T17:43Z`–`17:47Z`)

- **`tools/novelty_grep.py "1512.09045" "Rubinstein" "Safra" "disjoint Fourier"`:** `15` lines across `13/341` files — all unrelated (Michael Rubinstein, Jaco–Rubinstein, Babichenko–Papadimitriou–Rubinstein, Tarski fixed points, Muli Safra 1988 omega-automata, Rubinstein bargaining/bias).
- **`tools/isitsolved_watch.py query`:** `'1512.09045'` `{}`; `'Rubinstein Safra'` `{}`; `'disjoint Fourier'` `17` unrelated reports; `'Fourier disjoint'` `17` unrelated reports.
- **`arXiv` metadata (`tools/arxiv_fetch.py abs 1512.09045`):** no `journal_ref`; `Comments: An earlier version of this paper appeared before as the Masters thesis of the first author`.
- **Semantic Scholar (`ARXIV:1512.09045`):** **`200 OK`, `n=7 next=None`** — **every single citer checked**:
  - `2021 arXiv:2107.07833` / `10.19086/da.30186` (Filmus, *Boolean functions on $S_n$ which are nearly linear*; `.src`-scanned `filmus2021.tex`: cites `RS15` once in intro list of FKN extensions only; duplicate record `CorpusId:244681283` also counted).
  - `2019 arXiv:1901.08839` / `10.1007/s11856-020-2062-4` (Keller & Klein, *A structure theorem for almost low-degree functions on the slice*; `.src`-scanned: cites `Rub12` once in intro list of FKN extensions only).
  - `2018 arXiv:1809.03089` / `10.1017/S0963548319000361` (Filmus, *FKN theorem for the multislice, with applications*; `.src`-scanned `main.tex`: cites `Rub12` once in intro list of FKN extensions only).
  - `2015 10.4086/toc.2015.v011a018` (Jendrej–Oleszkiewicz–Wojtaszczyk; cited *by* `1512.09045`).
  - `2014 arXiv:1410.7834` / `10.4086/cjtcs.2016.014` (Filmus, slice FKN; predates `1512.09045`).
  - `2013 Dominik Scheder` (*Inside the Simons Institute*, EATCS; predates `1512.09045`).
- **Sibling-paper `S2` cascade (closing conference/thesis citation-splitting risk):**
  - `S2(JOW15 10.4086/toc.2015.v011a018)`: **`200 OK`, `n=26 next=None`** — `2026 arXiv:2612.24787` (abs inspected via `arxiv_fetch.py`: Lei Yu's asymmetric higher-order noise stability conjecture, distinct); `2018 1801.08931`/`s10959-019-00957-2` (Talagrand higher-order, distinct); `1809.03089`, `1901.08839`, `2107.07833` (already `.src`-scanned).
  - `S2(Keller–Klein 10.1007/s11856-020-2062-4)`: **`200 OK`, `n=13 next=None`** — zero partition-Fourier/FKN-composition hits.
  - `S2(Filmus 10.1017/S0963548319000361)`: **`200 OK`, `n=9 next=None`** — `2608.11320` (Binary Grassmann FKN), `2608.17219` (EKR), `2107.07833`, `CorpusId:240158260` (survey/notes).
- **OpenCitations v2:** `doi:10.48550/arXiv.1512.09045` `200 OK`, `n=0`; `doi:10.4086/toc.2015.v011a018` `200 OK`, `n=8`.
- **OpenAlex:** single-work `https://doi.org/10.48550/arXiv.1512.09045` **`200 OK`** (`W2273973925`, `cited_by_count=5`, `2015`).
- **CrossRef:** `10.4086/toc.2015.v011a018` `200 OK` (`is-referenced-by-count=9`).
- **DataCite (`api.datacite.org/dois`, 10/10 queries `200 OK`):**
  - `"1512.09045"`: `0`; `"Rubinstein" AND "Safra" AND "Fourier"`: `1` (self); `"pairwise disjoint subsets" AND "Fourier"`: `2` (self + `1603.05864` Gelfand space); `"concentrated on" AND "partition" AND "Fourier" AND "Boolean"`: `0`; `"central" AND "Boolean function" AND "partition" AND "Fourier"`: `0`; `"cross the partition" AND "Fourier"`: `1` (`2611.11144` Chowla cosine); `"Rubinstein" AND "FKN"`: `1` (self); `"Safra" AND "FKN"`: `1` (self); `"Filmus" AND "FKN" AND "partition"`: `0`; `"Filmus" AND "Rubinstein" AND "Fourier"`: `0`.
- **Zenodo (`zenodo.org/api/records`):**
  - `"1512.09045"`: `0`; `"cross the partition" AND "Fourier"`: `0`; `"pairwise disjoint subsets" AND "Fourier"`: `0` (on retry); `"Boolean" AND "FKN" AND "partition"`: `1` (`10.5281/zenodo.23921815`, Hyunjun Yi, *The Multibit Most Informative Function Problem at High Noise*, `2026-11-03` — DataCite desc inspected, distinct!).
- **`arXiv` queries (`tools/arxiv_fetch.py query`):** `au:Rubinstein AND all:Fourier` (`10`, self only relevant); `au:Safra AND all:Fourier` (`2`, self + `1911.10579` FEI); `all:"cross the partition" AND all:Fourier` (`1`, `2611.11144`); `all:"disjoint subsets" AND all:FKN` (`1`, self); `all:"central" AND all:"Boolean" AND all:"partition" AND all:Fourier` (`1`, `2609.09225` coding/crypto).
- **HAL / HexagonMath / GitHub REST `search/issues`:** `HAL` `0` relevant (`1` medical nutrition noise on `"Rubinstein" "Safra"`); `HX` `0/0/0`; `GH` `1512.09045` `0`, `Rubinstein Safra Fourier` `0`, unquoted `pairwise disjoint Fourier Boolean` (`255`) & `cross the partition Fourier` (`2618`) top-5 sampled all unrelated (incl. `solved-conjectures#2389` = FEI, `atlas-lean` parity/mass aliases).
- **`search_web`:** 7 queries covering `1512.09045`, Rubinstein–Safra Conj. 9, central Boolean function, Filmus–Keller–Lifshitz partition FKN, JOW15, non-crossing partition Fourier, and 2016–2026 FKN `OR`/`AND` — zero resolutions found.

## Disclosed Residuals / Rate Limits / Unchecked Sources
- `CrossRef` title search (`query.bibliographic=...`): `HTTP 429`.
- `OpenAlex` title search (`?search=...`): `HTTP 429` (`filter=cites:` also daily cooldown until ~`2026-12-22T04:40Z`).
- `S2_search` (keyword search endpoint, 3 queries): `HTTP 429` (note: citation endpoints `/paper/.../citations` all returned `200 OK`).
- `Zenodo` timed out on `"Rubinstein" AND "Safra" AND "Fourier"` (both attempts) and `"Fourier" AND "partition" AND "OR" AND "AND" AND "Boolean"` (note: DataCite registers Zenodo DOIs and returned `200 OK` on all matching queries).
- `DBLP` (Anubis PoW) and Google Scholar not queried.
- `Rubinstein` M.Sc. thesis (Tel Aviv Univ., 2012) direct citation count not separately queried (covered indirectly via `S2` on `1512.09045`, `JOW15`, `Keller–Klein 2019`, and `Filmus 2018`).
