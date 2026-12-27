# Proof: Unconditional Non-Modular Non-Compilability of Conditional Effects and Full Table 1 for Non-Modular $\mathsf{AC}^0$ State Translations

## 1. Setting and Exact Statements

We work in the propositional planning compilability framework of B. Nebel, *On the Compilability and Expressive Power of Propositional Planning Formalisms*, *Journal of Artificial Intelligence Research* **12** (2000), pp. 271–315 (§2.1, pp. 274–277; §3.2, p. 282).

A planning domain structure is $\Xi = \langle \Sigma, \mathbf{O} \rangle$ over a finite atom set $\Sigma$. Following Nebel (§2.1, pp. 273–274), write $\Sigma^{\pm} := \Sigma \cup \{\neg a : a \in \Sigma\}$ for the $2|\Sigma|$ non-constant literals, $\widehat{\Sigma} := \Sigma^{\pm} \cup \{\top, \bot\}$ for all literals including the truth constants $\top, \bot$, and $\overline{L} := \{\neg \ell : \ell \in L\}$ for pointwise negation on $L \subseteq \Sigma^{\pm}$ (with $\neg\neg a = a$). A set $L \subseteq \widehat{\Sigma}$ is *consistent* iff $\bot \notin L$ and $\{a, \neg a\} \not\subseteq L$ for every $a \in \Sigma$. A planning instance is $\langle \Xi, \mathbf{I}, \mathbf{G} \rangle$ with $\mathbf{I}, \mathbf{G} \subseteq \widehat{\Sigma}$ (in $\mathcal{S}_{\mathcal{C}}$, $\mathbf{I}$ is complete and consistent over $\Sigma$ and $\mathbf{G} \subseteq \Sigma$ is positive-only; in $\mathcal{S}_{\mathcal{BI}}$, $\mathbf{I}, \mathbf{G} \subseteq \widehat{\Sigma}$ may be arbitrary partial sets of literals, p. 277). Under Nebel's entailment semantics (p. 277), a plan $\Delta$ solves $\langle \Xi, \mathbf{I}, \mathbf{G} \rangle$ iff $Res(\mathbf{I}, \Delta) \not\models \bot$ and $Res(\mathbf{I}, \Delta) \models \mathbf{G}$; for any consistent $S \subseteq \widehat{\Sigma}$ and any $G \subseteq \widehat{\Sigma}$,
$$S \models G \iff G \text{ is consistent (i.e., } \bot \notin G \text{ and no } \{a, \neg a\} \subseteq G\text{)} \;\wedge\; (G \setminus \{\top\}) \subseteq S.$$
*(Notation map: we write $R(S, o)$ / $Res(\mathbf{I}, \Delta)$ for Nebel's transition and plan-result functions, and $\Rightarrow$ for conditional effects, matching pp. 275–277.)*

A **possibly non-modular, possibly non-uniform/uncomputable compilation scheme** preserving plan size linearly ($\preceq^c$) from formalism $\mathcal{X}$ to formalism $\mathcal{Y}$ is a tuple $\mathbf{f} = \langle f_\xi, f_i, f_g, t_i, t_g \rangle$ for which there exist fixed integer constants $K, c_1, c_2 \ge 1$ such that:
1. $f_\xi$ maps each $\mathcal{X}$-domain $\Xi = \langle \Sigma, \mathbf{O} \rangle$ to a $\mathcal{Y}$-domain $\Xi' = \langle \Sigma', \mathbf{O}' \rangle$ with $|f_\xi(\Xi)| \le (|\Xi| + 2)^K$ (and $|f_i(\Xi)|, |f_g(\Xi)| \le (|\Xi| + 2)^K$, with $f_i(\Xi), f_g(\Xi) \subseteq \widehat{\Sigma'}$);
2. $t_i(\Sigma, \mathbf{I})$ and $t_g(\Sigma, \mathbf{G})$ are arbitrary (not necessarily modular, not necessarily computable) functions depending only on $\Sigma$ and $\mathbf{I}$ (resp. $\mathbf{G}$), **not** on $\mathbf{O}$, such that $F(\Xi, \mathbf{I}, \mathbf{G}) := \langle f_\xi(\Xi), f_i(\Xi) \cup t_i(\Sigma, \mathbf{I}), f_g(\Xi) \cup t_g(\Sigma, \mathbf{G}) \rangle$ is a valid $\mathcal{Y}$-instance whenever $\langle \Xi, \mathbf{I}, \mathbf{G} \rangle$ is a valid $\mathcal{X}$-instance;
3. $\langle \Xi, \mathbf{I}, \mathbf{G} \rangle$ is solvable iff $F(\Xi, \mathbf{I}, \mathbf{G})$ is solvable; and
4. if $\langle \Xi, \mathbf{I}, \mathbf{G} \rangle$ has a plan of length $L$, then $F(\Xi, \mathbf{I}, \mathbf{G})$ has a plan of length at most $c_1 L + c_2$.

