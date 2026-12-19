# Gate 2 Novelty Receipt — `borchert-1999-ep-no-complete-oracle`

- **Checked UTC:** `2026-12-11T23:56:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions or competing claims found for `EP` / `EP_{<=B}` / `FewP` lacking complete sets relative to a recursive oracle)
- **Exact Target:** Borchert, Hemaspaandra & Rothe (`arXiv:cs/9907041v1` §5, ll. 2062–2064; *FCT 1999* `DOI:10.1007/3-540-48321-7_9`; *LMS J. Comput. Math.* 3:281–304, 2000, `DOI:10.1112/S146115700000022X`): recursive oracle `A` such that for every `B >= 1`, no language in `EP_{<=B}^A` (incl. `UP^A`, `EP^A`, `EP_k^A`) or `FewP^A` is `UP^A`-hard under `<=_{ctt}^{p,A}` or `<=_{dtt}^{p,A}` reductions (hence no `<=_m^{p,A}`-, `<=_{ctt}^{p,A}`-, or `<=_{dtt}^{p,A}`-complete sets).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 391 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "9907041" "2404.19104" "Borchert" "EP" "even-number" "smooth acceptance" --max-per-file 5 --max-total 20`
   - Result: `0` relevant hits (20 noise lines on `"EP"` substring).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"9907041"`, `"2404.19104"`, `"Borchert"`, `"EP complete"`.
   - Result: only `IIS-C-2421` (sibling `borchert-1999-ep-union-oracle`, our own repo) and unrelated hits. **0 collisions.**
3. **Citation Tracking:**
   - **BHR `arXiv:cs/9907041` / `DOI:10.1007/3-540-48321-7_9` / `DOI:10.1112/S146115700000022X`:**
     - Counts: S2 `paperId=8f0206f24b9b2aec06bc969df7efe2b183965ebe` `citationCount=9`; OpenAlex `W2005801770` (`LMS` journal) `c=13`, `W1675266192` (`FCT'99`) `c=6`; OpenCitations `LMS` `n=2` (`2024 10.1145/3652851`, `2002 10.1007/978-0-387-35608-2_19`), `FCT'99` `n=0`.
     - **All `9/9` S2 citers checked:** `2026 arXiv:2612.10474` (Unambiguous-SAT counting), `2026 arXiv:2608.04484`, `2026 arXiv:2607.04048`, `2026 arXiv:2606.04406` (Tayfun Pay bit-counting classes — HTML verified `complete set = 0`), `2024 10.1145/3695887.3695893` (SIGACT News), `2021/2024 arXiv:2109.14764` / `10.1145/3652851` (iterative constant-setting), `2015 doi:10.4086/toc.2015.v011a001` (Watson, samplable distributions), `2002/2004 doi:10.1016/j.tcs.2004.03.004` (Hemaspaandra–Torenvliet), `1999 CorpusId:63872329` (thesis/report). **0 hits claiming `EP` lacks complete sets.**
   - **Method reference `arXiv:2404.19104` (Dingel–Egidy–Glaßer, *MFCS 2024*, *An Oracle with no UP-Complete Sets, but NP=PSPACE*):**
     - **Both `2/2` S2 citers HTML-checked:**
       - `2026 arXiv:2606.01242` (Egidy, *ICALP 2026*, *Recursive Jump Operators and Optimal Proof Systems*): `0` hits for `\bEP\b`, `\bFewP\b`, `Borchert`, `powers? of two`.
       - `2026 arXiv:2602.02294` (*The SPARSE-Relativization Framework and Applications to Optimal Proof Systems*): `0` hits for `\bEP\b`, `\bFewP\b`, `Borchert`, `powers? of two`.
4. **GitHub (`gh search code`):** `"9907041" "EP"` -> `hep-th/9907041` noise; `"2404.19104"` -> RSS/bib dumps only.
5. **Web Search (`google_search`, 5 queries):** `"Borchert" "Hemaspaandra" "Rothe" "EP" "complete"`, `"cs/9907041" OR "14611570" "EP" "complete"`, `"2404.19104" "EP" OR "UP" OR "FewP"`, `"EP" "complete sets" "oracle" "UP" "FewP"`, `"EP_k" OR "even-number" "complete sets" "oracle" "Borchert"` -> **0 prior resolutions.**

## Uncovered Gaps

- `~4` of OpenAlex's `13` citers of `10.1112/S146115700000022X` may lie outside S2's `9` citers (OA `cites:` endpoint returned 429).
- Full text of `1999 CorpusId:63872329` and `2002/2004 Hemaspaandra–Torenvliet` not read in full (predate `2404.19104` and unlikely to address `EP` completeness, but noted).
- Note DOI metadata for `TARGET.md`: journal DOI `10.1112/S146115700000022X` (`FCT'99`: `10.1007/3-540-48321-7_9`).

## `ListP` Addendum (`2026-12-11T23:56:55Z`, per #35)
- `tools/novelty_grep.py "ListP"`: 7 unrelated substring hits (`ListPoly`, `ListPolSat`, `ListPassages`, `WorklistProgram`, `ClauseBound/Part/ListP.lean`, etc.).
- `tools/isitsolved_watch.py query "ListP"`: `counts={}`.
- `gh search code "ListP" "complete"`: Lisp/CLI noise only.
- HTML checks of `arXiv:2606.01242`, `2602.02294`, `2607.04048`, `2606.04406`: `ListP = 0` in all 4.
- `google_search` (`"ListP" "complete" "oracle" OR "Borchert" OR "Hemaspaandra"`, `"ListP" "UP" OR "FewP" OR "EP" "complexity"`): 0 relevant hits (Lisp/MIMO/distributed-systems noise).
- **Verdict for `ListP` extension:** **`PASS`**.
