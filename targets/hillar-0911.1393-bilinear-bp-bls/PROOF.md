# Proof of Conjectures 13.4 (`prob:BP`) and 13.5 (`prob:BLS`) of Hillar & Lim (2013)

This settles Conjecture~\ref{prob:BP} (Bilinear programming feasibility, 13.4) and Conjecture~\ref{prob:BLS} (Bilinear least squares, 13.5) of C. J. Hillar and L.-H. Lim, *Most Tensor Problems Are NP-Hard*, *J. ACM* 60(6), Article 45, 2013 (`arXiv:0911.1393v5`, `jacm3.tex`, Section `\ref{sec:openprobs}`).

Both proofs reduce directly from 3-SAT in polynomial time using **integer** matrices $A_k, B_k, C_k \in \mathbb{Z}^{n \times n} \subset \mathbb{Q}^{n \times n}$ and **integer** right-hand sides $\alpha_k, \beta_k, \gamma_k \in \mathbb{Z} \subset \mathbb{Q}$. The key mechanism is reserving coordinate $1$ as a constant $1$ (via nonzero right-hand sides $x_1 y_1 = y_1 z_1 = z_1 x_1 = 1$, modulo the global sign flip $(\mathbf{x}, \mathbf{y}, \mathbf{z}) \mapsto (-\mathbf{x}, -\mathbf{y}, -\mathbf{z})$), which directly bypasses the homogeneous all-zero-solution obstruction noted by Hillar & Lim after `prob:BLS`.

For $p, q \in \{1, \dots, n\}$, let $E_{p,q} \in \mathbb{Z}^{n \times n}$ denote the matrix with $1$ in entry $(p, q)$ and $0$ elsewhere. Let $\Phi$ be a 3-SAT formula on variables $x_1, \dots, x_V$ and clauses $C_1, \dots, C_M$. By standard polynomial-time preprocessing (handling formulas with an empty clause or no clauses directly by outputting a fixed $n=1$ YES/NO instance, removing tautological clauses, deduplicating repeated literals within a clause, and padding 1- and 2-literal clauses with fresh dummy variables), assume w.l.o.g. that $V \ge 1$, $M \ge 1$, and every clause $C_r = (\ell_{r,1} \vee \ell_{r,2} \vee \ell_{r,3})$ has $3$ literals on $3$ distinct variables.

For any literal $\ell$ and vector $\mathbf{y}$, define the linear form (with variable coordinate $v_t := 1 + t$):
$$\hat{\ell}(\mathbf{y}) := \begin{cases} y_{v_t} & \text{if } \ell = x_t, \\ y_1 - y_{v_t} & \text{if } \ell = \bar{x}_t. \end{cases}$$
Observe that $x_1 \hat{\ell}(\mathbf{y})$ is a bilinear form in $(\mathbf{x}, \mathbf{y})$ with matrix $L(\ell) := E_{1, v_t}$ (if $\ell = x_t$) or $L(\ell) := E_{1, 1} - E_{1, v_t}$ (if $\ell = \bar{x}_t$).

---

## Theorem 1 (Conjecture 13.4 / `prob:BP`: Bilinear Programming Feasibility)
Let $\mathbb{F} \in \{\mathbb{R}, \mathbb{C}\}$. (As disclosed in `TARGET.md`, the printed $\alpha_k, \beta_k$ in `\eqref{eq:BP}` are read as $\alpha_i, \beta_j$, the solution set lives in $(\mathbb{F}^n)^3$, and for $\mathbb{F} = \mathbb{C}$ an inequality $f \le \alpha$ means $f \in \mathbb{R}$ and $f \le \alpha$.)

Deciding whether there exist $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{F}^n$ satisfying
$$\mathbf{y}^{\top} A_i \mathbf{z} \le \alpha_i \ \ (i \in [n]), \qquad \mathbf{x}^{\top} B_j \mathbf{z} \le \beta_j \ \ (j \in [n]), \qquad \mathbf{x}^{\top} C_k \mathbf{y} \le \gamma_k \ \ (k \in [n])$$
for given $A_i, B_j, C_k \in \mathbb{Q}^{n \times n}$ and $\alpha_i, \beta_j, \gamma_k \in \mathbb{Q}$ is **NP-hard** (in fact already with all entries in $\{-3, -2, -1, 0, 1\}$).

