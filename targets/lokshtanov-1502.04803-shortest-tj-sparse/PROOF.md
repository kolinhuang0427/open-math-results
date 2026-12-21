# Proof — Shortest Token Jumping (`ISR`) Reconfiguration Is FPT on Bounded-Degeneracy, Nowhere-Dense, and $K_{t,t}$-Free Graphs

**Target:** `targets/lokshtanov-1502.04803-shortest-tj-sparse/` (`arXiv:1502.04803`, *WADS 2015* LNCS 9214:506–517 `10.1007/978-3-319-21840-3_42` / *J. Comput. Syst. Sci.* 95:122–131, 2018 `10.1016/j.jcss.2018.02.004`, `bergen-is-recon.tex` L317–320).

**Answer:** **YES.** Shortest `ISR` (equivalently, shortest Token Jumping with $k$ tokens) is fixed-parameter tractable parameterized by $k$ — returning an explicit shortest reconfiguration sequence when one exists — on every $K_{t,t}$-free class, every bounded-degeneracy class, and every nowhere-dense class (and uniformly FPT in $k + d$ on $d$-degenerate graphs and in $k + t$ on $K_{t,t}$-free graphs).

## Main Result

**Theorem (Main).** Let $G = (V, E)$ be a simple $n$-vertex, $m$-edge graph, $k \ge 1$ an integer, and $I_s, I_t \subseteq V$ two $k$-independent sets of $G$. There is a deterministic algorithm that either outputs a **shortest** reconfiguration sequence from $I_s$ to $I_t$ in $R_{\mathrm{is}}(G, k-1, k)$ (equivalently, a shortest Token Jumping sequence of $k$ tokens) or correctly reports that no such sequence exists, running in:

1. **$f_{\mathrm{bic}}(k, t) \cdot (n + m)$ time** if $G$ excludes $K_{t,t}$ as a (not necessarily induced) subgraph ($t \ge 1$), for an explicit elementary computable function $f_{\mathrm{bic}}(k, t)$ (and $O(k)$ time when $t = 1$ or $k = 1$);
2. **$f_{\mathrm{deg}}(k, d) \cdot n$ linear time** if $G$ is $d$-degenerate ($d \ge 0$), for an explicit elementary computable function $f_{\mathrm{deg}}(k, d)$ (without needing $d$ as input, since the exact degeneracy $d_G \le d$ of $G$ is computable in $O(n + m)$ time by bucket-queue minimum-degree peeling; $O(k)$ time when $k = 1$ or when $d = 0$ is given, and $O(k)$ additional time after peeling when $d_G = 0$);
3. **$f_{\mathrm{bic}}(k, t(\mathscr{C})) \cdot (n + m)$ time** for every fixed nowhere-dense graph class $\mathscr{C}$, where $t(\mathscr{C}) = \max(2, |V(H_1)|)$ for a graph $H_1$ not appearing as a $1$-shallow minor in $\mathscr{C}$ (computable whenever $\mathscr{C}$ is effectively nowhere-dense).

**Immediate Corollaries (downstream open problems):**
- Settles all three `Open` entries of row **`TJO` parameterized by $k$** in Agrawal–Hait–Mouawad (`arXiv:2209.05145v1`, *JCSS* 2025 `10.1016/j.jcss.2024.103578`, `intro.tex` Table 1: Degenerate, Nowhere dense, Biclique free) — all **FPT**.
- Settles **`TJO` parameterized by $k + \ell$** (sequence length $\ell$) on biclique-free graphs (`2209.05145v1` Table 1 `L141`) — **FPT** (run the outer loop for $L = 0, 1, \dots, \min(\ell, L_{\max}^{\mathrm{bic}}(k, t) - 1)$ and answer `YES` iff a sequence of length $\le \ell$ is found).
- Settles **`TJR` (and `TJO`) parameterized by $k + t$** (biclique size $t$, denoted $\ell$ in BMP) on $K_{t,t}$-free graphs (Bousquet–Mary–Parreau, `arXiv:1706.09608v1`, *FCT* 2017, `L116`) — uniformly **FPT** by Main Theorem Part 1.

*(The proof is completely elementary and self-contained; it uses neither Grohe–Kreutzer–Siebertz FO model checking nor independence covering families.)*

---

## Step 1: Exact Equivalence of `ISR` and Token Jumping (`TJ`)

From `bergen-is-recon.tex` L247–272, a reconfiguration sequence in $R_{\mathrm{is}}(G, k-1, k)$ from $I_s$ to $I_t$ ($|I_s| = |I_t| = k \ge 1$) is a sequence $\sigma = \langle I_0, I_1, \dots, I_\ell \rangle$ of independent sets with $I_0 = I_s$, $I_\ell = I_t$, $|I_r \Delta I_{r+1}| = 1$, and $k - 1 \le |I_r| \le k$.

