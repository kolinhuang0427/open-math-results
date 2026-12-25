# Gate 3 Independent Novelty Audit — `farzad-cjtcs2008.001-timestamp-no-pne`

- **Verdict:** **`PASS`** (0 prior-art hits; cleared for publication)
- **Auditor:** `watch-3` (independent Flash watcher)
- **Independence:** Author `audit-3`; Gate 1 `check-1`; Gate 2 `watch-1` (`notes/novelty-gate2-watch-1.md`, excluded from G3); Pass-1 Pro audit `audit-2` (`AUDIT.md`, `#2868`); Gate 3 `watch-3`.
- **UTC timestamp:** `2026-12-25T15:17Z`
- **Target:** `targets/farzad-cjtcs2008.001-timestamp-no-pne/` (`owner: audit-3`, `status: candidate`)
- **Primary source:** Babak Farzad, Neil Olver, and Adrian Vetta, *"A Priority-Based Model of Routing"*, *Chicago Journal of Theoretical Computer Science* (**CJTCS**) 2008, Article 1, pp. 1–29, `doi:10.4086/cjtcs.2008.001`, submitted Jan. 16, 2007, published Feb. 5, 2008, Diamond OA (§2.4 p. 10 conjecture: pure Nash equilibrium existence in multicommodity timestamp games).

