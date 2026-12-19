# Gate 2 Novelty Receipt — `karpinski-1710.07132-k4free-polar`

- **Checked UTC:** `2026-12-12T02:57:33Z–02:59:30Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found disproving minimality of the 12-vertex, 30-edge `K_4`-free polar gadget (Question 2 of Karpiński–Piecuch, `arXiv:1710.07132v1`, Oct 19, 2017 / *CSR 2018*, LNCS 10846, `DOI:10.1007/978-3-319-90530-3`, §2) or exhibiting an 11-vertex, 29-edge `K_4`-free polar gadget `G_{11}`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1710.07132"`, `"polar gadget"`.
   - Result: **0 hits across 632 files**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1710.07132"`, `"polar gadget"`.
   - Result: **0 hits** (`{}`).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - Metadata fetched for `2605.09815`, `2310.11167`, `2110.04606`, `1908.05361`, `1908.04198`.
4. **Citation Tracking (`DOI:10.48550/arXiv.1710.07132`):**
   - **Semantic Scholar: ALL 6/6 citing works fetched and screened (2019–2026):**
     1. `2026 | Towards infinite PCSP: a dichotomy for monochromatic cliques` (`2605.09815`, LICS 2026) — PMMSNP dichotomy under Rich 2-to-1 Conjecture; unrelated.
     2. `2023 | Reuniting χ-boundedness with polynomial χ-boundedness` (`2310.11167`, *JCTB* 2026) — Pollyanna graph classes; unrelated.
     3. `2021 | Linear-time algorithm for vertex 2-coloring without monochromatic triangles on planar graphs` (`2110.04606`, Karpiński–Piecuch) — planar linear-time algorithm; unrelated to Question 2 / `K_4`-free polar gadget.
     4. `2020 | On a simple hard variant of Not-All-Equal 3-Sat` (`10.1016/j.tcs.2020.02.010`) — NAE-3-SAT hardness.
     5. `2019 | Placing quantified variants of 3-SAT and Not-All-Equal 3-SAT in the polynomial hierarchy` (`1908.05361`, *TCS* 2020) — `∀∃` NAE-3-SAT.
     6. `2019 | On simplified NP-complete variants of Not-All-Equal 3-Sat and 3-Sat` (`1908.04198`) — NAE-3-SAT / Monotone 3-SAT.
5. **Web Search (`google_search`, 3 queries):**
   - Covered `"1710.07132"` / `"On vertex coloring without monochromatic triangles"` + `"polar gadget"` / `"11 vertices"` / `"29 edges"`, `"K4-free polar gadget"` / `"polar edge"`, and `"10.1007/978-3-319-90530-3"` (CSR 2018 LNCS 10846 Springer Professional abstract).

## Near Misses Reviewed

- **Karpiński & Piecuch (`arXiv:2110.04606v1`, Oct 2021):** Follow-up paper by the same authors answering their planar linear-time algorithm question, NOT Question 2 (`K_4`-free polar gadget minimality).
- **Banakh, Barsukov & Nakajima (`arXiv:2605.09815v2`, LICS 2026):** Complexity dichotomy for monochromatic-clique PMMSNPs — unrelated to finite `K_4`-free polar gadgets.

## Uncovered Gaps

- Paywalled camera-ready chapter in *CSR 2018* (LNCS 10846, `10.1007/978-3-319-90530-3`) was checked via Springer Professional abstract snippet only (not full PDF).
- `gh search code` was in shared HTTP 429 cooldown; local `watch/snapshots/` (632 files) and `isitsolved.com` were queried live.
- OpenAlex free daily IP budget was exhausted earlier; relied on complete S2 list (6/6 citers).
- X/Twitter / graph-database forums (e.g., House of Graphs) not directly browsed.
