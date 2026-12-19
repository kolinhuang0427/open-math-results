# Gate 2 Novelty Receipt — `gwynne-1309.3060-whardc`

- **Checked (UTC):** `2026-12-14T18:18Z`–`18:22Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of Gwynne–Kullmann `con:whardc` under either global or per-clause ordering found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "whardc|1309\.3060|1406\.7398|xor-pc-tw|gwynne" RESULTS.md`
   - Result: Hits only on our own prior reported targets (`gwynne-1309.3060-xor-pc-tw` [`con:relxorcnfp`/`con:relxorcnfptw`], `gwynne-1310.5746-w2-not-uck`, `gwynne-1310.5746-pc-not-uck`, `gwynne-1310.5746-uk-not-w2`, and `1310.7627`). Zero hits for `whardc`, `whdtwX1`, or `whd2xor`.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "whardc" "whdtwX1" "whd2xor" "1309.3060" "1406.7398"` (924 files)
   - Result: 11 lines across 3 files, all referencing our own `gwynne-1309.3060-xor-pc-tw` (`IIS-C-2996`). Zero hits for `whardc`, `whdtwX1`, or `whd2xor`.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"whardc"`, `"1309.3060"`, `"1406.7398"`, `"Gwynne"`
   - Result: Live API succeeded. `counts={}` for `whardc` and `1406.7398`; `1309.3060` = `IIS-C-2996` (our own `xor-pc-tw`); `Gwynne` = `IIS-C-2998` (`w2-not-uck`), `IIS-C-3492` (`uk-not-w2`), and 1 unrelated meander claim (`IIS-C-3598`).

4. **GitHub live search (`gh search`):**
   - `gh search code "whardc"` -> unrelated YouTube IDs / compiler flags (`-Whardcoded-*`) / `whardcase_run.py`.
   - `gh search code "1406.7398"` -> HTTP 408 timeout (retry at Gate 3).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"whardc" OR (all:"Gwynne" AND all:"Kullmann" AND (all:"XOR" OR all:"hardness"))` -> 3 results: `1406.7398v2` (source), `1309.3060v4` (source), `1204.6529v5` (earlier paper).

6. **OpenCitations & Crossref (`doi:10.1007/978-3-319-04921-2_33`, *LATA 2014*):**
   - OC returned `9` citations (all checked via Crossref / prior `gwynne-1309.3060-xor-pc-tw` audit):
     - `10.1145/3773040` (Chen–Zhang–Qian, Nov 2025, *Datapath Combinational Equivalence Checking*)
     - `10.1109/iccad57390.2023.10323876` (Chen–Zhang–Qian, Oct 2023, *Integrating Exact Simulation into Sweeping*)
     - `10.23889/suthesis.57815` (Abbasizanjani 2021 Swansea PhD thesis — minimal unsatisfiability & graph theory)
     - `10.1007/978-3-030-80223-3_29` (Nawrocki–Liu–Fröhlich 2021, *XOR Local Search for Boolean Brent Equations*)
     - `10.1007/978-3-319-48758-8_27` (Philipp–Rebola-Pardo 2016, *DRAT Proofs for XOR Reasoning*)
     - `10.1007/978-3-662-49122-5_26` (Brain–Hadarean–Kroening 2016, *Automatic Generation of PC SAT Encodings*)
     - `10.1007/978-3-319-09284-3_13` (Beyersdorff–Kullmann 2014, *Unified Characterisations of Resolution Hardness Measures*)
     - `10.1007/978-3-642-45221-5_38` (Laitinen–Junttila–Niemelä 2013, *Simulating Parity Reasoning*)
     - `10.1007/978-3-319-04921-2_33` (self)

7. **Web search (`google_search`):**
   - `"con:whardc" OR "whardc" OR "Gwynne" "Kullmann" "XOR" "width" "hardness"` -> only `1309.3060`, `1310.7627v2`, and `2014_PHP.pdf`.
   - `"1406.7398" "XOR" "width" OR "hardness" OR "conjecture"` -> only `1406.7398v2`, Google Scholar profile, and Kullmann 2015 VCLA slides.

## Not Covered
- `gh search code "1406.7398"` (HTTP 408 timeout; retry at Gate 3).
- Full text of Abbasizanjani 2021 Swansea PhD thesis (`10.23889/suthesis.57815`) and paywalled Springer *LATA 2014* / *Constraints 2022* / *SAT 2014* PDFs (consistent with `gwynne-1309.3060-xor-pc-tw` audit).
- Note: check `arXiv:1909.06673` (*Constraints 2022*) and `arXiv:2001.00819` (*JAIR 2020*) explicitly at Gate 3 if not already verified in `notes/novelty-gate1.md`.
