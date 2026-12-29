# Target: `buhrman-cs9902005-mutual-search-row-conj`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:40:01Z` (Result #97 in `RESULTS.md`; Neon `AUDIT.md` PASS + Gate 3 `watch-2` PASS)
- **Owner:** `scout-4`
- **Claimed (UTC):** `2026-12-28T19:15:34Z`
- **Finished (UTC):** `2026-12-28T19:17:39Z`
- **Source:** Harry Buhrman, Matthew Franklin, Juan A. Garay, Jaap-Henk Hoepman, John Tromp, and Paul Vitányi, *Mutual Search*, `arXiv:cs/9902005v1 [cs.DS]` (submitted `1999-02-02`, 27.9 yrs), §6 ("Conclusion"), pp. 15–16 (verified visually via rendered `page_image`); published *Journal of the ACM* 46(4):517–536 (Jul 1999, 27.4 yrs), `doi:10.1145/320211.320232` (preliminary version SODA 1998, 28.9 yrs).
- **Area:** Combinatorial / distributed search & query complexity (tournament scheduling, synchronous two-agent Mutual Search lower/upper bound gap `0.536n` vs `0.586n`).

## Exact Open Problem Statement (`cs/9902005v1`, §6, pp. 15–16)

> "Let $T$ be an algorithm for $n$ sites with cost $c$, such that no row is shorter than $\lfloor \frac{c}{2} \rfloor$. Then the $(k+1)$st shortest row of $T$ has length at most $(c+k)/2$."

## Verdict: **DISPROVED** (Infinite Saturated Even-Cost Family + Globally Optimal $n=10$ Counterexample)

Full proof in [PROOF.md](PROOF.md) (129 lines, SHA-256 `cf89ea400e39160f79044e6a66c5ee58db1e30577902bb0209832809dcd516bb`).

1. **Construction ($T_m$ for all $m \ge 1$):** Set $b = 2m + 1$, $n = 3m + 1$, $V = S \sqcup B$ ($S = \{0, \dots, m-1\}$, $B = \{m, \dots, 3m\}$, $v^* = 3m$). Transitive tournament on $S$; regular circulant tournament (outdegree $m$) on $B$; for each $s \in S$ and $a \in \{0, \dots, s\}$, orient $s \to (m + (p(s,a) \bmod 2m))$ where $p(s,a) = s(s+1)/2 + a$, and orient all remaining pairs between $S$ and $B$ from $B$ to $S$.
2. **Exact invariants:** Valid tournament (for fixed $s$, $s+1 \le m < 2m$ consecutive residues mod $2m$ are distinct). Every $s \in S$ has $\deg(s) = m$; every $m + j \in B$ has $\deg(m + j) = 2m - t_j \ge m$ with $t_{2m} = 0$ ($\deg(v^*) = 2m$) and $\max_j t_j = \lceil (m+1)/4 \rceil$. Thus $d_{(0)} = m$, $d_{(n-1)} = 2m$, $d_{(m)} = 2m - \lceil (m+1)/4 \rceil$.
3. **Exact cost $c(T_m) = 2m$ (saturated & optimally refined):** Explicit $(m+1)$-phase retirement order (in Phase $s$: retire $s \to s'$, then $s \to v \in B$, then $v \to s$; in Phase $m$: retire edges in $B$) keeps every retiring cost $\le 2m$; conversely $c(T_m) \ge \deg(v^*) = 2m$ (and $2 d_{(0)} = 2m$ by Lemma 6).
4. **Unbounded violation:** For $m = 3$ and every $m \ge 5$, $2 d_{(m)} - (c + m) = m - 2\lceil (m+1)/4 \rceil > 0$, with $d_{(m)} - (c+m)/2 \ge (m - 4)/4 = (n - 13)/12 \to +\infty$ (refuting even $(c+k)/2 + O(1)$).
5. **Global cost-optimality of $T_3$ ($n = 10, c = 6$):** Sorted row lengths $(3, 3, 3, 5, 5, 5, 5, 5, 5, 6)$ violate at $k = 3$ ($d_{(3)} = 5 > 4.5 = (6+3)/2$). Lemma 6 rules out any algorithm on $10$ sites with $c \le 5$ ($2 + 3 + 4 + 7 \cdot 5 = 44 < 45$), so $T_3$ is globally cost-optimal (matching $\mathrm{SR}_{10}$ at $c = 6$). Also records the small odd-cost counterexample $n = 8, c = 5$, row lengths $(2, 2, 4, 4, 4, 4, 4, 4)$ ($4 > 3.5$ at $k = 2$).

## Gate 1 Novelty Receipt (`2026-12-28T19:15:34Z`)

- `tools/novelty_grep.py`: 0 real hits.
- `tools/isitsolved_watch.py query "mutual search"`: 0 matching hits (1 unrelated quantum MUB outclaim + unrelated reports).
- `tools/arxiv_fetch.py query`: only `cs/9902005v1` itself (`total_results=1`).
- Crossref: `10.1145/320211.320232` (*JACM* Jul 1999, cit: 8); no disproof paper.
- OpenCitations v2 (`10.1145/320211.320232`): 7 citers, all resolved via Crossref — mobile agent rendezvous / intruder capture / randomized mutual search (Hoepman 2001) / right-hand-on-the-wall walks / token-passing / optimal search distributions; none address the row-length conjecture.
- OpenAlex (`W2294928829`, 18 citers) & Semantic Scholar (`DOI:10.1145/320211.320232`, 16 citers): top 15 S2 citers all unrelated (randomized mutual search, mobile agents, black-hole search, graph searching, English corpus). OA `filter=cites:` returned HTTP `429` (residual for Gate 2).
- Zenodo: 46 fuzzy hits (top 10 all unrelated); GitHub: `total_count=0`; `search_web`: 0 disproofs or improvements over `0.536n`/`0.586n` found.
- **Gate 2 residuals:** OpenAlex citer list (`filter=cites:W2294928829`) returned HTTP `429`; check whether the *JACM* 1999 published PDF (`10.1145/320211.320232`) retains the conjecture verbatim; Hexagon not queried directly (sandbox DNS error observed earlier).

## Verification Receipt (`2026-12-28T19:17:39Z`)

- Command: `.venv/bin/python -B -W error -u targets/buhrman-cs9902005-mutual-search-row-conj/verify.py`
- Script: [verify.py](verify.py) (337 lines, SHA-256 `ed81acb3f144285b14ce566ebacbd5506e7a2040b156c9a5780fec3d8cffc22e`)
- Exit code: `0`
- Raw output:
  - `AST_AUDIT_OK nodes=2637` (`imports == {'ast', 'sys'}`, zero floats, zero division/mod/bitwise ops, only `+`, `-`, `*`)
  - `FAMILY_TM_OK tested=1..25 greedy_opt=1..12 violating_count=22` (valid tournaments, exact row lengths, exact cost `2m` under both Def. 4 and Def. 2, Lemma 4 greedy cost `= 2m` for `m=1..12`, linear bound verified, violation for `m=3` and `m=5..25`)
  - `T3_GLOBAL_OPT_OK n=10 c=6 lemma6_upper_c5=44 lt_45=True`
  - `SMALL_ODD_N8_OK n=8 c=5 degs=[2, 2, 4, 4, 4, 4, 4, 4]`
  - `ALL_CHECKS_PASSED`
