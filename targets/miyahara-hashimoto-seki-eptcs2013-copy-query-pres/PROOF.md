# Undecidability of Weak Run-Based $n$-ary Query Preservation for Copying Top-Down Data Tree Transducers

- **Problem:** K. Miyahara, K. Hashimoto, and H. Seki, *Node Query Preservation for Deterministic Linear Top-Down Tree Transducers*, TTATT 2013, EPTCS 134, pp. 27–37 (`doi:10.4204/EPTCS.134.4`, `arXiv:1311.5572v1`, Section 5 *Future Work*, p. 36).
- **Result (Weak Query Preservation — Negative):** For every fixed integer $n \ge 1$, the **weak run-based $n$-ary node query preservation problem** is **undecidable** for deterministic copying top-down data tree transducers ($\mathrm{DT}^V$), even when restricted to copying height $1$, no regular look-ahead, no nondeterminism, and value copying only at the root and dummy leaves (allowing value-erasing and subtree-deleting rules as in the source model).
- **Scope Disclosure:** **Strong** run-based query preservation remains **open** (see Section 5); proper-output-only (non-value-erasing) $\mathrm{DT}^V$ transducers are likewise not claimed here (see Section 1 and Section 5).
- **Verification script:** [verify.py](verify.py) (independently verified pure-integer verifier, `ast`/`signal`/`sys` only, `627` lines, `23,140` B, `5,010` AST nodes, `0` `//` ops, SHA-256 `a85bf0ccbb9cc7d2a9969fd2c4fe6616b00b7243ee39e0d9cf9e2fac014f4e30`, exit `0`, `OVERALL=PASS`). Verified scope: pure-integer (`ast`/`signal`/`sys` only) deterministic $\mathrm{DT}^V$ simulator checking determinism, exact $T(L_0)$ coverage, subtree-deletion domain intersection, `r_1(#)` rejection, NO-PCP range inclusion $T(L_1) \subseteq T(L_0)$, YES-PCP splicing violation on the concrete 1-state deterministic unary automaton `A'` (`q_u -> 0(q_u) | 1(q_u) | #`), and $n$-ary distinct-state / distinct-value witnesses ($n = 1$ and $n \ge 2$).

---

## 1. Exact Model and Definitions

All definitions follow *EPTCS* **134**, pp. 28–30 (`arXiv:1311.5572v1`) verbatim:

1. **Data trees (Section 2.1, p. 28):** $\mathbb{N} = \{0, 1, 2, \dots\}$ denotes the nonnegative integers (in particular, $0 \in \mathbb{N}$). A ranked alphabet $\Sigma$ partitions into $\Sigma_k = \{\sigma \in \Sigma \mid \operatorname{rk}(\sigma) = k\}$. A data tree $t \in T_\Sigma^{(\mathbb{N})}$ attaches an optional value $\operatorname{val}(t, v) \in \mathbb{N}$ to each position $v \in \operatorname{pos}(t)$; $t$ is *proper* if every position carries a value, and $t^- \in T_\Sigma$ strips all values from $t$.
2. **Tree automata (Section 2.2, p. 28):** A (nondeterministic) tree automaton (TA) is $A = (P, \Sigma, P_I, \delta)$ with rules $p \to \sigma(p_1, \dots, p_k)$. An accepting run is a map $m : \operatorname{pos}(t) \to P$ with $m(\varepsilon) \in P_I$ and $m(v) \to \operatorname{lab}(t, v)(m(v1), \dots, m(vk)) \in \delta$ for every $v \in \operatorname{pos}(t)$; $\operatorname{RUN}(A, t)$ denotes the set of all accepting runs. A TA is *reduced* if every state and every rule appears in some accepting run of some tree in $L(A)$.
3. **Copying deterministic top-down data tree transducers $\mathrm{DT}^V$ (Section 2.2, pp. 28–29):** A linear top-down data tree transducer ($\mathrm{LT}^V$) is $T = (P_T, \Sigma, \Delta, P_I, \delta_T)$ with rules of the form
   $$p(\sigma^{(z)}(x_1, \dots, x_k)) \to C^{(j \gets z)}[p_1(x_1), \dots, p_k(x_k)],$$
   where $(j \gets z)$ is an optional *value position designation* at a single non-variable position $j \in \operatorname{pos}(C)$ (at most one per rule, p. 29; the source text contains a minor typographical slip writing `pos(V), t/v` for `pos(C), C/v`). The relation $\operatorname{rel}(T)$ consists of all $(t, t')$ with $p_I(t) \Rightarrow_T^* t'$ ($p_I \in P_I$), requiring the input $t \in T_\Sigma^{(\mathbb{N})}$ to be **proper**, while the output $t' \in T_\Delta^{(\mathbb{N})}$ need **not** be proper (p. 29). Both **subtree-deleting** rules (omitting some input variable $x_i$ from the RHS, p. 29) and **value-erasing** rules (omitting $(j \gets z)$, p. 29) are explicitly included in the model. $T$ is *deterministic* if $|P_I| = 1$ and each pair $(p, \sigma) \in P_T \times \Sigma$ occurs on the LHS of at most one rule (p. 29), in which case $T(t)$ is a partial function.
   Relaxing linearity solely allows input variables $x_i$ to appear multiple times on the RHS (a rule $p(\sigma^{(z)}(x_1, \dots, x_k)) \to C^{(j \gets z)}[p_1(x_{i_1}), \dots, p_r(x_{i_r})]$ with $i_\ell \in [k]$); we denote this class by $\mathrm{DT}^V$. (In our construction, every rule copies a single subtree variable at most once, only at the root, with copying height $1$, and preserves value-erasing / subtree-deleting rules as permitted on p. 29; proper-output-only $\mathrm{DT}^V$ transducers are not claimed.)
4. **Run-based $n$-ary queries (Section 2.3, p. 29):** An $n$-RQ is a pair $Q = (A, S)$ where $A = (P, \Sigma, P_I, \delta)$ is a **reduced** TA (p. 29) and $S \subseteq P^n$ is such that every tuple $s \in S$ consists of **$n$ pairwise distinct states** (p. 29). For a data tree $t$,
   $$Q(t) = \bigcup_{m \in \operatorname{RUN}(A, t^-)} \{(v_1, \dots, v_n) \in \operatorname{pos}(t)^n \mid (m(v_1), \dots, m(v_n)) \in S\},$$
   $$\operatorname{val}(Q(t)) = \{(\operatorname{val}(t, v_1), \dots, \operatorname{val}(t, v_n)) \mid (v_1, \dots, v_n) \in Q(t)\}.$$
5. **Weak and strong query preservation (Section 2.4, p. 30):** Given $T \in \mathrm{DT}^V$ and an $n$-RQ $Q$:
   - $T$ **weakly preserves** $Q$ if there exists an $n$-RQ $Q'$ (over $\Delta$) such that for every $t_d \in \operatorname{rng}(T)$,
     $$\operatorname{val}(Q'(t_d)) = \bigcup_{t \in T^{-1}(t_d)} \operatorname{val}(Q(t)). \tag{Eq. (2), p. 30}$$
     Note that Eq. (2) (p. 30) is a literal **equality** `=`, *not* a superset inclusion `⊇` (under `⊇`, selecting all output nodes would be trivially YES; any informal summary prose describing the RHS as "includes" refers to Eq. (2)).
   - $T$ **strongly preserves** $Q$ if there exists an $n$-RQ $Q'$ such that for every $t \in \operatorname{dom}(T)$, $\operatorname{val}(Q'(T(t))) = \operatorname{val}(Q(t))$ (Eq. (1), p. 30). Equivalently, $T$ weakly preserves $Q$ and $\operatorname{val}(Q(t_1)) = \operatorname{val}(Q(t_2))$ whenever $T(t_1) = T(t_2)$.

---

## 2. Main Theorem

**Theorem 1.** *For every fixed integer $n \ge 1$, the following problem is undecidable: given a copying deterministic top-down data tree transducer $T \in \mathrm{DT}^V$ (with copying height $1$, no regular look-ahead, and at most one value copy per rule) and a run-based $n$-ary query $Q$ over the input alphabet of $T$, decide whether $T$ weakly preserves $Q$.*

We prove Theorem 1 by a computable many-one reduction from Post's Correspondence Problem (PCP) over $\{0, 1\}$.

Let $I = \{(u_1, v_1), \dots, (u_m, v_m)\}$ be an instance of PCP with $m \ge 1$ and nonempty binary strings $u_i, v_i \in \{0, 1\}^+$ for every $i \in [m]$. A *solution* to $I$ is a nonempty sequence of indices $x = i_1 \cdots i_\ell \in [m]^+$ ($\ell \ge 1$) such that $u_x = v_x$, where $u_x := u_{i_1} \cdots u_{i_\ell}$ and $v_x := v_{i_1} \cdots v_{i_\ell}$. Deciding whether $I$ has a solution is classical and undecidable. (Note that requiring $m \ge 1$ and $u_i, v_i \in \{0, 1\}^+$ is without loss of generality for PCP, ensures $|u_x|, |v_x| \ge 1$ for every $x \in [m]^+$, and ensures the query automaton $A$ below is reduced.)

---

## 3. Construction of $(T, Q)$

Fix $n \ge 1$. To avoid overloading symbols, we use **pairwise disjoint** input letters $a_0, a_1$ (encoding binary strings) and $b_1, \dots, b_m$ (encoding PCP index sequences), plus $n - 1$ distinct dummy leaf symbols $d_2, \dots, d_n$ (empty when $n = 1$).

### 3.1 Ranked Alphabets

- **Input alphabet $\Sigma$:**
  - $\Sigma_0 = \{\#, d_2, \dots, d_n\}$ (just $\{\#\}$ when $n = 1$),
  - $\Sigma_1 = \{a_0, a_1, \mathrm{tail}_0, \mathrm{tail}_1, b_1, \dots, b_m\}$,
  - $\Sigma_2 = \{\mathrm{split}\}$,
  - $\Sigma_n = \{r_{01}, r_{10}, r_{\mathrm{pre}}, r_{\mathrm{suf}}, r_1\}$ (when $n = 1$, these five root symbols join $\Sigma_1$; when $n = 2$, they join $\Sigma_2$).
  (All five root symbols are distinct from $\mathrm{split}, a_0, a_1, \mathrm{tail}_0, \mathrm{tail}_1, b_1, \dots, b_m$.)
- **Output alphabet $\Delta$:**
  - $\Delta_0 = \{\#, d_2, \dots, d_n\}$,
  - $\Delta_1 = \{0, 1\}$,
  - $\Delta_{n+1} = \{c\}$ (arity $2$ when $n = 1$).

For any string $y = y_1 \cdots y_r \in \{0, 1\}^*$ ($r \ge 0$), let $t_y \in T_\Delta$ denote the valueless unary tree $y_1(\cdots y_r(\#)\cdots)$ (with $t_\varepsilon = \#$), and let $a_y[\,\cdot\,]$ denote the unary input context $a_{y_1}(\cdots a_{y_r}(\cdot)\cdots)$ (with $a_\varepsilon[t] = t$). For a nonempty output string $w = w_1 \cdots w_r \in \{0, 1\}^+$, let $w[\,\cdot\,]$ denote the unary output context $w_1(\cdots w_r(\cdot)\cdots)$. For an index sequence $x = i_1 \cdots i_\ell \in [m]^+$, let $b_x[\,\cdot\,]$ denote $b_{i_1}(\cdots b_{i_\ell}(\cdot)\cdots)$. (In input data trees, every node carries an arbitrary value in $\mathbb{N}$; we write $a_y[\,\cdot\,]$ and $b_x[\,\cdot\,]$ up to node values when describing stripped trees $t^-$.)

### 3.2 Deterministic Copying Transducer $T$

Define $T = (P_T, \Sigma, \Delta, \{p_0\}, \delta_T)$ with state set
$$P_T = \{p_0, p_L, p_R, p_{\mathrm{preL}}, p_{\mathrm{preR}}, p_{\mathrm{id}}, p_{u1}, p_u, p_{v1}, p_v\} \cup \{p_{d_j} \mid 2 \le j \le n\}.$$
Write $\vec{x}_d := (x_2, \dots, x_n)$ and $\vec{d}(x) := (p_{d_2}(x_2), \dots, p_{d_n}(x_n))$ (both empty when $n = 1$). The rules $\delta_T$ are:

1. **Five root rules (copying height $1$, single value designation $\varepsilon \gets z_1$):**
   $$\begin{aligned}
   p_0(r_{01}^{(z_1)}(x_1, \vec{x}_d)) &\to c^{(\varepsilon \gets z_1)}(p_L(x_1), p_R(x_1), \vec{d}(x)), \\
   p_0(r_{10}^{(z_1)}(x_1, \vec{x}_d)) &\to c^{(\varepsilon \gets z_1)}(p_R(x_1), p_L(x_1), \vec{d}(x)), \\
   p_0(r_{\mathrm{pre}}^{(z_1)}(x_1, \vec{x}_d)) &\to c^{(\varepsilon \gets z_1)}(p_{\mathrm{preL}}(x_1), p_{\mathrm{preR}}(x_1), \vec{d}(x)), \\
   p_0(r_{\mathrm{suf}}^{(z_1)}(x_1, \vec{x}_d)) &\to c^{(\varepsilon \gets z_1)}(p_{\mathrm{preR}}(x_1), p_{\mathrm{preL}}(x_1), \vec{d}(x)), \\
   p_0(r_1^{(z_1)}(x_1, \vec{x}_d)) &\to c^{(\varepsilon \gets z_1)}(p_{u1}(x_1), p_{v1}(x_1), \vec{d}(x)).
   \end{aligned}$$
2. **Dummy-leaf rules (for each $2 \le j \le n$, single value designation $\varepsilon \gets z_j$):**
   $$p_{d_j}(d_j^{(z_j)}) \to d_j^{(\varepsilon \gets z_j)}.$$
3. **Mismatch rules (for $s \in \{0, 1\}$, value-erasing; `split` rules delete one subtree):**
   $$\begin{aligned}
   p_L(a_s^{(z)}(x)) &\to s(p_L(x)), & p_L(\mathrm{split}^{(z)}(x_1, x_2)) &\to 0(p_{\mathrm{id}}(x_1)), \\
   p_R(a_s^{(z)}(x)) &\to s(p_R(x)), & p_R(\mathrm{split}^{(z)}(x_1, x_2)) &\to 1(p_{\mathrm{id}}(x_2)).
   \end{aligned}$$
4. **Strict-prefix rules (for $s \in \{0, 1\}$, value-erasing; `p_preL` deletes $x$ under `tail_s`):**
   $$\begin{aligned}
   p_{\mathrm{preL}}(a_s^{(z)}(x)) &\to s(p_{\mathrm{preL}}(x)), & p_{\mathrm{preL}}(\mathrm{tail}_s^{(z)}(x)) &\to \#, \\
   p_{\mathrm{preR}}(a_s^{(z)}(x)) &\to s(p_{\mathrm{preR}}(x)), & p_{\mathrm{preR}}(\mathrm{tail}_s^{(z)}(x)) &\to s(p_{\mathrm{id}}(x)).
   \end{aligned}$$
5. **Identity rules (for $s \in \{0, 1\}$, value-erasing):**
   $$p_{\mathrm{id}}(a_s^{(z)}(x)) \to s(p_{\mathrm{id}}(x)), \qquad p_{\mathrm{id}}(\#^{(z)}) \to \#.$$
6. **PCP-encoding rules (for each $i \in [m]$, value-erasing):**
   $$\begin{aligned}
   p_{u1}(b_i^{(z)}(x)) &\to u_i[p_u(x)], & p_u(b_i^{(z)}(x)) &\to u_i[p_u(x)], & p_u(\#^{(z)}) &\to \#, \\
   p_{v1}(b_i^{(z)}(x)) &\to v_i[p_v(x)], & p_v(b_i^{(z)}(x)) &\to v_i[p_v(x)], & p_v(\#^{(z)}) &\to \#.
   \end{aligned}$$

*Syntactic validity and determinism:* We have $|P_I| = |\{p_0\}| = 1$. Every rule has at most one value position designation $(j \gets z)$ (Section 2.2, p. 29), and the symbols $a_0, a_1, b_1, \dots, b_m, \mathrm{tail}_0, \mathrm{tail}_1, \mathrm{split}, \#, d_2, \dots, d_n$, and the five root symbols are pairwise disjoint, so each pair $(p, \sigma) \in P_T \times \Sigma$ matches at most one rule (p. 29). Every non-root rule is linear and value-erasing (except $p_{d_j}$ which copies its own leaf value to position $\varepsilon$). Only the root rules copy $x_1$, yielding copying height $1$. All output trees have values precisely at positions $\{\varepsilon, 3, \dots, n+1\}$ (just $\{\varepsilon\}$ when $n = 1$), with all other output nodes valueless (permitted on p. 29).

### 3.3 Exact Domain and Range Characterization

Partition $\operatorname{dom}(T)$ into $L_0 = \{t \in \operatorname{dom}(T) \mid \operatorname{lab}(t, \varepsilon) \in \{r_{01}, r_{10}, r_{\mathrm{pre}}, r_{\mathrm{suf}}\}\}$ and $L_1 = \{t \in \operatorname{dom}(T) \mid \operatorname{lab}(t, \varepsilon) = r_1\}$.

- **Subtree-deletion domain intersections:** For a proper input tree $t$ with root in $\{r_{01}, r_{10}\}$ and first child $t_1$, derivation $p_0(t) \Rightarrow_T^* t'$ succeeds only when *both* $p_L(t_1)$ and $p_R(t_1)$ terminate. Thus $t_1^-$ must be $a_s[\mathrm{split}(t', t'')]$ where $p_{\mathrm{id}}$ accepts both $t'$ and $t''$ (since $p_L$ checks $t'$ while deleting $t''$, and $p_R$ checks $t''$ while deleting $t'$), forcing $(t')^-, (t'')^- \in \{a_0, a_1\}^*\#$.
  Similarly, for a proper input tree $t$ with root in $\{r_{\mathrm{pre}}, r_{\mathrm{suf}}\}$ and first child $t_1$, $p_{\mathrm{preL}}$ deletes the subtree $t'$ under $\mathrm{tail}_b$, while $p_{\mathrm{preR}}$ executes $p_{\mathrm{id}}(t')$ on the same copy of $t_1$. Thus both terminate iff $t_1^- = a_s[\mathrm{tail}_b(t')]$ with $b \in \{0, 1\}$ and $(t')^- \in \{a_0, a_1\}^*\#$.
  For root $r_1$, $p_{u1}$ and $p_{v1}$ have no rule on $\#$, so $t_1$ is rejected if $t_1^- = \#$; both terminate iff $t_1^- = b_x[\#]$ for some nonempty $x \in [m]^+$.
  For every $2 \le j \le n$, child $j$ of the root must be a leaf $d_j^{(z_j)}$ ($z_j \in \mathbb{N}$).

- **Range of $L_0$:** Write $\vec{D}(z) := (d_2^{(z_2)}, \dots, d_n^{(z_n)})$ for $(z_2, \dots, z_n) \in \mathbb{N}^{n-1}$ (empty when $n = 1$). We claim
  $$T(L_0) = \{c^{(z_1)}(t_{y_1}, t_{y_2}, \vec{D}(z)) \mid y_1, y_2 \in \{0, 1\}^*,\; y_1 \neq y_2,\; z_1, \dots, z_n \in \mathbb{N}\}.$$
  *($\subseteq$)* On $r_{01}$ with $t_1^- = a_s[\mathrm{split}(a_{w_1}[\#], a_{w_2}[\#])]$, the output children $(1, 2)$ are $(t_{s 0 w_1}, t_{s 1 w_2})$, which differ at position $|s|+1$ ($0$ vs $1$). On $r_{10}$ they are $(t_{s 1 w_2}, t_{s 0 w_1})$, which differ at position $|s|+1$ ($1$ vs $0$). On $r_{\mathrm{pre}}$ with $t_1^- = a_s[\mathrm{tail}_b(a_w[\#])]$, they are $(t_s, t_{s b w})$, which satisfy $|s| < |s| + 1 + |w|$; on $r_{\mathrm{suf}}$ they are $(t_{s b w}, t_s)$, with $|s| + 1 + |w| > |s|$. In every case $y_1 \neq y_2$.
  *($\supseteq$)* Given any $y_1, y_2 \in \{0, 1\}^*$ with $y_1 \neq y_2$ and any $z_1, \dots, z_n \in \mathbb{N}$, let $s \in \{0, 1\}^*$ be the longest common prefix of $y_1$ and $y_2$, writing $y_1 = s\alpha_1$ and $y_2 = s\alpha_2$. Four mutually exclusive and exhaustive cases arise:
  1. $\alpha_1 = 0w_1$, $\alpha_2 = 1w_2$: apply $r_{01}$ to $a_s[\mathrm{split}(a_{w_1}[\#], a_{w_2}[\#])]$.
  2. $\alpha_1 = 1w_1$, $\alpha_2 = 0w_2$: apply $r_{10}$ to $a_s[\mathrm{split}(a_{w_2}[\#], a_{w_1}[\#])]$ (note the swapped order of the two children, since $p_L$ emits $0(p_{\mathrm{id}}(x_1))$ and $p_R$ emits $1(p_{\mathrm{id}}(x_2))$).
  3. $\alpha_1 = \varepsilon$, $\alpha_2 = bw$ ($b \in \{0, 1\}$): apply $r_{\mathrm{pre}}$ to $a_s[\mathrm{tail}_b(a_w[\#])]$.
  4. $\alpha_1 = bw$, $\alpha_2 = \varepsilon$ ($b \in \{0, 1\}$): apply $r_{\mathrm{suf}}$ to $a_s[\mathrm{tail}_b(a_w[\#])]$.
  Attaching root value $z_1$, dummy leaves $d_2^{(z_2)}, \dots, d_n^{(z_n)}$, and arbitrary values (e.g., $0$) on all remaining internal input nodes yields a proper input tree $t \in L_0$ with $T(t) = c^{(z_1)}(t_{y_1}, t_{y_2}, \vec{D}(z))$.

- **Range of $L_1$:** Because $p_{u1}$ and $p_{v1}$ concatenate $u_{i_1}, \dots, u_{i_\ell}$ and $v_{i_1}, \dots, v_{i_\ell}$ top-down in order and reject $\#$,
  $$T(L_1) = \{c^{(z_1)}(t_{u_x}, t_{v_x}, \vec{D}(z)) \mid x \in [m]^+,\; z_1, \dots, z_n \in \mathbb{N}\}.$$

### 3.4 Run-Based $n$-ary Query $Q = (A, S)$

Define the TA $A = (P_A, \Sigma, \{q_{\mathrm{sel}}, q_{\mathrm{nosel}}\}, \delta_A)$ with state set
$$P_A = \{q_{\mathrm{sel}}, q_{\mathrm{nosel}}, q_{\mathrm{sp}}, q_{\mathrm{tl}}, q_{\mathrm{id}}, q_{w1}, q_w\} \cup \{q_j \mid 2 \le j \le n\}$$
and rules (writing $\vec{q}_d := (q_2, \dots, q_n)$, empty when $n = 1$):
- $q_{\mathrm{sel}} \to \rho(q_{\mathrm{sp}}, \vec{q}_d)$ for $\rho \in \{r_{01}, r_{10}\}$, and $q_{\mathrm{sel}} \to \rho(q_{\mathrm{tl}}, \vec{q}_d)$ for $\rho \in \{r_{\mathrm{pre}}, r_{\mathrm{suf}}\}$;
- $q_{\mathrm{sp}} \to a_0(q_{\mathrm{sp}}) \mid a_1(q_{\mathrm{sp}}) \mid \mathrm{split}(q_{\mathrm{id}}, q_{\mathrm{id}})$;
- $q_{\mathrm{tl}} \to a_0(q_{\mathrm{tl}}) \mid a_1(q_{\mathrm{tl}}) \mid \mathrm{tail}_0(q_{\mathrm{id}}) \mid \mathrm{tail}_1(q_{\mathrm{id}})$;
- $q_{\mathrm{id}} \to a_0(q_{\mathrm{id}}) \mid a_1(q_{\mathrm{id}}) \mid \#$;
- $q_{\mathrm{nosel}} \to r_1(q_{w1}, \vec{q}_d)$, $q_{w1} \to b_i(q_w)$ ($i \in [m]$), $q_w \to b_i(q_w) \mid \#$ ($i \in [m]$);
- $q_j \to d_j$ for each $2 \le j \le n$.

Set $S := \{(q_{\mathrm{sel}}, q_2, \dots, q_n)\}$ (just $\{(q_{\mathrm{sel}})\}$ when $n = 1$).

*Properties of $Q$:*
1. Every state in the sole tuple $(q_{\mathrm{sel}}, q_2, \dots, q_n) \in S$ is pairwise distinct (Section 2.3, p. 29).
2. $A$ is **reduced** (p. 29): $q_{\mathrm{sel}}$ and $q_{\mathrm{nosel}}$ accept the trees derived from $r_{01}, r_{10}, r_{\mathrm{pre}}, r_{\mathrm{suf}}$ and $r_1$ respectively (using $m \ge 1$ so $b_1$ exists to exercise $q_{w1}, q_w$, and using $a_0, a_1$ once under $q_{\mathrm{sp}}, q_{\mathrm{tl}}, q_{\mathrm{id}}$ and $b_i$ under $q_{w1}, q_w$ to exercise every rule).
3. By Section 3.3, $L(A) = \{t^- \mid t \in \operatorname{dom}(T)\}$, and $A$ is deterministic (each stripped tree $t^-$ has a unique accepting run).
4. In any accepting run on $t^-$, state $q_{\mathrm{sel}}$ occurs exclusively at $\varepsilon$ (and only when $t \in L_0$), while for each $2 \le j \le n$, state $q_j$ occurs exclusively at position $j$ (the leaf $d_j^{(z_j)}$). Therefore, for every $t \in \operatorname{dom}(T)$ with root value $z_1$ and dummy leaf values $z_2, \dots, z_n$:
   $$\operatorname{val}(Q(t)) = \begin{cases} \{(z_1, z_2, \dots, z_n)\} & \text{if } t \in L_0, \\ \emptyset & \text{if } t \in L_1. \end{cases}$$

---

## 4. Correctness of the Reduction

We prove: **$I$ has no PCP solution $\iff$ $T$ weakly preserves $Q$.**

### 4.1 ($\implies$) No PCP solution implies $T$ weakly preserves $Q$

Suppose $u_x \neq v_x$ for every $x \in [m]^+$. Then by Section 3.3, every tree $c^{(z_1)}(t_{u_x}, t_{v_x}, \vec{D}(z)) \in T(L_1)$ has distinct children $t_{u_x} \neq t_{v_x}$, so $T(L_1) \subseteq T(L_0)$ and hence $\operatorname{rng}(T) = T(L_0)$. Consequently, every $t_d = c^{(z_1)}(t_{y_1}, t_{y_2}, \vec{D}(z)) \in \operatorname{rng}(T)$ has at least one preimage in $L_0$ (yielding $\operatorname{val}(Q(t)) = \{(z_1, z_2, \dots, z_n)\}$), while any preimage in $L_1$ yields $\emptyset$. Thus
$$\bigcup_{t \in T^{-1}(t_d)} \operatorname{val}(Q(t)) = \{(z_1, z_2, \dots, z_n)\}$$
for every $t_d \in \operatorname{rng}(T)$.

Define the $n$-RQ $Q' = (A', S')$ over $\Delta$ by:
- $A' = (\{q_r, q_u\} \cup \{q_2, \dots, q_n\}, \Delta, \{q_r\}, \delta')$, where
  $$\delta' = \{q_r \to c(q_u, q_u, q_2, \dots, q_n),\; q_u \to 0(q_u),\; q_u \to 1(q_u),\; q_u \to \#\} \cup \{q_j \to d_j \mid 2 \le j \le n\},$$
- $S' = \{(q_r, q_2, \dots, q_n)\}$.

All $n$ states in the tuple $(q_r, q_2, \dots, q_n)$ are pairwise distinct (Section 2.3, p. 29). $A'$ is **reduced** (p. 29): the single tree $c(t_0, t_1, d_2, \dots, d_n) = c(0(\#), 1(\#), d_2, \dots, d_n)$ (with any values, e.g., $c^{(0)}(0(\#), 1(\#), d_2^{(2)}, \dots, d_n^{(n)}) \in T(L_0)$) has an accepting run that visits every state and fires every rule of $\delta'$ (4 rules when $n = 1$, $n + 3$ rules for general $n \ge 1$). For every $t_d = c^{(z_1)}(t_{y_1}, t_{y_2}, \vec{D}(z)) \in \operatorname{rng}(T)$, $A'$ has a unique accepting run on $t_d^-$ assigning $q_r$ exclusively to $\varepsilon$ and $q_j$ exclusively to position $j + 1$ ($2 \le j \le n$). Hence
$$\operatorname{val}(Q'(t_d)) = \{(z_1, z_2, \dots, z_n)\} = \bigcup_{t \in T^{-1}(t_d)} \operatorname{val}(Q(t))$$
for all $t_d \in \operatorname{rng}(T)$, establishing Eq. (2) (p. 30). Thus $T$ weakly preserves $Q$.

### 4.2 ($\impliedby$) PCP solution implies $T$ does not weakly preserve $Q$

Suppose $I$ has a solution $x^* \in [m]^+$ with $u_{x^*} = v_{x^*} =: w^*$. Because $x^*$ is nonempty and every $u_i \in \{0, 1\}^+$, we have $|w^*| \ge 1$. Assume for contradiction that some (possibly nondeterministic) $n$-RQ $Q' = (A', S')$ with $A' = (P', \Delta, P'_I, \delta')$ weakly preserves $Q$.

For each integer $a \ge 1$, define the subset of states of $A'$ that can root a valid sub-run on the unary tree $t_{(w^*)^a}$:
$$S_L(a) := \{p \in P' \mid \exists \text{ map } \mu : \operatorname{pos}(t_{(w^*)^a}) \to P' \text{ with } \mu(\varepsilon) = p \text{ and } \forall v,\, \mu(v) \to \operatorname{lab}(t_{(w^*)^a}, v)(\mu(v1)) \in \delta'\}$$
(with $\mu(v) \to \# \in \delta'$ at the unique leaf $v$ labeled $\#$). Since $P'$ is finite, there are at most $2^{|P'|}$ distinct subsets of $P'$. By the pigeonhole principle, there exist integers $1 \le a_1 < a_2 \le 2^{|P'|} + 1$ such that
$$S_L(a_1) = S_L(a_2).$$

Fix the $n$ pairwise distinct nonnegative integers $\vec{\nu} = (\nu_1, \nu_2, \dots, \nu_n) := (0, 2, 3, \dots, n) \in \mathbb{N}^n$ (just $(0)$ when $n = 1$; note $0 \in \mathbb{N}$ by Section 2.1, p. 28), and define two output trees:
$$\begin{aligned}
t_{\neq} &:= c^{(0)}(t_{(w^*)^{a_1}}, t_{(w^*)^{a_2}}, d_2^{(2)}, \dots, d_n^{(n)}), \\
t_= &:= c^{(0)}(t_{(w^*)^{a_1}}, t_{(w^*)^{a_1}}, d_2^{(2)}, \dots, d_n^{(n)}).
\end{aligned}$$

1. **Behavior on $t_{\neq}$:** Because $a_1 < a_2$ and $|w^*| \ge 1$, we have $|(w^*)^{a_1}| < |(w^*)^{a_2}|$, so $(w^*)^{a_1} \neq (w^*)^{a_2}$. By Section 3.3, $t_{\neq} \in T(L_0) \subseteq \operatorname{rng}(T)$, and thus $\bigcup_{t \in T^{-1}(t_{\neq})} \operatorname{val}(Q(t)) = \{\vec{\nu}\}$. By Eq. (2) (p. 30), $\vec{\nu} \in \operatorname{val}(Q'(t_{\neq}))$.
   Therefore there exist an accepting run $m \in \operatorname{RUN}(A', t_{\neq}^-)$ and a tuple of positions $(v_1, v_2, \dots, v_n) \in \operatorname{pos}(t_{\neq})^n$ such that $(m(v_1), \dots, m(v_n)) \in S'$ and $(\operatorname{val}(t_{\neq}, v_1), \dots, \operatorname{val}(t_{\neq}, v_n)) = (0, 2, \dots, n)$.
   In $t_{\neq}$, the *only* positions carrying data values are $\varepsilon$ (value $0$) and $j + 1$ (value $j$, for $2 \le j \le n$). Because these $n$ values are pairwise distinct, we must have
   $$(v_1, v_2, \dots, v_n) = (\varepsilon, 3, \dots, n + 1)$$
   (just $(\varepsilon)$ when $n = 1$). Writing $p_{\mathrm{root}} := m(\varepsilon) \in P'_I$, $p_1 := m(1)$, $p_2 := m(2)$, and $p_{d,j} := m(j+1)$ ($2 \le j \le n$), we have:
   - $(p_{\mathrm{root}}, p_{d,2}, \dots, p_{d,n}) \in S'$,
   - $p_{\mathrm{root}} \to c(p_1, p_2, p_{d,2}, \dots, p_{d,n}) \in \delta'$,
   - $p_1 \in S_L(a_1)$ (witnessed by the subtree run $m|_1$ on $t_{(w^*)^{a_1}}$),
   - $p_2 \in S_L(a_2)$ (witnessed by the subtree run $m|_2$ on $t_{(w^*)^{a_2}}$).

2. **Splicing onto $t_=$:** Because $S_L(a_2) = S_L(a_1)$, we have $p_2 \in S_L(a_1)$. Hence there exists a valid sub-run $m'_2$ of $A'$ on $t_{(w^*)^{a_1}}$ with root state $m'_2(\varepsilon) = p_2$. Define $m' : \operatorname{pos}(t_=^-) \to P'$ by keeping $m$ unchanged on $\{\varepsilon, 3, \dots, n+1\}$ and on the subtree rooted at position $1$, and replacing the subtree run at position $2$ with $m'_2$:
   $$m'(\varepsilon) = p_{\mathrm{root}}, \quad m'(1u) = m(1u), \quad m'(2u) = m'_2(u), \quad m'(j+1) = p_{d,j} \;\;(2 \le j \le n).$$
   Every node of $t_=^-$ obeys a valid transition rule of $\delta'$ (at $\varepsilon$, $p_{\mathrm{root}} \to c(p_1, p_2, p_{d,2}, \dots, p_{d,n}) \in \delta'$; inside child $1$, $m|_1$ is valid on $t_{(w^*)^{a_1}}$; inside child $2$, $m'_2$ is valid on $t_{(w^*)^{a_1}}$; at leaves $3, \dots, n+1$, $p_{d,j} \to d_j \in \delta'$), and $m'(\varepsilon) = p_{\mathrm{root}} \in P'_I$. Thus $m' \in \operatorname{RUN}(A', t_=^-)$.
   Moreover, $(m'(\varepsilon), m'(3), \dots, m'(n+1)) = (p_{\mathrm{root}}, p_{d,2}, \dots, p_{d,n}) \in S'$, and the data values of $t_=$ at $(\varepsilon, 3, \dots, n+1)$ are still $(0, 2, \dots, n) = \vec{\nu}$. Hence $\vec{\nu} \in \operatorname{val}(Q'(t_=))$.

3. **Contradiction:** Consider the nonempty index word $y := (x^*)^{a_1} \in [m]^+$. Since $u_{x^*} = v_{x^*} = w^*$, we have $u_y = v_y = (w^*)^{a_1}$, so by Section 3.3, $t_= \in T(L_1) \subseteq \operatorname{rng}(T)$. On the other hand, the first two children of $t_=$ are identical ($t_{(w^*)^{a_1}} = t_{(w^*)^{a_1}}$), so $t_= \notin T(L_0)$ by Section 3.3. Therefore every preimage $t \in T^{-1}(t_=)$ lies in $L_1$ and satisfies $\operatorname{val}(Q(t)) = \emptyset$, giving
   $$\bigcup_{t \in T^{-1}(t_=)} \operatorname{val}(Q(t)) = \emptyset \neq \operatorname{val}(Q'(t_=)) \ni \vec{\nu},$$
   contradicting Eq. (2) (p. 30).

Therefore $T$ weakly preserves $Q$ if and only if $I$ has no PCP solution. Since the construction of $(T, Q)$ from $I$ is effective and PCP is undecidable, weak run-based $n$-ary query preservation for $\mathrm{DT}^V$ is undecidable for every fixed $n \ge 1$. $\square$

---

## 5. Scope Remarks and Remaining Open Questions

1. **Strong query preservation remains open:** In the construction above, whenever $I$ has no PCP solution, $T(L_1) \subseteq T(L_0)$, so every tree $t_d \in T(L_1)$ has both an $L_1$-preimage with $\operatorname{val}(Q) = \emptyset$ and an $L_0$-preimage with $\operatorname{val}(Q) = \{\vec{\nu}\}$. Hence strong query preservation (Eq. (1), p. 30) fails even on NO-instances of PCP. Modifying the reduction so that $T(L_0) \cap T(L_1) = \emptyset$ on NO-instances (e.g., comparing $c(t_y, t_y)$ against $c(t_{u_x}, t_{v_x})$) eliminates mixed preimages, but still requires settling regular separability of the resulting disjoint non-regular ranges to construct $Q'$. Thus decidability of **strong** query preservation for copying $\mathrm{DT}^V$ remains open.
2. **Proper-output-only $\mathrm{DT}^V$:** Our transducer uses value-erasing rules (leaving internal nodes of $t_{y_1}, t_{y_2}$ valueless) and subtree-deleting rules, both explicitly allowed in the source model (Section 2.2, p. 29). Whether weak query preservation remains undecidable when every output node is required to carry a copied value (proper output trees only) is not addressed here.
3. **Journal version note:** A journal version by the same authors (*IEICE Trans. Inf. & Syst.*, Vol. **E98-D**, No. 3, pp. 512–523, Mar. 2015) extends decidability to functional *extended linear* top-down data tree transducers with regular look-ahead (still non-copying); its paywalled full text was not directly inspected here.
