# NP-Completeness of Checking Whether an Automaton Respects Intervals of a Directed Graph

**Target:** Marek Szykuła, *"Checking Whether an Automaton Is Monotonic Is NP-complete"*, `arXiv:1407.5068v3` (*CIAA 2015*, LNCS 9223:279–291, `doi:10.1007/978-3-319-22360-5_23`), Section 4 ("Discussion", `monotonic.tex` L402):

> *"Also, it remains open what is the complexity of checking whether an automaton respects intervals of a directed graph [GK2013]; this is the widest of the classes containing the classes of generalized and weakly monotonic automata."*

**Answer:** **`NP`-complete** — simultaneously for every standard formalization of Grech–Kisielewicz (2013) (`arXiv:1207.2556v1`, *DMTCS* 15(3):61–72, `doi:10.46298/dmtcs.619`), even when input automata are restricted to be strongly connected and congruence-simple.

---

## 1. Exact Definitions and Formalizations

We deal with complete deterministic finite (semi)automata $\mathcal{A} = \langle Q, \Sigma, \delta \rangle$, writing $qa := \delta(q, a)$ and $Sa := \{qa : q \in S\}$ for $q \in Q$, $S \subseteq Q$, $a \in \Sigma$.

### 1.1 Digraph Intervals and Respecting Intervals (Grech–Kisielewicz 2013, `1207.2556/main.tex` §2 L90–132)

Let $D = \langle Q, E \rangle$ be a directed graph on vertex set $Q$.
- A directed path $x = x_0, x_1, \dots, x_k = y$ ($k \ge 0$) in $D$ is **singular** if $x, y \notin \{x_1, \dots, x_{k-1}\}$ (other vertices may repeat).
- For $x, y \in Q$, the **(directed) interval** $[x, y]_D$ (written $[x, y]$ when $D$ is clear) is the set of all vertices $z \in Q$ lying on some singular directed path from $x$ to $y$ in $D$. Note that:
  - $[x, y] \neq \emptyset$ iff there is a directed path from $x$ to $y$ in $D$ (in which case $x, y \in [x, y]$);
  - $[x, x]$ is the strongly connected component (**sc-component**) of $x$ in $D$;
  - for $x \neq y$ and $z \notin \{x, y\}$, $z \in [x, y]$ iff $z$ is reachable from $x$ in $D \setminus \{y\}$ and $y$ is reachable from $z$ in $D \setminus \{x\}$ (concatenating a simple $x \to z$ path in $D \setminus \{y\}$ with a simple $z \to y$ path in $D \setminus \{x\}$ yields a singular $x \to y$ path through $z$, and conversely any singular $x \to y$ path through $z$ splits into an $x \to z$ prefix avoiding $y$ and a $z \to y$ suffix avoiding $x$);
  - self-loops $(v, v)$ do not alter $[x, y]$, sc-components, or weakly connected components (**wc-components**).
- A digraph $D$ is **scc-dense** (`main.tex` L128) if for all $x, y, z$ in the same sc-component of $D$, either $z \in [x, y]$ or $z \in [y, x]$.
- An automaton $\mathcal{A} = \langle Q, \Sigma, \delta \rangle$ **respects the intervals** of $D$ (`main.tex` L97–102) if for every $a \in \Sigma$ and all $x, y \in Q$:
  - **(i)** if $[x, y] \neq \emptyset$, then $[xa, ya] \neq \emptyset$;
  - **(ii)** if both $[x, y] \neq \emptyset$ and $[y, x] \neq \emptyset$, then $[x, y]a \subseteq [xa, ya]$;
  - **(iii)** if $x \neq y$ and $xa = ya$, then $|[x, y]a| \le 1$ or $|[y, x]a| \le 1$.

*(Remark on $x \neq y$ in (iii): Grech–Kisielewicz `main.tex` L101 states "if $xa=ya$, then one of the sets $[x,y]a$ or $[y,x]a$ has at most one element," with $x \neq y$ implicit as confirmed in the proof of Lemma 2.1 (`cond`, L115: "Taking $u$ to be the largest prefix of $w$ such that $xu \neq yu$, and applying (iii) for $xu$ and $yu$") and in the characterization of simple directed cycles at L118: if $x=y$ were permitted, then $[x,x]$ is the whole sc-component, so even the identity transformation on a 3-cycle would fail (iii).)*

