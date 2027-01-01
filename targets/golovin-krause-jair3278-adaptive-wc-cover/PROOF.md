# Hardness of Worst-Case Approximation for Self-Certifying Adaptive Stochastic Min Cost Cover

- **Target:** [TARGET.md](TARGET.md) — Daniel Golovin and Andreas Krause, *Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization*, *Journal of Artificial Intelligence Research* **42** (2011), 427–486 (`doi:10.1613/jair.3278`), revised as `arXiv:1003.3967v5` (December 2017), Section 5.2.3 (p. 443).
- **Scope:** Settles **Half 1** of the Section 5.2.3 open problem (whether *any* polynomial-time algorithm achieves a $\ln(Q/\eta)+1$ worst-case approximation for unit-cost self-certifying Adaptive Stochastic Min Cost Cover under $c_{\mathrm{wc}}$) in the **negative** assuming $\mathsf{P} \neq \mathsf{NP}$ (and assuming $\mathsf{NP} \not\subseteq \mathsf{DTIME}(n^{O(\log\log n)})$ via Feige 1998). Together with the unconditional refutation of **Half 2** (the expected-gain greedy-policy clause) in [../golovin-krause-jair3278-adaptive-wc-greedy/COUNTEREXAMPLE.md](../golovin-krause-jair3278-adaptive-wc-greedy/COUNTEREXAMPLE.md), this completes the resolution of Section 5.2.3.
- **Verification label:** written proof, accompanied by an exact-arithmetic small-case verification script ([verify.py](verify.py)). Not externally peer-reviewed and not formalized in Lean 4.

---

## 1. Exact Problem Statement and Primary-Source Definitions

### Verbatim Open Question (`arXiv:1003.3967v5`, `greedyAlgorithm.tex`, L659–663; *JAIR* **42**, p. 443)

With macro `\certifying` expanded to `self--certifying`, both the 2011 *JAIR* VoR and the December 2017 revision `arXiv:1003.3967v5` state verbatim:

> "It remains open to determine whether or not Adaptive Stochastic Min Cost Cover with the worst-case cost objective admits a $\ln(Q/\eta)+1$ approximation for self--certifying instances via a polynomial time algorithm, and in particular whether the greedy policy has such an approximation guarantee."

### Primary-Source Definitions (`arXiv:1003.3967v5`)

Let $E$ be a finite ground set of unit-cost items, $O$ a finite outcome space, $p(\phi) = \Pr[\Phi = \phi]$ a prior distribution over realizations $\phi : E \to O$ with positive-probability support $\Phi^+ := \{\phi \in O^E : p(\phi) > 0\}$ and minimum probability $\delta := \min_{\phi \in \Phi^+} p(\phi)$, and $f : 2^E \times O^E \to \mathbb{R}_{\ge 0}$ an objective function. For a partial realization $\psi \subseteq E \times O$ with domain $\mathrm{dom}(\psi)$, write $\phi \sim \psi$ if $\phi(e) = o$ for all $(e, o) \in \psi$, and let
$$\Delta(e \mid \psi) := \mathbb{E}\bigl[f(\mathrm{dom}(\psi) \cup \{e\}, \Phi) - f(\mathrm{dom}(\psi), \Phi) \mid \Phi \sim \psi\bigr]$$
and, for $\psi \subseteq \psi'$,
$$\Delta(e \mid \psi; \psi') := \mathbb{E}\bigl[f(\mathrm{dom}(\psi) \cup \{e\}, \Phi) - f(\mathrm{dom}(\psi), \Phi) \mid \Phi \sim \psi'\bigr].$$

