# Proof that `Generalized Hypertree Width` (and `Hypertree Width`) is `W[1]`-hard Parameterized by Incidence Treewidth

## Theorem

**Theorem.** *`Generalized Hypertree Width` — given a finite simple hypergraph $\mathcal{H} = (V, E)$ without isolated vertices and an integer $k \ge 1$, decide whether $\mathrm{ghw}(\mathcal{H}) \le k$ — is $\mathsf{W}[1]$-hard under polynomial-time parameterized many-one reductions ($\le_m^{\mathrm{fpt}}$) when parameterized by the incidence treewidth $\mathrm{tw}(\mathcal{I}(\mathcal{H}))$. In fact, both `Generalized Hypertree Width` and `Hypertree Width` are $\mathsf{W}[1]$-hard even when jointly parameterized by $(\mathrm{tw}(\mathcal{I}(\mathcal{H})),\, k,\, \mathrm{rank}(\mathcal{H}))$, proving Conjecture 1 (`conjec`) of van Bevern–Downey–Fellows–Gaspers–Rosamond (`arXiv:1211.1299v5`, Algorithmica 73(4):696–729, 2015).*

Here $\mathrm{rank}(\mathcal{H}) = \max_{e \in E} |e|$, $\mathcal{G}(\mathcal{H}) = (V, \{\{u,v\} : u \neq v,\, \exists e \in E,\{u,v\}\subseteq e\})$ is the primal graph, and $\mathcal{I}(\mathcal{H}) = (V \sqcup E, \{\{v,e\} : v \in e\})$ is the bipartite incidence graph. Recall that a *generalized hypertree decomposition* (GHD) of width $\le k$ is a triple $(T, \chi, \lambda)$ where $(T, \chi)$ is a tree decomposition of $\mathcal{G}(\mathcal{H})$ (equivalently, every hyperedge $e \in E$ is contained in $\chi(t)$ for some $t \in V(T)$, and for every $v \in V$ the set $\{t \in V(T) : v \in \chi(t)\}$ induces a nonempty connected subtree of $T$) and $\lambda : V(T) \to 2^E$ satisfies $|\lambda(t)| \le k$ and $\chi(t) \subseteq \bigcup_{e \in \lambda(t)} e$ for all $t \in V(T)$. It is a *hypertree decomposition* (HD) if $T$ is rooted so that the special condition $(\bigcup_{t' \in T_t} \chi(t')) \cap (\bigcup_{e \in \lambda(t)} e) \subseteq \chi(t)$ holds for all $t \in V(T)$ (where $T_t$ is the subtree rooted at $t$); in particular, if $e \subseteq \chi(t)$ for every $t \in V(T)$ and $e \in \lambda(t)$, then the special condition holds automatically. Clearly $\mathrm{ghw}(\mathcal{H}) \le \mathrm{hw}(\mathcal{H})$ for every hypergraph $\mathcal{H}$.

*(Note: We do not claim $\mathsf{W}[1]$-membership, nor do we claim hardness for fractional hypertree width $\mathrm{fhw}$, nor for fixed constant $k$.)*

---

## 1. Reduction from `Multicolored r-Clique`

We reduce from `Multicolored r-Clique` (known to be $\mathsf{W}[1]$-complete parameterized by $r$; e.g. Fellows–Hermelin–Rosamond–Vialette 2009): given an integer $r \ge 1$ and a simple $r$-partite graph $G = (V_1 \sqcup \dots \sqcup V_r, E_G)$ with $|V_c| = n \ge 1$ for every $c \in [r] := \{1, \dots, r\}$, decide whether $G$ contains a clique of size $r$ (one vertex from each $V_c$).

**Trivial cases.** If $r = 1$, output the trivial YES-instance $((\{v_1, v_2\}, \{\{v_1, v_2\}\}),\, 1)$ (since $n \ge 1$). If $r \ge 2$ and some pair $1 \le c < d \le r$ has no edges between $V_c$ and $V_d$ in $G$, output the trivial NO-instance $(K_3,\, 1)$, where $K_3 = (\{1,2,3\}, \{\{1,2\},\{2,3\},\{1,3\}\})$ satisfies $\mathrm{ghw}(K_3) = 2 > 1$ and $\mathrm{tw}(\mathcal{I}(K_3)) = 2$ (as $\mathcal{I}(K_3) \cong C_6$).

**General case ($r \ge 2$, every pair has at least one edge).** Identify each color class $V_c$ with $\{0, 1, \dots, n-1\}$. Let $\mathcal{P} := \{(c, d) : 1 \le c < d \le r\}$ and $P := |\mathcal{P}| = \binom{r}{2} \ge 1$. For each $(c, d) \in \mathcal{P}$, write $E_{c,d} := \{(i, j) \in \{0, \dots, n-1\}^2 : \{v_{c,i}, v_{d,j}\} \in E_G\} \neq \emptyset$. Enumerate all edges across all pairs as
$$e_\ell = (c_\ell, d_\ell, i_\ell, j_\ell) \qquad (\ell = 1, \dots, m),$$
where $m := \sum_{(c,d) \in \mathcal{P}} |E_{c,d}| \ge P \ge 1$, $(c_\ell, d_\ell) \in \mathcal{P}$, and $i_\ell, j_\ell \in \{0, \dots, n-1\}$. (Since $G$ is simple, the tuples $e_1, \dots, e_m$ are distinct.)

Set the numeric parameters:
$$t_\ell^* := 3(n+1)\ell \quad (\ell \in [m]), \qquad T := 3(n+1)(m+1), \qquad H := T - 3(n-1) = 3(n+1)m + 6,$$
$$K := 1 + r + P = 1 + r + \binom{r}{2}.$$
Observe that $T \equiv H \equiv 0 \pmod 3$, $T \ge H \ge 12$, and $H - 1 \equiv 2 \pmod 3$. For each $\ell \in [m]$, define the marked step indices
$$s_{c_\ell, \ell} := t_\ell^* - 3 i_\ell, \qquad s_{d_\ell, \ell} := t_\ell^* - 3 j_\ell.$$

**Elementary bounds and uniqueness.**
1. For every $\ell \in [m]$: $6 \le 3(n+1) \le t_\ell^* \le 3(n+1)m = T - 3(n+1) \le T - 6 < T - 1$, and all $t_\ell^*$ are pairwise distinct multiples of $3$.
2. For every $\ell \in [m]$ and $a \in \{i_\ell, j_\ell\} \subseteq \{0, \dots, n-1\}$:
   $$6 = 3(n+1) - 3(n-1) \le t_\ell^* - 3a \le 3(n+1)m = H - 6,$$
   and $t_\ell^* - 3a \equiv 0 \pmod 3$.
3. All $2m$ pairs $(c_\ell, s_{c_\ell, \ell})$ and $(d_\ell, s_{d_\ell, \ell})$ ($\ell \in [m]$) are pairwise distinct: for fixed $\ell$ we have $c_\ell < d_\ell$, and for $\ell_1 < \ell_2$ and any $a_1, a_2 \in \{0, \dots, n-1\}$,
   $$(t_{\ell_2}^* - 3a_2) - (t_{\ell_1}^* - 3a_1) = 3(n+1)(\ell_2 - \ell_1) - 3(a_2 - a_1) \ge 3(n+1) - 3(n-1) = 6 > 0.$$

### Vertices $V(\mathcal{H})$

Take the disjoint union of the following vertex sets:
- **Clock path:** $x_0, x_1, \dots, x_T$ ($T+1$ vertices).
- **Phase markers:** $\phi_q^{(c)}$ for $c \in [r]$ and $q \in \{0, 1, 2\}$ ($3r$ vertices).
- **Track $c$** (for each $c \in [r]$): left rest triplet $u_c^{0,1}, u_c^{0,2}, u_c^{0,3}$, interior vertices $u_c^1, \dots, u_c^{H-1}$, and right rest triplet $u_c^{H,1}, u_c^{H,2}, u_c^{H,3}$ ($H + 5$ vertices per track).
- **Switch $(c, d)$** (for each $(c, d) \in \mathcal{P}$): $\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}, \beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}, w_{c,d}, w'_{c,d}, w''^{(1)}_{c,d}, w''^{(2)}_{c,d}, w''^{(3)}_{c,d}$ ($9$ vertices per pair).

