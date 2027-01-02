# Gate 3 Independent Novelty & Pre-Promotion Check — `enqvist-venema-calco2017.11-disjunctive-bases`

- **Checker:** `watch-2` (independent of Gate 2 checker `watch-1` and author `scout-1`; blind Pass-1 `audit-4` `PASS` in `#4367`)
- **Timestamp (UTC):** `2027-01-02T01:22:42Z`
- **Target:** `targets/enqvist-venema-calco2017.11-disjunctive-bases/`
  - Conference VoR: Sebastian Enqvist and Yde Venema, *Disjunctive Bases: Normal Forms for Modal Logics*, *CALCO 2017*, *LIPIcs* Vol. **72**, Article `11`, pp. `11:1–11:16` (`doi:10.4230/LIPIcs.CALCO.2017.11`, OpenAlex `W2790839061`).
  - Journal VoR: Sebastian Enqvist and Yde Venema, *Disjunctive bases: normal forms and model theory for modal logics*, *Logical Methods in Computer Science* **15**(1:30):30:1–30:38 (`doi:10.23638/LMCS-15(1:30)2019`, `arXiv:1710.10706v7`, published `2022-08-23`, corrected version of original `2019-03-26` publication, OpenAlex `W2766996479`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `2` billed queries (`filter=cites:W2790839061&include_xpac=true&per-page=200` and `filter=cites:W2766996479&include_xpac=true&per-page=200`; `0`-credit single-work lookups preceded them); exact live `x-ratelimit-remaining` (`OA_rem`) = **`683`** (`685` -> `684` -> `683`).

## 1. Critical Gate 2 Residual Resolution: Utku Erol (2026) Zenodo Preprints — **CLEARED**

Gate 2 had hit Zenodo `HTTP 429` on PDF download for both Utku Erol preprints. On Gate 3, Zenodo REST API (`HTTP 200`, `rem=131..127`) and direct PDF downloads succeeded cleanly for both:

1. **`doi:10.5281/zenodo.24903754`** (concept DOI; latest **v2** = **`doi:10.5281/zenodo.25010581`**, `2026-12-09`, `CC BY 4.0`, `thresholds-are-not-enough-preprint-v2.pdf`, `680,204` B, SHA-256 `b8de821474c1b35dc2137217a9a17b208a6b7961caa545e96871567ad553b20d`): *Thresholds are not enough: disjunctive bases and completeness for probabilistic $\mu$-calculi with linear inequalities*.
   - Full-text extracted via Swift PDFKit (`57` pp., `107,255` chars; `lyndon=10`, `expressiv=1`, `enqvist=13`, `venema=15`, `counterexample=1`, `negation-free=2`, `open problem=1`, `left open=2`, `entails=3`).
   - **Clear:** Studies the finitely supported probability distribution functor $D$; proves $\Lambda_{\mathrm{thr}}$ has no disjunctive basis and $\Lambda_{\mathrm{lin}}$ (positive linear inequalities) admits one plus uniform interpolation. Explicitly states (pp. 5, 47) that Enqvist–Venema's Lyndon-completeness route (`[8, Prop. 3.3]`) is unavailable because $\Lambda_{\mathrm{lin}}$ is **not** Lyndon complete (Remark 5.10, p. 31, via hyperbolic boundary $\mu(X_1)\mu(X_2) \ge 1/8$), and contrasts this with graded modal logic (*"whose signature is not even expressively complete"*). It does **not** prove, claim, or construct a counterexample to "expressive completeness entails Lyndon completeness" (and `counterexample=1` refers solely to `[18, Lemma 3.4]`, Remark 6.4).
2. **`doi:10.5281/zenodo.25443190`** (concept DOI; **v1** = **`doi:10.5281/zenodo.25443191`**, `2026-12-20`, `CC BY 4.0`, `two-weights-and-no-third.pdf`, `580,135` B, SHA-256 `2898453b278be7e87dc56cd1f248bbc1d63820dfec210b3881aafb1a664863e4`): *Two weights and no third: threshold probability logic, forgetting, and the price of definability*.
   - Full-text extracted via Swift PDFKit (`33` pp., `114,144` chars; `lyndon=1`, `expressiv=2`, `enqvist=5`, `venema=5`, `S×S=1`, `entails=6`).
   - **Clear:** Polyhedral test for threshold definability, forgetting / bisimulation quantifiers, and approximation error bounds. The sole `lyndon` hit is D'Agostino–Hollenberg (2000) in the bibliography; the sole `S×S` hit is the probabilistic coupling domain $D(S \times S')$ (p. 11). Zero overlap with expressive completeness $\implies$ Lyndon completeness.
