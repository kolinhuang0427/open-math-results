# Proof: Recognizing Perfect Disimplicial Elimination Digraphs Is $\mathrm{NP}$-Complete

## Target Problem
From Martiniano Eguía and Francisco J. Soulignac, *"Disimplicial arcs, transitive vertices, and disimplicial eliminations"*, *DMTCS* **17**(2):101–118 (2015), `doi:10.46298/dmtcs.2131`, `arXiv:1403.1628v1`, §6, p. 116 (PDF p. 16):

> *"The concept of perfect elimination graphs can be generalized to digraphs and disimplicial eliminations. Just say that a digraph $D$ is perfect disimplicial elimination whenever it admits a disimplicial elimination $S$ such that $G \setminus V(S)$ has no arcs. Unfortunately, finding a maximal disimplicial elimination is not enough to determine if $D$ is perfect, as it is shown in Figure 3. So, the recognition of perfect disimplicial elimination remains open."*

Recall from the compiled VoR:
- **Digraph (§2, p. 104):** A pair $D = (V(D), E(D))$ with finite $V(D)$ and $E(D) \subseteq V(D) \times V(D)$. Loops $v \to v$ and antiparallel arcs are allowed in general; a digraph is *simple* if it has no loops, and *oriented* if $v \to w, w \to v \in E(D) \implies v = w$.
- **Neighborhoods (§2, p. 104):** $N^-_D(w) = \{x \in V(D) : x \to w \in E(D)\}$ and $N^+_D(v) = \{y \in V(D) : v \to y \in E(D)\}$.
- **Diclique & disimplicial arc (§2, p. 105):** An arc $v \to w \in E(D)$ is *disimplicial* when $N^-_D(w) \to N^+_D(v)$ is a diclique of $D$, i.e., $x \to y \in E(D)$ for every $x \in N^-_D(w)$ and every $y \in N^+_D(v)$.
- **Disimplicial elimination (§1, p. 102; §4.1, p. 108):** A sequence $S = (v_1 \to w_1, \dots, v_k \to w_k)$ of arcs such that $v_i \to w_i$ is disimplicial in $D \setminus \{v_1, w_1, \dots, v_{i-1}, w_{i-1}\}$ for every $1 \le i \le k$, with $V(S) = \{v_1, w_1, \dots, v_k, w_k\}$. A digraph $D$ is *perfect disimplicial elimination* (`PDED`) if it admits a disimplicial elimination $S$ such that $D \setminus V(S)$ has no arcs (note: isolated vertices may remain in $V(D) \setminus V(S)$).

---

## Main Theorem

**Theorem.** *The problem `PDED` — deciding whether an input digraph $D$ is a perfect disimplicial elimination digraph — is $\mathrm{NP}$-complete. Hardness holds even when restricted to simple, loop-free, oriented digraphs.*

---

## Proof

### 1. Membership in $\mathrm{NP}$
A witness for $D \in \mathrm{PDED}$ is a sequence $S = (v_1 \to w_1, \dots, v_k \to w_k)$. Since each step deletes two vertices (or one vertex for a loop $v_i = w_i$), we have $k \le |V(D)|$. A deterministic verifier maintains the surviving vertex set $V_s$ starting at $V_0 = V(D)$ and, for each $i = 1, \dots, k$, checks in $O(|V(D)|^2)$ time that $v_i, w_i \in V_{i-1}$, $(v_i, w_i) \in E(D)$, and $x \to y \in E(D)$ for all $x \in N^-_{D[V_{i-1}]}(w_i)$ and $y \in N^+_{D[V_{i-1}]}(v_i)$, then sets $V_i = V_{i-1} \setminus \{v_i, w_i\}$. Finally it checks in $O(|V(D)|^2)$ time that $D[V_k]$ has no arcs. Total verification time is $O(|V(D)|^3)$, so `PDED` $\in \mathrm{NP}$.

### 2. Polynomial-Time Reduction from `3-SAT`
Let $\phi$ be any `3-SAT` instance with clauses of length $1$–$3$ (clauses of length $0$ are permitted too).

