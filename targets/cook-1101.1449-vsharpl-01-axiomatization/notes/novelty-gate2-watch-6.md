# Gate 2 Novelty Audit (`watch-6`) — `cook-1101.1449-vsharpl-01-axiomatization`

- **Date (UTC):** `2026-12-01T04:25:00Z`
- **Target:** `targets/cook-1101.1449-vsharpl-01-axiomatization/` (Stephen A. Cook & Lila A. Fontes, `arXiv:1101.1449v1` `conclusion.tex` `L69–79` / *CSL 2010* `doi:10.1007/978-3-642-15205-4_21` / *LMCS* `8(1:25)`, 2012, `doi:10.2168/lmcs-8(1:25)2012`)
- **Verdict:** **PASS (NOVEL / CLEAR)** *(with `TARGET.md` `L39` $FAC^0$ `0-1` reduction vs `[Fontes09]` NTM-branching scope note)*

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no duplicate of `1101.1449` or `V#L` `0-1` axiomatization (`cook-*` covers only `1208.2721`, `2004`, `1987`, `1979`).
   - `.venv/bin/python tools/novelty_grep.py "1101.1449" "V#L" "Fontes"`: `0` relevant hits.
   - `.venv/bin/python tools/isitsolved_watch.py query "1101.1449"` (`counts={}`) and `"matrix powering"` (`0` bounded-arithmetic hits).
   - `gh search code '"1101.1449" matrix'`: `exit 0`, `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/cook-1101.1449-vsharpl-01-axiomatization/verify.py`: `exit 0` (`PASS`, Suites 0–3, AST `417` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2010–Nov 2026 Literature Sweep:**
   - Verified `tools/.arxiv_cache/eprint/1101.1449/conclusion.tex` (`L69–79`) verbatim.
   - Checked Crossref `10.2168/lmcs-8(1:25)2012`, OpenCitations (`30` citers), directly inspected `tools/.arxiv_cache/eprint/1811.04313/Uniform_DET_fullpage.tex` (`L514–518`, `L3493`, `L4323`, Tzameret–Cook *JACM* 2021), cross-checked `notes/lit-check.md` (`53` OpenAlex citers incl. Lê 2014 thesis and *APAL* 2026 `10.1016/j.apal.2026.103852`), and ran `search_web`: `0` prior proofs of $V\#L_{01} \vdash V\#L$ over $VTC^0$. (Coverage disclosure: paywalled/non-OA citing PDFs remained unopened beyond abstracts/preprints.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
