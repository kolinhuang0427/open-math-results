# Complete Proofs for `lopez-ortiz-jair4360-contract-avg-rand` (`n3-atk-10`)

- **Target:** Alejandro López-Ortiz, Spyros Angelopoulos, and Angèle M. Hamel, *Optimal Scheduling of Contract Algorithms for Anytime Problem-Solving*, *JAIR* **51** (2014), 533–554 (`doi:10.1613/jair.4360`), §5 (*Conclusion*, pp. 552–553), checked against the publisher VoR PDF (`22` pp., `393,138` bytes, SHA-256 `25c81f9a4f717843801c0d6bb3e987c2f9de4c45e534b2152592ad1e945bec7c`).
- **Scope note:** `TARGET.md` and root `verify.py` are left untouched. Companion exact verifier: `notes/n3-atk-10-verify.py` (stdlib `ast` and `sys` only; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise operations).

---

## Summary of Results and Honest Scope

JAIR 2014 §5 (pp. 552–553) poses two open problems:

1. **Randomized contract scheduling (completely settled for all $m, n \ge 1$ under both standard oblivious-adversary metrics):**
   - **Theorem 1 ($R_1(X) = \sup_{p, T} T / \mathbb{E}[\ell_X(p, T)]$):** For every pair of integers $m, n \ge 1$,
     $$R_1^*(m, n) = \inf_{b > 1} \frac{n\, b^{m+n} \ln b}{(b^m - 1)(b^n - 1)}.$$
   - **Theorem 2 ($R_2(X) = \sup_{p, T} \mathbb{E}[T / \ell_X(p, T)]$):** For every pair of integers $m, n \ge 1$,
     $$R_2^*(m, n) = \inf_{b > 1} \frac{b^m (b^n - 1)}{n (b^m - 1) \ln b}.$$
   - Both bounds are attained (at the unique minimizing base $b^* > 1$) by a randomized cyclic exponential schedule, and both lower bounds hold across *all* feasible randomized schedules (arbitrary random contract lengths, random processor and problem assignments, non-cyclic, non-monotone, overlapping same-problem runs, simultaneous completions, idle time, and Zeno schedules), in both the bi-infinite and one-sided $[0, \infty)$ models, and asymptotically for every tail $T \ge t_0 > 0$.
   - *Prior-art attribution:* For $R_1$, the $(m = 1, n \ge 1)$ upper bound is due to Angelopoulos (`arXiv:1504.07168v1` / *IJCAI* 2015 / *J. Sched.* 2021, `doi:10.1007/s10951-021-00712-8`), and the matching $(m = 1, n = 1)$ lower bound ($R_1^*(1, 1) \approx 2.4554$) was established by Zaakour, Degryse, Dürr, Perchet, and Angelopoulos (`arXiv:2612.43210v1`, 2026-12-22), whose Conclusion explicitly leaves $n \ge 2$ and $m \ge 2$ open (and notes on §1 that multi-algorithm and multi-processor settings were previously studied only for deterministic schedules). Thus Theorem 1 resolves all open $(1, n)$ lower bounds ($n \ge 2$) and all open $(m, n)$ upper and lower bounds ($m \ge 2, n \ge 1$), while Theorem 2 gives the corresponding tight characterization for $R_2$ for all $m, n \ge 1$ (including $R_2^*(1, 1) = e$).
   - *Not claimed here:* Adaptive-problem adversaries (e.g., $\sup_T T / \mathbb{E}[\min_p \ell_X(p, T)]$) and known non-uniform priors on interruption times and problems (the separate third remark on p. 553).

2. **Average-case acceleration ratio (settled for all $(m, 1)$ with $m \ge 1$, and for $(1, 2)$, across *all* deterministic schedules including non-cyclic):**
   - Under JAIR 2014 §4's uniform-interruption metric $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha]$ (Eq. (8), p. 550) and identically under the footnote-2 refinement $\limsup_{U \to \infty} \mathbb{E}_{[G_{n-1}, U]}[\alpha]$:
   - **Theorem 3 (all $m \ge 1, n = 1$):** Every valid deterministic schedule on $m$ processors for $n = 1$ problem (arbitrary non-cyclic, non-monotone, overlapping, or idle-time schedule) satisfies
     $$\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] \ge A^*(m, 1) := \inf_{b > 1} A(m, 1, b) = \frac{b_m^m (b_m + 1)}{2(b_m^m - 1)},$$
     where $b_m > 1$ is the unique root of $b^{m+1} - (m + 1)b - m = 0$ (e.g., $b_1 = 1 + \sqrt{2}$, $A^*(1, 1) = \frac{3}{2} + \sqrt{2}$, recovering and extending `notes/scout-5-m1n1-exact-proof.md`; $b_2 = 2$, $A^*(2, 1) = 2$), attained by the cyclic exponential schedule $d_i = b_m^i$.
   - **Theorem 4 ($(m, n) = (1, 2)$, all deterministic schedules):** Every valid deterministic schedule on $m = 1$ processor for $n = 2$ problems—whether cyclic or arbitrarily non-cyclic, non-monotone, or idle-time—satisfies
     $$\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] \ge C_2 := \frac{71 + 17\sqrt{17}}{32} \approx 4.40915,$$
     attained by the cyclic exponential schedule with $b = \frac{3 + \sqrt{17}}{4} \approx 1.78078$. (The cyclic reduction, Lemma 4.1, uses a bounded rational potential with an entirely self-contained univariate algebraic proof in $\mathbb{Q}(\sqrt{17})$; extending to arbitrary non-cyclic schedules adds a 2-line AM–GM symmetry check, Lemma 4.2, plus Lemma 4.3, which combines three hand-checkable analytic cutoffs with a 229-cell exact pure-integer interval-arithmetic certificate.)
   - *Still open:* Average-case optimality for $(m, n)$ with $n \ge 3$ ($m \ge 1$) and $n = 2$ ($m \ge 2$). (And nothing in this file is formalized in Lean 4.)

---

## Preliminaries and Model

Fix integers $m \ge 1$ (identical processors $\mathcal{M} = \{0, \dots, m - 1\}$) and $n \ge 1$ (problem instances $\mathcal{P} = \{0, \dots, n - 1\}$). A **deterministic schedule** $A$ is a countable set of non-preemptive contracts $c = (p_c, \pi_c, s_c, d_c)$ with $p_c \in \mathcal{P}$, $\pi_c \in \mathcal{M}$, start time $s_c \ge 0$, length $d_c > 0$, and finish time $f_c := s_c + d_c$, such that any two distinct contracts $c \ne c'$ assigned to the same processor ($\pi_c = \pi_{c'}$) have disjoint open intervals $(s_c, f_c) \cap (s_{c'}, f_{c'}) = \emptyset$. For $p \in \mathcal{P}$ and $t > 0$, define
$$\ell_A(p, t) := \sup\bigl(\{0\} \cup \{d_c : c \in A,\; p_c = p,\; f_c \le t\}\bigr) \in [0, t].$$
(Since $s_c \ge 0$ implies $d_c \le f_c \le t$, we always have $\ell_A(p, t) \le t$, and $t \mapsto \ell_A(p, t)$ is nondecreasing and right-continuous.) A **randomized schedule** $X$ is a probability space $(\Omega, \mathcal{F}, \mathbb{P})$ of deterministic schedules $A_\omega$ such that $\omega \mapsto \ell_{A_\omega}(p, t)$ is measurable for every $(p, t) \in \mathcal{P} \times (0, \infty)$; by right-continuity in $t$, $\ell_{A_\omega}(p, t) = \lim_{N \to \infty} \ell_{A_\omega}(p, \lceil Nt \rceil / N)$, so $(\omega, t) \mapsto \ell_{A_\omega}(p, t)$ is jointly measurable and Tonelli's theorem applies to every nonnegative transformation of $\ell_X$.

Note that our definition covers both **one-sided** schedules (starting at $t = 0$ with $i \in \mathbb{Z}_{\ge 0}$) and **bi-infinite** schedules on $(0, \infty)$ (indexed by $i \in \mathbb{Z}$ with $\sum_{j \le i} d_j < \infty$, as in `arXiv:2612.43210v1`), as well as idle time, non-monotone contract lengths, simultaneous completions across different processors, overlapping contracts on the same problem, and Zeno accumulations.

### Randomized Exponential Schedule $X_b$

For any real $b > 1$, sample $\varepsilon \sim \mathrm{Unif}[0, 1)$ and $r \sim \mathrm{Unif}\{0, \dots, n - 1\}$ independently. Define the **bi-infinite** schedule $X_b^{\mathrm{bi}}$ to consist of, for each $i \in \mathbb{Z}$, a contract of length $d_i = b^{i + \varepsilon}$ on processor $\pi_i = i \bmod m$ for problem $p_i = (i + r) \bmod n$, with finish time
$$G_i^{\mathrm{bi}}(\varepsilon) := \sum_{j = 0}^{\infty} b^{i - jm + \varepsilon} = \frac{b^{i + m + \varepsilon}}{b^m - 1}$$
and start time $s_i^{\mathrm{bi}} = G_i^{\mathrm{bi}}(\varepsilon) - d_i = G_{i - m}^{\mathrm{bi}}(\varepsilon) > 0$. Define the **one-sided** schedule $X_b^{\mathrm{fin}}$ to run the exact same contracts for $i \in \mathbb{Z}_{\ge 0}$ back-to-back starting at $t = 0$ on each processor, with finish times
$$G_i^{\mathrm{fin}}(\varepsilon) := \sum_{j = 0}^{\lfloor i/m \rfloor} b^{i - jm + \varepsilon} = \frac{b^{i + m + \varepsilon} - b^{(i \bmod m) + \varepsilon}}{b^m - 1} < G_i^{\mathrm{bi}}(\varepsilon).$$
Both schedules are feasible and non-idle.

**Lemma 0 (Distribution of $\ell_{X_b}(p, T)$).** *Fix $b > 1$.*
1. *For every $p \in \mathcal{P}$ and every $T > 0$, $\ell_{X_b^{\mathrm{bi}}}(p, T) = T \frac{b^m - 1}{b^m} b^{-U}$ where $U \sim \mathrm{Unif}[0, n)$.*
2. *Set $T_0(b) := \sup_{\varepsilon \in [0, 1)} G_{n-1}^{\mathrm{fin}}(\varepsilon) = \frac{b^{m+n} - b^{((n-1) \bmod m) + 1}}{b^m - 1}$. For every $p \in \mathcal{P}$ and every $T \ge T_0(b)$, we have $\ell_{X_b^{\mathrm{fin}}}(p, T) \ge \ell_{X_b^{\mathrm{bi}}}(p, T)$ pointwise (for every $(\varepsilon, r)$).*

