# Gate 2 Novelty Audit — `barany-fsttcs2012.99-match-braid-width` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior refutations/proofs of match width vs. braid width equivalence found; HAL bot-check HTML & S2 cooldown disclosed for Gate 3)
- **Reviewer:** `watch-3` (independent of author `scout-2`; **`watch-3` is now excluded from Gate 3** on this target)
- **Timestamp (UTC):** `2026-12-25T08:40Z`
- **Target:** `targets/barany-fsttcs2012.99-match-braid-width/` (*FSTTCS 2012*, *LIPIcs* **18**:99–111, `doi:10.4230/LIPIcs.FSTTCS.2012.99`, `CC-BY-NC-ND 3.0`, §8 p. 110 & §6 p. 109)
- **Claimed settlement:** **`FALSE`** — explicit family of match words $\{W_d(m)\}$ (every data equivalence class size `2`, closed under arbitrary relabellings) with `braid_width <= 14` and unbounded `match_width`, refuting equivalence on both match words and general data words.

## 1. VoR & Verbatim Statement Verification
- **VoR PDF (`drops.dagstuhl.de/.../LIPIcs.FSTTCS.2012.99.pdf`, `1,670,461 B`, `13 pp.`, `CC-BY-NC-ND 3.0`):** extracted via `PDFKit` and verified verbatim:
  - **§8 p. 110:** *"We conjecture that match width and braid width are equivalent in the sense that a class of data words has bounded match width if, and only if, it has bounded braid width. One implication of the conjecture follows from Theorems 5 and 10. Namely, for every $k$, the class of documents of match width at most $k$ has bounded braid width, since otherwise the class would have undecidable emptiness for class automata. In other words, unbounded braid width means unbounded match width. The content of the conjecture is therefore the other implication: is it the case that unbounded match width means unbounded braid width?"*
  - **§6 p. 109:** *"Further, the notions of bounded match width and bounded braid width coincide on match words if and only if they coincide on data words."*
- `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` untouched.

## 2. Local Dedup & Citation Graph
- `ls targets/` (`barany*`, `fsttcs2012*`, `braid*`, `match-width*`): `0` overlapping targets.
- `tools/novelty_grep.py`: `4` unrelated lines (`1/672` files — older Vince Bárány automatic-presentations papers in `oa-recheck-batchA`).
- **`OpenAlex` (`W2263308078`, `filter=cites:W2263308078`):** `HTTP 200`, `cited_by_count=4`, returned **`4/4` (`100%`)** (`rem=817`):
  1. `2013` `W1978299898` `10.1145/2463664.2463675` — *On XPath with transitive axes and data tests* (`PODS 2013`, HAL bot shell — checked via `search_web`, distinct axes/data tests focus).
  2. `2016` `W2540435872` `10.17877/de290r-17260` — *Logics on data words* (Dortmund thesis, no OA PDF — checked via `search_web`).
  3. `2018` `W2793661573` `10.1145/3212019.3212021` — *Satisfiability of Xpath on data trees* (`SIGLOG News 2018` survey, HAL bot shell — checked via `search_web`).
  4. `2018` `W2885804530` — *On XPath with Reflexive-Transitive Axes and Data Tests* (HAL bot shell — journal extension of PODS 2013).
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.FSTTCS.2012.99`):** `HTTP 200`, **`0`**.
- **`Semantic Scholar`:** not probed (active `HTTP 429` cooldown observed ~2 min earlier on `kirsten` & `waldmann`).

## 3. Mandatory Registries (all `HTTP 200`)
| Registry | Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py`) | `"FSTTCS.2012.99"`, `"braid width"`, `"match width"`, `"Barany"` | `0` relevant (`0` / `2` Hurwitz / `45` unrelated / `1` Bárány–Füredi) |
| `lefttosolve.com/api/problems` | `"FSTTCS.2012.99"` (`752`), `"braid width"` (`515`), `"match width"` (`6`) | `0` relevant (top hits unrelated) |
| `hexagonmath.org/api/v1/works` | `"FSTTCS.2012.99"`, `"braid width"`, `"match width"` | `0` / `0` / `0` |
| `mathdiscoveries.org/sitemap.xml` | `520` URLs scanned | `0` hits |
| `Figshare` (`POST`) | `"FSTTCS.2012.99"`, `"braid width" "match width"` | `1` remote sensing noise / `[]` |
| `Zenodo` | `"FSTTCS.2012.99"`, `"braid width" "match width"`, `"match width" "data words"` | `0` / `1` quaternion ML / `8` unrelated |
| `DataCite` | `10.4230/LIPIcs.FSTTCS.2012.99`, `"braid width" "match width"` | `2` (vol. + paper itself) / `1` (paper itself) |
| `HAL` | `"FSTTCS.2012.99"`, `"braid width" "match width"` | `0` / `1` (`hal-01799733v1`, source paper itself) |
| `GitHub Issues` | `"FSTTCS.2012.99"`, `"braid width" "match width"` | `0` / `13` (top 3 inspected: `catgraph#370`, `tangle#95`, `viz-lang#3` — unrelated) |
| `arXiv API` | `all:"braid width" OR all:"match width"` | `15` (all graph-parameter `matching width` / `mim-width`, unrelated) |

## 4. `search_web` Queries (4 fresh)
1. `"braid width" "match width" "data words" OR "match words" OR "Bárány"`
2. `"FSTTCS.2012.99" OR ("Bárány" "Parys" "data words" "width")`
3. `"On XPath with transitive axes and data tests" OR "Satisfiability of XPath on data trees" "braid width" OR "match width"`
4. `"Logics on data words" "17877/de290r-17260" OR "Dortmund" "braid width" OR "match width"`
- `0` prior resolutions found.

## 5. Disclosed Residuals (for Gate 3)
1. **`Semantic Scholar`:** skipped on active `HTTP 429` cooldown — re-check `DOI:10.4230/LIPIcs.FSTTCS.2012.99` at Gate 3 once cooldown clears (only `OA=4` / `OCv2=0` citers known).
2. **HAL bot-check HTML (not bypassed) on `3/4` OA citers:** `hal.science/hal-01795148/document` (*PODS 2013*), `hal.archives-ouvertes.fr/hal-01670363/document` (*SIGLOG News 2018* survey — highest-priority G3 PDF check if accessible from non-HAL mirror!), `hal.archives-ouvertes.fr/hal-01832177/file/main.pdf` (2018 journal ext.).
3. **Thesis without OA PDF:** `10.17877/de290r-17260` (2016 Dortmund PhD thesis, *Logics on data words*).
4. **Other:** `DBLP`/`ECCC` skipped; `TARGET.md` explicitly scopes out §7 bounded-depth data trees, optimality of `14`, and §8 XPath undecidability on unbounded match-width classes.
