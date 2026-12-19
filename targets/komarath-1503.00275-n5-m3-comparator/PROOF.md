# Proof: $(N_5^k, z)\text{-}\mathsf{CC} = \mathsf{CC}$, $(N_5^k, z)\text{-}\mathsf{SkewCC} = \mathsf{L}$, and $M_3$ Lower/Obstruction Bounds

## Definitions and Notation

We follow Komarath, Sarma, and Sunil (`arXiv:1503.00275v2`, Section 2 and Definition 1):

- A **comparator circuit** $C = (W, G, f)$ over a finite lattice $L$ consists of $r$ lines $W = \{w_1, \dots, w_r\}$, an ordered list of $m$ gates $G = (g_1, \dots, g_m)$ with $g_t = (w_{i_t}, w_{j_t})$ ($1 \le i_t, j_t \le r$), and initial assignments $f : W \to L \cup \{(p, h) : 1 \le p \le n,\ h : \Sigma \to L\}$.
- On input $x \in \Sigma^n$, line $w_i$ starts with $\mathrm{val}_0(w_i) = f(w_i)$ if $f(w_i) \in L$, or $h(x_p)$ if $f(w_i) = (p, h)$.
- Gate $g_t = (w_{i_t}, w_{j_t})$ updates $(\mathrm{val}_t(w_{i_t}), \mathrm{val}_t(w_{j_t})) := (\mathrm{val}_{t-1}(w_{i_t}) \wedge \mathrm{val}_{t-1}(w_{j_t}),\, \mathrm{val}_{t-1}(w_{i_t}) \vee \mathrm{val}_{t-1}(w_{j_t}))$, leaving all other lines unchanged. (If $i_t = j_t$, idempotence makes $g_t$ a no-op.)
- For an accepting element $z \in L$, $C$ accepts $x$ iff $\mathrm{val}_m(w_1) = z$.
- $(L, z)\text{-}\mathsf{CC}$ is the class of languages decided by logspace-uniform polynomial-size comparator circuit families over $L$ with accepting element $z$. By Proposition 1 of `arXiv:1503.00275v2`, $(L, z)\text{-}\mathsf{CCVP}$ (given a circuit $C$ over $L$ and initial values $\mathrm{val}_0 \in L^r$, decide whether $\mathrm{val}_m(w_1) = z$) is complete for $(L, z)\text{-}\mathsf{CC}$ under logspace many-one reductions.
- $\mathsf{CC} = (\{0, 1\}, 1)\text{-}\mathsf{CC}$ is the standard Boolean comparator circuit class, with logspace-complete problem $\mathsf{CCVP} = (\{0, 1\}, 1)\text{-}\mathsf{CCVP}$.
- In the **wire-DAG representation** of $C$, start with $r$ source vertices $w_1^{(0)}, \dots, w_r^{(0)}$, and for each gate $g_t = (w_{i_t}, w_{j_t})$ ($i_t \neq j_t$) let $a_t, b_t$ be the current wire vertices for lines $i_t, j_t$ and create two fresh vertices $u_t$ (the $\wedge$-output of $g_t$) and $v_t$ (the $\vee$-output of $g_t$), with directed edges $(a_t, u_t), (b_t, u_t), (a_t, v_t), (b_t, v_t)$. Each wire vertex is used as an input by at most one gate. Let $w_1^{\mathrm{fin}}$ be the final vertex on line $w_1$.
- An AND output $u_t$ is **semantically used** if there is a directed path from $u_t$ to $w_1^{\mathrm{fin}}$ in the wire DAG, and **syntactically used** if either $u_t = w_1^{\mathrm{fin}}$ or some gate $g_s$ with $s > t$ touches line $i_t$. Note that semantically used implies syntactically used. A gate $g_t$ is **skew** if at least one of $a_t, b_t$ is an initial wire vertex $w_i^{(0)}$ (carrying a constant in $L$ or a single-coordinate input function $(p, h)$). A circuit is **skew** if every used AND output belongs to a skew gate. $(L, z)\text{-}\mathsf{SkewCC}$ is the class decided by logspace-uniform polynomial-size skew comparator circuit families over $L$ with accepting element $z$. By Theorem `thm:L` of `arXiv:1503.00275v2`, $(\{0,1\}, 1)\text{-}\mathsf{SkewCC} = \mathsf{L}$.

For any integer $r \ge 5$, set $d := r - 3 \ge 2$ and define the **generalized pentagon lattice**
$$N_r = \{0, a_1, a_2, \dots, a_d, c, 1\}$$
with $0 < a_1 < a_2 < \dots < a_d < 1$, $0 < c < 1$, and $c$ incomparable to $a_1, \dots, a_d$. When $r = 5$ ($d = 2$), this is the standard pentagon lattice $N_5 = \{0, a_1, a_2, c, 1\}$ (often written $\{0, a, b, c, 1\}$).

---

## Key Algebraic Lemma for $N_r$