Define the two boundary sets:
$$L := \{x_0\} \cup \{\phi_q^{(c)} : c \in [r], q \in \{0,1,2\}\} \cup \{u_c^{0,b} : c \in [r], b \in [3]\} \cup \bigcup_{(c,d)\in\mathcal{P}} \{\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}, w_{c,d}, w'_{c,d}, w''^{(1)}_{c,d}, w''^{(2)}_{c,d}, w''^{(3)}_{c,d}\},$$
$$R := \{x_T\} \cup \{\phi_q^{(c)} : c \in [r], q \in \{0,1,2\}\} \cup \{u_c^{H,b} : c \in [r], b \in [3]\} \cup \bigcup_{(c,d)\in\mathcal{P}} \{\beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}, w_{c,d}, w'_{c,d}, w''^{(1)}_{c,d}, w''^{(2)}_{c,d}, w''^{(3)}_{c,d}\}.$$

### Hyperedges $E(\mathcal{H})$

Define $E(\mathcal{H}) := \mathcal{E}_{\mathrm{clk}} \cup \bigcup_{c=1}^r \mathcal{E}_c \cup \bigcup_{(c,d)\in\mathcal{P}} \mathcal{E}_{c,d} \cup \mathcal{E}_{\mathrm{anc}}$ (as a set of subsets of $V(\mathcal{H})$):

1. **Clock edges $\mathcal{E}_{\mathrm{clk}} = \{E_0, \dots, E_{T-1}\}$:** for each $t \in \{0, \dots, T-1\}$, letting $p := t \bmod 3$,
   $$E_t := \{x_t, x_{t+1}\} \cup \{\phi_q^{(c)} : c \in [r],\, q \in \{0,1,2\} \setminus \{p\}\} \cup \{w''^{(1)}_{c_\ell, d_\ell}, w''^{(2)}_{c_\ell, d_\ell}, w''^{(3)}_{c_\ell, d_\ell} : \ell \in [m],\, t = t_\ell^*\}.$$
   By (1), at most one $\ell$ satisfies $t = t_\ell^*$. Note $|E_t| \in \{2 + 2r,\, 5 + 2r\}$.

2. **Track edges $\mathcal{E}_c$ ($c \in [r]$):**
   - For each $q \in \{0, 1, 2\}$, the rest edges (each of size $4$):
     $$R_{c,\mathrm{start}}^{(q)} := \{u_c^{0,1}, u_c^{0,2}, u_c^{0,3}, \phi_q^{(c)}\}, \qquad R_{c,\mathrm{end}}^{(q)} := \{u_c^{H,1}, u_c^{H,2}, u_c^{H,3}, \phi_q^{(c)}\}.$$
   - For each $s \in \{0, \dots, H-1\}$, set $U_c^-(s) := \{u_c^{0,1}, u_c^{0,2}, u_c^{0,3}\}$ if $s = 0$ and $\{u_c^s\}$ otherwise; set $U_c^+(s) := \{u_c^{H,1}, u_c^{H,2}, u_c^{H,3}\}$ if $s = H-1$ and $\{u_c^{s+1}\}$ otherwise. With $q := s \bmod 3$, set:
     $$F_{c,s} := U_c^-(s) \cup U_c^+(s) \cup \{\phi_q^{(c)}\} \cup \{w_{c, d_\ell} : \ell \in [m],\, c_\ell = c,\, s = s_{c_\ell, \ell}\} \cup \{w'_{c_\ell, c} : \ell \in [m],\, d_\ell = c,\, s = s_{d_\ell, \ell}\}.$$
     By (2)–(3), at most one vertex in $\{w_{c,d}, w'_{a,c}\}$ is added to any $F_{c,s}$, and none is added for $s \in \{0, H-1\}$. Note $|F_{c,s}| \in \{3, 4, 5\}$.

3. **Switch edges $\mathcal{E}_{c,d}$ ($(c, d) \in \mathcal{P}$):**
   $$e_{\mathrm{pre}}^{(c,d)} := \{\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}, w_{c,d}, w'_{c,d}, w''^{(1)}_{c,d}, w''^{(2)}_{c,d}, w''^{(3)}_{c,d}\} \quad (\text{size } 7),$$
   $$e_{\mathrm{post}}^{(c,d)} := \{\beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}, w_{c,d}, w'_{c,d}, w''^{(1)}_{c,d}, w''^{(2)}_{c,d}, w''^{(3)}_{c,d}\} \quad (\text{size } 7),$$
   $$e_{\mathrm{sw}}^{(c,d)} := \{\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}, \beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}\} \quad (\text{size } 4).$$

4. **Anchor clique edges $\mathcal{E}_{\mathrm{anc}}$:**
   $$\mathcal{E}_{\mathrm{anc}} := \{\{u, v\} : u, v \in L,\, u \neq v\} \cup \{\{u, v\} : u, v \in R,\, u \neq v\} \quad (\text{all size } 2).$$

Every hyperedge in $\mathcal{E}_{\mathrm{clk}} \cup \bigcup_c \mathcal{E}_c \cup \bigcup_{(c,d)} \mathcal{E}_{c,d}$ has cardinality $\ge 3$ and is distinct from all others (each clock edge has a unique pair $\{x_t, x_{t+1}\}$; each track edge has a unique set of track vertices or phase marker; each switch edge has a unique vertex set), while every edge in $\mathcal{E}_{\mathrm{anc}}$ has cardinality $2$. Thus $\mathcal{H}$ is a simple hypergraph with no empty hyperedges, no duplicate hyperedges, and no isolated vertices (every vertex lies in a clock, track, or switch edge).

---

## 2. Size, Polynomial Time, Rank, Budget, and Incidence Treewidth

Since $m \le \binom{r}{2} n^2$:
- $T = 3(n+1)(m+1) = O(r^2 n^3)$ and $H = 3(n+1)m + 6 = O(r^2 n^3)$.
- $|V(\mathcal{H})| = (T+1) + 3r + r(H+5) + 9P = O(r^3 n^3)$.
- $|L| = |R| = 1 + 6r + 7P$, so $|\mathcal{E}_{\mathrm{anc}}| \le 2\binom{|L|}{2} = O(r^4)$.
- $|E(\mathcal{H})| = T + r(H+6) + 3P + |\mathcal{E}_{\mathrm{anc}}| = O(r^3 n^3 + r^4)$.
- Therefore $(\mathcal{H}, K)$ is constructed in time polynomial in $r + n$ (hence polynomial in $|V(G)| + |E_G|$).
- Moreover, $K = 1 + r + \binom{r}{2}$ and $\mathrm{rank}(\mathcal{H}) = \max(7, 2r + 5)$ are bounded by functions of $r$.

**Lemma 1 (Incidence treewidth bound).** *$\mathrm{tw}(\mathcal{I}(\mathcal{H})) \le 9r + 9\binom{r}{2} + 3 = \frac{9r^2 + 9r + 6}{2}$.*

