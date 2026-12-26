# Independent Gate 3 Novelty Audit (`watch-4`) — `durand-dmtcs2301-surj-nca-k2-c3`

- **Target:** `targets/durand-dmtcs2301-surj-nca-k2-c3` (`outcome: proved`, explicit 4-state radius-6 bijective 1D NCA $A = I_{1,2} \circ I_{2,1}$ in $K_2 \cap C_3$, blocking word $3^{13}$, equicontinuity point $3^{\mathbb{Z}}$, $\ell(A^t(c^{(0)})) = 2t + 6 \to \infty$)
- **Paper:** Bruno Durand, Enrico Formenti, Aristide Grange, and Zsuzsanna Róka, *"Number conserving cellular automata: new results on decidability and dynamics"*, *DMTCS* proc. **AB(DMCS)** (2003), pp. 129–140 (`doi:10.46298/dmtcs.2301`, `hal:hal-01183308v1`, `Zbl 1069.68567`, `vor_url: https://dmtcs.episciences.org/2301`), §5 p. 138
- **Chain / Independence:** `scout-4` (author) -> `check-1` (Gate 1) -> `watch-3` (Gate 2 `notes/novelty-gate2-watch-3.md`, `2026-12-25T23:15:38Z`–`23:20:20Z`, excl.) -> `audit-3` (Pass-1 blind Pro `#3547`, `2026-12-26T01:25:44Z`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T01:27:18Z` – `2026-12-26T01:31:00Z`
- **Verdict:** **`PASS` (no published prior-art resolution found claiming a surjective 1D NCA in $K_2 \cap C_3$; closed G2's `Crossref` `429` on both `dmtcs.2301` and companion `[8]` `FG03`, added official `zbMATH Open API`, closed all `IMS18` and `Wolnik 2022` citers via `OCv2`/`Crossref`, and read OA `hal-03270679` in full; unclassified `k=6` radius-1 lookup tables in `b8pn-1523` explicitly disclosed)**

## 1. VoR, Errata, `Crossref`, `OCv2`, `S2` & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown `~04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://dmtcs.episciences.org/2301`):** `HTTP 200` (`len=160,107`), `err=[]`.
- **`Crossref` (`HTTP 200` on all `13` unique DOIs; `update-to=None`, `updated-by=None` — closes G2 `429`):**
  - `10.46298/dmtcs.2301` (primary): `ref_by=4`
  - `10.1016/S0304-3975(03)00134-8` (companion `[8]` Formenti–Grange, *TCS* 304:269–290, `Zbl 1045.68094`): `ref_by=29`
  - `10.1007/978-3-319-73216-9_12` (`IMS18`, *On Radius 1 Nontrivial Reversible and Number-Conserving Cellular Automata*): `ref_by=4`
  - `10.1016/j.physd.2021.133075` (`Wolnik 2022`, *Reversibility of number-conserving 1D cellular automata: Unlocking insights...*): `ref_by=5`
  - `10.1016/j.ins.2019.10.068` (`Wolnik 2020`, ternary RNCCAs trivial): `ref_by=8`
  - `10.1007/s11071-025-10896-9` (`Wolnik 2025`, state-conserving radius 1): `ref_by=2`
  - `10.1007/978-3-031-78757-7_14` (`Wolnik–Bołt–De Baets 2025`, *Recent Insights*): `ref_by=1` (`abs=""`)
  - `10.1007/978-3-032-01570-9_4` (`Wolnik–Bołt–De Baets 2025`, *In Search of... Open Problems*): `ref_by=1` (`abs=""`)
  - `10.1007/978-4-431-56606-9_11` (`Morita 2017`, *One-Dimensional Universal Reversible CA*): `ref_by=2` (`abs=""`)
  - `4` citers of `IMS18` & `Wolnik 2022`: `10.1088/1742-5468/ab25df` (2019, 2D 4-state two-layer), `10.1109/calcon49167.2020.9106475` (2020, probabilistic CA), `10.1016/j.physd.2022.133328` (2022, editorial/survey), `10.1007/s11047-023-09949-y` (2023, septenary RNCCAs; covered by OA `hal-03270679` below).
  - *(Note: `10.34808/b8pn-1523` is a DataCite DOI -> `Crossref HTTP 404`, resolved via DataCite `200` below.)*
- **`OpenCitations v2` (`HTTP 200` on all `4` DOIs):**
  - `10.46298/dmtcs.2301`: `5` citers (exact match to G2, all cleared in G2).
  - `10.1016/S0304-3975(03)00134-8` (`FG03`): `31` citers (`30` DOIs + `arXiv:0711.1349v1`, exact match to G2, all `31` cleared in G2).
  - `10.1007/978-3-319-73216-9_12` (`IMS18`): `4` citers (`978-3-032-01570-9_4`, `978-3-031-78757-7_14`, `ab25df`, `calcon49167` — all 4 checked above).
  - `10.1016/j.physd.2021.133075` (`Wolnik 2022`): `5` citers (`978-3-032-01570-9_4`, `978-3-031-78757-7_14`, `133328`, `s11047-023-09949-y`, plus `arXiv:2402.05404` — checked via arXiv API: *Two Graphs: Resolving the Periodic Reversibility of 1D Finite CA*, unrelated).
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.2301` returned `HTTP 429`; stopped `S2` immediately.
- **`zbMATH Open API` (via `curl`, standard TLS, `0` `429`/bot gates; `12` search queries + `5` doc lookups):**
  - `an:1069.68567` (`id=2046046`, self, `refs_n=0`, summary notes survey of DMCS'03 `Zbl 1030.00024`).
  - `an:1045.68094` (`id=1965400`, `FG03`, `refs_n=24`, review redacted).
  - `"number-conserving" "equicontinuity"`: `1` (`Zbl 1030.00024`, DMCS'03 proceedings).
  - `"number conserving" "equicontinuity"`: `15s` timeout; `"number-conserving" "K2"`: `HTTP 502`.
  - `"number-conserving" "equicontinuous"`, `"number-conserving" "blocking word"`, `"number-conserving" "Kurka"`: all `HTTP 404` (`0` results).
  - `Wolnik "number-conserving"`: `15` (top 10 inspected; includes `id=7479417` `Zbl 1492.37018` [redacted], `id=8130875` `Zbl=None` 2025 chapter [redacted]).
  - `Imai Martin Saito "number-conserving"`: `2` (`id=7205931` `Zbl 1434.68314` [redacted] + edited volume `Zbl 1396.68007`).
  - `Formenti Grange "number conserving"`: `3` (`FG03`, self, DMCS'03 proceedings).
  - `"reversibility of" "number-conserving" "1D"`: `1` (`id=7479417`, `Wolnik 2022`).
  - *(Note: initial probe `id=1741030` was unrelated `Zbl 1052.68776`, corrected to `id=2046046`.)*

## 2. Full-Text OA PDF Scan (`PDFKit` `pdf2txt`, `1` new OA PDF: `10` pp., `20,718` chars, `21,142` B UTF-8)
1. **`hal-03270679`** (Adam Dzedzej, Barbara Wolnik, Maciej Dziemiańczuk, Aleksander Wardyn, Bernard De Baets, *"Why are reversible septenary NCCAs so simple? A preliminary inquiry"*, *AUTOMATA 2021*, `397,469` B, SHA-256 `e1d7bbf90bed256b31d642f24fe41e41c2c90b9e7da9147751c4c31611108b75`, `10` pp., `20,718` chars, `21,142` B UTF-8 — **read in full**; covers preprint counterpart of `10.1007/s11047-023-09949-y`, whose Springer PDF returned `503`).
   - Proves/reports that all `21` quinary ($k=5$) radius-1 reversible NCCAs (except shifts) have order `2`, and all `1669` septenary ($k=7$) radius-1 reversible NCCAs (except shifts) have finite order dividing `60` (so neither yields $C_3$!).
   - Cites `Wolnik 2022` noting that for senary ($k=6$) radius-1 reversible NCCAs, `306/471` do **not** have finite order (particles can move arbitrarily far, Fig. 1a), referencing dataset `10.34808/b8pn-1523`. Contains **zero** discussion or classification of $K_2$, equicontinuity, blocking words, or $C_3$.
*(Combined with G2 [`4` OA PDFs, `176` pp., `328,922` chars, `351,074` B UTF-8]: **`5` distinct OA PDFs, `186` pp., `349,640` chars, `372,216` B UTF-8**, all clean.)*

## 3. Local, Mandatory Registries & Web Searches
- **`tools/novelty_grep.py` (word-boundary):** `5` lines across `5/757` files, `0` collisions (`cervelle-formenti-cs0411007`, `[HIMS18]`, `tcs.2022.05.024`, `RESOCA 115`).
- **`tools/isitsolved_watch.py query`:** `dmtcs.2301`, `hal-01183308`, `equicontinuity` -> empty; `number conserving` / `cellular automata` -> unrelated (`IIS-O-7059`, `OEIS/300997`, etc.).
- **`palomar_158.xml`:** `0` hits; **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`53,005` B), `0` hits.
- **`HAL`:** `"dmtcs.2301"` (`1` self), `"S0304-3975(03)00134-8"` (`0`), `"number-conserving" "equicontinuity"` (`1` `tel-01297387`, scanned in G2), `"number-conserving" "blocking word"` (`0`), `"Wolnik" "number-conserving"` (`1` `hal-03270679`, read in full above).
- **`Zenodo`:** `"dmtcs.2301"`, `"S0304-3975(03)00134-8"`, `"number-conserving" AND "equicontinuity"`, `"number-conserving" AND "blocking word"` -> `0/0/0/0`; `"Wolnik" AND "number-conserving"` -> `2` (`8275890` binary non-uniform, `23415095` 2D binary catalogue).
- **`Figshare`:** `"dmtcs.2301"` (`5` noise), `"number-conserving" "equicontinuity"` (`0`), `"number-conserving" "cellular automata" "Wolnik"` (`0`).
- **`DataCite`:** `"10.46298/dmtcs.2301"`, `"10.1016/S0304-3975(03)00134-8"`, `"number-conserving" AND "equicontinuity"`, `"number-conserving" AND "K2" AND "C3"` -> `0/0/0/0`; `Wolnik AND "number-conserving"` -> `10` (incl. `10.34808/b8pn-1523` metadata `200`: complete lists of radius-1 reversible NCCAs for $k \le 7$, confirming `IMS18` gives $k=2,3,4$ lists and `Wolnik 2022` gives $k=5,6,7$ lists, no $K_2 \cap C_3$ claim; `10.34808/jr67-r637` is 2D).
- **`HexagonMath`:** `dmtcs.2301`, `number-conserving cellular`, `equicontinuity cellular`, `Formenti Grange` -> `0/0/0/0`.
- **`LeftToSolve` (`?q=`):** `dmtcs.2301` (`45` fuzzy), `number-conserving cellular automata` (`2223` fuzzy), `equicontinuity blocking word cellular` (`2027` fuzzy); top hits unrelated.
- **`arXiv` API (URL-encoded):** `equicontinuity` (`0`), `blocking word` (`1`: `2601.00479v1` local-structure approximation, unrelated), `Kurka` (`0`), `au:Formenti` (`2`: `1108.1419v1` non-uniform, `nlin/0102035v1` DFR01 precursor), `reversible + dynamics` (`6`, unrelated).
- **`GH` issues:** `"dmtcs.2301"` (`0`), `"number-conserving" "blocking word"` (`0`), `"number-conserving" "K_2" "C_3"` (`1`: `trureturing-books#3967`, unrelated).
- **`search_web` (`12` queries):** checked `IMS18`, `Wolnik 2022` / `b8pn-1523` / senary rules, `Wolnik–Bołt–De Baets 2025` chapters, `s11047-023-09949-y`, `FG03`, Kůrka $K_2 \cap C_3$, blocking words, almost equicontinuous NCCAs, and `"no example at all"`. Zero published claims of a surjective 1D NCA in $K_2 \cap C_3$.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2` stopped on `HTTP 429`; `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `zbMATH`: `15s` timeout on `"number conserving" "equicontinuity"`, `HTTP 502` on `"number-conserving" "K2"`, redacted review text on `1965400`, `7205931`, `7479417`, `8130875`.
- `Springer PDF` `10.1007/s11047-023-09949-y` returned `HTTP 503` (not bypassed; preprint counterpart `hal-03270679` read in full).
- Unread paywalled full texts / unclassified datasets: `Formenti–Grange 2003` (*TCS* 304), `Durand–Formenti–Róka 2003` (*TCS* 299), `IMS18` (`10.1007/978-3-319-73216-9_12`, $k \le 4$ radius-1 lists), `Wolnik 2022` (`10.1016/j.physd.2021.133075`, *Physica D* 429) and `MOST Wiedzy` dataset `10.34808/b8pn-1523` (`306/471` infinite-order $k=6$ radius-1 lookup tables — **not** classified for $K_2 \cap C_3$ in published abstracts/metadata or here), `Wolnik–Bołt–De Baets 2025` chapters, `Morita 2017`, `Kari–Taati 2015`, `Formenti–Kari–Taati 2010`, `10.1016/j.physd.2022.133328`.
- Broad `LTS` tail; MathSciNet, Google Scholar not queried.
