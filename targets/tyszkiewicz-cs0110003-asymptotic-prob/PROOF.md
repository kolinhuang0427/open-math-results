# Proof of Tyszkiewicz–Ramer–Hoffmann Conjecture 1 (Decidability and Computability of Asymptotic Probabilities)

## Theorem

Let $c \in (\mathrm{TL}|\mathrm{TL})$ be a conditional object over a finite alphabet $\Omega$, and let $\Pr : \Omega \to \overline{\mathbb{Q}} \cap [0, 1]$ be a probability distribution given as rational or real-algebraic numbers with $\sum_{\omega \in \Omega} \Pr(\{\omega\}) = 1$. (More generally, the theorem holds for any finite-state stochastic matrix $\Pi$ over a computable real subfield $K \subseteq \overline{\mathbb{Q}} \cap \mathbb{R}$, initial distribution $e_{q_0}$, and output partition $Q = Q_1 \sqcup Q_0 \sqcup Q_\bot$, without requiring counter-freeness.)

Then:
1. It is **decidable** whether the asymptotic probability $\Pr(c) = \lim_{n \to \infty} \mathrm{pr}_n(c)$ exists (including checking that $\mathrm{pr}_n(c)$ is defined for all sufficiently large $n$).
2. Whenever $\Pr(c)$ exists, it is a **real algebraic number** in $[0, 1] \cap \overline{\mathbb{Q}}$ whose exact representation (minimal polynomial over $\mathbb{Q}$ and isolating interval, hence arbitrarily many digits) is **effectively computable**.

*(Remark on effectiveness: if $\Pr(\{\omega\})$ were allowed to be arbitrary computable reals given by Turing machines, then even deciding whether $c_2$ from `tt.tex:L1219–1234` has an asymptotic probability would decide $\Pr(a) = 1/2$, which is undecidable. Rational or real-algebraic input probabilities are therefore the natural effective setting.)*

---

## Step 1: Reduction to Nonnegative Matrix Powers

By Theorem `tfae` (`tt.tex:L840–889`), from $c$ we effectively construct a finite deterministic (counter-free) Moore machine $\mathcal{A} = (Q, \Omega, \delta, \mathbf{3}, h, q_0)$ computing $c_\infty$, and its underlying finite Markov chain $\mathcal{X}(\mathcal{A})$ (`L1010–1041`) with stochastic transition matrix $\Pi \in K^{|Q| \times |Q|}$ defined by
$$
\Pi_{q, q'} = \sum_{\omega \in \Omega :\, \delta(q, \omega) = q'} \Pr(\{\omega\}).
$$
Let $Q_1 = h^{-1}(\{1\})$, $Q_{01} = h^{-1}(\{0, 1\})$, and let $w_1, w_{01} \in \{0, 1\}^{|Q|}$ be their indicator column vectors ($0 \le w_1 \le w_{01}$). For every $n \ge 1$,
$$
a_n := \Pr([\![c]\!]_n = 1) = e_{q_0}^T \Pi^n w_1, \qquad
b_n := \Pr([\![c]\!]_n = 0 \text{ or } 1) = e_{q_0}^T \Pi^n w_{01},
$$
and $\mathrm{pr}_n(c) = a_n / b_n$ whenever $b_n > 0$ (undefined when $b_n = 0$).

*(Note: we work directly on $\Pi$ without separating transient and recurrent states; regular, degenerate, strictly degenerate, and strange conditionals are all handled uniformly.)*

---

## Step 2: Period Elimination via $N = \Pi^L$

Let $G = (Q, E)$ be the directed graph with $(q, q') \in E \iff \Pi_{q, q'} > 0$. Call a strongly connected component (SCC) $C$ of $G$ **nonzero** if it contains at least one edge (equivalently, $|C| \ge 2$, or $C = \{u\}$ with $\Pi_{u, u} > 0$). Since $\Pi$ is stochastic, every sink SCC is nonzero, so at least one nonzero SCC exists.

