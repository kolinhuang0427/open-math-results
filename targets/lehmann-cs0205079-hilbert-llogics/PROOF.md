# Complete Resolution of Lehmann's Hilbert-Space Presentability Problem for L-Logics

We settle the Open Question of Lehmann (`arXiv:cs/0205079v2`, `L1038–1042`) in full:

1. **Theorem 1 (Negative answer in general, even for countable $\mathcal{L}$).** There exists an L-logic $\mathcal{C} : 2^{\mathbb{N}} \to 2^{\mathbb{N}}$ (satisfying Inclusion, Idempotence, Cumulativity, and Loop) that is **not** presentable by any Hilbert space $\mathcal{H}$ (real or complex, separable or non-separable), even if distinct propositions are allowed to share the same closed subspace. In particular, the four properties do **not** characterize Hilbert-space-presentable consequence operations. *(We also give a 4-line uncountable monotonic witness on $\mathcal{L} = \omega_1$ requiring no Axiom of Choice.)*
2. **Theorem 2 (Positive answer for every finite $\mathcal{L}$).** Every L-logic $\mathcal{C} : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ on a **finite** non-empty language $\mathcal{L}$ **is** presentable by a finite-dimensional real (or complex) Hilbert space $\mathbb{R}^{m + |\mathcal{L}|}$ (resp. $\mathbb{C}^{m + |\mathcal{L}|}$) via an injective assignment of distinct closed subspaces spanned by $\{0, 1\}$-vectors. Consequently, **no** axiom depending only on finitely many propositions separates Hilbert-space consequence operations from L-logics.

*(Note: in Theorem 1, the separating property is a concrete order-theoretic condition satisfied by every Hilbert-space-presentable operation: the strict partial order $<^+$ of Lemma `le:<+` cannot contain a chain of order type $\omega_1$, because $T < S$ forces a strict inequality between the real distances $d(h, T^*)$ and $d(h, S^*)$ in $[0, \|h\|] \subseteq \mathbb{R}$.)*

---

## Proof of Theorem 1 (Countable $\mathcal{L} = \mathbb{N}$ Not Hilbert-Space Presentable)

Write $X \subseteq^* Y$ to mean that $X \setminus Y$ is finite.

### Step 1: Constructing a strictly $\subseteq^*$-increasing $\omega_1$-tower in $\mathcal{P}(\mathbb{N})$

By transfinite recursion over $\alpha < \omega_1$ (the first uncountable ordinal), we construct nonempty, co-infinite subsets $B_\alpha \subseteq \mathbb{N}$ together with elements $x_\alpha \in \mathbb{N}$ such that for all $\alpha < \beta < \omega_1$:
1. $B_\alpha \subseteq^* B_\beta$ ($B_\alpha \setminus B_\beta$ is finite);
2. $|B_\beta \setminus B_\alpha| = \infty$;
3. $x_\alpha \in B_\alpha \setminus B_{\alpha+1}$ (so $B_\alpha \not\subseteq B_{\alpha+1}$).

- **Base case ($\alpha = 0$):** Set $B_0 := \{0\}$. It is nonempty and co-infinite.
- **Successor step ($\alpha \mapsto \alpha + 1$):** By induction hypothesis, $B_\alpha$ is nonempty and $\mathbb{N} \setminus B_\alpha$ is infinite. Let $x_\alpha := \min(B_\alpha) \in B_\alpha$. Enumerate $\mathbb{N} \setminus B_\alpha$ in strictly increasing order as $y_0 < y_1 < y_2 < \cdots$, and let $X_\alpha := \{y_{2k} : k \in \mathbb{N}\}$ and $Y_\alpha := \{y_{2k+1} : k \in \mathbb{N}\}$ (both infinite and disjoint). Set
  $$
  B_{\alpha+1} := (B_\alpha \setminus \{x_\alpha\}) \cup X_\alpha.
  $$
  Then $B_{\alpha+1}$ is nonempty (since $X_\alpha \neq \emptyset$) and co-infinite (since $Y_\alpha \subseteq \mathbb{N} \setminus B_{\alpha+1}$ is infinite). We have $B_\alpha \setminus B_{ \alpha+1} = \{x_\alpha\}$ (giving (1) and (3) for $\alpha$) and $B_{\alpha+1} \setminus B_\alpha = X_\alpha$ (giving (2) for $(\alpha, \alpha+1)$). For any $\gamma < \alpha$, by the induction hypothesis $B_\gamma \setminus B_\alpha$ is finite, so:
  - $B_\gamma \setminus B_{\alpha+1} \subseteq (B_\gamma \setminus B_\alpha) \cup \{x_\alpha\}$ is finite (preserving (1));
  - $B_{\alpha+1} \setminus B_\gamma \supseteq X_\alpha \setminus (B_\gamma \setminus B_\alpha)$ is infinite (preserving (2)).
