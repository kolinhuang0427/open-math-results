# `PSPACE`-Completeness of Expression Complexity for $\mathrm{HFL}^{1,1}$ (and All $k, m \ge 1$)

We close the remaining $k = 1, m \ge 1$ gap left open by `axelsson-0704.3931-hfl-expr-pspace` (which proved $\mathrm{HFL}^{k,m}$ expression complexity is in $\mathrm{PSPACE}$ for all fixed $k, m \ge 1$ and $\mathrm{PSPACE}$-complete for all fixed $k \ge 2, m \ge 1$) for the 19.5-year-old problem of Axelsson, Lange, and Somla, *The Complexity of Model Checking Higher-Order Fixpoint Logic*, *LMCS* **3**(2:7):1–33, 2007 (`arXiv:0704.3931`, `doi:10.2168/LMCS-3(2:7)2007`, `concl.tex:58–60`).

Specifically, we prove a linear-size reduction from $\mathrm{TQBF}$ showing that **already for $k = 1$ and $m = 1$** (and hence for **every** fixed $k, m \ge 1$), the expression complexity of $\mathrm{HFL}^{k,m}$ on the single-state, edge-free transition system $\mathcal{T}_0 = (\{s_0\}, \emptyset, L)$ with $L(s_0) = \{q\}$ is **`PSPACE`-complete**.

---

## 1. Main Theorem

**Theorem 1.** Let $\mathcal{T}_0 = (\{s_0\}, \emptyset, L)$ with $L(s_0) = \{q\}$ (so $\llbracket \Pr \rrbracket^{\mathcal{T}_0} = \{\emptyset, \{s_0\}\}$, identified with $\{0, 1\}$ under $0 \le 1$). For every fixed $k \ge 1$ and $m \ge 1$, deciding whether $\mathcal{T}_0, s_0 \models \varphi$ for a closed well-formed formula $\varphi \in \mathrm{HFL}^{k,m}$ (even using **only** the literal constructors $\{q, X, \neg, \lor, \lambda, \mu, \text{application}\}$ with $\neg$ restricted strictly to ground type $\Pr$, zero modalities $\langle a \rangle$, and zero $\nu$) is **`PSPACE`-hard** (hence **`PSPACE`-complete** together with Theorem 1 of `axelsson-0704.3931-hfl-expr-pspace`).

*(Note on `HFL` syntax: Following Definition 1 and Fig. `type-rules` of `arXiv:0704.3931`, `prelim.tex:12–118`, types include variances $v \in \{+, -, 0\}$, $\mathrm{ord}(\Pr^0 \to \Pr) = 1$, and $\mathrm{mar}(\Pr^0 \to \Pr) = 1$. Since $\mathrm{HFL}^{1,1} \subseteq \mathrm{HFL}^{k,m}$ for all $k, m \ge 1$, hardness for $(1, 1)$ implies hardness for all $k, m \ge 1$.)*

### Proof of Theorem 1 (Linear-Size Reduction from $\mathrm{TQBF}$)

Let $\Phi = Q_1 x_1 \, Q_2 x_2 \cdots Q_n x_n \, \psi(x_1, \dots, x_n)$ be a closed quantified Boolean formula, where $Q_i \in \{\exists, \forall\}$ and $\psi$ is a propositional formula over $\{x_1, \dots, x_n\}$ built from variables, $\neg$, and $\lor$ (with $\land$ abbreviated as $\alpha \land \beta := \neg(\neg \alpha \lor \neg \beta)$, matching `prelim.tex:42`).

Set the abbreviations $\top := q$ and $\bot := \neg q$ (so on $\mathcal{T}_0$, $\llbracket \top \rrbracket = 1$ and $\llbracket \bot \rrbracket = 0$), and define the single type
$$\tau_1 := \Pr^0 \to \Pr, \qquad \mathrm{ord}(\tau_1) = 1, \quad \mathrm{mar}(\tau_1) = 1.$$
Because the domain of $\Pr$ on $\mathcal{T}_0$ is $\{0, 1\}$, the semantic lattice $\llbracket \tau_1 \rrbracket^{\mathcal{T}_0}$ consists of **all four** functions $f : \{0, 1\} \to \{0, 1\}$, ordered pointwise ($f \sqsubseteq g \iff f(0) \le g(0) \land f(1) \le g(1)$), with least element $\bot_{\tau_1} = (0 \mapsto 0,\, 1 \mapsto 0)$.

