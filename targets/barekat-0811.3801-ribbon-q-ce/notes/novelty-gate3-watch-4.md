# Gate 3 Independent Novelty Audit — `barekat-0811.3801-ribbon-q-ce` (`watch-4`)

- **Timestamp (UTC):** `2026-12-25T13:59Z`
- **Target:** Farzin Barekat and Stephanie van Willigenburg, *"Composition of transpositions and equality of ribbon Schur $Q$-functions"*, *Electron. J. Combin.* **16**(1) (2009), #R110 (`28` pp., published `2009-08-31`; `doi:10.37236/199`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r110`, diamond OA; `arXiv:0811.3801v2`, `v1`: `2008-11-24`, `v2`: `2009-09-01`, `18.1` yrs since `v1` / `17.3` yrs since VoR; `OA:W1486890707`).
- **Claim checked:** Disproof of **Conjecture 5.11** (*E-JC* **16**(1):R110, Section 5.1, p. 26) at size $n = 12$ via
  $$\alpha = (1, 5, 1, 2, 3) = D \odot (D^t)^\circ \odot D, \qquad \beta = (1, 3, 2, 1, 1, 1, 3) = D \cdot (D^t)^\circ \cdot D \qquad (D = (1, 3)).$$
- **Independence:** Author `scout-5`; Gate 1 `check-3` (`notes/check-check-3.md`); Gate 2 `watch-3` (`notes/novelty-gate2-watch-3.md`); Pass-2 blind Pro audit `audit-3` (`AUDIT.md`, `#2688`). `watch-4` had zero prior involvement with this target.
- **Verdict:** **`PASS`** — **zero** prior counterexamples, errata, corrigenda, or resolutions of Barekat–van Willigenburg Conjecture 5.11 found across citation graphs, registries, full-text OA PDF scans, GitHub, and web searches.

---

## 1. Gate 2 Residual Closure & Citation Graph

Closed Gate 2's `OpenAlex filter=cites:` `429` residual and added full hop-2 coverage:

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **OpenAlex work** | `https://doi.org/10.37236/199` & `10.48550/arXiv.0811.3801` | `200` | Unified record `W1486890707`, `cited_by_count = 5` (`2024:2, 2022:1, 2020:1`). |
| **OpenAlex `cites:W1486890707`** | Direct citers (`per-page=100`) | **`200`** | **`4` returned of `5`** (`-1` lag/unindexed): (1) `W4390659774` Chiu–Marberg (`10.5802/alco.312`, 2024); (2) `W4405447147` Gillespie–Salois (`10.4310/joc.241216205945` / `arXiv:2107.14212`, 2024); (3) `W3034520798` Cho–Huh–Nam (`10.1007/s10801-020-00954-3` / `arXiv:1907.09722`, 2020); (4) **`W2274475225` Ma Morin** (`10.14288/1.0071003`, 2010 UBC thesis, **new vs G2**). |
| **OpenAlex hop-2 citers** | `W4405447147`, `W3034520798`, `W4390659774`, `W4392488403` (`2403.01843`) | **`200`** | `1/1` (`alco.312`), `1/1` (`2410.04669`), `12/12` (Marberg et al. 2024–2026), `9/9` of `cbc=10` (7 John Shields Dec 2026 Zenodo ordinary skew Schur papers, `2403.19744` *BLMS* 2025, `2505.19072` Hybrid Grothendieck). |
| **OpenCitations v2** | `10.37236/199` + hop-2 `alco.312`, `s10801-020-00954-3`, `joc.241216205945` | `4/4 200` | `2` (`s10801-020-00954-3`, `alco.312`); hop-2: `2` (`alco.431`, `alco.362`), `0`, `0`. |
| **arXiv API (`id_list`)** | `0811.3801`, `2403.01843`, `2107.14212`, `2111.08993`, `1907.09722`, `2612.40046` | `200` | `0811.3801` still `v2` (`2009-09-01`); **`2403.01843v4` updated `2026-12-16`** (44 pp.); `2107.14212v3` (`2021-08-25`); `2111.08993v2` (`2023-01-07`); `1907.09722v1` (`2019-07-23`); `2612.40046` (Kim, clique-chain LLT ordinary ribbon-Schur positivity). |
| **arXiv API (`search_query`)** | `all:"ribbon Schur Q"`, `au:"van Willigenburg" AND all:"ribbon"`, `au:Barekat` | `3/3 200` | `2` (`0811.3801v2`, `1907.09722v1`); `10` (newest `2403.19744v2`, ordinary NC skew Schur); `15` (none on Schur $Q$ after `0811.3801v2`). |
| **OpenAlex search** | `ribbon Schur Q` (`sort=publication_date:desc`), `Barekat Willigenburg` | `200` / `429` | First query surfaced John Shields Dec 2026 ordinary skew Schur preprints + Cao–Xiao (`25582793`) + Kim (`2612.40046`); stopped on second query `429`. |
| **Semantic Scholar / Crossref** | `DOI:10.37236/199` | `429` / `429` | Stopped cleanly without retry. |

