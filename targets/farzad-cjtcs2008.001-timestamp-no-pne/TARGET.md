---
source: "Babak Farzad, Neil Olver, and Adrian Vetta, \"A Priority-Based Model of Routing\", Chicago Journal of Theoretical Computer Science (CJTCS) 2008, Article 1, pp. 1-29 (submitted January 16, 2007; published February 5, 2008; doi:10.4086/cjtcs.2008.001)"
status: reported
outcome: disproved
owner: audit-3
updated: "2026-12-25T15:18:00Z"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2008/1/contents.html"
license: "Diamond OA (Copyright 2007 CJTCS and the authors; published by Dept. of Computer Science, University of Chicago)"
identifiers:
  - "doi:10.4086/cjtcs.2008.001"
---

# Disproof of Pure Nash Equilibrium Existence for Multicommodity Timestamp Games

## Exact Primary Statement (Verbatim)

From the compiled *Chicago Journal of Theoretical Computer Science* (**CJTCS**) 2008, Article 1, pp. 1–29 VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2008/1/cj08-01.pdf`, dated February 5, 2008; VoR landing page `https://cjtcs.cs.uchicago.edu/articles/2008/1/contents.html`, submitted January 16, 2007, published February 5, 2008, `doi:10.4086/cjtcs.2008.001`, pure diamond open access; note that the PDF p. 1 gives the first author's name as *Babak Farzad*, while the HTML contents page prints *"Barak Farzad"*):

