# Proof: Non-Stable Bounded-Error Probabilistic OBDDs for $\mathrm{PartialMOD}_n^k$ Require Width at Least $2^{k+1}$

**Target:** Farid Ablayev, Aida Gainutdinova, Kamil Khadiev, and Abuzer Yakaryılmaz, *"Very narrow quantum OBDDs and width hierarchies for classical OBDDs"*, `arXiv:1405.7849v1` [cs.CC] (May 30, 2014), §3 Remark 1, p. 5.

---

## Definitions and Setup

Let $k \ge 0$ be an integer, and define the partial Boolean function $\mathrm{PartialMOD}_n^k : \{0, 1\}^n \to \{0, 1, *\}$ by
$$\mathrm{PartialMOD}_n^k(\nu) := \begin{cases} 1 & \text{if } \#_1(\nu) \equiv 0 \pmod{2^{k+1}}, \\ 0 & \text{if } \#_1(\nu) \equiv 2^k \pmod{2^{k+1}}, \\ * & \text{otherwise}, \end{cases}$$
where $\#_1(\nu) = \sum_{j=1}^n \nu_j$.

For an integer $w \ge 1$, let $\Delta_w := \{v \in \mathbb{R}_{\ge 0}^w : \sum_{i=1}^w v_i = 1\}$ be the probability simplex, and let $\mathcal{S}_w \subset \mathbb{R}_{\ge 0}^{w \times w}$ be the set of all $w \times w$ column-stochastic matrices (nonnegative entries, every column summing to $1$). Note that $\mathcal{S}_w$ is closed under multiplication and every $A \in \mathcal{S}_w$ is an $\ell_1$-contraction: for any $x \in \mathbb{R}^w$,
$$\|A x\|_1 = \sum_{i=1}^w \left|\sum_{j=1}^w A_{i,j} x_j\right| \le \sum_{j=1}^w \left(\sum_{i=1}^w A_{i,j}\right) |x_j| = \|x\|_1.$$
Also, for any matrix $D \in \mathbb{R}^{w \times w}$, define the induced operator norm $\|D\|_{1 \to 1} := \max_{1 \le j \le w} \sum_{i=1}^w |D_{i,j}|$, so $\|D x\|_1 \le \|D\|_{1 \to 1} \|x\|_1$ for all $x \in \mathbb{R}^w$.

A (possibly **non-stable**, **arbitrary-order**) **probabilistic OBDD** $P_n$ of width at most $w$ on $n$ variables is specified by:
- a variable ordering (permutation) $\pi_n \in S_n$,
- an initial distribution $v_0 \in \Delta_w$,
- for each layer $j \in \{1, \dots, n\}$, a pair of column-stochastic transition matrices $(M_j^0, M_j^1) \in \mathcal{S}_w \times \mathcal{S}_w$, and
- an accepting-state indicator vector $f_n \in [0, 1]^w$ (for standard Boolean acceptance nodes, $f_n \in \{0, 1\}^w$).

(If layer $j$ has fewer than $w$ states, pad it with unreachable dummy states having absorbing self-loops and entry $0$ in $f_n$, so every $M_j^b \in \mathcal{S}_w$ has size exactly $w \times w$ without changing the acceptance probability on any input.)

The acceptance probability of $P_n$ on input $\nu \in \{0, 1\}^n$ is
$$P_n(\nu) := f_n^T M_n^{\nu_{\pi_n(n)}} M_{n-1}^{\nu_{\pi_n(n-1)}} \cdots M_1^{\nu_{\pi_n(1)}} v_0.$$
(Note that if a layer queries a variable out of order or ignores its variable by setting $M_j^0 = M_j^1$, the exact same formulation applies.)

We say a family $\{P_n\}$ computes $\mathrm{PartialMOD}^k$ with **cut-point $\lambda \in (0, 1)$ and margin $\varepsilon > 0$** (the paper sets $\lambda = 1/2$ and $\varepsilon \in (0, 1/2]$) on an infinite set $I \subseteq \mathbb{N}$ of input lengths if for every $n \in I$:
- $P_n(\nu) \ge \lambda + \varepsilon$ whenever $\#_1(\nu) \equiv 0 \pmod{2^{k+1}}$, and
- $P_n(\nu) \le \lambda - \varepsilon$ whenever $\#_1(\nu) \equiv 2^k \pmod{2^{k+1}}$.

