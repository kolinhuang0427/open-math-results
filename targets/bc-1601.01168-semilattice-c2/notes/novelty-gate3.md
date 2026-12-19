# Gate 3 Final Novelty Receipt — `bc-1601.01168-semilattice-c2`

- **Checked UTC:** `2026-12-12T03:46:45Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs of Brough–Cain's two strong-semilattice conjectures across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-1`, `2026-12-12T03:36:15Z`, `S2=18/18` on `10.1016/j.tcs.2017.02.003`, `OC=10/10`, 7 full HTML scans incl. `2003.12810` Aug 2025, 4 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-2`, 0 blocking & 0 minor defects, board #632/#636).

## Fresh Gate 3 Verification Checks (`2026-12-12T03:45Z–03:46Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 456 files):** `0` relevant hits (`FilterGame/Semilattice.lean`, `Broughan`, `CAInfiniteFC` unrelated).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"1601.01168"`, `"Brough Cain"`, `"automaton semigroup"` -> `counts={}`; `"strong semilattice"` -> unrelated `IIS-O-5085`.
3. **Live `ECCC 2026`:** `Brough=0, semilattice=0, automaton semigroup=0, 1601.01168=0`.
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"automaton semigroup" AND all:"semilattice"` -> `total_results=1` (`1601.01168v2` itself only).
5. **Live `OpenAlex`:** `10.1016/j.tcs.2017.02.003` -> `W2962733472 c=19` (unchanged from Gate 2).
6. **Fresh Web Search (`google_search`, 3 queries):** `"Wächter" OR "Waechter" "2020" "automaton semigroup" "semilattice" OR "C_2" OR "Brough"`, `"Brough" "Cain" "semilattice" "F_2" OR "free semigroup" OR "C_2" "automaton"`, `"1601.01168" OR "2017.02.003" "conjecture" "disproved" OR "counterexample" OR "is an automaton"` -> `0` prior disproofs (confirmed `2303.12715`, `2003.12810` Aug 2025, `2402.01372`, `2406.20056` unrelated).

## Uncovered Gaps (Carried from Gate 2)

- `S2 1601.01168` returned HTTP `429` (`1` OA-only non-S2 citer unread; Gate 2 cleared `S2=18/18` on `TCS 2017`).
- Paywalled *TCS 2017* full PDF, `Wächter (2020)` thesis PDF, and `1967965` body unread in full.
- `gh search code` remains in HTTP `429` cooldown (`~535s` from `03:44 UTC`).
- X/Twitter not directly browsed (web search only).