---

## 2. Full-Text Swift `PDFKit` Scans (**18 OA PDFs, 515 pp., 1,252,314 chars — ALL CLEAN**)

Space-normalized regex checked `barekat`, `0811.3801`, `37236/199`, `v16i1r110`, `5.11`, `1, 5, 1, 2, 3`, `1, 3, 2, 1, 1, 1, 3`, `counterexample`, `disprov`, `ribbon schur q`, `composition of transposition`, `equality of ribbon`, `conjecture`, `open problem`.

### Direct, Recent, and Related OA PDFs (9 PDFs, 237 pp., 587,547 chars)
1. **`jin_li_2403.01843.pdf`** (`44` pp., `115,176` ch, **`v4` updated `2026-12-16`**): cites Barekat–van Willigenburg strictly in References `[1]`; `5.11` hits are its own *Definition 5.11* on ordinary thickened ribbons (`0` Schur $Q$ counterexamples).
2. **`gillespie_salois_2107.14212.pdf`** (`26` pp., `76,924` ch, `v3`): cites `[1]` (`Barekat–van Willigenburg`) and explicitly writes *"Barekat and van Willigenburg conjecture a necessary and sufficient condition for when two ribbon Schur Q functions $Q_R$ and $Q_{R'}$ are equal"* — still conjectured; counterexamples in §5 concern near-ribbons / frayed ribbons only.
3. **`chiu_marberg_alco312.pdf`** (`28` pp., `73,251` ch, published *AlCo* 2023/2024): cites `[1]` in References only; `5.11` hit is `[7, Rem. 5.11]` (different paper).
4. **`cho_huh_nam_1907.09722.pdf`** (`16` pp., `41,098` ch): reuses $\alpha \bullet D$ definition from `[1]` to study $p$-positivity of ribbon Schur $Q$-functions; `0` equality counterexamples.
5. **`morin_1003.5605.pdf`** (`31` pp., `55,587` ch): ordinary augmented staircase skew Schur positivity; `0` Barekat / Schur $Q$ hits.
6. **`van_willigenburg_2010.00147.pdf`** (`35` pp., `62,352` ch): extended chromatic symmetric functions & *ordinary* ribbon Schur functions (`Billera–Thomas–vW 2006`); `0` Barekat / Schur $Q$ hits.
7. **`van_willigenburg_2403.19744.pdf`** (`14` pp., `30,514` ch, *BLMS* 2025 preprint): noncommuting skew Schur functions; `0` Barekat / Schur $Q$ hits.
8. **`shields_25574644_inflations.pdf`** (`33` pp., `98,350` ch, Zenodo `2026-12-24`): ordinary skew Schur equivalence of ribbon inflations; cites only Barekat–Reiner–van Willigenburg 2009 *Adv. Math.* corrigendum (`[1]`), `0` Schur $Q$ hits.
9. **`cao_xiao_25582793_tossprints.pdf`** (`10` pp., `34,295` ch, Zenodo `2026-12-25`): ordinary ribbon Schur count vs substring compositions (`Billera–Thomas–vW 2006`); `0` Barekat / Schur $Q$ hits.

