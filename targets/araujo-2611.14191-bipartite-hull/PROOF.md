# Settlement: `NP`-Completeness of the Monophonic Hull Number in Bipartite Oriented Graphs (`arXiv:2611.14191v1`, §7)

**Theorem.** *Given a directed graph $D$ and an integer $k$, deciding whether $\ohnm(D) \le k$ (and equivalently whether $\ohnsm(D) \le k$) is `NP`-complete, even when $D$ is restricted to connected bipartite directed acyclic graphs (and hence `NP`-complete on connected bipartite oriented graphs and general bipartite oriented graphs for both the monophonic and strong monophonic convexities).*

This settles the open problem stated in Section 7 (*Further research*, `mono-dir-conv-v4.tex` line 1021) of Araújo, Maia, Marcilon, Nisse, and Sampaio (`arXiv:2611.14191v1`): *"the complexity of the hull number in bipartite oriented graphs (and in bipartite tournaments) is open."* (The restriction to bipartite tournaments remains open.)

---

## 1. Preliminaries and Membership in `NP`

Following Section 1 (`mono-dir-conv-v4.tex` lines 265–276) and Section 3 (line 325) of `arXiv:2611.14191v1`:
- A simple directed path $P = (v_1, \dots, v_\ell)$ in a digraph $D = (V, A)$ is **minimal** if there is no forward chord $(v_i, v_j) \in A$ with $i < j - 1$, and **induced** if there is neither a forward chord $(v_i, v_j) \in A$ nor a backward chord $(v_j, v_i) \in A$ for any $1 \le i < j - 1 < \ell$. In any DAG, a backward chord would create a directed cycle, so minimal and induced directed paths coincide (`L325`) and $\ohnm(D) = \ohnsm(D)$.
- A subset $K \subseteq V$ is **monophonically convex** if $\oifm(K) = K$ (equivalently, no minimal directed path of length $\ge 2$ has both endpoints in $K$ and an internal vertex in $V \setminus K$). The convex hull $\ohullm(S)$ is the minimum monophonically convex set containing $S$, and $\ohnm(D) := \min\{|S| : \ohullm(S) = V(D)\}$. Every source (in-degree $0$) and every sink (out-degree $0$) belongs to every hull set of $D$.
- **Membership in `NP`:** By Theorem 1 (`thm:hull-poly`, `L292`), $\ohullm(S)$ can be computed in $O(|V|^4)$ time for any $S \subseteq V$, so guessing $S$ with $|S| \le k$ and checking $\ohullm(S) = V$ places $\ohnm(D) \le k$ in `NP` (for $\ohnsm(D) \le k$ on general digraphs, `L315` already places it in `NP`, and on DAGs $\ohnsm(D) = \ohnm(D)$).

---

## 2. Polynomial-Time Reduction from `Restricted-3SAT`

We reduce from `Restricted-3SAT` (Dahlhaus et al. 1994, as used in Theorem 3 / `L333` of `arXiv:2611.14191v1`), where each clause has at most three literals, each variable occurs in at most three clauses, and every negative literal $\overline{x_i}$ occurs in **exactly one** clause.

### Preprocessing (Pure-Literal Elimination)
Given a `Restricted-3SAT` formula $\Phi_0$, first remove any duplicate literals inside a clause, remove any tautological clauses containing both $x_i$ and $\overline{x_i}$, and delete duplicate clauses (keeping at most one copy of each clause). Next, iteratively eliminate **both** kinds of pure literals until none remain:
- If variable $x_i$ has $0$ positive occurrences (pure negative, including the $0$-occurrence case), assign $x_i = F$, remove all clauses containing $\overline{x_i}$, and delete $x_i$;
- If variable $x_i$ has $0$ negative occurrences (pure positive, which can arise when eliminating another variable removes the sole clause containing $\overline{x_i}$), assign $x_i = T$, remove all clauses containing $x_i$, and delete $x_i$.