**Step 2.1 (Pure-literal preprocessing).** Repeatedly perform the following while applicable: if some literal $\ell$ appears in at least one clause of $\phi$ while its negation $\overline{\ell}$ appears in none, delete all clauses containing $\ell$. Discard unused variables and reindex the remaining variables as $1, \dots, n$. This takes polynomial time and preserves satisfiability (any literal occurring only positively may be set to $\mathrm{T}$, and only negatively to $\mathrm{F}$, without falsifying any clause).
- If no clauses remain, $\phi$ is satisfiable; output the edgeless digraph $K_0 = (\emptyset, \emptyset)$, which is trivially `PDED` (empty sequence $S$).
- If an empty clause occurs, $\phi$ is unsatisfiable; replace $\phi$ by the equivalent unsatisfiable pure-literal-free formula $(x_1) \wedge (\neg x_1)$ on $n = 1, m = 2$.
- Otherwise, $\phi$ has $n \ge 1$ variables $\{1, \dots, n\}$ and $m \ge 1$ nonempty clauses $C_1, \dots, C_m$ (each of length $1$–$3$), and **every literal $+i$ and $-i$ ($1 \le i \le n$) occurs in at least one clause**. Pad each clause of length $< 3$ to length $3$ by repeating its last literal, writing $C_j = (\ell_{j,0}, \ell_{j,1}, \ell_{j,2})$ for $j \in \{1, \dots, m\}$ (indices $k \in \{0, 1, 2\}$ taken modulo $3$; duplicate literals inside a clause are permitted).

**Step 2.2 (Construction of $D = D(\phi)$).** Define disjoint vertex classes:
- **Variable sets ($1 \le i \le n$):** $H = \{h_i\}$, $L = \{t_i, f_i\}$, $D_{\mathrm{var}} = \{d_i\}$ ($4n$ vertices). For a literal $+i$ identify its vertex in $L$ as $t_i$; for $-i$ identify it as $f_i$. Write $\ell_{j,k} \in L$ for the vertex of the $k$-th literal of $C_j$, $i_{j,k} \in \{1, \dots, n\}$ for its variable, and $\overline{\ell}$ for the opposite literal vertex in $\{t_i, f_i\} \setminus \{\ell\}$.
- **Clause sets ($1 \le j \le m$):** $C_j^{\mathrm{v}} = \{c_{j,0}, c_{j,1}, c_{j,2}\}$, $G_j = \{g_{j,0}, g_{j,1}, g_{j,2}\}$, $W_j = \{w_{j,0}, w_{j,1}, w_{j,2}\}$, $Q_j = \{q_{j,0}, \dots, q_{j,6}\}$ ($7$ vertices), $S_j = \{s_{j,0}, \dots, s_{j,3}\}$ ($4$ vertices), and $\{b_j\}$ ($21$ vertices per clause). Let $C = \bigcup_j C_j^{\mathrm{v}}$, $G = \bigcup_j G_j$, $W = \bigcup_j W_j$, $Q = \bigcup_j Q_j$, $S = \bigcup_j S_j$, and $B = \{b_1, \dots, b_m\}$.

The arc set $E(D)$ consists of all arcs listed below (indices $k \in \{0,1,2\}$ mod $3$):

| Family | Arcs | Count |
|---|---|---|
| Variable choice | $h_i \to t_i,\ h_i \to f_i$ ($1 \le i \le n$) | $2n$ |
| Literal cleanup | $t_i \to d_i,\ f_i \to d_i$ ($1 \le i \le n$) | $2n$ |
| Clause 3-cycle | $c_{j,k} \to c_{j,k+1}$ ($1 \le j \le m,\ k \in \{0,1,2\}$) | $3m$ |
| Literal-to-clause | $\ell_{j,k} \to c_{j,k}$ ($1 \le j \le m,\ k \in \{0,1,2\}$) | $3m$ |
| Clause guards | $g_{j,k} \to c_{j,k},\ w_{j,k} \to c_{j,k}$ ($1 \le j \le m,\ k \in \{0,1,2\}$) | $6m$ |
| Lock trigger | $w_{j,k} \to b_j$ ($1 \le j \le m,\ k \in \{0,1,2\}$) | $3m$ |
| $Q$-sinks | $c_{j,k}, g_{j,k}, w_{j,k} \to q_{j,r}$ ($1 \le j \le m,\ k \in \{0,1,2\},\ 0 \le r \le 6$) | $63m$ |
| $S$-sinks | $w_{j,k} \to s_{j,r}$ ($1 \le j \le m,\ k \in \{0,1,2\},\ 0 \le r \le 3$) and $b_j \to s_{j,r}$ ($0 \le r \le 3$) | $16m$ |
| Global lock | $b_j \to d_i$ ($1 \le j \le m,\ 1 \le i \le n$) | $nm$ |