*Proof.*
(1) Both $G_i^{\mathrm{bi}}(\varepsilon)$ and $d_i$ are strictly increasing in $i \in \mathbb{Z}$. Contract $i$ has problem tag $p$ iff $i = kn + s$ ($k \in \mathbb{Z}$), where $s := (p - r) \bmod n \in \{0, \dots, n - 1\}$. Since $r$ is uniform on $\{0, \dots, n - 1\}$ and independent of $\varepsilon \sim \mathrm{Unif}[0, 1)$, $Z := s + \varepsilon \sim \mathrm{Unif}[0, n)$. Put $w := \log_b\!\bigl(T(b^m - 1)/b^m\bigr) \in \mathbb{R}$. Then $G_{kn + s}^{\mathrm{bi}}(\varepsilon) \le T \iff kn + Z \le w$. The unique largest such $k \in \mathbb{Z}$ yields $U := w - (kn + Z) \in [0, n)$ with $U \equiv w - Z \pmod n$. Since $z \mapsto (w - z) \bmod n$ preserves normalized Lebesgue measure on $\mathbb{R}/n\mathbb{Z}$, $U \sim \mathrm{Unif}[0, n)$, and $\ell_{X_b^{\mathrm{bi}}}(p, T) = b^{kn + Z} = b^{w - U} = T \frac{b^m - 1}{b^m} b^{-U}$.

(2) First observe that $G_i^{\mathrm{fin}}(\varepsilon) < G_{i+1}^{\mathrm{fin}}(\varepsilon)$ for all $i \ge 0$: if $i \bmod m \le m - 2$, then $(b^m - 1)(G_{i+1}^{\mathrm{fin}} - G_i^{\mathrm{fin}}) = b^\varepsilon (b - 1)(b^{i+m} - b^{i \bmod m}) > 0$; if $i \bmod m = m - 1$, it equals $b^\varepsilon(b^{i+m}(b - 1) + b^{m-1} - 1) > 0$. Let $T \ge T_0(b)$ and let $k \in \mathbb{Z}$ be the largest integer with $G_{kn + s}^{\mathrm{bi}}(\varepsilon) \le T$. If $k \ge 0$, then contract $i = kn + s \ge 0$ lies in $X_b^{\mathrm{fin}}$ and finishes at $G_i^{\mathrm{fin}}(\varepsilon) < G_i^{\mathrm{bi}}(\varepsilon) \le T$, giving $\ell_{X_b^{\mathrm{fin}}}(p, T) \ge b^{kn + s + \varepsilon} = \ell_{X_b^{\mathrm{bi}}}(p, T)$. If $k \le -1$, then contract $s \in \{0, \dots, n - 1\}$ lies in $X_b^{\mathrm{fin}}$ and satisfies $G_s^{\mathrm{fin}}(\varepsilon) \le G_{n-1}^{\mathrm{fin}}(\varepsilon) < T_0(b) \le T$, giving $\ell_{X_b^{\mathrm{fin}}}(p, T) \ge b^{s + \varepsilon} > b^{kn + s + \varepsilon} = \ell_{X_b^{\mathrm{bi}}}(p, T)$. $\square$

### Auxiliary Functions $\psi$ and $\sigma$

For $t > 0$, define
$$\psi(t) := \frac{t}{e^t - 1}, \qquad \sigma(t) := \frac{t}{1 - e^{-t}} = t + \psi(t).$$
- Since $e^{-t} > 1 - t$ for all $t > 0$, we have $(1 - t)e^t < 1$, so $\psi'(t) = \frac{(1 - t)e^t - 1}{(e^t - 1)^2} < 0$. Thus $\psi$ is strictly decreasing on $(0, \infty)$ with $\lim_{t \to 0^+} \psi(t) = 1$ and $\lim_{t \to \infty} \psi(t) = 0$.
- Since $e^t > 1 + t$ for all $t > 0$, $\sigma'(t) = 1 + \psi'(t) = \frac{e^t(e^t - 1 - t)}{(e^t - 1)^2} > 0$. Thus $\sigma$ is strictly increasing on $(0, \infty)$ with $\lim_{t \to 0^+} \sigma(t) = 1$ and $\lim_{t \to \infty} \sigma(t) = +\infty$.

---

## Theorem 1: Tight Randomized Bound for ALL $(m, n)$ under $R_1$

**Theorem 1.** *For all integers $m, n \ge 1$, the function $\varphi(x) := \frac{(1 - e^{-mx})(1 - e^{-nx})}{x}$ attains a unique global maximum $\alpha_{m, n} = \varphi(x^*) > 0$ on $(0, \infty)$ at the unique root $x^* > 0$ of $\psi(mx^*) + \psi(nx^*) = 1$. Set $b^* := e^{x^*} > 1$ and*
$$R_1^*(m, n) := \frac{n}{\alpha_{m, n}} = \inf_{b > 1} \frac{n\, b^{m+n} \ln b}{(b^m - 1)(b^n - 1)}.$$
1. *(Upper bound.)* *The schedule $X_{b^*}^{\mathrm{bi}}$ satisfies $\frac{T}{\mathbb{E}[\ell_{X_{b^*}^{\mathrm{bi}}}(p, T)]} = R_1^*(m, n)$ for every $p \in \mathcal{P}$ and every $T > 0$; the one-sided schedule $X_{b^*}^{\mathrm{fin}}$ satisfies $\frac{T}{\mathbb{E}[\ell_{X_{b^*}^{\mathrm{fin}}}(p, T)]} \le R_1^*(m, n)$ for every $p \in \mathcal{P}$ and every $T \ge T_0(b^*)$ (and for arbitrarily small $T \ge \delta T_0(b^*)$ upon scaling all contract lengths by $\delta > 0$).*
2. *(Lower bound.)* *Every randomized schedule $X$ (with convention $T/0 = +\infty$) satisfies, for every $t_0 > 0$,*
   $$\sup_{p \in \mathcal{P},\; T \ge t_0} \frac{T}{\mathbb{E}[\ell_X(p, T)]} \ge R_1^*(m, n),$$
   *and hence also $\limsup_{T \to \infty} \max_{p \in \mathcal{P}} \frac{T}{\mathbb{E}[\ell_X(p, T)]} \ge R_1^*(m, n)$.*

*Proof.*
**Existence and uniqueness of $x^*$.** For $x > 0$, substituting $b = e^x$ gives $\frac{(b^m - 1)(b^n - 1)}{n b^{m+n} \ln b} = \frac{\varphi(x)}{n}$. Moreover, $\frac{d}{dx} \ln \varphi(x) = \frac{m}{e^{mx} - 1} + \frac{n}{e^{nx} - 1} - \frac{1}{x} = \frac{1}{x}(\psi(mx) + \psi(nx) - 1)$. Since $\psi$ is continuous and strictly decreasing from $1$ to $0$, $\psi(mx) + \psi(nx) - 1$ is strictly decreasing from $1$ (at $0^+$) to $-1$ (at $+\infty$), giving a unique root $x^* > 0$, which is the unique global maximizer of $\varphi$.

**Part 1 (Upper bound).** By Lemma 0(1), for any $b > 1$, $p \in \mathcal{P}$, and $T > 0$,
$$\frac{\mathbb{E}[\ell_{X_b^{\mathrm{bi}}}(p, T)]}{T} = \frac{b^m - 1}{n b^m} \int_0^n b^{-u}\,du = \frac{(b^m - 1)(1 - b^{-n})}{n b^m \ln b} = \frac{(b^m - 1)(b^n - 1)}{n b^{m+n} \ln b}.$$
Setting $b = b^*$ yields equality $R_1^*(m, n)$, and Lemma 0(2) yields the bound for $X_{b^*}^{\mathrm{fin}}$.

**Part 2 (Lower bound).** First establish the key pointwise inequality. Put $\theta_1 := \psi(mx^*) \in (0, 1)$ and $\theta_2 := \psi(nx^*) \in (0, 1)$, so $\theta_1 + \theta_2 = 1$. For any $\theta \in (0, 1)$ and the unique $t_\theta > 0$ with $\psi(t_\theta) = \theta$, set $h_\theta(t) := \frac{(1 - e^{-t})^{1/\theta}}{t}$ on $(0, \infty)$. Then $\frac{d}{dt} \ln h_\theta(t) = \frac{1}{t}(\theta^{-1}\psi(t) - 1)$, which is positive on $(0, t_\theta)$ and negative on $(t_\theta, \infty)$. Thus $h_\theta(t) \le h_\theta(t_\theta)$ for all $t > 0$, i.e., $\bigl(\frac{1 - e^{-t}}{1 - e^{-t_\theta}}\bigr)^{1/\theta} \le \frac{t}{t_\theta}$ for all $t \ge 0$ (trivially at $t = 0$). By Young's inequality $uv \le \theta_1 u^{1/\theta_1} + \theta_2 v^{1/\theta_2}$ ($u, v \ge 0$), for all $P, Q \ge 0$:
$$\begin{aligned}
(1 - e^{-P})(1 - e^{-Q})
&\le (1 - e^{-mx^*})(1 - e^{-nx^*})\left[\theta_1\left(\frac{1 - e^{-P}}{1 - e^{-mx^*}}\right)^{1/\theta_1} + \theta_2\left(\frac{1 - e^{-Q}}{1 - e^{-nx^*}}\right)^{1/\theta_2}\right] \\
&\le (1 - e^{-mx^*})(1 - e^{-nx^*})\left(\frac{\theta_1 P}{m x^*} + \frac{\theta_2 Q}{n x^*}\right)
= \alpha_{m, n}\left(\frac{\theta_1}{m} P + \frac{\theta_2}{n} Q\right). \tag{1}
\end{aligned}$$

Now fix $t_0 > 0$ and any $U > 1$, and consider any deterministic schedule $A$. Rescaling all start times and lengths by $1/t_0$ produces a feasible schedule $\tilde{A}$ with $\ell_A(p, t_0 t)/(t_0 t) = \ell_{\tilde{A}}(p, t)/t$; we bound $J_1(\tilde{A}) := \sum_{p \in \mathcal{P}} \int_1^U \frac{\ell_{\tilde{A}}(p, t)}{t^2}\,dt$.

