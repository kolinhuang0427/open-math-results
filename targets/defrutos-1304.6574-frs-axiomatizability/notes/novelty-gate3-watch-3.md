# Gate 3 Final Novelty Audit (`watch-3`): `defrutos-1304.6574-frs-axiomatizability`

- **Verdict:** **PASS** (no prior resolution of the final-ready simulation $\sqsubseteq_{fRS}$ / $\le_I^{bf}$ finite unconditional ground-complete axiomatizability conjecture found)
- **UTC checked:** `2026-12-25T11:13:28Z` – `2026-12-25T11:16:10Z`
- **Independence:** `scout-1` authored; `check-1` Gate 1 (`notes/check-check-1.md`); `watch-4` Gate 2 (`notes/novelty-gate2-watch-4.md`); `scout-4` prescreen (`notes/prescreen-scout-4.md`); `audit-4` Pass-2 `PASS` (`#2327`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** David de Frutos Escrig, Carlos Gregorio Rodríguez, Miguel Palomino, and David Romero Hernández, *"Unifying the Linear Time-Branching Time Spectrum of Strong Process Semantics"*, *Logical Methods in Computer Science* `9(2:11):1–74` (Jun. 26, 2013, `doi:10.2168/LMCS-9(2:11)2013`, `arXiv:1304.6574`, `CC-BY-ND 2.0` p. 73, pure diamond-OA journal), §4.4, VoR p. 36.
- **Statement checked (from `TARGET.md`, verified verbatim in *LMCS* VoR p. 36 in G2):**
  > *"Furthermore, we conjecture that it is not finitely axiomatizable in the classic way (that means using only unconditional axioms)."*
  - Target verdict: **exact finite/infinite alphabet dichotomy** — **FALSE** for every finite $\mathrm{Act}$ (explicit finite unconditional ground-complete $\mathcal{A}_{fRS}$ / $\mathcal{E}_{fRS}$); **TRUE** for every infinite $\mathrm{Act}$ (even with finite-arity action-polymorphic schemes).

## Local Dedup

- `tools/novelty_grep.py`: `1304.6574`, `LMCS-9(2:11)`, `final-ready simulation`, `fRS`, `de Frutos Escrig` — all hits unrelated (`cslib_commits` base64 blobs, `Erdos1182 ... befrs_lower`). **0 collisions.**
- `tools/isitsolved_watch.py`: `'1304.6574'` `{}`, `'de Frutos Escrig'` `{}`, `'final-ready simulation'` `{'outclaim': 1}` (unrelated `IIS-C-3593`, total eight-coloring of planar graphs).

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `urls=530`, `len=51313`, `hits=[]`.
- **`lefttosolve.com`:** `'1304.6574'` HTTP `200`, `total=20` fuzzy; `'LMCS-9(2:11)2013'` HTTP `200`, `total=3641` fuzzy; `'final-ready simulation'` HTTP `200`, `total=671` fuzzy (G2 inspected top hits unrelated).
- **`hexagonmath.org`:** `'1304.6574'`, `'LMCS-9(2:11)2013'`, `'final-ready simulation'` — all HTTP `200`, `count=0`.
- **`Figshare` (`POST /v2/articles/search`):** `"1304.6574"` HTTP `200` (unrelated `29306864` Color Vision Dataset); `"LMCS-9(2:11)2013"` `[]`; `"final-ready simulation"` `[]`.
- **`Zenodo`:** `"1304.6574"`, `"LMCS-9(2:11)2013"`, `"final-ready simulation"` — all HTTP `200`, `total=0`.
- **`DataCite`:** `"1304.6574"`, `"LMCS-9(2:11)2013"`, `"final-ready simulation"` — all HTTP `200`, `total=0`.
- **`HAL` API:** `"1304.6574"`, `"LMCS-9(2:11)2013"`, `"final-ready simulation"` — all HTTP `200`, `numFound=0`.
- **`GitHub` REST API:**
  - `"1304.6574"`: HTTP `200`, `total=0`.
  - `"LMCS-9(2:11)2013"`: HTTP `200`, `total=1` — **`facebookresearch/atlas-lean#11060`** inspected directly (`Logic roadmap: resolution tradeoffs, lifting, QBF and generators`, closed `2026-11-27`, `hits=[]`).
  - `"final-ready simulation"`: HTTP `200`, `total=188` fuzzy (top 5 unrelated: `Wiredshark/star`, `bounty-plaza`, `autonomous-robot`, `control4-smartbuildos`).
- **`arXiv API`:** HTTP `200`, `bytes=776`, `0` entries.

## Citation Graph (Closing Gate 2's `OA` / `S2` Residuals)

- **`OpenAlex` (`W2071532102`, merging VoR DOI and `arXiv:1304.6574`, `cited_by_count=16`):** **`15/15` returned** — Zang (2026, *APLAS 2026*, `10.1007/978-981-92-8387-3_15`), Bisping (2025 PhD thesis, `depositonce-24813`), Bisping–Jansen (2024, `EPTCS 412.6`), Muroya–Sanada–Urabe (2024, *CMCS 2024*), Bisping–Jansen–Nestmann (2022, `LMCS 18(3:19)`), Aceto–Castiglioni–Ingólfsdóttir–Luttik–Petri (2022, `LMCS 18(1:15)`), Zhang–Zhu–Zhang (2021, *TCS*), Aceto et al. (2020, `CONCUR 2020.18`), Aceto–Fábregas–Gregorio-Rodríguez (2019, *JLAMP*), Aceto–Della Monica–Fábregas (2018, *TCS*; 2015, *MFCS*), Gregorio-Rodríguez–Llana–Martínez-Torres (2018, *JLAMP*; 2014, *FORTE*), Aceto–Fábregas–Gregorio-Rodríguez (2017, *LNCS*), and Martínez Torres (2015 UCM PhD thesis).
- **`Semantic Scholar` (`DOI:10.2168/LMCS-9(2:11)2013`):** HTTP `200`, **`12/12` returned** (adds `2024 arXiv:2405.13697` and `2019` Della Monica–Francalanza *OVERLAY/AI\*IA*, `CorpusId:212419706`, plus `arXiv:2402.00973` / `2402.00970` / `2102.11166` OA preprints of the *JLAMP*/*TCS*/*LMCS* papers).
- **`OpenCitations` (`OCv2`):** HTTP `200`, `count=10` (all checked in G2; subset of `OA`/`S2`).

## Full-Text OA PDF Scans (macOS `PDFKit`, `10` PDFs, `602` pp., `1,495,317` bytes — all clean)

1. **`bisping_thesis_2025.pdf`** (`depositonce.tu-berlin.de`, 236 pp., `461,712` B) — **Benjamin Bisping (2025 PhD thesis)**, *"Generalized equivalence checking of concurrent programs"*. Cites `LMCS-9(2:11)2013` only for historical remarks on the spectrum. `final-ready=0`, `fRS=0`, `1304.6574=0`. **0 collision.**
2. **`arx_2405_13697.pdf`** (67 pp., `226,553` B) — Bisping–Jansen (2024), complexity of deciding characteristic formulae in van Glabbeek's spectrum. `final-ready=0`, `fRS=0`, `1304.6574=0`. **0 collision.**
3. **`arx_2006_05463.pdf`** (57 pp., `133,818` B) — regular monitors (G2 hop-2). `final-ready=0`, `fRS=0`, `frutos=0`. **0 collision.**
4. **`lmcs_8979.pdf`** (`LMCS 18(1:15)2022`, 51 pp., `135,464` B) — Aceto et al., *"On the Axiomatisability of Parallel Composition"*. Cites `[dFGPR13]` only for constrained-simulation layer partitioning vs `BCCSP_||` axioms. `final-ready=0`, `fRS=0`. **0 collision.**
5. **`arx_2402_00973.pdf`** (49 pp., `117,738` B) — Aceto–Fábregas–Gregorio-Rodríguez (*JLAMP 2019*), `iocos` logical characterisations/rule formats. Cites `[15]` for `∨`/`ff` in simulation logics (`final-ready=0`, `fRS=0`). **0 collision.**
6. **`arx_2402_00970.pdf`** (45 pp., `120,437` B) — Aceto–Della Monica–Fábregas (*TCS 2019* / *MFCS 2015*), *"When Are Prime Formulae Characteristic?"*. Assigns names to 6 unnamed semantics from `[6]` for primality/characteristic-formula analysis; no `fRS` axiomatizability (`final-ready=0`, `fRS=0`, `axiomatiz=0`). **0 collision.**
7. **`lmcs_18_3_19.pdf`** (`LMCS 18(3:19)2022`, 33 pp., `98,999` B) — Bisping–Jansen–Nestmann, energy-game equivalence checking. `final-ready=0`, `fRS=0`. **0 collision.**
8. **`arx_2305_17671.pdf`** (24 pp., `75,732` B) — Bisping–Jansen (2023), weak LTBT energy game. `final-ready=0`, `fRS=0`. **0 collision.**
9. **`concur_2020_18.pdf`** (`LIPIcs.CONCUR.2020.18`, 22 pp., `73,995` B) — Aceto et al., conference version of #4. `final-ready=0`, `fRS=0`. **0 collision.**
10. **`arx_2411_14584.pdf`** (`EPTCS 412.6`, 18 pp., `50,869` B) — Bisping–Jansen (2024), *"One Energy Game for the Spectrum between Branching Bisimilarity and Weak Trace Semantics"*. `final-ready=0`, `fRS=0`. **0 collision.**

## Web Checks (`search_web`, 7 queries)

- **`Zang (APLAS 2026)`** (*"Axiomatization of Ready Trace Equivalence for Regular Processes"*, `10.1007/978-981-92-8387-3_15`): ready-trace equivalence over **regular (recursive) processes**, distinct from `fRS` over `BCCSP`.
- **`Della Monica & Francalanza (OVERLAY/AI*IA 2019, CEUR Vol-2509)`** (*"Pushing Runtime Verification to the Limit: May Process Semantics Be With Us"*): HML runtime verification via modal transition systems, distinct.
- **`Martínez Torres (2015 UCM PhD thesis)`** (*"Semántica de simulación para relaciones de conformidad"*, advised by Gregorio Rodríguez & Llana Díaz): conformance simulation relations (`iocos_`); `eprints.ucm.es` PDF timed out (not bypassed).
- **`Muroya, Sanada & Urabe (CMCS 2024)`** (*"Preorder-Constrained Simulations for Program Refinement with Effects"*): effectful program refinement; `inria.hal.science/hal-05000833/document` served anti-bot HTML (not bypassed).
- General web checks for `1304.6574`, `LMCS-9(2:11)2013`, `final-ready simulation` + `axiomatizable`, `constrained simulation` + `BCCSP` `2014..2026`: **0 prior resolutions found.**

## Disclosed Residuals

- **`OpenAlex` gap:** `W2071532102` returned `15` of `cited_by_count=16` (1 unindexed/removed record).
- **Unread / gated / paywalled secondary citers (not bypassed):**
  - `eprints.ucm.es/id/eprint/38355/1/T37479.pdf` (Martínez Torres 2015 thesis): timeout.
  - `inria.hal.science/hal-05000833/document` (Muroya–Sanada–Urabe *CMCS 2024*): anti-bot HTML (`"Making sure you're not a bot!"`, `12,543` B).
  - `link.springer.com` `10.1007/978-3-662-43613-4_7` (*FORTE 2014*): HTTP `503`.
  - Paywalled (verified distinct by title/abstract/venue): Zang (*APLAS 2026*), Gregorio-Rodríguez et al. (*JLAMP 2018*), Aceto et al. (*LNCS 2017*), Zhang–Zhu–Zhang (*TCS 2021/2022*).
  - `Della Monica & Francalanza (2019)` (`CEUR Vol-2509`): screened via abstract/summary, PDF unread.
- **Skipped anti-bot sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `LTS` (`20`/`3641`/`671`) and `GH` `"final-ready simulation"` (`188`, top 5 unrelated).
