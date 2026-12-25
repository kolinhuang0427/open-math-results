# Super-Polynomial Memory Lower Bound for Shortest Adaptive Homing Test Cases

- Problem statement and source metadata: [TARGET.md](TARGET.md)
- Exact pure-integer verification script: [verify.py](verify.py)

Source reference: Natalia Kushik and Nina Yevtushenko, *Adaptive Homing is in P*, *EPTCS* 180 (2015), pp. 73–78, `doi:10.4204/EPTCS.180.5` (`arXiv:1504.02444v1`). The refuted presumption appears in Section 4 (p. 77 / PDF p. 5).

---

## Theorem

For every integer $k \ge 1$, there exists a complete, observable, reduced, adaptively homing (and in fact preset-homing) nondeterministic finite state machine $\mathbf{S}_k = (S_k, I, O, h_{S_k})$ with
$$|S_k| = n_k = \frac{5k^2 + 3k}{2} + 1, \qquad |I| = 4, \qquad |O| = 2,$$
such that:
1. The minimum length (height) of a homing test case for $S_k$ is **exactly $2k$**.
2. **Every** homing test case $\mathbf{P} = (P, I, O, h_P, p_0)$ for $S_k$ of height $2k$ has $|P| \ge 2^k$ states and $|h_P| \ge 2^{k+1}$ transitions.

Since $2^k = 2^{\Omega(\sqrt{n_k})}$ exceeds every polynomial in $n_k$ for sufficiently large $k$, even over constant input and output alphabets ($|I| = 4$, $|O| = 2$), a shortest (minimum-height) homing test case does not in general admit polynomial storage size in $|S_k|$.

---

## 1. Construction of $\mathbf{S}_k$

Fix an integer $k \ge 1$. Let $I = \{0, 1, g, c\}$ and $O = \{0, 1\}$. The state set $S_k$ is the disjoint union of four groups:
- **Countdown states:** $z_r$ for $0 \le r \le k$ ($k + 1$ states).
- **Phase-1 chain states:** $p_{j, t}$ for $1 \le j \le k$ and $0 \le t \le j - 1$ ($\frac{k(k+1)}{2}$ states).
- **Phase-1 buffer states:** $\mathrm{pre}_{b, j, r}$ for $b \in \{0, 1\}$, $1 \le j \le k$, and $1 \le r \le k - j$ ($k(k - 1)$ states).
- **Phase-2 chain states:** $\mathrm{uv}_{b, j, r}$ for $b \in \{0, 1\}$, $1 \le j \le k$, and $0 \le r \le j - 1$ ($k(k + 1)$ states).

For notational convenience, write $\mathrm{pre}_{b, j, 0} := \mathrm{uv}_{b, j, 0}$. The total number of states is
$$n_k = (k + 1) + \frac{k(k + 1)}{2} + k(k - 1) + k(k + 1) = \frac{5k^2 + 3k}{2} + 1.$$

Define a potential function $\phi : S_k \to \{0, 1, \dots, 2k\}$ by:
$$\phi(z_r) = r, \qquad \phi(\mathrm{uv}_{b, j, r}) = k - r, \qquad \phi(\mathrm{pre}_{b, j, r}) = k + r, \qquad \phi(p_{j, t}) = 2k - t.$$
Note that $z_0$ is the unique state with $\phi(s) = 0$. Fix an ordering $s_0, s_1, \dots, s_{n_k - 1}$ of $S_k$ in **non-decreasing order of $\phi$** (so $s_0 = z_0$ and $\phi(s_m) \le \phi(s_{m+1})$ for all $0 \le m < n_k - 1$).

The transition relation $h_{S_k} \subseteq S_k \times I \times O \times S_k$ is defined as follows. For every output $o \in \{0, 1\}$:
1. **On input $i = g$:**
   - $p_{j, t} \xrightarrow{g/o} p_{j, t+1}$ for $0 \le t < j - 1$;
   - $p_{j, j-1} \xrightarrow{g/o} \mathrm{pre}_{o, j, k-j}$ (note the next state records the output bit $o$!);
   - $\mathrm{pre}_{b, j, r} \xrightarrow{g/o} \mathrm{pre}_{b, j, r-1}$ for $1 \le r \le k - j$;
   - $\mathrm{uv}_{b, j, r} \xrightarrow{g/o} z_k$ for $0 \le r \le j - 1$;
   - $z_r \xrightarrow{g/o} z_r$ for $0 \le r \le k$.