This linear-time preprocessing preserves satisfiability and never increases the occurrence count of any remaining literal, yielding an equisatisfiable `Restricted-3SAT` formula $\Phi$:
- If $\Phi$ has an empty clause, output the $3$-vertex connected bipartite DAG $K_{1,2}$ with arcs $(r_0, r_1), (r_0, r_2)$ and $k = 1$ (since $r_0, r_1, r_2$ are all sources/sinks, $\ohnm(K_{1,2}) = 3 > 1$, a `no`-instance).
- If $\Phi$ has no clauses left, output the $1$-vertex connected bipartite DAG $K_1$ and $k = 1$ ($\ohnm(K_1) = 1 \le 1$, a `yes`-instance).
- Otherwise, $\Phi$ has $n \ge 1$ variables $x_1, \dots, x_n$ and $m \ge 1$ nonempty clauses $C_1, \dots, C_m$ such that every negative literal $(x_i, F)$ occurs in **exactly $1$** clause and every positive literal $(x_i, T)$ occurs in **$1$ or $2$** clauses.

### Bipartite DAG Construction $D = (X \sqcup Y, A)$
We construct a directed graph $D$ with explicit vertex bipartition $V(D) = X \sqcup Y$ where all sources $S_{\mathrm{src}}$ lie in $X$, all sinks $S_{\mathrm{snk}}$ lie in $Y$, and all arcs join $X$ to $Y$ or $Y$ to $X$. Let $\mathrm{occ}(i, s) \subseteq \{1, \dots, m\}$ denote the ordered list of clause indices containing literal $(i, s) \in \{1, \dots, n\} \times \{T, F\}$ (so $|\mathrm{occ}(i, s)| \in \{1, 2\}$).

1. **Variable gadgets ($1 \le i \le n$):** For each side $s \in \{T, F\}$:
   - Add $2$ black sources $src1_{i,s}, src2_{i,s} \in X$ (placed in $S_{\mathrm{src}}$) and $3$ black sinks $snk0_{i,s}, snk1_{i,s}, snk2_{i,s} \in Y$ (placed in $S_{\mathrm{snk}}$).
   - Add $5$ white vertices in $Y$: $d_{i,s}, f1_{i,s}, g_{i,s}, b_{i,s}, x_{i,s}$, and $5$ white vertices in $X$: $f_{i,s}, e_{i,s}, b1_{i,s}, c_{i,s}, x1_{i,s}$.
   - Add the internal arcs:
     $$(src1_{i,s}, d_{i,s}),\; (d_{i,s}, f_{i,s}),\; (f_{i,s}, snk1_{i,s}),\; (f_{i,s}, f1_{i,s}),\; (f1_{i,s}, e_{i,s}),\; (e_{i,s}, snk2_{i,s}),$$
     $$(d_{i,s}, c_{i,s}),\; (c_{i,s}, snk1_{i,s}),\; (src2_{i,s}, b_{i,s}),\; (b_{i,s}, c_{i,s}),\; (e_{i,s}, b_{i,s}),$$
     $$(b_{i,s}, b1_{i,s}),\; (b1_{i,s}, x_{i,s}),\; (src2_{i,s}, x_{i,s}),\; (x_{i,s}, x1_{i,s}),\; (x1_{i,s}, snk0_{i,s}).$$
   - Add the cross-side bridges between $T$ and $F$: $(f_{i,T}, g_{i,T}), (g_{i,T}, e_{i,F})$ and $(f_{i,F}, g_{i,F}), (g_{i,F}, e_{i,T})$.
   - Add the local blocking chords from all $4$ sources $u \in \{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\} \subseteq X$ to $\{x_{i,T}, x_{i,F}, g_{i,T}, g_{i,F}, f1_{i,T}, f1_{i,F}\} \subseteq Y$, and from $e_{i,s} \in X$ to all $5$ sinks of variable $i$ other than $snk2_{i,s}$: $\{snk0_{i,T}, snk1_{i,T}, snk2_{i,T}, snk0_{i,F}, snk1_{i,F}, snk2_{i,F}\} \setminus \{snk2_{i,s}\}$.

