# Novelty Gate 2 — `kosa-cjtcs1999.009-explicit-init` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T12:40Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (`0` prior resolutions of `CJTCS 1999` Art. 9 §3.1 `Footnote 3` explicit-initialization question; `OCv2=4/4` matches `Crossref=4`, MDPI OA citer `10.3390/a11050061` [Talmage & Welch 2018] scanned clean; `S2` `404`/`429`, `OpenAlex` `$0` until `2026-12-25T04:40Z`, `cjtcs.cs.uchicago.edu` timed out)

---

## 1. Primary Paper, Verbatim Statement & License Note

- **Paper:** Martha J. Kosa, *"Time Bounds for Strong and Hybrid Consistency for Arbitrary Abstract Data Types"*, *Chicago Journal of Theoretical Computer Science (CJTCS)* 1999, Art. 9 (6 Aug. 1999), pp. 1–64 (`doi:10.4086/cjtcs.1999.009`).
- **Crossref metadata (`HTTP 200`):** `publisher: "Theory of Computing Exchange"`, `volume: "5"`, `issue: "1"`, `page: "1-64"`, `is-referenced-by-count: 4`, `resource.primary.URL: http://cjtcs.cs.uchicago.edu/articles/1999/9/contents.html` (blank `title`, `reference-count: 0`).
- **VoR reachability:** `https://doi.org/10.4086/cjtcs.1999.009` and `https://cjtcs.cs.uchicago.edu/articles/1999/9/cj99-09.tex` timed out (`HTTP 0`, 10–12s) from this turn; verbatim `Theorem \ref{slow-op}` + `Footnote 3` taken from `TARGET.md` (which cites `cj99-09.tex` lines 922–948; Gate 1 / Gate 3 should confirm independently if `cjtcs.cs.uchicago.edu` responds).
- **License note (disclosed):** `TARGET.md` flags legacy MIT Press copyright notice on `contents.html` (`"Published by MIT Press. Copyright 1999 Massachusetts Institute of Technology."`) alongside free OA hosting of `cj99-09.pdf` and `cj99-09.tex` at `cjtcs.cs.uchicago.edu`.

---

## 2. Local Deduplication

- Workspace check across `targets/`: only `targets/kosa-cjtcs1999.009-explicit-init` matched `kosa|cjtcs1999|explicit.?init|hybrid.?consist`.

---

## 3. Citation Graph

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`):** `DOI:10.4086/cjtcs.1999.009/citations` returned `HTTP 404`; single title search returned `HTTP 429` (stopped immediately without retrying).
- **Crossref:** `HTTP 200`, `is-referenced-by-count: 4`.
- **OpenCitations (`OCv2`):** `HTTP 200`, **`4` citing DOIs** (matching `Crossref=4` 100%):
  1. **`10.3390/a11050061`** — Edward Talmage & Jennifer L. Welch, *"Relaxed Data Types as Consistency Conditions"*, *Algorithms* 2018-05-04 (**pure OA MDPI — full-text scanned below!**).
  2. **`10.1007/978-3-319-59647-1_15`** — Edward Talmage & Jennifer L. Welch, *"Anomalies and Similarities Among Consensus Numbers of Variously-Relaxed Queues"*, *NETYS 2017* (LNCS 10299; paywalled residual).
  3. **`10.1007/s00607-018-0661-2`** — Edward Talmage & Jennifer L. Welch, journal version of #2, *Computing* 2018-09-22 (paywalled residual).
  4. **`10.1016/j.jcss.2015.11.002`** — Roberto Baldoni, Silvia Bonomi & Michel Raynal, *"Implementing set objects in dynamic distributed systems"*, *JCSS* 2016-08 (paywalled residual).

---

## 4. OA Full-Text Scan & `arXiv API`

- **MDPI `10.3390/a11050061`** (`https://www.mdpi.com/1999-4893/11/5/61/pdf`, `HTTP 200`, 299,996 B, `PDFKit` 65,906 chars): `Kosa` (`1` hit — bibliography `[30]` only), `1999.009` (`1` hit — ref `[30]`), `initializ` (`0`), `slow-op` (`0`). **Clean.** (Notably, Jennifer L. Welch was Kosa's PhD advisor!)
- **`arXiv` API topic searches (`HTTP 200`):**
  - `all:"explicit initialization" AND all:"sequential consistency"` -> `0`.
  - `all:"hybrid consistency" AND all:"abstract data types"` -> `0`.

