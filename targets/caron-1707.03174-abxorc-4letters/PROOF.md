# Four Letters Are Necessary for Brzozowski Witnesses of $A \cdot (B \oplus C)$

**Status:** Written proof, internally audited (Gate 5 approved — Report `#452`; exact-arithmetic computational verification, not externally peer-reviewed or Lean-formalized).  
**Target:** `targets/caron-1707.03174-abxorc-4letters`  
**Primary source:** Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (11 Jul 2017) / *CAI 2017* / *Theor. Comput. Sci.* **800**:15–30 (2019), `doi:10.1016/j.tcs.2019.10.013`, Section 1 item 3 (`arxiv.tex` line 97) and Section 2.1 (`arxiv.tex` lines 138–149).

---

## 1. Setup and Exact Bound for $A \cdot (B \oplus C)$

Let $A_m = (\Sigma, Q_m, i_A, F_A, \cdot_A)$, $B_n = (\Sigma, Q_n, i_B, F_B, \cdot_B)$, and $C_p = (\Sigma, Q_p, i_C, F_C, \cdot_C)$ be complete DFAs over a finite alphabet $\Sigma$, with $Q_s = \{0, 1, \dots, s - 1\}$. Following Definitions 2–3 and §2.3 of `arXiv:1707.03174v1`:

- The product automaton $\mathcal{R} = A_m \cdot (B_n \oplus C_p)$ has states $(i, T) \in Q_m \times 2^{Q_n \times Q_p}$, initial state $(i_A, \emptyset)$ if $i_A \notin F_A$ or $(i_A, \{(i_B, i_C)\})$ if $i_A \in F_A$, transitions
  $$(i, T) \cdot \sigma = \begin{cases} (i \cdot \sigma,\, T \cdot \sigma) & \text{if } i \cdot \sigma \notin F_A, \\ (i \cdot \sigma,\, (T \cdot \sigma) \cup \{(i_B, i_C)\}) & \text{if } i \cdot \sigma \in F_A, \end{cases}$$
  where $T \cdot \sigma := \{(r \cdot \sigma,\, c \cdot \sigma) : (r, c) \in T\}$, and accepting states
  $$F_{\mathcal{R}} = \big\{(i, T) : \exists (r, c) \in T \text{ with } (r \in F_B) \neq (c \in F_C)\big\}.$$
- Call a tableau $T \subseteq Q_n \times Q_p$ **$\oplus$-saturated** (`arxiv.tex` lines 358–366) if whenever three corners of a rectangle $\{x, y\} \times \{x', y'\}$ lie in $T$, the fourth corner also lies in $T$. Equivalently, $T$ is a disjoint union of combinatorial rectangles:
  $$T = \bigsqcup_{\ell=1}^{t} (R_\ell \times S_\ell)$$
  with nonempty pairwise disjoint $R_1, \dots, R_t \subseteq Q_n$ and nonempty pairwise disjoint $S_1, \dots, S_t \subseteq Q_p$. For any $T \subseteq Q_n \times Q_p$, its $\oplus$-saturation $\mathrm{sat}(T)$ is the unique smallest $\oplus$-saturated tableau containing $T$.
- As observed in `arxiv.tex` lines 358–366, $(i, T)$ and $(i, \mathrm{sat}(T))$ are always Myhill–Nerode equivalent in $\mathcal{R}$: for any word $w \in \Sigma^*$, writing $b_r := [r \cdot w \in F_B] \in \mathbb{F}_2$ and $c_s := [s \cdot w \in F_C] \in \mathbb{F}_2$, the $\mathbb{F}_2$ identity
  $$(b_y \oplus c_{x'}) = (b_x \oplus c_{x'}) \oplus (b_x \oplus c_{y'}) \oplus (b_y \oplus c_{y'})$$
  ensures that if $w$ sends $(y, x')$ to an accepting state of $B_n \oplus C_p$ (i.e., $b_y \oplus c_{x'} = 1$), then an odd number (hence at least one) of $(x, x'), (x, y'), (y, y')$ is also sent to an accepting state of $B_n \oplus C_p$. (And since `A_m` enters $F_A$ at the same prefixes from $(i, T)$ and $(i, T \cup \{(y, x')\})$, inserting $(i_B, i_C)$ preserves this 3-corner relation.)
