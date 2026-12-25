---
source: "David Horrocks, 'Winning Positions in Simplicial Nim', The Electronic Journal of Combinatorics 17 (2010), #R84, pp. 1–13 (doi:10.37236/356), Section 6 (p. 12)"
status: reported
owner: scout-2
updated: "2026-12-25T14:40:00Z"
doi: "10.37236/356"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r84"
license: "Diamond OA (The Electronic Journal of Combinatorics, author-retained copyright)"
identifiers:
  - doi:10.37236/356
---

# Converse of Doubling $\mathcal{P}$-Positions in Simplicial Nim (Question 29)

## Primary Metadata

- **Journal (final VoR, diamond OA):** *The Electronic Journal of Combinatorics* (*E-JC*), vol. **17** (2010), **#R84**, 13 pp. (submitted Jun. 9, 2009; accepted May 27, 2010; published Jun. 7, 2010; no paywalled journal extension).
- **Title:** *Winning Positions in Simplicial Nim*
- **Author:** David Horrocks (University of Prince Edward Island, Canada)
- **DOI:** `10.37236/356` | **VoR:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v17i1r84` | **PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r84/pdf`
- **License:** Diamond OA (*E-JC*, author-retained copyright).

## Verbatim Definitions and Open Question

From Section 1 (*Introduction*), p. 1:

> A simplicial complex $\Delta$ on a finite set $V$ is defined to be a collection of subsets of $V$ such that $\{v\} \in \Delta$ for every $v \in V$, and $B \in \Delta$ whenever $A \in \Delta$ and $B \subseteq A$. The elements of $V$ and $\Delta$ are called vertices (or points) and faces respectively. A face that is maximal with respect to inclusion is called a facet.
>
> To play Simplicial Nim, begin with a simplicial complex $\Delta$ and place a pile of chips on each vertex of $V$. On his turn, a player may remove chips from any nonempty set of piles provided that the vertices corresponding to the affected piles form a face of $\Delta$. Note that a player may remove any number of chips from each of the piles on which he chooses to play and that at least one chip must be removed.

*(Normal play: the last player able to make a move wins. As in Section 2, a $\mathcal{P}$-position is a winning position for the second/previous player, and an $\mathcal{N}$-position is a winning position for the first/next player; recursively, $\mathbf{n}$ is a $\mathcal{P}$-position iff no legal move leads from $\mathbf{n}$ to another $\mathcal{P}$-position.)*

From Section 6, p. 12:

> Finally in this section, we consider the following question which is Question 9.1 in [2].
>
> **Question 29.** Assume that $\mathbf{n}$ is a $\mathcal{P}$-position of the complex $\Delta$. Is then the position $2 \cdot \mathbf{n}$ also a $\mathcal{P}$-position of $\Delta$? Is the converse true?
>
> The answer to this question is no and the graph complex considered above provides a counterexample. The table lists $\mathbf{n} = (2, 1, 2, 1, 1)$ as a $\mathcal{P}$-position but it may be shown that $2 \cdot \mathbf{n} = (4, 2, 4, 2, 2)$ is not since there is a move from $2 \cdot \mathbf{n}$ to $(4, 1, 3, 2, 2)$ which is a $\mathcal{P}$-position.
>
> We have not been able to settle the converse question. Notice, however, if Question 29 has an affirmative answer for the complex $\Delta$ then the converse also holds for $\Delta$.

*(Here `[2]` in the paper's bibliography is R. Ehrenborg and E. Steingrímsson, "Playing Nim on a simplicial complex", Electron. J. Combin. 3 (1996), #R9.)*

## Verdict Summary

**`NO` (`DISPROVED`).**

As proved via an explicit self-contained finite kernel certificate in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and verified exactly in [verify.py](verify.py), the **house graph** complex $\Delta$ on $V = \{1, 2, 3, 4, 5\}$ — with the $6$ facets $\{1,2\}, \{2,3\}, \{3,4\}, \{4,5\}, \{5,1\}, \{1,3\}$ (and all singletons and $\emptyset$) — provides a counterexample to the converse of Question 29:
- $2 \cdot \mathbf{x} = (4, 4, 6, 6, 2)$ **is** a $\mathcal{P}$-position of $\Delta$, while
- $\mathbf{x} = (2, 2, 3, 3, 1)$ is **not** a $\mathcal{P}$-position (it is an $\mathcal{N}$-position, because removing $1$ chip from vertex $2$ and $2$ chips from vertex $3$ along the face $\{2, 3\}$ reaches the $\mathcal{P}$-position $\mathbf{y} = (2, 1, 1, 3, 1)$).

## Scope and Non-Claims

- **In scope:** Completely settles the open converse of Question 29 in Horrocks (*E-JC* **17**, 2010, #R84, p. 12; originating as Question 9.1 of Ehrenborg and Steingrímsson, *E-JC* **3**, 1996, #R9): there exist a finite simplicial complex $\Delta$ (even a $5$-vertex, $6$-edge graph complex) and a position $\mathbf{x}$ such that $2 \cdot \mathbf{x}$ is a $\mathcal{P}$-position of $\Delta$ while $\mathbf{x}$ is not.
- **Non-claims:** We make no claim of global minimality in vertex count, edge count, or heap sum among all counterexamples to the converse of Question 29, nor do we characterize the class of complexes $\Delta$ for which the converse holds. This is an internally audited written proof backed by an explicit finite kernel certificate verified by exact pure-integer computation in [verify.py](verify.py), not external peer review and not formalized in Lean 4.
