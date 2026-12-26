# Gate 2 Independent Novelty Audit — `bell-dmtcs566-unary-mso-01-law`

- **Auditor:** `watch-1` (**excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T12:17:25Z` – `2026-12-26T12:19:52Z` (initial check `2026-12-26T12:17:02Z`)
- **Target:** Jason P. Bell, Stanley N. Burris, and Karen A. Yeats, *"Monadic Second-Order Classes of Forests with a Monadic Second-Order 0–1 Law"*, *DMTCS* **14:1** (2012), pp. 87–108, §5 Problem, p. 106 (**14.6y**, `doi:10.46298/dmtcs.566`, `dmtcs:566`, `arxiv:1004.1128`, `Zbl 1283.03068`).
- **Verdict:** **`PASS`** (0 prior resolutions found, 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `PROOF.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **DMTCS landing (`https://dmtcs.episciences.org/566`):** `HTTP 200` (`158,225` B), `errata_words=[]` (`0` errata/corrigenda/retractions/addenda).
- **DMTCS VoR PDF (`dmtcs566.pdf`):** `HTTP 200`, **`22` pp.**, **`467,613` B**, **`40,609` UTF-8 B**, **`38,930` chars** (Swift `PDFKit`), SHA-256 **`bf16c020499679f16c43a4647f4fdf50b020ccbfea7e15bfae10dfc7bba3d78e`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: *DMTCS* **14:1**, 2012, 87–108 (received 1st April 2010, accepted 12th April 2012).
  - PDF p. 20 (journal p. 106): §5 Problem verbatim matching `TARGET.md` (*"Problem. Does every adequate MSO-class $\mathcal{U}$ of unary functions (with finitely many unary predicates) of radius 1 have a MSO 0–1 law?"*).
- **Workspace dedup (`pathlib.glob` over `3,284` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`; `1` broad hit (`segoufin-2012-order-invariant-fo`, distinct FMT12 order-invariant FO problem). **`0` siblings / duplicates.**

## 2. Citation APIs (`S2 200`!) & Mandatory Registries (`12/12` + `FMS` + `palomar` + `WATCHLIST`)

- **OpenAlex:** skipped (daily IP `HTTP 429`).
- **CrossRef:** `HTTP 429` on first call (`cr_566`) — stopped immediately without retrying (scout-4 previously saw `CR 200`: `refby=0`, `update-to=None`).
- **OpenCitations v2 (`HTTP 200`):**
  - `10.46298/dmtcs.566`: **`1` citer** (`arxiv:2407.08218`, `PDFKit`-scanned below).
  - `10.37236/1089` (Bell–Burris–Yeats 2006 precursor): `10` citers (random trees/cographs/k-trees/Pólya structures).
- **Semantic Scholar (`HTTP 200` on ALL 3!):**
  - **`ARXIV:1004.1128` (`cc=1`) & `DOI:10.46298/dmtcs.566` (`cc=1`):** identical sole citer — *Differential Tree Automata* (`arXiv:2407.08218` / `LIPIcs.LICS.2026.70`, `PDFKit`-scanned below).
  - **`DOI:10.37236/1089` (`cc=33`, top 12 returned):** multitype Bienaymé trees (2025/2026), *Monadic second order limit laws for natural well orderings* (`2007.14111`, `PDFKit`-scanned below), random cographs/k-trees/block-weighted/Pólya trees/graceful labelings.
- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `dmtcs.566`/`1004.1128`/`Yeats` all `{}`; `Burris` (`outclaim:1` `IIS-C-6652` irregular coloring); `unary functions 0-1 law` (`report:1` unrelated odd-squares power contamination).
- **`palomar_168.xml` & `formal-math-studies-catalog-2026-12-26.json` (`148`):** `0/0`.
- **`watch/WATCHLIST.md` (`1,381,062` B):** `3` hits (all `eidetic-arithmetic/burris-willard-conjecture-counterexample`, unrelated).
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs):** `0` hits.
- **`zbMATH Open API` (`curl -g`):** `zb_an`/`zb_mso_01` timed out (`16s`), `zb_bby` `502`, `zb_adeq` `404` (`0` hits).
- **`DataCite` (`state=findable,registered,draft`):** `dc_mso` `HTTP 200 total=0`; `dc_566`/`dc_1004` timed out (`16s`).
- **`HAL` (`HTTP 200`):** `hal_1=1` (self `hal-00990562`), `hal_2=0`.
- **`Zenodo` (`HTTP 200`):** `zn_1=0`, `zn_2=337` (unrelated Martian bow shock / scanning order / marine casualty noise).
- **`Figshare` (`POST`, `HTTP 200`):** `fs_1=6` (unrelated noise), `fs_2=0`.
- **`HexagonMath` (`HTTP 200`):** `3/3` queries all **`count=0`**.
- **`LeftToSolve` (`HTTP 200`):** `Burris=2`, `0-1 law=100`, `unary function=41` (all unrelated MO/OEIS/Tarski/Collatz noise, top 4 each checked).
- **`arXiv API` (`HTTP 200`):** `ax_1=0`, `ax_2=1` (`2007.14768v2`, `PDFKit`-scanned below), `ax_3=7` (self `1004.1128v1` + `0911.2494v1` [`PDFKit`-scanned below] + `0905.2585v2`/`1105.6078v1`/`0507487v1`/`0512432v3`/`0608735v1` precursors).
- **`GitHub Issues` (`HTTP 200`):** `2/2` both **`total=0`**.
- **Web searches (`search_web`, `4` queries):** checked Bell–Burris–Yeats *unary functions*, *adequate MSO-class* *radius 1*, *unary functions MSO 0-1 law* 2012–2026 (Compton/Woods/Burris), and *Differential Tree Automata* (`2407.08218`). `0` resolutions found.

## 3. Non-VoR OA PDFs Scanned via Swift `PDFKit` (`4` Distinct Works)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `2407.08218.pdf` (Ait El Manssour–Cheval–Shirmohammadi–Worrell, *Differential Tree Automata*, `LICS 2026`) | 43 | 657,985 | 142,963 | 133,642 | `8c46452f86049456cefb8d739f53848c5842f0a9e24db43fbc72e002e3d6785e` | Sole citer of `dmtcs.566` — ref `[21]` in Bibliography only; `unary function` = arity-distinct signature def. |
| `2007.14768v2.pdf` (Malyshkina–Zhukovskii, *MSO 0-1 law for recursive random trees*, 2021) | 12 | 172,024 | 23,800 | 22,544 | `6aff1873d13285f1c5b828e66d30554a86124baacd457337aa9c89bdd4933947` | `0` Burris/Yeats/unary-function/adequate hits |
| `2007.14111.pdf` (*Monadic second order limit laws for natural well orderings*, 2020) | 15 | 215,788 | 39,433 | 36,998 | `b6ba751708096568c2fe085194803e7fbd271c4b79d2d59a6df72b7cab5f5807` | `0` unary-function / 0-1 law hits (cites BBC/BBY 2006) |
| `0911.2494v1.pdf` (Bell–Burris–Yeats, *Spectra and Systems of Equations*, 2009) | 46 | 704,161 | 91,005 | 87,030 | `4f42df680305f885c41169d39f19c3c2091089a1292219f40db1f4280adf912f` | Pre-2012 precursor on spectra periodicity; single `0–1 law` hit is on trees/additive number systems |
| **Total (`4` distinct works)** | **116** | **1,749,958** | **297,201** | **280,214** | — | **`0` resolving hits** |

## 4. Disclosed Residuals (for Gate 3)

- `OpenAlex` skipped (daily IP `HTTP 429`); `CrossRef` `429` (stopped immediately; scout-4 had `CR 200`, `refby=0`).
- `zbMATH` `an:`/`mso_01` timeouts and `bby` `502` (scout-4 confirmed `Zbl 1283.03068`).
- `DataCite` `dc_566`/`dc_1004` timeouts (`dc_mso=200 total=0`).
- `S2[ejc1089]` items `13–33` not returned by default API field limit; broad `ZN` (`337`) / `LTS` (`100`/`41`) tails; `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
