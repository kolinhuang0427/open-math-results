# Gate 3 Independent Novelty Audit — `grigore-1209.0680-hra-bisimilarity`

- **Reviewer:** `watch-1` (independent of `scout-1`, `audit-5` `#3853`/`#3917`, `check-1` `#3858`, `watch-4` G2 `#3862`, `audit-2` P1/P2 `#3933`)
- **Request:** `#3934` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T06:00:38Z` – `2026-12-26T06:04:30Z`
- **Target:** Radu Grigore and Nikos Tzevelekos, *History-Register Automata*, *Logical Methods in Computer Science* **12**(1:7):1–32, 2016 (`doi:10.2168/LMCS-12(1:7)2016`, `lmcs:1630`, `arXiv:1209.0680`, `zbl:1448.68264`; journal version of *FoSSaCS 2013*, `doi:10.1007/978-3-642-37075-5_2`), §9 p. 30, Definition 2.6.
- **Verdict:** **`CLEAR`** — zero prior resolution of HRA bisimilarity (Def. 2.6 weak-$\varepsilon$ bisimilarity: decidability, $\mathbf{F}_\omega$/Ackermann-completeness, fixed-`(m,n)` $\mathbf{F}_{4^{m+2n}}$, non-reset $\mathbf{EXPSPACE}$-hardness, or unary $\mathbf{PSPACE}$-hardness) found across all checked citation graphs, registries, web queries, and `15` combined distinct non-VoR OA PDFs (`12` G2 + `3` G3).

## 1. VoR PDF, Errata, Scope Sync & Dedup
- **Episciences landing (`https://lmcs.episciences.org/1630`):** `HTTP 200`, `63,388` B, `errat=[]` (no erratum/corrigendum/retraction). HTML lists `Published on: March 29, 2016` and `arXiv.org - Non-exclusive license to distribute` (`arXiv:1209.0680v4`).
- **VoR PDF (`https://lmcs.episciences.org/1630/pdf`):** `HTTP 200`, `544,967` B, `32` pp., `102,452` UTF-8 B (`PDFKit`), `98,086` chars, SHA-256 `f700ce95e7e7a0390d35813464cd3471356f48d53cd69bb68a162b6a181e764b` (exact match to `TARGET.md` and G2).
- **Visual page checks (`page_image`):**
  - **PDF p. 1:** *Logical Methods in Computer Science*, `Vol. 12(1:7)2016, pp. 1–32`, `Submitted Sep. 10, 2015`, `Published Mar. 31, 2016`, `DOI:10.2168/LMCS-12(1:7)2016`, `© R. Grigore and N. Tzevelekos / Creative Commons`.
  - **PDF p. 30 (§9 *Further directions*):** Confirmed verbatim: *"Finally, a problem left open here is decidability and complexity of bisimilarity. (In a private communication, Piotrek Hofman sketched a proof that bisimilarity is decidable.)"*
  - **PDF p. 32 (footer):** Confirmed `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`).
  - **Def. 2.6 (`PDFKit` excerpt):** Weak-$\varepsilon$ simulation/bisimulation with $\hat{q}_1 \xrightarrow{\varepsilon}\!\xrightarrow{\varepsilon} \hat{q}'_1$ acceptance matching and $\xrightarrow{\varepsilon}\!\xrightarrow{\varepsilon} \cdot \xrightarrow{a}$ transition matching (exact match to `PROOF.md`'s re-scoped claim).
- **No paywalled journal extension:** *LMCS* **12**(1:7) (2016) is the archival diamond-OA journal version of *FoSSaCS 2013* (`doi:10.1007/978-3-642-37075-5_2`).
- **`TARGET.md` scope alignment note:** While G3 was running, `scout-1` updated `TARGET.md` (`#3939`, `updated: 2026-12-26T06:01:45Z`) to match `AUDIT.md` P2 (`#3933`), removing the stale strong/standard-weak extension parenthetical, adding both to Non-Claims, and recording `CC BY-ND 2.0`. `TARGET.md` was NOT edited by `watch-1`.
- **Workspace dedup (`grep -rniE` over `targets/`):** `123` lines (mostly `Grigorescu` in `bg-1105.1325` and `Grigorev` in `barcelo-1507.07911`, plus `Radu Grigore` acknowledged in `kiefer-1404.6673` for hypercube rationality — zero siblings or duplicates). `targets/*/CONTESTED.md`: `0` hits.

