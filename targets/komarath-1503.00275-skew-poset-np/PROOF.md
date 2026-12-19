# Proof: Skew Comparator Circuits over Finite Bounded Posets Capture $\mathsf{NP}$

## Main Theorem

> **Theorem.** There exists an explicit $70$-element finite bounded poset $P^*$ (with least element $\mathrm{BOT}$ and greatest element $\mathrm{TOP}$, and distinguished Boolean elements $\mathrm{F0} < \mathrm{T1}$) such that for every $a \in \{\mathrm{BOT}, \mathrm{F0}, \mathrm{T1}, \mathrm{TOP}\}$,
> $$(P^*, a)\text{-}\mathsf{SkewCC} = \mathsf{NP}.$$
> Moreover, every finite bounded poset $P$ and every $a \in P$ satisfies $(P, a)\text{-}\mathsf{SkewCC} \subseteq (P, a)\text{-}\mathsf{CC} \subseteq \mathsf{NP}$.

In the reduction establishing $\mathsf{NP} \subseteq (P^*, a)\text{-}\mathsf{SkewCC}$, every comparator gate $g_t = (w_{i_t}, w_{j_t})$ has $i_t \neq j_t$, every syntactically used AND output (i.e., $w_{i_t}$ appears in some later gate $g_s$ with $s > t$, or $i_t = 1$) belongs to a gate in which at least one of $w_{i_t}, w_{j_t}$ is an unmodified line initialized to a **constant** element of $P^*$ (hence skew under both syntactic and semantic definitions), and every gate evaluation on reachable states yields a singleton set except for the variable-guessing gates $\mathrm{n\_Var} \vee \mathrm{n\_n} = \{\mathrm{n\_0}, \mathrm{n\_1}\}$.

*(Recall from `arXiv:1503.00275v2`, Definition 1: a gate $(w_i, w_j)$ updates $w_i$ to some maximal lower bound in $\mathrm{val}(w_i) \wedge \mathrm{val}(w_j)$ and $w_j$ to some minimal upper bound in $\mathrm{val}(w_i) \vee \mathrm{val}(w_j)$, simultaneously using the old values of $w_i, w_j$. A circuit accepts $x$ iff there exists a sequence of nondeterministic choices making $\mathrm{val}_m(w_1) = a$.)*

---

## Step 1: Upper Bound $(P, a)\text{-}\mathsf{SkewCC} \subseteq \mathsf{NP}$

For any finite bounded poset $P$ and any $a \in P$, every skew comparator circuit family over $P$ is in particular a comparator circuit family over $P$, so $(P, a)\text{-}\mathsf{SkewCC} \subseteq (P, a)\text{-}\mathsf{CC} \subseteq \mathsf{NP}$ by Theorem `thm:NP` of `arXiv:1503.00275v2` (a nondeterministic Turing machine constructs $C_{|x|}$ in polynomial time from the logspace uniformity machine, guesses a valid maximal lower bound and minimal upper bound at each gate in order, and accepts iff the final value of $w_1$ equals $a$).

---

## Step 2: Explicit Definition of the $70$-Element Poset $P^*$

Define the $70$-element set $P^*$ partitioned into 5 disjoint parts:

1. **Bounds and Boolean core (4 elements):** $\mathrm{BOT}, \mathrm{TOP}, \mathrm{F0}, \mathrm{T1}$.
2. **Copy block (15 elements):** $c_x, c_y, c_z, c_w, c_p, c_{0p}, c_{1p}, c_{0pp}, c_{1pp}, c_{0po}, c_{1po}, c_{0poo}, c_{1poo}, c_{0o}, c_{1o}$.
3. **SkewAND block (20 elements):** $a_q, a_r, a_v, a_{0q}, a_{1q}, a_{0r}, a_{1r}, a_{0+}, a_{1+}, a_{00}, a_{01}, a_{10}, a_{11}, a_s, a_{0s}, a_{1s}, a_t, a_{0t}, a_{1t}, a_u$.
4. **Nondet block (27 elements):** $n_{\mathrm{Var}}, n_n, n_0, n_1, n_l, n_{lp}, n_{lpp}, n_{0p}, n_{1p}, n_{0pp}, n_{1pp}, n_r, n_{rp}, n_{rpp}, n_{c0p}, n_{c1p}, n_{cc0p}, n_{cc1p}, n_{ccc0p}, n_{ccc1p}, n_{bl}, n_{blp}, n_{blpp}, n_{b0}, n_{b1}, n_{b0p}, n_{b1p}$.
5. **Extremal-acceptance bridges (4 elements):** $z_{\mathrm{top}}, \mathrm{mid}_{\mathrm{top}}, z_{\mathrm{bot}}, \mathrm{mid}_{\mathrm{bot}}$.