---

## Theorem 1

For every integer $k \ge 0$, every width $1 \le w < 2^{k+1}$, every cut-point $\lambda \in (0, 1)$, and every margin $\varepsilon > 0$, there is **no** infinite set $I \subseteq \mathbb{N}$ such that for every $n \in I$ there exists a (possibly non-stable, arbitrary-order) probabilistic OBDD $P_n$ of width at most $w$ computing $\mathrm{PartialMOD}_n^k$ with cut-point $\lambda$ and margin $\varepsilon$.

Equivalently, every family of bounded-error non-stable probabilistic OBDDs computing $\mathrm{PartialMOD}_n^k$ (even for infinitely many $n$, and with arbitrary variable orderings) requires width at least $2^{k+1}$ — matching the deterministic stable ID-OBDD upper bound of $2^{k+1}$.

*(Remark: As noted in Lemma 1 below, for any fixed $k, w, \varepsilon$, only finitely many input lengths $n$ can admit a width-$w$, margin-$\varepsilon$ probabilistic OBDD computing $\mathrm{PartialMOD}_n^k$.)*

The proof consists of two completely self-contained lemmas followed by a 4-line 2-adic contradiction.

---

## Lemma 1 (Ramsey Extraction and Compactness)

Suppose that for fixed $k \ge 0$, $w \ge 1$, $\lambda \in (0, 1)$, and $\varepsilon > 0$, there exists an infinite set $I \subseteq \mathbb{N}$ such that every $n \in I$ admits a probabilistic OBDD $P_n$ of width at most $w$ computing $\mathrm{PartialMOD}_n^k$ with cut-point $\lambda$ and margin $\varepsilon$. Then there exists a triple $(v^*, f^*, M) \in \Delta_w \times [0, 1]^w \times \mathcal{S}_w$ such that for every integer $m \ge 0$:
$$\begin{cases} (f^*)^T M^m v^* \ge \lambda + \varepsilon/2 & \text{if } m \equiv 0 \pmod{2^{k+1}}, \\ (f^*)^T M^m v^* \le \lambda - \varepsilon/2 & \text{if } m \equiv 2^k \pmod{2^{k+1}}. \end{cases} \tag{1}$$

### Proof

Fix any integer $L \ge 1$, and set $\eta := \frac{\varepsilon}{2(L + 1)} > 0$ and $K := \lceil 2w / \eta \rceil \ge 1$. Define the quantization map $q_K : [0, 1] \to \{0, 1, \dots, K - 1\}$ by $q_K(x) := \min(\lfloor K x \rfloor, K - 1)$. Whenever $q_K(x) = q_K(y) = b$, both $x$ and $y$ lie in $[b/K, (b+1)/K]$, so $|x - y| \le 1/K \le \eta / (2w)$.

Set $C_1 := K^{2w}$ and $C_2 := K^{w^2}$. By the finite Ramsey theorem, there exists a finite integer $R := R_2(L + 1; C_2)$ such that every $C_2$-coloring of the unordered pairs of an $R$-element set contains a monochromatic subset of size $L + 1$. Since $I$ is infinite, choose $n \in I$ with $n \ge C_1 (R - 1)$.

Consider the width-$w$ probabilistic OBDD $P_n$. Because $\mathrm{PartialMOD}_n^k(\nu)$ depends only on $\#_1(\nu)$ and is invariant under all permutations of the $n$ input bits, we may relabel the input coordinates along $\pi_n$ and assume without loss of generality that $\pi_n = \mathrm{id}$, i.e., layer $j$ reads bit $\nu_j$ for $j = 1, \dots, n$.

For each index $a \in \{0, 1, \dots, n\}$, define:
$$v_a := M_a^0 M_{a-1}^0 \cdots M_1^0 v_0 \in \Delta_w, \qquad f_a^T := f_n^T M_n^0 M_{n-1}^0 \cdots M_{a+1}^0 \in [0, 1]^w$$
(with empty products equal to the identity matrix $I_w$, so $v_0$ is the initial distribution and $f_n$ is the accepting vector; note $f_a \in [0, 1]^w$ because each entry of $f_a$ is a convex combination of entries of $f_n \in [0, 1]^w$).