- Therefore, defining the **saturated automaton** $\widehat{\mathcal{R}}$ on $Q_m \times \mathcal{S}_{n,p}$ (where $\mathcal{S}_{n,p}$ is the set of all $\oplus$-saturated tableaux in $Q_n \times Q_p$) with transitions
  $$(i, T) \mathbin{\hat{\cdot}} \sigma = \begin{cases} (i \cdot \sigma,\, \mathrm{sat}(T \cdot \sigma)) & \text{if } i \cdot \sigma \notin F_A, \\ (i \cdot \sigma,\, \mathrm{sat}((T \cdot \sigma) \cup \{(i_B, i_C)\})) & \text{if } i \cdot \sigma \in F_A, \end{cases}$$
  the quotient map $(i, T) \mapsto (i, \mathrm{sat}(T))$ preserves languages, so $\mathcal{R}$ and $\widehat{\mathcal{R}}$ have the exact same minimal complete DFA.
- Let $c(n, p) := |\mathcal{S}_{n,p}|$ and $c_0(n, p) := |\{T \in \mathcal{S}_{n,p} : (i_B, i_C) \in T\}|$ (independent of $(i_B, i_C)$ by symmetry). Counting by the number $t$ of blocks gives
  $$c(n, p) = \sum_{t=0}^{\min(n,p)} t!\, S(n+1, t+1)\, S(p+1, t+1),$$
  $$c_0(n, p) = \sum_{a=0}^{n-1} \sum_{b=0}^{p-1} \binom{n-1}{a} \binom{p-1}{b}\, c(n - 1 - a,\, p - 1 - b),$$
  where $S(\cdot, \cdot)$ are Stirling numbers of the second kind (the extra element tracks empty rows/columns). For $(n, p) = (4, 4)$,
  $$c(4, 4) = 2100, \qquad c_0(4, 4) = 593,$$
  and for any $m \ge 1$ and $|F_A| = k \ge 1$ (if $k = 0$, $L(\mathcal{R}) = \emptyset$ has state complexity $1$), every accessible state of $\widehat{\mathcal{R}}$ lies in
  $$\mathcal{A} := \big((Q_m \setminus F_A) \times \mathcal{S}_{n,p}\big) \;\cup\; \big(F_A \times \{T \in \mathcal{S}_{n,p} : (i_B, i_C) \in T\}\big),$$
  so the `CLMP15` / `arXiv:1707.03174v1` upper bound (tight for all $m, n, p \ge 3$) is
  $$|\mathcal{A}| = (m - k)\,c(n, p) + k\,c_0(n, p) \le (m - 1)\,c(n, p) + c_0(n, p) =: U(m, n, p)$$
  (which equals $\mathrm{sc}_{A(B\oplus C)}(m, n, p)$ for $m, n, p \ge 3$; equality requires $k = 1$, and for $(m, 4, 4)$, $U(m, 4, 4) = 2100(m - 1) + 593$, e.g. $4793$ at $m = 3$). Note also that $c_0(4, 4) = 593 < 2100 = c(4, 4)$, so if $k \ge 2$ then $|\mathcal{A}| < U(m, 4, 4)$ immediately.

---

## 2. Main Theorem (Proves Conjecture L97 for All Brzozowski Witnesses — and Strictly Beyond)

Let $\mathcal{P}_4 := \{P, Q, R\}$ be the $3$-element set of balanced $(2 + 2)$-partitions of $Q_4 = \{0, 1, 2, 3\}$:
$$P := \big\{\{0, 1\}, \{2, 3\}\big\}, \qquad Q := \big\{\{0, 2\}, \{1, 3\}\big\}, \qquad R := \big\{\{0, 3\}, \{1, 2\}\big\}.$$