> **Lemma 1.** On $N_r$ ($d = r - 3 \ge 2$), define Boolean predicates $\alpha, \gamma, \beta_2, \dots, \beta_d : N_r \to \{0, 1\}$ by
> $$\alpha(y) := [y \ge a_1], \qquad \gamma(y) := [y \ge c], \qquad \beta_\ell(y) := [y \ge a_\ell] \quad (2 \le \ell \le d).$$
> Then for all $x, y \in N_r$:
> 1. $\alpha(x \wedge y) = \alpha(x) \wedge \alpha(y)$ and $\alpha(x \vee y) = \alpha(x) \vee \alpha(y)$.
> 2. $\gamma(x \wedge y) = \gamma(x) \wedge \gamma(y)$ and $\gamma(x \vee y) = \gamma(x) \vee \gamma(y)$.
> 3. For every $2 \le \ell \le d$,
>    $$\beta_\ell(x \wedge y) = \beta_\ell(x) \wedge \beta_\ell(y), \qquad \beta_\ell(x \vee y) = \beta_\ell(x) \vee \beta_\ell(y) \vee \bigl(\alpha(x \vee y) \wedge \gamma(x \vee y)\bigr).$$
> 4. Writing $\bar{\alpha} = \neg \alpha$, $\bar{\gamma} = \neg \gamma$, and $\bar{\beta}_\ell = \neg \beta_\ell$, De Morgan's laws give
>    $$\bar{\alpha}(x \wedge y) = \bar{\alpha}(x) \vee \bar{\alpha}(y), \qquad \bar{\alpha}(x \vee y) = \bar{\alpha}(x) \wedge \bar{\alpha}(y),$$
>    $$\bar{\gamma}(x \wedge y) = \bar{\gamma}(x) \vee \bar{\gamma}(y), \qquad \bar{\gamma}(x \vee y) = \bar{\gamma}(x) \wedge \bar{\gamma}(y),$$
>    $$\bar{\beta}_\ell(x \wedge y) = \bar{\beta}_\ell(x) \vee \bar{\beta}_\ell(y), \qquad \bar{\beta}_\ell(x \vee y) = \bar{\beta}_\ell(x) \wedge \bar{\beta}_\ell(y) \wedge \bigl(\bar{\alpha}(x \vee y) \vee \bar{\gamma}(x \vee y)\bigr).$$
> 5. Every element $z \in N_r$ is uniquely characterized by a conjunction of at most $3$ values from $\{\alpha, \bar{\alpha}, \gamma, \bar{\gamma}, \beta_2, \bar{\beta}_2, \dots, \beta_d, \bar{\beta}_d\}$:
>    - $[y = 0] = \bar{\alpha}(y) \wedge \bar{\gamma}(y)$,
>    - $[y = c] = \bar{\alpha}(y) \wedge \gamma(y)$,
>    - $[y = 1] = \alpha(y) \wedge \gamma(y)$,
>    - $[y = a_1] = \alpha(y) \wedge \bar{\beta}_2(y) \wedge \bar{\gamma}(y)$,
>    - $[y = a_\ell] = \beta_\ell(y) \wedge \bar{\beta}_{\ell+1}(y) \wedge \bar{\gamma}(y)$ for $2 \le \ell \le d - 1$,
>    - $[y = a_d] = \beta_d(y) \wedge \bar{\gamma}(y)$.

**Proof.**
1. $\alpha^{-1}(1) = \{a_1, \dots, a_d, 1\} = {\uparrow} a_1$ is a principal filter, hence closed under $\wedge$ and upward-closed; therefore $x \wedge y \in {\uparrow} a_1 \iff (x \in {\uparrow} a_1 \wedge y \in {\uparrow} a_1)$. Its complement $\alpha^{-1}(0) = \{0, c\} = {\downarrow} c$ is a principal ideal, hence closed under $\vee$ and downward-closed; therefore $x \vee y \in {\downarrow} c \iff (x \in {\downarrow} c \wedge y \in {\downarrow} c)$, i.e., $\alpha(x \vee y) = \alpha(x) \vee \alpha(y)$.
2. Symmetrically, $\gamma^{-1}(1) = \{c, 1\} = {\uparrow} c$ is a principal filter and $\gamma^{-1}(0) = \{0, a_1, \dots, a_d\} = {\downarrow} a_d$ is a principal ideal, so $\gamma$ is a lattice homomorphism.
3. For $2 \le \ell \le d$, $\beta_\ell^{-1}(1) = {\uparrow} a_\ell$ is a principal filter, so $\beta_\ell(x \wedge y) = \beta_\ell(x) \wedge \beta_\ell(y)$. For joins, let $S_\ell := \beta_\ell^{-1}(0) = \{0, c, a_1, \dots, a_{\ell-1}\}$.
   - If $\beta_\ell(x) = 1$ or $\beta_\ell(y) = 1$, then $x \vee y \ge a_\ell$, so $\beta_\ell(x \vee y) = 1$, matching the RHS.
   - If $\alpha(x \vee y) \wedge \gamma(x \vee y) = 1$, then $x \vee y \ge a_1$ and $x \vee y \ge c$, so $x \vee y = a_1 \vee c = 1 \ge a_\ell$, giving $\beta_\ell(x \vee y) = 1$, matching the RHS.
   - Conversely, suppose $\beta_\ell(x) = \beta_\ell(y) = 0$ (so $x, y \in S_\ell$) and $\alpha(x \vee y) \wedge \gamma(x \vee y) = 0$ (so $x \vee y \neq 1$). The only pairs in $S_\ell$ whose join is outside $S_\ell$ are $\{c, a_i\}$ with $1 \le i \le \ell - 1$, and all such pairs have join $c \vee a_i = 1$. Since $x \vee y \neq 1$, we must have $x \vee y \in S_\ell$, i.e., $\beta_\ell(x \vee y) = 0$, matching the RHS.
4. Follows directly from (1)–(3) by negation and De Morgan's laws.
5. Check each set intersection in $N_r$:
   - $\bar{\alpha}^{-1}(1) \cap \bar{\gamma}^{-1}(1) = \{0, c\} \cap \{0, a_1, \dots, a_d\} = \{0\}$.
   - $\bar{\alpha}^{-1}(1) \cap \gamma^{-1}(1) = \{0, c\} \cap \{c, 1\} = \{c\}$.
   - $\alpha^{-1}(1) \cap \gamma^{-1}(1) = \{a_1, \dots, a_d, 1\} \cap \{c, 1\} = \{1\}$.
   - For $1 \le \ell \le d - 1$ (writing $\beta_1 := \alpha$), $\beta_\ell^{-1}(1) \cap \bar{\beta}_{\ell+1}^{-1}(1) \cap \bar{\gamma}^{-1}(1) = \{a_\ell, \dots, a_d, 1\} \cap \{0, c, a_1, \dots, a_\ell\} \cap \{0, a_1, \dots, a_d\} = \{a_\ell\}$.
   - $\beta_d^{-1}(1) \cap \bar{\gamma}^{-1}(1) = \{a_d, 1\} \cap \{0, a_1, \dots, a_d\} = \{a_d\}$. $\square$

---

## Theorem 1: $(L, z)\text{-}\mathsf{CC} = \mathsf{CC}$ for $L = D \times \prod_{j=1}^t N_{r_j}$

