# Gate 2 Novelty Receipt — `fawzi-1407.4095-prob9.1`

- **Timestamp (UTC):** `2026-12-13T07:46Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit requested in `#542`: **ZERO prior resolutions** of §9.1 `rank_psd^R(A) = 4` / non-`S_+^3`-liftability of `B^4` / `rank_psd^C(A) = 3` found across ALL **`113` S2 citers**, **`22` full-text arXiv HTML scans** [incl. `2611.40370` verbatim], `CR`/`OC` `74`, `origin/main`, `hexagonmath` [`3,592`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and `8` targeted web queries!)
- **Exact statement checked:** Hamza Fawzi, João Gouveia, Pablo A. Parrilo, Richard Z. Robinson, & Rekha R. Thomas, *Positive semidefinite rank*, `arXiv:1407.4095v1` / *Math. Program.* **153**(1):133–177 (2015, `doi:10.1007/s10107-015-0922-1`), §9.1 (`open_questions.tex` L5–18): exact real symmetric PSD rank of the `10 x 10` intersection matrix `A_{I,J} = |I cap J|` (`|I|=2, |J|=3` in `[5]`) — proved **`rank_psd^R(A) = 4`** (no `S_+^3`-lift of `B^4` / 3-sphere), plus bonus remark **`rank_psd^C(A) = 3 < 4`**. *(General-`n` `A(n)` and Johnson-scheme problems in L21–32 are excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` dedup (`07:42Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `fawzi`, `1407.4095`, `psd-rank`, `s10107-015-0922-1`, or `positive semidefinite rank`.
2. **`novelty_grep.py` (`288` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,592` works, `07:42Z`):** `0` relevant hits (`isitsolved` `IIS-C-0423` is OpenAI's exponential PSD rank of positively shifted matching matrices, distinct; `hexagonmath` `0` hits; `eccc` `TR26` hit is CSP `LRS15` lower bound, distinct; `toqito #646` is a 2024 feature request).
3. **Live arXiv API (`07:42Z`):** `1407.4095v1` (`2014-07-15T18:56:01Z`, `doi:10.1007/s10107-015-0922-1`) and `2611.40370v1` (`2026-11-30`) remain latest versions.
4. **Exhaustive Citation Tracking (`10.1007/s10107-015-0922-1`):**
   - `CR MP15`: **`74`**, `OC MP15`: **`74`**, `S2 DOI:10.1007/s10107-015-0922-1/citations`: **`113` works** — **ALL `113` titles inspected (`1..113`)!**
   - **Full-text HTML scanned (`22` highest-risk arXiv citers, 71 KB – 2.96 MB each):**
     `2612.02300`, `2611.40370`, `2611.24237`, `2610.04498`, `2607.04875`, `2604.23869`, `2603.19976`, `2410.18891`, `2302.09994`, `2110.08158` (*Complex psd-minimal polytopes*), `2002.09788`, `1803.08079` (*Spectrahedral lifts*), `1708.01573`, `1705.06996`, `1704.06507`, `1607.08097`, `1512.08766` (*Nested spectrahedra*), `1506.07699`, `1506.00187` (*4D polytopes of min PSD rank*), `1409.4379`, `1407.4308` (*Some upper and lower bounds on PSD-rank*), `1404.4864` (*Rational vs real PSD rank*):
     - **ALL `22/22` gave `0` hits** for `rectified`, `5-cell`, `3-sphere`, `Section 9.1`, `10x10`, and `intersection matrix`!
     - Verbatim check of **`2611.40370v1`**: cites `1407.4095` exactly once (`§12.1`, Problem `12.92` only — does NOT touch §9.1!).
   - Remaining 91 titles (quantum correlations, Hadamard/tensor factorizations, sum-of-squares circuits, `∃R`-completeness, cpsd-rank, phase retrieval, Toeplitz/Hankel completions, algorithms): none address §9.1 or `B^4` non-`S_+^3`-liftability.
5. **GitHub Code Search (`gh api search/code`, `07:42Z`):**
   - `"1407.4095"` (`14`: inspected `Eetutsu/PSD-rank-upper-and-lower-bounds` — heuristic scripts + refs only; `toqito`, `agon-artifacts`).
   - `"s10107-015-0922-1"` (`17`: inspected `SECQUOIA/agent-swarm-research` conic-lift audit & `tamnd/arxiv` bib — unrelated).
   - `"psd rank" "10 x 10" OR "10x10"` (`0`); `repo:open-goat/pequalnp-proofs "1407.4095"` (`0`); `repo:openai/math "psd rank"` (`7`, matching-matrix PSD rank only).
   - `"real" "complex" "psd rank" "3" "4"` (`454`, broad term noise — top 5 checked: W33, `openai/math` matching PSD, DFT-HC, NLA PR).
6. **Targeted Web Searches (`8` queries, `google_search`, `07:42Z`):** Covered `1407.4095`/`s10107-015-0922-1` + `9.1`/`10x10`, `real`/`complex` `psd rank` `3`/`4` (Fawzi/Gouveia/Parrilo/Shitov), `Euclidean ball`/`B^4`/`3-sphere` `S_+^3`-lift, `rectified 5-cell`, `Fawzi–Saunderson`, `Gribling–Laurent–Varvitsiotis`, `Kubjas`, `Booth–Robeva`, `Lee–Wei`, `matrix A I J intersection psd rank` -> **`0` prior resolutions**. (Note: Lee–Wei `1407.4308` gave `4`-derangement real-vs-complex `2` vs `3` separation, NOT `10x10` `A` `3` vs `4`.)

## Coverage Gaps (re-check at Gate 3)
- Springer-paywalled *Math. Program.* **153**(1):133–177 final PDF (vs. verbatim `arXiv:1407.4095v1`) and non-arXiv items in the `113` S2 citers (e.g., *A strengthened Barvinok-Pataki bound on SDP rank* 2021, *Component-Wise Squared Factorization* 2024) were not read cover-to-cover.
- `"real" "complex" "psd rank" "3" "4"` GH code search (`454` total, top 5 inspected).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