Observe how transformations of $Q_4$ act on $\mathcal{P}_4$:
- Every **$4$-cycle** acts as a **transposition** on $\mathcal{P}_4$ (specifically, $(0, 1, 2, 3)$ fixes $Q$ and swaps $P \leftrightarrow R$).
- Every **transposition** $(x, y)$ acts as a **transposition** on $\mathcal{P}_4$ (it fixes the unique partition $Z \in \mathcal{P}_4$ placing $x, y$ in the same block and swaps the other two; e.g., $(0, 1)$ fixes $P$ and swaps $Q \leftrightarrow R$).
- Every **double transposition** $(x, y)(z, w)$ fixes all three elements of $\mathcal{P}_4$ (acts as $\mathrm{id}$).
- The identity $\mathrm{id}_{Q_4}$ acts as $\mathrm{id}$ on $\mathcal{P}_4$.
- Every **contraction** $\binom{x}{y}$ ($x \neq y \in Q_4$) determines a unique partition $Z \in \mathcal{P}_4$ in which $x$ and $y$ lie in the **same** block; for every $X = \{R_1, R_2\} \in \mathcal{P}_4 \setminus \{Z\}$, $x$ and $y$ lie in different blocks, so $f(R_1) \cap f(R_2) = \{y\} \neq \emptyset$.

*(Only permutations containing a $3$-cycle induce a $3$-cycle on $\mathcal{P}_4$!)*

**Theorem 1 (Four letters are necessary for Brzozowski witnesses of $A \cdot (B \oplus C)$).**
Let $\Sigma$ be any finite alphabet with $|\Sigma| \le 3$. Let $A_m$ be **any** complete DFA on $m \ge 1$ states over $\Sigma$ (with arbitrary $i_A \in Q_m$ and $F_A \subseteq Q_m$). Let $B_4, C_4$ be **any** two $4$-state complete DFAs over $\Sigma$ with **arbitrary** initial states $i_B, i_C \in Q_4$ and **arbitrary** singleton final sets $F_B = \{f_B\}$, $F_C = \{f_C\}$, such that for each $D \in \{B_4, C_4\}$:
1. Every letter $\sigma \in \Sigma$ acts on $D$ either as a permutation whose induced action on $\mathcal{P}_4$ has order $\le 2$ (i.e., a transposition or $\mathrm{id}$ on $\mathcal{P}_4$), or as a single contraction $\binom{x}{y}$ ($x \neq y$).
2. **At most one** letter $\sigma \in \Sigma$ acts as a contraction on $D$.

Then the minimal complete DFA for $A_m \cdot (B_4 \oplus C_4)$ has **strictly fewer** than $U(m, 4, 4) = 2100(m - 1) + 593$ states (which equals $\mathrm{sc}_{A(B\oplus C)}(m, 4, 4)$ for all $m \ge 3$).

In particular, under Definition 1 of `arXiv:1707.03174v1` (where every Brzozowski automaton on $Q_4$ has $\Sigma$-letters inducing a $4$-cycle, a transposition, a contraction, or $\mathrm{id}$, with each non-identity role assigned to at most one letter — whether restricted to $(0,1,2,3)/(0,1)/\binom{1}{0}$ or allowing arbitrary $4$-cycles, transpositions, and contractions), **no $3$-letter Brzozowski witness achieves the tight state complexity of $A \cdot (B \oplus C)$ for all $m, n, p \ge 3$** (it already fails at $(m, 4, 4)$ for every $m \ge 1$). Thus **4 letters are strictly necessary** for Brzozowski witnesses of $A \cdot (B \oplus C)$.

*(Note: By padding $\Sigma$ with letters acting as $\mathrm{id}$ on $A_m, B_4, C_4$, we assume without loss of generality that $|\Sigma| = 3$, say $\Sigma = \{a, b, c\}$.)*

---

## 3. Complete Self-Contained Proof of Theorem 1

### Lemma 1 (Saturation under overlapping images)
Let $T = (R_1 \times C_1) \sqcup (R_2 \times C_2) \subseteq Q_4 \times Q_4$ with $R_1, R_2, C_1, C_2$ all nonempty, and let $f, g : Q_4 \to Q_4$ be **arbitrary** functions.
1. If $f(R_1) \cap f(R_2) \neq \emptyset$, then
   $$\mathrm{sat}\big((f \times g)(T)\big) = f(R_1 \cup R_2) \times g(C_1 \cup C_2).$$
2. Symmetrically, if $g(C_1) \cap g(C_2) \neq \emptyset$, then
   $$\mathrm{sat}\big((f \times g)(T)\big) = f(R_1 \cup R_2) \times g(C_1 \cup C_2).$$

In particular, if $R_1 \cup R_2 = C_1 \cup C_2 = Q_4$ and either $f(R_1) \cap f(R_2) \neq \emptyset$ or $g(C_1) \cap g(C_2) \neq \emptyset$, then
$$\mathrm{sat}\big((f \times g)(T)\big) = f(Q_4) \times g(Q_4) = \mathrm{sat}\big((f \times g)(T_{\mathrm{full}})\big),$$
where $T_{\mathrm{full}} := Q_4 \times Q_4$.

