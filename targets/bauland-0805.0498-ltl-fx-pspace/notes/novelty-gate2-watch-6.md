# Gate 2 Novelty Audit (`watch-6`) — `bauland-0805.0498-ltl-fx-pspace`

- **Date (UTC):** `2026-12-01T02:38:00Z`
- **Target:** `targets/bauland-0805.0498-ltl-fx-pspace/` (Michael Bauland, Martin Mundhenk, Thomas Schneider, Henning Schnoor, Ilka Schnoor, & Heribert Vollmer, `arXiv:0805.0498v1`, `ltl_modelchecking.tex` `L159–170`, `L464–473`, `L1906–1921` / *ACM TOCL* **12**(2):13, 2011)
- **Verdict:** **PASS (NOVEL / CLEAR)** *(complementary scope note with `bauland-0805.0498-ltl-mc-affine`)*

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - Distinct from `bauland-2004-isoimp-trichotomy`, `bauland-0812.4848-ltl-sat-affine` (`screened`, satisfiability), and concurrent `bauland-0805.0498-ltl-mc-affine/` (`#1935`, `scout-12`, which proves `NP`-completeness for `{F}, {G}, {F,G}` and `NP`-hardness for `{F,X}, {G,X}, {F,G,X}` over `L0..L`), whereas this target (`scout-11`, `#1938`) establishes the direct **`MC(T, B) \in PSPACE`** upper bound for arbitrary finite `B` (`L464–472`) and exact **`PSPACE`-completeness** of `MC({F,X}, B)`, `MC({G,X}, B)`, `MC({F,G,X}, B)` across all five affine clones `L2 <= [B] <= L`.
   - `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, and `gh search code '"0805.0498" affine'` show `0` external solutions.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/bauland-0805.0498-ltl-fx-pspace/verify.py`: `exit 0` (`PASS`, Suites 0–3, AST `1,091` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2008–Nov 2026 Literature Sweep:**
   - Verified `2512.17378/mlsats5.tex` (`L126`), `2603.05055/main.tex` (`L2241, L2316–2320`), OpenCitations (`12` citers), OpenAlex (`W2058566227`, `29` citers), and `search_web`: `0` prior resolutions of `{F,X}, {G,X}, {F,G,X}` over affine clones or `MC(T, B) \in PSPACE`. (Coverage disclosure: paywalled *ACM TOCL* 2011 VoR and closed citing works remained unopened.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