Let $\le_{P^*}$ be the reflexive-transitive closure of the following directed relations:

- **Bounds:** $(\mathrm{BOT}, e)$ for all $e \in P^* \setminus \{\mathrm{BOT}\}$, and $(e, \mathrm{TOP})$ for all $e \in P^* \setminus \{\mathrm{TOP}\}$.
- **Boolean core:** $(\mathrm{F0}, \mathrm{T1})$.
- **Copy block:**
  $(c_{0pp}, \mathrm{F0}), (c_{0pp}, c_x), (c_{0pp}, c_{1pp}), (c_{1pp}, \mathrm{T1}), (c_{1pp}, c_x),$
  $(\mathrm{F0}, c_{0p}), (c_x, c_{0p}), (c_{0p}, c_{1p}), (\mathrm{T1}, c_{1p}), (c_x, c_{1p}),$
  $(c_{0po}, c_{0p}), (c_{0po}, c_y), (c_{0po}, c_{1po}), (c_{1po}, c_{1p}), (c_{1po}, c_y),$
  $(c_{0po}, c_{0poo}), (c_z, c_{0poo}), (c_{0poo}, c_{1poo}), (c_{1po}, c_{1poo}), (c_z, c_{1poo}),$
  $(\mathrm{F0}, c_{0poo}), (\mathrm{F0}, c_w), (\mathrm{T1}, c_{1poo}), (\mathrm{T1}, c_w),$
  $(c_{0pp}, c_{0o}), (c_p, c_{0o}), (c_{0o}, c_{1o}), (c_{1pp}, c_{1o}), (c_p, c_{1o}),$
  $(\mathrm{F0}, c_{0o}), (\mathrm{T1}, c_{1o})$.
- **SkewAND block:**
  $(a_{0q}, \mathrm{F0}), (a_{0q}, a_q), (a_{0q}, a_{1q}), (a_{1q}, \mathrm{T1}), (a_{1q}, a_q),$
  $(a_{0q}, a_{0r}), (a_r, a_{0r}), (a_{0r}, a_{1r}), (a_{1q}, a_{1r}), (a_r, a_{1r}),$
  $(a_{0+}, a_{0r}), (a_{0+}, a_v), (a_{0+}, a_{1+}), (a_{1+}, a_{1r}), (a_{1+}, a_v),$
  $(a_{0+}, a_{00}), (\mathrm{F0}, a_{00}), (a_{0+}, a_{01}), (\mathrm{T1}, a_{01}),$
  $(a_{1+}, a_{10}), (\mathrm{F0}, a_{10}), (a_{1+}, a_{11}), (\mathrm{T1}, a_{11}),$
  $(a_{00}, a_{01}), (a_{00}, a_{10}), (a_{01}, a_{11}), (a_{10}, a_{11}),$
  $(a_{0s}, a_{00}), (a_{0s}, a_s), (a_{0s}, a_{1s}), (a_{1s}, a_{11}), (a_{1s}, a_s),$
  $(a_{0s}, a_{0t}), (a_t, a_{0t}), (a_{0t}, a_{1t}), (a_{1s}, a_{1t}), (a_t, a_{1t}),$
  $(\mathrm{F0}, a_{0t}), (\mathrm{F0}, a_u), (\mathrm{T1}, a_{1t}), (\mathrm{T1}, a_u)$.
