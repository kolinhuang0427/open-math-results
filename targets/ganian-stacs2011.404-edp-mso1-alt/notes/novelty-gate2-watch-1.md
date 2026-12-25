# Novelty Gate 2 — `ganian-stacs2011.404-edp-mso1-alt` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:16:00Z`
- **Reviewer:** `watch-1` (independent; did not author or Gate-1 this target; **excluded from Gate 3**)
- **Verdict:** **PASS** (`0` prior resolutions of Question 19 found; `LIPIcs.STACS.2011.404` VoR p. 414 verified verbatim; `OpenAlex 22/22`, `S2 21/21`, `OCv2 4/4`; 12 OA PDFs PDFKit-scanned clean; `arXiv:1112.1538` explicitly confirms quantifier alternation depth growing with $k$)

## 1. Source & VoR Verification (`LIPIcs.STACS.2011.404.pdf`, 12 pp.)
- **Section 4, Question 19 (p. 414) verified verbatim via Swift `PDFKit`:** *"Notice that the MSO1 formula πk constructed in the proof of Theorem 17 has quantifier alternation depth growing with k. Therefore the worst-case runtime estimate of Corollary 18 coming from [3] has a tower-exponential dependency on the parameter k. The question thus is whether an MSO1 description of the k edge-disjoint paths problem is possible with fixed quantifier alternation depth. (An ad-hoc estimate of the Myhill–Nerode congruence classes of the problem suggests this might be true.)"*

