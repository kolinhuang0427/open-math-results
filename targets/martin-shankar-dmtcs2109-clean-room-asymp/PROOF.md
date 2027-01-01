# Proof of Conjecture 4.5 ($m_{\mathrm{opt}}(n) \sim 3 b(n)$) and Asymptotic Case of Conjecture 4.2

- **Target:** [TARGET.md](TARGET.md) — Kimball Martin and Krishnan Shankar, *"How often should you clean your room?"*, *Discrete Mathematics and Theoretical Computer Science*, Vol. 17:1, pp. 415–444, 2015 (received 10 Jan. 2015, revised 11 May 2015, accepted 15 Jun. 2015, published `2015-06-29`; `doi:10.46298/dmtcs.2109`; VoR PDF SHA-256 `5ce56d957d058f59601cbe0cbc629a671919f7922ff980f4f28c4ee56a263ce6`).
- **Location:** **Section 4** (*An approximate problem*), **PDF p. 24 (p. 438)** for Conjecture 4.5, and **PDF p. 22 (p. 436)** for Conjecture 4.2 and Theorem 4.3.
- **Result:**
  - **Conjecture 4.5 (headline result): TRUE (unconditional).** For model $\mathcal{M}_4$ (complete memory, numbered shelves, uniform distribution), we prove the explicit two-sided bound
    $$3 b(n) - \frac{2}{25} < m_{\mathrm{opt}}(n) \le \lceil 3 b(n) \rceil < 3 b(n) + 1 \qquad (\forall\, n \ge 2^{26} = 67{,}108{,}864),$$
    holding for **every** global minimizer of $F(m)$ on $\{1, \dots, n\}$ under any tie-breaking rule. In particular, $m_{\mathrm{opt}}(n) \sim 3 b(n) \sim 3 \log_2 n$ as $n \to \infty$.
  - **Conjecture 4.2 (secondary bonus result, partial range):** Using Theorem 4.3 (p. 22), the same bound proves $m_{\mathrm{opt}}(n) - \widetilde{m}_{\mathrm{opt}}(n) \in \{0, 1, 2\}$, and hence $m_{\mathrm{opt}}(n) \ge \widetilde{m}_{\mathrm{opt}}(n)$, for **all $n \ge 2^{26}$**.
- **Scope:** **Conjecture 4.5 is proved unconditionally in full.** For **Conjecture 4.2**, this document proves only the asymptotic range $n \ge 2^{26}$ (Table 4.1 on p. 22 displays $1 \le n \le 35$ with no violations; the finite range $36 \le n < 2^{26}$ for Conjecture 4.2 is **not** proved here).

---

## 1. Exact Setup and Statements

For model $\mathcal{M}_4$ (complete memory, numbered shelves, uniform distribution on $n \ge 1$ objects), equation (1.5) (PDF p. 5 / p. 419) defines
$$b(j) := \left(1 + \frac{1}{j}\right)\log_2(j + 1) - 1, \qquad s_{\mathcal{P}}(j) := \frac{j + 1}{2} \qquad (j \ge 1).$$
*(Note: Since $\log_2 n - 1 < b(n) < \log_2 n$ for all $n \ge 16$ as shown immediately below, we have $b(n) \sim \log_2 n$, and therefore $m_{\mathrm{opt}}(n) \sim 3 b(n)$ and $m_{\mathrm{opt}}(n) \sim 3 \log_2 n$ are equivalent.)*

By equations (1.9)–(1.10) (PDF p. 6 / p. 420), $s_{\mathcal{L}}(j) = b(n)$ and $C_m = m\, b(n)$. By equation (2.18) (PDF p. 19 / p. 433) and Section 3 (PDF p. 20 / p. 434), the average total cost for threshold $1 \le m \le n$ is
$$F(m) = 2 F_{\mathcal{L}}(m) + F_{\mathcal{P}}(m), \qquad F_{\mathcal{L}}(m) := m\, b(n)\,\mathbb{E}_m\!\left[\frac{1}{\ell_m}\right], \qquad F_{\mathcal{P}}(m) := \sum_{j=1}^{m-1} \frac{j + 1}{2}\,\mathbb{E}_m\!\left[\frac{\tau_j}{\ell_m}\right],$$
and $m_{\mathrm{opt}}(n) \in \{1, \dots, n\}$ minimizes $F(m)$ (taking the smallest minimizer in case of ties, p. 4 / p. 418).