- **Nondet block:**
  $(n_{\mathrm{Var}}, n_0), (n_{\mathrm{Var}}, n_1), (n_n, n_0), (n_n, n_1),$
  $(n_l, n_{0p}), (n_0, n_{0p}), (n_l, n_{1p}), (n_1, n_{1p}),$
  $(n_{0pp}, n_{lp}), (n_{0pp}, n_{0p}), (n_{1pp}, n_{lp}), (n_{1pp}, n_{1p}),$
  $(n_{lpp}, \mathrm{F0}), (n_{0pp}, \mathrm{F0}), (n_{lpp}, \mathrm{T1}), (n_{1pp}, \mathrm{T1}),$
  $(n_{c0p}, n_l), (n_{c0p}, n_0), (n_{c1p}, n_l), (n_{c1p}, n_1),$
  $(n_{rp}, n_{cc0p}), (n_{c0p}, n_{cc0p}), (n_{rp}, n_{cc1p}), (n_{c1p}, n_{cc1p}),$
  $(n_{ccc0p}, n_{rpp}), (n_{ccc0p}, n_{cc0p}), (n_{ccc1p}, n_{rpp}), (n_{ccc1p}, n_{cc1p}),$
  $(n_r, n_0), (n_{ccc0p}, n_0), (n_r, n_1), (n_{ccc1p}, n_1),$
  $(n_{bl}, n_{b0}), (n_0, n_{b0}), (n_{bl}, n_{b1}), (n_1, n_{b1}),$
  $(n_{b0p}, n_{blp}), (n_{b0p}, n_{b0}), (n_{b1p}, n_{blp}), (n_{b1p}, n_{b1}),$
  $(\mathrm{T1}, n_{blpp}), (\mathrm{T1}, n_{b0p}), (\mathrm{F0}, n_{blpp}), (\mathrm{F0}, n_{b1p})$.
- **Extremal-acceptance bridges:**
  $(\mathrm{F0}, \mathrm{mid}_{\mathrm{top}}), (z_{\mathrm{top}}, \mathrm{mid}_{\mathrm{top}}),$
  $(\mathrm{mid}_{\mathrm{bot}}, \mathrm{T1}), (\mathrm{mid}_{\mathrm{bot}}, z_{\mathrm{bot}})$.

*(Remark: Our SkewAND block fixes two bugs present in Figure `fig:P-skew-poset` of `arXiv:1503.00275v2`: (i) their proof claimed $t \vee 0^s = 1^t$ and $t \vee 1^s = 0^t$ despite $0^s \le 1^s$ and $0^t \le 1^t$, violating monotonicity of $\vee$; we use the monotone map $a_{0s} \vee a_t = a_{0t}$, $a_{1s} \vee a_t = a_{1t}$, then $a_{0t} \wedge a_u = \mathrm{F0}$, $a_{1t} \wedge a_u = \mathrm{T1}$; (ii) line 1381/1383 of `lattice.tex` swapped $(0,1){+}$ and $(1,0){+}$ in the defining relations $1{+} \le (0,1){+}$ and $1 \le (1,0){+}$; we use $a_{0+} \vee \mathrm{T1} = a_{01}$ and $a_{1+} \vee \mathrm{F0} = a_{10}$.)*

**Antisymmetry (why $P^*$ is a valid poset).** The directed generating graph is a DAG (admitting a topological rank function $\rho : P^* \to \{0, 1, \dots, 6\}$ with $\rho(u) < \rho(v)$ for every generating edge $(u, v)$, computed and verified in `verify.py`), so its reflexive-transitive closure $\le_{P^*}$ is reflexive, antisymmetric, and transitive, with least element $\mathrm{BOT}$ and greatest element $\mathrm{TOP}$.

---

## Step 3: Exact Meet and Join Lemma