2. **On input $i \in \{0, 1\}$:**
   - $p_{j, t} \xrightarrow{i/o} p_{j, t}$ for $0 \le t \le j - 1$;
   - $\mathrm{pre}_{b, j, r} \xrightarrow{i/o} \mathrm{pre}_{b, j, r}$ for $1 \le r \le k - j$;
   - $\mathrm{uv}_{b, j, r} \xrightarrow{i/o} \mathrm{uv}_{b, j, r+1}$ for $0 \le r < j - 1$;
   - $\mathrm{uv}_{b, j, j-1} \xrightarrow{i/o} z_{k-j}$ if $i = b$, and $\mathrm{uv}_{b, j, j-1} \xrightarrow{i/o} z_{k-j+1}$ if $i \ne b$;
   - $z_r \xrightarrow{i/o} z_{\max(0, r-1)}$ for $0 \le r \le k$.
3. **On input $i = c$:**
   - $s_m \xrightarrow{c/0} s_m$ for all $0 \le m \le n_k - 1$;
   - $s_m \xrightarrow{c/1} s_{m+1}$ for all $0 \le m < n_k - 1$ (and $s_{n_k - 1}$ has no $(c, 1)$-transition).

---

## 2. Basic Properties of $\mathbf{S}_k$

**Completeness and observability.** Every state $s \in S_k$ has exactly one outgoing transition for each $(i, o) \in \{0, 1, g\} \times \{0, 1\}$, exactly one transition for $(c, 0)$, and at most one transition for $(c, 1)$. Hence $\mathbf{S}_k$ is complete (every $(s, i)$ has at least one transition) and observable (every $(s, i, o)$ has at most one successor). In addition, every $(s, i, 0)$ is defined for all $s \in S_k$ and all $i \in I$, and $z_0 \xrightarrow{i/0} z_0$ for all $i \in I$.

**Reducedness.** For each state $s_m$ ($0 \le m \le n_k - 1$), the transitions on $(c, 1)$ form a single directed path $s_0 \to s_1 \to \dots \to s_{n_k - 1}$ with no $(c, 1)$-transition leaving $s_{n_k - 1}$. Thus the maximum length $t$ such that the trace $(c, 1)^t$ is defined at $s_m$ is exactly $n_k - 1 - m$. Therefore no two distinct states of $\mathbf{S}_k$ have the same set of input/output traces, so $\mathbf{S}_k$ is reduced.

