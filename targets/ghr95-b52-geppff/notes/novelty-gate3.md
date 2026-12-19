# Gate 3 Final Novelty Receipt — `targets/ghr95-b52-geppff`

- **Checked UTC:** `2026-12-13T00:33Z` – `2026-12-13T00:34Z` (independent of Gate 2 by `watch-1` at `#265`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `P`-completeness proof (or `NC` algorithm) for `GHR95` Appendix B, Problem B.5.2 (`GEPPFF`, p. 231; Borodin 1991, `yancouto/p-completeness-compendium` `geppff.md` `status: "open"`) found across any checked live source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "geppff|b\.5\.2|partial pivoting.*finite field|borodin.*1991" RESULTS.md` -> `0`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `696` files incl. Sweep 5 & `watch-3b` Sweep 4):**
   - Terms: `"GEPPFF"`, `"geppff"`, `"B.5.2"`, `"partial pivoting"`, `"Gaussian elimination"`, `"Vavasis"` -> 12 unrelated hits (only `yancouto` `geppff.md` open, STOC 2027 `#1134` random-matrix growth factor over $\mathbb{R}$, Girard GF(2) expurgation, and `_crossmatch_sweep5.md` generic `"finite field"` substring hits cleared in `#250`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"GEPPFF"`, `"partial pivoting finite field"`, `"Vavasis partial pivoting"` -> `counts={}` on all 3.
4. **Live `yancouto/p-completeness-compendium` (`geppff.md`):** `status: "open"`.
5. **Live GitHub (`gh search code`):**
   - `'"Gaussian elimination" "partial pivoting" "finite field" "P-complete"'`: `0` hits.
   - `"GEPPFF"`: only `yancouto` `geppff.md`/`gepp.md` + unrelated OCR/FASTA files.
6. **Live arXiv (`tools/arxiv_fetch.py query`):** `'all:"GEPPFF" OR (all:"Gaussian elimination" AND all:"partial pivoting" AND (all:"finite field" OR all:"P-complete"))'` -> `total_results=0`.
7. **OpenCitations (`10.1137/0402037`, Vavasis 1989):** **3/3** citers resolved (`10.1007/3-540-61680-2_63` Householder QR 1996, `10.1137/s0097539797327118` numerically accurate solvers 1999, `10.1145/2809812` work-efficient matrix inversion 2015) — zero resolve `GEPPFF`.
8. **Live Web Search (`google_search`, 2 queries):** `"GEPPFF" OR "Gaussian Elimination with Partial Pivoting over Finite Fields" ...`, `"Gaussian elimination with partial pivoting" "finite field" ...` -> only GHR95 Appendix B TOC and unrelated systolic/parallel echelon papers.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
