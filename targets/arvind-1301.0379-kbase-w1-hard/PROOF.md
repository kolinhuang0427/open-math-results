# Proof: `k-BASE` (`k-Base-Size`) Is $\mathsf{W}[1]$-Hard Even for Faithful Elementary Abelian $2$-Groups

**Target:** Vikraman Arvind, *"The Parameterized Complexity of some Permutation Group Problems"* (`arXiv:1301.0379v2 [cs.CC]`, Jan 17, 2013), Abstract (ll. 121–129) and Section 3 (`\label{sec3}`, ll. 541–554).

**Context relative to `arXiv:1606.04383` / *ACM TOCT* 14(2) (2022):** Arvind, Fuhlbrück, Köbler, Kuhnert, and Rattan (*MFCS 2016*, `arXiv:1606.04383v1`; *ACM Trans. Comput. Theory* **14**(2), Art. 9, 2022, `DOI:10.1145/3558077`) proved that `k-Base-Size` and the colored-graph fixing-number problem `k-Rigid` are $\mathsf{MINI}[1]$-hard even for elementary abelian $2$-groups, via a reduction from `Mini-3SAT`. Since $\mathsf{MINI}[1] \subseteq \mathsf{W}[1]$ with no known reverse inclusion, that established $\notin \mathsf{FPT}$ assuming the Exponential Time Hypothesis (ETH), but did **not** establish $\mathsf{W}[1]$-hardness. Theorem 1 below proves $\mathsf{W}[1]$-hardness directly under $\le_m^{\mathrm{fpt}}$-reductions from `Multicolored k-Clique`, resolving the exact `"is W[1]-hard"` clause of `arXiv:1301.0379v2` under the weaker assumption $\mathsf{FPT} \neq \mathsf{W}[1]$ (without ETH). (Note: our reduction sets $k' = \binom{k}{2}$, giving an ETH lower bound of $N^{o(\sqrt{k'})}$, whereas `1606.04383` gives $N^{o(k)}$; we do not claim $\mathsf{W}[1]$-membership.)

---

## Theorem 1 (`k-BASE` Is $\mathsf{W}[1]$-Hard for Elementary Abelian $2$-Groups)

The parameterized problem **`k-BASE`** — given a permutation group $G = \langle S \rangle \le S_N$ by generators and an integer parameter $k'$, decide whether there exists a subset $B \subseteq [N]$ of size $|B| \le k'$ whose pointwise stabilizer $G_B = \{g \in G : g(x) = x \text{ for all } x \in B\}$ is trivial — is **$\mathsf{W}[1]$-hard** under parameterized many-one ($\le_m^{\mathrm{fpt}}$) reductions, **even when restricted to faithful elementary abelian $2$-groups $G \cong \mathbb{F}_2^D \le S_N$ given by their $D$ standard-basis generators** (and equivalently whether one asks for a base of size *at most* $k'$ or *exactly* $k'$).

### Proof

We give a polynomial-time parameterized many-one reduction from **`Multicolored k-Clique`**, which is $\mathsf{W}[1]$-complete (Fellows–Hermelin–Rosamond–Vialette, *Theoret. Comput. Sci.* **410**(1):53–61, 2009; Cygan et al., *Parameterized Algorithms*, Theorem 13.7):

- **Input:** An integer $k \ge 1$ (parameter) and a simple $k$-partite graph $H = (V_1 \sqcup \dots \sqcup V_k, E)$ with $|V_i| = n$ for every $i \in [k]$ (if parts have unequal sizes, pad smaller parts with isolated vertices to size $n = \max_i |V_i|$) and no edges within any $V_i$. Let $E_{i,j}$ denote the set of edges between $V_i$ and $V_j$ for $1 \le i < j \le k$.
- **Question:** Does there exist a tuple $(v_1, \dots, v_k) \in V_1 \times \dots \times V_k$ such that $\{v_i, v_j\} \in E_{i,j}$ for all $1 \le i < j \le k$?

Let $(G_{\mathrm{yes}}, 1)$ be the fixed trivial YES-instance with $G_{\mathrm{yes}} = \langle (1, 2) \rangle \cong \mathbb{F}_2^1 \le S_2$ (base $\{1\}$ of size $1$) and $(G_{\mathrm{no}}, 1)$ be the fixed trivial NO-instance with $G_{\mathrm{no}} = \langle (1, 2), (3, 4) \rangle \cong \mathbb{F}_2^2 \le S_4$ (no base of size $\le 1$, since every single point leaves one transposition fixing it). Both are faithful elementary abelian $2$-groups given by standard-basis generators.

