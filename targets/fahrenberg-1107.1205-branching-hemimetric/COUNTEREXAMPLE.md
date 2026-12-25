# Disproof: The Determinacy Assumption for Branching Distance Cannot Be Lifted (in $\mathrm{ZFC}$)

**Target:** Open question in U. Fahrenberg, C. Thrane, and K. G. Larsen, *Distances for Weighted Transition Systems: Games and Properties*, *QAPL 2011*, *EPTCS* **57**, pp. 134–147, 2011 (`arXiv:1107.1205v1`, `doi:10.4204/EPTCS.57.10`, `linearbranching-qaplfinal.tex:558–566`).

**Question:** In Proposition~\ref{prop:hemi} (*"Linear distance $d_L$ is a hemimetric on $S$, and if the simulation game is determined, so is $d_B$"*), the authors write:
> *"For branching distance, we have to assume in the proof below that the simulation game is **determined**; currently we do not know whether this assumption can be lifted."*

**Answer:** **NO (disproved unconditionally in $\mathrm{ZFC}$).** There exists a **3-state, 6-edge** finite non-blocking $\mathbb{K}$-weighted transition system $A = (S, T)$ over $|\mathbb{K}| = 6$ and a $\{0, 1\}$-valued hemimetric $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$ for which the branching distance $d_B(s, t) = v(s, t) = \sup_{\theta_1 \in \Theta_1} \inf_{\theta_2 \in \Theta_2} u(\theta_1, \theta_2)$ violates the triangle inequality:
$$d_B(s_1, s_2) = 0, \qquad d_B(s_2, s_3) = 0, \qquad d_B(s_1, s_3) = 1 > 0 + 0 = d_B(s_1, s_2) + d_B(s_2, s_3).$$

---

## 1. Exact Definitions (from `linearbranching-qaplfinal.tex`)

- **Weighted transition system (`lines 204–207, 223–232`):** $\mathbb{K}$ is any finite or infinite set; $A = (S, T)$ with $T \subseteq S \times \mathbb{K} \times S$ is non-blocking (every $s \in S$ has at least one outgoing transition).
- **Hemimetric / trace distance (`lines 254–257, 289–294`):** A function $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$ satisfying $d_T(\sigma, \sigma) = 0$ for all $\sigma$ and $d_T(\sigma, \tau) + d_T(\tau, \rho) \ge d_T(\sigma, \rho)$ for all $\sigma, \tau, \rho$. No continuity, measurability, or Borel hypothesis is imposed on $d_T$.
- **Simulation game (`lines 422–483`):** Starting from $(\pi_1^0, \pi_2^0) = (s, t)$ (length $0$, zero transitions), each round $j \ge 1$ updates
  $$\mathrm{Round}_{(\theta_1,\theta_2)}(\pi_1, \pi_2) = \bigl(\pi_1 \cdot \theta_1(\pi_1, \pi_2),\; \pi_2 \cdot \theta_2(\pi_1 \cdot \theta_1(\pi_1, \pi_2),\, \pi_2)\bigr),$$
  so in round $j$, Player 1 appends transition $u_{j-1}$ knowing $(\pi_1^{j-1}, \pi_2^{j-1})$ and Player 2 then appends transition $v_{j-1}$ knowing $(\pi_1^{j-1} \cdot u_{j-1}, \pi_2^{j-1})$. Payoff is $u(\theta_1, \theta_2) = d_T(\mathrm{tr}(\pi_1(\theta_1,\theta_2)),\, \mathrm{tr}(\pi_2(\theta_1,\theta_2)))$, and branching distance (`lines 481–483, 549–550`) is the lower value
  $$d_B(s, t) := v(s, t) = \sup_{\theta_1 \in \Theta_1} \inf_{\theta_2 \in \Theta_2} u(\theta_1, \theta_2).$$
  The upper value is $\bar{v}(s, t) := \inf_{\theta_2 \in \Theta_2} \sup_{\theta_1 \in \Theta_1} u(\theta_1, \theta_2)$.

---

## 2. Self-Contained Gale–Stewart Non-Determined Set (in $\mathrm{ZFC}$)

