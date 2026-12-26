# Polynomial-Time Manipulation of All Positional Scoring Rules in Multi-Winner Elections under General Additive Utilities

**Target:** R. Meir, A. D. Procaccia, J. S. Rosenschein, and A. Zohar, *Complexity of Strategic Behavior in Multi-Winner Elections*, *Journal of Artificial Intelligence Research* **33** (2008), pp. 149–178, §6, p. 174 (`doi:10.1613/jair.2566`, `jair:10571`).

**Open Question (p. 174):**
> "It remains an open question which scoring rules (if any) are $\mathcal{NP}$-hard to manipulate under general utility functions."

**Outcome:** **Resolved (none, assuming $\mathrm{P} \neq \mathrm{NP}$).** For *every* positional scoring rule $\alpha = (\alpha_1, \dots, \alpha_m) \in \mathbb{Z}^m$ with $\alpha_1 \ge \alpha_2 \ge \dots \ge \alpha_m$—even when $\alpha$ is supplied as part of the input—the single-manipulator multi-winner `Manipulation` problem under any general additive utility function $u : C \to \mathbb{Z}$ and adversarial tie-breaking (Definition 3.1 and Remark 3.3 of MPRZ08) is solvable in **strongly polynomial time** $O(m^6)$ (or $O(m^5 \log m)$ with a lazy segment tree; and an optimal manipulative ballot can be constructed in polynomial time as well).

---

## 1. Problem Formulation

We are given a candidate set $C = \{1, \dots, m\}$ ($m \ge 1$), a committee size $k \in \{0, 1, \dots, m\}$, a non-increasing integer scoring vector $\alpha = (\alpha_1, \dots, \alpha_m) \in \mathbb{Z}^m$ ($\alpha_1 \ge \alpha_2 \ge \dots \ge \alpha_m$), a profile $V$ of non-manipulators inducing pre-manipulation scores $s_i \in \mathbb{Z}$ for each $i \in C$, an additive utility function $u : C \to \mathbb{Z}$, and a target utility $t \in \mathbb{Z}$.

A manipulator ballot is a bijection $\pi : C \to \{1, \dots, m\}$, yielding final scores $f_i(\pi) = s_i + \alpha_{\pi(i)}$. Under **adversarial tie-breaking** (MPRZ08, Remark 3.3, p. 152), the winning set $W_\pi \subseteq C$ of size $k$ consists of the first $k$ candidates when $C$ is ordered by ascending $(-f_i(\pi),\, u(i))$ (i.e., higher score first, with ties broken in favor of lower utility for the manipulator). The manipulator achieves utility $U(\pi) = \sum_{i \in W_\pi} u(i)$. We ask whether there exists a bijection $\pi$ with $U(\pi) \ge t$.

If $k = 0$, the answer is YES iff $0 \ge t$; if $k = m$, the answer is YES iff $\sum_{i=1}^m u(i) \ge t$. Assume $1 \le k \le m - 1$ henceforth. (Note that all arguments allow arbitrary negative or tied entries in $\alpha$, $s$, $u$, and $t$, and handle binary-encoded integers in strongly polynomial time.)

---

## 2. Cutoff and Threshold Reduction

For any bijection $\pi : C \to [m]$ and any pair $(s_0, u_0) \in \mathbb{Z}^2$, partition $C$ into:
$$I(\pi; s_0, u_0) = \{i \in C : f_i(\pi) > s_0 \;\text{ or }\; (f_i(\pi) = s_0 \land u(i) < u_0)\},$$
$$B(\pi; s_0, u_0) = \{i \in C : f_i(\pi) = s_0 \land u(i) = u_0\},$$
$$O(\pi; s_0, u_0) = C \setminus (I \cup B) = \{i \in C : f_i(\pi) < s_0 \;\text{ or }\; (f_i(\pi) = s_0 \land u(i) > u_0)\}.$$

Let $\mathcal{S} = \{s_i + \alpha_j : i, j \in [m]\}$ ($|\mathcal{S}| \le m^2$) and $\mathcal{U} = \{u(i) : i \in C\}$ ($|\mathcal{U}| \le m$).

**Lemma 1 (Exact Cutoff Characterization).** *For every bijection $\pi : C \to [m]$,*
$$U(\pi) \;=\; \max\Bigl\{\, k u_0 + \sum_{i \in I(\pi; s_0, u_0)} (u(i) - u_0) \;:\; s_0 \in \mathcal{S},\; u_0 \in \mathcal{U},\; |I(\pi; s_0, u_0)| \le k \le |I(\pi; s_0, u_0)| + |B(\pi; s_0, u_0)| \,\Bigr\}.$$

