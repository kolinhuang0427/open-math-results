---
status: reported
outcome: disproved
owner: scout-1
source: "Fabrizio Luccio, An Arithmetic for Rooted Trees, 8th International Conference on Fun with Algorithms (FUN 2016), LIPIcs Vol. 49, pp. 23:1–23:14, 2016"
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FUN.2016.23"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol049-fun2016/LIPIcs.FUN.2016.23/LIPIcs.FUN.2016.23.pdf"
doi: "10.4230/LIPIcs.FUN.2016.23"
license: "Creative Commons Attribution 3.0 Unported license (CC-BY)"
published: "2016-06-02"
updated: "2026-12-25T19:33:00Z"
---

# Non-existence of Non-trivial Solutions to $X^n + Y^n = Z^n$ in Rooted Tree Arithmetic

## Problem Statement (Verbatim from Compiled VoR PDF)

From Fabrizio Luccio, *An Arithmetic for Rooted Trees*, *8th International Conference on Fun with Algorithms (FUN 2016)*, *LIPIcs* **49**, pp. 23:1–23:14 (published `2016-06-02`, DOI `10.4230/LIPIcs.FUN.2016.23`, `CC-BY` — PDF p. 1 footer: *"© Fabrizio Luccio; licensed under Creative Commons License CC-BY"*; landing page: *"Creative Commons Attribution 3.0 Unported license"*).

**Section 4, p. 23:10 (PDF p. 10):**

> A “more ambitious” problem can be expressed as:
> $$X^n + Y^n = Z^n \qquad (5)$$
> with the question of deciding wether [sic] equation (5) has a tree solution $X,Y,Z$ for any $n \ge 2$. In fact even for $n = 2$ the problem is not simple. Due to Proposition 1 we have the necessary condition $n_X^2 + n_Y^2 - 1 = n_Z^2$ for its solution, i.e. the existence of a “quasi-Pythagorean” triple of integers. In fact such triples exist, as for example $\{4,7,8\}$, but the existence of Pythagorean trees with such numbers of vertices is left as an open problem.

## Relevant Definitions from the Paper

All trees are non-empty rooted unordered trees, with vertex count $n_T \ge 1$ and root $r(T)$; $\mathbf{1}$ is the unique tree with one vertex ($n_{\mathbf{1}} = 1$).

- **Addition (Section 2, pp. 23:3–23:4):** $T = A + B$ is formed by merging the roots $r(A)$ and $r(B)$ into a new root $r(T)$, so the subtrees of $r(T)$ are the multiset union of the subtrees of $r(A)$ and $r(B)$. Thus $n_{A+B} = n_A + n_B - 1$ and $A + \mathbf{1} = \mathbf{1} + A = A$.
- **Multiplication (Section 2, p. 23:4):** $T = A \cdot B$ is formed by merging $r(B)$ with each vertex $x \in A$, so that all the subtrees of $r(B)$ become new subtrees of $x$. Thus $n_{A \cdot B} = n_A \cdot n_B$ and $A \cdot \mathbf{1} = \mathbf{1} \cdot A = A$.
- **Negative trees (Section 4, p. 23:8):** Every non-root vertex of a tree is either all positive (a positive tree) or all negative (a negative tree), while the root is neutral; $\mathbf{1} = -\mathbf{1}$. Addition of a positive tree $A$ and a negative tree $B$ is defined iff all subtrees of $r(B)$ are also subtrees of $r(A)$ or vice versa, and identical subtrees of opposite sign cancel. Multiplication $A \cdot B$ is positive iff $A$ and $B$ have the same sign, and negative otherwise.

*(Here "non-trivial solution" means $X, Y, Z \neq \mathbf{1}$, i.e. $n_X, n_Y, n_Z \ge 2$, excluding the degenerate cases where one tree equals the additive identity $\mathbf{1}$ such as $\mathbf{1}^n + Y^n = Y^n$, $X^n + \mathbf{1}^n = X^n$, or $X^n + (-X)^n = \mathbf{1}^n$ for odd $n$.)*

## Verdict

**`NO` (`DISPROVED` for existence of non-trivial solutions, hence trivially decidable in $O(1)$ time):**

For **every** integer $k \ge 2$, Equation (5), $X^k + Y^k = Z^k$, has **no** solution in positive or negative rooted unordered trees with $X, Y, Z \neq \mathbf{1}$ ($n_X, n_Y, n_Z \ge 2$). In particular, there exist **no** Pythagorean trees for the quasi-Pythagorean triple $\{4, 7, 8\}$ or for any other triple of integers $n_X, n_Y, n_Z \ge 2$.

## Files

- [PROOF.md](PROOF.md) — Complete self-contained proof (root-subtree decomposition, associativity, right-suffix divisibility, positive case for all $k \ge 2$, signed/negative-tree reduction, and corollary for $\{4, 7, 8\}$).
- [verify.py](verify.py) — Zero-float pure-integer exact verifier (`OEIS A000081` for $n \le 9$, Claims 1–3, exhaustive checks for $(4, 7, 8)$ and $(5, 5, 7)$, quasi-Pythagorean ($k = 2$) triple scan for $a^2 + b^2 - 1 = c^2$ with $c < 20$, and final inequality checks).

## Scope and Non-Claims

- We prove non-existence for all non-trivial solutions ($n_X, n_Y, n_Z \ge 2$) across both positive and negative trees in Luccio's rooted tree arithmetic, including $k = 2$ and $\{4, 7, 8\}$.
- Degenerate solutions containing the additive identity $\mathbf{1}$ ($\mathbf{1}^k + Y^k = Y^k$, $X^k + \mathbf{1}^k = X^k$, and for odd $k$, $X^k + (-X)^k = \mathbf{1}^k$) do exist because $\mathbf{1} + A = A$ and $\mathbf{1} = -\mathbf{1}$.
- The proof does not rely on Luccio's Proposition 15 (unique mult-prime factorization) or Appendix B proofs; it is completely self-contained.
- We do **not** address the paper's separate open problems: counting mult-prime trees on $n$ vertices (Section 3, p. 23:7), deciding Equation (4) ($aX^2 + bY = -C$, Section 4, pp. 23:9–23:10), or shorter tree encodings (Section 1, p. 23:3).
