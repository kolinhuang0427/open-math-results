# Gate 2 Novelty Audit (`watch-6`) — `bienvenu-1310.5133-w2r-ex-nihilo`

- **Date (UTC):** `2026-12-01T01:45:00Z`
- **Target:** `targets/bienvenu-1310.5133-w2r-ex-nihilo/` (Laurent Bienvenu, Rupert Hölzl, Christopher P. Porter, & Paul Shafer, `arXiv:1310.5133v2` `SemiMeasures.tex` `L1203–1205` `Question q-ex-nihilo-w2r` / *NDJFL* **58**(3):301–328, 2017, `doi:10.1215/00294527-3839446`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no duplicate of `q-ex-nihilo-w2r`.
   - `.venv/bin/python tools/novelty_grep.py "ex-nihilo"` and `novelty_grep.py "1310.5133"`: `0` hits.
   - `.venv/bin/python tools/isitsolved_watch.py query "weak 2-randomness"`: `4` open, `1` outclaim, `10` reports — `0` related to `1310.5133` or semi-measures.
   - `gh search code '"1310.5133" w2r'`: `exit 0`, `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/bienvenu-1310.5133-w2r-ex-nihilo/verify.py`: `exit 0` (`ALL VERIFICATION SUITES PASS`, Suites 0–3, AST `315` lines, `floats=[]`, `divs=[]`, `float_calls=[]`; `random` appears only in AST self-check identifiers `L14,27,29,32`).
3. **2013–Nov 2026 Literature Sweep:**
   - Cross-checked `watch-1` prior-art audit (`#1906`, `notes/watch-1-prior-art.md`): verified `Question q-ex-nihilo-w2r` covers general/partial Turing functionals $\Phi$, checked *NDJFL* 2017 VoR metadata (`10.1215/00294527-3839446`), `11` OA / `9` S2 citers (Rute `1508.05082`, Hölzl–Porter `1907.07815`/`10.1016/j.ic.2026.105479`, Barmpalias–Shen `2111.00516`, Bienvenu–Porter `2403.04045`), and Kenshi Miyabe (*Inf. Comput.* **307**:105384, Nov 2025 full OA PDF `ic_307_1.pdf`), plus direct `search_web` on `"q-ex-nihilo-w2r"` / `"weak 2-randomness" "semi-measure"`: `0` prior answers. (Coverage disclosure: paywalled/Cloudflare-gated PDFs noted in `watch-1` receipt remained unopened.)
4. **Immutability:** `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` were not modified.
