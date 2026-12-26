# Counterexample: Local Minima Under $h^+$ for Bylander's Third Tractability Criterion With Negative Goals

We follow the exact definitions and notation of Hoffmann (*JAIR* **41**, 2011, Section 2, pp. 158–159).

## 1. Definitions (Hoffmann 2011, pp. 158–159)

A (finite-domain variable) planning task is a 4-tuple $(X, s_I, s_G, O)$ where $X$ is a finite set of variables with finite domains $D_x$ ($|D_x| > 1$), $s_I$ is a total state, $s_G$ is a partial state (goal), and each operator $o = (\mathrm{pre}_o, \mathrm{eff}_o) \in O$ is a pair of partial states satisfying $\mathrm{pre}_o(x) \neq \mathrm{eff}_o(x)$ for all $x \in X_{\mathrm{pre}_o} \cap X_{\mathrm{eff}_o}$.

For binary variables $D_x = \{0, 1\}$, identifying $(x, 1)$ with the positive literal $x$ and $(x, 0)$ with the negative literal $\neg x$:
- **Single-literal effects:** $|X_{\mathrm{eff}_o}| = 1$ for every $o \in O$.
- **Positive preconditions:** $\mathrm{pre}_o(x) = 1$ for every $o \in O$ and every $x \in X_{\mathrm{pre}_o}$.
- **Allowing negative goals:** $s_G$ may contain facts of the form $(x, 0)$ as well as $(x, 1)$.

The state space $S$ has all total states over $X$ as vertices, with an arc $(s, s')$ iff there exists $o \in O$ such that $\mathrm{pre}_o \subseteq s$, $\mathrm{eff}_o \subseteq s'$, and $s(x) = s'(x)$ for all $x \in X \setminus X_{\mathrm{eff}_o}$.

The delete-relaxed state space $S^+$ has all sets $s^+$ of variable-value pairs over $X$ as vertices, with an arc $(s_1^+, s_2^+)$ iff there exists $o \in O$ such that $\mathrm{pre}_o \subseteq s_1^+$ and $s_2^+ = s_1^+ \cup \mathrm{eff}_o$. For a state $s$, $h^+(s)$ is the length of a shortest path in $S^+$ from $s$ (viewed as $\{(x, s(x)) : x \in X\}$) to a set $s^+ \supseteq s_G$, or $\infty$ if no such path exists. (As noted on p. 159, translating each variable-value pair $(x, c)$ to a Boolean proposition "is-$(x, c)$-true?" yields the identical value of standard delete-ignoring $h^+$.)

For a state $s \in S$ with $0 < h^+(s) < \infty$:
- An *exit* is a state $s'$ reachable from $s$ in $S$ such that $h^+(s') = h^+(s)$ and there exists a neighbor $s''$ of $s'$ in $S$ with $h^+(s'') < h^+(s')$.
- The *exit distance* $\mathrm{ed}(s)$ is the length of a shortest path in $S$ from $s$ to an exit (or $\infty$ if none exists).
- A path in $S$ is *monotone* iff no two consecutive states $s_1, s_2$ on it satisfy $h^+(s_1) < h^+(s_2)$.
- The state $s$ is a *local minimum* iff there exists no monotone path from $s$ to an exit.