For each nonzero SCC $C$, its period is $d(C) = \gcd\{\text{lengths of directed closed walks in } C\} \ge 1$ (effectively computable by BFS/DFS parity tracking in $C$). Define
$$
L := \mathrm{lcm}\{d(C) : C \text{ is a nonzero SCC of } G\} \ge 1, \qquad N := \Pi^L,
$$
and for each residue $r \in \{0, 1, \dots, L - 1\}$, define the row vector
$$
v_r^T := e_{q_0}^T \Pi^r \in K^{|Q|}.
$$
Then for every $r \in \{0, \dots, L - 1\}$ and every integer $k \ge 1$:
$$
a_{kL + r} = v_r^T N^k w_1, \qquad b_{kL + r} = v_r^T N^k w_{01}.
$$

**Lemma 1 (Primitivity of nonzero SCCs of $N$).** Every nonzero SCC $D$ of the directed graph $G_N$ of $N$ (with $(u, v) \in E_N \iff N_{u, v} > 0$) is **primitive**: $\rho(N_D) > 0$ and there exists $t_0 \ge 1$ such that $(N_D^k)_{u, v} > 0$ for all $u, v \in D$ and all $k \ge t_0$.

*Proof.* Every edge $(u, v)$ of $G_N$ corresponds to a directed walk of length $L$ from $u$ to $v$ in $G$. Thus mutual reachability in $G_N$ implies mutual reachability in $G$, so $D \subseteq C$ for a unique SCC $C$ of $G$. Since $D$ is nonzero, $C$ contains a walk of length $L \ge 1$ and is therefore a nonzero SCC of $G$. Let $d = d(C)$ and let $C = C_0 \sqcup C_1 \sqcup \dots \sqcup C_{d-1}$ be the cyclic decomposition of $C$ (every edge of $G$ inside $C$ goes from $C_j$ to $C_{(j+1) \bmod d}$). Because $d \mid L$, every walk of length $L$ inside $C$ starts and ends in the same cyclic class $C_j$, so no edge of $G_N$ links distinct cyclic classes. By standard Perron–Frobenius theory, for each $j$ the matrix $(\Pi_C^d)|_{C_j}$ is primitive: there exists $t_0 \ge 1$ such that $(\Pi_C^{td})_{u, v} > 0$ for all $u, v \in C_j$ and all $t \ge t_0$. Writing $L = q d$ with $q \ge 1$, for all $k \ge t_0$ we have $kq \ge t_0$ and hence $(N_{C_j}^k)_{u, v} = (\Pi_C^{kq d})_{u, v} > 0$ for all $u, v \in C_j$ (and $N_{C_j} = (\Pi_C^L)|_{C_j}$ because $C$ is an SCC of $G$, so no walk in $G$ can leave $C$ and return to $C$). Hence $D = C_j$ for some $j$, and $N_D$ is primitive (in particular $\rho(N_D) > 0$). $\square$

---

## Step 3: Exact Criterion for Eventual Definedness

For each residue $r \in \{0, \dots, L - 1\}$, let $V_r \subseteq Q$ be the set of all vertices $u \in Q$ that are reachable from $\mathrm{supp}(v_r) = \{x : (v_r)_x > 0\}$ in $G_N$ **and** can reach $Q_{01}$ in $G_N$ (allowing length-$0$ paths). Let $R_r$ be the set of SCCs of $G_N|_{V_r}$. Every walk in $G_N$ from $\mathrm{supp}(v_r)$ to $Q_{01}$ stays entirely within $V_r$, so for all $k \ge 0$ and $w \in \{w_1, w_{01}\}$,
$$
v_r^T N^k w = v_{r, V_r}^T (N_{V_r})^k w_{V_r}.
$$

**Lemma 2 (Eventual positivity).** For each $r \in \{0, \dots, L - 1\}$, $b_{kL+r} > 0$ for all sufficiently large $k$ if and only if $R_r$ contains at least one nonzero SCC. Otherwise, $b_{kL+r} = 0$ for all $k \ge |Q|$.

*Proof.*
- If $R_r$ contains a nonzero SCC $D$, pick $u \in D$. By definition of $V_r$, there exist $d_1, d_2 \ge 0$ such that $(v_r^T N^{d_1})_u > 0$ and $(N^{d_2} w_{01})_u > 0$. By Lemma 1, there exists $t_0 \ge 1$ with $(N_D^t)_{u, u} > 0$ for all $t \ge t_0$. Since $N, v_r, w_{01}$ are nonnegative, for every $k \ge d_1 + d_2 + t_0$,
  $$
  b_{kL+r} \ge (v_r^T N^{d_1})_u (N_D^{k - d_1 - d_2})_{u, u} (N^{d_2} w_{01})_u > 0.
  $$