For each pair $0 \le a < b \le n$, define the column-stochastic matrix
$$O_{a, b} := M_b^1 M_{b-1}^0 \cdots M_{a+1}^0 \in \mathcal{S}_w$$
(again taking the empty product $M_{a}^0 \cdots M_{a+1}^0 = I_w$ when $b = a + 1$, so $O_{a, a+1} = M_{a+1}^1$).

**Step 1 (Pigeonhole on vertices).** Color each $a \in \{0, 1, \dots, n\}$ by the $2w$-tuple of quantized coordinates $\bigl(q_K((v_a)_1), \dots, q_K((v_a)_w), q_K((f_a)_1), \dots, q_K((f_a)_w)\bigr) \in \{0, \dots, K - 1\}^{2w}$. Since there are $n + 1 \ge C_1(R - 1) + 1$ vertices and $C_1$ colors, the pigeonhole principle yields a monochromatic subset $S \subseteq \{0, 1, \dots, n\}$ of size $|S| \ge R$. For any $a, a' \in S$,
$$\|v_a - v_{a'}\|_1 \le w \cdot \frac{\eta}{2w} < \eta, \qquad \|f_a - f_{a'}\|_\infty \le \frac{\eta}{2w} < \eta.$$

**Step 2 (Ramsey on pairs).** Color each unordered pair $\{a, b\} \subset S$ with $a < b$ by the $w^2$-tuple of quantized entries $\bigl(q_K((O_{a, b})_{r, c})\bigr)_{1 \le r, c \le w} \in \{0, \dots, K - 1\}^{w^2}$. Since $|S| \ge R = R_2(L + 1; C_2)$, there exists a monochromatic subsequence $0 \le i_0 < i_1 < \dots < i_L \le n$ in $S$. For any two pairs $a < b$ and $a' < b'$ from $\{i_0, \dots, i_L\}$,
$$\|O_{a, b} - O_{a', b'}\|_{1 \to 1} = \max_{1 \le c \le w} \sum_{r=1}^w \bigl|(O_{a, b})_{r, c} - (O_{a', b'})_{r, c}\bigr| \le w \cdot \frac{\eta}{2w} < \eta.$$

**Step 3 (Evaluation on test inputs).** Set $v^{(L)} := v_{i_0} \in \Delta_w$, $f^{(L)} := f_{i_0} \in [0, 1]^w$, and $M^{(L)} := O_{i_0, i_1} \in \mathcal{S}_w$.

For each integer $m \in \{0, 1, \dots, L\}$, define the input $\nu^{(m)} \in \{0, 1\}^n$ by setting $\nu^{(m)}_j := 1$ for $j \in \{i_1, i_2, \dots, i_m\}$ and $\nu^{(m)}_j := 0$ otherwise. Because $1 \le i_1 < \dots < i_m \le i_L \le n$, we have $\#_1(\nu^{(m)}) = m$. Splitting the matrix product at $i_0, i_1, \dots, i_m$ gives the exact identity
$$P_n(\nu^{(m)}) = f_{i_m}^T O_{i_{m-1}, i_m} \cdots O_{i_1, i_2} O_{i_0, i_1} v_{i_0}$$
(for $m = 0$, this is simply $f_{i_0}^T v_{i_0} = f_n^T M_n^0 \cdots M_1^0 v_0 = P_n(0^n)$).