For $\alpha = (\alpha_0, \alpha_1, \ldots)$ and $\beta = (\beta_0, \beta_1, \ldots)$ in $\{0, 1\}^\omega$, define the interleaving
$$\alpha \oplus \beta := (\alpha_0, \beta_0, \alpha_1, \beta_1, \alpha_2, \beta_2, \ldots) \in \{0, 1\}^\omega,$$
and the shift $\mathrm{sh}(\alpha) := (\alpha_1, \alpha_2, \alpha_3, \ldots) \in \{0, 1\}^\omega$.

In the standard infinite binary game $G(W)$ for a set $W \subseteq \{0, 1\}^\omega$, Player I and Player II alternately choose bits $a_0, b_0, a_1, b_1, \ldots \in \{0, 1\}$ (Player I chooses $a_k$ as a function of $(a_0, b_0, \ldots, a_{k-1}, b_{k-1})$; Player II chooses $b_k$ as a function of $(a_0, b_0, \ldots, a_{k-1}, b_{k-1}, a_k)$). Player I wins iff $a \oplus b \in W$; Player II wins iff $a \oplus b \notin W$.

### Lemma 1 (Gale–Stewart, 1953)
In $\mathrm{ZFC}$, there exists a set $W \subseteq \{0, 1\}^\omega$ such that neither Player I nor Player II has a winning strategy in $G(W)$.

*Proof.* Let $\mathfrak{c} = 2^{\aleph_0} = |\{0, 1\}^\omega|$. The set $\{0, 1\}^{<\omega}$ of finite binary histories is countable, so there are $2^{\aleph_0} = \mathfrak{c}$ strategies for each player; enumerate all Player I strategies as $(\sigma_\xi)_{\xi < \mathfrak{c}}$ and all Player II strategies as $(\tau_\xi)_{\xi < \mathfrak{c}}$ (using the Well-Ordering Theorem). For any Player I strategy $\sigma$, distinct sequences $b \in \{0, 1\}^\omega$ of Player II moves yield distinct plays $\sigma * b \in \{0, 1\}^\omega$ (since the odd coordinates recover $b$), so $|\{\sigma * b : b \in \{0,1\}^\omega\}| = \mathfrak{c}$. Symmetrically, $|\{a * \tau : a \in \{0,1\}^\omega\}| = \mathfrak{c}$ for every Player II strategy $\tau$.

Construct disjoint families $(w_\xi)_{\xi < \mathfrak{c}}$ and $(v_\xi)_{\xi < \mathfrak{c}}$ in $\{0, 1\}^\omega$ by transfinite recursion on $\xi < \mathfrak{c}$: since $|\{w_\zeta : \zeta < \xi\} \cup \{v_\zeta : \zeta < \xi\}| \le 2|\xi| < \mathfrak{c}$, pick
$$w_\xi \in \{a * \tau_\xi : a \in \{0, 1\}^\omega\} \setminus \{v_\zeta : \zeta < \xi\},$$
and then pick
$$v_\xi \in \{\sigma_\xi * b : b \in \{0, 1\}^\omega\} \setminus \bigl(\{w_\zeta : \zeta \le \xi\} \cup \{v_\zeta : \zeta < \xi\}\bigr).$$
Set $W := \{w_\xi : \xi < \mathfrak{c}\}$. By construction $W \cap \{v_\xi : \xi < \mathfrak{c}\} = \emptyset$. For every Player I strategy $\sigma_\xi$, the play $v_\xi$ is consistent with $\sigma_\xi$ and $v_\xi \notin W$, so $\sigma_\xi$ is not winning for Player I. For every Player II strategy $\tau_\xi$, the play $w_\xi$ is consistent with $\tau_\xi$ and $w_\xi \in W$, so $\tau_\xi$ is not winning for Player II. $\square$

---

## 3. Counterexample: 3-State, 6-Edge WTS and $\{0, 1\}$-Valued Hemimetric