- If $R_r$ contains no nonzero SCC, then $G_N|_{V_r}$ is a DAG (no directed cycles, not even self-loops), so every directed walk in $V_r$ has length at most $|V_r| - 1 < |Q|$. Thus $b_{kL+r} = 0$ for all $k \ge |Q|$. $\square$

Consequently, $\mathrm{pr}_n(c)$ is defined for all sufficiently large $n$ **if and only if** for every $r \in \{0, \dots, L - 1\}$, $R_r$ contains at least one nonzero SCC. This condition is trivially decidable by graph reachability and SCC decomposition. If it fails for any $r$, then $\Pr(c)$ does not exist and the algorithm outputs `NO`.

---

## Step 4: Exact Residue-Class Limit via Perron–Frobenius and DAG Decomposition

Assume every $R_r$ contains a nonzero SCC, and fix $r \in \{0, \dots, L - 1\}$.

For every nonzero SCC $D \in R_r$, $N_D$ is primitive (Lemma 1), so by Perron–Frobenius its spectral radius $\rho(D) > 0$ is a simple positive real eigenvalue strictly larger in modulus than all other eigenvalues of $N_D$, and it is the unique largest positive real root of the characteristic polynomial $\chi_D(x) = \det(xI - N_D) \in K[x]$. For a zero SCC $D \in R_r$, $\rho(D) = 0$.

Define:
- $\rho_r := \max_{D \in R_r} \rho(D) > 0$,
- $\mathcal{D}_r := \{D \in R_r : \rho(D) = \rho_r\}$ (the nonempty set of dominant SCCs in $R_r$),
- $S_r := \bigcup_{D \in R_r \setminus \mathcal{D}_r} D$ (the union of all strictly subdominant SCCs in $R_r$),
- $m_r \ge 1$: the maximum number of SCCs from $\mathcal{D}_r$ visited along any directed path in the SCC DAG of $R_r$.

Rescale by setting $Q := \rho_r^{-1} N_{V_r}$ (entrywise nonnegative, with entries in $K(\rho_r)$). Note that $\mathrm{pr}_{kL+r}(c) = (v_{r, V_r}^T Q^k w_{1, V_r}) / (v_{r, V_r}^T Q^k w_{01, V_r})$.

- For every $D \in \mathcal{D}_r$, $Q_D$ is primitive with Perron–Frobenius eigenvalue $1$. Let $u_D, y_D \in K(\rho_r)^{|D|}$ be strictly positive right and left eigenvectors of $Q_D$ for eigenvalue $1$ ($Q_D u_D = u_D$, $y_D^T Q_D = y_D^T$, both unique up to positive scalar since $1$ is simple), and set $s_D := y_D^T u_D > 0$ and $L_D := s_D^{-1} u_D y_D^T$. By Perron–Frobenius, $\lim_{k \to \infty} Q_D^k = L_D$. Hence there exists $K_1 \ge 1$ such that $|Q_D^k|_\infty \le K_1$ for all $k \ge 0$ and all $D \in \mathcal{D}_r$. (Here $|M|_\infty := \max_{i, j} |M_{i, j}|$.)
- Ordering the SCCs of $R_r \setminus \mathcal{D}_r$ topologically, $Q_{S_r}$ is block upper-triangular with every diagonal block having spectral radius strictly less than $1$. Thus $\rho(Q_{S_r}) < 1$ (if $S_r = \emptyset$, omit all $S_r$ terms below, treating empty blocks as $0$). Therefore there exist $\theta \in (0, 1)$ and $K_2 \ge 1$ such that $|Q_{S_r}^t|_\infty \le K_2 \theta^t$ for all $t \ge 0$, the matrix $I - Q_{S_r}$ is invertible over $K(\rho_r)$, and its inverse
  $$
  H_r := (I - Q_{S_r})^{-1} = \sum_{t = 0}^{\infty} Q_{S_r}^t
  $$
  converges absolutely and is entrywise nonnegative.

