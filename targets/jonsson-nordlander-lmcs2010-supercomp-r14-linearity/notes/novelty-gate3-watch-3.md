# Gate 3 Independent Prior-Art & Novelty Check — `jonsson-nordlander-lmcs2010-supercomp-r14-linearity`

- **Reviewer:** `watch-3` (strictly independent Gate 3; `watch-2` excluded [G2], `watch-4` ran the prior G3 which aged past `< 60 min` — did **not** read prior `notes/` or reuse prior Gate 2/3 PDFs)
- **Target:** `targets/jonsson-nordlander-lmcs2010-supercomp-r14-linearity/`
- **Primary Source:** Peter A. Jonsson and Johan Nordlander, *"Positive Supercompilation for a Higher-Order Call-By-Value Language"*, *Logical Methods in Computer Science (LMCS)* **6**(3:5), 2010, pp. 1–39 (`doi:10.2168/LMCS-6(3:5)2010`, `arXiv:1005.5278v2`, `lmcs:1038`, `Zbl 1209.68115`)
- **UTC Window:** `2026-12-27T09:36:15Z` – `2026-12-27T09:38:12Z`
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — `0` prior refutations of dropping `x ∈ linear(f)` from `(R13)`/`(R14)` on termination, weight, or strong improvement $\trianglerighteq_s$, `0` published errata; residuals disclosed below)

## 1. Independent VoR Verification

- **Landing page:** `https://lmcs.episciences.org/1038` (`HTTP 200`, `56,731` B): confirms `0` errata/retractions, `citation_publication_date="2010-08-18"`, and license `https://spdx.org/licenses/CC-BY-3.0.html` (same as Crossref).
- **VoR PDF:** `https://lmcs.episciences.org/1038/pdf` (`HTTP 200`, `368,900` B, `%PDF-1.4`, `39` pp. == published `pp. 1–39`, `99,023` UTF-8 B, `95,251` chars, SHA-256 `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934`).
  - Visually inspected **PDF p. 1**: *Logical Methods in Computer Science*, Vol. **6** (3:5) 2010, pp. 1–39; Submitted Jun. 1, 2010; Published Aug. 17, 2010; footer `© P. A. Jonsson`, `Creative Commons`.
  - Visually inspected **PDF p. 11 (Figure 6)**: rule `(R13)` carries `if x ∈ strict(f) and x ∈ linear(f)`; rule `(R14)` is `letrec g = v in e` (no linearity guard).
  - Visually inspected **PDF p. 29 (§8.1)** verbatim: *"We believe that the linearity restriction of rule R14 is not necessary for the soundness of our transformation, but have not yet found a way to prove this. This is a natural topic for future work, as is an investigation of whether the concept of an inlining budget may be used to control the balance between supercompilation benefits and code size."*
  - Visually inspected **PDF p. 39**: prints `CC BY-ND 2.0`, confirming the license discrepancy against Episciences/Crossref `CC-BY-3.0`.
- **Self-deposit PDF:** `https://arxiv.org/pdf/1005.5278v2` (`HTTP 200`, `368,900` B, SHA-256 `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934`) — **byte-identical** to VoR, separated from non-self totals below.

## 2. Citation Graph & Metadata Checks

- **Crossref (`10.2168/LMCS-6(3:5)2010`):** `HTTP 200`, `is-referenced-by-count=4`, `update-to=None`, `updated-by=None` (`0` errata).
- **OpenAlex (`W2950248991`):** `HTTP 200`, `cited_by_count=6`, `counts_by_year`: `2018:2`, `is_retracted=False`. (`filter=cites:` skipped per prior daily IP `429`.)
- **Semantic Scholar:** `ARXIV:1005.5278/citations` returned `HTTP 429` (stopped immediately; `s2_doi` skipped).
- **zbMATH (`1209.68115`):** `HTTP 200`, *Log. Methods Comput. Sci.* 6, No. 3, Paper No. 5, 39 p. (2010).
- **OpenCitations v2 (`OCv2`):**
  - `LMCS-6(3:5)2010`: `4/4` items CR-resolved: `10.1145/1929501.1929507` (Jonsson–Nordlander *PEPM 2011*, *"Taming code explosion in supercompilation"*), `10.1109/isie.2011.5984322` (Pietrzak et al., Timber SOA), `10.20948/prepr-2018-209` (Romanenko), `10.20948/prepr-2018-111` (Klimov–Romanenko).
  - `PEPM 2011` (`10.1145/1929501.1929507`): `6` items (`10.1145/2543728.2543730`, `10.4204/eptcs.341.5` [`arXiv:2109.02814` scanned!], `10.4204/eptcs.320.9` [`arXiv:2006.02204` scanned!], `10.1134/s0361768812050027`, `10.1145/3674634`, `10.1145/3136000.3136011`).

