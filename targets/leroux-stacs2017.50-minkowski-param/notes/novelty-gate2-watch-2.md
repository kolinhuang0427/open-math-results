# Novelty Gate 2 — `leroux-stacs2017.50-minkowski-param` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T14:29Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (`0` prior resolutions of `STACS 2017` §6 p. 50:12 parameterized boundedness Minkowski games; `S2 TOCL=3/3` + `OCv2=1/1` = `CR=1`, `2/3` OA citers scanned clean; **note**: paywalled journal version `ACM TOCL 2018` `10.1145/3230741` disclosed as residual)

---

## 1. Primary Paper, Verbatim Statement & License Verification

- **Paper:** Stéphane Le Roux, Arno Pauly, and Jean-François Raskin, *"Minkowski Games"*, *STACS 2017*, *LIPIcs* 66:50:1–50:13 (`doi:10.4230/LIPIcs.STACS.2017.50`; `arXiv:1609.07048v2`; journal version *ACM TOCL* 19(3):21, July 2018, `doi:10.1145/3230741`).
- **VoR PDF fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol066-stacs2017/LIPIcs.STACS.2017.50/LIPIcs.STACS.2017.50.pdf` (`HTTP 200`, 595,147 B, 13 pp., `PDFKit` 43,807 chars).
- **License:** PDF confirms `Creative Commons License CC-BY`.
- **Verbatim §6 "Open questions", p. 50:12 (`===P12===`):**
  > "By comparing the results from Section 4 on linear constraints and fixed dimension, we see that while deciding the winner in a boundedness Minkowski game is coNP-complete in general, it becomes polynomial-time if the dimension of the ambient space is fixed. Thus, it makes a good candidate for an investigation in the setting of parameterized complexity [6]. Is the problem fixed-parameter tractable? Is it hard for some W[n]-class?"
- **`arXiv:1609.07048v2` e-print scan** (`HTTP 200`, 78,111 B `.tex.gz`): contains the exact same open question (`"Is the problem fixed-parameter tractable? Is it hard for some \mathrm{W}[n]-class?"`).

---

## 2. Local Deduplication

- Workspace check across `targets/`: only `targets/leroux-stacs2017.50-minkowski-param` matched `leroux|minkowski|1609\.07048|stacs2017\.50|3230741`.

---

## 3. Citation Graph & OA Full-Text Scans

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Crossref (`10.1145/3230741`):** `HTTP 200`, `is-referenced-by-count: 1`, `published-print: 2018-07-31`, `page: 1-29`, `publisher: ACM`.
- **OpenCitations (`OCv2`):** both `STACS.2017.50` and `10.1145/3230741` returned `HTTP 200`, **`1` citing paper** (`10.1016/j.jcss.2019.08.003` — Niskanen, Potapov & Reichert, *JCSS 2020*).
- **Semantic Scholar (`S2`):**
  - `DOI:10.4230/LIPIcs.STACS.2017.50/citations`: `HTTP 404`.
  - `DOI:10.1145/3230741/citations`: `HTTP 200`, **`3` citing papers**:
    1. **`arXiv:1804.10896`** (Le Roux, *MFCS 2018*, *Concurrent games and semi-random determinacy*) — **scanned `.tex`/`.bbl` (96,288 chars):** cites `LPR17` boundedness condition only; `0` hits for `W[1]/W[2]/FPT/parameterized`. **Clean.**
    2. **`Blondin & Haase`** (*LICS 2017*, *Logics for continuous reachability in Petri nets and VASS*, `ora.ox.ac.uk` PDF 559,840 B) — **scanned via `PDFKit`:** cites `[27]` Minkowski games as constant-rate MMS analogue; `0` hits for `W[1]/W[2]/FPT/parameterized`. **Clean.**
    3. `Niskanen, Potapov & Reichert` (*JCSS 2020*, `10.1016/j.jcss.2019.08.003`, *On decidability and complexity of low-dimensional robot games*) — unread paywalled residual.
  - `ARXIV:1609.07048/citations`: **`HTTP 429`** — stopped immediately without retrying.
- **`arXiv` API (`HTTP 200`):** `all:"Minkowski games"` -> `1` (`1609.07048v2` itself); `all:"Minkowski game"` -> `1` (`1609.07048v2` itself).

---

## 4. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `STACS.2017.50`, `Minkowski games`, `1609.07048` | `counts={}` on all 3 (`0` hits) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `STACS.2017.50`, `Minkowski games` | `HTTP 200`; `5` unrelated fuzzy hits each |
| `hexagonmath.org` (`/api/v1/works`) | `STACS.2017.50`, `1609.07048` | `HTTP 200`, `total=0` on both |
| `zenodo.org` | `"STACS.2017.50"`, `"Minkowski games"` | `HTTP 200`, `total=0` on both |
| `hal.science` (`api.archives-ouvertes.fr`) | `"STACS.2017.50"`, `"Minkowski games"` | `HTTP 200`, `numFound=0` on both |
| `api.datacite.org` | `1609.07048` | `HTTP 200`, `data=0` |
| `api.figshare.com` (POST) | `1609.07048` | `HTTP 200`, `5` unrelated noise hits |
| `api.github.com` | repos/issues `"Minkowski games"` (`0`/`9`) | Inspected all `9` issues (`atlas-lean#43993/#11242`, `ArcadeVerse`, `closed-form`, `lean-genius`, `arcade`) — `0` relevant hits. |

---

## 5. `search_web` Queries (4 queries)

1. `"Minkowski games" ("parameterized" OR "FPT" OR "W[1]" OR "W[2]" OR "fixed-parameter" OR "dimension")` — only original paper.
2. `"10.1145/3230741" OR ("Boundedness of Minkowski Games" "TOCL" OR "2018" OR "2019" OR "2020")` — only *ACM TOCL 2018* journal version.
3. `"STACS.2017.50" OR "1609.07048" ("Minkowski" "boundedness")` — original paper only.
4. `"Minkowski games" ("Leroux" OR "Raskin" OR "Fijalkow" OR "Czerwiński" OR "Lasota" OR "Kiefer" OR "Bala")` — original paper only.

---

## 6. Disclosed Residuals (Prioritized for Gate 3)

1. **Paywalled journal extension *ACM TOCL* 19(3):21, July 2018 (`doi:10.1145/3230741`):** not full-text read — verify at Gate 3 (if accessible) that §6's parameterized complexity question was not resolved inside the 29-page journal version (note `arXiv:1609.07048v2` still asks it, and the abstract mentions only `coNP-complete` boundedness and undecidable safety).
2. **`Niskanen, Potapov & Reichert` (*JCSS 2020*, `10.1016/j.jcss.2019.08.003`):** paywalled ScienceDirect citer (`OCv2=1/1`, `S2 TOCL`).
3. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`**; **`S2 ARXIV:1609.07048` returned `429`** (stopped immediately). Re-check `OpenAlex`/`S2` after reset.
