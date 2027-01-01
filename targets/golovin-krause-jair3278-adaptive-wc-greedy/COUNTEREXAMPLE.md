# Counterexample to the Greedy-Policy Clause of Golovin–Krause (2011), Section 5.2.3

- **Target:** [TARGET.md](TARGET.md) — D. Golovin and A. Krause, *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*, *Journal of Artificial Intelligence Research* **42** (2011), 427–486 (`doi:10.1613/jair.3278`), revised as `arXiv:1003.3967v5` (December 2017), Section 5.2.3 (p. 443).
- **Scope:** Refutes **Half 2** (the greedy-policy clause: *"and in particular whether the greedy policy has such an approximation guarantee"*) for unit-cost self-certifying instances of Adaptive Stochastic Min Cost Cover under the worst-case cost objective $c_{\mathrm{wc}}$. **Half 1** (whether *some* polynomial-time algorithm achieves a $\ln(Q/\eta)+1$ worst-case approximation on arbitrary adaptive-submodular self-certifying instances) is **not** settled here and remains open in [../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md](../golovin-krause-jair3278-adaptive-wc-cover/TARGET.md).
- **Novelty receipt:** [notes/novelty-g2-watch-3-20270101.md](notes/novelty-g2-watch-3-20270101.md) (copied from the parent target).
- **Verification label:** counterexample, verified by exact computation ([verify.py](verify.py), AST-audited pure integer / `Fraction` arithmetic, zero floating-point operations). Not externally peer-reviewed and not formalized in Lean 4.

---

## 1. Exact Problem Statement and Primary-Source Definitions

### Verbatim Open Question (Section 5.2.3, p. 443; `arXiv:1003.3967v5`, `greedyAlgorithm.tex`, L659–663)

With macro `\certifying` expanded to `self--certifying`:

> "It remains open to determine whether or not Adaptive Stochastic Min Cost Cover with the worst-case cost objective admits a $\ln(Q/\eta)+1$ approximation for self--certifying instances via a polynomial time algorithm, and in particular whether the greedy policy has such an approximation guarantee."

The wording is verbatim identical in the 2011 *JAIR* VoR and in the December 2017 revision `arXiv:1003.3967v5`.

### Exact Definitions from `arXiv:1003.3967v5`

Let $E$ be a finite ground set with unit costs, $O$ a finite outcome space, $p(\phi)$ a distribution over full realizations $\phi \in O^E$, and $f : 2^E \times O^E \to \mathbb{R}_{\ge 0}$ an objective function. For a partial realization $\psi \subseteq E \times O$ with domain $\mathrm{dom}(\psi)$, write $\phi \sim \psi$ if $\phi(e) = o$ for every $(e, o) \in \psi$, and let
$$\Delta(e \mid \psi) := \mathbb{E}\bigl[f(\mathrm{dom}(\psi) \cup \{e\}, \Phi) - f(\mathrm{dom}(\psi), \Phi) \mid \Phi \sim \psi\bigr].$$
For $\psi \subseteq \psi'$, the extended marginal benefit is
$$\Delta(e \mid \psi; \psi') := \mathbb{E}\bigl[f(\mathrm{dom}(\psi) \cup \{e\}, \Phi) - f(\mathrm{dom}(\psi), \Phi) \mid \Phi \sim \psi'\bigr].$$

