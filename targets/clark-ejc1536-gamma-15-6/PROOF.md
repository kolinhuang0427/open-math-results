# Exact Determination: $\gamma(15, 6) = 4$

## Statement Settled

In W. Edwin Clark, Stephen Suen, and Larry A. Dunning, *"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree, II"*, *Electron. J. Combin.* **7** (2000), `#R58`, pp. 1–19 (`doi:10.37236/1536`), Table 1 (p. 2) lists three remaining unknown values of $\gamma(n, \delta) = \max\{\gamma(\Gamma) \mid \Gamma \text{ is a simple } (n, \delta)\text{-graph}\}$ (carried over from Clark & Dunning 1997, *Electron. J. Combin.* **4(1)**, `#R26`, `doi:10.37236/1311`), including $\gamma(15, 6)$ marked `*4`.

**Theorem.** *$\gamma(15, 6) = 4$. Consequently, $\delta_4(15) = \max\{\delta \mid \gamma(15, \delta) \ge 4\} = 6$.*

---

## Part 1: Self-Contained Upper Bound $\gamma(15, 6) \le 4$

*(This reproduces the greedy bound $\gamma^*(15, 6) = 4$ of Theorem 1 on p. 3 in elementary self-contained form.)*

Let $H$ be any simple graph on $n = 15$ vertices with minimum degree $\delta(H) \ge 6$. Then every vertex $u \in V(H)$ has closed neighborhood size $|N_H[u]| \ge 7$.

1. Choose any vertex $v_1 \in V(H)$ and put $U_1 = V(H) \setminus N_H[v_1]$. Then $|U_1| \le 15 - 7 = 8$.
2. Because $v_1$ has no closed-neighborhood element in $U_1$, double-counting pairs $(w, u)$ with $w \in V(H) \setminus \{v_1\}$, $u \in U_1$, and $u \in N_H[w]$ gives
   $$\sum_{w \in V(H) \setminus \{v_1\}} |N_H[w] \cap U_1| = \sum_{u \in U_1} |N_H[u]| \ge 7|U_1|.$$
   Since $|V(H) \setminus \{v_1\}| = 14$, averaging yields a vertex $v_2 \in V(H) \setminus \{v_1\}$ with
   $$|N_H[v_2] \cap U_1| \ge \lceil 7|U_1|/14 \rceil = \lceil |U_1|/2 \rceil.$$
   Setting $U_2 = U_1 \setminus N_H[v_2]$, we obtain $|U_2| \le \lfloor |U_1|/2 \rfloor \le \lfloor 8/2 \rfloor = 4$.
3. Similarly, neither $v_1$ nor $v_2$ has any closed-neighborhood element in $U_2$, so summing over the $13$ vertices of $V(H) \setminus \{v_1, v_2\}$ yields
   $$\sum_{w \in V(H) \setminus \{v_1, v_2\}} |N_H[w] \cap U_2| = \sum_{u \in U_2} |N_H[u]| \ge 7|U_2|,$$
   and hence some $v_3 \in V(H) \setminus \{v_1, v_2\}$ covers at least $\lceil 7|U_2|/13 \rceil$ vertices of $U_2$. Put $U_3 = U_2 \setminus N_H[v_3]$:
   - if $|U_2| = 4$, then $\lceil 28/13 \rceil = 3$, so $|U_3| \le 1$;
   - if $|U_2| = 3$, then $\lceil 21/13 \rceil = 2$, so $|U_3| \le 1$;
   - if $|U_2| \le 2$, then $7|U_2| > 13(|U_2| - 1)$, so $\lceil 7|U_2|/13 \rceil \ge |U_2|$ and $|U_3| = 0$.
4. Thus $|U_3| \le 1$ in all cases. Taking $D = \{v_1, v_2, v_3\} \cup U_3$ yields a dominating set of $H$ of size at most $4$.

Hence $\gamma(15, 6) \le 4$.

