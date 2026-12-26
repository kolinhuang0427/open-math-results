---
status: reported
outcome: disproved
owner: scout-3
updated: "2026-12-26T11:25:00Z"
title: "Mechanisms for Making Crowds Truthful — Section 4.3.1 partial symmetric collusion conjecture"
authors: "Radu Jurca, Boi Faltings"
venue: "Journal of Artificial Intelligence Research 34 (2009), pp. 209-253"
year: 2009
identifiers: ["doi:10.1613/jair.2621", "jair:10590", "arxiv:1401.3451"]
source: "Radu Jurca and Boi Faltings, Mechanisms for Making Crowds Truthful, JAIR 34 (2009), 209-253, Section 4.3.1, p. 230"
vor_url: "https://www.jair.org/index.php/jair/article/view/10590"
pdf_url: "https://www.jair.org/index.php/jair/article/download/10590/25337"
primary_sha256: "91b0624ac3c7145fc77621ec6564c4df16ecf584f895e1521e7f31baa3224da5"
location: "Section 4.3.1, pp. 229-230 (PDF pp. 21-22); restated in Section 7 and Table 3, p. 245"
---

# Partial Coalitions on Symmetric Strategies — Jurca & Faltings (*JAIR* 34, 2009)

## Problem Statement (Verbatim)

Conjecture (*JAIR* **34**, 2009, §4.3.1, p. 230 / PDF p. 22):

> "Our numerical simulation show that the optimization problem defined above always accepts a solution. We therefore conjecture that it is always possible to design incentive-compatible, collusion resistant rewards under the restrictions discussed in this section. A formal proof of this result remains for future work."

Model (§2, pp. 212–215; §3, p. 216; §4.3.1, pp. 229–230): $N$ agents observe conditionally i.i.d. binary signals $o_i \in \{0, 1\}$ given a hidden type $\theta \in \Theta$ drawn from a common prior $\Pr[\theta]$ with distinct conditional probabilities $\Pr[1|\theta]$. A subset of $N_{\mathrm{col}} < N$ agents may collude on symmetric pure strategies without side-payments, while the remaining $\bar{N} = N - N_{\mathrm{col}} \ge 1$ agents report honestly. A payment mechanism $\tau : \{0, 1\} \times \{0, \dots, N-1\} \to \mathbb{R}_{\ge 0}$ must satisfy the two incentive-compatibility (IC) constraints with margin $\Lambda > 0$:
$$\sum_{n=0}^{N-1} \Pr[n \mid 0]\bigl(\tau(0, n) - \tau(1, n)\bigr) \ge \Lambda, \qquad \sum_{n=0}^{N-1} \Pr[n \mid 1]\bigl(\tau(1, n) - \tau(0, n)\bigr) \ge \Lambda,$$
together with the three disjunctive constraints eliminating the symmetric lying Nash equilibria $s^{\mathrm{pos}}$, $s^{\mathrm{neg}}$, and $s^{\mathrm{lie}}$ (the displayed optimization problem on p. 230; the two IC upper limits are printed $N$ for $N-1$, and the second Pareto bullet repeats $s^{\mathrm{pos}}$ for $s^{\mathrm{neg}}$). Section 7 and Table 3 (p. 245) likewise assert that under these assumptions *"payments always exist such that honest reporting can be made the unique NE."*

## Result Summary

**Disproved.** Full self-contained proof in `COUNTEREXAMPLE.md`:

- **Theorem (Infeasibility at $N = 3$, $N_{\mathrm{col}} = 2$):** Take $N = 3$, $N_{\mathrm{col}} = 2$ ($\bar{N} = 1$), any $\Lambda > 0$, and *any* symmetric finite-type signal distribution $(\Theta, \Pr)$ with non-constant $\Pr[1|\theta]$ on its support—for example, the non-degenerate two-type instance $\Theta = \{\theta_0, \theta_1\}$, $\Pr[\theta_0] = \Pr[\theta_1] = \frac{1}{2}$, $\Pr[1|\theta_0] = \frac{1}{10}$, $\Pr[1|\theta_1] = \frac{9}{10}$ (every probability strictly in $(0, 1)$). Then the displayed §4.3.1 Unique-NE optimization problem is **strictly infeasible**, even if:
  - the $s^{\mathrm{lie}}$ constraint is dropped completely (so the proof is independent of whether the joint probability is factored as $\bar{\Pr}[n|o_i]\hat{\Pr}[x|o_i]$ or computed exactly via $\sum_\theta \Pr[\theta|o_i]\bar{\Pr}[n|\theta]\hat{\Pr}[x|\theta]$),
  - non-negativity $\tau \ge 0$ is dropped completely (working directly with $d_n = \tau(1, n) - \tau(0, n) \in \mathbb{R}$), and
  - strict $< 0$ in the deviation constraints is weakened to $\le 0$ (assuming $b > 0$, i.e., some type in the support has $0 < \Pr[1|\theta] < 1$; or $\Lambda$ is relaxed to $0$ while keeping strict $< 0$).