1. **Monotonicity and submodularity (`greedyAlgorithm.tex`, L470–523; `appendix.tex`, `lem:pointwise-submod`):**
   - $f$ is *adaptive monotone* w.r.t. $p$ if $\Delta(e \mid \psi) \ge 0$ for all reachable $\psi$ ($\Pr[\Phi \sim \psi] > 0$) and $e \in E$. It is *strongly adaptive monotone* if $\mathbb{E}[f(\mathrm{dom}(\psi), \Phi) \mid \Phi \sim \psi] \le \mathbb{E}[f(\mathrm{dom}(\psi) \cup \{e\}, \Phi) \mid \Phi \sim \psi, \Phi(e) = o]$ for all reachable $\psi$, $e \notin \mathrm{dom}(\psi)$, and $o \in O$ with $\Pr[\Phi(e) = o \mid \Phi \sim \psi] > 0$.
   - $f$ is *adaptive submodular* w.r.t. $p$ if $\Delta(e \mid \psi) \ge \Delta(e \mid \psi')$ for all reachable $\psi \subseteq \psi'$ and $e \in E \setminus \mathrm{dom}(\psi')$. It is *strongly adaptive submodular* if it is adaptive submodular and $\Delta(e \mid \psi; \psi') \ge \Delta(e \mid \psi')$ for all reachable $\psi \subseteq \psi'$ and $e \in E \setminus \mathrm{dom}(\psi')$. By Lemma `lem:pointwise-submod` (`appendix.tex`, L644–662), adaptive submodularity plus *pointwise submodularity* ($S \mapsto f(S, \phi)$ submodular for every $\phi \in \Phi^+$) implies strong adaptive submodularity.
2. **Self-certifying instances and minimal dependency (`greedyAlgorithm.tex`, L430–464):**
   An instance $(f, p)$ is *self-certifying* if for all $\phi, \phi' \in \Phi^+$ and $\psi$ with $\phi, \phi' \sim \psi$, $f(\mathrm{dom}(\psi), \phi) = f(E, \phi) \iff f(\mathrm{dom}(\psi), \phi') = f(E, \phi')$. By Proposition `prop:certifying`, this holds whenever there exist $Q \in \mathbb{R}_{\ge 0}$ and $g : 2^{E \times O} \to \mathbb{R}_{\ge 0}$ such that $f(E, \phi) = Q$ for all $\phi \in \Phi^+$ and $f(A, \phi) = g(\{(e, \phi(e)) : e \in A\})$ for all $A \subseteq E$ and $\phi \in \Phi^+$ (minimal dependency). The threshold gap $\eta > 0$ satisfies $f(S, \phi) > f(E, \phi) - \eta \implies f(S, \phi) = f(E, \phi)$ for all $S \subseteq E, \phi \in \Phi^+$.
3. **Worst-case cost objective (`probstat.tex`, L60, L104–117; `greedyAlgorithm.tex`, L595; `appendix.tex`, L622–635):**
   A deterministic policy $\pi$ maps partial realizations to the next item $\pi(\psi) \in E \setminus \mathrm{dom}(\psi)$ (represented as a decision tree $T^\pi$), selecting item set $E(\pi, \phi)$ under realization $\phi$. Coverage is all-or-nothing (`appendix.tex`, L622–635): $\pi$ covers $f$ if $f(E(\pi, \phi), \phi') = f(E, \phi')$ for all $\phi \in \Phi^+$ and $\phi' \sim \psi(\pi, \phi)$ (equivalently, $f(E(\pi, \phi), \phi) = Q$ for all $\phi \in \Phi^+$ on self-certifying instances). Its worst-case cost is
   $$c_{\mathrm{wc}}(\pi) := \max_{\phi \in \Phi^+} |E(\pi, \phi)|$$
   (equivalently, the depth of the deepest leaf in $T^\pi$), and $\pi^*_{\mathrm{wc}}$ minimizes $c_{\mathrm{wc}}$ over all covering policies. For a randomized policy $\pi = \{\pi_r\}$ with worst-case cost guarantee over both realizations and internal randomness, $c_{\mathrm{wc}}(\pi) := \max_{\phi \in \Phi^+, r} |E(\pi_r, \phi)|$.
4. **Succinct polynomial-time representation:**
   Consistent with Golovin–Krause's stochastic-covering applications (Stochastic Submodular Coverage §7, Adaptive Viral Marketing §8, and the hardness construction of §12 / `thm:hardness` in `appendix.tex`), an instance $(E, O, f, p)$ may have $|\Phi^+|$ exponential in $|E|$ while being specified in polynomial size with polynomial-time evaluation, probability, marginal-benefit, and conditional-sampling oracles.

---

## 2. The Set Cover Reduction $\mathcal{I}(U, \mathcal{S})$

Let $(U, \mathcal{S})$ be any unit-cost Set Cover instance with finite nonempty universe $U$ ($N := |U| \ge 1$) and set family $\mathcal{S} = \{S_1, \dots, S_{m_0}\} \subseteq 2^U$ satisfying $\bigcup_{i=1}^{m_0} S_i = U$, with optimum $\mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S})$.

1. **Ground set (doubling so every hyperedge has size $\ge 2$):**
   Define $E := \{(i, b) : i \in \{1, \dots, m_0\},\, b \in \{0, 1\}\}$ ($m := |E| = 2m_0$, unit costs $c \equiv 1$), ordered lexicographically. For each $u \in U$, define its incidence hyperedge and minimum element
   $$H_u := \{(i, b) \in E : u \in S_i\}, \qquad e^*(u) := \min H_u.$$
   Because $\bigcup_{i=1}^{m_0} S_i = U$, every $u \in U$ satisfies $|H_u| \ge 2$. A subset $T \subseteq E$ hits every $H_u$ ($T \cap H_u \neq \emptyset$ for all $u \in U$) if and only if $\{i : (i, 0) \in T \text{ or } (i, 1) \in T\}$ is a Set Cover of $(U, \mathcal{S})$. Hence the minimum hitting-set size of $(E, \{H_u\}_{u \in U})$ equals $\mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S})$.

2. **Outcome space and coverage objective:**
   Set
   $$O := \{0, F\} \cup \bigl(\{A, B\} \times U\bigr), \qquad |O| = 2N + 2.$$
   Define $C : O \to 2^{\{A, B\}}$ by $C(0) := \emptyset$, $C((A, u)) := \{A\}$, $C((B, u)) := \{B\}$, and $C(F) := \{A, B\}$. Set
   $$f(S, \phi) := \left|\bigcup_{e \in S} C(\phi(e))\right| \in \{0, 1, 2\}, \qquad g(\psi) := \left|\bigcup_{(e, o) \in \psi} C(o)\right|.$$

3. **Support $\Phi^+$ and uniform prior $p$:**
   For each $u \in U$ and each subset $R \subseteq E \setminus H_u$, define the realization $\phi_{u, R} : E \to O$ by
   $$\phi_{u, R}(e) := \begin{cases} (A, u) & \text{if } e = e^*(u), \\ (B, u) & \text{if } e \in H_u \setminus \{e^*(u)\}, \\ F & \text{if } e \in R, \\ 0 & \text{if } e \in (E \setminus H_u) \setminus R. \end{cases}$$
   Since $|H_u| \ge 2$, the element $u$ is uniquely recovered from $\phi_{u, R}(e^*(u)) = (A, u)$ (in fact from any $e$ with $\phi_{u, R}(e) \in \{A, B\} \times U$), and $R = \{e \in E : \phi_{u, R}(e) = F\}$. Therefore $(u, R) \mapsto \phi_{u, R}$ is injective, and the support $\Phi^+ := \{\phi_{u, R} : u \in U,\, R \subseteq E \setminus H_u\}$ has exact cardinality
   $$M := |\Phi^+| = \sum_{u \in U} 2^{m - |H_u|} \le N \cdot 2^{m - 2}$$
   (with equality $M = N$ in the degenerate case $S_i = U$ for all $i$). Define $p$ to be the **uniform distribution** over $\Phi^+$:
   $$p(\phi_{u, R}) := \frac{1}{M} \qquad \forall \phi_{u, R} \in \Phi^+, \qquad \delta = \frac{1}{M}.$$
   *(Remark: the non-uniform prior $p'(\phi_{u, R}) := \frac{1}{N \cdot 2^{m - |H_u|}}$, which places uniform marginal $1/N$ on $u \in U$, satisfies Lemmas 1–3 identically; the uniform prior $1/M$ is strictly stronger.)*

---

## 3. Structural Properties, Exact Oracles, and Cost Equivalence

### Lemma 1 (Parameters, Self-Certification, and Strong Adaptive Monotonicity / Submodularity)
For every Set Cover instance $(U, \mathcal{S})$ with $\bigcup_{i=1}^{m_0} S_i = U$, the instance $\mathcal{I}(U, \mathcal{S}) = (E, O, f, p)$ satisfies:
1. $f(E, \phi) = 2$ for every $\phi \in \Phi^+$, so $Q = 2$ and $\eta = 1$;
2. minimal dependency, self-certification (`prop:certifying`), pointwise monotonicity, pointwise submodularity, and strong adaptive monotonicity;
3. adaptive submodularity and strong adaptive submodularity (`lem:pointwise-submod`);
4. whenever $\mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) \ge 2$, $\mathcal{I}(U, \mathcal{S})$ violates worst-case submodularity (with $\Delta_{\mathrm{wc}}(e \mid \emptyset) = 0$ for every $e \in E$).

