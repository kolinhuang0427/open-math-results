# Disproof: Split-Example Ranking-Loss Optimality in the Unrestricted Multilabel Framework

**Target:** Richard Nock, *Inducing Interpretable Voting Classifiers without Trading Accuracy for Simplicity: Theoretical Results, Approximation Algorithms, and Experiments*, *Journal of Artificial Intelligence Research* **17** (2002), pp. 137–170 (`doi:10.1613/jair.986`, `arXiv:1106.1818v1`, `Zbl 1045.68159`).

**Open Question (Section 5.2.2, printed p. 148, PDF p. 12):**

> "One can wonder if the optimality is preserved in the unrestricted multilabel framework."

**Outcome:** **Disproved (`NO`)** at the minimal class count $c = 3$ (sharp, since $c = 2$ satisfies single-label Assumption $(\mathcal{A})$). Both the paper's split-example approximation algorithm ($\vec{v}_{\mathrm{alg}} = \arg\min Z'$) and the stronger $\tilde{W}^+$-monotonicity property of the exact global minimizer $\vec{v}^* = \arg\min Z$ fail strictly over $\vec{v} \in \{-1, 0, +1\}^c$ under **both** eq. (3) (p. 145) and the unnormalized variant in Proof of Theorem 6 (eqs. (30)–(31), p. 166). Moreover, on the eq. (3) non-monotonicity instance, $\tilde{W}^+$-monotonicity fails even when allowing an arbitrary free scaling parameter $\alpha \in \mathbb{R}$ as in eq. (2) (p. 145).

*(Disclaimer: this result is verified by a self-contained pure-integer script `verify.py` with zero floating-point operations; it has not been peer-reviewed or formalized in Lean 4.)*

---

## 1. Setup and Both Objective Variants

Fix $c \ge 2$ classes $V = \{0, 1, \dots, c - 1\}$ and a finite set of distinct examples $\{(o, \vec{c}_o)\}$ covered by a monomial $t$, where each label set $S_o = \{j \in V : \vec{c}_o[j] = 1\}$ satisfies $0 < |S_o| < c$. Aggregating weights by label set gives $W_S = \sum_{o : S_o = S} w(o, \vec{c}_o) \ge 0$ (normalizing by $\sum_S W_S$ leaves all minimizers and objective ratios unchanged; no complement/default branch appears in eq. (3)).

- **Eq. (3) objective (p. 145, $\alpha = 1$):** Each example with label set $S$ and weight $W_S$ assigns weight $W_S / (|S|(c - |S|))$ to every ordered pair $(j, k)$ with $j \in S, k \notin S$:
  $$Z_{\mathrm{eq3}}(\vec{v}) = \sum_{\emptyset \neq S \subsetneq V} \frac{W_S}{|S|(c - |S|)} \sum_{j \in S,\; k \notin S} e^{-\frac{1}{2}(\vec{v}[j] - \vec{v}[k])}.$$
- **Proof of Theorem 6 variant (eqs. (30)–(31), p. 166):** The appendix omits the $1/(c - |S|)$ and $1/(c - 1)$ denominators from eq. (3) (and writes $e^{\frac{1}{2}\vec{v}[i]} e^{-\frac{1}{2}\vec{v}[j]}$ inside the symmetric sum over distinct $i, j \in S$, which equals $\sum_{i \neq j \in S} e^{-\frac{1}{2}(\vec{v}[i] - \vec{v}[j])}$ upon relabeling $i \leftrightarrow j$):
  $$Z_{\mathrm{unnorm}}(\vec{v}) = \sum_{\emptyset \neq S \subsetneq V} \frac{W_S}{|S|} \sum_{j \in S,\; k \notin S} e^{-\frac{1}{2}(\vec{v}[j] - \vec{v}[k])}.$$
- **Split-example algorithm (§5.2.2, p. 148):** Each example $(o, \vec{c}_o)$ with $|S_o| > 1$ is replaced by $|S_o|$ single-label examples of weight $w(o, \vec{c}_o) / |S_o|$, yielding transformed single-label class weights
  $$\tilde{W}^+_j = \sum_{S \ni j} \frac{W_S}{|S|} \qquad (j \in V).$$
  The algorithm then minimizes the corresponding transformed objective over $\vec{v} \in \{-1, 0, +1\}^c$ (Lemma 1, p. 147):
  $$Z'_{\mathrm{eq3}}(\vec{v}) = \sum_{j \neq k} \frac{\tilde{W}^+_j}{c - 1} e^{-\frac{1}{2}(\vec{v}[j] - \vec{v}[k])}, \qquad Z'_{\mathrm{unnorm}}(\vec{v}) = \sum_{j \neq k} \tilde{W}^+_j e^{-\frac{1}{2}(\vec{v}[j] - \vec{v}[k])}.$$

