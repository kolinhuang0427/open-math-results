# Gate 2 Novelty Receipt — `dmn-1405.3865-pw-pairs-kernel`

- **Timestamp (UTC):** `2026-12-13T11:37Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#932`: **ZERO prior polynomial kernels for `Possible Winner` parameterized by total incomparable pairs `s`** found across `arXiv:1405.3865v2` [`S2=26`], *TCS* 2016 **`doi:10.1016/j.tcs.2015.12.023`** [`CR=14, OC=15, S2=26`], **`4/4` full-text arXiv HTML scans (incl. 811 KB Dey PhD thesis `1703.08041`)**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,640`], `isitsolved`, `novelty_grep.py` [`328`], and web search!)
- **Exact statement checked:** Palash Dey, Neeldhara Misra, & Y. Narahari, *Kernelization Complexity of Possible Winner and Coalitional Manipulation Problems in Voting*, `arXiv:1405.3865v2` (Feb 15, 2015) / *AAMAS 2015* / *Theor. Comput. Sci.* (2016, `doi:10.1016/j.tcs.2015.12.023`), §Conclusion and Future Work (L886–891): **polynomial kernels for `Possible Winner` parameterized by total incomparable pairs `s`** across all polynomial-weight uniform scoring rules (incl. `Borda`, `k-approval`, `k-veto`, `Plurality`, `Veto`), `Copeland^alpha`, `Maximin`, and `Bucklin`. *(`Ranked Pairs`, super-polynomial-bit weights, direct reduction-rule kernels, and optimal polynomial degree explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`11:34Z`), `novelty_grep.py` (`0/328`), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,640` works):** `0` relevant hits (`RESULTS.md:2675` is `tiwari-2611.24918-r1` infinite energy puzzles).
2. **Exhaustive Citation Tracking (`1405.3865` & *TCS* 2016 `10.1016/j.tcs.2015.12.023`):**
   - `S2 ARXIV:1405.3865`: **`26` works**; `CR TCS16`: **`14`**, `OC TCS16`: **`15`**, `S2 DOI:10.1016/j.tcs.2015.12.023`: **`26` works** — ALL 26 titles inspected!
   - **Full-text HTML scanned (`4` highest-risk arXiv citers):**
     - **`1610.08407`** (*On the Exact Amount of Missing Information that Makes Finding Possible Winners Hard*): `0` kernel results by total `s` (per-vote missing-pair NP-completeness thresholds only).
     - **`1604.04111`** (*Lossy kernelization*): `incomparable pair: 0, 1405.3865: 0`.
     - **`2002.12510`** (*The Complexity of Possible Winners on Partial Chains*): `incomparable pair: 0, 1405.3865: 0`.
     - **`1703.08041`** (*Resolving the Complexity of Some Fundamental Problems in ComSoc*, Palash Dey PhD thesis, 811 KB): `1405.3865: 0`, only 1 mention of "incomparable pairs" (score gap proof, no kernel).
3. **Web Search (`google_search`, `11:34Z`):** 2 queries covering `Possible Winner kernel incomparable/missing/unspecified pairs`, `1405.3865 / tcs.2015.12.023 / Dey Misra Narahari` -> `0` prior polynomial kernels (`phd-dey.pdf` TOC confirms no kernel chapter by `s`).

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` was in secondary `429` cooldown (`~1317s` from `11:34Z`); re-run `"1405.3865"` and `repo:open-goat/pequalnp-proofs "1405.3865"` at Gate 3 (Gate 1 already got `search/issues = 0`).
- `arxiv_fetch.py` returned no stdout for `1405.3865` (verified `1405.3865v2` `2015-02-15` locally); Elsevier-paywalled *TCS* 2016 final PDF (vs. verbatim `1405.3865v2`) and non-arXiv items among the `26` S2 citers (e.g., *2021 Classifying PW on Partial Chains*, *2019 Protecting Elections*) were not read cover-to-cover.
- `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
