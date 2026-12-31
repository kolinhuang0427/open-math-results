# Proof: `NP`-Completeness of Multiagent Abstract Argumentation Profile Rationalisation with $k = 2$ Values

**Target:** S. Airiau, E. Bonzon, U. Endriss, N. Maudet, and J. Rossit, *Rationalisation of Profiles of Abstract Argumentation Frameworks: Characterisation and Complexity*, *Journal of Artificial Intelligence Research* **60** (2017), 149–177, §5 (p. 162, after Proposition 9) and §8 (pp. 173–174):
> "Whether Proposition 9 can be strengthened to a bound of $k = 2$ or whether rationalisation with two values is tractable is an interesting open question."

**Result:** **YES — Proposition 9 strengthens to $k = 2$.** Deciding whether a multiagent profile of abstract argumentation frameworks (with varying argument sets $\mathrm{Arg}_i$) is rationalisable by an audience-specific value-based argumentation framework (AVAF) with at most $k = 2$ values is **`NP`-complete**. The hardness holds identically whether preferences are partial, weak, complete, or strict linear orders on $\mathrm{Val}$, and whether the master attack relation $\to$ is fixed in the input or left unfixed.

---

## 1. Definitions (VoR Definitions 3–4, pp. 154–155; Proposition 9, p. 162)

Given a finite profile $\mathbf{AF} = (\langle \mathrm{Arg}_1, \Rightarrow_1 \rangle, \dots, \langle \mathrm{Arg}_n, \Rightarrow_n \rangle)$ of irreflexive abstract argumentation frameworks (with $\mathrm{Arg} := \bigcup_{i=1}^n \mathrm{Arg}_i$ and $\Rightarrow_i \subseteq \mathrm{Arg}_i \times \mathrm{Arg}_i$, allowing $\Rightarrow_i = \emptyset$ as in Proposition 9) and an irreflexive master attack relation $\to$ on $\mathrm{Arg}$, the pair $(\mathbf{AF}, \to)$ is **rationalisable with at most $k$ values** iff there exist a finite set $\mathrm{Val}$ with $|\mathrm{Val}| \le k$, a value labelling $\mathrm{val} : \mathrm{Arg} \to \mathrm{Val}$, and preference relations $(\ge_1, \dots, \ge_n)$ on $\mathrm{Val}$ (with irreflexive strict parts $>_i$) such that for every agent $i \in \{1, \dots, n\}$ and all $A, B \in \mathrm{Arg}_i$,
$$A \Rightarrow_i B \iff \bigl(A \to B \;\land\; \neg(\mathrm{val}(B) >_i \mathrm{val}(A))\bigr).$$
In the **unfixed master-relation** variant, $\to$ is not part of the input and one asks whether there exists some irreflexive master attack relation $\to$ on $\mathrm{Arg}$ such that $(\mathbf{AF}, \to)$ is rationalisable with at most $k$ values.

---

## 2. Theorem and Complete Proof

**Theorem.** Multiagent AF profile rationalisation with varying argument sets $\mathrm{Arg}_i$ and value bound $k = 2$ is `NP`-complete. Hardness holds for every preference class between arbitrary irreflexive orders and strict linear orders (partial, weak, complete, or strict total orders), both when the master attack relation $\to$ is fixed in the input and when $\to$ is unfixed, and already when $\to$ is a simple DAG of maximum directed path length $2$.

### Proof

#### Part 1: Membership in `NP`

- **Fixed master relation $\to$:** Guess a labelling $\mathrm{val} : \mathrm{Arg} \to \{0, 1\}$ ($|\mathrm{Arg}|$ bits) and, for each agent $i \in \{1, \dots, n\}$, a preference relation $\ge_i$ on $\{0, 1\}$ from the allowed class (at most $4$ choices: $0 \sim 1$, $0 \parallel 1$, $1 > 0$, or $0 > 1$; or at most $2$ choices $\{1 > 0, 0 > 1\}$ in the strict linear case). Checking $A \Rightarrow_i B \iff (A \to B \land \neg(\mathrm{val}(B) >_i \mathrm{val}(A)))$ for all $i \in \{1, \dots, n\}$ and all $(A, B) \in \mathrm{Arg}_i \times \mathrm{Arg}_i$ takes polynomial time.
- **Unfixed master relation $\to$:** Additionally guess an irreflexive binary relation $\to$ on $\mathrm{Arg}$ ($O(|\mathrm{Arg}|^2)$ bits) and run the same polynomial-time check.