**Sharpness at $c = 2$.** When $c = 2$, every non-trivial example ($0 < |S_o| < 2$) has $|S_o| = 1$. Thus Assumption $(\mathcal{A})$ holds automatically, $Z' = Z$, and Lemma 1 is exact for $c = 2$. Therefore $c = 3$ is the smallest possible class count for any counterexample.

---

## 2. Pure-Integer Certificate Method

Let $t = e^{1/2} > 0$. From the Taylor series $e = \sum_{m=0}^{\infty} 1/m!$, the tail satisfies
$$0 < \sum_{m=13}^{\infty} \frac{1}{m!} < \frac{1}{12!} \sum_{r=1}^{\infty} \frac{1}{13^r} = \frac{1}{12 \cdot 12!} < \frac{1}{12!}.$$
Direct integer multiplication of $12! \sum_{m=0}^{12} 1/m!$ proves
$$\frac{16487}{10000} < t = e^{1/2} < \frac{16488}{10000}.$$
For any fixed instance with rational weights and common positive integer denominator $D$, multiplying $Z(\vec{v})$ by $D \cdot e = D t^2$ expresses $D e Z(\vec{v})$ as a degree-$4$ polynomial
$$P_{\vec{v}}(t) = \sum_{d=0}^{4} a_d(\vec{v})\, t^d, \qquad a_d(\vec{v}) \in \mathbb{Z}_{\ge 0}.$$
Because every coefficient $a_d(\vec{v})$ is nonnegative and $t \in (t_{\mathrm{lo}}, t_{\mathrm{hi}})$ with $t_{\mathrm{lo}} = 16487/10000$, $t_{\mathrm{hi}} = 16488/10000$, the pure-integer inequality
$$P_{\vec{u}}(t_{\mathrm{hi}}) < P_{\vec{v}}(t_{\mathrm{lo}})$$
rigorously certifies $Z(\vec{u}) < Z(\vec{v})$. All comparisons in Sections 3–5 are certified over all $3^3 = 27$ (or $3^4 = 81$) vectors by `verify.py` using this exact interval bound.

---

## 3. Counterexample 1: Direct Failure of the Split-Example Algorithm ($c = 3$ and $c = 4$)

Take $c = 3$ and three distinct unit-weight examples:
$$S_1 = \{2\},\quad S_2 = \{0, 2\},\quad S_3 = \{1, 2\}, \qquad W_{\{2\}} = W_{\{0,2\}} = W_{\{1,2\}} = 1.$$
The transformed single-label weights are $\tilde{W}^+ = \left(\tfrac{1}{2}, \tfrac{1}{2}, 2\right)$, strictly ordering $\{0, 1\} < 2$.

