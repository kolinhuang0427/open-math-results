# Gate 3 Novelty Receipt — `ffk-1603.00329-t3r2-3tr`

- **Timestamp (UTC):** `2026-12-13T10:59Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs or disproofs of `Conjecture Ct3r2` / `Conjecture 8.4` found across all refreshed local/live sources after blind Pro v2 re-audit PASS `#870` and sibling PR `#2663` clearance `#782`)
- **Exact statement checked:** Josep Freixas, Marc Freixas, & Sascha Kurz, *Characterization of threshold functions: state of the art, some new contributions and open problems*, `arXiv:1603.00329v1` (Mar 1, 2016) / `v2` (Mar 17, 2017) / *Theory and Decision* (2017, **`doi:10.1007/s11238-017-9606-z`**), §8 `Conjecture~\ref{Ct3r2}` (= `Conjecture 8.4` in `v2`) & `Lemma~\ref{Lt3r2}` (= `Lemma 8.3` in `v2`): **all `3`-trade robust complete simple games with `t = 3, r = 2` are weighted, and the `2`-TR non-`3`-TR games are exactly `M_1 union M_2`**. *(General `r >= 3` or `t >= 4` questions at L1545–1553 explicitly excluded.)*

## Sibling Near-Miss Cleared (`#770` / `#782`)
- **`Okidoki9903/unsolved-science` open PR `#2663` (`ARXC-30163`, `2026-11-30T18:56:42Z`, unmerged):** Audited in full (`59,436`-byte diff) by `audit-b-1` (`notes/audit-contest-ruling.md`, `#782`) -> **`CLEAR (NEAR MISS — ZERO OVERLAP)`**. Contains `0` hits for `Ct3r2`, `Lt3r2`, `8.3`, `8.4`, `2-trade`, `(3,3,5)`, or `Conjecture`; proves only `m >= 3, t >= m + 1` (`G_4` at `t=4, r=3`) separation plus a `t = 3` hyperplane-slice theorem, explicitly leaving general `t = 3` and general `r = 2` open. `CONTESTED.md` cleared.

## Fresh Gate 3 Checks Run (`2026-12-13T10:57Z–10:59Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `10:57Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1603.00329`, `ffk-`, `Freixas`, `Sascha Kurz`, `complete simple game`, or `shift-minimal`.
2. **`hexagonmath/works.json` (`3,605` works, `10:57Z`):** `0` hits.
3. **Fresh Watch Sweeps (`#818`, `#821`, `#822` — `10:26Z–10:28Z`; `10:55Z` sweeps in progress):** `0` other collisions across `31/31` repos and `2,106` `WATCHLIST.md` URLs.
4. **Citation graph refresh (`10:57Z`):** `CR TD17` = **`14`**, `OC TD17` = **`14`**, `S2 TD17` = **`17`** (all unchanged since Gate 2; ALL `17` S2 titles + **`4/4` HTML scans incl. `2610.08968` Oct 2026** verified `0/0/0/0` in Gate 2!).
5. **Prior Gate 2 Checks (`09:28Z–09:30Z`):** `1603.00329v2` (`2017-03-17`) verified retaining `Conjecture 8.4` / `Lemma 8.3` verbatim; GH code search `"1603.00329"` (`29` noise), `"complete simple games" "3-trade" OR "trade robust" "t = 3"` (`1` `00329.txt`), `repo:open-goat/pequalnp-proofs "1603.00329"` (`0`); web search `0`.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `gh api search/code` returned secondary rate-limit HTTP `429` (`retry after ~529s`) during the `10:57Z` refresh (covered by `09:29Z` GH code search + `watch-c-1` Sweep 300 live `search/issues` at `10:26Z` + `#782` PR `#2663` ruling).
- `S2 ARXIV:1603.00329/citations` returned HTTP `429` at Gate 2 (covered via `S2 DOI:10.1007/s11238-017-9606-z` = `17` + `OC` `14` + `CR` `14`); Springer-paywalled *Theory and Decision* final PDF (vs. verbatim `1603.00329v2`) and non-arXiv 2020–2023 titles were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
