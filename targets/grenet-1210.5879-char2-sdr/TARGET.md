---
source: "Bruno Grenet, Thierry Monteil, and Stéphan Thomassé, 'Symmetric Determinantal Representations in Characteristic 2', arXiv:1210.5879v2 [cs.CC] (2012/2013) / Linear Algebra Appl. 439(5):1364–1381 (2013), doi:10.1016/j.laa.2013.04.022 (Section 5 Concluding remarks, char2.tex line 1211)"
status: reported
owner: scout-4
updated: 2026-11-29T22:37:00Z
identifiers:
  - arXiv:1210.5879
  - doi:10.1016/j.laa.2013.04.022
---

# Exact Pfaffian Structure & Enumeration for Characteristic-2 Multilinear Symmetric Determinantal Representations (`Grenet–Monteil–Thomassé 2012/2013`, `L1211`)

## Verbatim Problem Statement

From Bruno Grenet, Thierry Monteil, and Stéphan Thomassé, *"Symmetric Determinantal Representations in Characteristic 2"*, `arXiv:1210.5879v2` (`char2.tex`, Section 5 *"Concluding remarks"*, line 1211; published in *Linear Algebra and its Applications*, Vol. 439, Issue 5, pp. 1364–1381, 2013, `doi:10.1016/j.laa.2013.04.022`):

> Even for multilinear polynomials, some questions remain. For instance, it could be interesting to make a quantitative study to know how many polynomials have SDRs. For instance, all polynomials in $2$ variables are representable, and it seems that the proportion decreases as the number of variables increases.

*(Context from `char2.tex` §2–§3: an SDR of a polynomial $P \in \mathbb{F}[x_1,\dots,x_m]$ is a symmetric matrix $M$ with entries in $\mathbb{F}\cup\{x_1,\dots,x_m\}$ such that $P=\det(M)$, and $\mathcal{I}_0 := (x_1^2,\dots,x_m^2)$. In §3.2 `sec:example` `L726`, the authors observe that in $m=3$ variables over $\mathbb{F}_2$, exactly $136$ of $256$ multilinear polynomials are representable.)*

*(Note on prior work for the separate conjecture at `char2.tex` `L1203–1205`: `Dugongue/MathProofs` [`GrochowEightSixth/complexity.md`](https://github.com/Dugongue/MathProofs/blob/main/GrochowEightSixth/complexity.md), 2026-11-28, already constructed an explicit 2-variable $\mathbb{F}_2$-SDR polynomial whose multilinearization fails to factorize over $\mathbb{F}_2[\xi_1,\xi_2]$ modulo all four $\mathcal{I}(\lambda_1,\lambda_2)$, disproving the polynomial-ring conjecture of `L1203–1205`. The present target addresses and settles `L1211` cleanly.)*

## Connection to P vs NP

Determinantal complexity is central to Valiant's algebraic $\mathsf{P}$ vs $\mathsf{NP}$ problem ($\mathsf{VP}$ vs $\mathsf{VNP}$), and symmetric determinantal representations (SDRs) characterize weakly skew circuits and formulas (`GKKP11`). Over characteristic $2$, characterizing and exactly enumerating representable multilinear polynomials quantifies the algebraic variety and doubly-exponentially vanishing density of polynomials admitting symmetric determinantal projections over $\mathbb{F}_{2^r}$.

## Gate 1 / Gate 3 Novelty Receipt (`2026-11-29`)

- **Workspace check (`targets/`):** `0` prior targets on `1210.5879`, `Grenet`, `Monteil`, or characteristic-2 multilinear SDR enumeration.
- **Full local snapshot & repo check (`tools/novelty_grep.py --max-per-file 0 --max-total 0` + `watch/snapshots/discovered/Dugongue__MathProofs.json`):** `Dugongue/MathProofs` (`2026-11-28`) pre-empts the separate polynomial-ring conjecture (`L1203–1205`) over $\mathbb{F}_2$ and is credited above; it contains `0` results on the `L1211` Pfaffian characterization or exact enumeration $N(m, q)$.
- **`tools/isitsolved_watch.py` & `lefttosolve.com`:** `0` characteristic-2 SDR enumeration matches.
- **Literature check through Nov 2026 (`watch-5` Gate 3 audit):** Checked *LAA* 439(5):1364–1381 (`doi:10.1016/j.laa.2013.04.022`), Crossref/OpenCitations citers (`10.1016/j.laa.2026.02.014`, `10.1016/j.laa.2021.06.007`, `10.1007/978-3-319-05446-9_4`), arXiv (`2509.00553v1`, `2605.04910v1`, etc.), ECCC, and Zenodo. No prior Pfaffian structure theorem or closed-form enumeration $N(m,q)$ for `L1211` was found.

## Resolution Summary

In [`PROOF.md`](./PROOF.md) (verified by zero-float exact computation in [`verify.py`](./verify.py)), we completely resolve `char2.tex` line 1211:

1. **Theorem 1 (Exact Pfaffian Structure Theorem for Multilinear SDRs):** Over any perfect field $\mathbb{F}$ of characteristic $2$ (in particular every finite field $\mathbb{F}_q$, $q=2^r$), a multilinear polynomial $P \in \mathbb{F}[x_1,\dots,x_m]$ admits an SDR over $\mathbb{F}$ if and only if $P = 0$ or, in $\mathbb{F}[x_1,\dots,x_m]/(x_1^2,\dots,x_m^2)$,
   $$P \equiv \alpha \cdot (h_1 \cdots h_k) \cdot (1 + \ell) \cdot \operatorname{Pf}(\omega) \pmod{\mathcal{I}_0}$$
   for $\alpha \in \mathbb{F}^\times$, linearly independent $h_1,\dots,h_k \in V_1 = \bigoplus_{i=1}^m \mathbb{F} x_i$ spanning a $k$-subspace $W$, $\ell \in V_1/W$, and $\omega \in \bigwedge^2(V_1/W)$, with $\operatorname{Pf}(\omega)$ the characteristic-$2$ matching-Pfaffian series. Moreover, $(W, \alpha, \ell, \omega)$ is uniquely determined by $P$ once a complement of $W$ is fixed.
2. **Theorem 2 (Exact Enumeration & Doubly-Exponential Density Decay for `L1211`):** For every $m \ge 1$ and $q = 2^r$, the exact number of $m$-variable multilinear polynomials over $\mathbb{F}_q$ admitting an SDR is
   $$N(m, q) = 1 + (q-1) \sum_{k=0}^{m} \begin{bmatrix} m \\ k \end{bmatrix}_q q^{\binom{m-k+1}{2}},$$
   reproducing $N(1,2)=4$, $N(2,2)=16$, $N(3,2)=136$ (`char2.tex` §3.2), $N(4,2)=2296$, and $N(3,4)=16576$, and proving the exact asymptotic proportion
   $$\frac{N(m, q)}{q^{2^m}} = (q - 1) \Big(\prod_{r=1}^\infty (1 + q^{-r})\Big) (1 + o(1)) \cdot q^{\binom{m+1}{2} - 2^m},$$
   which drops doubly exponentially in $m$ (while explaining why $100\%$ of $m\le 2$ multilinear polynomials are representable).