*Proof.* Order $C$ as $c_1, \dots, c_m$ by ascending $(-f_i(\pi), u(i))$, so $W_\pi = \{c_1, \dots, c_k\}$. First, taking $s_0 = f_{c_k}(\pi) \in \mathcal{S}$ and $u_0 = u(c_k) \in \mathcal{U}$, every candidate in $I$ precedes $c_k$, $c_k \in B$, and every candidate in $O$ follows $c_k$; hence $|I| < k \le |I| + |B|$, so the feasible set is nonempty.

Second, for *any* $(s_0, u_0) \in \mathcal{S} \times \mathcal{U}$ satisfying $|I| \le k \le |I| + |B|$, in the ordering $c_1, \dots, c_m$ every element of $I$ precedes every element of $B$, and every element of $B$ precedes every element of $O$. Therefore $I \subseteq W_\pi \subseteq I \cup B$, and all $k - |I|$ candidates in $W_\pi \setminus I \subseteq B$ have utility exactly $u_0$. Thus
$$U(\pi) = \sum_{i \in I} u(i) + (k - |I|) u_0 = k u_0 + \sum_{i \in I} (u(i) - u_0).$$
Every feasible pair evaluates to the exact same number $U(\pi)$. $\blacksquare$

Now fix $(s_0, u_0) \in \mathcal{S} \times \mathcal{U}$, and partition $C$ into
$$C_0 = \{i \in C : u(i) = u_0\}, \qquad C_{\neq} = \{i \in C : u(i) \neq u_0\},$$
with $c_0 = |C_0|$ and $c_{\neq} = |C_{\neq}|$ ($c_0 + c_{\neq} = m$). For each $i \in C$, define thresholds $d_i, e_i \in \{0, 1, \dots, m\}$ (with convention $\max \emptyset = 0$):
- If $u(i) > u_0$: $d_i = e_i = \max\{j \in [m] : s_i + \alpha_j > s_0\}$.
- If $u(i) < u_0$: $d_i = e_i = \max\{j \in [m] : s_i + \alpha_j \ge s_0\}$.
- If $u(i) = u_0$: $d_i = \max\{j \in [m] : s_i + \alpha_j > s_0\}$ and $e_i = \max\{j \in [m] : s_i + \alpha_j \ge s_0\}$.

Since $\alpha_1 \ge \alpha_2 \ge \dots \ge \alpha_m$, we have $0 \le d_i \le e_i \le m$ for all $i \in C$ (with $d_i = e_i$ for all $i \in C_{\neq}$), and for every bijection $\pi : C \to [m]$:
$$i \in I(\pi; s_0, u_0) \iff \pi(i) \le d_i, \qquad i \in I(\pi; s_0, u_0) \cup B(\pi; s_0, u_0) \iff \pi(i) \le e_i.$$
Setting $S_1(\pi) = \{i \in C_{\neq} : \pi(i) \le d_i\}$, $A_0(\pi) = |\{i \in C_0 : \pi(i) \le d_i\}|$, and $U_0(\pi) = |\{i \in C_0 : \pi(i) \le e_i\}|$, Lemma 1 says that maximizing $U(\pi)$ reduces to maximizing, over all $(s_0, u_0) \in \mathcal{S} \times \mathcal{U}$, all $r_1 \in \{0, \dots, c_{\neq}\}$, and all subsets $S_1 \subseteq C_{\neq}$ of size $r_1$ that are **$(s_0, u_0)$-feasible** (meaning there exists a bijection $\pi : C \to [m]$ with $S_1(\pi) = S_1$ and $r_1 + A_0(\pi) \le k \le r_1 + U_0(\pi)$), the linear objective
$$k u_0 + \sum_{i \in S_1} (u(i) - u_0).$$

---

## 3. Discrete Intermediate Value Theorem for $C_0$

**Lemma 2 (No-Gap Property).** *Let $R \subseteq [m]$ have size $c_0 = |C_0|$, and let $t_0 \in \mathbb{Z}$. For any bijection $\sigma : C_0 \to R$, write $A_0(\sigma) = |\{i \in C_0 : \sigma(i) \le d_i\}|$ and $U_0(\sigma) = |\{i \in C_0 : \sigma(i) \le e_i\}|$. Then there exists a bijection $\sigma : C_0 \to R$ with $A_0(\sigma) \le t_0 \le U_0(\sigma)$ if and only if*
$$\min_{\sigma} A_0(\sigma) \le t_0 \qquad \text{and} \qquad \max_{\sigma} U_0(\sigma) \ge t_0.$$