- **Limit step (limit ordinal $\lambda < \omega_1$):** Since $\lambda$ is countable and nonempty, fix a bijection $n \mapsto \alpha_n$ from $\mathbb{N}$ onto $\lambda$. For each $k \in \mathbb{N}$, set $\beta_k := \max\{\alpha_0, \dots, \alpha_k\} < \lambda$. By the induction hypothesis, each $B_{\alpha_j} \setminus B_{\beta_k}$ ($0 \le j \le k$) is finite, so $F_k := \bigl(\bigcup_{j=0}^k B_{\alpha_j}\bigr) \setminus B_{\beta_k}$ is finite. Because $\mathbb{N} \setminus B_{\beta_k}$ is infinite, $\mathbb{N} \setminus \bigcup_{j=0}^k B_{\alpha_j} = (\mathbb{N} \setminus B_{\beta_k}) \setminus F_k$ is infinite. Thus we may recursively define
  $$
  z_k := \min\Bigl(\mathbb{N} \setminus \Bigl(\bigcup_{j=0}^k B_{\alpha_j} \cup \{z_0, \dots, z_{k-1}\}\Bigr)\Bigr) \qquad (k \in \mathbb{N}),
  $$
  which are pairwise distinct, and set
  $$
  B_\lambda := \Bigl(\bigcup_{n=0}^{\infty} B_{\alpha_n}\Bigr) \setminus \{z_k : k \in \mathbb{N}\}.
  $$
  For any $\alpha < \lambda$, choose $m \in \mathbb{N}$ with $\alpha = \alpha_m$. For every $k \ge m$, $z_k \notin \bigcup_{j=0}^k B_{\alpha_j} \supseteq B_{\alpha_m}$, so $B_\alpha \setminus B_\lambda \subseteq \{z_0, \dots, z_{m-1}\}$ is finite, proving (1). Moreover, since $\lambda$ is a limit ordinal, $\alpha + 1 < \lambda$, so $B_{\alpha+1} \setminus B_\lambda$ is finite while $B_{\alpha+1} \setminus B_\alpha$ is infinite (by IH); hence $B_\lambda \setminus B_\alpha \supseteq (B_{\alpha+1} \setminus B_\alpha) \setminus (B_{\alpha+1} \setminus B_\lambda)$ is infinite, proving (2). Finally, $B_\lambda$ is nonempty (since $B_\lambda \setminus B_0$ is infinite) and co-infinite (since $\{z_k : k \in \mathbb{N}\} \subseteq \mathbb{N} \setminus B_\lambda$ is infinite).

*(Note: in this construction, $B_\alpha \neq B_\beta$ for all $\alpha < \beta < \omega_1$, and indeed $B_\beta \not\subseteq B_\alpha$.)*

### Step 2: Defining the L-logic $\mathcal{C} : 2^{\mathbb{N}} \to 2^{\mathbb{N}}$

Set $B_{\omega_1} := \mathbb{N}$. For every $A \subseteq \mathbb{N}$, define
$$
\mathrm{rk}(A) := \min\{\alpha \le \omega_1 : A \subseteq B_\alpha\}
\qquad\text{and}\qquad
\mathcal{C}(A) := B_{\mathrm{rk}(A)}.
$$
(Well-defined since $A \subseteq \mathbb{N} = B_{\omega_1}$ and $\omega_1 + 1$ is well-ordered.)