**Proof.** Clearly $(f \times g)(T) = (f(R_1) \times g(C_1)) \cup (f(R_2) \times g(C_2)) \subseteq f(R_1 \cup R_2) \times g(C_1 \cup C_2)$, and the right-hand side is a single rectangle (hence $\oplus$-saturated), giving the "$\subseteq$" inclusion. For "$\supseteq$" in (1), pick $y \in f(R_1) \cap f(R_2)$, any $r \in f(R_1 \cup R_2)$, and any $c \in g(C_1 \cup C_2)$. If $(r, c)$ already lies in $f(R_j) \times g(C_j)$ we are done. Otherwise, WLOG $r \in f(R_1)$ and $c \in g(C_2)$. Pick any $c_1 \in g(C_1)$ (nonempty). Then the three corners $(r, c_1) \in f(R_1) \times g(C_1)$, $(y, c_1) \in f(R_1) \times g(C_1)$, and $(y, c) \in f(R_2) \times g(C_2)$ all belong to $(f \times g)(T)$. By $\oplus$-saturation, the fourth corner $(r, c)$ belongs to $\mathrm{sat}((f \times g)(T))$. Part (2) is symmetric (transpose $Q_4 \times Q_4$). $\square$

### Lemma 2 (Indistinguishable acceptance for all singleton $(F_B, F_C)$)
Define the set of pairs of $\oplus$-saturated tableaux:
$$\mathcal{E} := \Big\{\big((R_1 \times S_1) \sqcup (R_2 \times S_2),\; Q_4 \times (S_1 \cup S_2)\big) : R_1 \sqcup R_2 = Q_4,\; |R_1| = |R_2| = 2,\; S_1, S_2 \subseteq Q_4 \text{ nonempty and disjoint}\Big\} \;\cup\; \Delta,$$
where $\Delta := \{(T, T) : T \in \mathcal{S}_{4,4}\}$, and let $\mathcal{E}^\top$ be obtained by swapping rows and columns: $((S_1 \times R_1) \sqcup (S_2 \times R_2),\; (S_1 \cup S_2) \times Q_4)$.

For **every** $(T, T') \in \mathcal{E} \cup \mathcal{E}^\top$ and **every** singleton pair $F_B = \{f_B\}, F_C = \{f_C\} \subseteq Q_4$, we have $T \in F_{\oplus} \iff T' \in F_{\oplus}$, where $F_{\oplus} := \{U : \exists (r, c) \in U \text{ with } (r = f_B) \neq (c = f_C)\}$.

**Proof.** Trivial for $(T, T') \in \Delta$. By symmetry, assume $(T, T') \in \mathcal{E} \setminus \Delta$, so $T = (R_1 \times S_1) \sqcup (R_2 \times S_2)$ and $T' = Q_4 \times (S_1 \cup S_2)$ with $R_1 \sqcup R_2 = Q_4$, $|R_1| = |R_2| = 2$, and $S_1, S_2$ nonempty and disjoint. Since $T \subseteq T'$, $T \in F_{\oplus} \implies T' \in F_{\oplus}$ is immediate. Conversely, we show $T \in F_{\oplus}$ unconditionally:
- **Case A ($f_C \in S_1 \cup S_2$):** Say $f_C \in S_j$. Since $|R_j| = 2$, there exists $r' \in R_j \setminus \{f_B\}$. Then $(r', f_C) \in R_j \times S_j \subseteq T$ satisfies $r' \neq f_B$ and $c = f_C$, so $T \in F_{\oplus}$.
- **Case B ($f_C \notin S_1 \cup S_2$):** Let $j \in \{1, 2\}$ be such that $f_B \in R_j$ (exists since $R_1 \sqcup R_2 = Q_4$). Since $S_j \neq \emptyset$, pick $c' \in S_j$. Then $c' \neq f_C$, so $(f_B, c') \in R_j \times S_j \subseteq T$ satisfies $r = f_B$ and $c' \neq f_C$, so $T \in F_{\oplus}$. $\square$

### Lemma 3 (Pair-collapse criterion)
Let $\mathcal{W} \subseteq \mathcal{E} \cup \mathcal{E}^\top$ be a set of pairs of $\oplus$-saturated tableaux such that:
1. $\mathcal{W}$ is closed under **every** letter action $(T, T') \mapsto (\mathrm{sat}(T \cdot \sigma),\, \mathrm{sat}(T' \cdot \sigma))$ ($\sigma \in \Sigma$), and
2. $\mathcal{W}$ is closed under **start-pair insertion** $(T, T') \mapsto (\mathrm{sat}(T \cup \{(i_B, i_C)\}),\, \mathrm{sat}(T' \cup \{(i_B, i_C)\}))$.