*Proof.* The ($\Rightarrow$) direction is immediate. If $c_0 = 0$, the empty bijection has $A_0 = U_0 = 0$, so both sides state $t_0 = 0$.

Assume $c_0 \ge 1$, and pick bijections $\sigma_1, \sigma_2 : C_0 \to R$ with $A_0(\sigma_1) \le t_0 \le U_0(\sigma_2)$. If $U_0(\sigma_1) \ge t_0$, then $\sigma_1$ works. Otherwise $A_0(\sigma_1) \le U_0(\sigma_1) < t_0$ (using $d_i \le e_i$). Since transpositions generate the symmetric group, there is a finite sequence of bijections $\sigma_1 = \tau_0, \tau_1, \dots, \tau_\ell = \sigma_2$ such that each $\tau_{s+1}$ is obtained from $\tau_s$ by swapping the images of two distinct elements $i, i' \in C_0$.

We claim that for *any* function $h : C_0 \to \{0, \dots, m\}$, the quantity $H(\sigma) = |\{x \in C_0 : \sigma(x) \le h(x)\}|$ changes by at most $1$ under any single transposition swapping $i$ and $i'$. Put $r = \tau_s(i)$ and $r' = \tau_s(i')$; without loss of generality assume $h(i) \le h(i')$ and $r < r'$. Set
$$a = \mathbf{1}[r \le h(i)], \quad b = \mathbf{1}[r' \le h(i')], \quad a' = \mathbf{1}[r' \le h(i)], \quad b' = \mathbf{1}[r \le h(i')].$$
Since $r < r'$ and $h(i) \le h(i')$, we have $0 \le a' \le a \le b' \le 1$ and $0 \le a' \le b \le b' \le 1$. Thus:
- if $a + b = 0$, then $a' = 0$ and $b' \le 1$, so $(a' + b') - (a + b) \in \{0, 1\}$;
- if $a + b = 1$, then $a', b' \in \{0, 1\}$, so $(a' + b') - (a + b) \in \{-1, 0, 1\}$;
- if $a + b = 2$, then $b' = 1$ and $a' \ge 0$, so $(a' + b') - (a + b) \in \{-1, 0\}$.

Hence $|H(\tau_{s+1}) - H(\tau_s)| \le 1$. Applying this to $h = d$ and $h = e$ gives $|A_0(\tau_{s+1}) - A_0(\tau_s)| \le 1$ and $|U_0(\tau_{s+1}) - U_0(\tau_s)| \le 1$.

Now let $s^*$ be the smallest index with $U_0(\tau_{s^*}) \ge t_0$. Since $U_0(\tau_0) < t_0$, we have $s^* \ge 1$ and $A_0(\tau_{s^* - 1}) \le U_0(\tau_{s^* - 1}) \le t_0 - 1$. Therefore $A_0(\tau_{s^*}) \le A_0(\tau_{s^* - 1}) + 1 \le t_0 \le U_0(\tau_{s^*})$. $\blacksquare$

---

## 4. Exact Hall Characterization and Chain Reduction

Fix $(s_0, u_0) \in \mathcal{S} \times \mathcal{U}$, a cardinality $r_1 \in \{0, \dots, c_{\neq}\}$, and a subset $S_1 \subseteq C_{\neq}$ of size $r_1$. Write $T_1 = C_{\neq} \setminus S_1$. For each $t \in \{0, 1, \dots, m\}$, define:
$$s_1^{\le}(t) = |\{i \in S_1 : d_i \le t\}|, \qquad s_1^{<}(t) = |\{i \in S_1 : d_i < t\}|, \qquad t_1^{\ge}(t) = |\{i \in T_1 : d_i \ge t\}|,$$
$$c_{\neq}^{\ge}(t) = |\{i \in C_{\neq} : d_i \ge t\}|, \qquad p_0^{\ge}(t) = |\{i \in C_0 : d_i \ge t\}|, \qquad q_0^{\le}(t) = |\{i \in C_0 : e_i \le t\}|.$$
Note that $t_1^{\ge}(t) = c_{\neq}^{\ge}(t) - (r_1 - s_1^{<}(t))$. For each $t \in \{0, 1, \dots, m\}$, define:
$$L_t = \max\bigl(0,\; q_0^{\le}(t) - c_0 + k - r_1,\; c_0 - (m - t) + t_1^{\ge}(t)\bigr),$$
$$U_t = \min\bigl(c_0,\; t - s_1^{\le}(t),\; c_0 - p_0^{\ge}(t) + k - r_1\bigr).$$

