# Proof — `ghr95-b32-1llsu`: One Left-Linear Semi-Unification (`1LLSU`) Is $\mathsf{P}$-Complete

## Main Theorem

**Theorem (`GHR95 B.3.2`, confirming Henglein's 1991 conjecture).** *One Left-linear Semi-unification* (`1LLSU`) — given a single pair of first-order terms $S = \{(M, N)\}$ such that no variable occurs more than once in $M$, decide whether there exist substitutions $\sigma, \rho$ satisfying $\rho(\sigma(M)) = \sigma(N)$ — is **$\mathsf{P}$-complete under logspace many-one reductions**, even restricted to:
1. a **single binary function symbol** $\mathcal{A} = \{f\}$ of arity $2$ (with **no constants** and **no unary symbols**),
2. **strict left-linearity** (every variable occurs at most once in $M$), and
3. a single inequality of linear size $O(n)$ (with an explicit finite semi-unifier $\sigma$ over $\{f, z\}$ and single-variable substitution $\rho = \{w \mapsto z\}$ when satisfiable; in the multi-symbol variant $\{p, f, g, c_0, c_1\}$, $\rho = \mathrm{id}$ suffices!).

*(Membership in $\mathsf{P}$ is due to Henglein [1991, *"Fast left-linear semi-unification"*, $O(n^3)$ algorithm $\mathcal{L}_1$]; see also `GHR95` A.6.11 and B.3.2. We prove logspace $\mathsf{P}$-hardness from topologically ordered `NAND-CVP` in a completely self-contained half-page proof!)*

---

## Section 1: Exact Problem Definition (`GHR95 A.6.11` & `B.3.2`, pp. 173–174, 227)

Over ranked alphabet $\mathcal{A} = \{f\}$ with $\mathrm{arity}(f) = 2$ and variables $\mathcal{V}$, a substitution is a map $\sigma : \mathcal{V} \to T(\mathcal{A}, \mathcal{V})$ equal to the identity outside a finite domain, extended homomorphically by $\sigma(f(s, t)) = f(\sigma(s), \sigma(t))$. A term $s$ *subsumes* $t$ ($s \le t$) if $\rho(s) = t$ for some substitution $\rho$. An instance $(M, N)$ of `1LLSU` is *left-linear* if every variable $x \in \mathcal{V}$ appears at most once in $M$, and is a YES-instance iff there exist substitutions $\sigma, \rho$ with $\rho(\sigma(M)) = \sigma(N)$.

For any fixed substitutions $\sigma, \rho$, define the binary relation $\leadsto$ on $T(\mathcal{A}, \mathcal{V})$ by
$$s \leadsto t \iff \exists k \ge 1,\quad \rho^k(\sigma(s)) = \sigma(t).$$
This relation satisfies four elementary facts (each a one-line verification):
1. **Constraint:** If $(s, t)$ is paired at matching positions in $(M, N)$ and $\rho(\sigma(M)) = \sigma(N)$, then $\rho(\sigma(s)) = \sigma(t)$, so $s \leadsto t$.
2. **Transitivity:** If $\rho^{k_1}(\sigma(s)) = \sigma(m)$ and $\rho^{k_2}(\sigma(m)) = \sigma(t)$, applying $\rho^{k_2}$ to the first yields $\rho^{k_1+k_2}(\sigma(s)) = \sigma(t)$, so $s \leadsto t$.
3. **Congruence decomposition:** If $f(a_1, a_2) \leadsto f(b_1, b_2)$, then $f(\rho^k(\sigma(a_1)), \rho^k(\sigma(a_2))) = f(\sigma(b_1), \sigma(b_2))$ for some $k \ge 1$, so $a_1 \leadsto b_1$ and $a_2 \leadsto b_2$.
4. **No strict-subterm cycle (occurs check):** For any substitution $\rho$ and term $T$, syntactic tree size satisfies $\mathrm{size}(\rho(T)) \ge \mathrm{size}(T)$ (since every variable maps to a term of size $\ge 1$). Therefore, for any two variables $z, w \in \mathcal{V}$, **$f(z, w) \leadsto z$ is impossible**: it would imply $\mathrm{size}(\sigma(z)) = \mathrm{size}(\rho^k(\sigma(f(z, w)))) = 1 + \mathrm{size}(\rho^k(\sigma(z))) + \mathrm{size}(\rho^k(\sigma(w))) \ge 2 + \mathrm{size}(\sigma(z))$.

---

## Section 2: Logspace Reduction from `NAND-CVP` to `1LLSU`

Let $C$ be a topologically ordered `NAND-CVP` instance with $m \ge 1$ constant inputs $g_0, \dots, g_{m-1} \in \{0, 1\}$ and $n - m$ gates $g_i = \operatorname{NAND}(g_{j_i}, g_{k_i})$ for $m \le i < n$ ($0 \le j_i, k_i < i$, allowing $j_i = k_i$), asking whether $g_{n-1} = 1$. (`NAND-CVP` is $\mathsf{P}$-complete under logspace many-one reductions.)

If $n = m$, output $(f(z, w),\, f(z, z))$ if $g_{n-1} = 1$, and $(f(z, w),\, z)$ if $g_{n-1} = 0$. (The first is satisfied by $\sigma = \mathrm{id}, \rho = \{w \mapsto z\}$; the second is unsatisfiable by Fact 4.)

Assume $n > m$. We use two global variables $z, w$, one fresh padding variable $y_i$ per gate $i \in \{m, \dots, n-1\}$, and for each allocated wire $a$ three fresh variables $u_a, t_a, e_a$. We maintain a register map $\mathrm{reg}[0 \dots n-1]$ holding the current wire representing each gate $g_0, \dots, g_{i-1}$ (each wire is consumed at most once, via `FANOUT` gates). Emit a list of pairs $(M_1, N_1), \dots, (M_L, N_L)$:

1. **Inputs ($i = 0, \dots, m - 1$):** Allocate wire $a_i$, set $\mathrm{reg}[i] := a_i$, and emit:
   $$\bigl(u_{a_i},\; t_{a_i}\bigr) \quad \text{if } g_i = 1, \qquad \bigl(u_{a_i},\; e_{a_i}\bigr) \quad \text{if } g_i = 0.$$

2. **Gates ($i = m, \dots, n - 1$, where $g_i = \operatorname{NAND}(g_{j_i}, g_{k_i})$):**
   - **Step 2a (`FANOUT` of $r := \mathrm{reg}[j_i]$):** Allocate fresh wires $r', c_1$; emit $3$ pairs:
     $$\bigl(f(u_{r'}, u_{c_1}),\; u_r\bigr), \qquad \bigl(t_r,\; f(t_{r'}, t_{c_1})\bigr), \qquad \bigl(e_r,\; f(e_{r'}, e_{c_1})\bigr).$$
     Update $\mathrm{reg}[j_i] := r'$.
   - **Step 2b (`FANOUT` of $r' := \mathrm{reg}[k_i]$):** Allocate fresh wires $r'', c_2$; emit the same $3$ pairs with $r'$ feeding $(r'', c_2)$; update $\mathrm{reg}[k_i] := r''$.
     *(If $j_i = k_i$, Step 2b reads the updated wire $r'$ produced by Step 2a, keeping wire ownership strictly unique.)*
   - **Step 2c (`NAND` of $(c_1, c_2)$):** Allocate fresh wire $x$ and gate padding variable $y_i$; emit $5$ pairs:
     - If $i < n - 1$: $\bigl(f(y_i, u_x),\; u_{c_1}\bigr)$. If $i = n - 1$: $\bigl(f(y_i, f(z, w)),\; u_{c_1}\bigr)$.
     - $\bigl(t_{c_1},\; f(z, u_{c_2})\bigr)$, $\bigl(e_{c_1},\; f(z, t_x)\bigr)$, $\bigl(t_{c_2},\; e_x\bigr)$, $\bigl(e_{c_2},\; t_x\bigr)$.
     Set $\mathrm{reg}[i] := x$.

3. **Termination (for final registers $r_0, \dots, r_{n-1}$):**
   - For each $0 \le i < n - 1$: emit $\bigl(t_{r_i},\; f(z, z)\bigr)$ and $\bigl(e_{r_i},\; f(z, z)\bigr)$.
   - For the output wire $x^* := r_{n-1}$: emit $\bigl(t_{x^*},\; f(z, z)\bigr)$ and $\bigl(e_{x^*},\; z\bigr)$.

Finally, wrap the $L = m + 11(n - m) + 2n$ pairs into a **single** pair $(M, N)$ via a right-comb of $f$:
$$M := f(M_1, f(M_2, \dots, f(M_{L-1}, M_L)\dots)), \qquad N := f(N_1, f(N_2, \dots, f(N_{L-1}, N_L)\dots)).$$

### Left-Linearity and Logspace Computability

- **Strict left-linearity of $M$:** Every allocated wire $a$ has:
  - $u_a$ occurring in $M$ **at most once** (in the unique step that defines $a$: Step 1, Step 2a/2b output, or Step 2c for $i < n - 1$; for $a = x^*$, $u_{x^*}$ never appears in $M$ or $N$);
  - $t_a$ and $e_a$ each occurring in $M$ **exactly once** (in the unique step that consumes $a$: Step 2a/2b, Step 2c, or Step 3).
  - Each $y_i$ ($m \le i < n$) is fresh and occurs exactly once in $M$.
  - $z$ and $w$ each occur **exactly once** in $M$ (inside the single term $f(z, w)$ in Step 2c at $i = n - 1$).
  Thus **no variable occurs more than once in $M$**. (Even more, $M$ and $N$ use only the single binary symbol $f$ and have size $O(n)$.)
- **Logspace:** Wire IDs are deterministically indexed by `(phase, step, local_idx)` (mapped to integers in $O(n)$ using $O(\log n)$ bits). To recover the wire ID currently in $\mathrm{reg}[t]$ entering phase $i$ ($i \ge m$), scan backwards over $i' = i - 1, \dots, \max(m, t + 1)$ checking $k_{i'} = t$ before $j_{i'} = t$ (and in Step 2b when $k_i = j_i$, use Step 2a's output wire directly). Streaming the right-comb emits $L - 1$ prefixes `f(M_r,` followed by `M_L` and $L - 1$ closing parentheses `)` (and symmetrically for $N$), using only an $O(\log n)$-bit counter.

---

## Section 3: Proof of Correctness

First note that because the right-comb aligns each $(M_\ell, N_\ell)$ at identical positions of $(M, N)$, we have $\rho(\sigma(M)) = \sigma(N) \iff \forall \ell \in [L],\; \rho(\sigma(M_\ell)) = \sigma(N_\ell)$.
For every wire $a$, let $v(a) \in \{0, 1\}$ denote its Boolean circuit value (`v(a_i) = g_i`, `v(r') = v(c_1) = v(r)` in `FANOUT`, `v(x) = ¬(v(c_1) ∧ v(c_2))` in `NAND`). By induction on creation order, $v(\mathrm{reg}[i]) = g_i$ and in particular $v(x^*) = g_{n-1}$.

### Soundness ($g_{n-1} = 0 \implies$ No Semi-Unifier Exists)

Suppose $(\sigma, \rho)$ satisfies $\rho(\sigma(M)) = \sigma(N)$, and let $\leadsto$ be as in Section 1. We prove by induction on wire creation order that for every wire $a \ne x^*$:
$$u_a \leadsto t_a \quad \text{if } v(a) = 1, \qquad u_a \leadsto e_a \quad \text{if } v(a) = 0,$$
and at the final gate $i = n - 1$, $f(z, w) \leadsto t_{x^*}$ if $v(x^*) = 1$, and $f(z, w) \leadsto e_{x^*}$ if $v(x^*) = 0$.

- **Inputs (Step 1):** Immediate from Fact 1: $(u_{a_i}, t_{a_i})$ if $g_i = 1$, $(u_{a_i}, e_{a_i})$ if $g_i = 0$.
- **`FANOUT` (Steps 2a/2b, $r \to (r', c)$):**
  - If $v(r) = 1$, by IH $u_r \leadsto t_r$. By Facts 1–2, $f(u_{r'}, u_c) \leadsto u_r \leadsto t_r \leadsto f(t_{r'}, t_c)$. Fact 3 gives $u_{r'} \leadsto t_{r'}$ and $u_c \leadsto t_c$.
  - If $v(r) = 0$, symmetrically $f(u_{r'}, u_c) \leadsto u_r \leadsto e_r \leadsto f(e_{r'}, e_c)$, so $u_{r'} \leadsto e_{r'}$ and $u_c \leadsto e_c$.
- **`NAND` (Step 2c, $(c_1, c_2) \to x$):** Put $\alpha := u_x$ if $i < n - 1$, and $\alpha := f(z, w)$ if $i = n - 1$.
  - If $v(c_1) = 0$ (so $v(x) = 1$): by IH $u_{c_1} \leadsto e_{c_1}$, hence $f(y_i, \alpha) \leadsto u_{c_1} \leadsto e_{c_1} \leadsto f(z, t_x)$. Fact 3 yields $\alpha \leadsto t_x$.
  - If $v(c_1) = 1$: by IH $u_{c_1} \leadsto t_{c_1}$, hence $f(y_i, \alpha) \leadsto u_{c_1} \leadsto t_{c_1} \leadsto f(z, u_{c_2})$. Fact 3 yields $\alpha \leadsto u_{c_2}$.
    - If $v(c_2) = 0$ (so $v(x) = 1$): by IH $u_{c_2} \leadsto e_{c_2}$, so $\alpha \leadsto u_{c_2} \leadsto e_{c_2} \leadsto t_x$.
    - If $v(c_2) = 1$ (so $v(x) = 0$): by IH $u_{c_2} \leadsto t_{c_2}$, so $\alpha \leadsto u_{c_2} \leadsto t_{c_2} \leadsto e_x$.

Now if $g_{n-1} = v(x^*) = 0$, then $f(z, w) \leadsto e_{x^*} \leadsto z$ (by Step 3), contradicting **Fact 4**! Hence $(M, N)$ is NOT semi-unifiable. $\square$

### Completeness ($g_{n-1} = 1 \implies$ Explicit Semi-Unifier $(\sigma, \rho)$ Exists)

Assume $v(x^*) = g_{n-1} = 1$. Set $\rho := \{w \mapsto z\}$ (identity on all other variables). Define $\sigma$ explicitly as follows:
- Set $\sigma(z) := z$, $\sigma(w) := w$, and $\sigma(y_i) := z$ for all $i \in \{m, \dots, n - 1\}$.
- Process all steps in **reverse order** (from Step 3 back to Step 1), assigning to every wire $a$'s variables $t_a, e_a, u_a$ finite terms over $\{f, z\}$ (containing NO occurrences of $w$ or any $y_i$):
  - **Step 3:** For each $0 \le i < n - 1$, set $\sigma(t_{r_i}) := f(z, z)$, $\sigma(e_{r_i}) := f(z, z)$, and $\sigma(u_{r_i}) := f(z, z)$ (satisfying $\sigma(u_{r_i}) = \sigma(t_{r_i})$ if $v(r_i) = 1$ else $\sigma(e_{r_i})$). For $x^* = r_{n-1}$, set $\sigma(t_{x^*}) := f(z, z)$ and $\sigma(e_{x^*}) := z$.
  - **Step 2c (`NAND` $(c_1, c_2) \to x$):** At this point $\sigma(t_x), \sigma(e_x)$ are already defined. Set:
    $$\sigma(t_{c_2}) := \sigma(e_x), \qquad \sigma(e_{c_2}) := \sigma(t_x), \qquad \sigma(u_{c_2}) := \begin{cases} \sigma(t_{c_2}) & \text{if } v(c_2) = 1, \\ \sigma(e_{c_2}) & \text{if } v(c_2) = 0, \end{cases}$$
    $$\sigma(t_{c_1}) := f(z, \sigma(u_{c_2})), \qquad \sigma(e_{c_1}) := f(z, \sigma(t_x)), \qquad \sigma(u_{c_1}) := \begin{cases} \sigma(t_{c_1}) & \text{if } v(c_1) = 1, \\ \sigma(e_{c_1}) & \text{if } v(c_1) = 0. \end{cases}$$
  - **Steps 2b/2a (`FANOUT` $r \to (r', c)$):** At this point $\sigma(t_{r'}), \sigma(e_{r'}), \sigma(u_{r'}), \sigma(t_c), \sigma(e_c), \sigma(u_c)$ are already defined. Set:
    $$\sigma(t_r) := f(\sigma(t_{r'}), \sigma(t_c)), \qquad \sigma(e_r) := f(\sigma(e_{r'}), \sigma(e_c)), \qquad \sigma(u_r) := \begin{cases} \sigma(t_r) & \text{if } v(r) = 1, \\ \sigma(e_r) & \text{if } v(r) = 0. \end{cases}$$
  *(Every input wire $a_i$ is consumed exactly once in either Step 2a/2b or Step 3, so $\sigma(u_{a_i})$ is already assigned exactly once with $\sigma(u_{a_i}) = \sigma(t_{a_i})$ if $g_i = 1$ else $\sigma(e_{a_i})$.)*

Every variable in $M \cup N$ (except unused $u_{x^*}$) is assigned exactly once, and the term definitions are strictly acyclic (every variable's image uses only $z$ and variables from strictly later steps). Moreover, $\rho$ fixes $z$ and every term assigned to $t_a, e_a, u_a, y_i$ (as none contains $w$), so $\rho(\sigma(M_\ell)) = \sigma(M_\ell)$ for every pair except the single final `NAND` pair at $i = n - 1$! Check every pair $\ell \in [L]$:
- **Step 1:** $\sigma(u_{a_i}) = \sigma(t_{a_i})$ if $g_i = 1$, else $\sigma(e_{a_i})$. $\checkmark$
- **Steps 2a/2b (`FANOUT` $r \to (r', c)$):**
  - $\sigma(t_r) = f(\sigma(t_{r'}), \sigma(t_c))$ and $\sigma(e_r) = f(\sigma(e_{r'}), \sigma(e_c))$ by definition. $\checkmark$
  - Since $v(r') = v(c) = v(r)$, if $v(r) = 1$ then $f(\sigma(u_{r'}), \sigma(u_c)) = f(\sigma(t_{r'}), \sigma(t_c)) = \sigma(t_r) = \sigma(u_r)$; if $v(r) = 0$ then $f(\sigma(u_{r'}), \sigma(u_c)) = f(\sigma(e_{r'}), \sigma(e_c)) = \sigma(e_r) = \sigma(u_r)$. $\checkmark$
- **Step 2c (`NAND` $(c_1, c_2) \to x$):**
  - $\sigma(t_{c_1}) = f(z, \sigma(u_{c_2}))$, $\sigma(e_{c_1}) = f(z, \sigma(t_x))$, $\sigma(t_{c_2}) = \sigma(e_x)$, $\sigma(e_{c_2}) = \sigma(t_x)$ by definition. $\checkmark$
  - Check the first pair across all $4$ values of $(v(c_1), v(c_2))$:
    - $(0, 0)$ ($v(x) = 1$): $\sigma(u_{c_1}) = \sigma(e_{c_1}) = f(z, \sigma(t_x))$.
    - $(0, 1)$ ($v(x) = 1$): $\sigma(u_{c_1}) = \sigma(e_{c_1}) = f(z, \sigma(t_x))$.
    - $(1, 0)$ ($v(x) = 1$): $\sigma(u_{c_1}) = \sigma(t_{c_1}) = f(z, \sigma(u_{c_2})) = f(z, \sigma(e_{c_2})) = f(z, \sigma(t_x))$.
    - $(1, 1)$ ($v(x) = 0$): $\sigma(u_{c_1}) = \sigma(t_{c_1}) = f(z, \sigma(u_{c_2})) = f(z, \sigma(t_{c_2})) = f(z, \sigma(e_x))$.
  - If $i < n - 1$: $\sigma(f(y_i, u_x)) = f(z, \sigma(u_x))$, which equals $f(z, \sigma(t_x))$ when $v(x) = 1$ and $f(z, \sigma(e_x))$ when $v(x) = 0$ — matching $\sigma(u_{c_1})$ in all $4$ cases! $\checkmark$
  - If $i = n - 1$: since $v(x^*) = 1$, $\sigma(u_{c_1}) = f(z, \sigma(t_{x^*})) = f(z, f(z, z))$, while $\rho(\sigma(f(y_{n-1}, f(z, w)))) = \rho(f(z, f(z, w))) = f(z, f(z, z))$! $\checkmark$
- **Step 3:** Exact equality by definition. $\checkmark$

Therefore $\rho(\sigma(M)) = \sigma(N)$. Hence $g_{n-1} = 1 \iff (M, N) \in \mathsf{1LLSU}$, proving `1LLSU` is $\mathsf{P}$-complete! $\square$

*(Remark: Over the 5-symbol alphabet $\{p(2), f(2), g(1), c_0(0), c_1(0)\}$ with $c_1()$ in place of $f(z, w)$, $c_1()$ in place of $f(z, z)$, $c_0()$ in place of $z$, and $g(\cdot)$ in place of $f(y_i, \cdot)/f(z, \cdot)$, the exact same construction satisfies $\sigma(M) = \sigma(N)$ with $\rho = \mathrm{id}$, and fails by a direct constant clash $c_1() \leadsto c_0()$ when $g_{n-1} = 0$ — yielding a single-inequality left-linear unification hardness proof simultaneously!)*

---

## Independent Verification

Run `.venv/bin/python -B -W error -u targets/ghr95-b32-1llsu/verify.py` (zero-float). It checks single-symbol alphabet $\mathcal{A} = \{f(2)\}$, strict left-linearity of $M$, edge cases $m = n = 1$, all $4$ `NAND` truth-table entries, self-fanin `NOT`, 4-`NAND` `XOR`, and $200$ random `NAND-CVP` circuits up to $26$ gates (against Henglein's exact static $O(n^3)$ $\mathcal{L}_1$ closure), plus exact syntactic equality $\rho(\sigma(M)) = \sigma(N)$ for the explicit substitution $(\sigma, \rho = \{w \mapsto z\})$ on all SAT circuits with $n \le 10$ gates.
