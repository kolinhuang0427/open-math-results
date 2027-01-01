# NP-Hardness of $1 \| \sum w_j C_j^\beta$ for Every Fixed Rational $\beta \in (0, 1)$

## Theorem

**Theorem 1.** *For every fixed rational number $\beta = r/q \in (0, 1)$ (with integers $0 < r < q$), the single-machine scheduling problem $1 \| \sum w_j C_j^\beta$ (given positive integer processing times $p_j$, positive integer weights $w_j$, and a rational threshold $\theta$, decide whether there exists a non-preemptive schedule without idle time satisfying $\sum_j w_j C_j(\pi)^\beta \le \theta$) is $\mathsf{NP}$-hard (by a deterministic polynomial-time reduction from `Partition`).*

*(Scope note: We prove ordinary $\mathsf{NP}$-hardness — not $\mathsf{NP}$-completeness, because for general rational $\beta = r/q$ the membership of $\sum_j w_j C_j^{r/q} \le \theta$ in $\mathsf{NP}$ is subject to the Sum-of-$q$-th-Roots problem — for the entire **concave rational regime** $\beta \in (0, 1) \cap \mathbb{Q}$, including speed-scaling $\beta \in [1/2, 2/3]$ and $\beta = 1/2$, $\sum w_j \sqrt{C_j}$. Minimization for fixed $\beta > 1$ [e.g., $\beta = 2$], irrational $\beta \in (0, 1)$, strong $\mathsf{NP}$-hardness, and maximization for $\beta < 0$ or $\beta > 1$ are **not** claimed or settled here.)*

**Attribution.** The quadratic `Partition` gadget (Lemma 1) and the three exact sum/moment identities (Lemma 2) are adapted directly from Tobias Harks, *"NP-Completeness of the Airplane Refueling Problem"*, `arXiv:2612.10978v1` (December 2026), Sections 3.1–3.2 (where they were applied to the reciprocal case $\beta = -1$, maximization).

---

## 1. Quadratic `Partition` Gadget and Moment Identities

Let $e_1, \dots, e_n$ ($n \ge 1$) be an instance of `Partition` consisting of positive integers with even total sum $\sum_{i=1}^n e_i = 2B$ (doubling all inputs reduces general `Partition` to this case; note $B \ge 1$). Define the job set $J = \{0, 1, \dots, n\}$ with processing times $p_0 = L$ and $p_i = e_i$ ($i = 1, \dots, n$), where
$$\sigma := \sum_{i=1}^n e_i^2, \qquad L := 2B\sigma + 1, \qquad W := L + 2B = \sum_{j \in J} p_j.$$
Since $n \ge 1$ and $\sum_{i=1}^n e_i = 2B \ge 2$, we have $\sigma \ge 2$, $L \ge 5$, and $W \ge 7 \ge 5$. Define midpoint targets $t_j := \frac{W - p_j}{2}$ for $j \in J$ (so $t_0 = B$ and $0 < t_j < W$). For any permutation $\pi$ of $J$, let $s_j(\pi)$ be the start time of job $j$ (when processing starts at $0$ without idle time) and $z_j(\pi) := s_j(\pi) + p_j$ its completion time. Set
$$R(\pi) := \sum_{j \in J} p_j^2 (s_j(\pi) - t_j)^2, \qquad K := \frac{\sigma W^2}{4}.$$
Call $\pi$ *balanced* if $s_0(\pi) = B$ (equivalently, the items preceding job $0$ form a solution to `Partition`), and *unbalanced* otherwise.

**Lemma 1 (Uniform gap; Harks `2612.10978v1`, Lemma 3.1).** *Every balanced order $\pi$ satisfies $R(\pi) \le K$, and every unbalanced order $\pi$ satisfies $R(\pi) \ge K + L$.*