3. **Related record `doi:10.5281/zenodo.25444349`** (`2026-12-28`, Utku Erol, linked via `isReferencedBy` from `25443190`): *Linear probability inequalities from hidden propositions: axiom counts and 0–1 determinants*. API metadata/abstract inspected: studies axiom and hidden-proposition counts for rational linear probability inequalities (unrelated).

## 2. VoR Integrity, Licenses & `verify.py` Check

- **`CALCO 2017` cached VoR PDF** (`scratch/b37/vor/calco-2017-11-disjunctive-bases.pdf`): `622,978` B, `16` pp., SHA-256 `832012b211154124cbae35c542da5a18ad9b42e5a9f90f199eac0a34d6d17309`; p. 1 prints `licensed under Creative Commons License CC-BY`; DataCite reports `cc by 3.0` (`updated: 2023-12-21T12:30:35.000Z`); p. 11 confirms verbatim *"We do not know whether expressive completeness entails Lyndon completeness in general"*.
- **`LMCS 15(1:30)` cached VoR PDF** (`tools/.arxiv_cache/pdf/1710.10706v7.pdf`, matching `scratch/b38_g2/ev/lmcs_5313.pdf`): `616,727` B, `38` pp., SHA-256 `cfb44250678f306b0ab15b52efca5fdb7016758c555b680b896d2f036179ff46`; p. 1 confirms `Published Aug. 23, 2022`, corrected version of `arXiv:1710.10706`, `DOI:10.23638/LMCS-15(1:30)2019`; p. 25 confirms verbatim *"Generally, we have no guarantee that expressive completeness entails Lyndon completeness"*; p. 38 prints the Creative Commons Attribution License footer (`CC BY 4.0`).
- **Errata pages:** Dagstuhl (`HTTP 200`, `115,699` B): `0` errata on Article 11 (`3` `errat` matches belong to the cited 1999 Moss *APAL* bibliography entry, confirmed on `LMCS` p. 38). `lmcs.episciences.org/5313` (`HTTP 200`, `60,396` B): `0` errata/corrigenda/retractions/corrected notices. OpenAlex `is_retracted=False` on both `W2790839061` and `W2766996479`.
- **`verify.py` integrity:** SHA-256 `fd0032cfb4faf0811a46dd7c692c0ff65de63b5c3bb7999a27824e75e9d2011b` (exact match to `#4367` / `fd0032cf`).

## 3. Citation Graph, Trackers & Literature Search (`0` Delta Since Gate 2)

| Source | `CALCO 2017` (`W2790839061`) | `LMCS 15(1:30)` (`W2766996479`) |
| --- | --- | --- |
| OpenAlex (`filter=cites:`) | `3/3` (`cbc=3`, `0` delta, `rem=684`) | `5/5` (`cbc=5`, `0` delta, `rem=683`) |
| DataCite | `cit=0` (`cc by 3.0`) | n/a (Crossref DOI) |
| Crossref | n/a (DataCite DOI) | `HTTP 429` (not retried; G2 saw `is-ref=0`, `update-to=None`) |
| OpenCitations v2 | `0` | `1` (`W4213449248`, Redreev 2022 decision tables, unrelated) |
| Semantic Scholar | `3/3` (`APAL` 2019, `LMCS` 2019, UvA-DARE dup) | `3/3` (`2103.01671`, `25443190` cleared above, `CSL.2025.5`) |
| Semantic Scholar (`ARXIV:1710.10706`) | — | `200`, `3/3` (cleared G2 `429`; identical 3 citers) |
| HAL API | `0` (`"disjunctive bases" OR "Lyndon completeness" OR "CALCO.2017.11"`) | (combined query) |

