# Complete Resolution of Gwynne–Kullmann Conjecture `con:whardc` (Asymmetric Width of $X_1(F)$)

We resolve `Conjecture con:whardc` (`arXiv:1309.3060v4` `L2642–2644`; `arXiv:1406.7398v2` `L3274–3276`) completely and self-containedly under both possible conventions for the clause ordering in $X_1(F)$:

- **Theorem 1 (Global linear order $\le$ on $\Va$ — intended reading):** **TRUE** with the explicit linear bound
  $$\whardness(X_1^{\le}(F)) \le \wid(X_1^{\le}(F)) \le c(F) + 2$$
  for every XOR-clause-set $F \in \Cls$ and every linear order $\le$ on $\Va$ (giving $\alpha(0) = 0$, $\alpha(1) = 1$, $\alpha(2) = 3$ from `1406.7398v2` `L3277`, and $\alpha(m) = m + 2$ for all $m \ge 3$).
- **Theorem 2 (Independent per-clause orders $\le_C$ — literal reading of `1406.7398v2` `L2932`):** **FALSE** already at $c(F) = 2$ and $\twidthin(F) = 2$: there exists a family of $2$-clause XOR-clause-sets $F_r$ ($r \ge 10$) with per-clause orderings $\le_{C_1}, \le_{C_2}$ such that $\wid(X_1(F_r)) > r/240$, and (for $r \ge 1440$) $\whardness(X_1(F_r)) > r/480$. This also refutes the literal per-clause reading of `conj:whdtwX1` and shows that `cor:whd2xor` (`1406.7398v2` `L3258`) strictly requires a shared global order $\le$.

All definitions match `arXiv:1406.7398v2` (`def:whd` `L2111–2123`, `def:1softxor` `L2881–2892`, and `L2932`).

---

## 1. Preliminaries

For a CNF clause-set $G \in \Cls$, a *path decomposition* of width $p \in \NNZ$ of its primal graph is a finite sequence of bags $B_1, \dots, B_s \subseteq \var(G)$ such that:
1. (Size) $|B_j| \le p + 1$ for every $j \in \{1, \dots, s\}$;
2. (Clause coverage) for every clause $D \in G$, there exists $j \in \{1, \dots, s\}$ with $\var(D) \subseteq B_j$;
3. (Running intersection) for every variable $v \in \var(G)$, the index set $\{j \in \{1, \dots, s\} : v \in B_j\}$ is a nonempty contiguous interval.

Notice that if $G$ admits a path decomposition $B_1, \dots, B_s$ of width $p$, then for any partial assignment $\vp \in \Pass$, the sequence $B_1 \setminus \var(\vp), \dots, B_s \setminus \var(\vp)$ (restricted to $\var(\vp * G)$) is a path decomposition of width $\le p$ for $\vp * G$: every surviving clause $D' = D \setminus \ol{\vp}$ satisfies $\var(D') = \var(D) \setminus \var(\vp) \subseteq B_j \setminus \var(\vp)$, and removing a variable from all bags preserves running intersection and does not increase bag sizes.

---

## 2. Theorem 1: Global Linear Order $\le$ ($\whardness(X_1^{\le}(F)) \le \wid(X_1^{\le}(F)) \le c(F) + 2$)

**Lemma 1 (Symmetric width bounded by pathwidth).** Let $G \in \Usat$ be an unsatisfiable clause-set admitting a path decomposition $B_1, \dots, B_s$ of width $p \in \NNZ$. Then $\wid(G) \le p + 1$.

*Proof.* If $\bot \in G$, then $\bot$ is derived immediately in width $0 \le p + 1$. Assume $\bot \notin G$ (hence $s \ge 1$). Set $B_0 := \emptyset$, $B_{s+1} := \emptyset$, and for each $j \in \{0, 1, \dots, s\}$ define
$$S_j := B_j \cap B_{j+1}, \qquad V_{\le j} := \bigcup_{i=1}^j B_i, \qquad G_{\le j} := \{D \in G : \var(D) \subseteq V_{\le j}\}$$
(so $S_0 = S_s = \emptyset$, $V_{\le 0} = \emptyset$, $G_{\le 0} = \emptyset$, and $G_{\le s} = G$). Notice that for each $j \in \{1, \dots, s\}$, running intersection implies $V_{\le j-1} \cap B_j = B_{j-1} \cap B_j = S_{j-1}$: clearly $B_{j-1} \cap B_j \subseteq V_{\le j-1} \cap B_j$, and conversely if $v \in B_i \cap B_j$ for some $i \le j - 1$, then $v \in B_{j-1}$ by contiguity.