Since $|I_r \Delta I_{r+1}| = 1$ forces $|I_{r+1}| = |I_r| \pm 1$, the sizes strictly alternate $k, k-1, k, \dots, k$, so $\ell = 2L$ is even. For each $0 \le r < L$, $I_{2r+1} = I_{2r} \setminus \{u_r\}$ and $I_{2r+2} = I_{2r+1} \cup \{v_r\}$ for unique $u_r \in I_{2r}$ and $v_r \notin I_{2r+1}$. If $\sigma$ is shortest, then $u_r \neq v_r$ (otherwise $I_{2r+2} = I_{2r}$ and deleting $I_{2r+1}, I_{2r+2}$ strictly shortens $\sigma$), so $J_r := I_{2r}$ satisfies $J_{r+1} = (J_r \setminus \{u_r\}) \cup \{v_r\}$ with $u_r \in J_r$, $v_r \notin J_r$ — a single valid **token jump**.

Conversely, any Token Jumping sequence $\langle J_0, \dots, J_L \rangle$ of $k$-independent sets from $I_s$ to $I_t$ yields a valid `ISR` sequence of length $2L$ by inserting $J_r \cap J_{r+1}$ (a subset of $J_r$, hence an independent set of size $k - 1$) between $J_r$ and $J_{r+1}$.

Thus $\mathrm{dist}_{R_{\mathrm{is}}(G, k-1, k)}(I_s, I_t) = 2 \cdot \mathrm{dist}_{TJ}(G, I_s, I_t)$, and an optimal `ISR` sequence is obtained immediately from an optimal `TJ` sequence.

**Trivial base cases:**
- If $I_s = I_t$: return $\langle I_s \rangle$ ($L = 0$).
- If $k = 1$: return $\langle I_s, I_t \rangle$ ($L = 1$, `ISR` sequence $\langle I_s, \emptyset, I_t \rangle$).
- If $t = 1$ or $d = 0$: $G$ has no edges, so jump each vertex of $I_s \setminus I_t$ directly to a distinct vertex of $I_t \setminus I_s$ ($L = |I_s \setminus I_t| \le k$, which is optimal since each jump introduces at most one vertex of $I_t$).

Henceforth assume $k \ge 2$, $t \ge 2$ (resp. $d \ge 1$), and $I_s \neq I_t$.

---

## Step 2: Constant-in-$n$ Diameter Bound for `TJ` on $K_{t,t}$-Free Graphs

For integers $k \ge 1$, $t \ge 2$, $d \ge 1$, define:
- $R(k, t) := (t - 1) 4^t k^{2t - 1}$,
- $T(1, t) := 2t - 1$, and $T(k, t) := k \cdot R(k, t) \cdot T(k - 1, t) = (t - 1) 4^t k^{2t} T(k - 1, t)$ for $k \ge 2$,
- $T_{\mathrm{deg}}(1, d) := d + 1$, and $T_{\mathrm{deg}}(k, d) := k(2dk + 1) T_{\mathrm{deg}}(k - 1, d)$ for $k \ge 2$.

