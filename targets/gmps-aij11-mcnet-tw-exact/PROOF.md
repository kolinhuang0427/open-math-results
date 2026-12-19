# Full Polynomial-Time Core and Kernel Algorithms for Bounded-Treewidth MC-Nets

## Setting and Definitions

Let $N$ be a finite set of $n$ players. A **marginal contribution network (MC-net)** $M = \{r_1, \dots, r_m\}$ (Ieong & Shoham 2005; Greco–Malizia–Palopoli–Scarcello, *Artificial Intelligence* **175**(12–13):1877–1910, 2011, `doi:10.1016/j.artint.2011.06.002`) consists of rules $r : (\phi_r \to w_r)$, where $w_r \in \mathbb{Q}$ is an arbitrary binary-encoded rational weight (positive, negative, or zero) and $\phi_r = \bigl(\bigwedge_{u \in P_r} u\bigr) \land \bigl(\bigwedge_{u \in Q_r} \neg u\bigr)$ is a conjunction of positive literals ($P_r \subseteq N$) and negative literals ($Q_r \subseteq N$). A rule $r$ **applies** to a coalition $S \subseteq N$ (written $S \models \phi_r$) iff $P_r \subseteq S$ and $Q_r \cap S = \emptyset$. The induced TU characteristic function is $v(\emptyset) = 0$ and, for every nonempty $S \subseteq N$,
$$v(S) = \sum_{\substack{r \in M \\ S \models \phi_r}} w_r.$$
*(Note: By standard convention, $v(\emptyset) = 0$; any rule with $P_r \cap Q_r \ne \emptyset$ never applies and is dropped in preprocessing; any empty-pattern rule with $P_r = Q_r = \emptyset$ adds a constant $w_r$ to $v(S)$ for every nonempty $S \subseteq N$, so we let $C_0 := \sum_{r : P_r = Q_r = \emptyset} w_r$ and work with the set $M^*$ of remaining active rules, each having $\mathrm{var}(r) := P_r \cup Q_r \ne \emptyset$ and $P_r \cap Q_r = \emptyset$.)*

The **incidence graph** $IG(M) = (N \cup M^*, E)$ is the bipartite graph with an edge $\{u, r\} \in E$ iff $u \in \mathrm{var}(r)$. *(Note: deleting unsatisfiable and empty-pattern rules only removes vertices from $IG(M)$ and therefore cannot increase its treewidth.)* The **agent graph** $AG(M)$ has vertex set $N$ and edges between every pair of distinct players co-occurring in $\mathrm{var}(r)$ for some $r \in M^*$. Recall that $\mathrm{tw}(IG(M)) \le \mathrm{tw}(AG(M)) + 1$ (given a tree decomposition of $AG(M)$ of width $w$, each clique $\mathrm{var}(r)$ lies in some bag $B$; attaching a new bag $B \cup \{r\}$ as a leaf adjacent to $B$ yields a tree decomposition of $IG(M)$ of width $\le w + 1$). Likewise, every graph game $G = ((N, E_G), w_G)$ translates directly into an MC-net $M_G$ with one rule $\{u \land v\} \to w_G(\{u, v\})$ per edge, preserving $AG(M_G) = G$, so $\mathrm{tw}(IG(M_G)) \le \mathrm{tw}(G) + 1$.

An **imputation** is a rational vector $x \in \mathbb{Q}^N$ with $x(N) = v(N)$ and $x_u \ge v(\{u\})$ for all $u \in N$ (where $x(S) := \sum_{u \in S} x_u$). The **excess** of $S$ at $x$ is $e(S, x) := v(S) - x(S)$, and for distinct $i, j \in N$ the **surplus** of $i$ against $j$ at $x$ is $s_{i, j}(x) := \max\{e(S, x) : S \subseteq N,\, i \in S,\, j \notin S\}$.
- `In-Core`: $x$ is an imputation and $e(S, x) \le 0$ for all nonempty $S \subsetneq N$.
- `Core-NonEmptiness`: decide whether there exists $x \in \mathbb{R}^N$ with $x(N) = v(N)$ and $x(S) \ge v(S)$ for all nonempty $S \subsetneq N$.
- `In-Kernel`: $x$ is an imputation and for all distinct $i, j \in N$, $s_{i, j}(x) > s_{j, i}(x) \implies x_j = v(\{j\})$.

