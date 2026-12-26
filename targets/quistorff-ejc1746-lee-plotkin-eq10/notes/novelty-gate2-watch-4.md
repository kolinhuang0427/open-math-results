# Gate 2 Independent Novelty Check — `quistorff-ejc1746-lee-plotkin-eq10`

- **Verdict:** **`PASS`** (0 OA prior-art hits; **Gate 3 exclusion:** `watch-4` is strictly excluded from Gate 3 on this target; **prominent paywalled residual** on `DAM 2006` disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:46:18Z` (initial sweep `2026-12-25T16:44:51Z`; hop-2/PDF sweep `2026-12-25T16:46:18Z`)
- **Target:** `targets/quistorff-ejc1746-lee-plotkin-eq10/` (`owner: scout-2`, `status: candidate`)
- **Primary source:** Jörn Quistorff, *"Some Remarks on the Plotkin Bound"*, *The Electronic Journal of Combinatorics* **10** (2003), `#N6`, pp. 1–8, `doi:10.37236/1746`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n6` (Diamond OA, published `2003-06-27`).
- **Exact claim checked:** `YES` (`PROVED`) — equality holds in Eq. (10) (Theorem 6, pp. 6–7) for all odd $q \ge 3$ and all $u = aq + b$ ($0 \le b < q$): $P_q^L(u) = a(u+b)(q^2-1)/8 + P_q^L(b)$.

## 1. Citation Graph & Hop-2 Expansion (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Semantic Scholar (`S2 DOI:10.37236/1746`):** returned **`HTTP 429`** -> stopped S2 immediately.
- **Crossref (`CR`):**
  - `10.37236/1746`: `HTTP 200`, **`ref_by=3`**, `published=2003-06-27`, `update_to=None` *(note: `CR` counts `3` citers vs `OCv2` `2` — 1 unindexed citer residual for Gate 3)*.
  - `10.1016/j.dam.2006.01.009` (Quistorff 2006, *"New upper bounds on Lee codes"*): `HTTP 200`, **`ref_by=8`**, `published=2006-06`, `update_to=None`, `abstract=None`.
- **OpenCitations v2 (`OCv2`):**
  - `doi:10.37236/1746`: `HTTP 200`, `n=2` (`10.1016/j.dam.2006.01.009`, `10.1016/j.disc.2007.01.005` — both self-citations, Elsevier paywalled).
  - `doi:10.1016/j.dam.2006.01.009` (hop-2): `HTTP 200`, **`n=9`** (`8` DOIs resolved via Crossref + `arXiv:1406.3466v1`):
    1. `10.1016/j.ejc.2008.04.007` — Horak (2009), *Tilings in Lee metric*, *EJC* (paywalled).
    2. `10.1109/ispa.2013.6703787` — Astola & Tabus (2013), *Bounds on the size of Lee-codes*, *ISPA* (paywalled).
    3. `10.1007/s40840-016-0397-0` — Shao, Vesel, Xu (2016), *2-Distance Chromatic Number of Cartesian Products of Cycles* (distinct).
    4. `10.1016/j.dam.2011.07.022` — Kim & Kim (2011), *2-distance coloring ... using optimal Lee codes*, *DAM* (distinct).
    5. `10.1049/el.2014.4300` — Astola & Tabus (2015), *Sharpening the linear programming bound for linear Lee codes*, *Electron. Lett.* (paywalled).
    6. `10.1016/j.disc.2019.05.019` — Polak (2019), *Semidefinite programming bounds for Lee codes*, *DM* (paywalled).
    7. `10.1080/09720529.2007.10698106` — Quistorff (2007), *Fundamentals of coding type problems*, *JDMSC* (paywalled).
    8. `10.1016/j.disc.2008.03.019` — Horak (2009), *On perfect Lee codes*, *DM* (paywalled).
    9. `arXiv:1406.3466v1` — scanned via `PDFKit` below.
  - `doi:10.1016/j.disc.2007.01.005` (hop-2): `HTTP 200`, `n=14` (Rosenbloom–Tsfasman generalization, mostly `IEEE TIT` / `AMC` / `DM`).

### `PDFKit` Full-Text Scans (`4` OA PDFs, `80` pp., `197,402` Swift chars / `205,510` B UTF-8 — all clean)

| Doc | Pages | Swift chars | UTF-8 B | Key hits & verdict |
|---|---:|---:|---:|---|
| `arXiv:1406.3466v1` (citer of `DAM 2006`) | 19 | 39,211 | 40,796 | `plotkin:4` (survey intro only), `equality:13`; `0` `quistorff`/`wyner`/`aq+b`/`odd q`. Clean. |
| `arXiv:2103.07749v2` (*Bounds for Ring-Based Coding Theory*) | 12 | 22,420 | 23,221 | `plotkin:18`, `equality:13` (homogeneous weight on Frobenius rings); `0` `quistorff`/`wyner`. Clean. |
| `arXiv:2605.14603v3` (*Quaternary codes, Plotkin-defects*) | 36 | 65,335 | 70,334 | `plotkin:89`, `wyner:1`, `graham:1` (bib `[42]` only); `0` `quistorff`/`p_q`/`aq+b`. Clean. |
| `arXiv:1906.03964` (surfaced via `search_web` for `DAM 2006` citing preprints) | 13 | 70,436 | 71,159 | `0` hits across all keywords (`quistorff`/`1746`/`plotkin`/`wyner`/`graham`/`p_q`/`aq+b`/`odd q`). Clean. |
| **G2 Total (`4` OA PDFs)** | **80** | **197,402** | **205,510** | **All clean** |

## 2. Mandatory Registries, `arXiv`, `GitHub` & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/712` files in `0.04s`.
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs, `0` hits.
- **`palomar_149.xml`:** `0` hits (`quistorff`, `plotkin`, `lee metric`, `lee distance`, `1746`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0/0/0` (`'10.37236/1746'`, `'Quistorff'`, `'Lee-metric Plotkin'`).
- **`arXiv` API (`HTTP 200` — closed `scout-2` residual):**
  - `all:"Plotkin bound" AND all:"Lee"`: `2` (`2103.07749v2`, `2605.14603v3` — both scanned above).
  - `all:"sum of Lee distances" OR (all:"pairwise Lee" AND all:"maximum")`: `0`.
  - `au:Quistorff OR all:Quistorff`: `4` (causal inference, unrelated author).
- **`lefttosolve.com` (`LTS` API):** `'10.37236/1746'` (`2091`, `hits=0`), `'Quistorff Plotkin'` (`3`, `hits=0`), `'Lee metric Plotkin'` (`2101`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `0/0/0`.
- **`Zenodo` (`ZN` API):** `'"10.37236/1746"'=0`, broad `'640'` / `'106109'`.
- **`Figshare` (`FS` API):** `'10.37236/1746'` (`5`, `rel=0`), `'Quistorff Plotkin'` (`0`), `'Lee metric Plotkin bound'` (`0`).
- **`HAL` API:** `0/0/0`.
- **`DataCite` (`DC` API):** `'"10.37236/1746"'=0` (on retry; initial batch timed out on all `3` DC queries).
- **`GitHub` (`GH` API):** `GH_EXACT_DOI=0` (`"10.37236/1746" OR "10.1016/j.dam.2006.01.009"`); broad `GH_REPO=77` (Katz–Plotkin aerodynamics / Andrew Plotkin Glk), `GH_ISS=1056` (top 5 unrelated binary/RS/Hirsch–Plotkin).
- **`search_web` (`8` queries across both turns):** `0` prior proofs of equality in Eq. (10) surfaced (`DAM 2006` abstracts/snippets describe improved bounds/tables on $A_q^L(n,d)$ without stating equality in Eq. (10), though full text is paywalled).

## 3. Disclosed Residuals (for Gate 3)

1. **Prominent paywalled residual — Quistorff's own follow-ups:** `10.1016/j.dam.2006.01.009` (*DAM* 2006, *"New upper bounds on Lee codes"*, explicitly disclaimed in `TARGET.md`), `10.1016/j.disc.2007.01.005` (*DM* 2007), `10.1080/09720529.2007.10698106` (*JDMSC* 2007), plus paywalled `DAM 2006` citers (Horak `EJC 2009`/`DM 2009`, Astola–Tabus `ISPA 2013`/`EL 2015`, Polak `DM 2019`). None bypassed.
2. **`OpenAlex` & `Semantic Scholar`:** `OA` NOT called (`429` ~`04:40Z`); `S2 DOI:10.37236/1746` returned `HTTP 429` (stopped cleanly).
3. **`CR` vs `OCv2` discrepancy:** `CR 10.37236/1746` reports `ref_by=3` vs `OCv2=2` (1 unindexed citer to check when `S2`/`OA` clear).
4. **Timed-out `DC` queries** (`"Quistorff" AND "Lee"`, `"Plotkin bound" AND "Lee"`), broad `ZN`/`GH` counts, and **`DBLP` / `ECCC` / MathSciNet / zbMATH** (anti-bot/closed, not bypassed).
