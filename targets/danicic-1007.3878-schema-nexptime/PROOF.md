# Proof: $\mathrm{SED}$ Is $\mathsf{NEXPTIME}$-Complete and $\mathrm{SAD}$ Is $\mathsf{coNEXPTIME}$-Complete for Equality-Assignment Program Schemas with Unbounded Predicate Arity

- **Status:** `screened` (`scout-3`, complete self-contained proof + zero-float `verify.py`; **held for Gate 1/2 + Pro audit — no Pro audit invoked**)
- **Target:** `targets/danicic-1007.3878-schema-nexptime/` (`arXiv:1007.3878v4` / *ACM Trans. Comput. Logic* **13**(2), Art. 15, Apr 2012, `doi:10.1145/2159531.2159537`; **16.4 yrs**)
- **Date:** `2026-12-21T15:40:46Z`

## Main Theorem

**Theorem.** Consider the class of program schemas (Definition `struc.sch.def` of `arXiv:1007.3878v4`) whose assignments are all equality assignments ($y := x$). With predicate arity unbounded (and allowing arbitrary sequences, `if`, `while`, `⊔`, `Ω`, and concurrency `‖`):
1. $\mathrm{SED}_S(f, v, l)$ is **$\mathsf{NEXPTIME}$-complete** under deterministic polynomial-time many-one reductions.
2. $\mathrm{SAD}_S(f, v, l)$ is **$\mathsf{coNEXPTIME}$-complete** under deterministic polynomial-time many-one reductions.

Moreover, both lower bounds hold already for **sequential deterministic-syntax schemas** using only `skip`, equality assignments `y := x`, `if p(x) then T₁ else T₂`, and `while q(y) do T` (no concurrency `‖`, no `⊔`, no `Ω`), with query vertex **$l = \mathrm{end}$**, and using only a **constant number of predicate symbols** (of arity at most $2n$).

*(This settles the unbounded-arity complexity of equality-assignment schemas left between Theorem `pspace.all.eq.sed.thm` (`PSPACE` for constant predicate arity) and Theorem `hardness.pspace.sed.thm` (`PSPACE`-hard without arity bound) in Danicic–Hierons–Laurence, *ACM Trans. Comput. Logic* **13**(2), Art. 15, 2012.)*

---

## 1. Membership ($\mathrm{SED} \in \mathsf{NEXPTIME}$, $\mathrm{SAD} \in \mathsf{coNEXPTIME}$)

Let $(S, f, v, l)$ be an input instance of encoding length $N := |S| + |f| + |v| + |l|$, where $S$ has only equality assignments. Let $\mathcal{V}_S$ and $\mathcal{P}_S$ be the finite sets of variables and predicate symbols occurring in $S$. Clearly $|\mathcal{V}_S| \le N$, $|\mathcal{P}_S| \le N$, and $\mathrm{arity}(p) \le N$ for every $p \in \mathcal{P}_S$ (each argument variable is explicitly listed in $S$).

### Lemma 1 (Flowchart Size Bound)
$|\mathrm{vertices}(\mathcal{G}(S))| \le 8^{|S|}$ for every schema $S$ of encoding length $|S| \ge 1$.

*Proof.* By structural induction on `struc.sch.def` (using `cncurr.acm.tex` L906–908 for concurrency):
- Base (`l: skip`, `l: y := x`): $|\mathrm{vertices}(\mathcal{G}(S))| \le 3 \le 8^1 \le 8^{|S|}$.
- Sequence / `if` / `⊔` / `while` / `Ω` combining subschemas $S_1, \dots, S_m$ (with $|S| \ge 1 + \sum_{j=1}^m |S_j|$): $|\mathrm{vertices}(\mathcal{G}(S))| \le 3 + \sum_{j=1}^m 8^{|S_j|} \le 8^{1 + \sum_j |S_j|} \le 8^{|S|}$. *(Check: for $m = 1$, $3 + 8^a \le 8^{a+1}$; for $m \ge 2$ and $a_j \ge 1$, $3 + \sum_{j=1}^m 8^{a_j} \le 3 + m \cdot 8^{\max a_j} \le 8 \cdot 8^{\sum a_j}$ since $3 + m \le 8^m \le 8^{1 + \sum a_j - \max a_j}$.)*
- Concurrency $l: S_1 \mathbin{\Vert} \dots \mathbin{\Vert} S_m$ ($m \ge 2$, with $|S| \ge 1 + \sum_{j=1}^m (|S_j| + 1)$ accounting for the $m-1$ separators and $l$):
  $$|\mathrm{vertices}(\mathcal{G}(S))| \le 3 + \prod_{j=1}^m \bigl(|\mathrm{vertices}(\mathcal{G}(S_j))| + 3\bigr) \le 3 + \prod_{j=1}^m \bigl(8^{|S_j|} + 3\bigr) \le 3 + \prod_{j=1}^m 8^{|S_j| + 1} = 3 + 8^{\sum_{j=1}^m (|S_j| + 1)} \le 8^{|S|}. \quad\square$$

