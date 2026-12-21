# Counterexample: Newton's Method Is Not Polynomial for Strongly Connected SPPs

**Status / Label:** Counterexample and complete proof, verified by exact rational computation on small instances (`verify.py`); not yet externally audited or peer reviewed.

## 1. Exact Primary-Source Statement

- **Source:** Javier Esparza, Stefan Kiefer, and Michael Luttenberger, *"Computing the Least Fixed Point of Positive Polynomial Systems"*, `arXiv:1001.0340v3` (*SIAM J. Comput.* **39**(6):2282–2335, 2010, `doi:10.1137/090749591`), `sec-conclusions.tex` lines 43–57 (definitions in `sec2-prelim.tex` lines 97–202, 377–386 and `sec4-strongly-connected.tex` line 457).
- **Definitions (verbatim from `sec2-prelim.tex`):**
  1. A *system of positive polynomials (SPP)* is a map $\mathbf{f} : \mathbb{R}_{\ge 0}^n \to \mathbb{R}_{\ge 0}^n$ whose components $f_1, \dots, f_n$ are polynomials in $X_1, \dots, X_n$ with coefficients in $\mathbb{R}_{\ge 0}$. It is *quadratic* if every $f_i$ has total degree at most $2$, *feasible* if $\mathbf{y} = \mathbf{f}(\mathbf{y})$ for some $\mathbf{y} \in \mathbb{R}_{\ge 0}^n$ (in which case it has a least fixed point $\mu\mathbf{f} \in \mathbb{R}_{\ge 0}^n$), and *clean* if for every $i$ there exists $t \in \mathbb{N}$ such that $\kappa^{(t)}_i > 0$, where $\kappa^{(0)} := \mathbf{0}$ and $\kappa^{(t+1)} := \mathbf{f}(\kappa^{(t)})$ is the Kleene sequence.
  2. Component $i$ *depends directly* on component $k$ if $\partial f_i / \partial X_k$ is not the zero polynomial; *depends* is the transitive closure of direct dependence. An SPP is *strongly connected* (an *scSPP*) if $\{1, \dots, n\}$ forms a single non-trivial strongly connected component (SCC).
  3. For a clean and feasible SPP $\mathbf{f}$, the *Newton sequence* $(\nu^{(i)})_{i \in \mathbb{N}}$ is defined by $\nu^{(0)} := \mathbf{0}$ and
     $$\nu^{(i+1)} := \mathcal{N}_{\mathbf{f}}(\nu^{(i)}) = \nu^{(i)} + \bigl(\mathbf{I} - \mathbf{f}'(\nu^{(i)})\bigr)^{-1}\bigl(\mathbf{f}(\nu^{(i)}) - \nu^{(i)}\bigr).$$
  4. A vector $\mathbf{v} \in \mathbb{R}_{\ge 0}^n$ has $k$ *valid bits* of $\mu\mathbf{f}$ if $|\mu\mathbf{f}_j - v_j| / |\mu\mathbf{f}_j| \le 2^{-k}$ for every $1 \le j \le n$. The *convergence order* $\beta(i)$ is the greatest $k \in \mathbb{N}$ such that $\nu^{(i)}$ has $k$ valid bits of $\mu\mathbf{f}$.
  5. Coefficients of *size $m$* are rational numbers expressed as ratios of $m$-bit integers (`sec4-strongly-connected.tex` L457; in Lemma `lem:parameter-relations.1`, L505, $2^{-m}$ is the smallest nonzero representable ratio).
- **Open Question (`sec-conclusions.tex` L43–57):**
  Say that Newton's method is *polynomial* for a class of SPP equations if there exists a polynomial $p(x, y, z)$ such that for every $k \ge 0$ and every system in the class with $n$ equations and coefficients of size $m$, the $p(n, m, k)$-th Newton approximant $\nu^{(p(n, m, k))}$ has $k$ valid bits.
  > *"Is Newton's method polynomial for strongly connected SPPs?"*

## 2. Main Result

**Answer: No.**

**Theorem 1 (Exponential Lower Bound for Strongly Connected SPPs).**
For every integer $r \ge 4$, there exists a clean, feasible, quadratic, strongly connected SPP $\mathbf{f}^{(r)} : \mathbb{R}_{\ge 0}^{3r} \to \mathbb{R}_{\ge 0}^{3r}$ with $n = 3r$ equations and all nonzero coefficients in $\{\frac{1}{4}, \frac{1}{2}, 1\}$ (constant coefficient bit-size $m = O(1)$, specifically $m = 3$ in standard unsigned binary and $m = 2$ under Lemma `lem:parameter-relations.1`'s $2^{-m}$ convention) such that:
1. Its least fixed point $\mu = \mu\mathbf{f}^{(r)}$ satisfies $\mathbf{0} \prec \mu \prec \mathbf{1}$ and the matrix $\mathbf{I} - (\mathbf{f}^{(r)})'(\mu)$ is nonsingular ($\rho((\mathbf{f}^{(r)})'(\mu)) < 1$).
2. At iteration $i = 2^{r - 4} = 2^{n/3 - 4}$, the Newton approximant $\nu^{(i)} = \mathcal{N}_{\mathbf{f}^{(r)}}^i(\mathbf{0})$ fails to have even $1$ valid bit of $\mu$ (i.e., $\beta(2^{n/3 - 4}) = 0$); in fact, in its final coordinate $X_{r-3}$,
   $$\mu(X_{r-3}) - \nu^{(2^{r-4})}(X_{r-3}) > \frac{5}{12} \qquad \text{and} \qquad \frac{|\mu(X_{r-3}) - \nu^{(2^{r-4})}(X_{r-3})|}{|\mu(X_{r-3})|} > \frac{5}{9} > 2^{-1}.$$

