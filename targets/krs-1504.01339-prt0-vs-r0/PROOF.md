# Refutation: Zero-Error Partition Bound Does Not Lower Bound Zero-Error Randomized Query Complexity

**Target:** `targets/krs-1504.01339-prt0-vs-r0`
**Source:** Kothari–Racicot-Desloges–Santha, *Separating decision tree complexity from subcube partition complexity*, `arXiv:1504.01339v1` / *APPROX-RANDOM 2015*, LIPIcs 40:915–930, §2.2 (L455) and §5 (`sec:disc`, L900–912).
**Answer:** **NO** — strictly and asymptotically.

---

## 1. Exact Theorem

For every integer $d \ge 0$, let $\mathrm{NAND}^d : \{0,1\}^{2^d} \to \{0,1\}$ denote the complete balanced binary $\mathrm{NAND}$ tree of height $d$ on $n = 2^d$ variables, defined inductively by $\mathrm{NAND}^0(x_1) = x_1$ and
$$\mathrm{NAND}^d(x_L, x_R) = 1 - \mathrm{NAND}^{d-1}(x_L)\,\mathrm{NAND}^{d-1}(x_R) \qquad (d \ge 1),$$
where $x_L, x_R \in \{0,1\}^{2^{d-1}}$.

**Theorem.** Let $\mathrm{PRT}_0(f) = \frac{1}{2}\log_2(\mathrm{prt}_0(f))$ and $\mathrm{PPRT}_0(f) = \frac{1}{2}\log_2(\mathrm{pprt}_0(f))$ be the zero-error partition bound and zero-error public-coin partition bound (`arXiv:1504.01339v1`, Definitions `def:prt` and `def:pprt` at $\varepsilon = 0$; equivalently `arXiv:0910.4266v1`, §3.1.1 Definition at $\varepsilon = 0$), and let $R_0(f) = R_0^{\mathsf{E}}(f)$ be zero-error (expected) randomized query complexity (`arXiv:1504.01339v1`, L264 & L902). Let $\alpha = \frac{1+\sqrt{33}}{4} \approx 1.68614066$ be the positive root of $2\alpha^2 - \alpha - 4 = 0$.

1. **All-$d$ lower bound:** For every integer $d \ge 2$ ($n = 2^d$),
   $$\mathrm{prt}_0(\mathrm{NAND}^d) \ge 2 \cdot 23^{n/4} + 3 > 2^{n+1} + 3,$$
   and hence
   $$\mathrm{PPRT}_0(\mathrm{NAND}^d) \ge \mathrm{PRT}_0(\mathrm{NAND}^d) > \frac{\log_2 23}{8}\, n + \frac{1}{2} > \frac{n+1}{2} = \Omega(n).$$
2. **All-$d$ upper bound (Snir 1985):** For every integer $d \ge 1$ ($n = 2^d$),
   $$R_0^{\mathsf{E}}(\mathrm{NAND}^d) = R_0(\mathrm{NAND}^d) \le 2\alpha^{d-1} = \frac{2}{\alpha}\, n^{\log_2 \alpha} = O\!\left(n^{0.75373}\right).$$
   *(Since $\log_2 \alpha = 0.75372489\ldots < 0.75373$.)*
3. **Finite counterexample ($d = 4$, $n = 16$):**
   $$\mathrm{prt}_0(\mathrm{NAND}^4) \ge 661{,}249 > 2^{19}, \qquad R_0(\mathrm{NAND}^4) \le \frac{35}{4} = 8.75,$$
   so
   $$\mathrm{PPRT}_0(\mathrm{NAND}^4) \ge \mathrm{PRT}_0(\mathrm{NAND}^4) > 9.5 > 8.75 \ge R_0(\mathrm{NAND}^4) = R_0^{\mathsf{E}}(\mathrm{NAND}^4).$$
   *(Exact LP computation additionally gives $\mathrm{prt}_0(\mathrm{NAND}^4) = 1{,}365{,}904$, $\mathrm{PRT}_0(\mathrm{NAND}^4) \approx 10.1907$, not needed for the proof.)*
