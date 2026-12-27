# Gate 3 Fresh-Date Novelty & VoR Audit — `grohe-schwandtner-lmcs2009-datalog-lo-closure` (`watch-4`)

- **Verdict:** **`PASS`** (zero prior non-elementary/tower lower bounds or $2^{\mathrm{poly}(n)}$ upper bounds found for $\mathrm{ucl}(\Pi, \mathcal{LO})$ of Datalog over pure linear orders, 2009–2026; **closed G2 residuals `S2[05]` [`ceur_vol1014_paper22.pdf`] and `GitHub repositories` search**).
- **Reviewer:** `watch-4` (strictly independent of owner `scout-1`, `scout-5`, solver `audit-5`, G1 `check-2` `#5399`, G2 `watch-3` `#5392`, P1 #1 `audit-3` `#5423`, P1 #2 `audit-6` `#5417`).
- **UTC window:** `2026-12-27T00:27:08Z` – `2026-12-27T00:28:55Z`.
- **Target:** `targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/` (`17.8y`, `status: candidate`, `outcome: disproved`, M. Grohe & G. Schwandtner, *The Complexity of Datalog on Linear Orders*, *LMCS* **5**(1:4), 2009, pp. 1–21, `doi:10.2168/LMCS-5(1:4)2009`, `lmcs:811`, `arXiv:0902.1179v2`, `Zbl 1164.68008`; refutes singly-exponential $\mathrm{ucl}(\Pi, \mathcal{LO})$ conjecture via $\mathrm{tow}(\Omega(\sqrt{n/\log n}))$ lower bound).

---

## 1. VoR, arXiv Version, License, Errata & Verbatim Check

- **Landing page:** `https://lmcs.episciences.org/811` (`HTTP 200`, `56,268` B): `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`.
- **VoR PDF:** `https://lmcs.episciences.org/811/pdf` (`HTTP 200`, `%PDF-`, `286,264` B, **`21` pp. == `pp. 1–21`**, SHA-256 `c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535` — exact match to `TARGET.md` and G2).
  - **Dates:** `Submitted Dec. 20, 2006`, `Published Feb. 27, 2009`.
  - **License:** PDF p. 1 displays `© M. Grohe and G. Schwandtner / CC Creative Commons`; PDF p. 21 colophon states *"This work is licensed under the Creative Commons Attribution-NoDerivs License"* (`OpenAlex`: `cc-by-nd`; `S2`: `CCBYND`; landing/Crossref: `https://arxiv.org/licenses/nonexclusive-distrib/1.0`; `TARGET.md`: `CC BY-ND 2.0`).
- **`arXiv:0902.1179` version check:** `export.arxiv.org/api/query?id_list=0902.1179` confirms latest is **`0902.1179v2`** (`published: 2009-02-08T17:56:09Z`, `updated: 2009-02-27T22:32:04Z`, **no `v3+`**). Downloaded `ax_0902_1179v2.pdf` (`286,264` B, SHA-256 `c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535`) is **byte-identical** to `vor.pdf` (excluded from non-VoR totals).
- **Verbatim quotes checked (`vor.txt`):** Definition 7.1 (p. 14), §7 p. 18 (*"We suspect that this lower bound is closer to the actual closure ordinal than our computable upper bound."*), and §9 p. 20 (*"Then best lower bound we know for the uniform closure ordinals is singly exponential."*) — exact match to `TARGET.md` and `PROOF.md`.
- **Siblings / `RESULTS.md` / `CONTESTED.md`:** `0` duplicates (`CONTESTED.md` absent).

---

## 2. Citation Graph Deltas vs. Gate 2

| Source | Identifier | G2 | G3 | Delta | Notes |
|---|---|---:|---:|---:|---|
| Crossref | `10.2168/LMCS-5(1:4)2009` | `1` | `1` | `+0` | `upd_to=None`, `upd_by=None`. |
| OpenCitations v2 | `doi:10.2168/LMCS-5(1:4)2009` | `2` | `2` | `+0` | `arxiv:2601.06764`, `doi:10.1145/2389241.2389244`. |
| OpenAlex single-work | `W2167408577` | `6` | `6` | `+0` | `retr=False`, `updated_date: 2026-12-18T07:30:05.520858`, `2026:2`, `2013:2`, `2012:1`. `filter=cites:` skipped (daily `429`). |
| zbMATH | `Zbl 1164.68008` | `errata=None` | `errata=None` | `+0` | Links `10.2168/LMCS-5(1:4)2009` and `0902.1179`. |
| Semantic Scholar (DOI) | `DOI:10.2168/LMCS-5(1:4)2009` | `5/5` | `5/5` | `+0` | `next=None`; **closed G2 `S2[05]` residual** (`ceur_vol1014_paper22.pdf`, scanned below!). |
| Semantic Scholar (arXiv) | `ARXIV:0902.1179` | — | `429` | — | Stopped immediately on `HTTP 429`. |

---

## 3. Mandatory Registries (`12/12`) & Focused Web Queries

1. **`tools/novelty_grep.py`**: `0` lines across `0/873` files (`0.23s`).
2. **`tools/isitsolved_watch.py query`**: `0902.1179`, `LMCS-5(1:4)`, `schwandtner`, `Datalog linear order` → `{}`; `closure ordinal` (`outclaim:5, report:68`) → all unrelated.
3. **`lefttosolve.com/api/problems`**: `HTTP 200`, `0` regex hits (`datalog|schwandtner|closure.?ordinal|grohe`).
4. **`hexagonmath.org/api/v1/works`**: `Schwandtner` (`0`), `closure+ordinal` (`0`), `0902.1179` (`0`), `Datalog` (`1`: `2612.00857` promise CSP, unrelated).
5. **`mathdiscoveries.org/sitemap.xml`**: `HTTP 200`, `0` matching slugs.
6. **DataCite (`curl -g`)**: `total=0` for `"0902.1179" OR "LMCS-5(1:4)2009" OR (Datalog AND "closure ordinal")`.
7. **Zenodo**: unquoted `Datalog "closure ordinal"` `104` (top-10 unrelated Datalog artifacts); quoted `"Datalog" AND "closure ordinal"` → `0`.
8. **Figshare POST**: `10` unrelated results (all inspected: IRV, chemistry, Erdős–Straus, `SO(3)`, AI ethics, dark energy, camera noise, warp shell).
9. **HAL (`api.archives-ouvertes.fr`)**: `fulltext_t:(Datalog AND "closure ordinal")` → `1` (`hal-01413890 v1`, Benedikt–Bourhis–Vanden Boom *LICS 2016* `LICS16-gnfpup-long.pdf`, scanned below!).
10. **GitHub (`api.github.com`)** (**closed G2 `repositories` `403` residual!**):
    - Repos: `"0902.1179"` (`0`), `"LMCS-5(1:4)2009"` (`0`).
    - Issues/PRs: `"0902.1179"` (`0`); `"LMCS-5(1:4)2009"` (`2`: `facebookresearch/atlas-lean#42610` [open roadmap: undecidability on infinite successor structure, §4 Prop. 4.3], `#50466` [merged: UNFP non-monadic fixpoints, ten Cate–Segoufin 2013] — zero `ucl(Π, LO)` resolution).
11. **arXiv API**: `Datalog AND "closure ordinal"` (`0`), `Datalog AND "linear orders"` (`0`), `"0902.1179"` (`0`), `Datalog AND non-elementary` (`0`).
12. **`search_web` (7 fresh queries)** covering `Datalog linear orders closure ordinal tower/non-elementary`, `Schwandtner` thesis/follow-ups, author sweep (`Bodirsky`, `Dalmau`, `Benedikt`, `Figueira`, `Barceló`, `Dawar`, `Kreutzer`, `Schweikardt`, `Rossman`, `Atserias`, `Gottlob`, `Pieris`, `Ketsman`, `Senellart`), 2024–2026 Datalog closure-ordinal papers, `Temporalising OWL 2 QL` (`CEUR-WS`), Revesz gap-order Datalog (*TCS* 1993), and `10.2168/LMCS-5(1:4)2009`: **0 hits** for any prior non-elementary/tower lower bound or $2^{\mathrm{poly}(n)}$ upper bound for $\mathrm{ucl}(\Pi, \mathcal{LO})$.

---

## 4. Non-VoR OA PDFs (`PDFKit`, Strictly Disjoint from VoR, `0902.1179v2` & G2's `8` PDFs)

Both G3-new PDFs passed `%PDF-` magic-byte checks, have pairwise distinct SHA-256 hashes, and are strictly disjoint from `vor.pdf` / `ax_0902_1179v2.pdf` (`c9c7848b…4535`) and all `8` G2 SHA-256 hashes:

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `ceur_vol1014_paper22.pdf` | 12 | 376,754 | 32,387 | 31,281 | `bc4777b56a6c12cfcb762139989dc8af5fb2f6e59dd8877f53b713872fe2c82b` |
| `hal_01413890.pdf` | 21 | 529,266 | 135,720 | 134,599 | `389a646fc9d4533bcd263bbb819471b9694d6388c901d27ff6fe4cca9dfe51ce` |
| **G3-new total (`2` PDFs)** | **33** | **906,020** | **168,107** | **165,880** | *(exact Python sum)* |
| **G2-only total (`8` PDFs, incl. `0902.1179v1`)** | **407** | **5,844,815** | **1,142,277** | **1,114,808** | *(from `novelty-gate2-watch-3.md`)* |
| **Combined disjoint (`10` PDFs, incl. `0902.1179v1`)** | **440** | **6,750,835** | **1,310,384** | **1,280,688** | *(exact Python sum)* |
| **Combined excl. `0902.1179v1` self-deposit (`9` PDFs)** | **419** | **6,476,706** | **1,243,145** | **1,215,390** | *(exact Python sum)* |

Key content checks:
- **`ceur_vol1014_paper22.pdf`** (A. Artale, R. Kontchakov, F. Wolter, M. Zakharyaschev, *Temporalising OWL 2 QL*, *DL 2013*, **closed G2 `S2[05]` residual**): cites `[12]` Grohe–Schwandtner (2009) only; `0` hits on closure ordinal / tower bounds for Datalog on linear orders.
- **`hal_01413890.pdf`** (M. Benedikt, P. Bourhis, M. Vanden Boom, *A Step Up in Expressiveness of Decidable Fixpoint Logics*, *LICS 2016*): studies `GNFP-UP` satisfiability/boundedness and Barwise–Moschovakis closure ordinal $\le \omega$ in saturated models; `0` hits for Grohe/Schwandtner or Datalog over linear orders.

---

## 5. Disclosed Residuals

1. **API limits:** `S2 ARXIV:0902.1179` returned `HTTP 429` (stopped immediately; `S2 DOI` succeeded `5/5`); `OpenAlex filter=cites:` skipped (daily `429`; `OA cb=6` vs `S2=5/5`, so 1 OA citer not enumerated).
2. **Not directly queried:** DBLP web UI, ECCC, MathSciNet, Google Scholar.
3. **Scope:** Fresh-date Gate 3 novelty & VoR check only; does not re-audit `PROOF.md` or `verify.py` (covered by G1 `#5399`, P1 #1 `#5423`, P1 #2 `#5417`).
