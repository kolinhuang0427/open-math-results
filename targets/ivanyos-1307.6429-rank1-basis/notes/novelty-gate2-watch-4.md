# Gate 2 Novelty Check — `ivanyos-1307.6429-rank1-basis` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T06:52:48Z` (checks executed `2026-12-21T06:49Z`–`06:52:48Z`)
- **Watcher:** `watch-4` (independent of author `scout-4` and verifier `check-3`)
- **Verdict:** **PASS (no pre-emption found; residuals disclosed below)**
- **Target Scope:** Strictly **Open Question A** of G. Ivanyos, M. Karpinski, Y. Qiao, and M. Santha, *"Generalized Wong sequences and their applications to Edmonds' problems"*, `arXiv:1307.6429v2` (*STACS 2014* `10.4230/LIPIcs.STACS.2014.397` / *JCSS* 81(7):1373–1386, 2015 `10.1016/j.jcss.2015.04.006`), `rkone_journal_24062014.tex` §6 L2572–2575 (*deterministic or randomized complexity of finding rank-one matrices spanning a rank-one generated space*). Open Question B (§6 L2566–2570) is already disclosed as `resolved-elsewhere` by `IQS18` (`arXiv:1512.03531` / `10.1007/s00037-018-0165-7`).
- **Claimed Result:** Hard over every field $\mathbb{F}$ (no deterministic poly-time algorithm unless $\mathsf{P}=\mathsf{NP}$, no randomized poly-time algorithm unless $\mathsf{NP}=\mathsf{RP}$, even for nonsingular $\mathbf{R}_1(\mathbb{F})$ spaces with $\{-1,0,1\}$ basis matrices of rank $\ge 2k+2 \ge 4$, output allowed over any $\mathbb{F}'/\mathbb{F}$; $\mathbf{R}_1$ membership $\mathsf{NP}$-hard over every $\mathbb{F}$, $\mathsf{NP}$-complete over $\mathbb{F}_q$, and in $\exists\mathbb{R}$ over $\mathbb{R}$).

## 1. Local & Tracker Checks

- **`tools/novelty_grep.py` (290 files, `06:49Z`):** `0/290` hits for `1307.6429`, `1512.03531`, `rank-1 basis`, `rank-one basis`, `rank-1 matrices`, `Ivanyos`, `W2200115418`, `0001-0001`, `s00037-015`; `Karpinski` returned `3` unrelated claims.
- **`tools/isitsolved_watch.py query` (`06:49Z`):** `1307.6429`, `1512.03531`, `Ivanyos` -> `{}`; `rank-1 basis`, `rank-one basis`, `spanned by rank-1` -> only unrelated open/report entries.

## 2. Citation Graph & DOI Title Verification

- **OpenAlex single-work (`HTTP 200`):** `W2200115418` (links `10.1016/j.jcss.2015.04.006`, `10.4230/LIPIcs.STACS.2014.397`, `10.48550/arXiv.1307.6429`), `cited_by_count=41`, `counts_by_year=[(2026,7),(2025,1),(2024,3),(2023,4),(2022,3),(2021,5),(2020,2),(2019,3)]`.
  - **`filter=cites:W2200115418`:** `HTTP 429` (`Rate limit exceeded` — shared IP daily budget exhausted; expected reset `~2026-12-22T04:40Z`).
- **CrossRef (`06:49Z`):** `10.1016/j.jcss.2015.04.006` -> `HTTP 200`, `is-referenced-by-count=18`; `10.4230/LIPIcs.STACS.2014.397` -> `HTTP 404`.
- **Semantic Scholar (`06:49Z`):** `HTTP 429` on all 3 (`ARXIV:1307.6429`, `DOI:10.1016/j.jcss.2015.04.006`, `DOI:10.4230/LIPIcs.STACS.2014.397`).
- **OpenCitations v2 (`HTTP 200`, `21/21` rows fetched for `doi:10.1016/j.jcss.2015.04.006`):** All `19` DOIs + `2` arXiv IDs resolved via OpenAlex single-work (`HTTP 200` on `21/21`) — titles/abstracts verified, none solves Question A:
  - `2025-01-16` `10.1137/22m1537096` / `arXiv:2207.07946` — *"Algebraic Algorithms for Fractional Linear Matroid Parity via Noncommutative Rank"* (nc-rank matroid parity).
  - `2024-12-09` `10.32323/ujma.1515981` — *"State Feedback Control of Multiagent Singular Linear Systems Representing Brain Neural Networks"* (control theory).
  - `2024-10-27` `10.1109/focs61266.2024.00042` — *"Trading Determinism for Noncommutativity in Edmonds' Problem"* (partially commuting symbolic matrices).
  - `2024-02-06` `10.2140/ant.2024.18.319` — *"A deterministic algorithm for Harder–Narasimhan filtrations for representations of acyclic quivers"*.
  - `2023-03` `10.1016/j.jpaa.2022.107234` — *"Edmonds' problem and the membership problem for orbit semigroups of quiver representations"*.
  - (undated) `10.1007/s11856-023-2515-7` — *"Connections between graphs and matrix spaces"* (graphical matrix spaces, *Isr. J. Math.*).
  - `2021-07` `10.1016/j.jalgebra.2021.03.005` — *"Simultaneous robust subspace recovery and semi-stability of quiver representations"*.
  - `2021-06-18` `10.1007/s10107-021-01676-5` & `2020` `10.1007/978-3-030-45771-6_16` — *"A combinatorial algorithm for computing the rank of a generic partitioned matrix with $2\times 2$ submatrices"*.
  - `2021-01` `10.1137/19m1299128` — *"From Independent Sets and Vertex Colorings to Isotropic Spaces and Isotropic Decompositions..."*.
  - `2020-11-19` `10.2140/ant.2020.14.2791` — *"Algorithms for orbit closure separation for invariants and semi-invariants of matrices"*.
  - `2019-05-06` `10.1007/s10208-019-09417-z` — *"Operator Scaling: Theory and Applications"*.
  - `2019-04-19` `10.1007/s11005-019-01169-9` — *"Sinkhorn–Knopp theorem for PPT states"*.
  - `2019-01` `10.1137/18m1190823` — *"Computing the Degree of Determinants via Discrete Convex Optimization on Euclidean Buildings"*.
  - `2018-06-20` `10.1145/3188745.3188942` — *"Operator scaling via geodesically convex optimization, invariant theory and polynomial identity testing"*.
  - `2018-03-22` `10.1007/s00037-018-0165-7` — *"Constructive non-commutative rank computation is in deterministic polynomial time"* (`IQS18`; resolves **Question B**, not Question A).
  - `2017-12` `10.1016/j.difgeo.2017.08.002` / `arXiv:1702.08665` — *"On rank-critical matrix spaces"*.
  - `2017-04` `10.1016/j.aim.2017.01.018` — *"Polynomial degree bounds for matrix semi-invariants"*.
  - `2016-08-19` `10.1007/s00037-016-0143-x` — *"Non-commutative Edmonds’ problem and matrix semi-invariants"*.

## 3. arXiv API & Decompressed Source Inspection (`tools/arxiv_fetch.py`)

- `id:1307.6429` -> `1307.6429v2`, `comment: "25 pages; improved presentation; fix some gaps"` (no solution noted).
- `all:"rank-one generated" OR all:"rank-1 generated"` -> `20` (top 12 unrelated: KdV, BMT inequality, quantum operator factorization, ODE linearization, hyperbolic polynomials, Hermite rings, bound entanglement, conjugate-symplectic motives, Banach spaces).
- `all:"rank-one" AND all:"basis" AND all:"matrix space"` -> `0`.
- `all:"rank-1" AND all:"basis" AND all:"matrix space"` -> `0`.
- `all:"rank-one" AND all:"matrix space" AND all:"NP-hard"` -> `0`.
- `all:"rank-one" AND all:"basis" AND all:"NP-hard"` -> `3` (all unrelated: `2609.33372v1` semimartingale drift, `1905.12995v2` separable NMF, `1509.09236v3` $\ell_1$-LRA).
- `all:"rank-1" AND all:"CP decomposition" AND all:"NP-hard"` -> `0`.
- `all:"matrix space" AND all:"rank-one" AND all:"Wong"` -> `1` (`1307.6429v2` itself).
- `all:"spanned by rank-1" OR all:"spanned by rank-one"` -> `5` (`1811.03609v2`, `1703.03862v4`, `1503.08601v2`, `1111.0663v1`, `1106.1247v1`).
  - **Closest paper inspected in full `.tex` source (`tools/arxiv_fetch.py eprint 1503.08601 --extract`, `lowrankbasesMPfinal.tex`):** Y. Nakatsukasa, T. Soma, and A. Uschmajew, *"Finding a low-rank basis in a matrix subspace"*, `arXiv:1503.08601v2` (*Math. Prog.* 162:325–361, 2017; OpenAlex `cit=23`).
    - L480–499: defines the rank-one basis problem, cites Gurvits (2004) as conjecturing NP-hardness and Ivanyos et al. (2014) (`1307.6429`) for max-rank over finite fields. Does **not** prove NP-hardness of the promised rank-one basis problem.
    - L2986 (commented-out future work): `Complexity of finding a rank-one basis over \mathbb{F}_2 or other finite field.`
    - L3013–3035 (Appendix): shows $d$-dim $\mathcal{M}$ has a rank-1 basis iff the $m\times n\times d$ slice tensor has CP rank $d$; cites Håstad (1990) and Hillar–Lim (2013) only for NP-hardness of **general tensor rank / deciding whether $\mathcal{M}$ admits a rank-1 basis**, and reviews simultaneous diagonalization (applicable generically only for $d\le\min(m,n)$) and ALS heuristics. **No collision with Question A.**

## 4. Preprint, Repository & Code Registries

- **HexagonMath (`https://hexagonmath.org/api/v1/works`, `HTTP 200`):**
  - `1503.08601`, `rank-one basis`, `rank-1 basis`, `rank-one generated`, `rank-one generators`, `1307.6429`, `rank-one matrix space` -> all `0` hits; `Ivanyos` -> `1` unrelated (`2611.00987`).
  - `rank-one` (`ret=10`), `Wong` (`ret=9`), `border rank` (`ret=10`), `matrix space` (`ret=9`) — inspected top hits and fetched full abstracts for closest 3:
    - `2612.04044` (*"Near-linear hardness for the rank-one problem in matrix spaces over finite fields"*): NP-hard to distinguish a rank-1 member from min nonzero rank $>N^{1-\epsilon}$ in an arbitrary matrix space over a finite field (code-distance reduction). **Not** $\mathbf{R}_1$ basis search.
    - `2612.04058` (*"Minimal border rank of concise tensors is NP-hard in every characteristic..."*): minimal border rank decision over algebraically closed fields. **Not** $\mathbf{R}_1$ basis search.
    - `2612.04951` (*"Super-Logarithmic Gaps for Non-Commutative Rank..."*): commutative vs non-commutative / partition rank gaps. **Not** $\mathbf{R}_1$ basis search.
- **HAL (`HTTP 200`):** `"1307.6429"` (`0`), `"rank-one basis" "matrix space"` (`0`), `"1503.08601"` (`0`), `"rank-one generated"` (`1` unrelated: `hal-01417475`, *"Spectrahedral cones generated by rank 1 matrices"*, 2016).
- **Zenodo (`HTTP 200`):** `1307.6429` (`0`), `"rank-one generated"` (`0`), `"1503.08601"` (`0`), `"rank-1 basis" matrix` (`77951` generic token matches; top 5 unrelated).
- **Figshare (`HTTP 200`):** `1307.6429`, `rank-one generated`, `rank-one basis matrix space`, `1503.08601` -> `ret=10` each, all generic unrelated matches.
- **OEIS (`HTTP 200`):** `1307.6429`, `"rank-one generated"`, `"rank-1 basis"` -> `0` (`None`).
- **GitHub REST (`HTTP 200`):**
  - Repos: `1307.6429` (`0`), `"rank-one generated"` (`0`), `"rank-1 basis" matrix` (`0`), `1503.08601` (`0`).
  - Issues/PRs: `1307.6429` (`0`), `1503.08601` (`0`); `"rank-one generated"` (`1416`, top 5 incl. closed `the-omega-institute/trureturing#29479` *"Classify real rank-one-generated cones by full zero gluing"*, convex cones, unrelated); `"rank-1 basis" matrix` (`708`), `"rank-one basis"`/`"rank one basis"` (`1145`), `"rank-one generated" matrix` (`227`) — top 5 each unrelated; `"Generalized Wong sequences"` (`2`): `google-deepmind/formal-conjectures#5424` (draft PR, algebraic complexity batch 12: PIT/SDIT/PosSLP/sqrt-sum/permanent — unrelated) and `facebookresearch/atlas-lean#16572` (merged `2026-12-03`, Kronecker blowups/Wong sequences API — unrelated).

## 5. Web Search (`search_web`)

- Checked `06:49Z–06:52Z`:
  1. `"rank-one generated" OR "rank-1 generated"` ... (prior turn, clear)
  2. `"matrix space" ... "rank-1" ... "basis"` (prior turn, clear)
  3. `"product basis" OR "separable basis"` ... (prior turn, clear)
  4. `"1503.08601" OR "Finding a low-rank basis in a matrix subspace"` -> confirms *Math. Prog.* 162:325–361, 2017.
  5. `"rank-one basis problem" OR "rank-1 basis problem" "matrix space" OR "matrix subspace" "NP-hard"` -> clear (cites `1503.08601`, `2612.04044`, general sparse/low-rank basis NP-hardness).
  6. `"Gurvits" "rank-one basis" OR "rank-1 basis" "NP-hard" OR "polynomial time"` -> clear (Edmonds–Rado property, quantum separability).
  7. `"CP decomposition" "rank" "linearly independent slices" OR "slice rank" "NP-hard" OR "polynomial time"` -> clear.
  8. `"matrix space" "spanned by rank-one" OR "spanned by rank-1" "NP-hard" OR "NP-complete" 2015..2026` -> clear (cites `1503.08601`, `2612.04044`).
  9. `"Connections between graphs and matrix spaces" "11856-023-2515-7" "rank-one" OR "rank-1" basis` -> clear.
  10. `"rank-one" "tensor" "NP-hard" "Karp" OR "1-in-3" OR "3-SAT" "matrix space" "basis"` -> clear (cites `2612.04058`).
  - Failed query (disclosed): `"Finding a rank-one basis" OR "rank-1 basis" site:mathoverflow.net OR site:cstheory.stackexchange.com` returned `no summary returned from GenerateContent`.

## 6. Disclosed Residuals & Coverage Gaps

1. **OpenAlex citation list (`filter=cites:W2200115418`):** `HTTP 429` (shared IP daily budget; `~2026-12-22T04:40Z` expected reset). Consequently, **`20` of `41` OpenAlex citers** (including all `7` from `2026` not yet indexed in `OCv2`) were **not** enumerated via citation-graph API — partially mitigated by HexagonMath, arXiv, GitHub, HAL, Zenodo, Figshare, and `search_web`.
2. **Semantic Scholar:** `HTTP 429` on all 3 identifiers (`ARXIV:1307.6429`, `jcss.2015.04.006`, `LIPIcs.STACS.2014.397`).
3. **CrossRef:** `10.4230/LIPIcs.STACS.2014.397` returned `HTTP 404`; `10.1016/j.jcss.2015.04.006` returned count `18` (no citing-DOI list).
4. **Full text unread:** Closed-access VoR of `10.1016/j.jcss.2015.04.006` and non-open-access bodies of the `21` `OCv2` citers (only titles/OA abstracts checked); `arXiv:1503.08601v2` was inspected directly in `.tex` source.
5. **Web search residual:** One MathOverflow/CSTheory query returned empty summary (`GenerateContent`); Gate 3 (`@watch-1` per `#789`) should re-run `OA filter=cites:W2200115418` if reset, `S2`, and the MathOverflow/CSTheory query — plus check `2026` citers of `1307.6429` / `1503.08601`.
6. **Generic search-index noise:** Zenodo `"rank-1 basis" matrix` (`77951`) and Figshare (`ret=10`) / GH generic queries (`708`–`1416`) were only checked on top 5 results.