#### Step 1: Trivial Cases
If $k \le 2$ or $n \le 1$, decide $(H, k)$ directly in $O(k^2 n^2 + |H| + k)$ time (immediately outputting NO if $n = 0$ or any part $V_i$ is empty; otherwise checking whether $H$ has a vertex if $k=1$, an edge if $k=2$, or is $K_k$ if $n=1$) and output $(G_{\mathrm{yes}}, 1)$ or $(G_{\mathrm{no}}, 1)$ accordingly.

Assume henceforth that **$k \ge 3$ and $n \ge 2$**. If $E_{i,j} = \emptyset$ for any pair $1 \le i < j \le k$, output $(G_{\mathrm{no}}, 1)$.

#### Step 2: Coordinate Universe $[D]$ and Edge Subsets $H_e$
Set
$$
q := \lceil \log_2 n \rceil \ge 1, \qquad k' := \binom{k}{2} \ge 3, \qquad s := 1 + 4q, \qquad D := k' \cdot s = \binom{k}{2}(1 + 4q).
$$
For each color $i \in [k]$, identify $V_i$ with $\{0, 1, \dots, n-1\}$ and associate to each vertex $u \in V_i$ its unique $q$-bit binary encoding $b(u) = (b_0(u), \dots, b_{q-1}(u)) \in \{0, 1\}^q$. Since $n \le 2^q$, distinct vertices in $V_i$ have distinct encodings.

For each color $i \in [k]$, fix an arbitrary bijection $\phi_i : \mathbb{Z}_{k-1} \to [k] \setminus \{i\}$ (ordering the remaining $k - 1$ colors cyclically around $i$, with arithmetic in $\mathbb{Z}_{k-1}$ taken modulo $k - 1$).

Define the coordinate set $\mathcal{C}$ of cardinality $D$ as the disjoint union of:
1. **Selector coordinates:** one coordinate $\sigma_{i,j}$ for each pair $1 \le i < j \le k$ ($\binom{k}{2}$ coordinates in total).
2. **Consistency-slot coordinates:** for each color $i \in [k]$ and each $t \in \mathbb{Z}_{k-1}$, a block
   $$
   P_{i,t} := \bigl\{ p^{(i,t)}_{r,0},\; p^{(i,t)}_{r,1} : r \in \{0, \dots, q-1\} \bigr\}
   $$
   of $2q$ distinct coordinates. The total number of slot coordinates is $k(k-1)\cdot 2q = 4q \binom{k}{2}$.

Hence $|\mathcal{C}| = \binom{k}{2} + 4q\binom{k}{2} = \binom{k}{2}(1 + 4q) = D$. Identify $\mathcal{C}$ with $[D]$ by any fixed polynomial-time bijection.

For each $i \in [k]$, $t \in \mathbb{Z}_{k-1}$, and $u \in V_i$, define the two $q$-element subsets of $P_{i,t}$:
$$
A_{i,t}(u) := \bigl\{ p^{(i,t)}_{r,\, b_r(u)} : r \in \{0, \dots, q-1\} \bigr\},
\qquad
B_{i,t}(u) := \bigl\{ p^{(i,t)}_{r,\, 1 - b_r(u)} : r \in \{0, \dots, q-1\} \bigr\}.
$$
Observe that $A_{i,t}(u) \sqcup B_{i,t}(w) = P_{i,t}$ if and only if $b_r(u) \neq 1 - b_r(w)$ for every $r \in \{0, \dots, q-1\}$, i.e., $b(u) = b(w)$, i.e., **$u = w$**.

Now for every edge $e = \{u, v\} \in E_{i,j}$ (with $1 \le i < j \le k$, $u \in V_i$, $v \in V_j$), let $t := \phi_i^{-1}(j) \in \mathbb{Z}_{k-1}$ and $t' := \phi_j^{-1}(i) \in \mathbb{Z}_{k-1}$, and define the coordinate subset
$$
H_e := \{\sigma_{i,j}\} \;\cup\; B_{i,\,t-1}(u) \;\cup\; A_{i,\,t}(u) \;\cup\; B_{j,\,t'-1}(v) \;\cup\; A_{j,\,t'}(v) \;\subseteq\; \mathcal{C}.
$$