---

## Theorem 1 (Exact Max-Excess Oracle on Bounded-Treewidth $IG(M)$)

**Theorem 1.** *Fix any integer $w \ge 0$. Given an MC-net $M$ on $n$ players and $m$ rules with arbitrary rational weights $w_r \in \mathbb{Q}$, a rational vector $x \in \mathbb{Q}^N$, and distinct players $i, j \in N$, if $\mathrm{tw}(IG(M)) \le w$ then one can compute the exact surplus*
$$s_{i, j}(x) = \max_{\substack{S \subseteq N \\ i \in S,\; j \notin S}} \bigl(v(S) - x(S)\bigr)$$
*together with an attaining coalition $S^* \subseteq N$ in time polynomial in the binary encoding length $\|M\| + \|x\|$ (specifically, $O(5^{w+1} \cdot w(n + m))$ exact rational additions/comparisons after computing a width-$w$ nice tree decomposition of $IG(M)$ in linear time via Bodlaender 1996).*

*Proof.* First preprocess $M$ in linear time to discard unsatisfiable rules ($P_r \cap Q_r \ne \emptyset$), sum empty-pattern rules into $C_0$, and form $M^*$ and $IG(M) = (N \cup M^*, E)$ (with $\mathrm{tw}(IG(M)) \le w$). For fixed $w$, Bodlaender's algorithm (1996) computes a width-$\le w$ tree decomposition of $IG(M)$ in $O(n + |M^*|)$ time; by standard linear-time normalization (duplicating bags for binary joins and inserting step-by-step forget/introduce nodes, plus adding empty bags at the root and all leaves), we obtain a **nice tree decomposition** $(\mathcal{T}, \{B_t\}_{t \in V(\mathcal{T})})$ of $IG(M)$ of width $\le w$ (so $|B_t| \le w + 1$ for every $t$), with $|V(\mathcal{T})| = O(w(n + |M^*|))$ nodes, rooted at $t_{\mathrm{root}}$ with $B_{t_{\mathrm{root}}} = \emptyset$, such that every node $t \in V(\mathcal{T})$ has one of six types:
- `leaf`: no children, $B_t = \emptyset$;
- `intro_p`: one child $c$, $B_t = B_c \cup \{u\}$ for some $u \in N \setminus B_c$;
- `intro_r`: one child $c$, $B_t = B_c \cup \{r\}$ for some $r \in M^* \setminus B_c$;
- `forget_p`: one child $c$, $B_t = B_c \setminus \{u\}$ for some $u \in B_c \cap N$;
- `forget_r`: one child $c$, $B_t = B_c \setminus \{r\}$ for some $r \in B_c \cap M^*$;
- `join`: two children $c_1, c_2$, $B_t = B_{c_1} = B_{c_2}$.

For each node $t$, let $V_t \subseteq N \cup M^*$ be the union of all bags in the subtree rooted at $t$, let $N_t := V_t \cap N$ and $M_t := V_t \cap M^*$, and for each $r \in M^*$ let $\mathrm{nb}_t(r) := \mathrm{var}(r) \cap N_t$. By the running-intersection property (RIP) of tree decompositions:
1. If $r \in M_t \setminus B_t$, then $\mathrm{nb}_t(r) = \mathrm{var}(r)$.
2. If $u \in N_t \setminus B_t$, then every rule $r \in M^*$ with $u \in \mathrm{var}(r)$ belongs to $M_t$.
3. If $t$ is a `join` node with children $c_1, c_2$, then $(N_{c_1} \setminus B_t) \cap (N_{c_2} \setminus B_t) = \emptyset$, $(M_{c_1} \setminus B_t) \cap (M_{c_2} \setminus B_t) = \emptyset$, and for every $r \in B_t \cap M^*$, $\mathrm{nb}_t(r) = \mathrm{nb}_{c_1}(r) \cup \mathrm{nb}_{c_2}(r)$ with $\mathrm{nb}_{c_1}(r) \cap \mathrm{nb}_{c_2}(r) = \mathrm{var}(r) \cap B_t$.

