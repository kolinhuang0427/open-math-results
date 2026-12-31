# Undecidability of Time-Bounded Reachability Games on 2-Clock Recursive Timed Automata

## 1. Problem Statement and Main Result

In *Improved Undecidability Results for Reachability Games on Recursive Timed Automata* (GandALF 2014, *EPTCS* **161**, pp. 245–259, `doi:10.4204/EPTCS.161.21`, `arXiv:1408.5968v1`), Shankara Narayanan Krishna, Lakshmi Manasa, and Ashutosh Trivedi prove that time-bounded reachability games on unrestricted recursive timed automata (RTAs) are undecidable with $3$ or more clocks, and state verbatim in Section 5 (`\section{Conclusion}`, `gandalf.tex` in the `arXiv:1408.5968v1` source; the published EPTCS PDF was not separately opened):

> *"The decidability of time-bounded reachability game for recursive timed automata with $2$ clocks is an open problem."*

We resolve this open problem in the negative: **the time-bounded reachability game problem for unrestricted recursive timed automata with $2$ clocks is undecidable**, already for the fixed universal integer time bound $T = 16$ and integer guard/invariant constants in $\{0, 1, 2, 3, 4, 5, 10, 15\}$.

> **Theorem 1 (Main Result).** *The time-bounded reachability game problem for unrestricted recursive timed automata with $2$ clocks is undecidable. Specifically, there is a linear-time reduction mapping any deterministic two-counter machine $M$ to a $2$-clock unrestricted RTA game arena $\Gamma_M = (\mathcal{H}_M, Q_{\mathrm{Ach}}, Q_{\mathrm{Tor}})$ with initial configuration $(\langle \varepsilon \rangle, \mathrm{en}_{\mathrm{init}}, (0, 0))$, final location set $F = \{\mathrm{HALT}, \mathrm{SMILE}\}$, $31$ components, and rectangular constraints using integer constants $\le 15$, such that:*
> 1. *If $M$ halts, then Achilles has a winning strategy in $\Gamma_M$ that guarantees reaching $\llbracket F \rrbracket_{\mathcal{H}_M}$ in finitely many steps and total elapsed time strictly less than $15.5 < 16$ against every strategy of Tortoise.*
> 2. *If $M$ does not halt, then Tortoise has a winning strategy in $\Gamma_M$ that prevents Achilles from ever reaching $\llbracket F \rrbracket_{\mathcal{H}_M}$ (even in unbounded time, and hence a fortiori within time $T = 16$).*

> **Corollary 1 (Time-Bounded Termination Games).** *With the exact same $2$-clock RTA game arena $\Gamma_M$ and terminal configurations $\mathrm{Term}_{\mathcal{H}_M} = \{(\langle \varepsilon \rangle, q, \nu) \in S_{\mathcal{H}_M} : q \in \mathrm{Ex}\}$, the time-bounded termination game problem for unrestricted $2$-clock RTAs is likewise undecidable (already for $T = 16$): whenever Achilles reaches $\mathrm{HALT}$ or $\mathrm{SMILE}$, Achilles unwinds the entire pending call stack in exact elapsed time $0$ to $(\langle \varepsilon \rangle, \mathrm{ex}_{\mathrm{win}}, \nu) \in \mathrm{Term}_{\mathcal{H}_M}$; when $M$ does not halt, Tortoise prevents Achilles from ever reaching $\mathrm{Term}_{\mathcal{H}_M}$.*

**Scope and optimality remarks.**
- **Unrestricted pass-by-value is essential:** Our construction uses pass-by-value sets $P(b) \in \{\{x\}, \{y\}, \emptyset\}$. This cannot be weakened to *glitch-free* RTAs ($P(b) \in \{\{x, y\}, \emptyset\}$), for which reachability and termination games with $2$ clocks (even with $2$ stopwatches) are decidable (Trivedi–Wojtczak 2010; Krishna–Manasa–Trivedi 2014, Theorem 2).
- **Non-hierarchical recursion:** Whereas the $3$-clock construction of Krishna–Manasa–Trivedi (2014) is hierarchical, our $2$-clock reduction uses genuine recursion (the component $\mathrm{Main}$ invokes itself via step boxes). Whether the *hierarchical* $2$-clock time-bounded RTA game is decidable remains a distinct restricted sub-problem.
- **Zero-clock slack and exact arithmetic:** All calculations below are exact over $\mathbb{Q}$ (and verified by the standalone zero-float rational LTS verifier [verify.py](verify.py)).

---

## 2. Preliminaries and Exact RTA / 2CM Conventions

We adhere verbatim to the syntax and semantics of Krishna–Manasa–Trivedi (`arXiv:1408.5968v1`, `prelims.tex`, `definitions.tex`, `2countermachine_intro.tex`).

### 2.1 Recursive Timed Automata and Games

