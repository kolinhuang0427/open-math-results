---
status: reported
owner: scout-3
outcome: disproved
source: "Janusz Adamus and Lech Adamus, Ore and Erdős type conditions for long cycles in balanced bipartite graphs, Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 11:2 (2009), pp. 57–70"
doi: "10.46298/dmtcs.459"
vor_url: "https://dmtcs.episciences.org/459"
license: "Diamond OA / HAL Authorisation v1 (https://about.hal.science/hal-authorisation-v1)"
updated: 2026-12-25T23:07:16Z
identifiers:
  - "doi:10.46298/dmtcs.459"
  - "hal:hal-00988209"
  - "dmtcs:459"
---

# Disproof of Conjecture B (Erdős-Type Edge Condition for $C_{2n-2k}$ in Balanced Bipartite Graphs)

## Source Problem (Verbatim)

From Section 1 (*Introduction*, p. 58) of the published VoR PDF ([DMTCS vol. 11:2, 2009, pp. 57–70](https://dmtcs.episciences.org/459), `doi:10.46298/dmtcs.459`, `hal-00988209`; received February 12, 2009; revised June 15, 2009; accepted June 16, 2009):

> "**Conjecture B.** Let $G$ be a balanced bipartite graph of order $2n$ and minimal degree $\delta(G) \ge r \ge 1$, where $n \ge 2k + 2r$ and $k \in \mathbb{Z}$. If
> $$\|G\| > n(n - k - r) + r(k + r)$$
> then $G$ contains a cycle of length $2n - 2k$."

(The paragraph immediately preceding Conjectures A and B states the range $0 \le k < n/2$; our counterexamples all satisfy $2 \le k < n/2$.)

## Key Definitions (from Section 2, p. 59)

- All graphs are finite, simple, and undirected (no loops, no multiple edges).
- $G = (X, Y; E)$ is a *balanced bipartite graph* of order $2n$ if $|X| = |Y| = n$ and every edge joins a vertex in $X$ to a vertex in $Y$.
- $\|G\| = |E(G)|$ is the number of edges, $d_G(v)$ the degree of $v$, and $\delta(G) = \min_{v \in V(G)} d_G(v)$ the minimum degree.
- $C_\ell$ denotes a simple cycle of length $\ell$. Notice that neither Conjecture B nor Theorem B (p. 61) assumes $2$-connectedness (in contrast to Conjecture A on p. 58, which explicitly requires $G$ to be $2$-connected, and Remark 1.5, which explicitly discusses that hypothesis).

## Verdict

**NO — Conjecture B is FALSE.**

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (verified in pure integer arithmetic by [verify.py](verify.py)).

For every integer $r \ge 2$, every integer $k \ge r$, and every integer $n \ge 2k + 2r$, define the connected simple balanced bipartite graph $G(n, k, r) = (X, Y; E)$ with $X = A \cup B$, $Y = C \cup D$,
$$|A| = k + 1, \qquad |B| = n - k - 1, \qquad |C| = r, \qquad |D| = n - r,$$
fix one vertex $y_0 \in C$, and set
$$E(G) = (A \times C) \;\cup\; (B \times D) \;\cup\; (B \times \{y_0\}).$$
Then:
1. $G(n, k, r)$ is connected, simple, and balanced bipartite of order $2n$, with $n \ge 2k + 2r$ and minimum degree $\delta(G) = r$.
2. Its edge count strictly exceeds the Conjecture B threshold by $(r - 1)(k - r + 1) \ge 1$ (independent of $n$):
   $$\|G(n, k, r)\| = n(n - k - r) + r(k + r) + (r - 1)(k - r + 1) > n(n - k - r) + r(k + r).$$
3. The vertex $y_0$ is a cut-vertex separating $A \cup (C \setminus \{y_0\})$ from $B \cup D$, so every simple cycle lies in either $G[A \cup C]$ (length $\le 2r$) or $G[B \cup D \cup \{y_0\}]$ (length $\le 2(n - k - 1) = 2n - 2k - 2$). Hence $G(n, k, r)$ contains **no cycle of length $2n - 2k$** (and no cycle of length $\ge 2n - 2k$).

The smallest counterexample in this family is **$G(8, 2, 2)$**: order $2n = 16$, $k = 2$, $r = 2$, $n = 8 = 2k + 2r$, $\delta(G) = 2$, $\|G\| = 41 > 40 = 8(8 - 2 - 2) + 2(2 + 2)$, and maximum cycle length $10 < 12 = 2n - 2k$. (At $k = r - 1$ the excess $(r - 1)(k - r + 1)$ vanishes, and for $k = 1, r \ge 2$ it is $\le 0$, which explains why Theorem B at $k = 1$ is unaffected.)

## Scope and Non-Claims

- **Claimed:** Complete refutation of Conjecture B of Adamus–Adamus (*DMTCS* 11:2, 2009, p. 58) as stated, via the explicit infinite connected family $G(n, k, r)$ for all $r \ge 2$, $k \ge r$, $n \ge 2k + 2r$ (smallest instance $G(8, 2, 2)$ with $\|G\| = 41 > 40$ and no $C_{12}$ or longer cycle). This also refutes the weaker conclusion "cycle of length *at least* $2n - 2k$" under the stated hypotheses.
- **Not claimed:** The graphs $G(n, k, r)$ are $1$-connected (they have the cut-vertex $y_0$) and are **not** $2$-connected. We do *not* claim to refute the stronger $2$-connected variant of Conjecture B, do *not* address Conjecture A (p. 58, which explicitly assumes $2$-connectedness), and do *not* affect Theorem B ($k = 1$, p. 61) or Theorem 1.4 ($k = 0$, p. 58).
- **Verification:** [verify.py](verify.py) runs pure-integer exact arithmetic (AST self-audited, zero floats, zero divisions, zero exponentiation) checking every algebraic identity, all hypotheses and exact cycle absence via cut-vertex decomposition, raw un-decomposed brute-force simple-cycle DFS on $G(8, 2, 2)$ (confirming $C_{10}$ exists and no $C_{12}, C_{14}, C_{16}$) and cut-vertex block check plus $C_{12}$ DFS witness on $G(10, 3, 2)$, and exhaustive structural checks across 420 instances ($2 \le r \le 9$, $r \le k \le 12$, $2k + 2r \le n \le 2k + 2r + 6$).
