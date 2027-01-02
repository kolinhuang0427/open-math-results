# No Polynomial Kernel for `Graph Motif` Parameterized by Cluster Editing Number

**Answer (Q2):** **Yes** — unless $\mathrm{NP} \subseteq \mathsf{coNP}/\mathrm{poly}$, `Graph Motif` parameterized by the **cluster editing number** $\mathrm{ce}(G)$ admits **no polynomial compression** (and hence no polynomial kernel). This holds even when restricted to **connected** input graphs, **colorful** motifs (every color in $M$ has multiplicity $1$), and instances accompanied by an explicit optimal cluster-editing set of exact size $\mathrm{ce}(G)$.

**Scope boundary (Q1 remains open):** The source paper asks two separate open questions (*IPEC 2015* VoR §5, p. 329): Q1 (parameterized complexity of `Graph Motif` by maximum independent set size $\alpha(G)$) and Q2 (existence of a polynomial kernel for parameter cluster editing number $\mathrm{ce}(G)$). This proof resolves **Q2 only**; **Q1 remains open**.

**Target:** [TARGET.md](TARGET.md) · **Verifier:** [verify.py](verify.py) (standalone pure-integer verifier using strictly `ast`, `signal`, `sys`, zero floating point, hardened `ast_self_audit()`, single exact `//` at `L109` [`comb`]; SHA-256 `ad29bf91a6e375fceeef9f90eb378e0bde7b23e125fc0ba6953d4d89e1905de7`, `3918` AST nodes, `540` lines; `ALL_CHECKS_PASSED`, `RC=0`)  
**Source:** Édouard Bonnet and Florian Sikora, *The Graph Motif Problem Parameterized by the Structure of the Input Graph*, *IPEC 2015*, LIPIcs **43**:319–330 (`doi:10.4230/LIPIcs.IPEC.2015.319`, `arXiv:1503.05110v3`; §5 p. 329, §2 pp. 320–321, Theorem 7 pp. 326–327).

---

## 1. Exact Problem Statement and Preliminaries

Verbatim open questions (*IPEC 2015* VoR §5 *Conclusion and open problems*, p. 329):

> Figure 1 sums up the parameterized complexity landscape of Graph Motif with respect to structural parameters. For parameter maximum independent set the complexity status of Graph Motif remains unknown. Even when the problem is in FPT, polynomial kernels tend to be unlikely; be it for the natural parameter even on comb graphs or for the vertex cover number or the distance to clique. Is it the case for parameter cluster editing number?

- **`Graph Motif` (VoR Abstract p. 319; §2 pp. 320–321):** Given a graph $G = (V, E)$ with vertex coloring $c : V \to \mathcal{C}$ and a color multiset $M$ over $\mathcal{C}$, decide whether there exists $R \subseteq V$ such that $G[R]$ is connected and the multiset $c(R)$ equals $M$. The motif is *colorful* if every color in $M$ has multiplicity $1$.
- **Cluster editing number $\mathrm{ce}(G)$:** The minimum cardinality $|F|$ of a set $F \subseteq \binom{V}{2}$ of unordered vertex pairs (allowing both edge deletions and edge additions) such that the symmetric difference $G \triangle F$ is a *cluster graph* (a disjoint union of cliques — equivalently, a graph with no induced $P_3$).
- **Cross-composition framework (Bodlaender–Jansen–Kratsch, *SIAM J. Discrete Math.* **28**(1):277–305, 2014; invoked in VoR Theorem 7, pp. 326–327, and recalled in `arXiv:1503.05110v3` §2):**
  - An equivalence relation $\mathcal{R}$ on $\Sigma^*$ is *polynomial* if (i) membership $(x, y) \in \mathcal{R}$ is decidable in $(|x| + |y|)^{O(1)}$ time, and (ii) for every finite $S \subseteq \Sigma^*$, $\mathcal{R}$ partitions $S$ into at most $(\max_{x \in S} |x|)^{O(1)}$ classes.
  - A language $L \subseteq \Sigma^*$ *OR-cross-composes* into a parameterized problem $Q \subseteq \Sigma^* \times \mathbb{N}$ if there exist a polynomial equivalence relation $\mathcal{R}$ and an algorithm taking $t$ $\mathcal{R}$-equivalent strings $x_0, \dots, x_{t-1}$ and producing $(x^*, k^*) \in \Sigma^* \times \mathbb{N}$ in time $\mathrm{poly}(\sum_{j=0}^{t-1} |x_j|)$ such that (i) $(x^*, k^*) \in Q \iff \exists j \in \{0, \dots, t-1\},\, x_j \in L$, and (ii) $k^* \le \mathrm{poly}(\max_j |x_j| + \log t)$.
  - **Theorem (BJK14, Corollary 3.6; `arXiv:1206.5941v1`, Corollary 2, p. 9):** If a Karp-$\mathrm{NP}$-hard language $L$ OR-cross-composes into $Q$, then $Q$ admits no polynomial compression (and in particular no polynomial kernel) unless $\mathrm{NP} \subseteq \mathsf{coNP}/\mathrm{poly}$.