*(Note: Allowing $|\mathrm{Val}| \le 2$ includes $|\mathrm{Val}| = 1$, which is equivalent to setting $\mathrm{val}$ constant on $\{0, 1\}$.)*

#### Part 2: `NP`-Hardness (Reduction from `NAE-3-SAT`)

Recall that `NAE-3-SAT` (Schaefer, *STOC 1978*, Theorem 2.1) is `NP`-complete (even for monotone positive clauses): given Boolean variables $u_1, \dots, u_m$ ($m \ge 1$) and clauses $C_1, \dots, C_r$ ($r \ge 1$), each a triple $C_j = (\ell_{j,1}, \ell_{j,2}, \ell_{j,3})$ of literals over $\{u_p, \bar u_p : 1 \le p \le m\}$, decide whether there exists an assignment $\alpha : \{u_1, \dots, u_m\} \to \{0, 1\}$ such that for every $j \in \{1, \dots, r\}$, the three values $\alpha(\ell_{j,1}), \alpha(\ell_{j,2}), \alpha(\ell_{j,3})$ are not all equal (where $\alpha(\bar u_p) := 1 - \alpha(u_p)$).

Given $(u_1, \dots, u_m; C_1, \dots, C_r)$, construct pairwise distinct arguments $\mathrm{Arg}$, an irreflexive master attack relation $\to$ on $\mathrm{Arg}$, and a profile $\mathbf{AF}$ in $O(m + r)$ time as follows. For each literal $\ell$, write $\lambda(\ell) := v_p$ if $\ell = u_p$ and $\lambda(\ell) := \bar v_p$ if $\ell = \bar u_p$, and let $\bar{\lambda}(\ell)$ denote the opposite argument ($\bar v_p$ or $v_p$, respectively).

1. **Variable gadgets ($1 \le p \le m$).** Create fresh arguments $v_p, \bar v_p$, add the master attack $v_p \to \bar v_p$, and add agent $A_p$ with
   $$\mathrm{Arg}_{A_p} := \{v_p, \bar v_p\}, \qquad \Rightarrow_{A_p} := \emptyset.$$

2. **Clause gadgets ($1 \le j \le r$).** Create seven fresh arguments $w_{j,1}, \bar w_{j,1}, w_{j,2}, \bar w_{j,3}, c_{j,1}, c_{j,2}, c_{j,3}$ and add eight master attacks:
   $$w_{j,1} \to \bar w_{j,1}, \qquad w_{j,2} \to \bar w_{j,3},$$
   $$\lambda(\ell_{j,1}) \to c_{j,1}, \quad w_{j,1} \to c_{j,1}, \qquad \lambda(\ell_{j,2}) \to c_{j,2}, \quad w_{j,2} \to c_{j,2}, \qquad \bar{\lambda}(\ell_{j,3}) \to c_{j,3}, \quad \bar w_{j,3} \to c_{j,3}.$$
   Add one clause agent $B_j$ and three equality agents $E_{j,1}, E_{j,2}, E_{j,3}$:
   $$\begin{aligned}
   \mathrm{Arg}_{B_j} &:= \{w_{j,1}, \bar w_{j,1}, w_{j,2}, \bar w_{j,3}\}, & \Rightarrow_{B_j} &:= \{(w_{j,2}, \bar w_{j,3})\}, \\
   \mathrm{Arg}_{E_{j,1}} &:= \{\lambda(\ell_{j,1}), w_{j,1}, c_{j,1}\}, & \Rightarrow_{E_{j,1}} &:= \emptyset, \\
   \mathrm{Arg}_{E_{j,2}} &:= \{\lambda(\ell_{j,2}), w_{j,2}, c_{j,2}\}, & \Rightarrow_{E_{j,2}} &:= \emptyset, \\
   \mathrm{Arg}_{E_{j,3}} &:= \{\bar{\lambda}(\ell_{j,3}), \bar w_{j,3}, c_{j,3}\}, & \Rightarrow_{E_{j,3}} &:= \emptyset.
   \end{aligned}$$

