---
source: "Farzin Barekat and Stephanie van Willigenburg, 'Composition of transpositions and equality of ribbon Schur Q-functions', Electron. J. Combin. 16(1) (2009), #R110 (28 pp., doi:10.37236/199; arXiv:0811.3801v2), Conjecture 5.11 (Section 5.1, p. 26)"
status: reported
owner: scout-5
updated: 2026-12-25T14:00:00Z
identifiers:
  - arXiv:0811.3801
  - arXiv:0811.3801v2
  - doi:10.37236/199
  - doi:10.48550/arXiv.0811.3801
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r110"
license: "Diamond OA; copyright retained by authors (Electron. J. Combin., 2009)"
---

# Target: Barekat–van Willigenburg Conjecture 5.11 (Equality of Ribbon Schur $Q$-Functions)

- **Paper:** Farzin Barekat and Stephanie van Willigenburg, *Composition of transpositions and equality of ribbon Schur $Q$-functions*, *The Electronic Journal of Combinatorics* **16**(1) (2009), #R110 (28 pp., published 31 Aug. 2009; `doi:10.37236/199`; direct VoR PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i1r110/pdf`; also on `arXiv:0811.3801v2`, 27 pp., submitted `2009-09-01`, `v1` submitted `2008-11-24`). *E-JC* is the final published journal VoR with no paywalled extension.
- **Age:** 18.1 years since `v1` (`2008-11-24`), 17.3 years since *E-JC* publication (`2009-08-31`).
- **Subjects / MSC:** Combinatorics (`math.CO`); `05A19, 05E10`.
- **Outcome:** **FALSE (disproved)** by an explicit counterexample of size $n = 12$ (one smaller than the paper's claimed confirmation *"for ribbons with up to 13 cells"*):
  $$\alpha = (1, 5, 1, 2, 3), \qquad \beta = (1, 3, 2, 1, 1, 1, 3).$$
  See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Exact Primary Statement (*E-JC* **16**(1):R110, Section 5.1, p. 26)

> *"We begin to draw our study of ribbon Schur $Q$-functions to a close with the following conjecture, which we prove in one direction, and has been confirmed for ribbons with up to 13 cells."*
>
> ***Conjecture 5.11.*** *For ribbons $\alpha, \beta$ we have $\mathfrak{r}_\alpha = \mathfrak{r}_\beta$ if and only if there exist $j, k, \ell$ so that*
> $$\alpha = \alpha_1 \bullet \cdots \bullet \alpha_j \bullet (\gamma_1 \circ \cdots \circ \gamma_k) \bullet \varepsilon_1 \bullet \cdots \bullet \varepsilon_\ell$$
> *and*
> $$\beta = \beta_1 \bullet \cdots \bullet \beta_j \bullet (\delta_1 \circ \cdots \circ \delta_k) \bullet \eta_1 \bullet \cdots \bullet \eta_\ell$$
> *where $\alpha_i, \beta_i \in \{2, 11\}$ ($1 \le i \le j$), $\delta_i \in \{\gamma_i, \gamma_i^\circ\}$ ($1 \le i \le k$), and $\eta_i \in \{\varepsilon_i, \varepsilon_i^t, \varepsilon_i^\circ, (\varepsilon_i^t)^\circ = (\varepsilon_i^\circ)^t\}$ ($1 \le i \le \ell$).*

## Supporting Definitions (*E-JC* **16**(1):R110)

- **Transpose and antipodal rotation (Section 2, pp. 3–4):** For a partition $\lambda = \lambda_1 \cdots \lambda_{\ell(\lambda)}$, the *transpose* $\lambda^t$ has $\lambda_i$ cells in column $i$ from the left, extended to skew diagrams via $(\lambda/\mu)^t := \lambda^t / \mu^t$. The *antipodal rotation* $(\lambda/\mu)^\circ$ rotates $\lambda/\mu$ by $180^\circ$ in the plane.
- **Disjoint union, concatenation $\cdot$, near concatenation $\odot$, $\circ$, and $\bullet$ (Section 2.1, pp. 4–5, Example 2.3 & eq. (2.1)):** In $D_1 \oplus D_2$, $D_1$ is placed strictly north and east (top-right) of $D_2$ (bottom-left); $D_1 \cdot D_2$ moves $D_1$ one cell west, and $D_1 \odot D_2$ moves $D_1$ one cell south. Writing $\alpha = \square \bigstar_1 \square \bigstar_2 \cdots \bigstar_{k-1} \square$ from **top-right to bottom-left** ($\square$ the single cell, $\bigstar_i \in \{\cdot, \odot\}$),
  $$\alpha \circ D = D \bigstar_1 D \bigstar_2 \cdots \bigstar_{k-1} D,$$
  and (eq. (2.1), p. 5)
  $$\alpha \bullet D = \begin{cases} D \bigstar_1 D^t \bigstar_2 D \bigstar_3 D^t \cdots \bigstar_{k-1} D & \text{if } |\alpha| \text{ is odd,} \\ D \bigstar_1 D^t \bigstar_2 D \bigstar_3 D^t \cdots \bigstar_{k-1} D^t & \text{if } |\alpha| \text{ is even.} \end{cases}$$
  Under this top-right-to-bottom-left convention, Example 2.4 (p. 5) gives $21 \circ 31 = (3,4,1,3,1)$, $21 \bullet 31 = (3,3,1,1,3,1)$, and $312 \bullet 2 = (3,3,1,1,3,1)$; Proposition 2.5 (Section 2.2, p. 6) proves associativity $\alpha \bullet (\beta \bullet D) = (\alpha \bullet \beta) \bullet D$.
- **Weakly amenable tableaux and $\mathfrak{r}_\alpha$ (Section 3, pp. 6–7, eq. (3.1)):** Over the ordered alphabet $1' < 1 < 2' < 2 < 3' < 3 < \cdots$, a *weakly amenable tableau* $T$ of shifted skew shape $\widetilde{\lambda/\mu}$ weakly increases along rows and columns, has at most one $i'$ per row, and has at most one $i$ per column; its monomial is $x^T = \prod_{i \ge 1} x_i^{c_i(T)}$ where $c_i(T) = |i| + |i'|$, and $Q_{\lambda/\mu} = \sum_T x^T$ (written $\mathfrak{s}_D$ for skew diagrams and $\mathfrak{r}_\alpha$ for ribbons).
- **Algebraic identities (Proposition 3.1, p. 8; Proposition 3.3, p. 9, eqs. (3.4)–(3.8); eq. (3.11), p. 10):** $\Omega = \mathbb{Z}[q_1, q_2, q_3, \ldots] \equiv \mathbb{Z}[q_1, q_3, q_5, \ldots]$ with strict-partition $\mathbb{Z}$-basis $\{q_\lambda\}_{\lambda\text{ strict}}$ and Euler relations $2q_{2x} = \sum_{r=1}^{2x-1} (-1)^{r-1} q_r q_{2x-r}$ (eq. (3.11), p. 10). Furthermore:
  - Eq. (3.4): $\mathfrak{s}_{\lambda/\mu} = \mathfrak{s}_{(\lambda/\mu)^\circ}$.
  - Eq. (3.5) (Jacobi–Trudi): $\mathfrak{s}_{\lambda/\mu} = \det(q_{\lambda_i - \mu_j - i + j})_{i,j=1}^{\ell(\lambda)} = \mathfrak{s}_{(\lambda/\mu)^t}$.
  - Eq. (3.6) (coarsening expansion): $\mathfrak{r}_\alpha = (-1)^{\ell(\alpha)} \sum_{\beta < \alpha} (-1)^{\ell(\beta)} q_{\lambda(\beta)}$ (here $<$ denotes coarsening, i.e., $\beta$ is obtained from $\alpha$ by merging adjacent parts).
  - Eqs. (3.7)–(3.8): $\mathfrak{s}_D \mathfrak{s}_E = \mathfrak{s}_{D \cdot E} + \mathfrak{s}_{D \odot E}$ and $\mathfrak{r}_\alpha \mathfrak{r}_\beta = \mathfrak{r}_{\alpha \cdot \beta} + \mathfrak{r}_{\alpha \odot \beta}$.
  - Proposition 5.3 (pp. 23–24): $[\mathfrak{r}_\alpha]_{x_1^n} = 2$ for every ribbon $\alpha$ of size $n \ge 1$.
  - Examples 5.8 & 5.10 (p. 25): $3 \bullet 31 = (3,3,1,4,1)$, $111 \bullet 31 = (3,1,2,1,1,3,1)$, $2 \bullet 21 = (2,3,1)$, $2^t \bullet 21 = (2,1,2,1)$, $2 \bullet 12 = (1,3,2)$, $2^t \bullet 12 = (1,2,1,2)$.

## Scope and Non-Claims

- **Settled:** Conjecture 5.11 (*E-JC* **16**(1):R110, Section 5.1, p. 26) is **disproved** at $n = 12$ via $\alpha = (1, 5, 1, 2, 3)$ and $\beta = (1, 3, 2, 1, 1, 1, 3)$ (with the full size-$12$ equality class of size $8$ classified exhaustively and companion witnesses verified at $n = 15, 16, 18$).
- **Not claimed:** This note does not formulate or prove a corrected necessary-and-sufficient classification of when $\mathfrak{r}_\alpha = \mathfrak{r}_\beta$ (nor an infinite-family proof beyond the explicitly checked values $k = 3, 4, 5$). The forward ("if") direction proven in *E-JC* **16**(1):R110 is unaffected. The result is an internally audited written disproof verified by exact pure-integer computation in [verify.py](verify.py), not external peer review and not formalized in Lean 4.

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).