**Proof.**
*(1)–(2)* For any $\phi_{u, R} \in \Phi^+$, since $|H_u| \ge 2$, $e^*(u)$ yields $(A, u)$ and any $e' \in H_u \setminus \{e^*(u)\}$ yields $(B, u)$, so $f(E, \phi_{u, R}) = |\{A, B\}| = 2$. Because $\mathrm{range}(f) = \{0, 1, 2\}$, $f(S, \phi) > 2 - 1$ implies $f(S, \phi) = 2$, so $\eta = 1$. For every fixed $\phi \in O^E$, $S \mapsto |\bigcup_{e \in S} C(\phi(e))|$ is a coverage cardinality function, hence pointwise monotone and pointwise submodular. Throughout Golovin–Krause (consistent with $\delta := \min_\phi p(\phi) > 0$ and `probstat.tex` L110), "for all $\phi$" quantifiers range over positive-probability realizations $\phi \in \Phi^+$ (zero-probability tuples in $O^E \setminus \Phi^+$, such as $\phi \equiv 0$, need not satisfy $f(E, \phi) = 2$). Since $f(S, \phi) = g(\{(e, \phi(e)) : e \in S\})$ and $f(E, \phi) = 2$ for every $\phi \in \Phi^+$, Proposition `prop:certifying` establishes self-certification, minimal dependency holds directly, and pointwise monotonicity gives strong adaptive monotonicity: $g(\psi) \le g(\psi \cup \{(e, o)\})$.

*(3)* Let $\psi$ be any reachable partial realization ($\Pr[\Phi \sim \psi] > 0$). Partition $\psi$ into $T_0 := \{e : (e, 0) \in \psi\}$, $T_F := \{e : (e, F) \in \psi\}$, and $T_{AB} := \{(e, o) \in \psi : o \in \{A, B\} \times U\}$, and let $U(\psi) := \bigcup_{(e, o) \in \psi} C(o) \subseteq \{A, B\}$. We evaluate $\Delta(e \mid \psi)$ in closed form for every $e \in E \setminus \mathrm{dom}(\psi)$:

- **Case 1 ($U(\psi) = \emptyset$):** Then $T_F = T_{AB} = \emptyset$, $\psi = \{(x, 0) : x \in T_0\}$, and $\phi_{u, R} \sim \psi$ iff $H_u \cap T_0 = \emptyset$ and $R \subseteq E \setminus (H_u \cup T_0)$. Fix any consistent $u \in U$ ($H_u \cap T_0 = \emptyset$). Under the uniform prior $1/M$, conditioned on $u$ and $\Phi \sim \psi$, the subset $R$ is uniform on $2^{E \setminus (H_u \cup T_0)}$:
  - if $e \in H_u$, then $\phi_{u, R}(e) \in \{(A, u), (B, u)\}$ deterministically, yielding marginal gain $1$;
  - if $e \notin H_u$, then $e \in E \setminus (H_u \cup T_0)$, so $\phi_{u, R}(e)$ equals $F$ (gain $2$) with probability $1/2$ and $0$ (gain $0$) with probability $1/2$, yielding conditional expected gain $\frac{1}{2} \cdot 2 + \frac{1}{2} \cdot 0 = 1$.
  By the law of total expectation over consistent $u$, $\Delta(e \mid \psi) = 1$ for every $e \notin \mathrm{dom}(\psi)$.

- **Case 2 ($|U(\psi)| = 1$):** Then $T_F = \emptyset$ and $T_{AB} \neq \emptyset$. Since $\Pr[\Phi \sim \psi] > 0$, every pair in $T_{AB}$ carries the same label $u \in U$, uniquely fixing $u$, and conditioned on $\Phi \sim \psi$, $R$ is uniform over $2^{(E \setminus H_u) \setminus T_0}$ (mutually independent fair coins on $(E \setminus H_u) \setminus T_0$). For any $e \notin \mathrm{dom}(\psi)$:
  - if $e \notin H_u$, $\phi_{u, R}(e)$ is $F$ (marginal gain $2 - 1 = 1$) w.p. $1/2$ and $0$ (gain $0$) w.p. $1/2$, giving $\Delta(e \mid \psi) = 1/2$;
  - if $U(\psi) = \{A\}$ and $e \in H_u$, then $e^*(u) \in \mathrm{dom}(\psi)$ so $e \in H_u \setminus \{e^*(u)\}$ gives $(B, u)$ deterministically, hence $\Delta(e \mid \psi) = 1$;
  - if $U(\psi) = \{B\}$ and $e \in H_u$, then $\Delta(e \mid \psi) = 1$ if $e = e^*(u)$ (gives $(A, u)$) and $\Delta(e \mid \psi) = 0$ if $e \in H_u \setminus \{e^*(u)\}$ (gives $(B, u)$, already covered).

- **Case 3 ($|U(\psi)| = 2$):** $g(\psi) = 2 = Q$, so $\Delta(e \mid \psi) = 0$ for every $e \notin \mathrm{dom}(\psi)$.