*Proof.* If $\pi$ is balanced, job $0$ contributes $0$, and every item $i \in [n]$ satisfies $0 \le s_i(\pi) \le W - e_i$, so $|s_i(\pi) - t_i| \le (W - e_i)/2 < W/2$, giving $R(\pi) \le \sigma W^2/4 = K$. If $\pi$ is unbalanced, integrality gives $|s_0(\pi) - B| \ge 1$, so job $0$ contributes at least $L^2$. Every item $i$ has its midpoint $s_i(\pi) + e_i/2$ either in $[0, 2B]$ (if before $0$) or in $[L, W]$ (if after $0$), hence $|s_i(\pi) - t_i| = |s_i(\pi) + e_i/2 - W/2| \ge L/2 - B = B(\sigma - 1) + 1/2 > 0$. Thus $R(\pi) \ge L^2 + \sigma(L/2 - B)^2 = K + L^2 - 2LB\sigma = K + L$. $\square$

Define the order-independent constants
$$I_1 := \frac{W^2 - \sum_{j \in J} p_j^2}{2}, \qquad I_2 := \frac{W^3 - \sum_{j \in J} p_j^3}{3}, \qquad I_3 := \frac{W^4 - \sum_{j \in J} p_j^4}{4}.$$

**Lemma 2 (Moment identities; Harks `2612.10978v1`, Lemma 3.2).** *For every order $\pi$ of $J$,*
$$\sum_{j \in J} p_j s_j(\pi) = I_1, \qquad \sum_{j \in J} p_j s_j(\pi) z_j(\pi) = I_2, \qquad \sum_{j \in J} p_j s_j(\pi) z_j(\pi)^2 = I_3 + \frac{1}{2} \sum_{j \in J} p_j^2 s_j(\pi)^2.$$

*Proof.* The first counts each unordered pair $\{j, k\}$ once. The second and third follow from partitioning $[0, W]$ into the intervals $[s_j, s_j + p_j]$ and integrating $\xi^2$ and $\xi^3$, respectively:
$$\frac{W^3}{3} = \sum_j \left(p_j s_j^2 + p_j^2 s_j + \frac{p_j^3}{3}\right), \qquad \frac{W^4}{4} = \sum_j \left(p_j s_j^3 + \frac{3}{2} p_j^2 s_j^2 + p_j^3 s_j + \frac{p_j^4}{4}\right),$$
noting $p_j s_j z_j = p_j s_j^2 + p_j^2 s_j$ and $p_j s_j z_j^2 = p_j s_j^3 + 2 p_j^2 s_j^2 + p_j^3 s_j$. $\square$

---

## 2. Cubic Taylor Shift for $\beta \in (0, 1) \cap \mathbb{Q}$

Fix rational $\beta = r/q \in (0, 1)$. Set $c_\beta := \frac{\beta(1-\beta)}{4} > 0$, and choose the integer offset
$$Z := 16 W^5.$$
(In particular, for every $j \in J$ and every order $\pi$, $x_j := z_j(\pi)/Z$ satisfies $0 < x_j \le W/Z = \frac{1}{16 W^4} \le \frac{1}{2}$.)

For each $j \in J$, define
$$\alpha_j := -\frac{1-\beta}{2} p_j \left(t_j + \frac{1+\beta}{3} p_j\right), \qquad w_j := p_j \left(1 + \frac{1-\beta}{2Z} p_j + \frac{\alpha_j}{Z^2}\right).$$

**Positivity and size bounds.** Since $t_j = \frac{W - p_j}{2}$ and $\beta \in (0, 1)$,
$$0 < t_j + \frac{1+\beta}{3} p_j = \frac{W}{2} + \frac{2\beta - 1}{6} p_j < \frac{W}{2} + \frac{1}{6} W = \frac{2}{3} W < W < Z.$$
Hence
$$|\alpha_j| < \frac{1}{2} p_j W, \qquad p_j < w_j < p_j \left(1 + \frac{W}{2Z}\right) < 2 p_j.$$

