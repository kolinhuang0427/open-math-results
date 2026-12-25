# Gate 2 Independent Novelty Check — `milson-ejc1498-conj6-1-simplex-distinct`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-4` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T19:44:26Z` (initial sweep `2026-12-25T19:43:11Z`; citer/PDF sweep `2026-12-25T19:44:26Z`)
- **Target:** `targets/milson-ejc1498-conj6-1-simplex-distinct/` (`owner: scout-2`, `status: candidate`, `outcome: proved`)
- **Primary source:** R. Milson, *"Composition sum identities related to the distribution of coordinate values in a discrete simplex"*, *The Electronic Journal of Combinatorics* **7** (2000), `#R20`, pp. 1–14, `doi:10.37236/1498`, `arXiv:math/0003126v1` (Diamond OA, accepted `2000-04-13`, zero paywalled extension).
- **Exact claim checked:** `YES` (`PROVED`) — Conjecture 6.1 (p. 13): for all $N > 2$, $1 \le d < N/2$ (stronger than $d < N/2 - 1$), $n \ge N$, and $2 \le l \le l_0(N,d,n)$ (with $l_0 \ge 2$ and $l_0 = \Theta_{N,d}(\sqrt{n}) \to \infty$), more $l$-element subsets of $S^N(n)$ have distinct $x_{d+1}$ coordinates than distinct $x_d$ coordinates.

## 1. Citation Graph Expansion & `PDFKit` Full-Text Scans (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`CR`, `10.37236/1498`):** `HTTP 200`, `ref_by=1`, `published=2000-04-13`, `update_to=None`.
- **OpenCitations v2 (`OCv2`, `doi:10.37236/1498`):** `HTTP 200`, `n=1` (`10.4169/amer.math.monthly.122.03.256`).
- **Semantic Scholar (`S2 DOI:10.37236/1498`):** `HTTP 200`, **`cc=2`, `got=2`** — caught **1 citer missed by `scout-2` & `OCv2`**:
  1. **Kassie Archer (2016), *"Descents of $\lambda$-unimodal cycles in a character formula"***, *Discrete Mathematics* **339**(10), pp. 2399–2409, `doi:10.1016/j.disc.2016.04.006`, `arXiv:1401.2433v3` (`CR ref_by=1`, `OCv2=1`, `S2 cc=3`: `1804.02490`, `10.37236/6954`, `1606.04502`, all unimodal cycles / Gelfand character).
  2. **Matthias Beck & Neville Robbins (2015), *"Variations on a Generating-Function Theme: Enumerating Compositions with Parts Avoiding an Arithmetic Sequence"***, *Amer. Math. Monthly* **122**(3), pp. 256–263, `doi:10.4169/amer.math.monthly.122.03.256`, `arXiv:1403.0665v2`.

### `PDFKit` Full-Text Scans (`4` OA PDFs, `44` pp., `88,007` Swift chars / `91,848` B UTF-8 — all clean)

| Doc | Pages | Swift chars | UTF-8 B | Key hits & verdict |
|---|---:|---:|---:|---|
| `arXiv:1403.0665v2` (Beck–Robbins 2015 preprint) | 7 | 15,876 | 16,492 | `milson:1`, `discrete simplex:1` (bib `[12]` only); `0` Conjecture 6.1 / `order simplex` / `distinct`. Clean. |
| `arXiv:1401.2433v3` (Archer 2016 preprint) | 16 | 38,723 | 40,963 | `0` `milson`/`simplex`/`conjecture 6.1`/`1498`/`0003126` (`distinct:3` unrelated). Clean. |
| `arXiv:math/0003126v1` (Milson preprint) | 16 | 25,593 | 26,282 | Same Conjecture 6.1 verbatim (no revision/erratum). |
| `arXiv:math/9811041v1` (Milson 1998) | 5 | 7,815 | 8,111 | `milson:2`; `0` Conjecture 6.1 / simplex. Clean. |
| **G2 Total (`4` OA PDFs)** | **44** | **88,007** | **91,848** | **All clean** |

## 2. Mandatory Registries, `arXiv`, `GitHub` & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/727` files in `0.14s`.
- **`mathdiscoveries.org/sitemap.xml`:** `536` URLs; `4` unrelated `simplex` URLs (`gioan-sol-subsol-simplex-fixity`, `relu-simplex-conjecture-with-signed-weights`).
- **`palomar_152.xml`:** `0` hits (`milson`, `1498`, `discrete simplex`, `order simplex`, `composition sum`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'10.37236/1498'={}`, `'Milson'={}`, `'discrete simplex'` (`1` conj `Erdos174`, `1` outclaim `IIS-C-0404`, `6` printed reports — all unrelated).
- **`arXiv` API (`HTTP 200` — closed `scout-2` residual):**
  - `au:Milson AND (all:simplex OR all:composition)`: `2` (`math/0003126v1`, `math/9811041v1` — both scanned above).
  - `au:Beck AND au:Robbins AND all:composition`: `1` (`1403.0665v2` — scanned above).
  - `all:"order simplex" AND all:"distinct"`: `0`.
  - `all:"composition sum identities"`: `1` (`math/0003126v1`).
- **`lefttosolve.com` (`LTS` API):** `'10.37236/1498'` (`2064`, `hits=0`), `'Milson simplex'` (`316`, `hits=0`), `'composition sum identities'` (`6`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `'10.37236/1498'=0`, `'Milson'=0`, `'discrete simplex'=1` (`2610.00366` *"Finite Multiset Codes and Affine Lattice Restrictions"*, half-L1 codes, distinct).
- **`Zenodo` (`ZN` API):** `'"10.37236/1498"'=0`, `'"composition sum identities"'=0`, `'"discrete simplex" "Milson"'=59` (broad).
- **`Figshare` (`FS` API):** `'10.37236/1498'` (`5`, `rel=0`), `'Milson simplex'` (`0`), `'composition sum identities'` (`5`, `rel=0`).
- **`HAL` API:** `0/0/0`.
- **`DataCite` (`DC` API):** `'"10.37236/1498"'=0`, `'"composition sum identities"'=1` (self `math/0003126`); `'"Milson" AND "simplex"'` timed out.
- **`GitHub` (`GH` API):** exact `"10.37236/1498" OR "v7i1r20" OR "math/0003126"` -> `issues=6` (all unrelated noise), `repositories=0`; `"composition sum identities"` -> `issues=67` (top 5 unrelated, incl. `lefttosolve2#315251` Pitman–Stanley).
- **`search_web` (`5` queries):** `4` initial queries + `1` query on Archer (2016) (*DM* 339, proves Adin–Roichman conjecture on descents of $\lambda$-unimodal cycles) — `0` prior resolutions of Conjecture 6.1.

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **`Archer 2016` published VoR diff (`10.1016/j.disc.2016.04.006`, Elsevier BRONZE OA / ScienceDirect):** NOT bypassed; preprint `arXiv:1401.2433v3` was scanned full-text above (`0` `milson` hits, whereas `S2` indexes a citation to `1498` in the published VoR — likely a passing bib addition in the revised journal version, flagged for Gate 3 if openly reachable).
3. **`Beck & Robbins 2015` published VoR diff (`10.4169/amer.math.monthly.122.03.256`, paywalled):** preprint `arXiv:1403.0665v2` scanned full-text (`milson:1` bib only).
4. **`DC` timeout** (`"Milson" AND "simplex"`), **`math-ph/9912007`** (Milson's earlier differential-equation residue preprint), broad `ZN`/`GH` counts, and **`DBLP` / `ECCC` / MathSciNet / zbMATH** (anti-bot/closed, not bypassed).