Note that an edgeless digraph $D$ (no edges $(u, v)$ with $u \neq v$) has $[x, y] = \emptyset$ for all $x \neq y$ and $[x, x] = \{x\}$, and is vacuously respected by every automaton. Call a digraph $D = \langle Q, E \rangle$ **nontrivial** if it has at least one edge $(u, v) \in E$ with $u \neq v$ (equivalently, the congruence $\sim_{\mathrm{wcc}}(D)$ induced by its wc-components is nontrivial, so the quotient $\mathcal{A}/D := \mathcal{A}/\sim_{\mathrm{wcc}}(D)$ has strictly fewer states than $\mathcal{A}$).

### 1.2 All Five Decision Variants in Grech–Kisielewicz (2013) and Szykuła (2015)

For an input complete DFA $\mathcal{A} = \langle Q, \Sigma, \delta \rangle$ (with $|Q| \ge 2$), the literature uses five closely related formulations of *"$\mathcal{A}$ respects intervals of a directed graph"*:

1. **`IR_conn`** (GK2013 Corollary 4.1, `main.tex` L314–316; Volkov 2025 `2508.15655` Class **A4$^\dag$**, L374): there exists a **weakly connected scc-dense** digraph $D$ on $Q$ whose intervals $\mathcal{A}$ respects.
2. **`IR_nontriv`** (GK2013 Theorem 3.2 `main`, `main.tex` L201–203; Szykuła `monotonic.tex` L57 & L407 — the class giving a strictly smaller quotient $\mathcal{A}/D$ for the Černý reduction and containing all automata preserving a nontrivial partial order): there exists a **nontrivial scc-dense** digraph $D$ on $Q$ whose intervals $\mathcal{A}$ respects.
3. **`IR_any_conn`**: there exists a **weakly connected** digraph $D$ on $Q$ (without requiring `scc-dense`) whose intervals $\mathcal{A}$ respects.
4. **`IR_any_nontriv`**: there exists a **nontrivial** digraph $D$ on $Q$ (without requiring `scc-dense`) whose intervals $\mathcal{A}$ respects.
5. **`IR_chain`** (GK2013 §4 recursive hierarchy $\bigcup_{\ell \ge 0} I_\ell(\mathcal{C}_0)$, `main.tex` L353–368, where $\mathcal{C}_0$ is the class of 1-state automata; with or without requiring each digraph $D_i$ to be scc-dense): there exists a finite chain of quotients $\mathcal{A} = \mathcal{A}_0, \mathcal{A}_1, \dots, \mathcal{A}_\ell$ with $|\mathcal{A}_\ell| = 1$ such that each $\mathcal{A}_{i-1}$ respects the intervals of a (nontrivial) digraph $D_i$ and $\mathcal{A}_i = \mathcal{A}_{i-1}/D_i$.

*(Note: at `main.tex` L358, the inductive clause writes $\ell > 1$ as a typographic slip for $\ell \ge 1$ and leaves `scc-dense` implicit though Corollary 4.3 invokes Theorem 3.2; our Theorem 1 settles both the scc-dense and unrestricted versions of `IR_chain` simultaneously.)*

### 1.3 Oriented Automata (Eppstein 1990; Szykuła 2015, `monotonic.tex` §3 L314–393)

An automaton $\mathcal{A} = \langle Q, \Sigma, \delta \rangle$ is **oriented** if there exists a cyclic order $C = (q_0, q_1, \dots, q_{N-1})$ of $Q$ such that for every $a \in \Sigma$, the sequence $(q_0 a, q_1 a, \dots, q_{N-1} a)$, after removing adjacent duplicate states (treating the last and first entries as adjacent), is a subsequence of some cyclic permutation $(q_r, \dots, q_{N-1}, q_0, \dots, q_{r-1})$ of $C$. By Szykuła (2015), Corollary 2 (`monotonic.tex` L391–393), the problem $\mathrm{ORIENTED}$ of deciding whether a given complete DFA is oriented is `NP`-complete (even for binary alphabets).

---

## 2. Main Theorem

**Theorem 1.** *Each of the five decision problems `IR_conn`, `IR_nontriv`, `IR_any_conn`, `IR_any_nontriv`, and `IR_chain` (with or without the `scc-dense` condition) is `NP`-complete, and remains `NP`-complete when restricted to strongly connected, congruence-simple automata.*

---

## 3. Proof of Theorem 1

### Step 1: Membership in `NP`