*(Note: Nebel's §3.2 additionally requires $t_i, t_g$ to be modular and polynomial-time computable; dropping both restrictions makes our impossibility result strictly stronger. Note also that restricting to $\mathcal{S}_{\mathcal{C}} \to \mathcal{S}_{\mathcal{BI}}$ avoids any non-transitivity pitfall from composing a modular scheme with nonempty $f_{i,1}(\Xi)$ into a non-modular $t_{i,2}$: since $\mathcal{S}_{\mathcal{C}}$ is a syntactic specialization of every formalism in the source family and every formalism in the target family is a syntactic specialization of $\mathcal{S}_{\mathcal{BI}}$, any non-modular scheme $\mathcal{X} \to \mathcal{Y}$ restricts directly to $\mathcal{S}_{\mathcal{C}} \to \mathcal{S}_{\mathcal{BI}}$.)*

---

**Theorem A (Unconditional Non-Modular Theorem 11 / Corollary 12).** *There is no (even non-modular, even uncomputable/non-uniform) compilation scheme $\mathbf{f} = \langle f_\xi, f_i, f_g, t_i, t_g \rangle$ from $\mathcal{S}_{\mathcal{C}}$ to $\mathcal{S}_{\mathcal{BI}}$ preserving plan size linearly. Consequently, for every*
$$\mathcal{X} \in \{\mathcal{S}_{\mathcal{C}}, \mathcal{S}_{\mathcal{LC}}, \mathcal{S}_{\mathcal{IC}}, \mathcal{S}_{\mathcal{LIC}}, \mathcal{S}_{\mathcal{BC}}, \mathcal{S}_{\mathcal{BIC}}\} \quad \text{and every} \quad \mathcal{Y} \in \{\mathcal{S}, \mathcal{S}_{\mathcal{L}}, \mathcal{S}_{\mathcal{I}}, \mathcal{S}_{\mathcal{LI}}, \mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BI}}\},$$
*$\mathcal{X}$ cannot be compiled to $\mathcal{Y}$ preserving plan size linearly without modularity (all $36$ separations of Nebel's Corollary 12).*

*(This unconditionally refutes Nebel's §7 p. 310 remark that "For the conditional effects, modularity or a similar condition seems to be crucial.")*

**Corollary B (Full Table 1 for Non-Modular $\mathsf{AC}^0$ State Translations).** *If $t_i, t_g$ are permitted to be arbitrary non-modular functions computable by polynomial-size constant-depth unbounded-fan-in Boolean circuits ($\mathsf{AC}^0$, hence also in $\mathsf{P}$), then every separation in Table 1 (p. 291) of Nebel (2000) holds verbatim (with Corollary 15 remaining conditional on $\Sigma_3^p \neq \Pi_3^p$, as in Nebel 2000).*

---

## 2. Proof of Theorem A

Assume for contradiction that a (possibly non-modular, possibly uncomputable) compilation scheme $\mathbf{f} = \langle f_\xi, f_i, f_g, t_i, t_g \rangle$ from $\mathcal{S}_{\mathcal{C}}$ to $\mathcal{S}_{\mathcal{BI}}$ preserves plan size linearly, with fixed integer constants $K, c_1, c_2 \ge 1$. Put $L_0 := c_1 + c_2$, so every solvable $\mathcal{S}_{\mathcal{C}}$-instance admitting a $1$-step plan compiles to a solvable $\mathcal{S}_{\mathcal{BI}}$-instance admitting a plan of length at most $L_0$.

### Step 1: Fixed Polynomial-Size Atom Pool $\Sigma'_0$ (Independent of $\mathbf{O}$)

For any finite atom set $\Sigma$ with standard $O(\log |\Sigma|)$-bit atom names (in particular, the concrete atom set $\Sigma$ constructed in Step 2), consider the trivial no-op $\mathcal{S}_{\mathcal{C}}$ domain $\Xi_0 := \langle \Sigma, \{\langle \emptyset, \emptyset \rangle\} \rangle$ (whose bit-length is $O(|\Sigma| \log |\Sigma|)$), compiled to $f_\xi(\Xi_0) = \langle \Sigma'_0, \mathbf{O}'_0 \rangle$. For every valid complete initial state $\mathbf{I}$ and every valid positive-atom goal $\mathbf{G} \subseteq \Sigma$, the compiled tuple $F(\Xi_0, \mathbf{I}, \mathbf{G})$ must be a valid $\mathcal{S}_{\mathcal{BI}}$-instance, which forces
$$t_i(\Sigma, \mathbf{I}) \subseteq \widehat{\Sigma'_0} \qquad \text{and} \qquad t_g(\Sigma, \mathbf{G}) \subseteq \widehat{\Sigma'_0}.$$
Since $|\Sigma'_0| \le |f_\xi(\Xi_0)| \le (|\Xi_0| + 2)^K$, there exists a fixed integer constant $a \ge 1$ (depending only on $\mathbf{f}$) such that for all sufficiently large $n$ and every standard-encoded atom set $\Sigma$ with $|\Sigma| \le 4n$,
$$m := |\Sigma'_0| \le n^a.$$
Crucially, $\Sigma'_0$, $t_i(\Sigma, \cdot)$, and $t_g(\Sigma, \cdot)$ depend only on $\Sigma$ and **never** on the operator set $\mathbf{O}$.

### Step 2: Block Truth-Table $\mathcal{S}_{\mathcal{C}}$ Domains $\Xi_f$

Let $k$ be a sufficiently large integer (thresholds fixed at the end of Step 4, depending only on $a, K, L_0$), and define
$$w := \lceil (a + 3) \log_2 k \rceil, \qquad n := k w.$$
Then $k \le n = \Theta(k \log k)$, $k = \Theta(n / \log n)$, and
$$k^{a+3} \le 2^w < 2 k^{a+3} \le 2 n^{a+3}, \qquad \text{so} \qquad 2^w = \omega(n^{a+2}).$$

Define the atom set
$$\Sigma := \{p_1, \bar{p}_1, \dots, p_n, \bar{p}_n,\; q_1, \bar{q}_1, \dots, q_k, \bar{q}_k,\; \mathrm{done}\},$$
of size $2n + 2k + 1 \le 4n$ (for $w \ge 2$). By Step 1, $m = |\Sigma'_0| \le n^a$ and $|(\Sigma'_0)^{\pm}| = 2m$ (with $\widehat{\Sigma'_0} = (\Sigma'_0)^{\pm} \cup \{\top, \bot\}$).

For each $x = (x^{(1)}, \dots, x^{(k)}) \in (\{0, 1\}^w)^k = \{0, 1\}^n$ and each $y \in \{0, 1\}^k$, define:
- the complete consistent initial state
  $$\mathbf{I}_x := \{p_i : x_i = 1\} \cup \{\neg p_i : x_i = 0\} \cup \{\bar{p}_i : x_i = 0\} \cup \{\neg \bar{p}_i : x_i = 1\} \cup \{\neg q_t, \neg \bar{q}_t : t \in [k]\} \cup \{\neg \mathrm{done}\};$$
- the positive-atom-only goal
  $$\mathbf{G}_y := \{q_t : y_t = 1\} \cup \{\bar{q}_t : y_t = 0\} \cup \{\mathrm{done}\}.$$

For any $k$-tuple of Boolean functions $f = (f_1, \dots, f_k)$ with $f_t : \{0, 1\}^w \to \{0, 1\}$, set $h_f(x) := (f_1(x^{(1)}), \dots, f_k(x^{(k)})) \in \{0, 1\}^k$, and define the single-operator $\mathcal{S}_{\mathcal{C}}$ domain $\Xi_f := \langle \Sigma, \{o_f\} \rangle$, where $o_f$ has empty precondition $\emptyset$ and purely positive conditional effects (in Nebel's set-of-atoms syntax, §2.2):
- $\emptyset \Rightarrow \{\mathrm{done}\}$, and
- for each $t \in [k]$ and each $u \in \{0, 1\}^w$,
  $$\{\mathrm{pos}(t, j, u_j) : j \in [w]\} \Rightarrow \begin{cases} \{q_t\} & \text{if } f_t(u) = 1, \\ \{\bar{q}_t\} & \text{if } f_t(u) = 0, \end{cases}$$
  where $\mathrm{pos}(t, j, 1) := p_{(t-1)w + j}$ and $\mathrm{pos}(t, j, 0) := \bar{p}_{(t-1)w + j}$.

All preconditions, effect conditions, effect heads, and goals are strictly positive atoms (zero Boolean connectives), and every $\mathbf{I}_x$ is complete and consistent over $\Sigma$; thus $\langle \Xi_f, \mathbf{I}_x, \mathbf{G}_y \rangle$ is a valid $\mathcal{S}_{\mathcal{C}}$-instance. We verify:
1. No $0$-step plan solves $\langle \Xi_f, \mathbf{I}_x, \mathbf{G}_y \rangle$ because $\neg \mathrm{done} \in \mathbf{I}_x$ and $\mathrm{done} \in \mathbf{G}_y$.
2. For each $x \in \{0, 1\}^n$ and each $t \in [k]$, exactly one condition $u = x^{(t)} \in \{0, 1\}^w$ holds in $\mathbf{I}_x$, adding $q_t$ (if $f_t(x^{(t)}) = 1$) or $\bar{q}_t$ (if $f_t(x^{(t)}) = 0$), along with $\mathrm{done}$. There are no conflicting effects, and since $o_f$ leaves all $p_i, \bar{p}_i$ untouched, $o_f$ is idempotent: $R(R(\mathbf{I}_x, o_f), o_f) = R(\mathbf{I}_x, o_f)$.
3. Hence $\langle \Xi_f, \mathbf{I}_x, \mathbf{G}_y \rangle$ has a $1$-step plan if $y = h_f(x)$, and **no plan of any length** if $y \neq h_f(x)$.
4. The bit-length of $\Xi_f$ is $O(k \cdot 2^w \cdot w \cdot \log n) = O(n \cdot 2^w \cdot \log n) = O(n^{a+4} \log n) \le n^{a+5}$ for sufficiently large $k$. Put $C := ((a+5)K + 2)L_0$ and define the **$f$-independent** integer bound $T := n^C$. Then the compiled $\mathcal{S}_{\mathcal{BI}}$ domain $\Xi'_f = f_\xi(\Xi_f) = \langle \Sigma'_f, \mathbf{O}'_f \rangle$ satisfies $|\mathbf{O}'_f| \le |f_\xi(\Xi_f)| \le (n^{a+5} + 2)^K \le n^{(a+5)K + 1}$, and the number of candidate $\mathcal{S}_{\mathcal{BI}}$ plans of length $\le L_0$ is at most
   $$\sum_{s=0}^{L_0} |\mathbf{O}'_f|^s \le (|\mathbf{O}'_f| + 1)^{L_0} \le n^{((a+5)K + 2)L_0} = T,$$
   with $\log_2 T = C \log_2 n = O(\log n)$ independently of $f$.

### Step 3: Exact $\mathcal{S}_{\mathcal{BI}}$ Single-Plan Reduction to a Fixed Pool of $2^{4m}$ Partial Functions

Fix any $f$. For every $x \in \{0, 1\}^n$, $\langle \Xi_f, \mathbf{I}_x, \mathbf{G}_{h_f(x)} \rangle$ has a $1$-step plan, so $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_{h_f(x)})$ has a $\le L_0$-step plan in $\Xi'_f$. By the pigeonhole principle over at most $T$ candidate plans, there exist a single plan $\Delta^*$ of length $\le L_0$ and a subset $X \subseteq \{0, 1\}^n$ with $|X| \ge 2^n / T$ (in particular $X \neq \emptyset$) such that $\Delta^*$ solves $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_{h_f(x)})$ for every $x \in X$.

