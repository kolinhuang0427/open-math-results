# Disproof of Wagner's Conjecture ($c(G) = c_T(G)$ on Diameter-2 Graphs)

**Target:** Zsolt Adam Wagner, *"Cops and Robbers on diameter two graphs"*, `arXiv:1312.7555v3` (`Discrete Mathematics` **338**:107–109, 2015, DOI `10.1016/j.disc.2014.10.012`), §2, Conjecture 8 (`\label{telepisnormal}`):

> For any diameter $2$ graph $G$, we have $c(G) = c_T(G)$.

**Verdict:** **FALSE (`DISPROVED`).** We exhibit an explicit simple undirected graph $G$ on $33$ vertices ($153$ edges) with $\mathrm{diam}(G) = 2$, $c_T(G) = 2$, and $c(G) \ge 3$.

---

## 1. Construction of $G$ (Split-Apex Mycielskian of $\mathrm{GQ}(2,2)$)

Let $H = \mathrm{KG}(6,2) \cong \mathrm{GQ}(2,2)$ be the Kneser graph on the $\binom{6}{2} = 15$ unordered pairs $\{a, b\} \subset \{0,1,2,3,4,5\}$, with two pairs adjacent iff they are disjoint. For each $u = \{a, b\} \in V(H)$, define its color
$$\chi(\{a, b\}) := (a + b) \bmod 3 \in \{0, 1, 2\}.$$
Each color class has size $5$:
- $\chi = 0$: $\{0,3\}, \{1,2\}, \{1,5\}, \{2,4\}, \{4,5\}$;
- $\chi = 1$: $\{0,1\}, \{0,4\}, \{1,3\}, \{2,5\}, \{3,4\}$;
- $\chi = 2$: $\{0,2\}, \{0,5\}, \{1,4\}, \{2,3\}, \{3,5\}$.

Define $G = (V, E)$ with $|V| = 15 + 15 + 3 = 33$ vertices partitioned as $V = H \sqcup S \sqcup Z$:
- $H$ (indices `0..14` in lexicographic order of pairs $\{a, b\}$ with $a < b$), carrying the edges of $\mathrm{KG}(6,2)$ (each vertex has $6$ neighbors in $H$).
- $S = \{s(u) : u \in V(H)\}$ (indices `15..29`, with $s(u)$ at `15 + idx(u)`), an independent set where $s(u)$ is adjacent to every $v \in N_H(u)$ (and not to $u$ itself).
- $Z = \{z_0, z_1, z_2\}$ (indices `30, 31, 32`), inducing a triangle $K_3$, where each apex $z_c$ is adjacent to the $5$ shadow vertices $\{s(u) : \chi(u) = c\}$ and to no vertex in $H$.

The graph $G$ is simple and undirected, with
$$|E(G)| = \frac{15 \cdot 6}{2} + 15 \cdot 6 + 15 + 3 = 45 + 90 + 15 + 3 = 153.$$
Degrees are constant on each part: $\deg_G(u) = 12$ for $u \in H$, $\deg_G(s(u)) = 7$ for $s(u) \in S$, and $\deg_G(z_c) = 7$ for $z_c \in Z$.

*(Motivation: In the ordinary Mycielskian $M(H)$ of any diameter-$2$ graph $H$, a single apex $z$ covers all shadows $S$ and gives $c(M(H)) \le 2$ even when $c(H) = 3$. Splitting $z$ into a $K_3$ clique of three apices preserves $c_T(G) = 2$ because each shadow $s(u)$ remains a $2$-trap using $\{z_{\chi(u)}, u\}$, while breaking the $2$-cop escape-blocking move from two shadows because $N_H(u)$ meets all three color classes.)*

---

## 2. Proof that $\mathrm{diam}(G) = 2$

First, $G$ is not complete (e.g., no edge joins $H$ and $Z$), so $\mathrm{diam}(G) \ge 2$. Every pair of distinct non-adjacent vertices shares a common neighbor:

