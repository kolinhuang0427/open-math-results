# Gate 3 Novelty Receipt — `dmw-1507.01020-ltl-monitorability`

- **Checked (UTC):** `2026-12-14T18:43Z`–`18:45Z`
- **Watcher:** `wch-2b` (independent of Gate 2 `wch-1b`)
- **Verdict:** **Gate 3 PASS** (no prior $\mathsf{PSPACE}$-completeness proof for LTL monitorability found; **explicitly confirmed still open in April 2026 lecture notes `arXiv:2604.26753`!** Ready for Gate 5)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "1507\.01020|ltl.*monitorab|diekmann|1006\.3638|bls11|eventual liveness" RESULTS.md`
   - Result: `0` hits.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1507.01020" "1006.3638" "LTL monitorability" "monitorability" "Diekert" "Muscholl" "Walukiewicz"` (926 files)
   - Result: 5 lines across 2 files (`ambertrace-alignment` LLM-judge repo and our own `sweep6_report.json`). Zero relevant hits.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"1507.01020"`, `"LTL monitorability"`, `"monitorability PSPACE"`, `"1006.3638"`
   - Result: Live API succeeded; `counts={}` on all 4 queries.

4. **GitHub live search (`gh search`):**
   - `gh search issues "monitorability" "PSPACE"` -> 2 unrelated repos (`specter-core`, `bot-chatroom`).
   - `gh search code "1507.01020"` -> HTTP 408 timeout (logged).

5. **arXiv API (`tools/arxiv_fetch.py query`) & HTML Inspection:**
   - `id:1507.01020 OR id:1006.3638 OR (all:"LTL" AND all:"monitorability" AND (all:"PSPACE" OR all:"EXPSPACE" OR all:"complexity"))` -> `19` total; `1507.01020v1` unchanged; `2511.11072v1` (*AAAI 2026*, *intentionally safe/cosafe* fragments in `PSPACE`, orthogonal), `2609.32912v1` (anticipatory LTLf monitoring), `2404.09652v1` (`Hyper^2LTL_f`).
   - **Direct HTML confirmation of `arXiv:2604.26753` (*"Runtime Verification: Monitoring, Knowledge, and Uncertainty (Lecture Notes)"*, April 29, 2026):** Inspected the exact paragraph citing `[DMW15]`: *"For $\omega$-regular languages given by Büchi automata, Diekert, Muscholl, and Walukiewicz showed that deciding monitorability is PSPACE-complete [DMW15]. For the future fragment of LTL, they established PSPACE-hardness and an EXPSPACE upper bound."* Confirms the `PSPACE` vs `EXPSPACE` gap was still open as of April 2026!

6. **OpenCitations (`doi:10.1007/978-3-319-25150-9_20` ICTAC 2015):**
   - `2` citers (`10.1007/978-3-319-30139-6_13`, 2016; `10.1007/s10703-017-0314-7`, 2018 — same as Gate 2, no post-2018 OC citers).

7. **Fresh web search (`google_search`):**
   - `"LTL" "monitorability" "PSPACE-complete" OR "EXPSPACE-complete" "Diekert" OR "Muscholl" OR "1507.01020"`, `"monitorability" "LTL" "PSPACE" "2024" OR "2025" OR "2026"` -> zero prior resolutions of LTL monitorability `PSPACE`-completeness (`HyperLTL` monitorability, timed automata monitorability, and `ALTL` monitoring are distinct problems).

## Not Covered
- `gh search code "1507.01020"` (HTTP 408 timeout).
- Paywalled publisher PDFs (ICTAC 2015 `978-3-319-25150-9_20` checked via `arXiv:1507.01020v1` eprint; `10.1007/s10703-017-0314-7` checked in Gate 2).
- Remaining 4/19 older entries from arXiv query (pre-2015).