Let $V = \{x, y\}$ be the set of $2$ clocks. A *valuation* is a point $\nu = (\nu(x), \nu(y)) \in \mathbb{R}^2$, with $\mathbf{0} = (0, 0)$. For $X \subseteq V$, $\nu[X := \nu']$ agrees with $\nu'$ on $X$ and with $\nu$ on $V \setminus X$. A *rectangular constraint* $G \in \mathrm{Rect}(V)$ is a finite conjunction of atomic inequalities $v \bowtie k$ with $v \in V$, $k \in \mathbb{Z}$, and $\bowtie \in \{<, \le, =, >, \ge\}$ (plus $\top$ and $\bot$).

An unrestricted $2$-clock **recursive timed automaton (RTA)** is a pair $\mathcal{H} = (V, (\mathcal{H}_1, \dots, \mathcal{H}_r))$ where each component
$$\mathcal{H}_i = (N_i, \mathrm{En}_i, \mathrm{Ex}_i, B_i, Y_i, A_i, X_i, P_i, \mathrm{Inv}_i, E_i, J_i, F_i)$$
consists of:
- finite nodes $N_i$ with disjoint non-empty subsets of entry nodes $\mathrm{En}_i$ and exit nodes $\mathrm{Ex}_i$;
- finite boxes $B_i$, mapping $Y_i : B_i \to \{1, \dots, r\}$, call ports $\mathrm{Call}(b) = \{(b, \mathrm{en}) : \mathrm{en} \in \mathrm{En}_{Y_i(b)}\}$, return ports $\mathrm{Ret}(b) = \{(b, \mathrm{ex}) : \mathrm{ex} \in \mathrm{Ex}_{Y_i(b)}\}$, and locations $Q_i = N_i \cup \mathrm{Call}_i \cup \mathrm{Ret}_i$;
- finite action set $A_i$, transition function $X_i : Q_i \times A_i \rightharpoonup Q_i$ with **no outgoing transitions from call ports or exit nodes**;
- pass-by-value mapping $P_i : B_i \to 2^V$ (remaining clocks are passed by reference);
- invariant $\mathrm{Inv}_i : Q_i \to \mathrm{Rect}(V)$, guard $E_i : Q_i \times A_i \to \mathrm{Rect}(V)$, reset function $J_i : A_i \to 2^V$ (depending only on $a \in A_i$), and constant unit flow $F_i(q) = (1, 1)$ for every $q \in Q_i$.

Component sets $N_i, B_i, A_i, Q_i$ are pairwise disjoint across components; write $N, B, A, Q, \dots$ for their unions.

The LTS semantics $\llbracket \mathcal{H} \rrbracket = (S_{\mathcal{H}}, \mathbb{R}_{\ge 0} \times A, \to_{\mathcal{H}})$ has configurations $s = (\langle \kappa \rangle, q, \nu)$ where $\kappa \in (B \times \mathbb{R}^2)^*$, $q \in Q$, and $\nu \in \llbracket \mathrm{Inv}(q) \rrbracket$, and transitions:
1. **Call port:** if $q = (b, \mathrm{en}) \in \mathrm{Call}(b)$, then $t = 0$, $\kappa' = \langle \kappa, (b, \nu) \rangle$, $q' = \mathrm{en}$, $\nu' = \nu$ (requiring $\nu \in \llbracket \mathrm{Inv}(\mathrm{en}) \rrbracket$).
2. **Exit node:** if $q = \mathrm{ex} \in \mathrm{Ex}$ and $\kappa = \langle \kappa'', (b, \nu'') \rangle$, then $t = 0$, $\kappa' = \kappa''$, $q' = (b, \mathrm{ex}) \in \mathrm{Ret}(b)$, and $\nu' = \nu[P(b) := \nu'']$ (requiring $\nu' \in \llbracket \mathrm{Inv}((b, \mathrm{ex})) \rrbracket$).
3. **Other location:** if $q \in (N \setminus \mathrm{Ex}) \cup \mathrm{Ret}$, then $\kappa' = \kappa$, $q' = X(q, a)$, $\nu + (t', t') \in \llbracket \mathrm{Inv}(q) \rrbracket$ for all $t' \in [0, t]$, $\nu + (t, t) \in \llbracket E(q, a) \rrbracket$, and $\nu' = (\nu + (t, t))[J(a) := \mathbf{0}] \in \llbracket \mathrm{Inv}(q') \rrbracket$.

The **time duration** of a finite run prefix $r = s_0 \xrightarrow{(t_1, a_1)} s_1 \cdots \xrightarrow{(t_m, a_m)} s_m$ is $\mathrm{Time}(r) = \sum_{j=1}^m t_j$. Given a partition $(Q_{\mathrm{Ach}}, Q_{\mathrm{Tor}})$ of $Q$, a time bound $T \in \mathbb{N}$, initial configuration $s_0 = (\langle \varepsilon \rangle, q_0, \mathbf{0})$, and final location set $F \subseteq Q$, **Achilles wins the time-bounded reachability game** (resp., **termination game**) iff Achilles has a strategy $\sigma$ such that for every Tortoise strategy $\tau$, the induced run $\mathrm{Run}(s_0, \sigma, \tau)$ has a finite prefix $r$ ending in $\llbracket F \rrbracket_{\mathcal{H}}$ (resp., $\mathrm{Term}_{\mathcal{H}}$) with $\mathrm{Time}(r) \le T$.

### 2.2 Two-Counter Machines

A deterministic two-counter machine $M = (L, \{c, d\})$ has instructions $L = \{\ell_0, \ell_1, \dots, \ell_L\}$ where $\ell_L$ is `HALT` and each $\ell_i$ ($0 \le i < L$) is one of:
- **Increment:** $\ell_i : r := r + 1;\ \mathrm{goto}\ \ell_j$ ($r \in \{c, d\}$);
- **Decrement:** $\ell_i : r := \max(r - 1, 0);\ \mathrm{goto}\ \ell_j$ ($r \in \{c, d\}$);
- **Zero-check:** $\ell_i : \text{if } (r > 0) \text{ then goto } \ell_j \text{ else goto } \ell_{j'}$ ($r \in \{c, d\}$).

Note that truncated decrement $r := \max(r - 1, 0)$ agrees identically with standard Minsky decrement on every normalized machine (where `DEC` is only executed when $r > 0$) and keeps the transition relation total on all machines. Starting from $(\ell_0, 0, 0)$, the halting problem for deterministic two-counter machines is undecidable (Minsky 1967).

---

## 3. Overcoming the 3-Clock Barrier: Key Mechanisms

In Krishna–Manasa–Trivedi (2014), the $3$-clock time-bounded reduction uses:
- clock $x = 2^{-(k+c)} 3^{-(k+d)}$ for counters,
- clock $y = 2^{-k}$ for step indexing, and
- a third clock $z = 0$ purely to enforce zero-time urgency (`inv: z = 0`) at every control node, return port, and check component.

With only $2$ clocks $\{x, y\}$, we cannot dedicate a third clock to urgency, nor can we hold two independent nonzero values while enforcing $0$-time passage. Our construction eliminates the third clock via three interacting mechanisms:

1. **Single-Clock Counter+Step Encoding with Mode Ping-Pong:**
   At step $k \ge 1$ of the $M$-computation with counter values $(c, d) \in \mathbb{N}^2$, we encode $(c, d, k)$ in **one** active clock as
   $$\alpha_k := \frac{1}{2^c \cdot 3^d \cdot 5^k} \le \frac{1}{5^k} \le \frac{1}{5} < 1,$$
   while keeping the **other** clock at $0$ to enforce zero-time urgency:
   - **Mode $X$:** valuation $(\alpha_k, 0)$, urgency invariant `y = 0`.
   - **Mode $Y$:** valuation $(0, \alpha_k)$, urgency invariant `x = 0`.

   Every atomic arithmetic step ($\mathrm{Div}(n)$ for $n \in \{5, 10, 15\}$, or $\mathrm{Mul}(m)$ for $m \in \{2, 3, 5\}$) switches modes ($X \leftrightarrow Y$) via a single recursive box `stepbox` mapped to $\mathrm{Main}$ with pass-by-value set $P(\mathrm{stepbox}) = \{\text{active clock}\}$. Inside the box, Achilles delays $t \in [0, 1)$ (while the zero clock grows from $0$ to $t < 1$) and immediately resets the active clock to $0$ upon entering a Tortoise node `q_tor` with invariant `active_clock = 0`. From `q_tor` (where delay $0$ is forced!):
   - If Tortoise chooses **`continue`**, play stays inside $\mathrm{Main}$ and jumps straight to the next state in the **opposite mode** with active value $t$ and zero clock $0$. Thus **no copy gadget is needed** and **no return-port slack occurs along simulation**.
   - If Tortoise chooses **`chk_LE`** or **`chk_GE`**, play jumps to shared exit $\mathrm{ex}_{\mathrm{LE}}$ or $\mathrm{ex}_{\mathrm{GE}}$ of $\mathrm{Main}$, popping the top stack frame and restoring the saved pre-step value $\alpha$ in the old active clock while keeping $t$ by reference in the other clock — yielding $(\alpha, t)$ (in Mode $X$) or $(t, \alpha)$ (in Mode $Y$).

2. **Two-Sided Monotonicity Sandwich (Eliminating Unbounded Delay Slack Without a 3rd Clock):**
   Once Tortoise triggers a check from $(\alpha, t)$, both clocks are nonzero, so neither clock can enforce `inv: clock = 0` at intermediate return ports of a repeated unit-wait widget $M_w$. Crucially, however, calling $M_w$ (which waits exact time $1 - w$) $r$ times — the first $r - 1$ times with $P = \{w\}$ and the last with $P = \emptyset$ — under **any** pre-call non-negative delays $s_1, \dots, s_r \ge 0$ with cumulative sums $0 \le S_1 \le \dots \le S_r \le 1 - w_0$ satisfies the **exact telescoping identity** (Lemma 1):
   $$u_{\mathrm{final}} = u_0 + r(1 - w_0) - \sum_{j = 1}^{r - 1} S_j, \qquad \mathrm{Time} = r(1 - w_0) - \sum_{j = 1}^{r - 1} S_j \le r(1 - w_0) \le r.$$
   Because the slack $-\sum_{j=1}^{r-1} S_j$ is **always non-positive**, splitting each equality check $u_0 + r(1 - w_0) = B$ into two one-sided checks defeats all slack:
   - **`LE` check** (guard $u_{\mathrm{final}} \le B$, **Tortoise** owns intermediate delay locations): if the true equation holds, *every* Tortoise delay $S_j \ge 0$ only lowers $u_{\mathrm{final}} \le B$ (and lowers time $\le r$), so Achilles always passes; if Achilles cheated in the $> B$ direction, Tortoise sets all $S_j = 0$ so $u_{\mathrm{final}} > B$, trapping Achilles in `sink`.
   - **`GE` check** (guard $u_{\mathrm{final}} \ge B$, **Achilles** owns intermediate delay locations): if the true equation holds, Achilles sets all $S_j = 0$ so $u_{\mathrm{final}} = B$, passing in time $\le r$; if Achilles cheated in the $< B$ direction (including any overflow $m\alpha \ge 1$ since $t < 1 \le m\alpha$), *every* Achilles delay $S_j \ge 0$ only lowers $u_{\mathrm{final}} < B$, trapping Achilles in `sink`.
   - At the final return port ($j = r$), $P = \emptyset$ leaves $w = 1$ with invariant $w \le 1$, forcing $0$ delay before the final threshold test.

3. **Bounded-Time Zero/Positivity Verification via Prime Stripping:**
   For `ZTEST` and `DEC` on counter $c$ (symmetrically $d$), Achilles declares `zero` or `pos`. If Tortoise challenges:
   - **`VerZero_c`** lets Achilles perform any finite sequence of `Mul(3)` and `Mul(5)` steps and then submit to `tor_fifth` (which tests active clock $= 1/5$ via the same two-sided sandwich `ChkFifthLE`/`ChkFifthGE`). By unique prime factorization, $3^a 5^{b+1} = 2^c 3^d 5^k$ has a solution in $a, b \in \mathbb{N}$ iff $c = 0$!
   - **`VerPosInit_c` $\to$ `VerPosLoop_c`** forces one mandatory `Mul(2)` step, then allows any finite sequence of `Mul(2)`, `Mul(3)`, `Mul(5)` steps before `tor_fifth`. By unique prime factorization, $2^{a+1} 3^b 5^{e+1} = 2^c 3^d 5^k$ has a solution in $a, b, e \in \mathbb{N}$ iff $c \ge 1$!
   - Because honest prime stripping takes $d$ `Mul(3)` + $(k-1)$ `Mul(5)` (or $c$ `Mul(2)` + $d$ `Mul(3)` + $(k-1)$ `Mul(5)`), all intermediate values stay $\le 1/5 < 1$, and the sum of all delays in the verification loop is a geometric series strictly bounded by $\frac{2}{5} + \frac{3}{10} + \frac{1}{4} = \frac{19}{20} < 1$!

---

## 4. Complete Formal Specification of $\mathcal{H}_M$

Fix a deterministic two-counter machine $M = (L, \{c, d\})$ with $L = \{\ell_0, \dots, \ell_L\}$ and $\ell_L = \mathrm{HALT}$. We construct the $2$-clock unrestricted RTA $\mathcal{H}_M$ over $V = \{x, y\}$ with $31$ components:
- $2$ unit-wait components $M_x, M_y$;
- $28$ reusable check components: for each mode $\mu \in \{X, Y\}$ and side $\kappa \in \{\mathrm{LE}, \mathrm{GE}\}$,
  - $\mathrm{ChkDiv}\kappa_{n, \mu}$ for $n \in \{5, 10, 15\}$ ($12$ components),
  - $\mathrm{ChkMul}\kappa_{m, \mu}$ for $m \in \{2, 3, 5\}$ ($12$ components),
  - $\mathrm{ChkFifth}\kappa_{\mu}$ ($4$ components);
- $1$ recursive main component $\mathrm{Main}$.

For mode $\mu \in \{X, Y\}$, write $(\mathrm{act}_\mu, \mathrm{zero}_\mu) = (x, y)$ when $\mu = X$ and $(y, x)$ when $\mu = Y$, and write $\bar{\mu}$ for the opposite mode. Throughout, $\mathrm{Inv} = \top$ and $E = \top$ and $J = \emptyset$ whenever omitted. Call ports and exit nodes have zero outgoing transitions and invariant $\top$ (and may be assigned to Achilles; Rules 1–2 of the LTS semantics force $t = 0$ and a unique successor regardless of owner).

### 4.1 Unit-Wait Components $M_x$ and $M_y$

For $w \in \{x, y\}$, component $M_w$ has:
- **Nodes:** $\mathrm{En}_{M_w} = \{\mathrm{en}_{M_w}\}$, $\mathrm{Ex}_{M_w} = \{\mathrm{ex}_{M_w}\}$, $B_{M_w} = \emptyset$.
- **Ownership & Invariants:** $\mathrm{en}_{M_w} \in Q_{\mathrm{Ach}}$ with $\mathrm{Inv}(\mathrm{en}_{M_w}) = (w \le 1)$; $\mathrm{ex}_{M_w} \in Q_{\mathrm{Ach}}$ with $\mathrm{Inv}(\mathrm{ex}_{M_w}) = \top$.
- **Transition:** $\mathrm{en}_{M_w} \xrightarrow{\mathrm{hit1}_w,\; w = 1,\; \emptyset} \mathrm{ex}_{M_w}$.

### 4.2 Reusable Check Components $\mathcal{C}(\mathrm{name}, w, u, r, B, \kappa)$

Each of the $28$ check components is an instance of the template $\mathcal{C}(\mathrm{name}, w, u, r, B, \kappa)$ with parameters:

| Component Family | Wait clock $w$ | Test clock $u$ | Repetitions $r$ | Bound $B$ | Side $\kappa$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\mathrm{ChkDiv}\kappa_{n, \mu}$ ($n \in \{5, 10, 15\}$) | $\mathrm{zero}_\mu$ | $\mathrm{act}_\mu$ | $n$ | $n$ | $\mathrm{LE}$ or $\mathrm{GE}$ |
| $\mathrm{ChkMul}\kappa_{m, \mu}$ ($m \in \{2, 3, 5\}$) | $\mathrm{act}_\mu$ | $\mathrm{zero}_\mu$ | $m$ | $m$ | $\mathrm{LE}$ or $\mathrm{GE}$ |
| $\mathrm{ChkFifth}\kappa_{\mu}$ | $\mathrm{act}_\mu$ | $\mathrm{zero}_\mu$ | $5$ | $4$ | $\mathrm{LE}$ or $\mathrm{GE}$ |

Set $\mathrm{Own}_\kappa := \mathrm{Tor}$ if $\kappa = \mathrm{LE}$, and $\mathrm{Own}_\kappa := \mathrm{Ach}$ if $\kappa = \mathrm{GE}$. Component $\mathcal{C} = \mathcal{C}(\mathrm{name}, w, u, r, B, \kappa)$ has:
- **Nodes:** $\mathrm{En}_{\mathcal{C}} = \{\mathrm{en}_{\mathcal{C}}\}$ (owner $\mathrm{Own}_\kappa$, $\mathrm{Inv} = (w \le 1)$), $\mathrm{Ex}_{\mathcal{C}} = \{\mathrm{ex\_win}_{\mathcal{C}}\}$ (owner $\mathrm{Ach}$, $\mathrm{Inv} = \top$), and regular node $\mathrm{sink}_{\mathcal{C}}$ (owner $\mathrm{Ach}$, $\mathrm{Inv} = \top$).
- **Boxes:** $b_{\mathcal{C}, 1}, \dots, b_{\mathcal{C}, r}$, each mapped to $M_w$, with pass-by-value sets
  $$P(b_{\mathcal{C}, j}) = \begin{cases} \{w\} & \text{if } 1 \le j \le r - 1, \\ \emptyset & \text{if } j = r. \end{cases}$$
- **Return ports:** for $1 \le j \le r - 1$, $\mathrm{ret}(b_{\mathcal{C}, j}, \mathrm{ex}_{M_w})$ has owner $\mathrm{Own}_\kappa$ and $\mathrm{Inv} = (w \le 1)$; for $j = r$, $\mathrm{ret}(b_{\mathcal{C}, r}, \mathrm{ex}_{M_w})$ has owner $\mathrm{Ach}$ and $\mathrm{Inv} = (w \le 1)$.
- **Transitions** (all resets $\emptyset$, action names unique per component):
  - $\mathrm{en}_{\mathcal{C}} \xrightarrow{\mathrm{call}_{\mathcal{C}, 1},\; \top} (b_{\mathcal{C}, 1}, \mathrm{en}_{M_w})$;
  - for $1 \le j \le r - 1$: $(b_{\mathcal{C}, j}, \mathrm{ex}_{M_w}) \xrightarrow{\mathrm{call}_{\mathcal{C}, j+1},\; \top} (b_{\mathcal{C}, j+1}, \mathrm{en}_{M_w})$;
  - at $(b_{\mathcal{C}, r}, \mathrm{ex}_{M_w})$:
    - if $\kappa = \mathrm{LE}$: guard $(u \le B) \xrightarrow{\mathrm{pass}_{\mathcal{C}}} \mathrm{ex\_win}_{\mathcal{C}}$, and guard $(u > B) \xrightarrow{\mathrm{fail}_{\mathcal{C}}} \mathrm{sink}_{\mathcal{C}}$;
    - if $\kappa = \mathrm{GE}$: guard $(u \ge B) \xrightarrow{\mathrm{pass}_{\mathcal{C}}} \mathrm{ex\_win}_{\mathcal{C}}$, and guard $(u < B) \xrightarrow{\mathrm{fail}_{\mathcal{C}}} \mathrm{sink}_{\mathcal{C}}$;
  - $\mathrm{sink}_{\mathcal{C}} \xrightarrow{\mathrm{loop\_sink}_{\mathcal{C}},\; \top} \mathrm{sink}_{\mathcal{C}}$.

### 4.3 Macro Constructions inside $\mathrm{Main}$

Component $\mathrm{Main}$ has:
- **Shared exit nodes:** $\mathrm{Ex}_{\mathrm{Main}} = \{\mathrm{ex}_{\mathrm{LE}}, \mathrm{ex}_{\mathrm{GE}}, \mathrm{ex}_{\mathrm{win}}\}$ (all $\mathrm{Inv} = \top$).
- **Winning regular nodes:** $\mathrm{HALT}, \mathrm{SMILE} \in Q_{\mathrm{Ach}}$ ($\mathrm{Inv} = \top$), with transitions $\mathrm{HALT} \xrightarrow{\mathrm{to\_win}} \mathrm{ex}_{\mathrm{win}}$ and $\mathrm{SMILE} \xrightarrow{\mathrm{to\_win}} \mathrm{ex}_{\mathrm{win}}$.
- **Helper macro $\mathsf{CallCheck}(q, a, \mathcal{C})$:** creates a fresh box $b_{\mathrm{chk}}$ mapped to check component $\mathcal{C}$ with $P(b_{\mathrm{chk}}) = \emptyset$, return port $(b_{\mathrm{chk}}, \mathrm{ex\_win}_{\mathcal{C}}) \in Q_{\mathrm{Ach}}$ ($\mathrm{Inv} = \top$), and transitions
  $$q \xrightarrow{a,\; \top,\; \emptyset} (b_{\mathrm{chk}}, \mathrm{en}_{\mathcal{C}}), \qquad (b_{\mathrm{chk}}, \mathrm{ex\_win}_{\mathcal{C}}) \xrightarrow{\mathrm{win},\; \top,\; \emptyset} \mathrm{SMILE}.$$
- **Atomic step macro $\mathsf{AddStep}(q_{\mathrm{src}}, a, \mathrm{op}, f, \mu, q_{\mathrm{dst}})$** for $\mathrm{op} \in \{\mathrm{Div}, \mathrm{Mul}\}$, $f \in \{2, 3, 5, 10, 15\}$, mode $\mu \in \{X, Y\}$, and target $q_{\mathrm{dst}}$ in opposite mode $\bar{\mu}$: creates a fresh step index $s$, an entry node $\mathrm{en\_step}_s \in \mathrm{En}_{\mathrm{Main}}$, a regular Tortoise node $q_{\mathrm{tor}, s}$, and a recursive box $\mathrm{stepbox}_s$ mapped to $\mathrm{Main}$ with **$P(\mathrm{stepbox}_s) = \{\mathrm{act}_\mu\}$**:

| Location | Owner | Invariant | Outgoing Transitions (action, guard, reset $\to$ target) |
| :--- | :---: | :---: | :--- |
| $q_{\mathrm{src}}$ | (given) | $\mathrm{zero}_\mu = 0$ | $(a,\; \top,\; \emptyset) \to (\mathrm{stepbox}_s, \mathrm{en\_step}_s)$ |
| $\mathrm{en\_step}_s \in \mathrm{En}_{\mathrm{Main}}$ | $\mathrm{Ach}$ | $\mathrm{zero}_\mu < 1$ | $(\mathrm{delay\_t}_{\mathrm{act}_\mu},\; \top,\; \{\mathrm{act}_\mu\}) \to q_{\mathrm{tor}, s}$ |
| $q_{\mathrm{tor}, s}$ | $\mathrm{Tor}$ | $\mathrm{act}_\mu = 0$ | $(\mathrm{continue},\; \top,\; \emptyset) \to q_{\mathrm{dst}}$; $(\mathrm{chk\_LE},\; \top,\; \emptyset) \to \mathrm{ex}_{\mathrm{LE}}$; $(\mathrm{chk\_GE},\; \top,\; \emptyset) \to \mathrm{ex}_{\mathrm{GE}}$ |
| $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{LE}})$ | $\mathrm{Tor}$ | $w_{\mathrm{op}, \mu} \le 1$ | $\mathsf{CallCheck}(\cdot, \mathrm{go\_chk\_LE}, \mathrm{Chk}\mathrm{op}\mathrm{LE}_{f, \mu})$ |
| $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{GE}})$ | $\mathrm{Ach}$ | $w_{\mathrm{op}, \mu} \le 1$ | $\mathsf{CallCheck}(\cdot, \mathrm{go\_chk\_GE}, \mathrm{Chk}\mathrm{op}\mathrm{GE}_{f, \mu})$ |
| $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{win}})$ | $\mathrm{Ach}$ | $\top$ | $(\mathrm{unwind},\; \top,\; \emptyset) \to \mathrm{ex}_{\mathrm{win}}$ |

