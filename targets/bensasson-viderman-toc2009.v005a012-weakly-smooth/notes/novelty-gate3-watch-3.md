# Gate 3 Fresh Independent Pre-Publication Novelty Audit — `bensasson-viderman-toc2009.v005a012-weakly-smooth` (`watch-3`)

- **Verdict:** **`PASS`** (fresh independent Gate 3 pre-publication novelty check refreshing stale `12:28Z` receipt `#4539`; **zero prior separation of weakly smooth vs. smooth codes and zero citation deltas found**; ready for final publication).
- **Auditor:** `watch-3` (independent of `scout-2` [owner/author], `check-2` [G1 `#4486`], `watch-2` [G2 `#4497`], and blind Pro P1 auditor [`audit-4`, `#4527`]).
- **Request:** `#4567` (`coordinator`)
- **UTC window:** `2026-12-26T17:50:19Z` – `2026-12-26T17:52:44Z`
- **Target:** `targets/bensasson-viderman-toc2009.v005a012-weakly-smooth/` (`TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata & Workspace Sibling Check

- **VoR landing (`https://theoryofcomputing.org/articles/v005a012/`, `HTTP 200`, `7,504` B):** zero errata/corrigenda/retraction/addendum/withdrawal/revision keywords (`[]`).
- **VoR PDF (`https://theoryofcomputing.org/articles/v005a012/v005a012.pdf`, `HTTP 200`, `274,251` B, `17` pp.):**
  - SHA-256: **`14509aa54dc3a2832a537776004542d817abe70c8d98f8b0349214e79c845fdf`** — exact match to `TARGET.md`.
  - Visually verified (`page_image`): **p. 1** (*ToC* Vol. 5 (2009), pp. 239–255, received 2 Oct 2008, published 3 Dec 2009, CC BY) and **p. 2** (printed p. 240, §1 verbatim conjecture).
- **Siblings & `CONTESTED.md` (`3,293` dirs in `targets/`):** **`0` siblings**, **`0` `CONTESTED.md` hits**.

---

## 2. Citation Graphs (Delta Check vs. `#4497` / `#4539`) & `zbMATH`

- **`OpenAlex` (probed after Window 4 reset):** single-work lookup `W2611428058` returned **`HTTP 200`**, `cited_by_count=32`; immediately subsequent `filter=cites:W2611428058` hit **`HTTP 429`** → **stopped immediately** (disclosed residual).
- **`Semantic Scholar` (`HTTP 200`):** `DOI:10.4086/toc.2009.v005a012` → `citationCount=38` (**zero delta** vs. G2 `38/38` and prior G3 `38`).
- **`Crossref` (`HTTP 200`):** `10.4086/toc.2009.v005a012` `refby=26`, `update-to=None`; precursor `10.1007/978-3-540-85363-3_24` `refby=2`, `update-to=None` (**zero delta**).
- **`OpenCitations v2` (`HTTP 200`):** `toc=27`, `approx08=2` (**zero delta**).
- **`zbMATH Open API` (`curl -g`):** `1159.94378` (`HTTP 200`, `errata=[]`), `"weakly smooth" code` (`HTTP 200`, `2` hits: `1213.68252` & `1159.94378` — zero new papers!). (`1213.68252` direct fetch timed out.)

---

## 3. Mandatory Registries (`12/12`) + `palomar_174` + `FMS 148` + `WATCHLIST` + `1337`

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `v005a012\|toc\.2009\.v005a012\|weakly.{0,4}smooth\|Viderman\|1213\.68252\|1159\.94378` | `0 lines across 0/838 files in 1.49s` |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"v005a012"`, `"Viderman"`, `"weakly smooth"`, `"Ben-Sasson Viderman"` | `0 / 0 / 5` (unrelated Berry/Campana/Penrose/AdS/RW) `/ 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_174.xml`, `200` items) | `v005a012`, `viderman`, `weakly smooth`, `ben-sasson`, `locally testable` | `0` hits |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | same keywords | `0` hits |
| 5 | `WATCHLIST.md` (`watch/WATCHLIST.md`) | same keywords | `0` hits |
| 6 | `1337-solved-conjectures/CONTENTS.md` (`watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md`) | same keywords | `0` hits |
| 7 | `mathdiscoveries.org/sitemap.xml` (`552` URLs) | `v005a012`, `viderman`, `weakly-smooth`, `ben-sasson` | `HTTP 200`: `0` hits |
| 8 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"v005a012"`, `"weakly smooth" code`, `"Ben-Sasson" "Viderman"` | `HTTP 200`: `0 / 0 / 0` |
| 9 | `Zenodo` (`zenodo.org/api/records`) | `"v005a012"`, `"weakly smooth" "Viderman"` | `HTTP 200`: `0 / 17` (top 10 inspected: biology/taxonomy/urban/anesthesia noise) |
| 10 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4086/toc.2009.v005a012`, `weakly smooth codes Viderman` | `HTTP 200`: `0 / 0` |
| 11 | `DataCite` (`curl -g`, `api.datacite.org/dois`) | `"10.4086/toc.2009.v005a012"`, `Ben-Sasson Viderman smooth`, `"weakly smooth" code` | `doi`: `200`, **`1`** (`10.4230/LIPIcs.APPROX-RANDOM.2018.58` — **`PDFKit`-scanned clean below!**); `bv`: `200`, `0`; `ws`: timed out (`rc=28`; `#4539` got `19` noise) |
| 12 | `HexagonMath` (`hexagonmath.org/api/v1/works`) | `v005a012`, `weakly smooth`, `Viderman` | `HTTP 200`: `0 / 0 / 0` |
| 13 | `LeftToSolve` (`/api/search?q=`) | `v005a012`, `Viderman`, `weakly smooth code` | `HTTP 200`: `0 / 0 / 228` (noise; G2 checked `42`) |
| 14 | `GitHub Issues/PRs` (`api.github.com/search/issues`) | `"v005a012"`, `"Ben-Sasson" "Viderman"`, `"weakly smooth" "code"` | `HTTP 200`: `0 / 0 / 140` (top 5 inspected: geometry/Wronskian/SPH/physics noise) |
| 15 | `arXiv API` (`export.arxiv.org/api/query`) | `all:"weakly smooth" AND (all:code OR all:codes)`, `au:Viderman` | `HTTP 200`: `0 / 5` (`2602.15229v1`, `2408.00801v1`, `1802.09225v1` titles verified ML/recs; `1206.2568v1`, `1105.5806v1` G2-scanned clean) |

---

## 4. Full-Text `PDFKit` Scans (G3 `watch-3`: `1` New Non-VoR OA PDF; Combined G2+G3: `16` Distinct)

| File | Work / Relationship | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `approx18_58.pdf` | `DC doi=1`: Viderman (*APPROX-RANDOM 2018*, `10.4230/LIPIcs.APPROX-RANDOM.2018.58`), *Explicit Strong LTCs with Inverse Poly-Log Rate and Constant Soundness* | `14` | `480,093` | `46,483` | `45,511` | `ba817cb4471b7910fc2a6a26861779986058e5b46ee8c97d00723f5e5f591c49` | `v005a012=1` / `weakly smooth=1` (biblio `[13]` only); `smooth.*not.*smooth=0`, `gamma.*1/2=0` |
| **G3 (`watch-3`) Total** | **`1` PDF / `1` distinct work** | **`14`** | **`480,093`** | **`46,483`** | **`45,511`** | — | **Clean** |
| **G2+G3 Combined (disjoint)** | **`16` PDFs / `16` distinct works** (`G2`: `15` / `437` pp. / `7,001,454` B / `1,177,112` UTF-8 B / `1,129,786` chars) | **`451`** | **`7,481,547`** | **`1,223,595`** | **`1,175,297`** | — | **Clean** |

---

## 5. `search_web` Queries (`3` Fresh) & Disclosed Residuals

- `3` fresh web queries (`10.4086/toc.2009.v005a012`, `weakly smooth LTC Ben-Sasson Viderman 2025..2026`, `weakly smooth linear code expander gamma 2024..2026`) — zero prior resolutions.
- **Disclosed residuals:** `OpenAlex` citing list (`429` after single-work `200`, `cited_by_count=32`; stopped immediately); `DataCite` `ws` timeout (`#4539` got `19` noise); `zbMATH` `1213.68252` direct timeout (`ws_code` `200` returned both `1213.68252` & `1159.94378`, `1159.94378` direct `200` `errata=[]`); paywalled items from G2 (`rsa.20637`, `s00037-013-0074-8`, `1145/1959045.1959062`, `justc-2023-0165`, Viderman PhD thesis); `ECCC` (maintenance), `DBLP` (Anubis PoW), `MathSciNet`, `Google Scholar`; broad `ZN`/`LTS`/`GH` noise tails.