**Lemma 1 (Pairwise-non-independent $k$-set families).** Let $G$ be a simple graph and $\mathcal{F}$ a finite family of $k$-element independent sets of $G$ ($k \ge 1$) such that for all distinct $S, S' \in \mathcal{F}$, the union $S \cup S'$ is *not* an independent set in $G$ (i.e., $G[S \cup S']$ contains at least one edge).
- If $G$ is $K_{t,t}$-free ($t \ge 2$), then $|\mathcal{F}| \le T(k, t)$.
- If $G$ is $d$-degenerate ($d \ge 1$), then $|\mathcal{F}| \le T_{\mathrm{deg}}(k, d)$.

*Proof.* We induct on $k$. If $\mathcal{F} = \emptyset$ the claim is trivial, so assume $|\mathcal{F}| \ge 1$.

**Base case ($k = 1$).** Any two distinct sets $\{u\}, \{v\} \in \mathcal{F}$ satisfy $uv \in E(G)$, so $\bigcup_{S \in \mathcal{F}} S$ induces a clique $K_{|\mathcal{F}|}$. If $G$ is $K_{t,t}$-free, then $|\mathcal{F}| \le 2t - 1$ (otherwise any two disjoint $t$-subsets form a $K_{t,t}$ subgraph). If $G$ is $d$-degenerate, then $|\mathcal{F}| \le d + 1$ (otherwise $K_{d+2}$ has minimum degree $d + 1 > d$).

**Inductive step ($k \ge 2$).** Let $\mathcal{F}_0 = \{S_1, \dots, S_r\} \subseteq \mathcal{F}$ be an inclusion-maximal pairwise-disjoint subfamily ($r \ge 1$), and set $U := \bigcup_{j=1}^r S_j$, so $|U| = kr$. For every pair $1 \le j < j' \le r$, since $S_j$ and $S_{j'}$ are independent sets while $S_j \cup S_{j'}$ is not, there exists at least one edge $e_{j,j'} \in E(G)$ with one endpoint in $S_j$ and the other in $S_{j'}$. Because $S_1, \dots, S_r$ are pairwise disjoint, these $\binom{r}{2}$ edges are pairwise distinct and all belong to $G[U]$. Hence
$$|E(G[U])| \ge \binom{r}{2} = \frac{r(r - 1)}{2}.$$

- **$d$-degenerate case:** Since $G[U]$ is $d$-degenerate, $|E(G[U])| \le d |U| = dkr$ (`1502.04803` **Proposition 1**, L403–406). Thus $\frac{r(r-1)}{2} \le dkr$, which yields $r \le 2dk + 1$ and $|U| = kr \le k(2dk + 1)$.

- **$K_{t,t}$-free case ($t \ge 2$):** Set $N := |U| = kr$ and $\bar{d} := \frac{2|E(G[U])|}{N} \ge \frac{r - 1}{k}$. Double-count pairs $(v, T)$ with $v \in U$, $T \subseteq N_{G[U]}(v)$, and $|T| = t$. Since $G$ is simple and $K_{t,t}$-free, every $t$-subset $T \subseteq U$ has at most $t - 1$ common neighbors in $U$ (any $t$ common neighbors are disjoint from $T$ and form a $K_{t,t}$ subgraph with $T$). Therefore,
  $$\sum_{v \in U} \binom{\deg_{G[U]}(v)}{t} \le (t - 1) \binom{N}{t} \le (t - 1) \frac{N^t}{t!}.$$
  Define $\phi : [0, \infty) \to [0, \infty)$ by $\phi(x) = 0$ for $0 \le x < t - 1$ and $\phi(x) = \frac{1}{t!}\prod_{j=0}^{t-1}(x - j)$ for $x \ge t - 1$. Then $\phi$ is continuous, has left derivative $0$ and right derivative $\frac{1}{t} > 0$ at $x = t - 1$, satisfies $\phi''(x) = \frac{2}{t!}\sum_{0 \le a < b \le t-1} \prod_{j \notin \{a,b\}}(x - j) \ge 0$ for $x > t - 1$, and agrees with $\binom{m}{t}$ at every integer $m \ge 0$ (taking $\binom{m}{t} = 0$ for $m < t$). Hence $\phi$ is convex on $[0, \infty)$, and Jensen's inequality gives
  $$N \cdot \phi(\bar{d}) \le \sum_{v \in U} \phi(\deg_{G[U]}(v)) \le (t - 1)\frac{N^t}{t!}.$$
  Suppose for contradiction that $r > R(k, t) = (t - 1) 4^t k^{2t - 1}$. Since $t \ge 2$ and $k \ge 2$, we have $t - 1 \ge t/2$, $4^t \ge 16$, and $k^{2t-1} \ge k^3 \ge 4k$, so $R(k, t) \ge 32tk > 2kt$. Hence $r - 1 \ge R(k, t) \ge 2kt$ and $r - 1 \ge r/2$ (as $r \ge 2$). Therefore $\bar{d} \ge \frac{r-1}{k} \ge 2t > 2(t - 1)$ and $\bar{d} \ge \frac{r}{2k}$. Thus for every $0 \le j \le t - 1$, we have $\bar{d} - j \ge \bar{d} - (t - 1) \ge \bar{d}/2$, giving
  $$t! \, \phi(\bar{d}) = \prod_{j=0}^{t-1}(\bar{d} - j) \ge \left(\frac{\bar{d}}{2}\right)^t \ge \left(\frac{r}{4k}\right)^t.$$
  Combining with $N \cdot t! \, \phi(\bar{d}) \le (t - 1) N^t$ and dividing by $N > 0$ yields
  $$\left(\frac{r}{4k}\right)^t \le (t - 1)(kr)^{t-1} \implies r \le (t - 1) 4^t k^{2t - 1} = R(k, t),$$
  contradicting $r > R(k, t)$. Thus $r \le R(k, t)$ and $|U| = kr \le k \cdot R(k, t)$.

**Pigeonhole and induction.** By inclusion-maximality of $\mathcal{F}_0$, every $S \in \mathcal{F}$ intersects $U$. Hence $\sum_{v \in U} |\{S \in \mathcal{F} : v \in S\}| \ge |\mathcal{F}|$, so some $v \in U$ belongs to at least $|\mathcal{F}| / |U|$ sets in $\mathcal{F}$. Set
$$\mathcal{F}_v := \{S \setminus \{v\} : S \in \mathcal{F},\; v \in S\}.$$
The map $S \mapsto S \setminus \{v\}$ is injective on $\{S \in \mathcal{F} : v \in S\}$, so $|\mathcal{F}_v| \ge |\mathcal{F}| / |U|$, and each element of $\mathcal{F}_v$ is a $(k - 1)$-element independent set of $G$. Moreover, for any two distinct $S, S' \in \mathcal{F}$ containing $v$, since both $S$ and $S'$ are independent sets containing $v$, no edge of $G[S \cup S']$ is incident to $v$; thus every edge of $G[S \cup S']$ lies in $G[(S \setminus \{v\}) \cup (S' \setminus \{v\})]$, so $(S \setminus \{v\}) \cup (S' \setminus \{v\})$ is not independent. By the inductive hypothesis, $|\mathcal{F}_v| \le T(k - 1, t)$ (resp. $T_{\mathrm{deg}}(k - 1, d)$), and therefore
$$|\mathcal{F}| \le |U| \cdot |\mathcal{F}_v| \le T(k, t) \quad \text{(resp. } T_{\mathrm{deg}}(k, d)\text{)}. \qquad \square$$

**Theorem 1 (Diameter bound).** If $I_s$ and $I_t$ are two $k$-independent sets ($k \ge 1$) in the same connected component of the $k$-Token Jumping reconfiguration graph of $G$, then
- $\mathrm{dist}_{TJ}(G, I_s, I_t) \le L_{\max}^{\mathrm{bic}}(k, t) - 1 := (k + 1) T(k, t) - 1$ if $G$ is $K_{t,t}$-free ($t \ge 2$);
- $\mathrm{dist}_{TJ}(G, I_s, I_t) \le L_{\max}^{\mathrm{deg}}(k, d) - 1 := (k + 1) T_{\mathrm{deg}}(k, d) - 1$ if $G$ is $d$-degenerate ($d \ge 1$).

*Proof.* Let $\langle J_0, J_1, \dots, J_L \rangle$ be a shortest `TJ` sequence from $I_s$ to $I_t$. Set $m := \lfloor L / (k + 1) \rfloor$ and $\mathcal{F} := \{J_{a(k+1)} : 0 \le a \le m\}$. For any $0 \le a < b \le m$, optimality of the sequence gives $\mathrm{dist}_{TJ}(G, J_{a(k+1)}, J_{b(k+1)}) = (b - a)(k + 1) \ge k + 1$. However, if $J_{a(k+1)} \cup J_{b(k+1)}$ were an independent set, writing $J_{a(k+1)} \setminus J_{b(k+1)} = \{x_1, \dots, x_s\}$ and $J_{b(k+1)} \setminus J_{a(k+1)} = \{y_1, \dots, y_s\}$ with $s \le k$ and jumping $x_1 \to y_1, \dots, x_s \to y_s$ yields a valid `TJ` sequence of length $s \le k < k + 1$ (every intermediate set is a subset of $J_{a(k+1)} \cup J_{b(k+1)}$, hence independent), a contradiction. In particular, all $m + 1$ sets in $\mathcal{F}$ are pairwise distinct and satisfy Lemma 1. Hence $m + 1 \le T(k, t)$ (resp. $T_{\mathrm{deg}}(k, d)$), so $L \le m(k + 1) + k = (m + 1)(k + 1) - 1 \le (k + 1) T(k, t) - 1$ (resp. $(k + 1) T_{\mathrm{deg}}(k, d) - 1$). $\square$

---

## Step 3: Exact `FPT` Algorithm for Non-Edge Patterns via Heavy-Vertex Branching

> **Problem `Pattern-NonEdge`.** Given a simple graph $G = (V, E)$, a finite index set $A$ of size $q = |A|$, a candidate subset $C_i \subseteq V$ for each $i \in A$, and an undirected constraint graph $\mathcal{N}$ on vertex set $A$, find pairwise distinct vertices $(w_i)_{i \in A}$ with $w_i \in C_i$ for all $i \in A$ such that $w_i w_j \notin E(G)$ for every $\{i, j\} \in \mathcal{N}$ (or report `NONE`).

**Theorem 2 (`Pattern-NonEdge` in `FPT` time).** `Pattern-NonEdge` can be solved deterministically (returning an explicit tuple $(w_i)_{i \in A}$ when one exists) in time:
- $O(S_{\mathrm{bic}}(q, t) \cdot b_{\mathrm{bic}}(q, t) \cdot (q n + m))$ when $G$ is $K_{t,t}$-free ($t \ge 2$), and
- $O(S_{\mathrm{deg}}(q, d) \cdot b_{\mathrm{deg}}(q, d) \cdot (q n + m)) = O(S_{\mathrm{deg}}(q, d) \cdot b_{\mathrm{deg}}(q, d) \cdot q d n)$ when $G$ is $d$-degenerate ($d \ge 1$),

where $b(q)$ and $S(q)$ are explicit elementary computable functions defined below.

*Proof.* Set thresholds:
- for $d$-degenerate graphs ($d \ge 1$): $B(q) := \max(4dq,\; q^2 - q)$ and $H_{\max}(q) := 4dq$;
- for $K_{t,t}$-free graphs ($t \ge 2$): $B(q) := \max(2tq,\; q^2 - q)$ and $H_{\max}(q) := (t - 1)(2q)^t$.

Define the recursive procedure `Solve(A, (C_i)_{i \in A}, \mathcal{N})`:

1. **Base cases:** If $q = 0$, return the empty assignment. If any $C_i = \emptyset$, return `NONE`. If $q = 1$ with $A = \{i\}$, pick any $w_i \in C_i$ and return $\{i \mapsto w_i\}$.
2. **Choose any index $i \in A$** (with $q \ge 2$).
3. **Case 1 (Small class: $|C_i| \le B(q)$).** For each $v \in C_i$, construct for every $j \in A \setminus \{i\}$:
   $$C'_j := \begin{cases} C_j \setminus N_G[v] & \text{if } \{i, j\} \in \mathcal{N}, \\ C_j \setminus \{v\} & \text{if } \{i, j\} \notin \mathcal{N}. \end{cases}$$
   Recurse on `Solve(A \ {i}, (C'_j), \mathcal{N} - i)`. If a call returns a solution $w'$, return $w' \cup \{i \mapsto v\}$. If all fail, return `NONE`.
4. **Case 2 (Large class: $|C_i| > B(q)$).** Let $N_{\mathcal{N}}(i) := \{j \in A \setminus \{i\} : \{i, j\} \in \mathcal{N}\}$ and $U_i := \bigcup_{j \in N_{\mathcal{N}}(i)} C_j$. Define the set of **heavy vertices** for $C_i$:
   $$H_i := \bigl\{\, u \in U_i \;:\; q \cdot |N_G(u) \cap C_i| \ge |C_i| \,\bigr\}.$$
   *(If $N_{\mathcal{N}}(i) = \emptyset$, then $U_i = H_i = \emptyset$.)*

   - **Subcase 2a (some neighbor variable uses a heavy vertex):** For each $j \in N_{\mathcal{N}}(i)$ and each $h \in C_j \cap H_i$, define for every $a \in A \setminus \{j\}$:
     $$C'_a := \begin{cases} C_a \setminus N_G[h] & \text{if } \{j, a\} \in \mathcal{N}, \\ C_a \setminus \{h\} & \text{if } \{j, a\} \notin \mathcal{N}, \end{cases}$$
     and recurse on `Solve(A \ {j}, (C'_a), \mathcal{N} - j)`. If a call returns $w'$, return $w' \cup \{j \mapsto h\}$.

   - **Subcase 2b (no neighbor variable uses a heavy vertex):** Define for every $a \in A \setminus \{i\}$:
     $$C'_a := \begin{cases} C_a \setminus H_i & \text{if } a \in N_{\mathcal{N}}(i), \\ C_a & \text{if } a \notin N_{\mathcal{N}}(i), \end{cases}$$
     and recurse on `Solve(A \ {i}, (C'_a), \mathcal{N} - i)`. If this call returns `NONE`, return `NONE`. Otherwise let $w'$ be the returned assignment; pick any vertex
     $$w_i \in C_i \setminus \left(\{w'_a : a \in A \setminus \{i\}\} \cup \bigcup_{j \in N_{\mathcal{N}}(i)} N_G(w'_j)\right),$$
     and return $w' \cup \{i \mapsto w_i\}$.

**Claim (Bound on $|H_i|$ in Case 2).** $|H_i| \le H_{\max}(q)$.

*Proof of Claim.* Since $|C_i| > B(q)$, we have $|C_i| \ge 4dq + 1$ (in the $d$-degenerate case) and $|C_i| \ge 2tq + 1$ (in the $K_{t,t}$-free case).
- **$d$-degenerate case:** Counting ordered pairs $(u, v)$ with $u \in H_i$, $v \in C_i$, $uv \in E(G)$ inside $G[H_i \cup C_i]$ gives
  $$|H_i| \cdot \frac{|C_i|}{q} \le \sum_{u \in H_i} |N_G(u) \cap C_i| \le 2|E(G[H_i \cup C_i])| \le 2d|H_i \cup C_i| \le 2d(|H_i| + |C_i|).$$
  Multiplying by $q$ and rearranging yields $|H_i|(|C_i| - 2dq) \le 2dq|C_i|$. Since $|C_i| \ge 4dq$, we have $|C_i| - 2dq \ge |C_i|/2$, hence $|H_i| \le 4dq$.
- **$K_{t,t}$-free case ($t \ge 2$):** Double-count pairs $(u, T)$ with $u \in H_i$, $T \subseteq N_G(u) \cap C_i$, $|T| = t$. Since $G$ is simple, any $u \in H_i$ with $T \subseteq N_G(u)$ satisfies $u \notin T$ (even if $u \in C_i$). Since $G$ is $K_{t,t}$-free, every $T \in \binom{C_i}{t}$ belongs to at most $t - 1$ such pairs, so
  $$\sum_{u \in H_i} \binom{|N_G(u) \cap C_i|}{t} \le (t - 1)\binom{|C_i|}{t} \le (t - 1)\frac{|C_i|^t}{t!}.$$
  For each $u \in H_i$, writing $d_u := |N_G(u) \cap C_i|$, we have $d_u \ge |C_i|/q > 2t$, so $d_u - j \ge d_u/2$ for all $0 \le j \le t - 1$. Thus $t!\binom{d_u}{t} = \prod_{j=0}^{t-1}(d_u - j) \ge (d_u/2)^t \ge (|C_i|/(2q))^t$. Summing over $u \in H_i$ gives $|H_i| \cdot (|C_i|/(2q))^t \le (t - 1)|C_i|^t$, hence $|H_i| \le (t - 1)(2q)^t$. $\square$

**Correctness** (by induction on $q = |A|$):
- *Base cases ($q = 0, 1$ and empty $C_i$):* Immediate.
- *Soundness:* If Case 1 or Subcase 2a returns $w' \cup \{x \mapsto u\}$, then $u \in C_x$, the recursive call guarantees $w'$ is a valid pairwise-distinct assignment on $A \setminus \{x\}$ inside $(C'_a)$ satisfying $\mathcal{N} - x$, and the definition of $C'_a$ guarantees $w'_a \neq u$ for all $a \neq x$ and $w'_a u \notin E(G)$ for all $\{x, a\} \in \mathcal{N}$. If Subcase 2b returns $w' \cup \{i \mapsto w_i\}$, then $w'_a \in C'_a \subseteq C_a$ for all $a \neq i$, $w'$ satisfies all distinctness and $\mathcal{N} - i$ constraints, and by choice $w_i \in C_i$ is distinct from all $w'_a$ ($a \neq i$) and non-adjacent to all $w'_j$ ($j \in N_{\mathcal{N}}(i)$). To verify that the set from which $w_i$ is chosen is non-empty: for every $j \in N_{\mathcal{N}}(i)$, we have $w'_j \in C_j \setminus H_i$, so $q \cdot |N_G(w'_j) \cap C_i| \le |C_i| - 1$. Since $|N_{\mathcal{N}}(i)| \le q - 1$ and $|A \setminus \{i\}| = q - 1$,
  $$q \cdot \left|C_i \cap \left(\{w'_a : a \in A \setminus \{i\}\} \cup \bigcup_{j \in N_{\mathcal{N}}(i)} N_G(w'_j)\right)\right| \le q(q - 1) + (q - 1)(|C_i| - 1).$$
  Because $|C_i| > B(q) \ge q^2 - q$, we have $(q - 1)^2 < q(q - 1) < |C_i|$, and hence
  $$q(q - 1) + (q - 1)(|C_i| - 1) = (q - 1)|C_i| + (q - 1)^2 < q|C_i|.$$
  Dividing by $q$ guarantees that at least one valid vertex $w_i \in C_i$ exists.
- *Completeness:* Suppose a valid solution $(w_a)_{a \in A}$ exists. In Case 1, the branch $v = w_i \in C_i$ leaves $(w_a)_{a \in A \setminus \{i\}}$ valid in $(C'_a, \mathcal{N} - i)$, so by induction the call succeeds. In Case 2, either some $j \in N_{\mathcal{N}}(i)$ has $w_j \in H_i$ (so $w_j \in C_j \cap H_i$, and the Subcase 2a branch $(j, w_j)$ leaves $(w_a)_{a \in A \setminus \{j\}}$ valid and succeeds by induction), or $w_j \notin H_i$ for every $j \in N_{\mathcal{N}}(i)$ (so $w_j \in C_j \setminus H_i = C'_j$, and Subcase 2b succeeds by induction).

**Running time:** For $q \ge 2$, the number of recursive child calls made by a node of size $q$ is at most
$$b(q) := \max\bigl(B(q),\; (q - 1) H_{\max}(q) + 1\bigr).$$
(Set $b(1) := 1$.) Each child preparation scans $N_G(v)$ (or $N_G(h)$) once and builds $\le q - 1$ subsets of size $\le n$, taking $O(q n + m)$ time per child; computing $H_i$ in Case 2 marks $C_i$ in $O(n)$ time and scans adjacency lists of vertices in $U_i$ once in $O(n + m)$ time; reconstructing $w_i$ takes $O(q n + m)$ time. Thus the non-recursive work at a node of size $q$ is $O(b(q) \cdot (q n + m))$. The total number of recursive calls $S(q)$ satisfies $S(0) = S(1) = 1$ and $S(q) \le 1 + b(q) S(q - 1)$ for $q \ge 2$ (hence $S(q) \le (q + 1)\prod_{s=2}^q b(s)$). Since $b(r) \le b(q)$ for $r \le q$, the total running time is $O(S(q) \cdot b(q) \cdot (q n + m))$. In the $d$-degenerate case, $m \le dn$, giving $O(S_{\mathrm{deg}}(q, d) \cdot b_{\mathrm{deg}}(q, d) \cdot q d n)$. $\square$

---

## Step 4: Template Enumeration & Proof of Main Theorem

Assume $k \ge 2$, $t \ge 2$ (resp. $d \ge 1$), and $I_s \neq I_t$. Let $L_{\max}$ be $L_{\max}^{\mathrm{bic}}(k, t)$ (resp. $L_{\max}^{\mathrm{deg}}(k, d)$) from Theorem 1.

Fix an arbitrary ordering $I_s = \{x_1, \dots, x_k\}$, and set $F_{\mathrm{all}} := I_s \cup I_t$ ($|F_{\mathrm{all}}| \le 2k$). We iterate $L = 1, 2, \dots, L_{\max} - 1$ in increasing order.

For a fixed $L \ge 1$, a **symbolic `TJ` template of length $L$** specifies:
- a slot sequence $(p_1, \dots, p_L) \in \{1, \dots, k\}^L$, and
- a sequence of replacement symbols $(y_1, \dots, y_L)$, where each $y_r$ is either a fixed vertex in $F_{\mathrm{all}}$, a previously introduced variable $w_a$ ($1 \le a \le q_{r-1}$), or a new variable $w_{q_{r-1} + 1}$ (starting with $q_0 = 0$; at the end let $q := q_L \le L$).

Starting from $\mathbf{s}_0 = (x_1, \dots, x_k)$, define $\mathbf{s}_r$ by replacing coordinate $p_r$ of $\mathbf{s}_{r-1}$ with $y_r$. A template is **syntactically valid** if:
1. For every $1 \le r \le L$, the symbol $y_r$ does not appear in $\mathbf{s}_{r-1}$ (enforcing both $y_r \neq (\mathbf{s}_{r-1})_{p_r}$ and pairwise distinct symbols within every $\mathbf{s}_r$).
2. The set of symbols in $\mathbf{s}_L$ equals $I_t$ (so since $|I_t| = k$ and $I_t \subseteq F_{\mathrm{all}}$, no variable $w_a$ survives in $\mathbf{s}_L$).
3. For every $1 \le r \le L - 1$, the fixed vertices appearing in $\mathbf{s}_r$ induce an independent set in $G$.

The total number of templates of length $L$ is at most $\bigl(k(2k + L)\bigr)^L$ (independent of $n$).

For each syntactically valid template with variables $A = \{1, \dots, q\}$, define an instance of `Pattern-NonEdge`:
- For each $i \in A$, let $F_i := \bigcup_{r : w_i \in \mathbf{s}_r} (\mathbf{s}_r \cap F_{\mathrm{all}})$, and set
  $$C_i := \{v \in V(G) \setminus F_{\mathrm{all}} : N_G(v) \cap F_i = \emptyset\}.$$
- Let $\mathcal{N} := \{\{i, j\} \subseteq A : i \neq j,\; \exists\, r \in \{1, \dots, L-1\} \text{ with } w_i, w_j \in \mathbf{s}_r\}$.

Run `Solve(A, (C_i)_{i \in A}, \mathcal{N})` from Theorem 2. If it returns an assignment $w = (w_i)_{i \in A}$, instantiate each $\mathbf{s}_r$ to $J_r \subseteq V(G)$ (keeping fixed vertices unchanged and replacing each $w_i$ by $w_i$), insert $J_r \cap J_{r+1}$ between $J_r$ and $J_{r+1}$, and return the resulting `ISR` sequence of length $2L$.

If no template succeeds for any $L \in \{1, \dots, L_{\max} - 1\}$, return `NO`.

**Correctness:**
- *Soundness:* Given a solution $w$ to a syntactically valid template, the vertices $(w_i)_{i \in A}$ are pairwise distinct and lie in $V(G) \setminus F_{\mathrm{all}}$, so no variable collides with any fixed vertex or any other variable. By (1), each step replaces one distinct vertex of $J_{r-1}$ by one vertex outside $J_{r-1}$, so $|J_r| = k$ and $|J_r \setminus J_{r-1}| = |J_{r-1} \setminus J_r| = 1$. By (2), $J_0 = I_s$ and $J_L = I_t$. For each $1 \le r \le L - 1$, $J_r$ is independent because fixed-fixed pairs are non-adjacent by (3), fixed-variable pairs are non-adjacent by $w_i \in C_i$, and variable-variable pairs are non-adjacent by $\{i, j\} \in \mathcal{N}$.
- *Completeness & optimality:* Suppose $I_t$ is reachable from $I_s$. Let $\langle J_0, \dots, J_{L^*} \rangle$ be a shortest `TJ` sequence ($1 \le L^* \le L_{\max} - 1$ by Theorem 1). Assign each vertex of $J_0$ to slots $1, \dots, k$; at each step $r = 1, \dots, L^*$, let $p_r$ be the unique slot whose vertex leaves $J_{r-1}$ and let $u_r$ be the unique vertex entering $J_r$. Label the distinct vertices of $\{u_1, \dots, u_{L^*}\} \setminus F_{\mathrm{all}}$ as $v_1, \dots, v_q$ in order of first appearance, and define $y_r = u_r$ if $u_r \in F_{\mathrm{all}}$ and $y_r = w_i$ if $u_r = v_i$. This yields a syntactically valid template of length $L^*$ for which $(w_i \mapsto v_i)_{i=1}^q$ is a valid solution of `Pattern-NonEdge`. Hence the loop terminates at some $L \le L^*$, and by soundness we cannot have $L < L^*$, so $L = L^*$.

**Nowhere-dense corollary:** If $\mathscr{C}$ is a nowhere-dense class, then by **Definition 1** (`1502.04803` L377–382) there exists a graph $H_1$ (computable when $\mathscr{C}$ is effectively nowhere-dense) such that $H_1 \not\preceq_m^1 G$ for all $G \in \mathscr{C}$. Set $t := \max(2, |V(H_1)|)$. Then every $G \in \mathscr{C}$ is $K_{t,t}$-free: if $G$ contained a $K_{t,t}$ subgraph with bipartition $(\{a_1, \dots, a_t\}, \{b_1, \dots, b_t\})$, then the pairwise disjoint branch sets $B_i := \{a_i, b_i\}$ ($1 \le i \le t$) would each induce $K_2$ (connected, radius $1$ and diameter $1$) and have edges $a_i b_j$ between every pair $B_i, B_j$ ($i \neq j$), exhibiting $K_t$ (and hence its subgraph $H_1$) as a $1$-shallow minor of $G$, a contradiction. Applying the $K_{t,t}$-free algorithm gives $f_{\mathrm{bic}}(k, t) \cdot (n + m)$ time.

**Running time summary:**
- One-time preprocessing: build the adjacency table on $F_{\mathrm{all}}$ in $O(k(n + m))$ time. (For $d$-degenerate graphs, compute the exact degeneracy $d_G \le d$ in $O(n + m)$ time by bucket-queue minimum-degree peeling.)
- For each $1 \le L \le L_{\max} - 1$ and each of the $\le (k(2k + L))^L$ templates: syntactic check in $O(L k^2)$ time, building $(C_i, \mathcal{N})$ in $O(L(n + m) + L k^2)$ time, solving `Pattern-NonEdge` in $O(S(L) \cdot b(L) \cdot (L n + m))$ time (since $q \le L$).
- Total time:
  $$f_{\mathrm{bic}}(k, t) \cdot (n + m) = O\left(\sum_{L=1}^{L_{\max}^{\mathrm{bic}}(k,t)-1} \bigl(k(2k+L)\bigr)^L \cdot \bigl(L k^2 + L \cdot S_{\mathrm{bic}}(L, t) \cdot b_{\mathrm{bic}}(L, t)\bigr) \cdot (n + m)\right),$$
  and identically with $L_{\max}^{\mathrm{deg}}(k, d)$, $S_{\mathrm{deg}}(L, d)$, $b_{\mathrm{deg}}(L, d)$, and $m \le dn$ giving $f_{\mathrm{deg}}(k, d) \cdot n$ on $d$-degenerate graphs. $\square$

---

## Verification

`targets/lokshtanov-1502.04803-shortest-tj-sparse/verify.py` (pure integer/bitmask arithmetic, AST-checked zero-float and zero-division):
1. Checks all exact integer inequalities for Lemma 1 (`K_{t,t}`-free KST/Jensen contradiction for $t, k \in [2, 6]$; $d$-degenerate $r = 2dk+2$ for $d, k \in [1, 9]$) and Theorem 2 (Heavy-Vertex bounds and Subcase 2b reconstruction for $d \in [1, 9], t \in [2, 5], q \in [2, 9]$).
2. Verifies the $K_{t,t} \to K_t$ $1$-shallow minor certificate for $t \in [2, 6]$.
3. Stress-tests `Pattern-NonEdge` (both `deg` and `ktt` modes, forcing Case 2 via max-class selection) against brute force on 300 random 1-degenerate graphs (plus 150 $n = 30$ trees).
4. Verifies the end-to-end Shortest-`TJ` template + Heavy-Vertex algorithm against exact BFS on $R_{\mathrm{is}}(G, k-1, k)$ across 50 random graphs and an explicit 7-vertex 2-degenerate re-entry witness ($k = 3, L_{TJ} = 5, L_{\mathrm{ISR}} = 10$, unreachable when the shared vertex stays pinned).
