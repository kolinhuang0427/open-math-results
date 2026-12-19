# Negative Resolution of `Question que:vertdeghyp` (`arXiv:1408.0629v5`)

**Theorem 1.** For every integer $k \ge 0$ and every integer $d \ge 1$, there exists a finite simple hypergraph $G_{k, d} \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ (with $|H| \ge 2$ for every $H \in G_{k, d}$) such that:
1. $\delta_H(G_{k, d}) = |E(G_{k, d})| - |V(G_{k, d})| = k$,
2. $\min_{v \in V(G_{k, d})} \deg_{G_{k, d}}(v) = d + 1$ (and for $k = 0$, $G_{0, d}$ is $(d+1)$-regular),
3. $G_{k, d}$ is a Sperner family, is critically $3$-chromatic ($\chi(G_{k, d}) = 3$), and is both edge-critical and vertex-critical ($\chi(G_{k, d} \setminus \{H\}) = 2$ for every $H \in G_{k, d}$ and $\chi(G_{k, d} - v) = 2$ for every $v \in V(G_{k, d})$).

Consequently, for **every** fixed $k \in \mathbb{N}_0$, the minimum vertex-degrees of hypergraphs in $\mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ are **unbounded**, answering `Question que:vertdeghyp` of Kullmann and Zhao (`arXiv:1408.0629v5`, L2192–2194) in the negative.

The proof is completely self-contained.

---

## 1. Thomassen's Digraphs $D_d$ (Self-Contained Proof)

For each integer $d \ge 1$, define a finite simple digraph $D_d = (V_d, A_d)$ inductively (following Thomassen, *European J. Combin.* 6 (1985), 85–89):

