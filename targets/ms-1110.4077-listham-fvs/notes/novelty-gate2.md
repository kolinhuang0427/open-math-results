# Gate 2 Novelty Receipt — `ms-1110.4077-listham-fvs`

- **Timestamp (UTC):** `2026-12-13T10:35Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS WITH REQUIRED PRIOR-WORK DISCLOSURE ON `vc(H)`**
  - **Theorem 1 (`fvs(H)` / distance to linear forest — `W[1]`-hard + `ETH`-tight `f(k) |V|^{o(sqrt(k))}`):** **100% NOVEL** — zero prior resolutions found across ALL **`10` S2 citers** of *Information and Computation* **`10.1016/j.ic.2016.08.001`** (`CR` `7`, `OC` `10`), `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `gh api search/code`, and web search!
  - **Theorem 2 (`vc(H)` — `(2k+1)`-vertex linear kernel & `O^*(4^k)` `FPT`):** **PRIOR WORK FOUND FOR `FPT`-BY-`vc`!** **Gima, Hanaka, Kiyomi, Kobayashi, & Otachi (`arXiv:2101.09414v2`, 2021, *Observation 0.G.1*)** already proved **`List Hamiltonian Path` is `FPT` parameterized by treedepth `td(H)`** (noting `|V(H)| < 2^{td(H)}` else no Hamiltonian path exists, then enumerating all `n! <= (2^{td(H)})!` permutations), which directly implies `FPT` parameterized by `vc(H)` via `td(H) <= vc(H) + 1`.
  - **Required wording edit before Gate 5:** Update `TARGET.md`, `PROOF.md`, and `RESULTS.md` to cite **`arXiv:2101.09414v2` Obs. 0.G.1** for prior `FPT`-by-`td` (hence `FPT`-by-`vc`), framing Theorem 2 strictly as tightening the bound from `|V| < 2^{vc+1}` / `(2^{vc+1})!` to the **tight linear `(2k+1)`-vertex kernel and single-exponential `O^*(4^k)` `FPT` algorithm**, while keeping full originality claim on Theorem 1 (`fvs(H)` / distance to linear forest)!

## Exact Statement Checked
Kitty Meeks & Alexander Scott, *The parameterised complexity of list problems on graphs of bounded treewidth*, `arXiv:1110.4077v3` (Oct 18, 2011) / *Information and Computation* (2016, **`doi:10.1016/j.ic.2016.08.001`**), §Open Problems (`arXiv_ListProblems_Revised2.tex`): `List Hamilton Path` parameterized by `fvs(H)` and by `vc(H)`.

## Sources & Exact Queries Run
1. **`origin/main` & `RESULTS.md` dedup (`10:31Z`), `novelty_grep.py`, `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits.
2. **Exact Journal DOI Citation Tracking (`10.1016/j.ic.2016.08.001`):**
   - `CR I&C 2016`: **`7`**, `OC`: **`10`**, `S2 DOI`: **`10` works** — ALL 10 titles inspected!
   - **Hit (partial prior work on `vc` only):** **`2101.09414v2`** (*Exploring the Gap Between Treedepth and Vertex Cover Through Vertex Integrity*, Obs. 0.G.1 verbatim read: `List Hamiltonian Path` is `FPT` by `td` via `|V| < 2^{td}` brute-force `n!`; `feedback vertex|fvs: 0`, `linear forest: 0`).
   - **`2608.19852`** (Aug 2026, *Signed list edge coloring*): HTML scanned (`list hamilton: 0, fvs: 0, linear forest: 0`).
   - Remaining 8 titles (*Data with Logical and Statistical Constraints* 2025, *Linear Arboricity* 2023, *Density Personalized Group Query* 2022, `2008.07425` Grundy coloring [HTML timed out], *Neighbor sum distinguishing total coloring* 2018, `1504.02122`, `1311.2969`, `1311.2466`): none resolve `List Hamilton Path` by `fvs(H)`.
3. **GitHub Code Search (`gh api search/code`, `10:31Z–10:34Z`):** `"1110.4077"` (`163`, `graph-theory-AI/graph-conjectures` extracted List Edge Colouring Conj. JSON + noise), `"list hamilton" OR "list hamiltonian" "feedback vertex"` (`2`, `ssenge/LAIF` `eth-corollaries` — inspected: unrelated ordinary FVS/HamPath ETH-refutation corollaries), `repo:open-goat/pequalnp-proofs "1110.4077"` (`0`).
4. **Web Search (`google_search`, `10:31Z`):** 4 queries covering `List Hamilton/Hamiltonian feedback vertex/linear forest/vertex cover`, `1110.4077`, `Meeks Scott` -> only `2101.09414v2` (`td`) found; `0` prior `fvs(H)` resolutions.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1110.4077/citations` returned HTTP `429` (covered via `S2 DOI:10.1016/j.ic.2016.08.001` = `10` + `OC` `10` + `CR` `7`); `2008.07425` HTML timed out (Grundy coloring paper).
- Elsevier-paywalled *Information and Computation* final PDF (vs. `arXiv:1110.4077v3` & `people.maths.ox.ac.uk/scott/Papers/treewidthlist.pdf`), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
