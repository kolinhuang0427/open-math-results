# Proof: $\mathsf{\Sigma_2^p}$-Hardness of Approximating `GENERALIZED NODE DELETION` (`phcom [*GT10]`)

## 1. Problem Definition and External Starting Point

**`GENERALIZED NODE DELETION` (`phcom [*GT10]`, Rutenburg 1986; Schaefer–Umans 2002/2008, p. 11).**
Given finite simple undirected graphs $F = (V(F), E(F))$ and $G = (V(G), E(G))$, define
$$\mathrm{OPT}(F, G) \;:=\; \min\bigl\{ |S| : S \subseteq V(F) \text{ such that } F - S \text{ contains no subgraph isomorphic to } G \bigr\},$$
where $F - S$ denotes the induced subgraph $F[V(F) \setminus S]$. (When $F$ already contains no subgraph isomorphic to $G$, $S = \emptyset$ is valid and $\mathrm{OPT}(F, G) = 0$.) The decision problem asks whether $\mathrm{OPT}(F, G) \le k$. Note that when $G = K_r$ is the complete graph on $r$ vertices, $F - S$ contains no subgraph isomorphic to $K_r$ if and only if $S$ intersects every $r$-clique (i.e., $r$-element subset of pairwise adjacent vertices) of $F$.

For a multiplicative factor $\alpha \ge 1$, a polynomial-time algorithm *$\alpha$-approximates* `GENERALIZED NODE DELETION` if on every instance $(F, G)$ it outputs a value $A$ satisfying $\mathrm{OPT}(F, G) \le A \le \alpha \cdot \mathrm{OPT}(F, G)$ (Convention 1) or $\mathrm{OPT}(F, G)/\alpha \le A \le \mathrm{OPT}(F, G)$ (Convention 2). The *promise gap problem* $\mathrm{GapGND}_\alpha$ asks, given $(F, G, k)$ with the promise that either $\mathrm{OPT}(F, G) \le k$ (YES) or $\mathrm{OPT}(F, G) > \alpha \cdot k$ (NO), to decide which holds.

**Co-nondeterministic circuits and `MONOTONE MINIMUM WEIGHT WORD` (`phcom [*L3]`).**
Let $C : \{0, 1\}^m \times \{0, 1\}^\ell \to \{0, 1\}$ be a Boolean circuit, represented as a finite directed acyclic graph (DAG) whose sources are labeled by input variables $x_1, \dots, x_m, y_1, \dots, y_\ell$ (treating any Boolean constants $0, 1$ as nullary gates with $\mathrm{in}(t) = \emptyset$), and whose internal nodes (gates) $t = 1, \dots, g$ are listed in topological order with $g$ as the unique output gate. Each gate $t$ has a set $\mathrm{in}(t)$ of distinct incoming wires with $|\mathrm{in}(t)| \le 2$ (allowing repeated edges from the same wire to collapse into one element of $\mathrm{in}(t)$), an output wire $z_t$, and computes a specified Boolean function $f_t : \{0, 1\}^{\mathrm{in}(t)} \to \{0, 1\}$. (If the circuit output is an input wire directly, attach one identity gate so that $g \ge 1$.) Write $W := \{x_1, \dots, x_m\} \cup \{y_1, \dots, y_\ell\} \cup \{z_1, \dots, z_g\}$ for the set of all wires, and $s := m + g$.