Let $\mathcal{C}_{\ge 1/2}$ be the set of contracts in $\tilde{A}$ with $d_c \ge 1/2$ and $f_c \in (1, U]$. Because contracts on each processor are disjoint and lie in $[0, U]$, $|\mathcal{C}_{\ge 1/2}| \le 2 m U < \infty$. For $p \in \mathcal{P}$ and $t \in [1, U]$, define $\tilde{\ell}(p, t) := \max(\{0\} \cup \{d_c : c \in \mathcal{C}_{\ge 1/2},\; p_c = p,\; f_c \le t\})$. Every contract $c \in \tilde{A}$ for problem $p$ with $f_c \le t$ satisfies either $f_c \le 1$ (so $d_c \le f_c \le 1$), or $d_c < 1/2 < 1$, or $c \in \mathcal{C}_{\ge 1/2}$ (so $d_c \le \tilde{\ell}(p, t)$); hence $\ell_{\tilde{A}}(p, t) \le 1 + \tilde{\ell}(p, t)$ for all $t \in [1, U]$.

For each $p \in \mathcal{P}$, $\tilde{\ell}(p, \cdot)$ is a nondecreasing, right-continuous step function on $[1, U]$ with finitely many strict jump times $1 < f_{p, 1} < \dots < f_{p, k_p} \le U$; at each $f_{p, r}$, pick one contract $c_{p, r} \in \mathcal{C}_{\ge 1/2}$ with $p_c = p$, $f_c = f_{p, r}$, and $d_c = \tilde{\ell}(p, f_{p, r})$. Let $\mathcal{R} := \{c_{p, r} : p \in \mathcal{P},\; 1 \le r \le k_p\}$, and index $\mathcal{R} = \{c_1, \dots, c_M\}$ so that $1 < y_1 \le y_2 \le \dots \le y_M \le U$ (breaking ties arbitrarily), writing $c_i = (p_i, \pi_i, s_i, d_i)$ and $y_i = s_i + d_i$. Set $x_k := \ln(y_k / y_{k-1}) \ge 0$ for $k = 2, \dots, M$, so $\sum_{k=2}^M x_k = \ln(y_M / y_1) \le \ln U$ (for $M \ge 2$).

Let $I^*$ be the set of indices $i \in \{1, \dots, M\}$ having both a smaller index with the same processor and a larger index with the same problem; for $i \in I^*$, let $h(i) := \max\{r < i : \pi_r = \pi_i\}$ and $j(i) := \min\{r > i : p_r = p_i\}$.
- For each $p$, $\int_1^U \frac{1}{t^2}\,dt \le 1$, contributing at most $n$ total.
- For each $i \in \{1, \dots, M\}$, contract $c_i$ determines $\tilde{\ell}(p_i, \cdot)$ on $[y_i, y_{j(i)})$ (or $[y_i, U]$ if $c_i$ is the last record contract of $p_i$), contributing at most $d_i / y_i \le 1$. At most $m$ indices have no $h(i)$ (the first in $\mathcal{R}$ on each processor) and at most $n$ indices have no $j(i)$ (the last in $\mathcal{R}$ on each problem), contributing at most $m + n$ total.
- For $i \in I^*$, since $c_{h(i)}$ and $c_i$ share processor $\pi_i$, are distinct, and satisfy $y_{h(i)} \le y_i$, disjointness of $(s_{h(i)}, y_{h(i)})$ and $(s_i, y_i)$ forces $y_{h(i)} \le s_i < y_i$, so $d_i = y_i - s_i \le y_i - y_{h(i)}$. Also $y_{j(i)} > y_i$ since jump times of $p_i$ are strictly increasing. Setting $P_i := \sum_{k = h(i) + 1}^i x_k = \ln(y_i / y_{h(i)}) > 0$ and $Q_i := \sum_{k = i + 1}^{j(i)} x_k = \ln(y_{j(i)} / y_i) > 0$, we get
  $$d_i\!\left(\frac{1}{y_i} - \frac{1}{y_{j(i)}}\right) \le (y_i - y_{h(i)})\!\left(\frac{1}{y_i} - \frac{1}{y_{j(i)}}\right) = \left(1 - \frac{y_{h(i)}}{y_i}\right)\!\left(1 - \frac{y_i}{y_{j(i)}}\right) = (1 - e^{-P_i})(1 - e^{-Q_i}).$$

For each fixed processor $\pi \in \mathcal{M}$, the integer intervals $(h(i), i] \cap \mathbb{Z}$ over $i \in I^*$ with $\pi_i = \pi$ are pairwise disjoint subsets of $\{2, \dots, M\}$, so $\sum_{i \in I^*} P_i \le m \sum_{k=2}^M x_k$. Similarly, for each fixed problem $p \in \mathcal{P}$, the integer intervals $(i, j(i)] \cap \mathbb{Z}$ over $i \in I^*$ with $p_i = p$ are pairwise disjoint subsets of $\{2, \dots, M\}$, so $\sum_{i \in I^*} Q_i \le n \sum_{k=2}^M x_k$. Summing (1) over $i \in I^*$ (and noting the trivial case $M \le 1$ gives $I^* = \emptyset$):
$$\sum_{i \in I^*} (1 - e^{-P_i})(1 - e^{-Q_i}) \le \alpha_{m, n}\!\left(\frac{\theta_1}{m} \cdot m + \frac{\theta_2}{n} \cdot n\right)\sum_{k=2}^M x_k = \alpha_{m, n} \sum_{k=2}^M x_k \le \alpha_{m, n} \ln U.$$
Hence $J_1(\tilde{A}) \le m + 2n + \alpha_{m, n} \ln U$ uniformly over all deterministic schedules $A$. Averaging over $p \sim \mathrm{Unif}(\mathcal{P})$ and $T$ with log-uniform density $\frac{1}{T \ln U}$ on $[t_0, t_0 U]$, Tonelli's theorem yields
$$\inf_{p \in \mathcal{P},\; T \ge t_0} \mathbb{E}_X\!\left[\frac{\ell_X(p, T)}{T}\right] \le \mathbb{E}_X\!\left[\frac{J_1(\tilde{A})}{n \ln U}\right] \le \frac{\alpha_{m, n}}{n} + \frac{m + 2n}{n \ln U}.$$
Letting $U \to \infty$ gives $\inf_{p, T \ge t_0} \mathbb{E}_X[\ell_X(p, T)/T] \le \alpha_{m, n}/n$; taking reciprocals yields $\sup_{p, T \ge t_0} T / \mathbb{E}_X[\ell_X(p, T)] \ge n / \alpha_{m, n} = R_1^*(m, n)$. $\square$

*Remark (exact symmetries & values).* Directly from the formula, $R_1^*(km, kn) = R_1^*(m, n)$ for all $k \ge 1$ (substituting $b \mapsto b^{1/k}$), $R_1^*(m, m) = R_1^*(1, 1) \approx 2.4554$, and $m R_1^*(m, n) = n R_1^*(n, m)$ (e.g., $R_1^*(1, 2) \in (3.631, 3.633)$, $R_1^*(2, 1) \in (1.815, 1.817)$, $R_1^*(2, 3) \in (3.053, 3.056)$, $R_1^*(3, 2) \in (2.035, 2.038)$, certified in `n3-atk-10-verify.py`).

---

## Theorem 2: Tight Randomized Bound for ALL $(m, n)$ under $R_2$

**Theorem 2.** *For all integers $m, n \ge 1$, the function $\gamma(x) := \frac{e^{nx} - 1}{x(1 - e^{-mx})}$ attains a unique global minimum $\gamma^* = \gamma(x^*) > 0$ on $(0, \infty)$ at the unique root $x^* > 0$ of $\sigma(nx^*) - \psi(mx^*) = 1$. Set $b^* := e^{x^*} > 1$ and*
$$R_2^*(m, n) := \frac{\gamma^*}{n} = \inf_{b > 1} \frac{b^m (b^n - 1)}{n (b^m - 1) \ln b}.$$
1. *(Upper bound.)* *The schedule $X_{b^*}^{\mathrm{bi}}$ satisfies $\mathbb{E}\!\left[\frac{T}{\ell_{X_{b^*}^{\mathrm{bi}}}(p, T)}\right] = R_2^*(m, n)$ for every $p \in \mathcal{P}$ and $T > 0$; $X_{b^*}^{\mathrm{fin}}$ satisfies $\mathbb{E}\!\left[\frac{T}{\ell_{X_{b^*}^{\mathrm{fin}}}(p, T)}\right] \le R_2^*(m, n)$ for every $p \in \mathcal{P}$ and $T \ge T_0(b^*)$.*
2. *(Lower bound.)* *Every randomized schedule $X$ satisfies, for every $t_0 > 0$,*
   $$\sup_{p \in \mathcal{P},\; T \ge t_0} \mathbb{E}\!\left[\frac{T}{\ell_X(p, T)}\right] \ge R_2^*(m, n).$$

*Proof.*
**Existence and uniqueness of $x^*$.** With $b = e^x$, $\frac{b^m(b^n - 1)}{n(b^m - 1)\ln b} = \frac{\gamma(x)}{n}$. We have $\frac{d}{dx} \ln \gamma(x) = \frac{1}{x}(\sigma(nx) - \psi(mx) - 1)$, which is strictly increasing in $x$ from $1 - 1 - 1 = -1$ (at $0^+$) to $+\infty$ (at $+\infty$), yielding a unique root and global minimizer $x^* > 0$.

**Part 1 (Upper bound).** By Lemma 0(1), for any $b > 1$, $p \in \mathcal{P}$, and $T > 0$,
$$\mathbb{E}\!\left[\frac{T}{\ell_{X_b^{\mathrm{bi}}}(p, T)}\right] = \frac{b^m}{n(b^m - 1)} \int_0^n b^u\,du = \frac{b^m (b^n - 1)}{n(b^m - 1) \ln b}.$$
Setting $b = b^*$ gives equality, and Lemma 0(2) yields $T / \ell_{X_{b^*}^{\mathrm{fin}}}(p, T) \le T / \ell_{X_{b^*}^{\mathrm{bi}}}(p, T)$ pointwise for $T \ge T_0(b^*)$.