3. **Observer agents (making $\bigcup_i \Rightarrow_i = \to$).** For each master attack $e = (x, y) \in \to$ other than the $r$ attacks $(w_{j,2}, \bar w_{j,3})$ (there are $m + 7r$ such attacks), add an observer agent $O_e$ with
   $$\mathrm{Arg}_{O_e} := \{x, y\}, \qquad \Rightarrow_{O_e} := \{(x, y)\}.$$

#### Size, DAG Property, and Absence of Unintended Attacks

- **Counts:** $|\mathrm{Arg}| = 2m + 7r$, $|\to| = m + 8r$, and the number of agents is $m + 4r + (m + 7r) = 2m + 11r$ (or $m + 4r$ if observer agents are omitted for the fixed-$\to$ variant). The construction clearly runs in polynomial (in fact linear) time.
- **DAG of max path length $2$:** Partition $\mathrm{Arg}$ into three layers:
  - $L_0 = \{v_p, w_{j,1}, w_{j,2} : p \in [m], j \in [r]\}$,
  - $L_1 = \{\bar v_p, \bar w_{j,1}, \bar w_{j,3} : p \in [m], j \in [r]\}$,
  - $L_2 = \{c_{j,1}, c_{j,2}, c_{j,3} : j \in [r]\}$.
  Every master attack goes either $L_0 \to L_1$, $L_0 \to L_2$, or $L_1 \to L_2$. Hence $\to$ is irreflexive, contains no $2$-cycles or longer directed cycles, and has maximum directed path length at most $2$.
- **Exact induced restrictions of $\to$:**
  - For each $A_p$: $\to|_{\mathrm{Arg}_{A_p}} = \{(v_p, \bar v_p)\}$ (no antiparallel edge exists).
  - For each $B_j$: all four arguments are private to clause $j$, and every other edge incident to them ends at some $c_{j,s} \notin \mathrm{Arg}_{B_j}$, so $\to|_{\mathrm{Arg}_{B_j}} = \{(w_{j,1}, \bar w_{j,1}), (w_{j,2}, \bar w_{j,3})\}$.
  - For each $E_{j,s}$: $\mathrm{Arg}_{E_{j,s}} = \{a, b, c_{j,s}\}$ contains one argument $a \in \{v_p, \bar v_p\}$, one argument $b \in \{w_{j,1}, w_{j,2}, \bar w_{j,3}\}$, and the private sink $c_{j,s}$; no master attack connects any $\{v_p, \bar v_p\}$-argument to any $\{w_{j,1}, w_{j,2}, \bar w_{j,3}\}$-argument, so $\to|_{\mathrm{Arg}_{E_{j,s}}} = \{(a, c_{j,s}), (b, c_{j,s})\}$.
  - For each $O_e$ ($e = (x, y)$): $\to|_{\mathrm{Arg}_{O_e}} = \{(x, y)\}$ because $\to$ has no $2$-cycles.
  - Repeated variables within a clause (e.g., $C_j = (u_1, u_1, u_2)$) cause zero collisions because all seven clause arguments $w_{j,1}, \bar w_{j,1}, w_{j,2}, \bar w_{j,3}, c_{j,1}, c_{j,2}, c_{j,3}$ are fresh and distinct.
  - Every $\Rightarrow_i$ is a subset of $\to|_{\mathrm{Arg}_i}$, and $\bigcup_i \Rightarrow_i = \to$ (since every $(w_{j,2}, \bar w_{j,3})$ lies in $\Rightarrow_{B_j}$ and every other master attack $e$ lies in $\Rightarrow_{O_e}$).

#### Soundness ($\alpha$ satisfies `NAE-3-SAT` $\implies$ rationalisable with $k = 2$ and strict linear orders)