1. **The adaptive greedy policy (`greedyAlgorithm.tex`, L4–27):** At each iteration with current observation $\psi$, the greedy policy $\pi_{\mathrm{greedy}}$ selects an item $e^* \in \arg\max_{e \notin \mathrm{dom}(\psi)} \Delta(e \mid \psi)$ maximizing **conditional expected marginal benefit** (not worst-case marginal gain $\Delta_{\mathrm{wc}}$), stopping once the quota $Q$ is achieved. For $\alpha \ge 1$, an $\alpha$-approximate greedy policy selects $e'$ with $\Delta(e' \mid \psi) \ge \alpha^{-1} \max_e \Delta(e \mid \psi)$.
2. **Adaptive & strong adaptive monotonicity (`termSubmodularity.tex`, `def:adapt-monotonicity`; `greedyAlgorithm.tex`, L470–483):** $f$ is *adaptive monotone* if $\Delta(e \mid \psi) \ge 0$ for all $\psi$ with $\Pr[\Phi \sim \psi] > 0$ and all $e \in E$. It is *strongly adaptive monotone* if, for all such $\psi$, all $e \notin \mathrm{dom}(\psi)$, and all $o \in O$ with $\Pr[\Phi(e) = o \mid \Phi \sim \psi] > 0$,
   $$\mathbb{E}[f(\mathrm{dom}(\psi), \Phi) \mid \Phi \sim \psi] \le \mathbb{E}[f(\mathrm{dom}(\psi) \cup \{e\}, \Phi) \mid \Phi \sim \psi, \Phi(e) = o].$$
