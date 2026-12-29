# Exact Resolution of Ben-Amram & Lee (LMCS 2009), §8 Bullet 1

**Target:** Amir M. Ben-Amram and Chin Soon Lee, *Ranking Functions for Size-Change Termination II*, *Logical Methods in Computer Science* **5**(2:8), 2009, pp. 1–29 (`doi:10.2168/LMCS-5(2:8)2009`, `arXiv:0903.4382v4`), §8 p. 28.

**Bullet 1 (verbatim):**
> *"For fan-in/-out free graphs, will the use of multisets and multiset ordering allow ranking functions of size $2^n$ to be constructed? Or is our lower bound loose?"*

**Answer (Disproof of $2^n$ upper bound / Theorem 6.12 lower bound is loose):**
1. **Fan-out free SCT under VSO + DMO in $V_f^B$ (Theorem 1):** **No** — the $2^n$ lower bound (Theorem 6.12, p. 24) is loose. For every $n \ge 2$, the explicit fan-out free positive SCT instance $\mathrm{Star}_n$ (single flow point, $n + 1$ variables $\{x_0, x_1, \dots, x_n\}$, $2(n-1)$ graphs) forces **every** VSO ranking function $\rho_f^* : S_n \to V_f^B$ (for any positive integer $B$, and in fact any $B \in \mathbb{N}$) descending under DMO to satisfy
   $$|\rho_f^*(S_n)| \ge a(n) := \sum_{r=0}^{n-1} \frac{(n-1)!}{(n-1-r)!} = \lfloor e \cdot (n-1)! \rfloor = 2^{\Theta(n \log n)}.$$
   Already at $n = 5$ ($|V| = 6$), $a(5) = 65 > 64 = 2^6 > 32 = 2^5$, and $a(n)/c^n \to \infty$ for every constant $c > 0$. Moreover, $a(n)$ is **exact**: an explicit $a(n)$-vector normal set in $V_f^1$ ranks $\mathrm{Star}_n$ under $\min$ with SMO (hence DMO).
2. **Fan-in free SCT under VSO + MO in $V_f^B$ (Theorem 2):** The exact same lower bound $a(n) = \lfloor e \cdot (n-1)! \rfloor$ and exact matching $a(n)$-vector upper bound in $V_f^1$ hold for the transposed fan-in free instance $\mathrm{Star}_n^t$ under $\max$ with Dershowitz–Manna multiset order (MO).
3. **Sharpness — repeated-variable multisets (Theorem 3):** If odd positions are allowed to contain multisets of variables *with repetition* (departing from $V_f^B$), then $\mathrm{Star}_n$ admits a $2^{n-1}$-vector DMO ranking function, proving a super-exponential separation ($2^{n-1}$ vs $\lfloor e \cdot (n-1)! \rfloor$) between repeated-variable multisets and subset partitions $V_f^B$.
4. **Literal intersection — simultaneously fan-in free AND fan-out free SCT (Theorem 4):** If "fan-in/-out free" is read literally as graphs that are *both* fan-in free and fan-out free, then **every** positive SCT instance (arbitrary $m \ge 1$ flow points, $n \ge 1$ variables per flow point, even non-strongly-connected) admits a **size-$1$** ranking function (one single vector per flow point, no $\min$ or $\max$, even entries in $\{0, \dots, m - 1\}$ within each SCC) descending strictly under SMO (and hence simultaneously under DMO and MO), computable in polynomial time.

> **Status of §8 Bullet 2 (prior work, not claimed here):** The second bullet (*"What is the complexity of ranking functions for general SCT, and how to generate them?"*) was already resolved by A. M. Ben-Amram, *Size-Change Termination, Monotonicity Constraints and Ranking Functions*, *Logical Methods in Computer Science* **6**(3:2), 2010 (`doi:10.2168/LMCS-6(3:2)2010`, `arXiv:1005.0253`), which constructs explicit lexicographic ranking functions (without multisets) for general monotonicity constraint systems (including all general SCT instances) with at most $B_n$ (the $n$th ordered Bell number, $B_n \le 2n^{n-1}$) vectors per flow point in $O(|\mathcal{B}| \cdot n^{2n+1})$ time.

---

## 0. Conventions and Exact Combinatorics

We follow Ben-Amram & Lee (`bal09`) §§2, 4, 6 verbatim:
- $\mathrm{Var}(f) = \{x_0, x_1, \dots, x_n\}$ ($n + 1$ variables), single flow point $f$, data domain $\mathrm{Val} = \mathbb{N}$ (or any infinite well-ordered set; all witness states below use positive integers in $\mathbb{N}$).
- $V_f^B$ (`bal09` Definition 4.1, for a positive integer $B \ge 1$; extending trivially to $B = 0$ with $V_f^0 \subseteq V_f^1$): even-length tuples $\vec v = \langle v_1, v_2, \dots, v_{2\ell} \rangle$ where odd entries $v_{2t-1}$ are non-empty subsets of $\mathrm{Var}(f)$ partitioning $\mathrm{Var}(f)$, and even entries $v_{2t} \in \{0, \dots, B\}$.
- Comparison (`bal09` Definition 2.16, p. 8; see also Definitions 2.15 and 4.2): for finite multisets $A, B$ over $\mathrm{Val}$, if $|A| \ne |B|$ then $A < B \iff |A| < |B|$; if $|A| = |B|$ then **DMO** compares ascending sorted tuples lexicographically, **MO** compares descending sorted tuples lexicographically, and **SMO** holds when $A$ and $B$ can be bijectively paired with $a_i \le b_i$ for all $i$ (strictly if at least one $a_i < b_i$). Notice that for $|A| = |B|$, $A <_{\mathrm{SMO}} B \implies A <_{\mathrm{DMO}} B$ and $A <_{\mathrm{MO}} B$, and $A \le_{\mathrm{SMO}} B \implies A \le_{\mathrm{DMO}} B$ and $A \le_{\mathrm{MO}} B$.
  *(Proof: let $a_{(1)} \le \dots \le a_{(k)}$ and $b_{(1)} \le \dots \le b_{(k)}$ be ascending sorts of paired elements with $a_i \le b_i$. For each $j$, the $j$ indices giving $b_{(1)}, \dots, b_{(j)}$ satisfy $a_i \le b_i \le b_{(j)}$, so at least $j$ elements of $A$ are $\le b_{(j)}$, hence $a_{(j)} \le b_{(j)}$. If $a_{(j)} = b_{(j)}$ for all $j$, then $\sum_i a_i = \sum_i b_i$ (or, in a general well-order, for every value $v$ we have $|\{i : a_i \ge v\}| = |\{i : b_i \ge v\}|$ while $\{i : a_i \ge v\} \subseteq \{i : b_i \ge v\}$, forcing equality for every $i$). Thus strict inequality in some $a_i < b_i$ forces strict inequality in some $a_{(j)} < b_{(j)}$. The exact same argument applies to descending sorts for MO.)*
- VSO ranking function (§6): $\rho_f^* : S_n \to V_f^B$ assigning a vector $\vec v_\pi = \rho_f^*(\pi)$ to each strict total ordering $\pi$ of $\{x_1, \dots, x_n\}$ (with $x_0$ strictly greater than all $x_1, \dots, x_n$, and all variable values distinct), such that whenever $G \in \mathcal{G}$ and $G \models s \mapsto s'$ with distinct variable values and $x_0$ maximal in both $s$ and $s'$, we have $s'(\rho_f^*(\mathrm{Order}(s'))) < s(\rho_f^*(\mathrm{Order}(s)))$ lexicographically (using DMO in Theorem 1, MO in Theorem 2). Note that ignoring tied states only weakens the requirement on $\rho_f^*$, making the lower bound even stronger.
- For a vector $\vec v = \langle v_1, v_2, \dots, v_{2\ell} \rangle \in V_f^B$, we write $v[2t-1] := v_{2t-1}$ and $c(\vec v, t) := v_{2t}$.
- Define $a(n) := \sum_{r=0}^{n-1} \frac{(n-1)!}{(n-1-r)!}$ for $n \ge 2$. Substituting $k = n - 1 - r$ gives
  $$a(n) = (n-1)! \sum_{k=0}^{n-1} \frac{1}{k!} = \lfloor e \cdot (n-1)! \rfloor \qquad (n \ge 2),$$
  since $0 < (n-1)! \sum_{k=n}^{\infty} \frac{1}{k!} = \frac{1}{n} + \frac{1}{n(n+1)} + \cdots < \frac{1}{n} \cdot \frac{1}{1 - 1/n} = \frac{1}{n-1} \le 1$ for $n \ge 2$. Explicitly, $a(2) = 2$, $a(3) = 5$, $a(4) = 16$, $a(5) = 65 > 2^6 = 64 > 2^5 = 32$, $a(6) = 326 > 2^7 = 128$, and $a(n) > (n-1)! = 2^{\Theta(n \log n)}$.

---

## 1. Theorem 1 — Fan-out Free $\mathrm{Star}_n$ under VSO + DMO in $V_f^B$

### Construction

