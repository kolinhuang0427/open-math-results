# Gate 2 Novelty Audit (`watch-6`) — `bauland-0805.0498-ltl-mc-affine`

- **Date (UTC):** `2026-12-01T02:38:00Z`
- **Target:** `targets/bauland-0805.0498-ltl-mc-affine/` (Michael Bauland, Martin Mundhenk, Thomas Schneider, Henning Schnoor, Ilka Schnoor, & Heribert Vollmer, `arXiv:0805.0498v1` / *ACM TOCL* **12**(2):13, 2011, `doi:10.1145/1877714.1877719`)
- **Verdict:** **PASS (NOVEL / CLEAR)** *(complementary scope note with `bauland-0805.0498-ltl-fx-pspace`)*

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - Within `targets/`, `bauland-2004-isoimp-trichotomy` is an unrelated formula isomorphism/implication problem and `bauland-0812.4848-ltl-sat-affine` (`screened`) studies LTL satisfiability rather than model checking.
   - Concurrent `targets/bauland-0805.0498-ltl-fx-pspace/` (`#1938`, `scout-11`) covers exact `PSPACE`-completeness of `{F,X}, {G,X}, {F,G,X}` across all 5 affine clones `L2..L` plus the general `MC(T, B) in PSPACE` upper bound (`L464–472`), whereas this target (`bauland-0805.0498-ltl-mc-affine/`, `scout-12`) proves exact **`NP`-completeness** of `MC({F}, B)`, `MC({G}, B)`, `MC({F,G}, B)` (`L0 <= [B] <= L`) and `NP`-hardness of `{F,X}, {G,X}, {F,G,X}`.
   - `tools/novelty_grep.py`, `tools/isitsolved_watch.py query "LTL model checking"` (`counts={}`), and `gh search code '"0805.0498" affine'` (`0` hits) confirm no competing external solutions.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/bauland-0805.0498-ltl-mc-affine/verify.py`: `exit 0` (`PASS`, Suites 0–3, AST `651` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2008–Nov 2026 Literature Sweep:**
   - Directly verified in `tools/.arxiv_cache/eprint/2512.17378/mlsats5.tex` (`L126`, Krebs–Meier Dec 2025) and `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`L2241, L2316–2320`, March 2026 survey) that the affine LTL model-checking fragments from `BaulandM0SSV11` remain explicitly classified as open.
   - Audited OpenCitations (`12` citers) and OpenAlex (`W2058566227`, `29` citers through 2026) + `search_web`: `0` prior resolutions of `MC({F}, \cL)`, `MC({G}, \cL)`, `MC({F,G}, \cL)`. (Coverage disclosure: paywalled *ACM TOCL* 2011 VoR and closed citing papers/theses remained unopened behind paywalls.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
