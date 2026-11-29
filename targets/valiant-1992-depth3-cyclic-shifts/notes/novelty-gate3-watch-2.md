# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/valiant-1992-depth3-cyclic-shifts/` (Leslie G. Valiant, *"Why is Boolean Complexity Theory Difficult?"*, LMS Lecture Notes 169:84–94, 1992, `doi:10.1017/cbo9780511526633.008`, Conjecture 1 for general permutations $\pi \in S_n$ at $\varepsilon \le 1/2$, $\Delta(\Gamma) \le 3$, sufficiently large $n$; restated in Søren Riis, *Electron. J. Combin.* 14(1) #R44, 2007, `doi:10.37236/962`, and Afshani–Freksen–Kamma–Larsen, `arXiv:1902.10935v1`, `con:v1` — proved unconditionally for all $n \ge 1108$ via $k \times k$ strictly upper triangular zero-submatrices, asymptotically $(1 - \frac{2}{3\sqrt{3}} - o(1))n \approx 0.6151n > n/2$, plus $\Delta \le 4$, $|E| \le 3n, 4n$, and general $d \ge 2$ extensions, while leaving cyclic shifts for $\varepsilon \in [1/4, 1/2)$ and Conjecture 2 open)
- **Checked at (UTC):** `2026-11-29T05:56:22Z`–`2026-11-29T05:58:25Z`
- **Status:** **PASS** (Gate 3 novelty clear; no prior or concurrent unconditional proof of Valiant 1992 Conjecture 1 or $\alpha_d = 1 - (d-1)d^{-d/(d-1)}$ strictly upper triangular zero-submatrix bound found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, `1,773` files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1902.10935" "2601.16614" "Why is Boolean Complexity" "guessing number" "strictly upper triangular"`
   - Result: `0 lines across 0/1773 files`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `1902.10935` (`counts={}`), `"Valiant Conjecture 1"` (`counts={}`), `"guessing number"` (unrelated OEIS/array-recurrence/interval-graph/matrix-inverse entries), `"strictly upper triangular"` & `"cyclic shifts"` (only unrelated Shub–Smale `0099c1cf2ff2` report).
   - `https://lefttosolve.com/api/problems?q=Valiant`: `6` unrelated `formal-conjectures` items.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs 1902.10935 --no-cache`: `1902.10935v1` sole version.
   - `query --id-list 1902.10935,2601.16614,2610.09367,2610.10108 --no-cache`: confirms sole/latest versions `1902.10935v1` (AFKL19, conditional on Li–Li), `2601.16614v2` (Riis Aug 2026 Term Coding, 0 Valiant Conjecture 1 bounds), `2610.09367v1` & `2610.10108v1` (Oct 2026 refutations of Li–Li, invalidating AFKL19 Theorem 3).
4. **Live GitHub (`gh search`):**
   - `gh search repos '"Valiant" "guessing number"'`: `[]`.
   - `gh search code '"1902.10935"'`, `'"strictly upper triangular" "Valiant"'`, `'"guessing number" "n/2" "permutation"'`: `[]` across all 3 queries.
5. **Crossref, OpenCitations, Zenodo, ECCC (`eccc.weizmann.ac.il`), & Web Search (`search_web`):**
   - Riis 2007 (`10.37236/962`): Crossref `cited_by=35`, OpenCitations `34` records; AFKL19 (`10.4230/LIPIcs.ICALP.2019.10`): OpenCitations `3` records (already checked in Gate 2 / `AUDIT.md` §4 alongside all 82 S2 citers of Riis 2007 and 101 S2 citers of Valiant 1992).
   - Zenodo (`q=1902.10935 OR ("Valiant" AND "guessing number")`): `0` hits.
   - Live `https://eccc.weizmann.ac.il/year/2026/`: `1902.10935`, `guessing number`, `cyclic shift` all absent.
   - `search_web` for `"Valiant" "Conjecture 1" ("guessing number" OR "information defect" OR "1902.10935" OR "Riis") proved OR settled OR resolved` and `("strictly upper triangular submatrix" OR "upper triangular submatrix") ("bipartite" OR "degree 3" OR "3\sqrt{3}" OR "0.615")`: confirms Valiant Conjecture 1 remained open and `0` prior proofs of the $\alpha_d = 1 - (d-1)d^{-d/(d-1)}$ strictly upper triangular zero-submatrix theorem exist.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Afshani–Freksen–Kamma–Larsen (`arXiv:1902.10935v1`, ICALP 2019):** Proved only the cyclic-shift case for $\varepsilon \le 1/300$ *conditioned* on the Li–Li Undirected $k$-Pairs Conjecture, which was refuted in October 2026 by Zhang–Li–Li (`2610.09367v1`) and Braverman–He (`2610.10108v1`).
- **Søren Riis (*EJC* 2007 #R44 & `arXiv:2601.16614v2`, 2026):** Refuted cyclic-shift Conjecture $1'$ at $\varepsilon = 1/2$ for odd $n \ge 5$, and reduced general-permutation Conjecture 1 to Statement $S_2$ (itself refuted by $T_7$ in `PROOF.md`) without proving Conjecture 1.
- **Jukna–Schnitger (`arXiv:1005.1009v1`, *JCSS* 2011):** Notes triangular submatrices yield min-rank/circuit bounds without proving existence for sparse bipartite graphs.

## What Was Not Covered

- `arxiv_fetch.py query 'cat:cs.CC AND (all:"guessing number" OR ...)'` timed out on the arXiv export API (`--id-list` check succeeded live; `watch/snapshots/arxiv/` and web search covered recent arXiv).
- OpenAlex and Semantic Scholar live APIs returned rate-limit `429` earlier in this session (`AUDIT.md` §4 already inspected all 82 S2 citers of Riis 2007 and 101 S2 citers of Valiant 1992). Closed-access venues and private repositories are not covered.