*(Check base inequality: $8^a + 3 \le 8^{a+1}$ holds for all $a \ge 1$, since $3 \le 7 \cdot 8^a$; and $3 + 8^s \le 8^{s+1}$ holds for all $s \ge 1$.)*

### Nondeterministic Exponential-Time Procedure for $\mathrm{SED}_S(f, v, l)$

First handle trivial variables outside $\mathcal{V}_S$ or function symbols $f \in \mathcal{F}$: since $S$ contains only equality assignments, every executable path $\mu$ starting at `start` satisfies $\mathrm{eval}_\mu(x) \in \mathcal{V}_S$ for all $x \in \mathcal{V}_S$ and $\mathrm{eval}_\mu(x) = x$ for all $x \notin \mathcal{V}_S$. Hence:
- If $f \in \mathcal{F}$: $\mathrm{SED}_S(f, v, l)$ is `false` (and $\mathrm{SAD}_S(f, v, l)$ is `true` iff no executable path reaches $l$, tested by the same reachability check below with the target condition `u = l`).
- If $v \notin \mathcal{V}_S$: $\mathrm{eval}_\mu(v) = v$ on every path, so $\mathrm{SED}$ checks reachability of $l$ (when $f = v$, else `false`), and $\mathrm{SAD}$ holds iff $f = v$ or $l$ is unreachable.
- If $f \notin \mathcal{V}_S$ and $v \in \mathcal{V}_S$: $\mathrm{eval}_\mu(v) \in \mathcal{V}_S$ never equals $f$, so $\mathrm{SED}$ is `false`, and $\mathrm{SAD}$ holds iff $l$ is unreachable.

Assume now $f, v \in \mathcal{V}_S$. Because the natural state $e$ maps each variable $x \in \mathcal{V}_S$ to the distinct Herbrand term $x$, an interpretation $i$ affects compatibility of paths in $\mathcal{G}(S)$ **solely** through the finite family of truth values
$$T_i := \bigl\{\, p^i(\mathbf{y}) \in \{\mathrm{true}, \mathrm{false}\} \;\big|\; p \in \mathcal{P}_S,\; \mathbf{y} \in \mathcal{V}_S^{\mathrm{arity}(p)} \,\bigr\}.$$
The total number of entries in $T_i$ is
$$\sum_{p \in \mathcal{P}_S} |\mathcal{V}_S|^{\mathrm{arity}(p)} \;\le\; N \cdot N^N \;=\; N^{N+1} \;\le\; 2^{N^2} \quad (N \ge 4).$$

