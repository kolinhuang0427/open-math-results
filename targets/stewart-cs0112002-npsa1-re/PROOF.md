# Proof that $\mathrm{NPSA}(1)$ Program Schemes Are Not Recursively Enumerable ($\Pi_1^0$-Complete)

## Theorem

Let $\mathrm{NPSA}(1)$ denote the set of syntactically valid program schemes satisfying the $(0, \max)$-invariance condition of Stewart (`arXiv:cs/0112002v1`, `FullVersionRewrite.tex:L521–526`): for every finite $\sigma$-structure $\mathcal{A}$, every expansion $\mathcal{A}'$ assigning values in $|\mathcal{A}|$ to the free variables of $\rho$, and every pair of distinct-element interpretations $(a, b)$ and $(c, d)$ of $(0, \max)$ in $|\mathcal{A}|$,
$$
\mathcal{A}' \models_{a, b} \rho \iff \mathcal{A}' \models_{c, d} \rho.
$$
Then:
1. **$\mathrm{NPSA}(1) \in \Pi_1^0$** (for every fixed finite signature $\sigma$, and for the union over all finite signatures $\sigma$).
2. **$\mathrm{NPSA}(1)$ is $\Pi_1^0$-hard** for the fixed relational signature $\sigma = \{U\}$ (a single unary predicate symbol) — and likewise for any fixed signature containing at least one constant symbol $c$ (replace $U(0)$ by $0 = c$) or relation symbol $R$ of arity $r \ge 1$ (replace $U(0)$ by $R(0, \dots, 0)$) — and hence for the union over all finite signatures.

Therefore $\mathrm{NPSA}(1)$ is **$\Pi_1^0$-complete (co-RE-complete)**, and in particular **cannot be recursively enumerated**.

*(Sanity remark: over the empty signature $\sigma = \emptyset$, if $t = 0$ free variables are allowed then every permutation of $|\mathcal{A}|$ is an automorphism, so every syntactically valid scheme is invariant and the slice is decidable; if $t \ge 1$ free variables are allowed, replacing $\neg U(0)$ by $0 \neq x_{k}$ where $x_{k}$ is a free variable gives $\Pi_1^0$-completeness even over $\sigma = \emptyset$. We use $\sigma = \{U\}$ with $t = 0$ free variables below so the proof needs no free variables at all.)*

---

## Part 1: $\Pi_1^0$ Upper Bound

Fix a syntactically valid program scheme $\rho$ over a finite signature $\sigma$, with $k \ge 1$ variables, $l \in \{1, \dots, k\}$ input-output variables, $t = k - l$ free variables, and finitely many array symbols $A_1, \dots, A_s$ of fixed dimensions $d_1, \dots, d_s$.

Fix any finite $\sigma$-structure $\mathcal{A}$ with universe $|\mathcal{A}| = \{0, 1, \dots, n - 1\}$ ($n \ge 2$, since $0$ and $\max$ are interpreted as distinct elements), any tuple $\vec{f} \in |\mathcal{A}|^t$ interpreting the free variables, and any distinct $a, b \in |\mathcal{A}|$ interpreting $(0, \max)$.

A **configuration** of $\rho$ on $(\mathcal{A}, \vec{f}, a, b)$ consists of:
- a control point (program counter) among the finitely many instructions of $\rho$ (plus a terminal `output` point),
- a variable assignment in $|\mathcal{A}|^k$, and
- for each $j \in \{1, \dots, s\}$, an array contents table in $|\mathcal{A}|^{n^{d_j}}$.

The set of configurations is **finite**, of size effectively computable from $(\rho, n)$. The unique initial configuration sets every input-output variable and every array entry to $a$, the free variables to $\vec{f}$, and the program counter to the first instruction after `input`. From any configuration:
- an assignment instruction has a single successor configuration,
- a `while φ` guard is a quantifier-free $\mathrm{FO}(\sigma \cup \{0, \max\})$ formula, which evaluates deterministically in finite time and has a single successor configuration, and
- a `guess x_i` instruction has exactly $n$ successor configurations (one for each value in $|\mathcal{A}|$).

By definition (`L510–515`), $(\mathcal{A}, \vec{f}) \models_{a, b} \rho$ iff some configuration at `output` with $x_1 = \dots = x_l = b$ is reachable from the initial configuration. Because the configuration graph is finite and effectively constructible, reachability is **decidable** (by BFS).

