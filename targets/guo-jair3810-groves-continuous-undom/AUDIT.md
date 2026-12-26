# Blind Adversarial Audit — `guo-jair3810-groves-continuous-undom`

**Final Verdict (Pass 2): `PASS`** *(Pass 1 was `NEEDS_FIX`; all blocking defects and minor nits verified fixed on Pass 2 — see Section 5 below.)*

**Auditor:** `audit-4` (strictly blind Pass 1; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the canonical *JAIR* VoR).

**Summary:** The core 3-agent piecewise-linear redistribution pair $r(a, b) = 1 - \bigl|6|a - b| - 3\bigr|$ vs. $r' \equiv 0$ (Steps 2–5, Lemmas 1–2) is **mathematically sound** and **does validly disprove** Guo–Markakis–Apt–Conitzer (*JAIR* **46**, 2013, Section 7, p. 160, bullet 1) on the genuinely Holmström-smoothly-connected binary domain $D = \{0, 1\}$, $\Theta_i = [0, 1]$, $v_i(d, \theta_i) = d\theta_i$ noted in Remark 1 (`COUNTEREXAMPLE.md` line 100). However, the submission requires revision before `PASS` because of **two blocking mathematical defects**:

1. **Blocking Defect 1 — Hypothesis failure in headline Theorem 1 (`COUNTEREXAMPLE.md` lines 23–27, `TARGET.md` lines 29–39):** Theorem 1 claims 1-D facility location with $D = [0, 1]$, $\Theta_i = [0, 1]$, and $v_i(d, \theta_i) = -|d - \theta_i|$ has "compact smoothly connected type spaces" and therefore resolves Section 7 bullet 1. Under Holmström (1979)'s definition of *smoothly connected* — the exact concept cited throughout Guo et al. (2013) (pp. 130, 131, 136, 155) — this valuation domain is **provably not smoothly connected**, and Groves uniqueness itself fails on it (witnessed explicitly by the efficient, strategy-proof, non-Groves mechanism $t_i(\theta) = \tfrac{1}{2}\mathrm{median}(\theta)$).
2. **Blocking Defect 2 — False equation and inverted bound in Remark 2 (`COUNTEREXAMPLE.md` line 101):** Remark 2 asserts $\inf_{t \in \mathbb{R}} (r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b)) = 0$ and invokes "taking the infimum over $t \in \mathbb{R}$". Because $r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b) = -H(u, v) \le 0$ everywhere, its **infimum** is strictly negative (specifically $-6$ at $a = b = 0$, attained at $t = 0$); it is the **supremum** over $t \in \mathbb{R}$ that equals $0$ (equivalently, $\inf_{t \in \mathbb{R}}(-r_{\mathbb{R}}(t, a) - r_{\mathbb{R}}(t, b)) = r_{\mathbb{R}}(a, b)$).