### Construction
Set $n := 2 + 2V + M$. Active coordinates are $1$ and $v_t := 1 + t$ for $t = 1, \dots, V$ (note $1 + V < n$); coordinates $s > 1 + V$ are unused. Include the following inequalities (representing each equality $f = c$ by the pair $f \le c$ and $-f \le -c$):

1. **Constant coordinate `1`:**
   - Type $A$ (2 inequalities): $y_1 z_1 = 1$, i.e. $A = \pm E_{1,1}$, $\alpha = \pm 1$.
   - Type $B$ (2 inequalities): $x_1 z_1 = 1$, i.e. $B = \pm E_{1,1}$, $\beta = \pm 1$.
   - Type $C$ (2 inequalities): $x_1 y_1 = 1$, i.e. $C = \pm E_{1,1}$, $\gamma = \pm 1$.
2. **Boolean and consistency constraints ($t = 1, \dots, V$):**
   - Type $A$ ($2V$ inequalities): $y_{v_t} z_{v_t} - y_{v_t} z_1 = 0$, i.e. $A = \pm (E_{v_t, v_t} - E_{v_t, 1})$, $\alpha = 0$.
   - Type $B$ ($2V$ inequalities): $x_{v_t} z_1 - x_1 z_{v_t} = 0$, i.e. $B = \pm (E_{v_t, 1} - E_{1, v_t})$, $\beta = 0$.
   - Type $C$ ($2V$ inequalities): $x_{v_t} y_1 - x_1 y_{v_t} = 0$, i.e. $C = \pm (E_{v_t, 1} - E_{1, v_t})$, $\gamma = 0$.
3. **Clause constraints ($r = 1, \dots, M$, $C_r = (\ell_{r,1} \vee \ell_{r,2} \vee \ell_{r,3})$):**
   - Type $C$ ($M$ inequalities): $C = -(L(\ell_{r,1}) + L(\ell_{r,2}) + L(\ell_{r,3}))$, $\gamma = -1$, expressing
     $$-x_1\bigl(\hat{\ell}_{r,1}(\mathbf{y}) + \hat{\ell}_{r,2}(\mathbf{y}) + \hat{\ell}_{r,3}(\mathbf{y})\bigr) \le -1.$$
4. **Padding:** We have $2 + 2V$ inequalities of type $A$, $2 + 2V$ of type $B$, and $2 + 2V + M = n$ of type $C$. Pad types $A$ and $B$ with $M$ zero constraints ($0 \le 0$).

(For the trivial edge cases: an empty-clause formula maps to $n=1$ with $A_1=B_1=C_1=0$, $\alpha_1 = -1$, $\beta_1 = \gamma_1 = 0$; an empty-formula instance maps to $n=1$ with all zeros.)

Every matrix has entries in $\{-3, -2, -1, 0, 1\}$ (entry $(1,1)$ of $C$ reaches $-3$ when a clause has $3$ negative literals; all other entries lie in $\{-1, 0, 1\}$), and the total encoding size is $O(n^3)$ (computed in polynomial time).

### Completeness ($\Phi$ satisfiable $\implies$ feasible in $(\mathbb{R}^n)^3 \subseteq (\mathbb{C}^n)^3$)
Let $\phi : \{x_1, \dots, x_V\} \to \{0, 1\}$ satisfy $\Phi$. Set $x_1 = y_1 = z_1 = 1$, $x_{v_t} = y_{v_t} = z_{v_t} = \phi(x_t)$ for $t = 1, \dots, V$, and all remaining coordinates $0$. Then:
- $y_1 z_1 = x_1 z_1 = x_1 y_1 = 1$;
- for each $t$, $y_{v_t} z_{v_t} - y_{v_t} z_1 = \phi(x_t)^2 - \phi(x_t) = 0$, and $x_{v_t} z_1 - x_1 z_{v_t} = x_{v_t} y_1 - x_1 y_{v_t} = 0$;
- for each clause $C_r$, $\hat{\ell}_{r,a}(\mathbf{y}) = \phi(\ell_{r,a}) \in \{0, 1\}$, and since $\phi$ satisfies $C_r$, $\sum_{a=1}^3 \phi(\ell_{r,a}) \ge 1$, so $-x_1 \sum_{a=1}^3 \hat{\ell}_{r,a}(\mathbf{y}) \le -1$;
- all padded constraints are $0 \le 0$.

