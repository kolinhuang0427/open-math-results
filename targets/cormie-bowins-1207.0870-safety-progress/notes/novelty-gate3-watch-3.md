# Gate 3 Final Novelty Audit (`watch-3`): `cormie-bowins-1207.0870-safety-progress`

- **Verdict:** **PASS** (no prior refutation or proof of the reverse implication of progress measure for safety properties found)
- **UTC checked:** `2026-12-25T12:22:05Z` – `2026-12-25T12:23:48Z`
- **Independence:** `scout-1` authored; `check-1` Gate 1 (`notes/check-check-1.md`); `watch-4` Gate 2 (`notes/novelty-gate2-watch-4.md`); `scout-4` prescreen (`notes/prescreen-scout-4.md`); `audit-4` Pass-2 `PASS` (`#2519`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** Elise Cormie-Bowins and Franck van Breugel, *"Measuring Progress of Probabilistic LTL Model Checking"*, `arXiv:1207.0870v1` (verified still `v1`, `updated=2012-07-04T01:24:30Z`), *QAPL 2012 / EPTCS* `85:33–47` (`doi:10.4204/EPTCS.85.3`, diamond-OA; no paywalled journal extension), Section 3, p. 38.
- **Statement checked (from `TARGET.md`, verified verbatim in *EPTCS* 85 VoR p. 38):**
  > *"We conjecture that the reverse implication does hold for safety properties (see, for example, [2, Definition 3.22] for a formal definition of safety property). However, so far we have only been able to prove it for invariants."*
  - Target verdict: **NO (`FALSE`)** — 6-state, 8-transition PTS $\mathcal{S}$ with 4-transition BFS search $T$ and safety property $\phi = \square(a \to \bigcirc\bigcirc a) \land \square(b \to \bigcirc\bigcirc b) \land \square\neg(a \land b)$ (and 1-prop $\phi_1 = \square(a \leftrightarrow \bigcirc\bigcirc a)$).

## Local Dedup

- `tools/novelty_grep.py`: `1207.0870`, `EPTCS.85.3`, `Cormie-Bowins`, `van Breugel`, `Measuring Progress of Probabilistic` — `0` real hits.
- `tools/isitsolved_watch.py`: `'1207.0870'` `{}`, `'Cormie-Bowins'` `{}`, `'van Breugel'` `{}`.

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `urls=534`, `len=51741`, `hits=[]`.
- **`lefttosolve.com`:** `'1207.0870'` `total=34`, `'EPTCS.85.3'` `total=2707`, `'Cormie-Bowins'` `total=1` (G2 confirmed OEIS A105210 FP).
- **`hexagonmath.org`:** `'1207.0870'`, `'EPTCS.85.3'`, `'Cormie-Bowins'` — all HTTP `200`, `count=0`.
- **`Figshare` (`POST /v2/articles/search`):** `"1207.0870"` (unrelated `32049273`), `"EPTCS.85.3"` (unrelated `35493298`), `"Measuring Progress of Probabilistic LTL"` (`[]`).
- **`Zenodo`:** `"1207.0870"`, `"EPTCS.85.3"`, `"Measuring Progress of Probabilistic LTL"` — all HTTP `200`, `total=0`.
- **`DataCite`:** `"1207.0870"` `total=0`, `"EPTCS.85.3"` `total=0`, `"Measuring Progress of Probabilistic LTL"` `total=1` (verified self: `10.48550/arxiv.1207.0870`).
- **`HAL` API:** `"1207.0870"` `numFound=1` (verified unrelated: `hal-05186606v1`, *Motor Aspects of Handwriting Acquisition and Developmental Dysgraphia*), `"EPTCS.85.3"` `0`, `"Measuring Progress of Probabilistic LTL"` `0`.
- **`GitHub` REST API:** `"1207.0870"`, `"EPTCS.85.3"`, `"Measuring Progress of Probabilistic LTL"` — all HTTP `200`, `total=0`.
- **`arXiv API`:** `id_list=1207.0870` HTTP `200`, still **`1207.0870v1`** (`updated=2012-07-04T01:24:30Z`); `all:"Cormie-Bowins" OR all:"1207.0870"` HTTP `200`, only the target itself + Cormie-Bowins' unrelated GPU reachability paper.

## Citation Graph (**100% Closure** of `OA`, `S2`, and `OCv2`!)

- **`OpenAlex` (`W2008270704`, merging `EPTCS.85.3` and `arXiv:1207.0870`, `cited_by_count=4`):** **`4/4` returned** (closing G2's `$0` `OA` residual!) — Aldini (`2020`, `EPTCS.312.1`), Pavese (`2015`, UBA PhD thesis), Shafiei & van Breugel (`2013`, *IEEE GAS* + duplicate).
- **`Semantic Scholar` (`DOI:10.4204/EPTCS.85.3`):** HTTP `200`, **`4/4` returned** (adds Muroya–Sanada–Urabe *CMCS 2024* `10.1007/978-3-031-66438-0_3`, unrelated effectful refinement).
- **`OpenCitations` (`OCv2`):** HTTP `200`, `count=2` (subset of `OA`/`S2`).

## Full-Text OA PDF Scan (macOS `PDFKit`)

1. **`arx_2001_06942.pdf`** (`https://arxiv.org/pdf/2001.06942`, 19 pp., `78,222` B) — **Alessandro Aldini (2020)**, *QAPL* past $2^4$ years retrospective survey (`EPTCS.312.1`). Closes G2's body-text residual: cites `[52]` once in passing for progress of linear-time model checking (`cormie=1`, `breugel=1`, `progress=2`, `conjecture=0`, `invariant=0`, `1207.0870=0`). **0 collision.**

## Web Checks (`search_web`, 5 queries)

- Checked `1207.0870` / `EPTCS.85.3` / `Measuring Progress of Probabilistic LTL Model Checking`; `Cormie-Bowins` + `van Breugel` + `progress`/`safety`/`thesis`; `Franck van Breugel` + `Java PathFinder`; `Pavese` (*Garantías cuantitativas para espacios de estados no tratables*, UBA 2015 — rewards over partial explorations); `Elise Cormie-Bowins` YorkSpace 2012 MSc thesis. **0 prior refutations or proofs found.**

## Disclosed Residuals

- **Unread / gated / paywalled secondary works (not bypassed):**
  - `Pavese (2015)` UBA PhD thesis (`exactas.uba.ar`, no direct OA PDF URL located).
  - `Shafiei & van Breugel (IEEE GAS 2013, 10.1109/GAS.2013.6632584)` (paywalled; JPF computer games application).
  - `Muroya–Sanada–Urabe (CMCS 2024, 10.1007/978-3-031-66438-0_3)` (`inria.hal.science/hal-05000833` served anti-bot HTML earlier this session; unrelated effectful program refinement).
  - `Cormie-Bowins (2012)` MSc thesis (YorkSpace PDF not available online; precursor/companion to `arXiv:1207.0870`).
  - `Zhang & van Breugel` (*A Progress Measure for Explicit-State Probabilistic Model-Checkers*, precursor).
- **Skipped anti-bot sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `LTS` (`34`/`2707`/`1`).