Define $x_0 := y_0 := v_{i_0}$, and for $r = 1, \dots, m$ set $x_r := O_{i_{r-1}, i_r} x_{r-1}$ and $y_r := M^{(L)} y_{r-1}$. Then $x_r, y_r \in \Delta_w$ (so $\|x_r\|_1 = \|y_r\|_1 = 1$), $P_n(\nu^{(m)}) = f_{i_m}^T x_m$, and $(f^{(L)})^T (M^{(L)})^m v^{(L)} = (f^{(L)})^T y_m$. By the triangle inequality and $\ell_1$-contractivity of $O_{i_{r-1}, i_r}$,
$$\|x_r - y_r\|_1 \le \|O_{i_{r-1}, i_r}(x_{r-1} - y_{r-1})\|_1 + \|(O_{i_{r-1}, i_r} - M^{(L)}) y_{r-1}\|_1 \le \|x_{r-1} - y_{r-1}\|_1 + \eta.$$
Induction yields $\|x_m - y_m\|_1 \le m \eta$. Since $\|f_{i_m}\|_\infty \le 1$ and $\|f_{i_m} - f^{(L)}\|_\infty < \eta$,
$$\bigl|P_n(\nu^{(m)}) - (f^{(L)})^T (M^{(L)})^m v^{(L)}\bigr| \le |f_{i_m}^T(x_m - y_m)| + |(f_{i_m} - f^{(L)})^T y_m| \le m \eta + \eta \le (L + 1) \eta = \frac{\varepsilon}{2}.$$
Hence, for every $m \in \{0, 1, \dots, L\}$,
$$\begin{cases} (f^{(L)})^T (M^{(L)})^m v^{(L)} \ge \lambda + \varepsilon/2 & \text{if } m \equiv 0 \pmod{2^{k+1}}, \\ (f^{(L)})^T (M^{(L)})^m v^{(L)} \le \lambda - \varepsilon/2 & \text{if } m \equiv 2^k \pmod{2^{k+1}}. \end{cases} \tag{2}$$

**Step 4 (Compactness).** The set $\Delta_w \times [0, 1]^w \times \mathcal{S}_w$ is a closed and bounded subset of $\mathbb{R}^{2w + w^2}$, hence compact by Heine–Borel. The sequence $\bigl\{(v^{(L)}, f^{(L)}, M^{(L)})\bigr\}_{L \ge 1}$ therefore has a convergent subsequence converging to some $(v^*, f^*, M) \in \Delta_w \times [0, 1]^w \times \mathcal{S}_w$. For any fixed integer $m \ge 0$, the map $(v, f, N) \mapsto f^T N^m v$ is continuous and (2) holds for all sufficiently large $L \ge m$ along the subsequence; passing to the limit yields (1). $\square$

---

## Lemma 2 (Periodic Convergence of Finite Column-Stochastic Matrices)

Let $w \ge 1$, $M \in \mathcal{S}_w$, and $v \in \Delta_w$. Then there exists a positive integer $P$ such that:
1. $P = \mathrm{lcm}(p_1, \dots, p_s)$ for some integers $1 \le p_1, \dots, p_s \le w$ (in particular, $p_i$ is the period of the $i$-th closed strongly connected component of $M$), and
2. there exists $u_0 \in \Delta_w$ such that $\lim_{t \to \infty} \|M^{Pt} v - u_0\|_1 = 0$.

### Proof

Form the directed graph $G = ([w], E)$ with $(u \to u') \in E \iff M_{u', u} > 0$. Since every column of $M$ sums to $1$, every vertex has out-degree at least $1$. Partition $[w]$ into strongly connected components (SCCs). Call an SCC $C$ **closed** if no edge leaves $C$, and let $C_1, \dots, C_s$ be all closed SCCs; let $T := [w] \setminus \bigcup_{i=1}^s C_i$ be the set of transient vertices. Because $G$ is finite and acyclic on SCCs and every vertex has out-degree $\ge 1$, we have $s \ge 1$ and every $u \in T$ has a directed path of length $d_u \in [1, w - 1]$ to some closed SCC.