Because $\Delta^*$ is a fixed sequence of **unconditional** $\mathcal{S}_{\mathcal{BI}}$ operators and succeeds on at least one instance $x \in X$:
- no operator in $\Delta^*$ contains $\bot$ or complementary literals $\{b, \neg b\}$ in its effects (ignoring any tautologous $\top$ effect);
- $f_g(\Xi_f)$ is consistent ($\bot \notin f_g(\Xi_f)$ and no $\{b, \neg b\} \subseteq f_g(\Xi_f)$);
- letting $A(\Delta^*) \subseteq (\Sigma'_f)^{\pm}$ be the consistent set of final non-constant effect literals produced by $\Delta^*$ (the last literal in $(\Sigma'_f)^{\pm}$ assigned to each atom touched by $\Delta^*$) and $D(\Delta^*) := \overline{A(\Delta^*)} \subseteq (\Sigma'_f)^{\pm}$ (so $A(\Delta^*) \cap D(\Delta^*) = \emptyset$), for every $x \in X$ the initial state $I'_x := f_i(\Xi_f) \cup t_i(\Sigma, \mathbf{I}_x)$ is consistent, $\Delta^*$ is applicable to $I'_x$, its resulting consistent state satisfies
  $$Res(I'_x, \Delta^*) \cap (\Sigma'_f)^{\pm} = \bigl((I'_x \cap (\Sigma'_f)^{\pm}) \setminus D(\Delta^*)\bigr) \cup A(\Delta^*),$$
  and $Res(I'_x, \Delta^*) \models f_g(\Xi_f)$, i.e., $f_g(\Xi_f) \setminus \{\top\} \subseteq Res(I'_x, \Delta^*) \cap (\Sigma'_f)^{\pm}$.

Define two subsets of $(\Sigma'_0)^{\pm}$ (noting $|(\Sigma'_0)^{\pm}| = 2m$, and writing $G^+_y := t_g(\Sigma, \mathbf{G}_y) \setminus \{\top\}$):
$$D_0 := \bigl(D(\Delta^*) \cup \overline{f_g(\Xi_f) \setminus \{\top\}}\bigr) \cap (\Sigma'_0)^{\pm}, \qquad S_0 := (\Sigma'_0)^{\pm} \setminus \bigl(A(\Delta^*) \cup D(\Delta^*) \cup (f_i(\Xi_f) \cap (\Sigma'_0)^{\pm})\bigr).$$
**Claim.** *For every $x \in X$ and every $y \in \{0, 1\}^k$, $\Delta^*$ solves $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_y)$ if and only if*
$$t_g(\Sigma, \mathbf{G}_y) \text{ is consistent} \;\wedge\; \bigl(t_g(\Sigma, \mathbf{G}_y) \setminus \{\top\}\bigr) \cap D_0 = \emptyset \;\wedge\; \bigl(t_g(\Sigma, \mathbf{G}_y) \setminus \{\top\}\bigr) \cap S_0 \subseteq t_i(\Sigma, \mathbf{I}_x).$$

*Proof of Claim.* Since $\Delta^*$ is applicable to $I'_x$ and reaches the consistent state $Res(I'_x, \Delta^*)$ (independently of $y$), by Nebel's entailment equivalence (§1) $\Delta^*$ solves $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_y)$ iff $G'_y := f_g(\Xi_f) \cup t_g(\Sigma, \mathbf{G}_y)$ is consistent and $(G'_y \setminus \{\top\}) \subseteq Res(I'_x, \Delta^*) \cap (\Sigma'_f)^{\pm}$. Note that $t_g(\Sigma, \mathbf{G}_y) \subseteq \widehat{\Sigma'_0} = (\Sigma'_0)^{\pm} \cup \{\top, \bot\}$, so $G^+_y = t_g(\Sigma, \mathbf{G}_y) \setminus \{\top\} \subseteq (\Sigma'_0)^{\pm}$ whenever $\bot \notin t_g(\Sigma, \mathbf{G}_y)$. Since $f_g(\Xi_f)$ is consistent and $f_g(\Xi_f) \setminus \{\top\} \subseteq Res(I'_x, \Delta^*) \cap (\Sigma'_f)^{\pm}$:
- $G'_y$ is consistent iff $t_g(\Sigma, \mathbf{G}_y)$ is consistent (in particular $\bot \notin t_g(\Sigma, \mathbf{G}_y)$) and $G^+_y \cap \overline{f_g(\Xi_f) \setminus \{\top\}} = \emptyset$.
- For each $\ell \in G^+_y \subseteq (\Sigma'_0)^{\pm}$, we have $\ell \in ((I'_x \cap (\Sigma'_f)^{\pm}) \setminus D(\Delta^*)) \cup A(\Delta^*)$ iff $\ell \notin D(\Delta^*)$ (because $A(\Delta^*) \cap D(\Delta^*) = \emptyset$) and either $\ell \in A(\Delta^*) \cup (f_i(\Xi_f) \cap (\Sigma'_0)^{\pm})$ or $\ell \in t_i(\Sigma, \mathbf{I}_x)$ — equivalently, $\ell \notin D(\Delta^*)$ and ($\ell \in S_0 \implies \ell \in t_i(\Sigma, \mathbf{I}_x)$).

*(Any $\top \in t_i(\Sigma, \mathbf{I}_x)$ adds no constraint to $I'_x \cap (\Sigma'_f)^{\pm}$ and lies outside $(\Sigma'_0)^{\pm}$, while $\bot \notin t_i(\Sigma, \mathbf{I}_x)$ because $I'_x$ is consistent for $x \in X$.)* Combining both equivalences proves the claim. $\square$

For every pair $(D_0, S_0) \subseteq (\Sigma'_0)^{\pm} \times (\Sigma'_0)^{\pm}$ (at most $2^{2m} \cdot 2^{2m} = 2^{4m}$ pairs in total, completely independent of $f$ and $\Delta^*$), define the deterministic partial function $y^*_{D_0, S_0} : \{0, 1\}^n \rightharpoonup \{0, 1\}^k$ by
$$C_{D_0, S_0}(x) := \bigl\{ y \in \{0, 1\}^k : t_g(\Sigma, \mathbf{G}_y) \text{ consistent} \wedge (t_g(\Sigma, \mathbf{G}_y) \setminus \{\top\}) \cap D_0 = \emptyset \wedge (t_g(\Sigma, \mathbf{G}_y) \setminus \{\top\}) \cap S_0 \subseteq t_i(\Sigma, \mathbf{I}_x) \bigr\},$$
$$y^*_{D_0, S_0}(x) := \begin{cases} y & \text{if } C_{D_0, S_0}(x) = \{y\} \text{ is a singleton,} \\ \bot & \text{otherwise.} \end{cases}$$
For every $x \in X$, $\Delta^*$ solves $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_{h_f(x)})$ and cannot solve $F(\Xi_f, \mathbf{I}_x, \mathbf{G}_y)$ for any $y \neq h_f(x)$ (as $\langle \Xi_f, \mathbf{I}_x, \mathbf{G}_y \rangle$ is unsolvable). By the Claim, $C_{D_0, S_0}(x) = \{h_f(x)\}$, hence $h_f(x) = y^*_{D_0, S_0}(x)$ for all $x \in X$, with $|X| \ge 2^n / T$.

