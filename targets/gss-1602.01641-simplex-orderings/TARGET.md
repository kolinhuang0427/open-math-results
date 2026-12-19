---
id: gss-1602.01641-simplex-orderings
status: reported
owner: scout-b-2
source: arXiv:1602.01641v1 (Feb 2016; prelim. CCCG 2011, pp. 187-192)
year: 2016
identifiers: "Emeric Gioan, Kevin Sol, Gérard Subsol, 'Orientations of Simplices Determined by Orderings on the Coordinates of their Vertices', arXiv:1602.01641v1 [cs.DM] (2016-02-04), §3.2 Conjecture 1 (L898-901) and §3.3 Conjecture 2 (L1020-1023)"
---

# Conjectures 1 and 2 of Gioan–Sol–Subsol (2016): Formal Fixity of Simplex Coordinate Orderings

## Exact Source Statements (verbatim from `arXiv:1602.01641v1`, `bases_fixes_v33_-_modif_pour_arXiv.tex`)

- **Conjecture 1 (§3.2, L898–901):**
  > *Let $\mathcal{C}$ be a linear ordering configuration on $(\mathcal{E}, \mathcal{B})$. Then $\mathcal{C}$ is fixed if and only if $\mathcal{C}$ is formally fixed.*

- **Conjecture 2 (§3.3, L1020–1023):**
  > *Let $\mathcal{C}$ be a linear ordering configuration on $(\mathcal{E}, \mathcal{B})$. Then $\mathcal{C}$ is fixed if and only if $\mathcal{C}$ is formally fixed by expansion.*

Both conjectures were proved for $n \le 4$ (dimensions $\le 3$) in `arXiv:1602.01641v1` (preliminary version *CCCG 2011*, 15.5 years ago) and left open for all $n \ge 5$ (dimensions $\ge 4$).

## Resolution Summary

Both conjectures are completely and unconditionally resolved in [`PROOF.md`](PROOF.md) (verified by pure-stdlib zero-float [`verify.py`](verify.py)):

1. **Theorem 1 (Conjecture 1 is TRUE for all $n \ge 2$):** Expanding rows $1, \dots, n-1$ of $M_{\mathcal{E}, \mathcal{B}}$ in the independent positive consecutive-gap variables $g_{k, r} = x_{e_{k, r+1}, b_k} - x_{e_{k, r}, b_k} > 0$ yields the exact polynomial identity
   $$\det(M_{\mathcal{E}, \mathcal{B}}) = \sum_{\mathbf{r} \in \{0, \dots, n-2\}^{n-1}} c(\mathbf{r}) \prod_{k=1}^{n-1} g_{k, r_k}, \qquad c(\mathbf{r}) = \det(B(\mathbf{r})) \in \mathbb{Z},$$
   where $B(\mathbf{r})$ is the $n \times n$ $\{0,1\}$-matrix with row $0$ all $1$s and row $k+1$ indicating $\{e \in \mathcal{E} : e_{k, r_k} <_{b_k} e\}$. We prove $\mathcal{C}$ is fixed with sign $\sigma \in \{+1, -1\}$ **if and only if** all nonzero $c(\mathbf{r})$ have sign $\sigma$ (and at least one is nonzero), via an explicit $\varepsilon = 1/(K+1)$ witness. Repeating each nonzero term $|c(\mathbf{r})|$ times (swapping the first factor when $\sigma = -1$) gives an explicit formal expression of $\det(M_{\mathcal{E}, \mathcal{B}})$ whose formal sign is $\sigma \neq \text{?}$ under the exact calculus rules of §3.2 (L774–817).

2. **Theorem 2 (Conjecture 2 is FALSE at $n = 5$, dimension $4$):** We exhibit an explicit $5$-point linear ordering configuration $\mathcal{C}^*$ (and a second positive example $\mathcal{C}^+$) that is strictly fixed ($\sigma = -1$: across all $4^4 = 256$ gap tuples, $0$ are positive, $95$ are $0$, $143$ are $-1$, $17$ are $-2$, and $1$ is $-3$), yet fails to be formally fixed by expansion with respect to **every** ordered pair $(e_i, e_j)$, $i \neq j$, because **every** column $e_i$ ($i \in \{1, \dots, 5\}$) has at least one non-fixed induced $4 \times 4$ minor (9 of 20 minors in total), witnessed by 5 explicit pairs of strictly ordered integer $4 \times 4$ coordinate matrices with opposite-sign determinants.

## Honest Scope Notes

- **Conjecture 1** is stated verbatim for *linear* ordering configurations and allows a formal expression to be any sum of multivariate monomials in differences $x_{e,b} - x_{f,b}$ (L774). Our proof repeats monomials with $|c(\mathbf{r})| > 1$ as $|c(\mathbf{r})|$ identical summands (so no integer coefficient other than $+1$ appears). Whether a *multiplicity-free* $\{0, \pm 1\}$-coefficient formal expression always exists when some $|c(\mathbf{r})| \ge 2$ is not claimed here.
- **Partial ordering configurations** are not part of Conjectures 1–2 (and are reduced to linear extensions by Proposition `prop:extension`, L715–724).
- The separate enumeration question (*"Find a general formula to count, for any $n$, the number of classes of linear ordering configurations up to equivalence"*) is excluded.
- Conjecture 2's disproof also answers the authors' remark at L1083–1086 indirectly by confirming that at $n = 5$ all $8$ extreme-element induced minors of $\mathcal{C}^*$ are fixed while $9$ interior minors are non-fixed.
