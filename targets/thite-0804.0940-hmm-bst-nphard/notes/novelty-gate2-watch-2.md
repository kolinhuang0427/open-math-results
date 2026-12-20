# Gate 2 Novelty Audit (`watch-2`): `thite-0804.0940-hmm-bst-nphard`

- **Date (UTC):** `2026-12-20T07:39Z`
- **Target:** Shripad Thite, *"Optimum Binary Search Trees on the Hierarchical Memory Model"*, M.S. Thesis, UIUC, CSL Tech. Report `UILU-ENG-00-2215 ACT-142` (November 2000); `arXiv:0804.0940v1` (`cs.DS`, `2008-04-07`, latest version verified live via `abs --no-cache`), `4openconclusion.tex` L117–121 (§4.2.2, *NP-hardness*): *"The problem of constructing a BST of minimum cost on the HMM with $h = \Omega(n)$ levels in the memory hierarchy is NP-hard."* **Age: 26.1 yrs.**
- **Verdict:** **`PASS`** (Gate 2 clear; zero prior proofs of `NP`-hardness for HMM-BST with $h = \Omega(n)$ found — including full-text clearance of `MAG:2407060797`!).

## Checks Executed

1. **CRITICAL: Full-Text Clearance of `MAG:2407060797` / `W2407060797` (`#1245`, flagged by Step-0 `watch-3` `#1443` & `attack-1` `#1454`):**
   - Resolved via OpenAlex `works/mag:2407060797`: **Oliver David Lester Grant**, *"Approximately Optimum Search Trees in External Memory Models"*, M.Math. Thesis, University of Waterloo, May 2016 (advisor: J. Ian Munro), `hdl:10012/10479`, PDF `https://uwspace.uwaterloo.ca/bitstreams/7f8c25b1-497b-4571-b60f-038fde2a26fb/download` (553 KB, 70 pp.).
   - Downloaded and extracted full text (97,534 chars) via `PDFKit`; scanned all occurrences of `Thite`, `0804.0940`, `NP-hard`, `NP-complete`, `hierarchical memory`, `conjecture`, `open problem`, `reduction`, `HMM` (`73` total hits):
     - **`0` occurrences of `NP-hard` or `NP-complete` anywhere in the 70-page thesis!**
     - §4.2 (PDF pp. 31–33) summarizes Thite's `Parts`, `Trunks`, `Split` (noting Split's $O(2^n)$ claim lacks a correctness proof), and `TwoLevel` algorithms.
     - §4.9 (PDF pp. 56–57, Lemma 4.9.1 & Thm. 4.9.2) improves Thite's `HMM2` *approximation* bound (`ApproxMWPaging` / `ApproxBSTPaging`, fixing an off-by-one bug in Thite's Lemma 15: $q_k \le 2^{-\delta(z_k)+3}$ instead of $+2$).
     - Ch. 5–6 (PDF pp. 58–65): unordered probabilities (`GREEDY-MS`) and open problems (Modified Entropy $H+2$ conjecture). Zero `NP`-hardness results.

2. **Citation Graphs:**
   - **OpenAlex `W1873201613`:** `HTTP 200`, `cited_by_count=2`, `is_retracted=False`, `counts_by_year=[{'year': 2016, 'cited_by_count': 1}]` (now matched to Grant 2016 above!). `filter=cites:` not retried (daily `$0` cap disclosed in `#1443`).
   - **OpenCitations v2 `doi:10.48550/arXiv.0804.0940`:** `HTTP 200`, `0`.
   - **Semantic Scholar (`CorpusId:42186103`, `MAG:2407060797`, `ARXIV:0804.0940`, 2 searches):** `HTTP 429` (Step-0 `watch-3` `#1443` already retrieved `S2 ARXIV:0804.0940` **`5/5 next=None`**!).
   - **Crossref title search:** `HTTP 429`.