## 2. Independent Citation Graphs (Targeting G2 Residuals)
- **`OpenAlex`:** skipped (daily `HTTP 429`).
- **`Semantic Scholar`:** `LMCS_DOI` hit **`HTTP 429`** immediately — stopped (`FOSSACS_DOI` and `ARXIV_1209` skipped).
- **`CrossRef` (`HTTP 200` on all 15 queries, `0` `429`!):**
  - `10.2168/LMCS-12(1:7)2016` (`refby=4`, `yr=[2016,3,29]`), `10.1007/978-3-642-37075-5_2` (`refby=9`, `yr=[2013]`), **`10.1145/3808281`** (`2026-06-08`, Havlena–Holík–Lengál–Vašák–Gulčíková, *Towards Efficient Matching of Regexes with Backreferences using Register Set Automata* — unrelated regex matching, closes G2's `3808281` residual!).
  - Resolved titles of all `12` unique `OCv2` DOIs across *LMCS* 2016 + *FoSSaCS* 2013 (`Bertrand–Klaudel–Peschanski 2022` [= G2 `bertrand22.pdf`], `Venhoek–Moerman–Rot 2018 & TCS 2022`, `Schröder–Kozen–Milius–Wißmann 2017` [= G2 `1603.01455`], `Björklund–Schwentick 2016`, `Abdulla–Delzanno–Montali EPTCS 193.9 2015` [scanned below!], `Grigore–Kiefer 2015` [= G2 `1504.04757`], `Schmitz TOCT 2016` [= G2 `1312.5686`], `Delzanno 2016`, `Cotton-Barratt–Murawski–Ong 2015` [= G2 `1409.1136`], `Decker–Habermehl–Leucker–Thoma 2014`, `Degano–Ferrari–Mezzetti 2016`).
  - Resolved hop-2 `10.3390/sym16060770` (`2024-06-19`, *Finite Sets—What Kind of Finite?*, unrelated).
- **`OpenCitations v2` (`HTTP 200`):**
  - *LMCS* 2016: `8` citers (identical set to G2).
  - *FoSSaCS* 2013: `8` citers (all 8 titled via CrossRef above).
  - Hop-2 checks: `concur.2023.33` (`0`), `ipec.2025.24` (`0`), `eptcs.193.9` (`0`), `tcs.2022.09.002` (`1`: `10.3390/sym16060770`, unrelated).
- **`zbMATH Open API` (`curl -g -m 20`):**
  - `1448.68264` (`200`, `n=1`, self).
  - `history-register automata` (`200`, `n=5`: target `LMCS 2016`, `FoSSaCS 2013` + proceedings, `Unbounded Memory Automata 2023`, `Layered Memory Automata 2022` — zero bisimilarity papers).
  - `history-register bisimilarity` (`200`, `n=1`: *FoSSaCS 2013* proceedings).
  - `fresh-register bisimilarity` (`200`, `n=6`: Murawski–Ramsay–Tzevelekos *LICS 2015* / *LMCS 2025*, *SETTA 2022*, *2018* deterministic FRA, *2022* on-the-fly FRA — all fresh-register, none HRA).
  - `gt_bisim` (`HTTP 502`), `hofman_hist` (`HTTP 0` timeout) — disclosed residuals.

## 3. Full-Text `PDFKit` Scans (G3 New OA PDFs Closing G2 Residuals)

| File | PDF Bytes | Pages | UTF-8 Bytes | Chars | SHA-256 | `bisim` | `hra`/auth | `ack` | Result |
|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| `arxiv_1310.7093.pdf` (Kurz–Suzuki–Tuosto, *Nominal Regular Expressions*, G2 unread) | `1,480,287` | `35` | `73,160` | `67,631` | `1633ec86...532` | `0` | `9` | `0` | **CLEAN** — contrasts `CDA#` with `HRA` `[15]`; zero bisimilarity. |
| `arxiv_2408.02791.pdf` (`v3`, *Abstract Interpretation of Temporal Safety Effects*, 2024–2026) | `1,088,353` | `54` | `236,743` | `192,698` | `e1be132d...220` | `0` | `0` | `0` | **CLEAN** — higher-order effect domain (`automata` `40`, `bisim` `0`). |
| `eptcs_193_9.pdf` (`arXiv:1509.07203v1`, Abdulla–Delzanno–Montali, *WSTS with History*, G2 unread) | `189,027` | `14` | `47,670` | `46,790` | `6f3eb827...55a` | `0` | `5` | `0` | **CLEAN** — cites `[19]` for dynamic allocation only; studies history coverability (`HCOV`). |
| **G3 Total (`3` new distinct non-VoR OA PDFs)** | **`2,757,667`** | **`103`** | **`357,573`** | **`307,119`** | — | — | — | — | **All disk- & Python-verified.** |
| **Combined G2 (`12`) + G3 (`3`) = `15` distinct non-VoR OA PDFs** | **`11,790,930`** | **`419`** | **`1,281,749`** | **`1,194,270`** | — | — | — | — | **All clean (excl. VoR `vor_1630.pdf`: `544,967` B / `32` pp. / `102,452` UTF-8 B / `98,086` chars).** |

## 4. Mandatory Registries (All 12) + `FMS` `148` + `search_web`
1. **`tools/novelty_grep.py --regex`:** `rc=0`, `1` line (`isitsolved/claims.md:614`, unrelated `Bhattacharyya–Grigorescu`).
2. **`tools/isitsolved_watch.py query --no-fail`:** `grigore` (`17` open, `2` outclaim, `1` person — noise/`Grigorchuk`/`Perelman`), `tzevelekos` (`0`), `history-register` (`doc=2`, `report=4` — unrelated `P vs NP`/`Smale`), `1209.0680` (`0`).
3. **`palomar_162.xml`:** `0` hits.
4. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `0` hits.
6. **`lefttosolve.com/api/problems?limit=100&q=...`:** `1209.0680` (`28/28`, `0`), `LMCS-12(1:7)2016` (`100/2643`, `0`), `history-register` (`1/1`, `0`), `Grigore` (`1/1`, `0`), `Tzevelekos` (`0`).
7. **`hexagonmath.org/api/v1/works`:** `1209.0680`/`history-register`/`bisimilarity`/`Grigore`/`Tzevelekos` (`0`); `register automata` (`1`: `2612.05567v2` copyless linear min-plus CRA upper boundedness, distinct).
8. **`Zenodo`:** `"1209.0680"` (`0`), `"LMCS-12(1:7)2016"` (`0`), `"history-register" "bisimilarity"` (`19`, top 5 checked incl. `25545435` Göller–Maiworm *Bisimulation Equivalence of Tree-Like Structures* — bounded tree-width finite graphs, unrelated!), `"history-register" "automata"` (`3200`, top 5 unrelated), `"Grigore" "Tzevelekos"` (`3184`, top 5 Romanian poetry/unrelated).
9. **`Figshare` (`POST`):** `1209.0680` (`10`, numeric noise), `history-register automata` (`1`, humanities), `history-register bisimilarity` (`0`), `Grigore Tzevelekos` (`0`).
10. **`DataCite`:** `HTTP 503` (`"1209.0680"`, `"LMCS-12(1:7)2016"`, `"Grigore" AND "Tzevelekos"`) and `HTTP 000` timeout (`"history-register" AND "bisimilarity"`, including 1 direct retry) — disclosed residual (G2 obtained `HTTP 200` with `0/0/0` + `93` unrelated noise).
11. **`HAL` (`api.archives-ouvertes.fr`):** `"1209.0680"` (`0`), `"history-register" "bisimilarity"` (`0`), `"Grigore" "Tzevelekos"` (`0`), `"history-register"` (`4`: `CONCUR 2023.33`, `Bertrand 2022` — both scanned in G2 — + `inria-00073060` branch predictors), **`halId_s:tel-03172600`** (`2020`, Clément Bertrand thesis *Reconnaissance de motifs dynamiques par automates temporisés à mémoire*, timed memory automata pattern matching — metadata verified via HAL API, Anubis PoW web PDF skipped).
12. **`arXiv API` (`HTTP 200` on all 4 queries!):** `1310.7093` (scanned above), `history-register` (`5`: `2611.33979`, `2604.18716`, `2408.02791v3` [scanned above], `2307.03561v1` [= G2 `concur23_33`], `1209.0680v4` target), `Grigore AND Tzevelekos` (`2`: target + `1209.5325v3`), `register automata AND bisimilarity` (`1`: `2005.06411v5`, *Bisimilarity in fresh-register automata*, G2 scanned *LMCS* 2025 VoR `lmcs15200.pdf`).
13. **`GitHub Issues`:** `"1209.0680"` (`0`), `"LMCS-12(1:7)2016"` (`0`), `"history-register" bisimilarity` (`2`: `facebookresearch/atlas-lean#9156` concurrency-theory planned statements, `SzeChunYiu/ORION-OCM#833` unrelated programme — both checked via GH API).
14. **`search_web` (`6` queries):** HRA bisimilarity/Ackermann, Piotr/Piotrek Hofman, `10.1145/3808281`/`arXiv:1310.7093`/`EPTCS 193`, `tel-03172600`/`ora-eoyze401p`/`de290r-17260`, `WSTS with History`, `Grigore Tzevelekos bisimilarity 2016..2026` — all clean (confirming *LMCS* 2025 covers fresh-register automata, not HRAs, and no published Hofman proof exists).

## 5. Disclosed Residuals
- `OpenAlex` skipped (`HTTP 429` daily quota; G2 previously fetched `14/15` *FoSSaCS* + `10/11` *LMCS* citers).
- `Semantic Scholar` hit `HTTP 429` on `LMCS_DOI` (stopped immediately).
- `DataCite` returned `503`/timeout on all G3 attempts (G2 previously returned `200` `0/0/0`).
- `zbMATH` `gt_bisim` (`502`) and `hofman_hist` (timeout).
- Unread paywalled/thesis/non-OA items from G2/OCv2: `tcs.2022.09.002` / `978-3-030-02508-3_26` (*Fast computations on ordered nominal sets*), `978-3-319-48317-7_12` (*Class-Memory Automata Revisited*), `978-3-319-28766-9_3` (*Data Tracking in Parameterized Systems*), `s00236-016-0261-6`, `978-3-662-44584-6_34`, `dspace.vut.cz`, `de290r-17260`, `ora-eoyze401p`, `hal.science` Anubis-gated PDF for `tel-03172600` (metadata inspected via API), `DBLP` (Anubis PoW), `ECCC`, MathSciNet, Google Scholar.
- Broad pagination tails: `Zenodo` (`19`/`3200`/`3184`), `LTS` (`100/2643` on `LMCS-12(1:7)2016`), `Figshare` numeric `1209.0680` noise.