Now verify $\Delta(e \mid \psi) \ge \Delta(e \mid \psi')$ for all reachable $\psi \subseteq \psi'$ and $e \in E \setminus \mathrm{dom}(\psi')$:
- If $U(\psi) = \emptyset$, then $\Delta(e \mid \psi) = 1 \ge \Delta(e \mid \psi')$, because $\Delta(e \mid \psi') \in \{0, 1/2, 1\}$ in all cases.
- If $|U(\psi)| = 1$, then $U(\psi) \subseteq U(\psi')$: either $|U(\psi')| = 2$ ($\Delta(e \mid \psi') = 0 \le \Delta(e \mid \psi)$) or $U(\psi') = U(\psi)$ with the same uniquely fixed $u$, in which case the closed-form formula depends solely on $(U(\psi), u, e)$ and gives $\Delta(e \mid \psi') = \Delta(e \mid \psi)$.
- If $|U(\psi)| = 2$, then $|U(\psi')| = 2$ and $\Delta(e \mid \psi) = 0 = \Delta(e \mid \psi')$.

Hence $f$ is adaptive submodular. Because $f$ is also pointwise submodular, Lemma `lem:pointwise-submod` (`appendix.tex`, L644–662) implies strong adaptive submodularity.

*(4)* Suppose $\mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) \ge 2$. For every $e \in E$, there exists $u \in U$ with $e \notin H_u$, so $\phi_{u, \emptyset}(e) = 0$ and $\Delta_{\mathrm{wc}}(e \mid \emptyset) := \min_{o \in O(e, \emptyset)} [g(\{(e, o)\}) - g(\emptyset)] = 0$. Pick any minimal hitting set $C \subseteq E$ of $\{H_u\}_{u \in U}$ ($|C| \ge 2$) and any $e \in C$, and set $T := C \setminus \{e\}$. Since $T$ is not a hitting set, $\psi_T := \{(x, 0) : x \in T\}$ is reachable, and every consistent $u$ ($H_u \cap T = \emptyset$) satisfies $e \in H_u$, hence $\phi(e) \in \{(A, u), (B, u)\}$ for every $\phi \sim \psi_T$, giving $\Delta_{\mathrm{wc}}(e \mid \psi_T) = 1 > 0 = \Delta_{\mathrm{wc}}(e \mid \emptyset)$. Thus worst-case submodularity fails. *(In the degenerate case $\mathrm{OPT}_{\mathrm{SC}} = 1$, every $e$ with $S_i = U$ satisfies $e \in H_u$ for all $u$ and hence $\Delta_{\mathrm{wc}}(e \mid \emptyset) = 1$; if $S_i = U$ for all $i$, then $M = N$ and worst-case submodularity holds.)* $\square$

### Lemma 2 (Succinct Polynomial-Size Description and Exact Polynomial-Time Oracles)
From $(U, \mathcal{S})$ ($N = |U|$, $m = 2|\mathcal{S}|$), the instance $\mathcal{I}(U, \mathcal{S})$ is specified in $O(Nm)$ bits with $|E| = m$ and $|O| = 2N + 2$, and every standard query runs in exact $O(N(m + \log N))$ bit operations (hence $O(Nm)$ in the unit-cost RAM model or whenever $m = \Omega(\log N)$, and polynomial in $(N, m)$ unconditionally):
1. $f(S, \phi)$ and $g(\psi)$: $O(|S|)$ deterministic time.
2. $M = \sum_{u \in U} 2^{m - |H_u|}$ has bit-length $O(m + \log N)$ and is computed in $O(N(m + \log N))$ deterministic bit operations.
3. For any $\psi = (T_0, T_F, T_{AB})$:
   - If $T_{AB} \neq \emptyset$: $\psi$ is consistent iff all $(e, o) \in T_{AB}$ name a single $u \in U$, satisfy $e \in H_u$ with $o = (A, u) \iff e = e^*(u)$, and satisfy $H_u \cap (T_0 \cup T_F) = \emptyset$; if consistent, $\Pr[\Phi \sim \psi] = 2^{m - |H_u| - |T_0| - |T_F|}/M$, else $0$.
   - If $T_{AB} = \emptyset$: letting $U_{\psi} := \{u \in U : H_u \cap (T_0 \cup T_F) = \emptyset\}$, $\Pr[\Phi \sim \psi] = \frac{1}{M}\sum_{u \in U_\psi} 2^{m - |H_u| - |T_0| - |T_F|}$.
   Hence $\Pr[\Phi \sim \psi]$, support membership $\Pr[\Phi \sim \psi] > 0$, $\Pr[\Phi(e) = o \mid \Phi \sim \psi]$, and $\Delta(e \mid \psi)$ (via Lemma 1) are all computed exactly in polynomial deterministic time.
4. Worst-case marginal gain $\Delta_{\mathrm{wc}}(e \mid \psi)$ for reachable $\psi$ and $e \notin \mathrm{dom}(\psi)$:
   - if $U(\psi) = \emptyset$, $\Delta_{\mathrm{wc}}(e \mid \psi) = 1$ if $e \in \bigcap_{u \in U_\psi} H_u$ and $0$ otherwise;
   - if $|U(\psi)| = 1$ (uniquely fixing $u$), $\Delta_{\mathrm{wc}}(e \mid \psi) = 0$ if $e \notin H_u$, and equals the deterministic gain $\Delta(e \mid \psi) \in \{0, 1\}$ if $e \in H_u$;
   - if $|U(\psi)| = 2$, $\Delta_{\mathrm{wc}}(e \mid \psi) = 0$.
   All cases evaluate in $O(Nm)$ deterministic time.
5. Exact zero-rejection conditional sampler $\Phi \sim p(\cdot \mid \psi)$: sample $u \in U_\psi$ with probability proportional to $2^{m - |H_u|}$ (deterministic if $T_{AB} \neq \emptyset$), fix $H_u$ and $\mathrm{dom}(\psi)$, and draw independent fair coins (`0`/`F`) for all unobserved $e \in E \setminus (H_u \cup \mathrm{dom}(\psi))$ — exact in $O(N(m + \log N))$ bit operations. $\square$

### Lemma 3 (Exact Worst-Case Cost $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = \mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) + 1$ and Polytime Extraction)
1. $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = \mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) + 1$.
2. Given query access to any deterministic covering policy $\pi$ for $\mathcal{I}(U, \mathcal{S})$ (or any worst-case-bounded randomized covering policy $\pi_r$ with a fixed random tape $r$), one can extract in at most $m$ calls to $\pi$ and $O(Nm)$ auxiliary time a valid Set Cover $C$ of $(U, \mathcal{S})$ satisfying $|C| \le c_{\mathrm{wc}}(\pi) - 1$.

**Proof.**
*(Upper bound)* Let $C^* = \{e_{i_1}, \dots, e_{i_{k^*}}\} \subseteq E$ be a minimum hitting set of $\{H_u\}_{u \in U}$ ($k^* = \mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S})$). Define policy $\pi^*$ to query $e_{i_1}, \dots, e_{i_{k^*}}$ in order until observing a non-`0` outcome $o$. Because every $\phi_{u, R} \in \Phi^+$ satisfies $C^* \cap H_u \neq \emptyset$, some $e_{i_t} \in C^*$ ($t \le k^*$) returns $o \neq 0$:
- if $o = F$, then $g = 2$ and $\pi^*$ halts in $t \le k^*$ queries;
- if $o = (A, u)$, $\pi^*$ queries any $e' \in H_u \setminus \{e^*(u)\}$ (nonempty since $|H_u| \ge 2$), observing $(B, u)$ and halting in $t + 1 \le k^* + 1$ queries;
- if $o = (B, u)$, $\pi^*$ queries $e^*(u)$, observing $(A, u)$ and halting in $t + 1 \le k^* + 1$ queries.
Hence $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) \le c_{\mathrm{wc}}(\pi^*) \le \mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) + 1$.

