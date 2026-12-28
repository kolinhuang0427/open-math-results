# Counterexample: $\mathbf{P}\mathbf{B}X \not\cong \mathbf{C}\mathbf{B}X$ for a Bounded, $T_1$, Net-Yoneda-Complete, Discrete Quasi-Metric Space

**Target:** `ali-akbari-pourmahdian-lmcs2011-plotkin-omega-plotkin`  
**Source:** M. Ali-Akbari and M. Pourmahdian, *Computational Models of Certain Hyperspaces of Quasi-metric Spaces*, *Logical Methods in Computer Science* **7**(4:01), 2011, pp. 1–25 (`arXiv:1108.3736v2`, `doi:10.2168/LMCS-7(4:1)2011`), Section 6 (*Future Work*), p. 23.  
**Result:** Negative (ZFC counterexample, no CH/GCH required). We construct a bounded $T_1$ quasi-metric space $(X, d)$ that is (net- and sequentially) Yoneda-complete and has the discrete topology (hence is Hausdorff, and every compact subset is finite and trivially $d^{-1}$-precompact), such that
$$|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|,$$
where $\mathfrak{c} = 2^{\aleph_0}$. In particular, no bijection — and hence no order-isomorphism — exists between the Plotkin powerdomain $\mathbf{P}\mathbf{B}X$ and the $\omega$-Plotkin domain $\mathbf{C}\mathbf{B}X$. We also explicitly exhibit a round ideal $\mathcal{I}_{\mathbb{R}} \in \mathbf{P}\mathbf{B}X$ with no cofinal $\prec_{EM}$-ascending $\omega$-chain.

---

## 1. Construction of $(X, d)$

Let $\mathcal{P}_{\mathrm{fin}}(\mathbb{R})$ denote the set of all finite subsets of $\mathbb{R}$ (including $\emptyset$), and let $*$ be a fresh point not in $\mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \times \{4^{-n} : n \in \mathbb{N}_{>0}\}$. Define
$$X := \bigl(\mathcal{P}_{\mathrm{fin}}(\mathbb{R}) \times \{4^{-n} : n \in \mathbb{N}_{>0}\}\bigr) \cup \{*\}.$$
Define $d : X \times X \to [0, 1]$ by
$$d(x, y) := \begin{cases}
0 & \text{if } x = y, \\
4^{-n} - 4^{-m} & \text{if } x = (S, 4^{-n}),\; y = (T, 4^{-m}),\; S \subseteq T,\text{ and } n < m, \\
4^{-n} & \text{if } x = (S, 4^{-n}) \text{ and } y = *, \\
1 & \text{in all other cases.}
\end{cases}$$

*(Note: replacing $\mathbb{R}$ with any uncountable set works identically, and replacing $4^{-n}$ with $c^{-n}$ for any integer $c \ge 2$ works identically; $c = 4$ gives clean integer-scaled margins.)*

---

## 2. Verification of Quasi-Metric, Topological, and Completeness Properties

**Proposition 1 (Bounded $T_1$ quasi-metric).** *$(X, d)$ is a $T_1$ quasi-metric space bounded by $1$.*

*Proof.* Clearly $d(x, y) \in [0, 1]$ for all $x, y \in X$, and $d(x, x) = 0$. If $x \neq y$, then $d(x, y)$ is either $4^{-n} - 4^{-m} \ge 3 \cdot 4^{-(n+1)} > 0$ (for $1 \le n < m$), or $4^{-n} > 0$, or $1 > 0$. Thus $d(x, y) = 0 \iff x = y$, giving the $T_1$ separation axiom (paper p. 5).