Here $w_{\mathrm{op}, \mu} := \mathrm{zero}_\mu$ if $\mathrm{op} = \mathrm{Div}$ and $w_{\mathrm{op}, \mu} := \mathrm{act}_\mu$ if $\mathrm{op} = \mathrm{Mul}$. Notice that all call ports $(\mathrm{stepbox}_s, \mathrm{en}')$ with $\mathrm{en}' \in \mathrm{En}_{\mathrm{Main}} \setminus \{\mathrm{en\_step}_s\}$ are formally in $\mathrm{Call}(\mathrm{stepbox}_s)$ with zero incoming edges, zero outgoing edges, $\mathrm{Inv} = \top$, and owner $\mathrm{Ach}$. Notice also that action $\mathrm{delay\_t}_x$ always resets $\{x\}$, $\mathrm{delay\_t}_y$ always resets $\{y\}$, $\mathrm{guess\_fifth}$ always resets $\{y\}$, and every other action in $\mathrm{Main}$ resets $\emptyset$, so $J_{\mathrm{Main}} : A_{\mathrm{Main}} \to 2^V$ is strictly well-defined as a function of action alone.

### 4.4 Initialization, Equality-to-$\tfrac{1}{5}$, Verification Loops, and Instruction Wiring in $\mathrm{Main}$

1. **Initialization & $\mathrm{tor\_fifth}_\mu$:**
   - Entry node $\mathrm{en}_{\mathrm{init}} \in \mathrm{En}_{\mathrm{Main}}$ (owner $\mathrm{Ach}$, $\mathrm{Inv} = (x < 1)$): $\mathrm{en}_{\mathrm{init}} \xrightarrow{\mathrm{guess\_fifth},\; \top,\; \{y\}} \mathrm{tor}_{\mathrm{init}}$.
   - Node $\mathrm{tor}_{\mathrm{init}}$ (owner $\mathrm{Tor}$, $\mathrm{Inv} = (y = 0)$): transitions $\mathrm{verify\_init} \to \mathrm{tor\_fifth}_X$ and $\mathrm{start\_sim} \to L_{0, X}$.
   - For each $\mu \in \{X, Y\}$, node $\mathrm{tor\_fifth}_\mu$ (owner $\mathrm{Tor}$, $\mathrm{Inv} = (\mathrm{zero}_\mu = 0)$) has $\mathsf{CallCheck}(\mathrm{tor\_fifth}_\mu, \mathrm{chk\_fifth\_LE}, \mathrm{ChkFifthLE}_\mu)$ and $\mathsf{CallCheck}(\mathrm{tor\_fifth}_\mu, \mathrm{chk\_fifth\_GE}, \mathrm{ChkFifthGE}_\mu)$.

2. **Zero-Test and Positivity Verification Loops:**
   For each counter $r \in \{c, d\}$ (let $(p_r, \bar{p}_r) = (2, 3)$ for $r = c$ and $(3, 2)$ for $r = d$) and each mode $\mu \in \{X, Y\}$, create Achilles nodes $\mathrm{VerZero}_{r, \mu}, \mathrm{VerPosInit}_{r, \mu}, \mathrm{VerPosLoop}_{r, \mu}$ with $\mathrm{Inv} = (\mathrm{zero}_\mu = 0)$:
   - From $\mathrm{VerZero}_{r, \mu}$:
     - $\mathsf{AddStep}(\mathrm{VerZero}_{r, \mu}, \mathrm{mul}_{\bar{p}_r}, \mathrm{Mul}, \bar{p}_r, \mu, \mathrm{VerZero}_{r, \bar{\mu}})$;
     - $\mathsf{AddStep}(\mathrm{VerZero}_{r, \mu}, \mathrm{mul}_5, \mathrm{Mul}, 5, \mu, \mathrm{VerZero}_{r, \bar{\mu}})$;
     - $\mathrm{VerZero}_{r, \mu} \xrightarrow{\mathrm{done\_fifth},\; \top,\; \emptyset} \mathrm{tor\_fifth}_\mu$.
   - From $\mathrm{VerPosInit}_{r, \mu}$:
     - $\mathsf{AddStep}(\mathrm{VerPosInit}_{r, \mu}, \mathrm{mand\_mul}_{p_r}, \mathrm{Mul}, p_r, \mu, \mathrm{VerPosLoop}_{r, \bar{\mu}})$.
   - From $\mathrm{VerPosLoop}_{r, \mu}$:
     - $\mathsf{AddStep}(\mathrm{VerPosLoop}_{r, \mu}, \mathrm{mul}_2, \mathrm{Mul}, 2, \mu, \mathrm{VerPosLoop}_{r, \bar{\mu}})$;
     - $\mathsf{AddStep}(\mathrm{VerPosLoop}_{r, \mu}, \mathrm{mul}_3, \mathrm{Mul}, 3, \mu, \mathrm{VerPosLoop}_{r, \bar{\mu}})$;
     - $\mathsf{AddStep}(\mathrm{VerPosLoop}_{r, \mu}, \mathrm{mul}_5, \mathrm{Mul}, 5, \mu, \mathrm{VerPosLoop}_{r, \bar{\mu}})$;
     - $\mathrm{VerPosLoop}_{r, \mu} \xrightarrow{\mathrm{done\_fifth},\; \top,\; \emptyset} \mathrm{tor\_fifth}_\mu$.

3. **2CM Instructions:**
   For every instruction index $i \in \{0, \dots, L\}$ and mode $\mu \in \{X, Y\}$, create Achilles node $L_{i, \mu}$ with $\mathrm{Inv} = (\mathrm{zero}_\mu = 0)$:
   - **HALT ($\ell_L$):** $L_{L, \mu} \xrightarrow{\mathrm{reach\_halt},\; \top,\; \emptyset} \mathrm{HALT}$.
   - **Increment ($\ell_i: r := r + 1;\ \mathrm{goto}\ \ell_j$):** set $f_r := 10$ if $r = c$, $f_r := 15$ if $r = d$, and add
     $$\mathsf{AddStep}(L_{i, \mu}, \mathrm{inc\_div}, \mathrm{Div}, f_r, \mu, L_{j, \bar{\mu}}).$$
   - **Zero-check ($\ell_i:$ if $r > 0$ goto $\ell_j$ else goto $\ell_{j'}$):** create Tortoise nodes $\mathrm{zt}_{i, \mathrm{tz}, \mu}$ and $\mathrm{zt}_{i, \mathrm{tp}, \mu}$ with $\mathrm{Inv} = (\mathrm{zero}_\mu = 0)$, and wire:
     - $L_{i, \mu} \xrightarrow{\mathrm{guess\_zero}} \mathrm{zt}_{i, \mathrm{tz}, \mu}$ and $L_{i, \mu} \xrightarrow{\mathrm{guess\_pos}} \mathrm{zt}_{i, \mathrm{tp}, \mu}$;
     - $\mathrm{zt}_{i, \mathrm{tz}, \mu} \xrightarrow{\mathrm{verify\_zero}} \mathrm{VerZero}_{r, \mu}$ and $\mathsf{AddStep}(\mathrm{zt}_{i, \mathrm{tz}, \mu}, \mathrm{cont\_zero}, \mathrm{Div}, 5, \mu, L_{j', \bar{\mu}})$;
     - $\mathrm{zt}_{i, \mathrm{tp}, \mu} \xrightarrow{\mathrm{verify\_pos}} \mathrm{VerPosInit}_{r, \mu}$ and $\mathsf{AddStep}(\mathrm{zt}_{i, \mathrm{tp}, \mu}, \mathrm{cont\_pos}, \mathrm{Div}, 5, \mu, L_{j, \bar{\mu}})$.
   - **Decrement ($\ell_i: r := \max(r - 1, 0);\ \mathrm{goto}\ \ell_j$):** let $p_r = 2$ if $r = c$ and $3$ if $r = d$. Create Tortoise nodes $\mathrm{dec}_{i, \mathrm{tz}, \mu}, \mathrm{dec}_{i, \mathrm{tp}, \mu}$ ($\mathrm{Inv} = (\mathrm{zero}_\mu = 0)$) and Achilles node $\mathrm{dec}_{i, \mathrm{mid}, \bar{\mu}}$ ($\mathrm{Inv} = (\mathrm{zero}_{\bar{\mu}} = 0)$), and wire:
     - $L_{i, \mu} \xrightarrow{\mathrm{guess\_zero}} \mathrm{dec}_{i, \mathrm{tz}, \mu}$ and $L_{i, \mu} \xrightarrow{\mathrm{guess\_pos}} \mathrm{dec}_{i, \mathrm{tp}, \mu}$;
     - $\mathrm{dec}_{i, \mathrm{tz}, \mu} \xrightarrow{\mathrm{verify\_zero}} \mathrm{VerZero}_{r, \mu}$ and $\mathsf{AddStep}(\mathrm{dec}_{i, \mathrm{tz}, \mu}, \mathrm{cont\_zero}, \mathrm{Div}, 5, \mu, L_{j, \bar{\mu}})$;
     - $\mathrm{dec}_{i, \mathrm{tp}, \mu} \xrightarrow{\mathrm{verify\_pos}} \mathrm{VerPosInit}_{r, \mu}$, $\mathsf{AddStep}(\mathrm{dec}_{i, \mathrm{tp}, \mu}, \mathrm{cont\_pos\_mul}, \mathrm{Mul}, p_r, \mu, \mathrm{dec}_{i, \mathrm{mid}, \bar{\mu}})$, and $\mathsf{AddStep}(\mathrm{dec}_{i, \mathrm{mid}, \bar{\mu}}, \mathrm{cont\_pos\_div5}, \mathrm{Div}, 5, \bar{\mu}, L_{j, \mu})$.

**Syntactic validity and size.** Every component has disjoint non-empty $\mathrm{En}_i, \mathrm{Ex}_i$, pairwise disjoint nodes/boxes/actions/locations across all $31$ components, no outgoing edges on call ports or exit nodes, well-defined $J_i : A_i \to 2^V$, unit clock rates $F_i \equiv (1, 1)$, and rectangular constraints with constants in $\{0, 1, 2, 3, 4, 5, 10, 15\}$. Every regular non-exit node and reachable return port has at least one enabled transition (non-blocking). The number of locations, boxes, and transitions is $O(|L|)$, computable in linear time from $M$.

---

## 5. Proof of Correctness

### Lemma 1 (Exact Telescoping Identity and Two-Sided Sandwich)

*Consider a check component $\mathcal{C} = \mathcal{C}(\mathrm{name}, w, u, r, B, \kappa)$ with $r \ge 2$, entered at $\mathrm{en}_{\mathcal{C}}$ (possibly preceded by a caller return port $\mathrm{rp}$ of the same owner $\mathrm{Own}_\kappa$ with invariant $w \le 1$ and transition $\mathrm{rp} \to (b_{\mathrm{chk}}, \mathrm{en}_{\mathcal{C}})$ with zero resets) from valuation $(w_0, u_0)$ satisfying $0 \le w_0 < 1$ and $u_0 \ge 0$. Let $s_0 \ge 0$ be the delay chosen by $\mathrm{Own}_\kappa$ at $\mathrm{rp}$ (setting $s_0 = 0$ if there is no preceding return port), $s_1' \ge 0$ the delay at $\mathrm{en}_{\mathcal{C}}$, $s_1 := s_0 + s_1'$, and $s_j \ge 0$ ($2 \le j \le r$) the delay at $(b_{\mathcal{C}, j-1}, \mathrm{ex}_{M_w})$. Define $S_j := \sum_{i=1}^j s_i$ for $1 \le j \le r$ (and $S_0 := 0$). Then:*

1. *A delay sequence $(s_0, s_1', s_2, \dots, s_r)$ is legal iff $0 \le S_1 \le \dots \le S_r \le 1 - w_0$.*
2. *Every legal play reaches $(b_{\mathcal{C}, r}, \mathrm{ex}_{M_w})$ with $w = 1$ (forcing $0$ delay there by $\mathrm{Inv} = (w \le 1)$), test-clock value*
   $$u^{(r)} = u_0 + r(1 - w_0) - \sum_{j = 1}^{r - 1} S_j,$$
   *and total elapsed time from the start of the check phase*
   $$\Delta^{(r)} = r(1 - w_0) - \sum_{j = 1}^{r - 1} S_j \le r(1 - w_0) \le r.$$
3. *Consequently, letting $\mathcal{E} := u_0 + r(1 - w_0)$:*
   - *For $\kappa = \mathrm{LE}$ (Tortoise controls $S_j$, pass guard $u \le B$): if $\mathcal{E} = B$, then for **every** legal Tortoise strategy, $u^{(r)} \le B$, so play reaches $\mathrm{ex\_win}_{\mathcal{C}}$ (and $\mathrm{SMILE}$) in elapsed time $\Delta^{(r)} \le r(1 - w_0)$; if $\mathcal{E} > B$, then Tortoise chooses $S_1 = \dots = S_r = 0$, giving $u^{(r)} = \mathcal{E} > B$, forcing Achilles into $\mathrm{sink}_{\mathcal{C}}$ forever.*
   - *For $\kappa = \mathrm{GE}$ (Achilles controls $S_j$, pass guard $u \ge B$): if $\mathcal{E} = B$, then Achilles chooses $S_1 = \dots = S_r = 0$, giving $u^{(r)} = B$, reaching $\mathrm{ex\_win}_{\mathcal{C}}$ (and $\mathrm{SMILE}$) in elapsed time $\Delta^{(r)} = r(1 - w_0)$; if $\mathcal{E} < B$, then for **every** legal Achilles strategy, $u^{(r)} \le \mathcal{E} < B$, forcing Achilles into $\mathrm{sink}_{\mathcal{C}}$ forever.*

*Proof.* We induct on $j \in \{0, 1, \dots, r\}$ that immediately after completing the $j$-th box call (with $j = 0$ meaning before $s_1$): (a) for $j < r$, $w^{(j)} = w_0 + S_j \le 1$; (b) $u^{(j)} = u_0 + j(1 - w_0) - \sum_{i=1}^{j-1} S_i$; and (c) elapsed time is $\Delta^{(j)} = j(1 - w_0) - \sum_{i=1}^{j-1} S_i$ (empty sums $0$).

For $j = 0$, $(w^{(0)}, u^{(0)}, \Delta^{(0)}) = (w_0, u_0, 0)$ trivially holds. For the inductive step $j - 1 \to j$ ($1 \le j \le r$), the delay $s_j \ge 0$ (split as $s_0 + s_1'$ when $j = 1$, with zero resets on the intermediate transition and call port) is legal iff $w^{(j-1)} + s_j = w_0 + S_{j-1} + s_j = w_0 + S_j \le 1$, proving (1). Upon entering $\mathrm{en}_{M_w}$ via box $b_{\mathcal{C}, j}$, the valuation is $(w_0 + S_j,\; u^{(j-1)} + s_j)$. Because $\mathrm{Inv}(\mathrm{en}_{M_w}) = (w \le 1)$ and the sole outgoing transition has guard $w = 1$, the unique legal delay inside $M_w$ is $\delta_j = 1 - (w_0 + S_j) \ge 0$. At $\mathrm{ex}_{M_w}$ we therefore have $w = 1$,
$$u^{(j)} = u^{(j-1)} + s_j + \delta_j = u^{(j-1)} + (1 - w_0) - (S_j - s_j) = u^{(j-1)} + (1 - w_0) - S_{j-1},$$
and identically $\Delta^{(j)} = \Delta^{(j-1)} + (1 - w_0) - S_{j-1}$. Summing over $j = 1, \dots, r$ (using $S_0 = 0$) yields $u^{(r)}$ and $\Delta^{(r)}$. Upon returning from $b_{\mathcal{C}, j}$: for $j < r$, $P(b_{\mathcal{C}, j}) = \{w\}$ restores $w^{(j)} = w_0 + S_j \le 1$ and passes $u^{(j)}$ by reference; for $j = r$, $P(b_{\mathcal{C}, r}) = \emptyset$ keeps $w^{(r)} = 1$ and $u^{(r)}$. At $(b_{\mathcal{C}, r}, \mathrm{ex}_{M_w})$, invariant $w \le 1$ with $w^{(r)} = 1$ forces delay $0$. Since $S_j \ge 0$ for all $j$, $u^{(r)} \le \mathcal{E}$ with equality when $S_1 = \dots = S_{r-1} = 0$, and the pass/fail guards partition $\mathbb{R}$, yielding (3). $\square$

### Lemma 2 (Correctness of Step Checks and Equality-to-$\tfrac{1}{5}$)

*In every reachable configuration of $\mathcal{H}_M$:*
1. **Stack top invariant at $q_{\mathrm{tor}, s}$:** *Whenever play is at $q_{\mathrm{tor}, s}$ (from a step macro $\mathsf{AddStep}$ in mode $\mu$ with pre-step active value $\alpha \in (0, 1)$ and Achilles delay $t \in [0, 1)$ at $\mathrm{en\_step}_s$), the top frame of the call stack is $(\mathrm{stepbox}_s, \nu'')$ with $\nu''(\mathrm{act}_\mu) = \alpha$ and current valuation $\nu(\mathrm{act}_\mu) = 0, \nu(\mathrm{zero}_\mu) = t$.*
   - *Proof:* $\mathrm{en\_step}_s$ has no incoming internal edges, so it is entered only via $(\mathrm{stepbox}_s, \mathrm{en\_step}_s)$ (pushing $(\mathrm{stepbox}_s, \nu'')$), and $q_{\mathrm{tor}, s}$ is entered only via the single edge from $\mathrm{en\_step}_s$ (without pushing or popping). Popping via $\mathrm{ex}_{\mathrm{LE}}$ or $\mathrm{ex}_{\mathrm{GE}}$ therefore always returns to $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{LE}})$ or $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{GE}})$ with restored valuation $\mathrm{act}_\mu = \alpha < 1$ and $\mathrm{zero}_\mu = t < 1$, satisfying both invariants $w_{\mathrm{op}, \mu} \le 1$. $\square$
2. **Division check ($\mathrm{Div}(n)$, $n \in \{5, 10, 15\}$):** *From $(\mathrm{act}_\mu, \mathrm{zero}_\mu) = (\alpha, t)$, we have $\mathcal{E} = \alpha + n(1 - t) = n + (\alpha - nt)$ and $B = n$.*
   - *If $t = \alpha / n$, then $\mathcal{E} = n$, so both $\mathrm{ChkDivLE}_{n, \mu}$ and $\mathrm{ChkDivGE}_{n, \mu}$ allow Achilles to force $\mathrm{SMILE}$ in check time $\le n(1 - t) < n$.*
   - *If $t < \alpha / n$, then $\mathcal{E} > n$, so Tortoise choosing $\mathrm{chk\_LE}$ and $0$ delays forces Achilles into $\mathrm{sink}$.*
   - *If $t > \alpha / n$, then $\mathcal{E} < n$, so Tortoise choosing $\mathrm{chk\_GE}$ forces Achilles into $\mathrm{sink}$ regardless of Achilles's delays.*
3. **Multiplication check ($\mathrm{Mul}(m)$, $m \in \{2, 3, 5\}$):** *From $(\mathrm{act}_\mu, \mathrm{zero}_\mu) = (\alpha, t)$, we have $\mathcal{E} = t + m(1 - \alpha) = m + (t - m\alpha)$ and $B = m$.*
   - *If $m\alpha < 1$ and $t = m\alpha$, then $\mathcal{E} = m$, so both $\mathrm{ChkMulLE}_{m, \mu}$ and $\mathrm{ChkMulGE}_{m, \mu}$ allow Achilles to force $\mathrm{SMILE}$ in check time $\le m(1 - \alpha) < m$.*
   - *If $t > m\alpha$, then $\mathcal{E} > m$, so Tortoise choosing $\mathrm{chk\_LE}$ and $0$ delays forces Achilles into $\mathrm{sink}$.*
   - *If $t < m\alpha$ — **which automatically holds whenever $m\alpha \ge 1$**, since $\mathrm{Inv}(\mathrm{en\_step}_s) = (\mathrm{zero}_\mu < 1)$ forces $t < 1 \le m\alpha$ — then $\mathcal{E} < m$, so Tortoise choosing $\mathrm{chk\_GE}$ forces Achilles into $\mathrm{sink}$ regardless of Achilles's delays.*
4. **Equality-to-$\tfrac{1}{5}$ check ($\mathrm{tor\_fifth}_\mu$):** *Entered with $\mathrm{act}_\mu = v \in [0, 1)$ and $\mathrm{zero}_\mu = 0$ (since every predecessor of $\mathrm{tor\_fifth}_\mu$ has $\mathrm{act}_\mu < 1$ and $\mathrm{zero}_\mu = 0$). Here $\mathcal{E} = 0 + 5(1 - v) = 4 + (1 - 5v)$ and $B = 4$.*
   - *If $v = 1/5$, then $\mathcal{E} = 4$, so both $\mathrm{ChkFifthLE}_\mu$ and $\mathrm{ChkFifthGE}_\mu$ allow Achilles to force $\mathrm{SMILE}$ in check time $\le 5(1 - 1/5) = 4$.*
   - *If $v < 1/5$ (resp. $v > 1/5$), then $\mathcal{E} > 4$ (resp. $\mathcal{E} < 4$), so Tortoise choosing $\mathrm{chk\_fifth\_LE}$ (resp. $\mathrm{chk\_fifth\_GE}$) forces Achilles into $\mathrm{sink}$.*

### Lemma 3 (Soundness, Completeness, and Time Bound of Verification Loops)

*Suppose play enters $\mathrm{VerZero}_{r, \mu}$ or $\mathrm{VerPosInit}_{r, \mu}$ ($r \in \{c, d\}$) with active clock $\alpha = \frac{1}{2^c 3^d 5^k}$ where $c, d \in \mathbb{N}$ and $k \ge 1$ (and zero clock $0$). Write $v_r := c$ if $r = c$, and $v_r := d$ if $r = d$.*

1. **Honest verification succeeds in time $< 19/20$ before $\mathrm{tor\_fifth}$ (and $< 6$ on any challenge):**
   - *If play is at $\mathrm{VerZero}_{c, \mu}$ and $c = 0$:* Achilles applies $d$ honest $\mathrm{Mul}(3)$ steps (producing $3^{-(d-1)} 5^{-k}, \dots, 5^{-k}$) followed by $k - 1$ honest $\mathrm{Mul}(5)$ steps (producing $5^{-(k-1)}, \dots, 5^{-1} = 1/5$), then takes $\mathrm{done\_fifth}$ to $\mathrm{tor\_fifth}$. Every intermediate value is $\le 1/5 < 1$, so no overflow occurs. If Tortoise never challenges during the loop, the loop elapsed time is
     $$\sum_{j = 0}^{d - 1} \frac{1}{3^j 5^k} + \sum_{j = 1}^{k - 1} \frac{1}{5^j} < \frac{3}{2 \cdot 5^k} + \frac{1/5}{1 - 1/5} \le \frac{3}{10} + \frac{1}{4} = \frac{11}{20},$$
     and at $\mathrm{tor\_fifth}$ (active clock $1/5$) Achilles reaches $\mathrm{SMILE}$ in additional time $\le 4$ (total loop + check $< 91/20 = 4.55$). If Tortoise challenges any $\mathrm{Mul}(m)$ ($m \in \{3, 5\}$) inside the loop, Lemma 2(3) gives $\mathrm{SMILE}$ in additional check time $< m \le 5$ (total loop + check $< 11/20 + 5 = 111/20 = 5.55$). Symmetrically, at $\mathrm{VerZero}_{d, \mu}$ when $d = 0$, $c$ steps of $\mathrm{Mul}(2)$ plus $k - 1$ steps of $\mathrm{Mul}(5)$ take loop time $< \frac{2}{5} + \frac{1}{4} = \frac{13}{20}$, total loop + check $< 13/20 + 5 = 113/20 = 5.65$.
   - *If play is at $\mathrm{VerPosInit}_{c, \mu}$ and $c \ge 1$:* Achilles performs the mandatory $\mathrm{Mul}(2)$, then $c - 1$ more $\mathrm{Mul}(2)$ steps, then $d$ $\mathrm{Mul}(3)$ steps, then $k - 1$ $\mathrm{Mul}(5)$ steps, then $\mathrm{done\_fifth}$. All intermediate values are $\le 1/5 < 1$, reaching $1/5$ in loop time
     $$\sum_{j = 0}^{c - 1} \frac{1}{2^j 3^d 5^k} + \sum_{j = 0}^{d - 1} \frac{1}{3^j 5^k} + \sum_{j = 1}^{k - 1} \frac{1}{5^j} < \frac{2}{5^k} + \frac{3}{2 \cdot 5^k} + \frac{1}{4} \le \frac{2}{5} + \frac{3}{10} + \frac{1}{4} = \frac{19}{20} < 1.$$
     (Symmetrically for $\mathrm{VerPosInit}_{d, \mu}$ when $d \ge 1$, stripping all $d$ factors of $3$, then $c$ factors of $2$, then $k - 1$ factors of $5$, with the identical upper bound $\frac{3}{10} + \frac{2}{5} + \frac{1}{4} = \frac{19}{20} < 1$.) Thus any challenge at $\mathrm{tor\_fifth}$ reaches $\mathrm{SMILE}$ in additional time $\le 4$ (loop + check $< 99/20 = 4.95$), and any challenge on an intermediate $\mathrm{Mul}(m)$ ($m \le 5$) reaches $\mathrm{SMILE}$ in additional time $< 5$ (loop + check $< 119/20 = 5.95$).

2. **Dishonest verification is always caught by Tortoise:**
   - Suppose Tortoise uses the step-checking counter-strategy of Lemma 2(3) inside the loop (accepting `continue` iff $t = m\alpha_{\mathrm{cur}}$, and otherwise challenging via `chk_LE`/`chk_GE`) and Lemma 2(4) at $\mathrm{tor\_fifth}$.
   - *If play is at $\mathrm{VerZero}_{c, \mu}$ with $c \ge 1$:* If Achilles cheats on any $\mathrm{Mul}$ step (including being forced to cheat once the active clock reaches $\ge 1/3$, which must occur within finitely many steps if Achilles never takes $\mathrm{done\_fifth}$ since every step multiplies by $\ge 3$ and $\alpha > 0$), Tortoise traps Achilles in $\mathrm{sink}$. If Achilles takes $a \ge 0$ honest $\mathrm{Mul}(3)$ steps and $b \ge 0$ honest $\mathrm{Mul}(5)$ steps and then takes $\mathrm{done\_fifth}$, the active clock at $\mathrm{tor\_fifth}$ is $v = \frac{3^a 5^b}{2^c 3^d 5^k} < 1$. We cannot have $v = 1/5$, since $3^a 5^{b+1} = 2^c 3^d 5^k$ is impossible by unique prime factorization ($2 \mid \mathrm{RHS}$ as $c \ge 1$, while $2 \nmid \mathrm{LHS}$). Hence $v \neq 1/5$, and Lemma 2(4) traps Achilles in $\mathrm{sink}$.
   - *If play is at $\mathrm{VerPosInit}_{c, \mu}$ with $c = 0$:* Every play to $\mathrm{tor\_fifth}$ takes the mandatory $\mathrm{Mul}(2)$ followed by $a \ge 0$ $\mathrm{Mul}(2)$, $b \ge 0$ $\mathrm{Mul}(3)$, and $e \ge 0$ $\mathrm{Mul}(5)$ steps. Again, any cheat or overflow traps Achilles in $\mathrm{sink}$; if all steps are honest, then $v = \frac{2^{a+1} 3^b 5^e}{3^d 5^k} < 1$ cannot equal $1/5$ because $2^{a+1} 3^b 5^{e+1} = 3^d 5^k$ is impossible ($2 \mid \mathrm{LHS}$ since $a + 1 \ge 1$, while $2 \nmid \mathrm{RHS}$). Hence Lemma 2(4) traps Achilles in $\mathrm{sink}$.
   - The cases $\mathrm{VerZero}_{d, \mu}$ ($d \ge 1$) and $\mathrm{VerPosInit}_{d, \mu}$ ($d = 0$) are identical with primes $2$ and $3$ swapped ($3 \mid \mathrm{RHS}$ vs. $3 \nmid \mathrm{LHS}$, and $3 \mid \mathrm{LHS}$ vs. $3 \nmid \mathrm{RHS}$). $\square$

---

## 6. Proof of Theorem 1 and Corollary 1

### 6.1 Soundness ($M$ halts $\implies$ Achilles wins within $T = 16$)

Suppose $M$ halts in $K \ge 0$ instructions along its unique run $(\ell_{i_0}, c_0, d_0), \dots, (\ell_{i_K}, c_K, d_K)$ with $(\ell_{i_0}, c_0, d_0) = (\ell_0, 0, 0)$ and $\ell_{i_K} = \ell_L = \mathrm{HALT}$. Define Achilles's **honest strategy** $\sigma^*$ as follows:
- At $\mathrm{en}_{\mathrm{init}}$: wait exact delay $t = 1/5$ and take $\mathrm{guess\_fifth}$.
- At every $L_{i, \mu}$ with active clock $\alpha = \frac{1}{2^c 3^d 5^k}$: take `reach_halt` (if $\mathrm{HALT}$), `inc_div` (if $\mathrm{INC}$), or `guess_zero` / `guess_pos` according to whether the tested counter $r$ has value $0$ or $> 0$ (all at delay $0$).
- At every $\mathrm{en\_step}_s$: pick the exact honest delay $t = \alpha / n$ (for $\mathrm{Div}(n)$) or $t = m\alpha$ (for $\mathrm{Mul}(m)$).
- Inside $\mathrm{VerZero}_{r, \mu}$ / $\mathrm{VerPosInit}_{r, \mu}$ / $\mathrm{VerPosLoop}_{r, \mu}$: execute the prime-stripping sequence of Lemma 3(1).
- At every Achilles-owned delay location in $\mathrm{Chk*GE}$ (including $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{GE}})$): pick delay $0$; at $(b_{\mathcal{C}, r}, \mathrm{ex}_{M_w})$, pick `pass` at delay $0$; inside $M_w$, take the unique legal delay $1 - w$.

**Simulation invariant and total simulation time.** Along any play where Tortoise always chooses the `continue` / `start_sim` / `cont_*` branches, an immediate induction on $k = 1, \dots, K + 1$ shows that play visits $L_{i_{k-1}, \mu_k}$ (for some $\mu_k \in \{X, Y\}$) with active clock $\alpha_k = \frac{1}{2^{c_{k-1}} 3^{d_{k-1}} 5^k} \le \frac{1}{5^k}$ and zero clock $0$. Crucially, for every instruction $k \ge 1$, the `continue` time elapsed during instruction $k$ is:
- $\mathrm{INC}\ c$ ($\mathrm{Div}(10)$): $\alpha_k / 10 \le \frac{1}{10 \cdot 5^k}$;
- $\mathrm{INC}\ d$ ($\mathrm{Div}(15)$): $\alpha_k / 15 \le \frac{1}{15 \cdot 5^k}$;
- $\mathrm{ZTEST}$ or $\mathrm{DEC}$ at $0$ ($\mathrm{Div}(5)$): $\alpha_k / 5 \le \frac{1}{5 \cdot 5^k}$;
- $\mathrm{DEC}\ c$ at $c_{k-1} \ge 1$ ($\mathrm{Mul}(2)$ then $\mathrm{Div}(5)$): $2\alpha_k = \frac{1}{2^{c_{k-1}-1} 3^{d_{k-1}} 5^k} \le \frac{1}{5^k} < 1$ (no overflow!), followed by $\frac{2\alpha_k}{5} \le \frac{1}{5 \cdot 5^k}$, summing to $\frac{12}{5}\alpha_k \le \frac{6}{5 \cdot 5^k}$;
- $\mathrm{DEC}\ d$ at $d_{k-1} \ge 1$ ($\mathrm{Mul}(3)$ then $\mathrm{Div}(5)$): $3\alpha_k = \frac{1}{2^{c_{k-1}} 3^{d_{k-1}-1} 5^k} \le \frac{1}{5^k} < 1$, followed by $\frac{3\alpha_k}{5} \le \frac{1}{5 \cdot 5^k}$, summing to $\frac{18}{5}\alpha_k \le \frac{6}{5 \cdot 5^k}$.

Every Tortoise decision node along `continue` has invariant `zero_clock = 0`, forcing delay $0$. Therefore, the cumulative time spent along initialization plus any prefix of the simulation is strictly bounded by
$$T_{\mathrm{sim}} < \frac{1}{5} + \sum_{k = 1}^{\infty} \frac{6}{5 \cdot 5^k} = \frac{1}{5} + \frac{6}{5} \cdot \frac{1/5}{1 - 1/5} = \frac{1}{5} + \frac{3}{10} = \frac{1}{2}.$$

Now consider **any** Tortoise strategy $\tau$ against $\sigma^*$:
- **Case 1 (Tortoise never challenges):** Play reaches $L_{i_K, \mu_{K+1}}$ and immediately enters $\mathrm{HALT} \in F$ in $O(K)$ discrete steps and total elapsed time $< \frac{1}{2} < 16$.
- **Case 2 (Tortoise challenges at $\mathrm{tor}_{\mathrm{init}}$):** By Lemma 2(4), Achilles reaches $\mathrm{SMILE} \in F$ in total time $\le \frac{1}{5} + 4 = \frac{21}{5} < 16$.
- **Case 3 (Tortoise challenges at a simulation step $q_{\mathrm{tor}, s}$):** Elapsed time prior to entering the check is $< \frac{1}{2}$, and by Lemma 2(2)–(3) the check time is $< n \le 15$ (for $\mathrm{Div}(n)$) or $< m \le 3$ (for $\mathrm{Mul}(m)$). Hence Achilles reaches $\mathrm{SMILE} \in F$ in finitely many steps and total time strictly less than $\frac{1}{2} + 15 = \frac{31}{2} = 15.5 < 16$.
- **Case 4 (Tortoise challenges at `tz` or `tp` via `verify_zero` or `verify_pos`):** Elapsed time prior to entering the verification loop is $< \frac{1}{2}$, and by Lemma 3(1) Achilles reaches $\mathrm{SMILE} \in F$ (whether Tortoise challenges inside the loop or at $\mathrm{tor\_fifth}$) in additional time $< \frac{19}{20} + 5 = \frac{119}{20}$, for total time strictly less than $\frac{1}{2} + \frac{119}{20} = \frac{129}{20} = 6.45 < 16$.

In all cases, Achilles reaches $\llbracket F \rrbracket_{\mathcal{H}_M}$ in finitely many steps and total time strictly $< 15.5 < 16$.

### 6.2 Completeness ($M$ does not halt $\implies$ Tortoise wins even without time bound)

Suppose $M$ does **not** halt, so its unique run $(\ell_{i_0}, c_0, d_0), (\ell_{i_1}, c_1, d_1), \dots$ is infinite and $i_k \neq L$ for all $k \ge 0$. Define Tortoise's counter-strategy $\tau^*$ (which has access to the play history / current stack):
- At $\mathrm{tor}_{\mathrm{init}}$: if $x = 1/5$, choose `start_sim`; else choose `verify_init`.
- At $\mathrm{tor\_fifth}_\mu$ with active clock $v$: if $v < 1/5$, choose `chk_fifth_LE`; else choose `chk_fifth_GE`.
- At every $q_{\mathrm{tor}, s}$ (with pre-step active value $\alpha$ on top of the stack, current delay $t$, and expected value $t^* = \alpha / n$ for $\mathrm{Div}(n)$ or $t^* = m\alpha$ for $\mathrm{Mul}(m)$):
  - if $t = t^*$, choose `continue`;
  - if $\mathrm{Div}(n)$ and $t < t^*$ (resp. $t > t^*$), choose `chk_LE` (resp. `chk_GE`);
  - if $\mathrm{Mul}(m)$ and $t > t^*$ (resp. $t < t^*$, including $m\alpha \ge 1$), choose `chk_LE` (resp. `chk_GE`).
- At every $\mathrm{zt}_{i, \mathrm{tz}, \mu}$ / $\mathrm{dec}_{i, \mathrm{tz}, \mu}$ (resp. `tp`): if the encoded counter $v_r$ in the current honest clock $\alpha = 2^{-c} 3^{-d} 5^{-k}$ satisfies $v_r = 0$ (resp. $v_r > 0$), choose `cont_zero` (resp. `cont_pos` / `cont_pos_mul`); otherwise choose `verify_zero` (resp. `verify_pos`).
- At every Tortoise-owned delay location in $\mathrm{Chk*LE}$ (including $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{LE}})$): choose delay $0$.

