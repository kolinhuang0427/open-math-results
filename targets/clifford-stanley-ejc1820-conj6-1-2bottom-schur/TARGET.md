---
title: "Clifford–Stanley (2004), Conjecture 6.1: Basis for the Space of 2-Bottom Schur Functions"
status: reported
outcome: proved
owner: scout-2
updated: "2026-12-25T22:56:02Z"
source: "Peter Clifford and Richard P. Stanley, Bottom Schur Functions, Electron. J. Combin. 11 (2004), #R67, 16 pp."
doi: 10.37236/1820
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v11i1r67"
license: "Diamond OA; E-JC pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive)"
identifiers: [doi:10.37236/1820, arxiv:math/0311382]
---

# Clifford–Stanley (2004), Conjecture 6.1: Basis for the Space of 2-Bottom Schur Functions

## Problem Statement

Let $\Lambda^n_{\mathbb{Q}}$ be the $\mathbb{Q}$-vector space of homogeneous symmetric functions of degree $n$, equipped with the power-sum degree grading $\deg(p_i) = 1$, so $\deg(p_\nu) = \ell(\nu)$ for every partition $\nu \vdash n$. For a partition $\lambda \vdash n$, let $\ell(\lambda)$ be its length and $\operatorname{rank}(\lambda) = \max\{i \ge 1 : \lambda_i \ge i\}$ be its Frobenius (Durfee) rank. Expanding the Schur function $s_\lambda$ in the power-sum basis,
$$s_\lambda = \sum_{\nu \vdash n} \frac{\chi^\lambda(\nu)}{z_\nu}\, p_\nu,$$
define for each fixed integer $j \ge 1$ the $j$-bottom Schur function $\hat{s}^j_\lambda$ to be the sum of all terms of power-sum degree at most $\operatorname{rank}(\lambda) + j - 1$ in this expansion. For $j = 1$, $\hat{s}_\lambda := \hat{s}^1_\lambda$ is the bottom Schur function, and Clifford and Stanley proved (Theorem 4.3 and Corollary 5.1) that $\{\hat{s}_\lambda : \lambda \vdash n,\ \ell(\lambda) \le \operatorname{rank}(\lambda)\}$ is a basis for $\operatorname{span}_{\mathbb{Q}}\{\hat{s}_\lambda : \lambda \vdash n\}$.

From Section 6 (p. 12) of Peter Clifford and Richard P. Stanley, *Bottom Schur Functions*, *The Electronic Journal of Combinatorics* **11** (2004), `#R67` (`doi:10.37236/1820`, submitted Nov 19, 2003; accepted Aug 27, 2004; published Sep 24, 2004; also `arXiv:math/0311382`):

> **Conjecture 6.1.** A basis for the space spanned by the 2-bottom Schur functions consists of all 2-bottom Schur functions $\hat{s}^2_\lambda$, where $\lambda$ is a partition of $n$ satisfying $\ell(\lambda) \le \operatorname{rank}(\lambda) + 1$.

## Verdict

**Yes (proved).** For every integer $n \ge 1$ (and trivially for $n = 0$), the set
$$\{\hat{s}^2_\lambda : \lambda \vdash n,\ \ell(\lambda) \le \operatorname{rank}(\lambda) + 1\}$$
is a $\mathbb{Q}$-basis for $U_n := \operatorname{span}_{\mathbb{Q}}\{\hat{s}^2_\lambda : \lambda \vdash n\}$.

## Proof Overview

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the pure-integer verification script.