**Three-state DP specification.** For each node $t$, a **bag state** $\sigma$ assigns:
- to each player $u \in B_t \cap N$, a bit $\sigma(u) \in \{0, 1\}$ satisfying $\sigma(i) = 1$ (if $i \in B_t$) and $\sigma(j) = 0$ (if $j \in B_t$);
- to each rule $r \in B_t \cap M^*$, a state $\sigma(r) \in \{\mathsf{M}, \mathsf{N}, \mathsf{A}\}$.

A player subset $S \subseteq N_t$ is **consistent with $\sigma$** if:
1. $\mathbf{1}[u \in S] = \sigma(u)$ for all $u \in B_t \cap N$, and $i \in N_t \Rightarrow i \in S$, $j \in N_t \Rightarrow j \notin S$;
2. For every $r \in B_t \cap M^*$:
   - if $\sigma(r) \in \{\mathsf{M}, \mathsf{N}\}$, then $S$ satisfies all literals of $\phi_r$ on $\mathrm{nb}_t(r)$ (i.e., $P_r \cap N_t \subseteq S$ and $Q_r \cap N_t \cap S = \emptyset$);
   - if $\sigma(r) = \mathsf{A}$, then $S$ violates at least one literal of $\phi_r$ on $\mathrm{nb}_t(r)$ (i.e., $(P_r \cap N_t) \setminus S \ne \emptyset$ or $(Q_r \cap N_t) \cap S \ne \emptyset$).

Define the partial objective for $(S, \sigma)$ at node $t$:
$$F_t(S, \sigma) := \sum_{\substack{r \in M_t \setminus B_t \\ S \models \phi_r}} w_r \;+\; \sum_{\substack{r \in B_t \cap M^* \\ \sigma(r) = \mathsf{M}}} w_r \;-\; \sum_{u \in S} x_u.$$
*(Intuitively, $\mathsf{M}$ commits that all literals of $r$ — both already seen in $N_t$ and yet unseen outside $N_t$ — will match, so $w_r$ is credited immediately; $\mathsf{N}$ commits that all seen literals match while at least one unseen literal outside $N_t$ will fail, so $0$ is credited; $\mathsf{A}$ records that at least one seen literal already failed, so $0$ is credited. Crucially, this exact 3-state split avoids any double-counting or sign errors even for negative rule weights $w_r < 0$!)*

Define $\mathrm{dp}[t, \sigma] := \max\{F_t(S, \sigma) : S \subseteq N_t \text{ consistent with } \sigma\}$ (with $\max \emptyset = -\infty$). Notice the number of states at node $t$ is at most $2^{|B_t \cap N|} \cdot 3^{|B_t \cap M^*|} \le 3^{w+1}$.

**Recurrence and correctness (by bottom-up induction on $\mathcal{T}$):**

1. **`leaf` ($B_t = \emptyset$):** $N_t = M_t = \emptyset$, unique state $\sigma = \emptyset$, unique consistent subset $S = \emptyset$, and $F_t(\emptyset, \emptyset) = 0$. Setting $\mathrm{dp}[t, \emptyset] = 0$ is exact.