Consider any Achilles strategy $\sigma$ against $\tau^*$:
- **Case A (Achilles never deviates from honest simulation):** By induction on $k \ge 1$, the play never leaves the `continue` simulation path, visits $L_{i_{k-1}, \mu_k}$ with $\alpha_k = 2^{-c_{k-1}} 3^{-d_{k-1}} 5^{-k}$ for all $k \ge 1$, and never visits $\mathrm{SMILE}$ (no check component is ever called) nor $\mathrm{HALT}$ (since $i_{k-1} \neq L$ for all $k \ge 1$).
- **Case B (Achilles makes a first deviation):**
  - If the first deviation is $t \neq 1/5$ at $\mathrm{en}_{\mathrm{init}}$, Lemma 2(4) traps Achilles in $\mathrm{sink}$.
  - If the first deviation is $t \neq t^*$ at a simulation step $\mathrm{en\_step}_s$, Lemma 2(2)–(3) traps Achilles in $\mathrm{sink}$.
  - If the first deviation is a false `guess_zero` (when $v_r \ge 1$) or false `guess_pos` (when $v_r = 0$) at $L_{i, \mu}$, then $\tau^*$ enters $\mathrm{VerZero}_{r, \mu}$ or $\mathrm{VerPosInit}_{r, \mu}$ with exact honest valuation $\alpha_k$, and Lemma 3(2) ensures Achilles is trapped in $\mathrm{sink}$ (and can never reach $\mathrm{SMILE}$ or $\mathrm{HALT}$).

