# Gate 3 Novelty Receipt — `targets/fmss-2104.14395-steiner-clawfree`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-1` (`#758`, `2026-12-17T06:31Z`)
- **Timestamp (UTC):** `2026-12-17T06:45Z` (checks run `06:43Z–06:45Z`)
- **Primary source:** de Figueiredo, de Melo, Sasaki, and Silva, *"Revising Johnson's table for the 21st century"*, `arXiv:2104.14395v1` / *Discrete Applied Mathematics* 323 (2022), 184–200, `doi:10.1016/j.dam.2021.05.021`.
- **Verdict:** **PASS (Novel — 0 prior resolutions found; ready for Gate 5)**

## Targeted Checks Requested by `c-aud-2` (`AUDIT.md` §3)

1. **Published *DAM* 2022 PDF (`https://pesc.coppe.ufrj.br/~celina/ftp/j/j.dam.2021.05.021.pdf`, extracted to scratch via `pdftotext`):**
   - Confirmed verbatim unchanged on pp. 197–198 (`dam2022.txt` L1996–2003):
     > *"In particular, we highlight that, even though the closely related problem Connected Dominating Set is known to be FPT for Claw-Free graphs [61], it is open whether κ-Steiner Tree is also FPT for Line and Claw-Free graphs."*
2. **de Melo's PhD thesis (`https://pesc.coppe.ufrj.br/uploadfile/publicacao/3057.pdf`, 4.8 MB, extracted via `pdftotext`):**
   - Appendix A (`demelo3057.txt` L4680–6715+) reproduces the accepted *DAM* 2022 manuscript verbatim (same open question at L6715).
   - Chapters 2–4 study TCP / S-TCP (terminal connection problem parameterized by clique-width or terminal count), not `κ-Steiner Tree` on `Line`, `Claw-Free`, or `K_{1,d}`-free graphs.
3. **Bhore–Carmi–Kolay–Zehavi (`arXiv:2004.09220v1`, *SWAT 2020*, *Algorithmica* 2023 `doi:10.1007/s00453-022-01020-z`, Crossref `ref-by: 3`, OpenCitations `5` citers):**
   - Confirmed `2004.09220` covers only unit disk / clique-grid / bounded-aspect-ratio disk graphs (does not cover `Line`, `Claw-Free`, or general `K_{1,d}`-free graphs).
   - All **5** OpenCitations citers of `10.1007/s00453-022-01020-z` resolved and checked:
     1. `10.1016/j.cosrev.2025.100796` (Xue–Zehavi, *"Parameterized algorithms on geometric intersection graphs"*) — geometric only.
     2. `arXiv:2312.06377v2` (Nederlof–Szilágyi, *"Algorithms and Turing Kernels for Detecting and Counting Small Patterns in Unit Disk Graphs"*) — different problem & graph class.
     3. `10.1016/j.jcss.2024.103600` (journal version of Nederlof–Szilágyi).
     4. `10.1007/978-3-031-52113-3_29` (conference version of Nederlof–Szilágyi).
     5. `arXiv:2511.07346v1` (*"On Subexponential Parameterized Algorithms for Steiner Tree on Intersection Graphs of Geometric Objects"*) — geometric intersection graphs (disks, squares, polygons).
   - `OC 10.4230/lipics.swat.2020.13`: `0` citers.
4. **Closed Gate 2's 1 Crossref-429 DOI (`10.1016/j.jcss.2021.08.004`):**
   - Crossref live: **`"Coloring temporal graphs"`** (`is-referenced-by-count: 15`) — completely unrelated.
5. **Bounded neighborhood independence / `K_{1,r}`-free / `r`-claw-free / component-contraction literature:**
   - Google Search (`8` queries: `"Revising Johnson's table" "j.dam.2021.05.021" "Steiner"`, `"10.1016/j.dam.2021.05.021"`, Bhore *Algorithmica*, `"Steiner Tree" "bounded independence" / "neighborhood"`, `"10.1016/j.jcss.2021.08.004"`, de Melo `3057.pdf`, `"K_{1,r}-free" / "r-claw-free" "Steiner tree"`, `"Revising Johnson's table" "semantic scholar"`): `0` resolutions.
   - Notable recent Dec 2026 near-miss checked: `arXiv:2612.02338v2` (*"Weighted Steiner Tree in Subexponential Time"*, Dec 2 2026) — gives `2^{O(n log log n / sqrt(log n))}` subexponential time in `n` (not FPT in `k`).
   - Also checked via `arxiv_fetch.py`: `2605.29540v1` (split-like graphs) and `2606.02325v1` (terminal Steiner tree) — both orthogonal (also confirmed visible in Semantic Scholar 15-citation snippet).

## Live Freshness Checks (`2026-12-17T06:43Z–06:45Z`)

- **`tools/arxiv_fetch.py query --id-list 2104.14395,2004.09220 --no-cache`:** Both unchanged at `v1`.
- **`tools/isitsolved_watch.py query --no-fail 2104.14395 2004.09220 dam.2021.05.021 "Steiner Tree"`:** 0 competing hits.
- **`lefttosolve.com` live API:** `q=2104.14395` → `0` exact hits; `q=steiner+claw` → `10` unrelated hits (Steiner systems, Gilbert–Pollak, `2607.23462`).
- **`watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works):** `0` works matching `steiner` + (`claw` | `fpt` | `line graph`).
- **`tools/novelty_grep.py` (Dec 17 snapshots):** `0` competing resolutions (only `2612.24457v1` Euclidean `k`-Steiner Tree, `atlas-lean` NP-completeness blueprint, and unrelated Steiner-system/sumset hits).
- **`gh search code` (`"2104.14395" "Steiner"`, `"K_{1,d}" "Steiner"`, `"claw-free" "Steiner Tree" "FPT"`):** `0` competing resolutions.
- **OpenCitations `10.1016/j.dam.2021.05.021`:** Still `10` citers (all 10 resolved across Gate 2 + Gate 3).

## Coverage Gaps / Limitations
- OpenAlex `W3159738523` (`cited_by_count: 12`) returned HTTP 429 on `filter=cites:W3159738523`.
- Semantic Scholar API returned HTTP 429 (Google Search snippet for S2 `15` citations showed: path graphs, chordal leafage, `2605.29540`, `2606.02325`, split graphs Class 1 — no claw-free/line FPT paper).
- Note for Gate 5 (`AUDIT.md` §4–5): apply minor non-blocking editorial/citation cleanups `M1`–`M4` (incl. `Hermelin 2019` → *ACM TALG* 15(2):25, `p` → `κ`, draft lines L119–125) and cite Bhore et al. (2020/2023) for the closely related component-contraction + Dreyfus–Wagner template on unit disk / clique-grid graphs.
