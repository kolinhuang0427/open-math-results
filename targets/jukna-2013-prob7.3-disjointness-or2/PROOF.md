# Exact Exponent of $\mathsf{OR}_2(D_n)$: $\Theta_{\operatorname{polylog}}(n^{\frac{1}{2}\log_2 5})$

We prove that for $n = 2^k$ ($k \ge 1$), the minimum size $\mathsf{OR}_2(D_n)$ of a depth-$2$ rectifier ($\mathsf{OR}_2$) network computing the $n \times n$ set-disjointness / Kneser–Sierpiński matrix $D_n = D_2^{\otimes k}$ satisfies
$$\Omega\!\left(\frac{n^{\frac{1}{2}\log_2 5}}{\sqrt{\log n}}\right) \;\le\; \mathsf{OR}_2(D_n) \;\le\; O\!\left(n^{\frac{1}{2}\log_2 5} \cdot (\log n)^5\right).$$
This provides the first complete formal elementary proof resolving the explicit open problem posed in the Remark after Theorem 8 (`th:ks`, Section 6, Remark 12, p. 11) of Chistikov, Iván, Lubiw, and Shallit (`arXiv:1509.07588v2`; *STACS 2017*, *LIPIcs* **66**:23:1–23:14, `doi:10.4230/LIPIcs.STACS.2017.23`, Section 4, Remark after Theorem 9, p. 23:11; `fgc.tex` L1319–1333): *"Numerical experiments seem to indicate that the actual value of $\mathsf{OR}_2(D_n)$ is within a $\operatorname{polylog}(n)$ factor from $n^{\frac{1}{2}\log 5}$, but no formal proof is known to us"* (and reiterated in Sergeev, `arXiv:2212.01776v1`, L140: $N^{1.16} \prec \mathsf{OR}_2(D_N) \prec N^{1.17}$).

**Prior-art boundary (Alman–Li 2025 & Ye 2026):**
- **Alman and Li (`arXiv:2509.14489v1`, *FOCS 2025*, `doi:10.1109/FOCS63196.2025.00074`, Appendix C, L2515–2614):** state $\sigma_{\mathrm{OR}}(R) = \sqrt{5}$ (i.e., $\mathsf{OR}_2(D_n) = n^{\frac{1}{2}\log_2 5 + o(1)}$), explicitly *"omitting the details of a straightforward but messy optimization in the last step"* (L2582) and asserting without proof that *"the maximum is taken at $p = q = 0.4$ and $\mu = 0.5$"* (L2612–2613); their continuity discretization also loses $n^{o(1)}$ rather than $\operatorname{polylog}(n)$. *(Note: we inspected `arXiv:2509.14489v1`; the paywalled *FOCS 2025* camera-ready VoR was not inspected.)*
- **Ye (`arXiv:2612.05835v1`, 2026-12-03):** proves the $\operatorname{polylog}(n)$ upper bound $V_{1/2}(D_n) \le n^{\frac{1}{2}\log_2 5}\cdot\operatorname{polylog}(n)$ for the spectral-weight cost $V_{1/2} = \min \sum \sqrt{a_m b_m} \le \frac{1}{2}\mathsf{OR}_2(D_n)$ (`thm:or-ferrers`, `thm:or-gauge`), and in `ex:or-r1` explicitly defers $\mathsf{OR}_2(D_n)$'s global exponent $\frac{1}{2}\log_2 5$ to Alman–Li (`2509.14489v1`).
- **Exact contribution of this proof:** (1) closes the omitted global optimization step in Alman–Li Appendix C via a self-contained elementary proof using the explicit linear bipartition rule $\sigma(\alpha, \beta) = \mathrm{clamp}_{[\alpha, 1-\beta]}(\frac{1}{2} + q(\alpha - \beta))$, and (2) sharpens Alman–Li's $n^{o(1)}$ factor to explicit $\operatorname{polylog}(n)$ bounds $\Omega(n^{\frac{1}{2}\log_2 5}/\sqrt{\log n}) \le \mathsf{OR}_2(D_n) \le O(n^{\frac{1}{2}\log_2 5}(\log n)^5)$, matching the $\operatorname{polylog}(n)$ form requested in `arXiv:1509.07588v2` / *STACS 2017* p. 23:11.

