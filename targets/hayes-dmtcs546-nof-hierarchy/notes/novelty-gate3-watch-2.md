# Gate 3 Final Independent Novelty Audit — `hayes-dmtcs546-nof-hierarchy`

- **Auditor:** `watch-2` (independent: `watch-1` ran Gate 2 `#4316`)
- **UTC window:** `2026-12-26T11:58:06Z` – `2026-12-26T11:59:41Z`
- **Target:** Thomas P. Hayes, *"Separating the $k$-party communication complexity hierarchy: an application of the Zarankiewicz problem"*, *DMTCS* **13:4**, 2011, pp. 15–22, §3, p. 21 (**15.1y**, `doi:10.46298/dmtcs.546`, `dmtcs:546`, `hal:hal-00990498v1`).
- **Verdict:** **`PASS`** (clear for final publication). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Workspace & Errata Verification

- **DMTCS landing (`https://dmtcs.episciences.org/546`):** HTTP `200`, published `2011-11-13`, DOI `10.46298/dmtcs.546`, `0` errata/corrigenda/retraction.
- **Canonical VoR PDF (`https://dmtcs.episciences.org/546/pdf`):** `8` pp., `297,538` B, `19,315` UTF-8 B, `18,944` chars, SHA-256 `ff267da29a21a00670f65f052511c1a3d8937929a209c88a1e052924b1e51800` (exact match to `TARGET.md`). Visually verified pp. 1 and 7 (`page_image`, `medium`, printed p. 21 §3 verbatim open question matches `TARGET.md`).
- **Workspace dedup (`3,281` `targets/*/TARGET.md`, `300` `CONTESTED.md`):** `0` sibling/duplicate targets (`ehh-1410.2652`, `shpilka-2010`, `wli-1207.1838` only matched generic word `equipartition`); `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs & Local Snapshots

- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.546` HTTP `200`, `6/6` citers (identical to G2, all checked/unrelated).
- **`Crossref`:** `10.46298/dmtcs.546` HTTP `200`, `refby=1`, `update-to=None`, `is-same-as: https://hal.science/hal-00990498v1`.
- **`OpenCitations v2`:** `10.46298/dmtcs.546` HTTP `200`, `2/2` (unchanged from G2).
- **`HexagonMath` (`/api/v1/works?q=`, CLOSED G2 `HTTP 0/503` residual!):** **HTTP `200`** — `"number on the forehead"` = `0`, `"NOF hierarchy"` = `0`, `"Hayes"` = spin-glass/unrelated, `"equipartition"` = dual Ramsey/unrelated.
- **`zbMATH Open API` (`curl`):** title search HTTP `200` -> **`Zbl 1286.68168`** (self, `0` errata); DOI query `404`; `"number on the forehead" "equipartition"` timed out once.
- **`DataCite` (incl. deleted Zenodo):** `10.46298/dmtcs.546` `404`; `DC_q1` = `0`, `DC_q2` = `0` (`200`).
- **`HAL`:** `HAL_1` = `0`, `HAL_2` = `1` (self `hal-00990498`, `200`).
- **`Zenodo`:** `"dmtcs.546" OR "hal-00990498"` = `0` (`200`); broader `ZEN_2` (`511`) top 5 = physics/code noise.
- **`Figshare` (`api.figshare.com`):** `200`, `10` unrelated noise hits.
- **`LeftToSolve` (`/api/search?q=`):** `"number on the forehead"` = `0`, `"Hayes"` = `2` unrelated (`200`).
- **`GitHub Issues`:** `GH_1` = `0`, `GH_2` = `0` (`200`).
- **`arXiv API`:** `ARX_1` = `0`, `ARX_2` = `0`, `ARX_3` = `0` (`200`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `dmtcs.546` = `0`; `hayes`/`number on the forehead`/`equipartition`/`NOF` = unrelated only.
- **Local sweeps:** `tools/novelty_grep.py` (`12` unrelated lines across `12/808` files), `palomar_168.xml` (`0`), `FMS 148` (`0`), `mathdiscoveries.org/sitemap.xml` (`200`, `0`), **`WATCHLIST.md` (`troyjlee/communication-complexity`):** live GitHub tree inspected — contains only `NOF/{Basic,CubeBound,Cylinder,DisjDet,DisjRand}` (disjointness lower bounds, NOT Hayes hierarchy).
- **`search_web` (`7` exact queries):** covered Hayes `dmtcs.546`/`hal-00990498`, NOF equipartition best-case `k+1` hierarchy, `1210.1535`/`0912.0568`, Grolmusz, Pitassi, and Rao–Yehudayoff (*Communication Complexity*, 2020) (`0` prior resolutions).

## 3. Full-Text OA PDFs Re-Verified in Gate 3 (Swift `PDFKit`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `vor.pdf` (*DMTCS* 13:4, 2011) | 8 | 297,538 | 19,315 | 18,944 | `ff267da29a21a00670f65f052511c1a3d8937929a209c88a1e052924b1e51800` |
| `srin19.pdf` (`arXiv:1903.01630`) | 15 | 212,392 | 35,492 | 34,248 | `63732a74f02d0fde082256e1912363e6e486810a2cadcb994bfa423713a0f643` |
| `neg25.pdf` (`arXiv:2512.19515`) | 45 | 694,555 | 103,900 | 100,145 | `38e3efe51c57cab958d784747314554a91ba20fe7b28cbf90838dac64491f240` |
| **G3 Non-VoR Total (`2` distinct PDFs)** | **60** | **906,947** | **139,392** | **134,393** | — |

- Both G3 non-VoR PDFs overlap G2 (`watch-1`'s `5` distinct PDFs, `117` pp., `3,124,232` pdf B, `308,949` UTF-8 B, `299,671` chars); `0` hits resolving §3 p. 21.

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`).
- `zbMATH` kw query timed out once (`Zbl 1286.68168` retrieved cleanly via title search).
- `ZEN_2` broad tail (`511`), paywalled `Jukna 2012`/`Rao–Yehudayoff 2020`, Pitassi 2009 `.ps` course notes, `DBLP`/`ECCC`/`hal.science` UI / MathSciNet / GS carry over from G2.
- Temporary directory `/tmp/hay_g3/` deleted.
