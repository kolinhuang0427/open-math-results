# Gate 2 Novelty Audit (`watch-6`) — `kullmann-1505.02318-fch-smarandache`

- **Date (UTC):** `2026-12-01T01:45:00Z`
- **Target:** `targets/kullmann-1505.02318-fch-smarandache/` (Oliver Kullmann & Xishun Zhao, `arXiv:1505.02318v2`, `1505.tex` Section 5 `Conjecture con:S2exact` `L2449–2451`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no prior target on `con:S2exact` or `FCH(k) = S_2(k)`.
   - `.venv/bin/python tools/novelty_grep.py "con:S2exact"` and `novelty_grep.py "FCH(k)"`: `0` hits; `novelty_grep.py "1505.02318"`: `3` index entries on `kullmann-1010.5756-matching-lean-literal-degree` only.
   - `.venv/bin/python tools/isitsolved_watch.py query "Smarandache"`: `1` unrelated conjecture (`SmarandacheWellinPrime`).
   - `gh search code '"1505.02318" Smarandache'`: `exit 0`, `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/kullmann-1505.02318-fch-smarandache/verify.py`: `exit 0` (`PASS`, Suites 0–3, AST `162` lines, `floats=[]`, `truedivs=[]`, `float_calls=[]`, `rands=[]`).
3. **2015–Nov 2026 Literature Sweep:**
   - Directly inspected cached `tools/.arxiv_cache/eprint/1604.01288/main.tex` (`L1467` `\maxsmarh` macro definition only) and `2003.03639/2022_2MU_arXiv_01.tex` (`L382` macro definition only).
   - Cross-checked `watch-3` prior-art audit (`#1900`, `notes/watch-3-prior-art.md`: `0` resolutions across `1408.0629v5`, `1604.01288`, `2003.03639v3`, `2603.10944v1`, Peitl–Szeider, OEIS `A007843`/`A062289`/`A257503`, `mathesis-papers/oeis-a094373-*`) and ran `search_web` on `"FCH(k)" / "con:S2exact" / "Smarandache primitive numbers" "hitting"`: `0` prior proofs.
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
