# Proof: Expression Complexity of $\mathrm{HFL}^{k,m}$ Is in $\mathrm{PSPACE}$ (and $\mathrm{PSPACE}$-Complete for $k \ge 2, m \ge 1$)

Target: Roland Axelsson, Martin Lange, and Rafał Somla, *The Complexity of Model Checking Higher-Order Fixpoint Logic*, *Logical Methods in Computer Science* **3**(2:7):1–33, 2007 (`arXiv:0704.3931`, `doi:10.2168/LMCS-3(2:7)2007`), open question at `concl.tex:58–60`.

## Main Results

- **Theorem 1 ($\mathrm{PSPACE}$ upper bound):** For every fixed pair of integers $k, m \ge 1$ and every fixed finite labeled transition system $\mathcal{T}$, the model checking problem for closed $\mathrm{HFL}^{k,m}$ formulas on $\mathcal{T}$ (the *expression complexity* of $\mathrm{HFL}^{k,m}$, under sound negation typing as specified in Step 1) lies in $\mathrm{DSPACE}(O_{\mathcal{T},k,m}(|\varphi| \log |\varphi|)) \subseteq \mathrm{PSPACE}$, where $|\varphi|$ denotes the input formula length. This holds even if simultaneous fixpoint blocks $\mu X_i.(X_1.\varphi_1, \dots, X_r.\varphi_r)$ are allowed directly in the input without Bekiç expansion.
- **Corollary 1:** Unless $\mathrm{PSPACE} = \mathrm{EXPTIME}$, there exist **no** fixed transition systems $\mathcal{T}_{k,m}$ on which the satisfaction problem for $\mathrm{HFL}^{k,m}$ is $\mathrm{EXPTIME}$-hard.
- **Theorem 2 ($\mathrm{PSPACE}$-completeness for $k \ge 2, m \ge 1$):** For every fixed $k \ge 2$ and $m \ge 1$, the expression complexity of $\mathrm{HFL}^{k,m}$ is $\mathrm{PSPACE}$-complete, already on the 1-state transition system $\mathcal{T}_0 = (\{s_0\}, \emptyset, L)$ with $L(s_0) = \{q\}$.

*(Scope note: For $k = 1, m \ge 1$, the expression complexity lies in $[\mathrm{P}, \mathrm{PSPACE}]$; narrowing it further remains open.)*

---

## Proof of Theorem 1 ($\mathrm{PSPACE}$ Upper Bound)

Fix $k \ge 1$, $m \ge 1$, and a finite labeled transition system $\mathcal{T} = (\mathcal{S}, \{\xrightarrow{a} \mid a \in \mathrm{Act}\}, L)$ with $n_0 := |\mathcal{S}| \ge 1$.

### Step 1: Constant-Size Type Universe and Semantic Tables

Recall from `prelim.tex` that $\varphi \in \mathrm{HFL}^{k,m}$ means $\vdash \varphi : \Pr$ using only types $\tau$ with $\mathrm{ord}(\tau) \le k$ and $\mathrm{mar}(\tau) \le m$ (where $\tau = \tau_1^{v_1} \to \dots \to \tau_r^{v_r} \to \Pr$, $v_i \in \{+, -, 0\}$, $\mathrm{ord}(\tau) = \max\{1 + \mathrm{ord}(\tau_i)\}$, and $\mathrm{mar}(\tau) = \max(\{r\} \cup \{\mathrm{mar}(\tau_i)\})$).

