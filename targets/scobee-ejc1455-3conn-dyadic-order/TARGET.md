---
status: reported
owner: scout-2
updated: "2026-12-25T16:08:00Z"
source: "Matt Scobee, On a conjecture concerning dyadic oriented matroids, The Electronic Journal of Combinatorics 6 (1999), #R23, pp. 1–6"
doi: "10.37236/1455"
identifiers:
  - doi:10.37236/1455
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r23"
license: "Diamond OA (*E-JC*, author-retained copyright with worldwide irrevocable royalty-free license to publish, distribute, and archive)"
---

# Disproof of Question 1 in Scobee (1999) — 3-Connected Counterexample to Lee's Conjecture

## Problem Statement

From Matt Scobee, *"On a conjecture concerning dyadic oriented matroids"*, *The Electronic Journal of Combinatorics* **6** (1999), **`#R23`**, pp. 1–6 (`doi:10.37236/1455`; [landing page](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r23), [compiled VoR PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r23/pdf)):

- **VoR header dates (p. 1):** Submitted January 7, 1999; Accepted March 30, 1999.
- **External metadata dates:** OJS `citation_date` / `DC.Date.created`: `1999-03-30` (`DC.Date.issued: 1999-01-01` is a volume-year placeholder).
- **Definitions (p. 1 & p. 3):**
  - A rational matrix is *totally dyadic* if all of its nonzero subdeterminants lie in $\{\pm 2^k : k \in \mathbf{Z}\}$.
  - An oriented matroid $M$ is *dyadic* if it has a totally dyadic representation $A$.
  - A dyadic oriented matroid is *dyadic of order $k$* if it has a totally dyadic representation $A$ with full row rank and with the property that for each pair of adjacent bases $A_1$ and $A_2$,
    $$2^{-k} \le \left|\frac{\det(A_1)}{\det(A_2)}\right| \le 2^k.$$
  - **Conjecture (Conjecture 5.2 of Lee (1990), p. 3):** *A dyadic oriented matroid $M$ is dyadic of order $k$ if and only if*
    $$4^{-k} \le \frac{|(X_+ \cap Y_+) \cup (X_- \cap Y_-)|}{|(X_+ \cap Y_-) \cup (X_- \cap Y_+)|} \le 4^k$$
    *for each circuit $X$ and cocircuit $Y$ such that $(X_+ \cap Y_-) \cup (X_- \cap Y_+) \neq \emptyset$.*
- **Target Open Question (Section 4, p. 5, Question 1):**
  > *"The oriented matroid $M_k$ is 2-connected but it is not 3-connected as the partition of $E(M_k)$ into $\{e_1, e_2, e_{2(k+1)+1}\}$ and its complement is a 2-separation of $E(M_k)$. This fact motivates the first question.*
  >
  > ***Question 1** Is Lee's conjecture true if we assume that the dyadic oriented matroid is 3-connected?"*

## Answer

**NO (disproved).**

We exhibit an explicit rank-$4$, $10$-element oriented matroid $M_1^+$ (obtained by extending Scobee's $M_1$ by two elements $f_1, f_2$) that is:
1. **Totally dyadic** (every nonzero subdeterminant of every order $1, 2, 3, 4$ of both $S_1^+$ and its standard form $A_1^+ = (D_1 \mid I_4 \mid w_1 \mid w_2)$ lies in $\{\pm 1, \pm 2, \pm 4\}$);
2. **3-connected** (simple, cosimple, with no $1$-separation or $2$-separation);
3. **Satisfies Lee's sign-ratio condition for $k = 1$** across all $72$ signed circuits (up to negation) and $28$ signed cocircuits (up to negation) (exact maximum ratio $4/1$, matching the analytic bound $\operatorname{rk}(M_1^+) = 4 \implies |X| \le 5$); and
4. **Not dyadic of order $1$** (proved completely self-containedly from the dependent $4$-subsets and reorientation-invariant chirotope sign ratios of $M_1^+$, yielding $a = f = 2$ and $|\det(B_1')\det(B_4') / (\det(B_2')\det(B_3'))| = 8 > 4 = 2^1 \cdot 2^1$, and also confirmed by Scobee's scaling argument via Lee (1990) Proposition 5.3).

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete proof and [verify.py](verify.py) for exact division-free integer verification.

## Scope and Non-Claims

- Disproves **Question 1** of Scobee (1999) for $k = 1$ (and hence refutes Lee's Conjecture 5.2 restricted to $3$-connected dyadic oriented matroids), even up to reorientation of $M_1^+$.
- Does **not** address Questions 2 or 3 of Scobee (1999) (bounding order from circuit/cocircuit sign ratios, or combinatorial algorithms for determining the order of a dyadic oriented matroid).
- Does **not** construct a $3$-connected counterexample family for arbitrary $k \ge 2$ or test $4$-connectivity.
- Does **not** claim minimality in rank or number of elements for a $3$-connected counterexample to Conjecture 5.2.
- Internal proof and exact integer checks in [verify.py](verify.py) are not external peer review or a Lean formalization.