- **Inclusion:** $A \subseteq B_{\mathrm{rk}(A)} = \mathcal{C}(A)$ directly by definition.
- **Loop:** Suppose $A_i \subseteq \mathcal{C}(A_{i+1 \bmod n}) = B_{\mathrm{rk}(A_{i+1 \bmod n})}$ for all $0 \le i < n$. By minimality of $\mathrm{rk}(A_i)$, we have $\mathrm{rk}(A_i) \le \mathrm{rk}(A_{i+1 \bmod n})$ for every $i$. Chaining these around the cycle yields $\mathrm{rk}(A_0) = \mathrm{rk}(A_1) = \dots = \mathrm{rk}(A_{n-1})$, and therefore $\mathcal{C}(A_0) = \mathcal{C}(A_1)$.
- **Idempotence and Cumulativity:** For every $\alpha < \omega_1$ and every $\gamma < \alpha$, condition (2) gives $|B_\alpha \setminus B_\gamma| = \infty$, so $B_\alpha \not\subseteq B_\gamma$. Hence $\mathrm{rk}(B_\alpha) = \alpha$ and $\mathcal{C}(B_\alpha) = B_\alpha$ (and trivially $\mathcal{C}(\mathbb{N}) = \mathbb{N}$). Thus $\mathcal{C}(\mathcal{C}(A)) = \mathcal{C}(B_{\mathrm{rk}(A)}) = B_{\mathrm{rk}(A)} = \mathcal{C}(A)$. If $A \subseteq B \subseteq \mathcal{C}(A) = B_{\mathrm{rk}(A)}$, then $\mathrm{rk}(A) \le \mathrm{rk}(B) \le \mathrm{rk}(A)$ (if $B \subseteq B_\gamma$ then $A \subseteq B_\gamma$), so $\mathcal{C}(B) = \mathcal{C}(A)$.

Thus $\mathcal{C}$ is an L-logic (and satisfies all four properties in `the:QL`).

### Step 3: Impossibility of Hilbert-Space Presentation

Suppose for contradiction that there exist a (real or complex) Hilbert space $\mathcal{H}$, a vector $h \in \mathcal{H}$, and closed subspaces $\{a_n : n \in \mathbb{N}\}$ of $\mathcal{H}$ such that for all $A \subseteq \mathbb{N}$ and $m \in \mathbb{N}$,
$$
m \in \mathcal{C}(A) \iff A_p^*(h) \in a_m, \qquad A^* := \bigcap_{n \in A} a_n.
$$
For each $\alpha < \omega_1$, let $S_\alpha := B_\alpha^*$, $v_\alpha := (S_\alpha)_p(h) \in S_\alpha$, and $d_\alpha := d(h, S_\alpha) = \|h - v_\alpha\| \in [0, \|h\|] \subseteq \mathbb{R}$.