*(Note: we use **Exact Cover by 3-Sets (`X3C`)**, which is Karp-$\mathrm{NP}$-complete by Garey and Johnson (1979), problem `[SP2]`.)*

---

## 2. Theorem and Proof

**Theorem 1.** `Colorful Graph Motif` on connected graphs, parameterized by cluster editing number $\mathrm{ce}(G)$ (even when an optimal cluster-editing set of size $\mathrm{ce}(G)$ is given as part of the input), admits no polynomial compression — hence no polynomial kernel — unless $\mathrm{NP} \subseteq \mathsf{coNP}/\mathrm{poly}$.

### Step 1: Polynomial Equivalence Relation $\mathcal{R}$

An instance of `X3C` is a pair $(X, \mathcal{S})$ with $|X| = 3q$ ($q \in \mathbb{N}$) and $\mathcal{S} \subseteq \binom{X}{3}$ (a collection of distinct $3$-element subsets of $X$), asking whether there exist $q$ pairwise disjoint sets in $\mathcal{S}$ whose union is $X$.

Define $\mathcal{R}$ on $\Sigma^*$ by:
- placing all malformed strings into one dummy equivalence class;
- placing two well-formed `X3C` instances $(X_1, \mathcal{S}_1)$ and $(X_2, \mathcal{S}_2)$ into the same class if and only if $|X_1| = |X_2|$ (equivalently, the same parameter $q$).

Clearly $\mathcal{R}$ is decidable in polynomial time. On any finite set $S$ with maximum string length $L$, any well-formed instance satisfies $3q = |X| \le L$ (so $q \in \{0, 1, \dots, \lfloor L/3 \rfloor\}$), yielding at most $L + 2$ equivalence classes in total. Hence $\mathcal{R}$ is a polynomial equivalence relation.

### Step 2: Construction

Given $t \ge 1$ $\mathcal{R}$-equivalent strings $x_0, \dots, x_{t-1}$:
- If the class is the malformed dummy class, output a trivial $2$-vertex NO-instance (two adjacent vertices of color $c_1$, motif $M = \{c_2\}$; $\mathrm{ce}(G) = 0$).
- If the class has $q = 0$ ($X_j = \emptyset$, which is trivially a YES-instance of `X3C` via the empty cover), output a trivial $1$-vertex YES-instance (one vertex of color $c_1$, motif $M = \{c_1\}$; $\mathrm{ce}(G) = 0$).

Assume now $q \ge 1$. Relabel every ground set to $X_j = [3q] := \{0, \dots, 3q-1\}$. Let $s := \lceil \log_2 t \rceil \ge 0$ and $t' := 2^s$ (so $t \le t' < 2t$). For $t \le j < t'$, pad with trivial NO-instances $\mathcal{S}_j := \emptyset$. For $j \in \{0, \dots, t'-1\}$ and $i \in \{0, \dots, s-1\}$, let $b_i(j) \in \{0, 1\}$ denote the $i$-th binary digit of $j$. Let $\mathcal{T} := \binom{[3q]}{3}$, so $|\mathcal{T}| = \binom{3q}{3}$.

Construct a graph $G = (V, E)$, a coloring $c : V \to \mathcal{C}$, and a colorful motif $M \subseteq \mathcal{C}$ (every color in $M$ has multiplicity $1$) as follows:

1. **Hub:** One vertex $r$ with unique color $\rho \in M$.
2. **Bit cliques ($2s$ cliques):** For each $i \in \{0, \dots, s-1\}$ and $b \in \{0, 1\}$, create a clique $B_{i, b}$ containing a distinguished *bridge* vertex $w_{i, b}$ of color $\beta_i \in M$, with edge $(r, w_{i, b})$. (When $t = 1$, $s = 0$ and no bit cliques are created.)
3. **Slot cliques ($q\binom{3q}{3}$ cliques):** For each $\ell \in \{0, \dots, q-1\}$ and $T \in \mathcal{T}$, create a clique $C_{\ell, T}$ containing a distinguished *bridge* vertex $u_{\ell, T}$ of color $\sigma_\ell \in M$, with edge $(r, u_{\ell, T})$. For each $x \in T$, add one vertex to $C_{\ell, T}$ of color $e_x \in M$.
4. **Validity colors:** For each $j \in \{0, \dots, t'-1\}$, each $\ell \in \{0, \dots, q-1\}$, and each $T \in \mathcal{T} \setminus \mathcal{S}_j$, add a fresh color $f_{j, \ell, T}$ to $M$, and add one vertex of color $f_{j, \ell, T}$ to:
   - every bit clique $B_{i, 1 - b_i(j)}$ ($i \in \{0, \dots, s-1\}$), and
   - every slot clique $C_{\ell, T'}$ ($T' \in \mathcal{T} \setminus \{T\}$).
5. **Dummy clique padding:** Into each of the $d := 2s + q\binom{3q}{3}$ cliques $B_{i, b}$ and $C_{\ell, T}$, add two dummy vertices of an unused color $\bot \notin M$. (Thus every clique has size $\ge 3$ and contains at least one non-bridge vertex. Unlike dominating set — VoR §4.2, p. 328 — deleting all $\bot$-colored vertices produces an equivalent instance with $c(V) \subseteq M$ and $\mathrm{ce}(G - \bot) \le \mathrm{ce}(G) = d$ because cluster graphs are hereditary, so the dummy vertices never artificially deflate the parameter.)

There are no edges between distinct cliques, and $r$ is adjacent **only** to the $d$ bridge vertices. Every vertex added in steps 1–5 forms a clique inside its assigned $B_{i,b}$ or $C_{\ell,T}$. Clearly $G$ is connected.

### Step 3: Exact Parameter Bound ($\mathrm{ce}(G) = d$)

- **Upper bound ($\mathrm{ce}(G) \le d$):** Let $F_0$ be the set of the $d$ bridge edges incident to $r$. Deleting $F_0$ leaves $\{r\}$ (a $K_1$) and the $d$ disjoint cliques $B_{i,b}, C_{\ell,T}$ — a cluster graph. Thus $\mathrm{ce}(G) \le |F_0| = d$.
- **Lower bound ($\mathrm{ce}(G) \ge d$):** Enumerate the $d$ cliques as $K_1, \dots, K_d$ with bridges $p_1, \dots, p_d$. For each $a \in \{1, \dots, d\}$, pick any non-bridge vertex $v_a \in K_a$ (which exists since $|K_a| \ge 3$). The triple $\{r, p_a, v_a\}$ induces a $P_3$ in $G$ (edges $\{r, p_a\}$ and $\{p_a, v_a\}$; non-edge $\{r, v_a\}$). Because $p_a, v_a \in K_a$ are private to clique $K_a$, the $d$ sets of unordered vertex pairs
  $$P_a := \big\{\{r, p_a\},\; \{p_a, v_a\},\; \{r, v_a\}\big\} \qquad (a = 1, \dots, d)$$
  are **pairwise disjoint**. Any cluster-editing set $F \subseteq \binom{V}{2}$ (containing arbitrary edge deletions and/or additions) must destroy every induced $P_3$, hence must satisfy $|F \cap P_a| \ge 1$ for every $a \in \{1, \dots, d\}$. Therefore $|F| \ge d$.

Consequently, $\mathrm{ce}(G) = d = 2\lceil \log_2 t \rceil + q\binom{3q}{3}$ **exactly**, with explicit optimal editing set $F_0$. Because $q \le \max_j |x_j|$, we have
$$k^* := \mathrm{ce}(G) = 2\lceil \log_2 t \rceil + q\binom{3q}{3} \le O\big(\log t + (\max_j |x_j|)^4\big) = \mathrm{poly}\big(\max_j |x_j| + \log t\big).$$

### Step 4: Size and Running Time

Let $\Sigma_{\mathrm{miss}} := \sum_{j=0}^{t'-1} \sum_{\ell=0}^{q-1} |\mathcal{T} \setminus \mathcal{S}_j| \le t' q \binom{3q}{3} < 2t q \binom{3q}{3}$. Then:
- $|M| = 1 + s + q + 3q + \Sigma_{\mathrm{miss}} = 1 + s + 4q + \Sigma_{\mathrm{miss}} = \mathrm{poly}\big(\sum_{j=0}^{t-1} |x_j|\big)$.
- Exact vertex count:
  $$|V(G)| = 1 + 3d + 3q\binom{3q}{3} + \Big(s + \binom{3q}{3} - 1\Big)\Sigma_{\mathrm{miss}} = \mathrm{poly}\Big(\sum_{j=0}^{t-1} |x_j|\Big)$$
  (counting $r$, $1$ bridge + $2$ dummies per clique, $3$ element vertices per slot clique, and $s + \binom{3q}{3} - 1$ copies of each validity color $f_{j, \ell, T}$).
- Both $(G, c, M)$ and the optimal editing set $F_0$ are constructible in time $\mathrm{poly}(\sum_{j=0}^{t-1} |x_j|)$.

### Step 5: Correctness

We prove that there exists a connected induced subgraph $G[R]$ with $c(R) = M$ if and only if some $([3q], \mathcal{S}_j)$ ($0 \le j < t$) is a YES-instance of `X3C`.

**($\Rightarrow$):** Suppose $R \subseteq V(G)$ induces a connected subgraph with $c(R) = M$ (each color in $M$ appears exactly once in $R$, and $\bot$ does not appear).
1. Because $\rho$ occurs uniquely at $r$, we have $r \in R$.
2. For each clique $K_a$ ($a \in \{1, \dots, d\}$), its bridge $p_a$ is a cut-vertex separating $K_a \setminus \{p_a\}$ from $r$. By connectivity of $G[R]$ and $r \in R$, if $R \cap K_a \neq \emptyset$ then $p_a \in R$.
3. For each $i \in \{0, \dots, s-1\}$, color $\beta_i$ occurs only at $w_{i, 0}$ and $w_{i, 1}$, with multiplicity $1$ in $M$. Hence $R$ contains exactly one bridge $w_{i, b_i}$ ($b_i \in \{0, 1\}$), and by (2), $R \cap B_{i, 1 - b_i} = \emptyset$. Let $j^* \in \{0, \dots, t'-1\}$ be the unique integer with $b_i(j^*) = b_i$ for all $i \in \{0, \dots, s-1\}$ (when $s = 0$, $t' = 1$ and $j^* = 0$ is the unique element of $\{0\}$).
4. For each $\ell \in \{0, \dots, q-1\}$, color $\sigma_\ell$ occurs only at $\{u_{\ell, T} : T \in \mathcal{T}\}$, with multiplicity $1$ in $M$. Hence $R$ contains exactly one bridge $u_{\ell, T_\ell}$ ($T_\ell \in \mathcal{T}$), and by (2), $R \cap C_{\ell, T'} = \emptyset$ for all $T' \in \mathcal{T} \setminus \{T_\ell\}$.
5. For each $x \in [3q]$, color $e_x \in M$ occurs only in slot cliques $C_{\ell, T}$ with $x \in T$. By (4), $x \in \bigcup_{\ell=0}^{q-1} T_\ell$ for all $x \in [3q]$. Because each $T_\ell$ has size $3$ and $q$ such sets cover $3q$ elements, $T_0, \dots, T_{q-1}$ are pairwise disjoint and partition $[3q]$.
6. **No cross-instance mixing:** For each $\ell \in \{0, \dots, q-1\}$ and each $T \in \mathcal{T} \setminus \mathcal{S}_{j^*}$, color $f_{j^*, \ell, T} \in M$ occurs only in bit cliques $B_{i, 1 - b_i(j^*)}$ ($i \in \{0, \dots, s-1\}$) and slot cliques $C_{\ell, T'}$ ($T' \neq T$). By (3), $R$ contains no vertex from any $B_{i, 1 - b_i(j^*)}$. By (4), $R$ must therefore obtain $f_{j^*, \ell, T}$ from $C_{\ell, T_\ell}$, which forces $T_\ell \neq T$. Since this holds for every $T \in \mathcal{T} \setminus \mathcal{S}_{j^*}$, we conclude $T_\ell \in \mathcal{S}_{j^*}$ for all $\ell \in \{0, \dots, q-1\}$ simultaneously.
7. Because every padded instance $j \ge t$ has $\mathcal{S}_j = \emptyset$ (whereas $q \ge 1$ requires $T_0 \in \mathcal{S}_{j^*}$), we must have $j^* < t$, and $\{T_0, \dots, T_{q-1}\} \subseteq \mathcal{S}_{j^*}$ is an exact cover of $[3q]$.

**($\Leftarrow$):** Suppose some $j^* \in \{0, \dots, t-1\}$ admits an exact cover $\{T_0, \dots, T_{q-1}\} \subseteq \mathcal{S}_{j^*}$ of $[3q]$. Build $R \subseteq V(G)$ by selecting:
- $r$ (color $\rho$);
- $w_{i, b_i(j^*)}$ for each $i \in \{0, \dots, s-1\}$ (color $\beta_i$);
- $u_{\ell, T_\ell}$ for each $\ell \in \{0, \dots, q-1\}$ (color $\sigma_\ell$);
- for each $x \in [3q]$, the unique vertex of color $e_x$ in the unique slot clique $C_{\ell, T_\ell}$ with $x \in T_\ell$;
- for each $f_{j, \ell, T} \in M$ with $j \neq j^*$: since distinct $j, j^* \in \{0, \dots, 2^s - 1\}$ differ in at least one binary digit (vacuous when $s = 0$, as no $j \neq j^*$ exists), let $i$ be the least index with $b_i(j^*) \neq b_i(j)$, so $b_i(j^*) = 1 - b_i(j)$, and select the vertex of color $f_{j, \ell, T}$ in $B_{i, b_i(j^*)}$;
- for each $f_{j^*, \ell, T} \in M$: by construction $T \in \mathcal{T} \setminus \mathcal{S}_{j^*}$, while $T_\ell \in \mathcal{S}_{j^*}$, so $T_\ell \neq T$; select the vertex of color $f_{j^*, \ell, T}$ in $C_{\ell, T_\ell}$.

Every color in $M$ is selected exactly once (and no vertex of color $\bot$ is selected), so $c(R) = M$. Every selected non-bridge vertex belongs to a clique whose bridge is selected, and every selected bridge is adjacent to $r \in R$, so $G[R]$ is connected. $\square$

### Conclusion

By Bodlaender–Jansen–Kratsch (*SIAM J. Discrete Math.* **28**(1):277–305, 2014), Corollary 3.6 (`arXiv:1206.5941v1`, Corollary 2, p. 9), `Colorful Graph Motif` on connected graphs parameterized by cluster editing number $\mathrm{ce}(G)$ (with or without a provided optimal cluster-editing set) has no polynomial compression, and hence no polynomial kernel, unless $\mathrm{NP} \subseteq \mathsf{coNP}/\mathrm{poly}$. $\square$

---

## 3. Verification Status

- Verified by standalone pure-integer [verify.py](verify.py) (`ast`, `signal`, `sys` only; zero floating point; hardened `ast_self_audit()`; single exact `//` at `L109`; SHA-256 `ad29bf91a6e375fceeef9f90eb378e0bde7b23e125fc0ba6953d4d89e1905de7`, `3918` AST nodes, `540` lines): `SUITE_BONNET_CROSS_COMP=PASS total=25 yes=15 no=10 q1_lit_crosscheck=13 q2_mixing_traps=2`, `ALL_CHECKS_PASSED` (`RC=0`), confirming exact `|M|`, `|V|`, optimal cluster-editing witness $F_0$ plus $d$ pair-disjoint induced $P_3$s, literal `q=1` cross-checks, and `q=2` cross-instance mixing traps.
- **Q1 (maximum independent set $\alpha(G)$)** is explicitly **not** addressed by this proof and remains open.
