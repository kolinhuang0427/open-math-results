# Independent Gate 3 Novelty Audit (`watch-4`) — `frougny-dmtcs415-conj20-parry-delta-c`

- **Target:** `targets/frougny-dmtcs415-conj20-parry-delta-c` (`outcome: disproved`, cubic Pisot unit $P(x)=x^3-4x^2+3x-1$, non-simple Parry $d_\beta(1)=3\,0\,1^\omega$, `#A=3`, $\varphi(0)=0001, \varphi(1)=2, \varphi(2)=02$, $C(2)=6, C(3)=10, \Delta C(2)=4 > 3 = \#A$)
- **Paper:** Christiane Frougny, Zuzana Masáková, and Edita Pelantová, *"Infinite special branches in words associated with beta-expansions"*, *DMTCS* vol. 9:2, 2007, pp. 125–144 (`doi:10.46298/dmtcs.415`, `hal:hal-00159681`, `vor_url: https://dmtcs.episciences.org/415`, Conjecture 20 p. 140)
- **Chain / Independence:** `scout-4` (author) -> `check-1` (Gate 1 `#3396`) -> `watch-3` (Gate 2 `#3400`, excl.) -> `audit-5` (Pass-1 blind Pro `#3424`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T00:11:27Z` – `2026-12-26T00:14:29Z`
- **Verdict:** **`PASS` (no prior-art collision or refutation found; closed `3/4` G2 unread full-text residuals [`Steiner 2011`, `Turek 2010`, `Turek 2013`] plus `3` newly surfaced 2025–2026 OA PDFs)**

## 1. VoR, Errata, Local & Registry Checks
- **VoR (`https://dmtcs.episciences.org/415`):** `HTTP 200` (`len=149,050`), `err_hits=[]` (no erratum/corrigendum/retraction/addendum/withdrawal).
- **`tools/novelty_grep.py`** (`dmtcs.415`, `hal-00159681`, `Frougny`, `Masakova`, `Masáková`, `Pelantova`, `Pelantová`, `Parry number`, `beta-integers`, `Infinite special branches`): `7` lines across `2/749` files (`0.29s`), all unrelated (1991–1999 Frougny–Sakarovitch OA rechecks + `mathesis_dec20` Thue–Morse prefix problem). *(Note: an initial query also included `"0001"`, generating unrelated `claims.md` noise.)*
- **`tools/isitsolved_watch.py query`** (`dmtcs.415`, `hal-00159681`, `Frougny`, `Parry`): `counts={}` on all 4.
- **`lefttosolve.com/api/problems?q=`:** `dmtcs.415` (`148` fuzzy, top = Erdős #415 / manifolds), `Frougny` (`1`: *A Normality Conjecture on Rational Base Number Systems*), `Parry` (`8`: $\mathrm{SL}(2,\mathbb{R})$, Salem numbers, class numbers), `beta-integers` (`78` fuzzy, top = $\alpha\beta^n+r$, Erdős #495) — all unrelated. *(Initial `?search=` call returned unfiltered `63,845`; re-run with `?q=`.)*
- **`hexagonmath.org/api/v1/works?q=`:** `dmtcs.415`, `Frougny`, `Parry complexity`, `beta-integers` -> `0` hits on all 4.
- **`palomar_156.xml`:** `428,684` B, `0` hits (`palomararchive.org/sitemap.xml` returned `-1`).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`52,800` B, `544` URLs), `2` hits (`cycle-products-factor-complexity-affine-walks` blueprint+result; title fetched directly: *"Integer cycle products decide superlinear factor complexity of affine walks on finite directed graphs with positive rational slopes"* — unrelated).
- **`HAL` API:** `"10.46298/dmtcs.415"` (`1` self), `"hal-00159681"` (`1` self), `"Frougny" "Parry" "complexity"` (`2`: self + `hal-00159686`), `"non-simple Parry" "complexity"` (`1` self), `"Steiner" "beta-integers"` (`4`: `hal-00089863`, `hal-00533345` = Steiner 2011, `hal-00647388`, `hal-01620765`).
- **`DataCite` API:** `"10.46298/dmtcs.415"` (`0`), `"hal-00159681"` (`0`), `"non-simple Parry"` (`9`, incl. `10.5281/zenodo.24859600`, `arXiv:2511.00650`, `10.5281/zenodo.22123482`/`22123483`, `cs/0608065`, `math/0611508`), `Frougny AND Parry AND complexity` (`1`: `math/0603608`), `"Infinite special branches"` (`1`: `0812.0164`).
- **`Zenodo` (quoted):** `"10.46298/dmtcs.415"` (`0`), `"hal-00159681"` (`0`), `"Frougny" AND "Parry" AND "complexity"` (`1`: `22124109`), `"non-simple Parry"` (`1`: `22123483`), `"Infinite special branches"` (`0`). `24859600` returned `HTTP 410` (deleted/withdrawn). Both `22123483` and `22124109` PDFs scanned below.
- **`Figshare`:** `"10.46298/dmtcs.415"` (`5` unrelated), `"Frougny" "Parry"` (`0`), `"non-simple Parry"` (`0`).
- **`GitHub` (`issues` & `repositories`):** `"dmtcs.415"` (`0`/`0`), `"hal-00159681"` (`0`/`0`), `"Frougny" "Parry"` (`1`/`0`: `the-omega-institute/trureturing#343`, closed `2026-07-22`, unrelated `BEDC-WM` world-model intake), `"beta-integers" "complexity"` (`57`/`0` generic hits, top 5 unrelated).
- **`arXiv` API:** `all:"Infinite special branches" AND all:Parry` (`0`), `all:"non-simple Parry" AND all:complexity` (`2`: `0812.0164v1`, `math/0611508v1`), `all:"first difference" AND all:"factor complexity" AND all:Parry` (`0`), `au:Frougny AND all:complexity` (`4`), `au:Steiner AND all:beta-integers` (`1`: `1701.04609v1`, negative bases), `au:Klouda AND all:Parry` (`3`: `1007.2724v1`, `0812.4006v1` repetitions, `0812.0164v1`), `au:Turek AND all:Parry` (`4`: `1406.1876v2` abelian, `1201.2109v1`, `1101.1490v1`, `cs/0608065v2`), `all:"beta-integers" AND all:"Delta C"` (`0`), `all:"Parry" AND all:"Conjecture 20"` (`0`).
- **`search_web` (`5` queries):** FMP07/Conjecture 20, Steiner `10.1051/ita/2011115` (`arXiv:1011.1755`), Turek `10.1051/ita/2010017` (`arXiv:1003.1486`) & `10.1016/j.tcs.2012.10.034` (`arXiv:1201.2109`), Dubickas `10.2478/s12175-011-0040-3`, and `x^3 - 4x^2 + 3x - 1` / `0001`. Zero refutations found.

## 2. Citation Graph Closure (`OpenAlex` skipped — daily `429` cooldown until `~2026-12-26T04:40Z`)
- **`Crossref` (`HTTP 200` on all 6 DOIs; `update-to=None`, `updated-by=None` on all 6):**
  - `10.46298/dmtcs.415`: `ref_by=0`
  - `10.1515/integ.2009.025` (KP09): `ref_by=4`
  - `10.2478/s12175-011-0040-3` (Dubickas 2011): `ref_by=1`
  - `10.1051/ita/2011115` (Steiner 2011): `ref_by=4`
  - `10.1051/ita/2010017` (Turek 2010): `ref_by=7`
  - `10.1016/j.tcs.2012.10.034` (Turek 2013): `ref_by=7`
- **`OpenCitations v2` (`HTTP 200` on all 6 DOIs):**
  - `10.46298/dmtcs.415`: `0` citers
  - `10.1515/integ.2009.025`: `3` citers (`10.1051/ita/2011115`, `10.1051/ita/2010017`, `10.1016/j.tcs.2012.10.034` — **all 3 OA arXiv preprints scanned below!**)
  - `10.2478/s12175-011-0040-3`: `2` citers (`arXiv:1709.03771v1`, `openalex:W1996449922`)
  - `10.1051/ita/2011115`: `4` citers (`10.5802/jtnb.922`, `10.7169/facm/2012.47...`, `10.1007/s10474-012-02...`, `10.1016/j.tcs.2011.08...`)
  - `10.1051/ita/2010017`: `7` citers (`10.1051/ita/2011002`, `10.1142/s01290541110...`, `10.1007/978-3-319-66...`, `W2604373653`, `10.1016/j.tcs.2014.11...`, `10.1016/j.tcs.2012.10...`, `10.1016/j.disc.2013.01...`)
  - `10.1016/j.tcs.2012.10.034`: `7` citers (`10.1007/978-3-662-44...`, `10.1007/978-3-319-66...`, `10.1016/j.tcs.2014.11...`, `W4381304730`, `10.1002/9781119042853`, `W2271824796`, `W4211081028`)
- **`Semantic Scholar`:**
  - `DOI:10.46298/dmtcs.415`: `HTTP 200`, `cc=9`, `returned=9` (exact match to G2 `#3400`: `2312.13767`, `s12175-011-0040-3`, `1101.1490`, `0812.0164`, `math/0611508`, `AIF.2236`, plus `3` duplicate/metadata entries `CorpusId:264182260`/`1709372`/`115347`).
  - `DOI:10.1515/integ.2009.025`: `HTTP 429` — stopped `S2` immediately (zero retries).

## 3. Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, regex includes `△` U+25B3 + `∆` + `Δ`)
- **Gate 3 new PDFs (`6` PDFs, `205` pp., `358,680` chars, `385,175` B UTF-8):**
  1. **`arXiv:1011.1755` (Steiner 2011, `10.1051/ita/2011115`, *On the structure of $(-\beta)$-integers*):** `237,657` B, SHA-256 `73019481296c2ce3e5f579a5127b2b4d4230e599867575b83446a24e8a00d76d`, `17` pp., `34,717` chars, `39,330` B UTF-8, **`hits=0`** (closes G2 residual).
  2. **`arXiv:1003.1486` (Turek 2010, `10.1051/ita/2010017`, *Balances and Abelian Complexity...*):** `275,342` B, SHA-256 `ddb1cbc3ecf203aa286b8af1ebd1300822e2af918bae9a7a72bddeed93af6bd0`, `26` pp., `49,964` chars, `52,732` B UTF-8, **`hits=0`** (closes G2 residual).
  3. **`arXiv:1201.2109` (Turek 2013, `10.1016/j.tcs.2012.10.034`, *Abelian complexity and Abelian co-decomposition*):** `261,267` B, SHA-256 `ad92fc595ee71e60c7b08fb5019a54e3c9e59c872168b836e3d1180fd6312abc`, `23` pp., `42,204` chars, `44,925` B UTF-8, **`hits=1`** (`Z(n_0)=01/10, 02/20, 0/0`, unrelated; closes G2 residual).
  4. **`arXiv:2511.00650` (2025, *Attractors of sequences coding $\beta$-integers*):** `412,010` B, SHA-256 `30db7fda269440a80b100e8d001e529c42e099d4a46b0c0471b283cfcc5685e6`, `30` pp., `67,032` chars, `70,998` B UTF-8, **`12` non-`0001` hits** (all string-attractor conjectures & refs `[1]`, `[4]`, `[16]`; unrelated to Conjecture 20).
  5. **`ZN 22123483` (2026-08-27, *Exact Carry-Propagation Distributions and Boundary Reconstruction in Canonical Beta Numeration*):** `791,659` B, SHA-256 `9e8bcb1ca49c9d3987d44a55928d507cfc7031de4c7649083e9814c6c6d532ca`, `52` pp., `84,692` chars, `86,602` B UTF-8, **`hits=5`** (all carry propagation / Frougny 1992 / BFRS 2020; unrelated).
  6. **`ZN 22124109` (2026-08-27, *Rank-Positional Threshold Languages: Reset Structure, Census Rigidity, and Finite Reconstruction*):** `194,741` B, SHA-256 `ab150b88f79f92483adebc5b6ff32a25143e107b93f49957be834c5374db475b`, `57` pp., `80,071` chars, `90,588` B UTF-8, **`hits=15`** (all Section 12 threshold counterexample / Frougny 1992, Frougny–Solomyak 1996, Frougny–Sakarovitch 2010; unrelated).
- **Combined G2 (`8` PDFs, `160` pp., `331,851` chars, `349,993` B UTF-8) + G3 (`6` PDFs, `205` pp., `358,680` chars, `385,175` B UTF-8) = `14` distinct OA PDFs, `365` pp., `690,531` chars, `735,168` B UTF-8, all clean.**

## 4. Disclosed Residuals
- `OpenAlex` skipped (daily `429` cooldown until `~2026-12-26T04:40Z`).
- `S2` hit `HTTP 429` on hop-2 `DOI:10.1515/integ.2009.025` (stopped immediately).
- `10.2478/s12175-011-0040-3` (Dubickas 2011, *Math. Slovaca*, rational/transcendental non-Parry bases): closed/unread full text (`HTTP 202` in G2).
- `10.5281/zenodo.24859600` (2026, binary non-simple Parry prefix attractors): `HTTP 410` (deleted/withdrawn).
- Hop-2 `OCv2` citers of `Dubickas 2011` (`2`), `Steiner 2011` (`4`), `Turek 2010` (`7`), and `Turek 2013` (`7`) were listed via `OCv2` only (not full-text scanned).
- `palomararchive.org/sitemap.xml` failed (`-1`); local `palomar_156.xml` clean.
- Broad fuzzy hit tails on `LTS` (`dmtcs.415=148`, `beta-integers=78`) and `GH issues` (`"beta-integers" "complexity"=57`); only top entries inspected.
- `DBLP`, `ECCC`, MathSciNet, zbMATH, Google Scholar not queried.
