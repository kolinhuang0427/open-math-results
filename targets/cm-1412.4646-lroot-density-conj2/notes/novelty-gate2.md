# Gate 2 Novelty Receipt — `cm-1412.4646-lroot-density-conj2`

- **Timestamp (UTC):** `2026-12-13T09:24Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior counterexample refuting Conjecture 2's `a(ab)^{(\ell-2)/2}b` uniqueness characterization found in any searched source; `origin/main` & `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, live arXiv `1412.4646v3`, `CR` `3`/`OC` `4`/ALL **`6` S2 citers** of *TCS* 2016 `10.1016/j.tcs.2016.02.015`, `gh api search/code`, and web search all clean)
- **Exact statement checked:** Maxime Crochemore & Robert Mercaş, *On the density of Lyndon roots in factors* (`arXiv:1412.4646v1` Dec 2014 / `v3` Dec 2015 / *Theoret. Comput. Sci.* **656**(B):234–240, 2016, `doi:10.1016/j.tcs.2016.02.015`, `hal-01806282`), Conjecture 2 (`runs_Lroots_arxiv.tex` L838–843 & informal L562–564): **disproved** via explicit 23-letter binary word `w = 01011010010110101101011`, whose length-8 interval `[7..14] = 00101101` (`aababbab`) contains **8** distinct run `Lroot`s yet ends in `01`. *(Conjecture 1 `\label{pr:rep}` L469–473 `<= l` Lroots explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:23Z`):** Only unrelated `ballantine-2408.13346` (`Merca` substring); **`0` hits** for `1412.4646`, `Lroot`, `Lyndon root`, or `Crochemore`.
2. **`novelty_grep.py` (`303` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works, `09:23Z`):** `0` relevant hits (`LocalRoot` / `2610.00469` substrings only).
3. **Live arXiv API (`09:23Z`):** `1412.4646v3` (`2015-12-23T08:06:19Z`) remains latest version.
4. **Exhaustive Citation Tracking (`10.1016/j.tcs.2016.02.015`):**
   - `CR TCS16`: **`3`**, `OC TCS16`: **`4`**, `S2 DOI:10.1016/j.tcs.2016.02.015/citations`: **`6` works** — ALL 6 titles inspected (*Some results on the possible number of periodic factors in words* 2020/2022, *The Number of Repetitions in 2D-Strings* `2006.15999`, *The Runs Theorem and Beyond* / *DLT 2018*, *Counting maximal-exponent factors in words* 2017): none refute Conjecture 2.
5. **GitHub Code Search (`gh api search/code`, `09:23Z`):** `"1412.4646"` (`120`, weekly arXiv/NMF log noise), `"Lyndon roots" "density" OR "Lroots"` (`1`, `badkobehruns.go`), `repo:open-goat/pequalnp-proofs "1412.4646"` (`0`).
6. **Web Search (`google_search`, `09:23Z`):** `"1412.4646" OR "density of Lyndon roots" "Crochemore" OR "Mercas" OR "Lroots"`, `"Lyndon roots" "factors" "runs" "counterexample" OR "conjecture" "c(cd)" OR "00101101" OR "aababbab"` -> `0` prior counterexamples.

## Coverage Gaps (re-check at Gate 3)
- Elsevier-paywalled *TCS* **656**(B):234–240 final PDF (vs. verbatim `arXiv:1412.4646v3` + `hal-01806282` author version) and non-arXiv 2017–2022 word-combinatorics papers were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
