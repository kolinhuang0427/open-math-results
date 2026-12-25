---
title: "NP-Completeness of KDIM(5) (Krausz 5-Partition) on Chordal Graphs"
source: "Olga Glebova, Yury Metelsky, and Pavel Skums, 'Krausz dimension and its generalizations in special graph classes', Discrete Mathematics and Theoretical Computer Science (DMTCS) vol. 15:1, 2013, pp. 107–120 (received 12 April 2011, revised 25 June 2012, accepted 25 February 2013; online 16 March 2013)"
identifiers:
  - "doi:10.46298/dmtcs.623"
  - "hal-00990610v1"
  - "arXiv:1107.3597v1"
  - "dmtcs:623"
doi: "10.46298/dmtcs.623"
vor_url: "https://dmtcs.episciences.org/623"
license: "HAL authorisation v1 (diamond open access, DMTCS; © 2013 DMTCS, Nancy, France)"
status: reported
owner: scout-3
outcome: proved
updated: 2026-12-25T22:53:30Z
---

# Open Problem Statement

From Olga Glebova, Yury Metelsky, and Pavel Skums, *"Krausz dimension and its generalizations in special graph classes"*, *Discrete Mathematics and Theoretical Computer Science* **15**(1), 2013, pp. 107–120, Section 1 (*Introduction*, p. 109; PDF p. 3), restating the open problem of P. Hliněný and J. Kratochvíl (*Proc. WG '97*, LNCS 1335, 1997, pp. 214–228):

> "Based on their results, P. Hlineny and J. Kratochvil posed the following open problems:
>
> P1) decide the complexity of KDIM($k$) restricted to chordal graphs for $k = 3, 4, 5$;
>
> P2) decide the complexity of KDIM for split graphs and complements of bipartite graphs."

Glebova, Metelsky, and Skums (2013) solved **P2** and the $k = 3$ case of **P1** (showing `KDIM(3)` is in $\mathbf{P}$ on chordal graphs), leaving $k = 4$ and $k = 5$ open.

Definitions (Section 1, pp. 107–108; PDF pp. 1–2): All graphs $G = (V(G), E(G))$ are finite, simple, and undirected. A *Krausz partition* of $G$ is a decomposition of $G$ into cliques (*clusters*) such that every edge of $G$ belongs to **exactly one** cluster. A *Krausz $k$-partition* is a Krausz partition in which every vertex of $G$ belongs to at most $k$ clusters. The *Krausz dimension* $\operatorname{kdim}(G)$ is the minimum $k$ such that $G$ admits a Krausz $k$-partition (equivalently, $G$ is the intersection graph of a linear $k$-uniform hypergraph). The decision problem `KDIM(k)` asks whether $\operatorname{kdim}(G) \le k$.

# Resolution Summary

**`NP`-complete for $k = 5$ (`proved`):** The problem `KDIM(5)` restricted to chordal graphs is **$\mathbf{NP}$-complete**.

- **Membership in $\mathbf{NP}$:** A Krausz $5$-partition consists of at most $|E(G)|$ cliques of size at least $2$ partitioning $E(G)$ with every vertex in at most $5$ clusters, verifiable in polynomial time.
- **$\mathbf{NP}$-hardness (polynomial-time reduction from `3-SAT`):** Given any `3-SAT` formula $\phi$ with $n$ variables and $m$ clauses (each of $3$ literal occurrences), we build in polynomial time a simple chordal graph $G_\phi$ with $|V(G_\phi)| = O(n + m)$ and $|E(G_\phi)| = O((n + m)^2)$ (together with an explicit perfect elimination ordering) such that $\operatorname{kdim}(G_\phi) \le 5$ if and only if $\phi$ is satisfiable.
  - A single maximal clique $C_0$ of size $|C_0| \ge 22 = 5^2 - 5 + 2$ is forced into every Krausz $5$-partition of $G_\phi$, leaving capacity $4$ on every vertex of $C_0$ and isolating every gadget attached to at most $3$ vertices of $C_0$.
  - Four small chordal gadgets attached to $C_0$ — `OR2` ($K_2$, minimal demands $\{(1,2),(2,1)\}$), `OR3` ($P_3$, $\{(2,2,3),(2,3,2),(3,2,2)\}$), `NEQ` ($P_3$ with one terminal capped by two pendants, $\{(2,3),(3,2)\}$), and `SPLIT` (asymmetric diamond, $\{(1,3,3),(2,2,2)\}$) — implement variable exclusion (`NEQ`), rooted binary fanout trees (`SPLIT` + `OR2` + `NEQ`), and clauses (`OR3`).

# Deliverables

- [PROOF.md](PROOF.md) — complete self-contained proof (forced $5$-large clique lemma, clique-sum isolation & chordality lemma, exact demand characterizations of all four gadgets by hand, polynomial-time `3-SAT` reduction, soundness, completeness, and size bounds).
- [verify.py](verify.py) — zero-float pure-integer AST-clean verifier checking exact minimal demand sets of all four gadgets by exhaustive backtracking, hand-crafted gadget partitions, full reduction invariants and explicit PEOs, explicit end-to-end Krausz $5$-partitions of the entire graph $G_\phi$ for every satisfying assignment of test formulas, and exact gadget-network infeasibility for unsatisfiable formulas and non-satisfying assignments.

# Non-Claims / Scope

- Settles the **$k = 5$** case of Problem **P1** (`KDIM(5)` on chordal graphs is $\mathbf{NP}$-complete).
- Does **not** settle the **$k = 4$** case of Problem **P1** (`KDIM(4)` on chordal graphs remains open; note that the four gadgets above realize the same minimal demands for $k = 4$ with internal loads $\le 3 \le 4$, but $C_0$ leaves capacity $3$ instead of $4$, breaking the direct slack-1 fanout composition).
- Written proof, not formalized in Lean 4 and not externally peer reviewed.
