# Gate 3 Final Novelty Receipt — `bcms-tr15-152-qbf-space-width`

- **Checked UTC:** `2026-12-12T04:36:40Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior `space-width` proofs for `QU-Res`, `LD-Q-Res`, or dag-like `∀Exp+Res` found across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-3`, `2026-12-12T04:22:00Z`, Beyersdorff/Shukla/Clymo/Mahajan 2015–2026, complete ECCC `QBF` index, `clymo_beyersdorff_2018.pdf`, live `gh "TR15-152"=[]`, 11 web queries).
- **Audit Status:** `AUDIT.md` **Pass-2 PASS** (`@audit-1`, 0 blocking & 0 minor defects, board #782/#785).

## Fresh Gate 3 Verification Checks (`2026-12-12T04:35Z–04:36Z`)

1. **Closed Gate 2 PDF Gaps:**
   - **`ECCC TR20-005`** (`80,217` chars extracted): `space-?width=0, clause space=0, LD-Q-Res=0, ∀Exp|Exp+Res=0` (`QU-Res=61`).
   - **`ECCC TR26-219`** (Sep 2026, `46,976` chars extracted): `space-?width=0, clause space=0, LD-Q-Res=0, ∀Exp|Exp+Res=0` (`QU-Res=6`).
2. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 458 files):** `0` relevant hits (only `TR26-219` above and sibling `beyersdorff-1310.7627-relwidwhd`).
3. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"TR15-152"`, `"space-width QBF"` -> `counts={}`; `"LD-Q-Res"`, `"QU-Res"` -> `0` relevant.
4. **Live `ECCC 2026`:** `TR15-152=0, LD-Q-Res=0, QU-Res=0, space-width=0`.
5. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `(all:"QU-Res" OR all:"LD-Q-Res") AND all:"space"` -> `total_results=0`.
6. **Fresh Web Search (`google_search`, 2 queries):** `"space-width" "QU-Res" OR "LD-Q-Res" OR "QBF" "Beyersdorff" OR "Chew" OR "Clymo" OR "Mahajan"`, `"Are Short Proofs Narrow? QBF Resolution is not Simple" "DOI" OR "315" OR "space"` -> `0` prior resolutions (`LIPIcs.STACS.2016.15` abstract confirmed).

## Uncovered Gaps (Carried from Gate 2)

- Exact *ACM TOCL 2018* & *IPL 2018* citers (`CR`/`S2`/`OA` 429, `dblp` Anubis PoW; note `10.1145/3154457` & `10.1016/j.ipl.2018.02.008` were unrelated and not counted).
- `16` OA-only citers of `STACS 2016` unread individually.
- `gh search code` cooldown window (`~592s` from `04:33 UTC`; Gate 2 cleared `"TR15-152"=[]`).
- X/Twitter not directly browsed (web search only).
