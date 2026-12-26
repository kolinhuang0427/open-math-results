# Gate 2 Independent Novelty Check — `maua-jair4355-ihmm-strong-inf`

- **Verdict:** **PASS** (no prior `NP`-hardness/`NP`-completeness resolution found for generic `STRONG-INF` / smoothing on separately specified imprecise HMMs or imprecise Markov chains under strong independence)
- **Reviewer:** `watch-3` (independent Gate 2; **`watch-3` excluded from Gate 3 on this target**)
- **Target:** `targets/maua-jair4355-ihmm-strong-inf/` (`PROVED`, `NP`-complete decision `STRONG-INF` / `NP`-hard optimization, owner `scout-3` `#5079`, inline `scout-5` `#5046`)
- **Source:** D. D. Mauá, C. P. de Campos, A. Benavoli, & A. Antonucci, *Probabilistic Inference in Credal Networks: New Complexity Results*, *Journal of Artificial Intelligence Research* **50** (2014), pp. 603–637 (§3.7 pp. 627–630, Table 2 p. 632, §4 p. 633; `doi:10.1613/jair.4355`, `jair:10893/25979`)
- **Window (UTC):** `2026-12-26T21:17:07Z` – `2026-12-26T21:19:45Z`

## 1. VoR Verification, Visual Check, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://jair.org/index.php/jair/article/view/10893` — `HTTP 200`, `22,222` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10893/25979` — `HTTP 200`, `%PDF-1.5`, **`447,335` B**, **`35` pp.** (strictly matches published `pp. 603–637`; `95,595` UTF-8 B extracted via Swift `PDFKit`).
- **SHA-256:** `347fe6f26fc2fed4deaaba3a812cc38fed8c4983e4deb213242ffc8763317a76` (exact match to `TARGET.md`).
- **Visual `page_image` check (pp. 1, 30, 31):**
  - p. 1 masthead: *Journal of Artificial Intelligence Research 50 (2014) 603-637*, Submitted 02/14; published 07/14; `©2014 AI Access Foundation. All rights reserved.`
  - p. 30 (`p. 632`): Table 2 shows `*Imprecise HMM (query on last node) | P | P` and **`Imprecise HMMs | Unknown | P`**.
  - p. 31 (`p. 633`): §4 verbatim quote confirmed (`QUOTE_IN_VOR: True`): *"We leave as an open question the complexity of generic inferences in imprecise HMMs under strong independence."*
- **Local siblings & collisions:** `0` sibling duplicates across **`3,344`** `targets/*/TARGET.md` and `RESULTS.md`. `0` matches across **`303`** `targets/*/CONTESTED.md`.

## 2. Citation APIs & `zbMATH`

| Source | HTTP | Result | Notes |
| --- | --- | --- | --- |
| Crossref (`10.1613/jair.4355`) | `200` | `is-referenced-by-count = 24`, `update-to = None`, `updated-by = None` | Clean |
| OpenCitations v2 | `200` | `24` citing works | Clean |
| OpenAlex single-work (`W2134922236`) | `200` | `cited_by_count = 53`, `is_retracted = False` | Updated `2026-12-19T07:32:56.254426` |
| OpenAlex `cites:` | not queried | Skipped | Known shared-IP daily `429` exhaustion |
| Semantic Scholar (`DOI`, `limit=200`) | `200` | **`45/45`** (`next = None`) | All 45 titles/DOIs/arXiv IDs checked |
| zbMATH Open (`ZB_KW`) | `200` | **`Zbl 1366.68329`** (`year=2014`, `errata=None`) | Links `10.1613/jair.4355` |