All bilinear evaluations are integers (hence real), so $(\mathbf{x}, \mathbf{y}, \mathbf{z})$ is feasible over both $\mathbb{R}$ and $\mathbb{C}$.

### Soundness (feasible in $(\mathbb{F}^n)^3 \implies \Phi$ satisfiable)
Suppose $(\mathbf{x}, \mathbf{y}, \mathbf{z}) \in (\mathbb{F}^n)^3$ satisfies all inequalities (with each bilinear evaluation real when $\mathbb{F} = \mathbb{C}$).
1. The paired inequalities yield the exact field equalities $y_1 z_1 = 1$, $x_1 z_1 = 1$, $x_1 y_1 = 1$ in $\mathbb{F}$. Hence $x_1, y_1, z_1 \neq 0$, and
   $$y_1^2 = \frac{(x_1 y_1)(y_1 z_1)}{x_1 z_1} = 1,$$
   so $y_1 = s \in \{+1, -1\}$ (since $\mathbb{F}$ is a field). Then $x_1 = 1/y_1 = s$ and $z_1 = 1/y_1 = s$.
2. Replacing $(\mathbf{x}, \mathbf{y}, \mathbf{z})$ by $(s\mathbf{x}, s\mathbf{y}, s\mathbf{z}) \in (\mathbb{F}^n)^3$ multiplies every bilinear form by $s^2 = 1$, preserving every constraint and giving $x_1 = y_1 = z_1 = 1$.
3. For each $t \in \{1, \dots, V\}$, the paired equalities yield:
   - $x_{v_t} - z_{v_t} = 0$ and $x_{v_t} - y_{v_t} = 0$, so $x_{v_t} = y_{v_t} = z_{v_t}$;
   - $y_{v_t} z_{v_t} - y_{v_t} = y_{v_t}(y_{v_t} - 1) = 0$.
   Since $\mathbb{F}$ is a field, $y_{v_t} \in \{0, 1\}$.
4. Set $\phi(x_t) := y_{v_t} \in \{0, 1\}$. Then $\hat{\ell}(\mathbf{y}) = \phi(\ell) \in \{0, 1\}$ for every literal $\ell$. For each clause $C_r$, the type-$C$ inequality gives $-1 \cdot (\phi(\ell_{r,1}) + \phi(\ell_{r,2}) + \phi(\ell_{r,3})) \le -1$, i.e., $\phi(\ell_{r,1}) + \phi(\ell_{r,2}) + \phi(\ell_{r,3}) \ge 1$. Hence $\phi$ satisfies $\Phi$. $\square$

---

## Theorem 2 (Conjecture 13.5 / `prob:BLS`: Bilinear Least Squares)
Given $A_k, B_k, C_k \in \mathbb{Q}^{n \times n}$ and $\alpha_k, \beta_k, \gamma_k \in \mathbb{Q}$ ($k = 1, \dots, n$), define
$$F(\mathbf{x}, \mathbf{y}, \mathbf{z}) := \sum_{k=1}^n \Bigl( (\mathbf{x}^{\top} A_k \mathbf{y} - \alpha_k)^2 + (\mathbf{y}^{\top} B_k \mathbf{z} - \beta_k)^2 + (\mathbf{z}^{\top} C_k \mathbf{x} - \gamma_k)^2 \Bigr).$$
Then minimizing $F$ over $\mathbf{x}, \mathbf{y}, \mathbf{z} \in \mathbb{R}^n$ is **NP-hard to approximate** in all standard senses, even restricted to integer instances whose global minimum is **always attained**:
1. **(Unshifted zero-vs-constant gap):** Distinguishing $\min F = 0$ from $\min F \ge K^2/4$ (for any integer $K \ge 1$ of polynomial bit-length) is NP-hard — ruling out any polynomial-time $\rho$-approximation algorithm (for any $\rho \ge 1$) and any additive approximation better than $K^2/8$ unless $\mathrm{P} = \mathrm{NP}$.
2. **(Strictly positive minimum, arbitrary multiplicative gap):** Distinguishing $\min F = 2$ from $\min F \ge 2 + K^2/4$ (for any integer $K \ge 1$ of polynomial bit-length) is NP-hard. Setting $K := 2\lceil\sqrt{2\rho}\rceil$ gives $\min F = 2$ (YES) vs. $\min F \ge 2 + 2\rho > 2\rho$ (NO), ruling out any polynomial-time $\rho$-factor multiplicative approximation algorithm (whether returning a value $v \in [\mathrm{OPT}, \rho\,\mathrm{OPT}]$ or a witness $(\mathbf{x}, \mathbf{y}, \mathbf{z})$ with $F(\mathbf{x}, \mathbf{y}, \mathbf{z}) \le \rho\,\mathrm{OPT}$) for any constant $\rho \ge 1$, any polynomial-time computable $\rho(N) = \mathrm{poly}(N)$, and even $\rho(n) = 2^n$ in the dimension $n$, unless $\mathrm{P} = \mathrm{NP}$.

