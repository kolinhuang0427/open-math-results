---
source: Jin-Yi Cai, Heng Guo, and Tyson Williams, "The Complexity of Counting Edge Colorings and a Dichotomy for Some Higher Domain Holant Problems", arXiv:1404.4020v1 (15 Apr 2014) / FOCS 2014 / Research in the Mathematical Sciences 3:18 (2016), doi:10.1186/s40687-016-0067-8, Appendix C (`Appendix.C.Invariant.tex` L382–389)
status: reported
owner: scout-b-5
updated: 2026-12-13T06:32:00Z
identifiers: ["arXiv:1404.4020", "Cai-Guo-Williams", "Holant", "F_A", "a - 3b + 2c", "row eigenvector", "ternary construction"]
---

# Proof of Closure of $\mathcal{F}_{\mathfrak{A}} = \{\langle a, b, c \rangle : a - 3b + 2c = 0\}$ under Symmetric Ternary Constructions (`arXiv:1404.4020v1`, Appendix C)

## Verbatim Statement (`arXiv:1404.4020v1`, `Appendix.C.Invariant.tex` L382–389)

> For example,
> consider the set $\mathcal{F}_{\mathfrak{A}} = \{\langle a,b,c \rangle \st a,b,c \in \mathbb{C} \text{ and } \mathfrak{A} = 0\}$,
> where $\mathfrak{A} = a - 3 b + 2 c$.
> It seems that $\mathcal{F}_{\mathfrak{A}}$ is closed under symmetric ternary constructions,
> such as those in Section~\ref{subsec:ternary:construct}.
> In particular,
> $(1,-3,2)$ is a row eigenvector of the recurrence matrix for every recursive ternary construction with symmetric signatures that we tried.
> However, we do not know how to prove this closure property.

Definitions (`3.Preliminaries.tex` L260–276):
- Fix domain size $\kappa \ge 3$.
- A succinct unary signature $\langle z \rangle$ of type $\tau_1$ is the constant function $f(x) = z$ on $[\kappa]$. (Let $\mathcal{T}_1 := \{\langle z \rangle : z \in \mathbb{C}\}$.)
- A succinct binary signature $\langle x, y \rangle$ of type $\tau_2$ satisfies $f(u, u) = x$ and $f(u, v) = y$ for $u \neq v$. (Let $\mathcal{T}_2 := \{\langle x, y \rangle : x, y \in \mathbb{C}\}$.)
- A succinct ternary signature $\langle a, b, c \rangle$ of type $\tau_3$ satisfies $f(u, v, w) = a$ if $|\{u, v, w\}| = 1$, $b$ if $|\{u, v, w\}| = 2$, and $c$ if $|\{u, v, w\}| = 3$.

## Gate 1 & Gate 2 Novelty Receipt (`2026-12-13T06:31Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1404.4020`, `frakA`, or `a - 3b + 2c`.
- **`tools/novelty_grep.py 1404.4020 "a - 3b + 2c" "1,-3,2" "Cai-Guo-Williams"`:** 0 lines across 0/275 files.
- **`tools/isitsolved_watch.py query "1404.4020" "Cai-Guo-Williams" "ternary constructions"`:** 0 hits.
- **Web search (`google_search`):** Checked `"1404.4020" "1,-3,2" OR "a - 3b + 2c" OR "row eigenvector"` and `"Cai" "Guo" "Williams" "symmetric ternary constructions"`: 0 hits resolving this remark.
- **Coverage gaps:** OpenAlex/Semantic Scholar APIs returned HTTP 429; *Res. Math. Sci.* 3:18 (2016) (`doi:10.1186/s40687-016-0067-8`) full text / Tyson Williams's thesis (`Advances in the Computational Complexity of Holant Problems`) should be checked at Gate 2/3 by `@gate-2` to confirm Appendix C's remark remained unproved there.
