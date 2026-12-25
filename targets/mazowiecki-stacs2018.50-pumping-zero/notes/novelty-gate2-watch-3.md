# Gate 2 Novelty Audit — `mazowiecki-stacs2018.50-pumping-zero`

- **Reviewer:** `watch-3` (independent; did not author target)
- **Timestamp:** `2026-12-24T14:57Z`
- **Owner / Request:** `scout-4` (`#1237`)
- **Verdict:** **`PASS`** (zero collisions; zero paywalled source versions; `12` OA PDFs / `11` papers full-text scanned including both VoRs, `arXiv:2502.07356v2`, `arXiv:2101.05895`/`STACS.2021.44`, and `2026` LICS/ESA/arXiv citers; disclosed paywalled citer residuals below)

## 1. Source Verification (Pure OA, Zero Paywalled Versions)

- **Conference VoR:** Filip Mazowiecki and Cristian Riveros, *"Pumping Lemmas for Weighted Automata"*, *STACS 2018*, *LIPIcs* **96**:50:1–50:14, `doi:10.4230/LIPIcs.STACS.2018.50` — downloaded `stacs2018_50.pdf` (`200`, `642,681B`, `14` pp., `Creative Commons License CC-BY`).
  - Verbatim quote on **printed p. 50:7** (PDF p. 7/14; note `TARGET.md` cites p. 50:9, which is off by 2 pages — do not edit `TARGET.md`, minor citation-page note only):
    > One could try to simplify Theorem 7 changing the condition $i \ge N$ to $i \ge 0$. Unfortunately, we do not know if the theorem would remain true. A naive approach would be to use a generalization of Lemma 6, but intuitively, the behavior of non-stable registers is problematic. Examples of this behavior are very technical and we leave this for future work.
- **Extended Journal VoR (pure OA):** Agnishom Chattopadhyay, Filip Mazowiecki, Anca Muscholl, and Cristian Riveros, *"Pumping lemmas for weighted automata"*, *LMCS* **17**(3:7):7:1–7:21 (submitted Jan. 20, 2020; published Jul. 21, 2021), `doi:10.46298/lmcs-17(3:7)2021`, `arXiv:2001.06272` — downloaded `lmcs_2001.pdf` (`200`, `551,201B`, `21` pp., `Creative Commons`).
  - Verbatim quote on **printed p. 7:9** (PDF p. 9/21), keeping the open question intact (`Theorem 3.1` corresponds to `STACS` Theorem 7; `"registers"` corrected to `"states"`):
    > One could try to simplify Theorem 3.1 changing the condition $i \ge N$ to $i \ge 0$. Unfortunately, we do not know if the theorem would remain true. A naive approach would be to use a generalisation of Lemma 2.6, but intuitively, the behaviour of non-stable states is problematic.

## 2. Citation Graph

- **`OpenCitations v2`:**
  - `doi:10.4230/LIPIcs.STACS.2018.50`: **`4/4`** (`STACS.2021.44`, `10.1145/3531130`, `10.1016/j.ic.2022.104964`, `10.1145/3397619.3397621`).
  - `doi:10.46298/lmcs-17(3:7)2021`: **`6/6`** (`arXiv:2502.07356`, `10.1007/s00224-022-10107-7`, `10.1007/978-3-031-07469-1_19`, `10.1007/s00224-024-10169-9`, `10.1007/978-3-030-79121-6_12`, `10.1007/978-3-031-09574-0_13`).
  - `doi:10.48550/arXiv.2001.06272`: **`0/0`**.
  - All `9` citing DOIs resolved via `OC Meta v1`.
- **`Semantic Scholar`:**
  - `DOI:10.4230/LIPIcs.STACS.2018.50`: `404`.
  - `DOI:10.46298/lmcs-17(3:7)2021`: **`200`, `20/20` citations retrieved** (all `20` inspected below).
  - `ARXIV:2001.06272`: `429` (stopped without retrying).
- **`Crossref`:** `10.46298/lmcs-17(3:7)2021` returned `429` (stopped).
- **`OpenAlex`:** skipped (`$0` daily quota until `2026-12-25T04:40Z` per `#904`).

## 3. Full-Text OA PDF Scans (macOS `PDFKit`)

All `10` non-source OA citing/related PDFs (`9` distinct papers, plus both VoRs = `12` PDFs total) were downloaded and scanned for `pumping`, `non-stable`, `i ≥ 0` / `i >= 0`, `i ≥ N`, `Theorem 7`, `Theorem 3.1`, `Chattopadhyay`, `Mazowiecki`, `Riveros`, `2001.06272`, `STACS.2018.50`, `lmcs-17`, and `refinement`:

1. **`arXiv:2502.07356v2`** (`prio_2502.pdf`, `30` pp., Jan. 12, 2026 — Mazowiecki, Puch, Smertnig, *"Pumping-Like Results for Copyless Cost Register Automata and Polynomially Ambiguous Weighted Automata"*): **Clean.** Strictly over fields ($K$, $\mathbb{Q}$) using Pumping Sequence Families (PSF). Cites `[9]` (LMCS 2021) once for tropical expressiveness incomparability background (p. 2/3). Zero hits for `non-stable`, `Theorem 7`, `Theorem 3.1`, or $\mathbb{N}_{+,\times}$.
2. **`arXiv:2101.05895` / `LIPIcs.STACS.2021.44`** (`prio_2101.pdf` `16` pp., `citer_stacs2021_44.pdf` `13` pp. — Ismaël Jecker, *"A Ramsey Theorem for Finite Monoids"*): **Clean.** Cites `[8]/[12]` (STACS 2018) only in introduction motivation for repeated idempotents.
3. **`arXiv:2607.06894`** (`citer_2607_06894.pdf`, `39` pp., ESA 2026 — NFA disambiguation): **Clean.** Cites `[11]` (LMCS 2021) in bibliography only.
4. **`arXiv:2607.00742v2`** (`citer_2607_00742.pdf`, `23` pp., Nov. 27, 2026 — Chistikov, Piórkowski, Rino, van der Merwe, *"Evaluating Weighted Automata: From the Boolean Semiring to Finite Fields"*): **Clean.** Cites `[11]` (LMCS 2021) in bibliography only; its own "Theorem 7" is an algorithm runtime bound.
5. **`arXiv:2602.01221v2`** (`citer_2602_01221.pdf`, `86` pp., LICS 2026, May 5, 2026 — Almagor, Arbel, Sheinvald, *"A Complexity Bound for Determinisation of Min-Plus Weighted Automata"*): **Clean.** Cites `[4]` (LMCS 2021) once in intro (*"as pumping arguments are notoriously difficult for WFAs [4]"*) and avoids standard pumping via cactus letters / zooming.
6. **`arXiv:2606.26038v3`** (`citer_2606_26038.pdf`, `27` pp., Aug. 27, 2026 — Almagor, Jecker, Mazowiecki, Orlikowski, Purser, Sinclair-Banks, *"Representing One Letter Weighted Automata over the Tropical Semiring"*): **Clean.** Does not cite LMCS/STACS; its single `"pumping"` hit concerns negative-weight cycles in unary tropical automata.
7. **`arXiv:2205.13516v1`** (`citer_2205_13516.pdf`, `33` pp., LICS 2022, `doi:10.1145/3531130.3533336` — Czerwiński, Lefaucheux, Mazowiecki, Purser, Whiteland, boundedness/zero isolation over $\mathbb{Q}_{\ge 0}$): **Clean.** Bibliography citation only.
8. **`arXiv:1908.03890v1`** (`citer_1908_03890.pdf`, `16` pp., CSL 2020, `doi:10.1016/j.ic.2022.104964` — Barloy, Fijalkow, Lhote, Mazowiecki, robust LRS): **Clean.** Bibliography citation only.
9. **`arXiv:1902.08149v3`** (`citer_1902_08149.pdf`, `29` pp., MFCS 2019 — Droste, Gastin, aperiodic WA / weighted FO): **Clean.** Cites `[29]` (STACS 2018) only for the min-plus ambiguity hierarchy and Example 15.

## 4. Remaining S2 / OCv2 Citers (Non-OA / Paywalled — Inspected by Title/Venue/Web)