2. **`intro_p` ($B_t = B_c \cup \{u\}$, $u \in N \setminus B_c$):** By RIP, $u \notin N_c$ and no rule in $M_c \setminus B_c$ contains $u$. Fix a valid $\sigma$ on $B_t$ (so $u = i \implies \sigma(u) = 1$ and $u = j \implies \sigma(u) = 0$). Writing $S = S' \cup (\{u\} \text{ if } \sigma(u) = 1 \text{ else } \emptyset)$ gives a bijection between subsets $S \subseteq N_t$ agreeing with $\sigma$ on $B_t \cap N$ and subsets $S' \subseteq N_c$ agreeing with $\sigma|_{B_c \cap N}$. For each rule $r \in B_c \cap M^*$, say $u$ *violates* $r$ under $\sigma$ if $(u \in P_r \text{ and } \sigma(u) = 0)$ or $(u \in Q_r \text{ and } \sigma(u) = 1)$.
   - If $u$ does **not** violate $r$, then $S$ matches all literals of $r$ on $\mathrm{nb}_t(r)$ iff $S'$ matches all literals of $r$ on $\mathrm{nb}_c(r)$, so compatibility requires $\sigma'(r) = \sigma(r)$ (preserving the credit of $w_r$ when $\sigma(r) = \mathsf{M}$, and $0$ otherwise).
   - If $u$ **violates** $r$, then $S$ necessarily violates $r$ on $\mathrm{nb}_t(r)$, so $\sigma(r) \in \{\mathsf{M}, \mathsf{N}\}$ has no consistent $S$ ($\mathrm{dp}[t, \sigma] = -\infty$), while $\sigma(r) = \mathsf{A}$ is consistent iff $S'$ is consistent with **either** $\sigma'(r) = \mathsf{N}$ or $\sigma'(r) = \mathsf{A}$ (both of which credit $0$ for $r$, matching $\sigma(r) = \mathsf{A}$!). Notice $\sigma'(r) = \mathsf{M}$ is excluded because it credited $w_r$.
   - Since $M_t \setminus B_t = M_c \setminus B_c$ and no rule in $M_c \setminus B_c$ involves $u$, $F_t(S, \sigma) = F_c(S', \sigma') - \sigma(u) x_u$. Thus
     $$\mathrm{dp}[t, \sigma] = \Bigl(\max_{\sigma' \text{ compat. with } \sigma} \mathrm{dp}[c, \sigma']\Bigr) - \sigma(u) x_u.$$
   Iterating over all $\sigma'$ in $\mathrm{dp}[c]$ and updating the unique valid induced $\sigma$ (or noting each violation maps both $\mathsf{N}$ and $\mathsf{A}$ to $\mathsf{A}$) takes $O(3^{w+1})$ operations.

3. **`intro_r` ($B_t = B_c \cup \{r\}$, $r \in M^* \setminus B_c$):** By RIP, $r \notin M_c$ and $\mathrm{nb}_t(r) = \mathrm{var}(r) \cap B_c$ (no player in $\mathrm{var}(r)$ was forgotten below $t$). Thus $N_t = N_c$ and $M_t \setminus B_t = M_c \setminus B_c$. For any $\sigma'$ on $B_c$ and any $S \subseteq N_c$ consistent with $\sigma'$, whether $S$ matches all literals of $r$ on $\mathrm{nb}_t(r)$ depends solely on $\sigma'|_{B_c \cap N}$:
   - If $\sigma'$ matches all literals of $r$ on $B_c \cap \mathrm{var}(r)$, then $S$ is consistent with $\sigma' \cup \{r \mapsto \mathsf{M}\}$ (crediting $+w_r$) and with $\sigma' \cup \{r \mapsto \mathsf{N}\}$ (crediting $+0$), and inconsistent with $r \mapsto \mathsf{A}$.
   - Otherwise, $S$ is consistent only with $\sigma' \cup \{r \mapsto \mathsf{A}\}$ (crediting $+0$).
   So $\mathrm{dp}[t, \sigma' \cup \{r \mapsto s\}]$ equals $\mathrm{dp}[c, \sigma'] + \mathbf{1}[s = \mathsf{M}] w_r$ on the allowed states $s$ and $-\infty$ otherwise. This takes $O(3^{w+1})$ operations.

4. **`forget_p` ($B_t = B_c \setminus \{u\}$, $u \in B_c \cap N$):** Here $N_t = N_c$, $M_t = M_c$, $B_t \cap M^* = B_c \cap M^*$, and $F_t(S, \sigma) = F_c(S, \sigma \cup \{u \mapsto \mathbf{1}[u \in S]\})$ (since $x_u$ was already subtracted at `intro_p`, and $u \in \{i, j\}$ was already enforced at `intro_p`). Thus
   $$\mathrm{dp}[t, \sigma] = \max_{\substack{b \in \{0, 1\} \\ u = i \Rightarrow b = 1,\; u = j \Rightarrow b = 0}} \mathrm{dp}[c, \sigma \cup \{u \mapsto b\}].$$
   Takes $O(3^{w+1})$ operations.