Also define, for each $j \in \{0, 1, \dots, s\}$, the set $\mathcal{C}_j$ of inclusion-minimal clauses $E \in \Cl$ such that $\var(E) \subseteq S_j$ and $G_{\le j} \models E$. Every clause $E \in \mathcal{C}_j$ satisfies $|E| = |\var(E)| \le |S_j| \le p + 1$.

We prove by induction on $j \in \{0, 1, \dots, s\}$ that every clause $E \in \mathcal{C}_j$ admits a resolution derivation from $G_{\le j}$ in which every clause (axiom and resolvent) has length at most $p + 1$.

- *Base case ($j = 0$):* $S_0 = \emptyset$ and $G_{\le 0} = \emptyset$. The only clause over $\emptyset$ is $\bot$, and $\emptyset \not\models \bot$, so $\mathcal{C}_0 = \emptyset$; the claim holds vacuously.
- *Inductive step ($j - 1 \to j$, $1 \le j \le s$):* Define
  $$H_j := \mathcal{C}_{j-1} \cup \{D \in G : \var(D) \subseteq B_j\}.$$
  Every clause in $H_j$ has variables contained in $B_j$ (since $S_{j-1} \subseteq B_j$) and thus length $\le |B_j| \le p + 1$. By the induction hypothesis, every clause of $\mathcal{C}_{j-1}$ has a width-$(p+1)$ derivation from $G_{\le j-1} \subseteq G_{\le j}$, and every $D \in G$ with $\var(D) \subseteq B_j$ is an axiom of $G_{\le j}$ of length $\le p + 1$.

  Fix any $E \in \mathcal{C}_j$. We first show $H_j \models E$. Suppose for contradiction that there exists a total assignment $\tau : B_j \to \{0, 1\}$ satisfying $H_j$ and falsifying $E$. Let $\tau' := \tau|_{S_{j-1}}$, and let $E_{\tau'} := \{v \in S_{j-1} : \tau'(v) = 0\} \cup \{\ol{v} : v \in S_{j-1}, \tau'(v) = 1\}$ be the unique full clause over $S_{j-1}$ falsified by $\tau'$. Since $\tau$ satisfies $\mathcal{C}_{j-1}$, no subset of $E_{\tau'}$ belongs to $\mathcal{C}_{j-1}$; by definition of $\mathcal{C}_{j-1}$ (taking a minimal entailed subset if any existed), $G_{\le j-1} \not\models E_{\tau'}$. Hence there exists an assignment $\sigma : V_{\le j-1} \to \{0, 1\}$ satisfying $G_{\le j-1}$ and falsifying $E_{\tau'}$, i.e., agreeing with $\tau$ on $S_{j-1} = V_{\le j-1} \cap B_j$. Thus $\rho := \sigma \cup \tau : V_{\le j} \to \{0, 1\}$ is a well-defined assignment. For every $D \in G_{\le j}$:
  - if $\var(D) \subseteq B_j$, then $\rho$ satisfies $D$ because $\tau$ satisfies $H_j$;
  - otherwise, by property (2) of the path decomposition, some $i \in \{1, \dots, s\}$ has $\var(D) \subseteq B_i$; we cannot have $i > j$ (if $i > j$ and $\var(D) \subseteq V_{\le j}$, then running intersection yields $\var(D) \subseteq B_j$, contradiction!), so $i \le j - 1$, hence $D \in G_{\le j-1}$, and $\rho$ satisfies $D$ because $\sigma$ satisfies $G_{\le j-1}$.
  Thus $\rho$ satisfies $G_{\le j}$ while falsifying $E$ (as $\var(E) \subseteq S_j \subseteq B_j$), contradicting $G_{\le j} \models E$. Therefore $H_j \models E$.

  Now let $\vp_E$ be the partial assignment falsifying every literal of $E$. Then $\vp_E * H_j$ is an unsatisfiable clause-set over variables contained in $B_j \setminus \var(E)$. By completeness of resolution (e.g., resolving out the variables of $B_j \setminus \var(E)$ via DP-reduction), there is a resolution refutation $T$ of $\vp_E * H_j$ using only variables in $B_j \setminus \var(E)$, so every clause of $T$ has length at most $|B_j| - |E|$. Restoring the literals of $E$ that were deleted by $\vp_E$ turns each axiom of $\vp_E * H_j$ back into its parent clause in $H_j$ (a subset of $B_j$) and yields a valid resolution derivation from $H_j$ of some subclause $E' \subseteq E$, in which every clause has variables contained in $B_j$ and thus length at most $|B_j| \le p + 1$. (Every resolution step on $v \in B_j \setminus \var(E)$ remains valid after restoring subsets of $E$, since $E$ is clash-free and $\var(E)$ does not contain $v$.) Finally, since $G_{\le j} \models H_j \models E'$ and $E$ is inclusion-minimal in $\mathcal{C}_j$, we must have $E' = E$. Concatenating the width-$(p+1)$ derivations of the clauses of $\mathcal{C}_{j-1}$ used in $H_j$ with this derivation yields a width-$(p+1)$ derivation of $E$ from $G_{\le j}$.

