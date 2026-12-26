# Counterexample: Collective vs. Individual Undominance for Continuous Groves Mechanisms

## 1. Setup (Matching Guo–Markakis–Apt–Conitzer, *JAIR* **46**, 2013)

Per Section 2.1, Section 3.1, and Footnote 9 (pp. 132–137), a Groves mechanism for $n \ge 2$ agents with outcome set $D$, type sets $\Theta_i$, and initial utility functions $v_i : D \times \Theta_i \to \mathbb{R}$ (with $D, \Theta_i$ compact and $v_i, f$ continuous when $D$ is infinite) selects an efficient outcome
$$f(\theta) \in \arg\max_{d \in D} \sum_{i=1}^n v_i(d, \theta_i)$$
and charges payments $t_i(\theta) = \mathrm{VCG}_i(\theta) - r_i(\theta_{-i})$, where
$$\mathrm{VCG}_i(\theta) = \max_{d \in D} \sum_{j \neq i} v_j(d, \theta_j) - \sum_{j \neq i} v_j(f(\theta), \theta_j)$$
and $r = (r_1, \dots, r_n)$ is a *redistribution function* with $r_i : \Theta_{-i} \to \mathbb{R}$ (not restricted in sign). The mechanism $r$ is *non-deficit* iff $\sum_{i=1}^n t_i(\theta) \ge 0$, i.e., $\sum_{i=1}^n r_i(\theta_{-i}) \le \sum_{i=1}^n \mathrm{VCG}_i(\theta)$, for all $\theta \in \Theta = \Theta_1 \times \dots \times \Theta_n$.

By Definitions 3.1 and 3.2 (p. 137), among non-deficit Groves mechanisms:
- $r'$ *individually dominates* $r$ iff $r'_i(\theta_{-i}) \ge r_i(\theta_{-i})$ for all $i, \theta_{-i}$, with strict inequality for some $i, \theta_{-i}$.
- $r'$ *collectively dominates* $r$ iff $\sum_{i=1}^n r'_i(\theta_{-i}) \ge \sum_{i=1}^n r_i(\theta_{-i})$ for all $\theta \in \Theta$, with strict inequality for some $\theta \in \Theta$.

A non-deficit Groves mechanism is *individually* (resp. *collectively*) *undominated* if no non-deficit Groves mechanism individually (resp. collectively) dominates it.

Recall also that a valuation domain $\mathcal{V}_i = \{v_i(\cdot, \theta_i) : \theta_i \in \Theta_i\} \subseteq \mathbb{R}^D$ is *smoothly connected* in the sense of Holmström (1979, *Econometrica* **47**(5), pp. 1137–1144)—the domain condition cited on pp. 130, 131, 136, and 155 of Guo et al. (2013) guaranteeing Groves uniqueness—if any two valuations $v^0, v^1 \in \mathcal{V}_i$ can be joined by a path $s \mapsto v(\cdot; s) \in \mathcal{V}_i$ ($s \in [0, 1]$) such that $s \mapsto v(d; s)$ is differentiable with derivative bounded uniformly in $d \in D$.

---

## 2. Main Counterexample ($n = 3$, Binary Outcome, Smoothly Connected Linear Valuations)

