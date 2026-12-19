# Gate 2 Novelty Receipt — `kpr-1309.0486-n2-padic-valuations`

- **Checked UTC:** `2026-12-12T00:10:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior resolutions of KPR's conjectured bound $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1$ found across all checked sources)
- **Exact Target:** Koiran, Portier & Rojas (`arXiv:1309.0486v1`, Sep 2, 2013; *Dedicated to Mike Shub on his 70th birthday*, submitted), Theorem 1 (`thm:upper`) Assertion (2) and following Conjecture (`20130902arxiv.tex`, ll. 410–425): $\overline{\mathcal{V}}_p(A_1, \dots, A_n) \le n + 1$ for every prime $p$, $n \ge 1$, and $(n+2)$-point support $A = \bigcup_i A_i \subset \mathbb{Z}^n$ whose $n$ distinct pairs are linearly independent.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 391 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1309.0486" "Koiran" "Portier" "Rojas" "p-adic" "n+2" "fewnomial" --max-per-file 5 --max-total 20`
   - Result: `0` relevant hits (truncated lines were `cut-query-complexity`, `monoid-product`, and `1337isnot1337` tau-conjecture entry).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1309.0486"`, `"Koiran Portier Rojas"`, `"p-adic valuations"`, `"fewnomial"`.
   - Result: `1309.0486`/`Koiran Portier Rojas`/`fewnomial` all `0`; `p-adic valuations` returned unrelated items (Weil spectra, Wall–Sun–Sun, Gao–Gu, Smale's 4th, etc.).
3. **Published/Festschrift Check & Citation Tracking:**
   - **Crossref search (`Koiran+Portier+Rojas+p-adic+valuations`):** **0 published/festschrift DOI found** (paper remains `arXiv:1309.0486v1` preprint only; TAMU REU 2016 slides also cite it as *"submitted for publication"*).
   - **OpenAlex (`10.48550/arXiv.1309.0486`):** `W1858809923`, `cited_by_count=2`.
   - **Semantic Scholar:** `citationCount=2` (per Gate 1); S2 `/citations` returned HTTP `429` on both attempts during Gate 2.
4. **GitHub (`gh search code "1309.0486"`):**
   - Checked `6/clank-lab` (`results/padic-circuit-roots`), `xennygrimmato/math` (`research/next/review-sparse.md`), `wustep/maths` (`problems/smale-tau/RESEARCH.md`), `hummbl-io` bib — all cite `1309.0486` only as background.
5. **Recent Dec 2026 `hexagonmath.org` Preprint Verification:**
   - **`2612.00108v3` (`6/clank-lab`, Dec 1–2, 2026, *A quasilinear bound for positive roots of $p$-adic circuit systems*):** HTML fetched (`len=127429`); `valuation` appears only twice (in the bibliography entry for `1309.0486`!). Proves $O(n \log^* n)$ (and $\le 512(n+1)$ for $p \ge n+1$) *positive $\mathbb{Q}_p$-roots* (odd $p$) of $(n+2)$-nomial circuit systems — **does NOT prove $\overline{\mathcal{V}}_p(A_1,\dots,A_n) \le n + 1$ over $\mathbb{C}_p$!**
   - **`2611.01388v1` & `2611.01422v1` (Nov 30, 2026):** cite `1309.0486` only for Corollary 1.5 (two products of univariate polynomials), not Assertion (2).
6. **Web Search (`google_search`, 5 queries):**
   - `"1309.0486" OR "Koiran" "Portier" "Rojas" "p-adic"`, `"Koiran" "Portier" "Rojas" "n+2" OR "n + 2" "valuations"`, `"Avendaño" OR "Ibrahim" OR "Rojas" "p-adic" "fewnomial" "n+2" OR "circuit"`, `"Shub" "Koiran" "Portier" "Rojas" "p-adic"`, `"number of p-adic valuations" "n+2" OR "n+1" "monomials"`.
   - Result: **0 prior resolutions of Assertion (2) / $\overline{\mathcal{V}}_p \le n + 1$.**

## Near Misses

- **`6/clank-lab` (`2612.00108v3`, Dec 2026)**: Counts *positive nonsingular $\mathbb{Q}_p$-roots* (leading digit `1`, odd $p$) for $(n+2)$-nomial circuit systems; distinct from counting distinct $\mathbb{C}_p$-valuation vectors $\overline{\mathcal{V}}_p(A_1,\dots,A_n)$ under the $n$-pairs linear-independence hypothesis.
- **Avendaño & Ibrahim (`arXiv:1107.1162`, *Contemp. Math.* 556, 2011)**: Predates KPR 2013.
- **Goldstein, Rojas, Stone & Vera (2025) / Goldstein PhD thesis**: Bounds positive $\mathbb{Q}_p$-roots ($2n+2$) for odd $p \ge n+1$ under coefficient hypotheses; distinct from $\overline{\mathcal{V}}_p \le n+1$.
- **Rojas & Zhu (`arXiv:2003.00314v4`, 2021)**: Univariate sparse $p$-adic root solving; unrelated to Assertion (2).

## Uncovered Gaps

- S2 `/citations` for `ARXIV:1309.0486` hit HTTP `429` (`OA` reports only `c=2`).
- Did not inspect full text of Goldstein's PhD dissertation (`hdl.handle.net/1969.1/1612679`) or paywalled Shub 70th-birthday festschrift proceedings (if any non-indexed volume exists; note no DOI appeared in Crossref/OA/Google).
- X/Twitter not directly browsed (web search only).