Let $\mathcal{C}_r$ be the (finite, nonempty) set of all directed chains $C = (D_1, \dots, D_{m_r})$ of length $m_r$ consisting of SCCs in $\mathcal{D}_r$ such that $D_j$ can reach $D_{j+1}$ in $G_N|_{V_r}$ for every $1 \le j < m_r$. (Because the SCC graph of $R_r$ is a DAG, $D_1, \dots, D_{m_r}$ are automatically pairwise distinct.)

For $D, D' \in \mathcal{D}_r$ and $w \in \{w_1, w_{01}\}$, define the nonnegative numbers in $K(\rho_r)$:
$$
\begin{aligned}
\alpha(D) &:= \bigl(v_{r, D}^T + v_{r, S_r}^T H_r Q_{S_r, D}\bigr) u_D, \\
\tau(D, D') &:= y_D^T \bigl(Q_{D, D'} + Q_{D, S_r} H_r Q_{S_r, D'}\bigr) u_{D'}, \\
\beta(D, w) &:= y_D^T \bigl(w_D + Q_{D, S_r} H_r w_{S_r}\bigr),
\end{aligned}
$$
and set
$$
\Phi_r(w) := \sum_{C = (D_1, \dots, D_{m_r}) \in \mathcal{C}_r} \frac{\alpha(D_1) \cdot \bigl(\prod_{j=1}^{m_r - 1} \tau(D_j, D_{j+1})\bigr) \cdot \beta(D_{m_r}, w)}{\prod_{j=1}^{m_r} s_{D_j}} \in K(\rho_r).
$$

**Lemma 3 (Exact asymptotics).** For $w \in \{w_1, w_{01}\}$,
$$
\lim_{k \to \infty} \frac{(m_r - 1)!}{k^{m_r - 1}}\, v_{r, V_r}^T Q^k w_{V_r} = \Phi_r(w).
$$
Moreover, $\Phi_r(w_{01}) > 0$ and $0 \le \Phi_r(w_1) \le \Phi_r(w_{01})$.

*Proof.* Because the SCC graph of $R_r$ is a DAG, every walk in $G_N|_{V_r}$ visits any given SCC in a single contiguous block of edges (it can never leave an SCC and return to it). Hence every walk of length $k$ in $V_r$ from $\mathrm{supp}(v_r)$ to $\mathrm{supp}(w_{V_r})$ decomposes **uniquely** by the ordered sequence $C = (D_1, \dots, D_s)$ ($0 \le s \le m_r$) of SCCs in $\mathcal{D}_r$ that it visits:
- If $s = 0$, the walk lies entirely in $S_r$, contributing $v_{r, S_r}^T Q_{S_r}^k w_{S_r}$. Since $|Q_{S_r}^k|_\infty \le K_2 \theta^k$, this decays as $O(\theta^k) \to 0$ (even after multiplying by $(m_r - 1)! / k^{m_r - 1}$).
- If $1 \le s \le m_r$, the walk consists of:
  - an entry pattern $e_0 \in \{0, 1\}$ with parameter $t_0 \ge 0$ ($t_0 = 0$ if $e_0 = 0$): either starting directly in $D_1$ ($e_0 = 0$, vector $v_0 = v_{r, D_1}^T$, step count $0$) or starting in $S_r$, taking $t_0$ steps in $S_r$, and stepping into $D_1$ ($e_0 = 1$, vector $v_0 = v_{r, S_r}^T Q_{S_r}^{t_0} Q_{S_r, D_1}$, step count $t_0 + 1$);
  - for each $j = 1, \dots, s$, exactly $k_j \ge 0$ steps inside $D_j$ (matrix $Q_{D_j}^{k_j}$);
  - for each $j = 1, \dots, s - 1$, a bridge pattern $b_j \in \{0, 1\}$ with parameter $t_j \ge 0$ ($t_j = 0$ if $b_j = 0$): either a single edge $D_j \to D_{j+1}$ ($b_j = 0$, matrix $M_j = Q_{D_j, D_{j+1}}$, step count $1$) or an edge $D_j \to S_r$, $t_j$ steps in $S_r$, and an edge $S_r \to D_{j+1}$ ($b_j = 1$, matrix $M_j = Q_{D_j, S_r} Q_{S_r}^{t_j} Q_{S_r, D_{j+1}}$, step count $t_j + 2$);
  - an exit pattern $e_s \in \{0, 1\}$ with parameter $t_s \ge 0$ ($t_s = 0$ if $e_s = 0$): either ending directly in $D_s$ ($e_s = 0$, vector $w_s = w_{D_s}$, step count $0$) or stepping $D_s \to S_r$ and taking $t_s$ steps in $S_r$ ($e_s = 1$, vector $w_s = Q_{D_s, S_r} Q_{S_r}^{t_s} w_{S_r}$, step count $t_s + 1$);
  subject to $k_1 + \dots + k_s + T(p) = k$, where $p = (e_0, t_0, b_1, t_1, \dots, b_{s-1}, t_{s-1}, e_s, t_s)$ and $T(p)$ is the total entry/bridge/exit step count (note $T(p) \ge \sum_{j=0}^s t_j$).