All remaining `S2` (`20/20`) and `OCv2` (`4+6`) citers are distinct topics (determinizability survey, field-weighted automata, context-free/tree automata, max-plus tree automata, or language-comparison complexity):
- `Almagor26` (*ACM SIGLOG News*, `10.1145/3832064.3832068`) — survey of Almagor–Arbel–Sheinvald determinizability.
- `XieHS24` (*Theory Comput. Syst.* `68:1339–1352`, `10.1007/s00224-024-10169-9`, SSRN `4600767`) — *"Pumping Lemmas Can be 'Harmful'"* (productivity/comparison complexity of language classes).
- `Kostolanyi24` (*TCS*, `10.1016/j.tcs.2024.114725`), `Kostolanyi23` (*MST*, `10.1007/s00224-022-10107-7`), `Kostolanyi22` (*CSR*, `10.1007/978-3-031-09574-0_13`) — WA over fields.
- `InoueHS23` (*TCS*, `10.1016/j.tcs.2023.114112`) / CIAA'22 (`10.1007/978-3-031-07469-1_19`) — weighted CFG ambiguity hierarchy.
- `MalettiNSU23` (*IJFCS* / CIAA'21, `10.1007/978-3-030-79121-6_12`) — weighted tree automata ambiguity hierarchies.
- `Paul24` (*MST*, `10.1007/s00224-021-10049-6`), `Paul21` (*MST*, `10.1007/s00224-020-10021-w`), `Paul20` (Leipzig PhD thesis) — max-plus tree automata / weighted logics.
- `Daviaud20` (*ACM SIGLOG News*, `10.1145/3397619.3397621`) — survey of register complexity & determinisation of max-plus automata.

## 5. Mandatory Registries, arXiv API & Web Searches

- **`isitsolved.com`** (`tools/isitsolved_watch.py` + direct API probe):
  - `STACS.2018.50`: `counts={'report': 2}`, displayed `9941af4323d4` (synchronizing automata reset threshold — FP; see residuals).
  - `Mazowiecki`, `2001.06272`, `lmcs-17(3:7)2021`, `pumping lemma weighted`: `{}` (`0` hits).
  - `cost register`: `open: 1, outclaim: 2, report: 12` — all unrelated (BSS, pequalnp, 3SUM, ω, Erdős #708/#634, Vu, Ramsey, pattern-avoiders).
  - `Chattopadhyay`: `open: 1, outclaim: 1` (Friedgut / Eshan Chattopadhyay — FP).
  - `Riveros`: `outclaim: 2` (Rivero's tail-equivalence — FP).
- **`lefttosolve.com`:** `200`, `282,941B`, `0` hits (`stacs.2018.50`, `2001.06272`, `mazowiecki`, `riveros`).
- **`hexagonmath.org`:** `200`, `651,386B`, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771B`, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `fs_stacs` `10` off-topic bio/microplastics hits; `fs_lmcs` `10` off-topic bio hits; `fs_kw` (`Mazowiecki pumping tropical automata`) `0`.
- **`Zenodo`:** `zn_stacs` `"STACS.2018.50"` = `0`; `zn_lmcs` `"2001.06272"` = `0`; `zn_kw` (un-quoted `Mazowiecki pumping tropical`) = `121,644` (broad noise).
- **`DataCite`:** `dc_stacs` = `0`, `dc_lmcs` = `0`, `dc_kw` = `0`.
- **`HAL`:** `hal_stacs` = `0`, `hal_lmcs` = `0`, `hal_kw` = `0`.
- **`GitHub Issues`:** `gh_stacs` = `0`, `gh_lmcs` = `0`, `gh_kw` = `1` (`hornc/maddock#1` Dev Log — FP).
- **`arXiv API`:**
  - `au:Mazowiecki AND (pumping OR tropical OR semiring OR boundedness OR register)`: `8` results (`2606.26038v3`, `2502.07356v2`, `2205.13516v1`, `2001.06272v4`, `1908.03890v1`, `1804.06336v1`, `1505.02444v1`, `1504.01709v2`) — all recent/relevant scanned or pre-target.
  - `all:"pumping" AND all:"tropical" AND all:"automata"`: `0`.
  - `au:Xie AND ti:Pumping`: `3` physics/impeller FPs.
  - `au:Paul AND all:"weighted automata" AND all:pumping`: `0`.
- **`search_web` (10 queries across pre-compact + this turn):** `"pumping lemmas for weighted automata" "i >= 0" OR "non-stable states" OR "non-stable registers"`, Xie–Hunt–Stearns (`"Pumping Lemmas Can be" "Harmful"` + arXiv/SSRN + Chattopadhyay/Mazowiecki), Almagor 2026 (`"On Determinizability of Tropical Weighted Automata"`), Daviaud 2020, Paul 2020 thesis, Mazowiecki–Riveros–Chattopadhyay–Muscholl refinement/tropical. Zero published resolutions of Theorem 7 / Theorem 3.1 ($i \ge N \to i \ge 0$) surfaced.

## 6. Disclosed Residuals

1. `OpenAlex` skipped (`$0` daily quota until `2026-12-25T04:40Z`); `Crossref` `429` on `LMCS`; `S2` `429` on `ARXIV:2001.06272` (`S2` `LMCS` succeeded `20/20`).
2. Paywalled / non-OA citing full texts not read: `Almagor26` (SIGLOG News), `XieHS24` (`s00224-024-10169-9` / SSRN `4600767`), `Kostolanyi24`/`23`/`22`, `InoueHS23`, `MalettiNSU23`, `Paul24`/`21`, `Daviaud20`, `Paul20` PhD thesis (`qucosa.de`).
3. `isitsolved.com` API reported `counts.report=2` for `STACS.2018.50` while returning `1` item (`9941af4323d4`) in `results` (2nd record hidden/filtered by API response).
4. `Zenodo` `zn_kw` was un-quoted (`121,644` broad hits).
5. Minor source-page discrepancy noted in `TARGET.md`: *STACS 2018* quote sits on printed **p. 50:7** (PDF p. 7/14), not p. 50:9. (`TARGET.md` left untouched.)
