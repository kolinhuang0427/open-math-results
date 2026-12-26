# Disproof of the §4.3.1 Partial Symmetric Collusion Conjecture (Jurca & Faltings, *JAIR* 34, 2009)

**Target:** R. Jurca and B. Faltings, *Mechanisms for Making Crowds Truthful*, *Journal of Artificial Intelligence Research* **34** (2009), pp. 209–253, §4.3.1, p. 230 (`doi:10.1613/jair.2621`, `jair:10590`, `arXiv:1401.3451`).

**Conjecture (p. 230):**
> "Our numerical simulation show that the optimization problem defined above always accepts a solution. We therefore conjecture that it is always possible to design incentive-compatible, collusion resistant rewards under the restrictions discussed in this section. A formal proof of this result remains for future work."

**Outcome:** **Disproved.** At $N = 3$, $N_{\mathrm{col}} = 2$ ($\bar{N} = 1$), for *every* symmetric finite-type signal distribution $(\Theta, \Pr)$ whose conditional probability $\Pr[1|\theta]$ is not constant on the support of $\Pr$ (and for every margin $\Lambda > 0$), the displayed §4.3.1 Unique-NE optimization problem is **strictly infeasible**. In fact, whenever $b > 0$ (i.e., at least one type $\theta$ in the support of $\Pr$ satisfies $0 < \Pr[1 \mid \theta] < 1$), for *every* incentive-compatible payment scheme $\tau : \{0, 1\} \times \{0, 1, 2\} \to \mathbb{R}$ (even allowing negative payments), at least one of the two constant symmetric collusion strategies $s^{\mathrm{pos}}$ or $s^{\mathrm{neg}}$ is a **strict Nash equilibrium** for the $2$ colluders (strictly punishing deviation under both private signals $o_i \in \{0, 1\}$).

---

## 1. Exact Constraints in §4.3.1

Fix $N = 3$ and $N_{\mathrm{col}} = 2$, so $\bar{N} = N - N_{\mathrm{col}} = 1$ honest non-colluder and $N_{\mathrm{col}} - 1 = 1$ other colluder. Write $p_n = \Pr[n \mid 0]$ ($n \in \{0, 1, 2\}$) for the probability that $n$ of the other $2$ agents observe $1$ given $o_i = 0$, and write $a = \bar{\Pr}[0 \mid 0]$, $b = \bar{\Pr}[1 \mid 0]$ for the probability that the single honest non-colluder observes $0$ or $1$ given $o_i = 0$.

Notice the minor typographic slips in the printed display on p. 230: the upper limit of the two IC sums is printed $N$ instead of $N - 1$ (since $\tau(r, n)$ is defined only for $n \in \{0, \dots, N - 1\}$, matching eq. (4) on p. 216), and the second Pareto bullet repeats $s^{\mathrm{pos}}$ where the formula describes $s^{\mathrm{neg}}$.

For any mechanism $\tau : \{0, 1\} \times \{0, 1, 2\} \to \mathbb{R}_{\ge 0}$, put
$$d_n = \tau(1, n) - \tau(0, n) \in \mathbb{R} \qquad (n = 0, 1, 2).$$
The first four constraints of the §4.3.1 Unique-NE optimization problem depend solely on $(d_0, d_1, d_2)$:
1. **(IC$_0$):** $\sum_{n=0}^{2} \Pr[n \mid 0]\bigl(\tau(0, n) - \tau(1, n)\bigr) = -\sum_{n=0}^{2} \Pr[n \mid 0]\, d_n \ge \Lambda$.
2. **(IC$_1$):** $\sum_{n=0}^{2} \Pr[n \mid 1]\bigl(\tau(1, n) - \tau(0, n)\bigr) = \sum_{n=0}^{2} \Pr[n \mid 1]\, d_n \ge \Lambda$.
3. **(not-$s^{\mathrm{pos}}$ NE):** $\bigvee_{o_i \in \{0, 1\}} \Bigl(\bar{\Pr}[0 \mid o_i]\, d_1 + \bar{\Pr}[1 \mid o_i]\, d_2 < 0\Bigr)$.
4. **(not-$s^{\mathrm{neg}}$ NE):** $\bigvee_{o_i \in \{0, 1\}} \Bigl(\bar{\Pr}[0 \mid o_i]\, d_0 + \bar{\Pr}[1 \mid o_i]\, d_1 > 0\Bigr)$.