Therefore the predicate
$$
P(\rho, n, \mathcal{A}, \vec{f}, a, b, c, d) \;\equiv\; \bigl((\mathcal{A}, \vec{f}) \models_{a, b} \rho \iff (\mathcal{A}, \vec{f}) \models_{c, d} \rho\bigr)
$$
is decidable (computable), and
$$
\rho \in \mathrm{NPSA}(1) \iff \forall n \ge 2\; \forall \mathcal{A} \text{ on } \{0,\dots,n-1\}\; \forall \vec{f} \in \{0,\dots,n-1\}^t\; \forall a \neq b,\; c \neq d \in \{0,\dots,n-1\}\; P(\rho, n, \mathcal{A}, \vec{f}, a, b, c, d)
$$
is a $\Pi_1^0$ formula. (Syntactic validity of $\rho$ is decidable, so $\mathrm{NPSA}(1) \in \Pi_1^0$.)

---

## Part 2: $\Pi_1^0$-Hardness (Many-One Reduction from $\overline{\mathrm{HALT}}$)

Let $\overline{\mathrm{HALT}}$ be the canonical $\Pi_1^0$-complete problem: given a deterministic one-way-tape Turing machine $M = (Q, \Gamma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ with distinct states $q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}} \in Q$, blank symbol $\square \in \Gamma$, and transition function $\delta : (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Gamma \to Q \times \Gamma \times \{L, R\}$ (moving $L$ at cell $0$ stays at cell $0$), decide whether $M$ started in state $q_0$ at cell $0$ on the all-blank tape **never enters** $q_{\mathrm{acc}}$.

We construct, computably from $M$, a program scheme $\rho_M$ over $\sigma = \{U\}$ (a single unary relation symbol) with all $k$ variables declared as input-output variables ($l = k$, so $t = 0$ free variables; every written or guessed variable belongs to $\{x_1, \dots, x_l\}$ as required by `FullVersionRewrite.tex:L485–491`).

### Conditional Macro

As noted in `FullVersionRewrite.tex:L516–519`, for any quantifier-free $\mathrm{FO}(\{U, 0, \max\})$ formula $\psi$ and instruction block $S$, define `if ψ then S` using a dedicated fresh variable `flag` (distinct for every `if` in $\rho_M$) as:
```text
flag := max;
while (flag = max ∧ ψ) do S; flag := 0 od
```
Since `flag` is set to `0` at the end of the body and never modified inside $S$, the body executes once if $\psi$ holds on entry and zero times otherwise.

### Variables and 1D Arrays

All arrays are 1-dimensional (and initially identically `0`):
- `Alloc[v]`: `max` iff universe element `v` has been allocated as a tape cell.
- `Prev[v]`: predecessor cell of allocated cell `v` (`Prev[0]` stays `0`, so moving left from cell `0` stays at cell `0`).
- `HasNext[v]`: `max` iff allocated cell `v` has an allocated right neighbor.
- `Next[v]`: right neighbor of allocated cell `v` (valid when `HasNext[v] = max`).
- For each $a \in \Gamma$, `Sym_a[v]`: `max` iff allocated cell `v` currently holds symbol $a$ (`0` otherwise).

Variables (all declared as input-output variables $x_1, \dots, x_k$ with $l = k$, so $t = 0$ free variables): `x_1`, `done`, `halted`, `moved`, `h` (current head cell), `u` (candidate fresh cell), `hn`, `au`, `cur_a` (for each $a \in \Gamma$), `st_q` (for each $q \in Q$), plus one fresh `flag` variable per `if`.

### Program Scheme $\rho_M$

```text
input(x_1, ..., x_k);
Alloc[0] := max;
Sym_□[0] := max;
st_{q_0} := max;
while (done = 0) do
    moved := 0;
    for each a in Γ: cur_a := Sym_a[h];
    hn := HasNext[h];
    for each (q, a) in (Q \ {q_acc, q_rej}) × Γ with δ(q, a) = (q', b, dir):
        if (moved = 0 ∧ st_q = max ∧ cur_a = max) then {
            moved := max;
            st_q := 0;
            st_{q'} := max;
            Sym_a[h] := 0;
            Sym_b[h] := max;
            [if dir = L:]
                h := Prev[h];
            [if dir = R:]
                if (hn = max) then { h := Next[h]; }
                if (hn = 0) then {
                    guess u;
                    au := Alloc[u];
                    if (au = max) then { done := max; }
                    if (au = 0) then {
                        Alloc[u] := max;
                        HasNext[h] := max;
                        Next[h] := u;
                        Prev[u] := h;
                        Sym_□[u] := max;
                        h := u;
                    }
                }
        }
    if (done = 0 ∧ st_{q_acc} = max) then { halted := max; done := max; }
    if (done = 0 ∧ st_{q_rej} = max) then { done := max; }
od;
while (halted = 0) do done := max od;
while (¬U(0)) do done := max od;
x_1 := max; ...; x_k := max;
output(x_1, ..., x_k)
```

*(Every guard is a quantifier-free $\mathrm{FO}(\{U, 0, \max\})$ formula over variables only; array accesses appear strictly in assignment instructions; `input(x_1, ..., x_k)` is first and `output(x_1, ..., x_k)` is last; since $l = k$, there are $t = 0$ free variables and no free variable is ever assigned or guessed. Thus $\rho_M$ strictly satisfies the syntactic definition in `L453–491`.)*

### Correctness Proof

Fix any finite $\{U\}$-structure $\mathcal{A}$ with $|\mathcal{A}| \ge 2$ and any distinct interpretation $(v_0, v_{\max})$ of $(0, \max)$ in $|\mathcal{A}|$.

**Simulation invariant.** By induction on the number of completed iterations $i \ge 0$ of the outer `while (done = 0)` loop in any computation that has not yet set `done := max`, there is a finite sequence of pairwise distinct elements $c_0, c_1, \dots, c_{m-1} \in |\mathcal{A}|$ ($m \ge 1$) with $c_0 = v_0$ such that:
1. `Alloc[v] = v_max` iff $v \in \{c_0, \dots, c_{m-1}\}$, and `Alloc[v] = v_0` otherwise.
2. `Prev[c_0] = c_0`, `Prev[c_j] = c_{j-1}` for $1 \le j < m$, `HasNext[c_j] = v_max` and `Next[c_j] = c_{j+1}` for $0 \le j < m - 1$, and `HasNext[c_{m-1}] = v_0`.
3. For every $v \notin \{c_0, \dots, c_{m-1}\}$, `HasNext[v] = v_0` and `Sym_a[v] = v_0` for all $a \in \Gamma$.
4. At iteration $i$, `h = c_{p_i}`, exactly one `st_q` equals `v_max` (the state $q_i$ of $M$ after $i$ steps, all others `v_0`), and for each $0 \le j < m$, exactly one `Sym_a[c_j]` equals `v_max` (the tape symbol at cell $j$ after $i$ steps, all others `v_0`), while all cells $j \ge m$ hold $\square$.
5. `halted = v_0` and `done = v_0`.

*Base case ($i = 0$):* $m = 1$, $c_0 = v_0$. Every array starts at $v_0$; initialization sets `Alloc[v_0] = v_max`, `Sym_□[v_0] = v_max`, `st_{q_0} = v_max`; `Prev[v_0] = v_0`, `HasNext[v_0] = v_0`, `h = v_0`, `done = halted = x_1 = v_0`. Holds.

*Inductive step:* Suppose the invariant holds after $i$ iterations, with $M$'s configuration $(q_i, p_i, T_i)$. Since $q_i \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ (else the previous iteration would have set `done := max`), exactly one branch $(q_i, T_i(p_i))$ has `st_q = v_max ∧ cur_a = v_max`, and sets `moved := v_max` so no other branch fires.
- It updates `st_q := v_0`, `st_{q'} := v_max`, `Sym_a[h] := v_0`, `Sym_b[h] := v_max` (correct even when $b = a$ or $q' = q$, since the write of `v_max` follows `v_0`).
- If `dir = L`, `h` becomes `Prev[c_{p_i}] = c_{\max(p_i - 1, 0)}`, matching $M$.
- If `dir = R` and $p_i < m - 1$, then `hn = HasNext[c_{p_i}] = v_max`, so `h` becomes `Next[c_{p_i}] = c_{p_i + 1}`, matching $M$.
- If `dir = R` and $p_i = m - 1$, then `hn = v_0`. The program guesses $u \in |\mathcal{A}|$.
  - If $u \in \{c_0, \dots, c_{m-1}\}$, then `au = v_max`, so `done := v_max` is set; both post-checks are skipped (since `done = v_0` is false), the outer loop exits with `halted = v_0`, and `while (halted = 0) do done := max od` diverges without reaching `output`.
  - If $u \notin \{c_0, \dots, c_{m-1}\}$, then `au = v_0`; setting $c_m := u$ allocates a genuinely new element, sets `Alloc[c_m] = v_max`, `HasNext[c_{m-1}] = v_max`, `Next[c_{m-1}] = c_m`, `Prev[c_m] = c_{m-1}`, `Sym_□[c_m] = v_max`, and `h = c_m`. By property (3), `HasNext[c_m]` and all `Sym_a[c_m]` for $a \neq \square$ are already $v_0$. This preserves (1)–(3) and matches $M$'s step onto blank cell $m$.
- Finally, the post-checks execute: if $q_{i+1} = q_{\mathrm{acc}}$, then `halted := v_max` and `done := v_max` (exiting the loop); if $q_{i+1} = q_{\mathrm{rej}}$, then `done := v_max` with `halted = v_0` (exiting the loop and rejecting); otherwise (5) is preserved.

Now establish the equivalence $\rho_M \in \mathrm{NPSA}(1) \iff M \in \overline{\mathrm{HALT}}$:

- **($\Leftarrow$) Suppose $M \in \overline{\mathrm{HALT}}$ ($M$ never enters $q_{\mathrm{acc}}$).**
  By the simulation invariant, in every computation on any $(\mathcal{A}, v_0, v_{\max})$, `halted` can become `v_max` only if $M$ enters $q_{\mathrm{acc}}$ after some finite number of steps. Thus `halted` remains `v_0`, so either the outer loop never terminates or `while (halted = 0) do done := max od` diverges; in either case `output` is never reached. Hence $\mathcal{A} \not\models_{v_0, v_{\max}} \rho_M$ for every finite $\{U\}$-structure $\mathcal{A}$ and every distinct $(v_0, v_{\max})$. Therefore $\rho_M \in \mathrm{NPSA}(1)$.

- **($\Rightarrow$) Suppose $M \notin \overline{\mathrm{HALT}}$ ($M$ enters $q_{\mathrm{acc}}$ after $T \ge 1$ steps).**
  During these $T$ steps, $M$ visits at most $S \le T + 1$ distinct tape cells $\{0, 1, \dots, S - 1\}$. Let $n = \max(S, 2)$, and define the $\{U\}$-structure $\mathcal{A}$ on $\{0, 1, \dots, n - 1\}$ with $U^{\mathcal{A}} = \{0\}$.
  - For $(v_0, v_{\max}) = (0, 1)$: there exists a computation that guesses the pairwise distinct elements $u = 1, 2, \dots, S - 1$ whenever a new tape cell is allocated (possible since $S \le n$). By the invariant, after $T$ iterations `st_{q_acc} = v_max` and `done = v_0`, so `halted := v_max` and `done := v_max` are executed, the outer loop terminates, both final loops skip (since `halted = v_max` and $0 \in U^{\mathcal{A}}$), all input-output variables $x_1, \dots, x_k$ are set to `v_max`, and `output(x_1, ..., x_k)` accepts. Thus $\mathcal{A} \models_{0, 1} \rho_M$.
  - For $(v_0, v_{\max}) = (1, 0)$: since $1 \notin U^{\mathcal{A}}$, `¬U(0)` holds permanently, so every computation that exits `while (halted = 0)` diverges inside `while (¬U(0)) do done := max od` and never reaches `output`. Thus $\mathcal{A} \not\models_{1, 0} \rho_M$.
  Therefore $\rho_M \notin \mathrm{NPSA}(1)$.

Since $M \mapsto \rho_M$ is computable, $\overline{\mathrm{HALT}} \le_m \mathrm{NPSA}(1)$. Combined with Part 1, $\mathrm{NPSA}(1)$ is $\Pi_1^0$-complete, and therefore **not recursively enumerable**. $\square$

---

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/stewart-cs0112002-npsa1-re/verify.py
```
`verify.py` (zero imports, pure integer arithmetic, zero floats, zero `/`, `//`, `**`, `%`) implements:
1. A strict `NPSA(1)` syntactic grammar validator matching `FullVersionRewrite.tex:L453–491`;
2. The exact compiler `compile_tm_to_npsa1(tm)` implementing $\rho_M$ above (with distinct fresh `flag` variables and `done = 0` guards);
3. An exact finite-configuration-graph BFS evaluator `eval_npsa1_bfs(prog, n, u_set, val0, valmax)` deciding $\mathcal{A} \models_{v_0, v_{\max}} \rho_M$;
4. Exhaustive verification over 6 Turing machines (`M_halt`, `M_left`, `M_overwrite`, `M_halt_r_abort`, `M_rej`, `M_loop`) on finite $\{U\}$-structures of sizes $n = 2, 3$ and all distinct $(v_0, v_{\max})$ pairs, confirming exact simulation, non-invariance for accepting machines, and invariance (universal rejection) for rejecting and looping machines.
