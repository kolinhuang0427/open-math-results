# Exact Pinpointing of the Tseitin $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^{\epsilon}$ Threshold at $\epsilon = 2^{-\Theta(n)}$

**Target:** Fedor Part, *Nonnegative Rank Bounds for the Algebraic Monotone Calculus*, `arXiv:2611.01055v1` [`cs.CC`] (`ECCC TR26-305`), **Section 5** (*Conclusion and open problems*), **Open Problem 3** (*The Tseitin threshold*, `main.tex` L3873–3880).

**Quoted Open Problem (`Open Problem 3`):**
> *For a constant-degree expander, Theorem 3.24 (`thm:tseitin-lb-arbitrary`) gives $\mathrm{rk}^\otimes_+(T^\epsilon) \ge 2^{\Omega(\epsilon n)}$ when $\epsilon = \omega(\log n / n)$, hence an exponential bound at constant shift and a superpolynomial bound throughout that range. The rank is $O(n^3)$ at $\epsilon = 2^{-\Theta(n\log n)}$ by Theorem 3.29 (`thm:tseitin-tiny-shift`). Where between the two the transition occurs is open, as is whether the quadratic product rank of Lemma 3.28 (`lem:weak-parity`) is optimal for a weakly biased parity.*

---

## Executive Summary

We resolve the main question of **Open Problem 3** of Part (`arXiv:2611.01055v1`) completely and sharply, pinpointing the Tseitin $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^{\epsilon}$ phase transition on constant-degree expanders from **both** sides at the exact exponential scale **$\epsilon = 2^{-\Theta(n)}$**, and establishing tight threshold and unconditional linear rank bounds for weakly biased parity:

1. **Exponential Lower Bound All the Way Down to $\epsilon = 2^{-\Omega(n)}$ (Theorem 1 & Corollary 1):**
   Replacing Part's two-stratum witness ($Q_3$ vs. $Q_{k^*}$ with $k^* = \Theta(1/\epsilon)$, which hits an intrinsic barrier at $\epsilon = \Omega(\log n / n)$) with an explicit multi-stratum **Degree-$D$ Quadratic-Lagrange Extrapolation Witness** across $D + 1$ quadratically spaced odd defect strata $k_j = 2(j + \lfloor j^2 / B \rfloor) + 1$, we prove that for every simple, connected, bridgeless, $d$-regular graph $G = (V, E)$ ($d \ge 3$, $n = |V|$) with edge expansion $h > 0$, girth $g > 4/h$, and odd total Tseitin charge, setting $\bar{h} := \min\{h, 2\}$ and $D := \lfloor \bar{h}^2 n / 256 \rfloor$, whenever $n \ge 17{,}408 / \bar{h}^4$ and for **every** $\epsilon \in (0, 1]$:
   $$\mathrm{rk}^\otimes_+\bigl(\chi(\mathsf{TS}_G) - \epsilon \cdot \chi(1)\bigr) \;\ge\; \frac{\epsilon}{16 n D^4}\exp\!\left(\frac{\bar{h}}{12}\, D\right) \;=\; \epsilon \cdot 2^{\Omega(\bar{h}^3 n)}.$$
   In particular, on any constant-degree expander family with girth $> 4/h$ (e.g., Lubotzky–Phillips–Sarnak Ramanujan graphs as in Corollary 3.26), every $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proof of $\mathsf{TS}_G$ has size $2^{\Omega(n)}$ throughout $\epsilon \ge 2^{-c_1(h) n}$, eliminating the $\epsilon = \omega(\log n / n)$ limitation of Theorem 3.24 (`thm:tseitin-lb-arbitrary`).
2. **Matching $O(n^3)$ Upper Bound Up to $\epsilon = 2^{-\Theta(n)}$ via Chebyshev Weak Parity (Theorem 2 & Corollary 2):**
   Replacing the equispaced nodes $t_j = j/\ell^2$ and linear telescoping of Lemma 3.28 (`lem:weak-parity`, $\delta_s = 2^{-\Theta(s\log s)}$) with **Chebyshev extrema** $t_j = \cos(j\pi/(s-1)) \in [-1, 1]$ and an exact $(s-1)$-term **binary telescoping identity**, we prove that for every $s \ge 2$ and every $\theta \in \mathbb{R}$ with $|\theta| \le 4^{-(s - 2)} = 16 \cdot 4^{-s}$,
   $$\mathrm{rk}^\otimes_+\!\left(1 + \theta \prod_{i=1}^{s} z_i\right) \;\le\; s^2.$$
   Plugging this into the vertex-ordering telescoping identity (Lemma 3.27, `lem:telescope`) yields, for every graph $G = (V, E)$ of maximum degree $d$, odd total charge, and cutwidth $\mathrm{cw}(G) \le |E|$,
   $$\mathrm{rk}^\otimes_+\bigl(\chi(\mathsf{TS}_G) - \epsilon \cdot \chi(1)\bigr) \;\le\; 2^{d - 1} |V| \cdot \max\bigl\{1,\, \mathrm{cw}(G)^2\bigr\} \qquad \forall\, 0 < \epsilon \le \min\bigl\{1,\, 4^{-(\mathrm{cw}(G) - 2)}\bigr\}.$$
   For fixed-degree expanders ($\mathrm{cw}(G) \le |E| = dn/2$), this gives $O(n^3)$-size $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proofs at $\epsilon = 2^{-\Theta(n)}$, slashing the $\log n$ factor from the exponent of Theorem 3.29 (`thm:tseitin-tiny-shift`) and Corollary 3.30 (`cor:tiny-shift-separation`).
3. **Tight Weak-Parity Lower Bounds (Theorem 3) & Honest Scope:**
   For the weakly biased parity tensor $f_{s, \theta}(z) = 1 + \theta \prod_{i=1}^s z_i$ on $\{-1, +1\}^s$ ($0 < |\theta| \le 1$):
   - *(a) Tight exponential bias threshold:* Modal domination gives $\mathrm{rk}^\otimes_+(f_{s, \theta}) \ge \frac{|\theta|}{1 + |\theta|}\, 2^s$, which is exact at $|\theta| = 1$ ($\mathrm{rk}^\otimes_+ = 2^{s-1}$) and proves that polynomial nonnegative tensor rank for $f_{s, \theta}$ is impossible unless $|\theta| \le \mathrm{poly}(s) \cdot 2^{-s}$. Thus the $|\theta| = 2^{-\Theta(s)}$ threshold of Theorem 2A is optimal up to the base of the exponent.
   - *(b) Unconditional linear rank lower bound:* Degree-$2$ Fourier orthogonality yields $\mathrm{rk}^\otimes_+(f_{s, \theta}) \ge s + 1$ for every $s \ge 3$ and every $\theta \ne 0$ (while $\mathrm{rk}^\otimes_+(f_{2, \theta}) = 2$ for every $0 < |\theta| \le 1$).
   - **Honest Scope Note:** Theorems 1 and 2 completely settle the Tseitin threshold question of Open Problem 3 (between $\omega(\log n / n)$ and $2^{-\Theta(n\log n)}$, the transition occurs at $\epsilon = 2^{-\Theta(n)}$), and Theorem 3 establishes both the optimal bias scale $|\theta| = 2^{-\Theta(s)}$ and the first unconditional lower bound $\ge s + 1$ ($s \ge 3$) on weak-parity nonnegative tensor rank. Determining the exact asymptotic exponent $\beta \in [1, 2]$ in $\inf_{\theta > 0} \mathrm{rk}^\otimes_+(1 + \theta \prod_{i=1}^s z_i) = \Theta(s^\beta)$ (closing the remaining gap between $s + 1$ and $s^2$ in the secondary clause of Open Problem 3) remains open.

---

## 1. Preliminaries, Definitions, and Self-Contained Ingredients

We follow the exact notation of Part (`arXiv:2611.01055v1`, Sections 2.3 and 3.3).

### 1.1 Monotone Tensor Rank and $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^{\epsilon}$

For a finite variable set $E$ of size $|E|$, consider the real vector space $\mathbb{R}^{\{0, 1\}^E}$ identified with multilinear tensors in $\bigotimes_{e \in E} \langle x_e^0, x_e^1 \rangle$. A **rank-one nonnegative tensor** is a function $R : \{0, 1\}^E \to \mathbb{R}_{\ge 0}$ of the product form
$$R(x) \;=\; \eta \prod_{e \in E} \bigl(p_e x_e + (1 - p_e)(1 - x_e)\bigr), \qquad \eta \ge 0,\; p_e \in [0, 1].$$
Equivalently, in $\pm 1$ coordinates $z_e := (-1)^{x_e} \in \{-1, +1\}$ (Lemma 2.6, `lem:pm-rank-one`), a rank-one nonnegative tensor is a nonnegative product $\prod_{e \in E} g_e(z_e)$ where each $g_e : \{-1, +1\} \to \mathbb{R}_{\ge 0}$, or equivalently $c \prod_{e \in E} (1 + q_e z_e)$ with $c \ge 0$ and $q_e \in [-1, 1]$ (where $q_e = 1 - 2 p_e$, and $\nu_{q_e}(x_e) := \frac{1 + q_e (-1)^{x_e}}{2}$ is the Bernoulli distribution on $\{0, 1\}$ with parameter $p_e$). The **nonnegative tensor rank** $\mathrm{rk}^\otimes_+(F)$ of $F : \{0, 1\}^E \to \mathbb{R}_{\ge 0}$ is the minimum integer $r \ge 0$ such that $F = \sum_{j=1}^r R_j$ with each $R_j$ rank-one nonnegative.