If there exists **any** $(T_0, T_0') \in \mathcal{W}$ with $T_0 \neq T_0'$ and $(i_B, i_C) \in T_0 \cap T_0'$, then the minimal complete DFA for $A_m \cdot (B_4 \oplus C_4)$ has strictly fewer than $\mathrm{sc}_{A(B\oplus C)}(m, 4, 4)$ states.

**Proof.** If $|F_A| = 0$, the language is $\emptyset$ ($1 < 593 \le \mathrm{sc}_{A(B\oplus C)}(m, 4, 4)$ states). Otherwise pick any $i_0 \in F_A$. Because $(i_B, i_C) \in T_0 \cap T_0'$, both $(i_0, T_0)$ and $(i_0, T_0')$ are distinct elements of $\mathcal{A}$ (the state set of $\widehat{\mathcal{R}}$ of size $\le \mathrm{sc}_{A(B\oplus C)}(m, 4, 4)$). If either is unreachable from the start state of $\widehat{\mathcal{R}}$, then $\widehat{\mathcal{R}}$ has strictly fewer than $|\mathcal{A}| \le \mathrm{sc}_{A(B\oplus C)}(m, 4, 4)$ reachable states. If both are reachable, then on any word $w \in \Sigma^*$, starting from $(i_0, T_0)$ and $(i_0, T_0')$, the $A_m$-coordinate follows the exact same sequence of states $i_0 \cdot w'$ at every prefix $w'$ of $w$, so the two tableaux undergo the exact same sequence of letter actions and start-pair insertions (whenever $i_0 \cdot w' \in F_A$). By (1)–(2), the resulting pair $(T_w, T_w')$ stays in $\mathcal{W}$, and by Lemma 2 they have the exact same acceptance bit. Hence $(i_0, T_0) \equiv (i_0, T_0')$ in $\widehat{\mathcal{R}}$, so its minimal DFA has strictly fewer than $|\mathcal{A}| \le \mathrm{sc}_{A(B\oplus C)}(m, 4, 4)$ states. $\square$

### Completion of the Proof of Theorem 1 (3 Exhaustive Cases)