For the triangle inequality $d(x, z) \le d(x, y) + d(y, z)$:
- If $x = y$, $y = z$, or $x = z$, the inequality holds immediately from $d(u, u) = 0$ and $d \ge 0$.
- Otherwise $x, y, z$ are pairwise distinct. If $d(x, y) = 1$ or $d(y, z) = 1$, then $d(x, y) + d(y, z) \ge 1 \ge d(x, z)$.
- Remaining case: $d(x, y) < 1$ and $d(y, z) < 1$ with $x, y, z$ pairwise distinct. Since $d(*, w) = 1$ for all $w \neq *$, we must have $x = (S, 4^{-n})$ and $y = (T, 4^{-m})$ with $S \subseteq T$, $n < m$, and $d(x, y) = 4^{-n} - 4^{-m}$.
  - If $z = *$, then $d(y, z) = 4^{-m}$ and $d(x, z) = 4^{-n} = (4^{-n} - 4^{-m}) + 4^{-m} = d(x, y) + d(y, z)$.
  - If $z = (U, 4^{-k})$, then $d(y, z) < 1$ and $y \neq z$ force $T \subseteq U$, $m < k$, and $d(y, z) = 4^{-m} - 4^{-k}$. By transitivity of $\subseteq$ and $<$, $S \subseteq U$ and $n < k$, so $d(x, z) = 4^{-n} - 4^{-k} = (4^{-n} - 4^{-m}) + (4^{-m} - 4^{-k}) = d(x, y) + d(y, z)$. $\square$

**Proposition 2 (Discrete topology, Hausdorff, all compact sets $d^{-1}$-precompact).** *The topology $\tau_d$ induced by $d$ is the discrete topology. Hence $(X, \tau_d)$ is Hausdorff, every compact subset $K \subseteq X$ is finite, and every compact subset is $d^{-1}$-precompact.*

*Proof.* Recall the basic open balls $N_\varepsilon(x) = \{y \in X : d(x, y) < \varepsilon\}$ (paper p. 5).
- For $x = *$: every $y \neq *$ satisfies $d(*, y) = 1$, so $N_{1/2}(*) = \{*\}$.
- For $x = (S, 4^{-n})$: every $y \neq x$ satisfies either $y = *$ (so $d(x, y) = 4^{-n} > 4^{-(n+1)}$), or $y = (T, 4^{-m})$ with $S \subseteq T$ and $m \ge n + 1$ (so $d(x, y) = 4^{-n} - 4^{-m} \ge 3 \cdot 4^{-(n+1)} > 4^{-(n+1)}$), or $d(x, y) = 1 > 4^{-(n+1)}$. Thus $N_{4^{-(n+1)}}((S, 4^{-n})) = \{(S, 4^{-n})\}$.

Every singleton is open, so $\tau_d$ is discrete and in particular Hausdorff (so $(K_0(X), H_d)$ is $T_1$ by paper pp. 5–6). Every compact subset $K \subseteq X$ has a finite subcover from $\{\{x\} : x \in K\}$, hence is finite; for any $\varepsilon > 0$, taking $F = K$ gives $d^{-1}(k, k) = d(k, k) = 0 < \varepsilon$ for all $k \in K$, so $K$ is $d^{-1}$-precompact. $\square$

**Proposition 3 (Sequential and net Yoneda-completeness).** *$(X, d)$ is sequentially Yoneda-complete (matching the standing assumption on paper p. 8), and in fact net-Yoneda-complete.*