> **Lemma 1.** In $(P^*, \le_{P^*})$, all of the following meet and join sets hold identically (every set is a singleton except $n_{\mathrm{Var}} \vee n_n = \{n_0, n_1\}$):
>
> 1. **Boolean core:**
>    $\mathrm{F0} \vee \mathrm{F0} = \{\mathrm{F0}\}$, $\mathrm{F0} \vee \mathrm{T1} = \mathrm{T1} \vee \mathrm{F0} = \mathrm{T1} \vee \mathrm{T1} = \{\mathrm{T1}\}$;
>    $\mathrm{F0} \wedge \mathrm{F0} = \mathrm{F0} \wedge \mathrm{T1} = \mathrm{T1} \wedge \mathrm{F0} = \{\mathrm{F0}\}$, $\mathrm{T1} \wedge \mathrm{T1} = \{\mathrm{T1}\}$.
> 2. **Copy block (for $b \in \{0, 1\}$, writing $B_0 := \mathrm{F0}, B_1 := \mathrm{T1}$):**
>    $$B_b \wedge c_x = \{c_{bpp}\}, \qquad B_b \vee c_x = \{c_{bp}\},$$
>    $$c_{bp} \wedge c_y = \{c_{bpo}\}, \qquad c_{bpo} \vee c_z = \{c_{bpoo}\}, \qquad c_{bpoo} \wedge c_w = \{B_b\},$$
>    $$c_{bpp} \vee c_p = \{c_{bo}\}, \qquad c_{bo} \wedge c_w = \{B_b\}.$$
> 3. **SkewAND block (for $b, b' \in \{0, 1\}$):**
>    $$B_b \wedge a_q = \{a_{bq}\}, \qquad a_{bq} \vee a_r = \{a_{br}\}, \qquad a_{br} \wedge a_v = \{a_{b+}\},$$
>    $$a_{b+} \vee B_{b'} = \{a_{bb'}\}, \qquad a_{bb'} \wedge a_s = \{a_{b \wedge b', s}\},$$
>    $$a_{cs} \vee a_t = \{a_{ct}\}, \qquad a_{ct} \wedge a_u = \{B_c\} \quad (c \in \{0, 1\}).$$
> 4. **Nondet block (for $b \in \{0, 1\}$):**
>    $$n_{\mathrm{Var}} \vee n_n = \{n_0, n_1\},$$
>    $$n_l \vee n_b = \{n_{bp}\}, \qquad n_{bp} \wedge n_{lp} = \{n_{bpp}\}, \qquad n_{bpp} \vee n_{lpp} = \{B_b\},$$
>    $$n_l \wedge n_b = \{n_{cbp}\}, \qquad n_{cbp} \vee n_{rp} = \{n_{ccbp}\}, \qquad n_{ccbp} \wedge n_{rpp} = \{n_{cccbp}\}, \qquad n_{cccbp} \vee n_r = \{n_b\},$$
>    $$n_b \vee n_{bl} = \{n_{bb}\}, \qquad n_{bb} \wedge n_{blp} = \{n_{bbp}\}, \qquad n_{bbp} \wedge n_{blpp} = \{B_{1-b}\}.$$
>    *(Note the indexing convention: $n_{b0}, n_{b1}$ denote `n_b0`, `n_b1`, $n_{b0p}, n_{b1p}$ denote `n_b0p`, `n_b1p`, and $n_{cbp}, n_{ccbp}, n_{cccbp}$ denote `n_c0p`/`n_c1p`, `n_cc0p`/`n_cc1p`, `n_ccc0p`/`n_ccc1p`.)*
> 5. **Extremal-acceptance bridges:**
>    $$\mathrm{F0} \vee z_{\mathrm{top}} = \{\mathrm{mid}_{\mathrm{top}}\}, \quad \mathrm{T1} \vee z_{\mathrm{top}} = \{\mathrm{TOP}\}, \qquad \mathrm{F0} \wedge z_{\mathrm{bot}} = \{\mathrm{BOT}\}, \quad \mathrm{T1} \wedge z_{\mathrm{bot}} = \{\mathrm{mid}_{\mathrm{bot}}\}.$$

