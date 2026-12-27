# Proof: Theorem 3.2, Corollary 3.7, Theorem 3.8, and Theorem 3.10 for Bounded Valuations

## 1. Model and Exact Statement

Let $n \ge 2$ be the number of agents and $S$ be a finite set of items with $|S| \ge 1$. An *allocation* is an $n$-tuple $x = (x_1, \dots, x_n)$ of pairwise disjoint subsets of $S$ (items may be left unallocated or required to be partitioned; the proof below holds identically under either convention). Let $\mathcal{A}$ denote the finite set of all allocations.

Fix any real bound $M > 0$. Define the *bounded valuation domain* $V_M = \prod_{i=1}^n V_M^i$, where $V_M^i$ is the set of all valuations $v_i : 2^S \to [0, M]$ satisfying:
- *No externalities:* agent $i$'s value for allocation $x$ depends only on $x_i$, written $v_i(x_i)$.
- *Free disposal:* $v_i(\emptyset) = 0$ and $s \subseteq t \subseteq S \implies v_i(s) \le v_i(t)$.

(The same proof applies verbatim to the open-bounded domains $v_i(s) \in [0, M)$ or $(0, M)$ for $s \neq \emptyset$, and to any monotone bundle- and agent-dependent bounds $0 \le v_i(s) \le M_{i, s}$ with $s \subseteq t \implies M_{i, s} \le M_{i, t}$ and $M_{i, s} > 0$ for $s \neq \emptyset$ by substituting $M_{i, y_i}$ for $M$ in Lemma 2; see Remark 1.)

Write $g(v, x) := \sum_{i=1}^n v_i(x_i)$ for total welfare. For a tuple $a = (a_0, a_1, \dots, a_n)$ with $a_0 : \mathcal{A} \to \mathbb{R}$ and $a_i > 0$ for all $1 \le i \le n$, write $g_a(v, x) := a_0(x) + \sum_{i=1}^n a_i v_i(x_i)$. Let
$$\tilde{V}_M := \{v \in V_M : \forall x, y \in \mathcal{A},\; x \neq y \implies g(v, x) \neq g(v, y)\},$$
and similarly $\tilde{V}_M^a := \{v \in V_M : \forall x, y \in \mathcal{A},\; x \neq y \implies g_a(v, x) \neq g_a(v, y)\}$. For an allocation function $k : V_M \to \mathcal{A}$, let $\mathcal{O} := \{k(w) : w \in \tilde{V}_M\}$ (and $\mathcal{O}_a := \{k(w) : w \in \tilde{V}_M^a\}$).

A *VCG-based mechanism* on $V_M$ is a pair $m = (k, p)$ with $p_i(w) = \sum_{j \neq i} w_j(k(w)) + h_i(w_{-i})$ (where $h_i$ does not depend on $w_i$). By Lemma 2.1 of Nisan & Ronen (2007, p. 25), agent $i$'s utility when having true type $v_i$ and reporting $w_i$ against $w_{-i}$ is $g((v_i, w_{-i}), k(w_i, w_{-i})) + h_i(w_{-i})$, so $m$ is *truthful* on $V_M$ iff for all $i \in [n]$, all $v_i, w_i \in V_M^i$, and all $w_{-i} \in \prod_{j \neq i} V_M^j$,
$$g((v_i, w_{-i}), k(v_i, w_{-i})) \ge g((v_i, w_{-i}), k(w_i, w_{-i})). \tag{T}$$
Likewise, for an affine-based mechanism with $a_i > 0$, truthfulness on $V_M$ is equivalent to (T) with $g_a$ in place of $g$ (Lemma 2.2 of Nisan & Ronen, 2007).

---

**Theorem 1 (Bounded-Valuation Theorem 3.2).** *For every $M > 0$, $n \ge 2$, and finite $S$ with $|S| \ge 1$, if a VCG-based mechanism $m = (k, p)$ for combinatorial auctions is truthful on $V_M$, then $k$ is maximal in its range $\mathcal{O} = k(\tilde{V}_M)$ at $\tilde{V}_M$: for every $v \in \tilde{V}_M$ and every $y \in \mathcal{O}$, $g(v, k(v)) \ge g(v, y)$.*

*(For $n = 1$, (T) directly yields $g(v, k(v)) \ge g(v, y)$ for all $v \in V_M$ and $y \in k(V_M)$; for $|S| = 0$, $|\mathcal{A}| = 1$ and the claim is trivial.)*

---

## 2. Proof of Theorem 1