2. **Clause gadgets ($1 \le j \le m$):**
   For each clause $C_j$, add a black source $z_j \in X$ (placed in $S_{\mathrm{src}}$) and two white vertices $cp_j \in Y$ and $c_j \in X$, with arcs $(z_j, cp_j)$ and $(cp_j, c_j)$.

3. **Literal–Clause couplings:** For each literal $(i, s) \in \{1, \dots, n\} \times \{T, F\}$:
   - **If $|\mathrm{occ}(i, s)| = 1$, say $\mathrm{occ}(i, s) = (j)$:** add the arc $(c_j, x_{i,s})$ ($X \to Y$).
   - **If $|\mathrm{occ}(i, s)| = 2$, say $\mathrm{occ}(i, s) = (j_p, j_q)$:** add $4$ white vertices $be1_{i,s}, al1_{i,s} \in Y$ and $gam0_{i,s}, al2_{i,s} \in X$, plus $1$ black sink $gam_{i,s} \in Y$ (placed in $S_{\mathrm{snk}}$), together with the arcs:
     $$(c_{j_p}, x_{i,s}),\; (c_{j_q}, x_{i,s}),\; (c_{j_p}, snk0_{i,s}),\; (c_{j_q}, snk0_{i,s}),$$
     $$(c_{j_q}, be1_{i,s}),\; (be1_{i,s}, gam0_{i,s}),\; (gam0_{i,s}, gam_{i,s}),\; (z_{j_p}, be1_{i,s}),$$
     $$(c_{j_p}, al1_{i,s}),\; (al1_{i,s}, al2_{i,s}),\; (al2_{i,s}, be1_{i,s}),\; (c_{j_p}, gam_{i,s}),\; (al2_{i,s}, x_{i,s}).$$

4. **Global source–sink bipartite closure:** Add the arc $(u, v)$ for every $u \in S_{\mathrm{src}} \subseteq X$ and every $v \in S_{\mathrm{snk}} \subseteq Y$.

Let $B := S_{\mathrm{src}} \cup S_{\mathrm{snk}}$ be the set of all black vertices, and set $k := |B| + n$ (explicitly, let $q_2$ be the number of literals occurring twice; then $|S_{\mathrm{src}}| = 4n + m$, $|S_{\mathrm{snk}}| = 6n + q_2$, $|B| = 10n + m + q_2$, and $|V(D)| = 30n + 3m + 5q_2$).

### Lemma 1 (Connected Bipartite DAG)
*$D$ is a weakly connected bipartite DAG with vertex bipartition $X \sqcup Y$, source set $S_{\mathrm{src}}$, and sink set $S_{\mathrm{snk}}$.*

*Proof.* Every arc in Steps 1–4 connects one vertex in $X$ to one vertex in $Y$, so the underlying undirected graph is bipartite (hence $D$ is an oriented graph with no $2$-cycles). Weak connectivity holds because $D[S_{\mathrm{src}} \cup S_{\mathrm{snk}}]$ is the complete bipartite graph $K_{|S_{\mathrm{src}}|, |S_{\mathrm{snk}}|}$ ($|S_{\mathrm{src}}|, |S_{\mathrm{snk}}| \ge 1$) and every white vertex has an undirected path to $S_{\mathrm{src}} \cup S_{\mathrm{snk}}$. To see that $D$ is acyclic, orient the vertex layers topologically as follows:
- First $S_{\mathrm{src}}$; then $d_{i,s}$; then $f_{i,s}$; then $\{f1_{i,s}, g_{i,s}\}$; then $e_{i,s}$; then $b_{i,s}$; then $c_{i,s}$ and $b1_{i,s}$;
- Then $\{cp_j\}_{j=1}^m$; then $\{c_j\}_{j=1}^m$; then $al1_{i,s}$; then $al2_{i,s}$; then $be1_{i,s}$; then $gam0_{i,s}$;
- Then $x_{i,s}$; then $x1_{i,s}$; and finally $S_{\mathrm{snk}}$.
Inspecting every arc added in Steps 1–4 confirms each arc is strictly forward in this topological order, so $D$ is a DAG. Clearly every vertex in $S_{\mathrm{src}}$ has in-degree $0$ and out-degree $\ge |S_{\mathrm{snk}}| \ge 1$, every vertex in $S_{\mathrm{snk}}$ has out-degree $0$ and in-degree $\ge |S_{\mathrm{src}}| \ge 1$, and every white vertex has both in-degree $\ge 1$ and out-degree $\ge 1$. $\square$