**Proof.** Every identity is a direct check of minimal upper bounds / maximal lower bounds in the $70$-element finite poset $P^*$. Let us note why the four blocks cannot interfere with one another:
- Let $U_C, U_A, U_N, U_E$ denote the Copy, SkewAND, Nondet, and Bridge element sets (pairwise disjoint, and disjoint from $\{\mathrm{BOT}, \mathrm{TOP}, \mathrm{F0}, \mathrm{T1}\}$).
- The only edges crossing between different blocks pass through $\{\mathrm{F0}, \mathrm{T1}, \mathrm{BOT}, \mathrm{TOP}\}$.
- **No unwanted paths through $\mathrm{F0}, \mathrm{T1}$:** In $U_C$, $c_{0pp}, c_{1pp} \le \mathrm{T1}$ while $c_x, c_y, c_z, c_w, c_p$ are never $\le \mathrm{T1}$ (only $\mathrm{F0} \le c_w$, $\mathrm{F0} \le c_{0p}$, etc.). In $U_A$, $a_{0q}, a_{1q} \le \mathrm{T1}$ and $\mathrm{F0} \le a_{00}, a_{01}, a_{10}, a_{11}, a_{0t}, a_{1t}, a_u$, with no other edges touching $\mathrm{F0}, \mathrm{T1}$ except $a_{0q} \le \mathrm{F0}$ and $\mathrm{T1} \le a_{01}, a_{11}, a_{1t}, a_u$. In $U_N$, $n_{lpp}, n_{0pp}, n_{1pp}, n_{b0p}, n_{b1p} \le \mathrm{T1}$ and $\mathrm{F0} \le n_{blpp}, n_{b1p}$ (plus $\mathrm{T1} \le n_{blpp}, n_{b0p}$). In $U_E$, $\mathrm{F0} \le \mathrm{mid}_{\mathrm{top}}$ and $\mathrm{mid}_{\mathrm{bot}} \le \mathrm{T1}$.
- One crucial cross-block check (illustrative): verify $n_{\mathrm{Var}} \vee n_n = \{n_0, n_1\}$. The outgoing edges from $n_{\mathrm{Var}}$ and $n_n$ go only to $n_0, n_1$ (and $\mathrm{TOP}$). Every element reachable from both $n_{\mathrm{Var}}$ and $n_n$ is reachable from either $n_0$ or $n_1$ (since no element of $U_C \cup U_A \cup U_E$ lies below $n_0$ or $n_1$, and no path from $n_{\mathrm{Var}}$ or $n_n$ can bypass $\{n_0, n_1\}$ except directly to $\mathrm{TOP}$). Since $n_0$ and $n_1$ are incomparable, the minimal upper bounds of $\{n_{\mathrm{Var}}, n_n\}$ are precisely $\{n_0, n_1\}$.
- All 65 meet/join identities (with exact singleton/pair cardinality) are verified exhaustively on the transitive closure matrix of $P^*$ in `verify.py`. $\square$

---

## Step 4: Four Skew Gadgets

In every gadget below, each constant wire is a **fresh, unmodified line** initialized to the named element of $P^*$. Any output marked "discarded" is a line that is never referenced by any subsequent gate and is never the circuit output line $w_1$.

1. **`Nondet()`** — inputs: none; outputs: $(x, \bar{x}) \in \{(\mathrm{F0}, \mathrm{T1}), (\mathrm{T1}, \mathrm{F0})\}$.
   Allocate fresh constant lines $k_1 = n_{\mathrm{Var}}, k_2 = n_n, k_3 = n_l, k_4 = n_{lp}, k_5 = n_{lpp}, k_6 = n_{rp}, k_7 = n_{rpp}, k_8 = n_r, k_9 = n_{bl}, k_{10} = n_{blp}, k_{11} = n_{blpp}$, and emit 10 gates:
   1. $(k_1, k_2)$: $k_2$ receives $w \in \{n_0, n_1\}$ ($k_1$ discarded).
   2. $(k_3, k_2)$: **skew** ($k_3$ constant!); $k_3$ receives $w_2 = n_l \wedge w = n_{cbp}$, $k_2$ receives $w_1 = n_l \vee w = n_{bp}$.
   3. $(k_2, k_4)$: **skew** ($k_4$ constant!); $k_2$ receives $w_3 = w_1 \wedge n_{lp} = n_{bpp}$ ($k_4$ discarded).
   4. $(k_2, k_5)$: $k_5$ receives $x = w_3 \vee n_{lpp} = B_b$ ($k_2$ discarded).
   5. $(k_3, k_6)$: $k_6$ receives $w_4 = w_2 \vee n_{rp} = n_{ccbp}$ ($k_3$ discarded).
   6. $(k_6, k_7)$: **skew** ($k_7$ constant!); $k_6$ receives $w_5 = w_4 \wedge n_{rpp} = n_{cccbp}$ ($k_7$ discarded).
   7. $(k_6, k_8)$: $k_8$ receives $w_6 = w_5 \vee n_r = n_b$ ($k_6$ discarded).
   8. $(k_8, k_9)$: $k_9$ receives $w_7 = w_6 \vee n_{bl} = n_{bb}$ ($k_8$ discarded).
   9. $(k_9, k_{10})$: **skew** ($k_{10}$ constant!); $k_9$ receives $w_8 = w_7 \wedge n_{blp} = n_{bbp}$ ($k_{10}$ discarded).
   10. $(k_9, k_{11})$: **skew** ($k_{11}$ constant!); $k_9$ receives $\bar{x} = w_8 \wedge n_{blpp} = B_{1-b}$ ($k_{11}$ discarded).
   By Lemma 1(4), if gate 1 picks $w = n_b$ ($b \in \{0, 1\}$), then $(x, \bar{x}) = (B_b, B_{1-b})$. Every used AND gate (2, 3, 6, 9, 10) has an unmodified constant line as one input.