**Part 2 (Lower bound).** Put $\alpha := \sigma(nx^*) > 1$ and $\beta := \psi(mx^*) \in (0, 1)$, so $\alpha - \beta = 1$.
- For $Q > 0$, $\frac{d}{dQ}\ln\frac{e^Q - 1}{Q^\alpha} = \frac{1}{Q}(\sigma(Q) - \alpha)$, which is $< 0$ on $(0, nx^*)$ and $> 0$ on $(nx^*, \infty)$, so $\frac{e^Q - 1}{e^{nx^*} - 1} \ge \bigl(\frac{Q}{nx^*}\bigr)^\alpha$.
- For $P > 0$, $\frac{d}{dP}\ln\frac{1 - e^{-P}}{P^\beta} = \frac{1}{P}(\psi(P) - \beta)$, which is $> 0$ on $(0, mx^*)$ and $< 0$ on $(mx^*, \infty)$, so $\frac{1 - e^{-P}}{1 - e^{-mx^*}} \le \bigl(\frac{P}{mx^*}\bigr)^\beta$.

Dividing the two inequalities and applying weighted AM–GM with weights $\frac{1}{\alpha} + \frac{\beta}{\alpha} = 1$, we get for all $P, Q > 0$:
$$\frac{Q}{nx^*} = \left(\frac{(Q/(nx^*))^\alpha}{(P/(mx^*))^\beta}\right)^{1/\alpha}\left(\frac{P}{mx^*}\right)^{\beta/\alpha} \le \frac{1}{\alpha}\frac{(Q/(nx^*))^\alpha}{(P/(mx^*))^\beta} + \frac{\beta}{\alpha}\frac{P}{mx^*},$$
whence $\frac{(Q/(nx^*))^\alpha}{(P/(mx^*))^\beta} \ge \alpha \frac{Q}{nx^*} - \beta \frac{P}{mx^*}$, and therefore
$$\frac{e^Q - 1}{1 - e^{-P}} \ge \frac{e^{nx^*} - 1}{1 - e^{-mx^*}}\left(\alpha \frac{Q}{nx^*} - \beta \frac{P}{mx^*}\right) = \gamma^*\!\left(\frac{\alpha}{n} Q - \frac{\beta}{m} P\right). \tag{2}$$

Fix $t_0 > 0$ and choose $U$ large enough that $L := 2 + \gamma^* \ln U$ satisfies $2 L^2 < U$ (hence $2 < 2L < U/L < U$). For any deterministic schedule $A$, rescale by $1/t_0$ to obtain $\tilde{A}$ and put $S(\tilde{A}) := \sum_{p \in \mathcal{P}} \int_1^U \frac{1}{\ell_{\tilde{A}}(p, t)}\,dt \in [0, +\infty]$. If $S(\tilde{A}) \ge \gamma^* \ln U$, the desired lower bound below holds trivially. Assume $S(\tilde{A}) < \gamma^* \ln U$.

1. For every $p \in \mathcal{P}$, $\ell_{\tilde{A}}(p, 2) > 0$ (otherwise $\ell_{\tilde{A}}(p, t) = 0$ on $[1, 2]$, forcing $S(\tilde{A}) = +\infty$). Thus every strict-jump record contract of $p$ finishing in $(2, U]$ has length $> \ell_{\tilde{A}}(p, 2) > 0$, so there are finitely many such jumps; pick one contract of maximal length at each strict jump time of $\ell_{\tilde{A}}(p, \cdot)$ in $(2, U]$, take the union $\mathcal{R}$ over all $p \in \mathcal{P}$, and order $\mathcal{R} = \{c_1, \dots, c_M\}$ by finish times $2 < y_1 \le \dots \le y_M \le U$.
2. Every $p \in \mathcal{P}$ has a record contract in $\mathcal{R}$ finishing in $(2, 2L]$: otherwise $\ell_{\tilde{A}}(p, t) = \ell_{\tilde{A}}(p, 2) \le 2$ for all $t \in [2, 2L]$, giving $S(\tilde{A}) \ge \frac{2L - 2}{2} = L - 1 > \gamma^* \ln U$, contradiction.
3. Every $p \in \mathcal{P}$ has a record contract in $\mathcal{R}$ finishing in $(U/L, U]$: otherwise $\ell_{\tilde{A}}(p, t) = \ell_{\tilde{A}}(p, U/L) \le U/L$ for all $t \in [U/L, U]$, giving $S(\tilde{A}) \ge \frac{U - U/L}{U/L} = L - 1 > \gamma^* \ln U$, contradiction.

Let $I_{\mathrm{succ}} \subseteq \{1, \dots, M\}$ be the indices $i$ having a successor $j(i) := \min\{r > i : p_r = p_i\}$, and let $I^* \subseteq I_{\mathrm{succ}}$ be those also having a predecessor $h(i) := \max\{r < i : \pi_r = \pi_i\}$. Set $Q_i := \ln(y_{j(i)} / y_i) > 0$ for $i \in I_{\mathrm{succ}}$, and $P_i := \ln(y_i / y_{h(i)}) > 0$ for $i \in I^*$.
- For each $i \in I^*$, $d_i \le y_i - y_{h(i)}$, so $\int_{y_i}^{y_{j(i)}} \frac{dt}{\ell_{\tilde{A}}(p_i, t)} = \frac{y_{j(i)} - y_i}{d_i} \ge \frac{y_{j(i)}/y_i - 1}{1 - y_{h(i)}/y_i} = \frac{e^{Q_i} - 1}{1 - e^{-P_i}}$.
- Exactly as in Theorem 1, $\sum_{i \in I^*} P_i \le m \ln(y_M / y_1) \le m \ln U$.
- By (2)–(3) above, each problem $p$ has first jump $y_{\mathrm{first}(p)} \le 2L$ and last jump $y_{\mathrm{last}(p)} > U/L$ (so $y_{\mathrm{first}(p)} < y_{\mathrm{last}(p)}$), giving $\sum_{i \in I_{\mathrm{succ}},\, p_i = p} Q_i = \ln(y_{\mathrm{last}(p)} / y_{\mathrm{first}(p)}) > \ln U - \ln(2L^2)$.
- Moreover, $|I_{\mathrm{succ}} \setminus I^*| \le m$ (at most one first contract per processor). For each $i \in I_{\mathrm{succ}} \setminus I^*$, since $d_i \le y_i$, we have $e^{Q_i} - 1 = \frac{y_{j(i)} - y_i}{y_i} \le \frac{y_{j(i)} - y_i}{d_i} \le S(\tilde{A}) < \gamma^* \ln U < L - 1$, so $Q_i < \ln L$.

Therefore $\sum_{i \in I^*} Q_i \ge n \ln U - n \ln(2L^2) - m \ln L$. Summing (2) over $i \in I^*$ and using $\alpha - \beta = 1$:
$$S(\tilde{A}) \ge \sum_{i \in I^*} \frac{e^{Q_i} - 1}{1 - e^{-P_i}} \ge \gamma^*\!\left(\frac{\alpha}{n}\sum_{i \in I^*} Q_i - \frac{\beta}{m}\sum_{i \in I^*} P_i\right) \ge \gamma^* \ln U - \gamma^* \alpha\!\left(\ln 2 + \left(2 + \frac{m}{n}\right)\ln L\right).$$
This bound holds uniformly for every deterministic schedule $A$. Dividing by $n \ln U$, applying Tonelli's theorem against $(p, T) \sim \mathrm{Unif}(\mathcal{P}) \times \frac{dT}{T \ln U}$ on $[t_0, t_0 U]$, and letting $U \to \infty$ (since $\ln L = O(\ln \ln U) = o(\ln U)$) gives $\sup_{p, T \ge t_0} \mathbb{E}_X[T / \ell_X(p, T)] \ge \gamma^* / n = R_2^*(m, n)$. $\square$

*Remark.* When $m = n$, $\sigma(mx^*) - \psi(mx^*) = mx^* = 1 \implies x^* = 1/m$ and $R_2^*(m, m) = e \approx 2.7183$. In general, $R_2^*(km, kn) = R_2^*(m, n)$, with $R_2^*(1, 2) \in (4.282, 4.287)$ and $R_2^*(2, 1) \in (1.915, 1.919)$ (certified in `n3-atk-10-verify.py`).

---

## Theorem 3: Average-Case Optimality for ALL $(m, 1)$ ($m \ge 1$)

For a deterministic schedule $X$ on $m$ processors and $n$ problems, recall from JAIR 2014 §4 (p. 549–550, Eq. (8)) that $\alpha_p(t) := t / \ell_X(p, t)$ (set to $0$ before $p$'s first completed contract in Eq. (8)) and $\mathbb{E}_{[0, U]}[\alpha] := \frac{1}{n U} \sum_{p=0}^{n-1} \int_0^U \alpha_p(t)\,dt$; in footnote 2 (p. 549), one replaces $[0, U]$ by $[G_*, U]$ once all $n$ problems have completed a first contract by $G_*$. We call $X$ *valid* if every problem completes at least one contract (so the problem is non-vacuous per §2).

**Theorem 3.** *For every integer $m \ge 1$ and $n = 1$, let $b_m > 1$ be the unique root of $q_m(b) := b^{m+1} - (m + 1)b - m = 0$, and put $C_m := A(m, 1, b_m) = \frac{b_m^m (b_m + 1)}{2(b_m^m - 1)}$.*
1. *(Lower bound.)* *Every valid deterministic schedule $X$ on $m$ processors for $n = 1$ problem satisfies*
   $$\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] \ge C_m$$
   *(and the same inequality holds for $\limsup_{U \to \infty} \mathbb{E}_{[G_*, U]}[\alpha]$ for any $G_* > 0$).*
2. *(Upper bound.)* *The cyclic exponential schedule $d_i = b_m^i$, $\pi_i = i \bmod m$ ($i \ge 0$) attains $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] = C_m$ (and likewise for $\mathbb{E}_{[G_0, U]}[\alpha]$).*

**Lemma 3.1 (Strict convexity and pointwise potential inequality).** *With $x^* := \ln b_m > 0$ and $\lambda := \frac{\sinh x^*}{4 \sinh^2(m x^*/2)} = \frac{\sinh x^* \cdot e^{-mx^*}}{(1 - e^{-mx^*})^2} > 0$, every $x > 0$ and $P > 0$ satisfy*
$$G_m(x, P) := \frac{\sinh x}{1 - e^{-P}} - C_m(1 - e^{-x}) + \lambda(P - m x) \ge 0,$$
*with equality if and only if $(x, P) = (x^*, m x^*)$.*