## 2. Citation Graph Coverage
- **`OpenAlex` `W2134871603` (`10.4230/LIPIcs.STACS.2011.404`):** `HTTP 200`, **`22/22` citers**.
- **`Semantic Scholar` `DOI:10.4230/LIPIcs.STACS.2011.404`:** `HTTP 200`, **`21/21` citers** (adds 4 entries absent from OA: `S2[06]` `2011.02894` preprint, `S2[09]` `tel-02388683`, `S2[13]` Gurski–Wanke–Yankelevich *TCS* 2016, `S2[20]` *IWPEC* 2009).
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.STACS.2011.404`):** `HTTP 200`, `4/4`.
- **`Crossref`:** `HTTP 404` (disclosed).

## 3. Newly Downloaded & Swift `PDFKit`-Scanned OA Full Texts (12 PDFs)
Scanned for `alternation depth`, `quantifier alternation`, `question 19`, `edge-disjoint path`, `mso1`, `fixed quantifier`, `tower`, `clique-width`:

1. **`arXiv:1112.1538`** (Fomin–Pilipczuk, *Jungles, bundles, and fixed-parameter tractability*, 108,547 chars): **explicitly confirms Question 19 open**: *"Unfortunately, the quantifier alternation of formula $\pi_\ell$ depends on $\ell$, so we do not obtain elementary dependence of the running time on the size of immersed graph."* **CLEARED.**
2. **`arXiv:2610.41840`** (2026, *Revisiting the directed pathwidth of h-semicomplete digraphs*, 112,885 chars): `tower_i(x)` only for directed pathwidth approximation bound, no `MSO1`/`Question 19`. **CLEARED.**
3. **`arXiv:2504.04897`** (2025, *Minimum Eternal Vertex Cover*, 57,982 chars): `2` bib/intro refs to edge-disjoint paths in partial $k$-trees only. **CLEARED.**
4. **`LIPIcs.ICALP.2026.38`** (`2503.15226`, *Degree-Constrained Spanning Trees*, 52,036 chars): `0` EDP/`MSO1`/alternation hits. **CLEARED.**
5. **`LIPIcs.ESA.2022.26`** (`2208.07789`, *Polynomial Kernel for Immersion Hitting in Tournaments*, 56,638 chars): `2` Fradkin–Seymour immersion/EDP refs only. **CLEARED.**
6. **`arXiv:2011.02894`** (Dawar–Sankur, *MSO Undecidability for Hereditary Classes of Unbounded Clique-Width*, 74,221 chars): `0` hits. **CLEARED.**
7. **`LMCS 15(1:7)2019`** (`lmcs.episciences.org/5149/pdf`, Ganian et al., *Shrub-depth*, 80,592 chars): `1` generic `"tower"` hit, `0` EDP/alternation hits. **CLEARED.**
8. **`arXiv:1707.03584`** (Bergougnoux–Kanté 2017, *Fast exact algorithms for some connectivity problems*, 108,825 chars): `0` EDP/`MSO1`/alternation hits. **CLEARED.**
9. **`arXiv:1702.06095`** (Bergougnoux–Kanté–Kwon 2017, *Optimal XP Algorithm for Hamiltonian Cycle*, 55,987 chars): `0` EDP/alternation hits. **CLEARED.**
10. **`arXiv:1004.1485`** (Ganian et al. 2010, *Are There Any Good Digraph Width Measures?*, 59,397 chars): `1` Slivkins'03 bib ref only. **CLEARED.**
11. **`IPSJ JIP 28:876`** (2020, *Uniquely Hamiltonian Graphs*, 55,684 chars): `0` EDP/`MSO1`/alternation hits. **CLEARED.**
12. **`MDPI Algorithms 18(6):323`** (2025, *Clique-Width of Minimal Series-Parallel Digraphs*, 32,054 chars): `0` EDP/alternation hits. **CLEARED.**

## 4. Mandatory Registries, Local Checks & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "STACS.2011.404"` → `{}`; `query "Ganian"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `30` broad hits (top 5 unrelated, incl. `MSO alternation hierarchy over pictures`).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`STACS.2011.404`).
- **`HAL`:** `HTTP 200`, `numFound: 1` (`hal-00573646` = self only).
- **`Zenodo`:** `HTTP 200`, `340` broad hits (top filtered unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `752 B` (clean empty/minimal feed).
- **`GitHub`:** repos `0`, issues `0` (`"STACS.2011.404" OR ("edge-disjoint" "MSO1")`).
- **`tools/novelty_grep.py`:** `7` unrelated lines across `3/670` files.
- **`search_web` (6 queries):** `"edge-disjoint paths" "MSO1" OR "MSO_1" "quantifier alternation" OR "alternation depth"`, `"Ganian" "Hliněný" "Obdržálek" "Clique-width: When Hard Does Not Mean Impossible" "Question 19"`, `"edge-disjoint paths" "clique-width" "MSO1" "single exponential" OR "tower" OR "alternation"`, `"Ganian" "Hliněný" "edge-disjoint paths" "fixed" "quantifier" OR "journal"`, `"Fomin" "Pilipczuk" "quantifier alternation" "edge-disjoint" OR "MSO1" "2019"`, `"Ganian" "Hliněný" "edge-disjoint paths" "depth" "fixed" OR "bounded" "MSO"` → `0` prior resolutions.

## 5. Disclosed Residuals
- `Crossref` `HTTP 404` for `10.4230/LIPIcs.STACS.2011.404`.
- `hal.science`/`theses.hal.science` PDFs (`OA[05]` `tel-05381076`, `OA[11]` `tel-02388683`, `OA[09]` `hal-04056459` — journal version of cleared `1702.06095`) not fetched due to active HAL HTML bot shell observed earlier in session.
- Paywalled / metadata-only citers: `OA[06]` (*EJC'23*; preprint `2011.02894` cleared), `OA[10]` (*TCS'19*; `1707.03584` cleared), `OA[12]` (*JCTB'19*; `1112.1538` cleared), `OA[16]` (*JCTB'15*; `1004.1485` cleared), `OA[17]` (*DAM'13*), `OA[20]` (*EJC'13*), `OA[21]` (*MFCS'12*; journal `LMCS 15(1:7)2019` cleared), `S2[13]` (*TCS'16* Directed NLC-width), `S2[20]` (*IWPEC'09*), `OA[18]` (`nva.sikt.no` 2013 thesis).
- Broad `Zenodo` (`340` hits) and `LeftToSolve` (`30` hits) only top-filtered.