Let $\mathcal{A} = \langle Q, \Sigma, \delta \rangle$ have $N = |Q|$ states.
- **Single-digraph variants (`IR_conn`, `IR_nontriv`, `IR_any_conn`, `IR_any_nontriv`):** A certificate is a digraph $D = \langle Q, E \rangle$ ($|E| \le N^2$). From $D$, we compute all wc-components and sc-components in $O(N^2)$ time (checking nontriviality or weak connectivity in $O(N^2)$). Using the exact characterization in Section 1.1, for every ordered pair $(x, y)$ with $x \neq y$, computing reachability from $x$ in $D \setminus \{y\}$ and reverse reachability to $y$ in $D \setminus \{x\}$ yields $[x, y]$ in $O(N^2)$ time; doing so for all $N(N-1)$ ordered pairs constructs all intervals $[x, y]$ in $O(N^4)$ time. Checking `scc-dense` takes $O(N^3)$ time, and checking conditions (i), (ii), (iii) for all $a \in \Sigma$ and $x, y \in Q$ takes $O(|\Sigma| N^3)$ time. Thus all four single-digraph variants belong to `NP`.
- **Recursive variant (`IR_chain`):** Since any edgeless step leaves $|Q|$ unchanged, an automaton $\mathcal{A}$ lies in $\bigcup_{\ell \ge 0} I_\ell(\mathcal{C}_0)$ iff it admits a sequence of at most $N - 1$ nontrivial steps $D_1, \dots, D_\ell$ strictly decreasing the number of states down to $1$. Guessing $(D_1, \dots, D_\ell)$ and verifying each step takes $O(N^5 + |\Sigma| N^4)$ total time, so `IR_chain` also belongs to `NP`.

### Step 2: The Rank-2 Flipper Reduction $\mathcal{A} \mapsto \mathcal{A}^\circ$

Let $\mathcal{A} = \langle Q, \Sigma, \delta \rangle$ be an input to $\mathrm{ORIENTED}$. Every DFA with $|Q| \le 2$ is trivially oriented, so we assume $N = |Q| \ge 3$ (otherwise output a fixed 3-state oriented congruence-simple DFA, e.g. $F_3$ below).

Fix an arbitrary cyclic bijection $\mathrm{next}\colon Q \to Q$ forming a single $N$-cycle (for $Q = \{0, 1, \dots, N-1\}$, set $\mathrm{next}(u) = (u + 1) \bmod N$). Define the complete DFA
$$\mathcal{A}^\circ := \langle Q,\; \Sigma \cup \{f_u : u \in Q\},\; \delta^\circ \rangle,$$
where $\delta^\circ$ agrees with $\delta$ on $\Sigma$, and for each $u \in Q$ the **rank-2 flipper letter** $f_u$ acts by
$$\delta^\circ(u, f_u) := \mathrm{next}(u), \qquad \delta^\circ(x, f_u) := u \quad \text{for all } x \in Q \setminus \{u\}.$$
Clearly $\mathcal{A}^\circ$ has $N$ states and $|\Sigma| + N$ letters, and is constructed in deterministic polynomial time.

### Step 3: Structural Properties of $\mathcal{A}^\circ$

**Lemma 1.** *For every $N \ge 3$, $\mathcal{A}^\circ$ is strongly connected, congruence-simple, and preserves no nontrivial partial order.*

*Proof.*
1. **Strong connectivity:** The transitions $u \xrightarrow{f_u} \mathrm{next}(u)$ ($u \in Q$) form a directed Hamiltonian cycle on $Q$.
2. **Congruence-simplicity:** Let $\rho \supsetneq \Delta$ be a congruence of $\mathcal{A}^\circ$, and pick distinct states $x \neq y$ with $(x, y) \in \rho$. Applying $f_x$ gives $(\mathrm{next}(x), x) = (x f_x, y f_x) \in \rho$. Now if $(u, \mathrm{next}(u)) \in \rho$ for any $u \in Q$, then since $u \neq \mathrm{next}(u)$, applying $f_{\mathrm{next}(u)}$ yields
   $$(\mathrm{next}(u), \mathrm{next}^2(u)) = (u f_{\mathrm{next}(u)},\; \mathrm{next}(u) f_{\mathrm{next}(u)}) \in \rho.$$
   By induction along the $N$-cycle $\mathrm{next}$, $(\mathrm{next}^k(x), \mathrm{next}^{k+1}(x)) \in \rho$ for all $k \ge 0$, so by transitivity $\rho = \nabla$.
3. **No nontrivial preserved partial order:** Suppose $\le$ is a preserved partial order on $Q$ with $x < y$ ($x \neq y$). Applying $f_x$ gives $\mathrm{next}(x) = x f_x \le y f_x = x$, hence $\mathrm{next}(x) < x$ (as $\mathrm{next}(x) \neq x$). Applying $f_x$ once more to $\mathrm{next}(x) < x$ yields $x = \mathrm{next}(x) f_x \le x f_x = \mathrm{next}(x)$, contradicting antisymmetry of $\le$. $\blacksquare$

