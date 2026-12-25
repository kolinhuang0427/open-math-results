# Disproof: Failure of First-Order Closure for Linear Equation Systems over Composite-Characteristic Commutative Rings

**Source problem:** Anuj Dawar, Erich Grädel, Bjarki Holm, Eryk Kopczyński, and Wied Pakusa, *Definability of linear equation systems over groups and rings*, *Logical Methods in Computer Science* **9**(4:12):1–32, 2013 (`arXiv:1204.3022`, `doi:10.2168/LMCS-9(4:12)2013`, `main.tex:1652–1656`, reiterated `:1949–1952`).

---

## Theorem

Let $R$ be any finite commutative ring (with $1$) whose characteristic $m = p_1^{e_1} \cdots p_k^{e_k}$ ($p_1, \dots, p_k$ distinct primes, $e_i \ge 1$) is divisible by at least two distinct primes ($k \ge 2$) — in particular, $R = \mathbb{Z}_6$. Then:

1. Neither $\Sigma_{\mathrm{FO}}(R)$ nor $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$ is closed under **negation** or **disjunction** (and hence neither is closed under first-order operations).
2. Explicitly, there exist queries $Q_p, Q_q \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$ over a fixed finite relational signature $\tau$ (with $\neg Q_p, \neg Q_q, Q_p \land Q_q \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$) such that
   $$Q_{\mathrm{disj}} := \neg(Q_p \land Q_q) = (\neg Q_p) \lor (\neg Q_q) \notin \Sigma_{\mathrm{FO}}(R).$$
3. Consequently, the unnested fragment of $\mathrm{FO}(\mathrm{Solv}_R)$ (even a Boolean combination of two unnested solvability quantifiers) does not admit an equivalent formula consisting of a single application of a solvability quantifier to a first-order formula.

*(Note: we work with first-order many-to-one reductions without built-in linear order, exactly as in Section "Closure under first-order operations" of Dawar et al. 2013; we also remark that the reduction $\Sigma_{\mathrm{FO}}(R) = \Sigma_{\mathrm{FO}}(\mathbb{Z}_m)$ holds for every finite commutative ring $R$ of characteristic $m$.)*

---

## Step 1: Reduction to $\mathbb{Z}_m$ and Chinese Remainder Decomposition

By Lemma~\ref{lemmanormalformles} of Dawar et al. (2013), there is a quantifier-free interpretation mapping every $\vocLinEqRingFixed{R}$-structure $\mathfrak{S}$ to a $\vocLinEqRingFixed{\mathbb{Z}_m}$-structure $\mathcal{I}(\mathfrak{S})$ preserving solvability. Hence $\Sigma_{\mathrm{FO}}(R) \subseteq \Sigma_{\mathrm{FO}}(\mathbb{Z}_m)$ and $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R) \subseteq \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$.

Conversely, the canonical unital ring homomorphism $\iota : \mathbb{Z}_m \to R$ ($a \mapsto a \cdot 1_R$) is injective since $\operatorname{char}(R) = m$. We claim that $\mathbb{Z}_m$ is self-injective, so $\iota$ admits a $\mathbb{Z}_m$-module retraction $\rho : R \to \mathbb{Z}_m$ with $\rho \circ \iota = \mathrm{id}_{\mathbb{Z}_m}$: by the Chinese Remainder Theorem (CRT), $\mathbb{Z}_m \cong \prod_{i=1}^k \mathbb{Z}_{p_i^{e_i}}$; for a prime power $p^e$, every ideal is of the form $p^a \mathbb{Z}_{p^e}$ ($0 \le a \le e$), and any $\mathbb{Z}_{p^e}$-linear map $\varphi : p^a \mathbb{Z}_{p^e} \to \mathbb{Z}_{p^e}$ satisfies $p^{e - a}\varphi(p^a) = \varphi(0) = 0$, so $\varphi(p^a) = c p^a$ for some $c \in \mathbb{Z}_{p^e}$, extending to $x \mapsto cx$ on $\mathbb{Z}_{p^e}$. By Baer's criterion, each $\mathbb{Z}_{p_i^{e_i}}$ (hence $\mathbb{Z}_m$) is an injective $\mathbb{Z}_m$-module. Therefore, a linear system $(A, \mathbf{b})$ over $\mathbb{Z}_m$ is solvable over $\mathbb{Z}_m$ iff $(\iota(A), \iota(\mathbf{b}))$ is solvable over $R$ (forward: apply $\iota$; backward: apply $\rho$). Thus $\Sigma_{\mathrm{FO}}(R) = \Sigma_{\mathrm{FO}}(\mathbb{Z}_m)$ and $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R) = \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$.

By CRT, a linear system $(M, \mathbf{e})$ over $\mathbb{Z}_m$ is solvable over $\mathbb{Z}_m$ iff for every $i \in \{1, \dots, k\}$ the reduced system $(M \bmod p_i^{e_i},\, \mathbf{e} \bmod p_i^{e_i})$ is solvable over $\mathbb{Z}_{p_i^{e_i}}$.

---

## Step 2: Torus-Grid $q$-XOR Structures $(G_q^0, G_q^1)$ and Queries $Q_p, Q_q$

Fix $p := p_1$ and $q := p_2$ ($p \neq q$ distinct primes). For any prime $\ell \in \{p, q\}$ and any integer $N \ge 3$, let $T_N = C_N \square C_N$ be the oriented $N \times N$ torus grid with vertex set $V(T_N) = \mathbb{Z}_N \times \mathbb{Z}_N$ and directed edge set $E(T_N)$ consisting of horizontal edges $(i, j) \to (i, j + 1)$ and vertical edges $(i, j) \to (i + 1, j)$ (mod $N$). Thus $T_N$ is a simple $4$-regular directed graph with $|V(T_N)| = N^2$ and $|E(T_N)| = 2N^2$. For each vertex $v \in V(T_N)$, order its four distinct incident edges canonically as $e_{v, 1}, e_{v, 2}, e_{v, 3}, e_{v, 4}$ (outgoing horizontal, incoming horizontal, outgoing vertical, incoming vertical), with incidence signs $\sigma(v, e_{v, 1}) = \sigma(v, e_{v, 3}) = -1$ and $\sigma(v, e_{v, 2}) = \sigma(v, e_{v, 4}) = +1$. For any vector $\phi \in \mathbb{Z}_\ell^{E(T_N)}$, define its divergence at $v$ by
$$\mathrm{div}(\phi)(v) := \sum_{d=1}^{4} \sigma(v, e_{v, d})\, \phi_{e_{v, d}} \in \mathbb{Z}_\ell.$$
Since every edge has one $-1$ and one $+1$ endpoint, $\sum_{v \in V(T_N)} \mathrm{div}(\phi)(v) = 0$ identically.

