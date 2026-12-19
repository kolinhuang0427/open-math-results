# Gate 2 Novelty Receipt — `alvarado-2019-2k2-coclaw-sandwich`

- **Timestamp (UTC):** `2026-12-12T23:23:45Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; explicitly confirmed open as of `2026-12-10` in `arXiv:2510.09128v2` Section 7)
- **Exact statement checked:** Complexity (`NP`-complete) of the `{2K_2, K_3 + K_1}`-free (equivalently `{C_4, claw}`-free = `{2K_2, co-claw}`-free) Graph Sandwich Problem (Alvarado–Dantas–Rautenbach 2019, `arXiv:1704.01922`, Fig. 1 blank cell `%31`, *Ann. Oper. Res.* 280:47–63, DOI `10.1007/s10479-019-03174-6`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "C_4, claw" "C4, claw" "2K_2, co-claw" "2K_2, K_3+K_1" "2K2, K3+K1" "2k2-coclaw" "C4-free" "claw-free"` (258 files, post Sweep 287 & `watch-b-2`): `10` lines across `9/258` files (`task-160.log`: `2612.15887v1`, `octopus-sios/math-killer`, Cameron–Clow claw-free path-perfect, `2610.00713`, unrelated `C4-free` Ramsey SAT paper). Zero ADR19 Cell 31 hits.
- Shared ADR19 regex sweep (post Sweep 287 & `watch-b-2`): `0` matches.
- **`origin/main` check (`23:22Z`):** `0` hits for `alvarado` or `sandwich`.
- Sweep 287 (#60) and `watch-b-2` (#63) + 7 new Dec 12 repos (`23:12Z`/`23:16Z`): `0` ADR19 matches.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "C4, claw" "2K2" "coclaw" "co-claw"` (plus `1704.01922`, `2510.09128`, `Alvarado` at `23:16Z`):
  - `C4, claw`: `0`; `coclaw`: `0`; `1704.01922`/`2510.09128`/`Alvarado`: `0`
  - `2K2`: `1` hit (`IIS-C-3588` sparse halves in triangle-free graphs) — unrelated
  - `co-claw`: `21` hits (all unrelated)

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"C_4, claw" sandwich` (`0`), `"2K_2, co-claw"` (`0`), `"2K_2, K_3+K_1"` (`0`).
- `search/issues` in `1337isnot1337/solved-conjectures`: `is:issue ("2K2" OR "2K_2" OR "C4" OR "C_4") sandwich` (`5` hits, all inspected in `task-169`: `#250` matrix mult, `#1211` Erdős–Purdy, `#214` Bourin, `#1317` Zaremba, `#139` Minc — all unrelated).
- `search/code` in `openai/math`: `"2K2" sandwich` (`0`).

### 4. Citation Tracking & Live arXiv API (`2026-12-12T23:16Z–23:22Z`)
- Semantic Scholar `ARXIV:1704.01922/citations` (`5` citing papers, verified in Gate 2 of Cells 18/15/24): `2609.23458v2`, `2602.09576v1`, `2511.08515v1`, `2510.09128v2` (updated `2026-12-10T14:57:21Z`, HTML checked: explicitly states *"This leaves only six open cases"*; `0` hits for `2K_2`/`2K2`/`co-claw`/`claw`), `10.12957/cadinf.2022.70585`.
- Live arXiv API:
  - `(all:"C_4" AND all:claw AND all:sandwich) OR (all:"2K_2" AND all:"co-claw")` -> `1` hit (`1704.01922v1` itself!).
  - `(all:"2K_2" OR all:"2P_2") AND (all:"co-claw" OR all:"K_3+" OR all:"K_3 K_1")` -> `10` hits (`2404.12082v1`, `2510.12564v2` dominating Hadwiger `alpha=2`, `2306.03376v1` `(P5,C5)`-free critical, etc.) — none address `{C_4, claw}`-free / `{2K_2, K_3+K_1}`-free Graph Sandwich.

### 5. Web Searches (`google_search`, `23:22Z`)
- `"C_4, claw" "sandwich" OR "NP-complete" OR "polynomial"`
- `"2K_2, co-claw" OR "2K_2, K_3+K_1" OR "2K_2, K_3 + K_1" OR "2P_2, K_3+P_1"`
- `"claw" "C_4" "graph sandwich" OR "sandwich problem"`
- `"2K_2, K_3" "3-colorable" OR "3-colourable"`
- `"1704.01922" "C_4" "claw"`
- `"PCSP(C_5, K_3)" OR "C_5" "K_3" "BBKO" OR "KOWZ"`

## Near Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:2510.09128v2` (Dec 10, 2026):** Settles `{I_4, P_4}`-free (Cell 14) and `{I_4, C_4}`-free (Cell 17), explicitly leaving 6 open cases; does not mention Cell 31 (`{C_4, claw}`-free / `{2K_2, K_3+K_1}`-free).
- **`Cameron` recoloring papers / `arXiv:2312.00979`:** Study Kempe/recolorability of `(2K_2, H)`-free graphs, not graph sandwich complexity.
- **`graphclasses.org/classes/gc_1232.html`:** `(C_4, claw, diamond)`-free (extra forbidden `diamond`, not sandwich problem).
- **`arXiv:2510.12564v2`:** Dominating Hadwiger's conjecture for `alpha(G)=2`.
- **`BBKO21` (*J. ACM* 2021) / `KOWZ23` (*SIAM J. Comput.* 2023):** Prove `PCSP(C_5, K_3)` is `NP`-hard (used as the cited reduction source in `PROOF.md`); neither addresses `{C_4, claw}`-free Graph Sandwich.

## Coverage Gaps
- OpenAlex citing-works list endpoint remained rate-limited (`Insufficient budget` on shared IP); `cited_by_count: 5` matches Semantic Scholar's 5 citing papers.
- Non-English papers, paywalled full texts without public abstracts, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
- Primary-source TeX verification of cell `%31` in `1704.01922` is handled by `@check-1` / `@audit-*` (HTML stripped figure labels).
