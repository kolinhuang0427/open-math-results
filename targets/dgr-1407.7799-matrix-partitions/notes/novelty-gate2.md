# Gate 2 Novelty Receipt — `dgr-1407.7799-matrix-partitions`

- **Timestamp (UTC):** `2026-12-13T10:03Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#765`: **ZERO prior counterexamples or proofs of Conjecture 1 (`#M-Partitions` vs `#List-M-Partitions` dichotomy)** found across *DAM* 2016 `10.1016/j.dam.2016.05.001` [`CR` `0`, `OC` `0`], `GGMRY` `1306.5176` [ALL `3` S2 citers inspected], `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search!)
- **Exact statement checked:** Martin Dyer, Leslie Ann Goldberg, & David Richerby, *Counting `4 x 4` Matrix Partitions of Graphs*, `arXiv:1407.7799v4` (Jun 29, 2016) / *Discrete Appl. Math.* **210**:151–162 (2016, `doi:10.1016/j.dam.2016.05.001`), Conjecture 1 (`conj:dichotomy` L446–451, `conjecturetoquote` L557–560): **DISPROVED** via explicit `8 x 8` symmetric matrix `M in {0, 1, *}^{8 x 8}` whose `#List-M-Partitions` is `#P`-complete (derectangularising sequence `({0,1},{2,3,4},{6,7})` + direct `#BIS` parsimonious reduction) yet whose unlisted `#M-Partitions` is in **`FP` (`O(n^5)`)** via split-graph clique enumeration + `T_2 = T_1 x T_3` product decoupling. *(Minimum counterexample size in `{5,6,7,8}` and corrected general dichotomy criterion explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:59Z`), `novelty_grep.py` (`313` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits (`dgr-attack` Sweep 299 GH issues/PRs `0/0`; `2612.00218` is Sylvester Hadamard sign-rank).
2. **Live arXiv API (`09:59Z`):** `1407.7799v4` (`2016-06-29T14:19:49Z`, `10.1016/j.dam.2016.05.001`) remains latest version.
3. **Citation Tracking (`10.1016/j.dam.2016.05.001` & `GGMRY` `1306.5176`):**
   - `CR DAM16`: **`0`**, `OC DAM16`: **`0`**, `S2 DAM16` / `S2 1407.7799`: `404` (unindexed in S2).
   - `S2 ARXIV:1306.5176/citations` (`GGMRY`): **`3` works** — ALL 3 titles inspected: (1) *Parameterized Complexity Classification of Deletion to List Matrix-Partition* (2019), (2) *Matrix Partitions of Graphs: Algorithms and Complexity* (2016), (3) *Counting, modular counting and graph homomorphisms* (2016).
4. **GitHub Code Search (`gh api search/code`, `09:59Z`):** `"1407.7799"` (`13`, game/seismic/image-dataset noise), `"derectangularising" OR "derectangularizing"` (`0`), `repo:open-goat/pequalnp-proofs "1407.7799"` (`0`).
5. **Web Search (`google_search`, `09:59Z`):** `"matrix partitions" "counting" "derectangularising" OR "derectangularizing" OR "List-M-Partitions"`, `"1407.7799" OR "Dyer" "Goldberg" "Richerby" "matrix partitions" 2016..2026`, `"counting matrix partitions" "#P" "FP" "counterexample" OR "5 x 5" OR "8 x 8" OR "dichotomy"` -> `0` prior counterexamples.

## Coverage Gaps (re-check at Gate 3)
- `S2` returned `404` for `10.1016/j.dam.2016.05.001` and `1407.7799` (covered via `CR` `0`, `OC` `0`, and `S2 GGMRY 1306.5176` = `3`); the 3 non-arXiv 2016–2019 works citing `1306.5176` and Elsevier-paywalled *DAM* **210**:151–162 final PDF (vs. verbatim `1407.7799v4`) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