*Proof.* Let $(x_\alpha)_{\alpha \in A}$ be a (forward) Cauchy net in $(X, d)$ (in particular, any Cauchy sequence $(x_k)_{k > 0}$ as defined on paper p. 5): for every $\varepsilon > 0$ there exists $\alpha_0 \in A$ such that $d(x_\alpha, x_\beta) < \varepsilon$ whenever $\beta \ge \alpha \ge \alpha_0$. Choose $\alpha_0$ for $\varepsilon = \frac{1}{4}$.
- **Case 1:** There exists $\alpha_1 \ge \alpha_0$ with $x_{\alpha_1} = *$. For all $\beta \ge \alpha_1$, $d(*, x_\beta) < \frac{1}{4} < 1$ forces $x_\beta = *$. Thus $(x_\alpha)$ is eventually constant with value $*$, so for every $y \in X$, $\inf_\alpha \sup_{\beta \ge \alpha} d(x_\beta, y) = d(*, y)$, i.e. $*$ is the Yoneda limit.
- **Case 2:** For all $\alpha \ge \alpha_0$, $x_\alpha = (S_\alpha, 4^{-n_\alpha})$. Whenever $\beta \ge \alpha \ge \alpha_0$, $d(x_\alpha, x_\beta) < \frac{1}{4} < 1$ forces either $x_\alpha = x_\beta$, or ($S_\alpha \subseteq S_\beta$ and $n_\alpha < n_\beta$). In particular, $n_\alpha \le n_\beta$.
  - *Subcase 2a:* $\{n_\alpha : \alpha \ge \alpha_0\}$ is bounded above. Pick $\alpha_1 \ge \alpha_0$ attaining the maximum value $n_{\alpha_1}$. Then for all $\beta \ge \alpha_1$, $n_\beta = n_{\alpha_1}$, ruling out $n_{\alpha_1} < n_\beta$, so $x_\beta = x_{\alpha_1}$. Thus $(x_\alpha)$ is eventually constant with Yoneda limit $x_{\alpha_1}$.
  - *Subcase 2b:* $\{n_\alpha : \alpha \ge \alpha_0\}$ is unbounded above. For every $M \in \mathbb{N}$, pick $\alpha_M \ge \alpha_0$ with $n_{\alpha_M} > M$; then for all $\beta \ge \alpha_M$, $n_\beta \ge n_{\alpha_M} > M$. We verify that $*$ is the Yoneda limit:
    - For $y = *$: for all $\beta \ge \alpha_M$, $d(x_\beta, *) = 4^{-n_\beta} < 4^{-M}$, so $\sup_{\beta \ge \alpha_M} d(x_\beta, *) \le 4^{-M}$, hence $\inf_\alpha \sup_{\beta \ge \alpha} d(x_\beta, *) = 0 = d(*, *)$.
    - For $y = (T, 4^{-r})$: for all $\beta \ge \alpha_r$, $n_\beta > r$, so $x_\beta \neq y$ and $n_\beta < r$ fails, giving $d(x_\beta, y) = 1$. Hence $\inf_\alpha \sup_{\beta \ge \alpha} d(x_\beta, y) = 1 = d(*, y)$. $\square$

**Remark 1 (Relation to Theorem 5.1 hypotheses).** As required by Theorem 5.1 (paper p. 22), $(X, d)$ fails both sufficient conditions:
1. *Not Smyth-complete:* The sequence $x_k = (\emptyset, 4^{-k})$ ($k \ge 1$) is Cauchy ($d(x_k, x_m) = 4^{-k} - 4^{-m} < 4^{-k}$ for $m \ge k$) with unique Yoneda limit $*$ (if $d^*(x_k, z) \to 0$, then $|d(x_k, y) - d(z, y)| \le d^*(x_k, z) \to 0$ for all $y$, so $z$ must be the Yoneda limit $*$), yet $d^*(*, x_k) \ge d(*, x_k) = 1 \not\to 0$. Thus Theorem 5.1(1) cannot drop Smyth-completeness, even for a bounded, Hausdorff, discrete, net-Yoneda-complete $T_1$ quasi-metric space in which every compact set is finite and $d^{-1}$-precompact.
2. *Not algebraic (hence not $\omega$-algebraic):* The point $*$ is not finite (paper p. 5) because for $x_k = (\emptyset, 4^{-k}) \to *$, $d(*, *) = 0 \neq 1 = \sup_n \inf_{m \ge n} d(*, x_m)$. (Similarly $(\{a\}, 4^{-1})$ is not finite, since $d((\{a\}, 4^{-1}), *) = 4^{-1} \neq 1 = \sup_n \inf_{m \ge n} d((\{a\}, 4^{-1}), x_m)$.)

---

## 3. Main Theorem: $|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|$

Recall from `lmcs886.pdf` pp. 4, 6–7, 21:
- $\mathbf{B}X = X \times [0, \infty)$ with $(x, r) \sqsubseteq (y, s) \iff d(x, y) \le r - s$ and $(x, r) \prec (y, s) \iff d(x, y) < r - s$.
- On $\mathcal{P}_{\mathrm{fin}}\mathbf{B}X$ (nonempty finite subsets of $\mathbf{B}X$), $A \prec_{EM} B \iff (\forall b \in B\,\exists a \in A.\, a \prec b) \land (\forall a \in A\,\exists b \in B.\, a \prec b)$. (Similarly define $A \sqsubseteq_{EM} B$ with $\sqsubseteq$ in place of $\prec$.) Note that for any $a, b, c \in \mathbf{B}X$, $a \sqsubseteq b \prec c \implies a \prec c$ by the triangle inequality ($d(x_a, x_c) \le d(x_a, x_b) + d(x_b, x_c) < (r_a - r_b) + (r_b - r_c) = r_a - r_c$), hence $A \sqsubseteq_{EM} B \prec_{EM} C \implies A \prec_{EM} C$.
- $\mathbf{C}\mathbf{B}X = \mathcal{C}(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X) / {\sim}$ is the quotient of the set of $\prec_{EM}$-ascending $\omega$-sequences in $\mathcal{P}_{\mathrm{fin}}\mathbf{B}X$.
- $\mathbf{P}\mathbf{B}X = \mathrm{Idl}(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X, \prec_{EM})$ is the set of all round ideals of $(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X, \prec_{EM})$, ordered by $\subseteq$.