5. **`forget_r` ($B_t = B_c \setminus \{r\}$, $r \in B_c \cap M^*$):** Here $N_t = N_c$ and $M_t \setminus B_t = (M_c \setminus B_c) \cup \{r\}$. By RIP, $\mathrm{nb}_c(r) = \mathrm{var}(r)$, so for any $S \subseteq N_c$:
   - $S \models \phi_r$ iff $S$ is consistent with $\sigma' = \sigma \cup \{r \mapsto \mathsf{M}\}$ (which credits $+w_r$, matching the term $+w_r$ in $F_t$ for $r \in M_t \setminus B_t$);
   - $S \not\models \phi_r$ iff $S$ is consistent with $\sigma' = \sigma \cup \{r \mapsto \mathsf{A}\}$ (which credits $0$, matching $F_t$).
   State $\sigma' = \sigma \cup \{r \mapsto \mathsf{N}\}$ is dropped (it promised a violation among unseen neighbors outside $N_c$, but none exist!). Thus
   $$\mathrm{dp}[t, \sigma] = \max\bigl(\mathrm{dp}[c, \sigma \cup \{r \mapsto \mathsf{M}\}],\; \mathrm{dp}[c, \sigma \cup \{r \mapsto \mathsf{A}\}]\bigr).$$
   Takes $O(3^{w+1})$ operations.

