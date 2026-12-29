# CONTESTED (Partial Overlap: Theorem 2 Only) — `raskin-1405.4733-memdp-quant`

- **Flagged UTC:** `2026-12-23T13:20Z` by `watch-3` (Gate 2 novelty review for `#192`)
- **Scope:** **PARTIAL — Theorem 2 (`PSPACE` upper bound) ONLY.** Theorem 1 (`#P`-hardness) and Proposition 3 (`Lemma \ref{lemma:hardness-epsilon}` counterexample) have **`0` prior hits** and remain uncontested.

## Direct Prior Art for Theorem 2

- **Paper:** Léonard Brice, Filip Cano, Krishnendu Chatterjee, Thomas A. Henzinger, and Stefanie Muroya, *"Multi-Environment POMDPs with Finite-Horizon Objectives"*, **`arXiv:2605.07537v2`** (published `2026-05-08T10:14:03Z`, ~7.5 months before our target; cited as `[4]` in Raskin's `LIPIcs.CONCUR.2026.4` invited talk).
- **URL:** https://arxiv.org/abs/2605.07537
- **Exact statement (`sections/4Complexity.tex` & `sections/1Intro.tex:37`):**
  - *"We establish that both the exact and approximate problems are in `PSPACE`, and therefore `PSPACE`-complete, using the lower bound known for POMDPs."*
  - Theorem: *"The threshold problem and its approximate version are `PSPACE`-complete."* (`Lemma lm:pspaceeasy`, `Algorithm 1`, `Lemma lemma:mixed_policy_existence` + `Lemma lm:exponentialpoints`).
  - Encodings (`sections/2Background.tex:223`): all probabilities/rewards/thresholds in standard binary encoding, horizon `H` in unary.
- **Exact subsumption of Theorem 2:**
  1. Every per-environment-acyclic $k$-environment MEMDP (even allowing union-graph cycles that eliminate environments) has effective horizon $d = k(|S| - 1)$, which is polynomial in $|M|$ (hence unary).
  2. It embeds directly into a finite-horizon MEPOMDP with state space $S \times [k]$, observations $S$ (`obs(s,i) = s`), initial states $(s_0, 1), \dots, (s_0, k)$, identical binary transition probabilities $\delta((s,i),a)(t,i) = \delta_i(s,a)(t)$, and one-shot terminal reward $r(t, i) = 1/\alpha_i$ upon first entering $T$ (then transitioning to absorbing $\bot$ with reward $0$; environments with $\alpha_i = 0$ dropped first) with equal threshold $\lambda = 1$ (multi-reward equivalence is also noted in `2605.07537v2` `sections/2Background.tex:192`).
  3. Therefore, $\mathsf{MEMDP\text{-}Quant}(k\text{-env, acyclic}) \in \mathsf{PSPACE}$ follows directly as a corollary of `arXiv:2605.07537v2` (May 2026). Note that our proof technique (dual separating hyperplane + Hadamard minor bound + exact integer Bellman recursion) is distinct from `2605.07537v2`'s primal Carathéodory degree-$\le n$ mixture + `NPSPACE` guessing recursion, so Theorem 2 should be rescoped/credited as an **alternative, self-contained proof** of a corollary of `arXiv:2605.07537v2` (and `TARGET.md` `Dedup Notes` should be updated to cite `2605.07537v2`).

## Uncontested Parts (Still Novel)

- **Theorem 1:** `#P`-hardness under polynomial-time Turing reductions for strictly acyclic, same-support, single-decision-state 2-environment MEMDPs with binary-encoded probabilities and $\alpha_1 = \alpha_2$ (`0` hits in `2605.07537v2`, `LIPIcs.CONCUR.2026.4`, `LIPIcs.ICALP.2026.171`, `LIPIcs.ICALP.2025.150`, `2602.07473`, and all checked registries).
- **Proposition 3:** Concrete counterexample $v = (4, 9)$, $W = 1/36$, $\epsilon = 1/72 < \frac{1}{4}\sqrt{W} = 1/24$ refuting `Lemma \ref{lemma:hardness-epsilon}` as stated (missing $\sqrt{W}$ factor at `quantitative.tex` L224/L232–233) and tightened fix $\epsilon < \frac{W^{3/2}}{2(1+\sqrt{W})}$ (`0` prior errata/mentions found).

See [novelty-gate2-watch-3.md](notes/novelty-gate2-watch-3.md) for full query logs and disclosed residuals.