---

## 3. Correctness of the Reduction

### Lemma 2 ($\Phi$ satisfiable $\implies \ohnm(D) \le |B| + n$)
*If $\Phi$ is satisfied by a truth assignment $\alpha : \{1, \dots, n\} \to \{T, F\}$, then $S := B \cup \{d_{i, \alpha(i)} : 1 \le i \le n\}$ is a monophonic hull set of $D$ of size $|B| + n$.*

*Proof.* Let $X_0 := S$. For each variable $i \in \{1, \dots, n\}$, let $s := \alpha(i)$ be the true side and $\bar{s}$ the false side:
1. From $d_{i,s} \in X_0$, $(d_{i,s}, f_{i,s}, snk1_{i,s})$ and $(d_{i,s}, c_{i,s}, snk1_{i,s})$ are minimal (since $d_{i,s}, snk1_{i,s} \in Y$ have no arc between them), infecting $f_{i,s}, c_{i,s}$.
2. Next, $(f_{i,s}, f1_{i,s}, e_{i,s}, snk2_{i,s})$ is minimal (none of $(f_{i,s}, e_{i,s})$, $(f1_{i,s}, snk2_{i,s})$, or $(f_{i,s}, snk2_{i,s})$ belongs to $A(D)$), infecting $f1_{i,s}$ and $e_{i,s}$; likewise $(f_{i,s}, g_{i,s}, e_{i,\bar{s}}, snk2_{i,\bar{s}})$ has no chords, infecting $g_{i,s}$ and $e_{i,\bar{s}}$.
3. Since $e_{i,s}, c_{i,s} \in X$ have no arc between them, $(e_{i,s}, b_{i,s}, c_{i,s})$ infects $b_{i,s}$. Then $(b_{i,s}, b1_{i,s}, x_{i,s}, x1_{i,s}, snk0_{i,s})$ has no chords (in particular $b_{i,s}, snk0_{i,s} \in Y$ have no arc between them, and $b_{i,s} \not\to x_{i,s}$, $b1_{i,s} \not\to x1_{i,s}$), infecting $b1_{i,s}, x_{i,s}, x1_{i,s}$.
4. Next, every clause $C_j$ contains at least one true literal $(i, \alpha(i))$, whose terminal $x_{i,\alpha(i)}$ is now infected. Since $z_j \in S_{\mathrm{src}} \subseteq X$ and $x_{i,\alpha(i)} \in Y$ have no arc $(z_j, x_{i,\alpha(i)})$ between them, $(z_j, cp_j, c_j, x_{i,\alpha(i)})$ is minimal (chordless), infecting $cp_j$ and $c_j$ for every $j \in \{1, \dots, m\}$.
5. Now every false literal $(i, \bar{s})$ is triggered by the satisfied clauses:
   - If $\mathrm{occ}(i, \bar{s}) = (j)$, $(c_j, x_{i,\bar{s}}, x1_{i,\bar{s}}, snk0_{i,\bar{s}})$ has no chord $(c_j, snk0_{i,\bar{s}})$, infecting $x_{i,\bar{s}}, x1_{i,\bar{s}}$.
   - If $\mathrm{occ}(i, \bar{s}) = (j_p, j_q)$, then $(c_{j_q}, be1_{i,\bar{s}}, gam0_{i,\bar{s}}, gam_{i,\bar{s}})$ has no chord $(c_{j_q}, gam_{i,\bar{s}})$, infecting $be1_{i,\bar{s}}$ and $gam0_{i,\bar{s}}$. Then $(c_{j_p}, al1_{i,\bar{s}}, al2_{i,\bar{s}}, be1_{i,\bar{s}})$ has no chord $(c_{j_p}, be1_{i,\bar{s}})$, infecting $al1_{i,\bar{s}}, al2_{i,\bar{s}}$. Finally $(al1_{i,\bar{s}}, al2_{i,\bar{s}}, x_{i,\bar{s}}, x1_{i,\bar{s}}, snk0_{i,\bar{s}})$ has no chord $(al1_{i,\bar{s}}, snk0_{i,\bar{s}})$ (both in $Y$), infecting $x_{i,\bar{s}}, x1_{i,\bar{s}}$.