Consider the shifted objective $F(\pi) := \sum_{j \in J} w_j (Z + z_j(\pi))^\beta$. By Taylor's theorem with Lagrange remainder, for every $x \in [0, 1]$,
$$(1 + x)^\beta = 1 + \beta x + \frac{\beta(\beta-1)}{2} x^2 + \frac{\beta(\beta-1)(\beta-2)}{6} x^3 + \rho(x),$$
where $\rho(x) = \frac{\beta(\beta-1)(\beta-2)(\beta-3)}{24} (1 + \xi)^{\beta - 4} x^4$ for some $\xi \in [0, x]$. Because $\beta \in (0, 1)$, the product $\beta(\beta-1)(\beta-2)(\beta-3) = -\beta(1-\beta)(2-\beta)(3-\beta)$ is negative, $(1+\xi)^{\beta-4} \le 1$, and $(2-\beta)(3-\beta) < 6$, so
$$-\frac{\beta(1-\beta)}{4} x^4 = -c_\beta x^4 \le \rho(x) \le 0.$$

Expanding $F(\pi)/Z^\beta = \sum_{j \in J} w_j (1 + x_j)^\beta$ by powers of $Z^{-1}$ and applying Lemma 2 (with $z_j = s_j + p_j$):

1. **$Z^0$ term:** $C_0 := \sum_j p_j = W$ (order-independent).
2. **$Z^{-1}$ term:** $\sum_j \left(\beta p_j z_j + \frac{1-\beta}{2} p_j^2\right) = \beta I_1 + \frac{1+\beta}{2} \sum_j p_j^2 =: C_1$ (order-independent).
3. **$Z^{-2}$ term:**
   $$\frac{\beta(\beta-1)}{2} \sum_j p_j z_j^2 + \frac{\beta(1-\beta)}{2} \sum_j p_j^2 z_j + \sum_j p_j \alpha_j = -\frac{\beta(1-\beta)}{2} \sum_j p_j s_j z_j + \sum_j p_j \alpha_j = -\frac{\beta(1-\beta)}{2} I_2 + \sum_j p_j \alpha_j =: C_2$$
   (order-independent, since $z_j^2 - p_j z_j = s_j z_j$).
4. **$Z^{-3}$ term:**
   $$\frac{\beta(\beta-1)(\beta-2)}{6} \sum_j p_j z_j^3 + \frac{\beta(\beta-1)}{2}\frac{1-\beta}{2} \sum_j p_j^2 z_j^2 + \beta \sum_j p_j \alpha_j z_j.$$
   Writing $\frac{\beta(\beta-1)(\beta-2)}{6} = \frac{2(2-\beta)}{3} c_\beta$ and $\frac{\beta(\beta-1)(1-\beta)}{4} = -(1-\beta) c_\beta$, and substituting from Lemma 2:
   $$\sum_j p_j z_j^3 = \sum_j p_j s_j z_j^2 + \sum_j p_j^2 z_j^2 = I_3 + \frac{3}{2}\sum_j p_j^2 s_j^2 + 2\sum_j p_j^3 s_j + \sum_j p_j^4,$$
   $$\sum_j p_j^2 z_j^2 = \sum_j p_j^2 s_j^2 + 2\sum_j p_j^3 s_j + \sum_j p_j^4.$$
   Combining the first two sums gives $c_\beta$ times:
   - $\left(\frac{2(2-\beta)}{3}\cdot\frac{3}{2} - (1-\beta)\right) \sum_j p_j^2 s_j^2 = \big((2-\beta) - (1-\beta)\big) \sum_j p_j^2 s_j^2 = +\sum_j p_j^2 s_j^2$,
   - $\left(\frac{4(2-\beta)}{3} - 2(1-\beta)\right) \sum_j p_j^3 s_j = \frac{2(1+\beta)}{3} \sum_j p_j^3 s_j$,
   - $\frac{2(2-\beta)}{3} I_3 + \frac{1+\beta}{3} \sum_j p_j^4$ (order-independent).

   Adding $\beta \sum_j p_j \alpha_j z_j = \beta \sum_j p_j \alpha_j s_j + \beta \sum_j p_j^2 \alpha_j$, our choice of $\alpha_j$ satisfies
   $$\beta p_j \alpha_j + \frac{2(1+\beta)}{3} c_\beta p_j^3 = -2 c_\beta p_j^2 t_j$$
   (since $c_\beta / \beta = (1-\beta)/4$), so the $Z^{-3}$ coefficient equals **$C_3 + c_\beta R(\pi)$**, where
   $$C_3 := c_\beta\left(\frac{2(2-\beta)}{3} I_3 + \frac{1+\beta}{3}\sum_j p_j^4 - \sum_j p_j^2 t_j^2\right) + \beta \sum_j p_j^2 \alpha_j$$
   is order-independent.

