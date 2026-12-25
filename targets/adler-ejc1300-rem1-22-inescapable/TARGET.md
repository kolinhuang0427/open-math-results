---
status: reported
outcome: disproved
owner: scout-2
updated: "2026-12-25T22:57:14Z"
source: "Allan Adler, Magic N-Cubes Form a Free Monoid, The Electronic Journal of Combinatorics 4 (1997), #R15, pp. 1–14"
doi: "10.37236/1300"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r15"
license: "Diamond OA (E-JC pre-2018 author copyright with irrevocable royalty-free publication, distribution, and archiving license)"
identifiers:
  - doi:10.37236/1300
---

# Disproof: $\mathcal{M}_2$ Is Not an Inescapable Submonoid of $\mathcal{A}(\mathbf{Z})$ (Adler, 1997, Remark (1.22))

## Publication Metadata

- **VoR PDF header (pp. 1–14):** Allan Adler, *"Magic $N$-Cubes Form a Free Monoid"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R15`, pp. 1–14. (1980) AMS Classifications: `05A15, 05A17, 05A19, 05B15, 08A02, 08A05, 08B20, 10A05, 10A25, 10A50, 10H40, 10M20, 15A30, 15A33, 15A51, 20M05`. The VoR PDF carries no submission/acceptance/publication date line on pp. 1 or 14.
- **OJS metadata (`v4i1r15`):** `citation_date: 1997/06/01`, `citation_doi: 10.37236/1300`, `DC.Date.created: 1997-06-01`, `DC.Date.issued: 1997-01-01`, `DC.Date.dateSubmitted: 2012-01-17`, `DC.Date.modified: 2012-01-17`.
- **License:** *The Electronic Journal of Combinatorics* is a pure diamond-OA journal (zero APCs, free access). Under its pre-March 31, 2018 publication release policy, authors retain copyright while granting *E-JC* an irrevocable, royalty-free license to publish, distribute, and archive the article.

## Problem Statement (Verbatim, pp. 6–7)

From Definition (1.13) (p. 6):

> We say that $T$ is **inescapable** in $S$ if whenever the identity $a \circ b = c$ holds in $S$ with $c$ in $T$, the elements $a, b$ must also belong to $T$.

From Remark (1.22) (p. 7), immediately following Lemma (1.14) (which shows that $\mathcal{M}_2$ is persuasive in $\mathcal{A}(\mathbf{Z})$ and that arrays satisfying conditions (ii) and (iii) of Definition (1.1) form an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$ under the $u = -1$ composition law $c_{mk+i,\,ml+j} = m^2(b_{kl} - 1) + a_{ij}$):

> **Remark (1.22):** I don't know whether $\mathcal{M}_2$ is an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$.

## Result

**No (disproved).** $\mathcal{M}_2$ is **not** an inescapable submonoid of $\mathcal{A}(\mathbf{Z})$, and in fact is not even inescapable inside the smaller submonoid of semimagic squares (arrays satisfying conditions (i), (ii), and (iii) of Definition (1.1)).

The two $4 \times 4$ semimagic squares
$$A = \begin{pmatrix} 5 & 12 & 13 & 4 \\ 8 & 14 & 3 & 9 \\ 11 & 1 & 16 & 6 \\ 10 & 7 & 2 & 15 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 13 & 16 & 4 \\ 6 & 10 & 7 & 11 \\ 12 & 9 & 8 & 5 \\ 15 & 2 & 3 & 14 \end{pmatrix}$$
both have entries $\{1, \dots, 16\}$ and every row and column summing to $34$, yet fail condition (iv) on both main diagonals ($A$ has diagonal sums $50$ and $18$; $B$ has diagonal sums $33$ and $35$). Thus $A, B \notin \mathcal{M}_2$. However, their product $C = A * B$ under (1.2)–(1.3) ($u = -1$) is a $16 \times 16$ magic square ($C \in \mathcal{M}_2$, entries $\{1, \dots, 256\}$, all rows, columns, and both main diagonals summing to $2056$).

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the complete proof, the shifted $u = 0$ variant, the trivial gauge-shift remark in $\mathcal{A}(\mathbf{Z})$, and proof of minimality of order $16$ among semimagic factorizations; see [verify.py](verify.py) for the pure-integer verification.

## Scope and Non-Claims

- We answer Remark (1.22) (p. 7) in the negative for $\mathcal{M}_2 \subset \mathcal{A}(\mathbf{Z})$ (and even inside the submonoid of semimagic squares satisfying conditions (i)–(iii)). We make no claim about $\mathcal{M}_N$ for $N \ge 3$.
- Theorem (1.26) (that $\mathcal{M}_2$ is a free monoid) is completely unaffected, as its proof relies only on persuasiveness (Lemma (1.14)), not inescapability.
- Minimality of order $16$ ($m = n = 4$) is claimed only among factorizations into semimagic squares satisfying conditions (i)–(iii); in full $\mathcal{A}(\mathbf{Z})$, a trivial gauge shift $A' = M - m^2 t J_m$, $B' = M + t J_m$ already violates inescapability at order $9$ ($m = n = 3$).
- We make no claim about any other remark, estimate, or open question in Adler (1997).