Consequently, Newton's method is **not** polynomial for strongly connected SPPs (even when restricted to quadratic, clean, feasible, nonsingular scSPPs with constant-bit coefficients in $\{\frac{1}{4}, \frac{1}{2}, 1\}$ and $\mathbf{0} \prec \mu\mathbf{f} \prec \mathbf{1}$, and even under additive error instead of relative error).

---

## 3. Explicit Family $\mathbf{f}^{(r)}$ ($r \ge 4$)

Fix an integer $r \ge 4$ and set $s := r - 3 \ge 1$. Define $n := 3r$ variables partitioned into three blocks:
- $Y_0, Y_1, \dots, Y_{r+1}$ ($r + 2$ variables),
- $P_1, P_2, \dots, P_r$ ($r$ variables),
- $X_0, X_1, \dots, X_s$ ($s + 1 = r - 2$ variables).

Define the quadratic SPP $\mathbf{f}^{(r)}$ by the $3r$ equations:
$$\begin{aligned}
Y_0 &= \tfrac{1}{2} + Y_{r+1} X_s, \\
Y_j &= Y_{j-1}^2 && (1 \le j \le r + 1), \\
P_1 &= Y_0 + Y_0^2, \\
P_j &= P_{j-1} + P_{j-1} Y_{j-1} && (2 \le j \le r), \\
X_0 &= \tfrac{1}{2} P_r + \tfrac{1}{2} X_0^2, \\
X_j &= \tfrac{1}{4} X_{j-1}^2 + \tfrac{1}{2} X_{j-1} X_j + \tfrac{1}{4} X_j^2 && (1 \le j \le s).
\end{aligned}$$

### Intuition Behind the Construction
At $Y_0 = \frac{1}{2}$, the repeated-squaring chain produces $Y_j = 2^{-2^j}$, and the telescoping product
$$P_r = Y_0 \prod_{t=0}^{r-1} \bigl(1 + Y_0^{2^t}\bigr) = Y_0 \cdot \frac{1 - Y_0^{2^r}}{1 - Y_0}$$
evaluates to $1 - 2^{-2^r}$ using only positive coefficients $\{1, \frac{1}{2}\}$. Closing the feedback loop via $Y_0 = \frac{1}{2} + Y_{r+1} X_s$ adds a perturbation of order $2^{-2^{r+1}} = (2^{-2^r})^2 \ll 2^{-2^r}$, which keeps $P_r$ strictly below $1$ (preserving feasibility) while keeping $1 - \mu(P_r) < 2^{-2^r}$. Thus $X_0 = \frac{1}{2} P_r + \frac{1}{2} X_0^2$ sits doubly-exponentially close to the critical equation $X_0 = \frac{1}{2} + \frac{1}{2} X_0^2$, so the square-root amplifier chain $X_1, \dots, X_s$ of `sec6-upper-bounds.tex` retains $\mu(X_s) > \frac{3}{4}$ while exact Newton updates satisfy $1 - \nu^{(i)}(X_0) > 2^{-i}$ and $1 - \nu^{(i)}(X_s) \ge 2^{-i \cdot 2^{-s}}$.

---

## 4. Complete Proof of Theorem 1

Fix any integer $r \ge 4$, set $s := r - 3 \ge 1$, $N := 2^r \ge 16$, $M := 2^{r+1} = 2N \ge 32$, and write $\mathbf{f} := \mathbf{f}^{(r)}$.

### Lemma 1 (Syntactic Properties and Strong Connectivity)
$\mathbf{f}$ is a quadratic SPP of dimension $n = 3r$ with all nonzero coefficients in $\{\frac{1}{4}, \frac{1}{2}, 1\}$, and $\mathbf{f}$ is strongly connected.

**Proof.**
The variable count is $(r + 2) + r + (r - 2) = 3r$. Every component polynomial $f_v$ has degree $2$ and nonnegative coefficients in $\{\frac{1}{4}, \frac{1}{2}, 1\}$.

To verify strong connectivity under `def:depend` (`sec2-prelim.tex` L166–184), write $u \to v$ when $\partial f_u / \partial v \not\equiv 0$ ($u$ depends directly on $v$). Inspecting the partial derivatives:
- $\partial f_{Y_0} / \partial X_s = Y_{r+1} \not\equiv 0$,
- $\partial f_{X_j} / \partial X_{j-1} = \frac{1}{2} X_{j-1} + \frac{1}{2} X_j \not\equiv 0$ for $1 \le j \le s$,
- $\partial f_{X_0} / \partial P_r = \frac{1}{2} \not\equiv 0$,
- $\partial f_{P_j} / \partial P_{j-1} = 1 + Y_{j-1} \not\equiv 0$ for $2 \le j \le r$,
- $\partial f_{P_1} / \partial Y_0 = 1 + 2 Y_0 \not\equiv 0$,
- $\partial f_{Y_0} / \partial Y_{r+1} = X_s \not\equiv 0$,
- $\partial f_{Y_j} / \partial Y_{j-1} = 2 Y_{j-1} \not\equiv 0$ for $1 \le j \le r + 1$.

