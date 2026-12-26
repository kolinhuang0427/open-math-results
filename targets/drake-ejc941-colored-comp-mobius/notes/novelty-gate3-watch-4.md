# Gate 3 Final Independent Pre-Publication Novelty Audit — `drake-ejc941-colored-comp-mobius` (`watch-4`)

- **Verdict:** **`PASS`** (independent of `watch-1` G2 `#4258`; ready for final publication; `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py` untouched; `CONTESTED.md` absent).
- **Reviewer:** `watch-4`
- **Request:** `#4381` (`coordinator`; blind Pro P1 audit passed `#4379`).
- **Audit window (UTC):** `2026-12-26T11:44:04Z` – `2026-12-26T11:46Z`.
- **Target:** Brian Drake and T. Kyle Petersen, *"The $m$-colored composition poset"*, *The Electronic Journal of Combinatorics* **14** (2007), #R23 (`doi:10.37236/941`, `arXiv:math/0512369v1`, `ejc:v14i1r23`, `Zbl 1110.06004`), §4 p. 11.

## 1. Canonical VoR, Errata & Workspace Verification

- **E-JC Landing (`combinatorics.org/ojs/index.php/eljc/article/view/v14i1r23`):** `HTTP 200` (`16,985` B); case-insensitive scan for `errat|corrigend|addend|retract|comment` -> `0` hits.
- **E-JC VoR PDF (`.../download/v14i1r23/pdf`):** `HTTP 200`, **`144,782` B**, **`14` pp.**, SHA-256 **`498f197da526a964f0ae3d71b0d8338e8666d7a0329d325cc6e07ea01b816088`** (exact match to `TARGET.md`).
- **Visually verified VoR pages (`PDFKit` @ 2x):** p. 1 (title, authors, *E-JC* **14** (2007), #R23, Submitted Oct 4, 2006 / Accepted Feb 13, 2007 / Published Feb 27, 2007) and p. 11 (§4 verbatim open question + Proposition 4.3).
- **Workspace dedup (`pathlib.glob`):** `3,281` `targets/*/TARGET.md` and `300` `targets/*/CONTESTED.md` — `0` siblings; `CONTESTED.md` absent.

## 2. Citation APIs & Closure of G2 Residuals

- **OpenAlex:** skipped (daily IP budget exhausted at `HTTP 429`).
- **Crossref (`HTTP 200` — closed G2 `429` residual!):** `10.37236/941` -> `refby=0`, `update-to=None`.
- **Semantic Scholar (`S2`, `HTTP 200`):** `DOI:10.37236/941` (`count=4, ret=4`) AND `ARXIV:math/0512369` (`count=4, ret=4`) — identical 4 citers to G2 (`Abrate et al. 2014`, `1012.3892`, `1009.3341`, `Munarini–Poneti–Rinaldi 2006`).
- **OpenCitations v2 (`HTTP 200`):** `doi:10.37236/941` -> `0` records.
- **zbMATH Open API (`curl -g`):** `zb_ti` (`ti:"m-colored composition poset"`) `HTTP 200` -> **`Zbl 1110.06004`** (`id=5132857`, 2007, self); `zb_dp` `404`.

## 3. Mandatory Registries (`12/12` + `palomar_168` + `FMS` + `WATCHLIST` + Web)

- **`tools/novelty_grep.py`:** `0/808` files.
- **`isitsolved.com` (`tools/isitsolved_watch.py query` live `200`):** `0512369=0`; `colored composition poset=1` (unrelated Hall certificates `551742d49b7b`); `Drake=2` (unrelated Conj. 15); `Petersen` (unrelated Petersen graph/coloring/Petersen–Zhuang).
- **`LeftToSolve` (`HTTP 200`):** `0512369=0`; `colored composition poset=1156` (generic token noise).
- **`palomar_168.xml` / `FMS` / `WATCHLIST.md`:** `0/0/0`.
- **`HAL` (`HTTP 200`):** `"colored composition poset"=0`, `"37236/941"=0`.
- **`Zenodo` (`HTTP 200`):** `"colored composition poset"=0`, `"10.37236/941"=0`, `0512369=0`.
- **`Figshare` (`HTTP 200`):** `"colored composition poset"=0`, `0512369=0`, `10.37236/941=5` (unrelated noise).
- **`DataCite` (`curl -g`):** `"colored composition poset"` -> `200 total=1` (self `10.48550/arxiv.math/0512369`, `findable`); `math/0512369` -> `200 total=0`; `"10.37236/941"` timed out (`000`).
- **`arXiv` API (`HTTP 200`):** `ax_mcol=1` (self), `ax_mob=0`, `ax_comp_mob=3` (`0806.1500v3` scanned below; `math/0510282v1` & `math/0507485v1` predate 2007).
- **GitHub REST API (`HTTP 200` — closed G2 residual on entries 6–7!):** `0512369` (`7/7` all unrelated PRs/issues); `"colored composition poset"` (`0`).
- **Web searches (`search_web`, `3` queries):** checked *m-colored composition poset* erratum/Möbius/EL-labeling/shellable/block embedding, `10.37236/941` / `math/0512369`. `0` errata or prior resolutions.

## 4. Full-Text `PDFKit` Scans of Non-VoR OA PDFs (G3: `2` Distinct; Combined G2+G3: `6` Distinct)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `ax_0512369.pdf` (`arXiv:math/0512369v1`) | 12 | 173,652 | 31,105 | 29,600 | `37478fa45880089bc0edbfaed0fa21130b1970fa2f8f794628f16483c9d4d79b` | Preprint version of target |
| `0806.1500v3.pdf` (*Möbius Function of a Restricted Composition Poset*, 2008) | 16 | 177,930 | 36,284 | 33,597 | `3943970988ab6fefdf5ae42af3339c8bdb7bd833952badff4661aa9f3e923291` | `0` Drake/Petersen/colored/`0512369` hits |
| **G3 Total (`2` distinct)** | **28** | **351,582** | **67,389** | **63,197** | — | **`0` resolving hits** |
| **Combined G2+G3 (`6` distinct; G2=`4`/`86` pp./`1,076,509` B)** | **114** | **1,428,091** | **268,156** | **257,092** | — | **`0` resolving hits** |

## 5. Disclosed Residuals

- `OpenAlex` daily IP budget exhausted (`429`, skipped).
- `DataCite` `"10.37236/941"` timed out (`000`); `zb_dp` `404`.
- Paywalled/unscanned `Munarini–Poneti–Rinaldi` (2006/2009 matrix compositions, unrelated topic).
- `HexagonMath` direct API skipped (`403` on bare `urllib`; G2 already got `0/0/0/0/0`); `DBLP` (Anubis PoW), `ECCC` (maintenance), `MathSciNet`, `Google Scholar` not queried.