*(Lower bound and polytime extraction)* Let $\pi$ be any deterministic covering policy for $\mathcal{I}(U, \mathcal{S})$. Simulate $\pi$ from $T_0 := \emptyset, \psi_0 := \emptyset$: while $T_t$ does not hit every $H_u$, choose any $u \in U$ with $H_u \cap T_t = \emptyset$; then $\phi_{u, \emptyset} \in \Phi^+$ satisfies $\phi_{u, \emptyset} \sim \psi_t$ and $f(T_t, \phi_{u, \emptyset}) = 0 < 2$, so $\pi$ cannot terminate at $\psi_t$ and must query a fresh item $e_{t+1} := \pi(\psi_t) \in E \setminus T_t$. Set $T_{t+1} := T_t \cup \{e_{t+1}\}$ and $\psi_{t+1} := \psi_t \cup \{(e_{t+1}, 0)\}$. Let $k \in \{1, \dots, m\}$ be the first step at which $T_k$ hits every $H_u$, and pick $u^* \in U$ with $H_{u^*} \cap T_{k-1} = \emptyset$; then $e_k \in H_{u^*}$. On the realization $\phi_{u^*, \emptyset} \in \Phi^+$:
- for $j = 1, \dots, k - 1$, $e_j \notin H_{u^*}$ implies $\phi_{u^*, \emptyset}(e_j) = 0$, so $\pi$ follows $\psi_0, \dots, \psi_{k-1}$ and queries $e_k$ at step $k$;
- $\phi_{u^*, \emptyset}(e_k) \in \{(A, u^*), (B, u^*)\}$, so after $k$ queries $f(T_k, \phi_{u^*, \emptyset}) = 1 < 2$;
- therefore $\pi$ must query at least one additional item $e_{k+1} \notin T_k$ on $\phi_{u^*, \emptyset}$, giving $c_{\mathrm{wc}}(\pi) \ge |E(\pi, \phi_{u^*, \emptyset})| \ge k + 1$.

Projecting $T_k$ to $C := \{i \in \{1, \dots, m_0\} : (i, 0) \in T_k \text{ or } (i, 1) \in T_k\}$ produces a valid Set Cover of $(U, \mathcal{S})$ with $|C| \le |T_k| = k \le c_{\mathrm{wc}}(\pi) - 1$. Taking $\pi = \pi^*_{\mathrm{wc}}$ gives $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) \ge \mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) + 1$, completing the proof. $\square$

---

## 4. Main Inapproximability Theorems (Refutation of Half 1)

### Theorem 1 (NP-Hardness at Fixed $Q = 2, \eta = 1$)
Consider the class of unit-cost, uniform-prior, self-certifying, minimal-dependent, pointwise monotone and submodular, strongly adaptive monotone and submodular instances of Adaptive Stochastic Min Cost Cover with $Q = 2, \eta = 1$ (so $\ln(Q/\eta) + 1 = \ln 2 + 1 \approx 1.6931$), polynomial outcome space $|O|$, succinct $O(|E||O|)$-bit description (support size $|\Phi^+| = M = \sum_{u \in U} 2^{|E| - |H_u|} \le \frac{|O|}{2} \cdot 2^{|E| - 2}$), and exact polynomial-time oracles for $f, g, p, \Pr[\Phi \sim \cdot], \Delta, \Delta_{\mathrm{wc}}$, and zero-rejection conditional sampling. Unless $\mathsf{P} = \mathsf{NP}$ (which also covers randomized polynomial-time algorithms with polynomial-length random tape $r$ satisfying $\max_{\phi, r} |E(\pi_r, \phi)| \le \rho \cdot c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})$, by fixing $r = 0\cdots 0$; and unless $\mathsf{NP} \subseteq \mathsf{BPP}$ if the worst-case bound holds with probability at least $2/3$ over $r$):
1. For every constant $\epsilon \in (0, 1)$, no polynomial-time algorithm achieves a $(1 - \epsilon)\ln |O|$ worst-case approximation ratio.
2. For every constant $C > 0$, no polynomial-time algorithm achieves a $C \ln |E|$ worst-case approximation ratio.
3. In particular, no polynomial-time algorithm achieves a $\ln(Q/\eta) + 1$ worst-case approximation — nor any approximation factor $h(Q/\eta)$ depending solely on $Q/\eta$.

*(Using Feige 1998 instead of Dinur–Steurer 2014, the same holds unless $\mathsf{NP} \subseteq \mathsf{DTIME}(n^{O(\log\log n)})$.)*

**Proof.**
*(1)* Fix $\epsilon \in (0, 1)$ and set $K := \lceil 2/\epsilon \rceil$. Suppose a polynomial-time algorithm $\mathcal{A}$ achieves worst-case approximation ratio $\rho = (1 - \epsilon)\ln |O|$ on the class above. Given any Set Cover instance $(U, \mathcal{S})$ ($|U| = N$, $|\mathcal{S}| = m_0$), first check in $O(m_0 N)$ time whether $\bigcup_{i=1}^{m_0} S_i = U$ (rejecting immediately if any element is uncovered), and check in $O(m_0^K N)$ deterministic polynomial time whether $\mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) \le K$; if so, return an exact minimum Set Cover. Otherwise $\mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) \ge K + 1 > 2/\epsilon$. Run $\mathcal{A}$ on $\mathcal{I}(U, \mathcal{S})$ (with $|O| = 2N + 2$ and exact polynomial-time oracles by Lemmas 1–2) and apply the extractor of Lemma 3 to obtain in polynomial time a Set Cover $C$ of $(U, \mathcal{S})$ satisfying
$$|C| \le c_{\mathrm{wc}}(\pi) - 1 \le \rho \cdot (\mathrm{OPT}_{\mathrm{SC}} + 1) - 1 < \rho \left(1 + \frac{1}{\mathrm{OPT}_{\mathrm{SC}}}\right)\mathrm{OPT}_{\mathrm{SC}} < (1 - \epsilon)\left(1 + \frac{\epsilon}{2}\right)\ln(2N + 2)\cdot \mathrm{OPT}_{\mathrm{SC}}.$$
For all sufficiently large $N$, $\ln(2N + 2) \le (1 + \epsilon/8)\ln N$ and $(1 - \epsilon)(1 + \epsilon/2)(1 + \epsilon/8) < 1 - \epsilon/4$, giving a polynomial-time $(1 - \epsilon/4)\ln N$-approximation for Set Cover. By Dinur and Steurer (*STOC* 2014, `arXiv:1305.1979v3`, Corollary 1.5 and §6.2, `productgames-arxiv3.tex`, L1941–1980), this implies $\mathsf{P} = \mathsf{NP}$ (or $\mathsf{NP} \subseteq \mathsf{BPP}$ if $\mathcal{A}$ is randomized with success probability $\ge 2/3$).

