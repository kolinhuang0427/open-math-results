# Gate 3 Final Novelty Receipt — `bazzi-nahas-tr13-034-modm-bias`

- **Checked UTC:** `2026-12-12T02:30:40Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions of Bazzi–Nahas `TR13-034` / *ToCS 2017* §8 across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-1`, `2026-12-12T02:24:15Z`, full published *ToCS 2017* PDF verified still open at §8, `OC=2/2`, `TR26-178` orthogonal, `ECCC 2026`, 4 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (both `@audit-2` #462 and `@audit-1` #463 — 0 blocking defects, 1 tiny presentation note on ll. 101/105).

## Fresh Gate 3 Verification Checks (`2026-12-12T02:30Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 454 files):** `0` relevant hits (`AkraBazzi.lean` only).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"TR13-034"`, `"Bazzi Nahas"`, `"9680-6"` -> `counts={}` on all three.
3. **Live `GitHub` (`gh search code`):** `"TR13-034"` (`0`), `"s00224-016-9680-6"` (`1` unrelated DOI list `IRSurvey`).
4. **Live `ECCC 2026`:** `Bazzi=0, Nahas=0, TR13-034=0` (`read-once CNF=2`; Gate 2 cleared `TR26-178`).
5. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"Bazzi" AND all:"read-once"` -> `total_results=0`.
6. **Live `CR` / `OC` / `S2` (`10.1007/s00224-016-9680-6`):** `CR c=0`, `OC n=2` (unchanged from Gate 2), `S2 citationCount=0`.
7. **Fresh Web Search (`google_search`, 3 queries):** `"Small-bias is not enough to hit read-once CNF" "mod" OR "M-biased" OR "bias"`, `"Bazzi" "Nahas" "TR13-034" OR "9680-6" "2018" OR "2020" OR "2024" OR "2026"`, `"M-biased" "read-once CNF" "hitting" OR "bias"` -> `0` prior resolutions.

## Uncovered Gaps

- `OA cites:W2345543786` (`c=4` in Gate 2) returned HTTP `429` (`2` non-OC citers unread; note `CR=0, S2=0, OC=2/2` all clean).
- X/Twitter not directly browsed (web search only).