(In (4), we multiplied the printed inequality $\sum_{n=0}^{1} \bar{\Pr}[n \mid o_i](\tau(0, n) - \tau(1, n)) < 0$ by $-1$.) Notice that the fifth constraint (not-$s^{\mathrm{lie}}$ NE) is **not needed** for the contradiction; hence our disproof holds regardless of whether the joint reference-report distribution is factored as $\bar{\Pr}[n \mid o_i]\hat{\Pr}[x \mid o_i]$ (as written on p. 230) or evaluated as the exact Bayesian mixture $\sum_{\theta \in \Theta} \Pr[\theta \mid o_i]\bar{\Pr}[n \mid \theta]\hat{\Pr}[x \mid \theta]$.

---

## 2. Key Algebraic Identities for Symmetric Distributions

Call a finite-type signal model $(\Theta, \Pr)$ **symmetric** if there exists an involution $\iota : \Theta \to \Theta$ ($\iota(\iota(\theta)) = \theta$) such that for every $\theta \in \Theta$,
$$\Pr[\iota(\theta)] = \Pr[\theta] \qquad \text{and} \qquad \Pr[1 \mid \iota(\theta)] = 1 - \Pr[1 \mid \theta].$$
Write $r_\theta = \Pr[1 \mid \theta]$ and $\pi_\theta = \Pr[\theta]$, and assume $r_\theta$ is not constant on $\{\theta \in \Theta : \pi_\theta > 0\}$ (in particular, $\Pr[1 \mid \theta_1] \neq \Pr[1 \mid \theta_2]$ for all $\theta_1 \neq \theta_2$ as required in §2, with $|\Theta| \ge 2$).

**Lemma.** *For every symmetric distribution $(\Theta, \Pr)$ with non-constant $r_\theta$ on its support:*
1. $\Pr[0] = \Pr[1] = \frac{1}{2}$, $\Pr[n \mid 1] = p_{2-n}$ for $n \in \{0, 1, 2\}$, and $\bar{\Pr}[0 \mid 1] = b$, $\bar{\Pr}[1 \mid 1] = a$.
2. $p_1 = 2 p_2$, $b = p_1$, and $a = p_0 + p_2$.
3. $p_0 - p_2 = a - b = \sum_{\theta \in \Theta} \pi_\theta (1 - 2 r_\theta)^2 > 0$.

*Proof.* (1) Reindexing by $\iota$ gives $\Pr[1] = \sum_\theta \pi_\theta r_\theta = \sum_\theta \pi_\theta (1 - r_\theta) = \Pr[0]$, so both equal $\frac{1}{2}$. Hence $\Pr[\theta \mid 0] = 2 \pi_\theta (1 - r_\theta)$ and $\Pr[\theta \mid 1] = 2 \pi_\theta r_\theta = \Pr[\iota(\theta) \mid 0]$. Therefore
$$\Pr[n \mid 1] = \sum_{\theta} \Pr[\iota(\theta) \mid 0] \binom{2}{n} (1 - r_{\iota(\theta)})^n r_{\iota(\theta)}^{2-n} = \sum_{\phi} \Pr[\phi \mid 0] \binom{2}{2-n} r_\phi^{2-n} (1 - r_\phi)^n = p_{2-n},$$
and identically $\bar{\Pr}[1 \mid 1] = \sum_\theta \Pr[\iota(\theta) \mid 0](1 - r_{\iota(\theta)}) = a$ and $\bar{\Pr}[0 \mid 1] = b$.

(2) Putting $w_\theta = \Pr[\theta \mid 0] = 2 \pi_\theta (1 - r_\theta)$, we have
$$p_1 - 2 p_2 = \sum_{\theta} w_\theta \bigl(2 r_\theta (1 - r_\theta) - 2 r_\theta^2\bigr) = 4 \sum_{\theta} \pi_\theta r_\theta (1 - r_\theta)(1 - 2 r_\theta).$$
Under $\theta \mapsto \iota(\theta)$, the factors $\pi_\theta$ and $r_\theta (1 - r_\theta)$ are invariant while $(1 - 2 r_\theta)$ negates; thus $p_1 - 2 p_2 = -(p_1 - 2 p_2)$, so $p_1 = 2 p_2$. Consequently,
$$b = \sum_{\theta} w_\theta r_\theta = \sum_{\theta} w_\theta r_\theta \bigl(r_\theta + (1 - r_\theta)\bigr) = p_2 + \frac{p_1}{2} = 2 p_2 = p_1,$$
and since $a + b = 1 = p_0 + p_1 + p_2$, we obtain $a = p_0 + p_2$.

