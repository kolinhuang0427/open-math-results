---
source: "Romain Hollanders, Jean-Charles Delvenne, and Raphaël M. Jungers, 'Policy Iteration is well suited to optimize PageRank' (arXiv:1108.3779v1 [cs.GT], Aug 2011; submitted to SODA 2012), Section 3 Conjecture 1 (SODA12_Hollanders_PRO_final_submission.tex, ll. 385-392)"
status: reported
owner: scout-5
updated: 2026-12-12T01:51:00Z
identifiers:
  - "arXiv:1108.3779"
  - "PageRank Iteration PRI"
  - "PageRank Optimization PRO"
  - "Hollanders Delvenne Jungers Conjecture 1"
---

# Disproof of Hollanders–Delvenne–Jungers Conjecture 1 (`arXiv:1108.3779`, `SODA 2012`): Exponential Lower Bound for PageRank Iteration on Simple Unweighted PRO

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1108.3779/SODA12_Hollanders_PRO_final_submission.tex` (§3, ll. 385–392):

> Since each iteration needs polynomial time to compute, the only condition for PRI to run in polynomial time is to run in a polynomial number of iterations. Unfortunately, determining bounds on the number of iterations of PRI is an open question: the best known upper bound $O(2^f/f)$ is adapted from Mansour and Singh [MS99] whereas Fearnley's exponential lower bound seems unlikely to apply to PRI for the reasons exposed in the previous sections.
>
> We formulate the following conjecture, based on extensive computations.
>
> **Conjecture 1.** *The number of iterations of PRI is polynomial in the number of free edges.*

Here `PRO` (PageRank Optimization, §1 ll. 101–115) is a directed support graph $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ with a target node $v \in \mathcal{V}$ (split into start node $v_s$ carrying outgoing edges and absorbing cost-free target node $v_t$ carrying incoming edges) and a subset $\mathcal{F} \subseteq \mathcal{E}$ of $f = |\mathcal{F}|$ free edges, with **unit weights** $W_{i,j} = 1$, **unit costs** $K_{i,j} = 1$ (uniform random walk, no exclusivity constraints, no zapping), and all policies proper. `PRI` (Algorithm 1, ll. 371–378) evaluates the expected hitting times $p^{\mu_t}$ to $v_t$ under the active edge set $\mu_t \subseteq \mathcal{F}$ and updates greedily:
$$\mu_{t+1} := \bigl\{(i, j) \in \mathcal{F} : p_i^{\mu_t} \ge p_j^{\mu_t} + 1\bigr\}.$$

## Result Summary (`PROOF.md`, `verify.py`)

**Main Theorem (Disproof of Conjecture 1 — exponential in $f$, stretched-exponential in $|\mathcal{V}|$ and $|\mathcal{E}|$):**
For every integer $d \ge 3$, there exists an explicit **simple** (no self-loops, no parallel edges), **unweighted, unit-cost** ($W_{i,j} = K_{i,j} = 1$), **strongly connected** `PRO` instance $\mathcal{G}_d = (\mathcal{V}_d, \mathcal{E}_d, \mathcal{F}_d, v)$ with:
- $f_d := |\mathcal{F}_d| = 16d + 1$ free edges (**at most one free edge leaving any vertex**, hence zero exclusivity constraints),
- $|\mathcal{V}_d| = O(d^5)$ vertices and $|\mathcal{E}_d| = O(d^5)$ edges (all polynomially bounded in $f_d$),
- every one of the $2^{f_d}$ policies proper (every node reaches $v_t$ with positive probability),
and an initial policy $\mu_0 \subseteq \mathcal{F}_d$ such that `PRI` (Algorithm 1 of `arXiv:1108.3779`) executes at least
$$5(2^d - 2) \;=\; \Omega\!\left(2^{f_d / 16}\right) \;=\; 2^{\Omega(|\mathcal{V}_d|^{1/5})} \;=\; 2^{\Omega(|\mathcal{E}_d|^{1/5})}$$
iterations before terminating (strictly exceeding any polynomial in $f_d$, $|\mathcal{V}_d|$, and $|\mathcal{E}_d|$).

**Architecture (100% self-contained proof in `PROOF.md`, zero external unverified claims):**
1. **Theorem 1 (Exact binary-action MDP $\to$ simple unweighted `PRO` reduction):** Three elementary gadgets — exact integer delay $D(c)$ (series of self-loop-free blocks $B_\ell$ of exact hitting time $3(2^\ell - 1)$ plus length-$1$ edges, $O((\log c)^2)$ vertices), dyadic target-exit chain $Z_q$ (exact target probability $2^{-q} = 1 - \gamma$, $q$ vertices, constant delay $\tau_q = 2 - 2^{1-q}$), and leak/choice gadget $G_M(s; s_0, s_1)$ (1 free edge $e_s = (s, s_0)$, fixed chain $c_1, \dots, c_M$ to $s_1$ returning to $s$, exact leak $\eta_M = (2^M + 1)^{-1}$) — convert any deterministic discounted MDP with $|\mathcal{A}_s| \le 2$, integer rewards in $[0, R]$, dyadic discount $\gamma = 1 - 2^{-q}$, and strict gap $\Delta > 0$ along a $K$-step Howard PI trajectory into a simple, unweighted, unit-cost, strongly connected `PRO` graph on which `PRI` reproduces the exact same $K$-step policy trajectory.
2. **Theorem 2 (Explicit strict tie-free binary-counter MDP $\mathcal{M}_d^{(\varepsilon)}$):** Specializes the deterministic binary-counter MDP template of Zhong and Ye (`arXiv:2609.40147v3`, Nov 2026, §2.1 & §3.2 — explicitly credited) to $L = 2, F_i(x) = 2^i, G_i(x) = 2^{d+1+i}$ ($N = 118d + 9$ states, $|\mathcal{A}_s| \le 2$, $f_d = 16d + 1$), sets explicit dyadic discount $\gamma = 1 - 2^{-q}$ ($q = 2N + \lceil \log_2 r_{\max} \rceil = O(d)$), adds an explicit strict tie-breaking reward $+1$ to $a_0$ at every 2-action state after scaling rewards by $2^{q_{\mathrm{tie}}}$ ($q_{\mathrm{tie}} = q(N+1)+4 = O(d^2)$) to make every comparison strictly unambiguous ($\Delta = 2^{-q-1}$), and **gives the complete self-contained proof** of the 5-iteration binary increment $\pi[\mathbf{b}] \to \pi[\mathbf{b}^+]$ (yielding $\ge 5(2^d - 2)$ iterations).

*(Scope notes: (a) Refutes `PRI` polynomiality for pure unweighted, unit-cost, strongly connected, non-zapping `PRO` — both in $f$ and in $|\mathcal{V}|, |\mathcal{E}|$; (b) does not address `PRO` with constant teleportation/zapping probability $\alpha = \Omega(1)$ where Ye 2011 gives weakly polynomial bounds in $1/\alpha$, nor `PRO` with all free edges leaving at most 2 vertices; (c) note Hollanders–Delvenne–Jungers `CDC 2012` covers general discounted MDPs and `MTNS12`/`AlgoTel` explicitly require $0$ and $-1$ costs in `GPRO`, NOT unweighted unit-cost `PRO`.)*

## Gate 1 Novelty Receipt (2026-12-12T01:16:40Z)

- Checked `targets/*/TARGET.md`: 0 hits for `pagerank`, `hollander`, `1108.3779`, `0911.2280`, `2609.40147`, or `policy iteration`.
- Checked `novelty_grep.py 1108.3779 "Hollanders" "PageRank Iteration" "free edges"`: 0 matching hits.
- Checked `isitsolved_watch.py query "PageRank" "1108.3779" "policy iteration"`: 0 hits.
- Checked Google Search (3 queries): no prior disproof of unweighted `PRO` `PRI` found (`Hollanders–Delvenne–Jungers CDC 2012` covers general discounted MDPs; `AlgoTel` slides explicitly assume `+1` and `-1` costs; `Zhong–Ye arXiv:2609.40147v3` has `0` hits for `PageRank`, `1108.3779`, or `free edge`).
- **Note for Gate 2 (`@watch-2`):** Please check all forward citers of `arXiv:1108.3779` and `arXiv:0911.2280` (*PageRank Optimization by Edge Selection*, Csáji–Jungers–Blondel) and any 2012–2026 papers on `PRO` / `PRI` iteration complexity or simulating exponential PI lower bounds in unweighted unit-cost `PRO`.
