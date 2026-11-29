# Proof: Exponential Lower Bounds for Monotone Affine Projections from the Permanent to $\mathsf{VC}^q$, $\mathsf{CIS}^q$, and $\mathsf{3DM}^q$

We answer **YES** to Mahajan and Saurabh's open problem (`arXiv:1603.04606v1`, §5 Conclusion, `full-version.tex` L1653–1656) for **all three** remaining $\mathsf{VNP}$-intermediate polynomial families ($\mathsf{VC}^q$, $\mathsf{CIS}^q$, and $\mathsf{3DM}^q$), establishing the stronger monotone *affine* projection lower bounds analogous to `Theorem \ref{thm:mon-proj-lb}` (`L748–756`):

**Main Theorem.** *Over $\mathbb{R}$ (or any subring of $\mathbb{R}$, or more generally any strict totally ordered semiring $R$ where $a,b > 0 \implies ab > 0$), for every fixed integer $q \ge 2$:*
1. *Any monotone affine projection from $\mathrm{Perm}$ to $\mathsf{VC}^q_n$ requires blow-up $t(n) \ge 2^{\Omega(n)}$.*
2. *Any monotone affine projection from $\mathrm{Perm}$ to $\mathsf{CIS}^q_n$ requires blow-up $t(n) \ge 2^{\Omega(n)}$.*
3. *Any monotone affine projection from $\mathrm{Perm}$ to $\mathsf{3DM}^q_n$ requires blow-up $t(n) \ge 2^{\Omega(\sqrt{n})}$.*

*In particular, none of $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$ is a monotone (or monotone affine) polynomial-size projection of $\mathrm{Perm}$.*

---

## 1. Self-Contained Extension-Complexity Bound for Monotone Affine Projections

Let $\mathrm{Newt}(f) \subset \mathbb{R}^N$ denote the Newton polytope $\mathrm{conv}(\mathrm{supp}(f))$ of a polynomial $f(x_1, \dots, x_N)$ over a totally ordered semiring $R$ (a semiring with total order $\le$ compatible with addition and multiplication such that $1 > 0$, $a > 0, b > 0 \implies ab > 0$, and $a \ge 0$ for all monotone constants; this includes every subring of $\mathbb{R}$ and in particular $\mathbb{Z}, \mathbb{Q}, \mathbb{R}$). Following Mahajan–Saurabh (`L769–776`), $\mathrm{xc}(P)$ denotes the extension complexity of a polytope $P$, namely the minimum number of linear inequalities in any polyhedron $U \subseteq \mathbb{R}^D$ (defined by finitely many linear inequalities and equalities) admitting an affine linear map $\pi(U) = P$. Note the basic monotonicity properties:
- If $P$ is an affine image of $Q$, then $\mathrm{xc}(P) \le \mathrm{xc}(Q)$.
- If $F$ is a face of $Q$, then $\mathrm{xc}(F) \le \mathrm{xc}(Q)$ (setting the supporting inequality of $F$ to an equality inside any extended formulation of $Q$ adds $0$ inequalities).

**Lemma 1 (Monotone affine projections and Newton polytopes).** *Let $g(y_1, \dots, y_m)$ and $f(x_1, \dots, x_N)$ be polynomials over $R$ such that $g$ has only nonnegative coefficients and $f(x) = g(\ell_1(x), \dots, \ell_m(x))$ where each $\ell_k(x) = \alpha_{k,0} + \sum_{j=1}^N \alpha_{k,j} x_j$ has coefficients $\alpha_{k,j} \ge 0$ in $R$. Then*
$$\mathrm{xc}(\mathrm{Newt}(f)) \le \mathrm{xc}(\mathrm{Newt}(g)) + m(N+1).$$
*In particular, if $g = \mathrm{perm}_t$ (so $m = t^2$ and $\mathrm{Newt}(\mathrm{perm}_t) = B_t \subset \mathbb{R}^{t^2}$ is the Birkhoff polytope with $\mathrm{xc}(B_t) \le t^2$), then*
$$\mathrm{xc}(\mathrm{Newt}(f)) \le t^2 (N + 2).$$