### Step 4: Forward Direction ($\mathcal{A}$ oriented $\implies \mathcal{A}^\circ$ lies in all five `IR` classes)

**Lemma 2.** *Let $C = (q_0, q_1, \dots, q_{N-1})$ be a cyclic order on $Q$ ($N \ge 3$), and let $D_C$ be the simple directed $N$-cycle $q_0 \to q_1 \to \dots \to q_{N-1} \to q_0$. A transformation $a\colon Q \to Q$ preserves the cyclic order $C$ if and only if $a$ satisfies conditions (i), (ii), (iii) for $D_C$.*

*Proof.* Note that $D_C$ is strongly connected and scc-dense, with $[q_i, q_j] = \{q_i, q_{i+1}, \dots, q_j\}$ (indices modulo $N$) for $i \neq j$ and $[q_i, q_i] = Q$. Condition (i) holds vacuously for every transformation.

($\Rightarrow$) Suppose $a$ preserves $C$. Let $(r_0, \dots, r_{k-1})$ be the reduced sequence obtained from $(q_0 a, \dots, q_{N-1} a)$ by deleting adjacent duplicates (including wrap-around). If $k = 1$, then $a$ is constant and (ii)–(iii) hold trivially. Assume $k \ge 2$. Since $(r_0, \dots, r_{k-1})$ is a subsequence of a cyclic permutation of $C$, the states $r_0, \dots, r_{k-1}$ are pairwise distinct and appear in clockwise cyclic order around $C$, and each fiber $a^{-1}(r_j)$ is a contiguous arc of $C$, with these $k$ arcs partitioning $C$ in clockwise order $a^{-1}(r_0), \dots, a^{-1}(r_{k-1})$.
- For (ii), let $x, y \in Q$ and $z \in [x, y]$. If $xa = ya$ then $[xa, ya] = Q$, so $za \in [xa, ya]$ holds trivially. If $xa \neq ya$, then $x \in a^{-1}(r_s)$ and $y \in a^{-1}(r_t)$ with $s \neq t$. As we traverse the clockwise arc $[x, y]$ from $x$ to $y$, we visit only fibers $a^{-1}(r_j)$ with $j$ in the cyclic range from $s$ to $t$, so $r_j \in [r_s, r_t] = [xa, ya]$; hence $za \in [xa, ya]$.
- For (iii), let $x \neq y$ satisfy $xa = ya = r_s$. Since $a^{-1}(r_s)$ is a contiguous arc of $C$ containing both $x$ and $y$, one of the two complementary arcs $[x, y]$ or $[y, x]$ is contained inside $a^{-1}(r_s)$, so its image under $a$ is $\{r_s\}$ (size $1$).

($\Leftarrow$) Suppose $a$ satisfies (ii) and (iii) for $D_C$. First, every nonempty fiber $a^{-1}(w)$ must be a contiguous arc of $C$: otherwise there exist four distinct vertices $x_1, y_1, x_2, y_2$ in clockwise cyclic order along $C$ with $x_1 a = x_2 a = w$ and $y_1 a \neq w$, $y_2 a \neq w$; then $y_1 \in [x_1, x_2]$ gives $|[x_1, x_2]a| \ge 2$ and $y_2 \in [x_2, x_1]$ gives $|[x_2, x_1]a| \ge 2$, contradicting (iii) for $x_1 \neq x_2$. Consequently, the reduced sequence $(r_0, \dots, r_{k-1})$ of $(q_0 a, \dots, q_{N-1} a)$ consists of pairwise distinct states. If $k \le 2$, any sequence of at most two distinct elements of $Q$ is a subsequence of a cyclic permutation of $C$. Assume $k \ge 3$, pick representatives $x_j \in a^{-1}(r_j)$ ($0 \le j \le k-1$) in clockwise order along $C$, and let $C'$ be the cyclic permutation of $C$ starting at $r_0$. For all $1 \le i < j \le k-1$, we have $x_i \in [x_0, x_j]$, so (ii) gives $r_i = x_i a \in [x_0, x_j]a \subseteq [r_0, r_j]$; since $r_0, r_i, r_j$ are pairwise distinct, this means $r_i$ strictly precedes $r_j$ in $C'$. Thus $(r_0, r_1, \dots, r_{k-1})$ is a subsequence of $C'$, so $a$ preserves $C$. $\blacksquare$

**Corollary 3.** *If $\mathcal{A}$ is oriented with cyclic order $C$, then $\mathcal{A}^\circ$ preserves $C$ and respects the intervals of the strongly connected, scc-dense digraph $D_C$. Hence $\mathcal{A}^\circ$ belongs to `IR_conn`, `IR_nontriv`, `IR_any_conn`, `IR_any_nontriv`, and $I_1(\mathcal{C}_0) \subseteq \text{IR\_chain}$.*