### Construction
Let $\Phi$ be a preprocessed 3-SAT formula with $V \ge 1$ variables and $M \ge 1$ clauses. (For the trivial edge cases: in (1), output $n=1$ with all zeros for YES, or $n=1$ with $A_1=B_1=C_1=0, \alpha_1 = K, \beta_1=\gamma_1=0$ for NO ($\min F = K^2$); in (2), output $n=2$ with $A_1 = E_{2,2}, \alpha_1 = 1$, $A_2 = E_{2,2}, \alpha_2 = -1$ and all other entries $0$ for YES ($\min F = 2$), or the same with $A_1 = K E_{2,2}, \alpha_1 = K$, $A_2 = K E_{2,2}, \alpha_2 = -K$ for NO ($\min F = 2K^2 > 2\rho$).)

Introduce $2M$ slack variables $p_1, q_1, \dots, p_M, q_M$, giving $W := V + 2M$ Boolean variables in total. Assign coordinates:
- $1$: constant `1`;
- $v_t := 1 + t$ for $t = 1, \dots, V$: original variables $x_t$;
- $p_r := 1 + V + 2r - 1$ and $q_r := 1 + V + 2r$ for $r = 1, \dots, M$: clause slacks;
- $n := 3 + W + M = 3 + V + 3M$: decoupled offset coordinate (coordinates $2 + W, \dots, n - 1$ are unused).

Set integers $S := 2000 M$ and $K \ge 1$ (e.g. $K = 1$ for (1), or $K = 2\lceil\sqrt{2\rho}\rceil$ for (2)). Construct the $3n$ integer matrices and scalars:

- **$A$-terms ($\mathbf{x}^{\top} A_k \mathbf{y} - \alpha_k$):**
  1. *(1 term)* $A = K S E_{1,1}$, $\alpha = K S$, giving $K S (x_1 y_1 - 1)$.
  2. *($W$ terms, $t = 1, \dots, W$)* $A = K S (E_{v_t, 1} - E_{1, v_t})$, $\alpha = 0$, giving $K S (x_{v_t} y_1 - x_1 y_{v_t})$.
  3. *($M$ terms, $r = 1, \dots, M$)* $A = K \bigl(L(\ell_{r,1}) + L(\ell_{r,2}) + L(\ell_{r,3}) - E_{1, p_r} - E_{1, q_r}\bigr)$, $\alpha = K$, giving
     $$K \bigl(x_1(\hat{\ell}_{r,1}(\mathbf{y}) + \hat{\ell}_{r,2}(\mathbf{y}) + \hat{\ell}_{r,3}(\mathbf{y}) - y_{p_r} - y_{q_r}) - 1\bigr).$$
  4. *(2 terms)* For (2), set $A = E_{n,n}, \alpha = 1$ and $A = E_{n,n}, \alpha = -1$, giving $(x_n y_n - 1)^2 + (x_n y_n + 1)^2 = 2(x_n y_n)^2 + 2$. (For (1), replace both by $0$.)
  Total $A$-terms: $1 + W + M + 2 = n$.

- **$B$-terms ($\mathbf{y}^{\top} B_k \mathbf{z} - \beta_k$):**
  1. *(1 term)* $B = K S E_{1,1}$, $\beta = K S$, giving $K S (y_1 z_1 - 1)$.
  2. *($W$ terms, $t = 1, \dots, W$)* $B = K S (E_{v_t, v_t} - E_{v_t, 1})$, $\beta = 0$, giving $K S (y_{v_t} z_{v_t} - y_{v_t} z_1)$.
  3. *($M + 2$ terms)* Pad with $B = 0, \beta = 0$.