*(Scope note: Closing the remaining `polylog(n)` gap of $(\log n)^{5.5}$ for Jukna–Sergeev (2013) Problem 7.3's exact $\Theta(\cdot)$ order of magnitude is **not** claimed. We do not claim first announcement of the $\frac{1}{2}\log_2 5$ exponent, which is stated in Alman–Li `arXiv:2509.14489v1` Appendix C.)*

---

## 1. Preliminaries

For $n = 2^k$, index the rows and columns of $D_n$ by subsets $X, Y \subseteq [k] = \{1, \dots, k\}$, with $D_n[X, Y] = 1 \iff X \cap Y = \emptyset$. A **covering** (depth-$2$ rectifier network) of $D_n$ is a family of all-$1$ rectangles $\{A_i \times B_i\}_{i=1}^N$ whose union equals $\{(X, Y) : X \cap Y = \emptyset\}$; its cost is $\mathsf{OR}_2 = \sum_{i=1}^N (|A_i| + |B_i|)$ (and under the direct-wire convention allowing `1`-edge wires when $\min(|A_i|, |B_i|) = 1$, cost is at most $\sum_i (|A_i| + |B_i|)$ and at least $\sum_i \sqrt{|A_i|\cdot |B_i|}$).

For $0 \le x, y \le k$ with $x + y \le k$, let $D^{x,y}_{[k]}$ be the submatrix of $D_n$ indexed by $x$-subsets and $y$-subsets of $[k]$. Write
$$H_{\mathrm{nat}}(\lambda) = -\lambda \ln \lambda - (1-\lambda)\ln(1-\lambda), \qquad H_3(\alpha, \beta, c) = -\alpha \ln\alpha - \beta \ln\beta - c\ln c$$
(with $0 \ln 0 = 0$). We use natural logarithms throughout.

**Elementary Binomial Bounds (Lemma 1).**
1. For all integers $m \ge 1$ and $0 \le a \le m$:
   $$\frac{1}{m + 1}\exp\bigl(m H_{\mathrm{nat}}(a/m)\bigr) \le \binom{m}{a} \le \exp\bigl(m H_{\mathrm{nat}}(a/m)\bigr).$$
   *Proof.* Let $p = a/m$. For $a \in \{0, m\}$ both bounds are immediate. Otherwise $1 = (p + (1-p))^m = \sum_{j=0}^m \binom{m}{j} p^j (1-p)^{m-j}$. Setting $t_j = \binom{m}{j} p^j (1-p)^{m-j}$, we have $t_j/t_{j-1} = \frac{(m-j+1)a}{j(m-a)}$, which is $\ge 1$ iff $j \le a$. Thus $t_a = \max_j t_j$, giving $\frac{1}{m+1} \le t_a \le 1$; since $t_a = \binom{m}{a} \exp(-m H_{\mathrm{nat}}(a/m))$, the claim follows. $\square$
2. For all integers $x, y, c \ge 0$ with $x + y + c = k \ge 1$:
   $$\binom{k}{x, y, c} \le \exp\bigl(k H_3(x/k, y/k, c/k)\bigr).$$
   *Proof.* By the multinomial theorem, $1 = (x/k + y/k + c/k)^k \ge \binom{k}{x, y, c} (x/k)^x (y/k)^y (c/k)^c$. $\square$

---

## 2. Main Exponent Inequality

Let
$$q := \frac{\ln 2}{\ln 5} = \frac{1}{\log_2 5} \approx 0.430677.$$
Note the exact identities $5^q = 2$, $2/5 < q < 1/2$ (since $2^5 = 32 > 25 = 5^2$ and $2^2 = 4 < 5$), and $1 - 2q = \frac{\ln(5/4)}{\ln 5} > 0$. Define the symmetric linear rule on the simplex $T = \{(\alpha, \beta) : \alpha \ge 0, \beta \ge 0, \alpha + \beta \le 1\}$ (writing $c = 1 - \alpha - \beta$):
$$\sigma(\alpha, \beta) := \mathrm{clamp}_{[\alpha,\, 1-\beta]}\!\left(\frac{1}{2} + q(\alpha - \beta)\right).$$
Observe $\sigma(\beta, \alpha) = 1 - \sigma(\alpha, \beta)$.

**Theorem 1 (Key Entropy Inequality).** For every $(\alpha, \beta) \in T$, writing $c = 1 - \alpha - \beta$ and $\sigma = \sigma(\alpha, \beta)$,
$$G(\alpha, \beta) := H_3(\alpha, \beta, c) - \min\!\Bigl(\sigma H_{\mathrm{nat}}(\alpha/\sigma),\, (1 - \sigma) H_{\mathrm{nat}}(\beta/(1 - \sigma))\Bigr) \le \frac{1}{2}\ln 5.$$
*(With convention $0 H_{\mathrm{nat}}(0/0) = 0$.)*

*Proof.* By the symmetry $(\alpha, \beta) \mapsto (\beta, \alpha)$ and $\sigma(\beta, \alpha) = 1 - \sigma(\alpha, \beta)$, it suffices to show that for every $(\alpha, \beta) \in T$,
$$G_1(\alpha, \beta) := H_3(\alpha, \beta, c) - \sigma H_{\mathrm{nat}}(\alpha/\sigma) \le \frac{1}{2}\ln 5.$$
Cancel the $-\alpha\ln\alpha$ and $+\alpha\ln\alpha$ terms to simplify:
$$G_1(\alpha, \beta) = -\beta\ln\beta - c\ln c - \sigma\ln\sigma + (\sigma - \alpha)\ln(\sigma - \alpha).$$
*(Note: for $\sigma = \alpha$, the last term is $0$ and $G_1(\alpha, \beta) = H_3(\alpha, \beta, c)$.)*

The clamp rule partitions $T$ into three regions:

### Region A: $\frac{1}{2} + q(\alpha - \beta) < \alpha \iff (1 - q)\alpha + q\beta > \frac{1}{2}$ (so $\sigma = \alpha$)
Here $G_1(\alpha, \beta) = H_3(\alpha, \beta, c)$. Take the probability triple $(p_1, p_2, p_3) = (\frac{5}{8}, \frac{1}{3}, \frac{1}{24})$. By Gibbs' inequality ($D_{\mathrm{KL}} \ge 0$),
$$H_3(\alpha, \beta, c) \le -\alpha\ln\frac{5}{8} - \beta\ln\frac{1}{3} - c\ln\frac{1}{24} = \ln 24 - \alpha\ln 15 - \beta\ln 8.$$
Note that $\frac{\ln 15}{1 - q} \le \frac{\ln 8}{q} \iff 15^q \le 8^{1-q} \iff 120^q \le 8 = 2^3 \iff 120 \le 5^3 = 125$, which holds! Hence
$$\alpha\ln 15 + \beta\ln 8 \ge \frac{\ln 15}{1 - q}\bigl((1 - q)\alpha + q\beta\bigr) \ge \frac{\ln 15}{2(1 - q)},$$
so $G_1(\alpha, \beta) \le \ln 24 - \frac{\ln 15}{2(1 - q)} < \frac{1}{2}\ln 5$ (gap $> 4.97 \times 10^{-3}$, verified in pure-integer interval arithmetic in `verify.py`).

### Region A': $\frac{1}{2} + q(\alpha - \beta) > 1 - \beta \iff q\alpha + (1 - q)\beta > \frac{1}{2}$ (so $\sigma = 1 - \beta$)
Here $u := \sigma - \alpha = c$. Thus the $-c\ln c$ and $+c\ln c$ terms cancel identically:
$$G_1(\alpha, \beta) = -\beta\ln\beta - (1-\beta)\ln(1-\beta) = H_{\mathrm{nat}}(\beta) \le \ln 2 < \frac{1}{2}\ln 5$$
(since $2^2 = 4 < 5$).

### Region B: $(1-q)\alpha + q\beta \le \frac{1}{2}$ and $q\alpha + (1-q)\beta \le \frac{1}{2}$ (so $\sigma = \frac{1}{2} + q(\alpha - \beta) \in [\alpha, 1-\beta]$)
Write $u = \sigma - \alpha \ge 0$ and $v = 1 - \sigma - \beta \ge 0$ ($u + v = c$). Since $\beta + c + \sigma - u = 1$ and
$$\beta_0 = \frac{2}{5}, \quad c_0 = \frac{1}{5}, \quad \sigma_0 = \frac{1}{2}, \quad u_0 = \frac{1}{10}$$
satisfy $\frac{2}{5}\ln\frac{2}{5} + \frac{1}{5}\ln\frac{1}{5} + \frac{1}{2}\ln\frac{1}{2} - \frac{1}{10}\ln\frac{1}{10} = -\frac{1}{2}\ln 5$, we define
$$\Delta_1(\alpha, \beta) := \frac{1}{2}\ln 5 - G_1(\alpha, \beta) = \beta\ln\frac{\beta}{2/5} + c\ln\frac{c}{1/5} + \sigma\ln\frac{\sigma}{1/2} - u\ln\frac{u}{1/10}.$$
(Check linear term: $\beta\ln(5/2) + c\ln 5 + \sigma\ln 2 - u\ln 10$. Substitute $c = 1 - \alpha - \beta$, $\sigma = \frac{1}{2} + q(\alpha - \beta)$, $u = \frac{1}{2} - (1-q)\alpha - q\beta$:
- constant: $\ln 5 + \frac{1}{2}\ln 2 - \frac{1}{2}\ln 10 = \frac{1}{2}\ln 5$;
- coeff of $\alpha$: $-\ln 5 + q\ln 2 + (1-q)\ln 10 = \ln 2 - q\ln 5 = 0$;
- coeff of $\beta$: $\ln(5/2) - \ln 5 - q\ln 2 + q\ln 10 = -\ln 2 + q\ln 5 = 0$!
Identity is exact!)

We prove $\Delta_1(\alpha, \beta) \ge 0$ for all $(\alpha, \beta)$ in the compact polygon $B$ (with equality iff $(\alpha, \beta) = (\frac{2}{5}, \frac{2}{5})$).

**Step 1: All boundary edges of $B$ (and the segment $c = 0, \alpha \le \frac{1}{2}$) satisfy $\Delta_1 > 0$.**
1. **$u = 0$ ($\sigma = \alpha$):** Lies on $(1-q)\alpha + q\beta = \frac{1}{2}$, so $\Delta_1 = \frac{1}{2}\ln 5 - H_3(\alpha, \beta, c) > 0$ already proved in Region A!
2. **$v = 0$ ($\sigma = 1 - \beta$):** Lies on $q\alpha + (1-q)\beta = \frac{1}{2}$, so $\Delta_1 = \frac{1}{2}\ln 5 - H_{\mathrm{nat}}(\beta) \ge \frac{1}{2}\ln 5 - \ln 2 = \frac{1}{2}\ln(5/4) > 0$ already proved in Region A'!
3. **$\alpha = 0$ ($\beta \in [0, \frac{1}{2(1-q)}]$, $c = 1 - \beta$, $u = \sigma = \frac{1}{2} - q\beta$):**
   $$\Delta_1(0, \beta) = \beta\ln\frac{\beta}{2/5} + (1-\beta)\ln\frac{1-\beta}{1/5} - \left(\frac{1}{2} - q\beta\right)\ln 5.$$
   Its second derivative is $\frac{1}{\beta} + \frac{1}{1-\beta} > 0$ (strictly convex), and its derivative $\ln\frac{\beta}{2(1-\beta)} + q\ln 5 = \ln\frac{\beta}{1-\beta}$ vanishes uniquely at $\beta = \frac{1}{2}$ (using $5^q = 2$). Hence $\Delta_1(0, \beta) \ge \Delta_1(0, \frac{1}{2}) = \frac{1}{2}\ln(5/4) > 0$.
4. **$c = 0$ ($\alpha + \beta = 1$):** (Note that since $c = u + v$ and $u, v \ge 0$ on $B$, the intersection $B \cap \{c = 0\}$ is in fact the single vertex $\{(\frac{1}{2}, \frac{1}{2})\}$; $B$ is a quadrilateral with edges $u = 0, v = 0, \alpha = 0, \beta = 0$. The bound below holds on the entire segment $c = 0, \alpha \le \frac{1}{2}$.) Here $u = \sigma - \alpha = (\frac{1}{2} - q)(1 - 2\alpha) \ge 0$, so letting $s := 1 - 2\alpha = \beta - \alpha \in [0, 1]$, we have $\beta = \frac{1+s}{2}$, $\sigma = \frac{1}{2} - qs$, $u = (\frac{1}{2} - q)s$. Denote $f_c(s) = \Delta_1(\frac{1-s}{2}, \frac{1+s}{2})$. For $s \in (0, 1]$:
   $$f_c'(s) = \frac{1}{2}\ln\frac{1+s}{4/5} - q\ln(1 - 2qs) - \left(\frac{1}{2} - q\right)\ln\bigl(5(1 - 2q)s\bigr).$$
   Since $1 + s \ge 1$, $0 < 1 - 2qs \le 1$, $0 < s \le 1$, and $\frac{1}{2} - q > 0$, we obtain
   $$f_c'(s) \ge \frac{1}{2}\ln\frac{5}{4} - \left(\frac{1}{2} - q\right)\ln\bigl(5(1 - 2q)\bigr) > 0$$
   (lower bound $> 0.1369$, verified in pure-integer interval arithmetic in `verify.py`, noting $5(1 - 2q) < 1$ since $q > 2/5 \iff 32 > 25$). Thus $f_c(s) \ge f_c(0) = \frac{1}{2}\ln(5/4) > 0$.
5. **$\beta = 0$ ($\alpha \in [0, \frac{1}{2(1-q)}]$, $c = 1 - \alpha$, $\sigma = \frac{1}{2} + q\alpha$, $u = \frac{1}{2} - (1-q)\alpha$):** Denote $f_b(\alpha) = \Delta_1(\alpha, 0)$. For $\alpha \in [0, \frac{1}{2(1-q)})$:
   $$f_b'(\alpha) = -\ln\frac{c}{1/5} + q\ln\frac{\sigma}{1/2} + (1 - q)\ln\frac{u}{1/10} = \ln\frac{\sigma^q u^{1-q}}{c}$$
   (since $\frac{1}{5} \cdot 2^q \cdot 10^{1-q} = \frac{2 \cdot 5^{1-q}}{5} = 2 \cdot 5^{-q} = 1$). Because $\sigma = \frac{1}{2} + q\alpha \le \frac{1}{2} + \frac{q}{2(1-q)} = \frac{1}{2(1-q)} < 1$ (since $q < 1/2$), we have $\sigma^q u^{1-q} \le u^{1-q}$. Consider $g(\alpha) := c - u^{1-q} = (1 - \alpha) - (\frac{1}{2} - (1-q)\alpha)^{1-q}$ on $[0, \frac{1}{2(1-q)}]$. We have $g''(\alpha) = q(1-q)^3 u^{-1-q} > 0$ (strictly convex), and $g'(\alpha) = -1 + (1-q)^2 u^{-q} = 0$ uniquely at $u_* = (1-q)^{2/q} \in (0, \frac{1}{2})$, $\alpha_* = \frac{1/2 - u_*}{1-q} \in (0, \frac{1}{2(1-q)})$. Pure-integer interval arithmetic in `verify.py` verifies $g(\alpha_*) > 0.0246 > 0$. Hence $u^{1-q} < c$ and $f_b'(\alpha) < 0$ on $[0, \frac{1}{2(1-q)})$, so $f_b(\alpha) \ge f_b(\frac{1}{2(1-q)}) = \Delta_1(\frac{1}{2(1-q)}, 0) > 0$ by item 1 ($u = 0$)!

**Step 2: Interior critical points via $d = \alpha - \beta$ parametrization.**
Change coordinates to $(d, \beta)$ with $d = \alpha - \beta \in (-1, 1)$ and $\alpha = \beta + d$. Then $\sigma = \frac{1}{2} + qd$ depends only on $d$, $c = 1 - d - 2\beta$, and $u = \sigma - d - \beta$. For fixed $d$, the feasible $\beta$-slice of $B$ is a compact interval $[\beta_{\min}(d), \beta_{\max}(d)]$, and for $\beta$ in its interior (where $\alpha, \beta, c, u, v > 0$),
$$\frac{\partial \Delta_1}{\partial \beta} = \ln\frac{\beta}{2/5} - 2\ln\frac{c}{1/5} + \ln\frac{u}{1/10} = \ln\frac{\beta u}{c^2}$$
(since $\frac{(1/5)^2}{(2/5)(1/10)} = 1$). Now
$$c^2 - \beta u = (1 - d - 2\beta)^2 - \beta(\sigma - d - \beta) = 5\beta^2 - B\beta + (1 - d)^2 =: Q_d(\beta),$$
where $B := 4.5 - (5 - q)d$. Thus $\frac{\partial \Delta_1}{\partial \beta}$ has the sign of $-Q_d(\beta)$.
- If $\mathrm{disc}(d) := B^2 - 20(1-d)^2 \le 0$, then $Q_d(\beta) \ge 0$ everywhere, so $\Delta_1(\cdot, d)$ is non-increasing and attains its minimum on the boundary $\beta_{\max}(d)$ (where $\Delta_1 > 0$ by Step 1).
- If $\mathrm{disc}(d) > 0$, then $Q_d$ has two distinct real roots $\beta_1(d) < \beta_2(d)$. On $(-\infty, \beta_1)$ we have $\partial_\beta \Delta_1 < 0$; on $(\beta_1, \beta_2)$, $\partial_\beta \Delta_1 > 0$; on $(\beta_2, \infty)$, $\partial_\beta \Delta_1 < 0$. Hence the minimum of $\Delta_1(\cdot, d)$ over $[\beta_{\min}(d), \beta_{\max}(d)]$ is attained either at a boundary point (where $\Delta_1 > 0$ by Step 1) or at the **smaller root** $\beta_1(d)$ when $\beta_1(d) \in (\beta_{\min}(d), \beta_{\max}(d))$.

Let $I := \{d \in (-1, 1) : \mathrm{disc}(d) > 0 \text{ and } \beta_1(d) \in (\beta_{\min}(d), \beta_{\max}(d))\}$, which is an open set (containing $d = 0$, where $\beta_1(0) = \frac{2}{5}$ and $\Delta_1 = 0$). For every $d \in I$, put $F(d) := \Delta_1(\beta_1(d) + d, \beta_1(d))$. By the envelope theorem (since $\partial_\beta \Delta_1 = 0$ at $\beta_1(d)$ and $\beta_1$ is smooth on $I$), writing $c_1 = 1 - d - 2\beta_1(d)$ and $u_1 = \sigma - d - \beta_1(d)$,
$$F'(d) = \left.\frac{\partial \Delta_1}{\partial d}\right|_{\beta = \beta_1(d)} = -\ln c_1 + q\ln\sigma + (1 - q)\ln u_1 = \ln\frac{\sigma^q u_1^{1-q}}{c_1}.$$
(Again the constant $-\ln(1/5) + q\ln(1/2) + (1-q)\ln(1/10) = -\ln 2 + q\ln 5 = 0$ cancels.)

**Claim (Exact sign of $F'(d)$).** For every $d \in I$, $F'(d) > 0$ if $d > 0$, $F'(0) = 0$, and $F'(d) < 0$ if $d < 0$.

*Proof of Claim.* Set $t := \frac{c_1}{\beta_1} = \frac{1-d}{\beta_1} - 2 > 0$. From $\beta_1 u_1 = c_1^2$ we get $u_1 = t c_1$ and $\beta_1 = c_1 / t$. Substituting into $\alpha_1 + \beta_1 + c_1 = 1$ and $\sigma = \frac{1}{2} + q(\alpha_1 - \beta_1)$ (with $\alpha_1 = \sigma - t c_1$) yields the linear system:
$$\sigma + c_1\!\left(\frac{1}{t} + 1 - t\right) = 1, \qquad (1 - q)\sigma + q c_1\!\left(t + \frac{1}{t}\right) = \frac{1}{2}.$$
Eliminating $\sigma$ gives $c_1\bigl[\frac{1-2q}{t} + (1-q) - t\bigr] = \frac{1}{2} - q$, and setting $K := \frac{1}{1 - 2q}$ yields
$$\frac{\sigma}{c_1} = \frac{1}{t} + K - (2K - 1)t = \frac{P(t)}{t}, \qquad P(t) := 1 + Kt - (2K - 1)t^2.$$
Since $\sigma, c_1, t > 0$, we have $P(t) > 0$. Moreover, letting $\gamma := \frac{1-2q}{q} = \frac{\ln(5/4)}{\ln 2}$,
$$F'(d) = q\ln\!\left(\frac{\sigma}{c_1} \cdot t^{\frac{1-q}{q}}\right) = q\ln\bigl(P(t)\, t^{\gamma}\bigr) =: q\, h(t).$$
At $t = \frac{1}{2}$, $P(\frac{1}{2}) = 1 + \frac{K}{2} - \frac{2K-1}{4} = \frac{5}{4}$ and $(\frac{1}{2})^{\gamma} = \frac{4}{5}$, so $h(\frac{1}{2}) = 0$.

Now compute $h'(t) = \frac{N(t)}{t P(t)}$, where
$$N(t) := \gamma + K(1 + \gamma)t - (2 + \gamma)(2K - 1)t^2.$$
Notice $K = \frac{1}{1-2q} > 1$ (so $2K - 1 > 0$), so $N(t)$ is a downward quadratic with $N(0) = \gamma > 0$. Pure-integer interval arithmetic in `verify.py` verifies for $t_{\mathrm{lo}} := \frac{236}{1000}$:
$$h(t_{\mathrm{lo}}) > 0.205 > 0, \qquad N(t_{\mathrm{lo}}) > 0, \qquad N\!\left(\tfrac{1}{2}\right) < 0.$$
Hence $N$ has a unique positive root $t_{\max} \in (t_{\mathrm{lo}}, \frac{1}{2})$, with $h'(t) > 0$ on $(t_{\mathrm{lo}}, t_{\max})$ and $h'(t) < 0$ on $(t_{\max}, \infty) \cap \{P > 0\}$. It follows immediately that:
- For every $t \in [t_{\mathrm{lo}}, \frac{1}{2})$: $h(t) \ge \min(h(t_{\mathrm{lo}}), h(\frac{1}{2})) = 0$, with strict inequality $h(t) > 0$ (since $h$ is strictly increasing on $[t_{\mathrm{lo}}, t_{\max}]$ and strictly decreasing on $[t_{\max}, \frac{1}{2}]$).
- For every $t > \frac{1}{2}$ with $P(t) > 0$: $h(t) < h(\frac{1}{2}) = 0$.

Finally, locate $t$ relative to $t_{\mathrm{lo}}$ and $\frac{1}{2}$ for any $d \in I$:
- Since $1 - d > 0$ and $\beta_1 + \beta_2 = B/5 > 0$, $\mathrm{disc}(d) = B^2 - 20(1-d)^2 > 0$ gives $B > \sqrt{20}(1-d)$. Rationalizing the smaller root yields
  $$\beta_1(d) = \frac{2(1-d)^2}{B + \sqrt{B^2 - 20(1-d)^2}} < \frac{2(1-d)^2}{\sqrt{20}(1-d)} = \frac{1-d}{\sqrt{5}},$$
  so $t = \frac{1-d}{\beta_1(d)} - 2 > \sqrt{5} - 2 > \frac{236}{1000} = t_{\mathrm{lo}}$ (since $2236^2 = 4{,}999{,}696 < 5{,}000{,}000$).
- Evaluating $Q_d$ at $\beta = \frac{2(1-d)}{5}$ (which corresponds to $t = \frac{1}{2}$) gives
  $$Q_d\!\left(\frac{2(1-d)}{5}\right) = \frac{1-d}{5}\Bigl[9(1-d) - 9 + 2(5-q)d\Bigr] = \frac{(1-2q)\, d(1-d)}{5}.$$
  Because $B > \sqrt{20}(1-d) > 4(1-d)$ (as $20 > 16$), the vertex $B/10$ of $Q_d$ lies strictly to the right of $\frac{2(1-d)}{5}$. Since $1 - 2q > 0$ and $1 - d > 0$:
  - if $d > 0$, then $Q_d(\frac{2(1-d)}{5}) > 0$, so $\beta_1(d) > \frac{2(1-d)}{5}$, hence $t \in (t_{\mathrm{lo}}, \frac{1}{2})$ and $F'(d) = q h(t) > 0$;
  - if $d < 0$, then $Q_d(\frac{2(1-d)}{5}) < 0$, so $\beta_1(d) < \frac{2(1-d)}{5}$, hence $t > \frac{1}{2}$ and $F'(d) = q h(t) < 0$;
  - if $d = 0$, then $t = \frac{1}{2}$ and $F'(0) = 0$. $\square$

**Concluding $\Delta_1 \ge 0$ on $B$:** Notice that every $(\alpha, \beta) \in B$ satisfies $d = \alpha - \beta \le \alpha \le \frac{1}{2(1-q)}$ (since $(1-q)\alpha + q\beta \le \frac{1}{2}$ and $\beta \ge 0$) and symmetrically $-d \le \beta \le \frac{1}{2(1-q)}$ (since $q\alpha + (1-q)\beta \le \frac{1}{2}$ and $\alpha \ge 0$), so $I \subseteq \bigl(-\frac{1}{2(1-q)}, \frac{1}{2(1-q)}\bigr) \subset (-1, 1)$. For all $d \in \bigl[-\frac{1}{2(1-q)}, \frac{1}{2(1-q)}\bigr]$, we have $1 - d > 0$ and
$$B(d) \ge B\!\left(\frac{1}{2(1-q)}\right) = \frac{9}{2} - \frac{5 - q}{2(1-q)} = \frac{2(1 - 2q)}{1 - q} > 0,$$
so $B(d) + \sqrt{20}(1 - d) > 0$. Since $5 - q > 4.5 > \sqrt{20}$, on $\bigl[-\frac{1}{2(1-q)}, \frac{1}{2(1-q)}\bigr]$ the discriminant $\mathrm{disc}(d) = (B - \sqrt{20}(1-d))(B + \sqrt{20}(1-d))$ vanishes uniquely at $d_{\mathrm{disc}} = \frac{4.5 - \sqrt{20}}{5 - q - \sqrt{20}} \approx 0.2867$, with $\mathrm{disc}(d) > 0 \iff d < d_{\mathrm{disc}}$.

Let $(d_a, d_b)$ be any connected component of the open set $I$. For any $d \in (d_a, d_b)$:
- If $d > 0$, set $d_* = \max(0, d_a) \in [0, d)$. By the Claim, $F(d) > F(d_*)$. Either $d_* = 0$ (where $F(0) = \Delta_1(\frac{2}{5}, \frac{2}{5}) = 0$), or $d_* = d_a > 0$; since $d_a \in \bigl(0, \frac{1}{2(1-q)}\bigr]$ and $d_a < d < d_{\mathrm{disc}}$, we have $\mathrm{disc}(d_a) > 0$, so $\beta_1(d_a) \in \{\beta_{\min}(d_a), \beta_{\max}(d_a)\}$ is a boundary point and $F(d_a) > 0$ by Step 1. Either way, $F(d) > 0$.
- If $d < 0$, set $d_* = \min(0, d_b) \in (d, 0]$. Since $d_b \in \bigl[-\frac{1}{2(1-q)}, 0\bigr]$ and $d_b \le 0 < d_{\mathrm{disc}}$, we have $\mathrm{disc}(d_*) > 0$; thus either $d_* = 0$ ($F(0) = 0$) or $d_* = d_b < 0$ is a boundary point ($F(d_b) > 0$). By the Claim, $F(d) > F(d_*) \ge 0$.
- If $d = 0$, $F(0) = 0$.

This proves Theorem 1 completely! $\square$

---

## 3. Upper Bound: $\mathsf{OR}_2(D_n) \le O\bigl(n^{\frac{1}{2}\log_2 5} (\log n)^5\right)$

Fix $k \ge 1$ and any integers $0 \le x, y \le k$ with $x + y \le k$. Let $\alpha = x/k$, $\beta = y/k$, $c = 1 - \alpha - \beta$, $\sigma = \sigma(\alpha, \beta) \in [\alpha, 1 - \beta]$, and set
$$s := \lfloor \sigma k \rfloor.$$
Since $x = \alpha k \le \sigma k \le (1 - \beta)k = k - y$ and $x, k - y$ are integers, we have $x \le s \le k - y$.

Let $\mathcal{F}_s$ be the family of all $\binom{k}{s}$ bipartitions $(S, [k] \setminus S)$ with $|S| = s$. Each bipartition gives an all-$1$ rectangle $A_S \times B_S$ in $D^{x,y}_{[k]}$ with $A_S = \binom{S}{x}$ and $B_S = \binom{[k] \setminus S}{y}$ of cost $\binom{s}{x} + \binom{k - s}{y}$. Each $1$-entry $(X, Y)$ of $D^{x,y}_{[k]}$ (disjoint sets of sizes $x, y$) respects exactly $\binom{k - x - y}{s - x}$ bipartitions in $\mathcal{F}_s$, so a uniformly random $S \in \mathcal{F}_s$ covers fraction $p = \binom{k - x - y}{s - x} / \binom{k}{s}$ of the remaining uncovered $1$-entries.

By the greedy covering algorithm, starting with $U_0 = \binom{k}{x, y, c k}$ uncovered entries, each step multiplies the remaining count by at most $1 - p \le e^{-p}$. After $N = \lfloor \frac{1}{p} \ln U_0 \rfloor + 1$ steps, the remaining count is at most $U_0 e^{-p N} < 1$, hence $0$. Since $U_0 \le 3^k$ and $\frac{1}{p} = \binom{k}{s}/\binom{k-x-y}{s-x} \ge 1$, we get
$$N \le \frac{\binom{k}{s}}{\binom{k - x - y}{s - x}} (k\ln 3 + 1).$$
Using the exact binomial identity $\frac{\binom{k}{s}}{\binom{k-x-y}{s-x}}\binom{s}{x} = \frac{\binom{k}{x,y,k-x-y}}{\binom{k-s}{y}}$ and $\frac{\binom{k}{s}}{\binom{k-x-y}{s-x}}\binom{k-s}{y} = \frac{\binom{k}{x,y,k-x-y}}{\binom{s}{x}}$,
$$\mathsf{OR}_2\bigl(D^{x,y}_{[k]}\bigr) \le (k\ln 3 + 1) \binom{k}{x, y, k - x - y} \left(\frac{1}{\binom{k-s}{y}} + \frac{1}{\binom{s}{x}}\right).$$

**Discretization bounds:**
1. For $\binom{k-s}{y}$: since $s \le \sigma k$, we have $k - s \ge k(1 - \sigma)$. Because $t \mapsto t H_{\mathrm{nat}}(y/t)$ is increasing on $[y, \infty)$ (derivative $\ln\frac{t}{t-y} > 0$, or $0$ at $y=0$), Lemma 1(1) gives (trivially also if $k - s = 0$, where $y = 0$ and $\binom{0}{0} = 1$):
   $$\binom{k-s}{y} \ge \frac{1}{k+1}\exp\bigl((k-s)H_{\mathrm{nat}}(y/(k-s))\bigr) \ge \frac{1}{k+1}\exp\bigl(k(1-\sigma)H_{\mathrm{nat}}(\beta/(1-\sigma))\bigr).$$
2. For $\binom{s}{x}$: if $s = 0$ then $x = 0$, and if $s = k$ then $\sigma = 1$ (since $\frac{1}{2} + q(\alpha - \beta) \le \frac{1}{2} + q < 1$, forcing $\alpha = 1, \beta = 0$, i.e. $x = k, y = 0$); in both boundary cases $\binom{s}{x} = 1 \ge \frac{1}{(k+1)^2}\exp\bigl(k\sigma H_{\mathrm{nat}}(\alpha/\sigma)\bigr)$ holds trivially (as $H_{\mathrm{nat}}(0) = H_{\mathrm{nat}}(1) = 0$). For $1 \le s \le k - 1$, we have $s + 1 \le k$, $s + 2 \le k + 1$, $s + 1 > \sigma k$, and $\binom{s}{x} = \frac{s+1-x}{s+1}\binom{s+1}{x} \ge \frac{1}{k+1}\binom{s+1}{x}$ (as $s \ge x$), so Lemma 1(1) applied to $\binom{s+1}{x}$ (giving factor $\frac{1}{s+2} \ge \frac{1}{k+1}$) yields:
   $$\binom{s}{x} \ge \frac{1}{(s+1)(s+2)}\exp\bigl((s+1)H_{\mathrm{nat}}(x/(s+1))\bigr) \ge \frac{1}{(k+1)^2}\exp\bigl(k\sigma H_{\mathrm{nat}}(\alpha/\sigma)\bigr).$$
3. Combining with Lemma 1(2) and Theorem 1 gives
   $$\mathsf{OR}_2\bigl(D^{x,y}_{[k]}\bigr) \le (k\ln 3 + 1)\bigl((k+1) + (k+1)^2\bigr) \cdot \exp\bigl(k G(\alpha, \beta)\bigr) \le 2(k\ln 3 + 1)(k+1)^2 \cdot 5^{k/2}.$$
Taking the union of these coverings over all $\binom{k+2}{2}$ pairs $(x, y)$ with $0 \le x, y \le k, x + y \le k$ covers $D_n$ completely and yields
$$\mathsf{OR}_2(D_n) \le (k+1)(k+2)(k\ln 3 + 1)(k+1)^2 \cdot 5^{k/2} = O\!\left(n^{\frac{1}{2}\log_2 5} (\log n)^5\right). \quad \square$$

---

## 4. Matching Lower Bound: $\mathsf{OR}_2(D_n) \ge \Omega\bigl(n^{\frac{1}{2}\log_2 5} / \sqrt{\log n}\bigr)$

First take $k_0 = 10t$ ($t \ge 1$) and $x = 4t$. Let $A \times B$ be any all-$1$ rectangle in $D^{4t, 4t}_{[10t]}$. Set $S = \bigcup_{X \in A} X$ and $s = |S|$. Every $Y \in B$ is disjoint from $S$, so $4t \le s \le 6t$, $|A| \le \binom{s}{4t}$, and $|B| \le \binom{10t - s}{4t}$. For $4t \le s < 5t$,
$$\frac{\binom{s+1}{4t}\binom{10t-s-1}{4t}}{\binom{s}{4t}\binom{10t-s}{4t}} = \frac{(s+1)(6t-s)}{(s+1-4t)(10t-s)} > 1 \iff 2s + 1 < 10t,$$
so by symmetry $\binom{s}{4t}\binom{10t-s}{4t} \le \binom{5t}{4t}^2$ for all $4t \le s \le 6t$. Thus $\sqrt{|A|\cdot |B|} \le \binom{5t}{4t}$, and for any rectangle of cost $c(A, B) \ge \sqrt{|A|\cdot |B|}$ (true for both $|A| + |B|$ and direct-wire $\max(|A|, |B|)$),
$$\frac{|A \times B|}{c(A, B)} \le \sqrt{|A|\cdot |B|} \le \binom{5t}{4t}.$$
Summing over any covering of $D^{4t, 4t}_{[10t]}$ (which has $\binom{10t}{4t, 4t, 2t}$ ones) gives
$$\mathsf{OR}_2(D_{2^{10t}}) \ge \mathsf{OR}_2(D^{4t, 4t}_{[10t]}) \ge \frac{\binom{10t}{4t, 4t, 2t}}{\binom{5t}{4t}}.$$
By Robbins' Stirling bounds $\sqrt{2\pi m}(m/e)^m \le m! \le \sqrt{2\pi m}(m/e)^m e^{1/(12m)}$ ($m \ge 1$):
$$\binom{10t}{4t, 4t, 2t} \ge \frac{\sqrt{5}}{8\pi t} e^{-1/(12t)} \frac{5^{10t}}{2^{8t}}, \qquad \binom{5t}{4t} \le \frac{\sqrt{5}}{2\sqrt{2\pi t}} e^{1/(60t)} \frac{5^{5t}}{2^{8t}},$$
so
$$\mathsf{OR}_2(D_{2^{10t}}) \ge \frac{e^{-1/(10t)}}{2\sqrt{2\pi t}} \cdot 5^{5t} \ge \frac{e^{-1/10}}{2\sqrt{2\pi t}} \cdot 5^{5t}.$$
For any $k \ge 10$, write $k = 10t + r$ with $t \ge 1$ and $0 \le r \le 9$. Since $D_{2^{10t}}$ is a submatrix of $D_{2^k}$ (restricting to subsets of $[10t] \subseteq [k]$), we have $\mathsf{OR}_2(D_{2^k}) \ge \mathsf{OR}_2(D_{2^{10t}})$. Using $t \le k/10$ and $5^{5t} = 5^{(k-r)/2} \ge 5^{-9/2} \cdot 5^{k/2}$,
$$\mathsf{OR}_2(D_n) \ge \frac{e^{-1/10}}{2 \cdot 5^{9/2} \sqrt{\pi k / 5}} \cdot 5^{k/2} = \Omega\!\left(\frac{n^{\frac{1}{2}\log_2 5}}{\sqrt{\log n}}\right).$$
*(For cost $|A| + |B| \ge 2\sqrt{|A|\cdot|B|}$, the constant doubles.)* $\square$

---

## 5. Verification Summary

The pure-stdlib, zero-float, zero true-division (`/`), AST-audited script [`verify.py`](verify.py) (exit `0`) uses $10^{24}$-scaled pure-integer interval arithmetic to certify:
- **Region A:** $120 < 125$ and $\ln 24 - \frac{\ln 15}{2(1-q)} < \frac{1}{2}\ln 5$ (`CASEA_GAP=4970e-6`).
- **Interior Claim (`F'(d)`):** $2236^2 < 5 \cdot 10^6$ ($t_{\mathrm{lo}} = \frac{236}{1000} < \sqrt{5} - 2$), $h(t_{\mathrm{lo}}) > 0$ (`H_TLO=205263e-6`), $N(t_{\mathrm{lo}}) > 0$, $N(\frac{1}{2}) < 0$, and $h(\frac{1}{2}) \ni 0$.
- **Boundary $c = 0$:** $\frac{1}{2}\ln\frac{5}{4} - (\frac{1}{2} - q)\ln(5(1 - 2q)) > 0$ (`C0_LB=136970e-6`), $32 > 25$.
- **Boundary $\beta = 0$:** $u_* = (1-q)^{2/q} \in (0, \frac{1}{2})$ and $1 - \alpha_* - u_*^{1-q} > 0$ (`B0_GAP=24634e-6`).
- **Dense grid check:** $\Delta_1(\alpha, \beta) > 0$ on all `739` feasible non-tight grid points of step $1/40$, and $0 \in \Delta_1(\frac{2}{5}, \frac{2}{5})$.
- **Exact integer binomial check (`k = 1..45`):** checks the exact binomial identity, the core bound $\binom{k}{x,y,k-x-y}^2 \le (k+1)^4 5^k \min(\binom{s}{x}, \binom{k-s}{y})^2$ across all `17,295` triples $(k, x, y)$, and unimodality of $\binom{s}{x}\binom{k-s}{x}$ at $x = \lfloor 2k/5 \rfloor$.

Raw output:
```text
AST_SELF_AUDIT=PASS nodes=3488 | ANALYTIC_IV=PASS (CASEA_GAP=4970e-6, H_TLO=205263e-6, C0_LB=136970e-6, B0_GAP=24634e-6) | GRID_OK=739 | BINOM_PAIRS=17295 (k=1..45) | ALL_CHECKS_PASSED
```
*(Finite checks corroborate the general analytic proof above and do not substitute for it.)*