Fix a non-determined set $W \subseteq \{0, 1\}^\omega$ from Lemma 1. Define:
- Weight alphabet (size $6$): $\mathbb{K} := \{1, 2, 3\} \times \{0, 1\}$.
- Finite non-blocking WTS $A := (S, T)$ with $3$ states and $6$ self-loops:
  $$S := \{s_1, s_2, s_3\}, \qquad T := \bigl\{(s_i, (i, b), s_i) \mid i \in \{1, 2, 3\},\; b \in \{0, 1\}\bigr\}.$$
  Every trace from $s_i$ has the form $\langle i, x \rangle := ((i, x_0), (i, x_1), (i, x_2), \ldots)$ for a unique bit-stream $x \in \{0, 1\}^\omega$, and the sets $\mathrm{Tr}(s_1), \mathrm{Tr}(s_2), \mathrm{Tr}(s_3)$ are pairwise disjoint.

Define $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$ by:
$$d_T(\sigma, \tau) := \begin{cases}
0 & \text{if } \sigma = \tau, \\
1 & \text{if } \sigma = \langle 1, x \rangle,\; \tau = \langle 2, y \rangle,\; \text{and } \mathrm{sh}(x) \oplus \mathrm{sh}(y) \in W, \\
0 & \text{if } \sigma = \langle 1, x \rangle,\; \tau = \langle 2, y \rangle,\; \text{and } \mathrm{sh}(x) \oplus \mathrm{sh}(y) \notin W, \\
1 & \text{if } \sigma = \langle 2, y \rangle,\; \tau = \langle 3, z \rangle,\; \text{and } z \oplus \mathrm{sh}(y) \notin W, \\
0 & \text{if } \sigma = \langle 2, y \rangle,\; \tau = \langle 3, z \rangle,\; \text{and } z \oplus \mathrm{sh}(y) \in W, \\
1 & \text{if } \sigma = \langle 1, x \rangle,\; \tau = \langle 3, z \rangle,\; \text{and } \mathrm{sh}(x) = z, \\
0 & \text{if } \sigma = \langle 1, x \rangle,\; \tau = \langle 3, z \rangle,\; \text{and } \mathrm{sh}(x) \neq z, \\
1 & \text{for all remaining pairs } \sigma \neq \tau.
\end{cases}$$

### Lemma 2 ($d_T$ is a hemimetric on $\mathbb{K}^\omega$)
For all $\sigma, \tau, \rho \in \mathbb{K}^\omega$: $d_T(\sigma, \tau) \in \{0, 1\} \subseteq [0, \infty]$, $d_T(\sigma, \sigma) = 0$, and $d_T(\sigma, \rho) \le d_T(\sigma, \tau) + d_T(\tau, \rho)$.

*Proof.* Range and reflexivity hold by definition. Suppose for contradiction that $d_T(\sigma, \rho) > d_T(\sigma, \tau) + d_T(\tau, \rho)$. Since $d_T$ takes values in $\{0, 1\}$, we must have $d_T(\sigma, \rho) = 1$, $d_T(\sigma, \tau) = 0$, and $d_T(\tau, \rho) = 0$. Because $d_T(\sigma, \rho) = 1$, we have $\sigma \neq \rho$, so at least one of $\sigma \neq \tau$ or $\tau \neq \rho$ holds. Write $C_i := \mathrm{Tr}(s_i) = (\{i\} \times \{0, 1\})^\omega$ for $i \in \{1, 2, 3\}$. Notice that for all distinct $\alpha \neq \beta$, $d_T(\alpha, \beta) = 0$ implies $(\alpha, \beta) \in (C_1 \times C_2) \cup (C_2 \times C_3) \cup (C_1 \times C_3)$ (in particular, the source tag strictly precedes the target tag).
- If $\sigma = \tau$, then $\tau \neq \rho$ and $d_T(\sigma, \rho) = d_T(\tau, \rho) = 0$, contradicting $d_T(\sigma, \rho) = 1$.
- If $\tau = \rho$, then $\sigma \neq \tau$ and $d_T(\sigma, \rho) = d_T(\sigma, \tau) = 0$, contradicting $d_T(\sigma, \rho) = 1$.
- Otherwise both $\sigma \neq \tau$ and $\tau \neq \rho$, so $\sigma \in C_i$, $\tau \in C_j$, $\rho \in C_k$ with $i < j < k$ in $\{1, 2, 3\}$, forcing $(i, j, k) = (1, 2, 3)$.
Write $\sigma = \langle 1, x \rangle$, $\tau = \langle 2, y \rangle$, $\rho = \langle 3, z \rangle$. Then:
- $d_T(\sigma, \tau) = 0 \implies \mathrm{sh}(x) \oplus \mathrm{sh}(y) \notin W$;
- $d_T(\tau, \rho) = 0 \implies z \oplus \mathrm{sh}(y) \in W$.
Hence $\mathrm{sh}(x) \oplus \mathrm{sh}(y) \neq z \oplus \mathrm{sh}(y)$, which implies $\mathrm{sh}(x) \neq z$, and therefore $d_T(\sigma, \rho) = 0$, contradicting $d_T(\sigma, \rho) = 1$. $\square$