For a DNF tautology $A$ on variables $\{x_e\}_{e \in E}$ (dual to an unsatisfiable CNF $C = \neg A$), $\chi(A)$ has coefficient $c_A(x) = \mathrm{viol}_C(x) \ge 1$ (the number of satisfied terms of $A$, i.e. falsified clauses of $C$) at $x \in \{0, 1\}^E$, and $\chi(1)$ has coefficient $1$ at every $x \in \{0, 1\}^E$. By Definition 2.4 (`def:SHAMC`) and Corollary 2.9 (`lem:autosml`, automatic set-multilinearity at depth three), the size of every $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proof (general depth-three monotone arithmetic expression computing $\chi(A) - \epsilon \cdot \chi(1)$) is at least $\mathrm{rk}^\otimes_+(\chi(A) - \epsilon \cdot \chi(1))$, and conversely every rank-$r$ nonnegative product decomposition of $\chi(A) - \epsilon \cdot \chi(1)$ gives a $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proof of size $r$.

### 1.2 The Tseitin Target $T^\epsilon$ and Defect Strata

Let $G = (V, E)$ be a simple, connected, undirected graph on $n = |V|$ vertices equipped with a charge function $c : V \to \mathbb{F}_2$ of odd total parity $\sum_{v \in V} c(v) \equiv 1 \pmod 2$. The Tseitin DNF $\mathsf{TS}_G$ has, for each vertex $v \in V$, the $2^{\deg(v) - 1}$ terms corresponding to local assignments of $\delta(v)$ violating $\bigoplus_{e \ni v} x_e = c(v)$. Writing $B_v(x) := \mathbf{1}\bigl[\bigoplus_{e \ni v} x_e \ne c(v)\bigr] = \frac{1 - s_v(z)}{2}$ where $s_v(z) := (-1)^{c(v)} \prod_{e \ni v} z_e$, the defect vector of $x \in \{0, 1\}^E$ is $\partial x + c \in \mathbb{F}_2^V$ (where $(\partial x)_v := \bigoplus_{e \ni v} x_e$), its defect count is $k(x) := |\mathrm{supp}(\partial x + c)| = \sum_{v \in V} B_v(x)$, and the $\epsilon$-shifted target is
$$T^\epsilon(x) \;:=\; \bigl[\mathbf{x}^x\bigr]\bigl(\chi(\mathsf{TS}_G) - \epsilon \cdot \chi(1)\bigr) \;=\; k(x) - \epsilon \qquad (\epsilon \in (0, 1]).$$
We denote the $k$-defect stratum by $Q_k := \{x \in \{0, 1\}^E : k(x) = k\}$ and the $\mathbb{F}_2$-cycle space of any subgraph $H \subseteq G$ by $Z(H) := \ker(\partial_H)$, which satisfies $\dim Z(H) = |E(H)| - |V(H)| + c(H)$ where $c(H)$ is the number of connected components of $H$.

For completeness, we recall four elementary structural lemmas from Part (`arXiv:2611.01055v1`, Section 3.3) with brief self-contained proofs.

**Lemma 1.1 (Defect Strata; cf. Lemma 3.9, `lem:strata`).**
*Let $H = (V_H, E_H)$ be a graph with charge $c_H : V_H \to \mathbb{F}_2$.*
1. *Every $x \in \{0, 1\}^{E_H}$ satisfies $\sum_{v \in V_H} (\partial_H x + c_H)_v \equiv \sum_{v \in V_H} c_H(v) \pmod 2$.*
2. *If $H$ is connected, then every subset $S \subseteq V_H$ with $|S| \equiv \sum_{v \in V_H} c_H(v) \pmod 2$ occurs as the defect set of exactly $2^{\dim Z(H)} = 2^{|E_H| - |V_H| + 1}$ assignments $x \in \{0, 1\}^{E_H}$. In particular, for connected $G$ on $n$ vertices with odd total charge, $Q_k = \emptyset$ for even $k$ and $|Q_k| = \binom{n}{k} 2^{\dim Z(G)}$ for every odd $k \in \{1, 3, \dots, n\}$.*

*Proof.* Over $\mathbb{F}_2$, $\sum_{v} (\partial_H x)_v = \sum_{e \in E_H} 2 x_e = 0$, proving (1). If $H$ is connected, paths between pairs of vertices have boundaries $e_u + e_v$, which span the $(|V_H| - 1)$-dimensional even-weight subspace of $\mathbb{F}_2^{V_H}$. By rank–nullity, $\dim \ker \partial_H = |E_H| - |V_H| + 1$, so every vector in the coset $c_H + \mathrm{im}\,\partial_H$ has exactly $2^{\dim Z(H)}$ preimages. $\square$

**Lemma 1.2 (Canonical Subcube Refinement and Modal Domination; cf. Lemmas 3.22–3.23).**
*Every rank-one nonnegative tensor $R = \eta \mu_q$ ($\eta \ge 0$, $\mu_q = \bigotimes_{e \in E} \nu_{q_e}$, $q_e \in [-1, 1]$) satisfying $R(x) \le T^\epsilon(x)$ pointwise on $\{0, 1\}^E$ admits an exact nonnegative decomposition into subcube indicators*
$$R(x) \;=\; \sum_{F \subseteq E} w_F \cdot \mathbf{1}_{C_{q, F}}(x), \qquad w_F \ge 0, \qquad \sum_{F \subseteq E} w_F \;=\; R(x^*) \;\le\; n - \epsilon,$$
*where $b(q_e) := 0$ if $q_e \ge 0$ and $1$ if $q_e < 0$, $x^* := (b(q_e))_{e \in E}$ is the modal assignment of $\mu_q$, and $C_{q, F} := \{x \in \{0, 1\}^E : x_e = b(q_e)\;\forall e \in F\}$.*

*Proof.* Put $a_e := |q_e| \in [0, 1]$. For each coordinate $e \in E$, the one-bit identity $\nu_{q_e}(x_e) = \frac{1 + q_e(-1)^{x_e}}{2} = a_e \mathbf{1}[x_e = b(q_e)] + \frac{1 - a_e}{2}$ holds for both $x_e = b(q_e)$ (giving $\frac{1 + a_e}{2}$) and $x_e \ne b(q_e)$ (giving $\frac{1 - a_e}{2}$). Multiplying over all $e \in E$ yields
$$\mu_q(x) \;=\; \sum_{F \subseteq E} \left(\prod_{e \in F} a_e \prod_{e \notin F} \frac{1 - a_e}{2}\right) \mathbf{1}_{C_{q, F}}(x).$$
Setting $w_F := \eta \prod_{e \in F} a_e \prod_{e \notin F} \frac{1 - a_e}{2} \ge 0$, we have $R(x) = \sum_{F \subseteq E} w_F \mathbf{1}_{C_{q, F}}(x)$ identically. Moreover, $x^* \in C_{q, F}$ for every $F \subseteq E$, so evaluating at $x^*$ gives $\sum_{F \subseteq E} w_F = R(x^*) \le T^\epsilon(x^*) = k(x^*) - \epsilon \le n - \epsilon$. $\square$

**Lemma 1.3 (Pruning and Cut-Cost for Cycle-Rank Drop; cf. Lemmas 3.16–3.17).**
*Let $G = (V, E)$ be a simple, connected, bridgeless, $d$-regular graph ($d \ge 3$) on $n$ vertices with edge expansion $h := \min_{0 < |S| \le n/2} \frac{|E(S, V \setminus S)|}{|S|} > 0$ and girth $g > 4/h$. Put $\bar{h} := \min\{h, 2\} \in (0, 2]$. For any edge set $F \subseteq E$, write $\rho(F) := \dim Z(G) - \dim Z(G - F)$.*
1. *(Pruning): If $\rho(F) < \frac{\bar{h} n}{8}$, then $G - F$ has a unique connected component $B$ with $|B| > n / 2$.*
2. *(Cut-Cost): If $G - F$ has a connected component $B$ with $|B| > n / 2$, then $\rho(F) \ge \frac{h}{2} |V \setminus B| \ge \frac{\bar{h}}{2} |V \setminus B|$.*

