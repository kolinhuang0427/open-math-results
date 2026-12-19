# Gate 2 Novelty Receipt — `targets/ghr95-a84-gecp-strong`

- **Checked UTC:** `2026-12-13T00:44Z` – `2026-12-13T00:46Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof that Gaussian Elimination with Complete Pivoting (`GECP`, `GHR95` Appendix A, Problem A.8.4 Remarks, p. 188; Vavasis 1989 *SIAM J. Discrete Math.* 2(3):413–423, `DOI:10.1137/0402037`) is **strongly `P`-complete** found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -iE "gecp|complete pivoting|a\.8\.4" RESULTS.md` -> only `ghr95-b52-geppff` (`B.5.2`, partial pivoting over finite fields); `ls targets/` -> only `ghr95-a84-gecp-strong` and `ghr95-b52-geppff`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 12` across `697` files incl. Sweep 6 & `watch-3b` Sweep 4):** `0` relevant hits for `GECP`, `complete pivoting`, `strongly P-complete`, `A.8.4`, `growth factor`.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"GECP"`, `"complete pivoting strongly"`, `"Gaussian elimination complete pivoting"` -> `counts={}` on all 3.
4. **Live `yancouto/p-completeness-compendium` (`gepp.md`):** verbatim confirms *"The reduction for complete pivoting does not show the problem is strongly P-complete. This question is open."*
5. **Live GitHub (`gh search code`):** `'"complete pivoting" "strongly P-complete"'`, `'"GECP" "P-complete" "Vavasis"'`, `'"complete pivoting" "unary" "P-complete"'` -> `0` hits on all 3.
6. **Live arXiv (`tools/arxiv_fetch.py query`):** `'all:"complete pivoting" AND (all:"P-complete" OR all:"strongly" OR all:"Vavasis")'` -> `total_results=1` (`1511.08528v1` randomized complete pivoting, orthogonal).
7. **OpenCitations (`10.1137/0402037`, Vavasis 1989):** **3/3** citers resolved (`watch-2` `#307`: `10.1007/3-540-61680-2_63` Householder QR 1996, `10.1137/s0097539797327118` numerically accurate solvers 1999, `10.1145/2809812` work-efficient matrix inversion 2015) — zero resolve strong `P`-completeness of `GECP`.
8. **Live Web Search (`google_search`, 3 queries):** confirmed `arXiv:2608.19189v4` (Aug 31, 2026) studies worst-case numerical growth factor of complete pivoting (not `P`-completeness / strong `P`-completeness).

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- **Scope note for `check`/`audit`:** Verify `GHR95` Def. 9.1.4 (`Max(B) ≤ p(|B|)`) holds strictly under standard binary encoding of the $2G \times 2G$ integer matrix $B$ (here `Max(B) ≤ 2000 G^2 = 500 N^2`), and check tie-breaking-free global uniqueness at every step $k = 0 \dots G-1$ plus the exact query (`sign` / pivot row of step $k = G-1$).