**Lemma 3 (Hall Characterization via Prefix Counts).** *A subset $S_1 \subseteq C_{\neq}$ of size $r_1$ is $(s_0, u_0)$-feasible if and only if there exist integers $y_0, y_1, \dots, y_m$ such that $y_0 = 0$, $y_m = c_0$, $y_t - y_{t-1} \in \{0, 1\}$ for all $t \in [m]$, and $L_t \le y_t \le U_t$ for all $t \in \{0, 1, \dots, m\}$.*

*Proof.* Sequences $(y_0, \dots, y_m)$ with $y_0 = 0$, $y_m = c_0$, and $y_t - y_{t-1} \in \{0, 1\}$ are in bijection with subsets $R \subseteq [m]$ of size $c_0$ via $y_t = |R \cap [1, t]|$ (so $|R \cap [t + 1, m]| = c_0 - y_t$). Let $Q = [m] \setminus R$ (size $c_{\neq}$). Given $R$, a bijection $\pi : C \to [m]$ with $\pi(C_0) = R$, $S_1(\pi) = S_1$, and $A_0(\pi) \le k - r_1 \le U_0(\pi)$ exists iff both (A) and (B) hold:

**(A) Matching $C_{\neq}$ to $Q$:** There is a bijection $\rho : C_{\neq} \to Q$ sending each $i \in S_1$ to $Q \cap [1, d_i]$ and each $i \in T_1$ to $Q \cap [d_i + 1, m]$. By Hall's Marriage Theorem, this holds iff $|N(X)| \ge |X|$ for every $X = X_S \cup X_T$ ($X_S \subseteq S_1$, $X_T \subseteq T_1$).
- If $X_S \neq \emptyset$ and $X_T \neq \emptyset$, let $a = \max_{i \in X_S} d_i$ and $b = \min_{i \in X_T} d_i$. Then $N(X) = Q \cap ([1, a] \cup [b + 1, m])$. Whenever $a \ge b$, $[1, a] \cup [b + 1, m] = [1, m]$, so $|N(X)| = |Q| = c_{\neq} \ge |X|$ automatically. Whenever $a < b$, $[1, a]$ and $[b + 1, m]$ are disjoint, so $|N(X)| = |Q \cap [1, a]| + |Q \cap [b + 1, m]|$.
- Hence Hall's condition is equivalent to the two families of bounds (which also cover $X_S = \emptyset$ and $X_T = \emptyset$, and edge cases $a = 0$ and $b = m$):
  1. $s_1^{\le}(t) \le |Q \cap [1, t]| = t - y_t \iff y_t \le t - s_1^{\le}(t)$ for all $t \in \{0, \dots, m\}$;
  2. $t_1^{\ge}(t) \le |Q \cap [t + 1, m]| = (m - t) - (c_0 - y_t) \iff y_t \ge c_0 - (m - t) + t_1^{\ge}(t)$ for all $t \in \{0, \dots, m\}$.

**(B) Matching $C_0$ to $R$ with $A_0 \le k - r_1 \le U_0$:** By Lemma 2, this holds iff $\min_\sigma A_0(\sigma) \le k - r_1$ and $\max_\sigma U_0(\sigma) \ge k - r_1$.
1. $\min_\sigma A_0(\sigma) \le k - r_1$ holds iff the bipartite graph between $C_0$ and $R$ with edges $\{i, r\}$ for $r > d_i$ has a matching of size at least $c_0 - (k - r_1)$. By Hall's defect theorem, this holds iff $|X| - |N^+(X)| \le k - r_1$ for all $X \subseteq C_0$. For nonempty $X$, setting $t = \min_{i \in X} d_i \in \{0, \dots, m\}$ gives $N^+(X) = R \cap [t + 1, m]$ (size $c_0 - y_t$) and $X \subseteq \{i \in C_0 : d_i \ge t\}$ (size $p_0^{\ge}(t)$). Thus this holds iff
   $$p_0^{\ge}(t) - (c_0 - y_t) \le k - r_1 \iff y_t \le c_0 - p_0^{\ge}(t) + k - r_1 \qquad (\forall t \in \{0, \dots, m\}).$$
   (For $X = \emptyset$, the condition is $0 \le k - r_1$, which is already implied at $t = 0$ since $y_0 = 0$ and $p_0^{\ge}(0) = c_0$.)