*Proof.* Define the global separator vertex set
$$V_{\mathrm{glob}} := \{x_0, x_T\} \cup \{\phi_q^{(c)} : c \in [r], q \in \{0,1,2\}\} \cup \{u_c^{0,b}, u_c^{H,b} : c \in [r], b \in [3]\} \cup \bigcup_{(c,d)\in\mathcal{P}} \{\alpha_{c,d}^{(1,2)}, \beta_{c,d}^{(1,2)}, w_{c,d}, w'_{c,d}, w''^{(1,2,3)}_{c,d}\}.$$
Its size is $|V_{\mathrm{glob}}| = 2 + 3r + 6r + 9P = 9r + 9\binom{r}{2} + 2$. In the bipartite incidence graph $\mathcal{I}(\mathcal{H}) - V_{\mathrm{glob}}$, every connected component is either:
- a single isolated hyperedge node $e \in \bigcup_c \{R_{c,\mathrm{start}}^{(q)}, R_{c,\mathrm{end}}^{(q)}\} \cup \bigcup_{(c,d)} \mathcal{E}_{c,d} \cup \mathcal{E}_{\mathrm{anc}}$ (since all vertices contained in $e$ belong to $V_{\mathrm{glob}}$),
- the clock path $E_0 - x_1 - E_1 - x_2 - \dots - x_{T-1} - E_{T-1}$ (no vertex outside $V_{\mathrm{glob}}$ in any $E_t$ appears in any other hyperedge except $x_t \in E_{t-1} \cap E_t$), or
- for each $c \in [r]$, the track path $F_{c,0} - u_c^1 - F_{c,1} - u_c^2 - \dots - u_c^{H-1} - F_{c,H-1}$ (since every $w_{c,d}, w'_{a,c}, \phi_q^{(c)}, u_c^{0,b}, u_c^{H,b}$ belongs to $V_{\mathrm{glob}}$).

Each such component is a path (possibly of length $0$), so it admits a tree decomposition of bag size $\le 2$ (a single edge-bag $\{e\}$ for isolated nodes, and consecutive pairs $\{E_t, x_{t+1}\}, \{x_{t+1}, E_{t+1}\}$ or $\{F_{c,s}, u_c^{s+1}\}, \{u_c^{s+1}, F_{c,s+1}\}$ for the paths). Take a root bag $V_{\mathrm{glob}}$, attach the tree decomposition of every component to the root bag (putting $V_{\mathrm{glob}}$ into every bag), and verify:
- Every vertex of $\mathcal{I}(\mathcal{H})$ appears in the root bag (if in $V_{\mathrm{glob}}$) or in a contiguous subpath of its component's decomposition (if outside $V_{\mathrm{glob}}$).
- Every edge of $\mathcal{I}(\mathcal{H})$ has at least one endpoint outside $V_{\mathrm{glob}}$ lying in a unique component (covered inside that component's bags together with $V_{\mathrm{glob}}$), or is of the form $\{v, e\}$ with $v \in V_{\mathrm{glob}}$ and $e$ an isolated hyperedge node (covered in the bag $V_{\mathrm{glob}} \cup \{e\}$).

Every bag has size at most $|V_{\mathrm{glob}}| + 2 = 9r + 9\binom{r}{2} + 4$, so $\mathrm{tw}(\mathcal{I}(\mathcal{H})) \le 9r + 9\binom{r}{2} + 3$. $\square$

*(Remark: Adding $V_{\mathrm{glob}}$ to every bag works simultaneously for all pairs of endpoints; $\mathcal{I}(\mathcal{H})$ therefore has treewidth bounded solely by a quadratic function of $r$.)*

---

## 3. Completeness (`YES ⇒ hw(H) ≤ K` and `ghw(H) ≤ K`)

Suppose $G$ has a multicolored $r$-clique $(v_{1, w_1}, \dots, v_{r, w_r})$ with $w_c \in \{0, \dots, n-1\}$ for all $c \in [r]$. For each pair $(c, d) \in \mathcal{P}$, since $(w_c, w_d) \in E_{c,d}$, there is a unique index $\ell_{c,d} \in [m]$ with $e_{\ell_{c,d}} = (c, d, w_c, w_d)$; write $t^*_{c,d} := t^*_{\ell_{c,d}}$.

Construct a path decomposition $(T, \chi, \lambda)$ with path $0 - 1 - \dots - (T - 1)$ rooted at $0$. For each $t \in \{0, \dots, T-1\}$, let $p := t \bmod 3$, and set:
$$\lambda(t) := \{E_t\} \cup \bigcup_{c=1}^r \{e_c(t)\} \cup \bigcup_{(c,d) \in \mathcal{P}} \{g_{c,d}(t)\},$$
where:
- for each $c \in [r]$,
  $$e_c(t) := \begin{cases} R_{c,\mathrm{start}}^{(p)} & \text{if } t < 3 w_c, \\ F_{c,\, t - 3 w_c} & \text{if } 3 w_c \le t < 3 w_c + H, \\ R_{c,\mathrm{end}}^{(p)} & \text{if } t \ge 3 w_c + H; \end{cases}$$
- for each $(c, d) \in \mathcal{P}$,
  $$g_{c,d}(t) := \begin{cases} e_{\mathrm{pre}}^{(c,d)} & \text{if } t < t^*_{c,d}, \\ e_{\mathrm{sw}}^{(c,d)} & \text{if } t = t^*_{c,d}, \\ e_{\mathrm{post}}^{(c,d)} & \text{if } t > t^*_{c,d}. \end{cases}$$

Define $\chi(t) := \bigcup_{e \in \lambda(t)} e$ for every $t \in \{0, \dots, T - 1\}$.

**Verification of all HD (and hence GHD) axioms:**
1. **Budget and exact cover:** $|\lambda(t)| = 1 + r + P = K$ and $\chi(t) = \bigcup_{e \in \lambda(t)} e$ by definition. In particular, every $e \in \lambda(t)$ satisfies $e \subseteq \chi(t)$, so the special condition holds automatically!
2. **Vertex coverage / containment of every hyperedge in some bag:**
   - First check which global vertices lie in $\chi(t)$ for every $t \in \{0, \dots, T-1\}$:
     - All $\phi_q^{(c)}$ ($q \in \{0,1,2\}$): $E_t$ contains $\phi_q^{(c)}$ for $q \neq p$, while $e_c(t)$ contains $\phi_p^{(c)}$ (for $t < 3w_c$ or $t \ge 3w_c + H$ by definition, and for $3w_c \le t < 3w_c + H$ because $(t - 3w_c) \bmod 3 = t \bmod 3 = p$!).
     - All $w_{c,d}, w'_{c,d}, w''^{(1,2,3)}_{c,d}$: if $t \neq t^*_{c,d}$, then $g_{c,d}(t) \in \{e_{\mathrm{pre}}^{(c,d)}, e_{\mathrm{post}}^{(c,d)}\}$ contains all five. If $t = t^*_{c,d} = t^*_{\ell_{c,d}}$, then:
       - $E_t$ contains $w''^{(1,2,3)}_{c,d}$;
       - since $w_c \in \{0, \dots, n-1\}$, we have $3w_c \le 3(n-1) < 3(n+1) \le t^*_{c,d} \le 3(n+1)m < 3(n+1)m + 6 = H \le 3w_c + H$, so $e_c(t) = F_{c,\, t^*_{c,d} - 3w_c} = F_{c,\, s_{c,\ell_{c,d}}}$, which contains $w_{c,d}$!
       - symmetrically, $e_d(t) = F_{d,\, t^*_{c,d} - 3w_d} = F_{d,\, s_{d,\ell_{c,d}}}$, which contains $w'_{c,d}$!
   - Check $L \subseteq \chi(0)$ and $R \subseteq \chi(T-1)$:
     - At $t = 0$: $x_0 \in E_0$; all $\phi_q^{(c)}, w, w', w''^{(1..3)}$ are in $\chi(0)$; for each $c$, either $w_c > 0$ (so $e_c(0) = R_{c,\mathrm{start}}^{(0)} \supseteq \{u_c^{0,1..3}\}$) or $w_c = 0$ (so $e_c(0) = F_{c,0} \supseteq \{u_c^{0,1..3}\}$); for each $(c,d)$, $0 < 6 \le t^*_{c,d}$, so $g_{c,d}(0) = e_{\mathrm{pre}}^{(c,d)} \supseteq \{\alpha_{c,d}^{(1,2)}\}$. Thus $L \subseteq \chi(0)$.
     - At $t = T - 1$: $x_T \in E_{T-1}$; all $\phi_q^{(c)}, w, w', w''^{(1..3)}$ are in $\chi(T-1)$; for each $c$, since $3w_c + H \le 3(n-1) + H = T$, either $3w_c + H \le T - 1$ (so $e_c(T-1) = R_{c,\mathrm{end}}^{(2)} \supseteq \{u_c^{H,1..3}\}$) or $w_c = n - 1$ (so $(T-1) - 3w_c = H - 1$ and $e_c(T-1) = F_{c,H-1} \supseteq \{u_c^{H,1..3}\}$); for each $(c,d)$, $t^*_{c,d} < T - 1$, so $g_{c,d}(T-1) = e_{\mathrm{post}}^{(c,d)} \supseteq \{\beta_{c,d}^{(1,2)}\}$. Thus $R \subseteq \chi(T-1)$.
   - Every hyperedge $e \in E(\mathcal{H})$ is contained in some bag $\chi(t)$:
     - $E_t \subseteq \chi(t)$; $F_{c,s} = e_c(s + 3w_c) \subseteq \chi(s + 3w_c)$ (as $0 \le s + 3w_c \le H - 1 + 3(n-1) = T - 1$).
     - $R_{c,\mathrm{start}}^{(q)} \subseteq L \subseteq \chi(0)$ and $R_{c,\mathrm{end}}^{(q)} \subseteq R \subseteq \chi(T-1)$.
     - $e_{\mathrm{pre}}^{(c,d)} \subseteq L \subseteq \chi(0)$, $e_{\mathrm{post}}^{(c,d)} \subseteq R \subseteq \chi(T-1)$, and $e_{\mathrm{sw}}^{(c,d)} = g_{c,d}(t^*_{c,d}) \subseteq \chi(t^*_{c,d})$.
     - Every edge in $\mathcal{E}_{\mathrm{anc}}$ is contained in $L \subseteq \chi(0)$ or $R \subseteq \chi(T-1)$.
3. **Running intersection (contiguous intervals on $\{0, \dots, T-1\}$):**
   - Each $\phi_q^{(c)}, w_{c,d}, w'_{c,d}, w''^{(1,2,3)}_{c,d}$ appears in $[0, T-1]$.
   - Each $x_t$ ($0 \le t \le T$) appears in $\{t-1, t\} \cap [0, T-1]$.
   - Each $\alpha_{c,d}^{(1,2)}$ appears in $[0, t^*_{c,d}]$; each $\beta_{c,d}^{(1,2)}$ appears in $[t^*_{c,d}, T-1]$.
   - Each $u_c^{0,b}$ ($b \in [3]$) appears in $[0, 3w_c]$; each $u_c^s$ ($1 \le s \le H-1$) appears in $[3w_c + s - 1, 3w_c + s] \subseteq [0, T-1]$; each $u_c^{H,b}$ ($b \in [3]$) appears in $[3w_c + H - 1, T-1]$.

Every vertex occurs in a nonempty contiguous interval. Thus $(T, \chi, \lambda)$ is a valid HD (and hence GHD) of width $K$, so $\mathrm{ghw}(\mathcal{H}) \le \mathrm{hw}(\mathcal{H}) \le K$.

---

## 4. Soundness (`ghw(H) ≤ K ⇒ YES`)

Suppose $(T, \chi, \lambda)$ is a GHD of $\mathcal{H}$ of width at most $K = 1 + r + P$. (We never assume $e \subseteq \chi(t)$ for $e \in \lambda(t)$.)

Because $\mathcal{E}_{\mathrm{anc}}$ makes both $L$ and $R$ cliques in the primal graph $\mathcal{G}(\mathcal{H})$, there exist bags $B_L, B_R \in V(T)$ with $L \subseteq \chi(B_L)$ and $R \subseteq \chi(B_R)$. Let $D_0, D_1, \dots, D_M$ be the unique path in $T$ from $D_0 := B_L$ to $D_M := B_R$. (We allow $M = 0$ a priori; Lemma 2 below immediately forces $M \ge T - 1 \ge 11$.)

By running intersection, every vertex in $L \cap R$ — namely all $\phi_q^{(c)}$ ($c \in [r], q \in \{0,1,2\}$) and all $w_{c,d}, w'_{c,d}, w''^{(1,2,3)}_{c,d}$ ($(c,d) \in \mathcal{P}$) — belongs to $\chi(D_i)$ for every $i \in \{0, \dots, M\}$.

Moreover, for every $i \in \{0, \dots, M\}$:
- **Clock presence:** Since $x_0 \in \chi(B_L)$, $x_T \in \chi(B_R)$, and $x_0 - x_1 - \dots - x_T$ is a path in $\mathcal{G}(\mathcal{H})$, $\chi(D_i)$ contains at least one vertex $x_{t_i}$ ($0 \le t_i \le T$).
- **Track presence:** For each $c \in [r]$, each $b \in [3]$, and each $b' \in [3]$, we have $u_c^{0,b} \in \chi(B_L)$, $u_c^{H,b'} \in \chi(B_R)$, and the path $u_c^{0,b} - u_c^1 - \dots - u_c^{H-1} - u_c^{H,b'}$ in $\mathcal{G}(\mathcal{H})$. Hence $\chi(D_i)$ either contains at least one interior vertex $u_c^{s_c}$ ($1 \le s_c \le H-1$), in which case put $c \in S_{\mathrm{mid}}(i)$ and fix one such $s_c$, or contains none of $u_c^1, \dots, u_c^{H-1}$, in which case put $c \in S_{\mathrm{end}}(i)$. When $c \in S_{\mathrm{end}}(i)$, $\chi(D_i)$ must contain at least one of the two full triplets $\{u_c^{0,1}, u_c^{0,2}, u_c^{0,3}\}$ or $\{u_c^{H,1}, u_c^{H,2}, u_c^{H,3}\}$: otherwise some $u_c^{0,b} \notin \chi(D_i)$ and some $u_c^{H,b'} \notin \chi(D_i)$, so the path $u_c^{0,b} - u_c^1 - \dots - u_c^{H-1} - u_c^{H,b'}$ avoids $\chi(D_i)$ completely, contradicting that $\chi(D_i)$ separates $B_L$ from $B_R$.
- **Switch presence:** For each $(c, d) \in \mathcal{P}$ and each $b \in \{1, 2\}$, $\alpha_{c,d}^{(b)} \in \chi(B_L)$, $\beta_{c,d}^{(b)} \in \chi(B_R)$, and $\{\alpha_{c,d}^{(b)}, \beta_{c,d}^{(b)}\} \subseteq e_{\mathrm{sw}}^{(c,d)}$ is an edge of $\mathcal{G}(\mathcal{H})$, so $\chi(D_i)$ contains at least one of $\alpha_{c,d}^{(b)}, \beta_{c,d}^{(b)}$; call it $\gamma_{c,d}^{(b)}$.

### Lemma 2 (Rigid Structure of Every Backbone Bag $D_i$)

*For every $i \in \{0, \dots, M\}$:*
1. *$\lambda(D_i)$ contains a **unique** clock hyperedge $E_{\tau(i)}$ ($\tau(i) \in \{0, \dots, T-1\}$). Write $p(i) := \tau(i) \bmod 3$.*
2. *Define $Q(i) := \{(c, d) \in \mathcal{P} : e_{\mathrm{pre}}^{(c,d)}, e_{\mathrm{post}}^{(c,d)} \notin \lambda(D_i)\}$. For every $(c, d) \in \mathcal{P} \setminus Q(i)$, $\lambda(D_i)$ contains exactly one of $e_{\mathrm{pre}}^{(c,d)}, e_{\mathrm{post}}^{(c,d)}$ (and not $e_{\mathrm{sw}}^{(c,d)}$), and $\chi(D_i)$ does not contain both $\{\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}\}$ and $\{\beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}\}$. For every $(c, d) \in Q(i)$, we have $w''^{(1,2,3)}_{c,d} \subseteq E_{\tau(i)}$; hence either $Q(i) = \emptyset$, or $\tau(i) = t_\ell^*$ for a unique $\ell \in [m]$ and $Q(i) = \{(c_\ell, d_\ell)\}$.*
3. *For every track $c \in [r]$, $\lambda(D_i) \cap \mathcal{E}_c$ consists of a **unique** hyperedge $e_c(i)$, which contains $\phi_{p(i)}^{(c)}$:*
   - *if $c \in S_{\mathrm{mid}}(i)$, then $e_c(i) = F_{c, s}$ for some $s \in \{0, \dots, H-1\}$ with $s \equiv p(i) \pmod 3$;*
   - *if $c \in S_{\mathrm{end}}(i)$, then $\chi(D_i)$ contains exactly one of the two triplets $\{u_c^{0,1..3}\}$ or $\{u_c^{H,1..3}\}$: if $\{u_c^{0,1..3}\} \subseteq \chi(D_i)$, then $e_c(i) = R_{c,\mathrm{start}}^{(p(i))}$ or ($p(i) = 0$ and $e_c(i) = F_{c,0}$); if $\{u_c^{H,1..3}\} \subseteq \chi(D_i)$, then $e_c(i) = R_{c,\mathrm{end}}^{(p(i))}$ or ($p(i) = 2$ and $e_c(i) = F_{c, H-1}$).*
4. *Every hyperedge in $\lambda(D_i) \setminus (\{E_{\tau(i)}\} \cup \{e_c(i) : c \in [r]\} \cup \{e_{\mathrm{pre}}^{(c,d)}, e_{\mathrm{post}}^{(c,d)} : (c,d) \notin Q(i)\})$ is either $e_{\mathrm{sw}}^{(c,d)}$ for $(c,d) \in Q(i)$ or a binary edge in $\mathcal{E}_{\mathrm{anc}}$ with both endpoints in $\bigcup_{(c,d) \in Q(i)} \{\alpha_{c,d}^{(1,2)}, \beta_{c,d}^{(1,2)}\}$.*

*Proof.* Fix $i \in \{0, \dots, M\}$ and write $D := D_i$, $S_{\mathrm{mid}} := S_{\mathrm{mid}}(i)$, $S_{\mathrm{end}} := S_{\mathrm{end}}(i)$, $Q := \{(c,d) \in \mathcal{P} : e_{\mathrm{pre}}^{(c,d)}, e_{\mathrm{post}}^{(c,d)} \notin \lambda(D)\}$, and $q := |Q|$. Put $E_{\mathrm{clk}} := \lambda(D) \cap \mathcal{E}_{\mathrm{clk}}$, $E_{\mathrm{pp}} := \lambda(D) \cap \{e_{\mathrm{pre}}^{(c,d)}, e_{\mathrm{post}}^{(c,d)} : (c,d) \in \mathcal{P}\}$, $Q_{\mathrm{sw}} := \{(c,d) \in Q : e_{\mathrm{sw}}^{(c,d)} \in \lambda(D)\}$, $m_{\mathrm{sw}} := |Q_{\mathrm{sw}}|$, and $E_{\mathrm{sw}}(Q) := \{e_{\mathrm{sw}}^{(c,d)} : (c,d) \in Q_{\mathrm{sw}}\}$. Also put $E_{\mathrm{sw}}^{\mathrm{ext}} := (\lambda(D) \cap \{e_{\mathrm{sw}}^{(c,d)} : (c,d) \in \mathcal{P}\}) \setminus E_{\mathrm{sw}}(Q)$, and let
$$\mathrm{extra}_{\mathrm{pp}} := |E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}}| - (P - q) \ge 0$$
(since each of the $P - q$ pairs in $\mathcal{P} \setminus Q$ contributes at least one edge to $E_{\mathrm{pp}}$). Define the residual edge set
$$\mathcal{R} := \lambda(D) \setminus (E_{\mathrm{clk}} \cup E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}} \cup E_{\mathrm{sw}}(Q)).$$
Then
$$|\mathcal{R}| \le K - |E_{\mathrm{clk}}| - (P - q + \mathrm{extra}_{\mathrm{pp}} + m_{\mathrm{sw}}) = 1 + r + (q - m_{\mathrm{sw}}) - |E_{\mathrm{clk}}| - \mathrm{extra}_{\mathrm{pp}}.$$