(3) Using (2), $p_0 - p_2 = (p_0 + p_2) - 2 p_2 = a - b = \sum_\theta 2 \pi_\theta (1 - r_\theta)(1 - 2 r_\theta)$. Averaging this sum with its image under $\iota$ yields
$$p_0 - p_2 = \sum_{\theta} \pi_\theta \bigl[(1 - r_\theta)(1 - 2 r_\theta) + r_\theta (2 r_\theta - 1)\bigr] = \sum_{\theta} \pi_\theta (1 - 2 r_\theta)^2.$$
Every term is non-negative. If the sum were $0$, then $r_\theta = \frac{1}{2}$ for all $\theta$ with $\pi_\theta > 0$, contradicting non-constancy of $r_\theta$. Thus $p_0 - p_2 = a - b > 0$. $\blacksquare$

Note also that $a = p_0 + p_2 \ge p_0 - p_2 > 0$, $p_2 = \sum_\theta w_\theta r_\theta^2 \ge 0$, and $b = 2 p_2 \ge 0$.

---

## 3. Main Disproof Theorem

**Theorem.** *Let $N = 3$, $N_{\mathrm{col}} = 2$, $\bar{N} = 1$, and let $(\Theta, \Pr)$ be any symmetric finite-type distribution with non-constant $\Pr[1|\theta]$ on its support. Let $\Lambda > 0$. Then no function $\tau : \{0, 1\} \times \{0, 1, 2\} \to \mathbb{R}$ satisfies constraints (1)–(4) above (even if the strict inequalities $<$ in (3)–(4) are replaced by $\le$ provided $b > 0$, i.e., some type in the support has $0 < r_\theta < 1$, or if $\Lambda$ is replaced by $0$ while keeping strict $<$).*

*In particular, for every incentive-compatible mechanism $\tau$ (with $\Lambda > 0$) when $b > 0$, at least one of $s^{\mathrm{pos}}$ or $s^{\mathrm{neg}}$ is a strict Nash equilibrium for the two colluders.*

*Proof.* By the Lemma, constraints (1)–(2) read
$$-p_0 d_0 - p_1 d_1 - p_2 d_2 \ge \Lambda \tag{1}$$
$$p_2 d_0 + p_1 d_1 + p_0 d_2 \ge \Lambda, \tag{2}$$
while (3) is the disjunction of
$$a d_1 + b d_2 < 0 \tag{$3_0$} \qquad \text{or} \qquad b d_1 + a d_2 < 0, \tag{$3_1$}$$
and (4) is the disjunction of
$$a d_0 + b d_1 > 0 \tag{$4_0$} \qquad \text{or} \qquad b d_0 + a d_1 > 0. \tag{$4_1$}$$

Suppose for contradiction that $(d_0, d_1, d_2) \in \mathbb{R}^3$ satisfies (1), (2), one of $(3_0), (3_1)$, and one of $(4_0), (4_1)$. We eliminate all four branches by explicit non-negative linear combinations (Farkas certificates):

- **Branch $(3_0) \land (4_0)$:** Form $p_0 \cdot (1) + p_2 \cdot (2) + (p_0 - p_2) \cdot (4_0)$. Using $a = p_0 + p_2$ and $b = p_1$:
  - coeff. of $d_0$: $-p_0^2 + p_2^2 + (p_0 - p_2)(p_0 + p_2) = 0$;
  - coeff. of $d_1$: $-p_0 p_1 + p_2 p_1 + (p_0 - p_2) p_1 = 0$;
  - coeff. of $d_2$: $-p_0 p_2 + p_2 p_0 + 0 = 0$.
  Since $p_0 > p_2 \ge 0$, $p_0 - p_2 > 0$, and $p_0 + p_2 = a > 0$, summing the lower bounds yields
  $$0 \;>\; (p_0 + p_2)\Lambda = a \Lambda > 0$$
  (still $0 \ge a\Lambda > 0$ under weak $\ge 0$ in $(4_0)$, and $0 > 0$ under $\Lambda = 0$ with strict $> 0$), a contradiction.

