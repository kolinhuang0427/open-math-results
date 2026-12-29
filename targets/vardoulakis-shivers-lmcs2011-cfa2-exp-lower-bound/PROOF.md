# Complexity Lower Bounds for CFA2 Control-Flow Analysis

## Summary of Results

For the `CFA2` context-free (pushdown) control-flow analysis of Vardoulakis and Shivers (*Logical Methods in Computer Science* **7**(2:3), 2011, pp. 1–39; `doi:10.2168/LMCS-7(2:3)2011`), answering the lower-bound question in §5.5 (p. 19, *"Also, we do not know if CFA2 has an exponential lower bound"*):

1. **Theorem 1 (Unary / Fig. 4 `CFA2` is `NP`-hard).** In the strictly one-user-argument CPS calculus of Fig. 4 (p. 8) and Fig. 8 (p. 15) — with **zero** `if`, **zero** primitives, **zero** multi-argument user lambdas, and a **single** heap variable $f_m$ — deciding whether `Final` is nonempty (equivalently, whether the final return expression is reachable in `Seen`) is **`NP`-hard** via a linear-size polynomial-time reduction $3\text{-SAT} \le_m^P \mathrm{CFA2}$. Hence unary Fig. 4 `CFA2` has no polynomial-time algorithm unless $\mathrm{P} = \mathrm{NP}$, and requires $2^{\Omega(N)}$ time on programs of size $N$ under the Exponential Time Hypothesis (`ETH`). The reduction uses stack filtering (`S?` strong update) and holds for both per-state and global abstract heaps.
2. **Theorem 2 (Multi-Argument CPS `CFA2` is `EXPTIME`-complete).** In the multi-argument CPS language used throughout the paper (§3.1 p. 6, §4.2 p. 10, §5.2 p. 14, §5.5 p. 18, §6 p. 19), deciding `CFA2` reachability / final return value is **`EXPTIME`-complete** via a polynomial-time reduction from $\mathrm{ASPACE}(n) = \mathrm{EXPTIME}$ (Chandra–Kozen–Stockmeyer 1981). The construction uses **zero** heap variables ($h = \emptyset$ everywhere) and singleton abstract values in every reachable frame, so the lower bound holds unconditionally (`CFA2 ∉ P`) and applies identically with or without stack filtering, with per-state or global heaps, and with summary reuse.

**Important distinction (see Scope and Non-Claims):** Whether the strictly **unary** (one-user-argument) Fig. 4 fragment is **`EXPTIME`-hard** remains open here; Theorem 1 proves `NP`-hardness ($2^{\Omega(N)}$ under `ETH`) for unary Fig. 4, while Theorem 2 proves unconditional `EXPTIME`-completeness for the multi-argument CPS `CFA2` language matching §5.5's `EXPTIME` upper bound.

---

## 1. Preliminaries: Exact `CFA2` Semantics (Fig. 4, Fig. 7, Fig. 8)

We recall the exact `CFA2` rules of Vardoulakis and Shivers (2011):