*Proof.*
(1) Let $X_1, \dots, X_p$ be the connected components of $G - F$ with sizes $s_i = |X_i|$, and suppose for contradiction that $s_i \le n / 2$ for every $i \in [p]$. Since every edge leaving $X_i$ lies in $F$, $|F| \ge \frac{1}{2} \sum_{i=1}^p |\delta(X_i)|$, so
$$\rho(F) \;=\; (|E| - n + 1) - (|E| - |F| - n + p) \;=\; |F| - p + 1 \;\ge\; \sum_{i=1}^p \left(\frac{1}{2}|\delta(X_i)| - 1\right) + 1.$$
Since $G$ is bridgeless, $|\delta(X_i)| \ge 2$, so every summand is nonnegative. Call $X_i$ *large* if $s_i \ge 4/h$ and *small* if $s_i < 4/h$. For large $X_i$, expansion gives $|\delta(X_i)| \ge h s_i \ge 4$, so $\frac{1}{2}|\delta(X_i)| - 1 \ge \frac{h}{4} s_i$. For small $X_i$, $s_i < 4/h < g$ implies $G[X_i]$ is acyclic and connected, hence a tree with $s_i - 1$ edges; since $G$ is simple and $d$-regular ($d \ge 3$), $|\delta(X_i)| = d s_i - 2(s_i - 1) = (d - 2) s_i + 2 \ge s_i + 2$, so $\frac{1}{2}|\delta(X_i)| - 1 \ge \frac{1}{2} s_i$. Since $\sum_{\text{large}} s_i + \sum_{\text{small}} s_i = n$, at least one of the two sums is $\ge n/2$, yielding
$$\rho(F) \;\ge\; \min\left\{\frac{h}{4},\, \frac{1}{2}\right\} \cdot \frac{n}{2} \;=\; \frac{\bar{h} n}{8},$$
contradicting $\rho(F) < \frac{\bar{h} n}{8}$. Uniqueness of $B$ is immediate.

(2) Set $X := V \setminus B$ ($|X| < n/2$) and $F_0 := E(X, B) \subseteq F$. Deleting additional edges cannot increase $\dim Z$, so $\rho(F) \ge \rho(F_0)$. Let $Y_1, \dots, Y_q$ be the connected components of $G[X]$; since $B$ is connected in $G - F \subseteq G - F_0$, the components of $G - F_0$ are $B, Y_1, \dots, Y_q$, giving $q + 1$ components and $|F_0| = \sum_{i=1}^q |E(Y_i, B)|$. Thus
$$\rho(F) \;\ge\; \rho(F_0) \;=\; |F_0| - q \;=\; \sum_{i=1}^q \bigl(|E(Y_i, B)| - 1\bigr).$$
Because $G$ is bridgeless and $|Y_i| \le |X| < n/2$, we have $|E(Y_i, B)| = |\delta(Y_i)| \ge \max\{2, h |Y_i|\}$, whence $|E(Y_i, B)| - 1 \ge \frac{1}{2}|E(Y_i, B)| \ge \frac{h}{2}|Y_i|$. Summing over $i \in [q]$ gives $\rho(F) \ge \frac{h}{2}|X| \ge \frac{\bar{h}}{2}|X|$. $\square$

---

## 2. Theorem 1: Exponential Lower Bound Down to $\epsilon = 2^{-\Omega(n)}$

### 2.1 Polynomial Stratum Profiles of Low-Cut Subcubes

For any subcube $R = C_{q, F} = \{x \in \{0, 1\}^E : x_e = b_e\;\forall e \in F\}$ with fixed-edge set $F \subseteq E$ and pattern $b \in \{0, 1\}^F$, define its residual graph $G'(R) := G - F$ and residual charges $c'(v) := c(v) \oplus \bigoplus_{e \in F : e \ni v} b_e$. Write $Q_k(R) := Q_k \cap R$.

**Lemma 2.1 (Universal Upper Bound and Polynomial Profile on Low-Cut Subcubes).**
*Let $G = (V, E)$ be connected on $n$ vertices with odd total charge $c$, and let $R$ be any subcube with fixed-edge set $F \subseteq E$ and cycle-rank drop $\rho(F) = \dim Z(G) - \dim Z(G - F)$.*
1. *(Universal Bound): For every odd $k \in \{1, 3, \dots, n\}$,*
   $$0 \;\le\; \frac{|Q_k(R)|}{|Q_k|} \;\le\; 2^{-\rho(F)}.$$
2. *(Low-Cut Polynomial Profile): Suppose $G - F$ has a connected component $B$ of size $n - x$ ($0 \le x < n/2$), and let $X := V \setminus B$. Then there exists a real polynomial $P_R(t)$ of degree at most $x$ such that:*
   - *for every odd $k \in \{1, 3, \dots, n\}$, $\frac{|Q_k(R)|}{|Q_k|} = 2^{-\rho(F)} P_R(k)$; and*
   - *$P_R(0) \in \{0, 1\}$ (in particular $P_R(0) \ge 0$).*

*Proof.* Since fixing an edge $e = \{u, v\}$ adds $b_e$ to both $c(u)$ and $c(v)$, the total residual charge satisfies $\sum_{v \in V} c'(v) \equiv \sum_{v \in V} c(v) \equiv 1 \pmod 2$. Let $C_1, \dots, C_p$ be the connected components of $G - F$. An assignment $x \in R$ has defect set $S \subseteq V$ in $G$ if and only if its free restriction $x|_{E(C_i)}$ has defect set $S \cap C_i$ in $(C_i, c'|_{C_i})$ for every $i \in [p]$. By Lemma 1.1 applied independently to each component $C_i$, a set $S \subseteq V$ occurs as a defect set of $R$ if and only if
$$|S \cap C_i| \;\equiv\; \sum_{v \in C_i} c'(v) \pmod 2 \qquad \forall i \in [p], \tag{1}$$
and every such realizable defect set $S$ has exactly $\prod_{i=1}^p 2^{\dim Z(C_i)} = 2^{\dim Z(G - F)}$ preimages in $R$.

For (1), the number of realizable $k$-defect sets $S \subseteq V$ is at most $\binom{n}{k}$, so Lemma 1.1(2) gives
$$0 \;\le\; \frac{|Q_k(R)|}{|Q_k|} \;\le\; \frac{\binom{n}{k} 2^{\dim Z(G - F)}}{\binom{n}{k} 2^{\dim Z(G)}} \;=\; 2^{-\rho(F)}.$$

For (2), let $U_1, \dots, U_t$ be the components of $G - F$ contained in $X = V \setminus B$ (if $x = 0$, $t = 0$), with component parities $p_i := \sum_{v \in U_i} c'(v) \bmod 2$, and let $p_B := \sum_{v \in B} c'(v) \bmod 2$, so $p_B + \sum_{i=1}^t p_i \equiv 1 \pmod 2$. For any odd integer $k \in \{1, 3, \dots, n\}$ and any $k$-subset $S \subseteq V$, whenever $|S \cap U_i| \equiv p_i \pmod 2$ for all $i \in [t]$, we automatically have
$$|S \cap B| \;=\; k - \sum_{i=1}^t |S \cap U_i| \;\equiv\; 1 - \sum_{i=1}^t p_i \;\equiv\; p_B \pmod 2.$$
For $0 \le j \le x$, let $c_X(j) \ge 0$ be the number of $j$-subsets $S_X \subseteq X$ satisfying $|S_X \cap U_i| \equiv p_i \pmod 2$ for all $i \in [t]$. Then the number of realizable $k$-defect sets in $R$ is exactly $\sum_{j=0}^x c_X(j) \binom{n - x}{k - j}$ (with the standard convention $\binom{a}{b} = 0$ for $b < 0$ or $b > a$). Dividing by $|Q_k| = \binom{n}{k} 2^{\dim Z(G)}$ gives $\frac{|Q_k(R)|}{|Q_k|} = 2^{-\rho(F)} \sum_{j=0}^x c_X(j) \frac{\binom{n - x}{k - j}}{\binom{n}{k}}$.

Define the polynomial of degree at most $x$:
$$P_R(t) \;:=\; \sum_{j=0}^x c_X(j)\, \frac{\prod_{a=0}^{j - 1}(t - a) \cdot \prod_{b=0}^{x - j - 1}(n - t - b)}{\prod_{c=0}^{x - 1}(n - c)}$$
(empty products equal $1$; the denominator is positive since $x < n/2 < n$). We verify $P_R(k) = \sum_{j=0}^x c_X(j)\frac{\binom{n - x}{k - j}}{\binom{n}{k}}$ at every integer $k \in \{0, 1, \dots, n\}$ term by term:
- If $0 \le k < j$, then $a = k \in \{0, \dots, j - 1\}$ makes the first product $0$, matching $\binom{n - x}{k - j} = 0$.
- If $k - j > n - x$ (i.e. $n - k < x - j$), then $b = n - k \in \{0, \dots, x - j - 1\}$ makes the second product $0$, matching $\binom{n - x}{k - j} = 0$.
- If $j \le k \le n - x + j$, then
  $$\frac{\binom{n - x}{k - j}}{\binom{n}{k}} \;=\; \frac{k!}{(k - j)!} \cdot \frac{(n - k)!}{(n - k - (x - j))!} \cdot \frac{(n - x)!}{n!} \;=\; \frac{\prod_{a=0}^{j-1}(k - a)\,\prod_{b=0}^{x-j-1}(n - k - b)}{\prod_{c=0}^{x-1}(n - c)}.$$
Finally, evaluating $P_R(0)$: every term with $j \ge 1$ contains the factor $t = 0$ (from $a = 0$) and vanishes, while the $j = 0$ term equals $c_X(0) \cdot \frac{\prod_{b=0}^{x-1}(n - b)}{\prod_{c=0}^{x-1}(n - c)} = c_X(0)$. Because the unique $0$-subset of $X$ is $\emptyset$, $c_X(0) = 1$ if $p_1 = \dots = p_t = 0$ (including when $x = 0$) and $c_X(0) = 0$ otherwise; hence $P_R(0) \in \{0, 1\}$. $\square$

