# Gate 3 Novelty Receipt — `dfm-2210.07030-natural-reducibility`

- **Timestamp (UTC):** `2026-12-13T07:03Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness proofs or polynomial-time algorithms found across all refreshed local/live sources after blind Pro audit PASS `#452`)
- **Exact statement checked:** Alberto Dennunzio, Enrico Formenti, & Luciano Margara, *Hard to Detect Factors of Univariate Integer Polynomials*, `arXiv:2210.07030v1` / *Mathematics* **11**(16):3602 (2023, `doi:10.3390/math11163602`), §4.1 Q7 (`natural-reducibility`, equiv. `N-POLY-RED` in Margara `arXiv:2208.00458v3` / *DMTCS* 24(2), `doi:10.46298/dmtcs.9877`) and §4.2 Q8 (`factor-with-specific-coefficients`, fixed `m >= 1`): **both `NP`-complete under standard binary-coefficient encoding** (NOT claiming strong `NP`-completeness or unary `MULTISET-RED`).

## Fresh Gate 3 Checks Run (`2026-12-13T06:27Z–07:03Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:02Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` (`arvind-1501.00671` is Boolean `{0,1}[x]` `SET-RED`, distinct from `N[x]` `N-POLY-RED`).
2. **Fresh Watch Sweeps (`#433`, `#444`, `#445` — `06:46Z–06:56Z`):** `watch-c-1` Sweep 293 (`29/30` GitHub repos OK + live `search/issues` `0/0` on `2210.07030`), `watch-c-2` (`3,581` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 8 (`1,945` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:02Z`):** `2210.07030v1` (`2022-10-13`) and `2208.00458v3` (`2022-10-28`, `10.46298/dmtcs.9877`) remain latest versions.
4. **Citation graph refresh (`07:02Z`):** `OC math11163602` = **`0`**, `CR math11163602` = **`0`**, `S2 2210.07030` = **`0`**, `CR dmtcs.9877` = **`0`**, `OC dmtcs.9877` = **`0`** (all zero citations!).
5. **GitHub Code Search (`gh api search/code`, `06:27Z–07:02Z`):** `"2210.07030" "NP-complete"` (`1`: `GDMC2024/cs.CC-2022.json`), `"N-POLY-RED" "NP-complete"` (`1`: `dabi-team/someData:.../2208.00458.txt`), `"math11163602"` (`0`), `"natural-reducibility"` (`0`), `"factor-with-specific-coefficients"` (`0`), `repo:openai/math "MULTISET-RED"` (`0`).
6. **Fresh Web Search (`google_search`, `07:02Z`):** `"Hard to Detect Factors of Univariate Integer Polynomials" OR "natural-reducibility" 2023..2026` -> `0` results.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `open-goat/pequalnp-proofs` / `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