**Theorem 4.** *For the space $(X, d)$ constructed in Section 1, in $\mathrm{ZFC}$ (with $\mathfrak{c} = 2^{\aleph_0}$),*
$$|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|.$$
*Consequently, $\mathbf{P}\mathbf{B}X$ and $\mathbf{C}\mathbf{B}X$ are not even equinumerous, and in particular are not order-isomorphic.*

*Proof.*

**Step 1 (Upper bound on $|\mathbf{C}\mathbf{B}X|$).** Since $|\mathbb{R}| = \mathfrak{c}$, we have $|\mathcal{P}_{\mathrm{fin}}(\mathbb{R})| = \mathfrak{c}$ (bounded above by $\sum_{k=0}^\infty \mathfrak{c}^k = \aleph_0 \cdot \mathfrak{c} = \mathfrak{c}$ and below by $|\mathbb{R}| = \mathfrak{c}$ via singletons). Therefore
$$|X| = |\mathcal{P}_{\mathrm{fin}}(\mathbb{R})| \cdot \aleph_0 + 1 = \mathfrak{c} \cdot \aleph_0 + 1 = \mathfrak{c}, \qquad |\mathbf{B}X| = |X| \cdot |[0, \infty)| = \mathfrak{c} \cdot \mathfrak{c} = \mathfrak{c},$$
and hence $|\mathcal{P}_{\mathrm{fin}}\mathbf{B}X| = \mathfrak{c}$ (nonempty finite subsets of a set of size $\mathfrak{c}$). Every element of $\mathbf{C}\mathbf{B}X$ is an equivalence class of an $\omega$-sequence in $\mathcal{P}_{\mathrm{fin}}\mathbf{B}X$, so
$$|\mathbf{C}\mathbf{B}X| \le \bigl|\mathcal{C}(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X)\bigr| \le \bigl|\mathcal{P}_{\mathrm{fin}}\mathbf{B}X\bigr|^{\aleph_0} = \mathfrak{c}^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0 \cdot \aleph_0} = 2^{\aleph_0} = \mathfrak{c}.$$

**Step 2 (Lower bound on $|\mathbf{P}\mathbf{B}X|$).** For each $S \in \mathcal{P}_{\mathrm{fin}}(\mathbb{R})$ and $n \in \mathbb{N}_{>0}$, define the singleton formal-ball set
$$g(S, n) := \bigl\{\bigl((S, 4^{-n}),\; 2 \cdot 4^{-n}\bigr)\bigr\} \in \mathcal{P}_{\mathrm{fin}}\mathbf{B}X.$$
Observe first that for any $S, T \in \mathcal{P}_{\mathrm{fin}}(\mathbb{R})$ and $n, m \in \mathbb{N}_{>0}$,
$$g(S, n) \prec_{EM} g(T, m) \iff S \subseteq T \text{ and } n < m. \tag{$\dagger$}$$
Indeed, since both sets are singletons, $g(S, n) \prec_{EM} g(T, m)$ is equivalent to
$$d\bigl((S, 4^{-n}), (T, 4^{-m})\bigr) < 2 \cdot 4^{-n} - 2 \cdot 4^{-m}.$$
- If $S \subseteq T$ and $n < m$, then $d((S, 4^{-n}), (T, 4^{-m})) = 4^{-n} - 4^{-m} < 2(4^{-n} - 4^{-m})$ since $4^{-n} - 4^{-m} > 0$.
- Conversely, if the strict inequality holds, then $2 \cdot 4^{-n} - 2 \cdot 4^{-m} > 0$ forces $n < m$ (so $(S, 4^{-n}) \neq (T, 4^{-m})$), and $d((S, 4^{-n}), (T, 4^{-m})) < 2 \cdot 4^{-n} \le \frac{1}{2} < 1$ forces $S \subseteq T$ by definition of $d$.