Let $\mathcal{U}_{k,m}$ be the set of all HFL types (with variances in $\{+, -, 0\}$) satisfying $\mathrm{ord}(\tau) \le k$ and $\mathrm{mar}(\tau) \le m$ (unlike `upper.tex:72`'s `types(k,m)`, we explicitly include $\Pr$ so $|\mathcal{U}_{0,m}| = 1$).
1. **$\mathcal{U}_{k,m}$ is finite (constant size depending only on $k, m$):** By induction on $k$, $|\mathcal{U}_{0,m}| = 1$ (only $\Pr$), and for $k \ge 1$, each $\tau \in \mathcal{U}_{k,m}$ is of the form $\tau_1^{v_1} \to \dots \to \tau_r^{v_r} \to \Pr$ with $0 \le r \le m$, $v_i \in \{+, -, 0\}$, and $\tau_i \in \mathcal{U}_{k-1,m}$, so $|\mathcal{U}_{k,m}| \le \sum_{r=0}^m (3|\mathcal{U}_{k-1,m}|)^r < \infty$.
   Moreover, the syntactic tree of every $\tau \in \mathcal{U}_{k,m}$ has depth $\le k$ and branching $\le m$, so every type annotation appearing in $\varphi \in \mathrm{HFL}^{k,m}$ has constant size depending only on $k, m$.
2. **Every semantic lattice $\llbracket \tau \rrbracket^{\mathcal{T}}$ ($\tau \in \mathcal{U}_{k,m}$) has constant cardinality:** By Lemma `lem:typesize` of `0704.3931`,
   $$|\llbracket \tau \rrbracket^{\mathcal{T}}| \;\le\; \mathbf{2}^{n_0(m+k)^k}_{k+1} \;=:\; C(n_0, k, m).$$
   *(Directly by induction: $|\llbracket \Pr \rrbracket^{\mathcal{T}}| = 2^{n_0}$, and $|\llbracket \sigma^v \to \tau \rrbracket^{\mathcal{T}}| \le |\llbracket \tau \rrbracket^{\mathcal{T}}|^{|\llbracket \sigma \rrbracket^{\mathcal{T}}|}$.)*

Since $\mathcal{T}, k, m$ are fixed, we assign each $\tau \in \mathcal{U}_{k,m}$ a canonical enumeration of $\llbracket \tau \rrbracket^{\mathcal{T}}$ by integers in $\{0, \dots, |\llbracket \tau \rrbracket^{\mathcal{T}}| - 1\}$, each fitting in at most
$$B := \lceil \log_2 C(n_0, k, m) \rceil + 1 = O_{\mathcal{T},k,m}(1)$$
bits. All of the following are fixed finite lookup tables of size $O_{\mathcal{T},k,m}(1)$, hardcoded into the Turing machine:
- `prop_val(q)` $\in \llbracket \Pr \rrbracket^{\mathcal{T}}$ (namely $L^{-1}(q) = \{s \in \mathcal{S} \mid q \in L(s)\}$, or $\emptyset$ if $q$ occurs in no $L(s)$);
- `bot(τ)` $\in \llbracket \tau \rrbracket^{\mathcal{T}}$ (the least element w.r.t. $\sqsubseteq_\tau$);
- `join(u, v)` $= u \cup v$ on $\llbracket \Pr \rrbracket^{\mathcal{T}}$;
- `diam(a, u)` $= \{s \in \mathcal{S} \mid \exists s' \in u,\, s \xrightarrow{a} s'\}$ on $\llbracket \Pr \rrbracket^{\mathcal{T}}$ (for each $a \in \mathrm{Act}$);
- `neg(τ, u)` $= \overline{u}$, where $\overline{u} = \mathcal{S} \setminus u$ for $\tau = \Pr$, and $(\overline{f})(x) = \overline{f(x)}$ pointwise for $\tau = \sigma^v \to \tau'$;
  *(Soundness note on higher-order negation in `0704.3931`: `0704.3931` keeps identical variances — flipping none — in **both** `Fig. type-rules` (`prelim.tex:76–81`, writing $\Gamma^- \vdash \phi : \tau \implies \Gamma \vdash \neg\phi : \tau$) **and** `Fig. fig:semantics` (`prelim.tex:256–258`, writing $f \in \llbracket \sigma^v \to \tau \rrbracket$ on both sides, following the erroneous remark at `prelim.tex:241–243` that monotone function spaces form Boolean lattices). In fact, $\overline{\mathrm{id}}$ is antitone and fails to lie in $\llbracket \Pr^+ \to \Pr \rrbracket^{\mathcal{T}}$, and under the literal rule the formula $\psi_0 := \mu(F:\Pr^+\to\Pr).\lambda(Y^+:\Pr).(\neg(\lambda(Z^+:\Pr).Z))(F\,Y)$ is derivable as $\emptyset \vdash \psi_0 : \Pr^+ \to \Pr$ despite having an antitone fixpoint body. Theorem 1 therefore assumes sound HFL negation typing — either (a) $\neg$ restricted to ground type $\Pr$ or neutral types $\tau = \tau^-$ (as in Viswanathan–Viswanathan 2004 and all constructions in `0704.3931`, including Theorem 2), or (b) the corrected typing and semantic rule $\Gamma^- \vdash \phi : \tau \implies \Gamma \vdash \neg\phi : \tau^-$, where $\Pr^- := \Pr$ and $(\sigma^v \to \tau')^- := \sigma^{v^-} \to (\tau')^-$ flips **all** arrow variances recursively. Since $\mathcal{U}_{k,m}$ is closed under $(\cdot)^-$ and $\llbracket \tau^- \rrbracket^{\mathcal{T}}$ obeys the same bound $C(n_0,k,m)$, the lookup table `neg(τ, u)` maps $\llbracket \tau \rrbracket^{\mathcal{T}}$ to $\llbracket \tau^- \rrbracket^{\mathcal{T}}$ with the same constant bound $C$.)*
- `apply(σ, v, τ, f_idx, x_idx)` $= \mathrm{idx}(f(x)) \in \llbracket \tau \rrbracket^{\mathcal{T}}$;
- `mk_fun(σ, v, τ, tbl)` returning $\mathrm{idx}(f) \in \llbracket \sigma^v \to \tau \rrbracket^{\mathcal{T}}$ for the function table `tbl[0..|⟦σ⟧|-1]` (when `tbl` obeys variance $v$; note `tbl` has length $|\llbracket \sigma \rrbracket^{\mathcal{T}}| \le C$ entries of $B$ bits each, i.e., $O(C \cdot B) = O_{\mathcal{T},k,m}(1)$ bits).

### Step 2: Recursive Evaluation Algorithm `Eval(ψ, τ)` in $\mathrm{PSPACE}$

Given a closed well-typed formula $\varphi \in \mathrm{HFL}^{k,m}$ (with its subformula types in $\mathcal{U}_{k,m}$) and a state $s \in \mathcal{S}$:
Maintain a single global **environment stack** `η` of entries `(var_span, type_tag, flip_at_push, val_idx)` where `var_span = (start, end)` is the pair of offsets of the variable identifier in the read-only input $\varphi$ ($2\lceil \log_2(|\varphi|+1)\rceil$ bits), `type_tag` $\in \mathcal{U}_{k,m}$ is its declared type ($O(1)$ bits), `flip_at_push` $\in \{0, 1\}$ records the `global_flip` negation parity when the binder was entered (used only during typing checks), and `val_idx` is its semantic index ($B$ bits).

Define the recursive procedure `Eval(ψ)` (returning the pair `(τ, idx)` consisting of the formula's type $\tau \in \mathcal{U}_{k,m}$ and the exact semantic index of $\llbracket \Gamma \vdash \psi : \tau \rrbracket^{\mathcal{T}}_\eta \in \llbracket \tau \rrbracket^{\mathcal{T}}$):
1. **`ψ = q`:** Return `(Pr, prop_val(q))`.
2. **`ψ = X`:** Scan `η` from top to bottom for the first entry whose variable identifier matches `X` (correctly respecting shadowing), and return `(type_tag, val_idx)`.
3. **`ψ = ¬ψ_1`:** Compute `(τ_1, u) := Eval(ψ_1)` and return `(τ_1^-, neg(τ_1, u))` (under $\Pr$-only/neutral restriction, $\tau_1^- = \tau_1$).
4. **`ψ = ψ_1 ∨ ψ_2`:** Compute `(_, u) := Eval(ψ_1)`, save `u` in the current stack frame, compute `(_, v) := Eval(ψ_2)`, return `(Pr, join(u, v))`.
5. **`ψ = ⟨a⟩ψ_1`:** Compute `(_, u) := Eval(ψ_1)`, return `(Pr, diam(a, u))`.
6. **`ψ = (ψ_1 ψ_2)`:** Compute `(σ^v → τ, f) := Eval(ψ_1)`, save `(σ^v → τ, f)` in the current stack frame, compute `(_, x) := Eval(ψ_2)`, return `(τ, apply(σ, v, τ, f, x))`.
7. **`ψ = λ(X^v : σ). ψ_1`:** Allocate a local table `tbl[0..|⟦σ⟧|-1]` ($|\llbracket \sigma \rrbracket^{\mathcal{T}}| \cdot B \le C \cdot B = O(1)$ bits). For `i = 0, ..., |⟦σ⟧|-1`: push `(X, σ, flip_at_push, i)` onto `η`, compute `(τ_1, tbl[i]) := Eval(ψ_1)`, pop from `η`. Return `(σ^v → τ_1, mk_fun(σ, v, τ_1, tbl))`.
8. **`ψ = μ(X : τ). ψ_1`:** Allocate local variables `cur := bot(τ)` and `nxt` ($2B = O(1)$ bits). Loop: push `(X, τ, flip_at_push, cur)` onto `η`, compute `(_, nxt) := Eval(ψ_1)`, pop from `η`; if `nxt == cur`, return `(τ, cur)`; else set `cur := nxt`.
   *(Simultaneous fixpoint extension: for $\psi = \mu X_j.(X_1.\psi_1, \dots, X_r.\psi_r)$ with types $\tau_1, \dots, \tau_r \in \mathcal{U}_{k,m}$, allocate `cur[1..r]` initialized to `(bot(τ_1), ..., bot(τ_r))` and `nxt[1..r]` — total $2rB = O(|\varphi|)$ bits — push all $r$ bindings onto `η`, evaluate `(_, nxt[i]) := Eval(ψ_i)` for each $i$, pop all $r$ bindings, and repeat until `nxt == cur`, returning `(τ_j, cur[j])`.)*

Finally, accept iff $s \in \text{Eval}(\varphi)$.

### Step 3: Correctness and Space Analysis

**Correctness.** First note that under the sound negation rule ($\Pr$-only/neutral types or the corrected rule $\Gamma^- \vdash \phi : \tau \implies \Gamma \vdash \neg\phi : \tau^-$), induction on $\tau$ shows that pointwise complement $\overline{(\cdot)} : \llbracket \tau \rrbracket^{\mathcal{T}} \to \llbracket \tau^- \rrbracket^{\mathcal{T}}$ is well-defined and order-reversing ($f \sqsubseteq_\tau g \iff \overline{g} \sqsubseteq_{\tau^-} \overline{f}$): the base $\tau = \Pr$ is set complement, and for $\tau = \sigma^v \to \tau'$, given $x \sqsubseteq_\sigma y$, $f(x)$ and $f(y)$ satisfy the order dictated by $v$, so $\overline{f}(x) = \overline{f(x)}$ and $\overline{f}(y) = \overline{f(y)}$ satisfy the reversed order dictated by $v^-$ in $\llbracket (\tau')^- \rrbracket^{\mathcal{T}}$; pointwise order reversal is immediate. Consequently, structural induction on the typing derivation confirms that every derivable $\Gamma \vdash \psi : \tau$ denotes a function monotone in positive assumptions of $\Gamma$ and antitone in negative assumptions of $\Gamma$ (in the $\neg\phi$ case, $\eta \sqsubseteq_\Gamma \eta' \implies \eta' \sqsubseteq_{\Gamma^-} \eta \implies \llbracket \phi \rrbracket_\eta \sqsupseteq_\tau \llbracket \phi \rrbracket_{\eta'} \implies \overline{\llbracket \phi \rrbracket_\eta} \sqsubseteq_{\tau^-} \overline{\llbracket \phi \rrbracket_{\eta'}}$).