Assume for contradiction that $m = (k, p)$ is truthful on $V_M$, yet there exist $v \in \tilde{V}_M$ and $y' \in \mathcal{O}$ such that $g(v, k(v)) < g(v, y')$. Let $y := \arg\max_{o \in \mathcal{O}} g(v, o)$. Because $v \in \tilde{V}_M$, $y$ is unique, and $k(v) \neq y$ (so $|\mathcal{O}| \ge 2$ and $|\mathcal{A}| \ge 2$). Define
$$\gamma := \min_{x \in \mathcal{O} \setminus \{y\}} \bigl(g(v, y) - g(v, x)\bigr) > 0.$$
Since $y \in \mathcal{O}$, pick $w \in \tilde{V}_M$ such that $k(w) = y$.

### Lemma 1 (Interior Tie-Free Perturbation Preserving $k(\cdot) = y$)

*There exists $w' \in \tilde{V}_M$ and real constants $\epsilon_0, \mu_0 > 0$ such that $k(w') = y$ and, for every $r \in \{1, \dots, n\}$ and every nonempty $s \subseteq S$,*
$$\mu_0 \le w_r'(s) \le M - \epsilon_0.$$

**Proof.** Set $w^{(0)} := w \in \tilde{V}_M$. For $r = 1, \dots, n$, assume inductively that $w^{(r-1)} = (w_1', \dots, w_{r-1}', w_r, \dots, w_n) \in \tilde{V}_M$ and $k(w^{(r-1)}) = y$. Define
$$\alpha_r := \min_{x \in \mathcal{A} \setminus \{y\}} \bigl|g(w^{(r-1)}, y) - g(w^{(r-1)}, x)\bigr| > 0,$$
$$c_{1, r} := \min\!\left(\frac{1}{4},\; \frac{\alpha_r}{8M}\right) \in \left(0, \frac{1}{4}\right], \qquad c_{2, r} := \frac{c_{1, r} M}{4|S|} > 0.$$
For any noise vector $\rho_r = (\rho_r(s))_{s \in 2^S \setminus \{\emptyset\}}$ in the nonempty open cube $Q_r := \bigl(-\frac{c_{2, r}}{4}, \frac{c_{2, r}}{4}\bigr)^{2^{|S|}-1}$ (putting $\rho_r(\emptyset) := 0$), define $w_r' : 2^S \to \mathbb{R}$ by $w_r'(\emptyset) := 0$ and, for each nonempty $s \subseteq S$,
$$w_r'(s) := (1 - c_{1, r})\,w_r(s) + c_{2, r}\,|s| + \rho_r(s).$$
We verify four properties for every $\rho_r \in Q_r$:

1. *Membership in $V_M^r$ and interior bounds:* By definition, $w_r'(\emptyset) = 0$. For every nonempty $s \subseteq S$, since $w_r(s) \ge 0$ and $|s| \ge 1$,
   $$w_r'(s) \ge c_{2, r} - \frac{c_{2, r}}{4} = \frac{3}{4} c_{2, r} > 0.$$
   Since $w_r(s) \le M$ and $|s| \le |S|$ (with $|S| \ge 1$),
   $$w_r'(s) \le (1 - c_{1, r}) M + c_{2, r}|S| + \frac{c_{2, r}}{4} = M - c_{1, r} M + \frac{c_{1, r} M}{4} + \frac{c_{1, r} M}{16|S|} \le M - \frac{11}{16} c_{1, r} M < M - \frac{c_{1, r} M}{2}.$$
   For strict monotonicity, if $s \subsetneq t \subseteq S$, then $|t| - |s| \ge 1$ and $w_r(t) \ge w_r(s)$ (free disposal), so
   $$w_r'(t) - w_r'(s) \ge c_{2, r} + \rho_r(t) - \rho_r(s) > c_{2, r} - \frac{c_{2, r}}{2} = \frac{c_{2, r}}{2} > 0.$$
   Hence $w_r' \in V_M^r$.

2. *Closeness to $w_r$:* For $s = \emptyset$, $|w_r'(s) - w_r(s)| = 0$. For nonempty $s \subseteq S$, since $0 \le w_r(s) \le M$,
   $$|w_r'(s) - w_r(s)| = \bigl|-c_{1, r} w_r(s) + c_{2, r}|s| + \rho_r(s)\bigr| \le c_{1, r} M + \frac{c_{1, r} M}{4} + \frac{c_{1, r} M}{16|S|} \le \frac{21}{16} c_{1, r} M \le \frac{21}{128} \alpha_r < \frac{\alpha_r}{4}.$$