*Proof.* Write $g(y) = \sum_{\beta \in B} g_\beta y^\beta$ where $B = \mathrm{supp}(g) \subset \mathbb{N}^m$ and $g_\beta > 0$ in $R$ for all $\beta \in B$. Setting $x_0 := 1$, we expand
$$f(x) = \sum_{\beta \in B} g_\beta \prod_{k=1}^m \left(\sum_{j=0}^N \alpha_{k,j} x_j\right)^{\beta_k} = \sum_{\beta \in B} \sum_{\substack{z \in \mathbb{N}^{m \times (N+1)} \\ \sum_{j=0}^N z_{k,j} = \beta_k \ \forall k}} g_\beta \left(\prod_{k=1}^m \binom{\beta_k}{z_{k,0},\dots,z_{k,N}} \prod_{j=0}^N \alpha_{k,j}^{z_{k,j}}\right) \prod_{j=1}^N x_j^{\sum_{k=1}^m z_{k,j}}.$$
Because $R$ is strictly ordered ($1 > 0$ so positive integer multinomial coefficients are $> 0$, and products/sums of positive elements are $> 0$, with no cancellations), an exponent vector $e \in \mathbb{N}^N$ lies in $\mathrm{supp}(f)$ if and only if there exist $\beta \in B$ and $z \in \mathbb{N}^{m \times (N+1)}$ satisfying $\sum_{j=0}^N z_{k,j} = \beta_k$ ($\forall k \in [m]$), $z_{k,j} = 0$ whenever $\alpha_{k,j} = 0$, and $e_j = \sum_{k=1}^m z_{k,j}$ ($\forall j \in [N]$).

Now consider the polytope
$$W := \left\{ (\beta, z) \in \mathrm{Newt}(g) \times \mathbb{R}_{\ge 0}^{m \times (N+1)} \;\middle|\; \forall k \in [m]: \sum_{j=0}^N z_{k,j} = \beta_k, \text{ and } \alpha_{k,j} = 0 \implies z_{k,j} = 0 \right\},$$
and the linear projection $\pi_{\exp}(\beta, z) := \big(\sum_{k=1}^m z_{k,1}, \dots, \sum_{k=1}^m z_{k,N}\big) \in \mathbb{R}^N$.
- Every $e \in \mathrm{supp}(f)$ arises from some $(\beta, z) \in W$, so $\mathrm{Newt}(f) = \mathrm{conv}(\mathrm{supp}(f)) \subseteq \pi_{\exp}(W)$.
- Conversely, let $(\beta, z) \in W$. Since $\beta \in \mathrm{Newt}(g) = \mathrm{conv}(B)$, write $\beta = \sum_{s} \lambda_s \beta^{(s)}$ with $\lambda_s > 0$, $\sum_s \lambda_s = 1$, and $\beta^{(s)} \in B$. For each $k \in [m]$: if $\beta_k = 0$ then $z_{k,j} = 0$ for all $j$ and $\beta^{(s)}_k = 0$ for all $s$; if $\beta_k > 0$, set $p_{k,j} := z_{k,j}/\beta_k \ge 0$, so $\sum_{j=0}^N p_{k,j} = 1$ and $p_{k,j} = 0$ whenever $\alpha_{k,j} = 0$. Letting $\mathbf{e}_0^+ := 0 \in \mathbb{R}^N$ and $\mathbf{e}_j^+ := \mathbf{e}_j \in \mathbb{R}^N$ ($1 \le j \le N$), for each $s$ we have
$$\sum_{k=1}^m \sum_{j=1}^N \beta^{(s)}_k p_{k,j} \mathbf{e}_j = \sum_{j_1=0}^N \dots \sum_{j_m=0}^N \left(\prod_{k=1}^m p_{k,j_k}\right) \left(\sum_{k=1}^m \beta^{(s)}_k \mathbf{e}_{j_k}^+\right) \in \mathrm{conv}(\mathrm{supp}(f)) = \mathrm{Newt}(f),$$
since whenever $\prod_{k=1}^m p_{k,j_k} > 0$, every $\alpha_{k,j_k} > 0$ so taking $z_{k,j} = \beta^{(s)}_k \mathbf{1}[j = j_k]$ realizes $\sum_{k=1}^m \beta^{(s)}_k \mathbf{e}_{j_k}^+ \in \mathrm{supp}(f)$. Multiplying by $\lambda_s$ and summing over $s$ shows $\pi_{\exp}(\beta, z) \in \mathrm{Newt}(f)$. Hence $\pi_{\exp}(W) = \mathrm{Newt}(f)$.