- **$C$-terms ($\mathbf{z}^{\top} C_k \mathbf{x} - \gamma_k$):** *(note the order $\mathbf{z}^{\top} C_k \mathbf{x}$!)*
  1. *(1 term)* $C = K S E_{1,1}$, $\gamma = K S$, giving $K S (z_1 x_1 - 1)$.
  2. *($W$ terms, $t = 1, \dots, W$)* $C = K S (E_{v_t, 1} - E_{1, v_t})$, $\gamma = 0$, giving $K S (z_{v_t} x_1 - z_1 x_{v_t})$.
  3. *($M + 2$ terms)* Pad with $C = 0, \gamma = 0$.

All entries are integers of bit-length $O(\log(M K))$, and the instance is constructed in time polynomial in $V + M + \log K$. (Note that $n = 3 + V + 3M$ is independent of $K$, so for any factor $\rho(n)$ with $\log \rho(n) = \mathrm{poly}(n)$, e.g. $\rho(n) = 2^n$, we compute $n$ first and then set $K = 2\lceil\sqrt{2\rho(n)}\rceil$.)

Write $F(\mathbf{x}, \mathbf{y}, \mathbf{z}) = K^2 F_0(\mathbf{x}, \mathbf{y}, \mathbf{z}) + F_{\mathrm{off}}(x_n, y_n)$, where $F_{\mathrm{off}}(x_n, y_n) = 2(x_n y_n)^2 + 2$ for (2) and $0$ for (1). Note $F_0$ depends only on coordinates $1, \dots, 1 + W$, while $F_{\mathrm{off}}$ depends only on $(x_n, y_n)$ and achieves its unique global minimum $2$ (for (2)) whenever $x_n y_n = 0$ (e.g., $x_n = y_n = 0$).

### Lemma (Quantitative Rounding and Attainment of $\min F_0$)
Set $\varepsilon := \frac{1}{1000}$. For any $(\mathbf{x}, \mathbf{y}, \mathbf{z}) \in \mathbb{R}^{3n}$ with $F_0(\mathbf{x}, \mathbf{y}, \mathbf{z}) \le 4M$, every $S$-scaled term satisfies $|S \cdot (\text{residual})| \le \sqrt{4M} = 2\sqrt{M}$, so every unscaled constant and variable residual has magnitude at most
$$\frac{2\sqrt{M}}{2000 M} = \frac{1}{1000\sqrt{M}} \le \frac{1}{1000} = \varepsilon.$$
We deduce:

1. **Constant coordinate:** $|x_1 y_1 - 1|, |y_1 z_1 - 1|, |z_1 x_1 - 1| \le \varepsilon$. Thus $x_1 y_1, y_1 z_1, z_1 x_1 \in [1 - \varepsilon, 1 + \varepsilon] \subset (0, \infty)$, so $x_1, y_1, z_1$ are nonzero and share a common sign $s \in \{\pm 1\}$. Moreover,
   $$y_1^2 = \frac{(x_1 y_1)(y_1 z_1)}{z_1 x_1} \in \left[\frac{(1 - \varepsilon)^2}{1 + \varepsilon},\ \frac{(1 + \varepsilon)^2}{1 - \varepsilon}\right] \subseteq \bigl[(1 - 2\varepsilon)^2,\ (1 + 2\varepsilon)^2\bigr]$$
   (since $(1 - \varepsilon)^2 - (1 + \varepsilon)(1 - 2\varepsilon)^2 = \varepsilon(1 + \varepsilon - 4\varepsilon^2) > 0$ and $(1 - \varepsilon)(1 + 2\varepsilon)^2 - (1 + \varepsilon)^2 = \varepsilon(1 - 3\varepsilon - 4\varepsilon^2) > 0$ for $\varepsilon = 1/1000$). By symmetry of the three constant equations,
   $$|x_1|,\ |y_1|,\ |z_1| \in [1 - 2\varepsilon,\ 1 + 2\varepsilon] = [0.998,\ 1.002].$$
   Replacing $(\mathbf{x}, \mathbf{y}, \mathbf{z})$ by $(s\mathbf{x}, s\mathbf{y}, s\mathbf{z})$ leaves $F_0$ unchanged and gives $x_1, y_1, z_1 \in [0.998, 1.002]$.

