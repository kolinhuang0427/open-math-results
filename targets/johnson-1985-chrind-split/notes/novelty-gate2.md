# Gate 2 Novelty Receipt — `targets/johnson-1985-chrind-split`

- **Checked UTC:** `2026-12-12T23:30Z` – `2026-12-12T23:31Z` (independent of `watch-1` freshness check `#120`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution of `ChrInd` (edge-coloring) / Overfull Conjecture for general finite simple split graphs (David S. Johnson *J. Algorithms* 6(3):434–451, 1985, `DOI:10.1016/0196-6774(85)90012-4`; `arXiv:2104.14395v1` `table.tex` L58; Couto–Ferraz–Klein `arXiv:2411.01314v1` / *DAM* 380:420–430, Feb 2026 `DOI:10.1016/j.dam.2025.10.037`) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -iE "johnson|chrind|split|overfull|32763" RESULTS.md` -> 0 split-graph chromatic-index hits; `ls targets/` -> only `johnson-1985-chrind-{cographs,indifference,split}`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `248`/`448` files):**
   - Terms: `"2611.32763"`, `"2411.01314"`, `"2104.14395"`, `"chromatic index"`, `"split graph"`, `"overfull"`, `"Filling more gaps"` -> unrelated hits (circular chromatic index, bipartite domination on split graphs, `OverfullWork` Lean files for `2611.32763`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"2611.32763"`, `"2411.01314"`: `counts={}`.
   - `"split graph chromatic index"`, `"overfull split graph"`: only `IIS-C-1133` (*An Asymptotically Sharp Form of the Overfull Conjecture* = `arXiv:2611.32763`, which covers only $\Delta \ge (1/4 + \delta)n$ for large graphs, NOT split graphs with $\Delta < n/4$).
4. **Live GitHub (`gh search code`):**
   - `'"split graph" "overfull" "chromatic index"'`, `'"2611.32763"'`, `'"2411.01314"'`: `0` hits on all 3.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `query '(all:"split graph" OR all:"split graphs") AND (all:"chromatic index" OR all:"edge-coloring" OR all:"edge coloring" OR all:"overfull")'`: `total_results=9` (latest unrelated spectral extremal `2607.00561v3`; split-graph edge coloring still only `2303.05723v2` / `2411.01314v1`).
   - **`abs 2611.32763 --no-cache`:** versions `[v1]`, `[v2]`, `[v3]` (`v1` simple-graph quarter theorem Lean-4-verified at `PALOMAR-2026-12-03-000115`; `v3` extends to loopless multigraphs with $\Delta > r(2\lfloor(n-1)/8\rfloor - 1)$ — still does NOT address split graphs with $\Delta < n/4$).
6. **OpenCitations & Crossref:**
   - `10.1016/j.dam.2025.10.037` (*DAM* 380, Feb 2026): `0` citers.
   - `10.1016/0196-6774(85)90012-4` (Johnson 1985): `240` citers (not all individually enumerated; covered by targeted web/arXiv/isitsolved/gh queries).
7. **Live Web Search (`google_search`, 4 queries):**
   - Checked `chromatic index split graphs 2024..2026`, `2611.32763` / `PALOMAR-2026-12-03-000115`, `Couto Ferraz Figueiredo Klein`, and `edge-coloring split graphs overfull open`.
   - Near-misses verified: `sol.sbc.org.br/.../43653/43416/` (*Filling more gaps on the edge-coloring problem of split graphs*, ETC/CSBC 2026 — partial subclass of $\sigma = 3$ only, already cleared in `#120`), `da Soledade Gonzaga et al. DAM 340 (2023)` (split-comparability & split-interval only), `arXiv:1710.03524v1` (partial split class).

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / non-English / unindexed literature; full enumeration of all 240 citers of Johnson 1985; `43653` PDF timed out / empty in `pdftotext` (abstract/snippet inspected in search and cleared by `watch-1` `#120`).
- **Audit note:** `PROOF.md` invokes `arXiv:2611.32763v1` Thm. 1.1 (`PALOMAR-2026-12-03-000115`), which is a **Nov–Dec 2026 unrefereed preprint with Lean 4 Palomar verification** — ensure `RESULTS.md` / `AUDIT.md` explicitly records that dependency (`v1` pinned to `PALOMAR-2026-12-03-000115`, and verify the exact $\Delta_0$ threshold dependence on $N(1/28)$!).