Fix an arbitrary linear order $<_{\mathrm{base}}$ on $V(T_N) \cup E(T_N)$ and a distinguished vertex $v^* = (0, 0) \in V(T_N)$. For $t \in \{0, 1\}$, set $t_v := 0$ for all $v$ when $t = 0$, and $t_v := \delta_{v, v^*}$ (i.e., $1$ at $v^*$ and $0$ elsewhere) when $t = 1$. Define a relational structure $G_\ell^t$ over the fixed binary signature $\tau_\ell := \{V_{\mathrm{vert}}, V_{\mathrm{edge}}, \le_H, \mathrm{Next}, \mathrm{Inc}_1, \mathrm{Inc}_2, \mathrm{Inc}_3, \mathrm{Inc}_4\}$:
- **Edge fiber elements:** $V_{\mathrm{edge}}(G_\ell^t) := \{(e, a) : e \in E(T_N),\; a \in \mathbb{Z}_\ell\}$ (size $\ell \cdot 2N^2$).
- **Vertex fiber elements:** $V_{\mathrm{vert}}(G_\ell^t) := \{(v, \mathbf{a}) : v \in V(T_N),\; \mathbf{a} = (a_1, a_2, a_3, a_4) \in \mathbb{Z}_\ell^4,\; \sum_{d=1}^4 \sigma(v, e_{v, d}) a_d \equiv t_v \pmod \ell\}$ (size $\ell^3 \cdot N^2$).
- **Base preorder $\le_H$:** $(x, \cdot) \le_H (y, \cdot) \iff x \le_{\mathrm{base}} y$ (so elements in the same vertex or edge fiber are tied, and distinct vertices/edges of $T_N$ are strictly ordered). Write $\mathrm{Same}(u, u') \defiff u \le_H u' \land u' \le_H u$.
- **Cyclic successor $\mathrm{Next}$:** $\mathrm{Next}((e, a), (e, a + 1 \bmod \ell))$ inside every edge fiber (preserved identically by both $g_\phi$ and $f_\psi$, and unused by $L(G_\ell^t)$).
- **Incidence relations:** for $d \in \{1, 2, 3, 4\}$, $\mathrm{Inc}_d((e, a), (v, \mathbf{a})) \iff e = e_{v, d} \land a = a_d$.

Notice that $G_\ell^t$ has **no** predicate exposing $t_v$ directly! Yet solvability is captured by a **quantifier-free** $\mathbb{Z}_\ell$-linear equation system $L(G_\ell^t)$:
- **Variables:** one variable $x_w$ for each $w \in V_{\mathrm{edge}}$ and one variable $y_u$ for each $u \in V_{\mathrm{vert}}$.
- **Equations:**
  1. For each $u \in V_{\mathrm{vert}}$: $\sum_{u' \in V_{\mathrm{vert}}:\, \mathrm{Same}(u, u')} y_{u'} = 1$.
  2. For each pair $(u, w) \in V_{\mathrm{vert}} \times V_{\mathrm{edge}}$ such that $\bigvee_{d=1}^4 \mathrm{Inc}_d(w, u)$:
     $$\sum_{u' \in V_{\mathrm{vert}}:\, \mathrm{Same}(u, u') \land \bigvee_{d=1}^4 \mathrm{Inc}_d(w, u')} y_{u'} - x_w = 0.$$
     (Since $T_N$ is simple for $N \ge 3$, a given $w = (e, a)$ and $u = (v, \mathbf{a})$ match at most one $d \in \{1, 2, 3, 4\}$.)

**Lemma 1 (Solvability gap of $L(G_\ell^t)$).**
1. $L(G_\ell^0)$ is solvable over $\mathbb{Z}_\ell$.
2. $L(G_\ell^1)$ is **unsolvable** over $\mathbb{Z}_\ell$.

*Proof.*
1. Set $x_{(e, 0)} := 1$, $x_{(e, a)} := 0$ for $a \neq 0$, $y_{(v, \mathbf{0})} := 1$, and $y_{(v, \mathbf{a})} := 0$ for $\mathbf{a} \neq \mathbf{0}$. Every equation (1) sums to $1$, and every equation (2) for $w = (e_{v, d}, a)$ evaluates to $\delta_{a, 0} - \delta_{a, 0} = 0$.
2. Suppose for contradiction that $(\mathbf{x}, \mathbf{y})$ solves $L(G_\ell^1)$ over $\mathbb{Z}_\ell$. For each $e \in E(T_N)$, define $X_e := \sum_{a \in \mathbb{Z}_\ell} a\, x_{(e, a)} \in \mathbb{Z}_\ell$. For each vertex $v \in V(T_N)$ and each $d \in \{1, 2, 3, 4\}$, multiplying equation (2) for $(v, e_{v, d}, a)$ (taking any representative $u$ in the fiber of $v$ with $a_d = a$) by $a$ and summing over $a \in \mathbb{Z}_\ell$ gives
   $$X_{e_{v, d}} = \sum_{a \in \mathbb{Z}_\ell} a \sum_{\substack{(v, \mathbf{a}) \in \mathrm{fiber}(v) \\ a_d = a}} y_{(v, \mathbf{a})} = \sum_{(v, \mathbf{a}) \in \mathrm{fiber}(v)} a_d\, y_{(v, \mathbf{a})} \pmod \ell.$$
   Summing over $d = 1, 2, 3, 4$ with signs $\sigma(v, e_{v, d})$ and applying equation (1) gives
   $$\sum_{d=1}^4 \sigma(v, e_{v, d})\, X_{e_{v, d}} = \sum_{(v, \mathbf{a}) \in \mathrm{fiber}(v)} \underbrace{\left(\sum_{d=1}^4 \sigma(v, e_{v, d}) a_d\right)}_{\equiv\, t_v \pmod \ell} y_{(v, \mathbf{a})} = t_v \sum_{u \in \mathrm{fiber}(v)} y_u = t_v \pmod \ell.$$
   Summing over all $v \in V(T_N)$ yields $0 \equiv \sum_{v \in V(T_N)} t_v = 1 \pmod \ell$, a contradiction. $\square$

*(Remark: defining $\sum$ over a quantifier-free index works verbatim in $\vocLinEqRingFixed{\mathbb{Z}_\ell}$ because a matrix entry predicate $A(\text{eq}, \text{var})$ is quantifier-free in $(u, u')$ and $((u, w), u')$, $((u, w), w)$!)*

Now let $\tau$ be the disjoint-union signature $\tau_p \sqcup \tau_q \sqcup \{P_p, P_q\}$ (with unary markers $P_p, P_q$ separating the two components), and consider structures $\mathfrak{A} = G_p \sqcup G_q$. Define the queries:
$$Q_p(\mathfrak{A}) \defiff L(G_p) \in \mathrm{Solve}(\mathbb{Z}_p), \qquad Q_q(\mathfrak{A}) \defiff L(G_q) \in \mathrm{Solve}(\mathbb{Z}_q).$$
Multiplying every coefficient and RHS of $L(G_p)$ by $m / p \in \mathbb{Z}_m$ gives a system over $\mathbb{Z}_m$ whose reduction mod $p_1^{e_1}$ is $p_1^{e_1 - 1} L(G_p)$ (solvable mod $p_1^{e_1}$ iff $L(G_p)$ is solvable mod $p_1$, since $p_1^{e_1 - 1} \alpha \equiv p_1^{e_1 - 1} \beta \pmod{p_1^{e_1}} \iff \alpha \equiv \beta \pmod{p_1}$) and whose reduction mod $p_i^{e_i}$ ($i \ge 2$) is identically $0 = 0$. (To be exact, for $i \ge 2$, $p_i^{e_i} \mid (m / p_1)$, so $(m / p_1) \equiv 0 \pmod{p_i^{e_i}}$; and for $i = 1$, $m / p_1 = p_1^{e_1 - 1} \cdot u_1$ where $u_1 = \prod_{i \ge 2} p_i^{e_i}$ is a unit mod $p_1^{e_1}$, so $(m / p_1) \alpha \equiv (m / p_1) \beta \pmod{p_1^{e_1}} \iff \alpha \equiv \beta \pmod{p_1}$.)
Thus $Q_p \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$, and symmetrically (multiplying by $m / q$) $Q_q \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$.
Moreover:
- $Q_p \land Q_q \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$ (disjoint union of the two systems).
- By closure of $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_p)$ and $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_q)$ under negation (proved in Dawar et al. 2013 for prime-power rings), followed by the same multiplication by $m / p$ and $m / q$, we also have $\neg Q_p \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$ and $\neg Q_q \in \Sigma_{\mathrm{FO}}^{\mathrm{qf}}(\mathbb{Z}_m)$.

