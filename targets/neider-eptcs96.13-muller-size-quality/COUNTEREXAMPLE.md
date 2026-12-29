# Counterexample: Memory Size vs. Score-Level Tradeoff in Muller Games

**Target:** Daniel Neider, Roman Rabinovich, and Martin Zimmermann, *Down the Borel Hierarchy: Solving Muller Games via Safety Games*, *GandALF 2012*, *EPTCS* **96**:169–182 (`doi:10.4204/EPTCS.96.13`, `arXiv:1210.2457`, diamond OA), Section 7 (*Conclusion*, p. 181).

## Disproved Conjecture

> "The quality of a strategy can be measured by its level in the hierarchy. We conjecture that there is always a finite-state winning strategy of minimal size in the least non-empty level of this hierarchy, i.e., there is no tradeoff between size and quality of a strategy."

Using Definition 1 (p. 172), Lemma 2 (p. 172), and the exact wording on p. 181 ("the third level of this hierarchy is always non-empty, and there are games in which the second level is empty"), the $k$-th level ($k \in \{1, 2, 3, \dots\}$) consists of finite-state winning strategies $\sigma$ for Player 0 satisfying $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) < k$ (equivalently, $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) \le k - 1$) for every play $\rho$ consistent with $\sigma$:
- Level 1: $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) = 0$.
- Level 2: $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) \le 1$.
- Level 3: $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) \le 2$ (always non-empty by Lemma 2).

*(Notice our counterexample refutes the conjecture even under any strictly monotone relabeling of levels, because it separates $\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$ from $\mathrm{MaxSc}_{\mathcal{F}_1} \ge 2$!)*

---

## The 7-Vertex Strongly Connected Muller Game $\mathcal{G}$

Define $\mathcal{G} = (\mathcal{A}, \mathcal{F}_0, \mathcal{F}_1)$ with arena $\mathcal{A} = (V, V_0, V_1, E)$:
- **Vertices:** $V = \{a, b, c, d, e, f, g\}$ ($|V| = 7$), partitioned into
  $$V_0 = \{a, d\}, \qquad V_1 = \{b, c, e, f, g\}.$$
- **Edges:**
  $$\begin{aligned}
  E(a) &= \{b, c, d\}, \\
  E(b) &= \{a, b\}, \qquad E(c) = \{a, c\}, \\
  E(d) &= \{a, e, f, g\}, \\
  E(e) &= \{d\}, \qquad E(f) = \{d\}, \qquad E(g) = \{d\}.
  \end{aligned}$$
  *(Every vertex has out-degree $\ge 1$, and $\mathcal{A}$ is strongly connected: $b, c \to a \to d \to e, f, g \to d \to a \to b, c$.)*
- **Winning conditions:** Let $\mathrm{Loops}(\mathcal{A})$ be the set of all non-empty subsets $F \subseteq V$ inducing a strongly connected subgraph of $\mathcal{A}$ with at least one edge ($|\mathrm{Loops}(\mathcal{A})| = 44$, verified in `verify.py`). Set
  $$\mathcal{F}_0 := \bigl\{\{b\},\; \{c\},\; \{a, b, c\},\; \{d, e, f, g\}\bigr\}, \qquad \mathcal{F}_1 := \mathrm{Loops}(\mathcal{A}) \setminus \mathcal{F}_0$$
  (so $|\mathcal{F}_0| = 4$ and $|\mathcal{F}_1| = 40$). In particular, note that $\mathcal{F}_1$ contains:
  - $\{a, b\}, \{a, c\}, \{a, d\}, \{d, e\}, \{d, f\}, \{d, g\}$ (all 2-vertex loops in $\mathcal{A}$), and
  - every loop contained in $\{a, d, e, f, g\}$ except $\{d, e, f, g\}$ (so **no** set in $\mathcal{F}_0$ is contained in $\{a, d, e, f, g\} \setminus \{x\}$ for any $x \in \{e, f, g\}$; note that our proof holds identically if the 5 non-self-loop singletons are also counted as loops and placed in $\mathcal{F}_1$).