5. **Remainder bound.** Set $C_{\mathrm{tot}} := C_0 + C_1/Z + C_2/Z^2 + C_3/Z^3$ and $E(\pi) := F(\pi)/Z^\beta - C_{\mathrm{tot}} - c_\beta R(\pi)/Z^3$. The remaining terms sum, over $j \in J$,
   - $p_j \rho(x_j)$, bounded in magnitude by $c_\beta p_j x_j^4 \le c_\beta p_j W^4/Z^4$;
   - $\frac{1-\beta}{2Z} p_j^2 \left(\frac{2(2-\beta)}{3} c_\beta x_j^3 + \rho(x_j)\right)$: since $0 < \frac{2(2-\beta)}{3} < \frac{4}{3}$ and $|\rho(x_j)| \le c_\beta x_j^4 \le c_\beta x_j^3$ (as $x_j \le 1/2$), the parenthesis has magnitude at most $\frac{7}{3} c_\beta x_j^3 < 3 c_\beta x_j^3$, giving at most $\frac{3}{2} c_\beta p_j^2 W^3/Z^4 \le \frac{3}{2} c_\beta p_j W^4/Z^4$;
   - $\frac{\alpha_j}{Z^2} p_j \left(-2 c_\beta x_j^2 + \frac{2(2-\beta)}{3} c_\beta x_j^3 + \rho(x_j)\right)$: for $x_j \le 1/2$, the parenthesis has magnitude at most $c_\beta (2 + \frac{2}{3} + \frac{1}{4}) x_j^2 = \frac{35}{12} c_\beta x_j^2 < 3 c_\beta x_j^2$, and $|\alpha_j| < \frac{1}{2} p_j W$, giving at most $\frac{3}{2} c_\beta p_j^2 W^3/Z^4 \le \frac{3}{2} c_\beta p_j W^4/Z^4$.

   Summing over $j \in J$ ($\sum_j p_j = W$) yields
   $$|E(\pi)| \le \left(1 + \frac{3}{2} + \frac{3}{2}\right) c_\beta \frac{W^5}{Z^4} = \frac{4 c_\beta W^5}{Z^4} = \frac{c_\beta}{4 Z^3}$$
   by $Z = 16 W^5$.

By Lemma 1 and $L \ge 1$:
- If $\pi$ is balanced, $\frac{F(\pi)}{Z^\beta} \le C_{\mathrm{tot}} + \frac{c_\beta(K + 1/4)}{Z^3}$.
- If $\pi$ is unbalanced, $\frac{F(\pi)}{Z^\beta} \ge C_{\mathrm{tot}} + \frac{c_\beta(K + L - 1/4)}{Z^3} \ge C_{\mathrm{tot}} + \frac{c_\beta(K + 3/4)}{Z^3}$.

---

## 3. Integer Weights, Auxiliary Job, and Rational Threshold

1. **Integer weights.** Set $D_w := 6 q^2 Z^2$ and $\tilde{w}_j := D_w w_j$ for $j \in J$. Since $D_w \cdot \frac{1-\beta}{2Z} = 3 q(q-r) Z \in \mathbb{Z}$, $D_w \cdot \frac{1-\beta}{2Z^2} \cdot \frac{1+\beta}{3} = (q-r)(q+r) \in \mathbb{Z}$, and the remaining term in $\tilde{w}_j$ is $-3 q(q-r) \cdot \frac{p_j^2 (W - p_j)}{2}$, notice that $W = L + 2B = 2B(\sigma + 1) + 1$ is always odd, so $p_j(W - p_j)$ is always even and hence $\frac{p_j^2 (W - p_j)}{2} \in \mathbb{Z}$. Thus every $\tilde{w}_j$ is a positive integer with $D_w p_j < \tilde{w}_j < 2 D_w p_j$.