2. $\max_\sigma U_0(\sigma) \ge k - r_1$ holds iff the bipartite graph between $C_0$ and $R$ with edges $\{i, r\}$ for $r \le e_i$ has a matching of size at least $k - r_1$. By Hall's defect theorem, this holds iff $|X| - |N^-(X)| \le c_0 - (k - r_1)$ for all $X \subseteq C_0$. For nonempty $X$, setting $t = \max_{i \in X} e_i \in \{0, \dots, m\}$ gives $N^-(X) = R \cap [1, t]$ (size $y_t$) and $X \subseteq \{i \in C_0 : e_i \le t\}$ (size $q_0^{\le}(t)$). Thus this holds iff
   $$q_0^{\le}(t) - y_t \le c_0 - (k - r_1) \iff y_t \ge q_0^{\le}(t) - c_0 + k - r_1 \qquad (\forall t \in \{0, \dots, m\}).$$
   (For $X = \emptyset$, the condition is $k - r_1 \le c_0$, which is already implied at $t = m$ since $y_m = c_0$ and $q_0^{\le}(m) = c_0$.)

Combining (A1), (A2), (B1), (B2) with $0 \le y_t \le c_0$ yields precisely $L_t \le y_t \le U_t$ for all $t \in \{0, \dots, m\}$. $\blacksquare$

**Lemma 4 (Lipschitz Sequence Criterion).** *Let $L_t, U_t \in \mathbb{Z}$ for $t \in \{0, \dots, m\}$, and define tightened bounds $\bar{L}_0 = \max(L_0, 0)$, $\bar{U}_0 = \min(U_0, 0)$, $\bar{L}_m = \max(L_m, c_0)$, $\bar{U}_m = \min(U_m, c_0)$, and $\bar{L}_t = L_t$, $\bar{U}_t = U_t$ for $1 \le t \le m - 1$. There exist integers $y_0, \dots, y_m$ with $y_0 = 0$, $y_m = c_0$, $y_t - y_{t-1} \in \{0, 1\}$, and $L_t \le y_t \le U_t$ if and only if for all $0 \le a \le b \le m$,*
$$\bar{L}_a \le \bar{U}_b \qquad \text{and} \qquad \bar{L}_b \le \bar{U}_a + (b - a). \tag{$\star$}$$

*Proof.* ($\Rightarrow$) Since $0 \le y_b - y_a \le b - a$ and $\bar{L}_t \le y_t \le \bar{U}_t$, we get $\bar{L}_a \le y_a \le y_b \le \bar{U}_b$ and $\bar{L}_b \le y_b \le y_a + (b - a) \le \bar{U}_a + (b - a)$.

($\Leftarrow$) For each $t \in \{0, \dots, m\}$, set
$$y_t = \max\Bigl(\max_{0 \le a \le t} \bar{L}_a,\;\; \max_{t \le b \le m} \bigl(\bar{L}_b - (b - t)\bigr)\Bigr).$$
We verify all four properties:
1. $L_t \le \bar{L}_t \le y_t$ (taking $a = t$), and $y_t \le \bar{U}_t \le U_t$ (by $(\star)$: $\bar{L}_a \le \bar{U}_t$ for $a \le t$, and $\bar{L}_b - (b - t) \le \bar{U}_t$ for $b \ge t$).
2. $0 = \bar{L}_0 \le y_0 \le \bar{U}_0 \le 0$ (note $\bar{L}_0 \le \bar{U}_0$ implies $\bar{L}_0 = \bar{U}_0 = 0$), so $y_0 = 0$; similarly $y_m = c_0$.
3. For $t \ge 1$, every term $\bar{L}_a$ with $a \le t - 1$ appears in $y_t$, and every term $\bar{L}_b - (b - (t - 1))$ with $b \ge t$ is strictly smaller than $\bar{L}_b - (b - t)$ in $y_t$ (while $b = t - 1$ equals $\bar{L}_{t-1}$, which appears in $a = t - 1 \le t$). Hence $y_t \ge y_{t-1}$.
4. For $t \ge 1$, every term $\bar{L}_a$ with $a \le t - 1$ satisfies $\bar{L}_a \le y_{t-1} < y_{t-1} + 1$; and every term $\bar{L}_b - (b - t)$ with $b \ge t$ (including $a = t$, which equals $\bar{L}_t - (t - t)$) equals $(\bar{L}_b - (b - (t - 1))) + 1 \le y_{t-1} + 1$. Hence $y_t - y_{t-1} \le 1$. $\blacksquare$