Let $\alpha : \{u_1, \dots, u_m\} \to \{0, 1\}$ satisfy every clause of the `NAE-3-SAT` instance. Set $\mathrm{Val} := \{0, 1\}$ and define $\mathrm{val} : \mathrm{Arg} \to \{0, 1\}$ by:
- $\mathrm{val}(v_p) := \alpha(u_p)$ and $\mathrm{val}(\bar v_p) := 1 - \alpha(u_p)$ for each $p \in \{1, \dots, m\}$ (so $\mathrm{val}(\lambda(\ell)) = \alpha(\ell)$ and $\mathrm{val}(\bar{\lambda}(\ell)) = 1 - \alpha(\ell)$ for every literal $\ell$);
- for each $j \in \{1, \dots, r\}$:
  $$\begin{aligned}
  \mathrm{val}(w_{j,1}) &:= \alpha(\ell_{j,1}), & \mathrm{val}(\bar w_{j,1}) &:= 1 - \alpha(\ell_{j,1}), & \mathrm{val}(c_{j,1}) &:= 1 - \alpha(\ell_{j,1}), \\
  \mathrm{val}(w_{j,2}) &:= \alpha(\ell_{j,2}), & \mathrm{val}(c_{j,2}) &:= 1 - \alpha(\ell_{j,2}), \\
  \mathrm{val}(\bar w_{j,3}) &:= 1 - \alpha(\ell_{j,3}), & \mathrm{val}(c_{j,3}) &:= \alpha(\ell_{j,3}).
  \end{aligned}$$

Assign each agent a **strict linear order** on $\{0, 1\}$ (whose reflexive closure is a complete weak/total order, hence valid across partial, weak, complete, and strict preference classes):
- $A_p$: set $(1 - \alpha(u_p)) >_{A_p} \alpha(u_p)$. Since $\mathrm{val}(v_p) = \alpha(u_p)$ and $\mathrm{val}(\bar v_p) = 1 - \alpha(u_p)$, we have $\mathrm{val}(\bar v_p) >_{A_p} \mathrm{val}(v_p)$, so $v_p \to \bar v_p$ is defeated, yielding $\Rightarrow_{A_p} = \emptyset$.
- $E_{j,s}$ (with $\mathrm{Arg}_{E_{j,s}} = \{a, b, c_{j,s}\}$): set $(1 - \mathrm{val}(a)) >_{E_{j,s}} \mathrm{val}(a)$. In all three cases $s \in \{1, 2, 3\}$, we have $\mathrm{val}(b) = \mathrm{val}(a)$ and $\mathrm{val}(c_{j,s}) = 1 - \mathrm{val}(a)$ (specifically: for $s = 1$, $\alpha(\ell_{j,1}), \alpha(\ell_{j,1}), 1 - \alpha(\ell_{j,1})$; for $s = 2$, $\alpha(\ell_{j,2}), \alpha(\ell_{j,2}), 1 - \alpha(\ell_{j,2})$; for $s = 3$, $1 - \alpha(\ell_{j,3}), 1 - \alpha(\ell_{j,3}), \alpha(\ell_{j,3})$). Thus $\mathrm{val}(c_{j,s}) >_{E_{j,s}} \mathrm{val}(a)$ and $\mathrm{val}(c_{j,s}) >_{E_{j,s}} \mathrm{val}(b)$, defeating both attacks and yielding $\Rightarrow_{E_{j,s}} = \emptyset$.
- $B_j$: set $(1 - \alpha(\ell_{j,1})) >_{B_j} \alpha(\ell_{j,1})$. Then $\mathrm{val}(\bar w_{j,1}) = 1 - \alpha(\ell_{j,1}) >_{B_j} \alpha(\ell_{j,1}) = \mathrm{val}(w_{j,1})$, so $w_{j,1} \to \bar w_{j,1}$ is defeated. Meanwhile, $w_{j,2} \to \bar w_{j,3}$ is defeated iff $\mathrm{val}(w_{j,2}) = \alpha(\ell_{j,1})$ and $\mathrm{val}(\bar w_{j,3}) = 1 - \alpha(\ell_{j,1})$, i.e., iff $\alpha(\ell_{j,2}) = \alpha(\ell_{j,1})$ and $1 - \alpha(\ell_{j,3}) = 1 - \alpha(\ell_{j,1})$, equivalently $\alpha(\ell_{j,1}) = \alpha(\ell_{j,2}) = \alpha(\ell_{j,3})$. Because $\alpha$ NAE-satisfies $C_j$, this cannot occur; hence $\neg(\mathrm{val}(\bar w_{j,3}) >_{B_j} \mathrm{val}(w_{j,2}))$ and $\Rightarrow_{B_j} = \{(w_{j,2}, \bar w_{j,3})\}$.
- $O_e$ (for each $e = (x, y) \in \to \setminus \{(w_{j,2}, \bar w_{j,3}) : j \in [r]\}$): by direct inspection of every edge listed above, $\mathrm{val}(x) = 1 - \mathrm{val}(y) \ne \mathrm{val}(y)$. Set $\mathrm{val}(x) >_{O_e} \mathrm{val}(y)$; then $\neg(\mathrm{val}(y) >_{O_e} \mathrm{val}(x))$, so $x \Rightarrow_{O_e} y$ survives.