6. Since $e_{i,\bar{s}}$ was already infected in step 2 and $x_{i,\bar{s}}$ is now infected, $(e_{i,\bar{s}}, b_{i,\bar{s}}, b1_{i,\bar{s}}, x_{i,\bar{s}})$ has no chords, infecting $b_{i,\bar{s}}, b1_{i,\bar{s}}$. Then $(b_{i,\bar{s}}, c_{i,\bar{s}}, snk1_{i,\bar{s}})$ infects $c_{i,\bar{s}}$; $(src1_{i,\bar{s}}, d_{i,\bar{s}}, c_{i,\bar{s}})$ infects $d_{i,\bar{s}}$; $(d_{i,\bar{s}}, f_{i,\bar{s}}, snk1_{i,\bar{s}})$ infects $f_{i,\bar{s}}$; $(f_{i,\bar{s}}, f1_{i,\bar{s}}, e_{i,\bar{s}}, snk2_{i,\bar{s}})$ infects $f1_{i,\bar{s}}$; and $(f_{i,\bar{s}}, g_{i,\bar{s}}, e_{i,s}, snk2_{i,s})$ infects $g_{i,\bar{s}}$.
7. Likewise, for every true literal $(i, s)$ occurring twice $\mathrm{occ}(i, s) = (j_p, j_q)$, since $c_{j_p}, c_{j_q}$ were infected in step 4, the same paths in step 5 infect $be1_{i,s}, gam0_{i,s}, al1_{i,s}, al2_{i,s}$.
Thus $\ohullm(S) = V(D)$ and $\ohnm(D) \le |B| + n$. $\square$

### Lemma 3 (Variable Core Isolation)
*For each $i \in \{1, \dots, n\}$, let $I_i := \{d_{i,s}, f_{i,s}, f1_{i,s}, e_{i,s}, b_{i,s}, b1_{i,s}, c_{i,s}, g_{i,s} : s \in \{T, F\}\}$. Then $V(D) \setminus I_i$ is monophonically convex.*

*Proof.* Let $K_i := V(D) \setminus I_i$. Every arc from $K_i$ into $I_i$ starts at one of the $4$ local sources $u \in \{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\} \subseteq S_{\mathrm{src}}$. Every arc from $I_i$ into $K_i$ ends in $Y_{\mathrm{out}} := \{x_{i,T}, x_{i,F}, snk0_{i,T}, snk1_{i,T}, snk2_{i,T}, snk0_{i,F}, snk1_{i,F}, snk2_{i,F}\}$. Yet every source $u$ in the local source set has a direct arc $(u, v) \in A(D)$ to every vertex $v \in Y_{\mathrm{out}}$ (by Step 1 for $x_{i,T}, x_{i,F}$ and Step 4 for $S_{\mathrm{snk}}$). Hence any directed path from $K_i$ entering $I_i$ and exiting $I_i$ at $v \in Y_{\mathrm{out}}$ has the forward chord $(u, v)$, so no minimal directed path with endpoints in $K_i$ can contain any vertex of $I_i$. $\square$

