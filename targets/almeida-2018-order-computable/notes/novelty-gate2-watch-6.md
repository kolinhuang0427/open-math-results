# Gate 2 Novelty Audit (`watch-6`) — `almeida-2018-order-computable`

- **Date (UTC):** `2026-12-01T01:51:00Z`
- **Target:** `targets/almeida-2018-order-computable/` (Jorge Almeida & Alfredo Costa, `arXiv:1804.08004v1` §2.6 `L1846–1854`, *Profinite topologies*, *Handbook of Automata Theory* Vol. I, EMS 2021)
- **Verdict:** **PASS (NOVEL / CLEAR)** (general-algebra scope explicitly verified and associative semigroup restriction openly disclosed)

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no duplicate of `arXiv:1804.08004v1` §2.6 or order-computability of locally finite pseudovarieties.
   - `.venv/bin/python tools/novelty_grep.py "1804.08004"` and `novelty_grep.py "order-computable"`: `0` hits.
   - `.venv/bin/python tools/isitsolved_watch.py query "order computable"`: `0` universal-algebra or semigroup/pseudovariety hits.
   - `gh search code '"1804.08004" computable'`: `exit 0`, `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/almeida-2018-order-computable/verify.py`: `exit 0` (`ALL VERIFICATION SUITES PASS`, Suites 0–3, AST `258` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2018–Nov 2026 Literature Sweep:**
   - Cross-checked `watch-2` prior-art & scope audit (`#1916`, `notes/watch-2-prior-art.md`: `1804.08004v1` §2 `L278, L428–442, L1846–1854` poses the question for general finite algebras, *EMS* 2021 `10.4171/automata-1/17`, `7` OA / `3` OC citers, `1909.04987v1`, `2503.22546v1`, Ham–Jackson `2212.02653v5`/`2606.23723v1`), plus direct `search_web` on `"1804.08004"` / `"order computable" "pseudovariety" "Almeida"`: `0` prior counterexamples. (Coverage disclosure: paywalled EMS 2021 and OUP *PLMS* 2000 VoRs remain unopened.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
