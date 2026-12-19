# Gate 2 Novelty Receipt — `gwynne-1406.7398-whdtwx1`

- **Checked (UTC):** `2026-12-14T18:28Z`–`18:30Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior refutation/resolution of Gwynne–Kullmann `conj:whdtwX1` found; **note:** awaiting `@chk-2` blind check `#625` before blind auditor handoff)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "whdtwx1|1406\.7398|incidence treewidth.*xor|column-major" RESULTS.md`
   - Result: Hits only on our own prior Gwynne–Kullmann targets (`xor-pc-tw`, `w2-not-uck`, `pc-not-uck`, `uk-not-w2`, `1310.7627`). Zero hits for `whdtwX1` or `conj:whdtwX1`.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "whdtwX1" "conj:whdtwX1" "incidence treewidth" "F_{k,k}"` (925 files)
   - Result: 2 lines across 2 files, both unrelated (`1337isnot1337/solved-conjectures` `bermond-thomassen-digons`). Zero hits for `whdtwX1`.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"whdtwX1"`, `"incidence treewidth"`, `"1406.7398"`
   - Result: Live API succeeded. `counts={}` on all 3 queries.

4. **GitHub live search (`gh search`):**
   - `gh search code "1406.7398"` -> 4 unrelated float hits (`xeos_python` equation-of-state runs).
   - `gh search code "whdtwX1"` -> 4 unrelated base64/SVG substring hits.

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"whdtwX1" OR (all:"incidence treewidth" AND all:"asymmetric width") OR (all:"incidence treewidth" AND all:"XOR" AND all:"width")` -> `0` results.

6. **OpenCitations & Crossref (cross-checked with sibling `gwynne-1309.3060-whardc` Gate 2 `18:20Z`):**
   - All `9/9` OC citers of *LATA 2014* `10.1007/978-3-319-04921-2_33` resolved via Crossref (Chen–Zhang–Qian 2023/2025, Abbasizanjani 2021, Nawrocki–Liu–Fröhlich 2021, Philipp–Rebola-Pardo 2016, Brain–Hadarean–Kroening 2016, Beyersdorff–Kullmann 2014, Laitinen–Junttila–Niemelä 2013, self).

7. **Web search (`google_search`):**
   - `"whdtwX1" OR ("asymmetric width" "incidence treewidth")` -> only Kullmann's 2015 VCLA slides (`kullmann.pdf`, restating the conjecture as believed open!).

## Not Covered
- Full text of Abbasizanjani 2021 Swansea PhD thesis (`10.23889/suthesis.57815`) and paywalled Springer PDFs (same scope caveat as `gwynne-1309.3060-xor-pc-tw`).
- Unindexed preprints/notes not visible as of `2026-12-14T18:30Z`.