Given any extended formulation $\{u \in \mathbb{R}^D : Au \le b, Cu = d\}$ of $\mathrm{Newt}(g)$ with $\mathrm{xc}(\mathrm{Newt}(g))$ inequalities and $\beta = \tau(u)$, adjoining $z \in \mathbb{R}^{m(N+1)}$ subject to $z_{k,j} \ge 0$ (total $m(N+1)$ inequalities) and the linear equalities $\sum_{j=0}^N z_{k,j} = \tau(u)_k$ and $z_{k,j} = 0$ (for $\alpha_{k,j} = 0$) gives an extended formulation of $W$ (and hence of $\mathrm{Newt}(f)$) with $\mathrm{xc}(\mathrm{Newt}(g)) + m(N+1)$ inequalities. (Even if equalities are replaced by pairs of inequalities, one adds at most $O(mN)$ inequalities, which preserves all $t^2 N$ asymptotic bounds below.) When $g = \mathrm{perm}_t$, $\mathrm{Newt}(\mathrm{perm}_t) = B_t$ is defined by $t^2$ nonnegativity inequalities $Y_{ab} \ge 0$ and $2t$ row/column sum equalities, so $\mathrm{xc}(\mathrm{Newt}(f)) \le t^2 + t^2(N+1) = t^2(N+2)$. $\square$

---

## 2. Proof of Part 1 ($\mathsf{VC}^q$)

Fix $n \ge 2$ and integer $q \ge 2$. The polynomial $\mathsf{VC}^q_n$ has $N = |E_n| + |V_n| = \binom{n}{2} + n$ variables, and its Newton polytope $Q = \mathrm{Newt}(\mathsf{VC}^q_n) \subset \mathbb{R}^{E_n \cup V_n}$ is the convex hull of the vectors $(q-1)(x_S, y_S)$ over $S \subseteq V_n$, where
$$y_{S, v} = \mathbf{1}[v \in S] \quad (v \in V_n), \qquad x_{S, \{u,v\}} = \mathbf{1}[u \in S \text{ or } v \in S] \quad (\{u,v\} \in E_n).$$
Notice that for every $S \subseteq V_n$ and every edge $e = \{u,v\} \in E_n$,
$$y_{S,u} + y_{S,v} - x_{S,\{u,v\}} = \mathbf{1}[u \in S]\,\mathbf{1}[v \in S].$$
Define the linear map $\pi : \mathbb{R}^{E_n \cup V_n} \to \mathbb{R}^{V_n \cup E_n}$ by
$$\pi(x, y)_v := \frac{1}{q-1} y_v \quad (v \in V_n), \qquad \pi(x, y)_{\{u,v\}} := \frac{1}{q-1}\bigl(y_u + y_v - x_{\{u,v\}}\bigr) \quad (\{u,v\} \in E_n).$$
Then $\pi$ maps the vertices of $Q$ onto $\{ (z, z z^T|_{u<v}) : z \in \{0,1\}^n \}$, so $\pi(Q)$ is identically the **correlation polytope** $\mathrm{COR}(n) \subset \mathbb{R}^{n + \binom{n}{2}}$.

By Fiorini–Massar–Pokutta–Tiwary–de Wolf (`FMPTW15`, *J. ACM* 62(2), 2015, Theorem 5 / Corollary 6, cited at `full-version.tex` L777), $\mathrm{xc}(\mathrm{COR}(n)) = 2^{\Omega(n)}$. If $\mathsf{VC}^q_n$ is a monotone affine projection of $\mathrm{perm}_{t(n)}$, then by Lemma 1,
$$2^{\Omega(n)} \le \mathrm{xc}(\mathrm{COR}(n)) \le \mathrm{xc}(Q) \le t(n)^2 \left(\binom{n}{2} + n + 2\right) = O(n^2 t(n)^2),$$
whence $t(n) \ge 2^{\Omega(n)}$. $\square$

---

## 3. Proof of Part 2 ($\mathsf{CIS}^q$)

Fix $n \ge 4$ and integer $q \ge 2$, and set $m := \lfloor n/2 \rfloor$ so $2m \in \{n-1, n\}$. Fix a $2m$-element subset $U \subseteq V_n$ (when $n$ is even, $U = V_n$; when $n$ is odd, $U = V_n \setminus \{v^*\}$ for a fixed vertex $v^* \in V_n$).

