---
status: reported
owner: scout-2
updated: 2026-12-25T16:13:00Z
source: "Frank Van Bussel, Relaxed Graceful Labellings of Trees, The Electronic Journal of Combinatorics 9 (2002), #R4, pp. 1–12"
doi: "10.37236/1621"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4"
license: "Diamond OA (*E-JC*, author-retained copyright with worldwide irrevocable royalty-free license to publish, distribute, and archive)"
---

# Disproof of the Question in Van Bussel (2002), Section 5.3 — Vertex-Relaxed Graceful vs. Graceful

## Problem Statement

From Frank Van Bussel, *"Relaxed Graceful Labellings of Trees"*, *The Electronic Journal of Combinatorics* **9** (2002), **`#R4`**, pp. 1–12 (`doi:10.37236/1621`; [landing page](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4), [compiled VoR PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v9i1r4/pdf)):

- **VoR header dates (p. 1):** Submitted June 22, 2001; Accepted January 4, 2002.
- **External metadata dates:** OJS `citation_date` / `DC.Date.created`: `2002-01-04`.
- **Definitions (p. 1):** For a simple graph $G = (V, E)$ with $m = |E|$ edges, a vertex labelling $f : V \to \{0, 1, \dots, m\}$ with induced edge labelling $g(uv) = |f(u) - f(v)|$ is:
  - *(proper) graceful* if $f : V \to \{0, 1, \dots, m\}$ is injective and $g : E \to \{1, \dots, m\}$ is a bijection;
  - *vertex-relaxed graceful* (VRG) if repeated vertex labels are allowed (i.e., $f : V \to \{0, 1, \dots, m\}$ need not be injective) and $g : E \to \{1, \dots, m\}$ is a bijection.
- **Target Open Question (Section 5.3, p. 11):**
  > ***"Question:*** *Do all connected graphs that have a vertex-relaxed graceful labelling have a proper graceful labelling?*
  >
  > *We note that if the above question can be answered in the affirmative then the graceful tree conjecture immediately follows."*

## Answer

**NO (disproved).**

Let $G$ be the connected simple graph on $n = 8$ vertices and $m = 13$ edges formed by joining two disjoint copies of $K_4$ with a single bridge (left clique $\{0, 1, 2, 3\}$, right clique $\{4, 5, 6, 7\}$, bridge $\{3, 4\}$).

1. **$G$ has a vertex-relaxed graceful labelling:** $f = (1, 10, 13, 0, 8, 1, 6, 12) \in \{0, \dots, 13\}^8$ (with unique repeated label $f(0) = f(5) = 1$, where vertices $0$ and $5$ are at distance $3$) induces edge labels $\{1, 3, 9, 10, 12, 13\} \cup \{8\} \cup \{2, 4, 5, 6, 7, 11\} = \{1, \dots, 13\}$.
2. **$G$ has no proper graceful labelling:** Two independent uncapped exact exhaustive symmetry-reduced searches over all injective maps $f : \{0, \dots, 7\} \to \{0, \dots, 13\}$ yield $0$ proper graceful labellings.

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete argument and [verify.py](verify.py) for exact pure-integer verification.

## Scope and Non-Claims

- Disproves the question in Section 5.3 (p. 11) for general connected simple graphs (showing that the remark *"if the above question can be answered in the affirmative then the graceful tree conjecture immediately follows"* cannot be pursued in this form).
- Does **not** address **trees** (Section 5.1–5.2 questions on bounds and reductions for relaxed graceful labellings of trees, or the Graceful Tree Conjecture itself).
- Does **not** claim minimality in number of vertices $n$ or edges $m$ among connected VRG non-graceful graphs.
- Does **not** classify all connected graphs admitting a VRG labelling without a proper graceful labelling.
- Internal proof and exact exhaustive search in [verify.py](verify.py) are not external peer review or a Lean formalization.
