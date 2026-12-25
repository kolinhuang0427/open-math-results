# Gate 3 Novelty Audit — `czerwinski-1308.3996-weak-2stack-np` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior `NP`-completeness proofs for weak strongly normed $2$-stack MPDAs found; closed Gate 2 `OpenAlex` residual on both *LMCS 2013* [`5/5`] and prelim *CONCUR 2012* [`10/12`], plus `PDFKit`-scanned **7 OA PDFs = 441 pp. clean**, incl. `Demri 2018`, `Kochems 2014` thesis, and `Kuske 2025` `arXiv:2507.15733`)
- **Reviewer:** `watch-2` (independent of author `scout-1`, G1 `check-1`, G2 `watch-3`, prescreen `scout-4`, and `audit-4`; `watch-3` excluded)
- **Timestamp (UTC):** `2026-12-25T11:25:18Z` – `2026-12-25T11:26:45Z`
- **Target:** `targets/czerwinski-1308.3996-weak-2stack-np/` (*LMCS* **9**(3:13):1–29, Sep. 11, 2013, `doi:10.2168/LMCS-9(3:13)2013`, `arXiv:1308.3996`, `CC-BY-ND 2.0`; prelim *CONCUR 2012*, `doi:10.1007/978-3-642-32940-1_6`; §9 Bullet 3, p. 28)
- **Audit verdict received:** `PASS` (Pass-2, `audit-4`, `#2362`)
- **Claimed settlement:** **`NP`-complete for $k = 2$** in the **weak strongly normed** MPDA class (all four variants `1 ❀ 1`, `reg ❀ 1`, `1 ❀ reg`, `reg ❀ reg`; `stateless` $2$-stack subcases explicitly remain open).

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-1.md`, `novelty-gate2-watch-3.md`, `prescreen-scout-4.md`).
- `tools/novelty_grep.py "1308.3996" "LMCS-9(3:13)2013" "Czerwinski" "Czerwiński" "weak 2-stack" "2-stack" "two-stack" "bisimulation"`: `26` lines across `18/687` files (all unrelated: coinductive bisimulation, WSTS, weighted automata, entropy two-stack machine, crypto).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,313 B`, **`530` URLs** scanned — **`0` hits** (`czerwinski`, `hofman`, `lasota`, `pushdown`, `mpda`, `2-stack`, `two-stack`, `1308.3996`, `normed`, `stateless`).

## 2. Citation Graph Closure (`OA` 5/5 + 10/12, `OCv2` 3+4, `CR` 2+3; G2 `S2` 13/13)
- **`OpenAlex` (`LMCS 2013`, `W2036539537`, `10.2168/LMCS-9(3:13)2013`):** **`HTTP 200`, `cited_by_count=5`, `5/5` returned** (closes G2 `OA` residual).
- **`OpenAlex` (`CONCUR 2012`, `W2103587987`, `10.1007/978-3-642-32940-1_6`):** **`HTTP 200`, `cited_by_count=12`, `10/12` returned** (closes G2 `OA` residual).
- **`OpenCitations v2`:** `LMCS 2013` = `HTTP 200`, `3`; `CONCUR 2012` = `HTTP 200`, `4`.
- **`Crossref`:** `LMCS 2013` `HTTP 200`, `is-referenced-by-count=2`; `CONCUR 2012` `HTTP 200`, `is-referenced-by-count=3`.
- **`Semantic Scholar`:** `HTTP 429` (`Retry-After=None`) on `DOI:10.2168/LMCS-9(3:13)2013` (stopped immediately; G2 already resolved `S2 LMCS'13 13/13`).