3. **Adaptive & strong adaptive submodularity (`termSubmodularity.tex`, `def:adapt-submod`; `greedyAlgorithm.tex`, L508–523):** $f$ is *adaptive submodular* if $\Delta(e \mid \psi) \ge \Delta(e \mid \psi')$ for all $\psi \subseteq \psi'$ and all $e \in E \setminus \mathrm{dom}(\psi')$. It is *strongly adaptive submodular* if it is adaptive submodular and additionally $\Delta(e \mid \psi; \psi') \ge \Delta(e \mid \psi')$ for all $\psi \subseteq \psi'$ and $e \in E \setminus \mathrm{dom}(\psi')$.
4. **Self-certifying instances (`greedyAlgorithm.tex`, L430–464):** An instance $(f, p)$ is *self-certifying* if for all $\psi$ and all $\phi, \phi' \sim \psi$, $f(\mathrm{dom}(\psi), \phi) = f(E, \phi) \iff f(\mathrm{dom}(\psi), \phi') = f(E, \phi')$. By Proposition `prop:certifying`, this holds whenever there exist $Q$ and $g : 2^{E \times O} \to \mathbb{R}_{\ge 0}$ such that $f(E, \phi) = Q$ and $f(A, \phi) = g(\{(e, \phi(e)) : e \in A\})$ for all $A, \phi$.
5. **Parameters & Theorem 5.9 in the 2011 *JAIR* VoR (Theorem 14 in `arXiv:1003.3967v5`; `greedyAlgorithm.tex`, L595–623):** For $Q := \mathbb{E}[f(E, \Phi)]$, $\eta > 0$ satisfying $f(S, \phi) > f(E, \phi) - \eta \implies f(S, \phi) = f(E, \phi)$ for all $S, \phi$, and $\delta := \min_\phi p(\phi)$, Theorem 5.9 (2011 *JAIR* VoR, pp. 442–443; numbered Theorem 14 in `arXiv:1003.3967v5`) states that under adaptive monotonicity and adaptive submodularity alone (noting strong adaptive monotonicity and strong adaptive submodularity are not required for $c_{\mathrm{wc}}$), any $\alpha$-approximate greedy policy $\pi$ satisfies
   $$c_{\mathrm{wc}}(\pi) \le \alpha \, c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) \left(\ln\left(\frac{Q}{\delta\eta}\right) + 1\right),$$
   where $c_{\mathrm{wc}}(\pi) := \max_\phi |E(\pi, \phi)|$ and $\pi^*_{\mathrm{wc}}$ minimizes $c_{\mathrm{wc}}$ over all adaptive policies covering every realization.

---

## 2. Counterexample Family $\mathcal{I}_k$ (Uniform Prior over $5^k$ Realizations)

For every integer $k \ge 1$, define an instance $\mathcal{I}_k$ of unit-cost Adaptive Stochastic Min Cost Cover as follows:

- **Ground set:** $E_k := \{t_0, \dots, t_{k-1}, e_0, e_1\}$ ($|E_k| = k + 2$, unit costs).
- **Outcomes and mutually independent uniform prior:** Each "trap" item $t_i$ ($0 \le i < k$) has outcome space $\{0, 1, 2, 3, 4\}$ with uniform marginal $1/5$; each deterministic item $e_0, e_1$ has singleton outcome space $\{0\}$. Thus the support of full realizations is $\Phi_k := \{0, 1, 2, 3, 4\}^k \times \{0\} \times \{0\}$ of size $5^k$, and every realization $\phi \in \Phi_k$ has equal probability
  $$p(\phi) = \frac{1}{5^k}, \qquad \delta = \min_{\phi \in \Phi_k} p(\phi) = 5^{-k}.$$
- **Coverage sets and objective:** Define $C_{t_i}(o) := \{0, 1\}$ if $o \in \{0, 1, 2\}$ and $C_{t_i}(o) := \emptyset$ if $o \in \{3, 4\}$; define $C_{e_0}(0) := \{0\}$ and $C_{e_1}(0) := \{1\}$. Set
  $$f(S, \phi) := \left|\bigcup_{x \in S} C_x(\phi(x))\right| \in \{0, 1, 2\}.$$
  *(Shared outcome space $O^{E_k}$ equivalence: equivalently, $e_0, e_1$ may draw uniformly and independently from $O = \{0, 1, 2, 3, 4\}$ with constant coverage $C_{e_r}(o) := \{r\}$ for all $o \in O$, eliminating any zero-probability states so that $p(\phi) = 5^{-(k+2)} > 0$ strictly on all of $O^{E_k}$ with $\delta = 5^{-(k+2)}$; $f$, all conditional marginal gains, $c_{\mathrm{wc}}$, $c_{\mathrm{avg}}$, and consistency with Theorem 5.9 / Theorem 14 remain identical.)*

---

## 3. Theorem and Complete Proof for All $k \ge 1$

**Theorem.** For every integer $k \ge 1$, the instance $\mathcal{I}_k$ is a unit-cost, self-certifying instance of Adaptive Stochastic Min Cost Cover with mutually independent uniform prior ($p(\phi) = 5^{-k}$), $Q = 2$, $\eta = 1$, and $\delta = 5^{-k}$ that satisfies pointwise monotonicity, pointwise submodularity, adaptive monotonicity, strong adaptive monotonicity, adaptive submodularity, strong adaptive submodularity, minimal dependency, and worst-case submodularity. Under every tie-breaking rule (deterministic, adaptive, or randomized), the expected-marginal-gain adaptive greedy policy satisfies
$$c_{\mathrm{wc}}(\pi_{\mathrm{greedy}}) = k + 2, \qquad c_{\mathrm{avg}}(\pi_{\mathrm{greedy}}) = \frac{5}{3} + \frac{1}{3}\left(\frac{2}{5}\right)^k < 2,$$
whereas every optimal worst-case policy $\pi^*_{\mathrm{wc}}$ satisfies $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = 2$ and $c_{\mathrm{avg}}(\pi^*_{\mathrm{wc}}) = 2$. Consequently, for every $k \ge 2$,
$$\frac{c_{\mathrm{wc}}(\pi_{\mathrm{greedy}})}{c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})} = \frac{k + 2}{2} \ge 2 > \ln 2 + 1 = \ln\!\left(\frac{Q}{\eta}\right) + 1,$$
diverging as $\Omega(\ln(1/\delta))$ as $k \to \infty$ (matching the $\ln(Q/(\delta\eta)) + 1$ upper bound of Theorem 5.9 / Theorem 14 up to the constant factor $2\ln 5$).

### Proof

