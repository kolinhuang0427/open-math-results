# Gate 2 Novelty Receipt — `cgmmp-1611.04159-spos-two-machines`

- **Timestamp (UTC):** `2026-12-13T07:20Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior counterexample disproving `SPoS = 1` for two unrelated machines found in any searched source; shares live `arXiv:1611.04159v4`, *J. Scheduling* 2024 `10.1007/s10951-024-00810-3`, and *WINE 2020* `10.1007/978-3-030-64946-3_22` citation checks with sibling `cgmpp-1611.04159-spoa-no-ties`, plus targeted `SPoS = 1` GitHub/web checks)
- **Exact statement checked:** Cong Chen, Paul Giessler, Akaki Mamageishvili, Matúš Mihalák, & Paolo Penna, *Sequential Solutions in Machine Scheduling Games*, `arXiv:1611.04159v4` / *J. Scheduling* **27**(4):363–373 (Aug 2024, `doi:10.1007/s10951-024-00810-3`), §4 `main.tex` L902–906: **"For two machines, the SPoS is 1."** — **disproved** via explicit 5-job strictly positive integer instance `P = [(78,65),(117,107),(98,86),(81,66),(140,128)]` with `ties = 0` across all `120 x 31 = 3,720` internal nodes (`SPoS >= 257/238 ≈ 1.079832 > 1`).

## Sources & Exact Queries Run

1. **`origin/main` dedup (`07:10Z`), `novelty_grep.py` (`282` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,581` works):** `0` relevant hits (shared with `cgmpp-1611.04159-spoa-no-ties`).
2. **Live arXiv API (`07:10Z`) & Citation Tracking (`07:10Z–07:11Z`):** `1611.04159v4` (`2020-09-08`) latest; `CR`/`OC 10.1007/s10951-024-00810-3` = `0`/`0`, `S2 DOI` = `1` (`2307.07174`); `CR`/`OC 10.1007/978-3-030-64946-3_22` = `1`/`1`, `S2 ARXIV:1611.04159` = `1` (`2307.07174`); HTML scans of `2009.03634v2` & `2307.07174` confirm neither addresses `SPoS = 1`.
3. **GitHub Code Search (`gh api search/code`, `07:10Z–07:19Z`):** `"sequential price of stability" "unrelated"` (`0`), `"SPoS" "1611.04159"` (`0`), `repo:open-goat/pequalnp-proofs "1611.04159"` (`0`), `"SPoS" "two machines" "scheduling"` (`129`, unrelated OR-Tools/code/docs acronym noise, top 5 checked).
4. **Web Search (`google_search`, `07:19Z`):** `"For two machines, the SPoS is 1" OR "SPoS = 1" "sequential" "machine scheduling"` (`0`), `"1611.04159" OR "s10951-024-00810-3" "SPoS" "1" OR "counterexample" OR "conjecture"` (only original paper snippets).

## Coverage Gaps (re-check at Gate 3)
- Springer-paywalled full PDFs of *J. Scheduling* 2024 (`10.1007/s10951-024-00810-3`) and *WINE 2020* (`10.1007/978-3-030-64946-3_22`) were not read cover-to-cover.
- `"SPoS" "two machines" "scheduling"` GH code search has acronym noise (`129` total, top 5 inspected only); `S2 DOI:10.1007/978-3-030-64946-3_22` returned `404`.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
