# Proof: Uniform Non-Trivial MSO-Decidable Expansions of All Labelled Integer (and Linear) Orderings

- **Target:** `bes-rabinovich-lmcs2011-uniform-z-expansions`
- **Source:** Alexis Bès and Alexander Rabinovich, *Decidable Expansions of Labelled Linear Orderings*, Logical Methods in Computer Science **7**(2:5)2011, pp. 1–18 (`doi:10.2168/LMCS-7(2:5)2011`, `arXiv:1102.2232v2`), Section 5 (*"Further Results and Open Questions"*), p. 16.
- **Question (verbatim):** *"An interesting issue is to prove uniform versions of our results in the sense of items (2) in Propositions 2.8 and 3.6. A first step would be to generalize Proposition 3.6 to all structures $(\mathbb{Z}, <, \overline{P})$."*
- **Outcome:** **YES** — completely proved for every fixed finite signature $\Delta = \{<, P_1, \dots, P_n\}$ ($n \ge 0$), both for all structures $M = (\mathbb{Z}, <, \overline{P})$ (**Theorem 2**, generalizing Proposition 3.6) and for all labelled linear orderings $M = (A, <, \overline{P})$ containing an interval of order type $\omega$ or $-\omega$ (**Corollary 2**, uniformizing Theorem 4.1 and Corollary 4.2).
- **Scope note:** As in Propositions 2.8 and 3.6 and Theorem 4.1, $n \ge 0$ is fixed (so $E, g_1, g_2$ depend only on $n$, not on $M$). Separate paragraphs of Section 5 concerning infinitely many predicates, FO logic, and countable orders lacking $\omega$/$-\omega$ intervals are outside the scope of this question.

---

## Conventions and Citations from `arXiv:1102.2232v2`

Fix $n \ge 0$, $\Delta = \{<, P_1, \dots, P_n\}$, $\Delta' = \Delta \cup \{P_{n+1}\}$, $\Sigma_n = \{0, 1\}^n$, and $\Sigma_{n+1} = \{0, 1\}^{n+1}$ (for $n = 0$, $\Sigma_0$ is a singleton and $\Sigma_1 = \{0, 1\}$). We cite the following results directly from Bès–Rabinovich (`arXiv:1102.2232v2`):

