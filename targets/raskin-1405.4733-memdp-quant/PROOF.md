# Proof: Complexity of Exact Quantitative Reachability in Acyclic MEMDPs & Counterexample to `Lemma \ref{lemma:hardness-epsilon}`

**Source:** Jean-François Raskin and Ocan Sankur, *"Multiple-Environment Markov Decision Processes"*, `arXiv:1405.4733v2` (2014; *FSTTCS 2014*).

Let $\mathsf{MEMDP\text{-}Quant}(k\text{-env, acyclic})$ denote the decision problem: given a $k$-environment MEMDP $M = (S, A, (\delta_i)_{i=1}^k)$ in which each individual MDP $M_i$ has no cycles other than absorbing self-loops on target/sink states $T \cup \{\bot\}$, an initial state $s_0 \in S$, and binary-encoded rational transition probabilities and thresholds $\alpha_1, \dots, \alpha_k \in [0, 1]$, decide whether there exists a (possibly randomized, history-dependent) strategy $\sigma : (SA)^* S \to \Delta(A)$ such that
$$\Pr_{M_i, s_0}^\sigma[\Diamond T] \ge \alpha_i \qquad \text{for all } i \in \{1, \dots, k\}.$$
For brevity write $p_i^\sigma := \Pr_{M_i, s_0}^\sigma[\Diamond T]$.

We prove two novel results (Theorem 1 and Proposition 3) and include an alternative self-contained dual proof of a known upper bound (Theorem 2):
1. **Theorem 1 (novel):** $\mathsf{MEMDP\text{-}Quant}(2\text{-env, acyclic})$ is $\#\mathsf{P}$-hard under polynomial-time Turing reductions (hence $\mathsf{P}^{\#\mathsf{P}} = \mathsf{P}^{\mathsf{PP}} \subseteq \mathsf{P}^L$), already for strictly acyclic, same-support, single-decision-state instances with $\alpha_1 = \alpha_2$ (and identically for strict $>$ thresholds).
2. **Theorem 2 (alternative proof; prior art `arXiv:2605.07537v2`):** $\mathsf{MEMDP\text{-}Quant}(k\text{-env, acyclic}) \in \mathsf{PSPACE}$ (even with binary probabilities and arbitrary $k$ given in the input). *(Credit: subsumed as a corollary of Brice–Cano–Chatterjee–Henzinger–Muroya, `arXiv:2605.07537v2`, May 2026, which proves exact finite-horizon MEPOMDP threshold is $\mathsf{PSPACE}$-complete for binary probabilities/rewards/thresholds and unary horizon $H = k(|S|-1)$; included here solely as an alternative dual separating-hyperplane + exact-integer Bellman proof.)*
3. **Proposition 3 (novel):** `Lemma \ref{lemma:hardness-epsilon}` (`quantitative.tex` L162–169) is false as stated (due to a missing factor of $\sqrt{W}$ at L232–233), refuted explicitly by $v = (4, 9)$ and $\epsilon = 1/72 < \frac{1}{4}\sqrt{W} = 1/24$, and fixed by tightening $\epsilon < \frac{W^{3/2}}{2(1+\sqrt{W})}$.

---

## 1. Theorem 1: $\#\mathsf{P}$-Hardness of Acyclic 2-Environment Quantitative Reachability

**Theorem 1.** *Let $L = \mathsf{MEMDP\text{-}Quant}(2\text{-env, acyclic})$ restricted to strictly acyclic, same-support 2-environment MEMDPs in which only one state has more than one action, and with equal thresholds $\alpha_1 = \alpha_2 \in (1/2, 1)$. Then $\#\mathsf{P} \subseteq \mathsf{FP}^L$ (in particular, $\mathsf{P}^{\#\mathsf{P}} = \mathsf{P}^{\mathsf{PP}} \subseteq \mathsf{P}^L$). The same holds if $\ge$ is replaced by strict $>$.*

### Proof

We give a polynomial-time Turing reduction from $\#\mathsf{Subset\text{-}Sum}$: given positive integers $a_1, \dots, a_n \in \mathbb{Z}^+$ and target $T \in \mathbb{Z}$, compute
$$\#(a_1, \dots, a_n; T) := \bigl|\{I \subseteq \{1, \dots, n\} : \textstyle\sum_{i \in I} a_i = T\}\bigr|.$$