1. **$u, v \in H$:** $|u \cup v| \le 4$ (in fact $=3$ since non-adjacent pairs intersect in one element), leaving $3$ elements of $\{0,\dots,5\}$ outside $u \cup v$. Any $2$-subset $w$ of those $3$ elements is disjoint from both $u$ and $v$, so $w \in N_H(u) \cap N_H(v)$.
2. **$u \in H$ and $s(v) \in S$:** If $u \cap v = \emptyset$, then $u s(v) \in E$. Otherwise $|u \cup v| \le 3$, so any $2$-subset $w \subset \{0,\dots,5\} \setminus (u \cup v)$ satisfies $w \in N_H(u) \cap N_H(v) \subseteq N_G(u) \cap N_G(s(v))$.
3. **$s(u), s(v) \in S$ ($u \neq v$):** $|u \cup v| \le 4$, leaving at least $2$ elements outside $u \cup v$. Picking any $2$-subset $w$ of those elements gives $w \in N_H(u) \cap N_H(v) \subseteq N_G(s(u)) \cap N_G(s(v))$.
4. **$u \in H$ and $z_c \in Z$:** The complement $U = \{0,\dots,5\} \setminus u$ has size $4$, so its $\binom{4}{2} = 6$ pairs form $N_H(u)$. Let $\Sigma$ be the sum of the $4$ elements of $U$ modulo $3$. Two pairs $\{x, y\} \subset U$ share sum $s \pmod 3$ iff the complementary pair $U \setminus \{x, y\}$ has sum $\Sigma - s \pmod 3$. Checking the $6$ possible multisets of residues mod $3$ in a $4$-subset of $\{0,1,2,3,4,5\}$ (each residue appears exactly twice in $\{0,1,2,3,4,5\}$):
   - $(0,0,1,1)$: pair sums mod $3$ are $\{0, 1, 2\}$;
   - $(0,0,2,2)$: pair sums mod $3$ are $\{0, 1, 2\}$;
   - $(1,1,2,2)$: pair sums mod $3$ are $\{0, 1, 2\}$;
   - $(0,0,1,2)$: pair sums mod $3$ are $\{0, 1, 2\}$;
   - $(0,1,1,2)$: pair sums mod $3$ are $\{0, 1, 2\}$;
   - $(0,1,2,2)$: pair sums mod $3$ are $\{0, 1, 2\}$.
   Thus every $u \in H$ has a neighbor $w \in N_H(u)$ with $\chi(w) = c$, yielding the common neighbor $s(w) \in N_G(u) \cap N_G(z_c)$.
5. **$s(u) \in S$ and $z_c \in Z$:** If $\chi(u) = c$, then $s(u) z_c \in E$; otherwise $z_{\chi(u)} \in N_G(s(u)) \cap N_G(z_c)$.
6. **$z_c, z_{c'} \in Z$:** Adjacent since $Z$ induces $K_3$.

Hence $\mathrm{diam}(G) = 2$. This is also checked exhaustively by `verify.py`.

---

## 3. Proof that $c_T(G) = 2$

Recall Wagner's definition: on each cop turn, cops may jump to any vertices of $G$ except the robber's current vertex, and the robber loses if after his round he lies in a neighbourhood of a cop.

### Lower bound: $c_T(G) \ge 2$

No single vertex $c \in V$ satisfies $N_G(r) \subseteq N_G[c]$ (nor a fortiori $N_G[r] \subseteq N_G[c]$) for any vertex $r \neq c$ (i.e., $G$ has no $1$-trap under either open- or closed-neighborhood conventions; in fact $\max_{r \neq c} |N_G[r] \cap N_G[c]| = 6 < 7 = \min_{r \in V} |N_G(r)| < 8 = \min_{r \in V} |N_G[r]|$ across all $33 \times 32 = 1056$ pairs $(r, c)$, verified via `max |N[r] cap N[c]| = 6` in `verify.py` together with the minimum degrees $7$). Thus from any robber position $r$, regardless of which vertex $c \neq r$ a single teleporting cop jumps to, the robber always has a legal move $r' \in N_G(r) \setminus N_G[c]$ (and hence also in $N_G[r] \setminus N_G[c]$) and survives indefinitely. Hence $c_T(G) \ge 2$.

### Upper bound: $c_T(G) \le 2$

We give an explicit strategy for $2$ distinct teleporting cops that wins in at most $2$ rounds from **every** starting vertex $r_0 \in V$ of the robber (allowing the robber to remain stationary, never jumping onto the robber, and ensuring every surviving move is strictly outside both closed neighborhoods; in fact every non-surviving move lands either directly on a cop or in its open neighborhood):

- **If the robber is at a shadow $r_0 = s(u) \in S$:** Cops jump to the distinct pair $(z_{\chi(u)}, u)$, neither of which equals $s(u)$. We have
  $$N_G[s(u)] = \{s(u), z_{\chi(u)}\} \cup N_H(u) \subseteq N_G[z_{\chi(u)}] \cup N_G[u],$$
  since $s(u) \in N_G(z_{\chi(u)})$ and $N_H(u) \subseteq N_G(u)$. Thus every move $r' \in N_G[s(u)]$ (including staying at $s(u)$) puts the robber in the closed neighborhood of a cop (in fact, in $N_G(z_{\chi(u)}) \cup N_G(u) \cup \{z_{\chi(u)}\}$), so the robber loses immediately after his round.
- **If the robber is at $r_0 = u \in H$:** Pick any $x \in N_H(u)$ (possible since $\deg_H(u) = 6$). Cops jump to the distinct pair $(s(x), s(u))$, neither of which equals $u$. We have
  $$N_G[u] \setminus S = \{u\} \cup N_H(u) \subseteq N_G(s(x)) \cup N_G(s(u)),$$
  since $u \in N_H(x) \subseteq N_G(s(x))$ and $N_H(u) \subseteq N_G(s(u))$. Thus after the robber's move to $r_1 \in N_G[u]$, either $r_1 \in N_G(s(x)) \cup N_G(s(u))$ (immediate loss) or $r_1 \in S$, in which case cops win on Round 2 by the shadow rule above.
- **If the robber is at an apex $r_0 = z_c \in Z$:** Cops jump to the distinct pair $(z_{(c+1)\bmod 3}, z_{(c+2)\bmod 3})$, neither of which equals $z_c$. Since $Z$ is a clique,
  $$N_G[z_c] \setminus S = Z \subseteq N_G[z_{(c+1)\bmod 3}] \cup N_G[z_{(c+2)\bmod 3}].$$
  Thus after the robber's move to $r_1 \in N_G[z_c]$, either $r_1 \in Z$ (immediate loss) or $r_1 \in S$, in which case cops win on Round 2 by the shadow rule above.

Combining both bounds gives $c_T(G) = 2$.

---

## 4. Proof that $c(G) \ge 3$

Consider $2$ ordinary cops playing on $G$. Let $\mathcal{P} = \{(a, b) : 0 \le a \le b < 33\}$ be all $|\mathcal{P}| = \binom{34}{2} = 561$ unordered pairs of cop positions (explicitly allowing both cops to occupy the same vertex). For $p = (a, b) \in \mathcal{P}$, let $M_C(p)$ be the set of unordered pairs reachable from $p$ in one step when each cop moves along an edge or remains stationary, and let $N[p] := N_G[a] \cup N_G[b]$. For the robber at $r \in V$, let $M_R(r)$ be the legal robber moves: either $M_R(r) = N_G[r]$ (passive robber, standard rule in Wagner) or $M_R(r) = N_G(r)$ (active robber, forbidden to pass).

Suppose there exist subsets $S_{\mathrm{cop}}, S_{\mathrm{rob}} \subseteq \mathcal{P} \times V$ satisfying:
1. **(Safe initial / post-robber states):** For every $(p, r) \in S_{\mathrm{cop}}$, $r \notin N[p]$.
2. **(Cop-turn closure):** For every $(p, r) \in S_{\mathrm{cop}}$ and every legal cop move $p' \in M_C(p)$, $(p', r) \in S_{\mathrm{rob}}$.
3. **(Robber-turn closure):** For every $(p, r) \in S_{\mathrm{rob}}$, $r \notin \{a, b\}$ and there exists a legal robber move $r' \in M_R(r)$ such that $(p, r') \in S_{\mathrm{cop}}$.
4. **(Universal initial response):** For every initial cop pair $p_0 \in \mathcal{P}$, there exists $r_0 \in V$ such that $(p_0, r_0) \in S_{\mathrm{cop}}$.

