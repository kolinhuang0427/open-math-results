# Gate 3 Final Novelty Audit — `moser-0904.0570-dp-double-exp`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-4`)
- **UTC:** `2026-12-25T09:54:21Z`
- **Verdict:** **`PASS`** — `0` prior improvements of `Theorem 5.13` (*LMCS* **7**(3:01):1–38, 2011, p. 17) from triple- to double-exponential derivational complexity found. Closed Gate 2's **`OpenAlex`** (`W2119602299 17/17` of `20`, merging VoR + `arXiv:0904.0570`), **`GitHub`**, and **`arXiv API`** residuals, **and `PDFKit`-scanned `6` new OA citing PDFs (`214 pp.`) clean** — bringing total scanned OA citers to **`11` unique full texts** alongside Gate 2's `5` — including the authors' own follow-up *RTA 2011* (`LIPIcs.RTA.2011.235`, still stating the **triple-exponential** bound!), *RTA 2013* (conf version of paywalled *JSC 2015*), and brand-new April 2026 `arXiv:2604.22844`.

## 1. Primary Source Verification

- **Journal VoR:** Georg Moser & Andreas Schnabl, *"The Derivational Complexity Induced by the Dependency Pair Method"*, *LMCS* **7**(3:01):1–38 (2011), `doi:10.2168/LMCS-7(3:1)2011`, `arXiv:0904.0570v5` (pure OA). Verbatim `Theorem 5.13` / p. 17 conjecture verified in Gate 2 and `AUDIT.md`.

## 2. Citation Graph & Newly Closed Full-Text OA Scans (`11` Unique OA PDFs/Sources Clean!)

- **`OpenAlex` (`W2119602299`, `rem=712`):** Both `doi:10.2168/LMCS-7(3:1)2011` and `arXiv:0904.0570` resolve to `W2119602299` (`cited_by_count=20`, `filter=referenced_works:W2119602299&per_page=100` returned **`17/17`**, `3/20` index gap disclosed).
- **`OpenCitations` (`OCv2`, `10.2168/LMCS-7(3:1)2011`):** `HTTP 200`, `10/10` (consistent with Gate 2).
- **6 newly downloaded & `PDFKit`-scanned OA PDFs (all clean):**
  1. **`Rahnama (2026)`** (`arXiv:2604.22844`, *Observer Determinacy of Termination Certificates*, **72 pp., `284,111` chars**): `double-exp=0`, `triple-exp=0`, `elemwall=0` (`5.13` = Remark 15.13). **Clean.**
  2. **`Moser (2017)`** (`LIPIcs.FSCD.2017.2`, *Uniform Resource Analysis by Rewriting*, **10 pp., `32,577` chars**): `double-exp=0`, `triple-exp=0`, `5.13=0`. **Clean.**
  3. **`Avanzini & Moser (2013)`** (`LMCS 9(4:9)2013`, *Polynomial Path Orders*, **42 pp., `122,748` chars**): `double-exp=2` (POP* / Hofbauer–Lautemann `R_dc` lower bounds only), `triple-exp=0`, `5.13=0`. **Clean.**
  4. **`Winkler, Zankl & Middeldorp (2013)`** (`LIPIcs.RTA.2013.335`, *Beyond Peano Arithmetic*, **17 pp., `44,381` chars** — conf version of paywalled *JSC 2015*): `double-exp=1` (polynomial interpretations / KBO only), `triple-exp=0`, `5.13=0`. **Clean.**
  5. **`Moser & Schnabl (2011)`** (`LIPIcs.RTA.2011.235`, **16 pp., `50,137` chars**): explicitly still refers to `[15, 16]` as giving a *"triple exponential upper complexity bound on the most basic version of the dependency pair method"*. **Clean.**
  6. **`Hirokawa & Moser (2011)`** (`arXiv:1102.3129`, *Automated Complexity Analysis Based on the Dependency Pair Method*, **37 pp., `91,835` chars**): `double-exp=0`, `triple-exp=0` (`5.13` = Corollary 5.13 on RMIs). **Clean.**
