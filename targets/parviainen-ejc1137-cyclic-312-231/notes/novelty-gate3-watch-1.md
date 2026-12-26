# Gate 3 Final Independent Pre-Publication Novelty Audit — `parviainen-ejc1137-cyclic-312-231`

- **Auditor:** `watch-1` (independent of G2 `watch-4` `#4275`, G1 `check-1`, P1 `audit-1` `#4374`, and owner `scout-4`)
- **UTC window:** `2026-12-26T11:43:10Z` – `2026-12-26T11:46:03Z` (initial target read `2026-12-26T11:42:53Z`)
- **Target:** Robert Parviainen, *"Permutations, cycles and the pattern 2–13"*, *The Electronic Journal of Combinatorics* **13** (2006), #R111 (`doi:10.37236/1137`, `arXiv:math/0607793v1`, `ejc:v13i1r111`, `Zbl 1114.05003`), Section 5, pp. 9–10 (**20.1y**).
- **Verdict:** **`PASS`** (0 published errata/corrigenda/addenda/counterexamples, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `COUNTEREXAMPLE.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **E-JC landing (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r111`):** `HTTP 200` (`16,408` B), `errata_words=[]` (`0` errata/corrigenda/retractions/addenda/comments/corrections/revisions).
- **E-JC VoR PDF (`v13i1r111.pdf`):** `HTTP 200`, **`13` pp.**, **`136,482` B**, **`25,080` UTF-8 B**, **`23,861` chars** (Swift `PDFKit`), SHA-256 **`5223c82e11bce89707ebe8f4adff0eab4ae54e782913c0918ba32b76b7f908d3`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: *Permutations, cycles and the pattern 2–13*, Robert Parviainen, *Electron. J. Combin.* **13** (2006), #R111 (submitted Jul 31, 2006; accepted Nov 21, 2006; published Nov 29, 2006).
  - PDF p. 9 (§5): verbatim **Conjecture 7**, **Theorem 8** (`(1–32, 1–32) ~ (3–12, 3–12) ~^c (23–1, 23–1)`), and the `D(π)` proof paragraph.
  - PDF p. 10 (Table 1): row 27 verbatim `(1–32, 1–32) ~ (3–12, 3–12) ~^c (23–1, 23–1)`.
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`, `DEDUP_STRICT_HITS=0` (**`0` siblings / duplicates**).

## 2. Mandatory Registries (`12/12`), Snapshots & Citation APIs

- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `parviainen`, `0607793`, `v13i1r111` all `{}` (`0` hits); `cyclic pattern` (`outclaim:3, program:1, report:64`), `2-13` (`conjecture:25, open:24, outclaim:93, ...`), `3-12` (`conjecture:32, open:22, outclaim:104, ...`) — `0` Parviainen/vincular/cyclic-`3-12`/`23-1` matches.
- **`palomar_168.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `1` substring hit (`jcmcc122-13`, unrelated DOI).
- **`watch/WATCHLIST.md` (`1,380,331` B):** `11` substring hits (`2026-12-13` dates, unrelated).
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs):** `27` generic `cycle`/`pattern`/`permutation` slugs (none Parviainen / cyclic `3-12` vs. `23-1`).
- **`zbMATH Open API` (`curl -g`):**
  - `an:1114.05003` & `0607793`: `HTTP 200`, `hits=1` (`Zbl 1114.05003`, `id=5132824`; links: `arXiv:math/0607793`, EuDML `127561`, Geodesic, EMIS `5383`; editorial reproduces author summary verbatim, `0` errata/corrigenda/criticism).
  - `di:10.37236/1137`, `zb_err`, `zb_cyc_pat`, `zb_abbg`, `zb_cmms`: `HTTP 404` (`0` hits).
- **CrossRef:** `HTTP 429` on first call (`cr_1137`) — stopped immediately without retrying (G2 `watch-4` previously confirmed `CR 200`, `refby=1`, `update-to=None`).
- **OpenCitations v2 (`HTTP 200`):**
  - `10.37236/1137`: `1` citer (`10.1007/s00453-019-00623-3`, Asinowski–Bacher–Banderier–Gittenberger 2019).
  - `10.1007/s00453-019-00623-3`: `11` citers; checked `5` via OCv2 Meta + `arXiv:2211.07298` abstract (effective algebraicity of catalytic differential systems, *Latticepathology* AoFA 2020, pattern-avoiding Motzkin paths *JSC* 2022, positive functional equations 2023, trace monoids 2020, popqueue-sorting *PU.M.A.* 2022 — all unrelated).
- **Semantic Scholar:**
  - `DOI:10.37236/1137`: `HTTP 200`, **`4/4` citers** (identical to G2: ABBG 2019, Ma–Chow 2012 `1203.6264`, Parviainen 2006 `math/0610616`, Chow–Ma–Mansour–Shattuck 2014 *AMI* 43).
  - `s2_title`: `HTTP 429` — stopped immediately without retrying.