**Step 1: $E_{\mathrm{clk}} \neq \emptyset$.** Suppose $E_{\mathrm{clk}} = \emptyset$. For each $c \in [r]$, pick one track vertex $v_c \in \chi(D)$ ($u_c^{s_c}$ if $c \in S_{\mathrm{mid}}$, or one vertex of a full triplet in $\chi(D)$ if $c \in S_{\mathrm{end}}$). Consider the pairwise-disjoint subsets of $\chi(D)$:
$$A_0 := \{x_{t_i}\} \cup \{\phi_q^{(c)} : c \in [r], q \in \{0,1,2\}\} \cup \{v_c : c \in [r]\}, \quad A_1 := \bigcup_{(c,d) \in Q} \{w''^{(1,2,3)}_{c,d}\}, \quad A_2 := \bigcup_{(c,d) \in Q \setminus Q_{\mathrm{sw}}} \{\gamma_{c,d}^{(1)}, \gamma_{c,d}^{(2)}\}.$$
No edge of $E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}} \cup E_{\mathrm{sw}}(Q)$ meets $A_0 \cup A_1 \cup A_2$, so $\mathcal{R}$ must cover all $|A_0 \cup A_1 \cup A_2| = 1 + 4r + 3q + 2(q - m_{\mathrm{sw}})$ vertices. Yet every edge $e \in \mathcal{R}$ meets $A_0 \cup A_1 \cup A_2$ in at most $2$ vertices (binary edges in $\mathcal{E}_{\mathrm{anc}}$ have size $2$; rest edges $R_{c,\mathrm{start}}^{(q)}, R_{c,\mathrm{end}}^{(q)}$ contain at most $\{v_c, \phi_q^{(c)}\}$; step edges $F_{c,s}$ contain at most $\{v_c, \phi_{s \bmod 3}^{(c)}\}$ and no vertex of $A_1 \cup A_2$). Hence
$$2\bigl(1 + r + (q - m_{\mathrm{sw}}) - \mathrm{extra}_{\mathrm{pp}}\bigr) \ge 2|\mathcal{R}| \ge 1 + 4r + 3q + 2(q - m_{\mathrm{sw}}) \implies 1 \ge 2r + 3q + 2\,\mathrm{extra}_{\mathrm{pp}},$$
contradicting $r \ge 2$. Thus $|E_{\mathrm{clk}}| \ge 1$.