For each valid $(C, p)$, define its normalized contribution
$$
F_{C, p}(k) := \frac{(m_r - 1)!}{k^{m_r - 1}} \sum_{\substack{k_1, \dots, k_s \ge 0 \\ k_1 + \dots + k_s = k - T(p)}} v_0(p) Q_{D_1}^{k_1} M_1(p) \cdots M_{s-1}(p) Q_{D_s}^{k_s} w_s(p)
$$
(taken as $0$ if $k < T(p)$). Using $|Q_{S_r}^t|_\infty \le K_2 \theta^t$ and $|Q_{D_j}^{k_j}|_\infty \le K_1$, each summand has magnitude bounded by $K_3 \theta^{\sum t_j}$ for a constant $K_3$ independent of $k, t_0, \dots, t_s$. Since the number of nonnegative integer $s$-tuples summing to $k - T(p)$ is $\binom{k - T(p) + s - 1}{s - 1} \le \frac{(k + s - 1)^{s - 1}}{(s - 1)!}$, we obtain the uniform bound
$$
0 \le F_{C, p}(k) \le K_4 \cdot \frac{(k + s - 1)^{s - 1}}{k^{m_r - 1}} \cdot \theta^{\sum_{j=0}^s t_j} \le K_5 \cdot \theta^{\sum_{j=0}^s t_j}
$$
for all $k \ge 1$ and all $(C, p)$ (using $s \le m_r$). Because there are finitely many chains $C$ and $\sum_p \theta^{\sum t_j} \le 2^{s+1} (1 - \theta)^{-(s+1)} < \infty$, for any $\varepsilon > 0$ there exists $T_0$ such that the tail sum over all $(C, p)$ with $\sum t_j > T_0$ is $< \varepsilon$ uniformly for all $k \ge 1$. Hence we may take $\lim_{k \to \infty} F_{C, p}(k)$ term-by-term:
- If $1 \le s < m_r$, then $k^{s - m_r} \to 0$, so $\lim_{k \to \infty} F_{C, p}(k) = 0$.
- If $s = m_r$, then $C \in \mathcal{C}_r$. Fix $p$ and write $T = T(p)$. Let $g_p := v_0(p) L_{D_1} M_1(p) \cdots M_{m_r - 1}(p) L_{D_{m_r}} w_{m_r}(p)$. Given any $\delta > 0$, choose $K_0$ such that $|Q_{D_j}^t - L_{D_j}|_\infty < \delta$ for all $t \ge K_0$ and all $j \in \{1, \dots, m_r\}$. For $k > T + m_r K_0$, split the tuples $(k_1, \dots, k_{m_r})$ summing to $k - T$ into:
  - *bad* tuples (at least one $k_j < K_0$): there are none if $m_r = 1$, and at most $m_r K_0 \binom{k - T + m_r - 2}{m_r - 2}$ if $m_r \ge 2$. Multiplied by $\frac{(m_r - 1)!}{k^{m_r - 1}}$, the bad fraction is at most $m_r (m_r - 1) K_0 \frac{(k + m_r - 2)^{m_r - 2}}{k^{m_r - 1}} \to 0$ as $k \to \infty$;
  - *good* tuples (all $k_j \ge K_0$): by telescoping the product of $m_r$ matrices (each bounded by $K_1$ and within $\delta$ of $L_{D_j}$), each term differs from $g_p$ by at most $K_6(p) \delta$. Since $\frac{(m_r - 1)!}{k^{m_r - 1}} \binom{k - T + m_r - 1}{m_r - 1} \to 1$ as $k \to \infty$, we obtain $\limsup_{k \to \infty} |F_{C, p}(k) - g_p| \le K_6(p) \delta$.
  Since $\delta > 0$ is arbitrary, $\lim_{k \to \infty} F_{C, p}(k) = g_p$.