3. *Tie-free choice of $\rho_r$:* Put $w^{(r)} := (w_1', \dots, w_r', w_{r+1}, \dots, w_n)$. For any distinct allocations $x, x' \in \mathcal{A}$:
   - If $x_r = x_r'$, then $g(w^{(r)}, x) - g(w^{(r)}, x') = g(w^{(r-1)}, x) - g(w^{(r-1)}, x') \neq 0$ because $w^{(r-1)} \in \tilde{V}_M$.
   - If $x_r \neq x_r'$, then at least one of $x_r, x_r'$ is nonempty, so the map $\rho_r \mapsto g(w^{(r)}, x) - g(w^{(r)}, x')$ is a non-constant affine function of $\rho_r$ (with coefficient $+1$ on $\rho_r(x_r)$ if $x_r \neq \emptyset$ and $-1$ on $\rho_r(x_r')$ if $x_r' \neq \emptyset$). Its zero set is a proper affine hyperplane of $\mathbb{R}^{2^{|S|}-1}$.
   Since $\mathcal{A}$ is finite, the union of these proper hyperplanes has Lebesgue measure $0$ and cannot cover the nonempty open cube $Q_r$. Choose $\rho_r \in Q_r$ outside this union; then $w^{(r)} \in \tilde{V}_M$.

4. *Preservation of $k(w^{(r)}) = y$:* Let $x := k(w^{(r)})$ and suppose for contradiction that $x \neq y$. Truthfulness (T) for agent $r$ at $w^{(r-1)}$ (deviating to $w_r'$) gives $g(w^{(r-1)}, y) \ge g(w^{(r-1)}, x)$; since $w^{(r-1)} \in \tilde{V}_M$ and $x \neq y$, we have $g(w^{(r-1)}, y) - g(w^{(r-1)}, x) \ge \alpha_r$. Truthfulness (T) for agent $r$ at $w^{(r)}$ (deviating to $w_r$) gives $g(w^{(r)}, x) \ge g(w^{(r)}, y)$, i.e.,
   $$g(w^{(r-1)}, y) - g(w^{(r-1)}, x) \le \bigl(w_r(y_r) - w_r'(y_r)\bigr) + \bigl(w_r'(x_r) - w_r(x_r)\bigr) < \frac{\alpha_r}{4} + \frac{\alpha_r}{4} = \frac{\alpha_r}{2} < \alpha_r,$$
   a contradiction. Hence $k(w^{(r)}) = y$.

After step $r = n$, set $w' := w^{(n)}$, $\epsilon_0 := \min_{1 \le r \le n} \frac{c_{1, r} M}{2} > 0$ (note $\epsilon_0 \le \frac{M}{8}$), and $\mu_0 := \min_{1 \le r \le n} \frac{3}{4} c_{2, r} > 0$. This proves Lemma 1. $\square$

*(Observation: Applying the exact same perturbation formula $w_r'(s) = (1 - c_1) u_r(s) + c_2 |s| + \rho_r(s)$ to any $u \in V_M$ with $c_1 > 0$ arbitrarily small, $c_2 = \frac{c_1 M}{4|S|}$, and choosing the full vector $\rho = (\rho_1, \dots, \rho_n)$ **jointly** in $\prod_{r=1}^n \bigl(-\frac{c_2}{4}, \frac{c_2}{4}\bigr)^{2^{|S|}-1}$ outside the finitely many proper affine hyperplanes $\{g(u', x) = g(u', x') : x \neq x'\}$ — each of which is non-constant because $x \neq x'$ implies $x_r \neq x_r'$ for some $r$, with at least one of $x_r, x_r'$ nonempty — shows that $\tilde{V}_M$ is dense in $V_M$ under the $\ell_\infty$ metric.)*

### Lemma 2 (Bounded Forcing Profile $z$ with $k(z) = y$)

*There exists a profile $z = (z_1, \dots, z_n) \in \tilde{V}_M$ and positive numbers $\tau_1, \dots, \tau_n \le \frac{\gamma}{4n}$ such that:*
1. *$k(z) = y$;*
2. *for every $r \in \{0, 1, \dots, n\}$, the hybrid profile $v^r := (z_1, \dots, z_r, v_{r+1}, \dots, v_n)$ lies in $\tilde{V}_M$;*
3. *for every $r \in \{1, \dots, n\}$ and every allocation $x \in \mathcal{A}$,*
   $$\bigl(z_r(y_r) - z_r(x_r)\bigr) - \bigl(v_r(y_r) - v_r(x_r)\bigr) \ge -2\tau_r.$$

**Proof.** Set $w^0 := w' \in \tilde{V}_M$ (from Lemma 1) and $v^0 := v \in \tilde{V}_M$. For $r = 1, \dots, n$, assume inductively that $w^{r-1} = (z_1, \dots, z_{r-1}, w_r', \dots, w_n') \in \tilde{V}_M$, $k(w^{r-1}) = y$, and $v^{r-1} = (z_1, \dots, z_{r-1}, v_r, \dots, v_n) \in \tilde{V}_M$. Define
$$\eta_{r-1} := \min_{x \in \mathcal{A} \setminus \{y\}} \bigl|g(w^{r-1}, y) - g(w^{r-1}, x)\bigr| > 0, \qquad \tau_r := \min\!\left(\frac{\epsilon_0}{8},\; \frac{\mu_0}{4},\; \frac{\gamma}{4n},\; \frac{\eta_{r-1}}{4}\right) > 0.$$
Since $\epsilon_0 \le \frac{M}{8}$, we have $\tau_r \le \frac{M}{64}$, so $2\tau_r < M$. For any noise vector $\sigma_r = (\sigma_r(s))_{s \in 2^S \setminus \{\emptyset\}}$ in the nonempty open cube $R_r := \bigl(-\frac{\tau_r}{8|S|}, \frac{\tau_r}{8|S|}\bigr)^{2^{|S|}-1}$ (putting $\sigma_r(\emptyset) := 0$), define $z_r : 2^S \to \mathbb{R}$ by $z_r(\emptyset) := 0$ and, for each nonempty $s \subseteq S$:
- **Case A ($y_r = \emptyset$):**
  $$z_r(s) := \frac{\tau_r}{2|S|}\,|s| + \sigma_r(s).$$
- **Case B ($y_r \neq \emptyset$):**
  $$z_r(s) := \begin{cases} \dfrac{\tau_r}{2|S|}\,|s| + \sigma_r(s) & \text{if } s \not\supseteq y_r, \\[8pt] M - \tau_r + \dfrac{\tau_r}{2|S|}\,|s| + \sigma_r(s) & \text{if } s \supseteq y_r. \end{cases}$$

We verify all required properties:

1. *Membership in $V_M^r$:* For every nonempty $s$ in Case A or with $s \not\supseteq y_r$ in Case B,
   $$0 < \frac{3\tau_r}{8|S|} < z_r(s) < \frac{\tau_r}{2} + \frac{\tau_r}{8|S|} \le \frac{5}{8}\tau_r < \tau_r < M.$$
   For every $s \supseteq y_r$ in Case B (note $s \neq \emptyset$),
   $$M - \tau_r < M - \tau_r + \frac{3\tau_r}{8|S|} < z_r(s) < M - \tau_r + \frac{\tau_r}{2} + \frac{\tau_r}{8|S|} \le M - \frac{3}{8}\tau_r < M.$$
   For strict monotonicity ($s \subsetneq t$): if $s = \emptyset$, then $z_r(t) > 0 = z_r(\emptyset)$; if $s \neq \emptyset$ and both $s, t$ lie on the same branch, then $z_r(t) - z_r(s) > \frac{\tau_r}{2|S|} - \frac{\tau_r}{4|S|} = \frac{\tau_r}{4|S|} > 0$; if $s \not\supseteq y_r$ and $t \supseteq y_r$ in Case B, then $z_r(t) - z_r(s) > (M - \tau_r) - \tau_r = M - 2\tau_r > 0$. Thus $z_r \in V_M^r$.

2. *Tie-free choice of $\sigma_r$:* Set $w^r := (z_1, \dots, z_r, w_{r+1}', \dots, w_n')$ and $v^r := (z_1, \dots, z_r, v_{r+1}, \dots, v_n)$. For every pair $x \neq x' \in \mathcal{A}$, if $x_r = x_r'$ then $g(w^r, x) - g(w^r, x') = g(w^{r-1}, x) - g(w^{r-1}, x') \neq 0$ and $g(v^r, x) - g(v^r, x') = g(v^{r-1}, x) - g(v^{r-1}, x') \neq 0$ by the induction hypothesis; if $x_r \neq x_r'$, then both differences are non-constant affine functions of $\sigma_r$ (coefficient $\pm 1$ on any nonempty bundle among $x_r, x_r'$), so their zero sets are proper affine hyperplanes of $\mathbb{R}^{2^{|S|}-1}$. Choosing $\sigma_r \in R_r$ outside this finite union gives $w^r, v^r \in \tilde{V}_M$.

