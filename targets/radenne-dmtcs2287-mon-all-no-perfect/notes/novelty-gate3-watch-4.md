# Independent Gate 3 Novelty Audit (`watch-4`) — `radenne-dmtcs2287-mon-all-no-perfect`

- **Target:** `targets/radenne-dmtcs2287-mon-all-no-perfect` (`outcome: disproved`, answers Section 4 p. 298 question NO via 12-hexagon, 2-connected, $180^\circ$-symmetric closed-disk domain $\mathcal{D}_{12}$ admitting unique $a$-, $b$-, and $c$-monochromatic tilings with $\mathrm{Per}(\mathcal{D}_{12}) = \emptyset$)
- **Paper:** Gilles Radenne, *"Tilings of a Domain on a Hexagon Mesh with Balanced 3-Tiles"*, *DMTCS* proc. **AA (DM-CCG)**, 2001, pp. 287–300 (`doi:10.46298/dmtcs.2287`, `hal:hal-01182967`, `Zbl 1052.68776`, `vor_url: https://dmtcs.episciences.org/2287`)
- **Chain / Independence:** `scout-4` (author) -> `check-1` (Gate 1) -> `watch-3` (Gate 2 `notes/novelty-gate2-watch-3.md`, `2026-12-26T00:01:45Z`–`00:03:38Z`, excl.) -> `audit-1` (Pass-2 blind Pro `#3559`, after Pass-1 `#3543` fixed `not yet found`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T01:39:05Z` – `2026-12-26T01:40:57Z`
- **Verdict:** **`PASS` (no prior-art collision, counterexample, or post-2001 journal extension found; added official `zbMATH Open API` and closed G2's broad fuzzy `Zenodo` queries via quoted searches)**

## 1. VoR, Errata, `Crossref`, `OCv2`, `S2` & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown `~04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://dmtcs.episciences.org/2287`):** `HTTP 200` (`len=148,623`), `err=[]`.
- **`Crossref` (`HTTP 200`, `update-to=None`, `updated-by=None`):**
  - `10.46298/dmtcs.2287` (primary): `ref_by=0`
  - `10.1016/0097-3165(90)90057-4` (Conway–Lagarias 1990): `ref_by=135`
- **`OpenCitations v2`:** `10.46298/dmtcs.2287` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.2287` -> `HTTP 404` (not found; no search retry to respect G2's `S2 429`).
- **`zbMATH Open API` (via `curl`, standard TLS, `0` `429`/bot gates; `8` search queries + `/v1/document/1741030`):**
  - `Radenne`: `2` (`id=1741030` `Zbl 1052.68776` self + `id=1739868` `Zbl 0985.00015` DM-CCG'01 proc.) — confirms zero post-2001 journal extension indexed in zbMATH.
  - `"balanced 3-tiles"`: `2` (same self + DM-CCG'01 proc.).
  - `DOC 1741030` (`Zbl 1052.68776`): `refs_n=0`, `links=[]`, summary only.
  - `"monochromatic tiling" hexagon`: `HTTP 404` (`0` results).
  - `"perfect tiling" "bars" "triangles"`: `HTTP 404` (`0` results).
  - `tribone tiling`: `4` (`Zbl 1533.05052` 2023 pentagonal number theorem = `arXiv:2206.04223v6` checked below; `Zbl 0777.52013` 1993 Thurston entropy; `Zbl 1376.52038` 2017 finite fields; `Zbl 1309.05046` 2015 triangular regions with 3 holes — all unrelated).
  - `an:1052.68776` & `Radenne tiling`: `15s` timeout; `"hexagon mesh" tiling`: `HTTP 502`.

## 2. Local, Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/757` files (`0.21s`).
- **`tools/isitsolved_watch.py query`:** `dmtcs.2287`, `hal-01182967`, `Radenne` -> empty; `balanced 3-tiles` (`4` reports) & `tribone` (`2` conj / `2` outclaim / `4` receipt) -> all unrelated.
- **`palomar_158.xml`:** `0` hits; **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`53,005` B), only `l-tromino-tilings-of-young-diagrams` (unrelated).
- **`HAL`:** `"dmtcs.2287"`, `"hal-01182967"`, `"balanced 3-tiles"`, `"Gilles Radenne"` -> `1` each (`hal-01182967` self); `"monochromatic tiling" hexagon` -> `0`.
- **`Zenodo` (quoted — closes G2 broad fuzzy `1,372`/`30`):** `"dmtcs.2287"`, `"hal-01182967"`, `"balanced 3-tiles"`, `"Gilles Radenne"`, `"Radenne" AND "tiling"` -> `0/0/0/0/0`.
- **`Figshare`:** `"dmtcs.2287"` (`5` noise), `"Radenne" "tiling"` (`0`), `"balanced 3-tiles"` (`0`).
- **`DataCite`:** `"10.46298/dmtcs.2287"`, `"hal-01182967"`, `"balanced 3-tiles"`, `Radenne AND tiling` -> `0/0/0/0`.
- **`HexagonMath`:** `dmtcs.2287`, `Radenne`, `balanced 3-tiles`, `tribone tiling` -> `0/0/0/0`.
- **`LeftToSolve` (`?q=`):** `dmtcs.2287` (`14` fuzzy), `Radenne` (`0`), `balanced 3-tiles hexagon` (`2286` fuzzy); top hits unrelated.
- **`arXiv` API (URL-encoded):** `all:"Radenne"` (`0`), `all:"balanced 3-tiles"` (`0`), `all:"monochromatic tiling" AND all:hexagon` (`0`), `all:"perfect tiling" AND all:"bars" AND all:"triangles"` (`0`), `all:tribone AND all:tiling` (`4`: `2206.04223v6` pentagonal number theorem for roughly hexagonal regions [abstract checked], `1509.01090v1`, `1409.2745v1`, `1407.2015v1` — unrelated).
- **`GH` issues:** `"dmtcs.2287"` (`0`), `"Radenne" "tiling"` (`0`), `"balanced 3-tiles"` (`122` noise; top 3 histology/UI/home).
- **`search_web` (`8` queries):** checked `Radenne`, `balanced 3-tiles`, `Conway–Lagarias`, `Gilles Radenne` thesis/DM-CCG/ENS (`Séminaire des élèves`, no thesis/journal extension), `tribone`/`stones and bones`, `benzel`/`Propp`, `1052.68776`. Zero prior resolutions or journal extensions found.

## 3. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2` `404` on `dmtcs.2287` (no search retry after G2 `429`); `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `zbMATH`: `15s` timeouts (`an:1052.68776`, `Radenne tiling`) and `HTTP 502` (`"hexagon mesh" tiling`).
- `Conway–Lagarias (1990)` (`10.1016/0097-3165(90)90057-4`, `ref_by=135`) citers not enumerated in full; `Zbl 1309.05046` (2015) not on arXiv (title unrelated: 3-hole triangular regions).
- Broad `LTS` (`2286`) & `GH` `"balanced 3-tiles"` (`122`) tails; any offline ENS seminar notes/thesis of Gilles Radenne; MathSciNet, Google Scholar not queried.
