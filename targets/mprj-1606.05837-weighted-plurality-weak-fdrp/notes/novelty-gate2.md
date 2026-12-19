# Gate 2 Novelty Receipt — `mprj-1606.05837-weighted-plurality-weak-fdrp`

- **Timestamp (UTC):** `2026-12-13T07:33Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior counterexample refuting `weak-FDRP` for weighted plurality `f^{PL}_{s_hat, w}` found in any searched source; live arXiv API confirms `1606.05837v1` / *Artificial Intelligence* **252**:100–122 (2017, `doi:10.1016/j.artint.2017.08.002`), Crossref `25` / OpenCitations `25` / ALL **`36` S2 citers** inspected by title + HTML scans of `6` arXiv citers ALL `0/0/0/0/0`, `SLNSumEval`/`choco-atlas` *AIJ* 2017 excerpts checked, `origin/main`, `hexagonmath` [`3,592`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Reshef Meir, Maria Polukarov, Jeffrey S. Rosenschein, & Nicholas R. Jennings, *Acyclic Games and Iterative Voting*, `arXiv:1606.05837v1` / *Artificial Intelligence* **252**:100–122 (2017, `doi:10.1016/j.artint.2017.08.002`), §5.2 `plurality.TEAC_new.tex` L1273–1278: **"Conjecture: `f^{PL}_{s_hat, w}` is weak-FDRP (in particular weak-FIP)."** — **`weak-FDRP` disproved** via 13-state, 3-voter, 4-candidate truthful-start counterexample (`s_hat = (0,1,2,3)`, `w = (1,2,3)`, `a > b > c > d`). *(Parenthetical `weak-FIP` and `s_hat = 0` explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` dedup (`07:29Z`), `novelty_grep.py` (`288` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,592` works):** `0` relevant hits (`isitsolved` `iterative voting` returns unrelated MO icosahedron/Atiyah report `028cefb2b74c`).
2. **Live arXiv API (`07:29Z`):** `1606.05837v1` (`2016-06-19T07:16:28Z`, `doi:10.1016/j.artint.2017.08.002`) remains latest version.
3. **Exhaustive Citation Tracking (`10.1016/j.artint.2017.08.002`):**
   - `CR AIJ17`: **`25`**, `OC AIJ17`: **`25`**, `S2 DOI:10.1016/j.artint.2017.08.002/citations`: **`36`** (ALL 36 titles inspected!).
   - **HTML scanned (`6` arXiv citers):** `2610.23040` (*On the Convergence of Iterated Round Robin*), `2610.23330` (*Trembling toward Duverger: Synchronous Plurality*), `2301.08873` (*Multi-Issue Iterative Voting*), `2001.04216` (*Synchronous Approval Voting*), `1907.09100` (*Monadic Fixed-Point Logic*), `1707.05619` (*k-Approval*) — **ALL `6` gave `0` hits** for `weak-FDRP`, `FDRP`, `weighted plurality`, `1606.05837`, and `direct-repl`!
   - Non-arXiv titles (`Complexity of (Non-)Convergence in Iterative Voting` 2026, `Strategic Candidacy Equilibria` 2025, `Iterative voting with partial preferences` 2024, `Bad cycles and chaos in iterative Approval Voting` 2020, `A Semi-Potential for Finite and Infinite Games` 2019, `Convergence of Iterative Voting Under Restrictive Dynamics` 2018, etc.): check `Complexity of (Non-)Convergence in Iterative Voting` (2026) at Gate 3 if indexed online.
4. **GitHub Code Search (`gh api search/code`, `07:29Z`):** `"1606.05837"` (`16`, author XMLs, `choco-atlas`, `GDMC2024`); `"weak-FDRP"` (`4`, all `SLNSumEval` dataset of `S0004370217300899` = *AIJ* 2017 itself); `"weighted plurality" "FDRP"` (`3`, `choco-atlas` + `SLNSumEval` = *AIJ* 2017 itself); `"Acyclic Games and Iterative Voting"` (`7`, metadata); `repo:open-goat/pequalnp-proofs "1606.05837"` (`0`).
   - Inspected `martinkoutecky/choco-atlas:papers/d4-journals-ai-2017-0031.html` (confirms *AIJ* 2017 Prop. 9 showed weighted direct-reply cycles and left weighted plurality convergence open).
5. **Web Search (`google_search`, `07:29Z–07:30Z`):** `"1606.05837" OR "Acyclic Games and Iterative Voting" OR "weak-FDRP"`, `"weighted plurality" "FDRP" OR "direct reply" "iterative voting" "Meir"`, `"Polukarov" "Rosenschein" "Jennings" "weighted" "plurality" "direct" "conjecture" OR "counterexample"`, `"10.1016/j.artint.2017.08.002" "weak-FDRP"` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1606.05837/citations` returned `429` (covered via `S2 DOI:10.1016/j.artint.2017.08.002/citations` = `36` + `CR`/`OC` `25`).
- Non-arXiv 2026 paper **`Complexity of (Non-)Convergence in Iterative Voting`** (S2 #3) and paywalled Elsevier *AIJ* **252**:100–122 final PDF (vs. verbatim `arXiv:1606.05837v1` + `SLNSumEval`/`choco-atlas` excerpts) were not read in full — flag for Gate 3 web check!
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
