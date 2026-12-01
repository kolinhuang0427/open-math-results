# Gate 2 Novelty Audit (`watch-6`) — `pauly-1102.3151-p1-meet-irreducible`

- **Date (UTC):** `2026-12-01T02:38:00Z`
- **Target:** `targets/pauly-1102.3151-p1-meet-irreducible/` (Arno Pauly, `arXiv:1102.3151v2` `multivalued-mscs-arxiv.tex` `Question question:1p1` `L716–719` / *MSCS* **27**(3):376–404, 2017, `doi:10.1017/S0960129515000262`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no duplicate of `1102.3151` or meet-irreducibility of $1 \in \mathfrak{P}_1$.
   - `.venv/bin/python tools/novelty_grep.py "1102.3151"`, `"meet-irreducible"`, `"Pauly"`: `0` hits.
   - `.venv/bin/python tools/isitsolved_watch.py query "Pauly"` / `"Weihrauch"`: `0` relevant hits (`2` unrelated QMA/crypto entries).
   - `gh search code '"1102.3151"'`: `exit 0`, only bibliography/SVG matches (`LudovicPatey/rmzoo`, `dlvu`), `0` proofs/refutations.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/pauly-1102.3151-p1-meet-irreducible/verify.py`: `exit 0` (`ALL VERIFICATION SUITES PASS`, Suites 1–4, AST `293` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2011–Nov 2026 Literature Sweep (Crossref, OpenCitations, OpenAlex, arXiv, Web):**
   - Crossref `10.1017/S0960129515000262`: *Many-one reductions and the category of multivalued functions*.
   - OpenCitations (`5` citers) and OpenAlex (`W2274241674`, `19` listed / `22` cited_by_count): directly inspected open-access eprints/PDFs of key follow-ups — `arXiv:1401.2861v2` (`functionspaces2.tex`), `arXiv:1707.03202` (`Chapter_BGP.tex`), `lmcs-14(4:4)2018` (`lmcs2018.pdf`, `36` pp., only Medvedev/Weihrauch $\mathcal{W}$), Tonicha Crook 2024 PhD thesis (`cronfa67150.pdf`, `155` pp.), Trotta–Valenti–de Paiva *LMCS* 2025 (`arXiv:2208.08656`), and *Weihrauch Problems as Containers* (`cronfa69283.pdf`, `26` pp.), plus arXiv API and `search_web`: `0` resolutions of `Question question:1p1` ($1 \in \mathfrak{P}_1$). (Coverage disclosure: paywalled *MSCS* 2017 VoR PDF on Cambridge Core and non-OA citing works remained unopened behind paywalls.)
4. **Immutability:** `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` were not modified.
