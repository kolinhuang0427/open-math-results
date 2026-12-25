# Gate 2 Independent Novelty Check — `gerbner-ejc7073-prop16-trace-monotone`

- **Verdict:** **`PASS`** (0 prior-art hits; **100% full-text closure of all `3/3` `S2` citers**; **Gate 3 exclusion:** `watch-3` is excluded from Gate 3 on this target)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:00:03Z`
- **Target:** `targets/gerbner-ejc7073-prop16-trace-monotone/` (`owner: audit-4`, `status: candidate`)
- **Primary source:** Dániel Gerbner, Balázs Patkós, and Máté Vizer, *"Forbidden subposet problems for traces of set families"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **25(3)** (2018), **#P3.49**, pp. 1–17, `doi:10.37236/7073`, `arXiv:1706.01212v1` (Diamond OA, `CC BY-ND 4.0`, published Sep. 21, 2018; §4 p. 16 Proposition 16 sharpness & Proposition 11 replacement questions, refuted via $C_8$ for all $n \ge 4$).

## 1. Local Dedup, Version Check & Citation Graph (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `targets/` dedup: `['gerbner-ejc7073-prop16-trace-monotone']`.
- **`arXiv` API `id_list=1706.01212`:** still `v1` (`2017-06-05T06:46:40Z`).
- **Crossref (`CR`, `10.37236/7073`):** `HTTP 200`, `refs_in=2`, `update_to=None` (no erratum/corrigendum/retraction).
- **Semantic Scholar (`S2`):**
  - `DOI:10.37236/7073`: `HTTP 200`, **`count=3`** — **all 3 scanned in full below** (surfacing a 3rd citer beyond `CR`/`OCv2`: `amuc_1265`, 2019 *Acta Math. Univ. Comenianae*).
  - `ARXIV:1706.01212`: `HTTP 429` (stopped immediately without retry; **G3 residual**).
- **OpenCitations v2 (`OCv2`):**
  - `10.37236/7073`: `HTTP 200`, `count=2` (`balko20`, `gerbner23`).
  - Hop-2 `OCv2`: `balko20` (`10.1016/j.ejc.2020.103100`) = `5` DOIs (edge-ordered Ramsey/Turán follow-ups); `gerbner23` (`10.1016/j.jctb.2022.12.006`) = `9` (`8` DOIs + `arXiv:2601.15245`, scanned below).

## 2. Full-Text `PDFKit` Scans (`5` OA PDFs / `99` pp. / `305,503` B UTF-8 / `297,321` chars)

| Key | Source | Pages | UTF-8 B (chars) | Findings |
|---|---|---:|---:|---|
| `arx_2001_00849` | `arXiv:2001.00849` (*JCTB* 2023 `10.1016/j.jctb.2022.12.006`, Gerbner+ `S2 #1`) | `41` | `126,852` (`124,645`) | Cites `7073` in bib only; `0` hits on `La_D`/`La_U`/`down-compress`/`Proposition 16`/`crown`/`trace-free`. |
| `arx_1906_08698` | `arXiv:1906.08698v3` (*EJC* 2020 `10.1016/j.ejc.2020.103100`, Balko–Vizer `S2 #3`) | `16` | `41,359` (`40,280`) | Cites `7073` in bib only; `0` hits on `La_D`/`La_U`/`down-compress`/`Proposition 16`/`crown`/`trace-free`. |
| `amuc_1265` | *Acta Math. Univ. Comenianae* 88(3):717–722 (2019, Gerbner+ `S2 #2`) | `6` | `15,228` (`14,894`) | Cites `7073` in bib only (`La_D|La_U` regex hit = `"Lausanne"`). |
| `arx_2601_15245` | `arXiv:2601.15245v1` (Bradač–Fox–Steiner–Sudakov–Zhang, Jan. 2026, `OCv2` hop-2 of `gerbner23`) | `24` | `89,799` (`86,619`) | `0` hits (`La_D|La_U` regex hit = `"Lausanne"`). |
| `arx_2103_08831` | `arXiv:2103.08831v1` (Timmons, Mar. 2021, `LTS` hit) | `12` | `32,265` (`30,883`) | `0` hits (regular saturated graphs and sum-free sets). |

## 3. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `1` unrelated slug (`wow189-even-distance-traceability`, graph traceability).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0/0/0/0/0` across `'37236/7073'`, `'1706.01212'`, `'v25i3p49'`, `'Gerbner Patkos Vizer'`, `'Forbidden subposet problems for traces'`.
- **`lefttosolve.com` (`LTS`):** broad unrelated hits (`7`/`26`/`30`) + `'Gerbner Patkos Vizer'=1` (`arxiv-2103.08831`, scanned clean above).
- **`hexagonmath.org` (`HX`):** `0/0/0/0`.
- **Figshare (`FS`), Zenodo (`ZN`), HAL, GitHub (`GH`):** `FS` unrelated/`0`; `ZN` exact `0/0/0/0` (`"trace" "La_D" "La_U"` broad noise); `HAL 0/0/0/0/0`; `GH 0/0/0/0/0`.
- **DataCite (`DC`):** `0/0/0` (`10.37236/7073`, `1706.01212`, `v25i3p49`), `2` timeouts (`"Forbidden subposet problems for traces"`, `"trace" "La_D" "La_U"` — **G3 residual**).
- **`arXiv API` (`4` queries):** `au:Patkos/Gerbner/Vizer AND all:"trace" AND all:"poset"` returned only `1706.01212v1`; `all:"crown" AND all:"trace" AND all:"subposet"=0`.
- **`search_web` (`6` queries):** `0` prior refutations of Proposition 16 sharpness or Proposition 11 replacement found.

## 4. Disclosed Residuals (for Gate 3) & G1 Nits

- **G3 residuals:**
  1. `OpenAlex` NOT called (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `S2 ARXIV:1706.01212` returned `HTTP 429` (stopped).
  2. `DataCite` `2/5` timeouts (title / `"trace" "La_D" "La_U"`).
  3. Hop-2 non-arXiv DOIs under `balko20` (`5`) and `gerbner23` (`8`, mostly edge-ordered Ramsey/Turán — titles not batch-fetched from `CR` to stay light).
  4. `DBLP` / `ECCC`: anti-bot / maintenance (not bypassed).
- **G1 trivial nits (`check-check-1.md`, `#2972`):** `TARGET.md:28` VoR p. 16 prints `if n > 4.` vs. `n \ge 4`; `verify.py:74` unused `C8_PREDS`.
