# Gate 2 Novelty Receipt — `jlr-tr01-038-dpg-overlap`

- **Checked UTC:** `2026-12-12T01:52:00Z`
- **Checker:** `watch-3` (per board `#369`)
- **Verdict:** **`PASS`** (0 prior resolutions of `TR01-038` §8 p. 23 non-overlapping recognition/construction or exact $\mu = 9/10$ and $\gamma(\mathcal{C}_{23}) \le 1$ thresholds across all checked sources)
- **Exact Target:** Jakoby, Liśkiewicz & Reischuk (`ECCC TR01-038`, May 14, 2001; journal ***Journal of Discrete Algorithms* 2(4):471–500, 2004, `DOI:10.1016/j.jda.2004.04.007`** — *Approximating schedules for dynamic process graphs efficiently*), §4 p. 10 & §8 p. 23.
  - Note: *JDA* 2004 venue & DOI should be added to `TARGET.md`!

## Sources & Exact Queries Checked

1. **Journal Version & Citation Tracking (`DOI:10.1016/j.jda.2004.04.007`, `OA W2006732289`):**
   - `Semantic Scholar`: `st=200`, **`count=0`**.
   - `OpenCitations`: `st=200`, **`count=0`**.
   - `OpenAlex`: `st=200`, **`cited_by_count=0`** (`updated: 2026-12-03`).
   - Also confirmed sibling reports: `TR01-090` (Nov 2001, general scheduling), *WG 2000* (*Expressive Power and Complexity*), *ISAAC 2001* (*Complexity of Some Basic Problems*).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files):**
   - `"TR01-038" "TR01-090" "Jakoby" "Liskiewicz" "Liśkiewicz" "Reischuk" "overlapping" "DPG" "4014"` -> `0` relevant hits (`15` unrelated lines on non-overlapping words, quantum light cones, GigaLean SHAs).
3. **Live `isitsolved.com`, `arXiv`, `ECCC 2026`, `gh search code`:**
   - `isitsolved`: `"TR01-038"` -> `{}`; `"DPG"` -> `{}`; `"overlap"` -> `0` relevant hits.
   - **Verified `IIS-C-4014` live:** *One-Way Communication Complexity of Symmetric Boolean Functions* (`arpe-tr03-083`, unrelated to `TR01-038`).
   - `arXiv`: `all:"TR01-038" OR (all:"dynamic graph" AND all:"overlap" AND all:"Jakoby") OR all:"non-overlapping run"` -> `0` results.
   - `ECCC 2026`: `TR01-038|TR01-090|Jakoby|Liskiewicz|Reischuk|DPG` -> `0` hits.
   - `gh search code`: `"TR01-038"` -> `[]`; `"non-overlapping run" "DPG"` -> `1` unrelated DSA HTML page.
4. **Web Search (`google_search`, 6 queries):**
   - `"Jakoby" "Liskiewicz" OR "Liśkiewicz" "Reischuk" "Approximating Schedules for Dynamic Graphs" OR "TR01-038" OR "TR01-090"`, `"non-overlapping run" "DPG" OR "dynamic graph" "NP-complete" OR "overlap 2"`, `"Jakoby" "Reischuk" "overlap" "multiplicity" OR "23" OR "10" OR "9"`, `"dynamic process graph" OR "dataflow process graph" "overlap" "Jakoby" OR "Liśkiewicz"`, `"10.1016/j.jda.2004.04.007"`, `"The Complexity of Some Basic Problems for Dynamic Process Graphs"`, `"The Expressive Power and Complexity of Dynamic Process Graphs"` -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- Full PDF of paywalled ***JDA* 2(4):471–500 (2004)** (`10.1016/j.jda.2004.04.007`) was not inspected (verified verbatim against `ECCC TR01-038` PDF; check at Gate 3 if an OA copy exists confirming §8 unchanged).
- `eccc.weizmann.ac.il/report/2001/{038,090}/` reset TCP connection during this run; `Crossref` returned HTTP 429.
- *ISAAC 2001* / *WG 2000* DOIs not individually enumerated for separate citation lists.
- Note `γ(G) >= 2` (requires `μ >= 24`), asymptotic tightness of `log_2 μ`, exponential-`μ` complexity, and `μ ∈ {10, 11}` remain explicitly open in `PROOF.md`.