Thus $(\mathbf{AF}, \to)$ is rationalisable with $k = 2$ values and strict linear preference orders.

#### Completeness (Rationalisable with $k \le 2$ and any irreflexive $>_i$ $\implies$ `NAE-3-SAT` YES)

Suppose $(\mathbf{AF}, \to)$ is rationalisable by $(\mathrm{Val}, \mathrm{val}, (\ge_i))$ with $|\mathrm{Val}| \le 2$, where each strict part $>_i$ is irreflexive (no completeness or totality assumed).

- Since $m \ge 1$, agent $A_1$ defeats $v_1 \to \bar v_1$, forcing $\mathrm{val}(\bar v_1) >_{A_1} \mathrm{val}(v_1)$. By irreflexivity of $>_{A_1}$, $\mathrm{val}(v_1) \ne \mathrm{val}(\bar v_1)$, so $|\mathrm{Val}| = 2$. Relabel $\mathrm{Val} = \{0, 1\}$.
- For every $p \in \{1, \dots, m\}$, agent $A_p$ defeats $v_p \to \bar v_p$, so $\mathrm{val}(\bar v_p) >_{A_p} \mathrm{val}(v_p)$, which by irreflexivity forces $\mathrm{val}(\bar v_p) = 1 - \mathrm{val}(v_p)$. Define $\alpha(u_p) := \mathrm{val}(v_p) \in \{0, 1\}$. Then $\mathrm{val}(\lambda(\ell)) = \alpha(\ell)$ and $\mathrm{val}(\bar{\lambda}(\ell)) = 1 - \alpha(\ell)$ for every literal $\ell$.
- For every $j \in \{1, \dots, r\}$ and $s \in \{1, 2, 3\}$, agent $E_{j,s}$ (with $\mathrm{Arg}_{E_{j,s}} = \{a, b, c_{j,s}\}$) defeats both $a \to c_{j,s}$ and $b \to c_{j,s}$, forcing $\mathrm{val}(c_{j,s}) >_{E_{j,s}} \mathrm{val}(a)$ and $\mathrm{val}(c_{j,s}) >_{E_{j,s}} \mathrm{val}(b)$. Because $\mathrm{Val} = \{0, 1\}$ and $>_{E_{j,s}}$ is irreflexive, both $\mathrm{val}(a)$ and $\mathrm{val}(b)$ must equal $1 - \mathrm{val}(c_{j,s})$, hence $\mathrm{val}(b) = \mathrm{val}(a)$. Therefore:
  $$\mathrm{val}(w_{j,1}) = \alpha(\ell_{j,1}), \qquad \mathrm{val}(w_{j,2}) = \alpha(\ell_{j,2}), \qquad \mathrm{val}(\bar w_{j,3}) = 1 - \alpha(\ell_{j,3}).$$
- For every $j \in \{1, \dots, r\}$, agent $B_j$ defeats $w_{j,1} \to \bar w_{j,1}$, forcing $\mathrm{val}(\bar w_{j,1}) >_{B_j} \mathrm{val}(w_{j,1})$, hence $(1 - \alpha(\ell_{j,1})) >_{B_j} \alpha(\ell_{j,1})$. Simultaneously, $B_j$ retains $w_{j,2} \Rightarrow_{B_j} \bar w_{j,3}$, forcing $\neg(\mathrm{val}(\bar w_{j,3}) >_{B_j} \mathrm{val}(w_{j,2}))$. If $\alpha(\ell_{j,1}) = \alpha(\ell_{j,2}) = \alpha(\ell_{j,3}) = t$ for some $t \in \{0, 1\}$, then $\mathrm{val}(w_{j,2}) = t$ and $\mathrm{val}(\bar w_{j,3}) = 1 - t$, so $\neg((1 - t) >_{B_j} t)$, contradicting $(1 - t) >_{B_j} t$. Hence $\alpha(\ell_{j,1}), \alpha(\ell_{j,2}), \alpha(\ell_{j,3})$ are not all equal.