For $n \ge 2$, define $\mathrm{Star}_n := \{H_j^x, H_j^y \mid 2 \le j \le n\}$ on variables $\{x_0, x_1, \dots, x_n\}$ (single flow point $f$, $2(n-1)$ size-change graphs):
$$\begin{aligned}
H_j^x &:= \{x_1 \stackrel{\Downarrow}{\to} x_1,\; x_j \stackrel{\Downarrow}{\to} x_1\} \cup \{x_i \stackrel{\Downarrow}{\to} x_i \mid i \in \{2, \dots, n\} \setminus \{j\}\} \cup \{x_0 \stackrel{\downarrow}{\to} x_0\}, \\
H_j^y &:= \{x_1 \stackrel{\downarrow}{\to} x_j,\; x_j \stackrel{\downarrow}{\to} x_j\} \cup \{x_i \stackrel{\Downarrow}{\to} x_i \mid i \in \{2, \dots, n\} \setminus \{j\}\}.
\end{aligned}$$
Every source variable in every graph has out-degree at most $1$ (in $H_j^x$, out-degree $1$ for all $x_0, \dots, x_n$; in $H_j^y$, out-degree $0$ for $x_0$ and $1$ for all $x_1, \dots, x_n$). Thus $\mathrm{Star}_n$ is **fan-out free**.

### Lemma 1.1 (Exact $a(n)$ upper bound and SCT)

For every $n \ge 2$, let $\mathcal{A}_n$ be the set of all $a(n)$ sequences $\alpha = (a_1, \dots, a_r)$ ($0 \le r \le n - 1$) of pairwise distinct elements of $\{2, \dots, n\}$. For each $\alpha \in \mathcal{A}_n$, define $\vec v_\alpha \in V_f^1$ by
$$\vec v_\alpha := \begin{cases}
\langle \{x_{a_1}\}, 1, \dots, \{x_{a_r}\}, 1, \{x_1\}, 0, \{x_0\}, 0, R_\alpha, 0 \rangle & \text{if } r < n - 1, \\
\langle \{x_{a_1}\}, 1, \dots, \{x_{a_{n-1}}\}, 1, \{x_1\}, 0, \{x_0\}, 0 \rangle & \text{if } r = n - 1,
\end{cases}$$
where $R_\alpha := \{x_i : i \in \{2, \dots, n\} \setminus \{a_1, \dots, a_r\}\}$. Then $\rho_f(\sigma) := \min_{\alpha \in \mathcal{A}_n} \sigma(\vec v_\alpha)$ is a ranking function for $\mathrm{Star}_n$ under SMO (hence also under DMO). In particular, $\mathrm{Star}_n$ is a positive SCT instance.

