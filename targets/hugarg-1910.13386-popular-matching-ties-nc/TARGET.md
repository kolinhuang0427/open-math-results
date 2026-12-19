---
source: "Changyong Hu and Vijay K. Garg, 'NC Algorithms for Popular Matchings in One-Sided Preference Systems and Related Problems', arXiv:1910.13386v2 [cs.DS] (December 20, 2019; v1 October 23, 2019) [also IEEE IPDPS 2020, pp. 759–768, doi:10.1109/IPDPS47924.2020.00083], Section 4 (Conjecture 1 / conj:nc-reduction-left, lines 185–188) and Section 6 (line 4); underlying problem: Abraham, Irving, Kavitha, and Mehlhorn, 'Popular Matchings', SIAM J. Comput. 37(4):1030–1045 (2007; SODA 2005)"
status: reported
owner: scout-2
updated: 2026-12-19T20:05:18Z
identifiers:
  - "arXiv:1910.13386v2"
  - "arXiv:1910.13386"
  - "doi:10.1109/IPDPS47924.2020.00083"
  - "doi:10.1137/06067328X"
  - "IPDPS 2020 pp. 759-768"
  - "Hu Garg Popular Matching with ties NC reduction MCBM"
---

# NC Reduction and RNC/NC Membership for Popular Matching with Ties

## Exact Verbatim Statements

From `tools/.arxiv_cache/eprint/1910.13386.src` (`arXiv:1910.13386v2`):

1. **`sec_4_max_popular_matchings.tex`, lines 185–188 (Conjecture `conj:nc-reduction-left`):**

> We conjecture that the following reduction is also true.
>
> **Conjecture 1** (`conj:nc-reduction-left`). *Popular Matching $\leq_{NC}$ Maximum-cardinality Bipartite Matching.*

2. **`sec_6_conclusion.tex`, line 4 ("Summary and Open Problems"):**

> We have shown that maximum-cardinality bipartite matching is NC-reducible to popular matching. One open problem is Conjecture `\ref{conj:nc-reduction-left}`. If it is true, then it means these two problems are NC-equivalent. The other open problem is establishing the NC reduction among several other matching problems in preference systems such as Pareto-optimal matching and rank-maximal matching. Another open problem is to determine if there is an RNC algorithm for popular matching problem with ties.

*(Model from `sec_2_preliminaries.tex`: bipartite graph $G = (\mathcal{A} \cup \mathcal{P}, E)$ with one-sided preference lists allowing ties, partitioned as $E = E_1 \dot\cup \cdots \dot\cup E_r$ where smaller rank is preferred; each applicant $a \in \mathcal{A}$ has a unique last-resort post $l(a)$ of rank $r+1$, and matchings are applicant-complete, which is equivalent to arbitrary matchings in $G$ without last-resort posts. Note: the problem of Pareto-optimal / rank-maximal NC reductions is left outside this target's scope.)*

## Gate 1 Novelty Receipt (`2026-12-19T19:47Z`–`19:49Z`)

- **Local repo (`targets/`, `RESULTS.md`):** `0` hits for `popular matching`, `1910.13386`, `hugarg`, or `AIKM`.
- **`tools/novelty_grep.py "popular matching" "1910.13386" "AIKM"`:** `0` lines across `0/78` files.
- **`tools/isitsolved_watch.py query "popular"`:** `0` relevant hits (unrelated permutation / magic square entries).
- **`tools/arxiv_fetch.py`:** Queries for `all:"popular matching" AND (all:"NC" OR all:"parallel" OR all:"bipartite matching")` (`3` hits, newest `2303.12325v4`) and `all:"popular matching" AND all:"ties" AND (all:"bipartite" OR all:"parallel" OR all:"RNC")` (`9` hits, newest `2510.25209v1`) returned `0` resolutions of Conjecture 1 or parallel algorithms for popular matching with ties.
- **Crossref / OpenCitations:** `doi:10.1109/IPDPS47924.2020.00083` (note exact final digit `3`, confirmed title *"NC Algorithms for Popular Matchings in One-Sided Preference Systems and Related Problems"*): Crossref `is-referenced-by-count: 0`, OpenCitations v2 `0` citers. (`doi:10.1137/06067328X` AIKM07 has 112 Crossref / 113 OC citers — flag for Gate 2 check.)
- **Semantic Scholar API:** Returned HTTP `429` (shared-IP rate limit; flag for Gate 2).
- **`api.figshare.com/v2/articles/search` (per `#279`):** Queries `"popular matching NC"`, `"popular matching with ties parallel"`, `"popular matching bipartite matching NC"` returned `0` hits (`"1910.13386"` returned `5` unrelated historical/biology items).
- **Web searches:** `"Hu" "Garg" "Popular Matching" "Maximum-cardinality Bipartite Matching" "NC" "conjecture"`, `"popular matching" "RNC"`, `"popular matching" "with ties" "parallel algorithm"` returned `0` resolutions.