---

### 2.2 The Quadratic-Lagrange Extrapolation Witness

**Lemma 2.2 (Explicit Quadratic-Lagrange Extrapolation Weights and $\ell_1$-Bound).**
*Let $n \ge 12$, put $m := \lfloor n / 2 \rfloor$, and let $D$ be an integer satisfying $1 \le D \le n / 8$. Set*
$$B \;:=\; \left\lceil \frac{D^2}{m - 1 - D} \right\rceil \;\ge\; 1, \qquad r_j \;:=\; j + \left\lfloor \frac{j^2}{B} \right\rfloor, \qquad k_j \;:=\; 2 r_j + 1 \qquad (0 \le j \le D).$$
*Define the Lagrange extrapolation weights*
$$w_{k_j} \;:=\; -L_j(0) \;=\; -\prod_{\substack{0 \le i \le D \\ i \ne j}} \frac{-k_i}{k_j - k_i} \qquad (0 \le j \le D).$$
*Then:*
1. *The nodes $k_0 < k_1 < \dots < k_D$ are $D + 1$ strictly increasing odd integers in $\{1, 3, \dots, 2m - 1\} \subseteq \{1, 3, \dots, n\}$, and $B < \frac{4 D^2}{n} + 1$.*
2. *For every polynomial $p(t)$ of degree at most $D$, $\sum_{j=0}^D w_{k_j} p(k_j) = -p(0)$.*
3. *The $\ell_1$-norm $L_1(w) := \sum_{j=0}^D |w_{k_j}|$ satisfies*
   $$L_1(w) \;\le\; 8 D^3 \left(1 + \frac{D}{B}\right)^{B + 1} \;\le\; 16 D^4 \exp\!\bigl(\sqrt{B D}\bigr).$$

*Proof.*
(1) Since $n \ge 12$ and $D \le n / 8$, we have $m = \lfloor n / 2 \rfloor \ge \frac{n - 1}{2}$, hence
$$m - 1 - D \;\ge\; \frac{n - 1}{2} - 1 - \frac{n}{8} \;=\; \frac{3n - 12}{8} \;\ge\; \frac{n}{4} \;>\; 0.$$
Thus $B = \lceil D^2 / (m - 1 - D) \rceil$ is a well-defined positive integer satisfying $B < \frac{D^2}{n/4} + 1 = \frac{4 D^2}{n} + 1$. Clearly $r_0 = 0 < r_1 < \dots < r_D$ (as $j \mapsto j$ strictly increases and $j \mapsto \lfloor j^2 / B \rfloor$ is nondecreasing), and $r_D = D + \lfloor D^2 / B \rfloor \le D + (m - 1 - D) = m - 1$, so every $k_j = 2 r_j + 1$ is odd and satisfies $1 = k_0 < k_1 < \dots < k_D \le 2m - 1 \le n$.

(2) The Lagrange basis polynomials $L_j(t) := \prod_{i \ne j} \frac{t - k_i}{k_j - k_i}$ satisfy $\sum_{j=0}^D L_j(t) p(k_j) = p(t)$ identically for every polynomial $p$ of degree at most $D$. Evaluating at $t = 0$ and negating gives $\sum_{j=0}^D w_{k_j} p(k_j) = -p(0)$.

(3) Set $\tilde{r}_j := j + \frac{j^2}{B} = \frac{j(j + B)}{B}$ for $0 \le j \le D$. Note $r_j \ge j$ and $r_j \le \tilde{r}_j$ for all $j$.

- *Term $j = 0$:* Since $k_0 = 1$ and $k_i - k_0 = 2 r_i$,
  $$|L_0(0)| \;=\; \prod_{i=1}^D \frac{2 r_i + 1}{2 r_i} \;=\; \prod_{i=1}^D \left(1 + \frac{1}{2 r_i}\right) \;\le\; \prod_{i=1}^D \left(1 + \frac{1}{i}\right) \;=\; D + 1.$$

- *Terms $1 \le j \le D$:* Separating the factor $i = 0$ (which contributes $\frac{k_0}{|k_0 - k_j|} = \frac{1}{2 r_j} \le \frac{1}{2}$) and factoring the remaining $i \in \{1, \dots, D\} \setminus \{j\}$ via $\frac{k_i}{|k_i - k_j|} = \frac{2 r_i + 1}{2 |r_i - r_j|}$, we obtain
  $$|L_j(0)| \;=\; \frac{1}{2 r_j} \left[\prod_{\substack{1 \le i \le D \\ i \ne j}} \left(1 + \frac{1}{2 r_i}\right)\right] \left[\prod_{\substack{1 \le i \le D \\ i \ne j}} \frac{r_i}{\tilde{r}_i}\right] \left[\prod_{\substack{1 \le i \le D \\ i \ne j}} \frac{|\tilde{r}_i - \tilde{r}_j|}{|r_i - r_j|}\right] \left[\prod_{\substack{1 \le i \le D \\ i \ne j}} \frac{\tilde{r}_i}{|\tilde{r}_i - \tilde{r}_j|}\right].$$
  We bound the four bracketed products separately:
  1. $\prod_{i \ne j} (1 + \frac{1}{2 r_i}) \le \prod_{i=1}^D (1 + \frac{1}{i}) = D + 1$.
  2. $\prod_{i \ne j} \frac{r_i}{\tilde{r}_i} \le 1$ since $r_i \le \tilde{r}_i$.
  3. *Rounding ratio:* For any integers $a > b \ge 1$, put $t := a - b \ge 1$ and $A := \tilde{r}_a - \tilde{r}_b = t + \frac{a^2 - b^2}{B} > t$. Using the exact fractional-part identity $\lfloor x \rfloor - \lfloor y \rfloor = (x - y) - \{x\} + \{y\} > x - y - 1$ (since $\{x\} < 1$ and $\{y\} \ge 0$), we have $r_a - r_b > A - 1$.
     - If $t = 1$: when $A \le 2$, $r_a - r_b \ge 1$ gives $\frac{A}{r_a - r_b} \le 2$; when $A > 2$, $r_a - r_b > A - 1 > \frac{A}{2}$ gives $\frac{A}{r_a - r_b} < 2$.
     - If $t \ge 2$: since $A > t \ge 2$ and $u \mapsto \frac{u}{u - 1}$ is decreasing on $(1, \infty)$, $\frac{A}{r_a - r_b} < \frac{A}{A - 1} < \frac{t}{t - 1}$.

     Multiplying over $i > j$ (setting $t = i - j \in \{1, \dots, D - j\}$) telescopes to at most $2 \cdot \max\{1, D - j\} \le 2 D$; multiplying over $i < j$ (setting $t = j - i \in \{1, \dots, j - 1\}$) telescopes to at most $2 \cdot \max\{1, j - 1\} \le 2 D$. Hence the third bracket is at most $4 D^2$.
  4. *Smooth factorial product:* Since $\tilde{r}_i = \frac{i(i + B)}{B}$ and $|\tilde{r}_i - \tilde{r}_j| = \frac{|i - j|(i + j + B)}{B}$,
     $$\prod_{\substack{1 \le i \le D \\ i \ne j}} \frac{\tilde{r}_i}{|\tilde{r}_i - \tilde{r}_j|} \;=\; \frac{D! / j}{(j - 1)!\,(D - j)!} \cdot \frac{(D + B)! / (B!\,(j + B))}{(D + j + B)! / ((j + B)!\,(2 j + B))}$$
     $$=\; \frac{2 j + B}{j + B} \cdot \frac{(j + B)!}{j!\, B!} \cdot \frac{D!\,(D + B)!}{(D - j)!\,(D + j + B)!} \;=\; \frac{2 j + B}{j + B} \binom{j + B}{B} \prod_{s=1}^{j} \frac{D - s + 1}{D + B + s}.$$
     Because $\frac{2 j + B}{j + B} < 2$ and $\frac{D - s + 1}{D + B + s} \le \frac{D}{D + B}$ for every $1 \le s \le j$, the fourth bracket is strictly less than $2 \binom{j + B}{B} \left(\frac{D}{D + B}\right)^j$.

