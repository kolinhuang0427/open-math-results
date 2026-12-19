# Gate 2 Novelty Receipt — `km-1401.1225-semiantichain-pv`

- **Timestamp (UTC):** `2026-12-13T16:04Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1243`: **ZERO prior `NP`-completeness or `P`-time resolutions of `α(G_P □ G_Q)` or deciding Saks–West duality `α = θ`** found across *CSR 2012* `10.1007/978-3-642-30642-6_5` [`CR=1, OC=1, S2=1` -> `1401.1225`], ***Order* 33:29–38 (2016) `10.1007/s11083-015-9348-x` [`CR=0, OC=0, S2=0`!]**, **`the-omega-institute/trureturing` [`bosek2016semiantichains.md` inspected directly -> separate `d`-decomp problem!]**, untruncated `origin/main` & `RESULTS.md`, `hexagonmath` [`3,687`], `isitsolved`, **zero-429 live GH code & issue checks (`0/0/0`)**, and web search!)
- **Exact statement checked:** Bartłomiej Bosek, Stefan Felsner, Kolja Knauer, & Grzegorz Matecki, *On the Duality of Semiantichains and Unichain Coverings*, `arXiv:1401.1225v1` (Jan 6, 2014) / *CSR 2012* (`LNCS 7353:43–51`, `doi:10.1007/978-3-642-30642-6_5`) / *Order* **33**:29–38 (2016, `doi:10.1007/s11083-015-9348-x`), §4.2 Open Problems (`full-semi-uni-arxiv.tex` L789–794): **(1) computing `α(G_P □ G_Q)` is `NP`-complete even for fixed height-3 weak order `P = W_{3,2,1}` and height-2 `Q`, and (2) deciding `α(G_P □ G_Q) = θ(G_P □ G_Q)` is `NP`-complete even for fixed height-4 weak order `P = W_{4,3,2,1}` and height-4 `Q`**. *(General `θ(G_P □ G_Q)`, fixed `Q = V`, and `d`-decomposability induced-exclusion characterization [`L783–787`] explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`16:00Z`), `hexagonmath/works.json` (`3,687`, `0`), & `isitsolved` (`0`):** `0` hits.
2. **Exhaustive Citation Tracking (ALL 3 identifiers — `200 OK`!):**
   - `10.1007/978-3-642-30642-6_5` (*CSR 2012*): `CR=1, OC=1, S2=1` (sole citer is `arXiv:1401.1225` / *Order* 2016 itself!).
   - **`10.1007/s11083-015-9348-x` (*Order* 33:29–38, 2016): `CR=0, OC=0, S2=0`!**
3. **Live GitHub Code & Issue/PR Searches (`16:01Z–16:03Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1401.1225"`: **`0`**!
   - `"semiantichain" "NP-complete"`: `2` (`davidar/dblp.yaml:journals/order.{bib,yaml}` only!).
   - `"1401.1225" is:issue` / `is:pr`: **`0 / 0`**!
   - **`the-omega-institute/trureturing`** (`Library/Algebra/bosek2016semiantichains.md` & `Blueprint/D5/S3/Combinatorics/Poset/BosekFelsnerDDecomposition.md` inspected directly): addresses the **separate** `d`-decomposability induced-subposet problem (`L783–787`), NOT `α`/`θ`/Saks–West complexity!
4. **Web Search (`google_search`, `16:01Z`):** 3 queries -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1401.1225` hit transient `429` at `16:01Z` (already checked `0` in Gate 1 + `S2 Order15=0` + `CR Order15=0` + `OC Order15=0`).
- Springer-paywalled *Order* **33** final PDF (vs. verbatim `1401.1225v1`), remaining non-top-10 hits of `"1401.1225"` (`162` numeric/LAMMPS/AeroPointNet hits), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