*Proof.* First note $A(m, 1, b) = \frac{(b^{m+1} - b^m)(b+1)}{2(b^m - 1)(b - 1)} = \frac{b^m(b+1)}{2(b^m - 1)}$ has derivative $\frac{b^{m-1} q_m(b)}{2(b^m - 1)^2}$. Since $q_m(1) = -2m < 0$, $q_m'(b) = (m+1)(b^m - 1) > 0$ for $b > 1$, and $q_m(+\infty) = +\infty$, $b_m > 1$ is the unique global minimizer of $A(m, 1, b)$ on $(1, \infty)$. In terms of $x = \ln b$, $A(m, 1, e^x) = \frac{e^x + 1}{2(1 - e^{-mx})} = \frac{\sinh x}{(1 - e^{-x})(1 - e^{-mx})}$.

Fix $x > 0$. Since $\frac{\partial^2}{\partial P^2}\frac{1}{1 - e^{-P}} = \frac{e^{-P}(1 + e^{-P})}{(1 - e^{-P})^3} > 0$, $P \mapsto G_m(x, P)$ is strictly convex on $(0, \infty)$ with derivative $-\frac{\sinh x}{4 \sinh^2(P/2)} + \lambda$, vanishing uniquely at $P(x) := 2 \operatorname{arsinh}\!\bigl(\sqrt{\sinh x / c}\bigr) > 0$, where $c := 4\lambda > 0$. Define $\phi(x) := G_m(x, P(x))$ on $(0, \infty)$, so $G_m(x, P) \ge \phi(x)$ with equality iff $P = P(x)$.

By definition of $\lambda$, $P(x^*) = mx^*$, so $\phi(x^*) = G_m(x^*, mx^*) = (1 - e^{-x^*})(A(m, 1, e^{x^*}) - C_m) = 0$. Since $P(x)$ is smooth and $\frac{\partial G_m}{\partial P}(x, P(x)) = 0$, the chain rule gives $\phi'(x) = \frac{\partial G_m}{\partial x}(x, P(x)) = \frac{\cosh x}{1 - e^{-P(x)}} - C_m e^{-x} - \lambda m$. In particular, differentiating $G_m(x, mx) = (1 - e^{-x})(A(m, 1, e^x) - C_m)$ at $x = x^*$ gives $\phi'(x^*) = \frac{\partial G_m}{\partial x}(x^*, mx^*) + m \cdot 0 = 0$.

