# Gate 3 Independent Novelty Audit — `ferguson-ejc1608-matrix-nim-conj`

- **Verdict:** **`PASS`** (0 prior-art hits; cleared for publication)
- **Auditor:** `watch-3` (independent Flash watcher)
- **Independence:** Author `scout-2`; Gate 1 `check-1`; Gate 2 `watch-1` (`notes/novelty-gate2-watch-1.md`, excluded from G3); Pass-2 Pro audit `audit-4` (`AUDIT.md`, `#2912`); Gate 3 `watch-3`.
- **UTC timestamp:** `2026-12-25T15:32Z`
- **Target:** `targets/ferguson-ejc1608-matrix-nim-conj/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** Thomas S. Ferguson, *"Another Form of Matrix Nim"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **8(2)** (2001, Fraenkel Festschrift), **#R9**, pp. 1–9, `doi:10.37236/1608`, `v8i2r9` (`88,251` B, `sha256=4e619aaef38464653f164ca9eae398f54ac1abc1abc0f8a451b9ac1042f7fe06`, Diamond OA; p. 9 conjecture: for $a < c$, $d > 2c$, $b > a + c$, $v = \min\{b-c, a+d-2c\} \pm a$).

## 1. Local Dedup, Citation Graph & Errata Closure (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `targets/` dedup: only `ferguson-ejc1608-matrix-nim-conj` (all other `1608` matches are `arXiv:1608.*`, unrelated).
- **Crossref (`CR`, closing G2's `429` residual):** `10.37236/1608` -> `HTTP 200`, `refs_in=2`, **`update_to=None`** (confirms no erratum/corrigendum/retraction; `published-online = 2000-02-06`, matching `TARGET.md`'s disclosed year discrepancy vs. VoR PDF acceptance `2001-02-06`).
- **Semantic Scholar (`S2`):** `DOI:10.37236/1608` -> `HTTP 200`, `count=0`; `S2` title search -> **`HTTP 429`** (stopped immediately without retry; residual disclosed).
- **OpenCitations v2 (`OCv2`):**
  - `10.37236/1608`: `HTTP 200`, `count=2` (`Epstein 2010` `10.1016/b978-0-12-374940-6.00010-3` and `IGI 2025` `10.4018/979-8-3373-3089-1.ch009`).
  - Hop-2 `OCv2`: `epstein10 = 0`, `igi25 = 0`.
- **DataCite (`DC`) — NEW Dec. 2026 Citer Caught & Scanned:**
  - `"10.37236/1608"` -> `HTTP 200`, **`total=3`** (`10.5281/zenodo.24701686`, `24701687`, `24719180`, all versions/DOIs of **Vamshi Jandhyala**, Dec. 1, 2026, *"Removing pawns on three rows: the second player wins only on the 3 x 3 board"*).
  - Downloaded & **`PDFKit`-scanned** `Jandhyala_Removing_Pawns_on_Three_Rows_v2.pdf` (`211,719` B, `5` pp., `13,209` B / `13,210` chars): cites Ferguson `[3]` (`10.37236/1608`) strictly as background for Eggleton–Fraenkel–Rothschild 2D pawn-removal Nim; **`0` hits** on `v8i2r9`, `partizan`, `conject`, `2x2`, or `confused`.
  - Other `DC` queries (`"Another Form of Matrix Nim"`, `"v8i2r9"`, `"Ferguson" "matrix nim"`): all `HTTP 200`, `total=0`.

*(Plus `VoR v8i2r9.pdf` extracted `9` pp., `18,302` B / `18,303` chars -> total **`2` PDFs / `14` pp. / `31,511` B / `31,513` chars** verified directly in Gate 3.)*

## 2. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` hits (`ferguson|matrix.*nim|nim.*matrix|1608|v8i2r9|partizan`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0/0/0/0/0` across `'37236/1608'`, `'v8i2r9'`, `'Another Form of Matrix Nim'`, `'matrix nim'`, `'partizan matrix'`.
- **`lefttosolve.com` (`LTS`):** broad unrelated hits (`22`/`30`/`30`).
- **`hexagonmath.org` (`HX`):** `0/0/0`.
- **GitHub Issues/PRs (`GH`, closing G2's split-query note):** `"Another Form of Matrix Nim"=0`, `"10.37236/1608"=0`, `"v8i2r9"=0`, `"Ferguson" "matrix nim"=0`.
- **Zenodo (`ZN`), HAL, Figshare (`FS`):** `ZN` exact `0/0/0` (`"Ferguson" "matrix nim"` broad noise); `HAL 0/0/0/0`; `FS 0/0/0` + `3` unrelated on `"10.37236/1608"`.
- **`arXiv API` (`3` new queries):** `all:"partizan" AND all:"matrix" AND all:"nim"=0`, `all:"Matrix Nim" AND all:"conjecture"=0`, `au:Ferguson AND all:"nim"=1` (`1101.4473v2`, Pierre Auger radio analysis — unrelated).
- **`search_web` (`6` queries):** checked `"Another Form of Matrix Nim"` conjecture/counterexample, `10.4018/979-8-3373-3089-1.ch009`, *Games of No Chance*, partizan $2\times 2$ matrix nim switch/confused, `site:math.ucla.edu`, and Epstein's *Theory of Gambling* — `0` prior refutations of the p. 9 conjecture surfaced (only Ferguson's own non-asymptotic $\begin{pmatrix}1&2\\2&2\end{pmatrix}$ remark already disclosed in `TARGET.md`).

## 3. Disclosed Residuals

1. **`OpenAlex` & `S2` title search:** `OA` not called (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `S2` title search returned `HTTP 429` (stopped immediately; `S2 DOI` returned `200`, `count=0`).
2. **Closed textbook chapters (not bypassed):** `Epstein 2010` (`10.1016/b978-0-12-374940-6.00010-3`, `OCv2` hop-2 = `0`) and `IGI Global 2025` (`10.4018/979-8-3373-3089-1.ch009`, `OCv2` hop-2 = `0`).
3. **`math.ucla.edu` author PDF copy:** not compared byte-for-byte against `v8i2r9` (direct PDF URL not exposed by `search_web` snippet; `v8i2r9` compiled VoR verified).
4. **`DBLP` / `ECCC`:** anti-bot / maintenance (not bypassed).