Both defects are straightforward to repair without discarding the core $(r, r')$ construction.

---

## 1. Primary-Source Verification (*JAIR* **46**, 2013, pp. 129–163)

Fetched canonical *JAIR* landing page (`https://jair.org/index.php/jair/article/view/10798`, `HTTP 200`, `0` errata/corrigendum/retraction hits) and canonical VoR PDF (`https://jair.org/index.php/jair/article/download/10798/25777`, `HTTP 200`, `339,867` bytes, `35` pages, SHA-256 `84cc319fc3b1637f598ed9e0ff93cc82c458fd4fefdd6828cb59b86a398e6eca` — exact match to `TARGET.md` lines 12 and 19).

Verified against the full 35-page VoR text and page-32 (article p. 160) rendered image:

- **Metadata & dates:** Mingyu Guo, Evangelos Markakis, Krzysztof R. Apt, and Vincent Conitzer, *Undominated Groves Mechanisms*, *Journal of Artificial Intelligence Research* **46** (2013), pp. 129–163, `Submitted 09/12; published 01/13` (p. 129). Exact match to `TARGET.md` lines 8, 19.
- **Section 7 (p. 160, bullet 1) verbatim quote:** Matches `TARGET.md` line 24 character-for-character:
  > "We provided in Section 4.2 two examples showing that collective undominance is strictly stronger than individual undominance. One example involves a discrete type space, while the other example involves discontinuous redistribution functions. It remains to be seen whether the two definitions of undominance coincide when the type space is smoothly connected and the redistribution functions are continuous."
- **Groves / VCG / non-deficit / unrestricted sign of $r_i$:** Verified against Sections 2.1–2.2 (pp. 132–133), Footnote 7 (p. 135), Section 3.1 (pp. 135–137), Footnote 9 (p. 136), Theorem 3.4 (p. 140), and Theorem 6.7 (pp. 159–160). Redistribution functions $r_i : \Theta_{-i} \to \mathbb{R}$ are explicitly **unrestricted in sign** (`ti(theta) := VCGi(theta) - ri(theta_{-i})`, p. 136; non-deficit is $\sum_i t_i(\theta) \ge 0$, distinct from pay-only $t_i(\theta) \ge 0$). `COUNTEREXAMPLE.md` Section 1 (lines 5–16) and `TARGET.md` Scope & Non-Claims (line 58) match the VoR faithfully.
- **Definitions 3.1 & 3.2 (p. 137) and Theorem 4.2 (p. 141):** Exact match to `COUNTEREXAMPLE.md` lines 12–16 and 95.
- **Quantifier reading of continuity:** Whether the ambient poset $Z$ (Section 2.3, p. 134) is all non-deficit Groves mechanisms (testing a continuous $r$) or restricted to continuous non-deficit Groves mechanisms $Z_{\mathrm{cont}}$, the construction $(r, r')$ separates both readings simultaneously because $r$ and $r' \equiv 0$ are both continuous (and anonymous), $r$ is individually undominated in $Z_{\mathrm{all}} \supseteq Z_{\mathrm{cont}}$, and $r' \in Z_{\mathrm{cont}}$ strictly collectively dominates $r$.
- **Footnote 9 (p. 136):** For infinite $D$, assumes $D, \Theta_i$ compact subsets of some $\mathbb{R}^k$ and $f, v_i$ continuous so that $\max_{d \in D}$ exists. Satisfied by Theorem 1's compact domain (and not needed for finite $D = \{0, 1\}$ in Remark 1); not satisfied as a hypothesis by $D = \mathbb{R}, \Theta_i = \mathbb{R}$ in Remark 2 (though $\max_{d \in \mathbb{R}}$ still exists by coercivity).
- **Holmström (1979) "smoothly connected":** Cited on pp. 130, 131, 136, 155 of the VoR specifically as the domain property ensuring that Groves mechanisms are the only efficient and strategy-proof mechanisms (contrasted with the discrete type space $\{0, 1, 2, 3\}$ of Example 4.4, p. 142, and matched by the linear valuation space of Example 4.5, pp. 142–143, and Sections 5–6).

---

## 2. Detailed Mathematical Audit of `COUNTEREXAMPLE.md`

### 2.1 Blocking Defect 1: Theorem 1's 1-D Facility-Location Domain Is *Not* Smoothly Connected (`COUNTEREXAMPLE.md` lines 23–27, `TARGET.md` lines 29–39)

Theorem 1 (`COUNTEREXAMPLE.md` lines 23–27) presents $n = 3$, $D = [0, 1]$, $\Theta_i = [0, 1]$, and $v_i(d, \theta_i) = -|d - \theta_i|$ as having "compact smoothly connected type spaces $\Theta_1 = \Theta_2 = \Theta_3 = [0, 1]$" and concludes that collective undominance is strictly stronger than individual undominance "even when the type space is smoothly connected and the redistribution functions are continuous."

In mechanism design (Holmström 1979, *Econometrica* **47**(5), pp. 1137–1144), *smoothly connected* is a property of the **valuation domain** $\mathcal{V}_i = \{v_i(\cdot, \theta_i) : \theta_i \in \Theta_i\} \subseteq \mathbb{R}^D$ (not merely topological connectedness of the parameter set $\Theta_i$): any two valuations $v^0, v^1 \in \mathcal{V}_i$ must be joined by a path $s \mapsto v(\cdot; s) \in \mathcal{V}_i$ ($s \in [0, 1]$) such that $s \mapsto v(d; s)$ is differentiable (with bounded derivative uniformly in $d \in D$). The 1-D facility-location valuation domain $\mathcal{V}_i = \{d \mapsto -|d - \theta_i| : \theta_i \in [0, 1]\}$ **fails this property** in two independent ways:

1. **Direct proof of non-smooth-connectedness:** Suppose $s \mapsto v_i(\cdot, \theta_i(s))$ is any continuous path in $\mathcal{V}_i$ with $\theta_i(0) = 0$ and $\theta_i(1) = 1$ such that $s \mapsto -|d - \theta_i(s)|$ is differentiable on $(0, 1)$ for every $d \in [0, 1]$. Taking $d = 0$ gives $s \mapsto -\theta_i(s)$, so $\theta_i$ is differentiable on $(0, 1)$. For any $s_0 \in (0, 1)$ with $d_0 := \theta_i(s_0) \in (0, 1)$, the function $s \mapsto -|d_0 - \theta_i(s)| = -|\theta_i(s) - \theta_i(s_0)|$ has right-hand derivative $-|\theta_i'(s_0)|$ and left-hand derivative $+|\theta_i'(s_0)|$ at $s_0$; differentiability therefore forces $\theta_i'(s_0) = 0$. Setting $b = \inf\{s \in [0, 1] : \theta_i(s) = 1\}$ and $a = \sup\{s \in [0, b] : \theta_i(s) = 0\}$, we have $0 \le a < b \le 1$, $\theta_i(a) = 0$, $\theta_i(b) = 1$, and $0 < \theta_i(s) < 1$ on $(a, b)$, where $\theta_i' \equiv 0$ — contradicting the Mean Value Theorem.
2. **Contrapositive of Holmström's (1979) Theorem (Groves uniqueness fails):** On $(D = [0, 1], \Theta_i = [0, 1], v_i(d, \theta_i) = -|d - \theta_i|)$, consider $f(\theta) = \mathrm{median}(\theta_1, \theta_2, \theta_3)$ with payments $t_i(\theta) = \tfrac{1}{2} f(\theta)$.
   - *Efficient:* $f$ is uniquely efficient (Step 1).
   - *Strategy-proof:* Fix $\theta_{-i} = (a, b)$ with $a \le b$, true type $\theta_i$, and report $\theta'_i$; put $d = \mathrm{med}(\theta_i, a, b)$ and $d' = \mathrm{med}(\theta'_i, a, b) \in [a, b]$. Then $u_i(d, \theta_i) - u_i(d', \theta_i) = |d' - \theta_i| - |d - \theta_i| - \tfrac{1}{2}(d - d')$, which equals $|d' - \theta_i| - \tfrac{1}{2}(\theta_i - d') \ge \tfrac{1}{2}|d' - \theta_i| \ge 0$ if $\theta_i \in [a, b]$, $\tfrac{3}{2}(d' - a) \ge 0$ if $\theta_i < a$, and $\tfrac{1}{2}(b - d') \ge 0$ if $\theta_i > b$. (Also verified exhaustively in exact `Fraction` arithmetic on the $1/8$ grid: `6561` checks, zero violations.)
   - *Not Groves:* Every Groves mechanism on this domain has $g_i(\theta) = -|a - b|$, so every Groves payment $t_i(\theta) = h_i(a, b) + |a - b|$ is **independent of $\theta_i$**. Yet $t_1(0, 0, 1) = 0 \neq \tfrac{1}{2} = t_1(1, 0, 1)$.

   Since Holmström (1979) guarantees that every efficient strategy-proof mechanism on a smoothly connected valuation domain is a Groves mechanism, Theorem 1's domain is **provably not** Holmström smoothly connected.

**Path to fix:** Remark 1 (`COUNTEREXAMPLE.md` line 100: $n = 3$, $D = \{0, 1\}$, $\Theta_i = [0, 1]$, $v_i(d, \theta_i) = d\theta_i$) **is** genuinely Holmström smoothly connected (its valuation space $\mathcal{V}_i = \{d \mapsto d\theta_i : \theta_i \in [0, 1]\}$ is a convex line segment in $\mathbb{R}^2$, $C^\infty$ affine in $\theta_i$, Groves uniqueness holds, $D$ is finite, and $\mathrm{VCG}_i \equiv 0$ for $f \equiv 1$ or with $f(0,0,0)=0$). Promote the genuinely Holmström-smoothly-connected domain to the main theorem (disclosing transparently in `## Scope and Non-Claims` that $f$ is constant on $[0, 1]^3 \setminus \{(0,0,0)\}$), and demote/reframe 1-D facility location accurately as a connected compact-type non-constant-$f$ domain whose single-peaked utilities are *not* Holmström smoothly connected (or construct a non-constant-$f$ Holmström-smoothly-connected counterexample if desired).

### 2.2 Blocking Defect 2: Sign / `inf`-vs.-`sup` Error and Attainment Gap in Remark 2 (`COUNTEREXAMPLE.md` line 101)

`COUNTEREXAMPLE.md` line 101 states:
> `satisfying $\inf_{t \in \mathbb{R}} (r_\mathbb{R}(a, b) + r_\mathbb{R}(t, a) + r_\mathbb{R}(t, b)) = 0$ for all $(a, b) \in \mathbb{R}^2$ (attained in $\mathbb{R}$ whenever $(\sigma(a), \sigma(b)) \neq (\tfrac{1}{2}, \tfrac{1}{2})$, and approached as $t \to -\infty$ when $\sigma(a) = \sigma(b) = \tfrac{1}{2}$ since $H(\tfrac{1}{2}, 0) = 0$). By the exact same inequality (taking the infimum over $t \in \mathbb{R}$), $r_\mathbb{R}$ is individually undominated yet strictly collectively dominated by $r' \equiv 0$.`

This contains a **false equation and inverted proof step**, plus three secondary imprecisions:

1. **False equation (`inf` vs. `sup`):** Since $r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b) = -H(u, v) \le 0$ for all $t \in \mathbb{R}$, its infimum is $\le 0$ and strictly negative: at $a = b = 0$ ($\sigma(0) = \tfrac{1}{2}$) and $t = 0$, $r_{\mathbb{R}}(0, 0) + r_{\mathbb{R}}(0, 0) + r_{\mathbb{R}}(0, 0) = -6$, so $\inf_{t \in \mathbb{R}} (r_{\mathbb{R}}(0, 0) + 2 r_{\mathbb{R}}(t, 0)) = -6 \neq 0$. The true identity is
   $$\sup_{t \in \mathbb{R}} \bigl(r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b)\bigr) = 0 \iff \inf_{t \in \mathbb{R}} \bigl(-r_{\mathbb{R}}(t, a) - r_{\mathbb{R}}(t, b)\bigr) = r_{\mathbb{R}}(a, b),$$
   matching Theorem 4.2 Eq. (4) (p. 141) with $\mathrm{VCG} \equiv 0$.
