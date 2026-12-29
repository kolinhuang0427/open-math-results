# Proof (YES) — Arc Kayles on General 3-Uniform Hypergraphs Is FPT

**Theorem.** *The round-parameterized Arc Kayles problem on general $3$-uniform hypergraphs — given a finite simple $3$-uniform hypergraph $H = (V, E)$ (where every $e \in E$ satisfies $|e| = 3$) and an integer $r \ge 0$, decide whether Player A has a winning strategy ending the game (with Player B having no available hyperedge) in at most $r$ moves (plies) — is **fixed-parameter tractable (FPT)** in $r$. Specifically, it is solvable deterministically in time*
$$O\!\left((3^{3r} + r^2)\,|E| + |V| + 2^{O(r^2 \log r)}\right),$$
*without assuming the SET property (a pair $\{u, v\}$ may belong to arbitrarily many hyperedges).*

**Notation.** For $W \subseteq V$, say that $W$ is a *hitting set* of $H$ (written $\mathrm{HS}(H, W)$) if $e \cap W \neq \emptyset$ for all $e \in E$, and let $E(H - W) := \{e \in E : e \cap W = \emptyset\}$. Notice that in Arc Kayles, a state with played-edge union $W$ is terminal (the player to move loses) if and only if $E(H - W) = \emptyset$, i.e., $\mathrm{HS}(H, W)$ holds.

