# Gate 3 Novelty Receipt — `bw-1412.4247-majority-val21`

- **Timestamp (UTC):** `2026-12-13T07:02Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs or disproofs of Mark Wildon's Conjecture 8.3 found across all refreshed local/live sources after blind Pro audit PASS `#450`)
- **Exact statement checked:** Mark Wildon, *Searching for knights and spies: a majority/minority game*, `arXiv:1412.4247v1` (Dec 2014; revised May 7, 2016 `MinorityGame23.pdf`), §8.2 Conjecture 8.3 (`conj:val21`, L1467–1469): **`V_1({2^a, 1^{2k-2a-1}}) = B(k-1) + 1` for all integers `k >= 1` and `0 <= a < k`** (rendering Corollary 8.4 unconditional).

## Fresh Gate 3 Checks Run (`2026-12-13T06:37Z–07:02Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:01Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1412.4247`, `wildon`, `majority-val21`, or `conj:val21`.
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues`), `watch-c-2` (`3,581`-work `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs, incl. `zianyan233/research-papers` 81 repos & `open-goat/pequalnp-proofs` metadata): **`0` collisions**.
3. **Direct `hexagonmath/works.json` & `isitsolved_watch.py` (`06:38Z`):** `0` hits.
4. **Live arXiv API (`07:01Z`):** `1412.4247v1` (`2014-12-13T15:35:53Z`) remains latest version (unpublished on arXiv, no DOI).
5. **GitHub Code Search (`gh api search/code`, `06:38Z–07:01Z`):** `"conj:val21"` (`0`), `"1412.4247" "Conjecture 8.3"` (`0`), `repo:open-goat/pequalnp-proofs "1412.4247"` (`0`), `"1412.4247" Wildon` (`0`), `"MinorityGame" Wildon` (`0`).
6. **Fresh Web Search (`google_search`, `06:39Z–07:01Z`):** `"Mark Wildon" "Conjecture 8.3" OR "V_1" "majority" "2015..2026"` (`0`), `"1402.5913" "Britnell" "Wildon" "2-adic" OR "majority" "conjecture"` (`0`), plus recent citer `2609.26995v1` (background only).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- **`S2 ARXIV:1412.4247/citations` and `S2 ARXIV:1402.5913/citations` both returned HTTP `429`** (shared-IP rate limit), and OpenAlex remained rate-limited; retry S2 if unblocked later.
- Non-indexed papers, `pequalnp.com` SPA internals (API search of `open-goat/pequalnp-proofs` returned `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