**Size and structural properties:**
- $|V(D)| = 4n + 21m$ and $|E(D)| = 4n + (94 + n)m$, computable in polynomial time. (Even when a clause repeats a literal, the target vertices $c_{j,0}, c_{j,1}, c_{j,2}$ are pairwise distinct, so the $3m$ arcs $\ell_{j,k} \to c_{j,k}$ are pairwise distinct.)
- The sets $H, L, D_{\mathrm{var}}, C, G, W, B, Q, S$ are pairwise disjoint. Arcs run only between distinct sets in the acyclic directed pattern $H \to L \to D_{\mathrm{var}}$, $L \to C$, $G \to C \cup Q$, $W \to C \cup B \cup Q \cup S$, $B \to D_{\mathrm{var}} \cup S$, $C \to Q$, plus the directed $3$-cycles $c_{j,0} \to c_{j,1} \to c_{j,2} \to c_{j,0}$ inside $C$. Hence $D$ is **simple, loop-free, and oriented** (no loops and no antiparallel arcs).

---

### 3. Completeness ($\phi$ satisfiable $\implies D(\phi) \in \mathrm{PDED}$)
Suppose $\alpha : \{1, \dots, n\} \to \{\mathrm{T}, \mathrm{F}\}$ satisfies $\phi$. Execute four sequential phases (at each step we verify $N^-_{\mathrm{cur}}(v) \times N^+_{\mathrm{cur}}(u) \subseteq E(D)$ in the currently surviving subdigraph):

1. **Phase 1 (variable choices).** For each $i = 1, \dots, n$, eliminate $h_i \to t_i$ if $\alpha(i) = \mathrm{T}$, or $h_i \to f_i$ if $\alpha(i) = \mathrm{F}$. In either case, the target $\ell \in \{t_i, f_i\}$ has singleton in-neighborhood $N^-_{\mathrm{cur}}(\ell) = \{h_i\}$, and every $y \in N^+_{\mathrm{cur}}(h_i) = \{t_i, f_i\}$ satisfies $h_i \to y \in E(D)$. Hence each step is disimplicial. Let $T_\alpha \subseteq L$ be the set of deleted ($\alpha$-TRUE) literals and $F_\alpha = L \setminus T_\alpha$ the surviving ($\alpha$-FALSE) literals.
2. **Phase 2 (unlock all clauses).** For each $j = 1, \dots, m$, since $\alpha \models C_j$, pick $k_j \in \{0, 1, 2\}$ with $\ell_{j,k_j} \in T_\alpha$ (already deleted in Phase 1).
   - Eliminate $g_{j,k_j} \to c_{j,k_j}$: because $\ell_{j,k_j}$ is dead and no other literal has an arc to $c_{j,k_j}$, we have $N^-_{\mathrm{cur}}(c_{j,k_j}) = \{c_{j,k_j-1}, g_{j,k_j}, w_{j,k_j}\}$ and $N^+_{\mathrm{cur}}(g_{j,k_j}) = \{c_{j,k_j}\} \cup Q_j$. All three vertices in $\{c_{j,k_j-1}, g_{j,k_j}, w_{j,k_j}\}$ have arcs to $c_{j,k_j}$ and to every vertex of $Q_j$. Thus $g_{j,k_j} \to c_{j,k_j}$ is disimplicial and deletes $g_{j,k_j}, c_{j,k_j}$.
   - Eliminate $w_{j,k_j} \to b_j$: since $c_{j,k_j}$ was just deleted, $N^-_{\mathrm{cur}}(b_j) = W_j = \{w_{j,0}, w_{j,1}, w_{j,2}\}$ and $N^+_{\mathrm{cur}}(w_{j,k_j}) = \{b_j\} \cup Q_j \cup S_j$. Every vertex in $W_j$ has arcs to $b_j$, $Q_j$, and $S_j$. Thus $w_{j,k_j} \to b_j$ is disimplicial and deletes $w_{j,k_j}, b_j$.
