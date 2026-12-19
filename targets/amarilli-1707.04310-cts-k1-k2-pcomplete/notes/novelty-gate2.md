# Gate 2 Novelty Receipt — `amarilli-1707.04310-cts-k1-k2-pcomplete`

- **Checked UTC:** `2026-12-12T03:00:28Z–03:02:35Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving `P`-completeness of `CTS[K_1]` or `CTS[K_2]` (`K_1 = (ab)^*(ε + bA^*)`, `K_2 = (ab)^*(ε + aaA^*)`), refuting Amarilli–Paperman's `closureproof.tex` L63/L190–191 conjecture (`CTS[K_1], CTS[K_2] ∈ NL`) or the `CTS` half of `con:maincon` (`arXiv:1707.04310v3` / *ICALP 2018*, `DOI:10.4230/LIPIcs.ICALP.2018.115`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1707.04310"`, `"ICALP.2018.115"`, `"CTS["`.
   - Result: **0 hits across 632 files**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1707.04310"`, `"Topological Sorting"`.
   - Result: 0 relevant hits.
3. **GitHub Competing Repo Direct Check (`gh api`):**
   - `Toolbloxindex/solved-problems/contents/research`: checked `amarilli-paperman-constrained-shuffle-finite-star/README.md` — settles ONLY NP-completeness of *constrained shuffle* (`CSh`) for finite stars with an occurring letter and no positive pure power (via unary 3-partition); 0 mention of `K_1`, `K_2`, `CTS`, or `P`-completeness.
   - (`gh search code` was in shared HTTP 429 cooldown at `03:01:19Z`.)
4. **Citation Tracking (`DOI:10.4230/LIPIcs.ICALP.2018.115`):**
   - **Semantic Scholar:** `citationCount: 1` (self-entry `2018 | Topological Sorting with Regular Constraints`).
5. **Web Search (`google_search`, 3 queries):**
   - Covered `"1707.04310"` / `"10.4230/LIPIcs.ICALP.2018.115"` + `CTS` / `P-complete` / `K1` / `K2`, `"Topological Sorting under Regular Constraints"` + `P-complete` / `dichotomy` / `NL` (checked Charles Paperman's own companion webpage `https://paperman.name/prob/dag_page/main.html`, which still lists the `NL` vs `NP`-hard Main Dichotomy Conjecture as open!), and `"Toolbloxindex" "Amarilli"`.

## Near Misses Reviewed

- **`Toolbloxindex/solved-problems` (`amarilli-paperman-constrained-shuffle-finite-star`, Dec 2026):** Proves NP-completeness of `CSh` for finite stars (`con:fstar`), leaving `CTS[K_1]`, `CTS[K_2]`, and `P`-completeness completely untouched.

## Uncovered Gaps

- `gh search code` hit shared HTTP 429 cooldown at check time (`03:01:19Z`); checked `Toolbloxindex/solved-problems` directly via `gh api`.
- OpenAlex free daily IP budget was exhausted earlier; S2 reports only 1 citation (self-entry).
- X/Twitter and Amarilli/Paperman's non-indexed follow-up talks/slides not directly browsed.