*(By the same averaging argument for any $(15, 7)$-graph, since $n\delta = 15 \cdot 7 = 105$ is odd, the handshaking lemma guarantees a vertex $v_1$ with $\deg(v_1) \ge 8$ [matching Theorem 1's $\Lambda = 8$], so $|U_1| \le 15 - 9 = 6$. Averaging over the $14$ vertices of $V(H) \setminus \{v_1\}$ gives $|N_H[v_2] \cap U_1| \ge \lceil 8|U_1|/14 \rceil$, leaving $|U_2| \le 2$ for every $0 \le |U_1| \le 6$ [for $|U_1| = 6$, $\lceil 48/14 \rceil = 4 \implies |U_2| \le 2$; for $|U_1| = 5$, $\lceil 40/14 \rceil = 3 \implies |U_2| \le 2$; for $|U_1| \le 4$, $|U_2| \le 1$]. Averaging over the $13$ vertices of $V(H) \setminus \{v_1, v_2\}$ then gives $|N_H[v_3] \cap U_2| \ge \lceil 8|U_2|/13 \rceil = |U_2|$ for every $|U_2| \le 2$, so $U_3 = \emptyset$ and $\{v_1, v_2, v_3\}$ dominates $H$; hence $\gamma(15, 7) \le 3$, matching Theorem 1's $\gamma^*(15, 7) = 3$ and Table 1.)*

---

## Part 2: Explicit $(15, 6)$-Graph $G$ with $\gamma(G) = 4$

### Construction

Define a simple graph $G = (V, E)$ on $n = 15$ vertices
$$V = \{0, 1, 2, 3, 4, 5, 6, 7, 8\} \;\uplus\; P_{AB} \;\uplus\; P_{BC} \;\uplus\; P_{CA},$$
where $P_{AB} = \{9, 10\}$, $P_{BC} = \{11, 12\}$, and $P_{CA} = \{13, 14\}$. Partition the first $9$ vertices by residue modulo $3$:
$$A = \{0, 3, 6\}, \qquad B = \{1, 4, 7\}, \qquad C = \{2, 5, 8\}.$$

The edge set $E$ consists of:
1. The $9$-cycle edges $\{i, (i + 1) \bmod 9\}$ for $i \in \{0, \dots, 8\}$ ($9$ edges).
2. All edges between $P_{AB}$ and $A \cup B$ ($2 \times 6 = 12$ edges).
3. All edges between $P_{BC}$ and $B \cup C$ ($2 \times 6 = 12$ edges).
4. All edges between $P_{CA}$ and $C \cup A$ ($2 \times 6 = 12$ edges).

There are no edges inside or between $P_{AB}, P_{BC}, P_{CA}$.

### Exact Adjacency List and Regularity

- $0$: `1 8 9 10 13 14` (deg $6$)
- $1$: `0 2 9 10 11 12` (deg $6$)
- $2$: `1 3 11 12 13 14` (deg $6$)
- $3$: `2 4 9 10 13 14` (deg $6$)
- $4$: `3 5 9 10 11 12` (deg $6$)
- $5$: `4 6 11 12 13 14` (deg $6$)
- $6$: `5 7 9 10 13 14` (deg $6$)
- $7$: `6 8 9 10 11 12` (deg $6$)
- $8$: `7 0 11 12 13 14` (deg $6$)
- $9, 10$ ($P_{AB}$): `0 1 3 4 6 7` (deg $6$)
- $11, 12$ ($P_{BC}$): `1 2 4 5 7 8` (deg $6$)
- $13, 14$ ($P_{CA}$): `0 2 3 5 6 8` (deg $6$)

Thus $G$ is simple, $6$-regular (so $\delta(G) = 6$), has $9 + 12 + 12 + 12 = 45$ edges, and is connected (since $C_9$ is connected and every twin vertex has $6$ neighbors on $C_9$).

### Upper Bound on $G$: $\gamma(G) \le 4$

The set $D_0 = \{0, 1, 3, 6\}$ dominates $G$:
- $\{0, 3, 6\} = A$ dominates all $9$ vertices of $C_9$ (since $N_{C_9}[0] \cup N_{C_9}[3] \cup N_{C_9}[6] = \{8,0,1\} \cup \{2,3,4\} \cup \{5,6,7\} = \{0,\dots,8\}$), as well as $P_{AB}$ and $P_{CA}$.
- Vertex $1 \in B$ dominates $P_{BC}$.

### Lower Bound on $G$: $\gamma(G) \ge 4$

Observe the rotational automorphism $\sigma : V \to V$ of order $3$ on the residue classes (in fact of order $9$ on $V$) that acts on $\{0, \dots, 8\}$ by $i \mapsto (i + 1) \bmod 9$ (cycling $A \to B \to C \to A$) and sends $9 \mapsto 11 \mapsto 13 \mapsto 9$ and $10 \mapsto 12 \mapsto 14 \mapsto 10$ (cycling $P_{AB} \to P_{BC} \to P_{CA} \to P_{AB}$).

Let $D \subseteq V$ be any subset of size $|D| = 3$, and let $P = P_{AB} \cup P_{BC} \cup P_{CA}$ and $t = |D \cap P|$. We show $D$ cannot dominate $G$ by checking all four values of $t$:

- **Case $t = 3$ ($D \subseteq P$).** Since $P$ is an independent set, every vertex in $P \setminus D$ has no neighbor in $D$ and is undominated (as $|P \setminus D| = 3 > 0$).

- **Case $t = 2$ ($D = \{x, y, v\}$ with $x, y \in P$ distinct and $v \in \{0, \dots, 8\}$).**
  - *Subcase 2a ($x, y$ lie in the same pair):* by $\sigma$-symmetry, $D = P_{AB} \cup \{v\}$. Since $P_{AB}$ has no neighbors in $P_{BC} \cup P_{CA}$, vertex $v$ must dominate both $P_{BC}$ and $P_{CA}$, forcing $v \in (B \cup C) \cap (C \cup A) = C$. However, $C$ is an independent set in $C_9$ and $P_{AB}$ has no neighbors in $C$, so the two vertices of $C \setminus \{v\}$ are undominated.
  - *Subcase 2b ($x, y$ lie in different pairs):* by $\sigma$-symmetry, $x \in P_{AB}$ and $y \in P_{BC}$. Let $x' \in P_{AB} \setminus \{x\}$ and $y' \in P_{BC} \setminus \{y\}$ be their false twins. Since $P$ is an independent set, vertex $v$ must dominate $x'$ (forcing $v \in A \cup B$), $y'$ (forcing $v \in B \cup C$), and $P_{CA}$ (forcing $v \in C \cup A$). This is impossible because $(A \cup B) \cap (B \cup C) \cap (C \cup A) = \emptyset$.

- **Case $t = 1$ ($D = \{x, u, v\}$ with $x \in P$ and $u, v \in \{0, \dots, 8\}$).** By $\sigma$-symmetry, assume $x \in P_{AB}$. Since $x$ has no neighbors in $C$, the two vertices $u, v$ must dominate all $3$ vertices of $C$. For every vertex $w \in \{0, \dots, 8\}$, examine $|N_G[w] \cap C|$:
  - if $w = 3k \in A$, then $N_G[w] \cap C = \{(3k - 1) \bmod 9\}$ has size $1$;
  - if $w = 3k + 1 \in B$, then $N_G[w] \cap C = \{3k + 2\}$ has size $1$;
  - if $w = 3k + 2 \in C$, then $N_G[w] \cap C = \{3k + 2\}$ has size $1$ (since $C$ is an independent set).

  Therefore $|(N_G[u] \cup N_G[v]) \cap C| \le 1 + 1 = 2 < 3 = |C|$, leaving at least one vertex of $C$ undominated.

- **Case $t = 0$ ($D = \{u, v, w\} \subseteq \{0, \dots, 8\}$).** Every vertex of $\{0, \dots, 8\}$ has closed neighborhood of size $3$ in $C_9$. To cover all $9$ vertices of $C_9$, the three closed neighborhoods $N_{C_9}[u], N_{C_9}[v], N_{C_9}[w]$ must be pairwise disjoint, which forces $D$ to be one of the three cosets $A = \{0, 3, 6\}$, $B = \{1, 4, 7\}$, or $C = \{2, 5, 8\}$. In these three cases, the twin pair $P_{BC}$, $P_{CA}$, or $P_{AB}$, respectively, has no neighbor in $D$ and is undominated.

Thus no subset of size $3$ dominates $G$, so $\gamma(G) \ge 4$. Combining Parts 1 and 2 gives $\gamma(15, 6) = 4$. Since $\gamma(15, 7) = 3$ (Table 1, p. 2, and the note at the end of Part 1), it follows that $\delta_4(15) = 6$. $\blacksquare$

## Verification Summary

[verify.py](verify.py) (pure integer arithmetic, zero floats/rationals/external packages) independently verifies:
1. $G$ is simple (symmetric, irreflexive), connected, $6$-regular ($\delta(G) = \Delta(G) = 6$), has $n = 15$ vertices and $45$ edges, and matches the exact adjacency list above.
2. The automorphism $\sigma$ preserves all edges and has order $9$ (cycling $A \to B \to C \to A$ and $P_{AB} \to P_{BC} \to P_{CA} \to P_{AB}$).
3. Exhaustive check of all $\binom{15}{3} = 455$ vertex triples: `0` dominating sets of size $3$ (and all $\binom{15}{2} = 105$ pairs and $15$ singletons also fail), plus explicit verification that $D_0 = \{0, 1, 3, 6\}$ dominates all $15$ vertices, confirming $\gamma(G) = 4$.
4. Verification of $|N_G[w] \cap C| = 1$ for all $w \in \{0, \dots, 8\}$, all $9$ vertices of $C_9$ covering pairs as claimed in Case 2, and all $84$ triples in $C_9$ for Case 0.
5. Exact integer verification of the greedy upper-bound recurrences proving $\gamma(15, 6) \le 4$ and $\gamma(15, 7) \le 3$ (matching Theorem 1's $\gamma^*(15, 6) = 4$ and $\gamma^*(15, 7) = 3$).

## Scope and Non-Claims

- Determines $\gamma(15, 6) = 4$ and $\delta_4(15) = 6$.
- Does not resolve $\gamma(16, 5)$ (`*5`) or $\gamma(16, 7)$ (`*4`), the other two asterisked entries of Table 1.
- Makes no uniqueness claim for $G$ among $(15, 6)$-graphs with domination number $4$.
- Internal proof and exact integer verification are not external peer review or a Lean formalization.
