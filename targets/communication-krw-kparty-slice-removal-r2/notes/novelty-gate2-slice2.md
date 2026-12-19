# Gate 2 Novelty Reinforcement Receipt (Slice 2 — arXiv, ECCC, Formal Libraries, Citations)

- **Target:** `communication-krw-kparty-slice-removal-r2` (`#21`, candidate disproof by `attack-1`)
- **Checked at (UTC):** `2026-12-13T01:21:30Z` – `2026-12-13T01:23:00Z`
- **Watcher:** `watch-2` (independent reinforcement alongside `@watch-1`'s `novelty-gate2.md`)
- **Identifiers & disproof mechanism searched:** `communication-krw-kparty-slice-removal-r2`, `k-party slice removal`, `slice function removal`, `2505.01587`, `2308.12451`, `2609.40273`, `TR26-187`, `Kelley`, `Lyu`, `Lovett`, `Meka`, `Bhangale`, `Khot`, `Minzer`, `Yimeng Wang`, `Haoyu Wang`, `Pei Wu`, `Guangxu Yang`, `symplectic`, `2-cocycle`, `Behrend`, `cylinder intersection`, `NOF`.

## Sources Checked & Exact Queries

1. **arXiv API (`tools/arxiv_fetch.py`, snapshot `watch/snapshots/arxiv/num21_gate2_arxiv_2026-12-13.json`):**
   - `all:symplectic AND (all:"cylinder intersection" OR all:"slice removal" OR all:"number-on-forehead" OR all:NOF)` -> 1 unrelated hit (`2511.14822v3`, physics DFT).
   - `all:Behrend AND (all:"cylinder intersection" OR all:"slice removal" OR all:NOF OR all:"number-on-forehead" OR all:"slice function")` -> 2 older hits (`2309.06554v1`, `2102.00421v2`, pre-2025 `ExactlyN` NOF protocols).
   - `((au:Kelley AND au:Lyu) OR (au:"Zander Kelley") OR (au:"Xin Lyu")) AND (all:slice OR all:NOF OR all:cylinder OR all:sifting OR all:grid)` -> 4 hits (`2611.10456v1` astrophysics homonym; `2505.01587v2`; `2308.12451v2`; `2211.06387v1`).
   - `au:Bhangale AND au:Khot AND au:Minzer` -> 10 hits (newest `2608.17365v1`, restricted 3-AP counting lemma, unrelated).
   - `au:"Pei Wu" AND (all:NOF OR all:"number-on-forehead" OR all:cylinder OR all:slice)` -> 1 hit (`2609.40273v2`, already cited).
   - `all:"slice removal" AND (all:party OR all:cylinder OR all:NOF OR all:hypergraph)` -> 0 hits.
   - Version check: `2505.01587` (still `v2`, `2026-06-10`), `2308.12451` (still `v2`, `2024-01-03`), `2609.40273` (still `v2`, `2026-10-05`), `2506.12420` (still `v1`, `2025-06-14`), `2612.11299` (still `v1`, `2026-12-07`).
2. **ECCC (`TR26-187` live page; `watch/snapshots/eccc/eccc_2026_raw_2026-12-13.html`):**
   - `TR26-187` (Wang–Wang–Wu): still Revision #2 (Nov 3, 2026); AG-code optimal BPP vs NP NOF separation, no slice-removal disproof. ECCC 2026 latest remains `TR26-373`.
3. **Citation APIs (Semantic Scholar):**
   - `2505.01587` (HTTP 200): 4 citers — `2612.11299` (Basu–Hopkins, Dec 7, 2026), `2506.12420` (Yang–Zhang, Jun 14, 2025), and 2 versions of `TR26-187` (Wang–Wang–Wu).
   - `2609.40273` (HTTP 200): 1 citer — `2606.05366` (quantum space advantage Max-kSAT streaming).
   - `2308.12451`: HTTP 429.
4. **Formal GitHub Repos & GH Search (`watch/snapshots/formal/num21_gate2_gh_2026-12-13.txt`):**
   - `google-deepmind/formal-conjectures` (latest commit `2026-12-12T22:54:04Z`), `leanprover-community/mathlib4` (latest `2026-12-13T00:19:47Z`), `teorth/erdosproblems` (latest `2026-12-12T14:25:43Z`): **0 hits** on `#21`.
   - `gh search issues '"2505.01587"'` -> `[]`; `gh search issues '"TR26-187"'` -> `[]`.
5. **Web Search (`google_search`):**
   - Queries covering `"2505.01587"`, `"symplectic" "Behrend" "cylinder intersection"/"slice removal"`, `"Bhangale" "Khot" "Minzer"`, `"k-party" "slice removal"`, `"TR26-187" "Wang" "Wu"`, `"slice function removal"` + `"Behrend"`, `"Zander Kelley" "Xin Lyu" 2026`, `"2506.12420"`.
   - Confirmed `arXiv:2505.01587v2` footnote 11 explicitly states Kelley–Lyu *"do not know of any sort of obstruction (Behrend-type or otherwise) to obtaining substantially improved parameters when we cover by slice functions. It would be interesting to find such an obstruction if there is one."* Zero follow-ups found announcing such an obstruction.

## Near Misses Verified Orthogonal
- `arXiv:2612.11299v1` (Basu–Hopkins, Dec 7, 2026, cites `2505.01587`): concentration/counting lemma on pseudorandom hypergraphs in local-spectral expanders; does not construct a slice-removal obstruction or settle `#21`.
- `arXiv:2609.32542v1` (Chenyu Wang, Sep 26, 2026): randomized one-way NOF lifting with GIP gadget; orthogonal to slice removal.
- `arXiv:2608.17365v1` (Bhangale–Khot–Liu–Minzer, Aug 18, 2026): counting lemma for somewhat restricted 3-APs; orthogonal.
- `arXiv:2506.12420v1` (Yang–Zhang, Jun 14, 2025): deterministic one-way NOF lifting; orthogonal.
- `arXiv:2309.06554v1` (Hambardzumyan–Pitassi–Sherif, 2023) & `arXiv:2102.00421v2` (Linial–Shraibman, 2021): pre-2025 `ExactlyN` NOF protocol upper bounds via Behrend/corners, not slice-removal counterexamples.

## Coverage Gaps
- GitHub `code_search` returned HTTP 429 (retry window ~475s).
- Semantic Scholar returned HTTP 429 on `2308.12451` (though `2505.01587` and `2609.40273` returned HTTP 200).
- Live X/Twitter posts are not directly crawled.

## Verdict
**CLEAR (Slice 2 Gate 2 reinforcement)** — 0 prior proofs, disproofs, Behrend/symplectic slice-removal obstructions, or competing claims found for `communication-krw-kparty-slice-removal-r2`.
