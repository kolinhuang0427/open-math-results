---
status: reported
owner: scout-3
outcome: disproved
source: "Peng Li and Yaokun Wu, Spanning connectedness and Hamiltonian thickness of graphs and interval graphs, Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 16:2 (2015), pp. 125–210"
doi: "10.46298/dmtcs.2082"
vor_url: "https://dmtcs.episciences.org/2082"
license: "Diamond OA / HAL Authorisation v1 (https://about.hal.science/hal-authorisation-v1)"
updated: 2026-12-26T01:20:50Z
identifiers:
  - "doi:10.46298/dmtcs.2082"
  - "hal:hal-01337591"
  - "dmtcs:2082"
---

# Disproof of Conjecture 86 ($G^2$ Hamiltonian $\implies G^2 \in \mathcal{F}^2$)

## Source Problem (Verbatim)

From Section 3.3 (*Further research*, p. 156 = PDF p. 32) of the published VoR PDF ([DMTCS vol. 16:2, 2015, pp. 125–210](https://dmtcs.episciences.org/2082), `doi:10.46298/dmtcs.2082`, `hal:hal-01337591v1`; received 28th Nov. 2013, revised 15th Jan. 2015, accepted 9th Nov. 2015, published online `2015-11-23`):

> "Conjecture 86 Let $G$ be a connected graph such that $G^2$ is Hamiltonian. Then it holds $G^2 \in \mathcal{F}^2$."

*(Note: in the compiled PDF, the class of graphs possessing a $k$-thick Hamiltonian vertex ordering is typeset with a script $F^k$, rendered here as $\mathcal{F}^k$.)*

## Key Definitions (from Sections 1.3, 2.1, and 3.2.8, pp. 125, 130–131, 133, 152)

- Given a simple graph $G = (V, E)$, its *square* $G^2$ is the simple graph on vertex set $V$ in which two distinct vertices $u, v \in V$ are adjacent iff their graph distance satisfies $d_G(u, v) \le 2$.
- For an ordering $\pi = (\pi_1, \dots, \pi_n)$ of $V(H)$ and an index $i \in \{1, \dots, n\}$, the *forward degree* is $d_{H,\pi}(i) := |\{j : \pi_j \in N_H(\pi_i),\; i < j \le n\}|$.
- For $k \in \{1, \dots, n - 1\}$, $\pi$ is a *$k$-thick ordering* of $H$ iff $d_{H,\pi}(i) \ge \min\{k, n - i\}$ for all $i \in \{1, \dots, n\}$ — equivalently (p. 130), $\{\pi_{n-k}, \dots, \pi_n\}$ induces a clique $K_{k+1}$ in $H$ and $d_{H,\pi}(i) \ge k$ for all $i \in \{1, \dots, n - k - 1\}$.
- $\pi$ is a *$k$-thick Hamiltonian vertex ordering* of $H$ if it is both $k$-thick and a Hamiltonian path of $H$ ($\pi_i \pi_{i+1} \in E(H)$ for all $i \in \{1, \dots, n - 1\}$).
- $\mathcal{F}^k$ (p. 131) is the class of all graphs possessing a $k$-thick Hamiltonian vertex ordering, and $\mathcal{H}(H) := \max\{k : H \in \mathcal{F}^k\}$.

## Verdict

**NO — Conjecture 86 is FALSE, refuted by an explicit 9-vertex, 9-edge connected graph $G_9$ and indeed by an infinite family $G_n$ of every order $n \ge 9$ (as well as the $3m$-vertex $C_m$-sun with $P_2$-tails for every $m \ge 3$).**

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (verified exhaustively in pure exact integer arithmetic by [verify.py](verify.py)):

- **Smallest explicit family ($G_9$):** Take a triangle $x_1 x_2 x_3$ and attach a length-$2$ path $x_i - s_i - t_i$ to each $x_i$ ($i = 1, 2, 3$). Then $G_9$ is connected, $G_9^2$ contains the Hamiltonian cycle $(t_1, s_1, x_2, t_2, s_2, x_3, t_3, s_3, x_1)$, yet $G_9^2 \notin \mathcal{F}^2$ (so $\mathcal{H}(G_9^2) = 1$).
- **4-line proof:** Each $t_i$ has degree $2$ in $G_9^2$ ($N_{G_9^2}(t_i) = \{s_i, x_i\}$). In any $2$-thick Hamiltonian vertex ordering $\pi = (\pi_1, \dots, \pi_9)$ of $G_9^2$, every vertex $\pi_i$ with $i \in \{2, \dots, 6\}$ has predecessor $\pi_{i-1} \in N_{G_9^2}(\pi_i)$ and at least $2$ forward neighbors in $\{\pi_{i+1}, \dots, \pi_9\}$, forcing $\deg_{G_9^2}(\pi_i) \ge 3$. Thus $\{t_1, t_2, t_3\} \subseteq \{\pi_1, \pi_7, \pi_8, \pi_9\}$, so at least two of $t_1, t_2, t_3$ lie in the final triple $\{\pi_7, \pi_8, \pi_9\}$, which must induce a triangle $K_3$ in $G_9^2$ — contradicting $d_{G_9}(t_i, t_j) = 5 > 2$.
- **All orders $n \ge 9$ ($G_n$):** Attach $n - 9$ leaves $\ell_1, \dots, \ell_{n-9}$ directly to $x_1$. The cycle $(t_1, s_1, \ell_1, \dots, \ell_{n-9}, x_2, t_2, s_2, x_3, t_3, s_3, x_1)$ is Hamiltonian in $G_n^2$, while $N_{G_n^2}(t_i) = \{s_i, x_i\}$ and $d_{G_n}(t_i, t_j) = 5 > 2$ are unchanged, forcing $G_n^2 \notin \mathcal{F}^2$.

## Scope and Non-Claims

- **Disproved:** Conjecture 86 of Li and Wu (*DMTCS* **16:2**, 2015, p. 156) exactly as stated (for connected graphs $G$ with Hamiltonian square $G^2$), via $G_9$ and infinite families $G_n$ ($n \ge 9$) and $S_m$ ($m \ge 3$).
- **Not claimed:** Because $G_n$ and $S_m$ are $1$-connected (having cut-vertices $x_i, s_i$), this does **not** refute the stronger variant assuming $G$ is $2$-connected (for which $G^2$ is always Hamiltonian by Fleischner's theorem), nor does it address whether $G^2$ has a $2$-thick (non-Hamiltonian) ordering, nor any other conjecture or question in Li and Wu (2015).
- **Verification:** [verify.py](verify.py) runs pure-integer exact arithmetic (AST self-audited; zero floats, divisions, floor divisions, mod, powers, `divmod`, or `round`) verifying $G_n$ for $n = 9..16$ and $S_m$ for $m = 3..6$ (connectedness, exact $G^2$, explicit Hamiltonian cycle, exact degree-$2$ independent set $\{t_1, t_2, t_3\}$, and exhaustive bitmask-DP proof that $G^2 \notin \mathcal{F}^2$ for $G_9, G_{10}, G_{11}, G_{12}$ and the three 10-vertex examples found during search).
