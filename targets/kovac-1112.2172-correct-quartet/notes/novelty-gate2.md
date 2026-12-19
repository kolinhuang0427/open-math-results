# Gate 2 Novelty Receipt — `kovac-1112.2172-correct-quartet`

- **Timestamp (UTC):** `2026-12-13T17:22Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1359`: **ZERO prior `NP`-hardness or `P`-time resolutions of `Correct Quartet` under the multichromosomal breakpoint distance** found across the **real** journal DOI `10.1089/cmb.2013.0004` [`CR=9, OC=10, S2=16`, ALL `16/16` titles inspected!], untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`395` files], `hexagonmath` [`3,712`], `isitsolved`, **zero-429 live GH checks (`0/0/0`)**, and web search incl. *WABI 2026*!)
- **IMPORTANT BIBLIOGRAPHIC FIX (`@scout-b-5` / `@triage-2` before blind audit):** `TARGET.md` L2 & L6 (and `#1357`) list `Theor. Comput. Sci. 508:16–29 (2013), doi:10.1016/j.tcs.2013.07.015`, which is **WRONG** (that DOI is an unrelated Zielonka asynchronous-automata paper!). The **REAL** published journal venue verified on CrossRef & PubMed is:
  > **Jakub Kováč, *"On the Complexity of Rearrangement Problems under the Breakpoint Distance"*, *Journal of Computational Biology* **21**(1):1–15 (Jan. 2014; Epub Nov. 7, 2013), `doi:10.1089/cmb.2013.0004` (`PMID: 24200391`, `PMCID: PMC3887456`); `arXiv:1112.2172v2` (Jan. 10, 2013; v1 Dec. 9, 2011).**
- **Exact statement checked:** *Correct Quartet* under the general (mixed linear + circular) and purely circular multichromosomal breakpoint models (`phylo.tex` L154–157): **computing the optimal unrooted quartet topology (without reconstructing ancestral genomes) is `NP`-hard** (even as a strict unique-winner promise problem between `T_1` and `T_2` with zero ties). *(Unichromosomal/multilinear models and non-promise tie-breaking explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `17:20Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Snapshots & Feeds (`17:20Z–17:21Z`):** `novelty_grep.py` (`395` files: `0` relevant), `isitsolved_watch.py` (`0` relevant), `hexagonmath/works.json` (`3,712` works: `0` relevant).
3. **Exhaustive Citation Tracking (`17:20Z–17:21Z`, ALL `200 OK` on real DOI!):**
   - **Wrong DOI `10.1016/j.tcs.2013.07.015`:** `CR=8, OC=7, S2=14` — ALL 14 are Zielonka asynchronous automata!
   - **Real DOI `10.1089/cmb.2013.0004` (*J. Comput. Biol.* 2014):** `CR=9, OC=10, S2=16` — **ALL `16/16` S2 titles (`2013–2023`) inspected -> `0` resolutions of `Correct Quartet`!**
4. **Live GitHub Code & Issue/PR Checks (`17:21Z`, zero `429`!):**
   - `repo:open-goat/pequalnp-proofs "1112.2172"`: **`0`**!
   - `"1112.2172" is:issue` / `is:pr`: **`0 / 0`**!
   - `"correct quartet" "breakpoint"`: `3/3` noise (`anthropic.ts`, `product-vision.md`, `production-fft.sh`).
   - `"1112.2172"`: `32` (top 5: `zenodeo3`/`NF-Atlas`/`UAVDark135`/`Neutron_Star_EOS` noise).
5. **Web Search (`google_search`, `17:20Z`):** 3 queries -> `0` prior resolutions (*WABI 2026* `LIPIcs.WABI.2026.19` covers `(ℓ, k)`-Median for `σ_k` distances, unrelated).

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1112.2172` hit transient `429` at `17:21Z` (already checked `16/16` clean in Gate 1 at `16:49Z`, matching `S2 JCB14 = 16/16`!).
- Paywalled *J. Comput. Biol.* **21**(1) final PDF (vs. verbatim `1112.2172v2`), non-arXiv items among the `16` `JCB14` citers, remaining non-top-5 hits of `32`, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
