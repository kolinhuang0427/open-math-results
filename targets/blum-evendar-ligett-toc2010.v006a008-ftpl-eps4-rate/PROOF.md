# Tightness of $T = \Omega_{c_0}(1/(\varepsilon')^4)$ for Fixed-Horizon $\eta = c_0/\sqrt{T}$ Kalai–Vempala FTPL and Hedge in Bounded-Slope Nonlinear Routing Games

## Summary and Scope

We resolve the **$\varepsilon'$-exponent tightness** question in Section 8 (p. 195) of Blum, Even-Dar, and Ligett (*Theory of Computing* **6**, 2010, pp. 179–199, `doi:10.4086/toc.2010.v006a008`) for fixed-horizon step size $\eta = c_0 / \sqrt{T}$ ($c_0 > 0$) under Kalai–Vempala Follow-the-Perturbed-Leader (FTPL, both uniform and exponential perturbations) and Hedge. On a fixed $2$-link ($n = m = 2$) unit-demand nonatomic routing game with continuous, piecewise-linear, non-decreasing edge latencies $\ell_1, \ell_2 : [0, 1] \to [0, 1]$ of maximum slope $s = 2$:
- **Theorem 1** proves that for the standard $[0, 1]$-tuned choice $\eta = \sqrt{(\ln 2)/T}$, all three algorithms satisfy $\mathrm{gap}(\hat{x}) \ge \frac{1}{40}\, T^{-1/4}$ for every integer $T \ge 20{,}000$, and that for all sufficiently small $\varepsilon' > 0$ (explicitly specified below), achieving $\mathrm{gap}(\hat{x}_T) \le \varepsilon'$ over **all** integers $T \ge 1$ requires $T \ge (40\varepsilon')^{-4} = \Omega(1/(\varepsilon')^4)$.
- **Theorem 2** generalizes this to **every** fixed constant $c_0 > 0$ and **every** exponent $\beta \in [0, 1)$ with $\eta = c_0 T^{-\beta}$, proving $\mathrm{gap}(\hat{x}) = \Omega_{c_0}(T^{-(1-\beta)/2})$ for all integers $T \ge T_0(c_0, \beta, \alpha)$, and forcing $T \ge \bigl(\frac{\alpha}{10\varepsilon'}\bigr)^{1/\gamma}$ over all integers $T \ge 1$ for every sufficiently small $\varepsilon' > 0$ (in particular, at $\beta = 1/2$, $T = \Omega_{c_0}(1/(\varepsilon')^4)$ for every $(m, n)$-dependent constant $c_0 > 0$).

**Non-claims (remaining open / out of scope):**
1. **$(m, n, s)$ polynomial factors:** Here $m = n = s = 2$ are fixed constants; tightening the $(m, n, s)$ dependence ($m n^3 s^2 \log n$ vs. $m n \log n$) remains open.
2. **Daily-flow polynomial factors:** The additional polynomial factors in Theorem 5.1 (p. 190) for daily flows $f^t$ remain open.
3. **Anytime / doubling-trick schedules:** Theorems 1 and 2 treat fixed-horizon $\eta = c_0 T^{-\beta}$ (matching Kalai–Vempala 2005, Theorem 1.1); anytime schedules $\eta_t = c_0 / \sqrt{t}$ can behave differently at the same $(\alpha, T_0)$ (e.g., `FTPL-Unif` with $\eta_t = \sqrt{(\ln 2)/t}$ yields $\hat{x} \approx 0.0973 < 0.1$ at $T = 20{,}000, \alpha = 1/4$) and are not covered here.
4. **Other no-regret algorithms:** We do **not** claim a universal lower bound over all no-regret algorithms; constant-step MWU, `AdaWeight`, and `OMWU` already beat $O(1/(\varepsilon')^4)$ (see Remark after Theorem 2).

*(This write-up has not been externally peer reviewed and has not been formalized in Lean 4.)*

---

## Game Setup and Kalai–Vempala Specification

Fix $a = 1/10$ and $s = 2$, and for a parameter $\delta \in (0, a]$ define the unit-demand $2$-link ($n = m = 2$) nonatomic routing game with continuous, piecewise-linear, non-decreasing edge latencies $\ell_1, \ell_2 : [0, 1] \to [0, 1]$ of maximum slope at most $s = 2$:
$$\ell_1(x) = s \min\!\bigl(\delta,\; \max(0, x - (a - \delta))\bigr), \qquad \ell_2(y) = \min\!\bigl(\tfrac{1}{2} s\delta,\; s y\bigr),$$
where $x \in [0, 1]$ is the flow on link $1$ and $y = 1 - x$ is the flow on link $2$. Since $\delta \le a = 1/10$ and $s = 2$, we have $0 \le \ell_1(x) \le s\delta \le 1/5 \le 1$ and $0 \le \ell_2(y) \le \frac{1}{2} s\delta \le 1/10 \le 1$.

At round $t = 1, \dots, T$, starting from zero initial cumulative loss $L_1^{(0)} = L_2^{(0)} = 0$, suppose the population executes any of the following three algorithms with parameter $\eta > 0$:
1. **Kalai–Vempala FTPL with uniform perturbation (`FTPL-Unif`):** sample $p_1, p_2 \stackrel{\mathrm{iid}}{\sim} \mathrm{Unif}[0, 1/\eta]$ and choose link $1$ iff $L_1^{(t-1)} + p_1 < L_2^{(t-1)} + p_2$.
2. **Kalai–Vempala FTPL with exponential perturbation (`FTPL-Exp`):** sample $p_1, p_2 \stackrel{\mathrm{iid}}{\sim} \mathrm{Exp}(\eta)$ (density $\eta e^{-\eta p}$ on $[0, \infty)$) and choose link $1$ iff $L_1^{(t-1)} + p_1 < L_2^{(t-1)} + p_2$.
3. **Hedge (Multiplicative Weights):** choose link $1$ with probability $x^t = e^{-\eta L_1^{(t-1)}} / (e^{-\eta L_1^{(t-1)}} + e^{-\eta L_2^{(t-1)}})$.

**Quantifier and model checks (against Kalai–Vempala 2005):**
- *Uniform initialization:* $L_1^{(0)} = L_2^{(0)} = 0$ places $x^1 = 1/2$ uniformly across the two links.
- *Expected vs. nonatomic population flow:* In a nonatomic (infinite) population in which each infinitesimal agent draws independent perturbations (or executes Hedge), by the law of large numbers the realized fraction of flow on link $1$ at round $t$ equals $x^t = F(u_t)$ deterministically, and $L_j^{(t)} = L_j^{(t-1)} + \ell_j(x_j^t)$. For a single randomized decision maker facing the deterministic mean-field losses, $\mathbb{E}[\mathbf{1}[\text{link } 1 \text{ at } t]] = x^t = F(u_t)$ identically.
- *Scale of $\eta$:* In Kalai–Vempala (2005), perturbations are drawn from $\mathrm{Unif}[0, 1/\eta]^m$ or $\mathrm{Exp}(\eta)^m$ with $\eta = c_0 / \sqrt{T}$, where $c_0 > 0$ depends on the problem dimensions ($m, n$), path diameter, and edge-loss range (for example, $c_0 = \sqrt{\ln m}$ on $[0, 1]$-bounded losses, or $c_0 = \sqrt{D/(RA)}$). Because Theorem 2 holds for **every** fixed $c_0 > 0$ (by shrinking the instance parameter $\alpha$ as a function of $c_0$), the $T = \Omega_{c_0}(1/(\varepsilon')^4)$ lower bound applies uniformly across every fixed-$(m, n)$ choice of $c_0$.
- *External regret:* Since $\ell_1, \ell_2 \in [0, 1]$, all three algorithms with $\eta = c_0 / \sqrt{T}$ satisfy the standard average external-regret guarantee $R(T) = O_{c_0}(T^{-1/2})$ required by Blum–Even-Dar–Ligett.

For any flow $x \in [0, 1]$, the average-Nash equilibrium gap is
$$\mathrm{gap}(x) := x\ell_1(x) + (1 - x)\ell_2(1 - x) - \min\!\bigl(\ell_1(x), \ell_2(1 - x)\bigr),$$
and the time-average flow is $\hat{x}_T := \frac{1}{T}\sum_{t=1}^T x^t$ (written $\hat{x}$ when $T$ is clear).

---

## Theorem 1 (Standard $\eta = \sqrt{(\ln 2)/T}$)

Set $\alpha = 1/4$, $\eta = \sqrt{(\ln 2)/T}$, and $T_0 = 20{,}000$. For every integer $T \ge T_0$ and all three algorithms (`FTPL-Unif`, `FTPL-Exp`, and `Hedge`), setting $\delta = \alpha T^{-1/4}$ gives $a \le \hat{x}_T \le 1/2$ and
$$\mathrm{gap}(\hat{x}_T) \ge \frac{a s \alpha}{2}\, T^{-1/4} = \frac{1}{40}\, T^{-1/4}.$$
Moreover, setting $\delta_{\mathrm{small}} := \min\!\bigl(a,\; \frac{u_0}{\sqrt{(\ln 2)\, T_0}}\bigr) > 0$ (where $u_0 = F^{-1}(a)$ is defined below), for every $\varepsilon' \in \bigl(0,\, \min\!\bigl(\frac{1}{40} T_0^{-1/4},\; \frac{\delta_{\mathrm{small}}}{10}\bigr)\bigr]$ and every integer $T \ge 1$, there exists a slope-$2$ instance ($\delta \in (0, a]$) on which achieving $\mathrm{gap}(\hat{x}_T) \le \varepsilon'$ is impossible for $1 \le T < T_0$ and forces $T \ge (40\varepsilon')^{-4} = \Omega(1/(\varepsilon')^4)$ for $T \ge T_0$.

## Theorem 2 (All Fixed $c_0 > 0$ and $\beta \in [0, 1)$)

Let $c_0 > 0$, $\beta \in [0, 1)$, and set $\eta = c_0 T^{-\beta}$ and $\gamma := (1 - \beta)/2 \in (0, 1/2]$. Let $I > 0$ and $u_0 = F^{-1}(a) > 0$ be the algorithm-specific constants defined in Step 2 below ($I_{\mathrm{Unif}} = \frac{1}{15}(1 + 5^{-1/2})$, $I_{\mathrm{Exp}} = \frac{4 - \ln 5}{10}$, $I_{\mathrm{Hedge}} = \frac{9\ln 9 - 10\ln 5}{10}$). Choose any $\alpha > 0$ satisfying
$$\alpha^2 c_0 < I \quad (\text{for } \beta \in (0, 1)), \qquad\text{or}\qquad \alpha^2 c_0(1 + c_0) < I \quad (\text{for } \beta = 0),$$
and set $\delta = \alpha T^{-\gamma}$ and $c = \delta \eta = \alpha c_0 T^{-(\gamma + \beta)}$. Let $T_0 = T_0(c_0, \beta, \alpha) \ge 2$ be any integer threshold satisfying:
- (i) $\delta = \alpha T^{-\gamma} \le a$,
- (ii) $u_0 / c + 1 \le T$,
- (iii) $\frac{I}{\alpha c_0} - \alpha > \alpha c_0 T^{-\beta}$, and
- (iv) $c < u_0$.

*(Note that for $\beta > 0$ all four conditions hold monotonically for every $T \ge T_0$; for $\beta = 0$, condition (iii) is the $T$-independent hypothesis $\alpha^2 c_0(1 + c_0) < I$ and (i), (ii), (iv) hold monotonically for every $T \ge T_0$. In fact, (iv) follows automatically from (ii) and (iii): (ii) forces $T \ge 2$, and (iii) implies $(\alpha c_0)^2 T^{-\beta} < I$, so $c^2 = (\alpha c_0)^2 T^{-(1+\beta)} < I/T \le I/2 < u_0^2$ since $I < 0.4\, u_0 < 2 u_0^2$ for all three algorithms.)*

Then for every integer $T \ge T_0$, all three algorithms satisfy $a \le \hat{x}_T \le 1/2$ and
$$\mathrm{gap}(\hat{x}_T) \ge \frac{a s \alpha}{2}\, T^{-(1-\beta)/2} = \frac{\alpha}{10}\, T^{-(1-\beta)/2}.$$
Moreover, setting $\delta_{\mathrm{small}} := \min\!\bigl(a,\; \frac{u_0}{c_0 T_0^{1-\beta}}\bigr) > 0$, for every $\varepsilon' \in \bigl(0,\, \min\!\bigl(\frac{\alpha}{10} T_0^{-\gamma},\; \frac{\delta_{\mathrm{small}}}{10}\bigr)\bigr]$ and every integer $T \ge 1$, there exists a slope-$2$ instance ($\delta \in (0, a]$) forcing $\mathrm{gap}(\hat{x}_T) > \varepsilon'$ whenever $1 \le T < T_0$ and forcing $T \ge \bigl(\frac{\alpha}{10\varepsilon'}\bigr)^{1/\gamma}$ whenever $T \ge T_0$ and $\mathrm{gap}(\hat{x}_T) \le \varepsilon'$. In particular, for $\beta = 1/2$ ($\eta = c_0 / \sqrt{T}$), every fixed $c_0 > 0$ forces $T \ge \bigl(\frac{\alpha}{10\varepsilon'}\bigr)^4 = \Omega_{c_0}(1/(\varepsilon')^4)$.

*(Remark on prior fast-rate results: Two published results already beat $O(1/(\varepsilon')^4)$ for nonlinear nonatomic congestion games using algorithms other than fixed-$[0, 1]$-tuned $\eta = c_0/\sqrt{T}$ FTPL/Hedge. First, Po-An Chen and Chi-Jen Lu, "Generalized Mirror Descents in Congestion Games," *Artificial Intelligence* **241**:217–243 (2016; `arXiv:1605.07774v2`, `doi:10.1016/j.artint.2016.09.002`), show that constant-step MWU ($\eta_i = 1/\lambda$ with $\lambda = m b k$, where $b$ is the maximum latency slope and $d$ is the maximum paths per player) guarantees potential gap $\Phi(x^t) - \Phi(q) \le \varepsilon$ and max-path $\delta$-equilibrium ($\delta \le \sqrt{8 b m \varepsilon}$, which is strictly stronger than average-$\delta$-Nash) for every daily flow $t \ge m b k n \ln(dn)/\varepsilon$, yielding $T = O(m^2 b^2 k n \ln(dn)/\delta^2)$ for daily flows. Second, Dong Quan Vu, Kimon Antonakopoulos, and Panayotis Mertikopoulos, "Fast Routing under Uncertainty: Adaptive Learning in Congestion Games via Exponential Weights," *NeurIPS* 2021 (`AdaWeight`; abstract and metadata verified, full PDF body not read directly), obtain an $O(1/T^2)$ potential-gap ($O(1/T)$ Wardrop-gap) rate in deterministic static nonatomic congestion games via adaptive accelerated exponential weights. Similarly, an optimistic MWU (`OMWU`) RVU analysis combined with Blum–Even-Dar–Ligett Theorem 4.1 gives $T = O(s^2 n^3 \log n / (\varepsilon')^2)$ for the time-average flow.)*

---

## Proof of Theorems 1 and 2

Write $u_t := \eta (L_1^{(t-1)} - L_2^{(t-1)})$ (so $u_1 = 0$) and $c := \frac{1}{2} s \delta \eta = \delta \eta = \alpha c_0 T^{-(\gamma + \beta)}$ (since $s = 2$). For every $u \ge 0$, the flow on link $1$ is $x^t = F(u_t)$, where:
- `FTPL-Unif`: $F(u) = \frac{1}{2}(1 - u)^2$ for $u \in [0, 1]$ and $0$ for $u \ge 1$ (since for $U_1, U_2 \stackrel{\mathrm{iid}}{\sim} \mathrm{Unif}[0, 1]$, $\Pr[U_2 - U_1 > u] = \frac{1}{2}(1 - u)^2$);
- `FTPL-Exp`: $F(u) = \frac{1}{2} e^{-u}$ (since for $E_1, E_2 \stackrel{\mathrm{iid}}{\sim} \mathrm{Exp}(1)$, $\Pr[E_2 - E_1 > u] = \frac{1}{2} e^{-u}$);
- `Hedge`: $F(u) = 1/(1 + e^u)$.

In all three cases, $F$ is continuous, non-increasing on $\mathbb{R}$, strictly decreasing on $[0, u_0]$ where $u_0 := F^{-1}(a) > 0$, satisfies $F(0) = 1/2 > a$, and is $1$-Lipschitz on $[0, \infty)$:
- `FTPL-Unif`: $F(u) - F(v) = \frac{1}{2}(v - u)(2 - u - v) \in [0, v - u]$ for $0 \le u \le v \le 1$;
- `FTPL-Exp`: $|F'(u)| = \frac{1}{2} e^{-u} \le 1/2 \le 1$ for $u \ge 0$;
- `Hedge`: $|F'(u)| = \frac{e^u}{(1 + e^u)^2} \le 1/4 \le 1$ since $(1 + z)^2 - 4z = (1 - z)^2 \ge 0$.

**Step 1 (Exact drift and global upper bound on $u_t$).** Assume $\delta \le a = 1/10$. For every $x \in [0, 1/2]$, we have $1 - x \ge 1/2 \ge \delta/2$, so $\ell_2(1 - x) = \frac{1}{2} s\delta = \delta$. Meanwhile:
- For $x \in [a, 1/2]$: $\ell_1(x) = s\delta = 2\delta$, so $\ell_1(x) - \ell_2(1 - x) = +\delta$, giving $u_{t+1} = u_t + c$.
- For $x \in [a - \delta, a]$: $\ell_1(x) \in [0, 2\delta]$, so $\ell_1(x) - \ell_2(1 - x) \in [-\delta, +\delta]$, giving $u_{t+1} - u_t \in [-c, +c]$.
- For $x \in [0, a - \delta]$: $\ell_1(x) = 0$, so $\ell_1(x) - \ell_2(1 - x) = -\delta$, giving $u_{t+1} = u_t - c$.

Let $u^* := F^{-1}(a - \delta) > u_0$ (well-defined whenever $a - \delta > 0$; if $a - \delta = 0$, take $u^* = 1$ for `FTPL-Unif` and skip the upper bound for `FTPL-Exp`/`Hedge` since $F(u) > 0$ makes $x^t \ge 0 = a - \delta$ trivially). Under conditions (ii) and (iv) ($u_0 / c + 1 \le T$ and $c < u_0$; note that (iv) is verified explicitly and also follows from (ii)–(iii) via $c^2 = (\alpha c_0)^2 T^{-(1+\beta)} < I/T \le I/2 < u_0^2$), we prove by induction that $0 \le u_t \le u^* + c$ (hence $x^t \in [0, 1/2]$) for all $t \ge 1$:
- *Base $t = 1$:* $u_1 = 0 < u^*$.
- *Step:* Assume $0 \le u_t \le u^* + c$. Since $u_t \ge 0$, $x^t = F(u_t) \le F(0) = 1/2$.
  - If $u_t \in [0, u_0]$, then $x^t \ge a$, so $u_{t+1} = u_t + c > 0$; if $u_t > u_0$, then $u_{t+1} \ge u_t - c > u_0 - c > 0$ (using $c < u_0$).
  - If $u_t > u^*$, then $x^t < a - \delta$, so $u_{t+1} = u_t - c \le u^* < u^* + c$; if $u_t \le u^*$, then $u_{t+1} \le u_t + c \le u^* + c$.

Since $F$ is $1$-Lipschitz on $[0, \infty)$, every round $t \ge 1$ satisfies
$$x^t = F(u_t) \ge F(u^* + c) \ge F(u^*) - c = a - \delta - c. \tag{1}$$

**Step 2 (Exact phase-1 excess).** Set $t_0 := \lfloor u_0 / c \rfloor + 1$. Since $u_0 / c + 1 \le T$, we have $t_0 \le T$. For every $k \in \{0, 1, \dots, t_0 - 1\}$, $k c \le u_0$, so inductively $u_{k+1} = k c$ and $x^{k+1} = F(k c) \ge a$. Because $g(u) := F(u) - a$ is non-increasing and non-negative on $[0, u_0]$ and $t_0 c > u_0$, the left Riemann sum dominates the exact integral:
$$\sum_{t=1}^{t_0} (x^t - a) = \frac{1}{c} \sum_{k=0}^{t_0 - 1} g(kc)\, c \ge \frac{1}{c} \int_0^{u_0} \bigl(F(u) - a\bigr)\, du =: \frac{I}{c}. \tag{2}$$

Evaluating the exact closed-form constants $(u_0, I)$ at $a = 1/10$:
- **`FTPL-Unif`:** $u_0 = 1 - 1/\sqrt{5} \in (0.552786, 0.552787)$, and using $5 x^2 = 1$ for $x = 1/\sqrt{5}$:
  $$I = \frac{1}{6}(1 - x^3) - \frac{1}{10}(1 - x) = \frac{1 + x}{15} = \frac{1 + 5^{-1/2}}{15} \in (0.096480, 0.096481).$$
- **`FTPL-Exp`:** $u_0 = \ln 5 \in (1.609437, 1.609438)$, and
  $$I = \frac{1}{2}(1 - 2a) - a \ln 5 = \frac{4 - \ln 5}{10} \in (0.239056, 0.239057).$$
- **`Hedge`:** $u_0 = \ln(1/a - 1) = \ln 9 \in (2.197224, 2.197225)$, and since $\int_0^{u_0} \frac{du}{1 + e^u} = \ln(2(1 - a)) = \ln(9/5)$:
  $$I = \ln(9/5) - \frac{1}{10}\ln 9 = \frac{9\ln 9 - 10\ln 5}{10} \in (0.368064, 0.368065).$$

**Step 3 (Time-average flow and equilibrium gap for $T \ge T_0$).** Combining (1) on rounds $t = t_0 + 1, \dots, T$ (at most $T$ rounds) with (2) on rounds $t = 1, \dots, t_0$, and substituting $c = \alpha c_0 T^{-(\gamma + \beta)}$ with $\gamma = (1 - \beta)/2$ (so $1 - \gamma - \beta = \gamma$):
$$\hat{x}_T - a = \frac{1}{T}\sum_{t=1}^{t_0}(x^t - a) + \frac{1}{T}\sum_{t=t_0+1}^{T}(x^t - a) \ge \frac{I}{c T} - \delta - c = T^{-\gamma}\!\left(\frac{I}{\alpha c_0} - \alpha - \alpha c_0 T^{-\beta}\right).$$

- *For Theorem 2:* Conditions (i)–(iv) hold for all $T \ge T_0$ (since $\gamma = (1 - \beta)/2 > 0$, $\delta = \alpha T^{-\gamma}$, $u_0/(c T) = \frac{u_0}{\alpha c_0} T^{-\gamma}$, and $c = \alpha c_0 T^{-(\gamma + \beta)}$ are all strictly decreasing in $T$, while $\frac{I}{\alpha c_0} - \alpha - \alpha c_0 T^{-\beta}$ is non-decreasing in $T$). Hence $\hat{x}_T - a > 0$.
- *For Theorem 1:* Setting $\beta = 1/2$, $c_0 = \sqrt{\ln 2}$, $\alpha = 1/4$, and $T_0 = 20{,}000$, the pure-integer verifier certifies:
  - (i) $\delta(T_0) = \frac{1}{4} T_0^{-1/4} \le 1/10 = a$;
  - (ii) $u_0 / c + 1 \le T_0$ for all three algorithms ($u_0 / c \approx 4466.6$ for `FTPL-Unif`, $13004.5$ for `FTPL-Exp`, $17753.9$ for `Hedge`, all $\le 19{,}999$);
  - (iii) margin coefficients $I/(\alpha\sqrt{\ln 2}) - \alpha$ in $(0.213, 0.214)$ (`FTPL-Unif`), $(0.898, 0.899)$ (`FTPL-Exp`), and $(1.518, 1.519)$ (`Hedge`), satisfying $\bigl(I/(\alpha\sqrt{\ln 2}) - \alpha\bigr)\sqrt{T_0} > \alpha\sqrt{\ln 2}$;
  - (iv) $c(T_0) = \frac{1}{4}\sqrt{\ln 2}\, T_0^{-3/4} < u_0$ for all three algorithms.
  Hence $\hat{x}_T - a > 0$ for all $T \ge 20{,}000$.

Since $a \le \hat{x}_T \le 1/2$ (as every $x^t \le 1/2$), we have $\ell_1(\hat{x}_T) = s\delta$ and $\ell_2(1 - \hat{x}_T) = \frac{1}{2} s\delta$, yielding
$$\mathrm{gap}(\hat{x}_T) = \hat{x}_T\bigl(\ell_1(\hat{x}_T) - \ell_2(1 - \hat{x}_T)\bigr) = \hat{x}_T \cdot \frac{s\delta}{2} \ge \frac{a s \alpha}{2}\, T^{-\gamma} = \frac{\alpha}{10}\, T^{-(1-\beta)/2}.$$

**Step 4 (Small-$T$ quantifier closure for $1 \le T < T_0$).** Define $\delta_{\mathrm{small}} := \min\!\bigl(a,\; \frac{u_0}{c_0 T_0^{1-\beta}}\bigr) > 0$. For any smaller horizon $1 \le T < T_0$, consider the slope-$2$ instance with $\delta = \delta_{\mathrm{small}} \in (0, a]$, where $c(T) = \delta_{\mathrm{small}} c_0 T^{-\beta}$. Since $1 - \beta > 0$ and $1 \le T < T_0$,
$$(T - 1)\, c(T) = (T - 1)\, \delta_{\mathrm{small}} c_0 T^{-\beta} < \delta_{\mathrm{small}} c_0 T_0^{1-\beta} \le u_0.$$
(For $T = 1$, the left-hand side is $0 < u_0$.) Inductively, for every round $t \in \{1, \dots, T\}$, $u_t = (t - 1) c(T) \in [0, u_0)$ and $x^t = F(u_t) \in (a, 1/2]$ (since $x^t > a$ keeps $u_{t+1} = u_t + c(T)$). Therefore $a < \hat{x}_T \le 1/2$ and
$$\mathrm{gap}(\hat{x}_T) = \hat{x}_T \cdot \frac{s\delta_{\mathrm{small}}}{2} > a \delta_{\mathrm{small}} = \frac{\delta_{\mathrm{small}}}{10}.$$
Consequently, for every $\varepsilon' \in \bigl(0,\, \min\!\bigl(\frac{\alpha}{10} T_0^{-\gamma},\; \frac{\delta_{\mathrm{small}}}{10}\bigr)\bigr]$ and every integer $T \ge 1$, no horizon $1 \le T < T_0$ achieves $\mathrm{gap}(\hat{x}_T) \le \varepsilon'$ on $\delta = \delta_{\mathrm{small}}$, while for $T \ge T_0$ on $\delta = \alpha T^{-\gamma}$ the inequality $\mathrm{gap}(\hat{x}_T) \le \varepsilon'$ forces $\frac{\alpha}{10} T^{-\gamma} \le \varepsilon'$, i.e., $T \ge \bigl(\frac{\alpha}{10\varepsilon'}\bigr)^{1/\gamma}$. At $\beta = 1/2, \alpha = 1/4$, this gives $T \ge (40\varepsilon')^{-4} = \Omega(1/(\varepsilon')^4)$ for Theorem 1, and $T \ge \bigl(\frac{\alpha}{10\varepsilon'}\bigr)^4 = \Omega_{c_0}(1/(\varepsilon')^4)$ for Theorem 2. $\square$

---

## Pure-Integer Verification Receipt

Script: target-local [verify.py](verify.py) (stdlib-only `imports=['ast','signal','sys']`, zero float/complex/`Decimal`/`Fraction`/division/modulo/power/bitops, inline AST self-audit, `signal.alarm(30)`). Exact integer `atanh` rational brackets certify $\ln 2, \ln 5, \ln 9$, exact integer square-root brackets certify $1/\sqrt{5}, \sqrt{\ln 2}, \sqrt{T_0}$, and exact integer $4$th-root brackets certify $T_0^{1/4}$ and $100^{1/4}$. Verifies conditions (i)–(iv) (including the exact $u_0/c + 1 \le T_0$ inequality using $T_0^{3/4}$ and $c < u_0$) for Theorem 1 and all `60/60` cases of Theorem 2, checks $I < 0.4\, u_0 < 2 u_0^2$, includes a negative control confirming $T_{\mathrm{fake}} = 100$ violates $u_0/c + 1 \le T$ for `Hedge`, and checks $T - 1 < T_0$ for the small-$T$ bound.

Command: `PYTHONHASHSEED=1 .venv/bin/python -u -B -W error targets/blum-evendar-ligett-toc2010.v006a008-ftpl-eps4-rate/verify.py` (exit `0`, `ALL_BEL10_PURE_INT_CHECKS_PASS`).