We assume $r \ge 1$ (if $r = 0$, Player A cannot win in $0$ plies on Player A's turn, so output **NO**). Set $B := 3r$.

---

## 1. The Alternating Hierarchy $C_0 \subseteq C_1 \subseteq \dots \subseteq C_{2r}$

**Step 0 (Base hitting set).**
Any winning play for Player A that terminates in at most $r$ plies selects pairwise disjoint hyperedges $e_1, \dots, e_s$ ($1 \le s \le r$, $s$ odd) whose union $W = \bigcup_{q=1}^s e_q$ has size $|W| = 3s \le 3r = B$ and satisfies $\mathrm{HS}(H, W)$. Hence, if $H$ has no hitting set of size at most $B$, the answer is immediately **NO**.

Using the standard $3$-way branching algorithm for $3$-Hitting Set (pick any uncovered edge $e \in E$, branch on adding one of its $3$ vertices to the partial hitting set, decrementing budget $k$), we decide in time $O(3^B (|V| + |E|)) = O(3^{3r}(|V| + |E|))$ whether $H$ has a hitting set of size at most $B$, and if so obtain one, $C_0 \subseteq V$ with $|C_0| \le B$. If $C_0 = \emptyset$, then $E = \emptyset$ and Player A has no legal first move, so output **NO**. Assume henceforth $1 \le |C_0| \le B$.

**Step 1 (Iterative expansion).**
Construct sets $C_0 \subseteq C_1 \subseteq \dots \subseteq C_{2r} \subseteq V$ iteratively. For each $i = 0, 1, \dots, 2r - 1$, let $I_i := V \setminus C_i$ (frozen at the start of step $i$) and initialize $C_{i+1} := C_i$:

- **If $i$ is even (*matching step*):** For each $a \in C_0$, define the simple graph
  $$G_a^{(i)} := \bigl(I_i,\ \{\{x, y\} \subseteq I_i : \{a, x, y\} \in E\}\bigr).$$
  Compute greedily a maximal matching $M_a^{(i)}$ in $G_a^{(i)}$, halting early if $|M_a^{(i)}| = B + 1$. If $|M_a^{(i)}| \le B$, add all endpoints $V(M_a^{(i)})$ (at most $2B$ vertices) to $C_{i+1}$.
  *(Note: whenever $|M_a^{(i)}| \le B$, maximality guarantees that $V(M_a^{(i)}) \subseteq C_{i+1}$ is a vertex cover of $G_a^{(i)}$.)*

- **If $i$ is odd (*pair step*):** For each unordered pair $\{a, b\} \subseteq C_i$ satisfying $\{a, b\} \cap C_0 \neq \emptyset$ (with $a \neq b$), define
  $$L_{\{a,b\}}^{(i)} := \{z \in I_i : \{a, b, z\} \in E\}.$$
  If $|L_{\{a,b\}}^{(i)}| \le B$, add all vertices of $L_{\{a,b\}}^{(i)}$ to $C_{i+1}$.

**Size bound.** Write $c_i := |C_i|$ (with $1 \le c_0 \le B$).
- For even $i = 2j$: each $a \in C_0$ adds at most $2B$ vertices, so
  $$c_{2j+1} \le c_{2j} + |C_0| \cdot 2B \le c_{2j} + 2B^2 \le (2B^2 + 1) c_{2j}.$$
- For odd $i = 2j + 1$: the number of unordered pairs $\{a, b\} \subseteq C_{2j+1}$ meeting $C_0$ is at most $|C_0| \cdot (c_{2j+1} - 1) \le B c_{2j+1}$, and each adds at most $B$ vertices, so
  $$c_{2j+2} \le c_{2j+1} + B^2 c_{2j+1} = (B^2 + 1) c_{2j+1} \le (2B^2 + 1)^2 c_{2j}.$$

By induction on $j$,
$$|C_{2r}| \le B (2B^2 + 1)^{2r} = 3r (18r^2 + 1)^{2r} = 2^{O(r \log r)}.$$

---

## 2. Two Structural Equivalence Lemmas

**Lemma 1 (Hitting-Set Sufficiency on $C_2$).**
*For every $W \subseteq V$ with $|W| \le B$,*
$$\mathrm{HS}(H, W) \iff \mathrm{HS}(H, W \cap C_2).$$

*Proof.* ($\Leftarrow$) Immediate from $W \cap C_2 \subseteq W$.

($\Rightarrow$) Assume $\mathrm{HS}(H, W)$ with $|W| \le B$, and let $f \in E$ be arbitrary. If $f \subseteq C_2$, then $f \cap (W \cap C_2) = f \cap W \neq \emptyset$. Otherwise, $f$ contains some vertex $w \in I_2 = V \setminus C_2$. Since $C_0$ is a hitting set of $H$, $f$ contains some $a \in C_0$; write $f = \{a, b, w\}$ (with $a, b, w$ distinct, and $a \in C_0 \subseteq C_1 \subseteq C_2$).

- **Case 1: $|M_a^{(0)}| > B$.** Because $M_a^{(0)}$ consists of at least $B + 1$ pairwise disjoint pairs in $I_0$ and $|W| \le B$, some pair $\{x, y\} \in M_a^{(0)}$ is disjoint from $W$. Since $\{a, x, y\} \in E$ and $\mathrm{HS}(H, W)$ holds, we must have $a \in W$. As $a \in C_0 \subseteq C_2$, $a \in f \cap (W \cap C_2)$.
- **Case 2: $|M_a^{(0)}| \le B$.** Then $V(M_a^{(0)}) \subseteq C_1$ is a vertex cover of $G_a^{(0)}$. If $b \in I_0$, then since $w \in I_2 \subseteq I_1 \subseteq I_0$, $\{b, w\}$ is an edge of $G_a^{(0)}$; as $w \notin C_1 \supseteq V(M_a^{(0)})$, we must have $b \in V(M_a^{(0)}) \subseteq C_1$. If instead $b \in C_0$, then also $b \in C_1$. In both cases, $a \in C_0$, $b \in C_1$ ($a \neq b$), and $w \in I_2 \subseteq I_1$, so $w \in L_{\{a,b\}}^{(1)}$. Because $w \notin C_2$, step $i = 1$ did not add $L_{\{a,b\}}^{(1)}$ to $C_2$, which implies $|L_{\{a,b\}}^{(1)}| > B$. Since $|W| \le B$, there exists $w' \in L_{\{a,b\}}^{(1)} \setminus W$. Then $\{a, b, w'\} \in E$ must hit $W$, forcing $W \cap \{a, b\} \neq \emptyset$. Since $\{a, b\} \subseteq C_1 \subseteq C_2$, $f$ intersects $W \cap C_2$. $\square$