*(2)* Fix any constant $C > 0$, and choose $\alpha > 0$ small enough that the Dinur–Steurer degree parameter $D = \Theta(1/\alpha)$ (`arXiv:1305.1979v3`, §6.2, `productgames-arxiv3.tex`, L1937–1980) satisfies $D \ge \lceil 2C \rceil + 7$ (so $D \ge 8$, $D \ge 2C + 7$, and $D - 4 \ge 2C + 3$). In Dinur–Steurer's Set Cover reduction, the constructed bipartite projection game $G_1$ has size $n_1 \ge n$, alphabet $|\Sigma| \le n \le n_1$, and $|V_1| \ge D$ (since each vertex $u \in U_1$ has $D$ distinct neighbors in $V_1$) with $|V_1| \le n_1$; the resulting Set Cover instance $(U, \mathcal{S})$ has $|\mathcal{S}| = |V_1| \cdot |\Sigma| \le n_1^2$ (hence $|E| = 2|\mathcal{S}| \le 2n_1^2$ in $\mathcal{I}(U, \mathcal{S})$) and partition-system size $m_{\mathrm{part}} = n_1^D$, with YES optimum $\mathrm{OPT}_{\mathrm{SC}} \le |V_1|$ and NO optimum $\mathrm{OPT}_{\mathrm{SC}} \ge (1 - \frac{4}{D})\ln(m_{\mathrm{part}})\cdot |V_1| = (D - 4)\ln(n_1)\cdot |V_1|$. First check whether $\bigcup_{i} S_i = U$ (immediately rejecting as NO if any element is uncovered). Suppose a polynomial-time algorithm $\mathcal{A}$ achieves worst-case approximation ratio $C \ln |E|$. On a YES instance, $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = \mathrm{OPT}_{\mathrm{SC}} + 1 \le |V_1| + 1 = (1 + 1/|V_1|)|V_1|$, so Lemma 3 extracts a Set Cover $C_{\mathrm{ext}}$ of size
$$|C_{\mathrm{ext}}| \le C \ln |E| \cdot (|V_1| + 1) - 1 < C\left(1 + \frac{1}{|V_1|}\right)\ln(2n_1^2)\cdot |V_1| \le C\left(1 + \frac{1}{D}\right)(2\ln n_1 + \ln 2)\cdot |V_1|.$$
For all sufficiently large $n_1 \ge 2^D$ (so $\ln 2 \le \frac{1}{D}\ln n_1$),
$$C\left(1 + \frac{1}{D}\right)\left(2 + \frac{1}{D}\right) = 2C + \frac{3C}{D} + \frac{C}{D^2} < 2C + \frac{3}{2} + \frac{1}{16} < 2C + 3 \le D - 4,$$
so $|C_{\mathrm{ext}}| < (D - 4)\ln(n_1)\cdot |V_1|$, cleanly separating YES from NO in polynomial time and implying $\mathsf{P} = \mathsf{NP}$.

*(3)* Immediate from (1)–(2), since $\ln(Q/\eta) + 1 = \ln 2 + 1$ is constant. $\square$

### Theorem 2 (Extension to Growing $Q = 2r$)
For any integer $r \ge 1$ ($r = \mathrm{poly}(N)$), define $\mathcal{I}^{(r)}(U, \mathcal{S})$ as the disjoint independent sum of $r$ copies of $\mathcal{I}(U, \mathcal{S})$ on ground set $E^{(r)} := E_1 \uplus \dots \uplus E_r$ ($|E^{(r)}| = rm$), shared outcome space $O := \{0, F\} \cup (\{A, B\} \times U)$ ($|O| = 2N + 2$), uniform product prior $p^{(r)}(\phi_1, \dots, \phi_r) := M^{-r}$, and additive objective
$$f^{(r)}(S, (\phi_1, \dots, \phi_r)) := \sum_{j=1}^r f(S \cap E_j, \phi_j) \in \{0, 1, \dots, 2r\}$$
(minimal dependent via $g^{(r)}(\psi) := \sum_{j=1}^r g(\psi|_{E_j})$, since the copy index $j$ is determined by $e \in E_j$). Then:
1. $\mathcal{I}^{(r)}(U, \mathcal{S})$ satisfies all properties of Lemmas 1–2 with $Q = 2r$, $\eta = 1$, exact polynomial-time oracles and zero-rejection conditional sampling ($O(rNm)$ in the unit-cost RAM model; $O(rN(m + \log N))$ bit operations for decoupled marginals and conditional sampling, and $\mathrm{poly}(r, N, m)$ bit operations for full product probabilities $M^{-r}$), and exact worst-case optimum $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = r(\mathrm{OPT}_{\mathrm{SC}}(U, \mathcal{S}) + 1)$.
2. For every constant $C > 0$, even in the polynomially growing $Q/\eta \to \infty$ regime ($Q/\eta = 2\lceil N^\gamma \rceil$ with $\gamma := \min(\frac{1}{2}, \frac{1}{4C})$), no polynomial-time algorithm achieves a $C \ln(Q/\eta)$ worst-case approximation unless $\mathsf{P} = \mathsf{NP}$.

**Proof.**
*(1)* Independence across copies and additivity over disjoint ground sets give $\Delta(e \mid \psi) = \Delta_j(e \mid \psi|_{E_j})$ for every $e \in E_j$, immediately preserving pointwise/strong adaptive monotonicity, pointwise/strong adaptive submodularity, minimal dependency, self-certification ($f^{(r)}(E^{(r)}, \phi) = 2r = Q$, $\eta = 1$), and exact polynomial-time oracles ($O(rNm)$ in the unit-cost RAM model; $\mathrm{poly}(r, N, m)$ bit operations for product probabilities $M^{-r}$ and $O(rN(m + \log N))$ bit operations for decoupled marginals/sampling). Running the single-copy optimal policy independently on each copy gives $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) \le r(\mathrm{OPT}_{\mathrm{SC}} + 1)$.