3. *Preservation of $k(w^r) = y$:* Let $x := k(w^r)$, and write
   $$\Delta_{-r} := \sum_{j=1}^{r-1} \bigl(z_j(x_j) - z_j(y_j)\bigr) + \sum_{j=r+1}^n \bigl(w_j'(x_j) - w_j'(y_j)\bigr).$$
   By truthfulness (T) for agent $r$ at $w^{r-1}$ (deviating to $z_r$) and at $w^r$ (deviating to $w_r'$),
   $$w_r'(y_r) - w_r'(x_r) \ge \Delta_{-r} \ge z_r(y_r) - z_r(x_r). \tag{1}$$
   - In **Case A ($y_r = \emptyset$):** Since $w_r'(\emptyset) = z_r(\emptyset) = 0$, (1) gives $w_r'(x_r) \le z_r(x_r) \le \tau_r \le \frac{\mu_0}{4} < \mu_0$. By Lemma 1, every nonempty bundle $s$ has $w_r'(s) \ge \mu_0$, so $x_r = \emptyset = y_r$. Substituting $x_r = y_r = \emptyset$ back into (1) gives $0 \ge \Delta_{-r} \ge 0$, i.e., $\Delta_{-r} = 0$, hence $g(w^{r-1}, x) = g(w^{r-1}, y)$. Since $w^{r-1} \in \tilde{V}_M$, we conclude $x = y$.
   - In **Case B ($y_r \neq \emptyset$):** If $x_r \not\supseteq y_r$, then $z_r(y_r) - z_r(x_r) > (M - \tau_r) - \tau_r = M - 2\tau_r \ge M - \frac{\epsilon_0}{4}$, whereas by Lemma 1 and $w_r'(x_r) \ge 0$, $w_r'(y_r) - w_r'(x_r) \le M - \epsilon_0 < M - \frac{\epsilon_0}{4}$, contradicting (1). Therefore $x_r \supseteq y_r$. Consequently,
     $$z_r(x_r) - z_r(y_r) = \frac{\tau_r}{2|S|}\bigl(|x_r| - |y_r|\bigr) + \bigl(\sigma_r(x_r) - \sigma_r(y_r)\bigr) < \frac{\tau_r}{2} + \frac{\tau_r}{4|S|} \le \frac{3}{4}\tau_r < \tau_r,$$
     so (1) yields $\Delta_{-r} > -\tau_r$. By free disposal, $x_r \supseteq y_r$ implies $w_r'(x_r) - w_r'(y_r) \ge 0$, and hence
     $$g(w^{r-1}, x) - g(w^{r-1}, y) = \bigl(w_r'(x_r) - w_r'(y_r)\bigr) + \Delta_{-r} > -\tau_r \ge -\frac{\eta_{r-1}}{4}.$$
     If $x \neq y$, truthfulness at $w^{r-1}$ and $w^{r-1} \in \tilde{V}_M$ force $g(w^{r-1}, y) - g(w^{r-1}, x) \ge \eta_{r-1} > \frac{\eta_{r-1}}{4}$, a contradiction. Hence $x = y$.

4. *Welfare-gap bound (property 3):* Fix any $x \in \mathcal{A}$.
   - In Case A ($y_r = \emptyset$): $(z_r(y_r) - z_r(x_r)) - (v_r(y_r) - v_r(x_r)) = -z_r(x_r) + v_r(x_r) \ge -\tau_r \ge -2\tau_r$ (since $v_r(x_r) \ge 0$ and $z_r(x_r) < \tau_r$).
   - In Case B ($y_r \neq \emptyset$) with $x_r \not\supseteq y_r$: $z_r(y_r) - z_r(x_r) > M - 2\tau_r$ and $v_r(y_r) - v_r(x_r) \le M$ (since $v_r \in [0, M]$), so the difference exceeds $-2\tau_r$.
   - In Case B ($y_r \neq \emptyset$) with $x_r \supseteq y_r$: as shown above, $z_r(y_r) - z_r(x_r) > -\tau_r$, and by free disposal $v_r(y_r) - v_r(x_r) \le 0$, so the difference exceeds $-\tau_r \ge -2\tau_r$.

At $r = n$, setting $z := w^n = v^n$ finishes the proof of Lemma 2. $\square$

### Completion of the Proof of Theorem 1

For every $r \in \{0, 1, \dots, n\}$ and every $x \in \mathcal{O} \setminus \{y\}$, summing Lemma 2(3) over $j = 1, \dots, r$ yields
$$g(v^r, y) - g(v^r, x) = \bigl(g(v, y) - g(v, x)\bigr) + \sum_{j=1}^r \Bigl[\bigl(z_j(y_j) - z_j(x_j)\bigr) - \bigl(v_j(y_j) - v_j(x_j)\bigr)\Bigr] \ge \gamma - \sum_{j=1}^r 2\tau_j \ge \gamma - 2n \cdot \frac{\gamma}{4n} = \frac{\gamma}{2} > 0.$$
Thus $y$ is the *unique* maximizer of $g(v^r, \cdot)$ on $\mathcal{O}$ for every $r \in \{0, 1, \dots, n\}$.

We show $k(v^r) = y$ by downward induction on $r$. For the base case $r = n$, $v^n = z$ and $k(z) = y$ by Lemma 2(1). For the inductive step, assume $k(v^r) = y$ ($1 \le r \le n$) and set $x := k(v^{r-1})$. Because $v^{r-1} \in \tilde{V}_M$ (Lemma 2(2)), we have $x \in \mathcal{O}$. By truthfulness (T) for agent $r$ at $v^{r-1}$ (deviating from $v_r$ to $z_r$ produces $v^r$, on which $k(v^r) = y$),
$$g(v^{r-1}, x) \ge g(v^{r-1}, y).$$
Since $y$ is the unique maximizer of $g(v^{r-1}, \cdot)$ on $\mathcal{O}$ and $x \in \mathcal{O}$, it follows that $x = y$. Hence $k(v) = k(v^0) = y$, contradicting $k(v) \neq y$. $\square$

---

## 3. Corollaries and Affine-Based Generalization

**Corollary 1 (Bounded-Valuation Corollary 3.7).** *For every truthful VCG-based mechanism $m = (k, p)$ on $V_M$, there exists an output function $\tilde{k} : V_M \to \mathcal{O}$, maximal in its range $\mathcal{O} = k(\tilde{V}_M)$ on all of $V_M$, such that $g(v, k(v)) = g(v, \tilde{k}(v))$ for all $v \in V_M$.*

**Proof.** Define $\tilde{k}(v) \in \arg\max_{o \in \mathcal{O}} g(v, o)$ for each $v \in V_M$ (breaking ties arbitrarily). Put $f(v) := g(v, k(v))$ and $\tilde{f}(v) := g(v, \tilde{k}(v)) = \max_{o \in \mathcal{O}} g(v, o)$. For any $v, v' \in V_M$, form $u^0 = v, u^r = (v_1', \dots, v_r', v_{r+1}, \dots, v_n), u^n = v'$. By (T) for agent $r$ at $u^r$ (deviating to $v_r$ yields $k(u^{r-1})$),
$$f(u^r) \ge g(u^r, k(u^{r-1})) = f(u^{r-1}) + v_r'(k_r(u^{r-1})) - v_r(k_r(u^{r-1})) \ge f(u^{r-1}) - \|v_r' - v_r\|_\infty.$$
By symmetry, $|f(u^r) - f(u^{r-1})| \le \|v_r' - v_r\|_\infty$, so $|f(v') - f(v)| \le \sum_{r=1}^n \|v_r' - v_r\|_\infty$. Thus $f$ is continuous on $V_M$. As a finite maximum of continuous functions, $\tilde{f}$ is continuous on $V_M$. By Theorem 1, $f = \tilde{f}$ on $\tilde{V}_M$; since $\tilde{V}_M$ is dense in $V_M$, $f(v) = \tilde{f}(v)$ for every $v \in V_M$. $\square$