**Step 1: Parameters and self-certification.**
Since $e_0, e_1 \in E_k$ cover $\{0\}$ and $\{1\}$ respectively, $f(E_k, \phi) = 2$ for every $\phi \in \Phi_k$, so $Q = \mathbb{E}[f(E_k, \Phi)] = 2$. Because $f$ takes values in $\{0, 1, 2\}$, $f(S, \phi) > 2 - 1 = 1$ implies $f(S, \phi) = 2$, so $\eta = 1$ is valid. Defining $g(\psi) := \bigl|\bigcup_{(x, o) \in \psi} C_x(o)\bigr|$ gives $f(A, \phi) = g(\{(x, \phi(x)) : x \in A\})$ for all $A, \phi$; by Proposition `prop:certifying`, $\mathcal{I}_k$ is self-certifying (and satisfies minimal dependency).

**Step 2: Monotonicity, submodularity (standard and strong), and worst-case submodularity.**
For any fixed $\phi \in \Phi_k$, $S \mapsto f(S, \phi)$ is the cardinality of a union of sets, hence pointwise monotone and pointwise submodular. For any partial realization $\psi$, let $U(\psi) := \bigcup_{(x, o) \in \psi} C_x(o) \subseteq \{0, 1\}$; then $f(\mathrm{dom}(\psi), \phi) = |U(\psi)|$ for every $\phi \sim \psi$. By mutual independence of the uniform trap outcomes, for every $e \notin \mathrm{dom}(\psi)$:
$$\Delta(e \mid \psi) = \begin{cases} 0 & \text{if } |U(\psi)| = 2, \\ 3/5 & \text{if } |U(\psi)| = 1 \text{ and } e = t_i, \\ 1 & \text{if } |U(\psi)| = 1 \text{ and } e = e_r, \\ 6/5 & \text{if } U(\psi) = \emptyset \text{ and } e = t_i, \\ 1 & \text{if } U(\psi) = \emptyset \text{ and } e = e_r. \end{cases}$$
(Here $r \in \{0, 1\}$ corresponds to the uncovered element when $|U(\psi)| = 1$.) Every value is nonnegative, giving adaptive monotonicity. For any extension $\psi \subseteq \psi'$, we have $U(\psi) \subseteq U(\psi')$ deterministically:
- *Strong adaptive monotonicity:* $\mathbb{E}[f(\mathrm{dom}(\psi), \Phi) \mid \Phi \sim \psi] = |U(\psi)| \le |U(\psi')| = \mathbb{E}[f(\mathrm{dom}(\psi) \cup \{j\}, \Phi) \mid \Phi \sim \psi, \Phi(j) = o]$ for every $j \notin \mathrm{dom}(\psi)$ and valid outcome $o$.
- *Adaptive submodularity:* $\Delta(e \mid \psi) \ge \Delta(e \mid \psi')$ for all $e \notin \mathrm{dom}(\psi')$, because $6/5 > 3/5 > 0$ for traps and $1 \ge 1 > 0$ for $e_0, e_1$.
- *Strong adaptive submodularity:* For all $\psi \subseteq \psi'$, $e \notin \mathrm{dom}(\psi')$, and $\phi \sim \psi'$, pointwise submodularity yields $f(\mathrm{dom}(\psi) \cup \{e\}, \phi) - f(\mathrm{dom}(\psi), \phi) \ge f(\mathrm{dom}(\psi') \cup \{e\}, \phi) - f(\mathrm{dom}(\psi'), \phi)$; taking expectation over $\Phi \sim \psi'$ gives $\Delta(e \mid \psi; \psi') \ge \Delta(e \mid \psi')$.
- *Worst-case submodularity:* Define $\Delta_{\mathrm{wc}}(e \mid \psi) := \min_o [g(\psi \cup \{(e, o)\}) - g(\psi)]$. For every trap $t_i \notin \mathrm{dom}(\psi)$, outcome $o = 3$ yields $\Delta_{\mathrm{wc}}(t_i \mid \psi) = 0$; for $e_r \notin \mathrm{dom}(\psi)$, $\Delta_{\mathrm{wc}}(e_r \mid \psi) = \mathbf{1}[r \notin U(\psi)]$. Both are nonnegative and non-increasing in $U(\psi)$, so worst-case monotonicity and worst-case submodularity hold.

**Step 3: Exact cost of $\pi_{\mathrm{greedy}}$ and $\pi^*_{\mathrm{wc}}$.**
Consider the realization $\phi^* := (3, 3, \dots, 3, 0, 0) \in \Phi_k$, which has probability $p(\phi^*) = 5^{-k} > 0$. By induction on $m = 0, 1, \dots, k - 1$, suppose the first $m$ queries of $\pi_{\mathrm{greedy}}$ on $\phi^*$ are distinct traps. Each returns outcome $3$ ($C_{t_i}(3) = \emptyset$), so the current observation $\psi_m$ has $U(\psi_m) = \emptyset$, and $k - m \ge 1$ traps remain unqueried. Every remaining trap has $\Delta(t_i \mid \psi_m) = 6/5$, strictly exceeding $\Delta(e_0 \mid \psi_m) = \Delta(e_1 \mid \psi_m) = 1$ by margin $1/5$. Hence regardless of how ties among the remaining traps are broken (deterministically, adaptively, or randomly), query $m + 1$ must be another trap. After step $k$, all $k$ traps have returned $3$ ($U(\psi_k) = \emptyset$), and only $e_0, e_1$ remain, each with gain $1$. Querying either covers one element ($|U(\psi_{k+1})| = 1$), leaving the other element uncovered with gain $1$, so greedy queries the final item at step $k + 2$ and stops. Thus $c_{\mathrm{wc}}(\pi_{\mathrm{greedy}}) \ge k + 2$, and since $|E_k| = k + 2$, we have $c_{\mathrm{wc}}(\pi_{\mathrm{greedy}}) = k + 2$.

For the expected cost of $\pi_{\mathrm{greedy}}$, note that on every realization the greedy policy queries the traps sequentially until some trap returns an outcome in $\{0, 1, 2\}$ (probability $3/5$ independently each time), or else queries both $e_0$ and $e_1$ after all $k$ traps fail (probability $(2/5)^k$). Thus the $i$-th trap ($0 \le i < k$) is queried with probability $(2/5)^i$, and each of $e_0, e_1$ is queried with probability $(2/5)^k$, yielding
$$c_{\mathrm{avg}}(\pi_{\mathrm{greedy}}) = \sum_{i=0}^{k-1} \left(\frac{2}{5}\right)^i + 2\left(\frac{2}{5}\right)^k = \frac{5}{3}\left(1 - \left(\frac{2}{5}\right)^k\right) + 2\left(\frac{2}{5}\right)^k = \frac{5}{3} + \frac{1}{3}\left(\frac{2}{5}\right)^k \le \frac{9}{5} < 2.$$

For $\pi^*_{\mathrm{wc}}$, the oblivious policy querying $e_0$ then $e_1$ reaches $f(\{e_0, e_1\}, \phi) = 2$ on every $\phi \in \Phi_k$, so $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) \le 2$. Conversely, no $1$-query policy covers all realizations: querying $e_0$ leaves $\{1\}$ uncovered ($f = 1$), querying $e_1$ leaves $\{0\}$ uncovered ($f = 1$), and querying any trap $t_i$ yields $f = 0$ on $\phi^*$. Hence $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = 2$. Moreover, **every** policy $\pi$ achieving $c_{\mathrm{wc}}(\pi) = 2$ satisfies $|E(\pi, \phi)| = 2$ on every realization $\phi \in \Phi_k$ (and thus $c_{\mathrm{avg}}(\pi) = 2$, strictly worse in expectation than $\pi_{\mathrm{greedy}}$): the first query cannot be a trap $t_i$, because on $\phi^*$ it returns outcome $3$ leaving $U = \emptyset$, from which no single second query covers both $0$ and $1$ across all realizations (any remaining trap fails on $\phi^*$, while $e_r$ leaves $1 - r$ uncovered); hence the first query must be a deterministic item $e_r$ ($r \in \{0, 1\}$), whose outcome is constant and leaves $1 - r$ uncovered ($f = 1$), forcing the second query to be fixed across all realizations — and it cannot be a trap (which leaves $1 - r$ uncovered on $\phi^*$), so it must be $e_{1-r}$ on every $\phi \in \Phi_k$.

**Step 4: Asymptotic separation and consistency with Theorem 5.9 (Theorem 14 in `arXiv:1003.3967v5`).**
Since $e > 1 + 1 + 1/2 = 5/2 > 2$, we have $\ln 2 < 1$, hence $\ln(Q/\eta) + 1 = \ln 2 + 1 < 2$. For every $k \ge 2$,
$$\frac{c_{\mathrm{wc}}(\pi_{\mathrm{greedy}})}{c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})} = \frac{k + 2}{2} \ge 2 > \ln\!\left(\frac{Q}{\eta}\right) + 1,$$
and since $\ln(1/\delta) = k \ln 5$, the ratio equals $\frac{1}{2\ln 5}\ln(1/\delta) + 1 = \Omega(\ln(1/\delta))$. Because $e = 1 + 1 + \sum_{j \ge 2} 1/j! \le 2 + \sum_{j \ge 2} 2^{-(j-1)} = 3 < 5$, we have $\ln 5 > 1$, so the upper bound of Theorem 5.9 (2011 *JAIR* VoR) / Theorem 14 (`arXiv:1003.3967v5`) satisfies
$$c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})\left(\ln\!\left(\frac{Q}{\delta\eta}\right) + 1\right) = 2(k \ln 5 + \ln 2 + 1) > 2(k + 1) \ge k + 2 = c_{\mathrm{wc}}(\pi_{\mathrm{greedy}})$$
for every $k \ge 1$. $\square$