*Proof.* Note $|\mathcal{A}_n| = \sum_{r=0}^{n-1} \frac{(n-1)!}{(n-1-r)!} = a(n)$, and every $\vec v_\alpha \in V_f^1$ (its odd sets partition $\{x_0, \dots, x_n\}$ and are non-empty). Moreover, $\{\vec v_\alpha : \alpha \in \mathcal{A}_n\}$ is normal (`bal09` Definition 4.12): for any $\alpha \ne \beta$, at the first index $t$ where they differ (or the shorter ends), their odd entries at position $2t - 1$ are distinct singletons (either two distinct elements of $\{x_2, \dots, x_n\}$, or $\{x_{a_t}\}$ vs. $\{x_1\}$ when $\beta$ is a proper prefix of $\alpha$), so neither dominates the other. Since the codomain of $\rho_f$ is well-founded (embedding into $(\{1, \dots, n+1\} \times \mathrm{Val}^{\le n+1}_{\mathrm{asc}} \times \{0, 1\})^{\le n+1}$ under lexicographic order, where each block records an odd set's cardinality, sorted tuple, and interleaved $\{0, 1\}$ constant), it suffices to show that for every transition $G \models (f, \sigma) \mapsto (f, \sigma')$ with $G \in \mathrm{Star}_n$ and every $\alpha = (a_1, \dots, a_r) \in \mathcal{A}_n$, there exists $\alpha' \in \mathcal{A}_n$ such that $\sigma'(\vec v_{\alpha'}) <_{\mathrm{SMO}} \sigma(\vec v_\alpha)$ (hence $\sigma'(\vec v_{\alpha'}) <_{\mathrm{DMO}} \sigma(\vec v_\alpha)$, because all sets matched before the point of strict decrease are singletons).

1. **$G = H_j^x$** (so $\sigma'(x_1) \le \min(\sigma(x_1), \sigma(x_j))$, $\sigma'(x_i) \le \sigma(x_i)$ for $i \in \{2, \dots, n\} \setminus \{j\}$, and $\sigma'(x_0) < \sigma(x_0)$):
   - *Subcase 1a:* $j = a_t$ for some $1 \le t \le r$. Take $\alpha' := (a_1, \dots, a_{t-1}) \in \mathcal{A}_n$. Positions $1, \dots, 2t-2$ satisfy $\sigma'(x_{a_u}) \le \sigma(x_{a_u})$ (for $u < t$, $a_u \ne j$) and $1 = 1$. If any inequality is strict, we are done; otherwise at position $2t-1$ we have $\sigma'(x_1) \le \sigma(x_j) = \sigma(x_{a_t})$, and at position $2t$ we have $0 < 1$. Thus $\sigma'(\vec v_{\alpha'}) < \sigma(\vec v_\alpha)$.
   - *Subcase 1b:* $j \notin \{a_1, \dots, a_r\}$. Take $\alpha' := \alpha$. Then $\sigma'(x_{a_u}) \le \sigma(x_{a_u})$ for all $1 \le u \le r$, $\sigma'(x_1) \le \sigma(x_1)$, all intermediate constants agree, and $\sigma'(x_0) < \sigma(x_0)$ strictly at position $2r + 3$. Thus $\sigma'(\vec v_{\alpha'}) < \sigma(\vec v_\alpha)$.

2. **$G = H_j^y$** (so $\sigma'(x_j) < \min(\sigma(x_1), \sigma(x_j))$, and $\sigma'(x_i) \le \sigma(x_i)$ for $i \in \{2, \dots, n\} \setminus \{j\}$):
   - *Subcase 2a:* $j = a_t$ for some $1 \le t \le r$. Take $\alpha' := \alpha$. Then $\sigma'(x_{a_u}) \le \sigma(x_{a_u})$ for all $u < t$ and $\sigma'(x_{a_t}) = \sigma'(x_j) < \sigma(x_j) = \sigma(x_{a_t})$ strictly at position $2t-1$.
   - *Subcase 2b:* $j \notin \{a_1, \dots, a_r\}$ (hence $r < n - 1$). Take $\alpha' := (a_1, \dots, a_r, j) \in \mathcal{A}_n$. Then $\sigma'(x_{a_u}) \le \sigma(x_{a_u})$ for all $1 \le u \le r$, all constants at positions $2, 4, \dots, 2r$ equal $1$, and at position $2r + 1$ we have $\sigma'(x_j) < \sigma(x_1)$ strictly.

By Theorem 2.8 of `bal09` ($T_{\mathcal{G}}$ terminates iff $\mathcal{G}$ satisfies SCT), $\mathrm{Star}_n$ satisfies SCT. $\square$

*(Remark: $\rho_f$ also verifies $\min_\alpha$ directly under `bal09` Definition 2.16, because at every state $\sigma$, choosing $\alpha$ to realize $\min_\alpha \sigma(\vec v_\alpha)$ yields $\min_\beta \sigma'(\vec v_\beta) \le \sigma'(\vec v_{\alpha'}) < \sigma(\vec v_\alpha) = \rho_f(\sigma)$. Notice the even entries lie in $\{0, 1\}$, i.e. $B = 1$.)*

### Theorem 1 (Lower bound for $\mathrm{Star}_n$ in $V_f^B$ under VSO + DMO)

For every $n \ge 2$, every $B \in \mathbb{N}$, and every VSO ranking function $\rho_f^* : S_n \to V_f^B$ for $\mathrm{Star}_n$ descending under DMO,
$$|\rho_f^*(S_n)| \ge a(n) = \sum_{r=0}^{n-1} \frac{(n-1)!}{(n-1-r)!} = \lfloor e \cdot (n-1)! \rfloor = 2^{\Theta(n \log n)}.$$

*Proof.* We write an ordering $\pi$ of $\{x_1, \dots, x_n\}$ as a tuple $\pi = (p_1, \dots, p_n)$ listing $\{1, \dots, n\}$ in strictly increasing order of variable values: $s(x_{p_1}) < s(x_{p_2}) < \cdots < s(x_{p_n}) < s(x_0)$, and write $\pi[i] := p_{i+1}$ (0-indexed) and $\vec v_\pi := \rho_f^*(\pi) \in V_f^B$.

For $0 \le r \le n - 1$ and any sequence $\alpha = (a_1, \dots, a_r)$ of $r$ distinct elements of $\{2, \dots, n\}$, let
$$\Pi_\alpha := \{\pi : \pi[0] = a_1, \dots, \pi[r-1] = a_r\}, \qquad U_\alpha := \{2, \dots, n\} \setminus \{a_1, \dots, a_r\}, \qquad m := |U_\alpha| = n - 1 - r.$$

We prove the following **Induction Hypothesis $\mathrm{IH}(r)$** for all $0 \le r \le n - 1$:
- **(A)** For every $\alpha = (a_1, \dots, a_r)$, every $\pi \in \Pi_\alpha$, and every $1 \le t \le r$:
  - if $t \le n - 2$, then $v_\pi[2t-1] = \{x_{a_t}\}$;
  - if $t = n - 1$, then $v_\pi[2t-1] \in \{\{x_{a_t}\}, \{x_{a_t}, x_0\}\}$.
- **(B)** For every $\alpha = (a_1, \dots, a_r)$ with $r \le n - 2$, every $\pi_1, \pi_2 \in \Pi_\alpha$, and every $1 \le t \le r$, we have $c(\vec v_{\pi_1}, t) = c(\vec v_{\pi_2}, t)$.

**Base case ($r = 0$):** Both (A) and (B) are vacuous.

**Inductive step ($\mathrm{IH}(r) \implies \mathrm{IH}(r+1)$ for $0 \le r \le n - 2$):** Fix $\alpha = (a_1, \dots, a_r)$, so $U := U_\alpha$ has size $m = n - 1 - r \ge 1$. Notice that for every $1 \le t \le r$ we have $t \le r \le n - 2$, so by $\mathrm{IH}(r)$(A)–(B), all vectors $\vec v_\pi$ ($\pi \in \Pi_\alpha$) begin with the **exact same** prefix $\langle \{x_{a_1}\}, c_1, \dots, \{x_{a_r}\}, c_r \rangle$. Therefore, for any transition $G \models s \mapsto s'$ with $\mathrm{Order}(s) = \pi_1 \in \Pi_\alpha$, $\mathrm{Order}(s') = \pi_2 \in \Pi_\alpha$, and $s(x_{a_t}) = s'(x_{a_t})$ for all $1 \le t \le r$, the DMO strict decrease $s'(\vec v_{\pi_2}) <_{\mathrm{DMO}} s(\vec v_{\pi_1})$ must occur at position $2r + 1$ or later! In particular, writing $A(\pi) := \vec v_\pi[2r+1]$, we must have $s'(A(\pi_2)) \le_{\mathrm{DMO}} s(A(\pi_1))$ (hence $|A(\pi_2)| \le |A(\pi_1)|$). Note also that $A(\pi) \subseteq \{x_1, x_0\} \cup \{x_u : u \in U\}$ because $\{x_{a_1}, \dots, x_{a_r}\}$ already appear in earlier odd positions.

*Step 1 (Restrict $A(\pi)$ when $\pi[r] = 1$):* Take any $\pi' = (a_1, \dots, a_r, 1, u_1, \dots, u_m) \in \Pi_\alpha$ (where $\{u_1, \dots, u_m\} = U$). Define $s_0$ by $s_0(x_{a_t}) := 10t$ ($1 \le t \le r$), $s_0(x_1) := 10(r+1)$, $s_0(x_{u_\ell}) := 10(r + 1 + \ell)$ ($1 \le \ell \le m$), and $s_0(x_0) := 100n$. Apply $H_{u_m}^x, H_{u_{m-1}}^x, \dots, H_{u_1}^x$ in reverse order: at step $k = m - \ell + 1$ (applying $H_{u_\ell}^x$), define $s_k$ from $s_{k-1}$ by setting $s_k(x_{u_\ell}) := 50n + \ell$ and $s_k(x_0) := 100n - k$, leaving all other variables unchanged.
- Since $H_{u_\ell}^x$ has arcs $x_1 \stackrel{\Downarrow}{\to} x_1$, $x_{u_\ell} \stackrel{\Downarrow}{\to} x_1$, $x_0 \stackrel{\downarrow}{\to} x_0$, and identities on all remaining variables, and $s_{k-1}(x_{u_\ell}) > s_{k-1}(x_1)$, we have $H_{u_\ell}^x \models s_{k-1} \mapsto s_k$.
- At every step, $10(r+1) < 10(r+2) < \cdots < 10(r+\ell) < 50n + \ell < \cdots < 50n + m < 100n - k$, so all values are distinct, $x_0$ is maximal, and $\mathrm{Order}(s_k) = \pi'$.
- Moreover, $s_k(x_{a_t}) = s_0(x_{a_t})$ for all $1 \le t \le r$.

Therefore $s_m(A(\pi')) \le_{\mathrm{DMO}} s_0(A(\pi'))$. Suppose for contradiction that $x_u \in A(\pi')$ for some $u \in U$. Every variable in $\{x_1\} \cup U$ has $s_0$-value $\le 10n$, while in $s_m$ every variable in $\{x_0\} \cup U$ has value $> 50n$ and only $x_1$ has value $\le 10n$.
- If $x_1 \notin A(\pi')$, then $\min s_0(A(\pi')) \le 10n < 50n < \min s_m(A(\pi'))$, contradicting $s_m(A(\pi')) \le_{\mathrm{DMO}} s_0(A(\pi'))$.
- If $x_1 \in A(\pi')$, then the second-smallest element of $s_0(A(\pi'))$ is $\le 10n$ (since $x_u \in A(\pi')$), whereas every element of $A(\pi') \setminus \{x_1\}$ lies in $\{x_0\} \cup U$ and hence has $s_m$-value $> 50n$; thus the second-smallest element of $s_m(A(\pi'))$ is $> 50n > 10n$, again a contradiction.

Hence $A(\pi') \subseteq \{x_1, x_0\}$, i.e., $A(\pi') \in \{\{x_1\}, \{x_0\}, \{x_1, x_0\}\}$.

*Step 2 (Two-way transition for $\pi_b \in \Pi_\alpha$ with $\pi_b[r] = b_1 \in U$):* Write $\pi_b = (a_1, \dots, a_r, b_1) \cdot \beta \cdot (1) \cdot \gamma$ (where $\beta, \gamma$ partition $U \setminus \{b_1\}$ and $p := |\beta| + 1 \in \{1, \dots, m\}$), and let $\pi_p := (a_1, \dots, a_r, 1) \cdot \beta \cdot (b_1) \cdot \gamma \in \Pi_\alpha$.
1. **Forward ($\pi_p \xrightarrow{H_{b_1}^y} \pi_b$):** Set $s(x_{a_t}) := 10t$, assign the suffix $\pi_p[r..n-1]$ values $10(r+1), 10(r+2), \dots, 10n$, and set $s(x_0) := 100n$. Obtain $s'$ from $s$ by setting $s'(x_{b_1}) := 10(r+1) - 1$, $s'(x_1) := 10(r + 1 + p) + 1$, and $s'(x_0) := 300n$. Then $s'(x_{b_1}) < \min(s(x_1), s(x_{b_1}))$ (so $H_{b_1}^y \models s \mapsto s'$), all values are distinct, $x_0$ is maximal, $\mathrm{Order}(s) = \pi_p$, $\mathrm{Order}(s') = \pi_b$, and $s(x_{a_t}) = s'(x_{a_t})$ ($1 \le t \le r$). Hence $|A(\pi_b)| \le |A(\pi_p)|$ and $s'(A(\pi_b)) \le_{\mathrm{DMO}} s(A(\pi_p))$.
2. **Backward ($\pi_b \xrightarrow{H_{b_1}^x} \pi_p$):** Set $t(x_{a_i}) := 10i$ ($1 \le i \le r$), assign the suffix $\pi_b[r..n-1]$ values $10(r+1), 10(r+2), \dots, 10n$, and set $t(x_0) := 100n$. Obtain $t'$ from $t$ by setting $t'(x_1) := 10(r+1)$, $t'(x_{b_1}) := 10(r + 1 + p) + 1$, and $t'(x_0) := 100n - 1$. Then $t'(x_1) = t(x_{b_1}) < t(x_1)$ and $t'(x_0) < t(x_0)$ (so $H_{b_1}^x \models t \mapsto t'$), all values are distinct, $x_0$ is maximal, $\mathrm{Order}(t) = \pi_b$, $\mathrm{Order}(t') = \pi_p$, and $t(x_{a_i}) = t'(x_{a_i})$ ($1 \le i \le r$). Hence $|A(\pi_p)| \le |A(\pi_b)|$ and $t'(A(\pi_p)) \le_{\mathrm{DMO}} t(A(\pi_b))$.

Thus $|A(\pi_b)| = |A(\pi_p)|$. Analyze the three possibilities for $A(\pi_p)$ from Step 1:
- **Case $A(\pi_p) = \{x_0\}$:** Then $|A(\pi_b)| = 1$. Since $s'(x_0) = 300n > 100n = s(x_0)$, we cannot have $A(\pi_b) = \{x_0\}$, so $A(\pi_b) = \{x_w\}$ for some $w \in \{1\} \cup U$. Then $t(x_w) \le 10n < 100n - 1 = t'(x_0)$, contradicting $t'(A(\pi_p)) \le_{\mathrm{DMO}} t(A(\pi_b))$.
- **Case $A(\pi_p) = \{x_1\}$:** Then $|A(\pi_b)| = 1$, and $s'(A(\pi_b)) \le s(x_1) = 10(r+1)$. In $s'$, $x_{b_1}$ has value $10(r+1) - 1$, while every other variable in $\{x_1, x_0\} \cup U$ has value $\ge 10(r+2) > 10(r+1)$. Therefore $A(\pi_b) = \{x_{b_1}\}$.
- **Case $A(\pi_p) = \{x_1, x_0\}$:** Then $|A(\pi_b)| = 2$. From $s'(A(\pi_b)) \le_{\mathrm{DMO}} (10(r+1), 100n)$, the smallest element of $s'(A(\pi_b))$ is $\le 10(r+1)$, which uniquely forces $x_{b_1} \in A(\pi_b)$. From $t'(A(\pi_p)) = (10(r+1), 100n - 1) \le_{\mathrm{DMO}} t(A(\pi_b))$, the second-smallest element of $t(A(\pi_b))$ is $\ge 100n - 1$; since every variable in $\{x_1\} \cup U$ has $t$-value $\le 10n < 100n - 1$, this forces $x_0 \in A(\pi_b)$. Hence $A(\pi_b) = \{x_{b_1}, x_0\}$.

*Step 3 (Eliminate $\{x_1, x_0\}$ and $\{x_{b_1}, x_0\}$ whenever $r < n - 2$):* Suppose $r < n - 2$, so $m = |U| \ge 2$. We show $A(\pi_b) \ne \{x_{b_1}, x_0\}$ (and $A(\pi_p) \ne \{x_1, x_0\}$). Pick any $b_2 \in U \setminus \{b_1\}$.
- If $\beta$ is non-empty ($p \ge 2$), take $b_2 \in \beta$ (so $b_2$ appears strictly before $1$ in $\pi_b$). In state $t$ above, $t(x_{b_2}) < t(x_1)$. Define $t''$ from $t$ by setting $t''(x_{b_2}) := t(x_{b_2}) - 1$, $t''(x_1) := t(x_1) + 1$, and $t''(x_0) := 300n$. (Note: $t(x_{b_2}) - 1 > t(\text{predecessor})$ because values in $t$ are spaced by $10$, and $t(x_1) + 1 < t(\text{successor})$ for the same reason.) Then $H_{b_2}^y \models t \mapsto t''$, $\mathrm{Order}(t'') = \pi_b$, $t''(x_{a_t}) = t(x_{a_t})$ ($1 \le t \le r$), and $t''(x_{b_1}) = t(x_{b_1})$ while $t''(x_0) = 300n > 100n = t(x_0)$. Thus if $A(\pi_b) = \{x_{b_1}, x_0\}$, then $t''(A(\pi_b)) >_{\mathrm{DMO}} t(A(\pi_b))$, contradiction!
- If $\beta$ is empty ($p = 1$), then $\pi_p = (a_1, \dots, a_r, 1, b_1, b_2) \cdot \gamma'$ (letting $b_2$ be the first element of $\gamma$). Apply Step 2 to the pair $(\pi_p, \pi_q)$ where $\pi_q := (a_1, \dots, a_r, b_2, b_1, 1) \cdot \gamma'$ (with $b_2$ in place of $b_1$ and $\beta_{\mathrm{new}} = (b_1)$, which is non-empty!). If $A(\pi_p) = \{x_1, x_0\}$, then Step 2 forces $A(\pi_q) = \{x_{b_2}, x_0\}$, which is impossible by the previous bullet applied to $\pi_q$ (since $b_1 \in \beta_{\mathrm{new}}$ precedes $1$ in $\pi_q$).

Hence for all $r < n - 2$, $A(\pi_b) = \{x_{b_1}\}$ (and $A(\pi_p) = \{x_1\}$), while for $r = n - 2$, $A(\pi_b) \in \{\{x_{b_1}\}, \{x_{b_1}, x_0\}\}$. This proves **$\mathrm{IH}(r+1)$(A)**!

*Step 4 (Prove $\mathrm{IH}(r+1)$(B) when $r + 1 \le n - 2$):* Fix any $\alpha' = (a_1, \dots, a_{r+1})$ of length $r' := r + 1 \le n - 2$. By Step 3, for every $\pi \in \Pi_{\alpha'}$ and every $1 \le t \le r'$, we have $v_\pi[2t-1] = \{x_{a_t}\}$ (exact singletons!). Write $U' := U_{\alpha'} = \{2, \dots, n\} \setminus \{a_1, \dots, a_{r'}\}$ and $m' := |U'| = n - 1 - r' \ge 1$.

We show that for any two orderings $\sigma, \tau \in \Pi_{\alpha'}$ and any store $s$ with $\mathrm{Order}(s) = \sigma$, $s(x_{a_t}) = 10t$ ($1 \le t \le r'$), $s(x_v) \in [500n, 600n]$ for all $v \in \{1\} \cup U'$ (with consecutive values separated by at least $10$), and $s(x_0) = 10000n$, there is a finite sequence of $\mathrm{Star}_n$-transitions using only $\{H_u^x, H_u^y : u \in U'\}$ leading from $s$ to a store $s^*$ with $\mathrm{Order}(s^*) = \tau$, $s^*(x_{a_t}) = 10t$ ($1 \le t \le r'$), and $s^*(x_0) > \max_{v \ne x_0} s^*(x_v)$ (with all intermediate states in $\Pi_{\alpha'}$ having distinct values and maximal $x_0$):
1. If $\sigma[r'] \ne 1$, let $u := \sigma[r'] \in U'$. Apply $H_u^x$, setting $s'(x_1) := s(x_u)$, $s'(x_u) := \max_{v \in \{1\} \cup U'} s(x_v) + 10$, and $s'(x_0) := s(x_0) - 1$. Now $x_1$ occupies position $r'$, all values in $\{1\} \cup U'$ remain $\ge 500n$ with gaps $\ge 10$, and all $x_{a_t}$ are untouched.
2. Write the suffix $\tau[r'..n-1]$ as $(d_0, \dots, d_{j-1}, 1, d_j, \dots, d_{m'-1})$ where $\{d_0, \dots, d_{m'-1}\} = U'$. Apply $H_{d_0}^x, H_{d_1}^x, \dots, H_{d_{m'-1}}^x$ in order; at each step, set $s'(x_{d_k}) := \max_{v \in \{1\} \cup U'} s(x_v) + 10$ and $s'(x_0) := s(x_0) - 1$. This preserves $x_1$ at position $r'$ and produces the suffix $(1, d_0, d_1, \dots, d_{m'-1})$, with all values in $\{1\} \cup U'$ at least $500n$ and consecutive gaps $\ge 10$ (and $s(x_0) \ge 10000n - (m'+1) > \max_{v \ne x_0} s(x_v)$).
3. For $k = 0, 1, \dots, j - 1$, apply $H_{d_k}^y$ to shift $x_1$ one slot right past $x_{d_k}$: set $s'(x_{d_k}) := s(x_1) - 1$, $s'(x_1) := s(x_{d_k})$ if $k + 1 < m'$ else $s(x_{d_k}) + 1$, and $s'(x_0) := s(x_0) + 1$. Inductively at the start of step $k$, the suffix is $(d_0, \dots, d_{k-1}, 1, d_k, \dots, d_{m'-1})$ with $s(x_{d_0}) < \cdots < s(x_{d_{k-1}}) < s(x_1) - 1$ (for $k \ge 1$), $s(x_1) < s(x_{d_k}) < \cdots < s(x_{d_{m'-1}})$, and $s(x_1) \ge 500n$. Thus $s'(x_{d_k}) = s(x_1) - 1 < \min(s(x_1), s(x_{d_k}))$ (satisfying $H_{d_k}^y$), $s'(x_{d_k}) > s(x_{d_{k-1}})$ (if $k \ge 1$), and $s'(x_1) - 1 \ge s(x_{d_k}) - 1 \ge s(x_1) > s(x_1) - 1 = s'(x_{d_k})$ (specifically, when $k + 1 < m'$ we have $s'(x_1) = s(x_{d_k}) < s(x_{d_{k+1}})$; when $k + 1 = m'$, i.e. $j = m', k = m' - 1$, we have $s'(x_1) = s(x_{d_k}) + 1$, so $s'(x_1) - 1 = s(x_{d_k}) > s'(x_{d_k})$ and $s'(x_1) \le 610n + 1 < s'(x_0)$), preserving the invariant. After step $k = j - 1$, the suffix is $(d_0, \dots, d_{j-1}, 1, d_j, \dots, d_{m'-1}) = \tau[r'..n-1]$, all $x_{a_t}$ equal $10t$, all values are distinct, and $x_0$ is maximal.

Along any single transition $G \models s \mapsto s'$ inside $\Pi_{\alpha'}$ fixing $x_{a_1}, \dots, x_{a_{r'}}$, the constant vector $\vec c(\pi) := (c(\vec v_\pi, 1), \dots, c(\vec v_\pi, r')) \in \{0, \dots, B\}^{r'}$ satisfies $\vec c(\pi') \le_{\mathrm{lex}} \vec c(\pi)$. Because every ordered pair $(\pi_1, \pi_2) \in \Pi_{\alpha'}^2$ admits such a finite sequence of transitions from $\pi_1$ to $\pi_2$, transitivity of $\le_{\mathrm{lex}}$ yields both $\vec c(\pi_2) \le_{\mathrm{lex}} \vec c(\pi_1)$ and $\vec c(\pi_1) \le_{\mathrm{lex}} \vec c(\pi_2)$ (with no need to concatenate numeric stores). Hence $\vec c(\pi_1) = \vec c(\pi_2)$ for all $\pi_1, \pi_2 \in \Pi_{\alpha'}$. This completes the proof of $\mathrm{IH}(r+1)$.

**Conclusion of Theorem 1:** For each $\alpha = (a_1, \dots, a_r) \in \mathcal{A}_n$ ($0 \le r \le n - 1$), choose an ordering $\pi_\alpha \in \Pi_\alpha$ with $\pi_\alpha[r] = 1$ (e.g. append $1$ and the remaining leaves in increasing order). For any $\vec v = \langle v_1, \dots, v_{2\ell} \rangle \in V_f^B$, define $L(\vec v)$ to be the sequence $(v[1] \setminus \{x_0\}, v[3] \setminus \{x_0\}, \dots, v[2\min(\ell, n-1)-1] \setminus \{x_0\})$. Writing $\vec v_{\pi_\alpha} = \langle v_1, \dots, v_{2\ell} \rangle$:
- If $r \le n - 2$, then by $\mathrm{IH}(r)$(A) together with Step 3 (for $r < n - 2$, giving $v_{\pi_\alpha}[2r+1] = \{x_1\}$) or Step 2 (for $r = n - 2$, giving $v_{\pi_\alpha}[2r+1] \in \{\{x_1\}, \{x_1, x_0\}\}$), we have $\ell \ge r + 1$ and $L(\vec v_{\pi_\alpha})$ begins with $(\{x_{a_1}\}, \dots, \{x_{a_r}\}, \{x_1\})$.
- If $r = n - 1$, then by $\mathrm{IH}(n-1)$(A) we have $\ell \ge n - 1$ and $L(\vec v_{\pi_\alpha}) = (\{x_{a_1}\}, \dots, \{x_{a_{n-1}}\})$, which never contains $\{x_1\}$.

Thus $\alpha$ is uniquely determined by $\vec v_{\pi_\alpha}$ (as the elements strictly preceding $\{x_1\}$ in $L(\vec v_{\pi_\alpha})$, or all $n - 1$ entries if $\{x_1\}$ does not occur in $L(\vec v_{\pi_\alpha})$). Therefore the $a(n)$ vectors $\{\vec v_{\pi_\alpha} : \alpha \in \mathcal{A}_n\} \subseteq \rho_f^*(S_n)$ are pairwise distinct, proving $|\rho_f^*(S_n)| \ge a(n)$. $\square$

---

## 2. Theorem 2 — Fan-in Free $\mathrm{Star}_n^t$ under VSO + MO in $V_f^B$

For $n \ge 2$, let $\mathrm{Star}_n^t := \{H_j^{x,t}, H_j^{y,t} \mid 2 \le j \le n\}$ be the transpose of $\mathrm{Star}_n$:
$$\begin{aligned}
H_j^{x,t} &:= \{x_1 \stackrel{\Downarrow}{\to} x_1,\; x_1 \stackrel{\Downarrow}{\to} x_j\} \cup \{x_i \stackrel{\Downarrow}{\to} x_i \mid i \in \{2, \dots, n\} \setminus \{j\}\} \cup \{x_0 \stackrel{\downarrow}{\to} x_0\}, \\
H_j^{y,t} &:= \{x_j \stackrel{\downarrow}{\to} x_1,\; x_j \stackrel{\downarrow}{\to} x_j\} \cup \{x_i \stackrel{\Downarrow}{\to} x_i \mid i \in \{2, \dots, n\} \setminus \{j\}\}.
\end{aligned}$$
Every target variable has in-degree at most $1$ (so $\mathrm{Star}_n^t$ is **fan-in free**), and by Observation 3.7 of `bal09`, $\mathrm{Star}_n^t$ satisfies SCT because $\mathrm{Star}_n$ does.

### Theorem 2 (Tight $a(n)$ lower and upper bounds for $\mathrm{Star}_n^t$ under VSO + MO)

For every $n \ge 2$ and every $B \in \mathbb{N}$:
1. *(Lower bound)* Every VSO ranking function $\rho_f^* : S_n \to V_f^B$ for $\mathrm{Star}_n^t$ descending under MO (with $|A| < |B| \implies A < B$ as in `bal09` Definition 2.16) satisfies $|\rho_f^*(S_n)| \ge a(n) = \lfloor e \cdot (n-1)! \rfloor = 2^{\Theta(n \log n)}$.
2. *(Exact upper bound)* Setting $\vec w_\alpha := \langle \{x_{a_1}\}, 0, \dots, \{x_{a_r}\}, 0, \{x_1\}, 1, \{x_0\}, 1, (R_\alpha, 1 \text{ if } R_\alpha \ne \emptyset) \rangle \in V_f^1$ for each $\alpha = (a_1, \dots, a_r) \in \mathcal{A}_n$ (forming a normal set by the same first-differing-singleton argument as in Lemma 1.1), the function $\rho_f^t(\sigma) := \max_{\alpha \in \mathcal{A}_n} \sigma(\vec w_\alpha)$ is a ranking function for $\mathrm{Star}_n^t$ under SMO (hence under MO) of exact size $a(n)$.

*Proof of (2) (upper bound).* It suffices to show that for every transition $G \models \sigma \mapsto \sigma'$ ($G \in \mathrm{Star}_n^t$) and every $\beta = (b_1, \dots, b_s) \in \mathcal{A}_n$, there exists $\alpha \in \mathcal{A}_n$ such that $\sigma'(\vec w_\beta) <_{\mathrm{SMO}} \sigma(\vec w_\alpha)$ (hence $<_{\mathrm{MO}}$):
- **$G = H_j^{x,t}$** ($\sigma'(x_1) \le \sigma(x_1)$, $\sigma'(x_j) \le \sigma(x_1)$, $\sigma'(x_i) \le \sigma(x_i)$ for $i \notin \{0, 1, j\}$, $\sigma'(x_0) < \sigma(x_0)$):
  - If $j = b_t$ ($1 \le t \le s$), choose $\alpha := (b_1, \dots, b_{t-1})$: positions $1, \dots, 2t-2$ weakly drop, position $2t-1$ satisfies $\sigma'(x_j) \le \sigma(x_1)$, and position $2t$ drops strictly ($0 < 1$).
  - If $j \notin \{b_1, \dots, b_s\}$, choose $\alpha := \beta$: all entries up to position $2s+2$ weakly drop (constants match), and position $2s+3$ drops strictly ($\sigma'(x_0) < \sigma(x_0)$).
- **$G = H_j^{y,t}$** ($\sigma'(x_1) < \sigma(x_j)$, $\sigma'(x_j) < \sigma(x_j)$, $\sigma'(x_i) \le \sigma(x_i)$ for $i \notin \{0, 1, j\}$):
  - If $j = b_t$ ($1 \le t \le s$), choose $\alpha := \beta$: positions $1, \dots, 2t-2$ weakly drop, and position $2t-1$ drops strictly ($\sigma'(x_j) < \sigma(x_j)$).
  - If $j \notin \{b_1, \dots, b_s\}$ (so $s < n - 1$), choose $\alpha := (b_1, \dots, b_s, j)$: positions $1, \dots, 2s$ weakly drop, and position $2s+1$ drops strictly ($\sigma'(x_1) < \sigma(x_j)$). $\square$

*Proof of (1) (lower bound).* List $\{1, \dots, n\}$ in strictly **decreasing** order of value: $\pi = (p_1, \dots, p_n)$ means $s(x_0) > s(x_{p_1}) > \cdots > s(x_{p_n})$. Define $\Pi_\alpha, U_\alpha, m$ as in Theorem 1. We prove $\mathrm{IH}^t(r)$ for all $0 \le r \le n - 1$:
- **(A)** For every $\alpha = (a_1, \dots, a_r)$, every $\pi \in \Pi_\alpha$, and every $1 \le t \le r$, $v_\pi[2t-1] = \{x_{a_t}\}$ (exact singleton, no $x_0$ exception even at $t = n - 1$).
- **(B)** For every $\alpha = (a_1, \dots, a_r)$ with $r \le n - 2$, every $\pi_1, \pi_2 \in \Pi_\alpha$, and every $1 \le t \le r$, $c(\vec v_{\pi_1}, t) = c(\vec v_{\pi_2}, t)$.

Base case $r = 0$ is vacuous. For $\mathrm{IH}^t(r) \implies \mathrm{IH}^t(r+1)$ ($0 \le r \le n - 2$), fix $\alpha = (a_1, \dots, a_r)$, $U := U_\alpha$, $m = |U| \ge 1$, and write $A(\pi) := v_\pi[2r+1] \subseteq \{x_1, x_0\} \cup \{x_u : u \in U\}$.

1. *Two-way transition and excluding $x_0$:* For any $\pi_b = (a_1, \dots, a_r, b_1) \cdot \beta \cdot (1) \cdot \gamma \in \Pi_\alpha$ ($b_1 \in U$, $p := |\beta| + 1$) and $\pi_p = (a_1, \dots, a_r, 1) \cdot \beta \cdot (b_1) \cdot \gamma \in \Pi_\alpha$:
   - Forward $\pi_p \xrightarrow{H_{b_1}^{x,t}} \pi_b$: set $s(x_0) := 1000n$, $s(x_{a_t}) := 900n - 10t$, assign suffix $\pi_p[r..n-1]$ values $800n, 800n - 10, \dots, 800n - 10m$; set $s'(x_{b_1}) := 800n$, $s'(x_1) := 800n - 10p - 1$, $s'(x_0) := 1000n - 1$. Then $s'(x_1) < s(x_1)$, $s'(x_{b_1}) = s(x_1)$, $s'(x_0) < s(x_0)$, so $H_{b_1}^{x,t} \models s \mapsto s'$, $\mathrm{Order}(s) = \pi_p$, $\mathrm{Order}(s') = \pi_b$, giving $|A(\pi_b)| \le |A(\pi_p)|$ and $s'(A(\pi_b)) \le_{\mathrm{MO}} s(A(\pi_p))$.
   - Backward $\pi_b \xrightarrow{H_{b_1}^{y,t}} \pi_p$: set $t(x_0) := 1000n$, $t(x_{a_i}) := 900n - 10i$ ($1 \le i \le r$), assign suffix $\pi_b[r..n-1]$ values $800n, 800n - 10, \dots, 800n - 10m$; set $t'(x_1) := 800n - 1$, $t'(x_{b_1}) := 800n - 10p - 1$, $t'(x_0) := 2000n$. Then $t'(x_1) < t(x_{b_1})$, $t'(x_{b_1}) < t(x_{b_1})$, so $H_{b_1}^{y,t} \models t \mapsto t'$, $\mathrm{Order}(t) = \pi_b$, $\mathrm{Order}(t') = \pi_p$, giving $|A(\pi_p)| \le |A(\pi_b)|$ and $t'(A(\pi_p)) \le_{\mathrm{MO}} t(A(\pi_b))$.

   Thus $|A(\pi_b)| = |A(\pi_p)|$. Moreover, $x_0 \notin A(\pi_p)$ (else $\max t'(A(\pi_p)) = 2000n > 1000n \ge \max t(A(\pi_b))$, contradicting $t'(A(\pi_p)) \le_{\mathrm{MO}} t(A(\pi_b))$), and hence $x_0 \notin A(\pi_b)$ (else $\max s'(A(\pi_b)) = 1000n - 1 > 800n \ge \max s(A(\pi_p))$, contradicting $s'(A(\pi_b)) \le_{\mathrm{MO}} s(A(\pi_p))$).

2. *Forcing $A(\pi_p) = \{x_1\}$:* Write $\pi_p = (a_1, \dots, a_r, 1, u_1, \dots, u_m)$ (with $\{u_1, \dots, u_m\} = U$). Note that choosing any $b_1 \in U$ and putting $b_1$ in position $r$ produces a $\pi_b$ paired with $\pi_p$ by step 1, so $x_0 \notin A(\pi_p)$ and thus $A(\pi_p) \subseteq \{x_1\} \cup U$. Define $s_0$ with $s_0(x_0) := 1000n$, $s_0(x_{a_t}) := 900n - 10t$, $s_0(x_1) := 800n$, and $s_0(x_{u_\ell}) := 100n + 10(m + 1 - \ell)$ ($1 \le \ell \le m$). Apply $H_{u_1}^{x,t}, H_{u_2}^{x,t}, \dots, H_{u_m}^{x,t}$ in order, setting $s_\ell(x_{u_\ell}) := 800n - 10\ell$ and $s_\ell(x_0) := 1000n - \ell$. Every transition satisfies $H_{u_\ell}^{x,t}$ (since $800n - 10\ell < 800n = s_{\ell-1}(x_1)$), keeps $\mathrm{Order}(s_\ell) = \pi_p$, keeps $x_{a_t}$ fixed, and keeps $x_0$ maximal. In $s_0$, all $x_u$ ($u \in U$) are $< 200n$; in $s_m$, all $x_u$ ($u \in U$) are $> 700n$ and $x_1 = 800n$. Thus if any $x_u \in A(\pi_p)$, then either $x_1 \notin A(\pi_p)$ (giving $\max s_m(A(\pi_p)) > 700n > 200n > \max s_0(A(\pi_p))$) or $x_1 \in A(\pi_p)$ (giving second-largest of $s_m(A(\pi_p)) > 700n > 200n >$ second-largest of $s_0(A(\pi_p))$), contradicting $s_m(A(\pi_p)) \le_{\mathrm{MO}} s_0(A(\pi_p))$. Hence $A(\pi_p) = \{x_1\}$.

3. *Forcing $A(\pi_b) = \{x_{b_1}\}$:* From step 1, $|A(\pi_b)| = |A(\pi_p)| = 1$ and $x_0 \notin A(\pi_b)$, so $A(\pi_b) \subseteq \{x_1\} \cup U$. From $t'(A(\pi_p)) = t'(x_1) = 800n - 1 \le t(A(\pi_b))$, and noting that $x_{b_1}$ is the unique variable in $\{x_1\} \cup U$ with $t$-value $\ge 800n - 1$ (all others are $\le 800n - 10$), we obtain $A(\pi_b) = \{x_{b_1}\}$. This proves $\mathrm{IH}^t(r+1)$(A).

4. *Constancy of constants ($\mathrm{IH}^t(r+1)$(B) for $r' := r + 1 \le n - 2$):* Fix $\alpha' = (a_1, \dots, a_{r'})$, $U' = U_{\alpha'}$, $m' = |U'|$. For any $\sigma, \tau \in \Pi_{\alpha'}$, take a store $s$ with $s(x_0) = 1000n + 100m'$, $s(x_{a_t}) = 900n - 10t$, and $s(\sigma[r'..n-1])$ strictly decreasing in $[500n, 500n + 10m']$ with step $10$.
   - If $\sigma[r'] \ne 1$, apply $H_{\sigma[r']}^{y,t}$, setting $s'(x_1) := s(x_{\sigma[r']}) - 1$, $s'(x_{\sigma[r']}) := \min_{v \in \{1\} \cup U'} s(x_v) - 10$, and $s'(x_0) := s(x_0) + 1$.
   - Write $\tau[r'..n-1] = (d_0, \dots, d_{j-1}, 1, d_j, \dots, d_{m'-1})$. Apply $H_{d_0}^{x,t}, \dots, H_{d_{m'-1}}^{x,t}$ in order, setting $s'(x_{d_k}) := \min_{v \in \{1\} \cup U'} s(x_v) - 10$ and $s'(x_0) := s(x_0) - 1$, obtaining suffix $(1, d_0, \dots, d_{m'-1})$.
   - For $k = 0, \dots, j - 1$, apply $H_{d_k}^{x,t}$ swapping the values of $x_1$ and $x_{d_k}$ (since $s(x_1) > s(x_{d_k})$, both $x_1 \stackrel{\Downarrow}{\to} x_1$ and $x_1 \stackrel{\Downarrow}{\to} x_{d_k}$ hold!) and decrementing $x_0$ by $1$.

   Every intermediate store lies in $\Pi_{\alpha'}$, keeps $x_{a_t}$ fixed, keeps all values distinct (all values in $\{1\} \cup U'$ stay $> 100n$, and $x_0$ stays $> 900n$). Hence $\vec c(\tau) \le_{\mathrm{lex}} \vec c(\sigma)$ for all $\sigma, \tau \in \Pi_{\alpha'}$, so $\vec c$ is constant on $\Pi_{\alpha'}$.

For any $\vec v = \langle v_1, \dots, v_{2\ell} \rangle \in V_f^B$, define $L(\vec v) := (v[1], v[3], \dots, v[2\min(\ell, n-1)-1])$. Pick one $\pi_\alpha \in \Pi_\alpha$ with $\pi_\alpha[r] = 1$ for each $\alpha \in \mathcal{A}_n$ ($0 \le r \le n - 1$), and write $\vec v_{\pi_\alpha} = \langle v_1, \dots, v_{2\ell} \rangle$:
- If $r \le n - 2$, then by $\mathrm{IH}^t(r)$(A) and Step 2 (which gives $v_{\pi_\alpha}[2r+1] = \{x_1\}$), we have $\ell \ge r + 1$ and $L(\vec v_{\pi_\alpha})$ begins with $(\{x_{a_1}\}, \dots, \{x_{a_r}\}, \{x_1\})$.
- If $r = n - 1$, then by $\mathrm{IH}^t(n-1)$(A) we have $\ell \ge n - 1$ and $L(\vec v_{\pi_\alpha}) = (\{x_{a_1}\}, \dots, \{x_{a_{n-1}}\})$, which never contains $\{x_1\}$ (regardless of whether $\{x_0, x_1\}$ appear after position $2(n-1)$ as $\{x_0\}$ then $\{x_1\}$ or merged into $\{x_1, x_0\}$).

Thus $\alpha$ is uniquely recovered as the entries strictly preceding $\{x_1\}$ in $L(\vec v_{\pi_\alpha})$ (or all $n - 1$ entries if $\{x_1\}$ does not occur in $L(\vec v_{\pi_\alpha})$), proving $|\rho_f^*(S_n)| \ge a(n)$. $\square$

---

## 3. Theorem 3 — Repeated-Variable Multisets Collapse $\mathrm{Star}_n$ to $2^{n-1}$

Suppose we relax $V_f^B$ to allow **multisets of variables with repetition** in odd positions (while keeping DMO order on equal-cardinality multisets). Define for each subset $T \subseteq \{2, \dots, n\}$ the multiset
$$M_T := \{x_1\}^{n-1-|T|} \uplus \{x_i : i \in T\}$$
(cardinality $n - 1$), and define
$$\rho_{\mathrm{rep}}(\sigma) := \min_{T \subseteq \{2, \dots, n\}} \langle \sigma(M_T), \sigma(x_0) \rangle_{\mathrm{DMO}}.$$

**Theorem 3.** For every $n \ge 2$, $\rho_{\mathrm{rep}}$ uses exactly $2^{n-1}$ vectors and is a ranking function for $\mathrm{Star}_n$ under DMO.

*Proof.* For any store $\sigma$, minimizing $\langle \sigma(M_T), \sigma(x_0) \rangle_{\mathrm{DMO}}$ over $T \subseteq \{2, \dots, n\}$ independently picks $\min(\sigma(x_1), \sigma(x_j))$ for each coordinate $j \in \{2, \dots, n\}$, because replacing any element of a multiset by a smaller element strictly decreases its ascending sort lexicographically. Hence
$$\rho_{\mathrm{rep}}(\sigma) = \bigl\langle \operatorname{sort}_{\uparrow}\bigl(\min(\sigma(x_1), \sigma(x_2)), \dots, \min(\sigma(x_1), \sigma(x_n))\bigr),\; \sigma(x_0) \bigr\rangle.$$
Write $S(\sigma)$ for this $(n-1)$-element multiset of values. Let $G \models \sigma \mapsto \sigma'$.
1. **$G = H_j^x$:** Then $\sigma'(x_1) \le \min(\sigma(x_1), \sigma(x_j))$, $\sigma'(x_i) \le \sigma(x_i)$ for $i \in \{2, \dots, n\} \setminus \{j\}$, and $\sigma'(x_0) < \sigma(x_0)$. Therefore:
   - $\min(\sigma'(x_1), \sigma'(x_j)) \le \sigma'(x_1) \le \min(\sigma(x_1), \sigma(x_j))$;
   - for $i \in \{2, \dots, n\} \setminus \{j\}$, $\min(\sigma'(x_1), \sigma'(x_i)) \le \min(\sigma(x_1), \sigma(x_i))$.
   Hence $S(\sigma') \le_{\mathrm{SMO}} S(\sigma)$, so $S(\sigma') \le_{\mathrm{DMO}} S(\sigma)$, and since $\sigma'(x_0) < \sigma(x_0)$, $\rho_{\mathrm{rep}}(\sigma') < \rho_{\mathrm{rep}}(\sigma)$.
2. **$G = H_j^y$:** Then $\sigma'(x_j) < \min(\sigma(x_1), \sigma(x_j))$ and $\sigma'(x_i) \le \sigma(x_i)$ for $i \in \{2, \dots, n\} \setminus \{j\}$. Let $v := \min(\sigma(x_1), \sigma(x_j))$ and $v' := \min(\sigma'(x_1), \sigma'(x_j)) \le \sigma'(x_j) < v$. Consider any threshold $t < v$:
   - For $i = j$, we have $\min(\sigma(x_1), \sigma(x_j)) = v > t$ and $\min(\sigma'(x_1), \sigma'(x_j)) = v' < v$ (we compare $v'$ against $t$ next).
   - For every $i \in \{2, \dots, n\} \setminus \{j\}$, if $\min(\sigma(x_1), \sigma(x_i)) \le t < v \le \sigma(x_1)$, then we must have $\sigma(x_i) \le t$, hence $\min(\sigma'(x_1), \sigma'(x_i)) \le \sigma'(x_i) \le \sigma(x_i) \le t$!
   Now count elements strictly below $v'$ (or $\le t$ for any $t \in [v', v)$):
   - For every $t < v'$, every index $i \in \{2, \dots, n\}$ with $S_i(\sigma) \le t$ also satisfies $S_i(\sigma') \le t$ (for $i = j$, $S_j(\sigma) = v > v' > t$ is vacuous).
   - At $t = v' < v$, every index $i \in \{2, \dots, n\}$ with $S_i(\sigma) \le v'$ also satisfies $S_i(\sigma') \le v'$, **and in addition** $i = j$ satisfies $S_j(\sigma') = v' \le v'$ while $S_j(\sigma) = v > v'$!
   Thus in the ascending sorted lists of $S(\sigma)$ and $S(\sigma')$, let $d$ be the count of elements of $S(\sigma)$ that are $< v'$ and let $q$ be the count equal to $v'$. Then $S(\sigma')$ has at least $d$ elements $< v'$ and at least $d + q + 1$ elements $\le v'$. Therefore, at index $d + q + 1$ (1-indexed), the sorted entry of $S(\sigma')$ is $\le v'$ while the sorted entry of $S(\sigma)$ is $> v'$; and for every index $\ell \le d + q$, the sorted entry of $S(\sigma')$ is $\le$ that of $S(\sigma)$ (because for any value $t \le v'$, $|\{i : S_i(\sigma') \le t\}| \ge |\{i : S_i(\sigma) \le t\}|$). Consequently $S(\sigma') <_{\mathrm{DMO}} S(\sigma)$ strictly! $\square$

*(Remark: Thus on $\mathrm{Star}_n$, forbidding repeated variables forces $\lfloor e \cdot (n-1)! \rfloor$ vectors while allowing repeated variables needs only $2^{n-1}$ vectors.)*

---

## 4. Theorem 4 — Simultaneously Fan-in Free AND Fan-out Free Positive SCT Has Size $1$

Finally, we address the literal intersection reading of §8 Bullet 1 (every size-change graph has both in-degree $\le 1$ and out-degree $\le 1$).

**Theorem 4.** Let $\mathcal{G}$ be any positive SCT instance (with $m = |F| \ge 1$ flow points and $|\mathrm{Var}(f)| = n \ge 1$ variables per flow point, not necessarily strongly connected) in which every size-change graph is **both fan-in free and fan-out free**. Then $\mathcal{G}$ admits a **size-$1$** global ranking function:
- If $\mathcal{G}$ is strongly connected, there is a single vector $\vec v_f \in V_f^{\max(1, m-1)}$ for each $f \in F$ (no $\min$ or $\max$, length $\le 2n$, odd entries partitioning $\mathrm{Var}(f)$, even entries in $\{0, \dots, m - 1\}$; note $V_f^0 \subseteq V_f^1$ when $m = 1$) such that $G \models \sigma(\vec v_f) >_{\mathrm{SMO}} \sigma'(\vec v_g)$ for every $G : f \to g$ in $\mathcal{G}$ (hence also strictly decreasing under both DMO and MO).
- In general (non-strongly-connected CFG), decomposing the CFG into SCCs $C_0, \dots, C_{q-1}$ in reverse topological order and prepending the SCC index $i$ to $\vec v_f$ (as in `bal09` §4.4, p. 17) yields a size-$1$ ranking function.
- The construction runs in polynomial time $O\!\left(|\mathcal{G}| + n \cdot \bigl(|F| + \sum_{G \in \mathcal{G}} |G|\bigr)\right) \subseteq O(n |F| + n^2 |\mathcal{G}|)$ (since each fan-in/out-free graph has $|G| \le n$ arcs; the $|\mathcal{G}|$ term accounts for empty cross-SCC graphs $|G| = 0$ in non-strongly-connected CFGs).

*Proof.* We first prove the **Non-empty MTP Lemma** (generalizing `bal09` Lemma 3.4 to arbitrary positive fan-out free SCT instances): *Every strongly connected, fan-out free positive SCT instance $\mathcal{G}$ has $\mathrm{MTP}(\mathcal{G}) \ne \emptyset$.*
- Suppose for contradiction $\mathrm{MTP}(\mathcal{G}) = \emptyset$. Define $P_0 := \bigcup_{f \in F} \mathrm{Var}(f)$ and $P_{t+1} := \{x \in P_t : \text{if } x \in \mathrm{Var}(f),\; \forall G : f \to g \in \mathcal{G},\; \exists y \in P_t \text{ with } x \to y \in G\}$.
- Since $P_0 \supseteq P_1 \supseteq \cdots$ stabilizes at a thread preserver, $\bigcap_t P_t = \emptyset$. Assign each $x \in P_0$ its death rank $d(x) := \min\{t : x \notin P_{t+1}\}$. Then for every $x \in \mathrm{Var}(f)$, there is a graph $G_x : f \to g \in \mathcal{G}$ in which $x$ either has no outgoing arc or its **unique** outgoing arc (by fan-out freedom) leads to some $y \in \mathrm{Var}(g)$ with $d(y) < d(x)$.
- Pick any $f_0 \in F$ and list $\mathrm{Var}(f_0) = \{x_1, \dots, x_n\}$. Construct a finite multipath $M_1$ starting at $f_0$ in $n$ phases: in phase $i$, follow the unique surviving thread from $x_i$ (if it has not already terminated) by repeatedly taking $G_y$ at its current variable $y$; since $d(y) \in \mathbb{N}$ strictly decreases at each step, this thread terminates in at most $d(y) + 1$ steps. Append a finite CFG path $N_1$ back to $f_0$ (using strong connectivity). Then $C := M_1 N_1$ is a cycle with **no complete thread**, so $C^\omega$ is an infinite multipath with no infinite thread (hence no infinitely descending thread), contradicting positive SCT.

Now we prove Theorem 4 for strongly connected $\mathcal{G}$ by strong induction on $n \ge 1$ (allowing $k = n$ base termination):
1. By the lemma, $P := \mathrm{MTP}(\mathcal{G}) \ne \emptyset$. Write $P_f := P \cap \mathrm{Var}(f)$.
2. For every $G : f \to g$ in $\mathcal{G}$, thread preservation and fan-out freedom define a function $\phi_G : P_f \to P_g$ mapping each $x \in P_f$ to its unique outgoing neighbor in $P_g$. By fan-in freedom, $\phi_G$ is injective, so $|P_f| \le |P_g|$. By strong connectivity, $|P_f| = k$ is constant for all $f \in F$ (with $1 \le k \le n$). Hence each $\phi_G : P_f \to P_g$ is a **bijection**, and there are **zero cross-edges**: no arc leaves $P_f$ to $\mathrm{Var}(g) \setminus P_g$ (by fan-out freedom) and no arc enters $P_g$ from $\mathrm{Var}(f) \setminus P_f$ (by fan-in freedom).
3. Let $\mathcal{G}_P \subseteq \mathcal{G}$ be the subset of graphs in which **every** arc on $P_f \times P_g$ is non-strict ($\Downarrow$). For any $G : f \to g$ in $\mathcal{G} \setminus \mathcal{G}_P$, $\phi_G$ is a bijection with at least one strict arc, so $\sigma'(P_g) <_{\mathrm{SMO}} \sigma(P_f)$ strictly (hence also $<_{\mathrm{DMO}}$ and $<_{\mathrm{MO}}$). For any $G \in \mathcal{G}_P$, $\sigma'(P_g) \le_{\mathrm{SMO}} \sigma(P_f)$.
4. If $k = n$ (so $\mathrm{Var}(f) \setminus P_f = \emptyset$), then $\mathcal{G}_P$ must be a **DAG** (any cycle in $\mathcal{G}_P$ would yield an infinite multipath with only non-strict arcs, contradicting positive SCT). Ordering $F$ in reverse topological order of $\mathcal{G}_P$ gives indices $\mathrm{idx}(f) \in \{0, \dots, m - 1\}$ with $\mathrm{idx}(f) > \mathrm{idx}(g)$ for every $G : f \to g$ in $\mathcal{G}_P$. Setting $\vec v_f := \langle P_f, \mathrm{idx}(f) \rangle \in V_f^{m-1}$ strictly decreases under SMO on every $G \in \mathcal{G}$.
5. If $k < n$, decompose $(F, \mathcal{G}_P)$ into strongly connected components $C_0, \dots, C_{q-1}$ ($1 \le q \le m$) in reverse topological order, so every $G : f \to g$ in $\mathcal{G}_P$ with $f \in C_i$, $g \in C_j$ has $i \ge j$. For each $C_i$:
   - If $C_i$ contains no edges of $\mathcal{G}_P$ (a trivial 1-node SCC with no self-loop), set $\vec u_f := \langle \mathrm{Var}(f) \setminus P_f, 0 \rangle$ for its unique node $f$.
   - Otherwise, restrict the edges of $\mathcal{G}_P$ inside $C_i$ to $\mathrm{Var}(f) \setminus P_f$ (of size $n - k \ge 1$). This yields a strongly connected, fan-in free and fan-out free positive SCT instance: any infinite multipath in $C_i$ has an infinitely descending thread in $\mathcal{G}$; by step 2–3 there are no cross-edges between $P$ and $\mathcal{V} \setminus P$ and all arcs in $P$ along $\mathcal{G}_P$ are non-strict, so that thread lies entirely in $\mathcal{V} \setminus P$. By the induction hypothesis (with $|C_i| \le m$), $C_i$ has a size-$1$ ranking vector $\vec u_f$ on $\mathrm{Var}(f) \setminus P_f$ with even entries in $\{0, \dots, |C_i| - 1\} \subseteq \{0, \dots, m - 1\}$.
   Set $\vec v_f := \langle P_f, i \rangle \cdot \vec u_f \in V_f^{m-1}$ for each $f \in C_i$. For any $G : f \to g$ in $\mathcal{G}$:
   - if $G \notin \mathcal{G}_P$, then $\sigma'(P_g) <_{\mathrm{SMO}} \sigma(P_f)$ at position $1$;
   - if $G \in \mathcal{G}_P$ with $f \in C_i$, $g \in C_j$ and $i > j$, then $\sigma'(P_g) \le_{\mathrm{SMO}} \sigma(P_f)$ and $j < i$ at position $2$;
   - if $G \in \mathcal{G}_P$ with $f, g \in C_i$, then $\sigma'(P_g) \le_{\mathrm{SMO}} \sigma(P_f)$, $i = i$, and $\sigma'(\vec u_g) <_{\mathrm{SMO}} \sigma(\vec u_f)$ by the induction hypothesis.
6. Each recursive call on a non-trivial SCC has $\mathrm{MTP} \ne \emptyset$, forcing $|G| \ge 1$ for every internal graph $G$ (so the number of internal graphs is at most $\sum |G|$), removes at least one variable from every flow point in its SCC, and partitions $F$ into disjoint SCCs. Thus the recursion depth is at most $n$ and total work across all non-trivial SCCs at each level is $O\!\left(|F| + \sum_{G \in \mathcal{G}} |G|\right)$ (linear-time MTP + Kosaraju/Tarjan SCC), while trivial 1-node SCCs take $O(n)$ each and the initial SCC decomposition on a non-strongly-connected CFG scans all edges in $O(|F| + |\mathcal{G}|)$ time (handling empty cross-SCC graphs with $|G| = 0$). This yields $O\!\left(|\mathcal{G}| + n \cdot \bigl(|F| + \sum_{G \in \mathcal{G}} |G|\bigr)\right) \subseteq O(n |F| + n^2 |\mathcal{G}|)$ total time. $\square$

---

## 5. Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/ben-amram-lee-lmcs2009-sct-ranking-multiset/verify.py
```

`verify.py` is zero-float, pure-integer, and AST-self-audited (imports only `ast` and `sys`; forbids floats, complex numbers, division, floor-division, modulo, exponentiation, bitwise, and shift ops). It independently verifies:
1. Exact values and recurrence for $a(n)$ ($a(2)=2, a(3)=5, a(4)=16, a(5)=65 > 2^6 > 2^5, a(6)=326 > 2^7$, plus $a(n) = 1 + (n-1)a(n-1) > (n-1)!$ for $n = 3..12$);
2. Fan-out freedom of $\mathrm{Star}_n$ and fan-in freedom of $\mathrm{Star}_n^t$ ($n = 2..6$), and SCT via idempotent composition closure ($n = 2, 3, 4$);
3. Witness transitions in Theorems 1 and 2 (`s_0 -> s_m`, forward/backward two-way transitions for all $p \in \{1..m\}$, $r < n - 2$ exclusion of $\{x_0, x_1\}$ and $\{x_0, x_{b_1}\}$, for $n = 2..6$, checking all prefixes $\alpha$ for $n \le 4$ and `prefixes[:3]` for $n = 5, 6$, fixing $b_1 = u_{\mathrm{list}}[0]$, sufficient by leaf symmetry);
4. Strong connectivity of $\Pi_\alpha$ via BFS over all permutations ($m = 1..4$), and concrete integer-store realizability of the constructive paths for both $\mathrm{Star}_{m+1}$ and $\mathrm{Star}_{m+1}^t$ (all starting permutations for $m \le 3$, `perms[:10]` for $m = 4$, toward the two targets `p0` and `tuple(reversed(elems))`);
5. Exact matching size-$a(n)$ upper bounds of Lemma 1.1 (DMO) and Theorem 2(2) (MO) on all worst-case transitions over bounded integer grids (`bound = 4, 3, 2` for $n = 2, 3, 4$), and the $2^{n-1}$ repeated-variable DMO upper bound of Theorem 3 on all worst-case transitions over bounded grids (`bound = 4, 3, 3` for $n = 2, 3, 4$, also checking equality with the direct sorted-min formula);
6. Theorem 4's size-$1$ MTP+SCC algorithm exhaustively on all $29$ single-flow-point 2-graph positive SCT pairs over $n = 2$ variables, $4$ strongly connected multi-flow-point test cases ($m = 2, 3$, $n = 2, 3$), and $1$ non-SCC multi-flow-point case ($m = 2, n = 2$) with parallel empty cross-SCC edges, checking direct structural SMO bijection descent (which implies strict SMO, DMO, and MO decrease on all stores).

---

## 6. Scope and Non-Claims

- Theorems 1 and 2 are proved within Ben-Amram and Lee's formal VSO + $V_f^B$ (non-repeating subset partitions) framework under cardinality-first DMO (fan-out free) and cardinality-first MO (fan-in free), per `bal09` Definitions 2.16, 4.1, and 6.2.
- The following remain outside the proved theorems:
  1. repeated-variable multisets for *general* fan-out free SCT (Theorem 3 settles $\mathrm{Star}_n$ only);
  2. cross-pairings such as fan-out free under MO or fan-in free under DMO;
  3. non-cardinality-first Dershowitz–Manna multiset order;
  4. non-VSO / free-form ranking representations (`bal09` §6.5);
  5. §8 Bullet 2 (credited to Ben-Amram, *LMCS* **6**(3:2), 2010, `arXiv:1005.0253`) and §8 Bullet 3 (algorithmic construction speed-up).
- Verification status: written proof accompanied by finite-instance exact pure-integer checks (`verify.py`); not formalized in Lean 4 and not externally peer-reviewed.
