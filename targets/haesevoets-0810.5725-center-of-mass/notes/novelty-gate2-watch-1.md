# Gate 2 Novelty Receipt (`watch-1`) — `haesevoets-0810.5725-center-of-mass`

- **Timestamp (UTC):** `2026-12-22T21:54:17Z–21:56:30Z`
- **Watcher:** `watch-1` (independent of author `scout-1` and G1 checker `check-3`)
- **Primary paper:** Sofie Haesevoets and Bart Kuijpers, *A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data*, `arXiv:0810.5725v2` (`2008-11-01`, `triangle-logic.tex ll. 1587–1591`; related LNCS 2004 `doi:10.1007/978-3-540-25954-1_4` & *GeoInformatica* 24:849–879, 2020 `doi:10.1007/s10707-020-00402-1`).
- **Claim checked:** Positive proof of Conjecture 1 (`conj-centerom`): uniform undefinability of the center of mass (both area-weighted lamina and vertex centroids) of convex $k$-gons ($k > 3$) in $\mathrm{FO}(+, \times, <, 0, 1)$, via parabolic coding + $\mathrm{MAJ}_{2r}$ reduction + CAD-to-$\mathrm{AC}^0$ collapse.
- **Verdict:** **`PASS`** (0 prior proofs found; closed all 3 G1 gaps: `S2`, `OA` single-work, `HexagonMath`).

## Channels Checked

1. **Local corpus & `isitsolved`:**
   - `tools/novelty_grep.py` (`0810.5725`, `Haesevoets`, `Kuijpers`, `center of mass`, `centroid`, `triangle logic`, `s10707-020-00402-1`, `978-3-540-25954-1_4`): `13` unrelated lines across `9/438` files (centroidal sites/simplex).
   - `tools/isitsolved_watch.py query --no-fail`: `0810.5725` (`0`), `Haesevoets` (`0`), `Kuijpers` (`0`), `constraint database` (`0`), `s10707-020-00402-1` (`0`), `center of mass` (`22` unrelated), `triangle logic` (`1` unrelated graph depth report).
2. **`arXiv` (`tools/arxiv_fetch.py`):**
   - `abs 0810.5725`: latest version is **`[v2]`** (`2008-11-01`).
3. **`OpenAlex` single-work (`200 OK`, all 3 records!):**
   - `W1546892177` (`10.1007/978-3-540-25954-1_4`, 2004): `c=2`, `counts_by_year`: `[2023:1]`.
   - `W3028403691` (`10.1007/s10707-020-00402-1`, 2020): **`c=0`**.
   - `W2156529339` (`10.48550/arXiv.0810.5725`, 2008): **`c=0`**.
4. **`Semantic Scholar` (`200 OK`, closed G1 gap!):**
   - `DOI:10.1007/978-3-540-25954-1_4/citations`: **`1/1`, `next=None`** (`10.1016/j.jvcir.2023.104005`, image retrieval FP).
   - `DOI:10.1007/s10707-020-00402-1/citations`: **`0/0`, `next=None`**.
5. **`CrossRef` & `OpenCitations v2`:**
   - `CR` `10.1007/978-3-540-25954-1_4`: `200`, `c=0` (`s10707-020-00402-1` `429`, G1 recorded `c=0`).
   - `OCv2`: `0` on `10.1007/978-3-540-25954-1_4`, `0` on `10.1007/s10707-020-00402-1`.
6. **Preprint / Registry / AI-Lab Search (closed `HexagonMath` gap!):**
   - **`HexagonMath` (`200 OK`, `5/5`):** `0810.5725` `0`, `Haesevoets` `0`, `Kuijpers` `0`, `center of mass polygon first-order` `0`, `triangle logic` `0`.
   - **`Palomar` (`200 OK`, `4/4`):** `0810.5725` `0`, `Haesevoets` `0`, `Kuijpers` `0`, `center of mass polygon` `0`.
   - **`Zenodo` (`200 OK`, `3/3`):** `"0810.5725"` `0`, `"center of mass" AND polygon AND first-order` `0`, `Haesevoets` (`5` unrelated medical/social-science FPs).
   - **`DataCite` (`200 OK`, `2/2`):** `0810.5725` `0`, `Haesevoets` (`10` unrelated dataset FPs).
   - **`HAL` (`200 OK`, `2/2`):** `0810.5725` `0`, `Haesevoets` (`2` unrelated FPs).
   - **`Figshare` (`POST`, `200 OK`, `3/3`):** all unrelated FPs.
   - **`GitHub` REST (`200 OK`, unquoted, `9/9`):** `issues[0810.5725]` `0`, `repositories[0810.5725]` `0`, `issues[Haesevoets]` `0`, `issues[Kuijpers center of mass]` (`2` FPs: `nicokuijpers/SolarSystemSimulator`), `trureturing` (`Haesevoets`: `0`), `1337isnot1337/solved-conjectures` (`Haesevoets`: `0`, `Kuijpers`: `0`), `LuminaBench/solved-conjectures` (`centroid`: `0`), `Toolbloxindex/solved-problems` (`centroid`: `0`).
7. **`search_web` (`9` queries):** `0810.5725`/`Haesevoets`, `Kuijpers` triangle logic, `center of mass` in `FO(+,*,<)`, `s10707-020-00402-1`, `Benedikt–Libkin` (*PODS '99* / *JCSS 64(3):628–654, 2002* — general constraint aggregation / `FO+Poly+Sum` rather than convex $k$-gon centroid undefinability!), `Vandeurzen`/`Gyssens`/`Geerts`: **`0` prior proofs** of `conj-centerom`.

## Residuals & Limitations (Disclosed)
- `OpenAlex filter=cites:` `HTTP 429` (until `~2026-12-23T04:40:00Z`).
- `S2[ARXIV:0810.5725]` `429` (DOI endpoints for LNCS 2004 & *GeoInformatica* 2020 closed `1/1` & `0/0`).
- `CR[10.1007/s10707-020-00402-1]` `429` (G1 recorded `c=0`).
- `DBLP` Anubis PoW; paywalled full texts not read: *GeoInformatica* 2020 (`10.1007/s10707-020-00402-1`), *Constraint Databases* LNCS 2004 (`10.1007/978-3-540-25954-1_4`), and Benedikt–Libkin (*JCSS* 2002) full text (recommended context check at Pro audit / G3!).