> **Theorem 1.** Let $D$ be any finite distributive lattice, let $t \ge 0$ and $r_1, \dots, r_t \ge 5$ be integers, and let $L := D \times \prod_{j=1}^t N_{r_j}$ (with coordinatewise order, meet, and join). Then for every $z \in L$,
> $$(L, z)\text{-}\mathsf{CC} = \mathsf{CC}.$$
> In particular, $(N_5^k, z)\text{-}\mathsf{CC} = \mathsf{CC}$ for every $k \ge 1$ and every $z \in N_5^k$.

*(If $L$ is trivial, i.e., $|L| = 1$, we understand $D$ non-trivial or $t \ge 1$, so $|L| \ge 2$.)*

### Proof of Theorem 1

**Direction $\mathsf{CC} \subseteq (L, z)\text{-}\mathsf{CC}$ ($|L| \ge 2$).**
Let $0_L$ and $1_L$ be the least and greatest elements of $L$, with $0_L < 1_L$. Let $C$ be a Boolean comparator circuit on $r$ lines and $m$ gates.
- If $z \neq 0_L$, view each Boolean initial value $0, 1$ as $0_L, 1_L \in L$. Append one fresh line $w_{r+1}$ initialized to $z$ and append a final gate $(w_1, w_{r+1})$. Since $\{0_L, 1_L\}$ is a sublattice of $L$, before the final gate $\mathrm{val}_m(w_1) \in \{0_L, 1_L\}$ equals the Boolean output of $C$. After the final gate, $\mathrm{val}_{m+1}(w_1) = \mathrm{val}_m(w_1) \wedge z$, which equals $z$ if $\mathrm{val}_m(w_1) = 1_L$ and $0_L \neq z$ if $\mathrm{val}_m(w_1) = 0_L$.
- If $z = 0_L$, form the De Morgan dual Boolean circuit $\bar{C}$ by complementing every initial value ($0 \leftrightarrow 1$) and reversing every gate $(w_i, w_j) \mapsto (w_j, w_i)$. By induction on $t$, $\mathrm{val}^{\bar{C}}_t(w_i) = 1 - \mathrm{val}^C_t(w_i)$ for all $t, i$. Embed $\{0, 1\}$ as $\{0_L, 1_L\} \subseteq L$; then $\bar{C}$ outputs $0_L$ iff $C$ outputs $1$.

Both transformations run in logspace and add at most $1$ line and $1$ gate.

**Direction $(N_r, z)\text{-}\mathsf{CC} \subseteq \mathsf{CC}$ for fixed $r \ge 5$ and $z \in N_r$.**
By Proposition 1 of `arXiv:1503.00275v2`, it suffices to give a logspace many-one reduction from $(N_r, z)\text{-}\mathsf{CCVP}$ to $\mathsf{CCVP}$. Let $(C, y)$ be an instance of $(N_r, z)\text{-}\mathsf{CCVP}$ with $r_w$ lines $w_1, \dots, w_{r_w}$, initial values $y = (y_1, \dots, y_{r_w}) \in N_r^{r_w}$, and $m$ gates $g_1, \dots, g_m$ with $g_t = (w_{i_t}, w_{j_t})$. (If $m = 0$, emit a 1-line, 0-gate Boolean circuit initialized to $[y_1 = z]$. Any self-gate with $i_t = j_t$ is a no-op and is skipped.)

We construct a single Boolean comparator circuit $C'$ on disjoint blocks of lines as follows. For any predicate $h \in \{\alpha, \gamma, \bar{\alpha}, \bar{\gamma}\}$ and any $0 \le t \le m$, define a **fresh prefix block** $\mathcal{B}(h, t)$ consisting of $r_w$ fresh lines initialized to $h(y_1), \dots, h(y_{r_w})$ followed by the first $t$ gates: for $s = 1, \dots, t$ (skipping $i_s = j_s$), emit $(i_s, j_s)$ if $h \in \{\alpha, \gamma\}$, or the reversed gate $(j_s, i_s)$ if $h \in \{\bar{\alpha}, \bar{\gamma}\}$ (using local line indices inside the block). By Lemma 1(1)–(2),(4) and induction on $t$, after executing $\mathcal{B}(h, t)$, its $i$-th line holds exactly $h(\mathrm{val}_t(w_i))$.

For any $\ell \in \{2, \dots, d\}$, we construct a **$\beta_\ell$-block** $\mathcal{B}(\beta_\ell)$ on $r_w$ main lines $b_1, \dots, b_{r_w}$ initialized to $\beta_\ell(y_1), \dots, \beta_\ell(y_{r_w})$:
- For $t = 1, \dots, m$ (skipping $i_t = j_t$):
  1. Allocate fresh prefix blocks $A_t := \mathcal{B}(\alpha, t)$ and $G_t := \mathcal{B}(\gamma, t)$ and execute them. Let $a_t$ (resp. $\tilde{g}_t$) be line $j_t$ of $A_t$ (resp. $G_t$), which holds $\alpha(\mathrm{val}_t(w_{j_t}))$ (resp. $\gamma(\mathrm{val}_t(w_{j_t}))$).
  2. Emit gate $(a_t, \tilde{g}_t)$. Now line $a_t$ holds $e_t := \alpha(\mathrm{val}_t(w_{j_t})) \wedge \gamma(\mathrm{val}_t(w_{j_t}))$. (Note that $a_t$ is never touched before this step by any other block, and is never reused after step 4.)
  3. Emit gate $(b_{i_t}, b_{j_t})$. Now $b_{i_t}$ holds $\beta_\ell(\mathrm{val}_{t-1}(w_{i_t})) \wedge \beta_\ell(\mathrm{val}_{t-1}(w_{j_t}))$ and $b_{j_t}$ holds $\beta_\ell(\mathrm{val}_{t-1}(w_{i_t})) \vee \beta_\ell(\mathrm{val}_{t-1}(w_{j_t}))$.
  4. Emit gate $(a_t, b_{j_t})$. Now $b_{j_t}$ holds $\beta_\ell(\mathrm{val}_{t-1}(w_{i_t})) \vee \beta_\ell(\mathrm{val}_{t-1}(w_{j_t})) \vee e_t$.