The Newton polytope $Q = \mathrm{Newt}(\mathsf{CIS}^q_n) \subset \mathbb{R}^{E_n \cup V_n}$ is the convex hull of $(q-1)(x_T, y_T)$ over $T \subseteq E_n$, where $x_{T,e} = \mathbf{1}[e \in T]$ and $y_{T,v} = \mathbf{1}[\exists e \in T : v \in e]$. Observe three valid linear inequalities satisfied by every vertex $(q-1)(x_T, y_T)$ of $Q$:
1. $y_{v^*} \ge 0$ (if $n$ is odd),
2. $y_v \le q - 1$ for every $v \in U$, and
3. $\sum_{v \in U} y_v - 2 \sum_{e \in E(U)} x_e \le 0$ whenever $y_{v^*} = 0$: indeed, if $y_{T, v^*} = 0$, then no edge in $T$ is incident to $v^*$, so $T \subseteq E(U)$, and each edge $e \in T$ covers only its $2$ endpoints in $U$, giving $\sum_{v \in U} y_{T,v} \le 2|T| = 2\sum_{e \in E(U)} x_{T,e}$.

Therefore, the intersection
$$R := \left\{ (x, y) \in Q \;\middle|\; y_{v} = 0 \ \forall v \in V_n \setminus U,\quad y_u = q - 1 \ \forall u \in U,\quad \sum_{e \in E(U)} x_e = (q-1)m \right\}$$
is a **face** of $Q$: first pass to the face $Q_1 = Q \cap \{y_v = 0 \ \forall v \in V_n \setminus U\}$ (on which $x_e = 0$ automatically for every $e \notin E(U)$ and $\sum_{u \in U} y_u - 2\sum_{e \in E(U)} x_e \le 0$ is valid), and then intersect with the supporting faces $y_u = q-1$ ($\forall u \in U$) and $\sum_{u \in U} y_u - 2\sum_{e \in E(U)} x_e = 0$.

A vertex $(q-1)(x_T, y_T)$ of $Q$ lies in $R$ if and only if $T \subseteq E(U)$, $|T| = m$, and every vertex of $U$ is incident to $T$. Since $|U| = 2m$ and each of the $m$ edges in $T$ has $2$ endpoints, these $2m$ endpoint incidences must be pairwise disjoint; thus $T$ is a **perfect matching** of $K_{2m}$ (on $U$). Conversely, every perfect matching $T$ of $K_{2m}$ yields $(q-1)(x_T, y_T) \in R$ (with $x_{T,e} = 0$ for all $e \notin E(U)$ and $y_{T,v} = 0$ for all $v \notin U$). Projecting $R$ onto the coordinates $\{X_e : e \in E(U)\}$ and scaling by $\frac{1}{q-1}$ yields **exact** equality with the perfect matching polytope $\mathrm{PM}(K_{2m})$.

By Rothvoß (`Rothvoss14`, *STOC 2014* / *J. ACM* 64(6), 2017, cited at `full-version.tex` L802), $\mathrm{xc}(\mathrm{PM}(K_{2m})) = 2^{\Omega(m)} = 2^{\Omega(n)}$. Since $R$ is a face of $Q$ and $\mathsf{CIS}^q_n$ has $N = \binom{n}{2} + n$ variables, Lemma 1 gives for any monotone affine projection from $\mathrm{perm}_{t(n)}$ to $\mathsf{CIS}^q_n$:
$$2^{\Omega(n)} \le \mathrm{xc}(\mathrm{PM}(K_{2m})) \le \mathrm{xc}(R) \le \mathrm{xc}(Q) \le t(n)^2 \left(\binom{n}{2} + n + 2\right) = O(n^2 t(n)^2),$$
so $t(n) \ge 2^{\Omega(n)}$. $\square$

---

## 4. Proof of Part 3 ($\mathsf{3DM}^q$)

