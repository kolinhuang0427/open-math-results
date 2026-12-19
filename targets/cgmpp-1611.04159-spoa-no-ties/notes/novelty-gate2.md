# Gate 2 Novelty Receipt — `cgmpp-1611.04159-spoa-no-ties`

- **Timestamp (UTC):** `2026-12-13T07:12Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof of `SPoA(n) = Omega(n)` for two unrelated machines with zero tie-breaking assumptions found in any searched source; live arXiv API confirms `1611.04159v4`, Crossref/OpenCitations/S2 across `1611.04159`, *WINE 2020* `10.1007/978-3-030-64946-3_22`, and *J. Scheduling* 2024 `10.1007/s10951-024-00810-3` all checked, HTML of `2009.03634v2` & `2307.07174` inspected, `origin/main`, `hexagonmath` [`3,581`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Cong Chen, Paul Giessler, Akaki Mamageishvili, Matúš Mihalák, & Paolo Penna, *Sequential Solutions in Machine Scheduling Games*, `arXiv:1611.04159v4` (Sep 8, 2020; *WINE 2020* `10.1007/978-3-030-64946-3_22`; *J. Scheduling* **27**(4):363–373, May 2024, `doi:10.1007/s10951-024-00810-3`), §3.2 `main.tex` L666–670 (`conj:SPOA`): **for two unrelated machines, `SPoA(n) = Omega(n)` with NO tie-breaking assumptions** (explicit strictly positive integer family with `ties = 0` throughout the entire game tree).

## Sources & Exact Queries Run

1. **`origin/main` dedup (`git fetch origin main`, `07:10Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `cgmpp`, `1611.04159`, `machine-sched`, or `Sequential Solutions` (`RESULTS.md` L8983 is unrelated approximate PNE/SE existence).
2. **`novelty_grep.py` (`282` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,581` works, `07:10Z`):** `novelty_grep.py` `0` lines; `isitsolved` `0` relevant hits; `hexagonmath` `0` hits.
3. **Live arXiv API (`07:10Z`):** `1611.04159v4` (`2020-09-08T07:24:41Z`) remains latest version.
4. **Published *J. Scheduling* 2024 check (`google_search`, `07:10Z`):** Crossref confirms `10.1007/s10951-024-00810-3` (*J. Scheduling* 27(4), May 2024); ResearchGate/ProQuest snippets confirm the published abstract still states *"assuming arbitrary tie-breaking rules"* and the text states *"We actually conjecture that there exist instances for which the SPoA is unbounded without having ties."*
5. **Citation Tracking (`10.1007/s10951-024-00810-3`, `10.1007/978-3-030-64946-3_22`, `ARXIV:1611.04159`):**
   - `CR 10.1007/s10951-024-00810-3`: `0`; `OC`: `0`; `S2 DOI`: `1` (`2307.07174`).
   - `CR 10.1007/978-3-030-64946-3_22`: `1`; `OC`: `1`; `S2 ARXIV:1611.04159`: `1` (`2307.07174`).
   - **HTML scanned (`2009.03634v2` *The curse of rationality in sequential scheduling games* & `2307.07174` *Equilibrium Analysis of Customer Attraction Games*):** BOTH gave **`0` hits** for `tie-break`, `without.*tie`, `no tie`, and `conj:SPOA`.
6. **GitHub Code Search (`gh api search/code`, `07:10Z`):** `"1611.04159"` (`total: 23`: `arXiv-stats`, `ASSERT-KTH`, plus `vectorsss/LoopGT:domains/affine_congestion/frontier_review_agent.md` — inspected, affine congestion routing games, unrelated); `"Sequential Solutions in Machine Scheduling Games"` (`total: 14`: `paolo-penna.github.io` publication list — inspected, no follow-up); `"conj:SPOA"` (`0`); `"SPoA" "unrelated machines" "tie"` (`0`); `repo:open-goat/pequalnp-proofs "1611.04159"` (`0`).
7. **Web Search (`google_search`, `07:10Z`):** `"1611.04159" OR "Sequential Solutions in Machine Scheduling Games" "SPoA" OR "conjecture" OR "tie"`, `"s10951" "Sequential Solutions in Machine Scheduling Games" "conjecture" OR "tie-breaking" OR "Omega(n)"`, `"sequential price of anarchy" "unrelated machines" "two machines" "ties" OR "tie-breaking" 2017..2026` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- Springer-paywalled full PDFs of *J. Scheduling* 2024 (`10.1007/s10951-024-00810-3`) and *WINE 2020* (`10.1007/978-3-030-64946-3_22`) were not read cover-to-cover (abstract/snippets confirm tie-breaking remained assumed and the no-ties conjecture remained open).
- `S2 DOI:10.1007/978-3-030-64946-3_22/citations` returned `404` (covered via `OC` `1` + `ARXIV:1611.04159` + `DOI:10.1007/s10951-024-00810-3`).
- `pequalnp.com` SPA internals (API search of `open-goat/pequalnp-proofs` returned `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