**Corollary 2 (Bounded-Valuation Theorem 3.8).** *Every non-optimal truthful VCG-based mechanism on $V_M$ ($M > 0$) is not reasonable (Definition 10, Nisan & Ronen 2007, p. 31).*

**Proof.** By Corollary 1, replace $k$ by the welfare-equivalent maximal-in-range rule $\tilde{k}$ with range $\mathcal{O}$. Since the mechanism is not optimal (and under partial allocations, free disposal ensures every partial allocation is welfare-dominated by a complete partition), some complete partition $s = (s_1, \dots, s_n)$ lies outside $\mathcal{O}$. For each agent $i$, define $v_i \equiv 0$ if $s_i = \emptyset$, and otherwise set
$$v_i(x) := \frac{M}{2}\!\left(\mathbf{1}_{x \supseteq s_i} + \frac{|x \cap s_i|}{|s_i|}\right).$$
Then $v_i \in V_M^i$ for every $i$ ($v_i(\emptyset) = 0$, $0 \le v_i(x) \le M$, free disposal holds). Moreover, for every item $j \in s_i$, agent $i$ satisfies $v_i(X \cup \{j\}) - v_i(X) \ge \frac{M}{2|s_i|} > 0$ whenever $j \notin X$ (strict inequality, Definition 10(1)), while every agent $\ell \neq i$ has $j \notin s_\ell$ and hence $v_\ell(X \cup \{j\}) = v_\ell(X)$ (Definition 10(2)). *(This also tightens the step-function construction in Nisan & Ronen's p. 31 proof of Theorem 3.8, which fails strict inequality when $|s_i| \ge 2$.)* Because $s$ is the unique global welfare maximizer over $\mathcal{A}$ (it uniquely gives every item $j \in s_i$ to agent $i$) and $\tilde{k}(v) \in \mathcal{O} \not\ni s$, Corollary 1 yields $g(v, k(v)) = g(v, \tilde{k}(v)) < g(v, s)$. Hence $k(v) \neq s$ (as well as $\tilde{k}(v) \neq s$), so the original mechanism $(k, p)$ itself must fail to allocate some item $j \in s_i$ to agent $i$. $\square$

*(Remark 1 — Generalization to Theorem 3.10 and bundle-dependent bounds.)* For any affine-based mechanism with $a_0 : \mathcal{A} \to \mathbb{R}$ and $a_i > 0$ for all $1 \le i \le n$, truthfulness yields (T) with $g_a$ in place of $g$. In Lemma 1 and Lemma 2, $a_0(x)$ cancels from every difference of the form $g_a(u', x) - g_a(u, x)$ (and remains constant in the tie-free condition for $x_r = x_r'$), while $a_r > 0$ multiplies the $\rho_r, \sigma_r$ hyperplane coefficients (keeping them nonzero) and cancels out of inequality (1) when dividing by $a_r$. Scaling $\alpha_r$ and $\eta_{r-1}$ by $\frac{1}{\max_i a_i}$ (and dividing $\gamma$ by $4 \sum_{j=1}^n a_j$, i.e., taking $\tau_r \le \frac{\gamma}{4 \sum_{j=1}^n a_j}$ so that $\sum_{r=1}^n 2 a_r \tau_r \le \frac{\gamma}{2}$) proves that $k$ is maximal in $\mathcal{O}_a = k(\tilde{V}_M^a)$ with respect to $g_a$ at $\tilde{V}_M^a$, and $\tilde{f}_a(v) = g_a(v, k(v))$ on all of $V_M$ by the same Lipschitz argument ($|g_a(u^r, k(u^r)) - g_a(u^{r-1}, k(u^{r-1}))| \le a_r \|v_r' - v_r\|_\infty$). Likewise, for monotone bundle- and agent-dependent bounds $0 \le v_i(s) \le M_{i, s}$ ($s \subseteq t \implies M_{i, s} \le M_{i, t}$, and $M_{i, s} > 0$ for $s \neq \emptyset$), set $M_r^+ := M_{r, S} = \max_{s \subseteq S} M_{r, s}$ and $M_r^- := \min_{s \neq \emptyset} M_{r, s} > 0$. In Lemma 1, replace $M$ in $c_{1, r}$ by $M_r^+$ (i.e., $c_{1, r} := \min(\frac{1}{4}, \frac{\alpha_r}{8 M_r^+})$) and replace $M$ in $c_{2, r}, \epsilon_0$ by $M_r^-$ (i.e., $c_{2, r} := \frac{c_{1, r} M_r^-}{4|S|}$ and $\epsilon_0 := \min_r \frac{c_{1, r} M_r^-}{2}$): then for every nonempty $s \subseteq S$, $w_r'(s) \le (1 - c_{1, r}) M_{r, s} + \frac{c_{1, r} M_r^-}{4} + \frac{c_{1, r} M_r^-}{16|S|} \le M_{r, s} - \frac{11}{16} c_{1, r} M_r^- < M_{r, s} - \epsilon_0$ (since $M_{r, s} \ge M_r^-$), while $|w_r'(s) - w_r(s)| \le c_{1, r} M_r^+ + \frac{c_{1, r} M_r^-}{4} + \frac{c_{1, r} M_r^-}{16|S|} \le \frac{21}{16} c_{1, r} M_r^+ < \frac{\alpha_r}{4}$ (since $M_r^- \le M_r^+$). In Lemma 2 Case B, replace $M$ by $M_{r, y_r}$ (noting $\epsilon_0 \le \frac{M_r^-}{8} \le \frac{M_{r, y_r}}{8}$, and $s \supseteq y_r \implies M_{r, s} \ge M_{r, y_r}$ so $z_r(s) \le M_{r, y_r} \le M_{r, s}$ and $w_r'(y_r) \le M_{r, y_r} - \epsilon_0$); this yields the identical conclusion.

---

## 4. Exact Necessity of $\tilde{V}$ in Defining $\mathcal{O} = k(\tilde{V})$

In Theorem 3.2 (p. 28), Nisan & Ronen define the range as $\mathcal{O} = k(\tilde{V})$ rather than the full range $\mathcal{O}_{\mathrm{full}} = k(V)$. On both unbounded $V$ and bounded $V_M$ ($M > 0$), replacing $\mathcal{O}$ by $\mathcal{O}_{\mathrm{full}}$ makes Theorem 3.2 **false**.

**Proposition 1.** *Let $n = 2$ and $S = \{a, b\}$. On either the unbounded domain $V$ or any bounded domain $V_M$ ($M > 0$), define the VCG-based mechanism $m = (k_{\mathrm{tie}}, p)$ with $p_i(w) = w_{3-i}(k_{\mathrm{tie}}(w))$ and*
$$k_{\mathrm{tie}}(v_1, v_2) := \begin{cases} (\{a\}, \{b\}) & \text{if } v_1 \equiv 0 \text{ and } v_2 \equiv 0, \\ (\{a, b\}, \emptyset) & \text{if } (v_1, v_2) \neq (0, 0) \text{ and } v_1(\{a, b\}) \ge v_2(\{a, b\}), \\ (\emptyset, \{a, b\}) & \text{otherwise.} \end{cases}$$
*Then $m$ is truthful on the entire domain, yet $k_{\mathrm{tie}}$ is not maximal in its full range $\mathcal{O}_{\mathrm{full}} = \{(\{a\}, \{b\}), (\{a, b\}, \emptyset), (\emptyset, \{a, b\})\}$, even on $\tilde{V}_M$.*

**Proof.** *Truthfulness:* Fix $v_2$ and true type $v_1$ of agent $1$. If $v_2 \not\equiv 0$, then no report $w_1$ triggers $(\{a\}, \{b\})$, so agent $1$'s report chooses between $(\{a, b\}, \emptyset)$ and $(\emptyset, \{a, b\})$, and truthful reporting attains $\max(v_1(\{a, b\}), v_2(\{a, b\}))$, the maximum welfare over both allocations. If $v_2 \equiv 0$ and $v_1 \equiv 0$, every allocation has welfare $0$. If $v_2 \equiv 0$ and $v_1 \not\equiv 0$, truthful reporting yields $(\{a, b\}, \emptyset)$ with welfare $v_1(\{a, b\})$, while any other report yields at most $\max(v_1(\{a\}), v_1(\{a, b\}), 0) = v_1(\{a, b\})$ by free disposal. Now fix $v_1$ and true type $v_2$ of agent $2$ (noting the asymmetric tie-break $v_1(\{a, b\}) \ge v_2(\{a, b\})$): if $v_1 \not\equiv 0$, then no report $w_2$ triggers $(\{a\}, \{b\})$ and truthful reporting attains $\max(v_1(\{a, b\}), v_2(\{a, b\}))$; if $v_1 \equiv 0$ and $v_2 \equiv 0$, every allocation has welfare $0$; if $v_1 \equiv 0$ and $v_2 \not\equiv 0$, then by free disposal $v_2(\{a, b\}) > 0 = v_1(\{a, b\})$ (strict inequality), so truthful reporting yields $(\emptyset, \{a, b\})$ with welfare $v_2(\{a, b\})$, while any other report yields at most $\max(v_2(\{b\}), v_2(\{a, b\}), 0) = v_2(\{a, b\})$ by free disposal.

*Failure of maximality in $\mathcal{O}_{\mathrm{full}}$:* For $M \ge 400$ (or scaled by $M/400$ for any $M > 0$), take the explicit tie-free profile $v_1(\{a\}) = 300$, $v_1(\{b\}) = 100$, $v_1(\{a, b\}) = 301$ and $v_2(\{a\}) = 7$, $v_2(\{b\}) = 200$, $v_2(\{a, b\}) = 202$. All $9$ partial-allocation welfares ($0, 300, 100, 301, 7, 200, 202, 500, 107$) are pairwise distinct, so $v \in \tilde{V}_{400}$ (resp. $(M/400) v \in \tilde{V}_M$). Yet $(v_1, v_2) \neq (0, 0)$ and $v_1(\{a, b\}) = 301 > 202 = v_2(\{a, b\})$, so $k_{\mathrm{tie}}(v) = (\{a, b\}, \emptyset)$ achieves welfare $301 < 500 = g(v, (\{a\}, \{b\}))$ with $(\{a\}, \{b\}) \in \mathcal{O}_{\mathrm{full}}$. $\square$

*(This confirms that $\tilde{V}$ cannot be dropped from the definition $\mathcal{O} = k(\tilde{V})$ in Theorem 3.2, while Corollary 1 continues to hold on all of $V_M$ via $\mathcal{O} = k(\tilde{V}_M)$. Note that Proposition 1 does not settle whether Corollary 3.7 holds on discrete type spaces such as $\{0, 1, \dots, K\}^{2^S}$.)*