The co-nondeterministic language accepted by $C$ is
$$L(C) \;:=\; \bigl\{ x \in \{0, 1\}^m : \forall\, y \in \{0, 1\}^\ell,\; C(x, y) = 1 \bigr\}.$$
We say $L(C)$ is *nonempty and monotone* if $L(C) \neq \emptyset$ and whenever $x \in L(C)$ and $x' \in \{0, 1\}^m$ satisfies $x' \succeq x$ (meaning $x'_i \ge x_i$ for all $i \in [m]$), we also have $x' \in L(C)$. Notice that $C$ itself need not be monotone as a Boolean function. Let $|x| := \sum_{i=1}^m x_i$ be the Hamming weight of $x$, and define
$$\mathrm{OPT}_{\mathrm{MMWW}}(C) \;:=\; \min_{x \in L(C)} |x|.$$
Since $L(C)$ is nonempty and monotone, choosing any $x_0 \in L(C)$ yields $1^m \succeq x_0$, hence $1^m \in L(C)$, so $0 \le \mathrm{OPT}_{\mathrm{MMWW}}(C) \le m$.

We invoke the following known hardness-of-approximation theorem (Umans, *FOCS 1999*, pp. 465–474; Ta-Shma–Umans–Zuckerman, *STOC 2001*, pp. 143–152; quoted verbatim in `arXiv:2211.02257`, Theorem 3, and in `phcom.pdf`, `[*L3]`, p. 3):

> **Theorem A (`Gapped-MMWW`, Ta-Shma–Umans–Zuckerman 2001; `arXiv:2211.02257`, Theorem 3).** *For every constant $\varepsilon > 0$, given a co-nondeterministic Boolean circuit $C : \{0, 1\}^n \times \{0, 1\}^n \to \{0, 1\}$ (of polynomial size, with fan-in $\le 2$) accepting a nonempty monotone set $L(C)$ and an integer $k \in \mathbb{N}$, it is $\mathsf{\Sigma_2^p}$-hard (under deterministic polynomial-time many-one reductions) to distinguish between:*
> - **YES:** $\mathrm{OPT}_{\mathrm{MMWW}}(C) \le k$;
> - **NO:** $\mathrm{OPT}_{\mathrm{MMWW}}(C) > k \cdot n^{1-\varepsilon}$.

*(Note: in `Gapped-MMWW` one has $k \ge 1$, since checking $\mathrm{OPT}_{\mathrm{MMWW}}(C) = 0$ is equivalent to $\forall y,\, C(0^n, y) = 1$, which lies in $\mathsf{coNP}$. Even if $k = 0$ occurs, YES gives $\mathrm{OPT} = 0$ and NO gives $\mathrm{OPT} \ge 1$, which are still separated by every multiplicative factor $c \ge 1$ under both conventions.)*

---

## 2. Exact Value-Preserving Reduction

**Lemma 1 (Exact Reduction).** *There is a deterministic polynomial-time algorithm that takes any co-nondeterministic circuit $C : \{0, 1\}^m \times \{0, 1\}^\ell \to \{0, 1\}$ ($m \ge 1$, $g \ge 1$, fan-in $\le 2$) accepting a nonempty monotone set $L(C)$ and outputs a finite simple connected undirected graph $F'$ of diameter at most $2$ and a positive integer $r' \ge 2$ such that:*
1. $\mathrm{OPT}(F', K_{r'}) = \mathrm{OPT}_{\mathrm{MMWW}}(C)$;
2. $|V(F')| < 4(m + g)^2$ and $r' \le m + g + 1$;
3. *the construction runs in time $O(|V(F')|^2) = O((m + g)^4)$ (polynomial in the encoding size of $C$).*

### Construction

For each gate $t \in [g]$, let $\mathrm{scope}(t) := \mathrm{in}(t) \cup \{z_t\} \subseteq W$. Because $C$ is a DAG and $t$ is an internal gate, $z_t \notin \mathrm{in}(t)$ and $|\mathrm{in}(t)| \le 2$. Define the set of valid local assignments for gate $t$:
- For $t \in [g - 1]$:
  $$A_t \;:=\; \bigl\{ \sigma : \mathrm{scope}(t) \to \{0, 1\} \;\big|\; \sigma(z_t) = f_t\bigl(\sigma|_{\mathrm{in}(t)}\bigr) \bigr\}.$$
- For the output gate $t = g$:
  $$A_g \;:=\; \bigl\{ \sigma : \mathrm{scope}(g) \to \{0, 1\} \;\big|\; \sigma(z_g) = f_g\bigl(\sigma|_{\mathrm{in}(g)}\bigr) = 0 \bigr\}.$$

Clearly $|A_t| = 2^{|\mathrm{in}(t)|} \le 4$ for every $t \in [g - 1]$ (in particular $A_t \neq \emptyset$), and $|A_g| \le 2^{|\mathrm{in}(g)|} \le 4$.

**Degenerate case ($A_g = \emptyset$).** If $A_g = \emptyset$, then $f_g \equiv 1$ identically, so $C(x, y) = 1$ for all $(x, y) \in \{0, 1\}^m \times \{0, 1\}^\ell$. Thus $0^m \in L(C)$ and $\mathrm{OPT}_{\mathrm{MMWW}}(C) = 0$. Output $F' := K_1$ (one vertex, zero edges) and $r' := 2$. Then $F'$ is simple, connected of diameter $0 \le 2$, contains no $K_2$, so $\mathrm{OPT}(F', K_2) = 0 = \mathrm{OPT}_{\mathrm{MMWW}}(C)$, $|V(F')| = 1 < 4(m+g)^2$, and $r' = 2 \le m + g + 1$.

**General case ($A_g \neq \emptyset$).** Set the replication factor $M := m + 1$ and the clique size $r' := m + g + 1$. (Note $r' \ge 3$ since $m \ge 1$ and $g \ge 1$.) Define the vertex set $V(F')$ as a disjoint union of $r'$ nonempty groups:
$$V(F') \;:=\; V_0 \;\sqcup\; \bigsqcup_{i=1}^m V_i \;\sqcup\; \bigsqcup_{t=1}^g V_{m+t},$$
where:
- **Anchor group:** $V_0 := \{z^{(1)}, \dots, z^{(M)}\}$, each vertex carrying the empty partial assignment $\sigma_{z^{(a)}} := \emptyset$ (domain $\emptyset$).
- **Input-$x$ groups** (for each $i \in [m]$):
  $$V_i \;:=\; \{u_i\} \sqcup \{w_{i, 1}, \dots, w_{i, M}\},$$
  where $\sigma_{u_i} : \{x_i\} \to \{0, 1\}$ sets $\sigma_{u_i}(x_i) := 0$, and for every $a \in [M]$, $\sigma_{w_{i, a}} : \{x_i\} \to \{0, 1\}$ sets $\sigma_{w_{i, a}}(x_i) := 1$.
- **Gate groups** (for each $t \in [g]$):
  $$V_{m+t} \;:=\; \bigl\{ (t, \sigma, a) : \sigma \in A_t,\; a \in [M] \bigr\},$$
  where $\sigma_{(t, \sigma, a)} := \sigma$ (domain $\mathrm{scope}(t)$).

Define the undirected edge set $E(F')$ by placing an edge $\{v, v'\} \in E(F')$ for $v \in V_p$ and $v' \in V_q$ if and only if:
1. $p \neq q$, and
2. $\sigma_v$ and $\sigma_{v'}$ agree on every wire in their common domain:
   $$\forall\, w \in \mathrm{dom}(\sigma_v) \cap \mathrm{dom}(\sigma_{v'}),\qquad \sigma_v(w) = \sigma_{v'}(w).$$

*(In particular, every $z^{(a)} \in V_0$ is adjacent to every vertex in $V(F') \setminus V_0$, since $\mathrm{dom}(\sigma_{z^{(a)}}) = \emptyset$; and each $V_p$ for $0 \le p \le m + g$ is an independent set.)*

### Proof of Lemma 1

**Simplicity, connectedness, and diameter.** By rule (1), $F'$ has no self-loops; rule (2) is symmetric and defines a set of unordered pairs, so $F'$ is a simple undirected graph. Since $m \ge 1$ and $M = m + 1 \ge 2$, both $z^{(1)} \in V_0$ and $u_1 \in V_1$ exist. Any vertex in $V(F') \setminus V_0$ is adjacent to $z^{(1)}$, and any vertex in $V_0$ is adjacent to $u_1$ (since $z^{(a)}$ has empty domain). Hence any two vertices in $V(F') \setminus V_0$ have distance $\le 2$ (via $z^{(1)}$), any two vertices in $V_0$ have distance $\le 2$ (via $u_1$), and any vertex in $V_0$ is at distance $1$ from any vertex in $V(F') \setminus V_0$. Thus $F'$ is connected of diameter at most $2$.

**Size and runtime.** Set $s := m + g \ge 2$. Since $m \ge 1$ and $g \ge 1$, we have $M = m + 1 \le s$, $m \le s - 1$, and $|A_t| \le 4$ for all $t \in [g]$. Hence
$$|V(F')| \;=\; M + \sum_{i=1}^m (M + 1) + \sum_{t=1}^g |A_t|\, M \;=\; m + M\Bigl(1 + m + \sum_{t=1}^g |A_t|\Bigr) \;\le\; m + M(1 + m + 4g).$$
Since $1 + m + 4g = 4s - 3m + 1 \le 4s - 2$, we obtain
$$|V(F')| \;\le\; (s - 1) + s(4s - 2) \;=\; 4s^2 - s - 1 \;<\; 4s^2 \;=\; 4(m + g)^2.$$
Also $r' = s + 1 = m + g + 1$. Each gate table $A_t$ has size $\le 4$ and is computed in $O(1)$ evaluations of $f_t$, and checking rule (2) for each vertex pair $\{v, v'\}$ takes $O(1)$ time (since $|\mathrm{dom}(\sigma_v)| \le 3$), so constructing $(F', r')$ takes $O(|V(F')|^2) = O(s^4)$ deterministic time. (Note that any $\ell$ unused $y$-wires do not appear in any gate scope and hence do not affect $|V(F')|$.)

**Claim 1 (Characterization of $r'$-cliques in $F'$).** *For any vertex subset $K \subseteq V(F')$:*
- *(a) If $K$ is an $r'$-clique in $F'$, then $K = \{v_0, v_1, \dots, v_{m+g}\}$ with $v_p \in V_p$ for every $0 \le p \le m + g$. Defining $x' \in \{0, 1\}^m$ by $x'_i := \sigma_{v_i}(x_i)$ (so $x'_i = 0$ iff $v_i = u_i$, and $x'_i = 1$ iff $v_i \in \{w_{i,1}, \dots, w_{i,M}\}$), there exists $y \in \{0, 1\}^\ell$ such that $C(x', y) = 0$.*
- *(b) Conversely, for any $x' \in \{0, 1\}^m$ and $y \in \{0, 1\}^\ell$ with $C(x', y) = 0$, let $\tau : W \to \{0, 1\}$ be the unique wire evaluation of $C$ on $(x', y)$. Then for ANY choice of indices $a_0 \in [M]$, $a_i \in [M]$ (for each $i$ with $x'_i = 1$), and $b_t \in [M]$ (for each $t \in [g]$), setting $v_0 := z^{(a_0)}$, $v_i := u_i$ if $x'_i = 0$ else $v_i := w_{i, a_i}$, and $v_{m+t} := (t, \tau|_{\mathrm{scope}(t)}, b_t)$ yields an $r'$-clique $\{v_0, v_1, \dots, v_{m+g}\}$ in $F'$.*

*Proof of Claim 1.*
(a) Since $V(F') = \bigsqcup_{p=0}^{m+g} V_p$ is a partition into $r' = m + g + 1$ independent sets, no clique can contain two vertices from the same group $V_p$. Hence any $r'$-clique $K$ contains exactly one vertex $v_p \in V_p$ for each $p \in \{0, \dots, m + g\}$. By edge rule (2), for every wire $w \in W$, all vertices $v_p \in K$ with $w \in \mathrm{dom}(\sigma_{v_p})$ assign the exact same bit to $w$ (because $\{v_p, v_q\} \in E(F')$ for $p \neq q$). Therefore there is a well-defined total assignment $\tau : W \to \{0, 1\}$ that agrees with $\sigma_{v_p}$ on $\mathrm{dom}(\sigma_{v_p})$ for every $p$ (setting any wire $y_j$ not appearing in any $\mathrm{scope}(t)$ to $0$). Let $x' := (\tau(x_1), \dots, \tau(x_m))$ and $y := (\tau(y_1), \dots, \tau(y_\ell))$. Since $x_i \in \mathrm{dom}(\sigma_{v_i})$, we have $x'_i = \sigma_{v_i}(x_i)$ for all $i \in [m]$ (even if $x_i$ is unread by all gates). For every gate $t \in [g]$, since $v_{m+t} = (t, \sigma_t, b_t) \in V_{m+t}$ with $\sigma_t \in A_t$, we have $\tau|_{\mathrm{scope}(t)} = \sigma_t \in A_t$, so $\tau(z_t) = f_t(\tau|_{\mathrm{in}(t)})$. Because $1, \dots, g$ is a topological ordering of the DAG $C$, strong induction on $t = 1, \dots, g$ shows that $\tau(z_t)$ equals the true value of gate $t$ when $C$ is evaluated on $(x', y)$. Finally, $\sigma_g \in A_g$ forces $\tau(z_g) = 0$, so $C(x', y) = 0$.

(b) Because $\tau$ is the evaluation of $C(x', y) = 0$, we have $\tau|_{\mathrm{scope}(t)} \in A_t$ for all $t \in [g - 1]$ and $\tau(z_g) = 0$, hence $\tau|_{\mathrm{scope}(g)} \in A_g$. Thus every specified vertex $v_p$ belongs to $V_p$. The $r'$ vertices lie in distinct groups $V_0, \dots, V_{m+g}$, and for every $p$, $\sigma_{v_p} = \tau|_{\mathrm{dom}(\sigma_{v_p})}$ is a restriction of the single global function $\tau$, so any two $\sigma_{v_p}, \sigma_{v_q}$ agree on $\mathrm{dom}(\sigma_{v_p}) \cap \mathrm{dom}(\sigma_{v_q})$. By edge rules (1)–(2), $\{v_0, \dots, v_{m+g}\}$ is an $r'$-clique in $F'$. $\square$

**Proof of $\mathrm{OPT}(F', K_{r'}) \le \mathrm{OPT}_{\mathrm{MMWW}}(C)$.**
Let $x^* \in L(C)$ achieve $|x^*| = \mathrm{OPT}_{\mathrm{MMWW}}(C)$. Set $S^* := \{u_i : i \in [m],\; x^*_i = 1\} \subseteq V(F')$. Then $|S^*| = |x^*| = \mathrm{OPT}_{\mathrm{MMWW}}(C)$. Suppose for contradiction that $F' - S^*$ contains an $r'$-clique $K = \{v_0, \dots, v_{m+g}\}$ (with $v_p \in V_p$). By Claim 1(a), the string $x' \in \{0, 1\}^m$ defined by $x'_i := \sigma_{v_i}(x_i)$ satisfies $C(x', y) = 0$ for some $y \in \{0, 1\}^\ell$, so $x' \notin L(C)$. However, for every $i \in [m]$ with $x^*_i = 1$, we have $u_i \in S^*$, hence $v_i \notin S^*$ forces $v_i \neq u_i$, so $v_i \in \{w_{i,1}, \dots, w_{i,M}\}$ and thus $x'_i = 1$. Therefore $x' \succeq x^*$. Since $x^* \in L(C)$ and $L(C)$ is monotone, $x' \in L(C)$, a contradiction. Hence $F' - S^*$ is $K_{r'}$-free, and $\mathrm{OPT}(F', K_{r'}) \le |S^*| = \mathrm{OPT}_{\mathrm{MMWW}}(C)$.

**Proof of $\mathrm{OPT}(F', K_{r'}) \ge \mathrm{OPT}_{\mathrm{MMWW}}(C)$.**
Let $S \subseteq V(F')$ be a minimum-size vertex set such that $F' - S$ is $K_{r'}$-free. By the upper bound above and $\mathrm{OPT}_{\mathrm{MMWW}}(C) \le m$, we have
$$|S| \;=\; \mathrm{OPT}(F', K_{r'}) \;\le\; \mathrm{OPT}_{\mathrm{MMWW}}(C) \;\le\; m \;<\; m + 1 \;=\; M.$$
Define $x(S) \in \{0, 1\}^m$ by $x(S)_i := 1$ if $u_i \in S$ and $x(S)_i := 0$ if $u_i \notin S$. Note that $|x(S)| = |S \cap \{u_1, \dots, u_m\}| \le |S|$. Suppose for contradiction that $x(S) \notin L(C)$. Then there exists $y \in \{0, 1\}^\ell$ such that $C(x(S), y) = 0$. Let $\tau : W \to \{0, 1\}$ be the unique evaluation of $C$ on $(x(S), y)$. Since $|S| < M$, by the pigeonhole principle:
- there exists $a_0 \in [M]$ such that $z^{(a_0)} \notin S$;
- for every $i \in [m]$ with $x(S)_i = 1$, there exists $a_i \in [M]$ such that $w_{i, a_i} \notin S$ (while for every $i \in [m]$ with $x(S)_i = 0$, we have $u_i \notin S$ by definition of $x(S)$);
- for every $t \in [g]$, there exists $b_t \in [M]$ such that $(t, \tau|_{\mathrm{scope}(t)}, b_t) \notin S$.

By Claim 1(b), these $r'$ vertices belong to $V(F') \setminus S$ and form an $r'$-clique in $F' - S$, contradicting that $F' - S$ is $K_{r'}$-free. Therefore $x(S) \in L(C)$, so
$$\mathrm{OPT}_{\mathrm{MMWW}}(C) \;\le\; |x(S)| \;\le\; |S| \;=\; \mathrm{OPT}(F', K_{r'}).$$
Combining both inequalities gives $\mathrm{OPT}(F', K_{r'}) = \mathrm{OPT}_{\mathrm{MMWW}}(C)$. $\blacksquare$

---

## 3. Main Theorems

**Theorem 1 (Constant-Factor $\mathsf{\Sigma_2^p}$-Hardness for Every $c > 1$).** *For every constant $c > 1$:*
1. *The promise gap problem $\mathrm{GapGND}_c$ is $\mathsf{\Sigma_2^p}$-complete, even when restricted to simple connected undirected host graphs $F$ of diameter at most $2$ and complete target graphs $G = K_r$.*
2. *No polynomial-time algorithm $c$-approximates `GENERALIZED NODE DELETION` (under either Convention 1 or Convention 2), even under the same restrictions, unless $\mathsf{P} = \mathsf{\Sigma_2^p}$ (equivalently, approximating $\mathrm{OPT}(F, K_r)$ within any constant $c > 1$ is $\mathsf{\Sigma_2^p}$-hard).*

*Proof.*
**Membership in $\mathsf{\Sigma_2^p}$.** Given $(F, G, k)$ with $|V(F)| = N$ and $|V(G)| = r$, if $k \ge N$ output YES (delete all vertices). Otherwise,
$$\mathrm{OPT}(F, G) \le k \;\iff\; \exists\, S \subseteq V(F) \text{ with } |S| \le k,\; \forall\, \text{injective } \pi : V(G) \hookrightarrow V(F) \setminus S,\; \exists\, \{u, v\} \in E(G) \text{ with } \{\pi(u), \pi(v)\} \notin E(F).$$
The outer $\exists$ ranges over at most $2^N$ sets (polynomial description size), the $\forall$ ranges over injections of length $O(r \log N)$ (polynomial description size), and the inner check takes polynomial time $O(|E(G)|)$. Hence $\mathrm{GapGND}_c \in \mathsf{\Sigma_2^p}$.

**Hardness.** Fix any constant $c > 1$. Apply Theorem A with $\varepsilon := 1/2$: any language $L \in \mathsf{\Sigma_2^p}$ reduces in deterministic polynomial time to distinguishing YES ($\mathrm{OPT}_{\mathrm{MMWW}}(C) \le k$) from NO ($\mathrm{OPT}_{\mathrm{MMWW}}(C) > k \cdot n^{1/2}$) on instances $(C, k)$ where $C : \{0, 1\}^n \times \{0, 1\}^n \to \{0, 1\}$ accepts a nonempty monotone set.

- If $n < c^2$, solve `MMWW(C, k)` exactly in time $O(2^{2n} \cdot |C|) = O(4^{c^2} \cdot |C|)$ (polynomial time for fixed constant $c$) by enumerating all $(x, y) \in \{0, 1\}^n \times \{0, 1\}^n$. For $\mathrm{GapGND}_c$, emit the fixed YES instance $(K_2, K_2, 1)$ ($\mathrm{OPT} = 1 \le 1$) if $\mathrm{OPT}_{\mathrm{MMWW}}(C) \le k$, or the fixed NO instance $(K_{\lfloor c \rfloor + 2}, K_2, 1)$ ($\mathrm{OPT} = \lfloor c \rfloor + 1 > c \cdot 1$) otherwise. (Both $K_2$ and $K_{\lfloor c \rfloor + 2}$ are simple, connected, diameter $1 \le 2$, with complete target $G = K_2$.) For a $c$-approximation algorithm, simply return the exact YES/NO answer directly.
- If $n \ge c^2$, run Lemma 1 on $C$ (in polynomial time $O((n+g)^4)$) to produce $(F', K_{r'})$, and output $(F', K_{r'}, k)$. Note that $n^{1/2} \ge c$. By Lemma 1:
  - In the YES case, $\mathrm{OPT}(F', K_{r'}) = \mathrm{OPT}_{\mathrm{MMWW}}(C) \le k$.
  - In the NO case, $\mathrm{OPT}(F', K_{r'}) = \mathrm{OPT}_{\mathrm{MMWW}}(C) > k \cdot n^{1/2} \ge c \cdot k$.
  (If $k = 0$, YES gives $\mathrm{OPT} = 0$ and NO gives $\mathrm{OPT} \ge 1 > 0 = c \cdot 0$.)

Thus $(F', K_{r'}, k)$ is a valid polynomial-time many-one reduction to $\mathrm{GapGND}_c$. Moreover, given a polynomial-time $c$-approximation algorithm $A$ on $(F', K_{r'})$:
- Under Convention 1 ($\mathrm{OPT} \le A \le c \cdot \mathrm{OPT}$): YES implies $A \le c \cdot k$, while NO implies $A \ge \mathrm{OPT} > c \cdot k$. Accepting iff $A \le c \cdot k$ decides $L$ in polynomial time.
- Under Convention 2 ($\mathrm{OPT}/c \le A \le \mathrm{OPT}$): YES implies $A \le k$, while NO implies $A \ge \mathrm{OPT}/c > k$. Accepting iff $A \le k$ decides $L$ in polynomial time.