4. **Asymptotic polynomial separation:** Combining (1) and (2),
   $$\mathrm{PPRT}_0(\mathrm{NAND}^d) \ge \mathrm{PRT}_0(\mathrm{NAND}^d) = \Omega\!\left(R_0(\mathrm{NAND}^d)^{\log_\alpha 2}\right),$$
   where $\log_\alpha 2 = \frac{1}{\log_2((1+\sqrt{33})/4)} \approx 1.32674 > 1$. In particular, neither $\mathrm{PRT}_0(f) \le R_0(f)$ nor $\mathrm{PRT}_0(f) = O(R_0(f))$ holds (nor the same for $\mathrm{PPRT}_0(f)$, nor for any positive constant rescaling $c \log_2 \mathrm{prt}_0(f)$).

*(Corollary for the $\varepsilon > 0$ clause of §5 L912.)* For any fixed $f$, every subcube $S \in \mathcal{S}_n$ is nonempty, so picking any $x \in S$ gives $0 \le w_{S,z} \le \sum_{S' \ni x}(w_{S',0}+w_{S',1}) = 1$; thus the primal feasible polytope $P(\varepsilon) = \{w \ge 0 : Aw \ge (1-\varepsilon)\mathbf{1},\; Bw = \mathbf{1}\}$ is a compact subset of $[0,1]^M$ and satisfies $P(\varepsilon_1) \subseteq P(\varepsilon_2)$ for $0 \le \varepsilon_1 \le \varepsilon_2$. Hence $\mathrm{prt}_\varepsilon(f)$ is nonincreasing in $\varepsilon \ge 0$, so $\lim_{\varepsilon \to 0^+} \mathrm{prt}_\varepsilon(f)$ exists and equals $\mathrm{prt}_0(f)$ (by passing to a convergent subsequence of optimal solutions as $\varepsilon \to 0^+$, whose limit lies in $P(0)$). Since $R_\varepsilon^{\mathsf{E}}(f) \le R_0(f)$ for all $\varepsilon \ge 0$, for every constant $C > 0$ there exist $d \ge 4$ and $\varepsilon > 0$ such that
$$\mathrm{PPRT}_\varepsilon(\mathrm{NAND}^d) \ge \mathrm{PRT}_\varepsilon(\mathrm{NAND}^d) > C \cdot R_\varepsilon^{\mathsf{E}}(\mathrm{NAND}^d).$$
*(Note: for a fixed constant $\varepsilon \in (0, 1/2)$, Markov's inequality in `arXiv:1504.01339v1` L905 gives $R_{\varepsilon+\eta}(f) \le \frac{1}{2\eta} R_\varepsilon^{\mathsf{E}}(f)$, so our corollary addresses the exact/small-$\varepsilon$ regime rather than separating $\mathrm{PRT}_\varepsilon$ from $R_\varepsilon^{\mathsf{E}}$ at fixed $\varepsilon = 1/3$.)*

---

## 2. Proof of (1) and (3): Explicit Tensor-Power Dual Witness

### 2.1. Exact Primal and Dual LPs

Recall `def:prt` at $\varepsilon = 0$ (`arXiv:1504.01339v1` L407–419): $\mathrm{prt}_0(f)$ is the optimal value of
$$\begin{aligned}
\min_{w_{S,z} \ge 0} &\quad \sum_{z=0}^1 \sum_{S \in \mathcal{S}_n} w_{S,z} \cdot 2^{|I_S|} \\
\text{s.t.} &\quad \sum_{S: x \in S} w_{S, f(x)} \ge 1 \qquad (\forall x \in \{0,1\}^n), \\
&\quad \sum_{S: x \in S} (w_{S,0} + w_{S,1}) = 1 \qquad (\forall x \in \{0,1\}^n),
\end{aligned}$$
where $\mathcal{S}_n$ is the set of all subcubes of $\{0,1\}^n$ and $I_S \subseteq [n]$ is the set of fixed coordinates of $S$. Subtracting the first constraint from the second yields $\sum_{S: x \in S} w_{S, 1-f(x)} \le 0$; since $w_{S,z} \ge 0$, every variable with $w_{S,z} > 0$ has $S$ monochromatic of value $z$ (i.e., $f(x) = z$ for all $x \in S$), and $\sum_{S: x \in S} w_{S, f(x)} = 1$ for all $x \in \{0,1\}^n$.

**Weak duality (monochromatic form).** For any function $y : \{0,1\}^n \to \mathbb{R}$ satisfying
$$\sum_{x \in S} y(x) \le 2^{|I_S|} \qquad \text{for every monochromatic subcube } S \in \mathcal{S}_n, \tag{$\star$}$$
and any primal-feasible $w$,
$$\sum_{x \in \{0,1\}^n} y(x) = \sum_{x \in \{0,1\}^n} y(x) \sum_{S: x \in S} w_{S, f(x)} = \sum_{z=0}^1 \sum_{\substack{S \in \mathcal{S}_n \\ S \text{ } z\text{-mono}}} w_{S,z} \sum_{x \in S} y(x) \le \sum_{z=0}^1 \sum_{S \in \mathcal{S}_n} w_{S,z} \cdot 2^{|I_S|},$$
so $\mathrm{prt}_0(f) \ge \sum_{x \in \{0,1\}^n} y(x)$.

*(Equivalently, in the exact `JK10` `arXiv:0910.4266v1` §3.1.1 dual at $\varepsilon = 0$ — which requires $\sum_{x \in f^{-1}(z) \cap S} \mu_x + \sum_{x \in S} \phi_x \le 2^{|I_S|}$ for **all** $S \in \mathcal{S}_n$ and $z \in \{0,1\}$, with $\mu_x \ge 0$ and $\phi_x \in \mathbb{R}$ — setting $\mu_x := M$ and $\phi_x := y(x) - M$ for $M := 2^n \max_x |y(x)|$ gives objective $\sum_x (\mu_x + \phi_x) = \sum_x y(x)$, matches ($\star$) on every $z$-monochromatic $S$, and on every non-$z$-monochromatic $S$ satisfies $\sum_{x \in S} y(x) - M |S \setminus f^{-1}(z)| \le |S|\max_x |y(x)| - M \le 0 \le 2^{|I_S|}$.)*

### 2.2. Base Function $z_1$ and Tensor Power $z_d$

Define $z_1 : \{0,1\}^2 \to \mathbb{Z}$ by
$$z_1(0,0) = -3, \qquad z_1(0,1) = 4, \qquad z_1(1,0) = 4, \qquad z_1(1,1) = -4.$$

**Claim 1.** For every subcube $S \in \mathcal{S}_2$, $\left|\sum_{u \in S} z_1(u)\right| \le 2^{|I_S|}$.

*Proof.* All 9 subcubes of $\{0,1\}^2$:
- Singletons ($|I_S| = 2$, $2^{|I_S|} = 4$): $|-3|=3$, $|4|=4$, $|4|=4$, $|-4|=4$.
- Edges ($|I_S| = 1$, $2^{|I_S|} = 2$): $0^*: |-3+4|=1$; $1^*: |4-4|=0$; $*0: |-3+4|=1$; $*1: |4-4|=0$.
- Full cube ($|I_S| = 0$, $2^{|I_S|} = 1$): $**: |-3+4+4-4| = |1| = 1$. $\square$

For every $d \ge 1$ ($n = 2^d$), define $z_d : \{0,1\}^n \to \mathbb{Z}$ by
$$z_d(x_1, \dots, x_n) := \prod_{j=1}^{2^{d-1}} z_1(x_{2j-1}, x_{2j}),$$
so that $z_d(x_L, x_R) = z_{d-1}(x_L)\, z_{d-1}(x_R)$ for all $d \ge 2$, and define
$$y_d(x) := (-1)^{\mathrm{NAND}^d(x)}\, z_d(x).$$

**Claim 2 (Dual feasibility).** For every $d \ge 1$, $y_d$ satisfies ($\star$) for $\mathrm{NAND}^d$. (Hence also $(\mu, \phi)$ with $M = 4^n$ is feasible in the `JK10` dual, since $|z_d(x)| \le 4^{n/2} = 2^n$.)

*Proof.* Let $S \in \mathcal{S}_n$ be a monochromatic subcube of $\mathrm{NAND}^d$ with constant value $v \in \{0,1\}$. Write $S = S_1 \times S_2 \times \dots \times S_{2^{d-1}}$ where each $S_j \in \mathcal{S}_2$ is the restriction of $S$ to coordinates $(2j-1, 2j)$, so $|I_S| = \sum_{j=1}^{2^{d-1}} |I_{S_j}|$. By Claim 1,
$$\sum_{x \in S} y_d(x) = (-1)^v \sum_{x \in S} z_d(x) \le \left|\sum_{x \in S} z_d(x)\right| = \prod_{j=1}^{2^{d-1}} \left|\sum_{u \in S_j} z_1(u)\right| \le \prod_{j=1}^{2^{d-1}} 2^{|I_{S_j}|} = 2^{|I_S|}. \quad \square$$

### 2.3. Exact Recurrence for the Objective Value

For $d \ge 1$ and $v \in \{0,1\}$, let $s_v(d) := \sum_{x : \mathrm{NAND}^d(x) = v} z_d(x)$.

1. **Total sum:** For every $d \ge 1$,
   $$s_0(d) + s_1(d) = \sum_{x \in \{0,1\}^{2^d}} z_d(x) = \left(\sum_{u \in \{0,1\}^2} z_1(u)\right)^{2^{d-1}} = 1^{2^{d-1}} = 1.$$
2. **Recurrence ($d \ge 2$):** Since $\mathrm{NAND}^d(x_L, x_R) = 0 \iff \mathrm{NAND}^{d-1}(x_L) = 1$ and $\mathrm{NAND}^{d-1}(x_R) = 1$,
   $$s_0(d) = \sum_{\substack{\mathrm{NAND}^{d-1}(x_L)=1 \\ \mathrm{NAND}^{d-1}(x_R)=1}} z_{d-1}(x_L)\,z_{d-1}(x_R) = s_1(d-1)^2, \qquad s_1(d) = 1 - s_0(d).$$
3. **Initial values:**
   - $d = 1$: $s_0(1) = z_1(1,1) = -4$, $s_1(1) = z_1(0,0) + z_1(0,1) + z_1(1,0) = 5$.
   - $d = 2$: $s_0(2) = 5^2 = 25$, $s_1(2) = 1 - 25 = -24$.
   - $d = 3$: $s_0(3) = (-24)^2 = 576$, $s_1(3) = 1 - 576 = -575$.
   - $d = 4$: $s_0(4) = (-575)^2 = 330{,}625$, $s_1(4) = 1 - 330{,}625 = -330{,}624$.
4. **Inductive lower bound ($d \ge 2$):** We prove $s_0(d) \ge 23^{2^{d-2}} + 2$ for all $d \ge 2$.
   - Base $d = 2$: $s_0(2) = 25 = 23^1 + 2$.
   - Step ($d \ge 2 \implies d+1$): $s_1(d) = 1 - s_0(d)$, so $s_0(d+1) = (s_0(d) - 1)^2 \ge (23^{2^{d-2}} + 1)^2 = 23^{2^{d-1}} + 2 \cdot 23^{2^{d-2}} + 1 > 23^{2^{d-1}} + 2$.
   (The same induction gives $s_0(d) \ge 2^{2^d} + 2$ since $s_0(2) = 25 \ge 16 + 2$ and $(2^{2^d} + 1)^2 > 2^{2^{d+1}} + 2$.)

5. **Conclusion for (1) and (3):** For every $d \ge 2$ ($n = 2^d$), by weak duality and Claim 2,
   $$\mathrm{prt}_0(\mathrm{NAND}^d) \ge \sum_{x \in \{0,1\}^n} y_d(x) = s_0(d) - s_1(d) = 2s_0(d) - 1 \ge 2 \cdot 23^{n/4} + 3 > 2^{n+1} + 3.$$
   Taking $\frac{1}{2}\log_2(\cdot)$ gives $\mathrm{PRT}_0(\mathrm{NAND}^d) > \frac{\log_2 23}{8}\, n + \frac{1}{2} > \frac{n+1}{2}$ (since $23 > 16 \implies \log_2 23 > 4$).
   At $d = 4$ ($n = 16$), $\mathrm{prt}_0(\mathrm{NAND}^4) \ge 2 \cdot 330{,}625 - 1 = 661{,}249 > 524{,}288 = 2^{19}$, so $\mathrm{PRT}_0(\mathrm{NAND}^4) > 19/2 = 9.5$.
   By `arXiv:1504.01339v1` §2.2 Proposition (L437–440), $\mathrm{PPRT}_0(f) \ge \mathrm{PRT}_0(f)$ for all $f$ and all $\varepsilon \ge 0$. $\square$

---

## 3. Proof of (2) and (3): Zero-Error Randomized Algorithm (Snir 1985)

Define a zero-error randomized decision tree $A_d$ computing $\mathrm{NAND}^d$ inductively:
- For $d = 0$: query $x_1$ and output $x_1$ (cost $1$).
- For $d \ge 1$: writing $(x_0, x_1) = (x_L, x_R)$, pick $i \in \{0, 1\}$ uniformly at random (independent of all other coin flips) and run $A_{d-1}$ on $x_i$. If it outputs $0$, output $1$ and halt; otherwise run $A_{d-1}$ on $x_{1-i}$ (using fresh independent coin flips) and output the negation of its answer.

Since $A_d$ makes at most $2^d - 1$ independent fair coin flips, it is a finite probability distribution over deterministic decision trees computing $\mathrm{NAND}^d$ with zero error. Let $c_v(d) := \max_{x : \mathrm{NAND}^d(x)=v} \mathbb{E}[C(A_d, x)]$. Then $c_0(0) = c_1(0) = 1$, and for $d \ge 1$ (by linearity of expectation and independence of the coin flips across subtrees):
- If $\mathrm{NAND}^d(x) = 0$, then $\mathrm{NAND}^{d-1}(x_L) = \mathrm{NAND}^{d-1}(x_R) = 1$, so both subtrees are always evaluated:
  $$c_0(d) \le 2\, c_1(d-1).$$
- If $\mathrm{NAND}^d(x) = 1$, then either both subtrees evaluate to $0$ (expected cost $\le c_0(d-1)$) or exactly one evaluates to $0$ and the other to $1$ (with probability $1/2$ the $0$-subtree is evaluated first at cost $\le c_0(d-1)$, and with probability $1/2$ the $1$-subtree is evaluated first followed by the $0$-subtree at cost $\le c_1(d-1) + c_0(d-1)$):
  $$c_1(d) \le \max\!\left\{c_0(d-1),\; c_0(d-1) + \tfrac{1}{2}c_1(d-1)\right\} = c_0(d-1) + \tfrac{1}{2}c_1(d-1).$$

Evaluating this recurrence directly gives:
| $d$ | $n = 2^d$ | $c_0(d)$ upper | $c_1(d)$ upper | $R_0(\mathrm{NAND}^d) \le$ |
|---:|---:|---:|---:|---:|
| $0$ | $1$ | $1$ | $1$ | $1$ |
| $1$ | $2$ | $2$ | $3/2$ | $2$ |
| $2$ | $4$ | $3$ | $11/4$ | $3$ |
| $3$ | $8$ | $11/2$ | $35/8$ | $11/2 = 5.5$ |
| $4$ | $16$ | $35/4$ | $123/16$ | $35/4 = 8.75$ |

For all $d \ge 0$, let $\alpha = \frac{1+\sqrt{33}}{4}$ (so $2\alpha^2 - \alpha - 4 = 0$, i.e., $1 + \frac{\alpha}{4} = \frac{\alpha^2}{2}$, and $\frac{3}{2} < \alpha < 2$). We verify by induction that
$$c_0(d) \le \frac{2}{\alpha}\,\alpha^d, \qquad c_1(d) \le \alpha^d.$$
- Base $d = 0$: $c_0(0) = 1 < \frac{2}{\alpha}$ (since $\alpha < 2$) and $c_1(0) = 1 = \alpha^0$.
- Step ($d \ge 0 \implies d+1$):
  $$c_0(d+1) \le 2 c_1(d) \le 2\alpha^d = \frac{2}{\alpha}\,\alpha^{d+1},$$
  $$c_1(d+1) \le c_0(d) + \tfrac{1}{2}c_1(d) \le \left(\frac{2}{\alpha} + \frac{1}{2}\right)\alpha^d = \frac{4 + \alpha}{2\alpha}\,\alpha^d = \frac{2\alpha^2}{2\alpha}\,\alpha^d = \alpha^{d+1}.$$
Since $\alpha < 2$, $\alpha^d < 2\alpha^{d-1}$ for all $d \ge 1$, so
$$R_0^{\mathsf{E}}(\mathrm{NAND}^d) = R_0(\mathrm{NAND}^d) \le \max(c_0(d), c_1(d)) \le 2\alpha^{d-1} = \frac{2}{\alpha}\, n^{\log_2 \alpha}.$$
Finally, since $\mathrm{PRT}_0(\mathrm{NAND}^d) > \frac{n+1}{2} = \Omega(n)$ and $R_0(\mathrm{NAND}^d) \le \frac{2}{\alpha} n^{\log_2 \alpha}$, we have $n \ge (\frac{\alpha}{2} R_0(\mathrm{NAND}^d))^{\log_\alpha 2}$, establishing (4). $\square$

---

## 4. Exact Verification

Run `.venv/bin/python targets/krs-1504.01339-prt0-vs-r0/verify.py` (strictly zero-float integer and `Fraction` arithmetic):
1. Exhaustively verifies Claim 1 on all $3^2 = 9$ subcubes of $\{0,1\}^2$.
2. Exhaustively verifies Claim 2 (both monochromatic condition ($\star$) and full `JK10` dual $(\mu, \phi)$ on **all** $3^n \times 2$ pairs $(S, z)$) and the exact sum $s_0(d) - s_1(d)$ on $\mathrm{NAND}^d$ for $d = 1, 2, 3$ ($3^8 = 6{,}561$ subcubes at $d = 3$).
3. Verifies the exact Snir algorithm distribution and expected query cost on **all** $2^n$ inputs for $d = 0, 1, 2, 3$ (exact `Fraction` recurrence verification for $d = 0..10$).
4. Verifies exact integer bounds $s_0(d) \ge 23^{2^{d-2}} + 2$, $s_0(d) \ge 2^{2^d} + 2$, $661{,}249 > 2^{19} > 4^{35/4}$ ($d = 4$), and $\mathrm{prt}_0(\mathrm{NAND}^d) > 4^{c_0(d)}$ for all $d = 4..10$ (plus exact rational check of $2\alpha^2 - \alpha - 4$ via $\mathbb{Q}(\sqrt{33})$ integer arithmetic, proving $\frac{1686}{1000} < \alpha < \frac{1687}{1000}$ and $\alpha < \frac{7}{4}$).
5. Verifies exact `Fraction` primal/dual agreement on $\mathrm{NAND}^1$ ($\mathrm{prt}_0 = 10$) and $\mathrm{NAND}^2$ ($\mathrm{prt}_0 = 64$) to confirm exact LP normalization against `def:prt`.