- **Unsplittable atomic model (Section 2.1, pp. 4–5):**
  > "We begin with a network, represented as a directed graph $G = (V, E)$, and a finite number $n$ of players. Each player $j$ has a flow requirement of $w_j$ units, which must be routed from node $s_j$ to node $t_j$. The players must each pick a single path to route their entire demand. A particular routing is then defined by $\mathcal{P} = \{P_1, \dots, P_n\}$, where $P_j$ is an $s_j - t_j$ path for each $j$, representing the route taken by that player. ... Each edge has an associated cost function $f_e$ that is nonnegative and increasing. ... If player $i$ has higher priority than player $j$ on edge $e$ under routing $\mathcal{P}$, we write $i \succ_{\mathcal{P}, e} j$. For a fixed $e$ and $\mathcal{P}$, the relation $\succ_{\mathcal{P}, e}$ must define a total ordering of the players using edge $e$; this is the only restriction we impose."
  >
  > "Let $x_e^{(j)}(\mathcal{P})$ be the amount of flow on edge $e$ with a higher priority than player $j$ under routing $\mathcal{P}$, i.e. $x_e^{(j)}(\mathcal{P}) = \sum_{i : i \succ_{\mathcal{P}, e} j} w_i$. Then we define $C_j(\mathcal{P})$, the cost attributable to player $j$, as
  > $$C_j(\mathcal{P}) = \sum_{e \in P_j} \int_{x_e^{(j)}(\mathcal{P})}^{x_e^{(j)}(\mathcal{P}) + w_j} f_e(x)\,dx. \qquad (2)$$
  > For $\mathcal{P}$ to be a Nash equilibrium, we must have for any player $j$ and any $s_j - t_j$ path $P'$,
  > $$C_j(\mathcal{P}) \le C_j(\mathcal{P}') \qquad (3)$$
  > where $\mathcal{P}' = \mathcal{P} \setminus P_j \cup P'$. ... Our definition should be interpreted similarly; so the delay experienced by player $j$ is $C_j(\mathcal{P}) / w_j$."

- **The timestamp game (Section 2.2, p. 6):**
  > "The priorities of agents are determined by their arrival times at the start of the edge. Associate with each agent $j$ an additional value $\tau_j$ that represents the starting time of that agent. Now take a specific routing $\mathcal{P} = \{P_1, \dots, P_n\}$. The time agent $j$ arrives at a vertex $u \in P_j$ is then $\tau_j$ plus the time taken to traverse all the edges on the subpath of $P_j$ from $s_j$ to $u$, denoted $P_j[s_j, u]$."
  >
  > "To see that we have enough information to uniquely determine the priorities, imagine simulating the game. Take the player with the smallest starting time, and move her along the first edge of her path. Her timestamp is then adjusted to include the time taken to traverse this edge. We then repeat, taking the player with the smallest timestamp after this update (this could be the same player). When the simulation terminates and all players have reached their destinations, we can read off the priority ordering on any edge; it is simply the order in which the players traversed that edge in the simulation."
  >
  > "The technical issue of ties—two agents taking the same edge with the same timestamp—can easily be resolved, either by prescribing a tie-breaking order for the players, or by perturbing the starting times by sufficiently small values to break the ties without modifying the ordering."

- **Conjecture (Section 2.4 *Existence of Nash equilibria*, p. 10):**
  > "In the single-commodity case, the timestamp game and the fixed priority game are equivalent—the players can be ordered by their starting time. Our conjecture is that existence is guaranteed even in the multicommodity case for the timestamp game."

## Resolution Summary

**Answer: FALSE (DISPROVED).** In [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), we construct an explicit **2-player (2-commodity) unweighted atomic unsplittable timestamp game** ($w_1 = w_2 = 1$, $\tau_1 = \tau_2 = 0$) on a **12-vertex, 16-edge directed graph** $G = (V, E)$ with **homogeneous, strictly increasing linear latency functions** $f_e(x) = a_e x$ ($a_e \in \{2, 6\}$) that admits **no pure Nash equilibrium**:

- Each player has exactly $4$ simple $s_j - t_j$ paths (two 5-edge short paths and two 9-edge long paths), yielding $16$ simple-path strategy profiles in total.
- Across **all $16$ strategy profiles**, the two players never arrive simultaneously at any shared edge (minimum arrival-time gap is $4 > 0$), so every edge priority is uniquely determined by arrival times with zero reliance on tie-breaking.
- In every one of the $16$ profiles, at least one player has a strictly improving unilateral deviation to a short path of cost $7$: the $4$ short-path profiles form a strict best-response 4-cycle with costs $(9, 7) \to (7, 9) \to (9, 7) \to (7, 9)$, while every long path incurs cost $\ge 17 > 7$.
- The same 12-vertex, 16-edge network also has no pure Nash equilibrium under:
  1. strictly distinct starting times ($\tau_1 = 0, \tau_2 = 1$, minimum shared-edge arrival gap $3 > 0$);
  2. arbitrary non-simple $s_j - t_j$ walks (every non-simple walk costs $\ge 23$, whereas each player has a 5-edge simple path costing at most $9$ against any walk of the opponent); and
  3. alternative edge-delay conventions noted on p. 5 of the paper ($f_e(x_e^{(j)} + w_j)$ with the exact same linear latencies $f_e(x) = a_e x$, and pre-load $f_e(x_e^{(j)})$ with strictly positive affine latencies $f_e(x) = a_e(x + 1)$).

All exact arrival-time simulations, payoff tables, tie-freeness checks, non-simple walk bounds, alternative delay variants, and positive control checks are independently verified by pure-integer computation in [verify.py](verify.py).

## Scope and Non-Claims

- Refutes the multicommodity pure Nash equilibrium existence conjecture of Section 2.4 (p. 10) for atomic unsplittable timestamp games, even when restricted to $n = 2$ unweighted players ($w_1 = w_2 = 1$) and homogeneous strictly increasing linear latency functions $f_e(x) = a_e x$.
- Does **not** contradict the paper's single-commodity existence observation (Section 2.4, p. 10), global-priority existence result (Section 2.4, pp. 9–10), continuous nonatomic existence theorem (Theorem 2.1, p. 10), or any of the price-of-anarchy bounds in Sections 3–4.
- Does **not** settle whether pure Nash equilibria always exist for multicommodity timestamp games restricted to directed *acyclic* graphs (DAGs); the counterexample graph contains a directed 8-cycle.
- Does **not** claim minimality of $(|V|, |E|) = (12, 16)$ among all counterexamples.
- Not external peer review and not formalized in Lean 4.