- Consequently, for *every* incentive-compatible mechanism $\tau$ (with $\Lambda > 0$) on this non-degenerate instance ($b > 0$), **at least one of $s^{\mathrm{pos}}$ or $s^{\mathrm{neg}}$ is a strict Nash equilibrium** for the coalition of $2$ colluders (strictly discouraging deviation under both observations $o_i \in \{0, 1\}$).
- **Exact mechanism:** For any symmetric distribution, the involution $\theta \mapsto \iota(\theta)$ yields $p_1 = 2 p_2$, hence $\bar{\Pr}[0|0] = p_0 + p_2$, $\bar{\Pr}[1|0] = p_1$, and $p_0 - p_2 = \mathbb{E}[(1 - 2\Pr[1|\theta])^2] > 0$. Each of the $4$ disjunctive branches $(o_1, o_2) \in \{0, 1\}^2$ for $(s^{\mathrm{pos}}, s^{\mathrm{neg}})$ collapses to an explicit positive-multiplier linear contradiction (Farkas certificate); for $q = \frac{1}{10}$, integer multipliers $(73, 9, 64)$, $(9, 73, 64)$, $(9, 9, 32, 32)$, and $(41, 41, 32, 32)$ yield $0 > 82\Lambda$ or $0 > 18\Lambda$.
- **Why random simulations missed it:** Perturbing the prior off the symmetric hyperplane (e.g., $\Pr[\theta_0] = \frac{51}{100}$) restores feasibility for $N = 3, N_{\mathrm{col}} = 2$, and increasing $N$ to $4$ ($N_{\mathrm{col}} = 3$) restores feasibility for the symmetric $q = \frac{1}{10}$ instance via $d = (-1, 1, -1, 1)$.

## Verification

Pure-integer, zero-float verifier (`verify.py`, AST-audited to forbid floats, complex numbers, `/`, `//`, `%`, `**`, `pow`, shifts, and bitwise ops):

```text
Command: .venv/bin/python -B -W error -u targets/jurca-jair2621-partial-sym-collusion/verify.py
Exit code: 0
JURCA2621_OK two_type=24 multi_type=10 concrete_q10=4 or_pareto=1 boundary=2 ast_nodes=4125
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This disproof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or another proof assistant.
- The counterexample refutes the **Unique-NE** optimization problem displayed in §4.3.1 (p. 230), the corresponding summary claim in §7 and Table 3 (p. 245), and a fortiori any conjunction (*"AND"*) reading of the Pareto-optimal modification on p. 230 requiring unique NE *and* payoffs strictly below $E[V(\bar{s}_i, \bar{s}_{-i})]$.
- Under the weaker **OR-Pareto** relaxation (allowing a lying NE provided its payoff is strictly below $E[V(\bar{s}_i, \bar{s}_{-i})]$, analogous to eq. (10) in §4.2.2 and (12)–(13) in §4.4.1), this counterexample does **not** refute feasibility: `COUNTEREXAMPLE.md` gives an explicit witness $\tau(0, \cdot) = (10, 5, 0)$, $\tau(1, \cdot) = (0, 0, 20)$ for $q = \frac{1}{10}$ that satisfies IC ($\Lambda = 1$), eliminates $s^{\mathrm{pos}}$ and $s^{\mathrm{lie}}$, and makes $s^{\mathrm{neg}}$ strictly interim- and ex-ante-dominated by honest reporting.
- We do **not** claim infeasibility for $N \ge 4$ or for generic (non-symmetric) priors at $N = 3, N_{\mathrm{col}} = 2$ (both are observed feasible on concrete instances documented in `COUNTEREXAMPLE.md` and `verify.py`).
- Regarding the minimum number of agents: §3 (p. 218) assumes $N > 2$ (allowing $N = 3, N_{\mathrm{col}} = 2$, whereas §2's running example uses $N = 2$). Proposition 4.1 (§4.1.1, p. 221) and Proposition 4.2 (p. 222) require $N \ge 4$ specifically for *full* coalitions ($N_{\mathrm{col}} = N$), and the introduction (p. 212) informally remarks *"at least 4 reference reports"*; Proposition 4.1's proof ($n_1 \neq 0, n_1 < n_2, n_2 \neq N - 1$) applies to full coalitions rather than partial coalitions ($N_{\mathrm{col}} < N$), and §4.3.1 omits any $N \ge 4$ constraint (though a reader who carries over Prop. 4.1's $N \ge 4$ or p. 212's remark to §4.3.1 would exclude $N = 3$; note also §4.4.1 treats $N = 4$ for asymmetric coalitions and §4.4.2 requires $N_{\mathrm{col}} \le N/2$ for dominant strategies).
- The `verify.py` script checks finite exact-integer instances and Farkas certificates; it is a sanity check and does not replace the general proof in `COUNTEREXAMPLE.md`.