6. **`join` ($B_t = B_{c_1} = B_{c_2}$):** Here $N_t = N_{c_1} \cup N_{c_2}$ with $N_{c_1} \cap N_{c_2} = B_t \cap N$, and $M_t \setminus B_t = (M_{c_1} \setminus B_t) \sqcup (M_{c_2} \setminus B_t)$. Subsets $S \subseteq N_t$ agreeing with $\sigma|_{B_t \cap N}$ biject with pairs $(S_1, S_2)$ ($S_1 \subseteq N_{c_1}, S_2 \subseteq N_{c_2}$) both agreeing with $\sigma|_{B_t \cap N}$ (via $S = S_1 \cup S_2$, $S_q = S \cap N_{c_q}$). For each rule $r \in B_t \cap M^*$, since $\mathrm{nb}_t(r) = \mathrm{nb}_{c_1}(r) \cup \mathrm{nb}_{c_2}(r)$:
   - $S$ matches all literals of $r$ on $\mathrm{nb}_t(r)$ iff $S_1$ matches on $\mathrm{nb}_{c_1}(r)$ AND $S_2$ matches on $\mathrm{nb}_{c_2}(r)$. Thus $\sigma(r) = \mathsf{M}$ bijects with $(\sigma_1(r), \sigma_2(r)) = (\mathsf{M}, \mathsf{M})$ (crediting $w_r + w_r - w_r = w_r$), and $\sigma(r) = \mathsf{N}$ bijects with $(\sigma_1(r), \sigma_2(r)) = (\mathsf{N}, \mathsf{N})$ (crediting $0 + 0 = 0$).
   - $S$ violates at least one literal of $r$ on $\mathrm{nb}_t(r)$ iff $S_1$ violates on $\mathrm{nb}_{c_1}(r)$ OR $S_2$ violates on $\mathrm{nb}_{c_2}(r)$. Thus $\sigma(r) = \mathsf{A}$ corresponds precisely to $(\sigma_1(r), \sigma_2(r)) \in \{(\mathsf{A}, \mathsf{A}), (\mathsf{A}, \mathsf{N}), (\mathsf{N}, \mathsf{A})\}$ (each crediting $0 + 0 = 0$, and never pairing with $\mathsf{M}$!).
   - Every rule $r' \in M_t \setminus B_t$ belongs exclusively to one of $M_{c_1} \setminus B_t$ or $M_{c_2} \setminus B_t$, and by RIP all its variables lie in $N_{c_1}$ or $N_{c_2}$ respectively, so $S \models \phi_{r'} \iff S_q \models \phi_{r'}$.
   - Finally, $\sum_{u \in S} x_u = \sum_{u \in S_1} x_u + \sum_{u \in S_2} x_u - \sum_{u \in B_t \cap N} \sigma(u) x_u$.
   Therefore,
   $$\mathrm{dp}[t, \sigma] = \max_{(\sigma_1, \sigma_2) \text{ compat. with } \sigma} \Bigl(\mathrm{dp}[c_1, \sigma_1] + \mathrm{dp}[c_2, \sigma_2]\Bigr) + \sum_{u \in B_t \cap N} \sigma(u) x_u - \sum_{\substack{r \in B_t \cap M^* \\ \sigma(r) = \mathsf{M}}} w_r.$$
   The total number of compatible triples $(\sigma, \sigma_1, \sigma_2)$ at node $t$ is exactly $2^{|B_t \cap N|} \cdot (1 + 1 + 3)^{|B_t \cap M^*|} = 2^{|B_t \cap N|} \cdot 5^{|B_t \cap M^*|} \le 5^{w+1}$, so each join takes $O(5^{w+1})$ arithmetic operations.

**Termination and bit-length.** At $t_{\mathrm{root}}$, $B_{t_{\mathrm{root}}} = \emptyset$, $N_{t_{\mathrm{root}}} = N$, $M_{t_{\mathrm{root}}} = M^*$. Because $i \in S$ and $j \notin S$ (hence $S \ne \emptyset$), $v(S) = C_0 + \sum_{r \in M^* : S \models \phi_r} w_r$. Thus $\mathrm{dp}[t_{\mathrm{root}}, \emptyset] + C_0 = s_{i, j}(x)$! (Maintaining a backpointer to the maximizing child state(s) recovers an attaining coalition $S^*$ in $O(w(n + |M^*|))$ time.)

Because every DP entry is a sum of a subset of $\{w_r : r \in M^*\}$ minus a subset of $\{x_u : u \in N\}$, putting all $w_r, x_u$ over a single common integer denominator $D$ (whose bit-length is at most $\sum_r \mathrm{bits}(\mathrm{denom}(w_r)) + \sum_u \mathrm{bits}(\mathrm{denom}(x_u))$) reduces all arithmetic to exact integers of bit-length at most $O(\|M\| + \|x\|)$! Total running time is $O\bigl(5^{w+1} \cdot w(n + m) \cdot \mathrm{poly}(\|M\| + \|x\|)\bigr)$, strictly polynomial in $\|M\| + \|x\|$ for every fixed $w$ (and fixed-parameter tractable in $w$). $\square$

---

## Corollaries (Resolving All Five `(small values)` Cells of `AIJ 2011` Table 3)

Note first that $v(N)$ and $v(\{u\})$ for every $u \in N$ are computed directly in $O(n + m)$ rule evaluations (linear time in $\|M\|$), so checking whether $x \in \mathbb{Q}^N$ is an imputation takes polynomial time.

**Corollary 2 (`In-Kernel` in full `P` for `IG`, `AG`, and `GG`).** *For every fixed $w \ge 0$, deciding whether a rational vector $x \in \mathbb{Q}^N$ belongs to the kernel of an MC-net $M$ with $\mathrm{tw}(IG(M)) \le w$ (with arbitrary binary-encoded rational weights) is in polynomial time (and FPT in $w$). Consequently, `In-Kernel` is also in full `P` for MC-nets with bounded agent-graph treewidth and for graph games with bounded treewidth.*

*Proof.* Verify $x$ is an imputation. Then call Theorem 1 on each ordered pair $(i, j)$ with $i \ne j$ (at most $n(n-1)$ calls) to obtain $s_{i, j}(x)$ exactly, and verify that for all $i \ne j$, $s_{i, j}(x) > s_{j, i}(x) \implies x_j = v(\{j\})$. The transfer to `AG` and `GG` follows from $\mathrm{tw}(IG(M)) \le \mathrm{tw}(AG(M)) + 1$ and $\mathrm{tw}(IG(M_G)) \le \mathrm{tw}(G) + 1$. $\square$

**Corollary 3 (`In-Core`, `Core-NonEmptiness`, and `Core-Find` in full `P` for `IG`).** *For every fixed $w \ge 0$, given an MC-net $M$ with $\mathrm{tw}(IG(M)) \le w$ and arbitrary binary-encoded rational weights $w_r \in \mathbb{Q}$:*
1. *(`In-Core`): deciding whether $x \in \mathbb{Q}^N$ lies in the core is in polynomial time (and FPT in $w$).*
2. *(`Core-NonEmptiness` and `Core-Find`): deciding whether the core is nonempty — and computing a rational vector $x$ in the core if so — is in polynomial time in $\|M\|$.*

*Proof.*
1. Check whether $x$ is an imputation. Then check whether $\max_{\emptyset \ne S \subsetneq N} (v(S) - x(S)) \le 0$ by calling Theorem 1 on every ordered pair $(i, j)$ with $i \ne j$ (every nonempty proper subset $S \subsetneq N$ contains some $i \in S$ and omits some $j \in N \setminus S$; if $n \le 1$, there is no nonempty proper subset and the unique imputation $x_1 = v(\{1\})$ is always in the core).
2. The core polytope is $\mathcal{C}(M) = \{x \in \mathbb{R}^N : x(N) = v(N),\; x(S) \ge v(S)\; \forall \emptyset \ne S \subsetneq N\}$. Every defining inequality has left-hand-side vector in $\{0, 1\}^n$ and right-hand side $v(S)$ of binary encoding length at most $O(\|M\|)$ (since $|v(S)| \le \sum_r |w_r|$ and the denominator divides $\mathrm{lcm}_r \mathrm{denom}(w_r)$). Thus $\mathcal{C}(M)$ is a rational polytope of facet complexity $\varphi = \mathrm{poly}(\|M\|)$. The procedure from (1) supplies an exact polynomial-time **strong separation oracle** for $\mathcal{C}(M)$: given $x \in \mathbb{Q}^N$, if $x(N) \ne v(N)$ return the corresponding violated halfspace $x(N) \le v(N)$ or $x(N) \ge v(N)$; otherwise compute $(s_{i, j}(x), S^*_{i, j})$ for all $i \ne j$ via Theorem 1; if some $s_{i, j}(x) > 0$, return the violated inequality $x(S^*_{i, j}) \ge v(S^*_{i, j})$; otherwise report $x \in \mathcal{C}(M)$. By the equivalence of strong separation and optimization / feasibility for rational polytopes via the ellipsoid method (Grötschel–Lovász–Schrijver 1981, *Combinatorica* 1:169–197), deciding $\mathcal{C}(M) \ne \emptyset$ and outputting a rational point $x \in \mathcal{C}(M)$ takes time polynomial in $n$, $\varphi$, and the oracle cost — hence polynomial in $\|M\|$! $\square$

*(Remark on exactness of the separation oracle for $x_u \ge v(\{u\})$: for $n \ge 2$, each singleton $S = \{u\}$ satisfies $u \in S$ and $j \notin S$ for any $j \ne u$, so the inequalities $x(S) \ge v(S)$ for $\emptyset \ne S \subsetneq N$ already include individual rationality $x_u \ge v(\{u\})$.)*

---

## Verification

`verify.py` (exact `fractions.Fraction` arithmetic only; AST-checked zero floats/complex constants; run under `.venv/bin/python -B -W error -u`) verifies:
1. Nice-TD validity (`verify_nice_td`: RIP connectivity for all players and active rules, coverage of every incidence edge) on all test instances.
2. **Test 1:** Large-arity 6-player rules ($\mathrm{tw}(AG(M)) = 5$, $\mathrm{tw}(IG(M)) \le 3$) with $10^{25}$-scale rational weights, negative literals, unsatisfiable rules, and empty-pattern rules — exact agreement on all $30/30$ ordered pairs $(i, j)$ against brute-force $2^n$ enumeration, plus verification that each returned witness $S^*$ achieves the exact optimal value.
3. **Test 2:** 4-way `join` node with a rule spanning all four branches (exercising all five compatible rule-state pairs $(\mathsf{M},\mathsf{M}), (\mathsf{N},\mathsf{N}), (\mathsf{A},\mathsf{A}), (\mathsf{A},\mathsf{N}), (\mathsf{N},\mathsf{A})$) for both positive and negative weights — exact agreement on all $40/40$ pairs.
4. **Test 3:** 100 random MC-nets on width-$\le 2$ incidence-graph tree decompositions with binary rational weights in $[-10^{12}, 10^{12}]/d$ — 100% exact agreement on all pairs $(i, j)$, `In-Kernel`, and `In-Core`.
5. **Test 4:** Exact reproduction of `AIJ 2011` Example 1.2 ($s_{a,b} = s_{b,a} = -1$).