Combining all factors (including $\frac{1}{2 r_j} \le \frac{1}{2}$) yields, for every $1 \le j \le D$,
$$|L_j(0)| \;\le\; 4 D^2 (D + 1) \binom{j + B}{B} \left(\frac{D}{D + B}\right)^j.$$
This same upper bound holds at $j = 0$ since $|L_0(0)| \le D + 1 \le 4 D^2 (D + 1)$. Summing over $j = 0, 1, \dots, D$ and applying the negative binomial power series $\sum_{j=0}^\infty \binom{j + B}{B} x^j = (1 - x)^{-(B + 1)}$ at $x = \frac{D}{D + B} \in (0, 1)$ (all terms positive),
$$L_1(w) \;=\; \sum_{j=0}^D |L_j(0)| \;\le\; 4 D^2 (D + 1) \left(1 - \frac{D}{D + B}\right)^{-(B + 1)} \;=\; 4 D^2 (D + 1) \left(1 + \frac{D}{B}\right)^{B + 1} \;\le\; 8 D^3 \left(1 + \frac{D}{B}\right)^{B + 1},$$
using $D + 1 \le 2 D$. Finally, for all $y \ge 0$, the function $\phi(y) := \sqrt{y} - \ln(1 + y)$ satisfies $\phi(0) = 0$ and $\phi'(y) = \frac{(\sqrt{y} - 1)^2}{2\sqrt{y}(1 + y)} \ge 0$, so $\ln(1 + y) \le \sqrt{y}$. Taking $y = D / B$ gives $(1 + D/B)^B \le \exp(\sqrt{B D})$, and $1 + D/B \le D + 1 \le 2 D$ (since $B \ge 1$), whence $L_1(w) \le 16 D^4 \exp(\sqrt{B D})$. $\square$

---

### 2.3 Proof of Theorem 1 and Corollary 1

**Theorem 1 (Arbitrary-Bias Tseitin Lower Bound Down to $\epsilon = 2^{-\Omega(n)}$).**
*Let $G = (V, E)$ be a simple, connected, bridgeless, $d$-regular graph ($d \ge 3$) on $n = |V|$ vertices with edge expansion $h > 0$, girth $g > 4/h$, and odd total Tseitin charge $c : V \to \mathbb{F}_2$. Put $\bar{h} := \min\{h, 2\} \in (0, 2]$ and $D := \lfloor \bar{h}^2 n / 256 \rfloor$. Whenever $n \ge 17{,}408 / \bar{h}^4$, for **every** $\epsilon \in (0, 1]$,*
$$\mathrm{rk}^\otimes_+\bigl(\chi(\mathsf{TS}_G) - \epsilon \cdot \chi(1)\bigr) \;\ge\; \frac{\epsilon}{16 n D^4} \exp\!\left(\frac{\bar{h}}{12}\, D\right) \;\ge\; \frac{\epsilon}{16 n^5} \exp\!\left(\frac{\bar{h}}{12}\left\lfloor\frac{\bar{h}^2 n}{256}\right\rfloor\right). \tag{2}$$
*Consequently, every $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^{\epsilon}$ proof of $\mathsf{TS}_G$ has size at least the right-hand side of (2).*

*Proof.* First verify the parameter bounds. Since $\bar{h} \in (0, 2]$, we have $n \ge \frac{17{,}408}{\bar{h}^4} \ge \frac{17{,}408}{16} = 1{,}088 \ge 12$, and
$$\frac{\bar{h}^2 n}{256} \;\ge\; \frac{68}{\bar{h}^2} \;=\; \frac{64}{\bar{h}^2} + \frac{4}{\bar{h}^2} \;\ge\; \frac{64}{\bar{h}^2} + 1,$$
whence $D = \lfloor \bar{h}^2 n / 256 \rfloor \ge \frac{64}{\bar{h}^2} \ge 16 \ge 1$. Moreover, since $\bar{h}^2 \le 4$, $D \le \frac{4 n}{256} = \frac{n}{64} < \frac{n}{8}$. Thus Lemma 2.2 applies and yields nodes $k_0 < \dots < k_D$ in $\{1, 3, \dots, n\}$ and weights $w_{k_0}, \dots, w_{k_D}$ with $B < \frac{4 D^2}{n} + 1$.

Define the linear witness functional $\langle W, \cdot \rangle : \mathbb{R}^{\{0, 1\}^E} \to \mathbb{R}$ by
$$\langle W, f \rangle \;:=\; \sum_{j=0}^{D} \frac{w_{k_j}}{|Q_{k_j}|} \sum_{x \in Q_{k_j}} f(x).$$
Since $T^\epsilon(x) = k - \epsilon$ identically on $Q_k$, Lemma 2.2(2) applied to the linear polynomial $p(t) = t - \epsilon$ (degree $1 \le D$) yields
$$\langle W, T^\epsilon \rangle \;=\; \sum_{j=0}^{D} w_{k_j} (k_j - \epsilon) \;=\; -(0 - \epsilon) \;=\; \epsilon. \tag{3}$$

Now set $K := \frac{\bar{h}}{2} D$, noting that $K \le \frac{\bar{h}}{2} \cdot \frac{n}{64} < \frac{\bar{h} n}{8}$. Consider **any** subcube $R \subseteq \{0, 1\}^E$ with fixed-edge set $F \subseteq E$ and cycle-rank drop $\rho(F) = \dim Z(G) - \dim Z(G - F)$:
- **Case 1 ($\rho(F) < K$):** Since $\rho(F) < K < \frac{\bar{h} n}{8}$, Lemma 1.3(1) produces a unique giant component $B_R$ of $G - F$ with $|B_R| > n/2$. Put $x := |V \setminus B_R| < n/2$. By Lemma 1.3(2), $\frac{\bar{h}}{2} x \le \rho(F) < K = \frac{\bar{h}}{2} D$, so $x < D$. By Lemma 2.1(2), there is a polynomial $P_R(t)$ of degree at most $x \le D$ with $P_R(0) \ge 0$ and $\frac{|Q_k(R)|}{|Q_k|} = 2^{-\rho(F)} P_R(k)$ for every odd $k \in \{1, 3, \dots, n\}$. Applying Lemma 2.2(2) gives
  $$\langle W, \mathbf{1}_R \rangle \;=\; \sum_{j=0}^{D} w_{k_j} \frac{|Q_{k_j}(R)|}{|Q_{k_j}|} \;=\; 2^{-\rho(F)} \sum_{j=0}^{D} w_{k_j} P_R(k_j) \;=\; -2^{-\rho(F)} P_R(0) \;\le\; 0.$$
- **Case 2 ($\rho(F) \ge K$):** By Lemma 2.1(1), $0 \le \frac{|Q_{k_j}(R)|}{|Q_{k_j}|} \le 2^{-\rho(F)} \le 2^{-K}$ for every $j \in \{0, \dots, D\}$. Therefore
  $$\langle W, \mathbf{1}_R \rangle \;=\; \sum_{j=0}^{D} w_{k_j} \frac{|Q_{k_j}(R)|}{|Q_{k_j}|} \;\le\; 2^{-K} \sum_{j=0}^{D} |w_{k_j}| \;=\; 2^{-K} L_1(w).$$

In both cases, $\langle W, \mathbf{1}_R \rangle \le 2^{-K} L_1(w)$ for every subcube $R \subseteq \{0, 1\}^E$.

Now let $T^\epsilon = \sum_{\ell=1}^{r} R_\ell$ be any decomposition of $T^\epsilon$ into $r$ rank-one nonnegative tensors. Applying Lemma 1.2 to each $R_\ell \le T^\epsilon$ gives $R_\ell = \sum_{F \subseteq E} w_{\ell, F} \mathbf{1}_{C_{\ell, F}}$ with $w_{\ell, F} \ge 0$ and $\sum_{F \subseteq E} w_{\ell, F} \le n - \epsilon < n$. Pairing with $W$ and using (3):
$$\epsilon \;=\; \langle W, T^\epsilon \rangle \;=\; \sum_{\ell=1}^{r} \sum_{F \subseteq E} w_{\ell, F}\, \langle W, \mathbf{1}_{C_{\ell, F}} \rangle \;\le\; \left(\sum_{\ell=1}^{r} \sum_{F \subseteq E} w_{\ell, F}\right) 2^{-K} L_1(w) \;\le\; r n \cdot 2^{-K} L_1(w).$$
Rearranging and inserting Lemma 2.2(3) gives
$$r \;\ge\; \frac{\epsilon}{n \cdot L_1(w)}\, 2^K \;\ge\; \frac{\epsilon}{16 n D^4} \exp\!\left(\frac{\bar{h} \ln 2}{2}\, D - \sqrt{B D}\right).$$

To simplify the exponent, note first that $e = \sum_{k=0}^\infty \frac{1}{k!} < 1 + 1 + \frac{1}{2} + \frac{1}{6}\sum_{j=0}^\infty 4^{-j} = \frac{49}{18} < \frac{11}{4}$, so $e^2 < \frac{121}{16} < 8 = 2^3$, yielding $\ln 2 > \frac{2}{3}$ and $\frac{\ln 2}{2} > \frac{1}{3}$. Second, since $B < \frac{4 D^2}{n} + 1$, $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$, $D \le \frac{\bar{h}^2 n}{256}$ (so $2\sqrt{D/n} \le \frac{\bar{h}}{8}$), and $D \ge \frac{64}{\bar{h}^2}$ (so $\sqrt{D} \le \frac{\bar{h}}{8} D$), we obtain
$$\sqrt{B D} \;<\; \sqrt{\frac{4 D^3}{n} + D} \;\le\; 2\sqrt{\frac{D}{n}}\, D + \sqrt{D} \;\le\; \frac{\bar{h}}{8} D + \frac{\bar{h}}{8} D \;=\; \frac{\bar{h}}{4} D.$$
Therefore $\frac{\bar{h}\ln 2}{2} D - \sqrt{B D} > \left(\frac{1}{3} - \frac{1}{4}\right)\bar{h} D = \frac{\bar{h}}{12} D$, proving the first inequality in (2). The second follows from $D < n$, and the $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^{\epsilon}$ proof-size bound follows from Corollary 2.9 (`lem:autosml`). $\square$

