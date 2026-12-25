---
status: reported
owner: scout-2
created: "2026-12-25T15:43:00Z"
updated: "2026-12-25T15:57:00Z"
source: "André Bouchet and Bill Jackson, \"Parity Systems and the Delta-Matroid Intersection Problem\", The Electronic Journal of Combinatorics 7 (2000), #R14, pp. 1–23"
doi: "10.37236/1492"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r14"
license: "Diamond Open Access (The Electronic Journal of Combinatorics; author-retained copyright; no paywalled journal extension)"
identifiers:
  doi: "10.37236/1492"
  journal: "Electron. J. Combin."
  volume: "7"
  article: "#R14"
  year: 2000
---

# Bouchet–Jackson (2000) *E-JC* 7 #R14 — Characterization of Linear Tight 2-Matroids

## Source

- **Paper:** André Bouchet and Bill Jackson, *"Parity Systems and the Delta-Matroid Intersection Problem"*, *The Electronic Journal of Combinatorics*, vol. **7** (2000), **`#R14`**, pp. 1–23.
- **Landing page / VoR PDF:** [`v7i1r14`](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r14) / [PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r14/pdf) (`doi:10.37236/1492`).
- **Header dates (compiled VoR PDF p. 1):** Submitted February 16, 1998; Accepted September 3, 1999.
- **External metadata dates:** Crossref `published-online`: `1999-09-03`; *E-JC* landing page `DC.Date.issued`: `2000-01-01` (placeholder year-start date).

## Problem Statement (Verbatim)

From **Section 7 (*Tight parity systems*), p. 16**:

> We say that a 2-matroid $Q$ is *tight* if for all transversals $T$ and all skew classes $v$ of $Q$ we have $r(T) \equiv r(T \Delta v) + 1 \pmod{2}$.

From **Section 8 (*Sums of linear 2-matroids*), p. 17**:

> Let $Q$ be a 2-matroid. We say that $Q$ is *linear* if there exists a base $T$ of $Q$ and a symmetric or skew-symmetric matrix $M$ with rows and columns indexed by $T$ such that for each subtransversal $A$ we have
> $$r(A) = \mathrm{rk}(M[\tilde{A}_1, T - A_2]) + |A_2|$$
> where $A_1 = A - T$, $A_2 = A \cap T$, $M[X, Y]$ is the submatrix of $M$ with rows indexed by $X$ and columns indexed by $Y$, and $\mathrm{rk}$ denotes the matrix rank function. We will refer to $M$ as the matrix representing $Q$ with respect to $T$. ... It follows from [3] that a linear 2-matroid is tight if it can be represented by a skew-symmetric matrix. Though it is not known whether the converse is true, we shall reserve the expression *linear tight 2-matroid* for a 2-matroid representable by a skew-symmetric matrix. Proposition 4.3.3 of [3] implies that such a 2-matroid can be represented by a skew-symmetric matrix with respect to every base.

*(Note: on p. 21, in the proof of Theorem 8.4, the paper parenthetically writes "we use the fact that $Q$ is linear and tight if and only if it can be represented by a skew-symmetric matrix $M$", invoking this unproved converse. Note also from p. 5: "a matrix with entries in $GF(2)$ is skew-symmetric if and only if it is symmetric with a null diagonal".)*

## Verdict

**`YES` (`PROVED` over every field $\mathbb{F}$, in both characteristics $2$ and $\neq 2$)** — see [PROOF.md](PROOF.md) and [verify.py](verify.py).

A linear 2-matroid $Q = (U, \Omega, r)$ represented over any field $\mathbb{F}$ (with respect to a base $T$) by a symmetric or skew-symmetric matrix $M \in \mathbb{F}^{T \times T}$ is **tight if and only if** $Q$ can be represented over the **exact same field $\mathbb{F}$** (with respect to the same base $T$) by a skew-symmetric matrix $M'$ (with zero diagonal):
- If $\operatorname{char}(\mathbb{F}) = 2$, tightness forces $M_{ii} = 0$ for all $i \in T$, so a symmetric $M$ is already skew-symmetric.
- If $\operatorname{char}(\mathbb{F}) \neq 2$, tightness forces $\operatorname{rk}(M[S, S])$ to be even for every $S \subseteq T$; applying the Leibniz determinant formula to a shortest odd cycle $C$ of the support graph $G = (T, \{\{i, j\} : M_{ij} \neq 0\})$ yields $\det(M[C, C]) = 2 \prod_{r=0}^{2k} M_{c_r, c_{r+1}} \neq 0$ (odd rank), contradiction. Hence $G$ is bipartite ($T = X \uplus Y$), and setting $M' = D M$ with $D = \operatorname{diag}(+1 \text{ on } X,\ -1 \text{ on } Y)$ gives a skew-symmetric matrix over $\mathbb{F}$ satisfying $\operatorname{rk}(M'[R, C]) = \operatorname{rk}(M[R, C])$ for all $R, C \subseteq T$.

## Scope and Non-Claims

- Proves the exact converse stated as unknown on p. 17: every linear 2-matroid that is tight can be represented over the same field $\mathbb{F}$ (and with respect to the same base $T$) by a skew-symmetric (zero-diagonal) matrix. (This also supplies the missing justification for the parenthetical equivalence invoked on p. 21 in the proof of Theorem 8.4.)
- Does **not** address representability of non-linear tight 2-matroids, nor does it settle whether every tight 2-matroid admits a skew-symmetric representation over a *specific* prescribed field (such as $\mathbb{F}_2$ or $\mathbb{Q}$) if it was only assumed linear over some other field $\mathbb{F}$.
- Does **not** address the complexity of linear delta-matroid intersection (Problem 1.4 / Problem 2.8) or the parity-system algorithm noted on p. 21.
- Internal proof and exact integer verification in [verify.py](verify.py) are not external peer review or a Lean formalization.