Define the translation $T(\cdot)$ inductively from the matrix outward, choosing fresh fixpoint variables $F_1, \dots, F_n$ (distinct from $x_1, \dots, x_n$ and from one another):
- **Base case:** $T(\psi) := \psi$.
- **Existential step ($Q_i = \exists$):**
  $$T(\exists x_i.\, \theta) \;:=\; \Bigl(\mu(F_i : \tau_1).\, \lambda(x_i^0 : \Pr).\, \bigl((\neg x_i \land F_i\,\top) \lor T(\theta)\bigr)\Bigr)\;\bot.$$
- **Universal step ($Q_i = \forall$):**
  $$T(\forall x_i.\, \theta) \;:=\; \neg\Bigl(\mu(F_i : \tau_1).\, \lambda(x_i^0 : \Pr).\, \bigl((\neg x_i \land F_i\,\top) \lor \neg T(\theta)\bigr)\Bigr)\;\bot.$$

**1. Polynomial (linear) size:** Each quantifier adds a constant-size wrapper around a single copy of $T(\theta)$ (no duplication of $\theta$), so $|T(\Phi)| = O(n + |\psi|)$ and $T$ is computable in deterministic logarithmic space (hence polynomial time).

**2. Well-formedness in $\mathrm{HFL}^{1,1}$ (exact check against `Fig. type-rules` of `0704.3931`, `prelim.tex:53–118`):**
Let $\Gamma_i := x_1^0 : \Pr, \dots, x_i^0 : \Pr$ (and $\Gamma_0 = \emptyset$). Observe that every variable in $\Gamma_i$ has variance $0$, so $\Gamma_i^- = \Gamma_i$ (as $0^- = 0$). We prove by structural induction on subformulas $\theta$ of $\Phi$ (with free variables among $\{x_1, \dots, x_i\}$) that $\Gamma_i \vdash T(\theta) : \Pr$ using only types in $\{\Pr, \tau_1\}$ and applying $\neg$ solely to type $\Pr$:
- *Base case ($\theta = \psi$):* Every $x_j$ has variance $0 \in \{0, +\}$ in $\Gamma_n$ and $\Gamma_n^- = \Gamma_n$, so all $\mathrm{var}$, $\neg$, and $\lor$ rules derive $\Gamma_n \vdash \psi : \Pr$.
- *Inductive step:* Assume $\Gamma_i \vdash T(\theta) : \Pr$. Set $\Delta := \Gamma_{i-1}, F_i^+ : \tau_1, x_i^0 : \Pr$.
  - Since $\Gamma_{i-1}^- = \Gamma_{i-1}$, $(x_i^0)^- = x_i^0$, and $F_i$ does not occur free in $T(\theta)$, weakening from $\Gamma_i \vdash T(\theta) : \Pr$ yields both $\Delta \vdash T(\theta) : \Pr$ and $\Delta^- \vdash T(\theta) : \Pr$ (where $\Delta^- = \Gamma_{i-1}, F_i^- : \tau_1, x_i^0 : \Pr$). Hence $\Delta \vdash \neg T(\theta) : \Pr$ also holds.
  - For $F_i\,\top$: in $\Delta$, $F_i$ has variance $+$, so $\Delta \vdash F_i : \Pr^0 \to \Pr$. Since $\top = q$ is closed, both $\Delta \vdash \top : \Pr$ and $\Delta^- \vdash \top : \Pr$ hold. By the $(0\text{-app})$ rule, $\Delta \vdash F_i\,\top : \Pr$.
  - For $\neg x_i$: since $\Delta^-$ gives $x_i$ variance $0 \in \{0, +\}$, we have $\Delta^- \vdash x_i : \Pr$, and hence $\Delta \vdash \neg x_i : \Pr$.
  - For $\neg x_i \land F_i\,\top := \neg(\neg(\neg x_i) \lor \neg(F_i\,\top))$: to derive this under $\Delta$, the $(\neg)$ and $(\lor)$ rules require $\Delta^- \vdash \neg(\neg x_i) : \Pr$ and $\Delta^- \vdash \neg(F_i\,\top) : \Pr$. Since $(\Delta^-)^- = \Delta$, the $(\neg)$ rule reduces these exactly to $\Delta \vdash \neg x_i : \Pr$ and $\Delta \vdash F_i\,\top : \Pr$, both already proved above.
  - Applying the $(\lor)$ rule gives $\Delta \vdash (\neg x_i \land F_i\,\top) \lor T(\theta) : \Pr$ (and similarly with $\neg T(\theta)$).
  - Applying the $(\lambda)$ rule yields $\Gamma_{i-1}, F_i^+ : \tau_1 \vdash \lambda(x_i^0 : \Pr).\, (\cdots) : \tau_1$.
  - Applying the $(\mu)$ rule yields $\Gamma_{i-1} \vdash \mu(F_i : \tau_1).\, \lambda(x_i^0 : \Pr).\, (\cdots) : \tau_1$.
  - Applying the $(0\text{-app})$ rule to the closed formula $\bot = \neg q$ (valid in both $\Gamma_{i-1}$ and $\Gamma_{i-1}^- = \Gamma_{i-1}$) yields $\Gamma_{i-1} \vdash T(Q_i x_i.\, \theta) : \Pr$ (using one more ground $\neg$ when $Q_i = \forall$).