*(Note: All four sets in $\mathcal{F}_0$ are genuine loops of $\mathcal{A}$: $\{b\}$ and $\{c\}$ have self-loops; $\{a, b, c\}$ is strongly connected via $b \to a \to c \to a \to b$; $\{d, e, f, g\}$ is strongly connected via $e, f, g \leftrightarrow d$.)*

---

## Proof of Refutation

We establish four facts. Together they refute the conjecture **both** for strategies winning from a single vertex ($a \in W_0(\mathcal{G})$) **and** for uniform strategies winning from all of $W_0(\mathcal{G}) = V$, and for **both** Moore (`Init`/`Upd`/`Nxt` as defined on p. 171) and Mealy finite-state strategy conventions.

### Fact 1: $W_0(\mathcal{G}) = V$ and the minimal winning strategy size is $2$.

- **Explicit 2-state uniform winning strategy $\sigma_2$:** Take $M_2 = \{0, 1\}$, $\mathrm{Init}_2(v) = 0$ for all $v \in V$,
  $$\mathrm{Upd}_2(m, v) = \begin{cases} 1 & v = b, \\ 0 & v = c, \\ m & \text{otherwise,} \end{cases}
  \qquad
  \mathrm{Nxt}_2(v, m) = \begin{cases} b & v = a,\, m = 0, \\ c & v = a,\, m = 1, \\ a & v = d. \end{cases}$$
  Let $\rho$ be any play consistent with $\sigma_2$ from any starting vertex $v \in V$. From any vertex in $\{d, e, f, g\}$, the play reaches $a$ within two steps and never returns to $\{d, e, f, g\}$. Once inside $\{a, b, c\}$, if Player 1 stays forever on the self-loop at $b$ (resp. $c$), then $\mathrm{Inf}(\rho) = \{b\} \in \mathcal{F}_0$ (resp. $\{c\} \in \mathcal{F}_0$); otherwise Player 1 returns to $a$ infinitely often, and because $\mathrm{Upd}_2$ alternates between $0$ (after $c$) and $1$ (after $b$), $\sigma_2$ visits both $b$ and $c$ infinitely often, yielding $\mathrm{Inf}(\rho) = \{a, b, c\} \in \mathcal{F}_0$. Hence $\sigma_2$ wins from every $v \in V$, so $W_0(\mathcal{G}) = V$ and the minimal winning strategy size (from $a$ or from $V$) is at most $2$.
  *(Exact score of $\sigma_2$: $\mathrm{MaxSc}_{\mathcal{F}_1} = 2$, achieved on $a \to b \to b \to a$.)*

- **No 1-state (positional) strategy wins from $a$ (or from $V$):** Let $\sigma$ be any positional strategy for Player 0 ($\sigma(a) \in \{b, c, d\}$, $\sigma(d) \in \{a, e, f, g\}$).
  - If $\sigma(a) = b$: Player 1 plays $b \to a$ always, producing $(ab)^\omega$ with $\mathrm{Inf} = \{a, b\} \in \mathcal{F}_1$.
  - If $\sigma(a) = c$: Player 1 plays $c \to a$ always, producing $(ac)^\omega$ with $\mathrm{Inf} = \{a, c\} \in \mathcal{F}_1$.
  - If $\sigma(a) = d$ and $\sigma(d) = a$: the unique play is $(ad)^\omega$ with $\mathrm{Inf} = \{a, d\} \in \mathcal{F}_1$.
  - If $\sigma(a) = d$ and $\sigma(d) = x \in \{e, f, g\}$: the unique play is $a(dx)^\omega$ with $\mathrm{Inf} = \{d, x\} \in \mathcal{F}_1$.
  In all cases $\sigma$ loses from $a$. Thus the minimal winning strategy size is **exactly $2$** (both from $a$ and uniformly from $W_0(\mathcal{G}) = V$).

### Fact 2: Level 1 ($\mathrm{MaxSc}_{\mathcal{F}_1} = 0$) is empty (from $a$ and from $V$).