**Corollary 1 (Exponential Lower Bound Throughout $\epsilon \ge 2^{-c_1 n}$ on Explicit Expanders).**
*Let $G$ range over any explicit family of simple, connected, bridgeless, $d$-regular expanders ($d \ge 3$, $h = \Omega(1)$, girth $> 4/h$; e.g., the $(p+1)$-regular Lubotzky–Phillips–Sarnak Ramanujan graphs $X^{p, q}$ for fixed prime $p \ge 5$ as in Corollary 3.26) with arbitrary odd total Tseitin charge. Put $c_0 := \frac{\bar{h}^3}{3072 \ln 2} = \Omega(1)$. Then for all sufficiently large $n$ and every $\epsilon \in (0, 1]$, every $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^{\epsilon}$ proof of $\mathsf{TS}_G$ has size at least $\epsilon \cdot 2^{(c_0 - o(1)) n}$; in particular, the size is $2^{\Omega(n)}$ for every $\epsilon \ge 2^{-c_1 n}$ whenever $0 < c_1 < c_0$.*

---

## 3. Theorem 2: Chebyshev Weak Parity and $O(n^3)$ Tseitin Upper Bound at $\epsilon = 2^{-\Theta(n)}$

### 3.1 Discrete Chebyshev Orthogonality and Binary Telescoping

**Lemma 3.1 (Discrete Chebyshev Orthogonality on Extrema).**
*Let $\ell \ge 1$ be an integer. Define the $\ell + 1$ Chebyshev extrema and alternating trapezoidal weights*
$$t_j \;:=\; \cos\!\left(\frac{j \pi}{\ell}\right) \in [-1, 1], \qquad a_j \;:=\; \begin{cases} \dfrac{1}{2\ell} & \text{if } j \in \{0, \ell\}, \\[6pt] \dfrac{1}{\ell} & \text{if } 1 \le j \le \ell - 1, \end{cases} \qquad \sigma_j \;:=\; (-1)^j, \qquad w_j \;:=\; \sigma_j a_j.$$
*Then $\sum_{j=0}^\ell a_j = 1$, and for every integer $p \in \{0, 1, \dots, \ell\}$,*
$$\sum_{j=0}^{\ell} w_j\, t_j^p \;=\; \begin{cases} 0 & \text{if } 0 \le p \le \ell - 1, \\ 2^{-(\ell - 1)} & \text{if } p = \ell. \end{cases} \tag{4}$$

*Proof.* Clearly $\sum_{j=0}^\ell a_j = \frac{1}{2\ell} + \frac{\ell - 1}{\ell} + \frac{1}{2\ell} = 1$. Put $\omega := e^{i \pi / \ell}$, so $\omega^\ell = -1$, $\omega^{2\ell} = 1$, $\sigma_j = \omega^{j \ell}$, and $t_j = \frac{\omega^j + \omega^{-j}}{2}$. For any integer $m \in \mathbb{Z}$, pairing $j$ with $2\ell - j$ for $1 \le j \le \ell - 1$ (where $\omega^{(2\ell - j)(m + \ell)} = \omega^{-j(m + \ell)} = \overline{\omega^{j(m + \ell)}}$) and noting that $j = 0$ gives $1 = 2 \cdot \frac{1}{2}$ while $j = \ell$ gives $\omega^{\ell(m + \ell)} = (-1)^{m + \ell} = 2 \cdot \frac{1}{2} \sigma_\ell \cos(m \pi)$, we obtain
$$\sum_{j=0}^{\ell} w_j \cos\!\left(\frac{j m \pi}{\ell}\right) \;=\; \frac{1}{2\ell} \sum_{j=0}^{2\ell - 1} \omega^{j(m + \ell)} \;=\; \begin{cases} 1 & \text{if } 2\ell \mid (m + \ell), \\ 0 & \text{otherwise.} \end{cases}$$
Now expand $t_j^p = 2^{-p} \sum_{r=0}^p \binom{p}{r} \omega^{j(2r - p)}$. Taking real parts (since $t_j^p$ is real) and summing against $w_j$ yields
$$\sum_{j=0}^{\ell} w_j t_j^p \;=\; \frac{1}{2^p} \sum_{r=0}^{p} \binom{p}{r} \sum_{j=0}^{\ell} w_j \cos\!\left(\frac{j(2r - p)\pi}{\ell}\right) \;=\; \frac{1}{2^p} \sum_{\substack{0 \le r \le p \\ 2\ell \mid (2r - p + \ell)}} \binom{p}{r}.$$
Since $0 \le r \le p \le \ell$, the integer $2r - p + \ell$ lies in $[\ell - p,\; \ell + p]$:
- If $0 \le p \le \ell - 1$, then $1 \le \ell - p \le 2r - p + \ell \le \ell + p \le 2\ell - 1$, so $2\ell$ never divides $2r - p + \ell$, and the sum is $0$.
- If $p = \ell$, then $2r - p + \ell = 2r \in \{0, 2, \dots, 2\ell\}$, which is divisible by $2\ell$ if and only if $r \in \{0, \ell\}$, giving $2^{-\ell}(\binom{\ell}{0} + \binom{\ell}{\ell}) = 2^{-(\ell - 1)}$. $\square$

**Lemma 3.2 (Binary Telescoping for Bounded-Bias Products).**
*For every integer $\ell \ge 1$, every $t \in [-1, 1]$, and every $z = (z_1, \dots, z_\ell) \in \{-1, +1\}^\ell$, put $\Pi_k(t, z) := \prod_{r=k}^\ell (1 + t z_r)$ for $1 \le k \le \ell + 1$ (with $\Pi_{\ell + 1} := 1$) and $P(t, z) := \Pi_1(t, z)$. Then*
$$P(t, z) \;+\; \sum_{k=1}^{\ell} 2^{k - 1}(1 - t z_k)\,\Pi_{k + 1}(t, z) \;=\; 2^\ell, \tag{5}$$
*and every one-coordinate factor $1 \pm t z_r$ is nonnegative on $\{-1, +1\}$.*

*Proof.* For each $k \in \{1, \dots, \ell\}$, $(1 + t z_k) + (1 - t z_k) = 2$, so
$$2^{k - 1}(1 - t z_k)\,\Pi_{k + 1}(t, z) \;=\; 2^k\,\Pi_{k + 1}(t, z) \;-\; 2^{k - 1}\,(1 + t z_k)\,\Pi_{k + 1}(t, z) \;=\; 2^k\,\Pi_{k + 1}(t, z) \;-\; 2^{k - 1}\,\Pi_k(t, z).$$
Summing from $k = 1$ to $\ell$ telescopes to $2^\ell \Pi_{\ell + 1}(t, z) - 2^0 \Pi_1(t, z) = 2^\ell - P(t, z)$. Nonnegativity of $1 \pm t z_r$ holds since $|t| \le 1$ and $z_r \in \{-1, +1\}$. $\square$

### 3.2 Proofs of Theorem 2A, Theorem 2B, and Corollary 2

**Theorem 2A (Exponentially Improved Weak-Parity Lemma; upgrading Lemma 3.28).**
*For every integer $s \ge 2$ and every $\theta \in \mathbb{R}$ with $|\theta| \le 4^{-(s - 2)} = 16 \cdot 4^{-s}$, the function $1 + \theta \prod_{i=1}^s z_i$ on $\{-1, +1\}^s$ is a sum of at most $s^2$ nonnegative rank-one products; that is,*
$$\mathrm{rk}^\otimes_+\!\left(1 + \theta \prod_{i=1}^{s} z_i\right) \;\le\; s^2.$$

*Proof.* Set $\ell := s - 1 \ge 1$ and $u := \theta \cdot 4^{\ell - 1} = \theta \cdot 4^{s - 2} \in [-1, 1]$. Let $t_j, a_j, \sigma_j, w_j$ ($0 \le j \le \ell$) be as in Lemma 3.1, and put $P_j(z_1, \dots, z_\ell) := \prod_{r=1}^\ell (1 + t_j z_r)$ and $R_{j, k}(z_1, \dots, z_\ell) := 2^{k - 1}(1 - t_j z_k)\prod_{r=k+1}^\ell (1 + t_j z_r)$ for $1 \le k \le \ell$.