Let $U := \sum_{i=1}^n a_i$. Handle the trivial cases immediately: if $T < 0$ or $T > U$, return $0$; if $T = 0$ or $T = U$, return $1$ (since all $a_i > 0$). Thus assume $1 \le T \le U - 1$ (so $n \ge 2$). Let $t := 2T - U \in \mathbb{Z}$. By replacing $T$ with $U - T$ if necessary (which bijects subsets $I$ with their complements $\{1, \dots, n\} \setminus I$ and preserves $\#(a; T)$), assume without loss of generality that $t \ge 0$.

#### Step 1: Symmetric signed-sum reduction to $F(c)$
For $y = (y_1, \dots, y_n) \in \{0, 1\}^n$, define
$$s_0(y) := \sum_{i=1}^n (2y_i - 1)(4a_i) = 8 \sum_{i : y_i = 1} a_i - 4U.$$
Observe that:
- $s_0(y) = 4t \iff 8 \sum_{i: y_i=1} a_i - 4U = 8T - 4U \iff \sum_{i: y_i=1} a_i = T$.
- $s_0(\mathbf{1} - y) = -s_0(y)$, where $\mathbf{1} - y = (1 - y_1, \dots, 1 - y_n)$, so $|\{y : s_0(y) = 4t\}| = |\{y : s_0(y) = -4t\}|$.
- For every $y \in \{0, 1\}^n$, both $s_0(y) - 4t = 8(\sum_{i: y_i=1} a_i - T)$ and $s_0(y) + 4t = 8(\sum_{i: y_i=1} a_i + T - U)$ lie in $8\mathbb{Z}$. In particular, if $s_0(y) \neq \pm 4t$, then $|s_0(y) - 4t| \ge 8$ and $|s_0(y) + 4t| \ge 8$.

For any odd positive integer $c$, define $m := n + 1$, weights $w_i := 4a_i$ for $1 \le i \le n$ and $w_m := c$, and for $y \in \{0, 1\}^m$,
$$s_c(y) := \sum_{i=1}^m (2y_i - 1) w_i = s_0(y_1, \dots, y_n) + (2y_m - 1)c.$$
Since $s_0(y_1, \dots, y_n) \in 4\mathbb{Z}$ and $c$ is odd, $s_c(y)$ is **always odd**, hence $s_c(y) \neq 0$ and $|s_c(y)| \ge 1$ for every $y \in \{0, 1\}^m$. Moreover $s_c(\mathbf{1} - y) = -s_c(y)$, so $S_+^c := \{y \in \{0, 1\}^m : s_c(y) > 0\}$ has size $|S_+^c| = 2^{m-1}$.

Define
$$F(c) := \sum_{y \in S_+^c} s_c(y) = \sum_{z \in \{0, 1\}^n} \phi(s_0(z), c), \qquad \text{where } \phi(r, c) := \max(0, r + c) + \max(0, r - c).$$

**Claim 1.1.**
- *If $t = 0$, then $F(3) - F(1) = 2 \cdot \#(a_1, \dots, a_n; T)$.*
- *If $t \ge 1$, then $F(4t + 3) - 2F(4t + 1) + F(4t - 1) = 2 \cdot \#(a_1, \dots, a_n; T)$.*

*Proof of Claim 1.1.*
- **Case $t = 0$:** For each $r = s_0(z) \in 8\mathbb{Z}$:
  - If $r \ge 8$: $\phi(r, 3) - \phi(r, 1) = 2r - 2r = 0$.
  - If $r = 0$: $\phi(0, 3) - \phi(0, 1) = (3 + 0) - (1 + 0) = 2$.
  - If $r \le -8$: $\phi(r, 3) - \phi(r, 1) = 0 - 0 = 0$.
  Summing over $z \in \{0, 1\}^n$ gives $F(3) - F(1) = 2|\{z : s_0(z) = 0\}| = 2 \cdot \#(a; T)$.

- **Case $t \ge 1$:** Let $c_1 = 4t - 1 \ge 3$, $c_2 = 4t + 1$, $c_3 = 4t + 3$ (all odd positive integers), and set $\Delta(r) := \phi(r, c_3) - 2\phi(r, c_2) + \phi(r, c_1)$. Since $r \equiv 4t \pmod 8$ and $r \equiv -4t \pmod 8$, every $r = s_0(z)$ falls into one of five disjoint cases:
  1. $r \ge 4t + 8$: for all $j \in \{1, 2, 3\}$, $r - c_j \ge 5 > 0$ and $r + c_j > 0$, so $\phi(r, c_j) = 2r$ and $\Delta(r) = 0$.
  2. $r = 4t$: $\phi(4t, c_1) = (8t - 1) + 1 = 8t$, $\phi(4t, c_2) = (8t + 1) + 0 = 8t + 1$, $\phi(4t, c_3) = (8t + 3) + 0 = 8t + 3$, so $\Delta(4t) = (8t + 3) - 2(8t + 1) + 8t = 1$.
  3. $-4t + 8 \le r \le 4t - 8$: for all $j$, $r + c_j \ge 7 > 0$ and $r - c_j \le -7 < 0$, so $\phi(r, c_j) = r + c_j$ (affine in $c_j$), hence $\Delta(r) = c_3 - 2c_2 + c_1 = 0$.
  4. $r = -4t$: $\phi(-4t, c_1) = 0 + 0 = 0$, $\phi(-4t, c_2) = 1 + 0 = 1$, $\phi(-4t, c_3) = 3 + 0 = 3$, so $\Delta(-4t) = 3 - 2(1) + 0 = 1$.
  5. $r \le -4t - 8$: for all $j$, $r + c_j \le -5 < 0$ and $r - c_j < 0$, so $\phi(r, c_j) = 0$ and $\Delta(r) = 0$.
  Summing over $z \in \{0, 1\}^n$ gives
  $$F(c_3) - 2F(c_2) + F(c_1) = |\{z : s_0(z) = 4t\}| + |\{z : s_0(z) = -4t\}| = 2|\{z : s_0(z) = 4t\}| = 2 \cdot \#(a; T). \qquad \square$$

#### Step 2: Encoding $F(c)$ as the total variation distance of symmetric product distributions
Fix any odd positive integer $c$ (from Step 1). Set $A := \max(w_1, \dots, w_m) \ge 3$ and
$$M := 2^{m+2} (mA)^2.$$
Note that $M$ is an integer with bit-length $\lceil \log_2 M \rceil = m + 2 + O(\log m + \log A) = O(n + \log U)$, strictly polynomial in the input size of $(a_1, \dots, a_n, T)$. Also $x := \frac{mA}{M} = \frac{1}{2^{m+2} mA} \le \frac{1}{2}$ (in fact, since $m \ge 3$ and $A \ge 3$, $mA \ge 9$ and $M \ge 32 \cdot 81 = 2592$).

Define two product distributions $P_1, P_2$ on $\{0, 1\}^m$ by
$$P_1(y) := \prod_{i=1}^m \frac{M + (2y_i - 1)w_i}{2M}, \qquad P_2(y) := \prod_{i=1}^m \frac{M - (2y_i - 1)w_i}{2M}.$$
Every factor lies strictly in $(0, 1)$ since $0 < w_i \le A < M$, and $P_1(\mathbf{1} - y) = P_2(y)$ for all $y \in \{0, 1\}^m$.

**Claim 1.2.** *Let $d_{\mathrm{TV}}(P_1, P_2) := \frac{1}{2}\sum_{y \in \{0, 1\}^m} |P_1(y) - P_2(y)|$. Then:*
1. *For every $y \in \{0, 1\}^m$, $P_1(y) > P_2(y) \iff s_c(y) > 0$ (and $P_1(y) \neq P_2(y)$).*
2. *$\bigl|2^{m-1} M \cdot d_{\mathrm{TV}}(P_1, P_2) - F(c)\bigr| < \frac{1}{4}$.*

*Proof of Claim 1.2.* Write $\tau_i := (2y_i - 1)w_i$, so $|\tau_i| \le A$ and $\sum_{i=1}^m \tau_i = s_c(y)$. Expanding the products in elementary symmetric polynomials $e_r(\tau)$, all even-degree terms cancel:
$$P_1(y) - P_2(y) = 2^{-m}\Bigl[\prod_{i=1}^m \Bigl(1 + \frac{\tau_i}{M}\Bigr) - \prod_{i=1}^m \Bigl(1 - \frac{\tau_i}{M}\Bigr)\Bigr] = \frac{2^{1-m}}{M} s_c(y) + 2^{1-m} R(y),$$
where $R(y) = \sum_{j \ge 1,\, 2j+1 \le m} M^{-(2j+1)} e_{2j+1}(\tau)$. Since $|e_r(\tau)| \le \binom{m}{r} A^r \le \frac{(mA)^r}{r!} \le \frac{(mA)^r}{6}$ for all $r \ge 3$ and $x = \frac{mA}{M} \le \frac{1}{2}$,
$$|R(y)| \le \frac{1}{6} \sum_{j \ge 1} x^{2j+1} = \frac{x^3}{6(1 - x^2)} \le \frac{x^3}{6 \cdot (3/4)} = \frac{2}{9} x^3 < \frac{1}{4} x^3.$$
Because $M^2 = 2^{2m+4}(mA)^4 > (mA)^3$, we have $\frac{1}{4} x^3 = \frac{(mA)^3}{4M^3} < \frac{1}{4M} < \frac{1}{M}$. Since $|s_c(y)| \ge 1$, the leading term $\frac{s_c(y)}{M}$ strictly dominates $R(y)$ in magnitude and determines the sign of $P_1(y) - P_2(y)$. This proves (1).

For (2), by symmetry $P_1(\mathbf{1}-y) = P_2(y)$ and (1), $d_{\mathrm{TV}}(P_1, P_2) = \sum_{y \in S_+^c} (P_1(y) - P_2(y))$. Summing the expansion over $S_+^c$ (which has size $2^{m-1}$) gives
$$d_{\mathrm{TV}}(P_1, P_2) = \frac{2^{1-m}}{M} F(c) + 2^{1-m} \sum_{y \in S_+^c} R(y).$$
Multiplying by $2^{m-1} M$:
$$\bigl|2^{m-1} M \cdot d_{\mathrm{TV}}(P_1, P_2) - F(c)\bigr| \le M \cdot 2^{m-1} \cdot \frac{1}{4} x^3 = \frac{2^{m-3}(mA)^3}{M^2} = \frac{2^{m-3}(mA)^3}{2^{2m+4}(mA)^4} = \frac{1}{2^{m+7} mA} < \frac{1}{4}. \qquad \square$$

#### Step 3: Constructing the 2-environment acyclic MEMDP
Construct $M_c = (S, A_{\mathrm{act}}, \delta_1, \delta_2)$ with initial state $s_1$, target $T_{\mathrm{tgt}} = \{\top\}$, and sink $\{\bot\}$:
- States: $s_1, \dots, s_m, s_{m+1}$, intermediate states $h_1, t_1, \dots, h_m, t_m$, and absorbing states $\top, \bot$ ($3m + 3$ states total).
- At each $s_i$ ($1 \le i \le m$), a single action $a$:
  - $\delta_1(s_i, a, h_i) = \frac{M + w_i}{2M}$, $\delta_1(s_i, a, t_i) = \frac{M - w_i}{2M}$;
  - $\delta_2(s_i, a, h_i) = \frac{M - w_i}{2M}$, $\delta_2(s_i, a, t_i) = \frac{M + w_i}{2M}$.
- At each $h_i, t_i$, a single action $a$ transitioning deterministically to $s_{i+1}$ in both environments.
- At $s_{m+1}$ (the **unique** state with $> 1$ action), two actions $e_1, e_2$:
  - $\delta_1(s_{m+1}, e_1, \top) = 1$, $\delta_2(s_{m+1}, e_1, \bot) = 1$;
  - $\delta_1(s_{m+1}, e_2, \bot) = 1$, $\delta_2(s_{m+1}, e_2, \top) = 1$.
- States $\top$ and $\bot$ self-loop with probability $1$ on $a$ in both environments.

*(Remark on same support:)* Our construction above is strictly acyclic with identical support on all stochastic transitions ($s_i \to \{h_i, t_i\}$). If one additionally requires identical support at $s_{m+1}$, setting $\delta_1(s_{m+1}, e_1, \top) = \frac{3}{4}$, $\delta_2(s_{m+1}, e_1, \top) = \frac{1}{4}$ and $\delta_1(s_{m+1}, e_2, \top) = \frac{1}{4}$, $\delta_2(s_{m+1}, e_2, \top) = \frac{3}{4}$ (with complementary mass to $\bot$) yields exact identical support everywhere and affinely rescales the reachability probabilities to $\tilde{p}_i^\sigma = \frac{1}{4} + \frac{1}{2} p_i^\sigma$, so $\exists \sigma: \tilde{p}_1^\sigma, \tilde{p}_2^\sigma \ge \frac{1}{4} + \frac{1}{2}\alpha \iff \exists \sigma: p_1^\sigma, p_2^\sigma \ge \alpha$. (`verify.py` checks the clean unrescaled version; the affine rescaling is immediate.)

Every maximal non-absorbing history reaching $s_{m+1}$ is uniquely indexed by $y \in \{0, 1\}^m$ (where $y_i = 1$ means $h_i$ was visited and $y_i = 0$ means $t_i$ was visited), occurring with probability $P_1(y)$ in $M_1$ and $P_2(y)$ in $M_2$.

**Claim 1.3.** *For any $\alpha \in [0, 1]$, there exists a strategy $\sigma$ with $p_1^\sigma \ge \alpha$ and $p_2^\sigma \ge \alpha$ if and only if $\alpha \le \frac{1 + d_{\mathrm{TV}}(P_1, P_2)}{2}$. Moreover, the maximum is attained by a pure strategy $\sigma^*$ satisfying $p_1^{\sigma^*} = p_2^{\sigma^*} = \frac{1 + d_{\mathrm{TV}}(P_1, P_2)}{2}$.*

*Proof of Claim 1.3.* Any strategy $\sigma$ is completely specified by the probabilities $q_y := \sigma(e_1 \mid y) \in [0, 1]$ for $y \in \{0, 1\}^m$, giving $p_1^\sigma = \sum_y P_1(y) q_y$ and $p_2^\sigma = \sum_y P_2(y)(1 - q_y)$. Therefore
$$p_1^\sigma + p_2^\sigma \le \sum_{y \in \{0, 1\}^m} \max(P_1(y), P_2(y)) = \sum_{y \in \{0, 1\}^m} \frac{P_1(y) + P_2(y) + |P_1(y) - P_2(y)|}{2} = 1 + d_{\mathrm{TV}}(P_1, P_2).$$
If $p_1^\sigma \ge \alpha$ and $p_2^\sigma \ge \alpha$, then $2\alpha \le 1 + d_{\mathrm{TV}}(P_1, P_2)$.

Conversely, define the pure strategy $\sigma^*$ by $q_y^* = 1$ if $y \in S_+^c$ and $q_y^* = 0$ otherwise. By Claim 1.2(1), $y \in S_+^c \iff P_1(y) > P_2(y)$, and since $P_1(\mathbf{1} - y) = P_2(y)$, $y \notin S_+^c \iff \mathbf{1} - y \in S_+^c$. Hence
$$p_2^{\sigma^*} = \sum_{y \notin S_+^c} P_2(y) = \sum_{y \in S_+^c} P_2(\mathbf{1} - y) = \sum_{y \in S_+^c} P_1(y) = p_1^{\sigma^*},$$
and $p_1^{\sigma^*} + p_2^{\sigma^*} = \sum_{y \in S_+^c} P_1(y) + \sum_{y \notin S_+^c} P_2(y) = \sum_y \max(P_1(y), P_2(y)) = 1 + d_{\mathrm{TV}}(P_1, P_2)$. Therefore $p_1^{\sigma^*} = p_2^{\sigma^*} = \frac{1 + d_{\mathrm{TV}}(P_1, P_2)}{2}$. $\square$

#### Step 4: Exact recovery of $F(c)$ by binary search
Since $0 \le s_c(y) \le mA$ and $|S_+^c| = 2^{m-1}$, we have $0 \le F(c) \le 2^{m-1} mA < 2^{m-1} M$ (indeed $F(c) \ge 2^{m-1} \ge 1$). For any integer $K \in \{1, \dots, 2^{m-1} mA\}$, define
$$\alpha_K := \frac{2^m M + 2K - 1}{2^{m+1} M} = \frac{1}{2} + \frac{K - 1/2}{2^m M} \in (1/2, 1).$$
Note that $\alpha_K$ has polynomial bit-length $O(m + \log M) = O(n + \log U)$. By Claim 1.2(2) and Claim 1.3:
- If $F(c) \ge K$: $2^{m-1} M d_{\mathrm{TV}}(P_1, P_2) > F(c) - \frac{1}{4} \ge K - \frac{1}{4} > K - \frac{1}{2}$, so $\frac{1 + d_{\mathrm{TV}}(P_1, P_2)}{2} > \alpha_K$ (answer **YES** for both $\ge$ and $>$).
- If $F(c) \le K - 1$: $2^{m-1} M d_{\mathrm{TV}}(P_1, P_2) < F(c) + \frac{1}{4} \le K - \frac{3}{4} < K - \frac{1}{2}$, so $\frac{1 + d_{\mathrm{TV}}(P_1, P_2)}{2} < \alpha_K$ (answer **NO** for both $\ge$ and $>$).

Thus binary search over $K \in \{1, \dots, 2^{m-1} mA\}$ using $O(m + \log(mA)) = O(n + \log U)$ queries to $L$ on $(M_c, \alpha_K, \alpha_K)$ recovers $F(c)$ exactly. Repeating for the 2 values $c \in \{1, 3\}$ (if $t = 0$) or 3 values $c \in \{4t - 1, 4t + 1, 4t + 3\}$ (if $t \ge 1$) and applying Claim 1.1 computes $\#(a_1, \dots, a_n; T)$ in polynomial time with an oracle for $L$. Since $\#\mathsf{Subset\text{-}Sum}$ is $\#\mathsf{P}$-complete (standard binary-weight reduction from $\#\mathsf{3SAT}$), $\#\mathsf{P} \subseteq \mathsf{FP}^L$ and $\mathsf{P}^{\#\mathsf{P}} = \mathsf{P}^{\mathsf{PP}} \subseteq \mathsf{P}^L$. $\square$

---

## 2. Theorem 2: Alternative Dual Proof of $\mathsf{PSPACE}$ Membership (Corollary of `arXiv:2605.07537v2`)

> *Prior-art attribution:* This upper bound follows directly as a corollary of Brice–Cano–Chatterjee–Henzinger–Muroya (`arXiv:2605.07537v2`, May 2026), which establishes $\mathsf{PSPACE}$-completeness of finite-horizon MEPOMDP thresholds (binary probabilities/rewards/thresholds, unary horizon $H$) using a primal Carathéodory mixture + `NPSPACE` guessing recursion. Embedding a per-environment-acyclic $k$-environment MEMDP with effective horizon $H = k(|S| - 1)$ and one-shot terminal reward $r(t, i) = 1/\alpha_i$ (dropping $\alpha_i = 0$ environments) at threshold $\lambda = 1$ yields membership immediately. Below we give an alternative, self-contained dual proof via separating hyperplanes and exact integer Bellman recursion.

**Theorem 2.** *$\mathsf{MEMDP\text{-}Quant}(k\text{-env, acyclic}) \in \mathsf{PSPACE}$, even when $k$ is part of the input and all probabilities and thresholds are encoded in binary.*

### Proof

#### Step 1: Finite effective horizon and rational polytope characterization
Suppose each individual MDP $M_i = (S, A, \delta_i)$ ($1 \le i \le k$) has no cycles other than absorbing self-loops in $T \cup \{\bot\}$ (where $\bot$ denotes absorbing states from which $T$ is unreachable in every $M_i$; any state with no outgoing edges is treated as $\bot$).

Consider any finite history $h = s_0 a_1 s_1 \cdots a_\ell s_\ell$ not yet reaching $T \cup \{\bot\}$ that has strictly positive probability in at least one environment $M_i$. Define the active compatible set $E(h) := \{i \in \{1, \dots, k\} : \Pr_{M_i}(h) > 0\} \neq \emptyset$. Whenever $h$ is extended by a step, $E(h)$ can only shrink. While $E(h)$ remains constant, every transition taken has strictly positive probability in every $M_i$ with $i \in E(h)$, so no non-absorbing state can be visited twice (otherwise that $M_i$ would contain a non-absorbing cycle). Therefore, $|E(h)|$ strictly decreases at least once every $|S|$ steps, so every compatible non-absorbing history has length at most $d := k(|S| - 1)$ (or $d := |S| - 1$ when the union graph is strictly acyclic).

Let $D \in \mathbb{Z}^+$ be the least common multiple of all denominators of nonzero transition probabilities $\delta_i(s, a, t)$. Since there are at most $k|S|^2|A|$ transition entries, $\log_2 D$ is polynomial in the input bit-length of $M$. Write $\delta_i(s, a, t) = \nu_i(s, a, t) / D$ with $\nu_i(s, a, t) \in \{0, \dots, D\}$.

Let $\Sigma^D$ be the finite set of pure strategies assigning an action $\pi(h) \in A(s)$ to each compatible non-absorbing history $h$ of length $< d$ ending in $s \notin T \cup \{\bot\}$. For every $\pi \in \Sigma^D$ and every $i \in \{1, \dots, k\}$, every path from $s_0$ to $T$ of length $\ell \le d$ has probability in $\mathbb{Z}/D^\ell \subseteq \mathbb{Z}/D^d$, so
$$p_i^\pi = \frac{N_i^\pi}{D^d} \quad \text{for some integer } N_i^\pi \in \{0, 1, \dots, D^d\}.$$

**Claim 2.1.** *The set of achievable vectors $\{(p_1^\sigma, \dots, p_k^\sigma) : \sigma \text{ arbitrary}\}$ equals the compact convex polytope $P_0 := \mathrm{Conv}\{(p_1^\pi, \dots, p_k^\pi) : \pi \in \Sigma^D\} \subseteq [0, 1]^k$.*

*Proof of Claim 2.1.* Let $H$ be the finite set of compatible non-absorbing histories of length $< d$.
- ($\subseteq$) Given any behavioral strategy $\sigma : (SA)^* S \to \Delta(A)$, define $\lambda_\pi := \prod_{h \in H} \sigma(\pi(h) \mid h) \ge 0$ for each $\pi \in \Sigma^D$. By distributing products over sums, $\sum_{\pi \in \Sigma^D} \lambda_\pi = \prod_{h \in H} \sum_{a \in A(\mathrm{last}(h))} \sigma(a \mid h) = 1$. For any finite path $\rho$ of length $\le d$ ending in $T$ (whose strict prefixes $h_0, \dots, h_{\ell-1} \in H$ are pairwise distinct since we stop upon entering $T$), the marginal weight $\sum_{\pi \in \Sigma^D : \pi \text{ agrees with } \rho} \lambda_\pi = \prod_{j=0}^{\ell-1} \sigma(a_{j+1} \mid h_j)$. Summing over all $T$-reaching paths $\rho$ of length $\le d$ yields $p_i^\sigma = \sum_{\pi \in \Sigma^D} \lambda_\pi p_i^\pi$ for every $i$.
- ($\supseteq$) Conversely, given convex weights $(\lambda_\pi)_{\pi \in \Sigma^D}$, define $\sigma$ by Kuhn's behavioral realization: for each $h \in H$ and $a \in A(\mathrm{last}(h))$, set $\sigma(a \mid h) := \frac{\sum_{\pi \text{ agrees with } h,\, \pi(h)=a} \lambda_\pi}{\sum_{\pi \text{ agrees with } h} \lambda_\pi}$ (arbitrary if denominator is $0$). Notice $\sigma$ depends only on $h$, not on $i$. For every $T$-reaching path $\rho$ with prefixes $h_0, \dots, h_{\ell-1}$, the telescoping product $\prod_{j=0}^{\ell-1} \sigma(a_{j+1} \mid h_j) = \sum_{\pi \text{ agrees with } \rho} \lambda_\pi$ (the denominator at $h_j$ equals the numerator at $h_{j-1}$, and at $h_0 = s_0$ the denominator is $1$; if some denominator vanishes, both sides are $0$). Summing over $\rho$ yields $p_i^\sigma = \sum_{\pi \in \Sigma^D} \lambda_\pi p_i^\pi$ for every $i$. $\square$

#### Step 2: Small integer separating hyperplane
Let $L \in \mathbb{Z}^+$ be the LCM of the denominators of $\alpha_1, \dots, \alpha_k$, and scale all vectors by $Q := L D^d$ (polynomial bit-length $O(d \log D + \log L)$). Set $A_i := Q \alpha_i \in \{0, \dots, Q\}$ and $M_i^\pi := L N_i^\pi \in \{0, \dots, Q\}$, and let $P := \mathrm{Conv}\{M^\pi : \pi \in \Sigma^D\} \subseteq [0, Q]^k$ and $C := \{x \in \mathbb{R}^k : x_i \ge A_i \text{ for all } i\}$. If $A = 0$, the answer is trivially YES (so assume $Q \ge 1$).

**Claim 2.2.** *$P \cap C = \emptyset$ if and only if there exists an integer vector $u \in \{0, \dots, U_{\max}\}^k \setminus \{0\}$ such that $\max_{\pi \in \Sigma^D} u \cdot M^\pi < u \cdot A$, where $U_{\max} := Q$ for $k = 2$, and $U_{\max} := \lceil k^{k/2} (2Q)^{k-1} \rceil$ for general $k \ge 2$.*

*Proof of Claim 2.2.* ($\Leftarrow$) If $x = \sum_\pi \lambda_\pi M^\pi \in P \cap C$, then $u \ge 0$ implies $u \cdot A \le u \cdot x = \sum_\pi \lambda_\pi (u \cdot M^\pi) \le \max_\pi u \cdot M^\pi$, contradiction.

($\Rightarrow$) Assume $P \cap C = \emptyset$.
- **Elementary proof for $k = 2$:** Let $M_i^{\max} = \max_\pi M_i^\pi$. If $M_1^{\max} < A_1$, take $u = (1, 0)$. If $M_2^{\max} < A_2$, take $u = (0, 1)$. Otherwise $M_1^{\max} \ge A_1$ and $M_2^{\max} \ge A_2$. Let $v_0, v_1, \dots, v_s$ be the vertices of the upper-right Pareto frontier of $P$, ordered so that $v_{0,1} < v_{1,1} < \cdots < v_{s,1}$ and $v_{0,2} > v_{1,2} > \cdots > v_{s,2}$, with $v_{0,2} = M_2^{\max} \ge A_2$ and $v_{s,1} = M_1^{\max} \ge A_1$. Since $v_0 \notin C$, we have $v_{0,1} < A_1$, so there is a unique $j \in \{0, \dots, s-1\}$ with $v_{j,1} < A_1 \le v_{j+1,1}$. Since $v_{j+1} \notin C$, we have $v_{j+1,2} < A_2$. Set $u := (v_{j,2} - v_{j+1,2}, \, v_{j+1,1} - v_{j,1}) \in \{1, \dots, Q\}^2$. Because $[v_j, v_{j+1}]$ is an upper-right facet of the convex polygon $P$ with outward normal $u$, every $v \in P$ satisfies $u \cdot v \le u \cdot v_j = u \cdot v_{j+1}$. For $A$: if $A_2 > v_{j,2}$, then $A > v_j$ componentwise and $u > 0$ gives $u \cdot A > u \cdot v_j$; if $A_2 \le v_{j,2}$, then $w := (1-\tau)v_j + \tau v_{j+1} \in P$ with $\tau = \frac{A_1 - v_{j,1}}{v_{j+1,1} - v_{j,1}} \in (0, 1]$ satisfies $w_1 = A_1$, so $w \notin C$ forces $w_2 < A_2$, whence $u \cdot A > u \cdot w = u \cdot v_j$.

- **General $k \ge 2$:** Consider the closed convex polyhedron $K := P - \mathbb{R}_{\ge 0}^k = \{x - r : x \in P, r \in \mathbb{R}_{\ge 0}^k\}$. Then $P \cap C = \emptyset \iff A \notin K$. Because $K$ is a full-dimensional polyhedron (containing $v - \mathbb{R}_{\ge 0}^k$) with recession cone $-\mathbb{R}_{\ge 0}^k$, $A \notin K$ iff $A$ strictly violates some facet-defining inequality $u \cdot x \le \beta$ of $K$. Since $-e_i$ lies in the recession cone of $K$ for every $i$, we must have $u \cdot (-e_i) \le 0$, i.e., $u_i \ge 0$ for all $i$. Every facet of $K$ is spanned affinely by a vertex $v_0$ of $P$ and $k - 1$ linearly independent directions $z_1, \dots, z_{k-1}$ drawn from $\{v - v_0 : v \in \{M^\pi\}\} \cup \{-e_1, \dots, -e_k\}$. Taking $u$ to be the signed vector of $(k - 1) \times (k - 1)$ minors (cofactors) of the $(k - 1) \times k$ integer matrix $Z$ with rows $z_1, \dots, z_{k-1}$ produces a nonzero integer vector $u \in \mathbb{Z}^k$ orthogonal to all $z_j$ (orienting the sign so $u \ge 0$; note $u$ cannot have both positive and negative entries since the hyperplane is supporting for $K$). Each row of $Z$ has $\ell_2$-norm at most $\sqrt{k} \cdot Q$ (since every entry of $v - v_0$ lies in $[-Q, Q]$, and $Q \ge 1$ covers $-e_i$). By Hadamard's inequality, each $(k - 1) \times (k - 1)$ minor has absolute value at most $(\sqrt{k} Q)^{k-1} \le k^{k/2} (2Q)^{k-1}$. (Indeed, $\log_2 U_{\max} = O(k(\log k + \log Q))$, which is polynomial in the input size.) $\square$

*(Remark:)* Notice $P \cap C = \emptyset$ is equivalent to $\exists u \in \{0, \dots, U_{\max}\}^k \setminus \{0\}$ such that $\max_\pi u \cdot N^\pi < D^d \sum_{i=1}^k u_i \alpha_i$, i.e., $L \max_\pi u \cdot N^\pi < \sum_{i=1}^k u_i A_i$.

#### Step 3: Exact integer $\mathsf{PSPACE}$ evaluation of $\max_{\pi \in \Sigma^D} \sum_{i=1}^k u_i N_i^\pi$
Given $u = (u_1, \dots, u_k) \in \{0, \dots, U_{\max}\}^k$, define recursively for $s \in S$, integer vector $w = (w_1, \dots, w_k) \in \mathbb{Z}_{\ge 0}^k$, and remaining step budget $r \in \{0, \dots, d\}$:
$$F(s, w, r) := \begin{cases}
D^r \sum_{i=1}^k w_i & \text{if } s \in T, \\
0 & \text{if } s \in \bot \text{ or } r = 0 \text{ or } w = 0 \text{ or } A(s) = \emptyset, \\
\max_{a \in A(s)} \sum_{\substack{t \in S \\ \exists i:\, w_i \nu_i(s, a, t) > 0}} F\bigl(t,\, (w_1 \nu_1(s, a, t), \dots, w_k \nu_k(s, a, t)),\, r - 1\bigr) & \text{otherwise.}
\end{cases}$$

By backward induction on $r$, whenever every positive-probability path from $s$ in active environments $\{i : w_i > 0\}$ has effective remaining horizon $\le r$ (which holds at $(s_0, u, d)$ by Step 1),
$$F(s, w, r) = \max_{\pi} D^r \sum_{i=1}^k w_i \Pr_{M_i, s}^\pi[\Diamond T],$$
because at each transition $(s, a, t)$, passing $w_i' = w_i \nu_i(s, a, t) = D \cdot w_i \delta_i(s, a, t)$ multiplies the factor $D^{r-1}$ by $D$ to recover $D^r w_i \delta_i(s, a, t)$, and pruning zero-weight targets omits only zero terms. In particular, $F(s_0, u, d) = \max_{\pi \in \Sigma^D} \sum_{i=1}^k u_i N_i^\pi$.

**Space bound.** The recursion depth is at most $d \le k|S|$. At depth $d - r$, each $w_i$ satisfies $0 \le w_i \le U_{\max} D^{d - r} \le U_{\max} D^d$, requiring $O(\log U_{\max} + d \log D)$ bits. Each stack frame stores $(s, w, r, a, t)$ and a running integer sum bounded by $k U_{\max} D^d$, which uses $O(k(\log U_{\max} + d \log D) + \log(|S||A|))$ bits. Total space is $O(d \cdot k(\log U_{\max} + d \log D)) = \mathrm{poly}(|M|)$.

Finally, by Claim 2.2, non-membership in $\mathsf{MEMDP\text{-}Quant}(k\text{-env, acyclic})$ is decided in $\mathsf{NP}^{\mathsf{PSPACE}} = \mathsf{PSPACE}$ by guessing $u \in \{0, \dots, U_{\max}\}^k \setminus \{0\}$ and checking $L \cdot F(s_0, u, d) < \sum_{i=1}^k u_i A_i$. Since $\mathsf{PSPACE} = \mathsf{coPSPACE}$, $\mathsf{MEMDP\text{-}Quant}(k\text{-env, acyclic}) \in \mathsf{PSPACE}$. $\square$

---

## 3. Proposition 3: Counterexample to `Lemma \ref{lemma:hardness-epsilon}` as Stated

In `arXiv:1405.4733v2`, `quantitative.tex` L162–169 states:

> **Lemma (`lemma:hardness-epsilon`).** Given $v_1, \dots, v_n \in \mathbb{Z}^+$, and $W = \prod_{i=1}^n \frac{1}{v_i}$, let $\epsilon < \frac{1}{4}\sqrt{W}$. If there exists a strategy $\sigma$ such that for $i = 1, 2$, $p_i^\sigma = \sqrt{W} + \delta_i$ for some $\delta_1, \delta_2 \in [-\sqrt{W}, \epsilon]$, then there is a pure strategy $\pi$ such that $p_i^\pi = \sqrt{W}$ for all $i = 1, 2$.

**Proposition 3.** *The lemma is false as stated. Take $n = 2$, $v = (4, 9)$ (so $V = 36$, $W = \frac{1}{36}$, $\sqrt{W} = \frac{1}{6}$), and $\epsilon = \frac{1}{72} < \frac{1}{24} = \frac{1}{4}\sqrt{W}$. Define the behavioral strategy $\sigma$ by $\sigma(a \mid s_1) = \sigma(b \mid s_1) = \frac{1}{2}$, $\sigma(b \mid s_1 a s_2) = 1$, and $\sigma(a \mid s_1 b s_2) = 1$. Then:*
1. *$p_1^\sigma = \frac{1}{2}\cdot\frac{1}{4} + \frac{1}{2}\cdot\frac{1}{9} = \frac{13}{72} = \sqrt{W} + \frac{1}{72}$ and $p_2^\sigma = \frac{1}{2}\cdot\frac{1}{9} + \frac{1}{2}\cdot\frac{1}{4} = \frac{13}{72} = \sqrt{W} + \frac{1}{72}$, so $\delta_1 = \delta_2 = \frac{1}{72} \in [-\frac{1}{6}, \epsilon]$.*
2. *The four pure strategies yield $p_1^\pi \in \{1, \frac{1}{4}, \frac{1}{9}, \frac{1}{36}\}$, none of which equals $\sqrt{W} = \frac{1}{6}$.*

**Diagnosis & Fix.** At `quantitative.tex` L232–233, the proof argues: for $i \in N$, $w_i \le \frac{\sqrt{W}}{1 + \sqrt{W}}$, and incorrectly concludes $|w_i - \sqrt{W}| \ge \frac{\sqrt{W}}{1 + \sqrt{W}}$. In reality,
$$\sqrt{W} - w_i \ge \sqrt{W} - \frac{\sqrt{W}}{1 + \sqrt{W}} = \frac{W}{1 + \sqrt{W}}$$
(missing a factor of $\sqrt{W}$; for $v = (4, 9)$, $\frac{\sqrt{W}}{1+\sqrt{W}} = \frac{1}{7}$ while $\frac{W}{1+\sqrt{W}} = \frac{1}{42}$ and $\min |w_i - \sqrt{W}| = \frac{1}{18}$). Multiplying by $\sqrt{W}$ gives $\frac{W^{3/2}}{1 + \sqrt{W}} \le \sqrt{W}(\alpha_N + \alpha_P) \le 2\epsilon$, so the contradiction requires tightening the hypothesis to $\epsilon < \frac{W^{3/2}}{2(1 + \sqrt{W})}$ (e.g., $\epsilon < \frac{1}{4} W^{3/2}$, still polynomial-time computable; for $v = (4, 9)$, $\frac{W^{3/2}}{2(1+\sqrt{W})} = \frac{1}{504} < \frac{1}{72}$). Note that `Theorem \ref{thm:nphard}` uses $\epsilon = 0$ and `Theorem \ref{lemma:gaphard}` works unchanged once $\epsilon$ is tightened, so the main NP-hardness theorems remain valid.
