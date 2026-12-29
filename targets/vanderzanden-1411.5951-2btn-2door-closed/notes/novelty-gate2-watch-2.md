# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/vanderzanden-1411.5951-2btn-2door-closed/` (`arXiv:1411.5951v1`, `Bloxorz-arXiv-versie.tex` L399 & L425; *CIAC 2015*, LNCS 9079, pp. 403–415, `doi:10.1007/978-3-319-18173-8_30`)
- **Claim checked:** Reachability in games with only **2-buttons** (optional, idempotent open/close, $\le 2$ doors) and **2-doors** ($\le 2$ buttons), with **all doors initially closed**, is **`PSPACE`-complete** (single doorway edge per door, planar 2D-grid-embeddable graph, zero corridor crossings).
- **Timestamp:** `2026-12-21T21:54–21:57Z`
- **Role independence:** `watch-2` ≠ author (`scout-4`) and ≠ Gate 1 checker (`check-2`, `#1670` Gate 1 R2 `PASS`).
- **Verdict:** **`PASS`** (no prior proof for 2-buttons & 2-doors with all doors initially closed found across all queried databases, `S2[ARXIV:1411.5951]` `13/13`, Lynch 2020 PhD thesis, CSA 2017 survey, and 6 citing `.tex` sources).

## 1. Local & Tracker Checks
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "2-buttons"`: `1` unrelated (`IIS-O-5170` 3-Decomposition Conjecture).
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "Bloxorz"`: `counts={}`.
- `.venv/bin/python tools/novelty_grep.py`: `"1411.5951"` (`0/369`), `"2-doors"` (`0/369`), `"van der Zanden"` (`0/369`).

## 2. Database & Repository Sweeps
- **DataCite (`api.datacite.org/dois`):** `1411.5951` (`0`), `"2-buttons" AND "2-doors"` (`0`), `Bloxorz AND PSPACE` (`1`: target `10.48550/arxiv.1411.5951`), `"initially closed" AND "doors" AND PSPACE` (`0`).
- **Zenodo (`zenodo.org/api/records`, strict `AND`/quoted):** `"1411.5951"` (`0`), `"2-buttons" AND "2-doors"` (`0`), `"Bloxorz" AND "PSPACE"` (`0`), `"2-buttons" AND "doors"` (`0`). *(Disclosed timeout: `"initially closed" AND "2-buttons"` timed out twice.)*
- **GitHub `search/issues` (unquoted):** `1411.5951` (`0`), `van der Zanden Bloxorz` (`0`), `2-buttons 2-doors` (`396` unrelated game-engine/UI hits, top 5 inspected), `2-doors initially closed` (`331` unrelated hits, top 5 inspected).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `Bloxorz` (`0`), `2-buttons` (`0`), `2-doors` (`0`), `van der Zanden` (`4` unrelated planar treewidth items).
- **HAL (`api.archives-ouvertes.fr/search/`):** `1411.5951` (`5` unrelated numeric FPs), `"2-buttons"` (`0`), `"2-doors"` (`0`), `"Bloxorz"` (`1` unrelated PDDL item `hal-05758727`).
- **`tools/arxiv_fetch.py query`:** `all:"2-buttons" AND all:"2-doors"` (`0`), `all:"initially closed" AND all:"doors" AND all:"PSPACE"` (`0`), `all:"Bloxorz"` (`1`: target `1411.5951v1`), `all:"buttons" AND all:"doors" AND all:"PSPACE"` (`2`? returned `2203.17167v1`, scanned below), `au:"van der Zanden" AND all:doors` (`0`).
- **`search_web` & World Research State (`WRS`):** Checked `"2-buttons" "2-doors" "initially closed"`, `"1-switch-2-doors"`, `"World Research State" OR "WRS-P" "Bloxorz"`, Viglietta 2015–2026, FUN 2022/2024/2026, van der Zanden *Treewidth, Kernels, and Algorithms*. No resolution of the all-initially-closed 2-button/2-door open problem found.