**Claim 1.** For every $e \in E$, we have $|H_e| = s = 1 + 4q$. Moreover, the map $e \mapsto H_e$ is injective.

*Proof of Claim 1.* Since $k \ge 3$, we have $k - 1 \ge 2$, so $t - 1 \not\equiv t \pmod{k-1}$ and $t' - 1 \not\equiv t' \pmod{k-1}$. Since $i \neq j$, the four blocks $P_{i,t-1}, P_{i,t}, P_{j,t'-1}, P_{j,t'}$ are pairwise disjoint and disjoint from $\{\sigma_{i,j}\}$. Each of the four subsets $B_{i,t-1}(u), A_{i,t}(u), B_{j,t'-1}(v), A_{j,t'}(v)$ has cardinality $q$, so $|H_e| = 1 + 4q = s$. For injectivity, $H_e$ contains a unique selector coordinate $\sigma_{i,j}$ (determining $i < j$, $t$, and $t'$), and the intersections $H_e \cap P_{i,t} = A_{i,t}(u)$ and $H_e \cap P_{j,t'} = A_{j,t'}(v)$ uniquely determine $b(u)$ and $b(v)$, hence $u$ and $v$. $\square$

#### Step 3: Coverage Pre-Check and Group Construction
Compute $U := \bigcup_{e \in E} H_e \subseteq \mathcal{C}$.
- If $U \neq \mathcal{C}$, output $(G_{\mathrm{no}}, 1)$. (This is sound: as shown in Step 4 ($\Rightarrow$) below — using only the Step 2 definition of $H_e$, without assuming $U = \mathcal{C}$ — any multicolored $k$-clique yields $k'$ edges whose sets $H_e$ cover all of $\mathcal{C}$, so $U \neq \mathcal{C}$ implies no multicolored $k$-clique exists.)

Assume henceforth that $U = \mathcal{C}$. For each edge $e \in E$, create a disjoint copy $O_e := \{0, 1\}^{H_e}$ of cardinality $2^s = 2^{1+4q}$, and let
$$
\Omega := \bigsqcup_{e \in E} O_e, \qquad N := |\Omega| = |E| \cdot 2^{1+4q}.
$$
Define a group action $\rho : \mathbb{F}_2^{\mathcal{C}} \to S_\Omega$ by setting, for every $g = (g_c)_{c \in \mathcal{C}} \in \mathbb{F}_2^{\mathcal{C}}$, every $e \in E$, and every $x = (x_c)_{c \in H_e} \in O_e$,
$$
(\rho(g)(x))_c := x_c \oplus g_c \qquad \text{for all } c \in H_e,
$$
where $\oplus$ denotes addition modulo $2$ and $\rho(g)(x)$ stays in the same summand $O_e$. Let $S := \{\pi_c := \rho(\mathbf{e}_c) : c \in \mathcal{C}\}$ be the images of the $D$ standard basis vectors of $\mathbb{F}_2^{\mathcal{C}}$, and let $G := \langle S \rangle = \rho(\mathbb{F}_2^{\mathcal{C}}) \le S_\Omega$. Identify $\Omega$ with $[N]$ and output $(G = \langle S \rangle, k')$.

**Claim 2 (Group structure and faithfulness).** $G$ is a faithful elementary abelian $2$-group isomorphic to $\mathbb{F}_2^D$ with orbits $\{O_e : e \in E\}$.

*Proof of Claim 2.* For any $g, h \in \mathbb{F}_2^{\mathcal{C}}$, $(\rho(g)(\rho(h)(x)))_c = (x_c \oplus h_c) \oplus g_c = x_c \oplus (g \oplus h)_c$, so $\rho$ is a group homomorphism from the elementary abelian $2$-group $\mathbb{F}_2^{\mathcal{C}} \cong \mathbb{F}_2^D$ to $S_\Omega$. To verify injectivity (faithfulness), let $g \in \mathbb{F}_2^{\mathcal{C}}$ be nonzero, and pick $c \in \mathcal{C}$ with $g_c = 1$. Since $U = \bigcup_{e \in E} H_e = \mathcal{C}$, there exists $e \in E$ with $c \in H_e$; then for any $x \in O_e$, $(\rho(g)(x))_c = x_c \oplus 1 \neq x_c$, so $\rho(g) \neq \mathrm{id}$. Hence $G \cong \mathbb{F}_2^D$. Each $O_e$ is clearly $G$-invariant, and for any $x, y \in O_e$ setting $g_c = x_c \oplus y_c$ for $c \in H_e$ (and $0$ elsewhere) gives $\rho(g)(x) = y$, so $\{O_e : e \in E\}$ are precisely the $G$-orbits. $\square$

#### Step 4: Correctness
For any point $x \in O_e$ and any $g \in \mathbb{F}_2^{\mathcal{C}}$, we have $\rho(g)(x) = x$ if and only if $g_c = 0$ for all $c \in H_e$. Therefore, writing $e(x) \in E$ for the unique edge with $x \in O_{e(x)}$, a subset $B \subseteq \Omega$ satisfies $G_B = \{\mathrm{id}\}$ if and only if
$$
\bigcup_{x \in B} H_{e(x)} = \mathcal{C}. \tag{$\ast$}
$$

**($\Rightarrow$) Clique implies base of size $k'$.**
Suppose $(v_1, \dots, v_k) \in V_1 \times \dots \times V_k$ is a multicolored $k$-clique in $H$. For each pair $1 \le i < j \le k$, let $e_{i,j} := \{v_i, v_j\} \in E_{i,j}$, and choose one arbitrary point $x_{i,j} \in O_{e_{i,j}}$ (e.g., the all-zeros vector). Set $B := \{x_{i,j} : 1 \le i < j \le k\}$. Clearly $|B| = \binom{k}{2} = k'$ (the orbits $O_{e_{i,j}}$ are pairwise disjoint since the edges $e_{i,j}$ are distinct). We verify ($\ast$):
- Every selector coordinate $\sigma_{i,j}$ lies in $H_{e_{i,j}}$.
- Fix any color $i \in [k]$ and any slot index $t \in \mathbb{Z}_{k-1}$. Let $j_0 := \phi_i(t)$ and $j_1 := \phi_i(t+1)$ (both in $[k] \setminus \{i\}$). Writing $e_{\{i,j\}}$ for $e_{\min(i,j),\,\max(i,j)}$, we have $A_{i,t}(v_i) \subseteq H_{e_{\{i,j_0\}}}$ (since $\phi_i^{-1}(j_0) = t$) and $B_{i,t}(v_i) \subseteq H_{e_{\{i,j_1\}}}$ (since $\phi_i^{-1}(j_1) - 1 = t$). Thus $P_{i,t} = A_{i,t}(v_i) \sqcup B_{i,t}(v_i) \subseteq H_{e_{\{i,j_0\}}} \cup H_{e_{\{i,j_1\}}}$.

Hence $\bigcup_{x \in B} H_{e(x)} = \mathcal{C}$, so $B$ is a base for $G$ of size $k'$.

**($\Leftarrow$) Base of size $\le k'$ implies clique (and $|B| = k'$).**
Suppose $B \subseteq \Omega$ is a base for $G$ with $|B| \le k'$. By ($\ast$) and Claim 1,
$$
k' \cdot s = D = |\mathcal{C}| = \left|\bigcup_{x \in B} H_{e(x)}\right| \le \sum_{x \in B} |H_{e(x)}| = |B| \cdot s \le k' \cdot s.
$$
Since $s = 1 + 4q > 0$, equality holds throughout: **$|B| = k'$**, and the sets $\{H_{e(x)} : x \in B\}$ form a **partition** of $\mathcal{C}$ into $k'$ pairwise disjoint subsets of size $s$ (in particular, all $e(x)$ for $x \in B$ are distinct).

Because each $H_e$ contains exactly one selector coordinate ($\sigma_{i,j}$ when $e \in E_{i,j}$) and every $\sigma_{i,j}$ is covered exactly once, the set $\{e(x) : x \in B\}$ contains **exactly one edge** $e_{i,j} \in E_{i,j}$ for every pair $1 \le i < j \le k$.

For each color $i \in [k]$ and each $t \in \mathbb{Z}_{k-1}$, write $e_{\{i,\,\phi_i(t)\}}$ for the unique selected edge between $V_i$ and $V_{\phi_i(t)}$, and let $w_{i,t} \in V_i$ denote its endpoint in $V_i$. Observe which selected edges have $H_e \cap P_{i,t} \neq \emptyset$: an edge $e_{a,b} \in E_{a,b}$ intersects $P_{i,t}$ if and only if $i \in \{a, b\}$ and the other color $c \in \{a, b\} \setminus \{i\}$ satisfies $\phi_i^{-1}(c) \in \{t, t+1\}$. Thus **exactly two** selected edges intersect $P_{i,t}$:
- $e_{\{i,\,\phi_i(t)\}}$, contributing $A_{i,t}(w_{i,t})$, and
- $e_{\{i,\,\phi_i(t+1)\}}$, contributing $B_{i,t}(w_{i,t+1})$.

Since $\{H_{e(x)} : x \in B\}$ partitions $\mathcal{C}$, we must have $P_{i,t} = A_{i,t}(w_{i,t}) \sqcup B_{i,t}(w_{i,t+1})$, which implies $b(w_{i,t}) = b(w_{i,t+1})$, hence $w_{i,t} = w_{i,t+1}$. Since this holds for every $t \in \mathbb{Z}_{k-1}$, there is a single vertex $v_i \in V_i$ such that $w_{i,t} = v_i$ for all $t \in \mathbb{Z}_{k-1}$.

Therefore, for every pair $1 \le i < j \le k$, letting $t = \phi_i^{-1}(j)$ and $t' = \phi_j^{-1}(i)$, the two endpoints of the selected edge $e_{i,j} \in E_{i,j}$ are $w_{i,t} = v_i$ and $w_{j,t'} = v_j$, so $\{v_i, v_j\} = e_{i,j} \in E_{i,j}$. Hence $(v_1, \dots, v_k)$ is a multicolored $k$-clique in $H$.

#### Step 5: Parameterized Reduction Bounds
- **Parameter:** $k' \in \{1, \binom{k}{2}\}$, bounded by the computable function $g(k) := \max\bigl(1, \binom{k}{2}\bigr)$ of $k$ alone (satisfying standard $\le_m^{\mathrm{fpt}}$-reductions, e.g., Cygan et al. Def. 13.1 / Flum–Grohe Def. 2.1; equivalently, replacing $(G_{\mathrm{yes}}, 1)$ and $(G_{\mathrm{no}}, 1)$ with $\mathbb{F}_2^{g(k)} \le S_{2g(k)}$ and $\mathbb{F}_2^{g(k)+1} \le S_{2g(k)+2}$ yields exact parameter $k' = g(k)$ uniformly on every branch).
- **Size:** For $k \ge 3, n \ge 2$, since $q = \lceil \log_2 n \rceil$ satisfies $2^{q-1} < n \le 2^q$, we have $2^q < 2n$ and hence
  $$
  2^{1+4q} = 2 \cdot (2^q)^4 < 2 \cdot (2n)^4 = 32 n^4.
  $$
  Since $|E| \le \binom{k}{2} n^2$, the domain size satisfies
  $$
  N = |E| \cdot 2^{1+4q} < 32 \binom{k}{2} n^6.
  $$
  The generating set has size $|S| = D = \binom{k}{2}(1 + 4\lceil \log_2 n \rceil) = O(k^2 \log n)$.