By Lemma 1(3) and induction on $t$ (since $\mathrm{val}_t(w_{j_t}) = \mathrm{val}_{t-1}(w_{i_t}) \vee \mathrm{val}_{t-1}(w_{j_t})$ and all other lines are unchanged), at the end of $\mathcal{B}(\beta_\ell)$ line $b_i$ holds exactly $\beta_\ell(\mathrm{val}_m(w_i))$.

Symmetrically, for any $\ell \in \{2, \dots, d\}$, we construct a **$\bar{\beta}_\ell$-block** $\mathcal{B}(\bar{\beta}_\ell)$ on $r_w$ main lines $\bar{b}_1, \dots, \bar{b}_{r_w}$ initialized to $\bar{\beta}_\ell(y_1), \dots, \bar{\beta}_\ell(y_{r_w})$:
- For $t = 1, \dots, m$ (skipping $i_t = j_t$):
  1. Allocate and execute fresh prefix blocks $\bar{A}_t := \mathcal{B}(\bar{\alpha}, t)$ and $\bar{G}_t := \mathcal{B}(\bar{\gamma}, t)$; let $\bar{a}_t, \bar{g}_t$ be their $j_t$-th lines.
  2. Emit gate $(\bar{a}_t, \bar{g}_t)$. Now line $\bar{g}_t$ holds $\bar{e}_t := \bar{\alpha}(\mathrm{val}_t(w_{j_t})) \vee \bar{\gamma}(\mathrm{val}_t(w_{j_t}))$.
  3. Emit the **reversed** gate $(\bar{b}_{j_t}, \bar{b}_{i_t})$. Now $\bar{b}_{j_t}$ holds $\bar{\beta}_\ell(\mathrm{val}_{t-1}(w_{j_t})) \wedge \bar{\beta}_\ell(\mathrm{val}_{t-1}(w_{i_t}))$ and $\bar{b}_{i_t}$ holds $\bar{\beta}_\ell(\mathrm{val}_{t-1}(w_{j_t})) \vee \bar{\beta}_\ell(\mathrm{val}_{t-1}(w_{i_t}))$.
  4. Emit gate $(\bar{b}_{j_t}, \bar{g}_t)$. Now $\bar{b}_{j_t}$ holds $\bar{\beta}_\ell(\mathrm{val}_{t-1}(w_{i_t})) \wedge \bar{\beta}_\ell(\mathrm{val}_{t-1}(w_{j_t})) \wedge \bar{e}_t$.

By Lemma 1(4) and induction on $t$, at the end of $\mathcal{B}(\bar{\beta}_\ell)$ line $\bar{b}_i$ holds exactly $\bar{\beta}_\ell(\mathrm{val}_m(w_i))$.

Finally, by Lemma 1(5), $[ \mathrm{val}_m(w_1) = z ]$ is the conjunction of $s \in \{2, 3\}$ literals $h_1(\mathrm{val}_m(w_1)), \dots, h_s(\mathrm{val}_m(w_1))$. Allocate $s$ completely disjoint blocks computing these $s$ bits (using $\mathcal{B}(h_q, m)$ when $h_q \in \{\alpha, \gamma, \bar{\alpha}, \bar{\gamma}\}$, and $\mathcal{B}(h_q)$ when $h_q \in \{\beta_\ell, \bar{\beta}_\ell\}$), obtaining output lines $o_1, \dots, o_s$. Combine them with $s - 1$ comparator gates: $(o_1, o_2)$, and (if $s = 3$) $(o_1, o_3)$, so line $o_1$ holds $\bigwedge_{q=1}^s h_q(\mathrm{val}_m(w_1)) = [\mathrm{val}_m(w_1) = z]$. Prepend a dummy line $w'_1$ initialized to $0$ (if $o_1$ is not already line $1$) and append a final gate $(o_1, w'_1)$, placing $o_1 \vee 0 = o_1$ onto line $w'_1$.

- **Size:** Each block $\mathcal{B}(h_q)$ uses $r_w + 2m r_w$ lines and at most $m(2m + 3) + m = 2m^2 + 4m$ gates (since every $\mathcal{B}(h, t)$ has $r_w$ lines and $\le t \le m$ gates). With $s \le 3$, $C'$ has at most $1 + 3(2m + 1)r_w = O(m r_w)$ lines and at most $3(2m^2 + 4m) + 3 = O(m^2)$ gates.
- **Logspace computability:** Every line index is addressed by a fixed-width tuple $(\text{block}, \text{copy } t, \text{local line})$, and each gate is emitted in a constant-depth loop using $O(\log(r_w + m))$ workspace.
- **Correctness:** Exact by induction on $t$ and Lemma 1(5). (Note: the exact same construction maps any logspace-uniform, $\mathsf{AC}^0$-uniform, or non-uniform annotated comparator circuit family over $N_r$ to one over $\{0, 1\}$, because composing $h \in \{\alpha, \gamma, \bar{\alpha}, \bar{\gamma}, \beta_\ell, \bar{\beta}_\ell\}$ with any single-bit input function $g : \{0, 1\} \to N_r$ yields a function in $\{0, 1, x_p, \neg x_p\}$.)

**Extension to $L = D \times \prod_{j=1}^t N_{r_j}$.**
A comparator circuit $C$ over $L$ acts independently on each factor coordinate: $\mathrm{val}_m(w_1) = z = (z_0, z_1, \dots, z_t)$ iff $\mathrm{val}_m^{(0)}(w_1) = z_0$ in $D$ and $\mathrm{val}_m^{(j)}(w_1) = z_j$ in $N_{r_j}$ for all $1 \le j \le t$. By Birkhoff's representation theorem (Theorem `thm:birkhoff` of `arXiv:1503.00275v2`), $D$ embeds as a sublattice of $\{0, 1\}^{|D|}$, so testing $\mathrm{val}_m^{(0)}(w_1) = z_0$ reduces in logspace to at most $|D|$ disjoint Boolean comparator circuits (negated via De Morgan duality for the $0$-coordinates of $z_0$, and unchanged for the $1$-coordinates). Combining these $|D|$ output bits and the $t$ output bits from the $N_{r_j}$-to-$\mathsf{CCVP}$ reductions on disjoint lines via $|D| + t - 1$ comparator $\wedge$-gates yields a single Boolean comparator circuit of size $O((|D| + t) m^2)$ and $O((|D| + t) m r_w)$ lines in logspace. Hence $(L, z)\text{-}\mathsf{CC} = \mathsf{CC}$. $\square$

