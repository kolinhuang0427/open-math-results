# $\mathrm{NP}$-Completeness of Steinbach AC-KBO Orientability (`arXiv:1403.0406v2`)

## Theorem

The (ground) orientability problem for Steinbach's AC-compatible Knuth–Bendix order $>_{\mathrm{S}}$ (`arXiv:1403.0406v2`, `paper.tex` lines 331–400 and 448–456) is **$\mathrm{NP}$-complete**. This refutes the conjecture of Yamada, Winkler, Hirokawa, and Middeldorp (`paper.tex` lines 2097–2098) that $>_{\mathrm{S}}$ orientability belongs to $\mathrm{P}$ (unless $\mathrm{P} = \mathrm{NP}$).

The hardness holds under **all** standard parameterizations simultaneously:
- whether the signature contains only a **single** AC symbol $+$ (and otherwise only unary symbols and a single constant $d$);
- whether $w(+) = 0$ is required (Steinbach 1990) or $w(+) \in \mathbb{N}$ is unrestricted (`arXiv:1403.0406v2` top-flattening version);
- whether the precedence $>$ is an arbitrary strict partial order with every symbol in $\mathcal{F}_{\mathrm{AC}}$ minimal, or is maximal subject to AC minimality (which is a total strict order on $\mathcal{F}$ whenever $|\mathcal{F}_{\mathrm{AC}}| \le 1$, as in our reduction);
- whether $w_0 = 1$ is fixed or $w_0 > 0$ is an arbitrary positive integer;
- for both **ground** orientability and **general** (possibly non-ground) orientability (all constructed rules are ground).

*(We follow the convention $0 \in \mathbb{N}$ from `paper.tex` line 341–356. Note that in our positive witness, every non-AC symbol has strictly positive weight $w(f) \ge 1$, and $w(+) \in \{0, 1\}$ both work.)*

---

## Proof

### Part 1: Membership in $\mathrm{NP}$

Given a finite TRS $\mathcal{R} = \{\ell_1 \to r_1, \dots, \ell_m \to r_m\}$ over signature $\mathcal{F}$ with AC symbols $\mathcal{F}_{\mathrm{AC}} \subseteq \mathcal{F}$, let $\mathcal{U}$ be the set of all subterms occurring in $\mathcal{R}$ (so $|\mathcal{U}|$ is at most the total syntax-tree size $N$ of $\mathcal{R}$).

First observe **monotonicity in the precedence**: define a *maximal valid Steinbach precedence* $\gg$ on $\mathcal{F}$ by choosing a total strict order $>_{\mathrm{non}}$ on $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$ and setting, for $x, y \in \mathcal{F}$,
$$x \gg y \iff \bigl(x, y \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} \text{ and } x >_{\mathrm{non}} y\bigr) \;\lor\; \bigl(x \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} \text{ and } y \in \mathcal{F}_{\mathrm{AC}}\bigr).$$
In particular, all symbols in $\mathcal{F}_{\mathrm{AC}}$ are **pairwise incomparable** and genuinely minimal in $\gg$ ($a \not\gg g$ for all $a \in \mathcal{F}_{\mathrm{AC}}, g \in \mathcal{F}$), and $\gg$ is irreflexive and transitive (if $x \gg y \gg z$, then $x, y \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$, so $x \gg z$ whether $z \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$ or $z \in \mathcal{F}_{\mathrm{AC}}$). Conversely, if $(>, w, w_0)$ is any admissible Steinbach parameter tuple (so every $a \in \mathcal{F}_{\mathrm{AC}}$ is minimal in $>$) orienting $\mathcal{R}$, then extending $>|_{\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}}$ to a total strict order $>_{\mathrm{non}}$ on $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$ yields a maximal valid Steinbach precedence $\gg$ with ${>} \subseteq {\gg}$: for any $x > y$, AC minimality of $>$ forces $x \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$, whence $x \gg y$ whether $y \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$ or $y \in \mathcal{F}_{\mathrm{AC}}$. Moreover, $(w, w_0)$ remains admissible for $\gg$: any unary symbol $f$ with $w(f) = 0$ lies in $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$ (as AC symbols are binary) and satisfies $f > g$ for all $g \ne f$, hence $f \gg g$ for all $g \ne f$ (so $f$ is automatically the unique maximum $f_{\max}$ of $>_{\mathrm{non}}$ on $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$; and when $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} = \emptyset$, there are no unary symbols and $\gg = \emptyset$). By structural induction on $|s| + |t|$, $s >_{\mathrm{S}} t$ implies $s \gg_{\mathrm{S}} t$ (noting that $=_{\mathrm{AC}}$ is independent of the precedence, Definition `\ref{def:Steinbach}` uses $>$ only positively in Case 1, and the lexicographic/multiset extensions modulo $=_{\mathrm{AC}}$ are monotone in $>_{\mathrm{S}}$).

