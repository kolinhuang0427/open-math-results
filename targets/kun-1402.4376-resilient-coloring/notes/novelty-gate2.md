# Gate 2 Novelty Receipt — `kun-1402.4376-resilient-coloring`

- **Checked UTC:** `2026-12-12T02:54:09Z–02:55:15Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving NP-hardness (or P-membership) of 3-coloring 2-resiliently 3-colorable graphs (cell `(3, 2)` of Kun–Reyzin, `arXiv:1402.4376v2` / *MFCS 2014*, `DOI:10.1007/978-3-662-44465-8_44`, §5) or `(k, 2)` for `k ≥ 3`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1402.4376"`, `"44465-8_44"`, `"resilient coloring"`, `"resiliently"`, `"Kun"`, `"Reyzin"`.
   - Result: 0 relevant hits (only substring matches on `Kundu`, `Kunz`, `Kunneth`, `Kung–Traub`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1402.4376"`, `"resiliently"`, `"resilient coloring"`, `"Kun Reyzin"`.
   - Result: 0 relevant hits (only Byzantine/deletion/leakage resilience).
3. **GitHub (`gh api`):**
   - `j2kun/resilient-coloring-code`: `pushed_at: 2020-06-09`, `updated_at: 2016-08-23` (code/data for the 2014 paper; no follow-up claim).
   - (`gh search code` was in shared HTTP 429 cooldown from earlier; Gate 1 ran GitHub code/repo search with only `j2kun/resilient-coloring-code`.)
4. **arXiv (`tools/arxiv_fetch.py`):**
   - `all:"2-resiliently 3-colorable" OR all:"resiliently k-colorable" OR all:"On Coloring Resilient Graphs"` -> 1 result (`1402.4376v2` only).
5. **Citation Tracking (`DOI:10.1007/978-3-662-44465-8_44`):**
   - Crossref: 0 cites.
   - **Semantic Scholar: ALL 3/3 citing works fetched and screened:**
     1. `2018 | Perturbation resilience for the facility location problem` (`10.1016/j.orl.2018.01.003`) — unrelated.
     2. `2022 | Beyond Pairwise: Higher-Order Interactions in Complex Systems` — unrelated.
     3. `2017 | Research Statement 1 Computational Learning Theory...` — unrelated.
   - `ARXIV:1402.4376` returned null in S2.
6. **Web Search (`google_search`, 7 queries across 2 batches):**
   - Covered `1402.4376`, `On Coloring Resilient Graphs`, `r-resiliently k-colorable`, `2-resiliently 3-colorable`, `jeremykun.com/2014/07/14/an-update-on-coloring-resilient-graphs/` (blog post updates *resilient SAT*, explicitly keeps coloring mostly open), `levreyzin.com/assets/pdf/Kun16_phd.pdf` (Ch. 2 summarizes resilient coloring/SAT without mentioning `(3, 2)` resolution in indexed text), and `"Brinkmann graph" "resilient"`.

## Near Misses Reviewed

- **Jeremy Kun (2014 blog update, `2014/07/14`) & PhD thesis (`Kun16_phd.pdf`, Ch. 2, *"Graphs, New Models, and Complexity"*, UIC 2016):** Expands on resilient `k`-SAT (`r < k`) and surveys resilient graph coloring (`(3, 1)` NP-hard, `(3, r≥3)` in P); leaves `(3, 2)` open per indexed snippets.
- **Bulín–Krokhin–Opršal (2019) / Wrochna–Živný (2020):** Unconditional NP-hardness of `(2k-1)`-coloring `k`-colorable graphs -> via Observation 3 gives `(5, 2)` unconditionally NP-hard (already explicitly disclosed as post-2014 prior art in `TARGET.md`), NOT `(3, 2)` or `(4, 2)`.

## Uncovered Gaps

- Full PDF of `Kun16_phd.pdf` (`https://www.levreyzin.com/assets/pdf/Kun16_phd.pdf`) was checked via `site:` search snippets rather than full PDF text download (since `pdftotext` is unavailable on this VM).
- OpenAlex free daily IP budget was exhausted earlier; relied on S2 (3/3 citers) and Crossref (0 cites).
- `gh search code` was in shared HTTP 429 cooldown; checked `j2kun/resilient-coloring-code` metadata directly via `gh api`.
- X/Twitter not directly browsed.