*Proof.* Each flipper letter $f_u$ ($u \in Q$) has only two nonempty fibers: $f_u^{-1}(\mathrm{next}(u)) = \{u\}$ and $f_u^{-1}(u) = Q \setminus \{u\}$. These are complementary contiguous arcs of $C$, and the reduced sequence of $f_u$ has length $2$, so $f_u$ preserves $C$. By Lemma 2, every letter of $\mathcal{A}^\circ$ respects the intervals of $D_C$. Since $D_C$ is strongly connected (hence weakly connected and nontrivial) and scc-dense, $\mathcal{A}^\circ / D_C$ is a 1-state automaton in $\mathcal{C}_0$. $\blacksquare$

### Step 5: Reverse Direction ($\mathcal{A}^\circ$ respects any nontrivial digraph $D \implies \mathcal{A}$ oriented)

We first prove a purely graph-theoretic characterization of strongly connected digraphs whose opposite intervals are disjoint.

**Lemma 4 (Cycle-Interval Characterization).** *Let $D = \langle Q, E \rangle$ be a strongly connected digraph on $N = |Q| \ge 3$ vertices such that for all pairwise distinct $u, x, y \in Q$,*
$$u \notin [x, y] \cap [y, x]. \tag{$\star$}$$
*Then:*
1. *$D$ is scc-dense; in fact, for all pairwise distinct $u, x, y \in Q$, $u$ belongs to **exactly one** of $[x, y]$ and $[y, x]$.*
2. *There exists a cyclic order $C = (q_0, q_1, \dots, q_{N-1})$ of $Q$ such that for all $i, j \in \{0, \dots, N-1\}$, $[q_i, q_j]_D = [q_i, q_j]_{D_C}$ (the intervals of $D$ coincide identically with those of the simple directed $N$-cycle $D_C$).*

*Proof.*
**(1) Automatic scc-density.** Suppose for contradiction that $u, x, y \in Q$ are pairwise distinct with $u \notin [x, y]$ and $u \notin [y, x]$. By the reachability characterization in Section 1.1:
- $u \notin [x, y]$ means either **(a)** every directed path $x \to u$ contains $y$, or **(b)** every directed path $u \to y$ contains $x$;
- $u \notin [y, x]$ means either **(c)** every directed path $y \to u$ contains $x$, or **(d)** every directed path $u \to x$ contains $y$.

Check all four cases:
- (a) and (c) cannot both hold: take a shortest directed path $P$ in $D$ from $\{x, y\}$ to $u$ (exists since $D$ is strongly connected); its start vertex is either $x$ (yielding a path $x \to u$ avoiding $y$) or $y$ (yielding a path $y \to u$ avoiding $x$).
- (b) and (d) cannot both hold: take a shortest directed path $P$ in $D$ from $u$ to $\{x, y\}$; its end vertex is either $y$ (avoiding $x$) or $x$ (avoiding $y$).
- (a) and (d) imply that every directed path $x \to u$ and every directed path $u \to x$ contains $y$; since $D$ is strongly connected, simple (hence singular) paths $x \to u$ and $u \to x$ exist, forcing $y \in [x, u] \cap [u, x]$, contradicting ($\star$).
- (b) and (c) similarly force $x \in [u, y] \cap [y, u]$, contradicting ($\star$).

Hence $u \in [x, y] \cup [y, x]$ for all pairwise distinct $u, x, y \in Q$; combining with ($\star$) yields the exact XOR law
$$u \in [x, y] \iff u \notin [y, x] \qquad (\text{all pairwise distinct } u, x, y \in Q). \tag{$\star\star$}$$