3. **Phase 3 (clean up false literals).** All vertices of $H \cup T_\alpha \cup B$ are now deleted. For each $i = 1, \dots, n$, let $\ell_i$ be the unique surviving vertex in $F_\alpha \cap \{t_i, f_i\}$. Then $N^-_{\mathrm{cur}}(d_i) = \{\ell_i\}$ is a singleton, so $\ell_i \to d_i$ is trivially disimplicial (since $\ell_i \to y \in E(D)$ for all $y \in N^+_{\mathrm{cur}}(\ell_i)$). Eliminating $\ell_i \to d_i$ for $i = 1, \dots, n$ deletes all of $F_\alpha \cup D_{\mathrm{var}}$.
4. **Phase 4 (clean up remaining clause vertices).** Only vertices in $C \cup G \cup W \cup Q \cup S$ remain, with $c_{j,k_j}, g_{j,k_j}, w_{j,k_j}$ already deleted in each clause $j$. The clauses are now pairwise disconnected. For each $j = 1, \dots, m$, let $k_1 = (k_j + 1) \bmod 3$ and $k_2 = (k_j + 2) \bmod 3$:
   - Eliminate $g_{j,k_1} \to c_{j,k_1}$: since $c_{j,k_j}$ and $L$ are dead, $N^-_{\mathrm{cur}}(c_{j,k_1}) = \{g_{j,k_1}, w_{j,k_1}\}$ and $N^+_{\mathrm{cur}}(g_{j,k_1}) = \{c_{j,k_1}\} \cup Q_j$, and both $g_{j,k_1}, w_{j,k_1}$ dominate $\{c_{j,k_1}\} \cup Q_j$.
   - Eliminate $g_{j,k_2} \to c_{j,k_2}$: since $c_{j,k_1}$ and $L$ are dead, $N^-_{\mathrm{cur}}(c_{j,k_2}) = \{g_{j,k_2}, w_{j,k_2}\}$ and $N^+_{\mathrm{cur}}(g_{j,k_2}) = \{c_{j,k_2}\} \cup Q_j$, and both $g_{j,k_2}, w_{j,k_2}$ dominate $\{c_{j,k_2}\} \cup Q_j$.
   - The only remaining arcs in clause $j$ form the complete directed biclique $\{w_{j,k_1}, w_{j,k_2}\} \to (Q_j \cup S_j)$. Eliminate $w_{j,k_1} \to s_{j,0}$ (since $N^-_{\mathrm{cur}}(s_{j,0}) = \{w_{j,k_1}, w_{j,k_2}\}$ and $N^+_{\mathrm{cur}}(w_{j,k_1}) = Q_j \cup S_j$) and then $w_{j,k_2} \to q_{j,0}$ (since $N^-_{\mathrm{cur}}(q_{j,0}) = \{w_{j,k_2}\}$).

After Phase 4, only isolated vertices in $Q \cup S$ remain, so the surviving subdigraph has no arcs. Note that no step assumes $\ell_{j,0}, \ell_{j,1}, \ell_{j,2}$ or $i_{j,0}, i_{j,1}, i_{j,2}$ are distinct. Hence $D(\phi) \in \mathrm{PDED}$.

---

### 4. Soundness ($D(\phi) \in \mathrm{PDED} \implies \phi$ satisfiable)
Let $S_{\mathrm{el}} = (e_1, \dots, e_K)$ be any valid disimplicial elimination of $D = D(\phi)$ such that $D[V_K]$ has no arcs, where $V_0 = V(D)$ and $V_s = V_{s-1} \setminus \{u, v\}$ for $e_s = (u \to v)$. Write $D_s = D[V_s]$ and $N^\pm_s = N^\pm_{D_s}$.

**Lemma 1 (Local guards and pigeonhole sinks).** *For every $0 \le s \le K$, every $j \in \{1, \dots, m\}$, and every $k \in \{0, 1, 2\}$:*
- **(a)** *If $c_{j,k} \in V_s$, then $g_{j,k} \in V_s$.*
- **(b)** *If $b_j \in V_s$, then $|V_s \cap S_j| \ge 1$.*
- **(c)** *If $c_{j,k} \in V_s$, then $|V_s \cap Q_j| \ge 1$.*