Putting $s = P(x)/2 > 0$, we have $\sinh^2 s = \frac{\sinh x}{c}$ and $\frac{1}{1 - e^{-2s}} = \frac{\cosh s + \sinh s}{2\sinh s} = \frac{1}{2}\bigl(1 + \sqrt{1 + c / \sinh x}\bigr)$. Substituting $u = e^x \in (1, \infty)$ (so $u \cosh x = \frac{u^2 + 1}{2}$ and $\sinh x = \frac{u^2 - 1}{2u}$), we obtain
$$h(u) := u\,\phi'(\ln u) = \frac{u^2 + 1}{4} + \frac{1}{4}\sqrt{S(u)} - C_m - \lambda m u, \qquad S(u) := \frac{(u^2 + 1)^2 (u^2 + 2 c u - 1)}{u^2 - 1}.$$
A direct polynomial expansion (verified symbolically in `n3-atk-10-verify.py`) yields the exact identity
$$2 S(u) S''(u) - S'(u)^2 = \frac{4(u^2 + 1)^3}{(u^2 - 1)^4}\Bigl[c^2\bigl(3 u^4(u^2 - 1) + 25 u^2 - 1\bigr) + 2 c u (u^2 - 1)\bigl(3(u^2 - 1)^2 + 2(u^2 - 1) + 8\bigr) + 2(u^2 - 1)^4\Bigr].$$
For every $u > 1$ and $c > 0$, each bracketed term is strictly positive ($3 u^4(u^2 - 1) + 25 u^2 - 1 > 24$, $3(u^2 - 1)^2 + 2(u^2 - 1) + 8 > 8$, $2(u^2 - 1)^4 > 0$). Hence $h''(u) = \frac{1}{2} + \frac{2 S S'' - (S')^2}{16 S^{3/2}} > 0$ for all $u > 1$, so $h$ is strictly convex on $(1, \infty)$ and therefore has at most two zeros on $(1, \infty)$.

As $x \to 0^+$, $P(x) \sim \sqrt{x/\lambda}$, so $\frac{\sinh x}{1 - e^{-P(x)}} \sim \sqrt{\lambda x} \to 0$, giving $\lim_{x \to 0^+} \phi(x) = 0$, while $\lim_{u \to 1^+} h(u) = +\infty$ (so $\phi'(x) > 0$ for small $x > 0$) and $\lim_{u \to +\infty} h(u) = +\infty$. Thus $\phi(\delta) > 0$ for some $\delta \in (0, x^*)$, so the maximum of $\phi$ on $[0, x^*]$ (extending $\phi(0) = 0$) is attained at some interior point $x_1 \in (0, x^*)$ with $\phi(x_1) > 0$ and $\phi'(x_1) = 0$. Now $e^{x_1} < e^{x^*}$ are already two distinct zeros of $h$ on $(1, \infty)$, so $h$ (and hence $\phi'$) has no other zeros. By continuity and the limits at $1^+$ and $+\infty$, $\phi' > 0$ on $(0, x_1)$ and on $(x^*, \infty)$, and $\phi' < 0$ on $(x_1, x^*)$. Hence $\phi(x) > 0$ for all $x \in (0, \infty) \setminus \{x^*\}$, and $\phi(x^*) = 0$. $\square$

*Proof of Theorem 3.*
(1) Pick $t_0 > \max(0, G_*)$ (with $G_* = 0$ in the $[0, U]$ case) such that $\ell_X(t_0) > 0$. If $\ell_X(t)$ attains a finite maximum $L$ on $[t_0, \infty)$, then $\mathbb{E}_{[0, U]}[\alpha] \ge \frac{U^2 - t_0^2}{2 U L} \to +\infty$ and we are done. Otherwise, every strict-jump record contract of $X$ finishing in $(t_0, \infty)$ has length $> \ell_X(t_0) > 0$, so there are finitely many in $(t_0, T]$ for every $T$; picking one maximal contract at each strict jump time yields a strictly increasing infinite sequence $t_0 < T_0 < T_1 < T_2 < \dots$ with strictly increasing lengths $L_0 < L_1 < \dots$ and processors $\pi_k \in \mathcal{M}$. Since $\sum_{k=0}^K L_k \le m T_K$ and $L_k > \ell_X(t_0) > 0$, we have $T_K \to +\infty$.

Define $E_k := \frac{1}{T_k} \int_{T_0}^{T_k} \frac{t}{\ell_X(t)}\,dt$ ($k \ge 0$), so $0 \le E_k \le \min(\mathbb{E}_{[0, T_k]}[\alpha], \mathbb{E}_{[G_*, T_k]}[\alpha])$. Set $u_k := T_k / T_{k-1} > 1$ and $x_k := \ln u_k > 0$ for $k \ge 1$. On $[T_{k-1}, T_k)$, $\ell_X(t) = L_{k-1}$, so
$$E_k - e^{-x_k} E_{k-1} = \frac{1}{T_k}\int_{T_{k-1}}^{T_k} \frac{t}{L_{k-1}}\,dt = \frac{T_k^2 - T_{k-1}^2}{2 T_k L_{k-1}} = \frac{T_{k-1}}{L_{k-1}} \sinh x_k. \tag{3}$$

Suppose for contradiction that $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] < C_m - \varepsilon$ for some $\varepsilon > 0$. Choose $k_0 \ge 1$ such that $E_k \le C_m - \varepsilon/2$ for all $k \ge k_0 - 1$. Since $T_{k-1} / L_{k-1} \ge 1$ and $E_{k-1} \ge 0$, (3) implies $\frac{1}{2}(u_k - 1) < \sinh x_k \le E_k \le C_m$, so $u_k < 2 C_m + 1$ and $x_k < \ln(2 C_m + 1)$ for all $k \ge k_0$.

Fix $K > k_0$. Let $B \subseteq \{k_0, \dots, K\}$ be the set of indices $k$ such that $k - 1$ is the smallest index in $\{k_0 - 1, \dots, K - 1\}$ assigned to processor $\pi_{k-1}$; clearly $|B| \le m$.
- For $k \in B$: since $E_k \ge 0$ and $E_{k-1} \le C_m$, $E_k - e^{-x_k} E_{k-1} - C_m(1 - e^{-x_k}) \ge -C_m$.
- For $k \in \{k_0, \dots, K\} \setminus B$: let $h(k - 1) := \max\{r \in \{k_0 - 1, \dots, k - 2\} : \pi_r = \pi_{k-1}\}$ and $P_{k-1} := \sum_{j = h(k-1) + 1}^{k-1} x_j = \ln(T_{k-1} / T_{h(k-1)}) > 0$. Since record contracts $h(k-1)$ and $k - 1$ share processor $\pi_{k-1}$, $L_{k-1} \le T_{k-1} - T_{h(k-1)}$, so $\frac{T_{k-1}}{L_{k-1}} \ge \frac{1}{1 - e^{-P_{k-1}}}$. By (3) and Lemma 3.1,
  $$E_k - e^{-x_k} E_{k-1} - C_m(1 - e^{-x_k}) \ge \frac{\sinh x_k}{1 - e^{-P_{k-1}}} - C_m(1 - e^{-x_k}) \ge \lambda(m x_k - P_{k-1}).$$

For each processor $\pi \in \mathcal{M}$, the intervals $(h(k-1), k-1] \cap \mathbb{Z}$ over $k \notin B$ with $\pi_{k-1} = \pi$ are pairwise disjoint subsets of $\{k_0, \dots, K - 1\}$, so $\sum_{k \notin B} P_{k-1} \le m \sum_{j = k_0}^{K - 1} x_j \le m \sum_{j = k_0}^K x_j$. Also $\sum_{k \in B} x_k \le m \ln(2 C_m + 1)$, so $\sum_{k \notin B} m x_k - \sum_{k \notin B} P_{k-1} \ge -m^2 \ln(2 C_m + 1)$. Using the algebraic identity $E_k - e^{-x_k} E_{k-1} - C_m(1 - e^{-x_k}) = (E_k - E_{k-1}) + (1 - e^{-x_k})(E_{k-1} - C_m)$ and summing over $k = k_0, \dots, K$:
$$\sum_{k = k_0}^K (1 - e^{-x_k})(E_{k-1} - C_m) + (E_K - E_{k_0 - 1}) \ge -m C_m - \lambda m^2 \ln(2 C_m + 1).$$
Yet $E_K - E_{k_0 - 1} \le C_m$, while $E_{k-1} - C_m \le -\varepsilon/2$ and $1 - e^{-x_k} \ge \frac{x_k}{e^{x_k}} = \frac{x_k}{u_k} \ge \frac{x_k}{2 C_m + 1}$ (since $\ln u \le u - 1$), so
$$\sum_{k = k_0}^K (1 - e^{-x_k})(E_{k-1} - C_m) \le -\frac{\varepsilon}{2(2 C_m + 1)} \ln\frac{T_K}{T_{k_0 - 1}} \xrightarrow{K \to \infty} -\infty,$$
a contradiction. (The exact same argument gives the footnote-2 bound.)

(2) For $d_i = b^i$ ($b = b_m$), $\pi_i = i \bmod m$ ($i \ge 0$), Lemma 0's proof showed $G_i = \frac{b^{i+m} - b^{i \bmod m}}{b^m - 1}$ is strictly increasing with $G_i = \frac{b^{i+m}}{b^m - 1} + O(1)$. Hence $\frac{G_{k+1}^2 - G_k^2}{2 b^k} = \frac{b^{2m}(b^2 - 1)}{2(b^m - 1)^2} b^k + O(1)$, so
$$\mathbb{E}_{[0, G_r]}[\alpha] = \frac{1}{G_r}\sum_{k=0}^{r-1} \frac{G_{k+1}^2 - G_k^2}{2 b^k} = \frac{\frac{b^{2m}(b^2-1)}{2(b^m-1)^2}\frac{b^r - 1}{b - 1} + O(r)}{\frac{b^{r+m}}{b^m - 1} + O(1)} \xrightarrow{r \to \infty} \frac{b^m(b+1)}{2(b^m - 1)} = C_m.$$
For any $U \in [G_r, G_{r+1}]$, writing $I_r := \int_0^{G_r} \alpha(t)\,dt$ and $\kappa_r := \frac{1}{2 b^r} > 0$, we have $\mathbb{E}_{[0, U]}[\alpha] = \frac{I_r - \kappa_r G_r^2}{U} + \kappa_r U =: g(U)$. If $I_r - \kappa_r G_r^2 \le 0$ then $g'(U) > 0$; if $I_r - \kappa_r G_r^2 > 0$ then $g''(U) > 0$. In either case, $\max_{U \in [G_r, G_{r+1}]} g(U) = \max(g(G_r), g(G_{r+1}))$, so $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] = \lim_{r \to \infty} \mathbb{E}_{[0, G_r]}[\alpha] = C_m$. (And $\mathbb{E}_{[G_0, U]}[\alpha] = \frac{U}{U - G_0}\mathbb{E}_{[0, U]}[\alpha] \to C_m$.) $\square$

---

## Theorem 4: Average-Case Optimality for $(m, n) = (1, 2)$ (All Deterministic Schedules)

**Theorem 4.** *For $m = 1$ processor and $n = 2$ problems, let $b := \frac{3 + \sqrt{17}}{4} \approx 1.78078$ and $C_2 := \frac{71 + 17\sqrt{17}}{32} \approx 4.40915$. Every valid deterministic schedule $X$ (cyclic or arbitrarily non-cyclic, non-monotone, or with idle time) satisfies*
$$\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] \ge C_2$$
*(and likewise for $\limsup_{U \to \infty} \mathbb{E}_{[G_*, U]}[\alpha]$ for any $G_* > 0$). Equality is attained by the cyclic exponential schedule $d_i = b^i$, $p_i = i \bmod 2$ ($i \ge 0$).*

Define the exact $\mathbb{Q}(\sqrt{17})$ constants (noting $2 b^2 - 3 b - 1 = 0$, $1 < b < 2$, and $4 < \sqrt{17} < \frac{17}{4}$):
$$\begin{aligned}
A_1 &:= \frac{b^3}{2} = \frac{45 + 11\sqrt{17}}{32}, &
A_2 &:= \frac{b + 1}{4}\!\left(b - \frac{3}{4}\right)^2 = \frac{119 + 17\sqrt{17}}{256}, \\
W^* &:= \frac{b^2 - 1}{4 b} = \frac{(b - 1)^2}{2} = \frac{9 - \sqrt{17}}{16}, &
K &:= b^2(b - 1) = \frac{19 + 5\sqrt{17}}{16}, \\
c_0 &:= A_1 - 4 A_2 = \frac{-29 + 5\sqrt{17}}{64}, &
d_1 &:= K + 2 = \frac{51 + 5\sqrt{17}}{16}, &
d_2 &:= -W^*.
\end{aligned}$$
All exact $\mathbb{Q}(\sqrt{17})$ identities below are verified in pure integer arithmetic by `n3-atk-10-verify.py`. Observe that $K^2 = 4 A_1 b W^*$ and $(W^*)^{-1} = \frac{9 + \sqrt{17}}{4}$.

Define the bounded rational potential on $(1, \infty)^2$:
$$h(a, c) := -\frac{A_1}{a} - \frac{A_2}{c - 3/4} \in (-A_1 - 4 A_2,\; 0).$$
(By continuity, $h(+\infty, c) := -\frac{A_2}{c - 3/4}$.) Note that setting the pole shift to $s = \frac{3}{4}$ satisfies $b - s = \frac{\sqrt{17}}{4}$ and makes $d_2 = -W^*$ exactly while matching the boundary value $c_0$ at $c = 1^+, u = 1^+$.

### Lemma 4.1 (Cyclic potential inequality)
*For all $a, c, u \in (1, \infty)$ (and also $a = +\infty$ by continuity),*
$$G(a, c, u) := \left(1 - \frac{1}{u}\right)\!\left(\frac{u + 1}{4}\!\left(\frac{c}{c - 1} + \frac{c a}{a - 1}\right) - C_2\right) + h(a, c) - h(c, u) \ge 0.$$

*Proof.* Set $W := \frac{u - 1/u}{4} = \frac{u^2 - 1}{4 u} > 0$ and $\rho := \sqrt{W / W^*} > 0$. Writing $\frac{a}{a - 1} = \frac{1}{1 - 1/a}$ and applying AM–GM,
$$W c \frac{a}{a - 1} - \frac{A_1}{a} = \frac{W c}{1 - 1/a} + A_1\!\left(1 - \frac{1}{a}\right) - A_1 \ge 2\sqrt{A_1 W c} - A_1.$$
Thus $G(a, c, u) \ge M(c; W) + N(u)$, where
$$M(c; W) := W \frac{c}{c - 1} + 2\sqrt{A_1 W c} + \frac{A_1}{c} - \frac{A_2}{c - 3/4}, \qquad N(u) := \frac{A_2}{u - 3/4} - C_2\!\left(1 - \frac{1}{u}\right) - A_1.$$

**Step 1: $M(c; W) \ge c_0 + d_1 \rho - W^* \rho^2$ for all $c > 1$ and $W > 0$.**
Set $t := \sqrt{c / b} > 1/\sqrt{b}$, so $2\sqrt{A_1 W c} = 2\sqrt{A_1 b W^*}\, t \rho = K t \rho$. Since $W = W^* \rho^2$,
$$M(c; W) - (c_0 + d_1 \rho - W^* \rho^2) = q_a(c)\,\rho^2 + q_b(c)\,\rho + q_c(c),$$
where $q_a(c) = W^*\bigl(\frac{c}{c - 1} + 1\bigr) = W^*\frac{2c - 1}{c - 1} > 0$, $q_b(c) = K t - d_1$, and $q_c(c) = \frac{A_1}{c} - \frac{A_2}{c - 3/4} - c_0$.
Putting $c = 1 + y$ ($y > 0$), exact expansion gives
$$q_c(1 + y) = \frac{y\bigl((386 + 46\sqrt{17}) + (116 - 20\sqrt{17})y\bigr)}{64(y + 1)(4y + 1)} > 0$$
since $116^2 = 13456 > 6800 = 17 \cdot 20^2$. Equivalently, $64 c (4c - 3) q_c(c) = (c - 1)\bigl((270 + 66\sqrt{17}) + (116 - 20\sqrt{17})c\bigr)$.

If $q_b(c) \ge 0$, then $q_a \rho^2 + q_b \rho + q_c > 0$ immediately. If $q_b(c) < 0$, then $t < d_1 / K = 1 + 2/K < 2$ (as $K = \frac{19 + 5\sqrt{17}}{16} > \frac{39}{16} > 2$) and $t > 1/\sqrt{b} > 1/2$ (as $b < 2 < 4$), so $t \in (1/2, 2)$. The $(c - 1)$ factors cancel in $4 q_a q_c$, and substituting $c = b t^2$ gives the exact polynomial identity
$$256\, c(4c - 3)\bigl(4 q_a(c) q_c(c) - q_b(c)^2\bigr) = (t - 1)^2 \cdot \widetilde{Q}_1(t),$$
where $\widetilde{Q}_1(t) = -(1308 + 324\sqrt{17}) - (2616 + 648\sqrt{17})t + (14323 + 3461\sqrt{17})t^2 + (16064 + 3904\sqrt{17})t^3 - (9954 + 2414\sqrt{17})t^4$. Under the bijection $t = \frac{1 + 4v}{2 + 2v}$ mapping $v \in (0, \infty)$ onto $(1/2, 2)$,
$$\begin{aligned}
(2 + 2v)^4 \widetilde{Q}_1\!\left(\frac{1 + 4v}{2 + 2v}\right)
&= (37610 + 8870\sqrt{17}) + (601112 + 144296\sqrt{17})v + (2423244 + 584724\sqrt{17})v^2 \\
&\quad + (2986016 + 722144\sqrt{17})v^3 + (320000 + 77312\sqrt{17})v^4 > 0
\end{aligned}$$
term by term. Hence $4 q_a q_c - q_b^2 \ge 0$, so $q_a \rho^2 + q_b \rho + q_c \ge 0$ for all $\rho > 0$.

**Step 2: $c_0 + d_1 \rho - W + N(u) \ge 0$ for all $u \in (1, 17]$.**
Write $u = 1 + z$ with $z \in (0, 16]$, so $W = \frac{z(z+2)}{4(z+1)}$. We must show $d_1 \rho \ge R(u) := -c_0 + W - \frac{A_2}{u - 3/4} + C_2(1 - 1/u) + A_1$. Exact expansion yields
$$256(z + 1)(4z + 1)\,R(1 + z) = (2600 + 408\sqrt{17})z + (4752 + 816\sqrt{17})z^2 + 256 z^3 > 0.$$
Since both sides are positive, $d_1 \rho \ge R(1 + z)$ is equivalent to $d_1^2 \frac{W}{W^*} - R(1 + z)^2 \ge 0$. Clearing denominators gives the exact polynomial identity
$$16 \cdot 256^2 (z + 1)^2 (4z + 1)^2\!\left(d_1^2 \frac{W}{W^*} - R(1 + z)^2\right) = 512\, z\,(4z + 1 - \sqrt{17})^2\, Q_2(z),$$
where $Q_2(z) = (3536 + 816\sqrt{17}) + (12419 + 2925\sqrt{17})z + (13264 + 2928\sqrt{17})z^2 - 128 z^3$. For all $z \in (0, 16]$, $13264 - 128 z \ge 13264 - 2048 = 11216 > 0$, so $Q_2(z) > 0$. Combining Steps 1 and 2 gives $M(c; W) + N(u) \ge 0$ for all $c > 1$ and $u \in (1, 17]$.

**Step 3: $M(c; W) + N(u) > 0$ for all $c > 1$ and $u \ge 17$.**
Since $u \mapsto \frac{u^2 - 1}{4 u}$ is increasing on $(1, \infty)$, $W \ge \frac{288}{68} > 4$. Using $\frac{c}{c - 1} > 1$, $c > 1$, $q_c(c) > 0$ (so $\frac{A_1}{c} - \frac{A_2}{c - 3/4} > c_0$), and $N(u) > -C_2 - A_1$:
$$M(c; W) + N(u) > 4 + 4\sqrt{A_1} + c_0 - C_2 - A_1.$$
From $4 < \sqrt{17} < \frac{17}{4}$ we have $A_1 = \frac{45 + 11\sqrt{17}}{32} > \frac{89}{32} > \frac{9}{4}$ (so $\sqrt{A_1} > \frac{3}{2}$), $A_1 < \frac{367}{128} < 3$, $c_0 = \frac{-29 + 5\sqrt{17}}{64} > -\frac{9}{64} > -\frac{1}{4}$, and $C_2 = \frac{71 + 17\sqrt{17}}{32} < \frac{573}{128} < \frac{9}{2}$. Thus $M(c; W) + N(u) > 4 + 6 - \frac{1}{4} - \frac{9}{2} - 3 = \frac{9}{4} > 0$. $\square$

### Extending from Cyclic to Arbitrary Non-Cyclic $(1, 2)$ Schedules

Let $\Delta := \{(x, y) \in (0, 1)^2 : x + y \le 1\}$. Define on $\Delta$:
$$\tilde{h}(x, y) := -A_1 \frac{1 - x - y}{1 - y} - \frac{4 A_2 (1 - y)}{1 + 3 y}, \qquad H(x, y) := \max\bigl(\tilde{h}(x, y),\; \tilde{h}(y, x)\bigr).$$
Observe:
1. *(Relation to $h$.)* Setting $c = \frac{1}{1 - y} > 1$ and $a = \frac{1 - y}{1 - x - y} \in (1, \infty]$ gives $\frac{1}{y} = \frac{c}{c - 1}$, $\frac{1}{x} = \frac{c a}{a - 1}$, and $\tilde{h}(x, y) = h(a, c)$ (since $c - \frac{3}{4} = \frac{1 + 3y}{4(1 - y)}$). For any $u > 1$, the point $(y/u, 1 - 1/u) \in \Delta$ corresponds to $(a_{\mathrm{new}}, c_{\mathrm{new}}) = (c, u)$, so $\tilde{h}(y/u, 1 - 1/u) = h(c, u)$.
2. *(Boundedness.)* $-A_1 - 4 A_2 < \tilde{h}(x, y) < 0$, hence $-A_1 - 4 A_2 < H(x, y) < 0$, for all $(x, y) \in \Delta$.
3. *(Monotonicity.)* $\partial_x \tilde{h} = \frac{A_1}{1 - y} > 0$ and $\partial_y \tilde{h} = \frac{A_1 x}{(1 - y)^2} + \frac{16 A_2}{(1 + 3y)^2} > 0$ on $\Delta$; hence $\tilde{h}$ and $H$ are strictly increasing in both coordinates.

**Lemma 4.2 (Ordering).** *For all $(x, y) \in \Delta$ with $x \le y$, $\tilde{h}(x, y) \ge \tilde{h}(y, x)$.*

*Proof.* Put $z := 1 - x - y \ge 0$, so $1 - x = y + z$, $1 - y = x + z$, $1 + 3x = 4x + y + z$, and $1 + 3y = x + 4y + z$ (using $x + y + z = 1$). Computing the difference directly:
$$\tilde{h}(x, y) - \tilde{h}(y, x) = (y - x)\!\left(\frac{16 A_2}{(1 + 3x)(1 + 3y)} - \frac{A_1 z}{(1 - x)(1 - y)}\right).$$
Multiplying the bracketed numerator by $32$ and homogenizing with $x + y + z = 1$ gives
$$\begin{aligned}
&512 A_2 (y + z)(x + z)(x + y + z) - 32 A_1 z (4x + y + z)(x + 4y + z) \\
&\quad = (238 + 34\sqrt{17})(x^2 y + x y^2) + (58 - 10\sqrt{17})(x^2 z + y^2 z) \\
&\qquad + (251 + 13\sqrt{17})(x z^2 + y z^2) + (193 + 23\sqrt{17}) z^3 - (51 + 85\sqrt{17}) x y z.
\end{aligned}$$
Here $58 - 10\sqrt{17} > 0$ ($58^2 = 3364 > 1700$), while $238 + 34\sqrt{17} > 256$ and $193 + 23\sqrt{17} > 256$. By AM–GM, $256(x^2 y + x y^2 + z^3) \ge 768\, x y z > (51 + 85\sqrt{17}) x y z$ (since $717^2 = 514089 > 122825 = 17 \cdot 85^2$). Since $x, y, z \ge 0$ and $y - x \ge 0$, $\tilde{h}(x, y) \ge \tilde{h}(y, x)$. $\square$

**Lemma 4.3 (Full non-cyclic step inequality).** *For all $(x, y) \in \Delta$ and all $u > 1$,*
$$\left(1 - \frac{1}{u}\right)\!\left(\frac{u + 1}{4}\!\left(\frac{1}{x} + \frac{1}{y}\right) - C_2\right) + H(x, y) - H\!\left(\frac{x}{u},\; 1 - \frac{1}{u}\right) \ge 0.$$

*Proof.* Since $H(x, y) \ge \tilde{h}(y, x)$, it suffices to prove the inequality with $\tilde{h}(y, x)$ in place of $H(x, y)$.

*Subcase A: $\frac{x}{u} \le 1 - \frac{1}{u}$.* By Lemma 4.2, $H(x/u, 1 - 1/u) = \tilde{h}(x/u, 1 - 1/u)$. Putting $c = \frac{1}{1 - x} > 1$ and $a = \frac{1 - x}{1 - x - y} \in (1, \infty]$, property (1) above rewrites the LHS as $G(a, c, u) \ge 0$ by Lemma 4.1.

*Subcase B: $\frac{x}{u} > 1 - \frac{1}{u}$.* By Lemma 4.2, $H(x/u, 1 - 1/u) = \tilde{h}(1 - 1/u, x/u)$. Set $w := 1 - 1/u \in (0, 1)$, so $1/u = 1 - w$, the subcase condition reads $w < \frac{x}{1 + x}$, and $W := \frac{u - 1/u}{4} = \frac{w(2 - w)}{4(1 - w)}$. Eliminating $y \in (0, 1 - x]$ by AM–GM:
$$\frac{W}{y} + \frac{A_1 y}{1 - x} \ge 2\sqrt{\frac{A_1 W}{1 - x}} = w\sqrt{\frac{A_1(2 - w)}{w(1 - w)(1 - x)}}.$$
Also $\tilde{h}(y, x) = -A_1 + \frac{A_1 y}{1 - x} - \frac{4 A_2 (1 - x)}{1 + 3x}$ and $-\tilde{h}(w, x(1 - w)) = A_1 - \frac{A_1 w}{1 - x(1 - w)} + \frac{4 A_2 (1 - x(1 - w))}{1 + 3x(1 - w)}$; the $\pm A_1$ terms cancel, and the two $A_2$ terms combine to $\frac{16 A_2 x w}{(1 + 3x(1 - w))(1 + 3x)}$. Dividing by $w > 0$, it suffices to show $F(x, w) > 0$ for all $x \in (0, 1)$ and $w \in (0, \frac{x}{1 + x})$, where
$$F(x, w) := \underbrace{\sqrt{\frac{A_1(2 - w)}{w(1 - w)(1 - x)}}}_{t_1} + \underbrace{\frac{2 - w}{4(1 - w)x}}_{t_2} - C_2 \underbrace{- \frac{A_1}{1 - x + x w}}_{t_4} + \underbrace{\frac{16 A_2 x}{(1 + 3x(1 - w))(1 + 3x)}}_{t_5}.$$
From $4.123 < \sqrt{17} < 4.124$ we have the exact rational bounds $A_1 \in (\frac{282}{100}, \frac{283}{100})$, $A_2 > \frac{73}{100}$, and $C_2 < \frac{441}{100}$; also $\frac{2 - w}{1 - w} = 1 + \frac{1}{1 - w} > 2$ and $t_5 > 0$. Three boundary regions are immediate:
- *If $x \le \frac{1}{8}$:* then $w < \frac{1}{9}$, so $t_1 > \sqrt{2 \cdot \frac{282}{100} \cdot 9} = \sqrt{\frac{5076}{100}} > 7$, $t_2 > \frac{1}{2x} \ge 4$, and $t_4 > -\frac{283/100}{7/8} = -\frac{2264}{700} > -4$, giving $F > 7 + 4 - \frac{441}{100} - 4 > 0$.
- *If $x \ge \frac{19}{20}$:* then $w < \frac{1}{2}$, so $w(1 - x) < \frac{1}{40}$ and $\sqrt{w(1 - x)} < \frac{1}{6}$. By AM–GM, $1 - x + x w \ge 2\sqrt{x(1 - x)w}$, so $t_1 + t_4 > \frac{\sqrt{2 A_1} - A_1 / (2\sqrt{x})}{\sqrt{w(1 - x)}}$. Since $\sqrt{2 A_1} > \sqrt{\frac{564}{100}} > \frac{237}{100}$ and $2\sqrt{x} \ge 2\sqrt{\frac{19}{20}} > \frac{19}{10}$ (so $\frac{A_1}{2\sqrt{x}} < \frac{283}{190} < \frac{150}{100}$), we get $F > t_1 + t_4 - C_2 > 6 \cdot \frac{87}{100} - \frac{441}{100} > 0$.
- *If $w \le \frac{1 - x}{16}$:* then $\frac{1}{\sqrt{w(1 - x)}} \ge \frac{4}{1 - x}$ and $1 - x + x w > 1 - x$, so $F > t_1 + t_4 - C_2 > \frac{4 \cdot (237/100) - 283/100}{1 - x} - \frac{441}{100} > \frac{665}{100} - \frac{441}{100} > 0$.

It remains to verify $F(x, w) > 0$ on the compact trapezoid $\mathcal{T} := \{(x, w) \in [\frac{1}{8}, \frac{19}{20}] \times [0, \frac{1}{2}] : \frac{1 - x}{16} \le w \le \frac{x}{1 + x}\}$. On any axis-aligned rational rectangle $[x_0, x_1] \times [w_0, w_1]$, any $(x, w) \in \mathcal{T}$ lies in $[x_0, x_1] \times [w_{\mathrm{lo}}, w_{\mathrm{hi}}]$ where $w_{\mathrm{lo}} := \max(w_0, \frac{1 - x_1}{16})$ and $w_{\mathrm{hi}} := \min(w_1, \frac{x_1}{1 + x_1})$. Whenever $w_{\mathrm{lo}} \le w_{\mathrm{hi}}$, using $\frac{2 - w}{w(1 - w)} = \frac{2}{w} + \frac{1}{1 - w}$ and coordinate monotonicity yields $F(x, w) \ge \sqrt{S} + B$ for exact rationals
$$S := \frac{282}{100}\!\left(\frac{2}{w_{\mathrm{hi}}} + \frac{1}{1 - w_{\mathrm{lo}}}\right)\frac{1}{1 - x_0} > 0, \qquad B := \frac{2 - w_{\mathrm{lo}}}{4(1 - w_{\mathrm{lo}})x_1} - \frac{441}{100} - \frac{283/100}{1 - x_1(1 - w_{\mathrm{lo}})} + \frac{16 \cdot \frac{73}{100}\, x_0}{(1 + 3x_1(1 - w_{\mathrm{lo}}))(1 + 3x_1)}.$$
In `n3-atk-10-verify.py`, an exact pure-integer adaptive bisection partitions $[\frac{1}{8}, \frac{19}{20}] \times [0, \frac{1}{2}]$ into `11` pruned empty cells ($w_{\mathrm{lo}} > w_{\mathrm{hi}}$) and `229` certified cells (max depth `11`, exact area sum $\frac{33}{80} = (\frac{19}{20} - \frac{1}{8}) \cdot \frac{1}{2}$), verifying on every certified cell that either $B \ge 0$ or $S > B^2$ (both implying $\sqrt{S} + B > 0$). Hence $F > 0$ on all of $\mathcal{T}$. $\square$

*Proof of Theorem 4.*
*(Lower bound.)* Let $X$ be any valid deterministic schedule on $m = 1$ processor and $n = 2$ problems, and fix $G_* \ge 0$ ($G_* = 0$ for Eq. (8)). Pick $t_0 > G_*$ such that $\eta := \min(\ell_X(0, t_0), \ell_X(1, t_0)) > 0$. If either $\ell_X(0, t)$ or $\ell_X(1, t)$ stays bounded by some $L < \infty$, then $\mathbb{E}_{[0, U]}[\alpha] \ge \frac{U^2 - t_0^2}{4 U L} \to +\infty$. Otherwise, every strict-jump record contract (of either problem) finishing in $(t_0, \infty)$ has length $> \eta > 0$, so there are finitely many in $(t_0, T]$ for every $T$, and because $m = 1$ no two contracts share a finish time. Listing all such record contracts in increasing finish-time order gives $t_0 < T_0 < T_1 < T_2 < \dots \to +\infty$ with lengths $d_k > \eta$ and problem tags $p_k \in \{0, 1\}$. Since $T_{k-1}$ is a contract completion time on the single non-preemptive processor, contract $k$ starts at $s_k \ge T_{k-1}$, so $d_k \le T_k - T_{k-1}$ for all $k \ge 1$.

For $k \ge 0$, set $E_k := \frac{1}{2 T_k} \int_{T_0}^{T_k} \bigl(\frac{t}{\ell_X(0, t)} + \frac{t}{\ell_X(1, t)}\bigr)\,dt \in [0, \min(\mathbb{E}_{[0, T_k]}[\alpha], \mathbb{E}_{[G_*, T_k]}[\alpha])]$, and put $x_k := \ell_X(0, T_k) / T_k > 0$, $y_k := \ell_X(1, T_k) / T_k > 0$. Because the longest completed contracts for problems $0$ and $1$ by time $T_k$ are distinct disjoint intervals inside $[0, T_k]$, we have $x_k + y_k \le 1$, so $(x_k, y_k) \in \Delta$.

For each $k \ge 1$, set $u_k := T_k / T_{k-1} > 1$. On $[T_{k-1}, T_k)$, $\ell_X(0, t)$ and $\ell_X(1, t)$ equal $x_{k-1} T_{k-1}$ and $y_{k-1} T_{k-1}$, so
$$E_k - \frac{1}{u_k} E_{k-1} - C_2\!\left(1 - \frac{1}{u_k}\right) = \left(1 - \frac{1}{u_k}\right)\!\left(\frac{u_k + 1}{4}\!\left(\frac{1}{x_{k-1}} + \frac{1}{y_{k-1}}\right) - C_2\right). \tag{4}$$
If $p_k = 1$, then $x_k = x_{k-1} / u_k$ and $y_k = d_k / T_k \le 1 - 1/u_k$, so by monotonicity of $H$ and Lemma 4.3,
$$H(x_{k-1}, y_{k-1}) - H(x_k, y_k) \ge H(x_{k-1}, y_{k-1}) - H\!\left(\frac{x_{k-1}}{u_k},\; 1 - \frac{1}{u_k}\right) \ge -\text{RHS}(4).$$
If $p_k = 0$, the exact same bound holds by swapping $x_{k-1}$ and $y_{k-1}$ (using the symmetry of $H$ and $\frac{1}{x} + \frac{1}{y}$). Hence, for every $k \ge 1$,
$$(E_k - E_{k-1}) + \left(1 - \frac{1}{u_k}\right)(E_{k-1} - C_2) + H(x_{k-1}, y_{k-1}) - H(x_k, y_k) \ge 0.$$

Suppose for contradiction that $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] < C_2 - \varepsilon$ ($\varepsilon > 0$), and pick $k_0 \ge 1$ so that $E_k \le C_2 - \varepsilon/2$ for all $k \ge k_0 - 1$. Since $x_{k-1} + y_{k-1} \le 1$ implies $\frac{1}{x_{k-1}} + \frac{1}{y_{k-1}} \ge 4$, (4) gives $u_k - 1 < u_k - 1/u_k \le E_k \le C_2$, so $u_k < C_2 + 1$ for all $k \ge k_0$. Summing from $k = k_0$ to $K$:
$$\sum_{k = k_0}^K \left(1 - \frac{1}{u_k}\right)(E_{k-1} - C_2) + (E_K - E_{k_0 - 1}) + H(x_{k_0 - 1}, y_{k_0 - 1}) - H(x_K, y_K) \ge 0.$$
Since $E_K - E_{k_0 - 1} \le C_2$ and $H(x, y) \in (-A_1 - 4 A_2, 0)$ is uniformly bounded, the telescoping terms are at most $C_2 + A_1 + 4 A_2$, while $1 - 1/u_k \ge \frac{\ln u_k}{u_k} \ge \frac{\ln u_k}{C_2 + 1}$ gives
$$\sum_{k = k_0}^K \left(1 - \frac{1}{u_k}\right)(E_{k-1} - C_2) \le -\frac{\varepsilon}{2(C_2 + 1)} \ln\frac{T_K}{T_{k_0 - 1}} \xrightarrow{K \to \infty} -\infty,$$
contradiction.

*(Upper bound.)* For the cyclic exponential schedule $d_i = b^i$, $p_i = i \bmod 2$ ($i \ge 0$), $G_k = \frac{b^{k+1} - 1}{b - 1} = \frac{b^{k+1}}{b - 1} + O(1)$. On $[G_k, G_{k+1})$ ($k \ge 1$), $\ell(0, t)^{-1} + \ell(1, t)^{-1} = b^{-k} + b^{-(k-1)} = (b + 1) b^{-k}$, so
$$\mathbb{E}_{[0, G_r]}[\alpha] = \frac{1}{2 G_r}\left(O(1) + \sum_{k=1}^{r-1} \frac{G_{k+1}^2 - G_k^2}{2}(b + 1) b^{-k}\right) = \frac{\frac{b^2(b^2 - 1)(b + 1)}{4(b - 1)^2} \frac{b^r - b}{b - 1} + O(r)}{\frac{b^{r+1}}{b - 1} + O(1)} \xrightarrow{r \to \infty} \frac{b(b + 1)^2}{4(b - 1)} = C_2$$
(matching JAIR 2014 Theorem 5 at $m = 1, n = 2$, and minimized uniquely at $b = \frac{3 + \sqrt{17}}{4}$ since $\frac{d}{db}\frac{b(b+1)^2}{b-1} = \frac{(b+1)(2b^2 - 3b - 1)}{(b-1)^2}$). On each interval $U \in [G_r, G_{r+1}]$, $\mathbb{E}_{[0, U]}[\alpha] = a_r / U + \kappa_r U$ with $\kappa_r = \frac{b+1}{4 b^r} > 0$, so its maximum is attained at $\{G_r, G_{r+1}\}$, giving $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] = C_2$ (and likewise for $\mathbb{E}_{[G_1, U]}[\alpha]$). $\square$

---

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/lopez-ortiz-jair4360-contract-avg-rand/notes/n3-atk-10-verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=10983 imports=['ast', 'sys'] | THM12_FIN=192 SCALE=64 WILD=6 YOUNG=47 R1_BRACKETS=6 R2_BRACKETS=6 E_BRACKET=PASS | THM3_POLY_TERMS=22 EXACT_ID=PASS QM_BRACKETS=8 | THM4_Q17_ID=PASS Q1_MOBIUS_5POS=PASS Q2_CUBIC_POS=PASS TAIL_U17=PASS SPOTS=5 SYM_CUBIC=PASS SUBCASE_B_BOXES=229 PRUNED=11 MAX_DEPTH=11 AREA=33/80 | ALL_CHECKS_PASSED
```