Also note that ground/non-ground equality modulo $=_{\mathrm{AC}}$ is decidable in polynomial time (canonicalize terms bottom-up by flattening each $f \in \mathcal{F}_{\mathrm{AC}}$ and sorting the resulting multiset of canonical child identifiers).

Thus a nondeterministic polynomial-time verifier guesses:
1. A maximal valid Steinbach precedence $\gg$ on $\mathcal{F}$ specified by a total strict order $>_{\mathrm{non}}$ on $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$, with $f \gg a$ for all $f \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}, a \in \mathcal{F}_{\mathrm{AC}}$ and all symbols of $\mathcal{F}_{\mathrm{AC}}$ pairwise incomparable (if $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} \ne \emptyset$, let $f_{\max}$ be the top symbol of $>_{\mathrm{non}}$; if $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} = \emptyset$, then $\gg = \emptyset$ and there are no unary symbols).
2. A Boolean flag indicating whether all unary symbols have $w(f) \ge 1$, or (only permitted when $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} \ne \emptyset$ and $f_{\max}$ is unary) whether $w(f_{\max}) = 0$ and all other unary symbols have $w(f) \ge 1$.
3. A subset $P \subseteq \mathcal{U} \times \mathcal{U}$ containing all pairs $(\ell_i, r_i)$, together with a tag for each $(s, t) \in P$ specifying how $s \gg_{\mathrm{S}} t$ holds in Definition `\ref{def:Steinbach}`:
   - `WGT`: asserts $w(s) \ge w(t) + 1$;
   - `EQ_0`: asserts $w(s) = w(t)$ and $s = f^k(t)$ for some $t \in \mathcal{V}, k > 0$ (syntactic);
   - `EQ_1`: asserts $w(s) = w(t)$, $s = f(\vec{s}), t = g(\vec{t})$, and $f \gg g$;
   - `EQ_2(j)`: asserts $w(s) = w(t)$, $s = f(s_1, \dots, s_a), t = f(t_1, \dots, t_a)$ with $f \notin \mathcal{F}_{\mathrm{AC}}$, $s_q =_{\mathrm{AC}} t_q$ for all $1 \le q < j$, and $(s_j, t_j) \in P$;
   - `EQ_3(map)`: asserts $w(s) = w(t)$, $s = f(s_1, s_2), t = f(t_1, t_2)$ with $f \in \mathcal{F}_{\mathrm{AC}}$; writing $S = \mathrm{tf}_f(s)$ and $T = \mathrm{tf}_f(t)$, after removing a common sub-multiset modulo $=_{\mathrm{AC}}$ to obtain $S', T'$, we have $S' \ne \emptyset$ and `map` assigns to each $t' \in T'$ some $s' \in S'$ with $(s', t') \in P$.

The verifier checks in polynomial time:
- every $(s, t) \in P$ satisfies $|s|_x \ge |t|_x$ for all $x \in \mathcal{V}$;
- every recursive dependency $(s', t')$ of `EQ_2` or `EQ_3` belongs to $P$ and satisfies $\mathrm{size}(s') + \mathrm{size}(t') < \mathrm{size}(s) + \mathrm{size}(t)$ (guaranteeing acyclicity and soundness of the structural induction, since $S', T'$ consist of strict subterms of $s, t$);
- the syntactic and precedence conditions for each tag hold;
- the resulting polynomial-size system of linear equalities and inequalities over $\mathbb{Q}$ — comprising $w_0 \ge 1$, $w(c) \ge w_0$ for all constants $c$, $w(f) \ge 0$ for all $f$, $w(f) \ge 1$ for every unary $f$ required positive (and $w(f_{\max}) = 0$ if flagged), $w(a) = 0$ if AC weight $0$ is required, and $w(s) - w(t) \ge 1$ (for `WGT`) or $w(s) = w(t)$ (for `EQ_*`) — is feasible over $\mathbb{Q}$.