---

## Theorem 2: $(L, z)\text{-}\mathsf{SkewCC} = \mathsf{L}$ for $L = D \times \prod_{j=1}^t N_{r_j}$

> **Theorem 2.** Let $D$ be any finite distributive lattice, $t \ge 0$, $r_1, \dots, r_t \ge 5$, and $L := D \times \prod_{j=1}^t N_{r_j}$ ($|L| \ge 2$). Then for every $z \in L$,
> $$(L, z)\text{-}\mathsf{SkewCC} = \mathsf{L}.$$

### Proof of Theorem 2

**Direction $\mathsf{L} \subseteq (L, z)\text{-}\mathsf{SkewCC}$.**
By Theorem `thm:L` of `arXiv:1503.00275v2`, $\mathsf{L} = (\{0, 1\}, 1)\text{-}\mathsf{SkewCC}$. Since $\mathsf{L} = \mathsf{coL}$, apply the exact same embedding as in Theorem 1: if $z \neq 0_L$, append one gate $(w_1, w_{r+1})$ with constant wire $w_{r+1} = z$ (which is skew because $w_{r+1}$ is a constant); if $z = 0_L$, take a skew Boolean comparator circuit for the complement language $\bar{M} \in \mathsf{L}$, embed $\{0, 1\}$ as $\{0_L, 1_L\} \subseteq L$, and accept on $0_L$ (no extra gate needed, preserving skewness).

**Direction $(N_r, z)\text{-}\mathsf{SkewCC} \subseteq \mathsf{L}$ for fixed $r \ge 5$ and $z \in N_r$.**
Let $C$ be a skew comparator circuit over $N_r$ with $r_w$ lines, initial values $y_1, \dots, y_{r_w} \in N_r$, and $m$ gates $g_1, \dots, g_m$ (skipping self-gates $i_t = j_t$). Note that for any language $M \in (N_r, z)\text{-}\mathsf{SkewCC}$, on input $x$ we can compute any bit of the description of $(C_{|x|}, y(x))$ in $O(\log |x|)$ space via the uniformity machine, and because $\mathsf{L}$ is closed under logspace composition, it suffices to decide $\mathrm{val}_m(w_1) = z$ given $(C, y)$ in $O(\log(r_w + m))$ space.

Work in the wire DAG $V = \{w_1^{(0)}, \dots, w_{r_w}^{(0)}\} \cup \{u_t, v_t : 1 \le t \le m\}$ of $C$ (where $a_t, b_t$ are the input wire vertices of gate $g_t$, and $u_t, v_t$ are its $\wedge$- and $\vee$-outputs). Note that $a_t, b_t$, the unique gate (if any) consuming a given wire vertex $p \in V$, and whether a gate $g_t$ is **locally skew** (i.e., at least one of $a_t, b_t$ is an initial wire vertex $w_i^{(0)}$) are all computable in $O(\log(r_w + m))$ space by scanning the gate list. Note also that the wire DAG is acyclic (topologically ordered by gate index $t$) and every wire vertex $p \in V$ is consumed as input by at most one gate.

For any lattice homomorphism $h \in \{\alpha, \gamma\}$, define a directed graph $G_h$ on vertex set $\{s\} \cup V$:
- For each initial wire $p = w_i^{(0)}$, include edge $(s, p)$ iff $h(y_i) = 1$.
- For each gate $g_t = (a_t, b_t) \to (u_t, v_t)$:
  - If $g_t$ is locally skew, pick a literal input $q \in \{a_t, b_t\}$ (say $b_t$ if $b_t$ is initial, else $a_t$) and let $p$ be the other input. If $h(\mathrm{val}_0(q)) = 1$, add edges $(p, u_t)$ and $(q, v_t)$; if $h(\mathrm{val}_0(q)) = 0$, add edge $(p, v_t)$.
  - If $g_t$ is **not** locally skew, add edges $(a_t, v_t)$ and $(b_t, v_t)$ (and no edge enters $u_t$).

Every vertex in $V$ has out-degree at most $1$ in $G_h$, and $G_h$ is acyclic (all edges not leaving $s$ strictly increase gate index). Therefore, for any vertex $p \in V$, reachability $s \rightsquigarrow_{G_h} p$ is decidable in $O(\log(r_w + m))$ space: loop over all $q \in V$ such that $(s, q) \in E(G_h)$, and follow the unique outgoing edge from $q$ step by step (at most $m + 1$ steps) checking whether $p$ is visited.

> **Claim A.** For every $h \in \{\alpha, \gamma\}$ and every wire vertex $w \in V$ that has a directed path to $w_1^{\mathrm{fin}}$ in the wire DAG of $C$,
> $$s \rightsquigarrow_{G_h} w \iff h(\mathrm{val}(w)) = 1.$$