For any $\alpha < \beta < \omega_1$, define $A_{\alpha, \beta} := B_\alpha \cap B_\beta$.
1. **$\mathcal{C}(A_{\alpha, \beta}) = B_\alpha$:** Clearly $A_{\alpha, \beta} \subseteq B_\alpha$, so $\mathrm{rk}(A_{\alpha, \beta}) \le \alpha$. For any $\gamma < \alpha$, note that $B_\alpha \setminus A_{\alpha, \beta} = B_\alpha \setminus B_\beta$ is finite (by (1)), whereas $B_\alpha \setminus B_\gamma$ is infinite (by (2)). Therefore $A_{\alpha, \beta} \setminus B_\gamma \supseteq (B_\alpha \setminus B_\gamma) \setminus (B_\alpha \setminus B_\beta)$ is infinite, so $A_{\alpha, \beta} \not\subseteq B_\gamma$. Hence $\mathrm{rk}(A_{\alpha, \beta}) = \alpha$ and $\mathcal{C}(A_{\alpha, \beta}) = B_\alpha$.
2. **$d_\alpha = d(h, A_{\alpha, \beta}^*) \le d_\beta$:** Because $\mathcal{C}(A_{\alpha, \beta}) = B_\alpha$, for every $m \in B_\alpha$ we have $(A_{\alpha, \beta})_p^*(h) \in a_m$, so $(A_{\alpha, \beta})_p^*(h) \in S_\alpha$. Since $A_{\alpha, \beta} \subseteq B_\alpha$, we have $S_\alpha \subseteq A_{\alpha, \beta}^*$; thus $(A_{\alpha, \beta})_p^*(h)$ is the closest point to $h$ in $S_\alpha$ as well, i.e., $v_\alpha = (A_{\alpha, \beta})_p^*(h)$ and $d_\alpha = d(h, A_{\alpha, \beta}^*)$. Since $A_{\alpha, \beta} \subseteq B_\beta$, we have $S_\beta \subseteq A_{\alpha, \beta}^*$, so $d_\alpha = d(h, A_{\alpha, \beta}^*) \le d(h, S_\beta) = d_\beta$.
3. **Strict inequality $d_\alpha < d_{\alpha+1}$:** Take $\beta = \alpha + 1$. We already have $d_\alpha \le d_{\alpha+1}$. Suppose for contradiction that $d_\alpha = d_{\alpha+1}$. Then $v_{\alpha+1} \in S_{\alpha+1} \subseteq A_{\alpha, \alpha+1}^*$ satisfies $\|h - v_{\alpha+1}\| = d_{\alpha+1} = d_\alpha = d(h, A_{\alpha, \alpha+1}^*)$. By uniqueness of the closest point in a closed subspace of a Hilbert space (from the parallelogram law, valid in both real and complex Hilbert spaces), $v_{\alpha+1} = (A_{\alpha, \alpha+1})_p^*(h) = v_\alpha$. Since $x_\alpha \in B_\alpha = \mathcal{C}(B_\alpha)$, we have $v_{\alpha+1} = v_\alpha \in a_{x_\alpha}$, hence $x_\alpha \in \mathcal{C}(B_{\alpha+1}) = B_{\alpha+1}$, contradicting property (3) ($x_\alpha \notin B_{\alpha+1}$)!

Therefore, for every $\alpha < \omega_1$, $d_\alpha < d_{\alpha+1}$ in $\mathbb{R}$. Choose a rational number $q_\alpha \in \mathbb{Q}$ such that $d_\alpha < q_\alpha < d_{\alpha+1}$. For any $\alpha < \beta < \omega_1$, we have $\alpha + 1 \le \beta$, so by (2) above,
$$
q_\alpha < d_{\alpha+1} \le d_\beta < q_\beta.
$$
Thus $\alpha \mapsto q_\alpha$ is a strictly increasing (hence injective) map from the uncountable ordinal $\omega_1$ into the countable set $\mathbb{Q}$, a contradiction. $\square$

### Corollary (Choice-Free Uncountable Witness)

Taking $\mathcal{L} = \omega_1$ and defining $\mathcal{C}(A) := \{\beta \in \omega_1 : \beta \ge \min(A)\}$ for $A \neq \emptyset$ and $\mathcal{C}(\emptyset) := \emptyset$ gives an L-logic (in fact, a Tarski-monotonic consequence operation) requiring no Axiom of Choice. In any Hilbert-space presentation, for $\alpha < \beta < \omega_1$ we have $\beta \in \mathcal{C}(\{\alpha\})$, so $(a_\alpha)_p(h) \in a_\beta$ and $d(h, a_\beta) \le d(h, a_\alpha)$; equality would force $(a_\beta)_p(h) = (a_\alpha)_p(h) \in a_\alpha$ and hence $\alpha \in \mathcal{C}(\{\beta\})$, contradicting $\alpha < \beta$. Thus $\alpha \mapsto d(h, a_\alpha)$ is a strictly decreasing map from $\omega_1$ into $[0, \|h\|] \subseteq \mathbb{R}$, impossible since $\mathbb{Q}$ is countable.

---

## Proof of Theorem 2 (Every Finite L-Logic Is Hilbert-Space Presentable)

