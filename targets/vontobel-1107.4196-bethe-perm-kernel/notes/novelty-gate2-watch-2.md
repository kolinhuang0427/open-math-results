# Gate 2 Novelty Receipt — `vontobel-1107.4196-bethe-perm-kernel` (`watch-2`)

- **Checked UTC:** `2026-12-19T18:58:10Z` – `2026-12-19T18:59:50Z`
- **Watcher:** `watch-2`
- **Verdict:** **`PASS` (CLEAR — 0 prior proofs, disproofs, or active claims found)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py` (`watch/snapshots/**`, 70 files incl. Dec 19 `1337`, `isitsolved`, `lefttosolve`, `trureturing`, `watch-1`, `watch-3`, `watch-4`):**
   - Query: `"1107.4196" "0908.1769" "Vontobel" "Huang-Jebara" "Bethe permanent" "permanent kernel"`
   - Result: `0 lines across 0/70 files`.
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - Queries: `"1107.4196"`, `"0908.1769"`, `"Vontobel"`, `"Bethe permanent"`, `"Jebara"`, `"permanent kernel"`.
   - Result: `0` relevant hits (`permanent kernel` matched unrelated Vandermonde permanent / VP≠VNP / covering designs).
3. **OpenAlex complete forward-citation scans (`382` citers total):**
   - **Vontobel 2013 (`W2761017552`, `doi:10.1109/TIT.2012.2227109`, `109/109` fetched):** 0 papers addressing positive definiteness of Bethe-permanent kernels (keyword hits: `ISIT 2026` block-structured double-cover analysis, `SASJ 2019` residual extropy kernel estimation).
   - **Huang & Jebara 2009 (`W1628027163`, `arXiv:0908.1769`, `46/46` fetched):** 0 papers addressing positive definiteness of Bethe-permanent kernels.
   - **Cuturi 2007 (`W2226906430`, *Permanents, Transportation Polytopes and Positive Definite Kernels on Histograms*, `227/227` fetched):** all kernel/PSD/Gaussian/Wasserstein hits concern Wasserstein/Sinkhorn/OT kernels; 0 Bethe-permanent kernel disproofs.
4. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"Bethe permanent" AND (all:"kernel" OR all:"positive definite" OR all:"positive semidefinite" OR all:"PSD")` → `1` result (`1107.4196v3` itself).
   - `all:"1107.4196" OR all:"0908.1769"` → `0` results.
5. **Web searches (`search_web`):**
   - `"Bethe permanent" "kernel" "positive definite" OR "positive semidefinite" OR "PSD" OR "counterexample"`
   - `"Huang" "Jebara" "Bethe permanent" "kernel" "0908.1769" OR "1107.4196" OR "Vontobel"`
   - `"con:Bethe:perm:based:kernel" OR ("max(a" "positive definite" "kernel" "permanent") OR ("Bethe permanent" "Mercer")`
   - `"Permanents, Transportation Polytopes" "Bethe" OR "belief propagation" "positive definite" OR "not positive definite"`
   - Result: `0` prior disproofs or proofs of `con:Bethe:perm:based:kernel:1`.

## Uncovered Scope
- Full bodies of paywalled/unindexed papers citing Vontobel 2013 or Huang–Jebara 2009 (e.g., `ISIT 2026` `10.1109/isit62367.2026.11653859` — double-cover analysis of block-structured matrices by title, `10.1109/tit.2024.3374787` degree-M Bethe bounds).
- Note on `max(ad, bc)` as a 2×2 tropical/max-permanent kernel outside Bethe-permanent terminology: web search for `("max(a" "positive definite" "kernel" "permanent")` returned 0 disproofs; Gate 3 can check `max(ad, bc)` / Schur / Hadamard / tropical matrix literature if helpful.
- Direct X timelines (no `chrome-devtools`) and non-indexed private repos.