Linear programming feasibility over $\mathbb{Q}$ is decidable in polynomial time (Schrijver 1986, §10.3). A rational solution $(w, w_0)$ clears denominators by a positive integer factor $L \ge 1$ to yield an integer solution $(Lw, Lw_0)$ with $Lw_0 \ge 1$, preserving every equality, every $\ge 1$ bound, every $w(s) - w(t) \ge 1$ bound, every $w(c) \ge w_0$ bound, and admissibility; conversely, any integer solution $(w, w_0)$ already satisfies $w_0 \ge 1$, $w(f) \ge 1$ whenever $w(f) > 0$, and $w(s) - w(t) \ge 1$ whenever $w(s) > w(t)$. (Also, in `EQ_3`, for any valid $S >_{\mathrm{S}}^{\mathrm{mul}} T$ modulo $=_{\mathrm{AC}}$, the definition directly gives a common sub-multiset to cancel leaving $S' \ne \emptyset$ such that each $t' \in T'$ has some $s' \in S'$ with $s' >_{\mathrm{S}} t'$.)

Hence $>_{\mathrm{S}}$ orientability belongs to $\mathrm{NP}$.

---

### Part 2: $\mathrm{NP}$-Hardness (Reduction from `CNF-SAT` / `3-SAT`)

Let $\phi = C_1 \land \dots \land C_m$ be a `3-SAT` instance (in fact, any `CNF-SAT` instance) over propositional variables $x_1, \dots, x_n$. Handle the degenerate cases $m = 0$ (output the empty TRS $\emptyset$, trivially orientable) and any empty clause $C_i = \emptyset$ (output $\{d \to d\}$, trivially unorientable). Assume now $m \ge 1$ and every clause $C_i = (\ell_{i,1} \lor \dots \lor \ell_{i,k_i})$ has $k_i \ge 1$ literals (repeated literals allowed).

#### Signature $\mathcal{F}$ ($2n + 7$ symbols)

- One binary AC symbol: $\mathcal{F}_{\mathrm{AC}} = \{+\}$.
- One constant: $d$.
- Five global unary symbols: $H, L, M, D, E$.
- Two unary symbols per variable $x_j$ ($j \in \{1, \dots, n\}$): $p_j$ (representing $x_j$) and $\bar{p}_j$ (representing $\neg x_j$).

For a literal $\ell$, write $\hat{\ell}$ for $p_j$ if $\ell = x_j$, and for $\bar{p}_j$ if $\ell = \neg x_j$.

#### Ground TRS $\mathcal{R}_\phi$ ($11 + 9n + m$ rules)

1. **Base rules $\mathcal{R}_{\mathrm{base}}$ ($11$ rules):**
   $$\begin{aligned}
   \text{(B1)} &\quad H(L(L(d))) \to L(H(H(d))), &
   \text{(B2)} &\quad H(H(d)) \to L(L(d)), \\
   \text{(B3)} &\quad H(M(d)) \to M(H(d)), &
   \text{(B4)} &\quad H(D(d)) \to D(H(d)), \\
   \text{(B5)} &\quad H(E(d)) \to E(H(d)), &
   \text{(B6)} &\quad M(D(d)) \to D(M(d)), \\
   \text{(B7)} &\quad M(E(d)) \to E(M(d)), &
   \text{(B8)} &\quad H(D(E(d))) \to L(M(M(d))), \\
   \text{(B9)} &\quad H(M(M(d))) \to L(D(E(d))), &
   \text{(B10)} &\quad H(D(d)) \to L(E(d)), \\
   \text{(B11)} &\quad +(D(d), E(d)) \to +(M(d), M(d)).
   \end{aligned}$$

2. **Variable rules $\mathcal{R}_{\mathrm{var}, j}$ for each $j \in \{1, \dots, n\}$ ($9$ rules each):**
   $$\begin{aligned}
   \text{(V1}_j\text{)} &\quad H(p_j(d)) \to p_j(H(d)), &
   \text{(V2}_j\text{)} &\quad H(\bar{p}_j(d)) \to \bar{p}_j(H(d)), \\
   \text{(V3}_j\text{)} &\quad H(p_j(\bar{p}_j(d))) \to L(D(E(d))), &
   \text{(V4}_j\text{)} &\quad H(D(E(d))) \to L(p_j(\bar{p}_j(d))), \\
   \text{(V5}_j\text{)} &\quad H(D(d)) \to L(p_j(d)), &
   \text{(V6}_j\text{)} &\quad H(D(d)) \to L(\bar{p}_j(d)), \\
   \text{(V7}_j\text{)} &\quad p_j(D(d)) \to D(p_j(d)), &
   \text{(V8}_j\text{)} &\quad \bar{p}_j(D(d)) \to D(\bar{p}_j(d)), \\
   \text{(V9}_j\text{)} &\quad +(p_j(d), \bar{p}_j(d)) \to +(D(d), E(d)).
   \end{aligned}$$

3. **Clause rules $\mathcal{R}_{\mathrm{cl}, i}$ for each $i \in \{1, \dots, m\}$ ($1$ rule each):**
   $$\text{(C}_i\text{)} \quad H\bigl(\hat{\ell}_{i,1}(\hat{\ell}_{i,2}(\cdots \hat{\ell}_{i,k_i}(d)\cdots))\bigr) \longrightarrow L\bigl(D(\underbrace{E(\cdots E}_{k_i - 1}(d)\cdots))\bigr).$$

Clearly $\mathcal{R}_\phi$ is ground and constructible in linear time in the size of $\phi$.

---

### Part 3: Correctness ($\phi$ is satisfiable $\iff \mathcal{R}_\phi$ is $>_{\mathrm{S}}$-orientable)

#### Forward direction ($\phi$ satisfiable $\implies \mathcal{R}_\phi$ is $>_{\mathrm{S}}$-orientable)

Let $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{true}, \mathrm{false}\}$ be a satisfying assignment of $\phi$. Fix any integer $w_0 \ge 1$ (e.g., $w_0 = 1$) and any integer $w_+ \in \mathbb{N}$ (e.g., $w_+ = 0$ for Steinbach 1990, or $w_+ = 1$). Define the weight function $(w, w_0)$ by:
- $w(+) = w_+$, $w(d) = w_0$,
- $w(H) = w(L) = 1$, $w(M) = 2$, $w(D) = 3$, $w(E) = 1$,
- for each $j \in [n]$: $(w(p_j), w(\bar{p}_j)) = (3, 1)$ if $\alpha(x_j) = \mathrm{true}$, and $(w(p_j), w(\bar{p}_j)) = (1, 3)$ if $\alpha(x_j) = \mathrm{false}$.

