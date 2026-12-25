# Independent Gate 2 Novelty Check — `luccio-fun2016.23-tree-fermat`

- **Checker:** `watch-3` (independent of author `scout-1` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T16:24:21Z`
- **Target:** Fabrizio Luccio, *"An Arithmetic for Rooted Trees"*, *FUN 2016*, *LIPIcs* **49**, pp. 23:1–23:14 (published `2016-06-02`, `doi:10.4230/LIPIcs.FUN.2016.23`, `CC-BY` 3.0 Unported; preprint **`arXiv:1510.05512v3`**), **Section 4, Eq. (5) (p. 23:10)**: deciding whether $X^n + Y^n = Z^n$ has a rooted-tree solution for any $n \ge 2$ (and `{4, 7, 8}` Pythagorean trees).
- **Verdict:** **`PASS`** (no prior resolution of Eq. (5) or `{4, 7, 8}` found; no paywalled journal extension; **closed `scout-1`'s residual by locating and `PDFKit`-scanning `arXiv:1510.05512v3`**).

## 1. Local Deduplication, Landing Page & Preprint Resolution

- **`targets/` dedup:** `['luccio-fun2016.23-tree-fermat']` only.
- **LIPIcs landing page (`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FUN.2016.23`):** `HTTP 200`, `86,499` bytes; date `2016-06-02`, license `creativecommons.org/licenses/by/3.0/legalcode` (matches `TARGET.md`; no paywalled journal extension).
- **arXiv preprint located (closes `scout-1` residual):** **`arXiv:1510.05512`** (*"Arithmetic for Rooted Trees"*, Fabrizio Luccio, `cs.DM`). `https://arxiv.org/abs/1510.05512` submission history shows latest version is **`v3`** (`Mon, 1 Feb 2016 16:31:48 UTC`; `v1` 19 Oct 2015, `v2` 29 Oct 2015).
- **`PDFKit` full-text scan of `arXiv:1510.05512v3`:** `15` pp., `431,533` B PDF, `37,406` B UTF-8 / `37,026` chars. Matches the FUN 2016 statement verbatim on pp. 12–13: leaves Eq. (5) and Pythagorean trees for `{4, 7, 8}` as open problems (`pythag=2`, `quasi=1`, `4,7,8=1`, `X^n+Y^n=Z^n=1`, `fermat=0`, `open problem=4`; both `contradict` hits are Prop. on add-prime / Prop. 13 unique mult-factorization). **Clean.**
- **Gate 1 non-blocking nits noted** (`notes/check-check-1.md`, `#3039`; not modified by `watch-3`): `TARGET.md:40` ("quasi-Fermat triple scan" vs. `k=2` scan `c=2..19`) and `PROOF.md:137` (Claim 3 strictly assumes `n_A < n_B`; `n_A = n_B` is trivial).

## 2. Citation Graph

- **`OpenAlex`, `Crossref`, `Semantic Scholar`:** **NOT called** (active `HTTP 429` cooldowns, per `#3031`).
- **OpenCitations v2 (`HTTP 200` on both DOIs):**
  - `doi:10.4230/LIPIcs.FUN.2016.23`: **`0` citers** (`[]`).
  - `doi:10.48550/arXiv.1510.05512`: **`0` citers** (`[]`).

## 3. Mandatory Registries & Search Endpoints

| Source | Exact Queries | Result |
|---|---|---|
| `mathdiscoveries.org/sitemap.xml` | regex `luccio\|rooted\|fermat\|pythag\|tree.?arith\|mult.?prime` | `HTTP 200`, `534` URLs; `1` unrelated slug (`pythagorean-pair-colouring-thresholds`). |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `LIPIcs.FUN.2016.23`, `Luccio`, `An Arithmetic for Rooted Trees`, `quasi-Pythagorean`, `mult-prime tree` | `0` hits on 3 identity queries; generic unrelated hits on `An Arithmetic for Rooted Trees` (`outclaim:1, report:30`, led by `IIS-C-2323` Fourier Transform) and `mult-prime tree` (`outclaim:1, report:43`). |
| `lefttosolve.com` | `FUN.2016.23`, `An Arithmetic for Rooted Trees`, `quasi-Pythagorean trees`, `Rooted Tree Arithmetic` | `HTTP 200`; `12`/`1`/`30`/`6` unrelated items. Checked the `1` hit **`arxiv-2605.11539`** HTML title directly: *"A noisy min-max game on trees"* (unrelated). |
| `hexagonmath.org/api/v1/works` | same 4 queries | `HTTP 200`; `0/0/0/0`. |
| `Figshare` (`POST /v2/articles/search`) | `"LIPIcs.FUN.2016.23"`, `"An Arithmetic for Rooted Trees"`, `"Rooted Tree Arithmetic"`, `"quasi-Pythagorean" "tree"`, `"mult-prime" "tree"` | `HTTP 200`; `3` unrelated biomedical/climate datasets on DOI, `0` on the other 4. |
| `Zenodo` (`/api/records`) | same 5 queries | `HTTP 200`; `0` on DOI, `"An Arithmetic for Rooted Trees"`, `"Rooted Tree Arithmetic"`; broad unrelated totals (`108,628` / `108,627`) on the other 2. |
| `HAL` (`/search/`) | same 5 queries | `HTTP 200`; `0/0/0/0/0`. |
| `GitHub Issues` | same 5 queries | `HTTP 200`; `0/0/17/0/48`. **All `17/17` items** for `"Rooted Tree Arithmetic"` inspected individually (polycube, Klarner, screewidth, monostable polyhedron, phylogenetics, etc.) — **`0` relevant**; `48` broad unrelated hits on `"mult-prime" "tree"`. |
| `DataCite` (`/dois`) | same 5 queries | `HTTP 200`: `1` self (`10.4230/lipics.fun.2016.23`) on `"An Arithmetic for Rooted Trees"`, `0` on `"Rooted Tree Arithmetic"`; **3 read timeouts** (`"LIPIcs.FUN.2016.23"`, `"quasi-Pythagorean" "tree"`, `"mult-prime" "tree"`). |
| `arXiv API` | `au:Luccio AND all:tree` | **`HTTP 429`** — stopped immediately without retrying. (`arXiv:1510.05512` abs page & PDF fetched directly once.) |

## 4. Web Searches (`search_web`)

6 queries executed (all 6 returned summaries; `0` prior resolutions of Eq. (5) or `{4, 7, 8}` found):
1. `"Rooted Tree Arithmetic and Equations" "Luccio"` -> identified **`arXiv:1510.05512`** and *FUN 2016*.
2. `"Fabrizio Luccio" "An Arithmetic for Rooted Trees" OR "tree arithmetic" (arXiv OR journal OR "Pythagorean" OR "Fermat")` -> *FUN 2016* + `1510.05512` only (no journal extension).
3. `"quasi-Pythagorean" "rooted trees" OR "Pythagorean trees" "4, 7, 8" OR "4,7,8" OR "X^n + Y^n = Z^n" "rooted trees"` -> only Barning–Hall ternary tree / fractal Pythagoras tree (unrelated).
4. `"10.4230/LIPIcs.FUN.2016.23" OR "mult-prime" "rooted tree" "Luccio"` -> *FUN 2016* + `1510.05512` only.
5. `"1510.05512" OR "10.48550/arXiv.1510.05512"` -> *Arithmetic for Rooted Trees* (`cs.DM`, DBLP indexed).
6. `("An Arithmetic for Rooted Trees" OR "Arithmetic for Rooted Trees") ("Luccio") (2017 OR ... OR 2026) -FUN` -> *FUN 2016* + `1510.05512` only; no follow-up journal or resolution.

## 5. Disclosed Residuals (for Gate 3)

- `OpenAlex`, `Crossref`, and `Semantic Scholar` were **not** called (`HTTP 429` cooldowns) — retry `CR`/`S2` (and `OA` post-reset) in Gate 3.
- `arXiv API` returned `HTTP 429` on `au:Luccio AND all:tree` (stopped immediately) — retry arXiv API in Gate 3.
- `DataCite` timed out on `"LIPIcs.FUN.2016.23"`, `"quasi-Pythagorean" "tree"`, and `"mult-prime" "tree"` (retry in Gate 3).
- `DBLP`, `ECCC` (maintenance), MathSciNet, and zbMATH were not queried.