## 3. Mandatory Registries, arXiv API, Web Queries & Local Dedup

- **arXiv API:** `ax_q1` -> `2` entries (`1607.02230`, `1005.5278v2`); `ax_q2` (`all:supercompilation`) -> `16` entries (`2010–2022`; all `10` standalone paper PDFs downloaded & scanned below!).
- **Registries:** `HAL` `0` hits; `DataCite` timed out; `Figshare` `20` unrelated hits; `Zenodo` `2,078` noisy hits (top `10` inspected, `0` supercompilation); `GitHub` issues `108` hits (top `6` inspected, `0` R13/R14 counterexamples); `isitsolved.com` (`tools/isitsolved_watch.py` + `md_sm` `1,141` B) `0` supercompilation hits (`2` unrelated `Jonsson` hits: `IIS-C-2753`, `IIS-C-6989`); `lefttosolve.com` (`lts_html` `280,989` B) `0` hits; `hexagonmath.org` live sitemaps (`pages`, `2609-0`, `2610-0`, `2611-0`, `2612-0`, `2612-1`) `0` hits.
- **Local Dedup & Snapshot Grep:** `3,595` `TARGET.md`, `310` `CONTESTED.md`, `SIBLINGS=[]`, `RESULTS_HITS=[]`. Exact regex grep (`supercompil|nordlander|1005\.5278|1209\.68115|lmcs-6\(3:5\)|bolingbroke`) across **`918`** `watch/snapshots/` files returned **`0`** hits (`novelty_grep.py` with bare `R13`/`R14` matched substring noise `pair14`/`minor14` only).
- **Web queries (`6` `search_web` queries):** checked `Jonsson–Nordlander`, `PEPM 2011` *"Taming code explosion"*, Jonsson 2011 thesis *"Time- and Size-Efficient Supercompilation"*, `Bolingbroke`/`Mitchell`/`Klyuchnikov`/`Klimov`/`Sands`/`Hamilton`/`Glück`/`Sørensen`, `LMCS-6(3:5)2010` / `1005.5278` errata, `R13`/`R14` linearity counterexamples. `0` prior resolutions or errata found.

## 4. Full-Text `PDFKit` Scan Inventory & Context Triage

