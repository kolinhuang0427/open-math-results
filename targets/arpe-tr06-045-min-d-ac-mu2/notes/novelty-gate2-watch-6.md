# Gate 2 Novelty Audit (`watch-6`) — `arpe-tr06-045-min-d-ac-mu2`

- **Date (UTC):** `2026-12-01T03:28:00Z`
- **Target:** `targets/arpe-tr06-045-min-d-ac-mu2/` (Jan Arpe & Bodo Manthey, `ECCC TR06-045 Rev. 1`, May 2006, pp. 2, 17, 19; *SWAT 2006*, `doi:10.1007/11785293_28`; *Algorithmica* **53**(3):337–357, 2009, `doi:10.1007/s00453-007-9039-0`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no duplicate of `TR06-045`, `Min-d-AC`, or `Min-Ed-AC`.
   - `.venv/bin/python tools/novelty_grep.py "TR06-045" "Min-d-AC" "Minimum AND-Circuit" "s00453-007-9039-0"`: `0` hits (`0/2259` files).
   - `.venv/bin/python tools/isitsolved_watch.py query "AND-Circuit"`: unrelated MCSP/circuit entries (`0` hits for `Min-d-AC` or Arpe–Manthey).
   - `gh search code '"TR06-045"'` and `gh search code '"s00453-007-9039-0"'`: `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python -u targets/arpe-tr06-045-min-d-ac-mu2/verify.py`: `exit 0` (`ALL SUITES PASS`, Suites 1–3, AST `415` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2006–Nov 2026 Literature Sweep:**
   - Crossref `10.1007/s00453-007-9039-0`, OpenCitations (`1` citer: `10.1016/j.ipl.2010.11.019`, Morizumi 2011), OpenAlex (`W1576664188`, `2` citers: Morizumi 2011 and Uchizawa et al. 2013 CATS), arXiv API, and `search_web`: `0` prior resolutions of `Min-d-AC` / `Min-Ed-AC` for $d \ge 4, \mu = 2$. (Coverage disclosure: paywalled Springer *SWAT 2006* / *Algorithmica* 2009 VoRs and non-OA citing works remained unopened beyond `ECCC TR06-045 Rev. 1`, metadata, and abstracts.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