*Proof of Claim A.* Induct in topological order on $w \in V$ reaching $w_1^{\mathrm{fin}}$.
- Base case $w = w_i^{(0)}$: the only possible incoming edge to $w$ is $(s, w)$, present iff $h(y_i) = 1$.
- Step $w = u_t$ (the $\wedge$-output of $g_t$): since $u_t$ reaches $w_1^{\mathrm{fin}}$, $u_t$ is a **used** AND output of $C$ (under both semantic and syntactic definitions!). Because $C$ is skew, $g_t$ is locally skew with literal input $q$ and other input $p$. Since $p$ reaches $u_t$ and hence $w_1^{\mathrm{fin}}$, the IH gives $s \rightsquigarrow_{G_h} p \iff h(\mathrm{val}(p)) = 1$. If $h(\mathrm{val}_0(q)) = 1$, the unique incoming edge to $u_t$ is $(p, u_t)$, so $s \rightsquigarrow_{G_h} u_t \iff h(\mathrm{val}(p)) = 1 \iff h(\mathrm{val}(p) \wedge \mathrm{val}(q)) = 1$. If $h(\mathrm{val}_0(q)) = 0$, $u_t$ has in-degree $0$ in $G_h$ and $h(\mathrm{val}(p) \wedge \mathrm{val}(q)) = 0$.
- Step $w = v_t$ (the $\vee$-output of $g_t$): both $a_t$ and $b_t$ reach $v_t$ and hence $w_1^{\mathrm{fin}}$, so the IH applies to both. If $g_t$ is locally skew with literal $q$ and other input $p$: when $h(\mathrm{val}_0(q)) = 1$, we have $(s, q)$ and $(q, v_t)$ so $s \rightsquigarrow_{G_h} v_t$ holds and $h(\mathrm{val}(p) \vee \mathrm{val}(q)) = 1$; when $h(\mathrm{val}_0(q)) = 0$, the unique incoming edge to $v_t$ is $(p, v_t)$, so $s \rightsquigarrow_{G_h} v_t \iff h(\mathrm{val}(p)) = 1 \iff h(\mathrm{val}(p) \vee \mathrm{val}(q)) = 1$. If $g_t$ is not locally skew, the incoming edges to $v_t$ are $(a_t, v_t)$ and $(b_t, v_t)$, so $s \rightsquigarrow_{G_h} v_t \iff (h(\mathrm{val}(a_t)) = 1 \vee h(\mathrm{val}(b_t)) = 1) \iff h(\mathrm{val}(a_t) \vee \mathrm{val}(b_t)) = 1$. $\square$

Now, for each $\ell \in \{2, \dots, d\}$, define the directed graph $G_{\beta_\ell}$ on $\{s\} \cup V$ by taking the exact same rules as $G_h$ (with $h = \beta_\ell$), and additionally including the edge $(s, v_t)$ for a gate $g_t$ iff $(s \rightsquigarrow_{G_\alpha} v_t) \wedge (s \rightsquigarrow_{G_\gamma} v_t)$.

- Every edge of $G_{\beta_\ell}$ not leaving $s$ strictly increases gate index and every vertex in $V$ has out-degree at most $1$ in $G_{\beta_\ell}$.
- Every edge test $(s, p) \in E(G_{\beta_\ell})$ takes $O(\log(r_w + m))$ space (evaluating the two independent deterministic reachability loops in $G_\alpha$ and $G_\gamma$ when $p = v_t$).
- Thus $s \rightsquigarrow_{G_{\beta_\ell}} w_1^{\mathrm{fin}}$ is decidable in $O(\log(r_w + m))$ space: loop over all $p \in V$, test $(s, p) \in E(G_{\beta_\ell})$, and if so follow the unique out-degree-$\le 1$ path from $p$ in $G_{\beta_\ell}$ (which never touches $s$ or calls $G_\alpha, G_\gamma$ again!) to check whether it hits $w_1^{\mathrm{fin}}$.

> **Claim B.** For every $\ell \in \{2, \dots, d\}$ and every wire vertex $w \in V$ that reaches $w_1^{\mathrm{fin}}$ in the wire DAG of $C$,
> $$s \rightsquigarrow_{G_{\beta_\ell}} w \iff \beta_\ell(\mathrm{val}(w)) = 1.$$

*Proof of Claim B.* Identical topological induction to Claim A, using Lemma 1(3). For $w = u_t$, no edge $(s, u_t)$ is added, so the case is identical. For $w = v_t$, since $v_t$ reaches $w_1^{\mathrm{fin}}$, Claim A guarantees that $(s, v_t) \in E(G_{\beta_\ell}) \iff \alpha(\mathrm{val}(v_t)) \wedge \gamma(\mathrm{val}(v_t)) = 1$. Since $s \rightsquigarrow_{G_{\beta_\ell}} v_t$ holds iff either $(s, v_t) \in E(G_{\beta_\ell})$ or $v_t$ is reached via its incoming edge(s) from $a_t, b_t$, Lemma 1(3) gives $s \rightsquigarrow_{G_{\beta_\ell}} v_t \iff \beta_\ell(\mathrm{val}(v_t)) = 1$. (Notice that any gate $g_t$ whose $v_t$ does *not* reach $w_1^{\mathrm{fin}}$ cannot reach $w_1^{\mathrm{fin}}$ in $G_{\beta_\ell}$ either, because $G_{\beta_\ell} \setminus \{s\}$ is a subgraph of the wire DAG of $C$, so the truth value of $(s, v_t)$ for such $g_t$ is irrelevant!) $\square$

Applying Claims A and B to $w = w_1^{\mathrm{fin}}$ computes all of $\alpha(\mathrm{val}_m(w_1))$, $\gamma(\mathrm{val}_m(w_1))$, and $\beta_\ell(\mathrm{val}_m(w_1))$ ($2 \le \ell \le d$) in $O(\log(r_w + m))$ space. Combining at most $3$ of these bits (and their negations!) via Lemma 1(5) decides $\mathrm{val}_m(w_1) = z$ in $\mathsf{L}$.

**Extension to $L = D \times \prod_{j=1}^t N_{r_j}$.**
Run the $\mathsf{L}$ decision procedure independently on each factor coordinate (using Corollary `thm:L` / Birkhoff embedding for $D$, and the above algorithm for each $N_{r_j}$) and return the conjunction of the $1 + t$ Boolean outcomes. Since $D$ and $t$ are fixed, this uses $O(\log(r_w + m))$ space. $\square$

*(Remark on Theorem 2: The proof above does not even need to invoke $\mathsf{L}^{\mathsf{L}} = \mathsf{L}$ abstractly; it gives an explicit non-recursive $O(\log(r_w+m))$-space algorithm with one outer loop over $V$ and two inner loops over $V$.)*

---

## Theorem 3: $M_3$ Lower Bound under `SkewCC` and Modular Lattice Metric Contraction

Let $M_3 = \{0, a, b, c, 1\}$ be the 5-element diamond lattice ($0 < a, b, c < 1$ with $a, b, c$ pairwise incomparable).