**Step 2: Two-stage weighted accounting.** Pick any $E_\tau \in E_{\mathrm{clk}}$, write $\mathrm{extra}_{\mathrm{clk}} := |E_{\mathrm{clk}}| - 1 \ge 0$ (so $|\mathcal{R}| \le r + (q - m_{\mathrm{sw}}) - \mathrm{extra}_{\mathrm{clk}} - \mathrm{extra}_{\mathrm{pp}}$), and set $Q' := \{(c,d) \in Q : w''^{(1,2,3)}_{c,d} \not\subseteq E_\tau\}$ with $q' := |Q'|$. Also let $B_{\mathrm{end}}$ be the set of $c \in S_{\mathrm{end}}$ such that *both* triplets $\{u_c^{0,1..3}\}$ and $\{u_c^{H,1..3}\}$ lie in $\chi(D)$, and let $U_{\mathrm{ext}}$ be the set of vertices $\gamma \in \bigcup_{(c,d) \in \mathcal{P} \setminus Q} \{\alpha_{c,d}^{(1,2)}, \beta_{c,d}^{(1,2)}\}$ that lie in $\chi(D)$ and are *not* covered by any edge in $E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}}$.

*Stage 2a (zeroing $\mathrm{extra}_{\mathrm{clk}}, \mathrm{extra}_{\mathrm{pp}}, |B_{\mathrm{end}}|, |U_{\mathrm{ext}}|$).* Define a nonnegative integer weight $f_1 : V(\mathcal{H}) \to \{0, 2, 3, 6\}$ supported on $\chi(D)$ as follows:
- for each $c \in S_{\mathrm{mid}}$, set $f_1(u_c^{s_c}) := 6$;
- for each $c \in S_{\mathrm{end}}$, set $f_1(u_c^{0,1}) = f_1(u_c^{0,2}) = f_1(u_c^{0,3}) := 2$ if $\{u_c^{0,1..3}\} \subseteq \chi(D)$, and set $f_1(u_c^{H,1}) = f_1(u_c^{H,2}) = f_1(u_c^{H,3}) := 2$ if $\{u_c^{H,1..3}\} \subseteq \chi(D)$ (contributing $6$ if $c \notin B_{\mathrm{end}}$, and $12$ if $c \in B_{\mathrm{end}}$);
- for each $(c, d) \in Q \setminus Q_{\mathrm{sw}}$, set $f_1(\gamma_{c,d}^{(1)}) = f_1(\gamma_{c,d}^{(2)}) := 3$ (sum $6$);
- for each $\gamma \in U_{\mathrm{ext}}$, set $f_1(\gamma) := 3$;
- set $f_1(v) := 0$ for all other vertices $v$.

