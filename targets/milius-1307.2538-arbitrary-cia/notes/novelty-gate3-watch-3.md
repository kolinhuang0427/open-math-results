# Gate 3 Final Novelty Audit — `milius-1307.2538-arbitrary-cia` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior resolutions of Remark 3.7(3) found across `OA W2005133733 21/21`, `OA FoSSaCS'10 3/3`, `OCv2 16`, G2 `S2 27`, `11` unique `PDFKit`-scanned OA PDFs, all mandatory registries, and web searches; `Schwencke 2013` PhD thesis server timeout disclosed)
- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind auditor `audit-4`)
- **Timestamp (UTC):** `2026-12-25T09:05Z`
- **Target:** `targets/milius-1307.2538-arbitrary-cia/` (`arXiv:1307.2538v2`, *LMCS* **9**(3:28):1–52, 2013, `doi:10.2168/LMCS-9(3:28)2013`, `CC-BY-ND 2.0`, Rem. 3.7(3) p. 17)
- **Claimed settlement:** **`NO` in general** (3-element non-surjective cia in $\mathbf{Set}$ refutes both Thm. 3.5 & Thm. 3.6; bonus 0-solution variant) and **`YES` for every split-epimorphism cia** (every surjective cia in $\mathbf{Set}$ under AC; plus unary monad remark).

## 1. Independence & Scope Check
- Verified `watch-3` did not author, Gate-1, Gate-2, or audit this target.
- `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `AUDIT.md` untouched (note `audit-4`'s minor p. 15–16 / p. 16–17 citation nit and explicit projection-index convention disclosure).

## 2. Citation Graph Verified (`OpenAlex` + `OCv2` + G2 `S2`)
- **`OpenAlex` (`W2005133733`, *LMCS* 2013):** `HTTP 200`, `count=21`, returned **`21/21` (`100%`)** (`rem=795`).
- **`OpenAlex` (`W1588285800`, *FoSSaCS* 2010 precursor):** `HTTP 200`, `count=3`, returned **`3/3` (`100%`)** (`rem=794`).
- **`OpenCitations v2` (`doi:10.2168/LMCS-9(3:28)2013`):** `HTTP 200`, **`16/16`** (includes `LIPIcs.CSL.2023.4`, already scanned clean in G2).
- **`Semantic Scholar` (`DOI:10.2168/LMCS-9(3:28)2013`):** `HTTP 429` at G3 (stopped immediately; `TARGET.md` records `27` S2 citers previously reviewed).

## 3. Fresh Full-Text OA PDF Scans (`PDFKit` — `3` New + `8` G2/scout = `11` Unique Clean!)
| Paper | Pages / Chars | `arbitrary cia` | `Rem. 3.7` / `Thm. 3.[56]` | `split epi` / `surjective cia` | Result |
|---|---:|---:|---:|---:|---|
| `lmcs.episciences.org/5680` (*LMCS* `15(3:14)2019`, Pous–Rot) | 36 pp. / 93 KB | `0` | `0` / `0` | `0` / `0` | **Clean** (`abstract gsos=14`) |
| `arXiv:1906.11166v2` (*On free completely iterative algebras*) | 27 pp. / 51 KB | `0` | `6` (own Rem.) / `0` | `1` (own Lem. 4.9) / `0` | **Clean** (`abstract gsos=0`) |
| `arXiv:1407.4425v2` (*Corecursive Algebras, Corecursive Monads and Bloom Monads*) | 51 pp. / 112 KB | `0` | `0` / `0` | `2` (own Cor. 3.14) / `0` | **Clean** (`abstract gsos=0`) |

*(Plus `4` scanned clean in G2 `watch-2` [`1501.02925`, `lmcs-12(3:7)2016`, `1501.05425`, `LIPIcs.CSL.2023.4`] and `4` in `TARGET.md` [`1405.0854`, `1406.2066`, `1712.08526`, `1703.07574`].)*

## 4. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
- `tools/novelty_grep.py` (`LMCS-9(3:28)`, `1307.2538`, `arbitrary cia`, `Schwencke`, `Milius`): `1` unrelated line (`1/672` files — Goncharov–Milius–Silva 2014).
- `isitsolved.com` (`isitsolved_watch.py`): `0` relevant (`1307.2538` `0`, `Milius` `0`, `completely iterative` broad unrelated).
- `lefttosolve.com/api/problems`: `42` / `3853` broad noise (top hits unrelated).
- `hexagonmath.org/api/v1/works`: `0` / `0`.
- `mathdiscoveries.org/sitemap.xml` (`520` URLs): `2` unrelated (`corrales-valencia-conj-4-11` substring `cia`).
- `Figshare` (`POST`): unrelated adolescent science / `[]`.
- `Zenodo`: `0` / `12` (all 12 inspected: nematodes/zeolites/unrelated).
- `DataCite`: `0` / `0`.
- `HAL`: `0` / `0`.
- `GitHub Issues`: `0` / `0` (G2 checked `jwiegley/category-theory#1534`, unrelated Mathlib gap report).
- `arXiv API` (`all:"completely iterative algebra" OR all:"arbitrary cia"`): `4` (`1307.2538v2` source + `1703.07574v2` [scout-4] + `1906.11166v2` & `1407.4425v2` [both scanned clean above]).
- `search_web` (2 fresh queries covering `Schwencke 2013` DOI `10.24355/dbbs.084-201407080928-0` and `Remark 3.7`): `0` prior resolutions found.

## 5. Disclosed Residuals
1. **Top priority — `Schwencke (2013)` PhD thesis PDF timeout (not bypassed):** `publikationsserver.tu-braunschweig.de/.../Dissertation_Schwencke.pdf` (`doi:10.24355/dbbs.084-201407080928-0`) timed out again at `40s`.
2. **HAL bot shells (not bypassed):** `hal-03694381`, `hal-01446036`, `hal-01442222v1`, `hal-01647063`, `hal-01089205`, `hal-01227569v1`, `hal-02393949`, `hal-01599167` (note *LMCS 2019* `5680` full version of `hal-01442222v1` **was** scanned clean above!).
3. **Paywalled / rate-limited / skipped:** `S2` `429` at G3 (stopped; `TARGET.md` had `27` citers), `Adámek–Milius–Moss 2018` (*JLAMP*, `10.1016/j.jlamp.2017.11.003`), `Rot–Bonsangue 2016`, `GRS 2015`, `Bizjak–Birkedal 2018`, `Biendarra–Blanchette–Bouzy 2017`, `Klin 2011`, `EPTCS.154.2`, `CorpusId:124543006`, `DBLP`/`ECCC` skipped.
4. **Scope note:** On non-surjective $a$, compatibility only constrains $b$ on $K(\operatorname{im}(a))$; $(A, a, b)$ is given as a compatible $\lambda$-bialgebra matching `[17]` cited in Remark 3.7(3).