> **Theorem 3(a).** For every $z \in M_3$,
> $$\mathsf{CC} \subseteq (M_3, z)\text{-}\mathsf{SkewCC} \subseteq (M_3, z)\text{-}\mathsf{CC} \subseteq \mathsf{P}.$$

**Proof.** $(M_3, z)\text{-}\mathsf{SkewCC} \subseteq (M_3, z)\text{-}\mathsf{CC} \subseteq \mathsf{P}$ is immediate (by definition and polynomial-time evaluation of deterministic comparator circuits).

For $\mathsf{CC} \subseteq (M_3, z)\text{-}\mathsf{SkewCC}$, let $C$ be a Boolean comparator circuit on $r$ lines and $m$ gates. Encode each Boolean bit $x \in \{0, 1\}$ on a **pair** of lines $(x_a, x_b) \in \{0, a\} \times \{0, b\}$ by
$$E(0) := (0, 0), \qquad E(1) := (a, b).$$
(For an initial line with value $x_p$ or $\neg x_p$, initialize its two lines via single-bit functions into $\{0, a\}$ and $\{0, b\}$ respectively; for constants $0, 1$, initialize to $(0, 0)$ or $(a, b)$.)

To simulate a Boolean comparator gate $(u, v) \mapsto (u \wedge v, u \vee v)$ taking encoded inputs $(u_a, u_b) = E(u)$ and $(v_a, v_b) = E(v)$, emit the following $10$ comparator gates using fresh constant lines initialized to $a, b, c$ (discarding unused AND outputs, which are never referenced again and are not the circuit output wire):
1. Gate $(u_a, v_b)$: $\vee$-output $s_1 := u_a \vee v_b$ ($\wedge$-output unused).
2. Gate $(u_b, v_a)$: $\vee$-output $s_2 := u_b \vee v_a$ ($\wedge$-output unused).
3. Gate $(s_1, c)$: produces $p_1 := s_1 \wedge c$ and $q_1 := s_1 \vee c$ (**skew**: $c$ is constant).
4. Gate $(s_2, c)$: produces $p_2 := s_2 \wedge c$ and $q_2 := s_2 \vee c$ (**skew**: $c$ is constant).
5. Gate $(p_1, b)$: $\vee$-output $t_1 := p_1 \vee b$ ($\wedge$-output unused).
6. Gate $(t_1, a)$: $\wedge$-output $(u \wedge v)_a := t_1 \wedge a$ (**skew**: $a$ is constant; $\vee$-output unused).
7. Gate $(p_2, a)$: $\vee$-output $t_2 := p_2 \vee a$ ($\wedge$-output unused).
8. Gate $(t_2, b)$: $\wedge$-output $(u \wedge v)_b := t_2 \wedge b$ (**skew**: $b$ is constant; $\vee$-output unused).
9. Gate $(q_1, a)$: $\wedge$-output $(u \vee v)_a := q_1 \wedge a$ (**skew**: $a$ is constant; $\vee$-output unused).
10. Gate $(q_2, b)$: $\wedge$-output $(u \vee v)_b := q_2 \wedge b$ (**skew**: $b$ is constant; $\vee$-output unused).

Verify all four inputs $(u, v) \in \{0, 1\}^2$:
- $(0, 0)$: $s_1 = s_2 = 0$; $p_1 = p_2 = 0$, $q_1 = q_2 = c$; $t_1 = b \implies (u\wedge v)_a = b \wedge a = 0$; $t_2 = a \implies (u\wedge v)_b = a \wedge b = 0$; $(u\vee v)_a = c \wedge a = 0$; $(u\vee v)_b = c \wedge b = 0$. Output: $(E(0), E(0))$.
- $(1, 0)$: $s_1 = a \vee 0 = a$, $s_2 = b \vee 0 = b$; $p_1 = a \wedge c = 0$, $p_2 = b \wedge c = 0$, $q_1 = a \vee c = 1$, $q_2 = b \vee c = 1$; $(u\wedge v)_a = b \wedge a = 0$, $(u\wedge v)_b = a \wedge b = 0$; $(u\vee v)_a = 1 \wedge a = a$, $(u\vee v)_b = 1 \wedge b = b$. Output: $(E(0), E(1))$.
- $(0, 1)$: $s_1 = 0 \vee b = b$, $s_2 = 0 \vee a = a$; $p_1 = p_2 = 0$, $q_1 = q_2 = 1$; same output $(E(0), E(1))$.
- $(1, 1)$: $s_1 = a \vee b = 1$, $s_2 = b \vee a = 1$; $p_1 = p_2 = c$, $q_1 = q_2 = 1$; $t_1 = c \vee b = 1 \implies (u\wedge v)_a = 1 \wedge a = a$; $t_2 = c \vee a = 1 \implies (u\wedge v)_b = 1 \wedge b = b$; $(u\vee v)_a = a$, $(u\vee v)_b = b$. Output: $(E(1), E(1))$.

Every used AND gate (gates 3, 4, 6, 8, 9, 10) has a constant input in $\{a, b, c\}$, so the circuit is skew (under both syntactic and semantic definitions)!

For the output decoding on the final pair $(o_a, o_b) = E(\mathrm{out})$:
- If $z \in \{a, b, c, 1\}$: emit $(o_a, o_b)$ (discarding $\wedge$-output) to get $s := o_a \vee o_b \in \{0, 1\}$, then emit skew gate $(s, z)$ with constant $z$ to get $s \wedge z \in \{0, z\}$, which equals $z$ iff $\mathrm{out} = 1$. Place this wire on line $w_1$ via a final gate $(s \wedge z, \mathrm{const}_0)$ (whose $\vee$-output is $s \wedge z$, $\wedge$-output unused).
- If $z = 0$: since $\mathsf{CC} = \mathsf{coCC}$ (via De Morgan duality), first negate $C$ so it outputs $0$ iff the original language accepts, then emit $(o_a, o_b)$ to get $s = o_a \vee o_b \in \{0, 1\}$, which equals $0$ iff $\mathrm{out} = 0$. Place $s$ on line $w_1$ via $(s, \mathrm{const}_0)$.