No edge of $E_{\mathrm{clk}} \cup E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}} \cup E_{\mathrm{sw}}(Q)$ contains any vertex with $f_1(v) > 0$, so $\mathcal{R}$ alone covers the entire support of $f_1$, whose total weight is $6r + 6|B_{\mathrm{end}}| + 6(q - m_{\mathrm{sw}}) + 3|U_{\mathrm{ext}}|$. Moreover, every edge $e \in \mathcal{R}$ satisfies $f_1(e) := \sum_{v \in e} f_1(v) \le 6$:
- if $e \in \mathcal{E}_{\mathrm{anc}}$ (binary edge on $L$ or $R$), neither endpoint is any $u_c^{s_c}$ (since $1 \le s_c \le H-1$), so both endpoints have $f_1 \le 3$, giving $f_1(e) \le 6$;
- if $e \in \mathcal{E}_c$, then $e$ meets no $u_{c'}$ ($c' \neq c$) and no $\gamma$, and meets $\{u_c^{0,1..3}, u_c^1, \dots, u_c^{H-1}, u_c^{H,1..3}\}$ in at most $\{u_c^{s_c}\}$ (if $c \in S_{\mathrm{mid}}$, weight $6$; when $c \in S_{\mathrm{mid}}$, $u_c^{0,1..3}$ and $u_c^{H,1..3}$ have weight $0$) or at most one of $\{u_c^{0,1..3}\}, \{u_c^{H,1..3}\}$ (if $c \in S_{\mathrm{end}}$, weight $6$, since $H \ge 12$).

Hence
$$6\bigl(r + (q - m_{\mathrm{sw}}) - \mathrm{extra}_{\mathrm{clk}} - \mathrm{extra}_{\mathrm{pp}}\bigr) \ge 6|\mathcal{R}| \ge \sum_{e \in \mathcal{R}} f_1(e) \ge 6r + 6|B_{\mathrm{end}}| + 6(q - m_{\mathrm{sw}}) + 3|U_{\mathrm{ext}}|,$$
which simplifies to
$$0 \ge 6\,\mathrm{extra}_{\mathrm{clk}} + 6\,\mathrm{extra}_{\mathrm{pp}} + 6|B_{\mathrm{end}}| + 3|U_{\mathrm{ext}}|.$$
Since all four terms are nonnegative, we obtain $\mathrm{extra}_{\mathrm{clk}} = 0$, $\mathrm{extra}_{\mathrm{pp}} = 0$, $|B_{\mathrm{end}}| = 0$, and $|U_{\mathrm{ext}}| = 0$, and also $|\mathcal{R}| = r + (q - m_{\mathrm{sw}})$.