Note that for any balanced $(2 + 2)$-partition pair $(X, Y) \in \mathcal{P}_4^2$, writing $X = \{R_1, R_2\}$ and $Y = \{C_1, C_2\}$, there are exactly two $\oplus$-saturated tableaux with row/column partition $(X, Y)$:
$$T^+(X, Y) := (R_1 \times C_1) \sqcup (R_2 \times C_2) \qquad \text{and} \qquad T^-(X, Y) := (R_1 \times C_2) \sqcup (R_2 \times C_1).$$
Both are distinct from $T_{\mathrm{full}} = Q_4 \times Q_4$, both satisfy $(T^\pm(X, Y), T_{\mathrm{full}}) \in \mathcal{E}$, and they partition $Q_4 \times Q_4$, so **exactly one** of them contains $(i_B, i_C)$. Moreover, for any $(T, T_{\mathrm{full}})$ with $T = T^\pm(X, Y)$:
- **Start-pair insertion:** If $(i_B, i_C) \in T$, both $T$ and $T_{\mathrm{full}}$ are unchanged. If $(i_B, i_C) \notin T$, then WLOG $i_B \in R_1$ and $i_C \in C_2$. Setting $T_1 := T \cup \{(i_B, i_C)\}$: (a) for every $c \in C_2$, picking $r_2 \in R_2$, the three cells $(i_B, i_C), (r_2, i_C), (r_2, c) \in T_1$ put $(i_B, c) \in \mathrm{sat}(T_1)$; (b) for every $r \in R_1$ and $c \in C_2$, picking $c_1 \in C_1$, the three cells $(r, c_1), (i_B, c_1), (i_B, c) \in \mathrm{sat}(T_1)$ put $(r, c) \in \mathrm{sat}(T_1)$; (c) symmetrically, picking $c_1 \in C_1, r_2 \in R_2$, the cells $(r_2, i_C), (i_B, i_C), (i_B, c_1)$ put $(r_2, c_1)$ and hence all of $R_2 \times C_1$ into $\mathrm{sat}(T_1)$. Thus $\mathrm{sat}(T \cup \{(i_B, i_C)\}) = T_{\mathrm{full}} = \mathrm{sat}(T_{\mathrm{full}} \cup \{(i_B, i_C)\})$, entering $\Delta$.
- **Permutation letter $\sigma$:** If $\sigma$ acts as a permutation on both $B_4$ and $C_4$, inducing $(\tau_B, \tau_C)$ on $\mathcal{P}_4^2$, then $T^\pm(X, Y) \cdot \sigma$ is already one of $T^\pm(\tau_B(X), \tau_C(Y))$, and $T_{\mathrm{full}} \cdot \sigma = T_{\mathrm{full}}$.
- **Contraction letter $\sigma$:** If $\sigma_B$ is a contraction with invariant partition $Z$ and $X \neq Z$ (or $\sigma_C$ is a contraction with invariant partition $W$ and $Y \neq W$), then by Lemma 1, $\mathrm{sat}(T^\pm(X, Y) \cdot \sigma) = \mathrm{sat}(T_{\mathrm{full}} \cdot \sigma)$, entering $\Delta$!

Now distinguish three exhaustive cases according to the number and placement of contraction letters in $B_4$ and $C_4$ (with $|\Sigma| = 3$, $\Sigma = \{a, b, c\}$):