- **Syntax (Fig. 1, p. 3; Fig. 4, p. 8; Appendix A, p. 25):** A program $pr \in \mathrm{Program} ::= \mathit{ULam}$ is a **finite, acyclic, alphatized** tree (all expression/lambda labels and all bound variable names pairwise distinct, with **no** `define`, **no** `letrec`, and **no** first-class continuations). User lambdas are $\lambda_l(u\ k)\ \mathit{call}$ (generalized to $\lambda_l(u_1 \dots u_r\ k)\ \mathit{call}$ in multi-argument CPS), continuation lambdas are $\lambda_\gamma(u)\ \mathit{call}$, user calls are $(f\ e\ q)^l$ (or $(f\ e_1 \dots e_r\ q)^l$), and continuation calls are $(q\ e)^\gamma$, where $f, e$ are user lambdas or user variables and $q$ is a continuation variable $k$ (`Var?(q)`), a continuation lambda (`Lam?(q)`), or `halt`.
- **Stack vs. heap classification (Def. 1.1, pp. 3–4; §3.2, §4.1, pp. 7–8):** Partition program labels according to their innermost enclosing user lambda; for a label $\psi$, $\mathrm{LV}(\psi)$ is the set of variables bound by the lambdas in $\psi$'s partition (for any in-scope user variable $v$ at call site $\psi$, $v \in \mathrm{LV}(\psi)$ iff $v$ is bound by the immediately enclosing user lambda or by a continuation lambda enclosing $\psi$ within it). At site $\psi$, a user variable $v$ is classified `S?(ψ, v)` if $v \in \mathrm{LV}(\psi)$ (looked up in the top stack frame $\mathit{tf}$), and `H?(ψ, v)` if $v \notin \mathrm{LV}(\psi)$ (it crosses a user-lambda boundary and is looked up in the abstract heap $h$). We write `H?` for the set of variables $v$ admitting at least one site $\psi$ with `H?(ψ, v)` (equivalently, variables occurring free inside some nested user lambda); only variables in `H?` need to be joined into $h$ on binding.
- **Initial state (pp. 5, 10, 16):** Execution starts at $\tilde{\mathcal{I}}(pr) = (pr, \{\lambda_{\mathrm{in}}\}, \emptyset)$ (the local projection of $\hat{\mathcal{I}}(pr) = (pr, \{\lambda_{\mathrm{in}}\}, \mathit{halt}, \langle\rangle, \emptyset)$, where $\lambda_{\mathrm{in}}$ is a closed input user lambda passed to $pr$'s top-level user parameter).
- **Abstract domains & transitions (Fig. 4 p. 8, Fig. 7 p. 14, Fig. 8 p. 15):**
  - Abstract values $\hat{d} \in \widehat{\mathit{UClos}} = \mathcal{P}(\mathit{ULam})$; frames $\mathit{tf} \in \widehat{\mathit{Frame}} = \mathit{UVar} \to \widehat{\mathit{UClos}}$; heaps $h \in \widehat{\mathit{Heap}} = \mathit{UVar} \to \widehat{\mathit{UClos}}$.
  - Entry (`[UAE]`): binding a user parameter $u$ sets $\mathit{tf}[u \mapsto \hat{d}]$ and joins $h' = h \sqcup [u \mapsto \hat{d}]$ if $u \in H?$ (otherwise $h' = h$).
  - Continuation entry (`[CAE]`): binding a continuation parameter $u$ updates $\mathit{tf}' = \mathit{tf}[u \mapsto \hat{d}]$ and joins $h' = h \sqcup [u \mapsto \hat{d}]$ if $u \in H?$ (otherwise $h' = h$).
  - **Inner continuation call (`Inner-CEval`, Fig. 8 line 6, p. 15):** On $\llbracket((\lambda_\gamma(u)\ \mathit{call})\ e)^{\gamma'}\rrbracket$, evaluate $\hat{d} = \tilde{\mathcal{A}}_u(e, \gamma', \mathit{tf}, h)$ and propagate $(\tilde{\xi}_1, (\llbracket(\lambda_\gamma(u)\ \mathit{call})\rrbracket, \hat{d}, \mathit{tf}, h))$.
  - **Stack filtering (`[UEA]` p. 8 & Fig. 8 line 31 p. 15):** On a non-tail user call $\llbracket(f\ e\ (\lambda_{\gamma_2}(u_2)\ \mathit{call}_2))^l\rrbracket$ returning from entry $\tilde{\xi}_3 = (\lambda_{l_3}, \hat{d}_3, h_2)$ with exit $\tilde{\xi}_4 = (\llbracket(k_4\ e_4)^{\gamma_4}\rrbracket, \mathit{tf}_4, h_4)$, `Update` computes $\hat{d} = \tilde{\mathcal{A}}_u(e_4, \gamma_4, \mathit{tf}_4, h_4)$ and sets:
    $$\mathit{tf} \leftarrow \begin{cases} \mathit{tf}_2[f \mapsto \{\lambda_{l_3}\}] & \text{if } S?(l_2, f), \\ \mathit{tf}_2 & \text{if } H?(l_2, f) \lor \mathrm{Lam}?(f), \end{cases}$$
    then propagates $(\tilde{\xi}_1, (\llbracket(\lambda_{\gamma_2}(u_2)\ \mathit{call}_2)\rrbracket, \hat{d}, \mathit{tf}, h_4))$.
  - **Tail calls (Fig. 8 lines 20–24, 19):** On a tail call $\llbracket(f\ e\ k)^l\rrbracket$, the pair $(\tilde{\xi}_1, \tilde{\xi}_2, \tilde{\xi}_3)$ is recorded in `TCallers`, and every summary $(\tilde{\xi}_3, \tilde{\xi}_4)$ propagates $(\tilde{\xi}_1, \tilde{\xi}_4)$ directly.
  - **Final states (Fig. 8 lines 34–35):** When $\tilde{\xi}_1 = \tilde{\mathcal{I}}(pr)$ and $\tilde{\xi}_2 = (\llbracket(k\ e)^\gamma\rrbracket, \mathit{tf}, h)$, `Final` receives $(\mathit{halt}, \tilde{\mathcal{A}}_u(e, \gamma, \mathit{tf}, h), \emptyset, h)$.
- **Upper-bound context:** Vardoulakis and Shivers (§5.5, p. 18) prove `CFA2` runs in $O(n^7 \cdot 2^{10n^2 + 6n})$ time (refined in Vardoulakis's 2012 dissertation, §4.6 & App. B, to $O(n^8 \cdot 2^{9n^2 + 3n})$, which also adds a $2^n$-frame example without stack filtering, Fig. 4.10, without proving a complexity-theoretic lower bound). In multi-argument CPS of total size $n$ and maximum arity $r \le n$, $|\widehat{\mathit{UApply}}| \le n \cdot 2^{n r} \cdot 2^{n^2} \le n \cdot 2^{2n^2}$, so multi-argument `CFA2` remains in `EXPTIME`.
- **Soundness and completeness (Theorems 5.3–5.4, p. 18):** Summarization computes the exact reachable local projections $|\hat{\xi}|_{al}$ of the abstract semantics of Fig. 4, including `Final`.

---

## 2. Theorem 1 — Strict 1-User-Argument Fig. 4 `CFA2` Is `NP`-Hard

**Theorem 1.** *Let $\mathrm{CFA2}_1$ be the decision problem: given a finite, acyclic, alphatized, closed CPS program $pr \in \mathrm{Program} ::= \mathit{ULam}$ in the strictly one-user-argument calculus of Fig. 1 / Fig. 4 / Fig. 8 (zero `define`/`letrec`, zero `if`, zero primitives, zero multi-argument user lambdas), decide whether `Final` is nonempty (equivalently, whether the designated final continuation call is reachable in `Seen`). Then $3\text{-SAT} \le_m^P \mathrm{CFA2}_1$ via a deterministic polynomial-time reduction producing a program of AST size $O(n + m)$ for a formula with $n$ variables and $m$ clauses. Hence $\mathrm{CFA2}_1$ is `NP`-hard, cannot be solved in polynomial time unless $\mathrm{P} = \mathrm{NP}$, and requires $2^{\Omega(N)}$ time on programs of AST size $N$ under `ETH`.*

### Proof

Construct six finite, closed (except $\lambda_{\mathrm{clos}}$, which references $f_m$ lexically inside $\lambda_{\mathrm{merger}}$), strictly one-user-argument user lambdas with pairwise-distinct labels and variable names:
$$\begin{aligned}
\lambda_d &= (\lambda (u_d\ k_d)\ (k_d\ u_d)), &
\lambda_{d'} &= (\lambda (u_{d'}\ k_{d'})\ (k_{d'}\ u_{d'})), \\
\lambda_{\mathrm{ok}} &= (\lambda (u_{\mathrm{ok}}\ k_{\mathrm{ok}})\ (k_{\mathrm{ok}}\ \lambda_{d'})), &
\lambda_\omega &= (\lambda (u_\omega\ k_\omega)\ (u_\omega\ u_\omega\ k_\omega)), \\
\lambda_{\mathrm{merger}} &= (\lambda (f_m\ k_m)\ (k_m\ \lambda_{\mathrm{clos}})), &
\lambda_{\mathrm{clos}} &= (\lambda (d_{\mathrm{cl}}\ k_{\mathrm{cl}})\ (k_{\mathrm{cl}}\ f_m)).
\end{aligned}$$
Here $\lambda_{d'}$ is syntactically nested inside $\lambda_{\mathrm{ok}}$ and $\lambda_{\mathrm{clos}}$ is syntactically nested inside $\lambda_{\mathrm{merger}}$; $\lambda_\omega$ is the finite self-application combinator (no cyclic AST reference, and `S?(u_ω)`). Note that both $\lambda_d$ and $\lambda_{d'}$ behave identically as the identity combinator $(u\ k) \mapsto (k\ u)$. Identify truth values with singleton closures via `TRUE` $= \{\lambda_{\mathrm{ok}}\}$ and `FALSE` $\in \{\{\lambda_d\}, \{\lambda_{d'}\}\}$. Check the exact straight-line Boolean identities on any singletons $a, b \in \{\lambda_{\mathrm{ok}}, \lambda_d, \lambda_{d'}\}$:
- $\mathrm{NOT}(a) \equiv (a\ \lambda_{\mathrm{ok}})$: $(\lambda_{\mathrm{ok}}\ \lambda_{\mathrm{ok}}) \to \lambda_{d'}$ (`FALSE`), $(\lambda_d\ \lambda_{\mathrm{ok}}) \to \lambda_{\mathrm{ok}}$ (`TRUE`), and $(\lambda_{d'}\ \lambda_{\mathrm{ok}}) \to \lambda_{\mathrm{ok}}$ (`TRUE`).
- $\mathrm{NOR}(a, b) \equiv (b\ (a\ \lambda_{\mathrm{ok}}))$:
  - if $a = \lambda_{\mathrm{ok}}$ (`TRUE`), then $(a\ \lambda_{\mathrm{ok}}) = \lambda_{d'}$, and $(b\ \lambda_{d'}) = \lambda_{d'}$ (`FALSE`) for all $b \in \{\lambda_{\mathrm{ok}}, \lambda_d, \lambda_{d'}\}$;
  - if $a \in \{\lambda_d, \lambda_{d'}\}$ (`FALSE`), then $(a\ \lambda_{\mathrm{ok}}) = \lambda_{\mathrm{ok}}$, and $(b\ \lambda_{\mathrm{ok}}) = \mathrm{NOT}(b)$.
  Thus `(TRUE, TRUE), (TRUE, FALSE), (FALSE, TRUE) ↦ FALSE` and `(FALSE, FALSE) ↦ TRUE`.
- **Finite divergence guard:** For $o \in \{\lambda_{\mathrm{ok}}, \lambda_{d'}\}$, let $\mathrm{chk} \leftarrow (o\ \lambda_\omega)$ and then call $(\mathrm{chk}\ \mathrm{chk})$:
  - if $o = \lambda_{\mathrm{ok}}$ (`TRUE`), then $\mathrm{chk} = \lambda_{d'}$, and $(\lambda_{d'}\ \lambda_{d'})$ returns $\lambda_{d'}$ (continuing to the next clause);
  - if $o = \lambda_{d'}$ (`FALSE`), then $\mathrm{chk} = \lambda_\omega$, and $(\lambda_\omega\ \lambda_\omega)$ enters $(\lambda_\omega, \{\lambda_\omega\}, h)$ whose sole transition is a tail call back to $(\lambda_\omega, \{\lambda_\omega\}, h)$ forever, never producing any `Summary` entry (so its continuation is never entered along this branch).

Given a $3\text{-CNF}$ instance $\varphi(x_1, \dots, x_n) = \bigwedge_{j=0}^{m-1} (\ell_{j,0} \vee \ell_{j,1} \vee \ell_{j,2})$, construct the single-root finite AST $pr = \lambda_{\mathrm{top}}(\mathit{arg}_{\mathrm{top}}, k_{\mathrm{top}})$ whose body uses **Fig. 8 `Inner-CEval`** continuation calls (abbreviating `bind v = ulam in body` for `((λ (v) body) ulam)`) followed by a single chain of non-tail user calls sequenced by nested continuation lambdas (abbreviating `let v = (f e) in body` for `(f e (λ (v) body))`), with pairwise-distinct labels at every expression node and pairwise-distinct bound variable names:

0. **Combinator bindings (once, via `Inner-CEval`):**
   $$v_d = \lambda_d, \qquad v_{\mathrm{ok}} = \lambda_{\mathrm{ok}}, \qquad v_\omega = \lambda_\omega, \qquad v_{\mathrm{merger}} = \lambda_{\mathrm{merger}}.$$
1. **Heap merger (Dubé's gadget, p. 18):**
   $$\mathit{ig}_m \leftarrow (v_{\mathrm{merger}}\ v_{\mathrm{ok}}), \qquad \mathit{clos} \leftarrow (v_{\mathrm{merger}}\ v_d).$$
2. **Variable nondeterminism, stack-filter splitting, and negation (three sequential loops over $i = 1, \dots, n$):**
   - First, for $i = 1, \dots, n$: bind $x_i \leftarrow (\mathit{clos}\ v_d)$.
   - Next, for $i = 1, \dots, n$: dummy split call $\mathit{sp}_i \leftarrow (x_i\ v_d)$.
   - Next, for $i = 1, \dots, n$: negation $\mathit{nx}_i \leftarrow (x_i\ v_{\mathrm{ok}})$.
3. **Clause checks (for $j = 0, \dots, m - 1$, where $C_j = (\ell_{j,0} \vee \ell_{j,1} \vee \ell_{j,2})$):**
   - For $r \in \{0, 1, 2\}$, bind $q_{j,r} \leftarrow (v_d\ s_{j,r})$, where $s_{j,r} = x_v$ if $\ell_{j,r} = +v$ and $s_{j,r} = \mathit{nx}_v$ if $\ell_{j,r} = \neg v$.
   - Compute:
     $$\begin{aligned}
     x_{1,j} &\leftarrow (q_{j,0}\ v_{\mathrm{ok}}), &
     n_{12,j} &\leftarrow (q_{j,1}\ x_{1,j}), &
     n_{123,j} &\leftarrow (q_{j,2}\ n_{12,j}), \\
     o_{123,j} &\leftarrow (n_{123,j}\ v_{\mathrm{ok}}), &
     \mathit{chk}_j &\leftarrow (o_{123,j}\ v_\omega), &
     \mathit{ig}_{c,j} &\leftarrow (\mathit{chk}_j\ \mathit{chk}_j).
     \end{aligned}$$
4. **Termination:** After clause $m - 1$, return $(k_{\mathrm{top}}\ v_d)$.

Invoke $pr = \lambda_{\mathrm{top}}$ from $\tilde{\mathcal{I}}(pr) = (\lambda_{\mathrm{top}}, \{\lambda_{\mathrm{in}}\}, \emptyset)$ (where $\lambda_{\mathrm{in}}$ is a closed dummy input lambda bound to unused $\mathit{arg}_{\mathrm{top}}$ per pp. 5, 10, 16, with top-level continuation `halt`).

**Heap classification (Def. 1.1).** Only $f_m$ appears free inside any user lambda ($\lambda_{\mathrm{clos}}$), so the unique site-variable pair with `H?(ψ, v)` is the return expression `(k_cl f_m)` inside $\lambda_{\mathrm{clos}}$ paired with $f_m$. Every variable bound in $\lambda_{\mathrm{top}}$'s continuation chain ($\mathit{arg}_{\mathrm{top}}, v_d, v_{\mathrm{ok}}, v_\omega, v_{\mathrm{merger}}, \mathit{ig}_m, \mathit{clos}, x_i, \mathit{sp}_i, \mathit{nx}_i, q_{j,r}, x_{1,j}, n_{12,j}, n_{123,j}, o_{123,j}, \mathit{chk}_j, \mathit{ig}_{c,j}$) and every parameter of $\lambda_d, \lambda_{d'}, \lambda_{\mathrm{ok}}, \lambda_\omega, \lambda_{\mathrm{clos}}$ belongs to $\mathrm{LV}(\psi)$ at every reference site $\psi$. Therefore literally `H? = {f_m}` and every other variable is `S?` everywhere it is used.

**Exact invariant and correctness.**
1. The four `Inner-CEval` bindings populate $\mathit{tf}$ with singletons $v_d = \{\lambda_d\}$, $v_{\mathrm{ok}} = \{\lambda_{\mathrm{ok}}\}$, $v_\omega = \{\lambda_\omega\}$, and $v_{\mathrm{merger}} = \{\lambda_{\mathrm{merger}}\}$ while keeping $h = \emptyset$. Call 1 executes $\lambda_{\mathrm{merger}}(\lambda_{\mathrm{ok}})$ with $h = \emptyset$, setting $h_1 = [f_m \mapsto \{\lambda_{\mathrm{ok}}\}]$ and returning $\{\lambda_{\mathrm{clos}}\}$ to $\mathit{ig}_m$. Call 2 executes $\lambda_{\mathrm{merger}}(\lambda_d)$ with $h_1$, joining $f_m$ to produce $h^\star = [f_m \mapsto \{\lambda_d, \lambda_{\mathrm{ok}}\}]$ and returning $\{\lambda_{\mathrm{clos}}\}$ to $\mathit{clos}$. None of $\lambda_d, \lambda_{d'}, \lambda_{\mathrm{ok}}, \lambda_\omega, \lambda_{\mathrm{clos}}$ modifies $h$, so every subsequent state has heap $h^\star$.
2. In the first loop ($i = 1, \dots, n$), calling $(\mathit{clos}\ v_d)$ reads $h^\star(f_m) = \{\lambda_d, \lambda_{\mathrm{ok}}\}$ and binds $\mathit{tf}[x_i] = \{\lambda_d, \lambda_{\mathrm{ok}}\}$.
3. In the second loop ($i = 1, \dots, n$), each split call $(x_i\ v_d)$ invokes both $\lambda_{\mathrm{ok}}(\lambda_d)$ (returning $\{\lambda_{d'}\}$) and $\lambda_d(\lambda_d)$ (returning $\{\lambda_d\}$) with heap $h^\star$. Because `S?(l, x_i)` holds at that call site, `Update` (Fig. 8, line 31) strongly updates $\mathit{tf}[x_i]$ to $\{\lambda_{\mathrm{ok}}\}$ on the first return and $\{\lambda_d\}$ on the second return. Thus, after all $n$ splits, the reachable continuation-entry states entering the negation loop are in exact bijection with truth assignments $\sigma \in \{\lambda_{\mathrm{ok}}, \lambda_d\}^n$, each carrying a distinct frame $\mathit{tf}_\sigma$ with $\mathit{tf}_\sigma[x_i] = \{\sigma(x_i)\}$ for all $i$.
4. Because each caller entry $(\tilde{\xi}_1, \tilde{\xi}_2)$ stored in `Callers` preserves its own frame $\mathit{tf}_2$, sharing summaries of $\lambda_d, \lambda_{d'}, \lambda_{\mathrm{ok}}, \lambda_\omega$ across different assignments never joins distinct frames $\mathit{tf}_\sigma$ and $\mathit{tf}_{\sigma'}$ ($\sigma \neq \sigma'$).
5. Along the continuation chain for a fixed $\sigma$:
   - In the third loop, every $\mathit{nx}_i$ receives the singleton $\{\mathrm{NOT}(\sigma(x_i))\} \subseteq \{\lambda_{\mathrm{ok}}, \lambda_{d'}\}$.
   - For each clause $C_j$, each $q_{j,r}$ receives the singleton $\{\sigma(\ell_{j,r})\} \subseteq \{\lambda_{\mathrm{ok}}, \lambda_d, \lambda_{d'}\}$ (since $\lambda_d$ is the identity combinator).
   - By exact evaluation on singletons over `TRUE` $= \{\lambda_{\mathrm{ok}}\}$ and `FALSE` $\in \{\{\lambda_d\}, \{\lambda_{d'}\}\}$:
     - $x_{1,j}$ encodes $\neg \sigma(\ell_{j,0})$,
     - $n_{12,j}$ encodes $\neg \sigma(\ell_{j,0}) \wedge \neg \sigma(\ell_{j,1})$,
     - $n_{123,j}$ encodes $\neg \sigma(\ell_{j,0}) \wedge \neg \sigma(\ell_{j,1}) \wedge \neg \sigma(\ell_{j,2})$,
     - $o_{123,j}$ equals $\{\lambda_{\mathrm{ok}}\}$ if $\sigma \models C_j$ and $\{\lambda_{d'}\}$ if $\sigma \not\models C_j$.
   - If $\sigma \models C_j$, then $o_{123,j} = \{\lambda_{\mathrm{ok}}\}$, so $\mathit{chk}_j = \{\lambda_{d'}\}$ and $(\mathit{chk}_j\ \mathit{chk}_j)$ returns $\{\lambda_{d'}\}$, advancing $\mathit{tf}_\sigma$ to clause $C_{j+1}$.
   - If $\sigma \not\models C_j$, then $o_{123,j} = \{\lambda_{d'}\}$, so $\mathit{chk}_j = \{\lambda_\omega\}$ and $(\mathit{chk}_j\ \mathit{chk}_j)$ enters $(\lambda_\omega, \{\lambda_\omega\}, h^\star)$, whose sole transition is a tail call back to itself; it inserts no pair into `Summary`, so no continuation state for clause $C_{j+1}$ is propagated from $\mathit{tf}_\sigma$.
6. Therefore `Final` contains $(\mathit{halt}, \{\lambda_d\}, \emptyset, h^\star)$ (and is nonempty) if and only if there exists $\sigma \in \{\lambda_{\mathrm{ok}}, \lambda_d\}^n$ satisfying every clause $C_j$, i.e., iff $\varphi \in 3\text{-SAT}$.

**Complexity and `ETH` consequence.** The generated single-root finite AST contains $6$ constant-size combinators, $1$ wrapper $\lambda_{\mathrm{top}}$, $4$ `Inner-CEval` bindings, $2$ merger calls, $3n$ initialization/split/negation calls, $9m$ clause calls, and $1$ final continuation call — total **AST size** (number of expressions/variables, matching §5.5's parameter $n$) $N = O(n + m)$, built in deterministic polynomial time (bit-string encoding with $O(n + m)$ distinct labels/variables is $O((n + m)\log(n + m))$). Under `ETH` (together with the Sparsification Lemma, Impagliazzo–Paturi–Zane 2001), $3\text{-SAT}$ has no $2^{o(n + m)}$-time algorithm, so $\mathrm{CFA2}_1$ requires $2^{\Omega(N)}$ time.

**Remark on variants.** Because $h^\star$ is reached monotonically after the two initial merger calls and never changes thereafter (and the first call's return value is ignored), Theorem 1 also holds under the **global heap** variant of §5.5 (p. 19). It relies essentially on **stack filtering** (`S?` strong update); §4 verifies that disabling stack filtering on `UNSAT1` yields a spurious `Final` state (`no_sf=1`). $\square$

---

## 3. Theorem 2 — Multi-Argument CPS `CFA2` Is `EXPTIME`-Complete

**Theorem 2.** *Let $\mathrm{CFA2}_{\mathrm{multi}}$ be the decision problem: given a closed multi-argument CPS program (the language of §3.1, §4.2, §5.2, §5.5, and §6 of Vardoulakis and Shivers 2011) and a distinguished user lambda $\lambda_T$, decide whether $(\mathit{halt}, \{\lambda_T\}, \emptyset, \emptyset) \in \mathrm{Final}$ (equivalently, whether $\lambda_T$ flows to the program's final return value). Then $\mathrm{CFA2}_{\mathrm{multi}}$ is **`EXPTIME`-complete** (and hence unconditionally not in $\mathrm{P}$). Moreover, the hard instances have $H? = \emptyset$ (zero heap variables, $h = \emptyset$ everywhere) and singleton bindings in every reachable frame, so `EXPTIME`-completeness holds simultaneously with or without stack filtering, with per-state or global abstract heaps, and with summary reuse.*

### Proof

**Membership in `EXPTIME`.** For a multi-argument CPS program of total AST size $n$ and maximum user-lambda arity $r \le n$ (and at most $n$ variables total), $|\widehat{\mathit{UClos}}| \le 2^n$, $|\widehat{\mathit{Frame}}| \le 2^{n^2}$, $|\widehat{\mathit{Heap}}| \le 2^{n^2}$, $|\widehat{\mathit{UApply}}| \le n \cdot 2^{nr} \cdot 2^{n^2} \le n \cdot 2^{2n^2}$, and $|\widehat{\mathit{CApply}}| \le n \cdot 2^n \cdot 2^{n^2} \cdot 2^{n^2}$. Hence $|\mathit{Seen}| \le |\widehat{\mathit{UApply}}| \cdot |\widehat{\mathit{State}}| = 2^{O(n^2)}$, and the workset algorithm of Fig. 8 runs in $2^{O(n^2)} \subseteq \mathrm{EXPTIME}$.

**`EXPTIME`-hardness.** By Chandra–Kozen–Stockmeyer (1981), $\mathrm{EXPTIME} = \mathrm{ASPACE}(n)$. Fix any language $L \in \mathrm{EXPTIME}$ and a constant $c \ge 1$ and alternating Turing machine $M$ deciding $L$ in space $s = c \cdot |w|$ on input $w$ of length $n_0 = |w|$ (assume $n_0 \ge 1$; handle $n_0 = 0$ by table lookup).

Without loss of generality, normalize $M$ so that:
1. $M$ uses a single tape of $s = c \cdot n_0$ cells (initialized to $w \cdot \sqcup^{s - n_0}$, head at cell $0$, initial state $q_0$), with disjoint state partition $Q = Q_\exists \sqcup Q_\forall \sqcup Q_{\mathrm{acc}} \sqcup Q_{\mathrm{rej}}$.
2. Every non-halting configuration has **exact** branching factor $2$ (duplicate transitions for deterministic steps; replace higher-arity branching by constant-depth binary choice trees).
3. Encode a raw configuration $(q, \mathrm{head}, \mathrm{tape})$ in $K = \lceil \log_2 |Q| \rceil + \max(1, \lceil \log_2 s \rceil) + s \lceil \log_2 |\Gamma| \rceil = O(n_0)$ bits. Since there are at most $2^K$ distinct raw configurations, any minimal-size (minimum total number of nodes) finite accepting computation tree rooted at a configuration contains no repeated raw configuration along any root-to-leaf path (replacing a repeated subtree by the lower occurrence strictly shrinks the total number of nodes), so its depth is at most $2^K - 1$.
4. Append a $K$-bit binary countdown clock $t \in \{0, \dots, 2^K - 1\}$, forming an $N$-bit vector $\vec{b} = (b_1, \dots, b_N)$ with $N = 2K = O(n_0)$. Define the initial vector $\vec{b}_{\mathrm{init}}$ with $(q_0, 0, w \cdot \sqcup^{s - n_0}, 2^K - 1)$.

**Zero-heap Boolean combinators.** Define two closed two-argument user lambdas:
$$\lambda_T = (\lambda (t_a\ f_a\ k_{ta})\ (k_{ta}\ t_a)), \qquad \lambda_F = (\lambda (t_b\ f_b\ k_{tb})\ (k_{tb}\ f_b)).$$
Given formal variables $T, F$ bound to $\{\lambda_T\}, \{\lambda_F\}$ respectively, on singleton arguments $x, y \in \{\lambda_T, \lambda_F\}$ (and any two user lambdas $g_1, g_2$ for dispatch), straight-line non-tail calls compute exact Boolean gates and conditional dispatch with zero heap writes:
$$\begin{aligned}
\mathrm{NOT}_{T,F}(x) &\equiv (x\ F\ T), &
\mathrm{OR}_{T}(x, y) &\equiv (x\ T\ y), \\
\mathrm{AND}_{F}(x, y) &\equiv (x\ y\ F), &
\mathrm{IF}(x, g_1, g_2) &\equiv (x\ g_1\ g_2).
\end{aligned}$$

**Polynomial-size transition circuits in CPS.** Since $Q$ and $\Gamma$ are fixed constants and $s, K = O(n_0)$, there are deterministic polynomial-time constructible, straight-line Boolean circuits (using $\mathrm{NOT}_{T,F}$, $\mathrm{OR}_T$, $\mathrm{AND}_F$, each compiled to $1$ non-tail continuation call with local variables and formal parameters $T, F$) of size $O(n_0^2)$ implementing:
- `is_halting_{T,F}(b)`: outputs $T$ iff $q \in Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}$ or $t = 0$;
- `is_accepting_{T,F}(b)`: outputs $T$ iff $q \in Q_{\mathrm{acc}}$;
- `is_forall_{T,F}(b)`: outputs $T$ iff $q \in Q_\forall$;
- `succ_0_{T,F}(b)` and `succ_1_{T,F}(b)`: output $N$-bit vectors encoding the two successor raw configurations (first reading the symbol under the head via an $O(s \log s)$-gate multiplexer $\bigvee_{j=0}^{s-1} ([\mathrm{head} = j] \land \mathrm{tape}[j])$, computing the next $\lceil \log_2 |Q| \rceil$-bit control state via an $O(1)$-gate lookup on $(q, \text{scanned symbol}, \text{branch})$ and the updated $\max(1, \lceil \log_2 s \rceil)$-bit head index in $O(\log s)$ gates, and for each tape cell $j \in \{0, \dots, s-1\}$ comparing the head index to $j$ in $O(\log s)$ gates to update cell $j$ if equal and copy otherwise, all in $O(n_0 \log n_0) \subseteq O(n_0^2)$ gates) together with the decremented $K$-bit clock $t - 1$ (computed by a ripple-borrow subtractor in $O(K)$ gates).

**Finite acyclic `CFA2` program ($H? = \emptyset$, zero `define`/`letrec`).** Pass five extra formal parameters $(s, \mathit{lf}, \mathit{nd}, T, F)$ for self-recursion, dispatch targets, and truth values (uniform arity $N + 5$, with pairwise-distinct alphatized parameter names at every lambda) to three closed user lambdas:
1. $\lambda_{\mathrm{leaf}}(s_l, \mathit{lf}_l, \mathit{nd}_l, T_l, F_l, b_{l,1}, \dots, b_{l,N}, k_{\mathrm{lf}})$: evaluates `acc ← is_accepting_{T_l,F_l}(b_l)` and returns `(k_lf acc)`.
2. $\lambda_{\mathrm{node}}(s_n, \mathit{lf}_n, \mathit{nd}_n, T_n, F_n, b_{n,1}, \dots, b_{n,N}, k_{\mathrm{nd}})$:
   - evaluates `c0_1..c0_N ← succ_0_{T_n,F_n}(b_n)` and `c1_1..c1_N ← succ_1_{T_n,F_n}(b_n)`;
   - makes two **non-tail** recursive calls `r0 ← (s_n s_n lf_n nd_n T_n F_n c0_1 ... c0_N)` and `r1 ← (s_n s_n lf_n nd_n T_n F_n c1_1 ... c1_N)`;
   - evaluates `is_all ← is_forall_{T_n,F_n}(b_n)`, `r_and ← AND_{F_n}(r0, r1)`, `r_or ← OR_{T_n}(r0, r1)`, `res ← (is_all r_and r_or)`;
   - returns `(k_nd res)`.
3. $\lambda_{\mathrm{step}}(s_s, \mathit{lf}_s, \mathit{nd}_s, T_s, F_s, b_{s,1}, \dots, b_{s,N}, k_{\mathrm{st}})$: evaluates `hflag ← is_halting_{T_s,F_s}(b_s)`, `disp ← (hflag lf_s nd_s)`, and **tail-calls** `(disp s_s lf_s nd_s T_s F_s b_{s,1} ... b_{s,N} k_st)`.
4. $\lambda_{\mathrm{top}}(\mathit{arg}_{\mathrm{top}}, k_{\mathrm{top}})$: binds the five closed combinators **once** via Fig. 8 `Inner-CEval` continuation calls:
   $$v_T = \lambda_T, \quad v_F = \lambda_F, \quad v_{\mathrm{leaf}} = \lambda_{\mathrm{leaf}}, \quad v_{\mathrm{node}} = \lambda_{\mathrm{node}}, \quad v_{\mathrm{step}} = \lambda_{\mathrm{step}},$$
   evaluates `ans ← (v_step v_step v_leaf v_node v_T v_F b_init_1 ... b_init_N)` (where each `b_init_i` is $v_T$ or $v_F$), and returns `(k_top ans)`.

Start execution from $\tilde{\mathcal{I}}(pr) = (\lambda_{\mathrm{top}}, \{\lambda_{\mathrm{in}}\}, \emptyset)$ (where $\lambda_{\mathrm{in}}$ is a closed dummy input lambda bound to unused $\mathit{arg}_{\mathrm{top}}$ per pp. 5, 10, 16, with top-level continuation `halt`, so even $\lambda_{\mathrm{top}}$'s own frame binds every variable to a singleton).

**Exactness proof (literal $H? = \emptyset$, all singletons).**
Each of $\lambda_T, \lambda_F, \lambda_{\mathrm{leaf}}, \lambda_{\mathrm{node}}, \lambda_{\mathrm{step}}$ is **completely closed** (every variable referenced inside it is bound either as its own formal parameter or by a continuation lambda nested within it), and every variable referenced in $\lambda_{\mathrm{top}}$ is bound by $\lambda_{\mathrm{top}}$ or its nested `Inner-CEval`/call continuation lambdas. The entire program is a single finite, acyclic, alphatized AST with zero `define`/`letrec` and pairwise-distinct labels. Therefore literally $H? = \emptyset$ under Definition 1.1, and $h = \emptyset$ in every reachable state.

Let $\mathrm{acc}_M(\vec{b}) \in \{\lambda_T, \lambda_F\}$ denote whether $M$ has a finite accepting computation tree of depth $\le t(\vec{b})$ from the raw configuration encoded by $\vec{b}$. Write $\vec{\pi} = (\{\lambda_{\mathrm{step}}\}, \{\lambda_{\mathrm{leaf}}\}, \{\lambda_{\mathrm{node}}\}, \{\lambda_T\}, \{\lambda_F\})$. We prove by strong induction on $t(\vec{b}) \in \{0, \dots, 2^K - 1\}$ that for any entry state $\tilde{\xi}_{\vec{b}} = (\lambda_{\mathrm{step}}, (\vec{\pi}, \{\beta_1\}, \dots, \{\beta_N\}), \emptyset)$ where each $\beta_i \in \{\lambda_T, \lambda_F\}$ encodes $b_i$:
- Every exit summary $(\tilde{\xi}_{\vec{b}}, \tilde{\xi}_4) \in \mathrm{Summary}$ returns the unique singleton $\{\mathrm{acc}_M(\vec{b})\}$ (and at least one such summary is generated), and every reachable frame inside the straight-line evaluation of $\tilde{\xi}_{\vec{b}}$ maps every variable in its domain to a singleton.

*Base / halting case:* Either $q(\vec{b}) \in Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}$ or $t(\vec{b}) = 0$. Each gate in `is_halting` runs on singleton arguments with $T_s = \{\lambda_T\}, F_s = \{\lambda_F\}$ and returns a unique singleton, so `hflag = {\lambda_T}`, `disp = {\lambda_leaf}`, and $\lambda_{\mathrm{step}}$ tail-calls only $\lambda_{\mathrm{leaf}}(\vec{\pi}, \vec{b})$. Then `is_accepting` returns the unique singleton $\{\lambda_T\}$ if $q(\vec{b}) \in Q_{\mathrm{acc}}$ and $\{\lambda_F\}$ otherwise. Note that a tree of depth $\le 0$ is accepting iff $q(\vec{b}) \in Q_{\mathrm{acc}}$; likewise a halting state accepts iff $q(\vec{b}) \in Q_{\mathrm{acc}}$. By the `TCallers` rule (Fig. 8, line 19), $\tilde{\xi}_{\vec{b}}$ obtains the unique return value $\{\mathrm{acc}_M(\vec{b})\}$.

*Inductive step:* $q(\vec{b}) \in Q_\exists \cup Q_\forall$ and $t(\vec{b}) \ge 1$. Then `hflag = {\lambda_F}`, `disp = {\lambda_node}`, and $\lambda_{\mathrm{step}}$ tail-calls only $\lambda_{\mathrm{node}}(\vec{\pi}, \vec{b})$. The straight-line circuits compute unique singleton vectors $\vec{c}_0 = \mathrm{succ}_0(\vec{b})$ and $\vec{c}_1 = \mathrm{succ}_1(\vec{b})$, both having clock $t(\vec{b}) - 1$. By the induction hypothesis, the two non-tail calls via $s_n = \{\lambda_{\mathrm{step}}\}$ passing $(\vec{\pi}, \vec{c}_0)$ and $(\vec{\pi}, \vec{c}_1)$ yield unique singleton summaries $r_0 = \{\mathrm{acc}_M(\vec{c}_0)\}$ and $r_1 = \{\mathrm{acc}_M(\vec{c}_1)\}$. Each caller entry in `Callers` retains its own frame holding the singleton $\vec{\pi}$ and $\vec{b}$ (no joining across different calls to $\lambda_{\mathrm{step}}$). Evaluating `is_all`, `AND(r0, r1)`, `OR(r0, r1)`, and `(is_all r_and r_or)` yields the unique singleton $\{\mathrm{acc}_M(\vec{c}_0) \wedge \mathrm{acc}_M(\vec{c}_1)\}$ if $q(\vec{b}) \in Q_\forall$, or $\{\mathrm{acc}_M(\vec{c}_0) \vee \mathrm{acc}_M(\vec{c}_1)\}$ if $q(\vec{b}) \in Q_\exists$ — which equals $\{\mathrm{acc}_M(\vec{b})\}$. By `TCallers`, $\tilde{\xi}_{\vec{b}}$ receives the unique return value $\{\mathrm{acc}_M(\vec{b})\}$.

Applying the claim to $\vec{b}_{\mathrm{init}}$ (clock $2^K - 1$) shows that `Final` equals $\{(\mathit{halt}, \{\lambda_T\}, \emptyset, \emptyset)\}$ if $w \in L$ (since every accepting run has a minimal-size winning tree of depth $\le 2^K - 1$), and $\{(\mathit{halt}, \{\lambda_F\}, \emptyset, \emptyset)\}$ if $w \notin L$.

**Size and variants.** The program AST size is $O(n_0^2)$ (polynomial in $|w|$: $O(n_0 \log n_0)$ constant-arity gates plus $O(1)$ calls of arity $N + 5 = O(n_0)$), constructible in deterministic polynomial time. Because $h = \emptyset$ and every local variable in every reachable frame is a singleton:
- `stack filtering` is never triggered (all `tf[f]` updates replace a singleton with itself), so the proof holds verbatim for the **no stack filtering** variant (§5.5, p. 19);
- `heap widening` / global heap is vacuous ($h = \emptyset$);
- `summary reuse` (§5.5, p. 19) is preserved because summaries already depend solely on $(\lambda_{\mathrm{step}}, \vec{b})$.
Hence $\mathrm{CFA2}_{\mathrm{multi}}$ is `EXPTIME`-complete, and since $\mathrm{P} \subsetneq \mathrm{EXPTIME}$, $\mathrm{CFA2}_{\mathrm{multi}}$ admits no polynomial-time algorithm unconditionally. $\square$

---

## 4. Computational Verification

Command (from the repository root):
```sh
.venv/bin/python -B -W error -u targets/vardoulakis-shivers-lmcs2011-cfa2-exp-lower-bound/verify.py
```

Verbatim output (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=7242 | CFA2_BOUNDS_OK n_checked=6 dube_frames=[2, 4, 8, 16, 32, 64]
CLEAN_VS11_CFA2_LB_OK UNARY_3SAT_SAT fin=1 gheap=1 max_arity=1 heap=['f_m'] seen=584 | UNARY_3SAT_UNSAT1 fin=0 gheap=0 no_sf=1 seen=192 | UNARY_3SAT_UNSAT2 fin=0 gheap=0 | UNARY_3SAT_UNSAT3 fin=0 gheap=0 | MULTI_ALT_ZERO_HEAP=['lam_F', 'lam_F', 'lam_T', 'lam_T'] no_stack_filter=['lam_F', 'lam_F', 'lam_T', 'lam_T'] gheap=['lam_F', 'lam_F', 'lam_T', 'lam_T'] | MULTI_ALT3_ZERO_HEAP=['lam_F', 'lam_F', 'lam_F', 'lam_T', 'lam_F', 'lam_T', 'lam_F', 'lam_T'] singletons=OK | ALL_CHECKS_PASSED
```

AST self-audit metadata for `verify.py` (`830` lines):
- `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']` (`USub` used only for negative integer clause literals such as `-1`, `-2`, `-3`), `fconsts=[]`, `open_calls=[7]` (single `open` call in `ast_self_audit`), `nodes=7242`.
- Audited keyword occurrences in `verify.py`: strict word-boundary hits `L7` (`open` call), `L13`–`L21` (`banned` string set listing `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__`), `L33` (`(float, complex)` tuple in `isinstance`), `L40` (`"open"` attribute check), and `L43` (`"open"` func-id check) — all inside `ast_self_audit`. Substring-only occurrences: `L23`/`L44`–`L45` (`open_calls` counter/assert) and `L253`/`L284`/`L331`/`L332`/`L365`/`L369` (user-defined helper `eval_u`, not builtin `eval`).

What `verify.py` checks:
- Exact §5.5 (p. 18) exponent tuples across $n = 1..6$ and Dubé's $2^n$ frame-splitting counts `[2, 4, 8, 16, 32, 64]`.
- Strict single-root finite, acyclic, alphatized CPS AST validation (`validate_and_analyze_ast`: pairwise-distinct labels, distinct bound variable names, no unbound variables, strict Fig. 1 p. 3 no-first-class-control check `kscope = {kparam}`, exact arity bounds, and literal Definition 1.1 `LV(ψ)`/`S?(ψ, v)`/`H?(ψ, v)` computation) with Fig. 8 line 6 `Inner-CEval` execution and VoR pp. 5/10/16 singleton initial state $\tilde{\mathcal{I}}(pr)$ in `run_cfa2`.
- Exact execution of the Theorem 1 strictly-unary Fig. 1 AST (`max_arity=1`, finite $\lambda_\omega$, `Inner-CEval` bindings, `heap=['f_m']`, unique `heap_sites` pair) on four `3-SAT` instances: `SAT` (`fin=1`, `gheap=1`, `seen=584`), `UNSAT1` (`fin=0`, `gheap=0`, `seen=192`, plus spurious `no_sf=1` when stack filtering is disabled), `UNSAT2` (`fin=0`, `gheap=0`), and full 8-clause 3-variable `UNSAT3` (`fin=0`, `gheap=0`).
- Exact execution of the Theorem 2 finite 5-parameter self-passing multi-argument AST (`heap_vars = ∅`, `heap_sites = ∅`, plus `assert_zero_heap_and_singletons(seen)` verifying $h = \emptyset$ and singleton bindings on every reachable state) on (a) a shared-subproblem 2-bit alternating machine across all 4 leaf valuations (`['lam_F', 'lam_F', 'lam_T', 'lam_T']`) and (b) a strictly non-degenerate 3-leaf alternating machine computing `(b_0 ∨ b_1) ∧ b_2` across all 8 valuations (`['lam_F', 'lam_F', 'lam_F', 'lam_T', 'lam_F', 'lam_T', 'lam_F', 'lam_T']`), each under per-state heap (`stack_filter=True`), `stack_filter=False`, and `global_heap=True`.

---

## 5. Scope and Non-Claims

- **Unary vs. multi-argument distinction:** Theorem 1 proves strict **one-user-argument** Fig. 4 `CFA2` is **`NP`-hard** ($2^{\Omega(N)}$ under `ETH`); whether strict one-user-argument Fig. 4 `CFA2` is **`EXPTIME`-hard** remains **open** (currying $N$ arguments into one-argument lambdas would push parameters into the heap). Theorem 2 proves **multi-argument** CPS `CFA2` (§3/§5.5/§6) is unconditionally **`EXPTIME`-complete**.
- **Variants not resolved here:** The unary `no-stack-filtering` variant (Theorem 1 uses stack filtering; Theorem 2 does not), timestamped heap-widening approximations aiming for `PTIME`, and data-structure optimizations for `Seen` (noted in §5.5 p. 19) are not separately classified beyond the remarks in §§2–3.
- **Verification scope:** `verify.py` tests finite concrete instances of both reductions (plus §5.5 exponent arithmetic and Dubé splitting for $n = 1..6$); it is not a mechanized proof of the general reductions.
- **Review status:** This proof and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