- **Base case ($d = 1$):** $D_1$ is the directed $3$-cycle on $\{0, 1, 2\}$ with arcs $0 \to 1$, $1 \to 2$, $2 \to 0$.
- **Inductive step ($d \to d + 1$):** Given $D_d = (V_d, A_d)$, for every vertex $x \in V_d$ introduce a fresh vertex $x'$ and a fresh set $A_x$ of $d + 1$ vertices (with all $\{x'\} \cup A_x$ pairwise disjoint and disjoint from $V_d$). Set
  $$V_{d+1} := V_d \sqcup \bigsqcup_{x \in V_d} (\{x'\} \cup A_x),$$
  and form $A_{d+1}$ from $A_d$ by adding, for each $x \in V_d$:
  1. the arc $x \to x'$,
  2. all arcs $x' \to y$ for $y \in A_x$,
  3. all arcs $y \to z$ for $y \in A_x$ and $z \in \{x\} \cup N^+_{D_d}(x)$.

**Lemma 1.** For every $d \ge 1$, the digraph $D_d$ satisfies:
1. $D_d$ is simple (no loops, no parallel arcs) with $|V_d| = (d + 2)!/2$,
2. $D_d$ is $d$-out-regular ($|N^+_{D_d}(u)| = d$ for all $u \in V_d$) and has $\mathrm{indeg}_{D_d}(u) \ge 1$ for all $u \in V_d$,
3. $D_d$ is strongly connected,
4. $D_d$ contains no simple directed cycle of even length (in particular, no directed $2$-cycle).

*Proof.* By induction on $d$. All four properties are immediate for $D_1 = C_3$ ($|V_1| = 3 = 3!/2$). Assume (1)–(4) hold for $D_d$.

1. Every added arc has at least one endpoint outside $V_d$; for each $x \in V_d$, the sets $\{x'\}$, $A_x$, and $V_d$ are pairwise disjoint, and $x \notin N^+_{D_d}(x)$ by (1) for $D_d$. Thus no loops or parallel arcs arise. Moreover, $|V_{d+1}| = |V_d| + |V_d|(1 + (d+1)) = (d+3)|V_d| = (d+3)!/2$.
2. For each $x \in V_d$:
   - $N^+_{D_{d+1}}(x) = N^+_{D_d}(x) \sqcup \{x'\}$, so $|N^+_{D_{d+1}}(x)| = d + 1$;
   - $N^+_{D_{d+1}}(x') = A_x$, so $|N^+_{D_{d+1}}(x')| = d + 1$;
   - for $y \in A_x$, $N^+_{D_{d+1}}(y) = \{x\} \sqcup N^+_{D_d}(x)$, so $|N^+_{D_{d+1}}(y)| = 1 + d = d + 1$.
   Also $\mathrm{indeg}_{D_{d+1}}(x) \ge \mathrm{indeg}_{D_d}(x) \ge 1$, $N^-_{D_{d+1}}(x') = \{x\}$, and $N^-_{D_{d+1}}(y) = \{x'\}$ for all $y \in A_x$.
3. For every $x \in V_d$ and every $y \in A_x$, the directed $3$-cycle $x \to x' \to y \to x$ lies in $D_{d+1}$. Since $D_d$ is strongly connected and every new vertex lies on such a cycle through some $x \in V_d$, $D_{d+1}$ is strongly connected.
4. Let $C$ be any simple directed cycle in $D_{d+1}$. If $C$ uses no vertex outside $V_d$, then $C$ is a simple directed cycle in $D_d$, so $|C|$ is odd by induction. Otherwise, $C$ visits some vertex in $\{x'\} \cup A_x$ for some $x \in V_d$. Because $N^-_{D_{d+1}}(x') = \{x\}$ and $N^-_{D_{d+1}}(y) = \{x'\}$ for all $y \in A_x$, the cycle $C$ must traverse a maximal detour outside $V_d$ of the exact form
   $$x \to x' \to y \to z$$
   for a unique $y \in A_x$ and a unique $z \in \{x\} \cup N^+_{D_d}(x)$. (Note $C$ cannot re-enter $x'$ before returning to $V_d$, since $N^+_{D_{d+1}}(y) \subseteq V_d$.)
   - If $z = x$ for some detour, simplicity of $C$ forces $C = (x \to x' \to y \to x)$, which has odd length $3$.
   - Otherwise, every detour $P_i = (x_i \to x_i' \to y_i \to z_i)$ satisfies $z_i \in N^+_{D_d}(x_i)$, i.e. $(x_i, z_i) \in A_d$. Furthermore, since $C$ is simple and each $x_i$ has only one vertex $x_i'$, the vertices $x_1, \dots, x_r$ (and hence the arcs $(x_1, z_1), \dots, (x_r, z_r)$) are pairwise distinct, and the detours are pairwise internally vertex-disjoint. Replacing each $3$-arc detour $P_i$ by the single arc $(x_i, z_i) \in A_d$ produces a simple directed cycle $C'$ in $D_d$ with $|C| = |C'| + 2r$ (note $C'$ has distinct vertices because its vertex set is $V(C) \cap V_d$ traversed in the same cyclic order, with $|C'| \ge 2$ since $z_i \ne x_i$). By induction, $|C'|$ is odd, so $|C| = |C'| + 2r$ is odd. $\square$

*(Remark: This gives a completely elementary check that $D_d$ has no even dicycle; in particular, if $x, y$ are distinct then $(x, y)$ and $(y, x)$ cannot both be in $A_d$.)*

---

## 2. The Case $k = 0$: $(d+1)$-Regular Hypergraphs $H_d \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = 0}$

For each $d \ge 1$, define the hypergraph $H_d$ on vertex set $V(H_d) := V_d$ (identified with $\{0, \dots, |V_d|-1\} \subset \mathbb{Z}$) with hyperedges
$$e_x := \{x\} \cup N^-_{D_d}(x) \quad (x \in V_d), \qquad E(H_d) := \{e_x : x \in V_d\}.$$

**Lemma 2.** For every $d \ge 1$, $H_d \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = 0}$, $|V(H_d)| = |E(H_d)| = (d+2)!/2$, every edge has size $|e_x| \ge 2$, and every vertex $u \in V(H_d)$ has degree $\deg_{H_d}(u) = d + 1$.

*Proof.*
1. **Simplicity, edge sizes, and deficiency:** For every $x \in V_d$, $|e_x| = 1 + \mathrm{indeg}_{D_d}(x) \ge 2$ by Lemma 1(2). If $e_x = e_y$ for $x \ne y$, then $x \in e_y = \{y\} \cup N^-_{D_d}(y)$ implies $(x, y) \in A_d$, and symmetrically $y \in e_x$ implies $(y, x) \in A_d$, giving a directed $2$-cycle in $D_d$, contradicting Lemma 1(4). Hence the sets $e_x$ ($x \in V_d$) are pairwise distinct, so $|E(H_d)| = |V_d| = |V(H_d)|$ (as every $u \in V_d$ belongs to $e_u$), giving $\delta_H(H_d) = 0$.
2. **$(d+1)$-regularity:** For any $u, x \in V_d$, we have $u \in e_x \iff x = u$ or $u \in N^-_{D_d}(x) \iff x \in \{u\} \cup N^+_{D_d}(u)$. Since $D_d$ is loopless and $d$-out-regular (Lemma 1(1)–(2)), $\deg_{H_d}(u) = 1 + |N^+_{D_d}(u)| = d + 1$.
3. **Non-$2$-colourability:** Suppose for contradiction that $f : V_d \to \{1, 2\}$ is a proper $2$-colouring of $H_d$. Then for every $x \in V_d$, the edge $e_x = \{x\} \cup N^-_{D_d}(x)$ is not monochromatic, so there exists $\pi(x) \in N^-_{D_d}(x)$ with $f(\pi(x)) \ne f(x)$. Start at any $x_0 \in V_d$ and iterate $x_{t+1} := \pi(x_t)$. Since $V_d$ is finite, let $j > i \ge 0$ be the first repeated pair with $x_j = x_i$. Because $f(x_{t+1}) \ne f(x_t)$ for all $t$ and there are only two colours, $f(x_j) = f(x_i)$ forces $j - i$ to be even. Reversing the sequence gives the simple directed cycle $x_j \to x_{j-1} \to \dots \to x_{i+1} \to x_i = x_j$ of even length $j - i$ in $D_d$, contradicting Lemma 1(4).
4. **Edge-minimality:** Fix any $x^* \in V_d$. Since $D_d$ is strongly connected (Lemma 1(3)), every $u \in V_d$ is reachable from $x^*$ by a directed path in $D_d$; let $\mathrm{dist}(u) \in \mathbb{N}_0$ be the length of a shortest directed path from $x^*$ to $u$ in $D_d$. Define $f(u) := 1 + (\mathrm{dist}(u) \bmod 2) \in \{1, 2\}$. For any $x \in V_d \setminus \{x^*\}$, we have $\mathrm{dist}(x) \ge 1$, so a shortest $x^* \to x$ path enters $x$ via some vertex $w \in N^-_{D_d}(x) \subset e_x$ with $\mathrm{dist}(w) = \mathrm{dist}(x) - 1$. Thus $f(w) \ne f(x)$, so $e_x$ is bichromatic. Hence $H_d \setminus \{e_{x^*}\}$ is $2$-colourable. $\square$

*(Remark: Setting $G_{0, d} := H_d$ already refutes `que:vertdeghyp` at $k = 0$. Moreover, for $d \ge 2$, the fresh vertex $0' \in V_d$ added during the final step $D_{d-1} \to D_d$ satisfies $N^-_{D_d}(0') = \{0\}$, so $e_{0'} = \{0, 0'\}$ is a $2$-element edge of $H_d$; for $d = 1$, $e_1 = \{0, 1\}$ is a $2$-element edge of $H_1$. We use this $2$-element edge in Section 3.)*

---

## 3. All Fixed $k \ge 1$: Exact Deficiency-Preserving Degree Boosting

### 3.1. Base Hypergraphs $G_k \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$

**Lemma 3.** For every integer $k \ge 1$, there exists a finite simple hypergraph $G_k \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ with all edge sizes $\ge 2$ and $\min_{v \in V(G_k)} \deg_{G_k}(v) \ge 2$.

*Proof.* Define CNFs $F_k$ inductively:
- $F_1 := \{\{1, 2\}, \{\neg 1, \neg 2\}, \{\neg 1, 2\}, \{\neg 2, 1\}\}$ on variable set $V_1^{\mathrm{var}} = \{1, 2\}$ ($n_1 = 2$, $c_1 = 4$, $\delta(F_1) = 2$).
- Given $F_t$ on $n_t$ variables with $c_t$ clauses, introduce three fresh variables $x, a, b$, let $D_2' := \{\{a, b\}, \{\neg a, \neg b\}, \{\neg a, b\}, \{\neg b, a\}\}$, and set
  $$F_{t+1} := \{C \cup \{x\} : C \in F_t\} \cup \{D \cup \{\neg x\} : D \in D_2'\}.$$

By immediate induction on $k \ge 1$:
- $|V_k^{\mathrm{var}}| = 3k - 1$, $|F_k| = 4k$, so $\delta(F_k) = k + 1$.
- Every clause is non-empty and all clauses are distinct (in the inductive step, clauses of the first group contain $+x$ while clauses of the second contain $\neg x$).
- $F_k$ is unsatisfiable: for $k = 1$ each of the four assignments to $\{1, 2\}$ falsifies a unique clause; for $k = t + 1$, setting $x = 0$ leaves $F_t$ (unsatisfiable) and setting $x = 1$ leaves $D_2'$ (unsatisfiable).
- $F_k$ is minimally unsatisfiable: for $k = 1$ deleting any clause leaves its unique falsified assignment as a model; for $k = t + 1$, deleting $C \cup \{x\}$ ($C \in F_t$) is satisfied by setting $x = 0$ together with a model of $F_t \setminus \{C\}$, and deleting $D \cup \{\neg x\}$ ($D \in D_2'$) is satisfied by setting $x = 1$ together with a model of $D_2' \setminus \{D\}$.
- Every literal occurs at least twice in $F_k$ (for $k = 1$, each of $\pm 1, \pm 2$ occurs twice; in the step, old literals keep their degrees, $\pm a, \pm b$ occur twice, $+x$ occurs $4t \ge 4$ times, and $\neg x$ occurs $4$ times).

Now apply the Linial–Tarsi translation (`arXiv:1408.0629v5`, L2175–2179) to define $G_k := e(F_k)$ on the $2(3k - 1) + 1 = 6k - 1$ distinct vertices $\{0\} \sqcup \{v, -v : v \in V_k^{\mathrm{var}}\}$ with the $(3k - 1) + 4k = 7k - 1$ distinct edges
$$E(G_k) := \{\{v, -v\} : v \in V_k^{\mathrm{var}}\} \sqcup \{C \cup \{0\} : C \in F_k\}$$
(identifying $\neg v$ with $-v$). Every edge has size $\ge 2$ (variable edges have size $2$; clause edges contain $0$ and at least one literal since $\bot \notin F_k$), all edges are distinct (variable edges exclude $0$ and clause edges include $0$), and $\delta_H(G_k) = (7k - 1) - (6k - 1) = k$. Every literal vertex has degree $\ge 2 + 1 = 3$, and vertex $0$ has degree $4k \ge 4$, so $\min_{v \in V(G_k)} \deg_{G_k}(v) = 3 \ge 2$.

Finally, $G_k \in \mathcal{M}\mathrm{NC}[2]$:
- If $f : V(G_k) \to \{1, 2\}$ properly $2$-coloured $G_k$, then setting $\tau(v) = \mathrm{true}$ iff $f(v) \ne f(0)$ gives a truth assignment where $f(-v) \ne f(v)$ (from $\{v, -v\}$) implies $\tau(\ell) = \mathrm{true} \iff f(\ell) \ne f(0)$ for every literal $\ell$; each bichromatic edge $C \cup \{0\}$ then supplies a literal $\ell \in C$ with $\tau(\ell) = \mathrm{true}$, contradicting unsatisfiability of $F_k$.
- Deleting a clause edge $C \cup \{0\}$: take a model $\tau$ of $F_k \setminus \{C\}$ and set $f(0) = 1$, $f(\ell) = 2$ if $\tau(\ell) = \mathrm{true}$ and $f(\ell) = 1$ otherwise; all edges of $G_k \setminus \{C \cup \{0\}\}$ are bichromatic.
- Deleting a variable edge $\{v, -v\}$: since $v$ occurs in some clause $C \in F_k$, take a model $\tau$ of $F_k \setminus \{C\}$; set $f(0) = 1$, $f(v) = f(-v) = 2$, and for all $w \ne v$ set $f(\ell) = 2$ iff $\tau(\ell) = \mathrm{true}$ (for $\ell \in \{w, -w\}$). Every remaining variable edge $\{w, -w\}$ is bichromatic; every clause edge containing $v$ or $-v$ contains $0$ (colour $1$) and $v$ or $-v$ (colour $2$), hence is bichromatic; every clause edge not containing $v, -v$ is distinct from $C \cup \{0\}$ and contains a literal true under $\tau$ (colour $2$) plus $0$ (colour $1$), hence is bichromatic. $\square$

### 3.2. Equality-Gadget Vertex Splitting

**Lemma 4 (Degree-Boosting Vertex Split).** Let $G \in \mathcal{M}\mathrm{NC}[2]$ be a finite simple hypergraph with $|H| \ge 2$ for all $H \in G$ and $|E(G)| \ge 2$, let $u \in V(G)$ have $\deg_G(u) \ge 2$, and let $d \ge 1$. Pick any edge $e_1 \in E(G)$ containing $u$. Let $H_d$ be the $(d+1)$-regular hypergraph of Lemma 2 on $n = (d+2)!/2$ vertices, fix a $2$-element edge $f^* = \{a, b\} \in E(H_d)$ (which exists by the remark after Lemma 2), and set $L := H_d \setminus \{f^*\}$.

Form a hypergraph $G'$ on vertex set $V(G') := V(G) \sqcup \{u_1\} \sqcup (V(H_d) \setminus \{a, b\})$ (identifying $a$ with $u_1$ and $b$ with $u$, using fresh vertices outside $V(G)$) with edge set
$$E(G') := \bigl(E(G) \setminus \{e_1\}\bigr) \sqcup \bigl\{(e_1 \setminus \{u\}) \cup \{u_1\}\bigr\} \sqcup E(L).$$
Then:
1. $G'$ is simple, every edge has size $\ge 2$, and $\delta_H(G') = \delta_H(G)$.
2. $G' \in \mathcal{M}\mathrm{NC}[2]$.
3. $\deg_{G'}(u_1) = d + 1$, $\deg_{G'}(u) = \deg_G(u) + d - 1 \ge d + 1$, $\deg_{G'}(w) = d + 1$ for every fresh vertex $w \in V(H_d) \setminus \{a, b\}$, and $\deg_{G'}(v) = \deg_G(v)$ for every $v \in V(G) \setminus \{u\}$.

*Proof.*
1. Every edge of $L$ is distinct from $f^* = \{u_1, u\}$ and has size $\ge 2$, so it contains at least one vertex in $V(H_d) \setminus \{a, b\}$; hence $E(L)$ is disjoint from the remaining edges. Also $e_1' := (e_1 \setminus \{u\}) \cup \{u_1\}$ contains $u_1$ while no edge of $E(G) \setminus \{e_1\}$ contains $u_1$, so $e_1' \notin E(G) \setminus \{e_1\}$. Clearly $|e_1'| = |e_1| \ge 2$. Finally, $|V(G')| = |V(G)| + 1 + (n - 2) = |V(G)| + (n - 1)$ and $|E(G')| = |E(G)| + |E(L)| = |E(G)| + (n - 1)$, so $\delta_H(G') = \delta_H(G)$.
2. **Non-$2$-colourability:** Suppose $g : V(G') \to \{1, 2\}$ properly $2$-colours $G'$. Its restriction to $V(H_d) = \{u_1, u\} \cup (V(H_d) \setminus \{a, b\})$ properly $2$-colours $L = H_d \setminus \{f^*\}$. Since $H_d$ is not $2$-colourable, the omitted edge $f^* = \{u_1, u\}$ must be monochromatic, i.e. $g(u_1) = g(u)$. Hence restricting $g$ to $V(G)$ gives a proper $2$-colouring of $G$ (since $e_1' = (e_1 \setminus \{u\}) \cup \{u_1\}$ receives the same multiset of colours as $e_1$), contradicting $G \in \mathcal{M}\mathrm{NC}[2]$.
   **Edge-minimality:**
   - Delete an edge $e \in E(G') \setminus E(L)$ (corresponding to $e_0 \in E(G)$): take a proper $2$-colouring $g_G$ of $G \setminus \{e_0\}$. By Lemma 2, $L = H_d \setminus \{f^*\}$ admits a proper $2$-colouring $g_L$, which must satisfy $g_L(u_1) = g_L(u)$ (else $g_L$ would $2$-colour $H_d$). Swapping colours $1 \leftrightarrow 2$ in $g_L$ if necessary so that $g_L(u_1) = g_L(u) = g_G(u)$, the combined colouring $g_G \cup g_L$ is well-defined and properly $2$-colours $G' \setminus \{e\}$.
   - Delete an edge $e \in E(L)$: since $H_d \in \mathcal{M}\mathrm{NC}[2]$, $H_d \setminus \{e\}$ admits a proper $2$-colouring $g_L$. Since $f^* = \{u_1, u\} \in E(H_d \setminus \{e\})$, we have $g_L(u_1) \ne g_L(u)$. Also, since $G \in \mathcal{M}\mathrm{NC}[2]$, $G \setminus \{e_1\}$ admits a proper $2$-colouring $g_G$, which must make $e_1$ monochromatic (say colour $c := g_G(u)$). Swapping colours in $g_L$ if necessary so that $g_L(u) = c$ and $g_L(u_1) = 3 - c$, define $g$ to agree with $g_G$ on $V(G)$ and with $g_L$ on $\{u_1\} \cup (V(H_d) \setminus \{a, b\})$. Then:
     - $e_1' = (e_1 \setminus \{u\}) \cup \{u_1\}$ has colour $c$ on the non-empty set $e_1 \setminus \{u\}$ (since $|e_1| \ge 2$) and colour $3 - c$ on $u_1$, so $e_1'$ is bichromatic;
     - every edge of $E(G) \setminus \{e_1\}$ uses only vertices of $V(G)$ and agrees with $g_G$, so it is bichromatic;
     - every edge of $E(L) \setminus \{e\}$ uses only vertices of $V(H_d)$ and agrees with $g_L$, so it is bichromatic.
     Hence $G' \setminus \{e\}$ is $2$-colourable.
3. Since $H_d$ is $(d+1)$-regular and $f^* = \{a, b\}$ contains both $a$ and $b$, we have $\deg_L(a) = \deg_L(b) = d$ and $\deg_L(w) = d + 1$ for all $w \in V(H_d) \setminus \{a, b\}$. In $G'$, $u_1$ lies in the single edge $e_1'$ plus $d$ edges of $L$, giving $\deg_{G'}(u_1) = d + 1$; $u$ lies in $\deg_G(u) - 1$ edges of $E(G) \setminus \{e_1\}$ plus $d$ edges of $L$, giving $\deg_{G'}(u) = \deg_G(u) + d - 1 \ge d + 1$; every $w \in V(H_d) \setminus \{a, b\}$ lies only in edges of $L$, giving $\deg_{G'}(w) = d + 1$; and every $v \in V(G) \setminus \{u\}$ has the same incident edge count as in $G$ (replacing $e_1$ by $e_1'$ preserves membership for $v \ne u$). $\square$

### 3.3. Proof of Theorem 1

- **Case $k = 0$:** Take $G_{0, d} := H_d$ (Lemma 2). It is $(d+1)$-regular with $\delta_H(G_{0, d}) = 0$.
- **Case $k \ge 1$:** Start from $G_k$ (Lemma 3), which has $\delta_H(G_k) = k$ and $\deg_{G_k}(u) \ge 3 \ge 2$ for every $u \in V(G_k)$. Apply Lemma 4 sequentially to each original vertex $u \in V(G_k)$ (at each step, every not-yet-processed vertex $v \in V(G_k)$ retains its original degree $\ge 3$, and every previously processed/fresh vertex already has degree $\ge d + 1$). Let $G_{k, d}$ be the resulting hypergraph. By Lemma 4(1)–(3):
  - $G_{k, d} \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$, simple, all edge sizes $\ge 2$;
  - every vertex of $G_{k, d}$ has degree $\ge d + 1$, and each split copy $u_1$ achieves degree **exactly** $d + 1$, so $\min_{v \in V(G_{k, d})} \deg_{G_{k, d}}(v) = d + 1$.
- **Additional properties (item 3 of Theorem 1):**
  - *Sperner:* If $H_1, H_2 \in G_{k, d}$ satisfied $H_1 \subsetneq H_2$, then any proper $2$-colouring of $G_{k, d} \setminus \{H_2\}$ would make $H_1$ (and hence $H_2$) bichromatic, contradicting non-$2$-colourability of $G_{k, d}$.
  - *Critically $3$-chromatic ($\chi = 3$):* Pick any edge $H_0 \in G_{k, d}$ and a proper $2$-colouring $f : V(G_{k, d}) \to \{1, 2\}$ of $G_{k, d} \setminus \{H_0\}$. Choose any vertex $v_0 \in H_0$ and recolour $f(v_0) := 3$. Every edge containing $v_0$ has size $\ge 2$, hence contains colour $3$ and a colour from $\{1, 2\}$; every edge not containing $v_0$ lies in $G_{k, d} \setminus \{H_0\}$ and stays bichromatic. Thus $\chi(G_{k, d}) = 3$.
  - *Vertex-critical:* For any $v \in V(G_{k, d})$, the vertex-deleted hypergraph $G_{k, d} - v := \{H \in G_{k, d} : v \notin H\}$ omits all $\deg(v) \ge d + 1 \ge 2$ edges incident with $v$; picking any such edge $H_v$, we have $G_{k, d} - v \subseteq G_{k, d} \setminus \{H_v\}$, so $G_{k, d} - v$ is $2$-colourable. $\square$

---

## 4. Exact Sizes and Computational Verification

For $k = 0$: $|V(G_{0, d})| = |E(G_{0, d})| = (d+2)!/2$ ($3, 12, 60, 360, \dots$ for $d = 1, 2, 3, 4, \dots$), and $G_{0, d}$ is $(d+1)$-regular.
For $k \ge 1$: $|V(G_{k, d})| = (6k - 1) \cdot (d+2)!/2$, $|E(G_{k, d})| = |V(G_{k, d})| + k$, and $\min_v \deg_{G_{k, d}}(v) = d + 1$ (with the $6k - 1$ unsplit vertices having degree $\deg_{G_k}(u) + d - 1 \ge d + 2$ and all remaining vertices having degree exactly $d + 1$).

`verify.py` verifies:
- Lemma 1 for $D_1, D_2, D_3, D_4$ (simplicity, $d$-out-regularity, strong connectivity, exact simple even-dicycle DFS for $D_1, D_2$ and exact inductive detour-structure check for $D_3, D_4$);
- Lemma 2 for $H_1, H_2, H_3, H_4$ (simplicity, Sperner, $\delta_H = 0$, $(d+1)$-regularity, exact SAT non-$2$-colourability for $d = 1, 2, 3$, explicit BFS $2$-colourings for all $n$ edge deletions for $d = 1, 2, 3, 4$, explicit $3$-colouring, vertex-criticality for $d = 1, 2, 3$);
- Lemma 3 for $G_1, G_2, G_3, G_4$ (exact CNF $\mathcal{MU}$ verification, $\delta_H = k$, $\min\deg = 3$, exact SAT non-$2$-colourability and all edge deletions);
- Theorem 1 for $G_{k, d}$ across $(k, d) \in \{0, 1, 2\} \times \{1, 2\}$ plus $(k, d) = (1, 3)$ ($|V| = 300, |E| = 301, \min\deg = 4$, with explicit witness $2$-colourings checked for **all** $301$ edge deletions and exact SAT non-$2$-colourability)!

**Corollary 2 (SAT Translation).** Relabelling $V(G_{k, d})$ into $\mathbb{N}$ (e.g., $\{1, \dots, |V(G_{k, d})|\}$, excluding $0$ so $G_{k, d} \in \mathcal{PCLS}$), the complementation-invariant positive/negative clause-set translation $F_2(G) := G \cup \{-H : H \in G\}$ (`arXiv:1408.0629v5`, L2171) yields $F_2(G_{k, d}) \in \mathcal{MU}$ (minimally unsatisfiable CNFs) with deficiency $\delta(F_2(G_{k, d})) = k + |E(G_{k, d})|$ and exact minimum literal-degree $d + 1$ (which grows arbitrarily large).
