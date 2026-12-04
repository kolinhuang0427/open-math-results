# Proof: Unbounded Scalar Capacity of Projective-Hadamard Graphs

This note completely resolves **Open Problem 4** of Blasiak, Kleinberg, and Lubetzky (`arXiv:1004.1379v2`, `bkl-beta.tex` Section 6 `L2285`) in the **affirmative**, proving the tight asymptotic estimate $\beta_1(H(\mathbb{F}_q)) = \Theta(\log q)$ for all prime powers $q \ge 2$ while $\beta(H(\mathbb{F}_q)) = 3$.

---

## 1. Exact Model & Parameters (`bkl-beta.tex` `L178–225`, `L1815–1853`)

For an undirected side-information graph $G = ([n], E)$ (without self-loops):
- A **$1$-bit scalar index code** (`t = 1`, $|\Sigma| = 2^1 = 2$) is a map $\mathrm{Encode} : \{0,1\}^n \to \Sigma_P$ together with decoding functions $\mathrm{Dec}_u : \Sigma_P \times \{0,1\}^{N_G(u)} \to \{0,1\}$ for each $u \in [n]$ such that $\mathrm{Dec}_u(\mathrm{Encode}(x), x_{N_G(u)}) = x_u$ for all $x \in \{0,1\}^n$.
- The **scalar capacity** is $\beta_1(G) = \min \lceil \log_2 |\Sigma_P| \rceil$ over all valid $1$-bit scalar index codes. Equivalently, letting $\Gamma_1(G)$ be the **confusion graph** on $\{0,1\}^n$ in which $x \neq y$ are adjacent iff there exists $u \in [n]$ with $x_u \neq y_u$ and $x_{N_G(u)} = y_{N_G(u)}$, valid codes correspond to proper vertex colorings of $\Gamma_1(G)$, so
  $$\beta_1(G) = \lceil \log_2 \chi(\Gamma_1(G)) \rceil \ge \beta^*(G) := \log_2 \chi_f(\Gamma_1(G)) \ge \beta(G).$$
- For a prime power $q \ge 2$, the **projective-Hadamard graph** $H(\mathbb{F}_q)$ has vertex set
  $$V(H(\mathbb{F}_q)) = \{ [v] \in \mathbb{P}^2(\mathbb{F}_q) : v \cdot v \neq 0 \},$$
  where $u \cdot v = u_1 v_1 + u_2 v_2 + u_3 v_3 \in \mathbb{F}_q$, and two distinct vertices $[u], [v]$ are adjacent iff $u \cdot v \neq 0$.

---

## 2. General Induced-Complement Lower Bound

**Lemma 1 (Induced Complement in the Confusion Graph).**
*For every undirected graph $G = ([n], E)$, the map $u \mapsto e_u \in \{0,1\}^n$ (the $u$-th standard basis vector) is a graph isomorphism from the complement $\overline{G}$ onto the induced subgraph $\Gamma_1(G)[\{e_1, \dots, e_n\}]$.*

*Proof.* Take distinct $u \neq v \in [n]$. Two bitstrings $e_u, e_v$ differ only on coordinates $\{u, v\}$. Thus a vertex $w \in [n]$ satisfies $(e_u)_w \neq (e_v)_w$ iff $w \in \{u, v\}$.
- If $(u, v) \in E(G)$, then $v \in N_G(u)$ and $u \in N_G(v)$, so $(e_u)_{N_G(u)}$ differs from $(e_v)_{N_G(u)}$ at coordinate $v$, and $(e_u)_{N_G(v)}$ differs from $(e_v)_{N_G(v)}$ at coordinate $u$. Hence $e_u$ and $e_v$ are **not** adjacent in $\Gamma_1(G)$.
- If $(u, v) \notin E(G)$, then $v \notin N_G(u)$ (and $u \notin N_G(u)$ as $G$ is loopless), so $(e_u)_j = 0 = (e_v)_j$ for every $j \in N_G(u)$, while $(e_u)_u = 1 \neq 0 = (e_v)_u$. Hence receiver $u$ confuses $e_u$ and $e_v$, so $e_u$ and $e_v$ **are** adjacent in $\Gamma_1(G)$. $\square$