Under i.i.d. uniform draws from an $n$-element set stopped when the $m$-th distinct element is observed, let $\tau_j$ ($0 \le j \le m - 1$) be the number of repeat draws while the pile has size $j$. Then $\tau_0 = 0$ almost surely, and $\tau_1, \dots, \tau_{m-1}$ are mutually independent geometric random variables satisfying
$$\Pr[\tau_j = k] = q_j^k p_j \quad (k \in \mathbb{N}_0), \qquad q_j := \frac{j}{n}, \qquad p_j := \frac{n - j}{n},$$
so $\mathbb{E}[\tau_j] = \frac{j}{n - j}$ and $\mathbb{E}[\tau_j(\tau_j - 1)] = \frac{2 j^2}{(n - j)^2}$. Moreover, $\ell_m = m + X_m$, where $X_m := \sum_{j=1}^{m-1} \tau_j \ge 0$ (with $X_1 = 0$ and $F_{\mathcal{P}}(1) = 0$).

**Verbatim conjectures:**
- **Conjecture 4.5** (Section 4, PDF p. 24 / p. 438): *"As $n \to \infty$, we have the asymptotic $m_{\mathrm{opt}}(n) \sim 3b(n)$."*
- **Conjecture 4.2** (Section 4, PDF p. 22 / p. 436): *"Let $\mathcal{M} = \mathcal{M}_4$. Then $m_{\mathrm{opt}}(n) \ge \widetilde{m}_{\mathrm{opt}}(n)$."*

We also invoke two proved results from the paper:
- **Proposition 3.1** (PDF pp. 20–21 / pp. 434–435): $m_{\mathrm{opt}}(n) < 4 b(n)$ for all $n \ge 1$.
- **Theorem 4.3** (PDF p. 22 / p. 436): $3 b(n) - \frac{3}{2} \le \widetilde{m}_{\mathrm{opt}}(n) < 3 b(n) + \frac{1}{2}$ for all $n \ge 5$ (used solely for Conjecture 4.2).

**Elementary bracket for $b(n)$.** For every integer $n \ge 16$,
$$\log_2 n - 1 < b(n) < \log_2 n.$$
*Proof.* The lower bound follows immediately from $\left(1 + \frac{1}{n}\right)\log_2(n + 1) > \log_2 n$ (valid for all $n \ge 1$). For the upper bound, write
$$b(n) - \log_2 n = \log_2\!\left(1 + \frac{1}{n}\right) + \frac{\log_2(n + 1)}{n} - 1.$$
Both $\log_2(1 + 1/x)$ and $\frac{\log_2(x + 1)}{x}$ are strictly decreasing for $x \ge 2$ (for the latter, $\frac{d}{dx}\frac{\ln(x + 1)}{x} = \frac{\frac{x}{x+1} - \ln(x + 1)}{x^2} < 0$ since $\ln(x + 1) \ge \ln 3 > 1 > \frac{x}{x+1}$). At $n = 16$, since $17^4 = 83{,}521 < 131{,}072 = 2 \cdot 16^4$ and $17 < 32 = 2^5$, we have $\log_2(17/16) < \frac{1}{4}$ and $\log_2(17) < 5$, giving
$$b(16) - \log_2 16 = \log_2\!\left(\frac{17}{16}\right) + \frac{\log_2 17}{16} - 1 < \frac{1}{4} + \frac{5}{16} - 1 = -\frac{7}{16} < 0.$$
Thus $b(n) < \log_2 n$ for all $n \ge 16$. $\square$

---

## 2. Main Theorem and Proof

**Theorem.** For all integers $n \ge 3$ and $1 \le m \le n - 2$, write $\delta_m := \frac{6 b(n)}{(m + 1)(m + 2)}$ and define
$$E_-(m) := \frac{m^2}{2n} + \frac{6 b(n) m}{n - m} + \frac{m^3}{2(n - m)}, \qquad E_+(m) := \frac{3 b(n) m}{n} + \frac{3 b(n) m}{n - m} + \frac{m^3}{2(n - m)} + \frac{3(m + 1)^2}{4(n - m - 1)}.$$
Then
$$3 b(n) - m - \delta_m - E_-(m) \;\le\; 3(n - m)\bigl(F(m) - F(m + 1)\bigr) \;\le\; 3 b(n) - m - \delta_m + E_+(m).$$

