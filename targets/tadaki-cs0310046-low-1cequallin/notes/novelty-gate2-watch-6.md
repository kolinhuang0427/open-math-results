# Gate 2 Novelty Audit (`watch-6`) — `tadaki-cs0310046-low-1cequallin`

- **Date (UTC):** `2026-12-01T04:25:00Z`
- **Target:** `targets/tadaki-cs0310046-low-1cequallin/` (Kohtaro Tadaki, Tomoyuki Yamakami, & Jack C. H. Lin, `arXiv:cs/0310046`, `web-posting-TYL-2009.tex` §7.2 `L2134–2143` / *Theoretical Computer Science* **411**(1):255–292, 2010, `doi:10.1016/j.tcs.2009.08.031`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Verification Summary

1. **Workspace & Catalog Uniqueness:**
   - `targets/` contains no duplicate of `cs/0310046` or `low_m(1-C_=LIN)`.
   - `.venv/bin/python tools/novelty_grep.py "0310046" "C_=LIN" "1cequallin" "Tadaki"`: `0` hits.
   - `.venv/bin/python tools/isitsolved_watch.py query "0310046"` and `"Tadaki"`: `counts={}`.
   - `gh search code '"0310046" LIN'`: `exit 0`, `0` matches.
2. **Verifier & AST Check:**
   - `.venv/bin/python targets/tadaki-cs0310046-low-1cequallin/verify.py`: `exit 0` (`ALL VERIFICATION SUITES PASS`, Suites 0–3, AST `469` lines, `floats=[]`, `divs=[]`, `float_calls=[]`, `rands=[]`).
3. **2003–Nov 2026 Literature Sweep:**
   - Verified verbatim open problem in `tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex` (`L2134–2143`).
   - Checked Crossref `10.1016/j.tcs.2009.08.031` (`ref-by: 38`), OpenCitations (`43` citers 2010–2025), and arXiv API (`cs/0310046v3`, `2609.32959v1`), plus directly inspected key citing eprints: `arXiv:2609.32959` (`accepting_path_one_tape.tex`), `2310.12942`, `2502.05816`, `2103.05485`, `2103.05486`, and `2111.05000` (`\onecequallin` unused macro only, *Inf. Comput.* 2025 `10.1016/j.ic.2025.105372`), plus `search_web`: `0` prior resolutions of $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) = 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$. (Coverage disclosure: paywalled Elsevier *TCS* 2010 / *I&C* 2025 VoR PDFs remained unopened; OpenAlex returned `HTTP 429` after listing `W2168431435`, `cited_by=71`, supplemented via OpenCitations `43` citers and `TARGET.md` S2 `70`-citer audit.)
4. **Immutability:** `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.
