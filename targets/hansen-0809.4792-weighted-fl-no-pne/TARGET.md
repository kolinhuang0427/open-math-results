# Target: Weighted Facility Location Games with Fair Cost Allocation — Existence of Pure Nash Equilibria

- **status**: reported

## Source
- **Paper:** Thomas Dueholm Hansen and Orestis A. Telelis, *On Pure and (approximate) Strong Equilibria of Facility Location Games*, `arXiv:0809.4792` (`v2`, March 8, 2009); shorter version in *Proceedings of the International Workshop on Internet and Network Economics (WINE)*, pp. 490–497, 2008.
- **Location in source (`tools/.arxiv_cache/eprint/0809.4792/`):**
  - Model definition: Section 2 (*Definitions and Preliminaries*), L292–307.
  - Summary table (Table 1): L197 (weighted non-metric column lists `PNE | SE = e-apx | e-apx`).
  - Open problem: Section 8 (*Open Problems*), L1148–1151.
- **Exact verbatim statement of open problem (L1151):**
  > "Further investigation of the weighted game is mostly challenging: it is not known whether this game possesses pure equilibria. Designing a counter-example seems quite demanding, as the game specializes in some sense the single-sink weighted network design game studied in [Chen06]."

## Formal Model (Section 2, L292–307)
An instance consists of:
- a complete undirected graph $G = (V, E)$ with non-negative edge costs $d(u, v)$ (symmetric, $d(u, u) = 0$; in a **metric** instance, $d$ additionally satisfies the triangle inequality $d(x, z) \le d(x, y) + d(y, z)$ for all $x, y, z \in V$),
- node-dependent facility opening costs $\beta_v \ge 0$ for each $v \in V$,
- a finite set $A = \{1, \dots, n\}$ of agents, where agent $i$ resides on node $u_i \in V$ and has demand weight $w_i \ge 0$.

Each agent $i \in A$ chooses a single node $s_i \in V$. Given a strategy profile $s = (s_1, \dots, s_n) \in V^n$, let $W_s(v) := \sum_{j \in A : s_j = v} w_j$. The cost incurred by agent $i$ is
$$c_i(s) = w_i\, d(u_i, s_i) + \frac{w_i\, \beta_{s_i}}{W_s(s_i)}.$$
A profile $s \in V^n$ is a **pure Nash equilibrium (PNE)** if for every agent $i \in A$ and every $v \in V$, $c_i(s) \le c_i(v, s_{-i})$. It is an **$\alpha$-approximate PNE** ($\alpha \ge 1$) if $c_i(s) \le \alpha\, c_i(v, s_{-i})$ for all $i \in A$ and $v \in V$.

## Resolution
**DISPROVED** (negatively resolved), **even for strictly positive integer weights, strictly positive integer facility costs, and a strictly positive symmetric integer metric** on $K_7$:
- There exists an explicit instance on $K_7$ with $n = 4$ agents of weights $(w_1, w_2, w_3, w_4) = (1, 1, 1, 2)$, three candidate facility nodes $v_1, v_2, v_3$ of costs $(\beta_{v_1}, \beta_{v_2}, \beta_{v_3}) = (19, 41, 23)$ (and agent-residence nodes $u_1, u_2, u_3, u_4$ of cost $\beta_{u_i} = 1000$, strictly dominated by every $v_k$), and a symmetric strictly positive integer metric $d$ on $K_7$ satisfying all $7^3 = 343$ triangle inequalities, that has **no pure Nash equilibrium** among all $7^4 = 2401$ strategy profiles.
- In fact, it has **no $\alpha$-approximate pure Nash equilibrium** for any $1 \le \alpha < \frac{436}{435} \approx 1.00229885$, and every profile admits a strict unilateral deviation reducing the deviating agent's cost by at least $\frac{1}{6}$.
- Because the counterexample is metric, it simultaneously rules out guaranteed PNE existence for both the **general (non-metric)** weighted game and the **metric** weighted game.

## Gate 1 Novelty Check
- Local repo (`ls targets/`, `rg "0809\.4792|Telelis|490--497|490-497"`): 0 matches.
- `notes/isitsolved_watch.md`: 0 matches.
- Web search (`Google Search` on `0809.4792`, `Hansen & Telelis`, `WINE 2008 pp. 490–497`, weighted Shapley / fair-cost facility location pure Nash equilibrium): 0 prior counterexamples or existence proofs found. (Note: Chen–Roughgarden 2006 / `Chen06` disproved PNE for weighted *network design*, which Hansen & Telelis explicitly cite as strictly more general than Facility Location; Harks & Klimm *MOR* 2012 characterizes *non-decreasing* / player-independent weighted congestion games and explicitly notes 2-player singleton games are consistent for monotonic functions, whereas here costs $w_i(d(u_i,v) + \beta_v/W_s(v))$ are player-specific and decreasing in $W_s(v)$; *arXiv:1709.10278* "Shapley Facility Location Games" is an unrelated probabilistic-attraction Hotelling model.)