2. **Bounds on $A_0$.** For any order $\pi$, $\frac{F(\pi)}{Z^\beta} < 2W (1 + W/Z)^\beta \le 2W(1 + 1/2) = 3W$, $|E(\pi)| \le \frac{c_\beta}{4 Z^3} < \frac{1}{4}$, and $\frac{c_\beta(K + 1/2)}{Z^3} \le \frac{W^3}{16 Z^3} + \frac{1}{8 Z^3} < \frac{1}{4}$ (since $W > 2B\sigma \ge 2\sigma \implies K = \sigma W^2/4 < W^3/8$), so
   $$A_0 := C_{\mathrm{tot}} + \frac{c_\beta(K + 1/2)}{Z^3} = \frac{F(\pi)}{Z^\beta} + \frac{c_\beta(K + 1/2 - R(\pi))}{Z^3} - E(\pi) < 4W.$$
   Moreover, $A_0 > 0$ holds unconditionally for every instance: for any order $\pi$, $\frac{F(\pi)}{Z^\beta} > W$, $R(\pi) \le \sum_{j \in J} p_j^2 W^2 \le W^4$ (giving $\frac{c_\beta R(\pi)}{Z^3} \le \frac{W^4}{16 Z^3} < \frac{1}{4}$), and $|E(\pi)| \le \frac{c_\beta}{4 Z^3} < \frac{1}{4}$, so $A_0 > \frac{F(\pi)}{Z^\beta} - \frac{c_\beta R(\pi)}{Z^3} - |E(\pi)| > W - \frac{1}{2} > 0$. Set $A := \tilde{w}_a + D_w A_0 > 0$.

3. **Auxiliary job.** Add one job $a$ with processing time $p_a := Z$ and positive integer weight
   $$\tilde{w}_a := \left\lceil \frac{8 q D_w W Z}{r} \right\rceil + 1.$$
   In any schedule of $J \cup \{a\}$ starting job $a$ at $s_a \ge 1$ (since all processing times are positive integers), Taylor's theorem gives $(1 + 1/Z)^\beta \ge 1 + \frac{\beta}{Z} - \frac{\beta(1-\beta)}{2 Z^2} \ge 1 + \frac{\beta}{2Z}$ (as $1/Z < 1/2$), so the contribution of job $a$ alone exceeds
   $$\tilde{w}_a (Z + 1)^\beta \ge \tilde{w}_a Z^\beta + \tilde{w}_a Z^\beta \frac{\beta}{2Z} > \tilde{w}_a Z^\beta + 4 D_w W Z^\beta > Z^\beta (\tilde{w}_a + D_w A_0) = Z^\beta A.$$
   On the other hand, if job $a$ runs first ($s_a = 0$), the remaining jobs $J$ are scheduled starting at $Z$, giving total cost exactly $\tilde{w}_a Z^\beta + D_w F(\pi)$:
   - If $\pi$ is balanced: $\tilde{w}_a Z^\beta + D_w F(\pi) \le Z^\beta \left(A - \frac{D_w c_\beta}{4 Z^3}\right)$.
   - If $\pi$ is unbalanced: $\tilde{w}_a Z^\beta + D_w F(\pi) \ge Z^\beta \left(A + \frac{D_w c_\beta}{4 Z^3}\right)$.