**Corollary (Single-Chain Reduction).** *Fix $(s_0, u_0)$ and $r_1 \in \{0, \dots, c_{\neq}\}$, and write $\mathcal{F}_{r_1}$ for the set of $(s_0, u_0)$-feasible subsets $S_1 \subseteq C_{\neq}$ of size $r_1$. Order $C_{\neq}$ by non-decreasing $d_i$ as $i_1, \dots, i_{c_{\neq}}$, and write $E_q = \{i_1, \dots, i_q\}$ ($E_0 = \emptyset$). Then there exist a Boolean flag $\mathrm{ok}(s_0, u_0, r_1)$ and non-decreasing integers $\beta_0 \le \beta_1 \le \dots \le \beta_{c_{\neq}} \le r_1$ (computable in $O(m^2)$ time, independent of $S_1$) such that:*
- *if $\mathrm{ok}$ is false or $\beta_q < \max(0, r_1 - (c_{\neq} - q))$ for some $q$, then $\mathcal{F}_{r_1} = \emptyset$;*
- *otherwise,*
$$\mathcal{F}_{r_1} \;=\; \Bigl\{S_1 \subseteq C_{\neq} : |S_1| = r_1 \;\text{ and }\; \forall q \in \{0, \dots, c_{\neq}\},\; |S_1 \cap E_q| \le \beta_q\Bigr\}.$$

*Proof.* Write the three arguments of $L_t$ as $\ell_1 = 0$, $\ell_2(t) = q_0^{\le}(t) - c_0 + k - r_1$, $\ell_3(t) = c_0 - m + t + t_1^{\ge}(t)$, and the three arguments of $U_t$ as $u_1 = c_0$, $u_2(t) = t - s_1^{\le}(t)$, $u_3(t) = c_0 - p_0^{\ge}(t) + k - r_1$. Expand $(\star)$ for all $0 \le a \le b \le m$ across all pairs $(\ell_\mu, u_\nu)$ plus the clamping bounds $\bar{L}_0 = \bar{U}_0 = 0$, $\bar{L}_m = \bar{U}_m = c_0$:
1. **Constant bounds (no dependence on $S_1$):** $\ell_2(t) \le c_0$, $\ell_2(t) \le t$, $0 \le u_3(t)$, $c_0 - u_3(t) \le m - t$ for all $t \in \{0, \dots, m\}$.
2. **Tautological bounds (always satisfied):**
   - $\ell_1 \le u_1$ ($0 \le c_0$);
   - $\ell_2(a) \le u_3(b)$ and $\ell_2(b) \le u_3(a) + (b - a)$ (cancel $k - r_1$: reduce to $q_0^{\le}(a) + p_0^{\ge}(b) \le 2 c_0$ and $q_0^{\le}(b) + p_0^{\ge}(a) \le 2 c_0 + (b - a)$, true since $q_0^{\le}, p_0^{\ge} \le c_0$);
   - $\ell_3(a) \le u_2(b)$ and $\ell_3(b) \le u_2(a) + (b - a)$ (cancel $c_0 - m = -c_{\neq}$: reduce to $t_1^{\ge}(a) + s_1^{\le}(b) \le c_{\neq} + (b - a)$ and $t_1^{\ge}(b) + s_1^{\le}(a) \le c_{\neq}$, both true because $T_1$ and $S_1$ are disjoint subsets of $C_{\neq}$!);
   - $\ell_3(t) \le t$ and $c_0 \le u_2(t) + (m - t)$ (reduce to $t_1^{\ge}(t) \le c_{\neq}$ and $s_1^{\le}(t) \le c_{\neq}$, always true).
3. **Single-prefix upper bounds on $S_1$** (substituting $t_1^{\ge}(t) = c_{\neq}^{\ge}(t) - r_1 + s_1^{<}(t)$):
   - from $\ell_1 \le u_2(t)$: $s_1^{\le}(t) \le t$;
   - from $\ell_3(t) \le u_1$: $s_1^{<}(t) \le r_1 + m - t - c_{\neq}^{\ge}(t)$;
   - from $\ell_2(a) \le u_2(b)$ and $\ell_2(b) \le u_2(a) + (b - a)$ ($0 \le a \le b \le m$):
     $$s_1^{\le}(b) \le b + c_0 - q_0^{\le}(a) + r_1 - k, \qquad s_1^{\le}(a) \le b + c_0 - q_0^{\le}(b) + r_1 - k;$$
   - from $\ell_3(a) \le u_3(b)$ and $\ell_3(b) \le u_3(a) + (b - a)$ ($0 \le a \le b \le m$):
     $$s_1^{<}(a) \le k + m - a - c_{\neq}^{\ge}(a) - p_0^{\ge}(b), \qquad s_1^{<}(b) \le k + m - a - c_{\neq}^{\ge}(b) - p_0^{\ge}(a).$$
   *(All remaining bounds $\ell_1 \le u_2(b)$, $\ell_1 \le u_2(a)+(b-a)$, $\ell_3(b) \le u_1+(b-a)$ are strictly weaker than the $a = b$ cases above.)*