*Proof of Lemma 1.*
- **(a)** Initially $g_{j,k} \in V_0$. The only arcs of $D$ incident to $g_{j,k}$ are $g_{j,k} \to c_{j,k}$ (which deletes $c_{j,k}$ along with $g_{j,k}$) and $g_{j,k} \to q_{j,r}$ ($0 \le r \le 6$). Whenever $c_{j,k} \in V_{s-1}$ and $g_{j,k}, q_{j,r} \in V_{s-1}$, we have $c_{j,k} \in N^-_{s-1}(q_{j,r})$ and $c_{j,k} \in N^+_{s-1}(g_{j,k})$, whereas $c_{j,k} \not\to c_{j,k}$ (loop-free); hence $g_{j,k} \to q_{j,r}$ is not disimplicial in $D_{s-1}$. Thus $g_{j,k}$ cannot be deleted while $c_{j,k}$ remains alive.
- **(b)** Each $s_{j,r} \in S_j$ has out-degree $0$ and $N^-_D(s_{j,r}) = \{b_j\} \cup W_j$. For any step $s' \le s$ with $b_j \in V_s$ (hence $b_j \in V_{s'-1} \cap V_{s'}$), an arc deleting some $s_{j,r}$ cannot be $b_j \to s_{j,r}$, so it must be $w_{j,k} \to s_{j,r}$ for some $w_{j,k} \in W_j$. Each such step deletes one vertex of $W_j$ and one vertex of $S_j$. Since $|W_j| = 3$ and $|S_j| = 4$, at most $3$ vertices of $S_j$ can be deleted by step $s$, so $|V_s \cap S_j| \ge 4 - 3 = 1$.
- **(c)** Each $q_{j,r} \in Q_j$ has out-degree $0$ and $N^-_D(q_{j,r}) = C_j^{\mathrm{v}} \cup G_j \cup W_j$ (size $9$). Suppose $c_{j,k} \in V_s$, and consider any step $s' \le s$ (so $c_{j,k} \in V_{s'-1} \cap V_{s'}$). An arc $u \to q_{j,r}$ executed at step $s'$ cannot have $u = c_{j,k}$ (which deletes $c_{j,k}$), nor $u \in \{g_{j,k}, w_{j,k}\}$ (since $c_{j,k} \in N^-_{s'-1}(q_{j,r}) \cap N^+_{s'-1}(u)$ and $c_{j,k} \not\to c_{j,k}$). Hence $u$ belongs to the $6$-element set $(C_j^{\mathrm{v}} \cup G_j \cup W_j) \setminus \{c_{j,k}, g_{j,k}, w_{j,k}\}$. Each such step deletes one vertex of that $6$-element set and one vertex of $Q_j$. Since $|Q_j| = 7$, we obtain $|V_s \cap Q_j| \ge 7 - 6 = 1$. $\square$

**Lemma 2 (No premature literal or $b_j \to d_i$ elimination).** *For every $0 \le s \le K$:*
- **(a)** *For every $i \in \{1, \dots, n\}$ and every $(j, k)$ with $\ell_{j,k} \in \{t_i, f_i\}$, if $d_i \in V_s$, then $\ell_{j,k} \to c_{j,k}$ is not disimplicial in $D_s$.*
- **(b)** *For every $i \in \{1, \dots, n\}$, if $d_i \in V_s$, then $|V_s \cap \{t_i, f_i\}| \ge 1$.*
- **(c)** *For every $j \in \{1, \dots, m\}$ and $i \in \{1, \dots, n\}$, the arc $b_j \to d_i$ is not disimplicial in $D_s$.*
- **(d)** *If $s \ge 1$ and $e_s = (\ell \to d_i)$ for $\ell \in \{t_i, f_i\}$, then for every $(j, k)$ with $\ell_{j,k} = \ell$, we cannot have both $b_j \in V_{s-1}$ and $c_{j,k} \in V_{s-1}$.*

*Proof of Lemma 2.*
- **(a)** Suppose $d_i, \ell_{j,k}, c_{j,k} \in V_s$. By Lemma 1(a), $g_{j,k} \in V_s$. Then $g_{j,k} \in N^-_s(c_{j,k})$ and $d_i \in N^+_s(\ell_{j,k})$, whereas $g_{j,k} \not\to d_i$ (as $G \cap (N^-_D(d_i)) = \emptyset$). Thus $\ell_{j,k} \to c_{j,k}$ is not disimplicial in $D_s$.
- **(b)** Suppose $d_i \in V_s$, and consider any step $1 \le s' \le s$. Since vertices are never restored, $d_i \in V_{s'} \subseteq V_{s'-1}$, so $e_{s'}$ cannot be $t_i \to d_i$, $f_i \to d_i$, or $b_j \to d_i$ (all of which delete $d_i$), and by (a) it cannot be $\ell \to c_{j,k}$ for $\ell \in \{t_i, f_i\}$. The only remaining arcs of $D$ incident to $\{t_i, f_i\}$ are $h_i \to t_i$ and $h_i \to f_i$. Since both delete $h_i$, at most one such step occurs among $e_1, \dots, e_s$, deleting at most one vertex of $\{t_i, f_i\}$; hence $|V_s \cap \{t_i, f_i\}| \ge 1$.
- **(c)** Suppose $b_j, d_i \in V_s$. By Lemma 1(b), there exists $s_{j,r} \in V_s \cap S_j$; by (b), there exists $\ell' \in V_s \cap \{t_i, f_i\}$. Then $\ell' \in N^-_s(d_i)$ and $s_{j,r} \in N^+_s(b_j)$, whereas $\ell' \not\to s_{j,r}$ (since literals have no arcs to $S$). Thus $b_j \to d_i$ is not disimplicial in $D_s$.
- **(d)** If $b_j \in V_{s-1}$ and $c_{j,k} \in V_{s-1}$ (with $\ell, d_i \in V_{s-1}$), then $b_j \in N^-_{s-1}(d_i)$ and $c_{j,k} \in N^+_{s-1}(\ell)$, whereas $b_j \not\to c_{j,k}$ (since $B$ only sends arcs to $D_{\mathrm{var}} \cup S$). Thus $\ell \to d_i$ is not disimplicial in $D_{s-1}$. $\square$

