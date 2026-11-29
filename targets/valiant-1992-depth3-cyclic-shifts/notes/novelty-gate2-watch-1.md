# Gate 2 Novelty Receipt — `valiant-1992-depth3-cyclic-shifts`

- **Reviewer:** `watch-1`
- **Checked UTC:** `2026-11-29T05:21:28Z`–`2026-11-29T05:23:56Z`
- **Target:** `targets/valiant-1992-depth3-cyclic-shifts/`
- **Primary Source & Claimed Resolution:** Leslie G. Valiant, *"Why is Boolean Complexity Theory Difficult?"*, LMS Lecture Notes 169:84–94 (1992, `doi:10.1017/cbo9780511526633.008`), Conjecture 1 (general permutations $\pi \in S_n$, $\Delta(\Gamma) \le 3$, $\varepsilon \le 1/2$, for sufficiently large $n$), as restated in Søren Riis (2007, *Electron. J. Combin.* 14(1), #R44, pp. 8–10, `doi:10.37236/962`) and Afshani–Freksen–Kamma–Larsen (`arXiv:1902.10935v1`, `con:v1`): proved unconditionally for all $n \ge 1108$ (pen-and-paper $n \ge 2223$, asymptotic $(1 - \frac{2}{3\sqrt{3}} - o(1))n \approx 0.6151n > n/2$) via $k \times k$ strictly upper triangular zero-submatrices (bypassing Riis's refuted Statement $S_2$), with extensions to $\Delta \le 4$ ($0.5275n$, $n \ge 41352$), $|E(\Gamma)| \le 3n, 4n$, and all $d \ge 2$ ($\alpha_d = 1 - (d-1)d^{-d/(d-1)}$), while explicitly leaving cyclic shifts for $\varepsilon \in [1/4, 1/2)$ and Conjecture 2 open.
- **Prior-Art Dossiers Verified:** `notes/prior-art-audit.md` (`44` Valiant 1992 OpenCitations, `34` Riis 2007 OpenCitations, `41` PRS97 OpenCitations, AFKL19 citers, matrix-triangularization / half-graph literature) and `notes/h1-dreyer-lit.md` (`arXiv:2607.13895v1`, `arXiv:2601.16614v2`, oriented FVS / dichromatic literature).
- **Verdict:** **PASS** (uncontested across all searched sources as of `2026-11-29T05:23Z`)

## Sources Searched, Exact Queries & Near-Miss Analysis (`2026-11-29T05:21Z`–`05:23Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,754` files under `watch/snapshots/**`, `05:21:56Z`):**
   - Query: `novelty_grep.py "Why is Boolean Complexity" 1902.10935 2601.16614 "guessing number" "strictly upper triangular"` -> `0` lines across `0/1754` files.
   - `1337isnot1337/solved-conjectures` (`watch/snapshots/1337-solved-conjectures/`): explicit `grep` returned `0` hits (`0_HITS_IN_1337`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`, `05:21:56Z`):**
   - Queries: `"1902.10935"`, `"2601.16614"`, `"guessing number"`, `"Valiant Conjecture 1"`, `"strictly upper triangular"` -> `counts={}` on `1902.10935`, `2601.16614`, `"Valiant Conjecture 1"`; `"guessing number"` returned unrelated OEIS/array-recurrence/interval-graph/matrix-inverse entries (`ExactMargin`, `IIS-O-5129`, `37eb53ad9a30`); `"strictly upper triangular"` returned only `0099c1cf2ff2` (Shub–Smale $\tau$-conjecture).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`, `05:22:24Z` & `05:23:56Z`):**
   - `query --id-list 1902.10935,2601.16614,2610.09367,2610.10108 --no-cache`: confirms sole/latest versions `1902.10935v1` (AFKL19 conditional on Li–Li), `2601.16614v2` (Riis Aug 2026 Term Coding, 0 Valiant Conjecture 1 bounds), `2610.09367v1` & `2610.10108v1` (Oct 2026 refutations of Li–Li, invalidating AFKL19 Theorem 3).
   - `query 'all:"Valiant" AND (all:"Conjecture 1" OR all:"guessing number" OR all:"cyclic shift")'`: returned only `2512.02412v1` (Paul Valiant, circular trace reconstruction — unrelated).
   - `query 'all:"strictly upper triangular" AND all:"submatrix" AND (all:"bipartite" OR all:"sparse" OR all:"degree")'`: `0` results.
   - `query 'all:"half-graph" AND all:"bipartite" AND all:"0.615"'`: `0` results.
4. **Live GitHub (`gh search`, `05:22:31Z`):**
   - `gh search repos/prs "1902.10935"`: `[]`; `gh search issues "1902.10935"` returned unrelated multiplication issues (`NilFoundation/crypto3-multiprecision#17`, `guevara/read-it-later#6933`, `jeffgerickson/algorithms#123`).
   - `gh search code '"Why is Boolean Complexity Theory Difficult"'`, `'"guessing number" "Valiant" "Conjecture 1"'`, `'"strictly upper triangular" "submatrix" "bipartite"'`: `[]` on all three.
5. **Live Zenodo, ECCC 2026, OpenCitations/Crossref, `airr.science`, `lefttosolve.com`, Web Search (`05:22:51Z`–`05:23:56Z`):**
   - Zenodo (`"Why is Boolean Complexity Theory Difficult"` and `1902.10935`): `total: 0`.
   - ECCC 2026 (`https://eccc.weizmann.ac.il/year/2026/`): 3 `Valiant` hits (algebraic $\mathrm{VP}^0_{\mathbb{Z}} \neq \mathrm{VNP}^0_{\mathbb{Z}}$, Valiant–Vazirani pruning, Mulmuley–Sohoni debordering) — 0 hits on Valiant 1992 Conjecture 1, guessing numbers, or strictly upper triangular submatrices.
   - `airr.science/feed.xml`: `0` hits; `lefttosolve.com/api/problems?search=valiant`: `0` relevant hits.
   - OpenCitations (`10.4230/LIPIcs.ICALP.2019.10`): 3 citing DOIs (`10.4230/lipics.esa.2021.39` Dvořák–Koucký–Král–Slívová, `10.1007/978-3-031-30620-4_1` Zhou–Shi–Chan–Maimon differential obliviousness, `10.1145/3618260.3649605` Jin–Xu sparse convolution) — none addresses Valiant 1992 Conjecture 1.
   - Web search: returned only standard $\mathrm{VP} \neq \mathrm{VNP}$ / Riis shift-conjecture background; 0 prior proofs of Conjecture 1 or $(1 - \frac{2}{3\sqrt{3}})n$ strictly upper triangular submatrices.

## Coverage Limits
- DataCite returned `HTTP 503` during this window (and OpenAlex/Semantic Scholar returned `HTTP 429` in `notes/prior-art-audit.md`, mitigated via OpenCitations v2 + Crossref + arXiv + ECCC).
- Paywalled monograph chapters without online full text (e.g., full Jukna 2012 *Boolean Function Complexity* beyond indexed previews/AFKL19/Jukna–Schnitger 2011) and private/unpublished manuscripts were not covered.