**Step 1 (Periods and cyclic decomposition).** Fix a closed SCC $C = C_i$. For each $u \in C$, let $S_u := \{\ell \ge 1 : (M^\ell)_{u, u} > 0\}$. Because $u$ has an outgoing edge $(u \to u')$ in $C$ and $C$ contains a simple directed path from $u'$ to $u$ of length $\le |C| - 1$ (length $0$ if $u' = u$), there is a closed walk from $u$ to $u$ of length $\ell_0 \in [1, |C|]$. Thus $S_u \ne \emptyset$ and $p(u) := \gcd(S_u)$ satisfies $1 \le p(u) \le |C| \le w$.

For any $u, u' \in C$, choose directed paths $u \to u'$ (length $d_1$) and $u' \to u$ (length $d_2$). Then $d_1 + d_2 \in S_u$ and $d_1 + \ell + d_2 \in S_u$ for every $\ell \in S_{u'}$, so $p(u)$ divides $\ell$ for all $\ell \in S_{u'}$, giving $p(u) \mid p(u')$. By symmetry, $p(u) = p(u')$; denote this common value by $p_i \in [1, w]$.

Fix $u_0 \in C$ and define $\chi : C \to \mathbb{Z}_{p_i}$ by setting $\chi(u) := d \bmod p_i$ where $d$ is the length of any directed path from $u_0$ to $u$. This is well-defined because for any two paths $u_0 \to u$ of lengths $d, d'$ and any path $u \to u_0$ of length $d_2$, both $d + d_2$ and $d' + d_2$ lie in $S_{u_0}$, so $p_i \mid (d - d')$. Moreover, every edge $(u \to u')$ in $C$ satisfies $\chi(u') \equiv \chi(u) + 1 \pmod{p_i}$. Hence the sets $C_i^{(j)} := \chi^{-1}(j)$ ($j \in \mathbb{Z}_{p_i}$) partition $C_i$ into $p_i$ nonempty sets (all residues mod $p_i$ appear along the closed walk of length $\ell_0 \ge p_i$).

Set $P := \mathrm{lcm}(p_1, \dots, p_s)$ and $A := M^P \in \mathcal{S}_w$. Since $p_i \mid P$, the matrix $A$ preserves every cyclic class $C_i^{(j)}$: whenever $u \in C_i^{(j)}$ and $A_{u', u} > 0$, we have $u' \in C_i^{(j)}$. Therefore, for each $(i, j)$, the restriction $B_{i, j} := A[C_i^{(j)}, C_i^{(j)}]$ is itself a column-stochastic matrix.

**Step 2 (Primitivity and contraction on each $C_i^{(j)}$).** Fix $(i, j)$ and let $q_i := P / p_i \ge 1$. For any $u \in C_i^{(j)}$, the set $S_u / p_i := \{\ell / p_i : \ell \in S_u\} \subseteq \mathbb{N}^+$ is nonempty, closed under addition, and has $\gcd = 1$. By the elementary Frobenius/Schur lemma, there exists $L_u \in \mathbb{N}^+$ such that $S_u / p_i$ contains every integer $\ge L_u$. *(Proof of Schur's lemma: pick finitely many $a_1, \dots, a_m \in S_u/p_i$ with $\gcd = 1$, write $1 = \sum c_\ell a_\ell$ with $c_\ell \in \mathbb{Z}$, write $1 = R_+ - R_-$ with $R_+, R_- \in S_u/p_i \cup \{0\}$ and $R_- \ge 1$ [if $R_- = 0$, $1 \in S_u/p_i$ and $L_u = 1$]. For any $N \ge R_-^2$, divide $N = q R_- + r$ with $0 \le r < R_-$; then $q \ge R_- > r$, so $N = (q - r) R_- + r R_+ \in S_u / p_i$.)*

Now for any $u, u' \in C_i^{(j)}$, pick a path $u \to u'$ in $C_i$ of length $d$. Because $\chi(u) = \chi(u') = j$, $p_i \mid d$; write $d = \rho p_i$ ($\rho \ge 0$). Choose an integer $m_0 \ge L_u$ such that $m_0 + \rho \equiv 0 \pmod{q_i}$ and $m_0 + \rho > 0$, and write $(m_0 + \rho) p_i = r_{u, u'} P$ with $r_{u, u'} \ge 1$. Then $(B_{i, j}^{r_{u, u'}})_{u', u} \ge (M^d)_{u', u} (M^{m_0 p_i})_{u, u} > 0$. Setting $r_0 := \max_{u, u'} r_{u, u'} + \max_{u'} L_{u'}$, for every $u, u' \in C_i^{(j)}$ we have $(r_0 - r_{u, u'}) q_i \ge L_{u'}$, so $(B_{i, j}^{r_0 - r_{u, u'}})_{u', u'} = (M^{(r_0 - r_{u, u'}) P})_{u', u'} > 0$, and hence $(B_{i, j}^{r_0})_{u', u} \ge (B_{i, j}^{r_0 - r_{u, u'}})_{u', u'} (B_{i, j}^{r_{u, u'}})_{u', u} > 0$.

Let $\gamma := \min_{u, u' \in C_i^{(j)}} (B_{i, j}^{r_0})_{u', u} > 0$. For any vector $z \in \mathbb{R}^{|C_i^{(j)}|}$ with $\sum_a z_a = 0$, write $z = z_+ - z_-$ with $z_+, z_- \ge 0$ and $\sum z_+ = \sum z_- = \frac{1}{2}\|z\|_1$. Setting $h := (\frac{\gamma}{2}\|z\|_1) \mathbf{1} \ge 0$, both $B_{i, j}^{r_0} z_+ - h$ and $B_{i, j}^{r_0} z_- - h$ are entrywise nonnegative, so
$$\|B_{i, j}^{r_0} z\|_1 \le \|B_{i, j}^{r_0} z_+ - h\|_1 + \|B_{i, j}^{r_0} z_- - h\|_1 = 2\left(\tfrac{1}{2}\|z\|_1 - |C_i^{(j)}|\tfrac{\gamma}{2}\|z\|_1\right) \le (1 - \gamma)\|z\|_1.$$
Since $B_{i, j}$ preserves $\Delta_{C_i^{(j)}}$, the sets $K_r := B_{i, j}^r(\Delta_{C_i^{(j)}})$ form a nested sequence of nonempty compact sets ($K_0 \supseteq K_1 \supseteq \cdots$) with $\mathrm{diam}_{\ell_1}(K_r) \le 2(1 - \gamma)^{\lfloor r / r_0 \rfloor} \to 0$ (as $\|x - y\|_1 \le 2$ for $x, y \in \Delta_{C_i^{(j)}}$). By Cantor's intersection theorem, $\bigcap_{r \ge 0} K_r = \{\pi_{i, j}\}$ for a unique $\pi_{i, j} \in \Delta_{C_i^{(j)}}$, and for every $x \in \Delta_{C_i^{(j)}}$ and $r \ge 0$,
$$\|B_{i, j}^r x - \pi_{i, j}\|_1 \le 2(1 - \gamma)^{\lfloor r / r_0 \rfloor}. \tag{3}$$

**Step 3 (Transient draining and global convergence).** Define $v_t := M^{Pt} v = A^t v \in \Delta_w$ and $\delta_t := \sum_{u \in T} (v_t)_u$. We show $\delta_t \to 0$. If $T = \emptyset$, then $\delta_t = 0$ for all $t$. Otherwise, for each $u \in T$, pick a path of length $d_u \in [1, w - 1]$ from $u$ to some vertex $u_1$ in some closed SCC $C_i$. Since closed SCCs never leave themselves, $\sum_{u' \notin T} (M^w)_{u', u} \ge \sum_{u' \in C_i} (M^{w - d_u})_{u', u_1} (M^{d_u})_{u_1, u} = (M^{d_u})_{u_1, u} > 0$. Let $\alpha := \min_{u \in T} \sum_{u' \notin T} (M^w)_{u', u} > 0$. Then every column of $(M^w)[T, T]$ sums to at most $1 - \alpha$, and since no edge goes from $[w] \setminus T$ to $T$, induction gives $\sum_{u \in T} (M^{rw} v)_u \le (1 - \alpha)^r$ for all $r \ge 0$. Since $\delta_t$ is nonincreasing in $t$ (no mass leaves $[w] \setminus T$), taking $r = \lfloor Pt / w \rfloor$ yields $\delta_t \le (1 - \alpha)^{\lfloor Pt / w \rfloor} \to 0$.

For each closed cyclic class $C_i^{(j)}$, let $\mu_{i, j}^{(t)} := \sum_{u \in C_i^{(j)}} (v_t)_u$. Because $A$ maps every $C_i^{(j)}$ into itself and maps no other closed cyclic class into $C_i^{(j)}$, the sequence $\mu_{i, j}^{(t)}$ is monotone nondecreasing in $t$ and bounded above by $1$; hence $\mu_{i, j} := \lim_{t \to \infty} \mu_{i, j}^{(t)} \in [0, 1]$ exists. Moreover,
$$\sum_{i, j} \bigl(\mu_{i, j} - \mu_{i, j}^{(t)}\bigr) = \sum_{i, j} \mu_{i, j} - (1 - \delta_t) = \delta_t \xrightarrow{t \to \infty} 0,$$
so $\sum_{i, j} \mu_{i, j} = 1$ and $u_0 := \sum_{i, j} \mu_{i, j} \pi_{i, j} \in \Delta_w$.

Fix any $t_1 \ge 0$ and decompose $v_{t_1} = \sum_{i, j} y_{i, j} + r$, where $y_{i, j}$ is supported on $C_i^{(j)}$ with total mass $\mu_{i, j}^{(t_1)}$ and $r$ is supported on $T$ with $\|r\|_1 = \delta_{t_1}$. For any $t \ge t_1$, writing $s = t - t_1$,
$$v_t - u_0 = \sum_{i, j} \bigl(A^s y_{i, j} - \mu_{i, j}^{(t_1)} \pi_{i, j}\bigr) - \sum_{i, j} \bigl(\mu_{i, j} - \mu_{i, j}^{(t_1)}\bigr) \pi_{i, j} + A^s r.$$
By (3) (trivially if $\mu_{i, j}^{(t_1)} = 0$, and applied to $y_{i, j} / \mu_{i, j}^{(t_1)} \in \Delta_{C_i^{(j)}}$ otherwise), the first sum tends to $0$ in $\ell_1$ as $s \to \infty$. The second sum has $\ell_1$-norm at most $\sum_{i, j} (\mu_{i, j} - \mu_{i, j}^{(t_1)}) = \delta_{t_1}$, and the third has $\|A^s r\|_1 \le \|r\|_1 = \delta_{t_1}$. Thus $\limsup_{t \to \infty} \|v_t - u_0\|_1 \le 2 \delta_{t_1}$ for every $t_1 \ge 0$. Letting $t_1 \to \infty$ gives $\lim_{t \to \infty} \|M^{Pt} v - u_0\|_1 = 0$. $\square$

---

## Proof of Theorem 1

Suppose for contradiction that for some $k \ge 0$, $1 \le w < 2^{k+1}$, $\lambda \in (0, 1)$, and $\varepsilon > 0$, there is an infinite set $I \subseteq \mathbb{N}$ such that every $n \in I$ admits a width-$w$ probabilistic OBDD $P_n$ computing $\mathrm{PartialMOD}_n^k$ with cut-point $\lambda$ and margin $\varepsilon$.

By Lemma 1, there exists $(v^*, f^*, M) \in \Delta_w \times [0, 1]^w \times \mathcal{S}_w$ satisfying (1). By Lemma 2, there exist integers $1 \le p_1, \dots, p_s \le w$, $P = \mathrm{lcm}(p_1, \dots, p_s)$, and $u_0 \in \Delta_w$ such that $\lim_{t \to \infty} \|M^{Pt} v^* - u_0\|_1 = 0$.

Write $P = 2^a Q$ with $a \ge 0$ and $Q$ odd. Because every $p_i$ satisfies $1 \le p_i \le w < 2^{k+1}$, its 2-adic valuation satisfies $v_2(p_i) \le k$ (since $2^{k+1} \mid p_i$ would imply $p_i \ge 2^{k+1}$). Therefore $a = \max_{1 \le i \le s} v_2(p_i) \le k$, so both $2^{k+1 - a}$ and $2^{k - a}$ are positive integers.

For each integer $t \ge 1$, define
$$m_1(t) := 2^{k+1} Q t = P \cdot \bigl(2^{k+1-a} t\bigr), \qquad m_2(t) := 2^{k+1} Q t + 2^k Q = P \cdot \bigl(2^{k+1-a} t + 2^{k-a}\bigr).$$
Because $Q$ is odd, $2^k Q \equiv 2^k \pmod{2^{k+1}}$, so $m_1(t) \equiv 0 \pmod{2^{k+1}}$ and $m_2(t) \equiv 2^k \pmod{2^{k+1}}$ for every $t \ge 1$. Applying (1) yields
$$(f^*)^T M^{m_1(t)} v^* \ge \lambda + \varepsilon/2 \qquad \text{and} \qquad (f^*)^T M^{m_2(t)} v^* \le \lambda - \varepsilon/2 \qquad \forall t \ge 1.$$
Since both $2^{k+1-a} t$ and $2^{k+1-a} t + 2^{k-a}$ are positive integers tending to $\infty$ as $t \to \infty$, Lemma 2 gives
$$\lim_{t \to \infty} (f^*)^T M^{m_1(t)} v^* = (f^*)^T u_0 = \lim_{t \to \infty} (f^*)^T M^{m_2(t)} v^*,$$
hence $\lambda + \varepsilon/2 \le (f^*)^T u_0 \le \lambda - \varepsilon/2$, contradicting $\varepsilon > 0$. $\square$