By structural induction on the typing derivation of $\Gamma \vdash \psi : \tau$, `Eval(ψ)` returns $(\tau, \mathrm{idx}(\llbracket \Gamma \vdash \psi : \tau \rrbracket^{\mathcal{T}}_\eta))$ verbatim (cases 1–7 directly mirror `Fig. fig:semantics` with the corrected $\tau^-$ negation return type in case 3). In case 8, the typing rule $\Gamma, X^+ : \tau \vdash \psi_1 : \tau$ guarantees (by the monotonicity lemma above) that $F(u) := \llbracket \Gamma, X^+ : \tau \vdash \psi_1 : \tau \rrbracket^{\mathcal{T}}_{\eta[X \mapsto u]}$ is monotone on the finite complete lattice $(\llbracket \tau \rrbracket^{\mathcal{T}}, \sqsubseteq_\tau)$. Starting from $u_0 = \bot_\tau$ and setting $u_{t+1} = F(u_t)$ yields an ascending chain $u_0 \sqsubseteq_\tau u_1 \sqsubseteq_\tau \cdots$ in a finite set of size $\le C$, so it reaches $u_{t+1} = u_t$ in at most $C - 1$ strict steps (thus `Eval`'s termination test `nxt == cur` triggers after at most $t + 1 \le C$ evaluations of the loop body). By induction on $t$, every pre-fixpoint $x$ ($F(x) \sqsubseteq_\tau x$) satisfies $u_t \sqsubseteq_\tau x$ (since $\bot_\tau \sqsubseteq_\tau x$ and $u_t \sqsubseteq_\tau x \implies F(u_t) \sqsubseteq_\tau F(x) \sqsubseteq_\tau x$). Hence $u_t$ is the least fixpoint $\bigsqcap \{x \in \llbracket \tau \rrbracket^{\mathcal{T}} \mid F(x) \sqsubseteq_\tau x\} = \llbracket \Gamma \vdash \mu(X:\tau).\psi_1 : \tau \rrbracket^{\mathcal{T}}_\eta$. (The identical Knaster–Tarski/Kleene argument applies to the finite product lattice $\prod_{i=1}^r \llbracket \tau_i \rrbracket^{\mathcal{T}}$ for simultaneous fixpoints, terminating in at most $rC$ loop-body evaluations.)

**Type determination on the fly.** For explicitly type-annotated $\varphi \in \mathrm{HFL}^{k,m}$, we can deterministically verify well-typedness in $O_{\mathcal{T},k,m}(|\varphi|\log|\varphi|)$ space prior to running `Eval`: maintain a single 1-bit `global_flip` parity (toggled upon entering $\neg\psi_1$ and the argument of a `-`-variance application, and checked under both parities for a `0`-variance application) and record `(var_span, type_tag, declared_var, flip_at_push)` on the typing stack; a bound variable's effective variance is flipped iff `global_flip != flip_at_push`, avoiding any rewriting of `η` on $\Gamma^-$. During `Eval`, each frame directly returns its $O(1)$-bit `type_tag` $\tau \in \mathcal{U}_{k,m}$ (reading it from the input at `q`/`λ`/`μ`, from `η` at `X`, flipping recursively via $(\cdot)^-$ at `¬ψ_1`, and extracting the codomain at `(ψ_1 ψ_2)`). Even if $\varphi$ omits explicit type annotations, a nondeterministic machine can guess types in $\mathcal{U}_{k,m}$ at each binder and run the same $O(|\varphi|\log|\varphi|)$-space check, placing the problem in $\mathrm{NPSPACE} = \mathrm{PSPACE}$ (Savitch).

**Space complexity.** Throughout, $|\varphi|$ denotes input formula length (note that `0704.3931` `prelim.tex:167` writes $|\varphi| := |\mathrm{fl}(\varphi)|$, which can be smaller than input length on chains like $\neg^{2d} q$; for any DAG representation of size $S = |\mathrm{fl}(\varphi)|$, $\mathrm{depth}(\varphi) \le 2S$ and the same $O_{\mathcal{T},k,m}(S \log S)$ bound holds).
- Every recursive call descends to a strict syntactic subformula of $\psi$, so the call-stack depth is bounded by $\mathrm{depth}(\varphi) \le |\varphi|$.
- Each stack frame stores: input position of $\psi$ ($O(\log |\varphi|)$ bits), control stage ($O(1)$ bits), type tag in $\mathcal{U}_{k,m}$ ($O(1)$ bits), local semantic values/table (`u`, `f`, `cur`, `nxt`, `tbl`, loop counter `i`, totaling $O(C \cdot B) = O_{\mathcal{T},k,m}(1)$ bits), and at most one pushed environment entry `(var_span, type_tag, flip_at_push, val_idx)` ($O(\log |\varphi| + B)$ bits).
- (With simultaneous fixpoint blocks of sizes $r_1, \dots, r_b$ along any root-to-leaf path, the blocks are syntactically nested and disjoint, so $\sum r_i \le |\varphi|$ and the total space across all simultaneously active frames is still $O_{\mathcal{T},k,m}(|\varphi| \log |\varphi|)$ bits!)
- Therefore total work-tape space is $O_{\mathcal{T},k,m}(|\varphi| \log |\varphi|) \in \mathrm{PSPACE}$.

*(Note: Time complexity is $2^{O_{\mathcal{T},k,m}(|\varphi|)}$ — matching `cor:exprcomplupper` — while the space complexity collapses from `EXPTIME` to `PSPACE` because recursion reuses space across iterations of `λ` and `μ`.)* $\square$

---

## Proof of Theorem 2 ($\mathrm{PSPACE}$-Completeness for All Fixed $k \ge 2, m \ge 1$)

Membership in $\mathrm{PSPACE}$ holds by Theorem 1. For $\mathrm{PSPACE}$-hardness, fix any $k \ge 2$ and $m \ge 1$, and define the 1-state transition system
$$\mathcal{T}_0 := (\{s_0\}, \emptyset, L) \qquad\text{with } L(s_0) = \{q\}.$$
*(If a non-empty action set is desired, take $\mathrm{Act} = \{a\}$ with empty transition relation $\xrightarrow{a} = \emptyset$.)*

Note $\llbracket \Pr \rrbracket^{\mathcal{T}_0} = \{\emptyset, \{s_0\}\}$, represented by the closed formulas $\true := q$ and $\false := \neg q$. Define the types:
$$\sigma := \Pr^0 \to \Pr \quad (\mathrm{ord}=1,\, \mathrm{mar}=1), \qquad \rho := \sigma^0 \to \Pr \quad (\mathrm{ord}=2,\, \mathrm{mar}=1).$$

Given any closed quantified Boolean formula (TQBF) in prenex form
$$\Phi = Q_1 x_1.\, Q_2 x_2. \cdots Q_r x_r.\, \theta(x_1, \dots, x_r),$$
where $Q_i \in \{\exists, \forall\}$ and $\theta$ is a Boolean formula over $\{x_1, \dots, x_r\}$ using $\neg, \lor, \land$, define its translation $\widehat{\Phi}$ recursively from inside out:
- $\widehat{\theta} := \theta[X_1/x_1, \dots, X_r/x_r]$ (with $\alpha \land \beta := \neg(\neg\alpha \lor \neg\beta)$);
- $\widehat{\exists x_i.\,\Psi} := \bigl(\lambda(F^0 : \sigma).\,(F\,\true) \lor (F\,\false)\bigr)\;\bigl(\lambda(X_i^0 : \Pr).\,\widehat{\Psi}\bigr)$;
- $\widehat{\forall x_i.\,\Psi} := \bigl(\lambda(F^0 : \sigma).\,(F\,\true) \land (F\,\false)\bigr)\;\bigl(\lambda(X_i^0 : \Pr).\,\widehat{\Psi}\bigr)$.

**Typing and size.** Let $\Gamma_i := X_1^0 : \Pr, \dots, X_{i-1}^0 : \Pr$. Since $0^- = 0$, we have $\Gamma_i^- = \Gamma_i$ for every $i$. By the rules of Fig. `type-rules`:
- $\Gamma_{r+1} \vdash \widehat{\theta} : \Pr$ (every $X_j$ has variance $0 \in \{0, +\}$ and $\Gamma_{r+1}^- = \Gamma_{r+1}$);
- if $\Gamma_{i+1} \vdash \widehat{\Psi} : \Pr$, then $\Gamma_i \vdash \lambda(X_i^0:\Pr).\widehat{\Psi} : \sigma$ (and identically for $\Gamma_i^- = \Gamma_i$);
- $\Gamma_i, F^0 : \sigma \vdash (F\,\true) \circ (F\,\false) : \Pr$ for $\circ \in \{\lor, \land\}$ (by the neutral application rule, since $(\Gamma_i, F^0:\sigma)^- = \Gamma_i, F^0:\sigma$), hence $\Gamma_i \vdash \lambda(F^0:\sigma).((F\,\true) \circ (F\,\false)) : \rho$;
- by the neutral application rule, $\Gamma_i \vdash \widehat{Q_i x_i.\,\Psi} : \Pr$.

Thus $\vdash \widehat{\Phi} : \Pr$ uses only types in $\{\Pr, \sigma, \rho\}$, all having $\mathrm{ord} \le 2 \le k$ and $\mathrm{mar} \le 1 \le m$, so $\widehat{\Phi} \in \mathrm{HFL}^{2,1} \subseteq \mathrm{HFL}^{k,m}$. Each quantifier adds only a constant number of symbols, so $|\widehat{\Phi}| = O(|\Phi|)$ and $\widehat{\Phi}$ is computable in logarithmic space.

**Correctness.** By induction on $r + 1 - i$, for every environment $\eta \models \Gamma_i$ inducing the Boolean assignment $\alpha_\eta(x_j) := (s_0 \in \eta(X_j))$ ($1 \le j < i$):
- Base ($i = r + 1$): $s_0 \in \llbracket \widehat{\theta} \rrbracket^{\mathcal{T}_0}_\eta \iff \alpha_\eta \models \theta$.
- Step: Letting $f := \llbracket \lambda(X_i^0:\Pr).\widehat{\Psi} \rrbracket^{\mathcal{T}_0}_\eta$, we have $f(\{s_0\}) = \llbracket \widehat{\Psi} \rrbracket^{\mathcal{T}_0}_{\eta[X_i \mapsto \{s_0\}]}$ and $f(\emptyset) = \llbracket \widehat{\Psi} \rrbracket^{\mathcal{T}_0}_{\eta[X_i \mapsto \emptyset]}$. Hence
  $$s_0 \in \llbracket \widehat{\exists x_i.\Psi} \rrbracket^{\mathcal{T}_0}_\eta \iff s_0 \in f(\{s_0\}) \cup f(\emptyset) \iff \alpha_\eta[x_i \mapsto 1] \models \Psi \text{ or } \alpha_\eta[x_i \mapsto 0] \models \Psi,$$
  and symmetrically $s_0 \in \llbracket \widehat{\forall x_i.\Psi} \rrbracket^{\mathcal{T}_0}_\eta \iff \alpha_\eta[x_i \mapsto 1] \models \Psi \text{ and } \alpha_\eta[x_i \mapsto 0] \models \Psi$.

Therefore $\mathcal{T}_0, s_0 \models \widehat{\Phi} \iff \Phi$ is true. Since TQBF is $\mathrm{PSPACE}$-complete, the expression complexity of $\mathrm{HFL}^{k,m}$ on $\mathcal{T}_0$ is $\mathrm{PSPACE}$-complete for all fixed $k \ge 2, m \ge 1$. $\square$

*(Remark: Even for the purely monotone, negation-free fragment using only variance $+$ — taking $\land$ as a primitive connective as in negation-normal-form HFL, whereas `0704.3931`'s core grammar abbreviates $\land$ via $\neg$ — `TQBF` reduces to $\mathrm{HFL}^{2,2}$ on $\mathcal{T}_0$ with $\mathrm{Prop} = \{q_t, q_f\}$, $L(s_0) = \{q_t\}$: convert $\theta$ to NNF in linear time, replace each $x_i$ and $\neg x_i$ by distinct positive variables $X_i^+, N_i^+$, and translate $\exists x_i.\Psi$ as $(\lambda(F^+:\Pr^+\to\Pr^+\to\Pr).(F\,\true\,\false) \lor (F\,\false\,\true))(\lambda(X_i^+:\Pr).\lambda(N_i^+:\Pr).\widehat{\Psi})$, and analogously with $\land$ for $\forall$.)*