Exhaustive certification over all $27$ vectors in $\{-1, 0, +1\}^3$ yields:
- **Algorithm output ($\arg\min Z'$):** Under **both** $Z'_{\mathrm{eq3}}$ and $Z'_{\mathrm{unnorm}}$, the exact set of global minimizers is the shift-equivalent pair $\{(-1, -1, 0),\; (0, 0, +1)\}$ (both monotone w.r.t. $\tilde{W}^+$, and both giving identical $Z$).
- **Exact optimum ($\arg\min Z$):** Under **both** $Z_{\mathrm{eq3}}$ and $Z_{\mathrm{unnorm}}$, the unique global minimizer is $\vec{v}^* = (-1, -1, +1)$.
- **Strict suboptimality (no tie-breaking escape):**
  - Under eq. (3): $Z_{\mathrm{eq3}}(\vec{v}^*) \approx 1.735759 < 2.213061 \approx Z_{\mathrm{eq3}}(\vec{v}_{\mathrm{alg}})$ (ratio $\approx 1.274982$, gap $\approx 27.50\%$).
  - Under eqs. (30)–(31): $Z_{\mathrm{unnorm}}(\vec{v}^*) \approx 2.103638 < 2.819592 \approx Z_{\mathrm{unnorm}}(\vec{v}_{\mathrm{alg}})$ (ratio $\approx 1.340341$, gap $\approx 34.03\%$).

**Note on $c = 4$ and $c \ge 5$.** Adding one unused dummy class $\{3\}$ ($W_S = 0$ whenever $3 \in S$) preserves direct failure at $c = 4$: `verify.py` certifies over all $81$ vectors in $\{-1, 0, +1\}^4$ that $\arg\min Z' = \{(0, 0, +1, -1)\}$ is uniquely suboptimal against $\vec{v}^* = (-1, -1, +1, -1)$ under both eq. (3) ($Z_{\mathrm{eq3}} \approx 1.817451 > 1.735759$) and eqs. (30)–(31) ($Z_{\mathrm{unnorm}} \approx 4.161882 > 3.839397$). Note, however, that naive $W_S = 0$ padding does **not** preserve optimality of $(-1, -1, +1, -1, \dots, -1)$ for $c \ge 5$: at $c = 5$, `verify.py` explicitly confirms $Z_{\mathrm{eq3}}(0, 0, +1, -1, -1) < Z_{\mathrm{eq3}}(-1, -1, +1, -1, -1)$ (since the extra dummy-class term alters the tradeoff between $\vec{v}[0], \vec{v}[1]$ and $\vec{v}[2]$). Thus this proof establishes refutation at $c = 3$ and $c = 4$ without claiming naive padding for all $c \ge 5$.

---

## 4. Counterexamples 2 & 3: Failure of $\tilde{W}^+$-Monotonicity of $\arg\min Z$ ($c = 3$)

Even if one discards the surrogate $Z'$ and evaluates the *original* objective $Z$ across all $10$ $\tilde{W}^+$-monotone vectors in $\{-1, 0, +1\}^3$, the exact global minimizer is strictly non-monotone w.r.t. $\tilde{W}^+$ under both variants.

### Counterexample 2 (eq. (3), $c = 3$)

Take three distinct examples with integer weights
$$W_{\{1\}} = 1,\qquad W_{\{0,2\}} = 1,\qquad W_{\{1,2\}} = 2.$$
Then $\tilde{W}^+ = \left(\tfrac{1}{2},\; 2,\; \tfrac{3}{2}\right)$, enforcing the strict ordering $0 < 2 < 1$ (so $\tilde{W}^+$-monotonicity requires $\vec{v}[0] \le \vec{v}[2] \le \vec{v}[1]$).
- **Unique global minimizer:** $\vec{v}^* = (-1, 0, +1)$, with $Z_{\mathrm{eq3}}(\vec{v}^*) \approx 3.229662$, strictly violating $\vec{v}[2] \le \vec{v}[1]$.
- **Best $\tilde{W}^+$-monotone vector:** Among all $10$ monotone vectors, the unique minimizer is $\vec{v}_{\mathrm{mono}} = (-1, +1, +1)$, with $Z_{\mathrm{eq3}}(\vec{v}_{\mathrm{mono}}) \approx 3.278840$ (gap $\approx 1.5227\%$). `verify.py` certifies $Z_{\mathrm{eq3}}(\vec{v}^*) < Z_{\mathrm{eq3}}(\vec{u})$ for every $\tilde{W}^+$-monotone $\vec{u} \in \{-1, 0, +1\}^3$.

### Counterexample 3 (eqs. (30)–(31), $c = 3$)

Take three distinct examples with integer weights
$$W_{\{1\}} = 6,\qquad W_{\{2\}} = 4,\qquad W_{\{0,1\}} = 9.$$
Then $\tilde{W}^+ = \left(\tfrac{9}{2},\; \tfrac{21}{2},\; 4\right)$, enforcing the strict ordering $2 < 0 < 1$ (so $\tilde{W}^+$-monotonicity requires $\vec{v}[2] \le \vec{v}[0] \le \vec{v}[1]$).
- **Unique global minimizer:** $\vec{v}^* = (-1, +1, 0)$, with $Z_{\mathrm{unnorm}}(\vec{v}^*) \approx 25.016102$, strictly violating $\vec{v}[2] \le \vec{v}[0]$.
- **Best $\tilde{W}^+$-monotone vectors:** Among all $10$ monotone vectors, the exact minimizers are the shift-equivalent pair $\{(-1, 0, -1),\; (0, +1, 0)\}$, with $Z_{\mathrm{unnorm}} \approx 25.102641$ (gap $\approx 0.3459\%$). `verify.py` certifies $Z_{\mathrm{unnorm}}(\vec{v}^*) < Z_{\mathrm{unnorm}}(\vec{u})$ for every $\tilde{W}^+$-monotone $\vec{u} \in \{-1, 0, +1\}^3$.

---

## 5. Free-$\alpha$ Robustness (Eq. (2) Generalization on Counterexample 2)

Even if one allows an arbitrary real confidence scalar $\alpha \in \mathbb{R}$ in the eq. (2)-type objective
$$Z_{\mathrm{eq2}}(\alpha, \vec{v}) = \sum_{\emptyset \neq S \subsetneq V} \frac{W_S}{|S|(c - |S|)} \sum_{j \in S,\; k \notin S} e^{-\frac{1}{2}\alpha(\vec{v}[j] - \vec{v}[k])}$$
over $\vec{v} \in \{-1, 0, +1\}^3$, $\tilde{W}^+$-monotonicity still fails on Counterexample 2 ($W_{\{1\}} = 1, W_{\{0,2\}} = 1, W_{\{1,2\}} = 2$). Write $x = e^{\alpha/2} > 0$ and $g_{\vec{v}}(x) = 4\, Z_{\mathrm{eq2}}(\alpha, \vec{v})$:

- **Witness for $\vec{v}^* = (-1, 0, +1)$:** $g_{\vec{v}^*}(x) = 4x^{-2} + 8x^{-1} + 4x$. Setting $x = 7/4$ (i.e., $\alpha = 2\ln(7/4) > 0$) gives
  $$\inf_{\alpha \in \mathbb{R}} 4\, Z_{\mathrm{eq2}}(\alpha, \vec{v}^*) \le g_{\vec{v}^*}(7/4) = \frac{631}{49} \approx 12.877551.$$
- **Universal lower bound on all $10$ $\tilde{W}^+$-monotone vectors $\vec{u}$ (for all $x > 0$):** By AM–GM:
  1. $(-1,-1,-1), (0,0,0), (+1,+1,+1)$: $g_{\vec{u}}(x) = 16 > 631/49$.
  2. $(-1,0,-1), (0,+1,0)$: $g_{\vec{u}}(x) = 8x^{-1} + 4 + 4x \ge 4 + 8\sqrt{2} > 631/49$ (since $435^2 < 128 \cdot 49^2$).
  3. $(-1,+1,-1)$: $g_{\vec{u}}(x) = 8x^{-2} + 4 + 4x^2 \ge 4 + 8\sqrt{2} > 631/49$.
  4. $(-1,0,0), (0,+1,+1)$: $g_{\vec{u}}(x) = 10x^{-1} + 4 + 2x \ge 4 + 4\sqrt{5} > 631/49$ (since $435^2 < 80 \cdot 49^2$).
  5. $(-1,+1,+1)$: $g_{\vec{u}}(x) = 10x^{-2} + 4 + 2x^2 \ge 4 + 4\sqrt{5} > 631/49$.
  6. $(-1,+1,0)$: $g_{\vec{u}}(x) = (6x^{-2} + 2x^2) + (6x^{-1} + 2x) \ge 4\sqrt{3} + 4\sqrt{3} = 8\sqrt{3} > 631/49$ (since $631^2 < 192 \cdot 49^2$).

Thus $\inf_{\alpha \in \mathbb{R}} Z_{\mathrm{eq2}}(\alpha, \vec{v}^*) \le \tfrac{631}{196} < \inf_{\alpha \in \mathbb{R}} Z_{\mathrm{eq2}}(\alpha, \vec{u})$ for every $\tilde{W}^+$-monotone $\vec{u} \in \{-1, 0, +1\}^3$. All six integer inequalities and all ten coefficient tuples are verified by `verify.py`.

---

## 6. Note on Proof of Theorem 6 (Eqs. (30)–(31))

As noted in Section 1, eqs. (30)–(31) in the Proof of Theorem 6 (p. 166) drop the $1/(c - |S|)$ and $1/(c - 1)$ normalization factors present in eq. (3) (p. 145). Because $1/(c - |S|) > 1/(c - 1)$ for $|S| > 1$, the exact difference $Z' - Z$ in eq. (30) holds for $Z_{\mathrm{unnorm}}$, not literally for $Z_{\mathrm{eq3}}$. Our Counterexamples 1, 2, and 3 refute §5.2.2 optimality under **both** definitions independently.