Define the total strict precedence $>$ on $\mathcal{F}$ by:
$$H \;>\; M \;>\; p_1 \;>\; \bar{p}_1 \;>\; \cdots \;>\; p_n \;>\; \bar{p}_n \;>\; D \;>\; E \;>\; d \;>\; L \;>\; +.$$

Then $+$ is the unique minimal element of $>$, $w(d) = w_0 \ge w_0$, and every unary symbol has strictly positive weight (so admissibility holds vacuously). Every rule is ground, so the variable-count condition holds vacuously. We verify every rule in $\mathcal{R}_\phi$:

- **(B1), (B2):** $w(\mathrm{LHS}) = w(\mathrm{RHS}) = 3 + w_0$ (for (B1)) and $2 + w_0$ (for (B2)); Case 1 applies since $H > L$.
- **(B3)–(B7), (V1$_j$), (V2$_j$), (V7$_j$), (V8$_j$):** Each has the form $f(g(d)) \to g(f(d))$, so $w(\mathrm{LHS}) = w(f) + w(g) + w_0 = w(\mathrm{RHS})$, and Case 1 applies because $H > M, D, E, p_j, \bar{p}_j$, $M > D, E$, and $p_j, \bar{p}_j > D$.
- **(B8), (B9):** $w(D) + w(E) = 4 = 2 w(M)$, so $w(\mathrm{LHS}) = w(\mathrm{RHS}) = 5 + w_0$; Case 1 applies since $H > L$.
- **(B10):** $w(H(D(d))) = 4 + w_0 > 2 + w_0 = w(L(E(d)))$.
- **(B11):** $w(+(D(d), E(d))) = w_+ + 4 + 2 w_0 = w(+(M(d), M(d)))$. By Case 3, compare $\mathrm{tf}_+(\mathrm{LHS}) = \{D(d), E(d)\}$ and $\mathrm{tf}_+(\mathrm{RHS}) = \{M(d), M(d)\}$. Since $w(D(d)) = 3 + w_0 > 2 + w_0 = w(M(d))$, we have $D(d) >_{\mathrm{S}} M(d)$, dominating both elements of $\mathrm{tf}_+(\mathrm{RHS})$. Thus $\mathrm{tf}_+(\mathrm{LHS}) >_{\mathrm{S}}^{\mathrm{mul}} \mathrm{tf}_+(\mathrm{RHS})$.
- **(V3$_j$), (V4$_j$):** $w(p_j) + w(\bar{p}_j) = 4 = w(D) + w(E)$, so $w(\mathrm{LHS}) = w(\mathrm{RHS}) = 5 + w_0$; Case 1 applies since $H > L$.
- **(V5$_j$), (V6$_j$):** $w(H(D(d))) = 4 + w_0$ while $w(L(\ell(d))) \in \{2 + w_0, 4 + w_0\}$; either strict weight inequality holds, or equality holds and Case 1 applies since $H > L$.
- **(V9$_j$):** $w(+(p_j(d), \bar{p}_j(d))) = w_+ + 4 + 2 w_0 = w(+(D(d), E(d)))$. One of $u \in \{p_j, \bar{p}_j\}$ has $w(u) = 3 = w(D)$ and the other has weight $1 = w(E)$. Then $w(u(d)) = 3 + w_0 > 1 + w_0 = w(E(d))$ gives $u(d) >_{\mathrm{S}} E(d)$, and $w(u(d)) = 3 + w_0 = w(D(d))$ together with $u > D$ (Case 1) gives $u(d) >_{\mathrm{S}} D(d)$. Thus $u(d)$ dominates both elements of $\{D(d), E(d)\}$ (and the two multisets share no $=_{\mathrm{AC}}$-equal elements since $p_j, \bar{p}_j, D, E$ are distinct), so $\{p_j(d), \bar{p}_j(d)\} >_{\mathrm{S}}^{\mathrm{mul}} \{D(d), E(d)\}$ and Case 3 holds.
- **(C$_i$):** Since $\alpha$ satisfies $C_i$, at least one literal $\ell_{i,r}$ evaluates to $\mathrm{true}$, giving $w(\hat{\ell}_{i,r}) = 3 = w(D)$, while every other literal has weight at least $1 = w(E)$. Hence
  $$w(\mathrm{LHS}) = 1 + \sum_{q=1}^{k_i} w(\hat{\ell}_{i,q}) + w_0 \;\ge\; 1 + 3 + (k_i - 1) \cdot 1 + w_0 = w(\mathrm{RHS}).$$
  Either strict weight inequality holds, or equality holds and Case 1 applies since $H > L$.