2. **`Copy(u)`** — input: $u = B_b$ ($b \in \{0, 1\}$); outputs: $(o_1, o_2) = (B_b, B_b)$.
   Allocate fresh constant lines $k_1 = c_x, k_2 = c_y, k_3 = c_z, k_4 = c_w, k_5 = c_p, k_6 = c_w$, and emit 6 gates:
   1. $(u, k_1)$: **skew** ($k_1$ constant!); $u$ receives $c_{bpp} = u \wedge c_x$, $k_1$ receives $c_{bp} = u \vee c_x$.
   2. $(k_1, k_2)$: **skew** ($k_2$ constant!); $k_1$ receives $c_{bpo} = c_{bp} \wedge c_y$ ($k_2$ discarded).
   3. $(k_1, k_3)$: $k_3$ receives $c_{bpoo} = c_{bpo} \vee c_z$ ($k_1$ discarded).
   4. $(k_3, k_4)$: **skew** ($k_4$ constant!); $k_3$ receives $o_1 = c_{bpoo} \wedge c_w = B_b$ ($k_4$ discarded).
   5. $(u, k_5)$: $k_5$ receives $c_{bo} = c_{bpp} \vee c_p$ ($u$ discarded).
   6. $(k_5, k_6)$: **skew** ($k_6$ constant!); $k_5$ receives $o_2 = c_{bo} \wedge c_w = B_b$ ($k_6$ discarded).
   By Lemma 1(2), $(o_1, o_2) = (B_b, B_b)$. Every used AND gate (1, 2, 4, 6) has an unmodified constant line as one input.