Let $\mathcal{L}$ be a finite non-empty set and let $\mathcal{C} : 2^{\mathcal{L}} \to 2^{\mathcal{L}}$ be an L-logic (satisfying Inclusion and Loop, hence also Idempotence and Cumulativity). Let
$$
\mathcal{T}_{\mathrm{prop}} := \{\mathcal{C}(A) : A \subseteq \mathcal{L},\; \mathcal{C}(A) \neq \mathcal{L}\}
$$
be the finite set of all proper theories of $\mathcal{C}$, and write $m := |\mathcal{T}_{\mathrm{prop}}|$.

- **Case $m = 0$:** Then $\mathcal{C}(A) = \mathcal{L}$ for all $A \subseteq \mathcal{L}$. Take $\mathcal{H} := \mathbb{R}^{|\mathcal{L}|}$ (or $\mathbb{C}^{|\mathcal{L}|}$) with orthonormal basis $\{e_a : a \in \mathcal{L}\}$, $h := 0$, and $a^* := \mathrm{span}\{e_a\}$. Distinct propositions receive distinct 1D closed subspaces, and $A_p^*(0) = 0 \in b^*$ for all $A \subseteq \mathcal{L}$ and $b \in \mathcal{L}$.

- **Case $m \ge 1$:** By Lemma `le:<+` (`cs_0205079.src:L952–958`), the strict partial order $<^+$ is irreflexive and transitive on the finite set $\mathcal{T}_{\mathrm{prop}}$. Fix a linear extension $T_0, T_1, \dots, T_{m-1}$ of $(\mathcal{T}_{\mathrm{prop}}, <^+)$, so that
  $$
  T_i < T_j \implies i < j.
  $$
  Let $\mathcal{H} := \mathbb{R}^{m + |\mathcal{L}|}$ (or $\mathbb{C}^{m + |\mathcal{L}|}$) with standard orthonormal basis $\{u_0, \dots, u_{m-1}\} \cup \{e_a : a \in \mathcal{L}\}$. Define:
  $$
  v_i := \sum_{t=i}^{m-1} u_t \quad (0 \le i < m), \qquad
  h := v_0 = \sum_{t=0}^{m-1} u_t, \qquad
  a^* := \mathrm{span}\bigl(\{v_i : 0 \le i < m,\; a \in T_i\} \cup \{e_a\}\bigr) \quad (a \in \mathcal{L}).
  $$
  All subspaces are finite-dimensional, hence closed. Moreover:
  1. **Injectivity:** For distinct $a, b \in \mathcal{L}$, $e_a \in a^* \setminus b^*$, so $a^* \neq b^*$.
  2. **Basis property:** The family $\mathcal{B} := \{v_0, \dots, v_{m-1}\} \cup \{e_a : a \in \mathcal{L}\}$ is a basis of $\mathcal{H}$ (the vectors $v_i$ have upper-triangular coordinates with $1$'s on the diagonal in $\{u_0, \dots, u_{m-1}\}$, and $\{e_a\}$ are the remaining basis vectors).
  3. **Intersections:** For any $A \subseteq \mathcal{L}$, let $I(A) := \{i \in \{0, \dots, m - 1\} : A \subseteq T_i\}$, and let $S_A := \{e_a : a \in \mathcal{L}\}$ if $A = \emptyset$, $S_A := \{e_a\}$ if $A = \{a\}$, and $S_A := \emptyset$ if $|A| \ge 2$. By linear independence of $\mathcal{B}$, a vector $\sum_{i=0}^{m-1} c_i v_i + \sum_{a \in \mathcal{L}} d_a e_a$ belongs to $a^*$ iff $c_i = 0$ for all $i$ with $a \notin T_i$ and $d_b = 0$ for all $b \neq a$. Intersecting over all $a \in A$ yields
     $$
     A^* = \bigcap_{a \in A} a^* = \mathrm{span}\bigl(\{v_i : i \in I(A)\} \cup S_A\bigr).
     $$
  4. **Exact representation of $\mathcal{C}(A)$:** Fix any $A \subseteq \mathcal{L}$.
     - *Subcase $\mathcal{C}(A) = \mathcal{L}$:* We claim $I(A) = \emptyset$. Indeed, if $A \subseteq T_i$ for some $T_i \in \mathcal{T}_{\mathrm{prop}}$, then $\mathcal{L} = \mathcal{C}(A) \le T_i$, while $T_i \subseteq \mathcal{L} = \mathcal{C}(\mathcal{L})$ gives $T_i \le \mathcal{L}$; by Lemma `le:L<=` (2-Loop), $T_i = \mathcal{L}$, contradicting $T_i \in \mathcal{T}_{\mathrm{prop}}$. Hence $A^* = \mathrm{span}(S_A)$. Because $\langle h, e_a \rangle = 0$ for all $a \in \mathcal{L}$, we have $h \perp A^*$, so $A_p^*(h) = 0 \in b^*$ for every $b \in \mathcal{L}$, matching $\mathcal{C}(A) = \mathcal{L}$.
     - *Subcase $\mathcal{C}(A) = T_{i_0} \in \mathcal{T}_{\mathrm{prop}}$:* By Inclusion, $A \subseteq \mathcal{C}(A) = T_{i_0}$, so $i_0 \in I(A)$ and $v_{i_0} \in A^*$. For every $j \in I(A)$, we have $A \subseteq T_j$ and hence $T_{i_0} = \mathcal{C}(A) \le T_j$; thus either $j = i_0$ or $T_{i_0} < T_j$, so in both cases $j \ge i_0$. Now $h - v_{i_0} = \sum_{t=0}^{i_0 - 1} u_t$ is supported on $\{u_0, \dots, u_{i_0 - 1}\}$ (empty when $i_0 = 0$), which is disjoint from the support $\{u_j, \dots, u_{m-1}\}$ of every $v_j$ with $j \ge i_0$ and from every $e_a \in S_A$. Hence $h - v_{i_0} \perp A^*$. Since $v_{i_0} \in A^*$, orthogonal projection yields $A_p^*(h) = v_{i_0}$. Finally, by linear independence of $\mathcal{B}$, for every $b \in \mathcal{L}$,
       $$
       A_p^*(h) = v_{i_0} \in b^* = \mathrm{span}\bigl(\{v_i : b \in T_i\} \cup \{e_b\}\bigr) \iff b \in T_{i_0} = \mathcal{C}(A).
       $$
  *(Note that for $A = \emptyset$ in the second subcase, $I(\emptyset) = \{0, \dots, m - 1\}$, forcing $i_0 = 0$, $v_0 = h$, $\emptyset^* = \mathcal{H}$, and $\emptyset_p^*(h) = h = v_0$.)* $\square$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/lehmann-cs0205079-hilbert-llogics/verify.py
```
`verify.py` (zero imports, pure integer arithmetic, zero floats, zero `/`, `//`, `**`, `%`) checks:
1. Theorem 2 on `m = 0` (`C(A) = L`, `|L| = 3`);
2. Theorem 2 on 60 diverse finite L-logics on `|L| = 4` (with `m >= 1` and `C(∅) ≠ L`, including explicit instances violating Conditional Monotonicity, plus the `m = 0` case with `C(∅) = L` above), verifying L-logic axioms (Inclusion, Idempotence, Cumulativity, 2-Loop, 3-Loop), subspace injectivity (`a^* ≠ b^*`), exact orthogonality `⟨h - v, w⟩ = 0` on every generator `w` of `A^*`, and exact span membership via full rational RREF matching `C(A)` on all 16 subsets;
3. A concrete finite-prefix simulation of the successor construction of the $\omega_1$-tower (`B_0, B_1, B_2, B_3` on `[0..63]`), checking $x_\alpha \in B_\alpha \setminus B_{\alpha+1}$ and $B_\alpha \cap B_\beta \not\subseteq B_\gamma$ for $\gamma < \alpha < \beta$;
4. Explicit check of the `ℝ^4` Hilbert-space L-logic showing that Hilbert-space L-logics themselves violate Conditional Monotonicity (`d ∈ C(a, b) \ C(C(a), b)`), matching our proof remark.
