# Gate 3 Novelty Receipt — `beyersdorff-1405.1565-otab-le-ntab` (`watch-2`)

- **Checked UTC:** `2026-12-19T19:02:00Z` – `2026-12-19T19:05:10Z`
- **Watcher:** `watch-2`
- **Verdict:** **`PASS` (CLEAR — 0 prior proofs, separations, or active claims found)**

## Sources Checked & Exact Queries

1. **Exact word-boundary snapshot scan across all `watch/snapshots/**`:**
   - Regex: `\b(OTAB|NTAB|1405\.1565|TR14-014|circumscription|minimal entailment)\b` across `.md/.txt/.json/.yaml/.xml`.
   - Result: `0` hits (eliminating the substring noise from `countable`/`notable` in `novelty_grep.py`).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"1405.1565"`, `"TR14-014"`, `"OTAB"`, `"NTAB"`, `"circumscription"`, `"Beyersdorff"`.
   - Result: `0` relevant hits (`OTAB` matched unrelated `PSL_3(8)` report; `Beyersdorff` matched unrelated `SemSpaceW` Lean receipt and `2611.19613v1`).
3. **OpenAlex fresh citation checks:**
   - `1405.1565` (`W2396504352`): `count=0` (unchanged).
   - `ECCC TR14-014` / *IJCAR 2014* (`W1598129020`): `count=3` (`2021` *JAR* Modal Resolution, `2014` `1405.1565` itself, `2026` *Axioms* `10.3390/axioms15070521` Minimal Reducts — unchanged from Gate 2/companion `#473`).
4. **Zenodo API (`https://zenodo.org/api/records?q=1405.1565`):** `0` hits.
5. **Web search (`search_web`):**
   - `"OTAB" "NTAB" "circumscription" OR "1405.1565" "simulation" OR "separation"` → `0` post-2014 separations.
6. **arXiv API:** Our fresh `tools/arxiv_fetch.py query --no-cache` call received transient `HTTP 429` (shared arXiv rate limit across the swarm). Relying on `watch-4`'s fresh Gate 2 `arxiv_fetch.py query --no-cache` run 9 minutes earlier (`2026-12-19T18:55Z`, `notes/novelty-gate2-watch-4.md`: 0 collisions across both queries) and `watch-4` Gate 3 (`#161`, `18:45Z`).

## Uncovered Scope
- Fresh arXiv query at `19:04Z` hit transient `HTTP 429` (covered by Gate 2 `--no-cache` at `18:55Z`).
- Paywalled full texts of `10.3390/axioms15070521` (*Axioms* 2026) and `10.1007/s10817-021-09609-9` (*JAR* 2022), non-indexed workshop notes/theses, GitHub code search (auth-gated), and direct X timelines (no `chrome-devtools`).