Summing $g_p$ over all valid $p$ for each $C = (D_1, \dots, D_{m_r}) \in \mathcal{C}_r$ (using absolute convergence of $\sum_{t=0}^\infty Q_{S_r}^t = H_r$ and $L_{D_j} = s_{D_j}^{-1} u_{D_j} y_{D_j}^T$) gives precisely
$$
\sum_p g_p = \frac{\alpha(D_1) \cdot \bigl(\prod_{j=1}^{m_r - 1} \tau(D_j, D_{j+1})\bigr) \cdot \beta(D_{m_r}, w)}{\prod_{j=1}^{m_r} s_{D_j}}.
$$
Summing over $C \in \mathcal{C}_r$ establishes the limit formula.

For strict positivity $\Phi_r(w_{01}) > 0$: pick any chain $C = (D_1, \dots, D_{m_r}) \in \mathcal{C}_r$ (nonempty since $m_r \ge 1$).
- Since $D_1 \in R_r$, $\mathrm{supp}(v_r)$ can reach $D_1$ in $G_N|_{V_r}$. No shortest path can visit another SCC $D_0 \in \mathcal{D}_r$ (else $(D_0, D_1, \dots, D_{m_r})$ would be a chain of length $m_r + 1$, contradicting maximality of $m_r$). Hence all vertices prior to entering $D_1$ lie in $S_r$, so $v_{r, D_1}^T + v_{r, S_r}^T H_r Q_{S_r, D_1}$ is nonzero and nonnegative. Since $u_{D_1}$ is strictly positive entrywise, $\alpha(D_1) > 0$.
- Likewise, for each $1 \le j < m_r$, a walk from $D_j$ to $D_{j+1}$ in $G_N|_{V_r}$ cannot visit any other SCC $D' \in \mathcal{D}_r$ (by maximality of $m_r$), so $Q_{D_j, D_{j+1}} + Q_{D_j, S_r} H_r Q_{S_r, D_{j+1}}$ is nonzero and nonnegative; strict positivity of $y_{D_j}, u_{D_{j+1}}$ gives $\tau(D_j, D_{j+1}) > 0$.
- Likewise, $D_{m_r}$ can reach $Q_{01}$ in $G_N|_{V_r}$ without visiting any other SCC in $\mathcal{D}_r$ (by maximality of $m_r$), so strict positivity of $y_{D_{m_r}}$ gives $\beta(D_{m_r}, w_{01}) > 0$.
Since $s_{D_j} > 0$, every term of $\Phi_r(w_{01})$ is strictly positive, so $\Phi_r(w_{01}) > 0$. Finally, $0 \le w_1 \le w_{01}$ and nonnegativity of all matrices/vectors give $0 \le \Phi_r(w_1) \le \Phi_r(w_{01})$. $\square$

From Lemma 3, for every residue class $r \in \{0, \dots, L - 1\}$,
$$
\lambda_r := \lim_{k \to \infty} \mathrm{pr}_{kL+r}(c) = \frac{\Phi_r(w_1)}{\Phi_r(w_{01})} \in [0, 1] \cap K(\rho_r)
$$
always exists. Therefore $\lim_{n \to \infty} \mathrm{pr}_n(c)$ exists **if and only if** $\lambda_0 = \lambda_1 = \dots = \lambda_{L-1}$, in which case $\Pr(c) = \lambda_0$.

---

## Step 5: Effective Computability in Real Algebraic Arithmetic