The resulting circuit has $O(r + m)$ lines and $O(m)$ gates, and is built in logspace (preserving logspace uniformity, $\mathsf{AC}^0$ uniformity, and non-uniformity). $\square$

> **Theorem 3(b) (Modular Lattice Metric Contraction).** Let $L$ be any finite modular lattice with rank function $\operatorname{rk} : L \to \mathbb{Z}_{\ge 0}$, and define $d(x, y) := \operatorname{rk}(x \vee y) - \operatorname{rk}(x \wedge y)$. Then for all $u_1, u_2, v_1, v_2 \in L$,
> $$d(u_1 \wedge u_2, v_1 \wedge v_2) + d(u_1 \vee u_2, v_1 \vee v_2) \le d(u_1, v_1) + d(u_2, v_2).$$
> In particular, for any finite modular lattice $L$ (such as $M_3$ or $M_3^k$) and any comparator circuit $C$ over $L$, if two inputs $x, x'$ agree on all wires outside a subset $S$, then $\sum_{w} d(\mathrm{val}_m(w; x), \mathrm{val}_m(w; x')) \le \sum_{w \in S} d(\mathrm{val}_0(w; x), \mathrm{val}_0(w; x'))$. Consequently, no comparator circuit over any finite modular lattice can implement a wire-copying gadget $E(b) \mapsto (E(b), E(b))$ (for any $k \ge 1$ and any non-constant encoding $E : \{0, 1\} \to L^k$).

**Proof.** In a finite modular lattice, the rank function is a valuation: $\operatorname{rk}(x \wedge y) + \operatorname{rk}(x \vee y) = \operatorname{rk}(x) + \operatorname{rk}(y)$ for all $x, y \in L$, so $d(x, y) = 2\operatorname{rk}(x \vee y) - \operatorname{rk}(x) - \operatorname{rk}(y)$. Expanding both sides and cancelling $-\operatorname{rk}(u_1) - \operatorname{rk}(u_2) - \operatorname{rk}(v_1) - \operatorname{rk}(v_2)$ (using modularity on $(u_1, u_2)$ and $(v_1, v_2)$), the desired inequality is equivalent to
$$\operatorname{rk}\bigl((u_1 \wedge u_2) \vee (v_1 \wedge v_2)\bigr) + \operatorname{rk}(u_1 \vee u_2 \vee v_1 \vee v_2) \le \operatorname{rk}(u_1 \vee v_1) + \operatorname{rk}(u_2 \vee v_2).$$
Set $A := u_1 \vee v_1$ and $B := u_2 \vee v_2$. Since $u_1 \wedge u_2 \le u_1 \le A$ and $u_1 \wedge u_2 \le u_2 \le B$, we have $u_1 \wedge u_2 \le A \wedge B$; similarly $v_1 \wedge v_2 \le A \wedge B$, so $(u_1 \wedge u_2) \vee (v_1 \wedge v_2) \le A \wedge B$. Also $u_1 \vee u_2 \vee v_1 \vee v_2 = A \vee B$. By monotonicity and modularity of $\operatorname{rk}$,
$$\operatorname{rk}\bigl((u_1 \wedge u_2) \vee (v_1 \wedge v_2)\bigr) + \operatorname{rk}(A \vee B) \le \operatorname{rk}(A \wedge B) + \operatorname{rk}(A \vee B) = \operatorname{rk}(A) + \operatorname{rk}(B).$$
The circuit bound follows by induction on the gate count (each gate replaces two terms $d(u_1, v_1) + d(u_2, v_2)$ by $d(u_1 \wedge u_2, v_1 \wedge v_2) + d(u_1 \vee u_2, v_1 \vee v_2)$ and leaves all other wires unchanged). For a non-constant encoding $E : \{0, 1\} \to L^k$, set $D := \sum_{i=1}^k d(E(0)_i, E(1)_i) > 0$; a gadget mapping $E(b)$ (plus fixed constants, which have distance $0$) to $(E(b), E(b))$ would require $2D \le D$, a contradiction. $\square$

---

## Consequences for Komarath–Sarma–Sunil (`arXiv:1503.00275v2`)

1. **Refutation of $(N_5, a)\text{-}\mathsf{CC} = \mathsf{P}$ and $(N_5^k, a)\text{-}\mathsf{CC} = \mathsf{P}$ (modulo $\mathsf{CC} \neq \mathsf{P}$):** Theorem 1 shows $(N_5^k, z)\text{-}\mathsf{CC} = \mathsf{CC}$ unconditionally for all $k \ge 1$ and all $z \in N_5^k$ (and similarly for all generalized pentagons $N_r$, $r \ge 5$, and their finite products with distributive lattices). Hence $M_3\text{-}\mathsf{CC} = (N_5, a)\text{-}\mathsf{CC} = \mathsf{P}$ is equivalent to $\mathsf{CC} = \mathsf{P}$, so the proposed distributive-vs-non-distributive dichotomy between $\mathsf{CC}$ and $\mathsf{P}$ fails at $N_5$ unless $\mathsf{CC} = \mathsf{P}$.
2. **Refutation of a distributive-vs-non-distributive dichotomy for `SkewCC`:** By Theorem 2, $N_5$ (and all $N_5^k$, $N_r$) collapses to $\mathsf{L}$ under skew comparator circuits, while by Theorem 3(a), $M_3$ contains all of $\mathsf{CC}$ (hence $\mathsf{NL}$) under skew comparator circuits. Thus even among minimal non-distributive lattices, $N_5$ and $M_3$ behave differently under `SkewCC` (unless $\mathsf{L} = \mathsf{CC}$).
3. **What is not established:** Whether $(M_3, z)\text{-}\mathsf{CC}$ equals $\mathsf{CC}$, equals $\mathsf{P}$, or lies strictly between them remains open (though Theorem 3(b) rules out standard wire-copying encodings in all finite modular lattices). Unconditional separations $\mathsf{CC} \neq \mathsf{P}$ and $\mathsf{L} \neq \mathsf{CC}$ remain open.