1. **Spanning (Lemmas 1–2):** For $\lambda \vdash n$ of rank $k$ and length $k + t$ ($t \ge 2$), truncating the Jacobi–Trudi determinant $s_\lambda = \det(h_{\lambda_i - i + j})$ to power-sum degree $\le k + 1$ retains only permutations using all $t$ or $t - 1$ entries equal to $h_0 = 1$, expressing $\hat{s}^2_\lambda$ as $\operatorname{deg}_{\le k+1}$ of a signed linear combination of skew Schur functions $s_{\mu^{(r)}/\sigma^{(r)}}$ (length $\le k+1$) and $s_{\mu/\sigma}$ (length $\le k$), each containing a $k \times k$ square in rows $1, \dots, k$. By the Littlewood–Richardson rule (Theorems 4.1 and 4.2 of Clifford–Stanley), every constituent $s_\nu$ satisfies $k \le \operatorname{rank}(\nu) \le \ell(\nu) \le k + 1$, giving $A_k \subseteq B_k + S_{k+1}$. Using the involution $\omega$ ($\chi^{\tau'}(\nu) = (-1)^{n-\ell(\nu)}\chi^\tau(\nu)$), every bottom Schur generator satisfies $\hat{s}_\tau = \frac{1}{2}(\hat{s}^2_\tau + (-1)^{n-k}\hat{s}^2_{\tau'}) \in A_k$, so $S_k \subseteq B_k + S_{k+1}$. Downward induction on $k$ from $\lfloor\sqrt{n}\rfloor$ to $1$ yields $U_n = \sum_k B_k$.
2. **Linear independence (Lemmas 3–4):** For each $\lambda = (\beta, r)$ with $\operatorname{rank}(\lambda) = k$ and $\ell(\lambda) = k + 1$ ($1 \le r \le k \le \beta_k$), cofactor expansion of $JT_\lambda$ along row $k + 1$ and Pieri's rule produce a unitriangularly equivalent replacement
   $$w_\lambda := \hat{s}^2_\lambda - (-1)^r \sum_{\tau \in \mathcal{V}(\beta, r)} \hat{s}^2_\tau = \sum_{s=1}^r (-1)^{r-s}\,\tilde{p}_s \det(\tilde{p}_{\beta_i - i + j})_{\substack{1 \le i \le k \\ j \in [k+1]\setminus\{k+1-r+s\}}} \in V_{k+1}.$$
   Applying the linear map $\Phi_k(f) := [c_1^2 c_2 \cdots c_k]\,\psi_k(f)$ induced by the algebra homomorphism $\psi_k(\tilde{p}_m) = \sum_{u=1}^k c_u t_u^m$ annihilates all of $S_{k+1}$ (rank deficiency $k < k + 1$) and evaluates on $w_\lambda$ by the bialternant formula and telescoping elementary symmetric polynomial sums to
   $$\Phi_k(w_\lambda) = (-1)^{\binom{k}{2}+r-1}\,t_1^2 t_2 \cdots t_k\,\Delta(t_1, \dots, t_k)^2\, e_{r-1}(t_2, \dots, t_k)\, s_{\beta-(k^k)}(t_1, \dots, t_k).$$
   A Vandermonde argument shows $\{e_{r-1}(t_2,\dots,t_k) s_\gamma(t_1,\dots,t_k) : 1 \le r \le k,\ \ell(\gamma) \le k\}$ is linearly independent over $\mathbb{Q}$. Upward induction on $k$ using Theorem 4.3 on $V_k$ and $\Phi_k$ on $V_{k+1}$ proves linear independence of the entire candidate family.

## Scope and Non-Claims

- This proof settles **Conjecture 6.1** (the $j = 2$ case) for every integer $n \ge 1$ (and $n = 0$).
- It makes **no claim** about $j \ge 3$ (where Clifford and Stanley already observed the analogous dimension sequence disagrees with $|\{\lambda \vdash n : \ell(\lambda) \le \operatorname{rank}(\lambda) + j - 1\}|$).
- It makes **no claim** about the null space $\Gamma = \ker(R - D)$ mentioned on page 16 of the paper.
- The computational checks in [verify.py](verify.py) are finite sanity checks of every algebraic identity and small-$n$ basis dimensions ($n \le 14$, plus $k = 4$ at $n = 17$); the general result rests entirely on the deductive proof in [PROOF.md](PROOF.md).