Fix integer $q \ge 2$. First, for any $K \ge 1$, consider $Q_K = \mathrm{Newt}(\mathsf{3DM}^q_K) \subset \mathbb{R}^{K^3 + 3K}$. Every vertex $(q-1)(x_M, y_M)$ of $Q_K$ satisfies $y_v \le q-1$ ($\forall v \in A_K \cup B_K \cup C_K$) and $\sum_v y_{M,v} \le 3 \sum_e x_{M,e}$ (each hyperedge covers $3$ vertices). Hence
$$R_K := \left\{ (x, y) \in Q_K \;\middle|\; y_v = q-1 \ \forall v \in A_K \cup B_K \cup C_K,\quad \sum_{e \in A_K \times B_K \times C_K} x_e = (q-1)K \right\}$$
is a **face** of $Q_K$ (obtained by setting $y_v = q-1$ for all $v$ and then imposing the supporting equality $\sum_v y_v - 3\sum_e x_e = 0$). A subset $M \subseteq A_K \times B_K \times C_K$ has $(q-1)(x_M, y_M) \in R_K$ iff $|M| = K$ and $M$ covers all $3K$ vertices of $A_K \cup B_K \cup C_K$, i.e., iff $M$ is a 3D perfect matching of $K_{K,K,K}^{(3)}$. Projecting $R_K$ to the $X$-coordinates and scaling by $\frac{1}{q-1}$ gives the 3D perfect matching polytope $\mathrm{PM}_3(K)$. Furthermore, for any 3-partite 3-uniform hypergraph $\mathcal{H} \subseteq A_K \times B_K \times C_K$, setting $x_e = 0$ for all $e \notin E(\mathcal{H})$ cuts out a **face** $\mathrm{PM}_3(\mathcal{H})$ of $\mathrm{PM}_3(K)$ (since $x_e \ge 0$ on $\mathrm{PM}_3(K)$). Thus
$$\mathrm{xc}(\mathrm{PM}_3(\mathcal{H})) \le \mathrm{xc}(\mathrm{PM}_3(K)) \le \mathrm{xc}(R_K) \le \mathrm{xc}(Q_K).$$

Now let $\phi$ be any 3SAT formula on $n_0$ variables $x_1, \dots, x_{n_0}$ with $m_0 = O(n_0)$ clauses given by Avis–Tiwary (`AT13`, cited in `Proposition \ref{prop:xc}(2)` at `full-version.tex` L797–800) such that $\mathrm{xc}(\mathsf{p\text{-}SAT}(\phi)) \ge 2^{\Omega(\sqrt{n_0})}$. (Deduplicating any repeated literals within a clause leaves every clause with $1, 2$, or $3$ distinct literals without changing $\mathsf{p\text{-}SAT}(\phi)$.) Let $p_i$ and $q_i$ denote the numbers of positive and negative occurrences of $x_i$ in $\phi$, and set $k_i := p_i + q_i + 2$ and $K := \sum_{i=1}^{n_0} k_i$. Since each of the $m_0$ clauses contains at least $1$ and at most $3$ distinct literals, we have $m_0 \le \sum_{i=1}^{n_0}(p_i + q_i) \le 3m_0$, so $K \ge m_0 + 2n_0 > m_0$ and $K \le 3m_0 + 2n_0 = O(n_0)$. Now construct the tripartite hypergraph $\mathcal{H}_\phi$ with equal part sizes $2K$:
- **Variable gadgets:** For each $i \in [n_0]$, put $k_i$ vertices $a_{i,0}, \dots, a_{i,k_i-1} \in A$, $k_i$ vertices $b_{i,0}, \dots, b_{i,k_i-1} \in B$, and $2k_i$ tip vertices $t_{i,0}, \dots, t_{i,k_i-1}, f_{i,0}, \dots, f_{i,k_i-1} \in C$. Add the $2k_i$ wheel hyperedges:
  - True hyperedges: $e^{\mathrm{T}}_{i,r} := (a_{i,r}, b_{i,r}, f_{i,r})$ ($0 \le r < k_i$),
  - False hyperedges: $e^{\mathrm{F}}_{i,r} := (a_{i,r}, b_{i,(r+1)\bmod k_i}, t_{i,r})$ ($0 \le r < k_i$).
- **Clause gadgets:** For each clause $c_j$ ($j \in [m_0]$), add private vertices $p_j \in A$ and $q_j \in B$. Assign each occurrence of $x_i$ (resp. $\neg x_i$) in $\phi$ a unique index $r \in [0, p_i-1]$ (resp. $r \in [0, q_i-1]$), and for each literal $\ell$ in $c_j$, add the hyperedge $(p_j, q_j, \mathrm{tip}(\ell))$, where $\mathrm{tip}(\ell) = t_{i,r}$ for positive occurrence $(x_i, r)$ and $\mathrm{tip}(\ell) = f_{i,r}$ for negative occurrence $(\neg x_i, r)$.
- **Garbage collection:** Since $K > m_0$, add $K - m_0$ garbage vertex pairs $(g^A_s \in A, g^B_s \in B)$ ($s \in [K - m_0]$), and add all hyperedges $(g^A_s, g^B_s, c)$ for $c \in C$.