At $j = s$, $S_s = \emptyset$ and $G_{\le s} = G \in \Usat$, so $G \models \bot$ and hence $\bot \in \mathcal{C}_s$ (as $\bot$ has no proper subclause). Therefore $\wid(G) \le p + 1$. $\square$

*(Check on the edge case $i > j$ above: suppose $D \in G_{\le j}$ has $\var(D) \subseteq B_i$ for some $i > j$. For every $v \in \var(D)$, since $v \in V_{\le j}$ we have $v \in B_{i'}$ for some $i' \le j$, and also $v \in B_i$ with $i > j$, so by running intersection $v \in B_j$. Thus $\var(D) \subseteq B_j$, as claimed!)*

**Lemma 2 (Pathwidth of $X_1^{\le}(F)$).** Let $\le$ be any linear order on $\Va$, and let $F = \{C_1, \dots, C_m\}$ be any finite XOR-clause-set ($m := c(F) \in \NNZ$). Then the primal graph of $X_1^{\le}(F)$ admits a path decomposition of width at most $m + 1$ (every bag has size at most $m + 2$).

*Proof.* Remove any empty XOR-clause $\emptyset \in F$ (as $X_1^{\le}(\emptyset) = \top$ contributes no variables or clauses; this can only reduce $m$). If no clauses remain (in particular if $m = 0$), then $X_1^{\le}(F) = \top$ has empty variable set and trivial path decomposition (width $0 \le m + 1$). Assume now that $m \ge 1$ and every $C_r$ ($1 \le r \le m$) is nonempty.

Let $V := \var(F) = \{v_1, \dots, v_N\}$ ordered so that $v_1 < v_2 < \dots < v_N$. For each $r \in \{1, \dots, m\}$, put $\ell_r := |C_r| \ge 1$, write the literals of $C_r$ in increasing $\le$-order as $x_{r, 1}, \dots, x_{r, \ell_r}$ (so $\var(x_{r, 1}) < \dots < \var(x_{r, \ell_r})$), and if $\ell_r \ge 3$ let $y_{r, 2}, \dots, y_{r, \ell_r - 1}$ be the fresh auxiliary variables used by $X_1^{\le}(C_r)$ (pairwise disjoint across $r$ and disjoint from $V$).

Maintain an array $\mathrm{act}[1..m]$ initialized to $\mathrm{None}$, and build a sequence of bags while looping $t = 1, 2, \dots, N$ in order. At iteration $t$, let $R_t := \{r \in \{1, \dots, m\} : v_t \in \var(C_r)\}$ (nonempty since $v_t \in V$), and process each $r \in R_t$ sequentially (in arbitrary order within $R_t$). Writing $i \in \{1, \dots, \ell_r\}$ for the unique index with $\var(x_{r, i}) = v_t$, and writing $A_{-r} := \{\mathrm{act}[q] : q \in \{1, \dots, m\} \setminus \{r\},\; \mathrm{act}[q] \neq \mathrm{None}\}$ (so $|A_{-r}| \le m - 1$), execute:
- **If $\ell_r = 1$** ($i = 1$): emit bag $\{v_t\} \cup A_{-r}$ (size $\le m$).
- **If $\ell_r = 2$ and $i = 1$:** emit bag $\{v_t\} \cup A_{-r}$ (size $\le m$), then set $\mathrm{act}[r] := v_t$.
- **If $\ell_r = 2$ and $i = 2$:** emit bag $\{v_t, \mathrm{act}[r]\} \cup A_{-r}$ (size $\le m + 1$), then set $\mathrm{act}[r] := \mathrm{None}$.
- **If $\ell_r \ge 3$ and $i = 1$:** emit bag $\{v_t\} \cup A_{-r}$ (size $\le m$), then set $\mathrm{act}[r] := v_t$.
- **If $\ell_r \ge 3$ and $2 \le i \le \ell_r - 1$:** emit bag $\{v_t, \mathrm{act}[r], y_{r, i}\} \cup A_{-r}$ (size $\le m + 2$), then set $\mathrm{act}[r] := y_{r, i}$.
- **If $\ell_r \ge 3$ and $i = \ell_r$:** emit bag $\{v_t, \mathrm{act}[r]\} \cup A_{-r}$ (size $\le m + 1$), then set $\mathrm{act}[r] := \mathrm{None}$.

We verify all three path-decomposition properties:
1. *Bag size:* Every emitted bag has cardinality at most $3 + (m - 1) = m + 2$, so the width is at most $m + 1$.
2. *Clause coverage:* For each $r \in \{1, \dots, m\}$:
   - if $\ell_r = 1$, the single clause of $X_1^{\le}(C_r)$ has variable set $\{\var(x_{r,1})\}$, contained in the bag emitted at $(r, 1)$;
   - if $\ell_r = 2$, just before step $(r, 2)$ we have $\mathrm{act}[r] = \var(x_{r,1})$, so the bag emitted at $(r, 2)$ contains $\{\var(x_{r,1}), \var(x_{r,2})\}$, covering both clauses of $X_1^{\le}(C_r)$;
   - if $\ell_r \ge 3$, just before step $(r, 2)$ we have $\mathrm{act}[r] = \var(x_{r,1})$, so the bag at $(r, 2)$ contains $\{\var(x_{r,1}), \var(x_{r,2}), y_{r,2}\}$; for each $3 \le i \le \ell_r - 1$, just before step $(r, i)$ we have $\mathrm{act}[r] = y_{r, i-1}$, so the bag at $(r, i)$ contains $\{y_{r, i-1}, \var(x_{r,i}), y_{r,i}\}$; and just before step $(r, \ell_r)$ we have $\mathrm{act}[r] = y_{r, \ell_r - 1}$, so the bag at $(r, \ell_r)$ contains $\{y_{r, \ell_r - 1}, \var(x_{r, \ell_r})\}$.
   Thus every clause of $X_1^{\le}(F)$ has its variables contained in some bag.
3. *Running intersection:*
   - Fix any original variable $v_t \in V$. Since $v_1 < \dots < v_N$, the variable $v_t$ cannot appear in any bag before iteration $t$. During iteration $t$, $v_t$ is explicitly included in every bag emitted. Let $Q_t := \{r \in R_t : \ell_r \ge 2 \text{ and } \var(x_{r, 1}) = v_t\}$. For each $r \in Q_t$, $\mathrm{act}[r]$ is set to $v_t$ at step $(r, 1)$ (during iteration $t$), remains equal to $v_t$ throughout all subsequent bags until step $(r, 2)$ (at some iteration $t_r' > t$), is included in the bag emitted at $(r, 2)$, and is then replaced by $y_{r, 2}$ or $\mathrm{None}$; for $r \notin Q_t$, $\mathrm{act}[r]$ is never set to $v_t$. Hence the bags containing $v_t$ form the exact contiguous interval from the first bag of iteration $t$ to the bag at $(r^*, 2)$ where $r^* \in Q_t$ maximizes the step index of $(r, 2)$ (or to the last bag of iteration $t$ if $Q_t = \emptyset$).
   - Fix any auxiliary variable $y_{r, i}$ ($\ell_r \ge 3$, $2 \le i \le \ell_r - 1$). Because auxiliary sets are pairwise disjoint across $r$ and disjoint from $V$, $y_{r, i}$ appears in no bag before step $(r, i)$, is included in the bag at $(r, i)$ and stored in $\mathrm{act}[r]$, remains in $\mathrm{act}[r]$ (hence in every emitted bag) through step $(r, i + 1)$, is included in the bag at $(r, i + 1)$ and overwritten (or cleared), and never appears again. Thus its bags form a nonempty contiguous interval.

Hence the sequence of bags is a path decomposition of width at most $m + 1$. $\square$

**Proof of Theorem 1.** Let $F \in \Cls$ be any XOR-clause-set with $m := c(F)$, and let $G := X_1^{\le}(F)$. If $G = \top$, then $\whardness(G) = \wid(G) = 0 \le m + 2$. Otherwise, take any partial assignment $\vp \in \Pass$ such that $\vp * G \in \Usat$. By Lemma 2, $G$ has a path decomposition of width $\le m + 1$, and restricting it to $\var(\vp * G)$ gives a path decomposition of $\vp * G$ of width $\le m + 1$. By Lemma 1, $\wid(\vp * G) \le m + 2$. Taking the maximum over all unsatisfiable $\vp * G$ (or directly if $G \in \Usat$) yields
$$\whardness(X_1^{\le}(F)) \le \wid(X_1^{\le}(F)) \le c(F) + 2.$$
Combining with the known values $\alpha(0) = 0$, $\alpha(1) = 1$, $\alpha(2) = 3$ (`1406.7398v2` `L3277`), Conjecture `con:whardc` holds with $\alpha(0) = 0$, $\alpha(1) = 1$, $\alpha(2) = 3$, and $\alpha(m) = m + 2$ for all $m \ge 3$. $\square$

---

## 3. Theorem 2: Independent Per-Clause Orders $\le_C$ (Refutation at $c(F) = 2$, $\twidthin(F) = 2$)

If each clause $C \in F$ is allowed its own ordering $\le_C$ (the literal wording of `1406.7398v2` `L2932`), both `con:whardc` and `conj:whdtwX1` fail already at $c(F) = 2$ and $\twidthin(F) = 2$.

**Lemma 3 (Existence of a $12$-regular bipartite edge-expander multigraph).** Set $d := 12$. For every integer $r \ge 10$, there exist $d$ bijections $\pi_1, \dots, \pi_d : [r] \to [r]$ such that the $d$-regular bipartite multigraph $G_r = (L \sqcup R, E)$ with $L = \{u_1, \dots, u_r\}$, $R = \{w_1, \dots, w_r\}$, and $dr$ distinct labeled edges $E = \{e_{i, c} = \{u_i, w_{\pi_c(i)}\} : i \in [r], c \in [d]\}$ satisfies
$$|\partial U| \ge \frac{|U|}{10} \qquad \text{for every } U \subseteq L \sqcup R \text{ with } 1 \le |U| \le r,$$
where $\partial U$ is the set of edges in $E$ with exactly one endpoint in $U$. In particular, $G_r$ is connected.

*Proof.* Choose $\pi_1, \dots, \pi_d$ independently and uniformly at random from the symmetric group $S_r$. Call a subset $U = A \sqcup B$ ($A \subseteq L$, $B \subseteq R$, $a := |A|$, $b := |B|$) *bad* if $1 \le a + b \le r$ and $|\partial U| < (a + b)/10$. For any $U = A \sqcup B$,
$$|\partial U| = \sum_{c=1}^d |\pi_c(A) \triangle B| \ge d |a - b|,$$
where $\pi_c(A)$ denotes $\{w_{\pi_c(i)} : u_i \in A\}$ (identified with a subset of $[r]$). Thus if $d |a - b| \ge (a + b)/10$, $U$ cannot be bad. In particular, no set with $a = 0$ or $b = 0$ is bad (since $d = 12 > 1/10$).

By symmetry between $(A, B)$ and $(B, A)$, the probability that some bad $U$ exists is at most twice the sum over all pairs $(a, b)$ with $1 \le b \le a$, $a + b \le r$, and $d(a - b) < (a + b)/10$ of $\binom{r}{a}\binom{r}{b} p(a, b)$, where $p(a, b) := \Pr[|\partial U| < (a + b)/10]$ for a fixed $(A, B)$ of sizes $(a, b)$. Set $s := \lfloor (a + b)/10 \rfloor$.

- *Case 1 ($s = 0$, i.e., $a + b \le 9$):* Then $12(a - b) < 1$ forces $a = b \in \{1, 2, 3, 4\}$, and $|\partial U| = 0$ requires $\pi_c(A) = B$ for all $c \in [d]$, so $p(a, a) = \binom{r}{a}^{-d}$. Since $\binom{r}{a} \ge r$ for $1 \le a \le 4$ and $r \ge 10$, the total contribution of Case 1 (including the factor of $2$) is at most
  $$2 \sum_{a=1}^{4} \binom{r}{a}^{2 - d} \le \frac{8}{r^{10}} \le \frac{8}{10^{10}} < \frac{1}{2}.$$
- *Case 2 ($s \ge 1$, i.e., $10 \le a + b \le r$):* For each $c \in [d]$, write $j_c := |\pi_c(A) \setminus B|$. If $|\partial U| < (a + b)/10$, then $\sum_{c=1}^d j_c \le |\partial U| \le s$. For a single uniform bijection $\pi_c$, the image $\pi_c(A)$ is a uniform $a$-subset of $[r]$, so
  $$\Pr[j_c = j] = \frac{\binom{b}{a - j}\binom{r - b}{j}}{\binom{r}{a}}.$$
  Note the inequalities:
  - $s \le (a + b)/10 \le a/5 \le a/2$ (since $b \le a$), and $a + b < 10(s + 1) \le 20s$, hence $a/s < 20$;
  - $12(a - b) < (a + b)/10 \le r/10$, so $a - b < (a + b)/120 < 20s/120 = s/6 < s$ and $2a < \frac{121}{120}(a + b) \le \frac{121}{120} r$, hence $a/r \le 121/240 < 101/200$;
  - for $0 \le j \le s$ with $a - j \le b$, since $b \le a$ and $0 \le b - a + j \le j \le a/2$, we have $\binom{b}{a - j} = \binom{b}{b - a + j} \le \binom{a}{b - a + j} \le \binom{a}{j}$;
  - for any $(j_1, \dots, j_d) \in \NNZ^d$ with $t := \sum_{c=1}^d j_c \le s$, Vandermonde's identity and monotonicity up to half-size give $\prod_{c=1}^d \binom{a}{j_c} \le \binom{da}{t} \le \binom{da}{s}$ (as $s \le a/5 \le da/2$) and $\prod_{c=1}^d \binom{r - b}{j_c} \le \binom{dr}{t} \le \binom{dr}{s}$ (as $s \le r/10 \le dr/2$);
  - the number of tuples $(j_1, \dots, j_d) \in \NNZ^d$ with $\sum_{c=1}^d j_c \le s$ is $\binom{s + d}{d} \le 2^{s + d}$.

  Therefore, using $\binom{n}{k} \le (3n/k)^k$ (as $k! \ge (k/e)^k \ge (k/3)^k$ for $k \ge 1$) and $a/s < 20$,
  $$p(a, b) \le \frac{\binom{s + d}{d} \binom{da}{s} \binom{dr}{s}}{\binom{r}{a}^d} \le \frac{2^{d+s} (60d)^s (60d \cdot r/a)^s}{\binom{r}{a}^d}.$$
  Next, since $a - b \le s$ and $a/(r - a) \le 101/99 < 2$, we have
  $$\frac{\binom{r}{b}}{\binom{r}{a}} = \prod_{i=b}^{a-1} \frac{i + 1}{r - i} \le \left(\frac{a}{r - a}\right)^{a - b} \le 2^s.$$
  Finally, using $\binom{r}{a} \ge (r/a)^a$ and $a \ge 5s$, we obtain $\binom{r}{a}^{d - 2} \ge (r/a)^{5(d-2)s}$. Combining gives
  $$2 \binom{r}{a}\binom{r}{b} p(a, b) \le 2^{d+1} \cdot \left(\frac{4(60d)^2}{(r/a)^{5d - 11}}\right)^s \le 2^{d+1} \cdot \left(4(60d)^2 \left(\frac{101}{200}\right)^{5d - 11}\right)^s.$$
  For fixed $s \ge 1$, the sum $a + b$ takes at most $10$ values in $[10s, 10s + 9]$, and $0 \le a - b < s$ takes at most $s \le 2^s$ values, so there are at most $10 \cdot 2^s \le 20 \cdot 2^s$ pairs $(a, b)$ yielding that $s$. Putting $q := 2 \cdot 4(60d)^2 \cdot (101/200)^{5d - 11}$ with $d = 12$ (so $5d - 11 = 49$ and $4(60d)^2 = 2{,}073{,}600$), exact integer arithmetic gives $q < 1/2$ and
  $$20 \cdot 2^{d + 1} \cdot \sum_{s=1}^{\infty} q^s \le 20 \cdot 2^{13} \cdot 2q = 327{,}680\, q < \frac{1}{254} < \frac{1}{2}.$$

Thus the total probability that any bad $U$ exists is strictly less than $\frac{1}{2} + \frac{1}{2} = 1$, so the desired multigraph $G_r$ exists. It is connected because any proper connected component (or its complement) would satisfy $1 \le |U| \le r$ and $|\partial U| = 0 < |U|/10$. $\square$

**Theorem 2.** Fix $d = 12$ and any $r \ge 10$, and let $G_r = (L \sqcup R, E)$ be a multigraph given by Lemma 3. Let $X_E := \{x_e : e \in E\}$ ($|X_E| = dr$) and let $z$ be a fresh variable. Define the $2$-clause XOR-clause-set $F_r := \{C_1, C_2\}$ with per-clause orderings:
- $C_1 := X_E$, ordered by listing the $d$ edges incident to $u_1$, then $u_2$, $\dots$, then $u_r$;
- $C_2 := \{z\} \cup X_E$, ordered by listing $z$ first, then the $d$ edges incident to $w_1$, then $w_2$, $\dots$, then $w_r$.

Then $c(F_r) = 2$, $\twidthin(F_r) = 2$, $\wid(X_1(F_r)) > r / 240$, and for every $r \ge 1440$, $\whardness(X_1(F_r)) > r / 480$.

*Proof.* First, $C_1 \neq C_2$ (as $z \in C_2 \setminus C_1$), so $c(F_r) = 2$. The incidence graph of $F_r$ is $K_{2, dr}$ with one pendant vertex $z$ adjacent to $C_2$; bags $\{C_1, C_2, x_e\}$ ($e \in E$) and $\{C_2, z\}$ form a tree decomposition of width $2$ (and $K_{2, 2} \cong C_4$ implies $\twidthin(F_r) \ge 2$).

Let $y_{1, 2}, \dots, y_{1, dr-1}$ and $y_{2, 2}, \dots, y_{2, dr}$ be the disjoint fresh auxiliary variables created by `def:1softxor` for $C_1$ and $C_2$, respectively. Consider the partial assignment $\vp$ setting
$$\vp(z) := 1, \qquad \vp(y_{1, dj}) := 0 \;\; (1 \le j \le r - 1), \qquad \vp(y_{2, dj + 1}) := 0 \;\; (1 \le j \le r - 1).$$
(Since $d = 12$ and $r \ge 10$, every index satisfies $2 \le dj \le dr - 1$ and $2 \le dj + 1 \le dr$.) Define the charges $c_{w_1} := 1$ and $c_v := 0$ for all $v \in V \setminus \{w_1\}$, where $V := L \sqcup R$ ($|V| = 2r$).

Under $\vp$, the CNF $H := \vp * X_1(F_r)$ partitions into pairwise clause-disjoint blocks $H = \bigsqcup_{v \in V} \mathcal{A}_v$, where for each vertex $v \in V$ with ordered incident edges $e_{v, 1}, \dots, e_{v, d}$, letting $Y_v$ be the set of remaining unfixed auxiliary variables lying between $e_{v, 1}$ and $e_{v, d}$ (so $|Y_{u_1}| = d - 2$ and $|Y_v| = d - 1$ for all $v \neq u_1$, and the sets $Y_v$ are pairwise disjoint and disjoint from $X_E$), the block $\mathcal{A}_v$ is the $X_0$-encoding of a prefix-XOR chain:
- for $v = u_1$: $x_{e_{v, 1}} \oplus x_{e_{v, 2}} = y_{v, 2}$, $y_{v, i-1} \oplus x_{e_{v, i}} = y_{v, i}$ ($3 \le i \le d - 1$), $y_{v, d-1} \oplus x_{e_{v, d}} = 0$;
- for $v \neq u_1$: $c_v \oplus x_{e_{v, 1}} = y_{v, 1}$, $y_{v, i-1} \oplus x_{e_{v, i}} = y_{v, i}$ ($2 \le i \le d - 1$), $y_{v, d-1} \oplus x_{e_{v, d}} = 0$
(where $y_{v, i}$ locally renames the corresponding unfixed variables of $Y_v$; for $v = w_1$, $z = 1$ gives $c_{w_1} = 1$, and for all other $v \neq u_1$, the preceding fixed boundary variable $0$ gives $c_v = 0$). Notice two immediate facts for each $v \in V$:
1. Given any edge assignment on $\{x_{e_{v, 1}}, \dots, x_{e_{v, d}}\}$, the defining equations for $y_{v, \cdot}$ uniquely determine an assignment to $Y_v$ satisfying all equations of $\mathcal{A}_v$ except the last, which holds if and only if $\bigoplus_{i=1}^d x_{e_{v, i}} = c_v$.
2. Every clause of $H$ has length $\le 3$ and belongs to $\mathcal{A}_v$ for a unique $v \in V$.

For each $U \subseteq V$, set $\mathcal{A}_U := \bigcup_{v \in U} \mathcal{A}_v$, and for any clause $D$ over $\var(H)$ define the Ben-Sasson–Wigderson measure
$$\mu(D) := \min\{|U| : U \subseteq V,\; \mathcal{A}_U \models D\}$$
(with $\mu(D) = +\infty$ if $H \not\models D$). Observe:
- *Unsatisfiability and $\mu(\bot) = 2r$:* Summing $\bigoplus_{e \ni v} x_e = c_v$ over all $v \in V$ gives $0 \equiv 2 \sum_{e \in E} x_e = \sum_{v \in V} c_v = 1 \pmod 2$, so $H = \mathcal{A}_V$ is unsatisfiable. Conversely, for any proper $U \subsetneq V$, pick $w \in V \setminus U$ and a spanning tree $T$ of the connected multigraph $G_r$ rooted at $w$; setting non-tree edge variables to $0$ and assigning tree edges bottom-up toward $w$ satisfies $\bigoplus_{e \ni v} x_e = c_v$ for every $v \in V \setminus \{w\}$, and extending to $Y_v$ via (1) satisfies $\mathcal{A}_U$. Hence $\mu(\bot) = |V| = 2r$.
- *Axioms:* Every $D \in H$ lies in $\mathcal{A}_v$ for some $v \in V$, so $\mu(D) \le 1$.
- *Subadditivity:* If $\mathcal{A}_{U_1} \models D_1$ and $\mathcal{A}_{U_2} \models D_2$, then $\mathcal{A}_{U_1 \cup U_2} \models D_1 \land D_2 \models D_1 \res D_2$, so $\mu(D_1 \res D_2) \le \mu(D_1) + \mu(D_2)$.

Let $\pi$ be any resolution refutation of $H$. Since $\mu(\text{axiom}) \le 1 < r/2$ (as $r \ge 10$) and $\mu(\bot) = 2r > r/2$, pick a clause $D$ in $\pi$ with $\mu(D) > r/2$ whose two resolution parents $D_1, D_2$ satisfy $\mu(D_1), \mu(D_2) \le r/2$. By subadditivity, $r/2 < \mu(D) \le r$. Choose $U \subseteq V$ of size $|U| = \mu(D)$ with $\mathcal{A}_U \models D$. By Lemma 3, $|\partial U| \ge |U|/10 > r/20$.

We claim $|D| \ge |\partial U| / d$. Suppose for contradiction that $|D| < |\partial U| / d$. Put $B_V := \{v \in U : Y_v \cap \var(D) \neq \emptyset\}$ and $B_E := \{e \in \partial U : x_e \in \var(D)\}$. Since the sets $Y_v$ ($v \in U$) and $\{x_e\}$ ($e \in \partial U$) are pairwise disjoint, $|B_V| + |B_E| \le |\var(D)| \le |D|$. Each $v \in B_V$ is incident to at most $d$ edges of $\partial U$, and each $e \in B_E$ is $1 \le d$ edge of $\partial U$. Thus the number of edges $e = \{u, w\} \in \partial U$ ($u \in U$, $w \in V \setminus U$) with $u \in B_V$ or $e \in B_E$ is at most $d|B_V| + |B_E| \le d|D| < |\partial U|$. Hence there exists an edge $e^* = \{u^*, w^*\} \in \partial U$ with $u^* \in U \setminus B_V$, $w^* \in V \setminus U$, and $x_{e^*} \notin \var(D)$.

By minimality of $U$, there exists a total assignment $\tau : \var(H) \to \{0, 1\}$ satisfying $\mathcal{A}_{U \setminus \{u^*\}}$ and falsifying $D$. Define $\tau' : \var(H) \to \{0, 1\}$ from $\tau$ as follows:
- if $\bigoplus_{e \ni u^*} \tau(x_e) \neq c_{u^*}$, flip $\tau'(x_{e^*}) := 1 - \tau(x_{e^*})$ (leaving all other edge variables unchanged); otherwise keep all edge variables as in $\tau$;
- recompute the values of $Y_{u^*}$ uniquely from $\{\tau'(x_e) : e \ni u^*\}$ via (1) (leaving $Y_v$ unchanged for all $v \neq u^*$).

Then: (i) $\tau'$ satisfies $\mathcal{A}_{u^*}$ by (1); (ii) $\tau'$ satisfies $\mathcal{A}_{U \setminus \{u^*\}}$ because $e^*$ has its other endpoint $w^* \notin U$ and $Y_{u^*}$ is disjoint from $\var(\mathcal{A}_{U \setminus \{u^*\}})$, so $\tau'$ agrees with $\tau$ on $\var(\mathcal{A}_{U \setminus \{u^*\}})$; and (iii) $\tau'$ falsifies $D$ because $\tau'$ differs from $\tau$ only on $\{x_{e^*}\} \cup Y_{u^*}$, which is disjoint from $\var(D)$ (since $x_{e^*} \notin \var(D)$ and $u^* \notin B_V$). This contradicts $\mathcal{A}_U \models D$.

Therefore $\wid(X_1(F_r)) \ge \wid(H) \ge |D| \ge |\partial U|/d > r/(20 \cdot 12) = r/240$. Finally, since $H$ is a $3$-CNF, `1406.7398v2` `L2137` gives $\wid(H) \le \whardness(H) + \max(\whardness(H), 3)$. For $r \ge 1440$ we have $\wid(H) > r/240 \ge 6$, which rules out $\whardness(H) \le 3$ (else $\wid(H) \le 6$); hence $\whardness(H) \ge 4$ and $\wid(H) \le 2\whardness(H)$, giving $\whardness(X_1(F_r)) \ge \whardness(H) > r/480$. $\square$

---

## Remark

- Theorem 1 establishes the linear upper bound $\whardness(X_1^{\le}(F)) \le \wid(X_1^{\le}(F)) \le c(F) + 2$ for every global linear order $\le$, settling `con:whardc` affirmatively. It does **not** settle the stronger incidence-treewidth conjecture `conj:whdtwX1` ($\whardness(X_1^{\le}(F)) \le \twidthin(F) + 1$) or `conj:whdtw` ($\whardness(F) \le \twidthin(F)$).
- Theorem 2 shows that the assumption of a single global linear order $\le$ is essential (not merely technical), even for $c(F) = 2$ and $\twidthin(F) = 2$.
- Internal auditing and exact computation do not constitute external peer review.
