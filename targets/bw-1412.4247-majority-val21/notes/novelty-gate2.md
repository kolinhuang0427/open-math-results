# Gate 2 Novelty Receipt — `bw-1412.4247-majority-val21`

- **Timestamp (UTC):** `2026-12-13T06:40Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior proof or disproof of Mark Wildon's Conjecture 8.3 found in any searched source; live arXiv API confirms `1412.4247v1`, recent citer `2609.26995v1` inspected verbatim, `origin/main`, `hexagonmath/works.json` [`3,574` works], `isitsolved`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Mark Wildon, *Searching for knights and spies: a majority/minority game*, `arXiv:1412.4247v1` (Dec 2014; revised May 7, 2016 `MinorityGame23.pdf`), §8.2 Conjecture 8.3 (`conj:val21`, L1467–1469): **`V_1({2^a, 1^{2k-2a-1}}) = B(k-1) + 1` for all integers `k >= 1` and `0 <= a < k`** (rendering Corollary 8.4 unconditional).

## Sources & Exact Queries Run

1. **`origin/main` dedup (`06:37Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1412.4247` or `wildon`.
2. **`hexagonmath/works.json` (`3,574` works, `06:11Z`):** `0` hits for `1412\.4247|Wildon|Saks.{0,10}Werman|majority.{0,15}game|knights and spies`.
3. **`isitsolved_watch.py` (`06:38Z`):** `1412.4247` (`counts={}`), `Wildon` (`counts={}`).
4. **Live arXiv API (`06:37Z`):** `1412.4247v1` (`2014-12-13T15:35:53Z`) remains latest version (unpublished on arXiv, no DOI).
5. **GitHub Code Search (`gh api search/code`, `06:38Z`):** `"1412.4247" Wildon` (`total: 0`), `"MinorityGame" Wildon` (`total: 0`).
6. **Web Search (`google_search`, `06:37Z–06:39Z`) & Recent Citer Inspection:**
   - `"1412.4247" OR "MinorityGame" OR "Mark Wildon" "Conjecture 8.3" OR "majority" "2-adic"` -> only Math.SE 2012 (pre-dates Wildon 2014) and unrelated finite-group books.
   - `"Wildon" "Searching for knights and spies" "2016..2026" "proof" OR "proved" OR "theorem"` -> `0` results.
   - **`arXiv:2609.26995v1` (Sept 2026, *Backtracking Candidate Elimination: A One-Pass Algorithm for the Chip Testing Problem*):** verified via full search snippet — cites Wildon's Spider Interrogation Strategy and notes *"In later work [20], he studied a majority/minority search game"* strictly as background; does NOT address Conjecture 8.3.

## Coverage Gaps (re-check at Gate 3)
- **`S2 ARXIV:1412.4247/citations` returned HTTP `429`** (shared-IP rate limit) and OpenAlex remained rate-limited; retry S2 citations once at Gate 3!
- `pequalnp.com`, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