2. **Uniform bound on all variables ($t = 1, \dots, W$, writing $v = v_t$):** We have $|x_v y_1 - x_1 y_v| \le \varepsilon$, $|y_v z_v - y_v z_1| \le \varepsilon$, and $|z_v x_1 - z_1 x_v| \le \varepsilon$.
   We claim $|y_v| < 2$. Suppose for contradiction that $|y_v| \ge 2$. Then:
   - $|z_v - z_1| \le \varepsilon / |y_v| \le \varepsilon/2 = 0.0005$, so $|z_v| \le z_1 + 0.0005 \le 1.0025$;
   - $|x_v| \le (\varepsilon + |z_v| x_1) / z_1 \le (0.001 + 1.0025 \cdot 1.002) / 0.998 < 1.008$;
   - $|y_v| \le (\varepsilon + |x_v| y_1) / x_1 \le (0.001 + 1.008 \cdot 1.002) / 0.998 < 1.014 < 2$, contradiction.

   Hence $|y_v| < 2$. Then:
   - $|x_v - y_v| = \bigl|(x_v y_1 - x_1 y_v) + (x_1 - y_1) y_v\bigr| / y_1 \le (\varepsilon + 4\varepsilon \cdot 2) / 0.998 = 9\varepsilon / 0.998 < 10\varepsilon = 0.01$, so $|x_v| < 2.01$;
   - $|z_v - x_v| = \bigl|(z_v x_1 - z_1 x_v) + (z_1 - x_1) x_v\bigr| / x_1 \le (\varepsilon + 4\varepsilon \cdot 2.01) / 0.998 = 9.04\varepsilon / 0.998 < 10\varepsilon = 0.01$, so $|z_v| < 2.02$.

3. **Attainment of global minimum:** At $(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_1)$, all constant and variable residuals vanish, and each clause residual is $\hat{\ell}_{r,1}(\mathbf{e}_1) + \hat{\ell}_{r,2}(\mathbf{e}_1) + \hat{\ell}_{r,3}(\mathbf{e}_1) - 1 \in \{-1, 0, 1, 2\}$, so its square is at most $4$ and $F_0(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_1) \le 4M$. Hence the set
   $$\mathcal{K} := \bigl\{(\mathbf{x}, \mathbf{y}, \mathbf{z}) \in \mathbb{R}^{3n} : F_0(\mathbf{x}, \mathbf{y}, \mathbf{z}) \le 4M,\ x_s = y_s = z_s = 0 \text{ for all } s > 1 + W\bigr\}$$
   is nonempty, closed (as $F_0$ is continuous), and bounded (contained in $[-2.02, 2.02]^{3n}$ by (1)–(2)). By Weierstrass's theorem, $F_0$ attains its global minimum on $\mathcal{K}$; since $F_0$ is independent of coordinates $s > 1 + W$, this is the global minimum of $F_0$ over all of $\mathbb{R}^{3n}$. Setting $x_n = y_n = 0$ shows $F$ attains its global minimum $K^2 \min F_0 + F_{\mathrm{off}}(0, 0)$ on $\mathbb{R}^{3n}$ as well.

4. **Near-integrality of all Boolean variables:** Still for any point with $F_0 \le 4M$ and $x_1, y_1, z_1 > 0$, we have $|z_v - y_v| \le |z_v - x_v| + |x_v - y_v| < 0.02$. Using
   $$y_v(y_v - 1) = (y_v z_v - y_v z_1) + y_v(y_v - z_v) + y_v(z_1 - 1),$$
   the triangle inequality gives
   $$|y_v(y_v - 1)| \le 0.001 + 2(0.02) + 2(0.002) = 0.045.$$
   Define $\phi(t) := 1$ if $y_{v_t} \ge 1/2$, and $\phi(t) := 0$ otherwise ($t = 1, \dots, W$). If $y_{v_t} \ge 1/2$, then $|y_{v_t} - 1| = |y_{v_t}(y_{v_t}-1)| / |y_{v_t}| \le 0.045 / 0.5 = 0.09$; if $y_{v_t} < 1/2$, then $|y_{v_t} - 1| > 1/2$, so $|y_{v_t}| = |y_{v_t}(y_{v_t}-1)| / |y_{v_t}-1| < 0.045 / 0.5 = 0.09$. Thus $|y_{v_t} - \phi(t)| \le 0.09$ for every $t \in \{1, \dots, W\}$.

