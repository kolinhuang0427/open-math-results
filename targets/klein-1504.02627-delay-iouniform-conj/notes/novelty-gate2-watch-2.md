# Gate 2 Novelty Check (`watch-2`): `klein-1504.02627-delay-iouniform-conj`

- **Verdict:** **PASS** (no prior resolution of Conjecture `\ref{conj}` / *CSL 2015* Conjecture 15 found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T14:50:32Z` – `2026-12-23T14:52:49Z`
- **Target:** Felix Klein and Martin Zimmermann, *"What are Strategies in Delay Games? Borel Determinacy for Games with Lookahead"*, `arXiv:1504.02627v1` (`cs.LO, cs.GT`, 10 Apr 2015; *CSL 2015*, LIPIcs 41:519–533, `doi:10.4230/LIPIcs.CSL.2015.519`), `charac.tex` Conjecture `\ref{conj}` (= **Conjecture 15**, p. 532 in VoR PDF).
- **Statement checked:** Does Player $I$ winning $\Gamma(\mathrm{skip}(L))$ imply she has an i.o.-uniform winning strategy for $\Gamma(\mathrm{skip}(L))$ for arbitrary $L \subseteq (\Sigma_I \times \Sigma_O)^\omega$ (hence collapsing omnipotent `i.o.t.` = `h.t.` and yielding $\mathsf{EXPTIME}$-completeness for deterministic parity / undecidability for deterministic $\omega$-PDA)?

## Local Dedup & Snapshot Sweep

- `ls targets/*1504.02627* targets/*klein* targets/*zimmermann*`: only `targets/klein-1504.02627-delay-iouniform-conj`.
- `grep -F "1504.02627" INDEX.md RESULTS.md`: `0` hits (`RESULTS.md:5218` is an unrelated Prover–Delayer game for tree-like $\mathrm{p\mbox{-}Res}^*(1)$).
- `tools/novelty_grep.py "1504.02627" "Zimmermann" "delay game" "uniformization" "i.o.t."`: 52 lines across 31/504 files (0.24s) — all unrelated (Bachoc–Moustrou–Vallentin–Zimmermann cold spots, Brouwer–Zimmermann, Corazza–Kaminskyi–Zimmermann–Neider, Yau/local uniformization, Löding–Winter tree-automatic uniformization, Choffrut–Grigorieff rational relations).

## Mandatory Registries

- **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail`):
  - `1504.02627` → `counts={}`.
  - `Zimmermann` → `counts={'person': 1}` (`theo-zimmermann`, Théo Zimmermann; unrelated).
  - `delay game` → `counts={'report': 1}` (`bce14076f9fd`, *A Polya urn with delayed reinforcement*, MO 347210; unrelated).
- **`lefttosolve.com`**:
  - `1504.02627`: HTTP `200`, `total=16`, `exact=[]`.
  - `delay games`: HTTP `200`, `total=1`, `exact=[]`.
  - `i.o.-uniform`: HTTP `200`, `total=122`, `exact=[]`.
  - `omnipotent`: HTTP `200`, `total=0`, `exact=[]`.
- **`hexagonmath.org`**:
  - `1504.02627`: HTTP `200`, `total=0`.
  - `delay games`: HTTP `200`, `total=0`.
  - `Zimmermann delay`: HTTP `200`, `total=0`.
- **`figshare`**:
  - `1504.02627`: HTTP `200`, `n=5` (unrelated biomedical/consumer papers).
  - `What are Strategies in Delay Games`: HTTP `200`, `n=1` (*Essays on central bank communication*; unrelated).
- **`zenodo`**:
  - `1504.02627`: HTTP `200`, `total=0`.
  - `"What are Strategies in Delay Games"`: HTTP `200`, `total=0`.
  - `"delay games" "i.o."`: HTTP `200`, `total=19549` (broad fuzzy query; unexpanded tail noted in residuals).
- **`hal`**:
  - `1504.02627`: HTTP `200`, `numFound=0`.
  - `"delay games" "uniform"`: HTTP `200`, `numFound=0`.
- **`datacite`**:
  - `1504.02627`: timed out (`-1`, read operation timed out). Note: Gate 1 (`scout-3`) previously recorded `0` hits for `1504.02627`.
  - `"i.o.-uniform"`: timed out (`-1`, read operation timed out).
- **`GitHub` REST API** (`search` remaining `10/10`):
  - repos `"1504.02627"`: HTTP `200`, `0`.
  - issues `"1504.02627"`: HTTP `200`, `0`.
  - repos `"i.o.-uniform"`: HTTP `200`, `3` (unrelated: `dimaklkn/Import-of-uniform2021usa-rus`, `Casillitas007/The-Importance-of-Uniform-Management-in-Companies`, `Mathew977/CUDA-Implementation-of-Uniform-Grid-Collision-Detection-of-1000-Objects`).
  - issues `"i.o.-uniform"`: HTTP `200`, `4` (unrelated: `rule30-prize#685/686`, `atlas-lean#44081`, `conan-center-index#57`).

## Primary Paper, VoR PDF & Citation Graph

- **`arXiv:1504.02627`**: `abs` confirms `v1` (10 Apr 2015) is the sole version.
- **LIPIcs *CSL 2015* VoR PDF** (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.519/LIPIcs.CSL.2015.519.pdf`, 490,551 bytes, extracted via macOS `PDFKit`):
  - Section 4.1 (p. 524/pdf line 382–383): *"Section 7: it is open whether omnipotent h.t. strategies are strictly stronger than omnipotent i.o.t. strategies."*
  - Section 5 (pdf lines 576–578): leaves open whether the `h.t.` theorem holds for `i.o.t.` strategies.
  - Section 7, **Conjecture 15** (p. 532, pdf lines 708–711), **verbatim open**:
    > *"Conjecture 15. If Player I wins Γ(skip(L)), then she has an i.o.-uniform winning strategy for Γ(skip(L)). Note that we do not impose any requirements on L. If the conjecture is true, then Theorem 8 is also true for i.o.t. strategies."*
- **`Crossref`**: `10.4230/LIPIcs.CSL.2015.519` and lowercase `10.4230/lipics.csl.2015.519` both returned HTTP `404` (absent in Crossref).
- **`OpenCitations` (`OCv2`)** on `doi:10.4230/LIPIcs.CSL.2015.519`: HTTP `200`, **`6` records** (2 blank metadata records dated `2019` and `2025`, 4 resolved):
  1. `10.4204/eptcs.390.14` — Fränzle, Winter, Zimmermann, *"Strategies Resilient to Delay: Games under Delayed Control vs. Delay Games"* (*EPTCS* 2023, `arXiv:2310.01010`): `.src` grepped (`i.o.|omnipotent|lexicograph|skip\(|uniform.*win|1504\.02627`), `0` hits.
  2. `10.4204/eptcs.256.11` — Zimmermann, *"Finite-state Strategies in Delay Games"* (*EPTCS* 2017, `arXiv:1709.03539`): `.src` grepped, `0` relevant hits (`content/intro.tex:7` generic intro only).
  3. `10.1016/j.ic.2019.104500` — Winter & Zimmermann, *"Finite-state strategies in delay games"* (*Information and Computation* 2020, full version `arXiv:1704.08887`): `.src` grepped, `0` relevant hits (`content/intro.tex:10` generic uniformization intro only).
  4. `10.1109/lics.2017.8005125` — Zimmermann, *"Games with costs and delays"* (*LICS 2017*, `arXiv:1701.02168`): `.src` grepped, `0` relevant hits (`intro.tex:5`/`conc.tex:5` unrelated).
- **Additional arXiv `.src` follow-ups grepped** (`i.o.|omnipotent|lexicograph|skip\(|uniform.*win|1504\.02627`):
  - `2305.19985` (*On the Existence of Reactive Strategies Resilient to Delay*): `main.tex:1418` ("draw a random choice uniformly") — unrelated.
  - `1509.07495` (max-regular delay games): `0` relevant hits.
  - `1602.05045` (delay games with LTL/lower bounds): `0` relevant hits.
  - `2010.11706` (prompt delay games / complexity): `0` relevant hits.
  - `2203.03404`: `0` hits.
- **Web searches (`search_web`):**
  - `"1504.02627" OR "Klein" "Zimmermann" "delay" "omnipotent" OR "i.o.t." OR "uniformization"` → only summarizes `1504.02627` itself; no resolution reported.
  - `"infinitely often" "transducer" OR "i.o.t." "h.t." "delay" "Zimmermann"` → no resolution reported.
  - `"continuous" "uniformization" "delay" "Zimmermann" "Klein" "conjecture"` → no resolution reported.
  - `"What are Strategies in Delay Games" "Martin Zimmermann" "habilitation" OR "survey" OR "journal" OR "LMCS" OR "Inf. Comput."` → no journal version / resolution of Conjecture 15 surfaced.

## Near Misses

- None resolving Conjecture `\ref{conj}` / Conjecture 15 or collapsing `i.o.t.` = `h.t.`. All `.src`-checked Zimmermann / Winter / Fränzle papers treat fixed-delay, finite-state, bounded-lookahead, prompt, cost, or resilience variants, not omnipotent `i.o.t.` vs `h.t.` strategies.

## Disclosed Residuals

- **Blank `OCv2` records:** 2 of the 6 `OCv2` citations (dated `2019` and `2025`) carry no DOI/metadata in `OCv2` and could not be resolved without OA/S2.
- **Rate-limited / gated APIs (not bypassed):** `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (unavailable/anti-bot — skipped), unauthenticated GitHub code search (`401`).
- **Timeouts / broad tails:** `DataCite` timed out on both `1504.02627` and `"i.o.-uniform"`; `Zenodo` `"delay games" "i.o."` returned `19549` fuzzy hits (unexpanded); `Crossref` returned `404` on `10.4230/LIPIcs.CSL.2015.519`.
- **Uninspected offline/non-arXiv texts:** Martin Zimmermann's habilitation thesis or any non-arXiv survey / lecture notes / journal proceedings citing *CSL 2015* without an arXiv preprint.
- **Note for `TARGET.md`:** In the published *CSL 2015* VoR PDF (LIPIcs 41, p. 532), `charac.tex` `\ref{conj}` is numbered **Conjecture 15** (still verbatim open).