---

**Lemma 2 (Playable-Signature Equivalence).**
*For every $j \in \{0, 1, \dots, r - 1\}$, every $W \subseteq V$ with $|W| \le B - 1$, and every nonempty subset $S \subseteq C_{2j}$ with $|S| \le 3$,*
$$\bigl(\exists e \in E : e \cap C_{2j} = S \land e \cap W = \emptyset\bigr) \iff \bigl(\exists e \in E : e \cap C_{2j} = S \land e \cap (W \cap C_{2j+2}) = \emptyset\bigr).$$

*Proof.* ($\Rightarrow$) Immediate from $W \cap C_{2j+2} \subseteq W$.

($\Leftarrow$) Suppose $e \in E$ satisfies $e \cap C_{2j} = S$ and $e \cap (W \cap C_{2j+2}) = \emptyset$. Because $C_0 \subseteq C_{2j}$ is a hitting set of $H$, $S$ contains at least one vertex $a \in C_0$. Note also that $S \subseteq C_{2j} \subseteq C_{2j+2}$, so $S \cap W = \emptyset$ (in particular, $a \notin W$). We distinguish three cases according to $|S|$:

- **Case $|S| = 3$:** Then $e = S \subseteq C_{2j} \subseteq C_{2j+2}$, so $e \cap W = \emptyset$ already holds.
- **Case $|S| = 2$:** Write $S = \{a, b\}$ with $a \in C_0$, $b \in C_{2j} \setminus \{a\}$, and $e = \{a, b, z\}$ with $z \in I_{2j}$. If $z \in C_{2j+2}$, then $e \subseteq C_{2j+2}$ and hence $e \cap W = \emptyset$. Otherwise $z \in I_{2j+2} \subseteq I_{2j+1}$, so $z \in L_{\{a,b\}}^{(2j+1)}$ (as $b \in C_{2j} \subseteq C_{2j+1}$). Since $z \notin C_{2j+2}$, step $2j + 1$ did not add $L_{\{a,b\}}^{(2j+1)}$, whence $|L_{\{a,b\}}^{(2j+1)}| > B$. As $|W| \le B - 1 < B$, there exists $z' \in L_{\{a,b\}}^{(2j+1)} \setminus W$. Set $e' := \{a, b, z'\} \in E$. Because $z' \in I_{2j+1} \subseteq I_{2j}$, we have $e' \cap C_{2j} = \{a, b\} = S$, and since $a, b, z' \notin W$, we have $e' \cap W = \emptyset$.
- **Case $|S| = 1$:** Here $S = \{a\}$ with $a \in C_0$, and $e = \{a, z, w\}$ with $z, w \in I_{2j}$ (so $\{z, w\}$ is an edge of $G_a^{(2j)}$).
  - *Subcase $|M_a^{(2j)}| > B$:* Since $M_a^{(2j)}$ consists of at least $B + 1$ pairwise disjoint edges of $G_a^{(2j)}$ on $I_{2j}$ and $|W| \le B - 1 < B$, there exists $\{z', w'\} \in M_a^{(2j)}$ disjoint from $W$. Then $e' := \{a, z', w'\} \in E$ satisfies $e' \cap C_{2j} = \{a\} = S$ and $e' \cap W = \emptyset$.
  - *Subcase $|M_a^{(2j)}| \le B$:* Then $V(M_a^{(2j)}) \subseteq C_{2j+1}$ is a vertex cover of $G_a^{(2j)}$, so at least one of $z, w$ — say $z$ — belongs to $C_{2j+1} \subseteq C_{2j+2}$. Since $e \cap (W \cap C_{2j+2}) = \emptyset$, we have $z \notin W$. If $w \in C_{2j+2}$, then $e \subseteq C_{2j+2}$ and hence $e \cap W = \emptyset$. Otherwise $w \in I_{2j+2} \subseteq I_{2j+1}$, so $w \in L_{\{a,z\}}^{(2j+1)}$ (as $a \in C_0$ and $z \in C_{2j+1}$). Because $w \notin C_{2j+2}$, we have $|L_{\{a,z\}}^{(2j+1)}| > B > |W|$, so there exists $w' \in L_{\{a,z\}}^{(2j+1)} \setminus W$. Set $e' := \{a, z, w'\} \in E$. Since $z \in I_{2j}$ and $w' \in I_{2j+1} \subseteq I_{2j}$, we have $e' \cap C_{2j} = \{a\} = S$, and since $a, z, w' \notin W$, we have $e' \cap W = \emptyset$. $\square$

---

## 3. Exact Game Reduction and Backward Induction

For $t \in \{0, 1, \dots, r\}$ and any set $W \subseteq V$ with $|W| \le 3(r - t)$ representing the union of the $r - t$ hyperedges played so far, let $\mathrm{turn}(t) := \mathrm{A}$ if $r - t$ is even and $\mathrm{turn}(t) := \mathrm{B}$ if $r - t$ is odd. Define the Boolean value $\mathrm{Win}(t, W)$ ("Player A has a winning strategy from $W$ ending with Player B unable to move within at most $t$ additional plies") recursively:
- If $\mathrm{turn}(t) = \mathrm{B}$:
  $$\mathrm{Win}(t, W) := \mathrm{HS}(H, W) \;\lor\; \Bigl(t \ge 1 \;\land\; \forall e \in E(H - W),\ \mathrm{Win}(t - 1, W \cup e)\Bigr).$$
- If $\mathrm{turn}(t) = \mathrm{A}$:
  $$\mathrm{Win}(t, W) := \neg\mathrm{HS}(H, W) \;\land\; \bigl(t \ge 1\bigr) \;\land\; \Bigl(\exists e \in E(H - W),\ \mathrm{Win}(t - 1, W \cup e)\Bigr).$$

Clearly Player A wins the original game on $H$ within at most $r$ plies iff $\mathrm{Win}(r, \emptyset) = \mathrm{true}$.

**Proposition (State Compression).**
*For every $t \in \{0, 1, \dots, r - 1\}$ and all $W, W' \subseteq V$ with $|W|, |W'| \le 3(r - t)$,*
$$W \cap C_{2t+2} = W' \cap C_{2t+2} \implies \mathrm{Win}(t, W) = \mathrm{Win}(t, W').$$

*Proof.* By induction on $t$.

- **Base case $t = 0$:** Here $|W|, |W'| \le 3r = B$ and $W \cap C_2 = W' \cap C_2$. If $\mathrm{turn}(0) = \mathrm{A}$, both sides are $\mathrm{false}$. If $\mathrm{turn}(0) = \mathrm{B}$, then $\mathrm{Win}(0, W) = \mathrm{HS}(H, W) = \mathrm{HS}(H, W \cap C_2) = \mathrm{HS}(H, W' \cap C_2) = \mathrm{HS}(H, W') = \mathrm{Win}(0, W')$ by Lemma 1.

- **Inductive step ($t - 1 \to t$, for $1 \le t \le r - 1$):** Assume $W \cap C_{2t+2} = W' \cap C_{2t+2}$ with $|W|, |W'| \le 3(r - t) \le 3r - 3 \le B - 1$.
  1. Since $C_2 \subseteq C_{2t+2}$, we have $W \cap C_2 = W' \cap C_2$, so Lemma 1 gives $\mathrm{HS}(H, W) = \mathrm{HS}(H, W')$.
  2. Consider the playable signature sets
     $$\mathrm{Sig}_{2t}(W) := \{e \cap C_{2t} : e \in E(H - W)\}, \qquad \mathrm{Sig}_{2t}(W') := \{e \cap C_{2t} : e \in E(H - W')\}.$$
     Every $e \in E$ hits $C_0 \subseteq C_{2t}$, so every signature $S$ satisfies $S \subseteq C_{2t}$ and $1 \le |S| \le 3$. Applying Lemma 2 with $j = t$ to both $W$ and $W'$ (using $W \cap C_{2t+2} = W' \cap C_{2t+2}$ and $|W|, |W'| \le B - 1$) yields
     $$\mathrm{Sig}_{2t}(W) = \mathrm{Sig}_{2t}(W') = \{e \cap C_{2t} : e \in E,\ e \cap (W \cap C_{2t+2}) = \emptyset\}.$$
  3. For any $S \in \mathrm{Sig}_{2t}(W)$ and any $e \in E(H - W)$, $e' \in E(H - W')$ with $e \cap C_{2t} = e' \cap C_{2t} = S$, we have $|W \cup e|, |W' \cup e'| \le 3(r - t) + 3 = 3(r - (t - 1))$ and
     $$(W \cup e) \cap C_{2t} = (W \cap C_{2t}) \cup S = (W' \cap C_{2t}) \cup S = (W' \cup e') \cap C_{2t}$$
     (since $C_{2t} \subseteq C_{2t+2}$). By the induction hypothesis at $t - 1$ (whose level set is $C_{2(t-1)+2} = C_{2t}$),
     $$\mathrm{Win}(t - 1, W \cup e) = \mathrm{Win}(t - 1, W' \cup e').$$
  Combining (1)–(3), both the $\mathrm{turn}(t) = \mathrm{A}$ and $\mathrm{turn}(t) = \mathrm{B}$ recurrences evaluate identically on $W$ and $W'$. $\square$

---

## 4. The FPT Algorithm and Running Time

Define the deduplicated trace set
$$E_{\mathrm{red}} := \{e \cap C_{2r} : e \in E\}.$$
Every $\tilde{e} \in E_{\mathrm{red}}$ is a nonempty subset of $C_{2r}$ of size $1, 2$, or $3$, so $|E_{\mathrm{red}}| \le |C_{2r}| + \binom{|C_{2r}|}{2} + \binom{|C_{2r}|}{3} \le |C_{2r}|^3 = 2^{O(r \log r)}$. Because $C_2 \subseteq C_{2t} \subseteq C_{2t+2} \subseteq C_{2r}$ for all $0 \le t \le r - 1$:
- for any $A \subseteq C_{2t+2}$, $\mathrm{HS}(H, A \cap C_2) \iff \forall \tilde{e} \in E_{\mathrm{red}},\ \tilde{e} \cap (A \cap C_2) \neq \emptyset$;
- for any $A \subseteq C_{2t+2}$, $\mathrm{Sig}_{2t}(A) = \{\tilde{e} \cap C_{2t} : \tilde{e} \in E_{\mathrm{red}},\ \tilde{e} \cap A = \emptyset\}$.

The algorithm computes:
1. $C_0$ via $3$-Hitting Set (returning **NO** if none exists or $C_0 = \emptyset$);
2. the hierarchy $C_0 \subseteq C_1 \subseteq \dots \subseteq C_{2r}$ and deduplicated $E_{\mathrm{red}}$;
3. $\mathrm{Solve}(r, \emptyset)$: return $\exists S \in \{\tilde{e} : \tilde{e} \in E_{\mathrm{red}}\},\ \mathrm{Solve}(r - 1, S)$, where for $0 \le t \le r - 1$ and $A \subseteq C_{2t+2}$:
   - if $\mathrm{turn}(t) = \mathrm{B}$: return $\mathrm{true}$ if $\mathrm{HS}(E_{\mathrm{red}}, A \cap C_2)$; else $\mathrm{false}$ if $t = 0$; else $\forall S \in \mathrm{Sig}_{2t}(A),\ \mathrm{Solve}(t - 1, (A \cap C_{2t}) \cup S)$;
   - if $\mathrm{turn}(t) = \mathrm{A}$: return $\mathrm{false}$ if $t = 0$ or $\mathrm{HS}(E_{\mathrm{red}}, A \cap C_2)$; else $\exists S \in \mathrm{Sig}_{2t}(A),\ \mathrm{Solve}(t - 1, (A \cap C_{2t}) \cup S)$.

By the Proposition (and Lemma 2 at $t = r$ trivially since $W = \emptyset$ implies $\mathrm{Sig}_{2r}(\emptyset) = E_{\mathrm{red}}$), $\mathrm{Solve}(r, \emptyset) = \mathrm{Win}(r, \emptyset)$ exactly.

**Deterministic running time.**
- Step 1 takes $O(3^{3r}(|V| + |E|))$ time.
- Step 2 builds $C_1, \dots, C_{2r}$: each even step scans $E$ once per $a \in C_0$ (using a reusable boolean `used` array over $V$, reset only at touched entries), taking $O(B |E|) = O(r |E|)$ time; each odd step scans $E$ once, records up to $B + 1$ vertices per pair $\{a, b\} \subseteq C_i$ meeting $C_0$ (using a flat array indexed by $(\mathrm{idx}_{C_0}(a), \mathrm{idx}_{C_i}(b))$ in $C_0 \times C_i$), and copies sets of size $\le B$ into $C_{i+1}$, taking $O(|E| + B^2 |C_{2r}|)$ time. Over all $2r$ steps this is $O(r^2 |E| + |V| + r^3 |C_{2r}|)$. Mapping each $e \in E$ to its sorted tuple of at most $3$ vertices in $\{0, \dots, |C_{2r}| - 1\}$ (sentinel $|C_{2r}|$ for missing slots) and deduplicating via $3$-pass counting sort computes $E_{\mathrm{red}}$ deterministically in $O(|E| + |C_{2r}|)$ time.
- Step 3 makes a recursion tree of depth $r$ and branching factor at most $|E_{\mathrm{red}}| \le |C_{2r}|^3$, spending $O(r |E_{\mathrm{red}}|)$ time per node (for set membership and deduplicating $\mathrm{Sig}_{2t}(A)$), for total time $O(r |C_{2r}|^{3r+3}) = 2^{O(r^2 \log r)}$.

Summing all three steps yields deterministic running time
$$O\!\left((3^{3r} + r^2)\,|E| + |V| + 2^{O(r^2 \log r)}\right),$$
establishing fixed-parameter tractability (in fact linear FPT in the input size).

---

## 5. Immediate Corollaries (Alternative Parameterizations)

1. **At most $r$ full rounds ($2r$ plies).** Applying the theorem with $r' = 2r$ decides whether Player A wins within at most $r$ rounds (each player making up to $r$ moves) in deterministic time $O((3^{6r} + r^2)|E| + |V| + 2^{O(r^2 \log r)})$.
2. **Exact $r$-th ply termination.** Removing the early $\mathrm{HS}(H, W)$ shortcut in $\mathrm{Win}(t, W)$ for $t > 0$ (i.e., checking $\mathrm{HS}(H, W)$ only at $t = 0$, and returning $\mathrm{false}$ if Player B cannot move early) decides whether Player A has a winning strategy forcing termination on exactly the $r$-th ply, with the exact same hierarchy and time bound.
3. **Unrestricted full game parameterized by minimum hitting-set size $\tau(H)$.** Find a minimum hitting set $C_0$ of size $\tau$ by iterative deepening in $O(3^\tau(|V| + |E|))$ time. Every play selects pairwise disjoint edges each intersecting $C_0$, so every play terminates in at most $\tau$ plies with $|W| \le 3\tau$; in particular, after $\tau$ plies, $W$ must contain all of $C_0$ and hence satisfies $\mathrm{HS}(H, W)$. Running the exact same hierarchy with $r := \tau$ and $B := 3\tau$ and the full-game recurrence (identical to $\mathrm{Win}$, except $\mathrm{HS}(H, W)$ is returned as $\mathrm{true}$ on Player B's turn and $\mathrm{false}$ on Player A's turn for all $t \ge 0$) decides the winner of unrestricted Arc Kayles on $H$ in deterministic time $O((3^\tau + \tau^2)|E| + |V| + 2^{O(\tau^2 \log \tau)})$.

All constructions, Lemmas 1–2, Proposition, and Corollaries 2–3 are exhaustively checked in exact zero-float arithmetic in [verify.py](verify.py) (`ALL SUITES PASS`). $\blacksquare$