*Remark (approximate greedy):* Because the strict margin is $\Delta(t_i \mid \psi_m) / \Delta(e_r \mid \psi_m) = 6/5$, every $\alpha$-approximate greedy policy with $1 \le \alpha < 6/5$ is likewise forced to query all $k$ traps first and incurs $c_{\mathrm{wc}} = k + 2$. (Note that replacing $5$ by any integer $m \ge 3$ with $m - 1$ covering outcomes pushes this ratio to $2(m-1)/m$, arbitrarily close to $2$.)

---

## 4. Relation to Subsequent Literature and Exact Scope

This is an elementary counterexample settling specifically the **expected-marginal-gain greedy-policy clause (Half 2)** of Golovin and Krause (2011) §5.2.3. It contrasts cleanly with the post-2011 literature:

1. **Jing Yuan and Shaojie Tang**, *"Worst-Case Adaptive Submodular Cover"*, *AAMAS* 2023 (`arXiv:2210.13694v3`): studies the **worst-case-marginal-gain** greedy policy $\pi^g_{\mathrm{wc}}$ maximizing $\Delta_{\mathrm{wc}}(e \mid \psi)$ (requiring no prior) and proves $c_{\mathrm{wc}}(\pi^g_{\mathrm{wc}}) \le (\ln(Q/\eta) + 1) c^*$ under worst-case monotonicity, worst-case submodularity, and minimal dependency. It does not analyze or refute Golovin and Krause's expected-gain $\pi_{\mathrm{greedy}}$; on $\mathcal{I}_k$ itself, $\Delta_{\mathrm{wc}}(e_r \mid \psi) = 1 > 0 = \Delta_{\mathrm{wc}}(t_i \mid \psi)$, so $\pi^g_{\mathrm{wc}}$ achieves the optimal worst-case cost $2$. Thus Half 1 is settled on the *worst-case submodular* subclass, while general (non-worst-case-submodular) adaptive-submodular self-certifying instances remain open.
2. **Lisa Hellerstein, Devorah Kletenik, and Srinivasan Parthasarathy**, *"A Tight Bound for Stochastic Submodular Cover"*, *JAIR* **71** (2021), 347–370 (`doi:10.1613/jair.1.12368`, `arXiv:2102.01149`): restores $(\ln(Q/\eta) + 1)$ and $H(Q)$ bounds for the **expected cost** $c_{\mathrm{avg}}$ under independent item states (addressing the flaw of Nan and Saligrama, *IEEE Trans. Information Theory* **63**(11):7612–7614, 2017, in Theorem 5.8). It does not treat $c_{\mathrm{wc}}$ or §5.2.3.
3. **Hessa Al-Thani, Yubing Cui, Blake Harris, and Viswanath Nagarajan**, *"Minimum Cost Adaptive Submodular Cover"*, *FOCS* 2024 / *Mathematics of Operations Research* (`doi:10.1287/moor.2024.0548`; building on the earlier 3-author preprint by Hessa Al-Thani, Yubing Cui, and Viswanath Nagarajan, `arXiv:2208.08351v2`, without Harris): analyzes $c_{\mathrm{avg}}$ ($4(1 + \ln Q)$) and fixed $p$-th moments ($p \ge 1$), not $c_{\mathrm{wc}}$ ($p = \infty$) or §5.2.3.
4. **Blake Harris and Viswanath Nagarajan**, *"Lower Bound on the Greedy Approximation Ratio for Adaptive Submodular Cover"*, `arXiv:2405.14995v1` (2024): gives lower bounds for the **expected cost** $c_{\mathrm{avg}}$ (refuting the $(1 + \ln Q)^2$ upper bound of Theorem 40 in `arXiv:1003.3967v5`), not $c_{\mathrm{wc}}$ or §5.2.3.