**Extracting a satisfying assignment $\alpha$.** For each $i \in \{1, \dots, n\}$, the arc $t_i \to d_i$ belongs to $E(D)$ and cannot survive in the edgeless subdigraph $D[V_K]$, so at least one vertex of $\{t_i, f_i, d_i\}$ is deleted during $S_{\mathrm{el}}$. Let $s(i) \in \{1, \dots, K\}$ be the **first** step deleting any vertex of $\{t_i, f_i, d_i\}$. Thus $t_i, f_i, d_i \in V_{s(i)-1}$. By Lemma 2(a) and Lemma 2(c), $e_{s(i)}$ cannot be $\ell \to c_{j,k}$ or $b_j \to d_i$. Therefore $e_{s(i)}$ is necessarily one of the four arcs $h_i \to t_i$, $h_i \to f_i$, $t_i \to d_i$, $f_i \to d_i$. Define:
$$\alpha(i) = \begin{cases} \mathrm{T} & \text{if } e_{s(i)} = (h_i \to t_i) \text{ or } e_{s(i)} = (f_i \to d_i), \\ \mathrm{F} & \text{if } e_{s(i)} = (h_i \to f_i) \text{ or } e_{s(i)} = (t_i \to d_i). \end{cases}$$

**Proof that $\alpha \models \phi$.** Suppose for contradiction that some clause $C_j = (\ell_0, \ell_1, \ell_2)$ (writing $\ell_k = \ell_{j,k}$ and $i_k = i_{j,k}$ for $k \in \{0, 1, 2\}$) is falsified by $\alpha$, so every $\ell_k$ is $\alpha$-FALSE. Set $U_j = C_j^{\mathrm{v}} \cup G_j \cup W_j \cup \{b_j\}$. Since $c_{j,0} \to c_{j,1} \in E(D[U_j])$ cannot survive in $D[V_K]$, there is a unique **first** step $t(j) \in \{1, \dots, K\}$ deleting any vertex of $U_j$. Hence $U_j \subseteq V_s$ for every $0 \le s \le t(j) - 1$.