**(2) Strict linear order $\prec_x$ for every base vertex $x \in Q$.** For each $x \in Q$, define a binary relation $\prec_x$ on $Q \setminus \{x\}$ by
$$y \prec_x z \quad :\Longleftrightarrow \quad y \neq z \text{ and } y \in [x, z].$$
We verify that $\prec_x$ is a strict linear order on $Q \setminus \{x\}$:
- *Antisymmetry:* Suppose $y \in [x, z]$ and $z \in [x, y]$ for distinct $y, z \in Q \setminus \{x\}$. The singular paths witness a simple path $P_1\colon y \to z$ avoiding $x$ and a simple path $P_2\colon z \to y$ avoiding $x$. Let $R$ be a shortest directed path in $D$ from $\{y, z\}$ to $x$; by symmetry assume $R$ starts at $y$, so $R\colon y \to x$ avoids $z$ (and avoids $x$ internally). Concatenating $P_2$ (which visits $z$ only at its start and avoids $x$) with $R$ (which avoids $z$ and visits $x$ only at its end) produces a singular path $z \to x$ containing $y$. Hence $y \in [z, x]$, contradicting $y \in [x, z]$ via ($\star$).
- *Totality:* Suppose $y \notin [x, z]$ and $z \notin [x, y]$ for distinct $y, z \in Q \setminus \{x\}$. By ($\star\star$), $y \in [z, x]$ and $z \in [y, x]$, yielding simple paths $P_1\colon z \to y$ avoiding $x$ and $P_2\colon y \to z$ avoiding $x$. Let $R$ be a shortest path from $x$ to $\{y, z\}$; by symmetry assume $R$ ends at $y$, so $R\colon x \to y$ avoids $z$ (and avoids $x$ internally). Concatenating $R$ with $P_2$ yields a singular path $x \to z$ containing $y$, so $y \in [x, z]$, contradiction.
- *Transitivity:* Suppose $u \prec_x v$ and $v \prec_x w$ for pairwise distinct $u, v, w \in Q \setminus \{x\}$, and suppose for contradiction $u \not\prec_x w$, so $w \prec_x u$ by totality. The three relations yield paths $P_{uv}\colon u \to v$, $P_{vw}\colon v \to w$, and $P_{wu}\colon w \to u$, all avoiding $x$. Let $R$ be a shortest path from $x$ to $\{u, v, w\}$. By cyclic symmetry of $(u, v, w)$, assume $R$ ends at $u$, so $R\colon x \to u$ avoids both $v$ and $w$ (and visits $x$ only at its start). Follow the walk $R \cdot P_{uv} \cdot P_{vw}$ from $x$ to $w$, and truncate it at the **first** visit to $w$. Since $R$ avoided $w$, this truncated walk visits $u$ strictly before its unique final visit to $w$, and visits $x$ only at its start (as $P_{uv}, P_{vw}$ avoid $x$). Thus it is a singular path $x \to w$ containing $u$, giving $u \in [x, w]$, contradiction.

**(3) Exact interval equality with $D_C$.** Fix any $q_0 \in Q$ and enumerate $Q \setminus \{q_0\}$ in $\prec_{q_0}$-order as $q_1 \prec_{q_0} q_2 \prec_{q_0} \dots \prec_{q_{N-1}}$. Let $C := (q_0, q_1, \dots, q_{N-1})$. Since $D$ is strongly connected, $[q_i, q_i]_D = Q = [q_i, q_i]_{D_C}$ for all $i$.
- For every $1 \le k \le N-1$: by definition of $\prec_{q_0}$, $[q_0, q_k]_D = \{q_0, q_1, \dots, q_k\}$, and by ($\star\star$), $[q_k, q_0]_D = \{q_k, \dots, q_{N-1}, q_0\}$.
- Now fix $1 \le i < j \le N-1$. We show $[q_i, q_j]_D = \{q_i, q_{i+1}, \dots, q_j\}$ (whence $[q_j, q_i]_D = \{q_j, \dots, q_{N-1}, q_0, \dots, q_i\}$ follows automatically by ($\star\star$)):
  - *$q_0 \notin [q_i, q_j]_D$:* Since $q_i \notin [q_j, q_0]_D$, any simple path $P_1\colon q_j \to q_0$ avoids $q_i$. Since $q_j \notin [q_0, q_i]_D$, any simple path $P_2\colon q_0 \to q_i$ avoids $q_j$. Concatenating $P_1 \cdot P_2$ gives a singular path $q_j \to q_i$ containing $q_0$, so $q_0 \in [q_j, q_i]_D$, hence $q_0 \notin [q_i, q_j]_D$ by ($\star\star$).
  - *$q_k \notin [q_i, q_j]_D$ for $1 \le k < i$:* Since $q_k \in [q_0, q_i]_D$, there is a singular path $R_1\colon q_0 \to q_i$ containing $q_k$; as $q_j \notin [q_0, q_i]_D$, $R_1$ avoids $q_j$. Concatenating simple $P_1\colon q_j \to q_0$ (which avoids $q_i$) with $R_1$ (which avoids $q_j$ and visits $q_i$ only at its end) gives a singular path $q_j \to q_i$ containing $q_k$, so $q_k \in [q_j, q_i]_D$, hence $q_k \notin [q_i, q_j]_D$ by ($\star\star$).
  - *$q_k \notin [q_i, q_j]_D$ for $j < k \le N-1$:* Since $q_k \in [q_j, q_0]_D$, there is a singular path $R_2\colon q_j \to q_0$ containing $q_k$ (which avoids $q_i$ as $q_i \notin [q_j, q_0]_D$). Concatenating $R_2$ with simple $P_2\colon q_0 \to q_i$ (which avoids $q_j$) gives a singular path $q_j \to q_i$ containing $q_k$, so $q_k \in [q_j, q_i]_D$, hence $q_k \notin [q_i, q_j]_D$ by ($\star\star$).
  - *$q_k \in [q_i, q_j]_D$ for $i < k < j$:* Suppose for contradiction that $q_k \notin [q_i, q_j]_D$. Consider the strict linear order $\prec_{q_i}$ on $Q \setminus \{q_i\}$:
    - $q_0 \notin [q_i, q_j]_D \implies q_0 \not\prec_{q_i} q_j \implies q_j \prec_{q_i} q_0$;
    - $q_k \in [q_i, q_0]_D$ (as $k > i$) $\implies q_k \prec_{q_i} q_0$, so $q_0 \notin [q_i, q_k]_D$;
    - $q_k \notin [q_i, q_j]_D \implies q_k \not\prec_{q_i} q_j \implies q_j \prec_{q_i} q_k$, i.e., $q_j \in [q_i, q_k]_D$.
    Thus there exists a singular path $A\colon q_i \to q_k$ containing $q_j$, and since $q_0 \notin [q_i, q_k]_D$, $A$ avoids $q_0$. Meanwhile, since $q_k, q_j \notin [q_0, q_i]_D$, any simple path $P_3\colon q_0 \to q_i$ avoids both $q_k$ and $q_j$. Concatenating $P_3$ (visits $q_0$ only at its start, avoids $q_k, q_j$) with $A$ (avoids $q_0$, visits $q_k$ only at its end, contains $q_j$) yields a singular path $q_0 \to q_k$ containing $q_j$. Hence $q_j \in [q_0, q_k]_D$, i.e., $q_j \prec_{q_0} q_k$, contradicting $k < j$.

