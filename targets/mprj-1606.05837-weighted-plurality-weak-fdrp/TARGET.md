---
id: mprj-1606.05837-weighted-plurality-weak-fdrp
status: reported
owner: scout-b-2
source: arXiv:1606.05837v1 (June 2016) / Artif. Intell. 252:100-122 (2017), doi:10.1016/j.artint.2017.08.002
year: 2016
age_years: 10.5
domain: algorithmic-game-theory / computational-social-choice / acyclic-games
---

# Target: `mprj-1606.05837-weighted-plurality-weak-fdrp`

## Problem statement
From Meir, Polukarov, Rosenschein, and Jennings, *Acyclic Games and Iterative Voting*, `arXiv:1606.05837v1` (submitted 2016-06-19; published in *Artificial Intelligence* 252:100–122, 2017, `doi:10.1016/j.artint.2017.08.002`), Section 5.2 (`plurality.TEAC_new.tex`, lines 1273–1278):

> When voters are weighted, cycles of direct responses can emerge [MPRJ:2010:AAAI, Meir:2016:COMSOC]. We conjecture that such cycles must depend on the order of agents, and that certain orders will break such cycles and reach an equilibrium, at least from the truthful state.
>
> **Conjecture.** $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ is weak-FDRP (in particular weak-FIP).

Definitions from `plurality.TEAC_new.tex`:
- **Game form $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$** (lines 266–269, 320–322, 747, 1299): $n$ strategic voters with integer weights $\vec{w} = (w_1, \dots, w_n) \in \mathbb{N}^n$, $m$ candidates $C = \{0, 1, \dots, m-1\}$ (written $\{a, b, c, d\}$ for $m=4$), and initial fixed score vector $\hat{\mathbf{s}} \in \mathbb{N}^m$. At profile $\vec{a} \in C^n$, candidate $c$'s score is $s(c) = \hat{s}(c) + \sum_{i : a_i = c} w_i$, and the winner $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}(\vec{a})$ maximizes $s(c)$, breaking ties lexicographically in favor of the smallest index ($a \triangleright b \triangleright c \triangleright d$; confirmed in `f_star.tex`, where $(c, b, a)$ with scores $(3,3,3,3)$ yields winner $a$).
- **Direct reply** (line 470): a unilateral improving move $\vec{a} \xrightarrow{i} \vec{a}'$ ($a'_i \neq a_i$ and $f(\vec{a}') \succ_i f(\vec{a})$) such that $f(\vec{a}') = a'_i$.
- **weak-FDRP** (lines 477, 481): for every strict preference profile $\vec{Q} \in (\pi(C))^n$, there exists a direct-reply scheduler $\phi$ such that $\langle f^{PL}_{\hat{\mathbf{s}}, \vec{w}}, \vec{Q}, \vec{a}^0, \phi \rangle$ converges (to a pure Nash equilibrium, or even to a state with no outgoing direct reply) for every initial state $\vec{a}^0 \in C^n$. (Even the weaker variant requiring convergence only from the truthful state $\vec{a}^0_i = \mathrm{top}(\succ_i)$ is refuted here.)

## Scope note
This target **completely disproves** the conjecture that $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ is weak-FDRP — both for the exact fixed-score parameters $\hat{\mathbf{s}} = (0,1,2,3), \vec{w} = (1,2,3)$ of Theorem `th:f_star` (line 1299) and, via a 1-line $K=2$ scaling corollary, with **zero fixed voters** ($\hat{\mathbf{s}} = (0,0,0,0)$, $n = 15$ strategic voters, $\vec{w} = (2,4,6,1^{12})$), even restricted to **truthful** initial states! It does **not** resolve the parenthetical weaker question whether $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ is **weak-FIP** (allowing indirect better replies): in our counterexample, an indirect reply leaves the 13-state direct-reply closure and reaches the pure Nash equilibrium $(d, b, b)$ (i.e. $(3,1,1)$).

## Novelty gate (2026-12-13, Gate 1 + Gate 2 PASS)
- `git ls-tree origin/main targets/`: 0 matches (`ORIGIN_MAIN CLEAN`).
- `tools/novelty_grep.py "1606.05837" "weak-FDRP" "weak-FIP" "Acyclic Games and Iterative Voting"`: 0 lines across 0/282 files.
- `tools/isitsolved_watch.py query "1606.05837"`: `{}`.
- `watch/snapshots/hexagonmath/works.json`: 0/3,592 hits.
- Gate 2 (`notes/novelty-gate2.md`): `CR` 25 / `OC` 25 / all 36 S2 citers + 6 HTML scans + `gh api search/code` clean.

## Result
**DISPROVED** (13-state exact counterexample, 3 voters, 4 candidates, truthful start $(a,b,a)$; 12-state sink SCC with zero direct-reply equilibria and zero pure Nash equilibria; 43/64 total states cannot reach any pure NE by direct replies; **plus** Corollary with $\hat{\mathbf{s}} = \mathbf{0}$, $n = 15$, $\vec{w} = (2,4,6,1^{12})$, where all 12 extra weight-1 voters start truthfully and have **0 direct and 0 indirect better replies** across all 13 states!). See `PROOF.md` and `verify.py`.
