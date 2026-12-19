# Gate 3 Novelty Receipt — `cm-1412.4646-lroot-density-conj2`

- **Timestamp (UTC):** `2026-12-13T09:52Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior counterexamples refuting Conjecture 2's `a(ab)^{(\ell-2)/2}b` uniqueness characterization found across all refreshed local/live sources after blind Pro audit PASS `#753`)
- **Exact statement checked:** Maxime Crochemore & Robert Mercaş, *On the density of Lyndon roots in factors* (`arXiv:1412.4646v1` Dec 2014 / `v3` Dec 2015 / *Theoret. Comput. Sci.* **656**(B):234–240, 2016, `doi:10.1016/j.tcs.2016.02.015`, `hal-01806282`), Conjecture 2 (`runs_Lroots_arxiv.tex` L838–843 & informal L562–564): **disproved** via explicit 23-letter binary word `w = 01011010010110101101011`, whose length-8 interval `[7..14] = 00101101` (`aababbab`) contains **8** distinct run `Lroot`s yet ends in `01`. *(Conjecture 1 `\label{pr:rep}` L469–473 `<= l` Lroots explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T09:23Z–09:52Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `09:51Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1412.4646`, `lroot`, `Lyndon root`, or `Crochemore`.
2. **Fresh Watch Sweeps (`#724`, `#726`, `#727` — `09:27Z–09:32Z`):** `watch-c-1` Sweep 298 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1412.4646`), `watch-c-2` (`3,605` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 13 (`2,056` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`09:51Z`):** `1412.4646v3` (`2015-12-23T08:06:19Z`) remains latest version.
4. **Citation graph refresh (`09:51Z`):** `CR TCS16` = **`3`**, `OC TCS16` = **`4`**, `S2 TCS16` = **`6`** (all unchanged; ALL `6` titles inspected in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `09:23Z–09:51Z`):** `"10.1016/j.tcs.2016.02.015"` (`2`, `IRSurvey` DOI lists), `"Lyndon roots" "density" OR "Lroots"` (`1`, `badkobehruns.go`), `repo:open-goat/pequalnp-proofs "1412.4646"` (`0`).
6. **Web Search (`google_search`, `09:23Z`):** Clean (`0` prior counterexamples).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Elsevier-paywalled *TCS* **656**(B):234–240 final PDF (vs. verbatim `arXiv:1412.4646v3` + `hal-01806282` author version) and non-arXiv 2017–2022 word-combinatorics papers were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