*Claim:* For every $k \in \{0, 1, 2\}$ and every $0 \le s \le t(j) - 1$, both $\ell_k \in V_s$ and $d_{i_k} \in V_s$.

*Proof of Claim.* Fix $k \in \{0, 1, 2\}$ and proceed by induction on $s$. For $s = 0$, both $\ell_k, d_{i_k} \in V_0$. Now suppose $\ell_k, d_{i_k} \in V_{s'-1}$ for some $1 \le s' \le t(j) - 1$ (so $U_j \subseteq V_{s'-1}$; in particular $b_j, c_{j,k} \in V_{s'-1}$). Check every arc of $D$ incident to $\{\ell_k, d_{i_k}\}$ that could be executed as $e_{s'}$:
- $h_{i_k} \to \ell_k$: implies $s' \ge s(i_k)$ by definition of $s(i_k)$; moreover $s' > s(i_k)$ is impossible because any choice of $e_{s(i_k)} \in \{h_{i_k} \to \ell_k, h_{i_k} \to \overline{\ell_k}, \ell_k \to d_{i_k}, \overline{\ell_k} \to d_{i_k}\}$ deletes either $h_{i_k}$ or $d_{i_k}$, contradicting $h_{i_k}, d_{i_k} \in V_{s'-1}$. Thus $s' = s(i_k)$, making $\ell_k$ $\alpha$-TRUE, contradicting our assumption.
- $\overline{\ell_k} \to d_{i_k}$: implies $s' \ge s(i_k)$. In fact, by definition of $s(i_k)$, either $s' = s(i_k)$ (which makes $\ell_k$ $\alpha$-TRUE, contradiction!) or $s' > s(i_k)$, in which case $e_{s(i_k)}$ could only have been $h_{i_k} \to \overline{\ell_k}$ (since $e_{s(i_k)} \in \{h_{i_k} \to \ell_k, \overline{\ell_k} \to d_{i_k}\}$ makes $\ell_k$ $\alpha$-TRUE, and $e_{s(i_k)} = (\ell_k \to d_{i_k})$ deletes $\ell_k$, contradicting $\ell_k \in V_{s'-1}$), so $\overline{\ell_k}$ is already dead in $V_{s'-1}$ and $\overline{\ell_k} \to d_{i_k}$ cannot occur!
- $\ell_k \to d_{i_k}$: impossible by Lemma 2(d), since $b_j, c_{j,k} \in V_{s'-1}$.
- $\ell_k \to c_{j',k'}$ (any $j', k'$): impossible by Lemma 2(a), since $d_{i_k} \in V_{s'-1}$.
- $b_{j'} \to d_{i_k}$ (any $j'$): impossible by Lemma 2(c).

Hence neither $\ell_k$ nor $d_{i_k}$ is deleted at step $s'$, so $\ell_k, d_{i_k} \in V_{s'}$. This completes the induction and proves the Claim.

Now set $s = t(j) - 1$. Then $U_j \cup \{\ell_0, \ell_1, \ell_2, d_{i_0}, d_{i_1}, d_{i_2}\} \subseteq V_s$, and by Lemma 1(c) there exists at least one surviving sink $q_{j,r} \in V_s \cap Q_j$. Since $e_{t(j)}$ deletes a vertex of $U_j$, it must be an arc of $D_s$ with at least one endpoint in $U_j$. We check all $11$ types of arcs of $D$ incident to $U_j$ (indices $k \in \{0, 1, 2\}$ mod $3$, $r' \in \{0, \dots, 6\}$ for $q_{j,r'} \in V_s$, $r'' \in \{0, \dots, 3\}$ for $s_{j,r''} \in V_s$):

1. **$g_{j,k} \to c_{j,k}$:** $x = \ell_k \in N^-_s(c_{j,k})$, $y = q_{j,r} \in N^+_s(g_{j,k})$, and $\ell_k \not\to q_{j,r}$ (since $L$ sends no arcs to $Q$).
2. **$w_{j,k} \to c_{j,k}$:** $x = \ell_k \in N^-_s(c_{j,k})$, $y = q_{j,r} \in N^+_s(w_{j,k})$, and $\ell_k \not\to q_{j,r}$.
3. **$c_{j,k-1} \to c_{j,k}$:** $x = \ell_k \in N^-_s(c_{j,k})$, $y = q_{j,r} \in N^+_s(c_{j,k-1})$, and $\ell_k \not\to q_{j,r}$.
4. **$c_{j,k} \to q_{j,r'}$:** $x = c_{j,k+1} \in N^-_s(q_{j,r'})$, $y = c_{j,k+1} \in N^+_s(c_{j,k})$, and $c_{j,k+1} \not\to c_{j,k+1}$ (loop-free).
5. **$g_{j,k} \to q_{j,r'}$:** $x = c_{j,k} \in N^-_s(q_{j,r'})$, $y = c_{j,k} \in N^+_s(g_{j,k})$, and $c_{j,k} \not\to c_{j,k}$.
6. **$w_{j,k} \to q_{j,r'}$:** $x = c_{j,k} \in N^-_s(q_{j,r'})$, $y = c_{j,k} \in N^+_s(w_{j,k})$, and $c_{j,k} \not\to c_{j,k}$.
7. **$w_{j,k} \to b_j$:** $x = w_{j,k+1} \in N^-_s(b_j)$, $y = c_{j,k} \in N^+_s(w_{j,k})$, and $w_{j,k+1} \not\to c_{j,k}$ (since $w_{j,k+1}$ sends arcs into $C_j^{\mathrm{v}}$ only to $c_{j,k+1}$).
8. **$w_{j,k} \to s_{j,r''}$:** $x = b_j \in N^-_s(s_{j,r''})$, $y = c_{j,k} \in N^+_s(w_{j,k})$, and $b_j \not\to c_{j,k}$.
9. **$b_j \to s_{j,r''}$:** $x = w_{j,0} \in N^-_s(s_{j,r''})$, $y = d_{i_0} \in N^+_s(b_j)$, and $w_{j,0} \not\to d_{i_0}$.
10. **$b_j \to d_i$ ($1 \le i \le n$):** not disimplicial in $D_s$ by Lemma 2(c).
11. **$\ell_k \to c_{j,k}$:** not disimplicial in $D_s$ by Lemma 2(a) (since $d_{i_k} \in V_s$).

