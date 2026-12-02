# Proof Settling Gwynne–Kullmann Conjectures `con:relxorcnfptw` and `con:relxorcnfp` (`arXiv:1309.3060v2`, `arXiv:1406.7398v2`)

**Label:** Written proof, internally verified via exact computation ([`verify.py`](verify.py); not peer review).

## 1. Main Results

**Theorem 1 (Settles `Conjecture \ref{con:relxorcnfptw}` of Gwynne–Kullmann 2013/2014).**
There exists a deterministic algorithm $X^*: \mathcal{CLS} \to \mathcal{PC}$ that, given any XOR-clause-set $F \in \mathcal{CLS}$, computes in time $2^{O(\operatorname{tw}(F))} \cdot \ell(F)^{O(1)}$ a CNF-representation $X^*(F) \in \mathcal{PC}$ of $F$ (where $\operatorname{tw}(F)$ is the treewidth of the bipartite incidence graph $B(F)$). Moreover, $X^*(F)$ has sat-recognition via $\operatorname{r}_1$ with respect to $\operatorname{var}(F)$, so it is an *absolute forcing representation* in the sense of `arXiv:1406.7398v2` (`Def. \ref{def:forciing}`).

**Corollary 2 (Settles `Conjecture \ref{con:relxorcnfp}` of Gwynne–Kullmann 2013/2014).**
The same algorithm $X^*$ computes $X_*(F) := X^*(F) \in \mathcal{PC}$ in time $2^{O(c(F))} \cdot \ell(F)^{O(1)}$. Directly, an explicit width-$c(F)$ path decomposition (equivalently, a width-$2^{c(F)}$ complete layered parity OBDD) yields the same $2^{O(c(F))} \cdot \ell(F)^{O(1)}$ bound without invoking any black-box treewidth-approximation algorithm.

*Proof of Corollary 2 from Theorem 1.* As observed in `arXiv:1309.3060v2` (`L2486`), the incidence graph $B(F)$ is a subgraph of $K_{c(F), n(F)}$, whose treewidth is $\min(c(F), n(F)) \le c(F)$. Thus $\operatorname{tw}(F) \le c(F)$, and $2^{O(\operatorname{tw}(F))} \le 2^{O(c(F))}$. For the direct path decomposition avoiding Korhonen's algorithm, order $\operatorname{var}(F) = \{v_1, \dots, v_n\}$ and place all clauses $F$ in every bag along a path of bags $B_i = \{v_i\} \cup F$ (smoothed to Introduce/Forget steps of width at most $c(F) + 1$), then run Sections 3–4 unchanged. $\blacksquare$

---

## 2. Preprocessing and Boundary Cases

Given an XOR-clause-set $F \in \mathcal{CLS}$ with $n = |\operatorname{var}(F)|$, $m = |F|$, and $\ell = \ell(F) = \sum_{C \in F} |C|$:

