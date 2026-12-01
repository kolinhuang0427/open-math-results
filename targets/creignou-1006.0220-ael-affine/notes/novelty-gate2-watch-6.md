# Gate 2 Novelty Audit (`watch-6`) — `creignou-1006.0220-ael-affine`

- **Date (UTC):** `2026-12-01T03:28:00Z`
- **Target:** `targets/creignou-1006.0220-ael-affine/` (Nadia Creignou, Arne Meier, Michael Thomas, & Heribert Vollmer, `arXiv:1006.0220v1` `ae_logic.tex` `L339, L561–564, L726, L999–1005` / *ACM TOCL* **13**(2):17, 2012, `doi:10.1145/2159531.2159539`; `arXiv:1009.1990v1` `L704`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no duplicate for `1006.0220` or autoepistemic logic (`EXP(B)`, `MEMB(B)`, `MEMC(B)`).
   - `.venv/bin/python tools/novelty_grep.py "1006.0220" "autoepistemic"`: `0` relevant hits; `tools/isitsolved_watch.py query "autoepistemic"`: `counts={}`; `gh search code '"1006.0220" autoepistemic'`: `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/creignou-1006.0220-ael-affine/verify.py`: `exit 0` (`PASS`, Suites 0–4, AST `568` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2010–Nov 2026 Literature Sweep:**
   - Checked OpenAlex (`W2404324099`, `14` citers 2011–2026 incl. `arXiv:1110.0623` parameterized AEL, `10.1007/978-3-642-39071-5_27` proof complexity, `10.15488/3570` parameterized non-classical logics, `10.1145/3655024` strong backdoors for default logic), inspected `arXiv:1110.0623` TeX (`ParityL` used only for lower bounds / parameterized `XLnu` separation, not classifying `EXP(B)` into `ParityL`), inspected `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`L2264`), and ran `search_web`: `0` prior closures of the $\oplus\mathrm{L}$-vs-$\mathrm{P}$ gap for classical `EXP(B)`, `MEMB(B)`, `MEMC(B)` when $[B \cup \{0,1\}] = \mathcal{L}$. (Coverage disclosure: paywalled *ACM TOCL* 2012 VoR and closed theses/papers remained unopened.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