*(Remark: replacing $1$ by any $M \in (0, \infty]$—including $M = \infty$—preserves Lemma 2 verbatim and yields $d_B(s_1, s_3) = M > 0 = d_B(s_1, s_2) + d_B(s_2, s_3)$.)*

---

## 4. Exact Values of $d_B(s_1, s_2)$, $d_B(s_2, s_3)$, and $d_B(s_1, s_3)$

Since each state $s_i$ has exactly two self-loops labeled $(i, 0)$ and $(i, 1)$, we identify a finite path from $s_i$ of $n$ transitions with its bit-word $w \in \{0, 1\}^n$ (with $\varepsilon \in \{0, 1\}^0$ denoting the initial path of length $0$). Player 1's move in round $j \ge 1$ chooses bit $u_{j-1}$ given $(u_0 \cdots u_{j-2},\, v_0 \cdots v_{j-2})$; Player 2's move in round $j \ge 1$ chooses bit $v_{j-1}$ given $(u_0 \cdots u_{j-1},\, v_0 \cdots v_{j-2})$.

### Proposition 3 ($d_B(s_1, s_2) = 0$ and $\bar{v}(s_1, s_2) = 1$)
1. **$d_B(s_1, s_2) = 0$:** Let $\theta_1 \in \Theta_1$ be any Player 1 strategy in the simulation game from $(s_1, s_2)$. Fix the dummy bit $y_0 := 0$ and let $x_0 := \theta_1(\varepsilon, \varepsilon)$. Define a Player I strategy $\sigma_I$ in $G(W)$ by setting, for every $k \ge 0$ and history $(x_1, y_1, \ldots, x_k, y_k)$:
   $$\sigma_I(x_1, y_1, \ldots, x_k, y_k) := \theta_1(x_0 x_1 \cdots x_k,\; 0 y_1 \cdots y_k).$$
   By Lemma 1, $\sigma_I$ is not winning for Player I in $G(W)$, so there exists a sequence $y' = (y_1, y_2, \ldots) \in \{0, 1\}^\omega$ such that the resulting play $x' \oplus y'$ satisfies $x' \oplus y' \notin W$. Let $\theta_2 \in \Theta_2$ be the open-loop strategy that plays $0$ in round $1$ and $y_k$ in round $k+1$ ($k \ge 1$). By induction on $k \ge 0$, round $k+1$ of $(\theta_1, \theta_2)$ produces paths $(x_0 x_1 \cdots x_k,\, 0 y_1 \cdots y_k)$, so the infinite traces are $\langle 1, x \rangle$ and $\langle 2, y \rangle$ with $\mathrm{sh}(x) = x'$ and $\mathrm{sh}(y) = y'$. Thus $\mathrm{sh}(x) \oplus \mathrm{sh}(y) = x' \oplus y' \notin W$, giving $u(\theta_1, \theta_2) = 0$. Since $\theta_1$ was arbitrary and $d_T \ge 0$, we obtain $d_B(s_1, s_2) = \sup_{\theta_1} \inf_{\theta_2} u(\theta_1, \theta_2) = 0$.

2. **$\bar{v}(s_1, s_2) = 1$ (non-determined):** Given any $\theta_2 \in \Theta_2$, fix $x_0 := 0$, set $y_0 := \theta_2(0, \varepsilon)$, and define Player II's strategy $\tau_{II}$ in $G(W)$ by $\tau_{II}(x_1, y_1, \ldots, x_{k-1}, y_{k-1}, x_k) := \theta_2(0 x_1 \cdots x_k,\, y_0 y_1 \cdots y_{k-1})$ for $k \ge 1$. By Lemma 1, there exists $x' = (x_1, x_2, \ldots)$ such that against $\tau_{II}$, $x' \oplus y' \in W$. Playing $x_0 = 0$ and $x_k$ in round $k+1$ yields $u(\theta_1, \theta_2) = 1$. Hence $\bar{v}(s_1, s_2) = 1 > 0 = v(s_1, s_2)$.