Now, for each subset $Z \subseteq \mathbb{R}$, define
$$\mathcal{I}_Z := \bigl\{ F \in \mathcal{P}_{\mathrm{fin}}\mathbf{B}X \;\big|\; \exists S \in \mathcal{P}_{\mathrm{fin}}(Z),\; \exists n \in \mathbb{N}_{>0},\; F \prec_{EM} g(S, n) \bigr\}.$$
We verify that $\mathcal{I}_Z$ is a round ideal of $(\mathcal{P}_{\mathrm{fin}}\mathbf{B}X, \prec_{EM})$ (under both the abstract-basis convention of Abramsky–Jung `[AJ94]` Def. 2.2.2 and the poset-with-auxiliary-relation convention of paper p. 4):
1. *Nonempty:* $\emptyset \in \mathcal{P}_{\mathrm{fin}}(Z)$, and by $(\dagger)$, $g(\emptyset, 1) \prec_{EM} g(\emptyset, 2)$, so $g(\emptyset, 1) \in \mathcal{I}_Z$.
2. *Lower set (under both $\prec_{EM}$ and $\sqsubseteq_{EM}$):* Suppose $F \in \mathcal{I}_Z$, witnessed by $F \prec_{EM} g(S, n)$ with $S \in \mathcal{P}_{\mathrm{fin}}(Z)$ and $n \ge 1$. If $F' \prec_{EM} F$ (or $F' \sqsubseteq_{EM} F$), then $F' \prec_{EM} g(S, n)$ by transitivity of $\prec_{EM}$ (respectively, $F' \sqsubseteq_{EM} F \prec_{EM} g(S, n) \implies F' \prec_{EM} g(S, n)$), so $F' \in \mathcal{I}_Z$.
3. *Directed (in fact $\prec_{EM}$-directed):* Let $F_1, F_2 \in \mathcal{I}_Z$, witnessed by $F_i \prec_{EM} g(S_i, n_i)$ with $S_i \in \mathcal{P}_{\mathrm{fin}}(Z)$ and $n_i \ge 1$ ($i = 1, 2$). Set $S_3 := S_1 \cup S_2 \in \mathcal{P}_{\mathrm{fin}}(Z)$ and $n_3 := \max(n_1, n_2) + 1 \ge 2$. Since $S_i \subseteq S_3$ and $n_i < n_3$, $(\dagger)$ gives $g(S_i, n_i) \prec_{EM} g(S_3, n_3)$, and transitivity of $\prec_{EM}$ gives $F_i \prec_{EM} g(S_3, n_3)$ for $i = 1, 2$. Moreover, $g(S_3, n_3) \in \mathcal{I}_Z$ since $g(S_3, n_3) \prec_{EM} g(S_3, n_3 + 1)$ by $(\dagger)$.
4. *Round:* For any $F \in \mathcal{I}_Z$, choosing $S \in \mathcal{P}_{\mathrm{fin}}(Z)$ and $n \ge 1$ with $F \prec_{EM} g(S, n)$, we have $g(S, n) \in \mathcal{I}_Z$ (via $g(S, n) \prec_{EM} g(S, n + 1)$) and $F \prec_{EM} g(S, n)$.

Thus $\mathcal{I}_Z \in \mathbf{P}\mathbf{B}X$ for every $Z \subseteq \mathbb{R}$.