1. **Empty XOR-clauses:** By definition (`1309.3060` L2110, L2133), the empty XOR-clause $\bot = \emptyset$ represents $\bigoplus_{x \in \emptyset} x = 0$, i.e., $0 = 0$, which is satisfied by every assignment. Delete $\bot$ from $F$ if present (does not increase $\operatorname{tw}(F)$, $c(F)$, or $\ell(F)$).
2. **Empty clause-set ($F = \emptyset$):** Return $X^*(F) := \top = \emptyset \in \mathcal{PC}$, with $\operatorname{var}(\top) = \emptyset = \operatorname{var}(F)$ and $\operatorname{phd}(\top) = 0 \le 1$.
3. **Linear-algebraic satisfiability check:** Express each $C \in F$ as $\bigoplus_{v \in \operatorname{var}(C)} v = b_C$ over $\mathbb{F}_2$, where $b_C := |C \cap \overline{\mathcal{VA}}| \bmod 2$. Since every remaining $C \in F$ has $|C| \ge 1$ and every $v \in \operatorname{var}(F)$ appears in some $C \in F$, we have $1 \le n \le \ell$ and $1 \le m \le \ell$. Run Gaussian elimination over $\mathbb{F}_2$ in $O(m^2 n + \ell) = O(\ell^3)$ time.
4. **Unsatisfiable case:** If $F$ is unsatisfiable, output
   $$F' := \{\bot\} \cup \{\{v\} : v \in \operatorname{var}(F)\}.$$
   Every clause in $F'$ is complement-free ($F' \in \mathcal{CLS}$), $\operatorname{var}(F') = \operatorname{var}(F)$, $F'$ is unsatisfiable, and for every $\varphi \in \mathcal{PASS}$ we have $\bot \in \varphi * F'$, so $\operatorname{r}_1(\varphi * F') = \{\bot\}$. Thus $\operatorname{phd}(F') = 0 \le 1$ (`F' \in \mathcal{PC}`), sat-recognition holds vacuously (`1406.7398` `Ex. \ref{exp:rep01}`), and construction takes $O(\ell)$ time.
5. **Single-variable satisfiable case ($n = 1$):** With $\operatorname{var}(F) = \{v_1\}$, $F$ fixes $v_1 = b \in \{0,1\}$, so return $X^*(F) := \{\{v_1\}\}$ (if $b=1$) or $\{\{\overline{v_1}\}\}$ (if $b=0$). Clearly $F' \in \mathcal{PC}$ with sat-recognition via $\operatorname{r}_1$ in $O(\ell)$ time.

Henceforth assume **$F$ is satisfiable, every $C \in F$ has $|C| \ge 1$, and $n \ge 2$, $m \ge 1$, with $n, m \le \ell(F)$**. In particular, the Boolean function $f_F$ represented by $F$ is non-constant (satisfiable, yet any $C \in F$ falsifies half of $\{0,1\}^{\operatorname{var}(F)}$).

---

## 3. Compilation to a Smooth Deterministic DNNF via Treewidth

### 3.1. Nice Tree Decomposition and Edge Ownership

Let $B(F) = (\operatorname{var}(F) \sqcup F, \{\{v, C\} : v \in \operatorname{var}(C)\})$ be the bipartite incidence graph of $F$, having $|V(B(F))| = n + m \le 2\ell(F)$ vertices. By **Korhonen (FOCS 2021 / *SIAM J. Comput.*, `arXiv:2104.07463`)**, for each $k = 0, 1, 2, \dots$ in turn we can test in $2^{O(k)} \cdot (n + m)$ time whether to obtain a tree decomposition of width $\le 2k + 1$ or a certificate that $\operatorname{tw}(F) > k$. Stopping at the first success $k \le \operatorname{tw}(F)$ yields a tree decomposition of $B(F)$ of width $w' \le 2\operatorname{tw}(F) + 1$ in total time
$$\sum_{k=0}^{\operatorname{tw}(F)} 2^{O(k)} (n + m) = 2^{O(\operatorname{tw}(F))} \cdot \ell(F).$$
(Alternatively, Bodlaender–Drange–Dregi–Fomin–Lokshtanov–Pilipczuk, *SIAM J. Comput.* **45**(2) 2016 gives width $\le 5\operatorname{tw}(F)+4$ in $2^{O(\operatorname{tw}(F))}\ell(F)$ time.)

In standard $O(w'^2 (n+m))$ time we convert this into a **nice tree decomposition** $(T, \{B_t\}_{t \in V(T)})$ rooted at $r \in V(T)$ with $|V(T)| = O(w' \ell(F))$, where $B_r = \emptyset$, every leaf $t$ has $B_t = \emptyset$, and each internal node $t$ is one of:
- **Introduce variable / clause:** single child $c$ with $B_t = B_c \cup \{x\}$ ($x \notin B_c$);
- **Forget variable / clause:** single child $c$ with $B_t = B_c \setminus \{x\}$ ($x \in B_c$);
- **Join:** two children $c_1, c_2$ with $B_t = B_{c_1} = B_{c_2}$.

Write $B_t = V_t \sqcup F_t$ with $V_t \subseteq \operatorname{var}(F)$, $F_t \subseteq F$, and $|V_t| + |F_t| \le w' + 1$. Let $\mathrm{sub}(t) \subseteq \operatorname{var}(F)$ be the set of variables forgotten inside the subtree $T_t$ rooted at $t$. Because every $v \in \operatorname{var}(F)$ appears in at most one Forget-$v$ node (by the running-intersection property), $\mathrm{sub}(c_1) \cap \mathrm{sub}(c_2) = \emptyset$ at every Join node $t$, $\mathrm{sub}(t) \cap V_t = \emptyset$ everywhere, and $\mathrm{sub}(r) = \operatorname{var}(F)$.

**Lemma 1 (Unique Edge Ownership).**
For every edge $e = \{v, C\} \in E(B(F))$, the set $T_v \cap T_C$ of tree nodes whose bags contain both $v$ and $C$ is a non-empty connected subtree of $T$ with a unique highest (closest-to-root) node $h(v, C) \neq r$. Its parent $t = p(h(v, C))$ is either a Forget-$v$ node or a Forget-$C$ node, and $\{v, C\} \subseteq B_{h(v, C)}$ where $h(v, C)$ is the unique child of $t$.

*Proof.* Since $\{v, C\} \in E(B(F))$, some bag contains $\{v, C\}$, so $T_v \cap T_C \neq \emptyset$. As the intersection of two connected subtrees $T_v, T_C \subseteq T$, it is connected and hence has a unique node $h(v, C)$ of minimum depth. Since $B_r = \emptyset$, $h(v, C) \neq r$, so $t = p(h(v, C))$ exists and $\{v, C\} \not\subseteq B_t$. Because $|B_t|$ can only shrink relative to a child $c$ at a Forget node ($B_t \supseteq B_c$ at Introduce and Join nodes), $t$ must be a Forget-$v$ or Forget-$C$ node with unique child $c = h(v, C)$. $\square$

Assign each edge $\{v, C\} \in E(B(F))$ to $\mathrm{owner}(v, C) := p(h(v, C))$.

### 3.2. Tree-Decomposition DP Construction of $D^0$

Construct an NNF DAG $D^0$ bottom-up along $T$. First allocate one leaf vertex $\ell(v, 1) := v$ and one leaf vertex $\ell(v, 0) := \overline{v}$ for each $v \in \operatorname{var}(F)$ (unused leaves will be unreachable from the root and pruned at the end). For each node $t \in V(T)$, each local assignment $a \in \{0,1\}^{V_t}$, and each partial parity vector $p \in \mathbb{F}_2^{F_t}$, we define a symbolic NNF expression $g(t, a, p) \in \{\mathsf{TRUE}, \mathsf{FALSE}\} \cup V(D^0)$ representing all assignments $\sigma: \mathrm{sub}(t) \to \{0,1\}$ such that:
1. every clause $C$ forgotten strictly inside $T_t$ is satisfied by $a \cup \sigma$; and
2. for every $C \in F_t$, $\bigoplus_{\substack{v \in \mathrm{sub}(t) \cup V_t : \\ \{v,C\}\text{ owned in } T_t}} (a \cup \sigma)(v) = p_C$.

To avoid constant leaves inside the NNF DAG, define the smart constructors:
$$\mathrm{mkAND}(x, y) := \begin{cases} \mathsf{FALSE} & x=\mathsf{FALSE} \text{ or } y=\mathsf{FALSE} \\ y & x = \mathsf{TRUE} \\ x & y = \mathsf{TRUE} \\ (x \land y) & \text{otherwise} \end{cases}, \qquad
\mathrm{mkOR}(L) := \begin{cases} \mathsf{FALSE} & L' = \emptyset \\ \mathsf{TRUE} & \mathsf{TRUE} \in L' \\ z & L' = [z] \\ \bigvee_{z \in L'} z & \text{otherwise} \end{cases},$$
where $L' := [z \in L : z \neq \mathsf{FALSE}]$. Compute $g(t, a, p)$ bottom-up:

- **Leaf ($B_t = \emptyset$):** $g(t, (), ()) := \mathsf{TRUE}$.
- **Introduce-$v$ ($V_t = V_c \cup \{v\}$, $F_t = F_c$):** $g(t, a, p) := g(c, a|_{V_c}, p)$.
- **Introduce-$C$ ($V_t = V_c$, $F_t = F_c \cup \{C\}$):** $g(t, a, p) := g(c, a, p|_{F_c})$ if $p_C = 0$, else $\mathsf{FALSE}$ (no edge incident to $C$ has been processed inside $T_c$ since $C \notin B_c$ and $T_C$ is connected!).
- **Forget-$v$ ($V_t = V_c \setminus \{v\}$, $F_t = F_c$):** Let $E_t(v) := \{C \in F_t : \mathrm{owner}(v, C) = t\}$ (by Lemma 1, every edge $\{v, C\}$ owned by $t$ satisfies $C \in F_c = F_t$). Set
  $$g(t, a, p) := \mathrm{mkOR}\Big(\big[\,\mathrm{mkAND}\big(\ell(v, b),\, g(c, a \cup \{v \mapsto b\}, p \oplus \Delta_b)\big) : b \in \{0,1\}\,\big]\Big),$$
  where $(\Delta_b)_C = b$ for $C \in E_t(v)$ and $0$ otherwise.
- **Forget-$C$ ($V_t = V_c$, $F_t = F_c \setminus \{C\}$):** Let $V_t(C) := \{v \in V_t : \mathrm{owner}(v, C) = t\}$ (by Lemma 1, every edge $\{v, C\}$ owned by $t$ satisfies $v \in V_c = V_t$). Define $\delta(a) := \bigoplus_{v \in V_t(C)} a(v) \in \mathbb{F}_2$, and set $g(t, a, p) := g(c, a, p \cup \{C \mapsto b_C \oplus \delta(a)\})$.
- **Join ($B_t = B_{c_1} = B_{c_2}$):**
  $$g(t, a, p) := \mathrm{mkOR}\Big(\big[\,\mathrm{mkAND}\big(g(c_1, a, p_1),\, g(c_2, a, p \oplus p_1)\big) : p_1 \in \mathbb{F}_2^{F_t}\,\big]\Big).$$

Finally, let $\rho := g(r, (), ())$, and let $D^0$ be the sub-DAG of vertices reachable from $\rho$.

**Lemma 2 (Properties and Size of $D^0$).**
$D^0$ is a smooth, deterministic, decomposable NNF representing $F$ over $\operatorname{var}(F)$ with no constant leaves, at most one leaf per literal $v, \overline{v}$, at least one leaf per $v \in \operatorname{var}(F)$, a non-leaf root $\rho$, and total size $|V(D^0)| + |E(D^0)| = 2^{O(\operatorname{tw}(F))} \cdot \ell(F)$ constructed in $2^{O(\operatorname{tw}(F))} \cdot \ell(F)$ time.

*Proof.* By structural induction bottom-up on $t \in V(T)$:
1. **Invariant & Smoothness / Decomposability:** Whenever $g(t, a, p) \notin \{\mathsf{TRUE}, \mathsf{FALSE}\}$, we have $\mathrm{sub}(t) \neq \emptyset$ and the variable set appearing beneath $g(t, a, p)$ is precisely $\operatorname{var}(g(t, a, p)) = \mathrm{sub}(t)$; if $\mathrm{sub}(t) = \emptyset$, then $g(t, a, p) \in \{\mathsf{TRUE}, \mathsf{FALSE}\}$.
   - *Leaf:* $\mathrm{sub}(t) = \emptyset$, $g = \mathsf{TRUE}$.
   - *Introduce-$v$, Introduce-$C$, Forget-$C$:* $\mathrm{sub}(t) = \mathrm{sub}(c)$, directly inherited from child $c$.
   - *Forget-$v$:* $\mathrm{sub}(t) = \mathrm{sub}(c) \sqcup \{v\} \neq \emptyset$. For each $b \in \{0,1\}$, if $g(c, \dots) = \mathsf{FALSE}$ the branch drops; if $g(c, \dots) = \mathsf{TRUE}$ (only when $\mathrm{sub}(c) = \emptyset$), `mkAND` outputs $\ell(v, b)$ with variable set $\{v\} = \mathrm{sub}(t)$; otherwise `mkAND` joins disjoint sets $\{v\}$ and $\mathrm{sub}(c)$ (decomposable!) to give variable set $\mathrm{sub}(t)$. If both $b=0,1$ survive, `mkOR` combines two children both having variable set $\mathrm{sub}(t)$ (smooth!).
   - *Join:* $\mathrm{sub}(t) = \mathrm{sub}(c_1) \sqcup \mathrm{sub}(c_2)$. If $\mathrm{sub}(c_1)=\mathrm{sub}(c_2)=\emptyset$, `mkAND`/`mkOR` stay in $\{\mathsf{TRUE},\mathsf{FALSE}\}$. If say $\mathrm{sub}(c_1) \neq \emptyset = \mathrm{sub}(c_2)$, every surviving term has $g(c_2,\dots) = \mathsf{TRUE}$, so `mkAND` reduces to $g(c_1,\dots)$ with variable set $\mathrm{sub}(c_1) = \mathrm{sub}(t)$ (smooth!). If both $\mathrm{sub}(c_1), \mathrm{sub}(c_2) \neq \emptyset$, every surviving `mkAND` joins disjoint sets $\mathrm{sub}(c_1)$ and $\mathrm{sub}(c_2)$ (decomposable!) to yield $\mathrm{sub}(t)$, and `mkOR` combines children all having variable set $\mathrm{sub}(t)$ (smooth!).
2. **Exactness & Determinism:** By Lemma 1, every edge $\{v, C\} \in E(B(F))$ is counted in $T$ exactly once (either inside $T_t$ via Forget-$v$ or at Forget-$C$). A routine induction shows that $\sigma: \mathrm{sub}(t) \to \{0,1\}$ satisfies $g(t, a, p)$ iff conditions (1)–(2) hold for $(t, a, p)$. Furthermore, for any fixed $\sigma: \mathrm{sub}(t) \to \{0,1\}$:
   - at a Forget-$v$ gate, $\sigma(v) = b$ uniquely determines which of the two branches $b \in \{0,1\}$ can evaluate to true;
   - at a Join gate, $\sigma|_{\mathrm{sub}(c_1)}$ uniquely determines the parity vector $p_1 \in \mathbb{F}_2^{F_t}$ of edges in $T_{c_1}$, so at most one branch $p_1$ can evaluate to true.
   Notice also by bottom-up induction that every non-$\mathsf{FALSE}$ expression $g(t, a, p)$ is semantically satisfiable (so distinct branches $p_1 \neq p_1'$ at a Join gate have disjoint non-empty model sets on $\mathrm{sub}(t)$ and therefore represent distinct child gates, never creating duplicate parallel edges in $D^0$).
   Hence distinct disjuncts of every $\lor$-gate accept disjoint sets of assignments to $\operatorname{sub}(t)$, i.e., $D^0$ is **deterministic**.
3. **Root & Leaf Conditions:** Since $F$ is satisfiable and $\operatorname{sub}(r) = \operatorname{var}(F)$ with $n \ge 2$, $\rho = g(r, (), ()) \notin \{\mathsf{TRUE}, \mathsf{FALSE}\}$ and $\rho$ cannot be a single leaf (every leaf uses only 1 variable, whereas $\operatorname{var}(\rho) = \operatorname{var}(F)$ has $n \ge 2$). Moreover, picking any satisfying assignment $\sigma^*$ of $F$ traces a surviving path through every $t \in V(T)$ (in particular through Forget-$v$ for every $v \in \operatorname{var}(F)$), so at least one leaf $\ell(v, \sigma^*(v))$ appears in $D^0$ for every $v \in \operatorname{var}(F)$, and by sharing $\ell(v, 0), \ell(v, 1)$ each literal labels at most one leaf.
4. **Size & Runtime:** Each $t \in V(T)$ has $\le 2^{|V_t| + |F_t|} \le 2^{w'+1}$ states $(a, p)$. Non-Join nodes create $O(2^{w'+1})$ vertices/edges; each Join node checks at most $2^{|V_t|} \cdot 2^{2|F_t|} \le 4^{w'+1}$ pairs $(a, p, p_1)$. Summing over $|V(T)| = O(w' \ell(F))$ nodes gives size and time $O(4^{w'+1} w' \ell(F)) = 2^{O(\operatorname{tw}(F))} \cdot \ell(F)$. $\square$

---

## 4. Self-Contained Conversion of Smooth d-DNNF to a $\mathcal{PC}$ CNF

We now convert $D^0$ into a CNF $F' \in \mathcal{PC}$ in time $\mathrm{poly}(|V(D^0)|) = 2^{O(\operatorname{tw}(F))} \cdot \ell(F)^{O(1)}$, giving a self-contained proof of Kučera–Savický (*Constraints* 2022, `arXiv:1909.06673`, `Thm. \ref{thm:dnnf}` & `Cor. \ref{cor:main:boolean}`, building on Abío et al. *CPAIOR* 2016 `CompletePath`).

### 4.1. Level Subdivision and Separator Cover

Let $V^0 = V(D^0)$, $E^0 = E(D^0)$, and $s_0 = |V^0|$. For each vertex $u \in V^0$, compute in $O(s_0 + |E^0|)$ time its longest-path depth $\operatorname{Level}_1(u)$ from the root $\rho$ ($\operatorname{Level}_1(\rho) = 0$; $(u, w) \in E^0 \implies \operatorname{Level}_1(u) < \operatorname{Level}_1(w)$). Let $h := \max_{u \in V^0} \operatorname{Level}_1(u) < s_0$.

Subdivide every edge $(u, w) \in E^0$ with $\operatorname{Level}_1(w) - \operatorname{Level}_1(u) \ge 2$ by inserting a chain of unary **no-operation** $\lor$-gates $z_1, \dots, z_{d-1}$ ($d = \operatorname{Level}_1(w) - \operatorname{Level}_1(u)$) at levels $\operatorname{Level}_1(u)+1, \dots, \operatorname{Level}_1(w)-1$, inheriting $\operatorname{var}(z_r) := \operatorname{var}(w)$. Call the resulting smooth d-DNNF $\Dc = (V, E)$ with $|V| \le |V^0| + h |E^0| \le s_0 + s_0 |E^0| = \mathrm{poly}(|D^0|)$. Every edge $(u, w) \in E$ now satisfies $\operatorname{Level}(w) = \operatorname{Level}(u) + 1$.

For each variable $v_i \in \operatorname{var}(F)$ ($i = 1, \dots, n$), let $V_i := \{u \in V : v_i \in \operatorname{var}(u)\}$, let $\Dc_i := \Dc[V_i]$ be its induced subgraph, let $L_i := V_i \cap \mathrm{Leaves}(\Dc)$ ($\emptyset \neq L_i \subseteq \{\ell(v_i, 0), \ell(v_i, 1)\}$), and let $d_i := \max_{u \in V_i} \operatorname{Level}(u)$. For $0 \le j \le d_i$, define:
$$S_{i, j} := \{u \in V_i : \operatorname{Level}(u) = j\} \cup \{u \in L_i : \operatorname{Level}(u) < j\}.$$
Clearly every root-to-leaf path in $\Dc_i$ either crosses level $j$ at a unique vertex $u \in V_i$ with $\operatorname{Level}(u) = j$ or terminates at a unique leaf $u \in L_i$ with $\operatorname{Level}(u) < j$; hence **$S_{i, j}$ is a separator** (meets every $\rho$-to-$L_i$ path in $\Dc_i$ in exactly one vertex), and $\bigcup_{j=0}^{d_i} S_{i, j} = V_i$. Note $n(h+1) = \mathrm{poly}(|D^0|)$ separators total, each of size $\le |V|$.

### 4.2. The CNF Encoding $\psi_p$ and Substitution

First introduce Boolean variables $\vek{v} = \{u : u \in V\}$ (identifying the leaves with domain variables $\litVar{v_i=1} := \ell(v_i, 1)$ and $\litVar{v_i=0} := \ell(v_i, 0)$, including a fresh placeholder variable for any missing $\ell(v_i, b) \notin V$). Define $\psi_p(\vek{v})$ by the unit clause $\{\rho\}$ together with:
- **(N1)** For every $\lor$-vertex $u$ with children $u_1, \dots, u_k$ ($k \ge 1$): clause $\{\overline{u}, u_1, \dots, u_k\}$ ($u \to u_1 \lor \dots \lor u_k$).
- **(N2)** For every $\land$-vertex $u$ with children $u_1, \dots, u_k$: clauses $\{\overline{u}, u_r\}$ ($u \to u_r$) for $r = 1, \dots, k$.
- **(N3)** For every $u \in V \setminus \{\rho\}$ with parents $p_1, \dots, p_k$: clause $\{\overline{u}, p_1, \dots, p_k\}$ ($u \to p_1 \lor \dots \lor p_k$).
- **(N4)** For each missing literal $\litVar{v_i = b} \notin V$: unit clause $\{\neg \litVar{v_i = b}\}$.
- **(N6)** For every $i \in \{1,\dots,n\}$ and $0 \le j \le d_i$, the prime $\mathrm{EO}(S_{i, j})$ constraint: one clause $S_{i,j}$ (At-Least-One) and binary clauses $\{\overline{u}, \overline{w}\}$ for all distinct $u, w \in S_{i,j}$ (At-Most-One).

*(No separate direct-encoding clauses $\Delta_i = \{\{\litVar{v_i=1}, \litVar{v_i=0}\}, \{\neg\litVar{v_i=1}, \neg\litVar{v_i=0}\}\}$ are needed inside $\psi_p$, because $S_{i, d_i} = L_i$ together with (N4) already implies $\Delta_i$: if $L_i$ has both literals then $\mathrm{EO}(L_i) = \Delta_i$, and if $L_i = \{\ell(v_i, b)\}$ then $\mathrm{EO}(L_i)$ gives unit $\{\litVar{v_i=b}\}$ while (N4) gives unit $\{\neg\litVar{v_i=1-b}\}$.)*

**Lemma 3 (Minimal Satisfying Subtree Bijection).**
Define a *minimal satisfying subtree* (MST) of $\Dc$ to be a subgraph $T \subseteq \Dc$ containing $\rho$ such that: (i) every $\land$-vertex $u \in T$ has all its outgoing edges $(u, w) \in E$ in $T$; (ii) every $\lor$-vertex $u \in T$ has *exactly one* outgoing edge $(u, w) \in E$ in $T$; (iii) every $u \in V(T) \setminus \{\rho\}$ has at least one incoming edge in $T$. Then:
1. For every MST $T$ and every $i \in \{1,\dots,n\}$, $T \cap \Dc_i$ is a single path from $\rho$ to a leaf in $L_i$, and hence $|V(T) \cap S_{i,j}| = 1$ for all $0 \le j \le d_i$.
2. A Boolean assignment $M: V(\psi_p) \to \{0,1\}$ satisfies $\psi_p$ iff the clauses of (N4) hold and $M^{-1}(1) \cap V$ is the vertex set $V(T)$ of an MST $T$ of $\Dc$ (uniquely recovering $T$!).
3. Because $\Dc$ is deterministic, for each satisfying assignment $\vp: \operatorname{var}(F) \to \{0,1\}$ of $F$ there is a **unique** MST $T(\vp)$ whose leaves agree with $\vp$, and conversely every MST yields a satisfying assignment of $F$ via its leaves.

*Proof.* (1) At any $u \in T \cap \Dc_i$: if $u$ is $\land$, decomposability puts exactly one child of $u$ in $V_i$; if $u$ is $\lor$, smoothness puts the unique $T$-child of $u$ in $V_i$. Thus starting at $\rho \in V_i$, $T \cap \Dc_i$ traces a unique maximal path $P_i$ to a leaf in $L_i$. If some $w \in (T \cap V_i) \setminus P_i$ existed, following incoming edges of $T$ backward from $w$ (all predecessors in $\Dc$ of $V_i$ lie in $V_i$, and each $u \in T \setminus \{\rho\}$ has a parent in $T$) would reach $\rho$, creating a branching vertex on $P_i$, impossible! Since $S_{i,j}$ is a separator in $\Dc_i$, $|P_i \cap S_{i,j}| = 1$.
(2) Clearly any MST $T$ satisfies $\{\rho\}$, (N1)–(N3), and (by part 1) (N6). Conversely, let $U := M^{-1}(1) \cap V$. By $\{\rho\}$ and (N1)–(N3), $\rho \in U$, every $\land$-node in $U$ keeps all children in $U$, every $\lor$-node in $U$ keeps $\ge 1$ child in $U$, and every $u \in U \setminus \{\rho\}$ has $\ge 1$ parent in $U$. Could an $\lor$-node $u \in U$ have two distinct children $w_1 \neq w_2$ in $U$? Pick any $v_i \in \operatorname{var}(w_1) = \operatorname{var}(w_2)$ (by smoothness). Since $\operatorname{Level}(w_1) = \operatorname{Level}(w_2) = \operatorname{Level}(u) + 1 =: j$, both $w_1, w_2 \in S_{i, j}$, violating (N6)'s AMO clause $\{\overline{w_1}, \overline{w_2}\}$! Thus $U$ induces an MST $T$ (with all edges inside $U$ whose upper endpoint is in $U$, hence unique).
(3) By induction on gates, an assignment $\vp \in \mathcal{T}(\operatorname{var}(F))$ satisfies $\Dc$ iff an MST compatible with $\vp$ exists, and at every $\lor$-gate reached from $\rho$ compatibility with $\vp$ selects at most one child (by determinism of $D^0$, preserved by unary no-op subdivision), making $T(\vp)$ unique. $\square$

**Lemma 4 (URC and Negative-Literal Completeness of $\psi_p$).**
Observe that clauses (N4) only touch variables absent from $V$, so they are variable-disjoint from $\psi_p(\vek{v}) \setminus \text{(N4)}$. For any partial assignment $\alpha \subseteq \operatorname{lit}(V)$ with $\psi_p \land \alpha \not\vdash_1 \bot$:
1. $\psi_p \land \alpha$ is satisfiable;
2. More generally, if $v_0 \in V$ satisfies $\psi_p \land \alpha \not\vdash_1 \overline{v_0}$, then $\psi_p \land \alpha \land v_0$ is satisfiable.

*Proof.* (1) follows from (2) by $v_0 = \rho$. For (2), set $V' := \{u \in V : \psi_p \land \alpha \not\vdash_1 \overline{u}\}$. Since unit $\{\rho\} \in \psi_p$ and $\psi_p \land \alpha \not\vdash_1 \bot$, $\rho \in V'$; by hypothesis $v_0 \in V'$.
- **Backward path $P$ from $\rho$ to $v_0$ in $V'$:** Starting at $v_0$, for any $u \in V' \setminus \{\rho\}$, clause (N3) for $u$ guarantees at least one parent $p \in V'$ (else $\psi_p \land \alpha \vdash_1 \overline{u}$). Repeating produces a directed path $P = (\rho = w_0, \dots, w_r = v_0)$ inside $V'$.
- **Forward MST $T$ in $V'$ containing $P$:** Start $T$ at $\{\rho\}$ and greedily expand every non-leaf vertex $u \in T$:
  - if $u$ is $\lor$: if $u \in P \setminus \{v_0\}$, add its $P$-successor $w_{q+1} \in V'$; otherwise add any child $w \in V'$ of $u$ (exists by (N1) for $u$, since $u \in V'$);
  - if $u$ is $\land$: add all children $w$ of $u$ (all lie in $V'$ by (N2) for $u$, since $u \in V'$).
  This terminates (since $\Dc$ is a DAG) at an MST $T \subseteq \Dc[V']$ containing $P$, hence containing $v_0$.
- **Consistency with $\alpha$:** By Lemma 3, $M_T$ (setting $u \mapsto 1 \iff u \in V(T)$) satisfies $\psi_p$ and $M_T(v_0) = 1$. If $\overline{u} \in \alpha$, then $u \notin V'$, so $u \notin V(T)$ and $M_T(\overline{u}) = 1$. If $u \in \alpha$ (positive literal, $u \in V$): if $u = \rho$ then $\rho \in T$; otherwise pick $i$ with $u \in V_i$ and a separator $S_{i,j} \ni u$. By AMO in (N6) for $S_{i,j}$, unit propagation from $u \in \alpha$ derives $\overline{w}$ for every $w \in S_{i,j} \setminus \{u\}$, so $(S_{i,j} \setminus \{u\}) \cap V' = \emptyset$. By Lemma 3(1), $V(T) \cap S_{i,j} \neq \emptyset$, forcing $u \in V(T)$, so $M_T(u) = 1$. Hence $M_T \models \psi_p \land \alpha \land v_0$. $\square$

**Lemma 5 ($\psi_p(\vek{v}) \in \mathcal{PC}$).**
For every $\alpha \subseteq \operatorname{lit}(V(\psi_p))$ with $\psi_p \land \alpha \not\vdash_1 \bot$ and every literal $l$ such that $\psi_p \land \alpha \not\vdash_1 l$, the formula $\psi_p \land \alpha \land \overline{l}$ is satisfiable. Hence $\psi_p \in \mathcal{PC}$.

*Proof.* A missing leaf variable $z = \litVar{v_i=b} \notin V$ occurs only in the unit clause $\{\overline{z}\} \in \text{(N4)}$, so unit propagation immediately derives $\overline{z}$ (hence $l \neq \overline{z}$); if $l = z$, then $\overline{l} = \overline{z}$ already holds in every model of the satisfiable formula $\psi_p \land \alpha$ (by Lemma 4(1)). Otherwise, $l \in \operatorname{lit}(V)$ on vertex $u \in V$.
- If $l = \overline{u}$, then $\overline{l} = u$ and Lemma 4(2) with $v_0 = u$ directly shows $\psi_p \land \alpha \land u$ is satisfiable.
- If $l = u$, Lemma 4(1) gives $\psi_p \land \alpha \in \mathcal{SAT}$, so if $\psi_p \land \alpha \vdash_1 \overline{u}$ then $\psi_p \land \alpha \models \overline{u}$, making $\psi_p \land \alpha \land \overline{u}$ satisfiable. Assume therefore $\psi_p \land \alpha \not\vdash_1 u$ and $\psi_p \land \alpha \not\vdash_1 \overline{u}$. Pick $i$ with $u \in V_i$ and separator $S_{i,j} \ni u$. Notice $|S_{i,j}| \ge 2$ (otherwise $S_{i,j} = \{u\}$ is a unit clause in (N6), forcing $\vdash_1 u$). If every $u' \in S_{i,j} \setminus \{u\}$ had $\psi_p \land \alpha \vdash_1 \overline{u'}$, then the ALO clause $S_{i,j}$ in (N6) would derive $u$; if some $u' \in S_{i,j} \setminus \{u\}$ had $\psi_p \land \alpha \vdash_1 u'$, then AMO $\{\overline{u'}, \overline{u}\}$ in (N6) would derive $\overline{u}$. Thus there exists $u' \in S_{i,j} \setminus \{u\}$ with $\psi_p \land \alpha \not\vdash_1 \overline{u'}$. By Lemma 4(2) applied to $v_0 = u'$, $\psi_p \land \alpha \land u'$ is satisfiable; any model satisfies $\{\overline{u'}, \overline{u}\} \in \text{(N6)}$, hence satisfies $\overline{u}$. $\square$

### 4.3. Binary Substitution, Tautology Removal, and Final Bounds

Now substitute $\litVar{v_i=1} \gets v_i$ and $\litVar{v_i=0} \gets \overline{v_i}$ in $\psi_p$ (for $i = 1, \dots, n$) to obtain $\theta'$, and let $X^*(F) \in \mathcal{CLS}$ be obtained from $\theta'$ by deleting every tautological clause $C$ (having $C \cap \overline{C} \neq \emptyset$).

**Lemma 6 (Preservation of $\mathcal{PC}$, Complement-Freeness, and Sat-Recognition).**
1. $X^*(F) \in \mathcal{CLS}$ is a CNF-representation of $F$ with $\operatorname{var}(X^*(F)) \supseteq \operatorname{var}(F)$.
2. $X^*(F) \in \mathcal{PC}$.
3. $X^*(F)$ has sat-recognition via $\operatorname{r}_1$ with respect to $\operatorname{var}(F)$ (hence is an absolute forcing representation of $F$).

*Proof.* Let $\Delta := \bigwedge_{i=1}^n \big(\{\litVar{v_i=1}, \litVar{v_i=0}\} \land \{\neg\litVar{v_i=1}, \neg\litVar{v_i=0}\}\big)$, and define the literal homomorphism $s$ on $\operatorname{lit}(V(\psi_p))$ by $s(\litVar{v_i=1}) := v_i$, $s(\litVar{v_i=0}) := \overline{v_i}$, $s(\overline{z}) := \overline{s(z)}$, and $s(u) := u$ on all non-leaf vertices $u$. Since $\psi_p \models \Delta$, we have $\psi_p \equiv \psi_p \land \Delta \in \mathcal{PC}$ (adding logical consequences preserves $\mathcal{PC}$), and $\theta' = \{s(C) : C \in \psi_p\}$ (viewing each clause as a set of literals under $s$).
1. Since $\Delta$ enforces $\litVar{v_i=0} \leftrightarrow \neg \litVar{v_i=1}$ and $s$ replaces $\litVar{v_i=1}$ by $v_i$ and $\litVar{v_i=0}$ by $\overline{v_i}$, $\theta'$ has the exact same models as $\psi_p \land \Delta$ under $v_i = \litVar{v_i=1}$ and is therefore a CNF-representation of $f_F$ over $\operatorname{var}(F)$. Moreover, for every $i \in \{1,\dots,n\}$, either both $\ell(v_i,0), \ell(v_i,1) \in V$ (appearing in $N_3$ or $N_1/N_2$ clauses with inner variables) or one is missing and (N4) produces unit $\{v_i\}$ or $\{\overline{v_i}\}$ in $\theta'$; thus $v_i \in \operatorname{var}(X^*(F))$.
2. To prove $\theta' \in \mathcal{PC}$, take any partial assignment $\alpha$ over $\operatorname{var}(\theta')$ and literal $l \in \operatorname{lit}(\operatorname{var}(\theta'))$ such that $\theta' \land \alpha \models l$. Let $\alpha'$ and $l'$ be their preimages over $\operatorname{var}(\psi_p) \setminus \{\litVar{v_i=0} : i \in [n]\}$ (replacing $v_i$ by $\litVar{v_i=1}$, so $s(\alpha') = \alpha$ and $s(l') = l$). Since $(\psi_p \land \Delta) \land \alpha' \models l'$ and $\psi_p \land \Delta \in \mathcal{PC}$, there is a unit-propagation derivation $q_1, \dots, q_t$ (ending in $q_t = l'$ or $q_t = \bot$) from $(\psi_p \land \Delta) \land \alpha'$. We prove by induction on $k = 1, \dots, t$ that either $\theta' \land \alpha \vdash_1 \bot$ or $\theta' \land \alpha \vdash_1 s(q_k)$ (taking $s(\bot) := \bot$):
   - *Unit from $\alpha'$:* $s(q_k) \in \alpha$, immediate.
   - *Clause $C = \{a, b\} \in \Delta$:* Here $s(a) = \overline{s(b)}$, so $s(\overline{a}) = s(b)$ and $s(\overline{b}) = s(a)$. If $\overline{a}$ was already derived to yield $q_k = b$, then $s(q_k) = s(\overline{a})$ is already derived by the induction hypothesis; if both $\overline{a}, \overline{b}$ were derived to yield $q_k = \bot$, then both $s(\overline{a})$ and $\overline{s(\overline{a})}$ are already derived, giving $\theta' \land \alpha \vdash_1 \bot$.
   - *Clause $C \in \psi_p$:* Every literal $x \in C$ falsified before step $k$ has $\overline{s(x)}$ already derived in $\theta' \land \alpha$ by the induction hypothesis. If $s(C)$ is non-tautological (even if two distinct literals of $C$ collide to one literal under $s$, falsifying one forces $\bot$ if the other is $q_k$), the clause $s(C) \in \theta'$ immediately unit-propagates $s(q_k)$ or $\bot$. If $s(C)$ is tautological (containing $\{v_i, \overline{v_i}\}$ from both $\litVar{v_i=1}, \litVar{v_i=0}$, or their negations, appearing in $C$), then either both partner literals were falsified before step $k$ (so both $\overline{v_i}$ and $v_i$ are already derived, yielding $\theta' \land \alpha \vdash_1 \bot$) or one was falsified and the other is $q_k$ (so $s(q_k)$ equals the already-derived negation of its partner).
   At $k = t$, since $s(l') = l$, we obtain $\theta' \land \alpha \vdash_1 l$ or $\theta' \land \alpha \vdash_1 \bot$. Thus $\theta' \in \mathcal{PC}$.
3. Deleting tautological clauses $C$ ($C \cap \overline{C} \neq \emptyset$) from $\theta'$ gives a valid complement-free clause-set $X^*(F) \in \mathcal{CLS}$ with identical models. Under any consistent partial assignment $\alpha$, a tautological clause has either at least one true literal (if $\operatorname{var}(C \cap \overline{C}) \cap \operatorname{var}(\alpha) \neq \emptyset$) or at least two unassigned literals (otherwise), so it can never become empty or unit during $\operatorname{r}_1$. Hence $\operatorname{r}_1(\alpha * X^*(F)) = \operatorname{r}_1(\alpha * \theta')$ for every $\alpha \in \mathcal{PASS}$, proving $X^*(F) \in \mathcal{PC}$.
4. Finally, for sat-recognition: if $\vp \in \mathcal{T}(\operatorname{var}(F))$ satisfies $F$, then by Lemma 3(3), $\vp * X^*(F)$ has a unique satisfying assignment on $\operatorname{var}(X^*(F)) \setminus \operatorname{var}(F)$ (the indicator of the unique MST $T(\vp)$). Thus every auxiliary variable is forced by $\vp * X^*(F)$, i.e., $\operatorname{r}_{\infty}(\vp * X^*(F)) = \top$. Since $X^*(F) \in \mathcal{PC}$, $\operatorname{r}_1(\vp * X^*(F)) = \operatorname{r}_{\infty}(\vp * X^*(F)) = \top$. $\square$

### 4.4. Total Complexity Summary

- Preprocessing & Gaussian elimination: $O(\ell(F)^3)$ time.
- Tree decomposition of $B(F)$ (`Korhonen 2021`) + nice tree decomposition: $2^{O(\operatorname{tw}(F))} \cdot \ell(F)$ time, width $w' \le 2\operatorname{tw}(F) + 1$.
- Smooth d-DNNF $D^0$ construction (Lemma 2): $2^{O(\operatorname{tw}(F))} \cdot \ell(F)$ size and time.
- Subdivision $\Dc$, separators, clauses (N1)–(N4), (N6), substitution, and tautology filtering: at most $O(|V|^2 + n|V|^2 + |E|) = \mathrm{poly}(|D^0|) = 2^{O(\operatorname{tw}(F))} \cdot \ell(F)^{O(1)}$ time and literal occurrences.

Hence $X^*$ runs in total time $2^{O(\operatorname{tw}(F))} \cdot \ell(F)^{O(1)} \le 2^{O(c(F))} \cdot \ell(F)^{O(1)}$ and outputs $X^*(F) \in \mathcal{PC}$, settling both `Conjecture \ref{con:relxorcnfptw}` and `Conjecture \ref{con:relxorcnfp}`. $\blacksquare$
