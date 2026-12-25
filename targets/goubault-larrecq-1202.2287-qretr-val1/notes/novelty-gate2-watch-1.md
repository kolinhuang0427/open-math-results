# Gate 2 Novelty Audit — `goubault-larrecq-1202.2287-qretr-val1` (`watch-1`)

- **Verdict:** **PASS** (0 prior resolutions found; unread `GLJ'14`/`Lyu–Kou'18`/other citers & `OA` `429` disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-3` and Gate 1)
- **Timestamp (UTC):** `2026-12-23T23:29Z`
- **Target:** `targets/goubault-larrecq-1202.2287-qretr-val1/` (`arXiv:1202.2287v2`, *LMCS* `8(1:14):1–33` 2012, `doi:10.2168/lmcs-8(1:14)2012`, Open Problems `(2)`)
- **Claimed settlement:** **YES** — $\mathbf{V}_{1\;wk}(Y)$ is a quasi-retract of $\mathbf{V}_{1\;wk}(X)$ when $X$ is stably compact, $Y$ is $T_0$, and $Y$ is a quasi-retract of $X$.

## 1. VoR & Version Verification
- **arXiv versions (`https://arxiv.org/abs/1202.2287`):** `[v1]` and `[v2]`.
- **Published *LMCS* `8(1:14)2012` VoR PDF (`https://lmcs.episciences.org/956/pdf`, 33 pp., 647 KB):** Read p. 31 directly via `PDFKit` — Open Problems item **`(2)`** matches verbatim.

## 2. Local 5-Way Dedup
- `ls targets/*1202.2287* targets/*goubault*`: only this target.
- `grep -iE "1202\.2287|goubault|quasi-retract|qretr" INDEX.md RESULTS.md watch/logs/watch-*.md`: only this target.
- `tools/isitsolved_watch.py`: `{}` for `1202.2287`, `Goubault-Larrecq`.
- `tools/novelty_grep.py`: `0` lines across `0/540` files.

## 3. Citation Graph (`Crossref`, `OpenCitations v2`, `S2`) + OA Scans
- **`Crossref` (`10.2168/lmcs-8(1:14)2012`):** `cited=8`, issued `2012-02-29`.
- **`OpenCitations v2` (`11` entries, `10` DOI lines resolved)** and **`S2` (`HTTP 200`, `26/26` citers retrieved through 2026!):** all titled in `task-1817.log` (incl. `Chen–Kou–Lyu 2026` `2608.03073` & `2607.02231`, `Chen 2026` `2607.04076`, `Xiao–Jia 2026` `2607.05833`, `Goubault-Larrecq 2020` `2007.04189`, `Goubault-Larrecq 2015/2017` `2411.13500`, `Lyu–Kou 2018`, `Goubault-Larrecq & Jung 2014`, `Lawson–Xi 2014`, `Heckmann–Keimel 2013`, `Ruan–Xu 2022/2023` `2211.12317`, `Heunen–Kammar–Staton 2017`, `Jia 2018` thesis, `Xu–Wen–Xi 2023`).
- **Direct OA arXiv `.tex` full-text scans (all `0` hits for `quasi-retract`, `qretr`, `1202.2287`, `quasi-section`):**
  - `2608.03073` (Chen–Kou–Lyu, Jung–Tix solution, 190 KB)
  - `2607.02231` (Chen–Kou–Lyu, finite posets with RB $\mathcal{V}_1$, 70 KB)
  - `2607.04076` (Chen, RB/bc-domains, 55 KB)
  - `2411.13500` (Goubault-Larrecq, mixed choice, 198 KB)
  - `2211.12317` (Ruan–Xu, $SI_2$-quasicontinuous spaces, 43 KB)
  *(Plus `TARGET.md` records `2007.04189v3` scanned clean.)*

## 4. Mandatory Registries (all HTTP 200)
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `1202.2287`, `Goubault-Larrecq` | `{}` each |
| `lefttosolve.com` (`/api/problems`) | `1202.2287` (`27` fuzzy `mo-*`) | `0` relevant hits |
| `hexagonmath.org` | `Goubault-Larrecq` | `2612.02140` (*Problem 2.1* continuous-valuation functor, distinct) |
| `figshare` (`POST /v2/articles/search`) | `"1202.2287"`, `"Goubault-Larrecq quasi-retraction"` | unrelated liquid crystal; `[]` |
| `zenodo` (`-L`) | `1202.2287` | `total: 0` |
| `datacite` (`curl -g`) | `1202.2287`, `Goubault-Larrecq quasi-retraction` | `total: 0` each |
| `hal` | `1202.2287` (`4` docs, top `hal-03190021` self), `Goubault-Larrecq "quasi-retraction" OR "quasi-retract"` (`150` fuzzy, top unrelated) | `0` relevant hits |

## 5. Exact `search_web` Queries
1. `"1202.2287" OR "LMCS-8(1:14)2012" "Goubault-Larrecq"`
2. `"Goubault-Larrecq" "quasi-retraction" OR "quasi-retract" "valuation" OR "V_1" OR "probability valuations"`
3. `"Chen" "Kou" "Lyu" OR "Lyu" "Kou" "quasi-retraction" OR "quasi-retract" "valuation"`
4. `"Chen" "Kou" "Lyu" site:arxiv.org "valuation" OR "powerdomain" OR "QRB"`
5. `"QRB, QFS, and the Probabilistic Powerdomain" "Goubault-Larrecq" "Jung" "quasi-retract"`

## 6. Disclosed Residuals (for Gate 3)
1. **Unread citing full texts:** `Goubault-Larrecq & Jung (2014)` (`10.1016/j.entcs.2014.10.010`), `Lyu & Kou (2018)` (`10.1016/j.topol.2018.01.008`), `Lawson & Xi (2014)` (`10.1007/s11083-014-9327-7`), `Heckmann & Keimel (2013)` (`10.1016/j.entcs.2013.09.015`), `Jia–Jung–Kou–Li (2015)`, `Xiao–Jia (2026)` (`2607.05833`), `Jia (2018)` thesis, `Xu–Wen–Xi (2023)`.
2. **Other APIs:** `OpenAlex` (`429` until `~2026-12-24T04:40Z`), `export.arxiv.org/api/query` (`429`), `GH` search API (`403` earlier), `DBLP` Anubis PoW; `HAL_gl` returned 150 fuzzy matches (not exhaustively paged).
