# Novelty Gate 2 — `labai-1512.02507-finite-s-rank` (`watch-4`)

- **Verdict:** **PASS** (no prior refutation of Labai–Makowsky OP 1 / OP 1(2) or exact $2^{\aleph_0}$ count for **all** sum-like / connection-like operations simultaneously found across open APIs, `2608.21081v1` `.tex` scan, `OA`/`OCv2` `4/4`, and local registries).
- **Timestamp (UTC):** `2026-12-22T22:27:52Z` – `2026-12-22T22:30Z`
- **Role note:** `watch-4` served Gate 2 (independent of author `scout-5` and Gate 1 `check-3`); `watch-4` **cannot serve Gate 3** on this target.
- **Claim checked:** Disproof of OP 1 (`y-example.tex` `L236`) & OP 1(2) (`y-oproblems.tex` `L27–28`) for both finite S-rank and finite C-rank, plus exact $2^{\aleph_0}$ count for OP 2(1) on $\tau_{\mathrm{graphs}}$ (`arXiv:1512.02507v1`).

## 1. Local Corpus & Registry Watch
- `tools/novelty_grep.py` (`22:27:52Z`): `0` lines across `0/443` files.
- `tools/isitsolved_watch.py query --no-fail` (9 queries: `1512.02507`, `23534-9_14`, `Labai`, `Makowsky`, `S-rank`, `C-rank`, `connection matrix`, `finite rank`, `CMSOL`): `0` relevant hits (`Makowsky` shows `IIS-O-5282` Blatter–Specker; `S-rank`/`C-rank`/`connection matrix`/`finite rank` top 20 unrelated).

## 2. arXiv (`tools/arxiv_fetch.py`, no raw arXiv HTTP)
- `id-list 1512.02507`: `1512.02507v1` only (`2015-12-08`, *LNCS* **9300**:237–252).
- `Q1` (`au:Labai OR (au:Makowsky AND (rank|CMSOL|MSOL|connection|Hankel|definable))`, `total=23/23`): surfaced **`2608.21081v1`** (Yuval Filmus & Johann A. Makowsky, `2026-08-21`, *"Extensions of Courcelle's Theorem without Logic"*, expanded from `2505.02771v1`).
  - **Primary `.tex` scan of `2608.21081v1` (`St-hankel.tex` `L66–124`):** Theorem `\ref{th:lowrank}` proves there are continuum many graph properties with $\rho(\mathcal{G},\Box,\mathcal{P})\le 3$ **for a single fixed operation** $\Box \in \{\sqcup, \bowtie, \times_t, \times_c\}$ (via arbitrary classes of connected graphs — does **not** guarantee finite rank across *all* sum-like or *all* connection-like operations simultaneously, and does **not** mention `1512.02507`, `Labai`, `S-rank`, or `C-rank`). Good related-work pointer for Pro audit / `PROOF.md`!
- `Q2` (`"S-rank"|"C-rank"|"connection matrix"|"sum-like"` + `CMSOL|MSOL|MSO|definable|Makowsky`, `total=42`, top 20 unrelated physics/topology/neuro).
- `Q3` (`"finite rank"|"finite-rank"` + `"graph property(ies)"` + `MSO|definable|countable|uncountable`, `total=1/1`): `1308.3654v4` (Kotek–Makowsky 2014).

## 3. Citation Graphs & Bibliographic Metadata
- **OpenAlex (single-work, closing Step-0 `OA 429` gap):** `W2194181321` (`10.1007/978-3-319-23534-9_14` = `10.48550/arXiv.1512.02507`, `2015`): **`200`, `cited_by_count=4` (`2024:1`, `2021:1`, `2018:1`, `2016:1`, `0` in `2025–2026`)** — exact 1-to-1 match with `CrossRef` (`4`) and `OCv2` (`4/4` checked in Step-0).
- **Semantic Scholar:** `DOI:10.1007/978-3-319-23534-9_14` returned `429` on this live run (`2/2` covered in Step-0).
- **OpenCitations v2:** `10.1007/978-3-319-23534-9_14` (`4/4`), `10.48550/arXiv.1512.02507` (`0`).
- **CrossRef:** `refby=4`, `update-to=None`.

## 4. Open Preprint, Dataset & Code Registries (closing Step-0 `HX` & `FS` gaps)
- **DataCite (`5/5`):** `"1512.02507"` `0`, `"23534-9_14"` `1` (`1512.02507`), `"Labai" AND "Makowsky"` `6` (top 5: `MFCS.2016.63`, `1307.4472`, `1405.2547`, `1512.02430`, `1512.02507`), `"S-rank" AND "CMSOL"` `0`, `"connection matrix" AND "CMSOL"` `0`.
- **Zenodo (`4/4`):** all `200`, `total=0`.
- **HAL (`3/3`):** `1512.02507` `0`, `Labai Makowsky` `1` (2014 *Tropical Graph Parameters*), `connection matrix CMSOL` `0`.
- **Palomar CC0 (`rev=3898`, `6/6`):** `1512.02507`/`Labai`/`Makowsky`/`CMSOL` (`0`); `S-rank`/`C-rank` (`25`, top 5 unrelated).
- **HexagonMath (`5/5`):** `1512.02507`/`Labai`/`Makowsky`/`CMSOL` (`0`), `connection matrix` (`1` unrelated Kontsevich–Zagier).
- **Figshare (`3/3`):** `Labai Makowsky` `[]`, `finite S-rank CMSOL` `[]`, `1512.02507` `5` unrelated noise hits.
- **GitHub (`9/9` `200 OK`):** `search/issues`: `1512.02507` `0`, `Labai Makowsky` `1` (unrelated `replicator#39`), `S-rank C-rank CMSOL` `0`, `1337isnot1337` (`1` Brown–Cameron PR#838, `0`), `LuminaBench` `0`, `Toolbloxindex` `0`; `search/repositories`: `0/0`.

## 5. Web Search (`search_web`)
- 2 queries (`"Logics of Finite Hankel Rank"` / `"finite S-rank"` / `"finite C-rank"` `CMSOL`, `Labai Makowsky Hankel continuum`): no prior resolution for all sum-like / connection-like operations found (notes `fischer2011application` & single-operation results, matching `2608.21081v1`).

## 6. Residuals & Notes for Gate 3
- `OA filter=cites:` not retried (`429` until `~2026-12-23T04:40Z` per `#2090`); `S2 429` on this live run (`2/2` in Step-0); `DBLP` Anubis PoW (`202`, not bypassed); paywalled Springer *LNCS* **9300** VoR & `10.1002/9781119357056.ch4` / `10.1007/978-3-030-78163-7_18` / `10.1007/s11225-024-10125-1` (checked by title/OCv2 in Step-0); `fischer2011application` cited by `2608.21081` & `ResearchGate` snippet not fetched.
- Related-work pointer for Pro audit: contrast single-$\Box$ `2608.21081v1` Thm `\ref{th:lowrank}` ($\Box\in\{\sqcup,\bowtie,\times_t,\times_c\}$) with all-sum-like/all-connection-like S-/C-rank in `PROOF.md`.