### Lemma 4 (Unsatisfied-Clause Convexity Barrier)
*Let $\tau : \{1, \dots, n\} \to \{T, F, M\}$ be any partial assignment such that $\mathcal{U} := \{j \in \{1, \dots, m\} : \forall (i, s) \in C_j,\, \tau(i) \neq s\}$ is nonempty. Define $U_\tau \subseteq V(D)$ by:*
- *$\{cp_j, c_j\} \subseteq U_\tau$ for every $j \in \mathcal{U}$;*
- *for every pair $(i, s) \in \{1, \dots, n\} \times \{T, F\}$ with $\tau(i) \neq s$ and $\mathrm{occ}(i, s) \cap \mathcal{U} \neq \varnothing$, put*
  $$F_{i,s} := \{d_{i,s}, f_{i,s}, b_{i,s}, b1_{i,s}, c_{i,s}, x_{i,s}, x1_{i,s}\} \subseteq U_\tau,$$
  *and if $\mathrm{occ}(i, s) = (j_p, j_q)$, put $\{al1_{i,s}, al2_{i,s}\} \subseteq U_\tau$, plus $\{be1_{i,s}, gam0_{i,s}\} \subseteq U_\tau$ whenever $j_q \in \mathcal{U}$.*

*Then $U_\tau \neq \varnothing$ and $K_\tau := V(D) \setminus U_\tau$ is monophonically convex.*

*Proof.* Since $\mathcal{U} \neq \varnothing$, $U_\tau \neq \varnothing$. Suppose for contradiction there exists a minimal directed path $P = (v_1, \dots, v_\ell)$ ($\ell \ge 3$) with $v_1, v_\ell \in K_\tau$ and $v_2, \dots, v_{\ell-1} \in U_\tau$. We check the three possibilities for $v_2 \in U_\tau$ (noting $v_1 \in K_\tau$):
1. **$v_2 \in \{cp_j, c_j\}$ for $j \in \mathcal{U}$:** Because all literals $(i, s) \in C_j$ satisfy $\tau(i) \neq s$ and $j \in \mathrm{occ}(i,s) \cap \mathcal{U}$, every terminal $x_{i,s}$ and $al2_{i,s}$ lies in $U_\tau$ and has no arc into $c_j$; the only in-neighbor of $c_j$ is $cp_j \in U_\tau$. Thus $v_2 = cp_j$, $v_1 = z_j \in S_{\mathrm{src}}$, and $v_3 = c_j$. Any continuation of $P$ inside $U_\tau$ can only enter $al1_{i,s}, al2_{i,s}$ (for $j = j_p \in \mathcal{U}$), $be1_{i,s}, gam0_{i,s}$ (for $j = j_q \in \mathcal{U}$), or $F_{i,s}$ (at $x_{i,s} \to x1_{i,s}$, as no arc from outside enters $\{d_{i,s}, f_{i,s}, b_{i,s}, b1_{i,s}, c_{i,s}\}$). Hence $P$ can only exit $U_\tau$ into $K_\tau$ at either $be1_{i,s}$ (when $j = j_p \in \mathcal{U}, j_q \notin \mathcal{U}$), which has chord $(z_{j_p}, be1_{i,s}) \in A(D)$ by Step 3, or at a sink $v_\ell \in S_{\mathrm{snk}}$, which has chord $(z_j, v_\ell) \in S_{\mathrm{src}} \times S_{\mathrm{snk}} \subseteq A(D)$ by Step 4. Both contradict minimality of $P$.
2. **$v_2 \in \{al1_{i,s}, al2_{i,s}, be1_{i,s}, gam0_{i,s}\} \cap U_\tau$ for a $2$-occurrence literal $(i, s)$ with $\tau(i) \neq s$:** The sole in-neighbors of $al2_{i,s}$ and $gam0_{i,s}$ are $al1_{i,s}, be1_{i,s} \in U_\tau$, respectively. When $be1_{i,s} \in U_\tau$ ($j_q \in \mathcal{U}$), its in-neighbors are $c_{j_q} \in U_\tau$, $al2_{i,s} \in U_\tau$, and the Step 3 arc from $z_{j_p} \in S_{\mathrm{src}}$; thus either $v_2 = be1_{i,s}$ with $v_1 = z_{j_p} \in S_{\mathrm{src}}$, or $v_2 = al1_{i,s}$ with $v_1 = c_{j_p} \in K_\tau$ ($j_p \notin \mathcal{U}, j_q \in \mathcal{U}$).
   - If $(v_1, v_2) = (z_{j_p}, be1_{i,s})$, any continuation of $P$ from $be1_{i,s} \in U_\tau$ must go through $gam0_{i,s} \in U_\tau$ and exit $U_\tau$ at $v_\ell = gam_{i,s} \in S_{\mathrm{snk}}$, which has the direct forward chord $(z_{j_p}, gam_{i,s}) \in S_{\mathrm{src}} \times S_{\mathrm{snk}} \subseteq A(D)$ by Step 4.
   - If $(v_1, v_2) = (c_{j_p}, al1_{i,s})$ ($j_p \notin \mathcal{U}, j_q \in \mathcal{U}$), then $\{al1_{i,s}, al2_{i,s}, be1_{i,s}, gam0_{i,s}\} \cup F_{i,s} \subseteq U_\tau$, so $P$ must pass $al1_{i,s} \to al2_{i,s}$ and exit $U_\tau$ at either $gam_{i,s} \in S_{\mathrm{snk}}$ or $snk0_{i,s} \in S_{\mathrm{snk}}$; both $(c_{j_p}, gam_{i,s})$ and $(c_{j_p}, snk0_{i,s})$ are chords in $A(D)$ by Step 3, contradicting minimality.