### Proposition 4 ($d_B(s_2, s_3) = 0$ and $\bar{v}(s_2, s_3) = 1$)
1. **$d_B(s_2, s_3) = 0$:** Let $\theta_1 \in \Theta_1$ be any Player 1 strategy from $(s_2, s_3)$. Let $y_0 := \theta_1(\varepsilon, \varepsilon)$. Define a Player II strategy $\tau_{II}$ in $G(W)$ by setting, for every $k \ge 0$ and history $(z_0, y_1, \ldots, z_{k-1}, y_k, z_k)$:
   $$\tau_{II}(z_0, y_1, \ldots, z_{k-1}, y_k, z_k) := \theta_1(y_0 y_1 \cdots y_k,\; z_0 \cdots z_k).$$
   By Lemma 1, $\tau_{II}$ is not winning for Player II in $G(W)$, so there exists a sequence $z = (z_0, z_1, \ldots) \in \{0, 1\}^\omega$ such that against $\tau_{II}$, the resulting play $z \oplus y'$ (where $y' = (y_1, y_2, \ldots)$) satisfies $z \oplus y' \in W$. Let $\theta_2 \in \Theta_2$ be the open-loop strategy playing $z_k$ in round $k+1$ ($k \ge 0$). By induction on $k \ge 0$, after round $k+1$ of $(\theta_1, \theta_2)$ the configuration is $(y_0 y_1 \cdots y_k,\, z_0 \cdots z_k)$, because in round $1$ Player 1 plays $y_0 = \theta_1(\varepsilon, \varepsilon)$ and Player 2 plays $z_0$, and in round $k+2$ Player 1 plays $\theta_1(y_0 \cdots y_k, z_0 \cdots z_k) = y_{k+1}$ and Player 2 plays $z_{k+1}$. Hence the infinite traces are $\langle 2, y \rangle$ and $\langle 3, z \rangle$ with $\mathrm{sh}(y) = y'$ and $z \oplus \mathrm{sh}(y) = z \oplus y' \in W$, giving $u(\theta_1, \theta_2) = 0$. Therefore $d_B(s_2, s_3) = 0$.

2. **$\bar{v}(s_2, s_3) = 1$ (non-determined):** Given any $\theta_2 \in \Theta_2$, fix $y_0 := 0$, set $\sigma_I(\varepsilon) := z_0 := \theta_2(0, \varepsilon)$ for $k = 0$, and define Player I's strategy $\sigma_I$ in $G(W)$ by $\sigma_I(z_0, y_1, \ldots, z_{k-1}, y_k) := \theta_2(0 y_1 \cdots y_k,\, z_0 \cdots z_{k-1})$ for $k \ge 1$. By Lemma 1, there exists $y' = (y_1, y_2, \ldots)$ such that $z \oplus y' \notin W$. Playing $y_0 = 0$ and $y_k$ in round $k+1$ gives $u(\theta_1, \theta_2) = 1$. Hence $\bar{v}(s_2, s_3) = 1 > 0 = v(s_2, s_3)$.

### Proposition 5 ($d_B(s_1, s_3) = 1$)
Define Player 1's copycat strategy $\hat{\theta}_1 \in \Theta_1$ from $(s_1, s_3)$ by:
$$\hat{\theta}_1(u, v) := \begin{cases} 0 & \text{if } v = \varepsilon, \\ v_{|v|-1} & \text{if } |v| \ge 1, \end{cases}$$
where $v_{|v|-1}$ is the last bit of $v$. For any $\theta_2 \in \Theta_2$, let $(\langle 1, x \rangle, \langle 3, z \rangle)$ be the outcome traces of $(\hat{\theta}_1, \theta_2)$. For every $k \ge 0$, at the start of round $k+2$ the configuration is $(x_0 \cdots x_k,\; z_0 \cdots z_k)$, whose second path has length $k+1 \ge 1$ and last bit $z_k$. Hence $\hat{\theta}_1$ plays $x_{k+1} = z_k$. Thus $\mathrm{sh}(x) = z$, so $u(\hat{\theta}_1, \theta_2) = d_T(\langle 1, x \rangle, \langle 3, z \rangle) = 1$ for every $\theta_2 \in \Theta_2$. Since $d_T \le 1$,
$$d_B(s_1, s_3) = \sup_{\theta_1 \in \Theta_1} \inf_{\theta_2 \in \Theta_2} u(\theta_1, \theta_2) = 1.$$