- **Branch $(3_1) \land (4_1)$:** Form $p_2 \cdot (1) + p_0 \cdot (2) - (p_0 - p_2) \cdot (3_1)$:
  - coeff. of $d_0$: $-p_2 p_0 + p_0 p_2 + 0 = 0$;
  - coeff. of $d_1$: $-p_2 p_1 + p_0 p_1 - (p_0 - p_2) p_1 = 0$;
  - coeff. of $d_2$: $-p_2^2 + p_0^2 - (p_0 - p_2)(p_0 + p_2) = 0$.
  Since $-(3_1)$ gives $-(b d_1 + a d_2) > 0$ and $p_0 - p_2 > 0$, we obtain $0 > a \Lambda > 0$ (again contradicting weak $\ge 0$ for $\Lambda > 0$ and strict $> 0$ for $\Lambda = 0$).

- **Branch $(3_0) \land (4_1)$:** Adding $(1)$ and $(2)$ gives $(p_0 - p_2)(d_2 - d_0) \ge 2\Lambda$, while adding $(4_1)$ and $-(3_0)$ gives $b(d_0 - d_2) > 0$. Combining these with non-negative weights yields
  $$b \cdot \bigl((1) + (2)\bigr) + (p_0 - p_2) \cdot \bigl((4_1) - (3_0)\bigr) \;=\; 0 \;>\; 2 b \Lambda \ge 0$$
  (note $b \ge 0$ and $p_0 - p_2 > 0$, giving $0 > 0$ when $b = 0$ with strict inequalities, and $0 > 2 b \Lambda > 0$ whenever $b > 0$ even under weak inequalities!).

- **Branch $(3_1) \land (4_0)$:** Similarly, adding $(4_0)$ and $-(3_1)$ gives $a(d_0 - d_2) > 0$, so
  $$a \cdot \bigl((1) + (2)\bigr) + (p_0 - p_2) \cdot \bigl((4_0) - (3_1)\bigr) \;=\; 0 \;>\; 2 a \Lambda > 0,$$
  a contradiction (again holding under weak inequalities for $\Lambda > 0$ and under $\Lambda = 0$ for strict inequalities).

Finally, since (3) and (4) with $\le$ in place of $<$ cannot both hold for any IC mechanism $\tau$ with $\Lambda > 0$ (assuming $b > 0$, i.e., some type in the support has $0 < r_\theta < 1$), either both $\bar{\Pr}[0|o_i] d_1 + \bar{\Pr}[1|o_i] d_2 > 0$ for $o_i \in \{0, 1\}$ (making $s^{\mathrm{pos}}$ a strict NE for both colluders under every signal) or both $\bar{\Pr}[0|o_i] d_0 + \bar{\Pr}[1|o_i] d_1 < 0$ for $o_i \in \{0, 1\}$ (making $s^{\mathrm{neg}}$ a strict NE for both colluders under every signal). $\blacksquare$

---

## 4. Concrete Minimal Instance and Integer Farkas Certificates