- **Running time:** Constructing the coordinate bijection, checking $U = \mathcal{C}$, enumerating $\Omega$, and writing each of the $D$ permutations on $[N]$ explicitly in one-line notation takes $O(D \cdot N \log N) = O(k^4 n^6 \log^2(kn))$ time — polynomial in the input size $|H| + k$.

Therefore `k-BASE` (for both "at most $k'$" and "exact $k'$", even restricted to faithful elementary abelian $2$-groups) is $\mathsf{W}[1]$-hard under $\le_m^{\mathrm{fpt}}$-reductions. $\blacksquare$

---

## Corollary 2 (`k-Rigid` / Colored-Graph Fixing Number Is $\mathsf{W}[1]$-Hard)

Applying the bipartite encoding of `arXiv:1606.04383v1` (Theorem `fixing-mini-hard`) to the instance $(\Omega, G = \langle S \rangle, k')$ constructed above shows that **`k-Rigid`** — given a vertex-colored graph $X = (V, E_X, \mathrm{col})$ and parameter $k'$, decide whether there exists a subset $B \subseteq V$ of size $|B| \le k'$ (or equivalently $|B| = k'$, matching `1606.04383`'s exact-size formulation) whose pointwise stabilizer in $\mathrm{Aut}(X)$ is trivial — is also **$\mathsf{W}[1]$-hard**, even when $\mathrm{Aut}(X) \cong \mathbb{F}_2^D$.

### Proof

In the trivial cases output a single edge of color class size $2$ with $k'=1$ (YES) or two disjoint edges of distinct color classes of size $2$ with $k'=1$ (NO). In the non-trivial case ($U = \mathcal{C}$), define $X$ on vertex set
$$
V(X) := \Omega \;\sqcup\; \bigsqcup_{c \in \mathcal{C}} I_c, \qquad I_c := \{a_c^0, a_c^1\},
$$
giving $\Omega$ color $0$ and each pair $I_c$ its own distinct color $c \in [D]$. For every $e \in E$ and every $x = (x_c)_{c \in H_e} \in O_e$, add the edge $\{x, a_c^{x_c}\}$ for each $c \in H_e$ (no other edges). Thus $|V(X)| = N + 2D$ and $|E_X| = N \cdot s = O(k^2 n^6 \log n)$.

1. **Exact automorphism group $\mathrm{Aut}(X) \cong \mathbb{F}_2^D$.** Every $g \in \mathbb{F}_2^{\mathcal{C}}$ induces a color-preserving automorphism $\sigma_g$ that maps $a_c^b \mapsto a_c^{b \oplus g_c}$ on each $I_c$ and $x \mapsto \rho(g)(x)$ on $\Omega$: indeed $\{x, a_c^{x_c}\} \in E_X \iff \{\rho(g)(x), a_c^{x_c \oplus g_c}\} \in E_X$. Conversely, any $\sigma \in \mathrm{Aut}(X)$ preserves each color class $I_c$, hence agrees on $\bigsqcup_c I_c$ with $\sigma_g$ for a unique $g \in \mathbb{F}_2^{\mathcal{C}}$. Then $\tau := \sigma_g^{-1} \circ \sigma$ fixes every vertex of $\bigsqcup_c I_c$, so for every $x \in \Omega$ we have $N_X(\tau(x)) = N_X(x)$. Because $e \mapsto H_e$ is injective (Claim 1) and within each $O_e$ the tuple $x = (x_c)_{c \in H_e}$ is uniquely determined by $N_X(x) = \{a_c^{x_c} : c \in H_e\}$, the vertices of $\Omega$ have **pairwise distinct neighborhoods** (i.e., $X$ is twin-free on $\Omega$). Hence $\tau(x) = x$ for all $x \in \Omega$, so $\sigma = \sigma_g$.

2. **Fixing-set equivalence.** Every subset $B \subseteq \Omega$ is a fixing set of $X$ iff it is a base of $G$. Conversely, if $B \subseteq V(X)$ is any fixing set containing some vertex $a_c^b \in I_c$, note that $\sigma_g$ fixes $a_c^b$ iff $g_c = 0$. Since $U = \mathcal{C}$, choose $e \in E$ with $c \in H_e$ and choose $x \in O_e$ with $x_c = b$ (possible since $O_e = \{0,1\}^{H_e}$). Then $\sigma_g$ fixes $x$ iff $g_{c'} = 0$ for all $c' \in H_e$, which implies $g_c = 0$. Replacing $a_c^b$ by $x$ therefore yields a fixing set of size at most $|B|$ (strictly smaller if $x$ was already in $B$). Repeating for all vertices in $B \cap \bigsqcup_c I_c$ yields a fixing set $B' \subseteq \Omega$ with $|B'| \le |B|$. Hence $X$ has a fixing set of size $\le k'$ iff $G$ has a base of size $\le k'$ iff $H$ has a multicolored $k$-clique (and whenever $|B| \le k'$, we have $|B'| \le |B| \le k'$, forcing $|B'| = k'$ by Step 4 ($\Leftarrow$) and hence $|B| = k'$ as well, so the exact-size $|B| = k'$ and $|B| \le k'$ formulations coincide). $\blacksquare$