**Corollary 2 (General Logarithmic Clique-Cover Lower Bound).**
*For every undirected graph $G$,*
$$\beta_1(G) \ge \lceil \log_2 \overline{\chi}(G) \rceil \qquad\text{and}\qquad \beta_1(G) \ge \beta^*(G) \ge \log_2 \overline{\chi}_f(G),$$
*where $\overline{\chi}(G) = \chi(\overline{G})$ and $\overline{\chi}_f(G) = \chi_f(\overline{G})$ are the clique-cover and fractional clique-cover numbers of $G$.*

*Proof.* Since $\overline{G}$ is an induced subgraph of $\Gamma_1(G)$ by Lemma 1, $\chi(\Gamma_1(G)) \ge \chi(\overline{G}) = \overline{\chi}(G)$ and $\chi_f(\Gamma_1(G)) \ge \chi_f(\overline{G}) = \overline{\chi}_f(G)$. Taking base-2 logarithms and using $\beta_1(G) = \lceil \log_2 \chi(\Gamma_1(G)) \rceil \ge \log_2 \chi_f(\Gamma_1(G)) = \beta^*(G)$ completes the proof. $\square$

*(Remark: Even directly without $\Gamma_1$, any valid code $\mathrm{Encode}: \{0,1\}^n \to \Sigma_P$ partitions $V(G)$ into $|\Sigma_P|$ cliques $\{u \in [n] : \mathrm{Encode}(e_u) = c\}$, immediately giving $|\Sigma_P| \ge \overline{\chi}(G)$.)*

---

## 3. Exact Vertex Count and Clique Bound for $H(\mathbb{F}_q)$

**Lemma 3 (Vertex Count).**
*For every prime power $q \ge 2$, $|V(H(\mathbb{F}_q))| = q^2$.*

*Proof.* The projective plane $\mathbb{P}^2(\mathbb{F}_q)$ has $N = q^2 + q + 1$ points. Let $C = \{[x:y:z] \in \mathbb{P}^2(\mathbb{F}_q) : x^2 + y^2 + z^2 = 0\}$ be the self-orthogonal set.
- If $\operatorname{char}(\mathbb{F}_q) = 2$, then $x^2 + y^2 + z^2 = (x + y + z)^2 = 0 \iff x + y + z = 0$, a projective line in $\mathbb{P}^2(\mathbb{F}_q)$ containing $q + 1$ points.
- If $\operatorname{char}(\mathbb{F}_q) = p$ is odd, $\{1 + y^2 : y \in \mathbb{F}_q\}$ and $\{-z^2 : z \in \mathbb{F}_q\}$ each take $(q+1)/2$ values in $\mathbb{F}_q$, so by pigeonhole $C$ is nonempty; fix $P_0 = [v_0] \in C$. Because the bilinear form $u \cdot v$ is nondegenerate ($\det I_3 = 1 \neq 0$), the polar $v_0^\perp$ is a projective line through $P_0$. Every line $L$ through $P_0$ satisfies $Q(v_0 + t w) = t^2(w \cdot w) + 2t(v_0 \cdot w)$. If $L = v_0^\perp$ ($v_0 \cdot w = 0$), then $w \cdot w \neq 0$ (otherwise $L \subseteq C$, contradicting nondegeneracy of the ternary quadratic form since $w$ and $v_0$ would span an isotropic plane inside $\mathbb{F}_q^3$), so $L \cap C = \{P_0\}$. For each of the other $q$ lines through $P_0$, $v_0 \cdot w \neq 0$, giving a unique nonzero root $t = -2(v_0 \cdot w)/(w \cdot w)$ if $w \cdot w \neq 0$, or $[w] \in C$ ($t = \infty$) if $w \cdot w = 0$ — in every case one additional point of $C$. Thus $|C| = q + 1$.

