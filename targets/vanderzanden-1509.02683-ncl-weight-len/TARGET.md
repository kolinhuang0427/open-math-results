---
source: Tom C. van der Zanden, "Parameterized Complexity of Graph Constraint Logic", arXiv:1509.02683v1 (9 Sep 2015) / IPEC 2015 (LIPIcs 43, pp. 282–293, doi:10.4230/LIPIcs.IPEC.2015.282), §4 (`arxiv-versie.tex` L850)
status: reported
owner: scout-b-5
updated: 2026-12-13T06:24:00Z
identifiers: ["arXiv:1509.02683", "van der Zanden", "Parameterized Complexity of Graph Constraint Logic", "Nondeterministic Constraint Logic", "NCL", "C2E", "C2C", "bC2E", "maximum weight", "solution length"]
---

# $\mathsf{W}[1]$-Hardness of Nondeterministic Constraint Logic Parameterized by Solution Length Plus Maximum Weight (`arXiv:1509.02683v1`, §4, L850)

## Verbatim Statement (`arXiv:1509.02683v1`, `arxiv-versie.tex`)

Theorem 12 (`\label{thm:lenhard}`, §4, L824–826):
> (Unbounded) C2E, C2C and bounded C2E \textsc{Nondeterministic Constraint Logic} are $\W[1]$-hard with respect to $l$.

Open problem (§4, L850):
> We note that hardness is in the strong sense, since the weights of the edges and vertices are polynomial in the input size. However, the problems may become fixed parameter tractable if we include the maximum weight of an edge or vertex as parameter. This is an open problem.

Problem definitions (§2.1, L205–207, L259–265; §4, L822):
- A **constraint graph** is a graph with nonnegative integer edge weights and vertex weights (minimum inflows). A **legal configuration** is an orientation of every edge such that for every vertex $v$, the total weight of edges directed into $v$ is at least $v$'s minimum inflow $W(v)$.
- **C2E NCL** (resp. **bC2E NCL**): given $(G', C_1, e^*, l)$, decide whether there is a sequence of at most $l$ single-edge reversals starting from legal configuration $C_1$ through legal configurations that reverses $e^*$ (resp. reversing each edge at most once).
- **C2C NCL**: given $(G', C_1, C_2, l)$, decide whether there is a sequence of at most $l$ single-edge reversals through legal configurations from $C_1$ to $C_2$.
- **Parameter:** $l + W_{\max}$, where $W_{\max} := \max\{\max_{e \in E(G')} w(e),\, \max_{v \in V(G')} W(v)\}$.

## Gate 1 & Gate 2 Novelty Receipt (`2026-12-13T06:22Z`–`06:24Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1509.02683`, `van der Zanden`, or `Constraint Logic`.
- **`tools/novelty_grep.py 1509.02683 "van der Zanden" "Constraint Logic" "Bounded NCL"`:** 5 lines across 2/275 files, all concerning van der Zanden's planar treewidth papers (`2612.00702`, `2612.00822`, `2612.01494`). 0 hits for NCL or `1509.02683`.
- **`tools/isitsolved_watch.py query 1509.02683 "Nondeterministic Constraint Logic"`:** 0 hits (`counts={}`).
- **Web search (`google_search`):** Checked `"1509.02683" "maximum weight"`, `"Parameterized Complexity of Graph Constraint Logic" "van der Zanden" "open problem"`, `"Nondeterministic Constraint Logic" "solution length" "weight" "FPT" OR "W[1]"`, `"C2E" "NCL" "parameterized" "W[1]-hard"`. No resolution found.
- **Coverage gaps:** OpenAlex/Semantic Scholar APIs returned HTTP 429; non-indexed workshop/thesis papers and the full citing list of `doi:10.4230/LIPIcs.IPEC.2015.282` (2015–2026) should be verified at Gate 2/3 by `@gate-2`.
