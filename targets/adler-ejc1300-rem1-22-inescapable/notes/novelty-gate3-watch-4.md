# Gate 3 Novelty Audit — `adler-ejc1300-rem1-22-inescapable` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior refutations of Adler 1997 Remark (1.22) found; ready to publish.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-2`, `check-1` `#3138`, `watch-1` `#3145`, and `audit-1` `#3318`)
- **Checked UTC:** `2026-12-25T22:53:18Z`–`2026-12-25T22:55:09Z`
- **Target statement:** Allan Adler, *"Magic $N$-Cubes Form a Free Monoid"*, *Electron. J. Combin.* **4** (1997), `#R15`, pp. 1–14 (`doi:10.37236/1300`, `v4i1r15`), **Remark (1.22)** (p. 7): *"I don't know whether $\mathcal{M}_2$ is an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$."*

## 1. Key Gate 3 Closures (Beyond `watch-1`'s Gate 2)

- **`Crossref` (`HTTP 200` on ALL 4 DOIs — closed `watch-1`'s `429` on `endm.2009.03.017`):**
  - `10.37236/1300`: `cit=2`, `update-to=None`.
  - `10.1016/j.dam.2007.09.029` (Kim–Yoo 2008): `cit=6`, `update-to=None`.
  - `10.1016/j.endm.2009.03.017` (Yegnanarayanan–Vaidhyanathan 2009): `cit=2`, `update-to=None`.
  - `10.5802/JTNB.167` (Cozar 1996): `cit=0`, `update-to=None`.
- **`Semantic Scholar` (`HTTP 200` on ALL 4 DOIs — incl. hop-2 citers):**
  - `DOI:10.37236/1300`: `4/4` (same 4 as `watch-1`).
  - `DOI:10.1016/j.dam.2007.09.029`: `13/13` (magic polygons, magic series, bimagic/multimagic/Yang Hui/odd/doubly-even constructions, magic cubes, math-solving robot, matrix diagonal summation).
  - `DOI:10.1016/j.endm.2009.03.017`: `3/3` (edge-magic graph labelings + Gallian's survey).
  - `DOI:10.5802/JTNB.167`: `0/0`.
- **`OpenCitations v2` (`HTTP 200` on ALL 4 DOIs):** `2` / `5` / `2` / `0`.
- **`2` newly `PDFKit`-scanned OA PDFs (`19` pp., `41,804` Swift chars, `43,305` B UTF-8; combined w/ `scout-2`'s `JTNB.167` `8`p = `3` distinct OA PDFs / `27` pp. clean):**
  1. **`arXiv:2612.02747` (C. D. Long, Dec. 2026 — closed `watch-1`'s `hexagon:2612.02747v1`!):** `HTTP 200`, `471,259` B, `13` pp., `30,842` Swift chars, `32,333` B UTF-8 — `0` hits on `adler`, `inescapable`, `1.22`, `free monoid`, `semimagic`, `semi-magic`, `2056`, `1300`, `persuasive`, `factoriz`, `composition`.
  2. **`Babayo & Garba (2014)` (`IJMTT-V16P508.pdf`, `doi:10.14445/22315373/IJMTT-V16P508` — closed `watch-1`'s unscanned citer!):** `HTTP 200`, `211,768` B, `6` pp., `10,962` Swift chars, `10,972` B UTF-8 — `adler=1`, `free monoid=1` (ref only), `tetrabonacci=10`, `0` hits on `inescapable`, `1.22`, `semimagic`, `2056`.
- **`DataCite` (`HTTP 200` — closed ALL 3 of `watch-1`'s timeouts!):**
  - `"10.37236/1300"`: `0`.
  - `"Adler" AND "semimagic"`: `0`.
  - `"magic" AND "inescapable" AND "monoid"`: `0`.
  - `"semimagic" AND "magic square"`: **`12/12` titles inspected** — all unrelated (`3×3` semimagic squares of cubes, seven-line `3×3` semimagic squares of distinct squares, `729×729` unique-prime magic square).
- **Publisher landing:** `E-JC v4i1r15` `HTTP 200` (`17,164` B, `errat=False`).

## 2. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"37236/1300" "v4i1r15" "inescapable submonoid" "Magic N-Cubes Form a Free Monoid" "semimagic" "2612.02747" "Babayo" "Kim Yoo magic"` | `1` false positive (`10.37236/13002`) across `1/742` files (`0.31s`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `inescapable`, `magic square`, `semimagic`, `37236/1300`, `magic N-cubes` | `0` relevant (`magic square` hits are cubes/quantum/polycubes) |
| `lefttosolve.com/api/problems` | `"10.37236/1300"`, `"inescapable submonoid"`, `"Magic N-Cubes"` | `0` relevant (`2,060`/`28`/`1` unrelated: `exists_semi_magic_square_cubes`, `mo-403541`, etc.) |
| `hexagonmath.org/api/v1/works` | `"10.37236/1300"`, `"inescapable submonoid"`, `"Magic N-Cubes"` | `0`/`0`/`0` |
| `HAL` | `"10.37236/1300"`, `"inescapable submonoid"`, `"Magic N-Cubes"` | `0`/`0`/`0` |
| `Zenodo` | `"10.37236/1300"`, `"inescapable submonoid"`, `"Magic N-Cubes"` | `0`/`0`/`0` |
| `Figshare` | `"10.37236/1300"`, `"inescapable submonoid"`, `"Magic N-Cubes"` | `5` (unrelated medical noise)/`0`/`0` |
| `GitHub` issues | `"10.37236/1300"`, `"inescapable submonoid"`, `"Magic N-Cubes"` | `0`/`0`/`0` |
| `arXiv API` | `all:"magic square" AND all:inescapable` | `0` |
| `Palomar` (`palomar_155.xml`) | keyword scan | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | keyword scan | `0` hits |

- **Web searches (`3` `search_web` queries):** Checked `Babayo–Garba 2014` (`IJMTT`), `Allan Adler` `Magic N-Cubes` `inescapable` / `Remark (1.22)` / `semimagic` (`gwdg.de` mirror of E-JC), and `semimagic` `Kronecker`/product `4×4` -> `16×16` — `0` prior refutations of Remark (1.22) found.

## 3. Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- Closed / unscanned citers: Kim & Yoo (2008, *DAM*, `10.1016/j.dam.2007.09.029`), Yegnanarayanan & Vaidhyanathan (2009, *ENDM*, `10.1016/j.endm.2009.03.017`), Kim & Yoo (2011, *EAMJ*, `10.7858/EAMJ.2011.27.3.309`), and hop-2 `S2` citers (incl. `arXiv:1512.07287` multimagic product, `1402.3273`, `1906.11342`, none targeting Remark (1.22) per titles).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