### Theorem (Failure of Triangle Inequality)
In $\mathrm{ZFC}$, for the finite 3-state, 6-edge WTS $A$ and $\{0, 1\}$-valued hemimetric $d_T$ above:
$$d_B(s_1, s_3) = 1 \;>\; 0 + 0 = d_B(s_1, s_2) + d_B(s_2, s_3).$$
Thus $d_B$ is **not** a hemimetric on $S$, and the determinacy assumption in Proposition~\ref{prop:hemi} of Fahrenberg–Thrane–Larsen (2011) **cannot** be lifted for arbitrary trace distances $d_T : \mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$. $\square$

---

## 5. Scope Remark (Borel Trace Distances)

All concrete trace distances listed in §2.2 of the paper (discrete, Hamming, point-wise, accumulated, maximum-lead, with limit-average or discounting) are Borel-measurable functions $\mathbb{K}^\omega \times \mathbb{K}^\omega \to [0, \infty]$, so by Martin's Borel determinacy theorem (1975) the corresponding simulation games are determined (for countable $\mathbb{K}$ and Borel level sets $\{u \ge r\}$, since for every $r \in \mathbb{R}$, determinacy of $\{u \ge r\}$ implies $|v - \bar{v}| = 0$!). Our counterexample therefore pinpoints the exact logical boundary: for **general** hemimetrics $d_T$ as defined in §2.1–2.2, determinacy is strictly necessary in $\mathrm{ZFC}$.

*(Note: Even for the paper's linear distance $d_L(s, t) = \sup_{\theta_1 \in \tilde{\Theta}_1} \inf_{\theta_2 \in \Theta_2} u(\theta_1, \theta_2)$, our example satisfies $d_L(s_1, s_2) = d_L(s_2, s_3) = d_L(s_1, s_3) = 0$ — consistent with $d_L$ always being a hemimetric and $d_L \le d_B$!)*

---

## 6. Exact Verification

Run `python3 -W error targets/fahrenberg-1107.1205-branching-hemimetric/verify.py`. It performs an AST zero-float/zero-div self-audit and verifies:
1. Exact WTS properties ($|S| = 3$, $|T| = 6$, $|\mathbb{K}| = 6$, non-blocking).
2. Exact hemimetric axioms ($d_T(\sigma, \sigma) = 0$ and $d_T(\sigma, \rho) \le d_T(\sigma, \tau) + d_T(\tau, \rho)$) across **all 27 tag triples** $(i, j, k) \in \{1, 2, 3\}^3$ and all truth tables $W : \{0, 1\}^{2r} \to \{0, 1\}$ for $r = 1$ ($16$ tables) and random/structured tables for $r = 2, 3$, plus exact symbolic proof check of the sole non-trivial triple $(1, 2, 3)$.
3. Exact `Round_{t1,t2}` simulation-game semantics (`lines 452–455`): exhaustive strategy-reduction bijections confirming $v(s_1, s_2) = 0 \iff$ P1 has no winning strategy in $G(W)$, $\bar{v}(s_1, s_2) = 1 \iff$ P2 has no winning strategy in $G(W)$, $v(s_2, s_3) = 0 \iff$ P2 has no winning strategy in $G(W)$, and $\bar{v}(s_2, s_3) = 1 \iff$ P1 has no winning strategy in $G(W)$ on all $16$ truth tables for $r = 1$ and $200$ truth tables for $r = 2$ (plus direct verification of Proposition 5 copycat strategy for all $2^r$ opponent plays, $r = 1, \ldots, 8$, and $d_L(s_1, s_3) = 0$!).