Thus $\mathcal{R}_\phi \subseteq {>_{\mathrm{S}}}$.

#### Converse direction ($\mathcal{R}_\phi$ is $>_{\mathrm{S}}$-orientable $\implies \phi$ is satisfiable)

Suppose there exist a strict partial order $>$ on $\mathcal{F}$ (with $+$ minimal) and an admissible weight function $(w, w_0)$ with $w : \mathcal{F} \to \mathbb{N}$ and $w_0 > 0$ such that $\ell >_{\mathrm{S}} r$ for every rule $\ell \to r$ in $\mathcal{R}_\phi$.

Note that for any rule $\ell \to r$ in $\mathcal{R}_\phi$, Definition `\ref{def:Steinbach}` requires $w(\ell) \ge w(r)$, and whenever $w(\ell) = w(r)$ and $\ell, r$ are ground terms rooted at distinct non-AC symbols $f \ne g$, only Case 1 can apply, forcing $f > g$.

1. **Equal weights of $H, L$ and $H > L$:**
   - (B1) gives $w(H) + 2 w(L) + w(d) \ge w(L) + 2 w(H) + w(d)$, i.e., $w(L) \ge w(H)$.
   - (B2) gives $2 w(H) + w(d) \ge 2 w(L) + w(d)$, i.e., $w(H) \ge w(L)$.
   - Therefore $w(H) = w(L)$. Then (B2) has equal weights on both sides with distinct non-AC roots $H \ne L$, forcing **$H > L$**.

2. **Precedences from commutation rules and positive unary weights:**
   - Each of (B3)–(B7) has equal weights $w(f) + w(g) + w(d)$ on both sides with distinct non-AC roots $f \ne g$, forcing **$H > M$**, **$H > D$**, **$H > E$**, **$M > D$**, and **$M > E$**. (By admissibility, $M, D, E, L$ all have weight $\ge 1$, and hence $w(H) = w(L) \ge 1$; likewise (V1$_j$), (V2$_j$) force $H > p_j, \bar{p}_j$, so $w(p_j), w(\bar{p}_j) \ge 1$.)

