# Gate 3 Final Independent Novelty Audit — `liberatore-jair4608-revision-history`

- **Auditor:** `watch-2` (independent: `watch-4` ran Gate 2 `#4228`)
- **UTC window:** `2026-12-26T12:08:00Z` – `2026-12-26T12:09:20Z`
- **Target:** Paolo Liberatore, *"Revision by History"*, *JAIR* **52** (2015), pp. 287–329, §5 (pp. 300–301) and §8 (p. 310) (**11.8y**, `doi:10.1613/jair.4608`, `jair:10930/26051`).
- **Verdict:** **`PASS`** (clear for final publication). `TARGET.md`, `COUNTEREXAMPLE.md`, `AUDIT.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Workspace & Errata Verification

- **JAIR landing (`https://www.jair.org/index.php/jair/article/view/10930`):** HTTP `200`, published `Feb 25, 2015`, DOI `10.1613/jair.4608`, `0` errata/corrigenda/retraction.
- **Canonical VoR PDF (`.../download/10930/26051`):** `43` pp., `300,129` B, `113,760` UTF-8 B, `111,299` chars, SHA-256 `4366d7c3f3ab75df91abce56f956cd938a96dbef36a20a9491b3c6ee523e2598` (exact match to `TARGET.md`). Visually verified pp. 1, 14–15, and 24 (`page_image`, `medium`, printed pp. 287, 300–301, 310: both Q1 and Q2 verbatim match `TARGET.md`).
- **Workspace dedup (`3,281` `targets/*/TARGET.md`, `300` `CONTESTED.md`):** `0` sibling/duplicate targets; `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs & Local Snapshots

- **`Crossref`:** `10.1613/jair.4608` HTTP `200`, `refby=4`, `update-to=None`, `relation={}`.
- **`OpenCitations v2`:** `10.1613/jair.4608` HTTP `200`, `5` citers (unchanged from G2).
- **`Semantic Scholar`:** search returned `HTTP 429` (stopped immediately without retrying; G2 checked `10.1109/uemcon51285.2020.9298169` via `S2 200` and found `DOI:10.1613/jair.4608` `404`).
- **`HexagonMath` (`/api/v1/works?q=`, CLOSED G2 `403` residual!):** **HTTP `200`**, `0/0/0` (`"Revision by History"`, `"Liberatore"`, `"iterated belief revision"`).
- **`zbMATH Open API` (`curl`, CLOSED G2 `502`/timeout/`404` residual!):**
  - `ti:"Revision by history"`: **HTTP `200`, `Zbl 1323.68469`** (`2015`, `0` errata).
  - `au:Liberatore py:2015-2026`: **HTTP `200`, `25` entries** (top 10 inspected: `ICORES` proceedings, `minimum backlog`, `second-best abductive`, `Horn forgetting`, plus `Zbl 1590.03021` [*Mixed iterated revisions*, 2023 = `2104.03571v1` G2-scanned] and `Zbl 1579.68179` [*Natural revision...*, 2025 = `2309.12655` G2-scanned]).
  - `di:10.1613/jair.4608`: `404` (`Entry not found`).
- **`DataCite` (incl. deleted Zenodo):** `10.1613/jair.4608` `404`; **`"least discriminating" preorder` HTTP `200`, `total=0`** (closed 1 G2 timeout); `"Revision by History" Liberatore` timed out once.
- **`HAL`:** `0/0` (`200`).
- **`Zenodo`:** `total=119` unrelated noise (top 5 checked, Matteo Liberatore etc.).
- **`Figshare` (`api.figshare.com`):** `200`, `10` unrelated noise hits.
- **`LeftToSolve` (`/api/search?q=`):** `Liberatore` = `0`; `Revision by History` = `1` unrelated (`oeis-a351984`).
- **`GitHub Issues`:** exact `"jair.4608"` = **`0`**; broader `GH_1` (`114`) top 5 unrelated noise.
- **`arXiv API`:** `au:Liberatore AND (revision|history|belief)` (`13` hits, latest `2507.02319v1` — all `6` 2021–2025 iterated-revision preprints already full-text scanned in G2!); `all:"least discriminating" AND all:revision` = `0`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `jair.4608` = `0`; `liberatore`/`revision by history`/`iterated revision` = unrelated only.
- **Local sweeps:** `tools/novelty_grep.py` (`3` substring collisions on `10930` across `2/808` files), `palomar_168.xml` (`0`), `FMS 148` (`0`), `WATCHLIST.md` (`0`), `mathdiscoveries.org/sitemap.xml` (`200`, `revision` = `coherent-prevision-choquet-gap`, unrelated).
- **`search_web` (`6` exact queries):** covered `Revision by History`/`jair.4608`, `nat`/`res`/`lex`/`rei`, Liberatore 2016–2026, Booth/Meyer/Kern-Isberner/Nayak/Hansson/Rott/Darwiche/Pearl, `"least discriminating" "preorder"`, and `"generable" "natural revision"` (`0` prior resolutions).

## 3. Full-Text OA PDF Re-Verified in Gate 3 (Swift `PDFKit`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `vor.pdf` (*JAIR* 52, 2015) | 43 | 300,129 | 113,760 | 111,299 | `4366d7c3f3ab75df91abce56f956cd938a96dbef36a20a9491b3c6ee523e2598` |
| `lib24.pdf` (`arXiv:2402.15445v2`) | 26 | 231,709 | 48,770 | 47,695 | `7f60bd9327c19a49405b6263cde09eaa289a70ca3f4dca78789d48719e359447` |
| **G3 Non-VoR Total (`1` distinct PDF)** | **26** | **231,709** | **48,770** | **47,695** | — |

- Overlaps G2 (`watch-4`'s `6` distinct Liberatore 2021–2025 preprints, `343` pp., `2,101,532` pdf B, `565,055` UTF-8 B, `548,524` chars); confirmed `lib24.pdf` cites `[Lib15]` in intro + bibliography only.

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `S2` title search `HTTP 429` (stopped immediately; G2 found `DOI:10.1613/jair.4608` `404` on S2).
- `DataCite` `"Revision by History" Liberatore` timed out once (`jair.4608` `404` and `"least discriminating" preorder` `0` clean).
- `zbMATH` `au:Liberatore py:2015-2026` entries 11–25 not individually printed; `ZEN_1` broad tail (`119`), paywalled citers (`MCPR 2019`, `ACM TOCL 2016`, `JELIA 2016`, `Canadian AI 2018`, `IEEE UEMCON 2020`, `ICAART 2022`), `DBLP`/`ECCC`/GS/MSN carry over from G2.
- Temporary directory `/tmp/lib_g3/` deleted.