Take $\Theta = \{\theta_0, \theta_1\}$, $\Pr[\theta_0] = \Pr[\theta_1] = \frac{1}{2}$, $\Pr[1|\theta_0] = \frac{1}{10}$, $\Pr[1|\theta_1] = \frac{9}{10}$ (satisfying every condition of §2: finite $\Theta$, distinct conditional probabilities $\frac{1}{10} \neq \frac{9}{10}$, strictly positive probabilities everywhere). Then:
$$\Pr[\theta_0 \mid 0] = \frac{9}{10}, \qquad \Pr[\theta_1 \mid 0] = \frac{1}{10},$$
$$p_0 = \frac{9}{10}\cdot\frac{81}{100} + \frac{1}{10}\cdot\frac{1}{100} = \frac{73}{100}, \qquad p_1 = \frac{9}{50} = \frac{18}{100}, \qquad p_2 = \frac{9}{100},$$
$$a = \frac{9}{10}\cdot\frac{9}{10} + \frac{1}{10}\cdot\frac{1}{10} = \frac{41}{50} = \frac{82}{100}, \qquad b = \frac{9}{50} = \frac{18}{100}, \qquad p_0 - p_2 = \frac{16}{25} = \frac{64}{100}.$$
Clearing the factor $100$, the four integer Farkas certificates are:
- $(3_0) \land (4_0)$: $73\cdot(1) + 9\cdot(2) + 64\cdot(4_0) \implies 0 > 82\Lambda$;
- $(3_1) \land (4_1)$: $9\cdot(1) + 73\cdot(2) - 64\cdot(3_1) \implies 0 > 82\Lambda$;
- $(3_0) \land (4_1)$: $9\cdot(1) + 9\cdot(2) + 32\cdot((4_1) - (3_0)) \implies 0 > 18\Lambda$;
- $(3_1) \land (4_0)$: $41\cdot(1) + 41\cdot(2) + 32\cdot((4_0) - (3_1)) \implies 0 > 82\Lambda$.

*(Illustration: the optimal IC mechanism from Proposition 3.1 sets $\tau(0, 0) = \tau(1, 2) = \frac{25}{16}\Lambda$ and all other payments to $0$, giving $d = (-\frac{25}{16}\Lambda, 0, \frac{25}{16}\Lambda)$. Under $s^{\mathrm{pos}}$, a colluder strictly prefers reporting $1$ over deviating to $0$ by $\frac{9}{32}\Lambda > 0$ when $o_i = 0$ and by $\frac{41}{32}\Lambda > 0$ when $o_i = 1$; symmetrically, $s^{\mathrm{neg}}$ is also a strict NE.)*

---

## 5. Boundary Remarks (Relation to Pareto-Optimality and Larger $N$)

1. **Conjunction ("AND") vs. Disjunction ("OR") Pareto-optimality (p. 230):** The prose introducing the three Pareto bullets states that the disjunctive constraints *"also specify inequalities for limiting the payoff received by a colluder below the expected payment of an honest reporter."* Under the literal conjunction reading (Unique NE *and* lower payoffs), infeasibility follows a fortiori from our Theorem. Under the weaker disjunction reading (analogous to eq. (10) on p. 226 and (12)–(13) on p. 231, requiring each lying strategy to be *either* not a NE *or* paid strictly less than $E[V(\bar{s}_i, \bar{s}_{-i})]$), the instance $q = \frac{1}{10}$ **is** feasible: taking $\tau(0, \cdot) = (10, 5, 0)$ and $\tau(1, \cdot) = (0, 0, 20)$ gives
   - $\mathrm{IC}_0 = \frac{32}{5} \ge 1$, $\mathrm{IC}_1 = \frac{64}{5} \ge 1$, and $E[V(\bar{s}_i, \bar{s}_{-i})] = \frac{57}{5} = 11.4$;
   - $s^{\mathrm{pos}}$ is not a NE (at $o_i = 0$, deviation gains $\frac{1}{2}$);
   - $s^{\mathrm{lie}}$ is not a NE (at $o_i = 0$, deviation gains $\frac{256}{125}$ under the factored formula and $\frac{16}{5}$ under the exact Bayesian joint distribution — verified in `verify.py`);
   - $s^{\mathrm{neg}}$ yields $V(s^{\mathrm{neg}} \mid 0) = \frac{91}{10} = 9.1 < \frac{57}{5}$ and $V(s^{\mathrm{neg}} \mid 1) = \frac{59}{10} = 5.9 < \frac{57}{5}$ (hence also ex-ante $E[V(s^{\mathrm{neg}})] = \frac{15}{2} < \frac{57}{5}$).