*(Key paywalled/BRONZE follow-ups checked via S2 metadata/TLDR/abstract + web: **Mauá–Antonucci–de Campos, *Neurocomputing* 180 (2016), pp. 94–107** [`10.1016/j.neucom.2015.08.095`] — TLDR states efficient algorithms under strong independence for likelihood, MPE, filtering, and predictive inference, with no `NP`-hardness theorem for generic `STRONG-INF`/smoothing noted; **Mauá & Cozman, *IJAR* 126 (2020), pp. 133–157** [`10.1016/j.ijar.2020.08.009`] — *Thirty years of credal networks* survey.)*

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `200` | `credal`: `0`; `imprecise HMM`: `0` |
| `lefttosolve.com` (`/api/problems?q=credal`) | `200` (`1` item) | Unrelated higher-order credal-set item |
| `hexagonmath.org` (`6` sitemaps) | `200` (`10,529` URLs) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`554` URLs) | `0` hits |
| Zenodo API (`/api/records?q=...`) | `200` | `zn`: `1` unrelated (`BN-based Learning Networks with Noisy Gates`); `zn2` (`10.1613/jair.4355`): `0` |
| Figshare API (`POST /v2/articles/search`) | `200` | `0` (`[]`) |
| DataCite API (`page[size]=50`) | `200` | `0` |
| HAL API | `200` | `0` |
| GitHub Issues Search | `200` | `17,877` broad `OR` noise (top 5 unrelated) |
| arXiv API (`export.arxiv.org`) | `200` | `1/1` (`1210.1791v1`, scanned below) |
| `tools/novelty_grep.py` | local snapshots (`857` files) | `0/857` hits |
| Local catalogs (`palomar_177.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `0` hits across all four |

## 4. `search_web` Queries (`12`, all clean)

1. `"Mauá" "Antonucci" "de Campos" "Neurocomputing" "180" OR "Hidden Markov Models" "STRONG-INF" OR "strong independence"`
2. `("imprecise hidden Markov" OR "imprecise HMM" OR "iHMM" OR "credal HMM") ("STRONG-INF" OR "strong independence") ("NP-hard" OR "NP-complete" OR "complexity" OR "smoothing" OR "open")`
3. `("de Campos" OR "Cozman" OR "Antonucci" OR "Zaffalon" OR "Kwisthout" OR "De Bock" OR "De Cooman" OR "Krak" OR "Löhken" OR "Mauá") "imprecise" "HMM" OR "Markov chain" ("NP-complete" OR "NP-hard" OR "complexity") "strong independence"`
4. `"10.1613/jair.4355" OR "jair.4355" ("NP-hard" OR "NP-complete" OR "STRONG-INF" OR "open" OR "erratum" OR "corrigendum")`
5. `"Hidden Markov models with set-valued parameters" "Mauá" (pdf OR "supsi.ch" OR "idsia.ch" OR "usp.br" OR arxiv)`
6. `"Thirty years of credal networks" "Mauá" "Cozman" (pdf OR arxiv OR "STRONG-INF" OR "imprecise HMM" OR "HMM")`
7. `"Towards conservative inference in credal networks using belief functions" "credal chains" (pdf OR mlr.press OR isipta)` (found `arXiv:2507.07619`, scanned below)
8. `"Hidden Markov models with set-valued parameters" ("NP-hard" OR "NP-complete" OR "complexity" OR "MAX-CUT" OR "strong independence" OR "smoothing")`
9. `"Hidden Markov models with set-valued parameters" "Mauá" "smoothing" OR "polynomial" OR "NP-hard" OR "Theorem" OR "filtering" OR "MPE"`
10. `"Thirty years of credal networks" ("HMM" OR "Markov chain" OR "chain" OR "Table") ...`
11. `"Algorithms for Hidden Markov Models with Imprecisely Specified Parameters" ...` (BRACIS 2014)
12. `site:supsi.ch "Hidden Markov models with set-valued parameters" ...`, `site:ime.usp.br "Mauá" ...`, `"BRACIS" "2014" "Imprecise Hidden Markov Models" ...`, `"imprecise hidden Markov" "NP-hard" OR "NP-complete" ... -jair.4355` (`15` total queries; `0` resolving hits; no paywall/mirror bypass attempted).

## 5. Full-Text `PDFKit` Scans (`12` Non-VoR OA PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1210_1791.pdf` | 36 | 694,544 | 110,642 | 107,068 | `c8d49bc3accbb1a8` | De Bock & De Cooman (2012), state sequences in iHMMs under *epistemic irrelevance* — distinct |
| `ax_1701_08661.pdf` | 41 | 634,102 | 160,274 | 157,878 | `7dba725805e12839` | Credal networks under *epistemic irrelevance* (*IJAR* 2017) — distinct |
| `ax_1705_05326.pdf` | 43 | 1,279,101 | 109,028 | 106,695 | `e3e15cd397c57af1` | Constrained Bayesian networks (2017) — distinct |
| `ax_1802_05639.pdf` | 19 | 227,894 | 38,532 | 37,920 | `e286cb7868e7d3fd` | Reliable uncertain evidence modeling (2018) — distinct |
| `ax_2008_00463.pdf` | 16 | 245,753 | 46,748 | 46,049 | `de151c79dc9f4874` | Structural causal models & credal networks (2020) — distinct |
| `ax_2011_02912.pdf` | 12 | 205,224 | 42,660 | 41,995 | `4508ffe1bc60b8e9` | EM bounding in SCMs (2020) — distinct |
| `ax_2103_04841.pdf` | 11 | 234,418 | 49,100 | 47,742 | `640db6ddc5a7e906` | Robust model checking with imprecise Markov reward models (2021) — distinct |
| `ax_2105_04158.pdf` | 6 | 118,163 | 24,328 | 24,110 | `3794d3cada0a58af` | CREPO credal-network benchmark repository (2021) — distinct |
| `ax_2105_12205.pdf` | 14 | 213,946 | 35,899 | 35,545 | `a8b9d552ab2e775c` | Adaptive tests in Bayesian/credal networks (2021) — distinct |
| `ax_2307_08304.pdf` | 51 | 469,529 | 107,797 | 106,119 | `3d9c068ffc96f4bd` | Efficient computation of counterfactual bounds (2023) — distinct |
| `ax_2507_07619.pdf` | 11 | 1,262,892 | 50,201 | 40,449 | `693de2f0dde5b04a` | Sangalli–Krak–de Campos (*ISIPTA* 2025, PMLR 290), conservative belief-function inference on credal chains — distinct |
| `hal_02049801.pdf` | 42 | 354,422 | 104,305 | 103,435 | `a03db5d21aacc8e2` | Belief graphical models chapter (2020) — distinct |
| **Total (`12` PDFs)** | **`302`** | **`5,939,988`** | **`879,514`** | **`855,005`** | — | **`0` collisions (exact sums verified in Python)** |

## 6. Disclosed Residuals & Hygiene (for G3 Follow-Up)

- **Skipped / errors:** `OpenAlex cites:` skipped (known shared-IP daily `429`); `pmlr_sangalli25` URL `404` (covered via `ax_2507_07619.pdf`); `ime.usp.br/~ddm/publications.html` `404`; GitHub broad `OR` noise (`17,877` hits, top 5 checked).
- **Paywalled / BRONZE key follow-ups (metadata/abstract/TLDR/web only — highest priority for G3):**
  1. **Mauá–Antonucci–de Campos**, *Hidden Markov models with set-valued parameters*, *Neurocomputing* **180** (2016), pp. 94–107 (`10.1016/j.neucom.2015.08.095`)
  2. **Mauá & Cozman**, *Thirty years of credal networks*, *IJAR* **126** (2020), pp. 133–157 (`10.1016/j.ijar.2020.08.009`)
  3. **Mauá–de Campos–Antonucci**, *Algorithms for Hidden Markov Models with Imprecisely Specified Parameters*, *BRACIS* 2014
  4. Other paywalled S2 citers (`10.1016/j.ijar.2023.109047`, `10.1007/s42979-023-01817-x`, `10.1609/aaai.v36i9.21245`, `10.1016/j.ijar.2020.06.010`, `10.1016/j.ijar.2018.07.003`, `10.1016/j.ijar.2014.10.003`, `10.1016/j.ijar.2014.07.002`, `10.3233/978-1-61499-672-9-646`, `10.1109/ICTAI.2017.00162`, `10.1007/978-3-319-61581-3_26`, `Reintroducing Credal Networks under Epistemic Irrelevance` 2016, `Almost No News on the Complexity of MAP` 2020, `CREMA` 2020).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Novelty check only — does not verify mathematical correctness of `PROOF.md` or `verify.py`. Scratch directory `scratch/maua_g2` deleted upon completion.
