# Disproof of Conjecture 20: 1-Degenerated Connected Hypergraphs Need Not Be 2-Cordial

We disprove **Conjecture 20** (Section 5, p. 13) of Michał Tuczyński, Przemysław Wenus, and Krzysztof Węsek, *"On cordial labeling of hypertrees"*, *DMTCS* **21**:4 (2019), #1, pp. 1–14 (`doi:10.23638/dmtcs-21-4-1`), which states:

> "All 1-degenerated connected hypergraphs are 2-cordial."

The counterexamples are finite, simple (distinct edges of cardinality at least $2$), connected, have no isolated vertices, and satisfy 1-degeneracy under the paper's exact definition (p. 13): every nonempty subhypergraph $H' = (V', E')$ (with $V' \subseteq V$, $E' \subseteq E$, and $e \subseteq V'$ for all $e \in E'$) contains a vertex of degree at most $1$. All claims are verified by exact pure-integer computation in [verify.py](verify.py).

---

## 1. Parity Obstruction Lemma

**Lemma.** Let $H = (V, E)$ be a finite hypergraph with $n = |V| \equiv 2 \pmod 4$, $m = |E| \equiv 0 \pmod 4$, and $d(v)$ odd for every $v \in V$. Then $H$ is **not** 2-cordial.

*Proof.* Suppose for contradiction that $f : V \to \mathbb{Z}_2$ is a 2-cordial labeling of $H$.
- Since $n = 4k + 2$ is even, $|n_0(f) - n_1(f)| \le 1$ forces $n_0(f) = n_1(f) = 2k + 1$, so
  $$\sum_{v \in V} f(v) \equiv n_1(f) = 2k + 1 \equiv 1 \pmod 2.$$
- Since $m = 4r$ is even, $|m_0(f) - m_1(f)| \le 1$ forces $m_0(f) = m_1(f) = 2r$, so
  $$\sum_{e \in E} f(e) \equiv m_1(f) = 2r \equiv 0 \pmod 2.$$
- On the other hand, double-counting incidences gives
  $$\sum_{e \in E} f(e) = \sum_{e \in E} \sum_{v \in e} f(v) = \sum_{v \in V} d(v) f(v) \equiv \sum_{v \in V} f(v) \equiv 1 \pmod 2,$$
  since $d(v) \equiv 1 \pmod 2$ for every $v \in V$.

This contradicts $0 \not\equiv 1 \pmod 2$. $\square$

---

## 2. Explicit Counterexamples

### Primary Minimal Counterexample (`CE1`: $n = 6$, $m = 4$)

Let $H_1 = (V, E)$ with $V = \{0, 1, 2, 3, 4, 5\}$ and
$$E = \{e_1, e_2, e_3, e_4\}, \quad e_1 = \{0, 1, 2\},\; e_2 = \{0, 1, 3\},\; e_3 = \{0, 4\},\; e_4 = \{1, 5\}.$$

1. **Simple, $|e| \ge 2$, no isolated vertices:** the four edges are pairwise distinct with cardinalities $3, 3, 2, 2$, and their union is $V$.
2. **Connected:** vertex $0$ shares edges with $1, 2, 3, 4$, and vertex $1$ shares $e_4$ with $5$.
3. **1-degenerate:** vertices $2, 3, 4, 5$ have degree $1$ and lie uniquely in $e_1, e_2, e_3, e_4$ respectively. Hence in any nonempty subhypergraph $H' = (V', E')$, if $E' \ne \emptyset$ then picking any $e_i \in E'$ gives the private vertex $i + 1 \in V'$ of degree $1$ in $H'$; if $E' = \emptyset$ then every vertex in $V'$ has degree $0 \le 1$.
4. **Not 2-cordial:** $n = 6 \equiv 2 \pmod 4$, $m = 4 \equiv 0 \pmod 4$, and vertex degrees are $(d(0), d(1), d(2), d(3), d(4), d(5)) = (3, 3, 1, 1, 1, 1)$, all odd. By the Lemma, $H_1$ is not 2-cordial (also verified exhaustively: $0/64$ labelings are 2-cordial).