---

## 5. Exact Verification

Command:
```text
PYTHONHASHSEED=1 .venv/bin/python -u -B -W error targets/golovin-krause-jair3278-adaptive-wc-greedy/verify.py
```

Verbatim stdout (exit code `0`, identical for `PYTHONHASHSEED=1, 2, 3`, zero warnings, no `__pycache__`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'fractions', 'itertools', 'signal', 'sys'] nodes=3202
UNIFORM_5K k=1 n_rlz=5 n_psi=24 n_ext=44 n_pairs=99 orders=2 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=3 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=9/5
UNIFORM_5K k=2 n_rlz=25 n_psi=144 n_ext=384 n_pairs=1089 orders=4 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=4 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=43/25
UNIFORM_5K k=3 n_rlz=125 n_psi=864 n_ext=3024 n_pairs=0 orders=12 AM=True AS=True SAM=True SAS=True CERT=True WC_SUBMOD=True MARGIN=1/5 GREEDY_WC=5 OPT_WC=2 WC_GREEDY_YT23=2 GREEDY_AVG=211/125
UNIFORM_5K_SIM k=4 n_rlz=625 GREEDY_WC=6 OPT_WC=2 GREEDY_AVG=1047/625
BOUNDS_CHECK e_lb=5/2>2 e_ub=3<5 RATIO_GT_LN2P1_FROM_K=2 AVG_LT_2_ALL_K=True THM59_CONSISTENT=True
ALL_GOLOVIN_HALF2_CHECKS_PASSED
```

*(Note: `n_pairs=99` for `k=1` and `n_pairs=1089` for `k=2` check all ordered pairs $\psi \subseteq \psi'$; `k=3` sets `n_pairs=0` and instead checks all `3024` one-step extensions plus exact closed-form equality of $\Delta(e \mid \psi)$ across all `864` partial realizations; pointwise checks cover all $2^k$ binary trap-indicator equivalence classes; `UNIFORM_5K_SIM` at `k=4` simulates all `625` realizations using that closed-form conditional gain; and `orders = 2 * k!` exhausts every permutation of traps and deterministic items.)*