**Corollary.** For every integer $n \ge 2^{26} = 67{,}108{,}864$:
1. Every global minimizer $m_{\mathrm{opt}}(n)$ of $F$ on $\{1, \dots, n\}$ (under any tie-breaking rule) satisfies
   $$3 b(n) - \frac{2}{25} < m_{\mathrm{opt}}(n) \le \lceil 3 b(n) \rceil < 3 b(n) + 1.$$
   In particular, $m_{\mathrm{opt}}(n) \sim 3 b(n) \sim 3 \log_2 n$ as $n \to \infty$, proving **Conjecture 4.5**.
2. $m_{\mathrm{opt}}(n) - \widetilde{m}_{\mathrm{opt}}(n) \in \{0, 1, 2\}$, and hence $m_{\mathrm{opt}}(n) \ge \widetilde{m}_{\mathrm{opt}}(n)$, proving **Conjecture 4.2** for all $n \ge 2^{26}$.

---

### Proof of the Theorem

Couple the variables for $m$ and $m + 1$ by taking mutually independent geometric variables $\tau_1, \dots, \tau_m$ together with independent copies $\tau'_1, \dots, \tau'_m$ ($\tau'_j \stackrel{d}{=} \tau_j$), so that $X_{m+1} = X_m + \tau_m$. Throughout Steps 1–2, assume $n \ge 3$ and $1 \le m \le n - 2$.

#### Step 1: Two-sided bound on $2\bigl(F_{\mathcal{L}}(m) - F_{\mathcal{L}}(m + 1)\bigr)$

For all integers $m \ge 1$ and $k \ge 0$, we have the exact identity
$$\frac{m}{m + k} = 1 - \frac{k}{m + 1} + g_m(k), \qquad g_m(k) := \frac{k(k - 1)}{(m + 1)(m + k)} \ge 0$$
(note $g_m(0) = g_m(1) = 0$). Evaluating at $k = X_m$ and taking expectations gives
$$2 F_{\mathcal{L}}(m) = 2 b(n)\!\left(1 - \frac{\mathbb{E}[X_m]}{m + 1} + r_m\right), \qquad r_m := \mathbb{E}\bigl[g_m(X_m)\bigr] \ge 0,$$
and hence
$$2\bigl(F_{\mathcal{L}}(m) - F_{\mathcal{L}}(m + 1)\bigr) = 2 b(n)\!\left(\frac{\mathbb{E}[X_{m+1}]}{m + 2} - \frac{\mathbb{E}[X_m]}{m + 1}\right) + 2 b(n)(r_m - r_{m+1}).$$

*Main term.* Since $\mathbb{E}[X_{m+1}] = \mathbb{E}[X_m] + \frac{m}{n - m}$,
$$\frac{\mathbb{E}[X_{m+1}]}{m + 2} - \frac{\mathbb{E}[X_m]}{m + 1} = \frac{m}{(m + 2)(n - m)} - \frac{\mathbb{E}[X_m]}{(m + 1)(m + 2)}.$$
Because $\frac{m(m - 1)}{2n} \le \mathbb{E}[X_m] = \sum_{j=0}^{m-1} \frac{j}{n - j} \le \frac{m(m - 1)}{2(n - m)}$ and
$$\frac{m}{m + 2} - \frac{m(m - 1)}{2(m + 1)(m + 2)} = \frac{m(m + 3)}{2(m + 1)(m + 2)} = \frac{1}{2}\!\left(1 - \frac{2}{(m + 1)(m + 2)}\right),$$
multiplying by $3(n - m) \cdot 2 b(n) = 6(n - m) b(n)$ gives (using $\frac{1}{n - m} - \frac{1}{n} = \frac{m}{n(n - m)}$ and $\frac{m(m - 1)}{(m + 1)(m + 2)} \le 1$)
$$3 b(n) - \delta_m \;\le\; 6(n - m) b(n)\!\left(\frac{\mathbb{E}[X_{m+1}]}{m + 2} - \frac{\mathbb{E}[X_m]}{m + 1}\right) \;\le\; 3 b(n) - \delta_m + \frac{3 b(n) m}{n}.$$

*Remainder term $r_m - r_{m+1} = \mathbb{E}[g_m(X_m) - g_{m+1}(X_m + \tau_m)]$.*
- **Upper bound:** For every integer $u \ge 0$,
  $$g_{m+1}(u + 1) - g_{m+1}(u) = \frac{u(2m + u + 3)}{(m + 2)(m + 1 + u)(m + 2 + u)} \ge 0,$$
  so $g_{m+1}(x + t) \ge g_{m+1}(x)$ for all integers $x, t \ge 0$. Furthermore, for all $x \ge 2$ and $m \ge 1$,
  $$\frac{1}{(m + 1)(m + x)} - \frac{1}{(m + 2)(m + 1 + x)} = \frac{2m + x + 2}{(m + 1)(m + 2)(m + x)(m + 1 + x)} \le \frac{2}{(m + 1)^2(m + 2)},$$
  because $2(m + x)(m + 1 + x) - (m + 1)(2m + x + 2) = 3mx + 2x^2 + x - 2m - 2 \ge 4m + 8 > 0$ for $x \ge 2$. Since $g_m(x) = g_{m+1}(x) = 0$ for $x \in \{0, 1\}$, we obtain $g_m(x) - g_{m+1}(x + t) \le \frac{2 x(x - 1)}{(m + 1)^2(m + 2)}$ for all integers $x, t \ge 0$. By independence of $\tau_1, \dots, \tau_{m-1}$,
  $$\mathbb{E}[X_m(X_m - 1)] = \sum_{j=1}^{m-1} \mathbb{E}[\tau_j(\tau_j - 1)] + \sum_{\substack{1 \le i, j \le m - 1 \\ i \neq j}} \mathbb{E}[\tau_i]\mathbb{E}[\tau_j] = \sum_{j=1}^{m-1} \frac{j^2}{(n - j)^2} + \mathbb{E}[X_m]^2 \le \frac{m^3}{3(n - m)^2} + \frac{m^4}{4(n - m)^2}$$
  (using $\sum_{j=0}^{m-1} j^2 = \frac{(m - 1)m(2m - 1)}{6} \le \frac{m^3}{3}$ and $\mathbb{E}[X_m] \le \frac{m^2}{2(n - m)}$). Since
  $$2\!\left(\frac{m^2}{3} + \frac{m^3}{4}\right) = \frac{2m^2}{3} + \frac{m^3}{2} \le \frac{1}{2}(m^3 + 4m^2 + 5m + 2) = \frac{1}{2}(m + 1)^2(m + 2),$$
  we obtain $r_m - r_{m+1} \le \frac{m}{2(n - m)^2}$, and hence
  $$6(n - m) b(n)(r_m - r_{m+1}) \le \frac{3 b(n) m}{n - m}.$$

- **Lower bound:** For all integers $x, t \ge 0$, since $(m + 2)(m + 1 + x + t) > (m + 1)(m + x)$,
  $$g_{m+1}(x + t) - g_m(x) \le \frac{(x + t)(x + t - 1) - x(x - 1)}{(m + 2)(m + 1 + x + t)} = \frac{2xt + t(t - 1)}{(m + 2)(m + 1 + x + t)} \le \frac{2xt + t(t - 1)}{(m + 2)^2}$$
  (at $t = 0$ the numerator vanishes; for $t \ge 1$ we have $m + 1 + x + t \ge m + 2$). Taking expectations by independence of $X_m$ and $\tau_m$,
  $$r_{m+1} - r_m \le \frac{2\,\mathbb{E}[X_m]\,\mathbb{E}[\tau_m] + \mathbb{E}[\tau_m(\tau_m - 1)]}{(m + 2)^2} \le \frac{\frac{m^2(m - 1)}{(n - m)^2} + \frac{2 m^2}{(n - m)^2}}{(m + 2)^2} = \frac{m^2(m + 1)}{(m + 2)^2(n - m)^2} \le \frac{m}{(n - m)^2},$$
  since $m(m + 1) < (m + 2)^2$. Multiplying by $6(n - m) b(n)$ gives
  $$6(n - m) b(n)(r_m - r_{m+1}) \ge -\frac{6 b(n) m}{n - m}.$$

#### Step 2: Exact identity and two-sided bound on $F_{\mathcal{P}}(m + 1) - F_{\mathcal{P}}(m)$

**Lemma.** For every $1 \le j \le m - 1$, let $G'_j := 1 + \tau'_j \ge 1$ be an independent copy of $1 + \tau_j$. Then
$$\mathbb{E}_m\!\left[\frac{\tau_j}{\ell_m}\right] = \frac{j}{n - j}\,\mathbb{E}_m\!\left[\frac{1}{\ell_m + G'_j}\right].$$

*Proof.* Set $S_j := \ell_m - 1 - \tau_j \ge 1$, which is independent of $(\tau_j, G'_j)$. Condition on $S_j = s$. For each integer $u \ge 1$, there are exactly $u$ pairs $(t, g) \in \mathbb{N}_0 \times \mathbb{N}$ with $t + g = u$ (namely $(0, u), (1, u - 1), \dots, (u - 1, 1)$). Since all terms are nonnegative, Tonelli's theorem gives
$$\mathbb{E}\!\left[\frac{\tau_j}{s + 1 + \tau_j}\right] = \sum_{u=1}^{\infty} \frac{u\, q_j^u p_j}{s + 1 + u} = \frac{q_j}{p_j} \sum_{t=0}^{\infty} \sum_{g=1}^{\infty} \frac{(q_j^t p_j)(q_j^{g-1} p_j)}{s + 1 + t + g} = \frac{q_j}{p_j}\,\mathbb{E}\!\left[\frac{1}{s + 1 + \tau_j + G'_j}\right].$$
Since $q_j / p_j = \frac{j}{n - j}$ and $S_j + 1 + \tau_j + G'_j = \ell_m + G'_j$, taking expectations over $S_j$ yields the identity. $\square$

Put $Y_{m, j} := X_m + \tau'_j \ge 0$ (so $\ell_m + G'_j = m + 1 + Y_{m, j}$), $w_j := \frac{j(j + 1)}{2(n - j)}$, and $W_m := \sum_{j=1}^{m-1} w_j$ (with $W_1 = 0$). Using $\frac{1}{m + 1 + y} = \frac{1}{m + 1} - h_m(y)$ with $h_m(y) := \frac{y}{(m + 1)(m + 1 + y)} \ge 0$, we obtain
$$F_{\mathcal{P}}(m) = \frac{W_m}{m + 1} - \varepsilon_m, \qquad \varepsilon_m := \sum_{j=1}^{m-1} w_j\,\mathbb{E}\bigl[h_m(Y_{m, j})\bigr] \ge 0,$$
and therefore
$$F_{\mathcal{P}}(m + 1) - F_{\mathcal{P}}(m) = \left(\frac{W_{m+1}}{m + 2} - \frac{W_m}{m + 1}\right) + (\varepsilon_m - \varepsilon_{m+1}).$$

*Main term.* Using $W_{m+1} = W_m + \frac{m(m + 1)}{2(n - m)}$,
$$\frac{W_{m+1}}{m + 2} - \frac{W_m}{m + 1} = \frac{m(m + 1)}{2(m + 2)(n - m)} - \frac{W_m}{(m + 1)(m + 2)}.$$
Since $\sum_{j=1}^{m-1} j(j + 1) = \frac{(m - 1)m(m + 1)}{3}$, we have $\frac{(m - 1)m(m + 1)}{6n} \le W_m \le \frac{(m - 1)m(m + 1)}{6(n - m)}$. Using $\frac{m(m + 1)}{2(m + 2)} - \frac{m(m - 1)}{6(m + 2)} = \frac{m(2m + 4)}{6(m + 2)} = \frac{m}{3}$ and multiplying by $3(n - m)$ gives (for all $m \ge 1$, including $m = 1$ where $W_1 = 0$)
$$m \;\le\; 3(n - m)\!\left(\frac{W_{m+1}}{m + 2} - \frac{W_m}{m + 1}\right) \;\le\; m + \frac{m^2(m - 1)}{2(m + 2)n} \;\le\; m + \frac{m^2}{2n}.$$

*Remainder term.* Under our coupling, $Y_{m+1, j} = Y_{m, j} + \tau_m$ for $1 \le j \le m - 1$, so
$$\varepsilon_m - \varepsilon_{m+1} = \sum_{j=1}^{m-1} w_j\,\mathbb{E}\bigl[h_m(Y_{m, j}) - h_{m+1}(Y_{m, j} + \tau_m)\bigr] - w_m\,\mathbb{E}\bigl[h_{m+1}(Y_{m+1, m})\bigr].$$

- **Upper bound:** Drop the nonpositive $-w_m$ term. Since $h_{m+1}(y + t) \ge h_{m+1}(y)$ and, for all $y \ge 0$ and $m \ge 1$,
  $$h_m(y) - h_{m+1}(y) = \frac{y(2m + y + 3)}{(m + 1)(m + 2)(m + 1 + y)(m + 2 + y)} \le \frac{2y}{(m + 1)^2(m + 2)}$$
  (as $2(m + 1 + y)(m + 2 + y) - (m + 1)(2m + y + 3) = 3my + 2y^2 + m + 5y + 1 > 0$), we get $\varepsilon_m - \varepsilon_{m+1} \le \sum_{j=1}^{m-1} w_j\,\frac{2\,\mathbb{E}[Y_{m, j}]}{(m + 1)^2(m + 2)}$. For $1 \le j \le m - 1$, $\mathbb{E}[Y_{m, j}] = \mathbb{E}[X_m] + \frac{j}{n - j} \le \frac{m(m - 1)}{2(n - m)} + \frac{m}{n - m} = \frac{m(m + 1)}{2(n - m)}$. Combining with $W_m \le \frac{(m - 1)m(m + 1)}{6(n - m)}$ yields
  $$3(n - m)(\varepsilon_m - \varepsilon_{m+1}) \le 3(n - m) \cdot \frac{(m - 1)m(m + 1)}{6(n - m)} \cdot \frac{m}{(m + 1)(m + 2)(n - m)} = \frac{(m - 1)m^2}{2(m + 2)(n - m)} \le \frac{m^3}{2(n - m)}.$$

- **Lower bound:** For all integers $y, t \ge 0$, since $h_{m+1}(y) \le h_m(y)$,
  $$h_{m+1}(y + t) - h_m(y) \le h_{m+1}(y + t) - h_{m+1}(y) = \frac{t}{(m + 2 + y)(m + 2 + y + t)} \le \frac{t}{(m + 2)^2},$$
  and $h_{m+1}(Y_{m+1, m}) \le \frac{Y_{m+1, m}}{(m + 2)^2}$. Since $\mathbb{E}[\tau_m] = \frac{m}{n - m}$ and
  $$\mathbb{E}[Y_{m+1, m}] = \mathbb{E}[X_{m+1}] + \frac{m}{n - m} \le \frac{m(m + 1)}{2(n - m - 1)} + \frac{m}{n - m - 1} = \frac{m(m + 3)}{2(n - m - 1)} \le \frac{(m + 1)(m + 2)}{2(n - m - 1)},$$
  multiplying by $3(n - m)$ gives
  $$\begin{aligned}
  3(n - m)(\varepsilon_{m+1} - \varepsilon_m)
  &\le 3(n - m)\!\left(\frac{W_m\, m}{(n - m)(m + 2)^2} + \frac{m(m + 1)}{2(n - m)} \cdot \frac{(m + 1)(m + 2)}{2(n - m - 1)(m + 2)^2}\right) \\
  &\le \frac{(m - 1)m^2(m + 1)}{2(m + 2)^2(n - m)} + \frac{3m(m + 1)^2}{4(m + 2)(n - m - 1)} \\
  &\le \frac{m^3}{2(n - m)} + \frac{3(m + 1)^2}{4(n - m - 1)},
  \end{aligned}$$
  using $(m - 1)(m + 1) < (m + 2)^2$ and $m < m + 2$.

Combining Steps 1 and 2 via $3(n - m)\bigl(F(m) - F(m + 1)\bigr) = 6(n - m)\bigl(F_{\mathcal{L}}(m) - F_{\mathcal{L}}(m + 1)\bigr) - 3(n - m)\bigl(F_{\mathcal{P}}(m + 1) - F_{\mathcal{P}}(m)\bigr)$ yields the Theorem. $\square$

---

### Step 3: Proof of the Corollary (all $n \ge 2^{26}$)

Fix any integer $n \ge 2^{26} = 67{,}108{,}864$, and put $B := \log_2 n \ge 26$. Since $n \ge 16$, we have $B - 1 < b(n) < B$, so $b(n) > 25$. By Proposition 3.1 (p. 20), every global minimizer $m_{\mathrm{opt}}(n)$ satisfies $m_{\mathrm{opt}}(n) < 4 b(n) < 4 B$, and hence $m_{\mathrm{opt}}(n) \le \lfloor 4 b(n) \rfloor$.

Let $m$ be any integer with $1 \le m \le \lfloor 4 b(n) \rfloor < 4 B$. The function $x \mapsto \frac{4 \log_2 x + 1}{x} = \frac{4 \log_2 x}{x} + \frac{1}{x}$ is strictly decreasing for $x > e$ (both $\frac{\ln x}{x}$ and $\frac{1}{x}$ have negative derivatives on $(e, \infty)$), so
$$\frac{m + 1}{n} < \frac{4 B + 1}{n} \le \frac{4 \cdot 26 + 1}{2^{26}} = \frac{105}{67{,}108{,}864} < \frac{1}{10^5}.$$
Hence $n - m > n - m - 1 > \left(1 - 10^{-5}\right) n$ (in particular $m \le n - 2$). Also $m + 1 < 4 B + 1 \le \frac{105}{26} B$ (as $B \ge 26$), $b(n) < B$, and $B^2 \le \frac{B^3}{26}$. Substituting into $E_-(m)$ and $E_+(m)$ gives exact rational coefficient bounds:
$$\begin{aligned}
E_-(m) &< \left[\frac{8}{26} + \frac{24}{26\left(1 - 10^{-5}\right)} + \frac{32}{1 - 10^{-5}}\right]\frac{B^3}{n} < \frac{34 B^3}{n}, \\
E_+(m) &< \left[\frac{12}{26} + \frac{12 + \frac{3}{4}\left(\frac{105}{26}\right)^2}{26\left(1 - 10^{-5}\right)} + \frac{32}{1 - 10^{-5}}\right]\frac{B^3}{n} < \frac{34 B^3}{n}.
\end{aligned}$$
(Check: $\frac{3}{4}\!\left(\frac{105}{26}\right)^2 = \frac{33{,}075}{2{,}704} < 13$, so $12 + \frac{33{,}075}{2{,}704} < 25$ (as $32{,}448 + 33{,}075 = 65{,}523 < 67{,}600 = 25 \cdot 2{,}704$), giving $\frac{12}{26} + \frac{25}{26} + 32 = \frac{37}{26} + 32 < \frac{3}{2} + 32 = \frac{67}{2}$ (as $74 < 78$), and $\frac{67}{2(1 - 10^{-5})} < 34$ since $67 \cdot 10^5 = 6{,}700{,}000 < 6{,}799{,}932 = 68 \cdot 99{,}999$; the $E_-$ bracket is strictly smaller because $\frac{8}{26} + \frac{24}{26} = \frac{32}{26} < \frac{37}{26}$.)

For any $p > 0$, $\frac{d}{dx}\frac{(\log_2 x)^p}{x} = \frac{(\log_2 x)^{p-1}(p/\ln 2 - \log_2 x)}{x^2} < 0$ whenever $\log_2 x > \frac{p}{\ln 2}$. Using the elementary bound $\ln 2 > \frac{693}{1000}$, we have $\frac{p}{\ln 2} \le \frac{4}{\ln 2} < \frac{4000}{693} < 6 < 26 \le B$ for $p \in \{3, 4\}$. Hence:
$$\frac{34 B^3}{n} \le \frac{34 \cdot 26^3}{2^{26}} = \frac{37{,}349}{4{,}194{,}304} < \frac{1}{100}, \qquad \frac{34 B^4}{n} \le \frac{34 \cdot 26^4}{2^{26}} = \frac{485{,}537}{2{,}097{,}152} < \frac{7}{20}.$$

1. **Strict decrease up to $3 b(n) - \frac{2}{25}$:** Let $m$ be any integer with $1 \le m \le 3 b(n) - \frac{2}{25}$. Using $b(n) > 25$:
   - if $m = 1$: $3 b(n) - 1 - \delta_1 = 2 b(n) - 1 > 49 > \frac{1}{100}$;
   - if $m = 2$: $3 b(n) - 2 - \delta_2 = \frac{5}{2} b(n) - 2 > \frac{121}{2} > \frac{1}{100}$;
   - if $3 \le m \le 2 b(n)$: $\delta_m \le \frac{6 b(n)}{4 \cdot 5} = \frac{3}{10} b(n)$, so $3 b(n) - m - \delta_m \ge \frac{7}{10} b(n) > \frac{35}{2} > \frac{1}{100}$;
   - if $2 b(n) < m \le 3 b(n) - \frac{2}{25}$: $(m + 1)(m + 2) > 4 b(n)^2$, so $\delta_m < \frac{3}{2 b(n)} < \frac{3}{50}$, whence $3 b(n) - m - \delta_m > \frac{2}{25} - \frac{3}{50} = \frac{1}{50} > \frac{1}{100}$.

   In all four cases, the Theorem yields $3(n - m)\bigl(F(m) - F(m + 1)\bigr) > \frac{1}{100} - E_-(m) > 0$, so $F(m) > F(m + 1)$ strictly. Therefore $F(1) > F(2) > \dots > F\bigl(\lfloor 3 b(n) - \frac{2}{25} \rfloor + 1\bigr)$ (noting $\lfloor 3 b(n) - \frac{2}{25} \rfloor + 1 < 3 b(n) + 1 < 4 b(n) < n$), so every global minimizer satisfies $m_{\mathrm{opt}}(n) \ge \lfloor 3 b(n) - \frac{2}{25} \rfloor + 1 > 3 b(n) - \frac{2}{25}$.

2. **Strict increase from $\lceil 3 b(n) \rceil$ to $\lfloor 4 b(n) \rfloor$:** Let $m$ be any integer with $\lceil 3 b(n) \rceil \le m \le \lfloor 4 b(n) \rfloor - 1$ (nonempty since $b(n) > 25$ implies $\lfloor 4 b(n) \rfloor - 1 - \lceil 3 b(n) \rceil > b(n) - 3 > 22$). Then $3 b(n) - m \le 0$. Using $b(n) > B - 1 \ge \frac{25}{26} B$, $m + 1 < 4 B + 1 \le \frac{105}{26} B$, and $m + 2 < 4 B + 2 \le \frac{106}{26} B$, we get
   $$\delta_m = \frac{6 b(n)}{(m + 1)(m + 2)} > \frac{6 \cdot 25 \cdot 26}{105 \cdot 106\, B} = \frac{130}{371\, B} > \frac{7}{20\, B} > \frac{34 B^3}{n} > E_+(m)$$
   (since $130 \cdot 20 = 2600 > 2597 = 7 \cdot 371$). By the Theorem, $3(n - m)\bigl(F(m) - F(m + 1)\bigr) \le -\delta_m + E_+(m) < 0$, so $F(m) < F(m + 1)$ strictly for all $\lceil 3 b(n) \rceil \le m \le \lfloor 4 b(n) \rfloor - 1$. Combined with Proposition 3.1 ($m_{\mathrm{opt}}(n) \le \lfloor 4 b(n) \rfloor$), this forces every global minimizer (under any tie-breaking rule) to satisfy $m_{\mathrm{opt}}(n) \le \lceil 3 b(n) \rceil < 3 b(n) + 1$.

Together, (1) and (2) yield $3 b(n) - \frac{2}{25} < m_{\mathrm{opt}}(n) < 3 b(n) + 1$ for all $n \ge 2^{26}$. Dividing by $3 b(n) \to \infty$ gives $\frac{m_{\mathrm{opt}}(n)}{3 b(n)} \to 1$, proving **Conjecture 4.5** (and since $b(n) \sim \log_2 n$, also $m_{\mathrm{opt}}(n) \sim 3 \log_2 n$).

3. **Conjecture 4.2 for $n \ge 2^{26}$:** By Theorem 4.3 (p. 22), $3 b(n) - \frac{3}{2} \le \widetilde{m}_{\mathrm{opt}}(n) < 3 b(n) + \frac{1}{2}$ for all $n \ge 5$. Combining with $3 b(n) - \frac{2}{25} < m_{\mathrm{opt}}(n) < 3 b(n) + 1$ yields
   $$-1 < -\frac{29}{50} < m_{\mathrm{opt}}(n) - \widetilde{m}_{\mathrm{opt}}(n) < \frac{5}{2}.$$
   Since $m_{\mathrm{opt}}(n) - \widetilde{m}_{\mathrm{opt}}(n)$ is an integer, $m_{\mathrm{opt}}(n) - \widetilde{m}_{\mathrm{opt}}(n) \in \{0, 1, 2\}$, so $m_{\mathrm{opt}}(n) \ge \widetilde{m}_{\mathrm{opt}}(n)$ for all $n \ge 2^{26}$. $\square$

---

## 3. Scope and Methodological Notes

- **What is proved:** **Conjecture 4.5** (*DMTCS* **17:1**, p. 438) unconditionally in full (with the explicit bound $3 b(n) - \frac{2}{25} < m_{\mathrm{opt}}(n) \le \lceil 3 b(n) \rceil$ for all $n \ge 2^{26}$), and **Conjecture 4.2** (p. 436) for all $n \ge 2^{26}$.
- **What remains open here:** For **Conjecture 4.2**, the finite range $36 \le n < 2^{26}$ is not proved here (Table 4.1 on p. 22 lists $1 \le n \le 35$ with no violations). Models $\mathcal{M}_1, \mathcal{M}_2, \mathcal{M}_3$ and non-uniform distributions (Section 5) are not addressed.
- **Verification status:** This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review. Every equation, proposition, theorem, and table value cited from Martin and Shankar (eq. (1.5), (1.9)–(1.10), (2.18), Proposition 3.1, Conjecture 4.2, Theorem 4.3, Table 4.1, and Conjecture 4.5) was checked directly against the compiled published VoR PDF of `doi:10.46298/dmtcs.2109`. Earlier background references cited within that paper were not re-read in full here.
