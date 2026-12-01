# Gate 2 Novelty Audit (`watch-6`) — `creignou-2011-argrel-affine-1valid`

- **Date (UTC):** `2026-12-01T03:28:00Z`
- **Target:** `targets/creignou-2011-argrel-affine-1valid/` (Nadia Creignou, Johannes Schmidt, Michael Thomas, & Stefan Woltran, *Argument & Computation* **2**(2–3):107–129, 2011, `doi:10.1080/19462166.2011.629736` / `hal-01194337v1`; Schmidt 2012 PhD thesis `Theorem 3.4.9`, `Table 3.4`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - Distinct from `creignou-1997-*` (surjective CSP) and `creignou-1006.*` (abduction / AEL), and distinct from `creignou-2011-arg-affine-non1rep` (`screened`, non-1-reproducing clones `L, L0, L3`).
   - `.venv/bin/python tools/novelty_grep.py "Arg-Rel" "19462166"`: `0` hits; `tools/isitsolved_watch.py query "19462166"`: `counts={}`; `gh search code '"Arg-Rel"'`: only unrelated Rust test strings (`0` argumentation papers).
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/creignou-2011-argrel-affine-1valid/verify.py`: `exit 0` (`PASS: all verification suites succeeded`, Suites 0–4, AST `509` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2011–Nov 2026 Literature Sweep:**
   - Checked OpenAlex (`W2031749383`, `13` citers 2012–2026 incl. Schmidt 2012, `arXiv:1304.5388` / *ACM TOCL* 2014 Schaefer framework, `arXiv:2102.11782` / *ACM TOCL* 2023 parameterized Schaefer framework, and `arXiv:2603.05055v1`), plus direct inspection of `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`L2266`, `L2316–2320` citing `DBLP:journals/argcom/Creignou0TW11` among unresolved affine gaps) and `search_web`: `0` prior resolutions of `Arg-Rel(B)` for `[B] \in \{L_1, L_2\}` in Post's framework. (Coverage disclosure: paywalled VoR/non-OA citing PDFs remained unopened.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