- **Lemma 1.2** (`\ref{comp}`): $H_k(\Delta)$ (and $H_k(\Delta')$) is finite and computable from $k$, and for any $\tau \in H_k(\Delta)$ and $\varphi$ with $\mathrm{qd}(\varphi) \le k$, one can decide whether $\tau \to \varphi$ or $\tau \to \neg\varphi$.
- **Theorem 1.4** (`\ref{thm:simplecomposition}`): the $k$-type $T^k$ of ordered sums $M_0 + M_1$ and $\sum_{i \in \mathbb{N}} M_i$ (constant type) is computable from the $k$-types of the summands. By order reversal (reversing $<$ in every MSO sentence preserves quantifier depth and induces a computable bijection on $H_k$), the dual holds for $(-\omega)$-sums: $\tau \times (-\omega) := T^k(\sum_{i \in -\omega} M_i)$ is computable from $\tau$.
- **Proposition 1.6** (`\ref{prop:def-interval}`): if $Q \subseteq A$ is MSO-definable in $M = (A, <, \overline{P})$ and $I \subseteq A$ is an interval, then $Q \cap I$ is MSO-definable in $M_I$.
- **Proposition 2.8** (`\ref{prop:2ndConstructionN}`): there exist a map $E_\omega$ and recursive functions $g_1^\omega, g_2^\omega$ mapping every $M = (\mathbb{N}, <, \overline{P})$ to an expansion $M' = (M, P_{n+1})$ such that $P_{n+1}$ is not definable in $M$ and $g_1^\omega$ computes $T^k(M')$ from $k$ and $T^{g_2^\omega(k)}(M)$. By order reversal, the dual holds for $-\omega$ with $E_{-\omega}$ and $g_1^{-\omega}, g_2^{-\omega}$.
- **Proposition 2.9** (`\ref{prop:unifhomog}`) and **Corollary 2.10** (`\ref{cor:compH}`): every $M = (\mathbb{N}, <, \overline{P})$ carries a uniformly homogeneous set $H = \{h_0 < h_1 < \dots\} \subseteq \mathbb{N}$ (so for all $k' \le i < j$, $T^{k'}(M_{[h_i, h_j[})$ takes a single constant value $\tau_{k'}$), and for each $i \in \mathbb{N}$ there is a computable $\Delta$-formula $\alpha_i(x)$ of depth $d_{\mathrm{H}}(i) := \mathrm{qd}(\alpha_i)$ defining $h_i$ in every $M = (\mathbb{N}, <, \overline{P})$.
- **Theorem 3.1** (`\ref{thm:semZ}`): for $M = (\mathbb{Z}, <, \overline{P})$, if $M$ is not recurrent then every $c \in \mathbb{Z}$ is definable in $M$; if $M$ is recurrent then no element is definable in $M$.
- **Lemma 3.5** (`\ref{lem:recur}`): every recurrent $M = (\mathbb{Z}, <, \overline{P})$ admits an expansion $M' = (M, P_{n+1})$ satisfying property `(*)`.
- **Proposition 3.6** (`\ref{prop:recurrent1}`): there exist recursive functions $g_1^{\mathrm{rec}}, g_2^{\mathrm{rec}}$ such that if $M = (\mathbb{Z}, <, \overline{P})$ is recurrent and $M'$ satisfies `(*)`, then $P_{n+1}$ is not definable in $M$ and $g_1^{\mathrm{rec}}$ computes $T^k(M')$ from $k$ and $T^{g_2^{\mathrm{rec}}(k)}(M)$ (taking $g_1^{\mathrm{rec}}(0, \_)$ to return the unique element of $H_0(\Delta')$).
- **Theorem 4.3** (`\ref{compositiontheorem}`): there exists a recursive function $f_{\mathrm{comp}}(k, l)$ and an algorithm computing $T^k(\sum_{i \in I} M_i)$ from $T^{f_{\mathrm{comp}}(k, l)}(I, <^I, Q_1, \dots, Q_p)$, where $Q_j = \{i \in I : T^k(M_i) = \tau_j\}$ ranges over all $(k, \{<, P_1, \dots, P_l\})$-Hintikka sentences.

**Quantifier-depth conventions.** Atomic formulas ($x = y$, $x < y$, $P_i(x)$, $x \in X$) have quantifier depth $0$; Boolean connectives take $\max$; each $\exists x, \forall x, \exists X, \forall X$ adds $1$. For any formula $\varphi$ and any interval $I \subseteq A$ defined by a quantifier-free order condition $\iota(z; \bar{u})$ with free parameters $\bar{u}$ (such as $z < x$, $z \ge x$, $x \le z < y$, $x < z \le y$, or $x < z < y$), define $\varphi^I$ by leaving atoms, Boolean connectives, and second-order quantifiers $Q Y$ unchanged, and replacing each first-order quantifier $\exists z\, \theta$ (resp. $\forall z\, \theta$) by $\exists z\, (\iota(z; \bar{u}) \wedge \theta^I)$ (resp. $\forall z\, (\iota(z; \bar{u}) \to \theta^I)$), after $\alpha$-renaming bound variables to avoid capturing $\bar{u}$. By immediate structural induction, for all $\bar{a} \in I$ and all $\bar{A} \subseteq A$,
$$M_I \models \varphi(\bar{a}, \bar{A} \cap I) \iff M \models \varphi^I(\bar{a}, \bar{A}),$$
(for the $\exists Y$ step, a witness $B \subseteq I$ satisfies $B \cap I = B$, and conversely a witness $B \subseteq A$ projects to $B \cap I \subseteq I$), and $\mathrm{qd}(\varphi^I) = \mathrm{qd}(\varphi)$ exactly.

For $M = (\mathbb{Z}, <, \overline{P})$, define $m(M) \in \mathbb{N} \cup \{\infty\}$ to be the least quantifier depth of a $\Delta$-formula $\varphi(x)$ with one free variable such that $M \models \exists! x\, \varphi(x)$ (with $m(M) = \infty$ iff no element is definable, which by Theorem 3.1 holds iff $M$ is recurrent). For each $s \in \mathbb{N}$, define:
$$\mathcal{R}_s := \{T^s(M) : M = (\mathbb{Z}, <, \overline{P}) \text{ is recurrent}\} \subseteq H_s(\Delta),$$
and let $H_s^{\mathrm{fin}} := \{T^s(w) : w \in \Sigma_n^+\} \subseteq H_s(\Delta)$ be the finite semigroup of $s$-types of nonempty finite words under concatenation $+$.

---

## Lemma 1 (Finite-Semigroup Stability)

Let $S$ be a finite semigroup (written multiplicatively), let $S^1 = S \cup \{1\}$ be $S$ with a formal identity adjoined, and let $S_C \subseteq S$ be a nonempty subset generating $S$. Let $e_0 \in S_C$ minimize $|S^1 e_0 S^1|$ among all elements of $S_C$. Suppose:
1. $e \in S_C$ is an idempotent of the form $e = e_0 \delta_R$ for some $\delta_R \in S_C$;
2. $f_L \in S_C$ is an idempotent of the form $f_L = \gamma_L e$ for some $\gamma_L \in S_C$.

Then $e f_L = e$ and $f_L e = f_L$.

### Proof

Since $e$ is idempotent, $f_L e = (\gamma_L e) e = \gamma_L (e e) = \gamma_L e = f_L$.

For $e f_L = e$: first, $e = e_0 \delta_R \in S^1 e_0 S^1$ gives $S^1 e S^1 \subseteq S^1 e_0 S^1$, so by minimality of $|S^1 e_0 S^1|$ over $S_C$, we have $S^1 e S^1 = S^1 e_0 S^1$. Next, $f_L = \gamma_L e \in S^1 e S^1$ gives $S^1 f_L S^1 \subseteq S^1 e S^1 = S^1 e_0 S^1$, so by minimality again, $S^1 f_L S^1 = S^1 e S^1$. In particular, $e \in S^1 f_L S^1$, so there exist $\alpha, \beta \in S^1$ such that $e = \alpha f_L \beta = (\alpha \gamma_L) e \beta$.

By induction on $k \ge 1$, $e = (\alpha \gamma_L)^k e \beta^k$. Since $S^1$ is finite, there exist integers $r \ge 1$ and $d \ge 1$ with $\beta^r = \beta^{r+d}$. Set $q := r d \ge r \ge 1$. Because $q \ge r$ and $d \mid q$, we have $\beta^{2q} = \beta^q$, so right-multiplying $e = (\alpha \gamma_L)^q e \beta^q$ by $\beta^q$ yields
$$e \beta^q = (\alpha \gamma_L)^q e \beta^{2q} = (\alpha \gamma_L)^q e \beta^q = e.$$
Substituting back gives
$$e = (\alpha \gamma_L)^q e = (\alpha \gamma_L)^{q-1} \alpha (\gamma_L e) = s_0 f_L,$$
where $s_0 := (\alpha \gamma_L)^{q-1} \alpha \in S^1$ (valid since $q - 1 \ge 0$). Because $f_L$ is idempotent,
$$e f_L = (s_0 f_L) f_L = s_0 (f_L f_L) = s_0 f_L = e. \qquad \square$$

---

## Theorem 1 (Lemma A: Definable Witness for Non-Recurrent $s$-Types)

For every $s \in \mathbb{N}$ and every $M = (\mathbb{Z}, <, \overline{P})$, if $m(M) > s + 2$, then there exist an idempotent $e \in H_s^{\mathrm{fin}}$ (realized by some nonempty finite word $p \in \Sigma_n^+$ with $T^s(p) = e$) such that
$$T^s(M) = (e \times (-\omega)) + (e \times \omega) = T^s(p^\zeta) \in \mathcal{R}_s.$$
Contrapositively: if $T^s(M) \notin \mathcal{R}_s$, then $m(M) \le s + 2$.

### Proof

If $s = 0$, $H_0(\Delta)$ is a singleton (there are no constant symbols in $\Delta$), so $T^0(M) = T^0(p^\zeta) \in \mathcal{R}_0$ for any $p \in \Sigma_n^+$ (and $T^0(p)$ is idempotent). Assume $s \ge 1$ and $m(M) > s + 2$.

Set $u := T^s(M_{I_{<0}})$ and $v_0 := T^s(M_{I_{\ge 0}})$ in $H_s(\Delta)$, and define the context class
$$C := \{x \in \mathbb{Z} : T^s(M_{I_{<x}}) = u \text{ and } T^s(M_{I_{\ge x}}) = v_0\}.$$
Clearly $0 \in C$, and $C$ is defined in $M$ by the formula $\chi(x) \equiv u^{<x} \wedge v_0^{\ge x}$ of quantifier depth $\le s$. Let
$$S_C := \{T^s(M_{[x, y[}) : x, y \in C,\; x < y\} \subseteq H_s^{\mathrm{fin}}.$$
Note $S_C$ is finite (as $H_s(\Delta)$ is finite) and nonempty (since if $C = \{0\}$ then $\chi(x)$ defines $0$ at depth $\le s < m(M)$).

**Cofinality of every $t \in S_C$.** Fix any $t \in S_C$, and define
$$\psi_t(x) \equiv \chi(x) \wedge \exists y\,(x < y \wedge \chi(y) \wedge t^{[x, y[}), \qquad \psi'_t(y) \equiv \chi(y) \wedge \exists x\,(x < y \wedge \chi(x) \wedge t^{[x, y[}).$$
Both formulas have quantifier depth $\le s + 1$, and both define nonempty subsets of $\mathbb{Z}$ (since $t \in S_C$). If $\{x \in \mathbb{Z} : M \models \psi_t(x)\}$ were bounded above, its maximum element would be uniquely defined by $\psi_t(x) \wedge \forall z\,(\psi_t(z) \to z \le x)$, which has quantifier depth $\le s + 2 < m(M)$, a contradiction. Hence $\{x : M \models \psi_t(x)\}$ is unbounded above. Symmetrically, if $\{y \in \mathbb{Z} : M \models \psi'_t(y)\}$ were bounded below, its minimum element would be uniquely defined by $\psi'_t(y) \wedge \forall z\,(\psi'_t(z) \to y \le z)$ of depth $\le s + 2 < m(M)$, a contradiction. Hence $\{y : M \models \psi'_t(y)\}$ is unbounded below.

**Right Ramsey step.** Let $S := \langle S_C \rangle \subseteq H_s^{\mathrm{fin}}$ be the finite subsemigroup generated by $S_C$ (written multiplicatively inside Lemma 1, and additively as $+$ for $s$-types). Pick $e_0 \in S_C$ minimizing $|S^1 e_0 S^1|$ among all elements of $S_C$. Since $\{x : M \models \psi_{e_0}(x)\}$ is unbounded above, inductively choose integers $x_0 < y_0 < x_1 < y_1 < \dots$ in $C$ such that $T^s(M_{[x_i, y_i[}) = e_0$ for all $i \in \mathbb{N}$. Color each 2-element subset $\{i, j\} \subset \mathbb{N}$ ($i < j$) by $T^s(M_{[x_i, x_j[}) \in S_C$. By the infinite Ramsey theorem, there exist an infinite subset $i_0 < i_1 < i_2 < \dots$ and a color $e \in S_C$ such that $T^s(M_{[x_{i_a}, x_{i_b}[}) = e$ for all $0 \le a < b$. Then:
- $e + e = T^s(M_{[x_{i_0}, x_{i_1}[}) + T^s(M_{[x_{i_1}, x_{i_2}[}) = T^s(M_{[x_{i_0}, x_{i_2}[}) = e$, so $e$ is idempotent;
- since $i_0 < i_1$, we have $x_{i_0} < y_{i_0} < x_{i_0 + 1} \le x_{i_1}$, so $e = T^s(M_{[x_{i_0}, y_{i_0}[}) + T^s(M_{[y_{i_0}, x_{i_1}[}) = e_0 + \delta_R$ with $\delta_R \in S_C$;
- since $x_{i_0} \in C$ and $(x_{i_a})_{a \ge 0}$ is strictly increasing in $\mathbb{Z}$ (hence unbounded above), $M_{I_{\ge x_{i_0}}} = \sum_{a \in \mathbb{N}} M_{[x_{i_a}, x_{i_{a+1}}[}$, so by Theorem 1.4(b), $v_0 = T^s(M_{I_{\ge x_{i_0}}}) = e \times \omega$.

**Left Ramsey step.** Since $e \in S_C$, the set $\{y : M \models \psi'_e(y)\}$ is unbounded below, so inductively choose integers $y'_0 > x'_0 > y'_1 > x'_1 > \dots$ in $C$ with $T^s(M_{[x'_i, y'_i[}) = e$ for all $i \in \mathbb{N}$. Color each $\{i, j\} \subset \mathbb{N}$ ($i < j$) by $T^s(M_{[y'_j, y'_i[}) \in S_C$. By the infinite Ramsey theorem, there exist $j_0 < j_1 < j_2 < \dots$ and $f_L \in S_C$ such that $T^s(M_{[y'_{j_b}, y'_{j_a}[}) = f_L$ for all $0 \le a < b$. Then:
- $f_L + f_L = T^s(M_{[y'_{j_2}, y'_{j_1}[}) + T^s(M_{[y'_{j_1}, y'_{j_0}[}) = T^s(M_{[y'_{j_2}, y'_{j_0}[}) = f_L$, so $f_L$ is idempotent;
- since $j_0 < j_1$, we have $y'_{j_1} \le y'_{j_0 + 1} < x'_{j_0} < y'_{j_0}$, so $f_L = T^s(M_{[y'_{j_1}, x'_{j_0}[}) + T^s(M_{[x'_{j_0}, y'_{j_0}[}) = \gamma_L + e$ with $\gamma_L \in S_C$;
- since $y'_{j_0} \in C$ and $(y'_{j_a})_{a \ge 0}$ is strictly decreasing in $\mathbb{Z}$ (hence unbounded below), $M_{I_{< y'_{j_0}}} = \sum_{a \in -\omega} M_{[y'_{j_{a+1}}, y'_{j_a}[}$, so by dual Theorem 1.4(b), $u = T^s(M_{I_{< y'_{j_0}}}) = f_L \times (-\omega)$.

**Applying Lemma 1 and regrouping.** By Lemma 1 applied to $S = \langle S_C \rangle$, $e_0$, $e$, and $f_L$, we have $f_L + e = f_L$ and $e + f_L = e$. Since $e, f_L \in S_C$, choose nonempty finite words $p, p_L \in \Sigma_n^+$ (of lengths $b \ge 1$ and $a \ge 1$) with $T^s(p) = e$ and $T^s(p_L) = f_L$. Consider the $(-\omega)$-word $W$ on $(-\infty, 0)$ of period $a + b$ formed by repeating $p_L p$:
- partitioning $(-\infty, 0)$ into intervals $[-(a+b)m, -(a+b)(m-1)[$ ($m \ge 1$), each carrying $p_L p$ of $s$-type $f_L + e$, gives $T^s(W) = (f_L + e) \times (-\omega)$ by dual Theorem 1.4(b);
- partitioning $(-\infty, 0)$ into $[-b, 0[$ (carrying $p$ of $s$-type $e$) and $[-b - (a+b)m, -b - (a+b)(m-1)[$ ($m \ge 1$, each carrying $p p_L$ of $s$-type $e + f_L$) gives $T^s(W) = ((e + f_L) \times (-\omega)) + e$ by Theorem 1.4(a) and dual Theorem 1.4(b).

Therefore:
$$u = f_L \times (-\omega) = (f_L + e) \times (-\omega) = ((e + f_L) \times (-\omega)) + e = (e \times (-\omega)) + e = e \times (-\omega),$$
where the final equality holds because appending $p$ to $p^{-\omega}$ gives $p^{-\omega}$. Consequently,
$$T^s(M) = T^s(M_{I_{<0}}) + T^s(M_{I_{\ge 0}}) = u + v_0 = (e \times (-\omega)) + (e \times \omega) = T^s(p^\zeta).$$
Since $p \in \Sigma_n^+$ is nonempty, the periodic word $p^\zeta$ is recurrent (if a factor $w$ occurs at position $i$, it also occurs at $i + m|p|$ for every $m \in \mathbb{Z}$, hence in every prefix and suffix). Thus $T^s(M) = T^s(p^\zeta) \in \mathcal{R}_s$. $\square$

---

## Corollary 1 (Computability of $\mathcal{R}_s$)

For every $s \in \mathbb{N}$,
$$\mathcal{R}_s = \big\{\,(e \times (-\omega)) + (e \times \omega) : e \in H_s^{\mathrm{fin}},\; e + e = e\,\big\},$$
and $\mathcal{R}_s$ is computable from $s$.

### Proof

$(\supseteq)$: If $e \in H_s^{\mathrm{fin}}$ is idempotent, pick $p \in \Sigma_n^+$ with $T^s(p) = e$; then $p^\zeta$ is recurrent and $T^s(p^\zeta) = (e \times (-\omega)) + (e \times \omega) \in \mathcal{R}_s$.
$(\subseteq)$: If $M = (\mathbb{Z}, <, \overline{P})$ is recurrent, Theorem 3.1 gives $m(M) = \infty > s + 2$, so Theorem 1 gives an idempotent $e \in H_s^{\mathrm{fin}}$ with $T^s(M) = (e \times (-\omega)) + (e \times \omega)$.

To compute $\mathcal{R}_s$ from $s$: compute the finite set $H_s(\Delta)$ (Lemma 1.2) and the binary table of $+$ on $H_s(\Delta)$ (Theorem 1.4(a)); compute $A_0 := \{T^s(M_a) : a \in \Sigma_n\}$ by direct evaluation on 1-element chains; iteratively close $A_{i+1} := A_i \cup \{x + y : x, y \in A_i\}$ until $A_{i+1} = A_i$ (terminates since $H_s(\Delta)$ is finite), obtaining $H_s^{\mathrm{fin}}$; finally output $\{(e \times (-\omega)) + (e \times \omega) : e \in H_s^{\mathrm{fin}},\, e + e = e\}$ using Theorem 1.4(a) and dual Theorem 1.4(b). $\square$

---

## Theorem 2 (Uniform Version of Proposition 3.6 for All $M = (\mathbb{Z}, <, \overline{P})$)

For every fixed $n \ge 0$ ($\Delta = \{<, P_1, \dots, P_n\}$, $\Delta' = \Delta \cup \{P_{n+1}\}$), there exist a map $E$ and recursive functions $g_1, g_2 : \mathbb{N} \to \mathbb{N}$ such that $E$ maps every structure $M = (\mathbb{Z}, <, \overline{P})$ to an expansion $M' = E(M) = (M, Q)$ satisfying:
1. $Q$ is not MSO-definable in $M$;
2. $g_1$ computes $T^k(M')$ from $k$ and $T^{g_2(k)}(M)$ for every $k \in \mathbb{N}$.

### Proof

#### Step 1: Parameters and Limit Classification $k^*(M)$

For each $k \in \mathbb{N}$, set $L(k) := |H_k(\Delta')| + 1$ (computable from $k$ by Lemma 1.2). Notice that for $k \ge 1$, the finite chains of lengths $1, \dots, k$ are pairwise non-$k$-equivalent (distinguished by $\exists x_1 \dots \exists x_j (x_1 < \dots < x_j)$), and the length-$1$ chain carries two distinct $P_{n+1}$-labels (distinguished by $\exists x\, P_{n+1}(x)$), so $|H_k(\Delta')| \ge k + 1$ and hence $L(k) \ge k + 2 \ge 3$ (and $L(0) \ge 2$). Also $2^L > L > |H_k(\Delta')|$ for every $L = L(k) \ge 2$.

Define a strictly increasing recursive function $r : \mathbb{N} \to \mathbb{N}$ by
$$r(0) := \max\big(g_2^{\mathrm{rec}}(0),\; L(0) + 6\big), \qquad r(k) := \max\big(r(k - 1) + 1,\; g_2^{\mathrm{rec}}(k),\; L(k) + 6\big) \quad (k \ge 1).$$
For every $M = (\mathbb{Z}, <, \overline{P})$, define
$$k^*(M) := \sup\{k \in \mathbb{N} : T^{r(k)}(M) \in \mathcal{R}_{r(k)}\} \in \{-1, 0, 1, 2, \dots\} \cup \{\infty\}$$
(with $\sup \emptyset = -1$). Because $s_1 \le s_2$ and $T^{s_2}(M) \in \mathcal{R}_{s_2}$ imply $T^{s_1}(M) \in \mathcal{R}_{s_1}$ (restricting a recurrent witness $M_{\mathrm{rec}}$ to quantifier depth $\le s_1$), and $r$ is strictly increasing, $\{k \in \mathbb{N} : T^{r(k)}(M) \in \mathcal{R}_{r(k)}\}$ is an initial segment of $\mathbb{N}$.

**Equivalence:** $k^*(M) = \infty \iff M$ is recurrent. If $M$ is recurrent, $T^{r(k)}(M) \in \mathcal{R}_{r(k)}$ for all $k$. Conversely, if $M$ is not recurrent, Theorem 3.1 gives a formula $\varphi(x)$ of depth $m = m(M) < \infty$ defining a unique element of $M$; the sentence $\exists x\,(\varphi(x) \wedge \forall y\,(\varphi(y) \to y = x))$ has depth $\le m + 2$, holds in $M$, and fails in every recurrent structure (Theorem 3.1), so $T^{r(k)}(M) \notin \mathcal{R}_{r(k)}$ once $r(k) \ge m + 2$, hence $k^*(M) < \infty$.

Fix a computable enumeration of canonical $\Delta$-formulas $\varphi(x)$ in one free variable $x$, ordered first by nondecreasing quantifier depth $d = \mathrm{qd}(\varphi)$ and then lexicographically, where bound variables of depth-$d$ formulas are drawn from $\{v_1, \dots, v_d, V_1, \dots, V_d\}$ (finitely many per depth, since every formula of depth $d$ can be $\alpha$-renamed into this set). Whenever $M$ is non-recurrent, let $\varphi_M(x)$ be the first formula in this enumeration such that $M \models \exists! x\, \varphi_M(x)$ (so $\mathrm{qd}(\varphi_M) = m(M)$), and let $c_M \in \mathbb{Z}$ be the unique element satisfying $M \models \varphi_M(c_M)$.

Also let $<_{\mathrm{lex}}$ be the MSO-definable strict total order on subsets of any finite linear order:
$$R_1 <_{\mathrm{lex}} R_2 \;\equiv\; \exists x\,\Big(x \notin R_1 \wedge x \in R_2 \wedge \forall y\,\big(y < x \to (y \in R_1 \leftrightarrow y \in R_2)\big)\Big),$$
and $R_1 \le_{\mathrm{lex}} R_2 \equiv (R_1 = R_2) \vee (R_1 <_{\mathrm{lex}} R_2)$ (both of quantifier depth $2$). Let $\mathrm{Pow}_2 := \{2^j : j \in \mathbb{N}\}$.

#### Step 2: Uniform Construction $E(M) = (M, Q)$

**Case 1: $k^*(M) = \infty$ ($M$ is recurrent).** Choose $Q \subseteq \mathbb{Z}$ by Lemma 3.5 so that $(M, Q)$ satisfies `(*)`.

**Case 2: $k^*(M) \le 0$.** Then $T^{r(1)}(M) \notin \mathcal{R}_{r(1)}$, so by Theorem 1, $m(M) \le r(1) + 2$. Let $c := c_M$. Set $Q \cap I_{< c} := \emptyset$, and define $Q \cap I_{\ge c}$ by applying Proposition 2.8 ($E_\omega$) to $M_{I_{\ge c}}$.

**Case 3: $k^*(M) = k_0 \in \{1, 2, \dots\}$.** Then $T^{r(k_0)}(M) \in \mathcal{R}_{r(k_0)}$ and $T^{r(k_0 + 1)}(M) \notin \mathcal{R}_{r(k_0 + 1)}$, so by Theorem 1, $m(M) \le r(k_0 + 1) + 2$. Let $c := c_M$, $\tau_{k_0} := g_1^{\mathrm{rec}}(k_0, T^{g_2^{\mathrm{rec}}(k_0)}(M)) \in H_{k_0}(\Delta')$, $L := L(k_0) \ge k_0 + 2$, and $s := L + 2 \ge k_0 + 4$.

Let $u \in \Sigma_n^L$ be the lex-least length-$L$ word occurring in $w(M)$, and let $(u'_1, u'_2) \in (\Sigma_{n+1}^L)^2$ be the lex-least pair of distinct words such that $\pi(u'_1) = \pi(u'_2) = u$ and $T^{k_0}(u'_1) = T^{k_0}(u'_2)$ (exists by pigeonhole since $2^L > |H_{k_0}(\Delta')|$).

*Existence of a witness $Q_* \subseteq \mathbb{Z}$.* Because $T^{r(k_0)}(M) \in \mathcal{R}_{r(k_0)}$, pick a recurrent $M_{\mathrm{rec}}$ with $T^{r(k_0)}(M_{\mathrm{rec}}) = T^{r(k_0)}(M)$, and by Lemma 3.5 let $M'_{\mathrm{rec}} = (M_{\mathrm{rec}}, Q_0)$ satisfy `(*)`. Since $r(k_0) \ge g_2^{\mathrm{rec}}(k_0)$, Proposition 3.6 gives
$$T^{k_0}(M'_{\mathrm{rec}}) = g_1^{\mathrm{rec}}(k_0, T^{g_2^{\mathrm{rec}}(k_0)}(M_{\mathrm{rec}})) = g_1^{\mathrm{rec}}(k_0, T^{g_2^{\mathrm{rec}}(k_0)}(M)) = \tau_{k_0}.$$
Occurrence of $u$ is expressed by $\exists x_0 \dots \exists x_{L-1}\,(\bigwedge_{j=0}^{L-2} \mathrm{succ}(x_j, x_{j+1}) \wedge \bigwedge_{j=0}^{L-1} \mathrm{let}_{u[j]}(x_j))$, where $\mathrm{succ}(y, z) \equiv y < z \wedge \neg\exists w\,(y < w < z)$ (depth $1$), so the sentence has depth $L + 1 < r(k_0)$. Thus $u$ occurs in $w(M_{\mathrm{rec}})$, hence by recurrence in every suffix of $w(M_{\mathrm{rec}})$, and hence by `(*)` the lift $u'_1$ occurs in every suffix of $w(M'_{\mathrm{rec}})$. Therefore $M_{\mathrm{rec}}$ satisfies the sentence
$$\Psi \;\equiv\; \exists X\,\Big(\tau_{k_0}(X) \wedge \forall y\,\exists x_0 \dots \exists x_{L-1}\,\big(y < x_0 \wedge \bigwedge_{j=0}^{L-2} \mathrm{succ}(x_j, x_{j+1}) \wedge \bigwedge_{j=0}^{L-1} \mathrm{let}'_{u'_1[j]}(x_j, X)\big)\Big),$$
where $\tau_{k_0}(X)$ replaces each $P_{n+1}(z)$ in $\tau_{k_0}$ by $z \in X$ (depth $\le k_0 \le L - 2$), and $\mathrm{let}'_{a}(x_j, X)$ encodes the $\Delta$-bits of $a$ and $x_j \in X$ / $x_j \notin X$ (depth $0$). Thus $\mathrm{qd}(\Psi) = 1 + \max(k_0, L + 2) = L + 3 < L + 6 \le r(k_0)$. Since $T^{r(k_0)}(M) = T^{r(k_0)}(M_{\mathrm{rec}})$, we have $M \models \Psi$. Fix a witness $Q_* \subseteq \mathbb{Z}$.

*Uniformly homogeneous decomposition.* Apply Proposition 2.9 to $M_+ := M_{I_{\ge c}}$ (order type $\omega$) and to $M_- := (M_{I_{< c}})^{\mathrm{rev}}$ (order type $\omega$), obtaining uniformly homogeneous sets $H_+ = \{h^+_0 < h^+_1 < \dots\} \subseteq [c, \infty[$ and $H_- = \{h^-_0 > h^-_1 > \dots\} \subseteq (-\infty, c[$. For every $k' \ge 0$, there exist single idempotent $k'$-types $\tau^+_{k'}$ and $\tau^-_{k'}$ such that:
- $T^{k'}(M_{[h^+_j, h^+_{j'}[}) = \tau^+_{k'}$ for all $k' \le j < j'$;
- $T^{k'}(M_{]h^-_{i'}, h^-_i]}) = \tau^-_{k'}$ for all $k' \le i < i'$ (since $]h^-_{i'}, h^-_i]$ reversed is $[h^-_i, h^-_{i'}[_{\mathrm{rev}}$ in $M_-$).

Decompose $\mathbb{Z}$ into pairwise disjoint, strictly ordered, nonempty intervals:
$$M \;=\; \sum_{i \ge s + 2} B^-_i \;+\; B^-_{s+1} \;+\; C_s \;+\; B^+_{s+1} \;+\; \sum_{t \ge 0} B^+_{s+2+t},$$
where $B^-_i := M_{]h^-_{i+1}, h^-_i]}$ ($i \ge s + 1$, each with $T^s = \tau^-_s$), $C_s := M_{]h^-_{s+1}, h^+_{s+1}[}$ (contains $h^-_s < c \le h^+_s$, so $|C_s| \ge 2$), and $B^+_j := M_{[h^+_j, h^+_{j+1}[}$ ($j \ge s + 1$, each with $T^s = \tau^+_s$).

*Canonical 5-tuple.* We claim there exists $(\alpha_1, \alpha_0, \beta, \gamma_0, \gamma_1) \in H_{k_0}(\Delta')^5$ satisfying:
- (i) $\alpha_1 + \alpha_1 = \alpha_1$ and $\gamma_1 + \gamma_1 = \gamma_1$;
- (ii) $(\alpha_1 \times (-\omega)) + \alpha_0 + \beta + \gamma_0 + (\gamma_1 \times \omega) = \tau_{k_0}$;
- (iii) $\tau^-_s \to \exists R\, \alpha_1(R)$, $\tau^-_s \to \exists R\, \alpha_0(R)$, $T^s(C_s) \to \exists R\, \beta(R)$, $\tau^+_s \to \exists R\, \gamma_0(R)$, and $\tau^+_s \to \exists R_1 \exists R_2\,(R_1 \neq R_2 \wedge \gamma_1(R_1) \wedge \gamma_1(R_2))$ (all of depth $\le k_0 + 2 < s$).

Indeed, using the witness $Q_*$:
- Inductively pick $a_0 := h^+_{s+1} < a_1 < a_2 < \dots$ in $\{h^+_j : j \ge s + 1\}$ such that each $[a_m, a_{m+1}[$ contains a full occurrence $[x_0, x_0 + L[$ of $u'_1$ in $(M, Q_*)$ (possible since $u'_1$ occurs starting at arbitrarily large $x_0$). By Ramsey's theorem on pairs $\{m, m'\} \subset \{1, 2, \dots\}$ ($m < m'$) colored by $T^{k_0}((M, Q_*)_{[a_m, a_{m'}[}) \in H_{k_0}(\Delta')$, obtain $1 \le m_0 < m_1 < m_2 < \dots$ and an idempotent $\gamma_1 \in H_{k_0}(\Delta')$ with $T^{k_0}((M, Q_*)_{[a_{m_p}, a_{m_q}[}) = \gamma_1$ for all $p < q$. Let $R_1 := Q_* \cap [a_{m_0}, a_{m_1}[$, and form $R_2$ by replacing the $P_{n+1}$-bits on an occurrence $[x_0, x_0 + L[ \subseteq [a_{m_0}, a_{m_0+1}[ \subseteq [a_{m_0}, a_{m_1}[$ of $u'_1$ by those of $u'_2$. Since $u'_1 \neq u'_2$, $\pi(u'_1) = \pi(u'_2) = u$, and $T^{k_0}(u'_1) = T^{k_0}(u'_2)$, Theorem 1.4(a) gives $R_1 \neq R_2$ and $T^{k_0}(M_{[a_{m_0}, a_{m_1}[}, R_2) = T^{k_0}(M_{[a_{m_0}, a_{m_1}[}, R_1) = \gamma_1$. Since $T^s(M_{[a_{m_0}, a_{m_1}[}) = \tau^+_s$, $\gamma_1$ satisfies the last clause of (iii). Set $\gamma_0 := T^{k_0}((M, Q_*)_{[h^+_{s+1}, a_{m_0}[})$; since $a_{m_0} > h^+_{s+1}$, $T^s(M_{[h^+_{s+1}, a_{m_0}[}) = \tau^+_s$, so $\tau^+_s \to \exists R\, \gamma_0(R)$, and $T^{k_0}((M, Q_*)_{[h^+_{s+1}, \infty[}) = \gamma_0 + (\gamma_1 \times \omega)$.
- By Ramsey's theorem on pairs $\{i, j\} \subset \{s + 2, s + 3, \dots\}$ ($i < j$) colored by $T^{k_0}((M, Q_*)_{]h^-_j, h^-_i]}) \in H_{k_0}(\Delta')$, obtain $s + 2 \le l_0 < l_1 < l_2 < \dots$ and an idempotent $\alpha_1 \in H_{k_0}(\Delta')$ with $T^{k_0}((M, Q_*)_{]h^-_{l_q}, h^-_{l_p}]}) = \alpha_1$ for all $p < q$. Set $\alpha_0 := T^{k_0}((M, Q_*)_{]h^-_{l_0}, h^-_{s+1}]})$. Since $T^s(M_{]h^-_{l_1}, h^-_{l_0}]}) = T^s(M_{]h^-_{l_0}, h^-_{s+1}]}) = \tau^-_s$, both $\alpha_1, \alpha_0$ satisfy (iii), and $T^{k_0}((M, Q_*)_{]-\infty, h^-_{s+1}]}) = (\alpha_1 \times (-\omega)) + \alpha_0$.
- Set $\beta := T^{k_0}((M, Q_*)_{]h^-_{s+1}, h^+_{s+1}[})$. Then $T^s(C_s) \to \exists R\, \beta(R)$, and Theorem 1.4(a) yields $(\alpha_1 \times (-\omega)) + \alpha_0 + \beta + \gamma_0 + (\gamma_1 \times \omega) = T^{k_0}(M, Q_*) = \tau_{k_0}$.

Pick the lex-least 5-tuple $(\alpha_1, \alpha_0, \beta, \gamma_0, \gamma_1) \in H_{k_0}(\Delta')^5$ satisfying (i)–(iii) (computable from $\tau_{k_0}, \tau^-_s, T^s(C_s), \tau^+_s$ by Lemma 1.2 and Theorem 1.4).

*Definition of $Q$.* Every block below is a finite nonempty linear order, so every nonempty family of its subsets has a unique $<_{\mathrm{lex}}$-least and $<_{\mathrm{lex}}$-greatest member:
- On $B^-_i$ ($i \ge s + 2$): $Q \cap B^-_i$ is the $<_{\mathrm{lex}}$-least subset realizing $\alpha_1$.
- On $B^-_{s+1}$ (resp. $C_s$, $B^+_{s+1}$): the $<_{\mathrm{lex}}$-least subset realizing $\alpha_0$ (resp. $\beta$, $\gamma_0$).
- On $B^+_{s+2+t}$ ($t \in \mathbb{N}$): if $t \notin \mathrm{Pow}_2$, the $<_{\mathrm{lex}}$-least subset $R^{(0)}_t$ realizing $\gamma_1$; if $t \in \mathrm{Pow}_2$, the $<_{\mathrm{lex}}$-greatest subset $R^{(1)}_t$ realizing $\gamma_1$. By (iii) and $T^s(B^+_{s+2+t}) = \tau^+_s$, at least two distinct realizations exist, so $R^{(0)}_t <_{\mathrm{lex}} R^{(1)}_t$.

#### Step 3: Non-Definability of $Q$ in $M$

- **Case 1:** Proposition 3.6(1).
- **Case 2:** By Proposition 2.8(1), $Q \cap I_{\ge c}$ is not definable in $M_{I_{\ge c}}$; by Proposition 1.6, $Q$ is not definable in $M$.
- **Case 3:** Suppose for contradiction that a $\Delta$-formula $\psi(x)$ of depth $d$ defines $Q$ in $M$. Set $k_2 := \max(d, s) + 6$, pick $j \ge 1$ so that $t := 2^j$ satisfies $s + 2 + t > k_2$, and set $t' := 2^j + 1$ (since $j \ge 1$, $2^j < t' < 2^{j+1}$, so $t' \notin \mathrm{Pow}_2$). Let $(a, b) := (h^+_{s+2+t}, h^+_{s+3+t})$ and $(a', b') := (h^+_{s+2+t'}, h^+_{s+3+t'})$. By uniform homogeneity of $H_{+, k_2}$:
  - $T^{k_2}(M_{]-\infty, a[}) = T^{k_2}(M_{]-\infty, h^+_{k_2}[}) + \tau^+_{k_2} = T^{k_2}(M_{]-\infty, a'[})$;
  - $T^{k_2}(M_{[a, b[}) = \tau^+_{k_2} = T^{k_2}(M_{[a', b'[})$;
  - $T^{k_2}(M_{[b, \infty[}) = \tau^+_{k_2} \times \omega = T^{k_2}(M_{[b', \infty[})$.

  Expand $\Delta$ by two unary predicates $A, B$ interpreted as $\{a\}, \{b\}$ vs. $\{a'\}, \{b'\}$. From $T^{k_2}(M_{[a, b[}) = T^{k_2}(M_{[a', b'[})$ (with $k_2 \ge 6$), $a$ and $a'$ carry the same $\Delta$-letter, and $M_{]a, b[} \equiv^{k_2 - 1} M_{]a', b'[}$ (for any $\theta$ of depth $\le k_2 - 1$, $M_{]a, b[} \models \theta \iff M_{[a, b[} \models \exists z\,((\forall w\, z \le w) \wedge \theta^{>z})$, depth $\le k_2$; and $|M_{[a, b[}| = 1 \iff |M_{[a', b'[}| = 1$). Likewise $b, b'$ carry the same $\Delta$-letter and $M_{]b, \infty[} \equiv^{k_2 - 1} M_{]b', \infty[}$. By Theorem 1.4(a) applied to $]-\infty, a[ + \{a\} + ]a, b[ + \{b\} + ]b, \infty[$ (omitting $]a, b[$ if empty),
  $$T^{k_2 - 1}(M, \{a\}, \{b\}) = T^{k_2 - 1}(M, \{a'\}, \{b'\}).$$
  Yet consider the $\Delta \cup \{A, B\}$-sentence
  $$\widehat{\Phi} \;\equiv\; \exists x \exists y\,\Big(x \in A \wedge y \in B \wedge \exists S\,\big(\forall z\,(z \in S \leftrightarrow (x \le z < y \wedge \psi(z))) \wedge \forall R\,(\gamma_1^{[x, y[}(R) \to (R \le_{\mathrm{lex}} S)^{[x, y[})\big)\Big).$$
  Its quantifier depth is at most $2 + 1 + \max(d + 1,\, 1 + \max(k_0, 2)) \le \max(d + 4, s + 4) < k_2 - 1$. In $(M, \{a\}, \{b\})$, the unique $S$ is $Q \cap [a, b[ = R^{(1)}_t$, which is $<_{\mathrm{lex}}$-greatest among realizations of $\gamma_1$ on $M_{[a, b[}$, so $\widehat{\Phi}$ holds. In $(M, \{a'\}, \{b'\})$, the unique $S$ is $Q \cap [a', b'[ = R^{(0)}_{t'}$, while $R := R^{(1)}_{t'} \subseteq [a', b'[$ satisfies $\gamma_1^{[a', b'[}(R)$ and $S <_{\mathrm{lex}} R$, so $\widehat{\Phi}$ fails — contradiction.

#### Step 4: Uniform Computability of $T^k(E(M))$ from $k$ and $T^{g_2(k)}(M)$

For $k \ge 2$, define the computable bounds:
- $s_{\max}(k) := \max_{1 \le j \le k - 1} (L(j) + 2)$,
- $k'_{\max}(k) := \max(k, s_{\max}(k)) + 3$,
- $d_{\max}(k) := \max_{0 \le i \le k'_{\max}(k) + 1} d_{\mathrm{H}}(i)$
(setting $s_{\max} = k'_{\max} = d_{\max} = 0$ for $k \le 1$). Define the recursive function
$$g_2(k) := \max\Big(r(\max(k, 1)) + 4,\; k + 1,\; g_2^\omega(k) + 1,\; 3 + \max\big(r(k) + 2,\; d_{\max}(k),\; k'_{\max}(k)\big)\Big).$$
Given $k \in \mathbb{N}$ and $T^{g_2(k)}(M)$, the algorithm $g_1$ proceeds in three mutually exclusive subcases:

**Subcase A: $T^{r(\max(k, 1))}(M) \in \mathcal{R}_{r(\max(k, 1))}$.** Then $k^*(M) \ge \max(k, 1)$, so either Case 1 or Case 3 with $k_0 \ge \max(k, 1)$ applies. Output $g_1^{\mathrm{rec}}(k, T^{g_2^{\mathrm{rec}}(k)}(M))$ (available since $g_2^{\mathrm{rec}}(k) \le r(k) \le r(\max(k, 1)) \le g_2(k)$). In Case 1 this equals $T^k(E(M))$ by Proposition 3.6(2). In Case 3, by Theorem 1.4(a) and (dual) 1.4(b), $T^{k_0}(E(M)) = (\alpha_1 \times (-\omega)) + \alpha_0 + \beta + \gamma_0 + (\gamma_1 \times \omega) = \tau_{k_0} = T^{k_0}(M'_{\mathrm{rec}})$, where $M'_{\mathrm{rec}}$ is a `(*)`-expansion of a recurrent $M_{\mathrm{rec}}$ with $T^{r(k_0)}(M_{\mathrm{rec}}) = T^{r(k_0)}(M)$; since $k \le k_0$ and $g_2^{\mathrm{rec}}(k) \le r(k) \le r(k_0)$, restricting to depth $k$ yields $T^k(E(M)) = T^k(M'_{\mathrm{rec}}) = g_1^{\mathrm{rec}}(k, T^{g_2^{\mathrm{rec}}(k)}(M))$.

**Subcase B: $T^{r(\max(k, 1))}(M) \notin \mathcal{R}_{r(\max(k, 1))}$ and $T^{r(1)}(M) \notin \mathcal{R}_{r(1)}$.** Then $k^*(M) \le 0$ (Case 2), so $m(M) \le r(1) + 2$. For every canonical $\varphi(x)$ of depth $\le r(1) + 2$, $\exists! x\, \varphi(x)$ has depth $\le r(1) + 4 \le g_2(k)$, so $T^{g_2(k)}(M)$ identifies $\varphi_M(x)$ (with $m_0 = \mathrm{qd}(\varphi_M) \le r(1) + 2$). For any sentence $\theta$ of depth $\le k$ (resp. $\le g_2^\omega(k)$), $M_{I_{< c_M}} \models \theta \iff M \models \exists x\,(\varphi_M(x) \wedge \theta^{<x})$ (resp. $M_{I_{\ge c_M}} \models \theta \iff M \models \exists x\,(\varphi_M(x) \wedge \theta^{\ge x})$), of depth $\le 1 + \max(m_0, k)$ (resp. $1 + \max(m_0, g_2^\omega(k))$), both $\le g_2(k)$. Thus compute $T^k(M_{I_{< c_M}}, \emptyset)$ (by substituting $\bot$ for $P_{n+1}$) and $T^k(M_{I_{\ge c_M}}, Q) = g_1^\omega(k, T^{g_2^\omega(k)}(M_{I_{\ge c_M}}))$, and output their sum via Theorem 1.4(a).

**Subcase C: $T^{r(\max(k, 1))}(M) \notin \mathcal{R}_{r(\max(k, 1))}$ and $T^{r(1)}(M) \in \mathcal{R}_{r(1)}$.** Then $k \ge 2$ and $k^*(M) = k_0 \in \{1, \dots, k - 1\}$ (Case 3). Since $r(j) \le r(k)$ for all $1 \le j \le k - 1$, $T^{r(k)}(M)$ determines the exact $k_0 = \max\{j \in \{1, \dots, k - 1\} : T^{r(j)}(M) \in \mathcal{R}_{r(j)}\}$. Compute $L := L(k_0)$, $s := L + 2 \le s_{\max}(k)$, $k' := \max(k, s) + 3 \le k'_{\max}(k)$, and $M_0 := k' - s - 2 \ge 1$.
1. Since $m(M) \le r(k_0 + 1) + 2 \le r(k) + 2$, $T^{r(k)+4}(M)$ determines $\varphi_M(x)$ (with $m_0 \le r(k) + 2$).
2. $T^{r(k)}(M)$ determines $\tau_{k_0} = g_1^{\mathrm{rec}}(k_0, T^{g_2^{\mathrm{rec}}(k_0)}(M))$ (as $g_2^{\mathrm{rec}}(k_0) \le r(k_0) \le r(k)$).
3. For every $0 \le i \le k' + 1$, define $\widehat{\alpha}^+_i(x) \equiv \exists y\,(\varphi_M(y) \wedge y \le x \wedge \alpha_i^{\ge y}(x))$ and $\widehat{\alpha}^-_i(x) \equiv \exists y\,(\varphi_M(y) \wedge x < y \wedge (\alpha_i^{\mathrm{rev}})^{< y}(x))$, which define $h^+_i$ and $h^-_i$ in $M$ with quantifier depth $\le 1 + \max(r(k) + 2, d_{\max}(k))$.
4. For any $0 \le i \le k'$, relativizing depth-$\le k'$ sentences to $[x, y[$ (resp. $]x, y]$, $]x, y[$) under $\exists x \exists y\,(\widehat{\alpha}^+_i(x) \wedge \widehat{\alpha}^+_{i+1}(y) \wedge \theta^{[x, y[})$ (and analogously for $B^-_i$ and $C_s$) has depth $\le 2 + \max(1 + \max(r(k) + 2, d_{\max}(k)), k'_{\max}(k)) \le g_2(k)$. Hence $T^{g_2(k)}(M)$ computes:
   - $\tau^+_{k'} = T^{k'}(B^+_{k'})$ and $\tau^-_{k'} = T^{k'}(B^-_{k'})$ (and thus $\tau^+_s, \tau^-_s$ by restriction);
   - $T^{k'}(C_s)$ (and thus $T^s(C_s)$);
   - $T^{k'}(B^-_i)$ for all $s + 1 \le i < k'$;
   - $T^{k'}(B^+_{s+1+t})$ for all $0 \le t \le M_0$ (noting $s + 2 + M_0 = k'$).
5. Compute the lex-least 5-tuple $(\alpha_1, \alpha_0, \beta, \gamma_0, \gamma_1) \in H_{k_0}(\Delta')^5$ satisfying (i)–(iii).
6. For any finite block $B$ with known $k'$-type $\tau = T^{k'}(B)$ and any $\gamma \in H_{k_0}(\Delta')$ realizable on $B$, the $k$-type of $(B, R_{\min})$ (resp. $(B, R_{\max})$) where $R_{\min}$ (resp. $R_{\max}$) is the $<_{\mathrm{lex}}$-least (resp. $<_{\mathrm{lex}}$-greatest) realization of $\gamma$ is computed from $\tau$, because $(B, R_{\min}) \models \theta$ iff
   $$B \models \exists R\,\Big(\gamma(R) \wedge \forall R'\,\big(\gamma(R') \to R \le_{\mathrm{lex}} R'\big) \wedge \theta(R)\Big)$$
   (and symmetrically $R' \le_{\mathrm{lex}} R$ for $R_{\max}$), which has depth $\le \max(k + 1, k_0 + 2, 4) < \max(k, s) + 3 = k'$.
   This computes $\nu_0 := T^k(B^-_i, Q)$ for all $i \ge k'$ (from $\tau^-_{k'}, \alpha_1, R_{\min}$), $T^k(B^-_i, Q)$ for $s + 2 \le i < k'$, $T^k(B^-_{s+1}, Q)$, $T^k(C_s, Q)$, $T^k(B^+_{s+1}, Q)$, $T^k(B^+_{s+2+t}, Q)$ for $0 \le t < M_0$, $\mu_0 := T^k(B^+_{s+2+t}, Q)$ for all $t \ge M_0$ with $t \notin \mathrm{Pow}_2$ (from $\tau^+_{k'}, \gamma_1, R_{\min}$), and $\mu_1 := T^k(B^+_{s+2+t}, Q)$ for all $t \ge M_0$ with $t \in \mathrm{Pow}_2$ (from $\tau^+_{k'}, \gamma_1, R_{\max}$).
7. *Computing $T^k(\sum_{t \ge M_0} (B^+_{s+2+t}, Q))$ uniformly in $(k, M_0)$.* Let $m := f_{\mathrm{comp}}(k, n + 1)$ and $S_{M_0} := \{u \in \mathbb{N} : u + M_0 \in \mathrm{Pow}_2\}$. To compute $T^m(\mathbb{N}, <, S_{M_0})$: let $\sigma_0 := T^m(\{0\}, \emptyset)$ and $\sigma_1 := T^m(\{0\}, \{0\})$. Since $H_m(\{<, S\})$ is finite, compute $t_0 \ge 1$ and $p \ge 1$ such that $\sigma_0^{(r + p)} = \sigma_0^{(r)}$ for all $r \ge t_0$. Pick $j_0 \ge 1$ with $2^{j_0} \ge \max(M_0, t_0 + 1)$, and compute $j_1 \ge j_0$ and $q \ge 1$ such that $2^{j + q} \equiv 2^j \pmod{p}$ for all $j \ge j_1$. For every $j \ge j_1$, the interval $[2^j - M_0, 2^{j+1} - M_0[$ in $(\mathbb{N}, <, S_{M_0})$ consists of one element of $S_{M_0}$ followed by $2^j - 1$ non-elements, so its $m$-type is $\sigma_1 + \sigma_0^{(2^j - 1)}$, which is periodic in $j$ with period $q$. Setting $\rho := \sum_{i = 0}^{q - 1} (\sigma_1 + \sigma_0^{(2^{j_1 + i} - 1)})$, Theorem 1.4(a)+(b) gives
   $$T^m(\mathbb{N}, <, S_{M_0}) = T^m([0, 2^{j_1} - M_0[, S_{M_0}) + (\rho \times \omega)$$
   (omitting the prefix if $2^{j_1} = M_0$). Each predicate $Q_j(u) \equiv (T^k(B^+_{s+2+M_0+u}, Q) = \tau'_j)$ in Theorem 4.3 is quantifier-free definable from $S_{M_0}(u)$ (as $\top$, $S_{M_0}(u)$, $\neg S_{M_0}(u)$, or $\bot$ according to membership of $\tau'_j$ in $\{\mu_0\}, \{\mu_1\}$), yielding $T^m(\mathbb{N}, <^I, Q_1, \dots, Q_p)$ and hence $T^k(\sum_{t \ge M_0} (B^+_{s+2+t}, Q))$ by Theorem 4.3.
8. Finally, by Theorem 1.4(a) and dual Theorem 1.4(b), output
   $$T^k(E(M)) = (\nu_0 \times (-\omega)) + \sum_{i = k'-1}^{s+2} T^k(B^-_i, Q) + T^k(B^-_{s+1}, Q) + T^k(C_s, Q) + T^k(B^+_{s+1}, Q) + \sum_{t = 0}^{M_0 - 1} T^k(B^+_{s+2+t}, Q) + T^k\!\Big(\sum_{t \ge M_0} (B^+_{s+2+t}, Q)\Big).$$

This establishes both (1) and (2) with $E, g_1, g_2$ completely independent of $M$. $\square$

---

## Corollary 2 (Uniform Versions of Theorem 4.1 and Corollary 4.2)

For every fixed $n \ge 0$ ($\Delta = \{<, P_1, \dots, P_n\}$, $\Delta' = \Delta \cup \{P_{n+1}\}$), there exist a map $E_{\mathrm{gen}}$ and recursive functions $g_1^{\mathrm{gen}}, g_2^{\mathrm{gen}} : \mathbb{N} \to \mathbb{N}$ such that for every labelled linear ordering $M = (A, <, \overline{P})$ whose underlying order $(A, <)$ contains an interval of order type $\omega$ or $-\omega$ (in particular, every infinite scattered labelled linear ordering), the expansion $M' = E_{\mathrm{gen}}(M) = (M, P_{n+1})$ satisfies:
1. $P_{n+1}$ is not MSO-definable in $M$;
2. $g_1^{\mathrm{gen}}$ computes $T^k(M')$ from $k$ and $T^{g_2^{\mathrm{gen}}(k)}(M)$ for every $k \in \mathbb{N}$.

### Proof

Consider the convex equivalence relation $x \approx y$ iff the closed interval between $x$ and $y$ is finite. In any linear order, a closed interval $[x, y]$ ($x \le y$) is finite iff every nonempty subset $X \subseteq [x, y]$ has both a minimum and a maximum element (if $[x, y]$ is infinite, recursively choosing $a_0 := x$ and $a_{k+1} := \min\{z \in [x, y] : z > a_k\}$ either terminates at $y$ — forcing $[x, y] = \{a_0, \dots, a_m\}$ finite — or produces an infinite strictly increasing sequence in $[x, y]$ with no maximum). Hence $\approx$ is defined by a fixed $\Delta$-formula $\varepsilon(x, y)$ of quantifier depth $3$:
$$\varepsilon(x, y) \equiv \forall X\,\Big(\exists z\,(z \in [x, y] \wedge z \in X) \to \big(\mathrm{hasMin}(X \cap [x, y]) \wedge \mathrm{hasMax}(X \cap [x, y])\big)\Big),$$
where $z \in [x, y]$ is $(x \le z \le y) \vee (y \le z \le x)$ (depth $0$) and $\mathrm{hasMin}, \mathrm{hasMax}$ have depth $2$.

Write $M = \sum_{i \in I} M_i$, where $(I, <^I) = M/_\approx$ and each $\approx$-class $A_i$ is nonempty and has order type finite (iff $\mathrm{hasMin} \wedge \mathrm{hasMax}$), $\omega$ (iff $\mathrm{hasMin} \wedge \neg\mathrm{hasMax}$), $-\omega$ (iff $\neg\mathrm{hasMin} \wedge \mathrm{hasMax}$), or $\zeta$ (iff $\neg\mathrm{hasMin} \wedge \neg\mathrm{hasMax}$), each testable at depth $2$.

Define $E_{\mathrm{gen}}(M) = (M, P_{n+1})$ uniformly by setting $P_{n+1} \cap A_i$ to be:
- $E_\omega(M_i)$ (Proposition 2.8) if $A_i \cong \omega$;
- $E_{-\omega}(M_i)$ (dual of Proposition 2.8) if $A_i \cong -\omega$;
- $E(M_i)$ (Theorem 2) if $A_i \cong \zeta$;
- $\emptyset$ if $A_i$ is finite.

For (1): any interval of order type $\omega$ or $-\omega$ lies inside a single $\approx$-class $A_j$, which is therefore infinite, hence of order type $\omega$, $-\omega$, or $\zeta$. Thus $P_{n+1} \cap A_j$ is not definable in $M_j$ (by Proposition 2.8, its dual, or Theorem 2), so by Proposition 1.6, $P_{n+1}$ is not definable in $M$.

For (2): given $k \in \mathbb{N}$, let $m := f_{\mathrm{comp}}(k, n + 1)$ and $g(k) := \max(k, 4, g_2^\omega(k), g_2^{-\omega}(k), g_2^\zeta(k))$, where $(g_1^\zeta, g_2^\zeta)$ are the recursive functions of Theorem 2. Set $g_2^{\mathrm{gen}}(k) := m + g(k) + 3$. For every $i \in I$, $T^{g(k)}(M_i)$ determines the order-type category of $A_i$ (depth $2 < g(k)$) and hence $T^k(M'_i)$ via $g_1^\omega$, $g_1^{-\omega}$, $g_1^\zeta$, or substituting $P_{n+1} = \bot$. Thus, letting $\tau_1, \dots, \tau_r$ list $H_{g(k)}(\Delta)$ and $\tau'_1, \dots, \tau'_p$ list $H_k(\Delta')$, each predicate $Q'_j = \{i \in I : T^k(M'_i) = \tau'_j\}$ is a computable quantifier-free Boolean combination of $Q_\ell = \{i \in I : T^{g(k)}(M_i) = \tau_\ell\}$.

For each $\tau_\ell \in H_{g(k)}(\Delta)$, let $\tau_\ell^{[x]_\approx}$ be obtained from $\tau_\ell$ by guarding every first-order quantifier $Q z$ with $\varepsilon(x, z)$ (leaving second-order quantifiers unguarded). By induction on $d = \mathrm{qd}(\psi)$, $\mathrm{qd}(\psi^{[x]_\approx}) \le d + 3$ (base $0 \le 3$; step $1 + \max(3, d - 1 + 3) = d + 3$), so $\mathrm{qd}(\tau_\ell^{[x]_\approx}) \le g(k) + 3$, and $M \models \tau_\ell^{[x]_\approx} \iff T^{g(k)}(M_{[x]_\approx}) = \tau_\ell$. Given any sentence $\sigma$ of depth $\le m$ over $(I, <^I, Q'_1, \dots, Q'_p)$, replace each $Q'_j$ by its Boolean combination of $Q_\ell$'s, replace $x <^I y$ by $x < y \wedge \neg\varepsilon(x, y)$ (depth $3$), replace $x =^I y$ by $\varepsilon(x, y)$ (depth $3$), replace $Q_\ell(x)$ by $\tau_\ell^{[x]_\approx}$ (depth $\le g(k) + 3$), and guard each second-order quantifier $Q X$ by $\mathrm{Sat}(X) \equiv \forall u \forall v\,(\varepsilon(u, v) \to (u \in X \leftrightarrow v \in X))$ (depth $5$). By induction on $\mathrm{qd}(\sigma)$ (using $g(k) + 3 \ge 7 > 5$), the resulting $\Delta$-sentence $\widehat{\sigma}$ holds in $M$ iff $(I, <^I, Q'_1, \dots, Q'_p) \models \sigma$, and has quantifier depth at most $m + g(k) + 3 = g_2^{\mathrm{gen}}(k)$. Thus $T^{g_2^{\mathrm{gen}}(k)}(M)$ computes $T^m(I, <^I, Q'_1, \dots, Q'_p)$, and Theorem 4.3 computes $T^k(M')$.

Finally, every infinite scattered linear ordering $(A, <)$ contains an interval of order type $\omega$ or $-\omega$ (otherwise no $\approx$-class could be $\zeta$ either, so every $\approx$-class would be finite; since $A$ is infinite, $|M/_\approx| \ge 2$, and no two classes $i <^I j$ can be consecutive because then $A_i \cup A_j$ would be finite, collapsing $i = j$; hence choosing one element per class embeds the dense order $M/_\approx$ into $(A, <)$, contradicting scatteredness). Hence Corollary 4.2 also holds uniformly. $\square$