3. **Strict inequality $w(D) > w(M) > w(E)$:**
   - (B8) and (B9) together with $w(H) = w(L)$ give $w(D) + w(E) \ge 2 w(M)$ and $2 w(M) \ge w(D) + w(E)$, so **$w(D) + w(E) = 2 w(M)$**.
   - (B10) together with $w(H) = w(L)$ gives $w(D) \ge w(E)$.
   - Suppose for contradiction that $w(D) = w(E)$. Then $w(D) = w(E) = w(M)$, so $w(D(d)) = w(E(d)) = w(M(d))$. Now (B11) has equal weights $w(+) + w(D) + w(E) + 2 w(d) = w(+) + 2 w(M) + 2 w(d)$ on both sides and AC root $+$, so Case 3 requires $\{D(d), E(d)\} >_{\mathrm{S}}^{\mathrm{mul}} \{M(d), M(d)\}$ modulo $=_{\mathrm{AC}}$. Since $D, E, M$ are distinct non-AC symbols, no term in $\{D(d), E(d)\}$ is $=_{\mathrm{AC}}$-equal to $M(d)$. Hence there must exist $u \in \{D, E\}$ such that $u(d) >_{\mathrm{S}} M(d)$. Since $w(u(d)) = w(M(d))$ and $u \ne M$, Case 1 forces $u > M$, contradicting $M > D$ and $M > E$ (as $>$ is a strict partial order).
   - Therefore **$w(D) > w(E)$** (and hence $w(D) > w(M) > w(E)$).

4. **Boolean dichotomy for every variable $x_j$ ($j \in \{1, \dots, n\}$):**
   - (V3$_j$) and (V4$_j$) together with $w(H) = w(L)$ give **$w(p_j) + w(\bar{p}_j) = w(D) + w(E)$**.
   - (V5$_j$) and (V6$_j$) together with $w(H) = w(L)$ give **$w(p_j) \le w(D)$** and **$w(\bar{p}_j) \le w(D)$**.
   - Suppose for contradiction that both $w(p_j) < w(D)$ and $w(\bar{p}_j) < w(D)$. Then (V9$_j$) has equal weights $w(+) + w(p_j) + w(\bar{p}_j) + 2 w(d) = w(+) + w(D) + w(E) + 2 w(d)$ on both sides and AC root $+$, so Case 3 requires $\{p_j(d), \bar{p}_j(d)\} >_{\mathrm{S}}^{\mathrm{mul}} \{D(d), E(d)\}$ modulo $=_{\mathrm{AC}}$. Because $p_j, \bar{p}_j, D, E$ are distinct non-AC symbols, no element of $\{p_j(d), \bar{p}_j(d)\}$ is $=_{\mathrm{AC}}$-equal to $D(d)$. Hence there must exist $u \in \{p_j, \bar{p}_j\}$ such that $u(d) >_{\mathrm{S}} D(d)$, which requires $w(u(d)) \ge w(D(d))$, i.e., $w(u) \ge w(D)$, contradicting $w(u) < w(D)$.
   - Therefore at least one of $w(p_j), w(\bar{p}_j)$ equals $w(D)$, and since $w(p_j) + w(\bar{p}_j) = w(D) + w(E)$, the other equals $w(E)$. Thus
     $$\{w(p_j), w(\bar{p}_j)\} = \{w(D), w(E)\} \quad \text{for every } j \in \{1, \dots, n\}.$$

5. **Clause satisfaction:**
   Define $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{true}, \mathrm{false}\}$ by $\alpha(x_j) = \mathrm{true}$ iff $w(p_j) = w(D)$ (equivalently, $w(\bar{p}_j) = w(E)$). Then for every literal $\ell$, we have $w(\hat{\ell}) = w(D)$ if $\alpha(\ell) = \mathrm{true}$, and $w(\hat{\ell}) = w(E)$ if $\alpha(\ell) = \mathrm{false}$.

   For each clause $C_i = (\ell_{i,1} \lor \dots \lor \ell_{i,k_i})$, rule (C$_i$) together with $w(H) = w(L)$ implies
   $$\sum_{q=1}^{k_i} w(\hat{\ell}_{i,q}) \;\ge\; w(D) + (k_i - 1) w(E).$$
   If all $k_i$ literals in $C_i$ were false under $\alpha$, the left-hand side would equal $k_i w(E) < w(D) + (k_i - 1) w(E)$ (since $w(D) > w(E)$), a contradiction. Therefore $\alpha$ satisfies $C_i$ for every $i \in \{1, \dots, m\}$, so $\phi$ is satisfiable. $\square$