For $i = 0$, $\emptyset \vdash T(\Phi) : \Pr$, with every type in $\{\Pr, \tau_1\}$, so $T(\Phi) \in \mathrm{HFL}^{1,1}$.

*(Note: Every occurrence of $\neg$ is applied strictly to ground type $\Pr$, so $T(\Phi)$ is identically valid under both `0704.3931`'s literal rules and the corrected variance-flipping negation rule noted in `axelsson-0704.3931-hfl-expr-pspace`.)*

**3. Semantic correctness:** We prove by structural induction that for every subformula $\theta$ with free variables among $\{x_1, \dots, x_i\}$ and every environment $\eta : \{x_1, \dots, x_i\} \to \{0, 1\}$,
$$\llbracket T(\theta) \rrbracket^{\mathcal{T}_0}_\eta = 1 \iff \theta \text{ evaluates to true under } \eta.$$
- *Base case ($\theta = \psi$):* Immediate since $\llbracket \neg \alpha \rrbracket = 1 - \llbracket \alpha \rrbracket$ and $\llbracket \alpha \lor \beta \rrbracket = \max(\llbracket \alpha \rrbracket, \llbracket \beta \rrbracket)$ on $\{0, 1\}$.
- *Inductive step ($Q_i = \exists$):* Fix $\eta : \{x_1, \dots, x_{i-1}\} \to \{0, 1\}$, and write $b_u := \llbracket T(\theta) \rrbracket^{\mathcal{T}_0}_{\eta[x_i \mapsto u]} \in \{0, 1\}$ for $u \in \{0, 1\}$. The fixpoint functional $H : \llbracket \tau_1 \rrbracket^{\mathcal{T}_0} \to \llbracket \tau_1 \rrbracket^{\mathcal{T}_0}$ maps $f : \{0, 1\} \to \{0, 1\}$ to
  $$H(f)(1) = (0 \land f(1)) \lor b_1 = b_1, \qquad H(f)(0) = (1 \land f(1)) \lor b_0 = f(1) \lor b_0.$$
  Clearly $H$ is monotone on $\llbracket \tau_1 \rrbracket^{\mathcal{T}_0}$. Computing the Kleene ascending chain from $f_0 = \bot_{\tau_1} = (0 \mapsto 0, 1 \mapsto 0)$:
  - $f_1 = H(f_0) = (0 \mapsto b_0,\; 1 \mapsto b_1)$;
  - $f_2 = H(f_1) = (0 \mapsto b_1 \lor b_0,\; 1 \mapsto b_1)$;
  - $f_3 = H(f_2) = (0 \mapsto b_1 \lor b_0,\; 1 \mapsto b_1) = f_2$.
  Thus $\mathrm{lfp}(H) = f_2$, and evaluating at $\llbracket \bot \rrbracket = 0$ yields $\mathrm{lfp}(H)(0) = b_0 \lor b_1$. By the induction hypothesis, $b_0 \lor b_1 = 1$ iff $\exists x_i.\, \theta$ holds under $\eta$.
- *Inductive step ($Q_i = \forall$):* Replacing $T(\theta)$ by $\neg T(\theta)$ replaces $b_u$ by $1 - b_u$, so the outer $\neg$ yields $1 - ((1 - b_0) \lor (1 - b_1)) = b_0 \land b_1$, which equals $1$ iff $\forall x_i.\, \theta$ holds under $\eta$.

At $i = 0$, $\mathcal{T}_0, s_0 \models T(\Phi) \iff \llbracket T(\Phi) \rrbracket^{\mathcal{T}_0}_\emptyset = 1 \iff \Phi$ is true. $\square$

---

## 2. Bonus Corollary: `PSPACE`-Completeness Without Neutral Variance `0` (`HFL^{1,2}`)

**Corollary 1.** If neutral variance $0$ is disallowed (restricting variances strictly to $\{+, -\}$), the expression complexity of $\mathrm{HFL}^{1,2}$ (using primitive monotone $\land$ and greatest fixpoint $\nu$, with $\neg$ applied strictly to $\Pr$) is still **`PSPACE`-complete** on the same 1-state transition system $\mathcal{T}_0 = (\{s_0\}, \emptyset, \{q \mapsto \{s_0\}\})$.

*Proof.* Given a $\mathrm{TQBF}$ instance $\Phi = Q_1 x_1 \cdots Q_n x_n \, \psi$, assume $\psi$ is in negation normal form (using $\land, \lor$, literals $x_i, \neg x_i$). Replace every positive occurrence of $x_i$ by $x_i^+$ and every negative occurrence $\neg x_i$ by $\neg y_i^-$ (where $x_i, y_i$ are distinct variables with variances $+, -$ respectively). Let $\tau_2 := \Pr^+ \to \Pr^- \to \Pr$ ($\mathrm{ord}(\tau_2) = 1$, $\mathrm{mar}(\tau_2) = 2$), and translate outward:
- $T'(\exists x_i.\, \theta) := \bigl(\mu(G_i : \tau_2).\, \lambda(x_i^+ : \Pr).\, \lambda(y_i^- : \Pr).\, (T'(\theta) \lor G_i\,\top\,\top)\bigr)\,\bot\,\bot$.
- $T'(\forall x_i.\, \theta) := \bigl(\nu(G_i : \tau_2).\, \lambda(x_i^+ : \Pr).\, \lambda(y_i^- : \Pr).\, (T'(\theta) \land G_i\,\bot\,\bot)\bigr)\,\top\,\top$.