4. **Polynomial-size rational threshold.** Choose the smallest integer $s \ge 2$ such that
   $$2^s > \frac{4 Z^3 (\tilde{w}_a + 4 D_w W)}{D_w c_\beta}.$$
   By integer binary search, find the largest integer $M$ with $M^q \le Z^r \cdot 2^{q s}$, and set $u := M / 2^s \in \mathbb{Q}$. Then $1 \le u \le Z^\beta < u + 2^{-s}$. Define the exact rational threshold
   $$\theta := (u + 2^{-s}) \cdot A \in \mathbb{Q}.$$
   - **YES instance** (some balanced $\pi$ exists; schedule $(a, \pi)$): since $A > 0$,
     $$\text{cost} \le Z^\beta \left(A - \frac{D_w c_\beta}{4 Z^3}\right) < Z^\beta A < (u + 2^{-s}) A = \theta.$$
   - **NO instance** (every schedule either puts $s_a \ge 1$ or has $s_a = 0$ with unbalanced $\pi$):
     - If $s_a \ge 1$: from step 2, $A_0 < 3W + \frac{1}{2} < 4W - \frac{1}{2}$ (as $W \ge 7 \ge 5$), while $\frac{c_\beta}{4 Z^3} < \frac{1}{16 Z^3} < \frac{1}{2}$, so $4 D_w W > D_w A_0 + \frac{D_w c_\beta}{4 Z^3}$. Hence $\text{cost} > \tilde{w}_a Z^\beta + 4 D_w W Z^\beta > Z^\beta \left(A + \frac{D_w c_\beta}{4 Z^3}\right)$.
     - Therefore, in every NO schedule,
       $$\text{cost} \ge Z^\beta \left(A + \frac{D_w c_\beta}{4 Z^3}\right) \ge u \left(A + \frac{D_w c_\beta}{4 Z^3}\right) = (u + 2^{-s}) A + \left(\frac{u D_w c_\beta}{4 Z^3} - 2^{-s} A\right) > \theta,$$
       because $u \ge 1$, $A < \tilde{w}_a + 4 D_w W$, and $2^{-s} (\tilde{w}_a + 4 D_w W) < \frac{D_w c_\beta}{4 Z^3}$.

5. **Polynomial time.** For fixed $\beta = r/q$, since $\sigma = \sum_{i=1}^n e_i^2 \le (2B)^2 = 4B^2$, we have $W = O(B^3)$, $Z = 16 W^5 = O(B^{15})$, $D_w = O(Z^2) = O(B^{30})$, $\tilde{w}_j, \tilde{w}_a = \operatorname{poly}(W) = \operatorname{poly}(B)$, and $s = O(\log W) = O(\log B)$. Thus all $n + 2$ jobs and the rational threshold $\theta$ have $O(\log B)$ bits per number (polynomial in the binary encoding length of `Partition`) and are computed in deterministic polynomial time. (Because the reduction is from ordinary `Partition`, this establishes ordinary $\mathsf{NP}$-hardness.) $\square$

---

## Remaining Open Problems (Not Claimed Here)

The convex minimization regime $\beta > 1$ (including $\beta = 2$), irrational exponents $\beta \in (0, 1)$, strong $\mathsf{NP}$-hardness, $\mathsf{NP}$-membership (Sum-of-$q$-th-Roots barrier), and maximization variants ($\beta < 0$ or $\beta > 1$) are outside the scope of Theorem 1 and are not claimed here.

---

## Verification

[verify.py](verify.py) runs strictly exact integer and `Fraction` arithmetic (zero floats, zero `/` or `//` operators, `AST_BAD: []`) under `.venv/bin/python -u -B -W error targets/bansal-1304.6188-power-cost-concave/verify.py`:
- **TEST 1:** Verifies all three moment identities, the exact $Z^{-3}$ coefficient identity $C_3 + c_\beta R(\pi)$, and the uniform gap Lemma 1 across all permutations for multiple `Partition` instances and $\beta \in \{1/2, 2/5\}$.
- **TEST 2:** Verifies exact integer $q$-th root interval separation against the constructed rational threshold $\theta$ across 12 $(\beta, e)$ pairs ($\beta \in \{1/2, 1/3, 2/3, 3/4, 1/5, 4/5\}$, YES and NO `Partition` instances), including every schedule where the auxiliary job $a$ is not first.
- **TEST 3:** Verifies the Lagrange remainder bound $-c_\beta x^4 \le \rho(x) \le 0$ and the auxiliary job bound $(1+x)^\beta \ge 1 + \frac{\beta}{2} x$ via exact interval arithmetic.