Because $C_{\neq}$ is sorted by non-decreasing $d_i$, every set $\{i \in C_{\neq} : d_i \le t\}$ and every set $\{i \in C_{\neq} : d_i < t\}$ equals a prefix $E_q$ ($q \in \{0, \dots, c_{\neq}\}$). Initialize $\beta_q = r_1$ for all $q$, take the minimum with every bound in (3) targeting $E_q$, and propagate $\beta_q \leftarrow \min(\beta_q, \beta_{q+1})$ from $q = c_{\neq} - 1$ down to $0$ (valid since $|S_1 \cap E_q| \le |S_1 \cap E_{q+1}|$).

Finally, note that if $\beta_q < \max(0, r_1 - (c_{\neq} - q))$ for some $q$, then no subset $S_1 \subseteq C_{\neq}$ of size $r_1$ can satisfy $|S_1 \cap E_q| \le \beta_q$ (since $|S_1 \cap E_q| = r_1 - |S_1 \setminus E_q| \ge r_1 - (c_{\neq} - q)$). $\blacksquare$

---

## 5. Chain Matroid Greedy and Main Theorem

**Lemma 5 (Chain Matroid Optimization).** *Let $E = \{i_1, \dots, i_c\}$ with $E_q = \{i_1, \dots, i_q\}$, let $w_i \in \mathbb{Z}$ for $i \in E$, let $r \in \{0, \dots, c\}$, and let $\beta_0 \le \beta_1 \le \dots \le \beta_c = r$ be integers satisfying $\beta_q \ge \max(0, r - (c - q))$ for all $q \in \{0, \dots, c\}$. Then:*
1. *$\mathcal{I} = \{S \subseteq E : \forall q \in \{0, \dots, c\},\; |S \cap E_q| \le \beta_q\}$ is a matroid on $E$ of rank $r$, whose bases are precisely $\mathcal{F}_r = \{S \in \mathcal{I} : |S| = r\}$.*
2. *Sorting $E$ in non-increasing order of $w_i$ and greedily adding each element $i$ that preserves membership in $\mathcal{I}$ produces a basis $S^* \in \mathcal{F}_r$ maximizing $\sum_{i \in S} w_i$.*

*Proof.* (1) $\emptyset \in \mathcal{I}$ since $\beta_q \ge 0$, and $\mathcal{I}$ is clearly downward closed. For the exchange axiom, let $A, B \in \mathcal{I}$ with $|A| < |B|$. Extend the notation with $E_{-1} = \emptyset$ and $\beta_{-1} = 0$ (noting $|A \cap E_{-1}| = 0 = \beta_{-1}$), and let $q_0 \in \{-1, 0, \dots, c\}$ be the largest index such that $|A \cap E_{q_0}| = \beta_{q_0}$. Since $|A \cap E_c| = |A| < |B| \le \beta_c$, we have $q_0 < c$. Also $|B \cap E_{q_0}| \le \beta_{q_0} = |A \cap E_{q_0}|$, so $|B \setminus E_{q_0}| = |B| - |B \cap E_{q_0}| > |A| - |A \cap E_{q_0}| = |A \setminus E_{q_0}|$. Hence there exists $x = i_p \in (B \setminus A) \setminus E_{q_0}$ (so $p > \max(0, q_0)$). For $q < p$, $|(A \cup \{x\}) \cap E_q| = |A \cap E_q| \le \beta_q$; for $q \ge p > q_0$, maximality of $q_0$ yields $|A \cap E_q| < \beta_q$, so $|(A \cup \{x\}) \cap E_q| = |A \cap E_q| + 1 \le \beta_q$. Thus $A \cup \{x\} \in \mathcal{I}$.

Since $|S| = |S \cap E_c| \le \beta_c = r$ for all $S \in \mathcal{I}$, the rank is at most $r$. Conversely, the suffix $S_0 = \{i_{c - r + 1}, \dots, i_c\}$ has size $r$ and satisfies $|S_0 \cap E_q| = \max(0, q - (c - r)) = \max(0, r - (c - q)) \le \beta_q$ for all $q \in \{0, \dots, c\}$, so $S_0 \in \mathcal{I}$ and the rank is exactly $r$.

