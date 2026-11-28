# Gate 2 Novelty Check — `sheshadri-2611.03554-open` (`watch-1`)

- **Target:** `targets/sheshadri-2611.03554-open/TARGET.md`
- **Source:** `arXiv:2611.03554v1` (`cs.CC`, submitted 2026-11-02), Karthik Sheshadri, *Determinant boundaries and gaps in determinantal complexity*, Section 7.1–7.2 (Proposition 7.3, `forbidden_value.tex` L254–258) & Section 20 (`\label{sec:questions}`, `main.tex` L329–374): $\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$ and $7 \le \operatorname{dc}(Q_{3,1}) \le 8$.
- **Checked (UTC):** `2026-11-28T06:53:47Z` to `2026-11-28T06:56:39Z`
- **Verdict:** **PASS** (no prior determination of $\operatorname{dc}(Q_{3,0})$ or narrowing of $\operatorname{dc}(Q_{3,1})$ found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.03554" "Sheshadri" "Q_{3,0}"`
   - Result: `6` lines across `3/1131` files — `watch/snapshots/arxiv/citing_papers.{json,md}` (`cited_by=0`, `S2=0` for `sheshadri-2611.03554-open`) and `watch/snapshots/discovered/brienteth__p-vs-np-gct.json` (`paper_dc_perm4/`, which treats the $4 \times 4$ permanent, not $Q_{3,0}$). Zero matches in `1337-solved-conjectures`, `erdosproblems`, `eccc`, or `mathoverflow`.

2. **Live `1337isnot1337/solved-conjectures` & GitHub (`gh`):**
   - `main`: `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (`0` hits).
   - `research`: `e2e7a43e4a021543cf7d1f7a400b50ad03de60de` (`Index optimized coverage dual and structural obstruction`, touching only `research/erdos-triangle-free-bipartization/REVIEW-INDEX.md`).
   - `gh search prs "2611.03554"` -> `[]`; `gh search issues "2611.03554"` -> `[]`.
   - `gh search code '"2611.03554"'` -> `[]`; `gh search code "dc(Q_"` -> `[]`; `gh search code "Q_{3,0}"` -> unrelated JS/C++/Verilog matches only.
   - `gh search code "2611.03554"` (unquoted) -> 2 false positives (`ehijano/rss_fetch` cs.CC feed, `Michal-Suhak/communication-methods-benchmark` CSV).
   - `gh search code "Sheshadri" "determinantal complexity"` -> inspected `openai/math` (`VP-and-VNP-are-different-November-23-2026/build/references.tex`), `anantgupta2/AI-hard/data/pilot/108/downstream.md`, `scottcochran/anthropic-vp-vnp/diagrams/src/paper-facts.json`, and `Develata/AI-Barking/docs/2611/1123/sources/a-paper-pdf.txt`: all cite Sheshadri's earlier `2606.13628` (power-sum) and `2610.40484` (odd-char permanent) papers only (`0` hits for `2611.03554`, `Q_{3,0}`, or `Q_{3,1}`).

3. **arXiv, Zenodo, Crossref, ECCC & Complexity Venues:**
   - `https://arxiv.org/abs/2611.03554` -> `[v1]` (`arXiv:2611.03554v1`), sole version submitted by Karthik Sheshadri.
   - `https://zenodo.org/api/records?q=2611.03554` -> `0` hits.
   - `https://zenodo.org/api/records?q=Sheshadri+AND+%22determinantal+complexity%22` -> `6` hits, all distinct papers (`23274251` power-sum, `23936889`/`24124959` $\operatorname{dc}(\operatorname{perm}_4)=15$, `23353575` Fermat slices, `24484654` $\operatorname{dc}(\operatorname{perm}_5)\ge 23$, `21479433` $3\times 3$ MM).
   - `https://api.crossref.org/works?query=2611.03554&rows=5` -> `[]`.
   - `search_web`: `site:eccc.weizmann.ac.il "2611.03554" OR ("Sheshadri" "determinantal complexity") OR ("Q_{3,0}" "determinantal")` -> `0` indexed matches for `2611.03554`/`Q_{3,0}` (only older Sheshadri ECCC reports `TR26-275`, `TR26-309`); general web -> only `arXiv:2611.03554v1` itself.