2. **Why random simulations missed the counterexample:** Continuous random sampling of priors and conditional probabilities has probability $0$ of landing on the symmetric hyperplane. Indeed, perturbing the prior to $\Pr[\theta_0] = \frac{51}{100}$ (keeping $\Pr[1|\theta_0] = \frac{1}{10}$, $\Pr[1|\theta_1] = \frac{9}{10}$) already admits a Unique-NE solution, e.g. $d = (\frac{217}{1000}, -1, \frac{23}{100})$ (verified with exact integers in `verify.py`).
3. **Larger $N$:** For $N = 4$, $N_{\mathrm{col}} = 3$, and the same symmetric distribution $q = \frac{1}{10}$, the mechanism $\tau(0, \cdot) = (1, 0, 1, 0)$, $\tau(1, \cdot) = (0, 1, 0, 1)$ ($d = (-1, 1, -1, 1)$) satisfies IC and eliminates all three symmetric lying NE ($s^{\mathrm{pos}}$, $s^{\mathrm{neg}}$, $s^{\mathrm{lie}}$). Note on $N \ge 4$: §3 (p. 218) assumes $N > 2$ (allowing $N = 3, N_{\mathrm{col}} = 2$), whereas §4.1.1 Prop. 4.1 (p. 221) and Prop. 4.2 (p. 222) require $N \ge 4$ specifically for *full* coalitions ($N_{\mathrm{col}} = N$), and the introduction (p. 212) informally remarks *"at least 4 reference reports."* Prop. 4.1's proof ($n_1 \neq 0, n_1 < n_2, n_2 \neq N - 1$) applies to full coalitions rather than partial coalitions ($N_{\mathrm{col}} < N$), and §4.3.1 omits any $N \ge 4$ restriction (though a reader carrying over Prop. 4.1's $N \ge 4$ or p. 212's remark to §4.3.1 would exclude $N = 3$; §4.4.1 treats $N = 4$ for asymmetric coalitions and §4.4.2 requires $N_{\mathrm{col}} \le N/2$ for dominant strategies).

---

## Scope and Non-Claims

- This disproof has **not** been externally peer-reviewed and has **not** been formalized in Lean 4 or another proof assistant.
- The counterexample refutes the **Unique-NE** optimization problem displayed in §4.3.1 (p. 230), the corresponding summary claim in §7 and Table 3 (p. 245), and a fortiori any conjunction (*"AND"*) reading of the Pareto-optimal modification on p. 230 requiring unique NE *and* payoffs strictly below $E[V(\bar{s}_i, \bar{s}_{-i})]$.
- Under the weaker **OR-Pareto** relaxation (allowing a lying NE provided its payoff is strictly below $E[V(\bar{s}_i, \bar{s}_{-i})]$, analogous to eq. (10) in §4.2.2 and (12)–(13) in §4.4.1), this counterexample does **not** refute feasibility: Section 5.1 gives an explicit witness $\tau(0, \cdot) = (10, 5, 0)$, $\tau(1, \cdot) = (0, 0, 20)$ for $q = \frac{1}{10}$ that satisfies IC ($\Lambda = 1$), eliminates $s^{\mathrm{pos}}$ and $s^{\mathrm{lie}}$, and makes $s^{\mathrm{neg}}$ strictly interim- and ex-ante-dominated by honest reporting.
- We do **not** claim infeasibility for $N \ge 4$ or for generic (non-symmetric) priors at $N = 3, N_{\mathrm{col}} = 2$ (both are observed feasible on concrete instances documented in Section 5 and `verify.py`).
- Regarding the minimum number of agents: §3 (p. 218) assumes $N > 2$ (allowing $N = 3, N_{\mathrm{col}} = 2$, whereas §2's running example uses $N = 2$). Proposition 4.1 (§4.1.1, p. 221) and Proposition 4.2 (p. 222) require $N \ge 4$ specifically for *full* coalitions ($N_{\mathrm{col}} = N$), and the introduction (p. 212) informally remarks *"at least 4 reference reports"*; Proposition 4.1's proof ($n_1 \neq 0, n_1 < n_2, n_2 \neq N - 1$) applies to full coalitions rather than partial coalitions ($N_{\mathrm{col}} < N$), and §4.3.1 omits any $N \ge 4$ constraint (though a reader who carries over Prop. 4.1's $N \ge 4$ or p. 212's remark to §4.3.1 would exclude $N = 3$; §4.4.1 treats $N = 4$ for asymmetric coalitions and §4.4.2 requires $N_{\mathrm{col}} \le N/2$ for dominant strategies).
- The `verify.py` script checks finite exact-integer instances and Farkas certificates; it is a sanity check and does not replace the general proof above.