Thus the dependency digraph contains two directed cycles passing through $Y_0$:
$$C_1 : Y_0 \to X_s \to X_{s-1} \to \dots \to X_0 \to P_r \to P_{r-1} \to \dots \to P_1 \to Y_0,$$
$$C_2 : Y_0 \to Y_{r+1} \to Y_r \to \dots \to Y_1 \to Y_0.$$
Every one of the $3r$ variables lies on $C_1$ or $C_2$, and $Y_0 \in V(C_1) \cap V(C_2)$, so every variable depends on every other variable (and on itself). Since $n = 3r \ge 12$, $\{1, \dots, 3r\}$ is a single non-trivial SCC. $\square$

---

### Lemma 2 (Telescoping Product Identity)
For every $y \in \mathbb{R}$ and every integer $j \ge 1$,
$$(1 - y) \prod_{t=0}^{j-1} \bigl(1 + y^{2^t}\bigr) = 1 - y^{2^j}.$$

**Proof.**
By induction on $j \ge 1$. For $j = 1$, $(1 - y)(1 + y) = 1 - y^2$. For the inductive step,
$$(1 - y) \prod_{t=0}^{j} \bigl(1 + y^{2^t}\bigr) = \bigl(1 - y^{2^j}\bigr)\bigl(1 + y^{2^j}\bigr) = 1 - y^{2^{j+1}}. \quad \square$$

---

