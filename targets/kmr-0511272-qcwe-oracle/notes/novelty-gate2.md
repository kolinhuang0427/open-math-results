# Gate 2 Novelty Receipt — `kmr-0511272-qcwe-oracle`

- **Checked UTC:** `2026-12-11T23:54:15Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions found across checked sources; **flag `Gil Ratsaby (2006)` S2 `#32` & `Dan Kenigsberg (2007)` PhD thesis `#30` as uncovered same-author works**)
- **Exact Target:** Kenigsberg, Mor & Ratsaby (`arXiv:quant-ph/0511272v1`, 30 Nov 2005; *Quantum Inf. Comput.* 6(7):606–615, 2006, **`DOI:10.26421/QIC6.7-4`**; note `DOI:10.1117/12.617175` is the SPIE 2005 proceeding), `main.tex` L673–677: pure-state `QCWE` query simulation `D(P) <= (n+1)T` / `R_eps(P) <= (n+1)T`, tight on `F_DJ^otimes`, plus block-`k` corollary (separable mixed-state question L671–673 excluded).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 391 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0511272" "617175" "Kenigsberg" "QCWE" "Ratsaby" --max-per-file 5 --max-total 20`
   - Result: `0` lines across `0/391` files (`0.34s`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0511272"`, `"QCWE"`, `"Kenigsberg"`.
   - Result: `counts={}` on all three queries.
3. **DOI Disambiguation & Citation Tracking:**
   - **QIC 2006 journal DOI verified via Crossref:** `DOI:10.26421/QIC6.7-4` (*Quantum advantage without entanglement*, pp. 606–615, `cited=6` Crossref, `OA W1967984846 cited_by_count=42`, `OC count=6`).
     - **All `6/6` OC DOIs of `10.26421/qic6.7-4` resolved:**
       - `2025-11-20` `10.1088/2058-9565/ae1e9a` (*Solving the travelling salesman problem using Bloch sphere encoding*)
       - `2021-02-27` `10.1109/cgo51591.2021.9370310` (*Relaxed Peephole Optimization: A Novel Compiler Optimization for Quantum Circuits*)
       - `2014-04-11` `10.1103/physrevlett.112.140507` (*Can Communication Power of Separable Correlations Exceed That of Entanglement Resource?*)
       - `2008-02-05` `10.1103/physrevlett.100.050502` (*Quantum Discord and the Power of One Qubit*)
       - `2007-10-05` `10.1103/physrevlett.99.140501` (*Quantum Key Distribution with Classical Bob*)
       - `2007-03-09` `10.1103/physrevlett.98.100503` (*Entanglement is Not Necessary for Perfect Discrimination between Unitary Operations*)
     - All `6` are orthogonal to pure-state `QCWE` query simulation $D(P) \le (n+1)T$.
   - **SPIE 2005 proceeding `DOI:10.1117/12.617175`:** `OC count=1` (`10.1088/1674-1056/ac4f54`, Chinese Phys. B).
   - **Semantic Scholar `ARXIV:quant-ph/0511272` (`32/32` citers):**
     - Verified `#32`: **`Gil Ratsaby (2006), "Quantum Advantage Even Without Entanglement"`** (`MAG:105770033`, `CorpusId:117309627`, empty venue/abstract — coauthor of KMR! Flagged uncovered below).
     - Verified `#30`: **`Dan Kenigsberg (2007), "Classicality and quantumness in quantum information processing"`** (`DBLP:phd/il/Kenigsberg07`, `CorpusId:254127045`, PhD thesis — flagged uncovered below).
     - Remaining relevant-titled citers (`2024 arXiv:2411.08119`, `2024 arXiv:2405.12382`, `2018 arXiv:1808.02222`, `2018 doi:10.1007/s11433-018-9175-2`, `2016 arXiv:1606.05283`, `2012 arXiv:1211.2491`, `2008 arXiv:0807.4490`, `2006 quant-ph/0605092`, `2006 quant-ph/0601150`) address discord/coherence/DQC1/unitary discrimination, not `D(P) <= (n+1)T` for `QCWE`.
4. **GitHub (`gh search code`):** `"QCWE"` -> noise only (usernames, PAC lists, PGP key).
5. **Web Search (`google_search`, 4 queries):** `"Quantum Advantage Even Without Entanglement"`, `"10.26421/QIC6.7" OR "Quantum Advantage without Entanglement" "606" "615"`, `"Gil Ratsaby" "Quantum Advantage" OR "entanglement"`, `"Dan Kenigsberg" "Classicality and quantumness" "oracle" OR "QCWE"` -> **0 prior proofs of $D(P) \le (n+1)T$.**

## Uncovered Gaps (Flagged for Gate 3 / Audit)

- **`Gil Ratsaby (2006)`**, *"Quantum Advantage Even Without Entanglement"* (`MAG:105770033`, `CorpusId:117309627`) — no venue, abstract, or PDF found online (0 Google hits). Same coauthor as KMR.
- **`Dan Kenigsberg (2007)`**, PhD thesis *Classicality and quantumness in quantum information processing* (`phd/il/Kenigsberg07`) — full text not retrieved online.
- `~36` of OpenAlex's `42` citers of `DOI:10.26421/qic6.7-4` overlap heavily with S2's `32` citers of `quant-ph/0511272`, but the exact set difference could not be fetched directly (`OA cites:` endpoint returned 429).
- Note DOI fix suggestion for `TARGET.md`: journal DOI is `10.26421/QIC6.7-4` (not `10.1117/12.617175`, which is the SPIE 2005 proceeding).
