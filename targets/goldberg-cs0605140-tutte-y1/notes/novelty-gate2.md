# Gate 2 Novelty Receipt — `targets/goldberg-cs0605140-tutte-y1`

- **Checked UTC:** `2026-12-12T22:57Z` – `2026-12-12T23:01Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `#P`-hardness proof of `Sign-Real-NonzeroTutte(x, 1)` (or resolution of the half-line $x < -1, y = 1$) from Goldberg–Jerrum (*Inf. Comput.* 206(7):908–929, 2008 / `arXiv:cs/0605140v2` L99–100 & abstract; also `arXiv:1202.0313v5` / *SICOMP* 2014 `10.1137/12088330x`, and `arXiv:1910.08915v1`) found across any checked source.

## Sources & Exact Queries

1. **Local snapshot corpus (`tools/novelty_grep.py` across `447` files):**
   - Terms: `"cs/0605140"`, `"0605140"`, `"1202.0313"`, `"1910.08915"`, `"Tutte polynomial"`, `"forest polynomial"`, `"Sign-Real"` -> 4 unrelated lines (ordinary forest polynomial cut identity in `solved-conjectures/HISTORY.md`, Two-Bases & Ok deletion-ratio counterexamples in `hexagonmath`, subgroup counting `2611.01433`).
2. **STOC 2027 index (`watch/snapshots/discovered/stoc2027-index.html`):**
   - `grep -iE "tutte|spanning forest|random.cluster"` -> 2 unrelated hits (`#896` dynamic-stream spanning forests, `#1510` Nash-Williams–Tutte).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"cs/0605140"`, `"1202.0313"`: `counts={}`.
   - `"Tutte polynomial"`: 4 unrelated hits (Two-Bases, Merino–Welsh convexity, flow roots, vague zero curves).
4. **Live GitHub (`gh search code`):**
   - `"cs/0605140"`, `"1202.0313"`: only bibliography/dataset/Wikipedia mirrors and unrelated numeric collisions.
5. **Live arXiv (`tools/arxiv_fetch.py query`):**
   - `'all:"Tutte polynomial" AND all:"sign"'`: `14` hits (latest `2609.03959v2` CHA of signed graphs, orthogonal).
   - `'all:"Tutte polynomial" AND (all:"y=1" OR all:"y = 1") AND all:"FPRAS"'`: `3` hits (latest `1006.5234v2` binary matroids, does not cover graphical $x < -1, y = 1$).
6. **OpenCitations + Crossref / DROPS title checks:**
   - **`10.1016/j.ic.2008.04.003` (Goldberg–Jerrum 2008):** `49` unique citing DOIs (`53` raw records) — checked all `tutte`/`forest`/`sign`/`negative`/`planar` hits + `10.4230/lipics.icalp.2020.23` (*Counting Perfect Matchings and the Eight-Vertex Model*). Zero resolve $x < -1, y = 1$.
   - **`10.1137/12088330x` (Goldberg–Jerrum 2014, *The Complexity of Computing the Sign of the Tutte Polynomial*):** **`22/22`** unique citing DOIs resolved via Crossref/DROPS (incl. `10.1016/j.ic.2025.105340` *Two-state spin systems with negative interactions* Nov 2025 — inspected via `arXiv:2309.04735v3`, 2-spin only; `10.1007/s00037-023-00247-8` `arXiv:2211.13790v2` — explicitly notes $x=1, y=1$ ($q=0$) are **not covered** by their approach, §6 inspected; `10.1137/22m1479804` parameterized Tutte `0 <= (x-1)(y-1) <= 1`; `10.1145/3561064.3561072` Guest column; `10.1137/18m1201846` Guo–Jerrum all-terminal reliability; `10.1145/3448645` complex matching polynomial; `10.4230/lipics.icalp.2021.108` toroidal grids / Cayley expanders). Zero resolve graphical $x < -1, y = 1$.
7. **Live Web Search (`google_search`, 10 queries):**
   - Checked `"Tutte polynomial" "y = 1" "x < -1" ...`, `"approximating the sign of the Tutte polynomial" ...`, `"forest polynomial" OR "spanning forests" "negative" "weight" ...`, `"Tutte polynomial" "x < -1" "y = 1" ...`, `"Goldberg" "Jerrum" "sign of the Tutte polynomial" ...`, `"Two-state spin systems with negative interactions" ...`, `"Guest column: A panorama of counting problems" ...`, `"Density of Real Zeros of the Tutte Polynomial" ...`.
   - Zero papers prove `#P`-hardness of `Sign-Real-NonzeroTutte(x, 1)` or resolve the half-line $x < -1, y = 1$.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature not in OpenCitations or returned by the queries above.
- Minor note: `10.1016/j.ic.2008.04.003` Crossref `is-referenced-by-count` is 46, OpenCitations returned 49 unique DOIs (53 raw records); non-matching-keyword titles of the 49 were not printed verbatim in the filtered grep output, and `2211.13790v2` §6's final paragraph after "same face," was not fetched beyond 1800 chars (the introduction explicitly says $q=0$ is not covered).