3. **$v_2 \in F_{i,s} \subseteq U_\tau$ for some $(i, s)$ with $\tau(i) \neq s$ and $\mathrm{occ}(i, s) \cap \mathcal{U} \neq \varnothing$:** Inspecting all in-arcs to $F_{i,s}$ from $K_\tau$, the vertices $f_{i,s}, c_{i,s}, b1_{i,s}, x1_{i,s}$ receive arcs only from within $F_{i,s}$; $d_{i,s}$ receives only $src1_{i,s}$; $b_{i,s}$ receives only $src2_{i,s}$ and $e_{i,s} \in K_\tau$; and $x_{i,s}$ receives from $K_\tau$ only the four local sources $\{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\}$ and possibly $c_j \in K_\tau$ (only when $|\mathrm{occ}(i,s)| = 2$ and $j \notin \mathcal{U}$, since for $|\mathrm{occ}(i,s)| = 1$ we have $c_j \in U_\tau$, and $al2_{i,s} \in U_\tau$).
   - If $v_1 \in \{src1_{i,T}, src2_{i,T}, src1_{i,F}, src2_{i,F}\} \subseteq S_{\mathrm{src}}$, every exit of $F_{i,s}$ to $K_\tau$ goes to $\{snk0_{i,s}, snk1_{i,s}, f1_{i,s}, g_{i,s}\}$, all of which have direct chords from $v_1$ by Steps 1 and 4.
   - If $v_1 = e_{i,s}$, then $v_2 = b_{i,s}$; the vertices of $F_{i,s}$ reachable from $b_{i,s}$ are $\{b_{i,s}, c_{i,s}, b1_{i,s}, x_{i,s}, x1_{i,s}\}$, whose only exits to $K_\tau$ are $snk0_{i,s}, snk1_{i,s}$, both having direct chords from $e_{i,s}$ by Step 1.
   - If $v_1 = c_j \in K_\tau$ ($j \in \mathrm{occ}(i, s) \setminus \mathcal{U}$), then $v_2 = x_{i,s}$, whose sole path in $F_{i,s}$ exits at $v_\ell = snk0_{i,s}$, which has the direct chord $(c_j, snk0_{i,s}) \in A(D)$ by Step 3.
In every case $P$ has a forward chord, proving $K_\tau$ is monophonically convex. $\square$

### Theorem 5 (`NP`-completeness in Connected Bipartite DAGs)
*$\Phi$ is satisfiable if and only if $\ohnm(D) \le |B| + n$ (equivalently $\ohnsm(D) \le |B| + n$). Consequently, deciding $\ohnm(D) \le k$ and $\ohnsm(D) \le k$ is `NP`-complete on connected bipartite DAGs (and hence on connected bipartite oriented graphs).*

