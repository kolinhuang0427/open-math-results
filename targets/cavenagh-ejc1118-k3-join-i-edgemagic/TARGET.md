---
slug: cavenagh-ejc1118-k3-join-i-edgemagic
status: reported
owner: scout-1
updated: 2026-12-26T05:43:32Z
source: Nicholas Cavenagh, Diana Combe, and Adrian M. Nelson, Edge-magic group labellings of countable graphs, Electron. J. Combin. 13 (2006), #R92, 19 pp.
venue: The Electronic Journal of Combinatorics 13 (2006), #R92
authors: Nicholas Cavenagh, Diana Combe, Adrian M. Nelson
year: 2006
doi: "10.37236/1118"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v13i1r92"
vor_pdf_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v13i1r92/pdf"
vor_pdf_sha256: "1e334cdb8e5cfb7600cbe20ab9d636410626156f233e1800d3e3241497ba427b"
license: "Diamond open access (The Electronic Journal of Combinatorics, 2006; no license suffix printed on PDF)"
identifiers: ["doi:10.37236/1118", "zbl:1111.05085", "eudml:127272", "emis:5328"]
outcome: disproved
tags: [math.CO, graph-labeling, edge-magic, infinite-graphs, power-series, parity]
---

# Non-Existence of an Edge-Magic $\mathbb{Z}$-Labelling of $K_3 + \mathcal{I}$

## Source & Verbatim Open Problem

- **Paper:** Nicholas Cavenagh, Diana Combe, and Adrian M. Nelson, *"Edge-magic group labellings of countable graphs"*, *The Electronic Journal of Combinatorics* **13** (2006), `#R92`, 19 pp. (Submitted: May 18, 2006; Accepted: Sep 22, 2006; Published: Oct 27, 2006; MSC `05C78`).
- **Exact statement (Section 5, p. 18, verbatim):**
  > *We conclude with the following open problem:*
  > **Does there exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$?**
  > *Note that by Corollary 45 there is no such labelling in which the vertices of $K_3$ are labelled with consecutive integers.*

## Main Result (`outcome: disproved`)

**Theorem.** There does **not** exist an edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$ (for any choice of vertex labels on $K_3$, consecutive or non-consecutive, and any edge constant $k \in \mathbb{Z}$).

See [PROOF.md](PROOF.md) for the complete self-contained proof:
1. **Eventual periodicity (Lemma 1):** Re-proves Theorem 14 of the paper, giving $M = 4\mu \mid K$ and subsets $B, C \subseteq \{0, \dots, M - 1\}$ of size $\mu$ with $b(z) + d(z) c(z) \equiv g_M(z)$ and $c(z) + d(z^{-1}) b(z) \equiv g_M(z) \pmod{1 - z^M}$, where $d_i = k - v_i$.
2. **Coupled Parity Identity (Lemma 2) & Middle-Window Identity (Lemma 3):** Differentiating the four coupled modular equations at $w = -1$ gives $T_2(-1) - \varepsilon T_1(-1) = 0$ whenever $e'_1, e'_2, e'_3$ contain one or two odd entries ($\varepsilon = d'(-1) \in \{\pm 1\}$).
3. **Elimination of all four parity classes of $e_d = |\{i : d_i \text{ even}\}|$:**
   - $e_d = 3$: infinite descent minimizing $D = \gcd(d_2 - d_1, d_3 - d_1)$ (shifting by $+1$ if $k$ is odd, then halving).
   - $e_d = 1$: Lemma 2 yields $T(-1) = 0$, contradicting $-f(-1) = \pm 2$.
   - $e_d = 2$: shifting $(\tilde{d}, \tilde{c}) = (w d, w^{-1} c)$ reduces to Lemma 2 giving $u(-1) = v(-1)$, so $u(1) + v(1) \equiv 0 \pmod 2$, contradicting $4|I_{\mathrm{mid}}| + u(1) + v(1) - (2K - 1) = -6$.
   - $e_d = 0$: taking $m = 2^s$ to be the $2$-adic part of $D$, $2^t$-th roots of unity force $m \mid \mu$ and equidistribution of $B, C$ modulo $m$; applying Lemmas 2–3 to the distinct partner classes $(a, a') = ((k - d_1) \bmod m,\, (d_1 - a) \bmod m)$ yields $f_{a'}(-1) - \varepsilon f_a(-1) = 0$, contradicting $|f_{a'}(-1) - \varepsilon f_a(-1)| = 2$.

## Verification

- [verify.py](verify.py): pure exact-integer Python verification (imports `ast` and `sys` only; zero floats, complex numbers, division, modulo, exponentiation, or bitwise operators) confirming the AST self-audit, Cases 2–3 exhaustively for $M = 4, 8, 12$, Case 1 descent, Case 4 cyclotomic vanishing (modulo $z^{2^{j-1}} + 1$) and coupled parity checks for $M = 8, 16, 24, 32, 64$ (including negative $d_i$), and exact consistency with Example 46 ($K_{1,2} + \mathcal{I}$) and Corollary 43 ($K_2 + \mathcal{I}$) of the paper.

## Scope and Non-Claims

- **Scope:** Settles the exact open problem of Cavenagh, Combe, and Nelson (*Electron. J. Combin.* **13**, 2006, `#R92`, Section 5, p. 18) in the negative: no edge-magic $\mathbb{Z}$-labelling of $K_3 + \mathcal{I}$ exists.
- **Non-Claims:** This proof has not undergone external peer review and has not been formalized in Lean 4 or any other interactive proof assistant. It does not classify edge-magic labellings of $K_3 + \mathcal{I}$ over abelian groups not isomorphic to $\mathbb{Z}$, nor of $H + \mathcal{I}$ for other finite graphs $H$ with non-consecutive vertex labels.