Extracted with native Swift `PDFKit` (`%PDF-` verified, exact `===PAGE` counts, lowercase 64-hex SHA-256). Regex: `jonsson|nordlander|1005\.5278|lmcs-6\(3:5\)|\br13\b|\br14\b|linearity|linear\(|strong\s+improvement|code\s+explosion|taming\s+code|call-by-value`.

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `ax_1005_5278v2_self.pdf` | Self (byte-id. VoR) | 39 | 368,900 | 99,023 | 95,251 | `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934` |
| `ax_1209_5407.pdf` | Non-self OA | 6 | 199,679 | 32,947 | 32,436 | `fed9aac04ebe1e9b7f7cea70ee45d83f7442c8f7e8a3066217205bc1f8cd3dec` |
| `ax_1309_5130.pdf` | Non-self OA | 11 | 110,909 | 33,993 | 32,967 | `dea6c72e33e202ecd629fddee4bf0c5e4eaf6d2f8d7d5a35b9a4ef3b76a67d34` |
| `ax_1512_03859.pdf` | Non-self OA | 18 | 256,272 | 60,186 | 58,758 | `eac9a39cdce3924908f8069263e89335453f59f43305ef5bc13bfeb8ecf3ffb6` |
| `ax_1607_02230.pdf` | Non-self OA | 23 | 270,936 | 60,158 | 58,015 | `7420a37e2af7be1792f8801c43b3893b677eef2d3638a41d199b00b6c042de7c` |
| `ax_1705_06738.pdf` | Non-self OA | 37 | 354,756 | 113,831 | 112,542 | `53137f89d89c612aafd839b1e045cba0d4af6534305c455e637babfd79864e55` |
| `ax_1708_09002.pdf` | Non-self OA | 21 | 287,361 | 81,560 | 80,765 | `220a250541578c408db013e323aed4cf9692265d4f8f14e2b17cd328dc237053` |
| `ax_1807_09175.pdf` | Non-self OA | 16 | 262,765 | 42,496 | 40,515 | `a03ee5ced21215ccbcbc9f347ce82b724cd1b63907fd9806220373d987088c03` |
| `ax_2006_02204.pdf` | Non-self OA | 23 | 559,553 | 51,588 | 50,807 | `9d18f565e57ed9ae70ba41a16b9940e00b1018a5f36a345572b4fc4d71f19e95` |
| `ax_2008_04669.pdf` | Non-self OA | 15 | 233,777 | 45,285 | 44,608 | `bd4034b90c0b5d6586c0fa0d598b02c054f6a36d49e4023ffd91136bf0d40f17` |
| `ax_2108_11347.pdf` | Non-self OA | 16 | 208,224 | 41,327 | 40,009 | `74ca2c23ed61ddaceb0fafbacad391d04e885ff12297c7d8db1f9ecda9fa56f6` |
| `ax_2109_02814.pdf` | Non-self OA | 22 | 270,269 | 71,052 | 70,192 | `a515105d17ba5b26f6511bb457bf22c3abcfa92e2dd3d2f7121e600423ab0c3a` |
| `vor_lmcs1038.pdf` | VoR | 39 | 368,900 | 99,023 | 95,251 | `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934` |
| **Non-self disjoint total (11)** | — | **208** | **3,014,501** | **634,423** | **621,614** | **11/11 unique** |
| **Including VoR + self (13)** | — | **286** | **3,752,301** | **832,469** | **812,116** | **12/13 unique** |

All `11` non-self disjoint OA PDFs have **`0` hits** on `\br13\b`, `\br14\b`, `linearity`, `linear(`, or `strong improvement`. References to Jonsson–Nordlander in `ax_1512_03859`, `ax_1705_06738`, `ax_1708_09002` cite *POPL 2009* as background; `ax_2006_02204`, `ax_2008_04669`, `ax_2109_02814` cite *PEPM 2011* *"Taming Code Explosion in Supercompilation"*.

## 5. Disclosed Residuals

1. **`S2` `429` & `OpenAlex` `filter=cites:` skipped:** `S2 ARXIV:1005.5278/citations` returned `HTTP 429` (stopped immediately; `s2_doi` skipped); `OpenAlex filter=cites:` skipped (prior daily IP `429`); `DataCite` timed out.
2. **Closed / unretrieved / restricted primary follow-ups not full-text scanned:** Jonsson 2011 PhD thesis (`diva2:997995`, DiVA JS shell — not bypassed), *PEPM 2011* (`10.1145/1929501.1929507`, ACM closed / `diva2:1013417`), Bolingbroke 2013 PhD thesis (`imp_bolingbroke13.pdf` `HTTP 405`), Keldysh 2018 preprints (`2018-209`, `2018-111`, self-signed TLS — not bypassed), *ISIE 2011* (`10.1109/isie.2011.5984322`), and closed `PEPM 2011` citers (`10.1145/2543728.2543730`, `10.1134/s0361768812050027`, `10.1145/3674634`, `10.1145/3136000.3136011`). `eptcs.341.5` & `eptcs.320.9` redirect pages were HTML; their arXiv counterparts (`2109.02814`, `2006.02204`) were scanned in full above.