*Proof.* Membership in `NP` holds by Theorem 1 (`thm:hull-poly`) and Lemma 1. The preprocessing and construction of $D$ run in polynomial time. By Lemma 2, if $\Phi$ is satisfiable then $\ohnm(D) \le |B| + n$.

Conversely, suppose $D$ admits a monophonic hull set $S$ with $|S| \le |B| + n$. Every source in $S_{\mathrm{src}}$ and every sink in $S_{\mathrm{snk}}$ must belong to $S$, so $B \subseteq S$. By Lemma 3, $V(D) \setminus I_i$ is convex for every $i \in \{1, \dots, n\}$, so $|S \cap I_i| \ge 1$ for each $i$ (since $I_1, \dots, I_n$ are pairwise disjoint and disjoint from $B$). Hence $|S| = |B| + n$ and $S = B \cup \{w_1, \dots, w_n\}$ with $w_i \in I_i$ for each $i \in \{1, \dots, n\}$.

Define $\tau : \{1, \dots, n\} \to \{T, F, M\}$ by
$$\tau(i) := \begin{cases} T & \text{if } w_i \in \{d_{i,T}, f_{i,T}, b_{i,T}, b1_{i,T}, c_{i,T}\}, \\ F & \text{if } w_i \in \{d_{i,F}, f_{i,F}, b_{i,F}, b1_{i,F}, c_{i,F}\}, \\ M & \text{if } w_i \in \{f1_{i,T}, e_{i,T}, g_{i,T}, f1_{i,F}, e_{i,F}, g_{i,F}\}. \end{cases}$$
If $\mathcal{U} = \{j : \forall (i, s) \in C_j,\, \tau(i) \neq s\}$ were nonempty, then Lemma 4 would give a nonempty set $U_\tau$ whose complement $K_\tau = V(D) \setminus U_\tau$ is convex. Because $U_\tau \cap I_i \subseteq \{d_{i,s}, f_{i,s}, b_{i,s}, b1_{i,s}, c_{i,s} : \tau(i) \neq s\}$, we have $w_i \notin U_\tau$ for every $i$, and $B \cap U_\tau = \varnothing$; thus $S \subseteq K_\tau$ and $\ohullm(S) \subseteq K_\tau \subsetneq V(D)$, contradicting $\ohullm(S) = V(D)$. Therefore $\mathcal{U} = \varnothing$, so every clause $C_j$ contains a literal $(i, s)$ with $\tau(i) = s \in \{T, F\}$. Extending $\tau$ to a total truth assignment $\alpha : \{1, \dots, n\} \to \{T, F\}$ by setting $\alpha(i) := T$ wherever $\tau(i) = M$ yields a satisfying assignment of $\Phi$. $\square$

---

## 4. Computational Verification

The accompanying exact-arithmetic script `verify.py` (zero floating-point operations and zero division operators) independently verifies:
1. Lemma 1 (weak connectivity, bipartition $X \sqcup Y$, zero symmetric $2$-cycles, exact DAG check, and exact source/sink identification) on $8$ diverse `Restricted-3SAT` `yes`- and `no`-instances (including cascading pure-literal preprocessing, $1$- and $2$-occurrence literals, and $1$-to-$4$-variable formulas).
2. Lemma 2 (`H(S) == V(D)` for every satisfying assignment), Lemma 3 (`V(D) \ I_i` convex for every variable $i$), and Lemma 4 (`K_\tau = V(D) \ U_\tau` strictly convex across all $3^n$ partial $(T, F, M)$ assignments with $\mathcal{U} \neq \varnothing$).
3. Exhaustive brute-force verification over all $\binom{32}{2} = 496$ candidate pairs $S = B \cup \{w_0, w_1\}$ with $w_0, w_1 \in I_0 \cup I_1$ confirming $\ohnm(D) = \ohnsm(D) \le |B| + 2$ fails on `UNSAT_2var` and holds on `SAT_2var` exclusively on the $25$ satisfying-assignment pairs $\{d,f,b,b1,c\}_{0,T} \times \{d,f,b,b1,c\}_{1,T}$.