Then the robber wins against $2$ cops indefinitely: given any initial placement $p_0 \in \mathcal{P}$, the robber picks $r_0$ with $(p_0, r_0) \in S_{\mathrm{cop}}$ (by (4)). By (1), $r_0 \notin N[p_0]$, so the robber is not caught initially. Whenever it is the cops' turn at $(p, r) \in S_{\mathrm{cop}}$ and the cops move to any $p' \in M_C(p)$, (2) gives $(p', r) \in S_{\mathrm{rob}}$, and (3) guarantees the cops did not land on $r$ and supplies a legal move $r' \in M_R(r)$ with $(p', r') \in S_{\mathrm{cop}}$ (hence $r' \notin N[p']$ by (1)). By induction, no cop ever occupies the robber's vertex (nor even enters the robber's closed neighborhood after any robber move).

`verify.py` computes the greatest fixed point $(S_{\mathrm{cop}}, S_{\mathrm{rob}})$ using exact integer bitmasks and then independently verifies all four axioms (1)–(4) in a single non-circular pass. Both robber-movement models yield identical nonempty invariant sets:
- **Standard rule ($M_R(r) = N_G[r]$):** $|S_{\mathrm{cop}}| = 5328 / 18513$, $|S_{\mathrm{rob}}| = 16089 / 18513$, and every initial cop pair $p_0 \in \mathcal{P}$ has at least $8$ safe robber starting vertices $r_0$ (fixed-point convergence in $6$ iterations).
- **Active-robber rule ($M_R(r) = N_G(r)$):** $|S_{\mathrm{cop}}| = 5328 / 18513$, $|S_{\mathrm{rob}}| = 16089 / 18513$, and every initial cop pair $p_0 \in \mathcal{P}$ has at least $8$ safe robber starting vertices $r_0$ (fixed-point convergence in $5$ iterations).

*(Indeed, any certificate for $M_R(r) = N_G(r)$ automatically certifies $M_R(r) = N_G[r]$ since $N_G(r) \subseteq N_G[r]$, and `verify.py` checks both explicitly.)*

Thus $c(G) \ge 3$.

---

## 5. Conclusion

The explicit $33$-vertex graph $G$ is simple, connected, and has exact diameter $2$, yet satisfies
$$c_T(G) = 2 < 3 \le c(G),$$
disproving Conjecture 8 of Wagner (`arXiv:1312.7555v3`, *Discrete Mathematics* **338**:107–109, 2015).

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/wagner-1312.7555-telepisnormal/verify.py
```
`verify.py` uses pure Python stdlib with zero floats, zero complex numbers, zero `ast.Div`, and zero `ast.Pow`/`pow`, enforced by an embedded AST self-audit.