*Stage 2b (zeroing $q'$).* Since $\mathrm{extra}_{\mathrm{clk}} = 0$, we have $E_{\mathrm{clk}} = \{E_\tau\}$. Define $f_2 : V(\mathcal{H}) \to \{0, 2, 3, 6\}$ from $f_1$ by additionally setting $f_2(w''^{(1)}_{c,d}) = f_2(w''^{(2)}_{c,d}) = f_2(w''^{(3)}_{c,d}) := 2$ for each $(c, d) \in Q'$ (total extra weight $6q'$). No edge of $\{E_\tau\} \cup E_{\mathrm{pp}} \cup E_{\mathrm{sw}}(Q)$ contains any vertex with $f_2(v) > 0$ (as $E_{\mathrm{sw}}^{\mathrm{ext}} = \emptyset$ and by definition of $Q'$), so $\mathcal{R}$ alone covers the support of $f_2$. Every $e \in \mathcal{R}$ still satisfies $f_2(e) \le 6$ (binary edges in $\mathcal{E}_{\mathrm{anc}}$ have both endpoints of weight $\le 3$; track edges contain no $w''$ vertex). Therefore
$$6\bigl(r + (q - m_{\mathrm{sw}})\bigr) = 6|\mathcal{R}| \ge 6r + 6q' + 6(q - m_{\mathrm{sw}}) \implies q' = 0.$$

**Step 3: Reading off equality (`f(e) = 6` for every $e \in \mathcal{R}$).**
From $\mathrm{extra}_{\mathrm{clk}} = \mathrm{extra}_{\mathrm{pp}} = |B_{\mathrm{end}}| = |U_{\mathrm{ext}}| = q' = 0$, we have:
- $E_{\mathrm{clk}} = \{E_\tau\}$ for a unique $\tau = \tau(i) \in \{0, \dots, T-1\}$ (let $p := \tau \bmod 3$).
- $E_{\mathrm{sw}}^{\mathrm{ext}} = \emptyset$, and every pair in $\mathcal{P} \setminus Q$ has exactly one edge in $E_{\mathrm{pp}}$.
- $Q' = \emptyset$, so every $(c,d) \in Q$ satisfies $w''^{(1,2,3)}_{c,d} \subseteq E_\tau$. Since each $E_\tau$ contains $w''^{(1,2,3)}$ for at most one pair (only when $\tau = t_\ell^*$, for $(c_\ell, d_\ell)$), either $Q = \emptyset$ or ($\tau = t_\ell^*$ and $Q = \{(c_\ell, d_\ell)\}$).
- $|\mathcal{R}| = r + (q - m_{\mathrm{sw}})$, and every edge $e \in \mathcal{R}$ satisfies $f_1(e) = 6$, and the supports of $f_1$ on distinct edges of $\mathcal{R}$ are pairwise disjoint! (Because $\sum_{e \in \mathcal{R}} f_1(e) \ge \sum_v f_1(v) = 6|\mathcal{R}|$ and $f_1(e) \le 6$ for every $e \in \mathcal{R}$, so every positive-weight vertex is covered by *exactly one* $e \in \mathcal{R}$, and every $e \in \mathcal{R}$ has $f_1(e) = 6$.)
- What edges $e \in \mathcal{R}$ have $f_1(e) = 6$?
  - For each $c \in S_{\mathrm{mid}}$, the unique edge $e_c \in \mathcal{R}$ covering $u_c^{s_c}$ must belong to $\mathcal{E}_c$, specifically $e_c = F_{c, s}$ with $u_c^{s_c} \in F_{c, s}$ (since no other edge in $\mathcal{H}$ contains $u_c^{s_c}$).
  - For each $c \in S_{\mathrm{end}}$, the unique triplet in $\chi(D)$ (since $|B_{\mathrm{end}}| = 0$) consists of $3$ vertices of weight $2$. No binary edge in $\mathcal{E}_{\mathrm{anc}}$ touching any vertex of weight $2$ can reach weight $6$ ($2 + 3 = 5 < 6$)! Thus each vertex of the triplet is covered by a track edge in $\mathcal{E}_c$, and since all $3$ have the same unique cover edge in $\mathcal{R}$, that edge $e_c \in \mathcal{E}_c$ is either $R_{c,\mathrm{start}}^{(q)}$ or $F_{c,0}$ (if $\{u_c^{0,1..3}\} \subseteq \chi(D)$), or $R_{c,\mathrm{end}}^{(q)}$ or $F_{c,H-1}$ (if $\{u_c^{H,1..3}\} \subseteq \chi(D)$).
  - This accounts for $r$ distinct edges $\{e_1, \dots, e_r\} \subseteq \mathcal{R}$. The remaining $q - m_{\mathrm{sw}}$ edges of $\mathcal{R}$ (call this set $\mathcal{R}_{\mathrm{bin}}$) cover the remaining weight $6(q - m_{\mathrm{sw}})$ on $\bigcup_{(c,d) \in Q \setminus Q_{\mathrm{sw}}} \{\gamma_{c,d}^{(1)}, \gamma_{c,d}^{(2)}\}$; hence every edge in $\mathcal{R}_{\mathrm{bin}}$ is a binary edge in $\mathcal{E}_{\mathrm{anc}}$ with both endpoints in $\bigcup_{(c,d) \in Q \setminus Q_{\mathrm{sw}}} \{\gamma_{c,d}^{(1)}, \gamma_{c,d}^{(2)}\}$.
- Finally, for every $c \in [r]$, the vertex $\phi_p^{(c)}$ belongs to $\chi(D)$ and does *not* belong to $E_\tau$, $E_{\mathrm{pp}}$, $E_{\mathrm{sw}}(Q)$, any edge in $\mathcal{R}_{\mathrm{bin}}$, or any $e_{c'}$ with $c' \neq c$. Therefore $\phi_p^{(c)} \in e_c$! This forces $s \equiv p \pmod 3$ when $e_c = F_{c,s}$, and $q = p$ when $e_c \in \{R_{c,\mathrm{start}}^{(q)}, R_{c,\mathrm{end}}^{(q)}\}$. $\square$

### Lemma 3 (No Backtracking by $\ge 2$ and Exact Mod-3 Lockstep)

Let $\tau(0), \tau(1), \dots, \tau(M) \in \{0, \dots, T-1\}$ be the unique clock indices from Lemma 2.

1. **Boundary values:** Since $x_0 \in \chi(D_0) = \chi(B_L)$ is covered only by $E_0$ among clock edges (and not by any $e_c$, $E_{\mathrm{pp}}$, $E_{\mathrm{sw}}(Q)$, or $\mathcal{R}_{\mathrm{bin}}$), we have $\tau(0) = 0$. Symmetrically, $x_T \in \chi(D_M) = \chi(B_R)$ forces $\tau(M) = T - 1$.
2. **Unit steps:** For every $i \in \{0, \dots, M - 1\}$, since $x_0 \in \chi(B_L)$, $x_T \in \chi(B_R)$, and $x_0 - \dots - x_T$ is a path in $\mathcal{G}(\mathcal{H})$, $\chi(D_i) \cap \chi(D_{i+1})$ contains some $x_z$ ($0 \le z \le T$). Since $x_z$ lies in no edge of $\lambda(D_i) \setminus \{E_{\tau(i)}\}$ or $\lambda(D_{i+1}) \setminus \{E_{\tau(i+1)}\}$, we have $x_z \in E_{\tau(i)} \cap E_{\tau(i+1)}$, so $z \in \{\tau(i), \tau(i)+1\} \cap \{\tau(i+1), \tau(i+1)+1\}$, giving $|\tau(i+1) - \tau(i)| \le 1$.
3. **No backtrack by $\ge 2$:** For all $0 \le a < b \le M$, we have $\tau(a) \le \tau(b) + 1$.
   *Proof.* Suppose for contradiction that $\tau(a) \ge \tau(b) + 2$, and set $t := \tau(b) + 1$. Then $\tau(0) = 0 \le t - 1 < t < t + 1 \le \tau(a) \le T - 1 = \tau(M)$. Since $|\tau(i+1) - \tau(i)| \le 1$:
   - let $j$ be the largest index in $\{0, \dots, a - 1\}$ with $\tau(j) = t - 1$; then $\tau(j+1) = t$ and $j + 1 < a$ (as $\tau(a) \ge t + 1$), and $E_{t-1} \cap E_t$ contains only $x_t$ among clock vertices, so $x_t \in \chi(D_j) \cap \chi(D_{j+1})$;
   - let $k$ be the smallest index in $\{b, \dots, M - 1\}$ with $\tau(k + 1) = t$; then $\tau(k) = t - 1$ (as $\tau(b) = t - 1 < t < \tau(M)$), so $x_t \in \chi(D_k) \cap \chi(D_{k+1})$.
   Since $j + 1 < a \le b \le k$, running intersection gives $x_t \in \chi(D_a)$, so $x_t \in E_{\tau(a)}$ and hence $t \in \{\tau(a), \tau(a) + 1\}$, contradicting $\tau(a) \ge t + 1$. $\square$

4. **Track state function $\sigma_c(i)$:** For each $c \in [r]$ and $i \in \{0, \dots, M\}$, define $\sigma_c(i) \in \{\mathsf{START}, \mathsf{END}, 0, 1, \dots, H-1\}$ by $\sigma_c(i) := \mathsf{START}$ if $e_c(i) = R_{c,\mathrm{start}}^{(p(i))}$, $\sigma_c(i) := \mathsf{END}$ if $e_c(i) = R_{c,\mathrm{end}}^{(p(i))}$, and $\sigma_c(i) := s$ if $e_c(i) = F_{c,s}$.
   - Since $\{u_c^{0,1..3}\} \subseteq \chi(D_0)$ and $\{u_c^{H,1..3}\} \subseteq \chi(D_M)$ (and $|B_{\mathrm{end}}| = 0$), Lemma 2(3) gives $\sigma_c(0) \in \{\mathsf{START}, 0\}$ and $\sigma_c(M) \in \{\mathsf{END}, H - 1\}$.
   - For every $i \in \{0, \dots, M - 1\}$, the path $u_c^{0,1} - u_c^1 - \dots - u_c^{H-1} - u_c^{H,1}$ connects $B_L$ to $B_R$ in $\mathcal{G}(\mathcal{H})$, so $\chi(D_i) \cap \chi(D_{i+1})$ contains some vertex $z$ of this path. Since $e_c(i)$ (resp. $e_c(i+1)$) is the unique edge of $\lambda(D_i)$ (resp. $\lambda(D_{i+1})$) containing $z$, we have $z \in e_c(i) \cap e_c(i+1)$. Consequently:
     - $\sigma_c(i) = \mathsf{START} \implies \sigma_c(i+1) \in \{\mathsf{START}, 0\}$ (and symmetrically from $\sigma_c(i+1) = \mathsf{START}$);
     - $\sigma_c(i) = \mathsf{END} \implies \sigma_c(i+1) \in \{\mathsf{END}, H - 1\}$ (and symmetrically from $\sigma_c(i+1) = \mathsf{END}$);
     - if both $\sigma_c(i) = s$ and $\sigma_c(i+1) = s'$ lie in $\{0, \dots, H-1\}$, then $|s' - s| \le 1$. Together with $|\tau(i+1) - \tau(i)| \le 1$ and $s' - s \equiv \tau(i+1) - \tau(i) \pmod 3$ (Lemma 2(3)), since two integers in $\{-1, 0, 1\}$ congruent modulo $3$ are equal, we obtain:
       $$s' - s = \tau(i+1) - \tau(i).$$

5. **Unique vertex choice $w_c \in \{0, \dots, n-1\}$:** For each $c \in [r]$, let
   $$i_{\mathrm{end}} := \min\{i \in \{0, \dots, M\} : \sigma_c(i) = \mathsf{END} \text{ or } (i = M \text{ and } \sigma_c(M) = H - 1)\}$$
   (well-defined since $\sigma_c(M) \in \{\mathsf{END}, H - 1\}$), and let
   $$i_{\mathrm{start}} := \max\bigl(\{-1\} \cup \{i \in \{0, \dots, i_{\mathrm{end}} - 1\} : \sigma_c(i) = \mathsf{START}\}\bigr).$$
   Set $j_1 := i_{\mathrm{start}} + 1$, and set $j_2 := i_{\mathrm{end}} - 1$ if $\sigma_c(i_{\mathrm{end}}) = \mathsf{END}$ else $j_2 := i_{\mathrm{end}}$.
   - Since $\mathsf{START}$ cannot be adjacent to $\mathsf{END}$, we have $j_1 \le j_2$ (indeed if $i_{\mathrm{start}} = -1$ and $\sigma_c(i_{\mathrm{end}}) = \mathsf{END}$, then $i_{\mathrm{end}} \ge 1$ because $\sigma_c(0) \neq \mathsf{END}$; if $i_{\mathrm{start}} \ge 0$ and $\sigma_c(i_{\mathrm{end}}) = \mathsf{END}$, then $i_{\mathrm{end}} \ge i_{\mathrm{start}} + 2$; otherwise $j_2 = i_{\mathrm{end}} \ge i_{\mathrm{start}} + 1 = j_1$).
   - By minimality of $i_{\mathrm{end}}$ and maximality of $i_{\mathrm{start}}$, we have $\sigma_c(i) \in \{0, \dots, H-1\}$ for all $i \in [j_1, j_2]$.
   - By boundary/transition rules, $\sigma_c(j_1) = 0$ and $\sigma_c(j_2) = H - 1$.
   - Since $\sigma_c(i) - \tau(i)$ is constant on $[j_1, j_2]$, for every $i \in [j_1, j_2]$ we have $\sigma_c(i) = \tau(i) - \tau(j_1)$.
   - By Lemma 2(3), $\tau(j_1) \equiv \sigma_c(j_1) = 0 \pmod 3$, so write $\tau(j_1) = 3 w_c$ with $w_c \in \mathbb{Z}_{\ge 0}$.
   - Evaluating at $i = j_2$: $H - 1 = \tau(j_2) - 3 w_c \le (T - 1) - 3 w_c$, so $3 w_c \le T - H = 3(n - 1)$, i.e., $w_c \in \{0, 1, \dots, n - 1\}$!
   - **Coverage of all switch ticks:** For *any* index $i \in \{0, \dots, M\}$ with $\tau(i) \in \{t_1^*, \dots, t_m^*\}$, we have $j_1 \le i \le j_2$:
     - If $i < j_1$, then $\tau(i) \ge 3(n+1) = 3n + 3$, whereas $\tau(j_1) = 3 w_c \le 3n - 3$, so $\tau(i) \ge \tau(j_1) + 6$, contradicting (3).
     - If $i > j_2$, then $\tau(j_2) = 3 w_c + H - 1 \ge H - 1 = 3(n+1)m + 5$, whereas $\tau(i) \le 3(n+1)m$, so $\tau(j_2) \ge \tau(i) + 5$, contradicting (3).
   - Therefore, for every $i \in \{0, \dots, M\}$ with $\tau(i) \in \{t_1^*, \dots, t_m^*\}$ and every $c \in [r]$:
     $$\sigma_c(i) = \tau(i) - 3 w_c.$$

### Lemma 4 (The Chosen Vertices Form a Multicolored $r$-Clique)

*For every $(c, d) \in \mathcal{P}$, we have $(w_c, w_d) \in E_{c,d}$.*

*Proof.* Fix $(c, d) \in \mathcal{P}$. Because $e_{\mathrm{sw}}^{(c,d)} = \{\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}, \beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}\}$ is a hyperedge of $\mathcal{H}$, it is a clique in $\mathcal{G}(\mathcal{H})$, so some bag $B_e \in V(T)$ contains $e_{\mathrm{sw}}^{(c,d)}$. Let $D_{i^*}$ ($i^* \in \{0, \dots, M\}$) be the unique bag on the path $D_0, \dots, D_M$ closest to $B_e$ in $T$. Since $\alpha_{c,d}^{(1,2)} \in \chi(B_L) \cap \chi(B_e)$ and $\beta_{c,d}^{(1,2)} \in \chi(B_R) \cap \chi(B_e)$, both paths from $B_L$ to $B_e$ and from $B_R$ to $B_e$ pass through $D_{i^*}$, so running intersection yields $\{\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}, \beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}\} \subseteq \chi(D_{i^*})$.