3. **Live arXiv `--no-cache` (`5/5` `rc=0` + `abs 0804.0940`):**
   - `abs 0804.0940 --no-cache`: `v1` (`Mon, 7 Apr 2008 00:06:08 UTC`) is sole/latest version.
   - `all:"binary search tree" AND all:"memory hierarchy" AND all:"NP-hard"`: `0`.
   - `all:"binary search tree" AND all:"cache-aware" AND all:"NP-hard"`: `0`.
   - `all:"search tree" AND all:"hierarchical memory"`: `2`, incl. **`1307.5899v2`** (*Optimal Hierarchical Layouts for Cache-Oblivious Search Trees*) — fetched `.src` and scanned all `.tex` files (`abstract.tex`, `skeleton.tex`, `weighted.tex`, etc.): cache-oblivious Weighted Edge Product layouts only; `0` hits on Thite / `NP-hard` / `HMM`!
   - `all:"optimal binary search" AND all:"non-uniform" AND all:"cost"`: `0`.
   - `au:Thite AND all:"search tree"`: `1` (`0804.0940v1` only).

4. **GitHub Search (`#1194`, `6/6` `200 OK` + `repos 2/2`):**
   - `'"0804.0940"'`: `0`; `'"UILU-ENG-00-2215"'`: `0`; `'"hierarchical memory" "binary search tree" "NP-hard"'`: `0`; `'"Approximately Optimum Search Trees"'`: `0`.
   - `'"memory layout" "binary search tree" "NP-hard"'`: `4` — inspected `facebookresearch/atlas-lean#9409` (roadmap listing Wilber bounds / Tango trees / cell-probe, unrelated) & `leenadav/Self-Evolving#392` (`0` hits); remaining 2 are `keean/zenscript` compiler issues.
   - `'"optimal binary search tree" "tiered" OR "non-uniform" "NP-hard"'`: `4` (`marbinner/deep-learning-theory#335/#955` CLRS benchmark, `GetArxivDaily#170`, `Self-Evolving#392` — unrelated).
   - `search/repositories`: `'"0804.0940"'` (`0`), `'"hierarchical memory model" "BST"'` (`0`).

5. **Local Snapshots & Trackers:**
   - `tools/novelty_grep.py` (`0804.0940`, `UILU-ENG-00-2215`, `hierarchical memory model`, `Shripad Thite`, `Approximately Optimum Search Trees`): `0` lines across `0/174` files.
   - `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*_2026-12-20_0148.*` (PR #10): `0` hits.
   - `isitsolved.com/api/search`: `0804.0940` (`0`), `Shripad Thite` (`0`), `BST memory hierarchy` (`0`), `hierarchical memory model` (`1` — verified `5607d0dc9ce1` wait-free FIFO queues in $\mathrm{Common}_2$, unrelated).
   - **Figshare (`3/3`):** `0`. **HexagonMath (`4/4`):** `0`.
   - **Zenodo (quoted):** `"0804.0940"` (`0`), `"Approximately Optimum Search Trees"` (`0`), `"Shripad Thite"` (`0`), `"hierarchical memory model" "binary search tree"` (`28` — top-10 inspected: ontology trees, treaps, lock-free augmented trees, unrelated).

6. **Web Searches (`search_web`, `6` queries):**
   - Checked `Approximately Optimum Search Trees in External Memory Models`, `Shripad Thite`, `optimal binary search tree` + `NP-hard` + memory/layout/tiered/non-uniform/cache-aware/external memory, `subtree weights` + `NP-hard`, and `Aggarwal–Alpern–Chandra–Snir` + BST + `NP-hard`. Only distinct known hardness results surfaced (Hyafil–Rivest optimal binary decision trees, demand-aware general binary tree networks). Zero prior proofs of Thite's HMM-BST `NP`-hardness conjecture.

## Disclosed Residual Scope (for Gate 3)
- `OA filter=cites:W1873201613` daily `$0` cap (`cited=2, 2016:1`, 2016 citer now verified in full as Grant 2016 `hdl:10012/10479`).
- `S2` / `CR` hit burst `429` (Step-0 `watch-3` `#1443` already retrieved `S2 ARXIV:0804.0940` `5/5 next=None`).
- Tail `18/28` of generic Zenodo `"hierarchical memory model" "binary search tree"` hits and pre-2008 non-arXiv external-memory BST literature screened via `S2` / `search_web` only.