- Combined with Gate 2's 5 scanned OA citers (`arXiv:2307.14036`, `LIPIcs.RTA.2015.23`, `LMCS 13(1:6)2017`, `LIPIcs.CSL.2012.62`, `arXiv:1302.0973`), **`11` unique citing works** are full-text verified clean.

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "0904.0570" "LMCS-7(3:1)2011" "elemwall" "Derivational Complexity Induced by the Dependency Pair"`:** `# 0 lines across 0/677 files in 0.08s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'0904.0570'` -> `{}`; `'LMCS-7(3:1)2011'` -> `{}`; `'Derivational Complexity Induced by the Dependency Pair'` -> `{'report': 24}` (unrelated top 20: prime sums, Fock space, `rh-lean-roadmap`, `PSL(3,8)`, Erdős #336, `2510.00020`).
- **`lefttosolve.com`:** `'0904.0570'` (`0`), `'LMCS-7(3:1)2011'` (`335`, fuzzy noise).
- **`hexagonmath.org`:** `0` across both queries.
- **`mathdiscoveries.org/sitemap.xml`:** `2` substring matches (`0904` inside `1612.09045` Krishnapur–Sarkar anticoncentration — unrelated).
- **`Figshare` (`POST`):** `"0904.0570"` (`29721332`, insider trading), `"LMCS-7(3:1)2011"` (`[]`), phrase (`[]`).
- **`Zenodo`:** `"0904.0570"` (`0`), `"LMCS-7(3:1)2011"` (`0`), phrase (`1224`, broad noise).
- **`DataCite`:** `0` across all 3 queries.
- **`HAL`:** `"0904.0570"` (`1`, self), `"LMCS-7(3:1)2011"` (`0`), phrase (`0`).
- **`GitHub Issues`:** `"0904.0570"` (`0`), phrase (`0`), `"LMCS-7(3:1)2011"` (`1`: **`facebookresearch/atlas-lean#42602`**, inspected in full — *"Expand the analytic-machine convergence problem"*, BSS machines / Gärtner–Ziegler, unrelated).
- **`arXiv API`:** `HTTP 200`, `2` entries (`0904.0570v5` self, `1103.5082v1` = `LIPIcs.RTA.2011.235` scanned clean above).

## 4. `search_web` Queries (3 fresh queries, all clean)

1. `"Derivational Complexity Analysis Revisited" "Schnabl" pdf OR "diglib.uibk" OR "obvsg" OR "cl-informatik" OR "uibk"` -> no public thesis PDF indexed (`cl-teaching.uibk.ac.at` returns lecture handouts/2009 slides only).
2. `"The Derivational Complexity Induced by the Dependency Pair Method" "double exponential" OR "doubly exponential" OR "triple" OR "5.13"` -> no improvement found.
3. `"Moser" "Schnabl" "0904.0570" OR "dependency pairs" "2^{2^" "derivational complexity"` -> only `0904.0570` itself.

## 5. Disclosed Residuals

1. **Andreas Schnabl (2012) Ph.D. thesis** (*Derivational Complexity Analysis Revisited*, Univ. of Innsbruck): no public PDF indexed (remains top-priority uninspected residual).
2. **Paywalled `OA`/`OCv2` citers:** `Frohn et al.` (*JAR*'16), `Lucas` (*JAR*'21 & *JLAMP*'21), `Zankl–Winkler–Middeldorp` (*JSC*'15; conf `RTA.2013.335` scanned clean above), `Middeldorp–Moser–Neurauter` (*LNCS* 2011 JSR), plus `I&C` 2016 VoR diff vs. `1302.0973`.
3. **Other uninspected / unavailable:** `Koprowski & Waldmann (2009)` (*Acta Cybern.*, predates 2011), `OA` `3/20` index gap, `Semantic Scholar` not re-queried (cooling `429`), `DBLP`/`ECCC` skipped.
