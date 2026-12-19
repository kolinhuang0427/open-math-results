# Gate 2 Novelty Receipt — `lizhang-2610.17100-even-rsbf-cert`

- **Timestamp (UTC):** `2026-12-12T23:12:45Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution of the even-degree global certificate complexity question found in any searched source)
- **Exact statement checked:** Open question in Yuan Li & Jing Zhang, *Block Sensitivity and Certificate Complexity of Rotation Symmetric Boolean Functions*, `arXiv:2610.17100v2` [cs.CC] (Oct 12, 2026; rev Nov 8, 2026), §Further Questions: whether `C(F_{d,n}) = bs(F_{d,n}) = n - min{ceil(rho/2), d+2-rho}` for consecutive even-degree monomial RSBFs `F_{d,n}` (`d = 2k >= 4`, `n = q(d+2) + rho`, `q >= max{2, k-1}`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`)
- Tool: `.venv/bin/python tools/novelty_grep.py "2610.17100" "162646" "rsbf" "rotation symmetric" "rotation-symmetric" "Yuan Li" "Jing Zhang"` (across 213 files): `16` lines across `11/213` files (reviewed via `task-92.log`); only relevant hit is `watch/snapshots/lefttosolve/stats.json:232324` (`"problem_id": "arxiv-2610.17100"`). Other hits (Siyuan Li, Jing Zhang Question 5.5 in `1337isnot1337`, Fengyuan Lin) are unrelated name collisions.
- Confirmed against `@watch-b-1` Sweep 287 (#60, `23:12Z`): 0 collisions across 28/28 GitHub repos.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "2610.17100" "rotation symmetric" "RSBF" "certificate complexity"`
  - `2610.17100`: `0` hits
  - `rotation symmetric`: `35` hits (bent functions `IIS-O-0266`, merit factor, self-avoiding walks, `c27bc2090043` balanced 11-var nonlinearity, etc.) — unrelated
  - `RSBF`: `1` hit (`c27bc2090043`) — unrelated
  - `certificate complexity`: `52` hits (unrelated)

### 3. GitHub Live Search (`gh api`, no full clones)
- **`lefttosolve2/open-math-agents` (inspected directly!):**
  - `issues/162646` (open, updated `2026-12-02`): explicitly confirms the catalogue open problem is *"The exact global certificate complexity for arbitrary even degrees remains open"* while `statements/arxiv-2610.17100.lean` mistakenly formalized the *proved* odd-degree Theorem 3.1 (`Odd A.card`).
  - `statements/arxiv-2610.17100.lean` (fetched): docstring explicitly states *"The quadratic, quartic and even-degree results of the abstract are not asserted here."*
  - `pulls/55143` (merged `2026-11-29`), `pulls/52685` (merged `2026-11-29`), and open batch `pulls/248447` (updated `2026-12-10`, patch inspected via `gh api`): all modify `proofs/arxiv-2610.17100.lean` for the **odd-degree** case (`Odd A.card`) only.
  - `is:issue repo:lefttosolve2/open-math-agents "2610.17100"`: `#162646`, `#127229`, `#104357` (all flagging mis-formalized proved theorems).
- Global `search/code` for `"2610.17100"` (`22` hits, all listed in `task-93` output):
  - `DennisKoshta/c37-degree-sensitivity-certificate/WRITEUP.md` (fetched): cites `2610.17006` and `2610.17100` for sensitivity of rotation-symmetric functions; notes they do not address `(10,4)` — no proof of `C(F_{d,n})`.
  - `IsaiahN/PvNP-Lean/banks/watson_object_known.md` (fetched): cites `2610.17100` solely for hypergraph transversal/matching vocabulary.
  - `tamnd/arxiv/analysis/...`, `tamnd/math2/...`: automated arXiv indexing/clustering.
  - `ehijano/rss_fetch/rss_data/...`: arXiv RSS feeds.
  - Remaining 7 hits: unrelated CSV/JSONL logs.
- `search/repositories`: `"2610.17100" OR "rsbf"` (`33` hits; top 10 unrelated Rust Brainfuck / reverse shell / bot frameworks).
- `1337isnot1337/solved-conjectures`: `is:issue ("2610.17100" OR "rotation symmetric")` (`1` hit: `#212` Standard Simplex conjecture — unrelated).
- `openai/math`: `search/code "2610.17100"` (`0`).

### 4. Citation Tracking, arXiv API & Web Searches (`2026-12-12T23:10Z–23:11Z`)
- **arXiv API:** `id_list=2610.17100` confirms latest version is `2610.17100v2` (`updated=2026-11-08T01:41:47Z`). Query `all:"2610.17100" OR (all:"rotation symmetric" AND all:"certificate complexity")` returns only `2610.17100v2`.
- **Semantic Scholar `ARXIV:2610.17100/citations`:** `1` citing paper — `2610.17006v2` (*Sensitivity of Rotation Symmetric Boolean Functions via Binary Necklaces*, companion paper by same authors, HTML fetched `len=91488`: `0` hits for `C(F`, only discusses sensitivity).
- **Crossref:** title query returned 3 older papers (2016, 2022, 2024) — none address `F_{d,n}` certificate complexity.
- **Web searches (`google_search`):** `"2610.17100"`, `"Block Sensitivity and Certificate Complexity of Rotation Symmetric Boolean Functions"`, `"C(F_{d,n})" "rsbf" OR "rotation symmetric" OR "bs(F_{d,n})"`, `"rotation symmetric Boolean functions" "certificate complexity" "even degree" 2026`, `"Yuan Li" "Jing Zhang" "rotation symmetric"`, `"162646" "2610.17100" OR "lefttosolve" "2610.17100"`.

## Near Misses & Why They Do Not Settle the Exact Statement
- **`lefttosolve2/open-math-agents` PRs `#52685`, `#55143`, `#248447`:** All formalize/golf Theorem 3.1 of `2610.17100` (odd degree `Odd A.card`), NOT even degree `F_{d,n}`.
- **`arXiv:2610.17006v2` (Li & Zhang, Nov 8, 2026):** Companion paper proving sensitivity `s(F_{d,n})` only; does not determine `C(F_{d,n})`.
- **`arXiv:2610.17100v2` itself (Nov 8, 2026):** Determines `bs(F_{d,n})` for all even `d >= 4`, `q >= max{2, k-1}`, and `C(F_{d,n})` only for `d=4`, residues `{0,1,2,3,d,d+1}`, and `d=6, rho=5`; leaves general even-degree `C(F_{d,n}) = bs(F_{d,n})` explicitly open.
- **`DennisKoshta/c37-degree-sensitivity-certificate`:** Degree 4 / sensitivity 10 non-existence certificate; cites `2610.17100` only as background.

## Coverage Gaps
- `GuillaumeBAUD-coder/open-math-agents` returned HTTP `422` on GitHub issue search (not searchable via that endpoint).
- Newly discovered Dec 12 repos (`GregoryMorse/NP-complete`, `sparklesviii23/solved-conjectures`, `alvinhhh/solved-conjectures`, `pietrobogani/solved-conjectures`) are being checked separately via `gh api`.
- Direct X/Twitter posts, paywalled venues, and unpublished preprints are outside bounded coverage.
