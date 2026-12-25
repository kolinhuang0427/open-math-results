# Counterexample to the Converse of Question 29 in Simplicial Nim

## Theorem 1

The converse of Question 29 in D. Horrocks (*E-JC* **17**, 2010, #R84, p. 12; Question 9.1 of Ehrenborg–Steingrímsson, *E-JC* **3**, 1996, #R9) is **false**: there exist a finite simplicial complex $\Delta$ and a position $\mathbf{x} \in \mathbb{Z}_{\ge 0}^{V}$ such that $2 \cdot \mathbf{x}$ is a $\mathcal{P}$-position of $\Delta$ while $\mathbf{x}$ is **not** a $\mathcal{P}$-position of $\Delta$.

Specifically, let $\Delta$ be the **house graph** complex on $V = \{1, 2, 3, 4, 5\}$, whose facets are the $6$ edges
$$\{1, 2\},\quad \{2, 3\},\quad \{3, 4\},\quad \{4, 5\},\quad \{5, 1\},\quad \{1, 3\}$$
(so the nonempty faces of $\Delta$ are the $5$ singletons $\{1\}, \{2\}, \{3\}, \{4\}, \{5\}$ and these $6$ edges), and let
$$\mathbf{x} = (2, 2, 3, 3, 1), \qquad 2 \cdot \mathbf{x} = (4, 4, 6, 6, 2).$$
Then:
1. $2 \cdot \mathbf{x} = (4, 4, 6, 6, 2)$ **is** a $\mathcal{P}$-position of $\Delta$.
2. $\mathbf{x} = (2, 2, 3, 3, 1)$ is **not** a $\mathcal{P}$-position of $\Delta$ (moving along the face $\{2, 3\}$ by subtracting $(0, 1, 2, 0, 0)$ yields the $\mathcal{P}$-position $\mathbf{y} = (2, 1, 1, 3, 1)$).

*(Consistent with Horrocks's observation on p. 12, this also forces the forward implication to fail on $\Delta$: from the $\mathcal{P}$-position $2 \cdot \mathbf{x}$, subtracting $(0, 2, 4, 0, 0)$ along $\{2, 3\}$ reaches $2 \cdot \mathbf{y} = (4, 2, 2, 6, 2)$, which is therefore an $\mathcal{N}$-position — indeed, removing $(0, 0, 1, 2, 0)$ along $\{3, 4\}$ moves $2 \cdot \mathbf{y}$ to the $\mathcal{P}$-position $(4, 2, 1, 4, 2)$.)*

---

## Proof via Exact Finite Kernel Certificate

### 1. Kernel Uniqueness Lemma

Consider the finite downward-closed box of positions
$$B := \{0, 1, 2, 3, 4\} \times \{0, 1, 2, 3, 4\} \times \{0, 1, 2, 3, 4, 5, 6\} \times \{0, 1, 2, 3, 4, 5, 6\} \times \{0, 1, 2\},$$
which contains $|B| = 5 \cdot 5 \cdot 7 \cdot 7 \cdot 3 = 3{,}675$ positions. Because every legal move in Simplicial Nim strictly decreases at least one coordinate and never increases any coordinate, $B$ is closed under all legal moves: every move starting in $B$ stays in $B$. Hence whether a position $\mathbf{z} \in B$ is a $\mathcal{P}$-position of $\Delta$ depends only on the finite directed acyclic game graph $(B, \to)$.

For a finite acyclic game graph $(B, \to)$, a subset $K \subseteq B$ is a **kernel** if:
1. **(Internal stability)** For all $\mathbf{a}, \mathbf{b} \in K$, there is no legal move $\mathbf{a} \to \mathbf{b}$.
2. **(External dominance)** For every $\mathbf{z} \in B \setminus K$, there exists $\mathbf{a} \in K$ with a legal move $\mathbf{z} \to \mathbf{a}$.

**Lemma.** The set $\mathcal{P}_B$ of all $\mathcal{P}$-positions in $B$ is the unique kernel of $(B, \to)$.

*Proof.* By definition of $\mathcal{P}$-positions in normal play, $\mathcal{P}_B$ satisfies (1) and (2). Conversely, let $K$ be any kernel. We prove $\mathbf{z} \in K \iff \mathbf{z} \in \mathcal{P}_B$ by strong induction on the chip sum $s(\mathbf{z}) = z_1 + z_2 + z_3 + z_4 + z_5$. If every legal move from $\mathbf{z}$ lands in $B \setminus \mathcal{P}_B$ (so $\mathbf{z} \in \mathcal{P}_B$; this includes the base case $\mathbf{z} = (0,0,0,0,0)$, which has no legal moves), then by the induction hypothesis every move from $\mathbf{z}$ lands in $B \setminus K$, so (2) forces $\mathbf{z} \in K$. If some legal move $\mathbf{z} \to \mathbf{a}$ reaches $\mathbf{a} \in \mathcal{P}_B$ (so $\mathbf{z} \notin \mathcal{P}_B$), then by the induction hypothesis $\mathbf{a} \in K$, so (1) forces $\mathbf{z} \notin K$. $\square$

---

### 2. Explicit 93-Element Kernel $K \subseteq B$

Let $K \subseteq B$ be the following explicit set of $93$ positions (listed in order of increasing chip sum, then lexicographically):

```text
Sum  0: (0,0,0,0,0)
Sum  2: (0,0,1,0,1), (0,1,0,0,1), (0,1,0,1,0), (1,0,0,1,0)
Sum  3: (1,1,1,0,0)
Sum  4: (0,0,2,0,2), (0,1,1,0,2), (0,2,0,0,2), (0,2,0,1,1), (0,2,0,2,0), (1,0,1,1,1), (1,1,0,2,0), (2,0,0,2,0)
Sum  6: (0,3,0,1,2), (0,3,0,2,1), (0,3,0,3,0), (1,0,2,1,2), (1,2,0,3,0), (1,2,2,0,1), (2,0,1,2,1), (2,1,0,3,0), (2,2,1,1,0), (2,2,2,0,0), (3,0,0,3,0)
Sum  7: (1,1,2,2,1), (1,2,1,1,2), (1,2,1,2,1), (2,1,1,1,2), (2,1,2,1,1)
Sum  8: (0,4,0,2,2), (0,4,0,3,1), (0,4,0,4,0), (1,3,0,4,0), (2,0,2,2,2), (2,1,1,3,1), (2,2,0,4,0), (3,0,1,3,1), (3,1,0,4,0), (4,0,0,4,0)
Sum  9: (1,1,3,2,2), (1,3,1,2,2), (1,3,1,3,1), (1,3,3,0,2), (2,3,3,0,1), (3,1,1,2,2), (3,3,1,2,0), (3,3,2,1,0), (3,3,3,0,0)
Sum 10: (1,4,0,5,0), (2,3,0,5,0), (3,0,2,3,2), (3,1,1,4,1), (3,2,0,5,0), (4,0,1,4,1), (4,1,0,5,0)
Sum 11: (1,4,1,3,2), (1,4,1,4,1), (2,3,1,4,1), (3,2,1,3,2)
Sum 12: (2,2,3,3,2), (2,2,3,4,1), (2,3,2,3,2), (2,4,0,6,0), (2,4,4,0,2), (3,2,1,5,1), (3,3,0,6,0), (3,3,4,1,1), (3,4,3,1,1), (3,4,4,0,1), (4,0,2,4,2), (4,1,1,5,1), (4,2,0,6,0), (4,2,2,3,1), (4,3,3,1,1), (4,4,1,3,0), (4,4,2,2,0), (4,4,3,1,0), (4,4,4,0,0)
Sum 13: (2,4,1,5,1), (4,1,3,3,2), (4,2,1,4,2)
Sum 14: (2,4,2,4,2), (4,1,2,5,2), (4,2,1,6,1), (4,2,4,2,2)
Sum 15: (3,4,1,6,1), (3,4,5,1,2), (4,3,1,5,2)
Sum 16: (3,4,2,5,2), (4,4,5,2,1)
Sum 17: (3,3,5,4,2)
Sum 22: (4,4,6,6,2)
```

*(Note the striking gap: no position in $K$ has chip sum $18, 19, 20,$ or $21$, and $(4,4,6,6,2)$ is the unique element of $K$ at sum $22$.)*

### 3. Verification of Conditions (1), (2), and the Counterexample

In [verify.py](verify.py) (exact pure-integer arithmetic, zero external libraries):
1. **Rule sanity check (Suite 0):** Reproduces Horrocks's own p. 12 counterexample to the forward direction on the 5-vertex tree with edges $\{1,2\}, \{2,3\}, \{3,4\}, \{3,5\}$, confirming that $(2,1,2,1,1)$ is a $\mathcal{P}$-position, $(4,2,4,2,2)$ is an $\mathcal{N}$-position, and $(4,1,3,2,2)$ is a $\mathcal{P}$-position.
2. **Kernel verification (Suite 1):** Checks directly from the literal $11$-face set of $\Delta$ (all $5$ singletons and $6$ edges of the house graph) that:
   - $K \subseteq B$ has $|K| = 93$ distinct tuples,
   - **(Internal stability)** none of the $\binom{93}{2} = 4{,}278$ pairs in $K$ is connected by a legal move (equivalently, for every $\mathbf{a} \neq \mathbf{b}$ in $K$ with $\mathbf{a} \le \mathbf{b}$, the support $\{i : a_i < b_i\}$ is not a face of $\Delta$),
   - **(External dominance)** every single one of the $3{,}675 - 93 = 3{,}582$ positions in $B \setminus K$ has at least one legal move to a position in $K$.
3. **Independent DP cross-check (Suite 2):** Computes $\mathcal{P}_B$ independently from scratch in ascending sum order with zero reference to $K$, and verifies $\mathcal{P}_B = K$ identically.
4. **Conclusion for $\mathbf{x}$ and $2 \cdot \mathbf{x}$:**
   - $2 \cdot \mathbf{x} = (4, 4, 6, 6, 2) \in K = \mathcal{P}_B$ (in particular, all $142$ legal moves from $(4, 4, 6, 6, 2)$ reach positions in $B \setminus K$, each admitting a winning reply in $K$).
   - $\mathbf{x} = (2, 2, 3, 3, 1) \notin K = \mathcal{P}_B$, with explicit winning move
     $$(2, 2, 3, 3, 1) \xrightarrow{\{2, 3\},\; -(0, 1, 2, 0, 0)} (2, 1, 1, 3, 1) \in K = \mathcal{P}_B.$$
   - Therefore $2 \cdot \mathbf{x}$ is a $\mathcal{P}$-position of $\Delta$ while $\mathbf{x}$ is not, disproving the converse of Question 29. $\blacksquare$

*(Quick direct check that $\mathbf{x} = (2, 2, 3, 3, 1)$ is an $\mathcal{N}$-position and $\mathbf{y} = (2, 1, 1, 3, 1)$ is a $\mathcal{P}$-position: $\mathbf{y}$ is reachable from $\mathbf{x}$ via face $\{2, 3\}$, and there are exactly $11$ strict sub-positions $\mathbf{a} < \mathbf{y}$ in $K$ ($12$ including $\mathbf{y}$ itself), whose difference supports $\{i : a_i < y_i\}$ are:*
- *$(0,0,0,0,0) \mapsto \{1,2,3,4,5\}$, $(0,0,1,0,1) \mapsto \{1,2,4\}$, $(0,1,0,0,1) \mapsto \{1,3,4\}$, $(0,1,0,1,0) \mapsto \{1,3,4,5\}$,*
- *$(1,0,0,1,0) \mapsto \{1,2,3,4,5\}$, $(1,1,1,0,0) \mapsto \{1,4,5\}$, $(1,0,1,1,1) \mapsto \{1,2,4\}$, $(1,1,0,2,0) \mapsto \{1,3,4,5\}$,*
- *$(2,0,0,2,0) \mapsto \{2,3,4,5\}$, $(2,0,1,2,1) \mapsto \{2,4\}$, $(2,1,0,3,0) \mapsto \{3,5\}$.*

*None of these $11$ sets is a face of the house graph $\Delta$, so no legal move leaves $\mathbf{y}$ into $K = \mathcal{P}_B$.)*

---

## Scope and Non-Claims

- This counterexample settles the open converse of Question 29 in Horrocks (*E-JC* **17**, 2010, #R84, p. 12; Ehrenborg–Steingrímsson *E-JC* **3**, 1996, #R9, Question 9.1), restated in [TARGET.md](TARGET.md), in the **negative** (`NO`).
- It makes no claim of global minimality in vertex count, edge count, or chip sum among all counterexamples, nor does it characterize which simplicial complexes $\Delta$ satisfy the converse of Question 29.
- This is an internally audited proof via a complete finite kernel certificate verified by exact pure-integer computation in [verify.py](verify.py), not external peer review and not formalized in Lean 4.
