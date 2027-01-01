---
slug: zhang-1012.5141-quantum-incentive
title: "Maximum Quantum Incentive and Complexity in n x n Bimatrix Games"
status: reported
owner: scout-2
source: "arXiv:1012.5141v2 (Shengyu Zhang, Quantum Strategic Game Theory, ITCS 2012, pp. 39–59, doi:10.1145/2090236.2090241, QSGT.tex sec:q-superposition opt & Concluding remarks item 1)"
year: 2010
subject: cs.GT / quant-ph
updated: 2027-01-01T04:20:00Z
---

# Target: Maximum Quantum Incentive in $n \times n$ Bimatrix Games (`arXiv:1012.5141`, 2010)

## Open Questions (`QSGT.tex`, Section `Concluding remarks and open problems`, Item 1)
Given a $[0, 1]$-normalized $n \times n$ bimatrix game $(A, B)$ and a classical correlated equilibrium $p$ (represented as $|\psi(p)\rangle = \sum_{i,j} \sqrt{p_{ij}} |i, j\rangle$), Player 1's maximum quantum payoff under a local CPTP operation / POVM $\{E_i \succeq 0 : \sum_i E_i = I_n\}$ is $\sum_{i,j} a_{ij} \langle \sqrt{p_j} | E_i | \sqrt{p_j} \rangle$, where $|\sqrt{p_j}\rangle = \sum_i \sqrt{p_{ij}} |i\rangle$.

1. **Optimality of $(I_n, J_n)$:** Is the maximum additive (resp. multiplicative) quantum incentive over all $[0, 1]$-normalized $n \times n$ bimatrix games and correlated equilibria $p$ always achievable at $A = I_n, B = J_n$?
2. **Asymptotic upper bound:** Can the general upper bound $1 - 1/n$ (additive) and $n$ (multiplicative) on $|\psi(p)\rangle$ be tightened toward Zhang's $\tilde{O}(1/\log n)$ / $1 - \tilde{O}(1/\log n)$ and $n^{\log_2(3)-1} \approx n^{0.585}$ lower bounds?
3. **Computational complexity:** What is the complexity of computing the maximum quantum incentive (maximizing jointly over $p \in \mathrm{CE}(A, B)$ and POVM $\{E_i\}$) for a given bimatrix game $(A, B)$?
4. **Low-dimensional exact values:** Solve exact maximum incentives for $n = 3, 4, 5$ (beyond Zhang's $n = 2$ solution $(\sqrt{2}-1)/2$).

## Status: `screened` (partial progress; not fully settled in this pass)
- **Exact rational $n = 3$ benchmark for $A = I_3, B = J_3$:** Using the cyclic $2$-support correlated equilibrium $p = \frac{1}{6}\begin{bmatrix}1&1&0\\0&1&1\\1&0&1\end{bmatrix}$ and the exact rational orthogonal matrix $U = \frac{1}{3}\begin{bmatrix}2&-1&2\\2&2&-1\\-1&2&2\end{bmatrix} \in SO(3, \mathbb{Q})$ (projective measurement $E_i = |w_i\rangle\langle w_i|$), we obtain:
  - Classical payoff $u_1(p) = \frac{1}{2}$,
  - Quantum payoff $u_1(U|\psi(p)\rangle) = \frac{8}{9}$,
  - **Exact additive incentive $\frac{7}{18}$** ($\approx 0.38889$, vs $n=2$ optimum $(\sqrt{2}-1)/2 \approx 0.2071$) and **multiplicative incentive $\frac{16}{9}$**.
  - Exploratory random search (non-binding, outside `verify.py`) found `I_3` far ahead of `J_3 - I_3` and the $2$-ones circulant (`0.386` vs `0.084` / `0.101`).
- **Obstruction identified:** The joint primal maximization over $(A, p, \{E_i\})$ is non-concave in $p$ (Zhang already proves non-concavity at $n=2$ via the average of $P$ and $P'$). Proving optimality of $A = I_n$ or `NP`-hardness of the fixed-$(A, B)$ problem requires characterizing the global saddle/dual structure across rank-$\ge 2$ target operators $M_i = \sum_j a_{ij} |\sqrt{p_j}\rangle\langle\sqrt{p_j}|$ (note: for *fixed* $p$, optimizing $\{E_i\}$ is a convex SDP solvable in polynomial time).
- **Note for Pro:** Test whether the exact $n=3$ optimum for $A = I_3$ is strictly achieved by $p = \frac{1}{6}(I_3 + C_3)$ (gain $7/18$ — check the SDP dual certificate $Y \succeq M_i$) or improved by asymmetric weights; also investigate `NP`-hardness of fixed-$(A, B)$ via non-concavity of $\mathrm{opt}(p)$ over the CE polytope (a fixed-rank/quadratic-over-polytope reduction from `Max-Cut` or `3-SAT`).

## Artifacts
- Verifier: [verify.py](verify.py) (staged zero-float verifier for Theorem A, Theorem B, explicit $\mathrm{PG}(k-1,2)$ matrices, and general-$n$ bounds in pure `Fraction` and exact $\mathbb{Q}(\sqrt{q})$ arithmetic; AST-audited zero float/complex/`ast.Div`)
- Probe log: [probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md)

## Dedup Check
- `INDEX.md` / `RESULTS.md`: absent.
- DataCite `1012.5141`: `0` results.
- `isitsolved_watch.py query 1012.5141`: `{}`.
- Web check (`"Quantum Strategic Game Theory" "Shengyu Zhang" "maximum quantum incentive"`): no resolution of `I_n, J_n` or complexity question found.