Let $\sigma$ be *any* strategy for Player 0 (even infinite-memory) starting from $a$. Consider the first move $\sigma(a) \in \{b, c, d\}$:
- If $\sigma(a) = b$: Player 1 replies $b \to a$. By Definition 1, $\mathrm{Sc}_{\{a,b\}}(a) = 0, \mathrm{Acc}_{\{a,b\}}(a) = \{a\}$, so $\mathrm{Sc}_{\{a,b\}}(ab) = 1$, and $\{a, b\} \in \mathcal{F}_1$.
- If $\sigma(a) = c$: Player 1 replies $c \to a$. Similarly $\mathrm{Sc}_{\{a,c\}}(ac) = 1$ with $\{a, c\} \in \mathcal{F}_1$.
- If $\sigma(a) = d$: $\mathrm{Sc}_{\{a,d\}}(ad) = 1$ with $\{a, d\} \in \mathcal{F}_1$ (since $\mathrm{Acc}_{\{a,d\}}(a) = \{a\}$ and $d \in \{a, d\}$).

Thus every strategy from $a$ (hence every uniform strategy from $V$) admits a play with $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) \ge 1$. Level 1 is empty.

### Fact 3: Level 2 ($\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$) is non-empty (hence the least non-empty level).

Define the 3-state uniform strategy $\sigma_3$ with $M_3 = \{0, 1, 2\}$,
$$\mathrm{Init}_3(v) = \begin{cases} 1 & v = e, \\ 2 & v = f, \\ 0 & v \in \{a, b, c, d, g\}, \end{cases}
\qquad
\mathrm{Upd}_3(m, v) = \begin{cases} 1 & v = e, \\ 2 & v = f, \\ 0 & v = g, \\ m & \text{otherwise,} \end{cases}
\qquad
\mathrm{Nxt}_3(v, m) = \begin{cases} d & v = a, \\ e & v = d,\, m = 0, \\ f & v = d,\, m = 1, \\ g & v = d,\, m = 2. \end{cases}$$

Let $\rho$ be any play consistent with $\sigma_3$ from any starting vertex $v_0 \in V$.
- **Winning:**
  - If $v_0 \in \{b\}$ (resp. $\{c\}$), either $\rho = b^\omega$ with $\mathrm{Inf}(\rho) = \{b\} \in \mathcal{F}_0$ (resp. $c^\omega$ with $\{c\} \in \mathcal{F}_0$), or $\rho = b^k a d \tau$ (resp. $c^k a d \tau$) for some $k \ge 1$, where $\tau = (e d f d g d)^\omega$.
  - If $v_0 = a$, then $\rho = a d (e d f d g d)^\omega$.
  - If $v_0 = d$ or $g$, then $\rho$ starts with $d$ or $gd$ and continues $(e d f d g d)^\omega$.
  - If $v_0 = e$, then $\mathrm{Init}_3(e) = 1$, so $\rho = e d (f d g d e d)^\omega$.
  - If $v_0 = f$, then $\mathrm{Init}_3(f) = 2$, so $\rho = f d (g d e d f d)^\omega$.
  In every case not staying on a self-loop at $b$ or $c$, $\mathrm{Inf}(\rho) = \{d, e, f, g\} \in \mathcal{F}_0$. Thus $\sigma_3$ is a uniform winning strategy from $W_0(\mathcal{G}) = V$.
