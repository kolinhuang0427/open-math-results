---
title: "Barbeau–Chew–Tanny (1997), p. 10: Non-Eventually-Increasing Solutions to Golomb's Recursion for All k >= 2"
status: reported
outcome: proved
owner: scout-2
updated: "2026-12-26T00:50:08Z"
source: "Edward J. Barbeau, John Chew, and Stephen Tanny, A Matrix Dynamics Approach to Golomb's Recursion, Electron. J. Combin. 4 (1997), #R16, 11 pp."
doi: 10.37236/1301
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r16"
license: "Diamond OA; E-JC pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive)"
identifiers: [doi:10.37236/1301]
---

# Barbeau–Chew–Tanny (1997), p. 10: Non-Eventually-Increasing Solutions to Golomb's Recursion for All $k \ge 2$

## Problem Statement

For a fixed positive integer $k$, Golomb's recursion asks for functions $b : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ satisfying
$$b(b(n) + kn) = 2b(n) + kn \qquad \text{for all } n \ge 1, \tag{1}$$
with initial conditions $b(1) = 1$, and $b(2) = 3$ for $k = 1$, $b(2) = 2$ for $k > 1$.

In Section 3 (Proposition 4, pp. 8–9) of Edward J. Barbeau, John Chew, and Stephen Tanny, *A Matrix Dynamics Approach to Golomb's Recursion*, *The Electronic Journal of Combinatorics* **4** (1997), `#R16`, 11 pp. (`doi:10.37236/1301`, submitted February 10, 1997; accepted July 14, 1997), the authors use the matrix-dynamics generating-set method to construct a solution for $k = 1$ that decreases infinitely often (hence is not eventually increasing). On p. 10, immediately after Proposition 4, they state:

> For $k > 1$, we believe that a similar approach will lead to a solution to (1) which is not eventually increasing.

## Verdict

**Proved (Yes).** For **every** integer $k \ge 2$, the matrix-dynamics generating-set construction yields a total function $b : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ satisfying (1) for all $n \ge 1$, together with the initial conditions $b(1) = 1$ and $b(2) = 2$, such that $b(u_m) = b(u_m - 1) - 1 < b(u_m - 1)$ along a strictly increasing sequence $7 \le u_1 < u_2 < \cdots$. In particular, $b$ decreases infinitely often and is not eventually increasing (nor eventually nondecreasing).

## Proof Overview

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the pure-integer verification script.

1. **Base Beatty solution ($f_k = B_{k,0}$):** Let $\rho = \frac{2 - k + \sqrt{k^2 + 4}}{2}$ be the positive root of $x^2 + (k-2)x - k = 0$. For all $k \ge 2$, $k^2 < k^2 + 4 < (k+1)^2$, so $\rho$ is irrational and $1 < \rho < 3/2$. Thus $f_k(n) := \lfloor n\rho \rfloor$ satisfies $f_k(1) = 1$, $f_k(2) = 2$, $f_k(n+1) - f_k(n) \in \{1, 2\}$, and $f_k(n+2) - f_k(n) \le 3$. Its successor map $g_k(x) := kx + f_k(x)$ has gaps $g_k(x+1) - g_k(x) \ge k + 1 \ge 3$.
2. **Error contraction and automatic avoidance of $I_k = g_k(\mathbb{Z}_{\ge 1})$:** Fix $J \ge 1$ with $3(2 - \rho)^J < 1$ (exists since $0 < 2 - \rho < 1$). For any seed $(u, v)$ with $v = f_k(u) - 2$, the error $\delta_j := v_j - \rho u_j$ along the orbit $(u_{j+1}, v_{j+1}) = (ku_j + v_j, ku_j + 2v_j)$ satisfies $\delta_j = (2 - \rho)^j \delta_0$ with $-3 < \delta_0 < -2$. Hence:
   - for all $j \ge J$, $-1 < \delta_j < 0$, so $v_j = f_k(u_j)$ (the orbit settles onto $f_k$);
   - for every $j \ge 1$ with $v_j \neq f_k(u_j)$, we have $-(k + \rho) < -3 < \delta_{j-1} < -1$, which immediately forces $g_k(u_{j-1} - 1) < u_j < g_k(u_{j-1})$, so $u_j \notin I_k$.
3. **Sparse infinite seed sequence:** Define $x_1 = 2$ and inductively pick $w_m = g_k(x_m) + 1$, choose $u_m \in \{w_m, w_m + 1\}$ with $f_k(u_m) - f_k(u_m - 1) = 1$ (guaranteed since $f_k(w_m + 1) - f_k(w_m - 1) \le 3$), set $v_m = f_k(u_m) - 2$, and set $x_{m+1} = u_{m, J} + 1$. Then $u_m \in \{g_k(x_m)+1, g_k(x_m)+2\}$ avoids $I_k$ (as gaps of $g_k$ are $\ge 3$), the blocks $\{u_{m,0}, \dots, u_{m,J}\}$ are strictly separated and lie above $2$, so $b$ is well-defined on all of $\mathbb{Z}_{\ge 1}$, satisfies $b(1)=1$, $b(2)=2$, and obeys (1) everywhere. Finally, $b(u_m - 1) = f_k(u_m - 1) = f_k(u_m) - 1 > f_k(u_m) - 2 = b(u_m)$ for every $m \ge 1$.

## Scope and Non-Claims

- This proves the p. 10 conjecture for every integer $k \ge 2$, using the exact initial conditions $b(1) = 1$ and $b(2) = 2$ specified on p. 2 of the paper.
- It uses the default Beatty solution $f_k = B_{k,0}(n) = \lfloor n\rho \rfloor$ (rather than $B_{k,1/2}$, which gives $B_2(2) = B_3(2) = 3 \neq 2$); it makes no claim about whether a similar non-eventually-increasing solution exists on top of $B_{k,1/2}$ for $k = 2, 3$.
- It makes no claim regarding the more general recursions in Section 4 (p. 10).
- The script [verify.py](verify.py) checks exact pure-integer instances for $k = 2, \dots, 8$ (exact Beatty values, $J_k$ bounds, orbit prefixes, disjointness, avoidance of $I_k$, and infinite-descent inequalities at the first seeds, plus full verification of (1) on bounded domains); the general theorem for all $k \ge 2$ rests entirely on the deductive proof in [PROOF.md](PROOF.md).