Next, we verify that the map $\Phi : (\mathcal{P}(\mathbb{R}), \subseteq) \to (\mathbf{P}\mathbf{B}X, \subseteq)$, $\Phi(Z) := \mathcal{I}_Z$, is an order-embedding (and in particular injective). Clearly $Z_1 \subseteq Z_2 \implies \mathcal{P}_{\mathrm{fin}}(Z_1) \subseteq \mathcal{P}_{\mathrm{fin}}(Z_2) \implies \mathcal{I}_{Z_1} \subseteq \mathcal{I}_{Z_2}$. Conversely, suppose $Z_1 \not\subseteq Z_2$, and choose $a \in Z_1 \setminus Z_2$. Consider $g(\{a\}, 1) \in \mathcal{P}_{\mathrm{fin}}\mathbf{B}X$:
- Since $\{a\} \in \mathcal{P}_{\mathrm{fin}}(Z_1)$ and $g(\{a\}, 1) \prec_{EM} g(\{a\}, 2)$ by $(\dagger)$, we have $g(\{a\}, 1) \in \mathcal{I}_{Z_1}$.
- If $g(\{a\}, 1) \in \mathcal{I}_{Z_2}$, there would exist $S \in \mathcal{P}_{\mathrm{fin}}(Z_2)$ and $n \ge 1$ such that $g(\{a\}, 1) \prec_{EM} g(S, n)$. By $(\dagger)$, this implies $\{a\} \subseteq S \subseteq Z_2$, contradicting $a \notin Z_2$.

Hence $\mathcal{I}_{Z_1} \not\subseteq \mathcal{I}_{Z_2}$. Therefore $|\mathbf{P}\mathbf{B}X| \ge |\mathcal{P}(\mathbb{R})| = 2^{\mathfrak{c}}$.

**Step 3 (Conclusion).** By Cantor's theorem, $\mathfrak{c} < 2^{\mathfrak{c}}$, so
$$|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|.$$
Hence no bijection — and therefore no order-isomorphism — exists between $\mathbf{P}\mathbf{B}X$ and $\mathbf{C}\mathbf{B}X$. $\square$

**Remark 2 (Explicit round ideal without a cofinal $\omega$-chain).** For every uncountable $Z \subseteq \mathbb{R}$ (e.g. $Z = \mathbb{R}$), the round ideal $\mathcal{I}_Z \in \mathbf{P}\mathbf{B}X$ has no cofinal $\prec_{EM}$-ascending $\omega$-chain: if $(F_k)_{k \ge 1}$ were cofinal in $\mathcal{I}_Z$, picking witnesses $F_k \prec_{EM} g(S_k, n_k)$ with $S_k \in \mathcal{P}_{\mathrm{fin}}(Z)$ would make $U := \bigcup_{k \ge 1} S_k$ countable; choosing $a \in Z \setminus U$, we have $g(\{a\}, 1) \in \mathcal{I}_Z$, so cofinality gives $g(\{a\}, 1) \prec_{EM} F_k \prec_{EM} g(S_k, n_k)$ for some $k$, forcing $a \in S_k \subseteq U$ by $(\dagger)$, a contradiction. *(We do not claim $\mathcal{I}_{\mathbb{R}}$ is maximal in $\mathbf{P}\mathbf{B}X$; indeed $g(S, n) \prec_{EM} \{(*, 0)\}$ for every $S \in \mathcal{P}_{\mathrm{fin}}(\mathbb{R})$ and $n \ge 1$, since $d((S, 4^{-n}), *) = 4^{-n} < 2 \cdot 4^{-n} - 0$.)*

---

## 4. Bonus Side Observation: Non-$P_\sigma$-Compactness of $I^+$ (Paper p. 9)

Independent of Theorem 4, the same space $(X, d)$ also provides a counterexample to the statement on `lmcs886.pdf` p. 9 that for any sequentially Yoneda-complete $T_1$ bounded quasi-metric space and any $I = [(F_k)_{k > 0}] \in \mathbf{C}\mathbf{B}X$, the pseudoScott topology $P_\sigma$ on $\mathbf{B}X$ is sober and $I^+ = \bigcap_{k > 0} \uparrow F_k$ is compact saturated in $(\mathbf{B}X, P_\sigma)$.