Both imply $\mathsf{P} = \mathsf{\Sigma_2^p}$. $\blacksquare$

---

**Corollary 2 (Polynomial-Factor $\mathsf{\Sigma_2^p}$-Inapproximability).** *Under the circuit-size formulation of `MONOTONE MINIMUM WEIGHT WORD` in `phcom.pdf` (`[*L3]`, p. 3; Umans 1999 [81] and Ta-Shma–Umans–Zuckerman 2001 [78]) — namely, that for every constant $\varepsilon' > 0$ it is $\mathsf{\Sigma_2^p}$-hard to distinguish $\mathrm{OPT}_{\mathrm{MMWW}}(C) \le k$ from $\mathrm{OPT}_{\mathrm{MMWW}}(C) > k \cdot |C|^{1-\varepsilon'}$ (where $|C| \ge m + g$ is the size of $C$) — for every constant $\varepsilon \in (0, 1/2)$, approximating `GENERALIZED NODE DELETION` to within $|V(F)|^{1/2 - \varepsilon}$ is $\mathsf{\Sigma_2^p}$-hard, even for simple connected undirected graphs $F$ of diameter $\le 2$ and complete graphs $G = K_r$ (and hence within $(|V(F)| + |E(F)|)^{1/4 - \varepsilon/2}$).*