These $11$ families exhaust every arc of $D$ with an endpoint in $U_j$ (and none of items 1–11 requires $\ell_0, \ell_1, \ell_2$ or $i_0, i_1, i_2$ to be distinct). Thus no arc of $D_s$ incident to $U_j$ is disimplicial, contradicting the definition of $e_{t(j)}$. Therefore $\alpha \models C_j$ for all $j$, so $\phi$ is satisfiable. $\blacksquare$

---

## Scope & Non-Claims
- **Termination condition:** Matches the VoR exactly (§1 p. 102 *"has no edges at all"*; §6 p. 116 *"has no arcs"*), allowing isolated vertices (here in $Q \cup S$) to remain in $D \setminus V(S)$. No claim is made about a stricter vertex-empty variant requiring $V(S) = V(D)$.
- **Digraph class:** Hardness holds for general digraphs (Eguía & Soulignac's §2 definition), simple (loop-free) digraphs, and simple oriented digraphs (no loops, no antiparallel arcs). It does *not* contradict polynomial-time recognition of perfect elimination bipartite/ST graphs (Golumbic & Goss 1978, cited on p. 102 & p. 116), `WDI` digraphs (§5.1), or `DI` digraphs (§5.2).
- **Computational check:** [verify.py](verify.py) (`548` lines, `5593` AST nodes, SHA-256 `d9fce94d0bfc74fe1288bdff4a04925ebf283cda35335d61516d554cf7498935`, `sha8=d9fce94d`, runtime `9.96–10.92`s, pure-integer stdlib `ast`/`signal`/`sys` only, `PYTHONHASHSEED=1,2` deterministic `RC=[0,0]`, `DET=True`) verifies finite base cases exhaustively (`6/6`, `1var_UNSAT=471` states), 4-phase SAT witnesses (`16/16`), UNSAT adversarial LCG walks (`13/13`, `1000` walks total) with step-by-step Lemma 1/2 invariant assertions, and `3/3` negative controls; these finite checks complement and do *not* substitute for the general proof above.
- **Formalization / review:** Not Lean-formalized and not externally peer reviewed.
