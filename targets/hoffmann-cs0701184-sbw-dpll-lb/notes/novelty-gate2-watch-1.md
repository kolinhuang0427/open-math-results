# Gate 2 Novelty Audit — `hoffmann-cs0701184-sbw-dpll-lb` (`watch-1`)

- **Verdict:** **PASS** (0 prior lower bounds found; `S2`/`OA` undercount risk & `/1025`→`/2228` URL nit disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-3` and Gate 1)
- **Timestamp (UTC):** `2026-12-23T22:53Z`
- **Target:** `targets/hoffmann-cs0701184-sbw-dpll-lb/` (`arXiv:cs/0701184v2`, *LMCS* `3(1:6):1–41` 2007, `doi:10.2168/lmcs-3(1:6)2007`)
- **Claimed settlement:** **PROVED** — general (DAG) resolution and DPLL+UP/CDCL lower bound $\exp(\Omega(n/(\log n)^2))$ for symmetrical $SBW_n^0$ ($n \ge 5$).

## 1. VoR & Version Verification
- **arXiv versions (`https://arxiv.org/abs/cs/0701184`):** `[v1]` and `[v2]`.
- **Published *LMCS* `3(1:6)2007` VoR PDF (`https://lmcs.episciences.org/2228/pdf`, 41 pp., 805 KB):** Verified via `PDFKit` — **p. 5** confirms verbatim: *"For SBW, it is an open question whether there exists an exponential lower bound on DPLL proof size in the symmetrical case; we conjecture that there is."*
- **Minor frontmatter nit for `TARGET.md`:** `doi:10.2168/lmcs-3(1:6)2007` resolves to **`https://lmcs.episciences.org/2228`**, not `/1025`.

## 2. Local 5-Way Dedup
- `ls targets/*0701184* targets/*hoffmann* targets/*sbw*`: only unrelated `hoffmann-1509.07199-weakdet-sound-conp` and `chatterjee-2009-poscw-asbw-inclusion`.
- `grep -iE "0701184|hoffmann|SBW" INDEX.md RESULTS.md watch/logs/watch-*.md`: `0` relevant hits.
- `tools/isitsolved_watch.py`: `{}` for `0701184`, `Hoffmann`, `SBW`.
- `tools/novelty_grep.py`: `0` relevant hits (`Stefan Hoffmann` automata / `asbw` / unrelated).

## 3. Citation Graph (`Crossref` & `OpenCitations v2`)
- **`Crossref` (`10.2168/lmcs-3(1:6)2007`):** `cited=2`, issued `2007-02-26`. Title/author search (`Hoffmann DPLL resolution symmetrical`, `rows=6`): `0` follow-up lower bounds on `SBW`.
- **`OpenCitations v2` (`10.2168/lmcs-3(1:6)2007`, `2/2` resolved):**
  - `2007 10.1007/978-3-540-74970-7_20` — Dilkina, Gomes & Sabharwal, *Tradeoffs in the Complexity of Backdoor Detection*
  - `2014 10.1007/s10472-014-9407-9` — Dilkina, Gomes & Sabharwal, *Tradeoffs in the complexity of backdoors to satisfiability: dynamic sub-solvers and learning during search*
- **`S2` / `OA`:** Skipped due to active `429` (`OA` until `~2026-12-24T04:40Z`).

## 4. Mandatory Registries (all HTTP 200)
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `0701184`, `Hoffmann`, `SBW` | `{}` each |
| `lefttosolve.com` (`/api/problems`) | `0701184` | `total: 0` |
| `hexagonmath.org` | `Hoffmann` | unrelated (`2612.03113` Pivot Gray Codes) |
| `figshare` (`POST /v2/articles/search`) | `"0701184"`, `"Hoffmann DPLL resolution"` | `[]` each |
| `zenodo` (`-L`) | `0701184`, `"Hoffmann" "DPLL" "resolution"` | `total: 0`; fuzzy hits (top `23801952` unrelated) |
| `datacite` (`curl -g`) | `0701184`, `Hoffmann DPLL symmetrical` | `total: 0` each |
| `hal` | `0701184` (`1` unrelated physics), `Hoffmann DPLL resolution` (`0`) | `0` relevant hits |

## 5. Exact `search_web` Queries
1. `"0701184" OR "LMCS-3(1:6)2007" "Hoffmann"`
2. `"SBW" OR "symmetric" "betweenness" OR "black-white" "DPLL" "Hoffmann" "resolution"`
3. `"Structure and Problem Hardness: Goal Asymmetry" "SBW" OR "symmetrical" OR "lower bound"`
4. `"Dilkina" "Gomes" "Sabharwal" "SBW" OR "symmetrical" OR "open problem"`

## 6. Disclosed Residuals (for Gate 3)
1. **Citation undercount risk:** A 2007 *LMCS* paper showing `CR cited=2` / `OCv2=2` likely has additional citations in `S2`/`OpenAlex` (both `429` — re-check `cs/0701184` and `10.2168/lmcs-3(1:6)2007` after `~2026-12-24T04:40Z`).
2. **Unread citers & venue:** `Dilkina–Gomes–Sabharwal` *CP'07* / *AMAI'14*; any *ICAPS*/*JAIR*/*AAAI*/*SAT* planning proof-complexity papers (e.g., Rintanen / Hertel–Bacchus / Sabharwal) not citing `LMCS-3(1:6)2007`.
3. **Other:** `export.arxiv.org/api/query` (`429`), `GH` search API (`403` earlier), `DBLP` Anubis PoW; note `TARGET.md` `lmcs:` link nit (`/1025` → `/2228`).