### Completeness ($\Phi$ satisfiable $\implies \min F_0 = 0$)
Let $\phi_0 : \{x_1, \dots, x_V\} \to \{0, 1\}$ satisfy $\Phi$. Set $x_1 = y_1 = z_1 = 1$, $x_{v_t} = y_{v_t} = z_{v_t} = \phi_0(x_t)$ for $t = 1, \dots, V$. For each clause $C_r$, the sum $\sigma_r := \phi_0(\ell_{r,1}) + \phi_0(\ell_{r,2}) + \phi_0(\ell_{r,3})$ lies in $\{1, 2, 3\}$, so $\sigma_r - 1 \in \{0, 1, 2\}$; choose bits $a_r, b_r \in \{0, 1\}$ with $a_r + b_r = \sigma_r - 1$, and set $x_{p_r} = y_{p_r} = z_{p_r} = a_r$ and $x_{q_r} = y_{q_r} = z_{q_r} = b_r$. Set all remaining coordinates to $0$. Every single residual in $F_0$ is identically $0$, so $\min F_0 = 0$ (hence $\min F = 0$ for (1), and $\min F = 2$ for (2)).

### Soundness ($\min F_0 < 1/4 \implies \Phi$ satisfiable)
Suppose $F_0(\mathbf{x}, \mathbf{y}, \mathbf{z}) < 1/4$ for some $(\mathbf{x}, \mathbf{y}, \mathbf{z}) \in \mathbb{R}^{3n}$. Since $1/4 < 4M$, the Lemma applies; flipping signs if necessary, assume $x_1, y_1, z_1 \in [0.998, 1.002]$ and let $\phi(t) \in \{0, 1\}$ ($t = 1, \dots, W$) satisfy $|y_{v_t} - \phi(t)| \le 0.09$.

For each clause $C_r$ ($r = 1, \dots, M$), the $r$-th clause residual squared is $< 1/4$, so
$$\bigl|x_1\bigl(\hat{\ell}_{r,1}(\mathbf{y}) + \hat{\ell}_{r,2}(\mathbf{y}) + \hat{\ell}_{r,3}(\mathbf{y}) - y_{p_r} - y_{q_r}\bigr) - 1\bigr| < \frac{1}{2}.$$
Dividing by $x_1 \ge 0.998$ and using $|1/x_1 - 1| = |1 - x_1|/x_1 \le 0.002 / 0.998 = 1/499$, we obtain
$$\bigl|\hat{\ell}_{r,1}(\mathbf{y}) + \hat{\ell}_{r,2}(\mathbf{y}) + \hat{\ell}_{r,3}(\mathbf{y}) - y_{p_r} - y_{q_r} - 1\bigr| < \frac{1}{2 \cdot 0.998} + \frac{1}{499} = \frac{251}{499} < 0.504.$$
Extending $\phi$ to literals in the natural way ($\phi(x_t) = \phi(t)$, $\phi(\bar{x}_t) = 1 - \phi(t)$), each literal satisfies $|\hat{\ell}_{r,a}(\mathbf{y}) - \phi(\ell_{r,a})| \le |y_1 - 1| + 0.09 \le 0.092$, and each slack satisfies $|y_{p_r} - \phi(V+2r-1)| \le 0.09$ and $|y_{q_r} - \phi(V+2r)| \le 0.09$. Therefore the integer
$$I_r := \phi(\ell_{r,1}) + \phi(\ell_{r,2}) + \phi(\ell_{r,3}) - \phi(V+2r-1) - \phi(V+2r) - 1 \in \mathbb{Z}$$
satisfies
$$|I_r| < 0.504 + 3(0.092) + 2(0.09) = 0.96 < 1.$$
Hence $I_r = 0$, so
$$\phi(\ell_{r,1}) + \phi(\ell_{r,2}) + \phi(\ell_{r,3}) = 1 + \phi(V+2r-1) + \phi(V+2r) \in \{1, 2, 3\}.$$
Thus assigning $x_t := \phi(t)$ ($t = 1, \dots, V$) satisfies every clause of $\Phi$.

By contraposition, if $\Phi$ is unsatisfiable, then $\min F_0 \ge 1/4$, so $\min F \ge K^2/4$ in (1) and $\min F \ge 2 + K^2/4$ in (2). $\square$