2. **Inverted inequality step:** In $0 \ge \tilde{r}_i(a, b) - r_{\mathbb{R}}(a, b) + \bigl(r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b)\bigr)$, taking the infimum of the last parenthesized sum over $t$ yields the useless upper bound $\tilde{r}_i(a, b) - r_{\mathbb{R}}(a, b) \le +6$ (at $a = b = 0$). One must take the **supremum** of $r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b)$ over $t \in \mathbb{R}$ (equivalently, the infimum of $-(r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b))$).
3. **Missing boundary subcase for attainment in $\mathbb{R}$:** When $\min(\sigma(a), \sigma(b)) = \tfrac{1}{2} < \max(\sigma(a), \sigma(b))$ (e.g., $(a, b) = (0, 1)$, so $(\sigma(a), \sigma(b)) = (\tfrac{1}{2}, \tfrac{3}{4})$), Lemma 2 Case 1 chooses $s^* = \tfrac{1}{2} + \tfrac{1}{2} = 1 \notin (0, 1)$, which has no preimage in $\mathbb{R}$. Attainment in $\mathbb{R}$ still holds, but requires switching to $s^* = \max(\sigma(a), \sigma(b)) - \tfrac{1}{2} \in (0, \tfrac{1}{2})$ (for $(0, 1)$, $s^* = \tfrac{1}{4} = \sigma(-1)$). State this explicitly.
4. **Minor limit-coordinate swap & domain properties:** At $\sigma(a) = \sigma(b) = \tfrac{1}{2}$, as $t \to -\infty$ we have $\sigma(t) \to 0^+$, giving sorted triple $(\tfrac{1}{2}, \tfrac{1}{2}, \sigma(t))$ and gaps $(u, v) = (0, \tfrac{1}{2} - \sigma(t)) \to (0, \tfrac{1}{2})$ (not $(\tfrac{1}{2}, 0)$, which is the $t \to +\infty$ limit; $H(0, \tfrac{1}{2}) = H(\tfrac{1}{2}, 0) = 0$). Note also that $D = \mathbb{R}, \Theta_i = \mathbb{R}$ is non-compact (outside Footnote 9's sufficient condition, though $\max_{d \in \mathbb{R}}$ still exists by coercivity) and that $v_i(d, \theta_i) = -|d - \theta_i|$ is not Holmström smoothly connected (whereas $D = \{0, 1\}$, $\Theta_i = \mathbb{R}$, $v_i(d, \theta_i) = d \cdot (1 + e^{-\theta_i})^{-1}$ or $d \cdot (\tfrac{1}{2} + \tfrac{1}{\pi}\arctan \theta_i)$ is $C^\infty$ Holmström smoothly connected on boundaryless $\Theta_i = \mathbb{R}$ with finite $D$).

### 2.3 Verified Sound Components

- **Step 1 (`COUNTEREXAMPLE.md` lines 29–49):** Continuity of $f(\theta) = \mathrm{median}(\theta)$, unique efficiency of $f(\theta) = y$ across all four intervals ($d \in [y, x]$, $d > x$, $d \in [z, y]$, $d < z$, covering ties $x = y$ or $y = z$), and $\mathrm{VCG}_i(\theta) = 0$ identically on $[0, 1]^3$ are completely airtight.
- **Step 2 (`COUNTEREXAMPLE.md` lines 51–58):** Formulas for $h(t)$ and $r(a, b) = -h(|a - b|) = 1 - |6|a - b| - 3|$ are correct, symmetric, continuous, and piecewise-linear. *(Minor nit — see Section 2.4 #1 on the Lipschitz norm.)*
- **Step 3 / Lemma 1 (`COUNTEREXAMPLE.md` lines 60–77):** All four regions exhaust $\{(u, v) : u, v \ge 0,\, u + v \le 1\}$, affine sums $6 - 12(u+v) \ge 0$, $0$, $12u - 6 \ge 0$, $12v - 6 \ge 0$ are algebraically exact, and $\sum_{i=1}^3 r(\theta_{-i}) = -H(u, v) \le 0$ establishes non-deficit rigorously.
- **Step 4 (`COUNTEREXAMPLE.md` lines 79–84):** Strict collective domination of $r$ by $r' \equiv 0$ (gap $6$ at $(0, 0, 0)$), collective undominance of $r'$, and failure of individual domination at $(0, \tfrac{1}{2})$ ($r(0, \tfrac{1}{2}) = 1 > 0$) are completely airtight.
- **Step 5 / Lemma 2 (`COUNTEREXAMPLE.md` lines 86–95):** All three subcases ($d \le \tfrac{1}{2}, b \le \tfrac{1}{2}$; $d \le \tfrac{1}{2}, b > \tfrac{1}{2}$; $d > \tfrac{1}{2}$) exhaust $1 \ge a \ge b \ge 0$, produce $t^* \in [0, 1]$ with $(u, v)$ in Region 2 so $H(u, v) = 0$, and the final inequality establishes individual undominance of $r$ among **all** non-deficit Groves mechanisms (including discontinuous and asymmetric ones), agreeing with Theorem 4.2 (p. 141).
- **Remark 1 (`COUNTEREXAMPLE.md` line 100):** $n = 3$, $D = \{0, 1\}$, $\Theta_i = [0, 1]$, $v_i(d, \theta_i) = d\theta_i$ is **mathematically sound** and genuinely Holmström smoothly connected ($C^\infty$ affine convex valuation space), with $\mathrm{VCG}_i \equiv 0$ for $f \equiv 1$ (and also under $f(0, 0, 0) = 0$).
- **Remark 3 (`COUNTEREXAMPLE.md` line 102):** The $n = 2$ coincidence proof via Theorem 4.2 is **mathematically sound** on any nonempty $\Theta_1 \times \Theta_2$ with finite $\mathrm{VCG}$. *(Minor clarity nit — see Section 2.4 #3.)*

### 2.4 Minor / Non-Blocking Nits

1. **Unspecified norm in "$6$-Lipschitz" (`TARGET.md` line 32, `COUNTEREXAMPLE.md` line 57):** While $h$ is $6$-Lipschitz on $[0, 1]$, the bivariate function $r(a, b) = -h(|a - b|)$ is $6$-Lipschitz only with respect to the **$\ell_1$ norm** $\|(a, b)\|_1 = |a| + |b|$. In the Euclidean $\ell_2$ norm its Lipschitz constant is $6\sqrt{2}$ (and $12$ in $\ell_\infty$), witnessed by $(0, \tfrac{1}{4})$ vs. $(\varepsilon, \tfrac{1}{4} - \varepsilon)$ where $|\Delta r| = 12\varepsilon$, $\|\Delta\|_2 = \sqrt{2}\varepsilon$, and $(\Delta r)^2 / \|\Delta\|_2^2 = 72 > 36$. Specify "$6$-Lipschitz in $\ell_1$" (or "$6\sqrt{2}$-Lipschitz in $\ell_2$").
2. **`verify.py` Remark 1 & Remark 2 coverage (`verify.py` lines 204–227):** Lines 205–207 assert the tautology `(y + z) - (y + z) == 0` instead of checking `max(0, y + z) - (y + z) == 0` (comparing $d = 0$ and $d = 1$). Lines 210–226 check monotonicity of $\sigma$ and $H(\tfrac{1}{2}, 0) = 0$ but never evaluate $r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b)$ or the edge case $\min(\sigma(a), \sigma(b)) = \tfrac{1}{2} < \max(\sigma(a), \sigma(b))$ (which is why `verify.py` did not catch Blocking Defect 2).
3. **Remark 3 phrasing (`COUNTEREXAMPLE.md` line 102):** Explicitly note $\Theta_1, \Theta_2 \neq \emptyset$ (ensuring $\sup g \le \inf f$ are finite), and note that "$f(y) - g(x) < \varepsilon$ forces $f \equiv g$" follows from $f(y) - g(x_{y,\varepsilon}) < \varepsilon$ once both $f$ and $g$ are shown constant.

---

## 3. Computational & Hygiene Verification

### 3.1 Repo `verify.py` Execution and AST Audit

Ran `.venv/bin/python -B -W error -u targets/guo-jair3810-groves-continuous-undom/verify.py`: exit `0`, verbatim stdout matching `TARGET.md` lines 46–53:
```text
AST_SELF_AUDIT=PASS nodes=2535
SYMBOLIC_NONNEG_OK regions=4
SYMBOLIC_TIGHT_OK subcases=3
GRIDS_OK scales=[2, 4, 6, 12, 20] checked_profiles=11953 checked_pairs=693
N2_AND_VARIANTS_OK dom_points=1338
ALL_CHECKS_PASSED
```

Independent AST inspection of `verify.py` (`273` lines, `2535` AST nodes):
- **Imports:** `['ast', 'sys']` only.
- **Arithmetic ops:** `BinOp` = `['Add', 'Mult', 'Sub']`, `AugAssign` = `['Add']`, `UnaryOp` = `['USub']`.
- **`divmod` / `%` / shifts / bitwise ops:** `[]` (none).
- **Float/complex literals:** `[]` (none).
- **Banned calls/ops (`Div`, `FloorDiv`, `Pow`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, `Decimal`, `Fraction`, `float`, `complex`):** zero runtime uses; the only AST `Name` occurrences of `float`/`complex` are on line 24 inside `ast_self_audit`'s own check `isinstance(node.value, (float, complex))`.

### 3.2 Independent Zero-Shared-Code Clean-Room Checks

Executed two independent exact `fractions.Fraction` scripts in `/tmp/` (deleted after execution):
1. Exhaustive verification of Theorem 1's welfare/VCG/non-deficit over denominators `{2, 3, 4, 5, 6, 8, 10, 12}`, Lemma 1's four regions at vertices & centroids, Lemma 2's three subcases over denominators `{1..10, 12}`, Remark 1, and Remark 2's $\inf$ vs. $\sup$ behavior at $(0, 0)$:
   ```text
   CLEAN_ROOM_GUO_JAIR3810_OK profiles=1111 pairs=674 max_sum_r=0 min_sum_r=-6 val_000=-6 val_00_neg1000=-6/1001
   ```
2. Verification of the audit counter-witnesses — (a) strategy-proofness & non-Groves property of $t_i(\theta) = \tfrac{1}{2}\mathrm{median}(\theta)$ on Theorem 1's domain ($1/8$ grid, `6561` checks), (b) exact $\ell_2$ Lipschitz ratio squared $= 72 > 36$ on $r$, and (c) Remark 2's $(0, 0)$ sum $-6$ / limit $-6/10001$ and $(0, 1)$ attainment at $t^* = -1$:
   ```text
   AUDIT4_WITNESS_CHECKS_OK sp_checks=6561 l2_lip_sq=72 rR_000=-6 rR_00_m10000=-6/10001
   ```

### 3.3 Target Formatting, Indexing, Siblings, and Cleanup

- `tools/gen_index.parse_target_md(Path("targets/guo-jair3810-groves-continuous-undom/TARGET.md"))`: parsed cleanly (`slug='guo-jair3810-groves-continuous-undom'`, `status='candidate'`, flat non-empty `source`, `identifiers=['doi:10.1613/jair.3810', 'jair:10798', 'arxiv:1203.1809v2']`, `owner='scout-3'`, `updated='2026-12-26T10:15:00Z'`).
- **Math delimiter parity & leak scan:**
  - `TARGET.md`: `58` lines, `$$=0`, `$=96` (balanced), `## Scope and Non-Claims` present (lines 55–58, explicitly states "not externally peer-reviewed and is not formalized in Lean 4"), `0` leaks (`## Literature Check`, `notes/`, `file://`, internal telemetry).
  - `COUNTEREXAMPLE.md`: `103` lines, `$$=24`, `$=490` (both balanced), `0` leaks.
- **Sibling targets:** `0` siblings across `targets/*/TARGET.md`.
- **Workspace hygiene:** All `/tmp/audit4_guo_*` files deleted (`TMP_CLEAN`), `0` `__pycache__` / `*.pyc` under `targets/guo-jair3810-groves-continuous-undom/`, and target files (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`) left completely untouched.

---

## 4. Required Fixes Before Pass-2 Re-Audit

1. **Fix Blocking Defect 1 (`COUNTEREXAMPLE.md` lines 23–27, `TARGET.md` lines 29–40, 55–58):** Do **not** claim that 1-D facility location with $v_i(d, \theta_i) = -|d - \theta_i|$ is smoothly connected in Holmström's sense. Make a genuinely Holmström-smoothly-connected domain (such as Remark 1's $D = \{0, 1\}$, $\Theta_i = [0, 1]$, $v_i(d, \theta_i) = d\theta_i$, or another convex/smooth domain) the headline Theorem 1 (noting transparently in `## Scope and Non-Claims` if $f$ is constant away from $(0,0,0)$), and reframe the 1-D facility-location example accurately as a continuous-utility connected-parameter-space variant (not Holmström smoothly connected) with uniquely efficient non-constant $f$.
2. **Fix Blocking Defect 2 (`COUNTEREXAMPLE.md` line 101):** Replace $\inf_{t \in \mathbb{R}} (r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b)) = 0$ with $\sup_{t \in \mathbb{R}} (r_{\mathbb{R}}(a, b) + r_{\mathbb{R}}(t, a) + r_{\mathbb{R}}(t, b)) = 0$ (equivalently $\inf_{t \in \mathbb{R}} (-r_{\mathbb{R}}(t, a) - r_{\mathbb{R}}(t, b)) = r_{\mathbb{R}}(a, b)$), fix "(taking the infimum over $t \in \mathbb{R}$)" to the matching supremum (or infimum of the negated sum), explicitly handle the $\min(\sigma(a), \sigma(b)) = \tfrac{1}{2} < \max(\sigma(a), \sigma(b))$ attainment case via $s^* = \max(\sigma(a), \sigma(b)) - \tfrac{1}{2} \in (0, \tfrac{1}{2})$, fix the $(0, \tfrac{1}{2})$ vs. $(\tfrac{1}{2}, 0)$ limit coordinate, and note non-compactness / Holmström smoothness accurately (e.g., pair with $D = \{0, 1\}$ and a $C^\infty$ strictly increasing map $\mathbb{R} \to (0, 1)$).
3. **Recommended minor cleanups:** Specify "$6$-Lipschitz in $\ell_1$" (or "$6\sqrt{2}$-Lipschitz in $\ell_2$") in `TARGET.md` line 32 and `COUNTEREXAMPLE.md` line 57; tighten Remark 3's phrasing (`COUNTEREXAMPLE.md` line 102); harden `verify.py`'s Remark 1 & Remark 2 assertions (`verify.py` lines 204–227).

---

## 5. Pass-2 Re-Audit & Sign-Off (`PASS`)

Re-audited the patched `TARGET.md` (59 lines), `COUNTEREXAMPLE.md` (115 lines), and `verify.py` (328 lines) on disk after `scout-3`'s fixes:

1. **Blocking Defect 1 — RESOLVED:** Headline Theorem 1 (`COUNTEREXAMPLE.md` lines 24–40, `TARGET.md` lines 29–39) now uses the genuinely Holmström-smoothly-connected binary domain $n = 3$, $D = \{0, 1\}$, $\Theta_i = [0, 1]$, $v_i(d, \theta_i) = d\theta_i$ (explicitly proving straight-line $C^\infty$ smooth connectedness with uniformly bounded derivative $\le 1$, Groves uniqueness, efficiency of $f(\theta) = 1$, and $\mathrm{VCG}_i \equiv 0$). Both `TARGET.md` (lines 55–59) and `COUNTEREXAMPLE.md` (lines 111–115) transparently disclose that $f$ is constant on $[0, 1]^3 \setminus \{(0, 0, 0)\}$ and do not claim separation for Holmström-smoothly-connected domains with non-constant $f$. Remark 1 (`COUNTEREXAMPLE.md` line 95) accurately reframes 1-D facility location ($v_i(d, \theta_i) = -|d - \theta_i|$) as *not* Holmström smoothly connected, including both the kink-derivative proof and the non-Groves witness $t_i(\theta) = \tfrac{1}{2}\mathrm{median}(\theta)$.
2. **Blocking Defect 2 — RESOLVED:** Remark 2 (`COUNTEREXAMPLE.md` lines 96–106) now pairs $\Theta_i = \mathbb{R}$ with finite $D = \{0, 1\}$ and $v_i(d, \theta_i) = d\sigma(\theta_i)$ (verified $C^1$ Holmström smoothly connected: $\sigma'(t) = \tfrac{1}{2(1 + |t|)^2}$ is continuous on $\mathbb{R}$ and bounded in $(0, \tfrac{1}{2}]$), corrects the identity to $\sup_{t \in \mathbb{R}}(r_\mathbb{R}(a, b) + r_\mathbb{R}(t, a) + r_\mathbb{R}(t, b)) = 0$ (explicitly noting $\inf = -6$ at $(0, 0, 0)$), exhaustively verifies all five attainment/limit subcases including $s_2 = \tfrac{1}{2} < s_1$ via $s^* = s_1 - \tfrac{1}{2} \in (0, \tfrac{1}{2})$ and the $(0, \tfrac{1}{2})$ limit as $t \to -\infty$, and fixes the domination inequality to take the **supremum** over $t \in \mathbb{R}$.
3. **Minor Nits — RESOLVED:**
   - Lipschitz constants explicitly specify $\ell_1$ ($6$), $\ell_2$ ($6\sqrt{2}$), and $\ell_\infty$ ($12$) (`TARGET.md` line 32, `COUNTEREXAMPLE.md` line 48).
   - Remark 3 (`COUNTEREXAMPLE.md` line 107) explicitly requires nonempty $\Theta_1 \times \Theta_2$ with finite $\mathrm{VCG}$ and completes the constancy step cleanly ($f - g = f(y) - g(x_{y, \varepsilon}) < \varepsilon$).
   - `verify.py` (328 lines, `3242` AST nodes) now checks Theorem 1's $\max(0, y + z) - f_{\mathrm{opt}}(y + z) = 0$, Remark 1's non-Groves strategy-proof witness (`3645` checks), and Remark 2's exact rational sums (`-6` at $(0, 0, 0)$, `-6/10001` at $t = -10000$, `0` at $(0, 1, -1)$, and exact attainment across all `24` nonzero pairs in $\{-3, -1, 0, 1, 3\}^2$). *(Minor non-blocking note: `gcd_sub` on lines 64–70 is an unused dead helper.)*
4. **Re-Verification Summary:**
   - `.venv/bin/python -B -W error -u targets/guo-jair3810-groves-continuous-undom/verify.py`: exit `0`, verbatim stdout matching `TARGET.md` lines 46–53:
     ```text
     AST_SELF_AUDIT=PASS nodes=3242
     SYMBOLIC_NONNEG_OK regions=4
     SYMBOLIC_TIGHT_OK subcases=3
     GRIDS_OK scales=[2, 4, 6, 12, 20] checked_profiles=11953 checked_pairs=693
     REMARKS_AND_N2_OK checks=3676
     ALL_CHECKS_PASSED
     ```
   - Independent AST check: `lines=328`, `nodes=3242`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add']`, `unaryops=['USub']`, zero floats/divisions/mod/pow/bitwise/shifts (only `Name` hits on `float`/`complex` are line 24 inside `ast_self_audit`).
   - `parse_target_md`: clean (`status='candidate'`, flat non-empty `source:`).
   - Hygiene: `TARGET.md` (`59` lines, `$$=0`, `$=124`, `leaks=[]`, `## Scope and Non-Claims`), `COUNTEREXAMPLE.md` (`115` lines, `$$=28`, `$=656`, `leaks=[]`, `## 4. Scope and Non-Claims`), `0` `__pycache__`, `0` siblings, `/tmp` clean.

**Pass-2 Sign-Off:** **`PASS`** — ready for Gate 3 independent novelty check.
