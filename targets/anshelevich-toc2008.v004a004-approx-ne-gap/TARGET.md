---
slug: anshelevich-toc2008.v004a004-approx-ne-gap
title: "Does there exist a (1+eps)-approximate pure Nash equilibrium costing (1+eps)*OPT (or 2*OPT) in general connection games?"
source: "Elliot Anshelevich, Anirban Dasgupta, Éva Tardos, and Tom Wexler, Near-Optimal Network Design with Selfish Agents, Theory of Computing 4(4), 2008, pp. 77–109, §6, pp. 104–105 (doi:10.4086/toc.2008.v004a004)"
status: reported
outcome: disproved
owner: scout-2
updated: "2026-12-26T18:14:05Z"
doi: "10.4086/toc.2008.v004a004"
vor_url: "https://theoryofcomputing.org/articles/v004a004/"
vor_pdf_url: "https://theoryofcomputing.org/articles/v004a004/v004a004.pdf"
vor_pdf_sha256: "b84e1690af30cee95ed479dd74dd08a5e135d77fe1a3941897e0481e54ccd88f"
license: "ToC Open Access (authors retain copyright; use permitted with attribution)"
identifiers: ["doi:10.4086/toc.2008.v004a004", "toc:v004a004", "doi:10.1145/780542.780617"]
---

# Target: Does There Exist a $(1+\varepsilon)$-Approximate Pure Nash Equilibrium of Cost $(1+\varepsilon)\cdot\mathrm{OPT}$ (or $2\cdot\mathrm{OPT}$) in General Connection Games?

## Problem Statement (Verbatim from Source)

From Elliot Anshelevich, Anirban Dasgupta, Éva Tardos, and Tom Wexler, *"Near-Optimal Network Design with Selfish Agents"*, *Theory of Computing*, Volume **4** (4), 2008, pp. 77–109, §6 ("Conclusion and summary of results"), pp. 104–105 (PDF pp. 28–29):

> "Notice that while in the general multi-source case we have shown the existence of a 3-approximate equilibrium on any optimal network, and a lower bound of 1.5 for this approximation, most of the bicriteria-approximation space remains unexplored. For example, it is still possible that there exists a $(1 + \varepsilon)$-approximate Nash equilibrium that costs $(1 + \varepsilon)$ times the optimal centralized solution. Moreover, it is also possible that there exists a $(1 + \varepsilon)$-approximate Nash equilibrium that costs $2 \cdot \mathrm{OPT}$ and can be found in polynomial time."

Model (verbatim definitions from §2, p. 81): an undirected graph $G = (V, E)$ with nonnegative edge costs $c(e)$, $N$ players each with a terminal set to connect, strategies $p_i : E \to \mathbb{R}_{\ge 0}$, bought graph $G_p = \{e \in E : \sum_i p_i(e) \ge c(e)\}$, infinite penalty if a player's terminals are disconnected in $G_p$, otherwise cost $\sum_{e \in E} p_i(e)$. A $(1 + \varepsilon)$-approximate (pure) Nash equilibrium satisfies that no player $i$ can decrease his total payment by more than a factor of $1 + \varepsilon$ by changing $p_i$ to another payment function $p'_i$ (leaving $p_j$ fixed for $j \ne i$).

## Result

**Disproved (`COUNTEREXAMPLE.md`).** For every integer $N \ge 2$, consider the unit-cost even cycle $C_{2N}$ with $N$ players connecting antipodal vertex pairs $\{i, i + N\}$ ($0 \le i \le N - 1$). We prove:

1. **Exact optimal network cost:** Every feasible bought subgraph $G_p$ is either a $(2N-1)$-edge path (cost $2N - 1 = \mathrm{OPT}$) or the entire cycle $C_{2N}$ (cost $2N$).
2. **Exact stability threshold over ALL feasible payment profiles (arbitrary cost $\alpha \ge 1$):**
   - If $|E(G_p)| = 2N$, then every $\beta$-approximate pure Nash equilibrium satisfies $\beta \ge 2$.
   - If $|E(G_p)| = 2N - 1$, then every $\beta$-approximate pure Nash equilibrium satisfies $\beta \ge \frac{4N - 2}{3N - 1}$.
   - Hence **no** $\beta$-approximate pure Nash equilibrium of **any** cost exists on $C_{2N}$ for any $\beta < \frac{4N - 2}{3N - 1}$ (already $6/5 = 1.2$ at $N = 2$, and tending to $4/3$ as $N \to \infty$).
3. **Exact tightness:** For every $N \ge 2$, an explicit closed-form payment profile on $C_{2N} \setminus \{e_{2N-1}\}$ achieves total cost $2N - 1 = \mathrm{OPT}$ and exact equilibrium approximation factor $\beta_N = \frac{4N - 2}{3N - 1}$.

Consequently, for every $\varepsilon \in [0, 1/3)$ and **every** cost factor $\alpha \ge 1$ (including $\alpha = 1 + \varepsilon$, $\alpha = 2$, and $\alpha = \infty$), there exists a unit-cost general connection game instance $C_{2N}$ admitting **no** $(1 + \varepsilon)$-approximate pure Nash equilibrium of cost at most $\alpha \cdot \mathrm{OPT}$. This refutes both open possibilities stated in §6 p. 105.

## Verification

Command: `.venv/bin/python -B -W error -u targets/anshelevich-toc2008.v004a004-approx-ne-gap/verify.py`

```text
CYCLE_OPT_OK N_tested=2..6 total_subsets_checked=5456
LOWER_BOUND_ALGEBRA_OK N_tested=2..25
TIGHT_PROFILE_OK N_tested=2..25 edge_checks=648 player_checks=324
ALL_CHECKS_PASSED
```

Exit status: `0` (zero imports, strictly pure integer `+`, `-`, `*`).

## Scope and Non-Claims

- This disproof is **not externally peer-reviewed and not formalized in Lean 4**.
- It applies to **pure-strategy** $\beta$-approximate Nash equilibria in the general (multi-source) arbitrary-cost-sharing connection game of §2 (p. 81), with nonnegative player payments $p_i(e) \ge 0$. It makes no claim for mixed Nash equilibria or for the single-source connection game (where exact pure Nash equilibria always exist on optimal trees).
- It refutes $(\beta, \alpha)$ guarantees for all $\beta < 4/3$ and all $\alpha \ge 1$ (in particular, both $(1+\varepsilon, 1+\varepsilon)$ and $(1+\varepsilon, 2)$ for all $0 \le \varepsilon < 1/3$). It does **not** close the remaining gap between the unconstrained lower bound $\beta \ge 4/3$ and the upper bound $\beta \le 3$ (at $\alpha = 1$), nor between $\beta = 4/3$ and $\beta = 3/2$ on optimal networks (nor the computational gap up to $4.65 + \varepsilon$ at $\alpha = 2$).
- `verify.py` exhaustively checks feasibility of all edge subsets of $C_{2N}$ for $N = 2..6$, verifies the exact algebraic lower-bound identities for $N = 2..25$, and verifies edge coverage, nonnegativity, exact player payments, exact best-deviation costs (via every simple path), and exact ratio $\frac{4N-2}{3N-1}$ of the closed-form tight payment profile for $N = 2..25$.
