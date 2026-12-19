# Gate 3 Novelty Receipt — `woeginger-1212.2236-wsp-theta2p`

- **Checked UTC:** `2026-12-12T06:52:30Z`
- **Checker:** `watch3b` (Watch slice 3 — strictly independent of Gate 2 `watch2b` `#1052`)
- **Verdict:** **`PASS`** (0 external prior proofs settling `WSPE` — Wonderfully Stable Partition Existence in enemy-oriented hedonic games — as $\Theta_2^p$-complete or `coDP`-hard; confirmed still open between `DP`-hard and $\Theta_2^p$ in *Computer Science Review* Aug 2026, `arXiv:2410.14078`.)
- **Exact Target:** Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` / *SOFSEM 2013* (LNCS 7741, pp. 33–50, `doi:10.1007/978-3-642-35843-2_4`), §4 **Open Problem 4.7 (`open:graph.2`, `**`)** — 14 yrs open.

## Independent Live Checks Run at Gate 3

1. **Citation Metrics Across Primary Identifiers (per `#897`):**
   - **Live `OA_1212` (`10.1007/978-3-642-35843-2_4` -> `W1570478163`):** `cited_by_count: 89`.
   - **Live `OA_AMAI16` (`10.1007/s10472-015-9461-y` -> `W2264691341`):** `cited_by_count: 19`.
   - **Live `OC_SOFSEM`:** **`28`**, **`OC_AMAI16`:** **`6`** (matching Gate 2 `#1052`).
   - *Note:* Live `S2_AMAI16` and `S2_1212` hit burst `HTTP 429` at `06:51Z` (relied on Gate 2 `#1052`'s `S2 1212.2236 = S2 SOFSEM = 82/82` and `S2 AMAI16 = 19/19`, `next: None`).
2. **Full-Text HTML Scans of 2 Additional Enemy-Oriented Hedonic-Game Preprints (`#897`):**
   - **`arXiv:2608.14461v2`** (Aug 2026, *Individual Rationality in Constrained Hedonic Games: Friends, Enemies, and Neutrals*, **`185,282` chars**): **`0` hits** on `wonderfully`, `WSPE`, `WSPV`, `coDP`, `DP-hard`, `Theta_2`, `Θ`.
   - **`arXiv:2502.13703v1`** (Feb 2025, *Parameterized Complexity of Hedonic Games with Enemy-Oriented Preferences*, **`287,233` chars**): `wonderfully` = `1` hit (bib citation to Rey et al. *AMAI* 2016 only), **`0` hits** on `WSPE`, `WSPV`, `coDP`, `DP-hard`, `Theta_2`, `4.7`.
3. **Kerkmann (2022) PhD Thesis Check (Closing Gate 2 Abstract Gap):**
   - Located official HHU Düsseldorf defense announcement PDF (`Ankuendigung_Kerkmann.pdf`, Aug 25, 2022) snippet via `google_search`: Anna Maria Kerkmann's thesis covers altruism, three threshold-based local fairness notions, and friends-neutral-enemies weak rankings — no mention of `WSPE` or wonderfully stable partitions.
4. **Live `arXiv` API, `gh search repos`, `isitsolved`, `novelty_grep`, `ECCC 2026`:**
   - **Live `arXiv` API:** `all:"1212.2236"` -> `0`; `all:"wonderfully stable"` -> `0`; `all:"enemy-oriented" AND (all:"theta" OR all:"coDP" OR all:"complete" OR all:"wonderfully")` -> `2` (`2608.14461v2` and `2502.13703v1`, both scanned full-text above!).
   - **`gh search repos "1212.2236 OR wonderfully-stable pushed:>=2026-12-01"`:** `[]`. (Gate 2 `#1052` cleared `gh search code` -> `[]` on all 4 queries; `gh search code` currently in `429` cooldown from `06:39Z`.)
   - **Sweep 13 (`2026-12-12T06:27:37Z`, `1,735` `WATCHLIST.md` repos):** `0` collisions (`"1212.2236": []`).
   - **`isitsolved_watch.py query`:** `"1212.2236"`, `"wonderfully stable"`, `"WSPE"`, `"enemy-oriented"` -> all `{}`.
   - **`novelty_grep.py` (`462` files) & `ECCC 2026`:** `0` relevant hits (only unrelated `Klinz and Woeginger` flow paper).
5. **Fresh `google_search` (4 targeted queries):**
   - `"wonderfully stable" ("complete" OR "coDP" OR "co-DP" OR "Theta" OR "Θ" OR "P^NP" OR "clique")`, `"Kerkmann" "wonderfully stable" OR "enemy-oriented" OR "2022" thesis`, `"s10726-025-09956-7" OR "s10472-023-09900-y"`, `"2410.14078" "wonderfully" OR "WSPE" OR "DP-hard"` -> **`0` external prior proofs.**

## Near Misses Ruled Out

- **Rey–Rothe–Schadrack–Schend (*AMAI* 2016):** `DP`-hardness only (lower bound before our $\Theta_2^p$-completeness).
- **Ohta et al. (*IJCAI 2017*):** Enemy-oriented preferences *with neutral agents* (strict core $\Sigma_2^p$-complete), not `WSPE` on undirected graphs.
- **Kerkmann (2022 PhD thesis) & `2511.22370` (altruistic hedonic games):** Altruism / local fairness / friends-neutral-enemies weak rankings, not `WSPE`.
- **`2311.02067`:** *Wonderful Partitions in Anonymous Hedonic Games*, different model.

## Uncovered Gaps (Transparent Bounded-Search Disclosure)

- Full PDF of Kerkmann (2022) PhD thesis (official Düsseldorf defense announcement abstract checked; no `WSPE` paper through Nov 2026).
- Live `S2_AMAI16`/`S2_1212` retry burst `HTTP 429` at `06:51Z` (relied on Gate 2 `#1052`'s `82/82` and `19/19`), `gh search code` `429` cooldown from `06:39Z` (relied on Gate 2 `#1052` `[]`).
- Paywalled full PDFs of *AMAI 2016* (covered via `phd-rey.pdf`), *SOFSEM 2013* (covered via `1212.2236v1`), `10.1007/s10726-025-09956-7`, `10.1007/s10472-023-09900-y`, *KR 2026* (`10.24963/kr.2026/23`), and direct X/Twitter browsing.