For each $k \in \mathbb{N}_{>0}$, define
$$F_k := \bigl\{\bigl((\emptyset, 4^{-j}),\, 4^{-k}\bigr) : 1 \le j < k\bigr\} \cup \bigl\{\bigl((\emptyset, 4^{-k}),\, 2 \cdot 4^{-k}\bigr)\bigr\} \in \mathcal{P}_{\mathrm{fin}}\mathbf{B}X.$$
1. **$\omega$-chain:** For every $k \ge 1$, $F_k \prec_{EM} F_{k+1}$:
   - Each $((\emptyset, 4^{-j}), 4^{-k})$ ($1 \le j < k$) satisfies $((\emptyset, 4^{-j}), 4^{-k}) \prec ((\emptyset, 4^{-j}), 4^{-(k+1)})$ ($0 < 4^{-k} - 4^{-(k+1)}$);
   - $((\emptyset, 4^{-k}), 2 \cdot 4^{-k}) \prec ((\emptyset, 4^{-k}), 4^{-(k+1)})$ ($0 < 2 \cdot 4^{-k} - 4^{-(k+1)}$);
   - $((\emptyset, 4^{-k}), 2 \cdot 4^{-k}) \prec ((\emptyset, 4^{-(k+1)}), 2 \cdot 4^{-(k+1)})$ ($4^{-k} - 4^{-(k+1)} < 2(4^{-k} - 4^{-(k+1)})$).
   Thus $I := [(F_k)_{k > 0}] \in \mathbf{C}\mathbf{B}X$, with $r_I = \inf_k (2 \cdot 4^{-k}) = 0$.
2. **Exact computation of $I^+$:** We claim
   $$I^+ := \bigcap_{k > 0} \uparrow F_k = \bigl\{\bigl((\emptyset, 4^{-m}), 0\bigr) : m \in \mathbb{N}_{>0}\bigr\} \cup \{(*, 0)\}.$$
   - ($\supseteq$) Fix $k \ge 1$. For $(*, 0)$, $((\emptyset, 4^{-k}), 2 \cdot 4^{-k}) \sqsubseteq (*, 0)$ since $d = 4^{-k} \le 2 \cdot 4^{-k}$. For $((\emptyset, 4^{-m}), 0)$: if $m < k$, $((\emptyset, 4^{-m}), 4^{-k}) \sqsubseteq ((\emptyset, 4^{-m}), 0)$; if $m = k$, $((\emptyset, 4^{-k}), 2 \cdot 4^{-k}) \sqsubseteq ((\emptyset, 4^{-k}), 0)$; if $m > k$, $((\emptyset, 4^{-k}), 2 \cdot 4^{-k}) \sqsubseteq ((\emptyset, 4^{-m}), 0)$ since $d = 4^{-k} - 4^{-m} < 2 \cdot 4^{-k}$.
   - ($\subseteq$) Let $(x, r) \in I^+$. Since every ball in $F_k$ has radius $\le 2 \cdot 4^{-k}$, $(x, r) \in \uparrow F_k$ forces $0 \le r \le 2 \cdot 4^{-k}$ for all $k$, hence $r = 0$. If $x = *$, we are done. If $x = (S, 4^{-m})$, consider $k = m + 1$: some $((\emptyset, 4^{-j}), s) \in F_{m+1}$ satisfies $d((\emptyset, 4^{-j}), (S, 4^{-m})) \le s$. For $j < m$, $d = 4^{-j} - 4^{-m} \ge 3 \cdot 4^{-m} > 4^{-(m+1)} = s$; for $j = m + 1$, $d = 1 > 2 \cdot 4^{-(m+1)} = s$; for $j = m$, $s = 4^{-(m+1)} < 1$, forcing $S = \emptyset$. Thus $x = (\emptyset, 4^{-m})$.