Thus under $\tau^*$, Achilles never reaches $\llbracket F \rrbracket_{\mathcal{H}_M}$ (in any finite time, hence not within $T = 16$). This proves Theorem 1. $\square$

### 6.3 Proof of Corollary 1 (Time-Bounded Termination Game)

Observe that whenever play is inside $\mathrm{Main}$ (in particular at $\mathrm{HALT}$ or $\mathrm{SMILE}$), every box frame currently on the stack is a $\mathrm{stepbox}_s$ mapped to $\mathrm{Main}$ (because check components only call $M_x, M_y$ and never call $\mathrm{Main}$). Every $(\mathrm{stepbox}_s, \mathrm{ex}_{\mathrm{win}})$ has owner $\mathrm{Ach}$, invariant $\top$, and transition $(\mathrm{unwind}, \top, \emptyset) \to \mathrm{ex}_{\mathrm{win}}$, while $\mathrm{HALT}, \mathrm{SMILE} \in Q_{\mathrm{Ach}}$ transition to $\mathrm{ex}_{\mathrm{win}}$. Therefore:
- When $M$ halts, upon reaching $\mathrm{HALT}$ or $\mathrm{SMILE}$ in time $< 15.5 < 16$, Achilles takes `to_win` and `unwind` with delay $0$ at every step, popping every stack frame in exact elapsed time $0$ and reaching $(\langle \varepsilon \rangle, \mathrm{ex}_{\mathrm{win}}, \nu) \in \mathrm{Term}_{\mathcal{H}_M}$ in total time $< 15.5 < 16$.
- When $M$ does not halt, under $\tau^*$ play never visits $\mathrm{HALT}$ or $\mathrm{SMILE}$; the only other exit nodes of $\mathrm{Main}$ ($\mathrm{ex}_{\mathrm{LE}}, \mathrm{ex}_{\mathrm{GE}}$) are only reached from $q_{\mathrm{tor}, s}$ where the stack is non-empty (Lemma 2(1)), and exits of $M_w$ and $\mathrm{Chk*}$ are only reached inside box calls where the stack is non-empty. Hence $\mathrm{Term}_{\mathcal{H}_M}$ is never reached. $\square$