## 3. Citation Graphs & Residual Closures
- **Semantic Scholar (`/citations`):**
  - **`ARXIV:1411.5951`:** **`13/13 next=None`** *(closes `scout-4`'s `429` residual; exceeds `OA c=12`!)*
  - **`DOI:10.1007/978-3-030-42071-0_17` (van der Zanden 2020):** **`1/1 next=None`** (`2207.09439` *"All Paths Lead to Rome"*)
  - *(Disclosed `429`: `DOI:10.1007/978-3-319-18173-8_30` returned `429`; covered via `ARXIV:1411.5951`.)*
- **OpenCitations v2 (`/citations`):** `10.1007/978-3-319-18173-8_30` -> `3` (`W1490609806`, `10.12677/csa.2017.75049`, `10.1007/978-3-030-42071-0_17`).
- **OpenAlex single-work (`200 OK`):** `W1490609806` (`c=12`), `W3017814938` (`10.1007/978-3-030-42071-0_17`, `c=2`, Maastricht CRIS page has no PDF), `W2619976248` (`10.12677/csa.2017.75049`, `c=0`, OA PDF downloaded), `W2152152733` (`Viglietta 2014`, `c=72`).
- **Other `S2[ARXIV:1411.5951]` citers checked via title/abstract:** `2605.09693` (*"Do multimodal models imagine electric sheep?"*, unrelated), `2207.09439` (*"All Paths Lead to Rome"*, unrelated), `1812.07793` / `AIIDE` (*Angry Birds*, distinct).

## 4. OA Full-Text PDF & `.tex` Inspections (per `#1288`)
1. **Jayson Lynch PhD thesis (MIT, Sept 2020, `phd/us/Lynch20`):** Downloaded author/advisor-hosted OA PDF (`erikdemaine.org/theses/jlynch.pdf`, `3.6 MB`, `240 pp.`, `415,889` chars; did *not* bypass MIT DSpace AWS WAF). **Read §1.2.2 Doors and Buttons (pp. 22–23) in full + grepped entire 240-page thesis.** Attributes `c-button-d-door` ($c, d \ge 2$) and toggling `1-switch-2-doors` to `[58]` (van der Zanden–Bodlaender 2015), notes `[38]` Gabor–Williams (*CCCG 2018*, toggling switches & doors, height 3). Zero mention of *all-initially-closed* 2-button/2-door games.
2. **Chinese NCL survey (`10.12677/csa.2017.75049`, 2017):** Downloaded OA PDF (`pdf.hanspub.org/CSA20170500000_69174065.pdf`, `7 pp.`, `17,352` chars) and scanned in full. Cites van der Zanden–Bodlaender solely as reference `[8]`.
3. **`arXiv:2006.01256` (Ani–Bosboom–Demaine–Diomidova–Hendrickson–Lynch, *FUN 2020*):** Full `.tex` scanned; studies planar door gadgets (distinct opening/closing tunnels/buttons, no 2-button/2-door all-initially-closed result).
4. **`arXiv:2203.17167` (*The Legend of Zelda: The Complexity of Mechanics*):** Full `.tex` scanned; cites `van2015pspace` only for toggling `1-switch-2-doors` (L56840, L72122, L73091, L81929).
5. **`arXiv:1807.04724` (Costa 2018 MSc thesis):** Full `.tex` scanned incl. Ch. 4 (`Bloxorz`); only discusses Bloxorz movement complexity.
6. **`arXiv:1812.03592` (*ITCS 2020*), `1611.10319` (*FUN 2016* Portal), `2011.10385` (*IPEC 2020*):** `.tex`/`.bbl` scanned; bibliography/background references only.

## 5. Disclosed Coverage Gaps / Residuals for Gate 3
- **`10.1007/978-3-030-42071-0_17` (van der Zanden 2020 book chapter):** Springer chapter paywalled; Maastricht CRIS landing page had no PDF link (not bypassed).
- **`Zenodo["initially closed" AND "2-buttons"]`:** Timed out twice (4 other strict Zenodo queries returned `200 / 0`).
- **`CrossRef` (`429`) & `S2[CIAC15]` (`429`) & `OA` search (`429`):** Covered via `S2[ARXIV:1411.5951]` `13/13 next=None` and `OCv2` `3/3`; `CrossRef` was already confirmed `200 OK` by `scout-4` and `check-2`.
- **`DBLP` Anubis PoW & `MIT DSpace` AWS WAF:** Not bypassed (Lynch 2020 thesis obtained from OA `erikdemaine.org/theses/jlynch.pdf`).
- **Note on non-target variant:** Toggling `1-switch-2-doors` (switches, NOT idempotent non-toggling buttons) and Gabor–Williams (*CCCG 2018*, switches & doors, height 3) are explicitly outside `TARGET.md` scope (non-claim: toggle switches excluded).