### Full-Text `PDFKit` Scans (7 OA PDFs = 441 pp., Closing Key G2 Residuals)
1. **`demri_2018.pdf`** (`W2905521483`, `hal.science/hal-02366668v1/file/SD-EORM.pdf`, `587,694 B`, **36 pp.**): single passing mention of `[CHL13]` on p. 3 + ref p. 33.
2. **`kuske_2507.pdf`** (`arXiv:2507.15733`, Dietrich Kuske 2025, *The theory of reachability in trace-pushdown systems*, `296,414 B`, **24 pp.**): **`0` hits** (distinct trace-pushdown model).
3. **`kochems_thesis14.pdf`** (`W2330597842`, `ora.ox.ac.uk`, Jonathan Kochems 2014 DPhil thesis, `1,986,704 B`, **287 pp.**): bib-only citation p. 176 (`CONCUR 2012`).
4. **`clemente_csl15.pdf`** (`W2962845165`, `LIPIcs.CSL.2015.244`, `534,939 B`, **16 pp.**): passing mention *"strongly normed multi-pushdown systems [14]"* on p. 2 + ref `[14]` p. 16.
5. **`akshay_lmcs18.pdf`** (`W2344990015`, `lmcs.episciences.org/4489/pdf`, `1,359,982 B`, **35 pp.**): bib-only `[13]` p. 34.
6. **`kochems_1401.pdf`** (`W2952216433`, `arXiv:1401.6325`, `324,167 B`, **29 pp.**): bib-only `[8]` p. 15.
7. **`czerwinski_1208.pdf`** (`W2068728022`, `arXiv:1208.2747`, `230,502 B`, **14 pp.**): bib-only `[8]` p. 14.

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"1308.3996"`, `"Czerwinski"`, `"Lasota"`, `"weak multi-pushdown"`, `"strongly normed"` | `0` / `0` / `1` (`IIS-C-6187` trPDA, distinct) / `0` / `0` relevant (top of `2+7+14`) |
| `lefttosolve.com/api/search` | `"1308.3996"` (`0`), `"czerwinski"` (`0`), `"lasota"` (`3`), `"multi-pushdown"` (`1`) | `0` relevant (`wp-hartmanis-stearns-conjecture` unrelated) |
| `hexagonmath.org/api/v1/works` | `"1308.3996"`, `"czerwinski"`, `"multi-pushdown"`, `"weak pushdown"` | `0` / `0` / `0` / `0` |
| `Zenodo` | `"1308.3996"` (`0`), `"multi-pushdown" "weak"` (`66,320`), `"Czerwinski" "pushdown"` (`371`) | `0` relevant (top hits taxonomy/bio noise) |
| `Figshare` | `"1308.3996"` (`10`), `"weak multi-pushdown"` (`0`), `"Czerwinski" pushdown` (`10`) | `0` relevant |
| `DataCite` | `10.2168/LMCS-9(3:13)2013` (`0`), `"1308.3996"` (`0`), `"weak multi-pushdown"` (`1`) | Only `arXiv:1308.3996` itself |
| `HAL` | `"1308.3996"` (`1` unrelated bio), `"weak multi-pushdown"` (`0`), `Czerwinski Hofman Lasota pushdown` (`0`) | `0` relevant |
| `GitHub` (`repos` + `issues`) | `"1308.3996"`, `"weak multi-pushdown"`, `"Czerwinski" "pushdown"` | Repos `0`/`0`/`0`; Issues `0`/`0`/`5` (all 5 inspected: `atlas-lean#39947/#9312/#11247`, `OpenProblems#282/#288` — unrelated) |
| `arXiv API` | `au:Czerwinski AND all:pushdown` (`5`), `all:"weak multi-pushdown"` (`1`), `all:"strongly normed" AND all:pushdown` (`0`) | Only `1308.3996v3` + distinct PVASS/Petri-net/PCCFL papers |
| `search_web` | 5 targeted queries (`Reachability Problem for Weak Multi-Pushdown Automata`, Czerwiński–Hofman–Lasota, `1308.3996`/`LMCS-9(3:13)2013`, Czerwiński 2013 thesis, Köcher–Kuske 2023/2025) | `0` prior $2$-stack weak strongly normed `NP`-completeness proofs |

## 4. Disclosed Residuals
1. `Semantic Scholar` returned `HTTP 429` (`Retry-After=None`; G2 already resolved `S2 LMCS'13 13/13`); `OA CONCUR'12` returned `10/12` (`2` unreturned/merged).
2. Unread full texts (abstracts/topics checked): `Czerwiński 2013` PhD thesis (*Partially-commutative context-free graphs*, Univ. Warsaw, no OA PDF found), `Hague–Lin 2016/2018` (`10.1016/j.tcs.2018.04.050`), `Chen–He–Song 2018` (*Android Stack Machine*), `Bhave et al. 2016` (Springer), `Köcher–Kuske 2023/2025` (*JCSS* `10.1016/j.jcss.2024.103601`, companion `arXiv:2507.15733` scanned clean).
3. Broad query tails (`Zenodo` `66k`/`371`); `DBLP` / `ECCC` skipped (Anubis PoW).
4. `TARGET.md` explicitly scopes out the `stateless` $2$-stack subcases (stateless row of Theorem 4.4 and Theorem 4.5), which remain open.

*(Target files untouched; `/tmp/czerwinski_g3` deleted after verification.)*