Therefore $[q_i, q_j]_D = [q_i, q_j]_{D_C}$ for all $i, j \in \{0, \dots, N-1\}$. $\blacksquare$

**Proposition 5 (Equivalence for All Five `IR` Variants).** *For every complete DFA $\mathcal{A}$ with $|Q| = N \ge 3$, the following six conditions are equivalent:*
1. *$\mathcal{A}$ is oriented;*
2. *$\mathcal{A}^\circ \in \text{IR\_conn}$;*
3. *$\mathcal{A}^\circ \in \text{IR\_nontriv}$;*
4. *$\mathcal{A}^\circ \in \text{IR\_any\_conn}$;*
5. *$\mathcal{A}^\circ \in \text{IR\_any\_nontriv}$;*
6. *$\mathcal{A}^\circ \in \text{IR\_chain}$ (with or without requiring `scc-dense`).*

*Proof.*
- $(1) \implies (2)$ is Corollary 3.
- $(2) \implies (3) \implies (5)$ and $(2) \implies (4) \implies (5)$ are immediate inclusions.
- $(2) \implies (6)$ is immediate since $\mathcal{A}^\circ$ is strongly connected and $D_C$ is weakly connected and scc-dense, giving $\mathcal{A}^\circ / D_C \in \mathcal{C}_0$.
- $(6) \implies (5)$: Since $|Q| = N \ge 3 > 1$, any finite chain $\mathcal{A}^\circ = \mathcal{A}_0, \mathcal{A}_1, \dots, \mathcal{A}_\ell$ with $|\mathcal{A}_\ell| = 1$ must have a first index $r \ge 1$ where $|\mathcal{A}_r| < |\mathcal{A}_{r-1}| = N$; then $\mathcal{A}_{r-1} \cong \mathcal{A}^\circ$ respects the intervals of a digraph $D_r$ with $\sim_{\mathrm{wcc}}(D_r) \neq \Delta$, i.e., $D_r$ is nontrivial, so $\mathcal{A}^\circ \in \text{IR\_any\_nontriv}$.
- $(5) \implies (1)$: Suppose $\mathcal{A}^\circ$ respects the intervals of a nontrivial digraph $D$ on $Q$. By condition (i) (`main.tex` L107), both $\sim_{\mathrm{wcc}}(D)$ and $\sim_{\mathrm{scc}}(D)$ are congruences of $\mathcal{A}^\circ$. Since $D$ is nontrivial, $\sim_{\mathrm{wcc}}(D) \neq \Delta$, so $\sim_{\mathrm{wcc}}(D) = \nabla$ by Lemma 1 (congruence-simplicity). Likewise $\sim_{\mathrm{scc}}(D) \in \{\Delta, \nabla\}$. If $\sim_{\mathrm{scc}}(D) = \Delta$, then $D$ is acyclic with at least one edge $(u, v)$ ($u \neq v$), so its transitive closure is a nontrivial partial order preserved by $\mathcal{A}^\circ$ (by condition (i)), contradicting Lemma 1. Hence $\sim_{\mathrm{scc}}(D) = \nabla$, meaning **$D$ is strongly connected**.

  Now let $u, x, y \in Q$ be pairwise distinct. Then $x f_u = u = y f_u$. By condition (iii) applied to $f_u$ and $x \neq y$, at least one of $[x, y] f_u$ or $[y, x] f_u$ has size at most $1$. Since $u f_u = \mathrm{next}(u) \neq u$ while $x f_u = y f_u = u$, we have $u \in [x, y] \implies \{u, \mathrm{next}(u)\} \subseteq [x, y] f_u \implies |[x, y] f_u| \ge 2$. Therefore $u \notin [x, y] \cap [y, x]$, verifying ($\star$).

  By Lemma 4, there exists a cyclic order $C$ on $Q$ such that $[v, w]_D = [v, w]_{D_C}$ for all $v, w \in Q$. Because conditions (i)–(iii) depend on $D$ only through its interval family $\{[v, w]_D : v, w \in Q\}$, every letter $a \in \Sigma$ of $\mathcal{A}$ satisfies (i)–(iii) for $D_C$. By Lemma 2, every letter $a \in \Sigma$ preserves the cyclic order $C$, so $\mathcal{A}$ is oriented. $\blacksquare$