In all characteristics, $|V(H(\mathbb{F}_q))| = (q^2 + q + 1) - (q + 1) = q^2$. $\square$

**Lemma 4 (Exact Spectral Clique Bound).**
*For every prime power $q \ge 2$, every clique $S \subseteq V(H(\mathbb{F}_q))$ satisfies*
$$|S| \le \frac{(q^2 + q + 1)\sqrt{q}}{q + \sqrt{q} + 1} = q^{3/2} - q + \sqrt{q},$$
*and consequently $\overline{\chi}(H(\mathbb{F}_q)) \ge \overline{\chi}_f(H(\mathbb{F}_q)) \ge \frac{q^2}{\omega(H(\mathbb{F}_q))} \ge \frac{q^{3/2}}{q - \sqrt{q} + 1} > \sqrt{q}$.*

*(Note: `bkl-beta.tex L1849` contains a minor arithmetic sign slip writing $(q+1)-\lambda_N = q - \sqrt{q} + 1$ instead of $q + \sqrt{q} + 1$, giving $q^{3/2} + q + \sqrt{q}$; the true quotient is tighter with $-q$.)*

*Proof.* Index $N = q^2 + q + 1$ points of $\mathbb{P}^2(\mathbb{F}_q)$ and let $A \in \{0,1\}^{N \times N}$ be the symmetric matrix with $A_{uv} = 1 \iff u \cdot v = 0$ (including loops $A_{uu} = 1$ for $[u] \in C$). Every polar $u^\perp$ is a projective line of $q + 1$ points, and any two distinct projective lines meet in a unique point, so:
$$(A^2)_{uu} = \sum_w A_{uw} = q + 1, \qquad (A^2)_{uv} = |u^\perp \cap v^\perp| = 1 \quad (u \neq v).$$
Hence $A^2 = qI + J$ identically. For any clique $S \subseteq V(H(\mathbb{F}_q))$, every $u, v \in S$ (including $u = v$) has $u \cdot v \neq 0$, so $\mathbf{1}_S^T A \mathbf{1}_S = 0$. Write $\mathbf{1}_S = \frac{|S|}{N}\mathbf{1} + w$ with $w \perp \mathbf{1}$. Since $A\mathbf{1} = (q+1)\mathbf{1}$, $A w \perp \mathbf{1}$, and $A^2 w = (qI + J)w = q w$, all eigenvalues of $A$ on $\mathbf{1}^\perp$ lie in $\{-\sqrt{q}, +\sqrt{q}\}$, so $w^T A w \ge -\sqrt{q}\|w\|_2^2 = -\sqrt{q}\bigl(|S| - \frac{|S|^2}{N}\bigr)$. Therefore
$$0 = \mathbf{1}_S^T A \mathbf{1}_S \ge (q+1)\frac{|S|^2}{N} - \sqrt{q}\left(|S| - \frac{|S|^2}{N}\right) \implies (q + \sqrt{q} + 1)|S| \le N\sqrt{q}.$$
Using the exact polynomial identity $(x^2 + x + 1)(x^3 - x^2 + x) = x^5 + x^3 + x$ at $x = \sqrt{q}$ gives $\omega(H(\mathbb{F}_q)) \le q^{3/2} - q + \sqrt{q}$. By Lemma 3,
$$\overline{\chi}(H(\mathbb{F}_q)) \ge \overline{\chi}_f(H(\mathbb{F}_q)) \ge \frac{|V(H(\mathbb{F}_q))|}{\omega(H(\mathbb{F}_q))} \ge \frac{q^2}{q^{3/2} - q + \sqrt{q}} = \frac{q^{3/2}}{q - \sqrt{q} + 1} > \sqrt{q},$$
where the strict inequality holds because $\sqrt{q} > 1$ for all $q \ge 2$. $\square$

---

## 4. Main Theorem: Tight Bounds $\beta_1(H(\mathbb{F}_q)) = \Theta(\log q)$