Expanding $P_j = \sum_{S \subseteq [\ell]} t_j^{|S|} \prod_{i \in S} z_i$ and applying Lemma 3.1 (identity (4)) to every $S \subseteq [\ell]$ yields
$$\sum_{j=0}^{\ell} w_j P_j(z_1, \dots, z_\ell) \;=\; \sum_{S \subseteq [\ell]} \left(\sum_{j=0}^{\ell} w_j t_j^{|S|}\right) \prod_{i \in S} z_i \;=\; 2^{-(\ell - 1)} \prod_{i=1}^{\ell} z_i. \tag{6}$$
Now consider the explicit sum of $(\ell + 1)(1 + \ell) = s^2$ rank-one products:
$$\Phi(z_1, \dots, z_s) \;:=\; \frac{1}{2^{\ell - 1}} \sum_{j=0}^{\ell} a_j \left[\frac{1 + u \sigma_j z_s}{2}\, P_j \;+\; \frac{1 - u \sigma_j z_s}{2} \sum_{k=1}^{\ell} R_{j, k}\right]. \tag{7}$$
Every single factor in (7) is nonnegative on $\{-1, +1\}^s$, because $a_j > 0$, $|u \sigma_j z_s| = |u| \le 1$, and $|t_j| \le 1$. To evaluate $\Phi$, apply Lemma 3.2 ($\sum_{k=1}^\ell R_{j, k} = 2^\ell - P_j$) inside the brackets:
$$\frac{1 + u \sigma_j z_s}{2}\, P_j + \frac{1 - u \sigma_j z_s}{2}(2^\ell - P_j) \;=\; u \sigma_j z_s P_j + 2^{\ell - 1}(1 - u \sigma_j z_s).$$
Multiplying by $\frac{a_j}{2^{\ell - 1}}$ and summing over $j = 0, \dots, \ell$ (using $a_j \sigma_j = w_j$, $\sum_{j=0}^\ell a_j = 1$, $\sum_{j=0}^\ell w_j = 0$ from (4) at $p = 0$, and (6)) yields
$$\Phi(z) \;=\; \frac{u z_s}{2^{\ell - 1}} \sum_{j=0}^{\ell} w_j P_j \;+\; \sum_{j=0}^{\ell} a_j \;-\; u z_s \sum_{j=0}^{\ell} w_j \;=\; \frac{u}{2^{\ell - 1}} \cdot 2^{-(\ell - 1)} \prod_{i=1}^{s} z_i + 1 - 0 \;=\; 1 + \theta \prod_{i=1}^{s} z_i. \quad \square$$

*(Remark: For $s = 2$, $\ell = 1$, merging the two pairs of identical terms in (7) yields the exact $2$-term identity $\frac{1 + \theta z_2}{2}(1 + z_1) + \frac{1 - \theta z_2}{2}(1 - z_1) = 1 + \theta z_1 z_2$ for all $|\theta| \le 1$.)*

Recall that the **cutwidth** $\mathrm{cw}(G)$ of a graph $G = (V, E)$ is $\min_{\pi} \max_{1 \le i \le |V|} |\delta(\{v_{\pi(1)}, \dots, v_{\pi(i-1)}\})|$ over all vertex orderings $\pi$ of $V$ (with $\delta(\emptyset) = \emptyset$; always $\mathrm{cw}(G) \le |E|$).

**Theorem 2B (Tseitin Upper Bound at $\epsilon = 2^{-\Theta(n)}$; upgrading Theorem 3.29).**
*Let $G = (V, E)$ be a graph with maximum degree $d \ge 1$, odd total Tseitin charge $c : V \to \mathbb{F}_2$, and cutwidth $w := \mathrm{cw}(G) \le |E|$. Then for every $0 < \epsilon \le \min\bigl\{1,\, 4^{-(w - 2)}\bigr\}$,*
$$\mathrm{rk}^\otimes_+\bigl(\chi(\mathsf{TS}_G) - \epsilon \cdot \chi(1)\bigr) \;\le\; 2^{d - 1} |V| \cdot \max\bigl\{1,\, w^2\bigr\} \;\le\; 2^{d - 1} |V| \cdot \max\bigl\{1,\, |E|^2\bigr\}. \tag{8}$$
*In particular, for fixed degree $d = O(1)$, $\mathsf{TS}_G$ admits an $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proof of size $O(n^3)$ for every $0 < \epsilon \le 16 \cdot 4^{-dn/2} = 2^{-\Theta(n)}$.*

*Proof.* Fix a vertex ordering $V = \{v_1, \dots, v_n\}$ achieving cutwidth $w$, so each cut $D_i := \delta(\{v_1, \dots, v_{i-1}\})$ has $|D_i| \le w$. Recall the telescoping identity of Lemma 3.27 (`lem:telescope`): setting $H_0 := 1$ and $H_i := \prod_{j=1}^i s_{v_j}$ (where $s_v(z) = (-1)^{c(v)}\prod_{e \ni v} z_e$ and $B_v = \frac{1 - s_v}{2}$), odd total charge gives $H_n = (-1)^{\sum_v c(v)} \prod_{e \in E} z_e^2 = -1$ and $2 B_{v_i} H_{i - 1} = (1 - s_{v_i}) H_{i - 1} = H_{i - 1} - H_i$, so $\sum_{i=1}^n B_{v_i} H_{i - 1} = \frac{H_0 - H_n}{2} = 1$, whence
$$T^\epsilon \;=\; \sum_{i=1}^{n} B_{v_i} - \epsilon \sum_{i=1}^{n} B_{v_i} H_{i - 1} \;=\; \sum_{i=1}^{n} B_{v_i}\bigl(1 - \epsilon H_{i - 1}\bigr).$$
Because every edge internal to $\{v_1, \dots, v_{i-1}\}$ appears twice in $H_{i-1}$ and cancels ($z_e^2 = 1$), we have $H_{i-1} = (-1)^{\sum_{j < i} c(v_j)} \prod_{e \in D_i} z_e$. Put $s_i := |D_i| \le w$:
- If $s_i = 0$ (e.g. $i = 1$), then $1 - \epsilon H_{i - 1} = 1 \pm \epsilon \ge 0$ (as $\epsilon \le 1$) is $1$ nonnegative product.
- If $s_i = 1$, then $1 - \epsilon H_{i - 1} = 1 \pm \epsilon z_e$ (with $\epsilon \le 1$) is $1$ nonnegative product.
- If $s_i \ge 2$, then $w \ge s_i \ge 2$ and $\epsilon \le 4^{-(w - 2)} \le 4^{-(s_i - 2)}$, so Theorem 2A writes $1 - \epsilon H_{i - 1}$ as a sum of at most $s_i^2 \le w^2$ nonnegative rank-one products in the variables $\{z_e : e \in D_i\}$ (with $g_e \equiv 1$ for $e \notin D_i$).

Finally, each $B_{v_i}$ is the sum of $2^{\deg(v_i) - 1} \le 2^{d - 1}$ locally violating complete patterns $\pi$ on $\delta(v_i)$, each a rank-one product $\prod_{e \in \delta(v_i)} \mathbf{1}[z_e = \pi_e]$. Multiplying a nonnegative product $\prod_{e \in E} g_e(z_e)$ by $\prod_{e \in \delta(v_i)} \mathbf{1}[z_e = \pi_e]$ yields another nonnegative rank-one product $\prod_{e \in E} \tilde{g}_e(z_e)$. Summing over $i \in [n]$ gives at most $n \cdot 2^{d - 1} \cdot \max\{1, w^2\}$ nonnegative rank-one products. $\square$

**Corollary 2 (Exact Pinpointing of the Tseitin Threshold & Sharpened Separation).**
*For any family of simple, connected, bridgeless, constant-degree expanders $G_n$ with edge expansion $h = \Omega(1)$ and girth $> 4/h$:*
1. *(Exact Transition Scale — Open Problem 3):* There exist explicit constants $0 < c_1 < c_2$ (depending only on $d, h$) such that $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon(\mathsf{TS}_{G_n}) = 2^{\Omega(n)}$ for all $\epsilon \ge 2^{-c_1 n}$, whereas $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon(\mathsf{TS}_{G_n}) = O(n^3)$ for all $0 < \epsilon \le 2^{-c_2 n}$. Thus the Tseitin $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ transition occurs at the exact exponential scale $\epsilon = 2^{-\Theta(n)}$.
2. *(Sharpened Fragment Separation; upgrading Corollary 3.30):* At $\epsilon = 2^{-c_2 n} = 2^{-\Theta(n)}$, $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon(\mathsf{TS}_{G_n}) = O(n^3)$ while $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}_b(\mathsf{TS}_{G_n}) = 2^{\Omega(n)}$ (by Corollary 3.7, `cor:all-eps-amcb`).

---

## 4. Theorem 3: Tight Lower Bounds for Weakly Biased Parity

We complement Theorem 2A with two elementary lower bounds on the nonnegative tensor rank of $f_{s, \theta}(z) := 1 + \theta \prod_{i=1}^s z_i$ on $\{-1, +1\}^s$.

**Theorem 3 (Weak-Parity Lower Bounds).**
*Let $s \ge 1$ be an integer and $\theta \in [-1, 1] \setminus \{0\}$, and set $f_{s, \theta}(z) := 1 + \theta \prod_{i=1}^s z_i$ on $\{-1, +1\}^s$.*
1. *(Optimal Exponential Bias Threshold via Modal Domination):*
   $$\mathrm{rk}^\otimes_+\bigl(f_{s, \theta}\bigr) \;\ge\; \frac{|\theta|}{1 + |\theta|}\, 2^s.$$
   *In particular, this bound is exact at $|\theta| = 1$ ($\mathrm{rk}^\otimes_+(f_{s, \pm 1}) = 2^{s - 1}$), and $\mathrm{rk}^\otimes_+(f_{s, \theta})$ can be polynomial in $s$ only when $|\theta| \le \mathrm{poly}(s) \cdot 2^{-s}$.*