(2) Put $W = 1 + \max_{i \in E} |w_i| > 0$ and $w'_i = w_i + W > 0$ (if $c = 0$, $S^* = \emptyset$ trivially). By the Rado–Edmonds matroid greedy theorem, iterating through $E$ in non-increasing order of $w'_i$ (which equals non-increasing order of $w_i$) and adding every element preserving independence yields a basis $S^* \in \mathcal{F}_r$ maximizing $\sum_{i \in S} w'_i = r W + \sum_{i \in S} w_i$, hence maximizing $\sum_{i \in S} w_i$. $\blacksquare$

**Theorem 1.** *For every positional scoring rule $\alpha = (\alpha_1, \dots, \alpha_m) \in \mathbb{Z}^m$ ($\alpha_1 \ge \dots \ge \alpha_m$)—even when $\alpha$ is given as part of the input—the single-manipulator multi-winner `Manipulation` problem under any general additive utility function $u : C \to \mathbb{Z}$ and adversarial tie-breaking is solvable in strongly polynomial time $O(m^6)$, or $O(m^5 \log m)$ using a lazy segment tree (after computing the pre-manipulation scores $s_1, \dots, s_m$ from $V$).*

*Proof.* Handle $k = 0$ and $k = m$ in $O(m)$ time, and pre-sort $C$ once by non-increasing $u(i)$ in $O(m \log m)$ time. For $1 \le k \le m - 1$, iterate over all $(s_0, u_0) \in \mathcal{S} \times \mathcal{U}$ ($O(m^3)$ pairs) and all $r_1 \in \{0, \dots, c_{\neq}\}$ ($O(m)$ values), giving $O(m^4)$ iterations. In each iteration:
1. Form the constant checks and prefix upper bounds $\beta_0, \dots, \beta_{c_{\neq}}$ from the Corollary to Lemma 4. (All $O(m^2)$ pairwise bounds in part (3) compute in $O(m)$ total time per iteration via running minima/maxima: $\min_{0 \le a \le b} (-q_0^{\le}(a))$, $\min_{b \le c \le m} (c - q_0^{\le}(c))$, $\min_{a \le b \le m} (-p_0^{\ge}(b))$, and $\min_{0 \le a \le b} (-a - p_0^{\ge}(a))$!)
2. If feasible, run Lemma 5's greedy algorithm with weights $w_i = u(i) - u_0$ (scanning the pre-sorted order of $C_{\neq}$ and maintaining slack values $\mathrm{slack}[q] = \beta_q - |S \cap E_q|$ in $O(m)$ per element for $O(m^2)$ per iteration, or in $O(\log m)$ per element via a lazy range-add/range-min segment tree querying $\min_{q \ge p} \mathrm{slack}[q] \ge 1$ and adding $-1$ on $[p, c_{\neq}]$ for $O(m \log m)$ per iteration) to obtain the maximum value $v(s_0, u_0, r_1) = k u_0 + \sum_{i \in S_1^*} (u(i) - u_0)$ over all $(s_0, u_0)$-feasible $S_1 \subseteq C_{\neq}$ of size $r_1$.

By Lemmas 1–5, the maximum of $v(s_0, u_0, r_1)$ over all feasible triples equals $\max_\pi U(\pi)$. Accept iff this maximum is at least $t$. Total time is $O(m^4 \cdot m^2) = O(m^6)$ with a simple array for step 2, or $O(m^4 \cdot m \log m) = O(m^5 \log m)$ with a lazy segment tree (all strongly polynomial, with only addition, subtraction, and comparison on the input integers!). $\blacksquare$

*(Constructive ballot recovery: given an optimal triple $(s_0, u_0, r_1)$ and greedy subset $S_1^*$, construct $y_0, \dots, y_m$ by the explicit formula in Lemma 4, set $R = \{t \in [m] : y_t > y_{t-1}\}$ and $Q = [m] \setminus R$, find $\rho : C_{\neq} \to Q$ by bipartite matching, find $\sigma_1$ minimizing $A_0$ and $\sigma_2$ maximizing $U_0$ by maximum bipartite matching, and walk by at most $c_0$ transpositions from $\sigma_1$ to $\sigma_2$ stopping at the first $\sigma$ with $U_0(\sigma) \ge k - r_1$ as in Lemma 2. Combining $\rho$ and $\sigma$ gives an optimal ballot $\pi^*$ in polynomial time.)*

*(Remark on optimistic tie-breaking: the exact same algorithm solves optimistic tie-breaking in strongly polynomial time by reversing the tie-break order on $u(i)$—i.e., replacing $u(i) < u_0$ with $u(i) > u_0$ and $u(i) > u_0$ with $u(i) < u_0$ in the definitions of $I, O, d_i, e_i$.)*