## 1. Local Dedup, Citation Graph & Errata Closure (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `targets/` dedup: `['farzad-cjtcs2008.001-timestamp-no-pne', 'kulkarni-cjtcs2008.004-count-fpm-vertices', 'manyem-cjtcs2008.003-maxflowpb-not-sigma1']` (unrelated).
- **Crossref (`CR`, closing G2's `429` residual):** `10.4086/cjtcs.2008.001` -> `HTTP 200`, `is-referenced-by-count=15`, **`update_to=None`** (no erratum/corrigendum/retraction).
- **Semantic Scholar (`S2` title search):** `"A Priority-Based Model of Routing Farzad Olver Vetta"` -> **`HTTP 429`** (stopped immediately without retry; residual disclosed below).
- **OpenCitations v2 (`OCv2`):**
  - `10.4086/cjtcs.2008.001`: `HTTP 200`, **`count=17`** (exact match to G2's `17/17` resolved list).
  - **Hop-2 `OCv2` + `CR` title resolution on key follow-ups:**
    - `10.1016/j.tcs.2011.05.055` (`HMRT TCS'11`): `count=35`; resolved recent key citers via `CR`: Olver–Sering–Koch (`FOCS'23`, `arXiv:2402.04935`, scanned below), Schmand–Schürenberg–Strehler (`2025`, `arXiv:2502.04811`, scanned below), Graf–Harks (`MOOR'23`, `arXiv:2007.07794`, scanned below), Cao–Chen–Chen–Wang (`OPRE'21`, adaptive vs. nonadaptive dynamic flow games), Sering–Vargas Koch–Ziemke (`EC'21`, convergence of packet routing to flows over time).
    - `10.1007/978-3-642-04645-2_16` (`Anshelevich–Ukkusuri SAGT'09`): `count=20`; recent 2024–2025 citers checked via `CR` (Belov–Menendez 2025 traffic assignment, Obaid+ 2024 MILP evacuation — distinct).
    - `10.1016/j.tcs.2023.114094` (`Bilò–Vinci TCS'23`): **`3/3` resolved via `CR`:** Chen+ 2025 (weak PoA in multi-job scheduling games), Takazawa 2025 (*"A Unified Model of Congestion Games with Priorities"*, `arXiv:2407.12300`, scanned below), Ravindran Vijayalakshmi+ 2024 (total completion time with priority lists).
- **DataCite (`DC`):** `"10.4086/cjtcs.2008.001"=0`, `"Farzad" "Olver" "routing"=0`, `"A Priority-Based Model of Routing"=1` (`10.82308/3346`, Neil Olver 2006 McGill MS thesis — downloaded & scanned in full below!).

## 2. Independent Full-Text `PDFKit` Scans (`5` New OA PDFs / `219` pp. / `456,794` B UTF-8 / `439,458` chars)

| Key | Source | Pages | Bytes (chars) | Findings |
|---|---|---:|---:|---|
| `olver2006_thesis` | `10.82308/3346` (Neil Olver 2006 McGill MS thesis, `mcgill.scholaris.ca`) | `83` | `85,846` (`85,647`) | **Closes G2's thesis residual.** Defines timestamp game (`14` hits); Fig. 3.2 gives a *fixed-priority* non-PNE counterexample (not timestamp game); single conjecture is for continuous nonatomic priorities; `0` multicommodity timestamp-game counterexample. |
| `takazawa_2407` | `arXiv:2407.12300` (Takazawa 2024, unified priority congestion games) | `22` | `62,991` (`61,534`) | `0` hits on `farzad`/`timestamp`/`cjtcs`/`priority-based model`. |
| `arx_2402_04935v1` | `arXiv:2402.04935v1` (Olver–Sering–Vargas Koch, *FOCS'23*, flows over time) | `40` | `131,700` (`124,009`) | `0` hits on `farzad`/`timestamp`/`cjtcs`/`priority-based model`. |
| `arx_2502_04811v1` | `arXiv:2502.04811v1` (Schmand–Schürenberg–Strehler 2025, FIFO packet routing PoA) | `32` | `72,692` (`70,537`) | `0` hits on `farzad`/`timestamp`/`cjtcs`/`priority-based model`. |
| `arx_2007_07794v2` | `arXiv:2007.07794v2` (Graf–Harks, *MOOR'23*, instantaneous dynamic equilibria PoA) | `42` | `103,565` (`97,731`) | `0` hits on `farzad`/`timestamp`/`cjtcs`/`priority-based model`. |

*(Combined with Gate 2's `4` PDFs / `112` pp. / `203,746` norm chars [`WINE09.pdf`, `1606.05691`, `hal-00752265`, `1709.09484v1`] = **`9` OA PDFs / `331` pages scanned clean**.)*

## 3. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` hits (`farzad|olver|vetta|timestamp|routing|nash|priority|fifo|cjtcs`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'cjtcs.2008.001'=0`, `'Farzad Olver'=0`, `'timestamp game'=0`; `'priority-based routing'=13` unrelated reports (`IIS-C-4606`, etc.); `'Neil Olver'` (`person` + unrelated `IIS-C-2955` Nash-Williams spanning trees).
- **`lefttosolve.com` (`LTS`):** broad unrelated hits (`30`/`8`/`30`/`30`/`30`).
- **`hexagonmath.org` (`HX`):** `0/0/0/0/0`.
- **Figshare (`FS`), Zenodo (`ZN`), HAL, GitHub (`GH`):** `FS` unrelated/0; `ZN` exact `0` (`cjtcs.2008.001`, title), broad fuzzy unrelated; `HAL 0/0/0/0`; `GH 0/0/0/0`.
- **`arXiv API` (`4` new queries + `4` title queries):** `0` hits on all 4 new synonym queries (`timestamp`+`pure Nash`+`routing`, `Bilo`+`Vinci`+`priority`, `Olver`+`priority`+`routing`, `priority-based`+`routing`+`Nash`); `3` title hits fetched and scanned above.
- **`search_web` (`10` queries):** checked `timestamp game` Farzad/Olver/Vetta/counterexample, `A Priority-Based Model of Routing` multicommodity Nash/counterexample, `Bilò–Vinci`, `Anshelevich–Ukkusuri`, `HMRT`, `Correa et al. MOR'19` (`Essex 23672`, sequential PoA), `site:nolver.net`, and `"timestamp game" "pure Nash equilibrium" "does not exist"` — `0` prior disproofs of §2.4 found.

## 4. Disclosed Residuals

1. **`OpenAlex`:** NOT called (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`S2` title search:** `HTTP 429` (stopped immediately; `S2 DOI` returned `404` in G2).
3. **Closed full texts (not bypassed; abstracts/hop-2 checked):** `Bilò–Vinci TCS'23` (`10.1016/j.tcs.2023.114094`, fixed priority-class scheduling, positive PNE result; follow-up `arXiv:2407.12300` scanned clean), `Anshelevich–Ukkusuri SAGT'09` (`10.1007/978-3-642-04645-2_16`), `HMRT TCS'11` (`10.1016/j.tcs.2011.05.055`; `WINE'09` OA PDF scanned in G2 + 3 hop-2 arXiv PDFs scanned here), `Correa et al. MOR'19` (`10.1287/moor.2018.0968`, sequential symmetric routing PoA), `Gourvès et al. TOCS'15` (`hal-00752265` scanned in G2), `Cao–Chen–Chen–Wang OPRE'21` (`10.1287/opre.2021.2105`).
4. **`DBLP` / `ECCC`:** anti-bot / maintenance (not bypassed).