- **DataCite (`state=findable,registered,draft`):**
  - `10.37236/1137`: `HTTP 200`, `total=0`.
  - **`0607793` (closed G2 timeout!):** `HTTP 200`, **`total=0`**.
  - `dc_title`, `dc_parv`, `dc_v13`: timed out (`HTTP 0`, 18s).
- **HAL (`api.archives-ouvertes.fr`, `HTTP 200`):** `hal_abbg=1` (`2413650`, no PDF file attached on API; `hal.science` HTML returned `404`), `hal_parv=0`, `hal_cmms=0`.
- **Zenodo (`HTTP 200`):** `zn_1=0`, `zn_2=0`, `zn_3=34,253` (generic `3-12`/`23-1` taxonomy/exoplanet noise, top 8 checked).
- **Figshare (`POST`, `HTTP 200`):** `4/4` queries all **`count=0`**.
- **HexagonMath (`HTTP 200`):** `4/4` queries all **`count=0`**.
- **LeftToSolve (`HTTP 200`):** `parviainen=0`; `3-12` (`100` Ben Green/Erdős/MO noise), `cyclic pattern` (`12` unrelated), `2-13` (`100` unrelated).
- **arXiv API (`HTTP 200`):** `ax_abbg=1` (`2008.02240v1`, scanned below), `ax_cmms=1` (`1203.6264v2`, scanned in G2), `ax_parv=7` (3 known Parviainen combinatorics + 4 exoplanet homonyms), `ax_cyc_312=1` (`2504.14713v1`, scanned in G2), `ax_0607793=0`.
- **GitHub Issues (`HTTP 200`):** `gh_1=17` (unrelated `dlang`/dream-team/farmyou noise), `gh_2=4` (unrelated LinuxTimeMachine/adblock/exoplanet/AngularJS), `gh_3=0`.
- **Web searches (`search_web`, `6` queries):** checked Kitaev *Patterns in Permutations and Words* (2011), **CMMS 2014 (located live OA PDF on `ami.uni-eszterhazy.hu`!)**, ABBG 2019, `v13i1r111`/`0607793` errata/corrigenda/counterexamples, `3-12`/`23-1` cyclic equidistribution, `1114.05003`. `0` hits mentioning any error or refutation.

## 3. Non-VoR OA PDFs Scanned via Swift `PDFKit` (`2` Distinct Relevant Works — Closes G2 `CMMS 2014` Residual!)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `cmms14_ami43.pdf` (Chow–Ma–Mansour–Shattuck, *AMI* **43** (2014), pp. 43–54; `ami.uni-eszterhazy.hu`) | 12 | 743,978 | 22,752 | 21,648 | `5b7718ecfa721e4a7aa9664af802e7d3f5735ea6f4413af8a5e9f83729b25c2d` | Cites `[9]` Parviainen 2006 `#R111` **in References only** (`0` hits on Thm. 8, Conj. 7, Table 1, `3-12`, `23-1`, counterexample, errata, `D(π)`) |
| `abbg20_2008.02240.pdf` (Roitner, *The vectorial kernel method for walks with longer steps*, `arXiv:2008.02240v1`) | 15 | 565,857 | 33,560 | 32,313 | `f3ad71e96e223c4e5ef7aec4b3041a9405a7096a7928e59257a6d59fc5c4ea6f` | `0` Parviainen/Thm. 8/Conj. 7/Table 1/`23-1` hits (single `3–12` is page range `103–124`) |
| **G3 Total (`2` distinct relevant works)** | **27** | **1,309,835** | **56,312** | **53,961** | — | **`0` errata / prior refutations** |

*(Also checked `arXiv:1801.03692v2` [`18` pp., `268,301` B] by mistake while probing ABBG — unrelated `quant-ph` paper, excluded from relevant count. Combined with G2 `watch-4`'s `9` distinct arXiv PDFs [`179` pp., `2,488,499` pdf B, `461,125` UTF-8 B, `444,461` chars] = **`11` distinct relevant non-VoR OA PDFs, `206` pp., `3,798,334` pdf B, `517,437` UTF-8 B, `498,422` chars**.)*

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `CrossRef` `429` (stopped immediately; G2 had `CR 200`, `refby=1`, `update-to=None`); `S2` title search `429` (stopped immediately after `DOI:10.37236/1137` returned `4/4` citers).
- `DataCite`: `dc_title`, `dc_parv`, `dc_v13` timed out (`18s`); `10.37236/1137` and `0607793` both `200 total=0`.
- Unfetched paywalled/closed sources: ABBG 2019 *Algorithmica* VoR (Springer; `hal-02413650/document` `404`), Kitaev 2010/2011 Springer chapter/monograph, `publikacio.uni-eszterhazy.hu/3402` (`404`; superseded by `ami.uni-eszterhazy.hu` PDF scanned above!), and broad `ZN`/`LTS`/`GH` noise tails.
- Unavailable anti-bot hosts skipped: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; API returned `200`), MathSciNet, Google Scholar.