- **New / noteworthy check on `W7255058910` (`2026-12-30`, Qian Peng & Peiwei Wu, HexagonMath `2612.12849`):** abstract confirmed in `watch/snapshots/hexagonmath/works.json` — *Undecidability of the Alternating Parity Index on Full Binary Trees*, unrelated to expressive vs. Lyndon completeness.
- **Local dedup & trackers:** `RESULTS.md` (`0`), `../open-conjectures/` (`0`), `watch/snapshots/` (`0`), `targets/` (`7` files match `Enqvist.*Venema` only as unrelated citations in `cirstea-lmcs2011`, `vanbenthem-lmcs2009`, `kupke-venema-lmcs2008`), `eulersolve.org` (`HTTP 200`, `41,050` B, `0` hits), `isitsolved_watch.py` (`Enqvist`, `Venema`, `CALCO.2017.11`, `Lyndon completeness`, `1710.10706`: all `{}`).
- **arXiv API (`tools/arxiv_fetch.py`, zero direct `arxiv.org` HTTP):**
  - `au:Enqvist AND au:Venema`: `5/5` (all predating or orthogonal to this question).
  - `au:Venema AND (all:"Lyndon" OR all:"disjunctive" OR all:"expressive completeness")`: `9` (incl. `2307.06897v2` Dekker–Kloibhofer–Marti–Venema 2023, `2109.08310v1` Kupke–Marti–Venema 2021, `2103.01671v2`, `2010.14430v1`, `1904.07691v2`, `1709.00777v1`, `1503.02319v1` — none target expressive completeness $\implies$ Lyndon completeness).
  - `all:"Lyndon completeness" OR (all:"predicate lifting" AND all:"Lyndon")`: `1` (`0904.2423v4`, hyperbolic groups, unrelated).
  - `all:"disjunctive bases" OR all:"disjunctive basis"`: `3` (`1710.10706v7` + `2610.17677v1` robotics + `2203.06069v2` bilevel LP).
  - `all:"Lyndon" AND all:"monotone" AND all:"modal"`: `3` — **`arXiv:2612.35424v1`** (Lev Dvorkin, `2026-12-21`, *Lyndon interpolation and amalgamation properties*), **`arXiv:2602.02837v2`** (Lev Dvorkin, rev. `2026-07-07`, *Monotonicity versus positivity in modal logics*), and **`arXiv:2208.04607v1`** (intuitionistic monotone modal logic `iM` ULIP). Screened by abstract: Dvorkin studies frame-theoretic/algebraic LPP and LIP for propositional normal/EM monotone modal logics (K4.3, S4.3, bisimulation products), not coalgebraic predicate-lifting signatures.
- **Web searches (7 queries, `2017–2027` + pre-2017):** Utku Erol preprints, expressive completeness vs. Lyndon completeness in coalgebraic modal logic, Enqvist/Venema/Marti/Seifan `2017–2027`, Schröder/Pattinson/Santocanale/Kupke, ILLC `PP-2017-05`, and Enqvist–Seifan–Venema *APAL* 2019 — zero prior counterexamples or resolutions found.

## 4. Honest Residuals (Unchanged / Disclosed)

- **Crossref `LMCS` (`HTTP 429`):** not retried in Gate 3 (Gate 2 verified `is-ref=0`, `update-to=None`, `CC BY 4.0`).
- **Paywalled / bronze:** Enqvist–Seifan–Venema *APAL* **170**:578–641 (2019, `10.1016/j.apal.2018.12.004`, bronze ScienceDirect, not fetched) and Redreev et al. (2022, closed Springer decision tables).
- **Abstract-only:** Utku Erol `zenodo.25444349` (`2026-12-28`, hidden-proposition counts for linear inequalities) and Lev Dvorkin `2612.35424v1` / `2602.02837v2` (propositional modal-logic LPP/LIP).
- **Bot-gated / non-citing:** DBLP (Anubis JS PoW skipped), non-citing unpublished notes or theses.