3. **Failure of $P_\sigma$-compactness (and of sobriety of $(\mathbf{B}X, P_\sigma)$):** Consider the family of basic $P_\sigma$-open sets
   $$U_m := \uparrow\uparrow\bigl((\emptyset, 4^{-m}),\, 4^{-(m+1)}\bigr) \quad (m \ge 1), \qquad U_* := \uparrow\uparrow\bigl(*, \tfrac{1}{2}\bigr).$$
   Every point of $I^+$ lies in its matching set ($0 < 4^{-(m+1)}$ and $0 < \frac{1}{2}$), so $\{U_m : m \ge 1\} \cup \{U_*\}$ covers $I^+$. Moreover:
   - $U_* \cap I^+ = \{(*, 0)\}$ since $d(*, (\emptyset, 4^{-m})) = 1 > \frac{1}{2}$;
   - $U_m \cap I^+ = \{((\emptyset, 4^{-m}), 0)\}$ since $d((\emptyset, 4^{-m}), *) = 4^{-m} > 4^{-(m+1)}$, for $r > m$ we have $d((\emptyset, 4^{-m}), (\emptyset, 4^{-r})) = 4^{-m} - 4^{-r} \ge 3 \cdot 4^{-(m+1)} > 4^{-(m+1)}$, and for $r < m$ we have $d((\emptyset, 4^{-m}), (\emptyset, 4^{-r})) = 1 > 4^{-(m+1)}$.
   Since $I^+$ is infinite, this $P_\sigma$-open cover admits no finite subcover, so $I^+$ is **not** $P_\sigma$-compact (and $\iota^{-1}(I^+)$ is infinite in discrete $(X, \tau_d)$, hence not compact in $X$). Since each $\uparrow F_k$ is a finite union of principal upper sets (hence $P_\sigma$-compact saturated, as basic $P_\sigma$-open sets are upper sets by $a \prec b \sqsubseteq c \implies a \prec c$) and $\uparrow F_1 \supseteq \uparrow F_2 \supseteq \cdots$ is a filtered family, the failure of $P_\sigma$-compactness of $I^+$ implies by Hofmann–Mislove (`[AJ94]` Theorem 7.2.27) that $(\mathbf{B}X, P_\sigma)$ is not sober.

---

## 5. Computational Sanity Check (`verify.py`)

`verify.py` is a zero-float, pure-stdlib (`ast`, `sys`), AST-self-audited script using exact scaled integer arithmetic ($M = 4^6 = 4096$, `BinOp` restricted to `Add`/`Sub`/`Mult`, no `AugAssign`, single `open` call) that checks:
1. `CHECK_1`: AST self-audit.
2. `CHECK_2`: Bounded $T_1$ quasi-metric axioms and triangle inequality on all $33^3 = 35{,}937$ triples of the finite truncation $X_{3,4} = (\mathcal{P}(\{0,1,2\}) \times \{4^{-n} : 1 \le n \le 4\}) \cup \{*\}$, plus strict asymmetry witnesses.
3. `CHECK_3`: Exact discrete-topology isolation balls for all $33$ points of $X_{3,4}$.
4. `CHECK_4`: Formal-ball $\prec$, $\sqsubseteq$ transitivity/mixed-transitivity, exact equivalence $(\dagger)$ for all $80 \times 80 = 6{,}400$ pairs of generators $g(S, n)$ on $\{0, 1, 2, 3\} \times \{1..5\}$, directedness/roundness witnesses for all pairs with $n_1, n_2 \le 4$, exact order-embedding $(\mathcal{P}(\{0,1,2,3\}), \subseteq) \hookrightarrow (\mathcal{I}_Z)$ across all $16 \times 16 = 256$ pairs $(Z_1, Z_2)$ ($16$ pairwise distinct generator-membership sets), concrete $\sqsubseteq_{EM};\prec_{EM}\;\subseteq\;\prec_{EM}$ check on 2-element sets, and $g(S, n) \prec_{EM} \{(*, 0)\}$ check.
5. `CHECK_5`: Exact Yoneda-limit behavior for Cauchy sequence $x_k = (S_k, 4^{-k})$ ($k = 1..5$) against every point of $X_{2,4}$ plus non-Smyth-completeness witness $d(*, x_k) = M$.
6. `CHECK_6`: Bonus Section 4 check: $F_k \prec_{EM} F_{k+1}$ for $k = 1..4$, exact computation of $I^+ \cap (X_{2,4} \times \{0, 4^{-4}, 4^{-3}, 4^{-2}\}) = \{((\emptyset, 4^{-m}), 0) : 1 \le m \le 4\} \cup \{(*, 0)\}$, and singleton intersections $U_m \cap I^+_4$ and $U_* \cap I^+_4$.

*(Scope note: `verify.py` mechanically checks finite truncations of all algebraic, topological, Egli–Milner, order-embedding, Yoneda-limit, and $I^+$ identities. The infinite-cardinality step $|\mathbf{C}\mathbf{B}X| \le \mathfrak{c} < 2^{\mathfrak{c}} \le |\mathbf{P}\mathbf{B}X|$ and the net-completeness argument are proved analytically in ZFC in Sections 2–3 and are not formally verified in a proof assistant.)*