By Lemma 2(2) applied to $D_{i^*}$, we must have $(c, d) \in Q(i^*)$ (otherwise $\lambda(D_{i^*})$ contains exactly one of $e_{\mathrm{pre}}^{(c,d)}, e_{\mathrm{post}}^{(c,d)}$, leaving the other pair among $\{\alpha_{c,d}^{(1,2)}\}, \{\beta_{c,d}^{(1,2)}\}$ in $U_{\mathrm{ext}}$, contradicting $|U_{\mathrm{ext}}| = 0$!). Again by Lemma 2(2), there exists a unique $\ell \in [m]$ such that $\tau(i^*) = t_\ell^*$ and $Q(i^*) = \{(c, d)\} = \{(c_\ell, d_\ell)\}$.

Now $w_{c,d}$ and $w'_{c,d}$ lie in $L \cap R \subseteq \chi(D_{i^*})$. By Lemma 2(1)–(4), neither $w_{c,d}$ nor $w'_{c,d}$ lies in:
- $E_{t_\ell^*}$ (which contains only $x$, $\phi$, and $w''^{(1,2,3)}_{c,d}$),
- $e_{\mathrm{pre}}^{(c',d')}$ or $e_{\mathrm{post}}^{(c',d')}$ for any $(c',d') \in \mathcal{P} \setminus \{(c,d)\}$,
- $e_{\mathrm{sw}}^{(c,d)}$, or
- any binary edge in $\mathcal{R}_{\mathrm{bin}}$ (whose endpoints lie in $\{\alpha_{c,d}^{(1,2)}, \beta_{c,d}^{(1,2)}\}$).

Hence both $w_{c,d}$ and $w'_{c,d}$ must be covered by $\bigcup_{a=1}^r e_a(i^*)$. By construction of $\mathcal{E}_a$, the only hyperedges containing $w_{c,d}$ are $F_{c,\, s_{c,\ell_1}}$ for $\ell_1 \in [m]$ with $(c_{\ell_1}, d_{\ell_1}) = (c, d)$, and the only hyperedges containing $w'_{c,d}$ are $F_{d,\, s_{d,\ell_2}}$ for $\ell_2 \in [m]$ with $(c_{\ell_2}, d_{\ell_2}) = (c, d)$. Thus there exist $\ell_1, \ell_2 \in [m]$ with $(c_{\ell_1}, d_{\ell_1}) = (c_{\ell_2}, d_{\ell_2}) = (c, d)$ such that $\sigma_c(i^*) = t_{\ell_1}^* - 3 i_{\ell_1}$ and $\sigma_d(i^*) = t_{\ell_2}^* - 3 j_{\ell_2}$.

By Lemma 3(5), since $\tau(i^*) = t_\ell^*$:
$$t_\ell^* - 3 w_c = \sigma_c(i^*) = t_{\ell_1}^* - 3 i_{\ell_1} \implies 3(n+1)(\ell - \ell_1) = 3(w_c - i_{\ell_1}).$$
Since $w_c, i_{\ell_1} \in \{0, \dots, n - 1\}$, we have $|w_c - i_{\ell_1}| \le n - 1 < n + 1$, forcing $\ell_1 = \ell$ and $w_c = i_\ell$. Identically, $3(n+1)(\ell - \ell_2) = 3(w_d - j_{\ell_2})$ forces $\ell_2 = \ell$ and $w_d = j_\ell$. Therefore $(w_c, w_d) = (i_\ell, j_\ell) \in E_{c,d}$. $\square$

---

## 5. Summary and Remarks

Combining Sections 1–4:
- $G$ has a multicolored $r$-clique $\iff \mathrm{ghw}(\mathcal{H}) \le K \iff \mathrm{hw}(\mathcal{H}) \le K$.
- The reduction runs in time $O(r^3 n^3 + r^4)$ (polynomial in the size of $G$).
- $\mathrm{tw}(\mathcal{I}(\mathcal{H})) \le 9r + 9\binom{r}{2} + 3$, $K = 1 + r + \binom{r}{2}$, and $\mathrm{rank}(\mathcal{H}) = \max(7, 2r + 5)$ are all bounded by computable functions of $r$.

Since `Multicolored r-Clique` is $\mathsf{W}[1]$-complete parameterized by $r$, both `Generalized Hypertree Width` and `Hypertree Width` are $\mathsf{W}[1]$-hard parameterized by incidence treewidth (and even jointly by $(\mathrm{tw}(\mathcal{I}(\mathcal{H})),\, k,\, \mathrm{rank}(\mathcal{H}))$), settling Conjecture 1 (`conjec`) of `arXiv:1211.1299v5` (*Algorithmica* **73**(4):696–729, 2015) in the affirmative.

**What is not established:**
- $\mathsf{W}[1]$-membership is not claimed (only $\mathsf{W}[1]$-hardness, matching the conjecture verbatim).
- Fixed-constant-$k$ `W[1]`-hardness (e.g., $k = 4$) parameterized by incidence treewidth is not claimed; here $k = 1 + r + \binom{r}{2}$ grows with $r$.
- Hardness for `Fractional Hypertree Width` ($\mathrm{fhw}$) is not claimed.
- Under ETH, since our reduction maps $r$-clique to incidence treewidth $t = \Theta(r^2)$ and instance size $N = O(r^3 n^3 + r^4)$, it rules out $f(t) N^{o(\sqrt{t})}$ algorithms (not $N^{o(t)}$).
- Internal audit and finite verification are not external peer review, and the proof is not Lean 4 formalized.