Count part sizes: $|A| = K + m_0 + (K - m_0) = 2K$, $|B| = K + m_0 + (K - m_0) = 2K$, and $|C| = 2K = O(n_0)$.

Define the linear projection $\pi_{\mathrm{sat}} : \mathbb{R}^{E(\mathcal{H}_\phi)} \to \mathbb{R}^{n_0}$ by $\pi_{\mathrm{sat}}(x)_i := x_{e^{\mathrm{T}}_{i,0}}$.
1. Let $M$ be any 3D perfect matching of $\mathcal{H}_\phi$. Since the vertices $a_{i,r}, b_{i,r}$ appear only in variable $i$'s wheel hyperedges, $M$ induces a perfect matching of the $2k_i$-cycle $(a_{i,0}, b_{i,0}, a_{i,1}, \dots, b_{i,k_i-1})$ ($k_i \ge 2$). Hence either $M$ contains all $e^{\mathrm{T}}_{i,r}$ ($0 \le r < k_i$) and leaves all $t_{i,r}$ uncovered by the wheel (so $\pi_{\mathrm{sat}}(\mathbf{1}_M)_i = 1$), or $M$ contains all $e^{\mathrm{F}}_{i,r}$ ($0 \le r < k_i$) and leaves all $f_{i,r}$ uncovered by the wheel (so $\pi_{\mathrm{sat}}(\mathbf{1}_M)_i = 0$). Next, each clause pair $(p_j, q_j)$ must be matched to one tip $\mathrm{tip}(\ell)$ ($\ell \in c_j$) not covered by its variable wheel, which implies $\ell$ evaluates to $1$ under $a := \pi_{\mathrm{sat}}(\mathbf{1}_M)$. Hence $a \in \mathsf{p\text{-}SAT}(\phi)$.
2. Conversely, for any satisfying assignment $a \in \{0,1\}^{n_0}$ of $\phi$, pick $\{e^{\mathrm{T}}_{i,r}\}_r$ if $a_i=1$ and $\{e^{\mathrm{F}}_{i,r}\}_r$ if $a_i=0$ on each wheel $i$ (covering $K$ vertices of $C$ and leaving all true tips for $a_i=1$ and false tips for $a_i=0$ uncovered); for each clause $c_j$, pick one satisfied literal $\ell_j \in c_j$ and add $(p_j, q_j, \mathrm{tip}(\ell_j))$ (distinct since every literal occurrence uses a distinct tip); and match the $K - m_0$ remaining uncovered tips in $C$ bijectively with the $K - m_0$ garbage pairs $(g^A_s, g^B_s)$. This yields a 3D perfect matching $M$ of $\mathcal{H}_\phi$ with $\pi_{\mathrm{sat}}(\mathbf{1}_M) = a$.

Therefore $\pi_{\mathrm{sat}}(\mathrm{PM}_3(\mathcal{H}_\phi)) = \mathsf{p\text{-}SAT}(\phi)$. Taking $N = 2K = O(n_0)$ (so $n_0 = \Omega(N)$) and embedding $\mathsf{3DM}^q_N$ into $\mathsf{3DM}^q_n$ for arbitrary $n \ge N$ by setting $X_e = 0, Y_v = 0$ outside $A_N \cup B_N \cup C_N$ (which corresponds to a face $\{x_e = 0, y_v = 0\}$ of $\mathrm{Newt}(\mathsf{3DM}^q_n)$), Lemma 1 and `AT13` (`full-version.tex` L797–800) yield for any monotone affine projection from $\mathrm{perm}_{t(n)}$ to $\mathsf{3DM}^q_n$:
$$2^{\Omega(\sqrt{n})} \le \mathrm{xc}(\mathsf{p\text{-}SAT}(\phi)) \le \mathrm{xc}(\mathrm{PM}_3(\mathcal{H}_\phi)) \le \mathrm{xc}(Q_n) \le t(n)^2 (n^3 + 3n + 2) = O(n^3 t(n)^2),$$
whence $t(n) \ge 2^{\Omega(\sqrt{n})}$. $\square$