3. **`Or(u, v)`** — inputs: $u = B_b, v = B_{b'}$; output: $v = B_{b \vee b'}$.
   Emit 1 gate: $(u, v)$. The $\vee$-output on $v$ is $B_{b \vee b'}$ by Lemma 1(1); the $\wedge$-output on $u$ is discarded. Zero used AND gates!

4. **`SkewAnd(u, v)`** — inputs: $u = B_b, v = B_{b'}$; output: $o = B_{b \wedge b'}$.
   Allocate fresh constant lines $k_1 = a_q, k_2 = a_r, k_3 = a_v, k_4 = a_s, k_5 = a_t, k_6 = a_u$, and emit 7 gates:
   1. $(u, k_1)$: **skew** ($k_1$ constant!); $u$ receives $u_1 = u \wedge a_q = a_{bq}$ ($k_1$ discarded).
   2. $(u, k_2)$: $k_2$ receives $u_2 = u_1 \vee a_r = a_{br}$ ($u$ discarded).
   3. $(k_2, k_3)$: **skew** ($k_3$ constant!); $k_2$ receives $u_3 = u_2 \wedge a_v = a_{b+}$ ($k_3$ discarded).
   4. $(k_2, v)$: $v$ receives $u_4 = u_3 \vee v = a_{bb'}$ ($k_2$ discarded).
   5. $(v, k_4)$: **skew** ($k_4$ constant!); $v$ receives $u_5 = u_4 \wedge a_s = a_{b \wedge b', s}$ ($k_4$ discarded).
   6. $(v, k_5)$: $k_5$ receives $u_6 = u_5 \vee a_t = a_{b \wedge b', t}$ ($v$ discarded).
   7. $(k_5, k_6)$: **skew** ($k_6$ constant!); $k_5$ receives $o = u_6 \wedge a_u = B_{b \wedge b'}$ ($k_6$ discarded).
   By Lemma 1(3), $o = B_{b \wedge b'}$. Every used AND gate (1, 3, 5, 7) has an unmodified constant line as one input.

*(Note: in `Copy`, `Or`, `SkewAnd`, and `Nondet`, all gate indices satisfy $i \neq j$, and every discarded output line is never referenced again.)*

---

## Step 5: Lower Bound $\mathsf{NP} \subseteq (P^*, a)\text{-}\mathsf{SkewCC}$ for $a \in \{\mathrm{BOT}, \mathrm{F0}, \mathrm{T1}, \mathrm{TOP}\}$

Let $M \subseteq \{0, 1\}^*$ be any language in $\mathsf{NP}$. There exist a polynomial $p(n)$ and a polynomial-time deterministic verifier $V(x, y)$ such that $x \in M \iff \exists y \in \{0, 1\}^{p(|x|)}\ V(x, y) = 1$.

By the standard Cook–Levin circuit construction (plus De Morgan's laws to push all NOT gates to the inputs), there is a logspace-uniform family of polynomial-size Boolean circuits $\{D_n\}_{n \ge 0}$ over $\{\wedge, \vee\}$ (with fan-in $2$ and fan-out at most $2$, plus constant gates $0, 1$ and input literals $x_i, \neg x_i, y_j, \neg y_j$) such that for every $x \in \{0, 1\}^n$ and $y \in \{0, 1\}^{p(n)}$, $D_n(x, y) = V(x, y)$. Similarly, pushing negation through $D_n$ gives a logspace-uniform family $\{\bar{D}_n\}_{n \ge 0}$ computing $\bar{D}_n(x, y) = 1 - V(x, y)$.

For each $n \ge 0$, construct a skew comparator circuit $C_n$ over $P^*$ (with output line $w_1$, reserving index $1$) as follows. Choose $E_n := D_n$ when $a \in \{\mathrm{T1}, \mathrm{TOP}\}$, and $E_n := \bar{D}_n$ when $a \in \{\mathrm{F0}, \mathrm{BOT}\}$.

1. Reserve line $w_1$ initialized to a constant $c_{\mathrm{init}} \in P^*$ (specified in step 5 below); line $w_1$ is untouched until step 5.
2. For each witness variable $y_j$ ($1 \le j \le p(n)$), emit a `Nondet()` gadget producing a pair of lines $(Y_j, \bar{Y}_j) \in \{(\mathrm{F0}, \mathrm{T1}), (\mathrm{T1}, \mathrm{F0})\}$.
3. For each input literal occurrence $x_i$ (resp. $\neg x_i$) needed by $E_n$, allocate a fresh line initialized to $(i, g)$ where $g(0) = \mathrm{F0}, g(1) = \mathrm{T1}$ (resp. $g(0) = \mathrm{T1}, g(1) = \mathrm{F0}$). For each constant $0$ or $1$ occurrence, allocate a fresh line initialized to $\mathrm{F0}$ or $\mathrm{T1}$. For each witness literal $y_j$ (resp. $\neg y_j$), chain `Copy` gadgets on $Y_j$ (resp. $\bar{Y}_j$) to produce one fresh line per fan-out copy used by $E_n$.
4. Traverse the gates of $E_n$ in topological order. For each gate $g$ of $E_n$ with fan-out $f_g \in \{1, 2\}$ (if $g$ is the output gate, $f_g = 1$):
   - If $g$ is an OR gate on inputs $u, v$, emit `Or(u, v)` producing $w$.
   - If $g$ is an AND gate on inputs $u, v$, emit `SkewAnd(u, v)` producing $w$.
   - If $f_g = 2$, emit `Copy(w)` to produce the two distinct lines feeding the two downstream uses of $g$.
   (Notice: if $E_n$ has a fan-out-1 literal directly as its output, let $o$ be that line.)
5. Let $o \in \{\mathrm{F0}, \mathrm{T1}\}$ be the final output line of $E_n$, and route it to $w_1$:
   - If $a = \mathrm{T1}$: set $c_{\mathrm{init}} := \mathrm{F0}$, emit $(o, w_1)$ ($w_1$ receives $o \vee \mathrm{F0} = o$; $o$ discarded). Accepts iff $o = \mathrm{T1} \iff D_n(x, y) = 1$.
   - If $a = \mathrm{F0}$: set $c_{\mathrm{init}} := \mathrm{T1}$, emit $(w_1, o)$ (**skew**, since $w_1$ is unmodified constant $\mathrm{T1}$; $w_1$ receives $\mathrm{T1} \wedge o = o$; $o$ discarded). Accepts iff $o = \mathrm{F0} \iff \bar{D}_n(x, y) = 0 \iff D_n(x, y) = 1$.
   - If $a = \mathrm{TOP}$: set $c_{\mathrm{init}} := \mathrm{BOT}$, allocate fresh constant $k = z_{\mathrm{top}}$, emit $(o, k)$ ($k$ receives $o \vee z_{\mathrm{top}} \in \{\mathrm{mid}_{\mathrm{top}}, \mathrm{TOP}\}$; $o$ discarded), then emit $(k, w_1)$ ($w_1$ receives $k \vee \mathrm{BOT} = k$; $k$ discarded). Accepts iff $o = \mathrm{T1} \iff D_n(x, y) = 1$.
   - If $a = \mathrm{BOT}$: set $c_{\mathrm{init}} := \mathrm{TOP}$, allocate fresh constant $k = z_{\mathrm{bot}}$, emit $(o, k)$ (**skew**, $k$ constant; $o$ receives $o \wedge z_{\mathrm{bot}} \in \{\mathrm{BOT}, \mathrm{mid}_{\mathrm{bot}}\}$; $k$ discarded), then emit $(w_1, o)$ (**skew**, $w_1$ unmodified constant $\mathrm{TOP}$; $w_1$ receives $\mathrm{TOP} \wedge o = o$; $o$ discarded). Accepts iff $o = \mathrm{F0} \iff \bar{D}_n(x, y) = 0 \iff D_n(x, y) = 1$.

**Correctness.** The only nondeterministic gates in $C_n$ are the $p(n)$ gates $n_{\mathrm{Var}} \vee n_n = \{n_0, n_1\}$, giving a bijection between nondeterministic execution paths of $C_n$ and witness strings $y \in \{0, 1\}^{p(n)}$ (setting $y_j = b$ when the $j$-th guess selects $n_b$). By induction on the topological order and Lemma 1, every wire carrying a gate value of $E_n$ evaluates deterministically to $B_{E_n(x, y)}$ (and every `Copy` produces two identical copies of $B_{E_n(x, y)}$). Step 5 outputs $a$ iff $V(x, y) = 1$. Therefore, there exists a nondeterministic path of $C_n(x)$ outputting $a$ iff $x \in M$.

**Skewness.** Every gate in `Nondet`, `Copy`, `Or`, `SkewAnd`, and step 5 either discards its AND output (never referenced by any later gate and not equal to $w_1$) or has at least one input line that has never been modified by any earlier gate and is initialized to a constant element of $P^*$. Thus $C_n$ is skew under both syntactic (ordered-list) and semantic (path-to-$w_1$) definitions.

**Size and uniformity.** Each gate of $E_n$ and each witness bit expands to $O(1)$ lines and $O(1)$ gates, so $C_n$ has $O(|E_n| + p(n)) = \mathrm{poly}(n)$ lines and gates and is constructible in $O(\log n)$ space on input $1^n$ (since $E_n$ is logspace-uniform and every gadget is a fixed constant-size template). (Note also that for any general finite alphabet $\Sigma$, encoding $\Sigma$ in binary reduces the problem directly to the binary case.) Hence $M \in (P^*, a)\text{-}\mathsf{SkewCC}$. $\square$

---

## Remark on `SkewCCVP`

By the exact same construction applied directly to any instance $\varphi$ of `3SAT` (with no `Nondet` input-bit encoding needed—simply emitting `Nondet()` for variables of $\varphi$, `Copy` for fan-outs, `Or` for clauses, and `SkewAnd` for the conjunction of clauses), the evaluation problem $(P^*, a)\text{-}\mathsf{SkewCCVP}$ is $\mathsf{NP}$-complete under logspace many-one reductions for every $a \in \{\mathrm{BOT}, \mathrm{F0}, \mathrm{T1}, \mathrm{TOP}\}$.