**Theorem 1.** *There exist a 3-agent mechanism-design domain with finite outcome space $D = \{0, 1\}$, compact type spaces $\Theta_1 = \Theta_2 = \Theta_3 = [0, 1]$, linear utilities $v_i(d, \theta_i) = d \theta_i$ (whose valuation spaces $\mathcal{V}_i = \{d \mapsto d\theta_i : \theta_i \in [0, 1]\} \subseteq \mathbb{R}^2$ are compact, convex, and $C^\infty$ smoothly connected in Holmström's sense), and a continuous, anonymous, non-deficit Groves mechanism $r$ such that:*
1. *$r$ is **individually undominated** among **all** non-deficit Groves mechanisms (including discontinuous and asymmetric ones);*
2. *the VCG mechanism $r' \equiv 0$ (continuous, $C^\infty$, anonymous, non-deficit) strictly **collectively dominates** $r$ (and is itself collectively undominated), yet does not individually dominate $r$.*

*Hence collective undominance is strictly stronger than individual undominance even when the valuation/type space is Holmström smoothly connected and the redistribution functions are continuous (whether the ambient set of mechanisms contains all non-deficit Groves mechanisms or only continuous ones).*

### Step 1: Smooth connectedness, efficient rule, and VCG payments

Set $n = 3$, $D = \{0, 1\}$, $\Theta_1 = \Theta_2 = \Theta_3 = [0, 1]$, and $v_i(d, \theta_i) = d \theta_i$ for all $i \in \{1, 2, 3\}$.

- **Holmström smooth connectedness:** For any $\theta_i^0, \theta_i^1 \in [0, 1]$, the straight-line path $s \mapsto v_i(\cdot, (1 - s)\theta_i^0 + s\theta_i^1)$ stays in $\mathcal{V}_i$ for all $s \in [0, 1]$, is $C^\infty$ in $s$, and satisfies $|\partial_s v_i(d, (1 - s)\theta_i^0 + s\theta_i^1)| = d|\theta_i^1 - \theta_i^0| \le 1$ uniformly over $d \in \{0, 1\}$. Thus each $\mathcal{V}_i$ is smoothly connected in Holmström's (1979) exact sense, and Groves uniqueness holds on this domain.
- **Efficient rule:** For any $\theta = (\theta_1, \theta_2, \theta_3) \in [0, 1]^3$, total utility is $\sum_{i=1}^3 d \theta_i = d(\theta_1 + \theta_2 + \theta_3) \ge 0$, uniquely maximized by $d = 1$ whenever $\theta \neq (0, 0, 0)$ (and tied between $0$ and $1$ at $\theta = (0, 0, 0)$). Set $f(\theta) = 1$ for all $\theta \in [0, 1]^3$ (note $f(0, 0, 0) = 0$ also works identically below).
- **VCG payments:** For each $i \in \{1, 2, 3\}$ and $\theta \in [0, 1]^3$, writing $\theta_{-i} = (a, b) \in [0, 1]^2$, we have $a + b \ge 0$, so
  $$\max_{d \in \{0, 1\}} \sum_{j \neq i} d \theta_j = \max(0, a + b) = a + b = \sum_{j \neq i} f(\theta) \theta_j$$
  (at $\theta = (0, 0, 0)$, both sides equal $0$ regardless of $f(0, 0, 0) \in \{0, 1\}$). Hence $\mathrm{VCG}_i(\theta) = 0$ identically for every $i \in \{1, 2, 3\}$ and every $\theta \in [0, 1]^3$. A Groves mechanism $r = (r_1, r_2, r_3)$ is therefore non-deficit iff
  $$\sum_{i=1}^3 r_i(\theta_{-i}) \le 0 \qquad \text{for all } \theta \in [0, 1]^3.$$

### Step 2: Definition of $r$ and $r'$

Define $h : [0, 1] \to \mathbb{R}$ by
$$h(t) = |6t - 3| - 1 = \begin{cases} 2 - 6t, & 0 \le t \le \tfrac{1}{2}, \\ 6t - 4, & \tfrac{1}{2} \le t \le 1, \end{cases}$$
and define the symmetric, continuous, piecewise-linear function $r : [0, 1]^2 \to \mathbb{R}$ by
$$r(a, b) = -h(|a - b|) = 1 - \bigl|6|a - b| - 3\bigr|.$$
Since $h$ is $6$-Lipschitz on $[0, 1]$, we have $|r(a, b) - r(a', b')| \le 6\bigl||a - b| - |a' - b'|\bigr| \le 6(|a - a'| + |b - b'|)$, so $r$ is $6$-Lipschitz in $\ell_1$ (hence $6\sqrt{2}$-Lipschitz in $\ell_2$ and $12$-Lipschitz in $\ell_\infty$). Set $r_1 = r_2 = r_3 = r$, and let $r' = (0, 0, 0)$ be the VCG mechanism.

### Step 3: Non-deficit lemma

**Lemma 1.** *For all $u, v \ge 0$ with $u + v \le 1$, we have $H(u, v) := h(u) + h(v) + h(u + v) \ge 0$.*

*Proof.* Partition $\{(u, v) : u \ge 0,\, v \ge 0,\, u + v \le 1\}$ into four regions covering the whole triangle:
1. $u + v \le \tfrac{1}{2}$ (so $u \le \tfrac{1}{2}$ and $v \le \tfrac{1}{2}$):
   $$H(u, v) = (2 - 6u) + (2 - 6v) + (2 - 6u - 6v) = 6 - 12(u + v) \ge 0.$$
2. $u \le \tfrac{1}{2}$, $v \le \tfrac{1}{2}$, and $u + v \ge \tfrac{1}{2}$:
   $$H(u, v) = (2 - 6u) + (2 - 6v) + (6u + 6v - 4) = 0.$$
3. $u \ge \tfrac{1}{2}$ (so $v \le 1 - u \le \tfrac{1}{2}$ and $u + v \ge \tfrac{1}{2}$):
   $$H(u, v) = (6u - 4) + (2 - 6v) + (6u + 6v - 4) = 12u - 6 \ge 0.$$
4. $v \ge \tfrac{1}{2}$ (symmetric to Region 3: $u \le \tfrac{1}{2}$ and $u + v \ge \tfrac{1}{2}$):
   $$H(u, v) = (2 - 6u) + (6v - 4) + (6u + 6v - 4) = 12v - 6 \ge 0.$$

Every $(u, v)$ with $u, v \ge 0$ and $u + v \le 1$ lies in at least one of Regions 1–4, so $H(u, v) \ge 0$. $\square$

For any $\theta \in [0, 1]^3$ with sorted coordinates $1 \ge x \ge y \ge z \ge 0$, write $u = x - y \ge 0$ and $v = y - z \ge 0$; then $u + v = x - z \le 1$, and the three pairwise distances among $\theta_1, \theta_2, \theta_3$ are $\{u, v, u + v\}$. Hence
$$\sum_{i=1}^3 r(\theta_{-i}) = -\bigl(h(u) + h(v) + h(u + v)\bigr) = -H(u, v) \le 0.$$
Therefore $r$ is non-deficit (and clearly $r' \equiv 0$ is non-deficit).

### Step 4: Collective domination by VCG ($r'$) and non-individual domination

- For every $\theta \in [0, 1]^3$, $\sum_{i=1}^3 r'(\theta_{-i}) = 0 \ge -H(u, v) = \sum_{i=1}^3 r(\theta_{-i})$.
- At $\theta = (0, 0, 0)$, we have $u = v = 0$, so $\sum_{i=1}^3 r'(\theta_{-i}) = 0 > -6 = -3h(0) = \sum_{i=1}^3 r(\theta_{-i})$.
- Thus $r'$ strictly collectively dominates $r$. (Moreover, $r'$ is collectively undominated because every non-deficit Groves mechanism $\tilde{r}$ satisfies $\sum_{i=1}^3 \tilde{r}_i(\theta_{-i}) \le 0 = \sum_{i=1}^3 r'_i(\theta_{-i})$.)
- At $(a, b) = (0, \tfrac{1}{2})$, we have $r(0, \tfrac{1}{2}) = 1 - |3 - 3| = 1 > 0 = r'(0, \tfrac{1}{2})$, so $r'$ does not individually dominate $r$.

### Step 5: Individual undominance of $r$

**Lemma 2.** *For every $(a, b) \in [0, 1]^2$, there exists $t^* \in [0, 1]$ such that $r(a, b) + r(t^*, a) + r(t^*, b) = 0$.*

*Proof.* By symmetry of $r$, assume $1 \ge a \ge b \ge 0$, and put $d = a - b \in [0, 1]$. We place the sorted triple of $(t^*, a, b)$ into Region 2 of Lemma 1 ($u \le \tfrac{1}{2}$, $v \le \tfrac{1}{2}$, $u + v \ge \tfrac{1}{2}$), where $H(u, v) = 0$:
1. If $d \le \tfrac{1}{2}$ and $b \le \tfrac{1}{2}$: set $t^* = b + \tfrac{1}{2}$. Then $\tfrac{1}{2} \le t^* \le 1$, and $t^* = b + \tfrac{1}{2} \ge b + d = a \ge b$. The sorted triple is $(t^*, a, b)$, with $u = t^* - a = \tfrac{1}{2} - d \in [0, \tfrac{1}{2}]$, $v = a - b = d \in [0, \tfrac{1}{2}]$, and $u + v = \tfrac{1}{2}$. Thus $H(u, v) = 0$.
2. If $d \le \tfrac{1}{2}$ and $b > \tfrac{1}{2}$: set $t^* = a - \tfrac{1}{2}$. Since $\tfrac{1}{2} < b \le a \le 1$, we have $0 < t^* \le \tfrac{1}{2}$, and $a \ge b = a - d \ge a - \tfrac{1}{2} = t^*$. The sorted triple is $(a, b, t^*)$, with $u = d \in [0, \tfrac{1}{2}]$, $v = \tfrac{1}{2} - d \in [0, \tfrac{1}{2}]$, and $u + v = \tfrac{1}{2}$. Thus $H(u, v) = 0$.
3. If $d > \tfrac{1}{2}$: set $t^* = b + \tfrac{1}{2}$. Since $0 \le b = a - d < 1 - \tfrac{1}{2} = \tfrac{1}{2}$, we have $\tfrac{1}{2} \le t^* < 1$, and $b < t^* = b + \tfrac{1}{2} < b + d = a$. The sorted triple is $(a, t^*, b)$, with $u = a - t^* = d - \tfrac{1}{2} \in (0, \tfrac{1}{2}]$, $v = t^* - b = \tfrac{1}{2} \in [0, \tfrac{1}{2}]$, and $u + v = d \in (\tfrac{1}{2}, 1]$. Thus $H(u, v) = 0$.

In all three cases, $r(a, b) + r(t^*, a) + r(t^*, b) = -H(u, v) = 0$. $\square$

Now suppose $\tilde{r} = (\tilde{r}_1, \tilde{r}_2, \tilde{r}_3)$ is **any** non-deficit Groves mechanism (neither continuity nor anonymity is assumed) with $\tilde{r}_j(\theta_{-j}) \ge r(\theta_{-j})$ for all $j \in \{1, 2, 3\}$ and all $\theta_{-j} \in [0, 1]^2$. Fix any $i \in \{1, 2, 3\}$ and any $(a, b) \in [0, 1]^2$. Choose $t^* \in [0, 1]$ by Lemma 2, and let $\theta' \in [0, 1]^3$ be the profile with $\theta'_i = t^*$ and $\theta'_{-i} = (a, b)$. By non-deficit of $\tilde{r}$ and Lemma 2:
$$0 \ge \sum_{j=1}^3 \tilde{r}_j(\theta'_{-j}) = \tilde{r}_i(a, b) + \sum_{j \neq i} \tilde{r}_j(\theta'_{-j}) \ge \tilde{r}_i(a, b) + \sum_{j \neq i} r(\theta'_{-j}) = \tilde{r}_i(a, b) - r(a, b).$$
Hence $\tilde{r}_i(a, b) \le r(a, b)$, forcing $\tilde{r}_i(a, b) = r(a, b)$. Therefore $\tilde{r}$ does not individually dominate $r$, proving that $r$ is individually undominated. (This also agrees directly with Theorem 4.2, p. 141.) $\square$

---

## 3. Remarks

1. **1-D facility location (non-constant uniquely efficient $f$, *not* Holmström smoothly connected):** The exact same redistribution pair $(r, r')$ works verbatim for $n = 3$, $D = [0, 1]$, $\Theta_i = [0, 1]$, and $v_i(d, \theta_i) = -|d - \theta_i|$. Here $f(\theta) = \mathrm{median}(\theta_1, \theta_2, \theta_3)$ is continuous and *uniquely* efficient (with $W(d) = -(|d - x| + |d - y| + |d - z|)$ uniquely maximized at $d = y$), and pairwise maxima give $\max_{d \in [0, 1]}(-(|d - a| + |d - b|)) = -|a - b|$, so $\mathrm{VCG}_i(\theta) = 0$ identically. However, this single-peaked valuation domain is **not** smoothly connected in Holmström's (1979) sense: any path $s \mapsto -|d - \theta_i(s)|$ differentiable in $s$ for every $d$ forces $\theta_i'(s_0) = 0$ wherever $\theta_i(s_0) \in (0, 1)$ (by comparing left/right derivatives at $d_0 = \theta_i(s_0)$), contradicting the Mean Value Theorem; equivalently, Groves uniqueness fails because $t_i(\theta) = \tfrac{1}{2}\mathrm{median}(\theta)$ is efficient, strategy-proof, and depends on $\theta_i$ (whereas every Groves payment on this domain is independent of $\theta_i$).
2. **Boundaryless Holmström-smoothly-connected type space $\Theta_i = \mathbb{R}$:** Define the strictly increasing $C^1$ bijection $\sigma : \mathbb{R} \to (0, 1)$ by $\sigma(t) = \tfrac{1}{2} + \tfrac{t}{2(1 + |t|)}$ (whose derivative $\sigma'(t) = \tfrac{1}{2(1 + |t|)^2}$ is continuous on $\mathbb{R}$ and bounded in $(0, \tfrac{1}{2}]$). Setting $n = 3$, $D = \{0, 1\}$, $\Theta_i = \mathbb{R}$, $v_i(d, \theta_i) = d \sigma(\theta_i)$ (a $C^1$ Holmström-smoothly-connected valuation domain with finite $D$, $f \equiv 1$, and $\mathrm{VCG}_i \equiv 0$), and $r_\mathbb{R}(a, b) = r(\sigma(a), \sigma(b))$ gives a continuous non-deficit mechanism on $\mathbb{R}^3$ satisfying
   $$\sup_{t \in \mathbb{R}} \bigl(r_\mathbb{R}(a, b) + r_\mathbb{R}(t, a) + r_\mathbb{R}(t, b)\bigr) = 0 \qquad \bigl(\text{equivalently, } \inf_{t \in \mathbb{R}} (-r_\mathbb{R}(t, a) - r_\mathbb{R}(t, b)) = r_\mathbb{R}(a, b)\bigr)$$
   for all $(a, b) \in \mathbb{R}^2$. (Note that the *infimum* of $r_\mathbb{R}(a, b) + r_\mathbb{R}(t, a) + r_\mathbb{R}(t, b)$ is negative—e.g., $-6$ at $a = b = t = 0$.) To verify the supremum identity, write $s_1 = \max(\sigma(a), \sigma(b))$, $s_2 = \min(\sigma(a), \sigma(b)) \in (0, 1)$, and $d = s_1 - s_2 \in [0, 1)$:
   - if $d > \tfrac{1}{2}$, then $s_2 < \tfrac{1}{2}$ and $s^* = s_2 + \tfrac{1}{2} \in (\tfrac{1}{2}, 1) \subset (0, 1)$ attains $0$ (Lemma 2, Case 3);
   - if $d \le \tfrac{1}{2}$ and $s_2 < \tfrac{1}{2}$, then $s^* = s_2 + \tfrac{1}{2} \in (\tfrac{1}{2}, 1) \subset (0, 1)$ attains $0$ (Lemma 2, Case 1);
   - if $d \le \tfrac{1}{2}$ and $s_2 > \tfrac{1}{2}$, then $s^* = s_1 - \tfrac{1}{2} \in (0, \tfrac{1}{2}) \subset (0, 1)$ attains $0$ (Lemma 2, Case 2);
   - if $d \le \tfrac{1}{2}$ and $s_2 = \tfrac{1}{2} < s_1$ (e.g., $(a, b) = (0, 1)$), then $s^* = s_1 - \tfrac{1}{2} \in (0, \tfrac{1}{2}) \subset (0, 1)$ attains $0$ (sorted triple $(s_1, \tfrac{1}{2}, s^*)$, gaps $u = d \in (0, \tfrac{1}{2}]$, $v = \tfrac{1}{2} - d \in [0, \tfrac{1}{2})$, $u + v = \tfrac{1}{2}$; e.g., $t^* = -1$ for $(0, 1)$);
   - if $s_1 = s_2 = \tfrac{1}{2}$ (i.e., $a = b = 0$), then as $t \to -\infty$ we have $\sigma(t) \to 0^+$, giving sorted triple $(\tfrac{1}{2}, \tfrac{1}{2}, \sigma(t))$ and gaps $(u, v) = (0, \tfrac{1}{2} - \sigma(t)) \to (0, \tfrac{1}{2})$, so $r_\mathbb{R}(0, 0) + 2 r_\mathbb{R}(t, 0) = -H(0, \tfrac{1}{2} - \sigma(t)) = -12\sigma(t) \to 0^-$.

   For any non-deficit $\tilde{r}$ with $\tilde{r}_j \ge r_\mathbb{R}$ everywhere, every $(a, b) \in \mathbb{R}^2$, and every $t \in \mathbb{R}$,
   $$0 \ge \tilde{r}_i(a, b) - r_\mathbb{R}(a, b) + \bigl(r_\mathbb{R}(a, b) + r_\mathbb{R}(t, a) + r_\mathbb{R}(t, b)\bigr);$$
   taking the **supremum** over $t \in \mathbb{R}$ (equivalently, taking the infimum of $-(r_\mathbb{R}(t, a) + r_\mathbb{R}(t, b))$) gives $\tilde{r}_i(a, b) \le r_\mathbb{R}(a, b)$, hence $\tilde{r}_i(a, b) = r_\mathbb{R}(a, b)$. Thus $r_\mathbb{R}$ is individually undominated yet strictly collectively dominated by $r' \equiv 0$.
3. **Why $n = 3$ is minimum:** For $n = 2$ (on any nonempty domain $\Theta_1 \times \Theta_2$ with finite $\mathrm{VCG}$, even discontinuous), collective and individual undominance always coincide. Indeed, if $r$ is individually undominated and $r'$ is non-deficit and satisfies $r'_1(y) + r'_2(x) \ge r_1(y) + r_2(x)$ for all $(x, y) \in \Theta_1 \times \Theta_2$, put $f(y) = r'_1(y) - r_1(y)$ and $g(x) = r_2(x) - r'_2(x)$, so $f(y) \ge g(x)$ everywhere (hence $\sup g \le \inf f$ are finite since $\Theta_1, \Theta_2 \neq \emptyset$). By Theorem 4.2, for each $y \in \Theta_2$ and $\varepsilon > 0$ there exists $x_{y,\varepsilon} \in \Theta_1$ with $\mathrm{VCG}(x_{y,\varepsilon}, y) - r_1(y) - r_2(x_{y,\varepsilon}) < \varepsilon$, which together with non-deficit of $r'$ yields $f(y) - g(x_{y,\varepsilon}) < \varepsilon$. Thus $f(y) \le \sup g + \varepsilon \le \inf f + \varepsilon$ for all $y$ and $\varepsilon > 0$, so $f$ is constant; symmetrically $g$ is constant. Then for any $\varepsilon > 0$, $f - g = f(y) - g(x_{y,\varepsilon}) < \varepsilon$ gives $f \le g$, hence $f \equiv g$ and $r'_1 + r'_2 \equiv r_1 + r_2$.

---

## 4. Scope and Non-Claims

- Internal proof and exact finite/symbolic verification only; this work is not externally peer-reviewed and is not formalized in Lean 4.
- In Theorem 1's binary-outcome Holmström-smoothly-connected domain ($D = \{0, 1\}$, $v_i(d, \theta_i) = d\theta_i$), the efficient choice rule $f(\theta) = 1$ is constant (on $[0, 1]^3 \setminus \{(0, 0, 0)\}$, and identically if $f(0, 0, 0) = 1$; setting $f(0, 0, 0) = 0$ also keeps $\mathrm{VCG}_i \equiv 0$). Remark 1 gives a non-constant uniquely efficient rule via 1-D facility location, explicitly noting that its valuation domain is *not* smoothly connected in Holmström's sense.
- The counterexample constructs a non-deficit (not pay-only) piecewise-linear continuous redistribution function $r$ (taking negative values down to $-2$). It does **not** settle whether individual and collective undominance coincide when additionally restricted to (a) pay-only ($t_i \ge 0$) mechanisms, (b) single-item or multi-unit auctions specifically, (c) Holmström-smoothly-connected domains with *non-constant* efficient rule $f$ (or non-identically-zero $\mathrm{VCG}$), or (d) $C^1$/$C^\infty$ redistribution functions.
