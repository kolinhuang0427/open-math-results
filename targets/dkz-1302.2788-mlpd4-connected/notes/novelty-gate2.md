# Gate 2 Novelty Receipt — `dkz-1302.2788-mlpd4-connected`

- **Timestamp (UTC):** `2026-12-13T12:11Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#983`: **ZERO prior `NP`-completeness or `P`-time resolutions of connected-graph `MLPD_4` / `LCPD_4`** found across `arXiv:1302.2788v1` [`S2=11`], *JCSS* **81**(8):1715–1747 (2015, **`doi:10.1016/j.jcss.2015.06.011`**, `CR=4, OC=4, S2=11`), `1802.05501` HTML scan, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,641`], `isitsolved`, `novelty_grep.py` [`335`], and web search!)
- **Exact statement checked:** Dariusz Dereniowski, Wieslaw Kubiak, & Yori Zwols, *Minimum length path decompositions*, `arXiv:1302.2788v1` (Feb 12, 2013) / *J. Comput. Syst. Sci.* **81**(8):1715–1747 (2015, `doi:10.1016/j.jcss.2015.06.011`), §Conclusions and open problems (`PATH.tex` L267): **minimum-length path decomposition of width `k = 4` for connected simple graphs (`LCPD_4` / `MLPD_4`) is strongly `NP`-complete**, completing the full fixed-`k` dichotomy for connected graphs (`k <= 3` in `P`, `k >= 4` strongly `NP`-complete). *(Low-degree `P` algorithms for `k <= 3`, approximations/trade-offs, and `2`-connected graphs explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`12:09Z`), `novelty_grep.py` (`335` files; only `sweep302` `0/0` log), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,641` works):** `0` relevant hits (`RESULTS.md:4885` is *Edge Blocking* `0802.3513`; `:7953` is *rooted product search* `TR96-044`).
2. **Exhaustive Citation Tracking (`1302.2788` & *JCSS* 2015 `10.1016/j.jcss.2015.06.011`):**
   - `CR JCSS15`: **`4`**, `OC JCSS15`: **`4`**, `S2 JCSS15`: **`11`**, `S2 ARXIV:1302.2788`: **`11`** — ALL 11 titles inspected!
   - **Full-text HTML scan of `1802.05501`** (*Finding small-width connected path decompositions in polynomial time*, `103,723` chars): `width 4|k=4: 0, 1302.2788: 0, NP-complete: 0` (confirms it studies connected path decompositions, NOT connected-graph `MLPD_4`).
   - Remaining 10 citers (incl. `1802.09620` width-vs-fill tradeoffs, `1601.02415` / Nov 2026 RG `386811811` subexponential `2^{O(n/log n)}` for general `k >= 4`, *Size-Constrained Tree Decompositions* 2014, *Network Decontamination* 2019): none settle connected `MLPD_4`.
3. **Web Search (`google_search`, `12:09Z`):** 3 queries covering `minimum length path decomposition width 4 connected`, `1302.2788 Dereniowski Kubiak Zwols`, `386811811 LCPD width 4` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` returned secondary `429` (`retry in ~54s`) at `12:10Z`; re-run `"1302.2788"`, `"minimum length path decomposition" "width 4"`, and `repo:open-goat/pequalnp-proofs "1302.2788"` at Gate 3 (`watch-c-1` Sweep 302 already checked live `search/issues = 0/0`).
- Elsevier-paywalled *JCSS* **81** final PDF (vs. verbatim `1302.2788v1`), non-arXiv items among the `11` S2 citers (e.g., *Size-Constrained Tree Decompositions* 2014, 2014–2015 theses), `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
