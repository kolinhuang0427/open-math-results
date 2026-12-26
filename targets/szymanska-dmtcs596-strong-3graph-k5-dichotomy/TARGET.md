---
status: reported
owner: scout-3
outcome: proved
source: "Edyta Szymańska, The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree, Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 15:2 (2013), pp. 121–138"
doi: "10.46298/dmtcs.596"
vor_url: "https://dmtcs.episciences.org/596"
license: "Diamond OA / HAL Authorisation v1 (https://about.hal.science/hal-authorisation-v1)"
updated: 2026-12-26T01:15:34Z
identifiers:
  - "doi:10.46298/dmtcs.596"
  - "hal:hal-00980762"
  - "dmtcs:596"
---

# Exact Complexity Dichotomy for $\Pi_s^3(5, c)$ at $c_5^* = \frac{11 - \sqrt{21}}{25}$ (and Improved Hardness for All $k \ge 5$)

## Source Problem (Verbatim)

From Section 6 (*Final Remarks and Open Problems*, p. 135) of the published VoR PDF ([DMTCS vol. 15:2, 2013, pp. 121–138](https://dmtcs.episciences.org/596), `doi:10.46298/dmtcs.596`, `hal-00980762v1`; received 2nd August 2011, revised 18th March 2013, accepted 17th June 2013, published online 2013-07-12; preliminary version in *WG 2010*, LNCS 6410, pp. 304–314):

> "Finally, the last open problem is to close the gap for $r = 3$, namely, to determine the computational complexity of $\Pi_s^3(k, c)$ for $c \in \left(\frac{(k-3)(k-4)}{(k-2)^2}, \left(\frac{k-3}{k-2}\right)^2\right]$ and $k \ge 5$."

## Key Definitions (from Section 1, pp. 121–123)

- An *$r$-uniform hypergraph* (*$r$-graph*) $H = (V, E)$ consists of a finite vertex set $V$ ($n = |V|$) and a family $E$ of distinct $r$-element subsets of $V$. Here $r = 3$.
- The *minimum vertex degree* $\delta_1(H)$ is the largest integer $d$ such that every vertex $v \in V$ belongs to at least $d$ edges of $H$. The *link graph* $G(v)$ has vertex set $V \setminus \{v\}$ and edge set $\{\{u, w\} : \{v, u, w\} \in E(H)\}$, so $e(G(v)) = d_H(v) \ge \delta_1(H)$.
- A *$k$-coloring* $\chi : V \to \{1, \dots, k\}$ is *strong* if for every edge $e \in E(H)$, all vertices of $e$ receive distinct colors. Equivalently (Remark 1.7, p. 123), $\chi$ is a proper vertex $k$-coloring of the clique (shadow) graph $G_3(H) = (V, \{\{u, w\} : u, w \in e \text{ for some } e \in E(H)\})$.
- **Definition 1.6 & Remark 1.10 (p. 123):** For fixed integers $k \ge 3$ and fixed real $c \in [0, 1]$, $\Pi_s^3(k, c) := \Pi_{s}^{3,1}(k, c)$ asks: given a $3$-graph $H$ with $n = |V(H)|$ and $\delta_1(H) \ge c \binom{n-1}{2}$, is $H$ strongly $k$-colorable?
- Prior bounds (Proposition 1.8, p. 123): for $k = 5$, $\Pi_s^3(5, c)$ was shown `NP`-complete for $c \le 2/9$ and in `P` for $c > 4/9$, leaving $(2/9, 4/9]$ open.

## Verdict

**YES — the $k = 5$ gap is closed sharply at the exact irrational threshold $c_5^* = \frac{11 - \sqrt{21}}{25} \approx 0.256697$** (the smaller root of $25c^2 - 22c + 4 = 0$, strictly inside $(2/9, 4/9)$), with the single boundary point $c = c_5^*$ left open:

1. **(`NP`-completeness below $c_5^*$):** For every real $c \in [0, c_5^*)$, $\Pi_s^3(5, c)$ is `NP`-complete (polynomial-time reduction from graph `3-COLORING`).
2. **(Deterministic `P` above $c_5^*$):** For every real $c \in (c_5^*, 1]$, $\Pi_s^3(5, c)$ is solvable in deterministic polynomial time $n^{O_c(1)}$. Every strongly $5$-colorable $3$-graph $H$ with $\delta_1(H) \ge c \binom{n-1}{2}$ ($n \ge n_0(c)$) satisfies $t(G_3(H)[N_{G_3(H)}(v)]) \ge \delta n^3$ for every vertex $v \in V(H)$ (with explicit $\delta = \delta(c) > 0$), proved purely elementarily via Goodman's triangle bound and a 4-line robust bipartition lemma ($\delta_0 > 3/7$). A deterministic greedy hitting set finds $O_\delta(\log n)$ triangles of $G_3(H)$ whose union $K$ gives every $v \notin K$ a $K_3$ in $N_{G_3(H)}(v) \cap K$; enumerating all at most $5^{|K|} = n^{O_c(1)}$ proper $5$-colorings of $G_3(H)[K]$ leaves at most $2$ admissible colors per vertex outside $K$, reducing extension to `2-SAT`.
3. **(Bonus hardness extension for all $k \ge 5$):** The exact same `3-COLORING` reduction shows $\Pi_s^3(k, c)$ is `NP`-complete for all $c \in [0, c_k^*)$ and every $k \ge 5$, where $c_k^* = (k-3)(k-4)(a_k^*)^2 > \frac{(k-3)(k-4)}{(k-2)^2}$ and $a_k^*$ is the unique positive root of $(2k^2 - 12k + 15)a^2 - (k - 6)a - 1 = 0$ (e.g., $c_6^* = 2/5 > 3/8$).

See [PROOF.md](PROOF.md) (verified in pure exact integer arithmetic by [verify.py](verify.py)).

## Scope and Non-Claims

- **Claimed:** Complete sharp complexity dichotomy for $\Pi_s^3(5, c)$ on $[0, c_5^*) \cup (c_5^*, 1]$ (`NP`-complete for $c < c_5^*$, deterministic `P` for $c > c_5^*$), closing the $k = 5$ open gap $(2/9, 4/9)$ of Szymańska (*DMTCS* 15:2, 2013, §6 p. 135). Also proves the strictly improved `NP`-completeness threshold $c < c_k^*$ for all $k \ge 5$ (and notes the immediate Turán link-graph upper bound $c > \frac{(k-3)^2}{(k-1)(k-2)}$).
- **Not claimed:** Does **not** decide the single boundary value $c = c_5^*$, does **not** close the remaining gap $[c_k^*, \frac{(k-3)^2}{(k-1)(k-2)}]$ for $k \ge 6$ (the $k \ge 6$ case remains open), and does **not** address $\Pi_s^r(k, c)$ for $r \ge 4$, Conjecture 1.4 ($l > 2$ hypergraph $2$-coloring), or $> 2$-color non-strong hypergraph coloring.
- **Verification:** [verify.py](verify.py) runs pure-integer exact arithmetic (AST self-audited; zero floats, divisions, floor divisions, mod, powers, `divmod`, or rational/floating libraries) verifying all $\mathbb{Q}(\sqrt{21})$ identities, every rational inequality in Steps 1–3 and all cases $f \in \{0, 1, 2, 3, 4\}$ of Lemma 1, exact `3-COLORING` reduction instances at $c = 1/4$ and $c = 64/250$ (both inside $(2/9, c_5^*)$) on $C_6$ and $K_4$, general $k = 5..12$ hardness comparisons (including exact $c_6^* = 2/5$), and an end-to-end $G_3(H)[K]$ + `2-SAT` extension check.