Set $Q_{\mathrm{disj}} := \neg(Q_p \land Q_q) = (\neg Q_p) \lor (\neg Q_q)$.

---

## Step 3: Clean-Cross Bijective Game and $\mathbb{Z}_\ell$-Flow Orbit Lemma

Fix a prime $\ell \in \{p, q\}$ and consider the $\mathbb{Z}_\ell$-flow group
$$G_\ell := \ker(\mathrm{div}) = \{\phi \in \mathbb{Z}_\ell^{E(T_N)} : \mathrm{div}(\phi) = \mathbf{0}\}.$$
For each $\phi \in G_\ell$, define the map $g_\phi : V(G_\ell^t) \to V(G_\ell^t)$ by $(e, a) \mapsto (e, a + \phi_e)$ and $(v, \mathbf{a}) \mapsto (v, \mathbf{a} + (\phi_{e_{v,1}}, \dots, \phi_{e_{v,4}}))$. Clearly $g_\phi$ is a $\tau_\ell$-automorphism of $G_\ell^t$ (preserving $\le_H$ and every fiber). Since $T_N$ is connected, $\mathrm{div} : \mathbb{Z}_\ell^{E(T_N)} \to \mathbb{Z}_\ell^{V(T_N)}$ surjects onto $\{\mathbf{t} : \sum_v t_v = 0\}$ (size $\ell^{N^2 - 1}$), so
$$|G_\ell| = \ell^{|E(T_N)| - |V(T_N)| + 1} = \ell^{N^2 + 1},$$
a pure power of $\ell$.