*(2)* Given any deterministic covering policy $\pi$ for $\mathcal{I}^{(r)}(U, \mathcal{S})$, simulate $\pi$ against an adversary that maintains for each copy $j \in \{1, \dots, r\}$ its queried set $T^{(j)} \subseteq E_j$ and an optional locked element $u_j \in U$ (initially $\bot$):
- When $\pi$ queries $e \in E_j$ while $u_j = \bot$: if $T^{(j)} \cup \{e\}$ does not yet hit every $H_u$, answer `0` and set $T^{(j)} \leftarrow T^{(j)} \cup \{e\}$. Otherwise (the first query in copy $j$ completing a hitting set), choose any $u_j \in U$ with $H_{u_j} \cap T^{(j)} = \emptyset$ (so $e \in H_{u_j}$), lock copy $j$ to realization $\phi_{u_j, \emptyset} \in \Phi^+$, set $T^{(j)} \leftarrow T^{(j)} \cup \{e\}$, and answer $\phi_{u_j, \emptyset}(e) \in \{(A, u_j), (B, u_j)\}$. Note that locking copy $j$ to $\phi_{u_j, \emptyset}$ is **100% consistent** with all prior `0` responses in copy $j$, because $H_{u_j} \cap (T^{(j)} \setminus \{e\}) = \emptyset$ implies $\phi_{u_j, \emptyset}(x) = 0$ for every previously queried $x \in T^{(j)} \setminus \{e\}$.
- When $\pi$ queries $e \in E_j$ after copy $j$ is locked to $u_j$: answer $\phi_{u_j, \emptyset}(e)$.

At termination, $\pi$ has achieved $g^{(r)}(\psi) = 2r$, hence $g(\psi|_{E_j}) = 2$ in every copy $j$. Thus every copy $j$ must have locked to some $u_j$ (yielding a valid hitting set $T^{(j)}$ of size $|T^{(j)}| \ge \mathrm{OPT}_{\mathrm{SC}}$) and, since copy $j$ had value $1 < 2$ at the locking step, must have received at least one additional finishing query in $E_j$. The full realization $(\phi_{u_1, \emptyset}, \dots, \phi_{u_r, \emptyset}) \in (\Phi^+)^r$ is consistent with the entire transcript, giving
$$c_{\mathrm{wc}}(\pi) \ge \sum_{j=1}^r (|T^{(j)}| + 1) \ge r(\mathrm{OPT}_{\mathrm{SC}} + 1),$$
so $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = r(\mathrm{OPT}_{\mathrm{SC}} + 1)$ and picking $j^* \in \arg\min_j |T^{(j)}|$ extracts in polynomial time a Set Cover of $(U, \mathcal{S})$ of size at most $\lfloor c_{\mathrm{wc}}(\pi)/r \rfloor - 1$.

Now fix $C > 0$, set $\gamma := \min(\frac{1}{2}, \frac{1}{4C})$, and set $r := \lceil N^\gamma \rceil = \mathrm{poly}(N)$. Check $\mathrm{OPT}_{\mathrm{SC}} \le 4$ by brute force in $O(m_0^4 N)$ time; otherwise $\mathrm{OPT}_{\mathrm{SC}} \ge 5$. For all sufficiently large $N$, $\ln(Q/\eta) = \ln(2\lceil N^\gamma \rceil) \le \frac{3}{2}\gamma \ln N \le \frac{3}{8C}\ln N$, so a polynomial-time $C\ln(Q/\eta)$-approximation extracts a Set Cover of size at most
$$C \ln(Q/\eta) \cdot (\mathrm{OPT}_{\mathrm{SC}} + 1) - 1 < \frac{3}{8}\left(1 + \frac{1}{5}\right)\ln N \cdot \mathrm{OPT}_{\mathrm{SC}} = \frac{9}{20}\ln N \cdot \mathrm{OPT}_{\mathrm{SC}} < \frac{1}{2}\ln N \cdot \mathrm{OPT}_{\mathrm{SC}},$$
contradicting Dinur–Steurer (Corollary 1.5) unless $\mathsf{P} = \mathsf{NP}$. $\square$

---

## 5. Exact Small-Case Verification

The companion pure-integer, AST-self-audited verification script [verify.py](verify.py) (zero floating-point operations) independently checks the construction, closed-form oracles, structural lemmas, and reduction inequalities across $10$ finite Set Cover instances spanning $\mathrm{OPT}_{\mathrm{SC}} \in \{1, 2, 3\}$ (including doubled singletons, empty sets `empty_set_opt1`/`empty_set_opt2`, overlapping/redundant hyperedges, $C_4$, $C_5$, $K_4$, and two-copy $r = 2, Q = 4$ products):
- verifies $|E| = 2|\mathcal{S}|$, $|O| = 2N + 2$, $M = \sum_{u \in U} 2^{m - |H_u|}$, $Q = 2$ (and $Q = 4$ for $r = 2$), $\eta = 1$, uniform prior $1/M$, minimal dependency, self-certification, closed-form $\Pr[\Phi \sim \psi]$, $\Delta(e \mid \psi)$, $\Delta_{\mathrm{wc}}(e \mid \psi)$, exact Lemma 2(5) zero-rejection conditional sampler weights, pointwise monotonicity/submodularity, strong adaptive monotonicity and strong adaptive submodularity, and explicit failure of worst-case submodularity whenever $\mathrm{OPT}_{\mathrm{SC}} \ge 2$ — with exhaustive checks across all reachable partial realizations, comparable pairs $\psi \subseteq \psi'$, pointwise pairs, and conditional sampler distributions for $m \le 4$, all $1$-step extensions for $m = 6$, and $3$ sample reachable $\psi$ for oracles/sampler on $m > 6$ ($C_4, C_5, K_4$);
- verifies $c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}}) = \mathrm{OPT}_{\mathrm{SC}} + 1$ by exact minimax dynamic programming (unpruned for $m \le 4$) and exercises the polynomial-time all-`0` Set Cover extractor ($|C| \le c_{\mathrm{wc}}(\pi) - 1$), checks the exact $K_4$ Las Vegas without-replacement expectation $8/3 < 4$ over all $24$ permutations, verifies the multi-copy $r = 2, Q = 4$ product marginals directly over $(\Phi^+)^2$, copy-locking adversary (including non-completing negative control), and exact unpruned $2$-copy minimax DP on `opt1_nonunif` (`4`) and `opt2_overlap` (`6`), and performs cross-multiplied integer checks of the Theorem 1 and Theorem 2 inequalities.

---

## 6. Relation to Prior Literature and Transparent Scope Remarks

### Comparison to Subsequent and Concurrent Literature