### Step 6: Completion of Proof of Theorem 1

By Step 1, all five problems lie in `NP`. By Step 2, Lemma 1, and Proposition 5, the polynomial-time map $\mathcal{A} \mapsto \mathcal{A}^\circ$ reduces the `NP`-complete problem $\mathrm{ORIENTED}$ (Szykuła 2015, Corollary 2) to every one of the five problems `IR_conn`, `IR_nontriv`, `IR_any_conn`, `IR_any_nontriv`, and `IR_chain`, with every output automaton $\mathcal{A}^\circ$ strongly connected and congruence-simple. Therefore all five problems are `NP`-complete. $\blacksquare$

---

## 4. Exact Computational Verification

The standalone pure-integer verifier [`verify.py`](verify.py) (zero floating-point operations, zero `/` divisions) independently verifies:
1. **Exactness of the reachability interval formula** against a brute-force singular-path DFS on all $2^6 = 64$ digraphs ($N=3$) and all $2^{12} = 4096$ digraphs ($N=4$).
2. **Lemma 4 exhaustively on $N = 3, 4$:** On $N=3$, all $8/63$ nonempty digraphs respected by $F_3$ partition cleanly into $4$ interval-equivalent digraphs per each of the $2$ simple directed $3$-cycles ($0$ unmatched); on $N=4$, all $114/4095$ nonempty digraphs respected by $F_4$ partition cleanly into $19$ interval-equivalent digraphs per each of the $6$ simple directed $4$-cycles ($0$ unmatched).
3. **Proposition 5 exhaustively over all $4095$ nonempty digraphs ($N=4$)** for 6 oriented and 6 non-oriented DFAs $\mathcal{A}$, and over all $24$ directed $5$-cycles ($N=5$) for concrete oriented and non-oriented DFAs, verifying strong connectivity, congruence-simplicity, $0$ nontrivial preserved partial orders, and exact `IR` equivalence.
4. **End-to-end chain $\mathrm{MONOTONE-NAE-3SAT} \to \mathrm{MONOTONIC} \to \mathrm{ORIENTED} \to \mathrm{IR}$** (Szykuła 2015 §2–§3 composed with our flipper map $\mathcal{A}_{I,+1} \mapsto (\mathcal{A}_{I,+1})^\circ$) on a satisfiable instance ($n=3, m=1 \implies N=2n+3m+2=11$ states: explicit $D_C$ verified for (i)–(iii), scc-dense, strong connectivity, congruence-simplicity, $0$ nontrivial POs) and an unsatisfiable instance (Fano plane $3$-uniform hypergraph, $n=7, m=7 \implies N=2n+3m+2=37$ states: verified strong connectivity, congruence-simplicity, $0$ nontrivial POs, and exact backtracking proof that $\mathcal{A}_I$ admits no preserved linear order, hence $\mathcal{A}_{I,+1}$ is not oriented by Szykuła Prop. 4).