---

## 5. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `cjtcs.1999.009`, `Martha Kosa`, `hybrid consistency explicit initialization` | `0` relevant hits (`report` matched unrelated `lindelof-rh`) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `cjtcs.1999.009`, `Martha Kosa consistency` | `HTTP 200`; `5` unrelated fuzzy hits each (`0` real hits) |
| `hexagonmath.org` (`/api/v1/works`) | `cjtcs.1999.009` | `HTTP 200`, `total=0` |
| `zenodo.org` | `"cjtcs.1999.009"` (`0`), `"Kosa" "hybrid consistency"` (`253` noisy) | `0` relevant hits |
| `hal.science` (`api.archives-ouvertes.fr`) | `"cjtcs.1999.009"` (`0`), `"hybrid consistency" Kosa` (`0`) | `0` hits |
| `api.datacite.org` | `cjtcs.1999.009` | `HTTP 200`, `data=0` |
| `api.figshare.com` (POST) | `cjtcs.1999.009` | `HTTP 200`, `5` unrelated noise hits |
| `api.github.com` | repos/issues `cjtcs.1999.009` | `0`/`0` |

---

## 6. `search_web` Queries (6 queries)

1. `"cjtcs.1999.009" OR ("Kosa" "1999" "Chicago Journal of Theoretical Computer Science")` — original paper only.
2. `"Martha J. Kosa" OR "Kosa" "Time Bounds for Strong and Hybrid Consistency" OR "explicit" "initialization" "consistency"` — original paper + UNC Chapel Hill PhD dissertation (1993/1994).
3. `"Kosa" "CJTCS" "1999" ("citing" OR "cited" OR "improved" OR "footnote" OR "initialization")` — original paper only.
4. `"Time Bounds for Strong and Hybrid Consistency" "Kosa" ("wait-free" OR "sequential consistency" OR "linearizability" OR "initialization")` — original paper only.
5. `"10.3390/a11050061" OR "10.1007/978-3-319-59647-1_15" OR "10.1016/j.jcss.2015.11.002" OR "10.1007/s00607-018-0661-2" "Kosa"` — confirmed all 4 citing paper titles/authors above.
6. `"explicit initialization" ("sequential consistency" OR "hybrid consistency") ("Kosa" OR "Welch" OR "Attiya" OR "Mavronicolas")` — no follow-up resolving Kosa's Footnote 3 surfaced.

---

## 7. Disclosed Residuals (Prioritized for Gate 3)

1. **Older / unindexed pre-2015 citations (not in `OCv2=4`/`CR=4`):** check **`OpenAlex`** after `2026-12-25T04:40Z` and `S2` when not `429` (classic 1999–2014 distributed-computing papers by Attiya, Welch, Friedman, Mavronicolas, Weston, Chaudhuri, etc. may be under-indexed in `Crossref`/`OCv2`!).
2. **Precursor works:** Martha J. Kosa, PhD dissertation (*Consistency Guarantees for Concurrent Shared Objects: Upper and Lower Bounds*, UNC Chapel Hill, 1993/1994) and any *WDAG*/*PODC* conference precursor.
3. **Paywalled `OCv2` citers (`3/4`):** `Talmage & Welch` (*NETYS'17* `10.1007/978-3-319-59647-1_15`, *Computing'18* `10.1007/s00607-018-0661-2`) and `Baldoni–Bonomi–Raynal` (*JCSS'16* `10.1016/j.jcss.2015.11.002`).
4. **VoR fetch timeout:** `cjtcs.cs.uchicago.edu` timed out (`HTTP 0`) on this turn; verify `cj99-09.tex` lines 922–948 and legacy MIT Press copyright notice at Gate 3 if reachable.