The $\mathsf{NEXPTIME}$ algorithm for $\mathrm{SED}_S(f, v, l)$ works as follows:
1. Nondeterministically guess the truth table $T_i$ (at most $N^{N+1} = 2^{O(N \log N)}$ bits).
2. Construct (implicitly or explicitly) the finite directed configuration graph $G_{S, T_i}$ with vertex set $\mathrm{vertices}(\mathcal{G}(S)) \times (\mathcal{V}_S \to \mathcal{V}_S)$, which has size at most
   $$8^{|S|} \cdot |\mathcal{V}_S|^{|\mathcal{V}_S|} \;\le\; 8^N \cdot N^N \;=\; 2^{O(N \log N)}.$$
   There is a directed edge $(u, \sigma) \to (u', \sigma')$ iff $(u, u')$ is an edge of $\mathcal{G}(S)$ such that:
   - if $\mathrm{edgtyp}_S(u, u') = (p, \mathbf{x}, X)$: $T_i[p, \sigma(\mathbf{x})] = X$ and $\sigma' = \sigma$;
   - if $\mathrm{edgtyp}_S(u, u') = (y := x)$: $\sigma' = \sigma[y \mapsto \sigma(x)]$;
   - otherwise (`ε`): $\sigma' = \sigma$.
   Notice each vertex $(u, \sigma)$ has out-degree $O(N)$ and its outgoing neighbors (plus table lookup in $T_i$) are computable in $\mathrm{poly}(N)$ time (even with concurrency `‖`, using the word encoding of `Theorem schema.encode.thm`, where each step advances a single thread or enters/exits a `‖` block).
3. Run BFS/DFS from $(\mathrm{start}, \mathrm{id}_{\mathcal{V}_S})$ in $G_{S, T_i}$ in deterministic time $2^{O(N \log N)} \cdot \mathrm{poly}(N) \subseteq 2^{O(N^2)}$, and accept iff some reachable vertex $(l, \sigma)$ satisfies $\sigma(v) = f$.

Clearly a path in $G_{S, T_i}$ from $(\mathrm{start}, \mathrm{id}_{\mathcal{V}_S})$ to $(l, \sigma)$ corresponds bijectively to a path $\mu$ from $\mathrm{start}$ to $l$ in $\mathcal{G}(S)$ compatible with an interpretation $i$ extending $T_i$, with $\mathrm{eval}_\mu(v) = \sigma(v)$. Thus $\mathrm{SED}_S(f, v, l) \in \mathsf{NTIME}(2^{O(N^2)}) \subseteq \mathsf{NEXPTIME}$.

For $\mathrm{SAD}_S(f, v, l)$: the negation $\neg \mathrm{SAD}_S(f, v, l)$ holds iff there exist an interpretation $i$ and an executable path $\mu$ from $\mathrm{start}$ to $l$ with $\mathrm{eval}_\mu(v) \neq f$. Running the exact same algorithm with acceptance condition $\sigma(v) \neq f$ places $\neg \mathrm{SAD} \in \mathsf{NEXPTIME}$, hence $\mathrm{SAD} \in \mathsf{coNEXPTIME}$. $\square$

---

## 2. Lower Bounds ($\mathrm{SED}$ $\mathsf{NEXPTIME}$-Hard, $\mathrm{SAD}$ $\mathsf{coNEXPTIME}$-Hard)

Let $L \in \mathsf{NEXPTIME}$ be any language, decided by a single-tape nondeterministic Turing machine $M = (Q, \Sigma_0, \Gamma, \delta_0, \delta_1, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ running in time strictly less than $2^{p(|x|)}$ on input $x \in \Sigma_0^*$ (assume w.l.o.g. $p$ is a polynomial with $p(|x|) \ge |x|$, binary nondeterministic transition functions $\delta_0, \delta_1 : Q \times \Gamma \to Q \times \Gamma \times \{L, R, S\}$ where duplicate transitions fill unused choices, and $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put: $\delta_c(q, a) = (q, a, S)$ for $c \in \{0, 1\}$, $q \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$).

Given $x \in \Sigma_0^*$, set $n := \max(2,\, p(|x|) + 1)$ (so $n = \mathrm{poly}(|x|)$ and $2^n \ge \max(|x|, 1) + 2$), and put $m := \max(|x|, 1)$ and $S_{\mathrm{sym}} := \Gamma \cup (Q \times \Gamma)$ (a constant-size finite alphabet independent of $x$).

### Variables and Predicates (No Function Symbols!)

- **Distinct initial variables:**
  - Boolean constants $z_0, z_1$, query variables $f, v$ (all distinct!);
  - Control flags: $\mathrm{ok}, \mathrm{acc}, \mathrm{seen}, \mathrm{carry}, \mathrm{borrow}, \mathrm{nd}_t, \mathrm{nd}_a, \mathrm{tmp}_t, \mathrm{tmp}_a, \mathrm{t\_max}, \mathrm{a\_zero}, \mathrm{a\_max}, \mathrm{is\_init}, \mathrm{eq\_flag}$;
  - $n$-bit binary counters (LSB first, values in $\{z_0, z_1\}$): $\vec{t} = (t_0, \dots, t_{n-1})$, $\vec{a} = (a_0, \dots, a_{n-1})$, $\vec{t}' = (t'_0, \dots, t'_{n-1})$, $\vec{a}^- = (a^-_0, \dots, a^-_{n-1})$, $\vec{a}^+ = (a^+_0, \dots, a^+_{n-1})$.
  Total variables: $5n + 18 = O(n)$.
- **Constant number of predicate symbols:**
  - $\mathrm{One}$ of arity $1$ (intended: $\mathrm{One}(z_0) = \mathrm{false}$, $\mathrm{One}(z_1) = \mathrm{true}$);
  - $\mathrm{Ch}$ of arity $n$ (intended: nondeterministic choice $\mathrm{Ch}(\vec{t}) \in \{0, 1\}$ at step $t$);
  - For each symbol $s \in S_{\mathrm{sym}}$, a predicate $P_s$ of arity $2n$ (intended: $P_s(\vec{t}, \vec{a}) = \mathrm{true}$ iff cell $a \in [0, 2^n - 1]$ at time $t \in [0, 2^n - 1]$ holds symbol $s$).
  Total predicate symbols: $|S_{\mathrm{sym}}| + 2 = O(1)$, maximum arity $2n$.

*(Note: All schemas below use **only** `skip`, equality assignments `y := x`, sequential composition, `if p(x) then T₁ else T₂`, and `while q(y) do T`, with unique labels omitted for readability; no `‖`, `⊔`, or `Ω` are used!)*

### $O(n)$-Size Binary-Counter Macros (all assuming $\mathrm{One}(z_0) = \mathrm{false}$ and $\mathrm{One}(z_1) = \mathrm{true}$)

For any $n$-bit vector $\vec{b} = (b_0, \dots, b_{n-1}) \in \{z_0, z_1\}^n$, denote by $\mathrm{val}(\vec{b}) := \sum_{j=0}^{n-1} \mathbf{1}[b_j = z_1] \cdot 2^j \in [0, 2^n - 1]$.
1. $\mathrm{ZERO}(\vec{b})$: $b_0 := z_0;\; \dots;\; b_{n-1} := z_0;$.
2. $\mathrm{COPY}(\vec{b}', \vec{b})$: $b'_0 := b_0;\; \dots;\; b'_{n-1} := b_{n-1};$.
3. $\mathrm{INC}(\vec{b})$ (computes $\mathrm{val}(\vec{b}) + 1 \bmod 2^n$):
   $$\mathrm{carry} := z_1;\; \text{for } j = 0, \dots, n - 1:\; \mathbf{if}\; \mathrm{One}(\mathrm{carry})\; \mathbf{then}\; \bigl(\mathbf{if}\; \mathrm{One}(b_j)\; \mathbf{then}\; b_j := z_0\; \mathbf{else}\; \{b_j := z_1;\; \mathrm{carry} := z_0\}\bigr)\; \mathbf{else}\; \mathbf{skip}.$$
4. $\mathrm{DEC}(\vec{b})$ (computes $\mathrm{val}(\vec{b}) - 1 \bmod 2^n$):
   $$\mathrm{borrow} := z_1;\; \text{for } j = 0, \dots, n - 1:\; \mathbf{if}\; \mathrm{One}(\mathrm{borrow})\; \mathbf{then}\; \bigl(\mathbf{if}\; \mathrm{One}(b_j)\; \mathbf{then}\; \{b_j := z_0;\; \mathrm{borrow} := z_0\}\; \mathbf{else}\; b_j := z_1\bigr)\; \mathbf{else}\; \mathbf{skip}.$$
5. $\mathrm{TEST\_MAX}(\vec{b}, \mathrm{flag})$ (sets $\mathrm{flag} = z_1$ iff $\mathrm{val}(\vec{b}) = 2^n - 1$):
   $$\mathrm{flag} := z_1;\; \text{for } j = 0, \dots, n - 1:\; \mathbf{if}\; \mathrm{One}(b_j)\; \mathbf{then}\; \mathbf{skip}\; \mathbf{else}\; \mathrm{flag} := z_0.$$
6. $\mathrm{TEST\_ZERO}(\vec{b}, \mathrm{flag})$ (sets $\mathrm{flag} = z_1$ iff $\mathrm{val}(\vec{b}) = 0$):
   $$\mathrm{flag} := z_1;\; \text{for } j = 0, \dots, n - 1:\; \mathbf{if}\; \mathrm{One}(b_j)\; \mathbf{then}\; \mathrm{flag} := z_0\; \mathbf{else}\; \mathbf{skip}.$$
7. $\mathrm{TEST\_CONST}(\vec{b}, i, \mathrm{flag})$ (for constant $i \in [0, 2^n - 1]$ with bits $i_0, \dots, i_{n-1}$):
   $$\mathrm{flag} := z_1;\; \text{for } j = 0, \dots, n - 1:\; \mathbf{if}\; \mathrm{One}(b_j)\; \mathbf{then}\; (\mathbf{if}\; i_j = 0\; \mathbf{then}\; \mathrm{flag} := z_0\; \mathbf{else}\; \mathbf{skip})\; \mathbf{else}\; (\mathbf{if}\; i_j = 1\; \mathbf{then}\; \mathrm{flag} := z_0\; \mathbf{else}\; \mathbf{skip}).$$
8. $\mathrm{FOR\_ALL}(\vec{b}, \mathrm{nd}_b, \mathrm{BODY})$ (executes $\mathrm{BODY}$ exactly once for each $\mathrm{val}(\vec{b}) = 0, 1, \dots, 2^n - 1$ and terminates):
   $$\mathrm{ZERO}(\vec{b});\; \mathrm{nd}_b := z_1;\; \mathbf{while}\; \mathrm{One}(\mathrm{nd}_b)\; \mathbf{do}\; \bigl\{\mathrm{BODY};\; \mathrm{TEST\_MAX}(\vec{b}, \mathrm{t\_tmp});\; \mathbf{if}\; \mathrm{One}(\mathrm{t\_tmp})\; \mathbf{then}\; \mathrm{nd}_b := z_0\; \mathbf{else}\; \mathrm{INC}(\vec{b})\bigr\}.$$
   *(Use distinct loop-done flags $\mathrm{nd}_t, \mathrm{nd}_a$ and temporary flag $\mathrm{tmp}_t, \mathrm{tmp}_a$ so nested loops never clobber each other; $\mathrm{BODY}$ never modifies its loop variables.)*

### The Schema $S_x$ (for $\mathrm{SED}$, and variant $S'_x$ for $\mathrm{SAD}$)

Define initial tape symbols $s_0, \dots, s_{m-1} \in S_{\mathrm{sym}}$ by $s_0 := (q_0, x_0)$ if $|x| \ge 1$ (else $(q_0, \sqcup)$), and $s_i := x_i$ for $1 \le i < |x|$. Define `BODY_MAIN`:
1. `ok := z_1; acc := z_0;`
2. **Pass 1 — Uniqueness on all $(t, a) \in [0, 2^n - 1]^2$:**
   `FOR_ALL(t, nd_t, FOR_ALL(a, nd_a, {`
   - `seen := z_0;`
   - For each $s \in S_{\mathrm{sym}}$: `if P_s(t, a) then (if One(seen) then ok := z_0 else seen := z_1) else skip;`
   - `if One(seen) then skip else ok := z_0;`
   - For each $c \in \Gamma$: `if P_{(q_acc, c)}(t, a) then acc := z_1 else skip;`
   `}))`
3. **Pass 2 — Initial row $t = 0$ and local transitions (guarded by `if One(ok)` so every `(t, a)` satisfies exact uniqueness!):**
   `if One(ok) then {`
   - **Initial row:** `ZERO(t);` `FOR_ALL(a, nd_a, {`
     - `is_init := z_0;`
     - For each $i = 0, \dots, m - 1$: `TEST_CONST(a, i, eq_flag); if One(eq_flag) then { is_init := z_1; if P_{s_i}(t, a) then skip else ok := z_0 } else skip;`
     - `if One(is_init) then skip else (if P_⊔(t, a) then skip else ok := z_0);`
     `})`
     *(Since uniqueness holds at $(0, a)$, verifying $P_s(0, a) = \mathrm{true}$ uniquely pins symbol $s$!)*
   - **Local transitions for all $t \in [0, 2^n - 2], a \in [0, 2^n - 1]$:**
     `FOR_ALL(t, nd_t, {`
     `TEST_MAX(t, t_max);`
     `if One(t_max) then skip else {`
     `COPY(t', t); INC(t');`
     `FOR_ALL(a, nd_a, {`
     `TEST_ZERO(a, a_zero); TEST_MAX(a, a_max);`
     `COPY(a^-, a); DEC(a^-); COPY(a^+, a); INC(a^+);`
     Branch (nested `if`, $O(|S_{\mathrm{sym}}|^3) = O(1)$ constant size!) to read the triple $(\alpha, \beta, \gamma) \in (S_{\mathrm{sym}} \cup \{\mathrm{Border}\}) \times S_{\mathrm{sym}} \times (S_{\mathrm{sym}} \cup \{\mathrm{Border}\})$:
     - $\alpha = \mathrm{Border}$ if `One(a_zero)`, else the unique $s \in S_{\mathrm{sym}}$ with $P_s(\vec{t}, \vec{a}^-)$;
     - $\beta =$ the unique $s \in S_{\mathrm{sym}}$ with $P_s(\vec{t}, \vec{a})$;
     - $\gamma = \mathrm{Border}$ if `One(a_max)`, else the unique $s \in S_{\mathrm{sym}}$ with $P_s(\vec{t}, \vec{a}^+)$.
     Inside each leaf $(\alpha, \beta, \gamma)$:
     - If more than one of $\alpha, \beta, \gamma$ lies in $Q \times \Gamma$: `ok := z_0;`.
     - Else: `if Ch(t) then CHECK(δ_loc(α, β, γ, 1)) else CHECK(δ_loc(α, β, γ, 0))`, where `CHECK(bp)` is `if P_{bp}(t', a) then skip else ok := z_0`, and $\delta_{\mathrm{loc}}(\alpha, \beta, \gamma, c) \in S_{\mathrm{sym}}$ is the deterministic local cell-update rule for choice $c \in \{0, 1\}$:
       - if $\alpha, \beta, \gamma \in \Gamma \cup \{\mathrm{Border}\}$: $\beta' = \beta$;
       - if $\beta = (q, u)$ and $\delta_c(q, u) = (q', b, d)$: $\beta' = (q', b)$ if $d = S$; $\beta' = (q_{\mathrm{rej}}, b)$ if ($d = L$ and $\alpha = \mathrm{Border}$) or ($d = R$ and $\gamma = \mathrm{Border}$); $\beta' = b$ otherwise;
       - if $\alpha = (q, u)$ with $\delta_c(q, u) = (q', b, R)$ and $\beta \in \Gamma$: $\beta' = (q', \beta)$;
       - if $\gamma = (q, u)$ with $\delta_c(q, u) = (q', b, L)$ and $\beta \in \Gamma$: $\beta' = (q', \beta)$;
       - otherwise (head stays or moves away): $\beta' = \beta$.
     `})}})`
   - **Acceptance check:** `if One(acc) then skip else ok := z_0;`
   `} else skip;`

Finally, assemble $S_x$ (for $\mathrm{SED}$) and $S'_x$ (for $\mathrm{SAD}$):
$$S_x \;:=\; v := z_0;\; \mathbf{if}\; \mathrm{One}(z_0)\; \mathbf{then}\; \mathbf{skip}\; \mathbf{else}\; \Bigl(\mathbf{if}\; \mathrm{One}(z_1)\; \mathbf{then}\; \bigl\{\mathrm{BODY\_MAIN};\; \mathbf{if}\; \mathrm{One}(\mathrm{ok})\; \mathbf{then}\; v := f\; \mathbf{else}\; \mathbf{skip}\bigr\}\; \mathbf{else}\; \mathbf{skip}\Bigr),$$
$$S'_x \;:=\; v := f;\; \mathbf{if}\; \mathrm{One}(z_0)\; \mathbf{then}\; \mathbf{skip}\; \mathbf{else}\; \Bigl(\mathbf{if}\; \mathrm{One}(z_1)\; \mathbf{then}\; \bigl\{\mathrm{BODY\_MAIN};\; \mathbf{if}\; \mathrm{One}(\mathrm{ok})\; \mathbf{then}\; v := z_0\; \mathbf{else}\; \mathbf{skip}\bigr\}\; \mathbf{else}\; \mathbf{skip}\Bigr).$$

Clearly both $S_x$ and $S'_x$ have size $O(|x| \cdot n + n) = \mathrm{poly}(|x|)$ (since $|S_{\mathrm{sym}}| = O(1)$!), are constructed in deterministic polynomial time, contain only equality assignments, use no `‖`/`⊔`/`Ω`, and use only $|S_{\mathrm{sym}}| + 2 = O(1)$ predicates of arity at most $2n$.

---

## 3. Exact Correctness

Notice that $S_x$ and $S'_x$ are syntactically deterministic (`if`/`while` only): every interpretation $i$ defines at most one terminating path from `start` to `end`.

1. **If $x \in L$:** Let $(s_{t, a})_{0 \le t, a < 2^n}$ and choices $(c_t)_{0 \le t < 2^n - 1} \in \{0, 1\}^{2^n - 1}$ be an accepting run of $M$ on $x$ (extended past acceptance by stay-put transitions in $q_{\mathrm{acc}}$). Define the interpretation $i$ by:
   - $\mathrm{One}^i(z_0) = \mathrm{false}$, $\mathrm{One}^i(z_1) = \mathrm{true}$ (valid because $z_0 \neq z_1$ are distinct variables in the natural state $e$!);
   - $\mathrm{Ch}^i(\vec{t}) = \mathrm{true}$ iff $c_{\mathrm{val}(\vec{t})} = 1$ (for $\vec{t} \in \{z_0, z_1\}^n$);
   - $P_s^i(\vec{t}, \vec{a}) = \mathrm{true}$ iff $s = s_{\mathrm{val}(\vec{t}), \mathrm{val}(\vec{a})}$ (for $\vec{t}, \vec{a} \in \{z_0, z_1\}^n$).
   Under $i$, the outer guards pass, every `FOR_ALL` loop visits $[0, 2^n - 1]$ exactly once and terminates, Pass 1 confirms uniqueness on all $(t, a)$ and sets $\mathrm{acc} := z_1$, Pass 2 confirms row $t = 0$ and all local transitions (with $\delta_{\mathrm{loc}}(\alpha, \beta, \gamma, c_t) = s_{t+1, a}$, since at most one head exists in every row!), so $\mathrm{ok}$ stays $z_1$ at the end.
   - In $S_x$: `v := f;` executes, reaching `end` with $\mathrm{eval}_\mu(v) = f$. Hence $\mathrm{SED}_{S_x}(f, v, \mathrm{end})$ holds!
   - In $S'_x$: `v := z_0;` executes, reaching `end` with $\mathrm{eval}_\mu(v) = z_0 \neq f$. Hence $\mathrm{SAD}_{S'_x}(f, v, \mathrm{end})$ fails!

2. **If $x \notin L$:** Consider any interpretation $i$ and any executable path $\mu$ from `start` to `end`:
   - If $\mathrm{One}^i(z_0) = \mathrm{true}$ or $\mathrm{One}^i(z_1) = \mathrm{false}$: the outer `if` bypasses `BODY_MAIN`, so `end` is reached with $\mathrm{eval}_\mu(v) = z_0 \neq f$ (in $S_x$) and $\mathrm{eval}_\mu(v) = f$ (in $S'_x$).
   - If $\mathrm{One}^i(z_0) = \mathrm{false}$ and $\mathrm{One}^i(z_1) = \mathrm{true}$: every `FOR_ALL` loop visits $[0, 2^n - 1]$ cleanly and terminates (note $z_0, z_1$ are never modified, and every counter variable stays in $\{z_0, z_1\}$). If Pass 1 fails uniqueness at any $(t, a)$, then $\mathrm{ok}$ becomes $z_0$, Pass 2 is skipped, and `if One(ok)` takes `else`. Otherwise Pass 1 guarantees a unique symbol $s_{t, a} \in S_{\mathrm{sym}}$ with $P_{s_{t, a}}^i(\vec{t}, \vec{a}) = \mathrm{true}$ for every $(t, a) \in [0, 2^n - 1]^2$, and sets $\mathrm{acc} = z_1$ iff some $(t, a)$ has $s_{t, a} \in \{q_{\mathrm{acc}}\} \times \Gamma$. Suppose for contradiction that $\mathrm{ok}$ remained $z_1$ after Pass 2. Then row $t = 0$ equals the initial configuration of $M$ on $x$ (which has exactly one head, at cell $0$ in state $q_0$), and by induction on $t = 0, \dots, 2^n - 2$, every row $t + 1$ equals the exact deterministic successor of row $t$ under choice $c_t := \mathbf{1}[\mathrm{Ch}^i(\vec{t}) = \mathrm{true}]$ (preserving the unique-head invariant, and transitioning to $q_{\mathrm{rej}}$ if the head attempts to leave $[0, 2^n - 1]$). Since $\mathrm{acc} = z_1$, some $s_{t, a} \in \{q_{\mathrm{acc}}\} \times \Gamma$, so $M$ accepts $x$ in at most $2^n - 1$ steps — contradicting $x \notin L$! Thus $\mathrm{ok} = z_0$ at the end, `if One(ok)` takes `else`, and `end` is reached with $\mathrm{eval}_\mu(v) = z_0 \neq f$ (in $S_x$) and $\mathrm{eval}_\mu(v) = f$ (in $S'_x$).
   Therefore $\mathrm{SED}_{S_x}(f, v, \mathrm{end})$ is `false`, and $\mathrm{SAD}_{S'_x}(f, v, \mathrm{end})$ is `true`!

Together with Section 1, $\mathrm{SED}$ is $\mathsf{NEXPTIME}$-complete and $\mathrm{SAD}$ is $\mathsf{coNEXPTIME}$-complete. $\blacksquare$

---

## Verification & Status

- **Exact zero-float verification (`verify.py`):** pure stdlib AST compiler + interpreter executing the **actual** equality-assignment schema AST (only `skip`, `y := x`, `if p(x)`, `while q(y)` — zero cheats!) on `n = 2` (`2^2 = 4` cells, `2^2 = 4` time steps):
  1. **Suite 1 (Membership bounds):** Verifies Lemma 1 (`|V(gr(S))| <= 8^{|S|}` on nested `‖`/`if`/`while` schemas) and `sum |Var_S|^{arity(p)} <= N^{N+1}` across concrete sizes.
  2. **Suite 2 (Binary-counter macros):** Exhaustively verifies `INC`, `DEC`, `TEST_ZERO`, `TEST_MAX`, `TEST_CONST` across all values for `n = 2, 3, 4` using the actual schema interpreter!
  3. **Suite 3 (End-to-end `S_x` / `S'_x` on nondeterministic TM):** Compiles and executes the literal equality-assignment schema AST on a genuine nondeterministic 4-state TM (`δ_0 ≠ δ_1`, where input `"10"` accepts ONLY under choice sequence `[1, 0, ...]`, and `"11"` rejects under ALL choice sequences including hitting right `Border` → `q_rej`!), verifying `SED = True, SAD = False` on accepting witness and `SED = False, SAD = True` on rejecting runs!
  4. **Suite 4 (Adversarial cheating interpretations):** Verifies `7` cheating `i` attacks (`One(z_0)=T`, `One(z_1)=F`, missing cell symbol, duplicate cell symbol, corrupted init row, illegal transition mutation, fake `q_acc`) ALL fail cleanly (`SED` returns `v = z_0`, `SAD` returns `v = f`)!
- **Status:** Held at `status: screened` for Gate 1/2 + Pro audit slot (no Pro audit invoked).

## References

1. Sebastian Danicic, Robert M. Hierons, and Michael R. Laurence. *Complexity of Data Dependence Problems for Program Schemas with Concurrency.* *ACM Transactions on Computational Logic* **13**(2), Article 15, Apr 2012 (`doi:10.1145/2159531.2159537`, `arXiv:1007.3878v4`).