*(Note: $H_1$ is not a hypertree because $0 - e_1 - 1 - e_2 - 0$ is a cycle in its incidence graph, matching the authors' remark on p. 13 that 1-degeneracy is strictly wider than being a hyperforest.)*

### 3-Uniform Minimal Counterexample (`CE2`: $n = 6$, $m = 4$)

Let $H_2 = (V, E)$ with $V = \{0, 1, 2, 3, 4, 5\}$ and
$$E = \{e_1, e_2, e_3, e_4\}, \quad e_1 = \{0, 1, 2\},\; e_2 = \{0, 1, 3\},\; e_3 = \{0, 2, 4\},\; e_4 = \{1, 2, 5\}.$$

- Simple, **3-uniform**, connected (every vertex shares an edge with $0$ or $1$, and $0, 1 \in e_1$).
- **1-degenerate:** for any nonempty subhypergraph $H' = (V', E')$, if $e_2 \in E'$ then $3 \in V'$ has degree $1$; else if $e_3 \in E'$ then $4 \in V'$ has degree $1$; else if $e_4 \in E'$ then $5 \in V'$ has degree $1$; else $E' \subseteq \{e_1\}$ so every vertex in $V'$ has degree at most $1$.
- **Not 2-cordial:** $n = 6$, $m = 4$, degrees $(3, 3, 3, 1, 1, 1)$ all odd ($0/64$ labelings are 2-cordial).

### 3-Uniform Linear Counterexample (`CE3`: $n = 14$, $m = 8$)

Let $H_3 = (V, E)$ with $V = \{0, 1, \dots, 13\}$ and
$$E = \{\{0,5,6\},\, \{0,1,7\},\, \{0,2,8\},\, \{1,3,9\},\, \{1,4,10\},\, \{2,3,11\},\, \{2,4,12\},\, \{3,4,13\}\}.$$

- Simple, **3-uniform**, **linear** (every pair of distinct edges shares at most $1$ vertex: on $\{0,1,2,3,4\}$ the pairs are $\{0,1\}, \{0,2\}, \{1,3\}, \{1,4\}, \{2,3\}, \{2,4\}, \{3,4\}$, all distinct; vertices $5, \dots, 13$ have degree $1$), and connected.
- **1-degenerate:** every edge contains a degree-$1$ vertex (from $\{5, \dots, 13\}$), so every nonempty subhypergraph has a vertex of degree at most $1$.
- **Not 2-cordial:** $n = 14 \equiv 2 \pmod 4$, $m = 8 \equiv 0 \pmod 4$, and vertex degrees are $(3, 3, 3, 3, 3, 1^9)$, all odd.

### Infinite Family ($H_k$ for all $k \ge 1$)

For every integer $k \ge 1$, set $n = 4k + 2$, $m = 4k$, $V_k = \{0, 1, \dots, 4k + 1\}$, and
$$E_k = \{\{0, 1, 2\}, \{0, 1, 3\}\} \cup \{\{0, 3 + i\} : 1 \le i \le 2k - 1\} \cup \{\{1, 2k + 2 + i\} : 1 \le i \le 2k - 1\}.$$

- Simple, $|e| \ge 2$, connected, and every edge has a unique degree-$1$ vertex in $\{2, \dots, 4k + 1\}$, hence 1-degenerate.
- Degrees are $d(0) = d(1) = 2 + (2k - 1) = 2k + 1$ (odd) and $d(v) = 1$ (odd) for all $v \ge 2$.
- Since $n = 4k + 2 \equiv 2 \pmod 4$ and $m = 4k \equiv 0 \pmod 4$, the Lemma implies $H_k$ is not 2-cordial for every $k \ge 1$. For $k = 1$, $H_k = \text{CE1}$.

---

## 3. Minimality and Computational Verification

In any 1-degenerate finite hypergraph with all edge sizes at least $2$, repeatedly deleting a vertex of degree at most $1$ (together with its at most one incident edge) removes at most $n - 1$ edges before at most $1$ vertex remains (which can contain no edge of size $\ge 2$); hence $m \le n - 1$. Exhaustive verification over all simple connected 1-degenerate hypergraphs with $|e| \ge 2$ on $n \in \{2, 3, 4, 5\}$ vertices finds $0$ counterexamples, so $n = 6$ is the minimum possible order.

Moreover, $m = 4$ is globally minimal across all orders $n \ge 2$: every connected simple hypergraph $H = (V, E)$ with $|e| \ge 2$ and $m \le 3$ edges is 2-cordial.
- If $m \le 1$, any balanced labeling $f : V \to \mathbb{Z}_2$ trivially satisfies $|m_0(f) - m_1(f)| \le 1$.
- If $m \in \{2, 3\}$, it suffices to find a balanced labeling $f : V \to \mathbb{Z}_2$ giving two distinct edges different labels (then $\{m_0(f), m_1(f)\} = \{1, 1\}$ for $m = 2$ or $\{1, 2\}$ for $m = 3$). Pick distinct $e_1, e_2 \in E$; simplicity implies $D = e_1 \triangle e_2 \neq \emptyset$. If $D \subsetneq V$, set $(e_a, e_b) = (e_1, e_2)$. Otherwise $D = V$, so $e_1, e_2$ are nonempty disjoint sets partitioning $V$; connectedness then forces $m = 3$ with $e_3$ meeting both $e_1$ and $e_2$, so $e_1 \cap e_3 \neq \emptyset$ and $e_1 \neq e_3$, giving $\emptyset \neq e_1 \triangle e_3 \subsetneq V$, and we set $(e_a, e_b) = (e_1, e_3)$. Choose $u \in e_a \triangle e_b$ and $w \in V \setminus (e_a \triangle e_b)$ (hence $u \neq w$ and $n \ge 2$), and take any balanced $f : V \to \mathbb{Z}_2$ with $f(u) \neq f(w)$. Since $f(e_a) + f(e_b) \equiv \sum_{v \in e_a \triangle e_b} f(v) \pmod 2$, if $f(e_a) = f(e_b)$ then swapping $f(u)$ and $f(w)$ preserves vertex balance and flips $f(e_a) + f(e_b)$ by $f(w) - f(u) \equiv 1 \pmod 2$, yielding $f(e_a) \neq f(e_b)$.

[verify.py](verify.py) passes a strict AST self-audit (`AST_SELF_AUDIT=PASS`) using only pure-integer arithmetic:
1. `CHECK_CE1=PASS` — simplicity, connectedness, exhaustive 1-degeneracy over all nonempty subhypergraphs, parity obstruction, and $0/64$ 2-cordial labelings.
2. `CHECK_CE2_3UNIFORM=PASS` — same exhaustive checks for 3-uniform `CE2`.
3. `CHECK_CE3_3UNIF_LINEAR=PASS` — simplicity, 3-uniformity, linearity, connectedness, private degree-1 vertex per edge, peeling 1-degeneracy, parity obstruction, and $0/16{,}384$ 2-cordial labelings.
4. `CHECK_INFINITE_FAMILY=PASS` — verifies $H_k$ for $k = 1, \dots, 5$.
5. `CHECK_MINIMALITY_N2_TO_5=PASS` — confirms $0$ counterexamples on $n \in \{2, 3, 4, 5\}$.

---

## Scope and Non-Claims

- Refutes Conjecture 20 of Tuczyński–Wenus–Węsek (*DMTCS* **21**:4, 2019, #1, p. 13), including for 3-uniform hypergraphs and for 3-uniform linear hypergraphs.
- Leaves Theorem 2 (2-cordiality and 3-cordiality of all hypertrees) and Conjecture 3 ($k$-cordiality of all hypertrees) completely unaffected.
- Does not claim a characterization of which 1-degenerate connected hypergraphs are 2-cordial.
- Not external peer review and not formalized in Lean 4.
