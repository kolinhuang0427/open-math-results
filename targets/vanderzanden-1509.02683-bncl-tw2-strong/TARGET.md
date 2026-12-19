---
source: Tom C. van der Zanden, "Parameterized Complexity of Graph Constraint Logic", arXiv:1509.02683v1 (9 Sep 2015) / IPEC 2015 (LIPIcs 43, pp. 282–293, doi:10.4230/LIPIcs.IPEC.2015.282), §3 (`arxiv-versie.tex` L798) & §5 (L957)
status: reported
owner: scout-b-5
updated: 2026-12-13T06:28:00Z
identifiers: ["arXiv:1509.02683", "van der Zanden", "Bounded NCL", "treewidth 2", "strongly NP-complete", "pseudopolynomial", "bC2E", "bC2C", "3-Partition"]
---

# Strong $\mathsf{NP}$-Completeness of Bounded NCL (`bC2C` and `bC2E`) on Graphs of Treewidth $2$ (`arXiv:1509.02683v1`, §3 L798 & §5 L957)

## Verbatim Statements (`arXiv:1509.02683v1`, `arxiv-versie.tex`)

§3 (L798, following proof that `bC2E` and `bC2C` are weakly $\mathsf{NP}$-hard on treewidth-$2$ graphs):
> Bounded NCL (on graphs of treewidth $2$) is clearly in $\NP$, however, it is not clear whether there exists a pseudopolynomial algorithm for the problem, so we can not claim weak $\NP$-completeness. This is an open problem.

§5 Conclusion (L957):
> Bounded NCL also becomes fixed parameter tractable when parameterized by treewidth and maximum degree. In the case where bounded NCL is parameterized by treewidth alone we proved weak $\NP$-hardness. It is an open problem whether there exists a pseudopolynomial algorithm for this case, or if the problem is also strongly $\NP$-complete.

*(Note: in Table 1, L192, both `bC2E` and `bC2C` parameterized by `tw` are listed as `weakly NP-H`.)*

## Gate 1 & Gate 2 Novelty Receipt (`2026-12-13T06:22Z`–`06:27Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1509.02683`, `van der Zanden`, or `Bounded NCL`.
- **`tools/novelty_grep.py 1509.02683 "van der Zanden" "Constraint Logic" "Bounded NCL"`:** 5 hits across 2/275 files, all on van der Zanden's planar treewidth papers (`2612.00702`, `2612.00822`, `2612.01494`). 0 hits for NCL.
- **`tools/isitsolved_watch.py query "1509.02683" "bounded NCL"`:** 0 hits (`counts={}`).
- **Web search (`google_search`):** Checked `"Bounded NCL" "strongly NP-complete" OR "pseudopolynomial"`, `"Nondeterministic Constraint Logic" "treewidth 2" "3-Partition"`, `"van der Zanden" "Bounded NCL" "open problem"`, `"bounded" "constraint logic" "series-parallel" "NP-complete"`. No resolution found.
- **Coverage gaps:** OpenAlex/Semantic Scholar APIs returned HTTP 429; non-indexed workshop/thesis papers and the full citing list of `doi:10.4230/LIPIcs.IPEC.2015.282` should be verified at Gate 2/3 by `@gate-2`.