Therefore $\alpha$ satisfies the `NAE-3-SAT` instance.

#### Equivalence for the Unfixed Master-Relation Variant

When the observer agents $O_e$ are included, $\bigcup_i \Rightarrow_i = \to$. If $(\mathbf{AF}, \to')$ is rationalisable by $(\mathrm{Val}, \mathrm{val}, (\ge_i))$ for some irreflexive master relation $\to'$, then $\to = \bigcup_i \Rightarrow_i \subseteq \to'$. Restricting $\to'$ to $\to$ preserves rationalisability with the exact same $(\mathrm{Val}, \mathrm{val}, (\ge_i))$: for every agent $i$ and all $A, B \in \mathrm{Arg}_i$, any removed pair $(A, B) \in \to' \setminus \to$ satisfies $A \not\Rightarrow_i B$ (since $\Rightarrow_i \subseteq \to$) and now also fails $A \to B$, while every remaining pair is unchanged. Conversely, any rationalisation of $(\mathbf{AF}, \to)$ is already a witness for the unfixed variant. Hence the unfixed variant is likewise `NP`-complete. $\square$

---

## 3. Pure-Integer Verification

Command:
```text
.venv/bin/python -B -W error -u targets/airiau-jair5436-af-rat-k2/verify.py
```

Verbatim stdout (exit code `0`):
```text
CLEAN_AIRIAU17_AF_RAT_K2_OK nodes=2579 imports=['ast', 'sys'] | SAT_MIXED sols=4 args=20 edges=19 agents=28 | UNSAT_REP sols=0 | MONO_SAT sols=6 | MONO_UNSAT_5 sols=0 | ALL_CHECKS_PASSED
```

- **What `verify.py` checks:** Runs the exact reduction (with `include_observers=True`; `include_observers=False` was verified separately in clean-room testing), verifies irreflexivity, absence of $2$-cycles, maximum directed path length $\le 2$, exact induced-edge agreement, and $\bigcup_i \Rightarrow_i = \to$, and checks exact solution-set equality (projected onto $v_1, \dots, v_m$) against exhaustive `NAE-3-SAT` enumeration under both `strict_only=False` and `strict_only=True` on four instances: mixed satisfiable (`3` vars, `2` clauses, `4` solutions, `20` args, `19` master edges, `28` agents), repeated-variable unsatisfiable odd $3$-cycle (`0` solutions), monotone positive satisfiable on `4` vars (`6` solutions), and monotone positive unsatisfiable $K_5^{(3)}$ on `5` vars (`0` solutions).
- **Exact AST self-audit metadata:** `nodes=2579`, `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1` (`line 6`: `with open(path, "r", encoding="utf-8") as f:`). Non-call token matches for `open|float|complex|pow|divmod|round|compile`: `line 27` (`isinstance(node.value, (float, complex))`). Note: `self_audit()` does not explicitly check `ast.Name` for `pow`/`divmod`/`round`/`eval`/`exec`/`compile`/`__import__`, all independently confirmed absent.

---

## 4. Scope and Non-Claims

- This proof settles §5 (p. 162) and the second of §8's three open questions (pp. 173–174): multiagent AF rationalisation with $k = 2$ values and varying $\mathrm{Arg}_i$ is `NP`-complete (closing the gap between Proposition 9 for $k \ge 3$ and Proposition 10 for $k = 2$ with common $\mathrm{Arg}_i = \mathrm{Arg}$).
- It does **not** resolve the remaining open questions in §8: (first) single-agent bounded-$k$ rationalisability when completeness of preferences is dropped, or (third) common $\mathrm{Arg}_i = \mathrm{Arg}$ with $k \ge 3$ values; nor does it address bounded $|\mathrm{Arg}_i|$ or undirected master attack graphs.
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