1. **Guillory and Bilmes**, *"Interactive Submodular Set Cover"*, *ICML* 2010 (`arXiv:1002.3345v2`, Theorem 5): proves $(1-\epsilon)\max(\ln|\mathcal{H}|, \ln\alpha)$ hardness for Interactive Submodular Set Cover using $|R| = 1$ (no feedback — non-self-certifying, coinciding with Golovin–Krause Lemma A.14) and without requiring adaptive submodularity. Theorem 1 proves that even adding *both* self-certification *and* strong adaptive submodularity with respect to a uniform prior fails to eliminate the logarithmic barrier under $c_{\mathrm{wc}}$.
2. **Yuan and Tang**, *"Worst-Case Adaptive Submodular Cover"*, *AAMAS* 2023 (`arXiv:2210.13694v3`): proves a tight $(\ln(Q/\eta)+1)$ worst-case approximation via $\Delta_{\mathrm{wc}}$-greedy under *worst-case submodularity*. By Lemma 1(4) and Theorem 1, worst-case submodularity is strictly essential and cannot be weakened to strong adaptive submodularity plus pointwise submodularity and self-certification.
3. **Al-Thani, Cui, Harris, and Nagarajan**, *"Minimum Cost Adaptive Submodular Cover"*, *Mathematics of Operations Research* (`doi:10.1287/moor.2024.0548`, combining `arXiv:2208.08351v2` and `arXiv:2405.14995v1`): obtains $4(1+\ln(Q/\eta))$ for expected cost and $(p+1)^{p+1}(\ln(Q/\eta)+1)^p$ for finite $p$-th moments ($L_p$-norm approximation $\Theta(p(\ln(Q/\eta)+1))$). Theorem 1 explains why the $p \to \infty$ ($L_\infty = c_{\mathrm{wc}}$) limit cannot retain any $O(\ln(Q/\eta)+1)$ polynomial-time guarantee, even for a single $Q = 2$ objective.
4. **Chakaravarthy, Pandit, Roy, Awasthi, and Mohania**, *"Decision Trees for Entity Identification"*, *PODS* 2007 / *ACM Trans. Algorithms* **7**(2) (2011): proves $\Omega(\ln|\Phi|)$ hardness for Optimal Decision Tree, where $Q/\eta = |\Phi| - 1$ grows linearly with $|\Phi|$ (so $\ln(Q/\eta)$ already matches $\ln|\Phi|$). In contrast, Theorem 1 fixes $Q = 2, \eta = 1$ ($\ln(Q/\eta)+1 < 1.7$) while achieving $(1-\epsilon)\ln|O|$ and $C\ln|E|$ NP-hardness.
5. **Hellerstein, Kletenik, and Parthasarathy** (*JAIR* **71**, 2021, `arXiv:2102.01149`), **Esfandiari, Karbasi, and Mirrokni** (*COLT* 2021), and **Harris and Nagarajan** (`arXiv:2405.14995v1`, 2024): study expected cost $c_{\mathrm{avg}}$ or adaptivity rounds rather than worst-case polynomial-time hardness of self-certifying adaptive submodular cover.
6. **Half 2 companion result** ([../golovin-krause-jair3278-adaptive-wc-greedy/COUNTEREXAMPLE.md](../golovin-krause-jair3278-adaptive-wc-greedy/COUNTEREXAMPLE.md)): refutes the expected-gain greedy policy *unconditionally* on a worst-case-submodular $5^k$ family (where Yuan–Tang's $\Delta_{\mathrm{wc}}$-greedy achieves optimal cost $2$); Theorem 1 complements it by refuting *every* polynomial-time algorithm under $\mathsf{P} \neq \mathsf{NP}$ on non-worst-case-submodular instances that still satisfy Golovin–Krause's strongest `2017` `v5` conditions (strong adaptive monotonicity and strong adaptive submodularity).

### Transparent Scope Remarks

- **Deterministic / worst-case-bounded policies vs. relaxed Las Vegas expectation:** Theorems 1–2 apply to Golovin–Krause's worst-case cost $c_{\mathrm{wc}}(\pi) := \max_{\phi \in \Phi^+} |E(\pi, \phi)|$ (decision-tree depth, and randomized policies with worst-case guarantee $\max_{\phi, r} |E(\pi_r, \phi)|$). Under the relaxed objective $\max_{\phi \in \Phi^+} \mathbb{E}_r[|E(\pi_r, \phi)|]$ (expected over internal coins, worst-case over $\phi$), LP-guided randomized sampling on $\mathcal{I}(U, \mathcal{S})$ achieves $\max_\phi \mathbb{E}_r[\text{cost}] \le \mathrm{OPT}_{\mathrm{LP}}(U, \mathcal{S}) + 1 \le c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})$ (e.g., on $K_4$, $8/3 < 4 = c_{\mathrm{wc}}(\pi^*_{\mathrm{wc}})$), while still incurring worst-case cost $\max_{\phi, r} |E(\pi_r, \phi)| = \Omega(m)$ on full-support LP instances (such as $K_n$ vertex cover). Whether $\max_\phi \mathbb{E}_r[|E(\pi_r, \phi)|]$ admits a polynomial-time $O(\ln(Q/\eta)+1)$ approximation in general is a separate question.
- **Succinct vs. explicit realization tables:** $\mathcal{I}(U, \mathcal{S})$ has polynomial $|E| = 2|\mathcal{S}|$, polynomial $|O| = 2|U| + 2$, succinct $O(|U||\mathcal{S}|)$-bit description, and exact polynomial-time marginals, probabilities, and conditional sampling (matching Golovin–Krause's applications and §12 hardness model), with exponential support size $M = |\Phi^+| \le N \cdot 2^{m-2}$ ($\ln(1/\delta) = \Theta(m)$). If instead the entire support table $|\Phi^+|$ is restricted to be $\mathrm{poly}(|E|)$, Guillory–Bilmes (2010) already achieves $\ln(Q|\Phi^+|) + 1 = O(\ln(Q|E|))$, and on $\mathcal{I}(U, \mathcal{S})$ itself (where $\Delta = 1$ at $g = 0$ and finishing at $g = 1$ is deterministic) Markov's inequality bounds $c_{\mathrm{wc}}(\pi_{\mathrm{greedy}}) \le \lfloor\log_2(1/\delta)\rfloor + 2$; whether $\ln(Q/\eta)+1$ remains hard under explicit polynomial support $|\Phi^+| = \mathrm{poly}(|E|)$ is left open.