2. *(Unconditional Linear Rank Lower Bound via Degree-$2$ Orthogonality):*
   - *For $s = 1$, $\mathrm{rk}^\otimes_+(f_{1, \theta}) = 1$; for $s = 2$, $\mathrm{rk}^\otimes_+(f_{2, \theta}) = 2$ for every $\theta \in [-1, 1] \setminus \{0\}$.*
   - *For every $s \ge 3$ and every $\theta \in [-1, 1] \setminus \{0\}$,*
     $$\mathrm{rk}^\otimes_+\bigl(f_{s, \theta}\bigr) \;\ge\; s + 1.$$

*Proof.* Suppose $f_{s, \theta}(z) = \sum_{j=1}^r R_j(z)$ where each $R_j(z) = \prod_{i=1}^s g_{j, i}(z_i)$ is a nonzero rank-one nonnegative product on $\{-1, +1\}^s$. Since $R_j \not\equiv 0$, each factor $g_{j, i}$ has strictly positive mean $m_{j, i} := \frac{g_{j, i}(1) + g_{j, i}(-1)}{2} > 0$; factoring out $c_j := \prod_{i=1}^s m_{j, i} > 0$ puts $R_j(z) = c_j \prod_{i=1}^s (1 + \beta_{j, i} z_i)$ with $\beta_{j, i} := \frac{g_{j, i}(1) - g_{j, i}(-1)}{2 m_{j, i}} \in [-1, 1]$. Thus
$$1 + \theta \prod_{i=1}^{s} z_i \;=\; \sum_{j=1}^{r} c_j \prod_{i=1}^{s} (1 + \beta_{j, i} z_i), \qquad c_j > 0,\; \beta_{j, i} \in [-1, 1]. \tag{9}$$

(1) Matching the coefficient of $\prod_{i=1}^s z_i$ in the multilinear Fourier expansion of (9) gives
$$|\theta| \;=\; \left|\sum_{j=1}^{r} c_j \prod_{i=1}^{s} \beta_{j, i}\right| \;\le\; \sum_{j=1}^{r} c_j \prod_{i=1}^{s} |\beta_{j, i}|.$$
For each fixed $j \in [r]$, choose the modal assignment $z^{(j)} \in \{-1, +1\}^s$ by $z^{(j)}_i := +1$ if $\beta_{j, i} \ge 0$ and $-1$ if $\beta_{j, i} < 0$. Because every summand $R_{j'}$ is nonnegative on $\{-1, +1\}^s$, evaluating (9) at $z^{(j)}$ yields
$$c_j \prod_{i=1}^{s} \bigl(1 + |\beta_{j, i}|\bigr) \;=\; R_j\bigl(z^{(j)}\bigr) \;\le\; f_{s, \theta}\bigl(z^{(j)}\bigr) \;\le\; 1 + |\theta|.$$
For every $x \in [0, 1]$, $2 x \le 1 + x$; applying this to $x = |\beta_{j, i}|$ across all $i \in [s]$ gives $2^s \prod_{i=1}^s |\beta_{j, i}| \le \prod_{i=1}^s (1 + |\beta_{j, i}|)$. Therefore
$$2^s |\theta| \;\le\; \sum_{j=1}^{r} c_j \cdot 2^s \prod_{i=1}^{s} |\beta_{j, i}| \;\le\; \sum_{j=1}^{r} c_j \prod_{i=1}^{s} \bigl(1 + |\beta_{j, i}|\bigr) \;\le\; r(1 + |\theta|),$$
which rearranges to $r \ge \frac{|\theta|}{1 + |\theta|} 2^s$. At $|\theta| = 1$, $\frac{1}{2} 2^s = 2^{s-1}$, matching the $2^{s-1}$-term decomposition $1 \pm \prod_{i=1}^s z_i = 2 \sum_{z : \prod z_i = \pm 1} \prod_{i=1}^s \frac{1 + z_i \cdot (\cdot)}{2}$.

(2) For $s = 1$, $1 + \theta z_1$ is already a single rank-one nonnegative product. For $s = 2$, the $2 \times 2$ value matrix $\begin{pmatrix} 1+\theta & 1-\theta \\ 1-\theta & 1+\theta \end{pmatrix}$ has determinant $4\theta \ne 0$, so $\mathrm{rk}^\otimes_+(f_{2, \theta}) \ge 2$, matching $\frac{1+\theta z_2}{2}(1+z_1) + \frac{1-\theta z_2}{2}(1-z_1)$.

Now assume $s \ge 3$. From (9), define $s + 1$ vectors $v_0, v_1, \dots, v_s \in \mathbb{R}^r$ by
$$(v_0)_j \;:=\; \sqrt{c_j}, \qquad (v_i)_j \;:=\; \sqrt{c_j}\,\beta_{j, i} \qquad (i \in [s],\; j \in [r]).$$
Comparing multilinear Fourier coefficients on both sides of (9):
- Constant term ($S = \emptyset$): $\|v_0\|_2^2 = \sum_{j=1}^r c_j = 1 > 0$, so $v_0 \ne 0$.
- Top term ($S = [s]$): $\sum_{j=1}^r c_j \prod_{i=1}^s \beta_{j, i} = \theta \ne 0$. Hence for every $i \in [s]$, there exists $j \in [r]$ with $\beta_{j, i} \ne 0$; since $c_j > 0$, $\|v_i\|_2^2 = \sum_{j=1}^r c_j \beta_{j, i}^2 > 0$, so $v_i \ne 0$.
- Degree-$1$ terms ($S = \{i\}$, $1 < s$): $\langle v_0, v_i \rangle = \sum_{j=1}^r c_j \beta_{j, i} = 0$ for every $i \in [s]$.
- Degree-$2$ terms ($S = \{a, b\}$, $1 \le a < b \le s$; since $s \ge 3$, $|S| = 2 < s$): $\langle v_a, v_b \rangle = \sum_{j=1}^r c_j \beta_{j, a} \beta_{j, b} = 0$ for all $a \ne b$.

Thus $v_0, v_1, \dots, v_s$ are $s + 1$ nonzero pairwise orthogonal vectors in $\mathbb{R}^r$, forcing $r \ge s + 1$. $\square$

---

## 5. Exact Mechanical Verification (`verify.py`)

The standalone script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/part-2611.01055-tseitin-threshold/verify.py) executes entirely in exact arbitrary-precision integer and rational (`fractions.Fraction`) arithmetic with zero floating-point literals, zero `float()` calls, and zero `/` operators, verifying:
- **Suite 1:** Exhaustive Tseitin defect-strata counts (`Lemma 1.1`) and exact polynomial profile identities $P_R(k)$ (`Lemma 2.1`) across $K_4$, $K_5$, triangular prism $K_3 \square K_2$, and cube $Q_3$ ($4{,}096$ assignments) over all low-cut and high-cut subcubes.
- **Suite 2:** Exact `Fraction` construction of the Quadratic-Lagrange Extrapolation Witness (`Lemma 2.2`) across even and odd $n \in \{12, 13, 16, 20, 21, 30, 40, 64, 100\}$, confirming exact polynomial extrapolation for all degrees $0 \dots D$, every step of the rounding-ratio ($4 D^2$) and smooth factorial bounds, $L_1(w) \le 8 D^3 (1 + D/B)^{B+1}$, witness nonpositivity on low-cut subcubes and $2^{-\rho} L_1(w)$ upper bounds across cuts of the $3$-regular prism graph $C_6 \square K_2$ ($n = 12, |E| = 18$), modal domination (`Lemma 1.2`), and every rational constant inequality ($e < \frac{11}{4}$, $\frac{121}{16} < 8$, $n \ge 17{,}408 / \bar{h}^4$) in `Theorem 1`.
- **Suite 3:** Exact cyclotomic-field $\mathbb{Q}[X]/(\Phi_{2\ell}(X)) \cong \mathbb{Q}(e^{i\pi/\ell})$ verification of discrete Chebyshev orthogonality (`Lemma 3.1`), exact binary telescoping (`Lemma 3.2`), and the full $s^2$-term weak-parity identity (`Theorem 2A`) on all $2^s$ assignments for $s = 2, 3, 4, 5, 6$ and multiple rational $u \in [-1, 1]$, plus exact algebraic certification of $t_j \in [-1, 1]$ for all $s \in \{2, \dots, 7\}$.
- **Suite 4:** Exact Tseitin telescoping (`Theorem 2B`) and full assembled nonnegative rank-one decompositions of $T^{1/16}$ on $K_4$ ($64$ assignments) and $K_3 \square K_2$ ($512$ assignments) using pure rational Chebyshev biases and exact term count $\le 2^{d-1}|V|\mathrm{cw}(G)^2$.
- **Suite 5:** Exact verification of `Theorem 3(a)` (modal domination, including exact equality $r = 2^{s-1}$ at $|\theta| = 1$ for $s = 1, \dots, 6$) and `Theorem 3(b)` (explicit $(s+1) \times (s+1)$ diagonal Gram matrix of $\{v_0, v_1, \dots, v_s\}$ on exact rational Chebyshev decompositions for $s = 3, 4$, and exact $2$-term decomposition at $s = 2$).
