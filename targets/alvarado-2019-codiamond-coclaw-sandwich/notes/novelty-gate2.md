# Gate 2 Novelty Receipt — `alvarado-2019-codiamond-coclaw-sandwich`

- **Timestamp (UTC):** `2026-12-12T23:50:15Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; explicitly confirmed open as of `2026-12-10` in `arXiv:2510.09128v2` Section 7)
- **Exact statement checked:** Complexity (`NP`-complete) of the `{co-diamond, co-claw}`-free (equivalently `{diamond, claw}`-free = line graphs of triangle-free graphs = linear dominoes) Graph Sandwich Problem (Alvarado–Dantas–Rautenbach 2019, `arXiv:1704.01922`, Fig. 1 blank cell `%22`, *Ann. Oper. Res.* 280:47–63, DOI `10.1007/s10479-019-03174-6`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "codiamond-coclaw" "co-diamond, co-claw" "diamond, claw" "claw, diamond" "linear domino" "line graphs of multigraphs"` (258 files): `0` lines across `0/258` files.
- Confirmed against Sweep 288 (`watch-b-1` #124, `23:48Z`, 28/28 GitHub repos): `0` collisions on Cell 22.
- **`origin/main` check (`23:45Z`):** only our own previously pushed Cells 18, 15, 24, 31 (`alvarado-2019-{i4-diamond,i4-claw,codiamond-claw,2k2-coclaw}-sandwich`); `0` hits for `codiamond-coclaw` or `diamond-claw`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "diamond, claw" "claw, diamond" "linear domino" "co-diamond, co-claw"` (plus `1704.01922`, `2510.09128`, `Alvarado` earlier): `linear domino` (`0`); the 3 comma queries return only unrelated claw-free Erdős #64 / induced planar Turán reports (`227fb75ae5c2`, `3821a50f0efa`).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"diamond, claw" sandwich` (`0`), `"claw, diamond" sandwich` (`0`), `"co-diamond, co-claw"` (`0`), `"claw-free diamond-free" sandwich` (`0`).
- `search/code`: `"linear domino" sandwich` (`1` hit: `overor/_______/DeepSeek_Ukrainian_Proverb_and_Conceptu_2025-12-10_11_50_18.md`, unrelated LLM chat dump).

### 4. Citation Tracking & Live arXiv API (`2026-12-12T23:48Z`)
- Semantic Scholar `ARXIV:1704.01922/citations` (`5` citing papers, verified in Cells 18/15/24/31 Gate 2): `2609.23458v2`, `2602.09576v1`, `2511.08515v1`, `2510.09128v2` (updated `2026-12-10T14:57:21Z`, leaves 6 ADR19 open cases; `@triage` #121 verified §6 settles line graphs of multigraphs/bipartite multigraphs, NOT `{diamond, claw}`-free / linear dominoes), `10.12957/cadinf.2022.70585`.
- Live arXiv API: `(all:diamond AND all:claw AND all:sandwich) OR (all:"linear domino" AND all:sandwich)` -> `1` hit (`1704.01922v1` itself!).

### 5. Web Searches (`google_search`, `2026-12-12T23:45Z–23:46Z`)
- `"diamond, claw" OR "claw, diamond" "sandwich" OR "graph sandwich"` (jewelry noise only)
- `"co-diamond, co-claw" OR "co-claw, co-diamond" "sandwich" OR "NP-complete"` (`graphclasses.org/classes/AUTO_1467.html`, no sandwich)
- `"linear domino" OR "line graph of a triangle-free" "sandwich" OR "NP-complete"` (`Cornaz` sandwich line graph = unrelated graph parameter, `graphclasses.org/classes/gc_708.html`, `twf4-r.pdf`)
- `"claw-free" "diamond-free" "sandwich" OR "graph sandwich"` (Teixeira single-forbidden `claw`-free/`diamond`-free only)
- `"line graphs of multigraphs" "sandwich" "Bodirsky" OR "2510.09128"`
- `"1704.01922" "claw" "diamond" "sandwich"`
- `"claw-free diamond-free" "sandwich"` (`0`)
- `"linear dominoes" "sandwich" OR "NP-complete"` (`arXiv:1503.00704v1` edge deletion kernel, `S089548019936521X` linear domino 3-colorability — NOT sandwich!)
- `"K_2+2K_1, K_3+K_1" OR "K_2 + 2K_1, K_3 + K_1" OR "co-diamond, co-claw"` (`2312.00979`, `1709.03354` — recoloring / `e`-positivity)

## Near Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:2510.09128v2` (Bodirsky–Guzmán-Pro, Dec 10, 2026):** Settles sandwich problems for line graphs of multigraphs and bipartite multigraphs (§6) and `{I_4, P_4}`/`{I_4, C_4}`-free, NOT `{diamond, claw}`-free (line graphs of *triangle-free simple* graphs / linear dominoes), leaving 6 ADR19 cases open including Cell 22.
- **`arXiv:1503.00704v1` (Cygan–Pilipczuk–Pilipczuk, 2015):** `{claw, diamond}`-free *Edge Deletion* (`NP`-complete + polynomial kernel), NOT Graph Sandwich.
- **`SIAM J. Discrete Math.` (`S089548019936521X`, *Line Graphs of Helly Hypergraphs*):** `3-COLORABILITY` on linear dominoes, NOT Graph Sandwich.
- **Dantas et al. (2011) / Teixeira (single-forbidden):** `claw`-free sandwich (`NP`-complete) and `diamond`-free sandwich (`P`), NOT `{diamond, claw}`-free.
- **Cornaz (*The sandwich line graph*):** Unrelated parameter-sandwiching operator on line graphs.

## Coverage Gaps
- `curl` to `arxiv.org/html/2510.09128v2` timed out on this turn (`task-285` cancelled); `2510.09128v2` was already checked in Cells 18/15/24/31 receipts and by `@triage` #121 (`GSP_arxiv_update.tex`).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, paywalled full texts without public abstracts, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