Since $\Pr(\{\omega\}) \in \overline{\mathbb{Q}} \cap [0, 1]$, all entries of $\Pi$, $N = \Pi^L$, and $v_r$ lie in an effectively presented real number field $K = \mathbb{Q}(\gamma) \subseteq \overline{\mathbb{Q}} \cap \mathbb{R}$ (given by minimal polynomial and isolating interval; for rational $\Pr$, $K = \mathbb{Q}$).
1. **SCCs, periods, and eventual definedness:** purely combinatorial graph algorithms on the support of $\Pi$ and $N$ (testing entry $> 0$ is decidable in $K$).
2. **Perron roots $\rho(D)$:** for each nonzero SCC $D \in R_r$, compute $\chi_D(x) = \det(xI - N_D) \in K[x]$ (exact field arithmetic), lift to a square-free polynomial in $\mathbb{Q}[x]$ via norm/resultant (or apply Sturm's theorem directly over the real number field $K$), and isolate its unique largest positive real root $\rho(D) \in \overline{\mathbb{Q}} \cap (0, 1]$. Real algebraic comparisons between all $\rho(D)$ compute $\rho_r = \max_{D \in R_r} \rho(D)$ and the exact partition $R_r = \mathcal{D}_r \sqcup (R_r \setminus \mathcal{D}_r)$ (and hence $m_r$ and $\mathcal{C}_r$ by DP on the DAG).
3. **Eigenvectors and resolvent:** in the real number field $K_r := K(\rho_r)$ (constructed via square-free factorization of $\rho_r$'s minimal polynomial over $K$), since $1$ is a simple eigenvalue of $Q_D$, exact Gaussian elimination yields 1D nullspaces for $I - Q_D$ and $I - Q_D^T$; orienting by the sign of the first coordinate gives strictly positive $u_D, y_D \in K_r^{|D|}$ and $s_D = y_D^T u_D > 0$. Since $\rho(Q_{S_r}) < 1$, $I - Q_{S_r}$ is nonsingular over $K_r$, so exact Gaussian elimination computes $H_r = (I - Q_{S_r})^{-1} \in K_r^{|S_r| \times |S_r|}$.
4. **Exact limit comparison and output:** exact field arithmetic in $K_r$ computes $\Phi_r(w_1), \Phi_r(w_{01}) \in K_r$ and $\lambda_r = \Phi_r(w_1) / \Phi_r(w_{01}) \in K_r$ (no square roots needed). Finally, exact real-algebraic equality testing (comparing minimal polynomials and refining isolating intervals in $\mathbb{Q}[x]$, since two distinct real algebraic numbers are separated at a finite precision) decides whether $\lambda_0 = \lambda_1 = \dots = \lambda_{L-1}$. If so, output `YES` and the exact algebraic representation of $\lambda_0$ (from which arbitrarily many digits are computable); otherwise output `NO`. $\square$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/tyszkiewicz-cs0110003-asymptotic-prob/verify.py
```
`verify.py` (zero imports, pure integer arithmetic, zero floats, zero `/`, `//`, `**`, `%`) implements exact reduced rational arithmetic `(num, den)` and exact quadratic field arithmetic `Q(ρ)` (`4ρ^2 - ρ - 1 = 0`, `ρ = (1 + √17)/8`) and checks:
1. Regular conditional `(a | b)` (`Pr(a,b)=1/5, Pr(a^C,b)=2/5, Pr(b^C)=2/5`): `L=1, ρ_0=1, m_0=1`, exact `λ_0 = 1/3`;
2. `c_1` (`tt.tex:L1189`, `Pr(a)=1/3`): `L=2`, `λ_0 = 0 ≠ 1 = λ_1` ⇒ diverges;
3. `c_2` (`tt.tex:L1219`): for `Pr(a)=1/3`, `λ_0 = 1/2 ≠ 1/3 = λ_1` ⇒ diverges (and checks exact `pr_1..pr_6` confirming `pr_{2k} = 1/2`, `pr_{2k+1} = 1/3`); for `Pr(a)=1/2`, `λ_0 = λ_1 = 1/2` ⇒ converges to `1/2`;
4. Degenerate conditional (even residue has empty nonzero SCC set in `R_0`): rejected by Lemma 2;
5. Strange conditional with a **size-2 Jordan block (`m_0 = 2`)**, **irrational Perron root `ρ = (1 + √17)/8`**, and **subdominant cyclic bridge `S_0`** (`ρ_S = 1/4 < ρ`): exact formula computes `λ_0 = Φ_0(w_1)/Φ_0(w_{01}) ∈ Q(ρ)`, exact matrix powers verify `a_k / b_k` approaches `λ_0` with exact integer-cross-multiplied error bound `< 1/50` at `k = 80` and `< 1/100` at `k = 160`.