*(Note: Self-loops $(s, s)$ in $S$, where $s' = s$, never create an exit from $s$ and never shorten any path or change monotonicity, since $h^+(s) = h^+(s)$.)*

---

## 2. Minimal Concrete Instance $T_2$ (3 Variables, 4 Operators)

Let $X = \{z, p_1, p_2\}$ with $D_z = D_{p_1} = D_{p_2} = \{0, 1\}$. Writing states as triples $(z, p_1, p_2)$:
- **Initial state:** $s_I = (0, 0, 0)$.
- **Goal:** $s_G = \{(p_1, 1), (z, 0)\}$ (i.e., $p_1 \land \neg z$).
- **Operators $O$:**
  - $o_0 = (\emptyset,\ \{(z, 1)\})$
  - $o_1 = (\{(z, 1)\},\ \{(p_1, 1)\})$
  - $o_2 = (\{(p_1, 1)\},\ \{(p_2, 1)\})$
  - $o_{\mathrm{del}} = (\{(z, 1), (p_2, 1)\},\ \{(z, 0)\})$.

In propositional STRIPS notation with propositions $\{z, p_1, p_2\}$, initial state $\emptyset$, goal $\{p_1, \neg z\}$:
- $o_0$: $\mathrm{pre} = \emptyset$, $\mathrm{add} = \{z\}$, $\mathrm{del} = \emptyset$
- $o_1$: $\mathrm{pre} = \{z\}$, $\mathrm{add} = \{p_1\}$, $\mathrm{del} = \emptyset$
- $o_2$: $\mathrm{pre} = \{p_1\}$, $\mathrm{add} = \{p_2\}$, $\mathrm{del} = \emptyset$
- $o_{\mathrm{del}}$: $\mathrm{pre} = \{z, p_2\}$, $\mathrm{add} = \emptyset$, $\mathrm{del} = \{z\}$.

Every operator satisfies: $|X_{\mathrm{eff}_o}| = 1$, all preconditions are positive ($= 1$), $|D_x| = 2 > 1$, and on the unique variable appearing in both $\mathrm{pre}$ and $\mathrm{eff}$ ($z$ in $o_{\mathrm{del}}$) we have $\mathrm{pre}_{o_{\mathrm{del}}}(z) = 1 \neq 0 = \mathrm{eff}_{o_{\mathrm{del}}}(z)$.

**Reachable states and $h^+$ values from $s_I$:**

| State | $(z, p_1, p_2)$ | Applicable ops (non-self-loop) | Shortest relaxed plan | $h^+(s)$ |
|---|---|---|---|---|
| $s_0 = s_I$ | $(0, 0, 0)$ | $o_0 \to s_1$ | $(o_0, o_1)$ | $2$ |
| $s_1$ | $(1, 0, 0)$ | $o_1 \to s_2$ | $(o_1, o_2, o_{\mathrm{del}})$ | $3$ |
| $s_2$ | $(1, 1, 0)$ | $o_2 \to s_3$ | $(o_2, o_{\mathrm{del}})$ | $2$ |
| $s_3$ | $(1, 1, 1)$ | $o_{\mathrm{del}} \to s_4$ | $(o_{\mathrm{del}})$ | $1$ |
| $s_4$ | $(0, 1, 1)$ | $o_0 \to s_3$ | $\emptyset$ (goal) | $0$ |

Therefore:
- $0 < h^+(s_0) = 2 < \infty$, and $s_0$ is solvable ($h^*(s_0) = 4$ via $o_0, o_1, o_2, o_{\mathrm{del}}$); every reachable state reaches the goal $s_4$ (no dead ends).
- The unique non-self-loop neighbor of $s_0$ in $S$ is $s_1$, which has $h^+(s_1) = 3 > 2 = h^+(s_0)$.
- Thus $s_0$ is not an exit, and every path leaving $s_0$ increases $h^+$ on its first step, so no monotone path from $s_0$ reaches any exit.
- Hence **$s_0 = s_I$ is a strict local minimum** under $h^+$. The closest exit is $s_2$ ($h^+(s_2) = 2$, neighbor $s_3$ has $h^+(s_3) = 1$), so $\mathrm{ed}(s_0) = 2$.

---

## 3. Infinite Family $T_k$ ($k \ge 2$) With Unbounded Bump and Exit Distance

For any integer $k \ge 2$, define $T_k = (X_k, s_I, s_G, O_k)$ as follows:
- **Variables:** $X_k = \{z, p_1, p_2, \dots, p_k\}$, each with binary domain $\{0, 1\}$.
- **Initial state:** $s_I(x) = 0$ for all $x \in X_k$.
- **Goal:** $s_G = \{(p_1, 1), (z, 0)\}$.
- **Operators $O_k$** ($k + 2$ operators):
  - $o_0 = (\emptyset,\ \{(z, 1)\})$,
  - $o_1 = (\{(z, 1)\},\ \{(p_1, 1)\})$,
  - $o_i = (\{(p_{i-1}, 1)\},\ \{(p_i, 1)\})$ for $i = 2, \dots, k$,
  - $o_{\mathrm{del}} = (\{(z, 1), (p_k, 1)\},\ \{(z, 0)\})$.

### Theorem
For every $k \ge 2$, the task $T_k$ satisfies Bylander's third tractability criterion (single-literal effects, positive preconditions, binary variables, allowing negative goals) as well as Hoffmann's sanity conditions, is solvable with no reachable dead ends, and has its initial state $s_I$ as a strict local minimum of $h^+$ with:
$$h^+(s_I) = 2, \qquad h^+(s_1) = k + 1, \qquad \mathrm{ed}(s_I) = k, \qquad h^*(s_I) = k + 2.$$

### Proof

**1. Syntactic validity.** Every operator has $|X_{\mathrm{eff}_o}| = 1$ and assigns only value $1$ in $\mathrm{pre}_o$. Each domain has size $2 > 1$. The only operator with $X_{\mathrm{pre}_o} \cap X_{\mathrm{eff}_o} \neq \emptyset$ is $o_{\mathrm{del}}$, where $\mathrm{pre}_{o_{\mathrm{del}}}(z) = 1 \neq 0 = \mathrm{eff}_{o_{\mathrm{del}}}(z)$.

**2. Reachable state space.** Define $k + 3$ distinct states:
- $s_0 = s_I$: all variables $0$;
- for $1 \le j \le k + 1$, let $s_j$ have $z = 1$, $p_1 = \dots = p_{j-1} = 1$, and $p_j = \dots = p_k = 0$;
- $s_{k+2}$: $z = 0$ and $p_1 = \dots = p_k = 1$.

Inspecting preconditions at each state (omitting self-loops where $\mathrm{eff}_o \subseteq s$):
- At $s_0$: only $o_0$ is applicable (since $z = 0$ and all $p_i = 0$), yielding $s_1$.
- At $s_j$ for $1 \le j \le k$: $o_0$ is a self-loop ($z = 1$); $o_1, \dots, o_{j-1}$ are self-loops ($p_1 = \dots = p_{j-1} = 1$); $o_j$ is applicable and sets $p_j := 1$, yielding $s_{j+1}$; and $o_{j+1}, \dots, o_k, o_{\mathrm{del}}$ are inapplicable ($p_j = \dots = p_k = 0$). Thus the unique non-self-loop transition from $s_j$ is $s_j \xrightarrow{o_j} s_{j+1}$.
- At $s_{k+1}$: $o_0, o_1, \dots, o_k$ are self-loops; only $o_{\mathrm{del}}$ changes the state, yielding $s_{k+2}$.
- At $s_{k+2}$: $o_1, \dots, o_k, o_{\mathrm{del}}$ are inapplicable ($z = 0$) or self-loops ($p_i = 1$); only $o_0$ changes the state, yielding $s_{k+1}$.

Hence the set of states reachable from $s_0$ is exactly $\{s_0, s_1, \dots, s_{k+2}\}$, with non-self-loop transitions
$$s_0 \xrightarrow{o_0} s_1 \xrightarrow{o_1} s_2 \xrightarrow{o_2} \cdots \xrightarrow{o_k} s_{k+1} \xrightarrow{o_{\mathrm{del}}} s_{k+2} \xrightarrow{o_0} s_{k+1}.$$
Since $s_G \subseteq s_{k+2}$ and no earlier $s_j$ satisfies $s_G$ (for $j=0$, $p_1 = 0$; for $1 \le j \le k+1$, $z = 1$), $T_k$ is solvable with optimal plan length $h^*(s_0) = k + 2$, and every reachable state can reach $s_{k+2}$ (zero dead ends).

**3. Exact values of $h^+$.**
- *$s_0$:* Since $(p_1, 1) \notin s_0$ and $o_1$ is the unique operator with $(p_1, 1) \in \mathrm{eff}_o$, any relaxed plan from $s_0$ must contain $o_1$. Since $(z, 1) \notin s_0$ and $o_0$ is the unique operator with $(z, 1) \in \mathrm{eff}_o$, it must also contain $o_0$. Thus $h^+(s_0) \ge 2$. Conversely, executing $(o_0, o_1)$ in $S^+$ from $s_0$ retains $(z, 0)$ and adds $(z, 1)$ and $(p_1, 1)$, achieving $s_G = \{(p_1, 1), (z, 0)\}$ in length $2$. Hence $h^+(s_0) = 2$.
- *$s_j$ ($1 \le j \le k + 1$):* We claim $h^+(s_j) = k + 2 - j$.
  - *Lower bound:* Let $\pi^+$ be any relaxed plan from $s_j$. Since $(z, 0) \notin s_j$ and $o_{\mathrm{del}}$ is the unique operator with $(z, 0) \in \mathrm{eff}_o$, $\pi^+$ must contain $o_{\mathrm{del}}$. Since $\mathrm{pre}_{o_{\mathrm{del}}}$ contains $(p_k, 1)$ and $\mathrm{pre}_{o_i}$ contains $(p_{i-1}, 1)$ for each $i \in \{2, \dots, k\}$, downward induction on $i = k, k-1, \dots, j$ shows that $(p_i, 1) \notin s_j$ must be added by the unique operator $o_i$ with $(p_i, 1) \in \mathrm{eff}_o$, so $\pi^+$ contains $o_i$ for every $i \in \{j, j+1, \dots, k\}$. Together with $o_{\mathrm{del}}$, these are $k - j + 2$ pairwise distinct operators, so $|\pi^+| \ge k + 2 - j$.
  - *Upper bound:* Executing $(o_j, o_{j+1}, \dots, o_k, o_{\mathrm{del}})$ in order from $s_j$ is valid in $S^+$ (for $j = 1$, $o_1$ uses $(z, 1) \in s_1$ and adds $(p_1, 1)$; for $j \ge 2$, $(p_{j-1}, 1) \in s_j$ and $(p_1, 1) \in s_j$ already hold; each $o_i$ enables $o_{i+1}$; finally $o_k$ enables $o_{\mathrm{del}}$ using $(z, 1) \in s_j$, adding $(z, 0)$). Thus $s_G$ is reached in length $k + 2 - j$.
  Hence $h^+(s_j) = k + 2 - j$ for all $1 \le j \le k + 1$.
- *$s_{k+2}$:* Since $s_G \subseteq s_{k+2}$, $h^+(s_{k+2}) = 0$.

**4. Strict local minimum and exit distance.**
Since $k \ge 2$, we have $h^+(s_1) = k + 1 \ge 3 > 2 = h^+(s_0)$, and $0 < h^+(s_0) < \infty$. Because $s_1$ is the only non-self-loop neighbor of $s_0$ in $S$, $s_0$ is not an exit, and any path leaving $\{s_0\}$ takes its first non-self-loop step from $s_0$ to $s_1$, violating monotonicity. Therefore no monotone path from $s_0$ reaches an exit, so **$s_0 = s_I$ is a strict local minimum**.

Finally, for $1 \le j \le k - 1$ we have $h^+(s_j) = k + 2 - j > 2$; at $j = k$, we have $h^+(s_k) = 2$ and its neighbor $s_{k+1}$ satisfies $h^+(s_{k+1}) = 1 < 2$, so $s_k$ is an exit. Since the shortest path in $S$ from $s_0$ to $s_k$ is $(s_0, s_1, \dots, s_k)$, we obtain $\mathrm{ed}(s_0) = k$. $\square$

---

## 4. Remarks on Alternative Readings

1. **Disjoint preconditions and effects:** Replacing $o_{\mathrm{del}}$ by $o'_{\mathrm{del}} = (\{(p_k, 1)\}, \{(z, 0)\})$ yields a task $T'_k$ with $X_{\mathrm{pre}_o} \cap X_{\mathrm{eff}_o} = \emptyset$ for every $o \in O$. Because $p_k = 0$ in $s_0, \dots, s_k$ and $z = 1$ in $s_{k+1}$ (while $z = 0$ already in $s_{k+2}$), $o'_{\mathrm{del}}$ produces the exact same non-self-loop transitions on $\{s_0, \dots, s_{k+2}\}$, and the exact same lower- and upper-bound proofs give the identical $h^+$ values at every reachable state (note $o_{\mathrm{del}}$'s only needed precondition beyond $(z, 1) \in s_j$ was $(p_k, 1)$).
2. **Compiled Boolean representation (p. 159):** Creating two Boolean propositions $\mathrm{pos}_x, \mathrm{neg}_x$ for each variable $x \in X_k$ (initially $\mathrm{neg}_x$ is true and $\mathrm{pos}_x$ is false), translating each operator $o$ to require $\mathrm{pos}_y$ for $(y, 1) \in \mathrm{pre}_o$, add $\mathrm{pos}_x$ (for $(x,1)$) or $\mathrm{neg}_x$ (for $(x,0)$), and delete the opposite proposition, and ignoring all delete lists yields the exact same graph $S^+$ and hence the identical value of $h^+(s)$ at every reachable state.