- **Bound $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) \le 1$:** Check every $F \in \mathcal{F}_1$ on every possible play $\rho$ above:
  - Note first that `b` (resp. `c`) can only appear in a prefix $b^k$ (resp. $c^k$) before $a d$, never again. Since $F \neq \{b\}$ and $F \neq \{c\}$ (as $\{b\}, \{c\} \in \mathcal{F}_0$), any $F \in \mathcal{F}_1$ containing $b$ (resp. $c$) must contain some vertex outside $\{b\}$ (resp. $\{c\}$); once the play leaves $b^k$ (resp. $c^k$), it moves to $a$ (at most one completion of $\{a, b\}$) and then to $d$, never seeing $b$ again. Any $F \in \mathcal{F}_1$ containing $b$ and a vertex of $\{d, e, f, g\}$ can at best complete $F$ once on a prefix containing $b^k a d \dots$ before $b$ disappears forever (and if it misses any vertex of $F$ after leaving $b$, its score stays $0$; once completed once, the accumulator resets to $\emptyset$ and can never again collect $b$). Hence $\mathrm{MaxSc}_F(\rho) \le 1$. (Same for $c$.)
  - Any $F \in \mathcal{F}_1$ containing $a$ and disjoint from $\{b, c\}$ sees $a$ at most once (at the start of $a d \dots$), so $\mathrm{MaxSc}_F(\rho) \le 1$ for the same reason.
  - Any $F \in \mathcal{F}_1$ contained in $\{d, e, f, g\}$ is a **proper** subset of $\{d, e, f, g\}$ (as $\{d, e, f, g\} \in \mathcal{F}_0$) and is a loop of $\mathcal{A}$, so it must contain $d$ and omit at least one vertex $x \in \{e, f, g\}$. In $\rho$, after any initial prefix outside $\{d, e, f, g\}$, the suffix is a shift of $(e d f d g d)^\omega$. Between any two consecutive occurrences of $x$, the play visits the remaining two vertices of $\{e, f, g\} \setminus \{x\}$ **at most once each** (separated by $d$), so every vertex of $F \setminus \{d\}$ is visited at most once between resets by $x$! Therefore $\mathrm{Sc}_F$ can reach at most $1$ before $x$ resets both $\mathrm{Sc}_F$ and $\mathrm{Acc}_F$ to $0$.

Hence $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho) \le 1 < 2$ for every $v_0 \in V$ and every $\rho \in \mathrm{Beh}_{\mathcal{A}}(v_0, \sigma_3)$ (with equality $1$ attained from $a$ and on every play leaving $b^k$ or $c^k$, and $0$ on $b^\omega, c^\omega$). Therefore $\sigma_3$ belongs to **Level 2**, which is the least non-empty level of the hierarchy (both from $a$ and from $V$).

*(This bound is also verified exhaustively via exact BFS over the product graph $(v, m, \mathrm{Sc}_F, \mathrm{Acc}_F)$ for all $40$ loops $F \in \mathcal{F}_1$ in `verify.py`.)*

### Fact 4: Every 2-state finite-state winning strategy from $a$ (a fortiori from $V$) satisfies $\mathrm{MaxSc}_{\mathcal{F}_1} \ge 2$.

Let $\sigma$ be any finite-state winning strategy for Player 0 from $a$ implemented by any memory structure $\mathcal{M} = (M, \mathrm{Init}, \mathrm{Upd})$ and next-move function $\mathrm{Nxt} : V_0 \times M \to V$ with $|M| \le 2$ (this applies verbatim whether $\sigma(wv) = \mathrm{Nxt}(v, \mathrm{Upd}^*(wv))$ [Moore] or $\sigma(wv) = \mathrm{Nxt}(v, \mathrm{Upd}^*(w))$ [Mealy], and allows arbitrary $\mathrm{Init} : V \to M$ and $\mathrm{Upd} : M \times V \to M$).