*Proof.* Fix $\varepsilon \in (0, 1/2)$ and apply the circuit-size `Gapped-MMWW` gap with $\varepsilon' := \varepsilon$. Let $N := |V(F')|$ and $s := m + g \le |C|$. By Lemma 1, $N < 4s^2 \le 4|C|^2$, so $|C| > N^{1/2}/2$. Whenever $N \ge 4^{1/\varepsilon}$, we have $N^{\varepsilon/2} \ge 2$, and therefore
$$|C|^{1-\varepsilon} \;>\; \frac{N^{(1-\varepsilon)/2}}{2^{1-\varepsilon}} \;>\; \frac{N^{(1-\varepsilon)/2}}{2} \;=\; \frac{N^{\varepsilon/2}}{2} \cdot N^{1/2 - \varepsilon} \;\ge\; N^{1/2 - \varepsilon}.$$
For bounded instances with $N < 4^{1/\varepsilon}$: in the degenerate case $A_g = \emptyset$ we know $\mathrm{OPT}_{\mathrm{MMWW}}(C) = 0$ immediately; in the general case $A_g \neq \emptyset$, every one of the $m + g + 1$ groups $V_0, \dots, V_{m+g}$ has size at least $M = m + 1 \ge 2$, so $m + g < N < 4^{1/\varepsilon}$. Because each gate has fan-in at most $2$, at most $2g < 2 \cdot 4^{1/\varepsilon}$ of the $y$-variables are actually read by $C$. Discarding unread $y$-variables leaves $m + \ell' \le m + 2g < 3 \cdot 4^{1/\varepsilon}$ relevant inputs, so enumerating all $(x, y') \in \{0, 1\}^m \times \{0, 1\}^{\ell'}$ solves `MMWW(C, k)` exactly in $O(2^{3 \cdot 4^{1/\varepsilon}} |C|) = O_\varepsilon(|C|)$ polynomial time for fixed $\varepsilon$ (for arbitrary $\ell$, without assuming $\ell = m$). For all $N \ge 4^{1/\varepsilon}$, $\mathrm{OPT}(F', K_{r'}) = \mathrm{OPT}_{\mathrm{MMWW}}(C)$ gives a strict separation between $\le k$ and $> k \cdot |C|^{1-\varepsilon} > k \cdot N^{1/2 - \varepsilon}$. Since $|V(F')| + |E(F')| \le N + \binom{N}{2} \le N^2$ (for all $N \ge 1$), we also have $N^{1/2 - \varepsilon} \ge (|V(F')| + |E(F')|)^{1/4 - \varepsilon/2}$. $\blacksquare$

*(Scope caveat for Corollary 2: Because `TSUZ01` is paywalled, our directly inspected quotation of `Gapped-MMWW` in `arXiv:2211.02257` Theorem 3 states the gap as $n^{1-\varepsilon}$ in terms of input length $n$ with $C : \{0,1\}^n \times \{0,1\}^n \to \{0,1\}$ of size $\mathrm{poly}(n)$, whereas `phcom.pdf` `[*L3]` states the gap as $|C|^{1-\varepsilon}$ in terms of circuit size. Theorem 1 holds unconditionally under **both** statements; Corollary 2 relies on the circuit-size phrasing of `phcom.pdf` `[*L3]`. Under only the input-length phrasing of `arXiv:2211.02257` Theorem 3, if the reduction produces circuits with $|C| \le n^d$ for a constant $d \ge 1$, Lemma 1 gives $N < 4|C|^2 \le 4n^{2d}$ and hence gap $n^{1-\varepsilon} \ge \Omega(N^{(1-\varepsilon)/(2d)})$.)*

*(Bonus observation: For `Min Cardinality Interdiction-Clique` [Grüne–Wulf, TCS 2026], which asks for a minimum-size vertex set $B \subseteq V(F)$ hitting all cliques of size $\ge r$, note that in our graph $F'$ there are NO cliques of size $> r'$ because $V(F')$ is partitioned into $r'$ independent sets! Hence Lemma 1 simultaneously establishes $\mathsf{\Sigma_2^p}$-hardness of approximating `Min Cardinality Interdiction-Clique` within every constant $c > 1$.)*
