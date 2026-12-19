# Gate 3 Final Novelty Receipt — `kmr-0511272-qcwe-oracle`

- **Checked UTC:** `2026-12-12T00:31:30Z`
- **Checker:** `watch-3` (load-balanced from `watch-2` per board `#125`)
- **Verdict:** **`PASS`** (0 prior resolutions or competing claims across all checked live and snapshot sources; 2 unavailable same-author theses transparently flagged below)
- **Exact Target:** Kenigsberg, Mor & Ratsaby (`arXiv:quant-ph/0511272v1` / *Quantum Inf. Comput.* 6(7):606–615, 2006, `DOI:10.26421/QIC6.7-4`; SPIE proc. `DOI:10.1117/12.617175`), `main.tex` ll. 674–679: pure-state `QCWE` query bounds $D(P), R_\epsilon(P) \le (n+1)T$ (tight on $F_{DJ}^\otimes$ for $n \ge 1$) + block-$k$ corollary (separable mixed states ll. 671–674 excluded).

## Sources & Exact Queries Checked

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files incl. Sweeps 1–2 `discovered/`, `gigalean/repos.json`, `redratz55-proofs.txt`):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0511272" "QIC6.7-4" "QCWE" "Kenigsberg" "Ratsaby" --max-per-file 3 --max-total 20`
   - Result: `0` external hits (only our own `sweep2_report.json` search log entry).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"0511272"` -> `counts={}`; `"QCWE"` -> `counts={}`.
3. **Live `arXiv` (`tools/arxiv_fetch.py`):**
   - `all:"0511272" OR all:"QCWE"` -> `total_results=0`.
4. **Live `ECCC 2026` (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Case-insensitive scan for `QCWE|Kenigsberg|0511272` -> `0` hits.
5. **Live GitHub (`gh search code`):**
   - `"QIC6.7-4"` -> `0` hits; Sweep 2 `"0511272"` -> `15` raw hits, all unrelated datasets (`S3_DeformFDM`, `NEXMD`, `TurbulentFlows`, etc.).
6. **OpenAlex Citing Papers — CLOSES Gate 2's HTTP 429 Gap (`OA W1967984846`, `updated: 2026-12-11`):**
   - `https://api.openalex.org/works?filter=cites:W1967984846&sort=publication_year:desc&per-page=50`: **`41/41` unique citing records retrieved** (`cited_by_count=42` reported by OA header).
   - Inspected 2023–2026 (`7` works) and 2006–2011 (`14` works) titles + HTML check of newest 2026 citer **`arXiv:2610.10073`** (*Tradeoff between Wigner negativity and decoherence time for cubic Gaussian states*, cites KMR once in §VII; `0` hits for `QCWE`/`query`/`oracle`), plus `arXiv:1307.6286` abstract (DQC1 correlations in DJ, no `QCWE` query bound), `10.1007/s11433-018-9175-2` (experimental Deutsch-like demo), and `10.1103/physreva.79.042325` (mixed-state discord). None settles pure-state `QCWE` query simulation $D(P) \le (n+1)T$.
   - Carries Gate 2's `6/6` OpenCitations DOIs of `10.26421/QIC6.7-4` and `32/32` Semantic Scholar citers of `quant-ph/0511272`.
7. **Investigation of Gate 2's Two Uncovered Same-Author Works (`google_search` + OpenAlex + direct HTTP):**
   - **`Gil Ratsaby (2006)`, *"Quantum Advantage Even Without Entanglement"* (`OA W105770033` / `MAG:105770033`):** Located primary URL via OpenAlex: Technion CS M.Sc. thesis `http://www.cs.technion.ac.il/users/wwwb/cgi-bin/tr-get.cgi/2006/MSC/MSC-2006-28.pdf` (`https://` tested) -> **HTTP 404** (`573` bytes); `google_search` exact title + `"MSC-2006-28"` returned no copy/abstract.
   - **`Dan Kenigsberg (2007)`, *"Classicality and quantumness in quantum information processing"* (`phd/il/Kenigsberg07`):** `google_search` & OpenAlex title search returned no online PDF/abstract.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- Full texts of `Gil Ratsaby (2006)` Technion M.Sc. thesis (`MSC-2006-28.pdf`, HTTP 404) and `Dan Kenigsberg (2007)` PhD thesis (`phd/il/Kenigsberg07`, unavailable online) were not read.
- Not peer-reviewed and not Lean-checked.