- **Case 1: Some play $\rho \in \mathrm{Beh}_{\mathcal{A}}(a, \sigma)$ takes the edge $a \to b$ (or symmetrically $a \to c$).**
  Let $w a$ be a prefix of $\rho$ such that $\sigma(w a) = b$. Then the finite play prefix $w a b$ is consistent with $\sigma$. Since $b \in V_1$ and $(b, b), (b, a) \in E$, Player 1 can take the self-loop at $b$ once and return to $a$, forming a play prefix $w a b b a$ consistent with $\sigma$ (which extends to some infinite play $\rho' \in \mathrm{Beh}_{\mathcal{A}}(a, \sigma)$ since every vertex has out-degree $\ge 1$).
  Consider the loop $F = \{a, b\} \in \mathcal{F}_1$. Since $\mathrm{Last}(w a) = a \in F$, Definition 1 ensures that either:
  - $\mathrm{Sc}_F(w a) = 0$ and $\mathrm{Acc}_F(w a) = \{a\}$, in which case $\mathrm{Sc}_F(w a b) = 1, \mathrm{Acc}_F(w a b) = \emptyset$, $\mathrm{Sc}_F(w a b b) = 1, \mathrm{Acc}_F(w a b b) = \{b\}$, and $\mathrm{Sc}_F(w a b b a) = 2$;
  - $\mathrm{Sc}_F(w a) \ge 1$ and $\mathrm{Acc}_F(w a) = \emptyset$, in which case $\mathrm{Sc}_F(w a b) \ge 1, \mathrm{Acc}_F(w a b) = \{b\}$, $\mathrm{Sc}_F(w a b b) \ge 1, \mathrm{Acc}_F(w a b b) = \{b\}$, and $\mathrm{Sc}_F(w a b b a) \ge 2$; or
  - $\mathrm{Sc}_F(w a) \ge 1$ and $\mathrm{Acc}_F(w a) = \{a\}$, in which case $\mathrm{Sc}_F(w a b) \ge 2$, $\mathrm{Sc}_F(w a b b) \ge 2$, and $\mathrm{Sc}_F(w a b b a) \ge 3$.
  *(Note that $\mathrm{Acc}_F(w a) = \{b\}$ is impossible because $a$ was just visited: either $\mathrm{Acc}_F(w)$ contained $b$ and incremented $\mathrm{Sc}_F$ resetting $\mathrm{Acc}_F$ to $\emptyset$, or $\mathrm{Acc}_F(w)$ did not contain $b$ and added $a$ to $\mathrm{Acc}_F$.)*
  In every case, $\mathrm{MaxSc}_{\mathcal{F}_1}(\rho') \ge \mathrm{Sc}_{\{a,b\}}(w a b b a) \ge 2$.
  The subcase where $\rho$ takes $a \to c$ is identical using $c \to c \to a$ and $F = \{a, c\} \in \mathcal{F}_1$.

- **Case 2: No play $\rho \in \mathrm{Beh}_{\mathcal{A}}(a, \sigma)$ ever takes $a \to b$ or $a \to c$.**
  Then every play $\rho \in \mathrm{Beh}_{\mathcal{A}}(a, \sigma)$ visits only vertices in $S := \{a, d, e, f, g\}$. Because $\mathrm{Nxt}(d, \cdot)$ depends only on $m \in M$ and $|M| \le 2 < 3 = |\{e, f, g\}|$, there exists a vertex $x \in \{e, f, g\} \setminus \{\mathrm{Nxt}(d, m) : m \in M\}$. Since $\rho_0 = a \neq x$ and the sole predecessor of $x$ in $\mathcal{A}$ is $d$, no play $\rho \in \mathrm{Beh}_{\mathcal{A}}(a, \sigma)$ ever visits $x$. Hence $\mathrm{Inf}(\rho) \subseteq S \setminus \{x\}$. However, every set in $\mathcal{F}_0 = \{\{b\}, \{c\}, \{a, b, c\}, \{d, e, f, g\}\}$ contains either $b$, $c$, or $x$, so $\mathrm{Inf}(\rho) \notin \mathcal{F}_0$, i.e., $\mathrm{Inf}(\rho) \in \mathcal{F}_1$. This contradicts that $\sigma$ is winning for Player 0 from $a$.

Combining Facts 1–4: the least non-empty level of the hierarchy is **Level 2** ($\mathrm{MaxSc}_{\mathcal{F}_1} \le 1$, witnessed by the 3-state strategy $\sigma_3$), the minimal size of a finite-state winning strategy is **$2$** (witnessed by $\sigma_2$), and **no** finite-state winning strategy of size $2$ lies in Level 2. Therefore the conjecture is **FALSE**. $\square$