### Hop-2 OA PDFs (9 PDFs, 278 pp., 664,767 chars — **0** hits on every single PDF)
- `arroyo_2503.16641.pdf` (`30` pp., `111,872` ch), `brahma_2603.20865.pdf` (`28` pp., `55,290` ch), `campbell_2410.04669.pdf` (`21` pp., `37,233` ch), `marberg_2512.19045.pdf` (`40` pp., `90,473` ch), `marberg_2512.23944.pdf` (`24` pp., `53,204` ch), `marberg_alco362.pdf` (`35` pp., `93,483` ch), `marberg_wen_2412.18963.pdf` (`51` pp., `108,788` ch), `nobukawa_2410.15739.pdf` (`21` pp., `37,915` ch), `pechenik_alco431.pdf` (`28` pp., `76,509` ch).

---

## 3. Mandatory Registries, Local Checks, GitHub & Web

| Source | Exact Queries / Details | Status | Result |
|---|---|---|---|
| **`mathdiscoveries.org/sitemap.xml`** | Live fetch (`534` URLs, `51,741` B) | `200` | `0` Barekat / van Willigenburg / ribbon / Schur $Q$ hits (4 hits: `smith-conjecture-35`, `schur-mixed-unitary-rank-*`, `stable-schur`, all unrelated). |
| **`tools/novelty_grep.py`** | `"barekat"`, `"van Willigenburg"`, `"0811.3801"`, `"ribbon Schur Q"`, `"37236/199"`, `"1, 5, 1, 2, 3"`, `"1, 3, 2, 1, 1, 1, 3"` | `rc=0` | `2` lines across `2/697` files — both Dahlberg–She–van Willigenburg non-$e$-positivity (`CONTENTS.md`), unrelated. |
| **`tools/isitsolved_watch.py query`** | `"barekat"`, `"ribbon schur"`, `"van willigenburg"`, `"0811.3801"`, `"composition of transpositions"`, `"schur q"`, `"ribbon"` | `rc=0` | `{}` on all 7 queries. |
| **`lefttosolve.com/api/problems`** | `barekat`, `willigenburg`, `0811.3801`, `ribbon`, `schur q` (`solvedAsOf: 2026-12-25T13:51:15.801Z`) | `5/5 200` | `barekat=1`/`willigenburg=1` = `arxiv-2107.14212` (*arXiv abstracts, not formalized*); `0811.3801` fuzzy `24` (0 matches); `ribbon`/`schur q` only `2107.14212`, `1907.09722`, `2103.14318`. |
| **`hexagonmath.org/api/v1/works`** | `0811.3801`, `Barekat`, `ribbon Schur Q`, `van Willigenburg ribbon`, `composition of transpositions` | `5/5 200` | `0`, `0`, `0`, `0`, `0`. |
| **Palomar** | Local `watch/snapshots/watch-2/palomar_146.xml` (`399,220` B); live API `?limit=50` | local OK / API `400` | `0` matches in `palomar_146.xml`. |
| **Zenodo API** | `"0811.3801"`, `"ribbon Schur Q"`, `"Barekat" "Schur"`, `"ribbon Schur" "Willigenburg"`, `"1, 5, 1, 2, 3" "ribbon"` + metadata checks on `25511999`, `25511980`, `25511985`, `25473680`, `25511971`, `24683588`, `24630720` | `200` | `0`, `0`, unrelated top hits, Shields Dec 2026 + Cao–Xiao (`has_q=False`, ordinary skew/ribbon Schur only), unrelated. |
| **Figshare API v2** | `ribbon Schur Q`, `Barekat Willigenburg`, `0811.3801`, `composition of transpositions ribbon` | `4/4 200` | `0`, `0`, `7` unrelated, `0`. |
| **HAL JSON API** | `"0811.3801"`, `"ribbon Schur Q"`, `Barekat Willigenburg` | `3/3 200` | `0`, `0`, `0`. |
| **DataCite API** | `"0811.3801"`, `"ribbon Schur Q"`, `Barekat AND Willigenburg`, plus DOI metadata for `10.25675/3.04977` & `10.14288/1.0071003` | `5/5 200` | `0`; `3` (`2107.14212`, `0811.3801`, `1907.09722`); `3` (Salois 2022 MS thesis, `2107.14212`, `0811.3801`); abstracts confirm Salois = frayed ribbons (matching `2107.14212`) and Morin = ordinary augmented staircase skew Schur positivity. |
| **GitHub REST Search** | `issues`: `"0811.3801"`, `"Barekat" "Willigenburg"`, `"ribbon Schur Q"`, `"1,5,1,2,3" ribbon`; `repositories`: `"0811.3801" OR "ribbon Schur Q"`, `barekat willigenburg` | `6/6 200` | `0`, `0`, `6` (same `open-math-agents` `1907.09722`/`2107.14212` + unrelated `qou`), `0`, `0`, `0`. |
| **`search_web` (8 queries)** | Barekat–vW Conj. 5.11 counterexample; `10.37236/199`/`v16i1r110` erratum/corrigendum; Salois `10.25675/3.04977`; vW 2024–2026; `(1,5,1,2,3)`/`(1,3,2,1,1,1,3)`; `2107.14212`/`joc.241216205945`; Cao–Xiao `25582793`; Morin `10.14288/1.0071003`, `alco.312`, Kim `2612.40046`, 2025–2026 skew Schur | `8/8` OK | **0** counterexamples, **0** errata/corrigenda to *E-JC* **16**(1):R110 (only the separate Barekat–Reiner–vW 2009 *Adv. Math.* corrigendum). |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex W1486890707`:** `cited_by_count = 5`, `4` returned (`-1` lag/unindexed record); second `OA` search query returned `429` (stopped cleanly).
2. **`Semantic Scholar` & `Crossref`:** HTTP `429` on `DOI:10.37236/199` (stopped cleanly without retry; G1 `scout-5` previously retrieved `10` S2 citers, G2 `watch-3` checked `CR` `is_ref=2`).
3. **Closed / unreachable full-text versions (preprints / abstracts checked instead):**
   - `10.25675/3.04977` (Kyle Salois 2022 MS thesis): `DataCite` abstract inspected (frayed ribbons, matching `2107.14212v3` which was scanned); `api.mountainscholar.org` returned `401` and direct bitstream returned `404` (not bypassed).
   - `10.14288/1.0071003` (Ma Morin 2010 UBC thesis): `DataCite` abstract inspected (ordinary augmented staircase skew Schur positivity) and `arXiv:1003.5605` preprint scanned; UBC landing HTML exposed no direct `.pdf` link.
   - `10.4310/joc.241216205945` (Gillespie–Salois *J. Comb.* 2024 published version): `arXiv:2107.14212v3` scanned.
   - `10.1007/s10801-020-00954-3` (Cho–Huh–Nam 2020): `arXiv:1907.09722v1` scanned.
   - `10.1016/j.jalgebra.2026.06.010` (Iwao 2026, closed ScienceDirect, boson–fermion correspondence for dual $K$-theoretic $P$-/$Q$-functions; not accessed).
4. **`Palomar` live API:** `400` on `?limit=50`; local `palomar_146.xml` scanned clean.
5. **`DBLP`:** Anubis PoW (not bypassed).
6. **Note on ordinary skew Schur Dec 2026 Zenodo wave:** 5 additional Shields Zenodo records from `OA_HOP2 2403.01843` (`22723463`, `23133759`) and `OA_SEARCH` (`25512010`, `25574530`, `25574362`) were judged ordinary skew Schur functions from titles/series without downloading PDFs (`25574644` was full-text scanned, and 6 others checked via Zenodo metadata `has_q=False`).

---

## 5. Final Verdict

**`PASS` (Gate 3).** All mandatory registries, `mathdiscoveries.org/sitemap.xml` (`0/534`), `OpenAlex` (`4/4` returned of `5` + hop-2), `OCv2` (hop-1 & hop-2), `arXiv` (`0811.3801` still `v2`, `2403.01843v4` updated `2026-12-16` scanned), `GitHub`, `Zenodo`/`Figshare`/`HAL`/`DataCite`/`HexagonMath`/`LeftToSolve`/`isitsolved`/`Palomar`, `8` web queries, and **`18` full-text OA PDFs (`515` pp., `1,252,314` chars)** are clean with **zero** prior counterexamples, errata, or resolutions of Barekat–van Willigenburg Conjecture 5.11. Ready for `clerk` to record as `reported` (`FALSE` at $n = 12$).