### Lemma 3 (Feasibility, Cleanliness, Strict Sub-Unit LFP, and Nonsingularity)
$\mathbf{f}$ is clean and feasible. Its least fixed point $\mu = \mu\mathbf{f}$ satisfies:
1. $\mathbf{0} \prec \mu \prec \mathbf{1}$,
2. $1 - 2^{-2^r} < \mu(P_r) < 1$,
3. $\mu(X_s) > \frac{3}{4}$,
4. $\rho(\mathbf{f}'(\mu)) < 1$, so $\mathbf{I} - \mathbf{f}'(\mu)$ is nonsingular.

**Proof.**
*Part A (Supersolution and feasibility).* Set $\varepsilon := 2^{1 - M} = 2 \cdot 2^{-2N}$. Since $M = 2^{r+1} \ge 32$, $\varepsilon \le 2^{-31} < \frac{1}{2}$, so $y := \frac{1}{2} + \varepsilon \in (\frac{1}{2}, 1)$. Define $\mathbf{u} \in \mathbb{R}_{>0}^{3r}$ by:
- $u(Y_0) := y = \frac{1}{2} + \varepsilon$,
- $u(Y_j) := y^{2^j}$ for $1 \le j \le r + 1$,
- $u(P_j) := y \prod_{t=0}^{j-1}(1 + y^{2^t})$ for $1 \le j \le r$,
- $u(X_j) := 1$ for $0 \le j \le s$.

We verify $\mathbf{f}(\mathbf{u}) \le \mathbf{u}$ componentwise, with strict inequality at $Y_0$ and $X_0$:
1. *Coordinate $Y_0$:* First observe that for every integer $m \ge 6$, $2^m > 8m$ (base $m = 6$: $64 > 48$; step $2^{m+1} = 2 \cdot 2^m > 16m = 8m + 8m > 8(m + 1)$). Since $M \ge 32 \ge 6$, setting $x := 2\varepsilon = 4 / 2^M$ yields $M x = 4M / 2^M < \frac{1}{2}$. By the binomial theorem and $\binom{M}{k} \le M^k$ ($0 \le k \le M$),
   $$(1 + 2\varepsilon)^M = \sum_{k=0}^M \binom{M}{k} x^k \le \sum_{k=0}^M (M x)^k < \sum_{k=0}^\infty (M x)^k = \frac{1}{1 - M x} < \frac{1}{1 - \frac{1}{2}} = 2.$$
   Therefore,
   $$f_{Y_0}(\mathbf{u}) = \tfrac{1}{2} + u(Y_{r+1}) u(X_s) = \tfrac{1}{2} + \bigl(\tfrac{1}{2} + \varepsilon\bigr)^M = \tfrac{1}{2} + 2^{-M} (1 + 2\varepsilon)^M < \tfrac{1}{2} + 2 \cdot 2^{-M} = \tfrac{1}{2} + \varepsilon = u(Y_0).$$
2. *Coordinates $Y_1, \dots, Y_{r+1}$:* $f_{Y_j}(\mathbf{u}) = u(Y_{j-1})^2 = (y^{2^{j-1}})^2 = y^{2^j} = u(Y_j)$.
3. *Coordinates $P_1, \dots, P_r$:* $f_{P_1}(\mathbf{u}) = y + y^2 = y(1 + y^{2^0}) = u(P_1)$, and for $2 \le j \le r$,
   $f_{P_j}(\mathbf{u}) = u(P_{j-1})(1 + u(Y_{j-1})) = u(P_{j-1})(1 + y^{2^{j-1}}) = u(P_j)$.
4. *Coordinate $X_0$:* By Lemma 2 with $j = r$ and $1 - y = \frac{1}{2} - \varepsilon > 0$,
   $$u(P_r) = y \cdot \frac{1 - y^N}{1 - y} = \frac{\frac{1}{2} + \varepsilon}{\frac{1}{2} - \varepsilon}(1 - y^N) = \frac{1 + 2\varepsilon}{1 - 2\varepsilon}(1 - y^N).$$
   Thus $u(P_r) < 1$ holds if and only if $(1 + 2\varepsilon)(1 - y^N) < 1 - 2\varepsilon$, equivalently $4\varepsilon < (1 + 2\varepsilon) y^N$. Since $y > \frac{1}{2}$ we have $y^N > 2^{-N}$, while $N = 2^r \ge 16$ implies $2^N \ge 65536 > 8$, so
   $$4\varepsilon = 8 \cdot 2^{-2N} = \frac{8}{2^N} \cdot 2^{-N} < 2^{-N} < y^N < (1 + 2\varepsilon) y^N.$$
   Hence $u(P_r) < 1$, and consequently
   $$f_{X_0}(\mathbf{u}) = \tfrac{1}{2} u(P_r) + \tfrac{1}{2} \cdot 1^2 < \tfrac{1}{2} + \tfrac{1}{2} = 1 = u(X_0).$$
5. *Coordinates $X_1, \dots, X_s$:* $f_{X_j}(\mathbf{u}) = \frac{1}{4}(1 + 1)^2 = 1 = u(X_j)$.

Thus $\mathbf{0} \le \mathbf{f}(\mathbf{u}) \le \mathbf{u}$. Consider the Kleene sequence $\kappa^{(0)} := \mathbf{0}$, $\kappa^{(t+1)} := \mathbf{f}(\kappa^{(t)})$. By monotonicity of $\mathbf{f}$ on $\mathbb{R}_{\ge 0}^{3r}$, induction on $t \ge 0$ gives $\mathbf{0} \le \kappa^{(t)} \le \kappa^{(t+1)} \le \mathbf{u}$ for all $t$. Each coordinate sequence is non-decreasing and bounded above, hence $\mu := \lim_{t \to \infty} \kappa^{(t)} \in [\mathbf{0}, \mathbf{u}]$ exists. By continuity of $\mathbf{f}$, $\mathbf{f}(\mu) = \mu$, so $\mathbf{f}$ is feasible, and for any fixed point $\mathbf{v} \in \mathbb{R}_{\ge 0}^{3r}$, induction gives $\kappa^{(t)} \le \mathbf{v}$ for all $t$, whence $\mu \le \mathbf{v}$; therefore $\mu = \mu\mathbf{f} \le \mathbf{u}$.

*Part B (Cleanliness and $\mathbf{0} \prec \mu \prec \mathbf{1}$).*
By monotonicity of $(\kappa^{(t)})_{t \ge 0}$:
- $\kappa^{(1)}(Y_0) = \frac{1}{2} > 0$,
- inductively $\kappa^{(j+1)}(Y_j) = (\kappa^{(j)}(Y_{j-1}))^2 > 0$ for $1 \le j \le r + 1$,
- $\kappa^{(2)}(P_1) \ge \kappa^{(1)}(Y_0) > 0$, and inductively $\kappa^{(j+1)}(P_j) \ge \kappa^{(j)}(P_{j-1}) > 0$ for $2 \le j \le r$,
- $\kappa^{(r+2)}(X_0) \ge \frac{1}{2} \kappa^{(r+1)}(P_r) > 0$,
- inductively $\kappa^{(r+2+j)}(X_j) \ge \frac{1}{4}(\kappa^{(r+1+j)}(X_{j-1}))^2 > 0$ for $1 \le j \le s$.

Hence $\kappa^{(r+2+s)} = \kappa^{(2r-1)} \succ \mathbf{0}$, so $\mathbf{f}$ is clean and $\mu \succ \mathbf{0}$. For the strict upper bound $\mu \prec \mathbf{1}$:
- $\mu(Y_0) \le u(Y_0) < 1$ and $\mu(Y_j) = \mu(Y_0)^{2^j} < 1$ for $1 \le j \le r + 1$;
- $\mu(P_r) \le u(P_r) < 1$, and $\mu(P_{j-1}) < \mu(P_{j-1})(1 + \mu(Y_{j-1})) = \mu(P_j)$ gives $\mu(P_j) < 1$ for $1 \le j \le r$;
- $\mu(X_0) \le u(X_0) = 1$, and $\mu(X_0) = \frac{1}{2}\mu(P_r) + \frac{1}{2}\mu(X_0)^2 < \frac{1}{2} + \frac{1}{2} = 1$ rules out $\mu(X_0) = 1$, so $\mu(X_0) < 1$;
- inductively for $1 \le j \le s$, $\mu(X_{j-1}) < 1$ and $\mu(X_j) \le 1$ imply $\mu(X_j) = \frac{1}{4}(\mu(X_{j-1}) + \mu(X_j))^2 < \frac{1}{4}(1 + 1)^2 = 1$.

Thus $\mathbf{0} \prec \mu \prec \mathbf{1}$, and $\mu(P_r) \le u(P_r) < 1$.

*Part C (Lower bounds on $\mu(P_r)$ and $\mu(X_s)$).*
Since $\mu \succ \mathbf{0}$, $\mu(Y_0) = \frac{1}{2} + \mu(Y_{r+1})\mu(X_s) > \frac{1}{2}$. By induction, $\mu(Y_j) = \mu(Y_0)^{2^j} > (\frac{1}{2})^{2^j}$ for $0 \le j \le r - 1$, and by Lemma 2 at $y = \frac{1}{2}$,
$$\mu(P_r) = \mu(Y_0) \prod_{t=0}^{r-1} \bigl(1 + \mu(Y_0)^{2^t}\bigr) > \tfrac{1}{2} \prod_{t=0}^{r-1}\!\left(1 + \bigl(\tfrac{1}{2}\bigr)^{2^t}\right) = \tfrac{1}{2} \cdot \frac{1 - 2^{-2^r}}{1 - \frac{1}{2}} = 1 - 2^{-2^r}.$$
This proves item 2.

Now set $\Delta_j := 1 - \mu(X_j) \in (0, 1)$ for $0 \le j \le s$. From $\mu(X_0) = \frac{1}{2}\mu(P_r) + \frac{1}{2}\mu(X_0)^2$, we have
$$\Delta_0^2 = \bigl(1 - \mu(X_0)\bigr)^2 = 1 - \bigl(2\mu(X_0) - \mu(X_0)^2\bigr) = 1 - \mu(P_r) < 2^{-2^r},$$
hence $\Delta_0 < 2^{-2^{r-1}}$.

For each $1 \le j \le s$, let $t_j := \sqrt{\mu(X_j)} = \sqrt{1 - \Delta_j} \in (0, 1)$. Taking nonnegative square roots of $t_j^2 = \mu(X_j) = \frac{1}{4}(\mu(X_{j-1}) + \mu(X_j))^2 = \frac{1}{4}(1 - \Delta_{j-1} + t_j^2)^2$ gives
$$t_j = \frac{1 - \Delta_{j-1} + t_j^2}{2} \iff (1 - t_j)^2 = \Delta_{j-1} \iff 1 - t_j = \sqrt{\Delta_{j-1}},$$
since $1 - t_j > 0$. Therefore,
$$\Delta_j = 1 - t_j^2 = (1 - t_j)(1 + t_j) = \sqrt{\Delta_{j-1}}\bigl(2 - \sqrt{\Delta_{j-1}}\bigr) < 2\sqrt{\Delta_{j-1}}.$$
We prove by induction on $j \in \{0, 1, \dots, s\}$ that $\Delta_j \le 4^{1 - 2^{-j}} \Delta_0^{2^{-j}}$ (with strict inequality for $j \ge 1$). For $j = 0$, $\Delta_0 = 4^0 \Delta_0^1$. For $j \ge 1$,
$$\Delta_j < 2\sqrt{\Delta_{j-1}} \le 2 \cdot 4^{(1 - 2^{-(j-1)})/2} \Delta_0^{2^{-j}} = 2 \cdot 2^{1 - 2^{-(j-1)}} \Delta_0^{2^{-j}} = 2^{2(1 - 2^{-j})} \Delta_0^{2^{-j}} = 4^{1 - 2^{-j}} \Delta_0^{2^{-j}}.$$
Evaluating at $j = s = r - 3 \ge 1$ and using $4^{1 - 2^{-s}} < 4$ and $\Delta_0 < 2^{-2^{r-1}}$:
$$\Delta_s < 4 \cdot \bigl(2^{-2^{r-1}}\bigr)^{2^{-(r-3)}} = 4 \cdot 2^{-2^2} = \frac{4}{16} = \frac{1}{4}.$$
Hence $\mu(X_s) = 1 - \Delta_s > \frac{3}{4}$, proving item 3.

*Part D (Nonsingularity of $\mathbf{I} - \mathbf{f}'(\mu)$).*
Set $\mathbf{w} := \mathbf{u} - \mu \ge \mathbf{0}$. Since $\mu(Y_0) = f_{Y_0}(\mu) \le f_{Y_0}(\mathbf{u}) < u(Y_0)$, we have $w_{Y_0} > 0$. By Taylor's lemma for SPPs (`lem:taylor`, `sec2-prelim.tex` L114),
$$\mathbf{f}(\mathbf{u}) - \mathbf{f}(\mu) \ge \mathbf{f}'(\mu)(\mathbf{u} - \mu) = \mathbf{f}'(\mu)\mathbf{w}.$$
Combined with $\mathbf{u} \ge \mathbf{f}(\mathbf{u})$ (strict at $Y_0$), we get $\mathbf{w} - \mathbf{f}'(\mu)\mathbf{w} \ge \mathbf{u} - \mathbf{f}(\mathbf{u}) \ge \mathbf{0}$ with strict inequality in coordinate $Y_0$. Since $\mathbf{f}$ is strongly connected and $\mu \succ \mathbf{0}$, the nonnegative matrix $A := \mathbf{f}'(\mu)$ is irreducible. By Perron–Frobenius, $A$ has a left eigenvector $\mathbf{v}^\top \succ \mathbf{0}$ with eigenvalue $\rho(A) \ge 0$. Then
$$(1 - \rho(A)) \mathbf{v}^\top \mathbf{w} = \mathbf{v}^\top(\mathbf{w} - A\mathbf{w}) > 0.$$
Since $\mathbf{v} \succ \mathbf{0}$ and $\mathbf{w} \ge \mathbf{0}$ with $w_{Y_0} > 0$, we have $\mathbf{v}^\top \mathbf{w} > 0$, whence $\rho(A) < 1$ and $\mathbf{I} - \mathbf{f}'(\mu)$ is nonsingular. $\square$

---

### Lemma 4 (Exponential Lower Bound on Newton Iterations)
Let $\nu^{(i)} := \mathcal{N}_{\mathbf{f}}^i(\mathbf{0})$ ($i \in \mathbb{N}$) be the exact Newton sequence for $\mathbf{f}$. Then for every $i \in \mathbb{N}$:
1. $1 - \nu^{(i)}(X_0) \ge 2^{-i}$ (strict for $i \ge 1$),
2. $1 - \nu^{(i)}(X_s) \ge 2^{-i \cdot 2^{-s}}$.

In particular, at $i = 2^{s-1} = 2^{r-4}$, $\nu^{(2^{r-4})}(X_s) < \frac{1}{3}$, so
$$\mu(X_s) - \nu^{(2^{r-4})}(X_s) > \frac{5}{12} \qquad \text{and} \qquad \frac{|\mu(X_s) - \nu^{(2^{r-4})}(X_s)|}{|\mu(X_s)|} > \frac{5}{9} > 2^{-1},$$
whence $\beta(2^{r-4}) = 0$.

**Proof.**
Since $\mathbf{f}$ is clean and feasible, Theorem `thm:well-defined` of Esparza–Kiefer–Luttenberger (`sec3-fundamental.tex` L14–30) guarantees that for every $i \in \mathbb{N}$, $\mathbf{I} - \mathbf{f}'(\nu^{(i)})$ is invertible, $\mathbf{0} \le \nu^{(i)} \le \mathbf{f}(\nu^{(i)}) \le \nu^{(i+1)} \le \mu$, and
$$\nu^{(i+1)} - \nu^{(i)} = \bigl(\mathbf{I} - \mathbf{f}'(\nu^{(i)})\bigr)^{-1}\bigl(\mathbf{f}(\nu^{(i)}) - \nu^{(i)}\bigr).$$
Multiplying on the left by $\mathbf{I} - \mathbf{f}'(\nu^{(i)})$ yields the exact linearized Newton equation
$$\nu^{(i+1)} = \mathbf{f}(\nu^{(i)}) + \mathbf{f}'(\nu^{(i)})\bigl(\nu^{(i+1)} - \nu^{(i)}\bigr).$$

Write $x_j^{(i)} := \nu^{(i)}(X_j)$ ($0 \le j \le s$), $p_r^{(i)} := \nu^{(i)}(P_r)$, and $\delta_j^{(i)} := 1 - x_j^{(i)}$. Since $0 \le x_j^{(i)} \le \mu(X_j) < 1$ (Lemma 3.1), we have $\delta_j^{(i)} \in (0, 1]$ for all $i \ge 0$ and $0 \le j \le s$.

*Step 1 (Linear decay bound on $1 - x_0^{(i)}$).*
Because $f_{X_0}(\mathbf{X}) = \frac{1}{2} P_r + \frac{1}{2} X_0^2$, the only nonzero entries in the $X_0$-row of $\mathbf{f}'(\mathbf{X})$ are $\partial f_{X_0}/\partial P_r = \frac{1}{2}$ and $\partial f_{X_0}/\partial X_0 = X_0$. Reading the $X_0$-coordinate of the linearized Newton equation gives
$$\begin{aligned}
x_0^{(i+1)} &= \tfrac{1}{2} p_r^{(i)} + \tfrac{1}{2}\bigl(x_0^{(i)}\bigr)^2 + \tfrac{1}{2}\bigl(p_r^{(i+1)} - p_r^{(i)}\bigr) + x_0^{(i)}\bigl(x_0^{(i+1)} - x_0^{(i)}\bigr) \\
&= \tfrac{1}{2} p_r^{(i+1)} + x_0^{(i)} x_0^{(i+1)} - \tfrac{1}{2}\bigl(x_0^{(i)}\bigr)^2.
\end{aligned}$$
Rearranging:
$$\bigl(1 - x_0^{(i)}\bigr) x_0^{(i+1)} = \tfrac{1}{2} p_r^{(i+1)} - \tfrac{1}{2}\bigl(x_0^{(i)}\bigr)^2.$$
Because $p_r^{(i+1)} \le \mu(P_r) < 1$ (Lemma 3.2),
$$\bigl(1 - x_0^{(i)}\bigr) x_0^{(i+1)} < \tfrac{1}{2} - \tfrac{1}{2}\bigl(x_0^{(i)}\bigr)^2 = \tfrac{1}{2}\bigl(1 - x_0^{(i)}\bigr)\bigl(1 + x_0^{(i)}\bigr).$$
Dividing by $1 - x_0^{(i)} = \delta_0^{(i)} > 0$ yields
$$x_0^{(i+1)} < \frac{1 + x_0^{(i)}}{2}, \qquad \text{equivalently} \qquad \delta_0^{(i+1)} = 1 - x_0^{(i+1)} > \frac{1}{2}\bigl(1 - x_0^{(i)}\bigr) = \frac{1}{2} \delta_0^{(i)}.$$
Since $\delta_0^{(0)} = 1 - 0 = 1$, induction on $i \ge 0$ gives $\delta_0^{(i)} \ge 2^{-i}$ (strict for $i \ge 1$).

*Step 2 (Square-root amplification along $X_1, \dots, X_s$).*
Fix $i \in \mathbb{N}$ and $1 \le j \le s$. Since $\nu^{(i)} \le \mathbf{f}(\nu^{(i)})$,
$$0 \le x_j^{(i)} \le f_{X_j}(\nu^{(i)}) = \tfrac{1}{4}\bigl(x_{j-1}^{(i)} + x_j^{(i)}\bigr)^2.$$
Set $t := \sqrt{x_j^{(i)}} = \sqrt{1 - \delta_j^{(i)}} \in [0, 1)$, so $x_j^{(i)} = t^2$ and $1 - t \in (0, 1]$. Taking nonnegative square roots gives
$$t \le \frac{x_{j-1}^{(i)} + t^2}{2} \iff (1 - t)^2 \ge 1 - x_{j-1}^{(i)} = \delta_{j-1}^{(i)} \iff 1 - t \ge \sqrt{\delta_{j-1}^{(i)}}.$$
Because $u \mapsto u(2 - u) = 1 - (1 - u)^2$ is strictly increasing on $[0, 1]$ and $0 < \sqrt{\delta_{j-1}^{(i)}} \le 1 - t \le 1$,
$$\delta_j^{(i)} = 1 - t^2 = (1 - t)\bigl(2 - (1 - t)\bigr) \ge \sqrt{\delta_{j-1}^{(i)}}\bigl(2 - \sqrt{\delta_{j-1}^{(i)}}\bigr) \ge \sqrt{\delta_{j-1}^{(i)}},$$
where the final inequality uses $\delta_{j-1}^{(i)} \le 1 \implies 2 - \sqrt{\delta_{j-1}^{(i)}} \ge 1$. Induction on $j = 0, 1, \dots, s$ gives
$$\delta_s^{(i)} \ge \bigl(\delta_0^{(i)}\bigr)^{2^{-s}} \ge 2^{-i \cdot 2^{-s}}.$$

*Step 3 (Zero valid bits at $i = 2^{r-4}$).*
Since $r \ge 4$, $s = r - 3 \ge 1$, so $i := 2^{s-1} = 2^{r-4}$ is a positive integer with $i \cdot 2^{-s} = \frac{1}{2}$. Thus
$$1 - x_s^{(2^{r-4})} = \delta_s^{(2^{r-4})} \ge 2^{-1/2} = \frac{1}{\sqrt{2}} > \frac{2}{3}$$
(since $2 < \frac{9}{4}$), giving $x_s^{(2^{r-4})} < \frac{1}{3}$. Combining with $\mu(X_s) > \frac{3}{4}$ (Lemma 3.3):
$$\mu(X_s) - x_s^{(2^{r-4})} > \frac{3}{4} - \frac{1}{3} = \frac{5}{12},$$
$$\frac{|\mu(X_s) - x_s^{(2^{r-4})}|}{|\mu(X_s)|} = 1 - \frac{x_s^{(2^{r-4})}}{\mu(X_s)} > 1 - \frac{1/3}{3/4} = 1 - \frac{4}{9} = \frac{5}{9} > \frac{1}{2} = 2^{-1}.$$
Hence $\nu^{(2^{r-4})}$ does not have $1$ valid bit of $\mu$, so $\beta(2^{r-4}) = 0$. $\square$

---

### Proof of Theorem 1 and Refutation of Polynomiality
Theorem 1 follows directly by combining Lemmas 1, 3, and 4.

To refute the open question in `sec-conclusions.tex` L43–57, suppose for contradiction that Newton's method is polynomial for strongly connected SPPs: there exists a polynomial $p(x, y, z)$ such that for every $k \ge 0$ and every clean, feasible scSPP with $n$ equations and coefficients of size $m$, $\nu^{(p(n, m, k))}$ has $k$ valid bits. Let $m_0 \in \{2, 3, 4\}$ be the constant bit-size of the coefficient set $\{\frac{1}{4}, \frac{1}{2}, 1\}$ under any integer-ratio encoding convention. Applying the assumption to $k = 1$, $m = m_0$, and the family $(\mathbf{f}^{(r)})_{r \ge 4}$ (with $n = 3r$):
- $\nu^{(p(3r, m_0, 1))}$ must have at least $1$ valid bit of $\mu\mathbf{f}^{(r)}$, i.e., $\beta(p(3r, m_0, 1)) \ge 1$.
- By Theorem `thm:well-defined`, $(\nu^{(i)})_{i \in \mathbb{N}}$ is componentwise non-decreasing and bounded above by $\mu\mathbf{f}^{(r)}$, so $\beta(i)$ is non-decreasing in $i$.
- By Lemma 4, $\beta(2^{r-4}) = 0 < 1$, which forces $p(3r, m_0, 1) > 2^{r - 4}$ for every integer $r \ge 4$.

This is impossible because $r \mapsto p(3r, m_0, 1)$ is a polynomial in $r$ while $2^{r-4}$ grows exponentially in $r$. $\square$

---

## 5. Exact Scope and Explicit Non-Claims

1. **Why this refutes the exact primary statement:** In Esparza–Kiefer–Luttenberger (`arXiv:1001.0340v3` / *SIAM J. Comput.* **39**(6), 2010), an SPP is defined with arbitrary nonnegative coefficients (`sec2-prelim.tex` L97–102; cf. `lem:parameter-relations.3` permitting $c_{\min} > 1$ and $\mu_{\min} > 1$), without any probabilistic normalization $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$. Our family $\mathbf{f}^{(r)}$ satisfies all requirements of a quadratic, clean, feasible, strongly connected SPP (and additionally satisfies $\mathbf{0} \prec \mu\mathbf{f}^{(r)} \prec \mathbf{1}$ and nonsingularity $\det(\mathbf{I} - (\mathbf{f}^{(r)})'(\mu)) \ne 0$).
2. **Explicit non-claim on probabilistic polynomial systems (PPSs, $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$):** Our equations $P_j = P_{j-1} + P_{j-1} Y_{j-1}$ have $f_{P_j}(\mathbf{1}) = 2 > 1$, so $\mathbf{f}^{(r)}$ is **not** a probabilistic/sub-stochastic polynomial system ($\mathbf{f}(\mathbf{1}) \le \mathbf{1}$, as arising from pPDAs, RMCs, or SCFGs). Indeed, Etessami–Stewart–Yannakakis (`arXiv:1201.2374` / *SIAM J. Comput.* **46**(5), 2017, Theorem `scclinearconv`) proved that strongly connected *probabilistic* polynomial systems with $\mathbf{0} < \mu\mathbf{f} < \mathbf{1}$ converge in polynomially many Newton iterations under *additive* error. Our construction therefore does **not** claim to settle whether Newton's method is polynomial for the strictly smaller subclass of strongly connected probabilistic (sub-stochastic, $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$) SPPs under relative error (or at $\mu\mathbf{f} = \mathbf{1}$), while simultaneously showing that the sub-stochastic hypothesis $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$ is essential even for additive-error polynomiality when $\mathbf{0} \prec \mu\mathbf{f} \prec \mathbf{1}$.

---

## 6. Mechanical Verification (`verify.py`)

`verify.py` (pure Python stdlib, exact `fractions.Fraction` / integer arithmetic only, zero floating-point operations, zero `/`, `//`, `**`) independently verifies:
- **Suite 1 (`r = 4..10`, `n = 12..30`):** Symbolic quadraticity, coefficient set $\{\frac{1}{4}, \frac{1}{2}, 1\}$, exact non-trivial single-SCC strong connectivity via full BFS from every variable on the exact Jacobian support graph, and exact cleanliness ($\kappa^{(2r-1)} \succ \mathbf{0}$).
- **Suite 2 (`r = 4..6` exact rational supersolution; `r = 4..12` exact integer inequalities):** Exact `Fraction` construction of $\mathbf{u}$, verifying $\mathbf{f}^{(r)}(\mathbf{u}) \le \mathbf{u}$ componentwise with strict inequality at $Y_0$ and $X_0$, $u(P_r) < 1$, the telescoping identity at $y = \frac{1}{2}$ and $y = u(Y_0)$, and the Lemma 3 exact integer/binomial bounds.
- **Suite 3 (`r = 4, 5, 6`, exact `Fraction` Gaussian elimination):** Exact rational computation of the Newton iterates $\nu^{(1)}, \dots, \nu^{(T)}$ through and beyond $i = 2^{r-4}$ (`r=4`: $i=1..5$; `r=5`: $i=1..4$; `r=6`: $i=1..4$), checking at every step exact linear-system residuals $(I - J(\nu^{(i)}))(\nu^{(i+1)} - \nu^{(i)}) = \mathbf{f}(\nu^{(i)}) - \nu^{(i)}$, exact monotonicity $\mathbf{0} \le \nu^{(i)} \le \mathbf{f}(\nu^{(i)}) \le \nu^{(i+1)} \le \mathbf{u}$, exact linear decay $1 - \nu^{(i)}(X_0) > 2^{-i}$, exact square-root amplification $(1 - \nu^{(i)}(X_j))^2 \ge 1 - \nu^{(i)}(X_{j-1})$, and $\nu^{(2^{r-4})}(X_s) < \frac{1}{3}$.
- **Suite 4 (`r = 4, 5`, certified exact rational lower bracket of $\mu(X_s) > \frac{3}{4}$):** Certified rounded-down rational Newton sequence $\mathbf{0} = \mathbf{x}^{(0)} \le \mathbf{x}^{(1)} \le \dots \le \mathbf{x}^{(T)} \le \mu$ (checking $\mathbf{x}^{(t)} \le \mathcal{N}(\mathbf{x}^{(t-1)})$ and $\mathbf{x}^{(t)} \le \mathbf{f}(\mathbf{x}^{(t)})$ in exact `Fraction` at every step) directly certifying $\mu(X_s) > \frac{3}{4}$, additive error $> \frac{5}{12}$, and relative error $> \frac{5}{9} > \frac{1}{2}$ at $i = 2^{r-4}$ without relying on any analytic step!
