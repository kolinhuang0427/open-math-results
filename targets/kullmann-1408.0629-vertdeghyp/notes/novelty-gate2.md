# Gate 2 Novelty Receipt — `targets/kullmann-1408.0629-vertdeghyp`

- **Checked UTC:** `2026-12-13T00:36Z` – `2026-12-13T00:38Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing answer to Kullmann–Zhao (`arXiv:1408.0629v5`, Jan 20, 2017, §1.4.1 `Question que:vertdeghyp`, L2192–2194) for general $G \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ across all $k \in \mathbb{N}_0$ found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** 3 sibling `1408.0629` targets are `reported` (`kullmann-1010.5756-matching-lean-literal-degree`, `kullmann-1408.0629-uhit-sed-minvdeg`, `kullmann-1408.0629-lean-full-clauses`) — **none** overlap `que:vertdeghyp`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 12` across `697` files):** `0` hits for `vertdeghyp`, `AbbottHare`, `minimum vertex-degree`, `critically 3-chromatic`.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"vertdeghyp"`, `"Kullmann Zhao hypergraph"` -> `counts={}`; `"1408.0629"` -> only our own `IIS-C-2777` & `IIS-C-2778` sibling claims.
4. **Live GitHub (`gh search code`):** `"vertdeghyp"`, `'"1408.0629" "hypergraph"'`, `'"Abbott" "Hare" "3-chromatic" "deficiency"'` -> `0` hits on all 3.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs 1408.0629 --no-cache`: sole versions `[v1]..[v5]` (latest Jan 2017).
   - `query 'all:"Kullmann" AND all:"deficiency" AND all:"hypergraph"'`: only `1408.0629v5` itself.
6. **OpenCitations & Crossref:**
   - `10.1007/978-3-642-21581-0_5` (*SAT 2011*): 5/5 citers checked (`10.1007/978-3-319-24318-4_11`, `10.1007/978-3-642-31612-8_21`, `10.1016/j.tcs.2013.04.020`, `10.23889/suthesis.57815`) — none resolve `que:vertdeghyp`.
   - `10.1016/s0012-365x(98)00218-0` (*Abbott & Hare, Discrete Math. 197/198:3–13, 1999*, "Square critically 3-chromatic hypergraphs"): **1/1** OC citer (`10.1002/jcd.21773` 2021, block size 3 symmetric configurations). Note: `1408.0629v5` L2164 already cites `AbbottHare1999` for uniform $\delta_H = 0$, and asks `que:vertdeghyp` immediately afterwards at L2192 across all $k \in \mathbb{N}_0$.
   - `10.48550/arXiv.1408.0629` OC: `0`.
7. **Live Web Search (`google_search`, 5 queries):** surfaced `arXiv:2512.24850` (Dec 31, 2025, *Lovász problem: 3-critical 3-graphs of minimum degree 7* — fixed degree 7, 3-uniform, growing $\delta_H$, orthogonal to fixed $\delta_H = k$ and $\min\deg \to \infty$!) and `arXiv:1610.08575v1` (Kullmann 2016 overview).

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled full text of `Abbott & Hare 1999` (`10.1016/s0012-365x(98)00218-0`) and `10.23889/suthesis.57815` (Swansea thesis).
- **Scope note for `check`/`audit`:** Confirm `PROOF.md` cleanly distinguishes $k = 0$ (uniform/regular square hypergraphs from Thomassen 1985 / `Abbott–Hare 1999` cited at `1408.0629v5` L2164 — check if `PROOF.md` cites `Abbott–Hare 1999` and notes Thomassen's $D_d$ gives a self-contained $k=0$ proof) from $k \ge 1$!