**Theorem 5 (Affirmative Resolution of BKL Open Problem 4).**
*For every prime power $q \ge 2$, the projective-Hadamard graph $H(\mathbb{F}_q)$ on $n = q^2$ vertices satisfies $\beta(H(\mathbb{F}_q)) = 3$ and*
$$\frac{1}{2}\log_2 q < \log_2\!\left(\frac{q^{3/2}}{q - \sqrt{q} + 1}\right) \le \beta^*(H(\mathbb{F}_q)) \le \beta_1(H(\mathbb{F}_q)) \le \lceil 3 \log_2 q \rceil.$$
*In particular:*
1. *$\beta_1(H(\mathbb{F}_q)) = \Theta(\log q) = \Theta(\log n) \to \infty$ as $q \to \infty$ (answering `bkl-beta.tex L2285` **YES**).*
2. *For $q \ge 64$, $\overline{\chi}_f(H(\mathbb{F}_q)) > 8$, yielding $\beta_1(H(\mathbb{F}_q)) \ge 4 > 3 = \beta(H(\mathbb{F}_q))$ and an unbounded multiplicative ratio $\beta_1(H(\mathbb{F}_q)) / \beta(H(\mathbb{F}_q)) = \Theta(\log n)$ on graphs.*
3. *For every fixed finite field $\mathbb{F}_r$, the linear scalar minrank also grows unboundedly: $\mathrm{minrk}_{\mathbb{F}_r}(H(\mathbb{F}_q)) \ge \frac{1}{2}\log_r \overline{\chi}(H(\mathbb{F}_q)) > \frac{1}{4}\log_r q \to \infty$ (and for $q = 2^k$, $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$).*

*Proof.*
- **Lower bound:** Combine Corollary 2 with Lemma 4:
  $$\beta_1(H(\mathbb{F}_q)) \ge \beta^*(H(\mathbb{F}_q)) \ge \log_2 \overline{\chi}_f(H(\mathbb{F}_q)) \ge \log_2\!\left(\frac{q^{3/2}}{q - \sqrt{q} + 1}\right) > \frac{1}{2}\log_2 q.$$
  At $q = 64$, $\frac{64^{3/2}}{64 - 8 + 1} = \frac{512}{57} > 8$, so $\beta^*(H(\mathbb{F}_{64})) > 3$ and $\beta_1(H(\mathbb{F}_{64})) \ge 4$.
- **Upper bound:** Fix one representative vector $v_u \in \mathbb{F}_q^3$ for each $[u] \in V(H(\mathbb{F}_q))$. Define the $1$-bit scalar code $\mathrm{Encode} : \{0,1\}^n \to \mathbb{F}_q^3$ by
  $$\mathrm{Encode}(x) = \sum_{u \in V} x_u v_u \in \mathbb{F}_q^3 \qquad (x_u \in \{0,1\} \subseteq \mathbb{F}_q).$$
  The message alphabet has size $|\Sigma_P| \le |\mathbb{F}_q^3| = q^3$, so its bit length is $\lceil \log_2 |\Sigma_P| \rceil \le \lceil 3 \log_2 q \rceil$. For each receiver $u \in V$, every $w \in V \setminus (\{u\} \cup N_H(u))$ satisfies $v_u \cdot v_w = 0$. Hence
  $$v_u \cdot \mathrm{Encode}(x) - \sum_{w \in N_H(u)} x_w (v_u \cdot v_w) = x_u (v_u \cdot v_u) \in \mathbb{F}_q.$$
  Since $v_u \cdot v_u \neq 0$ in $\mathbb{F}_q$, dividing by $(v_u \cdot v_u)$ recovers $x_u \in \{0,1\}$ uniquely. Thus $\beta_1(H(\mathbb{F}_q)) \le \lceil 3 \log_2 q \rceil$.