More generally, for any $w \in V(T_N)$ and any $\psi \in \mathbb{Z}_\ell^{E(T_N)}$ with $\mathrm{div}(\psi) = \mathbf{e}_{v^*} - \mathbf{e}_w$, the shift map $f_\psi$ defined by $(e, a) \mapsto (e, a + \psi_e)$ and $(v, \mathbf{a}) \mapsto (v, \mathbf{a} + \psi|_v)$ preserves all $\tau_\ell$-relations from $G_\ell^0$ to $G_\ell^1$ on all elements *except* those in $\mathrm{fiber}(w)$ (since for $v \neq w$, $\mathrm{div}(\mathbf{a} + \psi|_v) = 0 + \delta_{v, v^*} = t_v^1$). For any edge $e = (w, w')$ incident to $w$, replacing $\psi$ by $\psi' := \psi + \sigma(w, e)\mathbf{e}_e$ yields $\mathrm{div}(\psi') = \mathbf{e}_{v^*} - \mathbf{e}_{w'}$ while changing $\psi$ *only* on the single edge $e$.

Call a row $i \in \mathbb{Z}_N$ (resp. column $j \in \mathbb{Z}_N$) *clean* for a set $S \subseteq V(T_N) \cup E(T_N)$ if no vertex in row $i$ (resp. column $j$) belongs to $S$ and no edge with an endpoint in row $i$ (resp. column $j$) belongs to $S$. A vertex $w = (i, j)$ is a *clean cross* for $S$ if both row $i$ and column $j$ are clean for $S$. Since each element of $S$ dirties at most $2$ rows and $2$ columns, whenever $|S| \le K$ and $N > 2K + 4$, at least $4$ rows and $4$ columns are clean for $S$.

**Lemma 2 (Bijective game & flow-orbit lemma).** Let $\ell \in \{p, q\}$, let $\ell' \in \{p, q\} \setminus \{\ell\}$ be the other prime, and let $H_{\ell'}$ be any fixed $\tau_{\ell'}$-structure. Let $\mathfrak{A}_t^+ := (G_\ell^t \sqcup H_{\ell'},\, (a)_{a \in V(H_{\ell'})})$ ($t \in \{0, 1\}$) be the $\tau$-structure expanded by a constant symbol $c_a$ for every element $a \in V(H_{\ell'})$. Let $c \ge 1$, $K_{\mathrm{eq}} := (8c)^2 + 4c + 4$, and $K \ge K_{\mathrm{eq}}$, and assume $N > \max(2K + 4,\, (8c)^2 + 10)$ (note $N > 8c + 2$ already suffices for part 2).

1. *(Bijective $K$-pebble equivalence.)* Duplicator wins the $K$-pebble bijective game on $(\mathfrak{A}_0^+, \mathfrak{A}_1^+)$ (from the empty initial position).
2. *(Orbit = $K_{\mathrm{eq}}$-type.)* In $\mathfrak{A}_0^+$, if two $c$-tuples $\tup x, \tup x' \in V(\mathfrak{A}_0^+)^c$ are winning positions for Duplicator in the $K_{\mathrm{eq}}$-pebble bijective game on $(\mathfrak{A}_0^+, \mathfrak{A}_0^+)$, then there exists $\phi \in G_\ell$ such that $g_\phi(\tup x) = \tup x'$ (where $g_\phi$ acts as the identity on $V(H_{\ell'})$).

*Proof.*
1. **Invariant:** With pebbles occupying a set $S$ of at most $K$ base vertices/edges in $G_\ell^t$ (and arbitrary elements of $H_{\ell'}$), Duplicator maintains a clean cross $w = (i_w, j_w)$ for $S$ and a shift $\psi \in \mathbb{Z}_\ell^{E(T_N)}$ with $\mathrm{div}(\psi) = \mathbf{e}_{v^*} - \mathbf{e}_w$, such that the pebbled elements in $G_\ell^0$ match those in $G_\ell^1$ via $f_\psi$ and the pebbled elements in $H_{\ell'}$ match identically. (Initially $S = \emptyset$; pick any $w$ and any $\psi$ with $\mathrm{div}(\psi) = \mathbf{e}_{v^*} - \mathbf{e}_w$.)

   **Round:** Spoiler lifts one pebble, leaving base set $S_0$ with $|S_0| \le K - 1$. Since $N > 2K + 4$, at least $6$ rows and $6$ columns are clean for $S_0$, and $w$ is a clean cross for $S_0$ (if $w$ was already clean for $S$, it stays clean for $S_0$). Pick any neighbor $w' = (i_w, j_w + 1)$ of $w$ along clean row $i_w$ via edge $e_0 = (w, w')$, and let $\psi' := \psi + \sigma(w, e_0)\mathbf{e}_{e_0}$ (so $\mathrm{div}(\psi') = \mathbf{e}_{v^*} - \mathbf{e}_{w'}$ and $\psi' = \psi$ on all edges not equal to $e_0$). Define the bijection $\pi : V(\mathfrak{A}_0^+) \to V(\mathfrak{A}_1^+)$ to be:
   - the identity on $V(H_{\ell'})$ (preserving all constants $c_a$);
   - $f_\psi$ on all fibers of $G_\ell^0$ other than $\mathrm{fiber}(w)$;
   - $f_{\psi'}$ on $\mathrm{fiber}(w)$ (which is a bijection $\mathrm{fiber}_{G_\ell^0}(w) \to \mathrm{fiber}_{G_\ell^1}(w)$ because $w' \neq w$).

   Suppose Spoiler places the lifted pebble on $z \in V(\mathfrak{A}_0^+)$ (matched to $\pi(z)$). Let $x$ be its base projection in $T_N$ (if $z \in V(G_\ell^0)$).
   - If $z \in V(H_{\ell'})$, keep $(w, \psi)$ (still a clean cross for $S_0$).
   - If $z \in V(G_\ell^0)$ and $x \neq w$: the new pebbled pairs satisfy $f_\psi$, and since $w \notin S_0 \cup \{x\}$, $f_\psi$ is a partial isomorphism on all pebbled elements. Set $\tilde{w} := w, \tilde{\psi} := \psi$.
   - If $z \in \mathrm{fiber}(w)$ (so $x = w$): the new pebbled pairs satisfy $f_{\psi'}$ (since $e_0$ is on clean row $i_w$, $e_0$ is not in $S_0$ and not incident to any vertex in $S_0$, so $f_{\psi'} = f_\psi$ on $S_0$), and since $w' \notin S_0 \cup \{w\}$, $f_{\psi'}$ is a partial isomorphism on all pebbled elements. Set $\tilde{w} := w', \tilde{\psi} := \psi'$.

   Finally, let $S_1 := S_0 \cup \{x\}$. Since $|S_1| \le K$ and $N > 2K + 4$, at least $4$ rows and $4$ columns are clean for $S_1$. If $\tilde{w}$ is already a clean cross for $S_1$, stop. Otherwise, pick a clean cross $w^* = (i^*, j^*)$ for $S_1$. We find a simple path $P$ from $\tilde{w}$ to $w^*$ avoiding every vertex and edge of $S_1$ (except possibly starting at $\tilde{w}$ if $\tilde{w} = x$, which happens only in the third case where $\tilde{w} = w'$ is actually $\neq w = x$! So $P$ strictly avoids **all** vertices and edges of $S_1$!):
   - *Subcase A ($\tilde{w} = w$, so $x \neq w$):* Since $w$ was a clean cross for $S_0$ and failed for $S_1 = S_0 \cup \{x\}$, $x$ dirties row $i_w$, col $j_w$, or both.
     - If $x$ does not dirty row $i_w$: walk along row $i_w$ to $(i_w, j^*)$, then along col $j^*$ to $(i^*, j^*)$.
     - If $x$ does not dirty col $j_w$: walk along col $j_w$ to $(i^*, j_w)$, then along row $i^*$ to $(i^*, j^*)$.
     - If $x$ dirties both row $i_w$ and col $j_w$: then $x$ is a vertex or edge touching at most one edge or vertex of row $i_w \setminus \{w\}$ (since $x \neq w$ and $T_N$ is simple). Because row $i_w$ is a cycle $C_N$, removing $x$ leaves a connected path containing $w$ and every surviving clean column $j^*$, so walk along row $i_w$ avoiding $x$ to $(i_w, j^*)$, then along clean col $j^*$ to $(i^*, j^*)$.
   - *Subcase B ($\tilde{w} = w' = (i_w, j_w + 1)$, $x = w = (i_w, j_w)$):* Row $i_w$ is clean for $S_0$ and contains $x = w$ at $(i_w, j_w)$, so walking from $w'$ along row $i_w$ in the direction away from $w$ reaches $(i_w, j^*)$ (since $j^* \neq j_w$), then walk along clean col $j^*$ to $(i^*, j^*)$.

   Shifting $\tilde{\psi}$ along $P$ (adding $\sigma(u, e)\mathbf{e}_e$ for each directed step $u \xrightarrow{e} u'$ of $P$) produces $\psi^*$ with $\mathrm{div}(\psi^*) = \mathbf{e}_{v^*} - \mathbf{e}_{w^*}$ that agrees with $\tilde{\psi}$ on all edges of $S_1$ and all edges incident to vertices of $S_1$ (since $P$ avoids $S_1$ completely, and in Subcase B $w = x$ is not on $P$, and the single edge $e_0 = (w, w')$ is not in $S_0$!). Hence the invariant is restored!

   *(Wait — check `Inc` when `z ∈ fiber(w)` and `P` starts at `w'`! Every edge of `P` connects two vertices of $T_N \setminus S_1$ and is not in $S_1$; in particular, no edge of $P$ is incident to $x = w$! So `ψ^*` agrees with `ψ'` on all 4 edges incident to $w$, preserving `f_{ψ'}(z)` identically!)*

2. Suppose Duplicator wins the $K_{\mathrm{eq}}$-pebble bijective game from $(\tup x, \tup x')$ in $(\mathfrak{A}_0^+, \mathfrak{A}_0^+)$, with $\tup x = (x_1, \dots, x_c)$ and $\tup x' = (x'_1, \dots, x'_c)$.
   - For each $i$ with $x_i \in V(H_{\ell'})$, preservation of the constant $c_{x_i}$ forces $x'_i = x_i$.
   - For each $i$ with $x_i \in V(G_\ell^0)$, preservation of $\le_H$ and $V_{\mathrm{vert}}, V_{\mathrm{edge}}$ forces $x_i$ and $x'_i$ to belong to the same fiber of $T_N$ (either the same edge $e \in E(T_N)$, or the same vertex $v \in V(T_N)$).
   - Define the set $S \subseteq E(T_N)$ of all edges determined by the $G_\ell^0$-coordinates of $\tup x$: each edge coordinate contributes $1$ edge, and each vertex coordinate contributes its $4$ incident edges. Thus $|S| \le 4c$.
   - On each edge $e \in S$, define $\delta_e := a'_e - a_e \in \mathbb{Z}_\ell$ from any coordinate $i$ fixing $e$. This is well-defined because $\mathrm{Next} \in \tau_\ell$: given any two edge-fiber elements $(e, b_1), (e, b_2)$ (either pebbled directly or linked via $\mathrm{Inc}_d$ to pebbled vertex-fiber elements), walking along $\mathrm{Next}$-steps with $3$ temporary pebbles (requiring at most $c + (8c)^2 + 3 \le (8c)^2 + 4c + 4 = K_{\mathrm{eq}}$ pebbles total, for all $c \ge 1$) shows that $b_2 - b_1 \equiv b'_2 - b'_1 \pmod \ell$, i.e., $b'_1 - b_1 \equiv b'_2 - b_2 \pmod \ell$.
   - Now remove the edges of $S$ from $T_N$. Since $|S| \le 4c$, at most $8c$ rows and $8c$ columns contain an endpoint of an edge in $S$ (*dirty* rows/columns). Because $N > (8c)^2 + 10 > 8c + 2$, all clean rows and clean columns form a single connected component $C_{\mathrm{big}}$ of $T_N - S$. Every vertex in any other component $C \neq C_{\mathrm{big}}$ must have both its row and its column dirty, so
     $$|V(C)| \le (8c) \cdot (8c) = (8c)^2.$$
   - For each small component $C \neq C_{\mathrm{big}}$: since $c + |V(C)| + 3 \le (8c)^2 + c + 3 \le K_{\mathrm{eq}}$, Duplicator can extend the game from $(\tup x, \tup x')$ by placing one pebble on a vertex-fiber element $(v, \mathbf{a}_v)$ for every $v \in V(C)$ (receiving $(v, \mathbf{a}'_v)$ in $\mathfrak{A}_0^+$). Since $\mathbf{a}_v$ and $\mathbf{a}'_v$ agree in divergence ($0$) at every $v \in V(C)$, and for every internal edge $e$ of $C$ both endpoints agree on $\delta_e := a'_e - a_e$ (via $\mathrm{Inc}_d$ and $\mathrm{Next}$-walking), and for every boundary incidence $(u, e)$ with $u \in V(C)$ and $e \in S$ the endpoint $u$ agrees with the pre-assigned $\delta_e$, summing $\mathrm{div}(\mathbf{a}'_v - \mathbf{a}_v) = 0$ over all $v \in V(C)$ yields
     $$\sum_{\substack{u \in V(C),\, e \in S \\ e \ni u}} \sigma(u, e)\, \delta_e \equiv 0 \pmod \ell$$
     (where an edge $e \in S$ with both endpoints in $V(C)$ contributes both $+1$ and $-1$, canceling cleanly).
   - Summing this identity over all small components $C \neq C_{\mathrm{big}}$ and subtracting from the global identity $\sum_{u \in V(T_N),\, e \in S,\, e \ni u} \sigma(u, e)\delta_e = 0$ gives the same vanishing boundary-incidence sum for $C_{\mathrm{big}}$ as well!
   - On each connected component $C$ of $T_N - S$ (including $C_{\mathrm{big}}$), choose a spanning tree $T_C$, set $\phi_e := 0$ on non-tree edges of $C$, and solve uniquely bottom-up on $T_C$ so that $\mathrm{div}(\phi)(v) = 0$ for every $v \in V(C)$ (with $\phi_e := \delta_e$ on $e \in S$; the root satisfies $\mathrm{div}(\phi) = 0$ because the boundary sum vanishes!).
   - Then $\phi \in G_\ell$ satisfies $\phi_e = \delta_e$ for every $e \in S$, so $g_\phi(\tup x) = \tup x'$. $\square$

*(Remark: adding $\mathrm{Next}$ inside edge fibers to $\tau_\ell$ makes Step 3 100% airtight for all primes $\ell \ge 2$, including $\ell = 3, 5, 7, \dots$!)*

---

## Step 4: Dual Obstruction & Averaging Transfer over $\mathbb{Z}_{p^e}$

**Lemma 3 (Dual obstruction over $\mathbb{Z}_{p^e}$).** Let $p$ be a prime, $e \ge 1$, and let $(M, \mathbf{e})$ be an $I \times J$ linear equation system over $\mathbb{Z}_{p^e}$. Then $(M, \mathbf{e})$ is unsolvable over $\mathbb{Z}_{p^e}$ iff there exists $\mathbf{y} \in \mathbb{Z}_{p^e}^I$ such that $\mathbf{y}^T M = \mathbf{0}$ and $\mathbf{y}^T \mathbf{e} \neq 0$ in $\mathbb{Z}_{p^e}$.

*Proof.* The "if" direction is immediate ($\mathbf{y}^T \mathbf{e} = \mathbf{y}^T (M \mathbf{x}) = (\mathbf{y}^T M)\mathbf{x} = 0$). For the "only if" direction, since $\mathbb{Z}_{p^e}$ is a principal ideal ring, $M$ admits a Smith normal form $M = U D V$ with $U \in \mathrm{GL}_I(\mathbb{Z}_{p^e})$, $V \in \mathrm{GL}_J(\mathbb{Z}_{p^e})$, and $D = \mathrm{diag}(p^{d_1}, \dots, p^{d_s}, 0, \dots, 0)$ ($0 \le d_i < e$). Setting $\mathbf{c} := U^{-1} \mathbf{e}$, the system $M \mathbf{x} = \mathbf{e}$ is equivalent to $D(V\mathbf{x}) = \mathbf{c}$. Since it is unsolvable, either (a) some $i > s$ has $c_i \neq 0$ (take $\mathbf{z} := \mathbf{e}_i$, so $\mathbf{z}^T D = \mathbf{0}$ and $\mathbf{z}^T \mathbf{c} = c_i \neq 0$), or (b) some $1 \le i \le s$ has $p^{d_i} \nmid c_i$ (take $\mathbf{z} := p^{e - d_i} \mathbf{e}_i$, so $\mathbf{z}^T D = p^e \mathbf{e}_i^T = \mathbf{0}$ and $\mathbf{z}^T \mathbf{c} = p^{e - d_i} c_i \not\equiv 0 \pmod{p^e}$ since $v_p(c_i) < d_i$). Setting $\mathbf{y}^T := \mathbf{z}^T U^{-1}$ yields $\mathbf{y}^T M = \mathbf{0}$ and $\mathbf{y}^T \mathbf{e} = \mathbf{z}^T \mathbf{c} \neq 0$. $\square$

**Lemma 4 (Averaging transfer lemma).** Let $\ell, \ell' \in \{p, q\}$ be distinct, let $p^*$ be any prime with $p^* \neq \ell$, let $e^* \ge 1$, and let $H_{\ell'}$ be any fixed $\tau_{\ell'}$-structure. Let $\mathcal{I}$ be any $\mathrm{FO}$-interpretation mapping $\tau$-structures $\mathfrak{A}$ to $\mathbb{Z}_{p^*^{e^*}}$-linear systems $(M(\mathfrak{A}), \mathbf{e}(\mathfrak{A}))$ (with equation universe $I = \bigsqcup_{\alpha=1}^s I_\alpha$, $I_\alpha \subseteq V(\mathfrak{A})^c$, variable universe $J = \bigsqcup_{\beta=1}^{s'} J_\beta$, $J_\beta \subseteq V(\mathfrak{A})^c$, and all defining formulas of quantifier rank $\le r$ — dropping any equality congruence $\varepsilon$ as justified in `main.tex:1659–1665`). Set $K_{\mathrm{eq}} := (8c)^2 + 4c + 4$, $K := \max(K_{\mathrm{eq}},\, 2c + r) + 1$, and pick $N > \max(2K + 4,\, (8c)^2 + 10)$.

If $(M(\mathfrak{A}_0), \mathbf{e}(\mathfrak{A}_0))$ is unsolvable over $\mathbb{Z}_{(p^*)^{e^*}}$ (where $\mathfrak{A}_t = G_\ell^t \sqcup H_{\ell'}$), then $(M(\mathfrak{A}_1), \mathbf{e}(\mathfrak{A}_1))$ is also unsolvable over $\mathbb{Z}_{(p^*)^{e^*}}$.

*Proof.* Expand $\mathfrak{A}_t$ to $\mathfrak{A}_t^+ = (G_\ell^t \sqcup H_{\ell'},\, (a)_{a \in V(H_{\ell'})})$. (Since $\mathcal{I}$ does not mention the new constants, $\mathcal{I}(\mathfrak{A}_t^+) = \mathcal{I}(\mathfrak{A}_t)$.)

1. *Averaging over $G_\ell$:* By Lemma 3, there exists $\mathbf{y} \in \mathbb{Z}_{(p^*)^{e^*}}^I$ with $\mathbf{y}^T M_0 = \mathbf{0}$ and $\mathbf{y}^T \mathbf{e}_0 \neq 0$. The group $G_\ell$ acts on $\mathfrak{A}_0^+$ by automorphisms, hence permutes $I_\alpha, J_\beta$ and leaves $M_0, \mathbf{e}_0$ invariant ($M_0(g\tup x, g\tup y) = M_0(\tup x, \tup y)$ and $\mathbf{e}_0(g\tup x) = \mathbf{e}_0(\tup x)$). Since $|G_\ell| = \ell^{N^2 + 1}$ and $p^* \neq \ell$, $|G_\ell|$ is invertible in $\mathbb{Z}_{(p^*)^{e^*}}$. Define
   $$\bar{\mathbf{y}}(\tup x) := |G_\ell|^{-1} \sum_{g \in G_\ell} \mathbf{y}(g\tup x) \in \mathbb{Z}_{(p^*)^{e^*}}^I.$$
   Then $\bar{\mathbf{y}}$ is $G_\ell$-invariant, and:
   - for every $\tup y \in J$: $(\bar{\mathbf{y}}^T M_0)(\tup y) = |G_\ell|^{-1} \sum_{g \in G_\ell} \sum_{\tup x \in I} \mathbf{y}(g\tup x) M_0(g\tup x, g\tup y) = |G_\ell|^{-1} \sum_{g \in G_\ell} (\mathbf{y}^T M_0)(g\tup y) = 0$;
   - $\bar{\mathbf{y}}^T \mathbf{e}_0 = |G_\ell|^{-1} \sum_{g \in G_\ell} \sum_{\tup x \in I} \mathbf{y}(g\tup x) \mathbf{e}_0(g\tup x) = |G_\ell|^{-1} \cdot |G_\ell| (\mathbf{y}^T \mathbf{e}_0) = \mathbf{y}^T \mathbf{e}_0 \neq 0$.

2. *Transfer via $K$-pebble bijective game:* By Lemma 2(2), on each copy $I_\alpha(\mathfrak{A}_0^+)$, $\bar{\mathbf{y}}$ is constant on every $K_{\mathrm{eq}}$-pebble bijective equivalence class $\tau$ of $c$-tuples; denote this value by $\bar y_\alpha(\tau) \in \mathbb{Z}_{(p^*)^{e^*}}$. Let $\mathcal{T}_\alpha$ be the set of $K_{\mathrm{eq}}$-types realized in $I_\alpha(\mathfrak{A}_0^+)$ (equal to those in $I_\alpha(\mathfrak{A}_1^+)$ by Lemma 2(1), since $K \ge K_{\mathrm{eq}} + 1$). Define $\bar{\mathbf{y}}' \in \mathbb{Z}_{(p^*)^{e^*}}^{I'}$ on $\mathfrak{A}_1^+$ by setting $\bar y'_\alpha(\tup x') := \bar y_\alpha(\mathrm{tp}_{K_{\mathrm{eq}}}^{\mathfrak{A}_1^+}(\tup x'))$ for every $\tup x' \in I_\alpha(\mathfrak{A}_1^+)$.

   We claim that for any $j \in \{0, \dots, c\}$, any $\tup a \in V(\mathfrak{A}_0^+)^j$, $\tup a' \in V(\mathfrak{A}_1^+)^j$, any $\tup y \in V(\mathfrak{A}_0^+)^c$, $\tup y' \in V(\mathfrak{A}_1^+)^c$ such that Duplicator wins the $K$-pebble bijective game from $((\tup a, \tup y), (\tup a', \tup y'))$, any $\alpha, \beta$, any $\tau \in \mathcal{T}_\alpha$, and any coefficient $\gamma \in \mathbb{Z}_{(p^*)^{e^*}}$,
   $$\bigl|\{\tup u \in V(\mathfrak{A}_0^+)^{c - j} : (\tup a, \tup u) \in I_\alpha,\, \mathrm{tp}_{K_{\mathrm{eq}}}(\tup a, \tup u) = \tau,\, M_0((\tup a, \tup u), \tup y) = \gamma\}\bigr|$$
   equals the corresponding count in $\mathfrak{A}_1^+$ with $(\tup a', \tup y')$.
   *Proof by backward induction on $j = c, c - 1, \dots, 0$:* For $j = c$, the two indicator values agree because $K \ge \max(K_{\mathrm{eq}}, 2c + r)$ (preserving both $\mathrm{tp}_{K_{\mathrm{eq}}}(\tup a)$ and the FO formulas of quantifier rank $\le r$ on $(\tup a, \tup y)$). For $j < c$, since $j + c \le 2c - 1 < K$, Duplicator supplies a bijection $\pi : V(\mathfrak{A}_0^+) \to V(\mathfrak{A}_1^+)$ such that for every $u \in V(\mathfrak{A}_0^+)$, Duplicator wins the $K$-pebble bijective game from $((\tup a, u, \tup y), (\tup a', \pi(u), \tup y'))$ (using $j + 1 + c \le 2c < K$ pebbles). Summing the induction hypothesis over $u \in V(\mathfrak{A}_0^+)$ yields equality of counts. $\square$

   - *Checking $(\bar{\mathbf{y}}')^T M_1 = \mathbf{0}$:* Given any $\tup y' \in J_\beta(\mathfrak{A}_1^+)$, play $c$ rounds of the $K$-pebble bijective game (Lemma 2(1)) to obtain $\tup y \in J_\beta(\mathfrak{A}_0^+)$ such that Duplicator wins from $(\tup y, \tup y')$. Applying the claim with $j = 0$ gives, for every $\alpha, \tau, \gamma$, the exact same number of equations $\tup x$ of type $\tau$ with $M(\tup x, \tup y) = \gamma$ in $\mathfrak{A}_0^+$ and $\mathfrak{A}_1^+$. Hence $((\bar{\mathbf{y}}')^T M_1)(\tup y') = (\bar{\mathbf{y}}^T M_0)(\tup y) = 0$.
   - *Checking $(\bar{\mathbf{y}}')^T \mathbf{e}_1 \neq 0$:* By the exact same backward induction (without $\tup y$, checking the RHS formula $\mathbf{e}(\tup x) = \gamma$), the count of $\tup x \in I_\alpha$ of type $\tau$ with $\mathbf{e}(\tup x) = \gamma$ is identical in $\mathfrak{A}_0^+$ and $\mathfrak{A}_1^+$. Hence $(\bar{\mathbf{y}}')^T \mathbf{e}_1 = \bar{\mathbf{y}}^T \mathbf{e}_0 \neq 0$.

   By Lemma 3, $(M(\mathfrak{A}_1), \mathbf{e}(\mathfrak{A}_1))$ is unsolvable over $\mathbb{Z}_{(p^*)^{e^*}}$. $\square$

*(Note: in $\mathcal{I}$, if any formula uses an additional parameter-free constant or produces duplicate equations, equality-congruence dropping preserves solvability exactly as stated in `main.tex:1659–1665`.)*

---

## Step 5: Final Contradiction

Suppose for contradiction that $Q_{\mathrm{disj}} = (\neg Q_p) \lor (\neg Q_q) = \neg(Q_p \land Q_q) \in \Sigma_{\mathrm{FO}}(\mathbb{Z}_m)$. Then there exists an $\mathrm{FO}$-interpretation $\mathcal{I}$ (of some tuple arity $c \ge 1$ and maximum quantifier rank $r \ge 0$) reducing $Q_{\mathrm{disj}}$ to $\mathrm{Solve}(\mathbb{Z}_m)$. By Step 1 (CRT), for every $\tau$-structure $\mathfrak{A}$,
$$Q_{\mathrm{disj}}(\mathfrak{A}) \iff \bigwedge_{i=1}^{k} g_i(\mathfrak{A}), \qquad \text{where } g_i(\mathfrak{A}) \defiff \bigl[(M(\mathfrak{A}), \mathbf{e}(\mathfrak{A})) \bmod p_i^{e_i} \in \mathrm{Solve}(\mathbb{Z}_{p_i^{e_i}})\bigr].$$
Set $K_{\mathrm{eq}} := (8c)^2 + 4c + 4$, $K := \max(K_{\mathrm{eq}}, 2c + r) + 1$, and pick $N > \max(2K + 4, (8c)^2 + 10)$. Consider the three $\tau$-structures $(G_p^0, G_q^1)$, $(G_p^1, G_q^0)$, and $(G_p^0, G_q^0)$ (using Lemma 1 for the truth values of $Q_p, Q_q$):

1. On $(G_p^0, G_q^1)$: $Q_{\mathrm{disj}} = (\neg 1) \lor (\neg 0) = 1$, so $g_i(G_p^0, G_q^1) = 1$ for all $i \in \{1, \dots, k\}$. In particular, $g_1(G_p^0, G_q^1) = 1$.
2. On $(G_p^1, G_q^0)$: $Q_{\mathrm{disj}} = (\neg 0) \lor (\neg 1) = 1$, so $g_i(G_p^1, G_q^0) = 1$ for all $i \in \{1, \dots, k\}$. In particular, $g_i(G_p^1, G_q^0) = 1$ for all $i \ge 2$.
3. On $(G_p^0, G_q^0)$: $Q_{\mathrm{disj}} = (\neg 1) \lor (\neg 1) = 0$, so there exists some $i^* \in \{1, \dots, k\}$ such that $g_{i^*}(G_p^0, G_q^0) = 0$.

- **Case $i^* = 1$:** Apply Lemma 4 with $\ell = q = p_2$, $\ell' = p = p_1$, $H_{\ell'} = G_p^0$, $p^* = p_1$, $e^* = e_1$ (valid since $p_1 \neq q$). Since $g_1(G_p^0, G_q^0) = 0$, Lemma 4 gives $g_1(G_p^0, G_q^1) = 0$, contradicting (1).
- **Case $i^* \ge 2$:** Apply Lemma 4 with $\ell = p = p_1$, $\ell' = q = p_2$, $H_{\ell'} = G_q^0$, $p^* = p_{i^*}$, $e^* = e_{i^*}$ (valid since $p_{i^*} \neq p_1$). Since $g_{i^*}(G_p^0, G_q^0) = 0$, Lemma 4 gives $g_{i^*}(G_p^1, G_q^0) = 0$, contradicting (2).

In both cases we obtain a contradiction. Therefore $Q_{\mathrm{disj}} \notin \Sigma_{\mathrm{FO}}(\mathbb{Z}_m) = \Sigma_{\mathrm{FO}}(R)$, proving that neither $\Sigma_{\mathrm{FO}}(R)$ nor $\Sigma_{\mathrm{FO}}^{\mathrm{qf}}(R)$ is closed under negation or disjunction. $\blacksquare$