#### Case 1: At least one of $B_4, C_4$ has no contraction.
By symmetry (swapping $B_4$ and $C_4$), assume $B_4$ has no contraction, so every letter $\sigma \in \Sigma$ acts as a bijection on $Q_4$ in $B_4$. We verify directly that $\mathcal{W} := \mathcal{E}$ satisfies Lemma 3:
- For any $(T, T') = ((R_1 \times S_1) \sqcup (R_2 \times S_2),\, Q_4 \times (S_1 \cup S_2)) \in \mathcal{E} \setminus \Delta$ and any $\sigma \in \Sigma$: since $\sigma_B$ is a bijection on $Q_4$, the sets $R_1' := \sigma_B(R_1)$ and $R_2' := \sigma_B(R_2)$ satisfy $R_1' \sqcup R_2' = Q_4$ and $|R_1'| = |R_2'| = 2$. Meanwhile $S_1' := \sigma_C(S_1)$ and $S_2' := \sigma_C(S_2)$ are nonempty, and $\mathrm{sat}(T' \cdot \sigma) = Q_4 \times (S_1' \cup S_2')$. If $S_1' \cap S_2' = \emptyset$, then $(T \cdot \sigma, T' \cdot \sigma) = ((R_1' \times S_1') \sqcup (R_2' \times S_2'),\, Q_4 \times (S_1' \cup S_2')) \in \mathcal{E}$. If $S_1' \cap S_2' \neq \emptyset$, then by Lemma 1(2), $\mathrm{sat}(T \cdot \sigma) = (R_1' \cup R_2') \times (S_1' \cup S_2') = Q_4 \times (S_1' \cup S_2') = \mathrm{sat}(T' \cdot \sigma)$, entering $\Delta$.
- For start-pair insertion, let $j \in \{1, 2\}$ be such that $i_B \in R_j$. If $i_C \in S_j$, both $T$ and $T'$ are unchanged. If $i_C \in S_{3-j}$, then adding $(i_B, i_C)$ creates three corners linking $R_1$ and $R_2$ (for any $r \in R_1, c \in S_2$ — or symmetrically $R_2 \times S_1$ — using $c_1 \in S_1, r_2 \in R_2$, the same two-step $\oplus$-saturation fills all of $Q_4 \times (S_1 \cup S_2)$), yielding $(T', T') \in \Delta$. If $i_C \notin S_1 \cup S_2$, then adding $(i_B, i_C)$ adds $(i_B, i_C)$ to row $i_B \in R_j$; since $S_j \neq \emptyset$, saturating row $i_B$ with every other row $r \in R_j$ (pick $c_j \in S_j$: $(r, c_j), (i_B, c_j), (i_B, i_C) \in T \cup \{(i_B, i_C)\}$ yields $(r, i_C)$) gives $((R_j \times (S_j \cup \{i_C\})) \sqcup (R_{3-j} \times S_{3-j}),\, Q_4 \times (S_1 \cup S_2 \cup \{i_C\})) \in \mathcal{E}$.
- Choosing $(T_0, T_0') = (T_0, T_{\mathrm{full}}) \in \mathcal{E}$ where $T_0 \in \{T^+(P, Q), T^-(P, Q)\}$ contains $(i_B, i_C)$, Lemma 3 concludes.

#### Case 2: $B_4$ and $C_4$ each have a contraction, on **different** letters.
Relabeling $\Sigma = \{a, b, c\}$, assume $b$ is the contraction on $B_4$ (with invariant partition $Z \in \mathcal{P}_4$), $c$ is the contraction on $C_4$ (with invariant partition $W \in \mathcal{P}_4$), and $a$ acts as a permutation on both $B_4$ and $C_4$, inducing $(\tau_B, \tau_C)$ on $\mathcal{P}_4^2$ with $\tau_B^2 = \tau_C^2 = \mathrm{id}$.

Since $|\{Z, \tau_B(Z)\}| \le 2 < 3 = |\mathcal{P}_4|$ and $|\{W, \tau_C(W)\}| \le 2 < 3 = |\mathcal{P}_4|$, pick
$$x \in \mathcal{P}_4 \setminus \{Z, \tau_B(Z)\}, \qquad y \in \mathcal{P}_4 \setminus \{W, \tau_C(W)\},$$
and set $U := \{(x, y),\, (\tau_B(x), \tau_C(y))\} \subseteq \mathcal{P}_4^2$. Since $\tau_B, \tau_C$ are involutions, every $(X, Y) \in U$ satisfies $X \neq Z$ and $Y \neq W$, and $U$ is invariant under $(\tau_B, \tau_C)$. Define
$$\mathcal{W} := \big\{(T^\pm(X, Y),\, T_{\mathrm{full}}) : (X, Y) \in U\big\} \;\cup\; \Delta \;\subseteq\; \mathcal{E}.$$
By the three bullet properties above, $\mathcal{W}$ is closed under start-pair insertion, under $a$ (preserves $U$), under $b$ ($X \neq Z$, sends every pair to $\Delta$), and under $c$ ($Y \neq W$, sends every pair to $\Delta$). Choosing $T_0 \in \{T^+(x, y), T^-(x, y)\}$ containing $(i_B, i_C)$, Lemma 3 concludes.

#### Case 3: $B_4$ and $C_4$ each have a contraction, on the **same** letter.
Relabeling $\Sigma = \{a, b, c\}$, assume $c$ is the contraction on both $B_4$ and $C_4$ (with invariant partitions $Z, W \in \mathcal{P}_4$, respectively), and $a, b$ act as permutations on both $B_4$ and $C_4$, inducing $g_1 = (\tau_B^{(1)}, \tau_C^{(1)})$ and $g_2 = (\tau_B^{(2)}, \tau_C^{(2)})$ on $\mathcal{P}_4^2$, where each of $\tau_B^{(1)}, \tau_B^{(2)}, \tau_C^{(1)}, \tau_C^{(2)} \in S_{\mathcal{P}_4} \cong S_3$ has order $1$ or $2$.

Let $H := \langle g_1, g_2 \rangle \le S_{\mathcal{P}_4} \times S_{\mathcal{P}_4}$. We claim that the $H$-orbit of $(Z, W)$ has size strictly less than $9 = |\mathcal{P}_4^2|$:
- Set $r := g_1 g_2 = (r_B, r_C)$, where $r_B = \tau_B^{(1)} \tau_B^{(2)}$ and $r_C = \tau_C^{(1)} \tau_C^{(2)}$. Because $g_1^2 = g_2^2 = \mathrm{id}$, we have $g_1 r g_1^{-1} = g_2 g_1 = r^{-1}$, so $\langle r \rangle$ is normal in $H$ and $H = \langle r \rangle \cup g_1 \langle r \rangle$, whence $|H| \le 2\,\mathrm{ord}(r)$.
- Each coordinate $r_B, r_C \in S_3$ has order in $\{1, 2, 3\}$, so $\mathrm{ord}(r) = \mathrm{lcm}(\mathrm{ord}(r_B), \mathrm{ord}(r_C)) \in \{1, 2, 3, 6\}$.
- If $\mathrm{ord}(r) \le 3$, then $|H \cdot (Z, W)| \le |H| \le 2 \cdot 3 = 6 < 9$.
- If $\mathrm{ord}(r) = 6$, then $\{\mathrm{ord}(r_B), \mathrm{ord}(r_C)\} = \{2, 3\}$. Without loss of generality $\mathrm{ord}(r_C) = 2$. In $S_3$, the product of two transpositions has order $1$ (if equal) or $3$ (if distinct), and the product of two identities has order $1$; hence **exactly one** of $\tau_C^{(1)}, \tau_C^{(2)}$ is $\mathrm{id}$ and the other is a transposition $\tau$. Thus the projection of $H$ onto the second coordinate is $\langle \tau \rangle$ of order $2$, whose orbits on $\mathcal{P}_4$ have sizes $1$ and $2$. Therefore $|H \cdot (Z, W)| \le |\mathcal{P}_4| \cdot 2 = 6 < 9$.

Hence $U := \mathcal{P}_4^2 \setminus H \cdot (Z, W)$ is **nonempty**, **$H$-invariant** (since $H$ is a group), and satisfies $(Z, W) \notin U$ (so every $(X, Y) \in U$ has $X \neq Z$ or $Y \neq W$). Define
$$\mathcal{W} := \big\{(T^\pm(X, Y),\, T_{\mathrm{full}}) : (X, Y) \in U\big\} \;\cup\; \Delta \;\subseteq\; \mathcal{E}.$$
By the three bullet properties above, $\mathcal{W}$ is closed under start-pair insertion, under $a$ and $b$ (since $U$ is $H$-invariant), and under $c$ (since $X \neq Z$ or $Y \neq W$ sends every pair to $\Delta$). Picking any $(x, y) \in U$ and choosing $T_0 \in \{T^+(x, y), T^-(x, y)\}$ containing $(i_B, i_C)$, Lemma 3 concludes. $\square$

---

## 4. Proposition 2: Sharpness of the Brzozowski Restriction (Non-Brzozowski 3-Letter Witness at $(3, 4, 4)$)

Why did Theorem 1 require the Brzozowski restriction that every permutation induces order $\le 2$ on $\mathcal{P}_4$? Because allowing a **$3$-cycle** (which acts as a $3$-cycle on $\mathcal{P}_4$) destroys the dihedral bound $|H| \le 6$!

**Proposition 2.** Over the $3$-letter alphabet $\Sigma = \{a, b, c\}$, consider the complete DFAs (each with start state $0$ and unique accept state $s - 1$):
- $A_3 = \mathcal{X}_3(a, b, c; \emptyset)$ (i.e., $a = (0, 1, 2)$, $b = (0, 1)$, $c = \binom{1}{0}$; note $A_3 = \mathcal{X}_3(a, b, -; \{c\})$ also works!),
- $B_4$: $a = (0, 1, 2, 3)$, $b = (0, 1, 2)$, $c = \binom{1}{0}$,
- $C_4$: $a = (0, 1, 2)$, $b = (0, 1, 2, 3)$, $c = \binom{1}{0}$.

Then:
1. The permutation letters $a, b$ generate the **full** direct product $\langle a, b \rangle = S_4 \times S_4$ of order $576$ on $Q_4 \times Q_4$.
2. The minimal complete DFA for $A_3 \cdot (B_4 \oplus C_4)$ has **exact** size $4793 = 2 \cdot 2100 + 593 = \mathrm{sc}_{A(B\oplus C)}(3, 4, 4)$ (all $4793$ states of $\widehat{\mathcal{R}}$ are accessible and pairwise distinguishable, verified exactly by `verify.py`).

*(Explicit scope note: Proposition 2 is established for $(m, n, p) = (3, 4, 4)$ only. We do **not** claim that general non-Brzozowski 3-letter DFAs attain $\mathrm{sc}_{A(B\oplus C)}(m, n, p)$ for all $m, n, p \ge 3$; that broader question remains open.)*