**Lemma 1 (1-Lipschitz potential bound).** For every transition $(s, i, o, s') \in h_{S_k}$, we have
$$\phi(s') \ge \phi(s) - 1.$$

*Proof.* Check each case:
- $i = g$: $p_{j, t}$ ($t < j-1$) drops from $2k - t$ to $2k - t - 1$; $p_{j, j-1}$ drops from $2k - j + 1$ to $\phi(\mathrm{pre}_{o, j, k-j}) = k + (k - j) = 2k - j$; $\mathrm{pre}_{b, j, r}$ drops from $k + r$ to $k + r - 1$; $\mathrm{uv}_{b, j, r}$ goes from $k - r \le k$ to $\phi(z_k) = k$; $z_r$ stays at $r$.
- $i \in \{0, 1\}$: $p_{j, t}$ and $\mathrm{pre}_{b, j, r}$ stay fixed; $\mathrm{uv}_{b, j, r}$ ($r < j-1$) drops from $k - r$ to $k - r - 1$; $\mathrm{uv}_{b, j, j-1}$ drops from $k - j + 1$ to either $k - j$ (if $i = b$) or $k - j + 1$ (if $i \ne b$); $z_r$ drops from $r$ to $\max(0, r - 1)$.
- $i = c$: $(c, 0)$ leaves $\phi$ unchanged, and $(c, 1)$ maps $s_m$ to $s_{m+1}$, satisfying $\phi(s_{m+1}) \ge \phi(s_m)$ by the non-decreasing ordering of $S_k$. $\square$

For any subset $T \subseteq S_k$ and any trace $\gamma$, let $\delta(T, \gamma)$ denote the $\gamma$-successor of $T$ (the set of states reachable from $T$ along $\gamma$).

**Corollary 2 (Height lower bound).** Let $T \subseteq S_k$ contain $z_0$, and let $\mathbf{Q}$ be any homing test case for $T$ of height $h$. Then $h \ge \max_{s \in T} \phi(s)$.

*Proof.* Starting from the initial state of $\mathbf{Q}$, repeatedly follow the outgoing transition labeled by output $0$ until reaching a deadlock state (possible since $\mathbf{Q}$ is single-input, output-complete, and acyclic). Let $\gamma = (i_1, 0)(i_2, 0)\cdots(i_\ell, 0)$ be the resulting trace, with $\ell \le h$. Because $z_0 \xrightarrow{i/0} z_0$ for all $i \in I$, we have $z_0 \in \delta(T, \gamma)$. Since $\mathbf{Q}$ is homing for $T$, $\delta(T, \gamma)$ must be a singleton, hence $\delta(T, \gamma) = \{z_0\}$. Now let $s \in T$ be arbitrary. Because $(s', i, 0)$ is defined for every $s' \in S_k$ and every $i \in I$, following $\gamma$ from $s$ produces a state $s^* \in \delta(T, \gamma) = \{z_0\}$, so $s^* = z_0$. Applying Lemma 1 $\ell$ times yields $0 = \phi(z_0) = \phi(s^*) \ge \phi(s) - \ell$, so $h \ge \ell \ge \phi(s)$. $\square$

---

## 3. Existence of a Height-$2k$ Homing Test Case $\mathbf{P}_k$ (and Preset Homing)

Define the test case $\mathbf{P}_k$ over $(I, O)$ as follows:
- **Phase 1 (depths $0$ to $k - 1$):** A complete binary tree of $2^k - 1$ states indexed by binary words $w \in \{0, 1\}^{<k}$ (initial state $p_0 = \varepsilon$). Each state $w$ applies input $g$ and has transitions $(w, g, o, wo)$ for $o \in \{0, 1\}$.
- **Phase 2 (depths $k$ to $2k - 1$):** For each $y = (y_1, \dots, y_k) \in \{0, 1\}^k$, attach a chain of $k$ states $(y, 0), (y, 1), \dots, (y, k - 1)$, identifying $(y, 0)$ with the leaf $y$ of the binary tree and identifying $(y, k)$ with a single shared deadlock state $d_\star$. Each state $(y, r)$ ($0 \le r < k$) applies input $y_{r+1} \in \{0, 1\}$ and has transitions $((y, r), y_{r+1}, o, (y, r + 1))$ for $o \in \{0, 1\}$.

Clearly $\mathbf{P}_k$ is initially connected, single-input, output-complete, observable, and acyclic, and every trace from $p_0$ to the unique deadlock state $d_\star$ has length exactly $2k$ (hence $\mathbf{P}_k$ has height $2k$).

Every root-to-deadlock trace of $\mathbf{P}_k$ has the form $\gamma = (g, y_1)\cdots(g, y_k)(y_1, o_1)\cdots(y_k, o_k)$ for some $y, o \in \{0, 1\}^k$. We compute $\delta(S_k, (g, y_1)\cdots(g, y_k))$:
- Each $z_r$ ($0 \le r \le k$) remains at $z_r$.
- Each $\mathrm{uv}_{b, j, r}$ moves to $z_k$ on step $1$ and remains at $z_k$.
- Each $\mathrm{pre}_{b, j, r}$ ($1 \le r \le k - j$) reaches $\mathrm{uv}_{b, j, 0}$ at step $r \le k - j < k$, then moves to $z_k$ at step $r + 1 \le k$ and remains at $z_k$.
- Each $p_{j, t}$ with $1 \le t \le j - 1$ reaches $\mathrm{pre}_{*, j, k-j}$ at step $j - t$, reaches $\mathrm{uv}_{*, j, 0}$ at step $(j - t) + (k - j) = k - t \le k - 1$, then moves to $z_k$ at step $k - t + 1 \le k$ and remains at $z_k$.
- Each $p_{j, 0}$ ($1 \le j \le k$) reaches $p_{j, j-1}$ at step $j - 1$, transitions on $(g, y_j)$ to $\mathrm{pre}_{y_j, j, k-j}$ at step $j$, and takes $k - j$ further $g$-steps to arrive at $\mathrm{uv}_{y_j, j, 0}$ at step $k$.

Therefore,
$$A_y := \delta\bigl(S_k, (g, y_1)\cdots(g, y_k)\bigr) = \{z_0, z_1, \dots, z_k\} \cup \{\mathrm{uv}_{y_j, j, 0} : 1 \le j \le k\}.$$
Now follow $(y_1, o_1)\cdots(y_k, o_k)$ from $A_y$:
- Each $z_r$ ($0 \le r \le k$) decreases its index by $1$ per step (clamped at $0$), landing at $z_0$ after $k$ steps.
- Each $\mathrm{uv}_{y_j, j, 0}$ ($1 \le j \le k$) takes $j - 1$ steps to $\mathrm{uv}_{y_j, j, j-1}$, sees input $y_j$ at step $j$ (matching its subscript $b = y_j$) and transitions to $z_{k-j}$, and in the remaining $k - j$ steps drops to $z_0$.

Thus $\delta(S_k, \gamma) = \{z_0\}$ for every root-to-deadlock trace $\gamma$ of $\mathbf{P}_k$. Therefore $\mathbf{P}_k$ is a homing test case for $S_k$ of height $2k$, and in particular $\mathbf{S}_k$ is adaptively homing. (Note also that the preset input word $g^k 0^{k+1}$ sends every state of $A_y$ to $\{z_0, z_1\}$ after $0^k$ and then to $\{z_0\}$ after one more $0$, so $\mathbf{S}_k$ is even preset-homing of length $2k + 1$.)

Since $p_{1, 0}, z_0 \in S_k$ and $\phi(p_{1, 0}) = 2k$, Corollary 2 implies that **every** homing test case for $S_k$ has height at least $2k$. Hence the minimum height of a homing test case for $S_k$ is **exactly $2k$**.

---

## 4. Every Height-$2k$ Homing Test Case Has at Least $2^k$ States

Let $\mathbf{P} = (P, I, O, h_P, p_0)$ be **any** homing test case for $S_k$ of height $2k$.

**Step 4.1 (Forced Phase 1).** We prove by induction on $t \in \{0, 1, \dots, k\}$ that for every word $y = (y_1, \dots, y_t) \in \{0, 1\}^t$, the trace $\gamma_y = (g, y_1)\cdots(g, y_t)$ is a valid trace of $\mathbf{P}$ from $p_0$ to a state $q_y \in P$, and its successor set $A_y = \delta(S_k, \gamma_y)$ contains $z_0$ and the states
$$s_j(y) = \begin{cases} p_{j, t} & \text{if } t < j, \\ \mathrm{pre}_{y_j, j, k - t} & \text{if } j \le t < k, \\ \mathrm{uv}_{y_j, j, 0} & \text{if } t = k, \end{cases} \qquad (1 \le j \le k).$$
Note that $\phi(s_j(y)) = 2k - t$ for all $1 \le j \le k$.

- *Base case ($t = 0$):* $\gamma_\varepsilon = \varepsilon$, $q_\varepsilon = p_0$, and $A_\varepsilon = S_k$ contains $z_0$ and $p_{j, 0}$ for all $1 \le j \le k$.
- *Inductive step ($t \to t + 1$, with $0 \le t \le k - 1$):* Fix $y \in \{0, 1\}^t$. Because $q_y$ is reachable from $p_0$ in $t$ steps and $\mathbf{P}$ is acyclic of height $2k$, the sub-test-case of $\mathbf{P}$ rooted at $q_y$ homes $A_y$ and has height at most $2k - t$. Since $z_0, s_1(y) \in A_y$ with $\phi(z_0) = 0 < k + 1 \le 2k - t = \phi(s_1(y))$, the set $A_y$ has size at least $2$, so $q_y$ is not a deadlock state. Because $\mathbf{P}$ is single-input and output-complete, $q_y$ applies a unique input $i \in \{0, 1, g, c\}$ and has transitions on both outputs $0$ and $1$.

  Suppose for contradiction that $i \in \{0, 1, c\}$. Let $q'$ be the $(i, 0)$-successor of $q_y$ in $\mathbf{P}$. The sub-test-case rooted at $q'$ has height at most $2k - t - 1$ and must home $\delta(A_y, (i, 0))$. However, $z_0 \xrightarrow{i/0} z_0$, and since $t < k$, $s_1(y)$ is either of the form $p_{1, t}$ or $\mathrm{pre}_{y_1, 1, k-t}$, both of which self-loop on $(i, 0)$ for every $i \in \{0, 1, c\}$. Hence $z_0, s_1(y) \in \delta(A_y, (i, 0))$. By Corollary 2, any homing test case for $\delta(A_y, (i, 0))$ has height at least $\phi(s_1(y)) = 2k - t > 2k - t - 1$, a contradiction.

  Therefore $i = g$. For each output $o \in \{0, 1\}$, let $q_{yo}$ be the $(g, o)$-successor of $q_y$ in $\mathbf{P}$. Then $z_0 \in A_{yo}$ (as $z_0 \xrightarrow{g/o} z_0$), and for each $1 \le j \le k$:
  - if $t + 1 < j$, then $s_j(y) = p_{j, t} \xrightarrow{g/o} p_{j, t+1} = s_j(yo)$;
  - if $t + 1 = j$, then $s_j(y) = p_{j, j-1} \xrightarrow{g/o} \mathrm{pre}_{o, j, k-j} = s_j(yo)$ (since $(yo)_j = o$, and $\mathrm{pre}_{o, k, 0} = \mathrm{uv}_{o, k, 0}$ when $t + 1 = k$);
  - if $j \le t < k$, then $s_j(y) = \mathrm{pre}_{y_j, j, k-t} \xrightarrow{g/o} \mathrm{pre}_{y_j, j, k-t-1} = s_j(yo)$ (since $(yo)_j = y_j$, and $\mathrm{pre}_{y_j, j, 0} = \mathrm{uv}_{y_j, j, 0}$ when $t + 1 = k$).

  This completes the induction.

**Step 4.2 (Pairwise distinctness of the $2^k$ states $q_y$).** Suppose for contradiction that $q_y = q_{y'}$ for two distinct words $y, y' \in \{0, 1\}^k$. Choose $j \in \{1, \dots, k\}$ such that $y_j \ne y'_j$.

Since $q_y$ is reachable from $p_0$ in $k$ steps and $\mathbf{P}$ is acyclic of height $2k$, the sub-test-case rooted at $q_y$ has height at most $k$. Starting at $q_y$ and following output $0$ at every step yields a trace $\gamma = (i_1, 0)(i_2, 0)\cdots(i_\ell, 0)$ ending at a deadlock state, with $0 \le \ell \le k$, that must map both $A_y$ and $A_{y'}$ to singletons. Since $z_0 \in A_y \cap A_{y'}$ and $z_0 \xrightarrow{i/0} z_0$ for all $i \in I$, both $\delta(A_y, \gamma)$ and $\delta(A_{y'}, \gamma)$ must equal $\{z_0\}$. Consequently, setting
$$B_0 = \{\mathrm{uv}_{0, j, 0}, \mathrm{uv}_{1, j, 0}\} \subseteq A_y \cup A_{y'},$$
we must have $\delta(B_0, \gamma) \subseteq \{z_0\}$.

For $0 \le m \le \ell$, let $T_m = \delta(B_0, (i_1, 0)\cdots(i_m, 0))$. Because every $(s, i, 0)$ transition is defined, $T_m$ is nonempty, and by Lemma 1 applied $\ell - m$ times to any state $s \in T_m$, we must have $\phi(s) - (\ell - m) \le \phi(z_0) = 0$, hence
$$\max_{s \in T_m} \phi(s) \le \ell - m \le k - m \qquad \text{for all } 0 \le m \le \ell. \tag{$*$}$$
We show by induction on $m$ that for every $m \in \{1, \dots, \min(\ell, j)\}$, we have $i_m \in \{0, 1\}$, and for $m \le j - 1$, $T_m = \{\mathrm{uv}_{0, j, m}, \mathrm{uv}_{1, j, m}\}$. Indeed, assume $T_{m-1} = \{\mathrm{uv}_{0, j, m-1}, \mathrm{uv}_{1, j, m-1}\}$ (true for $m = 1$):
- If $i_m = c$, then $T_m = T_{m-1}$, so $\max_{s \in T_m} \phi(s) = k - m + 1 > k - m$, contradicting ($*$).
- If $i_m = g$, then $T_m = \{z_k\}$, so $\max_{s \in T_m} \phi(s) = k > k - m$ (as $m \ge 1$), contradicting ($*$).

Thus $i_m \in \{0, 1\}$. If $m \le j - 1$, then $T_m = \{\mathrm{uv}_{0, j, m}, \mathrm{uv}_{1, j, m}\}$, continuing the induction. Moreover, $\ell \ge j$, because if $\ell \le j - 1$ then $T_\ell = \{\mathrm{uv}_{0, j, \ell}, \mathrm{uv}_{1, j, \ell}\}$ would have $\max \phi = k - \ell \ge 1 > 0$, contradicting ($*$). Finally, at $m = j$, we have $T_{j-1} = \{\mathrm{uv}_{0, j, j-1}, \mathrm{uv}_{1, j, j-1}\}$ and $i_j \in \{0, 1\}$. Letting $b = 1 - i_j \in \{0, 1\}$, the state $\mathrm{uv}_{b, j, j-1} \in T_{j-1}$ transitions on $(i_j, 0)$ to $z_{k-j+1} \in T_j$, so $\max_{s \in T_j} \phi(s) \ge k - j + 1 > k - j$, contradicting ($*$).

Therefore $q_y \ne q_{y'}$ for all distinct $y, y' \in \{0, 1\}^k$. Since these $2^k$ states are pairwise distinct and each is non-deadlock (as $A_y$ contains $z_0$ and $\mathrm{uv}_{y_1, 1, 0}$, which are distinct) with $|O| = 2$ outgoing transitions, we conclude that $|P| \ge 2^k$ and $|h_P| \ge 2^{k+1}$. $\square$

---

## Scope and Non-Claims

- This counterexample family refutes the polynomial-memory presumption for shortest (minimum-height) homing test cases in Section 4 (p. 77) of Kushik and Yevtushenko (2015), using the paper's own definitions of *complete*, *observable*, *test case*, *homing*, and *length / height* (pp. 74–75).
- Our machines $\mathbf{S}_k$ are additionally *reduced* (all $n_k$ states pairwise trace-inequivalent) and use constant alphabets $|I| = 4, |O| = 2$. Dropping the input $c$ leaves a non-reduced family with $|I| = 3, |O| = 2$ and the exact same $n_k$, height $2k$, and $|P| \ge 2^k$ bound.
- Note that $\mathbf{S}_k$ is *not* output-complete on $(c, 1)$ at $s_{n_k - 1}$; the paper requires completeness (at least one output per $(s, i)$) and observability, not output-completeness, for $\mathbf{S}$ (as illustrated by Table 1 on p. 77).
- We do **not** claim an exponential lower bound for minimum-*state-count* (unbounded-height) homing test cases: for $\mathbf{S}_k$, the preset word $g^k 0^{k+1}$ has length $2k + 1$ and yields a linear homing test case with $2k + 2$ states.
- We do **not** resolve the complexity of finding a shortest homing test case or the characterization of canonical homing test cases (also mentioned in Section 4, pp. 77–78).
- We do **not** claim a $2^{\Omega(n_k)}$ lower bound or a deterministic counterexample; $2^k = 2^{\Omega(\sqrt{n_k})}$ already rules out every polynomial bound in $n_k$.
