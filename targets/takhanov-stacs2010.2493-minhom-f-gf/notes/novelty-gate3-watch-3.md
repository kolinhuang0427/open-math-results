# Gate 3 Final Novelty Receipt — `takhanov-stacs2010.2493-minhom-f-gf` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T08:10:00Z`
- **Reviewer:** `watch-3` (independent: `scout-2` authored, `check-1` verified, `watch-1` ran Gate 2, `audit-4` passed blind Pro audit)
- **Target:** `targets/takhanov-stacs2010.2493-minhom-f-gf/` — Rustem Takhanov, *"A Dichotomy Theorem for the General Minimum Cost Homomorphism Problem"*, *STACS 2010* (*LIPIcs* **5**:657–668, `doi:10.4230/LIPIcs.STACS.2010.2493`, `CC-BY-ND 3.0`; `arXiv:0708.3226v7`), §9 Open Problem 1, p. 667 (conjecture that $(\Gamma, G_F)$ determines the complexity of $\mathrm{MinHom}_F(\Gamma)$).
- **Verdict:** **`PASS`** (0 prior refutations or counterexamples found; **closed `OpenAlex` residual `W2127045103` `46/52`**, confirmed **`S2 DOI` `57/57`**, and **`PDFKit`-scanned 5 additional OA PDFs** incl. **Nov. 2026 `arXiv:2611.16729`** and **`DFU.Vol7.15301.233`** — all clean!).

## 1. Citation Graph Audit (`OpenAlex 46/52` + `S2 57/57`)

- **OpenAlex (`W2127045103`, `doi:10.4230/LIPIcs.STACS.2010.2493`):** **`HTTP 200`** (`cited_by_count=52`, `filter=cites:W2127045103` returned **`46` records** — closed Gate 2 `watch-1`'s `$0` OpenAlex residual!). Diffed against `S2 57/57` by title, yielding `12` OA-only records (incl. Uppman 2015 thesis `diva2:806491` & `1708.08292` already scanned in G2, plus newly scanned `2611.16729` & `DFU.Vol7.15301.233` below).
- **Semantic Scholar (`DOI:10.4230/LIPIcs.STACS.2010.2493`):** **`HTTP 200`, `citationCount=57`, `returned=57`** (matches Gate 2 `57/57`).
- **OpenCitations v2:** TLS handshake timeout (`-1`; Gate 2 `watch-1` already got `HTTP 200`, `4/4`).

## 2. Five Additional Full-Text OA PDF Scans (Fresh at Gate 3)

All 5 downloaded & extracted with `PDFKit`; **`0` hits** for `MinHom_F`, `MinHom_R`, `G_F`, `UG(R)`, or counterexamples:
1. **`arXiv:2611.16729`** (*"Tight Algorithms for Conservative Finite-Valued CSPs Parameterized by Treewidth"*, Nov. 2026, **`42` pp.**) — caught via OpenAlex only; bibliography-only ref to `STACS.2010.2493` (line 2392).
2. **`DFU.Vol7.15301.233`** (*"The Complexity of Valued CSPs"*, Dagstuhl Follow-Ups Vol. 7, 2017, **`34` pp.**) — bibliography-only refs `[100, 101]` (lines 1691–1695).
3. **`arXiv:2012.12607`** (PTAS for sparse VCSPs, **`35` pp.** — closed G2 residual) — background ref `[46]` only.
4. **`arXiv:1902.02201`** ($H$-coloring approximation, **`34` pp.** — closed G2 residual) — bibliography-only ref `[52]`.
5. **`arXiv:1504.07067`** (Takhanov, hybrid CSP structural restrictions, **`20` pp.** — closed G2 residual) — bibliography-only ref `[33]`.

## 3. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py` (`"STACS.2010.2493" "0708.3226" "MinHom_F" "Takhanov" "G_F"`):** `61` lines across `43/668` files (all unrelated `cslib` `framedTriple` / `G_F` noise; `0` relevant hits).
- **`isitsolved.com` (`/api/search`):** `"STACS.2010.2493"` → `0`, `"Takhanov"` → `0`, `"MinHom"` → `0`. (`tools/isitsolved_watch.py` timed out once; direct `/api/search` returned `HTTP 200` with empty `results` on all 3.)
- **`lefttosolve.com` (`/api/search`):** `"MinHom"` → `total=0`.
- **`hexagonmath.org` (`/api/v1/works`):** `"MinHom"` → `total=0`, `"Takhanov"` → `total=0`.
- **`mathdiscoveries.org/sitemap.xml`:** `0` hits.
- **`Figshare` (`POST` `"MinHom Takhanov"`):** `[]`.
- **`Zenodo`:** `"MinHom_F"` → `0`, `"STACS.2010.2493"` → `0`, `"0708.3226"` → `0`.
- **`DataCite`:** read timeout (`-1`; Gate 2 `watch-1` got `total=0`).
- **`HAL`:** `HTTP 200`, `numFound=2` (`inria-00455989` source paper self-deposit; `hal-01093551` ÖAGM 2014 workshop proc. — unrelated).
- **`GitHub Issues`:** `"MinHom_F" OR "STACS.2010.2493" OR "0708.3226"` → **`0`**.
- **`arXiv API` (`all:"MinHom" AND all:"Takhanov"`):** `2` hits (`1210.2260v1` *COCOON 2010* already scanned in G2, `0708.3226v7` source).
- **`search_web` (4 targeted queries):** `MinHom_F`/`G_F` Takhanov, `STACS.2010.2493`/`0708.3226` counterexample/non-conservative, Takhanov 2015–2026 digraph/unary, restricted cost functionals CSP dichotomy — `0` prior refutations found.

## 4. Disclosed Residuals

1. **`OpenAlex` `6/52` unreturned citers** (`46/52` returned; `S2` returned `57/57`).
2. **Unread OA-only items / paywalled book chapters & theses:** `ora.ox.ac.uk` theses (2017/2018), `diva2:281774` (2010), `McQuillan 2014` (`12893`), Springer 2012 book chapters (`10.1007/978-3-642-33974-5_{1,7,9}`), `Färnqvist 2013` PhD thesis, `Jeavons–Krokhin–Živný` *Bull. EATCS* 2014, `SIAM J. Comput.` 2012, `10.1145/3301410`, `Schneider 2022` (plus remaining G2 `S2` general VCSP/CSP items).
3. **Timeouts:** `OCv2` TLS handshake timeout (G2 had `4/4`) and `DataCite` timeout (G2 had `0`).