### Step 4: Adaptive Entropy-Guided Block Reveal and Hoeffding Concentration

Sample $f_1, \dots, f_k : \{0, 1\}^w \to \{0, 1\}$ independently and uniformly at random (i.e., all $k \cdot 2^w$ truth-table bits are i.i.d. uniform in $\{0, 1\}$). Fix any single pair $(D_0, S_0) \subseteq ((\Sigma'_0)^{\pm})^2$ and abbreviate $y^* := y^*_{D_0, S_0}$. Set
$$r := \lceil 2 \log_2 T \rceil + 1 = O(\log n), \qquad U_0 := \{1, \dots, k\}, \qquad X_0 := \{x \in \{0, 1\}^n : y^*(x) \neq \bot\}.$$
Choose $k$ large enough that $r \le k / 2$ and $\frac{2 (\ln 2) \log_2 T}{k} \le 2 \cdot 10^{-4}$ (possible because $\log_2 T \le C \log_2 n = O(\log k)$ while $k \to \infty$).

For $s = 1, \dots, r$, let $\mathcal{F}_{s-1} := (f_{j_1}, \dots, f_{j_{s-1}})$ be the previously revealed block tables, and define the adaptive step:
- If $|X_{s-1}| < 2^n / T$, set $j_s := \min U_{s-1}$, $U_s := U_{s-1} \setminus \{j_s\}$, and $X_s := X_{s-1}$.
- If $|X_{s-1}| \ge 2^n / T$, let $Z = (Z_1, \dots, Z_k)$ be uniformly distributed on $X_{s-1}$. By non-negativity of $w - H_2(Z_j)$ and subadditivity of binary Shannon entropy $H_2(Z) \le \sum_{j=1}^k H_2(Z_j)$,
  $$\sum_{j \in U_{s-1}} \bigl(w - H_2(Z_j)\bigr) \le \sum_{j=1}^k \bigl(w - H_2(Z_j)\bigr) \le kw - H_2(Z) = n - \log_2 |X_{s-1}| \le \log_2 T.$$
  Since $|U_{s-1}| = k - s + 1 \ge k - r + 1 \ge k / 2$, let $j_s \in U_{s-1}$ be the smallest index minimizing $w - H_2(Z_j)$. Letting $U_w$ be the uniform distribution on $\{0, 1\}^w$, the KL divergence (in nats) satisfies
  $$D_{\mathrm{KL}}^{\mathrm{nat}}(Z_{j_s} \,\|\, U_w) = (\ln 2)\bigl(w - H_2(Z_{j_s})\bigr) \le \frac{2 (\ln 2) \log_2 T}{k} \le 2 \cdot 10^{-4}.$$
  Writing $b_u := |\{x \in X_{s-1} : x^{(j_s)} = u\}|$ and $p_u := b_u / |X_{s-1}|$, Pinsker's inequality gives
  $$\mathrm{TV}(Z_{j_s}, U_w) = \sum_{u : p_u > 2^{-w}} (p_u - 2^{-w}) \le \sqrt{\tfrac{1}{2} D_{\mathrm{KL}}^{\mathrm{nat}}(Z_{j_s} \,\|\, U_w)} \le \sqrt{10^{-4}} = 0.01.$$
  Partition $\{0, 1\}^w$ into heavy slices $H_s := \{u : p_u > 2 \cdot 2^{-w}\}$ and light slices $L_s := \{0, 1\}^w \setminus H_s$.
  - For every $u \in H_s$, $p_u - 2^{-w} > \frac{1}{2} p_u$, so $\sum_{u \in H_s} p_u \le 2 \cdot \mathrm{TV}(Z_{j_s}, U_w) \le 0.02$, hence $\sum_{u \in H_s} b_u \le 0.02 |X_{s-1}|$ (with equality in the first inequality when $H_s = \emptyset$).
  - For every $u \in L_s$, $b_u \le 2 \cdot 2^{-w} |X_{s-1}|$, so
    $$\sum_{u \in L_s} b_u^2 \le \bigl(2 \cdot 2^{-w} |X_{s-1}|\bigr) \sum_{u \in L_s} b_u \le 2 \cdot 2^{-w} |X_{s-1}|^2.$$
    *(Note $\sum_{u \in L_s} b_u \ge 0.98 |X_{s-1}| > 0$, so $\sum_{u \in L_s} b_u^2 > 0$.)*

  Now reveal $f_{j_s}$ and set $U_s := U_{s-1} \setminus \{j_s\}$ and $X_s := \{x \in X_{s-1} : f_{j_s}(x^{(j_s)}) = y^*_{j_s}(x)\}$. For each $u \in L_s$ and $c \in \{0, 1\}$, set $N_{u, c} := |\{x \in X_{s-1} : x^{(j_s)} = u \wedge y^*_{j_s}(x) = c\}|$ (so $N_{u, 0} + N_{u, 1} = b_u$), and let $W_u := N_{u, f_{j_s}(u)}$ and $W_{\mathrm{light}} := \sum_{u \in L_s} W_u$.

  Because $X_{s-1}$, $j_s \in U_{s-1}$, $H_s$, $L_s$, and all counts $b_u, N_{u, 0}, N_{u, 1}$ are completely determined by $(\mathcal{F}_{s-1}, y^*)$, conditioned on $\mathcal{F}_{s-1}$ the bits $\{f_{j_s}(u) : u \in L_s\}$ are i.i.d. uniform in $\{0, 1\}$. Therefore, conditioned on $\mathcal{F}_{s-1}$:
  - the variables $\{W_u : u \in L_s\}$ are mutually independent, each taking values in $[\min(N_{u, 0}, N_{u, 1}), \max(N_{u, 0}, N_{u, 1})] \subseteq [0, b_u]$ of range width at most $b_u$ (and in the degenerate case where $N_{u,0} = N_{u,1}$ for all $u \in L_s$, $W_{\mathrm{light}} = \mathbb{E}[W_{\mathrm{light}} \mid \mathcal{F}_{s-1}]$ deterministically so $\Pr[B_s \mid \mathcal{F}_{s-1}] = 0$);
  - $\mathbb{E}[W_{\mathrm{light}} \mid \mathcal{F}_{s-1}] = \sum_{u \in L_s} \frac{1}{2} b_u \le \frac{1}{2} |X_{s-1}|$;
  - $|X_s| \le W_{\mathrm{light}} + \sum_{u \in H_s} b_u \le W_{\mathrm{light}} + 0.02 |X_{s-1}|$.

Define the bad event $B_s := \bigl(|X_{s-1}| \ge 2^n / T \;\wedge\; |X_s| > 0.70\, |X_{s-1}|\bigr)$. Whenever $B_s$ occurs, $W_{\mathrm{light}} - \mathbb{E}[W_{\mathrm{light}} \mid \mathcal{F}_{s-1}] > (0.70 - 0.02 - 0.50)|X_{s-1}| = 0.18\, |X_{s-1}|$. By Hoeffding's inequality (using $W_u \in [0, b_u]$, $\sum_{u \in L_s} b_u^2 > 0$, $2 \cdot 0.18^2 = 0.0648$, and $0.0648 / 2 = 0.0324$),
$$\Pr[B_s \mid \mathcal{F}_{s-1}] \le \exp\!\left(-\frac{2 \cdot (0.18\, |X_{s-1}|)^2}{\sum_{u \in L_s} b_u^2}\right) \le \exp\!\left(-\frac{0.0648\, |X_{s-1}|^2}{2 \cdot 2^{-w} |X_{s-1}|^2}\right) = \exp(-0.0324 \cdot 2^w).$$
Taking expectations yields $\Pr[B_s] \le \exp(-0.0324 \cdot 2^w)$ for every $s \in [r]$.

Let $A(f, y^*) := \{x \in \{0, 1\}^n : h_f(x) = y^*(x)\}$. Clearly $A(f, y^*) \subseteq X_r \subseteq X_{r-1} \subseteq \cdots \subseteq X_0$. If $|A(f, y^*)| \ge 2^n / T$ and $\bigcap_{s=1}^r \neg B_s$ holds, then $|X_{s-1}| \ge 2^n / T$ and hence $|X_s| \le 0.70\, |X_{s-1}|$ for every $s \in [r]$, yielding
$$|A(f, y^*)| \le |X_r| \le 0.70^r \cdot 2^n \le 0.70 \cdot (0.70^2)^{\log_2 T} \cdot 2^n = 0.70 \cdot 0.49^{\log_2 T} \cdot 2^n < 0.50^{\log_2 T} \cdot 2^n = \frac{2^n}{T},$$
a contradiction (using $0.70^2 = 0.49 < 0.50$).

By a union bound over all $s \in [r]$ and all at most $2^{4m}$ pairs $(D_0, S_0) \subseteq ((\Sigma'_0)^{\pm})^2$,
$$\Pr_f\!\left[\exists (D_0, S_0) \subseteq ((\Sigma'_0)^{\pm})^2 : |A(f, y^*_{D_0, S_0})| \ge \frac{2^n}{T}\right] \le 2^{4m} \cdot r \cdot \exp(-0.0324 \cdot 2^w).$$
Since $4m \ln 2 \le (4 \ln 2) n^a$, $\ln r = O(\log n)$, and $0.0324 \cdot 2^w \ge 0.0324 \cdot k^{a+3} = \omega(n^{a+2})$, the right-hand side converges to $0$ as $k \to \infty$ and is strictly less than $1$ for all sufficiently large $k$. Therefore there exists a deterministic tuple $f^*$ such that no pair $(D_0, S_0)$ satisfies $|A(f^*, y^*_{D_0, S_0})| \ge 2^n / T$, contradicting Step 3. $\square$

---

## 3. Proof of Corollary B and Exact Status of Table 1 Without Modularity

1. **Corollary B (Non-Modular $\mathsf{AC}^0$ State Translations):** Nebel's Table 1 (p. 291) summarizes positive equivalence/inclusion entries together with three families of separation results:
   - **Positive `=` and $\sqsubseteq$ entries (Theorem 6 and Lemmas 7–8, pp. 284–290):** all use modular depth-$\le 2$ $\mathsf{AC}^0$ state translations, so they hold verbatim for non-modular $\mathsf{AC}^0$ (and $\mathsf{P}$).
   - **Theorem 11 / Corollary 12** (all $36$ separations compiling away conditional effects preserving plan size linearly): holds unconditionally by **Theorem A** above, even for arbitrary non-modular uncomputable polynomial-size $t_i, t_g$.
   - **Theorem 14 / Corollary 15** ($\mathcal{S}_{\mathcal{BI}}, \mathcal{S}_{\mathcal{BIC}} \not\preceq^p \mathcal{Y}$ for all $10$ other formalisms $\mathcal{Y} \notin \{\mathcal{S}_{\mathcal{BI}}, \mathcal{S}_{\mathcal{BIC}}\}$, unless $\Sigma_3^p = \Pi_3^p$): Nebel's proof of Corollary 15 (p. 297) invokes Proposition 4 (transitivity), which need not hold for non-modular schemes; however, Proposition 13 ($\mathcal{Y}$-$p$-PLANEX $\in \mathsf{NP}$) holds for every target formalism $\mathcal{Y} \notin \{\mathcal{S}_{\mathcal{BI}}, \mathcal{S}_{\mathcal{BIC}}\}$, so Theorem 14's modularity-free $\mathsf{coNP} \subseteq \mathsf{NP/poly}$ argument applies **directly** to every such $\mathcal{Y}$ (and to both $\mathcal{S}_{\mathcal{BI}}$ and $\mathcal{S}_{\mathcal{BIC}}$ via $\mathcal{S}_{\mathcal{BI}} \sqsubseteq \mathcal{S}_{\mathcal{BIC}}$), without invoking transitivity. Hence it holds verbatim for non-modular $\mathsf{AC}^0$ (and non-modular $\mathsf{P}$) state translations.
   - **Theorem 18 / Corollary 19** ($\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c \mathcal{Y}$ for $\mathcal{Y} \sqsubseteq \mathcal{S}_{\mathcal{LIC}}$): as Nebel remarks on p. 310, if $t_i$ is computable in non-modular $\mathsf{AC}^0$, then fixing the target domain $\Xi'$ for a balanced XOR-tree domain $\Xi_n \in \mathcal{S}_{\mathcal{B}}$ (with varying initial state $\mathbf{I}_x$ and fixed goal $\{g\}$), there are only $T = \mathrm{poly}(n)$ candidate $\mathcal{S}_{\mathcal{LIC}}$ plans $\Delta^*$ of length $\le L_0 = O(1)$. For each fixed $\Delta^* = \langle o_1, \dots, o_\ell \rangle$, simulating its steps over partial states tracks the indicator bits $(\ell' \in s_t)$ for all $\ell' \in (\Sigma')^{\pm}$ via a constant-depth polynomial-size formula per step (after splitting multi-literal effect heads $c \Rightarrow L$ into singletons $c \Rightarrow e$ with $e \in \widehat{\Sigma'}$, keeping $\top$ heads in the $A = P$ check for literal set equality on rules like $a \Rightarrow \top$ and dropping $\top$ from the state update):
     - for each conditional effect $c \Rightarrow e$: if $\bot \in c$ or $\{a, \neg a\} \subseteq c$ (inconsistent $c$), set $\mathrm{def\_fire}(c, s_{t-1}) := \bot$ and $\mathrm{def\_no\_fire}(c, s_{t-1}) := \top$; otherwise write $c^{\pm} := c \setminus \{\top\} \subseteq (\Sigma')^{\pm}$ and set $\mathrm{def\_fire}(c, s_{t-1}) := \bigwedge_{\ell' \in c^{\pm}} (\ell' \in s_{t-1})$ and $\mathrm{def\_no\_fire}(c, s_{t-1}) := \bigvee_{\ell' \in c^{\pm}} (\neg \ell' \in s_{t-1})$ (empty conjunction $= \top$, empty disjunction $= \bot$);
     - initial-state consistency: $\bot \notin s_0$ and $\bigwedge_{a \in \Sigma'} \neg((a \in s_0) \land (\neg a \in s_0))$;
     - precondition applicability: $\bot \notin \mathrm{pre}(o_t)$ and $\bigwedge_{\ell' \in \mathrm{pre}(o_t) \setminus \{\top\}} (\ell' \in s_{t-1})$;
     - per-effect-literal $A(s_{t-1}, post(o_t)) = P(s_{t-1}, post(o_t))$ check (grouped by head literal $e$, **not** per rule, matching Nebel pp. 275–276, 285): for each $e \in \widehat{\Sigma'}$ appearing as a head in $post(o_t)$, define $(e \in A_t) := \bigvee_{c \Rightarrow e} \mathrm{def\_fire}(c, s_{t-1})$ and $(e \in P_t) := \bigvee_{c \Rightarrow e} \neg \mathrm{def\_no\_fire}(c, s_{t-1})$, and enforce $(e \in P_t) \implies (e \in A_t)$;
     - active-effect consistency: $\neg(\bot \in A_t)$ and $\bigwedge_{a \in \Sigma'} \neg((a \in A_t) \land (\neg a \in A_t))$;
     - literal-pair state update: for every $a \in \Sigma'$, $(a \in s_t) \equiv (a \in A_t) \lor ((a \in s_{t-1}) \land \neg(\neg a \in A_t))$ and $(\neg a \in s_t) \equiv (\neg a \in A_t) \lor ((\neg a \in s_{t-1}) \land \neg(a \in A_t))$;
     - goal entailment: $G'$ consistent (no $\bot$ and no $\{a, \neg a\}$) and $\bigwedge_{\ell' \in G' \setminus \{\top\}} (\ell' \in s_\ell)$, where $G' := f_g(\Xi_n) \cup t_g(\Sigma_n, \{g\})$.

     Since $\ell \le L_0 = O(1)$, taking the disjunction over all $T$ plans and feeding the non-modular $\mathsf{AC}^0$ circuit for $t_i(\Sigma_n, \mathbf{I}_x)$ yields a polynomial-size constant-depth ($\mathsf{AC}^0$) circuit deciding $\mathrm{PARITY}_n$, contradicting $\mathsf{AC}^0 \neq \mathsf{NC}^1$.

   Hence every entry of Table 1 holds verbatim for non-modular $\mathsf{AC}^0$ state-translation functions.

2. **Exact Remaining Barrier for Arbitrary Non-Modular $\mathsf{P}$ State Translations:** Of all $16$ pairs in Theorem 18 / Corollary 19 ($\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c \mathcal{Y}$ for $\mathcal{Y} \sqsubseteq \mathcal{S}_{\mathcal{LIC}}$), the $4$ pairs $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$ are **already proved unconditionally by Theorem A** (and all $6$ pairs $\mathcal{S}_{\mathcal{BC}} \not\preceq^c \mathcal{Y}$ without $\mathcal{C}$). Thus **exactly $12$ pairs** of Table 1 remain open for arbitrary non-modular polynomial-time $(t_i, t_g)$:
   - $\mathcal{S}_{\mathcal{B}} \not\preceq^c \mathcal{Y}$ for $\mathcal{Y} \in [\mathcal{S}_{\mathcal{LI}}] \cup [\mathcal{S}_{\mathcal{LIC}}] = \{\mathcal{S}, \mathcal{S}_{\mathcal{L}}, \mathcal{S}_{\mathcal{I}}, \mathcal{S}_{\mathcal{LI}}, \mathcal{S}_{\mathcal{C}}, \mathcal{S}_{\mathcal{LC}}, \mathcal{S}_{\mathcal{IC}}, \mathcal{S}_{\mathcal{LIC}}\}$ ($8$ pairs), and
   - $\mathcal{S}_{\mathcal{BC}} \not\preceq^c \mathcal{Y}$ for $\mathcal{Y} \in [\mathcal{S}_{\mathcal{LIC}}] = \{\mathcal{S}_{\mathcal{C}}, \mathcal{S}_{\mathcal{LC}}, \mathcal{S}_{\mathcal{IC}}, \mathcal{S}_{\mathcal{LIC}}\}$ ($4$ pairs).

   Encoding $x \in \{0, 1\}^n$ in $\mathbf{I}_x$ and any subset $B \subseteq [n]$ in the $O(n^2)$-size balanced XOR-tree precondition $\bigoplus_{i \in B} p_i$ of $\Xi_B \in \mathcal{S}_{\mathcal{B}}$, any non-modular $\mathcal{S}_{\mathcal{B}} \preceq^c \mathcal{S}_{\mathcal{LC}}$ scheme yields a fixed polynomial-time preprocessing map $E : \{0, 1\}^n \to \{0, 1\}^{2m}$ ($m \le n^a$) and constant-depth polynomial-size $\mathsf{AC}^0$ circuits $\{C_B\}$ computing $C_B(E(x)) = \langle x, B \rangle \bmod 2$ for all $x, B \in \{0, 1\}^n$. Proving non-compilability for arbitrary polynomial-size preprocessing reduces to the open **Inner Product with Preprocessing (IPPP)** conjecture (Filmus, Ishai, Kaplan, and Kindler, *Limits of Preprocessing*, *CCC 2020*, *LIPIcs* **169**:17, `doi:10.4230/LIPIcs.CCC.2020.17`; journal version *Computational Complexity*, 2024, `doi:10.1007/s00037-024-00251-6`, citing Rothblum [27] for the polynomial-time variant; unconditional bounds are known only up to preprocessing length $n + n / \log^{\omega(1)} n$).

## Scope and Non-Claims

- **Proved here:** Theorem A (all $36$ separations of Corollary 12 unconditionally for arbitrary non-modular, even uncomputable polynomial-size $t_i, t_g$, incl. $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}]$) and Corollary B (all of Table 1 for non-modular $\mathsf{AC}^0$ state translations; Corollary 15 conditional on $\Sigma_3^p \neq \Pi_3^p$ as in Nebel 2000).
- **Explicitly open (NOT claimed):** The remaining $12$ pairs of Theorem 18 / Corollary 19 ($\mathcal{S}_{\mathcal{B}} \not\preceq^c [\mathcal{S}_{\mathcal{LI}}] \cup [\mathcal{S}_{\mathcal{LIC}}]$ and $\mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$) for arbitrary non-modular polynomial-time state translations $t_i$ (with the $\mathcal{S}_{\mathcal{B}}, \mathcal{S}_{\mathcal{BC}} \not\preceq^c [\mathcal{S}_{\mathcal{LIC}}]$ cases reducing to the open IPPP conjecture above).
- **What `verify.py` checks:** `verify.py` is a finite exact pure-integer check of (i) the $\mathcal{S}_{\mathcal{C}}$ block domain $\Xi_f$ for $k = 2, w = 2$ ($320$ state–goal pairs across $5$ functions, incl. idempotence), (ii) the $\mathcal{S}_{\mathcal{BI}}$ single-plan acceptance identity across $4$ plans and $648$ checks including $\top, \bot \in \widehat{\Sigma'_0}$, (iii) the Corollary B $\mathcal{S}_{\mathcal{LIC}}$ constant-depth indicator simulation ($189$ checks incl. contradictory conditions, multi-rule $A = P$ grouping, and split complementary rules $\{a \Rightarrow b, \neg a \Rightarrow b\}$), (iv) the finite adaptive block-reveal mean/range identities over all $16$ tables $f_t : \{0, 1\}^2 \to \{0, 1\}$ and an explicit $m = 2$ minimax obstruction ($4/16$ across $256$ pairs $(D_0, S_0)$), and (v) the scaled integer constants $70^2 = 4900 < 5000$ and $18^2 = 324$. The asymptotic Theorem A proof itself is analytic.
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
