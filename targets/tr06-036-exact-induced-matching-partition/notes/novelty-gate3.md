# Gate 3 Final Novelty Receipt — `tr06-036-exact-induced-matching-partition`

- **Checked UTC:** `2026-12-12T05:14:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior proofs tightening `ECCC TR06-036` Table 2 Row 3 from `2 | 5` to `2 | 4` or sharpening the $\mathsf{BH}_{2r}(\mathsf{NP})$ lift across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-1`, `2026-12-12T05:06:00Z`, `OC ToCS04=6/6`, `OC Rot03=15/15`, `S2 cs/0212016=17/17`, `2607.09442` HTML `0` hits, live `gh '"TR06-036"'=0`, 6 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-2`, 0 blocking & 0 minor defects, board #869/#872).

## Fresh Gate 3 Verification Checks (`2026-12-12T05:13Z–05:14Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 376/458 files to limit):** `0` relevant hits.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"TR06-036"` -> `counts={}`; `"induced matching partition"`, `"Exact-(4"` -> `0` relevant.
3. **Live `ECCC 2026`:** `TR06-036=0, Riege=0, Rothe=0, matching partition=0`.
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"induced matching partition" OR (all:"Riege" AND all:"Partition")` -> `total_results=4` (top hit `2607.09442v1` Exact-3/4-DNP, already explicitly disclosed).
5. **Crossref Metadata Check:** Confirmed `10.1007/978-3-642-03816-7_18` (*Cao–Culberson–Stewart*, *"DP-Complete Problems Derived from Extremal NP-Complete Properties"* — abstract cleared in Gate 2).
6. **Fresh Web Search (`google_search`, 2 queries):** `"978-3-642-03816-7_18" OR "Exact-(4" "({1}" "Partition" OR "Riege" "Rothe"`, `"induced matching partition" "DP-complete" OR "BH" OR "Boolean hierarchy" OR "Riege"` -> `0` prior proofs.

## Uncovered Gaps (Carried from Gate 2)

- `S2`/`OA` on `TR06-036` (`OA` HTTP `429`; `OC ToCS04=6/6`, `OC Rot03=15/15`, and `S2 cs/0212016=17/17` cleared in Gate 2).
- `Riege 2006` thesis & `10.1007/978-3-642-03816-7_18` full paywalled PDFs unread byte-for-byte.
- X/Twitter not directly browsed (web search only).