- **Fixed finite-field linear minrank:** If $M = U V^T$ over $\mathbb{F}_r$ has rank $d$ with $M_{uu} \neq 0$ and $M_{uw} = 0$ for $(u,w) \notin E(H(\mathbb{F}_q))$, where $U, V \in \mathbb{F}_r^{n \times d}$, then any two vertices $u, w$ with $(U_u, V_u) = (U_w, V_w)$ satisfy $M_{uw} = U_u \cdot V_w = U_u \cdot V_u = M_{uu} \neq 0$, hence $(u,w) \in E(H(\mathbb{F}_q))$. Thus the pairs $(U_u, V_u)$ partition $V(H(\mathbb{F}_q))$ into at most $|\mathbb{F}_r^d|^2 = r^{2d}$ cliques, giving $\overline{\chi}(H(\mathbb{F}_q)) \le r^{2d}$ and $d \ge \frac{1}{2}\log_r \overline{\chi}(H(\mathbb{F}_q)) > \frac{1}{4}\log_r q$. When $q = 2^k$, viewing $\mathbb{F}_{2^k}^3 \cong \mathbb{F}_2^{3k}$ makes $\mathrm{Encode}(x)$ $\mathbb{F}_2$-linear, so $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$. $\square$

---

## 5. Computational Verification Summary (`verify.py`)

`verify.py` verifies all finite-field, spectral, coding, and small-graph properties via exact integer/finite-field arithmetic (`Suite 0` AST purity check, `Suites 1–4` mathematical verification):
- **Suite 1 (Induced Complement & Exact Small Confusion Graphs):** Explicitly constructs $H(\mathbb{F}_q)$ and verifies $|V(H(\mathbb{F}_q))| = q^2$ and $A_G^2 = qI + J$ and Lemma 1 ($\Gamma_1(H(\mathbb{F}_q))[\{e_u\}] \cong \overline{H(\mathbb{F}_q)}$) directly on $q \in \{2, 3, 4, 5, 7, 8, 9\}$, plus exact confusion-graph chromatic number $\chi(\Gamma_1(H(\mathbb{F}_2))) = 8$ ($\beta_1 = 3$, matching $\alpha = 3 = \overline{\chi}$), $\chi(\Gamma_1(H(\mathbb{F}_3))) = 8$ ($\beta_1 = 3$), and exact $\overline{\chi}(H(\mathbb{F}_q))$ via SAT for $q \in \{2, 3, 4, 5, 7\}$.
- **Suite 2 (Spectral Polynomial Identity & Integer Hoffman Bound):** Verifies $(x^2+x+1)(x^3-x^2+x) = x^5+x^3+x$ identically in $\mathbb{Z}[x]$ and tests the integer squared inequality $(q+1)^2 |S|^2 \le q(N - |S|)^2$ and strict $\overline{\chi}_f > \sqrt{q}$ lower bound across $q \in \{2, \dots, 200\}$, including the explicit threshold at $q = 64$ ($|S| \le 456 \implies 4096 \cdot 1 > 8 \cdot 456$, forcing $\beta^*(H(\mathbb{F}_{64})) > 3$ and $\beta_1 \ge 4$).
- **Suite 3 ($\mathbb{F}_q$-Gram Scalar Encoder & Decoder):** Exhaustively tests the $\mathbb{F}_q$-Gram encoder/decoder over all $2^{q^2}$ inputs for $q = 2, 3$ and over 256 deterministic message vectors for $q = 4, 5, 7, 8, 9, 11$, confirming 100% exact bit recovery for every vertex $u \in V(H(\mathbb{F}_q))$ within $\lceil 3 \log_2 q \rceil$ bits.
- **Suite 4 (Fixed Finite-Field Minrank Clique-Cover Bound):** Verifies $\mathrm{minrk}_2(H(\mathbb{F}_3)) = 3$, $\mathrm{minrk}_2(H(\mathbb{F}_4)) = 4$, $\mathrm{minrk}_2(H(\mathbb{F}_5)) = 4$ by PySAT and validates the clique-partition property of every $(U_u, V_u)$ pair in the explicit rank factorizations.
