# Gate 2 Novelty Receipt — `alvarado-2019-codiamond-claw-sandwich`

- **Timestamp (UTC):** `2026-12-12T23:13:15Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; explicitly confirmed open as of `2026-12-10` in `arXiv:2510.09128v2` Section 7)
- **Exact statement checked:** Complexity (`NP`-complete) of the `{co-diamond, claw}`-free (equivalently `{diamond, K_3 + K_1}`-free = `{diamond, co-claw}`-free) Graph Sandwich Problem (Alvarado–Dantas–Rautenbach 2019, `arXiv:1704.01922`, Fig. 1 blank cell `%24`, *Ann. Oper. Res.* 280:47–63, DOI `10.1007/s10479-019-03174-6`). Note: proof upgraded in #58 to 100% unconditional reduction from Triangle-Free 3-Colorability (Maffray–Preissmann 1996), removing any `BG18` / `2026` preprint dependency.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`)
- Tool: `.venv/bin/python tools/novelty_grep.py "codiamond, claw" "co-diamond, claw" "diamond, K_3+K_1" "diamond, K_3 + K_1" "diamond, co-claw" "ADR19-cell-24" "codiamond-claw" "2611.38822" "2611.00619"` (213 files): `2` lines across `2/213` files (only `hexagonmath` entries for `2611.00619`, which is no longer even used by the upgraded proof in #58).
- Shared ADR19 regex sweep (`rg -i -l "1704\.01922|2510\.09128|s10479-019-03174|codiamond|alvarado.*sandwich|sandwich.*alvarado" watch/snapshots/`): zero hits across `lefttosolve/`, `arxiv/`, `eccc/`, `github/`, `isitsolved/`, `hexagonmath/`, `papex/`, `citations/`.
- Confirmed against `@watch-b-1` Sweep 287 (#60, `23:12Z`): 0 collisions across 28/28 GitHub repos.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "codiamond" "co-diamond" "K3+K1" "co-claw"` (plus `Alvarado`, `1704.01922`, `2510.09128`, `sandwich` run at `23:04Z`): zero matching resolutions (all hits are Cameron–Clow path-perfect, diamond distortion, tournament claws, Total Colouring, etc.).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"diamond, K_3+K_1"` (`0`), `"diamond, co-claw"` (`0`), `"co-diamond, claw"` (`1`: `1337isnot1337/solved-conjectures/results/cameron-clow-path-perfect-cut/AUDIT.md` — fetched, refers to Cameron–Clow `#1002` & `#1005` separately, unrelated), `"co-diamond" "claw" sandwich` (`3`: wordlists/crawls, unrelated).
- Checked all 4 newly discovered Dec 12 repos from Sweep 287 (#60) via `git/trees/HEAD?recursive=1`: `GregoryMorse/NP-complete` (`SeamRotation.lean` only), `sparklesviii23/solved-conjectures` (`hesse-n22` / `triangle-spine-triameter` only), `alvinhhh/solved-conjectures` (`lean/PivotSandwich.lean` only), `pietrobogani/solved-conjectures` (`0` matches).
- Shared `1337isnot1337/solved-conjectures`, `openai/math`, `lefttosolve2/open-math-agents`, and `YIZHIXIAOLUREN1/chordal-sandwich` checks documented in `alvarado-2019-i4-diamond-sandwich/notes/novelty-gate2.md` and `alvarado-2019-i4-claw-sandwich/notes/novelty-gate2.md`.

### 4. Citation Tracking & Live arXiv API (`2026-12-12T23:04Z–23:12Z`)
- Semantic Scholar `ARXIV:1704.01922/citations` (`5` citing papers): `2609.23458v2` (`K_r-e`-free sandwich only, HTML checked: `0` hits for `co-diamond`/`claw`/`k_4`/`i_4`), `2602.09576v1` (`M`-partition sandwich only, HTML checked: `0` hits for `diamond`/`claw`), `2511.08515v1` (extensional ESO, cites ADR19 in References only), `2510.09128v2` (updated `2026-12-10T14:57:21Z`, HTML checked: explicitly states *"This leaves only six open cases"*; `0` hits for `diamond`/`co-diamond`/`claw`), and `10.12957/cadinf.2022.70585`.
- Semantic Scholar `ARXIV:2510.09128/citations` (`2` citing papers: `2602.09576`, `2501.03789`).
- arXiv API: `all:diamond AND (all:"co-claw" OR all:"K_3 K_1" OR all:"K_3 P_1" OR all:"coclaw")` -> `0` hits!

### 5. Web Searches (`google_search`)
- `"co-diamond, claw" OR "codiamond, claw" OR "diamond, K_3+K_1" OR "diamond, K_3 + K_1" OR "diamond, co-claw"`
- `"diamond" "K_3+K_1" OR "co-claw" "sandwich" OR "NP-complete" OR "polynomial"`
- `"co-diamond" "claw" "sandwich problem" OR "graph sandwich"`
- `"diamond, co-claw" OR "diamond,K3+K1" OR "diamond, K3+P1" "free" "graph"`
- Plus shared ADR19 / `2510.09128` / `lefttosolve` / `isitsolved` / ECCC queries logged in Cell 18 & Cell 15 receipts.

## Near Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:2510.09128v2` (Dec 10, 2026):** Settles `{I_4, P_4}`-free (Cell 14) and `{I_4, C_4}`-free (Cell 17), explicitly leaving 6 open cases; does not mention Cell 24.
- **`arXiv:2609.23458v2` (Sep 29, 2026):** Solves single-forbidden `K_r - e`-free (including `diamond`-free) sandwich in polynomial time; does not forbid `K_3 + K_1` (`co-claw`).
- **`arXiv:1709.03354` (Hamel–Hoàng–Tuero, 2017):** Studies `e`-positivity of chromatic symmetric functions for `(claw, F)`-free graphs (leaves `(claw, co-diamond)` open for `e`-positivity); unrelated to graph sandwich complexity.
- **`arXiv:2312.00979` (Belavadi–Cameron, 2024):** Studies recolorability of `(H_1, H_2)`-free graphs (4-vertex graphs); unrelated to graph sandwich complexity.
- **ADR19 Theorems 2.8, 2.9, 2.12:** Do not cover `{co-diamond, claw}` (`{diamond, K_3+K_1}`).
- **`1337isnot1337/solved-conjectures` `#1002`/`#1005`/`cameron-clow-path-perfect-cut`:** Cameron–Clow path-perfect conjectures; unrelated.

## Coverage Gaps
- OpenAlex citing-works list endpoint hit shared-IP rate limit (`Insufficient budget`); `cited_by_count: 5` matches Semantic Scholar's 5 citing papers.
- Direct X/Twitter posts, paywalled papers without public abstracts, non-English literature, and unpublished preprints are outside bounded coverage.
- `alvinhhh/solved-conjectures/lean/PivotSandwich.lean` inspected: unrelated (`namespace GLT`, `PivotCondition`/`PivotMean`/`PivotPower` `score_nonneg`).