Every variable keeps variance $+$ (for $x_i, G_i$) or $-$ (for $y_i$; inside $\neg y_i$, $y_i^-$ flips to $y_i^+$), and the closed arguments $\top, \bot$ typecheck under both $\Delta$ and $\Delta^-$. Writing $b_{u,v} := \llbracket T'(\theta) \rrbracket_{\eta[x_i \mapsto u, y_i \mapsto v]}$, note that by structural induction on $\theta$, $b_{u,v}$ is monotone in $u$ and antitone in $v$ (and monotone in all outer $x_j^+$, antitone in all outer $y_j^-$). Moreover, for any Boolean value $c \in \{0, 1\}$, setting $x_i = y_i = c$ assigns positive literal $x_i \mapsto c$ and negative literal $\neg y_i \mapsto 1 - c$, matching $\theta$ under $\eta[x_i \mapsto c]$. For $T'(\exists)$, the functional $H(f)(u, v) = b_{u,v} \lor f(1, 1)$ is monotone in $u$, antitone in $v$, and monotone in $f$ (as $f(1, 1)$ is constant in $(u, v)$). Starting from $f_0 \equiv 0$, $f_1(u, v) = b_{u,v}$ and $f_2(u, v) = b_{u,v} \lor b_{1,1} = f_3(u, v)$; evaluating at $(0, 0)$ gives $b_{0,0} \lor b_{1,1} = \exists x_i.\, \theta$. Dually, for $T'(\forall)$, $H'(f)(u, v) = b_{u,v} \land f(0, 0)$ starts from $f_0 \equiv 1$ and stabilizes at $f_2(u, v) = b_{u,v} \land b_{0,0}$; evaluating at $(1, 1)$ gives $b_{1,1} \land b_{0,0} = \forall x_i.\, \theta$. $\square$

*(Remark: The variance-free monotone/antitone case $(k=1, m=1, v \in \{+, -\})$ is not claimed here.)*

---

## 3. Verification Summary

The pure-stdlib, zero-float, zero-division, AST-audited script [`verify.py`](verify.py) implements:
1. An exact literal type-checker for `Fig. type-rules` of `arXiv:0704.3931` (`prelim.tex:53–118`), enforcing `ord ≤ k`, `mar ≤ m`, allowed variances, and strictly ground-type negation (`¬` on `Pr` only).
2. An exact lattice semantics evaluator on $\mathcal{T}_0$ verifying monotonicity at every Kleene fixpoint step (checking $|\llbracket \Pr^0 \to \Pr \rrbracket^{\mathcal{T}_0}| = 4$, $|\llbracket \Pr^+ \to \Pr \rrbracket^{\mathcal{T}_0}| = 3$, $|\llbracket \Pr^+ \to \Pr^- \to \Pr \rrbracket^{\mathcal{T}_0}| = 6$).
3. Exact agreement with brute-force `TQBF` evaluation across `10` formulas (up to `4` quantifier alternations, incl. parity `∀x_1 ∃x_2 ∀x_3 ∃x_4. (x_1 = x_3 ∧ x_2 = x_4)`) for `HFL^{1,1}` (`HFL11_TQBF=10`) and `9` formulas (incl. `4`-alternation `∃x_1 ∀x_2 ∃x_3 ∀x_4`) for bonus `HFL^{1,2}` with `{+, -}` only (`HFL12_PM_TQBF=9`).

*(Finite checks corroborate the general proof and do not substitute for it.)*
