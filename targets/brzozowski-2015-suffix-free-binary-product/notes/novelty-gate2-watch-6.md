# Gate 2 Novelty Audit (`watch-6`) — `brzozowski-2015-suffix-free-binary-product`

- **Date (UTC):** `2026-12-01T03:28:00Z`
- **Target:** `targets/brzozowski-2015-suffix-free-binary-product/` (Janusz A. Brzozowski & Marek Szykuła, `arXiv:1504.05159v4`, `main.tex` `L655–686`, `L899–951`, `L1765` / *FCT 2015* `doi:10.1007/978-3-319-22177-9_12` / *JCSS* **89**:214–232, 2017, `doi:10.1016/j.jcss.2017.05.011`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - Distinct from all existing `targets/brzozowski-*` targets (which cover factor-free/star-free/definite/shuffle/subword-free/L-trivial/aperiodic/ideals) and distinct from `han-2010-suffix-free-nfa-binary-reversal` (`resolved-elsewhere`).
   - `.venv/bin/python tools/novelty_grep.py "1504.05159" "suffix-free-binary-product"`: `0` relevant hits (only citing index entry for `1504.05159` under `brzozowski-1103.2986`); `tools/isitsolved_watch.py query "1504.05159"`: `counts={}`; `gh search code '"1504.05159" product'`: `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/brzozowski-2015-suffix-free-binary-product/verify.py`: `exit 0` (`ALL VERIFICATION SUITES PASS`, Suites 1–4, AST `321` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2015–Nov 2026 Literature Sweep:**
   - Checked OpenAlex citers of *JCSS* 2017 (`W3000767751`, `6` citers) and *FCT 2015* (`W2951330448`, `7` citers), AND directly inspected key follow-up eprints/theses:
     - `arXiv:1610.00728` (`arXiv_specialSC5.tex` `L1432`, Brzozowski–Sinnamon): uses a ternary `{a,b,c}` product witness `L'_5(a,b,c) L_5(c,a,b)`.
     - `arXiv:1701.03944` (`arXiv_nonret.tex` `L190, L267, L847–929`, Brzozowski–Davies): constructs binary product witnesses only for general **non-returning** regular languages (`(m-1)2^{n-1}+1`), NOT suffix-free languages (`(m-1)2^{n-2}+1`).
     - Sylvie Davies (2019 Waterloo PhD thesis, `davies2019.pdf`, `217` pages, `442,108` chars extracted via macOS `PDFKit`): `0` hits matching non-coprime binary suffix-free product.
     - Checked `1805.03375/cut_PSC_newpf.tex` (`0` resolutions) and `search_web`.
   - (Coverage disclosure: paywalled Elsevier/Springer/WorldScientific PDFs not available via OA remained unopened beyond abstracts/preprints.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
