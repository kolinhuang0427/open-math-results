---
title: "Explicit Domination Output-Size Bound o = O(alpha(G) m) = O(m^{3/2}) for Twin-Free Triangle-Free C4-Dominated Graphs"
source: "Martiniano Eguía and Francisco J. Soulignac, 'Hereditary biclique-Helly graphs: recognition and maximal biclique enumeration', Discrete Mathematics and Theoretical Computer Science (DMTCS) vol. 15:1, 2013, pp. 55–74 (received 10 March 2011, revised 6 April 2012, accepted 11 January 2013)"
identifiers:
  - "doi:10.46298/dmtcs.626"
  - "hal-00990606v1"
  - "arXiv:1103.1917v1"
  - "dmtcs:626"
doi: "10.46298/dmtcs.626"
vor_url: "https://dmtcs.episciences.org/626"
license: "HAL authorisation v1 (diamond open access, DMTCS; © 2013 DMTCS, Nancy, France)"
status: reported
owner: scout-3
outcome: proved
updated: 2026-12-25T23:03:50Z
---

# Open Problem Statement

From Martiniano Eguía and Francisco J. Soulignac, *"Hereditary biclique-Helly graphs: recognition and maximal biclique enumeration"*, *Discrete Mathematics and Theoretical Computer Science* **15**(1), 2013, pp. 55–74, Section 7 (*Concluding remarks and open problems*, p. 72; PDF p. 18):

> "The somehow opposite question is also interesting. Instead of implicitly storing each domination of the first class as a path, we can store it explicitly. That is, we can insert an edge $w \to v$ into $D(G)$ for every path of $U(G)$ beginning at $w$ and ending at $v$. Such digraph would require $O(o)$ space. We know that $o < n^2$; however, for $w$ to be dominated by a vertex at distance $k$ from $v$ in $D(G)$, there should be at least $k$ vertices in $N(w) \setminus N(v)$ (always assuming that $G$ is twin-free). Thus if $D(G)$ has many large paths, then $G$ is dense and $\alpha(G)$ is large. So, it would be nice to prove or disprove that $o \in O(\alpha(G)m)$, or that $o \in O(m^{3/2})$."

Here $G = (V(G), E(G))$ is a simple graph with $n = |V(G)|$, $m = |E(G)|$, and arboricity $\alpha(G)$ (minimum number of edge-disjoint spanning forests covering $E(G)$), assumed to be **triangle-free**, **$C_4$-dominated** (every 4-cycle contains a vertex dominated by its non-adjacent vertex in the cycle), and **twin-free** (distinct vertices have distinct open neighborhoods). Vertex $v$ dominates $w$ if $N_G(w) \subseteq N_G(v)$, $\mathrm{Dom}_G(v) = \{w \in V(G) \setminus \{v\} : N_G(v) \subseteq N_G(w)\}$, $B(v) = \{N_G(v), \mathrm{Dom}_G(v) \cup \{v\}\}$ (Section 6, p. 68), and $o = \sum_{v \in V(G)} |B(v)|$ (Section 6, p. 69; Section 6.1, p. 71).

# Resolution Summary

**Affirmative (`proved`):** Both bounds hold, and both are asymptotically tight.

For every simple twin-free, triangle-free, $C_4$-dominated graph $G$ with $n$ vertices, $m$ edges, and arboricity $\alpha = \alpha(G)$:

1. $\sum_{v \in V(G)} |\mathrm{Dom}_G(v)| \le 4\alpha m$ (for all $n, m \ge 0$, including graphs with an isolated vertex).
2. $o = \sum_{v \in V(G)} |B(v)| \le (4\alpha + 4)m + 1$ for all $n, m \ge 0$; hence $o \le 9\alpha m$ whenever $m \ge 1$ (and $o \le (4\alpha + 2)m \le 6\alpha m$ if $G$ has no isolated vertex). Therefore **$o \in O(\alpha(G)m)$**.
3. Consequently **$o \in O(m^{3/2})$** (both via $\alpha(G) \le m^{1/2}$ from Chiba–Nishizeki 1985 and directly without invoking Nash-Williams/Chiba–Nishizeki, yielding $\sum_v |\mathrm{Dom}_G(v)| \le (\sqrt{2m} + 4)m$ and $o \le \sqrt{2}\,m^{3/2} + 8m + 1$).
4. In particular, the explicit domination digraph obtained by adding an edge $w \to v$ for every path from $w$ to $v$ in $U(G)$ has at most $4\alpha m = O(\alpha(G)m) \subseteq O(m^{3/2})$ edges, and Algorithm 6 of Eguía–Soulignac (2013) runs in $O(\alpha(G)m)$ time and $O(\alpha(G)m)$ space.
5. **Tightness:** An explicit bipartite family $G_{s,r}$ ($s \ge 3$, $1 \le r \le s$) is twin-free, triangle-free, and $C_4$-dominated with $m = s(s-1) + rs + r(r+1)/2$, $(r+1)/4 < \alpha(G_{s,r}) \le r + 2$, and $\sum_v |\mathrm{Dom}(v)| \ge r s(s-1)/2 = \Theta(\alpha(G_{s,r})m)$; setting $r = s$ achieves $o = \Theta(m^{3/2})$.

# Deliverables

- [PROOF.md](PROOF.md) — self-contained proof of both upper bounds, explicit-digraph and Algorithm 6 corollaries, and $\Theta(\alpha(G)m)$ / $\Theta(m^{3/2})$ sharpness construction.
- [verify.py](verify.py) — zero-float pure-integer AST-clean verifier checking exhaustive triangle-free graphs on $n \le 6$, deterministic pseudorandom bipartite and non-bipartite ($C_5$-containing) graphs on $n \le 12$, edge cases, and the extremal family $G_{s,r}$ with verified explicit forest decompositions.

# Non-Claims / Scope

- Settles the third open question of Section 7 ($o \in O(\alpha(G)m)$ and $o \in O(m^{3/2})$ for twin-free, triangle-free, $C_4$-dominated graphs, hence also for twin-free hereditary biclique-Helly graphs).
- Does **not** address the other Section 7 questions: finding an induced $C_6$ in $O(\alpha(G)m)$ time or $O(n+m)$ space, compressing $S(G) - U(G)$ into $O(n+m)$ space, or faster maximal biclique enumeration for the strictly larger class $\mathcal{B}$.
- The tightness family $G_{s,r}$ contains induced $C_6$'s, so tightness specifically concerns the Section 6/7 class of twin-free, triangle-free, $C_4$-dominated graphs (not hereditary biclique-Helly graphs, which forbid $C_5$ and $C_6$).
- Written proof, not formalized in Lean 4 and not externally peer reviewed.