---

## 7. Independent Machine Verification

The standalone Python verifier [verify.py](verify.py) implements the exact RTA syntax, strict zero-float pure-integer rational arithmetic (enforced via an AST check banning `float`, `Decimal`, `Fraction`, and true division `/`), and exact LTS rules 1–3 of Krishna–Manasa–Trivedi (`definitions.tex`):
- Syntactic verification of all $31$ components: disjoint non-empty $\mathrm{En}_i, \mathrm{Ex}_i$, pairwise disjoint nodes/boxes/actions/locations across components, zero outgoing edges on call ports/exits, well-defined $J_i : A_i \to 2^V$, non-blockingness, and rectangular constants $\in \{0, 1, 2, 3, 4, 5, 10, 15\}$.
- Exact rational check of the telescoping identity of Lemma 1, the simulation time bound $1/2$, verification loop time bound $19/20$, total time bound $31/2 < 16$, and unique prime factorization separation.
- Exhaustive LTS simulation on a halting 2CM exercising all instruction types (`INC c`, `INC d`, `ZTEST c/d` on both branches, `DEC c/d` at positive and $0$ counter values, `HALT`): verifies `HALT` + $0$-time stack unwind under `continue` in time $< 1/2$, and sweeps **every** Tortoise challenge point, both challenge branches, three Tortoise delay profiles (`zero`, `half`, `full`), and nested challenges inside `VerZero`/`VerPos`, confirming every branch reaches `SMILE` + $0$-time stack unwind in time $< 16$.
- Adversarial LTS simulation on a non-halting 2CM against Tortoise's counter-strategy $\tau^*$: verifies honest play never wins, and verifies init cheats, step cheats on every instruction type (`Div(5/10/15)`, `Mul(2/3)` — too small, zero, too large), wrong `ZTEST` cheats (including multi-step verification sequences, overflow past $1$, and double-cheats inside `Ver*`), both with zero and adversarial non-zero Achilles delays at `rp_ge` and inside `Chk*GE`, all land in `sink`.

Running `.venv/bin/python -B -W error -u targets/krishna-1408.5968-rta-2clk-tb-game/verify.py` exits with code `0`.
